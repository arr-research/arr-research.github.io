"""
Pytest verification suite for ARR-2026-3RH54K4NC58MRSX3 v3.
Covers:
  1. AST zero-float self-audit of `scripts/verify_rle_v3.py`.
  2. Exact 32-dim multiquadratic number-field verification (unitarity, overlaps, uniform & weighted
     spectra, 108D/111D Clarke stationarity, C_3 intertwiner, and 24/24 red-team rejections).
  3. Full symbolic SymPy derivation of the 2-parameter RLE overlap matrices P_{12}, P_{23}, P_{31}
     over Q(sqrt(3), c, p, q, r) directly from U_1, U_2, U_3, verifying:
       - exact unitarity U_j^* U_j = I_6 symbolically on T^2,
       - exact canonical unbiasedness P_{0j} = (1/6) J_6 symbolically on T^2,
       - exact entrywise (108-entry) block-circulant decomposition into (A, B, C_1, C_0, Delta) of Eqs. (9)-(12),
       - exact symbolic C_3 permutation intertwiner Pi_{C3} on ALL of T^2,
       - exact symbolic Cauchy-interlacing Rayleigh quotients s_0(u), s_{2D}(v), k_{2D}(u, v),
       - exact 1D slice chordal distance polynomial D^2(u) and derivative d(D^2)/du(7/10) = -12/625.
"""

import sys
from pathlib import Path

import sympy as S
from sympy.matrices.expressions.kronecker import kronecker_product as kron

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_rle_v3 as ver  # noqa: E402


def test_zero_float_ast_audit():
    vpath = ROOT.joinpath("scripts", "verify_rle_v3.py")
    viols = ver.ast_audit_source(vpath.read_text(encoding="utf-8"), filename=str(vpath))
    assert viols == []


def test_full_exact_multiquadratic_and_red_team():
    cert = ver.run_full_verification(write_output=False)
    assert cert["all_checks_passed"] is True
    assert cert["ast_audit"] == "ZERO_FLOAT_AST_CLEAN"
    assert cert["ast_violations"] == 0
    assert cert["c3_intertwiner_verified"] is True
    assert cert["exact_algebra_report"]["clarke_108d_exact_zero"] is True
    assert cert["exact_algebra_report"]["clarke_111d_exact_zero"] is True
    assert cert["exact_algebra_report"]["clarke_111d_block_traces_S"] == ["1/3", "1/3", "1/3"]
    assert cert["exact_algebra_report"]["clarke_111d_simplex_partials"] == ["9/34", "9/34", "9/34", "9/34"]
    assert cert["exact_algebra_report"]["weighted_gamma"] == "25/34"
    assert cert["red_team_rejected"] == 24
    assert cert["red_team_total"] == 24


def test_symbolic_2d_torus_overlaps_c3_and_interlacing():
    """Verify full 2-parameter RLE torus U_1, U_2, U_3, P_{ab}, C_3 intertwiner, and interlacing symbolically."""
    p, c, q, r = S.symbols("p c q r", real=True)
    w = (-1 + S.I * S.sqrt(3)) / 2
    wb = (-1 - S.I * S.sqrt(3)) / 2
    F = S.Matrix([[1, 1], [1, -1]])
    Z = S.diag(1, -1)
    x = c + S.I * p
    xb = c - S.I * p
    t = (1 - S.I * S.sqrt(3)) * (q + S.I * r) / 2

    def red(expr):
        e = S.expand(expr)
        for _ in range(6):
            e2 = S.expand(e.subs({c**2: 1 - p**2, r**2: 1 - q**2}))
            if e2 == e:
                break
            e = e2
        return e

    def blk(rows):
        return S.BlockMatrix(rows).as_explicit()

    X = S.diag(xb, x)
    Xb = S.diag(x, xb)
    t2 = red(t * t)
    H = S.Matrix([[1, w * t2], [1, -w * t2]])

    U0 = S.eye(6)
    U1 = (S.diag(X, S.I * wb * t * Z * Xb**2, X) * blk([[F, F, F], [F, w * F, wb * F], [H, wb * H, w * H]]) / S.sqrt(6)).applyfunc(red)
    U2 = (blk([[F, F, F], [H, w * H, wb * H], [H, wb * H, w * H]]) / S.sqrt(6)).applyfunc(red)
    U3 = (S.diag(Xb, wb * Xb, -S.I * t * Z * X**2) * blk([[F, F, F], [H, w * H, wb * H], [F, wb * F, w * F]]) / S.sqrt(6)).applyfunc(red)
    Us = [U0, U1, U2, U3]

    # 1. Exact unitarity & canonical unbiasedness symbolically on ALL of T^2
    for j in range(1, 4):
        gram_jj = (Us[j].subs(S.I, -S.I).T * Us[j]).applyfunc(red)
        assert gram_jj == S.eye(6)
        p0j = Us[j].applyfunc(lambda v: red(v * v.subs(S.I, -S.I)))
        assert p0j == S.ones(6) * S.Rational(1, 6)

    # 2. Compute exact symbolic P_{12}, P_{23}, P_{31}
    def pmat(Ua, Ub):
        W = (Ua.subs(S.I, -S.I).T * Ub).applyfunc(red)
        return W.applyfunc(lambda v: red(v * v.subs(S.I, -S.I)))

    P12, P23, P31 = pmat(U1, U2), pmat(U2, U3), pmat(U3, U1)

    # 2b. Verify ALL 36 x 3 = 108 entries of P12, P23, P31 against explicit Eqs. (9)-(12) symbolically!
    u = p * p
    v = p * q
    A = S.Rational(4, 9) * (1 - u) * (1 + u + 2 * v)
    B = S.Rational(1, 9) * (2 * u - 2 * v - 1) ** 2
    C1 = S.Rational(1, 9) * (1 - u) * (4 * u - 4 * v + 1)
    C0 = S.Rational(1, 9) * (4 * u**2 + 4 * u * v - 2 * v**2 - u - 2 * v + 1)
    Delta = S.Rational(2, 9) * S.sqrt(3) * p * r * (2 * u + v - 1)
    Cp = C0 + Delta
    Cm = C0 - Delta
    I3 = S.eye(3)
    Rmat = S.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    R2 = Rmat * Rmat
    D0 = S.Matrix([[A, B], [B, A]])
    D0t = S.Matrix([[B, A], [A, B]])
    O1 = S.Matrix([[C1, Cp], [Cm, C1]])
    O2 = S.Matrix([[C1, Cm], [Cp, C1]])
    O1t = S.Matrix([[Cp, C1], [C1, Cm]])
    O2t = S.Matrix([[Cm, C1], [C1, Cp]])
    P12_exp = (kron(I3, D0) + kron(Rmat, O1) + kron(R2, O2)).applyfunc(red)
    P23_exp = (kron(I3, O1) + kron(Rmat, D0) + kron(R2, O2)).applyfunc(red)
    P31_exp = (kron(I3, O1t) + kron(Rmat, O2t) + kron(R2, D0t)).applyfunc(red)
    assert (P12 - P12_exp).applyfunc(red) == S.zeros(6)
    assert (P23 - P23_exp).applyfunc(red) == S.zeros(6)
    assert (P31 - P31_exp).applyfunc(red) == S.zeros(6)

    # 3. Verify exact symbolic C_3 permutation intertwiner across ALL of T^2!
    I2 = S.eye(2)
    X2 = S.Matrix([[0, 1], [1, 0]])
    Q1 = kron(I3, X2)
    Q2 = kron(Rmat, X2)
    Q3 = kron(R2, I2)
    assert Q1 * Q2 * Q3 == S.eye(6)
    assert (Q1.T * P12 * Q2 - P23).applyfunc(red) == S.zeros(6)
    assert (Q2.T * P23 * Q3 - P31).applyfunc(red) == S.zeros(6)
    assert (Q3.T * P31 * Q1 - P12).applyfunc(red) == S.zeros(6)

    # 4. Verify exact Cauchy-interlacing compressed blocks on ALL of T^2!
    J6 = S.ones(6) * S.Rational(1, 6)
    Q6 = S.eye(6) - J6
    G123 = blk([
        [Q6, P12 - J6, (P31 - J6).T],
        [(P12 - J6).T, Q6, P23 - J6],
        [P31 - J6, (P23 - J6).T, Q6],
    ])
    # Orthonormal basis vectors for:
    # (a) 1_3 x e_- (dim 3 across 3 basis blocks): v_j = (1/sqrt(6)) [1,-1,1,-1,1,-1] in block j
    e_1m = S.Matrix([1, -1, 1, -1, 1, -1]) / S.sqrt(6)
    V_1m = S.zeros(18, 3)
    for j in range(3):
        V_1m[6 * j : 6 * (j + 1), j] = e_1m
    B_1m = (V_1m.T * G123 * V_1m).applyfunc(red)
    u = p * p
    v = p * q
    s0 = S.expand((1 + 4 * u - 8 * u**2) / 3)
    expected_1m = S.Matrix([[1, s0, -s0], [s0, 1, s0], [-s0, s0, 1]])
    assert (B_1m - expected_1m).applyfunc(red) == S.zeros(3)

    # (b) 1_3^perp x e_+ and 1_3^perp x e_- (conjugate block 3 by R^2 x I2 first!)
    # Check eigenvalues of compressed 6x6 blocks on (w_1 x e_+) and (w_1 x e_-) where w_1 = (1,-1,0)/sqrt(2), w_2 = (1,1,-2)/sqrt(6)
    w1 = S.Matrix([1, -1, 0]) / S.sqrt(2)
    ep = S.Matrix([1, 1]) / S.sqrt(2)
    em = S.Matrix([1, -1]) / S.sqrt(2)
    M_list = [I3, I3, R2]
    V_ep = S.zeros(18, 3)
    V_em = S.zeros(18, 3)
    for j in range(3):
        V_ep[6 * j : 6 * (j + 1), j] = kron(M_list[j] * w1, ep)
        V_em[6 * j : 6 * (j + 1), j] = kron(M_list[j] * w1, em)
    B_ep = (V_ep.T * G123 * V_ep).applyfunc(red)
    B_em = (V_em.T * G123 * V_em).applyfunc(red)
    k2d = S.expand((1 - 2 * u + 6 * v - 8 * u * v + 2 * v**2) / 3)
    s2d = S.expand((1 + 2 * v - 2 * v**2) / 3)
    assert (B_ep - S.Matrix([[1, k2d, k2d], [k2d, 1, k2d], [k2d, k2d, 1]])).applyfunc(red) == S.zeros(3)
    assert (B_em - S.Matrix([[1, s2d, -s2d], [s2d, 1, s2d], [-s2d, s2d, 1]])).applyfunc(red) == S.zeros(3)

    # 5. Verify 1D slice chordal distance polynomial D^2(u) and derivative at u = 7/10
    us = S.Symbol("us")
    s0_1d = (1 + 4 * us - 8 * us**2) / 3
    k_1d = 8 * us**2 - 10 * us + 3
    # ||G||_F^2 = 5*1^2 + 3*(1-2s0)^2 + 6*(1+s0)^2 + 2*(1+2k)^2 + 4*(1-k)^2
    frob2 = S.expand(5 + 3 * (1 - 2 * s0_1d) ** 2 + 6 * (1 + s0_1d) ** 2 + 2 * (1 + 2 * k_1d) ** 2 + 4 * (1 - k_1d) ** 2)
    d2_poly = S.expand(1 - (frob2 - 20) / 60)
    expected_d2 = S.expand(-(448 * us**4 - 1024 * us**3 + 888 * us**2 - 352 * us + 25) / 30)
    assert S.simplify(d2_poly - expected_d2) == 0
    assert S.diff(d2_poly, us).subs(us, S.Rational(7, 10)) == S.Rational(-12, 625)
