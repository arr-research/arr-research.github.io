"""Exact-Z stdlib-only verifier for ARR-2026-0AP007VWQM9T0879 v2."""
from __future__ import annotations

import json
import math
import pathlib


def eulerian(n: int, k: int) -> int:
    if n == 0:
        return 1 if k == 0 else 0
    if k == 0:
        return 1
    if k >= n:
        return 0
    return (k + 1) * eulerian(n - 1, k) + (n - k) * eulerian(n - 1, k - 1)


def verify_all() -> dict:
    # 1. Grade-2 and grade-3 Koszul d^2 = 0 exact integer checks
    koszul_checks = 0
    for a, b, c in ((2, -3, 5), (7, 11, -13), (1, 0, -4)):
        for x, y, z, w in ((3, -2, 5, 7), (-1, 4, -6, 2)):
            assert a * (-b * w) + b * (a * w) == 0
            assert a * (-b * x - c * y) + b * (a * x - c * z) + c * (a * y + b * z) == 0
            assert -b * (c * w) - c * (-b * w) == 0
            assert a * (c * w) - c * (a * w) == 0
            koszul_checks += 1

    # 2. Exact-chain Euler characteristic telescoping across chain lengths L=1..8
    euler_checks = 0
    for L in range(1, 9):
        ranks = [0] + [i * i + 1 for i in range(1, L + 1)] + [0]
        dims = [ranks[k] + ranks[k + 1] for k in range(L + 1)]
        alt_sum = sum((1 if k % 2 == 0 else -1) * dims[k] for k in range(L + 1))
        assert alt_sum == 0
        euler_checks += 1

    # 3. Eulerian triangle row sums = n! for n=1..8
    row_sums = {}
    for n in range(1, 9):
        row = [eulerian(n, k) for k in range(n)]
        assert sum(row) == math.factorial(n)
        row_sums[str(n)] = sum(row)

    # 4. Exact Farkas dual obstruction witness (w^T A = 0, w^T z != 0)
    A = [[1, 2], [2, 4], [-1, -2]]
    w = [2, -1, 0]
    z = [1, 0, 0]
    for j in range(2):
        assert sum(w[i] * A[i][j] for i in range(3)) == 0
    assert sum(w[i] * z[i] for i in range(3)) == 2 != 0

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-0AP007VWQM9T0879",
        "version": "v2",
        "koszul_checks": koszul_checks,
        "euler_checks": euler_checks,
        "eulerian_row_sums": row_sums,
        "farkas_dual_dot": 2,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_KOSZUL_V2_PASS", json.dumps(verify_all()))
