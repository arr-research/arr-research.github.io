"""Exact-Z/Q stdlib-only verifier for ARR-2026-4HZ8AEZJQJ9S3BHV v2."""
from __future__ import annotations

from fractions import Fraction
import json
import pathlib


def mat_mul2(A: tuple[int, int, int, int], B: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (
        A[0] * B[0] + A[1] * B[2],
        A[0] * B[1] + A[1] * B[3],
        A[2] * B[0] + A[3] * B[2],
        A[2] * B[1] + A[3] * B[3],
    )


def strassen_mul2(A: tuple[int, int, int, int], B: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    a, b, c, d = A
    e, f, g, h = B
    m1 = (a + d) * (e + h)
    m2 = (c + d) * e
    m3 = a * (f - h)
    m4 = d * (g - e)
    m5 = (a + b) * h
    m6 = (c - a) * (e + f)
    m7 = (b - d) * (g + h)
    return (m1 + m4 - m5 + m7, m3 + m5, m2 + m4, m1 - m2 + m3 + m6)


def verify_all() -> dict:
    # 1. Universal 2x2 Strassen 7-product bilinear identity across 16 integer matrix pairs
    mats = [(1, 2, 3, 4), (-2, 5, 1, -3), (7, -4, 6, 2), (0, -1, 8, 5)]
    strassen_checks = 0
    for A in mats:
        for B in mats:
            assert strassen_mul2(A, B) == mat_mul2(A, B)
            strassen_checks += 1

    # 2. Exact-rational harmonic-reciprocal saturation equivalence 1/x + 1/y <= 1/z <-> (x+y)*z <= x*y
    harm_checks = 0
    for x, y, z in (
        (Fraction(2), Fraction(3), Fraction(1)),
        (Fraction(6), Fraction(6), Fraction(3)),
        (Fraction(5, 2), Fraction(7, 3), Fraction(3, 2)),
        (Fraction(3), Fraction(4), Fraction(2)),
        (Fraction(4, 3), Fraction(5, 2), Fraction(1, 1)),
    ):
        lhs = Fraction(1) / x + Fraction(1) / y <= Fraction(1) / z
        rhs = (x + y) * z <= x * y
        assert lhs == rhs
        harm_checks += 1

    # 3. Exact-rational AM-GM phase-transition floor (2*r + 1)^2 / (4*r) >= 2 (tight at r = 1/2)
    amgm_checks = 0
    for r in (Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 2), Fraction(5, 3)):
        val = (2 * r + 1) ** 2 / (4 * r)
        assert val >= 2
        assert (val == 2) == (r == Fraction(1, 2))
        amgm_checks += 1

    # 4. Dominance quadratic 8*e^2 - 40*e + 49 irreducibility over Q (never 0 for any p/q)
    irred_checks = 0
    for q in range(1, 9):
        for p in range(-10, 26):
            poly_val = 8 * p * p - 40 * p * q + 49 * q * q
            assert 2 * poly_val == (4 * p - 10 * q) ** 2 - 2 * q * q
            assert poly_val != 0
            irred_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-4HZ8AEZJQJ9S3BHV",
        "version": "v2",
        "strassen_checks": strassen_checks,
        "harmonic_checks": harm_checks,
        "amgm_phase_checks": amgm_checks,
        "irreducibility_checks": irred_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_MMPHASE_V2_PASS", json.dumps(verify_all()))
