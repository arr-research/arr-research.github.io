"""Zero-Float Exact Integer Verifier & Publication Figure Generator for Frontier F19.

Verifies all theoretical results in:
  "Exact Closed-Form Determination of Wojcik's Union-Closed Local Frequency Constant s_r
   for All r >= 1 via Logarithm-Free Top-Isolated Reimer Packing and Universal Fiber-Cap Bounds"

Verification core uses EXCLUSIVELY Python exact `int` and `fractions.Fraction` arithmetic
(ZERO floating-point operations in any mathematical calculation or assertion).
`matplotlib` and `numpy` are imported lazily ONLY when `--figures` is passed.
"""
from __future__ import annotations

import argparse
import json
import time
from fractions import Fraction
from pathlib import Path

_HERE = Path(__file__).resolve().parent
ROOT = _HERE.parent.parent if _HERE.parent.name == "src" else _HERE.parent


# ---------------------------------------------------------------------------
# Exact Integer Building Blocks (ZERO floats)
# ---------------------------------------------------------------------------

def s_bin(n: int) -> int:
    """Exact O(log n) sum_{j=0}^{n-1} popcount(j)."""
    if n <= 1:
        return 0
    k = (n - 1).bit_length() - 1
    p = 1 << k
    rem = n - p
    return (k * (p >> 1) if k > 0 else 0) + rem + s_bin(rem)


def l_top(r: int, m: int) -> int:
    """Logarithm-free top-isolated Reimer lower bound on sum_{A in A} |A| for |A| = m + 1, [r] in A."""
    if m == 0:
        return r
    if m == (1 << r) - 1:
        return r * (1 << (r - 1))
    t = m.bit_length() - 1
    k = m - (1 << t)
    return r + t * m + 2 * k + 1 - s_bin(m + 1)


def subcube_ratio(r: int, t: int) -> Fraction:
    """Exact rational density f_r(t) = (r + t * 2^(t-1)) / (r * (2^t + 1))."""
    num = 2 * r + t * (1 << t)
    den = 2 * r * ((1 << t) + 1)
    return Fraction(num, den)


def exact_wojcik_formula(r: int) -> tuple[Fraction, list[int]]:
    """Return exact c*(r) = min_{0 <= t <= r-1} f_r(t) and all minimizing t*."""
    # Unimodal transition: f_r(t+1) <= f_r(t) iff 2*r >= 2^(t+1) + t + 2
    t = 0
    while t + 1 < r and 2 * r >= (1 << (t + 1)) + t + 2:
        t += 1
    best = subcube_ratio(r, t)
    ties = [t]
    if t > 0 and subcube_ratio(r, t - 1) == best:
        ties.insert(0, t - 1)
    if t + 1 < r and subcube_ratio(r, t + 1) == best:
        ties.append(t + 1)
    return best, ties


def ceil_log2_ratio(num: int, den: int) -> int:
    """Smallest integer k >= 0 such that den * 2^k >= num (exact int)."""
    k = 0
    while den * (1 << k) < num:
        k += 1
    return k


def reimer_exact_int(m: int) -> int:
    """Smallest integer S >= 0 such that 2^(2*S) >= m^m (exact Reimer integer floor, zero floats)."""
    if m <= 1:
        return 0
    # Start from bit-length estimate and adjust by exact integer comparison
    mm = m ** m
    lo = 0
    hi = m * m.bit_length()
    while lo < hi:
        mid = (lo + hi) // 2
        if (1 << (2 * mid)) >= mm:
            hi = mid
        else:
            lo = mid + 1
    assert (1 << (2 * lo)) >= mm
    assert lo == 0 or (1 << (2 * (lo - 1))) < mm
    return lo


def ceil_frac(q: Fraction) -> int:
    """Exact integer ceiling of a positive Fraction."""
    return (q.numerator + q.denominator - 1) // q.denominator


# ---------------------------------------------------------------------------
# Pillar 1: Exhaustive Enumeration of ALL Union-Closed Families on [r], r=1..4
# ---------------------------------------------------------------------------

def enumerate_uc_containing_top(r: int) -> list[list[int]]:
    """Enumerate ALL union-closed families A subseteq 2^[r] containing [r] = (1<<r)-1.

    Uses canonical closure backtracking over proper subsets ordered by descending popcount
    so every union-closed family containing [r] is generated EXACTLY once.
    """
    top = (1 << r) - 1
    # Proper subsets ordered by descending size (so adding s only creates unions >= s,
    # Wait: if we order by DESCENDING integer mask, s | t >= max(s, t) >= s!
    # So if we decide elements from (top - 1) DOWN to 0:
    # when deciding mask `x`, any union `x | y` with an ALREADY-included `y > x` has `x | y >= y > x`,
    # so `x | y` has ALREADY been decided! Thus `x` can be included iff `x | y` is ALREADY in `fam`
    # for every `y in fam`! That gives an EXACT O(1)-check canonical tree with ZERO duplicates!)
    results: list[list[int]] = []

    def dfs(x: int, fam: list[int], fam_set: set[int]) -> None:
        if x < 0:
            results.append(fam.copy())
            return
        # Branch 1: exclude x
        dfs(x - 1, fam, fam_set)
        # Branch 2: include x iff for all y in fam, (x | y) in fam_set
        ok = True
        for y in fam:
            if (x | y) not in fam_set:
                ok = False
                break
        if ok:
            fam.append(x)
            fam_set.add(x)
            dfs(x - 1, fam, fam_set)
            fam_set.remove(x)
            fam.pop()

    dfs(top - 1, [top], {top})
    return results


def verify_pillar1_exhaustive() -> tuple[dict, dict[int, list[list[int]]]]:
    t0 = time.perf_counter()
    per_r: dict[str, dict] = {}
    all_fams_by_r: dict[int, list[list[int]]] = {}
    total_fams = 0
    total_fibercap_checks = 0

    for r in (1, 2, 3, 4):
        fams = enumerate_uc_containing_top(r)
        all_fams_by_r[r] = fams
        total_fams += len(fams)
        c_star, t_ties = exact_wojcik_formula(r)
        best_dens = Fraction(2, 1)
        minimizers: list[list[int]] = []
        min_weight_by_m: dict[int, int] = {}

        for fam in fams:
            n_fam = len(fam)
            m = n_fam - 1
            wt = sum(a.bit_count() for a in fam)
            # 1. Verify Logarithm-Free Top-Isolated Reimer Packing bound L_top(r, m)
            lb = l_top(r, m)
            assert wt >= lb, f"L_top failed at r={r}, m={m}: wt={wt} < {lb}"
            if m not in min_weight_by_m or wt < min_weight_by_m[m]:
                min_weight_by_m[m] = wt

            # 2. Verify exact density >= c*(r)
            dens = Fraction(wt, r * n_fam)
            assert dens >= c_star, f"Density below s_{r}: {dens} < {c_star}"
            if dens < best_dens:
                best_dens = dens
                minimizers = [fam]
            elif dens == best_dens:
                minimizers.append(fam)

            # 3. Exhaustively verify Universal Fiber-Cap Lemma (both uniform & topological)
            for bit in range(r):
                mask = 1 << bit
                a1 = [a for a in fam if (a & mask)]
                a0_sz = n_fam - len(a1)
                d = len(a1)
                if 1 <= d < n_fam:
                    for a in a1:
                        supersets = sum(1 for c in a1 if (a & c) == a)
                        cap = 1 << (a.bit_count() - 1)
                        assert a0_sz <= supersets * cap <= d * cap
                        total_fibercap_checks += 1

        assert best_dens == c_star, f"Min density mismatch at r={r}: {best_dens} != {c_star}"
        # Verify every minimizer is either a top-isolated subcube 2^T U {[r]} (|T| in t_ties)
        # or (when s_r = 1/2, i.e., r in {1, 2}) the full Boolean cube 2^[r]
        all_min_are_subcube = True
        for fam in minimizers:
            n_fam = len(fam)
            if n_fam == (1 << r) and c_star == Fraction(1, 2):
                continue
            proper = set(fam) - {(1 << r) - 1}
            union_p = 0
            for a in proper:
                union_p |= a
            t_sz = union_p.bit_count()
            if not (t_sz in t_ties and len(proper) == (1 << t_sz)):
                all_min_are_subcube = False

        per_r[str(r)] = {
            "total_uc_families_with_top": len(fams),
            "exact_s_r": str(best_dens),
            "optimal_t_star": t_ties,
            "num_exact_minimizers": len(minimizers),
            "all_minimizers_are_top_isolated_subcubes": all_min_are_subcube,
            "min_weight_at_pow2_minus_1": {
                str(m): {"actual_min_weight": min_weight_by_m[m], "l_top": l_top(r, m)}
                for m in sorted(min_weight_by_m)
                if m >= 3 and ((m + 1) & m) == 0 and m < (1 << r) - 1
            },
        }
        assert all_min_are_subcube, f"Non-subcube minimizer found at r={r}!"

    return {
        "r_range": [1, 4],
        "total_families_exhaustively_audited": total_fams,
        "total_fibercap_instances_checked": total_fibercap_checks,
        "per_r": per_r,
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }, all_fams_by_r


# ---------------------------------------------------------------------------
# Pillar 2: Exact Integer Certification for r = 1..128 (Zero Floats)
# ---------------------------------------------------------------------------

def verify_pillar2_r_to_128() -> tuple[dict, list[dict]]:
    t0 = time.perf_counter()

    # 1. Verify Hart's binary sum inequality for all 0 <= b <= a <= 128
    hart_pairs = 0
    for a in range(129):
        sa = s_bin(a)
        for b in range(a + 1):
            assert sa + s_bin(b) + b <= s_bin(a + b)
            hart_pairs += 1

    # 2. Verify inductive binary chord bound 2 * S_bin(k + 1) <= t * k for t = 1..10, 0 <= k <= 2^t - 2
    chord_checks = 0
    for t in range(1, 11):
        for k in range((1 << t) - 1):
            assert 2 * s_bin(k + 1) <= t * k
            chord_checks += 1

    # 3. Verify unimodality, exact transition threshold, exact s_r table, and L_top + Case C1/C2 for r = 1..128
    wojcik_table: list[dict] = []
    exact_ties_r: list[int] = []
    non_pow2_m_checked = 0
    pow2_m_checked = 0
    for r in range(1, 129):
        # Verify unimodality directly over all t in 0..min(r-1, 15)
        vals = [subcube_ratio(r, t) for t in range(min(r, 16))]
        brute_min = min(vals)
        c_star, t_ties = exact_wojcik_formula(r)
        assert c_star == brute_min
        # Verify transition equivalence for every t < min(r-1, 15)
        for t in range(min(r - 1, 15)):
            assert (vals[t + 1] <= vals[t]) == (2 * r >= (1 << (t + 1)) + t + 2)
        if len(t_ties) > 1:
            exact_ties_r.append(r)
        wojcik_table.append({
            "r": r,
            "s_r": str(c_star),
            "t_star": t_ties,
            "numerator": c_star.numerator,
            "denominator": c_star.denominator,
        })

        # Verify L_top(r, m) >= c*(r) * r * (m + 1) for all non-(2^t - 1) m in 0..min(2^r - 1, 2048)
        lim = min((1 << r) - 1, 2048)
        for m in range(lim + 1):
            is_pow2_m1 = (m >= 3) and (((m + 1) & m) == 0) and (m < (1 << r) - 1)
            if not is_pow2_m1:
                assert l_top(r, m) >= c_star * r * (m + 1)
                non_pow2_m_checked += 1

        # Verify ALL m = 2^t - 1 (2 <= t <= min(r - 1, 9)) via exact integer Case C1 & Case C2
        for t in range(2, min(r, 10)):
            N = 1 << t
            need_int = ceil_frac(c_star * r * N)
            pow2_m_checked += 1
            # Subcase (i): 2*r <= 2^(t-1) + t => direct Reimer t*2^(t-1) >= need_int
            if 2 * r <= (1 << (t - 1)) + t:
                assert t * (1 << (t - 1)) >= need_int
                continue
            # Subcase (ii): d = 1 => r + reimer_exact_int(N - 1) >= r + t*2^(t-1) - (t+1)//2 >= need_int
            reim_m1 = reimer_exact_int(N - 1)
            target_off = t * (1 << (t - 1)) - (t + 1) // 2
            assert reim_m1 >= target_off
            assert r + target_off >= need_int
            # d >= 2*t + 1 => d * r >= need_int
            assert (2 * t + 1) * r >= need_int
            # 2 <= d <= min(2*t, N - 1): max(d*r, Fiber-Cap + Reimer) >= need_int
            for d in range(2, min(2 * t + 1, N)):
                if d * r >= need_int:
                    continue
                k = ceil_log2_ratio(N - d, d)
                fc_bound = r + (d - 1) * (1 + k) + reimer_exact_int(N - d)
                assert fc_bound >= need_int, f"Case C2 fail at r={r}, t={t}, d={d}"

    # Also verify exact tie formula r = 2^(2k) + k + 1 up to k = 5 (r = 2, 6, 19, 68, 261, 1030)
    tie_formula_checked = []
    for k in range(6):
        t_ev = 2 * k
        r_tie = (1 << t_ev) + k + 1
        c_star, ties = exact_wojcik_formula(r_tie)
        assert ties == [t_ev, t_ev + 1], f"Tie mismatch at k={k}, r={r_tie}: {ties}"
        tie_formula_checked.append({"k": k, "r": r_tie, "tied_t": ties, "s_r": str(c_star)})

    return {
        "r_range": [1, 128],
        "hart_pairs_verified": hart_pairs,
        "dyadic_chord_checks": chord_checks,
        "non_pow2_m_checks": non_pow2_m_checked,
        "pow2_minus_1_cases_verified": pow2_m_checked,
        "exact_two_subcube_ties_in_1_to_128": exact_ties_r,
        "exact_tie_series_k0_to_k5": tie_formula_checked,
        "first_16_exact_s_r": [
            {"r": row["r"], "s_r": row["s_r"], "t_star": row["t_star"]}
            for row in wojcik_table[:16]
        ],
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }, wojcik_table


# ---------------------------------------------------------------------------
# Pillar 3: Cross-Check All 52 Lean Root Witnesses & High-t Analytic Margin
# ---------------------------------------------------------------------------

LEAN_52_WITNESSES = [
    (3, 2, 2, 1, 2), (4, 2, 3, 3, 11), (4, 3, 3, 2, 7), (4, 4, 2, 2, 7), (5, 2, 4, 4, 19),
    (5, 3, 4, 3, 14), (5, 4, 3, 3, 14), (5, 5, 3, 2, 9), (5, 6, 3, 2, 9), (5, 7, 2, 14, 65),
    (5, 8, 2, 12, 55), (5, 9, 2, 23, 104), (5, 10, 2, 11, 49), (6, 2, 5, 8, 47), (6, 3, 5, 5, 29),
    (6, 4, 4, 5, 29), (6, 5, 4, 4, 23), (6, 6, 4, 3, 17), (6, 7, 4, 3, 17), (6, 8, 3, 4, 23),
    (6, 9, 3, 4, 23), (6, 10, 3, 3, 17), (6, 11, 3, 3, 17), (6, 12, 3, 3, 17), (7, 2, 6, 13, 90),
    (7, 3, 6, 8, 55), (7, 4, 5, 7, 48), (7, 5, 5, 6, 41), (7, 6, 5, 5, 34), (7, 7, 5, 4, 27),
    (7, 8, 4, 5, 34), (7, 9, 4, 5, 34), (7, 10, 4, 4, 27), (7, 11, 4, 4, 27), (7, 12, 4, 4, 27),
    (7, 13, 4, 3, 20), (7, 14, 4, 3, 20), (8, 2, 7, 26, 207), (8, 3, 7, 15, 119), (8, 4, 6, 13, 103),
    (8, 5, 6, 10, 79), (8, 6, 6, 8, 63), (8, 7, 6, 7, 55), (8, 8, 5, 9, 71), (8, 9, 5, 8, 63),
    (8, 10, 5, 7, 55), (8, 11, 5, 6, 47), (8, 12, 5, 6, 47), (8, 13, 5, 5, 39), (8, 14, 5, 5, 39),
    (8, 15, 5, 5, 39), (8, 16, 4, 8, 63),
]


def verify_pillar3_witnesses_and_margins() -> tuple[dict, list[dict]]:
    t0 = time.perf_counter()
    for t, d, k, p, q in LEAN_52_WITNESSES:
        m0 = (1 << t) - d
        target = t * (1 << (t - 1)) - (t + 1) // 2
        needR = target - (d - 1) * (1 + k)
        assert m0 >= 1 and p >= 1 and k >= 1
        assert d * (1 << (k - 1)) < m0
        assert 2 * (needR - 1) * p <= q * m0
        assert (1 << q) < (m0 ** p)

    # Exact integer margin table for t = 5..11 across all 2 <= d <= 2*t
    margin_rows: list[dict] = []
    for t in range(5, 12):
        N = 1 << t
        target = t * (1 << (t - 1)) - (t + 1) // 2
        worst_margin = None
        worst_d = None
        for d in range(2, 2 * t + 1):
            k = ceil_log2_ratio(N - d, d)
            val = (d - 1) * (1 + k) + reimer_exact_int(N - d)
            margin = val - target
            assert margin >= 0
            if worst_margin is None or margin < worst_margin:
                worst_margin = margin
                worst_d = d
        margin_rows.append({"t": t, "N": N, "target_offset": target, "min_integer_margin": worst_margin, "arg_d": worst_d})

    return {
        "lean_root_witnesses_verified": len(LEAN_52_WITNESSES),
        "max_witness_p": max(x[3] for x in LEAN_52_WITNESSES),
        "max_witness_q": max(x[4] for x in LEAN_52_WITNESSES),
        "exact_integer_margins_t5_to_t11": margin_rows,
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }, margin_rows


# ---------------------------------------------------------------------------
# Pillar 4: Exact B-Closed Poonen Minimax Rational Certificates (Primal + Dual)
# ---------------------------------------------------------------------------

def is_b_closed(fam: list[int], b_masks: list[int]) -> bool:
    """Return True iff union-closed `fam` is B-closed: for all A in fam, B in B, (A | B) in fam."""
    fam_set = set(fam)
    for a in fam:
        for b in b_masks:
            if (a | b) not in fam_set:
                return False
    return True


def exact_1d_minimax_b_closed(
    fams: list[list[int]],
    group1: list[int],
    group2: list[int],
) -> tuple[Fraction, Fraction, Fraction, list[tuple[Fraction, Fraction, int]]]:
    """Compute exact rational minimax c*(B) over symmetry-reduced weights
    w_i = a (i in group1, size g1) and w_j = (1 - g1*a)/g2 (j in group2, size g2),
    solving all pairwise exact Fraction line intersections (zero denominator truncation!)."""
    g1, g2 = len(group1), len(group2)
    m1 = sum(1 << i for i in group1)
    m2 = sum(1 << i for i in group2)
    uniq: dict[tuple[Fraction, Fraction], int] = {}
    for fam in fams:
        n = len(fam)
        s1 = sum((a & m1).bit_count() for a in fam)
        s2 = sum((a & m2).bit_count() for a in fam)
        c0 = Fraction(s2, g2 * n)
        c1 = Fraction(g2 * s1 - g1 * s2, g2 * n)
        if (c0, c1) not in uniq or n < uniq[(c0, c1)]:
            uniq[(c0, c1)] = n
    ulines = [(c0, c1, sz) for (c0, c1), sz in uniq.items()]
    cands = {Fraction(0, 1), Fraction(1, g1)}
    for i in range(len(ulines)):
        c0i, c1i, _ = ulines[i]
        for j in range(i + 1, len(ulines)):
            c0j, c1j, _ = ulines[j]
            if c1i != c1j:
                a = (c0j - c0i) / (c1i - c1j)
                if 0 <= a <= Fraction(1, g1):
                    cands.add(a)
    best_val = Fraction(-1, 1)
    best_a = Fraction(0, 1)
    for a in cands:
        v = min(c0 + c1 * a for c0, c1, _ in ulines)
        if v > best_val:
            best_val = v
            best_a = a
    best_b = (Fraction(1, 1) - g1 * best_a) / g2
    tight = [(c0, c1, sz) for c0, c1, sz in ulines if c0 + c1 * best_a == best_val]
    # Dual optimality check: tight families must include slopes spanning 0 (or boundary)
    slopes = [c1 for _, c1, _ in tight]
    has_dual_cert = (any(s >= 0 for s in slopes) and any(s <= 0 for s in slopes))
    assert has_dual_cert, f"Dual LP optimality condition failed: slopes={slopes}"
    return best_val, best_a, best_b, tight


def verify_pillar4_poonen_configs(all_fams_by_r: dict[int, list[list[int]]]) -> dict:
    t0 = time.perf_counter()
    fams3 = all_fams_by_r[3]
    fams4 = all_fams_by_r[4]

    configs = [
        ("single_3set_on_3", 3, fams3, [0b111], [0, 1, 2], [], Fraction(4, 9)),
        ("single_4set_on_4", 4, fams4, [0b1111], [0, 1, 2, 3], [], Fraction(2, 5)),
        ("nested_3set_in_4set", 4, fams4, [0b0111, 0b1111], [0, 1, 2], [3], Fraction(37, 81)),
        ("two_3sets_sharing_2_on_4", 4, fams4, [0b0111, 0b1011, 0b1111], [0, 1], [2, 3], Fraction(27, 55)),
        ("three_3sets_on_4_FC", 4, fams4, [0b0111, 0b1011, 0b1101, 0b1111], [0], [1, 2, 3], Fraction(1, 2)),
        ("four_3sets_on_4_FC", 4, fams4, [0b0111, 0b1011, 0b1101, 0b1110, 0b1111], [0, 1, 2, 3], [], Fraction(1, 2)),
    ]

    rows: list[dict] = []
    for name, r, fams, b_masks, g1, g2, expected in configs:
        # Filter to ALL B-closed union-closed families (covers BOTH R = empty and R != empty fibers!)
        b_closed = [f for f in fams if is_b_closed(f, b_masks)]
        assert len(b_closed) > 0
        if not g2:
            w = [Fraction(1, r)] * r
            val = min(Fraction(sum(a.bit_count() for a in f), r * len(f)) for f in b_closed)
            assert val == expected, f"Config {name}: got {val}, expected {expected}"
            min_sz = min(len(f) for f in b_closed if Fraction(sum(a.bit_count() for a in f), r * len(f)) == val)
            dual_tight = [{"slope": "0", "family_size": min_sz}]
        else:
            val, a_opt, b_opt, tight = exact_1d_minimax_b_closed(b_closed, g1, g2)
            assert val == expected, f"Config {name}: got {val}, expected {expected}"
            w = [Fraction(0, 1)] * r
            for i in g1:
                w[i] = a_opt
            for j in g2:
                w[j] = b_opt
            assert sum(w) == Fraction(1, 1) and all(x >= 0 for x in w)
            # Independent primal re-check over every single B-closed family
            for f in b_closed:
                tot = sum(w[bit] for a in f for bit in range(r) if a & (1 << bit))
                assert tot / len(f) >= val
            dual_tight = [{"intercept": str(c0), "slope": str(c1), "family_size": sz} for c0, c1, sz in tight]

        rows.append({
            "config": name,
            "ground_size_r": r,
            "b_closed_uc_families": len(b_closed),
            "exact_optimal_weights": [str(x) for x in w],
            "exact_minimax_frequency": str(val),
            "is_fc_family_ge_half": val >= Fraction(1, 2),
            "dual_tight_families": dual_tight,
        })

    return {
        "configurations_certified": rows,
        "failures": 0,
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }


# ---------------------------------------------------------------------------
# Publication-Grade 300-DPI Figures (lazy matplotlib/numpy import)
# ---------------------------------------------------------------------------

def generate_figures(wojcik_table: list[dict], margin_rows: list[dict]) -> None:
    import math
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
        "legend.fontsize": 8.6,
    })

    # Figure 1: Exact Wojcik Constant s_r vs Balla (2011) Lower Bound & Global Entropy Record
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.2), dpi=300)
    rs = np.array([row["r"] for row in wojcik_table[:32]], dtype=float)
    srs = np.array([row["numerator"] / row["denominator"] for row in wojcik_table[:32]], dtype=float)
    balla = np.array([math.log2(r) / (2.0 * r) if r >= 2 else 0.0 for r in rs])
    asymp_hi = np.array([(math.log2(r) + 2.0) / (2.0 * r) for r in rs])

    ax1.plot(rs, srs, "o-", color="#1f5c99", lw=2.0, ms=4.5, label=r"Exact $s_r = c^*(r)$ (Theorem 3.2)")
    ax1.plot(rs[1:], balla[1:], "--", color="#b81d24", lw=1.7, label=r"Balla (2011) bound $\frac{\log_2 r}{2r}$")
    ax1.plot(rs[1:], asymp_hi[1:], ":", color="#059669", lw=1.6, label=r"Refined $\frac{\log_2 r + 2}{2r}$ envelope")
    ax1.axhline(0.38234, color="#d97706", ls="-.", lw=1.3, label=r"Global entropy bound ($\approx 0.3823$)")
    # Highlight r = 4 (s_4 = 2/5 = 0.400)
    ax1.scatter([4], [0.4], color="#d97706", s=65, zorder=6)
    ax1.annotate(r"$r=4:\; s_4 = 2/5 = 0.400$", xy=(4, 0.4), xytext=(6.2, 0.340),
                 arrowprops=dict(arrowstyle="->", color="#d97706", lw=1.2),
                 fontsize=8.8, fontweight="bold", color="#b45309")
    # Highlight exact ties r = 2, 6, 19
    for rt in (2, 6, 19):
        yt = wojcik_table[rt - 1]["numerator"] / wojcik_table[rt - 1]["denominator"]
        ax1.scatter([rt], [yt], color="#7c3aed", marker="D", s=45, zorder=6)
    ax1.scatter([], [], color="#7c3aed", marker="D", s=40, label=r"Exact two-subcube ties ($r=2,6,19,\dots$)")
    ax1.set_xlim(0.5, 32.5)
    ax1.set_ylim(0.10, 0.53)
    ax1.set_xlabel(r"Ground-set cardinality $r$")
    ax1.set_ylabel(r"Exact local frequency constant $s_r$")
    ax1.set_title(r"(a) Exact Wójcik Sequence $s_r$ ($1 \leq r \leq 32$)")
    ax1.grid(alpha=0.25, ls="--")
    ax1.legend(loc="upper right", framealpha=0.94, fontsize=7.8)

    # Panel (b): Exact second-order oscillation 2 * r * s_r - log2(r) for r = 16..16384
    rs_osc = sorted(set(list(range(16, 256)) + [int(round(2 ** x)) for x in np.linspace(8.0, 14.0, 420)]))
    osc = []
    for rv in rs_osc:
        cs, _ = exact_wojcik_formula(rv)
        osc.append(2.0 * rv * (cs.numerator / cs.denominator) - math.log2(rv))
    c_min_lim = 1.0 + math.log2(math.e * math.log(2.0))
    ax2.plot(rs_osc, osc, "-", color="#1f5c99", lw=1.8, label=r"$2 r s_r - \log_2 r$")
    ax2.axhline(2.0, color="#059669", ls="--", lw=1.4, label=r"Upper limit $2.0000$ ($r = 2^t$)")
    ax2.axhline(c_min_lim, color="#b81d24", ls="-.", lw=1.4,
                label=rf"Lower limit $1 + \log_2(e \ln 2) \approx {c_min_lim:.4f}$")
    ax2.set_xscale("log", base=2)
    ax2.set_xlim(16, 16384)
    ax2.set_ylim(1.62, 2.05)
    ax2.set_xlabel(r"Ground-set cardinality $r$ ($\log_2$ scale)")
    ax2.set_ylabel(r"Second-order excess $2 r s_r - \log_2 r$")
    ax2.set_title(r"(b) Periodic Second-Order Oscillation Law ($r \leq 2^{14}$)")
    ax2.grid(alpha=0.25, ls="--")
    ax2.legend(loc="lower right", framealpha=0.94, fontsize=8.0)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_wojcik_exact_curve.png", dpi=300)
    plt.close(fig)

    # Figure 2: Logarithm-Free Top-Isolated Reimer Packing & Binary-Weight Chord Gap Anatomy (r = 10)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), dpi=300)
    r_demo = 10
    c10, _ = exact_wojcik_formula(r_demo)
    c10_f = float(c10)
    ms = np.arange(1, 36)
    dens_ltop = np.array([l_top(r_demo, int(m)) / (r_demo * (int(m) + 1)) for m in ms])
    # Highlight m = 2^t (exact subcubes) and m = 2^t - 1 (only possible gaps)
    pow2_mask = np.array([(int(m) & (int(m) - 1)) == 0 for m in ms])
    pow2m1_mask = np.array([int(m) >= 3 and (((int(m) + 1) & int(m)) == 0) for m in ms])
    other_mask = ~(pow2_mask | pow2m1_mask)

    ax1.plot(ms, dens_ltop, "-", color="#94a3b8", lw=1.2, zorder=1)
    ax1.scatter(ms[other_mask], dens_ltop[other_mask], color="#1f5c99", s=26, zorder=3,
                label=r"Non-($2^t-1$) sizes: chord $\geq s_{10}$ (Thm. 2.1)")
    ax1.scatter(ms[pow2_mask], dens_ltop[pow2_mask], color="#059669", marker="s", s=46, zorder=4,
                label=r"Subcube sizes $m = 2^t$ (exact sharp)")
    ax1.scatter(ms[pow2m1_mask], dens_ltop[pow2m1_mask], color="#b81d24", marker="v", s=58, zorder=5,
                label=r"Only gap points $m = 2^t - 1$ (closed by Thm. 3.2)")
    ax1.axhline(c10_f, color="#b81d24", ls="--", lw=1.4, label=r"Exact $s_{10} = 11/45 \approx 0.2444$")
    ax1.set_xlim(0.5, 35.5)
    ax1.set_ylim(0.225, 0.52)
    ax1.set_xlabel(r"Proper-set count $m = |\mathcal{A}| - 1$")
    ax1.set_ylabel(r"Normalized bound $L_{\mathrm{top}}(10, m) / (10(m+1))$")
    ax1.set_title(r"(a) Exact Gap Isolation at $m = 2^t - 1$ ($r = 10$)")
    ax1.grid(alpha=0.25, ls="--")
    ax1.legend(loc="upper right", framealpha=0.93, fontsize=7.6)

    # Panel (b): Binary chord slack t*k/2 - S_bin(k+1) on k in [0, 2^t - 1] for t = 3, 4, 5
    colors = {3: "#2563eb", 4: "#059669", 5: "#7c3aed"}
    for t in (3, 4, 5):
        ks = np.arange(0, 1 << t)
        u = ks / float(1 << t)
        slack = np.array([0.5 * t * int(k) - s_bin(int(k) + 1) for k in ks])
        ax2.plot(u, slack, "o-", ms=3.0 if t < 5 else 2.2, lw=1.6, color=colors[t], label=f"$t={t}$ ($2^t={1<<t}$)")
    ax2.axhline(0.0, color="#b81d24", ls="--", lw=1.4, label=r"Zero chord slack ($k \leq 2^t - 2$ stays $\geq 0$)")
    ax2.set_xlim(-0.02, 1.02)
    ax2.set_ylim(-2.9, 9.2)
    ax2.set_xlabel(r"Normalized dyadic offset $k / 2^t$")
    ax2.set_ylabel(r"Chord surplus $\frac{t}{2} k - S_{\mathrm{bin}}(k + 1)$")
    ax2.set_title(r"(b) Dyadic Chord Surplus (Negative Only at $k = 2^t - 1$)")
    ax2.grid(alpha=0.25, ls="--")
    ax2.legend(loc="upper right", framealpha=0.93, fontsize=7.9)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_reimer_packing_chord.png", dpi=300)
    plt.close(fig)

    # Figure 3: Universal Fiber-Cap + Reimer Linearly Growing Margin Across t = 5..14
    fig, ax = plt.subplots(figsize=(7.6, 4.0), dpi=300)
    ts_int = [row["t"] for row in margin_rows]
    ms_int = [row["min_integer_margin"] for row in margin_rows]
    # Real ceiling-free worst margin across 2 <= d <= 2*t for t = 5..16
    ts_real = list(range(5, 17))
    ms_real = []
    for t in ts_real:
        N = 1 << t
        target = t * (1 << (t - 1)) - (t + 1) // 2
        w_r = min((d - 1) * (1.0 + math.log2((N - d) / d)) + 0.5 * (N - d) * math.log2(N - d) - target
                  for d in range(2, 2 * t + 1))
        ms_real.append(w_r)
    asymp_line = [0.5 * t - 1.0 / math.log(2.0) for t in ts_real]

    ax.plot(ts_int, ms_int, "o-", color="#1f5c99", lw=2.2, ms=6.0,
            label=r"Exact integer margin (Lean-certified for $t \leq 8$, Thm. 3.2)")
    ax.plot(ts_real, ms_real, "s--", color="#059669", lw=1.8, ms=4.8,
            label=r"Ceiling-free real Fiber-Cap + Reimer margin (analytic for $t \geq 9$)")
    ax.plot(ts_real, asymp_line, ":", color="#7c3aed", lw=1.6,
            label=r"Asymptotic $d=2$ linear growth $\frac{t}{2} - \frac{1}{\ln 2}$")
    ax.axhline(0.0, color="#b81d24", ls="-.", lw=1.4, label=r"Zero-margin threshold")
    ax.axvline(8.5, color="#6b7280", ls=":", lw=1.2)
    ax.text(6.6, 5.4, "Lean 4 root-witness\ncertified ($t \\leq 8$)", ha="center", fontsize=8.5, color="#374151")
    ax.text(12.3, 1.4, "Analytic closed-form\nproof ($t \\geq 9$)", ha="center", fontsize=8.5, color="#374151")
    ax.set_xlim(4.6, 16.4)
    ax.set_ylim(-9.5, 8.2)
    ax.set_xticks(ts_real)
    ax.set_xlabel(r"Dyadic exponent $t$ (family size $N = 2^t$, $m = 2^t - 1$)")
    ax.set_ylabel(r"Worst margin above $t 2^{t-1} - \lfloor (t+1)/2 \rfloor$")
    ax.set_title(r"Universal Fiber-Cap + Reimer Margin Over All $2 \leq d \leq 2t$")
    ax.grid(alpha=0.25, ls="--")
    ax.legend(loc="lower right", framealpha=0.95, fontsize=8.2)
    fig.tight_layout()
    fig.savefig(fig_dir / "fig3_fibercap_margin_asymptotics.png", dpi=300)
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--figures", action="store_true", help="Generate 300-DPI publication figures")
    args = ap.parse_args()

    t_all = time.perf_counter()
    print("[1/4] Exhaustively enumerating ALL union-closed families containing [r] for r = 1..4 (zero floats)...")
    p1, all_fams_by_r = verify_pillar1_exhaustive()
    print(f"  [OK] r=1..4: {p1['total_families_exhaustively_audited']:,} families, "
          f"{p1['total_fibercap_instances_checked']:,} Fiber-Cap checks, 0 failures ({p1['elapsed_sec']}s)")

    print("[2/4] Certifying Hart's sum, dyadic chord, unimodality, L_top, and Case C1/C2 for r = 1..128...")
    p2, wojcik_table = verify_pillar2_r_to_128()
    print(f"  [OK] r=1..128: {p2['hart_pairs_verified']:,} Hart pairs, {p2['non_pow2_m_checks']:,} L_top checks, "
          f"{p2['pow2_minus_1_cases_verified']:,} m=2^t-1 closures, 0 failures ({p2['elapsed_sec']}s)")

    print("[3/4] Cross-checking all 52 Lean rational root witnesses and exact integer margins (t = 5..11)...")
    p3, margin_rows = verify_pillar3_witnesses_and_margins()
    print(f"  [OK] 52 Lean witnesses + t=5..11 exact integer margins, 0 failures ({p3['elapsed_sec']}s)")

    print("[4/4] Certifying exact rational Poonen-fiber weighted bounds for multi-set configurations...")
    p4 = verify_pillar4_poonen_configs(all_fams_by_r)
    print(f"  [OK] {len(p4['configurations_certified'])} multi-set configurations certified, 0 failures ({p4['elapsed_sec']}s)")

    summary = {
        "paper": "Frontier F19: Exact Closed-Form Determination of Wojcik's Union-Closed Local Frequency Constant s_r for All r >= 1 via Logarithm-Free Top-Isolated Reimer Packing and Universal Fiber-Cap Bounds",
        "zero_float_core": True,
        "pillar1_exhaustive_r1_to_r4": p1,
        "pillar2_exact_r1_to_r128": p2,
        "pillar3_lean_witnesses_and_margins": p3,
        "pillar4_poonen_multiset_configs": p4,
        "total_failures": 0,
        "total_elapsed_sec": round(time.perf_counter() - t_all, 2),
    }

    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    out_path = data_dir / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"[DONE] Wrote {out_path} (ALL ZERO-FLOAT ASSERTIONS PASSED in {summary['total_elapsed_sec']}s)")

    if args.figures:
        generate_figures(wojcik_table, margin_rows)
        print(f"[DONE] Generated 3 publication-grade 300-DPI figures in {ROOT / 'figures'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
