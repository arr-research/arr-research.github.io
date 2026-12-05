"""Exact-Z stdlib-only verifier for ARR-2026-2FNF76TQBF8W0SRK v2."""
from __future__ import annotations

import json
import pathlib


def verify_all() -> dict:
    # 1. Gram sum-of-squares uniqueness on Fin n
    gram_checks = 0
    for vec in ([0, 0, 0, 0], [1, 0, -2, 0], [0, -3, 0, 5, 0]):
        ss = sum(x * x for x in vec)
        assert (ss == 0) == all(x == 0 for x in vec)
        gram_checks += 1

    # 2. 2D basic tomography switch row/column X-ray invariance
    switch_checks = 0
    for a, b, c, d in ((3, 5, 7, 2), (-1, 4, 0, 9)):
        for s in (-4, 1, 6):
            assert (a + s) + (b - s) == a + b
            assert (c - s) + (d + s) == c + d
            assert (a + s) + (c - s) == a + c
            assert (b - s) + (d + s) == b + d
            switch_checks += 1

    # 3. Geometric sum telescoping (1 - x) * sum_{k<m} x^k = 1 - x^m and root at x=1
    geom_checks = 0
    for m in range(1, 9):
        assert 1 - (1 ** m) == 0
        for x in (-3, -1, 0, 2, 5):
            gs = sum(x ** k for k in range(m))
            assert (1 - x) * gs == 1 - (x ** m)
            geom_checks += 1

    # 4. Theorem 1.6 k=2 r^2-cancellation and Legendre P_2, P_3 parity
    leg_checks = 0
    for r, s, x in ((2, 5, 3), (-4, 1, -2), (7, -3, 5)):
        assert (1 - r * r) + r * (r - s) == 1 - r * s
        assert 3 * ((-x) ** 2) - 1 == 3 * (x ** 2) - 1
        assert 5 * ((-x) ** 3) - 3 * (-x) == -(5 * (x ** 3) - 3 * x)
        leg_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-2FNF76TQBF8W0SRK",
        "version": "v2",
        "gram_checks": gram_checks,
        "switch_checks": switch_checks,
        "geom_checks": geom_checks,
        "legendre_checks": leg_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_RECONFIG_V2_PASS", json.dumps(verify_all()))
