#!/usr/bin/env python3
"""Exact Zero-Float Verification & Publication Figure Generator for Frontier F11:
Asymptotic Cohen-Macaulay Type Explosion, Sharp Four-Generator Bounds,
and Base-d Hypercube Monomial Curves for Shifted Numerical Semigroups M_n(A).

All core mathematical assertions use exact arbitrary-precision integer arithmetic
(zero floating-point tolerance in any check). Floating-point values are computed
strictly for reporting ratios and rendering publication figures.
"""

import hashlib
import heapq
import json
import math
import os
from fractions import Fraction
from functools import reduce
from math import gcd

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(OUT_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# Exact core routines (pure integer arithmetic)
# ---------------------------------------------------------------------------

def hypercube_A(m: int, d: int):
    cur = {0}
    for j in range(m):
        dj = d ** j
        cur = cur | {x + dj for x in cur}
    return sorted(x for x in cur if x > 0)


def dual_shift_set(A):
    c = max(A)
    A0 = set(A) | {0}
    return sorted(c - a for a in A0 if c - a > 0)


def compute_L_and_peaks(A, B_min=None):
    """Exact L_A(x) up to certified stabilization L[y+c] = L[y] + 1 for y in [B-c, B],
    and exact Peak(A) = {x in <A> : L_A(x+a) <= L_A(x) for all a in A}.
    """
    A = sorted(set(A))
    c = A[-1]
    assert reduce(gcd, A) == 1
    INF = 10**12
    # Universal zero-sum stabilization guarantees L[x+c] = L[x] + 1 for all x >= c^2 - 3c + 2
    # (for x in <A>). We still check inductive stabilization explicitly over [B-c, B].
    B = max((c - 1) * (c - 1) + 2 * c, 120) if B_min is None else max(B_min, 2 * c + 10)
    while True:
        L = [INF] * (B + c + 1)
        L[0] = 0
        for x in range(1, B + c + 1):
            m_val = INF
            for a in A:
                if x >= a:
                    v = L[x - a] + 1
                    if v < m_val:
                        m_val = v
            L[x] = m_val
        if all(L[y] < INF and L[y + c] == L[y] + 1 for y in range(B - c, B + 1)):
            break
        B *= 2
        if B > 2_000_000:
            raise RuntimeError(f"Stabilization bound exceeded for c={c}")
    peaks = [(x, L[x]) for x in range(1, B + 1) if L[x] < INF and all(L[x + a] <= L[x] for a in A)]
    return peaks, L


def exact_semigroup_invariants(A, n: int):
    """Exact Ap(M_n(A), n), PF(M_n(A)), type t, Frobenius F, and genus g via Dijkstra."""
    gens = [n + a for a in A]
    INF = 10**18
    ap = [INF] * n
    ap[0] = 0
    pq = [(0, 0)]
    while pq:
        d_val, u = heapq.heappop(pq)
        if d_val > ap[u]:
            continue
        for g in gens:
            v = (u + g) % n
            nd = d_val + g
            if nd < ap[v]:
                ap[v] = nd
                heapq.heappush(pq, (nd, v))
    assert all(w < INF for w in ap), f"Not a numerical semigroup for A={A}, n={n}"
    pf = [ap[u] - n for u in range(1, n) if all(ap[(u + g) % n] < ap[u] + g for g in gens)]
    F = max(ap) - n
    num = sum(ap) - n * (n - 1) // 2
    assert num % n == 0
    g = num // n
    return pf, F, g, ap


def pred_hypercube_upper(A, c: int, r: int) -> int:
    if r == 1:
        return c
    if r == 0:
        return c - 1
    Aset = set(A)
    upper_tier = r - 1
    lower_tier = sum(1 for u in range(0, c - r + 1) if all(not (c - r < u + a < c) for a in Aset))
    return upper_tier + lower_tier


def pred_hypercube_genus(m: int, d: int, n: int) -> int:
    c = (d**m - 1) // (d - 1)
    K, r = divmod(n, c)
    s_low = (d - 1) * (d**m) - sum(k**m for k in range(1, d))
    s_blocks = c * ((K - d + 1) * (K + d) // 2)
    if r == 0:
        s_high = s_blocks - K
    elif r == 1:
        s_high = s_blocks
    else:
        s_high = s_blocks + (r - 1) * (K + 1)
    return s_low + s_high


def pred_hypercube_F(c: int, n: int) -> int:
    Q = (n - 1 + c - 1) // c
    return Q * n - 1


def to_base_d(x: int, d: int, m: int):
    digs = []
    for _ in range(m):
        digs.append(x % d)
        x //= d
    assert x == 0
    return digs


# ---------------------------------------------------------------------------
# Main verification suite
# ---------------------------------------------------------------------------

def main():
    summary = {
        "theorem_1_universal": {},
        "theorem_2_four_gen": {},
        "theorem_3_hypercube_peaks": {},
        "theorem_4_hypercube_semigroups": {},
        "asymptotic_explosion": {},
        "figures": {},
    }

    # =======================================================================
    # 1. THEOREM 1: Exhaustive check across ALL shift sets for c = 3..11
    #    Duality |Peak(A)| == |Peak(A_tilde)|, Zero-Sum Stabilization,
    #    Universal Peak Ceiling <= c^2 - 3c + 1, and Asymptotic Decomposition
    # =======================================================================
    print("[1/5] Verifying Theorem 1 (exhaustive all shift sets c=3..11 + decomposition)...")
    total_subsets_t1 = 0
    max_peak_x_slack = []
    duality_mismatches = 0
    stab_violations = 0
    quad_bound_violations = 0
    for c in range(3, 12):
        for mask in range(1, 1 << (c - 1)):
            A = [i + 1 for i in range(c - 1) if (mask >> i) & 1] + [c]
            if reduce(gcd, A) != 1:
                continue
            total_subsets_t1 += 1
            pks, L = compute_L_and_peaks(A, B_min=max(c * c + c, 40))
            Atilde = dual_shift_set(A)
            pks_dual, _ = compute_L_and_peaks(Atilde, B_min=max(c * c + c, 40))
            if len(pks) != len(pks_dual):
                duality_mismatches += 1
            # Zero-sum stabilization: for every x in <A> with x >= c^2 - 3c + 2, L[x+c] == L[x] + 1
            thresh = c * c - 3 * c + 2
            for x in range(max(1, thresh), len(L) - c):
                if L[x] < 10**11 and L[x + c] != L[x] + 1:
                    stab_violations += 1
            if pks:
                xmax = max(x for x, _ in pks)
                if xmax > c * c - 3 * c + 1:
                    quad_bound_violations += 1
                if len(pks) > c * c - 3 * c + 1:
                    quad_bound_violations += 1

    # Also test exact asymptotic decomposition + upper-band ceiling <= c + Frobenius formula
    # across 24 diverse shift sets (including 1 not in A, non-self-dual, high gaps)
    diverse_A = [
        [2, 3], [2, 5], [3, 4, 5], [2, 3, 7], [3, 5, 7], [2, 5, 8],
        [1, 4, 5], [1, 5, 6], [1, 4, 7], [1, 6, 8], [1, 7, 9],
        [2, 5, 9], [3, 7, 10], [4, 5, 9], [2, 7, 9, 10], [3, 4, 8, 11],
        [1, 3, 4, 9, 10, 12, 13], [2, 3, 5, 11], [5, 6, 7, 12],
        [1, 3, 7, 8, 10], [2, 5, 6, 9, 11], [3, 5, 8, 11, 13],
        [1, 4, 5, 11, 12, 15, 16], [4, 7, 9, 13],
    ]
    decomp_checked = 0
    upper_ceiling_violations = 0
    frob_violations = 0
    for A in diverse_A:
        c = max(A)
        pks, L = compute_L_and_peaks(A, B_min=max(2 * c * c + 5 * c, 300))
        # Compute c-Apery set of <A>
        ap_c = [None] * c
        for x in range(len(L)):
            if L[x] < 10**11:
                rem = x % c
                if ap_c[rem] is None:
                    ap_c[rem] = x
        assert all(v is not None for v in ap_c)
        # Ensure L is computed far enough for n = K*c + r
        K = max(ap_c) // c + c + 4
        max_n = (K + 1) * c + c
        if max_n + max(ap_c) + c >= len(L):
            pks, L = compute_L_and_peaks(A, B_min=max_n + max(ap_c) + 2 * c)
        for r in range(c):
            n1 = K * c + r
            n2 = (K + 1) * c + r
            pf1, F1, _, _ = exact_semigroup_invariants(A, n1)
            pf2, F2, _, _ = exact_semigroup_invariants(A, n2)
            assert len(pf1) == len(pf2), f"Periodicity failed for A={A}, n1={n1}, n2={n2}"
            upper_cnt = len(pf1) - len(pks)
            if not (1 <= upper_cnt <= c):
                upper_ceiling_violations += 1
            # Exact Frobenius formula: max_{u in Ap(<A>, c)} (L_A(n + u - c)*n + u - c)
            F1_pred = max(L[n1 + u - c] * n1 + (u - c) for u in ap_c)
            F2_pred = max(L[n2 + u - c] * n2 + (u - c) for u in ap_c)
            if F1 != F1_pred or F2 != F2_pred:
                frob_violations += 1
            decomp_checked += 1

    assert duality_mismatches == 0
    assert stab_violations == 0
    assert quad_bound_violations == 0
    assert upper_ceiling_violations == 0
    assert frob_violations == 0
    summary["theorem_1_universal"] = {
        "exhaustive_c_range": [3, 11],
        "total_shift_sets_exhaustively_verified": total_subsets_t1,
        "duality_mismatches": duality_mismatches,
        "zero_sum_stabilization_violations": stab_violations,
        "quadratic_bound_violations": quad_bound_violations,
        "diverse_families_tested": len(diverse_A),
        "asymptotic_residue_classes_verified": decomp_checked,
        "upper_band_ceiling_violations": upper_ceiling_violations,
        "frobenius_formula_violations": frob_violations,
    }
    print(f"    OK: {total_subsets_t1} shift sets (c=3..11) + {decomp_checked} residue classes, 0 violations.")

    # =======================================================================
    # 2. THEOREM 2: Macaulay-Bresinsky {1, c-1, c}, {1, c-2, c},
    #    ALL 1 < b < c < 65 (1,953 pairs), AND ALL 3-elem {a, b, c} (c <= 31)
    # =======================================================================
    print("[2/5] Verifying Theorem 2 (Macaulay-Bresinsky, b=c-2, all 1<b<c<65, all |A|=3 c<=31)...")
    mb_results = []
    for c in range(4, 17):
        A = [1, c - 1, c]
        pks, _ = compute_L_and_peaks(A)
        expected_pks = [((c - 2) + j * (c - 1), c - 2) for j in range(c - 3)]
        assert pks == expected_pks
        # Exact Vu threshold N_0(c) = (c - 2)(c - 1)
        N0_pred = (c - 2) * (c - 1)
        t_map = {}
        Nmax = N0_pred + 2 * c + 2
        for n in range(2, Nmax + 1):
            pf, F, g, _ = exact_semigroup_invariants(A, n)
            t_map[n] = len(pf)
            if n >= N0_pred:
                r = n % c
                t_pred = 2 * c - 3 if r == 1 else (2 * c - 4 if r == 0 else 2 * c - 5)
                assert len(pf) == t_pred, f"MB mismatch c={c}, n={n}: {len(pf)} != {t_pred}"
                assert F == pred_hypercube_F(c, n)
                assert g == pred_hypercube_genus(2, c - 1, n)
                assert 4 * (F + 1 - g) >= F + 1
        # Confirm N_0(c) is EXACT (fails at N_0(c) - 1)
        assert t_map[N0_pred - 1] != t_map[N0_pred - 1 + c], f"N0 not sharp at c={c}"
        mb_results.append({"c": c, "peaks": len(pks), "N0": N0_pred, "t_r1": 2 * c - 3})

    # Verify b = c - 2 exact peak count floor((c-4)/2) for c = 5..35
    b_cm2_checked = 0
    for c in range(5, 36):
        A = [1, c - 2, c]
        pks, _ = compute_L_and_peaks(A)
        expected_cnt = (c - 4) // 2
        expected_pks = [((c - 3) + j * (c - 2), c - 3 - j) for j in range(expected_cnt)]
        assert pks == expected_pks, f"b=c-2 mismatch at c={c}: {pks} != {expected_pks}"
        b_cm2_checked += 1

    # Verify ALL 1 < b < c < 65 (1,953 pairs): residue-sum bound, unique minimal rep,
    # m_1 = r + u + 1, strict componentwise monotonicity, and |Peak| <= c - 3
    pairs_1bc = 0
    total_peaks_1bc = 0
    max_non_mb_ratio = Fraction(0, 1)
    max_non_mb_witness = None
    heatmap_c_max = 40
    heatmap_vals = np.full((heatmap_c_max + 1, heatmap_c_max + 1), np.nan)
    for c in range(4, 65):
        for b in range(2, c):
            pairs_1bc += 1
            pks, L = compute_L_and_peaks([1, b, c], B_min=c * c + 2 * c)
            assert len(pks) <= c - 3
            if len(pks) == c - 3:
                assert b == c - 1
            if b < c - 1 and c >= 6:
                rat = Fraction(len(pks), c - 3)
                if rat > max_non_mb_ratio:
                    max_non_mb_ratio = rat
                    max_non_mb_witness = (b, c, len(pks))
            if c <= heatmap_c_max:
                heatmap_vals[c, b] = len(pks) / (c - 3)
            prev_r, prev_u = None, None
            for x, lx in pks:
                total_peaks_1bc += 1
                r = (x + b) % c
                u = (x + c) % b
                # Find all minimal reps (m1, mb, mc)
                reps = []
                for mc in range(x // c + 1):
                    rem = x - mc * c
                    mb, m1 = divmod(rem, b)
                    if m1 + mb + mc == lx:
                        reps.append((m1, mb, mc))
                assert len(reps) == 1
                m1 = reps[0][0]
                assert 1 <= r + u <= m1 - 1 <= b - 2 <= c - 3
                assert m1 == r + u + 1
                if prev_r is not None:
                    assert prev_r >= r and prev_u >= u and (prev_r + prev_u > r + u)
                prev_r, prev_u = r, u

    # Verify ALL 3-element shift sets A = {a, b, c} (gcd=1) for 4 <= c <= 31
    triples_checked = 0
    triples_eq = []
    for c in range(4, 32):
        for a in range(1, c - 1):
            for b in range(a + 1, c):
                if gcd(gcd(a, b), c) != 1:
                    continue
                triples_checked += 1
                pks, _ = compute_L_and_peaks([a, b, c], B_min=c * c + c)
                assert len(pks) <= c - 3
                if len(pks) == c - 3:
                    assert (a, b) == (1, c - 1)
                    triples_eq.append((a, b, c))

    summary["theorem_2_four_gen"] = {
        "macaulay_bresinsky_c_range": [4, 16],
        "macaulay_bresinsky_exact_N0_verified": len(mb_results),
        "b_equals_c_minus_2_c_range": [5, 35],
        "b_equals_c_minus_2_verified": b_cm2_checked,
        "all_1bc_pairs_verified": pairs_1bc,
        "all_1bc_peaks_verified": total_peaks_1bc,
        "max_non_mb_peak_ratio_exact": str(max_non_mb_ratio),
        "max_non_mb_witness": list(max_non_mb_witness),
        "all_3elem_triples_c_le_31_verified": triples_checked,
        "all_3elem_unique_extremizer_count": len(triples_eq),
    }
    print(f"    OK: MB c=4..16, b=c-2 c=5..35, {pairs_1bc} pairs ({total_peaks_1bc} peaks), {triples_checked} triples, 0 violations.")

    # =======================================================================
    # 3. THEOREM 3: Base-d Hypercube A_{m, d} Exact Length & Peak Formula
    # =======================================================================
    print("[3/5] Verifying Theorem 3 (Base-d hypercube A_{m,d} exact L and Peak)...")
    hypercube_peak_records = []
    hypercube_grid = [
        (2, range(3, 16)),
        (3, range(3, 15)),
        (4, range(3, 13)),
        (5, range(3, 8)),
        (6, range(3, 5)),
    ]
    for m, d_rng in hypercube_grid:
        for d in d_rng:
            c = (d**m - 1) // (d - 1)
            A = hypercube_A(m, d)
            assert len(A) == (1 << m) - 1 and A[-1] == c
            # Self-duality check
            assert dual_shift_set(A) == A
            # Exact DP computation of L up to (d+2)*c
            B = (d + 2) * c
            INF = 10**9
            L = [INF] * (B + c + 1)
            L[0] = 0
            for x in range(1, B + c + 1):
                mv = INF
                for a in A:
                    if x >= a:
                        v = L[x - a] + 1
                        if v < mv:
                            mv = v
                L[x] = mv
            # Verify Theorem 3(a) exact global length formula for EVERY x in [0, B + c]
            dm = d**m
            for x in range(0, B + c + 1):
                if x < dm:
                    expected_L = max(to_base_d(x, d, m))
                else:
                    expected_L = (x + c - 1) // c
                assert L[x] == expected_L, f"L mismatch A_{{{m},{d}}} x={x}: {L[x]} != {expected_L}"
            # Verify Theorem 3(b) exact Peak set and exact cardinality
            pks = [x for x in range(1, B + 1) if all(L[x + a] <= L[x] for a in A)]
            expected_pks = [x for x in range(0, (d - 2) * c + 1) if max(to_base_d(x, d, m)) == d - 1]
            assert pks == expected_pks
            expected_cnt = (d - 2) * c + 1 - (d - 1)**m
            assert len(pks) == expected_cnt
            t_r1 = d**m - (d - 1)**m
            assert expected_cnt + c == t_r1
            hypercube_peak_records.append({
                "m": m,
                "d": d,
                "e": 1 << m,
                "c": c,
                "peaks": expected_cnt,
                "t_r1": t_r1,
                "beats_2c_minus_3": t_r1 > 2 * c - 3,
                "peak_over_c": round(expected_cnt / c, 6),
                "t_r1_over_c": round(t_r1 / c, 6),
            })

    summary["theorem_3_hypercube_peaks"] = {
        "total_hypercube_families_verified": len(hypercube_peak_records),
        "first_ceiling_breaker": next(r for r in hypercube_peak_records if r["beats_2c_minus_3"]),
        "max_c_verified": max(r["c"] for r in hypercube_peak_records),
        "max_peaks_verified": max(r["peaks"] for r in hypercube_peak_records),
        "records": hypercube_peak_records,
    }
    print(f"    OK: {len(hypercube_peak_records)} hypercube families verified (max c={summary['theorem_3_hypercube_peaks']['max_c_verified']}, max |Peak|={summary['theorem_3_hypercube_peaks']['max_peaks_verified']}), 0 mismatches.")

    # =======================================================================
    # 4. THEOREM 3(c) & THEOREM 4: Exact Full-Period Semigroup Verification
    #    (Ap, PF_upper(r), t(M_n), F(M_n), g(M_n), Wilf positivity)
    # =======================================================================
    print("[4/5] Verifying Theorems 3(c) & 4 (exact Dijkstra full-period invariants + Wilf)...")
    semigroup_families = [
        (2, 3), (2, 4), (2, 5), (2, 6),
        (3, 3), (3, 4), (3, 5), (3, 6),
        (4, 3), (4, 4),
    ]
    total_semigroups_verified = 0
    min_wilf_ratio_exact = Fraction(10**9, 1)
    min_wilf_witness = None
    upper_profiles = {}
    family_stats = []

    for m, d in semigroup_families:
        A = hypercube_A(m, d)
        c = A[-1]
        e = 1 << m
        peak_cnt = (d - 2) * c + 1 - (d - 1)**m
        # Verify full period starting right at n = d*c = d^m + c - 1!
        n_start = d * c
        n_end = n_start + (c + 2 if c >= 43 else 2 * c + 1)
        prof = {}
        for n in range(n_start, n_end + 1):
            pf, F, g, ap = exact_semigroup_invariants(A, n)
            r = n % c
            u_pred = pred_hypercube_upper(A, c, r)
            t_pred = peak_cnt + u_pred
            F_pred = pred_hypercube_F(c, n)
            g_pred = pred_hypercube_genus(m, d, n)
            assert len(pf) == t_pred, f"Type mismatch A_{{{m},{d}}} n={n}"
            assert F == F_pred, f"F mismatch A_{{{m},{d}}} n={n}"
            assert g == g_pred, f"g mismatch A_{{{m},{d}}} n={n}"
            # Verify Ap(M_n, n) == {L(x)*n + x : 0 <= x < n}
            dm = d**m
            for x in range(n):
                lx = max(to_base_d(x, d, m)) if x < dm else (x + c - 1) // c
                assert ap[x] == lx * n + x
            # Exact Wilf check: e * (F + 1 - g) >= F + 1
            sporadic = F + 1 - g
            assert e * sporadic >= F + 1
            w_rat = Fraction(e * sporadic, F + 1)
            if w_rat < min_wilf_ratio_exact:
                min_wilf_ratio_exact = w_rat
                min_wilf_witness = (m, d, n)
            if r not in prof:
                prof[r] = u_pred
            total_semigroups_verified += 1
        upper_profiles[(m, d)] = [prof[r] for r in range(c)]
        family_stats.append({
            "m": m,
            "d": d,
            "c": c,
            "n_range": [n_start, n_end],
            "count": n_end - n_start + 1,
            "t_r1": d**m - (d - 1)**m,
            "t_r0": d**m - (d - 1)**m - 1,
            "PF_upper_min": min(prof.values()),
            "PF_upper_max": max(prof.values()),
        })

    # Verify Wilf integer inequality across m=2..25, d=3..300
    wilf_ineq_pairs = 0
    for m in range(2, 26):
        for d in range(3, 301):
            lhs = (1 << m) * ((m + 1) * (d - 1) * (d**m) + (d - 1)**(m + 2))
            rhs = (m + 1) * (d * d * (d**m - 1) + d * (d - 1))
            assert lhs > rhs
            wilf_ineq_pairs += 1

    # Verify exact coupled diagonal explosion A_{d, d} for d = 3..40 (pure big ints)
    diag_records = []
    for d in range(3, 41):
        c = (d**d - 1) // (d - 1)
        t_r1 = d**d - (d - 1)**d
        # Exact ratio t_r1 / c as Fraction
        ratio = t_r1 / c
        log_c = math.log(c)
        loglog_c = math.log(log_c)
        # Verify exact elementary lower bound: for all d >= 3, (d-1)^d / d^d < 1/e < 1/2
        # -> 2 * (d-1)^d < d^d? Check: (2/3)^3 = 8/27 < 1/2, (3/4)^4 = 81/256 < 1/2, ...
        assert 2 * ((d - 1)**d) < d**d
        assert 2 * t_r1 > (d - 1) * c
        diag_records.append({
            "d": d,
            "log10_c": round(math.log10(c), 4),
            "t_over_c": round(ratio, 6),
            "scaled_by_loglog_over_log": round(ratio * loglog_c / log_c, 6),
        })

    # Also compute exact transient convergence trajectories for Fig 3(a): A_{2,5} and A_{3,4}
    traj_25 = []
    A25 = hypercube_A(2, 5)
    for n in range(4, 42):
        pf, _, _, _ = exact_semigroup_invariants(A25, n)
        traj_25.append((n, len(pf)))
    traj_34 = []
    A34 = hypercube_A(3, 4)
    for n in range(15, 112):
        pf, _, _, _ = exact_semigroup_invariants(A34, n)
        traj_34.append((n, len(pf)))

    summary["theorem_4_hypercube_semigroups"] = {
        "total_semigroups_exhaustively_verified": total_semigroups_verified,
        "families": family_stats,
        "min_wilf_ratio_exact": str(min_wilf_ratio_exact),
        "min_wilf_ratio_float": round(float(min_wilf_ratio_exact), 6),
        "min_wilf_witness": list(min_wilf_witness),
        "wilf_global_inequality_pairs_verified": wilf_ineq_pairs,
    }
    summary["asymptotic_explosion"] = {
        "diagonal_d_range": [3, 40],
        "diagonal_sample": [diag_records[0], diag_records[7], diag_records[17], diag_records[27], diag_records[-1]],
    }
    print(f"    OK: {total_semigroups_verified} shifted hypercube semigroups + {wilf_ineq_pairs} Wilf pairs + diagonal d=3..40 verified, 0 mismatches.")

    # =======================================================================
    # 5. GENERATE 3 PUBLICATION-QUALITY 300-DPI FIGURES
    # =======================================================================
    print("[5/5] Generating 3 publication-quality 300-DPI figures...")
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
    })

    # --- FIGURE 1: Type Explosion vs Span c & Periodic Upper-Band Profile ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    colors = {2: "#1f77b4", 3: "#d62728", 4: "#2ca02c", 5: "#9467bd"}
    markers = {2: "o", 3: "s", 4: "^", 5: "D"}
    for m in [2, 3, 4, 5]:
        recs = [r for r in hypercube_peak_records if r["m"] == m]
        cs = [r["c"] for r in recs]
        ratios = [r["t_r1"] / r["c"] for r in recs]
        ax1.plot(cs, ratios, marker=markers[m], markersize=4.5, linewidth=1.7,
                 color=colors[m], label=rf"$A_{{{m},d}}$ ($e={1<<m}$, $\lim = {m}$)")
        ax1.axhline(m, color=colors[m], linestyle=":", linewidth=0.9, alpha=0.55)
    # Coupled diagonal d = m for d = 3..7
    diag_cs = [(d**d - 1) // (d - 1) for d in range(3, 8)]
    diag_rs = [(d**d - (d - 1)**d) / ((d**d - 1) // (d - 1)) for d in range(3, 8)]
    ax1.plot(diag_cs, diag_rs, color="#111111", linestyle="--", marker="*",
             markersize=7.5, linewidth=1.8, label=r"Diagonal $A_{d,d}$ ($\Omega(\ln c / \ln\ln c)$)")
    # Highlight 4-gen ceiling y = 2 and first ceiling breaker A_{3,6}
    ax1.axhline(2.0, color="#555555", linestyle="-.", linewidth=1.2, label=r"$e=4$ ceiling $2c-3$ ($\lim = 2$)")
    ax1.annotate(r"$A_{3,5}$: $c=31, t=61 > 2c-3$",
                 xy=(31, 61 / 31), xytext=(95, 1.35),
                 arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.1, connectionstyle="arc3,rad=-0.12"),
                 fontsize=8.2, color="#b01c1c", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#d62728", alpha=0.92))
    ax1.annotate(r"$A_{3,6}$: $c=43, t=91 > 2c$",
                 xy=(43, 91 / 43), xytext=(120, 0.90),
                 arrowprops=dict(arrowstyle="->", color="#8c1515", lw=1.1, connectionstyle="arc3,rad=-0.15"),
                 fontsize=8.2, color="#8c1515", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#8c1515", alpha=0.92))
    ax1.set_xscale("log")
    ax1.set_xlabel(r"Span $c = (d^m - 1)/(d - 1)$ (log scale)")
    ax1.set_ylabel(r"Asymptotic type-to-span ratio $t(M_n)/c$ at $n \equiv 1\ (\mathrm{mod}\ c)$")
    ax1.set_title(r"(a) Exact Type Explosion of Base-$d$ Hypercube Curves $A_{m,d}$")
    ax1.set_ylim(0.5, 5.4)
    ax1.grid(True, which="both", linestyle="--", alpha=0.28)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): Upper-band profile |PF_upper(A_{m,d}, r)| / c vs r / c
    prof_specs = [
        ((2, 6), "#1f77b4", "o", r"$A_{2,6}$ ($c=7$)"),
        ((3, 4), "#d62728", "s", r"$A_{3,4}$ ($c=21$)"),
        ((3, 6), "#ff7f0e", "^", r"$A_{3,6}$ ($c=43$)"),
        ((4, 3), "#2ca02c", "D", r"$A_{4,3}$ ($c=40$)"),
        ((4, 4), "#9467bd", "v", r"$A_{4,4}$ ($c=85$)"),
    ]
    for (m, d), col, mk, lbl in prof_specs:
        c = (d**m - 1) // (d - 1)
        vals = upper_profiles[(m, d)]
        xs = [r / c for r in range(c)]
        ys = [v / c for v in vals]
        ax2.plot(xs, ys, marker=mk, markersize=3.2, linewidth=1.4, color=col, label=lbl, alpha=0.9)
    ax2.axhline(1.0, color="#333333", linestyle="-.", linewidth=1.1, label=r"Universal upper ceiling $|\mathrm{PF}_{\mathrm{upper}}|=c$")
    ax2.set_xlabel(r"Normalized residue $r / c$ ($r = n\ \mathrm{mod}\ c$)")
    ax2.set_ylabel(r"Normalized upper band $|\mathrm{PF}_{\mathrm{upper}}(A_{m,d}, r)| / c$")
    ax2.set_title(r"(b) Exact Periodic Upper-Band Profile & Saturation at $r=1$")
    ax2.set_xlim(-0.02, 1.02)
    ax2.set_ylim(0.25, 1.07)
    ax2.grid(True, linestyle="--", alpha=0.28)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)

    fig.tight_layout()
    fig1_path = os.path.join(FIG_DIR, "fig1_hypercube_type_explosion.png")
    fig.savefig(fig1_path, dpi=300)
    plt.close(fig)

    # --- FIGURE 2: Base-d Carry Geometry of A_{3,4} & 4-Generator Heatmap ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), dpi=300)
    # Panel (a): 2D slice view of the 4x4x4 base-4 cube for A_{3,4} (c=21, (d-2)c=42)
    # Lay out the four x_2 = 0, 1, 2, 3 slices side-by-side in a 4 x 16 grid!
    grid = np.zeros((4, 19), dtype=float)
    grid[:] = np.nan
    for x2 in range(4):
        col_off = x2 * 5
        for x1 in range(4):
            for x0 in range(4):
                x = x0 + 4 * x1 + 16 * x2
                if x <= 42 and max(x0, x1, x2) == 3:
                    val = 2.0  # Peak!
                elif x <= 42:
                    val = 1.0  # Non-peak interior (digits in {0,1,2})
                else:
                    val = 0.0  # Above carry cutoff x > (d-2)c = 42
                grid[3 - x1, col_off + x0] = val
    from matplotlib.colors import ListedColormap
    cmap = ListedColormap(["#d9d9d9", "#9ecae1", "#d62728"])
    im1 = ax1.imshow(grid, cmap=cmap, vmin=0, vmax=2, aspect="equal")
    for x2 in range(4):
        col_off = x2 * 5
        for x1 in range(4):
            for x0 in range(4):
                x = x0 + 4 * x1 + 16 * x2
                txt_col = "white" if (x <= 42 and max(x0, x1, x2) == 3) else "#222222"
                ax1.text(col_off + x0, 3 - x1, str(x), ha="center", va="center",
                         fontsize=6.8, color=txt_col, fontweight="bold" if txt_col == "white" else "normal")
        ax1.text(col_off + 1.5, -0.78, rf"$x_2={x2}$", ha="center", va="center", fontsize=8.8, fontweight="bold")
    ax1.set_yticks([0, 1, 2, 3])
    ax1.set_yticklabels(["3", "2", "1", "0"])
    ax1.set_ylabel(r"Middle base-4 digit $x_1$")
    ax1.set_xticks([0, 1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18])
    ax1.set_xticklabels(["0", "1", "2", "3"] * 4, fontsize=7.5)
    ax1.set_xlabel(r"Least-significant base-4 digit $x_0$ (four slices $x_2 \in \{0,1,2,3\}$)")
    ax1.set_title(r"(a) Exact Base-$4$ Carry-Boundary Peaks of $A_{3,4}$ ($|\mathrm{Peak}|=16$)", pad=20)
    from matplotlib.patches import Patch
    legend_handles = [
        Patch(facecolor="#d62728", label=r"$\mathrm{Peak}(A_{3,4})$: $x \leq 42, \max x_j = 3$ (16)"),
        Patch(facecolor="#9ecae1", label=r"Interior: $x \leq 42, \max x_j \leq 2$ (27)"),
        Patch(facecolor="#d9d9d9", label=r"Above cutoff: $43 \leq x \leq 63$ (21)"),
    ]
    ax1.legend(handles=legend_handles, loc="upper center", bbox_to_anchor=(0.5, -0.58),
               ncol=1, fontsize=8.0, frameon=True)

    # Panel (b): Heatmap of |Peak(1, b, c)| / (c - 3) for 4 <= c <= 40, 2 <= b < c
    sub = heatmap_vals[4:heatmap_c_max + 1, 2:heatmap_c_max]
    im2 = ax2.imshow(sub, origin="lower", aspect="auto", cmap="YlOrRd", vmin=0.0, vmax=1.0,
                     extent=[1.5, heatmap_c_max - 0.5, 3.5, heatmap_c_max + 0.5])
    cbar = fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.03)
    cbar.set_label(r"$|\mathrm{Peak}(1,b,c)| / (c - 3)$")
    ax2.plot([3, heatmap_c_max - 1], [4, heatmap_c_max], color="#111111", linestyle="--",
             linewidth=1.0, label=r"$b = c - 1$ (ratio $= 1$)")
    ax2.plot([3, heatmap_c_max - 2], [5, heatmap_c_max], color="#1f77b4", linestyle=":",
             linewidth=1.2, label=r"$b = c - 2$ (ratio $\leq 1/2$)")
    ax2.set_xlabel(r"Middle generator $b$")
    ax2.set_ylabel(r"Span $c$")
    ax2.set_title(r"(b) Sharp Phase Gap for $A=\{1,b,c\}$ ($c \leq 40$)")
    ax2.legend(loc="lower right", fontsize=8.0, frameon=True)

    fig.tight_layout()
    fig2_path = os.path.join(FIG_DIR, "fig2_base_d_cube_shell_and_4gen_map.png")
    fig.savefig(fig2_path, dpi=300, bbox_inches="tight")
    plt.close(fig)

    # --- FIGURE 3: Vu Periodicity Convergence & Universal Wilf Margin ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.2), dpi=300)
    ns25, ts25 = zip(*traj_25)
    ns34, ts34 = zip(*traj_34)
    ax1.plot(ns25, ts25, color="#1f77b4", marker="o", markersize=3.2, linewidth=1.3,
             label=r"$A_{2,5}$ ($c=6$, $N_0=20=c^2-3c+2$)")
    ax1.axvline(20, color="#1f77b4", linestyle="--", linewidth=1.1, alpha=0.8)
    ax1.plot(ns34, ts34, color="#d62728", marker="s", markersize=2.6, linewidth=1.3,
             label=r"$A_{3,4}$ ($c=21$, $N_0=52 < dc=84$)")
    ax1.axvline(52, color="#d62728", linestyle="--", linewidth=1.1, alpha=0.8)
    ax1.axvline(84, color="#d62728", linestyle=":", linewidth=1.1, alpha=0.8,
                label=r"Certified $n = dc = 84$ for $A_{3,4}$")
    ax1.set_xlabel(r"Shift parameter $n$")
    ax1.set_ylabel(r"Cohen--Macaulay type $t(M_n(A))$")
    ax1.set_title(r"(a) Exact Convergence to $c$-Periodic Asymptotic Type")
    ax1.grid(True, linestyle="--", alpha=0.28)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True)

    # Panel (b): Exact Wilf margin e * n(M_n) / (F(M_n) + 1) by family
    fam_labels = []
    fam_mins = []
    fam_maxs = []
    fam_cols = []
    for m, d in semigroup_families:
        A = hypercube_A(m, d)
        c = A[-1]
        e = 1 << m
        ratios = []
        n_start = d * c
        n_end = n_start + (c + 2 if c >= 43 else 2 * c + 1)
        for n in range(n_start, n_end + 1):
            F = pred_hypercube_F(c, n)
            g = pred_hypercube_genus(m, d, n)
            ratios.append(e * (F + 1 - g) / (F + 1))
        fam_labels.append(rf"$A_{{{m},{d}}}$")
        fam_mins.append(min(ratios))
        fam_maxs.append(max(ratios))
        fam_cols.append(colors[m])
    xpos = np.arange(len(fam_labels))
    ax2.bar(xpos, fam_mins, width=0.58, color=fam_cols, alpha=0.82, edgecolor="#222222", linewidth=0.7,
            label=r"Minimum $e \cdot n(M_n)/(F(M_n)+1)$ over period")
    ax2.scatter(xpos, fam_maxs, color="#111111", marker="^", s=26, zorder=5,
                label=r"Maximum over verified period")
    ax2.axhline(1.0, color="#d62728", linestyle="-.", linewidth=1.3, label=r"Wilf threshold $= 1.0$")
    ax2.set_xticks(xpos)
    ax2.set_xticklabels(fam_labels, rotation=28, ha="right")
    ax2.set_ylabel(r"Exact Wilf ratio $e \cdot n(M_n) / (F(M_n) + 1)$")
    ax2.set_title(r"(b) Exact Wilf Positivity Across Hypercube Families")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.28)
    ax2.legend(loc="upper left", fontsize=8.0, frameon=True)

    fig.tight_layout()
    fig3_path = os.path.join(FIG_DIR, "fig3_vu_threshold_and_wilf_margin.png")
    fig.savefig(fig3_path, dpi=300)
    plt.close(fig)

    for fn in [fig1_path, fig2_path, fig3_path]:
        with open(fn, "rb") as f:
            h = hashlib.sha256(f.read()).hexdigest()
        summary["figures"][os.path.basename(fn)] = {"size_bytes": os.path.getsize(fn), "sha256": h}

    json_path = os.path.join(OUT_DIR, "verification_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"ALL F11 CHECKS PASSED! Summary written to {json_path}")


if __name__ == "__main__":
    main()
