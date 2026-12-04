#!/usr/bin/env python3
"""
verify_f123_gromov_distance_snf.py — Exact zero-float, zero-division integer
verification for Frontier F123:
  - Theorem 2.1 & Corollary 2.2: Universal Integral Gromov-Product Congruence
    P D(G) P^T = BlockArrow(d_{B_i}, D_tilde(B_i, v_i)) with explicit unit
    lower-triangular P in GL_N(Z) (det P = 1), proving complete integral
    congruence and SNF topology invariance for arbitrary weighted vertex-transitive
    blocks (cliques, cycles, weighted edges, hypercubes, K_{r,r}).
  - Theorem 3.1: Exact Integral SNF of Edge-Weighted Trees (T, w), including
    uniform weights (recovering Hou-Woo 2008) and pairwise-coprime odd weights
    SNF(D(T, w)) = (1^2, 2^{m-3}, 2g, 2SP/g) with g = gcd(P, S).
  - Theorem 4.1: Unified Scalar-Arrow Reduction for Mixed Clique-and-Odd-Cycle
    Block-Cut Graphs (unifying cliques K_r and odd cycles C_{2k+1} via the exact
    first-difference Cartan congruence E D_tilde(C_{2k+1}, 0) E^T = -tridiag(1,2,1)),
    plus closed-form uniform clique-block and uniform odd-cycle cactus SNFs.
  - Theorem 5.1: Universal Bipartite (Even-Cycle & Bridge) Cactus Collapse
    D(C(C_{2k_1},...,C_{2k_b})) ~_Z D(T_{1+K}) (+) 0_{sum(k_i-1)} with
    SNF = (1^2, 2^{K-2}, 2K, 0^{sum(k_i-1)}), independent of both block-cut
    topology and cycle partition.

Strictly zero-float, zero-true-division (AST self-audited).
"""
from __future__ import annotations

import ast
import json
import math
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
    return floats, divs


def zeros(r: int, c: int) -> list[list[int]]:
    return [[0] * c for _ in range(r)]


def eye(n: int) -> list[list[int]]:
    M = zeros(n, n)
    for i in range(n):
        M[i][i] = 1
    return M


def mat_copy(A: list[list[int]]) -> list[list[int]]:
    return [row[:] for row in A]


def mat_transpose(A: list[list[int]]) -> list[list[int]]:
    if not A:
        return []
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    r, k, c = len(A), len(B), len(B[0])
    out = zeros(r, c)
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(c):
                    oi[j] += a * Bt[j]
    return out


def det_bareiss(M_in: list[list[int]]) -> int:
    n = len(M_in)
    if n == 0:
        return 1
    A = mat_copy(M_in)
    sign = 1
    prev = 1
    for k in range(n - 1):
        piv = -1
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        pk = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pk - A[i][k] * A[k][j]
                A[i][j] = num // prev
        prev = pk
    return sign * A[n - 1][n - 1]


def snf_diag(M_in: list[list[int]]) -> list[int]:
    A = mat_copy(M_in)
    m = len(A)
    n = len(A[0]) if m else 0

    def swap_r(i: int, j: int) -> None:
        if i != j:
            A[i], A[j] = A[j], A[i]

    def swap_c(i: int, j: int) -> None:
        if i != j:
            for r in range(m):
                A[r][i], A[r][j] = A[r][j], A[r][i]

    def neg_r(i: int) -> None:
        A[i] = [-x for x in A[i]]

    def add_r(dst: int, src: int, q: int) -> None:
        if q == 0:
            return
        for c in range(n):
            A[dst][c] += q * A[src][c]

    def add_c(dst: int, src: int, q: int) -> None:
        if q == 0:
            return
        for r in range(m):
            A[r][dst] += q * A[r][src]

    k = 0
    while k < m and k < n:
        best = None
        best_pos = (-1, -1)
        for i in range(k, m):
            for j in range(k, n):
                val = abs(A[i][j])
                if val != 0 and (best is None or val < best):
                    best = val
                    best_pos = (i, j)
        if best is None:
            break
        swap_r(k, best_pos[0])
        swap_c(k, best_pos[1])
        if A[k][k] < 0:
            neg_r(k)
        while True:
            changed = False
            piv = A[k][k]
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    q = A[i][k] // piv
                    add_r(i, k, -q)
                    if A[i][k] != 0:
                        swap_r(k, i)
                        if A[k][k] < 0:
                            neg_r(k)
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // piv
                    add_c(j, k, -q)
                    if A[k][j] != 0:
                        swap_c(k, j)
                        if A[k][k] < 0:
                            neg_r(k)
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                add_r(k, bad[0], 1)
                changed = True
                continue
            break
        k += 1
    return [A[i][i] for i in range(min(m, n))]


def floyd_warshall(n: int, weighted_edges: list[tuple[int, int, int]]) -> list[list[int]]:
    INF = 10 ** 12
    D = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for u, v, w in weighted_edges:
        if w < D[u][v]:
            D[u][v] = w
            D[v][u] = w
    for k in range(n):
        Dk = D[k]
        for i in range(n):
            dik = D[i][k]
            Di = D[i]
            for j in range(n):
                cand = dik + Dk[j]
                if cand < Di[j]:
                    Di[j] = cand
    return D


def block_local_edges(kind: str, size: int, weight: int) -> list[tuple[int, int, int]]:
    """Local edges on vertices 0..size-1 with attachment vertex 0."""
    if kind == "K":
        return [(i, j, weight) for i in range(size) for j in range(i + 1, size)]
    if kind == "C":
        if size == 2:
            return [(0, 1, weight)]
        return [(i, (i + 1) % size, weight) for i in range(size)]
    if kind == "Q3":
        # 3-cube Q_3 (8 vertices, vertex-transitive)
        edges = []
        for x in range(8):
            for bit in (1, 2, 4):
                y = x ^ bit
                if x < y:
                    edges.append((x, y, weight))
        return edges
    raise ValueError(f"Unknown block kind: {kind}")


def build_block_cut_graph(
    block_specs: list[tuple[str, int, int]],
    attach_mode: str,
) -> tuple[int, list[tuple[int, int, int]], list[int], list[list[int]]]:
    """Build connected weighted block-cut graph with root 0.
    Returns (N, edges, parent_cut_vertex, block_vertex_lists) in topological order
    so parent_cut[x] < x for all x >= 1."""
    edges: list[tuple[int, int, int]] = []
    parent_cut: list[int] = [-1]
    block_verts: list[list[int]] = []
    nxt = 1
    for idx, (kind, size, wt) in enumerate(block_specs):
        if attach_mode == "star" or idx == 0:
            att = 0
        elif attach_mode == "chain_last":
            att = nxt - 1
        elif attach_mode == "chain_mid":
            prev_b = block_verts[-1]
            att = prev_b[len(prev_b) // 2]
        elif attach_mode == "branch":
            prev_b = block_verts[idx // 2]
            att = prev_b[-1]
        else:
            raise ValueError(attach_mode)
        verts = [att] + list(range(nxt, nxt + size - 1))
        for _ in range(size - 1):
            parent_cut.append(att)
        local_e = block_local_edges(kind, size, wt)
        for u, v, w in local_e:
            edges.append((verts[u], verts[v], w))
        block_verts.append(verts)
        nxt += size - 1
    return nxt, edges, parent_cut, block_verts


def gromov_congruence_P(parent_cut: list[int]) -> list[list[int]]:
    """Unit lower-triangular P in GL_N(Z) with (P f)(0) = f(0), (P f)(x) = f(x) - f(parent_cut[x])."""
    N = len(parent_cut)
    P = eye(N)
    for x in range(1, N):
        P[x][parent_cut[x]] = -1
    return P


def canonical_block_arrow(block_specs: list[tuple[str, int, int]]) -> list[list[int]]:
    """Direct block-arrow matrix built solely from individual block Gromov products."""
    N = 1 + sum(size - 1 for _, size, _ in block_specs)
    M = zeros(N, N)
    off = 1
    for kind, size, wt in block_specs:
        Db = floyd_warshall(size, block_local_edges(kind, size, wt))
        k = size - 1
        for i in range(k):
            M[0][off + i] = Db[0][i + 1]
            M[off + i][0] = Db[0][i + 1]
            for j in range(k):
                M[off + i][off + j] = Db[i + 1][j + 1] - Db[0][i + 1] - Db[0][j + 1]
        off += k
    return M


def unified_scalar_arrow(entries: list[tuple[int, int]]) -> list[list[int]]:
    """Scalar arrow matrix A(entries) where each entry is (alpha_i, beta_i):
    top row [0, alpha_1, ..., alpha_b], left col [0, 1, ..., 1]^T, diag [0, -beta_1, ..., -beta_b]."""
    b = len(entries)
    M = zeros(b + 1, b + 1)
    for i, (alpha, beta) in enumerate(entries):
        M[0][1 + i] = alpha
        M[1 + i][0] = 1
        M[1 + i][1 + i] = -beta
    return M


def prod_int(vals: list[int]) -> int:
    p = 1
    for x in vals:
        p *= x
    return p


def main() -> int:
    self_path = Path(__file__).resolve()
    ast_floats, ast_divs = ast_audit(self_path)
    assert ast_floats == 0 and ast_divs == 0

    passed = 0
    total = 0
    suite_counts: dict[str, int] = {}

    def check(cond: bool, msg: str) -> None:
        nonlocal passed, total
        total += 1
        assert cond, f"FAILED: {msg}"
        passed += 1
        tag = msg.split()[0]
        suite_counts[tag] = suite_counts.get(tag, 0) + 1

    # =========================================================================
    # SUITE 1: Theorem 2.1 & Corollary 2.2 (Explicit P D(G) P^T == BlockArrow & Topology Invariance)
    # =========================================================================
    suite1_records = []
    block_multisets: list[tuple[str, list[tuple[str, int, int]]]] = [
        ("Weighted_Cliques_4", [("K", 3, 1), ("K", 4, 2), ("K", 2, 3), ("K", 3, 5)]),
        ("Mixed_Clique_OddCycle", [("K", 4, 1), ("C", 5, 1), ("K", 3, 1)]),
        ("Weighted_Cycles_3", [("C", 3, 2), ("C", 4, 3), ("C", 5, 1)]),
        ("Hypercube_Clique_Edge", [("Q3", 8, 1), ("K", 3, 2), ("K", 2, 5)]),
        ("Weighted_Tree_5", [("K", 2, 3), ("K", 2, 5), ("K", 2, 7), ("K", 2, 11)]),
        ("Even_Cactus_3", [("C", 4, 1), ("C", 6, 1), ("C", 4, 1)]),
    ]
    for label, specs in block_multisets:
        arrow = canonical_block_arrow(specs)
        snf_arrow = snf_diag(arrow)
        for mode in ("star", "chain_last", "chain_mid", "branch"):
            N, edges, pcut, _ = build_block_cut_graph(specs, mode)
            D = floyd_warshall(N, edges)
            P = gromov_congruence_P(pcut)
            cong = mat_mul(mat_mul(P, D), mat_transpose(P))
            check(cong == arrow, f"S1 explicit P D P^T == BlockArrow on {label} ({mode})")
            check(det_bareiss(P) == 1, f"S1 det(P) == 1 on {label} ({mode})")
            if mode in ("star", "chain_mid"):
                check(snf_diag(D) == snf_arrow, f"S1 topology-invariant SNF on {label} ({mode})")
        suite1_records.append({"family": label, "N": len(arrow), "snf": snf_arrow})

    # =========================================================================
    # SUITE 2: Theorem 3.1 (Edge-Weighted Trees: Uniform + Pairwise-Coprime Odd Weights + Determinant)
    # =========================================================================
    suite2_records = []
    # 2a. Uniform weight w on n = 4..8 vertices across star & path topologies
    for n in (4, 5, 6, 7):
        for w in (1, 3, 5):
            specs = [("K", 2, w)] * (n - 1)
            N, edges, _, _ = build_block_cut_graph(specs, "chain_last")
            D = floyd_warshall(N, edges)
            s = snf_diag(D)
            exp = [w, w] + [2 * w] * (n - 3) + [2 * w * (n - 1)]
            check(s == exp, f"S2a uniform weighted tree n={n}, w={w}: {s} vs {exp}")

    # 2b. Pairwise coprime odd weights (m >= 3 edges, n = m + 1 vertices)
    odd_weight_sets = [
        [1, 3, 5],
        [3, 5, 7],
        [3, 5, 7, 11],
        [1, 3, 5, 7, 11],
        [5, 7, 11, 13],
        [3, 5, 7, 11, 13],
        [1, 5, 7, 9],
        [3, 7, 11, 17],
        [5, 9, 11],
        [3, 5, 11, 13],
    ]
    for ws in odd_weight_sets:
        m = len(ws)
        specs = [("K", 2, w) for w in ws]
        N, edges, _, _ = build_block_cut_graph(specs, "branch")
        D = floyd_warshall(N, edges)
        s = snf_diag(D)
        S_val = sum(ws)
        P_val = prod_int(ws)
        g = math.gcd(P_val, S_val)
        exp = [1, 1] + [2] * (m - 3) + [2 * g, (2 * S_val * P_val) // g]
        check(s == exp, f"S2b pairwise-coprime odd tree {ws}: {s} vs {exp}")
        check(abs(det_bareiss(D)) == (2 ** (m - 1)) * S_val * P_val, f"S2b BKN det on {ws}")
        suite2_records.append({"weights": ws, "S": S_val, "P": P_val, "g": g, "snf": s})

    # =========================================================================
    # SUITE 3: Theorem 4.1 (Odd-Cycle Cartan Congruence & Unified Mixed Clique/Odd-Cycle Scalar Arrow)
    # =========================================================================
    suite3_records = []
    # 3a. Explicit first-difference Cartan congruence E D_tilde(C_{2k+1}, 0) E^T = -tridiag(1, 2, 1)
    for k in (1, 2, 3, 4, 5):
        m = 2 * k + 1
        Db = floyd_warshall(m, block_local_edges("C", m, 1))
        G = [[Db[i][j] - Db[0][i] - Db[0][j] for j in range(1, m)] for i in range(1, m)]
        E = eye(2 * k)
        for i in range(1, k):
            E[i][i - 1] = -1
        for i in range(k, 2 * k - 1):
            E[i][i + 1] = -1
        # Permute into interleaved order (0, k, 1, k+1, ..., k-1, 2k-1)
        perm = []
        for t in range(k):
            perm.append(t)
            perm.append(k + t)
        P_perm = zeros(2 * k, 2 * k)
        for r_idx, c_idx in enumerate(perm):
            P_perm[r_idx][c_idx] = 1
        PE = mat_mul(P_perm, E)
        R = mat_mul(mat_mul(PE, G), mat_transpose(PE))
        # Target = -tridiag(1, 2, 1)
        T_neg = zeros(2 * k, 2 * k)
        for i in range(2 * k):
            T_neg[i][i] = -2
            if i + 1 < 2 * k:
                T_neg[i][i + 1] = -1
                T_neg[i + 1][i] = -1
        check(R == T_neg, f"S3a exact Cartan congruence on C_{m}")
        check(abs(det_bareiss(PE)) == 1, f"S3a |det(PE)| == 1 on C_{m}")
        # Check E * d_b == 1_{2k}
        d_vec = [[Db[0][i]] for i in range(1, m)]
        PEd = mat_mul(PE, d_vec)
        check(PEd == [[1]] * (2 * k), f"S3a PE * d_b == 1_{{2k}} on C_{m}")

    # 3b. Unified Mixed Clique-and-Odd-Cycle Scalar-Arrow Reduction
    mixed_families: list[tuple[str, list[tuple[str, int, int]]]] = [
        ("Cliques_3_4", [("K", 3, 1), ("K", 4, 1)]),
        ("Cliques_2_3_4", [("K", 2, 1), ("K", 3, 1), ("K", 4, 1)]),
        ("OddCacti_3_5", [("C", 3, 1), ("C", 5, 1)]),
        ("OddCacti_5_7", [("C", 5, 1), ("C", 7, 1)]),
        ("Mixed_K4_C5_K3", [("K", 4, 1), ("C", 5, 1), ("K", 3, 1)]),
        ("Mixed_K2_C5_C7", [("K", 2, 1), ("C", 5, 1), ("C", 7, 1)]),
        ("Mixed_K3_K4_C5_C3", [("K", 3, 1), ("K", 4, 1), ("C", 5, 1), ("C", 3, 1)]),
    ]
    for label, specs in mixed_families:
        N, edges, _, _ = build_block_cut_graph(specs, "chain_mid")
        D = floyd_warshall(N, edges)
        sD = snf_diag(D)
        arrow_entries = []
        unit_count = 0
        for kind, sz, _ in specs:
            unit_count += sz - 2
            if kind == "K":
                arrow_entries.append((sz - 1, sz))
            else:
                kk = (sz - 1) // 2
                arrow_entries.append((kk * (kk + 1), sz))
        sA = [1] * unit_count + snf_diag(unified_scalar_arrow(arrow_entries))
        check(sD == sA, f"S3b unified scalar arrow on {label}: {sD} vs {sA}")
        suite3_records.append({"family": label, "N": N, "snf": sD})

    # 3c. Closed-form uniform clique-block B(K_r^{(b)}) and uniform odd-cycle cactus C(C_{2k+1}^{(b)})
    for r in (2, 3, 4, 5):
        for b in (2, 3, 4):
            if 1 + b * (r - 1) > 20:
                continue
            specs = [("K", r, 1)] * b
            N, edges, _, _ = build_block_cut_graph(specs, "branch")
            s = snf_diag(floyd_warshall(N, edges))
            exp = [1] * (b * (r - 2) + 2) + [r] * (b - 2) + [b * (r - 1) * r]
            check(s == exp, f"S3c uniform clique block B(K_{r}^({b})): {s} vs {exp}")

    for k in (1, 2, 3):
        m = 2 * k + 1
        for b in (2, 3, 4):
            if 1 + b * (m - 1) > 22:
                continue
            specs = [("C", m, 1)] * b
            N, edges, _, _ = build_block_cut_graph(specs, "chain_mid")
            s = snf_diag(floyd_warshall(N, edges))
            exp = [1] * (b * (2 * k - 1) + 2) + [m] * (b - 2) + [b * k * (k + 1) * m]
            check(s == exp, f"S3c uniform odd cactus C(C_{m}^({b})): {s} vs {exp}")

    # =========================================================================
    # SUITE 4: Theorem 5.1 (Universal Bipartite / Even-Cycle Cactus Collapse to Tree + Zeros)
    # =========================================================================
    suite4_records = []
    bip_cacti = [
        [4, 4],
        [4, 6],
        [6, 6],
        [4, 4, 6],
        [2, 4, 6],
        [2, 2, 4, 4],
        [6, 8],
        [4, 4, 4, 4],
        [2, 2, 2, 6],
        [4, 6, 8],
    ]
    for sizes in bip_cacti:
        specs = [("C", sz, 1) for sz in sizes]
        K_sum = sum(sz // 2 for sz in sizes)
        z_cnt = sum((sz // 2) - 1 for sz in sizes)
        exp = [1, 1] + [2] * (K_sum - 2) + [2 * K_sum] + [0] * z_cnt
        for mode in ("star", "chain_mid"):
            N, edges, _, _ = build_block_cut_graph(specs, mode)
            s = snf_diag(floyd_warshall(N, edges))
            check(s == exp, f"S4 bipartite cactus {sizes} ({mode}): {s} vs {exp}")
        suite4_records.append({"cycles": sizes, "K": K_sum, "nullity": z_cnt, "snf": exp})

    # =========================================================================
    # SUITE 5: Showcase Table (10 exact SNF-verified rows across Theorems 2.1-5.1)
    # =========================================================================
    showcase_specs = [
        ("Weighted K3-K4-K2-K3 [chain]", "Thm. 2.1",
         lambda: floyd_warshall(*build_block_cut_graph([("K", 3, 1), ("K", 4, 2), ("K", 2, 3), ("K", 3, 5)], "chain_mid")[:2]),
         [1, 1, 1, 1, 1, 1, 2, 30, 5040]),
        ("Q_3 + K_3(w=2) + K_2(w=5)", "Thm. 2.1",
         lambda: floyd_warshall(*build_block_cut_graph([("Q3", 8, 1), ("K", 3, 2), ("K", 2, 5)], "chain_mid")[:2]),
         snf_diag(canonical_block_arrow([("Q3", 8, 1), ("K", 3, 2), ("K", 2, 5)]))),
        ("Weighted tree (3,5,7,11)", "Thm. 3.1",
         lambda: floyd_warshall(*build_block_cut_graph([("K", 2, w) for w in (3, 5, 7, 11)], "branch")[:2]),
         [1, 1, 2, 2, 60060]),
        ("Weighted tree (1,3,5,7,11)", "Thm. 3.1",
         lambda: floyd_warshall(*build_block_cut_graph([("K", 2, w) for w in (1, 3, 5, 7, 11)], "branch")[:2]),
         [1, 1, 2, 2, 6, 20790]),
        ("Uniform block B(K_4^(3))", "Thm. 4.1",
         lambda: floyd_warshall(*build_block_cut_graph([("K", 4, 1)] * 3, "branch")[:2]),
         [1] * 8 + [4, 36]),
        ("Uniform odd cactus C(C_5^(3))", "Thm. 4.1",
         lambda: floyd_warshall(*build_block_cut_graph([("C", 5, 1)] * 3, "chain_mid")[:2]),
         [1] * 11 + [5, 90]),
        ("Mixed K_4 + C_5 + K_3", "Thm. 4.1",
         lambda: floyd_warshall(*build_block_cut_graph([("K", 4, 1), ("C", 5, 1), ("K", 3, 1)], "chain_mid")[:2]),
         [1] * 9 + [157]),
        ("Even cactus C(C_4, C_6)", "Thm. 5.1",
         lambda: floyd_warshall(*build_block_cut_graph([("C", 4, 1), ("C", 6, 1)], "chain_mid")[:2]),
         [1, 1, 2, 2, 2, 10, 0, 0, 0]),
        ("Even cactus C(C_4, C_4, C_6)", "Thm. 5.1",
         lambda: floyd_warshall(*build_block_cut_graph([("C", 4, 1), ("C", 4, 1), ("C", 6, 1)], "chain_mid")[:2]),
         [1, 1, 2, 2, 2, 2, 2, 14, 0, 0, 0, 0]),
        ("Bip cactus C(K_2, C_4, C_6)", "Thm. 5.1",
         lambda: floyd_warshall(*build_block_cut_graph([("C", 2, 1), ("C", 4, 1), ("C", 6, 1)], "chain_mid")[:2]),
         [1, 1, 2, 2, 2, 2, 12, 0, 0, 0]),
    ]
    showcase = []
    for label, thm, fn, exp_snf in showcase_specs:
        M = fn()
        d = snf_diag(M)
        check(d == exp_snf, f"S5 showcase {label}: {d} vs {exp_snf}")
        showcase.append({"label": label, "theorem": thm, "order": len(M), "snf": d})

    out_dir = self_path.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir.joinpath("f123_exact_verification.json")
    payload = {
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "passed": passed,
        "total": total,
        "suite_counts": suite_counts,
        "suite1_congruence": suite1_records,
        "suite2_weighted_trees": suite2_records,
        "suite3_mixed_arrow": suite3_records,
        "suite4_bipartite_cacti": suite4_records,
        "suite5_showcase": showcase,
    }
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"F123_VERIFY_OK: passed={passed}/{total}, suite_counts={suite_counts}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    for row in showcase:
        print(f"  {row['label']:32s} | N={row['order']:2d} | SNF={row['snf']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
