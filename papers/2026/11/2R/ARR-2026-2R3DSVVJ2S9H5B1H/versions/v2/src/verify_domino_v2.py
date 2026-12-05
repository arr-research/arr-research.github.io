"""Exact-Z verifier for ARR-2026-2R3DSVVJ2S9H5B1H v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


def verify_all() -> dict:
    # 1. Checkerboard parity balance across 441 base points in [-10, 10]^2
    parity_checks = 0
    for x in range(-10, 11):
        for y in range(-10, 11):
            p0 = (x + y) % 2
            ph = ((x + 1) + y) % 2
            pv = (x + (y + 1)) % 2
            assert p0 + ph == 1 and p0 + pv == 1
            parity_checks += 1

    # 2. Simultaneous tiling of [0, d1*d2) by d1-tiles and d2-tiles
    sim_checks = []
    for d1, d2 in ((2, 3), (3, 5), (4, 7), (5, 6)):
        n = d1 * d2
        tiles1 = [set(range(q * d1, (q + 1) * d1)) for q in range(d2)]
        tiles2 = [set(range(q * d2, (q + 1) * d2)) for q in range(d1)]
        assert set().union(*tiles1) == set(range(n)) and sum(len(t) for t in tiles1) == n
        assert set().union(*tiles2) == set(range(n)) and sum(len(t) for t in tiles2) == n
        sim_checks.append({"d1": d1, "d2": d2, "box": n})

    # 3. Laurent/polynomial divisibility boosting: (x^a - 1) | (x^(a*b) - 1)
    boost_checks = 0
    for x in (-3, -2, 2, 3, 5):
        for a in range(1, 5):
            for b in range(1, 5):
                denom = (x ** a) - 1
                num = (x ** (a * b)) - 1
                quot = sum((x ** a) ** j for j in range(b))
                assert denom * quot == num
                boost_checks += 1

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-2R3DSVVJ2S9H5B1H",
        "version": "v2",
        "parity_checks": parity_checks,
        "simultaneous_box_checks": sim_checks,
        "divisibility_boost_checks": boost_checks,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_DOMINO_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
