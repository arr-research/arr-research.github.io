"""Zero-float 140-digit outward-rounded interval certifier for YM-177 (ARR-2026-7345H2XSQT84YTFB).

Certifies all 24 benchmark rows across Tables 1-3 (8 rows per table) for:
  - Theorem 2.1: Uniform All-N zero-subtraction heat-kernel L^q envelopes, Hypercontractive
    Parseval Duality, and N-independent Conditioned-Jensen partition-function floors on SU(N).
  - Theorem 3.1: 4D D_4 Color-0 star decimation, 2-block Courant-Fischer / Holley-Stroock
    O(N) single-link spectral gaps, and per-star-incidence Dobrushin cross-variation bounds.
  - Theorem 4.1: Complete All-Rank (every N >= 2 simultaneously!) infinite-volume uniqueness,
    volume-uniform O(N) spectral gap, and certified positive temporal mass gap on 4D D_4,
    contrasted with the fixed-coupling Douglas-Kazakov N_cross = 99 obstruction.

AST-pure: 0 floating-point literals, 0 float() calls.
"""

from __future__ import annotations

import ast
import ctypes
import hashlib
import json
import os
import pathlib
from fractions import Fraction
import mpmath as mp

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

try:
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
except Exception:
    pass

mp.mp.dps = 150
mp.iv.dps = 140
iv = mp.iv

QS = (2, 3, 4, 6, 8, 10, 12)
P0_SET = (2, 3, 4, 6, 8)
PK_SET = (4, 6, 8, 10, 12)


def audit_zero_float_ast(source_path: pathlib.Path) -> dict[str, int]:
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    float_literals = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
    assert float_literals == 0, f"Found {float_literals} float literals"
    assert float_calls == 0, f"Found {float_calls} float() calls"
    return {"float_literals": float_literals, "float_calls": float_calls}


def iv_frac(num: int, den: int = 1):
    return iv.mpf(num) / iv.mpf(den)


def iv_min(a, b):
    return a if mp.mpf(a.b) <= mp.mpf(b.b) else b


def iv_max_hi(a, b):
    return mp.mpf(a.b) if mp.mpf(a.b) >= mp.mpf(b.b) else mp.mpf(b.b)


def fmt_lo(x) -> str:
    # Outward-rounded 12-decimal lower bound
    scale = mp.mpf(10) ** 12
    val = mp.floor(mp.mpf(x.a) * scale)
    iv_int = int(val)
    neg = iv_int < 0
    if neg:
        iv_int = -iv_int
    whole, frac = divmod(iv_int, 10**12)
    return f"{'-' if neg else ''}{whole}.{frac:012d}"


def fmt_hi(x) -> str:
    # Outward-rounded 12-decimal upper bound
    scale = mp.mpf(10) ** 12
    val = mp.ceil(mp.mpf(x.b) * scale)
    iv_int = int(val)
    neg = iv_int < 0
    if neg:
        iv_int = -iv_int
    whole, frac = divmod(iv_int, 10**12)
    return f"{'-' if neg else ''}{whole}.{frac:012d}"


def ceil_q_from_rem(num_factors: int, rem_frac: Fraction) -> int | None:
    if rem_frac <= 0:
        return None
    needed = Fraction(num_factors, 1) / rem_frac
    for q in QS:
        if q >= needed:
            return q
    return None


def certify_uniform_allN(N0: int, C0_num: int, C0_den: int) -> dict[str, object]:
    """Certify uniform All-N bounds valid simultaneously for EVERY integer N >= N0 >= 5."""
    assert N0 >= 5
    N0_iv = iv.mpf(N0)
    C0 = iv_frac(C0_num, C0_den)
    lnN0 = iv.log(N0_iv)
    e_iv = iv.exp(iv.mpf(1))
    sqrt2 = iv.sqrt(iv.mpf(2))

    delta0 = (lnN0 + C0) / (N0_iv * N0_iv)
    eta0 = iv.exp(delta0 - C0)
    B0_F = sqrt2 * eta0

    def Lq_F(q: int):
        return B0_F if q <= 2 else (iv.mpf(q - 1) * B0_F)

    def Lq_F1_sqrtN(q: int):
        return (sqrt2 * eta0) if q <= 2 else (iv.mpf(q - 1) * sqrt2 * eta0)

    def N_Lr_F_dual(q: int):
        return eta0 if q <= 2 else (iv.mpf(q - 1) * eta0)

    def B0rem_allN(C_eff):
        if mp.mpf(C_eff.a) <= 0:
            return None
        U1 = iv.exp(iv.mpf(2) * delta0 - iv.mpf(2) * C_eff)
        if mp.mpf(U1.b) >= iv_frac(9, 20).a:
            return None
        exp_r2_N = iv.exp((iv.mpf(4) / N0_iv + iv.mpf(8) / (N0_iv * N0_iv)) * lnN0)
        c2_r2_lo = iv.mpf(2) - iv.mpf(2) / N0_iv - iv.mpf(4) / (N0_iv * N0_iv)
        U2 = iv_frac(1, 4) * exp_r2_N * iv.exp(-iv.mpf(2) * C_eff * c2_r2_lo)
        if mp.mpf(U2.b) >= iv_frac(9, 20).a:
            return None
        # r >= 3 terms exist only for N >= 6 (since floor(5/2) = 2)
        N1_iv = iv.mpf(N0 if N0 >= 6 else 6)
        lnN1 = iv.log(N1_iv)
        ep1 = (iv.mpf(3) / N1_iv) * lnN1 - iv.log(iv.mpf(3)) + iv.mpf(1) - C_eff * (iv.mpf(1) - iv.mpf(3) / N1_iv)
        ep2 = -iv_frac(1, 2) * lnN1 + iv.log(iv.mpf(2)) + iv.mpf(1) - iv_frac(1, 2) * C_eff
        M3_hi = iv_max_hi(ep1, ep2)
        if M3_hi >= mp.mpf(-1) / mp.mpf(20):
            return None
        M3 = iv.mpf([M3_hi, M3_hi])
        e2m = iv.exp(iv.mpf(2) * M3)
        e6m = iv.exp(iv.mpf(6) * M3)
        if mp.mpf(e6m.b) >= iv_frac(1, 2).a:
            return None
        log_P3 = iv.mpf(2) * e6m / ((iv.mpf(1) - e2m) * (iv.mpf(1) - e6m))
        E_u2 = (iv.mpf(2) * U2) / ((iv.mpf(1) - U2) ** 2)
        E_p3 = log_P3 * iv.exp(log_P3)
        E_ge2 = E_u2 + E_p3 + E_u2 * E_p3
        P_ge2 = iv.mpf(1) + E_ge2
        E1 = (U1 * U1 * iv.mpf(3)) / ((iv.mpf(1) - U1) ** 2)
        B0sq_rem = E1 * P_ge2 + (iv.mpf(1) + iv.mpf(2) * U1) * E_ge2
        return iv.sqrt(B0sq_rem), U1

    B0_rem = {}
    K_Lq = {}
    Del_Lq = {}
    B1_rem = {}
    for q in QS:
        Cq = C0 if q == 2 else (C0 - iv.log(iv.mpf(q - 1)))
        res_q = B0rem_allN(Cq)
        assert res_q is not None
        b0, u1 = res_q
        B0_rem[q] = b0
        K_Lq[q] = iv.sqrt(iv.mpf(1) + iv.mpf(2) * u1 + b0 * b0)
        Del_Lq[q] = iv_min(iv.sqrt(iv.mpf(2) * u1 + b0 * b0), Lq_F(q) + b0)
        best_b1 = None
        for s_num, s_den in ((1, 4), (2, 5), (3, 5)):
            s_iv = iv_frac(s_num, s_den)
            res_s = B0rem_allN(Cq - s_iv)
            if res_s is None:
                continue
            b0_s, _ = res_s
            cand = iv.sqrt(iv.mpf(1) / ((iv.mpf(1) - iv.mpf(1) / (N0_iv * N0_iv)) * iv.mpf(2) * s_iv * e_iv)) * b0_s
            best_b1 = cand if best_b1 is None else iv_min(best_b1, cand)
        assert best_b1 is not None
        B1_rem[q] = best_b1

    def Lq_gradK(q: int):
        return Lq_F1_sqrtN(q) + B1_rem[q]

    # Conditioned-Jensen Z_bg lower bound (N-independent)
    V2 = B0_F * B0_F + B0_rem[2] * B0_rem[2]
    best_Z_iv = None
    for a_pct in (10, 15, 20, 25, 30, 40):
        a = iv_frac(a_pct, 100)
        om_a = iv.mpf(1) - a
        c_a = (a - iv.mpf(1) - iv.log(a)) / (om_a * om_a)
        mu = V2 / (om_a * om_a)
        for q in (4, 6, 8):
            mu = iv_min(mu, (Del_Lq[q] / om_a) ** q)
        if mp.mpf((iv.mpf(7) * mu).b) < mp.mpf(19) / mp.mpf(20):
            mu_G = iv.mpf(1) - iv.mpf(7) * mu
            lin_pen = iv.sqrt(iv.mpf(6) * mu) * iv.sqrt(V2)
            for p in (4, 6, 8):
                lin_pen = iv_min(lin_pen, ((iv.mpf(6) * mu) ** iv_frac(p - 1, p)) * Del_Lq[p])
            E_c = (-c_a * V2 - lin_pen) / mu_G
            Z_iv = mu_G * iv.exp(iv.mpf(7) * E_c)
            if best_Z_iv is None or mp.mpf(Z_iv.a) > mp.mpf(best_Z_iv.a):
                best_Z_iv = Z_iv
    assert best_Z_iv is not None and mp.mpf(best_Z_iv.a) > 0
    Z_bg = iv.mpf([best_Z_iv.a, best_Z_iv.a])

    # Degree-2 telescoping for Z_{1,F}, Z_{1,rem}, grad Z_{1,rem}, L^2(Z_{1,rem})
    lam2_over_N = iv.mpf(2) * (iv.mpf(1) - iv.mpf(1) / N0_iv - iv.mpf(2) / (N0_iv * N0_iv))

    def Lr_rem_dual(q: int):
        Cq = C0 if q <= 2 else (C0 - iv.log(iv.mpf(q - 1)))
        return iv_min(B0_rem[q], iv.exp(-(lnN0 + Cq) * lam2_over_N))

    NZ1F_L2 = iv.mpf(7) * sqrt2 * (eta0 ** 2)
    Z1rem_inf = iv.mpf(7) * (B0_rem[2] ** 2)
    sqrtN_Z1rem_grad = iv.mpf(7) * B1_rem[2] * B0_rem[2]
    Z1rem_L2 = iv.mpf(7) * Lr_rem_dual(2) * B0_rem[2]

    for k in range(2, 8):
        mK = 7 - k
        cnt = k - 1
        bF = bRi = bRg = bRl = None
        for p0 in P0_SET:
            for pK in PK_SET:
                rem = Fraction(1, 1) - Fraction(1, p0) - Fraction(mK, pK)
                p1 = ceil_q_from_rem(2, rem)
                if p1 is None:
                    continue
                Kpow = K_Lq[pK] ** mK
                Dsq = Del_Lq[p1] ** 2
                cF = N_Lr_F_dual(p0) * Dsq * Kpow
                cRi = B0_rem[p0] * Dsq * Kpow
                cRg = B1_rem[p0] * Dsq * Kpow
                cRl = Lr_rem_dual(p0) * Dsq * Kpow
                bF = cF if bF is None else iv_min(bF, cF)
                bRi = cRi if bRi is None else iv_min(bRi, cRi)
                bRg = cRg if bRg is None else iv_min(bRg, cRg)
                bRl = cRl if bRl is None else iv_min(bRl, cRl)
        assert bF is not None
        NZ1F_L2 += iv.mpf(cnt) * bF
        Z1rem_inf += iv.mpf(cnt) * bRi
        sqrtN_Z1rem_grad += iv.mpf(cnt) * bRg
        Z1rem_L2 += iv.mpf(cnt) * bRl

    xF = (sqrt2 * NZ1F_L2) / Z_bg
    xrem = Z1rem_inf / Z_bg
    xtot = xF + xrem
    assert mp.mpf(xtot.b) < mp.mpf(17) / mp.mpf(20)

    # 2-block Courant-Fischer + Holley-Stroock O(N) spectral gap (valid for all N >= 5)
    a_m = iv.mpf(1) - iv.mpf(1) / (N0_iv * N0_iv)
    d_m = lam2_over_N - iv.mpf(4) * xF
    assert mp.mpf(d_m.a) > 0
    beta_over_N = (iv.mpf(2) / N0_iv) * iv.sqrt((iv.mpf(4) + iv.mpf(2) / (N0_iv * N0_iv)) / a_m) * xF
    lam_2blk = (a_m + d_m - iv.sqrt((d_m - a_m) ** 2 + iv.mpf(4) * (beta_over_N ** 2))) / iv.mpf(2)
    hrem_osc = -xtot - iv.log(iv.mpf(1) - xtot) + iv.mpf(2) * xrem
    Hrem_osc = iv.mpf(8) * hrem_osc
    c_gap = iv.exp(-Hrem_osc) * lam_2blk
    assert mp.mpf(c_gap.a) > 0

    tilt = iv.exp(iv_frac(1, 2) * (iv.mpf(8) * xF + Hrem_osc))
    d_lo = iv.mpf(1) - xtot
    sd_same = tilt * ((NZ1F_L2 / iv.sqrt(N0_iv) + sqrtN_Z1rem_grad) / Z_bg) / d_lo

    # Diff-staple degree-1 telescoping
    N32_y1F = sqrt2 * (eta0 ** 2)
    sqrtN_y1rem = Lr_rem_dual(2) * B1_rem[2]
    sqrtN_ybg = iv.mpf(0)
    for k in range(1, 7):
        mK = 6 - k
        bYF = bYR = bBG = None
        for p1 in P0_SET:
            for pK in PK_SET:
                rem_bg = Fraction(1, 1) - Fraction(1, p1) - Fraction(mK, pK)
                p2_bg = ceil_q_from_rem(1, rem_bg)
                if p2_bg is not None:
                    cBG = Lq_gradK(p1) * Del_Lq[p2_bg] * (K_Lq[pK] ** mK)
                    bBG = cBG if bBG is None else iv_min(bBG, cBG)
                for p0 in P0_SET:
                    rem = rem_bg - Fraction(1, p0)
                    p2 = ceil_q_from_rem(1, rem)
                    if p2 is None:
                        continue
                    Kpow = K_Lq[pK] ** mK
                    cYF = N_Lr_F_dual(p0) * Lq_gradK(p1) * Del_Lq[p2] * Kpow
                    cYR = Lr_rem_dual(p0) * Lq_gradK(p1) * Del_Lq[p2] * Kpow
                    bYF = cYF if bYF is None else iv_min(bYF, cYF)
                    bYR = cYR if bYR is None else iv_min(bYR, cYR)
        assert bYF is not None and bBG is not None
        N32_y1F += bYF
        sqrtN_y1rem += bYR
        sqrtN_ybg += bBG

    sd_diff = tilt * (
        (N32_y1F / N0_iv + sqrtN_y1rem) / Z_bg
        + (sqrtN_ybg / (Z_bg ** 2)) * (NZ1F_L2 / N0_iv + Z1rem_L2)
    ) / d_lo

    alpha = (iv.mpf(8) * sd_same + iv.mpf(112) * sd_diff) / (iv.sqrt(c_gap) * N0_iv)
    assert mp.mpf(alpha.b) < mp.mpf(1)
    m_phys = iv_frac(1, 2) * (-iv.log(alpha))
    gamma_N0 = iv.mpf(1) / (iv.mpf(2) * (lnN0 + C0))
    return {
        "N0": N0,
        "C0_frac": f"{C0_num}/{C0_den}",
        "B0_F": B0_F,
        "B0_rem_2": B0_rem[2],
        "K_L8": K_Lq[8],
        "Z_bg": Z_bg,
        "xF": xF,
        "xrem": xrem,
        "c_gap": c_gap,
        "sd_same": sd_same,
        "sd_diff": sd_diff,
        "alpha": alpha,
        "m_phys": m_phys,
        "gamma_N0": gamma_N0,
    }


def certify_fixed_lowN(N: int, C0_num: int, C0_den: int) -> dict[str, object]:
    """Certify exact zero-truncation Holley-Stroock contraction for N in {2, 3, 4}."""
    assert N in (2, 3, 4)
    N_iv = iv.mpf(N)
    C0 = iv_frac(C0_num, C0_den)
    tau = iv.log(N_iv) + C0
    t = tau / N_iv
    e_iv = iv.exp(iv.mpf(1))
    sqrt2 = iv.sqrt(iv.mpf(2))

    c2F = iv_frac(N * N - 1, N)
    cF = iv.exp(-t * c2F)
    B0_F = (iv.mpf(2) * cF) if N == 2 else (sqrt2 * N_iv * cF)

    def Lq_F(q: int):
        return B0_F if q <= 2 else (iv.mpf(q - 1) * B0_F)

    def Lq_F1_sqrtN(q: int):
        return B0_F if q <= 2 else (iv.mpf(q - 1) * B0_F)

    def N_Lr_F_dual(q: int):
        val = N_iv * cF
        return val if q <= 2 else (iv.mpf(q - 1) * val)

    def B0rem_fixed(t_eff):
        if mp.mpf(t_eff.a) <= 0:
            return None
        if N == 2:
            r = iv_frac(16, 9) * iv.exp(-iv.mpf(7) * t_eff)
            if mp.mpf(r.b) >= iv_frac(1, 2).a:
                return None
            b0sq = iv.mpf(9) * iv.exp(-iv.mpf(8) * t_eff) / (iv.mpf(1) - r)
            uFsq = iv.mpf(4) * iv.exp(-iv.mpf(3) * t_eff)
            return iv.sqrt(b0sq), uFsq
        elif N == 3:
            u1 = iv.mpf(9) * iv.exp(-iv_frac(16, 3) * t_eff)
            if mp.mpf(u1.b) >= iv_frac(9, 20).a:
                return None
            b0sq = (u1 * u1 * iv.mpf(3)) / ((iv.mpf(1) - u1) ** 2)
            return iv.sqrt(b0sq), iv.mpf(2) * u1
        else:
            u1 = iv.mpf(16) * iv.exp(-iv_frac(15, 2) * t_eff)
            u2 = iv.mpf(36) * iv.exp(-iv.mpf(10) * t_eff)
            if mp.mpf(u1.b) >= iv_frac(9, 20).a or mp.mpf(u2.b) >= iv_frac(9, 20).a:
                return None
            E2 = u2 / (iv.mpf(1) - u2)
            P2 = iv.mpf(1) + E2
            E1 = (u1 * u1 * iv.mpf(3)) / ((iv.mpf(1) - u1) ** 2)
            b0sq = E1 * P2 + (iv.mpf(1) + iv.mpf(2) * u1) * E2
            return iv.sqrt(b0sq), iv.mpf(2) * u1

    B0_rem = {}
    K_Lq = {}
    Del_Lq = {}
    B1_rem = {}
    for q in QS:
        tq = t if q == 2 else (t - iv.log(iv.mpf(q - 1)) / N_iv)
        res_q = B0rem_fixed(tq)
        assert res_q is not None
        b0, uFsq = res_q
        B0_rem[q] = b0
        K_Lq[q] = iv.sqrt(iv.mpf(1) + uFsq + b0 * b0)
        Del_Lq[q] = iv_min(iv.sqrt(uFsq + b0 * b0), Lq_F(q) + b0)
        best_b1 = None
        for s_num, s_den in ((1, 4), (2, 5), (3, 5)):
            s_iv = iv_frac(s_num, s_den)
            res_s = B0rem_fixed(tq - s_iv / N_iv)
            if res_s is None:
                continue
            b0_s, _ = res_s
            cand = iv.sqrt(iv.mpf(1) / ((iv.mpf(1) - iv.mpf(1) / (N_iv * N_iv)) * iv.mpf(2) * s_iv * e_iv)) * b0_s
            best_b1 = cand if best_b1 is None else iv_min(best_b1, cand)
        assert best_b1 is not None
        B1_rem[q] = best_b1

    def Lq_gradK(q: int):
        return Lq_F1_sqrtN(q) + B1_rem[q]

    V2 = B0_F * B0_F + B0_rem[2] * B0_rem[2]
    best_Z_iv = None
    for a_pct in (10, 15, 20, 25, 30, 40):
        a = iv_frac(a_pct, 100)
        om_a = iv.mpf(1) - a
        c_a = (a - iv.mpf(1) - iv.log(a)) / (om_a * om_a)
        mu = V2 / (om_a * om_a)
        for q in (4, 6, 8):
            mu = iv_min(mu, (Del_Lq[q] / om_a) ** q)
        if mp.mpf((iv.mpf(7) * mu).b) < mp.mpf(19) / mp.mpf(20):
            mu_G = iv.mpf(1) - iv.mpf(7) * mu
            lin_pen = iv.sqrt(iv.mpf(6) * mu) * iv.sqrt(V2)
            for p in (4, 6, 8):
                lin_pen = iv_min(lin_pen, ((iv.mpf(6) * mu) ** iv_frac(p - 1, p)) * Del_Lq[p])
            E_c = (-c_a * V2 - lin_pen) / mu_G
            Z_iv = mu_G * iv.exp(iv.mpf(7) * E_c)
            if best_Z_iv is None or mp.mpf(Z_iv.a) > mp.mpf(best_Z_iv.a):
                best_Z_iv = Z_iv
    assert best_Z_iv is not None and mp.mpf(best_Z_iv.a) > 0
    Z_bg = iv.mpf([best_Z_iv.a, best_Z_iv.a])

    lam2_exact = {2: iv.mpf(4), 3: iv.mpf(6), 4: iv.mpf(5)}[N]

    def Lr_rem_dual(q: int):
        tq = t if q <= 2 else (t - iv.log(iv.mpf(q - 1)) / N_iv)
        return iv_min(B0_rem[q], iv.exp(-tq * lam2_exact))

    NZ1F_L2 = iv.mpf(7) * (N_iv * cF) * B0_F
    Z1rem_inf = iv.mpf(7) * (B0_rem[2] ** 2)
    sqrtN_Z1rem_grad = iv.mpf(7) * B1_rem[2] * B0_rem[2]
    Z1rem_L2 = iv.mpf(7) * Lr_rem_dual(2) * B0_rem[2]

    for k in range(2, 8):
        mK = 7 - k
        cnt = k - 1
        bF = bRi = bRg = bRl = None
        for p0 in P0_SET:
            for pK in PK_SET:
                rem = Fraction(1, 1) - Fraction(1, p0) - Fraction(mK, pK)
                p1 = ceil_q_from_rem(2, rem)
                if p1 is None:
                    continue
                Kpow = K_Lq[pK] ** mK
                Dsq = Del_Lq[p1] ** 2
                cF_ = N_Lr_F_dual(p0) * Dsq * Kpow
                cRi = B0_rem[p0] * Dsq * Kpow
                cRg = B1_rem[p0] * Dsq * Kpow
                cRl = Lr_rem_dual(p0) * Dsq * Kpow
                bF = cF_ if bF is None else iv_min(bF, cF_)
                bRi = cRi if bRi is None else iv_min(bRi, cRi)
                bRg = cRg if bRg is None else iv_min(bRg, cRg)
                bRl = cRl if bRl is None else iv_min(bRl, cRl)
        assert bF is not None
        NZ1F_L2 += iv.mpf(cnt) * bF
        Z1rem_inf += iv.mpf(cnt) * bRi
        sqrtN_Z1rem_grad += iv.mpf(cnt) * bRg
        Z1rem_L2 += iv.mpf(cnt) * bRl

    xF = (NZ1F_L2 / Z_bg) if N == 2 else ((sqrt2 * NZ1F_L2) / Z_bg)
    xrem = Z1rem_inf / Z_bg
    xtot = xF + xrem
    assert mp.mpf(xtot.b) < mp.mpf(17) / mp.mpf(20)

    h_osc = iv.log(iv.mpf(1) + xtot) - iv.log(iv.mpf(1) - xtot)
    H_osc = iv.mpf(8) * h_osc
    lam1_lo = c2F * iv.exp(-H_osc)
    c_gap = lam1_lo / N_iv
    tilt = iv.exp(iv_frac(1, 2) * H_osc)
    d_lo = iv.mpf(1) - xtot
    sd_same = tilt * ((NZ1F_L2 / iv.sqrt(N_iv) + sqrtN_Z1rem_grad) / Z_bg) / d_lo

    N32_y1F = (N_iv * cF) * B0_F
    sqrtN_y1rem = Lr_rem_dual(2) * B1_rem[2]
    sqrtN_ybg = iv.mpf(0)
    for k in range(1, 7):
        mK = 6 - k
        bYF = bYR = bBG = None
        for p1 in P0_SET:
            for pK in PK_SET:
                rem_bg = Fraction(1, 1) - Fraction(1, p1) - Fraction(mK, pK)
                p2_bg = ceil_q_from_rem(1, rem_bg)
                if p2_bg is not None:
                    cBG = Lq_gradK(p1) * Del_Lq[p2_bg] * (K_Lq[pK] ** mK)
                    bBG = cBG if bBG is None else iv_min(bBG, cBG)
                for p0 in P0_SET:
                    rem = rem_bg - Fraction(1, p0)
                    p2 = ceil_q_from_rem(1, rem)
                    if p2 is None:
                        continue
                    Kpow = K_Lq[pK] ** mK
                    cYF = N_Lr_F_dual(p0) * Lq_gradK(p1) * Del_Lq[p2] * Kpow
                    cYR = Lr_rem_dual(p0) * Lq_gradK(p1) * Del_Lq[p2] * Kpow
                    bYF = cYF if bYF is None else iv_min(bYF, cYF)
                    bYR = cYR if bYR is None else iv_min(bYR, cYR)
        assert bYF is not None and bBG is not None
        N32_y1F += bYF
        sqrtN_y1rem += bYR
        sqrtN_ybg += bBG

    sd_diff = tilt * (
        (N32_y1F / N_iv + sqrtN_y1rem) / Z_bg
        + (sqrtN_ybg / (Z_bg ** 2)) * (NZ1F_L2 / N_iv + Z1rem_L2)
    ) / d_lo

    alpha = (iv.mpf(8) * sd_same + iv.mpf(112) * sd_diff) / (iv.sqrt(c_gap) * N_iv)
    assert mp.mpf(alpha.b) < mp.mpf(1)
    m_phys = iv_frac(1, 2) * (-iv.log(alpha))
    gamma_N = iv.mpf(1) / (iv.mpf(2) * tau)
    return {
        "N": N,
        "C0_frac": f"{C0_num}/{C0_den}",
        "B0_F": B0_F,
        "B0_rem_2": B0_rem[2],
        "K_L8": K_Lq[8],
        "Z_bg": Z_bg,
        "xF": xF,
        "xrem": xrem,
        "lam1_lo": lam1_lo,
        "c_gap": c_gap,
        "sd_same": sd_same,
        "sd_diff": sd_diff,
        "alpha": alpha,
        "m_phys": m_phys,
        "gamma_N": gamma_N,
    }


def make_row(label: str, symbol: str, val) -> dict[str, str]:
    return {"label": label, "symbol": symbol, "lo": fmt_lo(val), "hi": fmt_hi(val)}


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    ast_res = audit_zero_float_ast(this_file)

    # Low ranks N = 2, 3, 4 at universal C0 = 47/10
    r2 = certify_fixed_lowN(2, 47, 10)
    r3 = certify_fixed_lowN(3, 47, 10)
    r4 = certify_fixed_lowN(4, 47, 10)
    # Uniform All-N windows: N >= 5 (C0=47/10), N >= 11 (201/50), N >= 20 (177/50), N >= 50 (317/100)
    u5 = certify_uniform_allN(5, 47, 10)
    u11 = certify_uniform_allN(11, 201, 50)
    u20 = certify_uniform_allN(20, 177, 50)
    u50 = certify_uniform_allN(50, 317, 100)

    # Large-N DK contrast: B_{0,F}(N) at gamma_DK = 1/pi^2 (tau_DK = pi^2/2)
    tau_dk = (iv.pi ** 2) / iv.mpf(2)
    B0F_98 = iv.sqrt(iv.mpf(2)) * iv.mpf(98) * iv.exp(-tau_dk * (iv.mpf(1) - iv_frac(1, 98 * 98)))
    B0F_99 = iv.sqrt(iv.mpf(2)) * iv.mpf(99) * iv.exp(-tau_dk * (iv.mpf(1) - iv_frac(1, 99 * 99)))
    assert mp.mpf(B0F_98.b) < mp.mpf(1) and mp.mpf(B0F_99.a) > mp.mpf(1)

    # Table 1 (Theorem 2.1): 8 rows — heat-kernel L^q envelopes & Conditioned-Jensen Z_bg floors
    table1 = [
        make_row("Uniform fundamental L2 norm (N>=5, C0=47/10)", "B_{0,F}(5, 47/10)", u5["B0_F"]),
        make_row("Uniform remainder L2 norm (N>=5, C0=47/10)", "B_{0,rem,2}(5, 47/10)", u5["B0_rem_2"]),
        make_row("Uniform Conditioned-Jensen floor (N>=5, C0=47/10)", "Z_{bg,min}(5, 47/10)", u5["Z_bg"]),
        make_row("Uniform fundamental L2 norm (N>=11, C0=201/50)", "B_{0,F}(11, 201/50)", u11["B0_F"]),
        make_row("Uniform remainder L2 norm (N>=11, C0=201/50)", "B_{0,rem,2}(11, 201/50)", u11["B0_rem_2"]),
        make_row("Uniform heat-kernel L8 norm (N>=11, C0=201/50)", "||K_t||_{L^8}(11, 201/50)", u11["K_L8"]),
        make_row("Uniform Conditioned-Jensen floor (N>=11, C0=201/50)", "Z_{bg,min}(11, 201/50)", u11["Z_bg"]),
        make_row("Uniform Conditioned-Jensen floor (N>=50, C0=317/100)", "Z_{bg,min}(50, 317/100)", u50["Z_bg"]),
    ]

    # Table 2 (Theorem 3.1): 8 rows — decimation amplitudes, O(N) spectral gaps, cross-variations
    table2 = [
        make_row("Star fundamental amplitude (N>=5, C0=47/10)", "x_F(5, 47/10)", u5["xF"]),
        make_row("O(N) 2-block gap prefactor (N>=5, C0=47/10)", "c_{gap}(5, 47/10)", u5["c_gap"]),
        make_row("Star fundamental amplitude (N>=11, C0=201/50)", "x_F(11, 201/50)", u11["xF"]),
        make_row("Star remainder amplitude (N>=11, C0=201/50)", "x_{rem}(11, 201/50)", u11["xrem"]),
        make_row("O(N) 2-block gap prefactor (N>=11, C0=201/50)", "c_{gap}(11, 201/50)", u11["c_gap"]),
        make_row("Same-staple incidence std (N>=11, C0=201/50)", "sigma_{same}(11, 201/50)", u11["sd_same"]),
        make_row("Diff-staple incidence std (N>=11, C0=201/50)", "sigma_{diff}(11, 201/50)", u11["sd_diff"]),
        make_row("O(N) 2-block gap prefactor (N>=20, C0=177/50)", "c_{gap}(20, 177/50)", u20["c_gap"]),
    ]

    # Table 3 (Theorem 4.1): 8 rows — Complete All-Rank (N>=2) contraction & mass gap + DK contrast
    table3 = [
        make_row("SU(2) contraction at C0=47/10 (gamma=0.09271)", "alpha_{W_1}(2, 47/10)", r2["alpha"]),
        make_row("SU(3) contraction at C0=47/10 (gamma=0.08623)", "alpha_{W_1}(3, 47/10)", r3["alpha"]),
        make_row("SU(4) contraction at C0=47/10 (gamma=0.08215)", "alpha_{W_1}(4, 47/10)", r4["alpha"]),
        make_row("Uniform All-(N>=5) contraction at C0=47/10", "alpha_{W_1}(N>=5, 47/10)", u5["alpha"]),
        make_row("Uniform All-(N>=2) temporal mass gap at C0=47/10", "m_{phys}(N>=2, 47/10)", r2["m_phys"]),
        make_row("Uniform All-(N>=11) contraction at C0=201/50", "alpha_{W_1}(N>=11, 201/50)", u11["alpha"]),
        make_row("Uniform All-(N>=20) contraction at C0=177/50", "alpha_{W_1}(N>=20, 177/50)", u20["alpha"]),
        make_row("Uniform All-(N>=50) contraction at C0=317/100", "alpha_{W_1}(N>=50, 317/100)", u50["alpha"]),
    ]

    # Verify r2 has the smallest mass gap among all N>=2 at C0=47/10 (largest alpha: 0.4404 > 0.3169 > 0.0514 > 0.0187)
    assert mp.mpf(r2["alpha"].a) > mp.mpf(u5["alpha"].b)
    assert mp.mpf(u5["alpha"].a) > mp.mpf(r3["alpha"].b)
    assert mp.mpf(r3["alpha"].a) > mp.mpf(r4["alpha"].b)

    out = {
        "paper_id": "ARR-2026-7345H2XSQT84YTFB",
        "ast_audit": ast_res,
        "row_counts": {"table1": len(table1), "table2": len(table2), "table3": len(table3), "total": 24},
        "table1": table1,
        "table2": table2,
        "table3": table3,
        "auxiliary": {
            "gamma_2_47_10": [fmt_lo(r2["gamma_N"]), fmt_hi(r2["gamma_N"])],
            "gamma_3_47_10": [fmt_lo(r3["gamma_N"]), fmt_hi(r3["gamma_N"])],
            "gamma_4_47_10": [fmt_lo(r4["gamma_N"]), fmt_hi(r4["gamma_N"])],
            "gamma_5_47_10": [fmt_lo(u5["gamma_N0"]), fmt_hi(u5["gamma_N0"])],
            "gamma_11_201_50": [fmt_lo(u11["gamma_N0"]), fmt_hi(u11["gamma_N0"])],
            "gamma_20_177_50": [fmt_lo(u20["gamma_N0"]), fmt_hi(u20["gamma_N0"])],
            "gamma_50_317_100": [fmt_lo(u50["gamma_N0"]), fmt_hi(u50["gamma_N0"])],
            "lam1_2": [fmt_lo(r2["lam1_lo"]), fmt_hi(r2["lam1_lo"])],
            "lam1_3": [fmt_lo(r3["lam1_lo"]), fmt_hi(r3["lam1_lo"])],
            "lam1_4": [fmt_lo(r4["lam1_lo"]), fmt_hi(r4["lam1_lo"])],
            "m_phys_5": [fmt_lo(u5["m_phys"]), fmt_hi(u5["m_phys"])],
            "m_phys_11": [fmt_lo(u11["m_phys"]), fmt_hi(u11["m_phys"])],
            "m_phys_20": [fmt_lo(u20["m_phys"]), fmt_hi(u20["m_phys"])],
            "m_phys_50": [fmt_lo(u50["m_phys"]), fmt_hi(u50["m_phys"])],
            "B0F_DK_98": [fmt_lo(B0F_98), fmt_hi(B0F_98)],
            "B0F_DK_99": [fmt_lo(B0F_99), fmt_hi(B0F_99)],
            "c_gap_50": [fmt_lo(u50["c_gap"]), fmt_hi(u50["c_gap"])],
        },
    }
    payload = json.dumps(out, indent=2, sort_keys=False)
    out_path = this_file.parent / "certified_ym177.json"
    out_path.write_text(payload + "\n", encoding="utf-8")
    sha16 = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"YM177_CERTIFIED_24_ROWS_OK AST={ast_res} SHA16={sha16}")
    for tname in ("table1", "table2", "table3"):
        print(f"=== {tname.upper()} ===")
        for row in out[tname]:
            print(f"  {row['symbol']:30s} | [{row['lo']}, {row['hi']}] | {row['label']}")


if __name__ == "__main__":
    main()
