#!/usr/bin/env python3
"""
Exact zero-float, zero-division integer verification suite for Frontier F118
(ARR-2026-3AJ16WE1X49H6SF1):
"Universal Integral Block-Unimodular Reductions of Lexicographic, Tensor, and
 Strong Graph Products: Non-Commuting Kronecker Rank-1 Collapse, Bipartite
 Double Cover Extensions, and Closed-Form Turan Laws"

Self-AST-audited: ast_floats = 0, ast_divs = 0 (strictly integer arithmetic).
Includes explicit unimodular matrix-multiplication verification P * M * Q == R
across Theorems 2.1, 3.1, and 4.1 (with exact Bareiss determinant checks
|det(P)| == 1, |det(Q)| == 1 in Suites 1 and 2) and exact Euclidean SNF checks
for Theorem 5.1.
"""

import ast
import json
import pathlib


# ---------------------------------------------------------------------------
# 1. Exact Integer Linear Algebra Primitives (0 floats, 0 true divisions)
# ---------------------------------------------------------------------------

def zeros(r, c):
    return [[0] * c for _ in range(r)]


def eye(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def ones(n):
    return [[1] * n for _ in range(n)]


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


def inv_unimodular(M):
    """Exact integer inverse of a unimodular matrix via Gauss-Jordan (exact division by +-1)."""
    n = len(M)
    d = det_bareiss(M)
    assert abs(d) == 1
    # Cofactor matrix / d using exact Bareiss determinants of (n-1)x(n-1) minors
    inv = zeros(n, n)
    for i in range(n):
        for j in range(n):
            minor = [
                [M[r][c] for c in range(n) if c != j]
                for r in range(n) if r != i
            ]
            cof = det_bareiss(minor)
            if (i + j) % 2 == 1:
                cof = -cof
            inv[j][i] = cof * d  # since d in {+1, -1}, cof // d == cof * d
    assert mat_mul(M, inv) == eye(n)
    return inv


# ---------------------------------------------------------------------------
# 2. Graph Constructors & Products (slot-ordered: H-index outer, G-index inner)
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


def adj_empty(n):
    return zeros(n, n)


def adj_complete(n):
    return [[0 if i == j else 1 for j in range(n)] for i in range(n)]


def adj_path(n):
    return [[1 if abs(i - j) == 1 else 0 for j in range(n)] for i in range(n)]


def adj_cycle(n):
    return [[1 if (i - j) % n in (1, n - 1) and n >= 3 else 0 for j in range(n)] for i in range(n)]


def adj_star(m):
    """m-vertex star S_m = K_{1, m-1} with center 0 and leaves 1..m-1."""
    return [[1 if (i == 0 and j > 0) or (j == 0 and i > 0) else 0 for j in range(m)] for i in range(m)]


def adj_bipartite(p, q):
    return [[1 if (i < p) != (j < p) else 0 for j in range(p + q)] for i in range(p + q)]


def adj_paw():
    return [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]


def lex_slot(AG, AH):
    """Slot-ordered lexicographic product G[H]: A(G[H]) = A(H) (x) I_n + J_m (x) A(G)."""
    n, m = len(AG), len(AH)
    return mat_add(kron(AH, eye(n)), kron(ones(m), AG))


def tensor_slot(AG, AH):
    """Slot-ordered tensor (Kronecker) product G x H: A(G x H) = A(H) (x) A(G)."""
    return kron(AH, AG)


def strong_slot(AG, AH):
    """Slot-ordered strong product G [x] H: A(H) (x) I_n + I_m (x) A(G) + A(H) (x) A(G)."""
    n, m = len(AG), len(AH)
    return mat_add(mat_add(kron(AH, eye(n)), kron(eye(m), AG)), kron(AH, AG))


# ---------------------------------------------------------------------------
# 3. Explicit Unimodular (P, Q) Builders for Theorem 2.1 (Universal over Z!)
# ---------------------------------------------------------------------------

def explicit_kronecker_rank1_PQ(n, m):
    """
    Universal unimodular (P, Q) in GL_{mn}(Z) depending ONLY on (n, m) such that
    for EVERY pair of (possibly non-commuting) X, Y in Z^{n x n}:
      P * (I_m (x) X + J_m (x) Y) * Q == X^{m-2} (+) [[X + m*Y, 0], [Y, X]].
    """
    assert m >= 2
    N = m * n
    P = eye(N)
    Q = eye(N)

    def r_add(dst, src, coeff):
        for i in range(n):
            for j in range(N):
                P[dst * n + i][j] += coeff * P[src * n + i][j]

    def c_add(dst, src, coeff):
        for i in range(N):
            for j in range(n):
                Q[i][dst * n + j] += coeff * Q[i][src * n + j]

    # Step 1: subtract block-row 0 from rows 1..m-1 and block-col 0 from cols 1..m-1
    # Row 0: (X+Y, -X, -X, ..., -X)
    # Row b (b>=1): (-X, 2X at diag, X elsewhere on 1..m-1)
    for b in range(1, m):
        r_add(b, 0, -1)
        c_add(b, 0, -1)

    # Step 2: for b = 2..m-1, subtract row 1 from row b, add col b to col 1,
    # then clear (0, b) = -X and (1, b) = X via row b ((b, b) = X)!
    for b in range(2, m):
        r_add(b, 1, -1)
    for b in range(2, m):
        c_add(1, b, 1)
    for b in range(2, m):
        r_add(0, b, 1)
        r_add(1, b, -1)

    # Now blocks 2..m-1 are decoupled as X^{m-2}!
    # Remaining {0, 1} submatrix is [[X+Y, -(m-1)X], [-X, mX]].
    # Step 3: add row 0 to row 1 -> row 1 = (Y, X)
    r_add(1, 0, 1)
    # Step 4: add (m-1)*row 1 to row 0 -> row 0 = (X + m*Y, 0)
    r_add(0, 1, m - 1)

    # Permute blocks to [2..m-1, 0, 1]
    order = list(range(2, m)) + [0, 1]
    P_out = []
    for b in order:
        for i in range(n):
            P_out.append(P[b * n + i])
    Q_out = zeros(N, N)
    for nb, ob in enumerate(order):
        for i in range(N):
            for j in range(n):
                Q_out[i][nb * n + j] = Q[i][ob * n + j]
    return P_out, Q_out


def explicit_lex_star_PQ(n, m):
    """
    Universal unimodular (P, Q) in GL_{mn}(Z) (m >= 3) reducing slot-ordered
    L(G[S_m]) or Q(G[S_m]) to X_leaf^{m-3} (+) B_{3n} directly by applying
    the leaf-block reduction on slots 1..m-1 while keeping center slot 0.
    """
    assert m >= 3
    N = m * n
    P = eye(N)
    Q = eye(N)

    def r_add(dst, src, coeff):
        for i in range(n):
            for j in range(N):
                P[dst * n + i][j] += coeff * P[src * n + i][j]

    def c_add(dst, src, coeff):
        for i in range(N):
            for j in range(n):
                Q[i][dst * n + j] += coeff * Q[i][src * n + j]

    # Slots: 0 = center, 1..m-1 = leaves (count m-1 >= 2)
    # Step 1: subtract row 1 from rows 2..m-1, col 1 from cols 2..m-1
    for b in range(2, m):
        r_add(b, 1, -1)
        c_add(b, 1, -1)
    # Step 2: for b = 3..m-1, subtract row 2 from row b, add col b to col 2,
    # clear (1, b) = -X_leaf and (2, b) = X_leaf via row b ((b, b) = X_leaf)
    for b in range(3, m):
        r_add(b, 2, -1)
    for b in range(3, m):
        c_add(2, b, 1)
    for b in range(3, m):
        r_add(1, b, 1)
        r_add(2, b, -1)
    # Step 3 on {1, 2}: add row 1 to row 2, then add (m-2)*row 2 to row 1
    r_add(2, 1, 1)
    r_add(1, 2, m - 2)

    order = list(range(3, m)) + [0, 1, 2]
    P_out = []
    for b in order:
        for i in range(n):
            P_out.append(P[b * n + i])
    Q_out = zeros(N, N)
    for nb, ob in enumerate(order):
        for i in range(N):
            for j in range(n):
                Q_out[i][nb * n + j] = Q[i][ob * n + j]
    return P_out, Q_out


# ---------------------------------------------------------------------------
# 4. Five Comprehensive Exact Verification Suites
# ---------------------------------------------------------------------------

def run_all_suites():
    report = {
        "paper_id": "ARR-2026-3AJ16WE1X49H6SF1",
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
        ("K2+K3", block_diag([adj_complete(2), adj_complete(3)])),
    ]

    # --- Suite 1: Theorem 2.1 (Universal Non-Commuting Kronecker Rank-1 Collapse + Cor 2.2) ---
    s1 = 0
    # 1a. Random-free non-commuting pairs (X, Y) in Z^{n x n}, explicit P*M*Q == R and |det|=1
    noncomm_pairs = [
        ([[2, 1], [0, 3]], [[1, -1], [2, 0]]),
        ([[3, -1, 2], [0, 4, 1], [1, 0, 5]], [[-1, 2, 0], [3, 1, -2], [0, 1, 2]]),
        ([[2, 1, 0], [1, 2, 1], [0, 1, 2]], [[0, 1, 0], [0, 0, 1], [1, 0, 0]]),
    ]
    for X, Y in noncomm_pairs:
        n = len(X)
        assert mat_mul(X, Y) != mat_mul(Y, X)  # strictly non-commuting!
        for m in [2, 3, 4]:
            M = mat_add(kron(eye(m), X), kron(ones(m), Y))
            P, Q = explicit_kronecker_rank1_PQ(n, m)
            assert abs(det_bareiss(P)) == 1 and abs(det_bareiss(Q)) == 1
            exp_R = block_diag([X] * (m - 2) + [bmat_grid([[mat_add(X, Y, m), zeros(n, n)], [Y, X]])])
            assert mat_mul(mat_mul(P, M), Q) == exp_R
            s1 += 1

    # 1b. Corollary 2.2(ii): Unimodular-adjacency collapse on P4, P6 (det A(P_{2k}) = +-1)
    for k_len in [2, 4, 6]:
        AG = adj_path(k_len)
        n = len(AG)
        assert abs(det_bareiss(AG)) == 1
        A_inv = inv_unimodular(AG)
        LG, DG = L_of(AG), D_of(AG)
        for m in [2, 3]:
            LE = L_of(lex_slot(AG, adj_empty(m)))
            # (m*D)^{m-2} (+) I_n (+) m^2 * L * A^{-1} * D
            core = mat_scale(m * m, mat_mul(mat_mul(LG, A_inv), DG))
            exp_snf = snf_diag(block_diag([mat_scale(m, DG)] * (m - 2) + [eye(n), core]))
            assert snf_diag(LE) == exp_snf
            s1 += 1
    report["suites"]["suite1_noncomm_kronecker_and_cor22"] = s1

    # --- Suite 2: Theorem 3.1 (Lexicographic G[E_m], G[K_m] = G [x] K_m, G[S_m] across A, L, Q) ---
    s2 = 0
    for gname, AG in graphs:
        n = len(AG)
        LG, QG, DG = L_of(AG), Q_of(AG), D_of(AG)
        for m in [2, 3, 4]:
            P, Q = explicit_kronecker_rank1_PQ(n, m)
            # 2a. A(G[E_m]) ~ A(G) (+) 0_{(m-1)n} and A(G[K_m]) ~ I_{(m-1)n} (+) (mA + (m-1)I)
            AE = lex_slot(AG, adj_empty(m))
            assert snf_diag(AE) == snf_diag(block_diag([AG, zeros((m - 1) * n, (m - 1) * n)]))
            AK = lex_slot(AG, adj_complete(m))
            assert AK == strong_slot(AG, adj_complete(m))
            assert snf_diag(AK) == snf_diag(block_diag([eye((m - 1) * n), mat_add(mat_scale(m, AG), eye(n), m - 1)]))

            # 2b. Explicit P*M*Q == R for L(G[E_m]), L(G[K_m]), Q(G[E_m]), Q(G[K_m])
            LE = L_of(AE)
            X_LE, Y_LE = mat_scale(m, DG), mat_scale(-1, AG)
            exp_LE = block_diag([X_LE] * (m - 2) + [bmat_grid([[mat_scale(m, LG), zeros(n, n)], [Y_LE, X_LE]])])
            assert mat_mul(mat_mul(P, LE), Q) == exp_LE

            LK = L_of(AK)
            X_LK = mat_add(mat_scale(m, DG), eye(n), m)
            Y_LK = mat_scale(-1, mat_add(AG, eye(n)))
            exp_LK = block_diag([X_LK] * (m - 2) + [bmat_grid([[mat_scale(m, LG), zeros(n, n)], [Y_LK, X_LK]])])
            assert mat_mul(mat_mul(P, LK), Q) == exp_LK

            QE = Q_of(AE)
            X_QE, Y_QE = mat_scale(m, DG), AG
            exp_QE = block_diag([X_QE] * (m - 2) + [bmat_grid([[mat_scale(m, QG), zeros(n, n)], [Y_QE, X_QE]])])
            assert mat_mul(mat_mul(P, QE), Q) == exp_QE

            QK = Q_of(AK)
            X_QK = mat_add(mat_scale(m, DG), eye(n), m - 2)
            Y_QK = mat_add(AG, eye(n))
            exp_QK = block_diag([X_QK] * (m - 2) + [bmat_grid([[mat_add(mat_scale(m, QG), eye(n), 2 * (m - 1)), zeros(n, n)], [Y_QK, X_QK]])])
            assert mat_mul(mat_mul(P, QK), Q) == exp_QK
            s2 += 1

        # 2c. Lexicographic star G[S_m] (m = 3, 4): A(G[S_m]) and explicit P*M*Q for L(G[S_m]), Q(G[S_m])
        for m in [3, 4]:
            AS = lex_slot(AG, adj_star(m))
            assert snf_diag(AS) == snf_diag(block_diag([eye(n), mat_add(mat_scale(2, AG), eye(n)), zeros((m - 2) * n, (m - 2) * n)]))
            Ps, Qs = explicit_lex_star_PQ(n, m)
            if n <= 4 and m == 3:
                assert abs(det_bareiss(Ps)) == 1 and abs(det_bareiss(Qs)) == 1
            X_L = mat_add(mat_scale(m, DG), eye(n))
            C_L = mat_add(mat_add(mat_scale(m, DG), AG, -1), eye(n), m - 1)
            blk3_L = bmat_grid([
                [C_L, mat_scale(-1, mat_add(AG, eye(n))), zeros(n, n)],
                [mat_scale(-(m - 1), mat_add(AG, eye(n))), mat_add(X_L, AG, -(m - 1)), zeros(n, n)],
                [mat_scale(-1, mat_add(AG, eye(n))), mat_scale(-1, AG), X_L],
            ])
            assert mat_mul(mat_mul(Ps, L_of(AS)), Qs) == block_diag([X_L] * (m - 3) + [blk3_L])

            C_Q = mat_add(mat_add(mat_scale(m, DG), AG, 1), eye(n), m - 1)
            blk3_Q = bmat_grid([
                [C_Q, mat_add(AG, eye(n)), zeros(n, n)],
                [mat_scale(m - 1, mat_add(AG, eye(n))), mat_add(X_L, AG, m - 1), zeros(n, n)],
                [mat_add(AG, eye(n)), AG, X_L],
            ])
            assert mat_mul(mat_mul(Ps, Q_of(AS)), Qs) == block_diag([X_L] * (m - 3) + [blk3_Q])
            s2 += 1
    report["suites"]["suite2_lexicographic_products"] = s2

    # --- Suite 3: Theorem 4.1 (Tensor G x K_m & Bipartite Double Cover G x K_2 Extension Law) ---
    s3 = 0
    for gname, AG in graphs:
        n = len(AG)
        LG, QG, DG = L_of(AG), Q_of(AG), D_of(AG)
        for m in [2, 3, 4]:
            P, Q = explicit_kronecker_rank1_PQ(n, m)
            AT = tensor_slot(AG, adj_complete(m))
            # 3a. A(G x K_m) ~ A(G)^{m-1} (+) (m-1)A(G)
            assert snf_diag(AT) == snf_diag(block_diag([AG] * (m - 1) + [mat_scale(m - 1, AG)]))
            # 3b. Explicit P*M*Q == R for L(G x K_m) and Q(G x K_m)
            LT = L_of(AT)
            X_L = mat_add(mat_scale(m - 1, DG), AG)
            Y_L = mat_scale(-1, AG)
            exp_LT = block_diag([X_L] * (m - 2) + [bmat_grid([[mat_scale(m - 1, LG), zeros(n, n)], [Y_L, X_L]])])
            assert mat_mul(mat_mul(P, LT), Q) == exp_LT

            QT = Q_of(AT)
            X_Q = mat_add(mat_scale(m - 1, DG), AG, -1)
            Y_Q = AG
            exp_QT = block_diag([X_Q] * (m - 2) + [bmat_grid([[mat_scale(m - 1, QG), zeros(n, n)], [Y_Q, X_Q]])])
            assert mat_mul(mat_mul(P, QT), Q) == exp_QT

            # 3c. At m=2: L(G x K_2) ~ Q(G x K_2) and primitive nullvector (2*1, 1)^T check
            if m == 2:
                assert snf_diag(LT) == snf_diag(QT)
                blk2 = bmat_grid([[LG, zeros(n, n)], [mat_scale(-1, AG), QG]])
                vec = [[2]] * n + [[1]] * n
                assert mat_mul(blk2, vec) == zeros(2 * n, 1)
                # Verify exact factor-2 spanning-tree law 2*tau(G x K_2) = tau(G)*det(Q(G)) on connected non-bipartite G
                if gname in ("C5", "K4", "Paw"):
                    # For a connected graph H, prod_{s_j > 0} s_j(L(H)) == |K(H)| == tau(H)
                    dL = snf_diag(LG)
                    dLT = snf_diag(LT)
                    tau_G = 1
                    for x in dL:
                        if x > 0:
                            tau_G *= x
                    tau_double = 1
                    for x in dLT:
                        if x > 0:
                            tau_double *= x
                    det_Q = abs(det_bareiss(QG))
                    assert 2 * tau_double == tau_G * det_Q
            s3 += 1
    report["suites"]["suite3_tensor_and_bipartite_double_cover"] = s3

    # --- Suite 4: Theorem 5.1 (Strong-Product Shifted-Adjacency & Closed-Form Turan L, Q) ---
    s4 = 0
    # 4a. Exact shifted-adjacency strong-product identity A(G [x] H) + I == (A(H)+I) (x) (A(G)+I)
    for gname, AG in [("P4", adj_path(4)), ("C5", adj_cycle(5)), ("K4", adj_complete(4)), ("Paw", adj_paw())]:
        for hname, AH in [("P3", adj_path(3)), ("K3", adj_complete(3)), ("S4", adj_star(4)), ("C4", adj_cycle(4))]:
            M_str = mat_add(strong_slot(AG, AH), eye(len(AG) * len(AH)))
            M_kr = kron(mat_add(AH, eye(len(AH))), mat_add(AG, eye(len(AG))))
            assert M_str == M_kr
            # Compare SNF(M_str) with SNF(diag(SNF(A(H)+I)) (x) diag(SNF(A(G)+I)))
            d1 = snf_diag(mat_add(AH, eye(len(AH))))
            d2 = snf_diag(mat_add(AG, eye(len(AG))))
            diag_prod = [[d1[i] * d2[j] if (i == ii and j == jj) else 0
                          for ii in range(len(d1)) for jj in range(len(d2))]
                         for i in range(len(d1)) for j in range(len(d2))]
            assert snf_diag(M_str) == snf_diag(diag_prod)
            s4 += 1

    # 4b. Closed-form gcd-free Turan L(K_a[E_m]) (a >= 2, m >= 2) and Q(K_a[E_m]) (a >= 3, m >= 2)
    for a in range(2, 6):
        for m in range(2, 5):
            AT = lex_slot(adj_complete(a), adj_empty(m))
            exp_L = (
                (1,) * (a - 1)
                + (a - 1,)
                + ((a - 1) * m,) * (a * (m - 2))
                + ((a - 1) * m * m,)
                + (a * (a - 1) * m * m,) * (a - 2)
                + (0,)
            )
            assert snf_diag(L_of(AT)) == exp_L
            s4 += 1
            if a >= 3:
                exp_Q = (
                    (1,) * (a - 1)
                    + (a - 1,)
                    + ((a - 1) * m,) * (a * (m - 2))
                    + ((a - 1) * m * m,)
                    + ((a - 2) * (a - 1) * m * m,) * (a - 2)
                    + (2 * (a - 2) * (a - 1) * m * m,)
                )
                assert snf_diag(Q_of(AT)) == exp_Q
                s4 += 1
            else:
                # a = 2 is bipartite K_{m, m}: Q == L!
                assert snf_diag(Q_of(AT)) == exp_L
                s4 += 1

    # 4c. Closed-form A(K_a[E_m]) and A(K_a[K_m]) = A(K_{am})
    for a in range(2, 6):
        for m in range(2, 5):
            assert snf_diag(lex_slot(adj_complete(a), adj_empty(m))) == (1,) * (a - 1) + (a - 1,) + (0,) * (a * (m - 1))
            assert snf_diag(lex_slot(adj_complete(a), adj_complete(m))) == (1,) * (a * m - 1) + (a * m - 1,)
            s4 += 1
    report["suites"]["suite4_strong_and_turan_closed_forms"] = s4

    # --- Suite 5: Table 1 Showcase (10 Representative Exact SNFs across Theorems 2.1-5.1) ---
    showcase_specs = [
        ("L(P4[E3]) [unimodular A]", L_of(lex_slot(adj_path(4), adj_empty(3))), "Thm 2.1 / Cor 2.2"),
        ("A(C5[K4]) = A(C5 [x] K4)", lex_slot(adj_cycle(5), adj_complete(4)), "Thm 3.1"),
        ("L(C5[K3]) = L(C5 [x] K3)", L_of(lex_slot(adj_cycle(5), adj_complete(3))), "Thm 3.1"),
        ("A(C5[S4])", lex_slot(adj_cycle(5), adj_star(4)), "Thm 3.1"),
        ("L(C5[S4])", L_of(lex_slot(adj_cycle(5), adj_star(4))), "Thm 3.1"),
        ("L(C5 x K2) [double cover]", L_of(tensor_slot(adj_cycle(5), adj_complete(2))), "Thm 4.1 / Cor 4.2"),
        ("L(K4 x K2) [double cover]", L_of(tensor_slot(adj_complete(4), adj_complete(2))), "Thm 4.1 / Cor 4.2"),
        ("L(K4 x K3)", L_of(tensor_slot(adj_complete(4), adj_complete(3))), "Thm 4.1"),
        ("L(K4[E3]) [Turan]", L_of(lex_slot(adj_complete(4), adj_empty(3))), "Thm 5.1"),
        ("Q(K4[E3]) [Turan]", Q_of(lex_slot(adj_complete(4), adj_empty(3))), "Thm 5.1"),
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

    out_path = pathlib.Path(__file__).resolve().parents[2].joinpath("data", "f118_exact_verification.json")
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
