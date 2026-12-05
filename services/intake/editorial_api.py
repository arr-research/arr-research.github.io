# SPDX-License-Identifier: AGPL-3.0-or-later
"""Revocable, scoped Bearer-token editorial API for authenticated host-issued agents.

Tokens are minted exclusively on the host via CLI (`create-editorial-agent`) for an
active MFA-enrolled operator or independent_editor account. Only the SHA-256 digest of
the secret token is stored in SQLite. Browser cookies never authenticate this API, and
editorial tokens never authorize depositor upload routes. Every existing originality,
assessment-plan, model-gate, conflict, and independent-editor rule is enforced.
"""
from __future__ import annotations

from datetime import timedelta
import functools
import hashlib
import json
from pathlib import Path
import re
import secrets
import sqlite3
from urllib.parse import urlsplit

import click
from flask import Blueprint, abort, g, request, send_file
from werkzeug.exceptions import HTTPException

from scripts.subjectlib import classification_text


ALLOWED_SCOPES = frozenset(
    {"read", "download", "message", "originality", "plan", "review", "decide"}
)
TOKEN_PATTERN = re.compile(r"^Bearer (airr_ed_[A-Za-z0-9_-]{43})$")

SCHEMA = """
CREATE TABLE IF NOT EXISTS editorial_tokens (
  id TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  name TEXT NOT NULL,
  token_hash TEXT UNIQUE NOT NULL,
  scopes_json TEXT NOT NULL,
  state TEXT NOT NULL DEFAULT 'active' CHECK(state IN ('active', 'revoked')),
  created_at TEXT NOT NULL,
  expires_at TEXT NOT NULL,
  last_used_at TEXT,
  revoked_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_editorial_tokens_user ON editorial_tokens(user_id, state);
"""


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def migrate(db: sqlite3.Connection) -> None:
    db.executescript(SCHEMA)
    db.commit()


def _parse_scopes(raw: str) -> list[str]:
    scopes = sorted({item.strip().lower() for item in raw.split(",") if item.strip()})
    if not scopes or not set(scopes).issubset(ALLOWED_SCOPES):
        invalid = sorted(set(scopes) - ALLOWED_SCOPES)
        raise ValueError(
            f"Unsupported scope(s): {', '.join(invalid)}. "
            f"Allowed: {', '.join(sorted(ALLOWED_SCOPES))}."
        )
    return scopes


def install(app, a):
    api = Blueprint("editorial_api", __name__, url_prefix="/api/v1/editorial")

    @api.before_request
    def separate_browser_identity():
        # A browser cookie never authenticates the machine editorial API.
        g.user = None
        g.other_user = None
        g.editorial_token = None

    @api.errorhandler(HTTPException)
    def api_error(error):
        payload = {"error": error.name, "message": error.description}
        response = app.response_class(
            json.dumps(payload, ensure_ascii=False),
            status=error.code,
            mimetype="application/json",
        )
        if error.code == 429:
            response.headers["Retry-After"] = "900"
        return response

    def authenticate(required_scope: str):
        header = request.headers.get("Authorization", "")
        match = TOKEN_PATTERN.fullmatch(header)
        if not match:
            a.enforce_rate("editorial-api-auth", 30, 15 * 60)
            abort(401, "A valid editorial Bearer token is required; browser cookies do not authorize this API.")
        token_value = match.group(1)
        db = a.get_db()
        row = db.execute(
            """SELECT t.*, u.email AS user_email, u.display_name AS user_display_name,
                      u.role AS user_role, u.active AS user_active, u.totp_secret AS user_totp
               FROM editorial_tokens t
               JOIN users u ON u.id = t.user_id
               WHERE t.token_hash = ?""",
            (digest(token_value),),
        ).fetchone()
        if not row or row["state"] != "active" or row["expires_at"] <= a.iso():
            a.enforce_rate("editorial-api-auth", 30, 15 * 60)
            abort(401, "This editorial token is invalid, expired, or revoked.")
        if (
            not row["user_active"]
            or row["user_role"] not in {"operator", "independent_editor"}
            or not row["user_totp"]
        ):
            abort(403, "The bound editorial account is inactive or lacks MFA enrollment.")
        scopes = set(json.loads(row["scopes_json"]))
        if required_scope not in scopes:
            abort(403, f"This editorial token does not carry the '{required_scope}' scope.")
        actor = db.execute("SELECT * FROM users WHERE id = ?", (row["user_id"],)).fetchone()
        db.execute("UPDATE editorial_tokens SET last_used_at = ? WHERE id = ?", (a.iso(), row["id"]))
        db.commit()
        g.user = actor
        g.editorial_token = row
        return actor, row

    def require_scope(scope: str):
        def decorator(view):
            @functools.wraps(view)
            def wrapped(*args, **kwargs):
                authenticate(scope)
                return view(*args, **kwargs)

            return wrapped

        return decorator

    def load_case(submission_id: str):
        db = a.get_db()
        row = db.execute(
            "SELECT s.*, u.email, u.display_name FROM submissions s JOIN users u ON u.id = s.user_id WHERE s.id = ?",
            (submission_id,),
        ).fetchone()
        if not row:
            abort(404, "Submission not found.")
        if g.user["role"] == "independent_editor":
            assigned = db.execute(
                "SELECT 1 FROM case_editors WHERE submission_id = ? AND user_id = ?",
                (submission_id, g.user["id"]),
            ).fetchone()
            if not assigned:
                abort(404, "Submission not found.")
        return row

    def serialize_summary(row) -> dict:
        return {
            "id": row["id"],
            "title": row["title"],
            "authors": row["authors"],
            "submitter_display_name": row["display_name"],
            "status": row["status"],
            "scan_status": row["scan_status"],
            "sha256": row["sha256"],
            "size_bytes": row["size_bytes"],
            "operator_conflict": bool(row["operator_conflict"]),
            "founder_authored": bool(row["founder_authored"]),
            "ai_review_opt_in": bool(row["ai_review_opt_in"]),
            "submission_channel": row["submission_channel"],
            "publication_mode": row["publication_mode"],
            "subjects": classification_text(row["classification_json"]),
            "created_at": row["created_at"],
            "updated_at": row["updated_at"],
            "public_release_url": row["public_release_url"],
            "public_released_at": row["public_released_at"],
        }

    def current_plan(submission_id: str):
        return a.get_db().execute(
            "SELECT * FROM assessment_plans WHERE submission_id = ? ORDER BY id DESC LIMIT 1",
            (submission_id,),
        ).fetchone()

    def token_audit(event: str, submission_id: str | None = None, **detail):
        detail.setdefault("method", "editorial_api_token")
        detail.setdefault("token_id", g.editorial_token["id"])
        a.audit(event, submission_id, **detail)

    @api.get("/me")
    @require_scope("read")
    def whoami():
        tok = g.editorial_token
        return {
            "token_id": tok["id"],
            "name": tok["name"],
            "actor_role": g.user["role"],
            "actor_display_name": g.user["display_name"],
            "scopes": json.loads(tok["scopes_json"]),
            "expires_at": tok["expires_at"],
        }

    @api.get("/submissions")
    @require_scope("read")
    def list_submissions():
        db = a.get_db()
        query = "SELECT s.*, u.email, u.display_name FROM submissions s JOIN users u ON u.id = s.user_id"
        clauses: list[str] = []
        params: list[object] = []
        if g.user["role"] == "independent_editor":
            clauses.append("EXISTS(SELECT 1 FROM case_editors c WHERE c.submission_id = s.id AND c.user_id = ?)")
            params.append(g.user["id"])
        status_filter = request.args.get("status", "").strip()
        if status_filter:
            if status_filter not in a.ALLOWED_STATES:
                abort(400, "Invalid status filter.")
            clauses.append("s.status = ?")
            params.append(status_filter)
        exclude_author = request.args.get("exclude_author", "").strip()
        if exclude_author:
            clauses.append("LOWER(TRIM(s.authors)) != LOWER(TRIM(?))")
            params.append(exclude_author)
        if clauses:
            query += " WHERE " + " AND ".join(clauses)
        query += " ORDER BY s.created_at DESC"
        limit = request.args.get("limit", type=int)
        if limit is not None:
            if not 1 <= limit <= 500:
                abort(400, "limit must be between 1 and 500.")
            query += " LIMIT ?"
            params.append(limit)
        rows = db.execute(query, params).fetchall()
        return {"count": len(rows), "submissions": [serialize_summary(r) for r in rows]}

    @api.get("/submissions/<submission_id>")
    @require_scope("read")
    def get_submission(submission_id: str):
        row = load_case(submission_id)
        db = a.get_db()
        from services.intake.originality import latest as latest_originality_review, ready as originality_ready
        from services.intake.submission_permissions import doi_authorized, get as get_upfront_permission, permits_doi

        plan = current_plan(submission_id)
        reviews = db.execute(
            "SELECT id, provider, model_id, assessed_at, recommendation, millennium_score, overall_stars, "
            "unresolved_material_objections, response_sha256, recorded_at FROM model_reviews "
            "WHERE submission_id = ? ORDER BY id",
            (submission_id,),
        ).fetchall()
        messages = db.execute(
            "SELECT id, kind, body, created_at FROM correspondence WHERE submission_id = ? ORDER BY id",
            (submission_id,),
        ).fetchall()
        permission = db.execute(
            "SELECT manuscript_sha256, license, authorized_at FROM publication_permissions WHERE submission_id = ?",
            (submission_id,),
        ).fetchone()
        upfront = get_upfront_permission(db, row)
        scan = db.execute(
            "SELECT id, result_json, created_at FROM originality_scans "
            "WHERE submission_id = ? AND manuscript_sha256 = ? ORDER BY id DESC LIMIT 1",
            (submission_id, row["sha256"]),
        ).fetchone()
        orig_review = latest_originality_review(db, row)
        detail = serialize_summary(row)
        detail.update(
            {
                "abstract": row["abstract"],
                "original_filename": row["original_filename"],
                "scan_detail": row["scan_detail"],
                "classification": json.loads(row["classification_json"] or "{}"),
                "source_disclosure": row["source_disclosure"],
                "decision_reason": row["decision_reason"],
                "decision_note": row["decision_note"],
                "decided_at": row["decided_at"],
                "originality": {
                    "required": bool(row["originality_required"]),
                    "ready": originality_ready(db, row),
                    "latest_scan": (
                        {
                            "id": scan["id"],
                            "created_at": scan["created_at"],
                            "result": json.loads(scan["result_json"]),
                        }
                        if scan
                        else None
                    ),
                    "latest_review": (
                        {
                            "id": orig_review["id"],
                            "scan_id": orig_review["scan_id"],
                            "outcome": orig_review["outcome"],
                            "signed_at": orig_review["signed_at"],
                        }
                        if orig_review
                        else None
                    ),
                },
                "upfront_permissions": (
                    {
                        "policy_version": json.loads(upfront["policy_json"]).get("version"),
                        "license": upfront["license"],
                        "authorized_at": upfront["authorized_at"],
                        "providers": json.loads(upfront["policy_json"]).get("providers", []),
                        "doi_registration": permits_doi(upfront),
                        "doi_providers": json.loads(upfront["policy_json"]).get("doi_providers", []),
                    }
                    if upfront
                    else None
                ),
                "doi_registration_authorized": doi_authorized(db, row, upfront),
                "publication_permission": dict(permission) if permission else None,
                "assessment_plan": (
                    {
                        "id": plan["id"],
                        "providers": json.loads(plan["providers_json"]),
                        "authorized_at": plan["authorized_at"],
                        "manuscript_sha256": plan["manuscript_sha256"],
                    }
                    if plan
                    else None
                ),
                "model_reviews": [dict(r) for r in reviews],
                "model_gate_ready": bool(app.extensions["editorial"]["can_accept"](row, reviews)),
                "correspondence": [dict(m) for m in messages],
            }
        )
        return detail

    @api.get("/submissions/<submission_id>/file")
    @require_scope("download")
    def download_submission_file(submission_id: str):
        row = load_case(submission_id)
        if row["scan_status"] != "clean" or row["status"] in {"removed", "withdrawn"}:
            abort(404, "Clean manuscript file is not available.")
        pdf = Path(app.config["QUARANTINE"]) / row["stored_name"]
        if not pdf.is_file():
            abort(404, "Stored manuscript file is no longer retained.")
        token_audit("manuscript_downloaded", submission_id)
        return send_file(
            pdf,
            mimetype="application/pdf",
            as_attachment=True,
            download_name=f"{submission_id}.pdf",
            conditional=False,
        )

    @api.post("/submissions/<submission_id>/message")
    @require_scope("message")
    def post_message(submission_id: str):
        row = load_case(submission_id)
        payload = request.get_json(silent=True) or {}
        body = (payload.get("body") or "").strip() if isinstance(payload, dict) else ""
        if not 20 <= len(body) <= 12000 or row["status"] in {"removed", "withdrawn", "superseded"}:
            abort(400, "Message body must be 20..12000 characters on an active submission.")
        app.extensions["editorial"]["enqueue"](row, "Message from the AIRR editor", body)
        token_audit("editor_message_recorded", submission_id)
        return {"submission_id": submission_id, "recorded": True}, 201

    @api.post("/submissions/<submission_id>/originality-scan")
    @require_scope("originality")
    def post_originality_scan(submission_id: str):
        a.enforce_rate("originality-scan", 5, 3600, submission_id)
        row = load_case(submission_id)
        if row["scan_status"] != "clean" or row["status"] in {"removed", "withdrawn", "superseded", "legal_hold"}:
            abort(409, "Use a clean, current manuscript.")
        pdf = Path(app.config["QUARANTINE"]) / row["stored_name"]
        if not pdf.is_file():
            abort(409, "The private PDF is no longer retained.")
        if hashlib.sha256(pdf.read_bytes()).hexdigest() != row["sha256"]:
            abort(409, "Stored manuscript integrity mismatch.")
        from services.intake.originality import POLICY, compare_text, extract_text

        try:
            result = compare_text(extract_text(pdf), Path(app.config["ORIGINALITY_CORPUS"]))
        except ValueError as error:
            abort(409, str(error))
        db = a.get_db()
        result["other_private_exact_duplicates"] = db.execute(
            "SELECT COUNT(*) FROM submissions WHERE sha256 = ? AND id <> ?",
            (row["sha256"], row["id"]),
        ).fetchone()[0]
        result["policy"] = POLICY
        cur = db.execute(
            "INSERT INTO originality_scans(submission_id,manuscript_sha256,result_json,created_by,created_at) VALUES(?,?,?,?,?)",
            (submission_id, row["sha256"], json.dumps(result), g.user["id"], a.iso()),
        )
        db.commit()
        token_audit("originality_local_check", submission_id, sha256=row["sha256"], scan_id=cur.lastrowid)
        return {"submission_id": submission_id, "scan_id": cur.lastrowid, "result": result}, 201

    @api.post("/submissions/<submission_id>/originality-review")
    @require_scope("originality")
    def post_originality_review(submission_id: str):
        row = load_case(submission_id)
        if row["scan_status"] != "clean" or row["status"] in {"removed", "withdrawn", "superseded", "legal_hold"}:
            abort(409, "Use a clean, current manuscript.")
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            abort(400, "Expected JSON object.")
        db = a.get_db()
        scan = db.execute(
            "SELECT * FROM originality_scans WHERE submission_id = ? AND manuscript_sha256 = ? ORDER BY id DESC LIMIT 1",
            (submission_id, row["sha256"]),
        ).fetchone()
        if not scan or str(scan["id"]) != str(payload.get("scan_id")) or payload.get("sha256") != row["sha256"]:
            abort(409, "Review must bind the latest local originality scan and exact SHA-256.")
        outcome = payload.get("outcome")
        fields = ("search_scope", "sources_checked", "match_adjudication", "attribution_basis", "rights_basis", "privacy_check")
        evidence = {k: (payload.get(k) or "").strip() if isinstance(payload.get(k), str) else "" for k in fields}
        if outcome not in {"clear", "concerns"} or any(not 40 <= len(v) <= 8000 for v in evidence.values()) or payload.get("signed") is not True:
            abort(400, "Provide all six originality evidence fields (40..8000 chars), valid outcome, and signed=true.")
        links = re.findall(r"https?://[^\s<>]+", evidence["sources_checked"])
        if not any(urlsplit(link).hostname for link in links):
            abort(400, "sources_checked must include at least one public source URL checked.")
        cur = db.execute(
            "INSERT INTO originality_reviews(submission_id,manuscript_sha256,scan_id,outcome,evidence_json,signed_by,signed_at) VALUES(?,?,?,?,?,?,?)",
            (submission_id, row["sha256"], scan["id"], outcome, json.dumps(evidence), g.user["id"], a.iso()),
        )
        db.commit()
        token_audit("originality_review_signed", submission_id, outcome=outcome, sha256=row["sha256"], review_id=cur.lastrowid)
        return {"submission_id": submission_id, "review_id": cur.lastrowid, "outcome": outcome}, 201

    @api.post("/submissions/<submission_id>/plan")
    @require_scope("plan")
    def post_plan(submission_id: str):
        row = load_case(submission_id)
        if row["scan_status"] != "clean" or row["status"] not in {"eligible", "under_assessment", "changes_requested"}:
            abort(409, "Only a clean open submission can receive an assessment plan.")
        db = a.get_db()
        if db.execute("SELECT 1 FROM model_reviews WHERE submission_id = ?", (submission_id,)).fetchone():
            abort(409, "The declared round cannot be changed after reports have been recorded.")
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            abort(400, "Expected JSON object.")
        providers = payload.get("providers")
        notice = (payload.get("notice") or "").strip() if isinstance(payload.get("notice"), str) else ""
        if not isinstance(providers, list) or not 1 <= len(providers) <= 6:
            abort(400, "Provide 1..6 distinct provider/model_id pairs.")
        cleaned = []
        for item in providers:
            if not isinstance(item, dict) or set(item) != {"provider", "model_id"}:
                abort(400, "Each provider item must have exact keys provider and model_id.")
            if any(not isinstance(v, str) or not 2 <= len(v.strip()) <= 160 for v in item.values()):
                abort(400, "Provider and model_id must be 2..160 characters.")
            cleaned.append({"provider": item["provider"].strip(), "model_id": item["model_id"].strip()})
        if len({(p["provider"], p["model_id"]) for p in cleaned}) != len(cleaned):
            abort(400, "Duplicate provider/model pairs are not allowed.")
        if not 80 <= len(notice) <= 6000:
            abort(400, "Notice must be 80..6000 characters.")
        from services.intake.submission_permissions import get as get_permissions, permits

        upfront = get_permissions(db, row)
        if upfront and not permits(upfront, cleaned):
            abort(409, "Selected providers are not covered by the upfront submission permissions.")
        proof = digest(upfront["policy_json"] + notice + json.dumps(cleaned) + row["sha256"]) if upfront else None
        cur = db.execute(
            "INSERT INTO assessment_plans(submission_id,manuscript_sha256,providers_json,notice,created_by,created_at,authorized_at,authorization_hash) VALUES(?,?,?,?,?,?,?,?)",
            (submission_id, row["sha256"], json.dumps(cleaned), notice, g.user["id"], a.iso(), upfront["authorized_at"] if upfront else None, proof),
        )
        db.commit()
        if not upfront:
            app.extensions["editorial"]["enqueue"](
                row,
                f"AIRR assessment authorization: {submission_id}",
                f"Please review the proposed assessment services in your private case and authorize them before we transfer the manuscript.\n\n{notice}",
            )
        token_audit("assessment_plan_declared", submission_id, authorization_source="submission" if upfront else "pending_author", plan_id=cur.lastrowid)
        return {
            "submission_id": submission_id,
            "plan_id": cur.lastrowid,
            "authorized": bool(upfront),
            "providers": cleaned,
        }, 201

    @api.post("/submissions/<submission_id>/model-review")
    @require_scope("review")
    def post_model_review(submission_id: str):
        row = load_case(submission_id)
        if row["status"] in {"superseded", "appeal_pending"}:
            abort(409, "Use the current revision or the independent appeal procedure.")
        if row["submission_channel"] == "independent_agent":
            from services.intake.originality import require_ready

            require_ready(a.get_db(), row)
        if row["scan_status"] != "clean" or row["status"] not in {"eligible", "under_assessment", "changes_requested"}:
            abort(409, "Only a clean, open case can receive an assessment.")
        if not row["ai_review_opt_in"]:
            abort(409, "The depositor has not authorized the named-provider transfer.")
        plan = current_plan(submission_id)
        if not plan or not plan["authorized_at"]:
            abort(409, "The author must authorize the declared provider-specific plan first.")
        value = request.get_json(silent=True)
        errors = a.validate_model_review(value, row)
        if errors:
            abort(400, " ".join(errors))
        pair = (value["provider"].strip(), value["model_id"].strip())
        if pair not in {(x["provider"], x["model_id"]) for x in json.loads(plan["providers_json"])}:
            abort(409, "This provider and model are not in the authorized assessment plan.")
        canonical = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        response_digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        db = a.get_db()
        try:
            cur = db.execute(
                """INSERT INTO model_reviews(
                   submission_id,provider,model_id,assessed_at,recommendation,millennium_score,
                   overall_stars,unresolved_material_objections,response_json,response_sha256,
                   recorded_by,recorded_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    submission_id,
                    value["provider"].strip(),
                    value["model_id"].strip(),
                    value["assessed_at"],
                    value["recommendation"],
                    float(value["millennium_score"]),
                    value["overall_stars"],
                    len(value["unresolved_material_objections"]),
                    json.dumps(value, ensure_ascii=False, sort_keys=True),
                    response_digest,
                    g.user["id"],
                    a.iso(),
                ),
            )
            db.commit()
        except sqlite3.IntegrityError:
            abort(409, "This exact model response is already recorded.")
        token_audit("frontier_model_review_recorded", submission_id, provider=value["provider"], model_id=value["model_id"], response_sha256=response_digest)
        reviews = db.execute("SELECT * FROM model_reviews WHERE submission_id = ? ORDER BY id", (submission_id,)).fetchall()
        return {
            "submission_id": submission_id,
            "review_id": cur.lastrowid,
            "response_sha256": response_digest,
            "model_gate_ready": bool(app.extensions["editorial"]["can_accept"](row, reviews)),
        }, 201

    @api.post("/submissions/<submission_id>/decision")
    @require_scope("decide")
    def post_decision(submission_id: str):
        row = load_case(submission_id)
        founder_decision = app.extensions["editorial"]["founder_may_decide"](row)
        if row["user_id"] == g.user["id"] and not founder_decision:
            abort(403, "An editor cannot decide their own submission outside the founder-authored rule.")
        if row["status"] in {"accepted_for_publication", "declined", "withdrawn", "removed", "legal_hold", "superseded", "appeal_pending"}:
            abort(409, "This state requires the correction, appeal, takedown, or legal-hold workflow.")
        if row["status"] == "awaiting_independent_decision" and g.user["role"] != "independent_editor" and not founder_decision:
            abort(403, "Only an independent editor may complete this conflicted decision.")
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            abort(400, "Expected JSON object.")
        action = payload.get("action")
        reason = (payload.get("reason") or "").strip()[:200] if isinstance(payload.get("reason"), str) else ""
        note = (payload.get("note") or "").strip()[:2000] if isinstance(payload.get("note"), str) else ""
        if action not in {"accept", "decline", "request_changes"} or not reason:
            abort(400, "Valid action (accept, decline, request_changes) and non-empty reason are required.")
        if action == "accept":
            if row["scan_status"] != "clean":
                abort(409, "A quarantined or unscanned file cannot be accepted.")
            reviews = a.get_db().execute(
                "SELECT id,provider,model_id,recommendation,unresolved_material_objections FROM model_reviews WHERE submission_id = ?",
                (submission_id,),
            ).fetchall()
            if not row["ai_review_opt_in"]:
                abort(409, "Frontier-model transfer authorization is required before acceptance.")
            if not reviews:
                abort(409, "A declared version-locked frontier-model audit record is required before acceptance.")
            if not app.extensions["editorial"]["can_accept"](row, reviews):
                abort(409, "Complete the authorized round, originality check, and resolve every blocking report first.")
        if action == "accept" and row["operator_conflict"] and g.user["role"] != "independent_editor" and not founder_decision:
            new_status = "awaiting_independent_decision"
        elif action == "accept":
            new_status = "accepted_for_publication"
        elif action == "decline":
            new_status = "declined"
        else:
            new_status = "changes_requested"
        delete_after = (
            a.iso(a.now() + timedelta(days=30))
            if new_status == "declined" and not app.extensions["paper_keys"]["owner"](row["user_id"])
            else None
        )
        db = a.get_db()
        db.execute(
            """UPDATE submissions SET status=?,updated_at=?,decided_at=?,decision_by=?,
               decision_reason=?,decision_note=?,delete_after=? WHERE id=?""",
            (new_status, a.iso(), a.iso(), g.user["id"], reason, note, delete_after, submission_id),
        )
        db.commit()
        token_audit(
            "editorial_decision",
            submission_id,
            action=action,
            resulting_status=new_status,
            reason=reason,
            founder_author_editor=bool(founder_decision),
            policy="AIRR-FOUNDER-1.0" if founder_decision else "GOVERNANCE",
        )
        app.extensions["editorial"]["decided"](submission_id)
        return {
            "submission_id": submission_id,
            "action": action,
            "status": new_status,
            "published": False,
        }

    @api.post("/submissions/<submission_id>/agent-release")
    @require_scope("decide")
    def post_agent_release(submission_id: str):
        load_case(submission_id)
        db = a.get_db()
        row = db.execute(
            "SELECT s.*, i.requested_license, i.publication_requested FROM submissions s "
            "JOIN independent_submissions i ON i.submission_id = s.id WHERE s.id = ?",
            (submission_id,),
        ).fetchone()
        if not row:
            abort(404, "Independent-agent submission not found.")
        if row["scan_status"] != "clean" or row["status"] not in {
            "eligible", "under_assessment", "changes_requested", "awaiting_independent_decision", "accepted_for_publication"
        } or not row["publication_requested"]:
            abort(409, "A clean current case with recorded publication intent is required.")
        from services.intake.originality import require_ready

        require_ready(db, row)
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            abort(400, "Expected JSON object.")
        evidence = (payload.get("permission_evidence") or "").strip() if isinstance(payload.get("permission_evidence"), str) else ""
        if payload.get("sha256") != row["sha256"] or payload.get("signed") is not True or not 80 <= len(evidence) <= 8000:
            abort(400, "Document the actual authority to distribute this PDF under the requested license (80..8000 chars), match sha256, and set signed=true.")
        timestamp = a.iso()
        try:
            db.execute(
                "INSERT INTO agent_release_decisions VALUES(?,?,?,?,?,?)",
                (submission_id, row["sha256"], row["requested_license"], evidence, g.user["id"], timestamp),
            )
            db.execute(
                "INSERT INTO publication_permissions VALUES(?,?,?,?)",
                (submission_id, row["sha256"], row["requested_license"], timestamp),
            )
            db.commit()
        except sqlite3.IntegrityError:
            db.rollback()
            abort(409, "Release authority is already recorded; preserve the prior decision.")
        token_audit("independent_agent_release_authority_verified", submission_id, sha256=row["sha256"], license=row["requested_license"])
        return {
            "submission_id": submission_id,
            "sha256": row["sha256"],
            "license": row["requested_license"],
            "recorded": True,
        }, 201

    app.register_blueprint(api)

    @app.cli.command("create-editorial-agent")
    @click.option("--email", required=True, help="Active MFA-enrolled operator or independent_editor email.")
    @click.option("--name", required=True, help="Human-readable label for this revocable token.")
    @click.option(
        "--scopes",
        default="read,download,message,originality,plan,review,decide",
        help="Comma-separated scopes from: read,download,message,originality,plan,review,decide.",
    )
    @click.option("--days", default=365, type=int, help="Token validity in days (1..730).")
    def create_editorial_agent(email: str, name: str, scopes: str, days: int):
        """Mint a revocable, scoped editorial API Bearer token (secret shown once)."""
        if not 3 <= len(name.strip()) <= 120:
            raise click.ClickException("Token name must be 3..120 characters.")
        if not 1 <= days <= 730:
            raise click.ClickException("--days must be between 1 and 730.")
        try:
            scope_list = _parse_scopes(scopes)
        except ValueError as error:
            raise click.ClickException(str(error)) from error
        db = a.get_db()
        actor = db.execute(
            "SELECT * FROM users WHERE email = ? AND active = 1 AND role IN ('operator','independent_editor') AND totp_secret IS NOT NULL",
            (email.strip().lower(),),
        ).fetchone()
        if not actor:
            raise click.ClickException("An active MFA-enrolled operator or independent_editor account is required.")
        token_id = "EDT-" + secrets.token_hex(8).upper()
        secret_token = "airr_ed_" + secrets.token_urlsafe(32)
        created_at = a.iso()
        expires_at = a.iso(a.now() + timedelta(days=days))
        db.execute(
            "INSERT INTO editorial_tokens(id,user_id,name,token_hash,scopes_json,state,created_at,expires_at) VALUES(?,?,?,?,?,'active',?,?)",
            (token_id, actor["id"], name.strip(), digest(secret_token), json.dumps(scope_list), created_at, expires_at),
        )
        db.commit()
        g.user = actor
        a.audit("editorial_token_created", None, token_id=token_id, name=name.strip(), scopes=scope_list, expires_at=expires_at)
        click.echo(
            json.dumps(
                {
                    "token_id": token_id,
                    "name": name.strip(),
                    "actor_email": actor["email"],
                    "actor_role": actor["role"],
                    "scopes": scope_list,
                    "expires_at": expires_at,
                    "bearer_token": secret_token,
                    "warning": "Store this bearer_token securely now; it will never be shown again.",
                },
                indent=2,
            )
        )

    @app.cli.command("list-editorial-agents")
    def list_editorial_agents():
        """List minted editorial API tokens (never prints secrets or hashes)."""
        rows = a.get_db().execute(
            """SELECT t.id, t.name, u.email, u.role, t.scopes_json, t.state, t.created_at, t.expires_at, t.last_used_at, t.revoked_at
               FROM editorial_tokens t JOIN users u ON u.id = t.user_id ORDER BY t.created_at DESC"""
        ).fetchall()
        items = [
            {
                "token_id": r["id"],
                "name": r["name"],
                "actor_email": r["email"],
                "actor_role": r["role"],
                "scopes": json.loads(r["scopes_json"]),
                "state": r["state"],
                "created_at": r["created_at"],
                "expires_at": r["expires_at"],
                "last_used_at": r["last_used_at"],
                "revoked_at": r["revoked_at"],
            }
            for r in rows
        ]
        click.echo(json.dumps({"tokens": items}, indent=2))

    @app.cli.command("revoke-editorial-agent")
    @click.argument("token_id")
    def revoke_editorial_agent(token_id: str):
        """Immediately revoke an editorial API token by its EDT-... identifier."""
        db = a.get_db()
        row = db.execute("SELECT * FROM editorial_tokens WHERE id = ?", (token_id.strip(),)).fetchone()
        if not row:
            raise click.ClickException("Editorial token not found.")
        if row["state"] == "revoked":
            click.echo(f"{token_id}: already revoked.")
            return
        db.execute(
            "UPDATE editorial_tokens SET state = 'revoked', revoked_at = ? WHERE id = ?",
            (a.iso(), row["id"]),
        )
        db.commit()
        a.audit("editorial_token_revoked", None, token_id=row["id"])
        click.echo(f"{row['id']}: revoked.")
