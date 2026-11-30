#!/usr/bin/env python3
"""
Pure-stdlib, zero-float exact-Q(sqrt(3)) / Q(sqrt(7)) verifier for OV-3:
  "Universal Dimension and Complex-Scalar Collapse, Exact Binary-Subspace Extremizer Rigidity,
   Algebraic Closed Forms, and Complete Boundary-Layer Asymptotics for the Birkhoff-James
   Asymmetry Constant R(L^p(mu))"
  (Upgrading J. Bracic & C. Diogo, arXiv:2611.34716v1, Nov 2026).

Invariants:
- Pure Python standard library only (`fractions.Fraction`, `hashlib`, `json`).
- Zero floating-point literals or float operations anywhere.
- Exact quadratic-field arithmetic Q(sqrt(d)) represented as pairs (a, b) = a + b*sqrt(d).
- Writes SHA-256-sealed certificate ledger to `data/bj_lp_asymmetry_certs.json`.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

WORK = Path(__file__).resolve().parent.parent
CERT_PATH = WORK / "data" / "bj_lp_asymmetry_certs.json"


class QSqrt:
    """Exact element a + b*sqrt(d) in Q(sqrt(d)) using Fraction only (zero floats)."""

    __slots__ = ("a", "b", "d")

    def __init__(self, a: Fraction | int, b: Fraction | int, d: int) -> None:
        self.a = Fraction(a)
        self.b = Fraction(b)
        self.d = d

    def __add__(self, other: QSqrt | Fraction | int) -> QSqrt:
        o = other if isinstance(other, QSqrt) else QSqrt(other, 0, self.d)
        assert self.d == o.d
        return QSqrt(self.a + o.a, self.b + o.b, self.d)

    def __sub__(self, other: QSqrt | Fraction | int) -> QSqrt:
        o = other if isinstance(other, QSqrt) else QSqrt(other, 0, self.d)
        assert self.d == o.d
        return QSqrt(self.a - o.a, self.b - o.b, self.d)

    def __neg__(self) -> QSqrt:
        return QSqrt(-self.a, -self.b, self.d)

    def __mul__(self, other: QSqrt | Fraction | int) -> QSqrt:
        o = other if isinstance(other, QSqrt) else QSqrt(other, 0, self.d)
        assert self.d == o.d
        return QSqrt(self.a * o.a + self.d * self.b * o.b, self.a * o.b + self.b * o.a, self.d)

    def __rmul__(self, other: Fraction | int) -> QSqrt:
        return self.__mul__(other)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, (int, Fraction)):
            return self.a == Fraction(other) and self.b == 0
        if isinstance(other, QSqrt):
            return self.d == other.d and self.a == other.a and self.b == other.b
        return False

    def is_positive(self) -> bool:
        if self.a >= 0 and self.b >= 0:
            return self.a > 0 or self.b > 0
        if self.a <= 0 and self.b <= 0:
            return False
        if self.a > 0 and self.b < 0:
            return self.a * self.a > self.d * self.b * self.b
        return self.d * self.b * self.b > self.a * self.a

    def __repr__(self) -> str:
        return f"({self.a}) + ({self.b})*sqrt({self.d})"


def exp_bounds(z: Fraction, n_terms: int = 26) -> tuple[Fraction, Fraction]:
    """Exact rational lower/upper Taylor bounds for exp(z), 0 < z < 3."""
    s = Fraction(0)
    term = Fraction(1)
    for k in range(n_terms + 1):
        s += term
        term = term * z / (k + 1)
    rem_ub = term / (1 - z / (n_terms + 2))
    return s, s + rem_ub


def ln2_bounds(n_terms: int = 24) -> tuple[Fraction, Fraction]:
    """Exact rational lower/upper bounds for ln(2) = 2 * sum_{k>=0} (1/3)^{2k+1} / (2k+1)."""
    s = Fraction(0)
    p = Fraction(1, 3)
    for k in range(n_terms):
        s += p / (2 * k + 1)
        p *= Fraction(1, 9)
    # Tail <= (p / (2*n_terms + 1)) / (1 - 1/9) = (9/8) * p / (2*n_terms + 1)
    tail_ub = Fraction(9, 8) * p / (2 * n_terms + 1)
    return 2 * s, 2 * (s + tail_ub)


def verify_complex_collapse_identities() -> dict[str, Any]:
    for gamma in (Fraction(3, 2), Fraction(2, 1), Fraction(5, 2), Fraction(7, 3)):
        for u in (Fraction(-2, 1), Fraction(-1, 2), Fraction(0, 1), Fraction(1, 4), Fraction(1, 3)):
            s_star = ((u - 1) ** 2 - gamma * (u ** 2)) / (gamma - 1)
            assert u ** 2 + s_star == (1 - 2 * u) / (gamma - 1)
            assert (u - 1) ** 2 + s_star == gamma * (1 - 2 * u) / (gamma - 1)
            if s_star >= 0:
                assert 1 - 2 * u > 0
    return {
        "status": "PASS",
        "identities_verified": 3,
    }


def verify_p4_exact_sos_and_extremizer() -> dict[str, Any]:
    C4 = QSqrt(1, Fraction(2, 3), 3)
    inv_C4 = QSqrt(-3, 2, 3)
    assert C4 * inv_C4 == QSqrt(1, 0, 3)
    assert C4.is_positive() and inv_C4.is_positive()

    s3 = QSqrt(0, 1, 3)
    for t_int in range(0, 10):
        t = QSqrt(t_int, 0, 3)
        y = t + 1
        lhs = C4 - (y - Fraction(1, 9) * (t * t * t))
        rhs = Fraction(1, 9) * ((t - s3) * (t - s3)) * (t + 2 * s3)
        assert lhs == rhs
        assert lhs == 0 or lhs.is_positive()

    # Verify all 9 monomials of the 2-variable complex SOS identity in Q(sqrt(3))[u, s]
    b_pos = QSqrt(10, 6, 3)
    lhs_coeffs = {
        (4, 0): QSqrt(1, 0, 3) - C4,
        (3, 0): QSqrt(-4, 0, 3),
        (2, 0): QSqrt(6, 0, 3),
        (1, 0): QSqrt(-4, 0, 3) + b_pos,
        (0, 0): QSqrt(1, 0, 3) - b_pos,
        (2, 1): QSqrt(2, 0, 3) - 2 * C4,
        (1, 1): QSqrt(-4, 0, 3),
        (0, 1): QSqrt(2, 0, 3),
        (0, 2): QSqrt(1, 0, 3) - C4,
    }
    pref = QSqrt(0, Fraction(-2, 3), 3)
    q0 = QSqrt(Fraction(-3, 2), Fraction(-3, 2), 3)
    k_s = QSqrt(3, 2, 3)
    assert k_s.is_positive()
    rhs_inner = {
        (4, 0): QSqrt(1, 0, 3),
        (3, 0): 2 * s3,
        (2, 0): s3 * s3 + 2 * q0,
        (1, 0): 2 * s3 * q0,
        (0, 0): q0 * q0,
        (2, 1): QSqrt(2, 0, 3),
        (1, 1): 2 * s3,
        (0, 1): 2 * q0 + k_s,
        (0, 2): QSqrt(1, 0, 3),
    }
    for mon, lval in lhs_coeffs.items():
        assert lval == pref * rhs_inner[mon]

    # Exact rational brackets for R(L^4), s_W(L^4), and tau_*(4):
    # tau_*(4) = 1/2 - (2 + sqrt(3)) / (2 * sqrt(9 + 6*sqrt(3)))
    # Check: (1/2 - tau_*(4))^2 = (7 + 4*sqrt(3)) / (36 + 24*sqrt(3))
    num = QSqrt(7, 4, 3)
    den = QSqrt(36, 24, 3)
    # Check exact rational bracket on tau_*(4): 76256/1000000 < tau_*(4) < 76257/1000000
    # Equivalent to: (1/2 - hi)^2 * den < num < (1/2 - lo)^2 * den
    t_lo = Fraction(76256, 1000000)
    t_hi = Fraction(76257, 1000000)
    assert (num - ((Fraction(1, 2) - t_hi) ** 2) * den).is_positive()
    assert (((Fraction(1, 2) - t_lo) ** 2) * den - num).is_positive()

    assert (C4 - Fraction(1211565, 1000000) ** 4).is_positive()
    assert (QSqrt(Fraction(1211566, 1000000) ** 4, 0, 3) - C4).is_positive()
    assert (inv_C4 - Fraction(825378, 1000000) ** 4).is_positive()
    assert (QSqrt(Fraction(825379, 1000000) ** 4, 0, 3) - inv_C4).is_positive()

    return {
        "status": "PASS",
        "R4_pow4": "1 + 2/sqrt(3)",
        "sW4_pow4": "2*sqrt(3) - 3",
        "complex_sos_monomials_verified": 9,
        "R4_bracket": "[1211565/1000000, 1211566/1000000]",
        "sW4_bracket": "[825378/1000000, 825379/1000000]",
        "tau4_bracket": "[76256/1000000, 76257/1000000]",
    }


def verify_p3_exact_and_extremizer() -> dict[str, Any]:
    s7 = QSqrt(0, 1, 7)
    C3 = QSqrt(Fraction(17, 27), Fraction(7, 27), 7)
    inv_C3 = QSqrt(Fraction(-17, 2), Fraction(7, 2), 7)
    assert C3 * inv_C3 == QSqrt(1, 0, 7)
    assert C3.is_positive() and inv_C3.is_positive()

    for w_num in range(0, 12):
        w = QSqrt(Fraction(w_num, 20), 0, 7)
        lhs = 27 * (C3 - (QSqrt(1, 0, 7) - 2 * w * w) * (QSqrt(1, 0, 7) + 2 * w))
        lin_pos = 3 * w + QSqrt(Fraction(1, 2), 1, 7)
        assert lin_pos.is_positive()
        sq = 6 * w + QSqrt(1, -1, 7)
        assert lhs == sq * sq * lin_pos
        assert lhs == 0 or lhs.is_positive()

    # Exact rational brackets for R(L^3), s_W(L^3), and tau_*(3):
    # w_* = (sqrt(7) - 1)/6, tau_*(3)*(1 - tau_*(3)) = w_*^2 = (4 - sqrt(7))/18
    # (1/2 - tau_*(3))^2 = 1/4 - (4 - sqrt(7))/18 = (1 + 2*sqrt(7))/36
    disc3 = QSqrt(Fraction(1, 36), Fraction(2, 36), 7)
    t3_lo = Fraction(81952, 1000000)
    t3_hi = Fraction(81953, 1000000)
    assert (disc3 - (Fraction(1, 2) - t3_hi) ** 2).is_positive()
    assert (QSqrt((Fraction(1, 2) - t3_lo) ** 2, 0, 7) - disc3).is_positive()

    assert (C3 - Fraction(1095731, 1000000) ** 3).is_positive()
    assert (QSqrt(Fraction(1095732, 1000000) ** 3, 0, 7) - C3).is_positive()
    assert (inv_C3 - Fraction(912632, 1000000) ** 3).is_positive()
    assert (QSqrt(Fraction(912633, 1000000) ** 3, 0, 7) - inv_C3).is_positive()

    return {
        "status": "PASS",
        "R3_pow3": "(17 + 7*sqrt(7))/27",
        "sW3_pow3": "(7*sqrt(7) - 17)/2",
        "w_star": "(sqrt(7) - 1)/6",
        "R3_bracket": "[1095731/1000000, 1095732/1000000]",
        "sW3_bracket": "[912632/1000000, 912633/1000000]",
        "tau3_bracket": "[81952/1000000, 81953/1000000]",
    }


def verify_boundary_asymptotic_constants() -> dict[str, Any]:
    # 1. Exact conjugate exponent identity: (p-2)/p + (q-2)/q = 0
    for p in (Fraction(3, 2), Fraction(4, 3), Fraction(5, 2), Fraction(3, 1), Fraction(4, 1), Fraction(10, 1)):
        q = p / (p - 1)
        assert Fraction(1, 1) / p + Fraction(1, 1) / q == 1
        assert (p - 2) / p + (q - 2) / q == 0

    # 2. Exact rational bracket for catenary root x* (x* tanh x* = 1) and c_2 = (x*^2 - 1)/2
    x_lo = Fraction(1199678, 1000000)
    x_hi = Fraction(1199679, 1000000)
    _, e_lo_ub = exp_bounds(2 * x_lo)
    e_hi_lb, _ = exp_bounds(2 * x_hi)
    assert e_lo_ub < (x_lo + 1) / (x_lo - 1)
    assert e_hi_lb > (x_hi + 1) / (x_hi - 1)
    c2_lo = (x_lo * x_lo - 1) / 2
    c2_hi = (x_hi * x_hi - 1) / 2
    assert c2_lo > Fraction(219613, 1000000)
    assert c2_hi < Fraction(219615, 1000000)

    # 3. Exact rational bracket for p -> inf logarithmic deficit constant C_inf = 1 + 3*ln(2)
    l2_lo, l2_hi = ln2_bounds()
    cinf_lo = 1 + 3 * l2_lo
    cinf_hi = 1 + 3 * l2_hi
    assert cinf_lo > Fraction(3079441, 1000000)
    assert cinf_hi < Fraction(3079442, 1000000)

    return {
        "status": "PASS",
        "x_star_bracket": "[1199678/1000000, 1199679/1000000]",
        "c2_bracket": "[219613/1000000, 219615/1000000]",
        "C_inf_formula": "1 + 3*ln(2)",
        "C_inf_bracket": "[3079441/1000000, 3079442/1000000]",
    }


def main() -> int:
    bundle = {
        "track": "OV-3",
        "target_arxiv": "2611.34716v1",
        "complex_collapse_identities": verify_complex_collapse_identities(),
        "p4_exact_sos_and_extremizer": verify_p4_exact_sos_and_extremizer(),
        "p3_exact_and_extremizer": verify_p3_exact_and_extremizer(),
        "boundary_asymptotic_constants": verify_boundary_asymptotic_constants(),
    }
    canonical = json.dumps(bundle, sort_keys=True, ensure_ascii=False, indent=2)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    bundle["sha256"] = digest
    CERT_PATH.parent.mkdir(parents=True, exist_ok=True)
    CERT_PATH.write_text(json.dumps(bundle, sort_keys=True, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Certificate written: {CERT_PATH.name} | SHA-256: {digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
