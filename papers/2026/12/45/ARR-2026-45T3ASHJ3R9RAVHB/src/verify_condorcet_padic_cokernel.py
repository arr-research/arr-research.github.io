r"""Zero-float exact integer & rational verifier for OV-74 (ARR-2026-45T3ASHJ3R9RAVHB):
p-Adic Laurent-Xu Denominator Bound, F_p-Cokernel Classification, and Universal
Perturbation Rigidity for K-Candidate Continuous IAC Condorcet Probabilities (K >= 5).

Independently certifies in pure integer / Fraction arithmetic (0 floats, 0 float divisions):
  1. Exhaustive enumeration of all C(20, 5) = 15,504 5-column submatrices of M_4:
       - 8,528 nonsingular bases: 8,064 (|det|=1), 448 (|det|=2), 16 (|det|=3);
       - 5,429 feasible bases (A_Y^{-1} x_4 >= 0);
       - 61 strictly interior bases (A_Y^{-1} x_4 > 0): 5 (|det|=1), 40 (|det|=2), 16 (|det|=3).
  2. Complete F_2-cokernel classification of all 448 |det|=2 bases (exactly 10 lines:
     8 weight-3 lines x 48 bases [35 feasible, 5 strictly interior] with E_2 = 180M - 4;
     1 line (0,1,1,1,1) x 32 bases with E_2 = 72M - 4;
     1 line (1,1,1,1,1) x 32 bases with E_2 = 48M - 4)
     and complete F_3-cokernel bijection for all 16 |det|=3 bases (16 distinct lines, all
     strictly interior: 2 at E_3 = 48M - 4, 8 at E_3 = 42M - 4, 6 at E_3 = 28M - 4).
  3. Universal perturbation-invariance rigidity across all 2^5 * 5! = 3,840 signed
     coordinate-order perturbations (yielding 10 distinct active-basis cardinalities from
     816 to 1,262, all attaining the exact same bound 2^{180M - 4} * 3^{48M - 4}) and
     across all 8,528 nonsingular bases globally.
  4. Exact compression ratios, prime-count cuts (43 -> 26 for K=6; 9 -> 5 for K=5),
     independent exact computation of s_2 and I_{K,2} for K=4 (I_{4,2} = 1255/4096)
     and K=6 (denom(s_2) = 2^701, denom(I_{6,2}) = 2^703), and exact benchmark audit of
     the published 420-digit rational values I_{6,4}, L_6 = 15*(I_{6,2} - I_{6,4}) - 2,
     and four 61-bit modular residues.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
import pathlib
from fractions import Fraction
from itertools import combinations, permutations, product


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_imports = 0
    bad_calls = 0
    banned_mods = {"numpy", "scipy", "mpmath", "sympy", "decimal", "random", "statistics"}
    banned_calls = {"float", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_mods:
                bad_imports += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                bad_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad_calls += 1
    return floats, bad_imports, bad_calls


def build_m4_columns() -> tuple[list[list[int]], list[int]]:
    cols: list[list[int]] = []
    for mask in range(16):
        cols.append([1, (mask >> 0) & 1, (mask >> 1) & 1, (mask >> 2) & 1, (mask >> 3) & 1])
    for j in range(4):
        v = [0, 0, 0, 0, 0]
        v[j + 1] = 1
        cols.append(v)
    b_unit = [
        1 if c >= 16 else math.factorial(bin(c).count("1")) * math.factorial(4 - bin(c).count("1"))
        for c in range(20)
    ]
    return cols, b_unit


def det_and_adjugate_5x5(M: list[list[int]]) -> tuple[int, list[list[int]]]:
    """Fast exact integer 5x5 determinant and adjugate (adj * M = det * I_5) via 2x2 Laplace minors."""
    # Precompute all 10 2x2 minors for each of the 10 pairs of rows (r0 < r1)
    # Column pairs: 0:(0,1) 1:(0,2) 2:(0,3) 3:(0,4) 4:(1,2) 5:(1,3) 6:(1,4) 7:(2,3) 8:(2,4) 9:(3,4)
    def row_pair_minors(ra: list[int], rb: list[int]) -> tuple[int, ...]:
        a0, a1, a2, a3, a4 = ra
        b0, b1, b2, b3, b4 = rb
        return (
            a0 * b1 - a1 * b0,
            a0 * b2 - a2 * b0,
            a0 * b3 - a3 * b0,
            a0 * b4 - a4 * b0,
            a1 * b2 - a2 * b1,
            a1 * b3 - a3 * b1,
            a1 * b4 - a4 * b1,
            a2 * b3 - a3 * b2,
            a2 * b4 - a4 * b2,
            a3 * b4 - a4 * b3,
        )

    m12 = row_pair_minors(M[1], M[2])
    m34 = row_pair_minors(M[3], M[4])
    # Laplace expansion of 4x4 minor omitting row 0 and col c:
    # c=0 (1,2,3,4): m12[4]*m34[9] - m12[5]*m34[8] + m12[6]*m34[7] + m12[7]*m34[6] - m12[8]*m34[5] + m12[9]*m34[4]
    c0 = m12[4] * m34[9] - m12[5] * m34[8] + m12[6] * m34[7] + m12[7] * m34[6] - m12[8] * m34[5] + m12[9] * m34[4]
    c1 = -(m12[1] * m34[9] - m12[2] * m34[8] + m12[3] * m34[7] + m12[7] * m34[3] - m12[8] * m34[2] + m12[9] * m34[1])
    c2 = m12[0] * m34[9] - m12[2] * m34[6] + m12[3] * m34[5] + m12[5] * m34[3] - m12[6] * m34[2] + m12[9] * m34[0]
    c3 = -(m12[0] * m34[8] - m12[1] * m34[6] + m12[3] * m34[4] + m12[4] * m34[3] - m12[6] * m34[1] + m12[8] * m34[0])
    c4 = m12[0] * m34[7] - m12[1] * m34[5] + m12[2] * m34[4] + m12[4] * m34[2] - m12[5] * m34[1] + m12[7] * m34[0]
    r0 = M[0]
    det = r0[0] * c0 + r0[1] * c1 + r0[2] * c2 + r0[3] * c3 + r0[4] * c4
    if det == 0:
        return 0, []

    def row_cofactors(pa: tuple[int, ...], pb: tuple[int, ...], sign_flip: int) -> tuple[int, int, int, int, int]:
        d0 = pa[4] * pb[9] - pa[5] * pb[8] + pa[6] * pb[7] + pa[7] * pb[6] - pa[8] * pb[5] + pa[9] * pb[4]
        d1 = -(pa[1] * pb[9] - pa[2] * pb[8] + pa[3] * pb[7] + pa[7] * pb[3] - pa[8] * pb[2] + pa[9] * pb[1])
        d2 = pa[0] * pb[9] - pa[2] * pb[6] + pa[3] * pb[5] + pa[5] * pb[3] - pa[6] * pb[2] + pa[9] * pb[0]
        d3 = -(pa[0] * pb[8] - pa[1] * pb[6] + pa[3] * pb[4] + pa[4] * pb[3] - pa[6] * pb[1] + pa[8] * pb[0])
        d4 = pa[0] * pb[7] - pa[1] * pb[5] + pa[2] * pb[4] + pa[4] * pb[2] - pa[5] * pb[1] + pa[7] * pb[0]
        if sign_flip:
            return (-d0, -d1, -d2, -d3, -d4)
        return (d0, d1, d2, d3, d4)

    m02 = row_pair_minors(M[0], M[2])
    m01 = row_pair_minors(M[0], M[1])
    m24 = row_pair_minors(M[2], M[4])
    m23 = row_pair_minors(M[2], M[3])
    r1c = row_cofactors(m02, m34, 1)  # omit row 1: rows (0,2) & (3,4)
    r2c = row_cofactors(m01, m34, 0)  # omit row 2: rows (0,1) & (3,4)
    r3c = row_cofactors(m01, m24, 1)  # omit row 3: rows (0,1) & (2,4)
    r4c = row_cofactors(m01, m23, 0)  # omit row 4: rows (0,1) & (2,3)
    adj = [
        [c0, r1c[0], r2c[0], r3c[0], r4c[0]],
        [c1, r1c[1], r2c[1], r3c[1], r4c[1]],
        [c2, r1c[2], r2c[2], r3c[2], r4c[2]],
        [c3, r1c[3], r2c[3], r3c[3], r4c[3]],
        [c4, r1c[4], r2c[4], r3c[4], r4c[4]],
    ]
    return det, adj


def vp_int(n: int, p: int) -> int:
    if n == 0:
        return 999999
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def normalize_cokernel(adj: list[list[int]], p: int) -> tuple[int, ...]:
    for row in adj:
        r_mod = tuple(x % p for x in row)
        if any(r_mod):
            first = next(x for x in r_mod if x != 0)
            inv = 1 if first == 1 else (p - 1)
            return tuple((x * inv) % p for x in r_mod)
    raise ValueError("Zero adjugate mod p")


def compute_s2_exact(n1: int, n2: int) -> Fraction:
    """Fast exact integer-scaled s_2 = 1 - 8 * int_0^inf e^{-2x} P_{n1}(x) R_{n2}(x) dx."""
    fact = [1] * (2 * max(n1, n2) + 2)
    for i in range(1, len(fact)):
        fact[i] = fact[i - 1] * i

    # Common integer scaling: A_m = a_m * (n1-1)!^2 * 2^{2*n1-1}, B_j = b_j * (n2-1)!^2 * 2^{2*n2-1} * (n2-1)!
    # Notice: a_m * (n1-1)!^2 * 2^{2*n1-1} = C(n1-1, m) * (2*n1-2-m)! * 2^m (pure int!)
    A = [math.comb(n1 - 1, m) * fact[2 * n1 - 2 - m] * (1 << m) for m in range(n1)]
    # p2_m * (n2-1)!^2 * 2^{2*n2-1} = C(n2-1, m) * (2*n2-2-m)! * 2^m (pure int!)
    P2 = [math.comb(n2 - 1, m) * fact[2 * n2 - 2 - m] * (1 << m) for m in range(n2)]
    # b_j * (n2-1)!^3 * 2^{2*n2-1} = ((n2-1)! // j!) * sum_{m=j}^{n2-1} P2[m] * m! (pure int!)
    suffix = [0] * (n2 + 1)
    for m in range(n2 - 1, -1, -1):
        suffix[m] = suffix[m + 1] + P2[m] * fact[m]
    B = [(fact[n2 - 1] // fact[j]) * suffix[j] for j in range(n2)]

    # Pure integer convolution!
    L = n1 + n2 - 1
    conv = [0] * L
    for i, ai in enumerate(A):
        for j, bj in enumerate(B):
            conv[i + j] += ai * bj

    # total_scaled = sum_{k=0}^{L-1} conv[k] * k! * 2^{L - 1 - k}
    num = 0
    for k, ck in enumerate(conv):
        num += ck * fact[k] * (1 << (L - 1 - k))
    den = (fact[n1 - 1] ** 2) * (fact[n2 - 1] ** 3) * (1 << (2 * n1 + 2 * n2 - 2 + L))
    return Fraction(1) - Fraction(8 * num, den)


def eval_coalesced_small_exact(
    active_bases: list[tuple[tuple[int, ...], int, int, list[list[int]], list[int]]],
    cols: list[list[int]],
    beta: list[int],
    c_vec: list[int],
) -> tuple[Fraction, int, int]:
    """Direct exact-Q evaluation of Theorem 3.1 for beta_B in {1, 2} plus Theorem 3.3 (E_2, E_3) bound."""
    N = sum(beta) - 5
    fact = [math.factorial(i) for i in range(N + 1)]
    total = Fraction(0)
    max_e2 = 0
    max_e3 = 0
    for comb, det, ad, adj, u2 in active_bases:
        kmax = [beta[comb[i]] - 1 for i in range(5)]
        theta_x = Fraction(sum(c_vec[comb[i]] * u2[i] for i in range(5)), 2 * ad)
        x_coords = [Fraction(u2[i], 2 * ad) for i in range(5)]
        comb_set = set(comb)
        allowed = [i for i in range(5) if kmax[i] > 0]
        n_al = len(allowed)
        poly = [Fraction(0)] * (1 << n_al)
        poly[0] = Fraction(1)
        pref = Fraction(1)
        for B in range(20):
            if B in comb_set:
                continue
            wB = [sum(adj[i][j] * cols[B][j] for j in range(5)) for i in range(5)]
            dot_num = sum(c_vec[comb[i]] * wB[i] for i in range(5))
            delta = Fraction(c_vec[B] * det - dot_num, det)
            assert delta != 0
            bB = beta[B]
            pref *= Fraction(1, (-delta) ** bB)
            if n_al == 0:
                continue
            al = [Fraction(wB[idx], det) * Fraction(1, delta) for idx in allowed]
            fb = [Fraction(0)] * (1 << n_al)
            for mask in range(1 << n_al):
                sz = bin(mask).count("1")
                cval = Fraction(math.factorial(bB + sz - 1), math.factorial(bB - 1))
                for bit in range(n_al):
                    if (mask >> bit) & 1:
                        cval *= al[bit]
                fb[mask] = cval
            new_poly = [Fraction(0)] * (1 << n_al)
            for m1 in range(1 << n_al):
                p1 = poly[m1]
                if p1 == 0:
                    continue
                for m2 in range(1 << n_al):
                    if (m1 & m2) == 0:
                        new_poly[m1 | m2] += p1 * fb[m2]
            poly = new_poly
        basis_sum = Fraction(0)
        for mask in range(1 << n_al):
            m_sum = 0
            prod_x = Fraction(1)
            zero_hit = False
            for bit, idx in enumerate(allowed):
                if ((mask >> bit) & 1) == 0:
                    if x_coords[idx] == 0:
                        zero_hit = True
                        break
                    m_sum += 1
                    prod_x *= x_coords[idx]
            if not zero_hit:
                r = N - m_sum
                mult = fact[N] // fact[r]
                basis_sum += mult * (theta_x ** r) * prod_x * poly[mask]
        total += basis_sum * pref * Fraction(1, ad)
        for p in (2, 3):
            vd = vp_int(ad, p)
            vx = min(vp_int(val, p) for val in u2) - (vd + (1 if p == 2 else 0))
            nx = -vx if vx < 0 else 0
            g = 0
            for B in range(20):
                if B in comb_set:
                    continue
                wB = [sum(adj[i][j] * cols[B][j] for j in range(5)) for i in range(5)]
                vB = min(vp_int(val, p) for val in wB) - vd
                if vB < 0:
                    g += (-vB) * beta[B]
            ep = vd + N * nx - g
            if p == 2 and ep > max_e2:
                max_e2 = ep
            if p == 3 and ep > max_e3:
                max_e3 = ep
    return total, max_e2, max_e3


def eval_coalesced_small_mod(
    active_bases: list[tuple[tuple[int, ...], int, int, list[list[int]], list[int]]],
    cols: list[list[int]],
    beta: list[int],
    c_vec: list[int],
    modp: int,
) -> int:
    """Fast exact mod-p evaluation of Theorem 3.1 for beta_B in {1, 2} (for cross-checking shifts & chambers)."""
    N = sum(beta) - 5
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = (fact[i - 1] * i) % modp
    total = 0
    for comb, det, ad, adj, u2 in active_bases:
        kmax = [beta[comb[i]] - 1 for i in range(5)]
        inv_2ad = pow((2 * ad) % modp, modp - 2, modp)
        inv_det = pow(det % modp, modp - 2, modp)
        theta_x = (sum(c_vec[comb[i]] * u2[i] for i in range(5)) * inv_2ad) % modp
        x_coords = [(u2[i] * inv_2ad) % modp for i in range(5)]
        comb_set = set(comb)
        allowed = [i for i in range(5) if kmax[i] > 0]
        n_al = len(allowed)
        poly = [0] * (1 << n_al)
        poly[0] = 1
        pref = 1
        for B in range(20):
            if B in comb_set:
                continue
            wB = [sum(adj[i][j] * cols[B][j] for j in range(5)) for i in range(5)]
            dot_num = sum(c_vec[comb[i]] * wB[i] for i in range(5))
            delta = ((c_vec[B] * det - dot_num) * inv_det) % modp
            assert delta != 0
            bB = beta[B]
            inv_neg_delta = pow((-delta) % modp, modp - 2, modp)
            pref = (pref * pow(inv_neg_delta, bB, modp)) % modp
            if n_al == 0:
                continue
            inv_delta = (-inv_neg_delta) % modp
            al = [(wB[idx] * inv_det * inv_delta) % modp for idx in allowed]
            fb = [0] * (1 << n_al)
            for mask in range(1 << n_al):
                sz = bin(mask).count("1")
                cval = 1
                for t in range(sz):
                    cval = (cval * (bB + t)) % modp
                for bit in range(n_al):
                    if (mask >> bit) & 1:
                        cval = (cval * al[bit]) % modp
                fb[mask] = cval
            new_poly = [0] * (1 << n_al)
            for m1 in range(1 << n_al):
                p1 = poly[m1]
                if p1 == 0:
                    continue
                for m2 in range(1 << n_al):
                    if (m1 & m2) == 0:
                        new_poly[m1 | m2] = (new_poly[m1 | m2] + p1 * fb[m2]) % modp
            poly = new_poly
        basis_sum = 0
        for mask in range(1 << n_al):
            m_sum = 0
            prod_x = 1
            for bit, idx in enumerate(allowed):
                if ((mask >> bit) & 1) == 0:
                    m_sum += 1
                    prod_x = (prod_x * x_coords[idx]) % modp
            r = N - m_sum
            mult = (fact[N] * pow(fact[r], modp - 2, modp)) % modp
            basis_sum = (basis_sum + mult * pow(theta_x, r, modp) * prod_x * poly[mask]) % modp
        total = (total + basis_sum * pref * pow(ad % modp, modp - 2, modp)) % modp
    return total


def run_verification(check_all_3840: bool = True, write_report: bool = False) -> dict:
    cols, b_unit = build_m4_columns()
    assert sum(b_unit[:16]) == 120
    b6 = [b if c >= 16 else 6 * b for c, b in enumerate(b_unit)]
    assert sum(b6[:16]) == 720
    rhs2 = (2, 1, 1, 1, 1)

    det_counts: dict[int, int] = {}
    slack_by_det: dict[int, set[int]] = {1: set(), 2: set(), 3: set()}
    all_max_p = {2: (-999999, -999999), 3: (-999999, -999999)}
    feas_spec: dict[int, dict[tuple[int, int], int]] = {2: {}, 3: {}}
    strict_counts = {1: 0, 2: 0, 3: 0}
    coker2: dict[tuple[int, ...], list[int]] = {}
    coker3: dict[tuple[int, ...], list[int]] = {}

    feasible_records: list[tuple[tuple[int, ...], list[tuple[int, list[int]]], int, int, int, int]] = []
    lex_bases_full: list[tuple[tuple[int, ...], int, int, list[list[int]], list[int]]] = []
    rev_bases_full: list[tuple[tuple[int, ...], int, int, list[list[int]], list[int]]] = []
    lex_active = 0
    rev_active = 0
    sf_active = 0
    lex_dup_k5 = 0
    lex_dup_k6 = 0
    rev_dup_k6 = 0
    sf_dup_k6 = 0

    orders3 = ((0, 1, 2, 3, 4), (4, 3, 2, 1, 0), (1, 2, 3, 4, 0))

    for comb in combinations(range(20), 5):
        M = [[cols[comb[c]][r] for c in range(5)] for r in range(5)]
        det, adj = det_and_adjugate_5x5(M)
        if det == 0:
            continue
        ad = abs(det)
        det_counts[ad] = det_counts.get(ad, 0) + 1
        n_slacks = sum(1 for c in comb if c >= 16)
        slack_by_det[ad].add(n_slacks)

        sgn = 1 if det > 0 else -1
        u2 = [sgn * sum(adj[i][j] * rhs2[j] for j in range(5)) for i in range(5)]
        feas = min(u2) >= 0
        strict = min(u2) > 0
        comb_set = set(comb)

        p_data: dict[int, tuple[int, int]] = {}
        for p in (2, 3):
            vd = vp_int(ad, p)
            v2_rhs = 1 if p == 2 else 0
            vx = min(vp_int(val, p) for val in u2) - (vd + v2_rhs)
            neg_vx = -vx if vx < 0 else 0
            g_sub = 0
            g_slk = 0
            for B in range(20):
                if B in comb_set:
                    continue
                wB = [sum(adj[i][j] * cols[B][j] for j in range(5)) for i in range(5)]
                vB = min(vp_int(val, p) for val in wB) - vd
                if vB < 0:
                    if B < 16:
                        g_sub += (-vB) * b_unit[B]
                    else:
                        g_slk += -vB
            slope = 120 * neg_vx - g_sub
            const = vd - neg_vx - g_slk
            p_data[p] = (slope, const)
            if slope * 6 + const > all_max_p[p][0] * 6 + all_max_p[p][1]:
                all_max_p[p] = (slope, const)

        if ad == 2:
            w2 = normalize_cokernel(adj, 2)
            rec2 = coker2.setdefault(w2, [0, 0, 0, p_data[2][0], p_data[2][1]])
            assert (rec2[3], rec2[4]) == p_data[2]
            rec2[0] += 1
            if feas:
                rec2[1] += 1
            if strict:
                rec2[2] += 1
        elif ad == 3:
            w3 = normalize_cokernel(adj, 3)
            rec3 = coker3.setdefault(w3, [0, 0, 0, p_data[3][0], p_data[3][1]])
            assert (rec3[3], rec3[4]) == p_data[3]
            rec3[0] += 1
            if feas:
                rec3[1] += 1
            if strict:
                rec3[2] += 1

        if not feas:
            continue

        feas_spec[2][p_data[2]] = feas_spec[2].get(p_data[2], 0) + 1
        feas_spec[3][p_data[3]] = feas_spec[3].get(p_data[3], 0) + 1
        if strict:
            strict_counts[ad] += 1

        zero_rows = [(i, [sgn * adj[i][j] for j in range(5)]) for i in range(5) if u2[i] == 0]
        feasible_records.append((comb, zero_rows, p_data[2][0], p_data[2][1], p_data[3][0], p_data[3][1]))

        act3 = [True, True, True]
        for oidx, order in enumerate(orders3):
            for _, row in zero_rows:
                nz = next(row[j] for j in order if row[j] != 0)
                if nz < 0:
                    act3[oidx] = False
                    break
        dup5 = 1
        dup6 = 1
        for c in comb:
            dup5 *= b_unit[c]
            dup6 *= b6[c]
        if act3[0]:
            lex_active += 1
            lex_dup_k5 += dup5
            lex_dup_k6 += dup6
            lex_bases_full.append((comb, det, ad, adj, u2))
        if act3[1]:
            rev_active += 1
            rev_dup_k6 += dup6
            rev_bases_full.append((comb, det, ad, adj, u2))
        if act3[2]:
            sf_active += 1
            sf_dup_k6 += dup6

    # 1. Basic enumeration and Hadamard slack-count assertions
    assert det_counts == {1: 8064, 2: 448, 3: 16}, det_counts
    assert sum(det_counts.values()) == 8528
    assert slack_by_det[3] == {0}
    assert slack_by_det[2] == {0, 1}
    assert len(feasible_records) == 5429
    assert strict_counts == {1: 5, 2: 40, 3: 16}
    assert sum(strict_counts.values()) == 61
    assert (lex_active, rev_active, sf_active) == (816, 1256, 1256)
    assert (lex_dup_k5, lex_dup_k6) == (6419736, 42802670736)
    assert (rev_dup_k6, sf_dup_k6) == (42973502544, 42973502544)

    # 2. Global nonsingular & feasible valuation spectra assertions
    assert all_max_p == {2: (180, -4), 3: (48, -4)}
    assert feas_spec[2] == {(180, -4): 280, (120, -1): 5085, (72, -4): 32, (48, -4): 32}
    assert feas_spec[3] == {(48, -4): 2, (42, -4): 8, (28, -4): 6, (0, 0): 5413}

    # 3. F_2 and F_3 cokernel exact counts
    assert len(coker2) == 10
    w3_lines = [k for k, v in coker2.items() if (v[3], v[4]) == (180, -4)]
    assert len(w3_lines) == 8
    for w in w3_lines:
        assert sum(w[1:]) == 3 and coker2[w][:3] == [48, 35, 5]
    assert coker2[(0, 1, 1, 1, 1)] == [32, 32, 0, 72, -4]
    assert coker2[(1, 1, 1, 1, 1)] == [32, 32, 0, 48, -4]

    assert len(coker3) == 16
    assert sum(1 for v in coker3.values() if v == [1, 1, 1, 48, -4]) == 2
    assert sum(1 for v in coker3.values() if v == [1, 1, 1, 42, -4]) == 8
    assert sum(1 for v in coker3.values() if v == [1, 1, 1, 28, -4]) == 6

    # 4. Universal perturbation-invariance check across signed coordinate perturbations
    perturbation_profiles: dict[int, int] = {}
    if check_all_3840:
        for perm in permutations(range(5)):
            for signs in product((1, -1), repeat=5):
                cnt = 0
                m2_6 = -999999
                m3_6 = -999999
                for _, zero_rows, s2, c2, s3, c3 in feasible_records:
                    ok = True
                    for _, row in zero_rows:
                        for idx in range(5):
                            val = row[perm[idx]] * signs[idx]
                            if val != 0:
                                if val < 0:
                                    ok = False
                                break
                        if not ok:
                            break
                    if not ok:
                        continue
                    cnt += 1
                    v2 = s2 * 6 + c2
                    v3 = s3 * 6 + c3
                    if v2 > m2_6:
                        m2_6 = v2
                    if v3 > m3_6:
                        m3_6 = v3
                assert (m2_6, m3_6) == (1076, 284)
                perturbation_profiles[cnt] = perturbation_profiles.get(cnt, 0) + 1
        assert perturbation_profiles == {
            816: 384,
            822: 480,
            872: 288,
            928: 288,
            990: 480,
            1016: 480,
            1086: 288,
            1166: 288,
            1256: 480,
            1262: 384,
        }
        assert sum(perturbation_profiles.values()) == 3840

    # 5. Exact prime-count cuts and compression ratio
    p61 = (1 << 61) - 1
    Q_sharp_6 = (1 << 1076) * (3 ** 284)
    Q_paper_6 = 12 ** 719
    assert Q_sharp_6 < (p61 ** 26)
    assert (p61 ** 42) < Q_paper_6
    assert Q_paper_6 // Q_sharp_6 == (1 << 362) * (3 ** 435)
    assert Q_paper_6 // Q_sharp_6 > 10 ** 316
    Q_sharp_5 = (1 << 176) * (3 ** 44)
    assert Q_sharp_5 < (p61 ** 5)

    # 6. Independent exact computation of s_2 and I_{K,2} for K=4 and K=6
    s2_4 = compute_s2_exact(8, 4)
    assert s2_4 == Fraction(231, 1024)
    I42 = (Fraction(1) + s2_4) * Fraction(1, 4)
    assert I42 == Fraction(1255, 4096)

    s2_6 = compute_s2_exact(240, 120)
    assert s2_6.denominator == (1 << 701)
    I62 = (Fraction(1) + s2_6) * Fraction(1, 4)
    assert I62.denominator == (1 << 703)
    assert (s2_6.numerator * (10 ** 30)) // s2_6.denominator == 216659404364078986161525895043
    assert (I62.numerator * (10 ** 30)) // I62.denominator == 304164851091019746540381473760

    # 7. Exact benchmark consistency check of the published 420-digit I_{6,4} and L_6
    N_I = int(
        "1063560480781587253857331147861707240134026870259689349347567832073609"
        "1271675374532128884115312256337277929664613396801416977434107280714617"
        "7751625928031077245709935738935763142335881852781452709306977932484910"
        "6107955788371654597274164693534182210365811801322234137936487921040352"
        "7227643801659412660840233880363040959089169854307944690890029909975933"
        "9423488222912438493499763147790594898540915175024610302393337234313273"
        "1437469423829114291579926085155"
    )
    D_I = int(
        "7096560680003689902263703971276503397912698409539054457891600200013872"
        "1402612799267481434530989573637824878259005323632863943230748940295124"
        "4971062148691446586540354402999721821069441797562044529733691447057933"
        "3249675378812977001520719974980257817159352677079079584433487763313835"
        "9076522889325223926149574864613475861690808708813653073874414815380179"
        "3198123695547899466070097922930499873846904093944121756815409001828748"
        "6657781345715827747827153371136"
    )
    C_L6 = int(
        "7437787552148113274106272831351014963412674506566075159835852751253589"
        "4251749480316212183960091076589515151034020501699132469417856894897668"
        "3121916314177731720274634718052309455177871389186190263455475488510788"
        "9793679732094385440254592657508699559673622221718344043787339965882395"
        "5976147971315311306119486986982805454431164780069491123402392835085443"
        "9535856220113290584310660948819957783923082527799623971968743419960449"
        "745538844521411888956136229201"
    )
    D_L6 = int(
        "2365520226667896634087901323758834465970899469846351485963866733337957"
        "3800870933089160478176996524545941626086335107877621314410249646765041"
        "4990354049563815528846784800999907273689813932520681509911230482352644"
        "4416558459604325667173573324993419272386450892359693194811162587771278"
        "6358840963108407975383191621537825287230269569604551024624804938460059"
        "7732707898515966488690032640976833291282301364648040585605136333942916"
        "2219260448571942582609051123712"
    )
    assert D_I == (1 << 1065) * (3 ** 273)
    assert D_L6 == (1 << 1065) * (3 ** 272)
    assert math.gcd(N_I, D_I) == 1
    assert math.gcd(C_L6, D_L6) == 1
    assert Q_sharp_6 % D_I == 0
    assert 15 * (I62 - Fraction(N_I, D_I)) - 2 == Fraction(C_L6, D_L6)
    for prime, expected_res in (
        (2305843009213692043, 2156640669113681045),
        (2305843009213692083, 356337943400741623),
        (2305843009213692089, 1006527474345868267),
        (2305843009213693951, 327562190149087699),
    ):
        assert (N_I * pow(D_I, prime - 2, prime)) % prime == expected_res

    # 8. Independent small-scale exact-Q verification of Theorems 3.1 & 3.3 (zero external data!):
    #    (a) beta_unit = (1^20), N=15: exact 2^4 sign-flip symmetry value 1/16;
    #    (b) beta_asym = (2, 1^14, 2, 1^4), N=17: non-constant S_4 x Z_2 Condorcet-symmetry profile
    #        yielding 869035 / (2^20 * 3^2) with exact 3-adic attainment v_3 = 2 == E_3!
    #    Cross-checked across two distinct generic shifts c1 != c2 and two chambers (lex vs rev)!
    c1 = [1 + 7 * i + 31 * i * i + 101 * i * i * i for i in range(20)]
    c2 = [5 + 13 * i + 53 * i * i + 211 * i * i * i for i in range(20)]
    beta_unit = [1] * 20
    beta_asym = [2] + [1] * 14 + [2] + [1] * 4
    val_unit, e2_u, e3_u = eval_coalesced_small_exact(lex_bases_full, cols, beta_unit, c1)
    assert val_unit == Fraction(1, 16)
    assert (e2_u, e3_u) == (20, 1)
    val_asym, e2_a, e3_a = eval_coalesced_small_exact(lex_bases_full, cols, beta_asym, c1)
    assert val_asym == Fraction(869035, (1 << 20) * 9)
    assert (e2_a, e3_a) == (23, 2)
    assert vp_int(val_asym.denominator, 2) == 20 and vp_int(val_asym.denominator, 3) == 2
    assert ((1 << e2_a) * (3 ** e3_a)) % val_asym.denominator == 0
    # Cross-check independent shift c2 and independent chamber rev modulo two 61-bit primes!
    for modp in (2305843009213693951, 2305843009213692089):
        exp_u = (val_unit.numerator * pow(val_unit.denominator, modp - 2, modp)) % modp
        exp_a = (val_asym.numerator * pow(val_asym.denominator, modp - 2, modp)) % modp
        assert eval_coalesced_small_mod(lex_bases_full, cols, beta_unit, c2, modp) == exp_u
        assert eval_coalesced_small_mod(rev_bases_full, cols, beta_unit, c1, modp) == exp_u
        assert eval_coalesced_small_mod(lex_bases_full, cols, beta_asym, c2, modp) == exp_a
        assert eval_coalesced_small_mod(rev_bases_full, cols, beta_asym, c1, modp) == exp_a

    f_cnt, bi_cnt, bc_cnt = ast_audit(pathlib.Path(__file__))
    assert (f_cnt, bi_cnt, bc_cnt) == (0, 0, 0)

    report = {
        "arr_id": "ARR-2026-45T3ASHJ3R9RAVHB",
        "ast_audit": [f_cnt, bi_cnt, bc_cnt],
        "small_scale_direct_test": {
            "beta_unit_exact": "1/16",
            "beta_unit_bound_e2_e3": [e2_u, e3_u],
            "beta_asym_exact": "869035/9437184",
            "beta_asym_actual_v2_v3": [20, 2],
            "beta_asym_bound_e2_e3": [e2_a, e3_a],
            "cross_checked_shifts_and_chambers": ["lex_c1_exactQ", "lex_c2_mod2p", "rev_c1_mod2p"],
        },
        "det_counts": {str(k): v for k, v in sorted(det_counts.items())},
        "nonsingular_total": 8528,
        "feasible_total": 5429,
        "strictly_interior_counts": {str(k): v for k, v in sorted(strict_counts.items())},
        "active_counts": {"lex": lex_active, "rev": rev_active, "slack_first": sf_active},
        "duplicate_basis_choices": {
            "lex_k5": lex_dup_k5,
            "lex_k6": lex_dup_k6,
            "rev_k6": rev_dup_k6,
            "sf_k6": sf_dup_k6,
        },
        "feasible_p2_spectrum": {f"{k[0]}M+{k[1]}": v for k, v in sorted(feas_spec[2].items(), reverse=True)},
        "feasible_p3_spectrum": {f"{k[0]}M+{k[1]}": v for k, v in sorted(feas_spec[3].items(), reverse=True)},
        "coker2_line_count": len(coker2),
        "coker3_line_count": len(coker3),
        "perturbation_profiles_3840": {str(k): v for k, v in sorted(perturbation_profiles.items())},
        "sharp_bound": {"p2": "180M - 4", "p3": "48M - 4", "k5": "2^176 * 3^44", "k6": "2^1076 * 3^284"},
        "k6_prime_cut": {"old_61bit_primes": 43, "new_61bit_primes": 26, "compression_factor_log10_gt": 316},
        "i42": "1255/4096",
        "i62_denom_pow2": 703,
        "s2_6_denom_pow2": 701,
    }
    digest = hashlib.sha256(json.dumps(report, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    report["sha256_16"] = digest

    if write_report:
        out_path = pathlib.Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
        out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    return report


if __name__ == "__main__":
    rep = run_verification(check_all_3840=True, write_report=True)
    print(f"AST_AUDIT: {tuple(rep['ast_audit'])}")
    print(f"NONSINGULAR={rep['nonsingular_total']} FEASIBLE={rep['feasible_total']} STRICT={sum(rep['strictly_interior_counts'].values())}")
    print(f"PERTURBATION_PROFILES={len(rep['perturbation_profiles_3840'])} (total=3840)")
    print(f"SHA256-16: {rep['sha256_16']}")
    print("OVERALL: ALL PASS")
