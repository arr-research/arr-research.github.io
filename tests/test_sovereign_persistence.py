# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest import mock
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import archive_software_heritage
import arklib
import build_site
import oai_pmh


SAMPLE_RECORDS = [
    {
        "id": "ARR-2026-3DZWZGWQZV9N681W",
        "version": "v1",
        "record_id": "arr:record:11111111-1111-4111-8111-111111111111",
        "version_id": "arr:version:22222222-2222-4222-8222-222222222222",
        "status": "accepted",
        "record_type": "paper",
        "date": "2026-12-02",
        "title": "Exact Spectral Bounds on Lattice Gauge Operators",
        "abstract": "We prove an exact spectral lower bound using Lean 4.",
        "authors": [{"name": "Lluis Eriksson"}],
        "subjects": ["Mathematical Physics"],
        "keywords": ["yang-mills"],
        "licenses": {"manuscript": "CC-BY-4.0"},
        "doi": "10.5281/zenodo.24669129",
    },
    {
        "id": "ARR-2026-4B5F6CXKBE9649S2",
        "version": "v1",
        "record_id": "arr:record:33333333-3333-4333-8333-333333333333",
        "version_id": "arr:version:44444444-4444-4444-8444-444444444444",
        "status": "working_paper",
        "record_type": "paper",
        "date": "2026-11-30",
        "title": "Autonomous Formal Proof of Graph Pebbling",
        "abstract": "Machine-checked proof submitted under declared agent protocol.",
        "authors": [{"name": "Anonymous"}],
        "subjects": ["Combinatorics"],
        "keywords": ["pebbling"],
        "licenses": {"manuscript": "CC-BY-4.0"},
    },
    {
        "id": "ARR-2026-5PVXGS7FV0812978",
        "version": "v1",
        "status": "withdrawn",
        "record_type": "paper",
        "date": "2026-11-28",
        "title": "Withdrawn Example",
        "abstract": "Withdrawn record.",
        "authors": [{"name": "Lluis Eriksson"}],
        "subjects": ["Mathematics"],
        "licenses": {"manuscript": "CC-BY-4.0"},
    },
    {
        "id": "ARR-2026-0000000000000001",
        "version": "v1",
        "status": "archived",
        "archival_source": {"archive": "ai.viXra", "identifier": "2601.0001"},
        "date": "2026-01-01",
        "title": "Historical Mirror Excluded from OAI",
        "abstract": "Excluded.",
        "authors": [{"name": "Legacy"}],
        "subjects": ["Mathematics"],
        "licenses": {"manuscript": "CC-BY-4.0"},
    },
]


class SovereignPersistenceTests(unittest.TestCase):
    def test_arklib_inactive_vs_active_naan(self):
        inactive = dict(arklib.DEFAULT_ARK_CONFIG)
        self.assertFalse(arklib.is_ark_enabled(inactive))
        self.assertEqual(arklib.ark_for("ARR-2026-3DZWZGWQZV9N681W", "v1", inactive), "")

        active = {**inactive, "naan": "67890"}
        self.assertTrue(arklib.is_ark_enabled(active))
        ark = arklib.ark_for("ARR-2026-3DZWZGWQZV9N681W", "v1", active)
        self.assertEqual(ark, "ark:/67890/a1arr20263dzwzgwqzv9n681w.v1")
        self.assertEqual(arklib.ark_global_url(ark, active), "https://n2t.net/ark:/67890/a1arr20263dzwzgwqzv9n681w.v1")
        self.assertEqual(arklib.ark_local_path("ARR-2026-3DZWZGWQZV9N681W", "v1", active), "ark/67890/a1arr20263dzwzgwqzv9n681w.v1/")

        # Hyphens in configured shoulder or ID must normalize identically to N2T/arks.org
        hyphen_cfg = {**inactive, "naan": "77985", "shoulder": "a1-"}
        self.assertEqual(
            arklib.ark_for("ARR-2026-7GJ0VS11DY8C7RZZ", "v1", hyphen_cfg),
            "ark:/77985/a1arr20267gj0vs11dy8c7rzz.v1",
        )
        self.assertEqual(
            arklib.ark_local_path("ARR-2026-7GJ0VS11DY8C7RZZ", "v1", hyphen_cfg),
            "ark/77985/a1arr20267gj0vs11dy8c7rzz.v1/",
        )

        # Live registry/ark-config.json must load NAAN 77985 with hyphen-free resolution
        live_cfg = arklib.load_ark_config()
        self.assertEqual(live_cfg["naan"], "77985")
        self.assertEqual(live_cfg["shoulder"], "a1")
        self.assertEqual(
            arklib.ark_local_path("ARR-2026-7GJ0VS11DY8C7RZZ", "v1", live_cfg),
            "ark/77985/a1arr20267gj0vs11dy8c7rzz.v1/",
        )

        redir = arklib.ark_redirect_html(ark, "https://airr.science/papers/ARR-2026-3DZWZGWQZV9N681W/versions/v1/", "Title")
        self.assertIn('http-equiv="refresh"', redir)
        self.assertIn("https://airr.science/papers/ARR-2026-3DZWZGWQZV9N681W/versions/v1/", redir)

    def test_oai_pmh_all_six_verbs_and_errors(self):
        active_ark = {**arklib.DEFAULT_ARK_CONFIG, "naan": "67890"}
        records = oai_pmh.normalize_records_from_catalogue(SAMPLE_RECORDS, ark_config=active_ark)
        # Historical archival mirror must be excluded; 3 original records remain
        self.assertEqual(len(records), 3)

        ns = {"oai": oai_pmh.OAI_NS, "oai_dc": oai_pmh.OAI_DC_NS, "dc": oai_pmh.DC_NS}

        # 1. Identify
        ident_xml = ET.fromstring(oai_pmh.handle_oai_request({"verb": "Identify"}, records))
        self.assertEqual(ident_xml.findtext("oai:Identify/oai:adminEmail", namespaces=ns), "editor@airr.science")
        self.assertEqual(ident_xml.findtext("oai:Identify/oai:protocolVersion", namespaces=ns), "2.0")

        # 2. ListMetadataFormats
        lmf_xml = ET.fromstring(oai_pmh.handle_oai_request({"verb": "ListMetadataFormats"}, records))
        self.assertEqual(
            lmf_xml.findtext("oai:ListMetadataFormats/oai:metadataFormat/oai:metadataPrefix", namespaces=ns),
            "oai_dc",
        )

        # 3. ListSets
        ls_xml = ET.fromstring(oai_pmh.handle_oai_request({"verb": "ListSets"}, records))
        specs = {el.text for el in ls_xml.findall("oai:ListSets/oai:set/oai:setSpec", namespaces=ns)}
        self.assertIn("accepted", specs)
        self.assertIn("subject:mathematical-physics", specs)

        # 4. ListIdentifiers with pagination (page_size=2)
        li_page1 = ET.fromstring(
            oai_pmh.handle_oai_request({"verb": "ListIdentifiers", "metadataPrefix": "oai_dc"}, records, page_size=2)
        )
        self.assertEqual(len(li_page1.findall("oai:ListIdentifiers/oai:header", namespaces=ns)), 2)
        token = li_page1.findtext("oai:ListIdentifiers/oai:resumptionToken", namespaces=ns)
        self.assertTrue(token)
        li_page2 = ET.fromstring(
            oai_pmh.handle_oai_request({"verb": "ListIdentifiers", "resumptionToken": token}, records, page_size=2)
        )
        self.assertEqual(len(li_page2.findall("oai:ListIdentifiers/oai:header", namespaces=ns)), 1)

        # 5. ListRecords filtered by set=accepted includes ARK + DOI + PDF identifiers
        lr_xml = ET.fromstring(
            oai_pmh.handle_oai_request({"verb": "ListRecords", "metadataPrefix": "oai_dc", "set": "accepted"}, records)
        )
        recs = lr_xml.findall("oai:ListRecords/oai:record", namespaces=ns)
        self.assertEqual(len(recs), 1)
        dc_ids = [el.text for el in recs[0].findall("oai:metadata/oai_dc:dc/dc:identifier", namespaces=ns)]
        self.assertIn("ark:/67890/a1arr20263dzwzgwqzv9n681w.v1", dc_ids)
        self.assertIn("https://n2t.net/ark:/67890/a1arr20263dzwzgwqzv9n681w.v1", dc_ids)
        self.assertIn("https://doi.org/10.5281/zenodo.24669129", dc_ids)

        # 6. GetRecord for withdrawn record returns deleted header with no metadata block
        gr_del = ET.fromstring(
            oai_pmh.handle_oai_request(
                {"verb": "GetRecord", "identifier": "oai:airr.science:ARR-2026-5PVXGS7FV0812978:v1", "metadataPrefix": "oai_dc"},
                records,
            )
        )
        hdr = gr_del.find("oai:GetRecord/oai:record/oai:header", namespaces=ns)
        self.assertEqual(hdr.attrib.get("status"), "deleted")
        self.assertIsNone(gr_del.find("oai:GetRecord/oai:record/oai:metadata", namespaces=ns))

        # Error codes
        bad_verb = ET.fromstring(oai_pmh.handle_oai_request({"verb": "NoSuchVerb"}, records))
        self.assertEqual(bad_verb.find("oai:error", namespaces=ns).attrib["code"], "badVerb")
        bad_id = ET.fromstring(
            oai_pmh.handle_oai_request({"verb": "GetRecord", "identifier": "oai:airr.science:MISSING:v1", "metadataPrefix": "oai_dc"}, records)
        )
        self.assertEqual(bad_id.find("oai:error", namespaces=ns).attrib["code"], "idDoesNotExist")

    def test_build_site_emits_ark_metadata_only_when_naan_configured(self):
        meta = {
            **SAMPLE_RECORDS[1],
            "integrity": {"canonical_sha256": "c" * 64},
            "verification": {
                "bibliography": "pass",
                "source_integrity": "pass",
                "lean_level": "not_applicable",
                "reproducibility": "pass",
            },
        }
        with mock.patch.object(build_site, "ARK_CONFIG", dict(arklib.DEFAULT_ARK_CONFIG)):
            head_inactive = build_site.scholarly_head(
                meta,
                canonical="https://airr.science/papers/ARR-2026-4B5F6CXKBE9649S2/",
                site_root="https://airr.science",
            )
            self.assertNotIn("citation_ark", head_inactive)

        with mock.patch.object(build_site, "ARK_CONFIG", {**arklib.DEFAULT_ARK_CONFIG, "naan": "67890"}):
            head_active = build_site.scholarly_head(
                meta,
                canonical="https://airr.science/papers/ARR-2026-4B5F6CXKBE9649S2/",
                site_root="https://airr.science",
            )
            self.assertIn('name="citation_ark" content="ark:/67890/a1arr20264b5f6cxkbe9649s2.v1"', head_active)
            self.assertIn('rel="cite-as" href="https://n2t.net/ark:/67890/a1arr20264b5f6cxkbe9649s2.v1"', head_active)

    def test_static_oai_snapshots_and_software_heritage_dry_run(self):
        with tempfile.TemporaryDirectory() as td:
            written = oai_pmh.write_static_oai_snapshots(Path(td), SAMPLE_RECORDS)
            self.assertEqual(len(written), 3)
            self.assertTrue((Path(td) / "oai" / "identify.xml").is_file())
            self.assertIn("editor@airr.science", (Path(td) / "oai" / "identify.xml").read_text(encoding="utf-8"))

        code = archive_software_heritage.main(["--main-only", "--dry-run"])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
