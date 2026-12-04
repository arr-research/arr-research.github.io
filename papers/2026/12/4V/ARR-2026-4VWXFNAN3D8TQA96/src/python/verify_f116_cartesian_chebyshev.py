#!/usr/bin/env python3
"""
Exact zero-float, zero-true-division verifier for Frontier F116
(ARR-2026-4VWXFNAN3D8TQA96):
"Universal Integral Smith Normal Forms of Cartesian Graph Products:
 Chebyshev Path and Cycle Collapse, Star/Clique Polynomial Factorizations,
 Rectangular Rook's Graphs, and Generalized Ladder Laws"

Self-AST-audited: AST_FLOATS = 0, AST_DIVS = 0.
"""

import ast
import json
from collections import Counter
from math import gcd
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
    return floats, divs


def snf_diag(M: list[list[int]]) -> list[int]:
    """Exact Euclidean integer Smith Normal Form diagonal."""
    A = [row[:] for row in M]
    m, n = len(A), len(A[0])
    i = j = 0
    while i < m and j < n:
        best = None
        for r in range(i, m):
            for c in range(j, n):
                v = abs(A[r][c])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, r, c)
        if best is None:
            break
        _, pr, pc = best
        A[i], A[pr] = A[pr], A[i]
        for r in range(m):
            A[r][j], A[r][pc] = A[r][pc], A[r][j]
        if A[i][j] < 0:
            A[i] = [-x for x in A[i]]
        changed = True
        while changed:
            changed = False
            for r in range(i + 1, m):
                if A[r][j] != 0:
                    q = A[r][j] // A[i][j]
                    for c in range(j, n):
                        A[r][c] -= q * A[i][c]
                    if A[r][j] != 0:
                        A[i], A[r] = A[r], A[i]
                        if A[i][j] < 0:
                            A[i] = [-x for x in A[i]]
                        changed = True
                        break
            if changed:
                continue
            for c in range(j + 1, n):
                if A[i][c] != 0:
                    q = A[i][c] // A[i][j]
                    for r in range(i, m):
                        A[r][c] -= q * A[r][j]
                    if A[i][c] != 0:
                        for r in range(m):
                            A[r][j], A[r][c] = A[r][c], A[r][j]
                        if A[i][j] < 0:
                            A[i] = [-x for x in A[i]]
                        changed = True
                        break
            if changed:
                continue
            p = A[i][j]
            found = None
            for r in range(i + 1, m):
                for c in range(j + 1, n):
                    if A[r][c] % p != 0:
                        found = (r, c)
                        break
                if found:
                    break
            if found:
                r, _ = found
                for col in range(j, n):
                    A[i][col] += A[r][col]
                changed = True
        i += 1
        j += 1
    return [A[k][k] for k in range(min(m, n))]


def snf_of_diag(vals: list[int]) -> list[int]:
    n = len(vals)
    return snf_diag([[vals[i] if i == j else 0 for j in range(n)] for i in range(n)])


def det_exact(M: list[list[int]]) -> int:
    n = len(M)
    if n == 0:
        return 1
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = -1
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    sw = r
                    break
            if sw == -1:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * piv - A[i][k] * A[k][j]
                assert num % prev == 0
                A[i][j] = num // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


def eye(n: int) -> list[list[int]]:
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def mat_neg(A: list[list[int]]) -> list[list[int]]:
    return [[-x for x in row] for row in A]


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[r][t] * B[t][c] for t in range(k)) for c in range(n)] for r in range(m)]


def mat_add(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    return [[A[r][c] + B[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def mat_sub(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    return [[A[r][c] - B[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def add_shift(M: list[list[int]], c: int) -> list[list[int]]:
    return [[M[r][col] + (c if r == col else 0) for col in range(len(M))] for r in range(len(M))]


def kron(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    return [[A[i // mb][j // nb] * B[i % mb][j % nb] for j in range(na * nb)] for i in range(ma * mb)]


def block_diag(mats: list[list[list[int]]]) -> list[list[int]]:
    tot = sum(len(M) for M in mats)
    R = [[0] * tot for _ in range(tot)]
    off = 0
    for M in mats:
        sz = len(M)
        for r in range(sz):
            for c in range(sz):
                R[off + r][off + c] = M[r][c]
        off += sz
    return R


def block2(B11, B12, B21, B22):
    n = len(B11)
    R = [[0] * (2 * n) for _ in range(2 * n)]
    for r in range(n):
        for c in range(n):
            R[r][c] = B11[r][c]
            R[r][n + c] = B12[r][c]
            R[n + r][c] = B21[r][c]
            R[n + r][n + c] = B22[r][c]
    return R


def cheb_u_scalar(k: int, x: int) -> int:
    if k < 0:
        return 0
    if k == 0:
        return 1
    u0, u1 = 1, x
    for _ in range(1, k):
        u0, u1 = u1, x * u1 - u0
    return u1


def cheb_U(k: int, X: list[list[int]]) -> list[list[int]]:
    n = len(X)
    if k < 0:
        return [[0] * n for _ in range(n)]
    if k == 0:
        return eye(n)
    if k == 1:
        return [row[:] for row in X]
    U0, U1 = eye(n), [row[:] for row in X]
    for _ in range(2, k + 1):
        U0, U1 = U1, mat_sub(mat_mul(X, U1), U0)
    return U1


def alq_from_edges(n: int, edges: list[tuple[int, int]]):
    A = [[0] * n for _ in range(n)]
    for u, v in edges:
        A[u][v] = A[v][u] = 1
    deg = [sum(row) for row in A]
    L = [[(deg[i] if i == j else 0) - A[i][j] for j in range(n)] for i in range(n)]
    Q = [[(deg[i] if i == j else 0) + A[i][j] for j in range(n)] for i in range(n)]
    return A, L, Q


def path_edges(m: int) -> list[tuple[int, int]]:
    return [(i, i + 1) for i in range(m - 1)]


def cycle_edges(m: int) -> list[tuple[int, int]]:
    return [(i, (i + 1) % m) for i in range(m)]


def star_edges(m: int) -> list[tuple[int, int]]:
    return [(0, i) for i in range(1, m)]


def clique_edges(m: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(m) for j in range(i + 1, m)]


def snf_aI_bJ(m: int, a: int, b: int) -> list[int]:
    if a == 0:
        return [abs(b)] + [0] * (m - 1)
    g = gcd(abs(a), abs(b))
    return [g] + [abs(a)] * (m - 2) + [abs(a * (a + m * b)) // g]


def explicit_path_PQ(m: int, A: list[list[int]]):
    """
    Construct explicit P, Q in GL_{m*n}(Z) (det = +-1) realizing Theorem 2.1 for A(G [] P_m):
      P * A(G [] P_m) * Q = I_{(m-1)*n} (+) U_m(A).
    """
    n = len(A)
    N = m * n
    P = eye(N)
    Q = eye(N)

    def b_row_add(dst: int, src: int, C: list[list[int]]):
        s_rows = [P[src * n + t][:] for t in range(n)]
        for i in range(n):
            for c in range(N):
                P[dst * n + i][c] += sum(C[i][t] * s_rows[t][c] for t in range(n))

    def b_col_add(dst: int, src: int, C: list[list[int]]):
        s_cols = [[Q[row][src * n + t] for t in range(n)] for row in range(N)]
        for row in range(N):
            for j in range(n):
                Q[row][dst * n + j] += sum(s_cols[row][t] * C[t][j] for t in range(n))

    # Work on live matrix M = P * M0 * Q to eliminate subdiagonal pivots (k, k-1) = I_n for k = 1..m-1
    AP, _, _ = alq_from_edges(m, path_edges(m))
    M = mat_add(kron(eye(m), A), kron(AP, eye(n)))

    def get_blk(Mcur, br, bc):
        return [[Mcur[br * n + r][bc * n + c] for c in range(n)] for r in range(n)]

    # Eliminate bottom-up along superdiagonal pivots (k, k+1) = I_n for k = 0..m-2:
    # Step k: pivot is M[k, k+1] = I_n; clear M[0..m-1 \ {k}, k+1] and M[k, 0..m-1 \ {k+1}]
    for k in range(m - 1):
        # First clear rows r != k in block-col k+1 using block-row k
        for r in range(m):
            if r == k:
                continue
            B = get_blk(M, r, k + 1)
            if any(x != 0 for row in B for x in row):
                negB = mat_neg(B)
                b_row_add(r, k, negB)
                M = mat_mul(P, mat_add(kron(eye(m), A), kron(AP, eye(n))))
                M = mat_mul(M, Q)
        # Clear cols c != k+1 in block-row k using block-col k+1
        for c in range(m):
            if c == k + 1:
                continue
            B = get_blk(M, k, c)
            if any(x != 0 for row in B for x in row):
                negB = mat_neg(B)
                b_col_add(c, k + 1, negB)
                M = mat_mul(P, mat_add(kron(eye(m), A), kron(AP, eye(n))))
                M = mat_mul(M, Q)
    # Now M has I_n at (k, k+1) for k=0..m-2 and (-1)^{m-1} U_m(A) at (m-1, 0)!
    # Adjust sign on last row block if (m-1) is odd so (m-1, 0) is +U_m(A)
    if (m - 1) % 2 == 1:
        for i in range(n):
            for c in range(N):
                P[(m - 1) * n + i][c] = -P[(m - 1) * n + i][c]
    # Permute block-cols [1, 2, ..., m-1, 0] so I_n blocks sit on diagonal 0..m-2 and U_m(A) sits at (m-1, m-1)
    c_blocks = list(range(1, m)) + [0]
    c_perm = [b * n + t for b in c_blocks for t in range(n)]
    Q_out = [[Q[row][idx] for idx in c_perm] for row in range(N)]
    return P, Q_out


def explicit_star_PQ(m: int, M0: list[list[int]], M1: list[list[int]], s: int):
    """
    Construct explicit P, Q in GL_{m*n}(Z) (det = +-1) realizing Theorem 4.1(i) for m >= 3,
    commuting M0, M1, and s in {+1, -1}:
      P * StarBlock(m, M0, M1, s) * Q = I_{2n} (+) M1^{m-3} (+) M1 * (M0 * M1 - (m-1)*I_n).
    """
    assert m >= 3 and s in (1, -1)
    n = len(M0)
    N = m * n
    # Build StarBlock
    AS, _, _ = alq_from_edges(m, star_edges(m))
    S0 = [[0] * N for _ in range(N)]
    for r in range(n):
        for c in range(n):
            S0[r][c] = M0[r][c]
    for b in range(1, m):
        for r in range(n):
            for c in range(n):
                S0[b * n + r][b * n + c] = M1[r][c]
            S0[r][b * n + r] = s
            S0[b * n + r][r] = s

    P = eye(N)
    Q = eye(N)

    def b_row_add(dst: int, src: int, C: list[list[int]]):
        s_rows = [P[src * n + t][:] for t in range(n)]
        for i in range(n):
            for c in range(N):
                P[dst * n + i][c] += sum(C[i][t] * s_rows[t][c] for t in range(n))

    def b_col_add(dst: int, src: int, C: list[list[int]]):
        s_cols = [[Q[row][src * n + t] for t in range(n)] for row in range(N)]
        for row in range(N):
            for j in range(n):
                Q[row][dst * n + j] += sum(s_cols[row][t] * C[t][j] for t in range(n))

    In = eye(n)
    negIn = mat_neg(In)
    neg_sM0 = [[-s * x for x in row] for row in M0]
    neg_sM1 = [[-s * x for x in row] for row in M1]

    # Step 1: subtract block-row 1 from block-rows 2..m-1; subtract block-col 1 from block-cols 2..m-1
    for b in range(2, m):
        b_row_add(b, 1, negIn)
        b_col_add(b, 1, negIn)
    # Step 2: clear (0, 0) = M0 using (1, 0) = s I_n, then clear row 1 using col 0
    b_row_add(0, 1, neg_sM0)
    b_col_add(1, 0, neg_sM1)
    for b in range(2, m):
        b_col_add(b, 0, [[s * x for x in row] for row in M1])
    # Step 3: add col 1 to cols 2..m-1 so row 0 becomes (0, s(I - M0 M1), sI, ..., sI)
    #         and row b (2..m-1) becomes (0, -M1, 0, ..., M1 at col b, ..., 0)
    for b in range(2, m):
        b_col_add(b, 1, In)
    # Step 4: for b = 3..m-1, subtract col 2 from col b, add row b to row 2, and add col b to col 1
    #         so blocks 3..m-1 decouple completely as M1^{\oplus(m-3)}!
    for b in range(3, m):
        b_col_add(b, 2, negIn)
        b_row_add(2, b, In)
        b_col_add(1, b, In)
    # Step 5: pivot on (0, 2) = s I_n to decouple second I_n and leave M1(M0 M1 - (m-1)I_n) at (2, 1)
    b_row_add(2, 0, neg_sM1)
    I_minus_M0M1 = mat_sub(In, mat_mul(M0, M1))
    b_col_add(1, 2, mat_neg(I_minus_M0M1))
    # Multiply row 0 and row 1 by s so both I_n pivots are +I_n:
    if s == -1:
        for b in (0, 1):
            for i in range(n):
                for c in range(N):
                    P[b * n + i][c] = -P[b * n + i][c]
    # Permute block-rows: [1, 0, 3..m-1, 2] and block-cols: [0, 2, 3..m-1, 1]
    r_blocks = [1, 0] + list(range(3, m)) + [2]
    c_blocks = [0, 2] + list(range(3, m)) + [1]
    r_perm = [b * n + t for b in r_blocks for t in range(n)]
    c_perm = [b * n + t for b in c_blocks for t in range(n)]
    P_out = [P[idx] for idx in r_perm]
    Q_out = [[Q[row][idx] for idx in c_perm] for row in range(N)]
    return S0, P_out, Q_out


def summarize_snf(s: list[int]) -> dict[str, int]:
    return {str(k): v for k, v in sorted(Counter(s).items())}


def main() -> None:
    this_file = Path(__file__).resolve()
    ast_floats, ast_divs = ast_audit(this_file)
    assert ast_floats == 0 and ast_divs == 0, f"AST audit failed: floats={ast_floats}, divs={ast_divs}"

    # Base graphs
    base_graphs = {
        "P4": alq_from_edges(4, path_edges(4)),
        "C5": alq_from_edges(5, cycle_edges(5)),
        "House": alq_from_edges(5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]),
    }

    # ------------------------------------------------------------------
    # SUITE 1: Universal Chebyshev Path Collapse A, L, Q (Theorem 2.1)
    # ------------------------------------------------------------------
    s1_records = []
    for gname, (A, L, Q) in base_graphs.items():
        n = len(A)
        for m in [2, 3, 4, 5]:
            AP, LP, QP = alq_from_edges(m, path_edges(m))
            A_GP = mat_add(kron(eye(m), A), kron(AP, eye(n)))
            L_GP = mat_add(kron(eye(m), L), kron(LP, eye(n)))
            Q_GP = mat_add(kron(eye(m), Q), kron(QP, eye(n)))
            assert snf_diag(A_GP) == [1] * ((m - 1) * n) + snf_diag(cheb_U(m, A))
            assert snf_diag(L_GP) == [1] * ((m - 1) * n) + snf_diag(mat_mul(L, cheb_U(m - 1, add_shift(L, 2))))
            assert snf_diag(Q_GP) == [1] * ((m - 1) * n) + snf_diag(mat_mul(Q, cheb_U(m - 1, add_shift(Q, 2))))
            # Explicitly verify P * A(G [] P_m) * Q == I_{(m-1)n} (+) U_m(A) on small sizes
            exact_pmq = False
            if m <= 4 and gname in ("P4", "C5"):
                P_mat, Q_mat = explicit_path_PQ(m, A)
                assert abs(det_exact(P_mat)) == 1 and abs(det_exact(Q_mat)) == 1
                assert mat_mul(mat_mul(P_mat, A_GP), Q_mat) == block_diag([eye((m - 1) * n), cheb_U(m, A)])
                exact_pmq = True
            s1_records.append({"graph": gname, "m": m, "dim": m * n, "exact_PMQ": exact_pmq})

    # Grid adjacency nullity gcd(a+1, b+1) - 1 across 15 rectangular grids P_a [] P_b
    grid_records = []
    for a in [2, 3, 4, 5, 6]:
        Aa, _, _ = alq_from_edges(a, path_edges(a))
        for b in [3, 5, 7]:
            s_red = snf_diag(cheb_U(b, Aa))
            null_val = s_red.count(0)
            assert null_val == gcd(a + 1, b + 1) - 1
            grid_records.append({"a": a, "b": b, "nullity": null_val, "reduced_snf": s_red})
    s1_count = len(s1_records) * 3 + len(grid_records)  # 36 + 15 = 51

    # ------------------------------------------------------------------
    # SUITE 2: Universal 2n x 2n Chebyshev Cycle Collapse A, L, Q (Theorem 3.1)
    # ------------------------------------------------------------------
    s2_records = []
    for gname, (A, L, Q) in base_graphs.items():
        n = len(A)
        for m in [3, 4, 5]:
            AC, LC, QC = alq_from_edges(m, cycle_edges(m))
            A_GC = mat_add(kron(eye(m), A), kron(AC, eye(n)))
            L_GC = mat_add(kron(eye(m), L), kron(LC, eye(n)))
            Q_GC = mat_add(kron(eye(m), Q), kron(QC, eye(n)))
            for kind, M_GC, Y in [
                ("A", A_GC, mat_neg(A)),
                ("L", L_GC, add_shift(L, 2)),
                ("Q", Q_GC, mat_neg(add_shift(Q, 2))),
            ]:
                C2 = block2(
                    mat_neg(mat_add(Y, cheb_U(m - 3, Y))),
                    mat_add(eye(n), cheb_U(m - 2, Y)),
                    mat_add(eye(n), cheb_U(m - 2, Y)),
                    mat_neg(cheb_U(m - 1, Y)),
                )
                assert snf_diag(M_GC) == [1] * ((m - 2) * n) + snf_diag(C2)
            s2_records.append({"graph": gname, "m": m, "dim": m * n})
    s2_count = len(s2_records) * 3  # 27

    # ------------------------------------------------------------------
    # SUITE 3: Universal Star (Cubic) & Clique (Quadratic) Factorizations (Theorem 4.1)
    # ------------------------------------------------------------------
    s3_records = []
    for gname, (A, L, Q) in base_graphs.items():
        n = len(A)
        # Star products m = 3, 4, 5 (with explicit P*M*Q verification!)
        for m in [3, 4, 5]:
            for kind, M0, M1, s_val, poly_exp in [
                ("A", A, A, 1, mat_mul(A, add_shift(mat_mul(A, A), -(m - 1)))),
                ("L", add_shift(L, m - 1), add_shift(L, 1), -1, mat_mul(mat_mul(L, add_shift(L, 1)), add_shift(L, m))),
                ("Q", add_shift(Q, m - 1), add_shift(Q, 1), 1, mat_mul(mat_mul(Q, add_shift(Q, 1)), add_shift(Q, m))),
            ]:
                S0, P_s, Q_s = explicit_star_PQ(m, M0, M1, s_val)
                assert abs(det_exact(P_s)) == 1 and abs(det_exact(Q_s)) == 1
                RHS = block_diag([eye(2 * n)] + [M1] * (m - 3) + [poly_exp])
                assert mat_mul(mat_mul(P_s, S0), Q_s) == RHS
            s3_records.append({"family": "star", "graph": gname, "m": m, "exact_PMQ": True})
        # Clique products m = 2, 3, 4
        for m in [2, 3, 4]:
            AK, LK, QK = alq_from_edges(m, clique_edges(m))
            A_GK = mat_add(kron(eye(m), A), kron(AK, eye(n)))
            L_GK = mat_add(kron(eye(m), L), kron(LK, eye(n)))
            Q_GK = mat_add(kron(eye(m), Q), kron(QK, eye(n)))
            Am1 = add_shift(A, -1)
            LpM = add_shift(L, m)
            QpM2 = add_shift(Q, m - 2)
            assert snf_diag(A_GK) == snf_diag(block_diag([eye(n)] + [Am1] * (m - 2) + [mat_mul(Am1, add_shift(A, m - 1))]))
            assert snf_diag(L_GK) == snf_diag(block_diag([eye(n)] + [LpM] * (m - 2) + [mat_mul(L, LpM)]))
            assert snf_diag(Q_GK) == snf_diag(block_diag([eye(n)] + [QpM2] * (m - 2) + [mat_mul(QpM2, add_shift(Q, 2 * m - 2))]))
            s3_records.append({"family": "clique", "graph": gname, "m": m})
    s3_count = len(s3_records) * 3  # 18 * 3 = 54? Wait: 9 star + 9 clique = 18 -> *3 = 54!

    # ------------------------------------------------------------------
    # SUITE 4: Rectangular Rook's Graphs, Generalized Ladders & Clique-Stars (Theorem 5.1)
    # ------------------------------------------------------------------
    s4_rook = []
    for a in range(2, 6):
        AKa, LKa, QKa = alq_from_edges(a, clique_edges(a))
        for b in range(2, 6):
            AKb, LKb, QKb = alq_from_edges(b, clique_edges(b))
            A_ab = mat_add(kron(eye(b), AKa), kron(AKb, eye(a)))
            L_ab = mat_add(kron(eye(b), LKa), kron(LKb, eye(a)))
            Q_ab = mat_add(kron(eye(b), QKa), kron(QKb, eye(a)))
            predA = snf_of_diag([1] * a + snf_aI_bJ(a, -2, 1) * (b - 2) + snf_aI_bJ(a, -2 * (b - 2), a + b - 4))
            predL = snf_of_diag([1] * a + snf_aI_bJ(a, a + b, -1) * (b - 2) + [a + b] + [a * (a + b)] * (a - 2) + [0])
            predQ = snf_of_diag(
                [1] * a + snf_aI_bJ(a, a + b - 4, 1) * (b - 2) + snf_aI_bJ(a, (a + b - 4) * (a + 2 * b - 4), 3 * a + 3 * b - 8)
            )
            assert snf_diag(A_ab) == predA and snf_diag(L_ab) == predL and snf_diag(Q_ab) == predQ
            s4_rook.append({"a": a, "b": b, "n": a * b})

    s4_ladder = []
    for a in [2, 3, 4, 5]:
        _, LKa, _ = alq_from_edges(a, clique_edges(a))
        for m in [2, 3, 4, 5]:
            _, LPm, _ = alq_from_edges(m, path_edges(m))
            L_KP = mat_add(kron(eye(m), LKa), kron(LPm, eye(a)))
            u = cheb_u_scalar(m - 1, a + 2)
            pred = [1] * ((m - 1) * a) + [u] + [a * u] * (a - 2) + [0]
            assert snf_diag(L_KP) == pred
            s4_ladder.append({"a": a, "m": m, "U_val": u})

    s4_kstar = []
    for a in [2, 3, 4, 5]:
        _, LKa, _ = alq_from_edges(a, clique_edges(a))
        for m in [3, 4, 5]:
            _, LSm, _ = alq_from_edges(m, star_edges(m))
            L_KS = mat_add(kron(eye(m), LKa), kron(LSm, eye(a)))
            pred = [1] * (2 * a + m - 3) + [a + 1] * ((m - 3) * (a - 1)) + [(a + 1) * (a + m)] + [a * (a + 1) * (a + m)] * (a - 2) + [0]
            assert snf_diag(L_KS) == pred
            s4_kstar.append({"a": a, "m": m})
    s4_count = len(s4_rook) + len(s4_ladder) + len(s4_kstar)  # 16 + 16 + 12 = 44

    # ------------------------------------------------------------------
    # SUITE 5: Table 1 Showcase Explicit Assertions (10 rows)
    # ------------------------------------------------------------------
    def make_prod(n1, e1, n2, e2, which):
        A1, L1, Q1 = alq_from_edges(n1, e1)
        A2, L2, Q2 = alq_from_edges(n2, e2)
        M1 = {"A": A1, "L": L1, "Q": Q1}[which]
        M2 = {"A": A2, "L": L2, "Q": Q2}[which]
        return mat_add(kron(eye(n2), M1), kron(M2, eye(n1)))

    u3_5 = cheb_u_scalar(3, 5)   # U_3(5) = 115
    u4_4 = cheb_u_scalar(4, 4)   # U_4(4) = 209
    showcase_specs = [
        ("P_2 [] P_5, L (Ladder)", make_prod(2, path_edges(2), 5, path_edges(5), "L"), [1] * 8 + [u4_4, 0]),
        ("K_3 [] P_4, L", make_prod(3, clique_edges(3), 4, path_edges(4), "L"), [1] * 9 + [u3_5, 3 * u3_5, 0]),
        ("K_4 [] S_5, L", make_prod(4, clique_edges(4), 5, star_edges(5), "L"), [1] * 10 + [5] * 6 + [45, 180, 180, 0]),
        ("K_3 [] K_4, A", make_prod(3, clique_edges(3), 4, clique_edges(4), "A"), [1] * 6 + [2] * 4 + [4, 20]),
        ("K_3 [] K_4, L", make_prod(3, clique_edges(3), 4, clique_edges(4), "L"), [1] * 5 + [7] * 4 + [28, 84, 0]),
        ("K_3 [] K_4, Q", make_prod(3, clique_edges(3), 4, clique_edges(4), "Q"), snf_of_diag([1] * 3 + snf_aI_bJ(3, 3, 1) * 2 + snf_aI_bJ(3, 21, 13))),
        ("K_4 [] K_6, L", make_prod(4, clique_edges(4), 6, clique_edges(6), "L"), [1] * 8 + [10] * 9 + [20, 20, 60, 60, 120, 120, 0]),
        ("P_3 [] P_5, A (Grid)", make_prod(3, path_edges(3), 5, path_edges(5), "A"), [1] * 12 + [1, 1, 0]),
        ("C_5 [] P_4, A", make_prod(5, cycle_edges(5), 4, path_edges(4), "A"), [1] * 15 + snf_diag(cheb_U(4, alq_from_edges(5, cycle_edges(5))[0]))),
        ("C_5 [] C_4, L (Torus)", make_prod(5, cycle_edges(5), 4, cycle_edges(4), "L"), [1] * 10 + snf_diag(
            block2(
                mat_neg(mat_add(add_shift(alq_from_edges(5, cycle_edges(5))[1], 2), cheb_U(1, add_shift(alq_from_edges(5, cycle_edges(5))[1], 2)))),
                mat_add(eye(5), cheb_U(2, add_shift(alq_from_edges(5, cycle_edges(5))[1], 2))),
                mat_add(eye(5), cheb_U(2, add_shift(alq_from_edges(5, cycle_edges(5))[1], 2))),
                mat_neg(cheb_U(3, add_shift(alq_from_edges(5, cycle_edges(5))[1], 2))),
            )
        )),
    ]
    s5_records = []
    for label, mat, exp in showcase_specs:
        act = snf_diag(mat)
        assert act == exp, f"Showcase fail {label}: {act} != {exp}"
        s5_records.append({"label": label, "dim": len(mat), "snf_counts": summarize_snf(act), "snf": act})
    s5_count = len(s5_records)

    total = s1_count + s2_count + s3_count + s4_count + s5_count
    out = {
        "paper_id": "ARR-2026-4VWXFNAN3D8TQA96",
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "suite_counts": {
            "S1_path_chebyshev_and_grids": s1_count,
            "S2_cycle_2n_chebyshev": s2_count,
            "S3_star_and_clique_products": s3_count,
            "S4_rook_ladder_cliquestar": s4_count,
            "S5_table1_showcase": s5_count,
            "total": total,
        },
        "all_passed": True,
        "suite1_path": s1_records,
        "suite1_grids": grid_records,
        "suite2_cycle": s2_records,
        "suite3_star_clique": s3_records,
        "suite4_rook": s4_rook,
        "suite4_ladder": s4_ladder,
        "suite4_kstar": s4_kstar,
        "suite5_showcase": s5_records,
    }
    out_path = this_file.parents[2].joinpath("data", "f116_exact_verification.json")
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"AST_FLOATS={ast_floats} | AST_DIVS={ast_divs} | S1={s1_count} | S2={s2_count} | "
        f"S3={s3_count} | S4={s4_count} | S5_T1={s5_count} | TOTAL={total} | ALL_PASSED=True"
    )


if __name__ == "__main__":
    main()
