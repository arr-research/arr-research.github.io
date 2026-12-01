# SPDX-License-Identifier: AGPL-3.0-or-later
"""Canonical Page-1 left-margin vertical branding stamper for AIRR.SCIENCE PDFs.

Applies the official arXiv-style bold serif vertical archive stamp along the left
margin of Page 1:

    AIRR.SCIENCE  ·  <ARR_ID> <version>  [<ShortSubject>]  <D Mon YYYY>

Default visual specification:
  - Font: bold serif (DejaVuSerif-Bold via matplotlib+pypdf; Times-Bold fallback via PyMuPDF)
  - Size: 16.5 pt (auto-scaled down to >= 14.5 pt only for long strings > 64 chars)
  - Color: #4a4a4a
  - Position: x = 0.36 in from left edge, centered vertically (y = 50%), rotated 90 deg CCW

Usage:
  python scripts/stamp_airr_pdf.py --paper-dir papers/2026/12/XX/ARR-2026-...
  python scripts/stamp_airr_pdf.py --src main.pdf --dst paper.pdf \\
      --arr-id ARR-2026-... --subject "Mathematics" --date 2026-12-01
"""
from __future__ import annotations

import argparse
import datetime
import io
import json
import pathlib
import sys


def format_stamp_text(arr_id: str, subject_label: str, pub_date: str, version: str = "v1") -> str:
    """Build the canonical Page-1 vertical archive branding string."""
    dt = datetime.date.fromisoformat(pub_date[:10])
    date_str = f"{dt.day} {dt.strftime('%b %Y')}"
    short_subj = (subject_label or "Research").split(";")[0].split(",")[0].strip()
    if len(short_subj) > 22:
        short_subj = short_subj[:19].rstrip() + "..."
    ver = version.strip() or "v1"
    return f"AIRR.SCIENCE  \u00b7  {arr_id.strip()} {ver}  [{short_subj}]  {date_str}"


def compute_font_size(stamp_text: str) -> float:
    """Return prominent bold font size (16.5pt default, >= 14.5pt for long strings)."""
    if len(stamp_text) <= 64:
        return 16.5
    return max(14.5, 16.5 * (64.0 / len(stamp_text)))


def _has_existing_valid_stamp(pdf_path: pathlib.Path, arr_id: str) -> bool:
    """Detect whether Page 1 already carries a valid bold left-margin AIRR.SCIENCE stamp."""
    try:
        from check_pdf_presentation import inspect_page1_stamp
    except ImportError:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        from check_pdf_presentation import inspect_page1_stamp
    ok, _detail = inspect_page1_stamp(pdf_path, arr_id)
    return ok


def _stamp_with_matplotlib_pypdf(src_pdf: pathlib.Path, dst_pdf: pathlib.Path, stamp_text: str, font_sz: float) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from pypdf import PdfReader, PdfWriter

    reader = PdfReader(str(src_pdf))
    writer = PdfWriter()
    page0 = reader.pages[0]
    w_pt = float(page0.mediabox.width)
    h_pt = float(page0.mediabox.height)

    fig = plt.figure(figsize=(w_pt / 72.0, h_pt / 72.0))
    fig.patch.set_alpha(0.0)
    x_frac = (0.36 * 72.0) / w_pt
    fig.text(
        x_frac,
        0.50,
        stamp_text,
        rotation=90,
        rotation_mode="anchor",
        ha="center",
        va="center",
        fontfamily="serif",
        fontweight="bold",
        fontsize=font_sz,
        color="#4a4a4a",
    )
    buf = io.BytesIO()
    fig.savefig(buf, format="pdf", transparent=True)
    plt.close(fig)
    buf.seek(0)

    overlay_page = PdfReader(buf).pages[0]
    page0.merge_page(overlay_page)
    writer.add_page(page0)
    for page in reader.pages[1:]:
        writer.add_page(page)

    tmp_dst = dst_pdf.with_suffix(".stamped.tmp.pdf")
    with tmp_dst.open("wb") as fh:
        writer.write(fh)
    tmp_dst.replace(dst_pdf)


def _stamp_with_pymupdf(src_pdf: pathlib.Path, dst_pdf: pathlib.Path, stamp_text: str, font_sz: float) -> None:
    import fitz

    doc = fitz.open(str(src_pdf))
    try:
        page0 = doc[0]
        rect = page0.rect
        font_name = "tibo"  # Standard PDF Base-14 Times-Bold
        text_width = fitz.get_text_length(stamp_text, fontname=font_name, fontsize=font_sz)
        # Baseline at x = 0.36 in (shifted slightly right of center so visual glyph center sits near 0.36 in)
        x_pt = 0.36 * 72.0 + font_sz * 0.32
        y_pt = (rect.height + text_width) / 2.0
        gray = 0x4A / 255.0
        page0.insert_text(
            fitz.Point(x_pt, y_pt),
            stamp_text,
            fontname=font_name,
            fontsize=font_sz,
            rotate=90,
            color=(gray, gray, gray),
            overlay=True,
        )
        tmp_dst = dst_pdf.with_suffix(".stamped.tmp.pdf")
        doc.save(str(tmp_dst), deflate=True)
    finally:
        doc.close()
    tmp_dst.replace(dst_pdf)


def stamp_airr_margin_pdf(
    src_pdf: pathlib.Path,
    dst_pdf: pathlib.Path,
    arr_id: str,
    subject_label: str,
    pub_date: str,
    *,
    version: str = "v1",
    force: bool = False,
    backend: str = "auto",
) -> str:
    """Stamp Page 1 left margin of src_pdf and write result to dst_pdf.

    Returns the exact stamp text applied (or 'ALREADY_STAMPED' if skipped).
    """
    src_pdf = pathlib.Path(src_pdf)
    dst_pdf = pathlib.Path(dst_pdf)
    if not src_pdf.is_file():
        raise FileNotFoundError(f"Source PDF not found: {src_pdf}")

    if not force:
        try:
            if _has_existing_valid_stamp(src_pdf, arr_id):
                if src_pdf.resolve() != dst_pdf.resolve():
                    dst_pdf.write_bytes(src_pdf.read_bytes())
                return "ALREADY_STAMPED"
        except Exception:
            pass

    stamp_text = format_stamp_text(arr_id, subject_label, pub_date, version=version)
    font_sz = compute_font_size(stamp_text)

    if backend == "pymupdf":
        _stamp_with_pymupdf(src_pdf, dst_pdf, stamp_text, font_sz)
    elif backend == "matplotlib":
        _stamp_with_matplotlib_pypdf(src_pdf, dst_pdf, stamp_text, font_sz)
    else:
        try:
            _stamp_with_matplotlib_pypdf(src_pdf, dst_pdf, stamp_text, font_sz)
        except ImportError:
            _stamp_with_pymupdf(src_pdf, dst_pdf, stamp_text, font_sz)

    return stamp_text


def _resolve_from_paper_dir(paper_dir: pathlib.Path) -> tuple[pathlib.Path, str, str, str, str]:
    meta_path = paper_dir / "metadata.json"
    if not meta_path.is_file():
        raise FileNotFoundError(f"metadata.json not found in {paper_dir}")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    arr_id = str(meta["id"]).strip()
    version = str(meta.get("version") or "v1").strip()
    subjects = meta.get("subjects") or []
    if isinstance(subjects, list) and subjects:
        first = subjects[0]
        subj = first.get("label", str(first)) if isinstance(first, dict) else str(first)
    else:
        subj = str(meta.get("primary_subject") or "Mathematics")
    pub_date = str(
        meta.get("created_at")
        or meta.get("submitted_at")
        or meta.get("date")
        or datetime.date.today().isoformat()
    )[:10]
    pdf_path = paper_dir / "paper.pdf"
    return pdf_path, arr_id, subj, pub_date, version


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paper-dir", type=pathlib.Path, help="AIRR paper directory containing metadata.json and paper.pdf")
    parser.add_argument("--src", type=pathlib.Path, help="Source PDF path")
    parser.add_argument("--dst", type=pathlib.Path, help="Destination PDF path (defaults to in-place overwrite of --src)")
    parser.add_argument("--arr-id", help="AIRR public identifier (e.g., ARR-2026-...)")
    parser.add_argument("--version", default="v1", help="Version string (default: v1)")
    parser.add_argument("--subject", default="Mathematics", help="Primary subject label")
    parser.add_argument("--date", default=datetime.date.today().isoformat(), help="Publication date YYYY-MM-DD")
    parser.add_argument("--backend", choices=("auto", "matplotlib", "pymupdf"), default="auto")
    parser.add_argument("--force", action="store_true", help="Apply stamp even if a valid stamp is already detected")
    args = parser.parse_args()

    if args.paper_dir:
        pdf_path, arr_id, subj, pub_date, version = _resolve_from_paper_dir(args.paper_dir)
        src = args.src or pdf_path
        dst = args.dst or pdf_path
    else:
        if not args.src or not args.arr_id:
            parser.error("Provide either --paper-dir or both --src and --arr-id.")
        src = args.src
        dst = args.dst or args.src
        arr_id = args.arr_id
        subj = args.subject
        pub_date = args.date
        version = args.version

    result = stamp_airr_margin_pdf(
        src, dst, arr_id, subj, pub_date,
        version=version, force=args.force, backend=args.backend,
    )
    if result == "ALREADY_STAMPED":
        print(f"SKIPPED (already has valid bold left-margin stamp): {dst}")
    else:
        print(f"STAMPED {dst}: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
