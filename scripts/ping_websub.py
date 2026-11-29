# SPDX-License-Identifier: AGPL-3.0-or-later
"""Notify the WebSub (PubSubHubbub) hub whenever the AIRR Atom feed is published."""
from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.parse
import urllib.request


DEFAULT_HUB = "https://pubsubhubbub.appspot.com/"
USER_AGENT = "AIRR-WebSub/1.0 (+https://airr.science/)"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ping a WebSub hub with the updated AIRR Atom feed URL.")
    parser.add_argument("--feed-url", required=True, help="Canonical Atom feed URL, e.g. https://airr.science/feed.xml")
    parser.add_argument("--hub", default=DEFAULT_HUB, help="WebSub hub endpoint")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print without sending")
    return parser.parse_args()


def ping_hub(feed_url: str, hub: str = DEFAULT_HUB) -> int:
    parsed = urllib.parse.urlparse(feed_url)
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError(f"feed URL must be an absolute HTTPS URL: {feed_url}")
    data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": feed_url}).encode("utf-8")
    request = urllib.request.Request(
        hub,
        data=data,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.status


def main() -> int:
    args = parse_args()
    if args.dry_run:
        print(f"WebSub dry run: would notify {args.hub} about {args.feed_url}")
        return 0
    try:
        status = ping_hub(args.feed_url, args.hub)
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        print(f"WebSub ping failed: {error}", file=sys.stderr)
        return 1
    if status not in {200, 202, 204}:
        print(f"Unexpected WebSub hub response: HTTP {status}", file=sys.stderr)
        return 1
    print(f"WebSub hub notified ({args.hub}) for {args.feed_url}: HTTP {status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
