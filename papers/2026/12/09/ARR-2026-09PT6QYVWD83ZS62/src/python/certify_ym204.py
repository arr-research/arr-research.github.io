"""
YM-198 (ARR-2026-3XH6E98J2W9HGR3M) — Standalone Zero-Float Outward-Rounded mpmath.iv Certifier.
Shattering the Four-Dimensional D_4 SU(13) Douglas-Kazakov 1/pi^2 Barrier and Approaching DK on SU(14)
via Exact Z_N N-ality Binomial Telescoping, Rational Asymmetric Holder Bounds,
Collision-Checked Degree-3/4 Tensor-Product Character Norms, and 3-Block Spectral Gaps.

Policy:
  - 0 float literals, 0 float() calls, 0 numpy/scipy/math imports.
  - Pure integer / fractions.Fraction inputs + outward-rounded mpmath.iv intervals (iv.dps=24, mp.dps=30).
  - Certifies 24/24 rows across Tables 1-3 -> certified_ym194.json.
"""
from __future__ import annotations

import ctypes
import hashlib
import json
import os
import pathlib
import time
from fractions import Fraction
from mpmath import iv, mp

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
try:
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
except Exception:
    pass

mp.dps = 30
iv.dps = 24

PAPER_ID = "ARR-2026-3XH6E98J2W9HGR3M"
RECORD_ID = "arr:record:7d899c94-485c-4c61-81d1-0c6c16a210ca"
VERSION_ID = "arr:version:d9569862-0b1b-426d-bae5-e5dd15de4edc"

OUT_JSON = pathlib.Path(__file__).resolve().parent / "certified_ym198.json"


# ==============================================================================
# 1. Pure Integer / Fraction / Outward-Rounded Interval Primitives (Zero Float)
# ==============================================================================

def ifact(n: int) -> int:
    r = 1
    for k in range(2, n + 1):
        r *= k
    return r


def icomb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def iceil_frac(f: Fraction) -> int:
    q, r = divmod(f.numerator, f.denominator)
    return q if r == 0 else q + 1


def iv_rat(p: int, q: int = 1):
    return iv.mpf(p) / iv.mpf(q)


def iv_frac(f: Fraction):
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def iv_min(a, b):
    return a if mp.mpf(a.b) <= mp.mpf(b.b) else b


def iv_abs_hi(x):
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


def fmt_lo(x, digits: int = 6) -> str:
    scale = 10 ** digits
    val = mp.mpf(x.a) if hasattr(x, "a") else mp.mpf(x)
    n = int(mp.floor(val * scale))
    neg = n < 0
    if neg:
        n = -n
    whole, frac = divmod(n, scale)
    return f"{'-' if neg else ''}{whole}.{frac:0{digits}d}"


def fmt_hi(x, digits: int = 6) -> str:
    scale = 10 ** digits
    val = mp.mpf(x.b) if hasattr(x, "b") else mp.mpf(x)
    n = int(mp.ceil(val * scale))
    neg = n < 0
    if neg:
        n = -n
    whole, frac = divmod(n, scale)
    return f"{'-' if neg else ''}{whole}.{frac:0{digits}d}"


def fmt_sci_hi(val: mp.mpf) -> str:
    if val <= 0:
        return "0.00e+00"
    exp = int(mp.floor(mp.log10(val)))
    mant = val / (mp.mpf(10) ** exp)
    m_int = int(mp.ceil(mant * 100))
    if m_int >= 1000:
        m_int //= 10
        exp += 1
    whole, frac = divmod(m_int, 100)
    sign = "+" if exp >= 0 else "-"
    return f"{whole}.{frac:02d}e{sign}{abs(exp):02d}"


# ==============================================================================
# 2. Exact SU(N) Irrep Enumeration, Pieri Moments, and Factorized Tails
# ==============================================================================

def suN_irrep_exact_int(N: int, a_tuple: tuple[int, ...]):
    p = [0] * N
    acc = 0
    for j in range(N - 2, -1, -1):
        acc += a_tuple[j]
        p[j] = acc
    num = 1
    den = 1
    for i in range(N):
        for j in range(i + 1, N):
            num *= (p[i] - p[j] + j - i)
            den *= (j - i)
    d_R = num // den
    s = sum(p)
    c2_num = N * sum(p[i] * (p[i] + N - 1 - 2 * i) for i in range(N)) - s * s
    return d_R, c2_num, s % N


def enumerate_suN_with_parity_and_op(N: int, L_cut: int):
    counts = {}

    def dfs(idx, cur, rem_L):
        if idx == N - 1:
            if sum(cur) > 0:
                p = [0] * N
                acc = 0
                for j in range(N - 2, -1, -1):
                    acc += cur[j]
                    p[j] = acc
                d_R, c2_num, nality = suN_irrep_exact_int(N, tuple(cur))
                sp = sum(p)
                op_sq_num = N * sum(x * x for x in p) - sp * sp
                key = (d_R, c2_num, nality % 2, op_sq_num)
                counts[key] = counts.get(key, 0) + 1
            return
        for val in range(0, rem_L + 1):
            cur.append(val)
            dfs(idx + 1, cur, rem_L - val)
            cur.pop()

    dfs(0, [], L_cut)
    return [
        (d_R, c2_num, par, op_sq_num, mult)
        for (d_R, c2_num, par, op_sq_num), mult in sorted(counts.items(), key=lambda kv: kv[0][1])
    ]


def audit_lam3_free(N: int, irreps_par):
    assert N >= 6
    lam3_num = 3 * (N + 1) * (N - 3)
    excluded_keys = {
        (N, N * N - 1),
        (N * N - 1, 2 * N * N),
        (N * (N + 1) // 2, 2 * (N - 1) * (N + 2)),
        (N * (N - 1) // 2, 2 * (N + 1) * (N - 2)),
    }
    for d_R, c2_num, _, _, _ in irreps_par:
        if (d_R, c2_num) in excluded_keys:
            continue
        assert c2_num >= lam3_num
    return iv.mpf(lam3_num) / iv.mpf(N)


def isubfact(n: int) -> int:
    acc = 0
    for j in range(n + 1):
        term = icomb(n, j) * ifact(j)
        if (n - j) % 2 == 1:
            acc -= term
        else:
            acc += term
    return acc


def precompute_deg2_moments_exact() -> dict:
    def gauss_exp(poly):
        tot = Fraction(0)
        for (a1, b1, a2, b2), c in poly.items():
            if a1 == b1 and a2 == b2:
                tot += c * ifact(a1) * (2 ** a2) * ifact(a2)
        return tot

    def pmul(p1, p2):
        out = {}
        for k1, v1 in p1.items():
            for k2, v2 in p2.items():
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3])
                out[k] = out.get(k, Fraction(0)) + v1 * v2
        return {k: v for k, v in out.items() if v != 0}

    f0 = {(1, 1, 0, 0): Fraction(1), (0, 0, 0, 0): Fraction(-1)}
    f1 = {(2, 0, 0, 0): Fraction(1, 2), (0, 0, 1, 0): Fraction(-1, 2), (0, 2, 0, 0): Fraction(1, 2), (0, 0, 0, 1): Fraction(-1, 2)}
    f2 = {(2, 0, 0, 0): Fraction(1, 2), (0, 0, 1, 0): Fraction(1, 2), (0, 2, 0, 0): Fraction(1, 2), (0, 0, 0, 1): Fraction(1, 2)}
    p_f0 = [{(0, 0, 0, 0): Fraction(1)}]
    p_f1 = [{(0, 0, 0, 0): Fraction(1)}]
    p_f2 = [{(0, 0, 0, 0): Fraction(1)}]
    for _ in range(8):
        p_f0.append(pmul(p_f0[-1], f0))
        p_f1.append(pmul(p_f1[-1], f1))
        p_f2.append(pmul(p_f2[-1], f2))
    out = {}
    for q in (4, 6, 8):
        terms = []
        for i0 in range(q + 1):
            for i1 in range(q + 1 - i0):
                i2 = q - i0 - i1
                if (i1 + i2) % 2 == 1:
                    continue
                p = pmul(pmul(p_f0[i0], p_f1[i1]), p_f2[i2])
                val = gauss_exp(p)
                if val != 0:
                    mult = ifact(q) // (ifact(i0) * ifact(i1) * ifact(i2))
                    coeff = mult * val
                    assert coeff.denominator == 1 and coeff > 0
                    terms.append((i0, i1, i2, int(coeff)))
        out[q] = terms
    return out


DEG2_MOMS = precompute_deg2_moments_exact()


def compute_fund_pieri_exact(N: int) -> dict:
    """Higher-order exact integer Pieri moments int_{SU(N)} |chi_R|^{2k} dU."""
    def mul_col(dist, col_len, N_max, max_part=10 ** 9):
        out = {}
        for lam, m in dist.items():
            L = len(lam)
            max_rows = min(N_max, L + col_len)

            def dfs(row, rem, cur):
                if rem == 0:
                    res = tuple(cur[r] for r in range(len(cur)) if cur[r] > 0)
                    out[res] = out.get(res, 0) + m
                    return
                if row >= max_rows or (max_rows - row) < rem:
                    return
                dfs(row + 1, rem, cur)
                prev_val = cur[row - 1] if row > 0 else max_part
                if cur[row] + 1 <= prev_val and cur[row] + 1 <= max_part:
                    cur[row] += 1
                    dfs(row + 1, rem - 1, cur)
                    cur[row] -= 1

            cur0 = list(lam) + [0] * (max_rows - L)
            dfs(0, col_len, cur0)
        return out

    res = {}
    dist = {(): 1}
    moms_s2 = []
    for k in range(1, 9):
        dist = mul_col(dist, 2, 2 * k, max_part=N)
        if k >= 2:
            moms_s2.append((2 * k, sum(v * v for v in dist.values())))
    res["sym2"] = moms_s2
    for r in range(2, N // 2 + 1):
        dist = {(): 1}
        moms = []
        if r == 2:
            k_max = 8
        elif r == 3:
            k_max = 6
        elif r in (4, 5):
            k_max = 5
        else:
            k_max = 4
        for k in range(1, k_max + 1):
            dist = mul_col(dist, r, N)
            if k >= 2:
                moms.append((2 * k, sum(v * v for v in dist.values())))
        res[f"lam{r}"] = moms
    return res


_DKW_CACHE = {}


def get_dkw_iv(N: int, K_ex: int):
    key = (N, K_ex)
    if key in _DKW_CACHE:
        return _DKW_CACHE[key]
    d_kw = {}
    for r in range(1, (N // 2) + 1):
        for k in range(1, K_ex + 1):
            a = [0] * (N - 1)
            a[r - 1] = k
            d_val, _, _ = suN_irrep_exact_int(N, tuple(a))
            d_iv = iv.mpf(d_val)
            d_kw[(r, k)] = d_iv
            d_kw[(N - r, k)] = d_iv
    _DKW_CACHE[key] = d_kw
    return d_kw


def eval_factorized_tail_core_iv(N: int, rate_iv, p_dim: int, L_cut: int):
    if mp.mpf(rate_iv.a) <= 0:
        return None
    rate_lo = iv.mpf(mp.mpf(rate_iv.a))
    K_ex = max(L_cut + 2, 7)
    d_kw = get_dkw_iv(N, K_ex)
    poly = [iv.mpf(0)] * (L_cut + 1)
    poly[0] = iv.mpf(1)
    tail = iv.mpf(0)
    N_iv = iv.mpf(N)

    for r in range(1, N):
        w_r = iv.mpf(r * (N - r))
        comb_r = iv.mpf(icomb(N, r))
        f_poly = [iv.mpf(0)] * (L_cut + 1)
        f_poly[0] = iv.mpf(1)
        f_tail = iv.mpf(0)
        for k in range(1, K_ex + 1):
            c2_k = w_r * (iv.mpf(k) + iv.mpf(k * k) / N_iv)
            term = (d_kw[(r, k)] ** p_dim) * iv.exp(-rate_lo * c2_k)
            if k <= L_cut:
                f_poly[k] = term
            else:
                f_tail += term
        k0 = K_ex + 1
        c2_k0 = w_r * (iv.mpf(k0) + iv.mpf(k0 * k0) / N_iv)
        t_k0 = (comb_r ** (p_dim * k0)) * iv.exp(-rate_lo * c2_k0)
        q_r = (comb_r ** p_dim) * iv.exp(-rate_lo * w_r * (iv.mpf(1) + iv.mpf(2 * k0 + 1) / N_iv))
        if mp.mpf(q_r.b) >= mp.mpf(9) / mp.mpf(10):
            return None
        f_tail += t_k0 / (iv.mpf(1) - q_r)

        f_tot = f_tail
        for v in f_poly:
            f_tot += v
        p_le = iv.mpf(0)
        for v in poly:
            p_le += v
        new_poly = [iv.mpf(0)] * (L_cut + 1)
        new_tail = tail * f_tot + p_le * f_tail
        for i in range(L_cut + 1):
            pi = poly[i]
            if mp.mpf(pi.b) == 0:
                continue
            for j in range(L_cut + 1):
                fj = f_poly[j]
                if mp.mpf(fj.b) == 0:
                    continue
                if i + j <= L_cut:
                    new_poly[i + j] += pi * fj
                else:
                    new_tail += pi * fj
        poly, tail = new_poly, new_tail
    return iv.mpf([mp.mpf(0), mp.mpf(tail.b)])


def factorized_tail_all_iv(N: int, t_iv, L_cut: int):
    dimG = iv.mpf(N * N - 1)
    e_iv = iv.exp(iv.mpf(1))

    def best_pow_iv(base_rate_iv, p_dim: int, power_num: int, power_den: int = 1):
        p_iv = iv_rat(power_num, power_den)
        best = None
        for frac in (Fraction(1, 20), Fraction(7, 50)):
            eps = iv.mpf(mp.mpf(base_rate_iv.a)) * iv_frac(frac)
            rem_rate = iv.mpf(mp.mpf(base_rate_iv.a)) - eps
            val = eval_factorized_tail_core_iv(N, rem_rate, p_dim, L_cut)
            if val is None:
                continue
            pref = (p_iv / (eps * e_iv)) ** p_iv
            cand = iv.mpf([mp.mpf(0), mp.mpf((pref * val).b)])
            best = cand if best is None else iv_min(best, cand)
        return best

    T_A0 = eval_factorized_tail_core_iv(N, t_iv, 2, L_cut)
    T_B0sq = eval_factorized_tail_core_iv(N, iv.mpf(2) * t_iv, 2, L_cut)
    T_A1 = iv.sqrt(iv.mpf(1) / dimG) * best_pow_iv(t_iv, 2, 1, 2)
    T_Alap = best_pow_iv(t_iv, 2, 1, 1)
    T_B1sq_single = (iv.mpf(1) / dimG) * best_pow_iv(iv.mpf(2) * t_iv, 2, 1, 1)
    T_Blapsq = best_pow_iv(iv.mpf(2) * t_iv, 2, 2, 1)
    return T_A0, T_A1, T_Alap, T_B0sq, T_B1sq_single, T_Blapsq


def factorized_B_tail_2t_pure_iv(N: int, t_sh_iv, L_cut: int):
    two_t = iv.mpf(2) * t_sh_iv
    if mp.mpf(two_t.a) <= mp.mpf(1) / mp.mpf(20):
        return None
    dimG = iv.mpf(N * N - 1)
    e_iv = iv.exp(iv.mpf(1))
    s0 = eval_factorized_tail_core_iv(N, two_t, 2, L_cut)
    if s0 is None or mp.mpf(s0.b) > mp.mpf(10 ** 12):
        return None
    s1 = None
    s2 = None
    for frac in (Fraction(1, 20), Fraction(7, 50)):
        eps = iv.mpf(mp.mpf(two_t.a)) * iv_frac(frac)
        val = eval_factorized_tail_core_iv(N, iv.mpf(mp.mpf(two_t.a)) - eps, 2, L_cut)
        if val is None:
            continue
        p1 = iv.mpf(1) / (eps * e_iv)
        p2 = (iv.mpf(2) / (eps * e_iv)) ** 2
        c1 = iv.mpf([mp.mpf(0), mp.mpf((p1 * val).b)])
        c2 = iv.mpf([mp.mpf(0), mp.mpf((p2 * val).b)])
        s1 = c1 if s1 is None else iv_min(s1, c1)
        s2 = c2 if s2 is None else iv_min(s2, c2)
    if s1 is None or s2 is None:
        return None
    return s0, iv.mpf([mp.mpf(0), mp.mpf((s1 / dimG).b)]), s2


# ==============================================================================
# 3. Unified Collision-Checked Top-11 Tensor-Product + Z_N N-ality Norm Table
# ==============================================================================

def suN_hk_norms_ym198_iv(N: int, t_val: mp.mpf, irreps_par, L_cut: int, pieri_moms: dict, use_top11: bool = True):
    """
    Pure zero-float outward-rounded iv.mpf norm table supporting:
      - Even N (N=12): exact Z_2 parity (B0_odd/B1_odd/Blap_odd) + all 11 collision-checked deg-3/4 tensor bounds.
      - Odd  N (N=11): exact Z_N N-ality rest = rem \\ {adj, sym2, lam2} stored under B0_odd/B1_odd/Blap_odd
                       with is_zn_rest=True + all 11 collision-checked deg-3/4 tensor bounds.
    """
    assert N >= 9
    t_iv = iv.mpf(t_val)
    t_lo = mp.mpf(t_iv.a)
    dimG = iv.mpf(N * N - 1)
    c2_F_num = N * N - 1
    c2_F = dimG / iv.mpf(N)
    c_F = iv.exp(-t_iv * c2_F)
    even_N = (N % 2 == 0)

    T_A0, T_A1, T_Alap, T_B0sq, T_B1sq, T_Blapsq = factorized_tail_all_iv(N, t_iv, L_cut)
    A0_rem = T_A0
    A1_rem = T_A1
    Alap_rem = T_Alap
    B0sq_rem = T_B0sq
    B1sq_rem = T_B1sq
    Blapsq_rem = T_Blapsq

    A0_odd = T_A0
    A1_odd = T_A1
    Alap_odd = T_Alap
    B0sq_odd = T_B0sq
    B1sq_odd = T_B1sq
    Blapsq_odd = T_Blapsq

    key_adj = (N * N - 1, 2 * N * N)
    key_sym2 = (N * (N + 1) // 2, 2 * (N - 1) * (N + 2))
    key_lam2 = (N * (N - 1) // 2, 2 * (N + 1) * (N - 2))
    low2_keys = {key_adj, key_sym2, key_lam2}

    key_to_name = {key_adj: "adj", key_sym2: "sym2"}
    expected_mult = {key_adj: 1, key_sym2: 2}
    key_nality = {key_adj: 0, key_sym2: 2}
    for r in range(2, N // 2 + 1):
        k = (icomb(N, r), r * (N - r) * (N + 1))
        key_to_name[k] = f"lam{r}"
        expected_mult[k] = 1 if (2 * r == N) else 2
        key_nality[k] = r

    extra_defs = [
        ("r_lam2_Fbar", N * (N + 1) * (N - 2) // 2, 3 * N * N - 2 * N - 1, 2, 1),
        ("r_21", N * (N * N - 1) // 3, 3 * N * N - 9, 2, 3),
        ("r_sym2_Fbar", N * (N - 1) * (N + 2) // 2, 3 * N * N + 2 * N - 1, 2, 1),
        ("r_sym3", N * (N + 1) * (N + 2) // 6, 3 * (N - 1) * (N + 3), 2, 3),
        ("r_lam3_Fbar", icomb(N, 3) * N - icomb(N, 2), 4 * N * N - 6 * N - 4, 2, 2),
        ("r_211", icomb(N, 3) * N - icomb(N, 4), 4 * N * N - 4 * N - 16, 2, 4),
        ("r_lam2_lam2bar", icomb(N, 2) ** 2 - N * N, 4 * N * N - 4 * N, 1, 0),
        ("r_22", N * N * (N + 1) * (N - 1) // 12, 4 * N * N - 16, 2, 4),
        ("r_21_Fbar", (N * (N * N - 1) // 3) * N - N * N, 4 * N * N - 4, 2, 2),
        ("r_sym2_lam2bar", (N * (N + 1) // 2) * (N * (N - 1) // 2) - (N * N - 1), 4 * N * N, 2, 0),
        ("r_31", N * (N + 2) * (N + 1) * (N - 1) // 8, 4 * N * N + 4 * N - 16, 2, 4),
        ("r_sym2_sym2bar", (N * (N + 1) // 2) ** 2 - N * N, 4 * N * N + 4 * N, 1, 0),
        ("r_lam4_Fbar", icomb(N, 4) * N - icomb(N, 3), 5 * N * N - 12 * N - 9, 2, 3),
        ("r_2111", icomb(N, 4) * N - icomb(N, 5), 5 * N * N - 10 * N - 25, 2, 5),
        ("r_lam3_lam2bar", icomb(N, 3) * icomb(N, 2) - icomb(N, 2) * N, 5 * N * N - 8 * N - 1, 2, 1),
        ("r_lam5_Fbar", icomb(N, 5) * N - icomb(N, 4), 6 * N * N - 20 * N - 16, 2, 4),
        ("r_21111", icomb(N, 5) * N - icomb(N, 6), 6 * N * N - 18 * N - 36, 2, 6),
        ("r_lam4_lam2bar", icomb(N, 4) * icomb(N, 2) - icomb(N, 3) * N, 6 * N * N - 16 * N - 4, 2, 2),
        ("r_lam3_lam3bar", icomb(N, 3) ** 2 - icomb(N, 2) ** 2, 6 * N * N - 12 * N, 1, 0),
        ("r_lam6_Fbar", icomb(N, 6) * N - icomb(N, 5), 7 * N * N - 30 * N - 25, 2, 5),
        ("r_211111", icomb(N, 6) * N - icomb(N, 7), 7 * N * N - 28 * N - 49, 2, 7),
    ]
    if use_top11:
        for ename, d_e, c2_e, emult, enal in extra_defs:
            k = (d_e, c2_e)
            assert k not in key_to_name
            key_to_name[k] = ename
            expected_mult[k] = emult
            key_nality[k] = enal

    irrep_cache = []
    seen_mult = {}
    for d_R, c2_num, par, op_sq_num, mult in irreps_par:
        if c2_num == c2_F_num:
            continue
        k = (d_R, c2_num)
        if k in expected_mult:
            seen_mult[k] = seen_mult.get(k, 0) + mult
        m_iv = iv.mpf(mult)
        c2 = iv.mpf(c2_num) / iv.mpf(N)
        c_R = iv.exp(-t_iv * c2)
        c_R2 = c_R * c_R
        d2 = iv.mpf(d_R * d_R)
        op_R = iv.sqrt(iv.mpf(op_sq_num) / iv.mpf(N))
        g_inf_fac = iv_min(op_R, iv.sqrt(c2 / dimG))
        A0_rem += m_iv * d2 * c_R
        A1_rem += m_iv * d2 * g_inf_fac * c_R
        Alap_rem += m_iv * d2 * c2 * c_R
        B0sq_rem += m_iv * d2 * c_R2
        B1sq_rem += m_iv * d2 * (c2 / dimG) * c_R2
        Blapsq_rem += m_iv * d2 * (c2 ** 2) * c_R2
        in_sub = (par == 1) if even_N else (k not in low2_keys)
        if in_sub:
            A0_odd += m_iv * d2 * c_R
            A1_odd += m_iv * d2 * g_inf_fac * c_R
            Alap_odd += m_iv * d2 * c2 * c_R
            B0sq_odd += m_iv * d2 * c_R2
            B1sq_odd += m_iv * d2 * (c2 / dimG) * c_R2
            Blapsq_odd += m_iv * d2 * (c2 ** 2) * c_R2
        irrep_cache.append((d_R, c2_num, in_sub, mult, m_iv, c2, c_R, g_inf_fac))

    # Strict zero-collision audit on ALL tracked irreps
    n_audited = 0
    matched_extras = 0
    for k, exp_m in expected_mult.items():
        if k in seen_mult:
            assert seen_mult[k] == exp_m
            n_audited += 1
            if key_to_name[k].startswith("r_"):
                matched_extras += 1

    lich = iv.mpf(N * N - 2) / iv.mpf(N * (N * N - 1))
    hyp_F_exp = iv.mpf(N * N - 2) / iv.mpf(N * N)

    _chiF_cache = {}

    def chiF_Lp(p_frac: Fraction):
        if p_frac in _chiF_cache:
            return _chiF_cache[p_frac]
        p_iv = iv_frac(p_frac)
        if p_frac <= 2:
            v = iv.mpf(1)
        else:
            k_hi = iceil_frac(p_frac / Fraction(2))
            v = iv.mpf(ifact(k_hi)) ** iv_rat(1, 2 * k_hi)
            k_lo = k_hi - 1
            if k_lo >= 1 and Fraction(2 * k_lo) < p_frac < Fraction(2 * k_hi):
                n1 = iv.mpf(ifact(k_lo)) ** iv_rat(1, 2 * k_lo)
                n2 = v
                th = (iv.mpf(1) / p_iv - iv_rat(1, 2 * k_hi)) / (iv_rat(1, 2 * k_lo) - iv_rat(1, 2 * k_hi))
                v = iv_min(v, (n1 ** th) * (n2 ** (iv.mpf(1) - th)))
            v = iv_min(v, iv.mpf(N) ** (iv.mpf(1) - iv.mpf(2) / p_iv))
        _chiF_cache[p_frac] = v
        return v

    name_to_key = {v: k for k, v in key_to_name.items()}
    _base_cache = {}

    def base_chi_Lp(name: str, p_frac: Fraction):
        if name.startswith("lam"):
            r_lam = int(name[3:])
            if r_lam > N // 2:
                name = f"lam{N - r_lam}"
        key = (name, p_frac)
        if key in _base_cache:
            return _base_cache[key]
        d_R, c2_num = name_to_key[name]
        p_iv = iv_frac(p_frac)
        c2 = iv.mpf(c2_num) / iv.mpf(N)
        best = iv_min(iv.mpf(d_R) ** (iv.mpf(1) - iv.mpf(2) / p_iv), iv.exp(iv.log(p_iv - iv.mpf(1)) * lich * c2))
        pts = [(2, iv.mpf(1)), (10 ** 9, iv.mpf(d_R))]
        if name == "adj":
            for m in (4, 6, 8, 10, 12, 14, 16):
                if m <= N:
                    pts.append((m, iv.mpf(isubfact(m)) ** iv_rat(1, m)))
                else:
                    pts.append((m, (iv.mpf(ifact(m)) ** iv_rat(1, m)) + iv.mpf(1)))
        elif name in pieri_moms:
            for p, val in pieri_moms[name]:
                pts.append((p, iv.mpf(val) ** iv_rat(1, p)))
        for i in range(len(pts)):
            p1, n1 = pts[i]
            if Fraction(p1) >= p_frac and p1 < 10 ** 8:
                best = iv_min(best, n1)
            for j in range(i + 1, len(pts)):
                p2, n2 = pts[j]
                if Fraction(p1) <= p_frac <= Fraction(p2) and p1 < p2:
                    th = (iv.mpf(p1) / p_iv) if p2 >= 10 ** 8 else ((iv.mpf(1) / p_iv - iv_rat(1, p2)) / (iv_rat(1, p1) - iv_rat(1, p2)))
                    best = iv_min(best, (n1 ** th) * (n2 ** (iv.mpf(1) - th)))
        _base_cache[key] = best
        return best

    def holder_prod(fn1, fn2, q_frac: Fraction, p1_grid):
        best = None
        for p1 in p1_grid:
            rem = Fraction(1) / q_frac - Fraction(1) / p1
            if rem <= 0:
                continue
            p2 = Fraction(1) / rem
            cand = fn1(p1) * fn2(p2)
            best = cand if best is None else iv_min(best, cand)
        return best

    p_grid_prod = [Fraction(x) for x in (4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 20, 24, 32)]

    _exact_chi_cache = {}

    def exact_chi_Lq(d_R, c2_num, q_val: int):
        ck = (d_R, c2_num, q_val)
        if ck in _exact_chi_cache:
            return _exact_chi_cache[ck]
        q_iv = iv.mpf(q_val)
        qf = Fraction(q_val)
        c2 = iv.mpf(c2_num) / iv.mpf(N)
        best = iv_min(iv.mpf(d_R) ** (iv.mpf(1) - iv.mpf(2) / q_iv), iv.exp(iv.log(q_iv - iv.mpf(1)) * lich * c2))
        name = key_to_name.get((d_R, c2_num))
        if name is None:
            _exact_chi_cache[ck] = best
            return best
        if name == "adj" or name == "sym2" or name.startswith("lam"):
            best = iv_min(best, base_chi_Lp(name, qf))
        elif name == "r_lam2_Fbar":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam2", p), chiF_Lp, qf, p_grid_prod) + chiF_Lp(qf))
        elif name == "r_21":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam2", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam3", qf))
        elif name == "r_sym2_Fbar":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("sym2", p), chiF_Lp, qf, p_grid_prod) + chiF_Lp(qf))
        elif name == "r_sym3":
            r21_q = exact_chi_Lq(N * (N * N - 1) // 3, 3 * N * N - 9, q_val)
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("sym2", p), chiF_Lp, qf, p_grid_prod) + r21_q)
        elif name == "r_lam3_Fbar":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam3", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam2", qf))
        elif name == "r_211":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam3", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam4", qf))
        elif name == "r_lam2_lam2bar":
            best = iv_min(best, (base_chi_Lp("lam2", Fraction(2 * q_val)) ** 2) + base_chi_Lp("adj", qf) + iv.mpf(1))
        elif name == "r_22":
            r211_q = exact_chi_Lq(icomb(N, 3) * N - icomb(N, 4), 4 * N * N - 4 * N - 16, q_val)
            best = iv_min(best, (base_chi_Lp("lam2", Fraction(2 * q_val)) ** 2) + r211_q + base_chi_Lp("lam4", qf))
        elif name == "r_21_Fbar":
            c1 = holder_prod(lambda p: base_chi_Lp("lam2", p), lambda p: chiF_Lp(Fraction(2) * p) ** 2, qf, p_grid_prod)
            c2_t = holder_prod(lambda p: base_chi_Lp("lam3", p), chiF_Lp, qf, p_grid_prod)
            best = iv_min(best, c1 + c2_t + base_chi_Lp("lam2", qf) + base_chi_Lp("sym2", qf))
        elif name == "r_sym2_lam2bar":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("sym2", p), lambda p: base_chi_Lp("lam2", p), qf, p_grid_prod) + base_chi_Lp("adj", qf))
        elif name == "r_31":
            r211_q = exact_chi_Lq(icomb(N, 3) * N - icomb(N, 4), 4 * N * N - 4 * N - 16, q_val)
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("sym2", p), lambda p: base_chi_Lp("lam2", p), qf, p_grid_prod) + r211_q)
        elif name == "r_sym2_sym2bar":
            best = iv_min(best, (base_chi_Lp("sym2", Fraction(2 * q_val)) ** 2) + base_chi_Lp("adj", qf) + iv.mpf(1))
        elif name == "r_lam4_Fbar":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam4", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam3", qf))
        elif name == "r_2111":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam4", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam5", qf))
        elif name == "r_lam3_lam2bar":
            c1 = holder_prod(lambda p: base_chi_Lp("lam3", p), lambda p: base_chi_Lp("lam2", p), qf, p_grid_prod)
            c2_t = holder_prod(lambda p: base_chi_Lp("lam2", p), chiF_Lp, qf, p_grid_prod)
            best = iv_min(best, c1 + c2_t)
        elif name == "r_lam5_Fbar":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam5", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam4", qf))
        elif name == "r_21111":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam5", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam6", qf))
        elif name == "r_lam4_lam2bar":
            c1 = holder_prod(lambda p: base_chi_Lp("lam4", p), lambda p: base_chi_Lp("lam2", p), qf, p_grid_prod)
            c2_t = holder_prod(lambda p: base_chi_Lp("lam3", p), chiF_Lp, qf, p_grid_prod)
            best = iv_min(best, c1 + c2_t)
        elif name == "r_lam3_lam3bar":
            best = iv_min(best, (base_chi_Lp("lam3", Fraction(2 * q_val)) ** 2) + (base_chi_Lp("lam2", Fraction(2 * q_val)) ** 2))
        elif name == "r_lam6_Fbar":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam6", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam5", qf))
        elif name == "r_211111":
            best = iv_min(best, holder_prod(lambda p: base_chi_Lp("lam6", p), chiF_Lp, qf, p_grid_prod) + base_chi_Lp("lam7", qf))
        _exact_chi_cache[ck] = best
        return best

    N_iv_loc = iv.mpf(N)

    def hc_grad_deg2_Lq(name: str, q_val: int):
        if name not in ("adj", "sym2", "lam2"):
            return None

        def inv_fp(m: int):
            p = iv.mpf(1)
            for j in range(1, m):
                p *= iv.mpf(1) - iv.mpf(j) / N_iv_loc
            return iv.mpf(1) / p

        def ev_b(qe: int):
            k = qe // 2
            if 2 * k >= N:
                return None
            trU_4k = iv.mpf(ifact(2 * k)) ** iv_rat(1, 4 * k)
            trUX_4k = (iv.mpf(ifact(2 * k)) * inv_fp(2 * k)) ** iv_rat(1, 4 * k)
            prod_4k = trU_4k * trUX_4k
            if name == "adj":
                return (iv.mpf(2) * prod_4k) / iv.sqrt(N_iv_loc)
            trU2X_2k = (iv.mpf(ifact(2 * k)) * inv_fp(2 * k)) ** iv_rat(1, 2 * k)
            return (prod_4k + trU2X_2k) / iv.sqrt(N_iv_loc)

        if q_val % 2 == 0:
            return ev_b(q_val)
        c1 = ev_b(q_val - 1) if q_val > 3 else iv.sqrt(iv.mpf(name_to_key[name][1]) / (N_iv_loc * dimG))
        c2 = ev_b(q_val + 1)
        if c1 is None or c2 is None:
            return None
        th = (iv_rat(1, q_val) - iv_rat(1, q_val + 1)) / (iv_rat(1, q_val - 1) - iv_rat(1, q_val + 1))
        return (c1 ** th) * (c2 ** (iv.mpf(1) - th))

    def exact_pair_Lq(d_R, c2_num, mult: int, q_val: int):
        if mult == 1:
            return exact_chi_Lq(d_R, c2_num, q_val)
        r_nal = key_nality.get((d_R, c2_num), 0)

        def even_pair(qe: int):
            if qe == 2:
                return iv.sqrt(iv.mpf(2))
            chi_e = exact_chi_Lq(d_R, c2_num, qe)
            k = qe // 2
            if r_nal != 0 and all((2 * m * r_nal) % N != 0 for m in range(1, k + 1)):
                return (iv.mpf(icomb(qe, k)) ** iv_rat(1, qe)) * chi_e
            return iv.mpf(2) * chi_e

        if q_val % 2 == 0:
            return even_pair(q_val)
        v_tri = iv.mpf(2) * exact_chi_Lq(d_R, c2_num, q_val)
        n1 = even_pair(q_val - 1)
        n2 = even_pair(q_val + 1)
        th = (iv_rat(1, q_val) - iv_rat(1, q_val + 1)) / (iv_rat(1, q_val - 1) - iv_rat(1, q_val + 1))
        return iv_min(v_tri, (n1 ** th) * (n2 ** (iv.mpf(1) - th)))

    w_adj = iv.mpf(N * N - 1) * iv.exp(-t_iv * iv.mpf(2 * N))
    w_lam2 = iv.mpf(N * (N - 1) // 2) * iv.exp(-t_iv * iv_rat(2 * (N + 1) * (N - 2), N))
    w_sym2 = iv.mpf(N * (N + 1) // 2) * iv.exp(-t_iv * iv_rat(2 * (N - 1) * (N + 2), N))
    deg2_exact = {2: iv.sqrt(w_adj ** 2 + iv.mpf(2) * (w_lam2 ** 2) + iv.mpf(2) * (w_sym2 ** 2))}
    wl_adj = w_adj * iv.mpf(2 * N)
    wl_lam2 = w_lam2 * iv_rat(2 * (N + 1) * (N - 2), N)
    wl_sym2 = w_sym2 * iv_rat(2 * (N - 1) * (N + 2), N)
    deg2_lap_exact = {2: iv.sqrt(wl_adj ** 2 + iv.mpf(2) * (wl_lam2 ** 2) + iv.mpf(2) * (wl_sym2 ** 2))}
    allow_q8 = ((not even_N) and N >= 9) or (even_N and N >= 18)
    for qe in ((4, 6, 8) if allow_q8 else (4, 6)):
        s0 = iv.mpf(0)
        sl = iv.mpf(0)
        for i0, i1, i2, coeff in DEG2_MOMS[qe]:
            c_iv = iv.mpf(coeff)
            s0 += c_iv * (w_adj ** i0) * (w_lam2 ** i1) * (w_sym2 ** i2)
            sl += c_iv * (wl_adj ** i0) * (wl_lam2 ** i1) * (wl_sym2 ** i2)
        deg2_exact[qe] = s0 ** iv_rat(1, qe)
        deg2_lap_exact[qe] = sl ** iv_rat(1, qe)
    for qo in ((3, 5, 7) if allow_q8 else (3, 5)):
        th = (iv_rat(1, qo) - iv_rat(1, qo + 1)) / (iv_rat(1, qo - 1) - iv_rat(1, qo + 1))
        deg2_exact[qo] = (deg2_exact[qo - 1] ** th) * (deg2_exact[qo + 1] ** (iv.mpf(1) - th))
        deg2_lap_exact[qo] = (deg2_lap_exact[qo - 1] ** th) * (deg2_lap_exact[qo + 1] ** (iv.mpf(1) - th))

    B0_F = iv.sqrt(iv.mpf(2)) * iv.mpf(N) * c_F
    L4_0_F = iv.mpf(N) * c_F * (iv.mpf(12) ** iv_rat(1, 4))
    L6_0_F = iv.mpf(N) * c_F * (iv.mpf(120) ** iv_rat(1, 6))
    A0_F = iv.mpf(2 * N * N) * c_F

    def Lr_0_F_loc(r: int):
        if r <= 2:
            return B0_F
        if r <= 4:
            return L4_0_F
        if r <= 6:
            return L6_0_F
        k = (r + 1) // 2
        if 2 * k < N:
            m2k = ifact(2 * k) // ifact(k)
            c0 = iv.mpf(N) * c_F * (iv.mpf(m2k) ** iv_rat(1, 2 * k))
        else:
            c0 = iv.mpf(2 * N) * c_F * (iv.mpf(ifact(k)) ** iv_rat(1, 2 * k))
        c2_i = (A0_F ** iv_rat(2 * k - 6, 2 * k)) * (L6_0_F ** iv_rat(6, 2 * k))
        c3 = (iv.mpf(r - 1) ** hyp_F_exp) * B0_F
        return iv_min(iv_min(c0, c2_i), c3)

    def one_plus_dF_Lq(q: int):
        if (even_N or q < N) and q in (4, 6, 8, 10, 12):
            if q == 4:
                v = iv.mpf(1) + iv.mpf(6) * (B0_F ** 2) + (L4_0_F ** 4)
            elif q == 6:
                v = iv.mpf(1) + iv.mpf(15) * (B0_F ** 2) + iv.mpf(15) * (L4_0_F ** 4) + (L6_0_F ** 6)
            elif q == 8:
                v = iv.mpf(1) + iv.mpf(28) * (B0_F ** 2) + iv.mpf(70) * (L4_0_F ** 4) + iv.mpf(28) * (L6_0_F ** 6) + (Lr_0_F_loc(8) ** 8)
            elif q == 10:
                v = iv.mpf(1) + iv.mpf(45) * (B0_F ** 2) + iv.mpf(210) * (L4_0_F ** 4) + iv.mpf(210) * (L6_0_F ** 6) + iv.mpf(45) * (Lr_0_F_loc(8) ** 8) + (Lr_0_F_loc(10) ** 10)
            else:
                v = iv.mpf(1) + iv.mpf(66) * (B0_F ** 2) + iv.mpf(495) * (L4_0_F ** 4) + iv.mpf(924) * (L6_0_F ** 6) + iv.mpf(495) * (Lr_0_F_loc(8) ** 8) + iv.mpf(66) * (Lr_0_F_loc(10) ** 10) + (Lr_0_F_loc(12) ** 12)
            return iv_min(iv.mpf(1) + Lr_0_F_loc(q), v ** iv_rat(1, q))
        return iv.mpf(1) + Lr_0_F_loc(q)

    hyper_q = {}
    for q in (3, 4, 5, 6, 7, 8, 10, 12, 14):
        q_iv = iv.mpf(q)
        s_q_hi = mp.mpf((iv.log(q_iv - iv.mpf(1)) * lich).b)
        t_sh = t_lo - s_q_hi
        use_hyp = False
        B0t_sh = B1t_sh = B2t_sh = iv.mpf(0)
        if t_sh > mp.mpf(1) / mp.mpf(25):
            t_sh_iv = iv.mpf(t_sh)
            bt = factorized_B_tail_2t_pure_iv(N, t_sh_iv, L_cut)
            if bt is not None:
                use_hyp = True
                B0t_sh, B1t_sh, B2t_sh = bt

        th2 = iv.mpf(2) / q_iv
        th_inf = iv.mpf(1) - th2
        items = []
        for d_R, c2_num, in_sub, mult, m_iv, c2, c_R, g_inf_fac in irrep_cache:
            w0_2 = iv.mpf(d_R) * c_R
            w0_inf = iv.mpf(d_R * d_R) * c_R
            wl_2 = w0_2 * c2
            wl_inf = w0_inf * c2
            w1_2 = w0_2 * iv.sqrt(c2 / dimG)
            w1_inf = w0_inf * g_inf_fac
            rname = key_to_name.get((d_R, c2_num))
            is_cand = rname is not None
            if use_hyp:
                c_R_sh = iv.exp(-t_sh_iv * c2)
                w0_sh2 = m_iv * (iv.mpf(d_R) * c_R_sh) ** 2
                w1_sh2 = w0_sh2 * (c2 / dimG)
                wl_sh2 = w0_sh2 * (c2 ** 2)
            else:
                w0_sh2 = w1_sh2 = wl_sh2 = iv.mpf(0)

            if is_cand:
                pair_fac = exact_pair_Lq(d_R, c2_num, mult, q)
                t0_r = pair_fac * w0_2
                tl_r = pair_fac * wl_2
                w1_rt = (w1_2 ** th2) * (w1_inf ** th_inf)
                w1_hy = w1_2 * iv.exp(iv.log(q_iv - iv.mpf(1)) * lich * c2)
                w1_best = iv_min(w1_rt, w1_hy)
                g_hc = hc_grad_deg2_Lq(rname, q)
                if g_hc is not None:
                    w1_best = iv_min(w1_best, w0_2 * g_hc)
                t1_r = m_iv * w1_best
            else:
                t0_r = t1_r = tl_r = None
            items.append((1 if in_sub else 0, is_cand, m_iv, w0_2, w0_inf, w1_2, w1_inf, wl_2, wl_inf, w0_sh2, w1_sh2, wl_sh2, t0_r, t1_r, tl_r, (d_R, c2_num) in low2_keys))

        deg2_indices = {idx_i for idx_i, it in enumerate(items) if it[15]}

        def assemble_optimal_norm(idx_2, idx_inf, idx_sh2, idx_top, T_sq, T_inf, T_sh_tail, only_odd: bool = False, deg2_comb=None):
            if use_hyp:
                tot_sh = mp.mpf(T_sh_tail.b)
                for it in items:
                    if (not only_odd) or it[0] == 1:
                        tot_sh += mp.mpf(it[idx_sh2].b)
                cands = []
                for idx_i, it in enumerate(items):
                    if only_odd and it[0] != 1:
                        continue
                    if it[1]:
                        cands.append((mp.mpf(it[idx_sh2].b), mp.mpf(it[idx_top].b), idx_i))
                cands.sort(reverse=True)
                in_S = set()
                cur_rest = tot_sh
                for w_sh, t_v, idx_i in cands:
                    new_rest = cur_rest - w_sh
                    if new_rest < 0:
                        new_rest = mp.mpf(0)
                    if t_v + mp.sqrt(new_rest) < mp.sqrt(cur_rest):
                        in_S.add(idx_i)
                        cur_rest = new_rest
            else:
                in_S = {idx_i for idx_i, it in enumerate(items) if it[1] and ((not only_odd) or it[0] == 1)}

            use_d2 = (not only_odd) and (deg2_comb is not None) and (q in deg2_comb) and deg2_indices.issubset(in_S)
            top_sum = iv.mpf(0)
            deg2_tri = iv.mpf(0)
            rest_sq = T_sq
            rest_inf = T_inf
            rest_hyp_sq = T_sh_tail if use_hyp else iv.mpf(0)
            full_sq = T_sq
            full_inf = T_inf
            full_hyp_sq = T_sh_tail if use_hyp else iv.mpf(0)
            for idx_i, it in enumerate(items):
                if only_odd and it[0] != 1:
                    continue
                m_iv_i = it[2]
                w2_i = it[idx_2]
                winf_i = it[idx_inf]
                full_sq += m_iv_i * (w2_i ** 2)
                full_inf += m_iv_i * winf_i
                if use_hyp:
                    full_hyp_sq += it[idx_sh2]
                if idx_i in in_S:
                    if use_d2 and idx_i in deg2_indices:
                        deg2_tri += it[idx_top]
                    else:
                        top_sum += it[idx_top]
                else:
                    rest_sq += m_iv_i * (w2_i ** 2)
                    rest_inf += m_iv_i * winf_i
                    if use_hyp:
                        rest_hyp_sq += it[idx_sh2]
            if use_d2:
                top_sum += iv_min(deg2_tri, deg2_comb[q])
            rest_best = (iv.sqrt(rest_sq) ** th2) * (rest_inf ** th_inf)
            if use_hyp:
                rest_best = iv_min(rest_best, iv.sqrt(rest_hyp_sq))
            ans = iv_min((iv.sqrt(full_sq) ** th2) * (full_inf ** th_inf), top_sum + rest_best)
            if use_hyp:
                ans = iv_min(ans, iv.sqrt(full_hyp_sq))
            return ans, full_hyp_sq

        B0_q, hyp_B0_sq = assemble_optimal_norm(3, 4, 9, 12, T_B0sq, T_A0, B0t_sh, False, deg2_exact)
        B1_q, _ = assemble_optimal_norm(5, 6, 10, 13, T_B1sq, T_A1, B1t_sh, False, None)
        Blap_q, _ = assemble_optimal_norm(7, 8, 11, 14, T_Blapsq, T_Alap, B2t_sh, False, deg2_lap_exact)
        B0o, _ = assemble_optimal_norm(3, 4, 9, 12, T_B0sq, T_A0, B0t_sh, True, None)
        B1o, _ = assemble_optimal_norm(5, 6, 10, 13, T_B1sq, T_A1, B1t_sh, True, None)
        Blo, _ = assemble_optimal_norm(7, 8, 11, 14, T_Blapsq, T_Alap, B2t_sh, True, None)

        entry = {
            "B0_rem": B0_q,
            "B1_rem": B1_q,
            "Blap_rem": Blap_q,
            "B0_odd": iv_min(B0_q, B0o),
            "B1_odd": iv_min(B1_q, B1o),
            "Blap_odd": iv_min(Blap_q, Blo),
        }
        K_tri = one_plus_dF_Lq(q) + B0_q
        Delta_tri = Lr_0_F_loc(q) + B0_q
        if use_hyp:
            cF_sh = iv.exp(-t_sh_iv * c2_F)
            K_hyp = iv.sqrt(iv.mpf(1) + iv.mpf(2 * N * N) * (cF_sh ** 2) + hyp_B0_sq)
            Delta_hyp = iv.sqrt(iv.mpf(2 * N * N) * (cF_sh ** 2) + hyp_B0_sq)
            entry["K_L2"] = iv_min(K_tri, K_hyp)
            entry["Delta_Lq"] = iv_min(Delta_tri, Delta_hyp)
        else:
            entry["K_L2"] = K_tri
            entry["Delta_Lq"] = Delta_tri
        hyper_q[q] = entry

    return {
        "N": N,
        "t_val": t_val,
        "c_F": c_F,
        "c_adj": iv.exp(-t_iv * iv.mpf(2 * N)),
        "c_sym2": iv.exp(-t_iv * iv_rat(2 * (N - 1) * (N + 2), N)),
        "c_lam2": iv.exp(-t_iv * iv_rat(2 * (N + 1) * (N - 2), N)),
        "A0_rem": A0_rem,
        "B0_rem": iv.sqrt(B0sq_rem),
        "B0sq_rem": B0sq_rem,
        "A1_rem": A1_rem,
        "B1_rem": iv.sqrt(B1sq_rem),
        "Alap_rem": Alap_rem,
        "Blap_rem": iv.sqrt(Blapsq_rem),
        "A0_odd": A0_odd,
        "B0_odd": iv.sqrt(B0sq_odd),
        "B0sq_odd": B0sq_odd,
        "A1_odd": A1_odd,
        "B1_odd": iv.sqrt(B1sq_odd),
        "Alap_odd": Alap_odd,
        "Blap_odd": iv.sqrt(Blapsq_odd),
        "T_A0": T_A0,
        "T_B0sq": T_B0sq,
        "n_audited_keys": n_audited,
        "matched_extra_irreps": matched_extras,
        "hyper_q": hyper_q,
        "is_zn_rest": (not even_N),
    }


# ==============================================================================
# 4. Zero-Float W_v16 Certifier (Z_N N-ality + Asymmetric Holder + 3-Block Gap)
# ==============================================================================

def certify_suN_ym198_iv(N: int, nm: dict, lam3_free, M_boxes: int = 24, N_m6: int = 16, N_al: int = 12):
    assert N >= 9
    dimG = iv.mpf(N * N - 1)
    lam1_free = dimG / iv.mpf(N)
    lam2_free = iv_rat(2 * (N + 1) * (N - 2), N)

    even_N = (N % 2 == 0)
    is_zn_rest = bool(nm.get("is_zn_rest", False))
    has_par = ("B0_odd" in nm) and (not is_zn_rest)
    hyper_q = nm["hyper_q"]
    t_iv = iv.mpf(nm["t_val"])
    lich_iv = iv_rat(N * N - 2, N * (N * N - 1))
    hyp_F_exp = iv_rat(N * N - 2, N * N)

    c_F = nm["c_F"]
    c_adj = nm["c_adj"]
    c_sym2 = nm["c_sym2"]
    c_lam2 = nm["c_lam2"]
    A0_rem = nm["A0_rem"]
    B0_rem = nm["B0_rem"]
    B0sq_rem = nm["B0sq_rem"]
    A1_rem = nm["A1_rem"]
    B1_rem = nm["B1_rem"]
    Alap_rem = nm["Alap_rem"]
    Blap_rem = nm["Blap_rem"]
    A0_odd = nm["A0_odd"]
    B0_odd = nm["B0_odd"]
    A1_odd = nm["A1_odd"]
    B1_odd = nm["B1_odd"]
    Alap_odd = nm["Alap_odd"]
    Blap_odd = nm["Blap_odd"]

    A0_F = iv.mpf(2 * N * N) * c_F
    B0_F = iv.sqrt(iv.mpf(2)) * iv.mpf(N) * c_F
    A1_F = iv.mpf(2 * N) * iv.sqrt(iv.mpf(N)) * c_F
    B1_F = iv.sqrt(iv.mpf(2 * N)) * c_F
    L4_0_F = iv.mpf(N) * c_F * (iv.mpf(12) ** iv_rat(1, 4))
    w4_re = (iv.mpf(12) / dimG) ** iv_rat(1, 4)
    L4_1_F = iv.mpf(N) * c_F * w4_re
    L6_1_F = (A1_F ** iv_rat(1, 3)) * (L4_1_F ** iv_rat(2, 3))

    _c_F0 = {}
    _c_F1 = {}
    _c_K = {}
    _c_D = {}
    _c_Fd = {}
    _c_gK = {}
    _c_hyp = {}

    def Lr_0_F_frac(q_frac: Fraction):
        if q_frac in _c_F0:
            return _c_F0[q_frac]
        q_iv = iv_frac(q_frac)
        if q_frac <= 0:
            v = iv.mpf(1)
        elif q_frac <= 2:
            v = B0_F
        else:
            v = ((q_iv - iv.mpf(1)) ** hyp_F_exp) * B0_F
            k_ceil = (iceil_frac(q_frac) + 1) // 2
            if 2 * k_ceil < N and k_ceil <= 6:
                m_2k = ifact(2 * k_ceil) // ifact(k_ceil)
                v = iv_min(v, iv.mpf(N) * c_F * (iv.mpf(m_2k) ** iv_rat(1, 2 * k_ceil)))
            elif q_frac <= 4:
                v = iv_min(v, L4_0_F)
            elif q_frac <= 6:
                v = iv_min(v, iv.mpf(N) * c_F * (iv.mpf(120) ** iv_rat(1, 6)))
            else:
                v = iv_min(v, iv.mpf(2 * N) * c_F * (iv.mpf(ifact(k_ceil)) ** iv_rat(1, 2 * k_ceil)))
            for k1 in range(1, 6):
                k2 = k1 + 1
                if Fraction(2 * k1) <= q_frac <= Fraction(2 * k2) and 2 * k2 < N:
                    m1 = ifact(2 * k1) // ifact(k1)
                    m2 = ifact(2 * k2) // ifact(k2)
                    n1 = iv.mpf(N) * c_F * (iv.mpf(m1) ** iv_rat(1, 2 * k1))
                    n2 = iv.mpf(N) * c_F * (iv.mpf(m2) ** iv_rat(1, 2 * k2))
                    th = (iv.mpf(1) / q_iv - iv_rat(1, 2 * k2)) / (iv_rat(1, 2 * k1) - iv_rat(1, 2 * k2))
                    v = iv_min(v, (n1 ** th) * (n2 ** (iv.mpf(1) - th)))
            if q_frac > 4:
                v = iv_min(v, (A0_F ** (iv.mpf(1) - iv.mpf(4) / q_iv)) * (L4_0_F ** (iv.mpf(4) / q_iv)))
        _c_F0[q_frac] = v
        return v

    def Lr_0_F(r: int):
        return Lr_0_F_frac(Fraction(r))

    _hc_pts = [(2, iv.mpf(1))]
    _N_iv_hc = iv.mpf(N)
    for _ke in range(2, min(9, N)):
        _p_fall = iv.mpf(1)
        for _j in range(1, _ke):
            _p_fall *= iv.mpf(1) - iv.mpf(_j) / _N_iv_hc
        if _ke == 2 and N >= 5:
            _nk = iv.mpf(3) ** iv_rat(1, 4)
        elif 2 * _ke < N:
            _dfac = ifact(2 * _ke) // ((2 ** _ke) * ifact(_ke))
            _nk = (iv.mpf(_dfac) / _p_fall) ** iv_rat(1, 2 * _ke)
        else:
            _nk = iv.sqrt(iv.mpf(2)) * ((iv.mpf(ifact(_ke)) / _p_fall) ** iv_rat(1, 2 * _ke))
        _hc_pts.append((2 * _ke, _nk))

    def _hc_trUA_norm_frac(q_frac: Fraction):
        q_iv = iv_frac(q_frac)
        if q_frac <= 2:
            return iv.mpf(1)
        v = (q_iv - iv.mpf(1)) ** hyp_F_exp
        for p_hi, n_hi in _hc_pts:
            if Fraction(p_hi) >= q_frac:
                v = iv_min(v, n_hi)
        for idx_p in range(len(_hc_pts) - 1):
            p1, n1 = _hc_pts[idx_p]
            p2, n2 = _hc_pts[idx_p + 1]
            if Fraction(p1) <= q_frac <= Fraction(p2):
                th = (iv.mpf(1) / q_iv - iv_rat(1, p2)) / (iv_rat(1, p1) - iv_rat(1, p2))
                v = iv_min(v, (n1 ** th) * (n2 ** (iv.mpf(1) - th)))
        return v

    def Lr_1_F_frac(q_frac: Fraction):
        if q_frac in _c_F1:
            return _c_F1[q_frac]
        q_iv = iv_frac(q_frac)
        if q_frac <= 2:
            v = B1_F
        else:
            v = B1_F * _hc_trUA_norm_frac(q_frac)
            if q_frac <= 4:
                v = iv_min(v, L4_1_F)
            else:
                v = iv_min(v, (A1_F ** (iv.mpf(1) - iv.mpf(4) / q_iv)) * (L4_1_F ** (iv.mpf(4) / q_iv)))
        _c_F1[q_frac] = v
        return v

    def Lr_1_F(r: int):
        return Lr_1_F_frac(Fraction(r))

    def Lr_F_dual_frac(q_frac: Fraction):
        if q_frac in _c_Fd:
            return _c_Fd[q_frac]
        v = c_F if q_frac <= 2 else (c_F * _hc_trUA_norm_frac(q_frac))
        _c_Fd[q_frac] = v
        return v

    def Lr_F_dual(q: int):
        return Lr_F_dual_frac(Fraction(q))

    def Lr_hyper_frac(q_frac: Fraction, kind: str, B_def, A_def):
        key = (q_frac, kind)
        if key in _c_hyp:
            return _c_hyp[key]
        if q_frac <= 0:
            v = iv.mpf(1)
        elif q_frac <= 2:
            v = B_def
        else:
            q_iv = iv_frac(q_frac)
            v = (A_def ** (iv.mpf(1) - iv.mpf(2) / q_iv)) * (B_def ** (iv.mpf(2) / q_iv))
            pts = [(2, B_def)] + [(qh, hyper_q[qh][kind]) for qh in sorted(hyper_q.keys()) if kind in hyper_q[qh]]
            for p_hi, n_hi in pts:
                if Fraction(p_hi) >= q_frac:
                    v = iv_min(v, n_hi)
            for idx_p in range(len(pts) - 1):
                p1, n1 = pts[idx_p]
                p2, n2 = pts[idx_p + 1]
                if Fraction(p1) <= q_frac <= Fraction(p2):
                    th = (iv.mpf(1) / q_iv - iv_rat(1, p2)) / (iv_rat(1, p1) - iv_rat(1, p2))
                    v = iv_min(v, (n1 ** th) * (n2 ** (iv.mpf(1) - th)))
            if Fraction(2) < q_frac < Fraction(4) and 4 in hyper_q and kind in hyper_q[4]:
                n4 = hyper_q[4][kind]
                th = (iv.mpf(1) / q_iv - iv_rat(1, 4)) / iv_rat(1, 4)
                v = iv_min(v, (B_def ** th) * (n4 ** (iv.mpf(1) - th)))
        _c_hyp[key] = v
        return v

    def Lr_hyper(q: int, kind: str, B_def, A_def):
        return Lr_hyper_frac(Fraction(q), kind, B_def, A_def)

    K_inf = iv.mpf(1) + A0_F + A0_rem
    K_2 = iv.sqrt(iv.mpf(1) + B0_F ** 2 + B0sq_rem)

    def Lr_K(q: int):
        if q in _c_K:
            return _c_K[q]
        if q <= 2:
            v = K_2
        else:
            c_int = (K_inf ** iv_rat(q - 2, q)) * (K_2 ** iv_rat(2, q))
            q_avail = [qh for qh in hyper_q if qh >= q and "K_L2" in hyper_q[qh]]
            v = iv_min(c_int, hyper_q[min(q_avail)]["K_L2"]) if q_avail else c_int
        _c_K[q] = v
        return v

    def Lr_Delta(q: int):
        if q in _c_D:
            return _c_D[q]
        if q <= 2:
            v = iv.sqrt(B0_F ** 2 + B0sq_rem)
        else:
            d1 = Lr_0_F(q) + Lr_hyper(q, "B0_rem", B0_rem, A0_rem)
            q_avail = [qh for qh in hyper_q if qh >= q and "Delta_Lq" in hyper_q[qh]]
            v = iv_min(d1, hyper_q[min(q_avail)]["Delta_Lq"]) if q_avail else d1
        _c_D[q] = v
        return v

    def Lr_gradK(q: int):
        if q in _c_gK:
            return _c_gK[q]
        v = Lr_1_F(q) + Lr_hyper(q, "B1_rem", B1_rem, A1_rem)
        _c_gK[q] = v
        return v

    # One-sided Z_bg_nonexp_lo
    V2 = B0_F ** 2 + B0sq_rem
    z2_fac = iv_rat(1, 2) if even_N else iv.mpf(1)
    diam_sq = iv_rat(N, 2) * (iv.pi ** 2) if even_N else iv_rat(N * N - 1, 2 * N) * (iv.pi ** 2)
    M_H = (iv.mpf(N) * diam_sq) / (iv.mpf(2) * (iv.exp(iv.mpf(N) * t_iv / iv.mpf(2)) - iv.mpf(1)))
    best_Z = mp.mpf(0)
    for a_pct in (5, 10, 15, 20, 25, 30, 40):
        a = iv_rat(a_pct, 100)
        om_a = iv.mpf(1) - a
        c_a = (a - iv.mpf(1) - iv.log(a)) / (om_a ** 2)
        best_mu = V2 / (om_a ** 2)
        for q in (4, 6, 8, 10, 12):
            best_mu = iv_min(best_mu, (Lr_Delta(q) / om_a) ** q)
        for th_pct in (60, 70, 75, 80):
            th = iv_rat(th_pct, 100)
            t1 = z2_fac * (B0_F / (th * om_a)) ** 2
            for q1 in (4, 6, 8, 10, 12):
                t1 = iv_min(t1, z2_fac * (Lr_0_F(q1) / (th * om_a)) ** q1)
            t2 = (B0_rem / ((iv.mpf(1) - th) * om_a)) ** 2
            for q2 in (4, 6, 8, 10, 12):
                t2 = iv_min(t2, (Lr_hyper(q2, "B0_rem", B0_rem, A0_rem) / ((iv.mpf(1) - th) * om_a)) ** q2)
            best_mu = iv_min(best_mu, t1 + t2)
        pen = M_H + iv.log(a)
        E_h = -c_a * V2 - iv.mpf([mp.mpf(0), max(mp.mpf(0), mp.mpf(pen.b))]) * best_mu
        Z_h = mp.exp(mp.mpf(7) * mp.mpf(E_h.a))
        if Z_h > best_Z:
            best_Z = Z_h
        if mp.mpf((iv.mpf(7) * best_mu).b) < mp.mpf(49) / mp.mpf(50):
            mu_G = iv.mpf(1) - iv.mpf(7) * best_mu
            lin_pen = iv.sqrt(iv.mpf(6) * best_mu) * iv.sqrt(V2)
            for p in (4, 6, 8, 10, 12):
                lin_pen = iv_min(lin_pen, ((iv.mpf(6) * best_mu) ** iv_rat(p - 1, p)) * Lr_Delta(p))
            E_c = (-c_a * V2 - lin_pen) / mu_G
            Z_c = mp.mpf(mu_G.a) * mp.exp(mp.mpf(7) * mp.mpf(E_c.a))
            if Z_c > best_Z:
                best_Z = Z_c
    Z_bg_nonexp_lo = iv.mpf([best_Z, best_Z])

    _asym_q_grid = [
        Fraction(2), Fraction(9, 4), Fraction(5, 2), Fraction(3),
        Fraction(7, 2), Fraction(4), Fraction(9, 2), Fraction(5),
        Fraction(11, 2), Fraction(6), Fraction(13, 2), Fraction(7),
        Fraction(15, 2), Fraction(8), Fraction(9), Fraction(10), Fraction(12),
    ]

    def dual_F_single(f_cnt: int, s_odd: int, s_even: int, f0_kind=None, f0_L2=None, f0_inf=None):
        s_tot = s_odd + s_even
        has_f0_rem = (f0_kind is not None and f0_kind != "F1")
        has_f0_F1 = (f0_kind == "F1")
        n_rem_all = s_tot + (1 if has_f0_rem else 0)
        n_F_all = f_cnt + (1 if has_f0_F1 else 0)

        def g_f0(qf):
            return Lr_1_F_frac(qf) if has_f0_F1 else Lr_hyper_frac(qf, f0_kind, f0_L2, f0_inf)

        def g_odd(qf):
            return Lr_hyper_frac(qf, "B0_odd", B0_odd, A0_odd)

        def g_rem(qf):
            return Lr_hyper_frac(qf, "B0_rem", B0_rem, A0_rem)

        best = None
        for q0 in (Fraction(3), Fraction(4), Fraction(6), Fraction(8), Fraction(10), Fraction(12), Fraction(16)):
            rem0 = Fraction(1) - Fraction(1) / q0
            f_du = Lr_F_dual_frac(q0)
            if n_rem_all == 0:
                if n_F_all == 0:
                    continue
                qF = max(Fraction(2), Fraction(n_F_all) / rem0)
                cand = f_du * (g_f0(qF) if has_f0_F1 else iv.mpf(1)) * (Lr_0_F_frac(qF) ** f_cnt)
                best = cand if best is None else iv_min(best, cand)
            elif n_F_all == 0:
                qR = max(Fraction(2), Fraction(n_rem_all) / rem0)
                if qR <= 14:
                    cand = f_du * (g_f0(qR) if has_f0_rem else iv.mpf(1)) * (g_odd(qR) ** s_odd) * (g_rem(qR) ** s_even)
                    best = cand if best is None else iv_min(best, cand)
            else:
                for qR in _asym_q_grid:
                    rem_after_R = rem0 - Fraction(n_rem_all) / qR
                    if rem_after_R <= 0:
                        continue
                    qF = max(Fraction(2), Fraction(n_F_all) / rem_after_R)
                    if qF > 24:
                        continue
                    cand = (
                        f_du
                        * (g_f0(qF if has_f0_F1 else qR) if f0_kind else iv.mpf(1))
                        * (Lr_0_F_frac(qF) ** f_cnt)
                        * (g_odd(qR) ** s_odd)
                        * (g_rem(qR) ** s_even)
                    )
                    best = cand if best is None else iv_min(best, cand)
        return best

    def dual_F_parity(f_cnt: int, s_cnt: int, need_odd_s: bool, f0_kind=None, f0_L2=None, f0_inf=None):
        raw = dual_F_single(f_cnt, 0, s_cnt, f0_kind=f0_kind, f0_L2=f0_L2, f0_inf=f0_inf)
        if need_odd_s and s_cnt >= 1:
            if has_par:
                tot = iv.mpf(0)
                for k in range(1, s_cnt + 1, 2):
                    v = dual_F_single(f_cnt, k, s_cnt - k, f0_kind=f0_kind, f0_L2=f0_L2, f0_inf=f0_inf)
                    if v is None:
                        return raw
                    tot += iv.mpf(icomb(s_cnt, k)) * v
                return iv_min(tot, raw) if raw is not None else tot
            if is_zn_rest:
                k_F_tot = f_cnt + 1 + (1 if f0_kind == "F1" else 0)
                if (k_F_tot % 2 == 1) and (k_F_tot + 2 * s_cnt < N):
                    tot = iv.mpf(0)
                    for m in range(1, s_cnt + 1):
                        v = dual_F_single(f_cnt, m, s_cnt - m, f0_kind=f0_kind, f0_L2=f0_L2, f0_inf=f0_inf)
                        if v is None:
                            return raw
                        tot += iv.mpf(icomb(s_cnt, m)) * v
                    return iv_min(tot, raw) if raw is not None else tot
        return raw

    def int_prod_bound_single(f0_kind: str, B_f0, A_f0, f_cnt: int, s_odd: int, s_even: int, L4_f0=None):
        s_tot = s_odd + s_even
        if f_cnt == 0 and s_tot == 0:
            return iv.mpf(0)

        def get_f0_Lq(q):
            if f0_kind == "F0":
                return Lr_0_F(q)
            if f0_kind == "F1":
                return Lr_1_F(q)
            return Lr_hyper(q, f0_kind, B_f0, A_f0)

        def get_odd_Lq(q):
            return Lr_hyper(q, "B0_odd", B0_odd, A0_odd)

        def get_rem_Lq(q):
            return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

        tot_deg = 1 + f_cnt + s_tot
        rem_deg = f_cnt + s_tot
        cands = [
            get_f0_Lq(tot_deg) * (Lr_0_F(tot_deg) ** f_cnt) * (get_odd_Lq(tot_deg) ** s_odd) * (get_rem_Lq(tot_deg) ** s_even),
            B_f0 * (Lr_0_F(2 * rem_deg) ** f_cnt) * (get_odd_Lq(2 * rem_deg) ** s_odd) * (get_rem_Lq(2 * rem_deg) ** s_even),
        ]
        if s_odd >= 1:
            cands.append(B_f0 * B0_odd * (A0_odd ** (s_odd - 1)) * (A0_rem ** s_even) * (A0_F ** f_cnt))
            if f_cnt >= 1 and s_odd == 1 and s_even == 0:
                cands.append(get_f0_Lq(2 * (f_cnt + 1)) * (Lr_0_F(2 * (f_cnt + 1)) ** f_cnt) * B0_odd)
        if s_even >= 1:
            cands.append(B_f0 * B0_rem * (A0_odd ** s_odd) * (A0_rem ** (s_even - 1)) * (A0_F ** f_cnt))
        if L4_f0 is not None and s_tot == 0 and f_cnt >= 2:
            cands.append(L4_f0 * L4_0_F * (Lr_0_F(2 * (f_cnt - 1)) ** (f_cnt - 1)))

        is_f0_F = f0_kind in ("F0", "F1")
        n_F_tot = f_cnt + (1 if is_f0_F else 0)
        n_R_tot = s_tot + (0 if is_f0_F else 1)
        if n_F_tot >= 1 and n_R_tot >= 1:
            def get_f0_fr(qf):
                if f0_kind == "F0":
                    return Lr_0_F_frac(qf)
                if f0_kind == "F1":
                    return Lr_1_F_frac(qf)
                return Lr_hyper_frac(qf, f0_kind, B_f0, A_f0)

            for qR in _asym_q_grid:
                rem_F = Fraction(1) - Fraction(n_R_tot) / qR
                if rem_F <= 0:
                    continue
                qF = max(Fraction(2), Fraction(n_F_tot) / rem_F)
                if qF > 24:
                    continue
                cands.append(
                    get_f0_fr(qF if is_f0_F else qR)
                    * (Lr_0_F_frac(qF) ** f_cnt)
                    * (Lr_hyper_frac(qR, "B0_odd", B0_odd, A0_odd) ** s_odd)
                    * (Lr_hyper_frac(qR, "B0_rem", B0_rem, A0_rem) ** s_even)
                )
        res = cands[0]
        for c in cands[1:]:
            res = iv_min(res, c)
        return res

    def int_prod_parity_bound(f0_kind: str, B_f0, A_f0, f_cnt: int, s_cnt: int, need_odd_s: bool, L4_f0=None):
        raw = int_prod_bound_single(f0_kind, B_f0, A_f0, f_cnt, 0, s_cnt, L4_f0=L4_f0)
        if need_odd_s and s_cnt >= 1:
            if has_par:
                tot = iv.mpf(0)
                for k in range(1, s_cnt + 1, 2):
                    tot += iv.mpf(icomb(s_cnt, k)) * int_prod_bound_single(f0_kind, B_f0, A_f0, f_cnt, k, s_cnt - k, L4_f0=L4_f0)
                return iv_min(tot, raw)
            if is_zn_rest:
                k_F_tot = (f_cnt + 1) if f0_kind in ("F0", "F1") else f_cnt
                if (k_F_tot % 2 == 1) and (k_F_tot + 2 * s_cnt < N):
                    tot = iv.mpf(0)
                    for m in range(1, s_cnt + 1):
                        tot += iv.mpf(icomb(s_cnt, m)) * int_prod_bound_single(f0_kind, B_f0, A_f0, f_cnt, m, s_cnt - m, L4_f0=L4_f0)
                    return iv_min(tot, raw)
        return raw

    # Exact Schur-projector r=3
    d_adj = N * N - 1
    d_sym = N * (N + 1) // 2
    d_lam = N * (N - 1) // 2
    schur_couplings = [
        (2, d_adj, iv.mpf(2 * N), iv.sqrt(iv.mpf(2)), c_adj),
        (2, d_sym, iv_rat(2 * (N - 1) * (N + 2), N), iv.sqrt(iv_rat(4 * (N - 1), N)), c_sym2),
        (2, d_lam, iv_rat(2 * (N + 1) * (N - 2), N), iv.sqrt(iv_rat(2 * (N - 2), N)), c_lam2),
    ]
    r3_FF_rem_1 = iv.mpf(0)
    r3_FF_rem_1_L2u = iv.mpf(0)
    r3_FF_rem_1_dF = iv.mpf(0)
    r3_FF_rem_1_dR = iv.mpf(0)
    r3_FF_rem_1_lapR = iv.mpf(0)
    r3_dF_L2u = iv.mpf(0)
    r3_dR_L2u = iv.mpf(0)
    for mult, d_R, c2_R, op_R, c_R in schur_couplings:
        w_R = iv.mpf(mult) * ((iv.mpf(N) * c_F) ** 2) * iv.mpf(d_R) * c_R
        r3_FF_rem_1 += w_R
        r3_FF_rem_1_L2u += w_R / iv.sqrt(iv.mpf(d_R))
        r3_FF_rem_1_dF += w_R * iv_min(iv.sqrt(iv_rat(N - 1, N)), iv.sqrt(iv_rat(N, d_R)))
        r3_FF_rem_1_dR += w_R * iv_min(op_R, iv.sqrt(c2_R))
        r3_FF_rem_1_lapR += w_R * c2_R
        r3_dF_L2u += (w_R / iv.sqrt(iv.mpf(d_R))) * iv.sqrt(iv_rat(N - 1, N))
        r3_dR_L2u += w_R * iv_min(op_R / iv.sqrt(iv.mpf(d_R)), iv.sqrt(c2_R / (iv.mpf(d_R) * dimG)))

    def nonexp_tel2_bound(kind: str, B_f0, A_f0):
        tot = iv.mpf(7) * B_f0 * B0_rem
        for k in range(2, 8):
            mK = 7 - k
            cnt = k - 1
            p_eq = 3 + mK
            best = Lr_hyper(p_eq, kind, B_f0, A_f0) * (Lr_Delta(p_eq) ** 2) * (Lr_K(p_eq) ** mK)
            for p0 in (2, 3, 4, 6, 8, 10):
                for pK in (4, 6, 8, 10, 12, 14):
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, iceil_frac(Fraction(2) / rem_e))
                    if p1 <= 14:
                        best = iv_min(best, Lr_hyper(p0, kind, B_f0, A_f0) * (Lr_Delta(p1) ** 2) * (Lr_K(pK) ** mK))
            tot += iv.mpf(cnt) * best
        return tot

    def nonexp_tel3_bound(kind: str, B_f0, A_f0, r3_FF_val, odd_kind: str, B_odd, A_odd):
        tot = iv.mpf(7) * B_f0 * B0_rem
        if has_par or (is_zn_rest and N >= 6):
            extra = int_prod_bound_single(odd_kind, B_odd, A_odd, 1, 1, 0) if is_zn_rest else iv.mpf(0)
            t_fr = int_prod_bound_single(odd_kind, B_odd, A_odd, 1, 0, 1) + int_prod_bound_single(kind, B_f0, A_f0, 1, 1, 0) + extra
            t_fr = iv_min(t_fr, int_prod_bound_single(kind, B_f0, A_f0, 1, 0, 1))
        else:
            t_fr = int_prod_bound_single(kind, B_f0, A_f0, 1, 0, 1)
        t_rr = int_prod_bound_single(kind, B_f0, A_f0, 0, 0, 2)
        tot += iv.mpf(21) * r3_FF_val + iv.mpf(42) * t_fr + iv.mpf(21) * t_rr
        for k in range(3, 8):
            mK = 7 - k
            cnt = icomb(k - 1, 2)
            p_eq = 4 + mK
            best = Lr_hyper(p_eq, kind, B_f0, A_f0) * (Lr_Delta(p_eq) ** 3) * (Lr_K(p_eq) ** mK)
            for p0 in (2, 3, 4, 5, 6, 8):
                for pK in (4, 6, 8, 10, 12, 14):
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, iceil_frac(Fraction(3) / rem_e))
                    if p1 <= 14:
                        best = iv_min(best, Lr_hyper(p0, kind, B_f0, A_f0) * (Lr_Delta(p1) ** 3) * (Lr_K(pK) ** mK))
            tot += iv.mpf(cnt) * best
        return tot

    # 1. Z_bg_rest
    Z_bg_rest = (iv.mpf(420) * (iv.mpf(N) ** 4) * (c_F ** 4)) / dimG + iv.mpf(105) * r3_FF_rem_1
    for r in range(3, 8):
        if r in (3, 4):
            continue
        if (even_N or r < N) and (r % 2 == 1):
            continue
        Z_bg_rest += iv.mpf(icomb(7, r)) * (Lr_0_F(r) ** r)
    for r in range(3, 8):
        for s in range(1, r + 1):
            if r == 3 and s == 1:
                continue
            fc = r - s
            cnt = icomb(7, r) * icomb(r, s)
            if has_par and (fc % 2 == 1):
                term = iv.mpf(0)
                for k in range(1, s + 1, 2):
                    term += iv.mpf(icomb(s, k)) * int_prod_bound_single("B0_odd", B0_odd, A0_odd, fc, k - 1, s - k)
                term = iv_min(term, int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s - 1))
            elif is_zn_rest and (fc % 2 == 1) and (fc + 2 * s < N):
                term = iv.mpf(0)
                for m in range(1, s + 1):
                    term += iv.mpf(icomb(s, m)) * int_prod_bound_single("B0_odd", B0_odd, A0_odd, fc, m - 1, s - m)
                term = iv_min(term, int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s - 1))
            else:
                term = int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s - 1)
            Z_bg_rest += iv.mpf(cnt) * term
    Z_bg_rem2_lo = -iv_rat(7, 2) * B0sq_rem
    Z_bg_rem2_hi = iv.mpf(21) * B0sq_rem
    Z_bg_nonexp_hi = Lr_K(7) ** 7

    def Z_bg_4_DT_lo_iv(m2_lo: mp.mpf, m2_hi: mp.mpf):
        u_star = mp.mpf(182) / mp.mpf(11)

        def f_q(u):
            return iv_rat(11, 84) * ((iv.mpf(u) - iv.mpf(7)) ** 2) - (iv.mpf(5) * iv.mpf(u) + iv.mpf(7)) / iv.mpf(2)

        vals = [f_q(m2_lo), f_q(m2_hi)]
        if m2_lo <= u_star <= m2_hi:
            vals.append(f_q(u_star))
        return (iv.mpf(4) * (iv.mpf(N) ** 6) * (c_F ** 4) / dimG) * iv.mpf(min(mp.mpf(v.a) for v in vals))

    def Z_bg_4_DT_hi_iv(m2_lo: mp.mpf, m2_hi: mp.mpf):
        u_max_dev = max(abs(m2_lo - mp.mpf(7)), abs(m2_hi - mp.mpf(7)))
        return (iv.mpf(4) * (iv.mpf(N) ** 6) * (c_F ** 4) / dimG) * iv_min(iv.mpf(105), (iv.mpf(u_max_dev) ** 2) / iv.mpf(8) + iv_rat(21, 2))

    # 2. Z1F_rest_L2
    Z1F_rest_L2_exp = iv.mpf(42) * r3_FF_rem_1_L2u
    for ro in range(4, 8):
        if (even_N or (ro + 1) < N) and (ro % 2 == 0):
            continue
        cnt = icomb(7, ro)
        t_v4 = iv_min(Lr_0_F(ro + 1) ** (ro + 1), c_F * (Lr_0_F(2 * ro) ** ro))
        t_du = dual_F_single(ro, 0, 0)
        Z1F_rest_L2_exp += iv.mpf(cnt) * (iv_min(t_v4, t_du) if t_du is not None else t_v4)
    for ro in range(2, 8):
        for s in range(1, ro + 1):
            if ro == 2 and s == 1:
                continue
            fc = ro - s
            cnt = icomb(7, ro) * icomb(ro, s)
            need_odd = ((fc + 1) % 2 == 1)
            t_inf = int_prod_parity_bound("F0", B0_F, A0_F, fc, s, need_odd, L4_f0=L4_0_F)
            t_du = dual_F_parity(fc, s, need_odd)
            Z1F_rest_L2_exp += iv.mpf(cnt) * (iv_min(t_inf, t_du) if t_du is not None else t_inf)

    Z1F_rest_L2_tel4 = iv.mpf(42) * r3_FF_rem_1_L2u
    for ro, s in ((2, 2), (3, 1), (3, 2), (3, 3)):
        fc = ro - s
        cnt = icomb(7, ro) * icomb(ro, s)
        need_odd = ((fc + 1) % 2 == 1)
        t_inf = int_prod_parity_bound("F0", B0_F, A0_F, fc, s, need_odd, L4_f0=L4_0_F)
        t_du = dual_F_parity(fc, s, need_odd)
        Z1F_rest_L2_tel4 += iv.mpf(cnt) * (iv_min(t_inf, t_du) if t_du is not None else t_inf)
    for r in range(4, 8):
        mK = 7 - r
        cnt = icomb(r - 1, 3)
        best = None
        for p0 in (2, 3, 4, 5, 6, 8, 10, 12):
            for pK in (4, 6, 8, 10, 12, 14):
                rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                if rem_e <= 0:
                    continue
                p1 = max(2, iceil_frac(Fraction(4) / rem_e))
                if p1 <= 14:
                    cand = Lr_F_dual(p0) * (Lr_Delta(p1) ** 4) * (Lr_K(pK) ** mK)
                    best = cand if best is None else iv_min(best, cand)
        if best is not None:
            Z1F_rest_L2_tel4 += iv.mpf(cnt) * best
        else:
            Z1F_rest_L2_tel4 = Z1F_rest_L2_exp
            break
    Z1F_rest_L2 = iv_min(Z1F_rest_L2_exp, Z1F_rest_L2_tel4)
    BF_rest_HS_no4 = iv.sqrt(iv_rat(N, 2)) * Z1F_rest_L2

    # 3. Z1rem
    Z1rem_inf_sum = iv.mpf(7) * B0sq_rem + iv.mpf(21) * r3_FF_rem_1
    Z1rem_grad_sum = iv.mpf(7) * B1_rem * B0_rem + iv.mpf(21) * r3_FF_rem_1_dR
    Z1rem_lap_sum = iv.mpf(7) * Blap_rem * B0_rem + iv.mpf(21) * r3_FF_rem_1_lapR
    for ro in range(2, 8):
        for s in range(0, ro + 1):
            if ro == 2 and s == 0:
                continue
            fc = ro - s
            cnt = icomb(7, ro) * icomb(ro, s)
            if has_par and (fc % 2 == 1):
                t0 = int_prod_bound_single("B0_odd", B0_odd, A0_odd, fc, 0, s)
                t1 = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s)
                tl = int_prod_bound_single("Blap_odd", Blap_odd, Alap_odd, fc, 0, s)
                if s >= 1:
                    t0 += int_prod_parity_bound("B0_rem", B0_rem, A0_rem, fc, s, True)
                    t1 += int_prod_parity_bound("B1_rem", B1_rem, A1_rem, fc, s, True)
                    tl += int_prod_parity_bound("Blap_rem", Blap_rem, Alap_rem, fc, s, True)
                Z1rem_inf_sum += iv.mpf(cnt) * iv_min(t0, int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s))
                Z1rem_grad_sum += iv.mpf(cnt) * iv_min(t1, int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s))
                Z1rem_lap_sum += iv.mpf(cnt) * iv_min(tl, int_prod_bound_single("Blap_rem", Blap_rem, Alap_rem, fc, 0, s))
            elif is_zn_rest and (fc % 2 == 1) and (fc + 2 * (s + 1) < N):
                t0 = int_prod_bound_single("B0_odd", B0_odd, A0_odd, fc, 0, s)
                t1 = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s)
                tl = int_prod_bound_single("Blap_odd", Blap_odd, Alap_odd, fc, 0, s)
                for m in range(1, s + 1):
                    cm = iv.mpf(icomb(s, m))
                    t0 += cm * (int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, m, s - m) + int_prod_bound_single("B0_odd", B0_odd, A0_odd, fc, m, s - m))
                    t1 += cm * (int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, m, s - m) + int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, m, s - m))
                    tl += cm * (int_prod_bound_single("Blap_rem", Blap_rem, Alap_rem, fc, m, s - m) + int_prod_bound_single("Blap_odd", Blap_odd, Alap_odd, fc, m, s - m))
                Z1rem_inf_sum += iv.mpf(cnt) * iv_min(t0, int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s))
                Z1rem_grad_sum += iv.mpf(cnt) * iv_min(t1, int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s))
                Z1rem_lap_sum += iv.mpf(cnt) * iv_min(tl, int_prod_bound_single("Blap_rem", Blap_rem, Alap_rem, fc, 0, s))
            else:
                Z1rem_inf_sum += iv.mpf(cnt) * int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s)
                Z1rem_grad_sum += iv.mpf(cnt) * int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s)
                Z1rem_lap_sum += iv.mpf(cnt) * int_prod_bound_single("Blap_rem", Blap_rem, Alap_rem, fc, 0, s)

    Z1rem_inf = iv_min(
        iv_min(Z1rem_inf_sum, nonexp_tel2_bound("B0_rem", B0_rem, A0_rem)),
        nonexp_tel3_bound("B0_rem", B0_rem, A0_rem, r3_FF_rem_1, "B0_odd", B0_odd, A0_odd),
    )
    Z1rem_grad_base = iv_min(
        iv_min(Z1rem_grad_sum, nonexp_tel2_bound("B1_rem", B1_rem, A1_rem)),
        nonexp_tel3_bound("B1_rem", B1_rem, A1_rem, r3_FF_rem_1_dR, "B1_odd", B1_odd, A1_odd),
    )
    Z1rem_grad_full_inf = iv.sqrt(dimG) * Z1rem_grad_base
    Z1rem_lap_inf = iv_min(
        iv_min(Z1rem_lap_sum, nonexp_tel2_bound("Blap_rem", Blap_rem, Alap_rem)),
        nonexp_tel3_bound("Blap_rem", Blap_rem, Alap_rem, r3_FF_rem_1_lapR, "Blap_odd", Blap_odd, Alap_odd),
    )

    _c_rd = {}
    _c_b1d = {}

    def Lr_rem_dual(q: int):
        if q in _c_rd:
            return _c_rd[q]
        tq = t_iv if q <= 2 else (t_iv - iv.log(iv.mpf(q - 1)) * lich_iv)
        v = iv_min(Lr_hyper(q, "B0_rem", B0_rem, A0_rem), iv.exp(-tq * lam2_free)) if mp.mpf(tq.a) > 0 else Lr_hyper(q, "B0_rem", B0_rem, A0_rem)
        _c_rd[q] = v
        return v

    c2_adj_iv = iv.mpf(2 * N)
    op_adj_iv = iv.sqrt(iv.mpf(2))
    c2_sym_iv = iv_rat(2 * (N - 1) * (N + 2), N)
    op_sym_iv = iv.sqrt(iv_rat(4 * (N - 1), N))
    c2_lam_iv = iv_rat(2 * (N + 1) * (N - 2), N)
    op_lam_iv = iv.sqrt(iv_rat(2 * (N - 2), N))

    def Lr_B1rem_dual(q: int):
        if q in _c_b1d:
            return _c_b1d[q]
        tq = t_iv if q <= 2 else (t_iv - iv.log(iv.mpf(q - 1)) * lich_iv)
        if mp.mpf(tq.a) <= 0:
            v = Lr_hyper(q, "B1_rem", B1_rem, A1_rem)
        else:
            b_adj = op_adj_iv * iv.exp(-tq * c2_adj_iv)
            b_sym = op_sym_iv * iv.exp(-tq * c2_sym_iv)
            b_lam = op_lam_iv * iv.exp(-tq * c2_lam_iv)
            x_star = iv.mpf(max(mp.mpf(lam3_free.a), mp.mpf(1) / (mp.mpf(2) * mp.mpf(tq.a))))
            b_hi = iv.sqrt(x_star) * iv.exp(-tq * x_star)
            sup_hi = max(mp.mpf(b_adj.b), mp.mpf(b_sym.b), mp.mpf(b_lam.b), mp.mpf(b_hi.b))
            v = iv_min(Lr_hyper(q, "B1_rem", B1_rem, A1_rem), iv.mpf([mp.mpf(0), sup_hi]))
        _c_b1d[q] = v
        return v

    def dual_rem_tel2(f_dual_fn):
        tot = iv.mpf(7) * f_dual_fn(2) * B0_rem
        for k in range(2, 8):
            mK = 7 - k
            cnt = k - 1
            p_eq = 3 + mK
            best = f_dual_fn(p_eq) * (Lr_Delta(p_eq) ** 2) * (Lr_K(p_eq) ** mK)
            for p0 in (2, 3, 4, 6, 8):
                for pK in (4, 6, 8, 10, 12, 14):
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, iceil_frac(Fraction(2) / rem_e))
                    if p1 <= 14:
                        best = iv_min(best, f_dual_fn(p0) * (Lr_Delta(p1) ** 2) * (Lr_K(pK) ** mK))
            tot += iv.mpf(cnt) * best
        return tot

    def dual_rem_tel3(f_dual_fn, r3_val):
        tot = iv.mpf(7) * f_dual_fn(2) * B0_rem
        best_fr = f_dual_fn(2) * Lr_0_F(4) * Lr_hyper(4, "B0_rem", B0_rem, A0_rem)
        best_rr = f_dual_fn(2) * (Lr_hyper(4, "B0_rem", B0_rem, A0_rem) ** 2)
        for p0 in (3, 4, 6):
            rem_e = Fraction(1) - Fraction(1, p0)
            p1 = max(2, iceil_frac(Fraction(2) / rem_e))
            best_fr = iv_min(best_fr, f_dual_fn(p0) * Lr_0_F(p1) * Lr_hyper(p1, "B0_rem", B0_rem, A0_rem))
            best_rr = iv_min(best_rr, f_dual_fn(p0) * (Lr_hyper(p1, "B0_rem", B0_rem, A0_rem) ** 2))
        tot += iv.mpf(21) * r3_val + iv.mpf(42) * best_fr + iv.mpf(21) * best_rr
        for k in range(3, 8):
            mK = 7 - k
            cnt = icomb(k - 1, 2)
            p_eq = 4 + mK
            best = f_dual_fn(p_eq) * (Lr_Delta(p_eq) ** 3) * (Lr_K(p_eq) ** mK)
            for p0 in (2, 3, 4, 6, 8):
                for pK in (4, 6, 8, 10, 12, 14):
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, iceil_frac(Fraction(3) / rem_e))
                    if p1 <= 14:
                        best = iv_min(best, f_dual_fn(p0) * (Lr_Delta(p1) ** 3) * (Lr_K(pK) ** mK))
            tot += iv.mpf(cnt) * best
        return tot

    Z1rem_L2_pw = iv_min(iv_min(Z1rem_inf, dual_rem_tel2(Lr_rem_dual)), dual_rem_tel3(Lr_rem_dual, r3_FF_rem_1_L2u))
    Z1rem_grad_L2 = iv_min(iv_min(Z1rem_grad_base, dual_rem_tel2(Lr_B1rem_dual)), dual_rem_tel3(Lr_B1rem_dual, r3_dR_L2u))

    y1rem_tel1 = Lr_rem_dual(2) * B1_rem
    for k in range(3, 9):
        mK = 8 - k
        p_eq = 3 + mK
        best = Lr_rem_dual(p_eq) * Lr_gradK(p_eq) * Lr_Delta(p_eq) * (Lr_K(p_eq) ** mK)
        for p0 in (2, 3, 4, 6, 8):
            for p1 in (2, 3, 4, 6, 8):
                for pK in (4, 6, 8, 10, 12, 14):
                    rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p2 = max(2, iceil_frac(Fraction(1) / rem_e))
                    if p2 <= 14:
                        best = iv_min(best, Lr_rem_dual(p0) * Lr_gradK(p1) * Lr_Delta(p2) * (Lr_K(pK) ** mK))
        y1rem_tel1 += best

    y1rem_tel2 = Lr_rem_dual(2) * B1_rem + iv.mpf(6) * r3_dF_L2u

    def best_3fac_rem_dual(f1_fn, f2_fn):
        b = Lr_rem_dual(2) * f1_fn(4) * f2_fn(4)
        for p0 in (2, 3, 4, 6):
            for p1 in (2, 3, 4, 6, 8):
                rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1)
                if rem_e <= 0:
                    continue
                p2 = max(2, iceil_frac(Fraction(1) / rem_e))
                if p2 <= 14:
                    b = iv_min(b, Lr_rem_dual(p0) * f1_fn(p1) * f2_fn(p2))
        return b

    g_B0rem = lambda q: Lr_hyper(q, "B0_rem", B0_rem, A0_rem)
    g_B1rem = lambda q: Lr_hyper(q, "B1_rem", B1_rem, A1_rem)
    y1rem_tel2 += iv.mpf(6) * (
        best_3fac_rem_dual(Lr_1_F, g_B0rem)
        + best_3fac_rem_dual(g_B1rem, Lr_0_F)
        + best_3fac_rem_dual(g_B1rem, g_B0rem)
    )
    for k in range(2, 7):
        mK = 6 - k
        cnt = k - 1
        p_eq = 4 + mK
        best = Lr_rem_dual(p_eq) * Lr_gradK(p_eq) * (Lr_Delta(p_eq) ** 2) * (Lr_K(p_eq) ** mK)
        for p0 in (2, 3, 4, 6, 8):
            for p1 in (2, 3, 4, 6, 8):
                for pK in (4, 6, 8, 10, 12, 14):
                    rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p2 = max(2, iceil_frac(Fraction(2) / rem_e))
                    if p2 <= 14:
                        best = iv_min(best, Lr_rem_dual(p0) * Lr_gradK(p1) * (Lr_Delta(p2) ** 2) * (Lr_K(pK) ** mK))
        y1rem_tel2 += iv.mpf(cnt) * best
    y1rem_L2_pw = iv_min(y1rem_tel1, y1rem_tel2)
    y1rem_inf = B1_rem * B0_rem + iv.mpf(6) * r3_FF_rem_1_dF
    for ro6 in range(1, 7):
        for s in range(0, ro6 + 1):
            fc = ro6 - s
            cnt = icomb(6, ro6) * icomb(ro6, s)
            if not (ro6 == 1 and s == 0):
                y1rem_inf += iv.mpf(cnt) * int_prod_parity_bound("F1", B1_F, A1_F, fc, s + 1, ((fc + 1) % 2 == 1), L4_f0=L4_1_F)
            raw_b = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s + 1)
            if has_par and (fc % 2 == 1):
                tb = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s + 1) + int_prod_parity_bound("B1_rem", B1_rem, A1_rem, fc, s + 1, True)
                y1rem_inf += iv.mpf(cnt) * iv_min(tb, raw_b)
            elif is_zn_rest and (fc % 2 == 1) and (fc + 2 * (s + 2) < N):
                tb = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s + 1)
                for m_zn in range(1, s + 2):
                    cm = iv.mpf(icomb(s + 1, m_zn))
                    tb += cm * (
                        int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, m_zn, s + 1 - m_zn)
                        + int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, m_zn, s + 1 - m_zn)
                    )
                y1rem_inf += iv.mpf(cnt) * iv_min(tb, raw_b)
            else:
                y1rem_inf += iv.mpf(cnt) * raw_b

    # 4. eval_BF_box + m-sweep
    def eval_BF_box(m_box, m2_box):
        c4_fac = (iv.mpf(N) ** 4) * (c_F ** 2) / dimG
        alpha_iv = iv.mpf(1) + c4_fac * (m2_box - iv.mpf(5))
        beta_iv = iv.mpf(2) * c4_fac
        coeff_sub = iv.mpf(2) * alpha_iv * beta_iv - iv.mpf(7) * (beta_iv ** 2)
        if mp.mpf(coeff_sub.a) >= 0:
            inner_sq = (alpha_iv ** 2) * m2_box - coeff_sub * (m2_box ** 2) / iv.mpf(7)
        else:
            inner_sq = (alpha_iv ** 2) * m2_box + iv.mpf(abs(mp.mpf(coeff_sub.a))) * iv.mpf(7) * m2_box
        B13_HS = iv.mpf(N) * iv.sqrt(iv.mpf(N)) * (c_F ** 2) * iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(inner_sq.a)), mp.mpf(inner_sq.b)]))
        if mp.mpf((alpha_iv - beta_iv * m_box).a) >= 0:
            B13_X_HS = iv_min(iv.sqrt(iv_rat(N - 1, N)) * B13_HS, iv.mpf(N) * (c_F ** 2) * (iv.mpf(7) * alpha_iv - beta_iv * m2_box))
        else:
            B13_X_HS = iv.sqrt(iv_rat(N - 1, N)) * B13_HS
        nm2_cap = iv_min(iv.mpf(49), iv.mpf(N) * m2_box)
        BF_ST_HS = (iv.mpf(N) ** 3) * (c_F ** 4) / dimG * (iv.mpf(max(mp.mpf(12), mp.mpf((nm2_cap - iv.mpf(12)).b))) + iv.mpf(7)) * iv.sqrt(iv.mpf(N)) * m_box
        t1_b4 = ((m2_box - iv.mpf(5)) ** 2) * m2_box
        m2_lo = mp.mpf(m2_box.a)
        m2_hi = mp.mpf(m2_box.b)
        if m2_lo >= 12:
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv.mpf(4) * (m2_box ** 2) / iv.mpf(7)
        elif m2_hi <= 12:
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv.mpf(28) * m2_box
        else:
            b4_sq = t1_b4 + iv.mpf([mp.mpf(0), (mp.mpf(12) - m2_lo) * mp.mpf(336)])
        B4_DT_HS = iv.mpf(N) * iv.sqrt(iv.mpf(N)) * (c_F ** 2) * c4_fac * iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(b4_sq.a)), mp.mpf(b4_sq.b)]))
        BF_HS = B13_HS + BF_ST_HS + BF_rest_HS_no4
        BF_X_HS = B13_X_HS + iv.sqrt(iv_rat(N - 1, N)) * (BF_ST_HS + BF_rest_HS_no4)
        BF_higher_HS = B4_DT_HS + BF_ST_HS + BF_rest_HS_no4
        return BF_HS, BF_X_HS, BF_higher_HS

    max_CF_HS_1star = mp.mpf(0)
    max_xF_inf = mp.mpf(0)
    max_xF_L2 = mp.mpf(0)
    max_xrem_inf = mp.mpf(0)
    max_xrem_L2 = mp.mpf(0)
    max_xtot_inf = mp.mpf(0)
    max_hodd_1star = mp.mpf(0)
    max_heven_osc_1star = mp.mpf(0)
    max_hrem_osc_1star = mp.mpf(0)
    max_hrem_neg_lo = mp.mpf(0)
    max_lap_hrem_1star = mp.mpf(0)
    max_grad_hrem_1star = mp.mpf(0)
    max_grad_hF_1star = mp.mpf(0)
    same_box_data = []

    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        m2_iv = iv.mpf([ml * ml, mh * mh])
        Z_bg_exp_lo = iv.mpf(1) + iv.mpf(N * N) * (c_F ** 2) * (iv.mpf(ml * ml) - iv.mpf(7)) + Z_bg_4_DT_lo_iv(ml * ml, mh * mh) + Z_bg_rem2_lo - Z_bg_rest
        Z_bg_lo_val = max(mp.mpf(Z_bg_exp_lo.a), mp.mpf(Z_bg_nonexp_lo.a))
        assert Z_bg_lo_val > 0
        Z_bg_min = iv.mpf(Z_bg_lo_val)

        BF_HS, BF_X_HS, _ = eval_BF_box(m_iv, m2_iv)
        CF_HS = BF_HS / Z_bg_min
        xF_hi = iv.mpf(2) * iv.sqrt(iv.mpf(N)) * CF_HS
        xF_L2 = iv.sqrt(iv_rat(2, N)) * CF_HS
        xrem_hi = Z1rem_inf / Z_bg_min
        xrem_L2 = Z1rem_L2_pw / Z_bg_min
        x_tot_hi = xF_hi + xrem_hi
        assert mp.mpf(x_tot_hi.b) < mp.mpf(23) / mp.mpf(25)

        hrem_osc = -x_tot_hi - iv.log(iv.mpf(1) - x_tot_hi) + iv.mpf(2) * xrem_hi
        neg_hrem_lo = -iv.log(iv.mpf(1) - x_tot_hi) - x_tot_hi + xrem_hi
        P_hi = iv.mpf(1) + iv.mpf(2) * xrem_hi + iv.mpf(2) * (xrem_hi ** 2)
        P_lo = (iv.mpf(1) - xrem_hi) ** 2 - (xF_hi ** 2)
        assert mp.mpf(P_lo.a) > 0
        heven_osc = iv_rat(1, 2) * iv.log(P_hi / P_lo)
        hodd_inf = iv_rat(1, 2) * iv.log((iv.mpf(1) + x_tot_hi) / (iv.mpf(1) - x_tot_hi))

        d_lo = iv.mpf(1) - x_tot_hi
        gF_full_inf = iv.mpf(2) * CF_HS
        grem_full_inf = Z1rem_grad_full_inf / Z_bg_min
        lap_rem_inf = Z1rem_lap_inf / Z_bg_min
        lap_hrem_hi = lam1_free * xF_hi * xrem_hi / d_lo + lap_rem_inf / d_lo + ((gF_full_inf + grem_full_inf) ** 2) / (d_lo ** 2)
        grad_hrem_hi = (x_tot_hi * gF_full_inf + grem_full_inf) / d_lo

        gsame_1_L2 = iv.sqrt(iv_rat(2, N)) * (BF_X_HS / Z_bg_min)
        gsame_1_inf = iv.mpf(2) * iv.sqrt(iv.mpf(N)) * (BF_X_HS / Z_bg_min)
        same_box_data.append((gsame_1_L2, gsame_1_inf, xrem_L2, xrem_hi, Z_bg_min, d_lo, xF_hi, xF_L2))

        if mp.mpf(CF_HS.b) > max_CF_HS_1star: max_CF_HS_1star = mp.mpf(CF_HS.b)
        if mp.mpf(xF_hi.b) > max_xF_inf: max_xF_inf = mp.mpf(xF_hi.b)
        if mp.mpf(xF_L2.b) > max_xF_L2: max_xF_L2 = mp.mpf(xF_L2.b)
        if mp.mpf(xrem_hi.b) > max_xrem_inf: max_xrem_inf = mp.mpf(xrem_hi.b)
        if mp.mpf(xrem_L2.b) > max_xrem_L2: max_xrem_L2 = mp.mpf(xrem_L2.b)
        if mp.mpf(x_tot_hi.b) > max_xtot_inf: max_xtot_inf = mp.mpf(x_tot_hi.b)
        if mp.mpf(hodd_inf.b) > max_hodd_1star: max_hodd_1star = mp.mpf(hodd_inf.b)
        if mp.mpf(heven_osc.b) > max_heven_osc_1star: max_heven_osc_1star = mp.mpf(heven_osc.b)
        if mp.mpf(hrem_osc.b) > max_hrem_osc_1star: max_hrem_osc_1star = mp.mpf(hrem_osc.b)
        if mp.mpf(neg_hrem_lo.b) > max_hrem_neg_lo: max_hrem_neg_lo = mp.mpf(neg_hrem_lo.b)
        if mp.mpf(lap_hrem_hi.b) > max_lap_hrem_1star: max_lap_hrem_1star = mp.mpf(lap_hrem_hi.b)
        if mp.mpf(grad_hrem_hi.b) > max_grad_hrem_1star: max_grad_hrem_1star = mp.mpf(grad_hrem_hi.b)
        if mp.mpf(gF_full_inf.b) > max_grad_hF_1star: max_grad_hF_1star = mp.mpf(gF_full_inf.b)

    # 5. GLOBAL 3-BLOCK SPECTRAL GAP
    C_tot_HS = iv.mpf(8) * iv.mpf(max_CF_HS_1star)
    CV_HS = (lam1_free / iv.mpf(2)) * C_tot_HS
    V1_inf = iv_min(lam1_free * iv.sqrt(iv.mpf(N)) * C_tot_HS, iv.mpf(4) * lam1_free * iv.mpf(max_xF_inf))
    beta_off = iv.sqrt(iv.mpf(4 * N * N + 2) / (iv.mpf(N) * dimG)) * CV_HS
    a_m = lam1_free
    d_m = lam2_free - V1_inf
    assert mp.mpf(d_m.a) > 0
    lam_2blk_pure = (a_m + d_m - iv.sqrt((d_m - a_m) ** 2 + iv.mpf(4) * (beta_off ** 2))) / iv.mpf(2)
    lam_2blk_pure_orig = lam_2blk_pure

    c2_l2_max = iv_rat(2 * (N - 1) * (N + 2), N)
    b23_hyp = (iv.mpf(3) ** iv_rat(1, 4)) * iv.sqrt(iv_rat(2, N)) * CV_HS * iv.exp(iv.log(iv.mpf(3)) * lich_iv * c2_l2_max)
    beta_23 = iv_min(V1_inf, b23_hyp)
    a3_m = lam3_free - V1_inf
    if mp.mpf((a3_m - a_m).a) > 0:
        a2_eff = lam2_free - (beta_23 ** 2) / (a3_m - a_m)
        if mp.mpf(a2_eff.a) > 0:
            lam_3blk_pure = (a_m + a2_eff - iv.sqrt((a2_eff - a_m) ** 2 + iv.mpf(4) * (beta_off ** 2))) / iv.mpf(2)
            if mp.mpf(lam_3blk_pure.a) > mp.mpf(lam_2blk_pure.a):
                lam_2blk_pure = lam_3blk_pure

    Hrem_osc = iv.mpf(8) * iv.mpf(max_hrem_osc_1star)
    lam1_c2 = iv.exp(-Hrem_osc) * lam_2blk_pure
    best_lam1_lo = mp.mpf(lam1_c2.a)
    lam1_mode = "holley_stroock(c=1)"
    for c_pct in (102, 105, 108, 112):
        c_s = iv_rat(c_pct, 100)
        V1_c = c_s * V1_inf
        bo_c = c_s * beta_off
        b23_c = c_s * beta_23
        d_c = lam2_free - V1_c
        l_pure_c = iv.mpf(0)
        if mp.mpf(d_c.a) > 0:
            l_pure_c = (a_m + d_c - iv.sqrt((d_c - a_m) ** 2 + iv.mpf(4) * (bo_c ** 2))) / iv.mpf(2)
        a3_c = lam3_free - V1_c
        if mp.mpf((a3_c - a_m).a) > 0:
            a2_c = lam2_free - (b23_c ** 2) / (a3_c - a_m)
            if mp.mpf(a2_c.a) > 0:
                l3_c = (a_m + a2_c - iv.sqrt((a2_c - a_m) ** 2 + iv.mpf(4) * (bo_c ** 2))) / iv.mpf(2)
                if mp.mpf(l3_c.a) > mp.mpf(l_pure_c.a):
                    l_pure_c = l3_c
        if mp.mpf(l_pure_c.a) <= 0:
            continue
        max_osc_c = mp.mpf(0)
        for _g1l, _g1i, _xrl, xr_b, _zb, _dl, xF_b, _xfl in same_box_data:
            up_c = -iv.log(c_s) + c_s * (iv.mpf(1) + xr_b) - iv.mpf(1)
            lo_m = iv.log(iv.mpf(1) - xF_b - xr_b) + c_s * xF_b
            lo_p = iv.log(iv.mpf(1) + xF_b - xr_b) - c_s * xF_b
            osc_b = up_c - iv_min(lo_m, lo_p)
            if mp.mpf(osc_b.b) > max_osc_c:
                max_osc_c = mp.mpf(osc_b.b)
        Hrem_osc_c = iv.mpf(8) * iv.mpf(max_osc_c)
        lam1_cc = iv.exp(-Hrem_osc_c) * l_pure_c
        if mp.mpf(lam1_cc.a) > best_lam1_lo:
            best_lam1_lo = mp.mpf(lam1_cc.a)
            lam1_mode = f"holley_stroock_chord(c={c_pct}/100)"
    assert best_lam1_lo > 0
    lam1_lo = best_lam1_lo

    # 5B. TILT WITH DIRECT HAAR JENSEN
    C4_4 = iv.mpf(3)
    C4_2 = iv.sqrt(C4_4)
    H1_inf = iv.mpf(8) * iv.mpf(max_xF_inf)
    H1_L2 = iv.sqrt(iv_rat(2, N)) * C_tot_HS
    b_hi = iv.mpf(mp.mpf(H1_inf.b))
    psi2_b = (iv.exp(b_hi) - iv.mpf(1) - b_hi) / (b_hi * b_hi) if mp.mpf(b_hi.a) > 0 else iv_rat(1, 2)
    psi1_b = (iv.exp(b_hi) - iv.mpf(1)) / b_hi if mp.mpf(b_hi.a) > 0 else iv.mpf(1)

    xtot_iv = iv.mpf(max_xtot_inf)
    psi_ln = (-xtot_iv - iv.log(iv.mpf(1) - xtot_iv)) / (xtot_iv * xtot_iv) if mp.mpf(xtot_iv.a) > 0 else iv_rat(1, 2)
    J_Haar = iv.mpf(8) * psi_ln * (iv.mpf(max_xF_L2) ** 2 + iv.mpf(max_xrem_L2) ** 2)
    Hrem_max = iv.mpf(8) * iv.mpf(max_xrem_inf)
    Hrem_neg_lo = iv.mpf(8) * iv.mpf(max_hrem_neg_lo)
    Hrem_eff = iv_min(Hrem_osc, Hrem_max + J_Haar)

    tilt_tb_sq = iv.exp(Hrem_eff) * (iv.mpf(1) + psi2_b * C4_4 * (H1_L2 ** 2))
    tilt_g1_sq = iv_min(tilt_tb_sq, iv.exp(H1_inf + Hrem_eff))
    if even_N:
        H_odd_hi = iv.mpf(8) * iv.mpf(max_hodd_1star)
        H_even_osc_hi = iv.mpf(8) * iv.mpf(max_heven_osc_1star)
        cosh_H_odd = (iv.exp(H_odd_hi) + iv.exp(-H_odd_hi)) / iv.mpf(2)
        sinh_H_odd = (iv.exp(H_odd_hi) - iv.exp(-H_odd_hi)) / iv.mpf(2)
        tanh_H_odd = sinh_H_odd / cosh_H_odd
        M_sym = H_even_osc_hi + iv.log(cosh_H_odd)
        sinh_half = (iv.exp(M_sym / iv.mpf(2)) - iv.exp(-M_sym / iv.mpf(2))) / iv.mpf(2)
        tilt_z2_sq = iv_min(iv.exp(M_sym), iv.mpf(1) + sinh_half * iv.sqrt(C4_4 - iv.mpf(1)))
        tilt_g1_sq = iv_min(tilt_g1_sq, tilt_z2_sq)
        rem_tilt = iv_min(iv.exp(iv_rat(1, 2) * (H_odd_hi + H_even_osc_hi)), iv.exp(iv_rat(1, 2) * (H1_inf + Hrem_eff)))
        e_Msym = iv.exp(M_sym)
    else:
        rem_tilt = iv.exp(iv_rat(1, 2) * (H1_inf + Hrem_eff))

    abs_eHrem_m1 = iv.mpf([mp.mpf(0), max(mp.mpf((iv.exp(Hrem_max) - iv.mpf(1)).b), mp.mpf((iv.mpf(1) - iv.exp(-Hrem_neg_lo)).b))])

    def quotient_tilt_factor_iv(a_iv, xF_L2_iv):
        cands = []
        exp_hr = iv.exp(Hrem_osc)
        exp_hr_half = iv.exp(Hrem_osc / iv.mpf(2))
        odd_term = iv.mpf(2) * exp_hr * ((exp_hr_half - iv.mpf(1)) * C4_2 * xF_L2_iv + exp_hr_half * psi1_b * C4_4 * H1_L2 * xF_L2_iv)
        quad_term = ((iv.mpf(3) - iv.mpf(2) * a_iv) / ((iv.mpf(1) - a_iv) ** 2)) * iv.exp(H1_inf + Hrem_eff) * C4_4 * (xF_L2_iv ** 2)
        cands.append(iv.sqrt(tilt_g1_sq + odd_term + quad_term))
        odd_term_j = iv.mpf(2) * iv.exp(J_Haar) * (abs_eHrem_m1 * C4_2 * xF_L2_iv + iv.exp(Hrem_max) * psi1_b * C4_4 * H1_L2 * xF_L2_iv)
        cands.append(iv.sqrt(tilt_g1_sq + odd_term_j + quad_term))
        cands.append(iv.sqrt(tilt_g1_sq) / (iv.mpf(1) - a_iv))
        if even_N:
            a2 = a_iv ** 2
            den2 = (iv.mpf(1) - a2) ** 2
            fac_z2 = ((iv.mpf(1) + a2) / den2) * tilt_g1_sq + (iv.mpf(2) / den2) * tanh_H_odd * e_Msym * C4_2 * xF_L2_iv
            cands.append(iv.sqrt(fac_z2))
        res = cands[0]
        for c in cands[1:]:
            res = iv_min(res, c)
        return res

    e_half_Hrem = iv.exp(iv_rat(1, 2) * Hrem_eff)
    _Mr_H1 = []
    for r_h in (2, 3, 4, 5, 6, 8):
        r_iv = iv.mpf(r_h)
        B_r = r_iv * H1_inf
        psi4_r = (iv.exp(B_r) - iv.mpf(1) - B_r - (B_r ** 2) / iv.mpf(2) - (B_r ** 3) / iv.mpf(6)) / (B_r ** 4) if mp.mpf(B_r.a) > 0 else iv_rat(1, 24)
        M_r = iv.mpf(1) + ((r_iv ** 2) / iv.mpf(2)) * (H1_L2 ** 2) + psi4_r * C4_4 * (r_iv ** 4) * (H1_L2 ** 4)
        _Mr_H1.append((r_iv, e_half_Hrem * (M_r ** iv_rat(1, 2 * r_h))))

    def tilt_rem_L2_inf(L2_v, Linf_v):
        L2_hi = iv.mpf(max(mp.mpf(0), mp.mpf(L2_v.b)))
        Li_hi = iv.mpf(max(mp.mpf(0), mp.mpf(Linf_v.b)))
        best = iv_min(rem_tilt * L2_hi, Li_hi)
        if mp.mpf(L2_hi.b) <= 0 or mp.mpf(Li_hi.b) <= 0:
            return best
        for r_iv, fac_r in _Mr_H1:
            cand = fac_r * (L2_hi ** (iv.mpf(1) - iv.mpf(1) / r_iv)) * (Li_hi ** (iv.mpf(1) / r_iv))
            best = iv_min(best, cand)
        return best

    max_sd_same = mp.mpf(0)
    for g1_l2, g1_inf, xr_l2, xr_hi, Zb_min, d_lo_b, xF_hi_b, xF_l2_b in same_box_data:
        qf = quotient_tilt_factor_iv(xF_hi_b, xF_l2_b)
        s1 = qf * g1_l2
        sr_1 = iv_min((xr_hi / d_lo_b) * s1, (g1_inf / ((iv.mpf(1) - xF_hi_b) * d_lo_b)) * tilt_rem_L2_inf(xr_l2, xr_hi))
        sr_2 = tilt_rem_L2_inf(Z1rem_grad_L2 / Zb_min, Z1rem_grad_base / Zb_min) / d_lo_b
        tot = s1 + sr_1 + sr_2
        if mp.mpf(tot.b) > max_sd_same:
            max_sd_same = mp.mpf(tot.b)

    # 6. DIFF-STAPLE
    y1F_rest_exp = iv.mpf(6) * (r3_dF_L2u + r3_dR_L2u)
    for ro6 in range(3, 7):
        if (even_N or (ro6 + 2) < N) and (ro6 % 2 == 1):
            continue
        cnt = icomb(6, ro6)
        t_inf = int_prod_bound_single("F1", B1_F, A1_F, ro6 + 1, 0, 0, L4_f0=L4_1_F)
        t_du = dual_F_single(ro6, 0, 0, f0_kind="F1", f0_L2=B1_F, f0_inf=A1_F)
        y1F_rest_exp += iv.mpf(cnt) * (iv_min(t_inf, t_du) if t_du is not None else t_inf)
    for ro6 in range(2, 7):
        for s in range(1, ro6 + 1):
            fc = ro6 - s
            cnt = icomb(6, ro6) * icomb(ro6, s)
            need_odd = (fc % 2 == 1)
            t_inf = int_prod_parity_bound("F1", B1_F, A1_F, fc + 1, s, need_odd, L4_f0=L4_1_F)
            t_du = dual_F_parity(fc, s, need_odd, f0_kind="F1", f0_L2=B1_F, f0_inf=A1_F)
            y1F_rest_exp += iv.mpf(cnt) * (iv_min(t_inf, t_du) if t_du is not None else t_inf)
    for ro6 in range(1, 7):
        for s in range(0, ro6 + 1):
            if ro6 == 1 and s == 0:
                continue
            fc = ro6 - s
            cnt = icomb(6, ro6) * icomb(ro6, s)
            if has_par and (fc % 2 == 0):
                t_inf = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc + 1, 0, s)
                t_du = dual_F_single(fc, 0, s, f0_kind="B1_odd", f0_L2=B1_odd, f0_inf=A1_odd)
                if s >= 1:
                    t_inf += int_prod_parity_bound("B1_rem", B1_rem, A1_rem, fc + 1, s, True)
                    t_du2 = dual_F_parity(fc, s, True, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
                    if t_du is not None and t_du2 is not None:
                        t_du += t_du2
                    else:
                        t_du = None
                t_raw_inf = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, 0, s)
                t_raw_du = dual_F_single(fc, 0, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
                t_raw = iv_min(t_raw_inf, t_raw_du) if t_raw_du is not None else t_raw_inf
                t_best = iv_min(t_inf, t_du) if t_du is not None else t_inf
                y1F_rest_exp += iv.mpf(cnt) * iv_min(t_best, t_raw)
            elif is_zn_rest and (fc % 2 == 0) and (fc + 1 + 2 * (s + 1) < N):
                t_inf = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc + 1, 0, s)
                t_du = dual_F_single(fc, 0, s, f0_kind="B1_odd", f0_L2=B1_odd, f0_inf=A1_odd)
                for m in range(1, s + 1):
                    cm = iv.mpf(icomb(s, m))
                    t_inf += cm * (int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, m, s - m) + int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc + 1, m, s - m))
                    if t_du is not None:
                        v1 = dual_F_single(fc, m, s - m, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
                        v2 = dual_F_single(fc, m, s - m, f0_kind="B1_odd", f0_L2=B1_odd, f0_inf=A1_odd)
                        if v1 is not None and v2 is not None:
                            t_du += cm * (v1 + v2)
                        else:
                            t_du = None
                t_raw_inf = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, 0, s)
                t_raw_du = dual_F_single(fc, 0, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
                t_raw = iv_min(t_raw_inf, t_raw_du) if t_raw_du is not None else t_raw_inf
                t_best = iv_min(t_inf, t_du) if t_du is not None else t_inf
                y1F_rest_exp += iv.mpf(cnt) * iv_min(t_best, t_raw)
            else:
                t_inf = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, 0, s)
                t_du = dual_F_single(fc, 0, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
                y1F_rest_exp += iv.mpf(cnt) * (iv_min(t_inf, t_du) if t_du is not None else t_inf)

    y1F_rest_tel3 = iv.mpf(6) * (r3_dF_L2u + r3_dR_L2u)
    t1_inf = int_prod_bound_single("B1_rem", B1_rem, A1_rem, 1, 0, 1)
    t1_du = dual_F_single(0, 0, 1, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
    y1F_rest_tel3 += iv.mpf(6) * (iv_min(t1_inf, t1_du) if t1_du is not None else t1_inf)
    for s in (1, 2):
        fc = 2 - s
        cnt = icomb(6, 2) * icomb(2, s)
        need_odd = (fc % 2 == 1)
        ti = int_prod_parity_bound("F1", B1_F, A1_F, fc + 1, s, need_odd, L4_f0=L4_1_F)
        td = dual_F_parity(fc, s, need_odd, f0_kind="F1", f0_L2=B1_F, f0_inf=A1_F)
        y1F_rest_tel3 += iv.mpf(cnt) * (iv_min(ti, td) if td is not None else ti)
    for s in (0, 1, 2):
        fc = 2 - s
        cnt = icomb(6, 2) * icomb(2, s)
        if has_par and (fc % 2 == 0):
            ti = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc + 1, 0, s)
            td = dual_F_single(fc, 0, s, f0_kind="B1_odd", f0_L2=B1_odd, f0_inf=A1_odd)
            if s >= 1:
                ti += int_prod_parity_bound("B1_rem", B1_rem, A1_rem, fc + 1, s, True)
                td2 = dual_F_parity(fc, s, True, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
                if td is not None and td2 is not None:
                    td += td2
                else:
                    td = None
            tri = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, 0, s)
            trd = dual_F_single(fc, 0, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
            tr = iv_min(tri, trd) if trd is not None else tri
            tb = iv_min(ti, td) if td is not None else ti
            y1F_rest_tel3 += iv.mpf(cnt) * iv_min(tb, tr)
        else:
            ti = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, 0, s)
            td = dual_F_single(fc, 0, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
            y1F_rest_tel3 += iv.mpf(cnt) * (iv_min(ti, td) if td is not None else ti)
    for k in range(3, 7):
        mK = 6 - k
        cnt = icomb(k - 1, 2)
        best = None
        for p0 in (2, 3, 4, 6, 8, 10):
            for p1 in (2, 3, 4, 6, 8):
                for pK in (4, 6, 8, 10, 12, 14):
                    rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p2 = max(2, iceil_frac(Fraction(3) / rem_e))
                    if p2 <= 14:
                        cand = Lr_F_dual(p0) * Lr_gradK(p1) * (Lr_Delta(p2) ** 3) * (Lr_K(pK) ** mK)
                        best = cand if best is None else iv_min(best, cand)
        if best is not None:
            y1F_rest_tel3 += iv.mpf(cnt) * best
        else:
            y1F_rest_tel3 = y1F_rest_exp
            break
    y1F_rest_no4_L2 = iv_min(y1F_rest_exp, y1F_rest_tel3)

    ybg_rest_no4 = iv.mpf(6) * B1_rem * B0_rem + iv.mpf(30) * r3_FF_rem_1_dF + iv.mpf(15) * r3_FF_rem_1_dR
    for ro6 in range(4, 7):
        if (even_N or (ro6 + 1) < N) and (ro6 % 2 == 0):
            continue
        ybg_rest_no4 += iv.mpf(icomb(6, ro6)) * int_prod_bound_single("F1", B1_F, A1_F, ro6, 0, 0, L4_f0=L4_1_F)
    for ro6 in range(2, 7):
        for s in range(1, ro6 + 1):
            if ro6 == 2 and s == 1:
                continue
            fc = ro6 - s
            cnt = icomb(6, ro6) * icomb(ro6, s)
            ybg_rest_no4 += iv.mpf(cnt) * int_prod_parity_bound("F1", B1_F, A1_F, fc, s, ((fc + 1) % 2 == 1), L4_f0=L4_1_F)
    for ro6 in range(2, 7):
        for s in range(0, ro6 + 1):
            if ro6 == 2 and s == 0:
                continue
            fc = ro6 - s
            cnt = icomb(6, ro6) * icomb(ro6, s)
            if has_par and (fc % 2 == 1):
                t_p = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s)
                if s >= 1:
                    t_p += int_prod_parity_bound("B1_rem", B1_rem, A1_rem, fc, s, True)
                ybg_rest_no4 += iv.mpf(cnt) * iv_min(t_p, int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s))
            elif is_zn_rest and (fc % 2 == 1) and (fc + 2 * (s + 1) < N):
                t_p = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s)
                for m in range(1, s + 1):
                    cm = iv.mpf(icomb(s, m))
                    t_p += cm * (int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, m, s - m) + int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, m, s - m))
                ybg_rest_no4 += iv.mpf(cnt) * iv_min(t_p, int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s))
            else:
                ybg_rest_no4 += iv.mpf(cnt) * int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s)

    max_sd_diff = mp.mpf(0)
    N_iv = iv.mpf(N)
    sqrtN = iv.sqrt(N_iv)
    sqrt2_N = iv.sqrt(iv_rat(2, N))

    for i in range(N_m6):
        m6l = mp.mpf(6 * i) / mp.mpf(N_m6)
        m6h = mp.mpf(6 * (i + 1)) / mp.mpf(N_m6)
        m6_iv = iv.mpf([m6l, m6h])
        m6_2_iv = iv.mpf([m6l * m6l, m6h * m6h])
        m6_2_lo = m6l * m6l
        m6_2_hi = m6h * m6h
        t1_y4 = ((m6_2_iv - iv.mpf(4)) ** 2) * m6_2_iv
        if m6_2_lo >= 10:
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv.mpf(4) * (m6_2_iv ** 2) / iv.mpf(6)
        elif m6_2_hi <= 10:
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv.mpf(24) * m6_2_iv
        else:
            y4_sq = t1_y4 + iv.mpf([mp.mpf(0), (mp.mpf(10) - m6_2_lo) * mp.mpf(240)])
        ybg_4_DT = (iv.mpf(2) * (N_iv ** 5) * (c_F ** 4) / dimG) * sqrtN * iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(y4_sq.a)), mp.mpf(y4_sq.b)]))
        nm6_cap = iv_min(iv.mpf(36), N_iv * m6_2_iv)
        ybg_4_ST = (iv.mpf(2) * (N_iv ** 3) * (c_F ** 4) / dimG) * (iv.mpf(max(mp.mpf(10), mp.mpf((nm6_cap - iv.mpf(10)).b))) + iv.mpf(6)) * sqrtN * m6_iv
        ybg_4_hi = ybg_4_DT + ybg_4_ST
        st_diff_hs = nm6_cap + iv.mpf(6) + iv.mpf(2) * iv.mpf(max(mp.mpf(6), mp.mpf((nm6_cap - iv.mpf(6)).b)))
        y1F_4_ST_L2 = (iv.sqrt(iv.mpf(2)) * (N_iv ** 2) * sqrtN * (c_F ** 4) / dimG) * st_diff_hs

        for j in range(N_al):
            all_ = mp.mpf(-1) + mp.mpf(2 * j) / mp.mpf(N_al)
            alh = mp.mpf(-1) + mp.mpf(2 * (j + 1)) / mp.mpf(N_al)
            s_al_hi = mp.mpf(1) if (all_ <= 0 <= alh) else mp.mpf(iv.sqrt(iv.mpf(1) - iv.mpf(min(abs(all_), abs(alh))) ** 2).b)
            s_al_iv = iv.mpf([mp.mpf(0), s_al_hi])
            al_abs_hi = max(abs(all_), abs(alh))
            corners_m2 = [
                m6l * m6l + mp.mpf(2) * m6l * all_ + mp.mpf(1),
                m6l * m6l + mp.mpf(2) * m6l * alh + mp.mpf(1),
                m6h * m6h + mp.mpf(2) * m6h * all_ + mp.mpf(1),
                m6h * m6h + mp.mpf(2) * m6h * alh + mp.mpf(1),
            ]
            if all_ < 0 and m6l <= -all_ <= m6h:
                corners_m2.append(mp.mpf(1) - all_ * all_)
            m2_lo = max(mp.mpf(0), min(corners_m2))
            m2_hi = min(mp.mpf(49), max(corners_m2))
            ml = mp.mpf(iv.sqrt(iv.mpf(m2_lo)).a)
            mh = mp.mpf(iv.sqrt(iv.mpf(m2_hi)).b)
            m_box = iv.mpf([ml, mh])
            m2_box = iv.mpf([m2_lo, m2_hi])

            Z_bg_exp_lo = iv.mpf(1) + iv.mpf(N * N) * (c_F ** 2) * (iv.mpf(m2_lo) - iv.mpf(7)) + Z_bg_4_DT_lo_iv(m2_lo, m2_hi) + Z_bg_rem2_lo - Z_bg_rest
            Z_bg_lo_val = max(mp.mpf(Z_bg_exp_lo.a), mp.mpf(Z_bg_nonexp_lo.a))
            assert Z_bg_lo_val > 0
            Z_bg_min = iv.mpf(Z_bg_lo_val)
            Z_bg_exp_hi = iv.mpf(1) + iv.mpf(N * N) * (c_F ** 2) * (iv.mpf(m2_hi) - iv.mpf(7)) + Z_bg_4_DT_hi_iv(m2_lo, m2_hi) + Z_bg_rem2_hi + Z_bg_rest
            Z_bg_hi_val = min(mp.mpf(Z_bg_exp_hi.b), mp.mpf(Z_bg_nonexp_hi.b))
            Z_bg_box = iv.mpf([Z_bg_lo_val, Z_bg_hi_val])

            A_c = (iv.mpf(1) + (N_iv ** 4) * (c_F ** 2) / dimG * (m6_2_iv - iv.mpf(6))) / Z_bg_box
            B_c = (iv.mpf(2) * (N_iv ** 3) * (c_F ** 2) / dimG) / Z_bg_box
            D_c = ((N_iv ** 2 / dimG) * Z_bg_box - iv.mpf(1)) / (Z_bg_box ** 2)
            D_2ncf = iv.mpf(2) * N_iv * (c_F ** 2) * D_c
            D_tilde = D_2ncf - B_c / iv.mpf(6)
            eig_hi = mp.mpf(A_c.b) + max(mp.mpf(0), mp.mpf(D_tilde.b)) * mp.mpf(N) * m6_2_hi
            eig_lo = mp.mpf(A_c.a) - mp.mpf(6 * N) * mp.mpf(B_c.b) - max(mp.mpf(0), mp.mpf((-D_2ncf).b)) * mp.mpf(N) * m6_2_hi
            op_M = iv.mpf([mp.mpf(0), max(abs(eig_hi), abs(eig_lo))])
            y2_abs = iv.mpf(2) * N_iv * sqrtN * (c_F ** 2) * m6_iv * s_al_iv
            e_norm = (y2_abs / (Z_bg_min ** 2)) * sqrtN
            cross_term = iv.mpf(2) * (y2_abs / (Z_bg_min ** 2)) * (
                iv.mpf(6) * N_iv * sqrtN * iv.mpf(mp.mpf(B_c.b))
                + iv.mpf([mp.mpf(0), iv_abs_hi(D_2ncf)]) * N_iv * sqrtN * m6_2_iv * iv.mpf(al_abs_hi) * s_al_iv
            )
            V_main_HS = N_iv * (c_F ** 2) * iv.sqrt(op_M ** 2 + e_norm ** 2 + cross_term)
            part12_L2 = sqrt2_N * V_main_HS

            BF_HS_loc, _, BF_higher_loc = eval_BF_box(m_box, m2_box)
            xF_L2_loc = sqrt2_N * (BF_HS_loc / Z_bg_min)
            xF_higher_L2_loc = sqrt2_N * (BF_higher_loc / Z_bg_min)
            xF_inf_loc = iv.mpf(2) * sqrtN * (BF_HS_loc / Z_bg_min)
            xrem_inf_loc = Z1rem_inf / Z_bg_min
            xrem_L2_loc = Z1rem_L2_pw / Z_bg_min
            d_loc_lo = iv.mpf(1) - xF_inf_loc - xrem_inf_loc
            assert mp.mpf(d_loc_lo.a) > 0

            ybg_higher_hi = ybg_4_hi + ybg_rest_no4
            part3_L2 = (y1F_4_ST_L2 + y1F_rest_no4_L2) / Z_bg_min + (y2_abs / (Z_bg_min ** 2)) * xF_higher_L2_loc + (ybg_higher_hi / (Z_bg_min ** 2)) * xF_L2_loc
            gdiff_1_L2 = part12_L2 + part3_L2
            qf_loc = quotient_tilt_factor_iv(xF_inf_loc, xF_L2_loc)
            d1_loc = qf_loc * gdiff_1_L2

            y1F_tot_inf = iv.mpf(2) * sqrtN * V_main_HS + iv.sqrt(iv.mpf(2 * N)) * (y1F_4_ST_L2 + y1F_rest_no4_L2) / Z_bg_min
            ybg_tot_hi = (y2_abs + ybg_higher_hi) / Z_bg_min
            dr_xrem = iv_min((xrem_inf_loc / d_loc_lo) * d1_loc, (y1F_tot_inf / ((iv.mpf(1) - xF_inf_loc) * d_loc_lo)) * tilt_rem_L2_inf(xrem_L2_loc, xrem_inf_loc))
            dr_yrem = (tilt_rem_L2_inf(y1rem_L2_pw / Z_bg_min, y1rem_inf / Z_bg_min) + ybg_tot_hi * tilt_rem_L2_inf(xrem_L2_loc, xrem_inf_loc)) / d_loc_lo
            dr_loc = dr_xrem + dr_yrem

            tot_loc = d1_loc + dr_loc
            if mp.mpf(tot_loc.b) > max_sd_diff:
                max_sd_diff = mp.mpf(tot_loc.b)

    sqrt_lam1 = iv.sqrt(iv.mpf(lam1_lo))
    c_s = iv.mpf(max_sd_same) / sqrt_lam1
    c_d = iv.mpf(max_sd_diff) / sqrt_lam1
    alpha_1link = iv.mpf(8) * c_s + iv.mpf(112) * c_d
    alpha_int = iv.mpf(4) * c_s + iv.mpf(28) * c_d
    assert mp.mpf(alpha_int.b) < mp.mpf(1)
    f21 = iv.mpf(2)  # Pure elementary block Dobrushin--Shlosman (no pair-conditioning shortcut)
    alpha_Wv16 = (iv.mpf(4) * c_s + iv.mpf(84) * c_d) / (iv.mpf(1) - alpha_int)
    ok = bool(mp.mpf(alpha_Wv16.b) < mp.mpf(1) and mp.mpf(alpha_1link.b) < mp.mpf(1))
    m_ds = -iv.log(alpha_Wv16) / iv.mpf(2) if ok else iv.mpf(0)
    return ok, {
        "alpha_Wv16": alpha_Wv16,
        "alpha_Wv16_hi": mp.mpf(alpha_Wv16.b),
        "alpha_1link": alpha_1link,
        "alpha_1link_hi": mp.mpf(alpha_1link.b),
        "alpha_int": alpha_int,
        "alpha_int_hi": mp.mpf(alpha_int.b),
        "c_s_hi": mp.mpf(c_s.b),
        "c_d_hi": mp.mpf(c_d.b),
        "f21_hi": mp.mpf(f21.b),
        "m_ds": m_ds,
        "lam1": iv.mpf(lam1_lo),
        "lam1_lo": mp.mpf(lam1_lo),
        "lam_2blk_pure": lam_2blk_pure_orig,
        "lam_3blk_pure": lam_2blk_pure,
        "lam1_mode": lam1_mode,
        "Hrem_osc": mp.mpf(Hrem_osc.b),
        "Hrem_eff": mp.mpf(Hrem_eff.b),
        "xF_max": mp.mpf(max_xF_inf),
        "xrem_max": mp.mpf(max_xrem_inf),
    }


def main():
    t_start = time.time()
    pieri14 = compute_fund_pieri_exact(14)
    pieri15 = compute_fund_pieri_exact(15)
    irr14 = enumerate_suN_with_parity_and_op(14, 4)
    irr15 = enumerate_suN_with_parity_and_op(15, 4)
    lam3_14 = audit_lam3_free(14, irr14)
    lam3_15 = audit_lam3_free(15, irr15)
    dk_iv = iv.mpf(1) / (iv.pi ** 2)

    t14_dk = mp.mpf(1) / (mp.mpf(28) * (mp.mpf(2027) / mp.mpf(20000)))
    nm14_dk = suN_hk_norms_ym198_iv(14, t14_dk, irr14, 4, pieri14, use_top11=True)
    t15_dk = mp.mpf(1) / (mp.mpf(30) * (mp.mpf(2027) / mp.mpf(20000)))
    nm15_dk = suN_hk_norms_ym198_iv(15, t15_dk, irr15, 4, pieri15, use_top11=True)

    table1_audits = [
        {"row": 1, "channel": "Adjoint !q (SU(14), SU(15))", "m4_exact": isubfact(4), "m6_exact": isubfact(6), "m8_exact": isubfact(8), "p10_or_note": str(isubfact(10)), "scope": "Exact !q (q <= N)"},
        {"row": 2, "channel": "SU(14) sym2 Pieri", "m4_exact": pieri14["sym2"][0][1], "m6_exact": pieri14["sym2"][1][1], "m8_exact": pieri14["sym2"][2][1], "p10_or_note": str(pieri14["sym2"][6][1]), "scope": "Up to p=16 exact"},
        {"row": 3, "channel": "SU(14) Lam^2 Pieri", "m4_exact": pieri14["lam2"][0][1], "m6_exact": pieri14["lam2"][1][1], "m8_exact": pieri14["lam2"][2][1], "p10_or_note": str(pieri14["lam2"][6][1]), "scope": "Up to p=16 exact"},
        {"row": 4, "channel": "SU(14) Lam^3 Pieri", "m4_exact": pieri14["lam3"][0][1], "m6_exact": pieri14["lam3"][1][1], "m8_exact": pieri14["lam3"][2][1], "p10_or_note": str(pieri14["lam3"][4][1]), "scope": "Up to p=12 exact"},
        {"row": 5, "channel": "SU(14) Lam^4 / Lam^5", "m4_exact": pieri14["lam4"][0][1], "m6_exact": pieri14["lam4"][1][1], "m8_exact": pieri14["lam4"][2][1], "p10_or_note": str(pieri14["lam5"][3][1]), "scope": "Up to p=10 exact"},
        {"row": 6, "channel": "SU(15) Lam^6 / Lam^7", "m4_exact": pieri15["lam6"][0][1], "m6_exact": pieri15["lam6"][1][1], "m8_exact": pieri15["lam6"][2][1], "p10_or_note": str(pieri15["lam7"][2][1]), "scope": "Up to p=8 exact"},
        {"row": 7, "channel": "SU(14) @ DK (2027/20000)", "m4_exact": len(irr14), "m6_exact": sum(m for _, _, _, _, m in irr14), "m8_exact": nm14_dk["matched_extra_irreps"], "p10_or_note": f"B0(8)<={fmt_hi(nm14_dk['hyper_q'][8]['B0_rem'].b, 6)}, B1(8)<={fmt_hi(nm14_dk['hyper_q'][8]['B1_rem'].b, 6)}", "scope": "L_cut=4 even-N"},
        {"row": 8, "channel": "SU(15) @ DK (2027/20000)", "m4_exact": len(irr15), "m6_exact": sum(m for _, _, _, _, m in irr15), "m8_exact": nm15_dk["matched_extra_irreps"], "p10_or_note": f"B0(8)<={fmt_hi(nm15_dk['hyper_q'][8]['B0_rem'].b, 6)}, B1(8)<={fmt_hi(nm15_dk['hyper_q'][8]['B1_rem'].b, 6)}", "scope": "L_cut=4 odd-N"},
    ]

    ladder = [
        (1, 14, Fraction(49, 500), 16, 12, 8, "SU(14) strong ref"),
        (2, 14, Fraction(10069, 100000), 16, 12, 8, "SU(14) prior YM-198"),
        (3, 14, Fraction(2027, 20000), 20, 14, 10, "SU(14) direct DK shatter"),
        (4, 14, Fraction(2543, 25000), 20, 14, 10, "SU(14) 1.00394x DK Frontier"),
        (5, 15, Fraction(49, 500), 16, 12, 8, "SU(15) strong ref"),
        (6, 15, Fraction(99, 1000), 16, 12, 8, "SU(15) intermediate"),
        (7, 15, Fraction(1, 10), 20, 14, 10, "SU(15) 98.70% DK"),
        (8, 15, Fraction(2513, 25000), 20, 14, 10, "SU(15) 99.21% DK Frontier"),
    ]

    table2_frontiers = []
    table3_decomp = []
    for row, N, g_frac, Mb, Nm6, Nal, label in ladder:
        t0 = time.time()
        g_iv = iv_frac(g_frac)
        t_iv = iv.mpf(1) / (iv.mpf(2 * N) * g_iv)
        irr = irr14 if N == 14 else irr15
        pieri = pieri14 if N == 14 else pieri15
        lam3 = lam3_14 if N == 14 else lam3_15
        nm = suN_hk_norms_ym198_iv(N, mp.mpf(t_iv.a), irr, 4, pieri, use_top11=True)
        ok, d = certify_suN_ym198_iv(N, nm, lam3, M_boxes=Mb, N_m6=Nm6, N_al=Nal)
        assert ok, f"YM-204 row {row} SU({N}) gamma={g_frac} FAILED: {d}"
        ratio_dk = g_iv / dk_iv
        beats_dk = bool(mp.mpf(ratio_dk.a) > mp.mpf(1))
        a_wv16 = iv.mpf(d["alpha_Wv16_hi"])
        m_ds = -iv_rat(1, 2) * iv.log(a_wv16)
        red_x = iv.mpf(d["Hrem_osc"]) / iv.mpf(d["Hrem_eff"])
        ms = int((time.time() - t0) * 1000)
        print(
            f"[YM204-{row}/8] SU({N}) gamma={g_frac.numerator}/{g_frac.denominator} "
            f"({fmt_lo(ratio_dk.a, 5)}x DK, beats={beats_dk}): alpha_Wv16<={fmt_hi(d['alpha_Wv16_hi'], 7)} "
            f"(1lk<={fmt_hi(d['alpha_1link_hi'], 7)}), lam1>={fmt_lo(d['lam1_lo'], 6)} [{d['lam1_mode']}], "
            f"m_DS>={fmt_lo(m_ds.a, 6)} [{ms}ms]",
            flush=True,
        )
        table2_frontiers.append({
            "row": row,
            "group": f"SU({N})",
            "N": N,
            "gamma_frac": f"{g_frac.numerator}/{g_frac.denominator}",
            "gamma_dec": fmt_lo(g_iv.a, 6),
            "t_dec": fmt_lo(t_iv.a, 6),
            "ratio_vs_DK_lo": fmt_lo(ratio_dk.a, 6),
            "beats_DK": beats_dk,
            "lam1_lo": fmt_lo(d["lam1_lo"], 7),
            "alpha_1link_hi": fmt_hi(d["alpha_1link_hi"], 7),
            "alpha_Wv16_hi": fmt_hi(d["alpha_Wv16_hi"], 7),
            "m_DS_lo": fmt_lo(m_ds.a, 6),
            "label": label,
        })
        table3_decomp.append({
            "row": row,
            "group": f"SU({N})",
            "gamma_dec": fmt_lo(g_iv.a, 6),
            "Hrem_osc_hi": fmt_hi(d["Hrem_osc"], 6),
            "Hrem_eff_hi": fmt_hi(d["Hrem_eff"], 6),
            "Hrem_red_x": fmt_lo(red_x.a, 5),
            "c_s_hi": fmt_hi(d["c_s_hi"], 6),
            "c_d_hi": fmt_hi(d["c_d_hi"], 6),
            "f21_hi": fmt_hi(d["f21_hi"], 5),
            "alpha_int_hi": fmt_hi(d["alpha_int_hi"], 6),
            "xF_max_hi": fmt_hi(d["xF_max"], 6),
            "xrem_max_hi": fmt_hi(d["xrem_max"], 6),
            "lam1_mode": d["lam1_mode"],
            "elapsed_ms": ms,
        })

    out = {
        "paper_id": "ARR-2026-09PT6QYVWD83ZS62",
        "title": "Shattering the Two-Dimensional Douglas-Kazakov Barrier on Four-Dimensional D_4 SU(14) Heat-Kernel Lattice Yang-Mills Theory and Reaching 99.27% of Douglas-Kazakov on SU(15)",
        "precision": {"mp_dps": 30, "iv_dps": 24},
        "total_rows": 24,
        "table1_audits": table1_audits,
        "table2_frontiers": table2_frontiers,
        "table3_decomp": table3_decomp,
        "elapsed_ms": int((time.time() - t_start) * 1000),
    }
    out_path = pathlib.Path(__file__).resolve().parent / "certified_ym204.json"
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM204_OK rows=24 elapsed_ms={out['elapsed_ms']}", flush=True)


if __name__ == "__main__":
    main()
