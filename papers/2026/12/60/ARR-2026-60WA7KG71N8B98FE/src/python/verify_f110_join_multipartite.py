#!/usr/bin/env python3
"""
verify_f110_join_multipartite.py — Deterministic zero-float, zero true-division
(ast.Div=0) exact integer verification for Frontier F110 (ARR-2026-60WA7KG71N8B98FE):
  - Theorem 2.1: Universal (-1)-Augmented Congruence for Arbitrary k-Fold Joins
    and Exact 2-Cone Distance-Adjacency Duality D(K_2 v G) ~= H_2 (+) (-A(G)-2I)
  - Theorem 3.1: Complete Closed-Form Integral SNF of ALL Complete Multipartite
    Graphs K_{m_1,...,m_k} (all m_i >= 1, including m_i=1, m_i=2, and W=0 resonances)
  - Theorem 4.1: Complete Closed-Form Integral SNF of ALL Generalized Wheels
    K_a v C_m (a >= 1, m >= 3) and Complete Diophantine Singularity/Unimodularity Laws
  - Theorem 5.1: Exact Integral SNF Compression for Lexicographic Products G[K_m]
    and G[bar{K_m}]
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


def adj_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    A = [[0] * n for _ in range(n)]
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    return A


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
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def mat_transpose(A: list[list[int]]) -> list[list[int]]:
    m, n = len(A), len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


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


def diag_snf(vals: list[int]) -> list[int]:
    if not vals:
        return []
    n = len(vals)
    return snf_exact([[vals[i] if i == j else 0 for j in range(n)] for i in range(n)])


def graph_join(graphs: list[tuple[int, list[tuple[int, int]]]]) -> tuple[int, list[tuple[int, int]]]:
    offsets = []
    tot = 0
    for n, _ in graphs:
        offsets.append(tot)
        tot += n
    edges: list[tuple[int, int]] = []
    for idx, (n, e) in enumerate(graphs):
        off = offsets[idx]
        for u, v in e:
            edges.append((off + u, off + v))
    for i in range(len(graphs)):
        for j in range(i + 1, len(graphs)):
            ni, nj = graphs[i][0], graphs[j][0]
            oi, oj = offsets[i], offsets[j]
            for u in range(ni):
                for v in range(nj):
                    edges.append((oi + u, oj + v))
    return tot, edges


def graph_K(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, [(i, j) for i in range(m) for j in range(i + 1, m)]


def graph_E(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, []


def graph_C(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, [(i, (i + 1) % m) for i in range(m)]


def graph_P(m: int) -> tuple[int, list[tuple[int, int]]]:
    return m, [(i, i + 1) for i in range(m - 1)]


def closed_form_multipartite_snf(parts: list[int]) -> list[int]:
    """Closed-form SNF from Theorem 3.1 for arbitrary complete multipartite K_{m_1,...,m_k}."""
    k = len(parts)
    N = sum(parts)
    r1 = sum(1 for m in parts if m == 1)
    r2 = sum(1 for m in parts if m == 2)
    a = [m - 2 for m in parts if m >= 3]
    s = len(a)
    t = r2 + s
    kappa = r1 - t - 1
    n2_base = N - 2 * t - r1
    if t == 0:
        return [1] * (N - 1) + [N - 1]
    if r2 >= 1:
        ds = diag_snf(a)
        if kappa % 2 != 0:
            extra = diag_snf([4] + [2 * d for d in ds])
            return [1] * k + [2] * n2_base + extra + [0] * (r2 - 1)
        else:
            return [1] * (k - 1) + [2] * (n2_base + 2) + [2 * d for d in ds] + [0] * (r2 - 1)
    # r2 == 0, s = t >= 1
    prod_a = 1
    for x in a:
        prod_a *= x
    sum_other = 0
    for i in range(s):
        p = 1
        for j in range(s):
            if j != i:
                p *= a[j]
        sum_other += p
    W = abs(kappa * prod_a - 2 * sum_other)
    if kappa % 2 != 0:
        dt = diag_snf([2] + a)
        pref = dt[: s - 1]
        pp = 1
        for x in pref:
            pp *= x
        assert (2 * W) % pp == 0
        last = (2 * W) // pp
        return [1] * k + [2] * n2_base + [2 * x for x in pref] + [last]
    else:
        if s == 1:
            return [1] * (k - 1) + [2] * (n2_base + 1) + [W]
        ds = diag_snf(a)
        pref = ds[: s - 2]
        pp = 1
        for x in pref:
            pp *= x
        assert W % pp == 0
        last = W // pp
        return [1] * (k - 1) + [2] * (n2_base + 2) + [2 * x for x in pref] + [last]


def closed_form_gen_wheel_snf(a: int, m: int) -> list[int]:
    """Closed-form SNF from Theorem 4.1 for generalized wheel K_a v C_m (a >= 1, m >= 3)."""
    if m % 2 == 1:
        top = abs((a - 2) * m - 4 * (a - 1))
        return [1] * (a + m - 1) + [top]
    s = m // 2
    g = math.gcd(s, a - 1)
    val = abs((a - 2) * s - 2 * (a - 1))
    assert val % g == 0
    second = (s // g) * val
    return [1] * (a + m - 3) + [g, second, 0]


def dist_lex_Km(DG: list[list[int]], m: int) -> list[list[int]]:
    n = len(DG)
    return [
        [(0 if (u == v and a == b) else (1 if u == v else DG[u][v])) for v in range(n) for b in range(m)]
        for u in range(n)
        for a in range(m)
    ]


def dist_lex_Em(DG: list[list[int]], m: int) -> list[list[int]]:
    n = len(DG)
    return [
        [(0 if (u == v and a == b) else (2 if u == v else DG[u][v])) for v in range(n) for b in range(m)]
        for u in range(n)
        for a in range(m)
    ]


def run_all() -> dict:
    src_path = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(src_path)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # Diverse test graphs (including disconnected, asymmetric, bipartite, cyclic)
    G_disc = (5, [(0, 1), (1, 2), (3, 4)])  # P_3 + K_2 (disconnected!)
    G_house = (5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)])
    G_paw = (4, [(0, 1), (1, 2), (2, 0), (2, 3)])
    G_asym6 = (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 2), (1, 4)])

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Augmented Join Congruence & 2-Cone Duality
    # =========================================================================
    s1_results = []

    # 1a. Entrywise congruence U J(G1,...,Gk) U^T == (-1) (+) D(G1 v ... v Gk)
    for label, gs in [
        ("Join_Disc_House", [G_disc, G_house]),
        ("Join_Paw_C5_E3", [G_paw, graph_C(5), graph_E(3)]),
        ("Join_K2_Asym6", [graph_K(2), G_asym6]),
        ("Join_P4_P3_K1", [graph_P(4), graph_P(3), graph_K(1)]),
    ]:
        J_graph = graph_join(gs)
        DJ = dist_matrix(*J_graph)
        N = J_graph[0]
        # Build J_mat
        Jmat = [[0] * (N + 1) for _ in range(N + 1)]
        Jmat[0][0] = -1
        for i in range(1, N + 1):
            Jmat[0][i] = 1
            Jmat[i][0] = 1
        off = 1
        for n, e in gs:
            A = adj_matrix(n, e)
            for i in range(n):
                for j in range(n):
                    # M_i = A(bar{G_i}) - I_n = J_n - 2 I_n - A(G_i)
                    Jmat[off + i][off + j] = 1 - (2 if i == j else 0) - A[i][j]
            off += n
        # U = [[1, 0], [1_N, I_N]]
        U = [[1 if i == j else (1 if j == 0 else 0) for j in range(N + 1)] for i in range(N + 1)]
        assert det_bareiss(U) == 1
        C = mat_mul(mat_mul(U, Jmat), mat_transpose(U))
        assert C[0][0] == -1
        for i in range(1, N + 1):
            assert C[0][i] == 0 and C[i][0] == 0
            for j in range(1, N + 1):
                assert C[i][j] == DJ[i - 1][j - 1]
        s1_results.append({"case": label, "N": N, "passed": True})

    # 1b. Exact 2-Cone Distance-Adjacency Duality D(K_2 v G) ~= H_2 (+) (-A(G) - 2 I_m)
    for label, G in [
        ("2Cone_Disc_P3_K2", G_disc),
        ("2Cone_House", G_house),
        ("2Cone_Paw", G_paw),
        ("2Cone_Asym6", G_asym6),
        ("2Cone_C7", graph_C(7)),
        ("2Cone_C8", graph_C(8)),
        ("2Cone_P6", graph_P(6)),
        ("2Cone_E5", graph_E(5)),
    ]:
        m, e = G
        K2G = graph_join([graph_K(2), G])
        D_K2G = dist_matrix(*K2G)
        A = adj_matrix(m, e)
        # Explicit unimodular congruence V D(K_2 v G) V^T == [[-1,0,0],[0,1,0],[0,0,-A-2I]]
        # In D(K_2 v G): rows 0,1 are K_2 (block [[0,1],[1,0]]), cross is 1, G-block is 2J - 2I - A.
        # Step 1: swap/transform K_2 block: row 0' = row 0, row 1' = row 1 - row 0 => [[0,1],[1,-2]]?
        # Wait: better, direct unimodular congruence V on D(K_2 v G):
        # Set r0 = e0, r1 = e1 - e0, r_{2+i} = e_{2+i} - e0 - e1!
        # Let's verify V D(K_2 v G) V^T explicitly!
        # On {0,1}: [[0,1],[1,0]] -> r0, r1=e1-e0 gives [[0,1],[1,-2]] -> still unimodular (det=-1) and
        # (e_{2+i} - e0 - e1) dot [D]_{., 0} = 1 - 0 - 1 = 0, dot [D]_{., 1} = 1 - 1 - 0 = 0!!
        # AND (e_{2+i} - e0 - e1)^T D (e_{2+j} - e0 - e1) = D[i,j] - 2 - 2 + 2 = (2 - 2 delta_{ij} - A_{ij}) - 2 = -A_{ij} - 2 delta_{ij}!!
        V = [[0] * (m + 2) for _ in range(m + 2)]
        V[0][0] = 1
        V[1][1] = 1
        for i in range(m):
            V[2 + i][2 + i] = 1
            V[2 + i][0] = -1
            V[2 + i][1] = -1
        assert det_bareiss(V) == 1
        C = mat_mul(mat_mul(V, D_K2G), mat_transpose(V))
        assert C[0][0] == 0 and C[0][1] == 1 and C[1][0] == 1 and C[1][1] == 0
        for i in range(m):
            assert C[0][2 + i] == 0 and C[1][2 + i] == 0 and C[2 + i][0] == 0 and C[2 + i][1] == 0
            for j in range(m):
                assert C[2 + i][2 + j] == -A[i][j] - (2 if i == j else 0)
        A2 = [[A[i][j] + (2 if i == j else 0) for j in range(m)] for i in range(m)]
        assert snf_exact(D_K2G) == [1, 1] + snf_exact(A2)
        s1_results.append({"case": label, "m": m, "snf_A2": snf_exact(A2), "passed": True})

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Complete Multipartite Graphs (ALL regimes + W=0)
    # =========================================================================
    s2_results = []
    mp_cases = [
        [1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 1, 2], [1, 1, 4, 6],
        [2, 2], [2, 3], [2, 4], [2, 2, 2], [2, 2, 4, 6], [2, 3, 4], [2, 4, 6],
        [3, 3], [3, 5], [4, 4], [4, 6], [3, 3, 3], [3, 5, 7], [3, 6, 9],
        [4, 4, 4], [4, 6, 8], [2, 2, 2, 2], [2, 4, 4, 8], [3, 3, 4, 4],
        [4, 4, 8, 8], [4, 6, 8, 10], [1, 1, 1, 3, 3, 3], [1, 1, 3, 4, 6],
        # Singular W == 0 resonances (odd & even kappa, s=1,2,3):
        [1, 1, 1, 4],
        [1, 1, 1, 1, 3],
        [1, 1, 1, 1, 1, 1, 1, 3, 3],
        [1, 1, 1, 1, 1, 4, 4],
        [1, 1, 1, 1, 1, 1, 3, 4],
        [1, 1, 1, 1, 1, 1, 1, 4, 4, 4],
        [1, 1, 1, 1, 1, 1, 5, 5, 5],
    ]
    for parts in mp_cases:
        G = graph_join([graph_E(m) for m in parts])
        got = snf_exact(dist_matrix(*G))
        exp = closed_form_multipartite_snf(parts)
        assert got == exp, f"Multipartite fail {parts}: {got} vs {exp}"
        s2_results.append({"parts": parts, "N": sum(parts), "non1": [x for x in got if x != 1], "passed": True})

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Generalized Wheels K_a v C_m (ALL 70 pairs a=1..7, m=3..12)
    # =========================================================================
    s3_results = []
    wheel_pairs = [(a, m) for a in range(1, 8) for m in range(3, 13)]
    for a, m in wheel_pairs:
        G = graph_join([graph_K(a), graph_C(m)])
        got = snf_exact(dist_matrix(*G))
        exp = closed_form_gen_wheel_snf(a, m)
        assert got == exp, f"GenWheel fail K_{a} v C_{m}: {got} vs {exp}"
        s3_results.append({"a": a, "m": m, "non1": [x for x in got if x != 1], "passed": True})

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Lexicographic Products G[K_m] & G[bar{K_m}] + Eq. (13) odd-prime check
    # =========================================================================
    def odd_part(x: int) -> int:
        if x == 0:
            return 0
        while x % 2 == 0:
            x //= 2
        return x

    s4_results = []
    for label, G in [("P4", graph_P(4)), ("C5", graph_C(5)), ("C4", graph_C(4)), ("House", G_house), ("Paw", G_paw)]:
        DG = dist_matrix(*G)
        n = G[0]
        for m in (2, 3, 4):
            # 4a. G[K_m]
            gotK = snf_exact(dist_lex_Km(DG, m))
            coreK = [[m * DG[i][j] + (m - 1 if i == j else 0) for j in range(n)] for i in range(n)]
            expK = [1] * (n * (m - 1)) + snf_exact(coreK)
            assert gotK == expK
            # 4b. G[bar{K_m}] over Z (Eq. 12)
            gotE = snf_exact(dist_lex_Em(DG, m))
            sz = n * (m - 2) + 2 * n
            Mexp = [[0] * sz for _ in range(sz)]
            for i in range(n * (m - 2)):
                Mexp[i][i] = 2
            off = n * (m - 2)
            for i in range(n):
                for j in range(n):
                    Mexp[off + i][off + j] = DG[i][j] + (2 if i == j else 0)
                Mexp[off + i][off + n + i] = 2
                Mexp[off + n + i][off + i] = 2
                Mexp[off + n + i][off + n + i] = 2 * m
            expE = snf_exact(Mexp)
            assert gotE == expE
            # 4c. Odd-part verification of Eq. (13) across all odd primes (including p | m, e.g. p=3 when m=3)
            coreE_odd = [[m * DG[i][j] + (2 * (m - 1) if i == j else 0) for j in range(n)] for i in range(n)]
            got_odd = [odd_part(x) for x in gotE]
            exp_odd = [1] * (n * (m - 1)) + [odd_part(x) for x in snf_exact(coreE_odd)]
            assert got_odd == exp_odd, f"Eq.(13) odd-part fail {label}[E_{m}]: {got_odd} vs {exp_odd}"
            s4_results.append({"base": label, "m": m, "N": n * m, "odd_eq13_passed": True, "passed": True})

    # =========================================================================
    # SUITE 5: Table 1 Showcase (12 representative exact SNFs)
    # =========================================================================
    table1_rows = []
    showcase_specs = [
        ("K_{2,2,4,6}", "mp", [2, 2, 4, 6]),
        ("K_{2,4,6}", "mp", [2, 4, 6]),
        ("K_{3,5,7}", "mp", [3, 5, 7]),
        ("K_{4,4,4}", "mp", [4, 4, 4]),
        ("K_4 v bar{K_3} (W=0)", "mp", [1, 1, 1, 1, 3]),
        ("K_7 v K_{4,4,4} (W=0)", "mp", [1, 1, 1, 1, 1, 1, 1, 4, 4, 4]),
        ("K_2 v G_house", "2cone", G_house),
        ("K_3 v C_7 (unimodular)", "wheel", (3, 7)),
        ("K_6 v C_5 (unique odd sing.)", "wheel", (6, 5)),
        ("K_3 v C_8 (nullity-2)", "wheel", (3, 8)),
        ("K_4 v C_6 (nullity-2)", "wheel", (4, 6)),
        ("C_5[bar{K_3}]", "lexE", (graph_C(5), 3)),
    ]
    for label, kind, arg in showcase_specs:
        if kind == "mp":
            G = graph_join([graph_E(m) for m in arg])
            got = snf_exact(dist_matrix(*G))
            assert got == closed_form_multipartite_snf(arg)
        elif kind == "2cone":
            G = graph_join([graph_K(2), arg])
            got = snf_exact(dist_matrix(*G))
            m, e = arg
            A = adj_matrix(m, e)
            A2 = [[A[i][j] + (2 if i == j else 0) for j in range(m)] for i in range(m)]
            assert got == [1, 1] + snf_exact(A2)
        elif kind == "wheel":
            a, m = arg
            G = graph_join([graph_K(a), graph_C(m)])
            got = snf_exact(dist_matrix(*G))
            assert got == closed_form_gen_wheel_snf(a, m)
        elif kind == "lexE":
            base, m = arg
            DG = dist_matrix(*base)
            got = snf_exact(dist_lex_Em(DG, m))
            G = (base[0] * m, [])
        else:
            raise ValueError(kind)
        table1_rows.append({
            "label": label,
            "kind": kind,
            "order": G[0],
            "ones": got.count(1),
            "non_trivial": [x for x in got if x not in (0, 1)],
            "zeros": got.count(0),
            "passed": True,
        })

    total = len(s1_results) + len(s2_results) + len(s3_results) + len(s4_results) + len(table1_rows)
    payload = {
        "paper_id": "ARR-2026-60WA7KG71N8B98FE",
        "ast_floats": floats,
        "ast_divs": divs,
        "counts": {
            "suite1_join_2cone": len(s1_results),
            "suite2_multipartite": len(s2_results),
            "suite3_gen_wheels": len(s3_results),
            "suite4_lexicographic": len(s4_results),
            "suite5_table1": len(table1_rows),
            "total": total,
        },
        "all_passed": True,
        "suite1": s1_results,
        "suite2": s2_results,
        "suite3": s3_results,
        "suite4": s4_results,
        "table1": table1_rows,
    }
    out_path = src_path.parents[2].joinpath("data", "f110_exact_verification.json")
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1={len(s1_results)} | S2={len(s2_results)} | "
        f"S3={len(s3_results)} | S4={len(s4_results)} | S5_T1={len(table1_rows)} | TOTAL={total} | ALL_PASSED=True"
    )
    return payload


if __name__ == "__main__":
    run_all()
