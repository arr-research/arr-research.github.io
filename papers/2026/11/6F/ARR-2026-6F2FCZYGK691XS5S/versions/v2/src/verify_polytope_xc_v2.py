"""Exact-Z verifier for ARR-2026-6F2FCZYGK691XS5S v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


def mat_mul(U: list[list[int]], V: list[list[int]]) -> list[list[int]]:
    m, r, n = len(U), len(U[0]), len(V[0])
    return [[sum(U[i][k] * V[k][j] for k in range(r)) for j in range(n)] for i in range(m)]


def verify_all() -> dict:
    # 1. Standard d-simplex slack matrix I_{d+1} exact nonnegative factorization upper bound for d = 1..6
    simplex_checks = []
    for d in range(1, 7):
        k = d + 1
        I_k = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
        assert all(x >= 0 for row in I_k for x in row)
        assert mat_mul(I_k, I_k) == I_k
        simplex_checks.append({"d": d, "facets": k, "factorization_size_upper_bound": k})

    # 2. Additive subadditivity A + B <= r1 + r2
    U1 = [[1, 0], [0, 1], [1, 1]]
    V1 = [[2, 1, 0], [0, 3, 4]]
    U2 = [[2], [1], [3]]
    V2 = [[1, 2, 1]]
    for M in (U1, V1, U2, V2):
        assert all(x >= 0 for row in M for x in row)
    A = mat_mul(U1, V1)
    B = mat_mul(U2, V2)
    U_sum = [U1[i] + U2[i] for i in range(3)]
    V_sum = V1 + V2
    assert all(x >= 0 for row in U_sum for x in row)
    assert all(x >= 0 for row in V_sum for x in row)
    S_sum = mat_mul(U_sum, V_sum)
    assert S_sum == [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]

    # 3. One-way nonnegative diagonal scaling closure over Z>=0
    alpha = [2, 3, 5]
    beta = [7, 1, 4]
    assert all(x >= 0 for x in alpha) and all(x >= 0 for x in beta)
    U_sc = [[alpha[i] * U1[i][k] for k in range(2)] for i in range(3)]
    V_sc = [[V1[k][j] * beta[j] for j in range(3)] for k in range(2)]
    assert all(x >= 0 for row in U_sc for x in row)
    assert all(x >= 0 for row in V_sc for x in row)
    S_sc = mat_mul(U_sc, V_sc)
    assert S_sc == [[alpha[i] * A[i][j] * beta[j] for j in range(3)] for i in range(3)]

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-6F2FCZYGK691XS5S",
        "version": "v2",
        "simplex_checks": simplex_checks,
        "additive_subadditivity_rank_upper_bound": 3,
        "diag_scaling_closure_ok": True,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_POLYTOPE_XC_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
