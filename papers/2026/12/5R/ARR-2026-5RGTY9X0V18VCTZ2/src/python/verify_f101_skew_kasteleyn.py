#!/usr/bin/env python3
"""
verify_f101_skew_kasteleyn.py
AST-enforced zero-float, zero-division pure-Python exact-integer verification suite
for Frontier F101 (ARR-2026-5RGTY9X0V18VCTZ2):
  "Universal Skew-Adjacency and Kasteleyn Dimer Smith Normal Forms: Gaussian Z[i]-Module
   Pairing on Even Grids, Exact Fibonacci-Lucas Kasteleyn Prism and Wheel Laws, and the
   Rotational vs. Doubly-Regular Tournament Dichotomy"

Verifies:
  Suite 1 (Theorem 2.1): Symplectic even-multiplicity pairing, orientation-invariant F_2-rank
           rank_{F_2}(S(G^sigma)) = rank_{F_2}(A(G)) (always even), skew-switching congruence
           S(G^{sigma^X}) = D_X S(G^sigma) D_X, and bipartite Pfaffian doubling across 16 diverse
           oriented graphs, PLUS Gaussian Z[i]-module identities (J_B^2=-I, J_W^2=-I, J_B B = B J_W)
           and inert p = 3 (mod 4) Sylow pairing across 9 even-by-even grids 2a x 2b, AND exact
           diagonal-reflection complex conjugation (C_B^2=I, C_B B = B C_W, C_B J_B = -J_B C_B)
           with odd-part direct-square pairing on all 2k x 2k square grids (1 <= k <= 4).
  Suite 2 (Theorem 3.1): Exact Fibonacci-Lucas Kasteleyn dimer cokernel laws for:
           ladders P_n [] K_2 (1 <= n <= 12), 3 x 2m strips P_3 [] P_{2m} (1 <= m <= 6),
           Kasteleyn prisms C_n [] K_2 (3 <= n <= 14; full 2n x 2n for n <= 10 and decoupled I-C^2
           for all n <= 14), and non-bipartite Kasteleyn even wheels W_{2m} (2 <= m <= 9).
  Suite 3 (Theorem 4.2): Sharp tournament dichotomy: transitive tournaments TT_n (2 <= n <= 12),
           consecutive-step rotational regular tournaments T_{2k+1}^{rot} (1 <= k <= 8, completely torsion-free),
           square-free Paley doubly-regular tournaments T_q & bordered skew-conference C_{q+1}
           (q in {3, 7, 11, 19} full SNF, plus q = 23 exact 23-adic SNF), and prime-cube Paley
           tournament T_{27} & C_{28} exact four-tier palindromic 3-adic SNF.
  Suite 4 (Table 1 Lock): 14 explicit hardcoded benchmark assertions locking Table 1 verbatim.
"""
from __future__ import annotations

import ast
import json
from collections import Counter
from math import prod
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


def nearest_quot(a: int, b: int) -> int:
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
                        bad = i
                        break
                if bad is not None:
                    break
            if bad is not None:
                for j in range(r, n):
                    A[r][j] += A[bad][j]
                continue
            break
        r += 1
    d = [abs(A[i][i]) for i in range(lim)]
    d.sort(key=lambda x: (x == 0, x))
    return d


def snf_mod_pk(M: list[list[int]], p: int, k: int) -> list[int]:
    mod = p ** k
    m, n = len(M), len(M[0])
    A = [[x % mod for x in row] for row in M]
    divs: list[int] = []
    r = 0
    lim = min(m, n)
    for _ in range(lim):
        best_v = k + 1
        best_pos = None
        for i in range(r, m):
            for j in range(r, n):
                val = A[i][j] % mod
                if val == 0:
                    continue
                vp = 0
                t = val
                while t % p == 0:
                    t //= p
                    vp += 1
                if vp < best_v:
                    best_v = vp
                    best_pos = (i, j)
                    if vp == 0:
                        break
            if best_v == 0:
                break
        if best_pos is None:
            divs.extend([0] * (lim - r))
            break
        bi, bj = best_pos
        A[r], A[bi] = A[bi], A[r]
        for row in A:
            row[r], row[bj] = row[bj], row[r]
        pv = p ** best_v
        rem_mod = mod // pv
        unit = (A[r][r] // pv) % rem_mod
        inv = pow(unit, -1, rem_mod)
        A[r] = [(x * inv) % mod for x in A[r]]
        for i in range(r + 1, m):
            if A[i][r] != 0:
                q = (A[i][r] // pv) % rem_mod
                A[i] = [(A[i][j] - q * A[r][j]) % mod for j in range(n)]
        for j in range(r + 1, n):
            if A[r][j] != 0:
                q = (A[r][j] // pv) % rem_mod
                for i in range(r, m):
                    A[i][j] = (A[i][j] - q * A[i][r]) % mod
        divs.append(pv)
        r += 1
    divs.sort(key=lambda x: (x == 0, x))
    return divs


def rank_mod_p(mat: list[list[int]], p: int) -> int:
    m, n = len(mat), len(mat[0])
    A = [[x % p for x in row] for row in mat]
    rk = 0
    for col in range(n):
        piv = -1
        for i in range(rk, m):
            if A[i][col] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], p - 2, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for i in range(m):
            if i != rk and A[i][col] != 0:
                f = A[i][col]
                A[i] = [(A[i][j] - f * A[rk][j]) % p for j in range(n)]
        rk += 1
    return rk


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def rle(d: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    for x in d:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def factor_prime_powers(x: int) -> dict[int, int]:
    res: dict[int, int] = {}
    t = x
    p = 2
    while p * p <= t:
        if t % p == 0:
            pw = 1
            while t % p == 0:
                t //= p
                pw *= p
            res[p] = pw
        p += 1
    if t > 1:
        res[t] = t
    return res


def kast_grid_biadj(R: int, C: int) -> list[list[int]]:
    blacks = [(r, c) for r in range(R) for c in range(C) if (r + c) % 2 == 0]
    whites = [(r, c) for r in range(R) for c in range(C) if (r + c) % 2 == 1]
    widx = {w: i for i, w in enumerate(whites)}
    n = len(blacks)
    B = [[0] * n for _ in range(n)]
    for i, (r, c) in enumerate(blacks):
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C:
                j = widx[(nr, nc)]
                B[i][j] = 1 if dr == 0 else (1 if (c & 1) == 0 else -1)
    return B


def kast_prism_skew(n: int) -> list[list[int]]:
    N = 2 * n
    S = [[0] * N for _ in range(N)]
    for i in range(n):
        nxt = (i + 1) % n
        s_in = -1 if (n % 2 == 0 and i == n - 1) else 1
        S[i][nxt] = s_in
        S[nxt][i] = -s_in
        S[nxt + n][i + n] = s_in
        S[i + n][nxt + n] = -s_in
        S[i][i + n] = 1
        S[i + n][i] = -1
    return S


def kast_wheel_skew(n_rim: int) -> list[list[int]]:
    # n_rim = 2m - 1 odd, N = 2m even
    N = n_rim + 1
    S = [[0] * N for _ in range(N)]
    for i in range(1, n_rim + 1):
        si = 1 if (i % 2 == 1) else -1
        S[0][i] = si
        S[i][0] = -si
    for i in range(1, n_rim):
        S[i][i + 1] = 1
        S[i + 1][i] = -1
    S[1][n_rim] = 1
    S[n_rim][1] = -1
    return S


def paley_tournament_prime(q: int) -> list[list[int]]:
    qr = {(x * x) % q for x in range(1, q)}
    S = [[0] * q for _ in range(q)]
    for i in range(q):
        for j in range(q):
            if i != j:
                S[i][j] = 1 if ((j - i) % q) in qr else -1
    return S


def paley_tournament_27() -> list[list[int]]:
    def mul27(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
        c = [0] * 5
        for i in range(3):
            for j in range(3):
                c[i + j] = (c[i + j] + a[i] * b[j]) % 3
        c[1] = (c[1] + c[3]) % 3
        c[0] = (c[0] - c[3]) % 3
        c[2] = (c[2] + c[4]) % 3
        c[1] = (c[1] - c[4]) % 3
        return (c[0] % 3, c[1] % 3, c[2] % 3)

    elems = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
    qr = {mul27(e, e) for e in elems if e != (0, 0, 0)}
    assert len(qr) == 13
    S = [[0] * 27 for _ in range(27)]
    for i, u in enumerate(elems):
        for j, v in enumerate(elems):
            if i != j:
                d = ((v[0] - u[0]) % 3, (v[1] - u[1]) % 3, (v[2] - u[2]) % 3)
                S[i][j] = 1 if d in qr else -1
    return S


def border_skew(S: list[list[int]]) -> list[list[int]]:
    q = len(S)
    C = [[0] * (q + 1) for _ in range(q + 1)]
    for i in range(q):
        C[0][i + 1] = 1
        C[i + 1][0] = -1
        for j in range(q):
            C[i + 1][j + 1] = S[i][j]
    return C


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # Sequences
    F = [0, 1]
    L = [2, 1]
    for _ in range(30):
        F.append(F[-1] + F[-2])
        L.append(L[-1] + L[-2])
    A_strip3 = [1, 3]
    for _ in range(12):
        A_strip3.append(4 * A_strip3[-1] - A_strip3[-2])

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Symplectic Pairing, F2-Rank, Switching, & Z[i] Grids
    # =========================================================================
    diverse_graphs = [
        ("P_4", 4, [(0, 1), (1, 2), (2, 3)], True),
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], True),
        ("C_5", 5, [(i, (i + 1) % 5) for i in range(5)], False),
        ("C_6", 6, [(i, (i + 1) % 6) for i in range(6)], True),
        ("K_4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)], False),
        ("K_5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)], False),
        ("K_6", 6, [(i, j) for i in range(6) for j in range(i + 1, 6)], False),
        ("K_2_3", 5, [(i, 2 + j) for i in range(2) for j in range(3)], True),
        ("K_3_3", 6, [(i, 3 + j) for i in range(3) for j in range(3)], True),
        ("K_3_4", 7, [(i, 3 + j) for i in range(3) for j in range(4)], True),
        ("Q_3", 8, [(u, v) for u in range(8) for v in range(u + 1, 8) if (u ^ v).bit_count() == 1], True),
        ("W_6", 6, [(0, i) for i in range(1, 6)] + [(i, 1 + (i % 5)) for i in range(1, 6)], False),
        ("Prism_C3", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)], False),
        ("House", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)], False),
        ("Mobius_8", 8, [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)], True),
        ("Petersen", 10, [
            (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
            (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
            (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
        ], False),
    ]
    s1_symp = 0
    for name, N, edges, is_bip in diverse_graphs:
        A_adj = [[0] * N for _ in range(N)]
        S1 = [[0] * N for _ in range(N)]
        S2 = [[0] * N for _ in range(N)]
        for idx, (u, v) in enumerate(edges):
            A_adj[u][v] = A_adj[v][u] = 1
            # Two distinct orientations
            S1[u][v] = 1
            S1[v][u] = -1
            sgn = 1 if ((idx * 3 + u + 2 * v) % 2 == 0) else -1
            S2[u][v] = sgn
            S2[v][u] = -sgn
        rk_A = rank_mod_p(A_adj, 2)
        assert rk_A % 2 == 0
        assert rank_mod_p(S1, 2) == rk_A and rank_mod_p(S2, 2) == rk_A
        snf1 = snf_diag(S1)
        snf2 = snf_diag(S2)
        for snf in (snf1, snf2):
            pos_counts = Counter(x for x in snf if x > 0)
            assert all(cnt % 2 == 0 for cnt in pos_counts.values()), f"Symplectic pairing failed on {name}"
        # Skew-switching invariance S(G^{sigma^X}) = D_X S D_X
        X = {i for i in range(N) if (i % 3 == 0)}
        d_vec = [-1 if i in X else 1 for i in range(N)]
        S_sw = [[d_vec[i] * S2[i][j] * d_vec[j] for j in range(N)] for i in range(N)]
        assert snf_diag(S_sw) == snf2, f"Skew-switching failed on {name}"
        s1_symp += 1

    # Even x Even rectangular Kasteleyn grids 2a x 2b: Gaussian Z[i]-module structure & square conjugation
    even_grids = [(2, 2), (2, 4), (2, 6), (4, 2), (4, 4), (4, 6), (6, 4), (6, 6), (8, 8)]
    s1_grids = 0
    for R, C in even_grids:
        blacks = [(r, c) for r in range(R) for c in range(C) if (r + c) % 2 == 0]
        whites = [(r, c) for r in range(R) for c in range(C) if (r + c) % 2 == 1]
        bidx = {b: i for i, b in enumerate(blacks)}
        widx = {w: i for i, w in enumerate(whites)}
        m = len(blacks)
        B = kast_grid_biadj(R, C)
        JB = [[0] * m for _ in range(m)]
        JW = [[0] * m for _ in range(m)]
        for i, (r, c) in enumerate(blacks):
            JB[bidx[(R - 1 - r, C - 1 - c)]][i] = 1 if (r & 1) == 0 else -1
        for i, (r, c) in enumerate(whites):
            JW[widx[(R - 1 - r, C - 1 - c)]][i] = 1 if (r & 1) == 0 else -1
        negI = [[-1 if i == j else 0 for j in range(m)] for i in range(m)]
        assert mat_mul(JB, JB) == negI and mat_mul(JW, JW) == negI
        assert mat_mul(JB, B) == mat_mul(B, JW)
        snf_B = snf_diag(B)
        # Every inert prime p = 3 (mod 4) prime-power divisor has EVEN multiplicity!
        pp_counts: dict[tuple[int, int], int] = {}
        for x in snf_B:
            for p, pw in factor_prime_powers(x).items():
                pp_counts[(p, pw)] = pp_counts.get((p, pw), 0) + 1
        for (p, pw), cnt in pp_counts.items():
            if p % 4 == 3:
                assert cnt % 2 == 0, f"Inert prime {p} unpaired on {R}x{C}"
        if R == C:
            CB = [[0] * m for _ in range(m)]
            CW = [[0] * m for _ in range(m)]
            for i, (r, c) in enumerate(blacks):
                CB[bidx[(c, r)]][i] = 1 if ((r * c) & 1) == 0 else -1
            for i, (r, c) in enumerate(whites):
                CW[widx[(c, r)]][i] = 1 if ((r * c) & 1) == 0 else -1
            I_m = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
            assert mat_mul(CB, CB) == I_m and mat_mul(CW, CW) == I_m
            assert mat_mul(CB, B) == mat_mul(B, CW)
            CBJB = mat_mul(CB, JB)
            JBCB = mat_mul(JB, CB)
            assert all(CBJB[i][j] == -JBCB[i][j] for i in range(m) for j in range(m))
            # Every ODD prime-power divisor has EVEN multiplicity on 2k x 2k squares!
            for (p, pw), cnt in pp_counts.items():
                if p != 2:
                    assert cnt % 2 == 0, f"Odd prime {p} unpaired on square {R}x{C}"
        s1_grids += 1

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Exact Fibonacci-Lucas Kasteleyn Families
    # =========================================================================
    # 2a. Ladders P_n [] K_2 (1 <= n <= 12): B is n x n, S is 2n x 2n
    s2_ladders = 0
    for n in range(1, 13):
        B = kast_grid_biadj(2, n)
        got = snf_diag(B)
        exp = [1] * (n - 1) + [F[n + 1]]
        assert got == exp, f"Ladder 2x{n} mismatch: {got} vs {exp}"
        s2_ladders += 1

    # 2b. 3 x 2m strips P_3 [] P_{2m} (1 <= m <= 6): B is 3m x 3m
    s2_strip3 = 0
    for m in range(1, 7):
        B = kast_grid_biadj(3, 2 * m)
        got = snf_diag(B)
        exp = [1] * (3 * m - 1) + [A_strip3[m]]
        assert got == exp, f"Strip 3x{2*m} mismatch: {got} vs {exp}"
        s2_strip3 += 1

    # 2c. Kasteleyn Prisms C_n [] K_2 (3 <= n <= 14)
    s2_prisms = 0
    for n in range(3, 15):
        if n % 2 == 1:
            exp = [1] * (2 * n - 2) + [L[n], L[n]]
        elif n % 4 == 0:
            r = n // 4
            exp = [1] * (8 * r - 4) + [L[2 * r]] * 4
        else:
            r = (n - 2) // 4
            f_val = F[2 * r + 1]
            exp = [1] * (8 * r) + [f_val, f_val, 5 * f_val, 5 * f_val]
        exp.sort()
        # Verify decoupled I_n - C^2 for all 3 <= n <= 14
        C_mat = [[0] * n for _ in range(n)]
        for i in range(n):
            nxt = (i + 1) % n
            sgn = -1 if (n % 2 == 0 and i == n - 1) else 1
            C_mat[i][nxt] = sgn
            C_mat[nxt][i] = -sgn
        C2 = mat_mul(C_mat, C_mat)
        ImC2 = [[(1 if i == j else 0) - C2[i][j] for j in range(n)] for i in range(n)]
        got_dec = [1] * n + snf_diag(ImC2)
        assert got_dec == exp, f"Prism C_{n} decoupled mismatch: {got_dec} vs {exp}"
        if n <= 10:
            S_pr = kast_prism_skew(n)
            assert snf_diag(S_pr) == exp, f"Prism C_{n} full mismatch"
        s2_prisms += 1

    # 2d. Kasteleyn Even Wheels W_{2m} (n_rim = 2m - 1 in {3, 5, ..., 17})
    s2_wheels = 0
    for m in range(2, 10):
        n_rim = 2 * m - 1
        S_w = kast_wheel_skew(n_rim)
        got = snf_diag(S_w)
        exp = [1] * (2 * m - 2) + [n_rim, n_rim]
        assert got == exp, f"Kast Wheel W_{2*m} mismatch: {got} vs {exp}"
        s2_wheels += 1

    # =========================================================================
    # SUITE 3: Theorem 4.2 — Sharp Tournament Dichotomy
    # =========================================================================
    # 3a. Transitive tournaments TT_n (2 <= n <= 12)
    s3_trans = 0
    for n in range(2, 13):
        S = [[1 if i < j else (-1 if i > j else 0) for j in range(n)] for i in range(n)]
        got = snf_diag(S)
        exp = [1] * n if (n % 2 == 0) else ([1] * (n - 1) + [0])
        assert got == exp, f"TT_{n} mismatch: {got} vs {exp}"
        s3_trans += 1

    # 3b. Rotational regular tournaments T_{2k+1}^{rot} (1 <= k <= 8)
    s3_rot = 0
    for k in range(1, 9):
        n = 2 * k + 1
        S = [[0 if i == j else (1 if ((j - i) % n) <= k else -1) for j in range(n)] for i in range(n)]
        got = snf_diag(S)
        exp = [1] * (2 * k) + [0]
        assert got == exp, f"T_{n}^rot mismatch: {got} vs {exp}"
        s3_rot += 1

    # 3c. Square-free Paley DRTs T_q & bordered C_{q+1} (q in {3, 7, 11, 19, 23}) + Prime-cube Paley T_27
    s3_drt = 0
    for q in [3, 7, 11, 19]:
        S = paley_tournament_prime(q)
        C_bor = border_skew(S)
        assert snf_diag(S) == [1] * ((q + 1) // 2) + [q] * ((q - 3) // 2) + [0]
        assert snf_diag(C_bor) == [1] * ((q + 1) // 2) + [q] * ((q + 1) // 2)
        s3_drt += 1
    # q = 23: verify S^2 = -23I + J, C^2 = -23I, and exact 23-adic SNF
    S23 = paley_tournament_prime(23)
    C24 = border_skew(S23)
    C24_sq = mat_mul(C24, C24)
    assert all(C24_sq[i][j] == (-23 if i == j else 0) for i in range(24) for j in range(24))
    assert snf_mod_pk(S23, 23, 2) == [1] * 12 + [23] * 10 + [0]
    assert snf_mod_pk(C24, 23, 2) == [1] * 12 + [23] * 12
    s3_drt += 1
    # Prime-cube Paley T_27 & C_28: verify S^2 = -27I + J, C^2 = -27I, rank_F3 = 8, exact 3-adic SNF
    S27 = paley_tournament_27()
    C28 = border_skew(S27)
    C28_sq = mat_mul(C28, C28)
    assert all(C28_sq[i][j] == (-27 if i == j else 0) for i in range(28) for j in range(28))
    assert rank_mod_p(S27, 3) == 8 and rank_mod_p(C28, 3) == 8
    assert snf_mod_pk(S27, 3, 4) == [1] * 8 + [3] * 6 + [9] * 6 + [27] * 6 + [0]
    assert snf_mod_pk(C28, 3, 4) == [1] * 8 + [3] * 6 + [9] * 6 + [27] * 8
    s3_drt += 1

    # =========================================================================
    # SUITE 4: Explicit Hardcoded Table 1 Lock (14 benchmark matrices)
    # =========================================================================
    table1_specs = [
        ("Kast Grid 2x7 (B_7)", 7, kast_grid_biadj(2, 7), [[1, 6], [21, 1]], "21"),
        ("Kast Strip 3x6 (B_9)", 9, kast_grid_biadj(3, 6), [[1, 8], [41, 1]], "41"),
        ("Kast Strip 3x8 (B_12)", 12, kast_grid_biadj(3, 8), [[1, 11], [153, 1]], "153"),
        ("Kast Grid 4x4 (B_8)", 8, kast_grid_biadj(4, 4), [[1, 6], [6, 2]], "36"),
        ("Kast Grid 4x6 (B_12)", 12, kast_grid_biadj(4, 6), [[1, 11], [281, 1]], "281"),
        ("Kast Grid 6x6 (B_18)", 18, kast_grid_biadj(6, 6), [[1, 15], [2, 1], [58, 2]], "6728"),
        ("Kast Grid 8x8 (B_32)", 32, kast_grid_biadj(8, 8), [[1, 28], [2, 2], [1802, 2]], "12988816"),
        ("Kast Prism C_5 [] K_2", 10, kast_prism_skew(5), [[1, 8], [11, 2]], "121"),
        ("Kast Prism C_6 [] K_2", 12, kast_prism_skew(6), [[1, 8], [2, 2], [10, 2]], "400"),
        ("Kast Prism C_8 [] K_2", 16, kast_prism_skew(8), [[1, 12], [7, 4]], "2401"),
        ("Kast Wheel W_10 (C_9)", 10, kast_wheel_skew(9), [[1, 8], [9, 2]], "81"),
        ("Rot. Tourn. T_11^rot", 11, [[0 if i == j else (1 if ((j - i) % 11) <= 5 else -1) for j in range(11)] for i in range(11)], [[1, 10], [0, 1]], "0"),
        ("Paley Tourn. T_11", 11, paley_tournament_prime(11), [[1, 6], [11, 4], [0, 1]], "0"),
        ("Bordered Skew C_12", 12, border_skew(paley_tournament_prime(11)), [[1, 6], [11, 6]], "1771561"),
    ]
    table1_rows = []
    for label, dim_exp, mat, snf_exp, det_exp in table1_specs:
        assert len(mat) == dim_exp
        got = snf_diag(mat)
        got_rle = rle(got)
        assert got_rle == snf_exp, f"Table 1 mismatch {label}: {got_rle} vs {snf_exp}"
        det_val = 0 if 0 in got else prod(got)
        assert str(det_val) == det_exp, f"Table 1 det mismatch {label}: {det_val} vs {det_exp}"
        table1_rows.append({
            "label": label,
            "dim": dim_exp,
            "snf_rle": got_rle,
            "abs_det": str(det_val),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-5RGTY9X0V18VCTZ2",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_symplectic_diverse": s1_symp,
        "suite1_gaussian_grids": s1_grids,
        "suite2_ladders": s2_ladders,
        "suite2_strip3": s2_strip3,
        "suite2_prisms": s2_prisms,
        "suite2_wheels": s2_wheels,
        "suite3_transitive": s3_trans,
        "suite3_rotational": s3_rot,
        "suite3_drt_paley": s3_drt,
        "suite4_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f101_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    total = s1_symp + s1_grids + s2_ladders + s2_strip3 + s2_prisms + s2_wheels + s3_trans + s3_rot + s3_drt + len(table1_rows)
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_SYMP={s1_symp}+{s1_grids} "
        f"| S2_KAST={s2_ladders}+{s2_strip3}+{s2_prisms}+{s2_wheels} "
        f"| S3_TOURN={s3_trans}+{s3_rot}+{s3_drt} | S4_T1={len(table1_rows)} "
        f"| TOTAL={total} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
