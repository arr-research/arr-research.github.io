"""Exact-Z/Q stdlib-only verifier for ARR-2026-4N0CFMW6CT8G2ARP v2."""
from __future__ import annotations

from fractions import Fraction
import json
import pathlib


def mat_mul2(X: tuple[int, int, int, int], Y: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (
        X[0] * Y[0] + X[1] * Y[2],
        X[0] * Y[1] + X[1] * Y[3],
        X[2] * Y[0] + X[3] * Y[2],
        X[2] * Y[1] + X[3] * Y[3],
    )


def mat_trans2(X: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (X[0], X[2], X[1], X[3])


def mat_det2(X: tuple[int, int, int, int]) -> int:
    return X[0] * X[3] - X[1] * X[2]


def verify_all() -> dict:
    J2 = (0, 1, -1, 0)
    # 1. Sp(2, Z) symplectic group closure & Williamson covariance determinant invariance
    symp_mats = [(1, 2, 0, 1), (1, 0, -3, 1), (2, 1, 1, 1), (3, 2, 1, 1)]
    cov_mats = [(5, 2, 2, 3), (7, -1, -1, 4), (9, 3, 3, 2)]
    symp_checks = 0
    for S1 in symp_mats:
        assert mat_det2(S1) == 1
        assert mat_mul2(mat_mul2(mat_trans2(S1), J2), S1) == J2
        for S2 in symp_mats:
            S12 = mat_mul2(S1, S2)
            assert mat_det2(S12) == 1
            assert mat_mul2(mat_mul2(mat_trans2(S12), J2), S12) == J2
        for V in cov_mats:
            cong = mat_mul2(mat_mul2(S1, V), mat_trans2(S1))
            assert mat_det2(cong) == mat_det2(V)
            symp_checks += 1

    # 2. Single-mode Pythagorean quadrature defect (Tr V)^2 = 4 det(V) + (a-b)^2 + 4 c^2
    pyth_checks = 0
    for a, b, c in ((5, 5, 0), (5, 3, 0), (7, 4, 2), (10, 6, -3)):
        det_v = a * b - c * c
        assert (a + b) ** 2 == 4 * det_v + (a - b) ** 2 + 4 * c * c
        assert 4 * det_v <= (a + b) ** 2
        if a != b or c != 0:
            assert 4 * det_v < (a + b) ** 2
        pyth_checks += 1

    # 3. Positive-domain PPT entanglement-energy floor (1 - 2*nu_PT)^2 / (8*nu_PT) >= 0
    ppt_checks = 0
    for p, q in ((1, 4), (1, 3), (1, 2), (3, 4), (5, 2)):
        assert p > 0 and q > 0
        nu = Fraction(p, q)
        floor_val = (1 - 2 * nu) ** 2 / (8 * nu)
        assert floor_val == Fraction((q - 2 * p) ** 2, 8 * p * q)
        assert floor_val >= 0
        assert (floor_val == 0) == (q == 2 * p)
        ppt_checks += 1

    # 4. Arbitrary-collar (v != 0 included!) Gaussian Markov Schur-complement decoupling
    markov_checks = 0
    for A, B, C, D, E in ((3, 1, 5, -2, 4), (2, -3, 7, 1, 5)):
        for u, v, w in ((2, 3, -1), (-4, 5, 2), (1, 0, 3), (3, -2, 4)):
            Q = A * u * u + 2 * B * u * v + C * v * v + 2 * D * v * w + E * w * w
            rhs = (
                E * (A * u + B * v) ** 2
                + A * (E * w + D * v) ** 2
                + (A * E * C - E * B * B - A * D * D) * v * v
            )
            assert (A * E) * Q == rhs
            markov_checks += 1

    # 5. Strict cleared-denominator geometric contraction decay (0 < r < q)
    decay_checks = 0
    for r, q in ((1, 2), (2, 3), (3, 5)):
        assert 0 < r < q
        for d in range(6):
            assert r ** (d + 1) < q * (r ** d)
            assert r ** (d + 1) < q ** (d + 1)
            assert Fraction(r, q) ** (d + 1) < Fraction(r, q) ** d
            decay_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-4N0CFMW6CT8G2ARP",
        "version": "v2",
        "symp_congruence_checks": symp_checks,
        "pythagorean_checks": pyth_checks,
        "ppt_floor_checks": ppt_checks,
        "markov_schur_checks": markov_checks,
        "strict_decay_checks": decay_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_GAUSSIAN_V2_PASS", json.dumps(verify_all()))
