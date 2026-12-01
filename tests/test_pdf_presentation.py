# SPDX-License-Identifier: AGPL-3.0-or-later
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import check_pdf_presentation as gate
import stamp_airr_pdf as stamper

try:
    import fitz
except ImportError:
    fitz = None


def _make_sample_pdf(path: pathlib.Path, *, author_lines: list[str], extra_op=None) -> pathlib.Path:
    doc = fitz.open()
    page = doc.new_page(width=612, height=792)  # US Letter
    page.insert_text((100, 110), "Sample Frontier Theorem", fontsize=16, fontname="tibo")
    y = 140
    for line in author_lines:
        page.insert_text((100, y), line, fontsize=11, fontname="tiro")
        y += 16
    if extra_op:
        extra_op(page)
    doc.save(str(path))
    doc.close()
    return path


@unittest.skipIf(fitz is None, "PyMuPDF (fitz) is required for PDF presentation gate tests")
class PdfPresentationGateTests(unittest.TestCase):
    ARR_ID = "ARR-2026-TESTSTAMP0000001"
    LLUIS_META = {
        "id": ARR_ID,
        "version": "v1",
        "authors": [{"name": "Lluis Eriksson", "affiliation": "Independent Researcher, Östersund, Sweden"}],
    }
    GOOD_AUTHOR_LINES = [
        "Lluis Eriksson",
        "Independent Researcher, Östersund, Sweden",
        "editor@airr.science",
        "December 1, 2026",
    ]

    def test_missing_stamp_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            pdf = _make_sample_pdf(pathlib.Path(tmp) / "paper.pdf", author_lines=self.GOOD_AUTHOR_LINES)
            errs = gate.check_pdf_file(pdf, self.ARR_ID, metadata=self.LLUIS_META)
            self.assertTrue(any("left-margin branding stamp failed" in e for e in errs))

    def test_horizontal_top_header_banner_is_blocked(self):
        def add_top_banner(page):
            page.insert_text(
                (120, 40),
                f"AIRR.SCIENCE  ·  {self.ARR_ID}  ·  Version v1",
                fontsize=14,
                fontname="tibo",
            )

        with tempfile.TemporaryDirectory() as tmp:
            pdf = _make_sample_pdf(
                pathlib.Path(tmp) / "paper.pdf",
                author_lines=self.GOOD_AUTHOR_LINES,
                extra_op=add_top_banner,
            )
            errs = gate.check_pdf_file(pdf, self.ARR_ID, metadata=self.LLUIS_META)
            self.assertTrue(any("left-margin branding stamp failed" in e for e in errs))

    def test_tiny_nonbold_prefix_stamp_is_blocked(self):
        def add_weak_stamp(page):
            page.insert_text(
                (20, 560),
                f"AIRR:{self.ARR_ID} v1 [math.NT] 01 Dec 2026",
                fontsize=9.5,
                fontname="cour",
                rotate=90,
            )

        with tempfile.TemporaryDirectory() as tmp:
            pdf = _make_sample_pdf(
                pathlib.Path(tmp) / "paper.pdf",
                author_lines=self.GOOD_AUTHOR_LINES,
                extra_op=add_weak_stamp,
            )
            errs = gate.check_pdf_file(pdf, self.ARR_ID, metadata=self.LLUIS_META)
            self.assertTrue(any("left-margin branding stamp failed" in e for e in errs))

    def test_canonical_pymupdf_stamper_passes_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            pdf = _make_sample_pdf(pathlib.Path(tmp) / "paper.pdf", author_lines=self.GOOD_AUTHOR_LINES)
            applied = stamper.stamp_airr_margin_pdf(
                pdf, pdf, self.ARR_ID, "Mathematics", "2026-12-01", backend="pymupdf"
            )
            self.assertIn("AIRR.SCIENCE", applied)
            errs = gate.check_pdf_file(pdf, self.ARR_ID, metadata=self.LLUIS_META)
            self.assertEqual(errs, [])
            # Second invocation must skip (idempotent)
            second = stamper.stamp_airr_margin_pdf(
                pdf, pdf, self.ARR_ID, "Mathematics", "2026-12-01", backend="pymupdf"
            )
            self.assertEqual(second, "ALREADY_STAMPED")

    def test_missing_affiliation_and_email_for_lluis_are_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            pdf = _make_sample_pdf(pathlib.Path(tmp) / "paper.pdf", author_lines=["LLUIS ERIKSSON"])
            stamper.stamp_airr_margin_pdf(pdf, pdf, self.ARR_ID, "Mathematics", "2026-12-01", backend="pymupdf")
            errs = gate.check_pdf_file(pdf, self.ARR_ID, metadata=self.LLUIS_META)
            self.assertTrue(any("Östersund, Sweden" in e for e in errs))
            self.assertTrue(any("editor@airr.science" in e for e in errs))

    def test_barcelona_and_broken_orcid_are_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            pdf = _make_sample_pdf(
                pathlib.Path(tmp) / "paper.pdf",
                author_lines=[
                    "Lluis Eriksson",
                    "Independent Researcher, Östersund, Sweden / Barcelona",
                    "editor@airr.science",
                    "ORCID: 0009-0006-7494-9040",
                ],
            )
            stamper.stamp_airr_margin_pdf(pdf, pdf, self.ARR_ID, "Mathematics", "2026-12-01", backend="pymupdf")
            errs = gate.check_pdf_file(pdf, self.ARR_ID, metadata=self.LLUIS_META)
            self.assertTrue(any("Barcelona" in e for e in errs))
            self.assertTrue(any("0009-0006-7494-9040" in e for e in errs))

    def test_external_author_only_needs_valid_stamp(self):
        ext_meta = {
            "id": self.ARR_ID,
            "version": "v1",
            "authors": [{"name": "Ada Lovelace", "affiliation": "University of London"}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            pdf = _make_sample_pdf(
                pathlib.Path(tmp) / "paper.pdf",
                author_lines=["Ada Lovelace", "University of London"],
            )
            stamper.stamp_airr_margin_pdf(pdf, pdf, self.ARR_ID, "Computer science", "2026-12-01", backend="pymupdf")
            errs = gate.check_pdf_file(pdf, self.ARR_ID, metadata=ext_meta)
            self.assertEqual(errs, [])


if __name__ == "__main__":
    unittest.main()
