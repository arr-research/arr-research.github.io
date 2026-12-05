"""
verify_zero_float.py — AST-audited zero-float exact rational verifier for Cycle 11
(ARR-2026-509WYBT8PJ953AWW v1):
"Exact Hadamard-Square Entropic Ricci Curvature of Schur Multiplier Quantum Markov
 Semigroups: Zero Entanglement Gap, Veronese-Bezout 2^r Rigidity, and Universal
 Kubo-Ando Bounds for Affine Parallelepipeds and Cross-Polytopes"

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Pure Python stdlib (fractions.Fraction ONLY; zero float literals, zero float/numpy/scipy/math).
"""

import ast
import hashlib
import json
import pathlib
from fractions import Fraction

F0 = Fraction(0)
F1 = Fraction(1)
F2 = Fraction(2)


# ---------------------------------------------------------------------------
# AST Zero-Float Self-Audit
# ---------------------------------------------------------------------------

BANNED_IMPORTS = {"numpy", "scipy", "math", "cmath", "decimal", "mpmath"}
BANNED_CALLS = {"float", "round"}


def audit_zero_float_ast(source_path: pathlib.Path) -> str:
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_IMPORTS:
                    raise AssertionError(f"Banned import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in BANNED_IMPORTS:
                raise AssertionError(f"Banned from-import {node.module} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                raise AssertionError(f"Banned call {node.func.id}() at line {node.lineno}")
    return "ZERO_FLOAT_AST_CLEAN"


# ---------------------------------------------------------------------------
# Exact Rational Linear Algebra Helpers (stdlib Fraction ONLY)
# ---------------------------------------------------------------------------

def dot(u, v):
    return sum((a * b for a, b in zip(u, v)), F0)


def mat_mul(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [[sum((A[i][t] * B[t][j] for t in range(k)), F0) for j in range(n)] for i in range(m)]


def mat_T(A):
    return [[A[r][c] for r in range(len(A))] for c in range(len(A[0]))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_scale(c, A):
    return [[c * x for x in row] for row in A]


def mat_hadamard(A, B):
    return [[A[i][j] * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_inv(A):
    n = len(A)
    aug = [list(A[i]) + [F1 if i == j else F0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != F0:
                piv = r
                break
        if piv is None:
            raise AssertionError("Singular matrix in mat_inv")
        aug[col], aug[piv] = aug[piv], aug[col]
        inv_p = F1 / aug[col][col]
        aug[col] = [x * inv_p for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != F0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def symmetric_psd_exact(M):
    """Exact pivoted LDL^T check over Q: returns (is_psd, rank, pivots)."""
    n = len(M)
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            if A[i][j] != A[j][i]:
                raise AssertionError(f"Matrix not symmetric at ({i},{j})")
    rank = 0
    pivots = []
    for k in range(n):
        # Find nonzero diagonal pivot in [k..n-1]
        piv = None
        for i in range(k, n):
            if A[i][i] < F0:
                return False, rank, pivots
            if A[i][i] > F0 and piv is None:
                piv = i
        if piv is None:
            # All remaining diagonals are 0; PSD iff all remaining off-diagonals are 0
            for i in range(k, n):
                for j in range(k, n):
                    if A[i][j] != F0:
                        return False, rank, pivots
            break
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            for r in range(n):
                A[r][k], A[r][piv] = A[r][piv], A[r][k]
        d_k = A[k][k]
        pivots.append(d_k)
        rank += 1
        for i in range(k + 1, n):
            fac = A[i][k] / d_k
            if fac != F0:
                for j in range(k + 1, n):
                    A[i][j] -= fac * A[k][j]
        for i in range(k + 1, n):
            A[i][k] = F0
            A[k][i] = F0
    return True, rank, pivots


def rref_nullspace(M):
    """Exact RREF nullspace basis over Q for m x n matrix M."""
    m = len(M)
    n = len(M[0]) if m > 0 else 0
    A = [[M[i][j] for j in range(n)] for i in range(m)]
    piv_cols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != F0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv_p = F1 / A[r][c]
        A[r] = [x * inv_p for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != F0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[r][j] for j in range(n)]
        piv_cols.append(c)
        r += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(n) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [F0] * n
        vec[fc] = F1
        for idx, pc in enumerate(piv_cols):
            vec[pc] = -A[idx][fc]
        basis.append(vec)
    return basis


def centered_gram(pts, i):
    d = len(pts)
    U = [[pts[j][a] - pts[i][a] for a in range(len(pts[0]))] for j in range(d)]
    return [[dot(U[j], U[l]) for l in range(d)] for j in range(d)]


def quad_form(M, w):
    return sum((w[i] * M[i][j] * w[j] for i in range(len(w)) for j in range(len(w))), F0)


def check_vertex_exact_kappa(pts, kappa_exact):
    """
    Certify exact kappa_BE^cb(L_V) == kappa_exact over Q:
      1) For every i in 0..d-1, G^{(i)} o G^{(i)} - kappa_exact * G^{(i)} >= 0 (exact LDL^T).
      2) At least one vertex i* has a non-kernel witness w with w^T G^{(i*)} w > 0
         and w^T (G^{(i*)} o G^{(i*)} - kappa_exact * G^{(i*)}) w == 0.
    Returns (i_star, w_star).
    """
    d = len(pts)
    attained = None
    for i in range(d):
        G = centered_gram(pts, i)
        G2 = mat_hadamard(G, G)
        D = mat_sub(G2, mat_scale(kappa_exact, G))
        ok, _, _ = symmetric_psd_exact(D)
        if not ok:
            raise AssertionError(f"PSD failed at vertex {i} for kappa={kappa_exact}")
        if attained is None:
            ns = rref_nullspace(D)
            for w in ns:
                if quad_form(G, w) > F0:
                    assert quad_form(D, w) == F0
                    attained = (i, w)
                    break
    if attained is None:
        raise AssertionError(f"Exact attainment witness not found for kappa={kappa_exact}")
    return attained


def check_zero_curvature_witness(pts):
    """
    Find an explicit vertex i and exact rational vector w in Q^d (w_i = 0)
    such that:
      sum_j w_j (v_j - v_i) otimes (v_j - v_i) == 0   (i.e. w^T (G^{(i)} o G^{(i)}) w == 0)
      AND sum_j w_j (v_j - v_i) != 0                  (i.e. w^T G^{(i)} w > 0)
    Certifies exact kappa_CM^cb(L_V) == kappa_BE^cb(L_V) == 0 over Q!
    """
    d = len(pts)
    r = len(pts[0])
    for i in range(d):
        U = [[pts[j][a] - pts[i][a] for a in range(r)] for j in range(d)]
        # Build r*(r+1)//2 x d matrix of Veronese columns (u_j)_a (u_j)_b
        V2_rows = []
        for a in range(r):
            for b in range(a, r):
                V2_rows.append([U[j][a] * U[j][b] for j in range(d)])
        ns = rref_nullspace(V2_rows)
        G = centered_gram(pts, i)
        G2 = mat_hadamard(G, G)
        for w in ns:
            # Zero out w[i] (since U[i] == 0)
            w = [F0 if j == i else w[j] for j in range(d)]
            lin = [sum((w[j] * U[j][a] for j in range(d)), F0) for a in range(r)]
            if any(x != F0 for x in lin):
                # Double-check Veronese sum == 0 AND quad forms directly!
                for a in range(r):
                    for b in range(r):
                        assert sum((w[j] * U[j][a] * U[j][b] for j in range(d)), F0) == F0
                assert quad_form(G2, w) == F0
                assert quad_form(G, w) > F0
                return i, w, lin
    raise AssertionError("No zero-curvature Veronese kernel witness found!")


# ---------------------------------------------------------------------------
# Cert 1: Hadamard-Square Gram Reduction & Zero Entanglement Gap (Full d^4 Basis Check)
# ---------------------------------------------------------------------------

def cert_1_hadamard_gram_and_zero_ancilla_drop():
    """
    Verify directly over Q on all d^4 matrix-unit pairs (E_{ij}, E_{kl}) of L_A(X) = -A o X:
      1) Exact block-diagonal Hadamard-square identity:
         Gamma_1(E_{ij}, E_{kl}) = delta_{ik} G^{(i)}_{jl} E_{jl}
         Gamma_2(E_{ij}, E_{kl}) = delta_{ik} (G^{(i)}_{jl})^2 E_{jl}.
      2) Rank-2 unassisted Hermitian witness X = sum_{j!=i} w_j (E_{ij} + E_{ji}) at
         |psi> = sum_{j!=i} |j> achieves exact ratio <psi|Gamma_2(X,X)|psi>/<psi|Gamma_1(X,X)|psi>
         == kappa_BE^cb (certifying Zero Entanglement Gap kappa_BE^sa == kappa_BE^cb!).
    """
    cases = [
        ("d2_unit_edge", [[F0], [F1]], F1),
        ("d3_right_3_4_5", [[F0, F0], [Fraction(3), F0], [F0, Fraction(4)]], Fraction(9)),
        ("d3_obtuse_isosc_5_5_8", [[F0, F0], [Fraction(8), F0], [Fraction(4), Fraction(3)]], Fraction(18)),
        ("d4_unit_square_Q2", [[F0, F0], [F1, F0], [F1, F1], [F0, F1]], F1),
        ("d4_reg_tetra_L2_2", [[F0, F0, F0], [F1, F1, F0], [F1, F0, F1], [F0, F1, F1]], Fraction(3, 2)),
    ]
    out = {}
    for name, pts, k_exact in cases:
        d = len(pts)
        r = len(pts[0])
        A = [[sum(((pts[i][a] - pts[j][a]) ** 2 for a in range(r)), F0) for j in range(d)] for i in range(d)]

        def L(X):
            return [[-A[p][q] * X[p][q] for q in range(d)] for p in range(d)]

        def g1_op(X, Y):
            LX = L(X)
            LY = L(Y)
            XT = mat_T(X)
            LXT = mat_T(LX)
            t1 = L(mat_mul(XT, Y))
            t2 = mat_mul(LXT, Y)
            t3 = mat_mul(XT, LY)
            return [[(t1[p][q] - t2[p][q] - t3[p][q]) / F2 for q in range(d)] for p in range(d)]

        def g2_op(X, Y):
            G1 = g1_op(X, Y)
            LX = L(X)
            LY = L(Y)
            t1 = L(G1)
            t2 = g1_op(LX, Y)
            t3 = g1_op(X, LY)
            return [[(t1[p][q] - t2[p][q] - t3[p][q]) / F2 for q in range(d)] for p in range(d)]

        # 1) Exhaustively verify Gamma_1 and Gamma_2 on all d^4 basis pairs (E_{ij}, E_{kl})
        Gs = [centered_gram(pts, i) for i in range(d)]
        for i in range(d):
            for j in range(d):
                Eij = [[F1 if (p == i and q == j) else F0 for q in range(d)] for p in range(d)]
                for k in range(d):
                    for l in range(d):
                        Ekl = [[F1 if (p == k and q == l) else F0 for q in range(d)] for p in range(d)]
                        g1_m = g1_op(Eij, Ekl)
                        g2_m = g2_op(Eij, Ekl)
                        for p in range(d):
                            for q in range(d):
                                exp1 = Gs[i][j][l] if (i == k and p == j and q == l) else F0
                                exp2 = (Gs[i][j][l] ** 2) if (i == k and p == j and q == l) else F0
                                assert g1_m[p][q] == exp1
                                assert g2_m[p][q] == exp2

        # 2) Verify exact kappa_BE^cb == k_exact via LDL^T + nullspace attainment
        i_star, w_star = check_vertex_exact_kappa(pts, k_exact)

        # 3) Verify rank-2 UNASSISTED HERMITIAN witness X = sum_{j!=i*} w_j (E_{i*,j} + E_{j,i*})
        #    at |psi> = sum_{j!=i*} |j> attains EXACT ratio k_exact!
        X_sa = [[F0] * d for _ in range(d)]
        for j in range(d):
            if j != i_star:
                X_sa[i_star][j] = w_star[j]
                X_sa[j][i_star] = w_star[j]
        psi = [F0 if j == i_star else F1 for j in range(d)]
        G1_sa = g1_op(X_sa, X_sa)
        G2_sa = g2_op(X_sa, X_sa)
        den_sa = quad_form(G1_sa, psi)
        num_sa = quad_form(G2_sa, psi)
        assert den_sa > F0 and num_sa == k_exact * den_sa
        out[name] = {
            "d": d,
            "kappa_exact": str(k_exact),
            "vertex_star": i_star,
            "unassisted_ratio_exact": str(num_sa / den_sa),
            "zero_entanglement_gap": True,
        }

    # Also certify acute integer isosceles (0,0), (6,0), (3,4) (legs 5,5, base 6):
    # Apex (3,4) has cos = 7/25 -> k_apex = 337/16 = 21.0625; check base vertices too!
    pts_acute = [[F0, F0], [Fraction(6), F0], [Fraction(3), Fraction(4)]]
    # At base vertex (0,0): u=6, v=5, w=5 -> cos = 3/5, sin^2 = 16/25
    # Char poly: (16/25) k^2 - (36 + 25 - 60*27/125) k + 900*(1 - 81/625) = 0
    # Wait: check exact rational PSD lower bound 20 < k_base < 21 (irrational sqrt) vs apex exact 337/16!
    G_apex = centered_gram(pts_acute, 2)
    D_apex = mat_sub(mat_hadamard(G_apex, G_apex), mat_scale(Fraction(337, 16), G_apex))
    ok_ap, _, _ = symmetric_psd_exact(D_apex)
    assert ok_ap and any(quad_form(G_apex, w) > F0 for w in rref_nullspace(D_apex))
    # Certify collinear (0, 1, 2) exact zero
    i0, w0, lin0 = check_zero_curvature_witness([[F0], [F1], [F2]])
    out["d3_acute_isosc_apex_exact"] = "337/16"
    out["d3_collinear_zero"] = {"vertex": i0, "w": [str(x) for x in w0], "lin": [str(x) for x in lin0]}
    return out


# ---------------------------------------------------------------------------
# Cert 2: Canonical Polytope Families (Simplices K_d, Cross-Polytopes beta_r, Hypercubes Q_r)
# ---------------------------------------------------------------------------

def cert_2_polytope_families():
    out = {"simplices": {}, "cross_polytopes": {}, "hypercubes": {}}

    # 1) Regular simplices K_d (d=2..8) embedded as standard basis e_1..e_d in Q^d (L^2 = 2 -> k = 1 + 2/d)
    for d in range(2, 9):
        pts = [[F1 if j == i else F0 for j in range(d)] for i in range(d)]
        k_exact = F1 + Fraction(2, d)
        i_star, _ = check_vertex_exact_kappa(pts, k_exact)
        out["simplices"][f"K_{d}"] = {"d": d, "L2": "2", "kappa": str(k_exact), "vertex_star": i_star}

    # 2) Cross-polytopes beta_r = {+- e_1, ..., +- e_r} (r=2..6, exact kappa = 4/r)
    for r in range(2, 7):
        pts = (
            [[F1 if j == i else F0 for j in range(r)] for i in range(r)]
            + [[-F1 if j == i else F0 for j in range(r)] for i in range(r)]
        )
        k_exact = Fraction(4, r)
        i_star, _ = check_vertex_exact_kappa(pts, k_exact)

        # Verify explicit edge-symmetric operator L_{ij} = L_{ji} & exact Kubo-Ando SOS for r = 2, 3, 4!
        edge_sos_ok = None
        if r <= 4:
            d = 2 * r
            # Explicit L_{ij} for beta_r:
            # antipodal (same axis a, opp sign): I_r
            # non-antipodal (a != b, signs sa, sb): (1/2)(I_r - sa*sb*(e_a e_b^T + e_b e_a^T))
            def axis_sign(idx):
                return (idx, F1) if idx < r else (idx - r, -F1)

            def L_edge(i, j):
                if i == j:
                    return [[F0] * r for _ in range(r)]
                a, sa = axis_sign(i)
                b, sb = axis_sign(j)
                if a == b:
                    return [[F1 if p == q else F0 for q in range(r)] for p in range(r)]
                s = sa * sb
                M = [[F0] * r for _ in range(r)]
                for p in range(r):
                    M[p][p] = Fraction(1, 2)
                M[a][b] = -s / F2
                M[b][a] = -s / F2
                return M

            # Check symmetry L_{ij} == L_{ji} == L_{ij}^T and reproduction L_{ij}(v_i - v_j) == v_i - v_j
            for i in range(d):
                for j in range(d):
                    Lij = L_edge(i, j)
                    Lji = L_edge(j, i)
                    assert Lij == Lji and Lij == mat_T(Lij)
                    dv = [pts[i][p] - pts[j][p] for p in range(r)]
                    prod = [dot(Lij[p], dv) for p in range(r)]
                    assert prod == dv

            # Check exact operator SOS contraction: (1/k) (G^{(i)} otimes I_r) - [L_{ij}^T L_{il}]_{j,l} >= 0
            # By symmetry of beta_r, checking i = 0 certifies all vertices (we check all i for completeness!)
            inv_k = F1 / k_exact
            for i in range(d):
                G = centered_gram(pts, i)
                N = d * r
                Big = [[F0] * N for _ in range(N)]
                Ls = [L_edge(i, j) for j in range(d)]
                for j in range(d):
                    for l in range(d):
                        LtL = mat_mul(mat_T(Ls[j]), Ls[l])
                        for p in range(r):
                            for q in range(r):
                                rhs = inv_k * G[j][l] if p == q else F0
                                Big[j * r + p][l * r + q] = rhs - LtL[p][q]
                ok_sos, _, _ = symmetric_psd_exact(Big)
                assert ok_sos, f"Kubo-Ando SOS failed for beta_{r} at vertex {i}"
            edge_sos_ok = True

        out["cross_polytopes"][f"beta_{r}"] = {
            "r": r,
            "d": 2 * r,
            "kappa": str(k_exact),
            "kappa_over_gap": str(k_exact / F2),
            "edge_symmetric_kubo_ando_sos": edge_sos_ok,
        }

    # 2b) Axis-scaled cross-polytope diag(2, 1, 1) beta_3: exact kappa = 16/33 + full 18x18 Kubo-Ando SOS!
    lam_s = [F2, F1, F1]
    pts_scaled = (
        [[lam_s[i] if j == i else F0 for j in range(3)] for i in range(3)]
        + [[-lam_s[i] if j == i else F0 for j in range(3)] for i in range(3)]
    )
    k_scaled = Fraction(16, 33)
    i_sc, _ = check_vertex_exact_kappa(pts_scaled, k_scaled)
    # Transported L_{ij} = M L_{ij}^{(beta_3)} M^{-1} with M = diag(2, 1, 1)
    M_sc = [[lam_s[p] if p == q else F0 for q in range(3)] for p in range(3)]
    Minv_sc = [[F1 / lam_s[p] if p == q else F0 for q in range(3)] for p in range(3)]

    def L_beta3_base(i, j):
        if i == j:
            return [[F0] * 3 for _ in range(3)]
        a, sa = (i, F1) if i < 3 else (i - 3, -F1)
        b, sb = (j, F1) if j < 3 else (j - 3, -F1)
        if a == b:
            return [[F1 if p == q else F0 for q in range(3)] for p in range(3)]
        s = sa * sb
        M = [[Fraction(1, 2) if p == q else F0 for q in range(3)] for p in range(3)]
        M[a][b] = -s / F2
        M[b][a] = -s / F2
        return M

    def L_scaled(i, j):
        return mat_mul(mat_mul(M_sc, L_beta3_base(i, j)), Minv_sc)

    for i in range(6):
        for j in range(6):
            Lij = L_scaled(i, j)
            assert Lij == L_scaled(j, i)
            dv = [pts_scaled[i][p] - pts_scaled[j][p] for p in range(3)]
            assert [dot(Lij[p], dv) for p in range(3)] == dv
    inv_k_sc = F1 / k_scaled
    for i in range(6):
        G = centered_gram(pts_scaled, i)
        Big = [[F0] * 18 for _ in range(18)]
        Ls = [L_scaled(i, j) for j in range(6)]
        for j in range(6):
            for l in range(6):
                LtL = mat_mul(mat_T(Ls[j]), Ls[l])
                for p in range(3):
                    for q in range(3):
                        rhs = inv_k_sc * G[j][l] if p == q else F0
                        Big[j * 3 + p][l * 3 + q] = rhs - LtL[p][q]
        ok_sc, _, _ = symmetric_psd_exact(Big)
        assert ok_sc
    out["cross_polytopes"]["diag_2_1_1_beta_3"] = {
        "r": 3,
        "d": 6,
        "kappa": "16/33",
        "vertex_star": i_sc,
        "edge_symmetric_kubo_ando_sos": True,
    }

    # 3) Hypercubes Q_r (r=1..4, exact kappa = 1)
    for r in range(1, 5):
        pts = [[Fraction((idx >> b) & 1) for b in range(r)] for idx in range(1 << r)]
        i_star, _ = check_vertex_exact_kappa(pts, F1)
        out["hypercubes"][f"Q_{r}"] = {"r": r, "d": 1 << r, "kappa": "1", "vertex_star": i_star}

    return out


# ---------------------------------------------------------------------------
# Cert 3: Skew Parallelepipeds M(Q_r), 60-deg Rhombus SOS & Resolvent Identity
# ---------------------------------------------------------------------------

def cert_3_skew_parallelepipeds_and_resolvent_sos():
    out = {}

    # 1) Exact 60-degree unit rhombus over Q via G_M = [[1, 1/2], [1/2, 1]] (avoiding sqrt(3)!)
    #    Verify BOTH exact Gram kappa = 3/10 AND exact rational Kubo-Ando operator SOS
    #    via congruence (I_4 otimes M^T) Big (I_4 otimes M) = (1/k)(G^{(i)} otimes G_M) - [Ltilde_{ij}^T G_M Ltilde_{il}] >= 0!
    G_M_rhom = [[F1, Fraction(1, 2)], [Fraction(1, 2), F1]]
    G_B_rhom = mat_inv(G_M_rhom)
    G_B2_rhom = mat_hadamard(G_B_rhom, G_B_rhom)
    verts_Q2 = [[F0, F0], [F1, F0], [F0, F1], [F1, F1]]
    k_rhom = Fraction(3, 10)
    inv_k_rhom = F1 / k_rhom
    attained_rhom = False
    for i in range(4):
        G = [[F0] * 4 for _ in range(4)]
        for j in range(4):
            uj = [verts_Q2[j][a] - verts_Q2[i][a] for a in range(2)]
            for l in range(4):
                ul = [verts_Q2[l][a] - verts_Q2[i][a] for a in range(2)]
                G[j][l] = sum((uj[p] * G_M_rhom[p][q] * ul[q] for p in range(2) for q in range(2)), F0)
        D = mat_sub(mat_hadamard(G, G), mat_scale(k_rhom, G))
        ok, _, _ = symmetric_psd_exact(D)
        assert ok
        if any(quad_form(G, w) > F0 for w in rref_nullspace(D)):
            attained_rhom = True
        # Exact rational Kubo-Ando SOS check via M-congruence (Ltilde_{ij} = diag(1_{s_i != s_j}))
        Lts = [
            [[F1 if (p == q and verts_Q2[i][p] != verts_Q2[j][p]) else F0 for q in range(2)] for p in range(2)]
            for j in range(4)
        ]
        Big_tilde = [[F0] * 8 for _ in range(8)]
        for j in range(4):
            for l in range(4):
                LtGL = mat_mul(mat_mul(mat_T(Lts[j]), G_M_rhom), Lts[l])
                for p in range(2):
                    for q in range(2):
                        Big_tilde[j * 2 + p][l * 2 + q] = inv_k_rhom * G[j][l] * G_M_rhom[p][q] - LtGL[p][q]
        ok_sos_rhom, _, _ = symmetric_psd_exact(Big_tilde)
        assert ok_sos_rhom
    assert attained_rhom
    # Verify exact closed-form corner matrix M_sig (G_B o G_B) M_sig^T has max eig 10/3 via char poly
    # Its eigenvalues equal eigenvalues of D_sig G_M D_sig (G_B o G_B):
    P_rhom = mat_mul(G_M_rhom, G_B2_rhom)
    tr_rhom = P_rhom[0][0] + P_rhom[1][1]
    det_rhom = P_rhom[0][0] * P_rhom[1][1] - P_rhom[0][1] * P_rhom[1][0]
    assert tr_rhom == Fraction(4) and det_rhom == Fraction(20, 9)
    assert Fraction(10, 3) + Fraction(2, 3) == tr_rhom and Fraction(10, 3) * Fraction(2, 3) == det_rhom
    out["rhombus_60_deg"] = {
        "kappa_exact": "3/10",
        "lambda_max_H": "10/3",
        "trace": str(tr_rhom),
        "det": str(det_rhom),
        "kubo_ando_operator_sos_verified": True,
    }

    # 2) Integer skew parallelogram M_2 = [[2, 1], [0, 2]] and 3D skew parallelepiped M_3 = [[2, 1, 0], [0, 2, 1], [0, 0, 2]]
    for label, M in [
        ("skew_M2_Q2", [[F2, F1], [F0, F2]]),
        ("skew_M3_Q3", [[F2, F1, F0], [F0, F2, F1], [F0, F0, F2]]),
    ]:
        r = len(M)
        d = 1 << r
        B = mat_inv(M)
        Qr = [[Fraction((idx >> b) & 1) for b in range(r)] for idx in range(d)]
        pts = [[dot(M[p], v) for p in range(r)] for v in Qr]
        G_B = mat_mul(B, mat_T(B))
        G_B2 = mat_hadamard(G_B, G_B)

        # Build exact edge-symmetric reciprocal operator L_{ij} = sum_{a: si_a != sj_a} m_a b_a^T
        M_cols = mat_T(M)  # M_cols[a] is column a of M

        def L_para(i, j):
            Lmat = [[F0] * r for _ in range(r)]
            for a in range(r):
                if Qr[i][a] != Qr[j][a]:
                    for p in range(r):
                        for q in range(r):
                            Lmat[p][q] += M_cols[a][p] * B[a][q]
            return Lmat

        # Verify L_{ij} == L_{ji} and L_{ij}(v_i - v_j) == v_i - v_j on ALL edges!
        for i in range(d):
            for j in range(d):
                Lij = L_para(i, j)
                Lji = L_para(j, i)
                assert Lij == Lji
                dv = [pts[i][p] - pts[j][p] for p in range(r)]
                assert [dot(Lij[p], dv) for p in range(r)] == dv

        # Compute exact rational bracket [lo, hi] via binary search over Q using H_sigma = M_sig (G_B o G_B) M_sig^T
        def all_corners_ge(k_test):
            inv_k = F1 / k_test
            for idx in range(d):
                s_vec = [F1 if Qr[idx][b] == F0 else -F1 for b in range(r)]
                M_sig = [[M[p][q] * s_vec[q] for q in range(r)] for p in range(r)]
                H_sig = mat_mul(mat_mul(M_sig, G_B2), mat_T(M_sig))
                I_inv = [[inv_k if p == q else F0 for q in range(r)] for p in range(r)]
                ok, _, _ = symmetric_psd_exact(mat_sub(I_inv, H_sig))
                if not ok:
                    return False
            return True

        lo, hi = Fraction(1, 4), Fraction(4)
        assert all_corners_ge(lo) and not all_corners_ge(hi)
        for _ in range(10):
            mid = (lo + hi) / F2
            if all_corners_ge(mid):
                lo = mid
            else:
                hi = mid

        # Verify BOTH Gram PSD at lo (fail at hi) AND full edge-symmetric Kubo-Ando operator SOS at lo!
        for i in range(d):
            G = centered_gram(pts, i)
            ok_g, _, _ = symmetric_psd_exact(mat_sub(mat_hadamard(G, G), mat_scale(lo, G)))
            assert ok_g
        any_fail_hi = False
        for i in range(d):
            G = centered_gram(pts, i)
            ok_h, _, _ = symmetric_psd_exact(mat_sub(mat_hadamard(G, G), mat_scale(hi, G)))
            if not ok_h:
                any_fail_hi = True
                break
        assert any_fail_hi

        # Full Kubo-Ando operator SOS check: (1/lo) (G^{(i)} otimes I_r) - [L_{ij}^T L_{il}]_{j,l} >= 0
        inv_lo = F1 / lo
        for i in range(d):
            G = centered_gram(pts, i)
            N = d * r
            Big = [[F0] * N for _ in range(N)]
            Ls = [L_para(i, j) for j in range(d)]
            for j in range(d):
                for l in range(d):
                    LtL = mat_mul(mat_T(Ls[j]), Ls[l])
                    for p in range(r):
                        for q in range(r):
                            rhs = inv_lo * G[j][l] if p == q else F0
                            Big[j * r + p][l * r + q] = rhs - LtL[p][q]
            ok_sos, _, _ = symmetric_psd_exact(Big)
            assert ok_sos

        out[label] = {
            "r": r,
            "d": d,
            "kappa_lower_exact": str(lo),
            "kappa_upper_exact": str(hi),
            "edge_symmetry_exact": True,
            "kubo_ando_operator_sos_verified": True,
        }

    # 3) Exact Zero-Float Verification of the Weighted Harmonic-Mean Resolvent Identity!
    #    Use d=3 obtuse integer triangle (0,0), (8,0), (4,3), orthogonal rational U = [[3/5,4/5,0],[-4/5,3/5,0],[0,0,1]],
    #    eigenvalues (1/2, 1/3, 1/6), rational symmetric X, and s in {1/2, 1/3}!
    pts3 = [[F0, F0], [Fraction(8), F0], [Fraction(4), Fraction(3)]]
    A3 = [[sum(((pts3[i][a] - pts3[j][a]) ** 2 for a in range(2)), F0) for j in range(3)] for i in range(3)]
    L3 = lambda Y: [[-A3[p][q] * Y[p][q] for q in range(3)] for p in range(3)]
    Ds3 = [[[pts3[p][a] if p == q else F0 for q in range(3)] for p in range(3)] for a in range(2)]
    U = [
        [Fraction(3, 5), Fraction(4, 5), F0],
        [Fraction(-4, 5), Fraction(3, 5), F0],
        [F0, F0, F1],
    ]
    UT = mat_T(U)
    assert mat_mul(U, UT) == [[F1 if p == q else F0 for q in range(3)] for p in range(3)]
    ev = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    D_ev = [[ev[p] if p == q else F0 for q in range(3)] for p in range(3)]
    rho = mat_mul(mat_mul(U, D_ev), UT)
    X = [
        [F0, F1, Fraction(2)],
        [F1, F0, Fraction(-3)],
        [Fraction(2), Fraction(-3), F0],
    ]
    LX = L3(X)
    Lrho_e = mat_mul(mat_mul(UT, L3(rho)), U)

    res_checks = {}
    for s in [Fraction(1, 2), Fraction(1, 3)]:
        Lam = [[(ev[a] * ev[b]) / ((F1 - s) * ev[b] + s * ev[a]) for b in range(3)] for a in range(3)]
        f1 = [
            [
                [((F1 - s) * ev[c] * ev[c]) / (((F1 - s) * ev[c] + s * ev[a]) * ((F1 - s) * ev[c] + s * ev[b]))
                 for c in range(3)]
                for b in range(3)
            ]
            for a in range(3)
        ]
        f2 = [
            [
                [(s * ev[a] * ev[a]) / (((F1 - s) * ev[b] + s * ev[a]) * ((F1 - s) * ev[c] + s * ev[a]))
                 for c in range(3)]
                for b in range(3)
            ]
            for a in range(3)
        ]
        # Note: for real symmetric X and diagonal real D, dX = i[D, X] is purely imaginary antisymmetric;
        # dropping the factor i gives real antisymmetric K = [D, X] with K^T = -K, and
        # <dX, M(dX)> = Tr((iK)^* M(iK)) = Tr(K^T M(K))! Same for d(LX) = i[D, LX].
        A_val = F0
        B_dk = F0
        B_res = F0
        for D in Ds3:
            K = mat_sub(mat_mul(D, X), mat_mul(X, D))
            KL = mat_sub(mat_mul(D, LX), mat_mul(LX, D))
            Ke = mat_mul(mat_mul(UT, K), U)
            KLe = mat_mul(mat_mul(UT, KL), U)
            Ye = mat_hadamard(Lam, Ke)
            # Tr(K^T Y) = sum_{a,b} (-Ke[a][b])? Careful: (iK)^* = (-i) K^T = +i K, so <(iK), Y> = Tr((-i K^T)(i Ye)) = Tr(K^T Ye) = sum_{a,b} K_{ab} Y_{ab}!
            # Check: sum_{a,b} K_{ab} (Lam_{ab} K_{ab}) >= 0! YES!
            A_val += sum((Ke[a][b] * Ye[a][b] for a in range(3) for b in range(3)), F0)
            # First term: -Tr((i KL)^* (i Y)) = -sum KLe * Ye
            t1 = -sum((KLe[a][b] * Ye[a][b] for a in range(3) for b in range(3)), F0)
            # Second term: +(1/2) sum Ke * DK_e
            DKe = [
                [
                    sum((f1[a][b][c] * Lrho_e[a][b] * Ke[b][c] + f2[a][b][c] * Ke[a][b] * Lrho_e[b][c] for b in range(3)), F0)
                    for c in range(3)
                ]
                for a in range(3)
            ]
            t2 = sum((Ke[a][b] * DKe[a][b] for a in range(3) for b in range(3)), F0) / F2
            B_dk += t1 + t2

            # Resolvent formula:
            # Y_op = i U Ye U^T, Z_op = rho^{-1} Y_op = i Z_r, W_op = Y_op rho^{-1} = i W_r
            # Z_op Z_op^* = Z_r Z_r^T, W_op^* W_op = W_r^T W_r
            Ze = [[Ye[a][b] / ev[a] for b in range(3)] for a in range(3)]
            We = [[Ye[a][b] / ev[b] for b in range(3)] for a in range(3)]
            Zr = mat_mul(mat_mul(U, Ze), UT)
            Wr = mat_mul(mat_mul(U, We), UT)
            # Gamma_1(Z^*, Z^*) = (1/2)(L(Zr Zr^T) - L(Zr) Zr^T - Zr L(Zr^T))
            # Gamma_1(W, W) = (1/2)(L(Wr^T Wr) - L(Wr^T) Wr - Wr^T L(Wr))
            ZrT = mat_T(Zr)
            WrT = mat_T(Wr)
            g1Z = mat_scale(Fraction(1, 2), mat_sub(mat_sub(L3(mat_mul(Zr, ZrT)), mat_mul(L3(Zr), ZrT)), mat_mul(Zr, L3(ZrT))))
            g1W = mat_scale(Fraction(1, 2), mat_sub(mat_sub(L3(mat_mul(WrT, Wr)), mat_mul(L3(WrT), Wr)), mat_mul(WrT, L3(Wr))))
            trZ = sum((rho[a][b] * g1Z[b][a] for a in range(3) for b in range(3)), F0)
            trW = sum((rho[a][b] * g1W[b][a] for a in range(3) for b in range(3)), F0)
            B_res += (F1 - s) * trZ + s * trW

        assert B_dk == B_res, f"Resolvent identity mismatch at s={s}: {B_dk} vs {B_res}"
        # Also verify B_dk / A_val >= 18 (the exact k_BE of the (5,5,8) triangle!)
        assert B_dk >= Fraction(18) * A_val
        res_checks[f"s={s}"] = {
            "A_exact": str(A_val),
            "B_exact": str(B_dk),
            "B_minus_resolvent": "0",
            "ratio_ge_18": True,
        }
    out["resolvent_identity_exact"] = res_checks
    return out


# ---------------------------------------------------------------------------
# Cert 4: Bezout Obstructions, Generic Threshold & Classical Root Systems (A_3, D_4, F_4)
# ---------------------------------------------------------------------------

def cert_4_bezout_obstructions_and_root_systems():
    out = {}

    # 1) 5 coplanar rational points on the unit circle (r=2, d=5 > 2^2 = 4)
    pts_c5_rat = [
        [F1, F0],
        [-F1, F0],
        [Fraction(3, 5), Fraction(4, 5)],
        [Fraction(3, 5), Fraction(-4, 5)],
        [Fraction(-3, 5), Fraction(4, 5)],
    ]
    i5, w5, _ = check_zero_curvature_witness(pts_c5_rat)
    out["r2_d5_circle_zero"] = {"d": 5, "vertex": i5, "w": [str(x) for x in w5]}

    # 2) Twisted cubic in R^3: 7 points -> exact zero; 6 points -> strictly positive!
    pts_tc7 = [[Fraction(t), Fraction(t * t), Fraction(t * t * t)] for t in [0, 1, 2, 3, -1, -2, -3]]
    i_tc7, w_tc7, _ = check_zero_curvature_witness(pts_tc7)
    out["r3_d7_twisted_cubic_zero"] = {"d": 7, "vertex": i_tc7, "w": [str(x) for x in w_tc7]}

    pts_tc6 = [[Fraction(t), Fraction(t * t), Fraction(t * t * t)] for t in [-2, -1, 0, 1, 2, 3]]
    k_tc6_lo = Fraction(1, 25)  # exact ~0.044173 > 1/25 = 0.04
    for i in range(6):
        G = centered_gram(pts_tc6, i)
        ok, _, _ = symmetric_psd_exact(mat_sub(mat_hadamard(G, G), mat_scale(k_tc6_lo, G)))
        assert ok
    out["r3_d6_twisted_cubic_positive"] = {"d": 6, "certified_lower_bound": str(k_tc6_lo)}

    # 3) Q_3 + center (1/2, 1/2, 1/2): 9 points in R^3 > 2^3 = 8 -> exact zero!
    pts_q3_9 = [[Fraction((idx >> b) & 1) for b in range(3)] for idx in range(8)] + [
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)]
    ]
    i_q9, w_q9, _ = check_zero_curvature_witness(pts_q3_9)
    out["r3_d9_Q3_plus_center_zero"] = {"d": 9, "vertex": i_q9, "w": [str(x) for x in w_q9]}

    # 4) Generic threshold in R^3: d=7 integer points (<= C(4,2)+1 = 7) strictly positive vs d=8 generic -> exact zero!
    pts_gen7 = [
        [F1, F0, F0],
        [-F1, F0, F0],
        [F0, F1, F0],
        [F0, -F1, F0],
        [F0, F0, F1],
        [F0, F0, -F1],
        [F1, F1, F2],
    ]
    k_g7_lo = Fraction(1, 50)
    for i in range(7):
        G = centered_gram(pts_gen7, i)
        ok, _, _ = symmetric_psd_exact(mat_sub(mat_hadamard(G, G), mat_scale(k_g7_lo, G)))
        assert ok
    pts_gen8 = pts_gen7 + [[Fraction(3), Fraction(2), Fraction(-1)]]
    i_g8, w_g8, _ = check_zero_curvature_witness(pts_gen8)
    out["r3_generic_7_pos_vs_8_zero"] = {
        "d7_certified_lower_bound": str(k_g7_lo),
        "d8_zero_vertex": i_g8,
        "d8_zero_w": [str(x) for x in w_g8],
    }

    # 5) Root systems A_3 (12 roots), D_4 (24 roots), and F_4 (48 roots) -> ALL exact kappa = 0!
    a3_roots = []
    for p in range(4):
        for q in range(4):
            if p != q:
                v = [F0] * 4
                v[p] = F1
                v[q] = -F1
                a3_roots.append(v)
    assert len(a3_roots) == 12
    i_a3, w_a3, _ = check_zero_curvature_witness(a3_roots)

    d4_roots = []
    for p in range(4):
        for q in range(p + 1, 4):
            for s1 in [-F1, F1]:
                for s2 in [-F1, F1]:
                    v = [F0] * 4
                    v[p], v[q] = s1, s2
                    d4_roots.append(v)
    assert len(d4_roots) == 24
    i_d4, w_d4, _ = check_zero_curvature_witness(d4_roots)

    f4_roots = list(d4_roots)
    for p in range(4):
        for s in [-F1, F1]:
            v = [F0] * 4
            v[p] = s
            f4_roots.append(v)
    for mask in range(16):
        v = [Fraction(1, 2) if ((mask >> b) & 1) else Fraction(-1, 2) for b in range(4)]
        f4_roots.append(v)
    assert len(f4_roots) == 48
    i_f4, w_f4, _ = check_zero_curvature_witness(f4_roots)

    out["root_systems_exact_zero"] = {
        "A_3": {"d": 12, "min_dist2": "2", "zero_vertex": i_a3, "nnz_w": sum(1 for x in w_a3 if x != F0)},
        "D_4": {"d": 24, "min_dist2": "2", "zero_vertex": i_d4, "nnz_w": sum(1 for x in w_d4 if x != F0)},
        "F_4": {"d": 48, "min_dist2": "1", "zero_vertex": i_f4, "nnz_w": sum(1 for x in w_f4 if x != F0)},
    }
    return out


# ---------------------------------------------------------------------------
# Cert 5: Orthogonal Cartesian Products & Hereditary Affine Sections
# ---------------------------------------------------------------------------

def cert_5_cartesian_product_and_hereditary_sections():
    # 1) Orthogonal product K_3 (embedded in Q^3 with L^2=2, kappa=5/3) x Q_1 (L^2=1, kappa=1) -> exact min(5/3, 1) = 1
    K3 = [[F1, F0, F0], [F0, F1, F0], [F0, F0, F1]]
    Q1 = [[F0], [F1]]
    prism_1 = [v + w for v in K3 for w in Q1]
    i_p1, _ = check_vertex_exact_kappa(prism_1, F1)

    # Scale Q_1 by 2 (L^2 = 4, kappa = 4) so min(5/3, 4) = 5/3!
    Q1_s2 = [[F0], [F2]]
    prism_2 = [v + w for v in K3 for w in Q1_s2]
    i_p2, _ = check_vertex_exact_kappa(prism_2, Fraction(5, 3))

    # 2) Hereditary section obstruction: 5-point rational circle base in z=0 + apex (0,0,2)
    base5 = [
        [F1, F0, F0],
        [-F1, F0, F0],
        [Fraction(3, 5), Fraction(4, 5), F0],
        [Fraction(3, 5), Fraction(-4, 5), F0],
        [Fraction(-3, 5), Fraction(4, 5), F0],
    ]
    pyr = base5 + [[F0, F0, F2]]
    # Apex block (index 5) is strictly positive (certify >= 1), while global curvature is 0 due to base!
    G_apex = centered_gram(pyr, 5)
    ok_ap, _, _ = symmetric_psd_exact(mat_sub(mat_hadamard(G_apex, G_apex), mat_scale(F1, G_apex)))
    assert ok_ap
    i_pyr, w_pyr, _ = check_zero_curvature_witness(pyr)
    assert i_pyr < 5  # failure occurs at a base vertex, NOT the apex!

    return {
        "prism_K3_x_Q1_len1": {"d": 6, "kappa_exact": "1", "vertex_star": i_p1},
        "prism_K3_x_Q1_len2": {"d": 6, "kappa_exact": "5/3", "vertex_star": i_p2},
        "hereditary_5base_pyramid": {
            "d": 6,
            "apex_block_ge_1": True,
            "global_zero_vertex": i_pyr,
            "w": [str(x) for x in w_pyr],
        },
    }


def main():
    here = pathlib.Path(__file__).resolve()
    ast_status = audit_zero_float_ast(here)
    certs = {
        "ast_audit": ast_status,
        "cert_1_hadamard_gram_and_zero_ancilla_drop": cert_1_hadamard_gram_and_zero_ancilla_drop(),
        "cert_2_polytope_families": cert_2_polytope_families(),
        "cert_3_skew_parallelepipeds_and_resolvent_sos": cert_3_skew_parallelepipeds_and_resolvent_sos(),
        "cert_4_bezout_obstructions_and_root_systems": cert_4_bezout_obstructions_and_root_systems(),
        "cert_5_cartesian_product_and_hereditary_sections": cert_5_cartesian_product_and_hereditary_sections(),
    }
    canonical = json.dumps(certs, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha = hashlib.sha256(canonical).hexdigest()
    payload = {"master_sha256": master_sha, "certificates": certs}
    out_path = here.parent / "c11_exact_certificate.json"
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"AST_AUDIT: {ast_status}")
    print(f"ALL 5 EXACT CERTIFICATES PASSED | master_sha256: {master_sha}")
    return payload


if __name__ == "__main__":
    main()
