"""Zero-float exact integer verifier & 300-DPI figure generator for Frontier F18:
Sharp Nested-Pair Balance Laws, Single-Separator Bijections, and Unconditional
1/3-2/3 Resolution for Bounded-Magnitude and Sparse-Middle Height-3 Interval Orders.

All mathematical assertions use exact Python int and fractions.Fraction arithmetic ONLY.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import random
import time
from pathlib import Path

# Resolve project root cleanly from both python/ and staged src/python/
_HERE = Path(__file__).resolve()
if _HERE.parent.name == "python" and _HERE.parent.parent.name == "src":
    ROOT = _HERE.parents[2]
else:
    ROOT = _HERE.parents[1]


# ---------------------------------------------------------------------------
# Exact integer DP for linear extensions, pairwise counts, and gap counts N_k
# ---------------------------------------------------------------------------

def preds_from_intervals(ivs: list[tuple[int, int]]) -> list[int]:
    n = len(ivs)
    preds = [0] * n
    for i in range(n):
        ri = ivs[i][1]
        for j in range(n):
            if ri < ivs[j][0]:
                preds[j] |= 1 << i
    return preds


def exact_le_and_pairs(n: int, preds: list[int]) -> tuple[int, list[list[int]]]:
    """Exact total linear extensions and pairwise count[i][j] = #{pi : pi(i) < pi(j)}."""
    downsets = [0]
    seen = {0}
    idx = 0
    while idx < len(downsets):
        mask = downsets[idx]
        idx += 1
        for v in range(n):
            if not (mask & (1 << v)) and (preds[v] & mask) == preds[v]:
                nm = mask | (1 << v)
                if nm not in seen:
                    seen.add(nm)
                    downsets.append(nm)
    full = (1 << n) - 1
    up = {0: 1}
    for mask in downsets[1:]:
        s = 0
        for v in range(n):
            if mask & (1 << v):
                pm = mask ^ (1 << v)
                if pm in up and (preds[v] & pm) == preds[v]:
                    s += up[pm]
        up[mask] = s
    tot = up[full]
    dn = {full: 1}
    for mask in reversed(downsets[:-1]):
        s = 0
        for v in range(n):
            if not (mask & (1 << v)) and (preds[v] & mask) == preds[v]:
                s += dn[mask | (1 << v)]
        dn[mask] = s
    cnt = [[0] * n for _ in range(n)]
    for mask in downsets:
        u = up[mask]
        for i in range(n):
            if not (mask & (1 << i)) and (preds[i] & mask) == preds[i]:
                w = u * dn[mask | (1 << i)]
                for j in range(n):
                    if j != i and not (mask & (1 << j)):
                        cnt[i][j] += w
    return tot, cnt


def exact_gap_distribution(n: int, preds: list[int], x: int, y: int) -> dict[int, int]:
    """Compute exact N_k(x, y) = #{pi : pi(y) - pi(x) = k} via exact down-set DP."""
    # Build valid down-sets grouped by popcount
    downsets = [0]
    seen = {0}
    idx = 0
    while idx < len(downsets):
        mask = downsets[idx]
        idx += 1
        for v in range(n):
            if not (mask & (1 << v)) and (preds[v] & mask) == preds[v]:
                nm = mask | (1 << v)
                if nm not in seen:
                    seen.add(nm)
                    downsets.append(nm)
    full = (1 << n) - 1
    up = {0: 1}
    for mask in downsets[1:]:
        s = 0
        for v in range(n):
            if mask & (1 << v):
                pm = mask ^ (1 << v)
                if pm in up and (preds[v] & pm) == preds[v]:
                    s += up[pm]
        up[mask] = s
    dn = {full: 1}
    for mask in reversed(downsets[:-1]):
        s = 0
        for v in range(n):
            if not (mask & (1 << v)) and (preds[v] & mask) == preds[v]:
                s += dn[mask | (1 << v)]
        dn[mask] = s

    # For k > 0 (x before y): count LEs where x is placed at mask1 (size s1) and y at mask2 (size s2 = s1 + k)
    # DP: for each valid downset containing x and NOT y, count paths from just-after-x weighted by up[mask1]!
    # Actually track mid[mask][s1] = sum of up[mask1] * #{paths from mask1|(1<<x) to mask without y}
    # Since n <= 7 here, direct mid DP is super fast!
    mid_xy: dict[tuple[int, int], int] = {}
    mid_yx: dict[tuple[int, int], int] = {}
    for mask in downsets:
        if not (mask & (1 << x)) and not (mask & (1 << y)):
            s1 = mask.bit_count()
            if (preds[x] & mask) == preds[x]:
                nm = mask | (1 << x)
                mid_xy[(nm, s1)] = mid_xy.get((nm, s1), 0) + up[mask]
            if (preds[y] & mask) == preds[y]:
                nm = mask | (1 << y)
                mid_yx[(nm, s1)] = mid_yx.get((nm, s1), 0) + up[mask]

    # Propagate in increasing popcount order
    by_size: list[list[int]] = [[] for _ in range(n + 1)]
    for mask in downsets:
        by_size[mask.bit_count()].append(mask)

    Nk: dict[int, int] = {}
    for sz in range(1, n):
        for mask in by_size[sz]:
            # xy paths: mask has x, not y
            if (mask & (1 << x)) and not (mask & (1 << y)):
                for s1 in range(sz):
                    val = mid_xy.get((mask, s1), 0)
                    if val == 0:
                        continue
                    if (preds[y] & mask) == preds[y]:
                        k = sz - s1
                        Nk[k] = Nk.get(k, 0) + val * dn[mask | (1 << y)]
                    for v in range(n):
                        if v != y and not (mask & (1 << v)) and (preds[v] & mask) == preds[v]:
                            nm = mask | (1 << v)
                            mid_xy[(nm, s1)] = mid_xy.get((nm, s1), 0) + val
            # yx paths: mask has y, not x
            if (mask & (1 << y)) and not (mask & (1 << x)):
                for s1 in range(sz):
                    val = mid_yx.get((mask, s1), 0)
                    if val == 0:
                        continue
                    if (preds[x] & mask) == preds[x]:
                        k = -(sz - s1)
                        Nk[k] = Nk.get(k, 0) + val * dn[mask | (1 << x)]
                    for v in range(n):
                        if v != x and not (mask & (1 << v)) and (preds[v] & mask) == preds[v]:
                            nm = mask | (1 << v)
                            mid_yx[(nm, s1)] = mid_yx.get((nm, s1), 0) + val
    return Nk


def best_balance(n: int, preds: list[int], tot: int, cnt: list[list[int]]) -> tuple[Fraction, tuple[int, int]]:
    best = Fraction(0)
    bp = (0, 1)
    for i in range(n):
        for j in range(i + 1, n):
            if not ((preds[j] >> i) & 1) and not ((preds[i] >> j) & 1):
                c = cnt[i][j]
                b = Fraction(min(c, tot - c), tot)
                if b > best:
                    best = b
                    bp = (i, j)
    return best, bp


def is_linear_sum_reducible(m: int, ivs: list[tuple[int, int]]) -> bool:
    for k in range(1, m):
        if all(r <= k or l >= k + 1 for l, r in ivs):
            return True
    return False


# ---------------------------------------------------------------------------
# Pillar 1: Exhaustive certification of ALL twin-free interval orders m <= 5
# ---------------------------------------------------------------------------

def verify_magnitude_le_5() -> tuple[dict, dict[int, list[Fraction]]]:
    t0 = time.perf_counter()
    per_m = {}
    all_irred_balances: dict[int, list[Fraction]] = {}
    total_tf = 0
    total_irred = 0
    total_nested_irred = 0

    for m in (2, 3, 4, 5):
        pairs = [(l, r) for l in range(1, m + 1) for r in range(l, m + 1)]
        num_p = len(pairs)
        full = (1 << m) - 1
        tf_cnt = 0
        irred_cnt = 0
        nested_cnt = 0
        eq_third_cnt = 0
        worst = Fraction(1)
        worst_ivs = None
        worst_tot = 0
        bals: list[Fraction] = []

        for mask in range(1, 1 << num_p):
            lm = rm = 0
            ivs = []
            for i in range(num_p):
                if (mask >> i) & 1:
                    l, r = pairs[i]
                    lm |= 1 << (l - 1)
                    rm |= 1 << (r - 1)
                    ivs.append((l, r))
            if lm != full or rm != full:
                continue
            n = len(ivs)
            if n == m:  # chain [(1,1),...,(m,m)]
                continue
            tf_cnt += 1
            if is_linear_sum_reducible(m, ivs):
                continue
            irred_cnt += 1
            if any(ivs[i][0] < ivs[j][0] and ivs[j][1] < ivs[i][1] for i in range(n) for j in range(n)):
                nested_cnt += 1
            preds = preds_from_intervals(ivs)
            tot, cnt = exact_le_and_pairs(n, preds)
            b, _ = best_balance(n, preds, tot, cnt)
            assert b >= Fraction(1, 3), f"Counterexample at m={m}: {ivs} has {b}"
            if m >= 3:
                assert b > Fraction(1, 3), f"Unexpected equality 1/3 at m={m}: {ivs}"
            if b == Fraction(1, 3):
                eq_third_cnt += 1
            bals.append(b)
            if b < worst:
                worst = b
                worst_ivs = ivs
                worst_tot = tot

        # Verify unique staircase semiorder minimum
        staircase = [(1, 1)] + [x for k in range(1, m) for x in ((k, k + 1), (k + 1, k + 1))]
        staircase.sort()
        assert worst_ivs == staircase, f"m={m} worst {worst_ivs} != staircase {staircase}"
        # Verify uniqueness of minimum among irreducible skeletons
        min_count = sum(1 for b in bals if b == worst)
        assert min_count == 1, f"m={m} expected unique minimizer, got {min_count}"

        total_tf += tf_cnt
        total_irred += irred_cnt
        total_nested_irred += nested_cnt
        all_irred_balances[m] = bals
        per_m[str(m)] = {
            "twin_free_non_chain": tf_cnt,
            "irreducible": irred_cnt,
            "irreducible_with_strict_nesting": nested_cnt,
            "irreducible_eq_one_third": eq_third_cnt,
            "worst_irreducible_balance": str(worst),
            "worst_irreducible_le_count": worst_tot,
            "unique_minimizer_is_staircase": True,
        }

    return {
        "magnitudes_certified": [2, 3, 4, 5],
        "total_twin_free_non_chain": total_tf,
        "total_irreducible": total_irred,
        "total_irreducible_with_strict_nesting": total_nested_irred,
        "global_irreducible_m3_to_m5_floor": "14/39",
        "per_magnitude": per_m,
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }, all_irred_balances


# ---------------------------------------------------------------------------
# Pillar 2: Single-pivot Height-3 residual skeletons at m = 6, 7 (closing s=1)
# ---------------------------------------------------------------------------

def verify_single_pivot_height3_residuals() -> tuple[dict, list[dict]]:
    """Certify EVERY twin-free single-pivot (|L_2| = 1) height-3 interval order
    of magnitudes m = 6 and m = 7 (both without and with the isolated interval [1, m],
    totaling 200 skeletons: 80 at m=6 and 120 at m=7)."""
    t0 = time.perf_counter()
    checked = 0
    escaped_single_sep = 0
    worst = Fraction(1)
    worst_rec = None
    records = []

    for m in (6, 7):
        for lb in range(2, m):
            for rb in range(lb, m):
                # In Fishburn canonical form with L_2 = {(lb, rb)}:
                # Every r in {1..m-1}\{rb} MUST appear in R_1; rb may or may not appear in R_1.
                # Every l in {2..m}\{lb} MUST appear in L_3; lb may or may not appear in L_3.
                # In addition, the isolated interval (1, m) may or may not be included.
                base_r1 = [r for r in range(1, m) if r != rb]
                base_l3 = [l for l in range(2, m + 1) if l != lb]
                for inc_rb in (False, True):
                    for inc_lb in (False, True):
                        for inc_iso in (False, True):
                            r1s = sorted(base_r1 + ([rb] if inc_rb else []))
                            l3s = sorted(base_l3 + ([lb] if inc_lb else []))
                            ivs = [(1, r) for r in r1s] + [(lb, rb)] + [(l, m) for l in l3s]
                            if inc_iso:
                                ivs.append((1, m))
                            n = len(ivs)
                            has_upper_consec = any((r in r1s and (r + 1) in r1s) for r in range(lb, m - 1))
                            has_lower_consec = any((l in l3s and (l + 1) in l3s) for l in range(2, rb))
                            preds = preds_from_intervals(ivs)
                            tot, cnt = exact_le_and_pairs(n, preds)
                            b, bp = best_balance(n, preds, tot, cnt)
                            assert b >= Fraction(1, 3), f"Single-pivot failure at m={m}, b=({lb},{rb}), iso={inc_iso}: {b}"
                            checked += 1
                            if not (has_upper_consec or has_lower_consec):
                                escaped_single_sep += 1
                            rec = {
                                "m": m, "lb": lb, "rb": rb,
                                "inc_rb": inc_rb, "inc_lb": inc_lb, "inc_iso": inc_iso,
                                "n": n, "le_count": tot,
                                "balance": str(b),
                                "analytic_single_sep": has_upper_consec or has_lower_consec,
                            }
                            records.append(rec)
                            if b < worst:
                                worst = b
                                worst_rec = rec

    return {
        "magnitudes": [6, 7],
        "total_single_pivot_skeletons": checked,
        "connected_skeletons_without_isolated": checked // 2,
        "disconnected_skeletons_with_isolated_1_m": checked // 2,
        "escaped_consecutive_single_separator": escaped_single_sep,
        "worst_balance": str(worst),
        "worst_case": worst_rec,
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }, records


# ---------------------------------------------------------------------------
# Pillar 3: Exhaustive audit of ALL 1,307 unlabeled Fishburn interval orders n<=7
# ---------------------------------------------------------------------------

def canonical_interval_orders(n: int) -> list[tuple[int, list[tuple[int, int]]]]:
    results = []
    for m in range(1, n + 1):
        pairs = [(l, r) for l in range(1, m + 1) for r in range(l, m + 1)]
        num_p = len(pairs)
        full = (1 << m) - 1

        def bt(idx: int, rem: int, lmask: int, rmask: int, cur: list[tuple[int, int]]):
            if rem == 0:
                if lmask == full and rmask == full:
                    results.append((m, list(cur)))
                return
            if idx == num_p:
                return
            if (m - lmask.bit_count()) > rem or (m - rmask.bit_count()) > rem:
                return
            l, r = pairs[idx]
            cur.append((l, r))
            bt(idx, rem - 1, lmask | (1 << (l - 1)), rmask | (1 << (r - 1)), cur)
            cur.pop()
            bt(idx + 1, rem, lmask, rmask, cur)

        bt(0, n, 0, 0, [])
    return results


def verify_all_fishburn_le_7() -> tuple[dict, list[tuple[Fraction, Fraction]]]:
    """Exhaustively audit all 1,307 unlabeled interval orders for n = 1..7."""
    t0 = time.perf_counter()
    fishburn_counts = {}
    total_posets = 0
    non_chain_posets = 0
    total_incomp_pairs = 0
    dom_pairs = 0
    nested_pairs = 0
    nested_le_1 = 0
    nested_le_2_3 = 0
    k_sep_pairs_checked = 0
    single_sep_pairs_checked = 0
    nested_scatter: list[tuple[Fraction, Fraction]] = []

    expected_fishburn = {1: 1, 2: 2, 3: 5, 4: 15, 5: 53, 6: 217, 7: 1014}

    for n in range(1, 8):
        ios = canonical_interval_orders(n)
        assert len(ios) == expected_fishburn[n], f"Fishburn count mismatch at n={n}: {len(ios)}"
        fishburn_counts[str(n)] = len(ios)
        total_posets += len(ios)

        for m, ivs in ios:
            preds = preds_from_intervals(ivs)
            edges = sum(p.bit_count() for p in preds)
            if edges == n * (n - 1) // 2:
                continue
            non_chain_posets += 1
            tot, cnt = exact_le_and_pairs(n, preds)
            b, _ = best_balance(n, preds, tot, cnt)
            assert b >= Fraction(1, 3)

            # Average heights h(i) = 1 + sum_{j != i} P(j < i)
            h = [Fraction(1) + sum(Fraction(cnt[j][i], tot) for j in range(n) if j != i) for i in range(n)]

            # Down-sets and up-sets
            D = [preds[i] for i in range(n)]
            U = [0] * n
            for i in range(n):
                for j in range(n):
                    if (preds[j] >> i) & 1:
                        U[i] |= 1 << j

            for i in range(n):
                for j in range(i + 1, n):
                    if ((preds[j] >> i) & 1) or ((preds[i] >> j) & 1):
                        continue
                    total_incomp_pairs += 1
                    li, ri = ivs[i]
                    lj, rj = ivs[j]

                    # Verify k-separator bound whenever D(x)=D(y) and U(x) supset U(y) with U(w) subset U(y)
                    for x, y in ((i, j), (j, i)):
                        if D[x] == D[y] and (U[y] & U[x]) == U[y] and U[x] != U[y]:
                            W_mask = U[x] ^ U[y]
                            ok_up = True
                            for w in range(n):
                                if (W_mask >> w) & 1:
                                    if (U[w] & U[y]) != U[w]:
                                        ok_up = False
                                        break
                            if ok_up:
                                k = W_mask.bit_count()
                                p_yx = Fraction(cnt[y][x], tot)
                                assert Fraction(1, k + 2) <= p_yx <= Fraction(1, 2)
                                k_sep_pairs_checked += 1
                                if k == 1:
                                    single_sep_pairs_checked += 1

                    # Classify into Type I (Dominance) or Type II (Nested)
                    is_nest_ij = (li <= lj and rj <= ri)
                    is_nest_ji = (lj <= li and ri <= rj)
                    is_dom_ij = (li <= lj and ri <= rj)
                    is_dom_ji = (lj <= li and rj <= ri)
                    assert is_nest_ij or is_nest_ji or is_dom_ij or is_dom_ji

                    Nk = exact_gap_distribution(n, preds, i, j)
                    # Check universal N_1 = N_{-1} and gap inclusion-exclusion N_2 <= N_1 + N_3
                    assert Nk.get(1, 0) == Nk.get(-1, 0)
                    assert Nk.get(2, 0) <= Nk.get(1, 0) + Nk.get(3, 0)
                    assert Nk.get(-2, 0) <= Nk.get(-1, 0) + Nk.get(-3, 0)

                    if is_nest_ij or is_nest_ji:
                        nested_pairs += 1
                        # Double monotonicity on BOTH sides!
                        for k in range(1, n):
                            assert Nk.get(k, 0) >= Nk.get(k + 1, 0)
                            assert Nk.get(-k, 0) >= Nk.get(-(k + 1), 0)
                        # Verify second-moment a_1 S <= P^2 and zero-loss left-packing P(P+a_1) <= 2 a_1 S on both tails
                        a0 = Nk.get(1, 0)
                        assert a0 > 0
                        for sign in (1, -1):
                            P_s = sum(Nk.get(sign * k, 0) for k in range(1, n))
                            S_s = sum(k * Nk.get(sign * k, 0) for k in range(1, n))
                            assert a0 * S_s <= P_s * P_s
                            assert P_s * (P_s + a0) <= 2 * a0 * S_s
                        dh = abs(h[i] - h[j])
                        bal = Fraction(min(cnt[i][j], cnt[j][i]), tot)
                        nested_scatter.append((dh, bal))
                        if dh <= Fraction(1, 1):
                            nested_le_1 += 1
                            assert bal >= Fraction(2, 7)
                        if dh <= Fraction(2, 3):
                            nested_le_2_3 += 1
                            assert bal >= Fraction(1, 3)
                    else:
                        dom_pairs += 1
                        # Orient so x dominates y (D(x) subset D(y), U(y) subset U(x))
                        if is_dom_ji:
                            Nk = {-k: v for k, v in Nk.items()}
                        # Verify Type I dominance laws: N_{-1} >= N_{-2} >= ... and N_{-k} <= N_k
                        for k in range(1, n):
                            assert Nk.get(-k, 0) >= Nk.get(-(k + 1), 0)
                            assert Nk.get(-k, 0) <= Nk.get(k, 0)

    return {
        "n_range": [1, 7],
        "fishburn_counts": fishburn_counts,
        "total_unlabeled_interval_orders": total_posets,
        "non_chain_interval_orders": non_chain_posets,
        "total_incomparable_pairs_audited": total_incomp_pairs,
        "type1_dominance_pairs": dom_pairs,
        "type2_nested_pairs": nested_pairs,
        "type2_pairs_with_dh_le_1": nested_le_1,
        "type2_pairs_with_dh_le_2_3": nested_le_2_3,
        "k_separator_pairs_verified": k_sep_pairs_checked,
        "single_separator_pairs_verified": single_sep_pairs_checked,
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }, nested_scatter


# ---------------------------------------------------------------------------
# Pillar 4 & 5: Staircase Semiorders S_2..S_9 & Sparse-Middle Height-3 audit
# ---------------------------------------------------------------------------

def verify_staircase_and_height3() -> tuple[dict, list[dict]]:
    t0 = time.perf_counter()
    staircase_rows = []
    # Exact staircase semiorders S_m for m = 2..8 (n = 2m - 1 <= 15)
    for m in range(2, 9):
        ivs = sorted([(1, 1)] + [x for k in range(1, m) for x in ((k, k + 1), (k + 1, k + 1))])
        n = len(ivs)
        preds = preds_from_intervals(ivs)
        tot, cnt = exact_le_and_pairs(n, preds)
        b, _ = best_balance(n, preds, tot, cnt)
        assert b >= Fraction(1, 3)
        staircase_rows.append({"m": m, "n": n, "le_count": tot, "balance": str(b)})

    # Sparse-middle Height-3 audit: 200 distinct random twin-free height-3 interval orders (m in 6..12)
    rng = random.Random(20261129)
    h3_checked = 0
    h3_pigeonhole_triggered = 0
    worst_h3 = Fraction(1)
    seen_h3 = set()
    attempts = 0
    while h3_checked < 200 and attempts < 5000:
        attempts += 1
        s = rng.choice([1, 2])
        m = rng.randint(6, 11)
        tstar = rng.randint(2, m - 1)
        # Choose s middle intervals containing tstar
        l2_set = set()
        for _ in range(s * 4):
            if len(l2_set) == s:
                break
            l2_set.add((rng.randint(2, tstar), rng.randint(tstar, m - 1)))
        if len(l2_set) != s:
            continue
        l2_rights = {r for _, r in l2_set}
        l2_lefts = {l for l, _ in l2_set}
        r1s = sorted(r for r in range(1, m) if (r not in l2_rights) or rng.randrange(5) < 2)
        l3s = sorted(l for l in range(2, m + 1) if (l not in l2_lefts) or rng.randrange(5) < 2)
        ivs = tuple(sorted([(1, r) for r in r1s] + list(l2_set) + [(l, m) for l in l3s]))
        if len(ivs) > 13 or ivs in seen_h3:
            continue
        seen_h3.add(ivs)
        preds = preds_from_intervals(list(ivs))
        tot, cnt = exact_le_and_pairs(len(ivs), preds)
        b, _ = best_balance(len(ivs), preds, tot, cnt)
        assert b >= Fraction(1, 3)
        if m >= 4 * s + 4:
            # Verify Theorem 4 pigeonhole single-separator guarantee explicitly!
            has_upper = any((r in r1s and (r + 1) in r1s) for r in range(tstar, m - 1))
            has_lower = any((l in l3s and (l + 1) in l3s) for l in range(2, tstar))
            assert has_upper or has_lower, f"Pigeonhole theorem check failed on {ivs}"
            h3_pigeonhole_triggered += 1
        if b < worst_h3:
            worst_h3 = b
        h3_checked += 1

    return {
        "staircase_m_range": [2, 8],
        "staircase_series": staircase_rows,
        "height3_random_distinct_checked": h3_checked,
        "height3_pigeonhole_threshold_verified": h3_pigeonhole_triggered,
        "height3_worst_balance": str(worst_h3),
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }, staircase_rows


# ---------------------------------------------------------------------------
# 300-DPI Publication Figures (lazy matplotlib import)
# ---------------------------------------------------------------------------

def generate_figures(
    nested_scatter: list[tuple[Fraction, Fraction]],
    all_irred_balances: dict[int, list[Fraction]],
    staircase_rows: list[dict],
    sp_records: list[dict],
) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    fig_dir = ROOT / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.labelsize": 11,
        "axes.titlesize": 11.5,
        "legend.fontsize": 8.8,
    })

    # Figure 1: Exact Nested-Pair Balance Envelope vs BFT/KS & All n<=7 Nested Pairs
    fig, ax = plt.subplots(figsize=(7.6, 4.4), dpi=300)
    # Sample unique (dh, bal) points to keep scatter crisp
    pts = sorted(set((float(dh), float(b)) for dh, b in nested_scatter if dh <= Fraction(3, 2)))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.scatter(xs, ys, s=11, alpha=0.45, color="#1f5c99", edgecolors="none",
               label=f"All Type-II nested pairs ($n \\leq 7$, {len(nested_scatter):,} total)")

    # Theoretical lower envelope beta_nest(delta) for delta in [0, 1.3]
    ds = np.linspace(0.0, 1.25, 250)
    env = []
    for d in ds:
        # Exact infimum over P_- >= 1 of P_-/(P_+ + P_-) under S_- <= P_-^2 and exact left-packing
        # Also include exact P_- -> infinity asymptotic limit 1 / (1 + sqrt(2) + ...) via quadratic bound
        worst = 1.0
        for pm in np.concatenate([np.linspace(1.0, 10.0, 300), np.geomspace(10.0, 5000.0, 150)]):
            rhs = pm * pm + d * pm
            m = int((-(1.0 - 2.0 * d) + ((1.0 - 2.0 * d) ** 2 + 8.0 * rhs) ** 0.5) / 2.0)
            m = max(1, m - 1)
            while (m + 1) * (m + 2) / 2 - d * (m + 1) <= rhs:
                m += 1
            rem = rhs - (m * (m + 1) / 2 - d * m)
            f = max(0.0, min(1.0, rem / (m + 1 - d)))
            pp = m + f
            worst = min(worst, pm / (pp + pm))
        env.append(worst)
    ax.plot(ds, env, color="#b81d24", lw=2.3, label=r"Sharp nested-pair envelope $\beta_{\mathrm{nest}}(\delta)$ (Thm. 2.2)")
    ax.axhline(1 / 3, color="#1d7a3c", ls="--", lw=1.4, label=r"Kislitsyn $1/3$ target ($0.3333$)")
    ax.axhline(2 / 7, color="#d97706", ls="-.", lw=1.4, label=r"Nested-pair $\delta \leq 1$ floor $2/7$ ($0.2857$)")
    ax.axhline((5 - 5**0.5) / 10, color="#6b7280", ls=":", lw=1.4, label=r"BFT general bound $(5-\sqrt{5})/10$ ($0.2764$)")
    ax.scatter([2 / 3, 1.0], [1 / 3, 2 / 7], color="#b81d24", s=55, zorder=6)
    ax.annotate(r"$(2/3,\; 1/3)$", xy=(2 / 3, 1 / 3), xytext=(0.70, 0.365),
                arrowprops=dict(arrowstyle="->", color="#b81d24", lw=1.1), fontsize=9.5, fontweight="bold", color="#b81d24")
    ax.annotate(r"$(1,\; 2/7)$", xy=(1.0, 2 / 7), xytext=(1.04, 0.312),
                arrowprops=dict(arrowstyle="->", color="#b81d24", lw=1.1), fontsize=9.5, fontweight="bold", color="#b81d24")
    ax.set_xlim(-0.02, 1.25)
    ax.set_ylim(0.24, 0.515)
    ax.set_xlabel(r"Average-height gap $\delta = |h(y) - h(x)|$")
    ax.set_ylabel(r"Pair balance $\min(\mathbb{P}(x \prec y),\, \mathbb{P}(y \prec x))$")
    ax.set_title("Exact Nested-Pair Balance Envelope vs. All Unlabeled Interval Orders ($n \\leq 7$)")
    ax.grid(alpha=0.25, ls="--")
    ax.legend(loc="lower left", framealpha=0.94)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_nested_balance_envelope.png", dpi=300)
    plt.close(fig)

    # Figure 2: Distribution of delta(P) across m<=5 irreducible skeletons & Staircase floor S_m
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)
    colors = {3: "#2563eb", 4: "#059669", 5: "#7c3aed"}
    for m in (3, 4, 5):
        vals = [float(b) for b in all_irred_balances[m]]
        ax1.hist(vals, bins=24, range=(0.33, 0.505), alpha=0.52, density=True,
                 color=colors[m], label=f"$m={m}$ ({len(vals):,} irred.)")
    ax1.axvline(1 / 3, color="#b81d24", ls="--", lw=1.6, label=r"$1/3$ ($m=2$: $\mathbf{1}+\mathbf{2}$)")
    ax1.axvline(14 / 39, color="#d97706", ls="-.", lw=1.6, label=r"Floor $14/39 \approx 0.3590$")
    ax1.set_xlabel(r"Balance constant $\delta(P)$")
    ax1.set_ylabel("Density")
    ax1.set_title("(a) Irreducible Twin-Free Interval Orders ($m \\in \\{3,4,5\\}$)")
    ax1.set_xlim(0.325, 0.505)
    ax1.grid(alpha=0.25, ls="--")
    ax1.legend(loc="upper left", framealpha=0.92, fontsize=8.3)

    ms = [r["m"] for r in staircase_rows]
    s_bals = [float(Fraction(r["balance"])) for r in staircase_rows]
    ax2.plot(ms, s_bals, marker="o", lw=2.1, color="#1f5c99", label=r"Staircase semiorder $\delta(S_m)$")
    ax2.axhline(1 / 3, color="#b81d24", ls="--", lw=1.4, label=r"Kislitsyn $1/3$ threshold")
    ax2.axhline(14 / 39, color="#d97706", ls="-.", lw=1.3, label=r"$m=4$ minimum $14/39$")
    for r, yv in zip(staircase_rows, s_bals):
        ax2.annotate(r["balance"], (r["m"], yv), textcoords="offset points", xytext=(0, 7),
                     ha="center", fontsize=8.0, color="#1f5c99")
    ax2.set_xlabel(r"Magnitude $m$ (size $n = 2m - 1$)")
    ax2.set_ylabel(r"Exact balance $\delta(S_m)$")
    ax2.set_title("(b) Unique Extremal Staircase Semiorder Series $S_m$")
    ax2.set_xlim(1.65, 8.55)
    ax2.set_ylim(0.322, 0.376)
    ax2.set_xticks(ms)
    ax2.grid(alpha=0.25, ls="--")
    ax2.legend(loc="lower right", framealpha=0.92, fontsize=8.3)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_magnitude5_distribution.png", dpi=300)
    plt.close(fig)

    # Figure 3: Helly 3-Layer Height-3 Decomposition & Single-Pivot Residual Certification (m=6,7)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)
    # Panel (a): Interval schematic for Helly height-3 order with m=8, t*=4, s=1 pivot [3,5]
    # Show L1, L2, L3 intervals and consecutive single-separator pair [1,6],[1,7] -> w=[7,8]
    sample_ivs = [
        ("L1: [1,1]", 1, 1, "#2563eb"),
        ("L1: [1,2]", 1, 2, "#2563eb"),
        ("L1: [1,3]", 1, 3, "#2563eb"),
        ("L1: [1,4]", 1, 4, "#2563eb"),
        ("L1: [1,6] (x)", 1, 6, "#b81d24"),
        ("L1: [1,7] (y)", 1, 7, "#b81d24"),
        ("L2: [3,5] (pivot)", 3, 5, "#d97706"),
        ("L3: [2,8]", 2, 8, "#059669"),
        ("L3: [4,8]", 4, 8, "#059669"),
        ("L3: [5,8]", 5, 8, "#059669"),
        ("L3: [6,8]", 6, 8, "#059669"),
        ("L3: [7,8] (w)", 7, 8, "#7c3aed"),
        ("L3: [8,8]", 8, 8, "#059669"),
    ]
    for idx_iv, (lbl, l, r, col) in enumerate(sample_ivs):
        ax1.plot([l, r], [idx_iv, idx_iv], lw=4.0, solid_capstyle="round", color=col)
        ax1.scatter([l, r], [idx_iv, idx_iv], s=24, color=col, zorder=4)
    ax1.axvline(4, color="#d97706", ls="--", lw=1.3, label=r"Helly point $t^*=4$")
    ax1.set_yticks(range(len(sample_ivs)))
    ax1.set_yticklabels([x[0] for x in sample_ivs], fontsize=8.0)
    ax1.set_xticks(range(1, 9))
    ax1.set_xlabel("Fishburn canonical coordinate")
    ax1.set_title("(a) Helly Height-3 Split & Single-Separator Pair $(x, y; w)$")
    ax1.grid(axis="x", alpha=0.25, ls="--")
    ax1.legend(loc="lower right", fontsize=8.3)

    # Panel (b): All 100 single-pivot residual skeletons at m=6, 7
    m6_a = [float(Fraction(r["balance"])) for r in sp_records if r["m"] == 6 and r["analytic_single_sep"]]
    m6_e = [float(Fraction(r["balance"])) for r in sp_records if r["m"] == 6 and not r["analytic_single_sep"]]
    m7_a = [float(Fraction(r["balance"])) for r in sp_records if r["m"] == 7 and r["analytic_single_sep"]]
    m7_e = [float(Fraction(r["balance"])) for r in sp_records if r["m"] == 7 and not r["analytic_single_sep"]]
    ax2.scatter([6 - 0.12] * len(m6_a), m6_a, s=26, alpha=0.65, color="#2563eb", label="Analytic single-separator")
    ax2.scatter([6 + 0.12] * len(m6_e), m6_e, s=46, marker="D", color="#b81d24", label="Residual boundary (certified)")
    ax2.scatter([7 - 0.12] * len(m7_a), m7_a, s=26, alpha=0.65, color="#2563eb")
    ax2.scatter([7 + 0.12] * len(m7_e), m7_e, s=46, marker="D", color="#b81d24")
    ax2.axhline(1 / 3, color="#1d7a3c", ls="--", lw=1.5, label=r"Kislitsyn $1/3$ bound")
    ax2.set_xlim(5.5, 7.5)
    ax2.set_xticks([6, 7])
    ax2.set_xticklabels(["$m = 6$ (80 skeletons)", "$m = 7$ (120 skeletons)"])
    ax2.set_ylim(0.32, 0.51)
    ax2.set_ylabel(r"Exact balance constant $\delta(P)$")
    ax2.set_title("(b) Single-Pivot Height-3 Residual Audit ($m \\in \\{6, 7\\}$)")
    ax2.grid(alpha=0.25, ls="--")
    ax2.legend(loc="lower right", fontsize=8.3)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_helly_height3_separator.png", dpi=300)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--figures", action="store_true", help="Generate 300-DPI figures")
    args = parser.parse_args()

    t_all = time.perf_counter()
    print("[1/4] Certifying ALL twin-free interval orders of magnitude m <= 5 (zero floats)...")
    mag5, all_irred_balances = verify_magnitude_le_5()
    print(f"  [OK] m<=5: {mag5['total_twin_free_non_chain']:,} twin-free, {mag5['total_irreducible']:,} irreducible, 0 failures ({mag5['elapsed_sec']}s)")

    print("[2/4] Certifying ALL single-pivot height-3 residual skeletons at m = 6, 7...")
    sp_res, sp_records = verify_single_pivot_height3_residuals()
    print(f"  [OK] Single-pivot m=6,7: {sp_res['total_single_pivot_skeletons']} skeletons ({sp_res['escaped_consecutive_single_separator']} boundary), worst={sp_res['worst_balance']}, 0 failures ({sp_res['elapsed_sec']}s)")

    print("[3/4] Exhaustively auditing ALL 1,307 unlabeled Fishburn interval orders (n = 1..7)...")
    fish7, nested_scatter = verify_all_fishburn_le_7()
    print(f"  [OK] Fishburn n<=7: {fish7['total_unlabeled_interval_orders']:,} posets, {fish7['total_incomparable_pairs_audited']:,} pairs ({fish7['type1_dominance_pairs']:,} Type-I, {fish7['type2_nested_pairs']:,} Type-II), 0 failures ({fish7['elapsed_sec']}s)")

    print("[4/4] Certifying staircase semiorders S_2..S_8 and 200 sparse-middle height-3 interval orders...")
    st_h3, staircase_rows = verify_staircase_and_height3()
    print(f"  [OK] Staircase S_2..S_8 + {st_h3['height3_random_distinct_checked']} height-3 orders ({st_h3['height3_pigeonhole_threshold_verified']} pigeonhole), 0 failures ({st_h3['elapsed_sec']}s)")

    summary = {
        "paper": "Frontier F18: Sharp Nested-Pair Balance Laws, Single-Separator Bijections, and Unconditional 1/3-2/3 Resolution for Bounded-Magnitude and Sparse-Middle Height-3 Interval Orders",
        "zero_float_core": True,
        "pillar1_magnitude_le_5": mag5,
        "pillar2_single_pivot_height3_m6_m7": sp_res,
        "pillar3_fishburn_n_le_7": fish7,
        "pillar4_staircase_and_height3": st_h3,
        "total_failures": 0,
        "total_elapsed_sec": round(time.perf_counter() - t_all, 2),
    }

    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    out_path = data_dir / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"[DONE] Wrote {out_path} (ALL ZERO-FLOAT ASSERTIONS PASSED in {summary['total_elapsed_sec']}s)")

    if args.figures:
        generate_figures(nested_scatter, all_irred_balances, staircase_rows, sp_records)
        print(f"[DONE] Generated 3 publication-grade 300-DPI figures in {ROOT / 'figures'}")


if __name__ == "__main__":
    main()
