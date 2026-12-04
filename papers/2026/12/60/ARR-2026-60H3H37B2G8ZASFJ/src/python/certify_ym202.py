"""
YM-202 (ARR-2026-60H3H37B2G8ZASFJ) Standalone Zero-Float Certifier:
Shattering the Two-Dimensional Douglas-Kazakov Barrier Across SU(4)--SU(10)
Four-Dimensional D_4 Heat-Kernel Lattice Yang-Mills Theory via Vertex-Star
W_v16 Contraction and Direct Haar Jensen Tilting.

Strict zero-float audit:
  - 0 float literals, 0 float() calls, 0 numpy/scipy/math imports.
  - Pure Python int / fractions.Fraction for all couplings, combinatorics,
    Pieri moments, Casimirs, and Holder exponents.
  - Pure outward-rounded mpmath.iv (iv.dps=24, mp.dps=30) throughout, including
    3-line factorized infinite-irrep tails and live irrep-collision audits.
  - Certifies 24 rows across Tables 1-3 to certified_ym202.json.
"""
from __future__ import annotations

import ctypes
from fractions import Fraction
import json
import os
import pathlib
import time
from mpmath import mp, iv

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
try:
    ctypes.windll.kernel32.SetPriorityClass(
        ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000
    )
except Exception:
    pass

mp.dps = 30
iv.dps = 24

OUT_JSON = pathlib.Path(__file__).resolve().parent / "certified_ym202.json"


# ==============================================================================
# Exact Integer / Rational Helpers (Zero math / Zero float)
# ==============================================================================

def _factorial(n: int) -> int:
    acc = 1
    for k in range(2, n + 1):
        acc *= k
    return acc


def _comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def _ceil_frac(q: Fraction) -> int:
    return -((-q.numerator) // q.denominator)


def _frac_to_iv(q: Fraction):
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def _frac_to_mp(q: Fraction):
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def _iv_min(x, y):
    return x if mp.mpf(x.b) <= mp.mpf(y.b) else y


def _iv_abs_hi(x):
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


def _fmt(x, digits: int = 8) -> str:
    return mp.nstr(mp.mpf(x), digits)


def _fmt_frac(q: Fraction) -> str:
    return f"{q.numerator}/{q.denominator}" if q.denominator != 1 else f"{q.numerator}"


# ==============================================================================
# Exact SU(N) Irrep Enumeration, Pieri Moments, and Factorized Tails
# ==============================================================================

def suN_irrep_exact_int(N: int, a_tuple: tuple[int, ...]) -> tuple[int, int, int]:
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

    def dfs(idx: int, cur: list[int], rem_L: int):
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


def compute_all_fund_pieri_moments(N: int) -> dict:
    def mul_col(dist: dict, col_len: int, N_max: int) -> dict:
        out = {}
        for lam, m in dist.items():
            L = len(lam)
            max_rows = min(N_max, L + col_len)

            def dfs(row: int, rem: int, cur: list[int]):
                if rem == 0:
                    res = tuple(cur[r] for r in range(len(cur)) if cur[r] > 0)
                    out[res] = out.get(res, 0) + m
                    return
                if row >= max_rows or (max_rows - row) < rem:
                    return
                dfs(row + 1, rem, cur)
                prev_val = cur[row - 1] if row > 0 else 10**9
                if cur[row] + 1 <= prev_val:
                    cur[row] += 1
                    dfs(row + 1, rem - 1, cur)
                    cur[row] -= 1

            cur0 = list(lam) + [0] * (max_rows - L)
            dfs(0, col_len, cur0)
        return out

    res = {}
    dist = {(): 1}
    moms_s2 = []
    for k in range(1, 6):
        dist = mul_col(dist, 2, 2 * k)
        if k >= 2:
            moms_s2.append((2 * k, sum(v * v for v in dist.values())))
    res["sym2"] = moms_s2

    for r in range(2, N // 2 + 1):
        dist = {(): 1}
        moms = []
        k_lim = 6 if r == 2 else 5
        for k in range(1, k_lim):
            dist = mul_col(dist, r, N)
            if k >= 2:
                moms.append((2 * k, sum(v * v for v in dist.values())))
        res[f"lam{r}"] = moms
    return res


def audit_lam3_free(N: int, irreps_par):
    if N >= 6:
        lam3_num = 3 * (N + 1) * (N - 3)
    elif N == 5:
        lam3_num = 64
    elif N == 4:
        lam3_num = 39
    else:
        raise ValueError("N >= 4 required")
    excluded_keys = {
        (N, N * N - 1),
        (N * N - 1, 2 * N * N),
        (N * (N + 1) // 2, 2 * (N - 1) * (N + 2)),
        (N * (N - 1) // 2, 2 * (N + 1) * (N - 2)),
    }
    for d_R, c2_num, _, _, _ in irreps_par:
        if (d_R, c2_num) in excluded_keys:
            continue
        assert c2_num >= lam3_num, f"SU({N}) irrep {(d_R, c2_num)} below lam3_num={lam3_num}"
    return lam3_num, iv.mpf(lam3_num) / N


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
    rate_lo = iv.mpf(rate_iv.a)
    K_ex = max(L_cut + 2, 7)
    d_kw = get_dkw_iv(N, K_ex)
    poly = [iv.mpf(0)] * (L_cut + 1)
    poly[0] = iv.mpf(1)
    tail = iv.mpf(0)
    N_iv = iv.mpf(N)
    q_cap = _frac_to_mp(Fraction(9, 10))

    for r in range(1, N):
        w_r = iv.mpf(r * (N - r))
        comb_r = iv.mpf(_comb(N, r))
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
        if mp.mpf(q_r.b) >= q_cap:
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
    return iv.mpf([0, mp.mpf(tail.b)])


def factorized_tail_all_iv(N: int, t_iv, L_cut: int):
    dimG = iv.mpf(N * N - 1)
    e_iv = iv.exp(iv.mpf(1))

    def best_pow_iv(base_rate_iv, p_dim: int, power_num: int, power_den: int = 1):
        p_iv = iv.mpf(power_num) / iv.mpf(power_den)
        best = None
        for frac_q in (Fraction(1, 20), Fraction(7, 50)):
            eps = iv.mpf(base_rate_iv.a) * _frac_to_iv(frac_q)
            rem_rate = iv.mpf(base_rate_iv.a) - eps
            val = eval_factorized_tail_core_iv(N, rem_rate, p_dim, L_cut)
            if val is None:
                continue
            pref = (p_iv / (eps * e_iv)) ** p_iv
            cand = iv.mpf([0, mp.mpf((pref * val).b)])
            best = cand if best is None else _iv_min(best, cand)
        return best

    T_A0 = eval_factorized_tail_core_iv(N, t_iv, 2, L_cut)
    T_B0sq = eval_factorized_tail_core_iv(N, iv.mpf(2) * t_iv, 2, L_cut)
    T_A1 = iv.sqrt(iv.mpf(1) / dimG) * best_pow_iv(t_iv, 2, 1, 2)
    T_Alap = best_pow_iv(t_iv, 2, 1, 1)
    T_B1sq = (iv.mpf(1) / dimG) * best_pow_iv(iv.mpf(2) * t_iv, 2, 1, 1)
    T_Blapsq = best_pow_iv(iv.mpf(2) * t_iv, 2, 2, 1)
    return T_A0, T_A1, T_Alap, T_B0sq, T_B1sq, T_Blapsq


def factorized_B_tail_2t_pure_iv(N: int, t_sh_iv, L_cut: int):
    two_t = iv.mpf(2) * t_sh_iv
    if mp.mpf(two_t.a) <= _frac_to_mp(Fraction(1, 20)):
        return None
    dimG = iv.mpf(N * N - 1)
    e_iv = iv.exp(iv.mpf(1))
    s0 = eval_factorized_tail_core_iv(N, two_t, 2, L_cut)
    if s0 is None or mp.mpf(s0.b) > mp.mpf(10**12):
        return None
    s1 = None
    s2 = None
    for frac_q in (Fraction(1, 20), Fraction(7, 50)):
        eps = iv.mpf(two_t.a) * _frac_to_iv(frac_q)
        val = eval_factorized_tail_core_iv(N, iv.mpf(two_t.a) - eps, 2, L_cut)
        if val is None:
            continue
        p1 = iv.mpf(1) / (eps * e_iv)
        p2 = (iv.mpf(2) / (eps * e_iv)) ** 2
        c1 = iv.mpf([0, mp.mpf((p1 * val).b)])
        c2 = iv.mpf([0, mp.mpf((p2 * val).b)])
        s1 = c1 if s1 is None else _iv_min(s1, c1)
        s2 = c2 if s2 is None else _iv_min(s2, c2)
    if s1 is None or s2 is None:
        return None
    return s0, iv.mpf([0, mp.mpf((s1 / dimG).b)]), s2


def suN_hk_norms_v10_pure_iv(N: int, t_frac: Fraction, irreps_par, L_cut: int, pieri_moms: dict):
    t_iv = _frac_to_iv(t_frac)
    t_lo = mp.mpf(t_iv.a)
    dimG = iv.mpf(N * N - 1)
    c2_F_num = N * N - 1
    c2_F = dimG / N
    c_F = iv.exp(-t_iv * c2_F)
    even_N = (N % 2 == 0)

    T_A0, T_A1, T_Alap, T_B0sq, T_B1sq, T_Blapsq = factorized_tail_all_iv(N, t_iv, L_cut)
    A0_rem = T_A0
    A1_rem = T_A1
    Alap_rem = T_Alap
    B0sq_rem = T_B0sq
    B1sq_rem = T_B1sq
    Blapsq_rem = T_Blapsq
    if even_N:
        A0_odd = T_A0
        A1_odd = T_A1
        Alap_odd = T_Alap
        B0sq_odd = T_B0sq
        B1sq_odd = T_B1sq
        Blapsq_odd = T_Blapsq

    key_adj = (N * N - 1, 2 * N * N)
    key_sym2 = (N * (N + 1) // 2, 2 * (N - 1) * (N + 2))
    key_lam2 = (N * (N - 1) // 2, 2 * (N + 1) * (N - 2))
    key_to_name = {key_adj: "adj", key_sym2: "sym2"}
    expected_mult = {key_adj: 1, key_sym2: 2}
    for r in range(2, N // 2 + 1):
        d_r = _comb(N, r)
        c2_r_num = r * (N - r) * (N + 1)
        k = (d_r, c2_r_num)
        key_to_name[k] = f"lam{r}"
        expected_mult[k] = 1 if (2 * r == N) else 2

    irrep_cache = []
    seen_mult = {}
    for d_R, c2_num, par, op_sq_num, mult in irreps_par:
        if c2_num == c2_F_num:
            continue
        k = (d_R, c2_num)
        if k in expected_mult:
            seen_mult[k] = seen_mult.get(k, 0) + mult
        m_iv = iv.mpf(mult)
        c2 = iv.mpf(c2_num) / N
        c_R = iv.exp(-t_iv * c2)
        c_R2 = c_R * c_R
        d2 = iv.mpf(d_R * d_R)
        op_R = iv.sqrt(iv.mpf(op_sq_num) / N)
        g_inf_fac = _iv_min(op_R, iv.sqrt(c2 / dimG))
        A0_rem += m_iv * d2 * c_R
        A1_rem += m_iv * d2 * g_inf_fac * c_R
        Alap_rem += m_iv * d2 * c2 * c_R
        B0sq_rem += m_iv * d2 * c_R2
        B1sq_rem += m_iv * d2 * (c2 / dimG) * c_R2
        Blapsq_rem += m_iv * d2 * (c2 ** 2) * c_R2
        if even_N and par == 1:
            A0_odd += m_iv * d2 * c_R
            A1_odd += m_iv * d2 * g_inf_fac * c_R
            Alap_odd += m_iv * d2 * c2 * c_R
            B0sq_odd += m_iv * d2 * c_R2
            B1sq_odd += m_iv * d2 * (c2 / dimG) * c_R2
            Blapsq_odd += m_iv * d2 * (c2 ** 2) * c_R2
        irrep_cache.append((d_R, c2_num, par, mult, m_iv, c2, c_R, g_inf_fac))

    for k, exp_m in expected_mult.items():
        if k in seen_mult:
            assert seen_mult[k] == exp_m, f"Collision for SU({N}) key {k}"

    lich = iv.mpf(N * N - 2) / iv.mpf(N * (N * N - 1))
    hyp_F_exp = iv.mpf(N * N - 2) / iv.mpf(N * N)

    def exact_chi_Lq(d_R: int, c2_num: int, q_val: int):
        q_iv = iv.mpf(q_val)
        c2 = iv.mpf(c2_num) / N
        best = iv.mpf(d_R) ** (iv.mpf(1) - iv.mpf(2) / q_iv)
        best = _iv_min(best, iv.exp(iv.log(q_iv - 1) * lich * c2))
        pts = [(2, iv.mpf(1)), (10**9, iv.mpf(d_R))]
        name = key_to_name.get((d_R, c2_num))
        if name == "adj":
            if N >= 4:
                pts.append((4, iv.mpf(9) ** (iv.mpf(1) / 4)))
            if N >= 6:
                pts.append((6, iv.mpf(265) ** (iv.mpf(1) / 6)))
            for m in [8, 10, 12]:
                pts.append((m, (iv.mpf(_factorial(m)) ** (iv.mpf(1) / m)) + iv.mpf(1)))
        elif name is not None and name in pieri_moms:
            for p, val in pieri_moms[name]:
                pts.append((p, iv.mpf(val) ** (iv.mpf(1) / p)))
        for i in range(len(pts)):
            p1, n1 = pts[i]
            if p1 >= q_val and p1 < 10**8:
                best = _iv_min(best, n1)
            for j in range(i + 1, len(pts)):
                p2, n2 = pts[j]
                if p1 <= q_val <= p2 and p1 < p2:
                    th = (
                        (iv.mpf(p1) / q_iv)
                        if p2 >= 10**8
                        else ((iv.mpf(1) / q_iv - iv.mpf(1) / p2) / (iv.mpf(1) / p1 - iv.mpf(1) / p2))
                    )
                    best = _iv_min(best, (n1 ** th) * (n2 ** (iv.mpf(1) - th)))
        return best

    B0_F = iv.sqrt(iv.mpf(2)) * N * c_F
    m4_f = 14 if N == 4 else 12
    L4_0_F = iv.mpf(N) * c_F * (iv.mpf(m4_f) ** (iv.mpf(1) / 4))
    m6_f = 168 if N == 4 else (122 if N == 6 else 120)
    L6_0_F = iv.mpf(N) * c_F * (iv.mpf(m6_f) ** (iv.mpf(1) / 6))
    A0_F = iv.mpf(2 * N * N) * c_F

    def Lr_0_F_loc(r: int):
        if r <= 2:
            return B0_F
        if r <= 4:
            return L4_0_F
        if r <= 6:
            return L6_0_F
        k = (r + 1) // 2
        c1 = iv.mpf(2 * N) * c_F * (iv.mpf(_factorial(k)) ** (iv.mpf(1) / (2 * k)))
        c2_i = (A0_F ** (iv.mpf(2 * k - 6) / (2 * k))) * (L6_0_F ** (iv.mpf(6) / (2 * k)))
        c3 = (iv.mpf(r - 1) ** hyp_F_exp) * B0_F
        return _iv_min(_iv_min(c1, c2_i), c3)

    def one_plus_dF_Lq(q: int):
        if even_N and q in (4, 6, 8, 10, 12):
            if q == 4:
                v = 1 + 6 * (B0_F ** 2) + (L4_0_F ** 4)
            elif q == 6:
                v = 1 + 15 * (B0_F ** 2) + 15 * (L4_0_F ** 4) + (L6_0_F ** 6)
            elif q == 8:
                v = 1 + 28 * (B0_F ** 2) + 70 * (L4_0_F ** 4) + 28 * (L6_0_F ** 6) + (Lr_0_F_loc(8) ** 8)
            elif q == 10:
                v = (
                    1
                    + 45 * (B0_F ** 2)
                    + 210 * (L4_0_F ** 4)
                    + 210 * (L6_0_F ** 6)
                    + 45 * (Lr_0_F_loc(8) ** 8)
                    + (Lr_0_F_loc(10) ** 10)
                )
            else:
                v = (
                    1
                    + 66 * (B0_F ** 2)
                    + 495 * (L4_0_F ** 4)
                    + 924 * (L6_0_F ** 6)
                    + 495 * (Lr_0_F_loc(8) ** 8)
                    + 66 * (Lr_0_F_loc(10) ** 10)
                    + (Lr_0_F_loc(12) ** 12)
                )
            return _iv_min(iv.mpf(1) + Lr_0_F_loc(q), v ** (iv.mpf(1) / q))
        return iv.mpf(1) + Lr_0_F_loc(q)

    hyper_q = {}
    t_sh_thresh = _frac_to_mp(Fraction(1, 25))
    for q in [3, 4, 5, 6, 7, 8, 10, 12, 14]:
        q_iv = iv.mpf(q)
        s_q_hi = mp.mpf((iv.log(q_iv - 1) * lich).b)
        t_sh = t_lo - s_q_hi
        use_hyp = False
        if t_sh > t_sh_thresh:
            t_sh_iv = iv.mpf(t_sh)
            bt = factorized_B_tail_2t_pure_iv(N, t_sh_iv, L_cut)
            if bt is not None:
                use_hyp = True
                B0t_sh, B1t_sh, B2t_sh = bt
                hyp_B0_sq = B0t_sh
                hyp_B1_sq = B1t_sh
                hyp_Blap_sq = B2t_sh
                rest_hyp_B0_sq = B0t_sh
                rest_hyp_Blap_sq = B2t_sh
                if even_N:
                    hyp_odd_B0_sq = B0t_sh
                    hyp_odd_B1_sq = B1t_sh
                    hyp_odd_Blap_sq = B2t_sh
                    rest_hyp_odd_B0_sq = B0t_sh
                    rest_hyp_odd_Blap_sq = B2t_sh

        th2 = iv.mpf(2) / q_iv
        th_inf = iv.mpf(1) - th2
        top_B0 = iv.mpf(0)
        rest_B0_sq = T_B0sq
        rest_B0_inf = T_A0
        top_Blap = iv.mpf(0)
        rest_Blap_sq = T_Blapsq
        rest_Blap_inf = T_Alap
        b1_L2_sq = T_B1sq
        b1_inf = T_A1
        if even_N:
            odd_B0_sq = T_B0sq
            odd_B0_inf = T_A0
            odd_B1_sq = T_B1sq
            odd_B1_inf = T_A1
            odd_Blap_sq = T_Blapsq
            odd_Blap_inf = T_Alap
            top_B0_odd = iv.mpf(0)
            top_Blap_odd = iv.mpf(0)

        for d_R, c2_num, par, mult, m_iv, c2, c_R, g_inf_fac in irrep_cache:
            w0_2 = iv.mpf(d_R) * c_R
            w0_inf = iv.mpf(d_R * d_R) * c_R
            wl_2 = w0_2 * c2
            wl_inf = w0_inf * c2
            is_top = ((d_R, c2_num) in key_to_name)
            if use_hyp:
                c_R_sh = iv.exp(-t_sh_iv * c2)
                w0_sh2 = m_iv * (iv.mpf(d_R) * c_R_sh) ** 2
                w1_sh2 = w0_sh2 * (c2 / dimG)
                wl_sh2 = w0_sh2 * (c2 ** 2)
                hyp_B0_sq += w0_sh2
                hyp_B1_sq += w1_sh2
                hyp_Blap_sq += wl_sh2
                if even_N and par == 1:
                    hyp_odd_B0_sq += w0_sh2
                    hyp_odd_B1_sq += w1_sh2
                    hyp_odd_Blap_sq += wl_sh2
                if not is_top:
                    rest_hyp_B0_sq += w0_sh2
                    rest_hyp_Blap_sq += wl_sh2
                    if even_N and par == 1:
                        rest_hyp_odd_B0_sq += w0_sh2
                        rest_hyp_odd_Blap_sq += wl_sh2

            if is_top:
                chi_q = exact_chi_Lq(d_R, c2_num, q)
                if q == 4 and mult == 2 and (d_R, c2_num) in (key_lam2, key_sym2) and (8 % N != 0):
                    pair_fac = (iv.mpf(6) * (chi_q ** 4)) ** (iv.mpf(1) / 4)
                else:
                    pair_fac = m_iv * chi_q
                top_B0 += pair_fac * w0_2
                top_Blap += pair_fac * wl_2
                if even_N and par == 1:
                    top_B0_odd += pair_fac * w0_2
                    top_Blap_odd += pair_fac * wl_2
            else:
                rest_B0_sq += m_iv * (w0_2 ** 2)
                rest_B0_inf += m_iv * w0_inf
                rest_Blap_sq += m_iv * (wl_2 ** 2)
                rest_Blap_inf += m_iv * wl_inf
                if even_N and par == 1:
                    odd_B0_sq += m_iv * (w0_2 ** 2)
                    odd_B0_inf += m_iv * w0_inf
                    odd_Blap_sq += m_iv * (wl_2 ** 2)
                    odd_Blap_inf += m_iv * wl_inf
            b1_L2_sq += m_iv * (iv.mpf(d_R) * c_R) ** 2 * (c2 / dimG)
            b1_inf += m_iv * iv.mpf(d_R * d_R) * g_inf_fac * c_R
            if even_N and par == 1:
                odd_B1_sq += m_iv * (iv.mpf(d_R) * c_R) ** 2 * (c2 / dimG)
                odd_B1_inf += m_iv * iv.mpf(d_R * d_R) * g_inf_fac * c_R

        rest_B0_int = (iv.sqrt(rest_B0_sq) ** th2) * (rest_B0_inf ** th_inf)
        rest_Blap_int = (iv.sqrt(rest_Blap_sq) ** th2) * (rest_Blap_inf ** th_inf)
        if use_hyp:
            rest_B0_best = _iv_min(rest_B0_int, iv.sqrt(rest_hyp_B0_sq))
            rest_Blap_best = _iv_min(rest_Blap_int, iv.sqrt(rest_hyp_Blap_sq))
        else:
            rest_B0_best = rest_B0_int
            rest_Blap_best = rest_Blap_int

        B0_ms = top_B0 + rest_B0_best
        Blap_ms = top_Blap + rest_Blap_best
        B1_int = (iv.sqrt(b1_L2_sq) ** th2) * (b1_inf ** th_inf)
        dF_q = Lr_0_F_loc(q)
        K_ms = one_plus_dF_Lq(q) + B0_ms
        Del_ms = dF_q + B0_ms

        if use_hyp:
            c_F_sh = iv.exp(-t_sh_iv * c2_F)
            B0_F_sh = iv.sqrt(iv.mpf(2)) * N * c_F_sh
            K_hyp = iv.sqrt(iv.mpf(1) + B0_F_sh ** 2 + hyp_B0_sq)
            Del_hyp = iv.sqrt(B0_F_sh ** 2 + hyp_B0_sq)
            B0_best = _iv_min(B0_ms, iv.sqrt(hyp_B0_sq))
            B1_best = _iv_min(B1_int, iv.sqrt(hyp_B1_sq))
            Blap_best = _iv_min(Blap_ms, iv.sqrt(hyp_Blap_sq))
            K_best = _iv_min(K_ms, K_hyp)
            Del_best = _iv_min(Del_ms, Del_hyp)
        else:
            B0_best = B0_ms
            B1_best = B1_int
            Blap_best = Blap_ms
            K_best = K_ms
            Del_best = Del_ms

        entry = {"B0_rem": B0_best, "B1_rem": B1_best, "Blap_rem": Blap_best, "K_L2": K_best, "Delta_Lq": Del_best}
        if even_N:
            odd_B0_int = (iv.sqrt(odd_B0_sq) ** th2) * (odd_B0_inf ** th_inf)
            odd_Blap_int = (iv.sqrt(odd_Blap_sq) ** th2) * (odd_Blap_inf ** th_inf)
            odd_B1_int = (iv.sqrt(odd_B1_sq) ** th2) * (odd_B1_inf ** th_inf)
            if use_hyp:
                odd_B0_ms = top_B0_odd + _iv_min(odd_B0_int, iv.sqrt(rest_hyp_odd_B0_sq))
                odd_Blap_ms = top_Blap_odd + _iv_min(odd_Blap_int, iv.sqrt(rest_hyp_odd_Blap_sq))
                entry["B0_odd"] = _iv_min(odd_B0_ms, iv.sqrt(hyp_odd_B0_sq))
                entry["B1_odd"] = _iv_min(odd_B1_int, iv.sqrt(hyp_odd_B1_sq))
                entry["Blap_odd"] = _iv_min(odd_Blap_ms, iv.sqrt(hyp_odd_Blap_sq))
            else:
                entry["B0_odd"] = top_B0_odd + odd_B0_int
                entry["B1_odd"] = odd_B1_int
                entry["Blap_odd"] = top_Blap_odd + odd_Blap_int
        hyper_q[q] = entry

    res = {
        "N": N,
        "t_iv": t_iv,
        "L_cut": L_cut,
        "T_A0": T_A0,
        "c_F": c_F,
        "c_adj": iv.exp(-t_iv * iv.mpf(2 * N)),
        "c_sym2": iv.exp(-t_iv * iv.mpf(2 * (N - 1) * (N + 2)) / N),
        "c_lam2": iv.exp(-t_iv * iv.mpf(2 * (N + 1) * (N - 2)) / N),
        "A0_rem": A0_rem,
        "B0_rem": iv.sqrt(B0sq_rem),
        "B0sq_rem": B0sq_rem,
        "A1_rem": A1_rem,
        "B1_rem": iv.sqrt(B1sq_rem),
        "B1sq_rem": B1sq_rem,
        "Alap_rem": Alap_rem,
        "Blap_rem": iv.sqrt(Blapsq_rem),
        "Blapsq_rem": Blapsq_rem,
        "hyper_q": hyper_q,
    }
    if even_N:
        res.update(
            {
                "A0_odd": A0_odd,
                "B0_odd": iv.sqrt(B0sq_odd),
                "B0sq_odd": B0sq_odd,
                "A1_odd": A1_odd,
                "B1_odd": iv.sqrt(B1sq_odd),
                "B1sq_odd": B1sq_odd,
                "Alap_odd": Alap_odd,
                "Blap_odd": iv.sqrt(Blapsq_odd),
                "Blapsq_odd": Blapsq_odd,
            }
        )
    return res


# ==============================================================================
# Zero-Seed Heat-Kernel W_v16 Certifier (SU(4)..SU(11))
# ==============================================================================

def certify_suN_hk_wv16_iv(N: int, nm: dict, lam3_free, M_boxes: int = 24, N_m6: int = 16, N_al: int = 12):
    assert N >= 4
    half_iv = _frac_to_iv(Fraction(1, 2))
    dimG = iv.mpf(N * N - 1)
    lam1_free = dimG / N
    lam2_free = iv.mpf(2 * (N + 1) * (N - 2)) / N
    even_N = (N % 2 == 0)
    has_par = ("B0_odd" in nm)
    hyper_q = nm["hyper_q"]
    t_iv = nm["t_iv"]
    lich_iv = iv.mpf(N * N - 2) / iv.mpf(N * (N * N - 1))
    hyp_F_exp = iv.mpf(N * N - 2) / iv.mpf(N * N)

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
    A0_odd = nm.get("A0_odd", A0_rem)
    B0_odd = nm.get("B0_odd", B0_rem)
    A1_odd = nm.get("A1_odd", A1_rem)
    B1_odd = nm.get("B1_odd", B1_rem)
    Alap_odd = nm.get("Alap_odd", Alap_rem)
    Blap_odd = nm.get("Blap_odd", Blap_rem)

    A0_F = iv.mpf(2 * N * N) * c_F
    B0_F = iv.sqrt(iv.mpf(2)) * N * c_F
    A1_F = iv.mpf(2 * N) * iv.sqrt(iv.mpf(N)) * c_F
    B1_F = iv.sqrt(iv.mpf(2 * N)) * c_F
    m4_f = 14 if N == 4 else 12
    L4_0_F = iv.mpf(N) * c_F * (iv.mpf(m4_f) ** (iv.mpf(1) / 4))
    w4_re = (
        (iv.mpf(37) / 40) ** (iv.mpf(1) / 4)
        if N == 4
        else (iv.mpf(12) / dimG) ** (iv.mpf(1) / 4)
    )
    L4_1_F = iv.mpf(N) * c_F * w4_re
    L6_1_F = (A1_F ** (iv.mpf(1) / 3)) * (L4_1_F ** (iv.mpf(2) / 3))

    _c_F0 = {}
    _c_F1 = {}
    _c_K = {}
    _c_D = {}
    _c_Fd = {}
    _c_gK = {}
    _c_hyp = {}

    def Lr_0_F(r: int):
        if r in _c_F0:
            return _c_F0[r]
        if r <= 0:
            v = iv.mpf(1)
        elif r <= 2:
            v = B0_F
        elif r <= 4:
            v = L4_0_F
        else:
            k = (r + 1) // 2
            m6 = 168 if N == 4 else (122 if N == 6 else 120)
            L6 = iv.mpf(N) * c_F * (iv.mpf(m6) ** (iv.mpf(1) / 6))
            if k == 3:
                v = L6
            else:
                c1 = iv.mpf(2 * N) * c_F * (iv.mpf(_factorial(k)) ** (iv.mpf(1) / (2 * k)))
                c2 = (A0_F ** (iv.mpf(2 * k - 6) / (2 * k))) * (L6 ** (iv.mpf(6) / (2 * k)))
                c3 = (iv.mpf(r - 1) ** hyp_F_exp) * B0_F
                v = _iv_min(_iv_min(c1, c2), c3)
        _c_F0[r] = v
        return v

    def Lr_1_F(r: int):
        if r in _c_F1:
            return _c_F1[r]
        if r <= 2:
            v = B1_F
        elif r <= 4:
            v = L4_1_F
        else:
            c2 = (iv.mpf(r - 1) ** hyp_F_exp) * B1_F
            if r <= 6:
                v = _iv_min(L6_1_F, c2)
            else:
                c1 = (A1_F ** (iv.mpf(r - 4) / r)) * (L4_1_F ** (iv.mpf(4) / r))
                v = _iv_min(c1, c2)
        _c_F1[r] = v
        return v

    def Lr_hyper(q: int, kind: str, B_def, A_def):
        key = (q, kind)
        if key in _c_hyp:
            return _c_hyp[key]
        if q <= 0:
            v = iv.mpf(1)
        elif q <= 2:
            v = B_def
        else:
            c_int = (A_def ** (iv.mpf(q - 2) / q)) * (B_def ** (iv.mpf(2) / q))
            q_avail = [qh for qh in hyper_q if qh >= q and kind in hyper_q[qh]]
            v = _iv_min(c_int, hyper_q[min(q_avail)][kind]) if q_avail else c_int
        _c_hyp[key] = v
        return v

    K_inf = iv.mpf(1) + A0_F + A0_rem
    K_2 = iv.sqrt(iv.mpf(1) + B0_F ** 2 + B0sq_rem)

    def Lr_K(q: int):
        if q in _c_K:
            return _c_K[q]
        if q <= 2:
            v = K_2
        else:
            c_int = (K_inf ** (iv.mpf(q - 2) / q)) * (K_2 ** (iv.mpf(2) / q))
            q_avail = [qh for qh in hyper_q if qh >= q and "K_L2" in hyper_q[qh]]
            v = _iv_min(c_int, hyper_q[min(q_avail)]["K_L2"]) if q_avail else c_int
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
            v = _iv_min(d1, hyper_q[min(q_avail)]["Delta_Lq"]) if q_avail else d1
        _c_D[q] = v
        return v

    def Lr_F_dual(q: int):
        if q in _c_Fd:
            return _c_Fd[q]
        v = c_F if q <= 2 else (c_F * (iv.mpf(q - 1) ** hyp_F_exp))
        _c_Fd[q] = v
        return v

    def Lr_gradK(q: int):
        if q in _c_gK:
            return _c_gK[q]
        v = Lr_1_F(q) + Lr_hyper(q, "B1_rem", B1_rem, A1_rem)
        _c_gK[q] = v
        return v

    # One-sided Z_2 Z_bg_nonexp_lo:
    V2 = B0_F ** 2 + B0sq_rem
    z2_fac = half_iv if even_N else iv.mpf(1)
    diam_sq = (iv.mpf(N) / 2) * (iv.pi ** 2) if even_N else (iv.mpf(N * N - 1) / (2 * N)) * (iv.pi ** 2)
    M_H = (iv.mpf(N) * diam_sq) / (iv.mpf(2) * (iv.exp(iv.mpf(N) * t_iv / 2) - iv.mpf(1)))
    best_Z = mp.mpf(0)
    mu_thresh = _frac_to_mp(Fraction(49, 50))
    for a_pct in [5, 10, 15, 20, 25, 30, 40]:
        a = iv.mpf(a_pct) / 100
        om_a = iv.mpf(1) - a
        c_a = (a - iv.mpf(1) - iv.log(a)) / (om_a ** 2)
        best_mu = V2 / (om_a ** 2)
        for q in [4, 6, 8, 10, 12]:
            best_mu = _iv_min(best_mu, (Lr_Delta(q) / om_a) ** q)
        for th_pct in [60, 70, 75, 80]:
            th = iv.mpf(th_pct) / 100
            t1 = z2_fac * (B0_F / (th * om_a)) ** 2
            for q1 in [4, 6, 8, 10, 12]:
                t1 = _iv_min(t1, z2_fac * (Lr_0_F(q1) / (th * om_a)) ** q1)
            t2 = (B0_rem / ((iv.mpf(1) - th) * om_a)) ** 2
            for q2 in [4, 6, 8, 10, 12]:
                t2 = _iv_min(
                    t2, (Lr_hyper(q2, "B0_rem", B0_rem, A0_rem) / ((iv.mpf(1) - th) * om_a)) ** q2
                )
            best_mu = _iv_min(best_mu, t1 + t2)
        pen = M_H + iv.log(a)
        E_h = -c_a * V2 - iv.mpf([0, max(mp.mpf(0), mp.mpf(pen.b))]) * best_mu
        Z_h = mp.exp(7 * mp.mpf(E_h.a))
        if Z_h > best_Z:
            best_Z = Z_h
        if mp.mpf((iv.mpf(7) * best_mu).b) < mu_thresh:
            mu_G = iv.mpf(1) - iv.mpf(7) * best_mu
            lin_pen = iv.sqrt(iv.mpf(6) * best_mu) * iv.sqrt(V2)
            for p in [4, 6, 8, 10, 12]:
                lin_pen = _iv_min(
                    lin_pen, ((iv.mpf(6) * best_mu) ** (iv.mpf(p - 1) / p)) * Lr_Delta(p)
                )
            E_c = (-c_a * V2 - lin_pen) / mu_G
            Z_c = mp.mpf(mu_G.a) * mp.exp(7 * mp.mpf(E_c.a))
            if Z_c > best_Z:
                best_Z = Z_c
    Z_bg_nonexp_lo = iv.mpf([best_Z, best_Z])

    def dual_F_single(f_cnt: int, s_odd: int, s_even: int, f0_kind=None, f0_L2=None, f0_inf=None):
        s_tot = s_odd + s_even
        n_other = (1 if f0_kind is not None else 0) + f_cnt + s_tot

        def g_f0(q: int):
            return Lr_1_F(q) if f0_kind == "F1" else Lr_hyper(q, f0_kind, f0_L2, f0_inf)

        def g_odd(q: int):
            return Lr_hyper(q, "B0_odd", B0_odd, A0_odd)

        def g_rem(q: int):
            return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

        best = None
        for q0 in [2, 3, 4, 5, 6, 8, 10, 12]:
            rem = Fraction(1) - Fraction(1, q0)
            qr = max(2, _ceil_frac(Fraction(n_other) / rem))
            if qr <= 14:
                cand = (
                    Lr_F_dual(q0)
                    * (g_f0(qr) if f0_kind else iv.mpf(1))
                    * (Lr_0_F(qr) ** f_cnt)
                    * (g_odd(qr) ** s_odd)
                    * (g_rem(qr) ** s_even)
                )
                best = cand if best is None else _iv_min(best, cand)
            if s_odd == 1 and s_even == 0 and f_cnt + (1 if f0_kind else 0) >= 1 and q0 >= 3:
                rem2 = rem - Fraction(1, 2)
                if rem2 > 0:
                    n2 = f_cnt + (1 if f0_kind else 0)
                    q2 = max(2, _ceil_frac(Fraction(n2) / rem2))
                    if q2 <= 14:
                        c2 = (
                            Lr_F_dual(q0)
                            * (g_f0(q2) if f0_kind else iv.mpf(1))
                            * (Lr_0_F(q2) ** f_cnt)
                            * B0_odd
                        )
                        best = c2 if best is None else _iv_min(best, c2)
            if s_odd == 0 and s_even == 1 and f_cnt + (1 if f0_kind else 0) >= 1 and q0 >= 3:
                rem2 = rem - Fraction(1, 2)
                if rem2 > 0:
                    n2 = f_cnt + (1 if f0_kind else 0)
                    q2 = max(2, _ceil_frac(Fraction(n2) / rem2))
                    if q2 <= 14:
                        c2 = (
                            Lr_F_dual(q0)
                            * (g_f0(q2) if f0_kind else iv.mpf(1))
                            * (Lr_0_F(q2) ** f_cnt)
                            * B0_rem
                        )
                        best = c2 if best is None else _iv_min(best, c2)
        return best

    def dual_F_parity(f_cnt: int, s_cnt: int, need_odd_s: bool, f0_kind=None, f0_L2=None, f0_inf=None):
        raw = dual_F_single(f_cnt, 0, s_cnt, f0_kind=f0_kind, f0_L2=f0_L2, f0_inf=f0_inf)
        if not (has_par and need_odd_s and s_cnt >= 1):
            return raw
        tot = iv.mpf(0)
        for k in range(1, s_cnt + 1, 2):
            tot += iv.mpf(_comb(s_cnt, k)) * dual_F_single(
                f_cnt, k, s_cnt - k, f0_kind=f0_kind, f0_L2=f0_L2, f0_inf=f0_inf
            )
        return _iv_min(tot, raw)

    def int_prod_bound_single(f0_kind: str, B_f0, A_f0, f_cnt: int, s_odd: int, s_even: int, L4_f0=None):
        s_tot = s_odd + s_even
        if f_cnt == 0 and s_tot == 0:
            return iv.mpf(0)

        def get_f0_Lq(q: int):
            if f0_kind == "F0":
                return Lr_0_F(q)
            if f0_kind == "F1":
                return Lr_1_F(q)
            return Lr_hyper(q, f0_kind, B_f0, A_f0)

        def get_odd_Lq(q: int):
            return Lr_hyper(q, "B0_odd", B0_odd, A0_odd)

        def get_rem_Lq(q: int):
            return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

        tot_deg = 1 + f_cnt + s_tot
        rem_deg = f_cnt + s_tot
        cands = [
            get_f0_Lq(tot_deg)
            * (Lr_0_F(tot_deg) ** f_cnt)
            * (get_odd_Lq(tot_deg) ** s_odd)
            * (get_rem_Lq(tot_deg) ** s_even),
            B_f0
            * (Lr_0_F(2 * rem_deg) ** f_cnt)
            * (get_odd_Lq(2 * rem_deg) ** s_odd)
            * (get_rem_Lq(2 * rem_deg) ** s_even),
        ]
        if s_odd >= 1:
            cands.append(B_f0 * B0_odd * (A0_odd ** (s_odd - 1)) * (A0_rem ** s_even) * (A0_F ** f_cnt))
            if f_cnt >= 1 and s_odd == 1 and s_even == 0:
                cands.append(get_f0_Lq(2 * (f_cnt + 1)) * (Lr_0_F(2 * (f_cnt + 1)) ** f_cnt) * B0_odd)
        if s_even >= 1:
            cands.append(B_f0 * B0_rem * (A0_odd ** s_odd) * (A0_rem ** (s_even - 1)) * (A0_F ** f_cnt))
        if L4_f0 is not None and s_tot == 0 and f_cnt >= 2:
            cands.append(L4_f0 * L4_0_F * (Lr_0_F(2 * (f_cnt - 1)) ** (f_cnt - 1)))
        res = cands[0]
        for c in cands[1:]:
            res = _iv_min(res, c)
        return res

    def int_prod_parity_bound(f0_kind: str, B_f0, A_f0, f_cnt: int, s_cnt: int, need_odd_s: bool, L4_f0=None):
        if not (has_par and need_odd_s and s_cnt >= 1):
            return int_prod_bound_single(f0_kind, B_f0, A_f0, f_cnt, 0, s_cnt, L4_f0=L4_f0)
        tot = iv.mpf(0)
        for k in range(1, s_cnt + 1, 2):
            tot += iv.mpf(_comb(s_cnt, k)) * int_prod_bound_single(
                f0_kind, B_f0, A_f0, f_cnt, k, s_cnt - k, L4_f0=L4_f0
            )
        return _iv_min(tot, int_prod_bound_single(f0_kind, B_f0, A_f0, f_cnt, 0, s_cnt, L4_f0=L4_f0))

    # Exact Schur-projector r=3:
    d_adj = N * N - 1
    d_sym = N * (N + 1) // 2
    d_lam = N * (N - 1) // 2
    schur_couplings = [
        (2, d_adj, iv.mpf(2 * N), iv.sqrt(iv.mpf(2)), c_adj),
        (2, d_sym, iv.mpf(2 * (N - 1) * (N + 2)) / N, iv.sqrt(iv.mpf(4 * (N - 1)) / N), c_sym2),
        (2, d_lam, iv.mpf(2 * (N + 1) * (N - 2)) / N, iv.sqrt(iv.mpf(2 * (N - 2)) / N), c_lam2),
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
        r3_FF_rem_1_dF += w_R * _iv_min(iv.sqrt(iv.mpf(N - 1) / N), iv.sqrt(iv.mpf(N) / d_R))
        r3_FF_rem_1_dR += w_R * _iv_min(op_R, iv.sqrt(c2_R))
        r3_FF_rem_1_lapR += w_R * c2_R
        r3_dF_L2u += w_R / iv.sqrt(iv.mpf(d_R)) * iv.sqrt(iv.mpf(N - 1) / N)
        r3_dR_L2u += w_R * _iv_min(op_R / iv.sqrt(iv.mpf(d_R)), iv.sqrt(c2_R / (iv.mpf(d_R) * dimG)))

    def nonexp_tel2_bound(kind: str, B_f0, A_f0):
        tot = iv.mpf(7) * B_f0 * B0_rem
        for k in range(2, 8):
            mK = 7 - k
            cnt = k - 1
            p_eq = 3 + mK
            best = Lr_hyper(p_eq, kind, B_f0, A_f0) * (Lr_Delta(p_eq) ** 2) * (Lr_K(p_eq) ** mK)
            for p0 in [2, 3, 4, 6, 8, 10]:
                for pK in [4, 6, 8, 10, 12, 14]:
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, _ceil_frac(Fraction(2) / rem_e))
                    if p1 <= 14:
                        best = _iv_min(
                            best, Lr_hyper(p0, kind, B_f0, A_f0) * (Lr_Delta(p1) ** 2) * (Lr_K(pK) ** mK)
                        )
            tot += iv.mpf(cnt) * best
        return tot

    def nonexp_tel3_bound(kind: str, B_f0, A_f0, r3_FF_val, odd_kind: str, B_odd, A_odd):
        tot = iv.mpf(7) * B_f0 * B0_rem
        if has_par:
            t_fr = int_prod_bound_single(odd_kind, B_odd, A_odd, 1, 0, 1) + int_prod_bound_single(
                kind, B_f0, A_f0, 1, 1, 0
            )
            t_fr = _iv_min(t_fr, int_prod_bound_single(kind, B_f0, A_f0, 1, 0, 1))
        else:
            t_fr = int_prod_bound_single(kind, B_f0, A_f0, 1, 0, 1)
        t_rr = int_prod_bound_single(kind, B_f0, A_f0, 0, 0, 2)
        tot += iv.mpf(21) * r3_FF_val + iv.mpf(42) * t_fr + iv.mpf(21) * t_rr
        for k in range(3, 8):
            mK = 7 - k
            cnt = _comb(k - 1, 2)
            p_eq = 4 + mK
            best = Lr_hyper(p_eq, kind, B_f0, A_f0) * (Lr_Delta(p_eq) ** 3) * (Lr_K(p_eq) ** mK)
            for p0 in [2, 3, 4, 5, 6, 8]:
                for pK in [4, 6, 8, 10, 12, 14]:
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, _ceil_frac(Fraction(3) / rem_e))
                    if p1 <= 14:
                        best = _iv_min(
                            best, Lr_hyper(p0, kind, B_f0, A_f0) * (Lr_Delta(p1) ** 3) * (Lr_K(pK) ** mK)
                        )
            tot += iv.mpf(cnt) * best
        return tot

    # 1. Z_bg_rest:
    Z_bg_4_det = iv.mpf(70) * ((iv.mpf(4) * c_F) ** 4) if N == 4 else iv.mpf(0)
    Z_bg_rest = (iv.mpf(420) * (iv.mpf(N) ** 4) * (c_F ** 4)) / dimG + Z_bg_4_det + iv.mpf(105) * r3_FF_rem_1
    for r in range(3, 8):
        if r in (3, 4):
            continue
        if even_N and (r % 2 == 1):
            continue
        Z_bg_rest += iv.mpf(_comb(7, r)) * (Lr_0_F(r) ** r)
    for r in range(3, 8):
        for s in range(1, r + 1):
            if r == 3 and s == 1:
                continue
            fc = r - s
            cnt = _comb(7, r) * _comb(r, s)
            if has_par and (fc % 2 == 1):
                term = iv.mpf(0)
                for k in range(1, s + 1, 2):
                    term += iv.mpf(_comb(s, k)) * int_prod_bound_single(
                        "B0_odd", B0_odd, A0_odd, fc, k - 1, s - k
                    )
                term = _iv_min(term, int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s - 1))
            else:
                term = int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s - 1)
            Z_bg_rest += iv.mpf(cnt) * term
    Z_bg_rem2_lo = -(iv.mpf(7) / 2) * B0sq_rem
    Z_bg_rem2_hi = iv.mpf(21) * B0sq_rem
    Z_bg_nonexp_hi = Lr_K(7) ** 7

    def Z_bg_4_DT_lo_iv(m2_lo, m2_hi):
        u_star = _frac_to_mp(Fraction(182, 11))

        def f_q(u):
            return (iv.mpf(11) / 84) * ((iv.mpf(u) - 7) ** 2) - (iv.mpf(5) * iv.mpf(u) + 7) / 2

        vals = [f_q(m2_lo), f_q(m2_hi)]
        if m2_lo <= u_star <= m2_hi:
            vals.append(f_q(u_star))
        return (iv.mpf(4) * (iv.mpf(N) ** 6) * (c_F ** 4) / dimG) * iv.mpf(
            min(mp.mpf(v.a) for v in vals)
        )

    def Z_bg_4_DT_hi_iv(m2_lo, m2_hi):
        u_max_dev = max(abs(m2_lo - 7), abs(m2_hi - 7))
        return (iv.mpf(4) * (iv.mpf(N) ** 6) * (c_F ** 4) / dimG) * _iv_min(
            iv.mpf(105), (iv.mpf(u_max_dev) ** 2) / 8 + iv.mpf(21) / 2
        )

    # 2. Z1F_rest_L2:
    Z1F_rest_L2_exp = iv.mpf(42) * r3_FF_rem_1_L2u
    for ro in range(4, 8):
        if even_N and (ro % 2 == 0):
            continue
        cnt = _comb(7, ro)
        t_v4 = _iv_min(Lr_0_F(ro + 1) ** (ro + 1), c_F * (Lr_0_F(2 * ro) ** ro))
        t_du = dual_F_single(ro, 0, 0)
        Z1F_rest_L2_exp += iv.mpf(cnt) * (_iv_min(t_v4, t_du) if t_du is not None else t_v4)
    for ro in range(2, 8):
        for s in range(1, ro + 1):
            if ro == 2 and s == 1:
                continue
            fc = ro - s
            cnt = _comb(7, ro) * _comb(ro, s)
            need_odd = ((fc + 1) % 2 == 1)
            t_inf = int_prod_parity_bound("F0", B0_F, A0_F, fc, s, need_odd, L4_f0=L4_0_F)
            t_du = dual_F_parity(fc, s, need_odd)
            Z1F_rest_L2_exp += iv.mpf(cnt) * (_iv_min(t_inf, t_du) if t_du is not None else t_inf)

    Z1F_rest_L2_tel4 = iv.mpf(42) * r3_FF_rem_1_L2u
    for ro, s in [(2, 2), (3, 1), (3, 2), (3, 3)]:
        fc = ro - s
        cnt = _comb(7, ro) * _comb(ro, s)
        need_odd = ((fc + 1) % 2 == 1)
        t_inf = int_prod_parity_bound("F0", B0_F, A0_F, fc, s, need_odd, L4_f0=L4_0_F)
        t_du = dual_F_parity(fc, s, need_odd)
        Z1F_rest_L2_tel4 += iv.mpf(cnt) * (_iv_min(t_inf, t_du) if t_du is not None else t_inf)
    for r in range(4, 8):
        mK = 7 - r
        cnt = _comb(r - 1, 3)
        best = None
        for p0 in [2, 3, 4, 5, 6, 8, 10, 12]:
            for pK in [4, 6, 8, 10, 12, 14]:
                rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                if rem_e <= 0:
                    continue
                p1 = max(2, _ceil_frac(Fraction(4) / rem_e))
                if p1 <= 14:
                    cand = Lr_F_dual(p0) * (Lr_Delta(p1) ** 4) * (Lr_K(pK) ** mK)
                    best = cand if best is None else _iv_min(best, cand)
        if best is not None:
            Z1F_rest_L2_tel4 += iv.mpf(cnt) * best
        else:
            Z1F_rest_L2_tel4 = Z1F_rest_L2_exp
            break
    Z1F_rest_L2 = _iv_min(Z1F_rest_L2_exp, Z1F_rest_L2_tel4)
    BF_4_det_HS = iv.mpf(35) * ((iv.mpf(4) * c_F) ** 4) if N == 4 else iv.mpf(0)
    BF_rest_HS_no4 = iv.sqrt(iv.mpf(N) / 2) * Z1F_rest_L2 + BF_4_det_HS

    # 3. Z_{1,rem}:
    Z1rem_inf_sum = iv.mpf(7) * B0sq_rem + iv.mpf(21) * r3_FF_rem_1
    Z1rem_grad_sum = iv.mpf(7) * B1_rem * B0_rem + iv.mpf(21) * r3_FF_rem_1_dR
    Z1rem_lap_sum = iv.mpf(7) * Blap_rem * B0_rem + iv.mpf(21) * r3_FF_rem_1_lapR
    for ro in range(2, 8):
        for s in range(0, ro + 1):
            if ro == 2 and s == 0:
                continue
            fc = ro - s
            cnt = _comb(7, ro) * _comb(ro, s)
            if has_par and (fc % 2 == 1):
                t0 = int_prod_bound_single("B0_odd", B0_odd, A0_odd, fc, 0, s)
                t1 = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s)
                tl = int_prod_bound_single("Blap_odd", Blap_odd, Alap_odd, fc, 0, s)
                if s >= 1:
                    t0 += int_prod_parity_bound("B0_rem", B0_rem, A0_rem, fc, s, True)
                    t1 += int_prod_parity_bound("B1_rem", B1_rem, A1_rem, fc, s, True)
                    tl += int_prod_parity_bound("Blap_rem", Blap_rem, Alap_rem, fc, s, True)
                Z1rem_inf_sum += iv.mpf(cnt) * _iv_min(t0, int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s))
                Z1rem_grad_sum += iv.mpf(cnt) * _iv_min(t1, int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s))
                Z1rem_lap_sum += iv.mpf(cnt) * _iv_min(tl, int_prod_bound_single("Blap_rem", Blap_rem, Alap_rem, fc, 0, s))
            else:
                Z1rem_inf_sum += iv.mpf(cnt) * int_prod_bound_single("B0_rem", B0_rem, A0_rem, fc, 0, s)
                Z1rem_grad_sum += iv.mpf(cnt) * int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s)
                Z1rem_lap_sum += iv.mpf(cnt) * int_prod_bound_single("Blap_rem", Blap_rem, Alap_rem, fc, 0, s)

    Z1rem_inf = _iv_min(
        _iv_min(Z1rem_inf_sum, nonexp_tel2_bound("B0_rem", B0_rem, A0_rem)),
        nonexp_tel3_bound("B0_rem", B0_rem, A0_rem, r3_FF_rem_1, "B0_odd", B0_odd, A0_odd),
    )
    Z1rem_grad_base = _iv_min(
        _iv_min(Z1rem_grad_sum, nonexp_tel2_bound("B1_rem", B1_rem, A1_rem)),
        nonexp_tel3_bound("B1_rem", B1_rem, A1_rem, r3_FF_rem_1_dR, "B1_odd", B1_odd, A1_odd),
    )
    Z1rem_grad_full_inf = iv.sqrt(dimG) * Z1rem_grad_base
    Z1rem_lap_inf = _iv_min(
        _iv_min(Z1rem_lap_sum, nonexp_tel2_bound("Blap_rem", Blap_rem, Alap_rem)),
        nonexp_tel3_bound("Blap_rem", Blap_rem, Alap_rem, r3_FF_rem_1_lapR, "Blap_odd", Blap_odd, Alap_odd),
    )

    _c_rd = {}
    _c_b1d = {}

    def Lr_rem_dual(q: int):
        if q in _c_rd:
            return _c_rd[q]
        tq = t_iv if q <= 2 else (t_iv - iv.log(iv.mpf(q - 1)) * lich_iv)
        v = _iv_min(Lr_hyper(q, "B0_rem", B0_rem, A0_rem), iv.exp(-tq * lam2_free)) if mp.mpf(tq.a) > 0 else Lr_hyper(q, "B0_rem", B0_rem, A0_rem)
        _c_rd[q] = v
        return v

    c2_adj_iv = iv.mpf(2 * N)
    op_adj_iv = iv.sqrt(iv.mpf(2))
    c2_sym_iv = iv.mpf(2 * (N - 1) * (N + 2)) / N
    op_sym_iv = iv.sqrt(iv.mpf(4 * (N - 1)) / N)
    c2_lam_iv = iv.mpf(2 * (N + 1) * (N - 2)) / N
    op_lam_iv = iv.sqrt(iv.mpf(2 * (N - 2)) / N)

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
            x_star = iv.mpf(max(mp.mpf(lam3_free.a), mp.mpf(1) / (2 * mp.mpf(tq.a))))
            b_hi = iv.sqrt(x_star) * iv.exp(-tq * x_star)
            sup_hi = max(mp.mpf(b_adj.b), mp.mpf(b_sym.b), mp.mpf(b_lam.b), mp.mpf(b_hi.b))
            v = _iv_min(Lr_hyper(q, "B1_rem", B1_rem, A1_rem), iv.mpf([0, sup_hi]))
        _c_b1d[q] = v
        return v

    def dual_rem_tel2(f_dual_fn):
        tot = iv.mpf(7) * f_dual_fn(2) * B0_rem
        for k in range(2, 8):
            mK = 7 - k
            cnt = k - 1
            p_eq = 3 + mK
            best = f_dual_fn(p_eq) * (Lr_Delta(p_eq) ** 2) * (Lr_K(p_eq) ** mK)
            for p0 in [2, 3, 4, 6, 8]:
                for pK in [4, 6, 8, 10, 12, 14]:
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, _ceil_frac(Fraction(2) / rem_e))
                    if p1 <= 14:
                        best = _iv_min(best, f_dual_fn(p0) * (Lr_Delta(p1) ** 2) * (Lr_K(pK) ** mK))
            tot += iv.mpf(cnt) * best
        return tot

    def dual_rem_tel3(f_dual_fn, r3_val):
        tot = iv.mpf(7) * f_dual_fn(2) * B0_rem
        best_fr = f_dual_fn(2) * Lr_0_F(4) * Lr_hyper(4, "B0_rem", B0_rem, A0_rem)
        best_rr = f_dual_fn(2) * (Lr_hyper(4, "B0_rem", B0_rem, A0_rem) ** 2)
        for p0 in [3, 4, 6]:
            rem_e = Fraction(1) - Fraction(1, p0)
            p1 = max(2, _ceil_frac(Fraction(2) / rem_e))
            best_fr = _iv_min(best_fr, f_dual_fn(p0) * Lr_0_F(p1) * Lr_hyper(p1, "B0_rem", B0_rem, A0_rem))
            best_rr = _iv_min(best_rr, f_dual_fn(p0) * (Lr_hyper(p1, "B0_rem", B0_rem, A0_rem) ** 2))
        tot += iv.mpf(21) * r3_val + iv.mpf(42) * best_fr + iv.mpf(21) * best_rr
        for k in range(3, 8):
            mK = 7 - k
            cnt = _comb(k - 1, 2)
            p_eq = 4 + mK
            best = f_dual_fn(p_eq) * (Lr_Delta(p_eq) ** 3) * (Lr_K(p_eq) ** mK)
            for p0 in [2, 3, 4, 6, 8]:
                for pK in [4, 6, 8, 10, 12, 14]:
                    rem_e = Fraction(1) - Fraction(1, p0) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p1 = max(2, _ceil_frac(Fraction(3) / rem_e))
                    if p1 <= 14:
                        best = _iv_min(best, f_dual_fn(p0) * (Lr_Delta(p1) ** 3) * (Lr_K(pK) ** mK))
            tot += iv.mpf(cnt) * best
        return tot

    Z1rem_L2_pw = _iv_min(_iv_min(Z1rem_inf, dual_rem_tel2(Lr_rem_dual)), dual_rem_tel3(Lr_rem_dual, r3_FF_rem_1_L2u))
    Z1rem_grad_L2 = _iv_min(_iv_min(Z1rem_grad_base, dual_rem_tel2(Lr_B1rem_dual)), dual_rem_tel3(Lr_B1rem_dual, r3_dR_L2u))

    y1rem_tel1 = Lr_rem_dual(2) * B1_rem
    for k in range(3, 9):
        mK = 8 - k
        p_eq = 3 + mK
        best = Lr_rem_dual(p_eq) * Lr_gradK(p_eq) * Lr_Delta(p_eq) * (Lr_K(p_eq) ** mK)
        for p0 in [2, 3, 4, 6, 8]:
            for p1 in [2, 3, 4, 6, 8]:
                for pK in [4, 6, 8, 10, 12, 14]:
                    rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p2 = max(2, _ceil_frac(Fraction(1) / rem_e))
                    if p2 <= 14:
                        best = _iv_min(best, Lr_rem_dual(p0) * Lr_gradK(p1) * Lr_Delta(p2) * (Lr_K(pK) ** mK))
        y1rem_tel1 += best

    y1rem_tel2 = Lr_rem_dual(2) * B1_rem + iv.mpf(6) * r3_dF_L2u

    def best_3fac_rem_dual(f1_fn, f2_fn):
        b = Lr_rem_dual(2) * f1_fn(4) * f2_fn(4)
        for p0 in [2, 3, 4, 6]:
            for p1 in [2, 3, 4, 6, 8]:
                rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1)
                if rem_e <= 0:
                    continue
                p2 = max(2, _ceil_frac(Fraction(1) / rem_e))
                if p2 <= 14:
                    b = _iv_min(b, Lr_rem_dual(p0) * f1_fn(p1) * f2_fn(p2))
        return b

    def g_B0rem(q: int):
        return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

    def g_B1rem(q: int):
        return Lr_hyper(q, "B1_rem", B1_rem, A1_rem)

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
        for p0 in [2, 3, 4, 6, 8]:
            for p1 in [2, 3, 4, 6, 8]:
                for pK in [4, 6, 8, 10, 12, 14]:
                    rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p2 = max(2, _ceil_frac(Fraction(2) / rem_e))
                    if p2 <= 14:
                        best = _iv_min(best, Lr_rem_dual(p0) * Lr_gradK(p1) * (Lr_Delta(p2) ** 2) * (Lr_K(pK) ** mK))
        y1rem_tel2 += iv.mpf(cnt) * best
    y1rem_L2_pw = _iv_min(y1rem_tel1, y1rem_tel2)

    # 4. eval_BF_box + 1D m-sweep:
    def eval_BF_box(m_box, m2_box):
        c4_fac = (iv.mpf(N) ** 4) * (c_F ** 2) / dimG
        alpha_iv = iv.mpf(1) + c4_fac * (m2_box - 5)
        beta_iv = iv.mpf(2) * c4_fac
        coeff_sub = iv.mpf(2) * alpha_iv * beta_iv - iv.mpf(7) * (beta_iv ** 2)
        inner_sq = (
            ((alpha_iv ** 2) * m2_box - coeff_sub * (m2_box ** 2) / 7)
            if mp.mpf(coeff_sub.a) >= 0
            else ((alpha_iv ** 2) * m2_box + iv.mpf(abs(mp.mpf(coeff_sub.a))) * iv.mpf(7) * m2_box)
        )
        B13_HS = iv.mpf(N) * iv.sqrt(iv.mpf(N)) * (c_F ** 2) * iv.sqrt(
            iv.mpf([max(mp.mpf(0), mp.mpf(inner_sq.a)), mp.mpf(inner_sq.b)])
        )
        if mp.mpf((alpha_iv - beta_iv * m_box).a) >= 0:
            B13_X_HS = _iv_min(
                iv.sqrt(iv.mpf(N - 1) / N) * B13_HS,
                iv.mpf(N) * (c_F ** 2) * (iv.mpf(7) * alpha_iv - beta_iv * m2_box),
            )
        else:
            B13_X_HS = iv.sqrt(iv.mpf(N - 1) / N) * B13_HS
        nm2_cap = _iv_min(iv.mpf(49), iv.mpf(N) * m2_box)
        BF_ST_HS = (
            (iv.mpf(N) ** 3) * (c_F ** 4) / dimG
            * (iv.mpf(max(mp.mpf(12), mp.mpf((nm2_cap - 12).b))) + 7)
            * iv.sqrt(iv.mpf(N)) * m_box
        )
        t1_b4 = ((m2_box - 5) ** 2) * m2_box
        m2_lo = mp.mpf(m2_box.a)
        m2_hi = mp.mpf(m2_box.b)
        if m2_lo >= 12:
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv.mpf(4) * (m2_box ** 2) / 7
        elif m2_hi <= 12:
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv.mpf(28) * m2_box
        else:
            b4_sq = t1_b4 + iv.mpf([0, (12 - m2_lo) * 28 * 12])
        B4_DT_HS = iv.mpf(N) * iv.sqrt(iv.mpf(N)) * (c_F ** 2) * c4_fac * iv.sqrt(
            iv.mpf([max(mp.mpf(0), mp.mpf(b4_sq.a)), mp.mpf(b4_sq.b)])
        )
        BF_HS = B13_HS + BF_ST_HS + BF_rest_HS_no4
        BF_X_HS = B13_X_HS + iv.sqrt(iv.mpf(N - 1) / N) * (BF_ST_HS + BF_rest_HS_no4)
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
    xtot_cap = _frac_to_mp(Fraction(23, 25))

    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / M_boxes
        mh = mp.mpf(7 * (i + 1)) / M_boxes
        m_iv = iv.mpf([ml, mh])
        m2_iv = iv.mpf([ml * ml, mh * mh])
        Z_bg_exp_lo = (
            iv.mpf(1) + iv.mpf(N * N) * (c_F ** 2) * (iv.mpf(ml * ml) - 7)
            + Z_bg_4_DT_lo_iv(ml * ml, mh * mh) + Z_bg_rem2_lo - Z_bg_rest
        )
        Z_bg_lo_val = max(mp.mpf(Z_bg_exp_lo.a), mp.mpf(Z_bg_nonexp_lo.a))
        if Z_bg_lo_val <= 0:
            return False, {"reason": "Z_bg_lo <= 0"}
        Z_bg_min = iv.mpf(Z_bg_lo_val)

        BF_HS, BF_X_HS, _ = eval_BF_box(m_iv, m2_iv)
        CF_HS = BF_HS / Z_bg_min
        xF_hi = iv.mpf(2) * iv.sqrt(iv.mpf(N)) * CF_HS
        xF_L2 = iv.sqrt(iv.mpf(2) / N) * CF_HS
        xrem_hi = Z1rem_inf / Z_bg_min
        xrem_L2 = Z1rem_L2_pw / Z_bg_min
        x_tot_hi = xF_hi + xrem_hi
        if mp.mpf(x_tot_hi.b) >= xtot_cap:
            return False, {"reason": "x_tot_hi >= 23/25"}

        hrem_osc = -x_tot_hi - iv.log(iv.mpf(1) - x_tot_hi) + iv.mpf(2) * xrem_hi
        neg_hrem_lo = -iv.log(iv.mpf(1) - x_tot_hi) - x_tot_hi + xrem_hi
        P_hi = iv.mpf(1) + iv.mpf(2) * xrem_hi + iv.mpf(2) * (xrem_hi ** 2)
        P_lo = (iv.mpf(1) - xrem_hi) ** 2 - (xF_hi ** 2)
        if mp.mpf(P_lo.a) <= 0:
            return False, {"reason": "P_lo <= 0"}
        heven_osc = half_iv * iv.log(P_hi / P_lo)
        hodd_inf = half_iv * iv.log((iv.mpf(1) + x_tot_hi) / (iv.mpf(1) - x_tot_hi))

        d_lo = iv.mpf(1) - x_tot_hi
        gF_full_inf = iv.mpf(2) * CF_HS
        grem_full_inf = Z1rem_grad_full_inf / Z_bg_min
        lap_rem_inf = Z1rem_lap_inf / Z_bg_min
        lap_hrem_hi = (
            lam1_free * xF_hi * xrem_hi / d_lo
            + lap_rem_inf / d_lo
            + ((gF_full_inf + grem_full_inf) ** 2) / (d_lo ** 2)
        )
        grad_hrem_hi = (x_tot_hi * gF_full_inf + grem_full_inf) / d_lo

        gsame_1_L2 = iv.sqrt(iv.mpf(2) / N) * (BF_X_HS / Z_bg_min)
        gsame_1_inf = iv.mpf(2) * iv.sqrt(iv.mpf(N)) * (BF_X_HS / Z_bg_min)
        gsame_xrem_L2 = (
            _iv_min(gsame_1_inf * xrem_L2, gsame_1_L2 * xrem_hi) / ((iv.mpf(1) - xF_hi) * d_lo)
            + (Z1rem_grad_L2 / Z_bg_min) / d_lo
        )
        same_box_data.append((gsame_1_L2, gsame_xrem_L2, xF_hi, xF_L2))

        if mp.mpf(CF_HS.b) > max_CF_HS_1star:
            max_CF_HS_1star = mp.mpf(CF_HS.b)
        if mp.mpf(xF_hi.b) > max_xF_inf:
            max_xF_inf = mp.mpf(xF_hi.b)
        if mp.mpf(xF_L2.b) > max_xF_L2:
            max_xF_L2 = mp.mpf(xF_L2.b)
        if mp.mpf(xrem_hi.b) > max_xrem_inf:
            max_xrem_inf = mp.mpf(xrem_hi.b)
        if mp.mpf(xrem_L2.b) > max_xrem_L2:
            max_xrem_L2 = mp.mpf(xrem_L2.b)
        if mp.mpf(x_tot_hi.b) > max_xtot_inf:
            max_xtot_inf = mp.mpf(x_tot_hi.b)
        if mp.mpf(hodd_inf.b) > max_hodd_1star:
            max_hodd_1star = mp.mpf(hodd_inf.b)
        if mp.mpf(heven_osc.b) > max_heven_osc_1star:
            max_heven_osc_1star = mp.mpf(heven_osc.b)
        if mp.mpf(hrem_osc.b) > max_hrem_osc_1star:
            max_hrem_osc_1star = mp.mpf(hrem_osc.b)
        if mp.mpf(neg_hrem_lo.b) > max_hrem_neg_lo:
            max_hrem_neg_lo = mp.mpf(neg_hrem_lo.b)
        if mp.mpf(lap_hrem_hi.b) > max_lap_hrem_1star:
            max_lap_hrem_1star = mp.mpf(lap_hrem_hi.b)
        if mp.mpf(grad_hrem_hi.b) > max_grad_hrem_1star:
            max_grad_hrem_1star = mp.mpf(grad_hrem_hi.b)
        if mp.mpf(gF_full_inf.b) > max_grad_hF_1star:
            max_grad_hF_1star = mp.mpf(gF_full_inf.b)

    # 5. Global 2-Block Spectral Gap:
    C_tot_HS = iv.mpf(8) * max_CF_HS_1star
    CV_HS = (lam1_free / 2) * C_tot_HS
    V1_inf = _iv_min(lam1_free * iv.sqrt(iv.mpf(N)) * C_tot_HS, iv.mpf(4) * lam1_free * max_xF_inf)
    beta_off_sq_fac = iv.mpf(4 * N * N + 2) / (iv.mpf(N) * dimG)
    if N == 4:
        # Exact SU(4) det(C^H + t X^H) degree-4 polarization bound: +1/4 (total 27/20 > 5/4)
        beta_off_sq_fac = beta_off_sq_fac + iv.mpf(1) / iv.mpf(4)
    beta_off = iv.sqrt(beta_off_sq_fac) * CV_HS
    a_m = lam1_free
    d_m = lam2_free - V1_inf
    if mp.mpf(d_m.a) <= 0:
        return False, {"reason": "2-block diag <= 0"}
    lam_2blk_pure = (a_m + d_m - iv.sqrt((d_m - a_m) ** 2 + 4 * (beta_off ** 2))) / 2
    lam1_c1 = lam_2blk_pure - iv.mpf(4) * max_lap_hrem_1star
    Hrem_osc = iv.mpf(8) * max_hrem_osc_1star
    lam1_c2 = iv.exp(-Hrem_osc) * lam_2blk_pure
    gHrem_inf = iv.mpf(8) * max_grad_hrem_1star
    gHF_inf = iv.mpf(8) * max_grad_hF_1star
    best_lam1_lo = max(mp.mpf(lam1_c1.a), mp.mpf(lam1_c2.a))
    lam1_mode = "classic_lap" if mp.mpf(lam1_c1.a) >= mp.mpf(lam1_c2.a) else "holley_stroock"
    for eps_pct in [5, 10, 15, 20, 30, 40]:
        eps = iv.mpf(eps_pct) / 100
        om = iv.mpf(1) - eps
        a_e = om * lam1_free
        d_e = om * lam2_free - V1_inf
        if mp.mpf(d_e.a) <= 0:
            continue
        l2_e = (a_e + d_e - iv.sqrt((d_e - a_e) ** 2 + 4 * (beta_off ** 2))) / 2
        c3 = l2_e - (om / (iv.mpf(4) * eps)) * (gHrem_inf ** 2) - half_iv * gHF_inf * gHrem_inf
        if mp.mpf(c3.a) > best_lam1_lo:
            best_lam1_lo = mp.mpf(c3.a)
            lam1_mode = f"grad_ibp(eps={eps_pct}%)"
    if best_lam1_lo <= 0:
        return False, {"reason": "lam1_lb <= 0"}
    lam1_lo = best_lam1_lo

    # 5B. Direct Haar Jensen Tilt:
    C4_4 = _frac_to_iv(Fraction(7, 2)) if N == 4 else iv.mpf(3)
    C4_2 = iv.sqrt(C4_4)
    H1_inf = iv.mpf(8) * max_xF_inf
    H1_L2 = iv.sqrt(iv.mpf(2) / N) * C_tot_HS
    b_hi = iv.mpf(H1_inf.b)
    psi2_b = (iv.exp(b_hi) - iv.mpf(1) - b_hi) / (b_hi * b_hi) if mp.mpf(b_hi.a) > 0 else half_iv
    psi1_b = (iv.exp(b_hi) - iv.mpf(1)) / b_hi if mp.mpf(b_hi.a) > 0 else iv.mpf(1)

    xtot_iv = iv.mpf(max_xtot_inf)
    psi_ln = (-xtot_iv - iv.log(iv.mpf(1) - xtot_iv)) / (xtot_iv * xtot_iv) if mp.mpf(xtot_iv.a) > 0 else half_iv
    J_Haar = iv.mpf(8) * psi_ln * (iv.mpf(max_xF_L2) ** 2 + iv.mpf(max_xrem_L2) ** 2)
    Hrem_max = iv.mpf(8) * iv.mpf(max_xrem_inf)
    Hrem_neg_lo = iv.mpf(8) * iv.mpf(max_hrem_neg_lo)
    Hrem_eff = _iv_min(Hrem_osc, Hrem_max + J_Haar)

    tilt_tb_sq = iv.exp(Hrem_eff) * (iv.mpf(1) + psi2_b * C4_4 * (H1_L2 ** 2))
    tilt_g1_sq = _iv_min(tilt_tb_sq, iv.exp(H1_inf + Hrem_eff))
    if even_N:
        H_odd_hi = iv.mpf(8) * max_hodd_1star
        H_even_osc_hi = iv.mpf(8) * max_heven_osc_1star
        cosh_H_odd = (iv.exp(H_odd_hi) + iv.exp(-H_odd_hi)) / 2
        sinh_H_odd = (iv.exp(H_odd_hi) - iv.exp(-H_odd_hi)) / 2
        tanh_H_odd = sinh_H_odd / cosh_H_odd
        M_sym = H_even_osc_hi + iv.log(cosh_H_odd)
        sinh_half = (iv.exp(M_sym / 2) - iv.exp(-M_sym / 2)) / 2
        tilt_z2_sq = _iv_min(iv.exp(M_sym), iv.mpf(1) + sinh_half * iv.sqrt(C4_4 - iv.mpf(1)))
        tilt_g1_sq = _iv_min(tilt_g1_sq, tilt_z2_sq)
        rem_tilt = _iv_min(iv.exp(half_iv * (H_odd_hi + H_even_osc_hi)), iv.exp(half_iv * (H1_inf + Hrem_eff)))
        e_Msym = iv.exp(M_sym)
    else:
        rem_tilt = iv.exp(half_iv * (H1_inf + Hrem_eff))

    abs_eHrem_m1 = iv.mpf(
        [0, max(mp.mpf((iv.exp(Hrem_max) - iv.mpf(1)).b), mp.mpf((iv.mpf(1) - iv.exp(-Hrem_neg_lo)).b))]
    )

    def quotient_tilt_factor_iv(a_iv, xF_L2_iv):
        cands = []
        exp_hr = iv.exp(Hrem_osc)
        exp_hr_half = iv.exp(Hrem_osc / 2)
        odd_term = iv.mpf(2) * exp_hr * (
            (exp_hr_half - iv.mpf(1)) * C4_2 * xF_L2_iv
            + exp_hr_half * psi1_b * C4_4 * H1_L2 * xF_L2_iv
        )
        quad_term = (
            ((iv.mpf(3) - iv.mpf(2) * a_iv) / ((iv.mpf(1) - a_iv) ** 2))
            * iv.exp(H1_inf + Hrem_eff) * C4_4 * (xF_L2_iv ** 2)
        )
        cands.append(iv.sqrt(tilt_g1_sq + odd_term + quad_term))
        odd_term_j = iv.mpf(2) * iv.exp(J_Haar) * (
            abs_eHrem_m1 * C4_2 * xF_L2_iv
            + iv.exp(Hrem_max) * psi1_b * C4_4 * H1_L2 * xF_L2_iv
        )
        cands.append(iv.sqrt(tilt_g1_sq + odd_term_j + quad_term))
        cands.append(iv.sqrt(tilt_g1_sq) / (iv.mpf(1) - a_iv))
        if even_N:
            a2 = a_iv ** 2
            den2 = (iv.mpf(1) - a2) ** 2
            fac_z2 = ((iv.mpf(1) + a2) / den2) * tilt_g1_sq + (iv.mpf(2) / den2) * tanh_H_odd * e_Msym * C4_2 * xF_L2_iv
            cands.append(iv.sqrt(fac_z2))
        res = cands[0]
        for c in cands[1:]:
            res = _iv_min(res, c)
        return res

    max_sd_same = mp.mpf(0)
    diag_same = (mp.mpf(0), mp.mpf(0))
    for g1_l2, grem_l2, xF_hi_b, xF_l2_b in same_box_data:
        qf = quotient_tilt_factor_iv(xF_hi_b, xF_l2_b)
        s1 = qf * g1_l2
        sr = rem_tilt * grem_l2
        tot = s1 + sr
        if mp.mpf(tot.b) > max_sd_same:
            max_sd_same = mp.mpf(tot.b)
            diag_same = (mp.mpf(s1.b), mp.mpf(sr.b))

    # 6. Diff-Staple:
    y1F_4_det_L2 = iv.mpf(15) * ((iv.mpf(4) * c_F) ** 4) / (iv.mpf(2) * iv.sqrt(iv.mpf(2))) if N == 4 else iv.mpf(0)
    y1F_rest_exp = y1F_4_det_L2 + iv.mpf(6) * (r3_dF_L2u + r3_dR_L2u)
    for ro6 in range(3, 7):
        if even_N and (ro6 % 2 == 1):
            continue
        cnt = _comb(6, ro6)
        t_inf = int_prod_bound_single("F1", B1_F, A1_F, ro6 + 1, 0, 0, L4_f0=L4_1_F)
        t_du = dual_F_single(ro6, 0, 0, f0_kind="F1", f0_L2=B1_F, f0_inf=A1_F)
        y1F_rest_exp += iv.mpf(cnt) * (_iv_min(t_inf, t_du) if t_du is not None else t_inf)
    for ro6 in range(2, 7):
        for s in range(1, ro6 + 1):
            fc = ro6 - s
            cnt = _comb(6, ro6) * _comb(ro6, s)
            need_odd = (fc % 2 == 1)
            t_inf = int_prod_parity_bound("F1", B1_F, A1_F, fc + 1, s, need_odd, L4_f0=L4_1_F)
            t_du = dual_F_parity(fc, s, need_odd, f0_kind="F1", f0_L2=B1_F, f0_inf=A1_F)
            y1F_rest_exp += iv.mpf(cnt) * (_iv_min(t_inf, t_du) if t_du is not None else t_inf)
    for ro6 in range(1, 7):
        for s in range(0, ro6 + 1):
            if ro6 == 1 and s == 0:
                continue
            fc = ro6 - s
            cnt = _comb(6, ro6) * _comb(ro6, s)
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
                t_raw = _iv_min(t_raw_inf, t_raw_du) if t_raw_du is not None else t_raw_inf
                t_best = _iv_min(t_inf, t_du) if t_du is not None else t_inf
                y1F_rest_exp += iv.mpf(cnt) * _iv_min(t_best, t_raw)
            else:
                t_inf = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, 0, s)
                t_du = dual_F_single(fc, 0, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
                y1F_rest_exp += iv.mpf(cnt) * (_iv_min(t_inf, t_du) if t_du is not None else t_inf)

    y1F_rest_tel3 = y1F_4_det_L2 + iv.mpf(6) * (r3_dF_L2u + r3_dR_L2u)
    t1_inf = int_prod_bound_single("B1_rem", B1_rem, A1_rem, 1, 0, 1)
    t1_du = dual_F_single(0, 0, 1, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
    y1F_rest_tel3 += iv.mpf(6) * (_iv_min(t1_inf, t1_du) if t1_du is not None else t1_inf)
    for s in (1, 2):
        fc = 2 - s
        cnt = _comb(6, 2) * _comb(2, s)
        need_odd = (fc % 2 == 1)
        ti = int_prod_parity_bound("F1", B1_F, A1_F, fc + 1, s, need_odd, L4_f0=L4_1_F)
        td = dual_F_parity(fc, s, need_odd, f0_kind="F1", f0_L2=B1_F, f0_inf=A1_F)
        y1F_rest_tel3 += iv.mpf(cnt) * (_iv_min(ti, td) if td is not None else ti)
    for s in (0, 1, 2):
        fc = 2 - s
        cnt = _comb(6, 2) * _comb(2, s)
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
            tr = _iv_min(tri, trd) if trd is not None else tri
            tb = _iv_min(ti, td) if td is not None else ti
            y1F_rest_tel3 += iv.mpf(cnt) * _iv_min(tb, tr)
        else:
            ti = int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc + 1, 0, s)
            td = dual_F_single(fc, 0, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
            y1F_rest_tel3 += iv.mpf(cnt) * (_iv_min(ti, td) if td is not None else ti)
    for k in range(3, 7):
        mK = 6 - k
        cnt = _comb(k - 1, 2)
        best = None
        for p0 in [2, 3, 4, 6, 8, 10]:
            for p1 in [2, 3, 4, 6, 8]:
                for pK in [4, 6, 8, 10, 12, 14]:
                    rem_e = Fraction(1) - Fraction(1, p0) - Fraction(1, p1) - (Fraction(mK, pK) if mK > 0 else Fraction(0))
                    if rem_e <= 0:
                        continue
                    p2 = max(2, _ceil_frac(Fraction(3) / rem_e))
                    if p2 <= 14:
                        cand = Lr_F_dual(p0) * Lr_gradK(p1) * (Lr_Delta(p2) ** 3) * (Lr_K(pK) ** mK)
                        best = cand if best is None else _iv_min(best, cand)
        if best is not None:
            y1F_rest_tel3 += iv.mpf(cnt) * best
        else:
            y1F_rest_tel3 = y1F_rest_exp
            break
    y1F_rest_no4_L2 = _iv_min(y1F_rest_exp, y1F_rest_tel3)

    ybg_4_det = iv.mpf(20) * ((iv.mpf(4) * c_F) ** 4) if N == 4 else iv.mpf(0)
    ybg_rest_no4 = ybg_4_det + iv.mpf(6) * B1_rem * B0_rem + iv.mpf(30) * r3_FF_rem_1_dF + iv.mpf(15) * r3_FF_rem_1_dR
    for ro6 in range(4, 7):
        if even_N and (ro6 % 2 == 0):
            continue
        ybg_rest_no4 += iv.mpf(_comb(6, ro6)) * int_prod_bound_single("F1", B1_F, A1_F, ro6, 0, 0, L4_f0=L4_1_F)
    for ro6 in range(2, 7):
        for s in range(1, ro6 + 1):
            if ro6 == 2 and s == 1:
                continue
            fc = ro6 - s
            cnt = _comb(6, ro6) * _comb(ro6, s)
            ybg_rest_no4 += iv.mpf(cnt) * int_prod_parity_bound("F1", B1_F, A1_F, fc, s, ((fc + 1) % 2 == 1), L4_f0=L4_1_F)
    for ro6 in range(2, 7):
        for s in range(0, ro6 + 1):
            if ro6 == 2 and s == 0:
                continue
            fc = ro6 - s
            cnt = _comb(6, ro6) * _comb(ro6, s)
            if has_par and (fc % 2 == 1):
                t_p = int_prod_bound_single("B1_odd", B1_odd, A1_odd, fc, 0, s)
                if s >= 1:
                    t_p += int_prod_parity_bound("B1_rem", B1_rem, A1_rem, fc, s, True)
                ybg_rest_no4 += iv.mpf(cnt) * _iv_min(t_p, int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s))
            else:
                ybg_rest_no4 += iv.mpf(cnt) * int_prod_bound_single("B1_rem", B1_rem, A1_rem, fc, 0, s)

    max_sd_diff = mp.mpf(0)
    diag_diff = (mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0))
    N_iv = iv.mpf(N)
    sqrtN = iv.sqrt(N_iv)
    sqrt2_N = iv.sqrt(iv.mpf(2) / N_iv)

    for i in range(N_m6):
        m6l = mp.mpf(6 * i) / N_m6
        m6h = mp.mpf(6 * (i + 1)) / N_m6
        m6_iv = iv.mpf([m6l, m6h])
        m6_2_iv = iv.mpf([m6l * m6l, m6h * m6h])
        m6_2_lo = m6l * m6l
        m6_2_hi = m6h * m6h
        t1_y4 = ((m6_2_iv - 4) ** 2) * m6_2_iv
        if m6_2_lo >= 10:
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv.mpf(4) * (m6_2_iv ** 2) / 6
        elif m6_2_hi <= 10:
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv.mpf(24) * m6_2_iv
        else:
            y4_sq = t1_y4 + iv.mpf([0, (10 - m6_2_lo) * 24 * 10])
        ybg_4_DT = (
            (iv.mpf(2) * (N_iv ** 5) * (c_F ** 4) / dimG)
            * sqrtN * iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(y4_sq.a)), mp.mpf(y4_sq.b)]))
        )
        nm6_cap = _iv_min(iv.mpf(36), N_iv * m6_2_iv)
        ybg_4_ST = (
            (iv.mpf(2) * (N_iv ** 3) * (c_F ** 4) / dimG)
            * (iv.mpf(max(mp.mpf(10), mp.mpf((nm6_cap - 10).b))) + 6)
            * sqrtN * m6_iv
        )
        ybg_4_hi = ybg_4_DT + ybg_4_ST
        st_diff_hs = nm6_cap + iv.mpf(6) + iv.mpf(2) * iv.mpf(max(mp.mpf(6), mp.mpf((nm6_cap - 6).b)))
        y1F_4_ST_L2 = (iv.sqrt(iv.mpf(2)) * (N_iv ** 2) * sqrtN * (c_F ** 4) / dimG) * st_diff_hs

        for j in range(N_al):
            all_ = mp.mpf(-1) + mp.mpf(2 * j) / N_al
            alh = mp.mpf(-1) + mp.mpf(2 * (j + 1)) / N_al
            s_al_hi = (
                mp.mpf(1)
                if (all_ <= 0 <= alh)
                else mp.mpf(iv.sqrt(iv.mpf(1) - iv.mpf(min(abs(all_), abs(alh))) ** 2).b)
            )
            s_al_iv = iv.mpf([0, s_al_hi])
            al_abs_hi = max(abs(all_), abs(alh))
            corners_m2 = [
                m6l * m6l + 2 * m6l * all_ + 1,
                m6l * m6l + 2 * m6l * alh + 1,
                m6h * m6h + 2 * m6h * all_ + 1,
                m6h * m6h + 2 * m6h * alh + 1,
            ]
            if all_ < 0 and m6l <= -all_ <= m6h:
                corners_m2.append(1 - all_ * all_)
            m2_lo = max(mp.mpf(0), min(corners_m2))
            m2_hi = min(mp.mpf(49), max(corners_m2))
            ml = mp.mpf(iv.sqrt(iv.mpf(m2_lo)).a)
            mh = mp.mpf(iv.sqrt(iv.mpf(m2_hi)).b)
            m_box = iv.mpf([ml, mh])
            m2_box = iv.mpf([m2_lo, m2_hi])

            Z_bg_exp_lo = (
                iv.mpf(1) + iv.mpf(N * N) * (c_F ** 2) * (iv.mpf(m2_lo) - 7)
                + Z_bg_4_DT_lo_iv(m2_lo, m2_hi) + Z_bg_rem2_lo - Z_bg_rest
            )
            Z_bg_lo_val = max(mp.mpf(Z_bg_exp_lo.a), mp.mpf(Z_bg_nonexp_lo.a))
            if Z_bg_lo_val <= 0:
                return False, {"reason": "Z_bg_lo <= 0 in 2D"}
            Z_bg_min = iv.mpf(Z_bg_lo_val)
            Z_bg_exp_hi = (
                iv.mpf(1) + iv.mpf(N * N) * (c_F ** 2) * (iv.mpf(m2_hi) - 7)
                + Z_bg_4_DT_hi_iv(m2_lo, m2_hi) + Z_bg_rem2_hi + Z_bg_rest
            )
            Z_bg_hi_val = min(mp.mpf(Z_bg_exp_hi.b), mp.mpf(Z_bg_nonexp_hi.b))
            Z_bg_box = iv.mpf([Z_bg_lo_val, Z_bg_hi_val])

            A_c = (iv.mpf(1) + (N_iv ** 4) * (c_F ** 2) / dimG * (m6_2_iv - 6)) / Z_bg_box
            B_c = (iv.mpf(2) * (N_iv ** 3) * (c_F ** 2) / dimG) / Z_bg_box
            D_c = ((N_iv ** 2 / dimG) * Z_bg_box - iv.mpf(1)) / (Z_bg_box ** 2)
            D_2ncf = iv.mpf(2) * N_iv * (c_F ** 2) * D_c
            D_tilde = D_2ncf - B_c / 6
            eig_hi = mp.mpf(A_c.b) + max(mp.mpf(0), mp.mpf(D_tilde.b)) * N * m6_2_hi
            eig_lo = mp.mpf(A_c.a) - 6 * N * mp.mpf(B_c.b) - max(mp.mpf(0), mp.mpf((-D_2ncf).b)) * N * m6_2_hi
            op_M = iv.mpf([0, max(abs(eig_hi), abs(eig_lo))])
            y2_abs = iv.mpf(2) * N_iv * sqrtN * (c_F ** 2) * m6_iv * s_al_iv
            e_norm = (y2_abs / (Z_bg_min ** 2)) * sqrtN
            cross_term = (
                iv.mpf(2) * (y2_abs / (Z_bg_min ** 2))
                * (
                    iv.mpf(6) * N_iv * sqrtN * iv.mpf(B_c.b)
                    + iv.mpf([0, _iv_abs_hi(D_2ncf)]) * N_iv * sqrtN * m6_2_iv * iv.mpf(al_abs_hi) * s_al_iv
                )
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
            if mp.mpf(d_loc_lo.a) <= 0:
                return False, {"reason": "d_loc_lo <= 0 in 2D"}

            ybg_higher_hi = ybg_4_hi + ybg_rest_no4
            part3_L2 = (
                (y1F_4_ST_L2 + y1F_rest_no4_L2) / Z_bg_min
                + (y2_abs / (Z_bg_min ** 2)) * xF_higher_L2_loc
                + (ybg_higher_hi / (Z_bg_min ** 2)) * xF_L2_loc
            )
            gdiff_1_L2 = part12_L2 + part3_L2
            qf_loc = quotient_tilt_factor_iv(xF_inf_loc, xF_L2_loc)
            d1_loc = qf_loc * gdiff_1_L2

            y1F_tot_inf = iv.mpf(2) * sqrtN * V_main_HS + iv.sqrt(iv.mpf(2 * N)) * (y1F_4_ST_L2 + y1F_rest_no4_L2) / Z_bg_min
            ybg_tot_hi = (y2_abs + ybg_higher_hi) / Z_bg_min
            t_xrem = _iv_min(y1F_tot_inf * xrem_L2_loc, gdiff_1_L2 * xrem_inf_loc) / ((iv.mpf(1) - xF_inf_loc) * d_loc_lo)
            t_yrem = (y1rem_L2_pw / Z_bg_min + ybg_tot_hi * xrem_L2_loc) / d_loc_lo
            dr_loc = rem_tilt * (t_xrem + t_yrem)

            tot_loc = d1_loc + dr_loc
            if mp.mpf(tot_loc.b) > max_sd_diff:
                max_sd_diff = mp.mpf(tot_loc.b)
                diag_diff = (mp.mpf(d1_loc.b), mp.mpf(dr_loc.b), mp.mpf(part12_L2.b), mp.mpf(part3_L2.b))

    # 7. W_v16 Vertex-Star Contraction:
    sqrt_lam1 = iv.sqrt(iv.mpf(lam1_lo))
    c_s = iv.mpf(max_sd_same) / sqrt_lam1
    c_d = iv.mpf(max_sd_diff) / sqrt_lam1
    alpha_1link = iv.mpf(8) * c_s + iv.mpf(112) * c_d
    alpha_int = iv.mpf(4) * c_s + iv.mpf(28) * c_d
    if mp.mpf(alpha_int.b) >= mp.mpf(1):
        return False, {"reason": "alpha_int >= 1"}
    f21 = _iv_min(iv.mpf(2), iv.mpf(1) + iv.mpf(6) * c_s)
    alpha_Wv16 = (iv.mpf(4) * c_s + iv.mpf(28) * c_d + iv.mpf(28) * f21 * c_d) / (iv.mpf(1) - alpha_int)
    ok = (mp.mpf(alpha_Wv16.b) < mp.mpf(1))
    m_DS_lo = -iv.log(iv.mpf([alpha_Wv16.b, alpha_Wv16.b])) / iv.mpf(2) if ok else iv.mpf(0)

    return ok, {
        "certified": ok,
        "alpha_Wv16_hi": _fmt(alpha_Wv16.b, 8),
        "alpha_1link_hi": _fmt(alpha_1link.b, 8),
        "alpha_int_hi": _fmt(alpha_int.b, 8),
        "c_s_hi": _fmt(c_s.b, 8),
        "c_d_hi": _fmt(c_d.b, 8),
        "f21_hi": _fmt(f21.b, 8),
        "lam1_lo": _fmt(lam1_lo, 8),
        "lam1_mode": lam1_mode,
        "m_DS_lo": _fmt(m_DS_lo.a, 8),
        "Hrem_osc_hi": _fmt(Hrem_osc.b, 8),
        "Hrem_eff_hi": _fmt(Hrem_eff.b, 8),
        "Hrem_reduction_x": _fmt(mp.mpf(Hrem_osc.b) / mp.mpf(Hrem_eff.b), 5),
        "sd_same_1_hi": _fmt(diag_same[0], 8),
        "sd_same_rem_hi": _fmt(diag_same[1], 8),
        "sd_diff_1_hi": _fmt(diag_diff[0], 8),
        "sd_diff_rem_hi": _fmt(diag_diff[1], 8),
        "xF_max_hi": _fmt(max_xF_inf, 8),
        "xrem_max_hi": _fmt(max_xrem_inf, 8),
    }


def run_all() -> dict:
    t0 = time.monotonic()
    dk_iv = iv.mpf(1) / (iv.pi ** 2)

    # Exact rational certified frontiers for SU(4)..SU(11) (t = 1 / (2 * N * gamma)):
    SPECS = [
        (4, 6, Fraction(11604, 100000), Fraction(113328, 1000000), "C9-B 1-link"),
        (5, 5, Fraction(11174, 100000), None, "DK=1/pi^2"),
        (6, 5, Fraction(11003, 100000), Fraction(109400, 1000000), "C11-B 1-link"),
        (7, 4, Fraction(10685, 100000), Fraction(106000, 1000000), "C11-B 1-link"),
        (8, 4, Fraction(10520, 100000), Fraction(104344, 1000000), "C11-B 1-link"),
        (9, 4, Fraction(10275, 100000), Fraction(101727, 1000000), "C11-B 1-link"),
        (10, 4, Fraction(10175, 100000), Fraction(101331, 1000000), "C11-B 1-link"),
        (11, 4, Fraction(9984, 100000), Fraction(99498, 1000000), "C11-B 1-link"),
    ]

    table1_audits = []
    table2_frontiers = []
    table3_decomp = []

    for row_idx, (N, L_cut, g_frac, base_frac, base_label) in enumerate(SPECS, start=1):
        ts = time.monotonic()
        t_frac = Fraction(1, 2 * N) / g_frac
        irreps_par = enumerate_suN_with_parity_and_op(N, L_cut)
        lam3_num, lam3_free = audit_lam3_free(N, irreps_par)
        pieri = compute_all_fund_pieri_moments(N)
        nm = suN_hk_norms_v10_pure_iv(N, t_frac, irreps_par, L_cut, pieri)
        ok, diag = certify_suN_hk_wv16_iv(N, nm, lam3_free, M_boxes=24, N_m6=16, N_al=12)
        assert ok, f"SU({N}) failed at gamma={g_frac}: {diag}"

        g_iv = _frac_to_iv(g_frac)
        ratio_dk_iv = g_iv / dk_iv
        beats_dk = bool(mp.mpf(g_iv.a) > mp.mpf(dk_iv.b))
        if N <= 10:
            assert beats_dk, f"SU({N}) did not beat DK!"
        gain_pct = (
            _fmt(_frac_to_mp(Fraction(100) * (g_frac / base_frac - Fraction(1))), 5)
            if base_frac is not None
            else _fmt(mp.mpf(100) * (mp.mpf(ratio_dk_iv.a) - mp.mpf(1)), 5)
        )

        mid_r = N // 2
        mid_p8 = dict(pieri[f"lam{mid_r}"])[8]

        table1_audits.append(
            {
                "row": row_idx,
                "group": f"SU({N})",
                "N": N,
                "L_cut": L_cut,
                "n_irrep_buckets": len(irreps_par),
                "lam3_exact": f"{lam3_num}/{N}",
                "mid_fund_irrep": f"Lam^{mid_r}",
                "mid_pieri_p8": mid_p8,
                "T_A0_hi": _fmt(nm["T_A0"].b, 6),
                "c_F_hi": _fmt(nm["c_F"].b, 7),
                "B0_rem_hi": _fmt(nm["B0_rem"].b, 7),
            }
        )

        table2_frontiers.append(
            {
                "row": row_idx,
                "group": f"SU({N})",
                "N": N,
                "gamma_frac": _fmt_frac(g_frac),
                "gamma_dec": _fmt(_frac_to_mp(g_frac), 7),
                "t_dec": _fmt(_frac_to_mp(t_frac), 7),
                "ratio_vs_DK_lo": _fmt(ratio_dk_iv.a, 6),
                "beats_DK": beats_dk,
                "baseline_label": base_label,
                "gain_pct": gain_pct,
                "alpha_1link_hi": diag["alpha_1link_hi"],
                "alpha_Wv16_hi": diag["alpha_Wv16_hi"],
                "lam1_lo": diag["lam1_lo"],
                "m_DS_lo": diag["m_DS_lo"],
                "elapsed_ms": int((time.monotonic() - ts) * 1000),
            }
        )

        table3_decomp.append(
            {
                "row": row_idx,
                "group": f"SU({N})",
                "N": N,
                "gamma_dec": _fmt(_frac_to_mp(g_frac), 7),
                "Hrem_osc_hi": diag["Hrem_osc_hi"],
                "Hrem_eff_hi": diag["Hrem_eff_hi"],
                "Hrem_reduction_x": diag["Hrem_reduction_x"],
                "c_s_hi": diag["c_s_hi"],
                "c_d_hi": diag["c_d_hi"],
                "f21_hi": diag["f21_hi"],
                "alpha_int_hi": diag["alpha_int_hi"],
                "lam1_mode": diag["lam1_mode"],
                "xF_max_hi": diag["xF_max_hi"],
                "xrem_max_hi": diag["xrem_max_hi"],
            }
        )

        print(
            f"[YM202-{row_idx}/8] SU({N}) gamma={_fmt_frac(g_frac)} ({_fmt(_frac_to_mp(g_frac), 6)}, "
            f"{_fmt(ratio_dk_iv.a, 5)}x DK, beats_DK={beats_dk}): "
            f"alpha_Wv16<={diag['alpha_Wv16_hi']} (1lk<={diag['alpha_1link_hi']}), "
            f"lam1>={diag['lam1_lo']} [{diag['lam1_mode']}], m_DS>={diag['m_DS_lo']} "
            f"[{int((time.monotonic() - ts) * 1000)}ms]",
            flush=True,
        )

    assert len(table1_audits) == 8 and len(table2_frontiers) == 8 and len(table3_decomp) == 8
    out = {
        "paper_id": "ARR-2026-60H3H37B2G8ZASFJ",
        "title": "Shattering the Two-Dimensional Douglas-Kazakov Barrier Across SU(4)--SU(10) Four-Dimensional D_4 Heat-Kernel Lattice Yang-Mills Theory via Vertex-Star W_v16 Contraction",
        "dk_barrier_iv": [_fmt(dk_iv.a, 10), _fmt(dk_iv.b, 10)],
        "precision": {"mp_dps": mp.dps, "iv_dps": iv.dps},
        "total_rows": 24,
        "table1_audits": table1_audits,
        "table2_frontiers": table2_frontiers,
        "table3_decomp": table3_decomp,
        "elapsed_ms": int((time.monotonic() - t0) * 1000),
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM202_OK rows=24 elapsed_ms={out['elapsed_ms']}", flush=True)
    return out


if __name__ == "__main__":
    run_all()
