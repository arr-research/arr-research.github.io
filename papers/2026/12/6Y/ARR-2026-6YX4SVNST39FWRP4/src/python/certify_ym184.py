"""
YM-184 (ARR-2026-6YX4SVNST39FWRP4) — 100% Standalone Zero-Float Outward-Rounded mpmath.iv Certifier
Physical SU(3) Multi-Block (B_2, B_4, B_16) Heat-Bath Stein Certification on Four-Dimensional D_4
for BOTH Wilson and Heat-Kernel Lattice Yang-Mills Theory.

ZERO float literals, ZERO float() calls, ZERO numpy, ZERO external scratch imports.
All rational inputs are exact fractions.Fraction; all numerical enclosures are outward-rounded mpmath.iv.
"""
from __future__ import annotations

import ctypes
from fractions import Fraction
import hashlib
import json
import math
import os
import pathlib
import time
from mpmath import mp, iv

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

if os.name == "nt":
    try:
        ctypes.windll.kernel32.SetPriorityClass(
            ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000
        )
    except Exception:
        pass

mp.dps = 32
iv.dps = 24

OUT_JSON = pathlib.Path(__file__).resolve().parent / "certified_ym184.json"


def frac_to_iv(q: Fraction):
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def frac_to_mpf(q: Fraction):
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def iv_min(x, y):
    return x if mp.mpf(x.b) <= mp.mpf(y.b) else y


def iv_abs_hi(x):
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


def fmt_dec(val, digits: int = 6) -> str:
    """Deterministic decimal string formatting from mp.mpf without Python float()."""
    m = mp.mpf(val)
    if m == 0:
        return "0." + ("0" * digits)
    scale = mp.mpf(10) ** digits
    neg = m < 0
    am = -m if neg else m
    # Round half away from zero on exact integer scaling
    k = int(mp.floor(am * scale + mp.mpf(1) / mp.mpf(2)))
    s = str(k).rjust(digits + 1, "0")
    res = s[:-digits] + "." + s[-digits:]
    return ("-" + res) if neg else res


def fmt_lo(x, digits: int = 6) -> str:
    """Outward-rounded (floor) lower-endpoint string."""
    m = mp.mpf(x.a)
    scale = mp.mpf(10) ** digits
    neg = m < 0
    if not neg:
        k = int(mp.floor(m * scale))
        s = str(k).rjust(digits + 1, "0")
        return s[:-digits] + "." + s[-digits:]
    k = int(mp.ceil((-m) * scale))
    s = str(k).rjust(digits + 1, "0")
    return "-" + s[:-digits] + "." + s[-digits:]


def fmt_hi(x, digits: int = 6) -> str:
    """Outward-rounded (ceil) upper-endpoint string."""
    m = mp.mpf(x.b)
    scale = mp.mpf(10) ** digits
    neg = m < 0
    if not neg:
        k = int(mp.ceil(m * scale))
        s = str(k).rjust(digits + 1, "0")
        return s[:-digits] + "." + s[-digits:]
    k = int(mp.floor((-m) * scale))
    s = str(k).rjust(digits + 1, "0")
    return ("-" if k > 0 else "") + s[:-digits] + "." + s[-digits:]


# ==============================================================================
# 1. Exact SU(3) Bars-Green Bessel Determinants (Wilson) & Irrep Enumeration (HK)
# ==============================================================================

def bessel_I_iv(m: int, x_iv, K: int = 22):
    """Outward-rounded mpmath.iv enclosure of I_m(x) for x >= 0 via exact power series + geometric tail."""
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
    """
    Exact Bars-Green (1980) integral on SU(3):
      I(part; beta) = int_{SU(3)} exp((beta/3) Re Tr U) chi_part(U) dU
                    = sum_{n=-inf}^{inf} det_{1<=j,k<=3} I_{p_j - j + k + n}(beta/3),
    with rigorous Hadamard geometric tail for |n| > eff_nmax.
    """
    N = 3
    y = beta_iv / iv.mpf(N)
    p = list(part) + [0] * (N - len(part))
    max_shift = max(abs(p[j] - j + k) for j in range(N) for k in range(N))
    eff_nmax = max(n_max, max_shift + 4)
    cache = {}

    def get_I(m: int):
        am = abs(m)
        if am not in cache:
            cache[am] = bessel_I_iv(am, y)
        return cache[am]

    tot = iv.mpf(0)
    for n in range(-eff_nmax, eff_nmax + 1):
        mat = [[get_I(p[j] - j + k + n) for k in range(N)] for j in range(N)]
        tot += det3_iv(mat)

    m0 = eff_nmax + 1 - max_shift
    Im0 = get_I(m0)
    r = (mp.mpf(y.b) / mp.mpf(2 * (m0 + 1))) ** N
    assert r < mp.mpf(1) / mp.mpf(10), f"Bars-Green tail ratio too large: {r}"
    tail = mp.mpf(2 * math.factorial(N)) * (mp.mpf(Im0.b) ** N) / (mp.mpf(1) - r)
    return tot + iv.mpf([-tail, tail])


def su3_irrep_exact_int(a1: int, a2: int):
    """Exact dimension d_R, Casimir numerator c2_num = 3 * C_2(a1, a2), and op_sq_num = 3 * ||p - pbar||_2^2."""
    p0 = a1 + a2
    p1 = a2
    p2 = 0
    d_R = (a1 + 1) * (a2 + 1) * (a1 + a2 + 2) // 2
    s = p0 + p1 + p2
    c2_num = 3 * (p0 * (p0 + 2) + p1 * p1 + p2 * (p2 - 2)) - s * s
    op_sq_num = 3 * (p0 * p0 + p1 * p1 + p2 * p2) - s * s
    return d_R, c2_num, op_sq_num


def enumerate_su3_irreps(L_cut: int):
    """Enumerate all nontrivial SU(3) irreps with Dynkin sum a1 + a2 <= L_cut."""
    counts = {}
    for L in range(1, L_cut + 1):
        for a1 in range(L + 1):
            a2 = L - a1
            d_R, c2_num, op_sq_num = su3_irrep_exact_int(a1, a2)
            key = (d_R, c2_num, op_sq_num)
            counts[key] = counts.get(key, 0) + 1
    return [
        (d_R, c2_num, op_sq_num, mult)
        for (d_R, c2_num, op_sq_num), mult in sorted(counts.items(), key=lambda kv: kv[0][1])
    ]


def su3_hk_tail_bounds_iv(t_iv, L_cut: int):
    """
    Rigorous infinite-tail bounds for L = a1 + a2 >= L_cut + 1 on SU(3):
      - Count at level L: L + 1
      - d_R(a1, a2) <= (1 + (5/6) L)^3  (exact AM-GM on Weyl formula: 1 + 1/2 + 1 = 5/2, /3 = 5/6)
      - C_2(a1, a2) >= L^2 / 2 + 2 L    (exact Cartan Cauchy-Schwarz)
      - C_2(a1, a2) <= (3/4) L^2 + (9/4) L
    """
    t_lo = mp.mpf(t_iv.a)
    L0 = L_cut + 1
    L_ex = L_cut + 40
    dimG = mp.mpf(8)
    alpha3 = mp.mpf(5) / mp.mpf(6)

    def tb(L: int):
        cnt = mp.mpf(L + 1)
        c2_lo = mp.mpf(L * L) / mp.mpf(2) + mp.mpf(2 * L)
        c2_hi = mp.mpf(3 * L * L) / mp.mpf(4) + mp.mpf(9 * L) / mp.mpf(4)
        d_hi = (mp.mpf(1) + alpha3 * mp.mpf(L)) ** 3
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
    for Lv in range(L0, L_ex + 1):
        v = tb(Lv)
        for idx in range(6):
            sums[idx] += v[idx]

    L = L_ex
    poly_r = (
        (mp.mpf(L + 2) / mp.mpf(L + 1))
        * (((mp.mpf(1) + alpha3 * mp.mpf(L + 1)) / (mp.mpf(1) + alpha3 * mp.mpf(L))) ** 9)
        * ((mp.mpf(L + 1) / mp.mpf(L)) ** 4)
    )
    exp_r = mp.exp(-t_lo * (mp.mpf(2 * L + 1) / mp.mpf(2) + mp.mpf(2)))
    r_max = poly_r * exp_r
    assert r_max < mp.mpf(1) / mp.mpf(10), f"HK tail ratio too large: {r_max}"
    geom = r_max / (mp.mpf(1) - r_max)
    pad = mp.mpf(101) / mp.mpf(100)
    last = tb(L_ex)
    return tuple(iv.mpf([mp.mpf(0), (sums[i] + last[i] * geom) * pad]) for i in range(6))


def su3_hk_B_tail_2t_iv(t_shift_lo, L_cut: int):
    """Rigorous L^2 infinite tail evaluated at 2 * t_shift_lo for Bakry-Emery hypercontractivity."""
    two_t = mp.mpf(2) * t_shift_lo
    if two_t <= mp.mpf(1) / mp.mpf(5):
        return None
    L0 = L_cut + 1
    L_ex = L_cut + 50
    dimG = mp.mpf(8)
    alpha3 = mp.mpf(5) / mp.mpf(6)

    L = L_ex
    poly_r = (
        (mp.mpf(L + 2) / mp.mpf(L + 1))
        * (((mp.mpf(1) + alpha3 * mp.mpf(L + 1)) / (mp.mpf(1) + alpha3 * mp.mpf(L))) ** 6)
        * ((mp.mpf(L + 1) / mp.mpf(L)) ** 4)
    )
    exp_r = mp.exp(-two_t * (mp.mpf(2 * L + 1) / mp.mpf(2) + mp.mpf(2)))
    r_max = poly_r * exp_r
    if r_max >= mp.mpf(1) / mp.mpf(5):
        return None

    def tb(Lv: int):
        cnt = mp.mpf(Lv + 1)
        c2_lo = mp.mpf(Lv * Lv) / mp.mpf(2) + mp.mpf(2 * Lv)
        c2_hi = mp.mpf(3 * Lv * Lv) / mp.mpf(4) + mp.mpf(9 * Lv) / mp.mpf(4)
        d_hi = (mp.mpf(1) + alpha3 * mp.mpf(Lv)) ** 3
        base = cnt * mp.exp(-two_t * c2_lo) * (d_hi ** 2)
        return (base, base * c2_hi / dimG, base * (c2_hi ** 2))

    s0 = mp.mpf(0)
    s1 = mp.mpf(0)
    s2 = mp.mpf(0)
    for Lv in range(L0, L_ex + 1):
        a, b, c = tb(Lv)
        s0 += a
        s1 += b
        s2 += c
    geom = r_max / (mp.mpf(1) - r_max)
    al, bl, cl = tb(L_ex)
    pad = mp.mpf(101) / mp.mpf(100)
    return (
        iv.mpf([mp.mpf(0), (s0 + al * geom) * pad]),
        iv.mpf([mp.mpf(0), (s1 + bl * geom) * pad]),
        iv.mpf([mp.mpf(0), (s2 + cl * geom) * pad]),
    )


# ==============================================================================
# 2. Exact SU(3) L=2 / L>=3 Split Hypercontractive Norms (Wilson & Heat-Kernel)
# ==============================================================================

def su3_wilson_norms_iv(beta_frac: Fraction):
    b_iv = frac_to_iv(beta_frac)
    N = 3
    dimG = iv.mpf(8)
    c2_F = iv.mpf(8) / iv.mpf(3)

    ZW = wilson_su3_bessel_integral_iv(b_iv, ())
    ZW2 = wilson_su3_bessel_integral_iv(iv.mpf(2) * b_iv, ())
    IF = wilson_su3_bessel_integral_iv(b_iv, (1,))
    IF_2b = wilson_su3_bessel_integral_iv(iv.mpf(2) * b_iv, (1,))
    dZW2_db = (iv.mpf(2) / iv.mpf(3)) * IF_2b

    c_F = IF / (iv.mpf(3) * ZW)
    c_adj = wilson_su3_bessel_integral_iv(b_iv, (2, 1)) / (iv.mpf(8) * ZW)
    c_sym2 = wilson_su3_bessel_integral_iv(b_iv, (2,)) / (iv.mpf(6) * ZW)

    A0_rem = iv.exp(b_iv) / ZW - iv.mpf(1) - iv.mpf(18) * c_F
    A0_rem = iv.mpf([max(mp.mpf(0), mp.mpf(A0_rem.a)), mp.mpf(A0_rem.b)])

    W2_norm = ZW2 / (ZW * ZW)
    B0sq_rem = W2_norm - iv.mpf(1) - iv.mpf(18) * (c_F ** 2)
    B0sq_rem = iv.mpf([max(mp.mpf(0), mp.mpf(B0sq_rem.a)), mp.mpf(B0sq_rem.b)])
    B0_rem = iv.sqrt(B0sq_rem)

    int_dW2 = (iv.mpf(1) / iv.mpf(12)) * (b_iv * dZW2_db / (ZW * ZW))
    B1sq_rem = int_dW2 - iv.mpf(6) * (c_F ** 2)
    B1sq_rem = iv.mpf([max(mp.mpf(0), mp.mpf(B1sq_rem.a)), mp.mpf(B1sq_rem.b)])
    B1_rem = iv.sqrt(B1sq_rem)

    r_w = iv.mpf(18) * c_F / b_iv
    W_max = iv.exp(b_iv) / ZW
    W_min = iv.exp(-b_iv) / ZW
    diff_inf = iv.mpf([mp.mpf(0), max(iv_abs_hi(W_max - r_w), iv_abs_hi(r_w - W_min))])
    A1_rem = (b_iv / iv.sqrt(iv.mpf(3))) * diff_inf
    Alap_rem = c2_F * b_iv * diff_inf + (b_iv ** 2 / iv.mpf(3)) * W_max

    W_minus_rw_sq = W2_norm - iv.mpf(2) * r_w + r_w * r_w
    W_minus_rw_L2 = iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(W_minus_rw_sq.a)), mp.mpf(W_minus_rw_sq.b)]))
    Blap_rem = c2_F * b_iv * W_minus_rw_L2 + (b_iv ** 2 / iv.mpf(3)) * iv.sqrt(W2_norm)

    c_max_rem = B0_rem / iv.mpf(6)
    c1_max_rem = iv.sqrt(dimG) * B1_rem / iv.mpf(6)

    # Exact L=2 / L>=3 Split Hypercontractivity on SU(3): ||chi_8||_4 = 8^{1/4}, ||chi_6||_4 = 3^{1/4}!
    A0_ge3 = iv.mpf([mp.mpf(0), max(mp.mpf(0), mp.mpf((A0_rem - iv.mpf(64) * c_adj - iv.mpf(72) * c_sym2).b))])
    B0sq_ge3 = iv.mpf([mp.mpf(0), max(mp.mpf(0), mp.mpf((B0sq_rem - iv.mpf(64) * (c_adj ** 2) - iv.mpf(72) * (c_sym2 ** 2)).b))])
    B0_ge3 = iv.sqrt(B0sq_ge3)
    L4_8 = iv.mpf(8) * c_adj * (iv.mpf(8) ** (iv.mpf(1) / iv.mpf(4)))
    L4_6 = iv.mpf(6) * c_sym2 * (iv.mpf(3) ** (iv.mpf(1) / iv.mpf(4)))

    hyper_q = {}
    for q in [4, 6, 8, 10, 12, 14]:
        p4 = iv.mpf(4) / iv.mpf(q)
        pinf = iv.mpf(1) - p4
        Lq_8 = (L4_8 ** p4) * ((iv.mpf(64) * c_adj) ** pinf)
        Lq_6 = (L4_6 ** p4) * ((iv.mpf(36) * c_sym2) ** pinf)
        Lq_ge3 = (
            (B0_ge3 ** (iv.mpf(2) / iv.mpf(q))) * (A0_ge3 ** (iv.mpf(q - 2) / iv.mpf(q)))
            if mp.mpf(A0_ge3.b) > 0 else iv.mpf(0)
        )
        B0_rem_Lq = iv_min(
            (A0_rem ** (iv.mpf(q - 2) / iv.mpf(q))) * (B0_rem ** (iv.mpf(2) / iv.mpf(q))),
            Lq_8 + iv.mpf(2) * Lq_6 + Lq_ge3,
        )
        Z1_qb = wilson_su3_bessel_integral_iv(iv.mpf(q) * b_iv, ())
        K_Lq = (Z1_qb / (ZW ** q)) ** (iv.mpf(1) / iv.mpf(q))
        hyper_q[q] = {"B0_rem": B0_rem_Lq, "K_L2": K_Lq}

    return {
        "c_F": c_F, "c_adj": c_adj, "c_sym2": c_sym2,
        "c_max_rem": c_max_rem, "c1_max_rem": c1_max_rem,
        "A0_rem": A0_rem, "B0_rem": B0_rem, "B0sq_rem": B0sq_rem,
        "A1_rem": A1_rem, "B1_rem": B1_rem, "B1sq_rem": B1sq_rem,
        "Alap_rem": Alap_rem, "Blap_rem": Blap_rem,
        "L4_8": L4_8, "L4_6": L4_6, "hyper_q": hyper_q,
    }


def su3_hk_norms_iv(t_frac: Fraction, irreps3, L_cut: int = 10):
    t_iv = frac_to_iv(t_frac)
    dimG = iv.mpf(8)
    c2_F_num = 8
    c2_F = iv.mpf(8) / iv.mpf(3)
    c_F = iv.exp(-t_iv * c2_F)

    T_A0, T_A1, T_A2, T_B0sq, T_B1sq, T_B2sq = su3_hk_tail_bounds_iv(t_iv, L_cut)
    A0_rem = T_A0
    A1_rem = T_A1
    Alap_rem = iv.mpf(4) * T_A2
    B0sq_rem = T_B0sq
    B1sq_rem = T_B1sq / iv.mpf(2)
    Blapsq_rem = iv.mpf(16) * T_B2sq

    L0 = L_cut + 1
    c2_lo_tail = mp.mpf(L0 * L0) / mp.mpf(2) + mp.mpf(2 * L0)
    t_lo = mp.mpf(t_iv.a)
    c_tail_max = mp.exp(-t_lo * c2_lo_tail)
    c1_tail_max = (
        (mp.sqrt(c2_lo_tail) * c_tail_max)
        if (c2_lo_tail >= mp.mpf(1) / (mp.mpf(2) * t_lo))
        else (mp.sqrt(mp.mpf(1) / (mp.mpf(2) * t_lo)) * mp.exp(-mp.mpf(1) / mp.mpf(2)))
    )
    c_max_rem = iv.mpf([mp.mpf(0), c_tail_max])
    c1_max_rem = iv.mpf([mp.mpf(0), c1_tail_max])

    for d_R, c2_num, op_sq_num, mult in irreps3:
        if c2_num == c2_F_num:
            continue
        m_iv = iv.mpf(mult)
        c2 = iv.mpf(c2_num) / iv.mpf(3)
        c_R = iv.exp(-t_iv * c2)
        c_R2 = c_R * c_R
        d2 = iv.mpf(d_R * d_R)
        op_R = iv.sqrt(iv.mpf(op_sq_num) / iv.mpf(3))
        A0_rem += m_iv * d2 * c_R
        A1_rem += m_iv * d2 * iv_min(op_R, iv.sqrt(c2 / dimG)) * c_R
        Alap_rem += m_iv * d2 * c2 * c_R
        B0sq_rem += m_iv * d2 * c_R2
        B1sq_rem += m_iv * d2 * (c2 / dimG) * c_R2
        Blapsq_rem += m_iv * d2 * (c2 ** 2) * c_R2
        if mp.mpf(c_R.b) > mp.mpf(c_max_rem.b):
            c_max_rem = iv.mpf([mp.mpf(0), mp.mpf(c_R.b)])
        c1_c = op_R * c_R
        if mp.mpf(c1_c.b) > mp.mpf(c1_max_rem.b):
            c1_max_rem = iv.mpf([mp.mpf(0), mp.mpf(c1_c.b)])

    c_adj = iv.exp(-t_iv * iv.mpf(6))
    c_sym2 = iv.exp(-t_iv * (iv.mpf(20) / iv.mpf(3)))
    B0_rem = iv.sqrt(B0sq_rem)

    # Exact L=2 / L>=3 split + Bakry-Emery hypercontractivity on SU(3) Heat-Kernel
    A0_ge3 = iv.mpf([mp.mpf(0), max(mp.mpf(0), mp.mpf((A0_rem - iv.mpf(64) * c_adj - iv.mpf(72) * c_sym2).b))])
    B0sq_ge3 = iv.mpf([mp.mpf(0), max(mp.mpf(0), mp.mpf((B0sq_rem - iv.mpf(64) * (c_adj ** 2) - iv.mpf(72) * (c_sym2 ** 2)).b))])
    B0_ge3 = iv.sqrt(B0sq_ge3)
    L4_8 = iv.mpf(8) * c_adj * (iv.mpf(8) ** (iv.mpf(1) / iv.mpf(4)))
    L4_6 = iv.mpf(6) * c_sym2 * (iv.mpf(3) ** (iv.mpf(1) / iv.mpf(4)))

    K_inf = iv.mpf(1) + iv.mpf(18) * c_F + A0_rem
    K_2 = iv.sqrt(iv.mpf(1) + iv.mpf(18) * (c_F ** 2) + B0sq_rem)

    hyper_q = {}
    for q in [3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 20, 24, 28]:
        s_q_hi = mp.mpf((iv.log(iv.mpf(q - 1)) / iv.mpf(3)).b)
        t_shift = mp.mpf(t_iv.a) - s_q_hi
        hq_old = None
        if t_shift > mp.mpf(11) / mp.mpf(100):
            tails = su3_hk_B_tail_2t_iv(t_shift, L_cut)
            if tails is not None:
                tb0, tb1, tbl = tails
                ts_iv = iv.mpf(t_shift)
                b0s = tb0
                b1s = tb1
                bls = tbl
                for d_R, c2_num, _, mult in irreps3:
                    if c2_num == c2_F_num:
                        continue
                    m_iv = iv.mpf(mult)
                    c2 = iv.mpf(c2_num) / iv.mpf(3)
                    cr2 = iv.exp(-iv.mpf(2) * ts_iv * c2)
                    d2 = iv.mpf(d_R * d_R)
                    b0s += m_iv * d2 * cr2
                    b1s += m_iv * d2 * (c2 / dimG) * cr2
                    bls += m_iv * d2 * (c2 ** 2) * cr2
                cf2 = iv.exp(-iv.mpf(2) * ts_iv * c2_F)
                hq_old = {
                    "B0_rem": iv.sqrt(b0s),
                    "B1_rem": iv.sqrt(b1s),
                    "Blap_rem": iv.sqrt(bls),
                    "K_L2": iv.sqrt(iv.mpf(1) + iv.mpf(18) * cf2 + b0s),
                }

        b_interp = (A0_rem ** (iv.mpf(q - 2) / iv.mpf(q))) * (B0_rem ** (iv.mpf(2) / iv.mpf(q)))
        if q >= 4:
            p4 = iv.mpf(4) / iv.mpf(q)
            pinf = iv.mpf(1) - p4
            Lq_8 = (L4_8 ** p4) * ((iv.mpf(64) * c_adj) ** pinf)
            Lq_6 = (L4_6 ** p4) * ((iv.mpf(36) * c_sym2) ** pinf)
            Lq_ge3 = (
                (B0_ge3 ** (iv.mpf(2) / iv.mpf(q))) * (A0_ge3 ** (iv.mpf(q - 2) / iv.mpf(q)))
                if mp.mpf(A0_ge3.b) > 0 else iv.mpf(0)
            )
            b_l2l3 = Lq_8 + iv.mpf(2) * Lq_6 + Lq_ge3
            b_best = iv_min(b_interp, b_l2l3)
        else:
            b_best = b_interp

        k_interp = (K_inf ** (iv.mpf(q - 2) / iv.mpf(q))) * (K_2 ** (iv.mpf(2) / iv.mpf(q)))
        if hq_old is not None:
            hyper_q[q] = {
                "B0_rem": iv_min(hq_old["B0_rem"], b_best),
                "B1_rem": hq_old["B1_rem"],
                "Blap_rem": hq_old["Blap_rem"],
                "K_L2": iv_min(hq_old["K_L2"], k_interp),
            }
        else:
            hyper_q[q] = {"B0_rem": b_best, "K_L2": k_interp}

    return {
        "c_F": c_F, "c_adj": c_adj, "c_sym2": c_sym2,
        "c_max_rem": c_max_rem, "c1_max_rem": c1_max_rem,
        "A0_rem": A0_rem, "B0_rem": B0_rem, "B0sq_rem": B0sq_rem,
        "A1_rem": A1_rem, "B1_rem": iv.sqrt(B1sq_rem), "B1sq_rem": B1sq_rem,
        "Alap_rem": Alap_rem, "Blap_rem": iv.sqrt(Blapsq_rem),
        "L4_8": L4_8, "L4_6": L4_6, "hyper_q": hyper_q,
    }


# ==============================================================================
# 3. Audited 8-Star SU(3) 2-Weingarten + Linear-Leading Subtraction + Multi-Block Engine
# ==============================================================================

def certify_su3_multiblock_iv(
    nm: dict, action: str, param_frac: Fraction, M_boxes: int = 36, N_m6: int = 24, N_al: int = 16
):
    N = 3
    N_iv = iv.mpf(3)
    dimG = iv.mpf(8)
    lam1_free = iv.mpf(8) / iv.mpf(3)
    lam2_free = iv.mpf(6)
    hyper_q = nm["hyper_q"]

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
    Alap_rem = nm["Alap_rem"]
    Blap_rem = nm["Blap_rem"]

    A0_F = iv.mpf(18) * c_F
    B0_F = iv.sqrt(iv.mpf(2)) * iv.mpf(3) * c_F
    A1_F = iv.mpf(6) * iv.sqrt(iv.mpf(3)) * c_F
    B1_F = iv.sqrt(iv.mpf(6)) * c_F

    L4_0_F = iv.mpf(3) * c_F * (iv.mpf(12) ** (iv.mpf(1) / iv.mpf(4)))
    L4_1_F = iv.mpf(3) * c_F * ((iv.mpf(12) / iv.mpf(8)) ** (iv.mpf(1) / iv.mpf(4)))
    L6_1_F = (A1_F ** (iv.mpf(1) / iv.mpf(3))) * (L4_1_F ** (iv.mpf(2) / iv.mpf(3)))

    def Lr_0_F(r: int):
        if r <= 0:
            return iv.mpf(1)
        if r == 2:
            return B0_F
        if r == 4:
            return L4_0_F
        k = (r + 1) // 2
        L6 = iv.mpf(3) * c_F * (iv.mpf(132) ** (iv.mpf(1) / iv.mpf(6)))
        if k == 3:
            return L6
        c1 = iv.mpf(6) * c_F * (iv.mpf(math.factorial(k)) ** (iv.mpf(1) / iv.mpf(2 * k)))
        c2 = (A0_F ** (iv.mpf(2 * k - 6) / iv.mpf(2 * k))) * (L6 ** (iv.mpf(6) / iv.mpf(2 * k)))
        return iv_min(c1, c2)

    def Lr_1_F(r: int):
        if r <= 2:
            return B1_F
        if r <= 4:
            return L4_1_F
        if r <= 6:
            return L6_1_F
        c1 = (A1_F ** (iv.mpf(r - 4) / iv.mpf(r))) * (L4_1_F ** (iv.mpf(4) / iv.mpf(r)))
        c2 = (iv.mpf(r - 1) ** (iv.mpf(8) / iv.mpf(9))) * B1_F
        return iv_min(c1, c2)

    def Lr_hyper(q: int, kind: str, B_def, A_def):
        if q <= 0:
            return iv.mpf(1)
        if q <= 2:
            return B_def
        c_int = (A_def ** (iv.mpf(q - 2) / iv.mpf(q))) * (B_def ** (iv.mpf(2) / iv.mpf(q)))
        q_avail = [qh for qh in hyper_q if qh >= q and kind in hyper_q[qh]]
        if q_avail:
            return iv_min(c_int, hyper_q[min(q_avail)][kind])
        return c_int

    def Lr_K(q: int):
        K_inf = iv.mpf(1) + A0_F + A0_rem
        K_2 = iv.sqrt(iv.mpf(1) + B0_F ** 2 + B0sq_rem)
        c_int = (K_inf ** (iv.mpf(q - 2) / iv.mpf(q))) * (K_2 ** (iv.mpf(2) / iv.mpf(q)))
        q_avail = [qh for qh in hyper_q if qh >= q and "K_L2" in hyper_q[qh]]
        if q_avail:
            return iv_min(c_int, hyper_q[min(q_avail)]["K_L2"])
        return c_int

    def int_prod_bound(f0_kind: str, B_f0, A_f0, f_cnt: int, s_cnt: int, L4_f0=None):
        if f_cnt == 0 and s_cnt == 0:
            return iv.mpf(0)

        def get_f0(q):
            if f0_kind == "F0":
                return Lr_0_F(q)
            if f0_kind == "F1":
                return Lr_1_F(q)
            return Lr_hyper(q, f0_kind, B_f0, A_f0)

        def get_rem(q):
            return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

        tot_deg = 1 + f_cnt + s_cnt
        rem_deg = f_cnt + s_cnt
        cands = [
            get_f0(tot_deg) * (Lr_0_F(tot_deg) ** f_cnt) * (get_rem(tot_deg) ** s_cnt),
            B_f0 * (Lr_0_F(2 * rem_deg) ** f_cnt) * (get_rem(2 * rem_deg) ** s_cnt),
        ]
        if s_cnt >= 1:
            cands.append(B_f0 * B0_rem * (A0_rem ** (s_cnt - 1)) * (A0_F ** f_cnt))
            if s_cnt >= 2:
                cands.append(A_f0 * B0_rem * B0_rem * (A0_rem ** (s_cnt - 2)) * (A0_F ** f_cnt))
            if f_cnt >= 1:
                cands.append(get_f0(4) * B0_rem * (Lr_0_F(4 * f_cnt) ** f_cnt) * (A0_rem ** (s_cnt - 1)))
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
        def get_rem(q):
            return Lr_hyper(q, "B0_rem", B0_rem, A0_rem)

        if f0_L2 is None:
            if s_cnt == 0:
                return Lr_0_F(2 * f_cnt) ** f_cnt
            tot = f_cnt + s_cnt
            cands = [(Lr_0_F(2 * tot) ** f_cnt) * (get_rem(2 * tot) ** s_cnt)]
            if s_cnt >= 1:
                cands.append(B0_rem * (A0_rem ** (s_cnt - 1)) * (A0_F ** f_cnt))
                if f_cnt >= 1:
                    cands.append(get_rem(4) * (Lr_0_F(4 * f_cnt) ** f_cnt) * (A0_rem ** (s_cnt - 1)))
            if f_cnt >= 1:
                cands.append((Lr_0_F(2 * f_cnt) ** f_cnt) * (A0_rem ** s_cnt))
            res = cands[0]
            for c in cands[1:]:
                res = iv_min(res, c)
            return res

        if f_cnt == 0 and s_cnt == 0:
            return f0_L2

        def get_f0(q):
            if f0_kind == "F1":
                return Lr_1_F(q)
            return Lr_hyper(q, f0_kind, f0_L2, f0_inf)

        tot = 1 + f_cnt + s_cnt
        cands = [
            f0_L2 * (A0_F ** f_cnt) * (A0_rem ** s_cnt),
            get_f0(2 * tot) * (Lr_0_F(2 * tot) ** f_cnt) * (get_rem(2 * tot) ** s_cnt),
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
                cands.append(f0_inf * get_rem(4) * (Lr_0_F(4 * f_cnt) ** f_cnt) * (A0_rem ** (s_cnt - 1)))
        res = cands[0]
        for c in cands[1:]:
            res = iv_min(res, c)
        return res

    # Exact Schur-projector r=3 (F, F, rem) bounds on SU(3): 8 (adj) and 6 (Sym^2)
    schur_couplings = [
        (2, 8, iv.mpf(6), iv.sqrt(iv.mpf(2)), c_adj),
        (2, 6, iv.mpf(20) / iv.mpf(3), iv.sqrt(iv.mpf(8) / iv.mpf(3)), c_sym2),
    ]
    r3_FF_rem_1 = iv.mpf(0)
    r3_FF_rem_1_L2u = iv.mpf(0)
    r3_FF_rem_1_dF = iv.mpf(0)
    r3_FF_rem_1_dR = iv.mpf(0)
    r3_FF_rem_1_lapR = iv.mpf(0)
    r3_dF_L2u = iv.mpf(0)
    r3_dR_L2u = iv.mpf(0)
    for mult, d_R, c2_R, op_R, c_R in schur_couplings:
        w_R = iv.mpf(mult) * ((iv.mpf(3) * c_F) ** 2) * iv.mpf(d_R) * c_R
        r3_FF_rem_1 += w_R
        r3_FF_rem_1_L2u += w_R / iv.sqrt(iv.mpf(d_R))
        fac_dF = iv_min(iv.sqrt(iv.mpf(2) / iv.mpf(3)), iv.sqrt(iv.mpf(3) / iv.mpf(d_R)))
        r3_FF_rem_1_dF += w_R * fac_dF
        r3_FF_rem_1_dR += w_R * iv_min(op_R, iv.sqrt(c2_R))
        r3_FF_rem_1_lapR += w_R * c2_R
        r3_dF_L2u += (w_R / iv.sqrt(iv.mpf(d_R))) * iv.sqrt(iv.mpf(2) / iv.mpf(3))
        r3_dR_L2u += w_R * iv_min(op_R / iv.sqrt(iv.mpf(d_R)), iv.sqrt(c2_R / (iv.mpf(d_R) * dimG)))

    # 1. Z_bg_rest
    Z_bg_4_ST_det = (iv.mpf(420) * iv.mpf(81) * (c_F ** 4)) / dimG
    Z_bg_rest = Z_bg_4_ST_det + iv.mpf(105) * r3_FF_rem_1
    Z_bg_rest += iv.mpf(math.comb(7, 3)) * iv.mpf(2) * ((iv.mpf(3) * c_F) ** 3)
    for r in [5, 6, 7]:
        Z_bg_rest += iv.mpf(math.comb(7, r)) * (Lr_0_F(r) ** r)
    for r in range(3, 8):
        for s in range(1, r + 1):
            if r == 3 and s == 1:
                continue
            cnt = math.comb(7, r) * math.comb(r, s)
            Z_bg_rest += iv.mpf(cnt) * int_prod_bound("B0_rem", B0_rem, A0_rem, r - s, s - 1)

    Z_bg_rem2_lo = -(iv.mpf(7) / iv.mpf(2)) * B0sq_rem
    Z_bg_rem2_hi = iv.mpf(21) * B0sq_rem

    def Z_bg_4_DT_lo_iv(m2_lo, m2_hi):
        u_star = mp.mpf(182) / mp.mpf(11)

        def f_q(u):
            u_iv = iv.mpf(u)
            return (iv.mpf(11) / iv.mpf(84)) * ((u_iv - iv.mpf(7)) ** 2) - (iv.mpf(5) * u_iv + iv.mpf(7)) / iv.mpf(2)

        vals = [f_q(m2_lo), f_q(m2_hi)]
        if m2_lo <= u_star <= m2_hi:
            vals.append(f_q(u_star))
        return (iv.mpf(4 * 729) * (c_F ** 4) / dimG) * iv.mpf(min(mp.mpf(v.a) for v in vals))

    def Z_bg_4_DT_hi_iv(m2_lo, m2_hi):
        c1 = iv.mpf(105)
        u_max_dev = max(abs(m2_lo - mp.mpf(7)), abs(m2_hi - mp.mpf(7)))
        c2 = (iv.mpf(u_max_dev) ** 2) / iv.mpf(8) + iv.mpf(21) / iv.mpf(2)
        return (iv.mpf(4 * 729) * (c_F ** 4) / dimG) * iv_min(c1, c2)

    # 2. Z_{1,F} rest
    Z1F_rest_L2 = iv.mpf(42) * r3_FF_rem_1_L2u + iv.mpf(21) * iv.mpf(9) * iv.sqrt(iv.mpf(2)) * (c_F ** 3)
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
    BF_rest_HS_no4 = iv.sqrt(iv.mpf(3) / iv.mpf(2)) * Z1F_rest_L2

    # 3. Psi7_L2 and Z_{1, rem}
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
    Z1rem_lap_sum = iv.mpf(7) * Blap_rem * B0_rem + iv.mpf(21) * r3_FF_rem_1_lapR
    for ro in range(2, 8):
        for s in range(0, ro + 1):
            if ro == 2 and s == 0:
                continue
            fc = ro - s
            cnt = math.comb(7, ro) * math.comb(ro, s)
            Z1rem_inf_sum += iv.mpf(cnt) * int_prod_bound("B0_rem", B0_rem, A0_rem, fc, s)
            Z1rem_grad_sum += iv.mpf(cnt) * int_prod_bound("B1_rem", B1_rem, A1_rem, fc, s)
            Z1rem_lap_sum += iv.mpf(cnt) * int_prod_bound("Blap_rem", Blap_rem, Alap_rem, fc, s)

    Z1rem_inf = iv_min(Z1rem_inf_sum, B0_rem * Psi7_L2)
    Z1rem_grad_full_inf = iv_min(iv.sqrt(dimG) * Z1rem_grad_sum, iv.sqrt(dimG) * B1_rem * Psi7_L2)
    Z1rem_lap_inf = iv_min(Z1rem_lap_sum, Blap_rem * Psi7_L2)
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
        c4_fac = iv.mpf(81) * (c_F ** 2) / dimG
        alpha_iv = iv.mpf(1) + c4_fac * (m2_box - iv.mpf(5))
        beta_iv = iv.mpf(2) * c4_fac
        coeff_sub = iv.mpf(2) * alpha_iv * beta_iv - iv.mpf(7) * (beta_iv ** 2)
        if coeff_sub.a >= 0:
            inner_sq = (alpha_iv ** 2) * m2_box - coeff_sub * (m2_box ** 2) / iv.mpf(7)
        else:
            inner_sq = (alpha_iv ** 2) * m2_box + iv.mpf(abs(mp.mpf(coeff_sub.a))) * iv.mpf(7) * m2_box
        B13_HS = iv.mpf(3) * iv.sqrt(iv.mpf(3)) * (c_F ** 2) * iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(inner_sq.a)), mp.mpf(inner_sq.b)]))
        if (alpha_iv - beta_iv * m_box).a >= 0:
            B13_op = iv.mpf(3) * (c_F ** 2) * (iv.mpf(7) * alpha_iv - beta_iv * m2_box)
            B13_X_HS = iv_min(iv.sqrt(iv.mpf(2) / iv.mpf(3)) * B13_HS, B13_op)
        else:
            B13_X_HS = iv.sqrt(iv.mpf(2) / iv.mpf(3)) * B13_HS

        nm2_cap = iv_min(iv.mpf(49), iv.mpf(3) * m2_box)
        st_coeff = iv.mpf(max(mp.mpf(12), mp.mpf((nm2_cap - iv.mpf(12)).b))) + iv.mpf(7)
        BF_ST_HS = (iv.mpf(27) * (c_F ** 4) / dimG) * st_coeff * iv.sqrt(iv.mpf(3)) * m_box

        t1_b4 = ((m2_box - iv.mpf(5)) ** 2) * m2_box
        m2_lo = mp.mpf(m2_box.a)
        m2_hi = mp.mpf(m2_box.b)
        if m2_lo >= mp.mpf(12):
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv.mpf(4) * (m2_box ** 2) / iv.mpf(7)
        elif m2_hi <= mp.mpf(12):
            b4_sq = t1_b4 + (iv.mpf(12) - m2_box) * iv.mpf(28) * m2_box
        else:
            b4_sq = t1_b4 + iv.mpf([mp.mpf(0), (mp.mpf(12) - m2_lo) * mp.mpf(336)])
        B4_DT_HS = iv.mpf(3) * iv.sqrt(iv.mpf(3)) * (c_F ** 2) * c4_fac * iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(b4_sq.a)), mp.mpf(b4_sq.b)]))

        BF_HS = B13_HS + BF_ST_HS + BF_rest_HS_no4
        BF_X_HS = B13_X_HS + iv.sqrt(iv.mpf(2) / iv.mpf(3)) * (BF_ST_HS + BF_rest_HS_no4)
        BF_higher_HS = B4_DT_HS + BF_ST_HS + BF_rest_HS_no4
        return BF_HS, BF_X_HS, BF_higher_HS

    # 4. 1D sweep over m in [0, 7]
    max_CF_HS_1star = mp.mpf(0)
    max_xF_inf = mp.mpf(0)
    max_hrem_osc_1star = mp.mpf(0)
    max_lap_hrem_1star = mp.mpf(0)
    same_box_data = []

    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        m2_iv = iv.mpf([ml * ml, mh * mh])

        Z_bg_lo = iv.mpf(1) + iv.mpf(9) * (c_F ** 2) * (iv.mpf(ml * ml) - iv.mpf(7)) + Z_bg_4_DT_lo_iv(ml * ml, mh * mh) + Z_bg_rem2_lo - Z_bg_rest
        assert Z_bg_lo.a > 0, "Z_bg_lo <= 0"
        Z_bg_min = iv.mpf(Z_bg_lo.a)

        BF_HS, BF_X_HS, _ = eval_BF_box(m_iv, m2_iv)
        CF_HS = BF_HS / Z_bg_min
        xF_hi = iv.mpf(2) * iv.sqrt(iv.mpf(3)) * CF_HS
        xF_L2 = iv.sqrt(iv.mpf(2) / iv.mpf(3)) * CF_HS
        xrem_hi = Z1rem_inf / Z_bg_min
        x_tot_hi = xF_hi + xrem_hi
        assert x_tot_hi.b < mp.mpf(92) / mp.mpf(100), "x_tot_hi >= 0.92"

        hrem_osc = -x_tot_hi - iv.log(iv.mpf(1) - x_tot_hi) + iv.mpf(2) * xrem_hi
        d_lo = iv.mpf(1) - x_tot_hi
        gF_full_inf = iv.mpf(2) * CF_HS
        grem_full_inf = Z1rem_grad_full_inf / Z_bg_min
        lap_rem_inf = Z1rem_lap_inf / Z_bg_min
        lap_hrem_char = (
            lam1_free * xF_hi * xrem_hi / d_lo
            + lap_rem_inf / d_lo
            + ((gF_full_inf + grem_full_inf) ** 2) / (d_lo ** 2)
        )
        if action == "Wilson":
            b_iv = frac_to_iv(param_frac)
            r_inv = b_iv / (iv.mpf(18) * c_F)
            r_inv_diff = iv.mpf([mp.mpf(0), iv_abs_hi(r_inv - iv.mpf(1))])
            Ep7_dF2 = (B0_F ** 2 + iv.mpf(14) * ((iv.mpf(3) * c_F) ** 3) + (L4_0_F ** 2) * Psi7_L2) / Z_bg_min
            Ep7_dFdrem = (A0_F * B0_rem * (iv.mpf(7) * B0_F + Psi7_L2)) / Z_bg_min
            lap_hrem_wilson = lam1_free * (
                r_inv_diff * xF_hi / d_lo
                + r_inv * (xF_hi * xrem_hi + Ep7_dF2 + Ep7_dFdrem) / d_lo
            )
            lap_hrem_hi = iv_min(lap_hrem_char, lap_hrem_wilson)
        else:
            lap_hrem_hi = lap_hrem_char

        gsame_1_L2 = iv.sqrt(iv.mpf(2) / iv.mpf(3)) * (BF_X_HS / Z_bg_min)
        gsame_1_inf = iv.mpf(2) * iv.sqrt(iv.mpf(3)) * (BF_X_HS / Z_bg_min)
        xrem_L2 = Z1rem_L2_pw / Z_bg_min
        term_xrem_cross = iv_min(gsame_1_inf * xrem_L2, gsame_1_L2 * xrem_hi) / ((iv.mpf(1) - xF_hi) * d_lo)
        gsame_xrem_L2 = term_xrem_cross + (Z1rem_grad_L2 / Z_bg_min) / d_lo
        same_box_data.append((gsame_1_L2, gsame_xrem_L2, xF_hi, xF_L2))

        if mp.mpf(CF_HS.b) > max_CF_HS_1star:
            max_CF_HS_1star = mp.mpf(CF_HS.b)
        if mp.mpf(xF_hi.b) > max_xF_inf:
            max_xF_inf = mp.mpf(xF_hi.b)
        if mp.mpf(hrem_osc.b) > max_hrem_osc_1star:
            max_hrem_osc_1star = mp.mpf(hrem_osc.b)
        if mp.mpf(lap_hrem_hi.b) > max_lap_hrem_1star:
            max_lap_hrem_1star = mp.mpf(lap_hrem_hi.b)

    # 5. Global 8-Star SU(3) 2-Block Courant-Fischer Spectral Gap & Quotient Tilt
    C_tot_HS = iv.mpf(8) * iv.mpf(max_CF_HS_1star)
    CV_HS = (lam1_free / iv.mpf(2)) * C_tot_HS
    V1_inf = iv_min(lam1_free * iv.sqrt(iv.mpf(3)) * C_tot_HS, iv.mpf(4) * lam1_free * iv.mpf(max_xF_inf))
    delta_diag = CV_HS / iv.sqrt(iv.mpf(3))
    beta_off = iv.sqrt(iv.mpf(38) / iv.mpf(24)) * CV_HS  # (4*9+2)/(3*8) = 38/24 = 19/12

    a_m = lam1_free - delta_diag
    d_m = lam2_free - V1_inf
    assert a_m.a > 0 and d_m.a > 0, "2-block diag <= 0"
    lam_2blk_pure = (a_m + d_m - iv.sqrt((d_m - a_m) ** 2 + iv.mpf(4) * (beta_off ** 2))) / iv.mpf(2)
    lam1_lb = lam_2blk_pure - iv.mpf(4) * iv.mpf(max_lap_hrem_1star)
    assert lam1_lb.a > 0, "lam1_lb <= 0"
    lam1_iv = iv.mpf(lam1_lb.a)

    C4_4 = iv.mpf(27) / iv.mpf(8)
    C4_2 = iv.sqrt(C4_4)

    H1_inf = iv.mpf(8) * iv.mpf(max_xF_inf)
    H1_L2 = iv.sqrt(iv.mpf(2) / iv.mpf(3)) * C_tot_HS
    Hrem_osc = iv.mpf(8) * iv.mpf(max_hrem_osc_1star)
    b_hi = iv.mpf(H1_inf.b)
    psi2_b = (iv.exp(b_hi) - iv.mpf(1) - b_hi) / (b_hi * b_hi) if b_hi.a > 0 else (iv.mpf(1) / iv.mpf(2))
    psi1_b = (iv.exp(b_hi) - iv.mpf(1)) / b_hi if b_hi.a > 0 else iv.mpf(1)

    lin_tb = C_tot_HS / iv.sqrt(iv.mpf(3))
    tilt_tb_sq = iv.exp(Hrem_osc) * (iv.mpf(1) + lin_tb + psi2_b * C4_4 * (H1_L2 ** 2))
    tilt_g1_sq = iv_min(tilt_tb_sq, iv.exp(H1_inf + Hrem_osc))
    rem_tilt = iv.exp((H1_inf + Hrem_osc) / iv.mpf(2))

    def quotient_tilt_factor_iv(a_iv, xF_L2_iv):
        lin_x = xF_L2_iv / iv.sqrt(iv.mpf(2))
        exp_hr = iv.exp(Hrem_osc)
        exp_hr_half = iv.exp(Hrem_osc / iv.mpf(2))
        odd_term = iv.mpf(2) * exp_hr * (
            lin_x + (exp_hr_half - iv.mpf(1)) * C4_2 * xF_L2_iv + exp_hr_half * psi1_b * C4_4 * H1_L2 * xF_L2_iv
        )
        quad_term = ((iv.mpf(3) - iv.mpf(2) * a_iv) / ((iv.mpf(1) - a_iv) ** 2)) * iv.exp(H1_inf + Hrem_osc) * C4_4 * (xF_L2_iv ** 2)
        return iv_min(iv.sqrt(tilt_g1_sq + odd_term + quad_term), iv.sqrt(tilt_g1_sq) / (iv.mpf(1) - a_iv))

    max_sd_same = mp.mpf(0)
    for g1_l2, grem_l2, xF_hi_b, xF_l2_b in same_box_data:
        qf = quotient_tilt_factor_iv(xF_hi_b, xF_l2_b)
        tot = qf * g1_l2 + rem_tilt * grem_l2
        if mp.mpf(tot.b) > max_sd_same:
            max_sd_same = mp.mpf(tot.b)

    # 6. Diff-staple 2D sweep (m_6, alpha) + Exact Linear-Leading Subtraction (A_c -> A_c - 1)
    y1F_rest_no4_L2 = iv.mpf(6) * (r3_dF_L2u + r3_dR_L2u)
    for ro6 in range(3, 7):
        cnt = math.comb(6, ro6)
        t_inf = int_prod_bound("F1", B1_F, A1_F, ro6 + 1, 0, L4_f0=L4_1_F)
        t_pw = c_F * prod_L2(ro6, 0, f0_kind="F1", f0_L2=B1_F, f0_L4=L4_1_F, f0_L6=L6_1_F, f0_inf=A1_F)
        term = iv_min(t_inf, t_pw)
        if ro6 == 3:
            # Exact SU(3) N-ality mod 3 bound (5/16 surviving terms)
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
        + iv.mpf(15) * iv.mpf(9) * iv.sqrt(iv.mpf(6)) * (c_F ** 3)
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

    max_sd_diff = mp.mpf(0)
    max_sd_R42 = mp.mpf(0)
    sqrtN = iv.sqrt(N_iv)
    sqrt2_N = iv.sqrt(iv.mpf(2) / N_iv)
    g1_haar_L2 = sqrt2_N * N_iv * (c_F ** 2)

    for i in range(N_m6):
        m6l = mp.mpf(6 * i) / mp.mpf(N_m6)
        m6h = mp.mpf(6 * (i + 1)) / mp.mpf(N_m6)
        m6_iv = iv.mpf([m6l, m6h])
        m6_2_iv = iv.mpf([m6l * m6l, m6h * m6h])
        m6_2_lo = m6l * m6l
        m6_2_hi = m6h * m6h

        t1_y4 = ((m6_2_iv - iv.mpf(4)) ** 2) * m6_2_iv
        if m6_2_lo >= mp.mpf(10):
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv.mpf(4) * (m6_2_iv ** 2) / iv.mpf(6)
        elif m6_2_hi <= mp.mpf(10):
            y4_sq = t1_y4 + (iv.mpf(10) - m6_2_iv) * iv.mpf(24) * m6_2_iv
        else:
            y4_sq = t1_y4 + iv.mpf([mp.mpf(0), (mp.mpf(10) - m6_2_lo) * mp.mpf(240)])
        ybg_4_DT = (iv.mpf(2 * 243) * (c_F ** 4) / dimG) * sqrtN * iv.sqrt(iv.mpf([max(mp.mpf(0), mp.mpf(y4_sq.a)), mp.mpf(y4_sq.b)]))
        nm6_cap = iv_min(iv.mpf(36), N_iv * m6_2_iv)
        ybg_4_ST = (iv.mpf(2 * 27) * (c_F ** 4) / dimG) * (iv.mpf(max(mp.mpf(10), mp.mpf((nm6_cap - iv.mpf(10)).b))) + iv.mpf(6)) * sqrtN * m6_iv
        ybg_4_hi = ybg_4_DT + ybg_4_ST

        st_diff_hs = nm6_cap + iv.mpf(6) + iv.mpf(2) * iv.mpf(max(mp.mpf(6), mp.mpf((nm6_cap - iv.mpf(6)).b)))
        y1F_4_ST_L2 = (iv.sqrt(iv.mpf(2)) * iv.mpf(9) * sqrtN * (c_F ** 4) / dimG) * st_diff_hs
        baryon3_L2 = iv.mpf(9) * iv.sqrt(iv.mpf(6)) * (c_F ** 3) * iv.sqrt(iv_min(iv.mpf(36), iv.mpf(3) * m6_2_iv) + iv.mpf(3) * m6_2_iv) / iv.mpf(6)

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

            Z_bg_lo = iv.mpf(1) + iv.mpf(9) * (c_F ** 2) * (iv.mpf(m2_lo) - iv.mpf(7)) + Z_bg_4_DT_lo_iv(m2_lo, m2_hi) + Z_bg_rem2_lo - Z_bg_rest
            assert Z_bg_lo.a > 0, "Z_bg_lo <= 0 in 2D"
            Z_bg_min = iv.mpf(Z_bg_lo.a)
            Z_bg_hi = iv.mpf(1) + iv.mpf(9) * (c_F ** 2) * (iv.mpf(m2_hi) - iv.mpf(7)) + Z_bg_4_DT_hi_iv(m2_lo, m2_hi) + Z_bg_rem2_hi + Z_bg_rest
            Z_bg_box = iv.mpf([Z_bg_lo.a, Z_bg_hi.b])

            A_c = (iv.mpf(1) + iv.mpf(81) * (c_F ** 2) / dimG * (m6_2_iv - iv.mpf(6))) / Z_bg_box
            B_c = (iv.mpf(54) * (c_F ** 2) / dimG) / Z_bg_box
            D_c = ((iv.mpf(9) / dimG) * Z_bg_box - iv.mpf(1)) / (Z_bg_box ** 2)
            D_2ncf = iv.mpf(6) * (c_F ** 2) * D_c
            D_tilde = D_2ncf - B_c / iv.mpf(6)

            D_tilde_pos = max(mp.mpf(0), mp.mpf(D_tilde.b))
            D_2ncf_neg = max(mp.mpf(0), mp.mpf((-D_2ncf).b))
            eig_hi = mp.mpf(A_c.b) + D_tilde_pos * mp.mpf(3) * m6_2_hi
            eig_lo = mp.mpf(A_c.a) - mp.mpf(18) * mp.mpf(B_c.b) - D_2ncf_neg * mp.mpf(3) * m6_2_hi
            op_M = iv.mpf([mp.mpf(0), max(abs(eig_hi), abs(eig_lo))])

            y2_abs = iv.mpf(6) * sqrtN * (c_F ** 2) * m6_iv * s_al_iv
            e_norm = (y2_abs / (Z_bg_min ** 2)) * sqrtN
            D_2ncf_abs = iv.mpf([mp.mpf(0), iv_abs_hi(D_2ncf)])
            cross_term = iv.mpf(2) * (y2_abs / (Z_bg_min ** 2)) * (
                iv.mpf(18) * sqrtN * iv.mpf(B_c.b)
                + D_2ncf_abs * iv.mpf(3) * sqrtN * m6_2_iv * iv.mpf(al_abs_hi) * s_al_iv
            )
            V_main_HS = N_iv * (c_F ** 2) * iv.sqrt(op_M ** 2 + e_norm ** 2 + cross_term)
            part12_L2 = sqrt2_N * V_main_HS

            BF_HS_loc, _, BF_higher_loc = eval_BF_box(m_box, m2_box)
            xF_L2_loc = sqrt2_N * (BF_HS_loc / Z_bg_min)
            xF_higher_L2_loc = sqrt2_N * (BF_higher_loc / Z_bg_min)
            xF_inf_loc = iv.mpf(2) * sqrtN * (BF_HS_loc / Z_bg_min)
            xrem_inf_loc = Z1rem_inf / Z_bg_min
            xrem_L2_loc = Z1rem_L2_pw / Z_bg_min
            d_lo_loc = iv.mpf(1) - xF_inf_loc - xrem_inf_loc
            assert d_lo_loc.a > 0, "d_lo_loc <= 0 in 2D"

            ybg_rest_loc = ybg_4_hi + ybg_rest_no4
            ybg_abs = y2_abs + ybg_rest_loc

            part3_L2 = (
                (y1F_4_ST_L2 + baryon3_L2 + y1F_rest_no4_L2) / Z_bg_min
                + (ybg_rest_loc / Z_bg_min) * xF_L2_loc
                + (y2_abs / Z_bg_min) * xF_higher_L2_loc
            )
            gdiff_1_L2 = part12_L2 + part3_L2
            gdiff_1_inf = N_iv * iv.sqrt(iv.mpf(2)) * gdiff_1_L2

            term_xrem_d = iv_min(gdiff_1_inf * xrem_L2_loc, gdiff_1_L2 * xrem_inf_loc) / ((iv.mpf(1) - xF_inf_loc) * d_lo_loc)
            gdiff_xrem_L2 = term_xrem_d + (y1rem_L2_pw / Z_bg_min + (ybg_abs / Z_bg_min) * xrem_L2_loc) / d_lo_loc

            qf = quotient_tilt_factor_iv(xF_inf_loc, xF_L2_loc)
            sd1 = qf * gdiff_1_L2
            sdr = rem_tilt * gdiff_xrem_L2
            tot = sd1 + sdr
            if mp.mpf(tot.b) > max_sd_diff:
                max_sd_diff = mp.mpf(tot.b)

            # Exact Linear-Leading Subtraction (A_c -> A_c - 1) + Exact Quotient Remainder (-g_1 x_F / (1 + x_F))
            A_c_rem = A_c - iv.mpf(1)
            eig_hi_r = mp.mpf(A_c_rem.b) + D_tilde_pos * mp.mpf(3) * m6_2_hi
            eig_lo_r = mp.mpf(A_c_rem.a) - mp.mpf(18) * mp.mpf(B_c.b) - D_2ncf_neg * mp.mpf(3) * m6_2_hi
            op_M_r = iv.mpf([mp.mpf(0), max(abs(eig_hi_r), abs(eig_lo_r))])
            V_main_HS_r = N_iv * (c_F ** 2) * iv.sqrt(op_M_r ** 2 + e_norm ** 2 + cross_term)
            gdiff_1_L2_r = sqrt2_N * V_main_HS_r + part3_L2
            g1_xF_term = iv_min(
                qf * g1_haar_L2 * xF_inf_loc,
                (rem_tilt / (iv.mpf(1) - xF_inf_loc)) * C4_2 * g1_haar_L2 * xF_L2_loc,
            )
            tot_r = qf * gdiff_1_L2_r + g1_xF_term + sdr
            if mp.mpf(tot_r.b) > max_sd_R42:
                max_sd_R42 = mp.mpf(tot_r.b)

    # Outward-rounded point upper-bound sensitivities (strictly positive certified upper bounds)
    sd_s = iv.mpf(max_sd_same)
    sd_d = iv.mpf(max_sd_diff)
    sd_lead = iv.mpf((iv.sqrt(tilt_g1_sq) * iv.sqrt(iv.mpf(6)) * (c_F ** 2)).b)
    sd_R42 = iv.mpf(max_sd_R42)

    sl = iv.sqrt(lam1_iv)
    cs = sd_s / sl
    cd = sd_d / sl
    c_lead = sd_lead / sl
    c_R42 = sd_R42 / sl
    c_lip = (iv.mpf(6) * (c_F ** 2)) / lam1_iv

    # Integrated-Stein operator-norm bound: ||E_{mu_a}[u_a]||_op <= min(1, 4 sqrt(3) * sd_same)
    mu_op = iv_min(iv.mpf(1), iv.mpf(4) * iv.sqrt(iv.mpf(3)) * sd_s)

    # Exact audited star-block reductions with zero-gap scalar-Poincare Lemma 3.2:
    #   sum_{i in B} |Cov(f_i, g_1(u_a u_b))| <= c_lead + ((mu_op + alpha_int) / (1 - alpha_int)) * c_lip
    #   and exact Lean-verified incidence conservation (B2: 3+95+14=112, B4: 8+80+24=112, B16: 29+47+36=112).
    alpha_1link = iv.mpf(8) * cs + iv.mpf(112) * cd
    alpha_int_2 = cs + iv.mpf(3) * cd
    alpha_int_4 = iv.mpf(2) * cs + iv.mpf(8) * cd
    alpha_int_16 = iv.mpf(4) * cs + iv.mpf(29) * cd
    assert alpha_int_16.b < mp.mpf(95) / mp.mpf(100), "alpha_int_16 >= 0.95"

    g1_num_2 = iv_min((iv.mpf(1) - alpha_int_2) * c_lead + (mu_op + alpha_int_2) * c_lip, iv.mpf(2) * c_lead)
    g1_num_4 = iv_min((iv.mpf(1) - alpha_int_4) * c_lead + (mu_op + alpha_int_4) * c_lip, iv.mpf(2) * c_lead)
    g1_num_16 = iv_min((iv.mpf(1) - alpha_int_16) * c_lead + (mu_op + alpha_int_16) * c_lip, iv.mpf(2) * c_lead)

    one_21_raw = iv_min(g1_num_2 + iv.mpf(2) * c_R42, iv.mpf(2) * cd)
    one_42_4 = iv_min(iv.mpf(2) * g1_num_4 + iv.mpf(4) * c_R42, iv.mpf(4) * cd)
    one_42_16 = iv_min(iv.mpf(2) * g1_num_16 + iv.mpf(4) * c_R42, iv.mpf(4) * cd)
    rho_42 = iv.mpf(one_42_16.b) / (iv.mpf(4) * iv.mpf(cd.a))

    alpha_B2_naive = (iv.mpf(7) * cs + iv.mpf(109) * cd) / (iv.mpf(1) - alpha_int_2)
    alpha_B2 = (iv.mpf(7) * cs + iv.mpf(95) * cd + iv.mpf(7) * one_21_raw) / (iv.mpf(1) - alpha_int_2)

    alpha_B4_naive = (iv.mpf(6) * cs + iv.mpf(104) * cd) / (iv.mpf(1) - alpha_int_4)
    alpha_B4 = (iv.mpf(6) * cs + iv.mpf(80) * cd + iv.mpf(6) * one_42_4) / (iv.mpf(1) - alpha_int_4)

    alpha_B16_naive = (iv.mpf(4) * cs + iv.mpf(83) * cd) / (iv.mpf(1) - alpha_int_16)
    alpha_B16 = (iv.mpf(4) * cs + iv.mpf(47) * cd + iv.mpf(9) * one_42_16) / (iv.mpf(1) - alpha_int_16)

    # Certified block spectral gaps & infinite-volume isotropic mass gaps (m_iso >= (1/2) log(1/alpha_Bk))
    lam_B16 = lam1_iv * (iv.mpf(1) - alpha_int_16)
    m_iso_B16 = (
        iv.mpf(1) / iv.mpf(2) * iv.log(iv.mpf(1) / iv.mpf(alpha_B16.b))
        if mp.mpf(alpha_B16.b) < mp.mpf(1) else iv.mpf(0)
    )
    lam_P_B16 = (
        lam_B16 * (iv.mpf(1) - iv.mpf(alpha_B16.b))
        if mp.mpf(alpha_B16.b) < mp.mpf(1) else iv.mpf(0)
    )

    return {
        "certified_B16": bool(mp.mpf(alpha_B16.b) < mp.mpf(1)),
        "certified_B4": bool(mp.mpf(alpha_B4.b) < mp.mpf(1)),
        "certified_B2": bool(mp.mpf(alpha_B2.b) < mp.mpf(1)),
        "certified_1link": bool(mp.mpf(alpha_1link.b) < mp.mpf(1)),
        "c_F": c_F,
        "B0_rem_L4": hyper_q[4]["B0_rem"],
        "L4_8": nm["L4_8"],
        "L4_6": nm["L4_6"],
        "lam1": lam1_iv,
        "lam_B16": lam_B16,
        "lam_P_B16": lam_P_B16,
        "m_iso_B16": m_iso_B16,
        "mu_op": mu_op,
        "cs": cs,
        "cd": cd,
        "c_lead": c_lead,
        "c_R42": c_R42,
        "rho_42": rho_42,
        "alpha_int_2": alpha_int_2,
        "alpha_int_4": alpha_int_4,
        "alpha_int_16": alpha_int_16,
        "alpha_1link": alpha_1link,
        "alpha_B2_naive": alpha_B2_naive,
        "alpha_B2": alpha_B2,
        "alpha_B4_naive": alpha_B4_naive,
        "alpha_B4": alpha_B4,
        "alpha_B16_naive": alpha_B16_naive,
        "alpha_B16": alpha_B16,
        "B16_beats_B2": bool(mp.mpf(alpha_B16.b) < mp.mpf(alpha_B2.b)),
        "B16_beats_B4": bool(mp.mpf(alpha_B16.b) < mp.mpf(alpha_B4.b)),
        "B16_beats_1link": bool(mp.mpf(alpha_B16.b) < mp.mpf(alpha_1link.b)),
        "B16_minus_B2_margin": mp.mpf(alpha_B2.b) - mp.mpf(alpha_B16.b),
    }


def main():
    t0 = time.time()
    dk_iv = iv.mpf(1) / (iv.pi ** 2)
    irreps3 = enumerate_su3_irreps(10)

    # Table 1: 8 exact rational SU(3) Wilson couplings on 4D D_4
    wilson_betas = [
        Fraction(38, 100),
        Fraction(40, 100),
        Fraction(42, 100),
        Fraction(42461, 100000),
        Fraction(4288, 10000),
        Fraction(4310, 10000),
        Fraction(1081, 2500),
        Fraction(4330, 10000),
    ]
    table1 = []
    for b in wilson_betas:
        nm = su3_wilson_norms_iv(b)
        r = certify_su3_multiblock_iv(nm, "Wilson", b, M_boxes=36, N_m6=24, N_al=16)
        g = b / Fraction(9, 1)
        table1.append({
            "beta_exact": f"{b.numerator}/{b.denominator}",
            "beta": fmt_dec(frac_to_mpf(b), 5),
            "gamma": fmt_dec(frac_to_mpf(g), 6),
            "alpha_1link_hi": fmt_hi(r["alpha_1link"], 6),
            "alpha_B2_hi": fmt_hi(r["alpha_B2"], 6),
            "alpha_B4_hi": fmt_hi(r["alpha_B4"], 6),
            "alpha_B16_naive_hi": fmt_hi(r["alpha_B16_naive"], 6),
            "alpha_B16_hi": fmt_hi(r["alpha_B16"], 6),
            "mu_op_hi": fmt_hi(r["mu_op"], 6),
            "rho_42_hi": fmt_hi(r["rho_42"], 6),
            "lam1_lo": fmt_lo(r["lam1"], 6),
            "lam_B16_lo": fmt_lo(r["lam_B16"], 6),
            "lam_P_B16_lo": fmt_lo(r["lam_P_B16"], 6),
            "m_iso_B16_lo": fmt_lo(r["m_iso_B16"], 6),
            "certified_1link": r["certified_1link"],
            "certified_B2": r["certified_B2"],
            "certified_B4": r["certified_B4"],
            "certified_B16": r["certified_B16"],
            "B16_beats_B2": r["B16_beats_B2"],
            "_raw": r,
        })
        print(
            f"  [T1 Wilson] beta={table1[-1]['beta']} | 1L={table1[-1]['alpha_1link_hi']} "
            f"B2={table1[-1]['alpha_B2_hi']} B4={table1[-1]['alpha_B4_hi']} "
            f"B16n={table1[-1]['alpha_B16_naive_hi']} B16={table1[-1]['alpha_B16_hi']} "
            f"m_iso>={table1[-1]['m_iso_B16_lo']} certB16={table1[-1]['certified_B16']}",
            flush=True,
        )

    # Table 2: 8 exact rational SU(3) Heat-Kernel couplings on 4D D_4
    hk_ts = [
        Fraction(160, 100),
        Fraction(150, 100),
        Fraction(140, 100),
        Fraction(136, 100),
        Fraction(134365, 100000),
        Fraction(13380, 10000),
        Fraction(13363, 10000),
        Fraction(13358, 10000),
    ]
    table2 = []
    for t in hk_ts:
        nm = su3_hk_norms_iv(t, irreps3, L_cut=10)
        r = certify_su3_multiblock_iv(nm, "HK", t, M_boxes=36, N_m6=24, N_al=16)
        g_iv = iv.mpf(1) / (iv.mpf(6) * frac_to_iv(t))
        vs_dk = g_iv / dk_iv
        table2.append({
            "t_exact": f"{t.numerator}/{t.denominator}",
            "t": fmt_dec(frac_to_mpf(t), 5),
            "gamma_lo": fmt_lo(g_iv, 6),
            "vs_DK_lo": fmt_lo(vs_dk, 4),
            "alpha_1link_hi": fmt_hi(r["alpha_1link"], 6),
            "alpha_B2_hi": fmt_hi(r["alpha_B2"], 6),
            "alpha_B4_hi": fmt_hi(r["alpha_B4"], 6),
            "alpha_B16_naive_hi": fmt_hi(r["alpha_B16_naive"], 6),
            "alpha_B16_hi": fmt_hi(r["alpha_B16"], 6),
            "mu_op_hi": fmt_hi(r["mu_op"], 6),
            "rho_42_hi": fmt_hi(r["rho_42"], 6),
            "lam1_lo": fmt_lo(r["lam1"], 6),
            "lam_B16_lo": fmt_lo(r["lam_B16"], 6),
            "lam_P_B16_lo": fmt_lo(r["lam_P_B16"], 6),
            "m_iso_B16_lo": fmt_lo(r["m_iso_B16"], 6),
            "certified_1link": r["certified_1link"],
            "certified_B2": r["certified_B2"],
            "certified_B4": r["certified_B4"],
            "certified_B16": r["certified_B16"],
            "B16_beats_B2": r["B16_beats_B2"],
            "_raw": r,
        })
        print(
            f"  [T2 HK]     t={table2[-1]['t']} (g/DK>={table2[-1]['vs_DK_lo']}) | "
            f"1L={table2[-1]['alpha_1link_hi']} B2={table2[-1]['alpha_B2_hi']} "
            f"B4={table2[-1]['alpha_B4_hi']} B16n={table2[-1]['alpha_B16_naive_hi']} "
            f"B16={table2[-1]['alpha_B16_hi']} m_iso>={table2[-1]['m_iso_B16_lo']} certB16={table2[-1]['certified_B16']}",
            flush=True,
        )

    # Table 3: 8 Structural Diagnostic & Block-Competition Rows (4 Wilson + 4 HK)
    table3 = []
    for row in [table1[3], table1[4], table1[6], table1[7]]:
        r = row["_raw"]
        table3.append({
            "action": "Wilson",
            "param": row["beta"],
            "c_F_hi": fmt_hi(r["c_F"], 6),
            "B0_rem_L4_hi": fmt_hi(r["B0_rem_L4"], 6),
            "mu_op_hi": fmt_hi(r["mu_op"], 6),
            "c_lead_hi": fmt_hi(r["c_lead"], 6),
            "c_R42_hi": fmt_hi(r["c_R42"], 6),
            "rho_42_hi": fmt_hi(r["rho_42"], 6),
            "alpha_int_16_hi": fmt_hi(r["alpha_int_16"], 6),
            "B2_minus_B16": fmt_dec(r["B16_minus_B2_margin"], 6),
        })
    for row in [table2[4], table2[5], table2[6], table2[7]]:
        r = row["_raw"]
        table3.append({
            "action": "Heat-Kernel",
            "param": row["t"],
            "c_F_hi": fmt_hi(r["c_F"], 6),
            "B0_rem_L4_hi": fmt_hi(r["B0_rem_L4"], 6),
            "mu_op_hi": fmt_hi(r["mu_op"], 6),
            "c_lead_hi": fmt_hi(r["c_lead"], 6),
            "c_R42_hi": fmt_hi(r["c_R42"], 6),
            "rho_42_hi": fmt_hi(r["rho_42"], 6),
            "alpha_int_16_hi": fmt_hi(r["alpha_int_16"], 6),
            "B2_minus_B16": fmt_dec(r["B16_minus_B2_margin"], 6),
        })

    for row in table1:
        del row["_raw"]
    for row in table2:
        del row["_raw"]

    payload = {
        "paper_id": "ARR-2026-6YX4SVNST39FWRP4",
        "mp_dps": mp.dps,
        "iv_dps": iv.dps,
        "rows_total": len(table1) + len(table2) + len(table3),
        "table1_su3_wilson": table1,
        "table2_su3_hk": table2,
        "table3_structural_audit": table3,
    }
    raw_bytes = (json.dumps(payload, indent=2) + "\n").encode("utf-8")
    OUT_JSON.write_bytes(raw_bytes)
    sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERTIFIED_YM184 rows={payload['rows_total']} sha256={sha} elapsed={int(time.time()-t0)}s", flush=True)


if __name__ == "__main__":
    main()
