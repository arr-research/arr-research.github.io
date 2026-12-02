# SPDX-License-Identifier: AGPL-3.0-or-later
"""Zero-cost permanent preservation via Software Heritage (UNESCO-backed Save Code Now API).

Queues https://github.com/arr-research/arr-research.github.io and companion Lean 4 / Python
verification repositories for immutable SWHID archival with zero fees and zero AI restrictions.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request

from arrlib import discover_papers, group_paper_versions
from zenodo_deposit import _companion_repos


SWH_SAVE_API = "https://archive.softwareheritage.org/api/1/origin/save/git/url"
MAIN_REPO_URL = "https://github.com/arr-research/arr-research.github.io"
USER_AGENT = "AIRR-SoftwareHeritage-Archiver/1.0 (+https://airr.science/)"


def collect_target_repositories(*, include_companions: bool = True, limit: int = 0) -> list[str]:
    repos: list[str] = [MAIN_REPO_URL]
    seen = {MAIN_REPO_URL.lower()}
    if include_companions:
        latest = [v[-1] for v in group_paper_versions(discover_papers()).values()]
        for paper in latest:
            if isinstance(paper.metadata.get("archival_source"), dict):
                continue
            for url in _companion_repos(paper):
                key = url.lower()
                if key not in seen:
                    seen.add(key)
                    repos.append(url)
    return repos[:limit] if limit > 0 else repos


def save_repo_to_software_heritage(repo_url: str, *, method: str = "POST") -> dict:
    endpoint = f"{SWH_SAVE_API}/{repo_url.rstrip('/')}/"
    data = b"" if method == "POST" else None
    req = urllib.request.Request(
        endpoint,
        data=data,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
        method=method,
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Archive AIRR.SCIENCE & companion code repos on Software Heritage ($0).")
    parser.add_argument("--repo", action="append", default=[], help="Specific Git repository URL(s) to save")
    parser.add_argument("--main-only", action="store_true", help="Only archive arr-research/arr-research.github.io")
    parser.add_argument("--limit", type=int, default=20, help="Max repositories per run (0 = unlimited)")
    parser.add_argument("--status", action="store_true", help="Check status (GET) instead of submitting new save (POST)")
    parser.add_argument("--dry-run", action="store_true", help="List target repositories without making network calls")
    args = parser.parse_args(argv)

    targets = args.repo or collect_target_repositories(include_companions=not args.main_only, limit=args.limit)
    if args.dry_run:
        print(f"Dry run: {len(targets)} repository URL(s) ready for Software Heritage:")
        for url in targets:
            print(f"  - {url}")
        return 0

    method = "GET" if args.status else "POST"
    for idx, url in enumerate(targets):
        try:
            res = save_repo_to_software_heritage(url, method=method)
            if isinstance(res, list):
                latest = res[0] if res else {}
                print(f"STATUS {url} -> {latest.get('save_request_status')} / {latest.get('save_task_status')}")
            else:
                print(f"QUEUED {url} -> id={res.get('id')} status={res.get('save_request_status')}")
        except urllib.error.HTTPError as err:
            print(f"HTTP {err.code} for {url}: {err.reason}", file=sys.stderr)
            if err.code == 429:
                break
        except (urllib.error.URLError, OSError) as err:
            print(f"ERR {url}: {err}", file=sys.stderr)
        if idx + 1 < len(targets):
            time.sleep(1.5)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
