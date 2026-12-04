#!/usr/bin/env python3
"""
verify_f126_signless_incidence_snf.py — Exact zero-float, zero-true-division
integer verification for Frontier F126:
  - Theorem 2.1: Exact SNF of unoriented incidence matrix B(G) across bipartite,
    non-bipartite, disconnected, and edge-deficient graphs, plus Q(G) = B(G) B(G)^T
    bipartite congruence to L(G) and non-bipartite 4^{c_o} divisibility.
  - Theorem 3.1: Complete gcd-free closed-form Signless Laplacian SNF of balanced
    complete multipartite (Turan) graphs Q(K_a[E_m]) across all (a, m) in
    (a >= 2, m >= 1).
  - Theorem 4.1: Exact Pendant-Vertex Signless Laplacian Integral Congruence
    P Q(G + uv) P^T == Q(G) (+) I_1 (|det P| = 1) with arbitrary attached trees,
    plus complete unicyclic dichotomy (odd cycle -> (1^{n-1}, 4)).
  - Theorem 5.1: Explicit unimodular collapse of odd-cycle flower / wedge
    Q(W(C_{l_1},...,C_{l_b})) to I_{n-b-1} (+) arrow(0; 2_b, -diag(l)), exact
    closed-form uniform flower SNF (1^{n-b+1}, l^{b-2}, 4*b*l), coprime flower
    cyclicity, and bicyclic odd-odd bridge law (1^{n-1}, 4(a + b + 4d)).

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


def block_diag(blocks: list[list[list[int]]]) -> list[list[int]]:
    tot = sum(len(b) for b in blocks)
    M = zeros(tot, tot)
    off = 0
    for b in blocks:
        sz = len(b)
        for i in range(sz):
            for j in range(sz):
                M[off + i][off + j] = b[i][j]
        off += sz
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


# --- Matrix builders ---
def incidence_B(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    m = len(edges)
    B = zeros(n, m)
    for idx, (u, v) in enumerate(edges):
        B[u][idx] = 1
        B[v][idx] = 1
    return B


def signless_Q(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    Q = zeros(n, n)
    for u, v in edges:
        Q[u][u] += 1
        Q[v][v] += 1
        Q[u][v] += 1
        Q[v][u] += 1
    return Q


def laplacian_L(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    L = zeros(n, n)
    for u, v in edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
    return L


def turan_graph(a: int, m: int) -> tuple[int, list[tuple[int, int]]]:
    n = a * m
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if (i // m) != (j // m)]
    return n, edges


def cycle_edges(verts: list[int]) -> list[tuple[int, int]]:
    L = len(verts)
    return [(verts[i], verts[(i + 1) % L]) for i in range(L)]


def odd_flower_graph(ls: list[int]) -> tuple[int, list[tuple[int, int]], list[list[int]]]:
    """Return (n, edges, cycles_nonhub) for wedge of cycles C_{l_1},...,C_{l_b} sharing vertex 0."""
    edges: list[tuple[int, int]] = []
    cycles: list[list[int]] = []
    nxt = 1
    for L in ls:
        cyc: list[int] = []
        prev = 0
        for _ in range(L - 1):
            edges.append((prev, nxt))
            cyc.append(nxt)
            prev = nxt
            nxt += 1
        edges.append((prev, 0))
        cycles.append(cyc)
    return nxt, edges, cycles


def explicit_flower_collapse_PQ(
    n: int,
    cycles: list[list[int]],
    edges: list[tuple[int, int]],
    pendant_steps: list[tuple[int, int]] | None = None,
):
    """Explicit U, V in GL_n(Z) giving literal equality U Q(W*F) V == diag(I_{n-b-1}, M_arrow)."""
    Q0 = signless_Q(n, edges)
    P, Q = eye(n), eye(n)
    M = mat_copy(Q0)

    def r_add(dst: int, src: int, k: int) -> None:
        if k == 0:
            return
        for j in range(n):
            P[dst][j] += k * P[src][j]
            M[dst][j] += k * M[src][j]

    def col_add(dst: int, src: int, k: int) -> None:
        if k == 0:
            return
        for i in range(n):
            Q[i][dst] += k * Q[i][src]
            M[i][dst] += k * M[i][src]

    piv_rows: list[int] = []
    piv_cols: list[int] = []
    for u_parent, v_leaf in (pendant_steps or []):
        r_add(u_parent, v_leaf, -1)
        col_add(u_parent, v_leaf, -1)
        piv_rows.append(v_leaf)
        piv_cols.append(v_leaf)

    last_rows: list[int] = []
    first_cols: list[int] = []
    for cyc in cycles:
        m = len(cyc)
        for i in range(m - 1):
            r = cyc[i]
            piv_c = cyc[i + 1]
            # Clear row r in col 0 and col cyc[0] (all cyc[1..i] already vanish in interleaved pass)
            if M[r][0] != 0:
                col_add(0, piv_c, -M[r][0])
            if M[r][cyc[0]] != 0:
                col_add(cyc[0], piv_c, -M[r][cyc[0]])
            # Immediately clear piv_c below/above row r from hub 0 and remaining petal vertices
            for dst_r in ([0] + cyc[i + 1:]):
                if M[dst_r][piv_c] != 0:
                    r_add(dst_r, r, -M[dst_r][piv_c])
            piv_rows.append(r)
            piv_cols.append(piv_c)
        first_cols.append(cyc[0])
        last_rows.append(cyc[m - 1])
    for lr in last_rows:
        r_add(0, lr, -1)
    for fc in first_cols:
        col_add(0, fc, -1)
    # Permute rows to [piv_rows, 0] + last_rows and cols to [piv_cols, 0] + first_cols
    r_order = piv_rows + [0] + last_rows
    c_order = piv_cols + [0] + first_cols
    U = [P[r][:] for r in r_order]
    V = [[Q[i][c] for c in c_order] for i in range(n)]
    M_lit = [[M[r][c] for c in c_order] for r in r_order]
    return Q0, U, V, M_lit


def odd_bridge_graph(a: int, b: int, d: int, tree_extra: int = 0) -> tuple[int, list[tuple[int, int]]]:
    edges = [(i, (i + 1) % a) for i in range(a)]
    if d == 0:
        n = a + b - 1
        cyc2 = [0] + list(range(a, a + b - 1))
        for idx in range(b):
            edges.append((cyc2[idx], cyc2[(idx + 1) % b]))
    else:
        n = a + b + (d - 1)
        prev = 0
        for step in range(d - 1):
            nxt = a + step
            edges.append((prev, nxt))
            prev = nxt
        c2 = a + d - 1
        edges.append((prev, c2))
        for idx in range(b):
            edges.append((c2 + idx, c2 + ((idx + 1) % b)))
    for t in range(tree_extra):
        edges.append((1 if t % 2 == 0 else n - 1, n + t))
    return n + tree_extra, edges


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
    # SUITE 1: Proposition 2.1 — Universal Unoriented Incidence SNF(B(G)) & Q vs L
    # =========================================================================
    b_cases = [
        ("Path P5", 5, [(i, i + 1) for i in range(4)], 1, 0),
        ("Tree P5 + K1", 6, [(i, i + 1) for i in range(4)], 2, 0),
        ("Isolated K1 + Complete K4", 5, [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)], 1, 1),
        ("Bipartite K3,4", 7, [(i, 3 + j) for i in range(3) for j in range(4)], 1, 0),
        ("Even cycle C6", 6, cycle_edges(list(range(6))), 1, 0),
        ("K2,3 + P3", 8, [(i, 2 + j) for i in range(2) for j in range(3)] + [(5, 6), (6, 7)], 2, 0),
        ("Odd cycle C5", 5, cycle_edges(list(range(5))), 0, 1),
        ("Paw", 4, [(0, 1), (1, 2), (2, 0), (0, 3)], 0, 1),
        ("House", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)], 0, 1),
        ("Complete K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)], 0, 1),
        ("Complete K6", 6, [(i, j) for i in range(6) for j in range(i + 1, 6)], 0, 1),
        ("Petersen", 10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)], 0, 1),
        ("C3 + C5", 8, cycle_edges([0, 1, 2]) + cycle_edges([3, 4, 5, 6, 7]), 0, 2),
        ("C3 + C4", 7, cycle_edges([0, 1, 2]) + cycle_edges([3, 4, 5, 6]), 1, 1),
        ("C3 + C5 + C4 + K1", 13, cycle_edges([0, 1, 2]) + cycle_edges([3, 4, 5, 6, 7]) + cycle_edges([8, 9, 10, 11]), 2, 2),
    ]
    suite1_records = []
    for name, n, edges, cb, co in b_cases:
        m = len(edges)
        B = incidence_B(n, edges)
        snB = snf_diag(B)
        exp_B = ([1] * (n - cb - co) + [2] * co + [0] * (min(n, m) - (n - cb)))[:min(n, m)]
        check(snB == exp_B, f"Prop 2.1(i) SNF(B) on {name}: {snB} vs {exp_B}", "S1a")

        Q = signless_Q(n, edges)
        L = laplacian_L(n, edges)
        snQ = snf_diag(Q)
        snL = snf_diag(L)
        if co == 0:
            check(snQ == snL, f"Prop 2.1(ii) bipartite SNF(Q)==SNF(L) on {name}", "S1b")
        else:
            nz_prod = 1
            for x in snQ:
                if x > 0:
                    nz_prod *= x
            check(nz_prod % (4 ** co) == 0, f"Prop 2.1(iii) 4^{co} | prod nz(Q) on {name}", "S1b")
            check(sum(1 for x in snQ if x > 0) == n - cb, f"Prop 2.1(iii) rank(Q)==n-c_b on {name}", "S1b")
        suite1_records.append({"name": name, "n": n, "m": m, "snf_B": snB, "snf_Q": snQ})

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Closed-Form Balanced Turan Q(K_a[E_m]) (gcd-free!)
    # =========================================================================
    suite2_records = []
    for a in range(2, 7):
        for m in range(1, 5):
            if a * m > 20:
                continue
            n, edges = turan_graph(a, m)
            snQ = snf_diag(signless_Q(n, edges))
            d = (a - 1) * m
            if a == 2:
                exp = ([1] if m == 1 else [1, 1] + [m] * (2 * m - 4) + [m * m]) + [0]
            elif m == 1:
                exp = [1] + [a - 2] * (a - 2) + [2 * (a - 1) * (a - 2)]
            else:
                P_fac = (a - 1) * m * m
                exp = [1] * (a - 1) + [a - 1] + [d] * (a * (m - 2)) + [P_fac] + [(a - 2) * P_fac] * (a - 2) + [2 * (a - 2) * P_fac]
            check(snQ == exp, f"Thm 3.1 SNF(Q(K_{a}[E_{m}])): {snQ} vs {exp}", "S2")
            suite2_records.append({"a": a, "m": m, "snf_Q": snQ})

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Exact Pendant-Vertex Congruence & Unicyclic Law
    # =========================================================================
    # 3a. Explicit P Q(G+uv) P^T == Q(G) (+) I_1 on base graphs + leaf attachment
    pendant_bases = [
        ("C3", 3, cycle_edges([0, 1, 2])),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("K2,3", 5, [(i, 2 + j) for i in range(2) for j in range(3)]),
        ("C3+C4", 7, cycle_edges([0, 1, 2]) + cycle_edges([3, 4, 5, 6])),
    ]
    for name, n, edges in pendant_bases:
        Q_base = signless_Q(n, edges)
        for attach_u in (0, n - 1):
            Q_ext = signless_Q(n + 1, edges + [(attach_u, n)])
            P = eye(n + 1)
            P[attach_u][n] = -1
            lhs = mat_mul(mat_mul(P, Q_ext), mat_transpose(P))
            rhs = block_diag([Q_base, [[1]]])
            check(lhs == rhs, f"Thm 4.1(i) explicit congruence Q({name}+leaf at {attach_u})", "S3a")
            check(abs(det_bareiss(P)) == 1, f"Thm 4.1(i) |det P|==1 on {name}", "S3a")

    # 3b. Unicyclic dichotomy across k in {3..8} with multi-branch forests
    for k in range(3, 9):
        base_e = cycle_edges(list(range(k)))
        forest_e = [(0, k), (k, k + 1), (k, k + 2), (2, k + 3), (k + 3, k + 4)]
        n = k + 5
        snQ = snf_diag(signless_Q(n, base_e + forest_e))
        snL = snf_diag(laplacian_L(n, base_e + forest_e))
        if k % 2 == 1:
            check(snQ == [1] * (n - 1) + [4], f"Thm 4.1(ii) odd unicyclic k={k} + 5-vert tree: {snQ}", "S3b")
        else:
            check(snQ == [1] * (n - 2) + [k, 0] and snQ == snL, f"Thm 4.1(ii) even unicyclic k={k} + 5-vert tree: {snQ}", "S3b")

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Odd-Cycle Flower Collapse & Bicyclic Odd-Odd Law
    # =========================================================================
    # 4a. Explicit U, V collapse of Q(W * F) giving literal U Q V == I_{n-b-1} (+) M_arrow
    flower_cases = [
        [3], [5], [7], [3, 3], [3, 5], [5, 7],
        [3, 3, 3], [3, 3, 5], [3, 5, 7], [3, 9, 15], [5, 5, 5], [3, 3, 3, 3],
    ]
    for ls in flower_cases:
        n, edges, cycles = odd_flower_graph(ls)
        b = len(ls)
        exp_arrow = [[0 if (i == 0 and j == 0) else (2 if i == 0 or j == 0 else (-ls[i - 1] if i == j else 0)) for j in range(b + 1)] for i in range(b + 1)]
        if ls in ([3, 3], [3, 5, 7]):
            e_with_tree = edges + [(0, n), (cycles[0][0], n + 1)]
            pendant_steps = [(cycles[0][0], n + 1), (0, n)]
            n_tot = n + 2
        else:
            e_with_tree = edges
            pendant_steps = []
            n_tot = n
        Q0, U, V, M_lit = explicit_flower_collapse_PQ(n_tot, cycles, e_with_tree, pendant_steps)
        exp_blk = block_diag([eye(n_tot - b - 1), exp_arrow])
        check(mat_mul(mat_mul(U, Q0), V) == exp_blk and M_lit == exp_blk,
              f"Thm 5.1(i) literal U Q V == I (+) M_arrow on {ls} (n_tot={n_tot})", "S4a")
        du, dv = det_bareiss(U), det_bareiss(V)
        check(abs(du) == 1 and abs(dv) == 1 and du * dv == ((-1) ** b),
              f"Thm 5.1(i) |det U|=|det V|=1 & signed product (-1)^{b} on {ls}", "S4a")
        check(snf_diag(Q0) == [1] * (n_tot - b - 1) + snf_diag(exp_arrow), f"Thm 5.1(i) SNF match on {ls}", "S4a")
        prod_all_ls = 1
        for x in ls:
            prod_all_ls *= x
        sum_prod_ls = sum(prod_all_ls // x for x in ls)
        exp_det_q = 4 * sum_prod_ls
        exp_det_arrow = ((-1) ** b) * exp_det_q
        check(det_bareiss(Q0) == exp_det_q and det_bareiss(exp_arrow) == exp_det_arrow,
              f"Thm 5.1(i) signed det Q={exp_det_q}, det arrow={exp_det_arrow} on {ls}", "S4a")

    # 4b. Uniform odd flowers W(C_l^b) (including attached forest F) and pairwise coprime flowers
    for l in (3, 5, 7):
        for b in (2, 3, 4):
            n, edges, _ = odd_flower_graph([l] * b)
            n_ext = n + 2
            e_ext = edges + [(0, n), (1, n + 1)]
            snQ = snf_diag(signless_Q(n_ext, e_ext))
            exp = [1] * (n_ext - b + 1) + [l] * (b - 2) + [4 * b * l]
            check(snQ == exp, f"Thm 5.1(ii) uniform flower C_{l}^{b} * F_2: {snQ} vs {exp}", "S4b")

    for ls in ([3, 5], [3, 7], [5, 7], [3, 5, 7], [3, 5, 11]):
        n, edges, _ = odd_flower_graph(ls)
        # Check tree attachment preserves exact SNF!
        n_ext = n + 3
        e_ext = edges + [(0, n), (1, n + 1), (n + 1, n + 2)]
        snQ = snf_diag(signless_Q(n_ext, e_ext))
        b = len(ls)
        prod_all = 1
        for x in ls:
            prod_all *= x
        det_val = 4 * sum(prod_all // x for x in ls)
        check(snQ == [1] * (n_ext - 1) + [det_val], f"Thm 5.1(ii) coprime flower + tree {ls}: {snQ[-1]} vs {det_val}", "S4b")

    # Also test non-coprime unequal-petal flower W(C3, C9, C15) + 2-vertex tree against its Arrow(0; 2, -diag(3,9,15)) SNF
    ls_nc = [3, 9, 15]
    n_nc, e_nc, _ = odd_flower_graph(ls_nc)
    snQ_nc = snf_diag(signless_Q(n_nc + 2, e_nc + [(0, n_nc), (n_nc, n_nc + 1)]))
    arrow_nc = [[0, 2, 2, 2], [2, -3, 0, 0], [2, 0, -9, 0], [2, 0, 0, -15]]
    check(snQ_nc == [1] * (n_nc + 2 - 4) + snf_diag(arrow_nc), f"Thm 5.1(ii) non-coprime flower {ls_nc}: {snQ_nc}", "S4b")

    # 4c. Bicyclic odd-odd bridge law: C_a + P_d + C_b + trees -> (1^{n-1}, 4(a + b + 4d))
    for a in (3, 5):
        for b in (3, 5):
            for d in (0, 1, 2, 3):
                n, edges = odd_bridge_graph(a, b, d, tree_extra=2)
                snQ = snf_diag(signless_Q(n, edges))
                exp = [1] * (n - 1) + [4 * (a + b + 4 * d)]
                check(snQ == exp, f"Thm 5.1(iii) bicyclic ({a},{b},d={d})+tree: {snQ[-1]} vs {exp[-1]}", "S4c")

    # =========================================================================
    # SUITE 5: Showcase Table (10 exact verified instances)
    # =========================================================================
    showcase_specs = [
        ("B(Petersen) [non-bipartite]", "Prop. 2.1", lambda: incidence_B(10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)]), [1] * 9 + [2]),
        ("B(C3 + C4 + K1) [mixed]", "Prop. 2.1", lambda: incidence_B(8, cycle_edges([0, 1, 2]) + cycle_edges([3, 4, 5, 6])), [1] * 5 + [2, 0]),
        ("Q(K_6) [complete]", "Thm. 3.1", lambda: signless_Q(*turan_graph(6, 1)), [1, 4, 4, 4, 4, 40]),
        ("Q(K_3[E_4]) [Turan]", "Thm. 3.1", lambda: signless_Q(*turan_graph(3, 4)), [1, 1, 2] + [8] * 6 + [32, 32, 64]),
        ("Q(K_4[E_3]) [Turan]", "Thm. 3.1", lambda: signless_Q(*turan_graph(4, 3)), [1, 1, 1, 3, 9, 9, 9, 9, 27, 54, 54, 108]),
        ("Q(K_5[E_3]) [Turan]", "Thm. 3.1", lambda: signless_Q(*turan_graph(5, 3)), [1, 1, 1, 1, 4] + [12] * 5 + [36, 108, 108, 108, 216]),
        ("Q(C_7 * F_5) [5 added leaves]", "Thm. 4.1", lambda: signless_Q(12, cycle_edges(list(range(7))) + [(0, 7), (7, 8), (7, 9), (2, 10), (10, 11)]), [1] * 11 + [4]),
        ("Q(W(C_3^4)) [Friendship F_4]", "Thm. 5.1", lambda: signless_Q(*odd_flower_graph([3, 3, 3, 3])[:2]), [1] * 6 + [3, 3, 48]),
        ("Q(W(C_3,C_5,C_7)) [coprime]", "Thm. 5.1", lambda: signless_Q(*odd_flower_graph([3, 5, 7])[:2]), [1] * 12 + [284]),
        ("Q(C_3 - P_3 - C_5 + tree)", "Thm. 5.1", lambda: signless_Q(*odd_bridge_graph(3, 5, 3, tree_extra=2)), [1] * 11 + [80]),
    ]
    showcase = []
    for label, thm, fn, exp_snf in showcase_specs:
        M = fn()
        d = snf_diag(M)
        check(d == exp_snf, f"Showcase {label}: {d} vs {exp_snf}", "S5")
        showcase.append({"label": label, "theorem": thm, "order": len(M), "snf": d})

    out_dir = self_path.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir.joinpath("f126_exact_verification.json")
    payload = {
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "passed": passed,
        "total": total,
        "suite_counts": suite_counts,
        "suite1_incidence": suite1_records,
        "suite2_turan_Q": suite2_records,
        "suite5_showcase": showcase,
    }
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"F126_VERIFY_OK: passed={passed}/{total}, suite_counts={suite_counts}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    for row in showcase:
        print(f"  {row['label']:32s} | N={row['order']:2d} | SNF={row['snf']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
