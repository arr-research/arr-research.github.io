#!/usr/bin/env python3
"""
verify_f98_seidel_matrix.py
AST-enforced zero-float, zero-division pure-Python exact-integer verification suite
for Frontier F98 (ARR-2026-7X0PMES86C9BRRB1):
  "Universal Seidel Matrix Smith Normal Forms: Switching Congruence Invariance,
   Universal F_2-Parity Dichotomy, Complete Multipartite and Conference-Graph
   Laws, and Exact O_{Q(sqrt(-15))} Cycle and Wheel Classifications"

Verifies:
  Suite 1 (Theorem 2.1): Seidel switching unimodular congruence S(G^X) = D_X S(G) D_X,
           complement invariance S(G_bar) = -S(G), universal F_2-parity dichotomy
           (even N => all s_i odd & nonsingular; odd N => s_1..s_{N-1} odd, s_N even/0,
           nullity in {0, 1}), and cone-switching equivalence S(K_1 + G) ~= S(K_1 u G)
           across 28 diverse graphs (14 even-order, 14 odd-order).
  Suite 2 (Theorem 3.1): Complete multipartite Seidel arrowhead compression
           1 (+) S(K_{m_1,...,m_n}) ~_Z I_{N-n} (+) B_{n+1}(m_1,...,m_n) across 43 unique
           tuples, including complete graphs K_n (3 <= n <= 10), complete bipartite K_{a,b},
           uniform Turan K_{m^n} (2 <= n <= 5, 2 <= m <= 4), and irregular multipartite graphs.
  Suite 3 (Theorem 4.1): Square-free conference graphs Paley(q) (q in {5, 13, 17}) and
           bordered symmetric C-matrices S(Paley(q) u K_1), plus prime-square contrast
           Paley(9), Paley(25) and bordered C_10, C_26.
  Suite 4 (Theorem 5.1): Exact O_{Q(sqrt(-15))} Lucas laws for ALL cycles C_n (4 <= n <= 40,
           including singular C_5 and the p=7 gcd spike at C_40) and ALL wheels W_{n+1}
           (3 <= n <= 24), checking the unimodular equivalence
           S(W_{n+1}) ~_Z [[0, 1^T], [1, -(I_n + 2 A(C_n))]] directly against dense S(W_{n+1})
           for 3 <= n <= 16 and on the reduced matrix through n = 24.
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
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
    return floats, divs


def seidel_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    S = [[0 if i == j else 1 for j in range(n)] for i in range(n)]
    for u, v in edges:
        if u != v:
            S[u][v] = -1
            S[v][u] = -1
    return S


def det_bareiss(mat: list[list[int]]) -> int:
    n = len(mat)
    if n == 0:
        return 1
    A = [row[:] for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n):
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
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev_pivot
            A[i][k] = 0
        prev_pivot = piv
    return sign * A[n - 1][n - 1]


def nearest_quot(a: int, b: int) -> int:
    # Exact integer nearest-quotient without float or '/' (b > 0)
    q, rem = divmod(a, b)
    if 2 * rem > b:
        q += 1
    return q


def snf_diag(mat: list[list[int]]) -> list[int]:
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [row[:] for row in mat]
    r = 0
    lim = min(m, n)
    while r < lim:
        best_val = None
        best_pos = None
        for i in range(r, m):
            for j in range(r, n):
                v = abs(A[i][j])
                if v != 0 and (best_val is None or v < best_val):
                    best_val = v
                    best_pos = (i, j)
                    if v == 1:
                        break
            if best_val == 1:
                break
        if best_pos is None:
            break
        bi, bj = best_pos
        if bi != r:
            A[r], A[bi] = A[bi], A[r]
        if bj != r:
            for row in A:
                row[r], row[bj] = row[bj], row[r]
        if A[r][r] < 0:
            for j in range(r, n):
                A[r][j] = -A[r][j]

        while True:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = nearest_quot(A[i][r], piv)
                    for j in range(r, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][r] != 0:
                        if abs(A[i][r]) < piv:
                            A[r], A[i] = A[i], A[r]
                            if A[r][r] < 0:
                                for j in range(r, n):
                                    A[r][j] = -A[r][j]
                            piv = A[r][r]
                        changed = True
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = nearest_quot(A[r][j], piv)
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        if abs(A[r][j]) < piv:
                            for i in range(m):
                                A[i][r], A[i][j] = A[i][j], A[i][r]
                            if A[r][r] < 0:
                                for jj in range(r, n):
                                    A[r][jj] = -A[r][jj]
                            piv = A[r][r]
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
            break
        r += 1

    diag = [abs(A[i][i]) for i in range(lim)]
    diag.sort(key=lambda x: (x == 0, x))
    return diag


def rank_mod_p(mat: list[list[int]], p: int) -> int:
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [[x % p for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(n)]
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


def strip_factor(val: int, p: int) -> int:
    if val == 0:
        return 0
    while val % p == 0:
        val //= p
    return val


def quad15_y(m: int) -> int:
    if m == 0:
        return 0
    if m == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, m + 1):
        a, b = b, -b - 4 * a
    return b


def quad15_z(k: int) -> int:
    return quad15_y(k + 1) + 2 * quad15_y(k)


def paley_prime_edges(q: int) -> list[tuple[int, int]]:
    qr = {(x * x) % q for x in range(1, q)}
    return [(i, j) for i in range(q) for j in range(i + 1, q) if (j - i) % q in qr]


def paley_p2_edges(p: int, nonres: int) -> list[tuple[int, int]]:
    # GF(p^2) = F_p[w]/(w^2 - nonres)
    elems = [(a, b) for a in range(p) for b in range(p)]

    def mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        return ((x[0] * y[0] + nonres * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    qr = set()
    for e in elems:
        if e != (0, 0):
            qr.add(mul(e, e))
    n = p * p
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            diff = ((elems[j][0] - elems[i][0]) % p, (elems[j][1] - elems[i][1]) % p)
            if diff in qr:
                edges.append((i, j))
    return edges


def switch_edges(n: int, edges: list[tuple[int, int]], subset: set[int]) -> list[tuple[int, int]]:
    eset = {(min(u, v), max(u, v)) for u, v in edges}
    out = []
    for u in range(n):
        for v in range(u + 1, n):
            in_e = (u, v) in eset
            cross = (u in subset) != (v in subset)
            if in_e != cross:
                out.append((u, v))
    return out


def complement_edges(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    eset = {(min(u, v), max(u, v)) for u, v in edges}
    return [(u, v) for u in range(n) for v in range(u + 1, n) if (u, v) not in eset]


def build_diverse_graphs() -> list[tuple[str, int, list[tuple[int, int]]]]:
    gs: list[tuple[str, int, list[tuple[int, int]]]] = []
    # Even-order graphs (14)
    gs.append(("K_2", 2, [(0, 1)]))
    gs.append(("E_4", 4, []))
    gs.append(("P_4", 4, [(0, 1), (1, 2), (2, 3)]))
    gs.append(("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]))
    gs.append(("K_4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]))
    gs.append(("Diamond", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]))
    gs.append(("C_6", 6, [(i, (i + 1) % 6) for i in range(6)]))
    gs.append(("K_3_3", 6, [(i, 3 + j) for i in range(3) for j in range(3)]))
    gs.append(("Prism_C3", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]))
    gs.append(("W_6", 6, [(0, i) for i in range(1, 6)] + [(i, 1 + (i % 5)) for i in range(1, 6)]))
    gs.append(("Q_3", 8, [(u, v) for u in range(8) for v in range(u + 1, 8) if (u ^ v).bit_count() == 1]))
    gs.append(("C_8", 8, [(i, (i + 1) % 8) for i in range(8)]))
    gs.append(("Petersen", 10, [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]))
    gs.append(("K_2_2_2_2", 8, [(i, j) for i in range(8) for j in range(i + 1, 8) if i // 2 != j // 2]))
    # Odd-order graphs (14)
    gs.append(("P_3", 3, [(0, 1), (1, 2)]))
    gs.append(("C_3", 3, [(0, 1), (1, 2), (2, 0)]))
    gs.append(("P_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)]))
    gs.append(("C_5", 5, [(i, (i + 1) % 5) for i in range(5)]))
    gs.append(("House", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]))
    gs.append(("K_5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]))
    gs.append(("W_5", 5, [(0, i) for i in range(1, 5)] + [(1, 2), (2, 3), (3, 4), (4, 1)]))
    gs.append(("C_7", 7, [(i, (i + 1) % 7) for i in range(7)]))
    gs.append(("W_7", 7, [(0, i) for i in range(1, 7)] + [(i, 1 + (i % 6)) for i in range(1, 7)]))
    gs.append(("K_2_2_3", 7, [(i, j) for i in range(7) for j in range(i + 1, 7) if (i < 2 and j >= 2) or (2 <= i < 4 and j >= 4)]))
    gs.append(("C_9", 9, [(i, (i + 1) % 9) for i in range(9)]))
    gs.append(("Paley_9", 9, paley_p2_edges(3, 2)))
    gs.append(("K_3_3_3", 9, [(i, j) for i in range(9) for j in range(i + 1, 9) if i // 3 != j // 3]))
    gs.append(("C_11", 11, [(i, (i + 1) % 11) for i in range(11)]))
    return gs


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Switching congruence, complement, F2-parity, cone
    # =========================================================================
    s1_count = 0
    even_count = 0
    odd_count = 0
    for name, n, edges in build_diverse_graphs():
        S = seidel_matrix(n, edges)
        snf_S = snf_diag(S)
        det_S = det_bareiss(S)
        # Switching congruence check at subset X = {i : i % 2 == 0}
        subset = {i for i in range(n) if i % 2 == 0}
        S_sw = seidel_matrix(n, switch_edges(n, edges, subset))
        assert snf_diag(S_sw) == snf_S, f"Switching SNF failed for {name}"
        # Explicit D_X S D_X == S_sw check
        for i in range(n):
            si = -1 if i in subset else 1
            for j in range(n):
                sj = -1 if j in subset else 1
                assert S_sw[i][j] == si * S[i][j] * sj
        # Complement invariance S(G_bar) = -S(G)
        S_comp = seidel_matrix(n, complement_edges(n, edges))
        assert snf_diag(S_comp) == snf_S
        # Universal F_2-parity dichotomy
        if n % 2 == 0:
            even_count += 1
            assert abs(det_S) % 2 == 1, f"Even-N det not odd for {name}"
            assert all(x % 2 == 1 for x in snf_S), f"Even-N SNF has even entry for {name}"
        else:
            odd_count += 1
            assert all(x % 2 == 1 for x in snf_S[:-1]), f"Odd-N s_1..s_(N-1) not all odd for {name}"
            assert snf_S[-1] % 2 == 0, f"Odd-N s_N not even/0 for {name}"
            assert snf_S.count(0) <= 1, f"Odd-N nullity > 1 for {name}"
        # Cone-switching equivalence S(K_1 + G) ~= S(K_1 u G)
        cone_edges = [(0, i + 1) for i in range(n)] + [(u + 1, v + 1) for u, v in edges]
        isol_edges = [(u + 1, v + 1) for u, v in edges]
        assert snf_diag(seidel_matrix(n + 1, cone_edges)) == snf_diag(seidel_matrix(n + 1, isol_edges))
        s1_count += 1

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Complete multipartite arrowhead & Uniform Turan
    # =========================================================================
    mp_tuples: list[list[int]] = []
    for n in range(3, 11):
        mp_tuples.append([1] * n)
    for n in [2, 3, 4, 5]:
        for m in [2, 3, 4]:
            mp_tuples.append([m] * n)
    for a in range(1, 5):
        for b in range(a, 5):
            mp_tuples.append([a, b])
    for extra in [
        [1, 2, 3], [2, 3, 4], [1, 1, 2, 3], [1, 2, 2, 3], [2, 2, 3, 3],
        [1, 2, 3, 4], [2, 2, 3, 4], [1, 1, 1, 4], [2, 3, 5], [1, 1, 2, 2, 3],
        [1, 3, 3], [2, 2, 4], [1, 2, 4], [3, 3, 4], [1, 1, 3, 3], [2, 4, 4],
    ]:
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
        edges = [(i, j) for i in range(N) for j in range(i + 1, N) if blk[i] != blk[j]]
        S = seidel_matrix(N, edges)
        got_S = snf_diag(S)
        # Arrowhead core B_{n+1}(m_1, ..., m_n)
        B = [[0] * (n + 1) for _ in range(n + 1)]
        B[0][0] = 1
        for u, m in enumerate(parts):
            B[0][u + 1] = 1
            B[u + 1][0] = m
            B[u + 1][u + 1] = 2 * m - 1
        snf_aug = sorted([1] * (N - n) + snf_diag(B), key=lambda x: (x == 0, x))
        assert snf_aug == [1] + got_S, f"Arrowhead core B mismatch for {parts}"
        # Complete bipartite K_{a,b} switches to E_N
        if n == 2:
            assert got_S == [1] * (N - 1) + [N - 1]
        # Uniform Turan K_{m^n}
        if len(set(parts)) == 1:
            m = parts[0]
            exp = [1] * (n * m - n + 1) + [2 * m - 1] * (n - 2) + [(2 * m - 1) * ((n - 2) * m + 1)]
            exp.sort(key=lambda x: (x == 0, x))
            assert got_S == exp, f"Uniform Turan K_{{{m}^{n}}} mismatch"
        s2_mp += 1

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Square-Free Conference Graphs & Bordered C-Matrices
    # =========================================================================
    s3_conf = 0
    for q in [5, 13, 17]:
        edges = paley_prime_edges(q)
        S = seidel_matrix(q, edges)
        # Verify S^2 = q*I - J and S*1 = 0
        for i in range(q):
            assert sum(S[i]) == 0
            for j in range(q):
                dot = sum(S[i][t] * S[t][j] for t in range(q))
                assert dot == (q - 1 if i == j else -1)
        assert snf_diag(S) == [1] * ((q + 1) // 2) + [q] * ((q - 3) // 2) + [0]
        # Bordered symmetric conference matrix S(G u K_1)
        S_bor = seidel_matrix(q + 1, edges)
        assert snf_diag(S_bor) == [1] * ((q + 1) // 2) + [q] * ((q + 1) // 2)
        s3_conf += 1

    # Prime-square contrast: Paley(9) via full exact SNF, and Paley(25) via exact
    # conference identities S^2 = 25*I - J, S_bor^2 = 25*I and exact F_5-rank = 9
    # (which uniquely determine SNF_Z by Theorem 4.1(i),(iii)).
    edges9 = paley_p2_edges(3, 2)
    S9 = seidel_matrix(9, edges9)
    S9_bor = seidel_matrix(10, edges9)
    assert snf_diag(S9) == [1] * 4 + [3] * 2 + [9] * 2 + [0]
    assert snf_diag(S9_bor) == [1] * 4 + [3] * 2 + [9] * 4
    s3_conf += 1

    edges25 = paley_p2_edges(5, 2)
    S25 = seidel_matrix(25, edges25)
    S25_bor = seidel_matrix(26, edges25)
    for i in range(25):
        assert sum(S25[i]) == 0
        for j in range(25):
            assert sum(S25[i][t] * S25[t][j] for t in range(25)) == (24 if i == j else -1)
    for i in range(26):
        for j in range(26):
            assert sum(S25_bor[i][t] * S25_bor[t][j] for t in range(26)) == (25 if i == j else 0)
    assert rank_mod_p(S25, 5) == 9
    assert rank_mod_p(S25_bor, 5) == 9
    s3_conf += 1

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Exact O_{Q(sqrt(-15))} Cycle & Wheel Laws
    # =========================================================================
    s4_cycles = 0
    for n in range(4, 41):
        # Put the border row/col at index n (last) so pivoting starts on the sparse
        # tridiagonal block I_n + 2 A(C_n) rather than immediately densifying via J_n.
        aug = [[0] * (n + 1) for _ in range(n + 1)]
        aug[n][n] = 1
        for i in range(n):
            aug[n][i] = 1
            aug[i][n] = 1
            aug[i][i] = 1
            nxt = (i + 1) % n
            aug[i][nxt] = 2
            aug[nxt][i] = 2
        got_aug = snf_diag(aug)
        assert got_aug[0] == 1
        got = got_aug[1:]
        if n <= 20:
            edges = [(i, (i + 1) % n) for i in range(n)]
            assert snf_diag(seidel_matrix(n, edges)) == got
        if n % 2 == 1:
            k = (n - 1) // 2
            zk = abs(quad15_z(k))
            if n == 5:
                exp = [1] * (n - 2) + [5, 0]
            else:
                h = gcd(strip_factor(abs(n - 5), 5), zk)
                exp = [1] * (n - 3) + [h, zk, (abs(n - 5) * zk) // h]
        else:
            m = n // 2
            ym = abs(quad15_y(m))
            g3 = gcd(3, abs(n - 5))
            h = gcd(strip_factor(abs(n - 5), 5), ym)
            exp = [1] * (n - 3) + [h, g3 * ym, (3 * abs(n - 5) * ym) // (g3 * h)]
        exp.sort(key=lambda x: (x == 0, x))
        assert got == exp, f"Cycle C_{n} mismatch: got {got} vs exp {exp}"
        s4_cycles += 1

    s4_wheels = 0
    for n in range(3, 25):
        # Direct verification of congruence S(W_{n+1}) ~= [[0, 1^T], [1, -(I_n + 2 A(C_n))]]
        C_cong = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            C_cong[0][i] = 1
            C_cong[i][0] = 1
            C_cong[i][i] = -1
        for i in range(n):
            u, v = i + 1, ((i + 1) % n) + 1
            C_cong[u][v] = -2
            C_cong[v][u] = -2
        got = snf_diag(C_cong)
        if n <= 16:
            edges = [(0, i + 1) for i in range(n)] + [(i + 1, ((i + 1) % n) + 1) for i in range(n)]
            assert snf_diag(seidel_matrix(n + 1, edges)) == got, f"Wheel congruence failed for W_{n+1}"
        if n % 2 == 1:
            k = (n - 1) // 2
            zk = abs(quad15_z(k))
            dn = gcd(n, zk)
            exp = [1] * (n - 2) + [dn, zk, (n * zk) // dn]
        else:
            m = n // 2
            ym = abs(quad15_y(m))
            dn = gcd(n, ym)
            exp = [1] * (n - 2) + [dn, ym, (3 * n * ym) // dn]
        exp.sort(key=lambda x: (x == 0, x))
        assert got == exp, f"Wheel W_{n+1} mismatch: got {got} vs exp {exp}"
        s4_wheels += 1

    # =========================================================================
    # SUITE 5: Explicit Hardcoded Table 1 Lock (14 rows)
    # =========================================================================
    table1_specs = [
        ("K_{2,2,2}", "mp", [2, 2, 2], 6, [[1, 4], [3, 1], [9, 1]]),
        ("K_{3,3,3}", "mp", [3, 3, 3], 9, [[1, 7], [5, 1], [20, 1]]),
        ("K_{3,3,3,3}", "mp", [3, 3, 3, 3], 12, [[1, 9], [5, 2], [35, 1]]),
        ("K_{2,3,4}", "mp", [2, 3, 4], 9, [[1, 8], [88, 1]]),
        ("Paley(5) = C_5", "paley", 5, 5, [[1, 3], [5, 1], [0, 1]]),
        ("Paley(13)", "paley", 13, 13, [[1, 7], [13, 5], [0, 1]]),
        ("Paley(13) u K_1", "paley_bor", 13, 14, [[1, 7], [13, 7]]),
        ("Paley(9)", "paley9", 9, 9, [[1, 4], [3, 2], [9, 2], [0, 1]]),
        ("C_8", "cycle", 8, 8, [[1, 6], [21, 2]]),
        ("C_9", "cycle", 9, 9, [[1, 7], [19, 1], [76, 1]]),
        ("C_10", "cycle", 10, 10, [[1, 8], [5, 1], [75, 1]]),
        ("C_40 (p=7 spike)", "cycle", 40, 40, [[1, 37], [7, 1], [510265, 1], [7653975, 1]]),
        ("W_6 = K_1 + C_5", "wheel", 5, 6, [[1, 3], [5, 3]]),
        ("W_13 = K_1 + C_12", "wheel", 12, 13, [[1, 10], [3, 1], [33, 1], [396, 1]]),
    ]
    table1_rows = []
    for label, kind, param, N_exp, snf_exp in table1_specs:
        if kind == "mp":
            parts = param
            blk = []
            for idx, m in enumerate(parts):
                blk.extend([idx] * m)
            N = sum(parts)
            edges = [(i, j) for i in range(N) for j in range(i + 1, N) if blk[i] != blk[j]]
        elif kind == "paley":
            N = param
            edges = paley_prime_edges(N)
        elif kind == "paley_bor":
            N = param + 1
            edges = paley_prime_edges(param)
        elif kind == "paley9":
            N = 9
            edges = paley_p2_edges(3, 2)
        elif kind == "cycle":
            N = param
            aug = [[0] * (N + 1) for _ in range(N + 1)]
            aug[N][N] = 1
            for i in range(N):
                aug[N][i] = 1
                aug[i][N] = 1
                aug[i][i] = 1
                nxt = (i + 1) % N
                aug[i][nxt] = 2
                aug[nxt][i] = 2
            got = snf_diag(aug)[1:]
            assert N == N_exp
            got_rle = rle(got)
            assert got_rle == snf_exp, f"Table 1 mismatch {label}: {got_rle} vs {snf_exp}"
            det_val = 0 if 0 in got else prod(got)
            table1_rows.append({
                "label": label,
                "N": N,
                "snf_rle": got_rle,
                "abs_det_S": str(det_val),
            })
            continue
        elif kind == "wheel":
            n = param
            N = n + 1
            edges = [(0, i + 1) for i in range(n)] + [(i + 1, ((i + 1) % n) + 1) for i in range(n)]
        else:
            raise ValueError(kind)
        assert N == N_exp
        S = seidel_matrix(N, edges)
        got = snf_diag(S)
        got_rle = rle(got)
        assert got_rle == snf_exp, f"Table 1 mismatch {label}: {got_rle} vs {snf_exp}"
        det_val = 0 if 0 in got else prod(got)
        table1_rows.append({
            "label": label,
            "N": N,
            "snf_rle": got_rle,
            "abs_det_S": str(det_val),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-7X0PMES86C9BRRB1",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_switching_parity": s1_count,
        "suite1_even_order": even_count,
        "suite1_odd_order": odd_count,
        "suite2_multipartite_turan": s2_mp,
        "suite3_conference_paley": s3_conf,
        "suite4_cycles_4_to_40": s4_cycles,
        "suite4_wheels_3_to_24": s4_wheels,
        "suite5_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f98_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    total_checks = s1_count + s2_mp + s3_conf + s4_cycles + s4_wheels + len(table1_rows)
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_SW={s1_count} | S2_MP={s2_mp} "
        f"| S3_CONF={s3_conf} | S4_CYC={s4_cycles} | S4_WHL={s4_wheels} "
        f"| S5_T1={len(table1_rows)} | TOTAL={total_checks} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
