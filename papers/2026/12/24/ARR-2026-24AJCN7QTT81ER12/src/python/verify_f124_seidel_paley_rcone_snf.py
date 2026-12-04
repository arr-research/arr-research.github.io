#!/usr/bin/env python3
"""
verify_f124_seidel_paley_rcone_snf.py — Exact zero-float, zero-division integer
verification for Frontier F124:
  - Theorem 2.1: Universal Seidel Switching Integral Congruence S(G^{(U)}) = D_U S(G) D_U
    and 2-adic parity laws (even n -> all invariant factors odd & nonsingular;
    odd n -> s_1..s_{n-1} odd, s_n even or 0; S(G) + I_n -> s_1 = 1 and 2 | s_2).
  - Theorem 3.1: Exact integral SNF of prime Paley graphs SNF(S(P_q)) = (1^{(q+1)/2}, q^{(q-3)/2}, 0)
    and symmetric conference matrices SNF(C_{q+1}) = SNF(S(P_q U K_1)) = SNF(S(P_q v K_1)) =
    (1^{(q+1)/2}, q^{(q+1)/2}) for prime q = 1 (mod 4).
  - Theorem 4.1: Complete multipartite Seidel a x a core collapse
    P S(K_{m_1,...,m_a}) Q ~_perm (-I_{n-a}) (+) M_core(m) (|det P| = |det Q| = 1)
    and closed-form balanced Turan Seidel law
    SNF(S(K_a[E_m])) = (1^{am-a+1}, (2m-1)^{a-2}, (2m-1)((a-2)m+1)).
  - Theorem 5.1: Universal r-cone L(G v K_r) and r-suspension L(G v E_r)
    explicit unimodular reductions (|det P| = |det Q| = 1), exact spanning-tree
    laws, and closed-form complete split-graph SNF verification.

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


def mat_add(A: list[list[int]], B: list[list[int]], sign: int = 1) -> list[list[int]]:
    return [[A[i][j] + sign * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_scale(A: list[list[int]], s: int) -> list[list[int]]:
    return [[s * x for x in row] for row in A]


def ones_mat(r: int, c: int) -> list[list[int]]:
    return [[1] * c for _ in range(r)]


def block_diag(blocks: list[list[list[int]]]) -> list[list[int]]:
    tot_r = sum(len(B) for B in blocks)
    tot_c = sum(len(B[0]) if B else 0 for B in blocks)
    M = zeros(tot_r, tot_c)
    r0 = 0
    c0 = 0
    for B in blocks:
        rb = len(B)
        cb = len(B[0]) if B else 0
        for i in range(rb):
            for j in range(cb):
                M[r0 + i][c0 + j] = B[i][j]
        r0 += rb
        c0 += cb
    return M


def block_2x2(A: list[list[int]], B: list[list[int]], C: list[list[int]], D: list[list[int]]) -> list[list[int]]:
    r1, r2 = len(A), len(C)
    c1, c2 = len(A[0]), len(B[0])
    M = zeros(r1 + r2, c1 + c2)
    for i in range(r1):
        for j in range(c1):
            M[i][j] = A[i][j]
        for j in range(c2):
            M[i][c1 + j] = B[i][j]
    for i in range(r2):
        for j in range(c1):
            M[r1 + i][j] = C[i][j]
        for j in range(c2):
            M[r1 + i][c1 + j] = D[i][j]
    return M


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


# --- Graph constructors ---
def path_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, i + 1) for i in range(n - 1)]


def cycle_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, (i + 1) % n) for i in range(n)]


def complete_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, j) for i in range(n) for j in range(i + 1, n)]


def complete_bipartite(p: int, q: int) -> tuple[int, list[tuple[int, int]]]:
    return p + q, [(i, p + j) for i in range(p) for j in range(q)]


def complete_multipartite(parts: list[int]) -> tuple[int, list[tuple[int, int]]]:
    n = sum(parts)
    pid: list[int] = []
    for idx, sz in enumerate(parts):
        pid.extend([idx] * sz)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if pid[i] != pid[j]]
    return n, edges


def house_graph() -> tuple[int, list[tuple[int, int]]]:
    return 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]


def paw_graph() -> tuple[int, list[tuple[int, int]]]:
    return 4, [(0, 1), (0, 2), (1, 2), (0, 3)]


def disconnected_k2_k3() -> tuple[int, list[tuple[int, int]]]:
    return 5, [(0, 1), (2, 3), (3, 4), (2, 4)]


def paley_graph(q: int) -> tuple[int, list[tuple[int, int]]]:
    qr = set((x * x) % q for x in range(1, q))
    edges = [(i, j) for i in range(q) for j in range(i + 1, q) if ((j - i) % q) in qr]
    return q, edges


def adj_mat(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    A = zeros(n, n)
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    return A


def seidel_mat(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    A = adj_mat(n, edges)
    return [[0 if i == j else (1 - 2 * A[i][j]) for j in range(n)] for i in range(n)]


def seidel_switch(n: int, edges: list[tuple[int, int]], subset: set[int]) -> tuple[int, list[tuple[int, int]]]:
    edge_set = {(min(u, v), max(u, v)) for u, v in edges}
    new_edges = []
    for i in range(n):
        for j in range(i + 1, n):
            cross = (i in subset) != (j in subset)
            has = (i, j) in edge_set
            if has != cross:
                new_edges.append((i, j))
    return n, new_edges


def graph_laplacian(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    L = zeros(n, n)
    for u, v in edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
    return L


def join_lap(n1: int, e1: list[tuple[int, int]], n2: int, e2: list[tuple[int, int]]) -> list[list[int]]:
    edges = list(e1) + [(n1 + u, n1 + v) for u, v in e2] + [(i, n1 + j) for i in range(n1) for j in range(n2)]
    return graph_laplacian(n1 + n2, edges)


def explicit_r_join_PQ(n: int, r: int, is_clique: bool) -> tuple[list[list[int]], list[list[int]]]:
    """Explicit unimodular P, Q in GL_{n+r}(Z) reducing L(G v H_r) (r >= 2):
      - for K_r:  (L(G) + r I_n + J_n) (+) (-1) (+) 0_1 (+) (n + r) I_{r - 2}
      - for E_r:  [[L(G) + r I_n, -1_n], [-1_n^T, 0]] (+) 0_1 (+) n I_{r - 2}"""
    N = n + r
    P = eye(N)
    Q = eye(N)

    def r_add(dst: int, src: int, k: int) -> None:
        for j in range(N):
            P[dst][j] += k * P[src][j]

    def c_add(dst: int, src: int, k: int) -> None:
        for i in range(N):
            Q[i][dst] += k * Q[i][src]

    for t in range(1, r):
        r_add(n + t, n, -1)
        c_add(n + t, n, -1)
    for t in range(2, r):
        r_add(n + t, n + 1, -1)
    for t in range(2, r):
        c_add(n + 1, n + t, 1)
    for t in range(2, r):
        r_add(n, n + t, 1)
        r_add(n + 1, n + t, -1)
    for i in range(n):
        c_add(n + 1, i, 1)
    c_add(n + 1, n, r)
    r_add(n, n + 1, 1)
    r_add(n + 1, n, -r)
    for i in range(n):
        r_add(n + 1, i, -1)
    if is_clique:
        # Pivot on (n, n) = -1 to decouple (-1) and turn top-left into L(G) + r I_n + J_n!
        for i in range(n):
            r_add(i, n, -1)
            c_add(i, n, -1)
    return P, Q


def explicit_multipartite_seidel_PQ(parts: list[int]) -> tuple[list[list[int]], list[list[int]]]:
    """Explicit unimodular P, Q reducing S(K_{m_1,...,m_a}) to diag(M_core, -I_{n-a}) (permuted)."""
    n = sum(parts)
    P = eye(n)
    Q = eye(n)

    def r_add(dst: int, src: int, k: int) -> None:
        for j in range(n):
            P[dst][j] += k * P[src][j]

    def c_add(dst: int, src: int, k: int) -> None:
        for i in range(n):
            Q[i][dst] += k * Q[i][src]

    heads = []
    off = 0
    for sz in parts:
        heads.append(off)
        for t in range(1, sz):
            r_add(off + t, off, -1)
        for t in range(1, sz):
            c_add(off, off + t, 1)
        off += sz
    # Now non-head rows (off+t, t>=1) are pure -e_{off+t}^T!
    # Clear non-head columns in every head row!
    off = 0
    for idx, sz in enumerate(parts):
        for t in range(1, sz):
            # In head row of same block, entry at off+t is +1 -> add row (off+t) to head row!
            r_add(heads[idx], off + t, 1)
            # In head row of any other block j != idx, entry at off+t is -1 -> subtract row (off+t)!
            for jdx, h2 in enumerate(heads):
                if jdx != idx:
                    r_add(h2, off + t, -1)
        off += sz
    return P, Q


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
    # SUITE 1: Theorem 2.1 (Seidel Switching Congruence & 2-Adic Parity Laws)
    # =========================================================================
    suite1_records = []
    test_graphs = [
        ("P4", path_graph(4)),
        ("P5", path_graph(5)),
        ("C4", cycle_graph(4)),
        ("C5", cycle_graph(5)),
        ("C6", cycle_graph(6)),
        ("K4", complete_graph(4)),
        ("K5", complete_graph(5)),
        ("Paw", paw_graph()),
        ("House", house_graph()),
        ("K23", complete_bipartite(2, 3)),
        ("K33", complete_bipartite(3, 3)),
        ("K2+K3", disconnected_k2_k3()),
    ]
    for name, (n, edges) in test_graphs:
        S = seidel_mat(n, edges)
        snf_S = snf_diag(S)
        # 2-adic parity laws:
        if n % 2 == 0:
            check(all(x > 0 and x % 2 == 1 for x in snf_S), f"S1 even-n all odd & nonsingular on {name}: {snf_S}")
        else:
            check(
                all(x > 0 and x % 2 == 1 for x in snf_S[:-1]) and (snf_S[-1] % 2 == 0),
                f"S1 odd-n s_1..s_{{n-1}} odd & s_n even on {name}: {snf_S}",
            )
        # S(G) + I_n law: s_1 == 1 and s_2 even
        SpI = mat_add(S, eye(n))
        snf_SpI = snf_diag(SpI)
        check(snf_SpI[0] == 1 and snf_SpI[1] % 2 == 0, f"S1 S+I parity law on {name}: {snf_SpI}")
        # Explicit Seidel switching congruence D_U S(G) D_U == S(G^{(U)})
        U_sub = {i for i in range(n) if i % 2 == 0}
        _, sw_edges = seidel_switch(n, edges, U_sub)
        S_sw = seidel_mat(n, sw_edges)
        D_U = eye(n)
        for u in U_sub:
            D_U[u][u] = -1
        check(mat_mul(mat_mul(D_U, S), D_U) == S_sw, f"S1 explicit switching congruence on {name}")
        suite1_records.append({"graph": name, "n": n, "snf_S": snf_S, "snf_SpI": snf_SpI})

    # =========================================================================
    # SUITE 2: Theorem 3.1 (Prime Paley Graphs P_q and Conference Matrices C_{q+1})
    # =========================================================================
    suite2_records = []
    for q in (5, 13, 17, 29):
        n, edges = paley_graph(q)
        S = seidel_mat(n, edges)
        # Check S^2 == q I_q - J_q and S * 1 == 0
        S2 = mat_mul(S, S)
        target_S2 = mat_add(mat_scale(eye(q), q), ones_mat(q, q), sign=-1)
        check(S2 == target_S2, f"S2 Paley S(P_{q})^2 == {q}I - J")
        snf_P = snf_diag(S)
        exp_P = [1] * ((q + 1) // 2) + [q] * ((q - 3) // 2) + [0]
        check(snf_P == exp_P, f"S2 Paley SNF(S(P_{q})): {snf_P} vs {exp_P}")
        # Conference matrix C_{q+1} = S(P_q U K_1) and S(P_q v K_1)
        S_iso = seidel_mat(q + 1, edges)
        S_cone = seidel_mat(q + 1, edges + [(i, q) for i in range(q)])
        exp_C = [1] * ((q + 1) // 2) + [q] * ((q + 1) // 2)
        check(snf_diag(S_iso) == exp_C, f"S2 Conference C_{q+1} = S(P_{q} U K_1)")
        check(snf_diag(S_cone) == exp_C, f"S2 Conference S(P_{q} v K_1)")
        suite2_records.append({"q": q, "snf_Pq": snf_P, "snf_Cq1": exp_C})

    # =========================================================================
    # SUITE 3: Theorem 4.1 (Complete Multipartite Seidel Core & Balanced Turan Seidel Law)
    # =========================================================================
    suite3_records = []
    multi_cases = [
        [2, 2], [2, 3], [3, 3], [2, 2, 2], [2, 3, 4], [1, 3, 5],
        [3, 3, 3], [2, 2, 2, 2], [2, 4, 5], [3, 4, 6], [2, 2, 3, 3],
    ]
    for parts in multi_cases:
        n, edges = complete_multipartite(parts)
        S = seidel_mat(n, edges)
        P, Q = explicit_multipartite_seidel_PQ(parts)
        R = mat_mul(mat_mul(P, S), Q)
        a = len(parts)
        heads = []
        off = 0
        for sz in parts:
            heads.append(off)
            off += sz
        head_set = set(heads)
        M_core = [[(2 * parts[i] - 1 if i == j else 0) - parts[j] for j in range(a)] for i in range(a)]
        # Verify R is exact block-diagonal: M_core on heads x heads, -I_{n-a} on non-heads x non-heads, 0 elsewhere!
        ok_block = True
        for r_i in range(n):
            for c_j in range(n):
                if r_i in head_set and c_j in head_set:
                    if R[r_i][c_j] != M_core[heads.index(r_i)][heads.index(c_j)]:
                        ok_block = False
                elif (r_i not in head_set) and (c_j not in head_set):
                    if R[r_i][c_j] != (-1 if r_i == c_j else 0):
                        ok_block = False
                else:
                    if R[r_i][c_j] != 0:
                        ok_block = False
        check(ok_block, f"S3a explicit P S Q == M_core (+) -I_{{n-a}} on K_{parts}")
        check(abs(det_bareiss(P)) == 1 and abs(det_bareiss(Q)) == 1, f"S3a |det P|=|det Q|=1 on K_{parts}")
        suite3_records.append({"parts": parts, "snf_S": snf_diag(S)})

    # 3b. Closed-form balanced Turan Seidel SNF: K_a[E_m] for a in 2..5, m in 1..4
    for a in (2, 3, 4, 5):
        for m in (1, 2, 3, 4):
            if a * m > 16:
                continue
            n, edges = complete_multipartite([m] * a)
            snf_S = snf_diag(seidel_mat(n, edges))
            exp = [1] * (a * m - a + 1) + [2 * m - 1] * (a - 2) + [(2 * m - 1) * ((a - 2) * m + 1)]
            check(snf_S == exp, f"S3b balanced Turan Seidel K_{a}[E_{m}]: {snf_S} vs {exp}")

    # =========================================================================
    # SUITE 4: Theorem 5.1 (Universal r-Cone L(G v K_r) & r-Suspension L(G v E_r) Collapse)
    # =========================================================================
    suite4_records = []
    cone_graphs = [
        ("P4", path_graph(4)),
        ("C5", cycle_graph(5)),
        ("Paw", paw_graph()),
        ("House", house_graph()),
        ("K23", complete_bipartite(2, 3)),
        ("K2+K3", disconnected_k2_k3()),
    ]
    for name, (n, edges) in cone_graphs:
        LG = graph_laplacian(n, edges)
        ones = ones_mat(n, 1)
        # r = 1: exact congruence P1 L(G v K_1) P1^T == (L(G) + I_n) (+) 0_1
        L1 = join_lap(n, edges, 1, [])
        P1 = eye(n + 1)
        for i in range(n):
            P1[n][i] = 1
        check(
            mat_mul(mat_mul(P1, L1), mat_transpose(P1)) == block_diag([mat_add(LG, eye(n)), [[0]]]),
            f"S4a exact r=1 congruence on {name}",
        )
        # r in {2, 3, 4}: explicit P, Q and exact spanning-tree law
        for r in (2, 3, 4):
            M_shift = mat_add(LG, mat_scale(eye(n), r))
            det_shift = det_bareiss(M_shift)
            for is_clq in (True, False):
                _, eH = complete_graph(r) if is_clq else (r, [])
                L_join = join_lap(n, edges, r, eH)
                P, Q = explicit_r_join_PQ(n, r, is_clq)
                R = mat_mul(mat_mul(P, L_join), Q)
                c = (n + r) if is_clq else n
                if is_clq:
                    top = block_diag([mat_add(M_shift, ones_mat(n, n)), [[-1]]])
                else:
                    top = block_2x2(M_shift, mat_scale(ones, -1), mat_scale(mat_transpose(ones), -1), [[0]])
                blocks = [top, [[0]]] + ([mat_scale(eye(r - 2), c)] if r > 2 else [])
                target = block_diag(blocks)
                check(R == target, f"S4b explicit P L Q == target on {name} r={r} clq={is_clq}")
                check(abs(det_bareiss(P)) == 1 and abs(det_bareiss(Q)) == 1, f"S4b |det P|=|det Q|=1 on {name} r={r} clq={is_clq}")
                snf_L = snf_diag(L_join)
                tau_obs = prod_int(snf_L[:-1])
                check(r * tau_obs == (c ** (r - 1)) * det_shift, f"S4b spanning tree law on {name} r={r} clq={is_clq}")
        suite4_records.append({"graph": name, "n": n, "snf_cone_r3": snf_diag(join_lap(n, edges, 3, complete_graph(3)[1]))})

    # 4c. Complete split graphs K_r v E_n (n >= 2, r >= 2) — exact closed-form SNF (8)
    for r in (2, 3, 4):
        for n in (2, 3, 4, 5):
            _, eKr = complete_graph(r)
            L_sp = join_lap(n, [], r, eKr)
            g = math.gcd(n, r)
            ell = (r * (n + r)) // g
            if n >= r:
                exp_snf = [1, 1] + [g] * (r - 2) + [r] * (n - r) + [ell] * (r - 2) + [r * (n + r), 0]
            else:
                exp_snf = [1, 1] + [g] * (n - 2) + [n + r] * (r - n) + [ell] * (n - 2) + [r * (n + r), 0]
            check(snf_diag(L_sp) == exp_snf, f"S4c exact closed-form SNF of K_{r} v E_{n}: {snf_diag(L_sp)} vs {exp_snf}")

    # =========================================================================
    # SUITE 5: Showcase Table (10 exact verified instances)
    # =========================================================================
    showcase_specs = [
        ("S(House) [odd n=5]", "Thm. 2.1", lambda: seidel_mat(*house_graph()), [1, 1, 1, 1, 12]),
        ("S(P_4) [even n=4]", "Thm. 2.1", lambda: seidel_mat(*path_graph(4)), [1, 1, 1, 5]),
        ("S(Paley P_13)", "Thm. 3.1", lambda: seidel_mat(*paley_graph(13)), [1] * 7 + [13] * 5 + [0]),
        ("S(Paley P_17)", "Thm. 3.1", lambda: seidel_mat(*paley_graph(17)), [1] * 9 + [17] * 7 + [0]),
        ("C_14 = S(P_13 U K_1)", "Thm. 3.1", lambda: seidel_mat(14, paley_graph(13)[1]), [1] * 7 + [13] * 7),
        ("S(K_{2,3,4}) [multipartite]", "Thm. 4.1", lambda: seidel_mat(*complete_multipartite([2, 3, 4])), [1] * 8 + [88]),
        ("S(K_4[E_2]) [Turan Seidel]", "Thm. 4.1", lambda: seidel_mat(*complete_multipartite([2, 2, 2, 2])), [1] * 5 + [3, 3, 15]),
        ("S(K_3[E_3]) [Turan Seidel]", "Thm. 4.1", lambda: seidel_mat(*complete_multipartite([3, 3, 3])), [1] * 7 + [5, 20]),
        ("L(House v K_3) [3-cone]", "Thm. 5.1", lambda: join_lap(*house_graph(), *complete_graph(3)), [1] * 5 + [8, 9512, 0]),
        ("L(House v E_3) [3-susp]", "Thm. 5.1", lambda: join_lap(*house_graph(), 3, []), [1] * 5 + [5, 5945, 0]),
    ]
    showcase = []
    for label, thm, fn, exp_snf in showcase_specs:
        M = fn()
        d = snf_diag(M)
        check(d == exp_snf, f"S5 showcase {label}: {d} vs {exp_snf}")
        showcase.append({"label": label, "theorem": thm, "order": len(M), "snf": d})

    out_dir = self_path.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir.joinpath("f124_exact_verification.json")
    payload = {
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "passed": passed,
        "total": total,
        "suite_counts": suite_counts,
        "suite1_seidel_parity": suite1_records,
        "suite2_paley_conference": suite2_records,
        "suite3_multipartite_seidel": suite3_records,
        "suite4_rcone_rsusp": suite4_records,
        "suite5_showcase": showcase,
    }
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"F124_VERIFY_OK: passed={passed}/{total}, suite_counts={suite_counts}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    for row in showcase:
        print(f"  {row['label']:30s} | N={row['order']:2d} | SNF={row['snf']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
