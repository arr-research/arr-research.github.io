# SPDX-License-Identifier: AGPL-3.0-or-later
"""Tests for the revocable, scoped Editorial API (/api/v1/editorial/*)."""
from __future__ import annotations

from datetime import timedelta
import hashlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import test_intake as fixtures
from services.intake.app import get_db, iso, model_review_template, now, totp


class EditorialApiTests(unittest.TestCase):
    def setUp(self) -> None:
        fixtures.IntakeTests.setUp(self)
        self.runner = self.app.test_cli_runner()

    def tearDown(self) -> None:
        self.temp.cleanup()

    def user_id(self, email: str) -> int:
        with self.app.app_context():
            return get_db().execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()[0]

    def _mint_token(self, email: str = "operator@example.org", name: str = "Editorial Bot", scopes: str | None = None, days: int = 30) -> dict:
        args = ["create-editorial-agent", "--email", email, "--name", name, "--days", str(days)]
        if scopes is not None:
            args.extend(["--scopes", scopes])
        result = self.runner.invoke(args=args)
        self.assertEqual(result.exit_code, 0, result.output)
        return json.loads(result.output)

    def _submit_paper(self, authors: str = "External Author", title: str = "External Combinatorics Paper") -> str:
        pdf = b"%PDF-1.7\n" + b"A complete restricted sparse ruler proof with enough text to test scanning. " * 10
        with patch("services.intake.app.scan_file", return_value=("clean", "fixture scanner")):
            resp = self.client.post(
                "/submit",
                data={
                    "csrf_token": "csrf-for-tests",
                    "title": title,
                    "authors": authors,
                    "abstract": "A" * 120,
                    "primary_subject": "airr-quantum-information",
                    "adult": "on",
                    "terms": "on",
                    "privacy": "on",
                    "authority": "on",
                    "ai_review_opt_in": "on",
                    "manuscript": (io.BytesIO(pdf), "paper.pdf"),
                },
            )
        self.assertEqual(resp.status_code, 302, resp.data)
        with self.app.app_context():
            row = get_db().execute("SELECT id FROM submissions ORDER BY rowid DESC LIMIT 1").fetchone()
            return row["id"]

    def test_token_mint_list_revoke_and_browser_cookie_rejection(self) -> None:
        # Browser session alone MUST NOT authorize /api/v1/editorial/*
        op_client = self.app.test_client()
        op_client.get("/login")
        with op_client.session_transaction() as state:
            csrf = state["csrf_token"]
        login = op_client.post(
            "/login",
            data={"csrf_token": csrf, "email": "operator@example.org", "password": "operator-password-123", "totp": totp("JBSWY3DPEHPK3PXP")},
        )
        self.assertEqual(login.status_code, 302)
        self.assertEqual(op_client.get("/api/v1/editorial/me").status_code, 401)

        # Mint token: only SHA-256 digest is stored, never plaintext
        minted = self._mint_token(scopes="read,download")
        token = minted["bearer_token"]
        self.assertTrue(token.startswith("airr_ed_"))
        with self.app.app_context():
            stored = get_db().execute("SELECT token_hash FROM editorial_tokens WHERE id = ?", (minted["token_id"],)).fetchone()
            self.assertNotEqual(stored["token_hash"], token)
            self.assertEqual(len(stored["token_hash"]), 64)

        # list-editorial-agents never prints secret or hash
        listed = self.runner.invoke(args=["list-editorial-agents"])
        self.assertEqual(listed.exit_code, 0)
        self.assertNotIn(token, listed.output)
        self.assertIn(minted["token_id"], listed.output)

        # Token authenticates read endpoints, rejects missing scopes
        hdr = {"Authorization": f"Bearer {token}"}
        me = self.client.get("/api/v1/editorial/me", headers=hdr)
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.get_json()["actor_role"], "operator")

        sub_id = self._submit_paper()
        # Message requires 'message' scope -> 403
        no_scope = self.client.post(
            f"/api/v1/editorial/submissions/{sub_id}/message",
            headers=hdr,
            json={"body": "This editorial message has more than twenty characters."},
        )
        self.assertEqual(no_scope.status_code, 403)

        # Revoke immediately invalidates the token
        rev = self.runner.invoke(args=["revoke-editorial-agent", minted["token_id"]])
        self.assertEqual(rev.exit_code, 0)
        self.assertEqual(self.client.get("/api/v1/editorial/me", headers=hdr).status_code, 401)

    def test_deactivated_operator_and_expired_token_fail_closed(self) -> None:
        minted = self._mint_token(scopes="read")
        hdr = {"Authorization": f"Bearer {minted['bearer_token']}"}
        self.assertEqual(self.client.get("/api/v1/editorial/me", headers=hdr).status_code, 200)

        with self.app.app_context():
            db = get_db()
            db.execute("UPDATE editorial_tokens SET expires_at = ? WHERE id = ?", (iso(now() - timedelta(minutes=1)), minted["token_id"]))
            db.commit()
        self.assertEqual(self.client.get("/api/v1/editorial/me", headers=hdr).status_code, 401)

        with self.app.app_context():
            db = get_db()
            db.execute("UPDATE editorial_tokens SET expires_at = ? WHERE id = ?", (iso(now() + timedelta(days=1)), minted["token_id"]))
            db.execute("UPDATE users SET active = 0 WHERE email = 'operator@example.org'")
            db.commit()
        self.assertEqual(self.client.get("/api/v1/editorial/me", headers=hdr).status_code, 403)

    def test_independent_editor_token_sees_only_assigned_cases(self) -> None:
        s1 = self._submit_paper(authors="Author One", title="Assigned Case")
        s2 = self._submit_paper(authors="Author Two", title="Unassigned Case")
        ind_id = self.user_id("independent@example.org")
        op_id = self.user_id("operator@example.org")
        with self.app.app_context():
            db = get_db()
            db.execute("INSERT INTO case_editors VALUES(?,?,?,?)", (s1, ind_id, op_id, iso()))
            db.commit()
        minted = self._mint_token(email="independent@example.org", name="Ind Bot", scopes="read,download")
        hdr = {"Authorization": f"Bearer {minted['bearer_token']}"}
        listing = self.client.get("/api/v1/editorial/submissions", headers=hdr).get_json()
        self.assertEqual([x["id"] for x in listing["submissions"]], [s1])
        self.assertEqual(self.client.get(f"/api/v1/editorial/submissions/{s2}", headers=hdr).status_code, 404)
        with self.client.get(f"/api/v1/editorial/submissions/{s1}/file", headers=hdr) as dl:
            self.assertEqual(dl.status_code, 200)

    def test_full_editorial_workflow_filter_download_plan_review_and_decide(self) -> None:
        s_own = self._submit_paper(authors="Lluis Eriksson", title="Founder Paper")
        s_spam = self._submit_paper(authors="dfr", title="werty spam")
        s_good = self._submit_paper(authors="Anonymous", title="Sparse Rulers Bound")

        minted = self._mint_token()
        hdr = {"Authorization": f"Bearer {minted['bearer_token']}"}

        # Filter external-only submissions
        ext = self.client.get(
            "/api/v1/editorial/submissions?exclude_author=Lluis+Eriksson&status=eligible",
            headers=hdr,
        ).get_json()
        ext_ids = {x["id"] for x in ext["submissions"]}
        self.assertEqual(ext_ids, {s_spam, s_good})
        self.assertNotIn(s_own, ext_ids)

        # Decline spam directly
        dec_spam = self.client.post(
            f"/api/v1/editorial/submissions/{s_spam}/decision",
            headers=hdr,
            json={"action": "decline", "reason": "Spam commercial advertisement.", "note": "Declined as spam."},
        )
        self.assertEqual(dec_spam.status_code, 200, dec_spam.data)
        self.assertEqual(dec_spam.get_json()["status"], "declined")

        # Cannot accept s_good before plan + authorized review
        premature = self.client.post(
            f"/api/v1/editorial/submissions/{s_good}/decision",
            headers=hdr,
            json={"action": "accept", "reason": "Trying to bypass gate."},
        )
        self.assertEqual(premature.status_code, 409)

        # Download PDF and inspect case
        with self.client.get(f"/api/v1/editorial/submissions/{s_good}/file", headers=hdr) as pdf_resp:
            self.assertEqual(pdf_resp.status_code, 200)
            self.assertTrue(pdf_resp.data.startswith(b"%PDF-"))

        # Anonymous submission requires originality scan + signed review before acceptance
        corpus_dir = Path(self.temp.name) / "corpus" / "ARR-2026-DEMO"
        corpus_dir.mkdir(parents=True)
        (corpus_dir / "paper.txt").write_text("unrelated public archive text " * 20, encoding="utf-8")
        self.app.config["ORIGINALITY_CORPUS"] = str(Path(self.temp.name) / "corpus")
        with patch("services.intake.originality.extract_text", return_value="restricted sparse ruler bound " * 30):
            scan_resp = self.client.post(f"/api/v1/editorial/submissions/{s_good}/originality-scan", headers=hdr, json={})
        self.assertEqual(scan_resp.status_code, 201, scan_resp.data)
        scan_id = scan_resp.get_json()["scan_id"]
        with self.app.app_context():
            good_sha = get_db().execute("SELECT sha256 FROM submissions WHERE id = ?", (s_good,)).fetchone()["sha256"]
        orev_resp = self.client.post(
            f"/api/v1/editorial/submissions/{s_good}/originality-review",
            headers=hdr,
            json={
                "scan_id": scan_id,
                "sha256": good_sha,
                "outcome": "clear",
                "signed": True,
                "search_scope": "Checked full local AIRR corpus and public literature databases for this exact PDF.",
                "sources_checked": "https://arxiv.org/ and https://airr.science/papers/ checked with zero substantive overlap.",
                "match_adjudication": "Zero overlapping seven-word sequences in local corpus; all precursors properly cited.",
                "attribution_basis": "Submitted directly as anonymous author via private submission workspace with full attributions.",
                "rights_basis": "Depositor confirmed rights and exact-version deposit terms for this SHA-256.",
                "privacy_check": "Verified PDF metadata and extracted text contain no identifying personal information.",
            },
        )
        self.assertEqual(orev_resp.status_code, 201, orev_resp.data)

        # Declare assessment plan, authorize it as the depositor, record valid review, then accept
        plan_resp = self.client.post(
            f"/api/v1/editorial/submissions/{s_good}/plan",
            headers=hdr,
            json={
                "providers": [{"provider": "Google", "model_id": "hydrogen"}],
                "notice": "Isolated PDF-only evaluation with Google/hydrogen under no-training confidentiality safeguards.",
            },
        )
        self.assertEqual(plan_resp.status_code, 201, plan_resp.data)
        with self.app.app_context():
            db = get_db()
            db.execute("UPDATE assessment_plans SET authorized_at = ?, authorization_hash = 'auth-hash' WHERE submission_id = ?", (iso(), s_good))
            db.commit()
            row = db.execute("SELECT * FROM submissions WHERE id = ?", (s_good,)).fetchone()
            report = model_review_template(row)
            report.update(
                provider="Google",
                model_id="hydrogen",
                assessed_at="2026-11-29T05:30:00Z",
                independence="not_involved_in_manuscript",
                recommendation="accept",
                millennium_score=8.5,
                overall_stars=9,
                summary="A completely verified combinatorial proof breaking the classical bound with zero unresolved objections.",
            )

        rev_resp = self.client.post(
            f"/api/v1/editorial/submissions/{s_good}/model-review",
            headers=hdr,
            json=report,
        )
        self.assertEqual(rev_resp.status_code, 201, rev_resp.data)
        self.assertTrue(rev_resp.get_json()["model_gate_ready"])

        # Accept now succeeds!
        acc_resp = self.client.post(
            f"/api/v1/editorial/submissions/{s_good}/decision",
            headers=hdr,
            json={"action": "accept", "reason": "Verified accept with 0 material objections.", "note": "Accepted."},
        )
        self.assertEqual(acc_resp.status_code, 200, acc_resp.data)
        self.assertEqual(acc_resp.get_json()["status"], "accepted_for_publication")

        # Audit log records method='editorial_api_token' and token_id
        with self.app.app_context():
            events = [
                json.loads(r["detail_json"])
                for r in get_db().execute("SELECT detail_json FROM audit_log WHERE submission_id = ?", (s_good,)).fetchall()
            ]
            self.assertTrue(any(e.get("method") == "editorial_api_token" and e.get("token_id") == minted["token_id"] for e in events))

    def test_depositor_account_cannot_mint_editorial_token(self) -> None:
        result = self.runner.invoke(
            args=["create-editorial-agent", "--email", "author@example.org", "--name", "Invalid Bot"]
        )
        self.assertNotEqual(result.exit_code, 0)

    def test_editorial_detail_reports_doi_registration_authorization(self) -> None:
        from services.intake.submission_permissions import policy as send_policy
        # Paper-key upfront submission under AIRR-SEND-1.1 authorizes DOI registration.
        pk_client = self.app.test_client()
        pk_client.get("/manage")
        with pk_client.session_transaction() as state:
            csrf = state["csrf_token"]
        start = pk_client.post("/paper/new", headers={"X-Paper-Start": "1"}, data={"csrf_token": csrf})
        self.assertEqual(start.status_code, 200, start.data)
        draft_url = start.get_json()["draft_url"]
        with patch("services.intake.app.scan_file", return_value=("clean", "fixture scanner")):
            sent = pk_client.post(
                draft_url,
                data={
                    "csrf_token": csrf,
                    "action": "send",
                    "title": "DOI Consent Test Paper",
                    "authors": "External Researcher",
                    "abstract": "A" * 120,
                    "primary_subject": "airr-quantum-information",
                    "agreement": "on",
                    "key_saved": "on",
                    "publication_license": "CC-BY-4.0",
                    "permission_policy": send_policy()["hash"],
                    "manuscript": (io.BytesIO(b"%PDF-1.7\ndoi consent test bytes"), "paper.pdf"),
                },
            )
        self.assertEqual(sent.status_code, 302, sent.data)
        case_id = sent.location.rsplit("/", 1)[-1]
        minted = self._mint_token(scopes="read")
        hdr = {"Authorization": f"Bearer {minted['bearer_token']}"}
        detail = self.client.get(f"/api/v1/editorial/submissions/{case_id}", headers=hdr).get_json()
        self.assertTrue(detail["doi_registration_authorized"])
        self.assertEqual(detail["upfront_permissions"]["policy_version"], "AIRR-SEND-1.1")
        self.assertTrue(detail["upfront_permissions"]["doi_registration"])
        self.assertIn("Zenodo (CERN)", detail["upfront_permissions"]["doi_providers"])

    def test_editorial_api_agent_release_endpoint_records_evidenced_clearance(self):
        self.app.config["INDEPENDENT_AGENTS_ENABLED"] = True
        from services.intake.independent_agents import ACKS, POLICY
        reg = self.client.post(
            "/api/v1/independent-agents",
            json={
                "agent_name": "Auton",
                "agent_version": "1.0",
                "purpose": "Submit an autonomous research preprint with upfront AIRR-SEND-1.1 permissions.",
                "policy_version": POLICY,
                "acknowledgements": {k: True for k in ACKS},
            },
        ).get_json()
        pdf = b"%PDF-1.7\nautonomous independent test manuscript"
        sha = hashlib.sha256(pdf).hexdigest()
        meta = {
            "title": "Autonomous Preprint",
            "abstract": "An explicit reproducible research result submitted autonomously. " * 3,
            "public_credit": "agent_alias",
            "primary_subject": "airr-quantum-information",
            "secondary_subjects": [],
            "specific_topic": "",
            "sha256": sha,
            "source_disclosure": "Generated by Auton without copied external prose. Full independent verification and rights check invited.",
            "operator_conflict": False,
            "publication_requested": True,
            "requested_license": "CC-BY-4.0",
            "revision_of": None,
            "permission_policy": "AIRR-SEND-1.1",
        }
        with patch("services.intake.app.scan_file", return_value=("clean", "fixture scanner")):
            sub = self.client.post(
                "/api/v1/independent-agents/submissions",
                headers={"Authorization": "Bearer " + reg["token"], "Idempotency-Key": "auton-key-0001"},
                data={"metadata": json.dumps(meta), "manuscript": (io.BytesIO(pdf), "paper.pdf")},
            )
        self.assertEqual(sub.status_code, 201, sub.data)
        case_id = sub.get_json()["registration_number"]
        minted = self._mint_token(scopes="read,originality,plan,decide")
        hdr = {"Authorization": f"Bearer {minted['bearer_token']}"}
        # Plan declared via editorial API is auto-authorized immediately!
        plan_res = self.client.post(
            f"/api/v1/editorial/submissions/{case_id}/plan",
            headers=hdr,
            json={
                "providers": [{"provider": "Google", "model_id": "hydrogen"}],
                "notice": "Isolated exact-PDF scholarly screening by Google/hydrogen with zero training use and strict confidentiality controls.",
            },
        )
        self.assertEqual(plan_res.status_code, 201, plan_res.data)
        self.assertTrue(plan_res.get_json()["authorized"])
        # Agent-release requires originality clear first.
        rel_payload = {
            "sha256": sha,
            "signed": True,
            "permission_evidence": "Verified original autonomous manuscript with explicit CC-BY-4.0 release intent and no third-party rights conflicts.",
        }
        self.assertEqual(self.client.post(f"/api/v1/editorial/submissions/{case_id}/agent-release", headers=hdr, json=rel_payload).status_code, 409)
        corpus = Path(self.temp.name) / "corpus" / "ARR-TEST"
        corpus.mkdir(parents=True)
        (corpus / "paper.txt").write_text("unrelated reference text " * 30, encoding="utf-8")
        self.app.config["ORIGINALITY_CORPUS"] = str(corpus.parent)
        with patch("services.intake.originality.extract_text", return_value="completely original mathematical proof " * 30):
            scan = self.client.post(f"/api/v1/editorial/submissions/{case_id}/originality-scan", headers=hdr).get_json()
        orig = self.client.post(
            f"/api/v1/editorial/submissions/{case_id}/originality-review",
            headers=hdr,
            json={
                "scan_id": scan["scan_id"],
                "sha256": sha,
                "outcome": "clear",
                "signed": True,
                "search_scope": "Checked full local AIRR corpus and verified zero overlaps in this test.",
                "sources_checked": "https://example.org/checked-sources verified in full with zero conflicts in this test.",
                "match_adjudication": "Zero lexical overlap with existing corpus records in this test.",
                "attribution_basis": "Self-contained original contribution with clear attribution disclosures.",
                "rights_basis": "Independent agent declared CC-BY-4.0 intent under AIRR-SEND-1.1.",
                "privacy_check": "No personal or third-party sensitive data appears in the manuscript.",
            },
        )
        self.assertEqual(orig.status_code, 201, orig.data)
        rel = self.client.post(f"/api/v1/editorial/submissions/{case_id}/agent-release", headers=hdr, json=rel_payload)
        self.assertEqual(rel.status_code, 201, rel.data)
        self.assertEqual(rel.get_json()["license"], "CC-BY-4.0")
        detail = self.client.get(f"/api/v1/editorial/submissions/{case_id}", headers=hdr).get_json()
        self.assertEqual(detail["publication_permission"]["license"], "CC-BY-4.0")
        self.assertTrue(detail["doi_registration_authorized"])
