# SPDX-License-Identifier: AGPL-3.0-or-later
import copy
import csv
import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import test_assessments
from assessmentlib import assessments_for, normalize_model_response, validate_assessment, validate_registry
from ratinglib import aggregate_ratings, load_benchmark, weight_for, SNAPSHOT
import build_site


class RatingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        test_assessments.AssessmentTests.setUpClass()
        cls.fixture = test_assessments.AssessmentTests()
        cls.papers = cls.fixture.all_versions
        cls.paper = cls.fixture.paper
        cls.benchmark = load_benchmark()

    def report(self, score=6, model="gpt-6-astra", effort="high"):
        report = self.fixture.response(score=score, independence="involved_in_manuscript")
        report["runtime_provenance"] = {"provider":"OpenAI", "model_id":model, "reasoning_effort":effort,
            "basis":"operator_verified_ui", "evidence_sha256":"a"*64}
        return report

    def context(self):
        return {"mode":"fresh_blind", "history_isolated":True, "memory_disabled":True,
                "other_reports_withheld":True, "basis":"operator_verified_ui",
                "evidence_sha256":"b"*64, "recorded_at":"2026-09-12T14:00:00Z"}

    def test_native_snapshot_attribution_hash_and_values(self):
        raw = SNAPSHOT.with_suffix(".csv").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), self.benchmark["raw_csv_sha256"])
        rows=list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))
        self.assertEqual(len(rows),len(self.benchmark["results"]))
        lookup={r["id"]:r for r in rows}
        for r in self.benchmark["results"]:
            native=lookup[r["run_id"]]
            self.assertEqual(r["model_version"],native["Model version"])
            self.assertEqual(r["accuracy"],float(native["mean_score"]))
            self.assertEqual(r["standard_error"],float(native["stderr"]))
            self.assertEqual(r["organization"],native["Organization"])

    def test_stronger_configuration_influences_score_without_rewriting_reports(self):
        reports=[self.report(6),self.report(8,"gpt-5.6-sol")]
        original=copy.deepcopy(reports)
        result=aggregate_ratings(reports)
        self.assertAlmostEqual(next(w["weight"] for w in result["weights"] if w["model"][1]=="gpt-6-astra"),2.904)
        self.assertAlmostEqual(result["score"],(6*2.904+8)/3.904)
        self.assertEqual(reports,original)
        self.assertIsNone(result["confidence_probability"])
        self.assertFalse(result["acceptance_determined"])

    def test_unknown_effort_does_not_borrow_max_or_self_reported_identity(self):
        r=self.report(6,"gpt-5.6-sol","high")
        r["model_id"]="gpt-6-astra"
        self.assertEqual(weight_for(r,self.benchmark)["weight"],1)
        r.pop("runtime_provenance")
        self.assertEqual(weight_for(r,self.benchmark)["weight"],1)
        r=self.report()
        r["runtime_provenance"]["evidence_sha256"]="unverified"
        self.assertEqual(weight_for(r,self.benchmark)["weight"],1)

    def test_weights_bounded_and_score_is_convex(self):
        for row in self.benchmark["results"]:
            model,effort=row["model_version"].rsplit("_",1) if "_" in row["model_version"] else (row["model_version"],"none")
            r=self.report(model=model,effort=effort)
            r["runtime_provenance"]["provider"]=row["organization"]
            w=weight_for(r,self.benchmark)["weight"]
            self.assertGreaterEqual(w,0.25)
            self.assertLessEqual(w,3)
        for x,y in [(0,10),(3,4),(10,0),(6,6)]:
            agg=aggregate_ratings([self.report(x),self.report(y,"gpt-5.6-sol")])
            self.assertGreaterEqual(agg["score"],min(x,y))
            self.assertLessEqual(agg["score"],max(x,y))

    def test_effort_variants_do_not_multiply_votes_and_latest_is_not_best(self):
        early=self.report(8,effort="max")
        later=self.report(4,effort="high")
        later["assessed_at"]="2026-08-30T11:01:00-01:00"
        result=aggregate_ratings([later,early])
        self.assertEqual(result["score"],4)
        self.assertEqual(result["count"],1)
        self.assertEqual(result["preserved_reports"],2)
        with self.assertRaisesRegex(ValueError,"Conflicting simultaneous"):
            aggregate_ratings([early,self.report(4)])

    def test_hashes_versions_invalid_scores_and_naive_dates_fail_closed(self):
        for key,value in [("canonical_sha256","f"*64),("version_id","other")]:
            r=self.report(4,"gpt-5.6-sol")
            r[key]=value
            with self.assertRaisesRegex(ValueError,"cannot pool"):
                aggregate_ratings([self.report(),r])
        for score in [float("nan"),float("inf"),-1,11,True]:
            r=self.report();r["millennium_score"]=score
            with self.assertRaisesRegex(ValueError,"Invalid rating"):
                aggregate_ratings([r])
        r=self.report();r["assessed_at"]="2026-09-12T14:00:00"
        with self.assertRaisesRegex(ValueError,"timezone"):
            aggregate_ratings([r])
        self.assertIsNone(aggregate_ratings([]))

    def test_same_version_identifier_with_wrong_pdf_is_not_attached(self):
        r=self.report();r["canonical_sha256"]="f"*64
        self.assertEqual(assessments_for([r],self.paper),[])

    def test_source_first_review_uses_exact_pdf_and_preserves_involvement(self):
        from assessmentlib import assessment_artifact_sha256
        from prepare_model_assessment import build_prompt
        p=next(p for p in self.papers if p.id=="ARR-2026-2MHNZRRJP49Y9SWP")
        pdf_digest=hashlib.sha256((p.path/"paper.pdf").read_bytes()).hexdigest()
        self.assertEqual(assessment_artifact_sha256(p),pdf_digest)
        self.assertNotEqual(pdf_digest,p.metadata["integrity"]["source_sha256"])
        prompt=build_prompt(p,"involved_in_manuscript")
        self.assertIn(pdf_digest,prompt)
        self.assertIn('"independence": "involved_in_manuscript"',prompt)
        self.assertIn("missing memory in a fresh thread is not evidence",prompt)

    def test_later_positive_score_does_not_dispose_of_old_objection(self):
        negative=self.report(2)
        negative["recommendation"]="reject"
        negative["unresolved_material_objections"]=["A counterexample invalidates Lemma 1."]
        later=self.report(8)
        later["assessed_at"]="2026-09-01T12:00:00Z"
        result=aggregate_ratings([negative,later])
        self.assertEqual(result["score"],8)
        self.assertIn(negative["assessment_id"],result["blocking_report_ids"])
        self.assertIn(negative["assessment_id"],result["material_objection_report_ids"])
        self.assertIn("Material objections recorded",build_site.assessment_badge(self.paper,[negative,later]))
        self.assertEqual(result["evidence_backing"],"Limited")
        self.assertFalse(result["acceptance_determined"])

    def test_context_is_operator_evidence_preserving_native_hash(self):
        r=self.report();before=r["source_response_sha256"]
        r["review_context"]=self.context()
        self.assertEqual(validate_assessment(r,self.papers),[])
        self.assertEqual(r["source_response_sha256"],before)
        native={k:v for k,v in r.items() if k not in {"assessment_id","source_response_sha256","runtime_provenance"}}
        with self.assertRaisesRegex(ValueError,"operator-controlled"):
            normalize_model_response(native)
        for key,value in [("memory_disabled",False),("history_isolated",1),("evidence_sha256","made up"),("basis","model_claim")]:
            changed=copy.deepcopy(r);changed["review_context"][key]=value
            self.assertTrue(any("review_context" in e for e in validate_assessment(changed,self.papers)))

    def test_broader_support_requires_context_diversity_and_matching_evidence(self):
        a=self.report()
        b=self.report(6,"other-model")
        b["runtime_provenance"]["provider"]="Other provider"
        bench=copy.deepcopy(self.benchmark)
        bench["results"].append({"organization":"Other provider","model_version":"other-model_high","accuracy":.8,"standard_error":.1,"run_id":"synthetic-test-only"})
        for r in [a,b]:r["review_context"]=self.context()
        result=aggregate_ratings([a,b],benchmark=bench)
        self.assertEqual(result["evidence_backing"],"Broader model support")
        self.assertIsNone(result["confidence_probability"])
        b.pop("review_context")
        self.assertEqual(aggregate_ratings([a,b],benchmark=bench)["evidence_backing"],"Limited")

    def test_subject_scope_uses_curated_math_and_not_arbitrary_keywords(self):
        from arrlib import Paper
        metadata=copy.deepcopy(self.paper.metadata)
        metadata["subjects"]=["Mind Science"]
        metadata["keywords"]=["math", "quantum", "lattice"]
        p=Paper(self.paper.path,metadata)
        self.assertEqual(build_site.paper_rating(p,[self.report()])["weights"][0]["weight"],1)
        metadata["subjects"]=["Matrix analysis"]
        self.assertAlmostEqual(build_site.paper_rating(p,[self.report()])["weights"][0]["weight"],2.904)

    def test_public_intake_projection_preserves_native_report_and_rejects_tampering(self):
        from import_public_intake_assessment import project_report
        from assessmentlib import source_hash
        p=next(p for p in self.papers if p.id=="ARR-2026-1K33A7K90T87AREF")
        source=p.path/"screening/model-1-gpt-6-astra-report.json"
        native=json.loads(source.read_bytes())
        report=project_report(p,source)
        self.assertEqual(report["prompt_version"],"ARR-INTAKE-ASSESS-1.1")
        self.assertEqual(report["source_response_sha256"],source_hash(native))
        for key in ("millennium_score","summary","assessed_at","independence"):
            self.assertEqual(report[key],native[key])
        self.assertNotIn("review_context",report)
        self.assertNotIn("runtime_provenance",report)
        self.assertEqual(validate_assessment(report,self.papers),[])
        tampered=copy.deepcopy(report);tampered["millennium_score"]=5
        self.assertTrue(any("intake_source" in e for e in validate_assessment(tampered,self.papers)))
        tampered=copy.deepcopy(report);tampered["intake_source"]["path"]="registry/model-assessments.json"
        self.assertTrue(any("intake_source" in e for e in validate_assessment(tampered,self.papers)))
        with self.assertRaisesRegex(ValueError,"already-public"):
            project_report(self.paper,source)
        self.assertEqual(json.loads(source.read_bytes()),native)

    def test_catalogue_cards_show_stars_and_link_to_the_evidence(self):
        from arrlib import load_record_timestamps
        accepted=next(p for p in self.papers if p.id=="ARR-2026-1K33A7K90T87AREF")
        assessments=build_site.load_assessment_registry()["assessments"]
        expected=build_site.paper_rating(accepted,assessments)
        self.assertIsNotNone(expected)
        timestamps=load_record_timestamps()
        page=build_site.build_papers_index([accepted],timestamps,"","https://example.test")
        self.assertIn("Model assessment",page)
        self.assertIn("★",page)
        self.assertIn(f'<span class="paper-card-tier">{expected["tier"].upper()}</span>',page)
        self.assertNotIn(f'{expected["score"]:.2f} / 10.00',page)
        self.assertNotIn('class="assessment-summary"',page)
        self.assertNotIn("Limited evidence",page)
        self.assertIn('title="Model assessment · View the scale and assessment details"',page)
        self.assertIn(f'href="/papers/{accepted.id}/#model-assessments"',page)
        self.assertLess(page.index("paper-card-rating"),page.index("paper-summary"))
        self.assertIn(">Screened<",page)
        section=build_site.paper_assessment_section(accepted,assessments,None,"")
        self.assertIn(f'{expected["score"]:.2f}',section)
        if expected["evidence_backing"] == "Limited":
            self.assertIn("Limited evidence",section)
        self.assertIn('id="model-assessments"',section)

    def test_existing_reports_unchanged_and_every_paper_has_coverage(self):
        from arrlib import group_paper_versions
        registry=json.loads((ROOT/"registry/model-assessments.json").read_text(encoding="utf-8"))
        self.assertEqual(validate_registry(registry,self.papers),[])
        papers=[v[-1] for v in group_paper_versions(self.papers).values()]
        _,lookup=build_site.load_authors(papers)
        page=build_site.build_assessments(papers,registry["assessments"],[],"","https://example.test",lookup)
        coverage=page.split('id="coverage"',1)[1]
        for p in papers:self.assertIn(p.id,coverage)
        rated=sum(build_site.paper_rating(p,registry["assessments"]) is not None for p in papers)
        self.assertIn(f"{rated} rated current versions",page)
        self.assertIn(f"{len(registry['assessments'])} preserved reports",page)
        if rated < len(papers):
            self.assertIn("Assessment pending",page)
        else:
            pending_page=build_site.build_assessments([papers[0]],[],[],"","https://example.test",lookup)
            self.assertIn("Assessment pending",pending_page)
        self.assertNotIn("Median assessment",page)
        self.assertNotIn("marked independent of manuscript",page)
        for r in registry["assessments"][:4]:
            self.assertNotIn("review_context",r)
        for r in registry["assessments"]:
            self.assertEqual(aggregate_ratings([r])["evidence_backing"],"Limited")

    def test_airr_rating_1_1_lightweight_weight_outlier_damping_and_millennium_gate(self):
        from assessmentlib import aggregate_assessments
        from ratinglib import apply_display_tier_gates
        # Lightweight model (carbon) receives w=0.25 under AIRR-RATING-1.1
        c = self.fixture.response(score=10.0)
        c["provider"], c["model_id"] = "Google", "carbon"
        h = self.fixture.response(score=9.6)
        h["provider"], h["model_id"] = "Google", "hydrogen"
        self.assertAlmostEqual(weight_for(c, self.benchmark)["weight"], 0.25)
        self.assertAlmostEqual(weight_for(h, self.benchmark)["weight"], 1.0)
        # Single-provider 9.68 CANNOT display Millennium-resolution benchmark or Potentially historic
        single_agg = apply_display_tier_gates(aggregate_assessments([c, h]))
        self.assertTrue(single_agg["tier_capped"])
        self.assertLessEqual(single_agg["stars"], 8)
        self.assertNotIn("Millennium", single_agg["tier"])
        # Adding two calibrated frontier models triggers positive-outlier damping on legacy carbon=10.0
        opus = self.fixture.response(score=4.2)
        opus["provider"], opus["model_id"] = "Anthropic", "claude-opus-5-5"
        neon = self.fixture.response(score=4.9)
        neon["provider"], neon["model_id"] = "Google DeepMind", "gemini-4-neon"
        h_recal = self.fixture.response(score=4.85)
        h_recal["provider"], h_recal["model_id"] = "Google", "hydrogen"
        h_recal["assessed_at"] = "2026-11-29T08:00:00Z"
        cal_agg = apply_display_tier_gates(aggregate_assessments([c, h, h_recal, opus, neon]))
        self.assertTrue(cal_agg["cross_provider"])
        self.assertFalse(cal_agg["tier_capped"])
        self.assertLess(cal_agg["score"], 5.3)
        c_weight = next(w["weight"] for w in cal_agg["weights"] if w["model"] == ("Google", "carbon"))
        self.assertAlmostEqual(c_weight, 0.0)
        # Verify extreme frontier upward outlier (> 4.0 above median) is also excluded (w=0.0)
        h_old = self.fixture.response(score=9.6)
        h_old["provider"], h_old["model_id"] = "Google", "hydrogen"
        opus2 = self.fixture.response(score=3.4)
        opus2["provider"], opus2["model_id"] = "Anthropic", "claude-opus-5-5"
        neon2 = self.fixture.response(score=4.15)
        neon2["provider"], neon2["model_id"] = "Google DeepMind", "gemini-4-neon"
        ym7_agg = aggregate_ratings([c, h_old, opus2, neon2])
        self.assertAlmostEqual(ym7_agg["score"], (3.4 + 4.15) / 2.0)
        h_w = next(w["weight"] for w in ym7_agg["weights"] if w["model"] == ("Google", "hydrogen"))
        self.assertAlmostEqual(h_w, 0.0)
        from ratinglib import is_lightweight_model
        self.assertFalse(is_lightweight_model("gemini-4-neon"))
        self.assertFalse(is_lightweight_model("gemini-4-argon"))
        self.assertTrue(is_lightweight_model("gpt-5-mini"))
        self.assertTrue(is_lightweight_model("carbon"))

    def test_airr_rating_1_4_anti_inflation_and_corroboration_gates(self):
        from assessmentlib import aggregate_assessments
        from ratinglib import POLICY, apply_display_tier_gates
        self.assertEqual(POLICY, "AIRR-RATING-1.4")
        # 1. Lightweight model scoring > 2.0 above a lone frontier model is excluded (w=0.0)
        c_hi = self.fixture.response(score=9.6)
        c_hi["provider"], c_hi["model_id"] = "Google", "carbon"
        opus_lo = self.fixture.response(score=3.4)
        opus_lo["provider"], opus_lo["model_id"] = "Anthropic", "claude-opus-5-5"
        r1 = aggregate_ratings([c_hi, opus_lo])
        self.assertAlmostEqual(r1["score"], 3.4)
        self.assertAlmostEqual(next(w["weight"] for w in r1["weights"] if w["model"] == ("Google", "carbon")), 0.0)
        # 2. Pairwise n=2 frontier contradiction: uncorroborated >=6.5 with gap >=3.0 is discarded
        h_hi = self.fixture.response(score=8.4)
        h_hi["provider"], h_hi["model_id"] = "Google", "hydrogen"
        r2 = aggregate_ratings([h_hi, opus_lo])
        self.assertAlmostEqual(r2["score"], 3.4)
        self.assertAlmostEqual(next(w["weight"] for w in r2["weights"] if w["model"] == ("Google", "hydrogen")), 0.0)
        # 3. Pairwise n=2 moderate gap (2.0 < gap < 3.0) with high score >=6.5 is linearly damped
        h_mid = self.fixture.response(score=7.5)
        h_mid["provider"], h_mid["model_id"] = "Google", "hydrogen"
        opus_mid = self.fixture.response(score=5.0)
        opus_mid["provider"], opus_mid["model_id"] = "Anthropic", "claude-opus-5-5"
        r3 = aggregate_ratings([h_mid, opus_mid])
        h_w3 = next(w["weight"] for w in r3["weights"] if w["model"] == ("Google", "hydrogen"))
        self.assertAlmostEqual(h_w3, 0.5)
        self.assertAlmostEqual(r3["score"], (5.0 * 1.0 + 7.5 * 0.5) / 1.5)
        # 4. Internal criterion-coherence guard: >=7.5 with core criterion <=3 is down-weighted
        h_incoh = self.fixture.response(score=8.2)
        h_incoh["provider"], h_incoh["model_id"] = "Google", "hydrogen"
        h_incoh["criteria"]["significance"]["stars"] = 3
        he_coh = self.fixture.response(score=6.8)
        he_coh["provider"], he_coh["model_id"] = "Google", "helium"
        r4 = aggregate_ratings([h_incoh, he_coh])
        h_w4 = next(w["weight"] for w in r4["weights"] if w["model"] == ("Google", "hydrogen"))
        self.assertAlmostEqual(h_w4, 0.25)
        # 5. Single-provider 8* and 7* are capped to 6* internally without exposing the unverified tag publicly
        he8 = self.fixture.response(score=8.2)
        he8["provider"], he8["model_id"] = "Google", "helium"
        hy8 = self.fixture.response(score=8.3)
        hy8["provider"], hy8["model_id"] = "Google", "hydrogen"
        sp8 = apply_display_tier_gates(aggregate_assessments([he8, hy8]))
        self.assertTrue(sp8["tier_capped"])
        self.assertEqual(sp8["stars"], 6)
        self.assertEqual(sp8["tier"], "Excellent")
        self.assertNotIn("unverified", sp8["tier"].lower())
        self.assertNotIn("single-provider", sp8["tier"].lower())
        self.assertEqual(sp8["tier_cap_reason"], "Unverified high score (single-provider)")
        badge_html = build_site.assessment_badge(self.paper, [he8, hy8])
        self.assertIn("Excellent", badge_html)
        self.assertNotIn("Unverified high score", badge_html)
        self.assertNotIn("single-provider", badge_html.lower())
        self.assertNotIn("☆", badge_html)
        # 6. Cross-provider corroborated 7* and 8* pass the gates cleanly
        op8 = self.fixture.response(score=7.9)
        op8["provider"], op8["model_id"] = "Anthropic", "claude-opus-5-5"
        cp8 = apply_display_tier_gates(aggregate_assessments([he8, op8]))
        self.assertFalse(cp8["tier_capped"])
        self.assertEqual(cp8["stars"], 8)
        # 7. Cross-provider 8* fails if criteria are incoherent (correctness <= 3)
        op8_bad = copy.deepcopy(op8)
        op8_bad["criteria"]["correctness_confidence"]["stars"] = 3
        cp8_bad = apply_display_tier_gates(aggregate_assessments([he8, op8_bad]))
        self.assertTrue(cp8_bad["tier_capped"])
        self.assertEqual(cp8_bad["stars"], 6)
        self.assertEqual(cp8_bad["tier"], "Excellent")
        self.assertEqual(cp8_bad["tier_cap_reason"], "Uncorroborated high score (criterion mismatch)")

    def test_airr_rating_1_4_multi_review_consensus_and_minor_revision_handling(self):
        from assessmentlib import aggregate_assessments
        from ratinglib import apply_display_tier_gates
        # 1. Editorial minor_revision with 0 material objections does NOT block 7* or label as adverse report
        op = self.fixture.response(score=7.10)
        op["provider"], op["model_id"] = "Anthropic", "claude-opus-5-5"
        hy = self.fixture.response(score=7.00)
        hy["provider"], hy["model_id"] = "Google", "hydrogen"
        he = self.fixture.response(score=6.40)
        he["provider"], he["model_id"] = "Google", "helium"
        he["recommendation"] = "minor_revision"
        he["unresolved_material_objections"] = []
        ca = self.fixture.response(score=8.50)
        ca["provider"], ca["model_id"] = "Google", "carbon"
        agg_ruler = apply_display_tier_gates(aggregate_assessments([op, hy, he, ca]))
        self.assertFalse(agg_ruler["tier_capped"])
        self.assertEqual(agg_ruler["stars"], 7)
        self.assertEqual(agg_ruler["tier"], "Exceptional")
        self.assertEqual(agg_ruler["blocking_report_ids"], [])
        self.assertAlmostEqual(agg_ruler["score"], (7.10 + 7.00 + 6.40) / 3.0, places=4)

        # 2. 3-provider breakthrough with 9.0 minor_revision (0 obj) and conservative Opus 5.15 accept earns 8*
        hy95 = self.fixture.response(score=9.50)
        hy95["provider"], hy95["model_id"] = "Google", "hydrogen"
        lu90 = self.fixture.response(score=9.00)
        lu90["provider"], lu90["model_id"] = "OpenAI", "gpt-6-luna"
        lu90["recommendation"] = "minor_revision"
        lu90["unresolved_material_objections"] = []
        op515 = self.fixture.response(score=5.15)
        op515["provider"], op515["model_id"] = "Anthropic", "claude-opus-5-5"
        op515["criteria"]["significance"]["stars"] = 3
        agg_turan = apply_display_tier_gates(aggregate_assessments([hy95, lu90, op515]))
        self.assertFalse(agg_turan["tier_capped"])
        self.assertEqual(agg_turan["stars"], 8)
        self.assertEqual(agg_turan["tier"], "Potentially field-shaping")
        self.assertAlmostEqual(agg_turan["score"], (9.50 + 9.00 + 5.15) / 3.0, places=4)

        # 3. Genuine major_revision / unresolved material objections STILL block 7*..10* with clean tier label
        op_maj = copy.deepcopy(op515)
        op_maj["recommendation"] = "major_revision"
        op_maj["unresolved_material_objections"] = ["Gap in Lemma 2 proof."]
        agg_blocked = apply_display_tier_gates(aggregate_assessments([hy95, lu90, op_maj]))
        self.assertTrue(agg_blocked["tier_capped"])
        self.assertEqual(agg_blocked["stars"], 6)
        self.assertEqual(agg_blocked["tier"], "Excellent")
        self.assertEqual(agg_blocked["tier_cap_reason"], "Uncorroborated high score (adverse report)")
        self.assertEqual(len(agg_blocked["material_objection_report_ids"]), 1)

if __name__=="__main__":unittest.main()
