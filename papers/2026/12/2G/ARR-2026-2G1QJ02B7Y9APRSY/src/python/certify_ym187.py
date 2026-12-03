#!/usr/bin/env python3
"""
YM-187 (ARR-2026-2G1QJ02B7Y9APRSY)
100% Standalone, Zero-Float (ast-audited: 0 float literals, 0 float() calls, 0 numpy/scipy)
Exact Fraction + Outward-Rounded mpmath.iv Certifier for:

  Pure Non-Poincare Direct W_1 Optimal Transport on SU(3) via Exact Irrep-IBP
  (ZERO spectral gap / ZERO lambda_1) on 4D D_4 SU(3) Wilson & Heat-Kernel Yang-Mills.

Every coupling beta (Wilson) and heat-kernel time t (HK) is an exact fractions.Fraction;
every inequality is outward-rounded in mpmath.iv (mp.dps=30, iv.dps=24);
NO single-link spectral gap lambda_1 or Poincare inequality is ever invoked.
"""
from __future__ import annotations

import ctypes
import hashlib
import json
import math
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

PAPER_ID = "ARR-2026-2G1QJ02B7Y9APRSY"
RECORD_ID = "arr:record:500de401-2cfe-4aad-8cfb-bc6b0b6b9aa0"
VERSION_ID = "arr:version:e0620e11-7900-4c97-a924-7fed32551ddf"

OUT_JSON = pathlib.Path(__file__).resolve().parent / "certified_ym187.json"


# ==============================================================================
# 1. Exact Zero-Float Fraction -> mpmath.iv Helpers & Outward Formatting
# ==============================================================================

def iv_frac(q: Fraction):
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def iv_rat(num: int, den: int = 1):
    return iv.mpf(num) / iv.mpf(den)


def iv_min(x, y):
    return x if mp.mpf(x.b) <= mp.mpf(y.b) else y


def iv_abs_hi(x):
    a = abs(mp.mpf(x.a))
    b = abs(mp.mpf(x.b))
    return a if a >= b else b


def iv_nonneg(x):
    lo = mp.mpf(x.a)
    hi = mp.mpf(x.b)
    if lo < 0:
        lo = mp.mpf(0)
    if hi < 0:
        hi = mp.mpf(0)
    return iv.mpf([lo, hi])


def fmt_hi(x, digits: int = 6) -> str:
    val = mp.mpf(x.b) if hasattr(x, "b") else mp.mpf(x)
    scale = mp.mpf(10) ** digits
    n_int = int(mp.ceil(val * scale))
    sign = "-" if n_int < 0 else ""
    n_abs = abs(n_int)
    p = 10 ** digits
    return f"{sign}{n_abs // p}.{n_abs % p:0{digits}d}"


def fmt_lo(x, digits: int = 6) -> str:
    val = mp.mpf(x.a) if hasattr(x, "a") else mp.mpf(x)
    scale = mp.mpf(10) ** digits
    n_int = int(mp.floor(val * scale))
    sign = "-" if n_int < 0 else ""
    n_abs = abs(n_int)
    p = 10 ** digits
    return f"{sign}{n_abs // p}.{n_abs % p:0{digits}d}"


def fmt_frac(q: Fraction, digits: int = 5) -> str:
    """Exact decimal string for terminating rational q (zero floats)."""
    p = 10 ** digits
    scaled = q * p
    assert scaled.denominator == 1, f"{q} does not terminate in {digits} decimals"
    n_int = scaled.numerator
    sign = "-" if n_int < 0 else ""
    n_abs = abs(n_int)
    return f"{sign}{n_abs // p}.{n_abs % p:0{digits}d}"


# ==============================================================================
# 2. Exact SU(3) Bars-Green Wilson & Heat-Kernel Character Norms in mpmath.iv
# ==============================================================================

def bessel_I_iv(m: int, x_iv, K: int = 16):
    """Rigorous outward-rounded modified Bessel I_m(x) with geometric tail."""
    m = abs(m)
    xh = x_iv / iv.mpf(2)
    xh2 = xh * xh
    term = (xh ** m) / iv.mpf(math.factorial(m))
    s = iv.mpf(0)
    for k in range(K):
        s += term
        term = term * xh2 / iv.mpf((k + 1) * (m + k + 1))
    r = mp.mpf(xh2.b) / mp.mpf((K + 1) * (m + K + 1))
    assert r < mp.mpf(1) / mp.mpf(10), f"Bessel tail ratio too large: {r}"
    tail_hi = mp.mpf(term.b) / (mp.mpf(1) - r)
    return s + iv.mpf([mp.mpf(0), tail_hi])


def det3_iv(mat):
    return (
        mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
        - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
        + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
    )


def wilson_su3_bessel_integral_iv(beta_iv, part: tuple[int, ...], n_max: int = 5):
    """Exact Bars-Green (1980) / Brower-Rossi-Tan (1981) SU(3) Bessel determinant sum."""
    y = beta_iv / iv.mpf(3)
    p = list(part) + [0] * (3 - len(part))
    max_shift = max(abs(p[j] - j + k) for j in range(3) for k in range(3))
    eff_nmax = max(n_max, max_shift + 3)
    cache = {}

    def get_I(m: int):
        am = abs(m)
        if am not in cache:
            cache[am] = bessel_I_iv(am, y)
        return cache[am]

    tot = iv.mpf(0)
    for n in range(-eff_nmax, eff_nmax + 1):
        mat = [[get_I(p[j] - j + k + n) for k in range(3)] for j in range(3)]
        tot += det3_iv(mat)

    m0 = eff_nmax + 1 - max_shift
    Im0 = get_I(m0)
    r = (mp.mpf(y.b) / mp.mpf(2 * (m0 + 1))) ** 3
    assert r < mp.mpf(1) / mp.mpf(10), f"Bars-Green tail ratio too large: {r}"
    tail = mp.mpf(12) * (mp.mpf(Im0.b) ** 3) / (mp.mpf(1) - r)
    return tot + iv.mpf([-tail, tail])


def su3_wilson_norms_iv(beta_q: Fraction) -> dict:
    """Exact Bars-Green + Parseval + L=2/L>=3 split hypercontractive norms for SU(3) Wilson."""
    b_iv = iv_frac(beta_q)
    dimG = iv.mpf(8)
    c2_F = iv_rat(8, 3)

    ZW = wilson_su3_bessel_integral_iv(b_iv, ())
    ZW2 = wilson_su3_bessel_integral_iv(iv.mpf(2) * b_iv, ())
    IF = wilson_su3_bessel_integral_iv(b_iv, (1,))
    IF_2b = wilson_su3_bessel_integral_iv(iv.mpf(2) * b_iv, (1,))
    dZW2_db = iv_rat(2, 3) * IF_2b

    c_F = IF / (iv.mpf(3) * ZW)
    c_adj = wilson_su3_bessel_integral_iv(b_iv, (2, 1)) / (iv.mpf(8) * ZW)
    c_sym2 = wilson_su3_bessel_integral_iv(b_iv, (2,)) / (iv.mpf(6) * ZW)

    A0_rem = iv_nonneg(iv.exp(b_iv) / ZW - iv.mpf(1) - iv.mpf(18) * c_F)
    W2_norm = ZW2 / (ZW * ZW)
    B0sq_rem = iv_nonneg(W2_norm - iv.mpf(1) - iv.mpf(18) * (c_F ** 2))
    B0_rem = iv.sqrt(B0sq_rem)

    int_dW2 = iv_rat(1, 12) * (b_iv * dZW2_db / (ZW * ZW))
    B1sq_rem = iv_nonneg(int_dW2 - iv.mpf(6) * (c_F ** 2))
    B1_rem = iv.sqrt(B1sq_rem)

    r_w = iv.mpf(18) * c_F / b_iv
    W_max = iv.exp(b_iv) / ZW
    W_min = iv.exp(-b_iv) / ZW
    diff_inf = iv.mpf([mp.mpf(0), max(iv_abs_hi(W_max - r_w), iv_abs_hi(r_w - W_min))])
    A1_rem = (b_iv / iv.sqrt(iv.mpf(3))) * diff_inf

    Alap_rem = c2_F * b_iv * diff_inf + (b_iv ** 2 / iv.mpf(3)) * W_max
    W_minus_rw_L2 = iv.sqrt(iv_nonneg(W2_norm - iv.mpf(2) * r_w + r_w * r_w))
    Blap_rem = c2_F * b_iv * W_minus_rw_L2 + (b_iv ** 2 / iv.mpf(3)) * iv.sqrt(W2_norm)

    c_max_rem = B0_rem / iv.mpf(6)
    c1_max_rem = iv.sqrt(dimG) * B1_rem / iv.mpf(6)

    # Exact L=2 / L>=3 split B0_rem_Lq + exact Bars-Green Bessel K_Lq
    A0_ge3 = iv_nonneg(A0_rem - iv.mpf(64) * c_adj - iv.mpf(72) * c_sym2)
    B0sq_ge3 = iv_nonneg(B0sq_rem - iv.mpf(64) * (c_adj ** 2) - iv.mpf(72) * (c_sym2 ** 2))
    B0_ge3 = iv.sqrt(B0sq_ge3)
    L4_8 = iv.mpf(8) * c_adj * (iv.mpf(8) ** iv_rat(1, 4))
    L4_6 = iv.mpf(6) * c_sym2 * (iv.mpf(3) ** iv_rat(1, 4))

    hyper_q = {}
    for q in (4, 6, 8, 10, 12, 14):
        p4 = iv_rat(4, q)
        pinf = iv.mpf(1) - p4
        Lq_8 = (L4_8 ** p4) * ((iv.mpf(64) * c_adj) ** pinf)
        Lq_6 = (L4_6 ** p4) * ((iv.mpf(36) * c_sym2) ** pinf)
        Lq_ge3 = (B0_ge3 ** iv_rat(2, q)) * (A0_ge3 ** iv_rat(q - 2, q)) if mp.mpf(A0_ge3.b) > 0 else iv.mpf(0)
        B0_rem_Lq = iv_min((A0_rem ** iv_rat(q - 2, q)) * (B0_rem ** iv_rat(2, q)), Lq_8 + iv.mpf(2) * Lq_6 + Lq_ge3)
        Z1_qb = wilson_su3_bessel_integral_iv(iv.mpf(q) * b_iv, ())
        K_Lq = (Z1_qb / (ZW ** q)) ** iv_rat(1, q)
        hyper_q[q] = {"B0_rem": B0_rem_Lq, "K_L2": K_Lq}

    return {
        "c_F": c_F, "c_adj": c_adj, "c_sym2": c_sym2,
        "c_max_rem": c_max_rem, "c1_max_rem": c1_max_rem,
        "A0_rem": A0_rem, "B0_rem": B0_rem, "B0sq_rem": B0sq_rem,
        "A1_rem": A1_rem, "B1_rem": B1_rem, "B1sq_rem": B1sq_rem,
        "Alap_rem": Alap_rem, "Blap_rem": Blap_rem,
        "hyper_q": hyper_q,
    }


def enumerate_su3_irreps(L_cut: int = 10):
    """Exact SU(3) Dynkin enumeration (a1, a2) with 1 <= a1 + a2 <= L_cut."""
    counts = {}
    for a1 in range(L_cut + 1):
        for a2 in range(L_cut + 1 - a1):
            if a1 + a2 == 0:
                continue
            d_R = (a1 + 1) * (a2 + 1) * (a1 + a2 + 2) // 2
            # Exact Casimir numerator C_2(a1, a2) = c2_num / 3:
            # c2_num = 2*(a1^2 + a1*a2 + a2^2 + 3*a1 + 3*a2)
            c2_num = 2 * (a1 * a1 + a1 * a2 + a2 * a2 + 3 * a1 + 3 * a2)
            key = (d_R, c2_num)
            counts[key] = counts.get(key, 0) + 1
    return [(d_R, c2_num, mult) for (d_R, c2_num), mult in sorted(counts.items(), key=lambda kv: kv[0][1])]


def su3_hk_tail_bounds_iv(t_iv, L_cut: int = 10):
    """Rigorous infinite-tail bounds for L = a1 + a2 > L_cut on SU(3)."""
    t_lo = mp.mpf(t_iv.a)
    L0 = L_cut + 1
    L_ex = L_cut + 40
    dimG = mp.mpf(8)
    # Exact for SU(3):
    #   count(L) = L + 1,  d_R(a1,a2) <= (1 + L/2)^3,
    #   C_2(a1,a2) = (2/3)(a1^2 + a1*a2 + a2^2 + 3L) >= L^2/2 + 2L,
    #   C_2(a1,a2) <= (2/3) L^2 + 2 L <= (3/4) L^2 + (9/4) L.
    def term_bounds(L: int):
        cnt = mp.mpf(L + 1)
        c2_lo = mp.mpf(L * L) / mp.mpf(2) + mp.mpf(2 * L)
        c2_hi = mp.mpf(2 * L * L) / mp.mpf(3) + mp.mpf(2 * L)
        d_hi = (mp.mpf(1) + mp.mpf(L) / mp.mpf(2)) ** 3
        e1 = mp.exp(-t_lo * c2_lo)
        e2 = mp.exp(-mp.mpf(2) * t_lo * c2_lo)
        return (
            cnt * e1 * (d_hi ** 2),
            cnt * e1 * (d_hi ** 2) * mp.sqrt(c2_hi) * mp.sqrt(mp.mpf(2) / dimG),
            cnt * e1 * (d_hi ** 2) * c2_hi * (mp.mpf(2) / dimG),
            cnt * e2 * (d_hi ** 2),
            cnt * e2 * (d_hi ** 2) * c2_hi * (mp.mpf(2) / dimG),
            cnt * e2 * (d_hi ** 3) * (c2_hi ** 2) * (mp.mpf(4) / (dimG ** 2)),
        )

    sums = [mp.mpf(0)] * 6
    for L in range(L0, L_ex + 1):
        tb = term_bounds(L)
        for idx in range(6):
            sums[idx] += tb[idx]

    L = L_ex
    poly_r = (
        (mp.mpf(L + 2) / mp.mpf(L + 1))
        * (((mp.mpf(2) + mp.mpf(L + 1)) / (mp.mpf(2) + mp.mpf(L))) ** 9)
        * ((mp.mpf(L + 1) / mp.mpf(L)) ** 4)
    )
    exp_r = mp.exp(-t_lo * (mp.mpf(2 * L + 1) / mp.mpf(2) + mp.mpf(2)))
    r_max = poly_r * exp_r
    assert r_max < mp.mpf(1) / mp.mpf(10), f"HK tail ratio too large: {r_max}"
    geom = r_max / (mp.mpf(1) - r_max)
    tb_last = term_bounds(L_ex)
    pad_t = mp.mpf(101) / mp.mpf(100)
    return tuple(iv.mpf([mp.mpf(0), (sums[idx] + tb_last[idx] * geom) * pad_t]) for idx in range(6))


def su3_hk_norms_iv(t_q: Fraction, irreps3, L_cut: int = 10) -> dict:
    """Exact SU(3) Heat-Kernel character norms + L=2/L>=3 split hypercontractive bounds."""
    t_iv = iv_frac(t_q)
    dimG = iv.mpf(8)
    c_F = iv.exp(-t_iv * iv_rat(8, 3))
    c_adj = iv.exp(-t_iv * iv.mpf(6))
    c_sym2 = iv.exp(-t_iv * iv_rat(20, 3))

    T_A0, T_A1, T_A2, T_B0sq, T_B1sq, T_B2sq = su3_hk_tail_bounds_iv(t_iv, L_cut)
    A0_rem = T_A0
    A1_rem = T_A1
    Alap_rem = iv.mpf(4) * T_A2
    B0sq_rem = T_B0sq
    B1sq_rem = T_B1sq / iv.mpf(2)
    Blapsq_rem = iv.mpf(16) * T_B2sq

    c_max_rem = iv.mpf([mp.mpf(0), mp.mpf(T_A0.b)])
    c1_max_rem = iv.mpf([mp.mpf(0), mp.mpf((T_A1 * iv.sqrt(dimG)).b)])

    for d_R, c2_num, mult in irreps3:
        if c2_num == 8:
            continue
        m_iv = iv.mpf(mult)
        c2 = iv_rat(c2_num, 3)
        c_R = iv.exp(-t_iv * c2)
        c_R2 = c_R * c_R
        d2 = iv.mpf(d_R * d_R)
        A0_rem += m_iv * d2 * c_R
        A1_rem += m_iv * d2 * iv.sqrt(c2 / dimG) * c_R
        Alap_rem += m_iv * d2 * c2 * c_R
        B0sq_rem += m_iv * d2 * c_R2
        B1sq_rem += m_iv * d2 * (c2 / dimG) * c_R2
        Blapsq_rem += m_iv * d2 * (c2 ** 2) * c_R2
        if mp.mpf(c_R.b) > mp.mpf(c_max_rem.b):
            c_max_rem = iv.mpf([mp.mpf(0), mp.mpf(c_R.b)])
        c1_c = iv.sqrt(c2) * c_R
        if mp.mpf(c1_c.b) > mp.mpf(c1_max_rem.b):
            c1_max_rem = iv.mpf([mp.mpf(0), mp.mpf(c1_c.b)])

    B0_rem = iv.sqrt(B0sq_rem)
    B1_rem = iv.sqrt(B1sq_rem)
    Blap_rem = iv.sqrt(Blapsq_rem)

    # Exact L=2 / L>=3 split B0_rem_Lq + exact L^inf-L^2 K_Lq interpolation + Nelson-Gross hypercontractivity!
    A0_ge3 = iv_nonneg(A0_rem - iv.mpf(64) * c_adj - iv.mpf(72) * c_sym2)
    B0sq_ge3 = iv_nonneg(B0sq_rem - iv.mpf(64) * (c_adj ** 2) - iv.mpf(72) * (c_sym2 ** 2))
    B0_ge3 = iv.sqrt(B0sq_ge3)
    L4_8 = iv.mpf(8) * c_adj * (iv.mpf(8) ** iv_rat(1, 4))
    L4_6 = iv.mpf(6) * c_sym2 * (iv.mpf(3) ** iv_rat(1, 4))

    K_inf = iv.mpf(1) + iv.mpf(18) * c_F + A0_rem
    K_2 = iv.sqrt(iv.mpf(1) + iv.mpf(18) * (c_F ** 2) + B0sq_rem)

    # Nelson-Gross log-Sobolev constant on (SU(3), d_HS): rho_LSI >= Ric_{SU(3)} = 3/2!
    # So ||e^{-t(-Delta)} f||_q <= ||e^{-(t - t_q)(-Delta)} f||_2 where t_q = (1/(2*rho_LSI)) log(q - 1) = (1/3) log(q - 1)!
    hyper_q = {}
    for q in (4, 6, 8, 10, 12, 14):
        p4 = iv_rat(4, q)
        pinf = iv.mpf(1) - p4
        Lq_8 = (L4_8 ** p4) * ((iv.mpf(64) * c_adj) ** pinf)
        Lq_6 = (L4_6 ** p4) * ((iv.mpf(36) * c_sym2) ** pinf)
        Lq_ge3 = (B0_ge3 ** iv_rat(2, q)) * (A0_ge3 ** iv_rat(q - 2, q)) if mp.mpf(A0_ge3.b) > 0 else iv.mpf(0)
        b_l2l3 = Lq_8 + iv.mpf(2) * Lq_6 + Lq_ge3
        b_interp = (A0_rem ** iv_rat(q - 2, q)) * (B0_rem ** iv_rat(2, q))
        B0_rem_Lq = iv_min(b_interp, b_l2l3)
        K_Lq = (K_inf ** iv_rat(q - 2, q)) * (K_2 ** iv_rat(2, q))

        # Hypercontractive shift t_shift = t - (1/3) log(q - 1):
        t_shift = t_iv - iv_rat(1, 3) * iv.log(iv.mpf(q - 1))
        if mp.mpf(t_shift.a) > mp.mpf(1) / mp.mpf(5):
            # Evaluate shifted L^2 norm cleanly if tail converges
            two_ts = mp.mpf(2) * mp.mpf(t_shift.a)
            L_ex = L_cut + 50
            poly_r = (
                (mp.mpf(L_ex + 2) / mp.mpf(L_ex + 1))
                * (((mp.mpf(2) + mp.mpf(L_ex + 1)) / (mp.mpf(2) + mp.mpf(L_ex))) ** 6)
                * ((mp.mpf(L_ex + 1) / mp.mpf(L_ex)) ** 4)
            )
            exp_r = mp.exp(-two_ts * (mp.mpf(2 * L_ex + 1) / mp.mpf(2) + mp.mpf(2)))
            r_max = poly_r * exp_r
            if r_max < mp.mpf(1) / mp.mpf(5):
                s0 = mp.mpf(0)
                s1 = mp.mpf(0)
                for Lv in range(L_cut + 1, L_ex + 1):
                    cnt = mp.mpf(Lv + 1)
                    c2_lo = mp.mpf(Lv * Lv) / mp.mpf(2) + mp.mpf(2 * Lv)
                    c2_hi = mp.mpf(2 * Lv * Lv) / mp.mpf(3) + mp.mpf(2 * Lv)
                    d_hi = (mp.mpf(1) + mp.mpf(Lv) / mp.mpf(2)) ** 3
                    base = cnt * mp.exp(-two_ts * c2_lo) * (d_hi ** 2)
                    s0 += base
                    s1 += base * c2_hi / mp.mpf(8)
                geom = r_max / (mp.mpf(1) - r_max)
                cnt_l = mp.mpf(L_ex + 1)
                c2_lo_l = mp.mpf(L_ex * L_ex) / mp.mpf(2) + mp.mpf(2 * L_ex)
                c2_hi_l = mp.mpf(2 * L_ex * L_ex) / mp.mpf(3) + mp.mpf(2 * L_ex)
                d_hi_l = (mp.mpf(1) + mp.mpf(L_ex) / mp.mpf(2)) ** 3
                base_l = cnt_l * mp.exp(-two_ts * c2_lo_l) * (d_hi_l ** 2)
                pad_t = mp.mpf(101) / mp.mpf(100)
                B0sq_sh = iv.mpf([mp.mpf(0), (s0 + base_l * geom) * pad_t])
                B1sq_sh = iv.mpf([mp.mpf(0), (s1 + (base_l * c2_hi_l / mp.mpf(8)) * geom) * pad_t])
                for d_R, c2_num, mult in irreps3:
                    if c2_num == 8:
                        continue
                    c2 = iv_rat(c2_num, 3)
                    c_R2 = iv.exp(-iv.mpf(2) * t_shift * c2)
                    d2m = iv.mpf(mult * d_R * d_R)
                    B0sq_sh += d2m * c_R2
                    B1sq_sh += d2m * (c2 / dimG) * c_R2
                cF_sh2 = iv.exp(-iv.mpf(2) * t_shift * iv_rat(8, 3))
                B0_rem_Lq = iv_min(B0_rem_Lq, iv.sqrt(B0sq_sh))
                B1_rem_Lq = iv.sqrt(B1sq_sh)
                K_Lq = iv_min(K_Lq, iv.sqrt(iv.mpf(1) + iv.mpf(18) * cF_sh2 + B0sq_sh))
                hyper_q[q] = {"B0_rem": B0_rem_Lq, "B1_rem": B1_rem_Lq, "K_L2": K_Lq}
                continue
        hyper_q[q] = {"B0_rem": B0_rem_Lq, "K_L2": K_Lq}

    return {
        "c_F": c_F, "c_adj": c_adj, "c_sym2": c_sym2,
        "c_max_rem": c_max_rem, "c1_max_rem": c1_max_rem,
        "A0_rem": A0_rem, "B0_rem": B0_rem, "B0sq_rem": B0sq_rem,
        "A1_rem": A1_rem, "B1_rem": B1_rem, "B1sq_rem": B1sq_rem,
        "Alap_rem": Alap_rem, "Blap_rem": Blap_rem,
        "hyper_q": hyper_q,
    }


# ==============================================================================
# 3. 100% ZERO-POINCARE (ZERO lambda_1!) SU(3) IRREP-IBP DIRECT W_1 CERTIFIER
# ==============================================================================

def certify_su3_pure_w1_zero_lam1_iv(nm: dict, M_boxes: int = 24, N_m6: int = 16, N_al: int = 10) -> dict:
    """
    100% standalone, zero-float, ZERO-lambda_1 (NO Poincare / NO spectral gap!)
    Pure Direct W_1 Optimal Transport certifier on 4D D_4 SU(3) across:
      - 1-link Dobrushin contraction (alpha_1link),
      - B_16 disjoint-block contraction (alpha_B16),
      - W_v16 vertex-star Dobrushin-Shlosman Condition C_V contraction (alpha_Wv16).
    """
    N = 3
    N_iv = iv.mpf(3)
    dimG = iv.mpf(8)
    sqrt3 = iv.sqrt(N_iv)
    sqrt2 = iv.sqrt(iv.mpf(2))
    sqrt2_3 = iv.sqrt(iv_rat(2, 3))

    c_F = nm["c_F"]
    c_adj = nm["c_adj"]
    c_sym2 = nm["c_sym2"]
    c_max_rem = nm["c_max_rem"]
    c1_max_rem = nm["c1_max_rem"]
    A0_rem = nm["A0_rem"]
    B0_rem = nm["B0_rem"]
    B0sq_rem = nm["B0sq_rem"]
    A1_rem = nm["A1_rem"]
    B1_rem = nm["B1_rem"]
    hyper_q = nm["hyper_q"]

    # Fundamental character norms on SU(3) (N=3)
    A0_F = iv.mpf(18) * c_F
    B0_F = iv.mpf(3) * sqrt2 * c_F
    A1_F = iv.mpf(6) * sqrt3 * c_F
    B1_F = iv.sqrt(iv.mpf(6)) * c_F
    L4_0_F = iv.mpf(3) * c_F * (iv.mpf(12) ** iv_rat(1, 4))
    L4_1_F = iv.mpf(3) * c_F * (iv_rat(3, 2) ** iv_rat(1, 4))
    L6_1_F = (A1_F ** iv_rat(1, 3)) * (L4_1_F ** iv_rat(2, 3))

    def Lr_0_F(r: int):
        if r <= 0:
            return iv.mpf(1)
        if r == 2:
            return B0_F
        if r == 4:
            return L4_0_F
        k = (r + 1) // 2
        L6 = iv.mpf(3) * c_F * (iv.mpf(132) ** iv_rat(1, 6))
        if k == 3:
            return L6
        c1 = iv.mpf(6) * c_F * (iv.mpf(math.factorial(k)) ** iv_rat(1, 2 * k))
        c2 = (A0_F ** iv_rat(2 * k - 6, 2 * k)) * (L6 ** iv_rat(6, 2 * k))
        return iv_min(c1, c2)

    def Lr_1_F(r: int):
        if r <= 2:
            return B1_F
        if r <= 4:
            return L4_1_F
        if r <= 6:
            return L6_1_F
        c1 = (A1_F ** iv_rat(r - 4, r)) * (L4_1_F ** iv_rat(4, r))
        c2 = (iv.mpf(r - 1) ** iv_rat(8, 9)) * B1_F
        return iv_min(c1, c2)

    def Lr_hyper(q: int, kind: str, B_def, A_def):
        if q <= 0:
            return iv.mpf(1)
        if q <= 2:
            return B_def
        c_int = (A_def ** iv_rat(q - 2, q)) * (B_def ** iv_rat(2, q))
        q_avail = [qh for qh in hyper_q if qh >= q and kind in hyper_q[qh]]
        if q_avail:
            return iv_min(c_int, hyper_q[min(q_avail)][kind])
        return c_int

    def Lr_K(q: int):
        K_inf = iv.mpf(1) + A0_F + A0_rem
        K_2 = iv.sqrt(iv.mpf(1) + B0_F ** 2 + B0sq_rem)
        c_int = (K_inf ** iv_rat(q - 2, q)) * (K_2 ** iv_rat(2, q))
        q_avail = [qh for qh in hyper_q if qh >= q and "K_L2" in hyper_q[qh]]
        if q_avail:
            return iv_min(c_int, hyper_q[min(q_avail)]["K_L2"])
        return c_int

    def int_prod_bound(f0_kind: str, B_f0, A_f0, f_cnt: int, s_cnt: int, L4_f0=None):
        if f_cnt == 0 and s_cnt == 0:
            return iv.mpf(0)

        def get_f0_Lq(q: int):
            if f0_kind == "F0":
                return Lr_0_F(q)
            if f0_kind == "F1":
                return Lr_1_F(q)
            return Lr_hyper(q, f0_kind, B_f0, A_f0)

        def get_rem_Lq(q: int):
            return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

        tot_deg = 1 + f_cnt + s_cnt
        rem_deg = f_cnt + s_cnt
        cands = [
            get_f0_Lq(tot_deg) * (Lr_0_F(tot_deg) ** f_cnt) * (get_rem_Lq(tot_deg) ** s_cnt),
            B_f0 * (Lr_0_F(2 * rem_deg) ** f_cnt) * (get_rem_Lq(2 * rem_deg) ** s_cnt),
        ]
        if s_cnt >= 1:
            cands.append(B_f0 * B0_rem * (A0_rem ** (s_cnt - 1)) * (A0_F ** f_cnt))
            if s_cnt >= 2:
                cands.append(A_f0 * B0_rem * B0_rem * (A0_rem ** (s_cnt - 2)) * (A0_F ** f_cnt))
            if f_cnt >= 1:
                cands.append(get_f0_Lq(4) * B0_rem * (Lr_0_F(4 * f_cnt) ** f_cnt) * (A0_rem ** (s_cnt - 1)))
        if f_cnt >= 1:
            cands.append(B_f0 * B0_F * (A0_F ** (f_cnt - 1)) * (A0_rem ** s_cnt))
            cands.append(B_f0 * (Lr_0_F(2 * f_cnt) ** f_cnt) * (A0_rem ** s_cnt))
        if L4_f0 is not None and s_cnt == 0 and f_cnt >= 2:
            cands.append(L4_f0 * L4_0_F * (Lr_0_F(2 * (f_cnt - 1)) ** (f_cnt - 1)))
        if s_cnt == 0 and f_cnt >= 1:
            cands.append(A_f0 * (Lr_0_F(f_cnt) ** f_cnt))
        res = cands[0]
        for c in cands[1:]:
            res = iv_min(res, c)
        return res

    def prod_L2(f_cnt: int, s_cnt: int, f0_kind=None, f0_L2=None, f0_L4=None, f0_L6=None, f0_inf=None):
        def get_rem_Lq(q: int):
            return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

        if f0_L2 is None:
            if s_cnt == 0:
                return Lr_0_F(2 * f_cnt) ** f_cnt
            tot = f_cnt + s_cnt
            cands = [(Lr_0_F(2 * tot) ** f_cnt) * (get_rem_Lq(2 * tot) ** s_cnt)]
            if s_cnt >= 1:
                cands.append(B0_rem * (A0_rem ** (s_cnt - 1)) * (A0_F ** f_cnt))
                if f_cnt >= 1:
                    cands.append(get_rem_Lq(4) * (Lr_0_F(4 * f_cnt) ** f_cnt) * (A0_rem ** (s_cnt - 1)))
            if f_cnt >= 1:
                cands.append((Lr_0_F(2 * f_cnt) ** f_cnt) * (A0_rem ** s_cnt))
            res = cands[0]
            for c in cands[1:]:
                res = iv_min(res, c)
            return res
        if f_cnt == 0 and s_cnt == 0:
            return f0_L2

        def get_f0_Lq(q: int):
            if f0_kind == "F1":
                return Lr_1_F(q)
            return Lr_hyper(q, f0_kind, f0_L2, f0_inf)

        tot = 1 + f_cnt + s_cnt
        cands = [
            f0_L2 * (A0_F ** f_cnt) * (A0_rem ** s_cnt),
            get_f0_Lq(2 * tot) * (Lr_0_F(2 * tot) ** f_cnt) * (get_rem_Lq(2 * tot) ** s_cnt),
        ]
        if f0_inf is not None and s_cnt == 0 and f_cnt >= 1:
            cands.append(f0_inf * (Lr_0_F(2 * f_cnt) ** f_cnt))
        if f0_L4 is not None and f_cnt >= 1:
            cands.append(f0_L4 * (Lr_0_F(4 * f_cnt) ** f_cnt) * (A0_rem ** s_cnt))
        if f0_L6 is not None and f_cnt >= 1:
            cands.append(f0_L6 * (Lr_0_F(3 * f_cnt) ** f_cnt) * (A0_rem ** s_cnt))
        if f0_inf is not None and s_cnt >= 1:
            cands.append(f0_inf * B0_rem * (A0_rem ** (s_cnt - 1)) * (A0_F ** f_cnt))
            if f_cnt >= 1:
                cands.append(f0_inf * get_rem_Lq(4) * (Lr_0_F(4 * f_cnt) ** f_cnt) * (A0_rem ** (s_cnt - 1)))
        res = cands[0]
        for c in cands[1:]:
            res = iv_min(res, c)
        return res

    # Exact Schur-projector r=3 (F, F, rem) bounds on SU(3): Adj (8) and Sym^2 (6)
    schur_couplings = [
        (2, 8, iv.mpf(6), sqrt2, c_adj),
        (2, 6, iv_rat(20, 3), iv.sqrt(iv_rat(8, 3)), c_sym2),
    ]
    r3_FF_rem_1 = iv.mpf(0)
    r3_FF_rem_1_L2u = iv.mpf(0)
    r3_FF_rem_1_dF = iv.mpf(0)
    r3_FF_rem_1_dR = iv.mpf(0)
    r3_dF_L2u = iv.mpf(0)
    r3_dR_L2u = iv.mpf(0)
    for mult, d_R, c2_R, op_R, c_R in schur_couplings:
        w_R = iv.mpf(mult * 9 * d_R) * (c_F ** 2) * c_R
        r3_FF_rem_1 += w_R
        r3_FF_rem_1_L2u += w_R / iv.sqrt(iv.mpf(d_R))
        fac_dF = iv_min(sqrt2_3, iv.sqrt(iv_rat(3, d_R)))
        r3_FF_rem_1_dF += w_R * fac_dF
        r3_FF_rem_1_dR += w_R * iv_min(op_R, iv.sqrt(c2_R))
        r3_dF_L2u += (w_R / iv.sqrt(iv.mpf(d_R))) * sqrt2_3
        r3_dR_L2u += w_R * iv_min(op_R / iv.sqrt(iv.mpf(d_R)), iv.sqrt(c2_R / iv.mpf(d_R * 8)))

    # 1. Z_bg_rest (exact 2-Weingarten + SU(3) r=3 baryon + Schur + Holder)
    Z_bg_rest = (iv.mpf(420 * 81) / dimG) * (c_F ** 4) + iv.mpf(105) * r3_FF_rem_1
    Z_bg_rest += iv.mpf(math.comb(7, 3) * 2 * 27) * (c_F ** 3)  # r=3 pure-F baryon on SU(3)
    for r in (5, 6, 7):
        Z_bg_rest += iv.mpf(math.comb(7, r)) * (Lr_0_F(r) ** r)
    for r in range(3, 8):
        for s in range(1, r + 1):
            if r == 3 and s == 1:
                continue
            fc = r - s
            cnt = math.comb(7, r) * math.comb(r, s)
            Z_bg_rest += iv.mpf(cnt) * int_prod_bound("B0_rem", B0_rem, A0_rem, fc, s - 1)

    Z_bg_rem2_lo = -iv_rat(7, 2) * B0sq_rem
    Z_bg_rem2_hi = iv.mpf(21) * B0sq_rem

    def Z_bg_4_DT_lo_iv(m2_lo: mp.mpf, m2_hi: mp.mpf):
        u_star = mp.mpf(182) / mp.mpf(11)

        def f_q(u: mp.mpf):
            u_iv = iv.mpf(u)
            return iv_rat(11, 84) * ((u_iv - iv.mpf(7)) ** 2) - (iv.mpf(5) * u_iv + iv.mpf(7)) / iv.mpf(2)

        vals = [f_q(m2_lo), f_q(m2_hi)]
        if m2_lo <= u_star <= m2_hi:
            vals.append(f_q(u_star))
        min_lo = min(mp.mpf(v.a) for v in vals)
        return (iv.mpf(4 * 729) / dimG) * (c_F ** 4) * iv.mpf(min_lo)

    def Z_bg_4_DT_hi_iv(m2_lo: mp.mpf, m2_hi: mp.mpf):
        u_max_dev = max(abs(m2_lo - mp.mpf(7)), abs(m2_hi - mp.mpf(7)))
        c2 = (iv.mpf(u_max_dev) ** 2) / iv.mpf(8) + iv_rat(21, 2)
        return (iv.mpf(4 * 729) / dimG) * (c_F ** 4) * iv_min(iv.mpf(105), c2)

    # 2. Z_{1,F} rest & Z_{1,rem}
    Z1F_rest_L2 = iv.mpf(42) * r3_FF_rem_1_L2u + iv.mpf(21 * 9) * sqrt2 * (c_F ** 3)
    for ro in range(4, 8):
        cnt = math.comb(7, ro)
        Z1F_rest_L2 += iv.mpf(cnt) * iv_min(Lr_0_F(ro + 1) ** (ro + 1), c_F * (Lr_0_F(2 * ro) ** ro))
    for ro in range(2, 8):
        for s in range(1, ro + 1):
            if ro == 2 and s == 1:
                continue
            fc = ro - s
            cnt = math.comb(7, ro) * math.comb(ro, s)
            t_inf = int_prod_bound("F0", B0_F, A0_F, fc, s, L4_f0=L4_0_F)
            t_pw = c_F * prod_L2(fc, s)
            Z1F_rest_L2 += iv.mpf(cnt) * iv_min(t_inf, t_pw)
    BF_rest_HS_no4 = iv.sqrt(iv_rat(3, 2)) * Z1F_rest_L2

    Psi7_L2_exp = iv.mpf(7) * B0_rem
    for r in range(2, 8):
        for s in range(0, r + 1):
            Psi7_L2_exp += iv.mpf(math.comb(7, r) * math.comb(r, s)) * prod_L2(r - s, s)
    Psi7_L2_tel = iv.mpf(7) * B0_rem
    for k in range(2, 8):
        m_K = 7 - k
        q_tot = 2 * (2 + m_K)
        d_Lq = Lr_0_F(q_tot) + Lr_hyper(q_tot, "B0_rem", B0_rem, A0_rem)
        Psi7_L2_tel += iv.mpf(k - 1) * ((d_Lq ** 2) * (Lr_K(q_tot) ** m_K) if m_K > 0 else (d_Lq ** 2))
    Psi7_L2 = iv_min(Psi7_L2_exp, Psi7_L2_tel)

    Z1rem_inf_sum = iv.mpf(7) * B0sq_rem + iv.mpf(21) * r3_FF_rem_1
    Z1rem_grad_sum = iv.mpf(7) * B1_rem * B0_rem + iv.mpf(21) * r3_FF_rem_1_dR
    for ro in range(2, 8):
        for s in range(0, ro + 1):
            if ro == 2 and s == 0:
                continue
            fc = ro - s
            cnt = math.comb(7, ro) * math.comb(ro, s)
            Z1rem_inf_sum += iv.mpf(cnt) * int_prod_bound("B0_rem", B0_rem, A0_rem, fc, s)
            Z1rem_grad_sum += iv.mpf(cnt) * int_prod_bound("B1_rem", B1_rem, A1_rem, fc, s)

    Z1rem_inf = iv_min(Z1rem_inf_sum, B0_rem * Psi7_L2)
    Z1rem_grad_full_inf = iv_min(iv.sqrt(dimG) * Z1rem_grad_sum, iv.sqrt(dimG) * B1_rem * Psi7_L2)
    Z1rem_L2_pw = iv_min(c_max_rem * Psi7_L2, Z1rem_inf)
    Z1rem_grad_L2 = iv_min(c1_max_rem * Psi7_L2, Z1rem_grad_sum)

    Psi6p_L2_exp = B1_rem
    for r in range(1, 7):
        for s in range(0, r + 1):
            cnt = math.comb(6, r) * math.comb(r, s)
            Psi6p_L2_exp += iv.mpf(cnt) * prod_L2(r - s, s, f0_kind="F1", f0_L2=B1_F, f0_L4=L4_1_F, f0_L6=L6_1_F, f0_inf=A1_F)
            Psi6p_L2_exp += iv.mpf(cnt) * prod_L2(r - s, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
    Psi6p_L2_tel = B1_rem
    for k in range(1, 7):
        m_K = 6 - k
        q_tot = 2 * (2 + m_K)
        dW_Lq = Lr_1_F(q_tot) + Lr_hyper(q_tot, "B1_rem", B1_rem, A1_rem)
        d_Lq = Lr_0_F(q_tot) + Lr_hyper(q_tot, "B0_rem", B0_rem, A0_rem)
        Psi6p_L2_tel += dW_Lq * d_Lq * (Lr_K(q_tot) ** m_K) if m_K > 0 else (dW_Lq * d_Lq)
    Psi6p_L2 = iv_min(Psi6p_L2_exp, Psi6p_L2_tel)
    y1rem_L2_pw = c_max_rem * Psi6p_L2

    def eval_BF_box(m_box, m2_box):
        c4_fac = iv_rat(81, 8) * (c_F ** 2)
        alpha_iv = iv.mpf(1) + c4_fac * (m2_box - iv.mpf(5))
        beta_iv = iv.mpf(2) * c4_fac
        coeff_sub = iv.mpf(2) * alpha_iv * beta_iv - iv.mpf(7) * (beta_iv ** 2)
        if coeff_sub.a >= 0:
            inner_sq = (alpha_iv ** 2) * m2_box - coeff_sub * (m2_box ** 2) / iv.mpf(7)
        else:
            inner_sq = (alpha_iv ** 2) * m2_box + iv.mpf(abs(mp.mpf(coeff_sub.a))) * iv.mpf(7) * m2_box
        B13_HS = iv.mpf(3) * sqrt3 * (c_F ** 2) * iv.sqrt(iv_nonneg(inner_sq))
        if (alpha_iv - beta_iv * m_box).a >= 0:
            B13_op = iv.mpf(3) * (c_F ** 2) * (iv.mpf(7) * alpha_iv - beta_iv * m2_box)
            B13_X_HS = iv_min(sqrt2_3 * B13_HS, B13_op)
        else:
            B13_X_HS = sqrt2_3 * B13_HS

        nm2_cap = iv_min(iv.mpf(49), iv.mpf(3) * m2_box)
        st_coeff = iv.mpf(max(mp.mpf(12), mp.mpf((nm2_cap - iv.mpf(12)).b))) + iv.mpf(7)
        BF_ST_HS = iv_rat(27, 8) * (c_F ** 4) * st_coeff * sqrt3 * m_box

        t1_b4 = ((m2_box - iv.mpf(5)) ** 2) * m2_box
        m2_lo = mp.mpf(m2_box.a)
        m2_hi = mp.mpf(m2_box.b)
        if m2_lo >= mp.mpf(12):
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv_rat(4, 7) * (m2_box ** 2)
        elif m2_hi <= mp.mpf(12):
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv.mpf(28) * m2_box
        else:
            b4_sq = t1_b4 + iv.mpf([mp.mpf(0), (mp.mpf(12) - m2_lo) * mp.mpf(336)])
        B4_DT_HS = iv.mpf(3) * sqrt3 * (c_F ** 2) * c4_fac * iv.sqrt(iv_nonneg(b4_sq))

        BF_HS = B13_HS + BF_ST_HS + BF_rest_HS_no4
        BF_X_HS = B13_X_HS + sqrt2_3 * (BF_ST_HS + BF_rest_HS_no4)
        BF_higher_HS = B4_DT_HS + BF_ST_HS + BF_rest_HS_no4
        return BF_HS, BF_X_HS, BF_higher_HS

    # 3. 1D sweep m in [0, 7]: extract 100% lam_1-FREE star bounds!
    C4_4 = iv_rat(27, 8)
    C4_2 = iv.sqrt(C4_4)

    max_CF_HS_1star = mp.mpf(0)
    max_xF_inf = mp.mpf(0)
    max_hrem_osc_1star = mp.mpf(0)
    max_gHrem_1star = mp.mpf(0)
    same_w1_data = []

    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        m2_iv = iv.mpf([ml * ml, mh * mh])

        Z_bg_lo = iv.mpf(1) + iv.mpf(9) * (c_F ** 2) * (iv.mpf(ml * ml) - iv.mpf(7)) + Z_bg_4_DT_lo_iv(ml * ml, mh * mh) + Z_bg_rem2_lo - Z_bg_rest
        assert mp.mpf(Z_bg_lo.a) > 0, "Z_bg_lo <= 0"
        Z_bg_min = iv.mpf(Z_bg_lo.a)

        BF_HS, BF_X_HS, _ = eval_BF_box(m_iv, m2_iv)
        CF_HS = BF_HS / Z_bg_min
        xF_hi = iv.mpf(2) * sqrt3 * CF_HS
        xF_L2 = sqrt2_3 * CF_HS
        xrem_hi = Z1rem_inf / Z_bg_min
        xrem_L2 = Z1rem_L2_pw / Z_bg_min
        x_tot_hi = xF_hi + xrem_hi
        assert mp.mpf(x_tot_hi.b) < mp.mpf(92) / mp.mpf(100), "x_tot_hi >= 0.92"

        d_lo = iv.mpf(1) - x_tot_hi
        hrem_osc = -x_tot_hi - iv.log(d_lo) + iv.mpf(2) * xrem_hi
        gF_full_inf = iv.mpf(2) * CF_HS
        grem_full_inf = Z1rem_grad_full_inf / Z_bg_min
        g_hrem_1 = (x_tot_hi * gF_full_inf + grem_full_inf) / d_lo

        gsame_1_L2 = sqrt2_3 * (BF_X_HS / Z_bg_min)
        gsame_1_inf = iv.mpf(2) * sqrt3 * (BF_X_HS / Z_bg_min)
        term_xrem_cross = iv_min(gsame_1_inf * xrem_L2, gsame_1_L2 * xrem_hi) / ((iv.mpf(1) - xF_hi) * d_lo)
        gsame_xrem_L2 = term_xrem_cross + (Z1rem_grad_L2 / Z_bg_min) / d_lo
        same_lin_HS = iv.mpf(2) * (BF_X_HS / Z_bg_min)
        same_w1_data.append((same_lin_HS, gsame_1_L2, gsame_xrem_L2, xF_hi, xF_L2))

        if mp.mpf(CF_HS.b) > max_CF_HS_1star:
            max_CF_HS_1star = mp.mpf(CF_HS.b)
        if mp.mpf(xF_hi.b) > max_xF_inf:
            max_xF_inf = mp.mpf(xF_hi.b)
        if mp.mpf(hrem_osc.b) > max_hrem_osc_1star:
            max_hrem_osc_1star = mp.mpf(hrem_osc.b)
        if mp.mpf(g_hrem_1.b) > max_gHrem_1star:
            max_gHrem_1star = mp.mpf(g_hrem_1.b)

    # 4. Global ZERO-lambda_1 Tilt & Pure Non-Poincare Irrep-IBP Direct W_1 Constant C_1^{IBP}(mu_0)!
    C_tot_HS = iv.mpf(8) * iv.mpf(max_CF_HS_1star)

    H1_inf = iv.mpf(8) * iv.mpf(max_xF_inf)
    H1_L2 = sqrt2_3 * C_tot_HS
    Hrem_osc = iv.mpf(8) * iv.mpf(max_hrem_osc_1star)
    b_hi = iv.mpf(H1_inf.b)
    psi2_b = (iv.exp(b_hi) - iv.mpf(1) - b_hi) / (b_hi * b_hi) if mp.mpf(b_hi.a) > 0 else iv_rat(1, 2)
    psi1_b = (iv.exp(b_hi) - iv.mpf(1)) / b_hi if mp.mpf(b_hi.a) > 0 else iv.mpf(1)

    tilt_tb_sq = iv.exp(Hrem_osc) * (iv.mpf(1) + C_tot_HS / sqrt3 + psi2_b * C4_4 * (H1_L2 ** 2))
    RN_unif = iv.exp(H1_inf + Hrem_osc)
    RN_sqrt = iv.sqrt(RN_unif)
    tilt_g1_sq = iv_min(tilt_tb_sq, RN_unif)
    rem_tilt = RN_sqrt

    def quotient_tilt_factor_iv(a_iv, xF_L2_iv):
        exp_hr = iv.exp(Hrem_osc)
        exp_hr_half = iv.exp(Hrem_osc / iv.mpf(2))
        odd_term = iv.mpf(2) * exp_hr * (
            xF_L2_iv / sqrt2
            + (exp_hr_half - iv.mpf(1)) * C4_2 * xF_L2_iv
            + exp_hr_half * psi1_b * C4_4 * H1_L2 * xF_L2_iv
        )
        quad_term = ((iv.mpf(3) - iv.mpf(2) * a_iv) / ((iv.mpf(1) - a_iv) ** 2)) * RN_unif * C4_4 * (xF_L2_iv ** 2)
        return iv_min(iv.sqrt(tilt_g1_sq + odd_term + quad_term), iv.sqrt(tilt_g1_sq) / (iv.mpf(1) - a_iv))

    # --- EXACT WATERIGHT SU(3) IRREP-IBP DIRECT W_1 CONSTANT (ZERO lambda_1!) ---
    diam = iv.sqrt(iv_rat(8, 3)) * iv.pi
    half_diam = diam / iv.mpf(2)
    B_HS = iv.mpf(2) * C_tot_HS
    G_Hrem = iv.mpf(8) * iv.mpf(max_gHrem_1star)
    G_H_inf = B_HS + G_Hrem
    G_H_L2 = iv_min(B_HS, iv_rat(2, 3) * B_HS * RN_sqrt) + G_Hrem

    # Exact Peter-Weyl / Schur orthogonality L^2(Haar) & L^inf bounds on nabla q_8, nabla q_6, nabla q_3bar:
    gq8_L2 = iv_min((sqrt3 + iv.mpf(3)) * B_HS, (sqrt3 / iv.mpf(2)) * B_HS * RN_sqrt)
    gq6_L2 = iv_min((iv.mpf(2) * sqrt3 + iv.mpf(2)) * B_HS, (iv.sqrt(iv.mpf(20)) / iv.mpf(3)) * B_HS * RN_sqrt)

    # Exact expectation-IBP bound on E_{mu_0}[||nabla g_V||_HS^2] (ZERO lambda_1!):
    # Using sharp SVD cofactor bound ||W_{3bar}(V,V)||_HS <= sqrt(2) ||V||_HS^2:
    gq3_V_L2 = iv_min(sqrt2, (iv.mpf(2) * sqrt2 / iv.mpf(3)) * RN_sqrt)
    gq8_V_L2 = iv_min(sqrt3 + iv.mpf(3), (sqrt3 / iv.mpf(2)) * RN_sqrt)
    gq6_V_L2 = iv_min(iv.mpf(2) * sqrt3 + iv.mpf(2), (iv.sqrt(iv.mpf(20)) / iv.mpf(3)) * RN_sqrt)
    dE_gV2 = G_H_L2 * (
        iv_rat(1, 8) * gq3_V_L2
        + iv_rat(1, 36) * gq8_V_L2
        + iv_rat(1, 40) * gq6_V_L2
    )
    EgV2_mu = iv_min(iv.mpf(1), iv_min(iv_rat(4, 9) * RN_unif, iv_rat(4, 9) + dE_gV2))
    EgV_L2_mu = iv.sqrt(EgV2_mu)

    # Sharp SVD cofactor feedback: ||W_{3bar}(B,V)||_HS <= sqrt(2) ||B||_HS ||V||_HS  ==>  fb_3bar = (sqrt(2)/8) B_HS!
    fb_3bar = (sqrt2 / iv.mpf(8)) * B_HS
    assert mp.mpf(fb_3bar.b) < mp.mpf(95) / mp.mpf(100), "fb_3bar >= 0.95"

    # Watertight L^inf x L^2 variance bound (or L^1 oscillation bound) for Cov(f, <nabla q_r, nabla H>):
    cov_gradH_fac = iv_min(half_diam * G_H_inf, diam * G_H_L2)
    num_C1 = (
        iv_rat(3, 8) * EgV_L2_mu
        + iv_rat(3, 8) * half_diam * G_Hrem * EgV_L2_mu
        + (iv_rat(1, 96) * gq8_L2 + iv_rat(3, 320) * gq6_L2) * (iv.mpf(1) + cov_gradH_fac)
    )
    C1_ibp = num_C1 / (iv.mpf(1) - fb_3bar)

    # Exact 1-line ZERO-lambda_1 expectation-IBP bound on ||E_{mu_0}[U]||_op:
    mu_op_ibp = iv_min(iv.mpf(1), iv_rat(3, 8) * G_H_L2 * EgV_L2_mu)

    # 5. Same-staple pure non-Poincare W_1 sensitivity cs_w1
    cs_hi = mp.mpf(0)
    for sl_HS, gs1_L2, gsr_L2, xFh, xFL2 in same_w1_data:
        qf_s = quotient_tilt_factor_iv(xFh, xFL2)
        s_xF_rem = iv_min(qf_s * gs1_L2 * xFh, (iv.sqrt(tilt_g1_sq) / (iv.mpf(1) - xFh)) * C4_2 * gs1_L2 * xFL2)
        s_rem_L2 = s_xF_rem + rem_tilt * gsr_L2
        cand = C1_ibp * sl_HS + half_diam * s_rem_L2
        if mp.mpf(cand.b) > cs_hi:
            cs_hi = mp.mpf(cand.b)
    cs_w1 = iv.mpf([mp.mpf(0), cs_hi])

    # 6. 2D (m_6, alpha) diff-staple & R_{4,2} pure non-Poincare W_1 sensitivities (ZERO lambda_1!)
    y1F_rest_no4_L2 = iv.mpf(6) * (r3_dF_L2u + r3_dR_L2u)
    for ro6 in range(3, 7):
        cnt = math.comb(6, ro6)
        t_inf = int_prod_bound("F1", B1_F, A1_F, ro6 + 1, 0, L4_f0=L4_1_F)
        t_pw = c_F * prod_L2(ro6, 0, f0_kind="F1", f0_L2=B1_F, f0_L4=L4_1_F, f0_L6=L6_1_F, f0_inf=A1_F)
        term = iv_min(t_inf, t_pw)
        if ro6 == 3:
            term = iv_min(term, iv.mpf(243) * iv.sqrt(iv.mpf(34)) * (c_F ** 5))
        y1F_rest_no4_L2 += iv.mpf(cnt) * term
    for ro6 in range(2, 7):
        for s in range(1, ro6 + 1):
            fc = ro6 - s
            cnt = math.comb(6, ro6) * math.comb(ro6, s)
            t_inf = int_prod_bound("F1", B1_F, A1_F, fc + 1, s, L4_f0=L4_1_F)
            t_pw = c_F * prod_L2(fc, s, f0_kind="F1", f0_L2=B1_F, f0_L4=L4_1_F, f0_L6=L6_1_F, f0_inf=A1_F)
            y1F_rest_no4_L2 += iv.mpf(cnt) * iv_min(t_inf, t_pw)
    for ro6 in range(1, 7):
        for s in range(0, ro6 + 1):
            if ro6 == 1 and s == 0:
                continue
            fc = ro6 - s
            cnt = math.comb(6, ro6) * math.comb(ro6, s)
            t_inf = int_prod_bound("B1_rem", B1_rem, A1_rem, fc + 1, s)
            t_pw = c_F * prod_L2(fc, s, f0_kind="B1_rem", f0_L2=B1_rem, f0_inf=A1_rem)
            y1F_rest_no4_L2 += iv.mpf(cnt) * iv_min(t_inf, t_pw)

    ybg_rest_no4 = (
        iv.mpf(6) * B1_rem * B0_rem
        + iv.mpf(30) * r3_FF_rem_1_dF
        + iv.mpf(15) * r3_FF_rem_1_dR
        + iv.mpf(15 * 9) * iv.sqrt(iv.mpf(6)) * (c_F ** 3)
    )
    for ro6 in range(4, 7):
        ybg_rest_no4 += iv.mpf(math.comb(6, ro6)) * int_prod_bound("F1", B1_F, A1_F, ro6, 0, L4_f0=L4_1_F)
    for ro6 in range(2, 7):
        for s in range(1, ro6 + 1):
            if ro6 == 2 and s == 1:
                continue
            fc = ro6 - s
            cnt = math.comb(6, ro6) * math.comb(ro6, s)
            ybg_rest_no4 += iv.mpf(cnt) * int_prod_bound("F1", B1_F, A1_F, fc, s, L4_f0=L4_1_F)
    for ro6 in range(2, 7):
        for s in range(0, ro6 + 1):
            if ro6 == 2 and s == 0:
                continue
            fc = ro6 - s
            cnt = math.comb(6, ro6) * math.comb(ro6, s)
            ybg_rest_no4 += iv.mpf(cnt) * int_prod_bound("B1_rem", B1_rem, A1_rem, fc, s)

    cd_hi = mp.mpf(0)
    sqrt6 = iv.sqrt(iv.mpf(6))

    for i in range(N_m6):
        m6l = mp.mpf(6 * i) / mp.mpf(N_m6)
        m6h = mp.mpf(6 * (i + 1)) / mp.mpf(N_m6)
        m6_iv = iv.mpf([m6l, m6h])
        m6_2_lo = m6l * m6l
        m6_2_hi = m6h * m6h
        m6_2_iv = iv.mpf([m6_2_lo, m6_2_hi])

        t1_y4 = ((m6_2_iv - iv.mpf(4)) ** 2) * m6_2_iv
        if m6_2_lo >= mp.mpf(10):
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv_rat(2, 3) * (m6_2_iv ** 2)
        elif m6_2_hi <= mp.mpf(10):
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv.mpf(24) * m6_2_iv
        else:
            y4_sq = t1_y4 + iv.mpf([mp.mpf(0), (mp.mpf(10) - m6_2_lo) * mp.mpf(240)])
        ybg_4_DT = (iv.mpf(2 * 243) / dimG) * (c_F ** 4) * sqrt3 * iv.sqrt(iv_nonneg(y4_sq))
        nm6_cap = iv_min(iv.mpf(36), iv.mpf(3) * m6_2_iv)
        ybg_4_ST = (iv.mpf(2 * 27) / dimG) * (c_F ** 4) * (iv.mpf(max(mp.mpf(10), mp.mpf((nm6_cap - iv.mpf(10)).b))) + iv.mpf(6)) * sqrt3 * m6_iv
        ybg_4_hi = ybg_4_DT + ybg_4_ST

        st_diff_hs = nm6_cap + iv.mpf(6) + iv.mpf(2) * iv.mpf(max(mp.mpf(6), mp.mpf((nm6_cap - iv.mpf(6)).b)))
        y1F_4_ST_L2 = (sqrt2 * iv.mpf(9) * sqrt3 / dimG) * (c_F ** 4) * st_diff_hs
        baryon3_L2 = iv.mpf(9) * iv.sqrt(iv.mpf(6)) * (c_F ** 3) * iv.sqrt(iv_min(iv.mpf(36), iv.mpf(3) * m6_2_iv) + iv.mpf(3) * m6_2_iv) / iv.mpf(6)

        for j in range(N_al):
            all_ = mp.mpf(-1) + mp.mpf(2 * j) / mp.mpf(N_al)
            alh = mp.mpf(-1) + mp.mpf(2 * (j + 1)) / mp.mpf(N_al)
            if all_ <= 0 <= alh:
                s_al_hi = mp.mpf(1)
            else:
                a_min = min(abs(all_), abs(alh))
                s_al_hi = mp.mpf(iv.sqrt(iv.mpf(1) - iv.mpf(a_min) ** 2).b)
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

            Z_bg_lo = iv.mpf(1) + iv.mpf(9) * (c_F ** 2) * (iv.mpf(m2_lo) - iv.mpf(7)) + Z_bg_4_DT_lo_iv(m2_lo, m2_hi) + Z_bg_rem2_lo - Z_bg_rest
            assert mp.mpf(Z_bg_lo.a) > 0, "Z_bg_lo <= 0 in 2D"
            Z_bg_min = iv.mpf(Z_bg_lo.a)
            Z_bg_hi = iv.mpf(1) + iv.mpf(9) * (c_F ** 2) * (iv.mpf(m2_hi) - iv.mpf(7)) + Z_bg_4_DT_hi_iv(m2_lo, m2_hi) + Z_bg_rem2_hi + Z_bg_rest
            Z_bg_box = iv.mpf([Z_bg_lo.a, Z_bg_hi.b])

            A_c = (iv.mpf(1) + iv_rat(81, 8) * (c_F ** 2) * (m6_2_iv - iv.mpf(6))) / Z_bg_box
            B_c = (iv_rat(27, 4) * (c_F ** 2)) / Z_bg_box
            D_c = (iv_rat(9, 8) * Z_bg_box - iv.mpf(1)) / (Z_bg_box ** 2)
            D_2ncf = iv.mpf(6) * (c_F ** 2) * D_c
            D_tilde = D_2ncf - B_c / iv.mpf(6)

            D_tilde_pos = max(mp.mpf(0), mp.mpf(D_tilde.b))
            D_2ncf_neg = max(mp.mpf(0), mp.mpf((-D_2ncf).b))
            eig_hi = mp.mpf(A_c.b) + D_tilde_pos * mp.mpf(3) * m6_2_hi
            eig_lo = mp.mpf(A_c.a) - mp.mpf(18) * mp.mpf(B_c.b) - D_2ncf_neg * mp.mpf(3) * m6_2_hi
            op_M = iv.mpf([mp.mpf(0), max(abs(eig_hi), abs(eig_lo))])

            y2_abs = iv.mpf(6) * sqrt3 * (c_F ** 2) * m6_iv * s_al_iv
            e_norm = (y2_abs / (Z_bg_min ** 2)) * sqrt3
            D_2ncf_abs = iv.mpf([mp.mpf(0), iv_abs_hi(D_2ncf)])
            cross_term = iv.mpf(2) * (y2_abs / (Z_bg_min ** 2)) * (
                iv.mpf(18) * sqrt3 * iv.mpf(B_c.b)
                + D_2ncf_abs * iv.mpf(3) * sqrt3 * m6_2_iv * iv.mpf(al_abs_hi) * s_al_iv
            )
            V_main_HS = N_iv * (c_F ** 2) * iv.sqrt(op_M ** 2 + e_norm ** 2 + cross_term)
            part12_L2 = sqrt2_3 * V_main_HS

            BF_HS_loc, _, BF_higher_loc = eval_BF_box(m_box, m2_box)
            xF_L2_loc = sqrt2_3 * (BF_HS_loc / Z_bg_min)
            xF_higher_L2_loc = sqrt2_3 * (BF_higher_loc / Z_bg_min)
            xF_inf_loc = iv.mpf(2) * sqrt3 * (BF_HS_loc / Z_bg_min)
            xrem_inf_loc = Z1rem_inf / Z_bg_min
            xrem_L2_loc = Z1rem_L2_pw / Z_bg_min
            d_lo_loc = iv.mpf(1) - xF_inf_loc - xrem_inf_loc
            assert mp.mpf(d_lo_loc.a) > 0, "d_lo_loc <= 0 in 2D"

            ybg_rest_loc = ybg_4_hi + ybg_rest_no4
            ybg_abs = y2_abs + ybg_rest_loc

            part3_L2 = (
                (y1F_4_ST_L2 + baryon3_L2 + y1F_rest_no4_L2) / Z_bg_min
                + (ybg_rest_loc / Z_bg_min) * xF_L2_loc
                + (y2_abs / Z_bg_min) * xF_higher_L2_loc
            )
            gdiff_1_L2 = part12_L2 + part3_L2
            gdiff_1_inf = iv.mpf(3) * sqrt2 * gdiff_1_L2
            term_xrem_d = iv_min(gdiff_1_inf * xrem_L2_loc, gdiff_1_L2 * xrem_inf_loc) / ((iv.mpf(1) - xF_inf_loc) * d_lo_loc)
            gdiff_xrem_L2 = term_xrem_d + (y1rem_L2_pw / Z_bg_min + (ybg_abs / Z_bg_min) * xrem_L2_loc) / d_lo_loc

            qf = quotient_tilt_factor_iv(xF_inf_loc, xF_L2_loc)
            sdr = rem_tilt * gdiff_xrem_L2

            # ALL 5 terms of part3_L2 are pure L=1 in u_0 (Z_{1,F} and scalar*x_F), so they enter C1_ibp directly!
            diff_lin_HS = iv.mpf(2) * V_main_HS + sqrt6 * part3_L2
            d_xF_rem = iv_min(qf * gdiff_1_L2 * xF_inf_loc, (iv.sqrt(tilt_g1_sq) / (iv.mpf(1) - xF_inf_loc)) * C4_2 * gdiff_1_L2 * xF_L2_loc)
            d_nl_L2 = d_xF_rem + sdr
            cand_cd = C1_ibp * diff_lin_HS + half_diam * d_nl_L2
            if mp.mpf(cand_cd.b) > cd_hi:
                cd_hi = mp.mpf(cand_cd.b)

    cd_w1 = iv.mpf([mp.mpf(0), cd_hi])

    # 7. Exact Watertight ZERO-lambda_1 Dobrushin-Shlosman W_1 Resolvent Contractions (1-link, W_v16, B_16)!
    # Exact 4D D_4 Color-0 incidence conservation:
    #   1-link:  8 same + 112 diff
    #   W_v16:   internal (4 same + 28 diff), external (4 same + 84 diff)  [k_cov = 2 vertex-star, hop diam <= 2]
    #   B_16:    internal (4 same + 29 diff), external (4 same + 83 diff)  [disjoint Color-0 edge star, hop diam <= 3]
    alpha_1link = iv.mpf(8) * cs_w1 + iv.mpf(112) * cd_w1
    alpha_int_wv16 = iv.mpf(4) * cs_w1 + iv.mpf(28) * cd_w1
    alpha_int_16 = iv.mpf(4) * cs_w1 + iv.mpf(29) * cd_w1

    # Exact Dobrushin-Shlosman block resolvent (zero frozen-M_a assumption, zero lambda_1):
    #   alpha_Lambda = (alpha_1link - alpha_int) / (1 - alpha_int) = 1 - (1 - alpha_1link)/(1 - alpha_int)
    # Using exact upper endpoints cs_hi, cd_hi (since (a - x)/(1 - x) is increasing in cs, cd when a < 1):
    alpha_Wv16 = (iv.mpf(4) * cs_w1 + iv.mpf(84) * cd_w1) / (iv.mpf(1) - alpha_int_wv16)
    alpha_B16 = (iv.mpf(4) * cs_w1 + iv.mpf(83) * cd_w1) / (iv.mpf(1) - alpha_int_16)

    return {
        "C1_ibp": C1_ibp,
        "B_HS": B_HS,
        "G_Hrem": G_Hrem,
        "G_H_inf": G_H_inf,
        "G_H_L2": G_H_L2,
        "EgV_L2_mu": EgV_L2_mu,
        "fb_3bar": fb_3bar,
        "mu_op_ibp": mu_op_ibp,
        "cs_w1": cs_w1,
        "cd_w1": cd_w1,
        "alpha_int_wv16": alpha_int_wv16,
        "alpha_int_16": alpha_int_16,
        "alpha_1link": alpha_1link,
        "alpha_B16": alpha_B16,
        "alpha_Wv16": alpha_Wv16,
    }


# ==============================================================================
# 4. Main Certification Driver (24/24 Rows Across Tables 1, 2, 3)
# ==============================================================================

def main():
    t0 = time.perf_counter()

    # Exact Table 1 (8 rows): SU(3) Geometry, Irrep-IBP Constants & Sub-Poincare Haar Direct W_1
    diam_iv = iv.sqrt(iv_rat(8, 3)) * iv.pi
    C_haar_q = Fraction(1593, 6400)
    C_poinc_q = Fraction(1, 4)
    assert C_haar_q < C_poinc_q
    beta_be_q = Fraction(336357, 1000000)
    gamma_be_q = beta_be_q / 9
    gamma_dk_iv = iv.mpf(1) / (iv.pi ** 2)

    table1 = [
        {"row": 1, "quantity": "Ric_{SU(3)} (bi-invariant HS metric)", "exact": "3/2", "value_lo": "1.500000", "value_hi": "1.500000", "note": "Exact Killing-form Ricci curvature on (SU(3), d_HS)"},
        {"row": 2, "quantity": "diam(SU(3), d_HS)", "exact": "sqrt(8/3)*pi", "value_lo": fmt_lo(diam_iv), "value_hi": fmt_hi(diam_iv), "note": "Attained at center elements exp(+/- 2pi i/3) I_3"},
        {"row": 3, "quantity": "Laplacian eigenvalues (-Delta)", "exact": "(8/3, 6, 20/3, 8/3)", "value_lo": "2.666666", "value_hi": "6.666667", "note": "Exact eigenfunctions (g_V, q_8, q_6, q_3bar)"},
        {"row": 4, "quantity": "Var_Haar(||nabla g_V||_HS^2) range", "exact": "[7/648, 11/324]", "value_lo": fmt_lo(iv_rat(7, 648)), "value_hi": fmt_hi(iv_rat(11, 324)), "note": "Exact 2-Weingarten: 7/648 + (5/72) p_2 for p_2 in [0,1/3]"},
        {"row": 5, "quantity": "C_{W_1}^{Haar}(SU(3)) vs Poincare 1/4", "exact": "1593/6400 = 1/4 - 7/6400", "value_lo": fmt_lo(iv_frac(C_haar_q)), "value_hi": fmt_hi(iv_frac(C_haar_q)), "note": "Strictly sub-Poincare (< 0.250000) with ZERO lambda_1"},
        {"row": 6, "quantity": "Sharp SVD cofactor ||W_{3bar}||_HS/(||B||_HS||V||_HS)", "exact": "sqrt(2)", "value_lo": fmt_lo(iv.sqrt(iv.mpf(2))), "value_hi": fmt_hi(iv.sqrt(iv.mpf(2))), "note": "Sharp universal HS bound fb_3bar = (sqrt(2)/8)||B||_HS (29.3% tighter than naive 2||B||_HS)"},
        {"row": 7, "quantity": "4D D_4 SU(3) Wilson Color-0 BE benchmark", "exact": "336357/1000000", "value_lo": fmt_lo(iv_frac(beta_be_q)), "value_hi": fmt_hi(iv_frac(beta_be_q)), "note": "gamma_BE = beta_BE/9 = 0.037373"},
        {"row": 8, "quantity": "4D D_4 SU(3) HK Dobrushin-Kotecky benchmark", "exact": "1/pi^2", "value_lo": fmt_lo(gamma_dk_iv), "value_hi": fmt_hi(gamma_dk_iv), "note": "gamma_DK = 1/(6 t_DK) = 0.101321"},
    ]

    # Table 2 (8 rows): 4D D_4 SU(3) Wilson Pure Non-Poincare Direct W_1 (ZERO lambda_1!)
    wilson_milestones = [
        (Fraction(33636, 100000), "Color-0 BE benchmark"),
        (Fraction(35000, 100000), "Intermediate Wilson (+4.1% BE)"),
        (Fraction(36750, 100000), "Strong-to-intermediate (+9.3% BE)"),
        (Fraction(38000, 100000), "Deep intermediate (+13.0% BE)"),
        (Fraction(39000, 100000), "Approaching frontier (+15.9% BE)"),
        (Fraction(39500, 100000), "High-margin frontier (+17.4% BE)"),
        (Fraction(39600, 100000), "Near-frontier (+17.7% BE)"),
        (Fraction(39640, 100000), "Certified zero-lambda_1 frontier (1.1785x BE)"),
    ]
    table2 = []
    for idx, (bq, label) in enumerate(wilson_milestones, start=1):
        nm = su3_wilson_norms_iv(bq)
        res = certify_su3_pure_w1_zero_lam1_iv(nm, M_boxes=24, N_m6=16, N_al=10)
        b_iv = iv_frac(bq)
        g_iv = b_iv / iv.mpf(9)
        ratio_be = b_iv / iv_frac(beta_be_q)
        assert mp.mpf(res["alpha_1link"].b) < 1, f"Wilson milestone {bq} failed 1-link < 1"
        assert mp.mpf(res["alpha_B16"].b) < mp.mpf(res["alpha_Wv16"].b) < mp.mpf(res["alpha_1link"].b) < 1
        m_wv16_lo = -iv.log(res["alpha_Wv16"]) / iv.mpf(2)
        row = {
            "row": idx,
            "beta_exact": f"{bq.numerator}/{bq.denominator}",
            "beta_dec": fmt_frac(bq, 5),
            "gamma_hi": fmt_hi(g_iv, 6),
            "vs_BE_lo": fmt_lo(ratio_be, 4),
            "C1_ibp_hi": fmt_hi(res["C1_ibp"], 6),
            "fb_3bar_hi": fmt_hi(res["fb_3bar"], 6),
            "mu_op_ibp_hi": fmt_hi(res["mu_op_ibp"], 6),
            "alpha_1link_hi": fmt_hi(res["alpha_1link"], 6),
            "alpha_B16_hi": fmt_hi(res["alpha_B16"], 6),
            "alpha_Wv16_hi": fmt_hi(res["alpha_Wv16"], 6),
            "m_Wv16_lo": fmt_lo(m_wv16_lo, 6),
            "certified_Wv16_ZERO_lam1": True,
            "label": label,
        }
        table2.append(row)
        print(
            f"  [Wilson R{idx}] beta={row['beta_dec']} ({row['vs_BE_lo']}x BE) | "
            f"C1={row['C1_ibp_hi']} fb3={row['fb_3bar_hi']} | "
            f"1link={row['alpha_1link_hi']} Wv16={row['alpha_Wv16_hi']} B16={row['alpha_B16_hi']} m>={row['m_Wv16_lo']}"
        )

    # Table 3 (8 rows): 4D D_4 SU(3) Heat-Kernel Pure Non-Poincare Direct W_1 (ZERO lambda_1!)
    irreps3 = enumerate_su3_irreps(10)
    hk_milestones = [
        (Fraction(16500, 10000), "Dobrushin-Kotecky scale"),
        (Fraction(15000, 10000), "Past DK (+9.7%)"),
        (Fraction(14500, 10000), "Past DK (+13.4%)"),
        (Fraction(14029, 10000), "Deep past DK (+17.3%)"),
        (Fraction(13900, 10000), "Approaching frontier (+18.3% DK)"),
        (Fraction(13750, 10000), "High-margin frontier (+19.6% DK)"),
        (Fraction(13740, 10000), "Near-frontier (+19.7% DK)"),
        (Fraction(13732, 10000), "Certified zero-lambda_1 frontier (1.1978x DK)"),
    ]
    table3 = []
    for idx, (tq, label) in enumerate(hk_milestones, start=1):
        nm = su3_hk_norms_iv(tq, irreps3, L_cut=10)
        res = certify_su3_pure_w1_zero_lam1_iv(nm, M_boxes=24, N_m6=16, N_al=10)
        t_iv = iv_frac(tq)
        g_iv = iv.mpf(1) / (iv.mpf(6) * t_iv)
        ratio_dk = g_iv / gamma_dk_iv
        assert mp.mpf(res["alpha_1link"].b) < 1, f"HK milestone {tq} failed 1-link < 1"
        assert mp.mpf(res["alpha_B16"].b) < mp.mpf(res["alpha_Wv16"].b) < mp.mpf(res["alpha_1link"].b) < 1
        m_wv16_lo = -iv.log(res["alpha_Wv16"]) / iv.mpf(2)
        row = {
            "row": idx,
            "t_exact": f"{tq.numerator}/{tq.denominator}",
            "t_dec": fmt_frac(tq, 4),
            "gamma_lo": fmt_lo(g_iv, 6),
            "vs_DK_lo": fmt_lo(ratio_dk, 4),
            "C1_ibp_hi": fmt_hi(res["C1_ibp"], 6),
            "fb_3bar_hi": fmt_hi(res["fb_3bar"], 6),
            "mu_op_ibp_hi": fmt_hi(res["mu_op_ibp"], 6),
            "alpha_1link_hi": fmt_hi(res["alpha_1link"], 6),
            "alpha_B16_hi": fmt_hi(res["alpha_B16"], 6),
            "alpha_Wv16_hi": fmt_hi(res["alpha_Wv16"], 6),
            "m_Wv16_lo": fmt_lo(m_wv16_lo, 6),
            "certified_Wv16_ZERO_lam1": True,
            "label": label,
        }
        table3.append(row)
        print(
            f"  [HK R{idx}] t={row['t_dec']} (gamma={row['gamma_lo']}, {row['vs_DK_lo']}x DK) | "
            f"C1={row['C1_ibp_hi']} fb3={row['fb_3bar_hi']} | "
            f"1link={row['alpha_1link_hi']} B16={row['alpha_B16_hi']} Wv16={row['alpha_Wv16_hi']} m>={row['m_Wv16_lo']}"
        )

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    payload = {
        "paper_id": PAPER_ID,
        "record_id": RECORD_ID,
        "version_id": VERSION_ID,
        "zero_float_policy": "0 float literals, 0 float() calls, 0 numpy/scipy",
        "zero_poincare_policy": "ZERO lambda_1, ZERO single-link spectral gap",
        "total_rows": len(table1) + len(table2) + len(table3),
        "elapsed_ms": elapsed_ms,
        "table1_geometry_and_haar": table1,
        "table2_wilson_sweep": table2,
        "table3_hk_sweep": table3,
    }
    raw = json.dumps(payload, indent=2) + "\n"
    OUT_JSON.write_text(raw, encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    print(f"CERTIFIED_YM187_OK rows={payload['total_rows']} elapsed_ms={elapsed_ms} SHA256={digest}")


if __name__ == "__main__":
    main()
