"""Fetch and archive all 80 m wind-speed series from NREL SAM at pinned commit 784177b6."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)
COMMIT = "784177b634fa1475fda6672b70595e087a238aea"


def main():
    api = f"https://api.github.com/repos/NatLabRockies/SAM/contents/deploy/wind_resource?ref={COMMIT}"
    req = urllib.request.Request(api, headers={"User-Agent": "Node5-AIRR"})
    items = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))
    srws = sorted([it for it in items if it["name"].endswith(".srw")], key=lambda x: x["name"])

    archive = {"sam_commit": COMMIT, "height_m": 80, "sites": []}
    for it in srws:
        name = it["name"]
        raw = urllib.request.urlopen(it["download_url"], timeout=45).read()
        sha = hashlib.sha256(raw).hexdigest()
        rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig", errors="strict"))))
        cols = [i for i, (k, h, u) in enumerate(zip(rows[2], rows[4], rows[3])) if (k, h, u) == ("Speed", "80", "m/s")]
        if not cols:
            print(f"SKIP_NO_80M {name}")
            continue
        col = cols[0]
        speeds_str = [r[col].strip() for r in rows[5:] if r]
        assert len(speeds_str) == 8760, f"{name}: {len(speeds_str)}"
        archive["sites"].append({
            "file": name,
            "site_id": name[:-4],
            "source_sha256": sha,
            "speeds_80m": speeds_str,
        })

    arch_path = OUT_DIR / "sam_us_sites_80m.json"
    arch_path.write_text(json.dumps(archive, separators=(",", ":")) + "\n", encoding="utf-8")
    n_sites = len(archive["sites"])
    print(f"ARCHIVED_SITES={n_sites}")
    print(f"ARCHIVE_BYTES={arch_path.stat().st_size} SHA256={hashlib.sha256(arch_path.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
