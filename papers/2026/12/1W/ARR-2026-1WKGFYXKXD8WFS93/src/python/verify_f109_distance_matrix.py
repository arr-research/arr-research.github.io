#!/usr/bin/env python3
"""
verify_f109_distance_matrix.py — Deterministic zero-float, zero-division
exact integer verification for Frontier F109 (ARR-2026-1WKGFYXKXD8WFS93):
  - Theorem 2.1: Universal Cartesian-Product / Pointed-Wedge Distance Matrix
    Integral Congruence Duality and Basepoint-Independence
  - Theorem 2.2: Universal Arbitrary-Block-Cut-Tree Integral Congruence Invariance
  - Theorem 3.1: Universal Cyclic-Gromov Arrowhead SNF Theorem (Heterogeneous
    Block Graphs & Mixed Hamming Graphs)
  - Theorem 4.1: Even-Cycle Isometric Path Collapse, Odd-Cycle Gromov Inverse
    Identity, Cactus Graphs, Mixed Tori, and Block-Cactus Hybrids
"""
from __future__ import annotations

import ast
import json
import math
from collections import deque
from pathlib import Path


def ast_audit_zero_float_zero_div(src_path: Path) -> tuple[int, int]:
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            divs += 1
    return floats, divs


def dist_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj: list[list[int]] = [[] for _ in range(n)]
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
            du = d[u] + 1
            for w in adj[u]:
                if d[w] == -1:
                    d[w] = du
                    q.append(w)
        assert all(x >= 0 for x in d), "Graph must be connected"
        D[s] = d
    return D


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m, k, n = len(A), len(B), len(B[0])
    return [
        [sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)]
        for i in range(m)
    ]


def mat_transpose(A: list[list[int]]) -> list[list[int]]:
    m, n = len(A), len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def kron(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    out = [[0] * (na * nb) for _ in range(ma * mb)]
    for i in range(ma):
        for j in range(na):
            aij = A[i][j]
            if aij == 0:
                continue
            for r in range(mb):
                for c in range(nb):
                    out[i * mb + r][j * nb + c] = aij * B[r][c]
    return out


def E_root(n: int, root: int = 0) -> list[list[int]]:
    """Unimodular centering matrix: row 0 = e_root^T, other rows = e_i^T - e_root^T."""
    rows: list[list[int]] = []
    r0 = [0] * n
    r0[root] = 1
    rows.append(r0)
    for i in range(n):
        if i == root:
            continue
        ri = [0] * n
        ri[i] = 1
        ri[root] = -1
        rows.append(ri)
    return rows


def det_bareiss(M: list[list[int]]) -> int:
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n):
        if A[k][k] == 0:
            piv = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    piv = i
                    break
            if piv == -1:
                return 0
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        pk = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pk - A[i][k] * A[k][j]
                assert num % prev == 0
                A[i][j] = num // prev
        prev = pk
    return sign * A[n - 1][n - 1]


def snf_exact(M: list[list[int]]) -> list[int]:
    A = [row[:] for row in M]
    m, n = len(A), len(A[0])
    r = 0
    lim = min(m, n)
    while r < lim:
        while True:
            best = None
            for i in range(r, m):
                for j in range(r, n):
                    v = abs(A[i][j])
                    if v != 0 and (best is None or v < best[0]):
                        best = (v, i, j)
            if best is None:
                return [abs(A[i][i]) for i in range(r)] + [0] * (lim - r)
            _, pi, pj = best
            if pi != r:
                A[r], A[pi] = A[pi], A[r]
            if pj != r:
                for i in range(m):
                    A[i][r], A[i][pj] = A[i][pj], A[i][r]
            if A[r][r] < 0:
                A[r] = [-x for x in A[r]]
            piv = A[r][r]
            changed = False
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    for j in range(r, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][r] != 0:
                        changed = True
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        changed = True
            if changed:
                continue
            bad_row = -1
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        bad_row = i
                        break
                if bad_row != -1:
                    break
            if bad_row != -1:
                for j in range(r, n):
                    A[r][j] += A[bad_row][j]
                continue
            break
        r += 1
    out = [abs(A[i][i]) for i in range(lim)]
    for i in range(len(out) - 1):
        if out[i] == 0:
            assert out[i + 1] == 0
        elif out[i + 1] != 0:
            assert out[i + 1] % out[i] == 0
    return out


# --- Graph constructors ---
def graph_K(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, [(i, j) for i in range(m) for j in range(i + 1, m)]


def graph_C(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, [(i, (i + 1) % m) for i in range(m)]


def graph_P(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, [(i, i + 1) for i in range(m - 1)]


def graph_star(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, [(0, i) for i in range(1, m)]


def graph_cart(G1: tuple[int, list[tuple[int, int]]], G2: tuple[int, list[tuple[int, int]]]) -> tuple[int, list[tuple[int, int]]]:
    n1, e1 = G1
    n2, e2 = G2
    edges: list[tuple[int, int]] = []
    for u in range(n1):
        for a, b in e2:
            edges.append((u * n2 + a, u * n2 + b))
    for v in range(n2):
        for a, b in e1:
            edges.append((a * n2 + v, b * n2 + v))
    return n1 * n2, edges


def graph_cart_many(gs: list[tuple[int, list[tuple[int, int]]]]) -> tuple[int, list[tuple[int, int]]]:
    acc = gs[0]
    for g in gs[1:]:
        acc = graph_cart(acc, g)
    return acc


def graph_wedge(G1: tuple[int, list[tuple[int, int]]], v1: int, G2: tuple[int, list[tuple[int, int]]], v2: int) -> tuple[int, list[tuple[int, int]]]:
    n1, e1 = G1
    n2, e2 = G2
    mp = {v2: v1}
    idx = n1
    for i in range(n2):
        if i != v2:
            mp[i] = idx
            idx += 1
    return n1 + n2 - 1, list(e1) + [(mp[a], mp[b]) for a, b in e2]


def gromov_block(D: list[list[int]], root: int = 0) -> tuple[list[int], list[list[int]]]:
    n = len(D)
    others = [i for i in range(n) if i != root]
    dvec = [D[i][root] for i in others]
    G = [[D[i][j] - D[i][root] - D[root][j] for j in others] for i in others]
    return dvec, G


def bordered_gromov_matrix(blocks: list[tuple[list[int], list[list[int]]]]) -> list[list[int]]:
    M = 1 + sum(len(dv) for dv, _ in blocks)
    mat = [[0] * M for _ in range(M)]
    off = 1
    for dv, G in blocks:
        k = len(dv)
        for i in range(k):
            mat[0][off + i] = dv[i]
            mat[off + i][0] = dv[i]
            for j in range(k):
                mat[off + i][off + j] = G[i][j]
        off += k
    return mat


def master_block_cactus_snf(blocks: list[tuple[str, int]], cart_total_N: int | None = None) -> list[int]:
    """Closed-form SNF from Theorems 3.1 & 4.1 for cliques ('K', m), odd/even cycles ('C', m), and trees ('T', m)."""
    pairs: list[tuple[int, int]] = []
    zeros_local = 0
    total_n = 1
    for kind, m in blocks:
        total_n += m - 1
        if kind == "K":
            pairs.append((m - 1, m))
        elif kind == "T":
            for _ in range(m - 1):
                pairs.append((1, 2))
        elif kind == "C":
            if m % 2 == 1:
                r = (m - 1) // 2
                pairs.append((r * (r + 1), m))
            else:
                s = m // 2
                zeros_local += s - 1
                for _ in range(s):
                    pairs.append((1, 2))
        else:
            raise ValueError(f"Unknown block kind: {kind}")
    b = len(pairs)
    n_eff = total_n - zeros_local
    if b == 1:
        a1, _ = pairs[0]
        core = [1] * (n_eff - 1) + [a1]
    else:
        cs = [c for _, c in pairs]
        S = 0
        for i, (a, _) in enumerate(pairs):
            prod_other = 1
            for j in range(b):
                if j != i:
                    prod_other *= cs[j]
            S += a * prod_other
        diag_c = [[cs[i] if i == j else 0 for j in range(b)] for i in range(b)]
        ds = snf_exact(diag_c)
        prod_prefix = 1
        for x in ds[: b - 2]:
            prod_prefix *= x
        assert S % prod_prefix == 0
        last = S // prod_prefix
        core = [1] * (n_eff - b + 1) + ds[: b - 2] + [last]
    extra_zeros = zeros_local if cart_total_N is None else (cart_total_N - n_eff)
    return core + [0] * extra_zeros


def run_all() -> dict:
    src_path = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(src_path)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # Asymmetric 2-connected graphs for Theorems 2.1 and 2.2
    G_asym6 = (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 2), (1, 4)])
    G_house = (5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)])
    G_diam = (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)])
    G_k23 = (5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)])
    G_w5 = (5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (4, 1)])
    T_asym5 = (5, [(0, 1), (1, 2), (1, 3), (3, 4)])

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Exact Cartesian-Product / Wedge Congruence Duality
    # =========================================================================
    s1_results = []

    # 1a. Explicit entrywise congruence (E1 x E2) D(G1 [] G2) (E1 x E2)^T == M(G1,G2) (+) 0
    for label, A, rA, B, rB in [
        ("Asym6_x_House_r0_0", G_asym6, 0, G_house, 0),
        ("Asym6_x_House_r3_4", G_asym6, 3, G_house, 4),
        ("Diam_x_K23_r0_2", G_diam, 0, G_k23, 2),
        ("W5_x_C5_r0_0", G_w5, 0, graph_C(5), 0),
        ("Asym6_x_C4_r2_1", G_asym6, 2, graph_C(4), 1),
    ]:
        P = graph_cart(A, B)
        DP = dist_matrix(*P)
        EA = E_root(A[0], rA)
        EB = E_root(B[0], rB)
        assert abs(det_bareiss(EA)) == 1 and abs(det_bareiss(EB)) == 1
        EAB = kron(EA, EB)
        C = mat_mul(mat_mul(EAB, DP), mat_transpose(EAB))
        # Indices of support: (0,0), (i,0) for i=1..nA-1, (0,j) for j=1..nB-1
        nA, nB = A[0], B[0]
        supp = [0] + [i * nB for i in range(1, nA)] + [j for j in range(1, nB)]
        supp_set = set(supp)
        for u in range(nA * nB):
            for v in range(nA * nB):
                if u not in supp_set or v not in supp_set:
                    assert C[u][v] == 0
        core_C = [[C[u][v] for v in supp] for u in supp]
        DA = dist_matrix(*A)
        DB = dist_matrix(*B)
        M_exp = bordered_gromov_matrix([gromov_block(DA, rA), gromov_block(DB, rB)])
        assert core_C == M_exp
        W = graph_wedge(A, rA, B, rB)
        snf_P = snf_exact(DP)
        snf_W = snf_exact(dist_matrix(*W))
        assert snf_P == snf_W + [0] * (nA * nB - (nA + nB - 1))
        s1_results.append({"case": label, "N": nA * nB, "M": nA + nB - 1, "snf_W": snf_W, "passed": True})

    # 1b. Basepoint independence across all 6 vertices of asymmetric G_asym6 wedged with G_house
    snf_ref = snf_exact(dist_matrix(*graph_wedge(G_asym6, 0, G_house, 0)))
    for v1 in range(6):
        snf_v = snf_exact(dist_matrix(*graph_wedge(G_asym6, v1, G_house, (v1 * 2) % 5)))
        assert snf_v == snf_ref
        s1_results.append({"case": f"Basepoint_Asym6_v{v1}", "snf": snf_v, "passed": True})

    # 1c. Hypercubes Q_2..Q_5 & 3-fold products & tree products
    for k in range(2, 6):
        Qk = graph_cart_many([graph_K(2) for _ in range(k)])
        got = snf_exact(dist_matrix(*Qk))
        exp = [1, 1] + [2] * (k - 2) + [2 * k] + [0] * ((1 << k) - k - 1)
        assert got == exp
        s1_results.append({"case": f"Hypercube_Q{k}", "N": 1 << k, "M": k + 1, "passed": True})

    for label, gs in [
        ("3fold_K2_K3_K4", [graph_K(2), graph_K(3), graph_K(4)]),
        ("3fold_P3_P4_K2", [graph_P(3), graph_P(4), graph_K(2)]),
        ("3fold_C4_C4_K2", [graph_C(4), graph_C(4), graph_K(2)]),
        ("TreeProd_S4_P4", [graph_star(4), graph_P(4)]),
        ("TreeProd_Tasym5_P3", [T_asym5, graph_P(3)]),
    ]:
        P = graph_cart_many(gs)
        W = gs[0]
        for g in gs[1:]:
            W = graph_wedge(W, 0, g, 0)
        snf_P = snf_exact(dist_matrix(*P))
        snf_W = snf_exact(dist_matrix(*W))
        assert snf_P == snf_W + [0] * (P[0] - W[0])
        s1_results.append({"case": label, "N": P[0], "M": W[0], "passed": True})

    # =========================================================================
    # SUITE 2: Theorem 2.2 — Arbitrary 2-Connected Block-Cut Tree Invariance
    # =========================================================================
    s2_results = []
    block_sets = [
        ("Asym6_House_Diam", [G_asym6, G_house, G_diam]),
        ("K23_W5_C5", [G_k23, G_w5, graph_C(5)]),
        ("Asym6_C6_K4_Diam", [G_asym6, graph_C(6), graph_K(4), G_diam]),
        ("House_K23_W5_K2", [G_house, G_k23, G_w5, graph_K(2)]),
        ("Diam_Diam_C5_C4", [G_diam, G_diam, graph_C(5), graph_C(4)]),
    ]
    for label, blks in block_sets:
        # Star wedge at vertex 0
        G_star = blks[0]
        for b in blks[1:]:
            G_star = graph_wedge(G_star, 0, b, 0)
        snf_star = snf_exact(dist_matrix(*G_star))
        # Path chain using last vertex of previous block and non-zero vertex of next block
        G_path = blks[0]
        attach = G_path[0] - 1
        for idx, b in enumerate(blks[1:], start=1):
            G_path = graph_wedge(G_path, attach, b, idx % b[0])
            attach = G_path[0] - 1
        snf_path = snf_exact(dist_matrix(*G_path))
        assert snf_path == snf_star
        # Bordered Gromov direct matrix M(B_1,...,B_b)
        M_blk = bordered_gromov_matrix([gromov_block(dist_matrix(*b), 0) for b in blks])
        snf_M = snf_exact(M_blk)
        assert snf_M == snf_star
        s2_results.append({"case": f"{label}_PathVsStar", "n": G_star[0], "snf_non1": [x for x in snf_star if x != 1], "passed": True})
        s2_results.append({"case": f"{label}_DirectGromov", "n": G_star[0], "passed": True})

    # Additional caterpillar / branched 4-block gluing tests
    for label, blks in [
        ("Branched_Asym6_House_K23_C5", [G_asym6, G_house, G_k23, graph_C(5)]),
        ("Branched_W5_Diam_C6_K3", [G_w5, G_diam, graph_C(6), graph_K(3)]),
    ]:
        # Glue b1 at v=1 of b0, b2 at v=2 of b0, b3 at last vertex of b1
        G_br = graph_wedge(blks[0], 1, blks[1], 1)
        last_b1 = G_br[0] - 1
        G_br = graph_wedge(G_br, 2, blks[2], 2)
        G_br = graph_wedge(G_br, last_b1, blks[3], 1)
        M_blk = bordered_gromov_matrix([gromov_block(dist_matrix(*b), 0) for b in blks])
        assert snf_exact(dist_matrix(*G_br)) == snf_exact(M_blk)
        s2_results.append({"case": label, "n": G_br[0], "passed": True})

    # =========================================================================
    # SUITE 3: Theorem 3.1 — Heterogeneous Block Graphs & Mixed Hamming Graphs
    # =========================================================================
    s3_results = []
    block_tuples = [
        (2, 4), (4, 4), (2, 4, 4), (3, 6, 9), (2, 3, 4, 6),
        (4, 6, 8, 12), (3, 5, 7), (6, 10, 15), (2, 2, 4, 4, 8),
        (3, 3, 6, 6), (5, 5, 5, 5), (4, 4, 6, 6, 12),
    ]
    for ms in block_tuples:
        G = graph_K(ms[0])
        attach = G[0] - 1
        for m in ms[1:]:
            G = graph_wedge(G, attach, graph_K(m), 0)
            attach = G[0] - 1
        got = snf_exact(dist_matrix(*G))
        exp = master_block_cactus_snf([("K", m) for m in ms])
        assert got == exp
        s3_results.append({"case": f"BlockGraph_{ms}", "n": G[0], "non1": [x for x in got if x != 1], "passed": True})

    hamming_tuples = [
        (2, 4), (3, 3), (3, 6), (2, 3, 4),
        (3, 3, 3), (2, 2, 2, 2), (2, 2, 5), (2, 4, 4),
    ]
    for ms in hamming_tuples:
        P = graph_cart_many([graph_K(m) for m in ms])
        got = snf_exact(dist_matrix(*P))
        exp = master_block_cactus_snf([("K", m) for m in ms], cart_total_N=P[0])
        assert got == exp
        s3_results.append({"case": f"MixedHamming_{ms}", "N": P[0], "non1_0": [x for x in got if x not in (0, 1)], "zeros": got.count(0), "passed": True})

    # =========================================================================
    # SUITE 4: Theorem 4.1 — Odd/Even Cycles, Tori, and Mixed Block-Cactus
    # =========================================================================
    s4_results = []

    # 4a. Odd-cycle exact Gromov inverse identity G * (4 J - (2r+1) H_r) == (2r+1) I_{2r}
    for r in range(1, 11):
        m = 2 * r + 1
        DC = dist_matrix(*graph_C(m))
        _, G = gromov_block(DC, 0)
        sz = 2 * r
        Hr = [[0] * sz for _ in range(sz)]
        for i in range(sz):
            vi = i + 1
            for j in range(sz):
                vj = j + 1
                if i == j:
                    Hr[i][j] = 2
                elif (vi - vj) % m in (r, r + 1):
                    Hr[i][j] = 1
        Binv = [[4 - m * Hr[i][j] for j in range(sz)] for i in range(sz)]
        prod = mat_mul(G, Binv)
        for i in range(sz):
            for j in range(sz):
                assert prod[i][j] == (m if i == j else 0)
        assert snf_exact(G) == [1] * (sz - 1) + [m]
        s4_results.append({"case": f"OddCycle_GromovInv_C{m}", "r": r, "passed": True})

    # 4b. Even-cycle exact unimodular congruence U D(C_{2s}) U^T == D(P_{s+1}) (+) 0_{s-1}
    for s in range(2, 8):
        m = 2 * s
        DC = dist_matrix(*graph_C(m))
        # U keeps rows 0..s and replaces row (s+j) by row(s+j) + row(j) - row(s) - row(0) for j=1..s-1
        U = [[0] * m for _ in range(m)]
        for i in range(s + 1):
            U[i][i] = 1
        for j in range(1, s):
            row = s + j
            U[row][row] = 1
            U[row][j] = 1
            U[row][s] = -1
            U[row][0] = -1
        assert abs(det_bareiss(U)) == 1
        Cmat = mat_mul(mat_mul(U, DC), mat_transpose(U))
        DP = dist_matrix(*graph_P(s + 1))
        for i in range(m):
            for j in range(m):
                expected = DP[i][j] if (i <= s and j <= s) else 0
                assert Cmat[i][j] == expected
        s4_results.append({"case": f"EvenCycle_Collapse_C{m}", "s": s, "passed": True})

    # 4c. Even, odd, and mixed 2D/3D tori
    tori_specs = [
        ("Torus_C4_C4", [("C", 4), ("C", 4)]),
        ("Torus_C4_C6", [("C", 4), ("C", 6)]),
        ("Torus_C6_C6", [("C", 6), ("C", 6)]),
        ("Torus_C4_C8", [("C", 4), ("C", 8)]),
        ("Torus_C3_C5", [("C", 3), ("C", 5)]),
        ("Torus_C5_C5", [("C", 5), ("C", 5)]),
        ("Torus_C3_C4", [("C", 3), ("C", 4)]),
        ("Torus_C5_C6", [("C", 5), ("C", 6)]),
        ("Torus_C3_C3_C3", [("C", 3), ("C", 3), ("C", 3)]),
        ("PrismTorus_C4_C4_K2", [("C", 4), ("C", 4), ("K", 2)]),
    ]
    for label, spec in tori_specs:
        gs = [graph_C(m) if k == "C" else graph_K(m) for k, m in spec]
        P = graph_cart_many(gs)
        got = snf_exact(dist_matrix(*P))
        exp = master_block_cactus_snf(spec, cart_total_N=P[0])
        assert got == exp
        s4_results.append({"case": label, "N": P[0], "non1_0": [x for x in got if x not in (0, 1)], "zeros": got.count(0), "passed": True})

    # =========================================================================
    # SUITE 5: Table 1 Showcase — Heterogeneous Block-Cactus & Hybrid Products
    # =========================================================================
    table1_specs = [
        ("K2^4 (Q_4)", "cart", [("K", 2), ("K", 2), ("K", 2), ("K", 2)]),
        ("K_2 [] K_3 [] K_4", "cart", [("K", 2), ("K", 3), ("K", 4)]),
        ("K_3 [] K_3 [] K_3 (H(3,3))", "cart", [("K", 3), ("K", 3), ("K", 3)]),
        ("C_4 [] C_6", "cart", [("C", 4), ("C", 6)]),
        ("C_5 [] C_6", "cart", [("C", 5), ("C", 6)]),
        ("C_3 [] C_3 [] C_3", "cart", [("C", 3), ("C", 3), ("C", 3)]),
        ("Block(3,6,9)", "cactus", [("K", 3), ("K", 6), ("K", 9)]),
        ("Block(4,6,8,12)", "cactus", [("K", 4), ("K", 6), ("K", 8), ("K", 12)]),
        ("Cactus(K4,C5,C6)", "cactus", [("K", 4), ("C", 5), ("C", 6)]),
        ("Cactus(C5,C5,C5,K5)", "cactus", [("C", 5), ("C", 5), ("C", 5), ("K", 5)]),
        ("Cactus(K6,C9,K3,C4)", "cactus", [("K", 6), ("C", 9), ("K", 3), ("C", 4)]),
        ("Cactus(K4,K6,C3,C9,C6)", "cactus", [("K", 4), ("K", 6), ("C", 3), ("C", 9), ("C", 6)]),
    ]
    s5_results = []
    for label, mode, spec in table1_specs:
        if mode == "cart":
            gs = [graph_C(m) if k == "C" else graph_K(m) for k, m in spec]
            G = graph_cart_many(gs)
            got = snf_exact(dist_matrix(*G))
            exp = master_block_cactus_snf(spec, cart_total_N=G[0])
        else:
            def mk(k: str, m: int) -> tuple[int, list[tuple[int, int]]]:
                return graph_C(m) if k == "C" else graph_K(m)
            G = mk(*spec[0])
            attach = G[0] - 1
            for k, m in spec[1:]:
                G = graph_wedge(G, attach, mk(k, m), 0)
                attach = G[0] - 1
            got = snf_exact(dist_matrix(*G))
            exp = master_block_cactus_snf(spec)
        assert got == exp
        ones = got.count(1)
        zeros = got.count(0)
        mid = [x for x in got if x not in (0, 1)]
        s5_results.append({
            "label": label,
            "mode": mode,
            "order": G[0],
            "ones": ones,
            "non_trivial": mid,
            "zeros": zeros,
            "passed": True,
        })

    total = len(s1_results) + len(s2_results) + len(s3_results) + len(s4_results) + len(s5_results)
    payload = {
        "paper_id": "ARR-2026-1WKGFYXKXD8WFS93",
        "ast_floats": floats,
        "ast_divs": divs,
        "counts": {
            "suite1_cart_wedge": len(s1_results),
            "suite2_block_cut": len(s2_results),
            "suite3_block_hamming": len(s3_results),
            "suite4_cycles_tori": len(s4_results),
            "suite5_table1": len(s5_results),
            "total": total,
        },
        "all_passed": True,
        "suite1": s1_results,
        "suite2": s2_results,
        "suite3": s3_results,
        "suite4": s4_results,
        "table1": s5_results,
    }
    out_path = src_path.parents[2].joinpath("data", "f109_exact_verification.json")
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1={len(s1_results)} | S2={len(s2_results)} | "
        f"S3={len(s3_results)} | S4={len(s4_results)} | S5_T1={len(s5_results)} | TOTAL={total} | ALL_PASSED=True"
    )
    return payload


if __name__ == "__main__":
    run_all()
