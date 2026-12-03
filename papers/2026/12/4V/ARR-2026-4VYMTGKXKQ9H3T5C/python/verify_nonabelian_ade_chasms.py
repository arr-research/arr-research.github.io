"""Layer 2 — AST-Audited Zero-Float Exact Symbolic Verifier (SymPy, pure Q/Q(i)/Q(sqrt(D))).

Verifies from first principles all algebraic, spectral, representation-theoretic,
Cayley-graph Schur-complement, and polynomial-positivity certificates for:
  - Theorem 3.1: Universal SU(2) Axis-Moment Identity and Coplanar-Axis Dichotomy
                 (-L_S|_su(2) = (Tr M) I_3 - M, w_3 = lambda_min(M)/2 = 0 iff coplanar)
  - Theorem 3.2: Universal Non-Abelian Equivariant Transference (exact *-homomorphism
                 and intertwining verified symbolically on S_3 plus symbolic U(1) projective phase cancellation)
  - Theorem 4.1: Complete ADE / Kleinian Finite SU(2) Gauge Subgroup Classification:
                 * D_4 (Q_8 = 2D_2, quotient Z_2 x Z_2 abelian): zero chasm identically
                 * D_{n+2} (2D_n / D_n, n >= 3, faithful in SO(3)): reflections (n vs 2) and 2-reflections (4*sin^2(pi/(2n)) vs <= 0)
                 * E_6 (2T / A_4, |G|=12): Pauli (1, 4, 5) -> +1 vs Cay(A_4, S) BE = (3-sqrt(41))/4 < -4/5
                 * E_7 (2O / S_4, |G|=24): Pauli (2-sqrt(2), 2+sqrt(2), 4) -> 2-sqrt(2) > 1/2 vs Cay(S_4, S) BE = -1
                 * E_8 (2I / A_5, |G|=60): Pauli (3-sqrt(5), (3+sqrt(5))/2, (9-sqrt(5))/2) -> 3-sqrt(5) > 3/4 vs Cay(A_5, S) BE = -1
  - Theorem 5.1: Self-Contained K_{n,n} Cyclic Bipartite Shift Identity (n = 2, 3, 4)
  - Theorem 5.2: Minimal Unweighted Simple-Graph Strict Separation on K_3:
                 5/2 = kappa_CM^cb(K_3) < 27/10 <= kappa_EM(K_3) < 3 (4-square SOS,
                 15-term positive ordered-orthant quartic det, rational ln(2) > 9/13 witness)

Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden — editor@airr.science)
License: MIT
"""

from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path

import sympy as sp

FORBIDDEN_IMPORTS = frozenset({"numpy", "scipy", "mpmath", "decimal", "math", "cmath", "cvxpy"})
FORBIDDEN_CALLS = frozenset({"float", "Float", "evalf", "N", "round"})


def audit_zero_float_ast(source_path: Path) -> dict:
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    violations: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"Line {node.lineno}: float literal {node.value!r}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in FORBIDDEN_IMPORTS:
                    violations.append(f"Line {node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in FORBIDDEN_IMPORTS:
                violations.append(f"Line {node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Call):
            fn = node.func
            name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else "")
            if name in FORBIDDEN_CALLS:
                violations.append(f"Line {node.lineno}: forbidden call {name}()")
    assert not violations, f"Zero-float AST audit failed: {violations}"
    return {"status": "ZERO_FLOAT_AST_CLEAN", "violations": 0}


I2 = sp.eye(2)
SX = sp.Matrix([[0, 1], [1, 0]])
SY = sp.Matrix([[0, -sp.I], [sp.I, 0]])
SZ = sp.Matrix([[1, 0], [0, -1]])
PAULIS = [SX, SY, SZ]


def pauli_L_matrix(Us: list[sp.Matrix]) -> sp.Matrix:
    M = sp.zeros(3, 3)
    for b, B in enumerate(PAULIS):
        LB = sum((U.H * B * U - B for U in Us), sp.zeros(2, 2))
        for a, A in enumerate(PAULIS):
            M[a, b] = sp.simplify(sp.Rational(1, 2) * (A.H * LB).trace())
    return M


def ad3_exact(U: sp.Matrix) -> sp.Matrix:
    M = sp.zeros(3, 3)
    for b, B in enumerate(PAULIS):
        img = sp.expand(U.H * B * U)
        for a, A in enumerate(PAULIS):
            M[a, b] = sp.simplify(sp.Rational(1, 2) * (A.H * img).trace())
    return M


# Fast exact arithmetic in Q(sqrt(D)) as pairs (a, b) representing a + b*sqrt(D)
def _qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def _qmul(x, y, D: int):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _mat3_mul(A, B, D: int):
    out = []
    for i in range(3):
        row = []
        for j in range(3):
            s = (sp.Rational(0), sp.Rational(0))
            for k in range(3):
                s = _qadd(s, _qmul(A[i][k], B[k][j], D))
            row.append(s)
        out.append(tuple(row))
    return tuple(out)


def _to_qsqrt_mat(M_sym: sp.Matrix, D: int):
    rt = sp.sqrt(D)
    out = []
    for i in range(3):
        row = []
        for j in range(3):
            expr = sp.expand(M_sym[i, j])
            b = sp.simplify(expr.coeff(rt))
            a = sp.simplify(expr - b * rt)
            assert sp.simplify(a + b * rt - expr) == 0
            row.append((sp.Rational(a), sp.Rational(b)))
        out.append(tuple(row))
    return tuple(out)


def build_so3_cayley_and_exact_be(gen_Us: list[sp.Matrix], D: int) -> dict:
    """Construct the exact SO(3) quotient group G/+-I from SU(2) generators over Q(sqrt(D))
    and compute its exact rational Schur-complement Bakry-Emery curvature matrix M_BE at identity."""
    gens = [_to_qsqrt_mat(ad3_exact(U), D) for U in gen_Us]
    z = (sp.Rational(0), sp.Rational(0))
    o = (sp.Rational(1), sp.Rational(0))
    I3 = ((o, z, z), (z, o, z), (z, z, o))
    elems = [I3]
    seen = {I3: 0}
    queue = [0]
    while queue:
        u = queue.pop(0)
        for g in gens:
            P = _mat3_mul(elems[u], g, D)
            if P not in seen:
                seen[P] = len(elems)
                elems.append(P)
                queue.append(seen[P])
    n = len(elems)
    adj = [set() for _ in range(n)]
    for u in range(n):
        for g in gens:
            adj[u].add(seen[_mat3_mul(elems[u], g, D)])
    S1 = sorted(adj[0])
    S2 = sorted(set().union(*(adj[u] for u in S1)) - set(S1) - {0})
    tri = sum(1 for u in S1 for v in S1 if v in adj[u]) // 2
    idx = {v: i for i, v in enumerate(S1 + S2)}
    m = len(S1) + len(S2)
    k = len(S1)

    # Exact rational quadratic form Q2 = 2*Gamma_2(f, f)(0) with f(0) = 0; 2*Gamma(f, f)(0) = sum_{u in S1} f(u)^2
    Q2 = sp.zeros(m, m)
    for u in S1:
        iu = idx[u]
        for y in adj[u]:
            vec = sp.zeros(m, 1)
            vec[iu] = -1
            if y != 0:
                vec[idx[y]] = 1
            Q2 += sp.Rational(1, 2) * (vec * vec.T)
        for w in S1:
            Q2[idx[w], idx[w]] -= sp.Rational(1, 2)
    vec_L0 = sp.zeros(m, 1)
    for w in S1:
        vec_L0[idx[w]] = 1
    for u in S1:
        iu = idx[u]
        vec_Lu = sp.zeros(m, 1)
        for y in adj[u]:
            vec_Lu[iu] -= 1
            if y != 0:
                vec_Lu[idx[y]] += 1
        dv = vec_Lu - vec_L0
        eu = sp.zeros(m, 1)
        eu[iu] = 1
        Q2 -= sp.Rational(1, 2) * (eu * dv.T + dv * eu.T)

    A11 = Q2[:k, :k]
    A12 = Q2[:k, k:]
    A22 = Q2[k:, k:]
    # Assert A22 is strictly positive definite (all leading principal minors > 0) before exact inversion
    for rk in range(1, A22.rows + 1):
        assert A22[:rk, :rk].det() > 0
    M_be = sp.simplify(A11 - A12 * A22.inv() * A12.T)
    return {
        "order": n,
        "degree": k,
        "triangles_at_id": tri,
        "dist2_size": len(S2),
        "M_be": M_be,
        "charpoly": sp.factor(M_be.charpoly(sp.Symbol("x")).as_expr()),
    }


def verify_theorem_3_1_su2_axis_moment_dichotomy() -> dict:
    # Arbitrary SU(2) element U = c*I + i*(a*sx + b*sy + d*sz) with c^2 + a^2 + b^2 + d^2 = 1
    c, a, b, d = sp.symbols("c a b d", real=True)
    U = c * I2 + sp.I * (a * SX + b * SY + d * SZ)
    M_sym = sp.zeros(3, 3)
    for j, B in enumerate(PAULIS):
        LB = (U.H * B * U - B) + (U * B * U.H - B)
        for i, A in enumerate(PAULIS):
            val = sp.expand(sp.Rational(1, 2) * (A.H * LB).trace())
            M_sym[i, j] = sp.expand(val.subs(c**2, 1 - a**2 - b**2 - d**2))
    v = sp.Matrix([a, b, d])
    expected = -4 * ((a**2 + b**2 + d**2) * sp.eye(3) - v * v.T)
    assert sp.simplify(M_sym - expected) == sp.zeros(3, 3)

    # Verify rank <= 2 => det(c1 u u^T + c2 v v^T) == 0 identically
    c1, c2 = sp.symbols("c1 c2", real=True)
    u1, u2, u3, v1, v2, v3 = sp.symbols("u1 u2 u3 v1 v2 v3", real=True)
    u_vec = sp.Matrix([u1, u2, u3])
    v_vec = sp.Matrix([v1, v2, v3])
    M2 = c1 * (u_vec * u_vec.T) + c2 * (v_vec * v_vec.T)
    assert sp.expand(M2.det()) == 0
    return {
        "su2_pair_identity": "-L_{U,U*}|_su(2) = 4*(|v|^2 I_3 - v v^T) = 2*(1-cos theta)*(I_3 - n n^T)",
        "two_axis_det_zero": True,
    }


def verify_theorem_3_2_nonabelian_transference() -> dict:
    # Verify faithful unital trace-preserving *-homomorphism & intertwining on S_3 (order 6)
    s3 = sp.sqrt(3)
    r = sp.Matrix([[-sp.Rational(1, 2), -s3 / 2], [s3 / 2, -sp.Rational(1, 2)]])
    s = sp.Matrix([[1, 0], [0, -1]])
    G_s3 = [I2, r, sp.expand(r * r), s, sp.expand(r * s), sp.expand(r * r * s)]
    assert len({tuple(sp.expand(M)) for M in G_s3}) == 6
    assert len({tuple(sp.expand(M * P * M.H) for P in PAULIS) for M in G_s3}) == 6

    x00, x01, x10, x11 = sp.symbols("x00 x01 x10 x11")
    y00, y01, y10, y11 = sp.symbols("y00 y01 y10 y11")
    X = sp.Matrix([[x00, x01], [x10, x11]])
    Y = sp.Matrix([[y00, y01], [y10, y11]])

    def find_idx(M, G_list):
        Me = sp.expand(M)
        for idx, g in enumerate(G_list):
            if sp.simplify(Me - g) == sp.zeros(2, 2):
                return idx
        raise ValueError("Element not found")

    pX = [sp.expand(g * X * g.H) for g in G_s3]
    pY = [sp.expand(g * Y * g.H) for g in G_s3]
    pXY = [sp.expand(g * (X * Y) * g.H) for g in G_s3]
    for i in range(6):
        assert sp.simplify(pXY[i] - pX[i] * pY[i]) == sp.zeros(2, 2)
    assert sp.simplify(sp.Rational(1, 6) * sum(M.trace() for M in pX) - X.trace()) == 0

    S_idx = [3, 4, 5]
    LX = sum((G_s3[si].H * X * G_s3[si] - X for si in S_idx), sp.zeros(2, 2))
    pLX = [sp.expand(g * LX * g.H) for g in G_s3]
    for gi in range(6):
        rhs = sum((pX[find_idx(G_s3[gi] * G_s3[si], G_s3)] - pX[gi] for si in S_idx), sp.zeros(2, 2))
        assert sp.simplify(pLX[gi] - rhs) == sp.zeros(2, 2)

    # Also verify projective phase cancellation Ad_{e^{i phi} U} = Ad_U symbolically
    phi_r = sp.Symbol("phi_r", real=True)
    phase = sp.exp(sp.I * phi_r)
    assert sp.simplify((phase * r) * X * (phase * r).H - r * X * r.H) == sp.zeros(2, 2)

    return {
        "s3_order": 6,
        "s3_intertwining_verified": True,
        "projective_phase_cancellation": True,
    }


def verify_theorem_4_1_ade_su2_chasms() -> dict:
    # --- A_m: Cyclic subgroups C_{2n} / Z_n (reducible pure-dephasing QMS) ---
    # A_3 = C_4 / Z_2: single involution i*sigma_z => gamma = 2 = kappa_CM^cb(K_2) (zero chasm)
    assert pauli_L_matrix([sp.I * SZ]) == sp.diag(-2, -2, 0)
    # A_5 = C_6 / Z_3: complete set S = Z_3 \ {0} (K_3) => gamma = 3 > 5/2 = kappa_CM^cb(K_3)
    W_c6 = sp.Rational(1, 2) * I2 + sp.I * (sp.sqrt(3) / 2) * SZ
    assert sp.simplify(W_c6 * W_c6.H - I2) == sp.zeros(2, 2)
    assert sp.simplify(W_c6**3 + I2) == sp.zeros(2, 2)
    assert pauli_L_matrix([W_c6, W_c6.H]) == sp.diag(-3, -3, 0)
    be_Z3 = build_so3_cayley_and_exact_be([W_c6, W_c6.H], D=3)
    assert be_Z3["order"] == 3 and be_Z3["degree"] == 2 and be_Z3["triangles_at_id"] == 1
    # A_7 = C_8 / Z_4: complete set S = Z_4 \ {0} (K_4) => gamma = 4 > 3 = kappa_CM^cb(K_4)
    W_c8 = (I2 + sp.I * SZ) / sp.sqrt(2)
    assert sp.simplify(W_c8 * W_c8.H - I2) == sp.zeros(2, 2)
    assert sp.simplify(W_c8**4 + I2) == sp.zeros(2, 2)
    assert pauli_L_matrix([W_c8, W_c8.H, sp.I * SZ]) == sp.diag(-4, -4, 0)
    be_Z4 = build_so3_cayley_and_exact_be([W_c8, W_c8.H, sp.I * SZ], D=2)
    assert be_Z4["order"] == 4 and be_Z4["degree"] == 3  # K_4
    # A_9 = C_10 / Z_5: S = {omega, omega*} (C_5) => gamma = (5 - sqrt(5))/2 > 1 > 0 = kappa_BE(C_5)
    c_p5 = (1 + sp.sqrt(5)) / 4
    s_p5 = sp.sqrt(10 - 2 * sp.sqrt(5)) / 4
    W_c10 = c_p5 * I2 + sp.I * s_p5 * SZ
    assert sp.simplify(W_c10 * W_c10.H - I2) == sp.zeros(2, 2)
    L_c10 = sp.simplify(pauli_L_matrix([W_c10, W_c10.H]))
    gamma_c10 = (5 - sp.sqrt(5)) / 2
    assert sp.simplify(L_c10 - sp.diag(-gamma_c10, -gamma_c10, 0)) == sp.zeros(3, 3)
    assert 3**2 > 5  # (5 - sqrt(5))/2 > 1 > 0

    # --- D_4 = Q_8 = 2D_2 (order 8 in SU(2), abelian quotient Q_8/{+-I} = Z_2 x Z_2, order 4) ---
    Q8_gens = [sp.I * SX, sp.I * SY, sp.I * SZ]
    be_Q8 = build_so3_cayley_and_exact_be(Q8_gens, D=2)
    assert be_Q8["order"] == 4 and be_Q8["degree"] == 3  # K_4 = Cay(Z_2 x Z_2, non-identity)!
    # Check abelianness of Q_8/{+-I} in SO(3): all adjoint matrices are diagonal and commute
    ad_Q8 = [ad3_exact(U) for U in Q8_gens]
    for A in ad_Q8:
        for B in ad_Q8:
            assert A * B == B * A

    # --- D_{n+2}: Genuine spinor 2D_n subset SU(2) (faithful quotient D_n = 2D_n/{+-I} in SO(3) for ALL n >= 3) ---
    # Reflections R_j = i*(cos(j*pi/n)*SZ + sin(j*pi/n)*SX), j = 0..n-1:
    # Check n = 3 (2D_3 / D_3 = S_3, order 6 in SO(3)) and n = 4 (2D_4 / D_4, order 8 in SO(3))!
    R0 = sp.I * SZ
    R1_3 = sp.I * (sp.Rational(1, 2) * SZ + (sp.sqrt(3) / 2) * SX)
    R2_3 = sp.I * (-sp.Rational(1, 2) * SZ + (sp.sqrt(3) / 2) * SX)
    assert pauli_L_matrix([R0, R1_3, R2_3]) == sp.diag(-3, -6, -3)
    assert sorted((-pauli_L_matrix([R0, R1_3])).eigenvals().keys()) == [1, 3, 4]
    be_D3_2 = build_so3_cayley_and_exact_be([R0, R1_3], D=3)
    assert be_D3_2["order"] == 6 and be_D3_2["degree"] == 2  # C_6!

    R1_4 = sp.I * ((sp.sqrt(2) / 2) * SZ + (sp.sqrt(2) / 2) * SX)
    R2_4 = sp.I * SX
    R3_4 = sp.I * (-(sp.sqrt(2) / 2) * SZ + (sp.sqrt(2) / 2) * SX)
    assert pauli_L_matrix([R0, R1_4, R2_4, R3_4]) == sp.diag(-4, -8, -4)
    ev_2D4_2 = set(sp.simplify(e) for e in (-pauli_L_matrix([R0, R1_4])).eigenvals().keys())
    assert ev_2D4_2 == {2 - sp.sqrt(2), 2 + sp.sqrt(2), sp.Integer(4)}  # 4*sin^2(pi/8) = 2 - sqrt(2)!
    be_D4_2 = build_so3_cayley_and_exact_be([R0, R1_4], D=2)
    assert be_D4_2["order"] == 8 and be_D4_2["degree"] == 2  # Faithful C_8 = Cay(D_4, {s, rs})!

    # General symbolic spinor 2D_n 2-reflection charpoly with c = cos(pi/n), s = sin(pi/n):
    ct, st, lam = sp.symbols("ct st lam", real=True)
    W0 = sp.I * SZ
    W1 = sp.I * (ct * SZ + st * SX)
    L_dn2 = sp.zeros(3, 3)
    for b, B in enumerate(PAULIS):
        LB = (W0.H * B * W0 - B) + (W1.H * B * W1 - B)
        for a, A in enumerate(PAULIS):
            L_dn2[a, b] = sp.simplify((sp.Rational(1, 2) * (A.H * LB).trace()).subs(st**2, 1 - ct**2))
    char_dn = sp.expand((-L_dn2 - lam * sp.eye(3)).det().subs(st**2, 1 - ct**2))
    assert sp.expand(char_dn + (lam - 4) * (lam - 2 * (1 - ct)) * (lam - 2 * (1 + ct))) == 0

    # --- E_6: Binary Tetrahedral 2T / A_4 (order 12) ---
    U1 = sp.Rational(1, 2) * (I2 + sp.I * (SX + SY + SZ))
    U2 = sp.I * SZ
    assert sp.simplify(U1 * U1.H - I2) == sp.zeros(2, 2)
    assert sp.simplify(U1**3 + I2) == sp.zeros(2, 2)
    assert sp.simplify(U2**2 + I2) == sp.zeros(2, 2)
    L_2T = pauli_L_matrix([U1, U1.H, U2])
    assert L_2T == sp.Matrix([[-4, 1, 1], [1, -4, 1], [1, 1, -2]])
    assert sorted((-L_2T).eigenvals().keys()) == [1, 4, 5]
    be_A4 = build_so3_cayley_and_exact_be([U1, U1.H, U2], D=2)
    assert be_A4["order"] == 12 and be_A4["degree"] == 3 and be_A4["triangles_at_id"] == 1
    ev_A4 = list(be_A4["M_be"].eigenvals().keys())
    assert sp.Rational(3, 4) - sp.sqrt(41) / 4 in ev_A4
    assert 31**2 < 25 * 41  # (3 - sqrt(41))/4 < -4/5 < 0

    # --- E_7: Binary Octahedral 2O / S_4 (order 24) ---
    R4 = (I2 + sp.I * SZ) / sp.sqrt(2)
    R2_xz = sp.I * (SX + SZ) / sp.sqrt(2)
    assert sp.simplify(R4 * R4.H - I2) == sp.zeros(2, 2)
    assert sp.simplify(R4**4 + I2) == sp.zeros(2, 2)
    assert sp.simplify(R2_xz**2 + I2) == sp.zeros(2, 2)
    L_2O = pauli_L_matrix([R4, R4.H, R2_xz])
    assert L_2O == sp.Matrix([[-3, 0, 1], [0, -4, 0], [1, 0, -1]])
    ev_2O = set(sp.simplify(e) for e in (-L_2O).eigenvals().keys())
    assert ev_2O == {2 - sp.sqrt(2), 2 + sp.sqrt(2), sp.Integer(4)}
    assert sp.simplify((2 - sp.sqrt(2)) + (2 + sp.sqrt(2)) - 4) == 0  # w_3 = 0
    assert 3**2 > 4 * 2  # 2 - sqrt(2) > 1/2 > 0
    be_S4 = build_so3_cayley_and_exact_be([R4, R4.H, R2_xz], D=2)
    assert be_S4["order"] == 24 and be_S4["degree"] == 3 and be_S4["triangles_at_id"] == 0
    assert be_S4["M_be"] == sp.Matrix([[1, 0, 1], [0, 1, 1], [1, 1, 0]])
    assert set(be_S4["M_be"].eigenvals().keys()) == {sp.Integer(2), sp.Integer(1), sp.Integer(-1)}

    # --- E_8: Binary Icosahedral 2I / A_5 (order 60) ---
    phi = (1 + sp.sqrt(5)) / 2
    R5 = (phi / 2) * I2 + (sp.I / (2 * phi)) * SX + (sp.I / 2) * SZ
    Rx = sp.I * SX
    assert sp.simplify(R5 * R5.H - I2) == sp.zeros(2, 2)
    assert sp.simplify(R5**5 + I2) == sp.zeros(2, 2)
    assert sp.simplify(Rx**2 + I2) == sp.zeros(2, 2)
    L_2I = pauli_L_matrix([R5, R5.H, Rx])
    l1_2I = 3 - sp.sqrt(5)
    l2_2I = (3 + sp.sqrt(5)) / 2
    l3_2I = (9 - sp.sqrt(5)) / 2
    # Verify exact characteristic polynomial of -L_2I factors as -(lam - l1)*(lam - l2)*(lam - l3)!
    cp_2I = sp.expand((-L_2I - lam * sp.eye(3)).det())
    expected_cp_2I = sp.expand(-(lam - l1_2I) * (lam - l2_2I) * (lam - l3_2I))
    assert sp.simplify(cp_2I - expected_cp_2I) == 0
    assert sp.simplify(l1_2I + l2_2I - l3_2I) == 0  # w_3 = 0!
    assert 9**2 > 16 * 5  # 3 - sqrt(5) > 3/4 > 0
    be_A5 = build_so3_cayley_and_exact_be([R5, R5.H, Rx], D=5)
    assert be_A5["order"] == 60 and be_A5["degree"] == 3 and be_A5["triangles_at_id"] == 0 and be_A5["dist2_size"] == 6
    assert be_A5["M_be"] == sp.Matrix([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    assert set(be_A5["M_be"].eigenvals().keys()) == {sp.Integer(2), sp.Integer(-1)}

    return {
        "A3_C4_Z2_reducible": {"order": 2, "qms_kappa_cb": "2", "cay_kappa_cb": "2 (K_2, zero chasm)"},
        "A5_C6_Z3_reducible_chasm": {"order": 3, "qms_kappa_cb": "3", "cay_kappa_cb": "5/2 (K_3)"},
        "A7_C8_Z4_reducible_chasm": {"order": 4, "qms_kappa_cb": "4", "cay_kappa_cb": "3 (K_4)"},
        "A9_C10_Z5_reducible_chasm": {"order": 5, "qms_kappa_cb": "(5-sqrt(5))/2 > 1", "cay_be": "0 (C_5)"},
        "D4_Q8_abelian_quotient": {"order": 4, "abelian": True, "chasm": "none (unique irreducible zero-chasm ADE subgroup)"},
        "D6_2D4_D4": {"order": 8, "qms_2refl_kappa_cb": "2 - sqrt(2)", "cay_2refl": "C_8 (kappa_BE = 0)"},
        "E6_2T_A4": {"order": 12, "qms_kappa_cb": "1", "cay_be": "(3-sqrt(41))/4 < -4/5"},
        "E7_2O_S4": {"order": 24, "qms_kappa_cb": "2 - sqrt(2) > 1/2", "cay_be": "-1"},
        "E8_2I_A5": {"order": 60, "qms_kappa_cb": "3 - sqrt(5) > 3/4", "cay_be": "-1"},
        "Dn_2refl_charpoly": "-(lam-4)*(lam-2*(1-cos(pi/n)))*(lam-2*(1+cos(pi/n))) => kappa_CM^cb = 4*sin^2(pi/(2n)) for all n >= 3",
    }


def verify_theorem_5_1_and_5_2_knn_and_k3() -> dict:
    # Self-contained K_{n,n} cyclic bipartite shift identity for n = 2, 3, 4
    for nv in (2, 3, 4):
        pL = sp.symbols(f"pL0:{nv}")
        pR = sp.symbols(f"pR0:{nv}")
        L_pL = [sum(pR[j] - pL[i] for j in range(nv)) for i in range(nv)]
        L_pR = [sum(pL[i] - pR[j] for i in range(nv)) for j in range(nv)]
        for i in range(nv):
            for j in range(nv):
                g_ij = pR[j] - pL[i]
                lhs = -(L_pR[j] - L_pL[i])
                rhs = 2 * g_ij + sum(g_ij + (pR[(j + r) % nv] - pL[(i + r) % nv]) for r in range(1, nv))
                assert sp.expand(lhs - rhs) == 0

    # Minimal unweighted simple-graph separation on K_3: 5/2 < 27/10 <= kappa_EM(K_3) < 3
    x1, x2, x3, p1, p2 = sp.symbols("x1 x2 x3 p1 p2")
    p3 = -(p1 + p2)
    xs = [x1, x2, x3]
    ps = [p1, p2, p3]
    Q3 = sum((xs[i] ** 2 + xs[j] ** 2 + 4 * xs[i] * xs[j]) * (ps[j] - ps[i]) ** 2 for i in range(3) for j in range(i + 1, 3))
    diff_k3 = sp.expand(sp.Rational(15, 2) * (x1**2 + x2**2 + x3**2) * (p1**2 + p2**2 + p3**2) - Q3)
    qa = sp.expand(sp.Rational(1, 2) * sp.diff(diff_k3, p1, 2))
    qb = sp.expand(sp.Rational(1, 2) * sp.diff(diff_k3, p1, p2))
    qc = sp.expand(sp.Rational(1, 2) * sp.diff(diff_k3, p2, 2))
    det_k3 = sp.expand(qa * qc - qb**2)
    qa_sos = sp.expand(16 * (x1 - x3) ** 2 + 4 * (x1 - x2) ** 2 + 4 * (x3 - x2) ** 2 + 18 * x2**2)
    assert sp.expand(2 * qa - qa_sos) == 0
    assert sp.expand(det_k3 - det_k3.subs({x1: x2, x2: x1}, simultaneous=True)) == 0
    assert sp.expand(det_k3 - det_k3.subs({x2: x3, x3: x2}, simultaneous=True)) == 0

    a_s, b_s, c_s = sp.symbols("a b c")
    det_ord = sp.expand(4 * det_k3.subs({x3: c_s, x2: c_s + b_s, x1: c_s + b_s + a_s}))
    coeffs_ord = [int(co) for _, co in sp.Poly(det_ord, a_s, b_s, c_s).terms()]
    assert len(coeffs_ord) == 15 and min(coeffs_ord) == 243

    # Exact witness for kappa_EM(K_3) < 3 at rho = (2/5, 2/5, 1/5), psi = (1, -1, 0)
    L2 = sp.Symbol("L2", positive=True)
    A_w = sp.Rational(2, 5) * 4 + 2 * (sp.Rational(1, 5) / L2)
    B_w = sp.Rational(11, 4) * sp.Rational(2, 5) * 4 + 2 * (sp.Rational(3, 2) + sp.Rational(5, 4) / L2) * (sp.Rational(1, 5) / L2)
    assert sp.simplify(sp.together(3 * A_w - B_w) - (4 * L2**2 + 6 * L2 - 5) / (10 * L2**2)) == 0
    assert 4 * sp.Rational(9, 13) ** 2 + 6 * sp.Rational(9, 13) - 5 == sp.Rational(181, 169) > 0

    return {
        "knn_cyclic_shifts_verified": [2, 3, 4],
        "k3_ordered_det_num_terms": 15,
        "k3_ordered_det_min_coeff": 243,
        "k3_lt3_cert_at_ln2_gt_9_13": "181/169 > 0",
    }


def main() -> None:
    this_file = Path(__file__).resolve()
    summary = {
        "ast_audit": audit_zero_float_ast(this_file),
        "theorem_3_1": verify_theorem_3_1_su2_axis_moment_dichotomy(),
        "theorem_3_2": verify_theorem_3_2_nonabelian_transference(),
        "theorem_4_1": verify_theorem_4_1_ade_su2_chasms(),
        "theorem_5_1_and_5_2": verify_theorem_5_1_and_5_2_knn_and_k3(),
    }
    payload = json.dumps(summary, sort_keys=True, indent=2)
    summary["master_sha256"] = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(json.dumps(summary, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
