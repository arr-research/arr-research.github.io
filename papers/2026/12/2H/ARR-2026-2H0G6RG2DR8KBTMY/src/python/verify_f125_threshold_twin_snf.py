#!/usr/bin/env python3
"""
verify_f125_threshold_twin_snf.py — Exact zero-float, zero-true-division integer
verification for Frontier F125:
  - Theorem 2.1: Universal Twin-Module Unimodular Collapse for arbitrary finite
    simple graphs across Adjacency A(G), Seidel S(G), Distance D(G) (connected),
    and Laplacian L(G), with explicit P, Q in GL_n(Z) (Bareiss |det P|=|det Q|=1).
  - Theorem 3.1: Complete Closed-Form Adjacency SNF of every threshold graph
    (both a_1 >= 1 and a_1 = 0 cases, plus trailing isolated vertices).
  - Theorem 4.1: Universal Seidel Cyclicity SNF(S(G)) = (1^{n-1}, Delta_S(m)),
    exact tridiagonal continuant law, universal nonsingularity for n >= 2, and
    exact Pell (m_j=1) & every-third Fibonacci (m_j=2) specializations.
  - Theorem 5.1: Mod-2 Distance-Adjacency duality for diameter <= 2 graphs and
    connected threshold graphs, plus exact closed-form Distance SNF and unique
    singularity theorem (a,b) in {(3,4),(4,3)} for complete split graphs K_b v E_a.

Strictly zero-float, zero-true-division (AST self-audited).
"""
from __future__ import annotations

import ast
import json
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


# --- Matrix row/col op trackers ---
def row_add(P: list[list[int]], M: list[list[int]], dst: int, src: int, c: int) -> None:
    if c == 0:
        return
    n = len(M)
    for j in range(n):
        P[dst][j] += c * P[src][j]
        M[dst][j] += c * M[src][j]


def col_add(Q: list[list[int]], M: list[list[int]], dst: int, src: int, c: int) -> None:
    if c == 0:
        return
    n = len(M)
    for i in range(n):
        Q[i][dst] += c * Q[i][src]
        M[i][dst] += c * M[i][src]


# --- Graph builders ---
def modular_blowup(H_adj: list[list[int]], sizes: list[int], types: list[int]) -> list[list[int]]:
    """Build modular blowup H[G_1, ..., G_k], tau_i=0 -> E_{m_i}, tau_i=1 -> K_{m_i}."""
    k = len(sizes)
    part_of: list[int] = []
    for i, m in enumerate(sizes):
        part_of.extend([i] * m)
    n = len(part_of)
    A = zeros(n, n)
    for u in range(n):
        pu = part_of[u]
        for v in range(u + 1, n):
            pv = part_of[v]
            if pu == pv:
                if types[pu] == 1:
                    A[u][v] = 1
                    A[v][u] = 1
            else:
                if H_adj[pu][pv]:
                    A[u][v] = 1
                    A[v][u] = 1
    return A


def seidel_from_adj(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[0 if i == j else (1 - 2 * A[i][j]) for j in range(n)] for i in range(n)]


def lap_from_adj(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    L = zeros(n, n)
    for i in range(n):
        L[i][i] = sum(A[i])
        for j in range(n):
            if i != j and A[i][j]:
                L[i][j] = -1
    return L


def dist_from_adj(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    D = zeros(n, n)
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = [s]
        for u in q:
            for v in range(n):
                if A[u][v] and dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert all(x >= 0 for x in dist), "Graph must be connected for distance matrix"
        D[s] = dist
    return D


def threshold_from_runs(runs: list[tuple[int, int]], trailing_iso: int = 0) -> list[list[int]]:
    """Build threshold graph: step j adds a_j isolated vertices then joins K_{b_j}."""
    n = 0
    A: list[list[int]] = []
    for a, b in runs:
        if a > 0:
            n += a
            for row in A:
                row.extend([0] * a)
            for _ in range(a):
                A.append([0] * n)
        if b > 0:
            old = n
            n += b
            for row in A:
                row.extend([1] * b)
            for i in range(b):
                A.append([1] * old + [0 if j == i else 1 for j in range(b)])
    if trailing_iso > 0:
        n += trailing_iso
        for row in A:
            row.extend([0] * trailing_iso)
        for _ in range(trailing_iso):
            A.append([0] * n)
    return A


def threshold_from_blocks(ms: list[int], start_clique: bool = False) -> list[list[int]]:
    """Build threshold graph from alternating twin-block sizes (m_1, ..., m_k)."""
    n = 0
    A: list[list[int]] = []
    for idx, m in enumerate(ms):
        is_clq = ((idx % 2 == 1) != start_clique)
        old = n
        n += m
        bit = 1 if is_clq else 0
        for row in A:
            row.extend([bit] * m)
        for i in range(m):
            if is_clq:
                A.append([1] * old + [0 if j == i else 1 for j in range(m)])
            else:
                A.append([0] * n)
    return A


# --- Explicit P, Q constructors for Theorem 2.1 ---
def explicit_twin_adj_PQ(H_adj: list[list[int]], sizes: list[int], types: list[int]):
    A = modular_blowup(H_adj, sizes, types)
    n = len(A)
    P, Q = eye(n), eye(n)
    M = mat_copy(A)
    heads: list[int] = []
    off = 0
    for i, m in enumerate(sizes):
        h = off
        heads.append(h)
        if types[i] == 0:
            for t in range(h + 1, h + m):
                row_add(P, M, t, h, -1)
                col_add(Q, M, t, h, -1)
        else:
            for t in range(h + 1, h + m):
                row_add(P, M, t, h, -1)
            for t in range(h + 1, h + m):
                col_add(Q, M, h, t, 1)
        off += m
    # Clear non-head entries in head rows using true-twin non-head rows (which are -e_t^T)
    off = 0
    for i, m in enumerate(sizes):
        h = off
        if types[i] == 1:
            for t in range(h + 1, h + m):
                for hr in heads:
                    if M[hr][t] != 0:
                        row_add(P, M, hr, t, M[hr][t])
        off += m
    return A, P, Q, M, heads


def explicit_twin_seidel_PQ(H_adj: list[list[int]], sizes: list[int], types: list[int]):
    A = modular_blowup(H_adj, sizes, types)
    S = seidel_from_adj(A)
    n = len(S)
    P, Q = eye(n), eye(n)
    M = mat_copy(S)
    heads: list[int] = []
    off = 0
    for i, m in enumerate(sizes):
        h = off
        heads.append(h)
        for t in range(h + 1, h + m):
            row_add(P, M, t, h, -1)
        for t in range(h + 1, h + m):
            col_add(Q, M, h, t, 1)
        off += m
    # Non-head row t in part i is -sigma_i e_t^T where sigma_i = 1 - 2*tau_i in {+1, -1}
    off = 0
    for i, m in enumerate(sizes):
        h = off
        sig = 1 - 2 * types[i]
        piv = -sig  # -1 for false twins, +1 for true twins
        for t in range(h + 1, h + m):
            for hr in heads:
                if M[hr][t] != 0:
                    row_add(P, M, hr, t, -M[hr][t] * piv)
        off += m
    return S, P, Q, M, heads


def explicit_twin_dist_PQ(H_adj: list[list[int]], sizes: list[int], types: list[int]):
    A = modular_blowup(H_adj, sizes, types)
    D = dist_from_adj(A)
    n = len(D)
    P, Q = eye(n), eye(n)
    M = mat_copy(D)
    heads: list[int] = []
    extras: list[int] = []
    decoupled_1: list[int] = []
    decoupled_2: list[int] = []
    off = 0
    for i, m in enumerate(sizes):
        h = off
        heads.append(h)
        if types[i] == 1:
            for t in range(h + 1, h + m):
                row_add(P, M, t, h, -1)
            for t in range(h + 1, h + m):
                col_add(Q, M, h, t, 1)
            for t in range(h + 1, h + m):
                decoupled_1.append(t)
        else:
            if m >= 2:
                # Symmetric subtraction kills all off-block coupling on t >= h+1
                for t in range(h + 1, h + m):
                    row_add(P, M, t, h, -1)
                    col_add(Q, M, t, h, -1)
                extras.append(h + 1)
                if m >= 3:
                    for t in range(h + 2, h + m):
                        row_add(P, M, t, h + 1, -1)
                    for t in range(h + 2, h + m):
                        col_add(Q, M, h + 1, t, 1)
                    # Now row t (t >= h+2) is purely -2 e_t^T; row h has +2, row h+1 has -2
                    for t in range(h + 2, h + m):
                        row_add(P, M, h, t, 1)
                        row_add(P, M, h + 1, t, -1)
                        decoupled_2.append(t)
        off += m
    # Clear remaining non-head true-twin entries in head rows (note: false-twin extras already have 0 off-block!)
    for t in decoupled_1:
        for hr in heads:
            if M[hr][t] != 0:
                row_add(P, M, hr, t, M[hr][t])
    return D, P, Q, M, heads, extras, decoupled_1, decoupled_2


def explicit_twin_lap_PQ(H_adj: list[list[int]], sizes: list[int], types: list[int]):
    A = modular_blowup(H_adj, sizes, types)
    L = lap_from_adj(A)
    n = len(L)
    P, Q = eye(n), eye(n)
    M = mat_copy(L)
    heads: list[int] = []
    extras: list[int] = []
    decoupled: list[tuple[int, int]] = []  # (index, Delta_i)
    k = len(sizes)
    off = 0
    for i, m in enumerate(sizes):
        h = off
        heads.append(h)
        d_ext = sum(sizes[j] for j in range(k) if j != i and H_adj[i][j])
        delta_i = d_ext + types[i] * m
        if m >= 2:
            for t in range(h + 1, h + m):
                row_add(P, M, t, h, -1)
                col_add(Q, M, t, h, -1)
            extras.append(h + 1)
            if m >= 3:
                for t in range(h + 2, h + m):
                    row_add(P, M, t, h + 1, -1)
                for t in range(h + 2, h + m):
                    col_add(Q, M, h + 1, t, 1)
                # Row t (t >= h+2) is purely +Delta_i e_t^T; row h has -Delta_i, row h+1 has +Delta_i
                for t in range(h + 2, h + m):
                    row_add(P, M, h, t, 1)
                    row_add(P, M, h + 1, t, -1)
                    decoupled.append((t, delta_i))
        off += m
    return L, P, Q, M, heads, extras, decoupled


def seidel_continuant_delta(ms: list[int]) -> int:
    k = len(ms)
    x = [0] * k
    x[0] = 1
    if k >= 2:
        x[1] = 2 * ms[0] - 1
    for i in range(1, k - 1):
        x[i + 1] = 2 * ms[i] * x[i] + x[i - 1]
    return sum(ms[j] * x[j] for j in range(k - 1)) + (ms[k - 1] - 1) * x[k - 1]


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

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Universal Twin-Module Collapse across A, S, D, L
    #          on arbitrary (non-threshold, non-cograph) modular blowups!
    # =========================================================================
    P4_adj = [[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]]
    C5_adj = [[0, 1, 0, 0, 1], [1, 0, 1, 0, 0], [0, 1, 0, 1, 0], [0, 0, 1, 0, 1], [1, 0, 0, 1, 0]]
    C4_adj = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]
    Dis_adj = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]  # K_2 U K_2

    mod_cases = [
        ("P4[K2,E3,K3,E2]", P4_adj, [2, 3, 3, 2], [1, 0, 1, 0], True),
        ("P4[E3,K2,E4,K3]", P4_adj, [3, 2, 4, 3], [0, 1, 0, 1], True),
        ("C5[E2,K2,E3,K1,K3]", C5_adj, [2, 2, 3, 1, 3], [0, 1, 0, 1, 1], True),
        ("C5[K3,E4,K2,E2,E3]", C5_adj, [3, 4, 2, 2, 3], [1, 0, 1, 0, 0], True),
        ("C4[K3,E3,K2,E4]", C4_adj, [3, 3, 2, 4], [1, 0, 1, 0], True),
        ("K2+K2[K3,E3,E2,K2]", Dis_adj, [3, 3, 2, 2], [1, 0, 0, 1], False),
    ]
    suite1_records = []
    for name, H_adj, sizes, types, is_conn in mod_cases:
        k = len(sizes)
        n = sum(sizes)
        # 1a. Adjacency
        A, PA, QA, MA, heads = explicit_twin_adj_PQ(H_adj, sizes, types)
        head_set = set(heads)
        check(mat_mul(mat_mul(PA, A), QA) == MA, f"PA A QA == MA on {name}", "S1a")
        check(abs(det_bareiss(PA)) == 1 and abs(det_bareiss(QA)) == 1, f"|det PA|=|det QA|=1 on {name}", "S1a")
        # Check exact block decoupling: heads x heads = M_A, non-head true = -1, non-head false = 0, cross = 0
        expected_MA = [
            [(types[i] * (sizes[i] - 1) if i == j else H_adj[i][j] * (1 + types[j] * (sizes[j] - 1))) for j in range(k)]
            for i in range(k)
        ]
        ok_A = True
        off = 0
        nonhead_val = {}
        for i, m in enumerate(sizes):
            for t in range(off + 1, off + m):
                nonhead_val[t] = -1 if types[i] == 1 else 0
            off += m
        for r_i in range(n):
            for c_j in range(n):
                if r_i in head_set and c_j in head_set:
                    if MA[r_i][c_j] != expected_MA[heads.index(r_i)][heads.index(c_j)]:
                        ok_A = False
                elif (r_i not in head_set) and (c_j not in head_set):
                    if MA[r_i][c_j] != (nonhead_val[r_i] if r_i == c_j else 0):
                        ok_A = False
                else:
                    if MA[r_i][c_j] != 0:
                        ok_A = False
        check(ok_A, f"Exact A block collapse on {name}", "S1a")

        # 1b. Seidel
        S, PS, QS, MS, heads = explicit_twin_seidel_PQ(H_adj, sizes, types)
        check(mat_mul(mat_mul(PS, S), QS) == MS, f"PS S QS == MS on {name}", "S1b")
        check(abs(det_bareiss(PS)) == 1 and abs(det_bareiss(QS)) == 1, f"|det PS|=|det QS|=1 on {name}", "S1b")
        S_H = seidel_from_adj(H_adj)
        expected_MS = [
            [((1 - 2 * types[i]) * (sizes[i] - 1) if i == j else S_H[i][j] * sizes[j]) for j in range(k)]
            for i in range(k)
        ]
        ok_S = True
        off = 0
        nonhead_S = {}
        for i, m in enumerate(sizes):
            sig = 1 - 2 * types[i]
            for t in range(off + 1, off + m):
                nonhead_S[t] = -sig
            off += m
        for r_i in range(n):
            for c_j in range(n):
                if r_i in head_set and c_j in head_set:
                    if MS[r_i][c_j] != expected_MS[heads.index(r_i)][heads.index(c_j)]:
                        ok_S = False
                elif (r_i not in head_set) and (c_j not in head_set):
                    if MS[r_i][c_j] != (nonhead_S[r_i] if r_i == c_j else 0):
                        ok_S = False
                else:
                    if MS[r_i][c_j] != 0:
                        ok_S = False
        check(ok_S, f"Exact S block collapse on {name}", "S1b")

        # 1c. Distance (for connected modular blowups)
        if is_conn:
            D, PD, QD, MD, heads, extras, dec1, dec2 = explicit_twin_dist_PQ(H_adj, sizes, types)
            check(mat_mul(mat_mul(PD, D), QD) == MD, f"PD D QD == MD on {name}", "S1c")
            check(abs(det_bareiss(PD)) == 1 and abs(det_bareiss(QD)) == 1, f"|det PD|=|det QD|=1 on {name}", "S1c")
            D_H = dist_from_adj(H_adj)
            core_list = heads + extras
            core_pos = {idx: pos for pos, idx in enumerate(core_list)}
            m_core = len(core_list)
            expected_MD = zeros(m_core, m_core)
            for i in range(k):
                pi = core_pos[heads[i]]
                expected_MD[pi][pi] = types[i] * (sizes[i] - 1)
                for j in range(k):
                    if i != j:
                        pj = core_pos[heads[j]]
                        expected_MD[pi][pj] = D_H[i][j] * (1 + types[j] * (sizes[j] - 1))
                if types[i] == 0 and sizes[i] >= 2:
                    pw = core_pos[heads[i] + 1]
                    expected_MD[pi][pw] = 2 * (sizes[i] - 1)
                    expected_MD[pw][pi] = 2
                    expected_MD[pw][pw] = -2 * sizes[i]
            core_idx = set(core_list)
            ok_D = True
            for r_i in range(n):
                for c_j in range(n):
                    if r_i in core_idx and c_j in core_idx:
                        if MD[r_i][c_j] != expected_MD[core_pos[r_i]][core_pos[c_j]]:
                            ok_D = False
                    elif r_i in dec1 and c_j == r_i:
                        if MD[r_i][c_j] != -1:
                            ok_D = False
                    elif r_i in dec2 and c_j == r_i:
                        if MD[r_i][c_j] != -2:
                            ok_D = False
                    else:
                        if MD[r_i][c_j] != 0:
                            ok_D = False
            check(ok_D, f"Exact D block collapse + core matrix on {name}", "S1c")

        # 1d. Laplacian
        L, PL, QL, ML, heads, extras, decL = explicit_twin_lap_PQ(H_adj, sizes, types)
        check(mat_mul(mat_mul(PL, L), QL) == ML, f"PL L QL == ML on {name}", "S1d")
        check(abs(det_bareiss(PL)) == 1 and abs(det_bareiss(QL)) == 1, f"|det PL|=|det QL|=1 on {name}", "S1d")
        coreL_list = heads + extras
        coreL_pos = {idx: pos for pos, idx in enumerate(coreL_list)}
        mL_core = len(coreL_list)
        expected_ML = zeros(mL_core, mL_core)
        for i in range(k):
            pi = coreL_pos[heads[i]]
            d_ext = sum(sizes[j] for j in range(k) if j != i and H_adj[i][j])
            delta_i = d_ext + types[i] * sizes[i]
            expected_ML[pi][pi] = delta_i - types[i]
            for j in range(k):
                if i != j:
                    pj = coreL_pos[heads[j]]
                    expected_ML[pi][pj] = -H_adj[i][j]
            if sizes[i] >= 2:
                pw = coreL_pos[heads[i] + 1]
                expected_ML[pi][pw] = -(sizes[i] - 1) * delta_i
                expected_ML[pw][pi] = -delta_i
                expected_ML[pw][pw] = sizes[i] * delta_i
        core_L = set(coreL_list)
        dec_map = dict(decL)
        ok_L = True
        for r_i in range(n):
            for c_j in range(n):
                if r_i in core_L and c_j in core_L:
                    if ML[r_i][c_j] != expected_ML[coreL_pos[r_i]][coreL_pos[c_j]]:
                        ok_L = False
                elif r_i in dec_map and c_j == r_i:
                    if ML[r_i][c_j] != dec_map[r_i]:
                        ok_L = False
                else:
                    if ML[r_i][c_j] != 0:
                        ok_L = False
        check(ok_L, f"Exact L block collapse + core matrix on {name}", "S1d")
        suite1_records.append({"name": name, "n": n, "snf_A": snf_diag(A), "snf_S": snf_diag(S)})

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Exact Closed-Form Adjacency SNF of Threshold Graphs
    # =========================================================================
    adj_cases_pos = [
        [(1, 1)], [(2, 1)], [(3, 2)], [(4, 3)],
        [(1, 1), (1, 1)], [(2, 2), (2, 1)], [(3, 2), (2, 3)], [(4, 6), (2, 4)],
        [(2, 1), (3, 2), (2, 2)], [(1, 2), (2, 1), (1, 3)], [(4, 1), (3, 1), (2, 1)],
        [(2, 3), (4, 2), (3, 2)], [(1, 1), (1, 1), (1, 1), (1, 1)],
        [(2, 2), (1, 2), (2, 1), (1, 3)], [(1, 3), (3, 4), (2, 2), (4, 3)],
        [(2, 3), (1, 5), (3, 6)],
    ]
    for runs in adj_cases_pos:
        for trailing in (0, 2):
            A = threshold_from_runs(runs, trailing_iso=trailing)
            sn = snf_diag(A)
            r = len(runs)
            sum_a = sum(a for a, b in runs)
            sum_b = sum(b for a, b in runs)
            bs = [b for a, b in runs]
            diag_b = zeros(r, r)
            for idx, val in enumerate(bs):
                diag_b[idx][idx] = val
            exp = [1] * sum_b + snf_diag(diag_b) + [0] * (sum_a - r + trailing)
            check(sn == exp, f"Thm 3.1(i) A(T({runs}) + E_{trailing}): {sn} vs {exp}", "S2a")

    adj_cases_zero = [
        [(0, 2)], [(0, 3)], [(0, 5)],
        [(0, 2), (1, 2)], [(0, 3), (2, 2)], [(0, 4), (3, 6)],
        [(0, 3), (2, 4), (1, 6)], [(0, 5), (2, 2), (3, 4)],
    ]
    for runs in adj_cases_zero:
        A = threshold_from_runs(runs)
        sn = snf_diag(A)
        r = len(runs)
        sum_a = sum(a for a, b in runs)
        sum_b = sum(b for a, b in runs)
        bs = [runs[0][1] - 1] + [b for a, b in runs[1:]]
        diag_b = zeros(r, r)
        for idx, val in enumerate(bs):
            diag_b[idx][idx] = val
        exp = [1] * (sum_b - 1) + snf_diag(diag_b) + [0] * (sum_a - (r - 1))
        check(sn == exp, f"Thm 3.1(ii) A(T({runs})): {sn} vs {exp}", "S2b")

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Universal Seidel Cyclicity, Continuant, Pell & Fibonacci
    # =========================================================================
    # 3a. Exhaustive check across ALL 64 threshold creation sequences of order 7
    for mask in range(1 << 6):
        A = [[0]]
        for step in range(6):
            bit = (mask >> step) & 1
            sz = len(A)
            for row in A:
                row.append(bit)
            A.append([bit] * sz + [0])
        S = seidel_from_adj(A)
        sn = snf_diag(S)
        check(sn[:-1] == [1] * 6 and sn[-1] > 0, f"Exhaustive n=7 Seidel cyclic & nonsingular mask={mask}", "S3a")

    # 3b. Arbitrary alternating block sequences (both start_clique=False and True, connected & disconnected)
    seidel_block_cases = [
        [1], [2], [1, 1], [2, 1], [3, 2], [2, 3, 4], [2, 2, 2, 1], [3, 2, 2, 3],
        [2, 1, 3, 2, 2, 2], [3, 2, 5, 1, 4], [1, 3, 3, 4, 2, 2, 4, 3],
    ]
    for ms in seidel_block_cases:
        n = sum(ms)
        delta = seidel_continuant_delta(ms)
        for sc in (False, True):
            A = threshold_from_blocks(ms, start_clique=sc)
            S = seidel_from_adj(A)
            sn = snf_diag(S)
            exp = [1] * (n - 1) + [delta]
            check(sn == exp, f"Thm 4.1(i) Seidel continuant ms={ms} sc={sc}: {sn} vs {exp}", "S3b")

    # 3c. Pell specialization (m_j = 1, k = 1..10) and Fibonacci specialization (m_j = 2, k = 1..7)
    pell = [0, 1]
    for _ in range(12):
        pell.append(2 * pell[-1] + pell[-2])
    for k in range(1, 11):
        ms = [1] * k
        S = seidel_from_adj(threshold_from_blocks(ms))
        sn = snf_diag(S)
        check(sn == [1] * (k - 1) + [pell[k - 1]], f"Thm 4.1(ii) Pell k={k}: {sn[-1]} vs P_{k-1}={pell[k-1]}", "S3c")

    fib = [0, 1]
    for _ in range(25):
        fib.append(fib[-1] + fib[-2])
    for k in range(1, 8):
        ms = [2] * k
        S = seidel_from_adj(threshold_from_blocks(ms))
        sn = snf_diag(S)
        check(sn == [1] * (2 * k - 1) + [fib[3 * k - 1]], f"Thm 4.1(ii) Fib k={k}: {sn[-1]} vs F_{3*k-1}={fib[3*k-1]}", "S3c")

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Mod-2 Distance-Adjacency Law & Complete Split Distance SNF
    # =========================================================================
    # 4a. Mod-2 Distance-Adjacency law on connected threshold graphs (20 multi-stage cases)
    mod2_runs = [
        [(1, 1)], [(2, 1)], [(3, 2)], [(4, 3)],
        [(1, 1), (1, 1)], [(1, 2), (1, 3)], [(2, 1), (2, 1)], [(2, 2), (3, 2)],
        [(3, 2), (4, 2)], [(2, 3), (2, 3)], [(2, 1), (3, 2), (2, 2)], [(1, 2), (2, 1), (1, 3)],
        [(2, 2), (1, 2), (2, 1), (1, 3)], [(1, 3), (3, 4), (2, 2), (4, 3)],
        [(0, 3)], [(0, 4)], [(0, 3), (2, 2)], [(0, 4), (2, 3)], [(0, 3), (1, 2), (2, 3)], [(0, 2), (3, 1), (2, 2)],
    ]
    for runs in mod2_runs:
        A = threshold_from_runs(runs)
        D = dist_from_adj(A)
        snD = snf_diag(D)
        snA = snf_diag(A)
        odd_D = sum(1 for x in snD if x % 2 == 1)
        odd_A = sum(1 for x in snA if x % 2 == 1)
        sum_b = sum(b for a, b in runs)
        if runs[0][0] >= 1:
            exp_odd = sum_b + sum(1 for a, b in runs if b % 2 == 1)
        else:
            exp_odd = (sum_b - 1) + (1 if (runs[0][1] - 1) % 2 == 1 else 0) + sum(1 for a, b in runs[1:] if b % 2 == 1)
        check(odd_D == odd_A == exp_odd, f"Thm 5.1(i) mod-2 odd-factor count on {runs}: {odd_D} vs {exp_odd}", "S4a")

    # 4b. Complete split graphs K_b v E_a for ALL 1 <= a <= 6, 1 <= b <= 6 (36 pairs)
    singular_pairs = []
    for a in range(1, 7):
        for b in range(1, 7):
            A = threshold_from_runs([(a, b)])
            D = dist_from_adj(A)
            snD = snf_diag(D)
            delta = abs((a - 2) * (b - 2) - 2)
            if a == 1:
                exp = [1] * b + [b]
            elif b % 2 == 1:
                exp = [1] * (b + 1) + [2] * (a - 2) + [2 * delta]
            else:
                exp = [1] * b + [2] * (a - 1) + [delta]
            check(snD == exp, f"Thm 5.1(ii) D(K_{b} v E_{a}): {snD} vs {exp}", "S4b")
            if snD[-1] == 0:
                singular_pairs.append((a, b))
    check(singular_pairs == [(3, 4), (4, 3)], f"Thm 5.1(ii) unique singularity locus: {singular_pairs}", "S4b")

    # =========================================================================
    # SUITE 5: Showcase Table (10 exact verified instances)
    # =========================================================================
    showcase_specs = [
        ("A(T((3,2),(2,3)))", "Thm. 3.1", lambda: threshold_from_runs([(3, 2), (2, 3)]), [1] * 6 + [6, 0, 0, 0]),
        ("A(T((1,3),(3,4),(2,2),(4,3)))", "Thm. 3.1", lambda: threshold_from_runs([(1, 3), (3, 4), (2, 2), (4, 3)]), [1] * 14 + [6, 12] + [0] * 6),
        ("A(T((0,3),(2,2))) [a1=0]", "Thm. 3.1", lambda: threshold_from_runs([(0, 3), (2, 2)]), [1] * 4 + [2, 2, 0]),
        ("S(B(1^8)) [Pell P_7]", "Thm. 4.1", lambda: seidel_from_adj(threshold_from_blocks([1] * 8)), [1] * 7 + [169]),
        ("S(B(2^5)) [Fib F_14]", "Thm. 4.1", lambda: seidel_from_adj(threshold_from_blocks([2] * 5)), [1] * 9 + [377]),
        ("S(B(1,3,3,4,2,2,4,3))", "Thm. 4.1", lambda: seidel_from_adj(threshold_from_blocks([1, 3, 3, 4, 2, 2, 4, 3])), [1] * 21 + [129467]),
        ("D(K_3 v E_4) [singular]", "Thm. 5.1", lambda: dist_from_adj(threshold_from_runs([(4, 3)])), [1, 1, 1, 1, 2, 2, 0]),
        ("D(K_4 v E_3) [singular]", "Thm. 5.1", lambda: dist_from_adj(threshold_from_runs([(3, 4)])), [1, 1, 1, 1, 2, 2, 0]),
        ("D(K_5 v E_5) [odd b]", "Thm. 5.1", lambda: dist_from_adj(threshold_from_runs([(5, 5)])), [1] * 6 + [2, 2, 2, 14]),
        ("D(K_4 v E_5) [even b]", "Thm. 5.1", lambda: dist_from_adj(threshold_from_runs([(5, 4)])), [1] * 4 + [2, 2, 2, 2, 4]),
    ]
    showcase = []
    for label, thm, fn, exp_snf in showcase_specs:
        M = fn()
        d = snf_diag(M)
        check(d == exp_snf, f"Showcase {label}: {d} vs {exp_snf}", "S5")
        showcase.append({"label": label, "theorem": thm, "order": len(M), "snf": d})

    out_dir = self_path.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir.joinpath("f125_exact_verification.json")
    payload = {
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "passed": passed,
        "total": total,
        "suite_counts": suite_counts,
        "suite1_modular_blowups": suite1_records,
        "suite5_showcase": showcase,
    }
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"F125_VERIFY_OK: passed={passed}/{total}, suite_counts={suite_counts}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    for row in showcase:
        print(f"  {row['label']:32s} | N={row['order']:2d} | SNF={row['snf']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
