"""Exact integer verification for Frontier F132: Cycle Tori, Even/Odd Cycle Blocks, and Unified Tree-Cycle-Hamming Products.

Zero floating-point arithmetic (no float literals, no `/` division, pure int algebra).
Generates `data/f132_exact_verification.json`.
"""

from __future__ import annotations

import ast
import json
from itertools import combinations
from math import gcd
from pathlib import Path


def exact_det(mat: list[list[int]]) -> int:
    n = len(mat)
    if n == 0:
        return 1
    A = [list(row) for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = -1
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap = r
                    break
            if swap == -1:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


def mat_mul(X: list[list[int]], Y: list[list[int]]) -> list[list[int]]:
    rows = len(X)
    inner = len(Y)
    cols = len(Y[0]) if inner else 0
    return [[sum(X[i][k] * Y[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def snf_diag(mat: list[list[int]]) -> list[int]:
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [list(row) for row in mat]
    r = 0
    diag: list[int] = []
    limit = m if m < n else n
    while r < limit:
        while True:
            best = None
            for i in range(r, m):
                for j in range(r, n):
                    val = abs(A[i][j])
                    if val != 0 and (best is None or val < best[0]):
                        best = (val, i, j)
            if best is None:
                return diag + [0] * (limit - len(diag))
            _, pi, pj = best
            if pi != r:
                A[r], A[pi] = A[pi], A[r]
            if pj != r:
                for row in A:
                    row[r], row[pj] = row[pj], row[r]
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
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(r, n):
                    A[r][j] += A[bi][j]
                continue
            diag.append(piv)
            r += 1
            break
    return diag


def prod_int(xs: tuple[int, ...] | list[int]) -> int:
    out = 1
    for x in xs:
        out *= x
    return out


def distance_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    inf = 10 ** 9
    dist = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for u, v in edges:
        dist[u][v] = 1
        dist[v][u] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                cand = dist[i][k] + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand
    return dist


def complete_dist(q: int) -> list[list[int]]:
    return [[0 if i == j else 1 for j in range(q)] for i in range(q)]


def cycle_dist(n: int) -> list[list[int]]:
    return [[min(abs(i - j), n - abs(i - j)) for j in range(n)] for i in range(n)]


def cartesian_tensor(mats: list[list[list[int]]]) -> list[list[int]]:
    cur = [list(row) for row in mats[0]]
    for A in mats[1:]:
        n1, n2 = len(cur), len(A)
        nxt = [[0] * (n1 * n2) for _ in range(n1 * n2)]
        for i1 in range(n1):
            for j1 in range(n2):
                u = i1 * n2 + j1
                for i2 in range(n1):
                    for j2 in range(n2):
                        nxt[u][i2 * n2 + j2] = cur[i1][i2] + A[j1][j2]
        cur = nxt
    return cur


def arrow_core(mats: list[list[list[int]]]) -> list[list[int]]:
    sz = 1 + sum(len(A) - 1 for A in mats)
    core = [[0] * sz for _ in range(sz)]
    core[0][0] = sum(A[0][0] for A in mats)
    off = 1
    for A in mats:
        nk = len(A)
        for i in range(1, nk):
            core[0][off + i - 1] = A[0][i] - A[0][0]
            core[off + i - 1][0] = A[i][0] - A[0][0]
            for j in range(1, nk):
                core[off + i - 1][off + j - 1] = A[i][j] - A[i][0] - A[0][j] + A[0][0]
        off += nk - 1
    return core


def even_cycle_unimodular_U(k: int) -> list[list[int]]:
    """Explicit unimodular matrix U (2k x 2k, det = 1) collapsing ArrowCore(C_{2k}) to (1_k, -2I_k) (+) 0_{k-1}.

    Row 0 = e_0.
    Rows 1..k: difference basis f_i = e_i - e_{i-1} (for i=2..k), f_1 = e_1.
    Rows k+1..2k-1: antipodal annihilation g_i = e_i + e_{i+k} - e_k (1 <= i <= k-1).
    """
    n = 2 * k
    U = [[0] * n for _ in range(n)]
    U[0][0] = 1
    U[1][1] = 1
    for i in range(2, k + 1):
        U[i][i] = 1
        U[i][i - 1] = -1
    for i in range(1, k):
        U[k + i][i] = 1
        U[k + i][i + k] = 1
        U[k + i][k] = -1
    return U


def odd_cycle_unimodular_pair(m: int) -> tuple[list[list[int]], list[list[int]]]:
    """Explicit unimodular U, V ((2m+1) x (2m+1)) reducing ArrowCore(C_{2m+1}) to I_{2m-1} (+) [[0,1],[m(m+1),-(2m+1)]].

    Ordering of output rows/cols:
      [0 .. 2m-2] -> I_{2m-1} (first m from T_m^{-1}*T_m block, next m-1 from Hessenberg Toeplitz sweep)
      [2m-1]      -> spine root 0
      [2m]        -> odd-cycle terminal row/col yielding [[0, 1], [m(m+1), -(2m+1)]].
    """
    n = 2 * m + 1
    C = arrow_core([cycle_dist(n)])
    # Step 1: Edge-difference congruence L (det = 1)
    L = [[0] * n for _ in range(n)]
    L[0][0] = 1
    for i in range(1, n):
        L[i][i] = 1
        if i > 1:
            L[i][i - 1] = -1
    LT = [[L[j][i] for j in range(n)] for i in range(n)]
    M1 = mat_mul(mat_mul(L, C), LT)

    # Step 2: Bidiagonal Schur clearing using T_m^{-1}
    T_inv = [[((-1) ** (j - i)) if j >= i else 0 for j in range(m)] for i in range(m)]
    U1 = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    V1 = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for i in range(m):
        for j in range(m):
            U1[1 + i][1 + j] = T_inv[i][j]
            V1[1 + m + i][1 + j] = 2 * T_inv[i][j]
    M_tmp = mat_mul(mat_mul(U1, M1), V1)

    U2 = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for j in range(m):
        U2[0][1 + j] = -M_tmp[0][1 + m + j]
        U2[1 + m + j][1 + j] = 2
    M_tmp2 = mat_mul(U2, M_tmp)

    V2 = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for i in range(m):
        V2[1 + m + i][0] = -M_tmp2[1 + i][0]
    M_tmp3 = mat_mul(M_tmp2, V2)

    # Step 3: Permute so that isolated I_m from (1..m, m+1..2m) comes first, then (m+1) core K
    # Assemble exact running U_tot = U2 * U1 * L, V_tot = LT * V1 * V2
    U_tot = mat_mul(U2, mat_mul(U1, L))
    V_tot = mat_mul(LT, mat_mul(V1, V2))

    # Row order before Hessenberg step: rows [1..m] (already unit cols m+1..2m), then core rows [0] + [1+m..2m]
    row_perm = list(range(1, 1 + m)) + [0] + list(range(1 + m, n))
    col_perm = list(range(1 + m, n)) + [0] + list(range(1, 1 + m))
    U_tot = [U_tot[r] for r in row_perm]
    V_tot = [[V_tot[r][c] for c in col_perm] for r in range(n)]
    Cur = mat_mul(mat_mul(U_tot, C), V_tot)

    # Step 4: Hessenberg R_T * KT on sub-block rows/cols [m .. 2m]
    # Multiply cols m+1 .. 2m on right by T_m
    R_T = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for i in range(m - 1):
        R_T[m + 1 + i + 1][m + 1 + i] = 1
    V_tot = mat_mul(V_tot, R_T)
    Cur = mat_mul(Cur, R_T)

    # Lower-triangular sweep on subblock indices c in (m+1 .. 2m-1) to clear below diag
    for c in range(m + 1, n - 1):
        for r in range(c + 1, n):
            fac = Cur[r][c]
            if fac != 0:
                for col in range(n):
                    Cur[r][col] -= fac * Cur[c][col]
                    U_tot[r][col] -= fac * U_tot[c][col]
    # Clear cols m and (n-1) on rows m+1 .. n-2 using cols m+1 .. n-2
    for r in range(m + 1, n - 1):
        for target_c in (m, n - 1):
            fac = Cur[r][target_c]
            if fac != 0:
                for row in range(n):
                    Cur[row][target_c] -= fac * Cur[row][r]
                    V_tot[row][target_c] -= fac * V_tot[row][r]

    # Clear (m, n-1) parity sign and corner Cur[m][m] -> 0:
    if Cur[m][n - 1] == -1:
        for row in range(n):
            Cur[row][n - 1] = -Cur[row][n - 1]
            V_tot[row][n - 1] = -V_tot[row][n - 1]
    c00 = Cur[m][m]
    if c00 != 0:
        # Subtract c00 * col(n-1) from col(m) so Cur[m][m] = 0!
        for row in range(n):
            Cur[row][m] -= c00 * Cur[row][n - 1]
            V_tot[row][m] -= c00 * V_tot[row][n - 1]
    # Final permutation placing all 2m-1 I_1 entries first ([0..m-1] U [m+1..2m-1]), then root [m], then terminal [2m]!
    fp = list(range(0, m)) + list(range(m + 1, n - 1)) + [m, n - 1]
    U_final = [U_tot[r] for r in fp]
    V_final = [[V_tot[r][c] for c in fp] for r in range(n)]
    return U_final, V_final


def generalized_bordered_core(pairs: list[tuple[int, int]]) -> list[list[int]]:
    d = len(pairs)
    M = [[0] * (d + 1) for _ in range(d + 1)]
    for k, (mu, q) in enumerate(pairs, start=1):
        M[0][k] = 1
        M[k][0] = mu
        M[k][k] = -q
    return M


def closed_form_cycle_tree_hamming_nonzero_snf(pairs: list[tuple[int, int]], extra_ones: int) -> list[int]:
    """Closed-form nonzero SNF for arbitrary unified pairs (mu_k, q_k) with gcd(mu_k, q_k)=1."""
    d = len(pairs)
    if d == 0:
        return []
    if d == 1:
        mu, q = pairs[0]
        return [1] * (extra_ones + 1) + [mu]
    qs = [q for _, q in pairs]
    Ds = [1, 1]
    for r in range(3, d + 1):
        g = 0
        for sub in combinations(qs, r - 2):
            g = gcd(g, prod_int(sub))
        Ds.append(g)
    delta = sum(pairs[k][0] * prod_int([qs[j] for j in range(d) if j != k]) for k in range(d))
    Ds.append(delta)
    core_snf = [Ds[0]] + [Ds[i] // Ds[i - 1] for i in range(1, d + 1)]
    return [1] * extra_ones + core_snf


def check_ast_zero_floats_and_divs(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    )
    divs = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Div))
    return floats, divs


def run_all() -> dict[str, object]:
    passed = 0
    total = 0

    def check(cond: bool, msg: str = "") -> None:
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"Check #{total} failed: {msg}")
        passed += 1

    # ------------------------------------------------------------------
    # FAMILY 1: Theorem 1 — Constructive Even-Cycle C_{2k} Collapse & Even Tori
    # ------------------------------------------------------------------
    for k in range(2, 9):
        n = 2 * k
        core = arrow_core([cycle_dist(n)])
        U_e = even_cycle_unimodular_U(k)
        check(abs(exact_det(U_e)) == 1, f"Even U det != 1 for k={k}")
        UT_e = [[U_e[j][i] for j in range(n)] for i in range(n)]
        red = mat_mul(mat_mul(U_e, core), UT_e)
        # Expect top-left (k+1)x(k+1) = [[0, 1_k^T], [1_k, -2 I_k]], rest literal zeros!
        for i in range(n):
            for j in range(n):
                if i == 0 and 1 <= j <= k:
                    exp = 1
                elif j == 0 and 1 <= i <= k:
                    exp = 1
                elif 1 <= i <= k and 1 <= j <= k and i == j:
                    exp = -2
                else:
                    exp = 0
                check(red[i][j] == exp, f"Even cycle C_{n} red[{i},{j}] = {red[i][j]} != {exp}")

    even_tori = [
        (2, 2), (2, 3), (3, 3), (2, 4), (3, 4), (4, 4),
        (2, 2, 3), (2, 3, 4), (3, 3, 3), (2, 2, 2, 2),
    ]
    for ks in even_tori:
        mats = [cycle_dist(2 * k) for k in ks]
        S_E = sum(ks)
        N = prod_int([2 * k for k in ks])
        core = arrow_core(mats)
        exp_nz = [1, 1] + [2] * (S_E - 2) + [2 * S_E]
        s_core = snf_diag(core)
        check([x for x in s_core if x != 0] == exp_nz, f"Even torus {ks} SNF mismatch")
        check(s_core.count(0) == sum(k - 1 for k in ks), f"Even torus {ks} core zeros")
        if N <= 36:
            check(snf_diag(cartesian_tensor(mats)) == exp_nz + [0] * (N - 1 - S_E), f"Full even torus {ks}")

    # ------------------------------------------------------------------
    # FAMILY 2: Theorem 2 — Constructive Odd-Cycle C_{2m+1} & Pure Odd Tori
    # ------------------------------------------------------------------
    for m in range(1, 8):
        n = 2 * m + 1
        C = arrow_core([cycle_dist(n)])
        U_o, V_o = odd_cycle_unimodular_pair(m)
        check(abs(exact_det(U_o)) == 1 and abs(exact_det(V_o)) == 1, f"Odd U/V det != 1 for m={m}")
        red = mat_mul(mat_mul(U_o, C), V_o)
        # Verify border-gluing invariants needed by Theorem 3.2 and Theorem 4.1:
        check([U_o[r][0] for r in range(n)] == [1 if r == n - 2 else 0 for r in range(n)], f"U_odd[:,0] gluing failed m={m}")
        check([Vo_r for Vo_r in V_o[0]] == [1 if c == n - 2 else 0 for c in range(n)], f"V_odd[0,:] gluing failed m={m}")
        mu = m * (m + 1)
        for i in range(n):
            for j in range(n):
                if i < n - 2 and j < n - 2:
                    exp = 1 if i == j else 0
                elif i == n - 2 and j == n - 1:
                    exp = 1
                elif i == n - 1 and j == n - 2:
                    exp = mu
                elif i == n - 1 and j == n - 1:
                    exp = -n
                else:
                    exp = 0
                check(red[i][j] == exp, f"Odd C_{n} red[{i},{j}]={red[i][j]} != {exp}")
        check(gcd(mu, n) == 1, f"gcd(m(m+1), 2m+1) != 1 for m={m}")
        check(snf_diag(cycle_dist(n)) == [1] * (2 * m) + [mu], f"Single odd C_{n} SNF")

    odd_tori = [
        (3, 3), (3, 5), (5, 5), (3, 7), (5, 7), (7, 7), (3, 9), (5, 9),
        (3, 3, 3), (3, 3, 5), (3, 5, 5), (5, 5, 5), (3, 5, 7), (3, 9, 9), (5, 5, 7),
        (3, 3, 3, 3), (3, 5, 5, 7),
    ]
    for ns in odd_tori:
        mats = [cycle_dist(n) for n in ns]
        core = arrow_core(mats)
        pairs = [(((n - 1) // 2) * ((n + 1) // 2), n) for n in ns]
        extra_ones = sum(n - 2 for n in ns)
        pred_nz = closed_form_cycle_tree_hamming_nonzero_snf(pairs, extra_ones)
        check([x for x in snf_diag(core) if x != 0] == pred_nz, f"Odd torus {ns} SNF mismatch")
        if prod_int(ns) <= 45:
            N = prod_int(ns)
            check(snf_diag(cartesian_tensor(mats)) == pred_nz + [0] * (N - len(core)), f"Full odd torus {ns}")

    # ------------------------------------------------------------------
    # FAMILY 3: Theorem 3 — Unified Tree + Even/Odd Cycle + Hamming Hybrids
    # ------------------------------------------------------------------
    tree_list = [
        ("K2", distance_matrix(2, [(0, 1)])),
        ("P4", distance_matrix(4, [(0, 1), (1, 2), (2, 3)])),
        ("Fork5", distance_matrix(5, [(0, 1), (0, 2), (1, 3), (1, 4)])),
        ("Cat6", distance_matrix(6, [(0, 1), (1, 2), (1, 3), (2, 4), (4, 5)])),
    ]
    t_dict = dict(tree_list)

    # (tree_names, even_cycles, odd_cycles, cliques)
    unified_cases = [
        (["P4"], [], [], [3]),           # N = 12 (direct full tensor check!)
        (["K2"], [4], [3], []),           # N = 24 (direct full tensor check!)
        (["K2"], [], [3], [3]),           # N = 18 (direct full tensor check!)
        ([], [4], [5], []),
        ([], [6], [5], []),
        ([], [8], [5], []),
        ([], [4, 6], [5], []),
        ([], [4, 6], [7], []),
        ([], [4], [5, 5], []),
        ([], [6, 8], [3, 9], []),
        (["P4"], [6], [5], []),
        (["Fork5"], [4, 6], [5, 7], []),
        (["P4", "Cat6"], [4], [5], [4, 6]),
        (["Fork5"], [6], [3, 5, 7], [3, 6]),
        (["K2"], [4, 8], [9], [4, 8]),
        (["Cat6"], [4, 6], [5, 5], [5, 10]),
        ([], [4, 6], [3, 7, 9], [6, 10, 15]),
    ]
    for t_names, evens, odds, cliques in unified_cases:
        mats = (
            [t_dict[name] for name in t_names]
            + [cycle_dist(e) for e in evens]
            + [cycle_dist(o) for o in odds]
            + [complete_dist(q) for q in cliques]
        )
        S_T = sum(len(t_dict[name]) - 1 for name in t_names)
        S_E = sum(e // 2 for e in evens)
        pairs: list[tuple[int, int]] = [(1, 2)] * (S_T + S_E)
        extra_ones = 0
        for o in odds:
            m = (o - 1) // 2
            pairs.append((m * (m + 1), o))
            extra_ones += o - 2
        for q in cliques:
            pairs.append((q - 1, q))
            extra_ones += q - 2
        pred_nz = closed_form_cycle_tree_hamming_nonzero_snf(pairs, extra_ones)
        core = arrow_core(mats)
        s_core = [x for x in snf_diag(core) if x != 0]
        check(s_core == pred_nz, f"Unified mismatch for {t_names}, {evens}, {odds}, {cliques}: {s_core} != {pred_nz}")
        # Verify determinant identity directly on the reduced generalized bordered core
        M_red = generalized_bordered_core(pairs)
        d_tot = len(pairs)
        delta_exp = sum(pairs[k][0] * prod_int([pairs[j][1] for j in range(d_tot) if j != k]) for k in range(d_tot))
        sign = -1 if (d_tot % 2 == 1) else 1
        check(exact_det(M_red) == sign * delta_exp, f"Unified M_red det mismatch")
        N = prod_int([len(M) for M in mats])
        if N <= 40:
            check(snf_diag(cartesian_tensor(mats)) == pred_nz + [0] * (N - len(pred_nz)), f"Full unified N={N}")

    # Lemma 4.1(i) constructive verification of R_T for K2, P4, Fork5, Cat6 (with BFS parent edges)
    tree_parents = [
        ("K2", distance_matrix(2, [(0, 1)]), {1: 0}),
        ("P4", distance_matrix(4, [(0, 1), (1, 2), (2, 3)]), {1: 0, 2: 1, 3: 2}),
        ("Fork5", distance_matrix(5, [(0, 1), (0, 2), (1, 3), (1, 4)]), {1: 0, 2: 0, 3: 1, 4: 1}),
        ("Cat6", distance_matrix(6, [(0, 1), (1, 2), (1, 3), (2, 4), (4, 5)]), {1: 0, 2: 1, 3: 1, 4: 2, 5: 4}),
    ]
    for name, DT, par in tree_parents:
        nt = len(DT)
        RT = [[1 if i == j else 0 for j in range(nt)] for i in range(nt)]
        for u in range(1, nt):
            if par[u] >= 1:
                RT[u][par[u]] = -1
        check(exact_det(RT) == 1, f"det(R_T) != 1 for {name}")
        check([RT[r][0] for r in range(nt)] == [1] + [0] * (nt - 1), f"R_T col 0 != e_0 for {name}")
        check(RT[0] == [1] + [0] * (nt - 1), f"R_T row 0 != e_0^T for {name}")
        AT = arrow_core([DT])
        RTT = [[RT[j][i] for j in range(nt)] for i in range(nt)]
        got = mat_mul(mat_mul(RT, AT), RTT)
        exp = arrow_core([complete_dist(2)] * (nt - 1))
        check(got == exp, f"R_T congruence mismatch for {name}")

    # Lemma 4.1(ii) constructive verification of (U_q, V_q) for complete graphs K_q (q=2..6)
    for q in range(2, 7):
        Aq = arrow_core([complete_dist(q)])
        Uq = [[1 if i == j else 0 for j in range(q)] for i in range(q)]
        Vq = [[1 if i == j else 0 for j in range(q)] for i in range(q)]
        for i in range(2, q):
            for c in range(q):
                Uq[1][c] += Uq[i][c]
        for j in range(2, q):
            for r in range(q):
                Vq[r][j] -= Vq[r][1]
        for r in range(q):
            s_cols = sum(Vq[r][j] for j in range(2, q))
            Vq[r][0] += s_cols
            Vq[r][1] -= s_cols
        for i in range(2, q):
            for c in range(q):
                Uq[i][c] = -Uq[i][c]
        fp = list(range(2, q)) + [0, 1]
        Uf = [Uq[r] for r in fp]
        Vf = [[Vq[r][c] for c in fp] for r in range(q)]
        check(abs(exact_det(Uf)) == 1 and abs(exact_det(Vf)) == 1, f"Unimodular check failed for K_{q}")
        check([Uf[r][0] for r in range(q)] == [1 if r == q - 2 else 0 for r in range(q)], f"U_q[:,0] != e_{q-2}")
        check(Vf[0] == [1 if c == q - 2 else 0 for c in range(q)], f"V_q[0,:] != e_{q-2}^T")
        got_q = mat_mul(mat_mul(Uf, Aq), Vf)
        exp_q = [[1 if (i < q - 2 and i == j) else 0 for j in range(q)] for i in range(q)]
        exp_q[q - 2][q - 1] = 1
        exp_q[q - 1][q - 2] = q - 1
        exp_q[q - 1][q - 1] = -q
        check(got_q == exp_q, f"U_q V_q reduction mismatch for K_{q}")

    floats, divs = check_ast_zero_floats_and_divs(Path(__file__))
    check(floats == 0 and divs == 0, f"AST purity violated: floats={floats}, divs={divs}")

    return {
        "paper_code": "F132",
        "passed": passed,
        "total": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "families": {
            "even_cycles_and_tori": len(even_tori) + 7,
            "odd_cycles_and_odd_tori": len(odd_tori) + 7,
            "unified_tree_cycle_hamming_cases": len(unified_cases),
        },
        "verified_exemplars": {
            "C_6xC_8_even": [1, 1, 2, 2, 2, 2, 2, 14],
            "C_5xC_5xC_5": closed_form_cycle_tree_hamming_nonzero_snf([(6, 5), (6, 5), (6, 5)], 9),
            "C_4xC_6xC_5": closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 5 + [(6, 5)], 3),
            "P4_x_C6_x_C5": closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 6 + [(6, 5)], 3),
            "P4_x_Cat6_x_C4_x_C5_x_K4_x_K6": closed_form_cycle_tree_hamming_nonzero_snf([(1, 2)] * 10 + [(6, 5), (3, 4), (5, 6)], 9),
        },
    }


def main() -> None:
    res = run_all()
    out_dir = Path(__file__).resolve().parents[2].joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir.joinpath("f132_exact_verification.json")
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(f"F132_VERIFY_OK: passed={res['passed']}/{res['total']}, ast_floats={res['ast_floats']}, ast_divs={res['ast_divs']}")


if __name__ == "__main__":
    main()
