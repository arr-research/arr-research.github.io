#!/usr/bin/env python3
"""
OV-82 Exact Zero-Float Verification Suite (v2)
Paper: "Centered-Moment Parity Decoupling, Vandermonde Minimal-Support Rigidity,
Adjacent-Pair 4-Weight Palindromic Deficit-3 Classification, and Mod-p and Mod-2
Binomial Congruences for the von zur Gathen--Roche Conjecture"
ARR ID: ARR-2026-6KF6QNTQSA8GE8WM (v2)

Zero floating-point arithmetic (zero float literals, zero float() calls, zero
true-division / operators), zero external dependencies beyond Python stdlib
(hashlib, json, pathlib, time). Every theorem, congruence, and table in the
paper is verified in exact arbitrary-precision integer arithmetic.
"""

import hashlib
import json
from pathlib import Path
import time


def pascal_row(n: int) -> list[int]:
    """Return exact row [C(n, 0), ..., C(n, n)] using pure integer arithmetic."""
    row = [1]
    for k in range(1, n + 1):
        row.append(row[-1] * (n - k + 1) // k)
    return row


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def prime_power_base(n: int) -> tuple[int, int] | None:
    """Return (p, a) if n = p^a with p prime, a >= 1; else None."""
    if n < 2:
        return None
    d = 2
    while d * d <= n:
        if n % d == 0:
            a = 0
            t = n
            while t % d == 0:
                t //= d
                a += 1
            return (d, a) if t == 1 else None
        d += 1
    return (n, 1)


def centered_moment(n: int, r: int, g: list[int], row: list[int]) -> int:
    """Return exact integer centered moment M_r(g) = sum_{k=0}^n (-1)^k C(n,k) (2k-n)^r g(k)."""
    total = 0
    for k in range(n + 1):
        gk = g[k]
        if gk == 0:
            continue
        term = row[k] * ((2 * k - n) ** r) * gk
        if k & 1:
            total -= term
        else:
            total += term
    return total


def exact_deficit_from_mask(n: int, mask: int, row: list[int]) -> int:
    """Return exact degree deficit Delta(g) = n - deg_R(g) for mask on {0..n}."""
    if mask == 0 or mask == (1 << (n + 1)) - 1:
        return n
    d = 0
    while d < n:
        s = 0
        for k in range(n + 1):
            if (mask >> k) & 1:
                term = row[k] * ((2 * k - n) ** d)
                if k & 1:
                    s -= term
                else:
                    s += term
        if s != 0:
            return d
        d += 1
    return n


def verify_parity_decoupling_exhaustive(n_max: int) -> bool:
    """Verify exact integer parity decoupling 2 * M_r(g) = sum K_{n,r}(k)(g(k) + (-1)^(n+r) g(n-k))
    and restriction inheritance across all 2^(n+1) functions for 2 <= n <= n_max."""
    for n in range(2, n_max + 1):
        row = pascal_row(n)
        row_prev = pascal_row(n - 1)
        full_mask = (1 << (n + 1)) - 1
        for mask in range(1 << (n + 1)):
            g = [(mask >> k) & 1 for k in range(n + 1)]
            for r in range(min(n, 4)):
                lhs = 2 * centered_moment(n, r, g, row)
                sign_nr = -1 if ((n + r) & 1) else 1
                rhs = 0
                for k in range(n + 1):
                    kern = row[k] * ((2 * k - n) ** r)
                    if k & 1:
                        kern = -kern
                    rhs += kern * (g[k] + sign_nr * g[n - k])
                if lhs != rhs:
                    return False
            if mask != 0 and mask != full_mask:
                d = exact_deficit_from_mask(n, mask, row)
                wt = mask.bit_count()
                if d >= 1 and 2 <= wt <= n - 1:
                    m0 = mask & ((1 << n) - 1)
                    m1 = mask >> 1
                    d0 = exact_deficit_from_mask(n - 1, m0, row_prev)
                    d1 = exact_deficit_from_mask(n - 1, m1, row_prev)
                    if d0 < d - 1 or d1 < d - 1:
                        return False
    return True


def verify_binomial_congruences() -> dict:
    """Directly verify mod-2 Lucas rows (2^a - 1, 2^a, 2^a - 2) and odd prime-power rows (p^a - 1)."""
    pow2_ok = True
    for a in range(1, 8):
        m_sub1 = (1 << a) - 1
        r_sub1 = pascal_row(m_sub1)
        if not all(v % 2 == 1 for v in r_sub1):
            pow2_ok = False
        r_pow2 = pascal_row(1 << a)
        if not all(r_pow2[k] % 2 == 0 for k in range(1, 1 << a)):
            pow2_ok = False
        if a >= 2:
            m_sub2 = (1 << a) - 2
            r_sub2 = pascal_row(m_sub2)
            for k, v in enumerate(r_sub2):
                expected = 1 if (k % 2 == 0) else 0
                if v % 2 != expected:
                    pow2_ok = False

    odd_pp_ok = True
    checked_odd_pp = []
    for n in range(3, 50, 2):
        pp = prime_power_base(n)
        if pp is None:
            continue
        p, _ = pp
        checked_odd_pp.append(n)
        row = pascal_row(n - 1)
        for k, v in enumerate(row):
            expected = (p - 1) if (k & 1) else 1
            if v % p != expected:
                odd_pp_ok = False

    return {
        "pow2_mod2_rows_a1_to_7_ok": pow2_ok,
        "odd_prime_power_modp_rows_up_to_49_ok": odd_pp_ok,
        "checked_odd_prime_powers": checked_odd_pp,
    }


def mitm_even_all_deficit_ge1(n: int) -> dict:
    """Exhaustive MITM over all 2^(n+1) symmetric Boolean functions on even n."""
    row = pascal_row(n)
    weights = [row[k] if (k % 2 == 0) else -row[k] for k in range(n + 1)]
    mid = (n + 1) // 2
    left_w = weights[:mid]
    right_w = weights[mid:]

    left_sums: dict[int, list[int]] = {}
    for mL in range(1 << len(left_w)):
        s = 0
        for i, w in enumerate(left_w):
            if (mL >> i) & 1:
                s += w
        left_sums.setdefault(s, []).append(mL)

    full_mask = (1 << (n + 1)) - 1
    counts: dict[int, int] = {}
    max_def = 0
    sample_max: list[int] | None = None
    pal_parities_ok = True

    for mR in range(1 << len(right_w)):
        sR = 0
        for i, w in enumerate(right_w):
            if (mR >> i) & 1:
                sR += w
        matches = left_sums.get(-sR)
        if not matches:
            continue
        for mL in matches:
            mask = mL | (mR << mid)
            if mask == 0 or mask == full_mask:
                continue
            d = exact_deficit_from_mask(n, mask, row)
            counts[d] = counts.get(d, 0) + 1
            is_pal = all(((mask >> k) & 1) == ((mask >> (n - k)) & 1) for k in range(n // 2))
            if is_pal and (d % 2 != 0):
                pal_parities_ok = False
            if d > max_def:
                max_def = d
                sample_max = [k for k in range(n + 1) if (mask >> k) & 1]

    return {
        "n": n,
        "gamma": max_def,
        "counts_by_deficit": {str(k): counts[k] for k in sorted(counts)},
        "sample_max_support": sample_max,
        "palindromic_parity_ok": pal_parities_ok,
    }


def mitm_odd_all_deficit_ge2(n: int) -> dict:
    """Exhaustive MITM over all 2^(n+1) symmetric Boolean functions on odd n for Delta >= 2.
    Every odd n >= 3 has Delta = 1 attained by every non-constant palindromic function,
    so Gamma(n) >= 1 unconditionally, and Gamma(n) >= 2 iff a non-constant solution to
    (M_0, M_1) = (0, 0) exists."""
    row = pascal_row(n)
    w0 = [row[k] if (k % 2 == 0) else -row[k] for k in range(n + 1)]
    w1 = [w0[k] * (2 * k - n) for k in range(n + 1)]
    mid = (n + 1) // 2

    left_map: dict[tuple[int, int], list[int]] = {}
    for mL in range(1 << mid):
        s0 = 0
        s1 = 0
        for i in range(mid):
            if (mL >> i) & 1:
                s0 += w0[i]
                s1 += w1[i]
        left_map.setdefault((s0, s1), []).append(mL)

    full_mask = (1 << (n + 1)) - 1
    counts: dict[int, int] = {}
    max_def = 1
    sample_max: list[int] | None = [0, n]
    pal_parities_ok = True
    sd_parities_ok = True

    rlen = (n + 1) - mid
    for mR in range(1 << rlen):
        s0 = 0
        s1 = 0
        for j in range(rlen):
            if (mR >> j) & 1:
                s0 += w0[mid + j]
                s1 += w1[mid + j]
        matches = left_map.get((-s0, -s1))
        if not matches:
            continue
        for mL in matches:
            mask = mL | (mR << mid)
            if mask == 0 or mask == full_mask:
                continue
            d = exact_deficit_from_mask(n, mask, row)
            counts[d] = counts.get(d, 0) + 1
            is_pal = all(((mask >> k) & 1) == ((mask >> (n - k)) & 1) for k in range((n + 1) // 2))
            is_sd = all(((mask >> k) & 1) != ((mask >> (n - k)) & 1) for k in range((n + 1) // 2))
            if is_pal and (d % 2 != 1):
                pal_parities_ok = False
            if is_sd and (d % 2 != 0):
                sd_parities_ok = False
            if d > max_def:
                max_def = d
                sample_max = [k for k in range(n + 1) if (mask >> k) & 1]

    return {
        "n": n,
        "gamma": max_def,
        "counts_ge2_by_deficit": {str(k): counts[k] for k in sorted(counts)},
        "sample_max_support": sample_max,
        "palindromic_parity_ok": pal_parities_ok,
        "self_dual_parity_ok": sd_parities_ok,
    }


def mitm_palindromic_odd_deficit_ge3(n: int) -> dict:
    """Exhaustive MITM over all 2^((n+1)/2) palindromic functions on odd n = 2m + 1
    for deficit >= 3 (equivalently ballot-difference sum = 0)."""
    m = (n - 1) // 2
    row2m = pascal_row(2 * m)
    bweights = [1]
    for k in range(1, m + 1):
        val = row2m[k] - row2m[k - 1]
        bweights.append(-val if (k & 1) else val)

    L = len(bweights)
    mid = L // 2
    left_map: dict[int, list[int]] = {}
    for mL in range(1 << mid):
        s = 0
        for i in range(mid):
            if (mL >> i) & 1:
                s += bweights[i]
        left_map.setdefault(s, []).append(mL)

    full_half = (1 << L) - 1
    row_n = pascal_row(n)
    count_ge3 = 0
    count_ge5 = 0
    min_support = None
    modp_prime_power_ok = True
    pow2_plus1_ok = True
    pow2_minus1_ok = True

    pp = prime_power_base(n)
    is_pow2_p1 = ((n - 1) & (n - 2) == 0) and (n >= 5)
    is_pow2_m1 = ((n + 1) & n == 0) and (n >= 3)

    rlen = L - mid
    for mR in range(1 << rlen):
        sR = 0
        for j in range(rlen):
            if (mR >> j) & 1:
                sR += bweights[mid + j]
        matches = left_map.get(-sR)
        if not matches:
            continue
        for mL in matches:
            hmask = mL | (mR << mid)
            if hmask == 0 or hmask == full_half:
                continue
            count_ge3 += 1
            g0 = hmask & 1
            g1 = (hmask >> 1) & 1 if L > 1 else g0
            wt_half = hmask.bit_count()
            abs_S = 2 * wt_half
            if min_support is None or abs_S < min_support:
                min_support = abs_S
            if pp is not None:
                p, _ = pp
                if (abs_S - g0) % p != 0:
                    modp_prime_power_ok = False
            if is_pow2_p1 and g0 != g1:
                pow2_plus1_ok = False
            if is_pow2_m1 and (abs_S % 4 != 0):
                pow2_minus1_ok = False
            m3 = 0
            for k in range(L):
                if (hmask >> k) & 1:
                    term = row_n[k] * ((2 * k - n) ** 3)
                    if k & 1:
                        m3 -= term
                    else:
                        m3 += term
            if m3 == 0:
                count_ge5 += 1

    return {
        "n": n,
        "palindromic_ge3_count": count_ge3,
        "palindromic_ge5_count": count_ge5,
        "min_support_size": min_support,
        "modp_prime_power_ok": modp_prime_power_ok,
        "pow2_plus1_ok": pow2_plus1_ok,
        "pow2_minus1_ok": pow2_minus1_ok,
    }


def mitm_palindromic_even_deficit_ge2(n: int) -> dict:
    """Exhaustive MITM over all 2^(n/2 + 1) palindromic functions on even n = 2m
    for deficit >= 2 (M_0 = 0) and deficit >= 4 (M_0 = M_2 = 0)."""
    m = n // 2
    row = pascal_row(n)
    w0 = []
    for k in range(m):
        val = 2 * row[k]
        w0.append(-val if (k & 1) else val)
    w0.append(-row[m] if (m & 1) else row[m])

    L = m + 1
    mid = L // 2
    left_map: dict[int, list[int]] = {}
    for mL in range(1 << mid):
        s = 0
        for i in range(mid):
            if (mL >> i) & 1:
                s += w0[i]
        left_map.setdefault(s, []).append(mL)

    full_half = (1 << L) - 1
    count_ge2 = 0
    count_ge4 = 0
    rlen = L - mid
    for mR in range(1 << rlen):
        sR = 0
        for j in range(rlen):
            if (mR >> j) & 1:
                sR += w0[mid + j]
        matches = left_map.get(-sR)
        if not matches:
            continue
        for mL in matches:
            hmask = mL | (mR << mid)
            if hmask == 0 or hmask == full_half:
                continue
            count_ge2 += 1
            m2 = 0
            for k in range(m):
                if (hmask >> k) & 1:
                    d = m - k
                    term = row[k] * d * d
                    if k & 1:
                        m2 -= term
                    else:
                        m2 += term
            if m2 == 0:
                count_ge4 += 1

    return {
        "n": n,
        "palindromic_ge2_count": count_ge2,
        "palindromic_ge4_count": count_ge4,
    }


def search_minimal_support_s3_d2(n_max: int) -> list[list[int]]:
    """Exact search for all |S| = 3 deficit >= 2 witnesses up to n_max using
    exact Lagrange equations C(n, a) - C(n, b) + C(n, c) = 0 and
    a C(n, a) - b C(n, b) + c C(n, c) = 0."""
    hits = []
    for n in range(3, n_max + 1):
        row = pascal_row(n)
        for a in range(n - 1):
            ca = row[a]
            for b in range(a + 1, n):
                if (b - a) % 2 == 0:
                    continue
                cb = row[b]
                if cb <= ca:
                    continue
                num = b * cb - a * ca
                den = cb - ca
                if num % den != 0:
                    continue
                c = num // den
                if c <= b or c > n or (c - a) % 2 != 0:
                    continue
                cc = row[c]
                if ca - cb + cc == 0 and a * ca - b * cb + c * cc == 0:
                    hits.append([n, a, b, c])
    return hits


def search_minimal_support_s4_pal_d3(n_max: int) -> dict:
    """Exact search for ALL 4-weight palindromic deficit-3 witnesses on odd 5 <= n <= n_max."""
    adj_hits = []
    nonadj_hits = []
    for n in range(5, n_max + 1, 2):
        row = pascal_row(n)
        half = (n - 1) // 2
        by_val: dict[int, list[int]] = {}
        for k in range(half + 1):
            val = (n - 2 * k) * row[k]
            by_val.setdefault(val, []).append(k)
        for val, ks in by_val.items():
            if len(ks) < 2:
                continue
            for i in range(len(ks)):
                for j in range(i + 1, len(ks)):
                    a, b = ks[i], ks[j]
                    if (b - a) % 2 == 1:
                        if b == a + 1:
                            adj_hits.append([n, a, b])
                        else:
                            nonadj_hits.append([n, a, b])
    return {"adjacent": adj_hits, "non_adjacent": nonadj_hits}


def search_minimal_support_s5_pal_d4(n_max: int) -> list[list[int]]:
    """Exact search for ALL 5-weight palindromic deficit-4 witnesses on even 6 <= n <= n_max."""
    hits = []
    for n in range(6, n_max + 1, 2):
        m = n // 2
        row = pascal_row(n)
        by_val: dict[int, list[int]] = {}
        for d in range(1, m + 1):
            val = d * d * row[m - d]
            by_val.setdefault(val, []).append(d)
        for val, ds in by_val.items():
            if len(ds) < 2:
                continue
            for i in range(len(ds)):
                for j in range(i + 1, len(ds)):
                    db, da = ds[i], ds[j]
                    if (db % 2 == 1) and (da % 2 == 0):
                        if row[m] == 2 * (row[m - db] - row[m - da]):
                            hits.append([n, db, da])
    return hits


def run_all() -> dict:
    # 0. Exhaustive parity-decoupling & restriction-inheritance check (n <= 10)
    parity_restrict_ok = verify_parity_decoupling_exhaustive(10)
    congruence_rows = verify_binomial_congruences()

    # 1. Exact Gamma(n) census for all 2 <= n <= 24 (full 2^(n+1) space via MITM)
    even_gamma = [mitm_even_all_deficit_ge1(n) for n in range(2, 25, 2)]
    odd_gamma = [mitm_odd_all_deficit_ge2(n) for n in range(3, 24, 2)]

    # Verify all self-dual functions on odd 3 <= n <= 19 have even deficit (including Delta = 0)
    sd_direct_ok = True
    sd_has_zero_deficit = False
    for n in range(3, 20, 2):
        row = pascal_row(n)
        half = (n + 1) // 2
        for hmask in range(1 << half):
            mask = hmask
            for k in range(half):
                if ((hmask >> k) & 1) == 0:
                    mask |= 1 << (n - k)
            d = exact_deficit_from_mask(n, mask, row)
            if d == 0:
                sd_has_zero_deficit = True
            if d % 2 != 0:
                sd_direct_ok = False
                break

    # 2. Exhaustive palindromic census: odd 3 <= n <= 39, even 2 <= n <= 38
    pal_odd = [mitm_palindromic_odd_deficit_ge3(n) for n in range(3, 40, 2)]
    pal_even = [mitm_palindromic_even_deficit_ge2(n) for n in range(2, 39, 2)]

    odd_primes_zero_ge3 = all(
        entry["palindromic_ge3_count"] == 0
        for entry in pal_odd
        if is_prime(entry["n"])
    )
    all_modp_mod2_ok = all(
        entry["modp_prime_power_ok"]
        and entry["pow2_plus1_ok"]
        and entry["pow2_minus1_ok"]
        for entry in pal_odd
    )
    pal_odd_zero_ge5 = all(entry["palindromic_ge5_count"] == 0 for entry in pal_odd)
    pal_even_zero_ge2 = all(entry["palindromic_ge2_count"] == 0 for entry in pal_even)
    pal_even_zero_ge4 = all(
        entry["palindromic_ge4_count"] == 0
        for entry in pal_even
        if entry["n"] >= 6
    )

    # 3. Exhaustive minimal-support searches
    s3_hits = search_minimal_support_s3_d2(400)
    s4_res = search_minimal_support_s4_pal_d3(1001)
    s5_hits = search_minimal_support_s5_pal_d4(1000)

    expected_s4_adj = [
        [4 * r * r - 1, 2 * r * r - r - 1, 2 * r * r - r]
        for r in range(2, 16)
    ]
    s4_exact_match = (s4_res["adjacent"] == expected_s4_adj) and (len(s4_res["non_adjacent"]) == 0)

    # 4. Composite-(n+1) 3-weight family verification for odd m = 3, 5, ..., 99 (n = 8..296)
    mod3_family_ok = True
    for m in range(3, 100, 2):
        n = 3 * m - 1
        row = pascal_row(n)
        S = [m - 1, m, 2 * m]
        m0 = sum(row[k] if (k % 2 == 0) else -row[k] for k in S)
        if m0 != 0:
            mod3_family_ok = False
            break

    # Verify explicit n = 24 witness (n + 1 = 25 = 5^2)
    row24 = pascal_row(24)
    w24 = [3, 4, 7, 9, 10, 11, 12, 13, 14, 20]
    mask24 = sum(1 << k for k in w24)
    def24 = exact_deficit_from_mask(24, mask24, row24)

    summary = {
        "paper_id": "ARR-2026-6KF6QNTQSA8GE8WM",
        "version": 2,
        "parity_decoupling_and_restriction_n2_to_10_ok": parity_restrict_ok,
        "binomial_congruence_rows": congruence_rows,
        "even_gamma_2_to_24": even_gamma,
        "odd_gamma_3_to_23": odd_gamma,
        "self_dual_even_deficit_3_to_19_ok": sd_direct_ok,
        "self_dual_attains_zero_deficit": sd_has_zero_deficit,
        "palindromic_odd_3_to_39": pal_odd,
        "palindromic_even_2_to_38": pal_even,
        "odd_primes_zero_palindromic_ge3": odd_primes_zero_ge3,
        "all_modp_mod2_obstructions_ok": all_modp_mod2_ok,
        "palindromic_odd_zero_ge5_up_to_39": pal_odd_zero_ge5,
        "palindromic_even_zero_ge2_2_to_38": pal_even_zero_ge2,
        "palindromic_even_zero_ge4_6_to_38": pal_even_zero_ge4,
        "s3_d2_hits_up_to_400": s3_hits,
        "s4_pal_d3_up_to_1001": s4_res,
        "s4_pal_d3_exact_4r2_minus_1_match": s4_exact_match,
        "s5_pal_d4_hits_6_to_1000": s5_hits,
        "composite_mod3_3weight_family_odd_m_3_to_99_ok": mod3_family_ok,
        "n24_witness": w24,
        "n24_witness_deficit": def24,
    }
    return summary


def main() -> None:
    t0_ns = time.perf_counter_ns()
    res = run_all()
    elapsed_ns = time.perf_counter_ns() - t0_ns
    elapsed_ms = elapsed_ns // 1_000_000

    out_dir = Path(__file__).resolve().parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(res, indent=2, sort_keys=True)
    sha16 = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    out_path = out_dir.joinpath("verification_report.json")
    out_path.write_text(payload + "\n", encoding="utf-8", newline="\n")

    print(f"SHA256_16={sha16}")
    print(f"RUNTIME_MS={elapsed_ms}")
    print(f"PARITY_RESTRICT_OK={res['parity_decoupling_and_restriction_n2_to_10_ok']}")
    print(f"CONGRUENCE_ROWS_OK={res['binomial_congruence_rows']['pow2_mod2_rows_a1_to_7_ok'] and res['binomial_congruence_rows']['odd_prime_power_modp_rows_up_to_49_ok']}")
    print(f"SELF_DUAL_OK={res['self_dual_even_deficit_3_to_19_ok']}")
    print(f"ODD_PRIMES_ZERO_GE3={res['odd_primes_zero_palindromic_ge3']}")
    print(f"MODP_MOD2_OK={res['all_modp_mod2_obstructions_ok']}")
    print(f"PAL_ODD_ZERO_GE5={res['palindromic_odd_zero_ge5_up_to_39']}")
    print(f"PAL_EVEN_ZERO_GE2={res['palindromic_even_zero_ge2_2_to_38']}")
    print(f"PAL_EVEN_ZERO_GE4={res['palindromic_even_zero_ge4_6_to_38']}")
    print(f"S3_D2_HITS={len(res['s3_d2_hits_up_to_400'])}")
    print(f"S4_ADJ_COUNT={len(res['s4_pal_d3_up_to_1001']['adjacent'])}")
    print(f"S4_NONADJ_COUNT={len(res['s4_pal_d3_up_to_1001']['non_adjacent'])}")
    print(f"S4_EXACT_MATCH={res['s4_pal_d3_exact_4r2_minus_1_match']}")
    print(f"S5_D4_HITS={len(res['s5_pal_d4_hits_6_to_1000'])}")
    print(f"MOD3_FAMILY_OK={res['composite_mod3_3weight_family_odd_m_3_to_99_ok']}")
    print(f"N24_DEFICIT={res['n24_witness_deficit']}")
    print("EVEN_GAMMA:", [(e["n"], e["gamma"]) for e in res["even_gamma_2_to_24"]])
    print("ODD_GAMMA:", [(e["n"], e["gamma"]) for e in res["odd_gamma_3_to_23"]])
    print("PAL_ODD_GE3:", [(e["n"], e["palindromic_ge3_count"], e["min_support_size"]) for e in res["palindromic_odd_3_to_39"] if e["palindromic_ge3_count"] > 0])


if __name__ == "__main__":
    main()
