# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import zenodo_deposit


def _make_paper(tmp_dir: Path, metadata: dict, *, tex: str | None = None, create_pdf: bool = True):
    paper_dir = tmp_dir / metadata["id"]
    paper_dir.mkdir(parents=True, exist_ok=True)
    if create_pdf:
        (paper_dir / "paper.pdf").write_bytes(b"%PDF-1.4\n%test\n")
    if tex is not None:
        (paper_dir / "paper.tex").write_text(tex, encoding="utf-8")
    return types.SimpleNamespace(
        id=metadata["id"],
        version=metadata["version"],
        path=paper_dir,
        metadata=metadata,
    )


def _base_metadata(**overrides) -> dict:
    meta = {
        "id": "ARR-2026-ABCDEF1234567890",
        "version": "v1",
        "status": "accepted",
        "date": "2026-12-01",
        "title": "Test Theorem on Finite Matrices",
        "abstract": "We prove an explicit bound for finite matrices.",
        "authors": [{"name": "Lluis Eriksson", "affiliation": "Independent Researcher, Östersund, Sweden"}],
        "subjects": ["Mathematics"],
        "licenses": {"manuscript": "CC-BY-4.0"},
        "integrity": {"canonical_sha256": "a" * 64},
    }
    meta.update(overrides)
    return meta


class ZenodoPolicyComplianceTests(unittest.TestCase):
    def test_requires_human_research_attestation_for_publish(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(Path(td), _base_metadata())
            violations = zenodo_deposit.check_zenodo_eligibility(paper, human_research_attested=False)
            self.assertTrue(any("--attest-human-research" in v for v in violations))
            self.assertEqual(
                zenodo_deposit.check_zenodo_eligibility(paper, human_research_attested=True),
                [],
            )

    def test_metadata_human_research_grounded_flag_satisfies_attestation(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(
                Path(td),
                _base_metadata(zenodo_eligibility={"human_research_grounded": True}),
            )
            self.assertEqual(
                zenodo_deposit.check_zenodo_eligibility(paper, human_research_attested=False),
                [],
            )

    def test_blocks_independent_agent_records(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(
                Path(td),
                _base_metadata(
                    submission_route="independent_agent",
                    protocol="AIRR-INDEPENDENT-AGENT-1.0",
                ),
            )
            violations = zenodo_deposit.check_zenodo_eligibility(paper, human_research_attested=True)
            self.assertTrue(any("AIRR-INDEPENDENT-AGENT-1.0" in v for v in violations))

    def test_blocks_anonymous_and_ai_creators(self):
        with tempfile.TemporaryDirectory() as td:
            for bad_name in ("Anonymous", "Claude Opus 5.5", "Gemini DeepMind Agent", "GPT-5 Bot", ""):
                paper = _make_paper(
                    Path(td),
                    _base_metadata(authors=[{"name": bad_name}]),
                )
                violations = zenodo_deposit.check_zenodo_eligibility(paper, human_research_attested=True)
                self.assertTrue(
                    any("named, accountable human creators" in v for v in violations),
                    f"Expected creator block for {bad_name!r}, got {violations}",
                )

    def test_blocks_non_human_creator_role(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(
                Path(td),
                _base_metadata(authors=[{"name": "Research Helper", "role": "ai"}]),
            )
            violations = zenodo_deposit.check_zenodo_eligibility(paper, human_research_attested=True)
            self.assertTrue(any("non-human type/role" in v for v in violations))

    def test_blocks_external_author_without_explicit_doi_consent(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(
                Path(td),
                _base_metadata(authors=[{"name": "Ada Lovelace", "affiliation": "London"}]),
            )
            violations = zenodo_deposit.check_zenodo_eligibility(paper, human_research_attested=True)
            self.assertTrue(any("doi_registration_authorized" in v for v in violations))

            authorized_paper = _make_paper(
                Path(td),
                _base_metadata(
                    authors=[{"name": "Ada Lovelace", "affiliation": "London"}],
                    doi_registration_authorized=True,
                ),
            )
            self.assertEqual(
                zenodo_deposit.check_zenodo_eligibility(authorized_paper, human_research_attested=True),
                [],
            )

    def test_blocks_withdrawn_and_archival_mirrors(self):
        with tempfile.TemporaryDirectory() as td:
            withdrawn = _make_paper(Path(td), _base_metadata(status="withdrawn"))
            self.assertTrue(
                any("withdrawn" in v for v in zenodo_deposit.check_zenodo_eligibility(withdrawn, human_research_attested=True))
            )
            mirror = _make_paper(Path(td), _base_metadata(archival_source={"archive": "ai.viXra"}))
            self.assertTrue(
                any("archival mirror" in v for v in zenodo_deposit.check_zenodo_eligibility(mirror, human_research_attested=True))
            )

    def test_description_always_includes_ai_and_accountability_disclosure(self):
        with tempfile.TemporaryDirectory() as td:
            tex = (
                "\\section{Introduction}\nHello.\n"
                "\\section*{AI Disclosure}\n"
                "The author directed the research and used generative AI tools only for LaTeX editing and Python script drafting.\n"
                "\\section{Proof}\nDone.\n"
            )
            paper = _make_paper(Path(td), _base_metadata(), tex=tex)
            desc = zenodo_deposit.build_zenodo_metadata(paper, {})["metadata"]["description"]
            self.assertIn("Authorship accountability &amp; AI-tool disclosure:", desc)
            self.assertIn("used generative AI tools only for LaTeX editing", desc)

            explicit = zenodo_deposit.build_zenodo_metadata(
                paper, {}, ai_disclosure="Explicit custom disclosure under human review."
            )["metadata"]["description"]
            self.assertIn("Explicit custom disclosure under human review.", explicit)

    def test_deposit_paper_fails_closed_before_network_when_ineligible(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(Path(td), _base_metadata())
            with mock.patch.object(zenodo_deposit, "_api_request") as api_mock:
                with self.assertRaises(ValueError):
                    zenodo_deposit.deposit_paper(
                        paper,
                        token="dummy",
                        api_base=zenodo_deposit.ZENODO_API,
                        author_lookup={},
                        publish=True,
                        human_research_attested=False,
                    )
                api_mock.assert_not_called()

    def test_cli_blocks_bulk_publish_without_paper_or_support_permission(self):
        with mock.patch.object(zenodo_deposit, "select_papers") as sel_mock:
            code = zenodo_deposit.main(["--min-score", "7.5", "--publish"])
            self.assertEqual(code, 2)
            sel_mock.assert_not_called()

    def test_cli_blocks_multiple_papers_publish_without_support_permission(self):
        with mock.patch.object(zenodo_deposit, "select_papers") as sel_mock:
            code = zenodo_deposit.main([
                "--paper", "ARR-2026-ABCDEF1234567890",
                "--paper", "ARR-2026-1234567890ABCDEF",
                "--publish",
                "--attest-human-research",
            ])
            self.assertEqual(code, 2)
            sel_mock.assert_not_called()

    def test_cli_blocks_publish_when_paper_fails_eligibility(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(Path(td), _base_metadata())
            with mock.patch.object(zenodo_deposit, "select_papers", return_value=[(paper, 8.0)]):
                with mock.patch.object(zenodo_deposit, "existing_deposited_arr_ids") as exist_mock:
                    code = zenodo_deposit.main(["--paper", paper.id, "--publish"])
                    self.assertEqual(code, 2)
                    exist_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main()
