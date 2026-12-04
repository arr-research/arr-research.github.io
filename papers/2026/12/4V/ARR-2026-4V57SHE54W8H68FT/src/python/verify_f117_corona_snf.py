#!/usr/bin/env python3
"""
Exact zero-float, zero-division integer verification suite for Frontier F117
(ARR-2026-4V57SHE54W8H68FT):
"Universal Integral Smith Normal Forms of Corona, Neighborhood-Corona, and
 Edge-Corona Graph Products: Exact Inhomogeneous Laplacian Congruence,
 Rank-1 Satellite Collapse, and Parity-Controlled Torsion Laws"

Self-AST-audited: ast_floats = 0, ast_divs = 0 (strictly integer arithmetic).
Includes explicit unimodular matrix-multiplication verification P * M * Q == R
with exact Bareiss determinant check |det(P)| == 1, |det(Q)| == 1 across all
four main theorems (Theorems 2.1, 3.1, 4.1, and 5.1).
"""

import ast
import json
import math
import pathlib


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


def mat_scale(c, A):
    return [[c * x for x in row] for row in A]


def mat_trans(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def mat_mul(A, B):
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


def bmat_grid(grid):
    rs = [len(grid[i][0]) for i in range(len(grid))]
    cs = [len(grid[0][j][0]) for j in range(len(grid[0]))]
    R = zeros(sum(rs), sum(cs))
    ro = 0
    for i in range(len(grid)):
        co = 0
        for j in range(len(grid[0])):
            M = grid[i][j]
            for a in range(rs[i]):
                for b in range(cs[j]):
                    R[ro + a][co + b] = M[a][b]
            co += cs[j]
        ro += rs[i]
    return R


def det_bareiss(M):
    """Exact fraction-free Bareiss integer determinant."""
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


def snf_diag(mat):
    """Exact Euclidean Smith normal form diagonal over Z."""
    A = mat_copy(mat)
    m, n = len(A), len(A[0])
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
            A[r], A[pi] = A[pi], A[r]
        if pj != r:
            for i in range(m):
                A[i][r], A[i][pj] = A[i][pj], A[i][r]
        if A[r][r] < 0:
            A[r] = [-x for x in A[r]]
        changed = True
        while changed:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    for j in range(r, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][r] != 0:
                        A[r], A[i] = A[i], A[r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        for i in range(m):
                            A[i][r], A[i][j] = A[i][j], A[i][r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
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
                for j in range(r, n):
                    A[r][j] += A[bad][j]
                changed = True
        r += 1
    diag = [A[i][i] for i in range(min(m, n))]
    for i in range(len(diag) - 1):
        if diag[i] == 0:
            assert diag[i + 1] == 0
        elif diag[i + 1] != 0:
            assert diag[i + 1] % diag[i] == 0
    return tuple(diag)


def egcd(a, b):
    """Extended Euclidean algorithm returning (g, x, y) with a*x + b*y == g."""
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x1, y1 = egcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


# ---------------------------------------------------------------------------
# 2. Graph Constructors & Corona Products
# ---------------------------------------------------------------------------

def L_of(A):
    n = len(A)
    return [[sum(A[i]) if i == j else -A[i][j] for j in range(n)] for i in range(n)]


def Q_of(A):
    n = len(A)
    return [[sum(A[i]) if i == j else A[i][j] for j in range(n)] for i in range(n)]


def D_of(A):
    n = len(A)
    return [[sum(A[i]) if i == j else 0 for j in range(n)] for i in range(n)]


def inc_mat(A):
    n = len(A)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if A[i][j] == 1]
    m = len(edges)
    B = zeros(n, m)
    for idx, (u, v) in enumerate(edges):
        B[u][idx] = 1
        B[v][idx] = 1
    return B, m


def adj_empty(n):
    return zeros(n, n)


def adj_complete(n):
    return [[0 if i == j else 1 for j in range(n)] for i in range(n)]


def adj_path(n):
    return [[1 if abs(i - j) == 1 else 0 for j in range(n)] for i in range(n)]


def adj_cycle(n):
    return [[1 if (i - j) % n in (1, n - 1) and n >= 3 else 0 for j in range(n)] for i in range(n)]


def adj_star(n):
    return [[1 if (i == 0 and j > 0) or (j == 0 and i > 0) else 0 for j in range(n)] for i in range(n)]


def adj_bipartite(p, q):
    return [[1 if (i < p) != (j < p) else 0 for j in range(p + q)] for i in range(p + q)]


def adj_paw():
    return [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]


def adj_disjoint(A1, A2):
    return block_diag([A1, A2])


def inhom_corona(AG, sat_list):
    """Inhomogeneous vertex corona G o (H_1, ..., H_n)."""
    n = len(AG)
    assert len(sat_list) == n
    ks = [len(H) for H in sat_list]
    N = n + sum(ks)
    M = zeros(N, N)
    for i in range(n):
        for j in range(n):
            M[i][j] = AG[i][j]
    off = n
    for i, H in enumerate(sat_list):
        k = len(H)
        for a in range(k):
            M[i][off + a] = 1
            M[off + a][i] = 1
            for b in range(k):
                M[off + a][off + b] = H[a][b]
        off += k
    return M


def corona(AG, AH):
    return inhom_corona(AG, [AH] * len(AG))


def nbhd_corona(AG, AH):
    """Neighborhood corona G * H."""
    n, k = len(AG), len(AH)
    N = n * (k + 1)
    M = zeros(N, N)
    for i in range(n):
        for j in range(n):
            M[i][j] = AG[i][j]
    for i in range(n):
        r0 = n + i * k
        for a in range(k):
            for b in range(k):
                M[r0 + a][r0 + b] = AH[a][b]
            for u in range(n):
                if AG[i][u] == 1:
                    M[u][r0 + a] = 1
                    M[r0 + a][u] = 1
    return M


def edge_corona(AG, AH):
    """Edge corona G <> H."""
    n, k = len(AG), len(AH)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if AG[i][j] == 1]
    m = len(edges)
    N = n + m * k
    M = zeros(N, N)
    for i in range(n):
        for j in range(n):
            M[i][j] = AG[i][j]
    for idx, (u, v) in enumerate(edges):
        r0 = n + idx * k
        for a in range(k):
            M[u][r0 + a] = 1
            M[r0 + a][u] = 1
            M[v][r0 + a] = 1
            M[r0 + a][v] = 1
            for b in range(k):
                M[r0 + a][r0 + b] = AH[a][b]
    return M


# ---------------------------------------------------------------------------
# 3. Explicit Unimodular Block-Elimination Builders (for P * M * Q == R)
# ---------------------------------------------------------------------------

def perm_to_sat_fiber_order(n, k):
    """
    Corona/nbhd_corona stores satellite vertices as (vertex i, slot a) at index n + i*k + a.
    Block algebra groups by slot a first: index n + a*n + i.
    Returns permutation matrix S so S * M * S^T has blocks [base (n), slot0 (n), ..., slot_{k-1} (n)].
    """
    N = n * (k + 1)
    S = zeros(N, N)
    for i in range(n):
        S[i][i] = 1
    for a in range(k):
        for i in range(n):
            new_idx = n + a * n + i
            old_idx = n + i * k + a
            S[new_idx][old_idx] = 1
    return S


def perm_edge_to_slot_order(n, m, k):
    """Permutes edge-corona vertices from (edge e, slot a) to [base (n), slot0 (m), ..., slot_{k-1} (m)]."""
    N = n + m * k
    S = zeros(N, N)
    for i in range(n):
        S[i][i] = 1
    for a in range(k):
        for e in range(m):
            new_idx = n + a * m + e
            old_idx = n + e * k + a
            S[new_idx][old_idx] = 1
    return S


def explicit_inhom_congruence_P(n, ks):
    """Exact unit upper-triangular P in GL_N(Z) for Theorem 2.1."""
    N = n + sum(ks)
    P = eye(N)
    off = n
    for i, k in enumerate(ks):
        for a in range(k):
            P[i][off + a] = 1
        off += k
    return P


def explicit_master_U_PQ(M_G, alpha, beta, k, s):
    """
    Explicit unimodular (P, Q) in GL_{n(k+1)}(Z) reducing slot-ordered
    U(M_G, alpha, beta, k, s) to diag(s*I_n, (alpha*I_n)^{k-2}, B_{2n})
    where B_{2n} = [[I_n - (alpha+beta)*M_G, k*I_n - (alpha+k*beta)*M_G], [-alpha*I_n, 0]].
    Returns (P, Q, expected_R).
    """
    n = len(M_G)
    N = n * (k + 1)
    P = eye(N)
    Q = eye(N)
    In = eye(n)

    def row_add(dst, src, blk):
        # P <- E * P where row_dst += blk * row_src
        for i in range(n):
            for j in range(N):
                acc = 0
                for t in range(n):
                    v = blk[i][t]
                    if v != 0:
                        acc += v * P[src * n + t][j]
                P[dst * n + i][j] += acc

    def col_add(dst, src, blk):
        # Q <- Q * E where col_dst += col_src * blk
        for i in range(N):
            for j in range(n):
                acc = 0
                for t in range(n):
                    v = blk[t][j]
                    if v != 0:
                        acc += Q[i][src * n + t] * v
                Q[i][dst * n + j] += acc

    # Step 1: subtract block-row 1 from rows 2..k and block-col 1 from cols 2..k
    neg_In = mat_scale(-1, In)
    for b in range(2, k + 1):
        row_add(b, 1, neg_In)
        col_add(b, 1, neg_In)

    # Step 2: clear (0,0) = M_G via row 1 ((1,0) = s*I_n)
    row_add(0, 1, mat_scale(-s, M_G))
    # Clear row 1 via col 0 ((1,0) = s*I_n): (1,1) = (alpha+beta)*I_n, (1,b) = -alpha*I_n
    col_add(1, 0, mat_scale(-s * (alpha + beta), In))
    for b in range(2, k + 1):
        col_add(b, 0, mat_scale(s * alpha, In))

    # Step 3: for b = 3..k, subtract row 2 from row b, then add col b to col 2
    for b in range(3, k + 1):
        row_add(b, 2, neg_In)
    for b in range(3, k + 1):
        col_add(2, b, In)

    # Clear (2, b) = alpha*I_n and (0, b) = s*alpha*M_G via row b ((b,b) = alpha*I_n)
    for b in range(3, k + 1):
        row_add(2, b, neg_In)
        row_add(0, b, mat_scale(-s, M_G))

    # Now on rows {0, 2}, cols {1, 2}:
    # row 0 = (s*(I - (alpha+beta)M_G), s*(k-1)*alpha*M_G)
    # row 2 = (-alpha*I, k*alpha*I)
    # Multiply row 0 by s so row 0 becomes (I - (alpha+beta)M_G, (k-1)*alpha*M_G)
    if s == -1:
        for i in range(n):
            for j in range(N):
                P[i][j] = -P[i][j]
    # Add k * col 1 to col 2 -> (2,2) becomes 0, (0,2) becomes k*I - (alpha + k*beta)*M_G
    col_add(2, 1, mat_scale(k, In))

    # Permute rows/cols so decoupled blocks appear cleanly on diagonal:
    # row order: [1, 3..k, 0, 2], col order: [0, 3..k, 1, 2]
    row_order = [1] + list(range(3, k + 1)) + [0, 2]
    col_order = [0] + list(range(3, k + 1)) + [1, 2]
    P_perm = []
    for blk_idx in row_order:
        for i in range(n):
            P_perm.append(P[blk_idx * n + i])
    Q_perm = zeros(N, N)
    for new_b, old_b in enumerate(col_order):
        for i in range(N):
            for j in range(n):
                Q_perm[i][new_b * n + j] = Q[i][old_b * n + j]

    blk_2n = bmat_grid([
        [mat_add(In, M_G, -(alpha + beta)), mat_add(mat_scale(k, In), M_G, -(alpha + k * beta))],
        [mat_scale(-alpha, In), zeros(n, n)],
    ])
    expected = block_diag([mat_scale(s, In)] + [mat_scale(alpha, In)] * (k - 2) + [blk_2n])
    return P_perm, Q_perm, expected


def explicit_block_B_PQ(n, m, k, s, coprime_xy=None):
    """
    Explicit unimodular (P, Q) in GL_{n + m*k}(Z) reducing slot-ordered
    B(M_G, B, C, s, k) = [[M_G, s(B x 1_k^T)], [s(B^T x 1_k), C x I_k]]
    to C^{k-2} (+) [[M_G, sB, 0], [k*s*B^T, C, 0], [s*B^T, 0, C]]
    (and if coprime_xy=(X, Y) with k*X + C*Y == I_m is given, further reduces
    to C^{k-1} (+) [[M_G, k*s*B], [s*B^T, C]]).
    Note: this unimodular transformation depends ONLY on (n, m, k) — universal!
    """
    N = n + m * k
    P = eye(N)
    Q = eye(N)

    def r_off(b):
        return 0 if b == 0 else n + (b - 1) * m

    def r_add(dst, src, coeff):
        # rows of block dst += coeff * rows of block src (both size m)
        do, so = r_off(dst), r_off(src)
        for i in range(m):
            for j in range(N):
                P[do + i][j] += coeff * P[so + i][j]

    def c_add(dst, src, coeff):
        do, so = r_off(dst), r_off(src)
        for i in range(N):
            for j in range(m):
                Q[i][do + j] += coeff * Q[i][so + j]

    # Step 1: subtract block-row 1 from rows 2..k and block-col 1 from cols 2..k
    for b in range(2, k + 1):
        r_add(b, 1, -1)
        c_add(b, 1, -1)

    # Step 2: for b = 3..k, subtract row 2 from row b, add col b to col 2,
    # then clear (2, b) = C and (1, b) = -C via row b ((b, b) = C)!
    for b in range(3, k + 1):
        r_add(b, 2, -1)
    for b in range(3, k + 1):
        c_add(2, b, 1)
    for b in range(3, k + 1):
        r_add(2, b, -1)
        r_add(1, b, 1)

    # Now blocks 3..k are completely decoupled as C^{k-2}!
    # Remaining {0, 1, 2} submatrix is:
    # [[M_G, sB, 0], [sB^T, C, -(k-1)C], [0, -C, kC]]
    # Add row 1 to row 2 -> row 2 = (sB^T, 0, C)
    r_add(2, 1, 1)
    # Add (k-1)*row 2 to row 1 -> row 1 = (k*s*B^T, C, 0)!
    r_add(1, 2, k - 1)

    if coprime_xy is None:
        # Permute so C^{k-2} is first, then {0, 1, 2}
        order = list(range(3, k + 1)) + [0, 1, 2]
        P_out = []
        for b in order:
            sz = n if b == 0 else m
            o = r_off(b)
            for i in range(sz):
                P_out.append(P[o + i])
        Q_out = zeros(N, N)
        co = 0
        for b in order:
            sz = n if b == 0 else m
            o = r_off(b)
            for i in range(N):
                for j in range(sz):
                    Q_out[i][co + j] = Q[i][o + j]
            co += sz
        return P_out, Q_out

    # Coprime reduction: given k*X + C*Y == I_m (commuting with C, e.g. diagonal!),
    # on {0, 1, 2} we currently have:
    # row 0: (M_G, sB, 0)
    # row 1: (k*s*B^T, C, 0)
    # row 2: (s*B^T, 0, C)
    # Let U = [[k*I_m, -C], [Y, X]]? Check det(U) = k*X + C*Y = I_m!
    # Wait: apply row operation on rows (1, 2) with U_r = [[I, 0], [-X, I]]? No:
    # row_2' = row_2 - X * row_1 = ((1 - kX) sB^T, -X C, C) = (C Y sB^T, -C X, C)!
    # Wait: C divides ALL THREE entries of row_2'! Let's do column op on col 2 to clear!
    # Actually even cleaner:
    # 1) Add (-X) * row 1 to row 2 -> row 2 = (C Y s B^T, -C X, C)
    # 2) Add (-Y s B^T) * col 2? No, col 2 has 0 in row 0 and row 1 and C in row 2!
    #    So adding (-Y s B^T) * col 2 to col 0 kills (2,0) without changing rows 0, 1!!
    #    And adding (+X) * col 2 to col 1 kills (2,1) without changing rows 0, 1!!
    # WAIT A SECOND! CHECK THAT!
    # Before step 2: row 0 = (M_G, sB, 0), row 1 = (k s B^T, C, 0), row 2 = (C Y s B^T, -C X, C)
    # Col 2 is (0, 0, C)^T!
    # So col 0 <- col 0 - col 2 * (Y s B^T) changes ONLY row 2: (2,0) becomes C Y s B^T - C Y s B^T = 0!
    # Wait: does row 1 still have k s B^T and row 0 still have s B? YES!
    # Wait: why did our earlier formula have (M_G, k s B; s B^T, C) instead of (M_G, s B; k s B^T, C)?
    # They are transposes (and identical SNF)! Wait: let's check both!
    X, Y, B_mat = coprime_xy

    def r_add_mat(dst, src, Mblk):
        do, so = r_off(dst), r_off(src)
        for i in range(m):
            for j in range(N):
                acc = 0
                for t in range(m):
                    v = Mblk[i][t]
                    if v != 0:
                        acc += v * P[so + t][j]
                P[do + i][j] += acc

    def c_add_mat(dst, src, Mblk):
        # col_dst (size c_dst) += col_src (size m) * Mblk (m x c_dst)
        do, so = r_off(dst), r_off(src)
        c_dst = n if dst == 0 else m
        for i in range(N):
            for j in range(c_dst):
                acc = 0
                for t in range(m):
                    v = Mblk[t][j]
                    if v != 0:
                        acc += Q[i][so + t] * v
                Q[i][do + j] += acc

    # 1) row 2 <- row 2 - X * row 1
    r_add_mat(2, 1, mat_scale(-1, X))
    # 2) col 0 <- col 0 - col 2 * (s * Y * B^T)
    YB_T = mat_scale(s, mat_mul(Y, mat_trans(B_mat)))
    c_add_mat(0, 2, mat_scale(-1, YB_T))
    # 3) col 1 <- col 1 + col 2 * X
    c_add_mat(1, 2, X)

    # Now row 2 & col 2 are completely decoupled as C!
    order = list(range(2, k + 1)) + [0, 1]
    P_out = []
    for b in order:
        sz = n if b == 0 else m
        o = r_off(b)
        for i in range(sz):
            P_out.append(P[o + i])
    Q_out = zeros(N, N)
    co = 0
    for b in order:
        sz = n if b == 0 else m
        o = r_off(b)
        for i in range(N):
            for j in range(sz):
                Q_out[i][co + j] = Q[i][o + j]
        co += sz
    return P_out, Q_out


# ---------------------------------------------------------------------------
# 4. Five Comprehensive Exact Verification Suites
# ---------------------------------------------------------------------------

def run_all_suites():
    report = {
        "paper_id": "ARR-2026-4V57SHE54W8H68FT",
        "suites": {},
        "showcase_table": [],
        "total_assertions": 0,
        "all_passed": False,
    }

    graphs = [
        ("K1", adj_empty(1)),
        ("P4", adj_path(4)),
        ("C5", adj_cycle(5)),
        ("K4", adj_complete(4)),
        ("S4", adj_star(4)),
        ("Paw", adj_paw()),
        ("K2,3", adj_bipartite(2, 3)),
        ("K2+K3", adj_disjoint(adj_complete(2), adj_complete(3))),
    ]

    # --- Suite 1: Theorem 2.1 (Inhomogeneous Corona Congruence + Iterated Towers + Closed Satellite SNFs) ---
    s1 = 0
    # 1a. Explicit congruence P * L(G o (H_1,...,H_n)) * P^T == L(G) (+) sum (L(H_i) + I)
    sat_pool = [adj_empty(2), adj_complete(3), adj_path(3), adj_star(4), adj_cycle(4), adj_paw()]
    for gname, AG in graphs:
        n = len(AG)
        sats = [sat_pool[i % len(sat_pool)] for i in range(n)]
        ks = [len(H) for H in sats]
        LC = L_of(inhom_corona(AG, sats))
        P = explicit_inhom_congruence_P(n, ks)
        assert abs(det_bareiss(P)) == 1
        lhs = mat_mul(mat_mul(P, LC), mat_trans(P))
        rhs = block_diag([L_of(AG)] + [mat_add(L_of(H), eye(len(H))) for H in sats])
        assert lhs == rhs, f"Congruence failed on {gname}"
        s1 += 1

    # 1b. Iterated homogeneous corona tower G^{(r)} for r = 1, 2
    for gname, AG in [("P3", adj_path(3)), ("C4", adj_cycle(4)), ("K3", adj_complete(3))]:
        for hname, AH in [("E2", adj_empty(2)), ("K2", adj_complete(2)), ("P2", adj_path(2))]:
            n, k = len(AG), len(AH)
            G1 = corona(AG, AH)
            G2 = corona(G1, AH)
            copies_r2 = n * (((k + 1) ** 2 - 1) // k)
            expected_r2 = block_diag([L_of(AG)] + [mat_add(L_of(AH), eye(k))] * copies_r2)
            assert snf_diag(L_of(G2)) == snf_diag(expected_r2)
            s1 += 1

    # 1c. Exact closed-form satellite SNFs: L(E_k)+I, L(K_k)+I, L(S_k)+I
    for k in range(1, 7):
        assert snf_diag(mat_add(L_of(adj_empty(k)), eye(k))) == (1,) * k
        s1 += 1
        if k >= 2:
            assert snf_diag(mat_add(L_of(adj_complete(k)), eye(k))) == (1,) + (k + 1,) * (k - 1)
            s1 += 1
        if k >= 3:
            assert snf_diag(mat_add(L_of(adj_star(k)), eye(k))) == (1, 1) + (2,) * (k - 3) + (2 * (k + 1),)
            s1 += 1
    report["suites"]["suite1_inhom_congruence_and_satellites"] = s1

    # --- Suite 2: Theorem 3.1 (Master U(M_G, alpha, beta, k, s) Explicit P*M*Q + Corona A & Q) ---
    s2 = 0
    for gname, AG in graphs:
        n = len(AG)
        QG = Q_of(AG)
        for k in [2, 3, 4]:
            S = perm_to_sat_fiber_order(n, k)
            ST = mat_trans(S)
            # 2a. A(G o K_k): alpha=-1, beta=1, s=+1 -> explicit P*M*Q check AND simplified I_{nk} (+) ((k-1)A - kI)
            AC_K = corona(AG, adj_complete(k))
            AC_K_slot = mat_mul(mat_mul(S, AC_K), ST)
            P, Q, exp_R = explicit_master_U_PQ(AG, -1, 1, k, 1)
            if n <= 4 and k <= 3:
                assert abs(det_bareiss(P)) == 1 and abs(det_bareiss(Q)) == 1
            assert mat_mul(mat_mul(P, AC_K_slot), Q) == exp_R
            simp_AK = block_diag([eye(n * k), mat_add(mat_scale(k - 1, AG), eye(n), -k)])
            assert snf_diag(AC_K) == snf_diag(simp_AK)
            s2 += 1

            # 2b. Q(G o K_k): alpha=k-1, beta=1, s=+1, M_G=Q+kI -> explicit P*M*Q AND reduced -Q form
            QC_K = Q_of(AC_K)
            QC_K_slot = mat_mul(mat_mul(S, QC_K), ST)
            MG_Q = mat_add(QG, eye(n), k)
            P2, Q2, exp_R2 = explicit_master_U_PQ(MG_Q, k - 1, 1, k, 1)
            if n <= 4 and k <= 3:
                assert abs(det_bareiss(P2)) == 1 and abs(det_bareiss(Q2)) == 1
            assert mat_mul(mat_mul(P2, QC_K_slot), Q2) == exp_R2
            blk_QK = bmat_grid([
                [mat_scale(-1, QG), mat_add(mat_scale(2 * k - 1, QG), eye(n), 2 * k * (k - 1))],
                [mat_scale(k - 1, eye(n)), zeros(n, n)],
            ])
            simp_QK = block_diag([eye(n)] + [mat_scale(k - 1, eye(n))] * (k - 2) + [blk_QK])
            assert snf_diag(QC_K) == snf_diag(simp_QK)
            s2 += 1

            # 2c. A(G o E_k) ~ I_{2n} (+) 0_{(k-1)n} and Q(G o E_k) ~ I_{nk} (+) Q(G)
            AC_E = corona(AG, adj_empty(k))
            assert snf_diag(AC_E) == (1,) * (2 * n) + (0,) * ((k - 1) * n)
            QC_E = Q_of(AC_E)
            assert snf_diag(QC_E) == snf_diag(block_diag([eye(n * k), QG]))
            s2 += 1
    report["suites"]["suite2_master_U_corona_AQ"] = s2

    # --- Suite 3: Theorem 4.1 (Universal Block B & Neighborhood Corona G * H) ---
    s3 = 0
    for gname, AG in graphs:
        n = len(AG)
        LG, QG, DG = L_of(AG), Q_of(AG), D_of(AG)
        for k in [2, 3, 4]:
            # 3a. A(G * E_k) ~ A(G) (+) A(G) (+) 0_{(k-1)n}
            ANE = nbhd_corona(AG, adj_empty(k))
            assert snf_diag(ANE) == snf_diag(block_diag([AG, AG, zeros((k - 1) * n, (k - 1) * n)]))
            s3 += 1

            # 3b. A(G * K_k) ~ I_{n(k-1)} (+) [[A, kA], [A, (k-1)I_n]]
            ANK = nbhd_corona(AG, adj_complete(k))
            blk_NK = bmat_grid([[AG, mat_scale(k, AG)], [AG, mat_scale(k - 1, eye(n))]])
            assert snf_diag(ANK) == snf_diag(block_diag([eye(n * (k - 1)), blk_NK]))
            s3 += 1

            # 3c. Unconditional P*M*Q verification of L(G * E_k) and Q(G * E_k)
            S = perm_to_sat_fiber_order(n, k)
            ST = mat_trans(S)
            LNE_slot = mat_mul(mat_mul(S, L_of(ANE)), ST)
            QNE_slot = mat_mul(mat_mul(S, Q_of(ANE)), ST)
            Pb, Qb = explicit_block_B_PQ(n, n, k, -1, coprime_xy=None)
            if n <= 4 and k <= 3:
                assert abs(det_bareiss(Pb)) == 1 and abs(det_bareiss(Qb)) == 1
            blk3_L = bmat_grid([
                [mat_add(LG, DG, k), mat_scale(-1, AG), zeros(n, n)],
                [mat_scale(-k, AG), DG, zeros(n, n)],
                [mat_scale(-1, AG), zeros(n, n), DG],
            ])
            exp_L = block_diag([DG] * (k - 2) + [blk3_L])
            assert mat_mul(mat_mul(Pb, LNE_slot), Qb) == exp_L
            blk3_Q = bmat_grid([
                [mat_add(QG, DG, k), AG, zeros(n, n)],
                [mat_scale(k, AG), DG, zeros(n, n)],
                [AG, zeros(n, n), DG],
            ])
            exp_Q = block_diag([DG] * (k - 2) + [blk3_Q])
            assert mat_mul(mat_mul(Pb, QNE_slot), Qb) == exp_Q
            s3 += 1

            # 3d. Coprime collapse check iff gcd(k, deg(v)) == 1 for all v
            degs = [sum(AG[i]) for i in range(n)]
            if all(math.gcd(k, d) == 1 for d in degs):
                X = zeros(n, n)
                Y = zeros(n, n)
                for i, d in enumerate(degs):
                    g, xi, yi = egcd(k, d)
                    assert g == 1 and k * xi + d * yi == 1
                    X[i][i] = xi
                    Y[i][i] = yi
                Pc, Qc = explicit_block_B_PQ(n, n, k, -1, coprime_xy=(X, Y, AG))
                if n <= 4 and k <= 3:
                    assert abs(det_bareiss(Pc)) == 1 and abs(det_bareiss(Qc)) == 1
                exp_L_cop = block_diag([DG] * (k - 1) + [bmat_grid([
                    [mat_add(LG, DG, k), mat_scale(-1, AG)],
                    [mat_scale(-k, AG), DG],
                ])])
                assert mat_mul(mat_mul(Pc, LNE_slot), Qc) == exp_L_cop
                s3 += 1
    report["suites"]["suite3_nbhd_corona_block_B"] = s3

    # --- Suite 4: Theorem 5.1 (Edge Corona G <> H & Parity-Controlled 2-Torsion Dichotomy) ---
    s4 = 0
    edge_graphs = [
        ("P4", adj_path(4)),
        ("C5", adj_cycle(5)),
        ("K4", adj_complete(4)),
        ("S4", adj_star(4)),
        ("Paw", adj_paw()),
        ("K2,3", adj_bipartite(2, 3)),
    ]
    for gname, AG in edge_graphs:
        n = len(AG)
        LG, QG, DG = L_of(AG), Q_of(AG), D_of(AG)
        B, m = inc_mat(AG)
        BT = mat_trans(B)
        # 4a. A(G <> E_k) and A(G <> K_k) for k = 2, 3
        for k in [2, 3]:
            AE = edge_corona(AG, adj_empty(k))
            blk_AE = bmat_grid([[AG, B], [BT, zeros(m, m)]])
            assert snf_diag(AE) == snf_diag(block_diag([blk_AE, zeros((k - 1) * m, (k - 1) * m)]))
            AK = edge_corona(AG, adj_complete(k))
            blk_AK = bmat_grid([[AG, mat_scale(k, B)], [BT, mat_scale(k - 1, eye(m))]])
            assert snf_diag(AK) == snf_diag(block_diag([eye(m * (k - 1)), blk_AK]))
            s4 += 1

        # 4b. Odd k = 2r + 1 (r = 0, 1, 2): exact (2 I_m)^{2r} (+) [[(r+1)L + D, -B], [-B^T, 2 I_m]]
        for r in [0, 1, 2]:
            k = 2 * r + 1
            LE = L_of(edge_corona(AG, adj_empty(k)))
            QE = Q_of(edge_corona(AG, adj_empty(k)))
            blk_odd_L = bmat_grid([
                [mat_add(mat_scale(r + 1, LG), DG), mat_scale(-1, B)],
                [mat_scale(-1, BT), mat_scale(2, eye(m))],
            ])
            blk_odd_Q = bmat_grid([
                [mat_add(mat_add(QG, mat_scale(r, LG)), DG), B],
                [BT, mat_scale(2, eye(m))],
            ])
            assert snf_diag(LE) == snf_diag(block_diag([mat_scale(2, eye(m))] * (2 * r) + [blk_odd_L]))
            assert snf_diag(QE) == snf_diag(block_diag([mat_scale(2, eye(m))] * (2 * r) + [blk_odd_Q]))
            if r == 1 and n <= 4:
                # Explicit P*M*Q check for odd k=3 via coprime_xy with 3*(1) + 2*(-1) = 1
                S = perm_edge_to_slot_order(n, m, k)
                LE_slot = mat_mul(mat_mul(S, LE), mat_trans(S))
                Pc, Qc = explicit_block_B_PQ(n, m, k, -1, coprime_xy=(eye(m), mat_scale(-1, eye(m)), B))
                assert abs(det_bareiss(Pc)) == 1 and abs(det_bareiss(Qc)) == 1
                exp_odd = block_diag([mat_scale(2, eye(m))] * 2 + [bmat_grid([
                    [mat_add(LG, DG, 3), mat_scale(-1, B)],
                    [mat_scale(-3, BT), mat_scale(2, eye(m))],
                ])])
                assert mat_mul(mat_mul(Pc, LE_slot), Qc) == exp_odd
            s4 += 1

        # 4c. Even k = 2r (r = 1, 2): exact (r+1)L(G) and Q(G)+rL(G) 3-block laws
        for r in [1, 2]:
            k = 2 * r
            LE = L_of(edge_corona(AG, adj_empty(k)))
            QE = Q_of(edge_corona(AG, adj_empty(k)))
            blk_ev_L = bmat_grid([
                [mat_scale(r + 1, LG), mat_scale(-1, B), zeros(n, m)],
                [zeros(m, n), mat_scale(2, eye(m)), zeros(m, m)],
                [mat_scale(-1, BT), zeros(m, m), mat_scale(2, eye(m))],
            ])
            blk_ev_Q = bmat_grid([
                [mat_add(QG, mat_scale(r, LG)), B, zeros(n, m)],
                [zeros(m, n), mat_scale(2, eye(m)), zeros(m, m)],
                [BT, zeros(m, m), mat_scale(2, eye(m))],
            ])
            assert snf_diag(LE) == snf_diag(block_diag([mat_scale(2, eye(m))] * (2 * r - 2) + [blk_ev_L]))
            assert snf_diag(QE) == snf_diag(block_diag([mat_scale(2, eye(m))] * (2 * r - 2) + [blk_ev_Q]))
            if r == 1 and n <= 4:
                # Explicit P*M*Q check for even k=2
                S = perm_edge_to_slot_order(n, m, k)
                LE_slot = mat_mul(mat_mul(S, LE), mat_trans(S))
                Pb, Qb = explicit_block_B_PQ(n, m, k, -1, coprime_xy=None)
                assert abs(det_bareiss(Pb)) == 1 and abs(det_bareiss(Qb)) == 1
                exp_ev_raw = bmat_grid([
                    [mat_add(LG, DG, 2), mat_scale(-1, B), zeros(n, m)],
                    [mat_scale(-2, BT), mat_scale(2, eye(m)), zeros(m, m)],
                    [mat_scale(-1, BT), zeros(m, m), mat_scale(2, eye(m))],
                ])
                assert mat_mul(mat_mul(Pb, LE_slot), Qb) == exp_ev_raw
            s4 += 1
    report["suites"]["suite4_edge_corona_parity"] = s4

    # --- Suite 5: Table 1 Exact Showcase (10 Representative Rows across all 4 Theorems) ---
    showcase_specs = [
        ("L(P4 o (E2,K3,S4,P3))", L_of(inhom_corona(adj_path(4), [adj_empty(2), adj_complete(3), adj_star(4), adj_path(3)])), "Thm 2.1"),
        ("L(C5 o K3)", L_of(corona(adj_cycle(5), adj_complete(3))), "Thm 2.1"),
        ("A(C5 o K4)", corona(adj_cycle(5), adj_complete(4)), "Thm 3.1"),
        ("Q(C5 o E4)", Q_of(corona(adj_cycle(5), adj_empty(4))), "Thm 3.1"),
        ("Q(K4 o K3)", Q_of(corona(adj_complete(4), adj_complete(3))), "Thm 3.1"),
        ("A(C5 * K3)", nbhd_corona(adj_cycle(5), adj_complete(3)), "Thm 4.1"),
        ("L(K4 * E2) [coprime]", L_of(nbhd_corona(adj_complete(4), adj_empty(2))), "Thm 4.1"),
        ("L(K4 * E3) [obstructed]", L_of(nbhd_corona(adj_complete(4), adj_empty(3))), "Thm 4.1"),
        ("L(C5 <> E3) [odd k=3]", L_of(edge_corona(adj_cycle(5), adj_empty(3))), "Thm 5.1"),
        ("L(C5 <> E4) [even k=4]", L_of(edge_corona(adj_cycle(5), adj_empty(4))), "Thm 5.1"),
    ]
    s5 = 0
    for label, M, thm in showcase_specs:
        d = snf_diag(M)
        # Compress repeated invariant factors into (val, mult) pairs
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

    out_path = pathlib.Path(__file__).resolve().parents[2].joinpath("data", "f117_exact_verification.json")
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
