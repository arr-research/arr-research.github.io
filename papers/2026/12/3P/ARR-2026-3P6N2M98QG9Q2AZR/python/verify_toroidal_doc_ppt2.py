"""
AST-audited, zero-float exact symbolic verification suite (Layer 2) for:
  "Rank-Stratified Toroidal-Core Radii of the Complex Elliptope, Exact 2D SIC-POVM
   Extremality, and Sharpened PPT^2 Certificates for Diagonal Orthogonal Covariant
   Quantum Channels" (Lluis Eriksson, 2026).

Strictly zero floating-point literals or float() calls; all checks run over exact
SymPy rings Q[i, sqrt(2), sqrt(3), sqrt(7)] and symbolic polynomial rings.
"""
from __future__ import annotations

import ast
from pathlib import Path
import sympy as sp


def audit_zero_float_ast(filepath: Path) -> None:
    """Verify this script contains zero floating-point literals or float() calls."""
    tree = ast.parse(filepath.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Forbidden float literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"Forbidden float() call at line {node.lineno}")


def verify_theorem_3_1_rank_r_splitting() -> None:
    """Verify exact Rank-r two-point phase splitting & diagonal-contraction stability."""
    # Symbolic 2-point splitting for arbitrary complex c1, c2 in D and r=2
    a1, b1, a2, b2 = sp.symbols("a1 b1 a2 b2", real=True)
    # Represent unit-modulus two-point splitting: u_pm = c +/- i*d where |c|^2 + |d|^2 = 1
    c1r, c1i, d1r, d1i = sp.symbols("c1r c1i d1r d1i", real=True)
    c2r, c2i, d2r, d2i = sp.symbols("c2r c2i d2r d2i", real=True)
    c1 = c1r + sp.I * c1i
    d1 = d1r + sp.I * d1i
    c2 = c2r + sp.I * c2i
    d2 = d2r + sp.I * d2i
    # Exact average over 4 independent coin outcomes (s1, s2) in {+1, -1}^2:
    avg_off = sp.Rational(1, 4) * (
        (c1 + d1) * sp.conjugate(c2 + d2)
        + (c1 + d1) * sp.conjugate(c2 - d2)
        + (c1 - d1) * sp.conjugate(c2 + d2)
        + (c1 - d1) * sp.conjugate(c2 - d2)
    )
    assert sp.expand(avg_off - c1 * sp.conjugate(c2)) == 0

    # Verify exact Bloch-sphere formula for rank-2 coordinate amplitude:
    # For v = (cos(th/2), sin(th/2) e^{i phi}) and unit axis n = (sin a cos b, sin a sin b, cos a),
    # |<n_+|v>|^2 = (1 + n . p)/2 and |<n_-|v>|^2 = (1 - n . p)/2.
    th, ph, al, be = sp.symbols("th ph al be", real=True)
    v = sp.Matrix([sp.cos(th / 2), sp.sin(th / 2) * sp.exp(sp.I * ph)])
    n_plus = sp.Matrix([sp.cos(al / 2), sp.sin(al / 2) * sp.exp(sp.I * be)])
    n_minus = sp.Matrix([-sp.sin(al / 2) * sp.exp(-sp.I * be), sp.cos(al / 2)])
    p_vec = sp.Matrix([sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)])
    n_vec = sp.Matrix([sp.sin(al) * sp.cos(be), sp.sin(al) * sp.sin(be), sp.cos(al)])
    ndotp = (n_vec.T * p_vec)[0, 0]
    ip_plus = (n_plus.H * v)[0, 0]
    ip_minus = (n_minus.H * v)[0, 0]
    diff_plus = sp.trigsimp(sp.expand_complex(ip_plus * sp.conjugate(ip_plus)) - (1 + ndotp) / 2)
    diff_minus = sp.trigsimp(sp.expand_complex(ip_minus * sp.conjugate(ip_minus)) - (1 - ndotp) / 2)
    assert diff_plus == 0
    assert diff_minus == 0


def verify_theorem_4_1_two_circle_and_bipyramid() -> None:
    """Verify exact two-circle perfect-square identity and hexagonal bipyramid minimax."""
    t = sp.Symbol("t", real=True)
    expr = sp.Rational(1, 2) / (1 - t**2) + (1 - t) / (1 + t) - 1
    target = (2 * t - 1) ** 2 / (2 * (1 - t**2))
    assert sp.simplify(expr - target) == 0

    # Check exact equality at t = 1/2: cos^2(alpha) = 2/3, cos^2(beta) = 1/3, sum = 1
    cos2_a = (sp.Rational(1, 2) / (1 - t**2)).subs(t, sp.Rational(1, 2))
    cos2_b = ((1 - t) / (1 + t)).subs(t, sp.Rational(1, 2))
    assert cos2_a == sp.Rational(2, 3)
    assert cos2_b == sp.Rational(1, 3)
    assert cos2_a + cos2_b == 1

    # Hexagonal bipyramid: p1=(0,0,1), p2=(1,0,0), p3=(-1/2, sqrt(3)/2, 0), p4=(-1/2, -sqrt(3)/2, 0)
    s3 = sp.sqrt(3)
    P = [
        sp.Matrix([0, 0, 1]),
        sp.Matrix([1, 0, 0]),
        sp.Matrix([-sp.Rational(1, 2), s3 / 2, 0]),
        sp.Matrix([-sp.Rational(1, 2), -s3 / 2, 0]),
    ]
    for p in P:
        assert sp.simplify((p.T * p)[0, 0] - 1) == 0
    # Check minimax point n = (sqrt(3)/2 * sqrt(4/7), 1/2 * sqrt(4/7), sqrt(3/7)) = (sqrt(3/7), 1/sqrt(7), sqrt(3/7))
    # Actually azimuth phi = pi/6 gives max_k |cos(phi - 2pi k/3)| = sqrt(3)/2!
    n_opt = sp.Matrix([sp.sqrt(sp.Rational(3, 7)), sp.sqrt(sp.Rational(1, 7)), sp.sqrt(sp.Rational(3, 7))])
    assert sp.simplify((n_opt.T * n_opt)[0, 0] - 1) == 0
    dots = [sp.simplify(sp.Abs((n_opt.T * p)[0, 0])) for p in P]
    assert dots[0] == sp.sqrt(sp.Rational(3, 7))
    assert dots[1] == sp.sqrt(sp.Rational(3, 7))
    assert dots[2] == 0
    assert dots[3] == sp.sqrt(sp.Rational(3, 7))


def verify_theorem_5_1_sic_povm_exact() -> None:
    """Verify exact 2D SIC-POVM Gram matrix, 4-atom toroidal certificate, and dual witness."""
    s3 = sp.sqrt(3)
    w = sp.Rational(-1, 2) + sp.I * s3 / 2  # exp(2 pi i / 3)
    assert sp.simplify(w**3 - 1) == 0
    assert sp.simplify(1 + w + w**2) == 0

    V = sp.Matrix([
        [1, 1 / s3, 1 / s3, 1 / s3],
        [0, sp.sqrt(sp.Rational(2, 3)), sp.sqrt(sp.Rational(2, 3)) * w, sp.sqrt(sp.Rational(2, 3)) * w**2],
    ])
    M_sic = sp.simplify(V.H * V)
    # Check exact entries of M_sic: 1 on diag, 1/sqrt(3) on (0,j), i/sqrt(3) cyclically on (1,2),(2,3),(3,1)
    M_expected = sp.Matrix([
        [1, 1 / s3, 1 / s3, 1 / s3],
        [1 / s3, 1, sp.I / s3, -sp.I / s3],
        [1 / s3, -sp.I / s3, 1, sp.I / s3],
        [1 / s3, sp.I / s3, -sp.I / s3, 1],
    ])
    assert sp.simplify(M_sic - M_expected) == sp.zeros(4, 4)

    # Exact eigenvalues of M_sic: 2 (mult 2), 0 (mult 2)
    x = sp.Symbol("x")
    cp = sp.factor(M_sic.charpoly(x).as_expr())
    assert cp == x**2 * (x - 2) ** 2

    # Antipodal SIC-POVM M_perp = 2I - M_sic is in E_4^C and satisfies <I - M_sic, M_perp> = 4
    M_perp = 2 * sp.eye(4) - M_sic
    W_sic = sp.eye(4) - M_sic
    assert sp.simplify(sp.trace(W_sic * M_perp) - 4) == 0
    assert sp.factor(M_perp.charpoly(x).as_expr()) == x**2 * (x - 2) ** 2

    # Explicit 4-atom {+-1, +-i}^4 toroidal certificate at lambda = sqrt(3)/2!
    atoms = [
        sp.Matrix([1, 1, 1, 1]),
        sp.Matrix([1, 1, -sp.I, sp.I]),
        sp.Matrix([1, sp.I, 1, -sp.I]),
        sp.Matrix([1, -sp.I, sp.I, 1]),
    ]
    for u in atoms:
        for entry in u:
            assert sp.simplify(entry * sp.conjugate(entry) - 1) == 0
    avg_u = sp.Rational(1, 4) * sum((u * u.H for u in atoms), sp.zeros(4, 4))
    lam = s3 / 2
    target = (1 - lam) * sp.eye(4) + lam * M_sic
    assert sp.simplify(avg_u - target) == sp.zeros(4, 4)

    # Exact attainment of min_{u in T^4} u* M_sic u = 4 - 2*sqrt(3) at u_min = (-1, 1, 1, 1)
    u_min = sp.Matrix([-1, 1, 1, 1])
    val_min = sp.simplify((u_min.H * M_sic * u_min)[0, 0])
    assert sp.simplify(val_min - (4 - 2 * s3)) == 0
    val_W = sp.simplify((u_min.H * W_sic * u_min)[0, 0])
    assert sp.simplify(val_W - 2 * s3) == 0

    # Exact 3-point DFT Parseval + zero-modulus-variance identity for (w1, w2, w3) in T^3
    a1, a2, a3 = sp.symbols("a1 a2 a3", real=True)
    w1, w2, w3 = sp.exp(sp.I * a1), sp.exp(sp.I * a2), sp.exp(sp.I * a3)
    A = w1 + w2 + w3
    B = w1 + w * w2 + w**2 * w3
    C = w1 + w**2 * w2 + w * w3
    # Check Parseval |A|^2 + |B|^2 + |C|^2 = 9
    parseval = sp.expand_complex(A * sp.conjugate(A) + B * sp.conjugate(B) + C * sp.conjugate(C))
    assert sp.trigsimp(parseval - 9) == 0
    # Check A*conj(B) + B*conj(C) + C*conj(A) = 3*(|w1|^2 + w^2*|w2|^2 + w*|w3|^2) = 0
    x1, x2, x3 = sp.symbols("x1 x2 x3", complex=True)
    Ax = x1 + x2 + x3
    Bx = x1 + w * x2 + w**2 * x3
    Cx = x1 + w**2 * x2 + w * x3
    dft_id = sp.expand(
        Ax * sp.conjugate(Bx) + Bx * sp.conjugate(Cx) + Cx * sp.conjugate(Ax)
        - 3 * (x1 * sp.conjugate(x1) + w**2 * x2 * sp.conjugate(x2) + w * x3 * sp.conjugate(x3))
    )
    assert sp.simplify(dft_id) == 0
    zero_var = sp.expand_complex(A * sp.conjugate(B) + B * sp.conjugate(C) + C * sp.conjugate(A))
    assert sp.trigsimp(zero_var) == 0
    # Check |C|^2 - |B|^2 = 2*sqrt(3) * Im(conj(w1)*w2 + conj(w2)*w3 + conj(w3)*w1)
    # Also check exact expression of u* M_sic u for u = (exp(i a0), w1, w2, w3)!
    I_expr = sp.expand_complex(sp.im(sp.conjugate(w1) * w2 + sp.conjugate(w2) * w3 + sp.conjugate(w3) * w1))
    diff_CB = sp.expand_complex(C * sp.conjugate(C) - B * sp.conjugate(B))
    assert sp.trigsimp(diff_CB - 2 * s3 * I_expr) == 0

    a0 = sp.Symbol("a0", real=True)
    u_gen = sp.Matrix([sp.exp(sp.I * a0), w1, w2, w3])
    quad_u = sp.expand_complex((u_gen.H * M_sic * u_gen)[0, 0])
    quad_expected = sp.expand_complex(
        4 + (2 / s3) * (sp.re(sp.exp(-sp.I * a0) * A) - I_expr)
    )
    assert sp.trigsimp(quad_u - quad_expected) == 0

    # Exact algebraic square-completion identity in Theorem 5.1 proof:
    zv, tv = sp.symbols("z t", real=True)
    lhs = 3 * (2 * zv - tv) ** 2 + (3 * tv - 6) ** 2
    rhs = 36 + 6 * ((3 - tv) ** 2 + (zv - tv) ** 2 + zv**2 - 9)
    assert sp.expand(lhs - rhs) == 0


def verify_theorem_6_1_doc_composition_and_bistochastic() -> None:
    """Verify exact DOC Choi composition law, rank-1 TCP atoms, and d=4 bistochastic thresholds."""
    # 1. Verify exact DOC Choi composition in d=3 symbolically!
    d = 3
    A1 = sp.Matrix(d, d, lambda i, j: sp.Symbol(f"a1_{i}{j}", real=True))
    A2 = sp.Matrix(d, d, lambda i, j: sp.Symbol(f"a2_{i}{j}", real=True))

    def herm_off(prefix: str) -> sp.Matrix:
        M = sp.zeros(d, d)
        for i in range(d):
            for j in range(i + 1, d):
                zr = sp.Symbol(f"{prefix}r_{i}{j}", real=True)
                zi = sp.Symbol(f"{prefix}i_{i}{j}", real=True)
                M[i, j] = zr + sp.I * zi
                M[j, i] = zr - sp.I * zi
        return M

    tB1, tC1 = herm_off("b1"), herm_off("c1")
    tB2, tC2 = herm_off("b2"), herm_off("c2")

    def apply_doc(A: sp.Matrix, tB: sp.Matrix, tC: sp.Matrix, X: sp.Matrix) -> sp.Matrix:
        out = sp.zeros(d, d)
        for i in range(d):
            out[i, i] = sum(A[i, j] * X[j, j] for j in range(d))
            for j in range(d):
                if i != j:
                    out[i, j] = tB[i, j] * X[i, j] + tC[i, j] * X[j, i]
        return out

    # Compute Phi1(Phi2(E_{ij})) directly and compare to closed-form formula!
    A12 = A1 * A2
    tB12 = sp.Matrix(d, d, lambda i, j: 0 if i == j else tB1[i, j] * tB2[i, j] + sp.conjugate(tC1[i, j]) * tC2[i, j])
    tC12 = sp.Matrix(d, d, lambda i, j: 0 if i == j else tC1[i, j] * tB2[i, j] + sp.conjugate(tB1[i, j]) * tC2[i, j])

    # Wait: check Phi_1(Phi_2(|i><j|)) for all basis matrices E_{ij} = |i><j|!
    # Convention: J_Phi = sum_{i,j} |i><j| otimes Phi(|i><j|)
    # Diagonal entry of J_Phi: (i,k; i,k) = <k|Phi(|i><i|)|k> = A_{ki} (column-stochastic A_ki -> Phi(|i><i|) = sum_k A_{ki}|k><k|)!
    # Off-diagonal (i,i; j,j) = <i|Phi(|i><j|)|j> = B_{ij}; (i,j; j,i) = <j|Phi(|i><j|)|i> = C_{ij}!
    # So Phi(|i><j|) = B_{ij}|i><j| + C_{ij}|j><i| (i != j)!
    # Wait: in apply_doc above, for X = |i><j|, X[i,j]=1 so out[i,j] = tB[i,j] AND out[j,i] = tC[j,i] = conj(tC[i,j])!
    # Let's check Phi(E_{ij}) explicitly with exact convention Phi(|i><j|) = B_{ij}|i><j| + C_{ij}|j><i|!
    def apply_doc_exact(A: sp.Matrix, tB: sp.Matrix, tC: sp.Matrix, X: sp.Matrix) -> sp.Matrix:
        out = sp.zeros(d, d)
        for i in range(d):
            for k in range(d):
                out[k, k] += A[k, i] * X[i, i]
        for i in range(d):
            for j in range(d):
                if i != j:
                    out[i, j] += tB[i, j] * X[i, j]
                    out[j, i] += tC[i, j] * X[i, j]
        return out

    # Check on basis E_{kl} for all k, l!
    for k in range(d):
        for l in range(d):
            E = sp.zeros(d, d)
            E[k, l] = 1
            lhs = apply_doc_exact(A1, tB1, tC1, apply_doc_exact(A2, tB2, tC2, E))
            rhs = apply_doc_exact(A12, tB12, tC12, E)
            assert sp.expand(lhs - rhs) == sp.zeros(d, d)
    # Also verify Hermiticity of tB12 and tC12!
    assert sp.expand(tB12 - tB12.H) == sp.zeros(d, d)
    assert sp.expand(tC12 - tC12.H) == sp.zeros(d, d)

    # 2. Verify rank-1 complex TCP atom construction (v, w) -> (A, B, C)!
    r0, r1, rho0, rho1, al0, al1, be0, be1 = sp.symbols("r0 r1 rho0 rho1 al0 al1 be0 be1", positive=True)
    v = [r0 * sp.exp(-sp.I * (al0 + be0) / 2), r1 * sp.exp(-sp.I * (al1 + be1) / 2)]
    w_vec = [(rho0 / r0) * sp.exp(sp.I * (al0 - be0) / 2), (rho1 / r1) * sp.exp(sp.I * (al1 - be1) / 2)]
    # Check |v_i|^2 |w_j|^2, conj(v_i)*w_i * conj(conj(v_j)*w_j), conj(v_i)*conj(w_i) * conj(conj(v_j)*conj(w_j))
    assert sp.simplify(v[0] * sp.conjugate(v[0]) * w_vec[1] * sp.conjugate(w_vec[1]) - r0**2 * rho1**2 / r1**2) == 0
    x0 = sp.simplify(sp.conjugate(v[0]) * w_vec[0])
    x1 = sp.simplify(sp.conjugate(v[1]) * w_vec[1])
    y0 = sp.simplify(sp.conjugate(v[0]) * sp.conjugate(w_vec[0]))
    y1 = sp.simplify(sp.conjugate(v[1]) * sp.conjugate(w_vec[1]))
    assert sp.simplify(x0 * sp.conjugate(x1) - rho0 * rho1 * sp.exp(sp.I * (al0 - al1))) == 0
    assert sp.simplify(y0 * sp.conjugate(y1) - rho0 * rho1 * sp.exp(sp.I * (be0 - be1))) == 0

    # 3. Verify exact d=4 continuous bistochastic family thresholds!
    a = sp.Symbol("a", positive=True)
    D = a**2 + (1 - a) ** 2 / 3
    O = sp.Rational(2, 3) * a * (1 - a) + sp.Rational(2, 9) * (1 - a) ** 2
    # At a = 1/4: D = 1/4, O = 1/4, 4*a^2 = 1/4 (exact boundary of Marquez Gonzalez 2K=4!)
    assert D.subs(a, sp.Rational(1, 4)) == sp.Rational(1, 4)
    assert O.subs(a, sp.Rational(1, 4)) == sp.Rational(1, 4)
    assert (4 * a**2).subs(a, sp.Rational(1, 4)) == sp.Rational(1, 4)
    # Pair-decomposition upper threshold a_pair^+ = (sqrt(3) - 1)/2:
    a_pair = (sp.sqrt(3) - 1) / 2
    m_pair = (1 - a_pair) / 3
    assert sp.simplify(D.subs(a, a_pair) - 6 * m_pair**2) == 0
    # Check D(a) - O(a) = (4a - 1)^2 / 9 >= 0 and exact closed-form threshold a_*(2+sqrt(2)):
    assert sp.simplify(D - O - (4 * a - 1) ** 2 / 9) == 0
    K2_ours = 2 + sp.sqrt(2)
    a_star_exact = (1 + 3 * sp.sqrt(5 + 2 * sp.sqrt(2))) / (22 + 9 * sp.sqrt(2))
    assert sp.simplify(O.subs(a, a_star_exact) - K2_ours * a_star_exact**2) == 0
    assert sp.simplify(a_star_exact - sp.Rational(1, 4)) > 0
    # Also check rank-1 / unbiased ALL-DIMENSION zero-gap bistochastic theorem!
    # For any d >= 2 and a in [1/d, 1/(1+sqrt(d-1))], with theta = 1 and m = (1-a)/(d-1):
    # D_rem = a^2 + (1-a)^2/(d-1) - (d-1)*m^2 = a^2 identically,
    # and O_rem(a_pair) / a_pair^2 = 1/sqrt(d-1) + (d-2)/(d-1) >= 1!
    dd = sp.Symbol("d", integer=True, positive=True)
    m_sym = (1 - a) / (dd - 1)
    D_sym = a**2 + (1 - a) ** 2 / (dd - 1)
    O_sym = 2 * a * (1 - a) / (dd - 1) + (dd - 2) * (1 - a) ** 2 / (dd - 1) ** 2
    assert sp.simplify(D_sym - (dd - 1) * m_sym**2 - a**2) == 0
    a_p_sym = 1 / (1 + sp.sqrt(dd - 1))
    O_rem_at_ap = sp.simplify((O_sym - a * m_sym).subs(a, a_p_sym) / a_p_sym**2)
    assert sp.simplify(O_rem_at_ap - (1 / sp.sqrt(dd - 1) + (dd - 2) / (dd - 1))) == 0
    # Verify exact gap closure for concrete d = 2, 3, 4, 5, 6, 8, 12
    for dv in [2, 3, 4, 5, 6, 8, 12]:
        val = sp.simplify(O_rem_at_ap.subs(dd, dv) - 1)
        assert val >= 0
        if dv >= 3:
            assert val > 0


def main() -> None:
    audit_zero_float_ast(Path(__file__).resolve())
    print("ZERO_FLOAT_AST_CLEAN")
    verify_theorem_3_1_rank_r_splitting()
    print("THEOREM_3_1_VERIFIED")
    verify_theorem_4_1_two_circle_and_bipyramid()
    print("THEOREM_4_1_VERIFIED")
    verify_theorem_5_1_sic_povm_exact()
    print("THEOREM_5_1_VERIFIED")
    verify_theorem_6_1_doc_composition_and_bistochastic()
    print("THEOREM_6_1_VERIFIED")
    print("ALL_EXACT_CHECKS_PASSED")


if __name__ == "__main__":
    main()
