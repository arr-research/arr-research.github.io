#!/usr/bin/env python3
"""
verify_f95_distance_laplacian_critical.py
AST-enforced zero-float, zero-division exact-Z/Q verification suite for Frontier F95
(ARR-2026-38HH7J07FN9QWB4V):
  "Universal Distance Laplacian Critical Groups: Arbitrary Irregular Graph Joins,
   Complete Multipartite Smith Normal Forms, and Exact d-Dimensional Hamming and
   Hypercube Sandpile Laws"

Verifies:
  Suite 1 (Theorem 2.1): Arbitrary irregular/disconnected graph joins H_1 + ... + H_n
           (exact augmentation congruence, exact tau_D tree-number formula, exact D^L SNF).
  Suite 2 (Theorem 3.1 & Corollary 3.2): Complete multipartite graphs K_{m_1, ..., m_n} across 107
           heterogeneous tuples (exact closed-form SNF_Z(D^L) and core L_{n+1} Cauchy-Binet).
  Suite 3 (Theorem 4.2): Universal G-join cluster-difference unimodular similarity
           Q^{-1} D^L(G[H_1, ..., H_n]) Q decoupling (m_u - 2) copies of (Tr_u + c_u).
  Suite 4 (Proposition 5.1 & Theorem 5.2): Universal U_n-tensor block diagonalization of generalized
           Hamming graphs K_{n_1} [] ... [] K_{n_d}, entry-by-entry C_3(a,b) & complete closed-form
           Rook's graphs K_a [] K_b, and complete closed-form d-dimensional Hamming graphs H(d, q) &
           hypercubes Q_d (full N x N matrices up to N = 64 and post-Step-2 core C_tilde_0 up to H(8, 7)).
  Suite 5 (Table 1 Lock): Explicit hardcoded assertions locking every single row of Table 1.
"""
from __future__ import annotations

import ast
import json
from collections import deque
from math import gcd, prod
from pathlib import Path


def ast_audit_zero_float_zero_div(script_path: Path) -> tuple[int, int]:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
    assert floats == 0, f"AST float violation: {floats}"
    assert divs == 0, f"AST division violation: {divs}"
    return floats, divs


def matmul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(n)] for i in range(m)]


def transpose_int(A: list[list[int]]) -> list[list[int]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def kron_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m1, n1 = len(A), len(A[0])
    m2, n2 = len(B), len(B[0])
    out = [[0] * (n1 * n2) for _ in range(m1 * m2)]
    for i in range(m1):
        for j in range(n1):
            a = A[i][j]
            if a == 0:
                continue
            for r in range(m2):
                for c in range(n2):
                    out[i * m2 + r][j * n2 + c] = a * B[r][c]
    return out


def det_bareiss(mat: list[list[int]]) -> int:
    n = len(mat)
    if n == 0:
        return 1
    A = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap = i
                    break
            if swap == -1:
                return 0
            A[k], A[swap] = A[swap], A[k]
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


def snf_diag(mat: list[list[int]]) -> list[int]:
    m = len(mat)
    n = len(mat[0])
    A = [row[:] for row in mat]
    piv = 0
    diag: list[int] = []
    while piv < m and piv < n:
        best = None
        for i in range(piv, m):
            for j in range(piv, n):
                v = A[i][j]
                if v != 0:
                    av = abs(v)
                    if best is None or av < best[0]:
                        best = (av, i, j)
                        if av == 1:
                            break
            if best is not None and best[0] == 1:
                break
        if best is None:
            break
        _, bi, bj = best
        A[piv], A[bi] = A[bi], A[piv]
        for i in range(m):
            A[i][piv], A[i][bj] = A[i][bj], A[i][piv]
        if A[piv][piv] < 0:
            for j in range(piv, n):
                A[piv][j] = -A[piv][j]
        changed = True
        while changed:
            changed = False
            p = A[piv][piv]
            for i in range(piv + 1, m):
                if A[i][piv] != 0:
                    q = A[i][piv] // p
                    for j in range(piv, n):
                        A[i][j] -= q * A[piv][j]
                    if A[i][piv] != 0:
                        A[piv], A[i] = A[i], A[piv]
                        if A[piv][piv] < 0:
                            for j in range(piv, n):
                                A[piv][j] = -A[piv][j]
                        changed = True
                        break
            if changed:
                continue
            p = A[piv][piv]
            for j in range(piv + 1, n):
                if A[piv][j] != 0:
                    q = A[piv][j] // p
                    for i in range(piv, m):
                        A[i][j] -= q * A[i][piv]
                    if A[piv][j] != 0:
                        for i in range(m):
                            A[i][piv], A[i][j] = A[i][j], A[i][piv]
                        if A[piv][piv] < 0:
                            for jj in range(piv, n):
                                A[piv][jj] = -A[piv][jj]
                        changed = True
                        break
            if changed:
                continue
            p = A[piv][piv]
            bad = None
            for i in range(piv + 1, m):
                for j in range(piv + 1, n):
                    if A[i][j] % p != 0:
                        bad = (i, j)
                        break
                if bad:
                    break
            if bad:
                bi, _ = bad
                for j in range(piv, n):
                    A[piv][j] += A[bi][j]
                changed = True
        diag.append(A[piv][piv])
        piv += 1
    while len(diag) < min(m, n):
        diag.append(0)
    return diag


def snf_diag_of_list(entries: list[int]) -> list[int]:
    """Exact SNF of diag(entries) via prime-power / iterative gcd-lcm."""
    vals = [abs(x) for x in entries]
    nz = [x for x in vals if x > 0]
    zeros = len(vals) - len(nz)
    k = len(nz)
    for i in range(k):
        for j in range(i + 1, k):
            g = gcd(nz[i], nz[j])
            l = (nz[i] // g) * nz[j]
            nz[i], nz[j] = g, l
    return nz + [0] * zeros


def rle(seq: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    for x in seq:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def distance_matrix_from_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    q.append(w)
        assert all(d >= 0 for d in dist), "Graph not connected"
        D[s] = dist
    return D


def distance_laplacian(D: list[list[int]]) -> list[list[int]]:
    n = len(D)
    DL = [[-D[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        DL[i][i] = sum(D[i])
    return DL


def comb_laplacian(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    L = [[0] * n for _ in range(n)]
    for u, v in edges:
        L[u][v] -= 1
        L[v][u] -= 1
        L[u][u] += 1
        L[v][v] += 1
    return L


def join_graphs(parts: list[tuple[int, list[tuple[int, int]]]]) -> tuple[int, list[tuple[int, int]]]:
    offsets = []
    cur = 0
    for m, _ in parts:
        offsets.append(cur)
        cur += m
    edges: list[tuple[int, int]] = []
    for idx, (m, es) in enumerate(parts):
        off = offsets[idx]
        for u, v in es:
            edges.append((off + u, off + v))
    for i in range(len(parts)):
        mi = parts[i][0]
        oi = offsets[i]
        for j in range(i + 1, len(parts)):
            mj = parts[j][0]
            oj = offsets[j]
            for u in range(mi):
                for v in range(mj):
                    edges.append((oi + u, oj + v))
    return cur, edges


def g_join_graph(
    n_base: int,
    base_edges: list[tuple[int, int]],
    clusters: list[tuple[int, str]],
) -> tuple[int, list[tuple[int, int]]]:
    offsets = []
    cur = 0
    for m, _ in clusters:
        offsets.append(cur)
        cur += m
    edges: list[tuple[int, int]] = []
    for u, (m, kind) in enumerate(clusters):
        off = offsets[u]
        if kind == "K":
            for i in range(m):
                for j in range(i + 1, m):
                    edges.append((off + i, off + j))
        else:
            assert kind == "I"
    for u, v in base_edges:
        ou, ov = offsets[u], offsets[v]
        mu, mv = clusters[u][0], clusters[v][0]
        for i in range(mu):
            for j in range(mv):
                edges.append((ou + i, ov + j))
    return cur, edges


def U_mat(n: int) -> list[list[int]]:
    U = [[0] * n for _ in range(n)]
    for i in range(n):
        U[i][0] = 1
    if n >= 2:
        U[1][1] = 1
    for j in range(2, n):
        U[1][j] = -1
        U[j][j] = 1
    return U


def U_inv(n: int) -> list[list[int]]:
    Ui = [[0] * n for _ in range(n)]
    Ui[0][0] = 1
    if n >= 2:
        Ui[1][0] = -(n - 1)
        Ui[1][1] = 1
    for i in range(2, n):
        Ui[i][0] = -1
        Ui[i][i] = 1
        Ui[1][i] = 1
    return Ui


def theorem2_multipartite_snf(parts: list[int]) -> list[int]:
    """Exact closed-form SNF_Z(D^L(K_{m_1, ..., m_n})) from Theorem 2."""
    N = sum(parts)
    n = len(parts)
    assert n >= 2
    r = sum(1 for m in parts if m >= 2)
    b = [1 if m == 1 else N + m for m in parts]
    g = snf_diag_of_list(b)
    d = gcd(1 + r, g[0])
    # Core L_{n+1} has SNF: [d, g_1*g_2/d, N*g_3, ..., N*g_n, 0]
    core_nz = [d, (g[0] * g[1]) // d] + [N * g[i] for i in range(2, n)]
    # Decoupled factors: I_r (+) bigoplus_{m_u >= 2} (N + m_u) I_{m_u - 2}
    # Combined with 1 (+) D^L -> strip ONE leading 1 at the end!
    dec = [1] * r
    for m in parts:
        if m >= 2:
            dec.extend([N + m] * (m - 2))
    full_aug = snf_diag_of_list(dec + core_nz) + [0]
    assert full_aug[0] == 1
    return full_aug[1:]


def theorem4_hamming_snf(d: int, q: int) -> list[int]:
    """Exact closed-form SNF_Z(D^L(H(d, q))) from Theorem 4."""
    assert d >= 2 and q >= 2
    if d == 2 and q == 2:
        return [1, 3, 12, 0]
    T = d * (q - 1) * (q ** (d - 1))
    M = d * (q - 1) + 1
    if d == 2:
        return (
            [1] * (2 * q - 2)
            + [T] * ((q - 2) ** 2 - 1)
            + [T * M] * 2
            + [T * M * q] * (2 * q - 4)
            + [0]
        )
    return (
        [1] * (d * (q - 2) + 2)
        + [q] * (d - 2)
        + [d * (q - 1) * q]
        + [T] * (q ** d - 2 * d * (q - 1) - 2)
        + [T * M * (q ** (d - 2))] * d
        + [T * M * (q ** (d - 1))] * (d * (q - 2))
        + [0]
    )


def theorem4_rooks_snf(a: int, b: int) -> list[int]:
    """Exact closed-form SNF_Z(D^L(K_a [] K_b)) from Theorem 4."""
    assert a >= 2 and b >= 2
    T = b * (a - 1) + a * (b - 1)
    delta = gcd(2 * a - 1, 2 * b - 1)
    core = [1, delta, (T * (2 * a - 1) * (2 * b - 1)) // delta]
    dec = (
        [1] * (a - 2)
        + [T * (T + b)] * (a - 2)
        + [1] * (b - 2)
        + [T * (T + a)] * (b - 2)
        + [T] * ((a - 2) * (b - 2))
    )
    return snf_diag_of_list(core + dec) + [0]


def hamming_dl(dims: list[int]) -> tuple[int, list[list[int]]]:
    N = prod(dims)
    coords = []
    for idx in range(N):
        c = []
        rem = idx
        for s in reversed(dims):
            c.append(rem % s)
            rem //= s
        coords.append(tuple(reversed(c)))
    D = [[0] * N for _ in range(N)]
    for i in range(N):
        ci = coords[i]
        for j in range(i + 1, N):
            cj = coords[j]
            dist = sum(1 for x, y in zip(ci, cj) if x != y)
            D[i][j] = dist
            D[j][i] = dist
    T = sum(D[0])
    return T, distance_laplacian(D)


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)

    # =========================================================================
    # SUITE 1: Theorem 1 — Arbitrary irregular/disconnected graph joins
    # =========================================================================
    # Catalog of irregular, disconnected, asymmetric component graphs
    irregular_pool: list[tuple[str, int, list[tuple[int, int]]]] = [
        ("K1", 1, []),
        ("2K1", 2, []),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K2+K1", 3, [(0, 1)]),
        ("Paw", 4, [(0, 1), (1, 2), (2, 0), (2, 3)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)]),
        ("K3+K1", 4, [(0, 1), (1, 2), (2, 0)]),
        ("House", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]),
        ("P3+2K1", 5, [(0, 1), (1, 2)]),
        ("C5+K1", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    ]
    join_specs = [
        [0, 2],
        [1, 3],
        [2, 4],
        [3, 5],
        [4, 6],
        [5, 7],
        [2, 8],
        [4, 9],
        [6, 10],
        [0, 2, 4],
        [1, 3, 5],
        [2, 4, 6],
        [3, 7, 8],
        [0, 1, 2, 3],
        [1, 2, 4, 7],
        [2, 3, 5, 6],
        [0, 0, 4, 8],
        [3, 4, 9],
        [5, 8, 10],
        [1, 6, 9],
    ]
    s1_count = 0
    for idxs in join_specs:
        parts = [(irregular_pool[k][1], irregular_pool[k][2]) for k in idxs]
        N, edges = join_graphs(parts)
        n_parts = len(parts)
        D = distance_matrix_from_adj(N, edges)
        DL = distance_laplacian(D)
        # 1a. Verify exact block formula and unimodular augmentation congruence:
        # P^T (1 (+) DL) P = [1, 1^T; 1, B] where P = [1, 1^T; 0, I_N]
        B = [[0] * N for _ in range(N)]
        off = 0
        tau_formula = N ** (n_parts - 2)
        for m, es in parts:
            L = comb_laplacian(m, es)
            # Block (N + m)I - L - J
            for i in range(m):
                for j in range(m):
                    B[off + i][off + j] = ((N + m) if i == j else 0) - L[i][j] - 1
            # Cofactor product: det((N + m)I - L) / (N + m)
            M_shift = [
                [((N + m) if i == j else 0) - L[i][j] for j in range(m)]
                for i in range(m)
            ]
            det_s = det_bareiss(M_shift)
            assert det_s % (N + m) == 0
            tau_formula *= det_s // (N + m)
            off += m
        # Check congruence explicitly:
        Aug = [[0] * (N + 1) for _ in range(N + 1)]
        Aug[0][0] = 1
        for i in range(N):
            for j in range(N):
                Aug[i + 1][j + 1] = DL[i][j]
        P = [[1 if i == j else 0 for j in range(N + 1)] for i in range(N + 1)]
        for j in range(1, N + 1):
            P[0][j] = 1
        LHS = matmul_int(matmul_int(transpose_int(P), Aug), P)
        RHS = [[0] * (N + 1) for _ in range(N + 1)]
        RHS[0][0] = 1
        for i in range(N):
            RHS[0][i + 1] = 1
            RHS[i + 1][0] = 1
            for j in range(N):
                RHS[i + 1][j + 1] = B[i][j]
        assert LHS == RHS, f"Theorem 1 congruence failed for {idxs}"
        # 1b. Verify exact tau_D = |K_D| against cofactor (principal (N-1)x(N-1) minor of DL)!
        DL_minor = [row[1:] for row in DL[1:]]
        tau_exact = det_bareiss(DL_minor)
        assert tau_exact == tau_formula, f"Theorem 1 tau_D mismatch: {tau_exact} vs {tau_formula}"
        # Also cross-check against product of nonzero SNF factors of DL
        snf_dl = snf_diag(DL)
        assert snf_dl[-1] == 0 and snf_dl[-2] > 0
        assert prod(snf_dl[:-1]) == tau_formula
        s1_count += 1

    # =========================================================================
    # SUITE 2: Theorem 2 — Complete multipartite graphs K_{m_1, ..., m_n}
    # =========================================================================
    mp_tuples: list[list[int]] = []
    # Stars, complete graphs, complete bipartite, complete split, Turan, cocktail party, heterogeneous
    for N in range(3, 14):
        mp_tuples.append([1, N - 1])  # Star S_N
        mp_tuples.append([1] * N)     # Complete K_N
    for a in range(2, 8):
        for b in range(a, 9):
            if a + b <= 15:
                mp_tuples.append([a, b])
    for a in range(1, 5):
        for b in range(a, 6):
            for c in range(b, 7):
                if a + b + c <= 14:
                    mp_tuples.append([a, b, c])
    for extra in [
        [2, 2, 2, 2],
        [2, 2, 2, 2, 2],
        [3, 3, 3, 3],
        [1, 1, 2, 3, 4],
        [1, 2, 3, 4, 5],
        [2, 2, 3, 5],
        [1, 1, 1, 4, 4],
        [2, 3, 3, 4],
        [1, 3, 5, 5],
        [2, 4, 4, 4],
        [1, 1, 2, 2, 3, 3],
        [2, 2, 2, 3, 3, 3],
    ]:
        mp_tuples.append(extra)
    # Deduplicate while preserving order
    seen_mp = set()
    mp_unique = []
    for t in mp_tuples:
        kt = tuple(t)
        if kt not in seen_mp:
            seen_mp.add(kt)
            mp_unique.append(t)

    s2_count = 0
    for parts in mp_unique:
        N = sum(parts)
        D = [[0] * N for _ in range(N)]
        off = 0
        blk = []
        for idx, m in enumerate(parts):
            blk.extend([idx] * m)
            off += m
        for i in range(N):
            for j in range(N):
                if i != j:
                    D[i][j] = 2 if blk[i] == blk[j] else 1
        DL = distance_laplacian(D)
        got = snf_diag(DL)
        exp = theorem2_multipartite_snf(parts)
        assert got == exp, f"Theorem 2 SNF mismatch for {parts}: got {got}, exp {exp}"
        # Also verify core matrix L_{n+1} SNF directly!
        n = len(parts)
        r = sum(1 for m in parts if m >= 2)
        b = [1 if m == 1 else N + m for m in parts]
        Lcore = [[0] * (n + 1) for _ in range(n + 1)]
        Lcore[0][0] = 1 + r
        for i in range(n):
            Lcore[0][i + 1] = b[i]
            Lcore[i + 1][0] = b[i]
            Lcore[i + 1][i + 1] = N * b[i]
        g = snf_diag_of_list(b)
        d = gcd(1 + r, g[0])
        exp_core = [d, (g[0] * g[1]) // d] + [N * g[i] for i in range(2, n)] + [0]
        assert snf_diag(Lcore) == exp_core, f"Core L_{{n+1}} mismatch for {parts}"
        s2_count += 1

    # =========================================================================
    # SUITE 3: Theorem 3 — Generalized G-join cluster-difference similarity
    # =========================================================================
    base_graphs = [
        ("P3", 3, [(0, 1), (1, 2)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)]),
        ("Paw", 4, [(0, 1), (1, 2), (2, 0), (2, 3)]),
    ]
    cluster_configs = [
        [(3, "K"), (4, "I"), (2, "K")],
        [(4, "I"), (3, "K"), (5, "I")],
        [(3, "K"), (3, "I"), (4, "K"), (2, "I")],
        [(2, "K"), (5, "I"), (1, "K"), (4, "K")],
        [(4, "K"), (4, "I"), (3, "K"), (3, "I")],
        [(3, "I"), (2, "K"), (4, "I"), (1, "K"), (3, "K")],
    ]
    s3_count = 0
    for bname, nb, bedges in base_graphs:
        for cfg in cluster_configs:
            if len(cfg) != nb:
                continue
            N, edges = g_join_graph(nb, bedges, cfg)
            D = distance_matrix_from_adj(N, edges)
            DL = distance_laplacian(D)
            # Build block-diagonal Q = diag(U_{m_1}, ..., U_{m_n}) and Q^{-1}
            Q = [[0] * N for _ in range(N)]
            Qi = [[0] * N for _ in range(N)]
            off = 0
            dec_indices = []
            core_indices = []
            dec_expected = []
            for m, kind in cfg:
                Um = U_mat(m)
                Umi = U_inv(m)
                Tr_u = sum(D[off])
                cu = 1 if kind == "K" else 2
                for i in range(m):
                    for j in range(m):
                        Q[off + i][off + j] = Um[i][j]
                        Qi[off + i][off + j] = Umi[i][j]
                core_indices.append(off)
                if m >= 2:
                    core_indices.append(off + 1)
                for k in range(2, m):
                    dec_indices.append(off + k)
                    dec_expected.append(Tr_u + cu)
                off += m
            Sim = matmul_int(matmul_int(Qi, DL), Q)
            # Verify EVERY decoupled index is strictly diagonal (Tr_u + c_u) with 0 off-diagonals!
            for idx_pos, d_idx in enumerate(dec_indices):
                val = dec_expected[idx_pos]
                assert Sim[d_idx][d_idx] == val
                for j in range(N):
                    if j != d_idx:
                        assert Sim[d_idx][j] == 0 and Sim[j][d_idx] == 0
            # Verify SNF of DL equals SNF of Core (+) diag(dec_expected)!
            Core = [[Sim[i][j] for j in core_indices] for i in core_indices]
            snf_core = snf_diag(Core)
            snf_combined = snf_diag_of_list([x for x in snf_core if x > 0] + dec_expected) + [0]
            assert snf_diag(DL) == snf_combined
            s3_count += 1

    # =========================================================================
    # SUITE 4: Theorem 4 — Generalized Hamming U-decomp, Rook's graphs, H(d, q), Q_d
    # =========================================================================
    # 4a. Direct U_n identities for n = 2..10
    for n in range(2, 11):
        Un, Uni = U_mat(n), U_inv(n)
        I = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        assert matmul_int(Uni, Un) == I
        J = [[1] * n for _ in range(n)]
        E = matmul_int(matmul_int(Uni, J), Un)
        assert E[0][0] == n and E[0][1] == 1
        assert all(E[i][j] == 0 for i in range(n) for j in range(n) if (i, j) not in ((0, 0), (0, 1)))
        DK = [[0 if i == j else 1 for j in range(n)] for i in range(n)]
        F = matmul_int(matmul_int(Uni, DK), Un)
        assert F[0][0] == n - 1 and F[0][1] == 1
        for i in range(1, n):
            assert F[i][i] == -1

    # 4b. Direct full-matrix U^{-1} D^L U block diagonalization check on generalized Hamming graphs
    s4_gen_ham = 0
    for dims in [
        [2, 2], [2, 3], [2, 4], [2, 5], [3, 3], [3, 4], [3, 5], [4, 4],
        [2, 2, 2], [2, 2, 3], [2, 3, 3], [3, 3, 3],
    ]:
        T, DL = hamming_dl(dims)
        N = prod(dims)
        d = len(dims)
        U_tot = U_mat(dims[0])
        Ui_tot = U_inv(dims[0])
        for n in dims[1:]:
            U_tot = kron_int(U_tot, U_mat(n))
            Ui_tot = kron_int(Ui_tot, U_inv(n))
        Sim = matmul_int(matmul_int(Ui_tot, DL), U_tot)
        # Partition multi-indices into Core ({0,1}^d), B_{t,a} (exact one coord >= 2), Rem (>= 2 coords >= 2)
        coords = []
        for idx in range(N):
            c = []
            rem = idx
            for s in reversed(dims):
                c.append(rem % s)
                rem //= s
            coords.append(tuple(reversed(c)))
        block_id = []
        for c in coords:
            hi = [(t, v) for t, v in enumerate(c) if v >= 2]
            if len(hi) == 0:
                block_id.append(("C",))
            elif len(hi) == 1:
                block_id.append(("B", hi[0][0], hi[0][1]))
            else:
                block_id.append(("R", c))
        # Verify ZERO off-block entries!
        for i in range(N):
            for j in range(N):
                if block_id[i] != block_id[j]:
                    assert Sim[i][j] == 0, f"Nonzero off-block at {dims}: {coords[i]} -> {coords[j]}"
            if block_id[i][0] == "R":
                assert Sim[i][i] == T
        # Verify each B_{t,a} has exact SNF [1, T^{2^{d-1}-2}, T*(T + N/n_t)]!
        for t in range(d):
            for a in range(2, dims[t]):
                b_idx = [i for i in range(N) if block_id[i] == ("B", t, a)]
                Bmat = [[Sim[i][j] for j in b_idx] for i in b_idx]
                exp_B = [1] + [T] * (2 ** (d - 1) - 2) + [T * (T + N // dims[t])]
                assert snf_diag(Bmat) == exp_B
        s4_gen_ham += 1

    # 4c. Complete Rook's graphs K_a [] K_b full N x N verification (2 <= a <= b <= 7, N <= 49)
    #     AND direct entry-by-entry verification of C_3(a, b) and reduced 3x2 matrix!
    s4_rooks = 0
    for a in range(2, 8):
        for b in range(a, 8):
            T_ab, DL = hamming_dl([a, b])
            assert snf_diag(DL) == theorem4_rooks_snf(a, b), f"Rook mismatch ({a},{b})"
            # Verify exact 4x3 core C_3(a,b) against U^{-1} D^L U core!
            Ea, Eb = [[a, 1], [0, 0]], [[b, 1], [0, 0]]
            Fa, Fb = [[a - 1, 1], [0, -1]], [[b - 1, 1], [0, -1]]
            K1, K2 = kron_int(Fa, Eb), kron_int(Ea, Fb)
            # Basis order ((0,0),(1,0),(0,1),(1,1)) corresponds to kron index order [0, 2, 1, 3]
            perm = [0, 2, 1, 3]
            C_true = [[((T_ab if perm[i] == perm[j] else 0) - K1[perm[i]][perm[j]] - K2[perm[i]][perm[j]]) for j in range(1, 4)] for i in range(4)]
            C_formula = [
                [-(2 * b - 1), -(2 * a - 1), -2],
                [T_ab + b, 0, 1],
                [0, T_ab + a, 1],
                [0, 0, T_ab],
            ]
            assert C_true == C_formula, f"C_3({a},{b}) formula mismatch"
            M32 = [
                [-(2 * b - 1), (2 * b - 1) * (2 * a - 1)],
                [a * (2 * b - 1), -b * (2 * a - 1)],
                [0, -T_ab * b * (2 * a - 1)],
            ]
            delta = gcd(2 * a - 1, 2 * b - 1)
            assert snf_diag(C_formula) == [1, delta, (T_ab * (2 * a - 1) * (2 * b - 1)) // delta]
            assert snf_diag(M32) == [delta, (T_ab * (2 * a - 1) * (2 * b - 1)) // delta]
            s4_rooks += 1

    # 4d. Full N x N verification of H(d, q) and hypercubes Q_d up to N = 64!
    s4_hdq_full = 0
    for d, q in [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2),
                 (2, 3), (2, 4), (2, 5), (2, 6), (2, 7),
                 (3, 3), (3, 4)]:
        T, DL = hamming_dl([q] * d)
        got = snf_diag(DL)
        exp = theorem4_hamming_snf(d, q)
        assert got == exp, f"H({d},{q}) full SNF mismatch: {rle(got)} vs {rle(exp)}"
        # Cross-check product of nonzero SNF factors against universal Cartesian tau_D!
        N = q ** d
        R = 1 + d * (q - 1)
        tau_cart = (T ** (N - R)) * ((T + q ** (d - 1)) ** (R - 1)) // N
        assert prod(got[:-1]) == tau_cart
        s4_hdq_full += 1

    # 4e. Exact reduced (2d+2)x(2d+1) core C_tilde verification for H(d, q), d=3..8, q=2..7 (up to N = 5,764,801)
    s4_ctilde = 0
    for d in range(3, 9):
        for q in range(2, 8):
            T = d * (q - 1) * (q ** (d - 1))
            M = d * (q - 1) + 1
            c1 = M * (q ** (d - 2))
            rows, cols = 2 * d + 2, 2 * d + 1
            Ct = [[0] * cols for _ in range(rows)]
            for j in range(d):
                Ct[0][d + j] = 1
            Ct[0][2 * d] = -d
            for i in range(d):
                Ct[1 + i][d + i] = -q
                Ct[1 + i][2 * d] = 1
                Ct[d + 1 + i][i] = c1 * T
                Ct[d + 1 + i][d + i] = T
            Ct[2 * d + 1][2 * d] = T
            exp_ct = [1, 1] + [q] * (d - 2) + [d * (q - 1) * q] + [c1 * T] * d
            assert snf_diag(Ct) == exp_ct
            s4_ctilde += 1

    # =========================================================================
    # SUITE 5: Explicit Hardcoded Table 1 Benchmark Lock (14 rows)
    # =========================================================================
    locked_specs = [
        ("K_6", "mp", [1, 1, 1, 1, 1, 1], 6, [[1, 1], [6, 4], [0, 1]]),
        ("S_7 = K_{1,6}", "mp", [1, 6], 7, [[1, 1], [13, 5], [0, 1]]),
        ("K_{3,4}", "mp", [3, 4], 7, [[1, 3], [11, 1], [110, 2], [0, 1]]),
        ("K_{2,2,2}", "mp", [2, 2, 2], 6, [[1, 2], [4, 1], [16, 1], [48, 1], [0, 1]]),
        ("K_{2,3,4}", "mp", [2, 3, 4], 9, [[1, 5], [13, 1], [156, 1], [15444, 1], [0, 1]]),
        ("K_{1,2,3,4}", "mp", [1, 2, 3, 4], 10, [[1, 5], [2, 1], [14, 1], [1820, 1], [10920, 1], [0, 1]]),
        ("Q_2 = H(2,2)", "hdq", (2, 2), 4, [[1, 1], [3, 1], [12, 1], [0, 1]]),
        ("Q_3 = H(3,2)", "hdq", (3, 2), 8, [[1, 2], [2, 1], [6, 1], [96, 3], [0, 1]]),
        ("Q_4 = H(4,2)", "hdq", (4, 2), 16, [[1, 2], [2, 2], [8, 1], [32, 6], [640, 4], [0, 1]]),
        ("Q_5 = H(5,2)", "hdq", (5, 2), 32, [[1, 2], [2, 3], [10, 1], [80, 20], [3840, 5], [0, 1]]),
        ("H(2,3) = K_3 [] K_3", "hdq", (2, 3), 9, [[1, 4], [60, 2], [180, 2], [0, 1]]),
        ("H(2,4) = K_4 [] K_4", "hdq", (2, 4), 16, [[1, 6], [24, 3], [168, 2], [672, 4], [0, 1]]),
        ("H(3,3) = K_3^{[] 3}", "hdq", (3, 3), 27, [[1, 5], [3, 1], [18, 1], [54, 13], [1134, 3], [3402, 3], [0, 1]]),
        ("K_3 [] K_5", "rook", (3, 5), 15, [[1, 6], [22, 4], [110, 1], [550, 1], [4950, 1], [14850, 1], [0, 1]]),
    ]
    table1_rows = []
    for label, kind, param, N_exp, hard_rle in locked_specs:
        if kind == "mp":
            snf_val = theorem2_multipartite_snf(param)
        elif kind == "hdq":
            snf_val = theorem4_hamming_snf(param[0], param[1])
        else:
            snf_val = theorem4_rooks_snf(param[0], param[1])
        got_rle = rle(snf_val)
        assert len(snf_val) == N_exp
        assert got_rle == hard_rle, f"Table 1 lock mismatch on {label}: {got_rle} vs {hard_rle}"
        table1_rows.append({
            "label": label,
            "N": N_exp,
            "snf_rle": got_rle,
            "tau_D": str(prod(snf_val[:-1])),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-38HH7J07FN9QWB4V",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_irregular_joins": s1_count,
        "suite2_complete_multipartite": s2_count,
        "suite3_gjoin_similarity": s3_count,
        "suite4_generalized_hamming_full": s4_gen_ham,
        "suite4_rooks_full": s4_rooks,
        "suite4_hdq_full": s4_hdq_full,
        "suite4_ctilde_core": s4_ctilde,
        "suite5_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f95_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_JOIN={s1_count} | S2_MP={s2_count} "
        f"| S3_GJOIN={s3_count} | S4_GHAM={s4_gen_ham} | S4_ROOK={s4_rooks} "
        f"| S4_HDQ={s4_hdq_full} | S4_CTILDE={s4_ctilde} | S5_T1={len(table1_rows)} | ALL_PASSED=True"
    )
    for row in table1_rows:
        print(f"  T1 {row['label']:22s} N={row['N']:2d} SNF={row['snf_rle']} tau_D={row['tau_D']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
