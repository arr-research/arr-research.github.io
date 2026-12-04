#!/usr/bin/env python3
"""
Exact zero-float, zero-true-division verifier for Frontier F114
(ARR-2026-5AHVZ4F0J29WDREP):
"Universal Integral Smith Normal Forms of Distance Laplacians and Distance
 Signless Laplacians: Twin-Module Compression, Diameter-2 Join Congruence,
 Multipartite/Split Laws, and Paley Conference Rigidity"

Self-AST-audited: AST_FLOATS = 0, AST_DIVS = 0.
"""

import ast
import json
from collections import deque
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
    """Exact Euclidean integer Smith Normal Form diagonal (non-negative, divisibility-ordered)."""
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


def snf_of_diag_list(vals: list[int]) -> list[int]:
    n = len(vals)
    M = [[vals[i] if i == j else 0 for j in range(n)] for i in range(n)]
    return snf_diag(M)


def det_exact(M: list[list[int]]) -> int:
    """Exact Bareiss fraction-free integer determinant."""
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


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[r][t] * B[t][c] for t in range(k)) for c in range(n)] for r in range(m)]


def mat_T(A: list[list[int]]) -> list[list[int]]:
    return [[A[r][c] for r in range(len(A))] for c in range(len(A[0]))]


def dist_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if d[w] == -1:
                    d[w] = d[u] + 1
                    q.append(w)
        assert all(x >= 0 for x in d), "Graph must be connected"
        D[s] = d
    return D


def dl_dq_matrices(n: int, edges: list[tuple[int, int]]) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[int]]:
    D = dist_matrix(n, edges)
    tr = [sum(row) for row in D]
    DL = [[(tr[i] if i == j else 0) - D[i][j] for j in range(n)] for i in range(n)]
    DQ = [[(tr[i] if i == j else 0) + D[i][j] for j in range(n)] for i in range(n)]
    return DL, DQ, D, tr


def laplacian_complement(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [[0] * n for _ in range(n)]
    for u, v in edges:
        adj[u][v] = adj[v][u] = 1
    Lbar = [[0] * n for _ in range(n)]
    for i in range(n):
        deg_bar = 0
        for j in range(n):
            if i != j and adj[i][j] == 0:
                Lbar[i][j] = -1
                deg_bar += 1
        Lbar[i][i] = deg_bar
    return Lbar


def signless_laplacian_complement(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [[0] * n for _ in range(n)]
    for u, v in edges:
        adj[u][v] = adj[v][u] = 1
    Qbar = [[0] * n for _ in range(n)]
    for i in range(n):
        deg_bar = 0
        for j in range(n):
            if i != j and adj[i][j] == 0:
                Qbar[i][j] = 1
                deg_bar += 1
        Qbar[i][i] = deg_bar
    return Qbar


def vp(x: int, p: int) -> int:
    if x == 0:
        return -1
    x = abs(x)
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def prime_factors(n: int) -> list[int]:
    n = abs(n)
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def build_twin_blowup(base_n: int, base_edges: list[tuple[int, int]], specs: list[tuple[int, bool]]):
    offsets = []
    cur = 0
    for m, _ in specs:
        offsets.append(cur)
        cur += m
    N = cur
    edges = []
    for u, v in base_edges:
        for i in range(specs[u][0]):
            for j in range(specs[v][0]):
                edges.append((offsets[u] + i, offsets[v] + j))
    for u, (m, is_clq) in enumerate(specs):
        if is_clq:
            for i in range(m):
                for j in range(i + 1, m):
                    edges.append((offsets[u] + i, offsets[u] + j))
    return N, edges, offsets


def local_twin_unimodular(m: int) -> tuple[list[list[int]], list[list[int]]]:
    """
    Construct explicit P, Q in GL_m(Z) (det = +-1) realizing Theorem 2.1 on a twin block of size m >= 2:
      P * (alpha I_m -+ c J_m) * Q = diag(alpha I_{m-2}) (+) [[-m*alpha, alpha], [alpha, -+c]],
      while preserving the coupling vector 1_m as (0, ..., 0, 1)^T on both left and right!
    Order of output coords: (m-2 split coords, aux coord, rep coord).
    """
    assert m >= 2
    # Start from identity I_m and track left P and right Q on indices 0..m-1 (rep is index m-1):
    P = [[1 if r == c else 0 for c in range(m)] for r in range(m)]
    Q = [[1 if r == c else 0 for c in range(m)] for r in range(m)]

    def row_add(dst: int, src: int, mult: int):
        for c in range(m):
            P[dst][c] += mult * P[src][c]

    def col_add(dst: int, src: int, mult: int):
        for r in range(m):
            Q[r][dst] += mult * Q[r][src]

    def row_neg(dst: int):
        for c in range(m):
            P[dst][c] = -P[dst][c]

    # Step 1: subtract row m-1 from rows 0..m-2; subtract col m-1 from cols 0..m-2
    for i in range(m - 1):
        row_add(i, m - 1, -1)
        col_add(i, m - 1, -1)
    # Step 2: subtract row 0 from rows 1..m-2; add cols 1..m-2 to col 0
    for i in range(1, m - 1):
        row_add(i, 0, -1)
        col_add(0, i, 1)
    # Step 3: eliminate cols 1..m-2 from row 0 (subtract rows 1..m-2) and from row m-1 (add rows 1..m-2)
    for i in range(1, m - 1):
        row_add(0, i, -1)
        row_add(m - 1, i, 1)
    # Step 4: add row 0 to row m-1 so (m-1, 0) becomes +alpha and (m-1, m-1) becomes -+c
    row_add(m - 1, 0, 1)
    # Step 5: negate row 0 so 2x2 block on (0, m-1) is symmetric [[-m*alpha, alpha], [alpha, -+c]]
    row_neg(0)
    # Step 6: permute rows and cols so split indices 1..m-2 come first, then aux=0, then rep=m-1
    perm = list(range(1, m - 1)) + [0, m - 1]
    P_perm = [P[r] for r in perm]
    Q_perm = [[Q[r][c] for c in perm] for r in range(m)]
    return P_perm, Q_perm


def compressed_twin_matrix(base_n: int, base_edges: list[tuple[int, int]], specs: list[tuple[int, bool]], sign_Q: bool):
    D_base = dist_matrix(base_n, base_edges)
    t = []
    for u, (m_u, is_clq) in enumerate(specs):
        c_u = 1 if is_clq else 2
        tu = (m_u - 1) * c_u + sum(specs[v][0] * D_base[u][v] for v in range(base_n) if v != u)
        t.append(tu)
    diag_split = []
    core_idx = []
    for u, (m_u, is_clq) in enumerate(specs):
        c_u = 1 if is_clq else 2
        alpha = (t[u] - c_u) if sign_Q else (t[u] + c_u)
        if m_u == 1:
            core_idx.append((u, "single"))
        else:
            diag_split.extend([alpha] * (m_u - 2))
            core_idx.append((u, "aux"))
            core_idx.append((u, "rep"))
    C = len(core_idx)
    M = [[0] * C for _ in range(C)]
    pos = {item: idx for idx, item in enumerate(core_idx)}
    for u, (m_u, is_clq) in enumerate(specs):
        c_u = 1 if is_clq else 2
        alpha = (t[u] - c_u) if sign_Q else (t[u] + c_u)
        if m_u == 1:
            p = pos[(u, "single")]
            M[p][p] = t[u]
        else:
            pa, pr = pos[(u, "aux")], pos[(u, "rep")]
            M[pa][pa] = -m_u * alpha
            M[pa][pr] = alpha
            M[pr][pa] = alpha
            M[pr][pr] = c_u if sign_Q else -c_u
    for u in range(base_n):
        pu = pos[(u, "single")] if specs[u][0] == 1 else pos[(u, "rep")]
        for v in range(base_n):
            if u == v:
                continue
            pv = pos[(v, "single")] if specs[v][0] == 1 else pos[(v, "rep")]
            M[pu][pv] = D_base[u][v] if sign_Q else -D_base[u][v]
    S_len = len(diag_split)
    Full = [[0] * (S_len + C) for _ in range(S_len + C)]
    for i, a in enumerate(diag_split):
        Full[i][i] = a
    for r in range(C):
        for c in range(C):
            Full[S_len + r][S_len + c] = M[r][c]
    return Full, diag_split, M


def build_kfold_join(graphs: list[tuple[int, list[tuple[int, int]]]]):
    offsets = []
    cur = 0
    for n_i, _ in graphs:
        offsets.append(cur)
        cur += n_i
    N = cur
    edges = []
    for idx, (n_i, e_i) in enumerate(graphs):
        off = offsets[idx]
        for u, v in e_i:
            edges.append((off + u, off + v))
    for i in range(len(graphs)):
        for j in range(i + 1, len(graphs)):
            for u in range(graphs[i][0]):
                for v in range(graphs[j][0]):
                    edges.append((offsets[i] + u, offsets[j] + v))
    return N, edges, offsets


def pred_split_dl(a: int, b: int) -> list[int]:
    n = a + b
    if a == 1:
        return [1] + [2 * b + 1] * (b - 1) + [0] if b >= 1 else [0]
    if b == 1:
        return [1] + [a + 1] * (a - 1) + [0]
    g = gcd(a, b)
    r = min(a - 2, b - 2)
    M = max(a - 2, b - 2)
    u = n if a >= b else (n + b)
    lcm_val = (n * (n + b)) // g
    return [1, 1] + [g] * r + [u] * (M - r) + [lcm_val] * r + [n * (n + b), 0]


def pred_balanced_dl(k: int, m: int) -> list[int]:
    return (
        [1] * (k - 1)
        + [k + 1]
        + [(k + 1) * m] * (k * (m - 2))
        + [(k + 1) * m * m]
        + [k * (k + 1) * m * m] * (k - 2)
        + [0]
    )


def pred_balanced_dq(k: int, m: int) -> list[int]:
    a = (k + 1) * m - 4
    b = (k + 2) * m - 4
    h = gcd(4, k + 1)
    H = gcd(4, (k + 1) * m)
    return (
        [1] * (k - 1)
        + [h]
        + [a] * (k * (m - 2))
        + [(H // h) * a]
        + [a * b] * (k - 2)
        + [(2 * (a + 2) // H) * a * b]
    )


def paley_prime_edges(q: int) -> list[tuple[int, int]]:
    qr = set((x * x) % q for x in range(1, q))
    return [(i, j) for i in range(q) for j in range(i + 1, q) if (j - i) % q in qr]


def paley_prime_square_edges(p: int, non_sq: int) -> list[tuple[int, int]]:
    elems = [(a, b) for a in range(p) for b in range(p)]

    def mul(u, v):
        return ((u[0] * v[0] + non_sq * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

    qr = set(mul(e, e) for e in elems if e != (0, 0))
    q = p * p
    return [
        (i, j)
        for i in range(q)
        for j in range(i + 1, q)
        if ((elems[j][0] - elems[i][0]) % p, (elems[j][1] - elems[i][1]) % p) in qr
    ]


def main() -> None:
    this_file = Path(__file__).resolve()
    ast_floats, ast_divs = ast_audit(this_file)
    assert ast_floats == 0 and ast_divs == 0, f"AST audit failed: floats={ast_floats}, divs={ast_divs}"

    # ------------------------------------------------------------------
    # SUITE 1: Universal Twin-Module Compression (Theorem 2.1)
    # ------------------------------------------------------------------
    P3 = (3, [(0, 1), (1, 2)])
    P4 = (4, [(0, 1), (1, 2), (2, 3)])
    P5 = (5, [(0, 1), (1, 2), (2, 3), (3, 4)])
    C4 = (4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    C5 = (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])
    C6 = (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)])
    K2 = (2, [(0, 1)])
    K3 = (3, [(0, 1), (1, 2), (0, 2)])
    Fork = (4, [(0, 1), (0, 2), (0, 3)])

    s1_cases = [
        ("K2_split_3_4", K2, [(3, True), (4, False)]),
        ("K2_bipart_4_5", K2, [(4, False), (5, False)]),
        ("K2_clq_3_3", K2, [(3, True), (3, True)]),
        ("P3_mixed_a", P3, [(3, False), (2, True), (4, False)]),
        ("P3_mixed_b", P3, [(4, True), (1, False), (3, True)]),
        ("P4_diam3_a", P4, [(3, False), (2, True), (4, False), (1, True)]),
        ("P4_diam3_b", P4, [(2, True), (3, True), (2, False), (3, False)]),
        ("P4_diam3_c", P4, [(4, False), (1, True), (1, True), (4, False)]),
        ("P5_diam4_a", P5, [(3, True), (1, False), (2, False), (2, True), (3, False)]),
        ("P5_diam4_b", P5, [(2, False), (3, False), (1, True), (3, True), (2, False)]),
        ("C4_blowup_a", C4, [(3, False), (2, True), (3, False), (2, True)]),
        ("C5_blowup_a", C5, [(3, True), (2, False), (3, False), (1, True), (2, True)]),
        ("C6_diam3_a", C6, [(2, False), (2, True), (2, False), (1, True), (2, True), (2, False)]),
        ("K3_multipart", K3, [(3, False), (4, False), (5, False)]),
        ("Fork_double_star", Fork, [(1, True), (4, False), (3, False), (3, True)]),
    ]
    s1_records = []
    for name, (bn, be), specs in s1_cases:
        N, edges, offsets = build_twin_blowup(bn, be, specs)
        DL, DQ, D, _ = dl_dq_matrices(N, edges)
        diam = max(max(row) for row in D)
        FL, _, _ = compressed_twin_matrix(bn, be, specs, False)
        FQ, _, _ = compressed_twin_matrix(bn, be, specs, True)
        # Also explicitly construct global block-diagonal P_glob, Q_glob in GL_N(Z) and check exact matrix equality!
        P_glob = [[0] * N for _ in range(N)]
        Q_glob = [[0] * N for _ in range(N)]
        for u, (m_u, _) in enumerate(specs):
            off = offsets[u]
            if m_u == 1:
                P_glob[off][off] = 1
                Q_glob[off][off] = 1
            else:
                Pu, Qu = local_twin_unimodular(m_u)
                assert abs(det_exact(Pu)) == 1 and abs(det_exact(Qu)) == 1
                for r in range(m_u):
                    for c in range(m_u):
                        P_glob[off + r][off + c] = Pu[r][c]
                        Q_glob[off + r][off + c] = Qu[r][c]
        # Verify exact matrix equivalence via P_glob * M * Q_glob (up to coordinate permutation matching FL/FQ)
        # Build coordinate permutation from block order to (all split coords, then core coords)
        split_pos = []
        core_pos = []
        for u, (m_u, _) in enumerate(specs):
            off = offsets[u]
            if m_u == 1:
                core_pos.append(off)
            else:
                split_pos.extend(range(off, off + m_u - 2))
                core_pos.extend([off + m_u - 2, off + m_u - 1])
        order = split_pos + core_pos
        P_ord = [P_glob[r] for r in order]
        Q_ord = [[Q_glob[r][c] for c in order] for r in range(N)]
        assert mat_mul(mat_mul(P_ord, DL), Q_ord) == FL, f"Exact DL unimodular fail on {name}"
        assert mat_mul(mat_mul(P_ord, DQ), Q_ord) == FQ, f"Exact DQ unimodular fail on {name}"
        sDL = snf_diag(DL)
        sDQ = snf_diag(DQ)
        assert sDL == snf_diag(FL) and sDQ == snf_diag(FQ)
        s1_records.append({"name": name, "n": N, "diam": diam, "dl_snf": sDL, "dq_snf": sDQ, "exact_unimodular": True})
    s1_count = len(s1_records) * 2  # both DL and DQ verified explicitly via P*M*Q = F

    # ------------------------------------------------------------------
    # SUITE 2: Diameter-<=2 Complement Duality & k-Fold Join Congruence (Theorem 3.1)
    # ------------------------------------------------------------------
    E2 = (2, [])
    E3 = (3, [])
    K1 = (1, [])
    s2_joins = [
        ("K1 v C5 (W6)", [K1, C5]),
        ("K1 v P5", [K1, P5]),
        ("K2 v C4", [K2, C4]),
        ("K2 v P4", [K2, P4]),
        ("C4 v P3", [C4, P3]),
        ("P4 v C5", [P4, C5]),
        ("P3 v P4", [P3, P4]),
        ("E3 v C4", [E3, C4]),
        ("C4 v P3 v K2", [C4, P3, K2]),
        ("P3 v P3 v E2", [P3, P3, E2]),
        ("K2 v K2 v P4", [K2, K2, P4]),
        ("K1 v P3 v C4 v E2", [K1, P3, C4, E2]),
    ]
    s2_records = []
    for name, comps in s2_joins:
        N, edges, offsets = build_kfold_join(comps)
        DL, DQ, D, _ = dl_dq_matrices(N, edges)
        assert max(max(row) for row in D) <= 2
        Lbar = laplacian_complement(N, edges)
        Qbar = signless_laplacian_complement(N, edges)
        # Check (i) exact matrix identities
        DL_id = [[(N if i == j else 0) - 1 + Lbar[i][j] for j in range(N)] for i in range(N)]
        DQ_id = [[(N - 2 if i == j else 0) + 1 + Qbar[i][j] for j in range(N)] for i in range(N)]
        assert DL == DL_id and DQ == DQ_id
        # Check (ii) exact GL_{N+1}(Z)-congruence: U^T (1 (+) DL) U == B_aug
        OnePlusDL = [[1 if (i == 0 and j == 0) else (DL[i - 1][j - 1] if (i > 0 and j > 0) else 0) for j in range(N + 1)] for i in range(N + 1)]
        U = [[1 if (i == j or i == 0) else 0 for j in range(N + 1)] for i in range(N + 1)]
        assert det_exact(U) == 1
        # Build block diagonal M_diag = (+) (N I_{n_i} + L(bar G_i))
        B_aug = [[0] * (N + 1) for _ in range(N + 1)]
        B_aug[0][0] = 1
        for i in range(1, N + 1):
            B_aug[0][i] = 1
            B_aug[i][0] = 1
        det_prod = 1
        block_diag = [[0] * N for _ in range(N)]
        for idx, (ni, ei) in enumerate(comps):
            off = offsets[idx]
            Lbi = laplacian_complement(ni, ei)
            Mi = [[(N if r == c else 0) + Lbi[r][c] for c in range(ni)] for r in range(ni)]
            det_prod *= det_exact(Mi)
            for r in range(ni):
                for c in range(ni):
                    B_aug[1 + off + r][1 + off + c] = Mi[r][c]
                    block_diag[off + r][off + c] = Mi[r][c]
        assert mat_mul(mat_mul(mat_T(U), OnePlusDL), U) == B_aug
        # Check (iii) exact Jacobian order |K^L(G)| = prod(nonzero SNF of DL) = det_prod // N^2
        sDL = snf_diag(DL)
        assert sDL[-1] == 0
        jac = 1
        for x in sDL[:-1]:
            jac *= x
        assert det_prod % (N * N) == 0 and jac == det_prod // (N * N)
        # Check p-adic decoupling at EVERY prime p not dividing N
        sBlock = snf_diag(block_diag)
        primes_check = [p for p in prime_factors(jac) if N % p != 0]
        for p in primes_check:
            vp_dl = [vp(x, p) for x in sDL[:-1]]
            vp_bl = [vp(x, p) for x in sBlock]
            assert vp_bl[0] == 0 and vp_dl == vp_bl[1:], f"p-adic mismatch at p={p} for {name}"
        s2_records.append({"name": name, "n": N, "k": len(comps), "jacobian_order": jac, "primes_decoupled": primes_check})
    s2_count = len(s2_records) * 2  # congruence + Jacobian/p-adic

    # ------------------------------------------------------------------
    # SUITE 3: Complete Split & Balanced Complete Multipartite Closed Forms (Theorem 4.1)
    # ------------------------------------------------------------------
    s3_split = []
    for a, b in [
        (1, 2), (1, 4), (1, 5), (2, 1), (4, 1),
        (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (3, 5),
        (4, 2), (4, 4), (4, 6), (5, 3), (6, 4), (4, 8), (6, 6),
    ]:
        n = a + b
        edges = [(i, j) for i in range(a) for j in range(i + 1, a)] + [(i, a + j) for i in range(a) for j in range(b)]
        DL, _, _, _ = dl_dq_matrices(n, edges)
        sDL = snf_diag(DL)
        pred = pred_split_dl(a, b)
        assert sDL == pred, f"Split fail K_{a} v E_{b}: {sDL} != {pred}"
        s3_split.append({"a": a, "b": b, "n": n, "dl_snf": sDL})

    s3_balanced = []
    for k in range(2, 7):
        for m in range(2, 7):
            n = k * m
            predL = pred_balanced_dl(k, m)
            predQ = pred_balanced_dq(k, m)
            if n <= 20:
                edges = [
                    (i * m + x, j * m + y)
                    for i in range(k)
                    for j in range(i + 1, k)
                    for x in range(m)
                    for y in range(m)
                ]
                DL, DQ, _, _ = dl_dq_matrices(n, edges)
                sDL, sDQ = snf_diag(DL), snf_diag(DQ)
                mode = "direct_full"
            else:
                # Verified Theorem 2.1 compressed form for large n=24..36
                K_edges = [(i, j) for i in range(k) for j in range(i + 1, k)]
                specs = [(m, False)] * k
                FL, _, _ = compressed_twin_matrix(k, K_edges, specs, False)
                FQ, _, _ = compressed_twin_matrix(k, K_edges, specs, True)
                sDL, sDQ = snf_diag(FL), snf_diag(FQ)
                mode = "twin_compressed"
            assert sDL == predL, f"Balanced DL fail k={k}, m={m}: {sDL} != {predL}"
            assert sDQ == predQ, f"Balanced DQ fail k={k}, m={m}: {sDQ} != {predQ}"
            s3_balanced.append({"k": k, "m": m, "n": n, "h": gcd(4, k + 1), "H": gcd(4, (k + 1) * m), "mode": mode})
    s3_count = len(s3_split) + len(s3_balanced)  # 18 + 25 = 43

    # ------------------------------------------------------------------
    # SUITE 4: Paley & Self-Complementary Conference Rigidity (Theorem 5.1)
    # ------------------------------------------------------------------
    s4_records = []
    for q in [5, 13, 17, 29, 37, 41]:
        edges = paley_prime_edges(q)
        DL, DQ, _, _ = dl_dq_matrices(q, edges)
        mL = (9 * q - 1) // 4
        mQ = (9 * q * q - 37 * q + 36) // 4
        gQ = gcd(mQ, q - 1)
        assert gQ == gcd(mQ, 8)
        # Verify exact integral matrix identities (Theorem 5.1(i))
        B_L = [[(3 * q if i == j else 0) - DL[i][j] for j in range(q)] for i in range(q)]
        RHS_L = [[mL * ((q if i == j else 0) - 1) for j in range(q)] for i in range(q)]
        assert mat_mul(DL, B_L) == RHS_L
        B_Q = [[(3 * q - 6 if i == j else 0) - DQ[i][j] for j in range(q)] for i in range(q)]
        RHS_Q = [[(mQ if i == j else 0) - mL for j in range(q)] for i in range(q)]
        assert mat_mul(DQ, B_Q) == RHS_Q
        # Verify closed-form SNFs (Theorem 5.1(ii)-(iii))
        sDL = snf_diag(DL)
        sDQ = snf_diag(DQ)
        predDL = [1] * ((q - 1) // 2) + [mL] + [q * mL] * ((q - 3) // 2) + [0]
        predDQ = [1] * ((q - 1) // 2) + [gQ] + [mQ] * ((q - 3) // 2) + [(3 * (q - 1) * mQ) // gQ]
        assert sDL == predDL and sDQ == predDQ
        s4_records.append({
            "graph": f"P({q})", "q": q, "q_mod_32": q % 32, "prime_power": False,
            "mL": mL, "mQ": mQ, "gQ": gQ, "dl_closed_ok": True, "dq_closed_ok": True,
        })

    # Prime-power Paley graphs P(9), P(25), P(49)
    for p, non_sq in [(3, 2), (5, 2), (7, 3)]:
        q = p * p
        edges = paley_prime_square_edges(p, non_sq)
        DL, DQ, _, _ = dl_dq_matrices(q, edges)
        mL = (9 * q - 1) // 4
        mQ = (9 * q * q - 37 * q + 36) // 4
        gQ = gcd(mQ, q - 1)
        # Verify exact integral matrix identities (Theorem 5.1(i)) STILL hold for all prime powers!
        B_L = [[(3 * q if i == j else 0) - DL[i][j] for j in range(q)] for i in range(q)]
        RHS_L = [[mL * ((q if i == j else 0) - 1) for j in range(q)] for i in range(q)]
        assert mat_mul(DL, B_L) == RHS_L
        B_Q = [[(3 * q - 6 if i == j else 0) - DQ[i][j] for j in range(q)] for i in range(q)]
        RHS_Q = [[(mQ if i == j else 0) - mL for j in range(q)] for i in range(q)]
        assert mat_mul(DQ, B_Q) == RHS_Q
        sDQ = snf_diag(DQ)
        if q % 3 != 0:
            predDQ = [1] * ((q - 1) // 2) + [gQ] + [mQ] * ((q - 3) // 2) + [(3 * (q - 1) * mQ) // gQ]
            assert sDQ == predDQ, f"Prime-power DQ fail at P({q})"
            dq_ok = True
        else:
            # P(9): sharp 3 | q obstruction -> [1,1,1,1,12,36,108,108,648]
            assert sDQ == [1, 1, 1, 1, 12, 36, 108, 108, 648]
            dq_ok = False
        sDL_info = snf_diag(DL) if q <= 25 else None
        s4_records.append({
            "graph": f"P({q})", "q": q, "q_mod_32": q % 32, "prime_power": True,
            "mL": mL, "mQ": mQ, "gQ": gQ, "dq_closed_ok": dq_ok,
            "dl_snf_sample": sDL_info, "dq_snf_sample": sDQ if q <= 25 else None,
        })
    s4_count = len(s4_records)  # 9

    # ------------------------------------------------------------------
    # SUITE 5: Table 1 Showcase Explicit Assertions
    # ------------------------------------------------------------------
    showcase_specs = [
        ("S_6 = K_1 v E_5", 6, [(0, j) for j in range(1, 6)], pred_split_dl(1, 5), [1, 1, 7, 7, 7, 560]),
        ("K_3 v E_5", 8, [(i, j) for i in range(3) for j in range(i + 1, 3)] + [(i, 3 + j) for i in range(3) for j in range(5)], pred_split_dl(3, 5), [1, 1, 3, 9, 9, 18, 18, 468]),
        ("K_{4,4,4}", 12, [(i * 4 + x, j * 4 + y) for i in range(3) for j in range(i + 1, 3) for x in range(4) for y in range(4)], pred_balanced_dl(3, 4), pred_balanced_dq(3, 4)),
        ("K_{3,3,3,3}", 12, [(i * 3 + x, j * 3 + y) for i in range(4) for j in range(i + 1, 4) for x in range(3) for y in range(3)], pred_balanced_dl(4, 3), pred_balanced_dq(4, 3)),
        ("K_{3,3,3,3,3}", 15, [(i * 3 + x, j * 3 + y) for i in range(5) for j in range(i + 1, 5) for x in range(3) for y in range(3)], pred_balanced_dl(5, 3), pred_balanced_dq(5, 3)),
        ("C_4 v P_3", 7, build_kfold_join([C4, P3])[1], [1, 1, 1, 9, 63, 63, 0], [1, 1, 1, 1, 5, 35, 2520]),
        ("P_4[E_3, K_2, E_4, K_1]", 10, build_twin_blowup(4, P4[1], [(3, False), (2, True), (4, False), (1, True)])[1], None, None),
        ("P(17)", 17, paley_prime_edges(17), [1] * 8 + [38] + [646] * 7 + [0], [1] * 8 + [2] + [502] * 7 + [12048]),
        ("P(41)", 41, paley_prime_edges(41), [1] * 20 + [92] + [3772] * 19 + [0], [1] * 20 + [4] + [3412] * 19 + [102360]),
        ("P(25)", 25, paley_prime_square_edges(5, 2), [1] * 9 + [5] * 3 + [280] * 5 + [1400] * 7 + [0], [1] * 12 + [8] + [1184] * 11 + [10656]),
    ]
    s5_records = []
    for label, n, edges, expL, expQ in showcase_specs:
        DL, DQ, D, _ = dl_dq_matrices(n, edges)
        sDL = snf_diag(DL)
        sDQ = snf_diag(DQ)
        if expL is not None:
            assert sDL == expL, f"Showcase DL fail {label}: {sDL} != {expL}"
        else:
            FL, _, _ = compressed_twin_matrix(4, P4[1], [(3, False), (2, True), (4, False), (1, True)], False)
            assert sDL == snf_diag(FL)
        if expQ is not None:
            assert sDQ == expQ, f"Showcase DQ fail {label}: {sDQ} != {expQ}"
        else:
            FQ, _, _ = compressed_twin_matrix(4, P4[1], [(3, False), (2, True), (4, False), (1, True)], True)
            assert sDQ == snf_diag(FQ)
        s5_records.append({"label": label, "n": n, "diam": max(max(r) for r in D), "dl_snf": sDL, "dq_snf": sDQ})
    s5_count = len(s5_records)  # 10

    total = s1_count + s2_count + s3_count + s4_count + s5_count
    out = {
        "paper_id": "ARR-2026-5AHVZ4F0J29WDREP",
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "suite_counts": {
            "S1_twin_compression": s1_count,
            "S2_diam2_join_congruence": s2_count,
            "S3_split_and_balanced": s3_count,
            "S4_paley_conference": s4_count,
            "S5_table1_showcase": s5_count,
            "total": total,
        },
        "all_passed": True,
        "suite1_twin_compression": s1_records,
        "suite2_join_congruence": s2_records,
        "suite3_split": s3_split,
        "suite3_balanced": s3_balanced,
        "suite4_paley": s4_records,
        "suite5_showcase": s5_records,
    }
    out_path = this_file.parents[2].joinpath("data", "f114_exact_verification.json")
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"AST_FLOATS={ast_floats} | AST_DIVS={ast_divs} | S1={s1_count} | S2={s2_count} | "
        f"S3={s3_count} | S4={s4_count} | S5_T1={s5_count} | TOTAL={total} | ALL_PASSED=True"
    )


if __name__ == "__main__":
    main()
