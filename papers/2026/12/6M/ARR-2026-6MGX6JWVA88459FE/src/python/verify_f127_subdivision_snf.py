#!/usr/bin/env python3
"""Exact arbitrary-precision integer verification for F127:
Universal Integral Smith Normal Forms of k-Subdivision Graphs
Across Adjacency, Laplacian, and Signless Laplacian Operators.

Zero floating-point constants, zero true-division operators (AST self-audited).
"""
from __future__ import annotations

import ast
import json
from pathlib import Path


def ast_audit(py_path: Path) -> tuple[int, int]:
    tree = ast.parse(py_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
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


def mat_copy(M: list[list[int]]) -> list[list[int]]:
    return [row[:] for row in M]


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    r, k, c = len(A), len(B), len(B[0]) if B else 0
    C = zeros(r, c)
    for i in range(r):
        Ai = A[i]
        Ci = C[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(c):
                    Ci[j] += a * Bt[j]
    return C


def mat_transpose(A: list[list[int]]) -> list[list[int]]:
    if not A:
        return []
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def det_bareiss(M: list[list[int]]) -> int:
    n = len(M)
    if n == 0:
        return 1
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_row = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_row = i
                    break
            if swap_row == -1:
                return 0
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - aik * A[k][j]) // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


def snf_diag(M: list[list[int]]) -> list[int]:
    m = len(M)
    n = len(M[0]) if m else 0
    A = [row[:] for row in M]
    k = 0
    while k < m and k < n:
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(A[i][j])
                if v != 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            break
        _, bi, bj = best
        if bi != k:
            A[k], A[bi] = A[bi], A[k]
        if bj != k:
            for r in range(m):
                A[r][k], A[r][bj] = A[r][bj], A[r][k]
        if A[k][k] < 0:
            A[k] = [-x for x in A[k]]
        while True:
            changed = False
            piv = A[k][k]
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    q = A[i][k] // piv
                    for j in range(n):
                        A[i][j] -= q * A[k][j]
                    if A[i][k] != 0:
                        A[k], A[i] = A[i], A[k]
                        if A[k][k] < 0:
                            A[k] = [-x for x in A[k]]
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // piv
                    for i in range(m):
                        A[i][j] -= q * A[i][k]
                    if A[k][j] != 0:
                        for i in range(m):
                            A[i][k], A[i][j] = A[i][j], A[i][k]
                        if A[k][k] < 0:
                            A[k] = [-x for x in A[k]]
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            bad_row = -1
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if A[i][j] % piv != 0:
                        bad_row = i
                        break
                if bad_row != -1:
                    break
            if bad_row != -1:
                for j in range(n):
                    A[k][j] += A[bad_row][j]
                continue
            break
        k += 1
    return [A[i][i] for i in range(min(m, n))]


def build_subdiv_adj(n: int, edges: list[tuple[int, int]], k: int) -> list[list[int]]:
    """Build adjacency matrix of k-subdivision Sub_k(G) with k >= 1."""
    tot = n + len(edges) * (k - 1)
    A = zeros(tot, tot)
    nxt = n
    for u, v in edges:
        if k == 1:
            A[u][v] = 1
            A[v][u] = 1
        else:
            prev = u
            for _ in range(k - 1):
                cur = nxt
                nxt += 1
                A[prev][cur] = 1
                A[cur][prev] = 1
                prev = cur
            A[prev][v] = 1
            A[v][prev] = 1
    return A


def lap_from_adj(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    L = zeros(n, n)
    for i in range(n):
        L[i][i] = sum(A[i])
        for j in range(n):
            if i != j and A[i][j]:
                L[i][j] = -A[i][j]
    return L


def signless_from_adj(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    Q = zeros(n, n)
    for i in range(n):
        Q[i][i] = sum(A[i])
        for j in range(n):
            if i != j and A[i][j]:
                Q[i][j] = A[i][j]
    return Q


def component_counts(n: int, edges: list[tuple[int, int]]) -> tuple[int, int, int]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    color = [-1] * n
    cb = 0
    co = 0
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        q = [s]
        bip = True
        for u in q:
            for w in adj[u]:
                if color[w] == -1:
                    color[w] = 1 - color[u]
                    q.append(w)
                elif color[w] == color[u]:
                    bip = False
        if bip:
            cb += 1
        else:
            co += 1
    return cb, co, cb + co


def predict_subdiv_adj_snf(n: int, edges: list[tuple[int, int]], k: int) -> list[int]:
    cb, co, c = component_counts(n, edges)
    m = len(edges)
    if k % 2 == 1:
        A0 = build_subdiv_adj(n, edges, 1)
        return [1] * ((k - 1) * m) + snf_diag(A0)
    if k % 4 == 2:
        ones = (k - 2) * m + 2 * (n - cb - co)
        twos = 2 * co
        zero_cnt = m - n + 2 * cb
        return [1] * ones + [2] * twos + [0] * zero_cnt
    ones = (k - 2) * m + 2 * (n - c)
    zero_cnt = m - n + 2 * c
    return [1] * ones + [0] * zero_cnt


def predict_subdiv_lap_snf(n: int, edges: list[tuple[int, int]], k: int) -> list[int]:
    _, _, c = component_counts(n, edges)
    m = len(edges)
    L0 = lap_from_adj(build_subdiv_adj(n, edges, 1))
    s_all = snf_diag(L0)
    nz = [x for x in s_all if x > 0]
    r = n - c
    beta1 = m - r
    if k == 1:
        return s_all
    if beta1 <= r:
        suffix = nz[r - beta1:]
    else:
        suffix = [1] * (beta1 - r) + nz
    ones_len = (k - 2) * m + 2 * r
    return [1] * ones_len + [k * x for x in suffix] + [0] * c


def predict_subdiv_signless_snf(n: int, edges: list[tuple[int, int]], k: int) -> list[int]:
    if k % 2 == 0:
        return predict_subdiv_lap_snf(n, edges, k)
    cb, _, _ = component_counts(n, edges)
    m = len(edges)
    Q0 = signless_from_adj(build_subdiv_adj(n, edges, 1))
    q_all = snf_diag(Q0)
    nz = [x for x in q_all if x > 0]
    rq = n - cb
    beta_q = m - rq
    if beta_q <= rq:
        prefix = nz[:rq - beta_q]
        suffix = nz[rq - beta_q:]
        ones_len = (k - 1) * m
    else:
        prefix = []
        suffix = [1] * (beta_q - rq) + nz
        ones_len = (k - 2) * m + 2 * rq
    return [1] * ones_len + prefix + [k * x for x in suffix] + [0] * cb


def path_adj_matrix(len_v: int) -> list[list[int]]:
    M = zeros(len_v, len_v)
    for i in range(len_v - 1):
        M[i][i + 1] = 1
        M[i + 1][i] = 1
    return M


def path_internal_signless(k: int) -> list[list[int]]:
    m = k - 1
    M = zeros(m, m)
    for i in range(m):
        M[i][i] = 2
        if i + 1 < m:
            M[i][i + 1] = 1
            M[i + 1][i] = 1
    return M


def explicit_odd_adj_congruence(n: int, edges: list[tuple[int, int]], t: int):
    """Explicit GL_N(Z) congruence collapsing A(Sub_{2t+1}(G)) to
    (bigoplus_e A(P_{2t})) (+) ((-1)^t A(G))."""
    k = 2 * t + 1
    A = build_subdiv_adj(n, edges, k)
    N = len(A)
    m = len(edges)
    # Build inverse of A(P_{2t}) analytically (integer entries in {-1, 0, 1})
    Hp = path_adj_matrix(2 * t)
    assert abs(det_bareiss(Hp)) == 1
    Hinv = zeros(2 * t, 2 * t)
    # Inverse of path adjacency P_{2t} for t>=1:
    # Solve P_{2t} x = e_r directly via parity alternating +/-1
    for col in range(2 * t):
        rhs = [1 if idx == col else 0 for idx in range(2 * t)]
        sol = [0] * (2 * t)
        val = 0
        for p in range(0, 2 * t, 2):
            val = rhs[p] - val
            if p + 1 < 2 * t:
                sol[p + 1] = val
        val = 0
        for p in range(2 * t - 1, 0, -2):
            val = rhs[p] - val
            sol[p - 1] = val
        for r in range(2 * t):
            Hinv[r][col] = sol[r]
    assert mat_mul(Hp, Hinv) == eye(2 * t)

    # Congruence matrix P = [[I_n, -C^T H_inv], [0, I_{2tm}]] where A = [[0, C^T], [C, H_big]]
    P = eye(N)
    sign_factor = -1 if (t % 2 == 1) else 1
    for ei, (u, v) in enumerate(edges):
        base = n + ei * (2 * t)
        for j in range(2 * t):
            P[u][base + j] -= Hinv[0][j]
            P[v][base + j] -= Hinv[2 * t - 1][j]
    M = mat_mul(mat_mul(P, A), mat_transpose(P))
    return A, P, M, Hp, sign_factor


def main() -> int:
    self_path = Path(__file__).resolve()
    ast_floats, ast_divs = ast_audit(self_path)
    assert ast_floats == 0 and ast_divs == 0, f"AST audit failed: floats={ast_floats}, divs={ast_divs}"

    passed = 0
    total = 0
    suite_counts: dict[str, int] = {}

    def check(cond: bool, label: str, suite: str) -> None:
        nonlocal passed, total
        total += 1
        suite_counts[suite] = suite_counts.get(suite, 0) + 1
        if not cond:
            raise AssertionError(f"FAILED [{suite}]: {label}")
        passed += 1

    def compress_snf(d: list[int]) -> list[list[int]]:
        from collections import Counter
        c = Counter(d)
        return [[val, c[val]] for val in sorted(c, key=lambda x: (x == 0, x))]

    K3 = [(0, 1), (1, 2), (0, 2)]
    K4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    K5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    C4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    C4e = C4 + [(0, 2)]
    K23 = [(i, 2 + j) for i in range(2) for j in range(3)]
    K33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    P4 = [(0, 1), (1, 2), (2, 3)]
    Bull = [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4)]
    Theta222e = [(0, 1), (0, 2), (1, 3), (2, 3), (0, 4), (4, 3), (0, 3)]
    Pet = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    W5 = [(0, i) for i in range(1, 5)] + [(1, 2), (2, 3), (3, 4), (4, 1)]
    K3_C4 = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (5, 6), (3, 6)]
    K4_K3 = [(i, j) for i in range(4) for j in range(i + 1, 4)] + [(4, 5), (5, 6), (4, 6)]
    K5_P3 = K5 + [(5, 6), (6, 7)]
    E3 = []
    K2 = [(0, 1)]
    K3_K1 = K3

    # =========================================================================
    # SUITE 1: Theorem 2.1 — 4-Periodic Adjacency SNF & Explicit GL Congruence
    # =========================================================================
    adj_graphs = [
        ("E3", 3, E3), ("K2", 2, K2), ("P4", 4, P4), ("C4", 4, C4),
        ("K3", 3, K3), ("Bull", 5, Bull), ("C4+e", 4, C4e), ("W5", 5, W5),
        ("K4", 4, K4), ("K2,3", 5, K23), ("K3,3", 6, K33),
        ("K3+K1", 4, K3_K1), ("K3+C4", 7, K3_C4), ("K4+K3", 7, K4_K3),
    ]
    for name, n, edges in adj_graphs:
        for k in range(1, 7):
            Ak = build_subdiv_adj(n, edges, k)
            sn = snf_diag(Ak)
            exp = predict_subdiv_adj_snf(n, edges, k)
            check(sn == exp, f"Thm 2.1 A(Sub_{k}({name})): {compress_snf(sn)} vs {compress_snf(exp)}", "S1a")

    # Explicit odd-k congruence checks (Bareiss |det P| = 1 and block check)
    for name, n, edges in [("K3", 3, K3), ("C4+e", 4, C4e), ("K4", 4, K4), ("K2,3", 5, K23), ("K3+C4", 7, K3_C4)]:
        A0 = build_subdiv_adj(n, edges, 1)
        for t in (1, 2):
            A, P, M, Hp, sf = explicit_odd_adj_congruence(n, edges, t)
            check(abs(det_bareiss(P)) == 1, f"|det P| == 1 on Sub_{2*t+1}({name})", "S1b")
            ok_blk = True
            for i in range(n):
                for j in range(n):
                    if M[i][j] != sf * A0[i][j]:
                        ok_blk = False
            N = len(M)
            for i in range(N):
                for j in range(N):
                    if i < n and j < n:
                        continue
                    elif i >= n and j >= n:
                        ei = (i - n) // (2 * t)
                        ej = (j - n) // (2 * t)
                        li = (i - n) % (2 * t)
                        lj = (j - n) % (2 * t)
                        exp_v = Hp[li][lj] if ei == ej else 0
                        if M[i][j] != exp_v:
                            ok_blk = False
                    else:
                        if M[i][j] != 0:
                            ok_blk = False
            check(ok_blk, f"Explicit P A(Sub_{2*t+1}({name})) P^T == (-1)^t A (+) m*A(P_{2*t})", "S1b")

    # =========================================================================
    # SUITE 2: Lemma 3.1 & Theorem 3.2 — Primitive Cut-Cycle Duality & Universal L(Sub_k(G))
    # =========================================================================
    # Explicit Cut-Cycle Lemma checks on spanning tree + cycle basis
    prim_cases = [("K3", 3, K3), ("C4+e", 4, C4e), ("K4", 4, K4), ("K2,3", 5, K23), ("K5", 5, K5)]
    for name, n, edges in prim_cases:
        m = len(edges)
        # Spanning tree via BFS
        adj = [[] for _ in range(n)]
        for ei, (u, v) in enumerate(edges):
            adj[u].append((v, ei))
            adj[v].append((u, ei))
        seen = {0}
        q = [0]
        tree_e = []
        parent_e = {}
        depth = {0: 0}
        while q:
            u = q.pop(0)
            for w, ei in adj[u]:
                if w not in seen:
                    seen.add(w)
                    tree_e.append(ei)
                    parent_e[w] = (u, ei)
                    depth[w] = depth[u] + 1
                    q.append(w)
        tree_set = set(tree_e)
        chords = [ei for ei in range(m) if ei not in tree_set]
        # Build primitive X (rows 0..n-2 of d1) and primitive Y (fundamental cycles)
        D1 = zeros(n, m)
        for ei, (u, v) in enumerate(edges):
            D1[u][ei] = 1
            D1[v][ei] = -1
        X = D1[1:]  # (n-1) x m
        Y = zeros(len(chords), m)
        for ci, ce in enumerate(chords):
            u, v = edges[ce]
            # Find path u -> v in tree using oriented edge weights so d1 * y = 0
            # Edge ce has D1[u][ce]=+1, D1[v][ce]=-1; we want cycle adding path from v to u
            path_edges = []
            # Get tree path u -> 0 and v -> 0
            def root_path(x):
                res = []
                cur = x
                while cur != 0:
                    p, pei = parent_e[cur]
                    # D1[cur][pei] is +1 if cur == edges[pei][0] else -1
                    res.append((pei, 1 if cur == edges[pei][0] else -1))
                    cur = p
                return res
            Y[ci][ce] = 1
            for pei, sgn in root_path(v):
                Y[ci][pei] += sgn
            for pei, sgn in root_path(u):
                Y[ci][pei] -= sgn
        # Verify X Y^T == 0, det(X^T | Y^T) == +/- tau(G), and SNF(X X^T (+) I_beta) == SNF(I_r (+) Y Y^T)
        XYt = mat_mul(X, mat_transpose(Y))
        check(XYt == zeros(n - 1, len(chords)), f"Orthogonal cut-cycle complementarity on {name}", "S2a")
        XXt = mat_mul(X, mat_transpose(X))
        YYt = mat_mul(Y, mat_transpose(Y))
        XtYt = mat_transpose(X + Y)
        check(abs(det_bareiss(XtYt)) == abs(det_bareiss(XXt)) == abs(det_bareiss(YYt)),
              f"Unimodular determinant |(X^T|Y^T)| == det(L_red) == det(Y Y^T) on {name}", "S2a")
        check(sorted(snf_diag(XXt) + [1] * len(chords), key=lambda z: (z == 0, z)) == sorted([1] * (n - 1) + snf_diag(YYt), key=lambda z: (z == 0, z)),
              f"Primitive cokernel duality L vs cycle Gram on {name}", "S2a")

    lap_graphs = adj_graphs + [("K5", 5, K5), ("K5+P3", 8, K5_P3), ("Theta222+e", 5, Theta222e), ("Petersen", 10, Pet)]
    for name, n, edges in lap_graphs:
        ks = (1, 2, 3, 4) if name in ("K5+P3", "Petersen") else (1, 2, 3, 4, 5, 6)
        for k in ks:
            Ak = build_subdiv_adj(n, edges, k)
            snL = snf_diag(lap_from_adj(Ak))
            expL = predict_subdiv_lap_snf(n, edges, k)
            check(snL == expL, f"Thm 3.2 L(Sub_{k}({name}))", "S2b")

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Universal Signless Laplacian Q(Sub_k(G)) Local-Global Law
    # =========================================================================
    for name, n, edges in lap_graphs:
        ks = (1, 2, 3, 4) if name in ("K5+P3", "Petersen") else (1, 2, 3, 4, 5, 6)
        for k in ks:
            Ak = build_subdiv_adj(n, edges, k)
            snQ = snf_diag(signless_from_adj(Ak))
            expQ = predict_subdiv_signless_snf(n, edges, k)
            check(snQ == expQ, f"Thm 4.1 Q(Sub_{k}({name}))", "S3a")

    # Check det(Q_int) = k for internal signless chain blocks k=2..10
    for k in range(2, 11):
        Qi = path_internal_signless(k)
        check(det_bareiss(Qi) == k, f"Thm 4.1 det(2I_{k-1}+A(P_{k-1})) == {k}", "S3b")
        check(snf_diag(Qi) == [1] * (k - 2) + [k], f"SNF(Q_int({k})) == (1^{k-2}, {k})", "S3b")

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Closed-Form K_n, Odd-Unicyclic Cycle-Length Law & B^T B Contrast
    # =========================================================================
    # 4a. K_n (n=3..6), k=2..4: exact closed-form L
    for n in (3, 4, 5, 6):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = len(edges)
        for k in (2, 3, 4):
            Ak = build_subdiv_adj(n, edges, k)
            beta1 = m - (n - 1)
            r = n - 1
            expL = [1] * ((k - 2) * m + 2 * r) + [k] * (beta1 - (n - 2)) + [k * n] * (n - 2) + [0]
            check(snf_diag(lap_from_adj(Ak)) == expL, f"Thm 5.1(i) L(Sub_{k}(K_{n}))", "S4a")

    # 4b. Connected odd-unicyclic (including pendant-tree unicyclic Paw=C3+e, Bull) for odd & even k
    unicyclic_cases = [
        ("C3", 3, K3, 3),
        ("Paw (C3+e)", 4, K3 + [(0, 3)], 3),
        ("Bull", 5, Bull, 3),
        ("C5+2pendants", 7, [(i, (i + 1) % 5) for i in range(5)] + [(0, 5), (2, 6)], 5),
    ]
    for name, n, edges, ell in unicyclic_cases:
        for k in (2, 3, 4, 5):
            Ak = build_subdiv_adj(n, edges, k)
            snQ = snf_diag(signless_from_adj(Ak))
            if k % 2 == 1:
                check(snQ == [1] * (k * n - 1) + [4], f"Thm 5.1(ii) odd k={k} on {name}", "S4b")
            else:
                check(snQ == [1] * (k * n - 2) + [k * ell, 0], f"Thm 5.1(ii) even k={k} l={ell} on {name}", "S4b")

    # 4c. Contrast Q(G) = B B^T vs B^T B = A(L(G)) + 2 I_m across trees and dense graphs
    contrast_records = []
    for name, n, edges in [("K2", 2, K2), ("P3", 3, [(0, 1), (1, 2)]), ("K3", 3, K3), ("K4", 4, K4), ("K5", 5, K5), ("K3+K4", 7, [(0,1),(1,2),(0,2),(3,4),(3,5),(3,6),(4,5),(4,6),(5,6)])]:
        m = len(edges)
        B = zeros(n, m)
        for ei, (u, v) in enumerate(edges):
            B[u][ei] = 1
            B[v][ei] = 1
        Q = mat_mul(B, mat_transpose(B))
        Ke = mat_mul(mat_transpose(B), B)
        nzQ = [x for x in snf_diag(Q) if x > 0]
        nzKe = [x for x in snf_diag(Ke) if x > 0]
        check(nzQ != nzKe if name != "K3" else nzQ == nzKe, f"B B^T vs B^T B contrast on {name}", "S4c")
        contrast_records.append({"graph": name, "nz_Q": nzQ, "nz_BTB": nzKe})

    # =========================================================================
    # SUITE 5: Showcase Table (10 Exact Showcase Verification Checks)
    # =========================================================================
    showcase_specs = [
        ("A(Sub_3(K_5))", "Thm. 2.1", build_subdiv_adj(5, K5, 3), [1] * 24 + [4]),
        ("A(Sub_6(K_4)) [k=2 mod 4]", "Thm. 2.1", build_subdiv_adj(4, K4, 6), [1] * 30 + [2, 2, 0, 0]),
        ("A(Sub_4(K_4)) [k=0 mod 4]", "Thm. 2.1", build_subdiv_adj(4, K4, 4), [1] * 18 + [0] * 4),
        ("L(Sub_3(K_5))", "Thm. 3.2", lap_from_adj(build_subdiv_adj(5, K5, 3)), [1] * 18 + [3] * 3 + [15] * 3 + [0]),
        ("L(Sub_4(Petersen))", "Thm. 3.2", lap_from_adj(build_subdiv_adj(10, Pet, 4)), [1] * 48 + [4, 4, 8, 40, 40, 40, 0]),
        ("L(Sub_3(K_3,3))", "Thm. 3.2", lap_from_adj(build_subdiv_adj(6, K33, 3)), [1] * 19 + [3, 9, 9, 27, 0]),
        ("Q(Sub_5(K_3)) [unicyclic]", "Thm. 4.1", signless_from_adj(build_subdiv_adj(3, K3, 5)), [1] * 14 + [4]),
        ("Q(Sub_3(K_5)) [odd k, m>n]", "Thm. 4.1", signless_from_adj(build_subdiv_adj(5, K5, 3)), [1] * 20 + [3, 9, 9, 9, 72]),
        ("Q(Sub_4(K_5)) [even k=4]", "Thm. 4.1", signless_from_adj(build_subdiv_adj(5, K5, 4)), [1] * 28 + [4] * 3 + [20] * 3 + [0]),
        ("Q(Sub_3(Theta222+e))", "Thm. 4.1", signless_from_adj(build_subdiv_adj(5, Theta222e, 3)), [1] * 16 + [2, 6, 36]),
    ]
    showcase = []
    for label, thm, M, exp_snf in showcase_specs:
        d = snf_diag(M)
        check(d == exp_snf, f"Showcase {label}: {compress_snf(d)} vs {compress_snf(exp_snf)}", "S5")
        showcase.append({"label": label, "theorem": thm, "order": len(M), "snf_compressed": compress_snf(d)})

    out_dir = self_path.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir.joinpath("f127_exact_verification.json")
    payload = {
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "passed": passed,
        "total": total,
        "suite_counts": suite_counts,
        "contrast_BTB": contrast_records,
        "suite5_showcase": showcase,
    }
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"F127_VERIFY_OK: passed={passed}/{total}, suite_counts={suite_counts}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
