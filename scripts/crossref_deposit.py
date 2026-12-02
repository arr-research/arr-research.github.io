# SPDX-License-Identifier: AGPL-3.0-or-later
"""Register AIRR.SCIENCE preprints with Crossref (Posted Content, XML Schema 5.4.0) using AIRR's own DOI prefix.

Reads credentials from environment variables (never prints or persists secrets):
  - CROSSREF_PREFIX          (e.g. 10.XXXXX; required for --publish, defaults to 10.5555 in --dry-run)
  - CROSSREF_USER            (Crossref login_id / email/role)
  - CROSSREF_PASS            (Crossref login_passwd)
  - CROSSREF_DEPOSITOR_EMAIL (default: editor@airr.science)
  - CROSSREF_REGISTRANT      (default: AIRR.SCIENCE)

Supports --dry-run, --output-xml <path>, --sandbox (test.crossref.org), and --publish --write-doi.
Default threshold is --min-score 7.5 (8★ "Potentially field-shaping" and above), configurable down to 0.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request
import uuid
import xml.etree.ElementTree as ET

from arrlib import ROOT, discover_papers, group_paper_versions, load_external_dois
from assessmentlib import aggregate_assessments, assessments_for, load_assessment_registry
from subjectlib import record_subject_ids
from texlib import plain_text
from zenodo_deposit import is_metadata_hash_pinned, is_valid_orcid, load_author_orcids, pinned_metadata_paths


CROSSREF_DEPOSIT_URL = "https://doi.crossref.org/servlet/deposit"
CROSSREF_TEST_DEPOSIT_URL = "https://test.crossref.org/servlet/deposit"
CROSSREF_SCHEMA_VERSION = "5.4.0"
CROSSREF_NS = f"http://www.crossref.org/schema/{CROSSREF_SCHEMA_VERSION}"
CROSSREF_XSD = f"https://data.crossref.org/schemas/crossref{CROSSREF_SCHEMA_VERSION}.xsd"
JATS_NS = "http://www.ncbi.nlm.nih.gov/JATS1"
AI_NS = "http://www.crossref.org/AccessIndicators.xsd"
REL_NS = "http://www.crossref.org/relations.xsd"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"

SITE_ROOT = "https://airr.science"
DEFAULT_DEPOSITOR_NAME = "AIRR.SCIENCE"
DEFAULT_DEPOSITOR_EMAIL = "editor@airr.science"
DEFAULT_REGISTRANT = "AIRR.SCIENCE"
USER_AGENT = "AIRR-Crossref-Depositor/1.0 (+https://airr.science/)"
PREFIX_RE = re.compile(r"^10\.\d{4,9}$")
DEFAULT_MIN_SCORE = 7.5

LICENSE_URLS = {
    "CC-BY-4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC-BY-SA-4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "MIT": "https://opensource.org/licenses/MIT",
    "Apache-2.0": "https://www.apache.org/licenses/LICENSE-2.0",
}


def format_crossref_doi(prefix: str, paper_id: str, version: str) -> str:
    """Build a deterministic, version-unique Crossref DOI (per Crossref preprint versioning rules)."""
    clean_prefix = prefix.strip().rstrip("/")
    if not PREFIX_RE.fullmatch(clean_prefix):
        raise ValueError(f"Invalid Crossref DOI prefix (expected 10.NNNNN): {prefix!r}")
    return f"{clean_prefix}/airr.{paper_id.strip().lower()}.{version.strip().lower()}"


def split_person_name(name: str) -> tuple[str, str]:
    """Split a display name into (given_name, surname); surname is always non-empty for Crossref XSD."""
    cleaned = re.sub(r"\s+", " ", name.strip())
    if not cleaned:
        return "", "Anonymous"
    if "," in cleaned:
        surname, given = [part.strip() for part in cleaned.split(",", 1)]
        return given, surname or "Anonymous"
    parts = cleaned.split(" ")
    if len(parts) == 1:
        return "", parts[0]
    return " ".join(parts[:-1]), parts[-1]


def _parse_iso_date(date_str: str) -> tuple[str, str, str]:
    match = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", str(date_str or "").strip())
    if not match:
        now = datetime.now(timezone.utc)
        return f"{now.year:04d}", f"{now.month:02d}", f"{now.day:02d}"
    return match.group(1), match.group(2), match.group(3)


def _posted_content_type(meta: dict) -> str:
    if meta.get("status") == "working_paper":
        return "working_paper"
    if meta.get("record_type") == "technical_note":
        return "report"
    return "preprint"


def build_crossref_batch_xml(
    papers: list,
    *,
    prefix: str,
    author_lookup: dict[str, dict[str, str]],
    prior_version_dois: dict[tuple[str, str], str] | None = None,
    site_root: str = SITE_ROOT,
    depositor_name: str = DEFAULT_DEPOSITOR_NAME,
    depositor_email: str = DEFAULT_DEPOSITOR_EMAIL,
    registrant: str = DEFAULT_REGISTRANT,
    batch_id: str | None = None,
    timestamp: str | None = None,
) -> tuple[str, list[tuple[object, str]]]:
    """Generate a Crossref 5.4.0 <doi_batch> XML document for posted_content records.

    Returns (xml_text, [(paper, assigned_doi), ...]).
    """
    if not papers:
        raise ValueError("Cannot build Crossref batch XML with zero papers.")
    clean_prefix = prefix.strip().rstrip("/")
    if not PREFIX_RE.fullmatch(clean_prefix):
        raise ValueError(f"Invalid Crossref DOI prefix (expected 10.NNNNN): {prefix!r}")

    ET.register_namespace("", CROSSREF_NS)
    ET.register_namespace("xsi", XSI_NS)
    ET.register_namespace("jats", JATS_NS)
    ET.register_namespace("ai", AI_NS)
    ET.register_namespace("rel", REL_NS)

    now = datetime.now(timezone.utc)
    resolved_batch_id = batch_id or f"airr-cr-{now.strftime('%Y%m%dT%H%M%SZ')}-{uuid.uuid4().hex[:8]}"
    resolved_ts = timestamp or now.strftime("%Y%m%d%H%M%S%f")[:17]

    root = ET.Element(
        f"{{{CROSSREF_NS}}}doi_batch",
        {
            "version": CROSSREF_SCHEMA_VERSION,
            f"{{{XSI_NS}}}schemaLocation": f"{CROSSREF_NS} {CROSSREF_XSD}",
        },
    )

    head = ET.SubElement(root, f"{{{CROSSREF_NS}}}head")
    ET.SubElement(head, f"{{{CROSSREF_NS}}}doi_batch_id").text = resolved_batch_id
    ET.SubElement(head, f"{{{CROSSREF_NS}}}timestamp").text = resolved_ts
    depositor = ET.SubElement(head, f"{{{CROSSREF_NS}}}depositor")
    ET.SubElement(depositor, f"{{{CROSSREF_NS}}}depositor_name").text = depositor_name
    ET.SubElement(depositor, f"{{{CROSSREF_NS}}}email_address").text = depositor_email
    ET.SubElement(head, f"{{{CROSSREF_NS}}}registrant").text = registrant

    body = ET.SubElement(root, f"{{{CROSSREF_NS}}}body")
    assigned: list[tuple[object, str]] = []
    prior_map = prior_version_dois or {}

    for paper in papers:
        meta = paper.metadata
        doi = format_crossref_doi(clean_prefix, paper.id, paper.version)
        route = "notes" if meta.get("record_type") == "technical_note" else "papers"
        version_url = f"{site_root.rstrip('/')}/{route}/{meta['id']}/versions/{meta['version']}/"
        title = plain_text(meta["title"])
        abstract = plain_text(meta["abstract"])
        year, month, day = _parse_iso_date(meta.get("date", ""))

        pc = ET.SubElement(body, f"{{{CROSSREF_NS}}}posted_content", {"type": _posted_content_type(meta)})

        subjects = meta.get("subjects") or []
        if subjects:
            ET.SubElement(pc, f"{{{CROSSREF_NS}}}group_title").text = str(subjects[0])

        contributors = ET.SubElement(pc, f"{{{CROSSREF_NS}}}contributors")
        authors = meta.get("authors") or [{"name": "Anonymous"}]
        for idx, author in enumerate(authors):
            raw_name = str(author.get("name") or "Anonymous")
            given, surname = split_person_name(raw_name)
            person = ET.SubElement(
                contributors,
                f"{{{CROSSREF_NS}}}person_name",
                {
                    "sequence": "first" if idx == 0 else "additional",
                    "contributor_role": "author",
                },
            )
            if given:
                ET.SubElement(person, f"{{{CROSSREF_NS}}}given_name").text = given
            ET.SubElement(person, f"{{{CROSSREF_NS}}}surname").text = surname

            extra = author_lookup.get(raw_name, {})
            raw_aff = (author.get("affiliation") or "").strip()
            profile_aff = (extra.get("affiliation") or "").strip()
            if profile_aff and (not raw_aff or raw_aff.casefold() in {"independent researcher", "independent researcher, sweden"}):
                affiliation = profile_aff
            else:
                affiliation = raw_aff or profile_aff
            if affiliation:
                affs = ET.SubElement(person, f"{{{CROSSREF_NS}}}affiliations")
                inst = ET.SubElement(affs, f"{{{CROSSREF_NS}}}institution")
                ET.SubElement(inst, f"{{{CROSSREF_NS}}}institution_name").text = affiliation

            orcid = author.get("orcid") or extra.get("orcid") or ""
            if is_valid_orcid(orcid):
                ET.SubElement(person, f"{{{CROSSREF_NS}}}ORCID", {"authenticated": "false"}).text = (
                    f"https://orcid.org/{orcid}"
                )

        titles_el = ET.SubElement(pc, f"{{{CROSSREF_NS}}}titles")
        ET.SubElement(titles_el, f"{{{CROSSREF_NS}}}title").text = title

        posted_date = ET.SubElement(pc, f"{{{CROSSREF_NS}}}posted_date")
        ET.SubElement(posted_date, f"{{{CROSSREF_NS}}}month").text = month
        ET.SubElement(posted_date, f"{{{CROSSREF_NS}}}day").text = day
        ET.SubElement(posted_date, f"{{{CROSSREF_NS}}}year").text = year

        inst_el = ET.SubElement(pc, f"{{{CROSSREF_NS}}}institution")
        ET.SubElement(inst_el, f"{{{CROSSREF_NS}}}institution_name").text = registrant

        ET.SubElement(pc, f"{{{CROSSREF_NS}}}item_number", {"item_number_type": "airr-id"}).text = (
            f"{meta['id']}-{meta['version']}"
        )

        if abstract:
            abs_el = ET.SubElement(pc, f"{{{JATS_NS}}}abstract")
            ET.SubElement(abs_el, f"{{{JATS_NS}}}p").text = abstract

        manuscript_license = meta.get("licenses", {}).get("manuscript", "")
        license_url = LICENSE_URLS.get(manuscript_license)
        ai_prog = ET.SubElement(pc, f"{{{AI_NS}}}program", {"name": "AccessIndicators"})
        ET.SubElement(ai_prog, f"{{{AI_NS}}}free_to_read")
        if license_url:
            ET.SubElement(ai_prog, f"{{{AI_NS}}}license_ref", {"applies_to": "vor"}).text = license_url

        prior_doi = prior_map.get((paper.id, paper.version), "")
        if prior_doi:
            rel_prog = ET.SubElement(pc, f"{{{REL_NS}}}program", {"name": "relations"})
            rel_item = ET.SubElement(rel_prog, f"{{{REL_NS}}}related_item")
            ET.SubElement(
                rel_item,
                f"{{{REL_NS}}}intra_work_relation",
                {"relationship-type": "isVersionOf", "identifier-type": "doi"},
            ).text = prior_doi

        doi_data = ET.SubElement(pc, f"{{{CROSSREF_NS}}}doi_data")
        ET.SubElement(doi_data, f"{{{CROSSREF_NS}}}doi").text = doi
        ET.SubElement(doi_data, f"{{{CROSSREF_NS}}}resource").text = version_url

        assigned.append((paper, doi))

    ET.indent(root, space="  ")
    xml_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    return xml_bytes.decode("utf-8") + "\n", assigned


def encode_multipart_deposit(
    *,
    xml_text: str,
    filename: str,
    login_id: str,
    login_passwd: str,
    operation: str = "doMDUpload",
    boundary: str | None = None,
) -> tuple[bytes, str]:
    """Encode a Crossref servlet/deposit multipart/form-data request body without external dependencies."""
    bnd = boundary or f"----AIRRCrossrefBoundary{uuid.uuid4().hex}"
    chunks: list[bytes] = []

    def add_field(name: str, value: str) -> None:
        chunks.append(f"--{bnd}\r\n".encode("ascii"))
        chunks.append(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode("utf-8"))
        chunks.append(f"{value}\r\n".encode("utf-8"))

    add_field("operation", operation)
    add_field("login_id", login_id)
    add_field("login_passwd", login_passwd)

    chunks.append(f"--{bnd}\r\n".encode("ascii"))
    chunks.append(
        f'Content-Disposition: form-data; name="fname"; filename="{filename}"\r\n'
        f"Content-Type: application/xml; charset=utf-8\r\n\r\n".encode("utf-8")
    )
    chunks.append(xml_text.encode("utf-8"))
    chunks.append(f"\r\n--{bnd}--\r\n".encode("ascii"))
    return b"".join(chunks), f"multipart/form-data; boundary={bnd}"


def submit_crossref_xml(
    xml_text: str,
    *,
    filename: str,
    login_id: str,
    login_passwd: str,
    deposit_url: str = CROSSREF_DEPOSIT_URL,
) -> tuple[int, str]:
    """POST a Crossref XML batch to doi.crossref.org/servlet/deposit (or test.crossref.org)."""
    body, content_type = encode_multipart_deposit(
        xml_text=xml_text,
        filename=filename,
        login_id=login_id,
        login_passwd=login_passwd,
    )
    req = urllib.request.Request(
        deposit_url,
        data=body,
        headers={
            "Content-Type": content_type,
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        status = getattr(resp, "status", 200)
        text = resp.read().decode("utf-8", errors="replace")
        return status, text


def write_crossref_doi(
    paper,
    doi: str,
    *,
    repo_root: Path = ROOT,
    pinned_paths: set[str] | None = None,
    ext_doi_path: Path | None = None,
) -> Path:
    """Persist a Crossref DOI into metadata.json or registry/external-dois.json (source='crossref') if hash-pinned."""
    sidecar = ext_doi_path or (repo_root / "registry" / "external-dois.json")
    if is_metadata_hash_pinned(paper, repo_root=repo_root, pinned_paths=pinned_paths):
        if sidecar.is_file():
            reg = json.loads(sidecar.read_text(encoding="utf-8"))
        else:
            reg = {
                "schema_version": "1.0",
                "note": "Official DOIs (Crossref/DataCite) for records whose metadata.json is cryptographically pinned by historical operator_notices or MANIFEST.sha256.",
                "records": [],
            }
        records = [r for r in reg.get("records", []) if not (r["id"] == paper.id and r["version"] == paper.version)]
        records.append({"id": paper.id, "version": paper.version, "doi": doi, "source": "crossref"})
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


def select_papers_for_crossref(
    paper_ids: list[str],
    min_score: float | None,
    limit: int,
    include_existing_doi: bool,
    *,
    include_working_papers: bool = False,
) -> tuple[list[tuple[object, float | None]], dict[tuple[str, str], str]]:
    """Select eligible AIRR papers for Crossref DOI registration and resolve prior-version DOIs."""
    all_versions = discover_papers()
    groups = group_paper_versions(all_versions)
    latest = [versions[-1] for versions in groups.values()]
    by_id = {paper.id: paper for paper in latest}
    external_dois = load_external_dois()

    def doi_for(paper) -> str:
        return str(paper.metadata.get("doi") or external_dois.get((paper.id, paper.version)) or "")

    prior_version_dois: dict[tuple[str, str], str] = {}
    for versions in groups.values():
        prev_doi = ""
        for ver in versions:
            if prev_doi:
                prior_version_dois[(ver.id, ver.version)] = prev_doi
            cur_doi = doi_for(ver)
            if cur_doi:
                prev_doi = cur_doi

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
            if isinstance(paper.metadata.get("archival_source"), dict) or paper.metadata.get("status") == "withdrawn":
                continue
            if not include_existing_doi and doi_for(paper):
                continue
            selected.append((paper, score_for(paper)))
    else:
        threshold = DEFAULT_MIN_SCORE if min_score is None else min_score
        for paper in latest:
            if isinstance(paper.metadata.get("archival_source"), dict):
                continue
            if paper.metadata.get("status") not in allowed_statuses:
                continue
            if not include_existing_doi and doi_for(paper):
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
    trimmed = selected[:limit] if limit > 0 else selected
    return trimmed, prior_version_dois


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Register AIRR.SCIENCE preprints with Crossref (Posted Content XML 5.4.0) using AIRR's own DOI prefix."
    )
    parser.add_argument("--paper", action="append", default=[], help="Specific AIRR paper ID(s) to register")
    parser.add_argument(
        "--min-score",
        type=float,
        default=None,
        help=f"Minimum calibrated score when --paper is omitted (default {DEFAULT_MIN_SCORE} = 8★ Potentially field-shaping+; 0 = all accepted)",
    )
    parser.add_argument("--limit", type=int, default=0, help="Maximum papers in one batch (0 = unlimited)")
    parser.add_argument("--include-existing-doi", action="store_true", help="Include records that already have a DOI (for metadata updates)")
    parser.add_argument("--include-working-papers", action="store_true", help="Also include working_paper records (type='working_paper')")
    parser.add_argument("--prefix", default="", help="Crossref DOI prefix (e.g. 10.XXXXX; overrides CROSSREF_PREFIX env var)")
    parser.add_argument("--output-xml", default="", help="Write generated Crossref 5.4.0 XML batch to this file path")
    parser.add_argument("--sandbox", action="store_true", help="Submit to https://test.crossref.org/servlet/deposit instead of production")
    parser.add_argument("--publish", action="store_true", help="Upload XML batch to Crossref to mint live DOIs (default is offline dry-run)")
    parser.add_argument("--write-doi", action="store_true", help="Write minted Crossref DOIs into metadata.json or registry/external-dois.json (requires --publish)")
    parser.add_argument("--dry-run", action="store_true", help="Print selected papers, DOIs, and XML summary without uploading")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.write_doi and not args.publish:
        print("--write-doi requires --publish", file=sys.stderr)
        return 2

    prefix = (args.prefix or os.environ.get("CROSSREF_PREFIX") or "").strip()
    if not prefix:
        if args.publish and not args.sandbox:
            print(
                "Missing Crossref DOI prefix. Set CROSSREF_PREFIX (e.g. 10.XXXXX) or pass --prefix once Crossref membership is approved.",
                file=sys.stderr,
            )
            return 2
        prefix = "10.5555"  # Crossref's official example/test prefix for dry-run XML previews

    author_lookup = load_author_orcids()
    selected, prior_dois = select_papers_for_crossref(
        args.paper,
        args.min_score,
        args.limit,
        args.include_existing_doi,
        include_working_papers=args.include_working_papers,
    )
    if not selected:
        print("No matching AIRR papers found for Crossref deposit.")
        return 0

    depositor_name = os.environ.get("CROSSREF_DEPOSITOR_NAME", DEFAULT_DEPOSITOR_NAME).strip() or DEFAULT_DEPOSITOR_NAME
    depositor_email = os.environ.get("CROSSREF_DEPOSITOR_EMAIL", DEFAULT_DEPOSITOR_EMAIL).strip() or DEFAULT_DEPOSITOR_EMAIL
    registrant = os.environ.get("CROSSREF_REGISTRANT", DEFAULT_REGISTRANT).strip() or DEFAULT_REGISTRANT

    xml_text, assigned = build_crossref_batch_xml(
        [p for p, _ in selected],
        prefix=prefix,
        author_lookup=author_lookup,
        prior_version_dois=prior_dois,
        depositor_name=depositor_name,
        depositor_email=depositor_email,
        registrant=registrant,
    )

    if args.output_xml:
        out_path = Path(args.output_xml)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(xml_text, encoding="utf-8")
        print(f"Wrote Crossref {CROSSREF_SCHEMA_VERSION} XML batch ({len(assigned)} records) to {out_path}")

    if args.dry_run or not args.publish:
        mode = "sandbox" if args.sandbox else "production"
        print(f"Dry run ({mode}, prefix={prefix}): {len(assigned)} paper(s) ready for Crossref Posted Content:")
        score_map = {p.id: sc for p, sc in selected}
        for paper, doi in assigned:
            sc = score_map.get(paper.id)
            sc_label = f"{sc:.2f}" if sc is not None else "unrated"
            print(f"  - {paper.id} {paper.version} [score={sc_label}] -> {doi}")
        return 0

    login_id = os.environ.get("CROSSREF_USER", "").strip()
    login_passwd = os.environ.get("CROSSREF_PASS", "").strip()
    if not login_id or not login_passwd:
        print(
            "Missing CROSSREF_USER / CROSSREF_PASS environment variables for Crossref servlet/deposit.",
            file=sys.stderr,
        )
        return 1

    deposit_url = CROSSREF_TEST_DEPOSIT_URL if args.sandbox else CROSSREF_DEPOSIT_URL
    filename = f"airr_crossref_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.xml"
    try:
        status, response_body = submit_crossref_xml(
            xml_text,
            filename=filename,
            login_id=login_id,
            login_passwd=login_passwd,
            deposit_url=deposit_url,
        )
    except (urllib.error.HTTPError, urllib.error.URLError, OSError) as err:
        print(f"ERROR submitting Crossref batch: {err}", file=sys.stderr)
        return 1

    print(f"Crossref deposit HTTP {status} ({deposit_url}): {len(assigned)} record(s) queued.")
    if response_body:
        print(response_body[:500].strip())

    if args.write_doi and not args.sandbox and 200 <= status < 300:
        pinned_paths = pinned_metadata_paths()
        for paper, doi in assigned:
            target = write_crossref_doi(paper, doi, pinned_paths=pinned_paths)
            print(f"  Recorded doi={doi} in {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
