# SPDX-License-Identifier: AGPL-3.0-or-later
"""Enforce AIRR.SCIENCE visual presentation and PDF branding standards on new versions.

Checks ONLY newly added or modified public versions (never breaks historical records):
  1. Bold, prominent Page-1 vertical left-margin branding stamp:
       AIRR.SCIENCE  ·  <ARR_ID> v1  [<Subject>]  <Date>
     - Located strictly in the left margin (x0 < 52 pt)
     - Rotated vertical (bottom-to-top or top-to-bottom)
     - Contains both "AIRR.SCIENCE" and exact <ARR_ID>
     - Prominent font size >= 13.0 pt AND bold typeface
  2. Never contains the invalid checksum-failing ORCID 0009-0006-7494-9040.
  3. When Lluis Eriksson is an author:
     - Page 1 displays Östersund, Sweden affiliation and editor@airr.science
     - Page 1 does NOT display Barcelona as affiliation
     - metadata.json author affiliation includes Östersund, Sweden
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

from arrlib import ROOT, discover_papers, select_paper
from check_new_publication_ratings import added_metadata

MIN_STAMP_FONT_PT = 13.0
MAX_STAMP_LEFT_X_PT = 52.0
BROKEN_ORCID = "0009-0006-7494-9040"


def _is_bold_span(span: dict) -> bool:
    font_lower = str(span.get("font") or "").lower()
    if any(tok in font_lower for tok in ("bold", "-bd", "tibo", "hebo", "cobo", "heavy", "demi", "semi", "bx")):
        return True
    flags = int(span.get("flags") or 0)
    # PyMuPDF font flag bit 4 (value 16) denotes bold
    return bool(flags & 16)


def inspect_page1_stamp(pdf_path: pathlib.Path, arr_id: str) -> tuple[bool, str]:
    """Inspect Page 1 of pdf_path for the mandatory bold vertical left-margin AIRR.SCIENCE stamp.

    Returns (passed, diagnostic_message).
    """
    import fitz

    doc = fitz.open(str(pdf_path))
    try:
        if len(doc) < 1:
            return False, "PDF has 0 pages"
        p0 = doc[0]
        # Group vertical left-margin spans by rounded x0 bucket (within 4 pt) so
        # multi-span stamps (e.g., separate spans per word or symbol) are evaluated together.
        buckets: dict[int, list[dict]] = {}
        weak_candidates: list[str] = []

        for block in p0.get_text("dict").get("blocks", []):
            for line in block.get("lines", []):
                direction = line.get("dir", (1.0, 0.0))
                is_vertical = abs(direction[1]) > 0.8 and abs(direction[0]) < 0.2
                if not is_vertical:
                    continue
                x0 = float(line["bbox"][0])
                if x0 >= MAX_STAMP_LEFT_X_PT:
                    continue
                bucket_key = round(x0 / 4.0)
                for span in line.get("spans", []):
                    buckets.setdefault(bucket_key, []).append(span)

        for _bkey, spans in sorted(buckets.items()):
            joined = " ".join(str(s.get("text") or "").strip() for s in spans if str(s.get("text") or "").strip())
            upper = joined.upper()
            if "AIRR.SCIENCE" in upper and arr_id.upper() in upper:
                relevant = [
                    s for s in spans
                    if any(tok in str(s.get("text") or "").upper() for tok in ("AIRR", arr_id.upper()[:8], "2026"))
                ] or spans
                max_size = max(float(s.get("size") or 0.0) for s in relevant)
                any_bold = any(_is_bold_span(s) for s in relevant)
                if max_size >= MIN_STAMP_FONT_PT and any_bold:
                    return True, f"OK ({max_size:.1f}pt bold, text='{joined[:72]}')"
                reasons = []
                if max_size < MIN_STAMP_FONT_PT:
                    reasons.append(f"font size {max_size:.1f}pt < {MIN_STAMP_FONT_PT:.1f}pt")
                if not any_bold:
                    fonts = sorted({str(s.get("font") or "?") for s in relevant})
                    reasons.append(f"non-bold font {fonts}")
                weak_candidates.append(f"{'; '.join(reasons)} ['{joined[:60]}']")
            elif "AIRR" in upper or arr_id.upper() in upper:
                max_size = max((float(s.get("size") or 0.0) for s in spans), default=0.0)
                weak_candidates.append(
                    f"non-standard format (must include 'AIRR.SCIENCE' and '{arr_id}', {max_size:.1f}pt): '{joined[:60]}'"
                )

        if weak_candidates:
            return False, "weak/non-standard left-margin stamp: " + " | ".join(weak_candidates)
        return False, "missing bold vertical left-margin AIRR.SCIENCE stamp on Page 1"
    finally:
        doc.close()


def _is_lluis_author(metadata: dict) -> bool:
    for author in metadata.get("authors") or []:
        name = str(author.get("name") or "").strip().lower()
        if "lluis eriksson" in name:
            return True
    return False


def check_pdf_file(
    pdf_path: pathlib.Path,
    arr_id: str,
    *,
    metadata: dict | None = None,
    paper_rel_dir: str = "",
) -> list[str]:
    """Validate a single PDF (and optional metadata) against AIRR.SCIENCE presentation rules."""
    import fitz

    errors: list[str] = []
    fix_hint = (
        f"Fix with: python scripts/stamp_airr_pdf.py --paper-dir {paper_rel_dir}"
        if paper_rel_dir
        else f"Fix with: python scripts/stamp_airr_pdf.py --src {pdf_path} --arr-id {arr_id}"
    )

    if not pdf_path.is_file():
        return [f"{arr_id}: missing paper.pdf at {pdf_path}"]

    is_external_pdf_deposit = bool(
        metadata
        and metadata.get("source_of_truth") == "paper.pdf"
        and not _is_lluis_author(metadata)
    )
    if not is_external_pdf_deposit:
        stamp_ok, stamp_detail = inspect_page1_stamp(pdf_path, arr_id)
        if not stamp_ok:
            errors.append(
                f"{arr_id}: Page-1 vertical left-margin branding stamp failed ({stamp_detail}). "
                f"Required: bold >= {MIN_STAMP_FONT_PT:.1f}pt serif vertical 'AIRR.SCIENCE  ·  {arr_id} v1  [<Subject>]  <Date>' "
                f"at left margin x < {MAX_STAMP_LEFT_X_PT:.0f}pt (no horizontal top banners, no tiny 8-10pt stamps). {fix_hint}"
            )

    doc = fitz.open(str(pdf_path))
    try:
        p0_text = doc[0].get_text() if len(doc) > 0 else ""
        full_text = "\n".join(page.get_text() for page in doc)
    finally:
        doc.close()

    if BROKEN_ORCID in full_text:
        errors.append(
            f"{arr_id}: PDF contains broken/unverified ORCID '{BROKEN_ORCID}' (fails ISO 7064 checksum / 404); remove it."
        )

    if metadata and _is_lluis_author(metadata):
        # Check Page 1 author identity hygiene
        if not re.search(r"[ÖO]stersund", p0_text, flags=re.IGNORECASE) or "sweden" not in p0_text.lower():
            errors.append(
                f"{arr_id}: Page 1 must display Lluis Eriksson's affiliation 'Independent Researcher, Östersund, Sweden' "
                f"(found neither Östersund nor Sweden on Page 1; avoid bare amsart header without affiliation)."
            )
        if "editor@airr.science" not in p0_text.lower():
            errors.append(
                f"{arr_id}: Page 1 must display contact email 'editor@airr.science' in the author block."
            )
        if re.search(r"\bBarcelona\b", p0_text, flags=re.IGNORECASE):
            errors.append(
                f"{arr_id}: Page 1 contains forbidden affiliation 'Barcelona'; must be 'Independent Researcher, Östersund, Sweden'."
            )
        for author in metadata.get("authors") or []:
            if "lluis eriksson" in str(author.get("name") or "").lower():
                aff = str(author.get("affiliation") or "")
                if not re.search(r"[ÖO]stersund", aff, flags=re.IGNORECASE) or "sweden" not in aff.lower():
                    errors.append(
                        f"{arr_id}: metadata.json affiliation for Lluis Eriksson must be "
                        f"'Independent Researcher, Östersund, Sweden' (got {aff!r})."
                    )
                if "barcelona" in aff.lower():
                    errors.append(
                        f"{arr_id}: metadata.json affiliation contains forbidden city 'Barcelona'."
                    )
                if str(author.get("orcid") or "").strip() == BROKEN_ORCID:
                    errors.append(
                        f"{arr_id}: metadata.json contains broken ORCID '{BROKEN_ORCID}'; remove it."
                    )

    return errors


def presentation_errors(papers) -> list[str]:
    """Validate presentation standards for all given newly added/modified Paper records."""
    errors: list[str] = []
    for paper in papers:
        if paper.metadata.get("status") == "withdrawn":
            continue
        pdf_path = paper.path / "paper.pdf"
        if not pdf_path.is_file():
            # Source-only records without a committed PDF are skipped until PDF exists
            continue
        try:
            rel = str(paper.path.relative_to(ROOT)).replace("\\", "/")
        except ValueError:
            rel = str(paper.path)
        errors.extend(check_pdf_file(pdf_path, paper.id, metadata=paper.metadata, paper_rel_dir=rel))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--base", help="Base Git commit SHA for diff-scoped PR/push validation")
    scope.add_argument("--paper-id", help="Validate a single AIRR paper ID in the repository")
    scope.add_argument("--pdf", type=pathlib.Path, help="Standalone PDF file to validate directly")
    parser.add_argument("--version", default="", help="Optional version for --paper-id")
    parser.add_argument("--arr-id", default="", help="Required with --pdf: expected ARR-YYYY-... identifier")
    args = parser.parse_args()

    if args.pdf:
        if not args.arr_id:
            parser.error("--arr-id is required when using --pdf")
        errs = check_pdf_file(args.pdf, args.arr_id)
        for err in errs:
            print(err, file=sys.stderr)
        if errs:
            return 1
        print(f"PDF presentation gate PASSED: {args.pdf} ({args.arr_id})")
        return 0

    if args.paper_id:
        all_papers = discover_papers()
        papers = [select_paper(all_papers, args.paper_id, args.version or None)]
    else:
        added = added_metadata(args.base)
        if not added:
            print("PDF presentation gate: 0 new/modified paper versions checked.")
            return 0
        all_papers = discover_papers()
        papers = [p for p in all_papers if (p.path / "metadata.json").resolve() in added]

    errs = presentation_errors(papers)
    for err in errs:
        print(err, file=sys.stderr)
    if errs:
        return 1
    print(f"PDF presentation gate PASSED: {len(papers)} version(s) checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
