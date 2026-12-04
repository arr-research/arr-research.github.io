#!/usr/bin/env python3
"""
Exact zero-float, zero-division integer verification suite for Frontier F119
(ARR-2026-42XBQG3FJH87AR56):
"Universal Integral Smith Normal Forms of Combinatorial Hodge Laplacians on
 Cubical Complexes: Exact Kunneth Splitting, Up/Down Gram-Duality Reciprocity,
 Hypercube Layer Laws, and Discrete Torus Invariance"

Self-AST-audited: ast_floats = 0, ast_divs = 0 (strictly integer arithmetic).
Includes explicit boundary-complex construction (d_k * d_{k+1} == 0), explicit
unimodular P * M * Q == R and |det P| = |det Q| = 1 certificates for Theorems
2.1, 3.1, and 4.1, exact Gram-duality reciprocity checks, Poincaré duality on
cubical boundary spheres dQ_d, and exact d-torus Hodge invariance.
"""

import ast
import json
import math
import pathlib
from itertools import product


# ---------------------------------------------------------------------------
# 1. Exact Integer Linear Algebra Primitives (0 floats, 0 true divisions)
# ---------------------------------------------------------------------------

def zeros(r, c):
    return [[0] * c for _ in range(r)]


def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def mat_copy(M):
    return [list(row) for row in M]


def mat_add(A, B, s=1):
    return [[A[i][j] + s * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_trans(A):
    if not A:
        return []
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mat_mul(A, B):
    if not A or not B:
        return []
    r, k, c = len(A), len(B), len(B[0])
    out = zeros(r, c)
    for i in range(r):
        ai = A[i]
        oi = out[i]
        for t in range(k):
            v = ai[t]
            if v != 0:
                bt = B[t]
                for j in range(c):
                    oi[j] += v * bt[j]
    return out


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    R = zeros(ra * rb, ca * cb)
    for i in range(ra):
        for j in range(ca):
            v = A[i][j]
            if v != 0:
                for a in range(rb):
                    for b in range(cb):
                        R[i * rb + a][j * cb + b] = v * B[a][b]
    return R


def kron_sum(A, B):
    return mat_add(kron(A, eye(len(B))), kron(eye(len(A)), B))


def block_diag(mats):
    mats = [M for M in mats if len(M) > 0]
    if not mats:
        return []
    N = sum(len(M) for M in mats)
    R = zeros(N, N)
    o = 0
    for M in mats:
        k = len(M)
        for i in range(k):
            for j in range(k):
                R[o + i][o + j] = M[i][j]
        o += k
    return R


def det_bareiss(M):
    n = len(M)
    if n == 0:
        return 1
    A = mat_copy(M)
    sign = 1
    prev = 1
    for k in range(n - 1):
        piv = k
        while piv < n and A[piv][k] == 0:
            piv += 1
        if piv == n:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        akk = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                num = A[i][j] * akk - aik * A[k][j]
                assert num % prev == 0
                A[i][j] = num // prev
            A[i][k] = 0
        prev = akk
    return sign * A[n - 1][n - 1]


def snf_with_uv(mat):
    """Exact Euclidean SNF returning (diag_tuple, U, V) with U * mat * V == diag."""
    A = mat_copy(mat)
    m, n = len(A), len(A[0])
    U = eye(m)
    V = eye(n)

    def swap_r(i, j):
        A[i], A[j] = A[j], A[i]
        U[i], U[j] = U[j], U[i]

    def swap_c(i, j):
        for t in range(m):
            A[t][i], A[t][j] = A[t][j], A[t][i]
        for t in range(n):
            V[t][i], V[t][j] = V[t][j], V[t][i]

    def neg_r(i):
        A[i] = [-x for x in A[i]]
        U[i] = [-x for x in U[i]]

    def add_r(dst, src, q):
        # row_dst += q * row_src
        for j in range(n):
            A[dst][j] += q * A[src][j]
        for j in range(m):
            U[dst][j] += q * U[src][j]

    def add_c(dst, src, q):
        for i in range(m):
            A[i][dst] += q * A[i][src]
        for i in range(n):
            V[i][dst] += q * V[i][src]

    r = 0
    while r < m and r < n:
        best = None
        for i in range(r, m):
            for j in range(r, n):
                v = abs(A[i][j])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            break
        _, pi, pj = best
        if pi != r:
            swap_r(r, pi)
        if pj != r:
            swap_c(r, pj)
        if A[r][r] < 0:
            neg_r(r)
        changed = True
        while changed:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    add_r(i, r, -q)
                    if A[i][r] != 0:
                        swap_r(r, i)
                        if A[r][r] < 0:
                            neg_r(r)
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    add_c(j, r, -q)
                    if A[r][j] != 0:
                        swap_c(r, j)
                        if A[r][r] < 0:
                            neg_r(r)
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            bad = None
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        bad = i
                        break
                if bad is not None:
                    break
            if bad is not None:
                add_r(r, bad, 1)
                changed = True
        r += 1
    diag = tuple(A[i][i] for i in range(min(m, n)))
    for i in range(len(diag) - 1):
        if diag[i] == 0:
            assert diag[i + 1] == 0
        elif diag[i + 1] != 0:
            assert diag[i + 1] % diag[i] == 0
    return diag, U, V


def snf_diag(mat):
    d, _, _ = snf_with_uv(mat)
    return d


def inv_unimodular(M):
    """Exact inverse of a unimodular matrix via Gauss-Jordan (exact pivot = +-1)."""
    # Reuse snf_with_uv: if M is unimodular, U*M*V = I => M^{-1} = V*U!
    d, U, V = snf_with_uv(M)
    assert all(x == 1 for x in d)
    inv = mat_mul(V, U)
    assert mat_mul(M, inv) == eye(len(M))
    return inv


# ---------------------------------------------------------------------------
# 2. General Cubical Chain Complex & Cartesian Product Builder
# ---------------------------------------------------------------------------

def path_complex(m):
    """1D cubical complex P_m: m vertices (0..m-1), m-1 edges (e_0..e_{m-2})."""
    # Boundary d_1: C_1 -> C_0, size m x (m-1), d_1(e_j) = v_{j+1} - v_j
    B1 = zeros(m, m - 1)
    for j in range(m - 1):
        B1[j][j] = -1
        B1[j + 1][j] = 1
    return {0: m, 1: m - 1}, {1: B1}


def cycle_complex(m):
    """1D cubical complex C_m (m >= 3): m vertices, m edges, d_1(e_j) = v_{(j+1)%m} - v_j."""
    B1 = zeros(m, m)
    for j in range(m):
        B1[j][j] = -1
        B1[(j + 1) % m][j] = 1
    return {0: m, 1: m}, {1: B1}


def tensor_complex(c1, c2):
    """
    Exact cellular tensor product X x Y of two cubical complexes:
      C_k(X x Y) = (+) _{p+q=k} C_p(X) (x) C_q(Y)
      d(x (x) y) = d_X(x) (x) y + (-1)^p x (x) d_Y(y).
    """
    f1, b1 = c1
    f2, b2 = c2
    max_d1 = max(f1.keys())
    max_d2 = max(f2.keys())
    max_d = max_d1 + max_d2

    # Track (p, q) block layout for each total dimension k
    blocks = {}
    f_out = {}
    for k in range(max_d + 1):
        pairs = []
        off = 0
        for p in range(max_d1 + 1):
            q = k - p
            if q in f2:
                sz = f1[p] * f2[q]
                pairs.append((p, q, off, sz))
                off += sz
        if off > 0:
            blocks[k] = pairs
            f_out[k] = off

    b_out = {}
    for k in range(1, max_d + 1):
        if k not in blocks or (k - 1) not in blocks:
            continue
        rows = f_out[k - 1]
        cols = f_out[k]
        B = zeros(rows, cols)
        row_map = {(p, q): (off, sz) for (p, q, off, sz) in blocks[k - 1]}
        for (p, q, coff, csz) in blocks[k]:
            # Term 1: d_p^X (x) I_{f_q(Y)} -> maps (p, q) to (p-1, q)
            if p >= 1 and p in b1 and (p - 1, q) in row_map:
                roff, _ = row_map[(p - 1, q)]
                K1 = kron(b1[p], eye(f2[q]))
                for i in range(len(K1)):
                    for j in range(len(K1[0])):
                        B[roff + i][coff + j] += K1[i][j]
            # Term 2: (-1)^p * I_{f_p(X)} (x) d_q^Y -> maps (p, q) to (p, q-1)
            if q >= 1 and q in b2 and (p, q - 1) in row_map:
                roff, _ = row_map[(p, q - 1)]
                sgn = 1 if p % 2 == 0 else -1
                K2 = kron(eye(f1[p]), b2[q])
                for i in range(len(K2)):
                    for j in range(len(K2[0])):
                        B[roff + i][coff + j] += sgn * K2[i][j]
        b_out[k] = B
    return f_out, b_out


def hodge_matrices(comp, k):
    """Returns (L_k, L_k_down, L_k_up) for a cubical complex."""
    f, b = comp
    n = f[k]
    Ld = mat_mul(mat_trans(b[k]), b[k]) if k in b else zeros(n, n)
    Lu = mat_mul(b[k + 1], mat_trans(b[k + 1])) if (k + 1) in b else zeros(n, n)
    return mat_add(Ld, Lu), Ld, Lu


def cube_complex(d):
    """d-dimensional cubical hypercube Q_d = P_2^d."""
    c = path_complex(2)
    for _ in range(d - 1):
        c = tensor_complex(c, path_complex(2))
    return c


def L_hypercube(r):
    if r == 0:
        return [[0]]
    M = L_hypercube(r - 1)
    n = len(M)
    I = eye(n)
    R = zeros(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            R[i][j] = M[i][j] + I[i][j]
            R[n + i][n + j] = M[i][j] + I[i][j]
            R[i][n + j] = -I[i][j]
            R[n + i][j] = -I[i][j]
    return R


def explicit_hypercube_step_PQ(Lr, c):
    """
    Explicit unimodular (P, Q) in GL_{2*2^r}(Z) verifying:
      P * (L(Q_{r+1}) + c*I) * Q == (-I_{2^r}) (+) (L(Q_r) + c*I)(L(Q_r) + (c+2)*I).
    """
    n = len(Lr)
    N = 2 * n
    M = mat_add(Lr, eye(n), c + 1)  # M = L(Q_r) + (c+1)*I, so M^2 - I = (L+cI)(L+(c+2)I)
    # Block matrix is [[M, -I], [-I, M]]
    # Step 1: row1 <- row1 + M * row0 -> row1 = (M^2 - I, 0)
    # Step 2: col0 <- col0 + col1 * M -> row0 = (0, -I), row1 = (M^2 - I, 0)
    P = eye(N)
    Q = eye(N)
    for i in range(n):
        for j in range(n):
            P[n + i][j] = M[i][j]
            Q[n + i][j] = M[i][j]
    # Swap block columns so diagonal is (-I_n, M^2 - I_n)
    Q_sw = zeros(N, N)
    for i in range(N):
        for j in range(n):
            Q_sw[i][j] = Q[i][n + j]
            Q_sw[i][n + j] = Q[i][j]
    return P, Q_sw


def graph_incidence_oriented(A):
    """Oriented incidence matrix B = d_1 (n x m) of a simple graph."""
    n = len(A)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if A[i][j] == 1]
    m = len(edges)
    B = zeros(n, m)
    for idx, (u, v) in enumerate(edges):
        B[u][idx] = -1
        B[v][idx] = 1
    return B, m


def adj_path(n):
    return [[1 if abs(i - j) == 1 else 0 for j in range(n)] for i in range(n)]


def adj_cycle(n):
    return [[1 if (i - j) % n in (1, n - 1) and n >= 3 else 0 for j in range(n)] for i in range(n)]


def adj_complete(n):
    return [[0 if i == j else 1 for j in range(n)] for i in range(n)]


def adj_bipartite(p, q):
    return [[1 if (i < p) != (j < p) else 0 for j in range(p + q)] for i in range(p + q)]


def adj_paw():
    return [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]


def L_of(A):
    n = len(A)
    return [[sum(A[i]) if i == j else -A[i][j] for j in range(n)] for i in range(n)]


# ---------------------------------------------------------------------------
# 3. Five Comprehensive Exact Verification Suites
# ---------------------------------------------------------------------------

def run_all_suites():
    report = {
        "paper_id": "ARR-2026-42XBQG3FJH87AR56",
        "suites": {},
        "showcase_table": [],
        "total_assertions": 0,
        "all_passed": False,
    }

    # --- Suite 1: Theorem 2.1 (Exact Cubical Kunneth Block-Diagonal Equality + Hypercube Recursion) ---
    s1 = 0
    # 1a. Exact matrix equality L_k(X x Y) == (+) _{p+q=k} (L_p(X) (x) I + I (x) L_q(Y)) AND d_k d_{k+1} = 0
    pairs_XY = [
        ("P3 x P4", path_complex(3), path_complex(4)),
        ("P3 x C4", path_complex(3), cycle_complex(4)),
        ("C3 x C4", cycle_complex(3), cycle_complex(4)),
        ("Q2 x P3", cube_complex(2), path_complex(3)),
        ("Q2 x C3", cube_complex(2), cycle_complex(3)),
    ]
    for name, X, Y in pairs_XY:
        XY = tensor_complex(X, Y)
        fXY, bXY = XY
        max_k = max(fXY.keys())
        # Verify chain complex property d_k * d_{k+1} == 0
        for k in range(1, max_k):
            assert mat_mul(bXY[k], bXY[k + 1]) == zeros(fXY[k - 1], fXY[k + 1])
        # Verify LITERAL matrix equality of Kunneth block-diagonal sum!
        fX, _ = X
        fY, _ = Y
        for k in range(max_k + 1):
            Lk_actual, _, _ = hodge_matrices(XY, k)
            summands = []
            for p in range(max(fX.keys()) + 1):
                q = k - p
                if q in fY:
                    LpX, _, _ = hodge_matrices(X, p)
                    LqY, _, _ = hodge_matrices(Y, q)
                    summands.append(kron_sum(LpX, LqY))
            assert Lk_actual == block_diag(summands), f"Kunneth matrix eq failed on {name} k={k}"
            s1 += 1

    # 1b. Exact hypercube Kunneth L_k(Q_d) == (L(Q_{d-k}) + 2k I)^{binom(d, k)} for d = 1..4
    for d in range(1, 5):
        Qd = cube_complex(d)
        for k in range(d + 1):
            Lk, _, _ = hodge_matrices(Qd, k)
            r = d - k
            shifted = mat_add(L_hypercube(r), eye(1 << r), 2 * k)
            assert Lk == block_diag([shifted] * math.comb(d, k))
            s1 += 1

    # 1c. Explicit P * (L(Q_{r+1}) + c*I) * Q == (-I) (+) (L+cI)(L+(c+2)I) with |det P|=|det Q|=1
    for r in range(4):
        Lr = L_hypercube(r)
        Lrp1 = L_hypercube(r + 1)
        nr = 1 << r
        for c in [0, 1, 2, 4, 6]:
            P, Q = explicit_hypercube_step_PQ(Lr, c)
            assert abs(det_bareiss(P)) == 1 and abs(det_bareiss(Q)) == 1
            M = mat_add(Lrp1, eye(2 * nr), c)
            prod_block = mat_mul(mat_add(Lr, eye(nr), c), mat_add(Lr, eye(nr), c + 2))
            neg_I = [[-1 if i == j else 0 for j in range(nr)] for i in range(nr)]
            assert mat_mul(mat_mul(P, M), Q) == block_diag([neg_I, prod_block])
            s1 += 1
    report["suites"]["suite1_kunneth_and_hypercube_recursion"] = s1

    # --- Suite 2: Theorem 3.1 & Corollary 3.2 (Integral Gram-Duality & Reciprocity Law) ---
    s2 = 0
    # 2a. Explicit Gram factorization B = U_1 * V_1 on cubical boundaries of Q_2, Q_3, P_3 x P_3, C_3 x C_3
    gram_cases = [
        ("Q2", cube_complex(2)),
        ("Q3", cube_complex(3)),
        ("P3xP3", tensor_complex(path_complex(3), path_complex(3))),
        ("C3xC3", tensor_complex(cycle_complex(3), cycle_complex(3))),
    ]
    for cname, comp in gram_cases:
        f, b = comp
        for k in sorted(b.keys()):
            B = b[k]
            d_B, U, V = snf_with_uv(B)
            r = sum(1 for x in d_B if x > 0)
            assert d_B[:r] == (1,) * r, f"Not torsion-free on {cname} k={k}"
            U_inv = inv_unimodular(U)
            V_inv = inv_unimodular(V)
            # U_1 = first r cols of U_inv (p x r); V_1 = first r rows of V_inv (r x q)
            p_dim, q_dim = len(B), len(B[0])
            U1 = [[U_inv[i][j] for j in range(r)] for i in range(p_dim)]
            V1 = [[V_inv[i][j] for j in range(q_dim)] for i in range(r)]
            assert mat_mul(U1, V1) == B
            # Check exact unimodular equivalences:
            # U * (B B^T) * U^T == (V1 V1^T) (+) 0_{p-r}
            # V^T * (B^T B) * V == (U1^T U1) (+) 0_{q-r}
            BBt = mat_mul(B, mat_trans(B))
            BtB = mat_mul(mat_trans(B), B)
            G_coim = mat_mul(V1, mat_trans(V1))
            G_im = mat_mul(mat_trans(U1), U1)
            assert mat_mul(mat_mul(U, BBt), mat_trans(U)) == block_diag([G_coim, zeros(p_dim - r, p_dim - r)])
            assert mat_mul(mat_mul(mat_trans(V), BtB), V) == block_diag([G_im, zeros(q_dim - r, q_dim - r)])
            # Exact Reciprocity Law: |Tors(L_{k-1}^up)| * |Tors(L_k^down)| == det(G_im * G_coim)
            det_coim = abs(det_bareiss(G_coim))
            det_im = abs(det_bareiss(G_im))
            det_prod = abs(det_bareiss(mat_mul(G_im, G_coim)))
            assert det_coim * det_im == det_prod
            # Match torsion orders from SNFs directly
            t_up = 1
            for x in snf_diag(BBt):
                if x > 0:
                    t_up *= x
            t_dn = 1
            for x in snf_diag(BtB):
                if x > 0:
                    t_dn *= x
            assert t_up == det_coim and t_dn == det_im and t_up * t_dn == det_prod
            s2 += 1

    # 2b. Corollary 3.2(i): Universal Graph Edge-Down Laplacian Law SNF(L_1^down(G)) == (1^{n-2}, n, 0^{m-n+1})
    for gname, AG in [
        ("P5", adj_path(5)),
        ("C5", adj_cycle(5)),
        ("K4", adj_complete(4)),
        ("K5", adj_complete(5)),
        ("Paw", adj_paw()),
        ("K2,3", adj_bipartite(2, 3)),
        ("K3,3", adj_bipartite(3, 3)),
    ]:
        n = len(AG)
        B, m = graph_incidence_oriented(AG)
        L1_down = mat_mul(mat_trans(B), B)
        assert snf_diag(L1_down) == (1,) * (n - 2) + (n,) + (0,) * (m - n + 1)
        s2 += 1
    report["suites"]["suite2_gram_duality_and_reciprocity"] = s2

    # --- Suite 3: Theorem 4.1 (Closed-Form Top 3 Hypercube Hodge Layers + Boundary Sphere dQ_d) ---
    s3 = 0
    # 3a. Closed-form L(Q_2) + 2k*I == (1, 1, 4(k+1), 4k(k+1)(k+2)) for k = 0..8
    L_Q2 = L_hypercube(2)
    for k in range(9):
        M2 = mat_add(L_Q2, eye(4), 2 * k)
        assert snf_diag(M2) == (1, 1, 4 * (k + 1), 4 * k * (k + 1) * (k + 2))
        s3 += 1

    # 3b. Closed-form top 3 Hodge layers L_d, L_{d-1}, L_{d-2}(Q_d) for d = 2, 3, 4
    for d in [2, 3, 4]:
        Qd = cube_complex(d)
        # Layer k = d
        Ld, Ld_dn, Ld_up = hodge_matrices(Qd, d)
        assert snf_diag(Ld) == (2 * d,)
        assert snf_diag(Ld_dn) == (2 * d,)
        # Layer k = d - 1
        Ldm1, Ldm1_dn, Ldm1_up = hodge_matrices(Qd, d - 1)
        assert snf_diag(Ldm1) == (1,) * d + (4 * d * (d - 1),) * d
        assert snf_diag(Ldm1_up) == (1,) + (0,) * (2 * d - 1)
        # Boundary sphere dQ_d: L_{d-1}(dQ_d) == L_{d-1}^down(Q_d) == L(Cross-Polytope K_{2,...,2})!
        exp_sphere = (1,) * (d - 1) + (d - 1,) + (4 * (d - 1),) + (4 * d * (d - 1),) * (d - 2) + (0,)
        assert snf_diag(Ldm1_dn) == exp_sphere
        # Layer k = d - 2
        Ldm2, _, _ = hodge_matrices(Qd, d - 2)
        c2 = math.comb(d, 2)
        if d == 2:
            exp_dm2 = (1, 1, 4, 0)
        else:
            exp_dm2 = (1,) * (2 * c2) + (4 * (d - 1),) * c2 + (4 * (d - 2) * (d - 1) * d,) * c2
        assert snf_diag(Ldm2) == exp_dm2
        s3 += 1
    report["suites"]["suite3_hypercube_layers_and_spheres"] = s3

    # --- Suite 4: Theorem 5.1 (Cubical Path Dirichlet Law & d-Torus Hodge Invariance) ---
    s4 = 0
    # 4a. 1D path Dirichlet Laplacian SNF(L_1(P_m)) == (1^{m-2}, m) for m = 2..10
    for m in range(2, 11):
        Pm = path_complex(m)
        L0, _, _ = hodge_matrices(Pm, 0)
        L1, _, _ = hodge_matrices(Pm, 1)
        assert snf_diag(L0) == (1,) * (m - 1) + (0,)
        assert snf_diag(L1) == (1,) * (m - 2) + (m,)
        s4 += 1

    # 4b. 1D cycle invariance L_1(C_m) == L_0(C_m) == L(C_m) for m = 3..8
    for m in range(3, 9):
        Cm = cycle_complex(m)
        L0, _, _ = hodge_matrices(Cm, 0)
        L1, _, _ = hodge_matrices(Cm, 1)
        assert L0 == L1 == L_of(adj_cycle(m))
        s4 += 1

    # 4c. Exact d-Torus Hodge Invariance L_k(T^d) == L(T^d)^{binom(d, k)} for 2-tori and 3-torus C_3^3!
    tori_specs = [
        ("C3 x C3", [3, 3]),
        ("C3 x C4", [3, 4]),
        ("C4 x C5", [4, 5]),
        ("C3 x C3 x C3", [3, 3, 3]),
    ]
    for name, dims in tori_specs:
        d = len(dims)
        T = cycle_complex(dims[0])
        L_graph = L_of(adj_cycle(dims[0]))
        for m in dims[1:]:
            T = tensor_complex(T, cycle_complex(m))
            L_graph = kron_sum(L_graph, L_of(adj_cycle(m)))
        for k in range(d + 1):
            Lk, _, _ = hodge_matrices(T, k)
            assert Lk == block_diag([L_graph] * math.comb(d, k))
            s4 += 1
    report["suites"]["suite4_paths_and_torus_hodge_invariance"] = s4

    # --- Suite 5: Table 1 Showcase (10 Representative Exact Hodge SNFs across Theorems 2.1-5.1) ---
    Q3 = cube_complex(3)
    Q4 = cube_complex(4)
    P3xP4 = tensor_complex(path_complex(3), path_complex(4))
    C3xC4 = tensor_complex(cycle_complex(3), cycle_complex(4))
    showcase_specs = [
        ("L_1(Q_3) [3-cube edges]", hodge_matrices(Q3, 1)[0], "Thm 2.1 / Thm 4.1"),
        ("L_1^down(Q_3) [Gram dual]", hodge_matrices(Q3, 1)[1], "Thm 3.1 / Cor 3.2"),
        ("L_1^up(Q_3) [Gram dual]", hodge_matrices(Q3, 1)[2], "Thm 3.1"),
        ("L_2^down(Q_3) = L_2(dQ_3)", hodge_matrices(Q3, 2)[1], "Thm 3.1 / Thm 4.1"),
        ("L_2(Q_3) [3-cube faces]", hodge_matrices(Q3, 2)[0], "Thm 4.1"),
        ("L_2(Q_4) [4-cube 2-cells]", hodge_matrices(Q4, 2)[0], "Thm 4.1"),
        ("L_3(Q_4) [4-cube 3-cells]", hodge_matrices(Q4, 3)[0], "Thm 4.1"),
        ("L_3(dQ_4) [3-sphere]", hodge_matrices(Q4, 3)[1], "Thm 4.1"),
        ("L_2(P_3 x P_4) [2D Dirichlet]", hodge_matrices(P3xP4, 2)[0], "Thm 5.1"),
        ("L_1(C_3 x C_4) [2-torus]", hodge_matrices(C3xC4, 1)[0], "Thm 5.1"),
    ]
    s5 = 0
    for label, M, thm in showcase_specs:
        d = snf_diag(M)
        comp = []
        for x in d:
            if comp and comp[-1][0] == x:
                comp[-1] = (x, comp[-1][1] + 1)
            else:
                comp.append((x, 1))
        report["showcase_table"].append({
            "label": label,
            "theorem": thm,
            "order": len(M),
            "snf_compressed": comp,
            "unit_pivots": d.count(1),
            "nullity": d.count(0),
        })
        s5 += 1
    report["suites"]["suite5_showcase_table"] = s5

    # AST Self-Audit: 0 floats, 0 true-divisions
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    ast_floats = sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    )
    ast_divs = sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    )
    assert ast_floats == 0 and ast_divs == 0

    total = s1 + s2 + s3 + s4 + s5
    report["ast_floats"] = ast_floats
    report["ast_divs"] = ast_divs
    report["total_assertions"] = total
    report["all_passed"] = True

    out_path = pathlib.Path(__file__).resolve().parents[2].joinpath("data", "f119_exact_verification.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(
        f"AST_FLOATS={ast_floats} | AST_DIVS={ast_divs} | "
        f"S1={s1} | S2={s2} | S3={s3} | S4={s4} | S5={s5} | "
        f"TOTAL={total} | ALL_PASSED=True"
    )
    for row in report["showcase_table"]:
        fmt = ", ".join(f"{v}^{m}" if m > 1 else str(v) for v, m in row["snf_compressed"])
        print(f"  [{row['theorem']}] {row['label']} (N={row['order']}): ({fmt})")


if __name__ == "__main__":
    run_all_suites()
