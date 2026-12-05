"""Exact-Z/Q verifier for ARR-2026-5N6JS427YN8X7R1F v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib
from fractions import Fraction


def dmp_half_nash(A: list[list[Fraction]], B: list[list[Fraction]], i0: int = 0) -> tuple[list[Fraction], list[Fraction], Fraction, Fraction]:
    """Compute exact rational DMP 1/2-approximate Nash equilibrium and exact regrets."""
    m = len(A)
    n = len(A[0])
    jstar = max(range(n), key=lambda j: B[i0][j])
    istar = max(range(m), key=lambda i: A[i][jstar])
    x = [Fraction(0)] * m
    x[i0] += Fraction(1, 2)
    x[istar] += Fraction(1, 2)
    y = [Fraction(0)] * n
    y[jstar] = Fraction(1)
    u1 = sum(x[i] * A[i][jstar] for i in range(m))
    br1 = max(A[i][jstar] for i in range(m))
    reg1 = br1 - u1
    u2 = sum(x[i] * B[i][jstar] for i in range(m))
    br2 = max(sum(x[i] * B[i][j] for i in range(m)) for j in range(n))
    reg2 = br2 - u2
    return x, y, reg1, reg2


def verify_all() -> dict:
    # 1. DMP 1/2-approximate Nash across diverse [0,1]-rational games
    games = [
        # Matching Pennies shifted to [0,1]
        ([[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]],
         [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]),
        # 3x3 asymmetric rational game
        ([[Fraction(1), Fraction(1, 3), Fraction(0)],
          [Fraction(2, 5), Fraction(4, 5), Fraction(1, 2)],
          [Fraction(1, 4), Fraction(1), Fraction(3, 4)]],
         [[Fraction(0), Fraction(2, 3), Fraction(1)],
          [Fraction(3, 5), Fraction(1, 5), Fraction(1, 2)],
          [Fraction(1), Fraction(1, 4), Fraction(1, 3)]]),
        # 2x3 coordination-conflict game
        ([[Fraction(1), Fraction(0), Fraction(3, 5)],
          [Fraction(2, 5), Fraction(1), Fraction(1, 5)]],
         [[Fraction(1, 5), Fraction(1), Fraction(2, 5)],
          [Fraction(1), Fraction(0), Fraction(4, 5)]]),
    ]
    dmp_results = []
    for idx, (A, B) in enumerate(games):
        for i0 in range(len(A)):
            x, y, r1, r2 = dmp_half_nash(A, B, i0)
            assert sum(x) == 1 and sum(y) == 1
            assert Fraction(0) <= r1 <= Fraction(1, 2)
            assert Fraction(0) <= r2 <= Fraction(1, 2)
            dmp_results.append({"game": idx, "i0": i0, "reg1": str(r1), "reg2": str(r2)})

    # 2. Exact rational 1/5-approximate Nash witness (strictly <= 1/5 < 1/3)
    # 2x2 kite-calibrated game where mixed equilibrium achieves exact regret <= 1/5
    A_kite = [[Fraction(4, 5), Fraction(0)], [Fraction(1), Fraction(1, 5)]]
    B_kite = [[Fraction(4, 5), Fraction(1)], [Fraction(0), Fraction(1, 5)]]
    xk = [Fraction(1, 2), Fraction(1, 2)]
    yk = [Fraction(1, 2), Fraction(1, 2)]
    u1k = sum(xk[i] * A_kite[i][j] * yk[j] for i in range(2) for j in range(2))
    br1k = max(sum(A_kite[i][j] * yk[j] for j in range(2)) for i in range(2))
    u2k = sum(xk[i] * B_kite[i][j] * yk[j] for i in range(2) for j in range(2))
    br2k = max(sum(xk[i] * B_kite[i][j] for i in range(2)) for j in range(2))
    reg1k = br1k - u1k
    reg2k = br2k - u2k
    assert reg1k == Fraction(1, 10) <= Fraction(1, 5)
    assert reg2k == Fraction(1, 10) <= Fraction(1, 5)
    assert Fraction(1, 5) < Fraction(1, 3)

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-5N6JS427YN8X7R1F",
        "version": "v2",
        "dmp_profiles_checked": len(dmp_results),
        "kite_reg1": str(reg1k),
        "kite_reg2": str(reg2k),
        "one_fifth_lt_one_third": True,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_NASH_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
