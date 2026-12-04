#!/usr/bin/env python3
"""Exact zero-float integer verification suite for F129.

Verifies all theorems in F129 over Z and Z_(p) via exact integer Smith Normal Form:
  - Suite 1: Unbalanced complete multipartite graphs K_{m_1,...,m_a} across A
             (I_{a-1} (+) (a-1) (+) 0_{n-a}), L (false-twin shelf + (a+b) core + Kirchhoff
             spanning-tree determinant check), and Q (false-twin shelf + (a+b) core).
  - Suite 2: r-Cones K_r v G across r=1 (L and Q) and r >= 2 (A, L, Q, including
             exact (n+1)-core unit-pivot extraction), plus arbitrary joins G_1 v G_2
             rank-1 edge-coupling collapse across A, L, and Q.
  - Suite 3: Universal Z_(p) line-graph duality for connected and disconnected
             k-regular graphs G across A(L(G)) (odd primes p >= 3), L(L(G))
             (p not dividing 2k: p-Sylow critical-group isomorphism), and Q(L(G))
             (k >= 3, p not dividing 2k-4), tested on regular families including
             K_4, K_5, K_6, K_{3,3}, K_{4,4}, Petersen, Prism K_2 box C_4,
             Mobius ladder M_8, disconnected C_4 U C_4 and K_4 U K_4, plus T(a) = L(K_a).
  - Suite 4: AST purity check enforcing ast_floats=0 and ast_divs=0.
"""
from __future__ import annotations

import ast
import json
import math
import pathlib
from typing import Dict, List, Sequence, Tuple


ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_JSON = ROOT.joinpath("data", "f129_exact_verification.json")


def zeros(r: int, c: int) -> List[List[int]]:
    return [[0] * c for _ in range(r)]


def eye(n: int) -> List[List[int]]:
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def copy_mat(M: Sequence[Sequence[int]]) -> List[List[int]]:
    return [list(row) for row in M]


def mat_add(A: Sequence[Sequence[int]], B: Sequence[Sequence[int]], sa: int = 1, sb: int = 1) -> List[List[int]]:
    r, c = len(A), len(A[0]) if A else 0
    return [[sa * A[i][j] + sb * B[i][j] for j in range(c)] for i in range(r)]


def block_2x2(B00: List[List[int]], B01: List[List[int]], B10: List[List[int]], B11: List[List[int]]) -> List[List[int]]:
    n0, n1 = len(B00), len(B11)
    c0 = len(B00[0]) if B00 else 0
    c1 = len(B01[0]) if B01 else 0
    M = zeros(n0 + n1, c0 + c1)
    for i in range(n0):
        for j in range(c0):
            M[i][j] = B00[i][j]
        for j in range(c1):
            M[i][c0 + j] = B01[i][j]
    for i in range(n1):
        for j in range(c0):
            M[n0 + i][j] = B10[i][j]
        for j in range(c1):
            M[n0 + i][c0 + j] = B11[i][j]
    return M


def block_diag_mats(mats: Sequence[List[List[int]]]) -> List[List[int]]:
    tot = sum(len(M) for M in mats)
    out = zeros(tot, tot)
    off = 0
    for M in mats:
        k = len(M)
        for i in range(k):
            for j in range(k):
                out[off + i][off + j] = M[i][j]
        off += k
    return out


def laplacian_of(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    L = zeros(n, n)
    for i in range(n):
        d = sum(A[i])
        for j in range(n):
            L[i][j] = (d if i == j else 0) - A[i][j]
    return L


def signless_laplacian_of(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    Q = zeros(n, n)
    for i in range(n):
        d = sum(A[i])
        for j in range(n):
            Q[i][j] = (d if i == j else 0) + A[i][j]
    return Q


def _egcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    x0, x1, y0, y1 = 1, 0, 0, 1
    while b != 0:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    if a < 0:
        return (-a, -x0, -y0)
    return (a, x0, y0)


def snf_diag(M: Sequence[Sequence[int]]) -> List[int]:
    m = len(M)
    n = len(M[0]) if m else 0
    A = copy_mat(M)
    k = 0
    limit = min(m, n)
    while k < limit:
        best = None
        best_pos = (-1, -1)
        for i in range(k, m):
            row = A[i]
            for j in range(k, n):
                v = abs(row[j])
                if v != 0 and (best is None or v < best):
                    best = v
                    best_pos = (i, j)
                    if v == 1:
                        break
            if best == 1:
                break
        if best is None:
            break
        pi, pj = best_pos
        if pi != k:
            A[k], A[pi] = A[pi], A[k]
        if pj != k:
            for r in range(k, m):
                A[r][k], A[r][pj] = A[r][pj], A[r][k]
        if A[k][k] < 0:
            for j in range(k, n):
                A[k][j] = -A[k][j]
        while True:
            piv = A[k][k]
            dirty = False
            for i in range(k + 1, m):
                v = A[i][k]
                if v == 0:
                    continue
                if v % piv == 0:
                    q = v // piv
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                else:
                    g, u, w = _egcd(piv, v)
                    a1, b1 = piv // g, v // g
                    rk, ri = A[k], A[i]
                    for j in range(k, n):
                        tk, ti = rk[j], ri[j]
                        rk[j] = u * tk + w * ti
                        ri[j] = -b1 * tk + a1 * ti
                    dirty = True
                    piv = A[k][k]
            for j in range(k + 1, n):
                v = A[k][j]
                if v == 0:
                    continue
                if v % piv == 0:
                    q = v // piv
                    for i in range(k, m):
                        A[i][j] -= q * A[i][k]
                else:
                    g, u, w = _egcd(piv, v)
                    a1, b1 = piv // g, v // g
                    for i in range(k, m):
                        tk, tj = A[i][k], A[i][j]
                        A[i][k] = u * tk + w * tj
                        A[i][j] = -b1 * tk + a1 * tj
                    dirty = True
                    piv = A[k][k]
            if not dirty:
                divisible = True
                for i in range(k + 1, m):
                    row = A[i]
                    for j in range(k + 1, n):
                        if row[j] % piv != 0:
                            for col in range(k, n):
                                A[k][col] += row[col]
                            divisible = False
                            break
                    if not divisible:
                        break
                if divisible:
                    break
        if A[k][k] < 0:
            for j in range(k, n):
                A[k][j] = -A[k][j]
        k += 1
    diag = [A[i][i] for i in range(limit)]
    return sorted(diag, key=lambda x: (x == 0, x))


def snf_key(diag: Sequence[int]) -> List[Tuple[int, int]]:
    out: List[Tuple[int, int]] = []
    for x in diag:
        if out and out[-1][0] == x:
            out[-1] = (x, out[-1][1] + 1)
        else:
            out.append((x, 1))
    return out


def p_adic_val(x: int, p: int) -> int:
    if x == 0:
        return -1
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def snf_local_p(diag: Sequence[int], p: int) -> List[int]:
    """Return sorted Z_(p)-SNF diagonal entries (p^e, or 0 for zero factors)."""
    vals = [0 if x == 0 else p ** p_adic_val(x, p) for x in diag]
    return sorted(vals, key=lambda v: (v == 0, v))


def adj_from_edges(n: int, edges: Sequence[Tuple[int, int]]) -> List[List[int]]:
    A = zeros(n, n)
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    return A


def complete_graph(n: int) -> List[List[int]]:
    return [[0 if i == j else 1 for j in range(n)] for i in range(n)]


def multipartite_graph(ms: Sequence[int]) -> List[List[int]]:
    n = sum(ms)
    A = zeros(n, n)
    pos = 0
    groups = []
    for m in ms:
        groups.append(list(range(pos, pos + m)))
        pos += m
    for gi, g1 in enumerate(groups):
        for gj, g2 in enumerate(groups):
            if gi != gj:
                for u in g1:
                    for v in g2:
                        A[u][v] = 1
    return A


def join_graphs(A1: Sequence[Sequence[int]], A2: Sequence[Sequence[int]]) -> List[List[int]]:
    n1, n2 = len(A1), len(A2)
    J12 = [[1] * n2 for _ in range(n1)]
    J21 = [[1] * n1 for _ in range(n2)]
    return block_2x2(copy_mat(A1), J12, J21, copy_mat(A2))


def line_graph_edges(edges: Sequence[Tuple[int, int]]) -> List[List[int]]:
    m = len(edges)
    AL = zeros(m, m)
    for i in range(m):
        u1, v1 = edges[i]
        for j in range(i + 1, m):
            u2, v2 = edges[j]
            if len({u1, v1} & {u2, v2}) == 1:
                AL[i][j] = 1
                AL[j][i] = 1
    return AL


def unbal_multipartite_core(ms: Sequence[int], op: str) -> Tuple[List[List[int]], List[List[int]]]:
    n = sum(ms)
    a = len(ms)
    active = [i for i, m in enumerate(ms) if m >= 2]
    b = len(active)
    N = a + b
    core = zeros(N, N)
    off = -1 if op == "L" else 1
    for i in range(a):
        di = n - ms[i]
        core[i][i] = di
        for j in range(a):
            if i != j:
                core[i][j] = off
    for idx, i in enumerate(active):
        di = n - ms[i]
        mi = ms[i]
        w = a + idx
        core[i][w] = -(mi - 1) * di
        core[w][i] = -di
        core[w][w] = mi * di
    shelf_vals = []
    for m in ms:
        if m >= 3:
            shelf_vals.extend([n - m] * (m - 2))
    shelf = zeros(len(shelf_vals), len(shelf_vals))
    for i, v in enumerate(shelf_vals):
        shelf[i][i] = v
    return shelf, core


def join_collapsed_core(A1: Sequence[Sequence[int]], A2: Sequence[Sequence[int]], op: str) -> List[List[int]]:
    """Exact rank-1 representative collapse of A, L, Q of G_1 v G_2."""
    n1, n2 = len(A1), len(A2)
    M1 = copy_mat(A1) if op == "A" else (laplacian_of(A1) if op == "L" else signless_laplacian_of(A1))
    M2 = copy_mat(A2) if op == "A" else (laplacian_of(A2) if op == "L" else signless_laplacian_of(A2))
    if op != "A":
        for i in range(n1):
            M1[i][i] += n2
        for i in range(n2):
            M2[i][i] += n1
    # Subtract row 0 & col 0 inside block 1 (indices 1..n1-1) and block 2 (indices 1..n2-1)
    for i in range(1, n1):
        for j in range(n1):
            M1[i][j] -= M1[0][j]
    for j in range(1, n1):
        for i in range(n1):
            M1[i][j] -= M1[i][0]
    for i in range(1, n2):
        for j in range(n2):
            M2[i][j] -= M2[0][j]
    for j in range(1, n2):
        for i in range(n2):
            M2[i][j] -= M2[i][0]
    C12 = zeros(n1, n2)
    C21 = zeros(n2, n1)
    sgn = -1 if op == "L" else 1
    C12[0][0] = sgn
    C21[0][0] = sgn
    return block_2x2(M1, C12, C21, M2)


def run_suite_1() -> Tuple[int, Dict]:
    passed = 0
    showcases = {}
    cases = [
        (1, 1, 1), (1, 1, 1, 1), (1, 1, 1, 1, 1),
        (1, 2), (2, 3), (1, 1, 2), (1, 2, 3), (2, 2, 3), (2, 3, 4),
        (1, 2, 3, 4), (1, 1, 3, 5), (2, 2, 2, 3), (2, 3, 5, 7),
        (1, 2, 4, 5), (2, 3, 3, 5), (1, 2, 2, 3, 4),
    ]
    for ms in cases:
        n = sum(ms)
        a = len(ms)
        A = multipartite_graph(ms)
        # Adjacency: I_{a-1} (+) (a-1) (+) 0_{n-a}
        snA = snf_diag(A)
        expA = [1] * (a - 1) + [a - 1] + [0] * (n - a)
        assert snA == expA, f"S1 A fail {ms}: {snA} vs {expA}"
        passed += 1

        # Laplacian: direct sum of shelf and core + Kirchhoff spanning-tree product check
        L = laplacian_of(A)
        snL = snf_diag(L)
        shelfL, coreL = unbal_multipartite_core(ms, "L")
        assert snL == snf_diag(block_diag_mats([shelfL, coreL])), f"S1 L fail {ms}"
        passed += 1

        # Spanning tree count of K_{m_1,...,m_a} = n^{a-2} * prod (n - m_i)^{m_i - 1}
        nz_prod = 1
        for x in snL:
            if x > 0:
                nz_prod *= x
        tree_pred = (n ** (a - 2))
        for m in ms:
            tree_pred *= ((n - m) ** (m - 1))
        assert nz_prod == tree_pred, f"S1 spanning tree fail {ms}: {nz_prod} vs {tree_pred}"
        passed += 1

        # Signless Laplacian: direct sum of shelf and core
        Q = signless_laplacian_of(A)
        snQ = snf_diag(Q)
        shelfQ, coreQ = unbal_multipartite_core(ms, "Q")
        assert snQ == snf_diag(block_diag_mats([shelfQ, coreQ])), f"S1 Q fail {ms}"
        passed += 1

        if ms in ((1, 2, 3), (2, 3, 4), (1, 2, 3, 4), (2, 3, 5, 7)):
            key = "K_" + "_".join(str(x) for x in ms)
            showcases[key] = {"A": snf_key(snA), "L": snf_key(snL), "Q": snf_key(snQ)}
    return passed, showcases


def run_suite_2() -> Tuple[int, Dict]:
    passed = 0
    showcases = {}
    base_graphs = [
        ("K1", complete_graph(1)),
        ("P3", adj_from_edges(3, [(0, 1), (1, 2)])),
        ("K3", complete_graph(3)),
        ("C4", adj_from_edges(4, [(0, 1), (1, 2), (2, 3), (3, 0)])),
        ("C5", adj_from_edges(5, [(i, (i + 1) % 5) for i in range(5)])),
        ("Paw", adj_from_edges(4, [(0, 1), (1, 2), (0, 2), (2, 3)])),
    ]
    for name, G in base_graphs:
        n = len(G)
        L = laplacian_of(G)
        Q = signless_laplacian_of(G)
        I_n = eye(n)

        # r = 1 cone L(K_1 v G) ~_Z (L(G) + I_n) (+) 0_1 and Q(K_1 v G) I_1 pivot
        cone1 = join_graphs(complete_graph(1), G)
        assert snf_diag(laplacian_of(cone1)) == snf_diag(block_diag_mats([mat_add(L, I_n, 1, 1), [[0]]]))
        Q_c1 = signless_laplacian_of(cone1)
        # Pivot on (u_1=1, h=0) = +1 in join(K_1, G) reduces Q(K_1 v G) to order n
        piv_col = [Q_c1[i][0] for i in range(n + 1)]
        piv_row = [Q_c1[1][j] for j in range(n + 1)]
        Q_c1_red = [
            [Q_c1[i][j] - piv_col[i] * piv_row[j] for j in range(1, n + 1)]
            for i in range(n + 1) if i != 1
        ]
        assert snf_diag(Q_c1) == [1] + snf_diag(Q_c1_red)
        passed += 2

        # r >= 2 cones A(K_r v G), L(K_r v G), and Q(K_r v G)
        for r in (2, 3, 4):
            full_A = join_graphs(complete_graph(r), G)
            MA = block_2x2(G, [[1, 0] for _ in range(n)],
                           [[1] * n, [0] * n], [[0, 1], [r - 1, -r]])
            assert snf_diag(full_A) == [1] * (r - 2) + snf_diag(MA)
            # Additional (u_1=0, h=n) = +1 pivot extraction down to order n + 1
            MA_red = [
                [MA[i][j] - MA[i][n] * MA[0][j] for j in range(n + 2) if j != n]
                for i in range(1, n + 2)
            ]
            assert snf_diag(MA) == [1] + snf_diag(MA_red)
            passed += 2

            ML = block_2x2(mat_add(L, I_n, 1, r), [[-1, 0] for _ in range(n)],
                           [[-1] * n, [0] * n], [[n + r - 1, -(r - 1) * (n + r)], [-(n + r), r * (n + r)]])
            shelfL = zeros(r - 2, r - 2)
            for i in range(r - 2):
                shelfL[i][i] = n + r
            assert snf_diag(laplacian_of(full_A)) == snf_diag(block_diag_mats([shelfL, ML]))
            # Additional (u_1=0, h=n) = -1 pivot extraction down to order n + 1
            ML_red = [
                [ML[i][j] + ML[i][n] * ML[0][j] for j in range(n + 2) if j != n]
                for i in range(1, n + 2)
            ]
            assert snf_diag(ML) == [1] + snf_diag(ML_red)
            passed += 2

            MQ = block_2x2(mat_add(Q, I_n, 1, r), [[1, 0] for _ in range(n)],
                           [[1] * n, [0] * n], [[n + r - 1, -(r - 1) * (n + r - 2)], [-(n + r - 2), r * (n + r - 2)]])
            shelfQ = zeros(r - 2, r - 2)
            for i in range(r - 2):
                shelfQ[i][i] = n + r - 2
            assert snf_diag(signless_laplacian_of(full_A)) == snf_diag(block_diag_mats([shelfQ, MQ]))
            MQ_red = [
                [MQ[i][j] - MQ[i][n] * MQ[0][j] for j in range(n + 2) if j != n]
                for i in range(1, n + 2)
            ]
            assert snf_diag(MQ) == [1] + snf_diag(MQ_red)
            passed += 2

            if name in ("C4", "C5") and r in (2, 3):
                snA_cone = snf_diag(full_A)
                showcases[f"K{r}_v_{name}"] = {
                    "A": snf_key(snA_cone),
                    "L": snf_key(snf_diag(laplacian_of(full_A))),
                    "Q": snf_key(snf_diag(signless_laplacian_of(full_A))),
                }
                if name == "C4" and r == 2:
                    assert snA_cone == [1, 1, 1, 3, 0, 0]
                    passed += 1
                if name == "C5" and r == 3:
                    assert snA_cone == [1] * 7 + [11]
                    passed += 1

    # Arbitrary joins G_1 v G_2 across A, L, Q
    join_pairs = [
        ("P3", base_graphs[1][1], "C4", base_graphs[3][1]),
        ("K3", base_graphs[2][1], "C5", base_graphs[4][1]),
        ("C4", base_graphs[3][1], "Paw", base_graphs[5][1]),
        ("P3", base_graphs[1][1], "C5", base_graphs[4][1]),
    ]
    for n1, G1, n2, G2 in join_pairs:
        J = join_graphs(G1, G2)
        assert snf_diag(J) == snf_diag(join_collapsed_core(G1, G2, "A"))
        assert snf_diag(laplacian_of(J)) == snf_diag(join_collapsed_core(G1, G2, "L"))
        assert snf_diag(signless_laplacian_of(J)) == snf_diag(join_collapsed_core(G1, G2, "Q"))
        passed += 3
    return passed, showcases


def run_suite_3() -> Tuple[int, Dict]:
    passed = 0
    showcases = {}
    reg_families = [
        ("K3", 3, 2, [(0, 1), (1, 2), (0, 2)]),
        ("C4", 4, 2, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C5", 5, 2, [(i, (i + 1) % 5) for i in range(5)]),
        ("K4", 4, 3, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("K3,3", 6, 3, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("Prism_C4", 8, 3, [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]),
        ("Mobius_M8", 8, 3, [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]),
        ("Petersen", 10, 3, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]),
        ("K5", 5, 4, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("K4,4", 8, 4, [(i, 4 + j) for i in range(4) for j in range(4)]),
        ("K6", 6, 5, [(i, j) for i in range(6) for j in range(i + 1, 6)]),
        ("C4_disj_C4", 8, 2, [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4)]),
        ("K4_disj_K4", 8, 3, [(i, j) for i in range(4) for j in range(i + 1, 4)] + [(4 + i, 4 + j) for i in range(4) for j in range(i + 1, 4)]),
    ]
    test_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
    # Non-regular simple graphs (general Theorem 4.1(1)-(2) without regularity)
    nonreg_families = [
        ("Paw", 4, [(0, 1), (1, 2), (0, 2), (2, 3)]),
        ("Diamond", 4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]),
        ("House", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]),
        ("Wheel_W5", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]),
        ("Bowtie", 5, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 4)]),
    ]
    for name, n, edges in nonreg_families:
        m = len(edges)
        assert m >= n
        A = adj_from_edges(n, edges)
        Q = signless_laplacian_of(A)
        AL = line_graph_edges(edges)
        I_n = eye(n)
        I_m = eye(m)
        B = [[1 if i in e else 0 for e in edges] for i in range(n)]
        BtB = [[sum(B[r][i] * B[r][j] for r in range(n)) for j in range(m)] for i in range(m)]
        # Part (1): general Sylvester identity for c in (2, 3, 5, 7)
        for c in (2, 3, 5, 7):
            lhs_mat = block_diag_mats([I_n, mat_add(I_m, BtB, c, -1)])
            rhs_mat = block_diag_mats([I_m, mat_add(I_n, Q, c, -1)])
            sn_lhs = snf_diag(lhs_mat)
            sn_rhs = snf_diag(rhs_mat)
            for p in test_primes:
                if c % p != 0:
                    assert snf_local_p(sn_lhs, p) == snf_local_p(sn_rhs, p), f"S3 nonreg Sylv fail {name} c={c} p={p}"
                    passed += 1
        # Part (2): A(L(G)) ~_{Z_(p)} I_{m-n} (+) (Q(G) - 2 I_n) for all odd p
        snAL = snf_diag(AL)
        expA_pad = [1] * (m - n) + snf_diag(mat_add(Q, I_n, 1, -2))
        for p in test_primes:
            if p != 2:
                assert snf_local_p(snAL, p) == snf_local_p(expA_pad, p), f"S3 nonreg A fail {name} p={p}"
                passed += 1

    for name, n, k, edges in reg_families:
        m = len(edges)
        assert m == (n * k) // 2
        A = adj_from_edges(n, edges)
        L = laplacian_of(A)
        Q = signless_laplacian_of(A)
        AL = line_graph_edges(edges)
        LL = laplacian_of(AL)
        QL = signless_laplacian_of(AL)
        I_n = eye(n)

        snAL = snf_diag(AL)
        snLL = snf_diag(LL)
        snQL = snf_diag(QL)
        snQm2 = snf_diag(mat_add(Q, I_n, 1, -2))
        snL = snf_diag(L)
        snQsh = snf_diag(mat_add(Q, I_n, 1, 2 * k - 4))

        # (i) A(L(G)) ~_{Z_(p)} I_{m-n} (+) (Q(G) - 2I_n) for all odd p
        expA_pad = [1] * (m - n) + snQm2
        for p in test_primes:
            if p != 2:
                assert snf_local_p(snAL, p) == snf_local_p(expA_pad, p), f"S3 A fail {name} p={p}"
                passed += 1

        # (ii) L(L(G)) ~_{Z_(p)} I_{m-n} (+) L(G) for all p not dividing 2k
        expL_pad = [1] * (m - n) + snL
        for p in test_primes:
            if (2 * k) % p != 0:
                assert snf_local_p(snLL, p) == snf_local_p(expL_pad, p), f"S3 L fail {name} p={p}"
                passed += 1

        # (iii) Q(L(G)) ~_{Z_(p)} I_{m-n} (+) (Q(G) + (2k-4)I_n) for k >= 3, p not dividing 2k-4
        if k >= 3:
            expQ_pad = [1] * (m - n) + snQsh
            for p in test_primes:
                if (2 * k - 4) % p != 0:
                    assert snf_local_p(snQL, p) == snf_local_p(expQ_pad, p), f"S3 Q fail {name} p={p}"
                    passed += 1

        if name in ("K4", "K3,3", "Petersen", "K5", "K6"):
            showcases[f"L({name})"] = {"A": snf_key(snAL), "L": snf_key(snLL), "Q": snf_key(snQL)}
    return passed, showcases


def check_ast_purity() -> Tuple[int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, (ast.Div, ast.AugAssign)) and (
            isinstance(node, ast.Div) or isinstance(node.op, ast.Div)
        ):
            divs += 1
    assert floats == 0 and divs == 0
    return floats, divs


def main() -> int:
    p1, sh1 = run_suite_1()
    p2, sh2 = run_suite_2()
    p3, sh3 = run_suite_3()
    ast_floats, ast_divs = check_ast_purity()
    passed = p1 + p2 + p3 + 1
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "suite_counts": {
            "suite1_unbalanced_multipartite": p1,
            "suite2_rcone_and_arbitrary_joins": p2,
            "suite3_regular_line_graph_Zp_duality": p3,
            "suite4_ast_purity": 1,
        },
        "total_passed": passed,
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "showcases": {
            "multipartite": sh1,
            "cones": sh2,
            "line_graphs": sh3,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"F129_VERIFY_OK: passed={passed}/{passed}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
