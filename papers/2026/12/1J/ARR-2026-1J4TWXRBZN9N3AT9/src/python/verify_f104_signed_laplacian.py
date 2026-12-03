#!/usr/bin/env python3
"""
verify_f104_signed_laplacian.py
Zero-float, zero-division (AST-audited) exact-integer Smith Normal Form verification
for Frontier F104 (ARR-2026-1J4TWXRBZN9N3AT9):
  "Universal Integral Smith Normal Forms of Signed-Graph Laplacians:
   Double-Cover Odd-Part Splitting, Complete Clique- and Biclique-Frustrated Laws,
   and Exact Antiperiodic Chebyshev Prism Classifications"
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
    return floats, divs


def snf_diag(mat: list[list[int]]) -> list[int]:
    A = [row[:] for row in mat]
    m, n = len(A), len(A[0])
    r = 0
    while r < m and r < n:
        bi, bj, bv = -1, -1, None
        for i in range(r, m):
            for j in range(r, n):
                v = abs(A[i][j])
                if v > 0 and (bv is None or v < bv):
                    bv, bi, bj = v, i, j
        if bv is None:
            break
        A[r], A[bi] = A[bi], A[r]
        for row in A:
            row[r], row[bj] = row[bj], row[r]
        if A[r][r] < 0:
            A[r] = [-x for x in A[r]]
        changed = True
        while changed:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    A[i] = [A[i][j] - q * A[r][j] for j in range(n)]
                    if A[i][r] != 0:
                        A[r], A[i] = A[i], A[r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        changed = True
                        break
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        for i in range(m):
                            A[i][r], A[i][j] = A[i][j], A[i][r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        A[r] = [A[r][k] + A[i][k] for k in range(n)]
                        changed = True
                        break
                if changed:
                    break
        r += 1
    return [A[i][i] for i in range(min(m, n))]


def snf_of_diag_list(vals: list[int]) -> list[int]:
    n = len(vals)
    M = [[vals[i] if i == j else 0 for j in range(n)] for i in range(n)]
    return snf_diag(M)


def rle(d: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    for x in d:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def signed_laplacian(n: int, pos_edges: list[tuple[int, int]], neg_edges: list[tuple[int, int]]) -> list[list[int]]:
    L = [[0] * n for _ in range(n)]
    for u, v in pos_edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
    for u, v in neg_edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] += 1
        L[v][u] += 1
    return L


def double_cover_laplacian(n: int, pos_edges: list[tuple[int, int]], neg_edges: list[tuple[int, int]]) -> list[list[int]]:
    pos2: list[tuple[int, int]] = []
    for u, v in pos_edges:
        pos2.append((u, v))
        pos2.append((n + u, n + v))
    for u, v in neg_edges:
        pos2.append((u, n + v))
        pos2.append((n + u, v))
    return signed_laplacian(2 * n, pos2, [])


def odd_part(x: int) -> int:
    if x == 0:
        return 0
    while x % 2 == 0:
        x //= 2
    return x


def v2(x: int) -> int:
    if x == 0:
        return -1
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def matmul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def biclique_core(a: int, b: int, r: int, s: int) -> tuple[list[list[int]], list[int]]:
    sizes = [r, a - r, s, b - s]
    diags = [b, b, a, a]
    sgn = {
        (0, 2): 1, (2, 0): 1,
        (0, 3): -1, (3, 0): -1,
        (1, 2): -1, (2, 1): -1,
        (1, 3): -1, (3, 1): -1,
    }
    idx: list[tuple[int, int]] = []
    for p in range(4):
        idx.append((p, 1))
        if sizes[p] >= 2:
            idx.append((p, 2))
    K = len(idx)
    M = [[0] * K for _ in range(K)]
    for i, (p, t1) in enumerate(idx):
        for j, (q, t2) in enumerate(idx):
            if i == j:
                M[i][j] = diags[p]
            elif (p, q) in sgn and t2 == 1:
                M[i][j] = sgn[(p, q)] * (sizes[p] if t1 == 1 else 1)
    dec = (
        [b] * max(0, r - 2)
        + [b] * max(0, a - r - 2)
        + [a] * max(0, s - 2)
        + [a] * max(0, b - s - 2)
    )
    return M, dec


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Switching Invariance, Double-Cover Odd-Part Splitting,
    #          2-Adic Interlacing, Signed-Prism Contraction, & Unbalanced Unicyclic
    # =========================================================================
    s1_switch = 0
    s1_dc = 0
    s1_prism = 0
    s1_uni = 0

    test_signed_graphs: list[tuple[str, int, list[tuple[int, int]], list[tuple[int, int]]]] = [
        ("C_5^-", 5, [(0, 1), (1, 2), (2, 3), (3, 4)], [(4, 0)]),
        ("C_6^-", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [(5, 0)]),
        ("W_4 (1 rim neg)", 5, [(1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)], [(0, 1)]),
        ("W_5 (1 rim neg)", 6, [(1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (1, 5), (2, 5), (3, 5), (4, 5)], [(0, 1)]),
        ("K_5 neg K_2", 5, [(i, j) for i in range(5) for j in range(i + 1, 5) if (i, j) != (0, 1)], [(0, 1)]),
        ("K_6 neg K_3", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if not (i < 3 and j < 3)],
         [(0, 1), (0, 2), (1, 2)]),
        ("K_{3,3} neg K_{1,1}", 6, [(i, 3 + j) for i in range(3) for j in range(3) if (i, j) != (0, 0)], [(0, 3)]),
        ("K_{4,4} neg K_{2,2}", 8, [(i, 4 + j) for i in range(4) for j in range(4) if not (i < 2 and j < 2)],
         [(0, 4), (0, 5), (1, 4), (1, 5)]),
    ]

    for idx_g, (name, n, pos_e, neg_e) in enumerate(test_signed_graphs):
        L_sig = signed_laplacian(n, pos_e, neg_e)
        L_pos = signed_laplacian(n, pos_e + neg_e, [])
        snf_sig = snf_diag(L_sig)

        # 1a. Switching invariance
        theta = [1 if ((v + idx_g) % 2 == 0) else -1 for v in range(n)]
        pos_sw, neg_sw = [], []
        for u, v in pos_e:
            (pos_sw if theta[u] * theta[v] == 1 else neg_sw).append((u, v))
        for u, v in neg_e:
            (neg_sw if theta[u] * theta[v] == 1 else pos_sw).append((u, v))
        assert snf_diag(signed_laplacian(n, pos_sw, neg_sw)) == snf_sig
        s1_switch += 1

        # 1b. Double-cover odd-part splitting & exact 2-adic +-1 interlacing
        L_dc = double_cover_laplacian(n, pos_e, neg_e)
        snf_dc = snf_diag(L_dc)
        # Direct sum L(G) (+) L_sig(G)
        block_sum = [[0] * (2 * n) for _ in range(2 * n)]
        for i in range(n):
            for j in range(n):
                block_sum[i][j] = L_pos[i][j]
                block_sum[n + i][n + j] = L_sig[i][j]
        snf_sum = snf_diag(block_sum)
        assert [odd_part(x) for x in snf_dc] == [odd_part(x) for x in snf_sum], f"Odd part mismatch on {name}"
        for a_val, b_val in zip(snf_dc, snf_sum):
            if a_val == 0 or b_val == 0:
                assert a_val == 0 and b_val == 0
            else:
                assert abs(v2(a_val) - v2(b_val)) <= 1, f"2-adic bound violated on {name}"
        s1_dc += 1

        # 1c. Universal signed-prism contraction: L_{sig x +}(G x K_2) ~_Z I_n (+) L_sig(L_sig + 2 I_n)
        pos_p = pos_e + [(n + u, n + v) for u, v in pos_e] + [(v, n + v) for v in range(n)]
        neg_p = neg_e + [(n + u, n + v) for u, v in neg_e]
        L_prism = signed_laplacian(2 * n, pos_p, neg_p)
        L_plus2 = [[L_sig[i][j] + (2 if i == j else 0) for j in range(n)] for i in range(n)]
        prod_mat = matmul(L_sig, L_plus2)
        assert snf_diag(L_prism) == [1] * n + snf_diag(prod_mat), f"Prism contraction mismatch on {name}"
        s1_prism += 1

    # 1d. Unbalanced unicyclic parity dichotomy: odd cycle -> (1^{n-1}, 4), even cycle -> (1^{n-2}, 2, 2)
    unicyclic_cases = [
        (3, 3, [(0, 1), (1, 2)], [(2, 0)]),
        (4, 4, [(0, 1), (1, 2), (2, 3)], [(3, 0)]),
        (5, 5, [(0, 1), (1, 2), (2, 3), (3, 4)], [(4, 0)]),
        (6, 3, [(0, 1), (1, 2), (0, 3), (3, 4), (2, 5)], [(2, 0)]),
        (7, 4, [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (4, 6)], [(3, 0)]),
        (8, 5, [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (5, 6), (2, 7)], [(4, 0)]),
        (9, 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 6), (6, 7), (7, 8)], [(5, 0)]),
    ]
    for n, ell, pe, ne in unicyclic_cases:
        exp_u = ([1] * (n - 1) + [4]) if ell % 2 == 1 else ([1] * (n - 2) + [2, 2])
        assert snf_diag(signed_laplacian(n, pe, ne)) == exp_u
        s1_uni += 1

    # =========================================================================
    # SUITE 2: Theorem 3.1 & Corollary 3.2 — Clique-Frustrated (K_n, K_m^-)
    # =========================================================================
    s2_clique = 0
    for n in range(4, 11):
        all_e = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for m in range(2, n - 1):
            neg = [(i, j) for i, j in all_e if i < m and j < m]
            pos = [e for e in all_e if e not in set(neg)]
            full = snf_diag(signed_laplacian(n, pos, neg))
            delta = gcd(n, 2)
            h = gcd(2 * (m - 1), (n * (n - 2)) // delta)
            top = (2 * m * (m - 1) * n * (n - 2)) // (delta * h)
            core_diag = [1, delta, h, top]
            expected = snf_of_diag_list(core_diag + [n - 2] * (m - 2) + [n] * (n - m - 2))
            assert full == expected, f"Clique mismatch n={n}, m={m}: {full} vs {expected}"
            assert prod(full) == 2 * m * (m - 1) * ((n - 2) ** (m - 1)) * (n ** (n - m - 1))
            s2_clique += 1

    s2_single = 0
    for n in range(4, 13):
        all_e = [(i, j) for i in range(n) for j in range(i + 1, n)]
        full = snf_diag(signed_laplacian(n, all_e[1:], [all_e[0]]))
        if n % 2 == 1:
            exp = [1, 1, 1] + [n] * (n - 4) + [4 * (n - 2) * n]
        else:
            exp = [1, 2, 2] + [n] * (n - 4) + [(n - 2) * n]
        assert full == exp, f"Single-edge K_{n} mismatch: {full} vs {exp}"
        s2_single += 1

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Biclique-Frustrated (K_{a,b}, K_{r,s}^-)
    # =========================================================================
    s3_biclique = 0
    biclique_cases = [
        (3, 3, 1, 1), (3, 4, 1, 1), (3, 4, 1, 2), (4, 4, 1, 1),
        (4, 4, 1, 2), (4, 4, 2, 2), (4, 5, 1, 2), (4, 5, 2, 2),
        (4, 6, 2, 2), (5, 5, 2, 2), (5, 6, 2, 2), (5, 6, 2, 3),
        (5, 7, 2, 3), (6, 6, 2, 3), (6, 8, 2, 3), (7, 9, 3, 4),
    ]
    for a, b, r, s in biclique_cases:
        all_e = [(i, a + j) for i in range(a) for j in range(b)]
        neg = [(i, a + j) for i in range(r) for j in range(s)]
        pos = [e for e in all_e if e not in set(neg)]
        full = snf_diag(signed_laplacian(a + b, pos, neg))
        C, dec = biclique_core(a, b, r, s)
        exp = snf_of_diag_list(snf_diag(C) + dec)
        assert full == exp, f"Biclique mismatch {(a, b, r, s)}"
        assert prod(full) == 4 * r * s * (a - r) * (b - s) * (b ** (a - 2)) * (a ** (b - 2))
        s3_biclique += 1

    s3_single = 0
    for b in range(2, 9):
        all_e = [(i, 2 + j) for i in range(2) for j in range(b)]
        full = snf_diag(signed_laplacian(2 + b, all_e[1:], [all_e[0]]))
        assert full == [1, 1] + [2] * (b - 1) + [2 * (b - 1)]
        s3_single += 1
    for a, b in [
        (3, 3), (3, 4), (3, 5), (3, 6), (3, 7),
        (4, 4), (4, 5), (4, 6), (4, 7), (4, 8),
        (5, 5), (5, 6), (5, 7), (6, 6), (6, 7), (6, 8), (7, 7),
    ]:
        all_e = [(i, a + j) for i in range(a) for j in range(b)]
        full = snf_diag(signed_laplacian(a + b, all_e[1:], [all_e[0]]))
        g = gcd(a, b)
        if a % 2 == 1 and b % 2 == 1:
            core6 = [1, 1, 1, 1, g, (4 * a * b * (a - 1) * (b - 1)) // g]
        elif a % 2 == 0 and b % 2 == 0:
            core6 = [1, 1, 2, 2, g, (a * b * (a - 1) * (b - 1)) // g]
        else:
            core6 = [1, 1, 1, 2, 2 * g, (a * b * (a - 1) * (b - 1)) // g]
        exp = snf_of_diag_list(core6 + [b] * (a - 3) + [a] * (b - 3))
        assert full == exp, f"Single-edge K_{{{a},{b}}} mismatch: {full} vs {exp}"
        if a == b:
            if a % 2 == 1:
                assert full == [1, 1, 1, 1] + [a] * (2 * a - 5) + [4 * a * (a - 1) * (a - 1)]
            else:
                assert full == [1, 1, 2, 2] + [a] * (2 * a - 5) + [a * (a - 1) * (a - 1)]
        s3_single += 1

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Twisted Signed Prisms P_n^pm (Chebyshev-Pell Law)
    # =========================================================================
    cheb_c = [1, 2]
    cheb_b = [1, 3]
    for _ in range(35):
        cheb_c.append(4 * cheb_c[-1] - cheb_c[-2])
        cheb_b.append(4 * cheb_b[-1] - cheb_b[-2])

    Cp = [
        [1, 0, 0, 0],
        [1, 1, 0, 0],
        [0, 1, 0, -1],
        [0, 0, 1, 4],
    ]

    def expected_prism_core4(n: int) -> list[int]:
        if n % 2 == 1:
            r = (n - 1) // 2
            return [1, 1, cheb_b[r], 24 * cheb_b[r]]
        elif n % 4 == 0:
            r = n // 4
            return [2, 2, 2 * cheb_c[2 * r], 2 * cheb_c[2 * r]]
        else:
            r = (n - 2) // 4
            return [1, 1, 4 * cheb_c[2 * r + 1], 4 * cheb_c[2 * r + 1]]

    s4_full = 0
    for n in range(3, 13):
        top = [(i, (i + 1) % n) for i in range(n)]
        bot = [(n + i, n + (i + 1) % n) for i in range(n)]
        rungs = [(i, n + i) for i in range(n)]
        full = snf_diag(signed_laplacian(2 * n, top[1:] + bot[1:] + rungs, [top[0], bot[0]]))
        exp = [1] * (2 * n - 4) + expected_prism_core4(n)
        assert full == exp, f"Twisted prism P_{n} mismatch: {full} vs {exp}"
        s4_full += 1

    s4_comp = 0
    P_pow = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for n in range(1, 31):
        P_pow = matmul(P_pow, Cp)
        M4 = [[P_pow[i][j] + (1 if i == j else 0) for j in range(4)] for i in range(4)]
        assert snf_diag(M4) == expected_prism_core4(n), f"Companion C_p^{n}+I_4 mismatch"
        s4_comp += 1

    # =========================================================================
    # SUITE 5: Explicit Hardcoded Table 1 Lock (14 benchmark signed graphs)
    # =========================================================================
    def build_kn_km(n: int, m: int) -> list[list[int]]:
        all_e = [(i, j) for i in range(n) for j in range(i + 1, n)]
        neg = [(i, j) for i, j in all_e if i < m and j < m]
        pos = [e for e in all_e if e not in set(neg)]
        return signed_laplacian(n, pos, neg)

    def build_kab_krs(a: int, b: int, r: int, s: int) -> list[list[int]]:
        all_e = [(i, a + j) for i in range(a) for j in range(b)]
        neg = [(i, a + j) for i in range(r) for j in range(s)]
        pos = [e for e in all_e if e not in set(neg)]
        return signed_laplacian(a + b, pos, neg)

    def build_twisted_prism(n: int) -> list[list[int]]:
        top = [(i, (i + 1) % n) for i in range(n)]
        bot = [(n + i, n + (i + 1) % n) for i in range(n)]
        rungs = [(i, n + i) for i in range(n)]
        return signed_laplacian(2 * n, top[1:] + bot[1:] + rungs, [top[0], bot[0]])

    table1_specs = [
        ("(K_7, K_2^-)", 7, build_kn_km(7, 2), [[1, 3], [7, 3], [140, 1]]),
        ("(K_8, K_2^-)", 8, build_kn_km(8, 2), [[1, 1], [2, 2], [8, 4], [48, 1]]),
        ("(K_8, K_4^-)", 8, build_kn_km(8, 4), [[1, 1], [2, 3], [6, 1], [24, 2], [96, 1]]),
        ("(K_9, K_4^-)", 9, build_kn_km(9, 4), [[1, 4], [3, 1], [9, 1], [63, 2], [504, 1]]),
        ("(K_10, K_5^-)", 10, build_kn_km(10, 5), [[1, 1], [2, 4], [8, 1], [40, 3], [200, 1]]),
        ("(K_{4,4}, K_{1,1}^-)", 8, build_kab_krs(4, 4, 1, 1), [[1, 2], [2, 2], [4, 3], [36, 1]]),
        ("(K_{4,4}, K_{2,2}^-)", 8, build_kab_krs(4, 4, 2, 2), [[1, 2], [2, 2], [8, 4]]),
        ("(K_{5,5}, K_{1,1}^-)", 10, build_kab_krs(5, 5, 1, 1), [[1, 4], [5, 5], [320, 1]]),
        ("(K_{5,6}, K_{2,3}^-)", 11, build_kab_krs(5, 6, 2, 3), [[1, 6], [6, 1], [30, 3], [180, 1]]),
        ("Twisted Prism P_4^pm", 8, build_twisted_prism(4), [[1, 4], [2, 2], [14, 2]]),
        ("Twisted Prism P_5^pm", 10, build_twisted_prism(5), [[1, 8], [11, 1], [264, 1]]),
        ("Twisted Prism P_6^pm", 12, build_twisted_prism(6), [[1, 10], [104, 2]]),
        ("Twisted Prism P_7^pm", 14, build_twisted_prism(7), [[1, 12], [41, 1], [984, 1]]),
        ("Twisted Prism P_8^pm", 16, build_twisted_prism(8), [[1, 12], [2, 2], [194, 2]]),
    ]
    table1_rows = []
    for label, dim_exp, mat, snf_exp in table1_specs:
        assert len(mat) == dim_exp
        got = snf_diag(mat)
        got_rle = rle(got)
        assert got_rle == snf_exp, f"Table 1 mismatch {label}: {got_rle} vs {snf_exp}"
        table1_rows.append({
            "label": label,
            "dim": dim_exp,
            "snf_rle": got_rle,
            "det": str(prod(got)),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-1J4TWXRBZN9N3AT9",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_switching": s1_switch,
        "suite1_double_cover": s1_dc,
        "suite1_prism_contraction": s1_prism,
        "suite1_unicyclic": s1_uni,
        "suite2_clique_full": s2_clique,
        "suite2_single_edge": s2_single,
        "suite3_biclique_full": s3_biclique,
        "suite3_single_edge": s3_single,
        "suite4_prism_full": s4_full,
        "suite4_companion_30": s4_comp,
        "suite5_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f104_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    total = (
        s1_switch + s1_dc + s1_prism + s1_uni
        + s2_clique + s2_single
        + s3_biclique + s3_single
        + s4_full + s4_comp
        + len(table1_rows)
    )
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1={s1_switch}+{s1_dc}+{s1_prism}+{s1_uni} "
        f"| S2={s2_clique}+{s2_single} | S3={s3_biclique}+{s3_single} "
        f"| S4={s4_full}+{s4_comp} | S5_T1={len(table1_rows)} "
        f"| TOTAL={total} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
