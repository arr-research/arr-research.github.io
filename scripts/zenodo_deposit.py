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
import urllib.error
import urllib.parse
import urllib.request

from arrlib import ROOT, discover_papers, group_paper_versions
from assessmentlib import aggregate_assessments, assessments_for, load_assessment_registry
from subjectlib import record_subject_ids
from texlib import plain_text


ZENODO_API = "https://zenodo.org/api"
ZENODO_SANDBOX_API = "https://sandbox.zenodo.org/api"
SITE_ROOT = "https://airr.science"
USER_AGENT = "AIRR-Zenodo-Depositor/1.2 (+https://airr.science/)"
GITHUB_REPO_RE = re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
OWN_ARR_NOTE_RE = re.compile(r"Deposited from AIRR\.SCIENCE record (ARR-20\d{2}-[A-Z0-9]{16})\b")
OWN_ARR_URL_RE = re.compile(r"https://airr\.science/(?:papers|notes)/(ARR-20\d{2}-[A-Z0-9]{16})/?$")
OWN_ARR_FILE_RE = re.compile(r"^(ARR-20\d{2}-[A-Z0-9]{16})-v\d+\.pdf$")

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


def build_zenodo_metadata(paper, author_lookup: dict[str, dict[str, str]], site_root: str = SITE_ROOT) -> dict:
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

    related = [
        {
            "identifier": canonical_url,
            "relation": "isIdenticalTo",
            "resource_type": "publication-preprint",
        },
        {
            "identifier": version_url,
            "relation": "isVersionOf",
            "resource_type": "publication-preprint",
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
    description_html = (
        f"<p>{html.escape(abstract)}</p>"
        f'<p>Canonical open-access record on <a href="{html.escape(canonical_url, quote=True)}">'
        f'AIRR.SCIENCE ({html.escape(meta["id"])} {html.escape(meta["version"])})</a>. '
        f'Permanent version snapshot: <a href="{html.escape(version_url, quote=True)}">'
        f"{html.escape(version_url)}</a>.</p>"
    )

    payload: dict[str, object] = {
        "title": title,
        "upload_type": "publication",
        "publication_type": "preprint",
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


def _api_request(url: str, token: str, *, method: str = "GET", data: bytes | None = None, content_type: str = "application/json") -> dict:
    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": USER_AGENT,
    }
    if data is not None:
        headers["Content-Type"] = content_type
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=60) as response:
        body = response.read().decode("utf-8")
        return json.loads(body) if body else {}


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


def deposit_paper(paper, *, token: str, api_base: str, author_lookup: dict[str, dict[str, str]], publish: bool = False) -> dict:
    """Create a Zenodo deposition, upload paper.pdf, set metadata, and optionally publish for a DOI."""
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

    envelope = build_zenodo_metadata(paper, author_lookup)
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
    return updated


def select_papers(paper_ids: list[str], min_score: float | None, limit: int, include_existing_doi: bool) -> list[tuple[object, float | None]]:
    all_versions = discover_papers()
    groups = group_paper_versions(all_versions)
    latest = [versions[-1] for versions in groups.values()]
    by_id = {paper.id: paper for paper in latest}

    assessments = load_assessment_registry()["assessments"]
    mathematics = "eu-5ac3ab8e-7d50-4091-94e2-0eec71c915db"

    def score_for(paper) -> float | None:
        subjects = {x.casefold() for x in paper.metadata.get("subjects", [])}
        applicable = mathematics in record_subject_ids(paper.metadata) or "mathematical physics" in subjects
        agg = aggregate_assessments(assessments_for(assessments, paper), applicable=applicable)
        return agg["score"] if agg else None

    selected: list[tuple[object, float | None]] = []
    if paper_ids:
        for pid in paper_ids:
            if pid not in by_id:
                raise ValueError(f"Unknown AIRR paper ID: {pid}")
            paper = by_id[pid]
            if not include_existing_doi and paper.metadata.get("doi"):
                continue
            selected.append((paper, score_for(paper)))
    else:
        threshold = 7.5 if min_score is None else min_score
        for paper in latest:
            if isinstance(paper.metadata.get("archival_source"), dict):
                continue
            if paper.metadata.get("status") not in {"accepted", "corrected"}:
                continue
            if not include_existing_doi and paper.metadata.get("doi"):
                continue
            if not (paper.path / "paper.pdf").is_file():
                continue
            sc = score_for(paper)
            if sc is not None and sc >= threshold:
                selected.append((paper, sc))
        selected.sort(key=lambda item: (-(item[1] or 0.0), item[0].metadata["date"], item[0].id))
    return selected[:limit] if limit > 0 else selected


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Deposit top AIRR.SCIENCE papers to Zenodo and mint DataCite DOIs.")
    parser.add_argument("--paper", action="append", default=[], help="Specific AIRR paper ID(s) to deposit")
    parser.add_argument("--min-score", type=float, default=None, help="Select accepted/corrected original papers rated >= this score (default 7.5 when --paper is omitted)")
    parser.add_argument("--limit", type=int, default=10, help="Maximum number of papers to process in one run (0 = unlimited)")
    parser.add_argument("--include-existing-doi", action="store_true", help="Include papers that already declare a DOI")
    parser.add_argument("--sandbox", action="store_true", help="Use https://sandbox.zenodo.org/api with ZENODO_SANDBOX_TOKEN (or ZENODO_TOKEN)")
    parser.add_argument("--publish", action="store_true", help="Publish depositions to mint live DataCite DOIs (default creates drafts)")
    parser.add_argument("--write-doi", action="store_true", help="Write minted DOI back into each paper's metadata.json (requires --publish)")
    parser.add_argument("--dry-run", action="store_true", help="Print selected papers and Zenodo payloads without making API requests")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.write_doi and not args.publish:
        print("--write-doi requires --publish", file=sys.stderr)
        return 2
    author_lookup = load_author_orcids()
    selected = select_papers(args.paper, args.min_score, args.limit, args.include_existing_doi)
    if not selected:
        print("No matching AIRR papers found for Zenodo deposit.")
        return 0

    if args.dry_run:
        print(f"Dry run: {len(selected)} paper(s) ready for Zenodo ({'sandbox' if args.sandbox else 'production'}):")
        for paper, sc in selected:
            pdf_size = (paper.path / "paper.pdf").stat().st_size if (paper.path / "paper.pdf").is_file() else 0
            payload = build_zenodo_metadata(paper, author_lookup)["metadata"]
            score_label = f"{sc:.2f}" if sc is not None else "unrated"
            print(f"  - {paper.id} {paper.version} [score={score_label}, pdf={pdf_size:,} B]: {payload['title']}")
            print(f"    creators={payload['creators']} | related={len(payload['related_identifiers'])}")
        return 0

    token_var = "ZENODO_SANDBOX_TOKEN" if args.sandbox else "ZENODO_TOKEN"
    token = os.environ.get(token_var) or (os.environ.get("ZENODO_TOKEN") if args.sandbox else "")
    if not token:
        print(f"Missing {token_var} environment variable. Create a personal access token at https://zenodo.org/account/settings/applications/tokens/new/ (scopes: deposit:write, deposit:actions).", file=sys.stderr)
        return 1

    api_base = ZENODO_SANDBOX_API if args.sandbox else ZENODO_API
    already_on_zenodo = existing_deposited_arr_ids(api_base, token)
    for paper, sc in selected:
        if paper.id in already_on_zenodo:
            doi = already_on_zenodo[paper.id]
            print(f"SKIP (already published on Zenodo) {paper.id} -> DOI={doi}")
            if args.write_doi and args.publish and doi and not args.sandbox:
                meta_path = paper.path / "metadata.json"
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                if meta.get("doi") != doi:
                    meta["doi"] = doi
                    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    print(f"  Synced existing DOI into {meta_path.relative_to(ROOT)}")
            continue
        try:
            result = deposit_paper(paper, token=token, api_base=api_base, author_lookup=author_lookup, publish=args.publish)
        except (urllib.error.HTTPError, urllib.error.URLError, OSError) as error:
            print(f"ERROR depositing {paper.id}: {error}", file=sys.stderr)
            return 1
        doi = result.get("doi") or result.get("metadata", {}).get("prereserve_doi", {}).get("doi", "")
        record_url = result.get("links", {}).get("latest_html") or result.get("links", {}).get("html", "")
        state = "PUBLISHED" if args.publish else "DRAFT"
        print(f"{state} {paper.id} {paper.version} -> DOI={doi} | {record_url}")
        if args.write_doi and args.publish and doi and not args.sandbox:
            meta_path = paper.path / "metadata.json"
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            meta["doi"] = doi
            meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"  Updated {meta_path.relative_to(ROOT)} with doi={doi}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
