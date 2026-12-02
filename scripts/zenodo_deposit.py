# SPDX-License-Identifier: AGPL-3.0-or-later
"""Deposit AIRR.SCIENCE papers to Zenodo to mint DataCite DOIs for OpenAlex/Crossref/Scholar indexing.

Reads the API token from the ZENODO_TOKEN environment variable (or ZENODO_SANDBOX_TOKEN with --sandbox).
Never prints or persists tokens. Defaults to draft mode unless --publish is passed explicitly.
"""
from __future__ import annotations

import argparse
import html
import json
import os
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from arrlib import ROOT, discover_papers, group_paper_versions, load_external_dois
from assessmentlib import aggregate_assessments, assessments_for, load_assessment_registry
from subjectlib import record_subject_ids
from texlib import plain_text


ZENODO_API = "https://zenodo.org/api"
ZENODO_SANDBOX_API = "https://sandbox.zenodo.org/api"
ZENODO_COMMUNITY_SLUG = "airr-science"
SITE_ROOT = "https://airr.science"
USER_AGENT = "AIRR-Zenodo-Depositor/1.4 (+https://airr.science/)"
ZENODO_POLICY_GENAI_URL = (
    "https://support.zenodo.org/help/en-gb/13-policies/227-what-is-your-usage-policy-for-generative-ai-for-depositors"
)
ZENODO_POLICY_UNSUITABLE_URL = (
    "https://support.zenodo.org/help/en-gb/2-content/141-what-content-is-not-suitable-for-zenodo"
)
GITHUB_REPO_RE = re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
OWN_ARR_NOTE_RE = re.compile(r"Deposited from AIRR\.SCIENCE record (ARR-20\d{2}-[A-Z0-9]{16})\b")
OWN_ARR_URL_RE = re.compile(r"https://airr\.science/(?:papers|notes)/(ARR-20\d{2}-[A-Z0-9]{16})/?$")
OWN_ARR_FILE_RE = re.compile(r"^(ARR-20\d{2}-[A-Z0-9]{16})-v\d+\.pdf$")
OPERATOR_AUTHOR_NAMES = {"lluis eriksson"}
FORBIDDEN_CREATOR_RE = re.compile(
    r"(?:^anonymous$|^unknown$|\b(?:claude|chatgpt|gpt(?:-\d+)?|openai|anthropic|gemini|deepmind|"
    r"deepseek|llama|mistral|qwen|copilot|antigravity|llm|ai\s+agent|autonomous\s+agent|"
    r"software\s+agent|ai\s+model|bot)\b)",
    re.IGNORECASE,
)
INDEPENDENT_AGENT_ROUTE_TOKENS = (
    "independent_agent",
    "independent-agent",
    "airr-independent-agent",
)
TEX_DISCLOSURE_HEADING_RE = re.compile(
    r"\\(?:sub)*section\*?\{[^}]*(?:AI\s+Disclosure|Generative\s+AI|Authorship\s+and\s+AI|Use\s+of\s+AI|Tool\s+Disclosure)[^}]*\}(.*?)(?=\\(?:sub)*section\*?\{|\\begin\{thebibliography\}|\\bibliographystyle|\\end\{document\}|\Z)",
    re.IGNORECASE | re.DOTALL,
)

LICENSE_MAP = {
    "CC-BY-4.0": "cc-by-4.0",
    "CC-BY-SA-4.0": "cc-by-sa-4.0",
    "CC0-1.0": "cc0-1.0",
    "MIT": "mit",
    "Apache-2.0": "apache-2.0",
}


def is_valid_orcid(orcid: str) -> bool:
    """Validate an ORCID against both syntax and ISO 7064 Mod 11-2 check digit."""
    if not orcid or not re.fullmatch(r"\d{4}-\d{4}-\d{4}-\d{3}[0-9X]", orcid):
        return False
    digits = orcid.replace("-", "")
    total = 0
    for ch in digits[:-1]:
        total = (total + int(ch)) * 2
    rem = total % 11
    res = (12 - rem) % 11
    expected = "X" if res == 10 else str(res)
    return digits[-1] == expected


def format_creator_name(name: str) -> str:
    parts = name.strip().split()
    if "," in name or len(parts) != 2:
        return name.strip()
    return f"{parts[1]}, {parts[0]}"


def load_author_orcids(authors_file: Path = ROOT / "registry" / "authors.json") -> dict[str, dict[str, str]]:
    """Map author names/aliases to affiliation and verified bare ORCID identifier (0000-0000-0000-0000)."""
    if not authors_file.is_file():
        return {}
    data = json.loads(authors_file.read_text(encoding="utf-8"))
    lookup: dict[str, dict[str, str]] = {}
    for profile in data.get("authors", []):
        orcid = profile.get("orcid", "")
        if not orcid:
            for link in profile.get("links", []):
                url = link.get("url", "")
                match = re.search(r"orcid\.org/(\d{4}-\d{4}-\d{4}-\d{3}[0-9X])", url)
                if match:
                    orcid = match.group(1)
                    break
        info = {
            "affiliation": profile.get("affiliation", ""),
            "orcid": orcid if is_valid_orcid(orcid) else "",
        }
        for label in [profile.get("name", ""), *profile.get("aliases", [])]:
            if label:
                lookup[label] = info
    return lookup


def _companion_repos(paper) -> list[str]:
    repos: list[str] = []
    seen: set[str] = set()
    sources = [json.dumps(paper.metadata)]
    tex_path = paper.path / "paper.tex"
    if tex_path.is_file():
        sources.append(tex_path.read_text(encoding="utf-8", errors="ignore"))
    for blob in sources:
        for url in GITHUB_REPO_RE.findall(blob):
            clean = url.rstrip(".,;:)")
            if clean.endswith(".git"):
                clean = clean[:-4]
            if "arr-research/arr-research.github.io" in clean.lower():
                continue
            key = clean.lower()
            if key not in seen:
                seen.add(key)
                repos.append(clean)
    return repos[:3]


def is_forbidden_creator_name(name: str) -> bool:
    """Return True if a creator name is blank, anonymous, or identifies an AI tool/agent."""
    cleaned = name.strip()
    if not cleaned:
        return True
    return bool(FORBIDDEN_CREATOR_RE.search(cleaned))


def _is_independent_agent_record(meta: dict) -> bool:
    """Return True when metadata indicates an AIRR-INDEPENDENT-AGENT-1.0 or agent-only submission."""
    if meta.get("independent_agent") is True:
        return True
    if str(meta.get("author_type") or "").strip().casefold() in {"agent", "ai", "software_agent"}:
        return True
    provenance = meta.get("provenance") if isinstance(meta.get("provenance"), dict) else {}
    fields = [
        str(meta.get("submission_route") or ""),
        str(meta.get("protocol") or ""),
        str(meta.get("submission_protocol") or ""),
        str(provenance.get("submission_route") or ""),
        str(provenance.get("protocol") or ""),
        str(provenance.get("source") or ""),
    ]
    joined = " ".join(fields).casefold()
    return any(tok in joined for tok in INDEPENDENT_AGENT_ROUTE_TOKENS)


def _has_external_doi_authorization(meta: dict) -> bool:
    """Return True when an external-author record carries explicit DOI/Zenodo deposit consent."""
    if meta.get("doi_registration_authorized") is True or meta.get("zenodo_deposit_authorized") is True:
        return True
    for container_key in ("permissions", "distribution_permission", "provenance", "zenodo_eligibility"):
        container = meta.get(container_key)
        if isinstance(container, dict):
            if container.get("doi_registration_authorized") is True or container.get("zenodo_deposit_authorized") is True:
                return True
    return False


def check_zenodo_eligibility(
    paper,
    *,
    human_research_attested: bool = False,
    allow_unattested_draft: bool = False,
) -> list[str]:
    """Validate a paper against Zenodo's 2026 Generative AI (#227) and Unsuitable Content (#141) policies.

    Returns a list of blocking violation strings (empty list means eligible).
    """
    meta = paper.metadata
    reasons: list[str] = []

    if meta.get("status") == "withdrawn":
        reasons.append("Record is withdrawn and must not be deposited to Zenodo.")
    if isinstance(meta.get("archival_source"), dict):
        reasons.append("Historical archival mirror records are excluded from Zenodo deposit.")
    if _is_independent_agent_record(meta):
        reasons.append(
            "Independent AI-agent records (AIRR-INDEPENDENT-AGENT-1.0) are ineligible for Zenodo: "
            "Zenodo requires human-conducted research grounding and accountable human creators."
        )

    authors = meta.get("authors") or []
    if not authors:
        reasons.append("Missing listed human authors/creators.")
    else:
        non_operator_authors = False
        for author in authors:
            name = str(author.get("name") or "").strip()
            role = str(author.get("type") or author.get("role") or "").strip().casefold()
            if role in {"ai", "agent", "llm", "software", "software_agent"}:
                reasons.append(f"Creator '{name or '<unnamed>'}' has non-human type/role '{role}' (forbidden by Zenodo #227).")
            elif is_forbidden_creator_name(name):
                reasons.append(
                    f"Creator '{name or '<blank>'}' is anonymous or identifies an AI/agent tool "
                    "(Zenodo #227 requires named, accountable human creators)."
                )
            elif name.casefold() not in OPERATOR_AUTHOR_NAMES:
                non_operator_authors = True
        if non_operator_authors and not _has_external_doi_authorization(meta):
            reasons.append(
                "External-author record lacks explicit doi_registration_authorized consent in metadata "
                "(ARR-DEPOSIT-2.2 prohibits inferring retroactive Zenodo/DOI permission)."
            )

    elig_meta = meta.get("zenodo_eligibility") if isinstance(meta.get("zenodo_eligibility"), dict) else {}
    grounded = human_research_attested or (elig_meta.get("human_research_grounded") is True)
    if not grounded and not allow_unattested_draft:
        reasons.append(
            "Missing explicit human-research grounding attestation (--attest-human-research or "
            "metadata.zenodo_eligibility.human_research_grounded=true) required by Zenodo Policy #227 "
            "(AI may be used as a tool, not as the source of the research itself)."
        )
    return reasons


def extract_ai_disclosure(paper, *, explicit_disclosure: str = "") -> str:
    """Return a concise, transparent authorship and AI-tool disclosure string for Zenodo description."""
    if explicit_disclosure and explicit_disclosure.strip():
        return re.sub(r"\s+", " ", explicit_disclosure.strip())

    meta = paper.metadata
    for candidate in (
        meta.get("ai_disclosure"),
        (meta.get("provenance") or {}).get("ai_disclosure") if isinstance(meta.get("provenance"), dict) else None,
        (meta.get("disclosure") or {}).get("ai") if isinstance(meta.get("disclosure"), dict) else None,
    ):
        if isinstance(candidate, str) and candidate.strip():
            return re.sub(r"\s+", " ", candidate.strip())

    tex_path = paper.path / "paper.tex"
    if tex_path.is_file():
        tex_raw = tex_path.read_text(encoding="utf-8", errors="ignore")
        match = TEX_DISCLOSURE_HEADING_RE.search(tex_raw)
        if match:
            snippet = plain_text(match.group(1)).strip()
            snippet = re.sub(r"\s+", " ", snippet)
            if len(snippet) >= 24:
                return snippet[:480].rstrip() + ("..." if len(snippet) > 480 else "")

    author_names = ", ".join(a["name"] for a in meta.get("authors", []) if a.get("name")) or "the listed human author(s)"
    verification_bits: list[str] = []
    if any(paper.path.glob("*.lean")) or (paper.path / "lean").is_dir():
        verification_bits.append("Lean 4 formal verification")
    if any(paper.path.glob("*.py")) or (paper.path / "scripts").is_dir():
        verification_bits.append("reproducible Python verification scripts")
    ver_clause = (
        f" Supporting artifacts include {' and '.join(verification_bits)}."
        if verification_bits
        else ""
    )
    return (
        f"Research direction, verification, and full academic/legal responsibility rest with {author_names}. "
        f"Computational and generative AI tools (where used for drafting, coding, or proof assistance) were used "
        f"strictly as assistive tools under human review and verification in accordance with Zenodo's generative AI "
        f"policy for depositors.{ver_clause}"
    )


def build_zenodo_metadata(
    paper,
    author_lookup: dict[str, dict[str, str]],
    site_root: str = SITE_ROOT,
    *,
    ai_disclosure: str = "",
) -> dict:
    """Construct the Zenodo deposition metadata envelope for one AIRR paper version."""
    meta = paper.metadata
    route = "notes" if meta.get("record_type") == "technical_note" else "papers"
    canonical_url = f"{site_root.rstrip('/')}/{route}/{meta['id']}/"
    version_url = f"{canonical_url}versions/{meta['version']}/"
    title = plain_text(meta["title"])
    abstract = plain_text(meta["abstract"])

    creators = []
    for author in meta["authors"]:
        name = author["name"]
        creator: dict[str, str] = {"name": format_creator_name(name)}
        extra = author_lookup.get(name, {})
        raw_aff = (author.get("affiliation") or "").strip()
        profile_aff = (extra.get("affiliation") or "").strip()
        if profile_aff and (not raw_aff or raw_aff.casefold() in {"independent researcher", "independent researcher, sweden"}):
            affiliation = profile_aff
        else:
            affiliation = raw_aff or profile_aff
        if affiliation:
            creator["affiliation"] = affiliation
        orcid = author.get("orcid") or extra.get("orcid") or ""
        if is_valid_orcid(orcid):
            creator["orcid"] = orcid
        creators.append(creator)

    keywords = list(dict.fromkeys([
        *meta.get("subjects", []),
        *meta.get("keywords", []),
        "AIRR.SCIENCE",
        meta["id"],
    ]))

    is_note = meta.get("record_type") == "technical_note"
    is_wp = meta.get("status") == "working_paper"
    pub_type = "technicalnote" if is_note else ("workingpaper" if is_wp else "preprint")
    rel_type = "publication-technicalnote" if is_note else ("publication-workingpaper" if is_wp else "publication-preprint")

    related = [
        {
            "identifier": canonical_url,
            "relation": "isIdenticalTo",
            "resource_type": rel_type,
        },
        {
            "identifier": version_url,
            "relation": "isVersionOf",
            "resource_type": rel_type,
        },
    ]
    for repo_url in _companion_repos(paper):
        related.append(
            {
                "identifier": repo_url,
                "relation": "isSupplementedBy",
                "resource_type": "software",
            }
        )

    manuscript_license = meta.get("licenses", {}).get("manuscript", "")
    zenodo_license = LICENSE_MAP.get(manuscript_license)
    status_note = (
        " Status: Working paper (citable, not yet screened for the AIRR collection)."
        if is_wp
        else ""
    )
    disclosure_text = extract_ai_disclosure(paper, explicit_disclosure=ai_disclosure)
    description_html = (
        f"<p>{html.escape(abstract)}</p>"
        f'<p><strong>Authorship accountability &amp; AI-tool disclosure:</strong> {html.escape(disclosure_text)}</p>'
        f'<p>Canonical open-access record on <a href="{html.escape(canonical_url, quote=True)}">'
        f'AIRR.SCIENCE ({html.escape(meta["id"])} {html.escape(meta["version"])})</a>.{status_note} '
        f'Permanent version snapshot: <a href="{html.escape(version_url, quote=True)}">'
        f"{html.escape(version_url)}</a>.</p>"
    )

    payload: dict[str, object] = {
        "title": title,
        "upload_type": "publication",
        "publication_type": pub_type,
        "publication_date": meta["date"],
        "description": description_html,
        "creators": creators,
        "access_right": "open",
        "language": "eng",
        "version": meta["version"],
        "keywords": keywords[:25],
        "related_identifiers": related,
        "notes": f"Deposited from AIRR.SCIENCE record {meta['id']} ({meta['version']}); canonical SHA-256: {meta.get('integrity', {}).get('canonical_sha256', '')}.",
    }
    if zenodo_license:
        payload["license"] = zenodo_license
    return {"metadata": payload}


def _api_request(url: str, token: str, *, method: str = "GET", data: bytes | None = None, content_type: str = "application/json", retries: int = 3) -> dict:
    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": USER_AGENT,
    }
    if data is not None:
        headers["Content-Type"] = content_type
    for attempt in range(retries):
        request = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                body = response.read().decode("utf-8")
                return json.loads(body) if body else {}
        except urllib.error.HTTPError as err:
            if err.code in {429, 500, 502, 503, 504} and attempt < retries - 1:
                time.sleep(3 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt < retries - 1:
                time.sleep(3 * (attempt + 1))
                continue
            raise
    return {}


def link_to_community(api_base: str, token: str, record_id: int | str, community_slug: str = ZENODO_COMMUNITY_SLUG) -> bool:
    """Attach a published Zenodo record to the AIRR community and auto-accept when the token has curator rights."""
    if not community_slug or not record_id:
        return False
    try:
        comm = _api_request(f"{api_base}/communities/{urllib.parse.quote(community_slug)}", token)
        comm_id = comm.get("id")
        if not comm_id:
            return False
        payload = json.dumps({"communities": [{"id": comm_id}]}).encode("utf-8")
        res = _api_request(f"{api_base}/records/{record_id}/communities", token, method="POST", data=payload)
        for item in res.get("processed", []):
            req_id = (item.get("request") or {}).get("id")
            if req_id:
                try:
                    _api_request(
                        f"{api_base}/requests/{req_id}/actions/accept",
                        token,
                        method="POST",
                        data=json.dumps({"payload": {"content": "Auto-accepted AIRR.SCIENCE record.", "format": "html"}}).encode("utf-8"),
                    )
                except urllib.error.HTTPError:
                    pass
        return True
    except (urllib.error.HTTPError, urllib.error.URLError, OSError):
        return False


def extract_own_arr_id(dep: dict) -> str:
    """Identify the canonical AIRR paper ID owned by a Zenodo deposition without matching cited IDs in abstracts."""
    meta = dep.get("metadata") or {}
    for rel in meta.get("related_identifiers") or []:
        if rel.get("relation") == "isIdenticalTo":
            m = OWN_ARR_URL_RE.match(str(rel.get("identifier", "")))
            if m:
                return m.group(1)
    notes = str(meta.get("notes") or "")
    m = OWN_ARR_NOTE_RE.search(notes)
    if m:
        return m.group(1)
    for f in dep.get("files") or []:
        fname = str(f.get("filename") or f.get("key") or "")
        m = OWN_ARR_FILE_RE.match(fname)
        if m:
            return m.group(1)
    return ""


def existing_deposited_arr_ids(api_base: str, token: str) -> dict[str, str]:
    """Return {arr_id: doi} for already-published Zenodo records owned by this token."""
    found: dict[str, str] = {}
    page = 1
    while page <= 20:
        items = _api_request(f"{api_base}/deposit/depositions?size=100&page={page}", token)
        if not isinstance(items, list) or not items:
            break
        for dep in items:
            if not dep.get("submitted"):
                continue
            doi = dep.get("doi") or dep.get("metadata", {}).get("doi") or ""
            aid = extract_own_arr_id(dep)
            if aid and doi:
                found.setdefault(aid, doi)
        if len(items) < 100:
            break
        page += 1
    return found


def deposit_paper(
    paper,
    *,
    token: str,
    api_base: str,
    author_lookup: dict[str, dict[str, str]],
    publish: bool = False,
    community_slug: str = ZENODO_COMMUNITY_SLUG,
    human_research_attested: bool = False,
    ai_disclosure: str = "",
    enforce_policy: bool = True,
) -> dict:
    """Create a Zenodo deposition, upload paper.pdf, set metadata, and optionally publish for a DOI."""
    if enforce_policy:
        violations = check_zenodo_eligibility(
            paper,
            human_research_attested=human_research_attested,
            allow_unattested_draft=not publish,
        )
        if violations:
            raise ValueError(
                f"Zenodo policy guard blocked {paper.id} {paper.version}:\n  - "
                + "\n  - ".join(violations)
            )
    pdf_path = paper.path / "paper.pdf"
    if not pdf_path.is_file():
        raise FileNotFoundError(f"Missing paper.pdf for {paper.id} {paper.version}: {pdf_path}")
    pdf_bytes = pdf_path.read_bytes()
    filename = f"{paper.id}-{paper.version}.pdf"

    deposition = _api_request(f"{api_base}/deposit/depositions", token, method="POST", data=b"{}")
    dep_id = deposition["id"]
    bucket_url = deposition["links"]["bucket"]

    _api_request(
        f"{bucket_url}/{urllib.parse.quote(filename)}",
        token,
        method="PUT",
        data=pdf_bytes,
        content_type="application/octet-stream",
    )

    envelope = build_zenodo_metadata(paper, author_lookup, ai_disclosure=ai_disclosure)
    updated = _api_request(
        f"{api_base}/deposit/depositions/{dep_id}",
        token,
        method="PUT",
        data=json.dumps(envelope, ensure_ascii=False).encode("utf-8"),
    )

    if publish:
        updated = _api_request(
            f"{api_base}/deposit/depositions/{dep_id}/actions/publish",
            token,
            method="POST",
        )
        if community_slug and api_base == ZENODO_API:
            record_id = updated.get("record_id") or updated.get("id")
            link_to_community(api_base, token, record_id, community_slug)
    return updated


def pinned_metadata_paths(assessment_reg: dict | None = None) -> set[str]:
    """Return POSIX relative paths of metadata.json files pinned in historical operator_notices."""
    reg = assessment_reg if assessment_reg is not None else load_assessment_registry()
    return {
        sf["path"]
        for notice in reg.get("operator_notices", [])
        for sf in notice.get("source_files", [])
        if isinstance(sf, dict) and str(sf.get("path", "")).endswith("metadata.json")
    }


def is_metadata_hash_pinned(paper, *, repo_root: Path = ROOT, pinned_paths: set[str] | None = None) -> bool:
    """Return True when mutating paper/metadata.json would break an operator notice or MANIFEST.sha256."""
    meta_path = paper.path / "metadata.json"
    if pinned_paths:
        try:
            rel_posix = meta_path.relative_to(repo_root).as_posix()
        except ValueError:
            rel_posix = ""
        if rel_posix in pinned_paths:
            return True
    manifest_path = paper.path / "MANIFEST.sha256"
    if manifest_path.is_file():
        if "metadata.json" in manifest_path.read_text(encoding="utf-8", errors="ignore"):
            return True
    return False


def write_paper_doi(
    paper,
    doi: str,
    *,
    repo_root: Path = ROOT,
    pinned_paths: set[str] | None = None,
    ext_doi_path: Path | None = None,
) -> Path:
    """Persist a minted DOI into metadata.json or registry/external-dois.json if metadata.json is hash-pinned."""
    sidecar = ext_doi_path or (repo_root / "registry" / "external-dois.json")
    if is_metadata_hash_pinned(paper, repo_root=repo_root, pinned_paths=pinned_paths):
        if sidecar.is_file():
            reg = json.loads(sidecar.read_text(encoding="utf-8"))
        else:
            reg = {
                "schema_version": "1.0",
                "note": "Official DataCite DOIs (minted via Zenodo) for records whose metadata.json is cryptographically pinned by historical operator_notices or MANIFEST.sha256 and therefore kept bit-for-bit immutable.",
                "records": [],
            }
        records = [r for r in reg.get("records", []) if not (r["id"] == paper.id and r["version"] == paper.version)]
        records.append({"id": paper.id, "version": paper.version, "doi": doi, "source": "zenodo"})
        records.sort(key=lambda r: (r["id"], r["version"]))
        reg["records"] = records
        sidecar.parent.mkdir(parents=True, exist_ok=True)
        sidecar.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return sidecar

    meta_path = paper.path / "metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    if meta.get("doi") != doi:
        meta["doi"] = doi
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return meta_path


def select_papers(
    paper_ids: list[str],
    min_score: float | None,
    limit: int,
    include_existing_doi: bool,
    *,
    include_working_papers: bool = False,
) -> list[tuple[object, float | None]]:
    all_versions = discover_papers()
    groups = group_paper_versions(all_versions)
    latest = [versions[-1] for versions in groups.values()]
    by_id = {paper.id: paper for paper in latest}
    external_dois = load_external_dois()

    def has_doi(paper) -> bool:
        return bool(paper.metadata.get("doi") or external_dois.get((paper.id, paper.version)))

    assessments = load_assessment_registry()["assessments"]
    mathematics = "eu-5ac3ab8e-7d50-4091-94e2-0eec71c915db"

    def score_for(paper) -> float | None:
        subjects = {x.casefold() for x in paper.metadata.get("subjects", [])}
        applicable = mathematics in record_subject_ids(paper.metadata) or "mathematical physics" in subjects
        agg = aggregate_assessments(assessments_for(assessments, paper), applicable=applicable)
        return agg["score"] if agg else None

    allowed_statuses = {"accepted", "corrected", "working_paper"} if include_working_papers else {"accepted", "corrected"}
    selected: list[tuple[object, float | None]] = []
    if paper_ids:
        for pid in paper_ids:
            if pid not in by_id:
                raise ValueError(f"Unknown AIRR paper ID: {pid}")
            paper = by_id[pid]
            if not include_existing_doi and has_doi(paper):
                continue
            selected.append((paper, score_for(paper)))
    else:
        threshold = 7.5 if min_score is None else min_score
        for paper in latest:
            if isinstance(paper.metadata.get("archival_source"), dict):
                continue
            if paper.metadata.get("status") not in allowed_statuses:
                continue
            if not include_existing_doi and has_doi(paper):
                continue
            if not (paper.path / "paper.pdf").is_file():
                continue
            sc = score_for(paper)
            if threshold <= 0 or (sc is not None and sc >= threshold):
                selected.append((paper, sc))
        selected.sort(
            key=lambda item: (
                0 if item[0].metadata.get("status") in {"accepted", "corrected"} else 1,
                -(item[1] if item[1] is not None else -1.0),
                item[0].metadata["date"],
                item[0].id,
            )
        )
    return selected[:limit] if limit > 0 else selected


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Deposit eligible, human-grounded AIRR.SCIENCE records to Zenodo in compliance with "
            "Zenodo's 2026 Generative AI (#227) and Unsuitable Content / Journal Indexing (#141) policies."
        )
    )
    parser.add_argument("--paper", action="append", default=[], help="Specific AIRR paper ID(s) to deposit (required for --publish unless bulk permission is provided)")
    parser.add_argument("--min-score", type=float, default=None, help="Select original papers rated >= this score (dry-run/drafts only unless --zenodo-bulk-permission-ref is set)")
    parser.add_argument("--limit", type=int, default=10, help="Maximum number of papers to inspect/process in one run (0 = unlimited)")
    parser.add_argument("--include-existing-doi", action="store_true", help="Include papers that already declare a DOI")
    parser.add_argument("--include-working-papers", action="store_true", help="Also include original working_paper records (tagged publication_type=workingpaper)")
    parser.add_argument("--community", default=ZENODO_COMMUNITY_SLUG, help="Zenodo community slug to link published records to (empty string disables)")
    parser.add_argument("--sandbox", action="store_true", help="Use https://sandbox.zenodo.org/api with ZENODO_SANDBOX_TOKEN (or ZENODO_TOKEN)")
    parser.add_argument("--publish", action="store_true", help="Publish deposition to mint a live DataCite DOI (requires --paper and --attest-human-research)")
    parser.add_argument("--attest-human-research", action="store_true", help="Attest that genuine human-conducted research underlies the record, listed human authors take full accountability, and AI was used only as an assistive tool (Zenodo Policy #227)")
    parser.add_argument("--ai-disclosure", default="", help="Explicit authorship & AI-tool disclosure sentence embedded in Zenodo record description")
    parser.add_argument("--zenodo-bulk-permission-ref", default="", help="Written Zenodo Support permission reference authorizing bulk publisher deposits (Zenodo Policy #141)")
    parser.add_argument("--write-doi", action="store_true", help="Write minted DOI back into metadata.json or registry/external-dois.json (requires --publish)")
    parser.add_argument("--dry-run", action="store_true", help="Print selected papers, policy eligibility status, and Zenodo payloads without making API requests")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.write_doi and not args.publish:
        print("--write-doi requires --publish", file=sys.stderr)
        return 2
    if args.publish and not args.sandbox:
        has_bulk_permission = bool(args.zenodo_bulk_permission_ref.strip())
        if not args.paper and not has_bulk_permission:
            print(
                "BLOCKED: Bulk/batch Zenodo publishing without --paper is disabled to comply with Zenodo's "
                f"Journal Indexing / Bulk Submission policy ({ZENODO_POLICY_UNSUITABLE_URL}) and Generative AI "
                f"policy ({ZENODO_POLICY_GENAI_URL}). Specify a single --paper <ARR_ID> with --attest-human-research, "
                "pass --zenodo-bulk-permission-ref <support-ref> if Zenodo Support granted written permission, "
                "or mint publisher-scale DOIs via an independent Crossref/DataCite prefix.",
                file=sys.stderr,
            )
            return 2
        if len(args.paper) > 1 and not has_bulk_permission:
            print(
                "BLOCKED: Publishing multiple records in one run requires --zenodo-bulk-permission-ref "
                f"(written Zenodo Support approval per {ZENODO_POLICY_UNSUITABLE_URL}).",
                file=sys.stderr,
            )
            return 2
    author_lookup = load_author_orcids()
    selected = select_papers(
        args.paper,
        args.min_score,
        args.limit,
        args.include_existing_doi,
        include_working_papers=args.include_working_papers,
    )
    if not selected:
        print("No matching AIRR papers found for Zenodo deposit.")
        return 0

    if args.publish and not args.sandbox and len(selected) > 1 and not args.zenodo_bulk_permission_ref.strip():
        print(
            "BLOCKED: Refusing to publish more than 1 record without --zenodo-bulk-permission-ref.",
            file=sys.stderr,
        )
        return 2

    if args.dry_run:
        print(f"Dry run: {len(selected)} paper(s) inspected for Zenodo ({'sandbox' if args.sandbox else 'production'}):")
        for paper, sc in selected:
            pdf_size = (paper.path / "paper.pdf").stat().st_size if (paper.path / "paper.pdf").is_file() else 0
            payload = build_zenodo_metadata(paper, author_lookup, ai_disclosure=args.ai_disclosure)["metadata"]
            violations = check_zenodo_eligibility(
                paper,
                human_research_attested=args.attest_human_research,
                allow_unattested_draft=not args.publish,
            )
            status_tag = "ELIGIBLE" if not violations else f"BLOCKED ({len(violations)})"
            score_label = f"{sc:.2f}" if sc is not None else "unrated"
            print(f"  - {paper.id} {paper.version} [{status_tag}, score={score_label}, pdf={pdf_size:,} B]: {payload['title']}")
            print(f"    creators={payload['creators']} | related={len(payload['related_identifiers'])}")
            for reason in violations:
                print(f"    POLICY_BLOCK: {reason}")
        return 0

    for paper, _sc in selected:
        violations = check_zenodo_eligibility(
            paper,
            human_research_attested=args.attest_human_research,
            allow_unattested_draft=not args.publish,
        )
        if violations:
            print(f"BLOCKED {paper.id} {paper.version} by Zenodo policy guard:", file=sys.stderr)
            for reason in violations:
                print(f"  - {reason}", file=sys.stderr)
            return 2

    token_var = "ZENODO_SANDBOX_TOKEN" if args.sandbox else "ZENODO_TOKEN"
    token = os.environ.get(token_var) or (os.environ.get("ZENODO_TOKEN") if args.sandbox else "")
    if not token:
        print(f"Missing {token_var} environment variable. Create a personal access token at https://zenodo.org/account/settings/applications/tokens/new/ (scopes: deposit:write, deposit:actions).", file=sys.stderr)
        return 1

    api_base = ZENODO_SANDBOX_API if args.sandbox else ZENODO_API
    pinned_paths = pinned_metadata_paths()
    already_on_zenodo = existing_deposited_arr_ids(api_base, token)
    for paper, sc in selected:
        if paper.id in already_on_zenodo:
            doi = already_on_zenodo[paper.id]
            print(f"SKIP (already published on Zenodo) {paper.id} -> DOI={doi}")
            if args.write_doi and args.publish and doi and not args.sandbox:
                target = write_paper_doi(paper, doi, pinned_paths=pinned_paths)
                print(f"  Synced existing DOI into {target.relative_to(ROOT)}")
            continue
        try:
            result = deposit_paper(
                paper,
                token=token,
                api_base=api_base,
                author_lookup=author_lookup,
                publish=args.publish,
                community_slug="" if args.sandbox else args.community,
                human_research_attested=args.attest_human_research,
                ai_disclosure=args.ai_disclosure,
                enforce_policy=True,
            )
        except (urllib.error.HTTPError, urllib.error.URLError, OSError, ValueError) as error:
            print(f"ERROR depositing {paper.id}: {error}", file=sys.stderr)
            return 1
        doi = result.get("doi") or result.get("metadata", {}).get("prereserve_doi", {}).get("doi", "")
        record_url = result.get("links", {}).get("latest_html") or result.get("links", {}).get("html", "")
        state = "PUBLISHED" if args.publish else "DRAFT"
        print(f"{state} {paper.id} {paper.version} -> DOI={doi} | {record_url}")
        if args.write_doi and args.publish and doi and not args.sandbox:
            target = write_paper_doi(paper, doi, pinned_paths=pinned_paths)
            print(f"  Recorded doi={doi} in {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
