# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest import mock
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site
import crossref_deposit


def _make_paper(tmp_dir: Path, metadata: dict, *, pin_manifest: bool = False):
    paper_dir = tmp_dir / metadata["id"]
    paper_dir.mkdir(parents=True, exist_ok=True)
    (paper_dir / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    if pin_manifest:
        (paper_dir / "MANIFEST.sha256").write_text("0" * 64 + "  metadata.json\n", encoding="utf-8")
    return types.SimpleNamespace(
        id=metadata["id"],
        version=metadata["version"],
        path=paper_dir,
        metadata=metadata,
    )


def _sample_meta(**overrides) -> dict:
    meta = {
        "id": "ARR-2026-3DZWZGWQZV9N681W",
        "version": "v1",
        "status": "accepted",
        "date": "2026-12-02",
        "title": "Universal Center-Vortex Invariance & Exact Spectral Bounds",
        "abstract": "We prove an exact spectral bound for lattice gauge operators.",
        "authors": [
            {
                "name": "Lluis Eriksson",
                "affiliation": "Independent Researcher, Östersund, Sweden",
                "orcid": "0000-0002-1825-0097",
            }
        ],
        "subjects": ["Mathematical Physics"],
        "licenses": {"manuscript": "CC-BY-4.0"},
        "integrity": {"canonical_sha256": "b" * 64},
    }
    meta.update(overrides)
    return meta


class CrossrefDepositTests(unittest.TestCase):
    def test_format_crossref_doi_is_deterministic_and_version_unique(self):
        v1 = crossref_deposit.format_crossref_doi("10.61234", "ARR-2026-3DZWZGWQZV9N681W", "v1")
        v2 = crossref_deposit.format_crossref_doi("10.61234", "ARR-2026-3DZWZGWQZV9N681W", "v2")
        self.assertEqual(v1, "10.61234/airr.arr-2026-3dzwzgwqzv9n681w.v1")
        self.assertEqual(v2, "10.61234/airr.arr-2026-3dzwzgwqzv9n681w.v2")
        self.assertNotEqual(v1, v2)
        with self.assertRaises(ValueError):
            crossref_deposit.format_crossref_doi("invalid", "ARR-2026-3DZWZGWQZV9N681W", "v1")

    def test_build_crossref_batch_xml_schema_540_and_version_relation(self):
        with tempfile.TemporaryDirectory() as td:
            p1 = _make_paper(Path(td), _sample_meta())
            p2 = _make_paper(
                Path(td),
                _sample_meta(
                    id="ARR-2026-4B5F6CXKBE9649S2",
                    version="v2",
                    status="working_paper",
                    authors=[{"name": "Anonymous"}],
                ),
            )
            xml_text, assigned = crossref_deposit.build_crossref_batch_xml(
                [p1, p2],
                prefix="10.61234",
                author_lookup={},
                prior_version_dois={(p2.id, "v2"): "10.61234/airr.arr-2026-4b5f6cxkbe9649s2.v1"},
                batch_id="test-batch-001",
                timestamp="20261202065500000",
            )
            self.assertEqual(len(assigned), 2)
            root = ET.fromstring(xml_text)
            ns = {
                "cr": crossref_deposit.CROSSREF_NS,
                "jats": crossref_deposit.JATS_NS,
                "ai": crossref_deposit.AI_NS,
                "rel": crossref_deposit.REL_NS,
            }
            self.assertEqual(root.attrib["version"], "5.4.0")
            self.assertEqual(root.findtext("cr:head/cr:doi_batch_id", namespaces=ns), "test-batch-001")
            posts = root.findall("cr:body/cr:posted_content", namespaces=ns)
            self.assertEqual(len(posts), 2)
            self.assertEqual(posts[0].attrib["type"], "preprint")
            self.assertEqual(posts[1].attrib["type"], "working_paper")

            # Verify first paper fields, ORCID URL, JATS abstract, license, and landing page URL
            self.assertEqual(
                posts[0].findtext("cr:contributors/cr:person_name/cr:given_name", namespaces=ns),
                "Lluis",
            )
            self.assertEqual(
                posts[0].findtext("cr:contributors/cr:person_name/cr:surname", namespaces=ns),
                "Eriksson",
            )
            self.assertEqual(
                posts[0].findtext("cr:contributors/cr:person_name/cr:ORCID", namespaces=ns),
                "https://orcid.org/0000-0002-1825-0097",
            )
            self.assertIn(
                "exact spectral bound",
                posts[0].findtext("jats:abstract/jats:p", namespaces=ns) or "",
            )
            self.assertEqual(
                posts[0].findtext("ai:program/ai:license_ref", namespaces=ns),
                "https://creativecommons.org/licenses/by/4.0/",
            )
            self.assertEqual(
                posts[0].findtext("cr:doi_data/cr:doi", namespaces=ns),
                "10.61234/airr.arr-2026-3dzwzgwqzv9n681w.v1",
            )
            self.assertEqual(
                posts[0].findtext("cr:doi_data/cr:resource", namespaces=ns),
                "https://airr.science/papers/ARR-2026-3DZWZGWQZV9N681W/versions/v1/",
            )

            # Verify single-token author surname and isVersionOf relation on v2
            self.assertIsNone(posts[1].find("cr:contributors/cr:person_name/cr:given_name", namespaces=ns))
            self.assertEqual(
                posts[1].findtext("cr:contributors/cr:person_name/cr:surname", namespaces=ns),
                "Anonymous",
            )
            self.assertEqual(
                posts[1].findtext("rel:program/rel:related_item/rel:intra_work_relation", namespaces=ns),
                "10.61234/airr.arr-2026-4b5f6cxkbe9649s2.v1",
            )

    def test_encode_multipart_deposit_contains_required_servlet_fields(self):
        body, ctype = crossref_deposit.encode_multipart_deposit(
            xml_text="<doi_batch/>",
            filename="batch.xml",
            login_id="airr_user",
            login_passwd="secret_pw",
            boundary="TESTBOUNDARY",
        )
        self.assertEqual(ctype, "multipart/form-data; boundary=TESTBOUNDARY")
        decoded = body.decode("utf-8")
        self.assertIn('name="operation"\r\n\r\ndoMDUpload', decoded)
        self.assertIn('name="login_id"\r\n\r\nairr_user', decoded)
        self.assertIn('name="fname"; filename="batch.xml"', decoded)
        self.assertIn("<doi_batch/>", decoded)

    def test_write_crossref_doi_respects_pinned_manifest_and_tags_crossref_source(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            normal = _make_paper(root, _sample_meta(), pin_manifest=False)
            pinned = _make_paper(root, _sample_meta(id="ARR-2026-4B5F6CXKBE9649S2"), pin_manifest=True)
            sidecar = root / "registry" / "external-dois.json"

            t1 = crossref_deposit.write_crossref_doi(
                normal,
                "10.61234/airr.arr-2026-3dzwzgwqzv9n681w.v1",
                repo_root=root,
                ext_doi_path=sidecar,
            )
            self.assertEqual(t1, normal.path / "metadata.json")
            self.assertEqual(
                json.loads(t1.read_text(encoding="utf-8"))["doi"],
                "10.61234/airr.arr-2026-3dzwzgwqzv9n681w.v1",
            )

            t2 = crossref_deposit.write_crossref_doi(
                pinned,
                "10.61234/airr.arr-2026-4b5f6cxkbe9649s2.v1",
                repo_root=root,
                ext_doi_path=sidecar,
            )
            self.assertEqual(t2, sidecar)
            reg = json.loads(sidecar.read_text(encoding="utf-8"))
            self.assertEqual(reg["records"][0]["source"], "crossref")
            self.assertEqual(reg["records"][0]["doi"], "10.61234/airr.arr-2026-4b5f6cxkbe9649s2.v1")

    def test_cli_requires_prefix_for_live_publish_and_supports_dry_run_xml_export(self):
        with tempfile.TemporaryDirectory() as td:
            paper = _make_paper(Path(td), _sample_meta())
            out_xml = Path(td) / "preview.xml"
            with mock.patch.dict("os.environ", {}, clear=True):
                code = crossref_deposit.main(["--publish"])
                self.assertEqual(code, 2)

            with mock.patch.object(crossref_deposit, "select_papers_for_crossref", return_value=([(paper, 8.43)], {})):
                with mock.patch.object(crossref_deposit, "load_author_orcids", return_value={}):
                    code = crossref_deposit.main(["--min-score", "7.5", "--dry-run", "--output-xml", str(out_xml)])
                    self.assertEqual(code, 0)
                    self.assertTrue(out_xml.is_file())
                    self.assertIn("10.5555/airr.arr-2026-3dzwzgwqzv9n681w.v1", out_xml.read_text(encoding="utf-8"))

    def test_build_site_doi_provider_label_is_prefix_aware(self):
        self.assertEqual(
            build_site.doi_provider_label("10.5281/zenodo.24669129"),
            "Official DataCite DOI (archived via Zenodo)",
        )
        self.assertEqual(
            build_site.doi_provider_label("10.61234/airr.arr-2026-3dzwzgwqzv9n681w.v1"),
            "Official Crossref DOI",
        )
        self.assertEqual(
            build_site.doi_provider_label("10.1234/example"),
            "Official DataCite DOI",
        )


if __name__ == "__main__":
    unittest.main()
