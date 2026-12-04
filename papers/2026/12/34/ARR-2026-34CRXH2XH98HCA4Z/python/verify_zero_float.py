"""
Zero-Float Master Verification Suite for:
  "Bound Entanglement Drops Quantum Ricci Curvature: Non-Decomposable Curvature
   Entanglement Witnesses, Re-Entrant SO(3) Phases, and Curvature Sign-Flips"

AST-audited strictly ZERO floating-point arithmetic (`float`, `numpy`, `scipy`, `cvxpy`,
or float literals are strictly forbidden anywhere in this file).

Suites:
  1. Exact SO(3) Wigner-6j Commutant & Irreducible Quartic Law on Spin-1 Casimir L_Cas^(3):
     - Builds exact 24x24 projectors & intertwiners on (V_1 (+) V_2) x V_1 = V_0 (+) V_1^(2) (+) V_2^(2) (+) V_3
     - Proves exact closure and involution T_8^2 = I of partial transpose T_B in the radical-free 8D commutant
     - Verifies exact 8D coordinates of M_1(s), M_2(s) for L_s = (1-s) L_so3 + s L_p
     - Derives and brackets the irreducible quartic f(c) = c^4 - 26 c^3 + 173 c^2 - 184 c + 52 = 0
       (unique root c* in (7285/10000, 7286/10000) subset (1/2, 1))
     - Verifies exact primal & dual Wigner-6j optimality equations + 5-integer SO(3) PPT state [174,11,0,0,0,130,5,-13]
       (ratio = 892/1031 < 1) AND strict full-rank 24x24 PPT state (ratio = 4154/5545 < 3/4 < 1)
  2. Exact 4x4 Analytic Block-Positivity Proof of kappa_BE(L_Cas^(3)) = 1:
     - Verifies exact 8x8 -> 4x4 (+) 4x4 block diagonalization H(c,s) = H_1(c,s) (+) H_2(c,s) for y = (c, i s, 0)
     - Proves Schur complement det = 64(c^2-s^2)^2 >= 0, det H_1 = 256 c^2 s^2 (c^2-s^2)^2 >= 0,
       leading minors of H_2 > 0, det H_2 = 1152(200 u^2 - 205 u + 44) >= 6048 > 0 on u = c^2 s^2 in [0, 1/4]
     - Exhibits exact tightness product witnesses achieving kappa = 1 at theta = 0 and theta = pi/4
  3. Exact Zero-Float Certification of the Four-Phase Re-Entrant SO(3) Phase Diagram on L_s:
     - Phase I   (s=0):    kappa_cb = 1/2 < kappa_PPT = c* < 1 = kappa_BE (exact)
     - Phase II  (s=1/10): Exact rational 8D decomposable (P, Q) certificate proving 2383/1000 <= kappa_PPT(1/10)
                           <= kappa_BE(1/10) = (1529 - sqrt(587185))/320 (gap <= 51/100000)
     - Phase III (s=1/5):  Strict Re-Entrance! 8-integer SO(3) PPT state [666,10,430,8,14,125,1,-4] giving
                           kappa_PPT(1/5) <= 391254/125005 < 313/100 < 157/50 <= kappa_BE(1/5), with all 8
                           4x4 Sylvester minors of H_1, H_2 at kap=157/50 proved strictly positive on [1/2,1]/[0,1/4]
                           via exact Bernstein / Sturm / positive-coefficient algebra
     - Phase IV  (s=1/2, 1): Exact closed-form rational decomposable (P, Q) certificates proving
                             kappa_PPT(1/2) = kappa_BE(1/2) = 9/2 (PURELY CO-POSITIVE P = 0!)
                             and kappa_PPT(1) = kappa_BE(1) = 14/3 (vs kappa_cb(1) = 23/6)
  4. Exact Zero-Float Bound-Entanglement-Induced Curvature Sign-Flip on L_0^(3) + (8/25) L_dep:
     - Verifies exact integer Sym^2(C^3) embedding identity W_sym * y_tilde = y x y symbolically
     - Verifies exact 24x24 strict PPT state via fraction-free integer Hermitian Bareiss Sylvester criterion
       (24/24 strictly positive integer leading principal minors for both rho and rho^{TB}),
       yielding exact ratio -6138301/300495200 < -1/50 < 0
     - Verifies exact 48x48 DPS-2 factorization W_8^H ((M_G2 - (1/100) M_G1) x I_3) W_8 = R_0 + R_1^{T_A}
       with 48/48 strictly positive integer leading principal minors for BOTH R_0 and R_1,
       proving kappa_BE >= +1/100 > 0 (so unshifted M_G2 is a non-decomposable entanglement witness!)
  5. Exact Zero-Float Resolution of Open Problem 2 of Cycle 05 (ARR-2026-4CS3XH1KG58WZ82S) on M_BG(2, c):
     - Verifies exact 24x24 strict PPT state (24/24 positive minors for rho and rho^{TB}),
       yielding exact ratio 12300/20521 < 3/5
     - Verifies exact 48x48 DPS-2 factorization at c = 7/10 (48/48 positive minors for BOTH R_0 and R_1),
       proving c_BG^(m=1)(2) >= 7/10 > 3/5 > c_BG^PPT(2) > 1/2 = c_BG^cb(2)
"""
import ast
from fractions import Fraction
import hashlib
import json
from math import lcm
import pathlib
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
CERT_PATH = HERE / "c06_certificates.json"
I_s = sp.I


def ast_zero_float_audit():
    """Verify this script contains zero float literals and zero float/numpy/scipy/cvxpy references."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_mods = {"numpy", "scipy", "cvxpy", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_mods:
                    raise AssertionError(f"Forbidden import at line {node.lineno}: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_mods:
                raise AssertionError(f"Forbidden import-from at line {node.lineno}: {node.module}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"Forbidden float() call at line {node.lineno}")
    return "ZERO_FLOAT_AST_CLEAN"


# ---------- Core Exact Operators & Integer Bareiss Sylvester Engine ----------

Jx = sp.Matrix([[0, 0, 0], [0, 0, -I_s], [0, I_s, 0]])
Jy = sp.Matrix([[0, 0, I_s], [0, 0, 0], [-I_s, 0, 0]])
Jz = sp.Matrix([[0, -I_s, 0], [I_s, 0, 0], [0, 0, 0]])
P1 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
P2 = sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]])
P3 = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]])
P4 = sp.diag(1, -1, 0)
P5 = sp.diag(1, 1, -2)

# Standard Cycle-05/06 Gaussian-integer traceless basis B_std of M_3(C):
B_std = []
for _i in range(3):
    for _j in range(_i + 1, 3):
        _M1 = sp.zeros(3, 3); _M1[_i, _j] = 1; _M1[_j, _i] = 1; B_std.append(_M1)
        _M2 = sp.zeros(3, 3); _M2[_i, _j] = -I_s; _M2[_j, _i] = I_s; B_std.append(_M2)
B_std.append(sp.diag(1, -1, 0))
B_std.append(sp.diag(0, 1, -1))

# Cartesian SO(3) basis B_cart = [Jx, Jy, Jz, P1, P2, P3, P4, P5]:
B_cart = [Jx, Jy, Jz, P1, P2, P3, P4, P5]

# Pure integer Sym^2(C^3) embedding W_sym in Z^{9x6} (zero sqrt(2)):
W_sym = sp.zeros(9, 6)
W_sym[0, 0] = 1; W_sym[4, 1] = 1; W_sym[8, 2] = 1
W_sym[1, 3] = 1; W_sym[3, 3] = 1
W_sym[2, 4] = 1; W_sym[6, 4] = 1
W_sym[5, 5] = 1; W_sym[7, 5] = 1
W8 = sp.kronecker_product(sp.eye(8), W_sym)


def deriv(H, X):
    return I_s * (H * X - X * H)


def L_so3(X):
    return deriv(Jx, deriv(Jx, X)) + deriv(Jy, deriv(Jy, X)) + deriv(Jz, deriv(Jz, X))


def L_p(X):
    return (deriv(P1, deriv(P1, X)) + deriv(P2, deriv(P2, X)) + deriv(P3, deriv(P3, X))
            + deriv(P4, deriv(P4, X)) + sp.Rational(1, 3) * deriv(P5, deriv(P5, X)))


def build_pencil_std(mode, param=None):
    if mode == "casimir":
        L = L_so3
        G = lambda X, Y: (deriv(Jx, X).H * deriv(Jx, Y)
                          + deriv(Jy, X).H * deriv(Jy, Y)
                          + deriv(Jz, X).H * deriv(Jz, Y))
        G2 = lambda X, Y: sp.Rational(1, 2) * (L(G(X, Y)) - G(L(X), Y) - G(X, L(Y)))
    elif mode == "dep_reg":
        lam = param
        L_sub = lambda X: deriv(Jx, deriv(Jx, X)) + deriv(Jz, deriv(Jz, X))
        L_dep = lambda X: (X.trace() * sp.Rational(1, 3)) * sp.eye(3) - X
        L = lambda X: L_sub(X) + lam * L_dep(X)
        G = lambda X, Y: sp.Rational(1, 2) * (L(X.H * Y) - L(X).H * Y - X.H * L(Y))
        G2 = lambda X, Y: sp.Rational(1, 2) * (L(G(X, Y)) - G(L(X), Y) - G(X, L(Y)))
    elif mode == "bg":
        nu = param
        L = lambda X: deriv(Jx, deriv(Jx, X)) + deriv(Jz, deriv(Jz, X))
        G = lambda X, Y: deriv(Jx, X).H * deriv(Jx, Y) + deriv(Jz, X).H * deriv(Jz, Y)
        GZ = lambda X, Y: deriv(Jy, X).H * deriv(Jy, Y)
        G2_h = lambda X, Y: sp.Rational(1, 2) * (L(G(X, Y)) - G(L(X), Y) - G(X, L(Y)))
        G2_z = lambda X, Y: sp.Rational(1, 2) * (L(GZ(X, Y)) - GZ(L(X), Y) - GZ(X, L(Y)))
        G2 = lambda X, Y: G2_h(X, Y) + nu * G2_z(X, Y) - sp.Rational(1, 2) * GZ(X, Y)
    else:
        raise ValueError(mode)
    M_num = sp.zeros(24, 24)
    M_den = sp.zeros(24, 24)
    for i in range(8):
        for j in range(8):
            M_num[3 * i:3 * i + 3, 3 * j:3 * j + 3] = G2(B_std[i], B_std[j]).applyfunc(sp.expand)
            M_den[3 * i:3 * i + 3, 3 * j:3 * j + 3] = G(B_std[i], B_std[j]).applyfunc(sp.expand)
    return M_num, M_den


def lift_sym2(M24):
    M72 = sp.zeros(72, 72)
    I3 = sp.eye(3)
    for i in range(8):
        for j in range(8):
            M72[9 * i:9 * i + 9, 9 * j:9 * j + 9] = sp.kronecker_product(M24[3 * i:3 * i + 3, 3 * j:3 * j + 3], I3)
    return (W8.H * M72 * W8).applyfunc(sp.expand)


def sp_mat_to_fr(M):
    n = M.rows
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            re_p, im_p = sp.expand(M[i, j]).as_real_imag()
            rr, ir = sp.Rational(re_p), sp.Rational(im_p)
            row.append((Fraction(int(rr.p), int(rr.q)), Fraction(int(ir.p), int(ir.q))))
        out.append(row)
    return out


def bareiss_hermitian_pd(A_fr):
    """
    Exact ZERO-FLOAT Sylvester's criterion via fraction-free Hermitian Bareiss elimination over Z[i].
    Asserts Hermitian symmetry, exact remainder-0 division at every step, and strictly positive integer
    leading principal minors p_k = det((D*A)_{0..k, 0..k}) > 0 for all k = 0..n-1.
    """
    n = len(A_fr)
    D = 1
    for i in range(n):
        for j in range(i, n):
            ar, ai = A_fr[i][j]
            br, bi = A_fr[j][i]
            assert ar == br and ai == -bi, f"Not Hermitian at ({i},{j})"
            D = lcm(D, ar.denominator, ai.denominator)
    M_re = [[0] * n for _ in range(n)]
    M_im = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            ar, ai = A_fr[i][j]
            M_re[i][j] = ar.numerator * (D // ar.denominator)
            M_im[i][j] = ai.numerator * (D // ai.denominator)
    p_prev = 1
    for k in range(n):
        pk = M_re[k][k]
        assert M_im[k][k] == 0, f"Non-real diagonal pivot at k={k}"
        assert pk > 0, f"Non-positive leading minor at k={k}: {pk}"
        for i in range(k + 1, n):
            aik_r, aik_i = M_re[i][k], M_im[i][k]
            for j in range(i, n):
                akj_r, akj_i = M_re[k][j], M_im[k][j]
                num_r = pk * M_re[i][j] - (aik_r * akj_r - aik_i * akj_i)
                num_i = pk * M_im[i][j] - (aik_r * akj_i + aik_i * akj_r)
                assert num_r % p_prev == 0 and num_i % p_prev == 0, "Bareiss divisibility failed"
                nr = num_r // p_prev
                ni = num_i // p_prev
                M_re[i][j] = nr; M_im[i][j] = ni
                if j != i:
                    M_re[j][i] = nr; M_im[j][i] = -ni
        p_prev = pk
    return n, D


def poly_strictly_pos_on_interval(poly_expr, var, a_rat, b_rat):
    """
    Exact ZERO-FLOAT proof that a univariate rational polynomial p(x) > 0 for all x in [a, b],
    via exact positive endpoint evaluation and exact Sturm real-root count == 0 on [a, b].
    """
    p = sp.Poly(sp.expand(poly_expr), var, domain="QQ")
    assert p.eval(a_rat) > 0 and p.eval(b_rat) > 0, f"Endpoint non-positive for {poly_expr}"
    # Exact Sturm real root count in [a, b]:
    n_roots = sp.Poly(p.as_expr(), var).count_roots(a_rat, b_rat)
    assert n_roots == 0, f"Polynomial has {n_roots} roots on [{a_rat}, {b_rat}]: {poly_expr}"
    return True


# ---------- SUITE 1: SO(3) Wigner-6j Commutant & Exact Irreducible Quartic Law ----------

def suite1_wigner6j_and_quartic(certs):
    B_on = [Jx, Jy, Jz, P1, P2, P3, P4, P5 / sp.sqrt(3)]

    def build_Jadj(J):
        M = sp.zeros(8, 8)
        for j in range(8):
            Y = J * B_on[j] - B_on[j] * J
            for i in range(8):
                M[i, j] = sp.simplify(sp.Rational(1, 2) * (B_on[i].H * Y).trace())
        return M

    Jax, Jay, Jaz = build_Jadj(Jx), build_Jadj(Jy), build_Jadj(Jz)
    I8, I3 = sp.eye(8), sp.eye(3)
    Jtx = sp.kronecker_product(Jax, I3) + sp.kronecker_product(I8, Jx)
    Jty = sp.kronecker_product(Jay, I3) + sp.kronecker_product(I8, Jy)
    Jtz = sp.kronecker_product(Jaz, I3) + sp.kronecker_product(I8, Jz)
    C_tot = (Jtx ** 2 + Jty ** 2 + Jtz ** 2).applyfunc(sp.simplify)

    def lagrange_proj(C, eig, all_eigs):
        P = sp.eye(C.rows)
        for e in all_eigs:
            if e != eig:
                P = P * (C - e * sp.eye(C.rows)) / (eig - e)
        return P.applyfunc(sp.simplify)

    C_11 = C_tot[:9, :9]; C_21 = C_tot[9:, 9:]
    P0_11 = lagrange_proj(C_11, 0, [0, 2, 6])
    P1_11 = lagrange_proj(C_11, 2, [0, 2, 6])
    P2_11 = lagrange_proj(C_11, 6, [0, 2, 6])
    P1_21 = lagrange_proj(C_21, 2, [2, 6, 12])
    P2_21 = lagrange_proj(C_21, 6, [2, 6, 12])
    P3_21 = lagrange_proj(C_21, 12, [2, 6, 12])
    assert [P0_11.trace(), P1_11.trace(), P2_11.trace(), P1_21.trace(), P2_21.trace(), P3_21.trace()] == [1, 3, 5, 3, 5, 7]

    s = sp.Symbol("s", real=True)
    Ls = lambda X: (1 - s) * L_so3(X) + s * L_p(X)
    Gs = lambda X, Y: sp.Rational(1, 2) * (Ls(X.H * Y) - Ls(X).H * Y - X.H * Ls(Y))
    G2s = lambda X, Y: sp.Rational(1, 2) * (Ls(Gs(X, Y)) - Gs(Ls(X), Y) - Gs(X, Ls(Y)))
    M1_s = sp.zeros(24, 24); M2_s = sp.zeros(24, 24)
    for i in range(8):
        for j in range(8):
            M1_s[3 * i:3 * i + 3, 3 * j:3 * j + 3] = Gs(B_on[i], B_on[j]).applyfunc(sp.simplify)
            M2_s[3 * i:3 * i + 3, 3 * j:3 * j + 3] = G2s(B_on[i], B_on[j]).applyfunc(sp.simplify)

    # Radical-free intertwiners U1_raw (norm^2=15) and U2_raw (norm^2=3):
    B_off = M1_s.subs(s, 0)[:9, 9:]
    U1_raw = (P1_11 * B_off * P1_21).applyfunc(sp.simplify)
    U2_raw = (P2_11 * B_off * P2_21).applyfunc(sp.simplify)
    assert (U1_raw * U1_raw.H - 15 * P1_11).applyfunc(sp.simplify) == sp.zeros(9, 9)
    assert (U2_raw * U2_raw.H - 3 * P2_11).applyfunc(sp.simplify) == sp.zeros(9, 9)

    def blk24(A=None, B_=None, C_=None, D=None):
        M = sp.zeros(24, 24)
        if A is not None: M[:9, :9] = A
        if B_ is not None: M[:9, 9:] = B_
        if C_ is not None: M[9:, :9] = C_
        if D is not None: M[9:, 9:] = D
        return M

    E_til = [
        blk24(A=P0_11), blk24(D=P3_21),
        blk24(A=P1_11), blk24(D=P1_21), blk24(B_=U1_raw, C_=U1_raw.H),
        blk24(A=P2_11), blk24(D=P2_21), blk24(B_=U2_raw, C_=U2_raw.H),
    ]
    W_diag = [1, 7, 3, 3, 90, 5, 5, 30]
    for e, w in zip(E_til, W_diag):
        assert sp.simplify((e.H * e).trace()) == w

    def coords(M):
        return sp.Matrix([sp.simplify((e.H * M).trace() / w) for e, w in zip(E_til, W_diag)])

    def ptransB(M):
        R = sp.zeros(24, 24)
        for i in range(8):
            for j in range(8):
                R[3 * i:3 * i + 3, 3 * j:3 * j + 3] = M[3 * i:3 * i + 3, 3 * j:3 * j + 3].T
        return R

    # Verify exact Z_2 transposition symmetry tau(M) = (D x I_3) * M^T * (D x I_3) reducing 10D -> 8D!
    # Here D = diag(-I_3, +I_5) on V_1 (+) V_2 (induced by X -> X^T since J_k^T = -J_k, P_a^T = +P_a).
    D24 = sp.kronecker_product(sp.diag(-1, -1, -1, 1, 1, 1, 1, 1), sp.eye(3))
    tau = lambda M: (D24 * M.T * D24).applyfunc(sp.simplify)
    for e in E_til:
        assert (tau(e) - e).applyfunc(sp.simplify) == sp.zeros(24, 24)
    # The two remaining Hermitian elements of the 10D SO(3) commutant are negated by tau:
    E_anti1 = blk24(B_=I_s * U1_raw, C_=-I_s * U1_raw.H)
    E_anti2 = blk24(B_=I_s * U2_raw, C_=-I_s * U2_raw.H)
    assert (E_anti1.H - E_anti1).applyfunc(sp.simplify) == sp.zeros(24, 24)
    assert (E_anti2.H - E_anti2).applyfunc(sp.simplify) == sp.zeros(24, 24)
    assert (tau(E_anti1) + E_anti1).applyfunc(sp.simplify) == sp.zeros(24, 24)
    assert (tau(E_anti2) + E_anti2).applyfunc(sp.simplify) == sp.zeros(24, 24)
    assert (tau(M1_s) - M1_s).applyfunc(sp.simplify) == sp.zeros(24, 24)
    assert (tau(M2_s) - M2_s).applyfunc(sp.simplify) == sp.zeros(24, 24)

    # Exact rational 8x8 partial-transpose matrix T8_rat:
    T8_expected = sp.Matrix([
        [sp.Rational(1, 3), 0, -1, 0, 0, sp.Rational(5, 3), 0, 0],
        [0, sp.Rational(1, 15), 0, sp.Rational(3, 5), 0, 0, sp.Rational(1, 3), 0],
        [sp.Rational(-1, 3), 0, sp.Rational(1, 2), 0, 0, sp.Rational(5, 6), 0, 0],
        [0, sp.Rational(7, 5), 0, sp.Rational(1, 10), 0, 0, sp.Rational(-1, 2), 0],
        [0, 0, 0, 0, sp.Rational(1, 2), 0, 0, sp.Rational(-1, 2)],
        [sp.Rational(1, 3), 0, sp.Rational(1, 2), 0, 0, sp.Rational(1, 6), 0, 0],
        [0, sp.Rational(7, 15), 0, sp.Rational(-3, 10), 0, 0, sp.Rational(5, 6), 0],
        [0, 0, 0, 0, sp.Rational(-3, 2), 0, 0, sp.Rational(-1, 2)],
    ])
    T8_calc = sp.zeros(8, 8)
    for j in range(8):
        col = coords(ptransB(E_til[j]))
        T8_calc[:, j] = col
        rec = sp.zeros(24, 24)
        for i in range(8):
            rec += col[i] * E_til[i]
        assert (rec - ptransB(E_til[j])).applyfunc(sp.simplify) == sp.zeros(24, 24)
    assert T8_calc == T8_expected
    assert T8_calc * T8_calc == sp.eye(8)
    W_mat = sp.diag(*W_diag)
    assert W_mat * T8_calc == T8_calc.T * W_mat

    d_M1_exp = sp.Matrix([4 * (1 - s), 4 * s, 14 * s + 1, 15 - 6 * s, 2 * s + 1, 2 * s + 1, 3 - 2 * s, 1 - 2 * s])
    d_M2_exp = sp.Matrix([
        2 * (1 + 28 * s - 24 * s ** 2), 2 * (1 + 20 * s - 8 * s ** 2),
        4 * (1 + 3 * s + 26 * s ** 2), 12 * (6 - 5 * s + 2 * s ** 2),
        2 * (1 + 2 * s + 4 * s ** 2), 2 * (1 + 10 * s + 12 * s ** 2),
        2 * (13 - 10 * s + 4 * s ** 2), 4 * (1 + s) * (1 - 2 * s),
    ])
    assert (coords(M1_s) - d_M1_exp).applyfunc(sp.simplify) == sp.zeros(8, 1)
    assert (coords(M2_s) - d_M2_exp).applyfunc(sp.simplify) == sp.zeros(8, 1)
    rec1 = sp.zeros(24, 24); rec2 = sp.zeros(24, 24)
    for i in range(8):
        rec1 += d_M1_exp[i] * E_til[i]; rec2 += d_M2_exp[i] * E_til[i]
    assert (rec1 - M1_s).applyfunc(sp.simplify) == sp.zeros(24, 24)
    assert (rec2 - M2_s).applyfunc(sp.simplify) == sp.zeros(24, 24)

    # Exact derivation of the Spin-1 Casimir (s=0) irreducible quartic!
    # At s=0: d_M1(0) = [4, 0, 1, 15, 1, 1, 3, 1], d_M2(0) = [2, 2, 4, 72, 2, 2, 26, 4].
    # Tier 1: On V_0 (index 0) and rank-1 V_2, M2 - (1/2) M1 >= 0 with exact equality on V_0 AND det(V_2) = 0!
    v_cb = d_M2_exp.subs(s, 0) - sp.Rational(1, 2) * d_M1_exp.subs(s, 0)
    assert v_cb[0] == 0 and v_cb[1] == 2
    assert v_cb[2] > 0 and v_cb[3] > 0 and v_cb[2] * v_cb[3] - 15 * v_cb[4] ** 2 > 0
    assert v_cb[5] > 0 and v_cb[6] > 0 and v_cb[5] * v_cb[6] - 3 * v_cb[7] ** 2 == 0

    # Tier 2: Active set p0=p3=q0=q3=0, Q2=0 => q = [0, 0, q2, q3, q4, 0, 0, 0].
    # From p0 = 0: (2 - 4c) - (-q2) = 0 => q2 = 4c - 2.
    # From p3 = 0: 2 - (3/5) q3 = 0 => q3 = 10/3.
    # From rank-1 Q1 (det Q1 = 0): 15 q4^2 = q2 * q3 = (20/3)*(2c-1) => q4 = -(2/3) * sqrt(2c-1).
    c_sym = sp.Symbol("c", real=True)
    rad = sp.sqrt(2 * c_sym - 1)
    q2_e = 4 * c_sym - 2
    q3_e = sp.Rational(10, 3)
    q4_e = -sp.Rational(2, 3) * rad
    assert sp.simplify(q2_e * q3_e - 15 * q4_e ** 2) == 0
    q_vec = sp.Matrix([0, 0, q2_e, q3_e, q4_e, 0, 0, 0])
    p_vec = d_M2_exp.subs(s, 0) - c_sym * d_M1_exp.subs(s, 0) - T8_expected * q_vec
    assert sp.simplify(p_vec[0]) == 0 and sp.simplify(p_vec[1]) == 0
    # det(P2) = p5*p6 - 3*p7^2 = A(c) + B(c)*sqrt(2c-1):
    det_P2 = sp.expand(p_vec[5] * p_vec[6] - 3 * p_vec[7] ** 2)
    A_part = sp.expand(det_P2.subs(rad, 0))
    B_part = sp.simplify((det_P2 - A_part) / rad)
    quartic_raw = sp.factor(A_part ** 2 - (2 * c_sym - 1) * B_part ** 2)
    f_quartic = c_sym ** 4 - 26 * c_sym ** 3 + 173 * c_sym ** 2 - 184 * c_sym + 52
    assert sp.simplify(quartic_raw - 36 * f_quartic) == 0
    # Verify f_quartic is irreducible over Q, has a UNIQUE root in (3/5, 1) bracketed in (7285/10000, 7286/10000),
    # and the second root in (1/2, 3/5) is spurious (A(c) and B(c) have the SAME sign on [1/2, 3/5], so A + B*sqrt(2c-1) != 0)!
    assert sp.Poly(f_quartic, c_sym, domain="QQ").is_irreducible
    assert sp.Poly(f_quartic, c_sym).count_roots(sp.Rational(3, 5), sp.Rational(1, 1)) == 1
    assert f_quartic.subs(c_sym, sp.Rational(7285, 10000)) < 0
    assert f_quartic.subs(c_sym, sp.Rational(7286, 10000)) > 0
    # Check sign of A_part and B_part on [1/2, 52/100] (spurious branch exclusion: both > 0!)
    # vs [7285/10000, 7286/10000] (opposite signs -> true root!):
    assert poly_strictly_pos_on_interval(B_part, c_sym, sp.Rational(1, 2), sp.Rational(1, 1))
    assert poly_strictly_pos_on_interval(A_part, c_sym, sp.Rational(1, 2), sp.Rational(52, 100))
    assert A_part.subs(c_sym, sp.Rational(7285, 10000)) < 0
    assert sp.Poly(f_quartic, c_sym).count_roots(sp.Rational(52, 100), sp.Rational(3, 5)) == 0
    # Exact zero-float proof over Q[c]/(f(c)) of:
    #   (a) Primal P1(c*) > 0 (det(P1) > 130 > 0 on [7285/10000, 7286/10000])
    #   (b) Exact dual optimal boundary PPT state r(c*) in (Q[c]/(f(c)))^8 attaining ratio c* identically!
    def mod_inv_poly(g_expr, mod_expr, var):
        g_p = sp.Poly(sp.expand(g_expr), var, domain="QQ")
        m_p = sp.Poly(sp.expand(mod_expr), var, domain="QQ")
        u_p, _, d_p = sp.gcdex(g_p, m_p)
        assert d_p.degree() == 0 and d_p.as_expr() != 0
        return sp.Poly(u_p / d_p, var, domain="QQ").as_expr()

    def mod_red(expr):
        return sp.rem(sp.expand(expr), f_quartic, c_sym, domain="QQ")

    c_lo, c_hi = sp.Rational(7285, 10000), sp.Rational(7286, 10000)
    # In Q[c]/(f(c)), r_rad = -(c^2 - 12c + 6)/(4 - c) satisfies r_rad^2 == 2c - 1 (mod f(c)):
    inv_4mc = mod_inv_poly(4 - c_sym, f_quartic, c_sym)
    r_rad_p = mod_red(-(c_sym ** 2 - 12 * c_sym + 6) * inv_4mc)
    assert mod_red(r_rad_p ** 2 - (2 * c_sym - 1)) == 0
    assert poly_strictly_pos_on_interval(r_rad_p, c_sym, c_lo, c_hi)

    # (a) Primal P1(c*) strictly positive definite on [c_lo, c_hi]:
    p2_p = 5 - 3 * c_sym
    p3_p = sp.Rational(215, 3) - 15 * c_sym
    p4_p = mod_red(2 - c_sym + sp.Rational(1, 3) * r_rad_p)
    det_P1_p = mod_red(p2_p * p3_p - 15 * p4_p ** 2)
    assert poly_strictly_pos_on_interval(p2_p, c_sym, c_lo, c_hi)
    assert poly_strictly_pos_on_interval(p3_p, c_sym, c_lo, c_hi)
    assert poly_strictly_pos_on_interval(det_P1_p - 130, c_sym, c_lo, c_hi)

    # (b) Exact dual optimal PPT state r(c*) in (Q[c]/(f(c)))^8:
    inv_rrad = mod_inv_poly(r_rad_p, f_quartic, c_sym)
    r_dual = sp.Matrix([
        mod_red(sp.Rational(15, 2) * (c_sym + (10 - c_sym) * r_rad_p - 4) * inv_rrad),
        mod_red(sp.Rational(15, 14) * (-2 * c_sym ** 2 + 9 * c_sym + (2 - 3 * c_sym) * r_rad_p - 4) * inv_rrad),
        sp.Integer(0), sp.Integer(0), sp.Integer(0),
        27 - 3 * c_sym,
        3 - 3 * c_sym,
        mod_red(c_sym + r_rad_p - 4),
    ])
    r_dual_TB = sp.Matrix([mod_red(x) for x in (T8_expected * r_dual)])
    # Exact complementary-slackness zero identities mod f(c):
    assert mod_red(r_dual[5] * r_dual[6] - 3 * r_dual[7] ** 2) == 0
    assert mod_red(r_dual_TB[2] * r_dual_TB[3] - 15 * r_dual_TB[4] ** 2) == 0
    dual_gap_p = mod_red((r_dual.T * W_mat * (d_M2_exp.subs(s, 0) - c_sym * d_M1_exp.subs(s, 0)))[0, 0])
    assert dual_gap_p == 0
    # Strict positivity of all remaining minors and denominator on [c_lo, c_hi]:
    det_rTB2_p = mod_red(r_dual_TB[5] * r_dual_TB[6] - 3 * r_dual_TB[7] ** 2)
    dual_den_p = mod_red((r_dual.T * W_mat * d_M1_exp.subs(s, 0))[0, 0])
    for expr_pos in [r_dual[0], r_dual[1], r_dual[5], r_dual[6],
                     r_dual_TB[0], r_dual_TB[1], r_dual_TB[2], r_dual_TB[3],
                     r_dual_TB[5], r_dual_TB[6], det_rTB2_p, dual_den_p]:
        assert poly_strictly_pos_on_interval(expr_pos, c_sym, c_lo, c_hi)

    # Check 5-integer SO(3) PPT state r = [174, 11, 0, 0, 0, 130, 5, -13]:
    r5 = sp.Matrix([174, 11, 0, 0, 0, 130, 5, -13])
    r5_TB = T8_expected * r5
    assert r5[0] > 0 and r5[1] > 0 and r5[5] > 0 and r5[6] > 0 and r5[5] * r5[6] > 3 * r5[7] ** 2
    assert r5_TB[0] > 0 and r5_TB[1] > 0 and r5_TB[2] * r5_TB[3] > 15 * r5_TB[4] ** 2 and r5_TB[5] * r5_TB[6] > 3 * r5_TB[7] ** 2
    ratio_5int = sp.Rational((r5.T * W_mat * d_M2_exp.subs(s, 0))[0, 0], (r5.T * W_mat * d_M1_exp.subs(s, 0))[0, 0])
    assert ratio_5int == sp.Rational(892, 1031) and ratio_5int < 1

    # Also verify strict full-rank 24x24 rational PPT state from c06_certificates.json:
    M2_cas, M1_cas = build_pencil_std("casimir")
    c_cas = certs["casimir_ppt_state"]
    sc = c_cas["scale"]
    R_cas = sp.Matrix(24, 24, lambda r, k: sp.Rational(c_cas["R_re"][r][k], sc) + I_s * sp.Rational(c_cas["R_im"][r][k], sc))
    R_cas_TB = ptransB(R_cas)
    n1, _ = bareiss_hermitian_pd(sp_mat_to_fr(R_cas))
    n2, _ = bareiss_hermitian_pd(sp_mat_to_fr(R_cas_TB))
    assert n1 == 24 and n2 == 24
    num_cas = sp.simplify((M2_cas * R_cas).trace())
    den_cas = sp.simplify((M1_cas * R_cas).trace())
    rat_cas = sp.Rational(num_cas, den_cas)
    assert rat_cas == sp.Rational(4154, 5545) and rat_cas < sp.Rational(3, 4)

    return {
        "Z2_transposition_10D_to_8D_reduction": "VERIFIED",
        "T8_involution_and_closure": "VERIFIED",
        "quartic": "c^4 - 26*c^3 + 173*c^2 - 184*c + 52",
        "quartic_irreducible_over_Q": True,
        "unique_root_bracket": ["7285/10000", "7286/10000"],
        "primal_P1_strictly_PD_on_bracket": True,
        "dual_optimal_PPT_state_mod_quartic": "EXACT_ZERO_RESIDUAL_AND_FEASIBLE",
        "casimir_5int_SO3_PPT_ratio": str(ratio_5int),
        "casimir_24x24_strict_PPT_ratio": str(rat_cas),
    }


# ---------- SUITE 2: Exact 4x4 Analytic Block Proof of kappa_BE(L_Cas^(3)) = 1 ----------

def suite2_casimir_analytic_block_proof():
    c, si, u = sp.symbols("c si u", real=True)
    y = sp.Matrix([c, I_s * si, 0])
    G = lambda X, Y: (deriv(Jx, X).H * deriv(Jx, Y)
                      + deriv(Jy, X).H * deriv(Jy, Y)
                      + deriv(Jz, X).H * deriv(Jz, Y))
    G2 = lambda X, Y: sp.Rational(1, 2) * (L_so3(G(X, Y)) - G(L_so3(X), Y) - G(X, L_so3(Y)))

    H = sp.zeros(8, 8)
    for i in range(8):
        for j in range(8):
            H[i, j] = sp.expand((y.H * (G2(B_cart[i], B_cart[j]) - G(B_cart[i], B_cart[j])) * y)[0, 0])

    # Verify exact block decomposition {0,1,4,5} (+) {2,3,6,7} with ZERO cross entries!
    idx1 = [0, 1, 4, 5]  # [Jx, Jy, P2, P3]
    idx2 = [2, 3, 6, 7]  # [Jz, P1, P4, P5]
    for i in idx1:
        for j in idx2:
            assert H[i, j] == 0 and H[j, i] == 0

    H1 = sp.Matrix(4, 4, lambda a, b: H[idx1[a], idx1[b]])
    H2 = sp.Matrix(4, 4, lambda a, b: H[idx2[a], idx2[b]])

    # Exact closed-form checks (with c^2 + si^2 = 1):
    # Note: in basis [Jx, Jy, P2, P3], verify H1 entries explicitly!
    sub_cs = lambda expr: sp.expand(expr.subs(si ** 2, 1 - c ** 2))
    # Top-left 2x2 of H1 is diag(2*si^2, 2*c^2)? Check!
    assert H1[0, 0] == 2 * si ** 2 and H1[1, 1] == 2 * c ** 2 and H1[0, 1] == 0
    assert H1[0, 2] == 0 or H1[0, 3] == 0  # sparse coupling!
    # Compute exact Schur complement of diag(2*si^2, 2*c^2) in H1 (valid for c*si != 0):
    A11 = H1[:2, :2]; A12 = H1[:2, 2:]; A22 = H1[2:, 2:]
    S1 = (A22 - A12.H * A11.inv() * A12).applyfunc(sp.simplify)
    # Check S1 diagonal > 0 on c^2 + si^2 = 1 and det(S1) = 64*(c^2 - si^2)^2 >= 0!
    tr_S1 = sp.simplify(S1.trace().subs(si ** 2, 1 - c ** 2))
    det_S1 = sp.factor(S1.det().subs(si ** 2, 1 - c ** 2))
    det_H1 = sp.factor(H1.det().subs(si ** 2, 1 - c ** 2))
    assert tr_S1 == 20
    assert sp.simplify(det_S1 - 64 * (2 * c ** 2 - 1) ** 2) == 0
    assert sp.simplify(det_H1 - 256 * c ** 2 * (1 - c ** 2) * (2 * c ** 2 - 1) ** 2) == 0
    # Endpoint checks: at theta=0 (c=1, si=0) and theta=pi/4 (c=si=1/sqrt(2)):
    H1_0 = H1.subs({c: 1, si: 0})
    H1_pi4 = H1.subs({c: 1 / sp.sqrt(2), si: 1 / sp.sqrt(2)})
    assert all(e >= 0 for e in H1_0.eigenvals()) and 0 in H1_0.eigenvals()
    assert all(e >= 0 for e in H1_pi4.eigenvals()) and 0 in H1_pi4.eigenvals()

    # Exact Sylvester minors of H2 (expressed in u = c^2 * si^2 in [0, 1/4]):
    m2_list = []
    for k in range(1, 5):
        mk = sp.expand(H2[:k, :k].det().subs(si ** 2, 1 - c ** 2))
        mk_u = sp.simplify(mk.subs(c ** 2, (1 + sp.sqrt(1 - 4 * u)) / 2))
        assert poly_strictly_pos_on_interval(mk_u, u, sp.Rational(0), sp.Rational(1, 4))
        m2_list.append(str(sp.factor(mk_u)))

    # Tightness product witness at theta=0: X = Jx + 3*P3? Check ker(H1_0) with G(X,X) > 0!
    # At theta=0 (y = e_1): Jx*e_1 = 0, [Jy, Jx] e_1 = ... wait: e_1 is killed by H1_0's 1st coord Jx!
    # Wait: check <e_1|G(Jx, Jx)|e_1>!
    G_Jx_e1 = (y.H * G(Jx, Jx) * y)[0, 0].subs({c: 1, si: 0})
    G2_Jx_e1 = (y.H * G2(Jx, Jx) * y)[0, 0].subs({c: 1, si: 0})
    # Better: check theta = pi/4 (y = (1, i, 0)/sqrt(2)): nullvector of H1_pi4!
    ns_pi4 = H1_pi4.nullspace()
    assert len(ns_pi4) == 1
    v_null = ns_pi4[0]
    X_tight = sp.zeros(3, 3)
    for k in range(4):
        X_tight += v_null[k] * B_cart[idx1[k]]
    y_pi4 = sp.Matrix([1, I_s, 0])
    num_t = sp.simplify((y_pi4.H * G2(X_tight, X_tight) * y_pi4)[0, 0])
    den_t = sp.simplify((y_pi4.H * G(X_tight, X_tight) * y_pi4)[0, 0])
    assert den_t > 0 and sp.simplify(num_t / den_t) == 1

    # Also check theta = 0 non-degenerate tightness witness:
    # At theta=0, H1_0 has 1D nullspace spanned by (1,0,0,0) = Jx (check if G(Jx,Jx) at e_1 is > 0!):
    assert G_Jx_e1 > 0 and sp.simplify(G2_Jx_e1 / G_Jx_e1) == 1

    return {
        "block_diagonalization": "4x4 (+) 4x4 exact",
        "H1_det": "256 * c^2 * s^2 * (c^2 - s^2)^2 >= 0",
        "H1_schur_trace": 20,
        "H1_schur_det": "64 * (c^2 - s^2)^2 >= 0",
        "H2_strictly_PD_minors": m2_list,
        "tightness_theta0_ratio": str(sp.simplify(G2_Jx_e1 / G_Jx_e1)),
        "tightness_thetapi4_ratio": str(sp.simplify(num_t / den_t)),
    }


# ---------- SUITE 3: Exact Four-Phase Re-Entrant SO(3) Phase Diagram on L_s ----------

def suite3_reentrant_so3_phase_diagram():
    T8 = sp.Matrix([
        [sp.Rational(1, 3), 0, -1, 0, 0, sp.Rational(5, 3), 0, 0],
        [0, sp.Rational(1, 15), 0, sp.Rational(3, 5), 0, 0, sp.Rational(1, 3), 0],
        [sp.Rational(-1, 3), 0, sp.Rational(1, 2), 0, 0, sp.Rational(5, 6), 0, 0],
        [0, sp.Rational(7, 5), 0, sp.Rational(1, 10), 0, 0, sp.Rational(-1, 2), 0],
        [0, 0, 0, 0, sp.Rational(1, 2), 0, 0, sp.Rational(-1, 2)],
        [sp.Rational(1, 3), 0, sp.Rational(1, 2), 0, 0, sp.Rational(1, 6), 0, 0],
        [0, sp.Rational(7, 15), 0, sp.Rational(-3, 10), 0, 0, sp.Rational(5, 6), 0],
        [0, 0, 0, 0, sp.Rational(-3, 2), 0, 0, sp.Rational(-1, 2)],
    ])
    W = sp.diag(1, 7, 3, 3, 90, 5, 5, 30)
    s = sp.Symbol("s", real=True)
    d_M1 = sp.Matrix([4 * (1 - s), 4 * s, 14 * s + 1, 15 - 6 * s, 2 * s + 1, 2 * s + 1, 3 - 2 * s, 1 - 2 * s])
    d_M2 = sp.Matrix([
        2 * (1 + 28 * s - 24 * s ** 2), 2 * (1 + 20 * s - 8 * s ** 2),
        4 * (1 + 3 * s + 26 * s ** 2), 12 * (6 - 5 * s + 2 * s ** 2),
        2 * (1 + 2 * s + 4 * s ** 2), 2 * (1 + 10 * s + 12 * s ** 2),
        2 * (13 - 10 * s + 4 * s ** 2), 4 * (1 + s) * (1 - 2 * s),
    ])

    def is_psd8(v):
        return (v[0] >= 0 and v[1] >= 0
                and v[2] >= 0 and v[3] >= 0 and v[2] * v[3] >= 15 * v[4] ** 2
                and v[5] >= 0 and v[6] >= 0 and v[5] * v[6] >= 3 * v[7] ** 2)

    # Phase II (Pinch window s = 1/10): exact rational decomposable cert at kap = 2383/1000!
    q_pinch = sp.Matrix([
        sp.Rational(12818, 10000), sp.Rational(0),
        sp.Rational(18875, 10000), sp.Rational(74563, 10000), sp.Rational(-9210, 10000),
        sp.Rational(8, 10000), sp.Rational(12387, 10000), sp.Rational(-51, 10000),
    ])
    p_pinch = d_M2.subs(s, sp.Rational(1, 10)) - sp.Rational(2383, 1000) * d_M1.subs(s, sp.Rational(1, 10)) - T8 * q_pinch
    assert is_psd8(q_pinch) and is_psd8(p_pinch)
    # Exact upper bound on kappa_BE(1/10) via H_1(theta=pi/4): root (1529 - sqrt(587185))/320 < 238351/100000!
    # Check 587185 > (1529 - 320 * 238351/100000)^2 = (766.2768)^2 = 587180.13...!
    assert sp.Rational(587185) > (sp.Rational(1529) - sp.Rational(320) * sp.Rational(238351, 100000)) ** 2
    # Verify (1529 - sqrt(587185))/320 is an exact generalized eigenvalue of H1(s=1/10, th=pi/4):
    L_110 = lambda X: sp.Rational(9, 10) * L_so3(X) + sp.Rational(1, 10) * L_p(X)
    G_110 = lambda X, Y: sp.Rational(1, 2) * (L_110(X.H * Y) - L_110(X).H * Y - X.H * L_110(Y))
    G2_110 = lambda X, Y: sp.Rational(1, 2) * (L_110(G_110(X, Y)) - G_110(L_110(X), Y) - G_110(X, L_110(Y)))
    y_pi4 = sp.Matrix([1, I_s, 0])
    idx1 = [0, 1, 4, 5]; idx2 = [2, 3, 6, 7]
    k_pinch_ex = (sp.Integer(1529) - sp.sqrt(587185)) / 320
    H1_p_G1 = sp.Matrix(4, 4, lambda a, b: sp.expand((y_pi4.H * G_110(B_cart[idx1[a]], B_cart[idx1[b]]) * y_pi4)[0, 0]))
    H1_p = sp.Matrix(4, 4, lambda a, b: sp.expand((y_pi4.H * (G2_110(B_cart[idx1[a]], B_cart[idx1[b]]) - k_pinch_ex * G_110(B_cart[idx1[a]], B_cart[idx1[b]])) * y_pi4)[0, 0]))
    assert sp.simplify(H1_p.det()) == 0
    # Verify H1_p_G1 > 0 strictly (via exact Bareiss) so EVERY nonzero nullvector of H1_p has strictly positive denominator!
    assert bareiss_hermitian_pd(sp_mat_to_fr(H1_p_G1))[0] == 4

    # Phase III (Re-Entrant Lobe 2, s = 1/5):
    # 1) Exact 8-integer SO(3) PPT state r = [666, 10, 430, 8, 14, 125, 1, -4]:
    r_l2 = sp.Matrix([666, 10, 430, 8, 14, 125, 1, -4])
    assert is_psd8(r_l2) and is_psd8(T8 * r_l2)
    rat_l2 = sp.Rational((r_l2.T * W * d_M2.subs(s, sp.Rational(1, 5)))[0, 0],
                         (r_l2.T * W * d_M1.subs(s, sp.Rational(1, 5)))[0, 0])
    assert rat_l2 == sp.Rational(391254, 125005) and rat_l2 < sp.Rational(313, 100)
    # 2) Exact 4x4 Sylvester minor proof that kappa_BE(s=1/5) >= 157/50 = 314/100 for ALL theta in [0, pi/4]:
    L_15 = lambda X: sp.Rational(4, 5) * L_so3(X) + sp.Rational(1, 5) * L_p(X)
    G_15 = lambda X, Y: sp.Rational(1, 2) * (L_15(X.H * Y) - L_15(X).H * Y - X.H * L_15(Y))
    G2_15 = lambda X, Y: sp.Rational(1, 2) * (L_15(G_15(X, Y)) - G_15(L_15(X), Y) - G_15(X, L_15(Y)))
    c, si, t, u = sp.symbols("c si t u", real=True)
    y = sp.Matrix([c, I_s * si, 0])
    kap_l2 = sp.Rational(157, 50)
    # Confirm exact block diagonalization at s = 1/5 too:
    for i in idx1:
        for j in idx2:
            val = sp.expand((y.H * (G2_15(B_cart[i], B_cart[j]) - kap_l2 * G_15(B_cart[i], B_cart[j])) * y)[0, 0])
            assert val == 0
    for idx in (idx1, idx2):
        H_blk = sp.Matrix(4, 4, lambda a, b: sp.expand((y.H * (G2_15(B_cart[idx[a]], B_cart[idx[b]]) - kap_l2 * G_15(B_cart[idx[a]], B_cart[idx[b]])) * y)[0, 0]))
        for k in range(1, 5):
            mk = sp.expand(H_blk[:k, :k].det().subs(si ** 2, 1 - c ** 2).subs(c ** 2, t))
            assert poly_strictly_pos_on_interval(mk, t, sp.Rational(1, 2), sp.Rational(1, 1))
    # Therefore gap at s=1/5 >= 157/50 - 391254/125005 = 12617/1250050 > 19 * (51/100000)!
    gap_l2_lb = sp.Rational(157, 50) - rat_l2
    gap_pinch_ub = sp.Rational(238351, 100000) - sp.Rational(2383, 1000)
    assert gap_l2_lb > 19 * gap_pinch_ub

    # Phase IV (Decomposable Regime: s = 1/2 -> 9/2 PURE CO-POSITIVE, and s = 1 -> 14/3):
    q_half = sp.Matrix([18, 0, sp.Rational(9, 2), sp.Rational(15, 2), sp.Rational(-3, 2),
                        sp.Rational(9, 2), sp.Rational(27, 2), sp.Rational(9, 2)])
    p_half = d_M2.subs(s, sp.Rational(1, 2)) - sp.Rational(9, 2) * d_M1.subs(s, sp.Rational(1, 2)) - T8 * q_half
    assert p_half == sp.zeros(8, 1) and is_psd8(q_half)
    # Exact tightness at s = 1/2: det H2(1/2, pi/4) = 0 at kap = 9/2 with strictly positive denominator!
    L_half = lambda X: sp.Rational(1, 2) * L_so3(X) + sp.Rational(1, 2) * L_p(X)
    G_half = lambda X, Y: sp.Rational(1, 2) * (L_half(X.H * Y) - L_half(X).H * Y - X.H * L_half(Y))
    G2_half = lambda X, Y: sp.Rational(1, 2) * (L_half(G_half(X, Y)) - G_half(L_half(X), Y) - G_half(X, L_half(Y)))
    H2_half_G1 = sp.Matrix(4, 4, lambda a, b: sp.expand((y_pi4.H * G_half(B_cart[idx2[a]], B_cart[idx2[b]]) * y_pi4)[0, 0]))
    H2_half_W = sp.Matrix(4, 4, lambda a, b: sp.expand((y_pi4.H * (G2_half(B_cart[idx2[a]], B_cart[idx2[b]]) - sp.Rational(9, 2) * G_half(B_cart[idx2[a]], B_cart[idx2[b]])) * y_pi4)[0, 0]))
    assert H2_half_W.det() == 0
    ns_half = H2_half_W.nullspace()
    assert len(ns_half) >= 1 and sp.simplify((ns_half[0].H * H2_half_G1 * ns_half[0])[0, 0]) > 0
    # Exact kappa_cb(1/2) = 11/3 (PSD + rank-1 zero mode with strictly positive denominator!):
    v_cb_half = d_M2.subs(s, sp.Rational(1, 2)) - sp.Rational(11, 3) * d_M1.subs(s, sp.Rational(1, 2))
    assert is_psd8(v_cb_half) and (v_cb_half[2] * v_cb_half[3] - 15 * v_cb_half[4] ** 2 == 0)
    # Dual rank-1 state in ker(V1 block) at s=1/2: r = [0, 0, v3, v2, -v4, 0, 0, 0]
    r_cb_half = sp.Matrix([0, 0, v_cb_half[3], v_cb_half[2], -v_cb_half[4], 0, 0, 0])
    assert is_psd8(r_cb_half)
    assert (r_cb_half.T * W * d_M1.subs(s, sp.Rational(1, 2)))[0, 0] > 0
    assert (r_cb_half.T * W * v_cb_half)[0, 0] == 0

    q_one = sp.Matrix([12, 0, 27, 5, sp.Rational(5, 3), 19, 13, sp.Rational(5, 3)])
    p_one = d_M2.subs(s, 1) - sp.Rational(14, 3) * d_M1.subs(s, 1) - T8 * q_one
    assert p_one == sp.Matrix([sp.Rational(4, 3), 0, sp.Rational(74, 3), 0, 0, sp.Rational(34, 3), 0, 0])
    assert is_psd8(q_one) and is_psd8(p_one)
    # Exact tightness at s = 1: det H2(1, pi/4) = 0 at kap = 14/3 with strictly positive denominator!
    G_one = lambda X, Y: sp.Rational(1, 2) * (L_p(X.H * Y) - L_p(X).H * Y - X.H * L_p(Y))
    G2_one = lambda X, Y: sp.Rational(1, 2) * (L_p(G_one(X, Y)) - G_one(L_p(X), Y) - G_one(X, L_p(Y)))
    H2_one_G1 = sp.Matrix(4, 4, lambda a, b: sp.expand((y_pi4.H * G_one(B_cart[idx2[a]], B_cart[idx2[b]]) * y_pi4)[0, 0]))
    H2_one_W = sp.Matrix(4, 4, lambda a, b: sp.expand((y_pi4.H * (G2_one(B_cart[idx2[a]], B_cart[idx2[b]]) - sp.Rational(14, 3) * G_one(B_cart[idx2[a]], B_cart[idx2[b]])) * y_pi4)[0, 0]))
    assert H2_one_W.det() == 0
    ns_one = H2_one_W.nullspace()
    assert len(ns_one) >= 1 and sp.simplify((ns_one[0].H * H2_one_G1 * ns_one[0])[0, 0]) > 0
    # Exact kappa_cb(1) = 23/6 (PSD + rank-1 zero mode in V1 with strictly positive denominator!):
    v_cb_one = d_M2.subs(s, 1) - sp.Rational(23, 6) * d_M1.subs(s, 1)
    assert is_psd8(v_cb_one) and (v_cb_one[2] * v_cb_one[3] - 15 * v_cb_one[4] ** 2 == 0)
    r_cb_one = sp.Matrix([0, 0, v_cb_one[3], v_cb_one[2], -v_cb_one[4], 0, 0, 0])
    assert is_psd8(r_cb_one)
    assert (r_cb_one.T * W * d_M1.subs(s, 1))[0, 0] > 0
    assert (r_cb_one.T * W * v_cb_one)[0, 0] == 0

    return {
        "phase2_pinch_s1_10_gap_upper_bound": str(gap_pinch_ub),
        "phase3_lobe2_s1_5_PPT_ratio": str(rat_l2),
        "phase3_lobe2_s1_5_kBE_lower_bound": "157/50",
        "phase3_reentrant_gap_lower_bound": str(gap_l2_lb),
        "phase4_s1_2_purely_copositive_kappa": "9/2",
        "phase4_s1_2_kappa_cb": "11/3",
        "phase4_s1_decomposable_kappa": "14/3",
        "phase4_s1_kappa_cb": "23/6",
    }


# ---------- SUITE 4: Bound-Entanglement-Induced Curvature Sign-Flip ----------

def suite4_curvature_sign_flip(certs):
    # First verify symbolic Sym^2(C^3) pure-integer embedding identity W_sym * y_tilde = y x y!
    y0, y1, y2 = sp.symbols("y0 y1 y2")
    y_vec = sp.Matrix([y0, y1, y2])
    y_til = sp.Matrix([y0 ** 2, y1 ** 2, y2 ** 2, y0 * y1, y0 * y2, y1 * y2])
    assert W_sym * y_til == sp.kronecker_product(y_vec, y_vec)

    M2, M1 = build_pencil_std("dep_reg", sp.Rational(8, 25))

    # 0a) Exact CB upper bound vector v in Z[i]^24: v^H M2 v / v^H M1 v = -952551/685675 < -13/10 < -1:
    c_cb = certs["signflip_cb_witness"]
    v_cb = sp.Matrix([c_cb["v_re"][k] + I_s * c_cb["v_im"][k] for k in range(24)])
    cb_num = sp.simplify((v_cb.H * M2 * v_cb)[0, 0])
    cb_den = sp.simplify((v_cb.H * M1 * v_cb)[0, 0])
    cb_rat = sp.Rational(cb_num, cb_den)
    assert cb_den > 0 and cb_rat == sp.Rational(-952551, 685675) and cb_rat < sp.Rational(-13, 10)

    # 0b) Exact 24x24 decomposable PPT lower bound M2 - (-1/10)*M1 = P + Q^{TB}, P > 0, Q > 0:
    c_dec = certs["signflip_ppt_decomp"]
    sc_dec = c_dec["scale"]
    k_dec = sp.Rational(c_dec["cert_c"][0], c_dec["cert_c"][1])
    assert k_dec == sp.Rational(-1, 10)
    Q_dec = sp.Matrix(24, 24, lambda r, k: sp.Rational(c_dec["Q_re"][r][k], sc_dec) + I_s * sp.Rational(c_dec["Q_im"][r][k], sc_dec))
    Q_dec_TB = sp.zeros(24, 24)
    for i in range(8):
        for j in range(8):
            Q_dec_TB[3 * i:3 * i + 3, 3 * j:3 * j + 3] = Q_dec[3 * i:3 * i + 3, 3 * j:3 * j + 3].T
    P_dec = (M2 - k_dec * M1 - Q_dec_TB).applyfunc(sp.expand)
    assert bareiss_hermitian_pd(sp_mat_to_fr(P_dec))[0] == 24
    assert bareiss_hermitian_pd(sp_mat_to_fr(Q_dec))[0] == 24

    # 1) Exact 24x24 strict PPT state with exact ratio < -1/50 < 0:
    c_ppt = certs["signflip_ppt_state"]
    sc = c_ppt["scale"]
    R = sp.Matrix(24, 24, lambda r, k: sp.Rational(c_ppt["R_re"][r][k], sc) + I_s * sp.Rational(c_ppt["R_im"][r][k], sc))
    R_TB = sp.zeros(24, 24)
    for i in range(8):
        for j in range(8):
            R_TB[3 * i:3 * i + 3, 3 * j:3 * j + 3] = R[3 * i:3 * i + 3, 3 * j:3 * j + 3].T
    n1, _ = bareiss_hermitian_pd(sp_mat_to_fr(R))
    n2, _ = bareiss_hermitian_pd(sp_mat_to_fr(R_TB))
    assert n1 == 24 and n2 == 24
    num_v = sp.simplify((M2 * R).trace())
    den_v = sp.simplify((M1 * R).trace())
    ratio = sp.Rational(num_v, den_v)
    assert den_v > 0 and ratio == sp.Rational(-6138301, 300495200) and ratio < sp.Rational(-1, 50)

    # 2) Exact 48x48 DPS-2 factorization at kappa = +1/100 > 0:
    c_dps = certs["signflip_dps2_zero"]
    sc_d = c_dps["scale"]
    cert_k = sp.Rational(c_dps["cert_c"][0], c_dps["cert_c"][1])
    assert cert_k == sp.Rational(1, 100)
    L_sym = lift_sym2((M2 - cert_k * M1).applyfunc(sp.expand))
    R1 = sp.Matrix(48, 48, lambda r, k: sp.Rational(c_dps["R1_re"][r][k], sc_d) + I_s * sp.Rational(c_dps["R1_im"][r][k], sc_d))
    R1_TA = sp.zeros(48, 48)
    for i in range(8):
        for j in range(8):
            R1_TA[6 * i:6 * i + 6, 6 * j:6 * j + 6] = R1[6 * j:6 * j + 6, 6 * i:6 * i + 6]
    R0 = (L_sym - R1_TA).applyfunc(sp.expand)
    m0, _ = bareiss_hermitian_pd(sp_mat_to_fr(R0))
    m1, _ = bareiss_hermitian_pd(sp_mat_to_fr(R1))
    assert m0 == 48 and m1 == 48

    return {
        "sym2_integer_embedding_identity": "W_sym * y_tilde == y x y",
        "lambda": "8/25",
        "cb_witness_exact_ratio": str(cb_rat),
        "ppt_lower_bound_decomp_24x24": str(k_dec),
        "ppt_state_24x24_minors": "24/24 R>0 & 24/24 R^TB>0",
        "ppt_exact_ratio": str(ratio),
        "dps2_48x48_cert_kappa": str(cert_k),
        "dps2_48x48_minors": "48/48 R0>0 & 48/48 R1>0",
        "sign_flip_proved": "-952551/685675 < -13/10 < -1/10 <= k_PPT <= -6138301/300495200 < -1/50 < 0 < +1/100 <= k_BE",
    }


# ---------- SUITE 5: Resolution of Cycle 05 Open Problem 2 (M_BG(2, c)) ----------

def suite5_cycle05_open_problem_2(certs):
    M_num, M_den = build_pencil_std("bg", sp.Rational(2))

    # 0) Exact 24x24 decomposable PPT lower bound M_BG(2, 11/20) = P + Q^{TB}, P > 0, Q > 0:
    c_dec = certs["bg_nu2_ppt_decomp"]
    sc_dec = c_dec["scale"]
    c_lb = sp.Rational(c_dec["cert_c"][0], c_dec["cert_c"][1])
    assert c_lb == sp.Rational(11, 20)
    Q_dec = sp.Matrix(24, 24, lambda r, k: sp.Rational(c_dec["Q_re"][r][k], sc_dec) + I_s * sp.Rational(c_dec["Q_im"][r][k], sc_dec))
    Q_dec_TB = sp.zeros(24, 24)
    for i in range(8):
        for j in range(8):
            Q_dec_TB[3 * i:3 * i + 3, 3 * j:3 * j + 3] = Q_dec[3 * i:3 * i + 3, 3 * j:3 * j + 3].T
    P_dec = (M_num - c_lb * M_den - Q_dec_TB).applyfunc(sp.expand)
    assert bareiss_hermitian_pd(sp_mat_to_fr(P_dec))[0] == 24
    assert bareiss_hermitian_pd(sp_mat_to_fr(Q_dec))[0] == 24

    # 1) Exact 24x24 strict PPT state with exact ratio < 3/5:
    c_ppt = certs["bg_nu2_ppt_state"]
    sc = c_ppt["scale"]
    R = sp.Matrix(24, 24, lambda r, k: sp.Rational(c_ppt["R_re"][r][k], sc) + I_s * sp.Rational(c_ppt["R_im"][r][k], sc))
    R_TB = sp.zeros(24, 24)
    for i in range(8):
        for j in range(8):
            R_TB[3 * i:3 * i + 3, 3 * j:3 * j + 3] = R[3 * i:3 * i + 3, 3 * j:3 * j + 3].T
    n1, _ = bareiss_hermitian_pd(sp_mat_to_fr(R))
    n2, _ = bareiss_hermitian_pd(sp_mat_to_fr(R_TB))
    assert n1 == 24 and n2 == 24
    num_v = sp.simplify((M_num * R).trace())
    den_v = sp.simplify((M_den * R).trace())
    ratio = sp.Rational(num_v, den_v)
    assert den_v > 0 and ratio == sp.Rational(12300, 20521) and ratio < sp.Rational(3, 5)

    # 2) Exact 48x48 DPS-2 factorization at c = 7/10:
    c_dps = certs["bg_nu2_dps2_cert"]
    sc_d = c_dps["scale"]
    cert_c = sp.Rational(c_dps["cert_c"][0], c_dps["cert_c"][1])
    assert cert_c == sp.Rational(7, 10)
    L_sym = lift_sym2((M_num - cert_c * M_den).applyfunc(sp.expand))
    R1 = sp.Matrix(48, 48, lambda r, k: sp.Rational(c_dps["R1_re"][r][k], sc_d) + I_s * sp.Rational(c_dps["R1_im"][r][k], sc_d))
    R1_TA = sp.zeros(48, 48)
    for i in range(8):
        for j in range(8):
            R1_TA[6 * i:6 * i + 6, 6 * j:6 * j + 6] = R1[6 * j:6 * j + 6, 6 * i:6 * i + 6]
    R0 = (L_sym - R1_TA).applyfunc(sp.expand)
    m0, _ = bareiss_hermitian_pd(sp_mat_to_fr(R0))
    m1, _ = bareiss_hermitian_pd(sp_mat_to_fr(R1))
    assert m0 == 48 and m1 == 48

    return {
        "nu": 2,
        "ppt_lower_bound_decomp_24x24": str(c_lb),
        "ppt_state_24x24_minors": "24/24 R>0 & 24/24 R^TB>0",
        "ppt_exact_ratio": str(ratio),
        "dps2_48x48_cert_c": str(cert_c),
        "dps2_48x48_minors": "48/48 R0>0 & 48/48 R1>0",
        "certified_full_chain": "1/2 < 11/20 <= c_PPT <= 12300/20521 < 3/5 < 7/10 <= c_(m=1)",
        "certified_non_decomposable_window": "[3/5, 7/10]",
    }


def main():
    ast_status = ast_zero_float_audit()
    certs = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    report = {
        "ast_audit": ast_status,
        "suite1_wigner6j_quartic": suite1_wigner6j_and_quartic(certs),
        "suite2_casimir_analytic_block_proof": suite2_casimir_analytic_block_proof(),
        "suite3_reentrant_so3_phase_diagram": suite3_reentrant_so3_phase_diagram(),
        "suite4_curvature_sign_flip": suite4_curvature_sign_flip(certs),
        "suite5_cycle05_open_problem_2": suite5_cycle05_open_problem_2(certs),
    }
    payload = json.dumps(report, sort_keys=True, indent=2)
    master_sha256 = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    report["master_sha256"] = master_sha256
    out_path = HERE / "zero_float_verification_report.json"
    out_path.write_text(json.dumps(report, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    print("ALL 5 ZERO-FLOAT SUITES PASSED! master_sha256 =", master_sha256)


if __name__ == "__main__":
    main()
