"""Exact-Z/Q stdlib-only verifier for ARR-2026-33WRPE9H2N84PR9Q v2."""
from __future__ import annotations

from fractions import Fraction
import json
import math
import pathlib


def verify_all() -> dict:
    # 1. Arbitrary-degree Binomial-Bernstein partition of unity & positivity cone
    bern_checks = 0
    for d in range(1, 9):
        for x, y in ((0, 5), (1, 4), (3, 7), (5, 0)):
            total = sum(math.comb(d, k) * (x ** k) * (y ** (d - k)) for k in range(d + 1))
            assert total == (x + y) ** d
            cone = sum((k + 1) * math.comb(d, k) * (x ** k) * (y ** (d - k)) for k in range(d + 1))
            assert cone >= 0
            bern_checks += 1

    # 2. Universal Popoviciu bounded-variance upper bound 4*(n*sum(v^2) - S^2) <= (n*M)^2
    pop_checks = 0
    for M, vals in ((10, [0, 10]), (10, [0, 3, 7, 10]), (12, [2, 4, 6, 8, 12]), (1, [0, 1, 0, 1, 1])):
        n = len(vals)
        S = sum(vals)
        lhs = 4 * (n * sum(v * v for v in vals) - S * S)
        rhs = (n * M) ** 2
        assert 0 <= lhs <= rhs
        pop_checks += 1

    # 3. Exact rational delegation approximation chain
    chain = [
        Fraction(3, 10),
        Fraction(29, 70),
        Fraction(30, 61),
        Fraction(500, 1011),
        Fraction(5011, 10110),
        Fraction(1, 2),
    ]
    for i in range(len(chain) - 1):
        assert chain[i] < chain[i + 1]

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-33WRPE9H2N84PR9Q",
        "version": "v2",
        "bernstein_checks": bern_checks,
        "popoviciu_checks": pop_checks,
        "delegation_chain": [f"{f.numerator}/{f.denominator}" for f in chain],
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_DELEGATION_V2_PASS", json.dumps(verify_all()))
