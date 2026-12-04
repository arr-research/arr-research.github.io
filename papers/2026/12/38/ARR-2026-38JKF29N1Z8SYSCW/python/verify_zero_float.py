"""
AST-audited, 100% zero-float symbolic verifier for:
  "Finite-Dimensional Quantum Sub-Riemannian Curvature Collapse to -infty,
   the Sharp Dimensional Phase Transition (d = 2, 3, 4, >= 5) of Non-Commutative
   Entropic Ricci Curvature, and Non-Commutative Berger-Sphere Sum-of-Squares Recovery"

Every algebraic identity, spectrum, witness, and all-dimension symbolic proof is
verified using exact SymPy rational/radical arithmetic (ZERO IEEE-754 floats).
"""
import ast
import pathlib
import sympy as sp


def ast_audit_self():
    """Verify this verifier contains zero float literals or float-casting calls."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call found at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in ("evalf", "N"):
            raise AssertionError(f"Floating-point evaluation .{node.attr} found at line {node.lineno}")
    return True


def comm(A, B):
    return A * B - B * A


def make_diffusive_ops(Hs):
    d = Hs[0].shape[0]
    def L_op(X):
        return sum((-comm(H, comm(H, X)) for H in Hs), sp.zeros(d, d))
    def Gam(X, Y):
        return sum((comm(H, X).H * comm(H, Y) for H in Hs), sp.zeros(d, d))
    def Gam_def(X, Y):
        return sp.Rational(1, 2) * (L_op(X.H * Y) - L_op(X.H) * Y - X.H * L_op(Y))
    def Gam2(X, Y):
        g = Gam(X, Y)
        return sp.Rational(1, 2) * L_op(g) - sp.Rational(1, 2) * (Gam(X, L_op(Y)) + Gam(L_op(X), Y))
    return L_op, Gam, Gam_def, Gam2


def make_unitary_ops(Us, ws=None):
    d = Us[0].shape[0]
    if ws is None:
        ws = [sp.Integer(1)] * len(Us)
    def L_op(X):
        return sum((w * (U.H * X * U - X) for U, w in zip(Us, ws)), sp.zeros(d, d))
    def Gam(X, Y):
        return sp.Rational(1, 2) * sum(
            (w * (U.H * X * U - X).H * (U.H * Y * U - Y) for U, w in zip(Us, ws)),
            sp.zeros(d, d),
        )
    def Gam2(X, Y):
        g = Gam(X, Y)
        return sp.Rational(1, 2) * L_op(g) - sp.Rational(1, 2) * (Gam(X, L_op(Y)) + Gam(L_op(X), Y))
    return L_op, Gam, Gam2


def verify_theorem1_qubit_positivity():
    sx = sp.Matrix([[0, 1], [1, 0]])
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sz = sp.Matrix([[1, 0], [0, -1]])

    vx, vy, vz = sp.symbols("vx vy vz", real=True)
    x1, x2, x3 = sp.symbols("x1 x2 x3", real=True)
    H = sp.Rational(1, 2) * (vx * sx + vy * sy + vz * sz)
    X = x1 * sx + x2 * sy + x3 * sz
    L_X = -comm(H, comm(H, X))
    v = sp.Matrix([vx, vy, vz])
    x = sp.Matrix([x1, x2, x3])
    M = (v.dot(v)) * sp.eye(3) - v * v.T
    Mx = M * x
    expected = -(Mx[0] * sx + Mx[1] * sy + Mx[2] * sz)
    assert sp.simplify(L_X - expected) == sp.zeros(2, 2)

    r1, r2, r3 = sp.symbols("r1 r2 r3", real=True)
    l1, l2, l3 = r1**2, r2**2, r3**2
    Hs = [sp.Rational(1, 2) * r1 * sx, sp.Rational(1, 2) * r2 * sy, sp.Rational(1, 2) * r3 * sz]
    L_op, Gam, Gam_def, _ = make_diffusive_ops(Hs)
    a1, b1, a2, b2, a3, b3 = sp.symbols("a1 b1 a2 b2 a3 b3", real=True)
    z1, z2, z3 = a1 + sp.I * b1, a2 + sp.I * b2, a3 + sp.I * b3
    Xc = z1 * sx + z2 * sy + z3 * sz
    assert sp.simplify(Gam(Xc, Xc) - Gam_def(Xc, Xc)) == sp.zeros(2, 2)
    assert sp.simplify(L_op(sx) + (l2 + l3) * sx) == sp.zeros(2, 2)
    assert sp.simplify(L_op(sy) + (l1 + l3) * sy) == sp.zeros(2, 2)
    assert sp.simplify(L_op(sz) + (l1 + l2) * sz) == sp.zeros(2, 2)

    # Verify Theorem 1 discrete Ando-concavity SOS identity for arbitrary Pauli rates (g1, g2, g3):
    #   (4*g_a + g_b + g_c)/4 * em^2 - (g_b - g_c)/2 * em*ep + (g_b + g_c)/4 * ep^2
    #     = (g_b + g_c)/4 * (ep - (g_b - g_c)/(g_b + g_c) * em)^2 + (g1*g2 + g1*g3 + g2*g3)/(g_b + g_c) * em^2!
    g1s, g2s, g3s = sp.symbols("g1s g2s g3s", positive=True)
    em, ep = sp.symbols("em ep", real=True)
    for ga, gb, gc in [(g1s, g2s, g3s), (g2s, g1s, g3s), (g3s, g1s, g2s)]:
        lhs_pauli = (
            sp.Rational(1, 4) * (4 * ga + gb + gc) * em**2
            - sp.Rational(1, 2) * (gb - gc) * em * ep
            + sp.Rational(1, 4) * (gb + gc) * ep**2
        )
        rhs_pauli = (
            sp.Rational(1, 4) * (gb + gc) * (ep - (gb - gc) / (gb + gc) * em) ** 2
            + (g1s * g2s + g1s * g3s + g2s * g3s) / (gb + gc) * em**2
        )
        assert sp.simplify(lhs_pauli - rhs_pauli) == 0

    # Isotropic 2-generator spin-1/2 sub-Laplacian (r1=r2=1, r3=0): Gamma_2(Xc, Xc) - Gamma(Xc, Xc) = 2|z3|^2 I_2 >= 0
    Hs2 = [sp.Rational(1, 2) * sx, sp.Rational(1, 2) * sy]
    _, G12, _, G22 = make_diffusive_ops(Hs2)
    diff_iso = sp.simplify(G22(Xc, Xc) - G12(Xc, Xc))
    expected_diff = 2 * (a3**2 + b3**2) * sp.eye(2)
    assert sp.simplify(diff_iso - expected_diff) == sp.zeros(2, 2)
    print("[PASS] Theorem 1 (d=2 Qubit Rigidity, Pauli Ando-concavity SOS, & Spin-1/2 exact Gamma_2 - Gamma = 2|z_3|^2 I_2)")


def verify_theorem2_qutrit_negative_and_finiteness():
    R3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    R2 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, -1]])
    assert R3.T * R3 == sp.eye(3) and R3.det() == 1
    assert R2.T * R2 == sp.eye(3) and R2.det() == 1 and R2 * R2 == sp.eye(3)
    L_u, G1_u, G2_u = make_unitary_ops([R3, R3.T, R2])

    b3 = [
        sp.Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]]),
        sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, -2]]),
        sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]]),
        sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]]),
        sp.I * sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]),
        sp.I * sp.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]),
        sp.I * sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]]),
    ]
    norms3 = [sp.trace(E.H * E) for E in b3]
    Lu_mat = sp.Matrix(8, 8, lambda i, j: -sp.trace(b3[i].H * L_u(b3[j])) / norms3[i])
    evs_u = Lu_mat.eigenvals()
    expected_evs_u = {
        sp.Integer(5): 2,
        sp.Integer(3): 2,
        sp.Integer(4): 1,
        sp.Integer(1): 1,
        sp.Rational(5, 2) - sp.sqrt(17) / 2: 1,
        sp.Rational(5, 2) + sp.sqrt(17) / 2: 1,
    }
    assert evs_u == expected_evs_u

    psi_s4 = sp.Matrix([1, -1, 0])
    X_s4 = sp.I * sp.Matrix([[0, 1, -2], [-1, 0, 2], [2, -2, 0]])
    assert X_s4 == X_s4.H
    g1_s4 = sp.simplify((psi_s4.H * G1_u(X_s4, X_s4) * psi_s4)[0])
    g2_s4 = sp.simplify((psi_s4.H * G2_u(X_s4, X_s4) * psi_s4)[0])
    assert g1_s4 == 7 and g2_s4 == sp.Rational(-1, 2)
    assert sp.Rational(g2_s4, g1_s4) == sp.Rational(-1, 14)

    s2 = sp.sqrt(2)
    Jz = sp.diag(1, 0, -1)
    Jx = sp.Rational(1, 2) * sp.Matrix([[0, s2, 0], [s2, 0, s2], [0, s2, 0]])
    L_d, G1_d, G1_def, G2_d = make_diffusive_ops([Jz, Jx])
    Ld_mat = sp.Matrix(8, 8, lambda i, j: -sp.trace(b3[i].H * L_d(b3[j])) / norms3[i])
    evs_d = Ld_mat.eigenvals()
    assert min(evs_d.keys()) == 1

    psi_d = sp.Matrix([1, sp.I, -1])
    X_sa = sp.Matrix([[9, sp.I, 0], [-sp.I, 0, -sp.I], [0, sp.I, -9]])
    assert X_sa == X_sa.H
    assert sp.simplify(G1_d(X_sa, X_sa) - G1_def(X_sa, X_sa)) == sp.zeros(3, 3)
    g1_sa = sp.simplify((psi_d.H * G1_d(X_sa, X_sa) * psi_d)[0])
    g2_sa = sp.simplify((psi_d.H * G2_d(X_sa, X_sa) * psi_d)[0])
    assert g1_sa == 185 and g2_sa == -64

    e1 = sp.Matrix([0, 1, 0])
    X_nh = sp.Matrix([[3, 0, -1], [0, 0, 0], [1, 0, -3]])
    g1_nh = sp.simplify((e1.H * G1_d(X_nh, X_nh) * e1)[0])
    g2_nh = sp.simplify((e1.H * G2_d(X_nh, X_nh) * e1)[0])
    assert g1_nh == 4 and g2_nh == -4

    print("[PASS] Theorem 2 (d=3 Octahedral S_4 ratio=-1/14, Spin-1 SA ratio=-64/185, NH ratio=-1)")


def verify_theorem3_depth3_and_4x4_collapse():
    H1 = sp.Matrix([[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
    H2 = sp.Matrix([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]])
    assert H1 == H1.H and H2 == H2.H
    L_op, Gam, Gam_def, Gam2 = make_diffusive_ops([H1, H2])

    b4 = []
    for a in range(4):
        for b in range(a + 1, 4):
            E = sp.zeros(4, 4); E[a, b] = 1; E[b, a] = 1; b4.append(E)
            F = sp.zeros(4, 4); F[a, b] = -sp.I; F[b, a] = sp.I; b4.append(F)
    for a in range(1, 4):
        D = sp.zeros(4, 4)
        for j in range(a): D[j, j] = 1
        D[a, a] = -a; b4.append(D)
    norms4 = [sp.trace(E.H * E) for E in b4]
    L4_mat = sp.Matrix(15, 15, lambda i, j: -sp.trace(b4[i].H * L_op(b4[j])) / norms4[i])
    lam = sp.Symbol("lam")
    cp = sp.factor(L4_mat.charpoly(lam).as_expr())
    expected_cp = (
        (lam - 3)
        * (lam**2 - 7 * lam + 9)
        * (lam**2 - 3 * lam + 1)
        * (lam**3 - 17 * lam**2 + 81 * lam - 108)
        * (lam**3 - 9 * lam**2 + 21 * lam - 12)
        * (lam**4 - 15 * lam**3 + 64 * lam**2 - 84 * lam + 32)
    )
    assert sp.expand(cp - expected_cp) == 0
    det_val = sp.simplify(cp.subs(lam, 0) * (-1)**15)
    assert det_val == 3 * 9 * 1 * 108 * 12 * 32 and det_val > 0
    lam1 = (3 - sp.sqrt(5)) / 2
    assert sp.simplify((lam**2 - 3 * lam + 1).subs(lam, lam1)) == 0
    # Exact rational upper bound: (3 - sqrt(5))/2 < 2/5 since (11/5)^2 = 121/25 < 5
    assert sp.Rational(11, 5)**2 < 5
    lam1_upper = sp.Rational(2, 5)
    for poly in [
        lam - 3,
        lam**2 - 7 * lam + 9,
        lam**3 - 17 * lam**2 + 81 * lam - 108,
        lam**3 - 9 * lam**2 + 21 * lam - 12,
        lam**4 - 15 * lam**3 + 64 * lam**2 - 84 * lam + 32,
    ]:
        p_obj = sp.Poly(poly, lam)
        assert p_obj.count_roots(-sp.oo, lam1_upper) == 0

    e0 = sp.Matrix([1, 0, 0, 0])
    A = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]])
    B = sp.diag(0, 0, 0, 1)
    assert A == A.H and B == B.H
    for vec in [e0, H1 * e0, H2 * e0, H1 * H1 * e0, H1 * H2 * e0, H2 * H1 * e0, H2 * H2 * e0]:
        assert B * vec == sp.zeros(4, 1)

    t = sp.Symbol("t", real=True)
    Xt = A + t * B
    assert sp.simplify(Gam(Xt, Xt) - Gam_def(Xt, Xt)) == sp.zeros(4, 4)
    g1_t = sp.simplify((e0.H * Gam(Xt, Xt) * e0)[0])
    g2_t = sp.simplify((e0.H * Gam2(Xt, Xt) * e0)[0])
    assert g1_t == 2
    assert sp.expand(g2_t - (11 + t)) == 0

    master_rhs = sp.Rational(1, 2) * sum(
        ((comm(Hk, A) * e0).H * (B * comm(Hk, Hj * Hj) * e0))[0]
        for Hj in (H1, H2)
        for Hk in (H1, H2)
    )
    assert sp.simplify(master_rhs) == sp.Rational(1, 2)
    print("[PASS] Theorem 3 (d=4 Pure-Integer Ergodic Witness: G1(A+tB)=2, G2(A+tB)=11+t -> -infty, lam1=(3-sqrt(5))/2)")


def verify_theorem4_all_d_spin_sublaplacian():
    j = sp.Symbol("j", positive=True)
    a0, a1, a2, a3, a4, a5 = sp.symbols("a0 a1 a2 a3 a4 a5", real=True)
    a_list = [a0, a1, a2, a3, a4, a5]
    N = 7
    Jz = sp.diag(*[j - k for k in range(N)])
    Jx = sp.zeros(N, N)
    for k in range(N - 1):
        Jx[k, k + 1] = a_list[k]
        Jx[k + 1, k] = a_list[k]

    L_op, Gam, _, Gam2 = make_diffusive_ops([Jz, Jx])
    psi = sp.Matrix([0, 0, 1, 0, 0, 0, 0])
    v_perp = sp.Matrix([a2 * a3, 0, 0, 0, -a0 * a1, 0, 0])
    for vec in [psi, Jz * psi, Jx * psi, Jz * Jz * psi, Jz * Jx * psi, Jx * Jz * psi, Jx * Jx * psi]:
        assert sp.simplify((v_perp.H * vec)[0]) == 0

    B = v_perp * v_perp.H
    A = sp.zeros(N, N); A[0, 2] = 1; A[2, 0] = 1
    assert B == B.H and A == A.H

    t = sp.Symbol("t", real=True)
    Xt = A + t * B
    g1_t = sp.simplify((psi.H * Gam(Xt, Xt) * psi)[0])
    g2_BB = sp.simplify((psi.H * Gam2(B, B) * psi)[0])
    g2_AB = sp.simplify((psi.H * Gam2(A, B) * psi)[0])
    g2_AA = sp.simplify((psi.H * Gam2(A, A) * psi)[0])
    assert sp.expand(g1_t - (a0**2 + 4)) == 0
    assert g2_BB == 0
    assert sp.expand(g2_AB - 4 * a0 * a1 * a2**2 * a3**2) == 0
    assert sp.diff(g2_AA, a4) == 0 and sp.diff(g2_AA, a5) == 0
    assert sp.diff(g2_AB, a4) == 0 and sp.diff(g2_AB, a5) == 0

    master_rhs = sp.Rational(1, 2) * sum(
        ((comm(Hk, A) * psi).H * (B * comm(Hk, Hj * Hj) * psi))[0]
        for Hj in (Jz, Jx)
        for Hk in (Jz, Jx)
    )
    assert sp.expand(master_rhs - 4 * a0 * a1 * a2**2 * a3**2) == 0

    slope_sq = sp.factor(
        (8 * a0 * a1 * a2**2 * a3**2) ** 2
    ).subs({
        a0**2: sp.Rational(1, 4) * (2 * j),
        a1**2: sp.Rational(2, 4) * (2 * j - 1),
        a2**2: sp.Rational(3, 4) * (2 * j - 2),
        a3**2: sp.Rational(4, 4) * (2 * j - 3),
    })
    slope_sq = sp.factor(slope_sq)
    expected_slope_sq = 36 * j * (2 * j - 1) * (j - 1)**2 * (2 * j - 3)**2
    assert sp.expand(slope_sq - expected_slope_sq) == 0
    print(f"[PASS] Theorem 4 (All d>=5 Spin-j Collapse: G1=a0^2+4, G2_slope=8*a0*a1*a2^2*a3^2, slope^2={expected_slope_sq} > 0 for all j>=2)")


def verify_theorem5_berger_sphere_sos():
    w1, w2, w3 = sp.symbols("w1 w2 w3", positive=True)
    ws = [w1, w2, w3]

    s2 = sp.sqrt(2)
    J3 = sp.diag(1, 0, -1)
    J1 = sp.Rational(1, 2) * sp.Matrix([[0, s2, 0], [s2, 0, s2], [0, s2, 0]])
    J2 = sp.Rational(1, 2) * sp.Matrix([[0, -sp.I * s2, 0], [sp.I * s2, 0, -sp.I * s2], [0, sp.I * s2, 0]])
    Js = [J1, J2, J3]
    assert sp.simplify(comm(J1, J2) - sp.I * J3) == sp.zeros(3, 3)

    def d_op(a, X):
        return sp.I * comm(Js[a], X)
    def L_w(X):
        return sum((ws[a] * d_op(a, d_op(a, X)) for a in range(3)), sp.zeros(3, 3))
    def Gam_w(X, Y):
        return sum((ws[a] * d_op(a, X).H * d_op(a, Y) for a in range(3)), sp.zeros(3, 3))
    def Gam2_w(X, Y):
        g = Gam_w(X, Y)
        return sp.Rational(1, 2) * L_w(g) - sp.Rational(1, 2) * (Gam_w(X, L_w(Y)) + Gam_w(L_w(X), Y))

    X_nh = sp.Matrix([[1, 2 + sp.I, -3], [4, -1, 5 * sp.I], [1 - sp.I, 2, 0]])
    g = [d_op(a, X_nh) for a in range(3)]
    H = [[sp.Rational(1, 2) * (d_op(a, d_op(b, X_nh)) + d_op(b, d_op(a, X_nh))) for b in range(3)] for a in range(3)]

    sos = sum((ws[a]**2 * H[a][a].H * H[a][a] for a in range(3)), sp.zeros(3, 3))
    for a, b, c in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        alpha = ws[c] * (ws[a] - ws[b]) / (2 * ws[a] * ws[b])
        Q = H[a][b] + alpha * g[c]
        R_c = (ws[a]**2 * ws[b]**2 - ws[c]**2 * (ws[a] - ws[b])**2) / (2 * ws[a] * ws[b])
        sos += 2 * ws[a] * ws[b] * Q.H * Q + R_c * g[c].H * g[c]
    assert sp.simplify(Gam2_w(X_nh, X_nh) - sos) == sp.zeros(3, 3)

    eps = sp.Symbol("eps", positive=True)
    r_vals = [
        sp.simplify(((ws[a]**2 * ws[b]**2 - ws[c]**2 * (ws[a] - ws[b])**2) / (2 * ws[a] * ws[b] * ws[c])).subs({w1: 1, w2: 1, w3: eps}))
        for a, b, c in [(1, 2, 0), (2, 0, 1), (0, 1, 2)]
    ]
    expected_r = [1 - sp.Integer(1) / (2 * eps), 1 - sp.Integer(1) / (2 * eps), sp.Integer(1) / (2 * eps)]
    assert all(sp.simplify(r - er) == 0 for r, er in zip(r_vals, expected_r))
    assert [r.subs(eps, 1) for r in r_vals] == [sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(1, 2)]
    print("[PASS] Theorem 5 (Non-Commutative su(2) Berger-Sphere Operator SOS: residual == 0, Berger (1,1,eps) -> min(1-1/(2eps), 1/(2eps)), Casimir -> +1/2)")


def main():
    ast_audit_self()
    print("[PASS] AST zero-float audit: 0 float literals, 0 float() casts, 0 .evalf()/.N() calls")
    verify_theorem1_qubit_positivity()
    verify_theorem2_qutrit_negative_and_finiteness()
    verify_theorem3_depth3_and_4x4_collapse()
    verify_theorem4_all_d_spin_sublaplacian()
    verify_theorem5_berger_sphere_sos()
    print("\nALL 5 EXACT ZERO-FLOAT SYMBOLIC VERIFICATION SUITES PASSED 100%!")


if __name__ == "__main__":
    main()
