"""Exact-Z stdlib-only verifier for ARR-2026-1E5QXZDKD291RAWQ v2."""
from __future__ import annotations

import json
import pathlib


def mat2_mul(A: tuple[int, int, int, int], B: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (
        A[0] * B[0] + A[1] * B[2],
        A[0] * B[1] + A[1] * B[3],
        A[2] * B[0] + A[3] * B[2],
        A[2] * B[1] + A[3] * B[3],
    )


def perm3(M: list[list[int]]) -> int:
    return (
        M[0][0] * (M[1][1] * M[2][2] + M[1][2] * M[2][1])
        + M[0][1] * (M[1][0] * M[2][2] + M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] + M[1][1] * M[2][0])
    )


def det3(M: list[list[int]]) -> int:
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def verify_all() -> dict:
    # 1. Mat2 Clifford-Pauli generators & (aX + bZ)^2 = (a^2 + b^2) I_2
    I2 = (1, 0, 0, 1)
    X = (0, 1, 1, 0)
    Z = (1, 0, 0, -1)
    assert mat2_mul(X, X) == I2 and mat2_mul(Z, Z) == I2
    assert mat2_mul(X, Z) == tuple(-v for v in mat2_mul(Z, X))
    clifford_checks = 0
    for a, b in ((2, 3), (-4, 5), (7, -1), (0, 6), (3, -8)):
        L = (b, a, a, -b)
        assert mat2_mul(L, L) == (a * a + b * b, 0, 0, a * a + b * b)
        clifford_checks += 1

    # 2. 2x2 and 3x3 permanent vs determinant exact separation & char-2 collapse
    perm2_checks = 0
    for a, b, c, d in ((1, 2, 3, 4), (5, -2, 3, 7), (1, 1, 1, 1), (0, 4, -5, 2)):
        p2, d2 = a * d + b * c, a * d - b * c
        assert p2 - d2 == 2 * b * c and p2 + d2 == 2 * a * d and (p2 - d2) % 2 == 0
        perm2_checks += 1

    mats3 = [
        [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
        [[1, 2, 3], [4, 5, 6], [7, 8, 10]],
        [[2, -1, 3], [0, 4, -2], [5, 1, 1]],
        [[1, 0, 2], [3, 1, 0], [0, 2, 1]],
    ]
    perm3_checks = 0
    for M in mats3:
        p3, d3 = perm3(M), det3(M)
        odd_sum = M[0][0] * M[1][2] * M[2][1] + M[0][1] * M[1][0] * M[2][2] + M[0][2] * M[1][1] * M[2][0]
        assert p3 - d3 == 2 * odd_sum
        assert (p3 - d3) % 2 == 0
        perm3_checks += 1
    assert perm3(mats3[0]) == 6 and det3(mats3[0]) == 0

    # 3. Arbitrary-dimension Boolean XOR involution & unit-Hamming single-bit flips
    xor_flip_checks = 0
    for d in (2, 3, 4, 5):
        x = [i % 2 for i in range(d)]
        y = [(i + 1) % 2 for i in range(d)]
        assert [(xi ^ yi) ^ yi for xi, yi in zip(x, y)] == x
        for k in range(d):
            xf = [1 - v if i == k else v for i, v in enumerate(x)]
            assert sum(a != b for a, b in zip(x, xf)) == 1
            xor_flip_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-1E5QXZDKD291RAWQ",
        "version": "v2",
        "clifford_checks": clifford_checks,
        "perm2_checks": perm2_checks,
        "perm3_checks": perm3_checks,
        "xor_flip_checks": xor_flip_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_VPVNP_V2_PASS", json.dumps(verify_all()))
