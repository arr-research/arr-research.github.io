"""Zero-float exact-integer verification suite for Frontier F84 (ARR-2026-771SF3VWNH8WSTV9).

Certifies Theorems 2.3, 3.1, and 4.1 (resolving both Open Problems 1 and 2 of F83):
  Suite 1 (Lemma 2.2, Theorem 2.3 & Corollary 2.4 — F83 Open Problem 2):
    Universal odd-k nonsingular width-(2g - 1) 2-elementary torsion pyramids across
    odd k in {5, 7, 9, 11, 13, 15}, 1 <= q <= 20, v_2(q + 1) <= v_2(k - 1), g >= 2:
    - Exact dual orbit-weight identity c^- + c^+ = 2 and universal oddness of w^-, w^+;
    - Exact entrywise (g + 1) x (g + 1) templates S_q(k, +-d) (including full row 0 of
      S_q(k, 0) and S_q(k, -d) via exact alpha_0 and shift (1 - c^+)(q + 1));
    - Exact SNF_{!=1}(M_full^{uni}(qk + 1 + delta, k)) = [2^{(g - 2) - |delta|}, 2*|Lambda_sgn(|delta|)|]
      for |delta| <= g - 2 and [|Lambda_sgn(g - 1)|] (omitting 1) at |delta| = g - 1.
  Suite 2 (Theorem 3.1 — F83 Open Problem 1a): Complete 40-residue closed-form SNF of D(P_n^5):
    - Hard-coded printed single +-1 constant 4 x 4 minor witnesses for all 20 generic residues;
    - Hard-coded printed GL_4(Z) U_4, V_4 and exact entrywise B_r(0) for r in {6, 9, 23, 26};
    - Direct self-contained Schur reduction checks for all 9 terminal pyramid residues r = 32..40;
    - Exact closed-form SNF verification across all 40 residues for t = 0..5 (240 cases).
  Suite 3 (Theorem 4.1 — F83 Open Problem 1b): Complete 30-residue closed-form SNF of D(P_n^6):
    - Hard-coded printed GL_6(Z) alignment U_Delta, V_Delta to diag(0, 0, 0, 0, 1, 5);
    - Hard-coded printed single +-1 constant 5 x 5 minor witnesses for all 14 generic residues;
    - Hard-coded printed GL_4(Z) U_4, V_4 and exact entrywise C_r(0) for r in {5, 10, 15};
    - Direct self-contained Schur reductions for all 9 TP (r = 21..29) and 4 DS (r in {1,7,13,19});
    - Exact closed-form SNF verification across all 30 residues for t = 0..5 (180 cases).
  Suite 4 (Direct Full-Matrix Ground-Truth Cross-Checks):
    Direct n x n integer SNF of D(P_n^5) for ALL n = 2..46 (full period 40 + overlap),
    direct n x n integer SNF of D(P_n^6) for ALL n = 2..36 (full period 30 + overlap),
    and direct n x n cross-checks of Theorem 2.3 for k = 7 and k = 9.

Strictly zero floating-point literals and zero true-division operators (self-audited via ast).
"""
from __future__ import annotations

import ast
import json
import math
from itertools import combinations
from pathlib import Path
from typing import Dict, List, Tuple


def ast_audit_self() -> Tuple[int, int]:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    divs = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Div))
    return floats, divs


def ceil_div(a: int, k: int) -> int:
    return (a + k - 1) // k if a > 0 else 0


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def D_full(n: int, k: int) -> List[List[int]]:
    return [[ceil_div(abs(i - j), k) for j in range(n)] for i in range(n)]


def u_vec(s: int, k: int) -> List[int]:
    h = k - 1
    r = s % k
    if r == 0:
        return [1] * h + [-1]
    v = [0] * k
    v[h - r] = -1
    return v


def v_vec(s: int, k: int) -> List[int]:
    h = k - 1
    q, rem = divmod(s, h)
    v = [0] * k
    v[h - 1 - rem] = 1 if (q % 2 == 0) else -1
    v[h] = 1 if (q % 2 == 0) else 0
    return v


def M_full_uni(N: int, k: int) -> List[List[int]]:
    h = k - 1
    M = [[1 if (i == j and i < h) else 0 for j in range(k)] for i in range(k)]
    for s in range(N):
        u = u_vec(s, k)
        v = v_vec(s, k)
        for i in range(k):
            ui = u[i]
            if ui != 0:
                row = M[i]
                for j in range(k):
                    row[j] += ui * v[j]
    return M


def matmul(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    r, c, p = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(p)) for j in range(c)] for i in range(r)]


def det_exact(A: List[List[int]]) -> int:
    n = len(A)
    if n == 0:
        return 1
    if n == 1:
        return A[0][0]
    M = [row[:] for row in A]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = None
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    sw = i
                    break
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        piv = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * piv - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = piv
    return sign * M[n - 1][n - 1]


def snf_nonunit(A: List[List[int]]) -> List[int]:
    m = len(A)
    if m == 0:
        return []
    n = len(A[0])
    M = [row[:] for row in A]
    k = 0
    diag: List[int] = []
    while k < m and k < n:
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(M[i][j])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            diag.extend([0] * (min(m, n) - k))
            break
        _, bi, bj = best
        M[k], M[bi] = M[bi], M[k]
        for i in range(m):
            M[i][k], M[i][bj] = M[i][bj], M[i][k]
        if M[k][k] < 0:
            M[k] = [-x for x in M[k]]
        changed = True
        while changed:
            changed = False
            piv = M[k][k]
            for i in range(k + 1, m):
                if M[i][k] != 0:
                    q = M[i][k] // piv
                    for j in range(k, n):
                        M[i][j] -= q * M[k][j]
                    if M[i][k] != 0:
                        M[k], M[i] = M[i], M[k]
                        if M[k][k] < 0:
                            M[k] = [-x for x in M[k]]
                        piv = M[k][k]
                        changed = True
                        break
            if changed:
                continue
            for j in range(k + 1, n):
                if M[k][j] != 0:
                    q = M[k][j] // piv
                    for i in range(k, m):
                        M[i][j] -= q * M[i][k]
                    if M[k][j] != 0:
                        for i in range(m):
                            M[i][k], M[i][j] = M[i][j], M[i][k]
                        if M[k][k] < 0:
                            M[k] = [-x for x in M[k]]
                        piv = M[k][k]
                        changed = True
                        break
            if changed:
                continue
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if M[i][j] % piv != 0:
                        for c in range(k, n):
                            M[k][c] += M[i][c]
                        changed = True
                        break
                if changed:
                    break
        diag.append(M[k][k])
        k += 1
    return [x for x in diag if x != 1]


def snf_with_uv(A: List[List[int]]) -> Tuple[List[List[int]], List[List[int]], List[List[int]]]:
    m, n = len(A), len(A[0])
    M = [row[:] for row in A]
    U = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    V = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    k = 0
    while k < m and k < n:
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(M[i][j])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            break
        _, bi, bj = best
        M[k], M[bi] = M[bi], M[k]
        U[k], U[bi] = U[bi], U[k]
        for i in range(m):
            M[i][k], M[i][bj] = M[i][bj], M[i][k]
        for i in range(n):
            V[i][k], V[i][bj] = V[i][bj], V[i][k]
        if M[k][k] < 0:
            M[k] = [-x for x in M[k]]
            U[k] = [-x for x in U[k]]
        changed = True
        while changed:
            changed = False
            piv = M[k][k]
            for i in range(k + 1, m):
                if M[i][k] != 0:
                    q = M[i][k] // piv
                    for j in range(n):
                        M[i][j] -= q * M[k][j]
                    for j in range(m):
                        U[i][j] -= q * U[k][j]
                    if M[i][k] != 0:
                        M[k], M[i] = M[i], M[k]
                        U[k], U[i] = U[i], U[k]
                        if M[k][k] < 0:
                            M[k] = [-x for x in M[k]]
                            U[k] = [-x for x in U[k]]
                        piv = M[k][k]
                        changed = True
                        break
            if changed:
                continue
            for j in range(k + 1, n):
                if M[k][j] != 0:
                    q = M[k][j] // piv
                    for i in range(m):
                        M[i][j] -= q * M[i][k]
                    for i in range(n):
                        V[i][j] -= q * V[i][k]
                    if M[k][j] != 0:
                        for i in range(m):
                            M[i][k], M[i][j] = M[i][j], M[i][k]
                        for i in range(n):
                            V[i][k], V[i][j] = V[i][j], V[i][k]
                        if M[k][k] < 0:
                            M[k] = [-x for x in M[k]]
                            U[k] = [-x for x in U[k]]
                        piv = M[k][k]
                        changed = True
                        break
            if changed:
                continue
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if M[i][j] % piv != 0:
                        for c in range(n):
                            M[k][c] += M[i][c]
                        for c in range(m):
                            U[k][c] += U[i][c]
                        changed = True
                        break
                if changed:
                    break
        k += 1
    return M, U, V


def direct_orbit_collapse(k: int, q: int, delta: int) -> List[List[int]]:
    h = k - 1
    g = math.gcd(q + 1, h)
    d0 = h // g
    A = M_full_uni(q * k + 1 + delta, k)
    for a in range(h):
        for j in range(k):
            A[a][j] += A[h][j]
    for j in range(k):
        A[h][j] += A[h - 1][j]
    for i in range(h - 1, 0, -1):
        for j in range(k):
            A[i][j] += A[i - 1][j]
    reps = list(range(g)) if delta <= 0 else [0] + list(range(h - g + 1, h))
    keep = reps + [h]
    for r in range(g):
        chain = [(reps[r] - t * (q + 1)) % h for t in range(d0)]
        for t in range(1, d0):
            v = chain[t]
            for row_idx in keep:
                c = A[row_idx][v]
                if c != 0:
                    for j in range(k):
                        A[row_idx][j] -= c * A[v][j]
    return [[A[i][j] for j in keep] for i in keep]


def orbit_weight(k: int, q: int, v0: int) -> int:
    h = k - 1
    g = math.gcd(q + 1, h)
    d0 = h // g
    a0, r0 = divmod(q + 1, h)
    chain = [(v0 - t * (q + 1)) % h for t in range(d0)]
    taus = [1]
    for t in range(d0 - 1):
        vi = chain[t]
        w = a0 if vi >= r0 else a0 + 1
        sig = 1 if ((q + 1 - w) % 2 == 0) else -1
        taus.append(taus[-1] * sig)
    return sum(taus)


# Complete 40-residue table for D(P_n^5): r -> (prefix_2s, slope_b, const_a, zeros)
# SNF_{!=1}(D(P_{40t + r + 1}^5)) = prefix_2s + [b*t + a (if > 1)] + [0]*zeros
K5_TABLE: Dict[int, Tuple[List[int], int, int, int]] = {
    1: ([], 8, 1, 0),
    2: ([], 12, 2, 0),
    3: ([], 16, 3, 0),
    4: ([], 20, 4, 0),
    5: ([], 24, 5, 0),
    6: ([], 16, 4, 0),
    7: ([], 8, 3, 0),
    8: ([], 4, 2, 0),
    9: ([], 4, 2, 1),
    10: ([], 4, 2, 0),
    11: ([], 8, 3, 0),
    12: ([], 20, 8, 0),
    13: ([], 32, 13, 0),
    14: ([], 48, 20, 0),
    15: ([2], 32, 14, 0),
    16: ([2, 2], 16, 8, 0),
    17: ([2], 32, 18, 0),
    18: ([], 48, 28, 0),
    19: ([], 32, 19, 0),
    20: ([], 20, 12, 0),
    21: ([], 8, 5, 0),
    22: ([], 4, 2, 0),
    23: ([], 4, 2, 1),
    24: ([], 4, 2, 0),
    25: ([], 8, 5, 0),
    26: ([], 16, 12, 0),
    27: ([], 24, 19, 0),
    28: ([], 20, 16, 0),
    29: ([], 16, 13, 0),
    30: ([], 12, 10, 0),
    31: ([], 8, 7, 0),
    32: ([], 4, 4, 0),
    33: ([], 4, 4, 1),
    34: ([], 4, 4, 2),
    35: ([], 4, 4, 3),
    36: ([], 4, 4, 4),
    37: ([], 4, 4, 3),
    38: ([], 4, 4, 2),
    39: ([], 4, 4, 1),
    40: ([], 4, 4, 0),
}


# Complete 30-residue table for D(P_n^6): r -> (kind, params, zeros)
# kind == "2lin": (b1, a1, b2, a2) -> [b1*t + a1, b2*t + a2] (omitting 1s) + [0]*zeros
# kind == "1quad": (c2, c1, c0) -> [c2*t^2 + c1*t + c0] (omitting 1, keeping 0) + [0]*zeros
K6_TABLE: Dict[int, Tuple[str, Tuple[int, ...], int]] = {
    1: ("2lin", (5, 1, 5, 1), 0),
    2: ("1quad", (35, 17, 2), 0),
    3: ("1quad", (40, 22, 3), 0),
    4: ("1quad", (45, 27, 4), 0),
    5: ("2lin", (3, 1, 15, 5), 0),
    6: ("1quad", (45, 33, 6), 0),
    7: ("2lin", (5, 2, 5, 2), 0),
    8: ("1quad", (5, 7, 2), 0),
    9: ("1quad", (0, 2, 1), 0),
    10: ("1quad", (0, 2, 1), 1),
    11: ("1quad", (0, 2, 1), 0),
    12: ("1quad", (5, 3, 0), 0),
    13: ("2lin", (5, 3, 5, 3), 0),
    14: ("1quad", (45, 57, 18), 0),
    15: ("2lin", (3, 2, 15, 10), 0),
    16: ("1quad", (45, 63, 22), 0),
    17: ("1quad", (40, 58, 21), 0),
    18: ("1quad", (35, 53, 20), 0),
    19: ("2lin", (5, 4, 5, 4), 0),
    20: ("1quad", (15, 27, 12), 0),
    21: ("2lin", (1, 1, 5, 5), 0),
    22: ("2lin", (1, 1, 5, 5), 1),
    23: ("2lin", (1, 1, 5, 5), 2),
    24: ("2lin", (1, 1, 5, 5), 3),
    25: ("2lin", (1, 1, 5, 5), 4),
    26: ("2lin", (1, 1, 5, 5), 3),
    27: ("2lin", (1, 1, 5, 5), 2),
    28: ("2lin", (1, 1, 5, 5), 1),
    29: ("2lin", (1, 1, 5, 5), 0),
    30: ("1quad", (15, 33, 18), 0),
}


def expected_k5(r: int, t: int) -> List[int]:
    pref, b, a, zs = K5_TABLE[r]
    val = b * t + a
    return pref + ([val] if val > 1 else []) + [0] * zs


def expected_k6(r: int, t: int) -> List[int]:
    kind, params, zs = K6_TABLE[r]
    if kind == "2lin":
        b1, a1, b2, a2 = params
        d1, d2 = b1 * t + a1, b2 * t + a2
        return ([d1] if d1 > 1 else []) + ([d2] if d2 > 1 else []) + [0] * zs
    c2, c1, c0 = params
    val = c2 * t * t + c1 * t + c0
    if val == 0:
        return [0] * (zs + 1)
    if val == 1:
        return [0] * zs
    return [val] + [0] * zs


def run_suite1_odd_2torsion_pyramids() -> Dict[str, object]:
    dual_checks = 0
    template_checks = 0
    snf_checks = 0
    for k in (5, 7, 9, 11, 13, 15):
        h = k - 1
        v2h = v2(h)
        for q in range(1, 21):
            g = math.gcd(q + 1, h)
            if v2(q + 1) > v2h or g < 2:
                continue
            cm = orbit_weight(k, q, 1)
            cp = orbit_weight(k, q, h - g + 1)
            assert cm + cp == 2, f"Dual weight fail k={k}, q={q}: {cm} + {cp} != 2"
            wm = 1 - cm * (q + 1)
            wp = 1 - cp * (q + 1)
            assert wm % 2 == 1 and wp % 2 == 1
            dual_checks += 1
            up = -1 - cm * (q + 1)
            um = 1 - cp * (q + 1)
            rhs0 = (cp - 1) * (q + 1) + 1 + wm * ((g - 1) % 2)
            assert rhs0 % 2 == 0
            alpha0 = rhs0 // 2
            exp_r0_0 = [1] + [1 if r % 2 == 1 else -1 for r in range(1, g)] + [alpha0]
            N0 = q * k + 1
            for d in range(0, g):
                # Positive wing +d (and d = 0 row-0 full check)
                Sp = direct_orbit_collapse(k, q, d)
                if d == 0:
                    assert Sp[0] == exp_r0_0
                    template_checks += 1
                else:
                    assert Sp[0][0] == 1
                    for r in range(1, g - d):
                        assert Sp[r] == [2 if j == r else 0 for j in range(g)] + [wp]
                    assert Sp[g - d] == [1 if j == g - d else 0 for j in range(g)] + [-(q + 1)]
                    for r in range(g - d + 1, g):
                        assert Sp[r] == [-1 if j == r - 1 else (1 if j == r else 0) for j in range(g)] + [up]
                    assert Sp[g] == [-1 if j == g - 1 else 0 for j in range(g)] + [up]
                    template_checks += 1
                lam_p = abs((1 + cm * d) * (q + 1) + d)
                exp_p = [2] * (g - 2 - d) + [2 * lam_p] if d <= g - 2 else ([lam_p] if lam_p > 1 else [])
                assert snf_nonunit(M_full_uni(N0 + d, k)) == exp_p
                assert snf_nonunit(Sp) == exp_p
                snf_checks += 1

                if d == 0:
                    continue
                # Negative wing -d (including full entrywise row 0!)
                Sm = direct_orbit_collapse(k, q, -d)
                exp_r0_m = exp_r0_0[:] if d == 1 else (
                    [1, 0] + [1 if r % 2 == 1 else -1 for r in range(2, g)] + [alpha0 + (1 - cp) * (q + 1)]
                )
                assert Sm[0] == exp_r0_m
                assert Sm[g] == [-1] + [0] * (g - 1) + [-cp * (q + 1)]
                for r in range(1, d - 1):
                    assert Sm[r] == [1 if j == r else (-1 if j == r + 1 else 0) for j in range(g)] + [um]
                if d >= 2:
                    assert Sm[d - 1] == [1 if j == d - 1 else 0 for j in range(g)] + [1 - (q + 1)]
                for r in range(d, g):
                    assert Sm[r] == [2 if j == r else 0 for j in range(g)] + [wm]
                template_checks += 1
                lam_m = abs((1 + cp * d) * (q + 1) - d)
                exp_m = [2] * (g - 2 - d) + [2 * lam_m] if d <= g - 2 else ([lam_m] if lam_m > 1 else [])
                assert snf_nonunit(M_full_uni(N0 - d, k)) == exp_m
                assert snf_nonunit(Sm) == exp_m
                snf_checks += 1

    return {
        "suite": "Suite 1: Universal Width-(2g - 1) Odd-k 2-Torsion Pyramids (Lemma 2.2, Theorem 2.3 & Corollary 2.4)",
        "dual_weight_identities_passed": dual_checks,
        "entrywise_template_checks_passed": template_checks,
        "snf_cases_passed": snf_checks,
        "all_passed": True,
    }


# Hard-coded printed Appendix B witnesses for k = 5:
K5_MINOR_WITNESSES: Dict[int, Tuple[Tuple[int, ...], Tuple[int, ...], int]] = {
    1: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    2: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    3: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    4: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    5: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    7: ((0, 1, 2, 3), (1, 2, 3, 4), -1),
    8: ((0, 1, 2, 3), (0, 1, 2, 3), 1),
    10: ((0, 1, 2, 3), (0, 1, 2, 3), -1),
    11: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    12: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    20: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    21: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    22: ((0, 1, 2, 3), (0, 1, 2, 3), -1),
    24: ((0, 1, 2, 3), (0, 1, 2, 3), 1),
    25: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    27: ((0, 1, 3, 4), (0, 1, 2, 3), 1),
    28: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    29: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    30: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
    31: ((0, 1, 2, 3), (0, 1, 2, 4), 1),
}

K5_SPECIAL_UV: Dict[int, Tuple[List[List[int]], List[List[int]], List[List[int]]]] = {
    6: (
        [[1, 0, 0, 0], [1, 1, 0, 0], [-1, -1, -1, 0], [1, 1, 1, -1]],
        [[1, 0, 1, 0], [0, 1, 2, 1], [0, 0, 1, 2], [0, 0, 0, 1]],
        [[1, 0, 0, 0, 1], [0, 1, 0, 0, 1], [0, 0, 2, 0, -1], [0, 0, 0, 2, 1], [0, 0, 1, 1, -1]],
    ),
    9: (
        [[1, 0, 0, 0], [1, 1, 0, 0], [0, -1, -1, 0], [-1, -1, 0, 1]],
        [[1, 0, 1, -1], [0, 1, 2, 0], [0, 0, 1, 1], [0, 0, 0, 1]],
        [[1, 0, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 1, 0, 1], [0, 0, 0, 0, 0], [0, 0, 1, 0, -1]],
    ),
    23: (
        [[-1, 0, 0, 0], [0, 0, 1, 0], [-2, 1, 3, 0], [0, -1, -1, 1]],
        [[1, 2, 0, -1], [0, 1, 1, -1], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, -1], [0, 0, 0, 0, 0], [1, 1, 0, 0, -2]],
    ),
    26: (
        [[-1, 0, 0, 0], [1, -1, 0, 0], [-1, 1, 1, 0], [-1, -1, 1, 1]],
        [[1, 2, 3, -2], [0, 1, 2, -1], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 2, 0, 1], [0, 0, 0, 2, 1], [1, 1, 1, -1, -3]],
    ),
}


def run_suite2_k5_40_residues() -> Dict[str, object]:
    const_certs = 0
    special_certs = 0
    tp_certs = 0
    snf_checks = 0
    for r in range(1, 41):
        M0 = M_full_uni(r, 5)
        if 32 <= r <= 40:
            D4, U4, V4 = snf_with_uv([row[:4] for row in M0[:4]])
            assert abs(det_exact(U4)) == 1 and abs(det_exact(V4)) == 1
            U5 = [U4[i] + [0] for i in range(4)] + [[0] * 4 + [1]]
            V5 = [V4[i] + [0] for i in range(4)] + [[0] * 4 + [1]]
            B0 = matmul(matmul(U5, M0), V5)
            d = abs(r - 36)
            assert [D4[i][i] for i in range(4)] == [1] * d + [0] * (4 - d)
            assert all(B0[i][4] == 0 for i in range(d, 4))
            assert all(B0[4][j] == 0 for j in range(d, 4))
            assert B0[4][4] - sum(B0[4][i] * B0[i][4] for i in range(d)) == -4
            tp_certs += 1
        elif r in K5_MINOR_WITNESSES:
            rs, cs, exp_d = K5_MINOR_WITNESSES[r]
            assert not (4 in rs and 4 in cs)
            assert det_exact([[M0[i][j] for j in cs] for i in rs]) == exp_d and abs(exp_d) == 1
            const_certs += 1
        elif r in K5_SPECIAL_UV:
            U4, V4, exp_B0 = K5_SPECIAL_UV[r]
            assert abs(det_exact(U4)) == 1 and abs(det_exact(V4)) == 1
            U5 = [U4[i] + [0] for i in range(4)] + [[0] * 4 + [1]]
            V5 = [V4[i] + [0] for i in range(4)] + [[0] * 4 + [1]]
            assert matmul(matmul(U5, M0), V5) == exp_B0
            special_certs += 1
        for t in range(6):
            assert snf_nonunit(M_full_uni(r + 40 * t, 5)) == expected_k5(r, t), f"k=5 fail r={r}, t={t}"
            snf_checks += 1
    return {
        "suite": "Suite 2: Complete 40-Residue Closed-Form SNF of D(P_n^5) (Theorem 3.1)",
        "constant_minor_gcd1_certificates": const_certs,
        "special_residue_GL5_certificates": special_certs,
        "terminal_pyramid_GL5_certificates": tp_certs,
        "residue_snf_cases_passed": snf_checks,
        "all_passed": True,
    }


# Hard-coded printed Eq. (18) and Appendix B witnesses for k = 6:
K6_UD = [
    [-1, 0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [-1, 0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0],
    [-3, 0, 0, 0, 0, -1],
]
K6_VD = [
    [0, 0, 0, 1, 0, 0],
    [1, -1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 1, 2],
]

K6_MINOR_WITNESSES: Dict[int, Tuple[Tuple[int, ...], Tuple[int, ...], int]] = {
    2: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    3: ((0, 1, 2, 3, 5), (0, 1, 2, 3, 4), 1),
    4: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    6: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    8: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    9: ((0, 1, 2, 3, 5), (0, 1, 2, 3, 4), 1),
    11: ((0, 1, 2, 3, 5), (0, 1, 2, 3, 4), -1),
    12: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    14: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    16: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    17: ((0, 1, 2, 3, 5), (0, 1, 2, 3, 4), -1),
    18: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    20: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
    30: ((0, 1, 2, 3, 4), (0, 1, 2, 3, 5), -1),
}

K6_SPECIAL_UV: Dict[int, Tuple[List[List[int]], List[List[int]], List[List[int]]]] = {
    5: (
        [[1, 0, 0, 0], [1, -1, 0, 0], [-1, 0, -1, 0], [0, 1, 0, 1]],
        [[0, 1, 2, 2], [1, 0, 2, 1], [0, 0, 0, 1], [0, 0, 1, 0]],
        [
            [1, 0, 0, 0, -1, -3],
            [0, 1, 0, 0, -1, -3],
            [0, 0, 3, 0, 2, 5],
            [0, 0, 0, 3, 0, 1],
            [0, 0, 1, 1, 1, 2],
            [0, 0, -3, -2, -2, -4],
        ],
    ),
    10: (
        [[1, 0, 0, 0], [1, 0, 1, 0], [1, 1, 0, 0], [1, 0, -1, 1]],
        [[0, 1, 2, 2], [1, 0, 2, 1], [0, 0, 1, 0], [0, 0, 0, 1]],
        [
            [1, 0, 0, 0, -1, -3],
            [0, 1, 0, 0, -2, -5],
            [0, 0, 0, 0, -1, -2],
            [0, 0, 0, 0, 0, 0],
            [-1, 0, 0, 0, 1, 2],
            [2, 0, -1, -1, -2, -4],
        ],
    ),
    15: (
        [[-1, 0, 0, 0], [0, -1, 0, 0], [2, 3, -1, 0], [2, 1, -1, 1]],
        [[0, 0, 0, 1], [0, 1, 2, -1], [0, 0, 1, -1], [1, 2, 2, 0]],
        [
            [1, 0, 0, 0, 0, 1],
            [0, 1, 0, 0, 0, -1],
            [0, 0, 3, 0, 1, 4],
            [0, 0, 0, 3, 1, 3],
            [1, 0, 0, 1, 1, 2],
            [-3, -1, -1, -2, -1, -2],
        ],
    ),
}

K6_DS_SCHUR: Dict[int, List[List[int]]] = {
    1: [[5, 2, 5], [2, 1, 2], [-5, -2, -4]],
    7: [[5, 2, 5], [-1, 0, -1], [5, 2, 7]],
    13: [[5, 2, 5], [1, 1, 1], [-5, -2, -2]],
    19: [[5, 2, 5], [-2, 0, -2], [5, 2, 9]],
}


def run_suite3_k6_30_residues() -> Dict[str, object]:
    Delta6 = [[M_full_uni(31, 6)[i][j] - M_full_uni(1, 6)[i][j] for j in range(6)] for i in range(6)]
    assert abs(det_exact(K6_UD)) == 1 and abs(det_exact(K6_VD)) == 1
    DDp = matmul(matmul(K6_UD, Delta6), K6_VD)
    assert DDp == [
        [1 if (i == j and i == 4) else (5 if (i == j and i == 5) else 0) for j in range(6)] for i in range(6)
    ]

    const_certs = 0
    special_certs = 0
    tp_ds_certs = 0
    snf_checks = 0
    for r in range(1, 31):
        B0 = matmul(matmul(K6_UD, M_full_uni(r, 6)), K6_VD)
        if 21 <= r <= 29:
            D4, U4, V4 = snf_with_uv([row[:4] for row in B0[:4]])
            assert abs(det_exact(U4)) == 1 and abs(det_exact(V4)) == 1
            U6 = [U4[i] + [0, 0] for i in range(4)] + [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
            V6 = [V4[i] + [0, 0] for i in range(4)] + [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
            C0 = matmul(matmul(U6, B0), V6)
            d = abs(r - 25)
            assert [D4[i][i] for i in range(4)] == [1] * d + [0] * (4 - d)
            assert all(C0[i][4] == 0 and C0[i][5] == 0 for i in range(d, 4))
            assert all(C0[4][j] == 0 and C0[5][j] == 0 for j in range(d, 4))
            S2 = [[C0[i][j] - sum(C0[i][u] * C0[u][j] for u in range(d)) for j in (4, 5)] for i in (4, 5)]
            assert S2 == [[1, 0], [0, 5]]
            tp_ds_certs += 1
        elif r in K6_DS_SCHUR:
            D4, U4, V4 = snf_with_uv([row[:4] for row in B0[:4]])
            assert abs(det_exact(U4)) == 1 and abs(det_exact(V4)) == 1
            assert [D4[i][i] for i in range(4)] == [1, 1, 1, 5]
            U6 = [U4[i] + [0, 0] for i in range(4)] + [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
            V6 = [V4[i] + [0, 0] for i in range(4)] + [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
            C0 = matmul(matmul(U6, B0), V6)
            S3 = [[C0[i][j] - sum(C0[i][u] * C0[u][j] for u in range(3)) for j in (3, 4, 5)] for i in (3, 4, 5)]
            assert S3 == K6_DS_SCHUR[r]
            tp_ds_certs += 1
        elif r in K6_MINOR_WITNESSES:
            rs, cs, exp_d = K6_MINOR_WITNESSES[r]
            assert not ((4 in rs and 4 in cs) or (5 in rs and 5 in cs))
            assert det_exact([[B0[i][j] for j in cs] for i in rs]) == exp_d and abs(exp_d) == 1
            const_certs += 1
        elif r in K6_SPECIAL_UV:
            U4, V4, exp_C0 = K6_SPECIAL_UV[r]
            assert abs(det_exact(U4)) == 1 and abs(det_exact(V4)) == 1
            U6 = [U4[i] + [0, 0] for i in range(4)] + [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
            V6 = [V4[i] + [0, 0] for i in range(4)] + [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
            assert matmul(matmul(U6, B0), V6) == exp_C0
            special_certs += 1
        for t in range(6):
            assert snf_nonunit(M_full_uni(r + 30 * t, 6)) == expected_k6(r, t), f"k=6 fail r={r}, t={t}"
            snf_checks += 1
    return {
        "suite": "Suite 3: Complete 30-Residue Closed-Form SNF of D(P_n^6) (Theorem 4.1)",
        "constant_minor_gcd1_certificates": const_certs,
        "special_residue_GL6_certificates": special_certs,
        "tp_and_ds_GL6_certificates": tp_ds_certs,
        "residue_snf_cases_passed": snf_checks,
        "all_passed": True,
    }


def run_suite4_direct_full_matrix_ground_truth() -> Dict[str, object]:
    checked = 0
    # 1. Complete first period + overlap of full n x n D(P_n^5): n = 2..46 (45 full matrices!)
    for n in range(2, 47):
        N = n - 1
        t, rem = divmod(N - 1, 40)
        r = rem + 1
        assert snf_nonunit(D_full(n, 5)) == expected_k5(r, t), f"Direct full D(P_{n}^5) fail"
        checked += 1

    # 2. Complete first period + overlap of full n x n D(P_n^6): n = 2..36 (35 full matrices!)
    for n in range(2, 37):
        N = n - 1
        t, rem = divmod(N - 1, 30)
        r = rem + 1
        assert snf_nonunit(D_full(n, 6)) == expected_k6(r, t), f"Direct full D(P_{n}^6) fail"
        checked += 1

    # 3. Direct full n x n D(P_n^7) at q=2 (g=3, N0=15, n=14..18) & D(P_n^9) at q=3 (g=4, N0=28, n=26..32)
    for k, q in ((7, 2), (9, 3)):
        h = k - 1
        g = math.gcd(q + 1, h)
        cm = orbit_weight(k, q, 1)
        cp = 2 - cm
        for delta in range(-(g - 1), g):
            n = q * k + 2 + delta
            d = abs(delta)
            lam = abs((1 + cm * d) * (q + 1) + d) if delta >= 0 else abs((1 + cp * d) * (q + 1) - d)
            exp = [2] * (g - 2 - d) + [2 * lam] if d <= g - 2 else ([lam] if lam > 1 else [])
            assert snf_nonunit(D_full(n, k)) == exp, f"Direct full Thm 2.1 fail k={k}, n={n}"
            checked += 1

    return {
        "suite": "Suite 4: Direct Full n x n D(P_n^k) Ground-Truth Cross-Checks (k=5, 6, 7, 9)",
        "full_matrix_cases_passed": checked,
        "all_passed": True,
    }


def main() -> None:
    floats, divs = ast_audit_self()
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    s1 = run_suite1_odd_2torsion_pyramids()
    s2 = run_suite2_k5_40_residues()
    s3 = run_suite3_k6_30_residues()
    s4 = run_suite4_direct_full_matrix_ground_truth()

    total_checks = (
        int(s1["dual_weight_identities_passed"])
        + int(s1["entrywise_template_checks_passed"])
        + int(s1["snf_cases_passed"])
        + int(s2["constant_minor_gcd1_certificates"])
        + int(s2["special_residue_GL5_certificates"])
        + int(s2["terminal_pyramid_GL5_certificates"])
        + int(s2["residue_snf_cases_passed"])
        + int(s3["constant_minor_gcd1_certificates"])
        + int(s3["special_residue_GL6_certificates"])
        + int(s3["tp_and_ds_GL6_certificates"])
        + int(s3["residue_snf_cases_passed"])
        + int(s4["full_matrix_cases_passed"])
    )

    summary = {
        "paper_id": "ARR-2026-771SF3VWNH8WSTV9",
        "ast_audit": {"float_literals": floats, "true_divisions": divs},
        "total_exact_checks": total_checks,
        "all_passed": True,
        "suites": [s1, s2, s3, s4],
    }

    out_path = Path(__file__).resolve().parent.parent.parent.joinpath("data", "f84_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"AST_FLOATS={floats} | AST_DIVS={divs} | TOTAL={total_checks} | ALL_PASSED=True")


if __name__ == "__main__":
    main()
