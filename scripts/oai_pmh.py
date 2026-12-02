# SPDX-License-Identifier: AGPL-3.0-or-later
"""Native, zero-dependency OAI-PMH 2.0 responder & static snapshot exporter for AIRR.SCIENCE.

Enables direct, zero-cost scholarly harvesting by BASE (Bielefeld), CORE (Open University),
OpenAIRE, and OpenAlex without relying on Zenodo or third-party repositories.

Supports all 6 OAI-PMH 2.0 verbs:
  - Identify
  - ListMetadataFormats (oai_dc)
  - ListSets (accepted, working_papers, technical_notes, subject:<slug>)
  - ListIdentifiers
  - ListRecords
  - GetRecord

Can be mounted directly in a WSGI/HTTP service (e.g. /oai2d on submit.airr.science) or run standalone:
  python scripts/oai_pmh.py --serve --port 8099
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import re
from urllib.parse import parse_qs, urlparse
import xml.etree.ElementTree as ET

from arklib import ark_for, ark_global_url, load_ark_config
from arrlib import ROOT, apply_external_dois, discover_papers, load_external_dois
from texlib import plain_text


OAI_NS = "http://www.openarchives.org/OAI/2.0/"
OAI_DC_NS = "http://www.openarchives.org/OAI/2.0/oai_dc/"
DC_NS = "http://purl.org/dc/elements/1.1/"
OAI_ID_NS = "http://www.openarchives.org/OAI/2.0/oai-identifier"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"

REPO_NAME = "AIRR.SCIENCE — Archive for Independent & Rigorous Research"
ADMIN_EMAIL = "editor@airr.science"
REPO_DOMAIN = "airr.science"
SITE_ROOT = "https://airr.science"
DEFAULT_PAGE_SIZE = 100

LICENSE_URLS = {
    "CC-BY-4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC-BY-SA-4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "MIT": "https://opensource.org/licenses/MIT",
    "Apache-2.0": "https://www.apache.org/licenses/LICENSE-2.0",
}


def _subject_slug(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", label.strip().lower()).strip("-") or "general"


def oai_identifier(paper_id: str, version: str) -> str:
    return f"oai:{REPO_DOMAIN}:{paper_id}:{version}"


def normalize_records_from_catalogue(
    records: list[dict],
    *,
    site_root: str = SITE_ROOT,
    ark_config: dict[str, str] | None = None,
) -> list[dict]:
    """Normalize AIRR catalog/metadata dicts into lightweight OAI-PMH record objects."""
    normalized: list[dict] = []
    root_url = site_root.rstrip("/")
    for rec in records:
        if isinstance(rec.get("archival_source"), dict):
            continue
        pid = str(rec.get("id") or "")
        ver = str(rec.get("version") or "v1")
        if not pid:
            continue
        status = str(rec.get("status") or "accepted")
        rec_type = str(rec.get("record_type") or "paper")
        route = "notes" if rec_type == "technical_note" else "papers"
        canonical_url = f"{root_url}/{route}/{pid}/"
        version_url = f"{canonical_url}versions/{ver}/"
        pdf_url = f"{version_url}{pid}-{ver}.pdf"
        date_str = str(rec.get("date") or "2026-01-01")[:10]
        subjects = [str(s) for s in (rec.get("subjects") or []) if s]
        sets: list[str] = []
        if status == "working_paper":
            sets.append("working_papers")
        elif rec_type == "technical_note":
            sets.append("technical_notes")
        elif status in {"accepted", "corrected"}:
            sets.append("accepted")
        for subj in subjects:
            sets.append(f"subject:{_subject_slug(subj)}")
        ark = ark_for(pid, ver, ark_config)
        doi = str(rec.get("doi") or "").strip()
        authors = [
            str(a.get("name") if isinstance(a, dict) else a)
            for a in (rec.get("authors") or [])
            if (a.get("name") if isinstance(a, dict) else a)
        ]
        lic = str((rec.get("licenses") or {}).get("manuscript") or "CC-BY-4.0")
        normalized.append(
            {
                "oai_id": oai_identifier(pid, ver),
                "id": pid,
                "version": ver,
                "datestamp": date_str,
                "deleted": status == "withdrawn",
                "status": status,
                "record_type": rec_type,
                "sets": list(dict.fromkeys(sets)),
                "title": plain_text(str(rec.get("title") or "")),
                "creators": authors or ["Anonymous"],
                "subjects": subjects,
                "description": plain_text(str(rec.get("abstract") or "")),
                "date": date_str,
                "canonical_url": canonical_url,
                "version_url": version_url,
                "pdf_url": pdf_url,
                "ark": ark,
                "ark_url": ark_global_url(ark, ark_config) if ark else "",
                "doi": doi,
                "rights": LICENSE_URLS.get(lic, lic),
            }
        )
    normalized.sort(key=lambda r: (r["datestamp"], r["oai_id"]))
    return normalized


def _register_namespaces() -> None:
    ET.register_namespace("", OAI_NS)
    ET.register_namespace("xsi", XSI_NS)
    ET.register_namespace("oai_dc", OAI_DC_NS)
    ET.register_namespace("dc", DC_NS)


def _envelope(base_url: str, params: dict[str, str], response_date: str | None = None) -> ET.Element:
    _register_namespaces()
    root = ET.Element(
        f"{{{OAI_NS}}}OAI-PMH",
        {f"{{{XSI_NS}}}schemaLocation": f"{OAI_NS} http://www.openarchives.org/OAI/2.0/OAI-PMH.xsd"},
    )
    ET.SubElement(root, f"{{{OAI_NS}}}responseDate").text = (
        response_date or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    )
    req_attrs = {k: v for k, v in params.items() if k in {"verb", "identifier", "metadataPrefix", "from", "until", "set", "resumptionToken"}}
    req_el = ET.SubElement(root, f"{{{OAI_NS}}}request", req_attrs)
    req_el.text = base_url
    return root


def _error_xml(base_url: str, params: dict[str, str], code: str, message: str, response_date: str | None = None) -> str:
    root = _envelope(base_url, {} if code in {"badVerb", "badArgument"} else params, response_date=response_date)
    err = ET.SubElement(root, f"{{{OAI_NS}}}error", {"code": code})
    err.text = message
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8") + "\n"


def _append_header(parent: ET.Element, rec: dict) -> None:
    attrs = {"status": "deleted"} if rec["deleted"] else {}
    hdr = ET.SubElement(parent, f"{{{OAI_NS}}}header", attrs)
    ET.SubElement(hdr, f"{{{OAI_NS}}}identifier").text = rec["oai_id"]
    ET.SubElement(hdr, f"{{{OAI_NS}}}datestamp").text = rec["datestamp"]
    for spec in rec["sets"]:
        ET.SubElement(hdr, f"{{{OAI_NS}}}setSpec").text = spec


def _append_oai_dc(parent: ET.Element, rec: dict) -> None:
    md = ET.SubElement(parent, f"{{{OAI_NS}}}metadata")
    dc = ET.SubElement(
        md,
        f"{{{OAI_DC_NS}}}dc",
        {f"{{{XSI_NS}}}schemaLocation": f"{OAI_DC_NS} http://www.openarchives.org/OAI/2.0/oai_dc.xsd"},
    )
    ET.SubElement(dc, f"{{{DC_NS}}}title").text = rec["title"]
    for creator in rec["creators"]:
        ET.SubElement(dc, f"{{{DC_NS}}}creator").text = creator
    for subject in rec["subjects"]:
        ET.SubElement(dc, f"{{{DC_NS}}}subject").text = subject
    if rec["description"]:
        ET.SubElement(dc, f"{{{DC_NS}}}description").text = rec["description"]
    ET.SubElement(dc, f"{{{DC_NS}}}publisher").text = "AIRR.SCIENCE"
    ET.SubElement(dc, f"{{{DC_NS}}}date").text = rec["date"]
    type_label = (
        "Technical Note"
        if rec["record_type"] == "technical_note"
        else ("Working Paper" if rec["status"] == "working_paper" else "Preprint")
    )
    ET.SubElement(dc, f"{{{DC_NS}}}type").text = type_label
    ET.SubElement(dc, f"{{{DC_NS}}}format").text = "application/pdf"
    ET.SubElement(dc, f"{{{DC_NS}}}identifier").text = rec["version_url"]
    ET.SubElement(dc, f"{{{DC_NS}}}identifier").text = rec["canonical_url"]
    ET.SubElement(dc, f"{{{DC_NS}}}identifier").text = rec["pdf_url"]
    if rec["ark"]:
        ET.SubElement(dc, f"{{{DC_NS}}}identifier").text = rec["ark"]
        if rec["ark_url"]:
            ET.SubElement(dc, f"{{{DC_NS}}}identifier").text = rec["ark_url"]
    if rec["doi"]:
        ET.SubElement(dc, f"{{{DC_NS}}}identifier").text = f"https://doi.org/{rec['doi']}"
    ET.SubElement(dc, f"{{{DC_NS}}}language").text = "eng"
    ET.SubElement(dc, f"{{{DC_NS}}}rights").text = rec["rights"]


def _parse_token(token: str) -> tuple[int, str, str, str, str] | None:
    parts = token.split("|")
    if len(parts) != 5:
        return None
    try:
        offset = int(parts[0])
    except ValueError:
        return None
    if offset < 0:
        return None
    return offset, parts[1], parts[2], parts[3], parts[4]


def handle_oai_request(
    params: dict[str, str],
    records: list[dict],
    *,
    base_url: str = f"{SITE_ROOT}/oai2d",
    page_size: int = DEFAULT_PAGE_SIZE,
    response_date: str | None = None,
) -> str:
    """Process an OAI-PMH 2.0 query dict and return a complete UTF-8 XML response string."""
    verb = (params.get("verb") or "").strip()
    if not verb:
        return _error_xml(base_url, params, "badVerb", "Missing OAI-PMH verb.", response_date)

    if verb == "Identify":
        root = _envelope(base_url, params, response_date)
        ident = ET.SubElement(root, f"{{{OAI_NS}}}Identify")
        ET.SubElement(ident, f"{{{OAI_NS}}}repositoryName").text = REPO_NAME
        ET.SubElement(ident, f"{{{OAI_NS}}}baseURL").text = base_url
        ET.SubElement(ident, f"{{{OAI_NS}}}protocolVersion").text = "2.0"
        ET.SubElement(ident, f"{{{OAI_NS}}}adminEmail").text = ADMIN_EMAIL
        earliest = min((r["datestamp"] for r in records), default="2026-08-01")
        ET.SubElement(ident, f"{{{OAI_NS}}}earliestDatestamp").text = earliest
        ET.SubElement(ident, f"{{{OAI_NS}}}deletedRecord").text = "persistent"
        ET.SubElement(ident, f"{{{OAI_NS}}}granularity").text = "YYYY-MM-DD"
        desc = ET.SubElement(ident, f"{{{OAI_NS}}}description")
        oid = ET.SubElement(
            desc,
            f"{{{OAI_ID_NS}}}oai-identifier",
            {f"{{{XSI_NS}}}schemaLocation": f"{OAI_ID_NS} http://www.openarchives.org/OAI/2.0/oai-identifier.xsd"},
        )
        ET.SubElement(oid, f"{{{OAI_ID_NS}}}scheme").text = "oai"
        ET.SubElement(oid, f"{{{OAI_ID_NS}}}repositoryIdentifier").text = REPO_DOMAIN
        ET.SubElement(oid, f"{{{OAI_ID_NS}}}delimiter").text = ":"
        ET.SubElement(oid, f"{{{OAI_ID_NS}}}sampleIdentifier").text = f"oai:{REPO_DOMAIN}:ARR-2026-EXAMPLE:v1"
        ET.indent(root, space="  ")
        return ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8") + "\n"

    if verb == "ListMetadataFormats":
        if "identifier" in params:
            if not any(r["oai_id"] == params["identifier"] for r in records):
                return _error_xml(base_url, params, "idDoesNotExist", "Unknown identifier.", response_date)
        root = _envelope(base_url, params, response_date)
        lmf = ET.SubElement(root, f"{{{OAI_NS}}}ListMetadataFormats")
        mf = ET.SubElement(lmf, f"{{{OAI_NS}}}metadataFormat")
        ET.SubElement(mf, f"{{{OAI_NS}}}metadataPrefix").text = "oai_dc"
        ET.SubElement(mf, f"{{{OAI_NS}}}schema").text = "http://www.openarchives.org/OAI/2.0/oai_dc.xsd"
        ET.SubElement(mf, f"{{{OAI_NS}}}metadataNamespace").text = OAI_DC_NS
        ET.indent(root, space="  ")
        return ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8") + "\n"

    if verb == "ListSets":
        root = _envelope(base_url, params, response_date)
        ls = ET.SubElement(root, f"{{{OAI_NS}}}ListSets")
        seen: dict[str, str] = {
            "accepted": "Accepted AIRR Collection",
            "working_papers": "Working Papers",
            "technical_notes": "Technical Notes",
        }
        for rec in records:
            for subj in rec["subjects"]:
                seen.setdefault(f"subject:{_subject_slug(subj)}", f"Subject: {subj}")
        for spec, name in sorted(seen.items()):
            s_el = ET.SubElement(ls, f"{{{OAI_NS}}}set")
            ET.SubElement(s_el, f"{{{OAI_NS}}}setSpec").text = spec
            ET.SubElement(s_el, f"{{{OAI_NS}}}setName").text = name
        ET.indent(root, space="  ")
        return ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8") + "\n"

    if verb == "GetRecord":
        ident = (params.get("identifier") or "").strip()
        prefix = (params.get("metadataPrefix") or "").strip()
        if not ident or not prefix:
            return _error_xml(base_url, params, "badArgument", "GetRecord requires identifier and metadataPrefix.", response_date)
        if prefix != "oai_dc":
            return _error_xml(base_url, params, "cannotDisseminateFormat", f"Unsupported metadataPrefix: {prefix}", response_date)
        match = next((r for r in records if r["oai_id"] == ident), None)
        if not match:
            return _error_xml(base_url, params, "idDoesNotExist", f"Unknown identifier: {ident}", response_date)
        root = _envelope(base_url, params, response_date)
        gr = ET.SubElement(root, f"{{{OAI_NS}}}GetRecord")
        rec_el = ET.SubElement(gr, f"{{{OAI_NS}}}record")
        _append_header(rec_el, match)
        if not match["deleted"]:
            _append_oai_dc(rec_el, match)
        ET.indent(root, space="  ")
        return ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8") + "\n"

    if verb in {"ListIdentifiers", "ListRecords"}:
        token = (params.get("resumptionToken") or "").strip()
        if token:
            parsed = _parse_token(token)
            if parsed is None:
                return _error_xml(base_url, params, "badResumptionToken", "Invalid resumptionToken.", response_date)
            offset, prefix, from_d, until_d, set_spec = parsed
        else:
            offset = 0
            prefix = (params.get("metadataPrefix") or "").strip()
            from_d = (params.get("from") or "").strip()[:10]
            until_d = (params.get("until") or "").strip()[:10]
            set_spec = (params.get("set") or "").strip()
            if not prefix:
                return _error_xml(base_url, params, "badArgument", f"{verb} requires metadataPrefix.", response_date)
        if prefix != "oai_dc":
            return _error_xml(base_url, params, "cannotDisseminateFormat", f"Unsupported metadataPrefix: {prefix}", response_date)

        filtered = [
            r
            for r in records
            if (not from_d or r["datestamp"] >= from_d)
            and (not until_d or r["datestamp"] <= until_d)
            and (not set_spec or set_spec in r["sets"])
        ]
        if not filtered:
            return _error_xml(base_url, params, "noRecordsMatch", "No records match the requested criteria.", response_date)

        page = filtered[offset : offset + page_size]
        root = _envelope(base_url, params, response_date)
        container = ET.SubElement(root, f"{{{OAI_NS}}}{verb}")
        for rec in page:
            if verb == "ListIdentifiers":
                _append_header(container, rec)
            else:
                rec_el = ET.SubElement(container, f"{{{OAI_NS}}}record")
                _append_header(rec_el, rec)
                if not rec["deleted"]:
                    _append_oai_dc(rec_el, rec)

        next_offset = offset + page_size
        if next_offset < len(filtered):
            rt = ET.SubElement(
                container,
                f"{{{OAI_NS}}}resumptionToken",
                {"completeListSize": str(len(filtered)), "cursor": str(offset)},
            )
            rt.text = f"{next_offset}|{prefix}|{from_d}|{until_d}|{set_spec}"
        elif token:
            ET.SubElement(
                container,
                f"{{{OAI_NS}}}resumptionToken",
                {"completeListSize": str(len(filtered)), "cursor": str(offset)},
            )
        ET.indent(root, space="  ")
        return ET.tostring(root, encoding="utf-8", xml_declaration=True).decode("utf-8") + "\n"

    return _error_xml(base_url, params, "badVerb", f"Illegal OAI-PMH verb: {verb}", response_date)


def write_static_oai_snapshots(
    output_dir: Path,
    catalogue_records: list[dict],
    *,
    site_root: str = SITE_ROOT,
    ark_config: dict[str, str] | None = None,
) -> list[Path]:
    """Write static OAI-PMH discovery snapshots (oai/identify.xml & oai/list-sets.xml) for GitHub Pages."""
    oai_records = normalize_records_from_catalogue(catalogue_records, site_root=site_root, ark_config=ark_config)
    oai_dir = output_dir / "oai"
    oai_dir.mkdir(parents=True, exist_ok=True)
    base_url = f"{site_root.rstrip('/')}/oai/identify.xml"
    written: list[Path] = []
    for fname, params in (
        ("identify.xml", {"verb": "Identify"}),
        ("list-sets.xml", {"verb": "ListSets"}),
        ("list-metadata-formats.xml", {"verb": "ListMetadataFormats"}),
    ):
        target = oai_dir / fname
        target.write_text(handle_oai_request(params, oai_records, base_url=base_url), encoding="utf-8")
        written.append(target)
    return written


def _load_local_records(catalog_json: Path | None = None) -> list[dict]:
    ark_cfg = load_ark_config()
    if catalog_json and catalog_json.is_file():
        raw = json.loads(catalog_json.read_text(encoding="utf-8"))
        return normalize_records_from_catalogue(raw, ark_config=ark_cfg)
    papers = apply_external_dois(discover_papers(), load_external_dois())
    return normalize_records_from_catalogue([p.metadata for p in papers], ark_config=ark_cfg)


def serve_oai(host: str, port: int, *, base_url: str, catalog_json: Path | None = None) -> None:
    records = _load_local_records(catalog_json)

    class OAIHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            qs = {k: v[0] for k, v in parse_qs(parsed.query).items() if v}
            xml_body = handle_oai_request(qs, records, base_url=base_url).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/xml; charset=utf-8")
            self.send_header("Content-Length", str(len(xml_body)))
            self.end_headers()
            self.wfile.write(xml_body)

    server = HTTPServer((host, port), OAIHandler)
    print(f"Serving AIRR.SCIENCE OAI-PMH 2.0 ({len(records)} records) on http://{host}:{port}/oai2d")
    server.serve_forever()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="AIRR.SCIENCE native OAI-PMH 2.0 responder.")
    parser.add_argument("--serve", action="store_true", help="Run standalone HTTP OAI-PMH 2.0 server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8099)
    parser.add_argument("--base-url", default="https://submit.airr.science/oai2d")
    parser.add_argument("--catalog", default="", help="Optional path to catalog.json")
    parser.add_argument("--verb", default="", help="Run a single OAI-PMH verb on stdout (e.g. Identify)")
    args = parser.parse_args(argv)
    cat_path = Path(args.catalog) if args.catalog else None
    if args.serve:
        serve_oai(args.host, args.port, base_url=args.base_url, catalog_json=cat_path)
        return 0
    if args.verb:
        records = _load_local_records(cat_path)
        print(handle_oai_request({"verb": args.verb, "metadataPrefix": "oai_dc"}, records, base_url=args.base_url))
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
