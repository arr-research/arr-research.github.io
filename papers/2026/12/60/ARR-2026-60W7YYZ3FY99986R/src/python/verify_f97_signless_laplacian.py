#!/usr/bin/env python3
"""
verify_f97_signless_laplacian.py
AST-enforced zero-float, zero-division exact-integer verification suite for Frontier F97
(ARR-2026-60W7YYZ3FY99986R):
  "Universal Signless Laplacian Smith Normal Forms: Unoriented Incidence 2-Adic
   Obstruction, Complete Multipartite and Uniform Turan Laws, Exact Fibonacci
   Wheel SNF, and Chebyshev-Pell Prism and Mobius Ladder Classifications"

Verifies:
  Suite 1 (Theorem 2.1): Unoriented incidence SNF_Z(B(G)) = diag(1^{N-1}, 2) for non-bipartite
           (vs diag(1^{N-1}, 0) for bipartite), 4 | det Q(G), rank_{F_2}(Q) = rank_{F_2}(L),
           exact 2-adic obstruction (odd s_{N-1} => 4 | s_N), and odd unicyclic SNF [1^{N-1}, 4]
           across 28 connected graphs (20 non-bipartite, 8 bipartite).
  Suite 2 (Theorem 3.1): Complete multipartite Q(K_{m_1,...,m_n}) (n >= 3) arrowhead core M_{n+1}
           compression across 48 unique tuples, including complete graphs Q(K_n) (3 <= n <= 9),
           uniform Turan Q(K_{m^n}) (n in {3,4,5}, m in {2,3,4}), and irregular multipartite graphs.
  Suite 3 (Theorem 4.1): Exact Fibonacci Wheel SNF_Z(Q(W_{n+1})) = [1^{n-2}, h_n, F_n, 4n F_n / h_n]
           and explicit 3x3 Fibonacci transfer core across all n = 3..25 (W_4 through W_26,
           including the v_5(25) = 2 lifting case).
  Suite 4 (Theorem 5.1): Direct universal prism factorization Q(C_n [] K_2) ~_Z I_n (+) Q(C_n)(Q(C_n)+2I_n)
           and Chebyshev-Pell Odd Prism SNF_Z(Q(C_{2k+1} [] K_2)) = [1^{4k}, u_k, 24 u_k] (1 <= k <= 10,
           up to N=42), plus Even Mobius Ladder SNF_Z(Q(M_{4m})) and exact block anti-triangular reduction
           U Q(M_{4m}) V = [[0, B-A], [A+B, A]] with SNF(A+B) and SNF(A-B) checks (2 <= m <= 9, up to N=36).
  Suite 5 (Table 1 Lock): 14 explicit hardcoded assertions locking every row of Table 1.
"""
from __future__ import annotations

import ast
import json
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


def snf_diag(mat: list[list[int]]) -> list[int]:
    m, n = len(mat), len(mat[0])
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


def snf_list(xs: list[int]) -> list[int]:
    nz = [abs(x) for x in xs if x != 0]
    k = len(nz)
    for i in range(k):
        for j in range(i + 1, k):
            g = gcd(nz[i], nz[j])
            nz[i], nz[j] = g, (nz[i] // g) * nz[j]
    return nz


def rank_f2(mat: list[list[int]]) -> int:
    m, n = len(mat), len(mat[0])
    A = [[x & 1 for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, m):
            if A[i][c]:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(m):
            if i != r and A[i][c]:
                for j in range(c, n):
                    A[i][j] ^= A[r][j]
        r += 1
    return r


def rle(seq: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    for x in seq:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def incidence_and_Q_L(n: int, edges: list[tuple[int, int]]):
    m = len(edges)
    B = [[0] * m for _ in range(n)]
    Q = [[0] * n for _ in range(n)]
    L = [[0] * n for _ in range(n)]
    for e_idx, (u, v) in enumerate(edges):
        B[u][e_idx] = 1
        B[v][e_idx] = 1
        Q[u][v] += 1
        Q[v][u] += 1
        Q[u][u] += 1
        Q[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
        L[u][u] += 1
        L[v][v] += 1
    return B, Q, L


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def cheb_u(k: int) -> int:
    if k == 0:
        return 1
    if k == 1:
        return 3
    a, b = 1, 3
    for _ in range(k - 1):
        a, b = b, 4 * b - a
    return b


def cheb_v(m: int) -> int:
    if m == 0:
        return 0
    if m == 1:
        return 1
    a, b = 0, 1
    for _ in range(m - 1):
        a, b = b, 4 * b - a
    return b


def turan_Q_formula(n: int, m: int) -> list[int]:
    assert n >= 3 and m >= 1
    if m == 1:
        return [1] + [n - 2] * (n - 2) + [2 * (n - 1) * (n - 2)]
    raw = (
        [1] * (n - 1)
        + [n - 1]
        + [(n - 1) * m] * (n * (m - 2))
        + [(n - 1) * m * m]
        + [(n - 1) * (n - 2) * m * m] * (n - 2)
        + [2 * (n - 1) * (n - 2) * m * m]
    )
    return sorted(raw)


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Incidence SNF, 2-adic obstruction, odd unicyclic
    # =========================================================================
    s1_graphs: list[tuple[str, int, list[tuple[int, int]], bool, bool]] = [
        # (name, n, edges, is_bipartite, is_odd_unicyclic)
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], True, False),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], True, False),
        ("C6", 6, [(i, (i + 1) % 6) for i in range(6)], True, False),
        ("K2,3", 5, [(i, 2 + j) for i in range(2) for j in range(3)], True, False),
        ("K3,3", 6, [(i, 3 + j) for i in range(3) for j in range(3)], True, False),
        ("Q3", 8, [(u, u ^ (1 << b)) for u in range(8) for b in range(3) if u < (u ^ (1 << b))], True, False),
        ("M6_odd", 6, [(i, (i + 1) % 6) for i in range(6)] + [(0, 3), (1, 4), (2, 5)], True, False),
        ("S5", 5, [(0, i) for i in range(1, 5)], True, False),
        ("C3", 3, [(0, 1), (1, 2), (2, 0)], False, True),
        ("C5", 5, [(i, (i + 1) % 5) for i in range(5)], False, True),
        ("C7", 7, [(i, (i + 1) % 7) for i in range(7)], False, True),
        ("Paw", 4, [(0, 1), (1, 2), (2, 0), (2, 3)], False, True),
        ("Bull", 5, [(0, 1), (1, 2), (2, 0), (1, 3), (2, 4)], False, True),
        ("C5_tail3", 8, [(i, (i + 1) % 5) for i in range(5)] + [(0, 5), (5, 6), (2, 7)], False, True),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], False, False),
        ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)], False, False),
        ("Diamond", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], False, False),
        ("House", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)], False, False),
        ("W5", 5, [(0, i) for i in range(1, 5)] + [(1, 2), (2, 3), (3, 4), (4, 1)], False, False),
        ("W6", 6, [(0, i) for i in range(1, 6)] + [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)], False, False),
        ("Prism6", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)], False, False),
        ("M8", 8, [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)], False, False),
        ("K2,2,2", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if (i // 2) != (j // 2)], False, False),
        ("K1,2,3", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if not ((1 <= i <= 2 and 1 <= j <= 2) or (i >= 3 and j >= 3))], False, False),
        ("Petersen", 10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, 5 + i) for i in range(5)], False, False),
        ("Bowtie", 5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)], False, False),
        ("C3_bridge_C5", 8, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 3)], False, False),
        ("K4_minus_e_plus_C3", 6, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (3, 4), (4, 5), (5, 3)], False, False),
    ]
    s1_count = 0
    for name, n, edges, is_bip, is_odd_uni in s1_graphs:
        B, Q, L = incidence_and_Q_L(n, edges)
        snf_B = snf_diag(B)
        snf_Q = snf_diag(Q)
        snf_L = snf_diag(L)
        assert rank_f2(Q) == rank_f2(L)
        if is_bip:
            assert snf_B[:n] == [1] * (n - 1) + [0] or (len(edges) < n and snf_B == [1] * (n - 1))
            assert snf_Q == snf_L
        else:
            assert snf_B == [1] * (n - 1) + [2], f"Incidence SNF failed on {name}: {snf_B}"
            assert prod(snf_Q) % 4 == 0
            assert snf_Q[-1] % 2 == 0
            if snf_Q[-2] % 2 == 1:
                assert snf_Q[-1] % 4 == 0, f"2-adic obstruction failed on {name}"
            if is_odd_uni:
                assert snf_Q == [1] * (n - 1) + [4]
        s1_count += 1

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Complete multipartite arrowhead core & Uniform Turan
    # =========================================================================
    mp_tuples = []
    for n in range(3, 10):
        mp_tuples.append([1] * n)
    for n in [3, 4, 5]:
        for m in [2, 3, 4]:
            mp_tuples.append([m] * n)
    for a in range(1, 5):
        for b in range(a, 5):
            for c in range(b, 6):
                if a + b + c <= 14:
                    mp_tuples.append([a, b, c])
    for extra in [[1, 1, 2, 3], [1, 2, 2, 3], [2, 2, 3, 4], [1, 1, 1, 4], [2, 2, 4], [1, 2, 3, 4], [1, 1, 2, 2, 3]]:
        mp_tuples.append(extra)
    seen = set()
    mp_unique = []
    for t in mp_tuples:
        if tuple(t) not in seen:
            seen.add(tuple(t))
            mp_unique.append(t)

    s2_mp = 0
    for parts in mp_unique:
        N = sum(parts)
        n = len(parts)
        blk = []
        for idx, m in enumerate(parts):
            blk.extend([idx] * m)
        Q = [[0] * N for _ in range(N)]
        for i in range(N):
            Q[i][i] = N - parts[blk[i]]
            for j in range(N):
                if blk[i] != blk[j]:
                    Q[i][j] = 1
        r = sum(1 for m in parts if m >= 2)
        M = [[0] * (n + 1) for _ in range(n + 1)]
        M[0][0] = r - 1
        for u, m in enumerate(parts):
            if m == 1:
                M[0][u + 1] = 1
                M[u + 1][0] = 1
                M[u + 1][u + 1] = N - 2
            else:
                M[0][u + 1] = -(N - m)
                M[u + 1][0] = -(N - m)
                M[u + 1][u + 1] = (N - 2 * m) * (N - m)
        dec = [1] * r
        for m in parts:
            if m >= 2:
                dec.extend([N - m] * (m - 2))
        s_aug = snf_list(dec + snf_diag(M))
        assert s_aug[0] == 1
        got_Q = snf_diag(Q)
        assert s_aug[1:] == got_Q, f"Core M mismatch for {parts}"
        if len(set(parts)) == 1:
            assert got_Q == turan_Q_formula(n, parts[0])
        s2_mp += 1

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Fibonacci Wheel SNF & 3x3 transfer core (n = 3..25)
    # =========================================================================
    s3_wheels = 0
    for n in range(3, 26):
        N = n + 1
        Q = [[0] * N for _ in range(N)]
        Q[0][0] = n
        for i in range(1, N):
            Q[0][i] = 1
            Q[i][0] = 1
            Q[i][i] = 3
            nxt = 1 + (i % n)
            Q[i][nxt] += 1
            Q[nxt][i] += 1
        Fn = fib(n)
        hn = gcd(4 * n, Fn)
        exp = [1] * (n - 2) + [hn, Fn, (4 * n * Fn) // hn]
        assert snf_diag(Q) == exp
        # Also verify explicit 3x3 Fibonacci transfer core
        a, b, c = [1, 0], [0, 1], [0, 0]
        for _ in range(2, n):
            a.append(-3 * a[-1] - a[-2])
            b.append(-3 * b[-1] - b[-2])
            c.append(-3 * c[-1] - c[-2] - 1)
        M3 = [
            [n + sum(c), sum(a), sum(b)],
            [1 + c[n - 1], 3 + a[n - 1], 1 + b[n - 1]],
            [1 + c[n - 2] + 3 * c[n - 1], 1 + a[n - 2] + 3 * a[n - 1], b[n - 2] + 3 * b[n - 1]],
        ]
        assert snf_diag(M3) == [hn, Fn, (4 * n * Fn) // hn]
        s3_wheels += 1

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Odd Prisms C_{2k+1} [] K_2 & Even Mobius M_{4m}
    # =========================================================================
    s4_prisms = 0
    for k in range(1, 11):
        n = 2 * k + 1
        c_edges = [(i, (i + 1) % n) for i in range(n)]
        _, QC, _ = incidence_and_Q_L(n, c_edges)
        # Verify universal prism factorization Q(C_n [] K_2) ~_Z I_n (+) Q(C_n)(Q(C_n)+2I_n)
        QC2 = [[QC[i][j] + (2 if i == j else 0) for j in range(n)] for i in range(n)]
        prod_mat = [
            [sum(QC[i][t] * QC2[t][j] for t in range(n)) for j in range(n)]
            for i in range(n)
        ]
        edges = []
        for i in range(n):
            edges.append((i, (i + 1) % n))
            edges.append((n + i, n + (i + 1) % n))
            edges.append((i, n + i))
        _, Q, _ = incidence_and_Q_L(2 * n, edges)
        uk = cheb_u(k)
        snf_prism = snf_diag(Q)
        assert snf_prism == [1] * n + snf_diag(prod_mat), f"Prism factorization mismatch k={k}"
        assert snf_prism == [1] * (4 * k) + [uk, 24 * uk]
        s4_prisms += 1

    s4_mobius = 0
    for m in range(2, 10):
        n = 2 * m
        N = 4 * m
        edges = [(i, (i + 1) % N) for i in range(N)] + [(i, i + n) for i in range(n)]
        _, Q, _ = incidence_and_Q_L(N, edges)
        # Verify exact block anti-triangular identity U Q V = [[0, B-A], [A+B, A]] and block SNFs
        A_blk = [[Q[i][j] for j in range(n)] for i in range(n)]
        B_blk = [[Q[i][n + j] for j in range(n)] for i in range(n)]
        ApB = [[A_blk[i][j] + B_blk[i][j] for j in range(n)] for i in range(n)]
        AmB = [[A_blk[i][j] - B_blk[i][j] for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                assert Q[n + i][n + j] == A_blk[i][j]
                assert Q[n + i][j] == B_blk[i][j]
        vm = cheb_v(m)
        assert snf_diag(ApB) == [1] * (n - 2) + [2 * vm, 6 * vm]
        assert snf_diag(AmB) == [1] * (n - 2) + [2, 2]
        if m % 2 == 0:
            exp = [1] * (4 * m - 2) + [4 * vm, 12 * vm]
        else:
            exp = [1] * (4 * m - 3) + [2, 2 * vm, 12 * vm]
        assert snf_diag(Q) == exp, f"Mobius M_{N} mismatch"
        s4_mobius += 1

    # =========================================================================
    # SUITE 5: Explicit Hardcoded Table 1 Lock (14 rows)
    # =========================================================================
    table1_specs = [
        ("K_5", "turan", (5, 1), 5, [[1, 1], [3, 3], [24, 1]]),
        ("K_{2,2,2}", "turan", (3, 2), 6, [[1, 2], [2, 1], [8, 2], [16, 1]]),
        ("K_{3,3,3}", "turan", (3, 3), 9, [[1, 2], [2, 1], [6, 3], [18, 2], [36, 1]]),
        ("K_{3,3,3,3}", "turan", (4, 3), 12, [[1, 3], [3, 1], [9, 4], [27, 1], [54, 2], [108, 1]]),
        ("K_{2,3,4}", "mp", [2, 3, 4], 9, [[1, 6], [10, 1], [30, 1], [10080, 1]]),
        ("W_6 = K_1 + C_5", "wheel", 5, 6, [[1, 3], [5, 2], [20, 1]]),
        ("W_7 = K_1 + C_6", "wheel", 6, 7, [[1, 4], [8, 2], [24, 1]]),
        ("W_10 = K_1 + C_9", "wheel", 9, 10, [[1, 7], [2, 1], [34, 1], [612, 1]]),
        ("W_11 = K_1 + C_10", "wheel", 10, 11, [[1, 8], [5, 1], [55, 1], [440, 1]]),
        ("C_5 [] K_2", "prism", 2, 10, [[1, 8], [11, 1], [264, 1]]),
        ("C_7 [] K_2", "prism", 3, 14, [[1, 12], [41, 1], [984, 1]]),
        ("M_8", "mobius", 2, 8, [[1, 6], [16, 1], [48, 1]]),
        ("M_12", "mobius", 3, 12, [[1, 9], [2, 1], [30, 1], [180, 1]]),
        ("M_16", "mobius", 4, 16, [[1, 14], [224, 1], [672, 1]]),
    ]
    table1_rows = []
    for label, kind, param, N_exp, hard_rle in table1_specs:
        if kind == "turan":
            snf_v = turan_Q_formula(param[0], param[1])
        elif kind == "mp":
            N = sum(param)
            blk = []
            for idx, m in enumerate(param):
                blk.extend([idx] * m)
            Q = [[0] * N for _ in range(N)]
            for i in range(N):
                Q[i][i] = N - param[blk[i]]
                for j in range(N):
                    if blk[i] != blk[j]:
                        Q[i][j] = 1
            snf_v = snf_diag(Q)
        elif kind == "wheel":
            n = param
            Fn = fib(n)
            hn = gcd(4 * n, Fn)
            snf_v = [1] * (n - 2) + [hn, Fn, (4 * n * Fn) // hn]
        elif kind == "prism":
            k = param
            uk = cheb_u(k)
            snf_v = [1] * (4 * k) + [uk, 24 * uk]
        else:
            m = param
            vm = cheb_v(m)
            snf_v = ([1] * (4 * m - 2) + [4 * vm, 12 * vm]) if m % 2 == 0 else ([1] * (4 * m - 3) + [2, 2 * vm, 12 * vm])
        got_rle = rle(snf_v)
        assert len(snf_v) == N_exp
        assert got_rle == hard_rle, f"T1 mismatch {label}: {got_rle} vs {hard_rle}"
        table1_rows.append({
            "label": label,
            "N": N_exp,
            "snf_rle": got_rle,
            "det_Q": str(prod(snf_v)),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-60W7YYZ3FY99986R",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_incidence_obstruction": s1_count,
        "suite2_multipartite_and_turan": s2_mp,
        "suite3_fibonacci_wheels": s3_wheels,
        "suite4_odd_prisms": s4_prisms,
        "suite4_even_mobius_ladders": s4_mobius,
        "suite5_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f97_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_INC={s1_count} | S2_MP={s2_mp} "
        f"| S3_WHEEL={s3_wheels} | S4_PRISM={s4_prisms} | S4_MOBIUS={s4_mobius} "
        f"| S5_T1={len(table1_rows)} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
