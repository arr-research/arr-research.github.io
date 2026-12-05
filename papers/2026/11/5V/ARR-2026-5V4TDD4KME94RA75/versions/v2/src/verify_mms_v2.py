"""Exact-Z/Q verifier for ARR-2026-5V4TDD4KME94RA75 v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib
from fractions import Fraction


def verify_all() -> dict:
    # 1. Exact Abel summation by parts over multiple sequence lengths n = 1..8
    abel_checks = 0
    for n in range(1, 9):
        a = [(i * 3 - 5) for i in range(n)]
        b = [(i * 2 + 1) for i in range(n + 1)]
        pref = [0]
        for x in a:
            pref.append(pref[-1] + x)
        lhs = sum(a[i] * b[i] for i in range(n)) + sum(pref[i + 1] * (b[i + 1] - b[i]) for i in range(n))
        rhs = pref[n] * b[n]
        assert lhs == rhs
        abel_checks += 1

    # 2. Pigeonhole MMS upper bound: n * min(v) <= sum(v)
    mms_cases = [
        [10, 12, 15, 11],
        [7, 7, 7, 8, 9],
        [100, 105, 110, 95, 98, 102],
    ]
    for bundles in mms_cases:
        n = len(bundles)
        mu = min(bundles)
        assert n * mu <= sum(bundles)

    # 3. Cleared-denominator (1 - E/D)-MMS bonus & checkpoint rounding checks
    D, E, mu = 20, 1, 100
    v = 100
    step = 5
    c = v - step
    assert (D - E) * mu <= D * c
    assert Fraction(c, mu) == Fraction(19, 20) == Fraction(1) - Fraction(E, D)
    assert (D - E) * mu <= D * (c + 7)

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-5V4TDD4KME94RA75",
        "version": "v2",
        "abel_checks": abel_checks,
        "mms_cases_checked": len(mms_cases),
        "checkpoint_ratio": "19/20",
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_MMS_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
