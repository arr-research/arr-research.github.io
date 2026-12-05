# SPDX-License-Identifier: AGPL-3.0-or-later
"""Zero-dependency CLI client for the AIRR revocable Editorial API (/api/v1/editorial/*).

Reads the Bearer token from the AIRR_EDITORIAL_TOKEN environment variable (or --token-file)
and NEVER prints, logs, or echoes the token.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


DEFAULT_BASE = "https://submit.airr.science"


def _load_token(token_file: str | None) -> str:
    if token_file:
        value = Path(token_file).read_text(encoding="utf-8").strip()
    else:
        value = os.environ.get("AIRR_EDITORIAL_TOKEN", "").strip()
    if not value:
        raise SystemExit("Set AIRR_EDITORIAL_TOKEN or pass --token-file to authenticate.")
    return value


def _request(
    base: str,
    token: str,
    method: str,
    path: str,
    *,
    query: dict[str, str] | None = None,
    json_body: object | None = None,
    raw_bytes: bool = False,
) -> object:
    url = base.rstrip("/") + path
    if query:
        filtered = {k: v for k, v in query.items() if v}
        if filtered:
            url += "?" + urlencode(filtered)
    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": "AIRR-Editorial-Client/1.0",
    }
    data = None
    if json_body is not None:
        data = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(req, timeout=60) as resp:  # nosec B310
            body = resp.read()
            if raw_bytes:
                return body
            return json.loads(body.decode("utf-8"))
    except HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        print(f"HTTP {error.code}: {detail}", file=sys.stderr)
        raise SystemExit(1) from error
    except URLError as error:
        print(f"Connection error: {error}", file=sys.stderr)
        raise SystemExit(1) from error


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AIRR Editorial API CLI client (never prints tokens).")
    parser.add_argument("--base", default=os.environ.get("AIRR_INTAKE_ORIGIN", DEFAULT_BASE))
    parser.add_argument("--token-file", default="")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("whoami", help="Verify token identity, role, scopes, and expiration.")

    p_list = sub.add_parser("list", help="List submissions in the review queue.")
    p_list.add_argument("--status", default="")
    p_list.add_argument("--exclude-author", default="")
    p_list.add_argument("--limit", type=int, default=0)

    p_show = sub.add_parser("show", help="Inspect full details of one submission.")
    p_show.add_argument("submission_id")

    p_dl = sub.add_parser("download", help="Download a clean submission PDF.")
    p_dl.add_argument("submission_id")
    p_dl.add_argument("-o", "--output", required=True)

    p_scan = sub.add_parser("originality-scan", help="Run local corpus originality scan.")
    p_scan.add_argument("submission_id")

    p_orev = sub.add_parser("originality-review", help="Submit signed originality review from JSON file.")
    p_orev.add_argument("submission_id")
    p_orev.add_argument("--json-file", required=True)

    p_plan = sub.add_parser("plan", help="Record an assessment plan from JSON file.")
    p_plan.add_argument("submission_id")
    p_plan.add_argument("--json-file", required=True)

    p_rev = sub.add_parser("record-review", help="Record a validated ARR-INTAKE-ASSESS-1.1 report.")
    p_rev.add_argument("submission_id")
    p_rev.add_argument("--json-file", required=True)

    p_msg = sub.add_parser("message", help="Send a private editorial message to the depositor.")
    p_msg.add_argument("submission_id")
    p_msg.add_argument("--body", required=True)

    p_dec = sub.add_parser("decide", help="Record an editorial decision (accept|decline|request_changes).")
    p_dec.add_argument("submission_id")
    p_dec.add_argument("--action", choices=("accept", "decline", "request_changes"), required=True)
    p_dec.add_argument("--reason", required=True)
    p_dec.add_argument("--note", default="")

    p_rel = sub.add_parser("agent-release", help="Record evidenced release clearance for an independent-agent submission.")
    p_rel.add_argument("submission_id")
    p_rel.add_argument("--json-file", required=True)

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    token = _load_token(args.token_file or None)

    if args.cmd == "whoami":
        out = _request(args.base, token, "GET", "/api/v1/editorial/me")
    elif args.cmd == "list":
        q = {"status": args.status, "exclude_author": args.exclude_author}
        if args.limit > 0:
            q["limit"] = str(args.limit)
        out = _request(args.base, token, "GET", "/api/v1/editorial/submissions", query=q)
    elif args.cmd == "show":
        out = _request(args.base, token, "GET", f"/api/v1/editorial/submissions/{args.submission_id}")
    elif args.cmd == "download":
        raw = _request(args.base, token, "GET", f"/api/v1/editorial/submissions/{args.submission_id}/file", raw_bytes=True)
        dest = Path(args.output)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)  # type: ignore[arg-type]
        out = {"submission_id": args.submission_id, "saved_to": str(dest), "bytes": len(raw)}  # type: ignore[arg-type]
    elif args.cmd == "originality-scan":
        out = _request(args.base, token, "POST", f"/api/v1/editorial/submissions/{args.submission_id}/originality-scan", json_body={})
    elif args.cmd == "originality-review":
        payload = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
        out = _request(args.base, token, "POST", f"/api/v1/editorial/submissions/{args.submission_id}/originality-review", json_body=payload)
    elif args.cmd == "plan":
        payload = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
        out = _request(args.base, token, "POST", f"/api/v1/editorial/submissions/{args.submission_id}/plan", json_body=payload)
    elif args.cmd == "record-review":
        payload = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
        out = _request(args.base, token, "POST", f"/api/v1/editorial/submissions/{args.submission_id}/model-review", json_body=payload)
    elif args.cmd == "message":
        out = _request(args.base, token, "POST", f"/api/v1/editorial/submissions/{args.submission_id}/message", json_body={"body": args.body})
    elif args.cmd == "decide":
        out = _request(
            args.base,
            token,
            "POST",
            f"/api/v1/editorial/submissions/{args.submission_id}/decision",
            json_body={"action": args.action, "reason": args.reason, "note": args.note},
        )
    elif args.cmd == "agent-release":
        payload = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
        out = _request(args.base, token, "POST", f"/api/v1/editorial/submissions/{args.submission_id}/agent-release", json_body=payload)
    else:
        raise SystemExit(2)

    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
