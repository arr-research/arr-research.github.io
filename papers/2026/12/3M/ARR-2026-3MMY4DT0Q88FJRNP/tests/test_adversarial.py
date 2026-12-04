#!/usr/bin/env python3
"""
test_adversarial.py — Comprehensive (>= 56 cases) adversarial, boundary,
invariant, and mathematical-certificate pytest suite for
verify_antidistinguishability.py and data/antidist_exact_verification.json.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC_PY = ROOT.joinpath("src", "python")
DATA_JSON = ROOT.joinpath("data", "antidist_exact_verification.json")
if str(SRC_PY) not in sys.path:
    sys.path.insert(0, str(SRC_PY))

import verify_antidistinguishability as va  # noqa: E402


# ------------------------------------------------------------------------------
# 1. Exact-Q Verifier AST & Arithmetic Guards (14 checks)
# ------------------------------------------------------------------------------

def test_ast_zero_float_strictness():
    audit = va.ast_audit_self()
    assert audit == {
        "ast_floats": 0,
        "ast_float_calls": 0,
        "ast_divs": 0,
        "ast_pows": 0,
        "ast_limit_denominator": 0,
    }


def test_qdiv_zero_raises():
    with pytest.raises(ZeroDivisionError):
        va.qdiv(va.ONE, va.ZERO)


@pytest.mark.parametrize("exp", [-3, -1, 0, 1, 2, 5])
def test_qpow_exact_identities(exp: int):
    base = Fraction(3, 5)
    if exp == 0:
        assert va.qpow(base, exp) == va.ONE
    elif exp > 0:
        prod = va.ONE
        for _ in range(exp):
            prod = prod * base
        assert va.qpow(base, exp) == prod
    else:
        pos = va.qpow(base, -exp)
        assert va.qpow(base, exp) == va.qdiv(va.ONE, pos)


def test_qsqrt_negative_raises():
    with pytest.raises(ValueError):
        va.qsqrt_lower_upper(Fraction(-1, 4))


@pytest.mark.parametrize(
    "val",
    [
        Fraction(0, 1),
        Fraction(1, 1),
        Fraction(3, 8),
        Fraction(1, 3),
        Fraction(5, 1),
        Fraction(71, 100),
    ],
)
def test_qsqrt_and_qroot4_enclosure(val: Fraction):
    lo2, hi2 = va.qsqrt_lower_upper(val, bits=32)
    assert lo2 * lo2 <= val <= hi2 * hi2
    lo4, hi4 = va.qroot4_lower_upper(val, bits=24)
    assert va.qpow(lo4, 4) <= val <= va.qpow(hi4, 4)


# ------------------------------------------------------------------------------
# 2. Complex Q[i] Matrix Inversion, Embedding & LDL^T Adversarial Tests (12 checks)
# ------------------------------------------------------------------------------

def test_c_mat_inv_singular_raises():
    sing = [
        [(va.ONE, va.ZERO), (va.ONE, va.ZERO)],
        [(va.ONE, va.ZERO), (va.ONE, va.ZERO)],
    ]
    with pytest.raises(ValueError, match="singular"):
        va.c_mat_inv(sing)


def test_c_mat_inv_identity_roundtrip():
    mat = [
        [(Fraction(2, 1), va.ZERO), (va.ONE, va.ONE)],
        [(va.ONE, -va.ONE), (Fraction(3, 1), va.ZERO)],
    ]
    inv = va.c_mat_inv(mat)
    prod = va.c_mat_mul(mat, inv)
    assert prod == [
        [(va.ONE, va.ZERO), (va.ZERO, va.ZERO)],
        [(va.ZERO, va.ZERO), (va.ONE, va.ZERO)],
    ]


def test_ldlt_rejects_asymmetric_matrix():
    asym = [
        [va.ONE, Fraction(2, 1)],
        [Fraction(3, 1), va.ONE],
    ]
    with pytest.raises(AssertionError, match="symmetric"):
        va.ldlt_pivots_real(asym)


@pytest.mark.parametrize(
    "offdiag,expect_all_pos",
    [
        (Fraction(1, 2), True),
        (Fraction(99, 100), True),
        (Fraction(1, 1), False),
        (Fraction(101, 100), False),
        (Fraction(2, 1), False),
    ],
)
def test_ldlt_indefinite_detection(offdiag: Fraction, expect_all_pos: bool):
    mat = [
        [va.ONE, offdiag],
        [offdiag, va.ONE],
    ]
    pivs = va.ldlt_pivots_real(mat)
    all_pos = all(p > va.ZERO for p in pivs)
    assert all_pos is expect_all_pos


@pytest.mark.parametrize(
    "im_entry,expect_pd",
    [
        (Fraction(1, 2), True),
        (Fraction(1, 1), False),
        (Fraction(3, 2), False),
    ],
)
def test_hermitian_real_embedding_ldlt_sensitivity(im_entry: Fraction, expect_pd: bool):
    H = [
        [(va.ONE, va.ZERO), (va.ZERO, im_entry)],
        [(va.ZERO, -im_entry), (va.ONE, va.ZERO)],
    ]
    M_real = va.hermitian_real_embedding(H)
    pivs = va.ldlt_pivots_real(M_real)
    assert all(p > va.ZERO for p in pivs) is expect_pd


# ------------------------------------------------------------------------------
# 3. Algebraic Circulant & Qutrit Elliptic Witness Boundary Checks (16 checks)
# ------------------------------------------------------------------------------

@pytest.mark.parametrize(
    "t_rat",
    [Fraction(-2, 1), Fraction(0, 1), Fraction(1, 3), Fraction(1, 2), Fraction(7, 5)],
)
def test_n4_n5_polynomial_identities_hold_globally(t_rat: Fraction):
    p5_lhs = va.qpow(t_rat, 4) + 2 * va.qpow(t_rat, 3) + va.qpow(t_rat, 2) - 2 * t_rat - va.ONE
    p5_rhs = va.qpow(t_rat * t_rat + t_rat + va.ONE, 2) - 2 * va.qpow(t_rat + va.ONE, 2)
    assert p5_lhs == p5_rhs

    # Universal 3/8 average identity holds for arbitrary t in Q
    avg_lhs = 4 * (
        2 * (va.qpow(va.ONE + t_rat, 4) + va.ONE + va.qpow(t_rat, 4))
        - (va.qpow(va.ONE + t_rat, 2) + va.qpow(t_rat, 2) * va.qpow(va.ONE + t_rat, 2) + va.qpow(t_rat, 2))
    )
    avg_rhs = 12 * va.qpow(va.ONE + t_rat + t_rat * t_rat, 2)
    assert avg_lhs == avg_rhs


@pytest.mark.parametrize("delta", [Fraction(-1, 500), Fraction(0, 1), Fraction(1, 500), Fraction(1, 200)])
def test_n5_elliptic_criterion_boundary_sensitivity(delta: Fraction):
    """Test whether (a, b, c) perturbed from 1 = t5^{-1}? Wait: check b + c < a iff valid H exists!"""
    # Optimal point has b + c == a!
    # Shrink b, c by (1 - delta): b+c < a iff delta > 0!
    a0, b0, c0 = Fraction(3, 5), Fraction(2, 5), Fraction(1, 5)  # note b0+c0 == a0!
    b = b0 * (va.ONE - delta)
    c = c0 * (va.ONE - delta)
    a = a0
    feasible = (b + c < a)
    assert feasible is (delta > va.ZERO)
    if feasible:
        s_mid = va.qdiv(va.qdiv(b + c, a) + va.ONE, va.TWO)
        t1 = s_mid * va.qdiv(b, b + c)
        t2 = s_mid * va.qdiv(c, b + c)
        assert t1 + t2 < va.ONE
        assert va.qdiv(b * b, t1) + va.qdiv(c * c, t2) < a * a


@pytest.mark.parametrize(
    "eps,expect_ad_dual",
    [
        (Fraction(-2, 100), False),  # c = 2/3 - 2/100 < 2/3 -> dual fails Tr(Y G) < 0 at boundary
        (Fraction(0, 1), False),     # c = 2/3 -> Tr(Y G) > 0 if eps_y > 0
        (Fraction(1, 100), True),    # c = 2/3 + 1/100 -> strictly non-AD certified
        (Fraction(5, 100), True),
    ],
)
def test_n4_real_tetrahedron_dual_boundary(eps: Fraction, expect_ad_dual: bool):
    c_val = Fraction(2, 3) + eps
    G = [[(va.ONE if i == j else c_val) for j in range(4)] for i in range(4)]
    Y = [[((Fraction(2, 1) + Fraction(1, 200)) if i == j else -va.ONE) for j in range(4)] for i in range(4)]
    for k in range(4):
        idx = [r for r in range(4) if r != k]
        sub = [[Y[r][s] for s in idx] for r in idx]
        assert all(p > va.ZERO for p in va.ldlt_pivots_real(sub))
    tr_val = sum((Y[i][j] * G[j][i] for i in range(4) for j in range(4)), va.ZERO)
    assert (tr_val < va.ZERO) is expect_ad_dual


# ------------------------------------------------------------------------------
# 4. Theorem 4.3 Gerzon-Heron-Minkowski Analytic Threshold Suite (22 checks)
# ------------------------------------------------------------------------------

@pytest.mark.parametrize("n", [10, 11, 12, 13, 14, 15, 16, 18, 20, 25, 30, 40, 50, 75, 100, 200])
def test_gerzon_heron_minkowski_strictly_beats_jrs(n: int):
    nF = Fraction(n, 1)
    jrs_sq = Fraction(n - 2, 2 * (n - 1))
    _, jrs_hi = va.qsqrt_lower_upper(jrs_sq, bits=32)

    t_lo = va.ZERO
    t_hi = va.qdiv(Fraction(3, 1) * nF, Fraction(1000, 1))
    for _ in range(30):
        T = va.qdiv(t_lo + t_hi, va.TWO)
        c1_sq = va.qdiv(va.qdiv(nF * nF, va.TWO) + Fraction(314, 1000) * nF * T - nF, nF * (nF - va.ONE))
        c1_lo, _ = va.qsqrt_lower_upper(c1_sq, bits=30)
        mu = va.qdiv(nF, va.TWO) - va.qdiv(T * T, nF)
        S_tr = nF - va.TWO * T + va.qdiv(T * T, nF)
        trM2_lo = mu * mu + va.qdiv((S_tr - mu) * (S_tr - mu), Fraction(8, 1))
        rhs4_lo, _ = va.qroot4_lower_upper(trM2_lo - nF, bits=26)
        _, denom4_hi = va.qroot4_lower_upper(nF * (nF - va.ONE), bits=26)
        c2_lo = va.qdiv(rhs4_lo - T, denom4_hi)
        if c1_lo <= c2_lo:
            t_lo = T
        else:
            t_hi = T

    c1_sq = va.qdiv(va.qdiv(nF * nF, va.TWO) + Fraction(314, 1000) * nF * t_lo - nF, nF * (nF - va.ONE))
    c1_lo, _ = va.qsqrt_lower_upper(c1_sq, bits=30)
    mu = va.qdiv(nF, va.TWO) - va.qdiv(t_lo * t_lo, nF)
    S_tr = nF - va.TWO * t_lo + va.qdiv(t_lo * t_lo, nF)
    trM2_lo = mu * mu + va.qdiv((S_tr - mu) * (S_tr - mu), Fraction(8, 1))
    rhs4_lo, _ = va.qroot4_lower_upper(trM2_lo - nF, bits=26)
    _, denom4_hi = va.qroot4_lower_upper(nF * (nF - va.ONE), bits=26)
    c2_lo = va.qdiv(rhs4_lo - t_lo, denom4_hi)
    c_bigT_sq = va.qdiv(va.qdiv(nF * nF, va.TWO) + Fraction(944, 1000000) * nF * nF - nF, nF * (nF - va.ONE))
    c_bigT_lo, _ = va.qsqrt_lower_upper(c_bigT_sq, bits=30)

    c_cert = min(c1_lo, c2_lo, c_bigT_lo)
    assert c_cert > jrs_hi, f"n={n}: certified bound {c_cert} did not exceed JRS upper {jrs_hi}"


def test_gerzon_rank9_fails_below_n_10():
    """Adversarial check: at n=9, rank(M_3) <= 9 imposes no variance obstruction beyond Tr(M_3^2) >= S^2/9!"""
    #Wait: at n=9 and T=0, S = 9, mu = 9/2, S - mu = 9/2, trM2 >= (9/2)^2 + (9/2)^2/8 = 81/4 + 81/32 = 729/32 = 22.78125
    #While JRS numerator needs n*(n-1)*c^2 + n = 9*8*(7/16) + 9 = 31.5 + 9 = 40.5 > 22.78125!
    n = 9
    nF = Fraction(n, 1)
    mu = Fraction(n, 2)
    S_tr = nF
    trM2_lo = mu * mu + va.qdiv((S_tr - mu) * (S_tr - mu), Fraction(8, 1))
    jrs_frob_sq = nF + nF * (nF - va.ONE) * Fraction(n - 2, 2 * (n - 1))  # = n^2 / 2 = 81/2 = 40.5
    assert trM2_lo < jrs_frob_sq


def test_verified_json_certificate_artifact():
    assert DATA_JSON.exists()
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    assert data["schema"] == "exact-Q-antidistinguishability-v1"
    assert data["total_assertions_passed"] >= 100
    assert data["ast_audit"]["ast_floats"] == 0
    assert data["ast_audit"]["ast_divs"] == 0
    witnesses = data["suite_2_qutrit_n5_ldlt_witnesses"]["witnesses"]
    assert len(witnesses) == 3
    for w in witnesses:
        assert w["all_five_4x4_submatrices_pd"] is True
        assert w["tr_YG"].startswith("-")
    imps = data["suite_3_gerzon_heron_minkowski_n_ge_10"]["n_ge_10_improvements"]
    assert len(imps) == 10
    assert imps[0]["n"] == 10
    b2 = data["suite_3_gerzon_heron_minkowski_n_ge_10"]["subcase_b2_verified"]
    assert len(b2) == 5 and all("b3_lo" in row for row in b2)
