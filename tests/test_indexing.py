# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import xml.etree.ElementTree as ET
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import arrlib
import build_site
import check_site_indexing
import paper_preview_html
import ping_websub
import site_pdfs
import test_validation
import zenodo_deposit


PDF = b"%PDF-1.7\nexact version bytes\n%%EOF\n"
SITE = "https://example.test/preview"


class IndexingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.paper = test_validation.PaperValidationTests.make_paper(self, self.root)
        self.paper.metadata["source_of_truth"] = "paper.pdf"
        self.paper.metadata["integrity"].update(
            canonical_sha256=hashlib.sha256(PDF).hexdigest(), canonical_bytes=len(PDF)
        )
        self.timestamp = {
            "publication_state": "published",
            "deposit_recorded_at": "2026-08-13T10:00:00+00:00",
            "published_at": "2026-08-14T10:00:00+00:00",
            "release_tag": f"{self.paper.id}-v1",
        }
        self.cache = self.root / "cache"

    def test_sitemap_keeps_discovery_urls_without_using_cited_dates_as_updates(self):
        self.paper.metadata["date"] = "1999-01-02"
        with patch.object(build_site, "OUTPUT_DIR", self.root):
            build_site.write_sitemaps([self.paper], {self.paper.id: [self.paper]},
                                      [{"id": "example-author"}], SITE)
        xml = ET.fromstring((self.root / "sitemap.xml").read_text())
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        urls = {item.text for item in xml.findall("s:url/s:loc", ns)}
        self.assertTrue({SITE + "/", SITE + "/agents/", SITE + "/authors/example-author/",
                         f"{SITE}/papers/{self.paper.id}/"}.issubset(urls))
        self.assertNotIn(f"{SITE}/papers/{self.paper.id}/versions/v1/", urls)
        self.assertFalse(xml.findall("s:url/s:lastmod", ns))
        self.assertEqual(self.paper.metadata["date"], "1999-01-02")

    def test_sitemap_lastmod_comes_only_from_recorded_releases_and_assessments(self):
        self.paper.metadata["date"] = "1999-01-02"
        timestamps = {(self.paper.id, self.paper.version): {"publication_state": "published", "published_at": "2026-10-11T08:00:00+02:00"}}
        with patch.object(build_site, "OUTPUT_DIR", self.root):
            build_site.write_sitemaps([self.paper], {self.paper.id: [self.paper]}, [{"id": "example-author"}], SITE, timestamps, [])
        xml = ET.fromstring((self.root / "sitemap.xml").read_text())
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        dated = {item.findtext("s:loc", namespaces=ns): item.findtext("s:lastmod", namespaces=ns) for item in xml.findall("s:url", ns)}
        self.assertEqual(dated[f"{SITE}/papers/{self.paper.id}/"], "2026-10-11T08:00:00+02:00")
        self.assertIsNone(dated[SITE + "/"])
        self.assertNotIn("1999-01-02", (self.root / "sitemap.xml").read_text())
        # A version that is not released yet gives no date.
        timestamps[(self.paper.id, self.paper.version)] = {"publication_state": "pending"}
        with patch.object(build_site, "OUTPUT_DIR", self.root):
            build_site.write_sitemaps([self.paper], {self.paper.id: [self.paper]}, [], SITE, timestamps, [])
        self.assertNotIn("<lastmod>", (self.root / "sitemap.xml").read_text())

    def historical(self):
        self.paper.metadata["status"] = "archived"
        self.paper.metadata["source_of_truth"] = "external_pdf"
        self.paper.metadata["archival_source"] = {
            "mirror_pdf_url": "https://github.com/arr-research/arr-research.github.io/releases/download/bulk/old-v2.pdf"
        }

    def test_local_pdf_bytes_and_version_hash(self):
        (self.paper.path / "paper.pdf").write_bytes(PDF)
        self.assertEqual(site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache), PDF)
        (self.paper.path / "paper.pdf").write_bytes(PDF + b"changed")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache)

    def test_tex_hash_is_not_compared_with_the_derived_pdf(self):
        (self.paper.path / "paper.pdf").write_bytes(PDF)
        self.paper.metadata["source_of_truth"] = "paper.tex"
        self.paper.metadata["integrity"]["canonical_sha256"] = "a" * 64
        self.assertEqual(site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache), PDF)
        self.paper.metadata["integrity"]["pdf_sha256"] = "b" * 64
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache)

    def test_pending_publishes_verified_local_pdf_and_withdrawn_does_not(self):
        (self.paper.path / "paper.pdf").write_bytes(PDF)
        self.assertEqual(site_pdfs.published_pdf(self.paper, {"publication_state": "pending"}, cache_dir=self.cache), PDF)
        self.paper.metadata["status"] = "withdrawn"
        self.assertIsNone(site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache))

    def test_remote_pdf_is_hash_checked_and_cached_without_a_second_download(self):
        self.historical()
        with patch.object(site_pdfs, "urlopen", return_value=io.BytesIO(PDF)) as request:
            # A historical bulk release does not have a per-record release timestamp.
            result = site_pdfs.published_pdf(self.paper, {"publication_state": "pending"}, cache_dir=self.cache, fetch_remote=True)
            self.assertEqual(result, PDF)
            self.assertEqual(site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache), PDF)
            request.assert_called_once()

    def test_remote_offline_miss_does_not_fetch_or_advertise_a_file(self):
        self.historical()
        with patch.object(site_pdfs, "urlopen") as request:
            self.assertIsNone(site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache))
            request.assert_not_called()

    def test_remote_bad_content_fails_without_caching(self):
        self.historical()
        for data, message in [(b"<html>error</html>", "PDF header"), (PDF[:-1], "SHA-256"), (PDF + b"extra", "SHA-256")]:
            with self.subTest(data=data), patch.object(site_pdfs, "urlopen", return_value=io.BytesIO(data)):
                with self.assertRaisesRegex(ValueError, message):
                    site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache, fetch_remote=True)
                self.assertFalse(self.cache.exists())

    def test_cached_bytes_are_revalidated(self):
        self.historical()
        self.cache.mkdir()
        digest = self.paper.metadata["integrity"]["canonical_sha256"]
        (self.cache / f"{digest}.pdf").write_bytes(PDF + b"corruption")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache)

    def test_remote_failure_and_wrong_size_are_errors(self):
        self.historical()
        with patch.object(site_pdfs, "urlopen", side_effect=OSError("unavailable")):
            with self.assertRaisesRegex(OSError, "unavailable"):
                site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache, fetch_remote=True)
        with self.assertRaisesRegex(ValueError, "byte count"):
            site_pdfs.verify_pdf(PDF, size=len(PDF) + 1)

    def test_remote_requires_a_release_url(self):
        self.historical()
        self.paper.metadata["archival_source"]["mirror_pdf_url"] = "http://localhost/private.pdf"
        with patch.object(site_pdfs, "urlopen") as request:
            with self.assertRaisesRegex(ValueError, "HTTPS GitHub Release"):
                site_pdfs.published_pdf(self.paper, self.timestamp, cache_dir=self.cache, fetch_remote=True)
            request.assert_not_called()

    def render(self, permanent=False, local=True, canonical=SITE, latest="v2"):
        with patch.object(build_site, "ROOT", self.root):
            return build_site.build_paper_page(
                self.paper, self.timestamp, [], {self.paper.id: "papers"},
                [dict(self.timestamp, id=self.paper.id, version="v1")],
                {"v1": self.paper}, latest, permanent, "/preview", canonical,
                "arr-research/arr-research.github.io", local_pdf=local,
            )

    def test_current_and_permanent_pages_link_to_their_own_version(self):
        for permanent in (False, True):
            with self.subTest(permanent=permanent):
                text = self.render(permanent)
                page = check_site_indexing.Page(text)
                suffix = "versions/v1/" if permanent else ""
                expected = f"{SITE}/papers/{self.paper.id}/{suffix}{self.paper.id}-v1.pdf"
                self.assertEqual(page.meta["citation_pdf_url"], [expected])
                self.assertIn(expected.removeprefix("https://example.test"), page.links)
                self.assertIn(self.paper.metadata["abstract"], text)
                self.assertLess(text.index('<section class="abstract">'), text.index('class="timestamp-panel"'))
                self.assertEqual(page.meta["citation_publication_date"], ["2026/08/13"])
                self.assertEqual(page.meta["citation_online_date"], ["2026/08/14"])

    def test_permanent_page_of_current_version_names_the_record_page_as_canonical(self):
        record = f"{SITE}/papers/{self.paper.id}/"
        current = check_site_indexing.Page(self.render(permanent=True, latest="v1"))
        older = check_site_indexing.Page(self.render(permanent=True, latest="v2"))
        self.assertEqual(current.canonical, record)
        self.assertEqual(older.canonical, f"{record}versions/v1/")
        self.assertEqual(check_site_indexing.Page(self.render(latest="v1")).canonical, record)
        # the citation metadata of the snapshot still points at its own PDF copy
        self.assertEqual(current.meta["citation_pdf_url"], [f"{record}versions/v1/{self.paper.id}-v1.pdf"])

    def test_sitemap_lists_only_older_versions(self):
        old = test_validation.PaperValidationTests.make_paper(self, self.root / "old")
        old.metadata["version"] = "v1"
        self.paper.metadata["version"] = "v2"
        with patch.object(build_site, "OUTPUT_DIR", self.root):
            build_site.write_sitemaps([self.paper], {self.paper.id: [old, self.paper]}, [], SITE)
        xml = ET.fromstring((self.root / "sitemap.xml").read_text())
        urls = {item.text for item in xml.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
        self.assertIn(f"{SITE}/papers/{self.paper.id}/versions/v1/", urls)
        self.assertNotIn(f"{SITE}/papers/{self.paper.id}/versions/v2/", urls)

    def test_no_external_or_relative_pdf_citation_in_offline_preview(self):
        for local, canonical in [(False, SITE), (True, "")]:
            page = check_site_indexing.Page(self.render(local=local, canonical=canonical))
            self.assertNotIn("citation_pdf_url", page.meta)

    def test_publisher_and_paper_metadata_follow_the_configured_site_root(self):
        for site_root in ("https://airr.science", "https://example.test/preview", ""):
            with self.subTest(site_root=site_root):
                text = self.render(canonical=site_root)
                page = check_site_indexing.Page(text)
                structured = json.loads(text.split('<script type="application/ld+json">')[1].split("</script>")[0])
                self.assertEqual(structured["publisher"]["name"], "AIRR.SCIENCE")
                self.assertIn(self.paper.id, structured["identifier"])
                if site_root:
                    expected = f"{site_root}/papers/{self.paper.id}/"
                    self.assertEqual(page.canonical, expected)
                    self.assertEqual(structured["url"], expected)
                    self.assertEqual(structured["publisher"]["url"], f"{site_root}/")
                    self.assertTrue(page.meta["citation_pdf_url"][0].startswith(expected))
                else:
                    self.assertNotIn("url", structured["publisher"])

    def test_doi_and_special_characters_are_preserved(self):
        self.paper.metadata["doi"] = "10.1234/example"
        self.paper.metadata["title"] = 'A < B & "C"'
        self.paper.metadata["authors"].append({"name": "Second Author"})
        text = self.render()
        page = check_site_indexing.Page(text)
        self.assertEqual(page.meta["citation_title"], ['A < B & "C"'])
        self.assertEqual(page.meta["citation_author"], ["Test Author", "Second Author"])
        self.assertEqual(page.meta["citation_doi"], ["10.1234/example"])
        structured = json.loads(text.split('<script type="application/ld+json">')[1].split("</script>")[0])
        self.assertIn("https://doi.org/10.1234/example", structured["identifier"])
        self.assertEqual(structured["encoding"]["contentUrl"], page.meta["citation_pdf_url"][0])
        self.assertIn('id="paper-doi"', text)
        self.assertIn("Official DataCite DOI", text)
        self.assertIn('class="doi-link"', text)
        self.assertIn('<link rel="cite-as" href="https://doi.org/10.1234/example">', text)
        self.assertIn('<link rel="item" type="application/pdf"', text)
        self.assertIn('<link rel="describedby" type="application/vnd.citationstyles.csl+json"', text)
        card = build_site.paper_card(self.paper.metadata, self.timestamp, "/preview")
        self.assertIn('class="badge badge-doi"', card)

    def test_external_doi_registry_overlay(self):
        reg_path = self.root / "external-dois.json"
        reg_path.write_text(
            json.dumps(
                {
                    "schema_version": "1.0",
                    "records": [
                        {
                            "id": self.paper.id,
                            "version": self.paper.version,
                            "doi": "10.5281/zenodo.24648072",
                            "source": "zenodo",
                        }
                    ],
                }
            ),
            encoding="utf-8",
        )
        self.assertEqual(arrlib.validate_external_dois([self.paper], reg_path), [])
        dois = arrlib.load_external_dois(reg_path)
        merged = arrlib.apply_external_dois([self.paper], dois)
        self.assertEqual(merged[0].metadata["doi"], "10.5281/zenodo.24648072")
        self.assertNotIn("doi", self.paper.metadata)  # original metadata stays untouched

    def test_tex_is_readable_in_discovery_metadata_and_verbatim_on_the_page(self):
        self.paper.metadata["title"] = "The cost at inertia $(m,n)$ for $\\kappa_d$"
        self.paper.metadata["abstract"] = "For $F\\in M_d(\\mathbb C)$ let $\\kappa_d(F)=\\tfrac12\\min\\{\\|C\\|_{HS}^2\\}$. " + "More words follow here. " * 12
        text = self.render()
        page = check_site_indexing.Page(text)
        title = "The cost at inertia (m,n) for κ_d"
        self.assertIn(f"<title>{title} — AIRR.SCIENCE</title>", text)
        self.assertEqual(page.meta["citation_title"], [title])
        self.assertEqual(page.meta["DC.title"], [title])
        description = page.meta["description"][0]
        self.assertTrue(description.startswith("For F ∈ M_d(ℂ) let κ_d(F)=½min{‖C‖_HS²}."), description)
        self.assertLessEqual(len(description), 160)
        self.assertNotIn("$", description + page.meta["twitter:description"][0] + page.meta["twitter:title"][0])
        self.assertIn(f'<meta property="og:description" content="{build_site.esc(description)}">', text)
        self.assertEqual(page.meta["DCTERMS.abstract"], [self.paper.metadata["abstract"]])
        self.assertIn(build_site.esc(self.paper.metadata["abstract"]), text)
        structured = json.loads(text.split('<script type="application/ld+json">')[1].split("</script>")[0])
        self.assertEqual(structured["headline"], title)
        self.assertEqual(structured["abstract"], self.paper.metadata["abstract"])

    def test_pdf_links_carry_the_version_statistics_label(self):
        for permanent in (False, True):
            text = self.render(permanent)
            label = f'data-pdf-event="/papers/{self.paper.id}/versions/v1/pdf/"'
            self.assertEqual(text.count(label), 4)  # Read, Download, preview and its direct link
        (self.paper.path / "paper.pdf").write_bytes(PDF)
        remote = self.render(local=False)
        self.assertIn("/releases/download/", remote)
        self.assertEqual(remote.count("data-pdf-event"), 1)  # Read PDF from the release asset only

    def test_math_assets_load_only_where_tex_appears(self):
        plain = build_site.page_shell(title="t", description="d", content="<p>No formulas</p>", base="/preview")
        self.assertNotIn("katex", plain)
        tex = build_site.page_shell(title="t", description="d", content="<p>$x$</p>", base="/preview")
        self.assertIn('src="/preview/assets/katex/katex.min.js"', tex)
        self.assertIn('src="/preview/assets/math.js?v=', tex)
        self.assertIn("katex", build_site.page_shell(title="t", description="d", content="", base="", math=True))

    def test_cookie_free_page_counter_closes_every_page_exactly_once(self):
        for kwargs in ({}, {"canonical": "https://airr.science/privacy/"}, {"math": True}):
            with self.subTest(kwargs=kwargs):
                text = build_site.page_shell(title="t", description="d", content="<p>x</p>", base="", **kwargs)
                self.assertEqual(text.count("erikssonai.se/contador.js"), 1)
                self.assertEqual(text.count('s.dataset.sitio="airr"'), 1)
                self.assertEqual(text.count("airr-statistics-choice-v1"), 1)
                self.assertTrue(text.rstrip().endswith(build_site.PAGE_COUNTER + "\n</body>\n</html>"))
        self.assertEqual(build_site.PAGE_COUNTER.count("<script"), 1)
        self.assertNotIn(" src=", build_site.PAGE_COUNTER)  # the counter is added by the loader, not linked directly

    def test_counter_loader_reads_the_choice_site_analytics_writes(self):
        analytics = (Path(__file__).resolve().parents[1] / "site" / "analytics.js").read_text(encoding="utf-8")
        match = re.search(r"const key = '([^']+)'", analytics)
        self.assertIsNotNone(match)
        self.assertIn(f'localStorage.getItem("{match.group(1)}")', build_site.PAGE_COUNTER)
        self.assertNotIn("setItem", build_site.PAGE_COUNTER)  # the loader only reads the choice
        self.assertIn("['allow','decline']", analytics)
        self.assertIn('c.value==="decline"', build_site.PAGE_COUNTER)

    def run_counter_loader(self, storage):
        """Run the loader of a generated page in Node with a fake DOM; returns the scripts it appended."""
        node = shutil.which("node")
        if node is None:
            self.skipTest("Node is not installed")
        scripts = test_validation.script_elements(build_site.page_shell(title="t", description="d", content="", base=""))
        self.assertEqual([attrs for attrs, _ in scripts], [{}])  # the loader is the only script of a plain page
        loader = scripts[0][1]
        harness = self.root / "counter-loader-harness.js"
        harness.write_text(
            """const vm = require("node:vm");
const input = JSON.parse(require("node:fs").readFileSync(0, "utf8"));
const log = {appended: [], reads: [], writes: []};
const sandbox = {
  Date, JSON,
  document: {
    createElement: (tag) => ({tag, dataset: {}, async: false}),
    body: {appendChild: (element) => log.appended.push(element)},
  },
};
Object.defineProperty(sandbox, "localStorage", {get() {
  if (input.blocked) throw new Error("storage blocked");
  return {getItem: (key) => { log.reads.push(key); return input.raw; }, setItem: (key, value) => log.writes.push(key)};
}});
vm.runInNewContext(input.loader, sandbox);
process.stdout.write(JSON.stringify(log));
""",
            encoding="utf-8",
        )
        result = subprocess.run([node, str(harness)], input=json.dumps({"loader": loader, **storage}), capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_counter_loads_without_a_choice_or_with_allow_and_not_after_decline(self):
        now = int(time.time() * 1000)
        day = 86400000

        def saved(value, expires):
            return {"raw": json.dumps({"value": value, "expires": expires})}

        loads = {
            "no choice": {"raw": None},
            "allow": saved("allow", now + day),
            "decline that has expired": saved("decline", now - day),
            "decline without an expiry": {"raw": json.dumps({"value": "decline"})},
            "unreadable value": {"raw": "{not json"},
            "unknown value": saved("maybe", now + day),
            "blocked storage": {"blocked": True},
        }
        for name, storage in loads.items():
            with self.subTest(name):
                log = self.run_counter_loader(storage)
                self.assertEqual(log["appended"], [{"tag": "script", "dataset": {"sitio": "airr"}, "async": True, "src": "https://erikssonai.se/contador.js"}])
                self.assertEqual(log["writes"], [])
        with self.subTest("decline"):
            log = self.run_counter_loader(saved("decline", now + day))
            self.assertEqual(log["appended"], [])
            self.assertEqual(log["reads"], ["airr-statistics-choice-v1"])
            self.assertEqual(log["writes"], [])

    def test_privacy_texts_say_decline_also_stops_the_page_counter(self):
        privacy = build_site.build_privacy("", "https://airr.science")
        self.assertIn("We count visits with our own counter, without cookies.", privacy)
        self.assertIn("Each page view is sent to our own server in the EU (Google Cloud, Belgium).", privacy)
        self.assertIn("the fingerprint deletes itself within 48 hours and the IP address is never stored", privacy)
        self.assertIn("We only keep daily totals (page views and people).", privacy)
        self.assertIn("If your browser sends Global Privacy Control or Do Not Track, or you decline statistics, we count nothing.", privacy)
        self.assertIn("erikssonai.se", privacy)
        self.assertIn("If you choose Decline, this counter is not loaded either", privacy)
        self.assertIn("Statistics preferences", privacy)
        self.assertIn("Global Privacy Control or Do Not Track", privacy)
        for stale in ("without cookies or personal data", "adds 1 to a daily total", "Google Firestore", "no personal data"):
            self.assertNotIn(stale, privacy)
        self.assertNotIn("does not govern", privacy)
        support = build_site.build_support("", "https://airr.science", "")
        self.assertNotIn("tracking script", privacy + support)
        docs = Path(__file__).resolve().parents[1] / "docs"
        for name in ("PRIVACY_NOTICE.md", "PROCESSING_RECORD.md", "METRICS_POLICY.md", "ANALYTICS_OPERATIONS.md", "CONFIGURACION_OPERATIVA.es.md"):
            with self.subTest(name):
                text = " ".join((docs / name).read_text(encoding="utf-8").split())
                self.assertIn("Decline", text)
                self.assertIn("Global Privacy Control", text)
                for stale in ("does not govern", "not gated by the consent", "independent of the opt-in", "Allow/Decline choice does not"):
                    self.assertNotIn(stale, text)
                self.assertNotIn("firestore.googleapis.com", text)
                self.assertNotIn("without cookies or personal data", text)
                self.assertNotIn("sin cookies ni datos personales", text)

    def test_terms_privacy_and_submit_include_zenodo_datacite_doi_consent(self):
        terms = build_site.build_terms("", "https://airr.science")
        privacy = build_site.build_privacy("", "https://airr.science")
        submit = build_site.build_submit("", "https://airr.science", "https://submit.airr.science")
        self.assertIn("ARR-DEPOSIT-2.2", terms)
        self.assertIn("Zenodo (operated by CERN)", terms)
        self.assertIn("DataCite", terms)
        self.assertIn("permanent DOI", terms)
        self.assertIn("ARR-PRIVACY-1.10", privacy)
        self.assertIn("Zenodo", privacy)
        self.assertIn("DataCite", privacy)
        self.assertIn("Will my published paper receive a DOI?", submit)
        self.assertIn("Zenodo (operated by CERN)", submit)
        self.assertIn("DataCite", submit)

    def test_classic_theme_and_logo_are_independent_of_system_preference(self):
        text = build_site.page_shell(title="t", description="d", content="", base="")
        self.assertIn('<meta name="theme-color" content="#0b0f17">', text)
        self.assertIn('<meta name="color-scheme" content="dark">', text)
        self.assertIn('src="/assets/airr-logo.png"', text)
        self.assertNotIn('prefers-color-scheme', text)
        self.assertIn("not peer review", text)

    def test_record_page_states_review_status_and_folds_identifiers(self):
        self.paper.metadata["status"] = "accepted"
        text = self.render()
        self.assertIn('<p class="review-status">Admitted after checks by named AI models and editor approval. Not peer reviewed.', text)
        self.assertLess(text.index('class="review-status"'), text.index('<section class="abstract">'))
        self.assertIn('<details class="record-ids"><summary>Identifiers and checksum</summary>', text)
        self.assertIn('title="Admitted after checks by named AI models and editor approval. Not peer reviewed.">Screened</span>', text)

    def test_record_page_pairs_abstract_with_actions_and_facts(self):
        text = self.render()
        head = text[text.index('<div class="paper-head">'):text.index('<nav class="paper-jump"')]
        self.assertIn('<section class="abstract">', head)
        self.assertIn('<aside class="paper-actions" aria-label="Read and cite this version">', head)
        self.assertIn(">Read PDF</a>", head)
        self.assertIn("<dt>Identifier</dt>", head)
        self.assertIn("<dt>License</dt>", head)
        self.assertNotIn('class="paper-subjects"', text)

    def test_every_page_has_one_large_share_card(self):
        record = self.render(canonical="https://airr.science")
        plain = build_site.page_shell(title="t", description="d", content="", base="", canonical="https://airr.science/about/")
        for text in (record, plain):
            self.assertRegex(text, r'<meta property="og:image" content="https://airr\.science(/preview)?/assets/og-image\.png">')
            self.assertEqual(text.count('name="twitter:card"'), 1)
            self.assertIn('content="summary_large_image"', text)
        self.assertNotIn("og:image", build_site.page_shell(title="t", description="d", content="", base=""))

    def test_author_ranking_waits_for_several_authors(self):
        def page(count):
            profiles = [{"id": f"a{i}", "name": f"Author {i}"} for i in range(count)]
            return build_site.build_rankings(profiles, {p["id"]: [] for p in profiles}, [], {"papers": {}}, "", SITE)
        self.assertNotIn("Authors by canonical PDF downloads", page(1))
        self.assertIn("Paper activity.", page(1))
        self.assertIn("Authors by canonical PDF downloads", page(build_site.MIN_RANKED_AUTHORS))

    def test_verification_token_is_optional_and_escaped_on_the_homepage(self):
        timestamps = {(self.paper.id, self.paper.version): self.timestamp}
        for token in ("", 'google-token"<&'):
            text = build_site.build_home([self.paper], timestamps, "/preview", SITE, google_site_verification=token)
            page = check_site_indexing.Page(text)
            self.assertEqual(page.meta.get("google-site-verification"), [token] if token else None)

    def test_new_domain_verification_preserves_the_previous_token(self):
        timestamps = {(self.paper.id, self.paper.version): self.timestamp}
        text = build_site.build_home([self.paper], timestamps, "", "https://airr.science", google_site_verification="old-domain-token\nnew-domain-token\nold-domain-token\n")
        page = check_site_indexing.Page(text)
        self.assertEqual(page.meta["google-site-verification"], ["old-domain-token", "new-domain-token"])

    def test_homepage_site_name_matches_visible_brand_and_canonical_root(self):
        timestamps = {(self.paper.id, self.paper.version): self.timestamp}
        for root in ("https://airr.science", SITE, ""):
            with self.subTest(root=root):
                text = build_site.build_home([self.paper], timestamps, "", root)
                self.assertIn('<meta property="og:site_name" content="AIRR.SCIENCE">', text)
                self.assertIn("<strong>AIRR.SCIENCE</strong> is an open research archive", text)
                self.assertNotIn("search-help", text)
                if root:
                    structured = json.loads(text.split('<script type="application/ld+json">')[1].split("</script>")[0])
                    self.assertEqual(structured["@type"], "WebSite")
                    self.assertEqual(structured["name"], "AIRR.SCIENCE")
                    self.assertIn("AIRR", structured["alternateName"])
                    self.assertEqual(structured["url"], f"{root}/")
                    self.assertEqual(structured["@id"], f"{root}/#website")
                    organization = json.loads(text.split('<script type="application/ld+json">')[2].split("</script>")[0])
                    self.assertEqual(organization["@type"], "Organization")
                    self.assertEqual(organization["url"], f"{root}/")
                    self.assertEqual(structured["publisher"], {"@id": f"{root}/#organization"})
                    self.assertIn("https://github.com/arr-research", organization["sameAs"])
                    self.assertIn("https://zenodo.org/communities/airr-science/", organization["sameAs"])
                else:
                    self.assertNotIn('"@type":"WebSite"', text)

    def test_site_checker_rejects_missing_and_cross_directory_pdfs(self):
        root = self.root / "site"
        page_dir = root / "papers" / self.paper.id
        page_dir.mkdir(parents=True)
        path = page_dir / "index.html"
        text = self.render()
        path.write_text(text, encoding="utf-8")
        canonical = f"{SITE}/papers/{self.paper.id}/"
        (root / "sitemap.xml").write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{canonical}</loc></url></urlset>')
        (root / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
        errors, _, _ = check_site_indexing.check_site(root, SITE)
        self.assertTrue(any("PDF is missing" in error for error in errors))
        (page_dir / f"{self.paper.id}-v1.pdf").write_bytes(PDF)
        self.assertEqual(check_site_indexing.check_site(root, SITE), ([], 1, 1))
        path.write_text(text.replace('name="citation_pdf_url"', 'name="unused"'), encoding="utf-8")
        errors, _, _ = check_site_indexing.check_site(root, SITE)
        self.assertTrue(any("no citation_pdf_url" in error for error in errors))
        path.write_text(text.replace(f'{canonical}{self.paper.id}-v1.pdf', 'https://github.com/other.pdf'), encoding="utf-8")
        errors, _, _ = check_site_indexing.check_site(root, SITE)
        self.assertTrue(any("same directory" in error for error in errors))

    def test_site_checker_accepts_an_earlier_pdf_beside_a_version_awaiting_release(self):
        root = self.root / "site"
        page_dir = root / "papers" / self.paper.id
        page_dir.mkdir(parents=True)
        self.paper.metadata["version"] = "v2"
        self.timestamp = {"publication_state": "pending", "deposit_recorded_at": "2026-08-15T10:00:00+00:00"}
        (page_dir / "index.html").write_text(self.render(local=False), encoding="utf-8")
        (page_dir / f"{self.paper.id}-v1.pdf").write_bytes(PDF)
        canonical = f"{SITE}/papers/{self.paper.id}/"
        (root / "sitemap.xml").write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{canonical}</loc></url></urlset>')
        (root / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
        self.assertEqual(check_site_indexing.check_site(root, SITE), ([], 1, 0))

    def test_historical_mirror_is_noindex_and_excluded_from_sitemap_and_feed(self):
        self.historical()
        self.paper.metadata["archival_source"].update(
            mirror_release_url="https://github.com/arr-research/arr-research.github.io/releases/tag/bulk",
            first_submitted_at="2025-12-01T10:00:00+00:00",
            mirrored_version="v1",
            versions=[{"version": "v1", "submitted_at": "2025-12-01T10:00:00+00:00", "pdf_url": "https://example.test/old.pdf"}],
        )
        text = self.render()
        page = check_site_indexing.Page(text)
        self.assertEqual(page.meta.get("robots"), ["noindex, follow"])
        with patch.object(build_site, "OUTPUT_DIR", self.root):
            build_site.write_sitemaps([self.paper], {self.paper.id: [self.paper]}, [], SITE)
            build_site.write_atom_feed([self.paper], {(self.paper.id, self.paper.version): self.timestamp}, SITE, set())
        sitemap_text = (self.root / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn(f"{SITE}/papers/", sitemap_text)
        self.assertNotIn(f"{SITE}/featured/", sitemap_text)
        self.assertNotIn(f"{SITE}/papers/{self.paper.id}/", sitemap_text)
        feed_text = (self.root / "feed.xml").read_text(encoding="utf-8")
        self.assertIn('rel="hub" href="https://pubsubhubbub.appspot.com/"', feed_text)
        self.assertNotIn(self.paper.id, feed_text)
        # Checker passes when a noindex mirror is excluded from sitemap, and fails if included.
        root = self.root / "site-mirror"
        page_dir = root / "papers" / self.paper.id
        page_dir.mkdir(parents=True)
        (page_dir / "index.html").write_text(text, encoding="utf-8")
        (page_dir / f"{self.paper.id}-v1.pdf").write_bytes(PDF)
        (root / "sitemap.xml").write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>', encoding="utf-8")
        (root / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
        self.assertEqual(check_site_indexing.check_site(root, SITE), ([], 1, 1))
        canonical = f"{SITE}/papers/{self.paper.id}/"
        (root / "sitemap.xml").write_text(
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{canonical}</loc></url></urlset>',
            encoding="utf-8",
        )
        errors, _, _ = check_site_indexing.check_site(root, SITE)
        self.assertTrue(any("noindex" in error for error in errors))

    def test_tex_highlights_extract_sections_and_theorems_into_key_results(self):
        (self.paper.path / "paper.tex").write_text(
            r"""\begin{document}
\section{Introduction}
Some intro text.
\section{Main Spectral Bound for $\kappa_d$}
\begin{theorem}[Spectral Collapse]
\label{thm:main}
For every monic real-rooted polynomial $p \in \mathbb{R}[x]$ of degree $d \ge 2$, the backward heat-flow threshold satisfies $\tau_*(p) \le \frac{1}{2} \Delta(p)$ with equality iff the roots are symmetric.
\end{theorem}
\section{References}
\end{document}
""",
            encoding="utf-8",
        )
        extracted = paper_preview_html.extract_tex_highlights(self.paper.path)
        self.assertEqual(extracted["sections"], ["Introduction", "Main Spectral Bound for κ_d"])
        self.assertEqual(len(extracted["theorems"]), 1)
        self.assertEqual(extracted["theorems"][0]["title"], "Spectral Collapse")
        self.assertIn("ℝ[x]", extracted["theorems"][0]["body"])
        self.assertNotIn("\\label", extracted["theorems"][0]["body"])
        rendered = self.render()
        self.assertIn('id="key-results"', rendered)
        self.assertIn("Spectral Collapse", rendered)
        self.assertIn('<a href="#key-results">Key results</a>', rendered)

    def test_featured_page_and_zenodo_metadata_builder(self):
        html_out = build_site.build_featured(
            [self.paper],
            {(self.paper.id, self.paper.version): self.timestamp},
            [],
            "/preview",
            SITE,
        )
        self.assertIn("Featured ranking retired", html_out)
        self.assertIn('<meta name="robots" content="noindex, follow">', html_out)
        self.assertNotIn("Curated landmark", html_out)
        envelope = zenodo_deposit.build_zenodo_metadata(
            self.paper,
            {"Test Author": {"affiliation": "Independent", "orcid": "0000-0002-1825-0097"}},
            site_root="https://airr.science",
        )
        meta = envelope["metadata"]
        self.assertEqual(meta["upload_type"], "publication")
        self.assertEqual(meta["publication_type"], "preprint")
        self.assertEqual(meta["creators"][0]["orcid"], "0000-0002-1825-0097")
        self.assertFalse(zenodo_deposit.is_valid_orcid("0009-0006-7494-9040"))
        self.assertTrue(zenodo_deposit.is_valid_orcid("0000-0002-1825-0097"))
        self.assertTrue(
            any(
                rel["relation"] == "isIdenticalTo" and rel["identifier"] == f"https://airr.science/papers/{self.paper.id}/"
                for rel in meta["related_identifiers"]
            )
        )
        with self.assertRaises(ValueError):
            ping_websub.ping_hub("http://insecure.example/feed.xml")

    def test_zenodo_own_id_and_clean_highlights_and_deduped_relations(self):
        fake_dep = {
            "metadata": {
                "description": "Extends ARR-2026-0000000000000001 with new bounds.",
                "related_identifiers": [
                    {"relation": "isIdenticalTo", "identifier": "https://airr.science/papers/ARR-2026-2KHV642RDE9W6RF5/"}
                ],
                "notes": "Deposited from AIRR.SCIENCE record ARR-2026-2KHV642RDE9W6RF5 (v1).",
            }
        }
        self.assertEqual(zenodo_deposit.extract_own_arr_id(fake_dep), "ARR-2026-2KHV642RDE9W6RF5")
        cleaned = paper_preview_html.clean_tex_prose(r'The L\"owner matrix $A \Longleftrightarrow B$ and foo\_bar.')
        self.assertIn("Löwner", cleaned)
        self.assertIn("⇔", cleaned)
        self.assertIn("foo_bar", cleaned)
        self.assertNotIn("\\", cleaned)

        self.paper.metadata["related_records"] = [
            {"id": "ARR-2026-7M6W8M2FQQ8YFBTZ", "relationship": "extends", "note": "Companion scope disclosure note."}
        ]
        with patch.object(build_site, "ROOT", self.root):
            rendered = build_site.build_paper_page(
                self.paper,
                self.timestamp,
                [{"id": "ARR-2026-7M6W8M2FQQ8YFBTZ", "relationship": "referenced_by", "note": "Duplicate incoming"}],
                {"ARR-2026-7M6W8M2FQQ8YFBTZ": "papers"},
                [{**self.timestamp, "version": self.paper.version}],
                {self.paper.version: self.paper},
                self.paper.version,
                False,
                "/preview",
                SITE,
                "arr-research/arr-research.github.io",
                record_titles={"ARR-2026-7M6W8M2FQQ8YFBTZ": "Companion Hodge Title"},
            )
        self.assertIn("Companion Hodge Title", rendered)
        self.assertEqual(rendered.count("ARR-2026-7M6W8M2FQQ8YFBTZ"), 2)  # once in href, once in <small>
        self.assertNotIn("Duplicate incoming", rendered)

    def test_markdown_and_alternate_tex_fallback_in_key_results(self):
        (self.paper.path / "paper.md").write_text(
            "## 1. Introduction\n\n## 2. Main spectral gap bound\n\n"
            "**Theorem 1 (Spectral gap).** For every finite lattice $G$, the transfer operator satisfies $\\lambda_1 \\ge c > 0$ uniformly in volume.\n\n"
            "## References\n\n- Foo 2025\n",
            encoding="utf-8",
        )
        out = paper_preview_html.render_manuscript_highlights(self.paper, [])
        self.assertIn('id="key-results"', out)
        self.assertIn("Main spectral gap bound", out)
        self.assertIn("transfer operator satisfies", out)
        self.assertNotIn("References", out)

    def test_author_profile_page_jsonld_and_doi_stat(self):
        self.paper.metadata["doi"] = "10.5281/zenodo.24641636"
        profile = {
            "id": "test-author",
            "name": "Test Author",
            "affiliation": "Independent Researcher, Östersund, Sweden",
            "bio": "Researcher.",
            "links": [{"label": "GitHub", "url": "https://github.com/example"}],
        }
        metrics = {"papers": {}, "views": {"available": False}}
        rendered = build_site.build_author_page(
            profile,
            [self.paper],
            {(self.paper.id, self.paper.version): self.timestamp},
            metrics,
            {"Test Author": profile},
            "/preview",
            SITE,
        )
        self.assertIn('"@type": "ProfilePage"', rendered)
        self.assertIn('"@type": "BreadcrumbList"', rendered)
        self.assertIn("DataCite DOIs", rendered)

    def test_home_featured_spotlight_toggle(self):
        self.assertFalse(build_site.SHOW_HOME_FEATURED_SPOTLIGHT)
        fake_agg = {"score": 7.12, "tier": "Exceptional", "count": 3, "provider_count": 2, "cross_provider": True}
        with patch.object(build_site, "featured_ranked_papers", return_value=[(self.paper, fake_agg)]):
            self.assertEqual(build_site.featured_home_section([self.paper], [{}], "/preview"), "")
            with patch.object(build_site, "SHOW_HOME_FEATURED_SPOTLIGHT", True):
                rendered = build_site.featured_home_section([self.paper], [{}], "/preview")
                self.assertIn("Top-rated screened papers", rendered)
                self.assertIn("featured-home", rendered)

    def test_home_top_papers_section_renders_top_3_in_assessment_order(self):
        self.assertEqual(build_site.HOME_TOP_PAPERS_LIMIT, 3)
        sample_papers = [
            type(self.paper)(
                path=self.paper.path,
                metadata={**self.paper.metadata, "id": f"ARR-2026-00000000000000{i:02d}", "title": f"Sample Paper {i:02d}"},
            )
            for i in range(6)
        ]
        # Give each paper a distinct rating under AIRR-RATING-1.4 monotonic ordering:
        # Paper 05 = 7* Exceptional (7.00, rank #01)
        # Paper 04 = 6* Excellent (6.60, single-provider capped at 6* but strictly monotonic -> rank #02)
        # Paper 03 = 6* Excellent (6.20, rank #03)
        # Paper 02 = 6* Excellent (5.80, rank #04, outside top 3)
        # Papers 01..00 = 5* Very good (excluded from top 3)
        ratings = {
            sample_papers[i].id: {
                "score": 5.00 + i * 0.40,
                "stars": 7 if i == 5 else (5 if i < 2 else 6),
                "tier": (
                    "Exceptional" if i == 5
                    else ("Very good" if i < 2 else "Excellent")
                ),
                "tier_capped": i == 4,
                "tier_cap_reason": "Unverified high score (single-provider)" if i == 4 else None,
                "count": 2,
                "active_provider_count": 2 if i != 4 else 1,
                "provider_count": 2 if i != 4 else 1,
                "material_objection_report_ids": [],
            }
            for i in range(6)
        }
        with patch.object(build_site, "paper_rating", side_effect=lambda p, _a: ratings[p.id]):
            rendered = build_site.home_top_papers_section(sample_papers, [{}], "/preview")
        self.assertIn("Top 3 papers on AIRR", rendered)
        self.assertIn('id="top-papers"', rendered)
        self.assertIn("/preview/assessments/", rendered)
        self.assertEqual(rendered.count("home-top-row"), 3)
        # Strictly monotonic by stars then weighted score: Paper 05 (7*, 7.00) > Paper 04 (6*, 6.60) > Paper 03 (6*, 6.20)
        self.assertLess(rendered.index("Sample Paper 05"), rendered.index("Sample Paper 04"))
        self.assertLess(rendered.index("Sample Paper 04"), rendered.index("Sample Paper 03"))
        self.assertNotIn("Sample Paper 02", rendered)
        self.assertNotIn("Sample Paper 01", rendered)
        self.assertNotIn("Sample Paper 00", rendered)

    def test_reworked_historical_import_graduates_to_original_collection(self):
        import json as _json
        import shutil as _shutil
        import tempfile as _tempfile
        from arrlib import Paper, validate_collection
        import new_version

        with _tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rec = root / "papers" / "2025" / "12" / "03" / "ARR-2025-03RW5SHK35815BZR"
            rec.mkdir(parents=True)
            v1_meta = {
                "schema_version": "1.3",
                "record_id": "arr:record:03c70b98-cc65-404a-bfe1-a0df042ce11b",
                "version_id": "arr:version:2bc714b6-4af4-43b1-aac8-f22b9b66f8bb",
                "id": "ARR-2025-03RW5SHK35815BZR",
                "version": "v1",
                "record_type": "research_paper",
                "title": "Historical Imported Preprint Title for Graduation Test",
                "abstract": "This is a synthetic abstract with more than fifty characters for testing reworked historical import graduation.",
                "authors": [{"name": "Lluis Eriksson", "affiliation": "Independent researcher"}],
                "date": "2025-12-19",
                "status": "archived",
                "archival_source": {
                    "archive": "ai.vixra",
                    "identifier": "2512.0073",
                    "abstract_url": "https://www.ai.vixra.org/abs/2512.0073",
                    "first_submitted_at": "2025-12-19T17:44:57+00:00",
                    "latest_declared_version": "v1",
                    "latest_submitted_at": "2025-12-19T17:44:57+00:00",
                    "mirrored_version": "v1",
                    "mirror_pdf_url": "https://github.com/arr-research/arr-research.github.io/releases/download/AIVIXRA/ai-vixra-2512.0073-v1.pdf",
                    "mirror_release_url": "https://github.com/arr-research/arr-research.github.io/releases/tag/AIVIXRA",
                    "versions": [{"version": "v1", "submitted_at": "2025-12-19T17:44:57+00:00", "pdf_url": "https://www.ai.vixra.org/pdf/2512.0073v1.pdf"}],
                },
                "licenses": {"manuscript": "CC-BY-4.0", "metadata": "CC0-1.0", "code": [], "data": []},
                "source_of_truth": "external_pdf",
                "keywords": ["Mathematics"],
                "subjects": ["Mathematics"],
                "deposit": {"depositor_name": "Lluis Eriksson", "relationship": "author", "deposit_authorized": True, "third_party_material_disclosed": False, "terms_version": "ARR-HISTORICAL-IMPORT-1.0"},
                "integrity": {"algorithm": "sha256", "manifest": "MANIFEST.sha256", "canonical_sha256": "a" * 64, "canonical_bytes": 1024},
                "ai_assistance": {"used": True, "statement": "Historical import disclosure statement."},
                "screening": {"protocol": "ARR-SCREEN-1.0", "status": "not_assessed", "critical_objections_unresolved": 0, "human_signoff": True, "evaluators": []},
                "verification": {"protocol": "ARR-HISTORICAL-IMPORT-1.0", "bibliography": "not_assessed", "source_integrity": "pass", "reproducibility": "not_assessed", "lean4": "not_assessed"},
                "editorial": {"decision": "historical_import", "signed_by": "Lluis Eriksson", "conflicts": ["author_is_founder_editor"], "statement": "Author-authorized historical import preserved before AIRR rework."},
            }
            (rec / "metadata.json").write_text(_json.dumps(v1_meta, indent=2), encoding="utf-8")
            (rec / "paper.md").write_text("# Historical paper\n", encoding="utf-8")
            (rec / "paper.txt").write_text("Historical paper text\n", encoding="utf-8")
            (rec / "PROVENANCE.json").write_text(_json.dumps({"record_id": v1_meta["record_id"], "version_id": v1_meta["version_id"], "source_of_truth": "external_pdf"}), encoding="utf-8")
            (rec / "CITATION.cff").write_text('cff-version: 1.2.0\nversion: "v1"\ndate-released: "2025-12-19"\n', encoding="utf-8")
            (rec / "LICENSES.json").write_text(_json.dumps({"manuscript": {"spdx": "CC-BY-4.0"}, "metadata": {"spdx": "CC0-1.0"}, "code": [], "data": []}), encoding="utf-8")
            (rec / "LICENSES").mkdir()
            (rec / "MANIFEST.sha256").write_text("", encoding="utf-8")

            v1 = Paper(rec, v1_meta)
            with (
                patch.object(new_version, "PAPERS_DIR", root / "papers"),
                patch.object(new_version, "ROOT", root),
                patch.object(new_version, "discover_papers", return_value=[v1]),
                patch("sys.argv", ["new_version.py", v1.id, "--date", "2026-12-05", "--change-size", "major", "--summary", "Complete reworked AIRR edition with new proofs and formal verification."]),
            ):
                rc = new_version.main()
            self.assertEqual(rc, 0)
            v2_dir = rec / "versions" / "v2"
            v2_meta = _json.loads((v2_dir / "metadata.json").read_text(encoding="utf-8"))
            self.assertEqual(v2_meta["status"], "working_paper")
            self.assertEqual(v2_meta["schema_version"], "1.4")
            self.assertNotIn("archival_source", v2_meta)
            self.assertEqual(v2_meta["source_of_truth"], "paper.pdf")
            self.assertEqual(v2_meta["deposit"]["terms_version"], "AIRR-FOUNDER-1.0")
            self.assertEqual(v2_meta["verification"]["protocol"], "ARR-VERIFY-1.0")
            prov = _json.loads((v2_dir / "PROVENANCE.json").read_text(encoding="utf-8"))
            self.assertEqual(prov["source_of_truth"], "paper.pdf")
            self.assertEqual(prov["graduated_from_archival_source"]["identifier"], "2512.0073")
            # Supply a real PDF for v2 and promote to accepted -> passes collection validation & enters Top papers
            pdf_bytes = b"%PDF-1.7\n%reworked\n"
            (v2_dir / "paper.pdf").write_bytes(pdf_bytes)
            import hashlib as _hashlib
            v2_meta["integrity"]["canonical_sha256"] = _hashlib.sha256(pdf_bytes).hexdigest()
            v2_meta["integrity"]["canonical_bytes"] = len(pdf_bytes)
            v2_meta["status"] = "accepted"
            (v2_dir / "review").mkdir(exist_ok=True)
            (v2_dir / "review" / "opus.md").write_text("# Audit passed\n", encoding="utf-8")
            v2_meta["screening"] = {"protocol": "ARR-SCREEN-1.0", "status": "pass", "completed_at": "2026-12-05", "critical_objections_unresolved": 0, "human_signoff": True, "evaluators": [{"provider": "Anthropic", "model_id": "claude-opus-5-5", "outcome": "pass", "report": "review/opus.md"}]}
            v2_meta["editorial"] = {"decision": "founder_pilot", "signed_by": "Lluis Eriksson", "conflicts": ["author_is_founder_editor"], "statement": "Reworked AIRR edition admitted after full cross-provider screening."}
            (v2_dir / "metadata.json").write_text(_json.dumps(v2_meta, indent=2), encoding="utf-8")
            v2 = Paper(v2_dir, v2_meta)
            # Reworked v2 must be eligible for top_assessed_papers (not filtered out by archival_source)
            fake_rating = {"score": 7.40, "stars": 7, "tier": "Exceptional", "tier_capped": False, "count": 3, "active_provider_count": 2, "provider_count": 2, "preserved_reports": 3, "minimum": 6.8, "maximum": 7.9, "evidence_reasons": [], "evidence_backing": "Broader model support", "material_objection_report_ids": []}
            with patch.object(build_site, "paper_rating", return_value=fake_rating):
                top = build_site.top_assessed_papers([v2], [{}])
            self.assertEqual([p.id for p, _ in top], [v2.id])
            # Full collection validation passes with v1 (archived) + v2 (reworked accepted)
            self.assertEqual(validate_collection([v1, v2]), {})
            # Paper page for v2 renders the reworked original provenance link back to ai.viXra:2512.0073
            ts = {"publication_state": "published", "published_at": "2026-12-05T12:00:00Z", "deposit_recorded_at": "2026-12-05T12:00:00Z", "version": "v2", "release_tag": f"{v2.id}-v2"}
            with patch.object(build_site, "ROOT", root):
                html = build_site.build_paper_page(
                    v2, ts, [], {}, [ts], {"v1": v1, "v2": v2}, v2.version, False,
                    "", "https://airr.science", "arr-research/arr-research.github.io",
                    assessments=[],
                )
            self.assertIn("Reworked AIRR original edition", html)
            self.assertIn("ai.viXra:2512.0073", html)
            self.assertNotIn("Historical import · not assessed", html)

    def test_build_home_places_external_citations_before_top_papers(self):
        fake_citation = {
            "id": "zenodo-1",
            "identifier": "doi:10.5281/zenodo.1",
            "title": "External Citing Paper",
            "authors": [{"name": "Jane Doe"}],
            "date": "2026-12-03",
            "venue": "Preprint",
            "url": "https://zenodo.org/records/1",
            "source_version": "v1",
            "verified_on": "2026-12-04",
            "reference_record": {"id": "REF-1", "versions": [{"version": "v1", "pdf_sha256": "0" * 64}]},
            "cites": [{"paper_id": self.paper.id, "version": self.paper.version, "summary": "Uses Theorem 1."}],
        }
        fake_rating = {
            "score": 7.50,
            "stars": 7,
            "tier": "Exceptional",
            "tier_capped": False,
            "count": 2,
            "active_provider_count": 2,
            "provider_count": 2,
            "material_objection_report_ids": [],
        }
        timestamps = {(self.paper.id, self.paper.version): {"publication_state": "published", "published_at": "2026-12-01T00:00:00Z", "deposit_recorded_at": "2026-12-01T00:00:00Z"}}
        with (
            patch.object(build_site, "EXTERNAL_CITATIONS", [fake_citation]),
            patch.object(build_site, "EXTERNAL_CITED", {}),
            patch.object(build_site, "paper_rating", return_value=fake_rating),
        ):
            html = build_site.build_home([self.paper], timestamps, "/preview", "https://example.test/preview", assessments=[{}])
        self.assertIn("cited-in-literature", html)
        self.assertIn('id="top-papers"', html)
        self.assertLess(html.index("cited-in-literature"), html.index('id="top-papers"'))
        self.assertLess(html.index('id="top-papers"'), html.index("<h2>Latest research</h2>"))

    def test_zenodo_working_paper_metadata_and_manifest_pinned_doi_routing(self):
        wp = type(self.paper)(
            path=self.paper.path,
            metadata={**self.paper.metadata, "status": "working_paper"},
        )
        envelope = zenodo_deposit.build_zenodo_metadata(wp, {}, SITE)
        self.assertEqual(envelope["metadata"]["publication_type"], "workingpaper")
        self.assertIn("Working paper", envelope["metadata"]["description"])
        self.assertEqual(envelope["metadata"]["related_identifiers"][0]["resource_type"], "publication-workingpaper")

        manifest_path = self.paper.path / "MANIFEST.sha256"
        manifest_path.write_text("deadbeef  metadata.json\n", encoding="utf-8")
        sidecar_path = self.root / "registry" / "external-dois.json"
        original_meta_bytes = (self.paper.path / "metadata.json").read_bytes()
        written_target = zenodo_deposit.write_paper_doi(
            self.paper,
            "10.5281/zenodo.24662204",
            repo_root=self.root,
            ext_doi_path=sidecar_path,
        )
        self.assertEqual(written_target, sidecar_path)
        self.assertEqual((self.paper.path / "metadata.json").read_bytes(), original_meta_bytes)
        reg = json.loads(sidecar_path.read_text(encoding="utf-8"))
        self.assertEqual(reg["records"][0]["doi"], "10.5281/zenodo.24662204")


if __name__ == "__main__":
    unittest.main()
