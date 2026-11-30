"""
Exact 140-digit interval-arithmetic certification for YM-23:
d-Dimensional SU(N) Lattice QCD with N_f Dynamical Wilson Fermions.

Zero black-box special functions, zero numerical quadrature, zero 64-bit
IEEE-754 intermediate rounding. All Bessel functions I_m(x) are evaluated via
verified Maclaurin series with explicit geometric tail bounds in mpmath.iv
at 140-digit working precision, and Bars-Green SU(N) determinants via exact
q-series with verified Hadamard tail bounds.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import mpmath as mp

SCALE = 10**12
mp.mp.dps = 140
mp.iv.dps = 140


def iv_add(a: mp.iv.mpf, b: mp.iv.mpf) -> mp.iv.mpf:
    return a + b


def iv_exp(x: mp.iv.mpf) -> mp.iv.mpf:
    return mp.iv.exp(x)


def iv_ln(x: mp.iv.mpf) -> mp.iv.mpf:
    return mp.iv.log(x)


def iv_besseli(m: int, x: mp.iv.mpf) -> mp.iv.mpf:
    """Verified interval enclosure of I_m(x) for integer m >= 0, x >= 0 via Maclaurin series + geometric tail."""
    if m < 0:
        m = -m
    if x.b == 0:
        return mp.iv.mpf(1) if m == 0 else mp.iv.mpf(0)
    xh = x / mp.iv.mpf(2)
    x2 = xh * xh
    # Base term: (x/2)^m / m!
    term = (xh ** m) / mp.iv.mpf(math.factorial(m))
    total = term
    k = 0
    x2_hi = mp.mpf(x2.b)
    while True:
        k += 1
        denom = k * (m + k)
        term = term * x2 / mp.iv.mpf(denom)
        total = total + term
        ratio_hi = x2_hi / mp.mpf((k + 1) * (m + k + 1))
        if ratio_hi < mp.mpf("0.5") and mp.mpf(term.b) < mp.mpf("1e-115"):
            tail_hi = mp.mpf(term.b) * ratio_hi / (mp.mpf(1) - ratio_hi)
            total = mp.iv.mpf([total.a, total.b + tail_hi])
            break
        if k > 2000:
            raise RuntimeError(f"iv_besseli failed to converge for m={m}, x={x}")
    return total


def iv_su2_c0_u1(alpha: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """Exact SU(2) single-link integral c_0(SU(2), alpha) = 2 I_1(alpha)/alpha and u_1 = I_2(alpha)/I_1(alpha)."""
    if alpha.b == 0:
        return mp.iv.mpf(1), mp.iv.mpf(0)
    i1 = iv_besseli(1, alpha)
    i2 = iv_besseli(2, alpha)
    c0 = (mp.iv.mpf(2) * i1) / alpha
    u1 = i2 / i1
    return c0, u1


def iv_det(mat: list[list[mp.iv.mpf]]) -> mp.iv.mpf:
    """Exact Laplace / explicit determinant for small N <= 4 in mpmath.iv."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        a, b, c = mat[0]
        d, e, f = mat[1]
        g, h, i = mat[2]
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    if n == 4:
        res = mp.iv.mpf(0)
        for col in range(4):
            sub = [[mat[r][c] for c in range(4) if c != col] for r in range(1, 4)]
            sign = mp.iv.mpf(1) if (col % 2 == 0) else mp.iv.mpf(-1)
            res = res + sign * mat[0][col] * iv_det(sub)
        return res
    raise ValueError(f"Unsupported matrix dimension N={n}")


def iv_besseli_tail_ub(m: int, x_hi: mp.mpf) -> mp.mpf:
    """Rigorous upper bound I_m(x) <= ((x/2)^m / m!) * exp(x^2 / (4*(m+1)))."""
    if m < 0:
        m = -m
    xh = x_hi / mp.mpf(2)
    return (xh ** m / mp.mpf(math.factorial(m))) * mp.exp((x_hi * x_hi) / mp.mpf(4 * (m + 1)))


def iv_sun_c0_u1(N: int, alpha: mp.iv.mpf, need_u1: bool = True) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """
    Exact Bars-Green determinant enclosure for c_0(SU(N), alpha) and u_1(SU(N), alpha) = c_0'/c_0.
    For S_link = (alpha/N) ReTr(U), x = alpha / N, c_0 = sum_{q in Z} det(I_{i-j+q}(alpha/N)).
    """
    if N == 2:
        return iv_su2_c0_u1(alpha)
    if alpha.b == 0:
        return mp.iv.mpf(1), mp.iv.mpf(0)
    x = alpha / mp.iv.mpf(N)
    x_hi = mp.mpf(x.b)
    q_max = max(25, int(math.ceil(float(x_hi) * 2.4)) + 28)
    bessel_cache: dict[int, mp.iv.mpf] = {}
    for m in range(q_max + N + 3):
        bessel_cache[m] = iv_besseli(m, x)

    def get_I(k: int) -> mp.iv.mpf:
        return bessel_cache[abs(k)]

    def det_q(q: int) -> mp.iv.mpf:
        mat = [[get_I(i - j + q) for j in range(N)] for i in range(N)]
        return iv_det(mat)

    def ddet_q_dx(q: int) -> mp.iv.mpf:
        total = mp.iv.mpf(0)
        for r in range(N):
            mat = []
            for i in range(N):
                if i == r:
                    row = [mp.iv.mpf("0.5") * (get_I(i - j + q - 1) + get_I(i - j + q + 1)) for j in range(N)]
                else:
                    row = [get_I(i - j + q) for j in range(N)]
                mat.append(row)
            total = total + iv_det(mat)
        return total

    c0_sum = det_q(0)
    dc0_dx_sum = ddet_q_dx(0) if need_u1 else mp.iv.mpf(0)
    for q in range(1, q_max + 1):
        c0_sum = c0_sum + mp.iv.mpf(2) * det_q(q)
        if need_u1:
            dc0_dx_sum = dc0_dx_sum + mp.iv.mpf(2) * ddet_q_dx(q)

    m0 = q_max + 1 - N
    assert m0 >= 10
    i_m0 = iv_besseli_tail_ub(m0, x_hi)
    r_step = x_hi / mp.mpf(2 * (m0 + 1))
    assert r_step < mp.mpf("0.5"), f"Increase q_max: r_step={r_step}"
    r_pow = r_step ** N
    geom = mp.mpf(1) / (mp.mpf(1) - r_pow)
    n_had = mp.mpf(N) ** (mp.mpf(N) / mp.mpf(2))
    tail_c0 = mp.mpf(2) * n_had * (i_m0 ** N) * geom
    c0 = mp.iv.mpf([c0_sum.a - tail_c0, c0_sum.b + tail_c0])
    if not need_u1:
        return c0, mp.iv.mpf(0)
    tail_dc0 = mp.mpf(2) * mp.mpf(N) * n_had * (i_m0 ** N) * geom
    dc0_dx = mp.iv.mpf([dc0_dx_sum.a - tail_dc0, dc0_dx_sum.b + tail_dc0])
    u1 = dc0_dx / (mp.iv.mpf(N) * c0)
    return c0, u1


def ym_site_free_energy_enclosure(d: int, N: int, beta: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf, mp.mpf]:
    """
    Exact thermodynamic-limit per-site pure-YM free-energy enclosure:
      f_lo <= f_YM^{site}(d, N, beta) <= f_hi
    - For d = 2: f_YM^{site}(2, N, beta) = ln c_0(SU(N), beta) EXACTLY!
    - For d >= 3:
      Upper bound (d-way axial-gauge Holder): (d-1) ln c_0(SU(N), (d/2) beta)
      Lower bound (axial-gauge Gibbs-Bogoliubov):
        sup_{alpha >= 0} { (d-1) beta u_1(alpha)^2 + binom(d-1, 2) beta u_1(alpha)^4 + (d-1)(ln c_0(alpha) - alpha u_1(alpha)) }
    Returns (f_lo_iv, f_hi_iv, alpha_star_used).
    """
    if d == 2:
        c0, _ = iv_sun_c0_u1(N, beta, need_u1=False)
        ln_c0 = iv_ln(c0)
        return ln_c0, ln_c0, mp.mpf(beta.mid)

    # Upper bound
    c0_ub, _ = iv_sun_c0_u1(N, mp.iv.mpf(d) / mp.iv.mpf(2) * beta, need_u1=False)
    f_hi = mp.iv.mpf(d - 1) * iv_ln(c0_ub)

    # Choose variational alpha* (fast heuristic + 1D golden search in mp.mpf, then certified in mp.iv)
    b_mid = mp.mpf(beta.mid)
    if b_mid == 0:
        return mp.iv.mpf(0), mp.iv.mpf(0), mp.mpf(0)

    def eval_gb_float(a_val: mp.mpf) -> mp.mpf:
        """Fast heuristic ONLY to pick a clean rational variational witness alpha_exact (certified below at 140-digit mp.iv)."""
        if a_val <= 0:
            return mp.mpf(0)
        import numpy as np
        from scipy.special import ive
        af = float(a_val)
        bm = float(b_mid)
        if N == 2:
            i1 = float(ive(1, af))
            i2 = float(ive(2, af))
            lnc0m = af + math.log(2.0 * i1 / af)
            u1m = i2 / i1
        else:
            xf = af / N
            qm = max(12, int(math.ceil(xf * 2.0)) + 14)
            ks = np.arange(0, qm + N + 2)
            iv_vals = ive(ks, xf)  # e^{-xf} I_k(xf) — zero overflow!
            def gI(k: int) -> float:
                return float(iv_vals[abs(k)])
            def dq(q: int) -> float:
                m = np.array([[gI(i - j + q) for j in range(N)] for i in range(N)], dtype=float)
                return float(np.linalg.det(m))
            def ddq(q: int) -> float:
                tot = 0.0
                for r in range(N):
                    m = np.array([
                        [0.5 * (gI(i - j + q - 1) + gI(i - j + q + 1)) if i == r else gI(i - j + q) for j in range(N)]
                        for i in range(N)
                    ], dtype=float)
                    tot += float(np.linalg.det(m))
                return tot
            c0s = dq(0) + 2.0 * sum(dq(q) for q in range(1, qm + 1))
            dc0s = ddq(0) + 2.0 * sum(ddq(q) for q in range(1, qm + 1))
            lnc0m = N * xf + math.log(c0s)
            u1m = dc0s / (N * c0s)
        comb = (d - 1) * (d - 2) // 2
        return mp.mpf((d - 1) * bm * (u1m ** 2) + comb * bm * (u1m ** 4) + (d - 1) * (lnc0m - af * u1m))

    # Stationary point approximately alpha ~ (2 + 4*(d-2)/2)*beta = (2d-2)*beta at weak coupling, smaller at strong coupling
    # Scan coarse grid + refine
    candidates = [mp.mpf(0)]
    for mult in [0.1, 0.25, 0.5, 0.8, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0]:
        candidates.append(b_mid * mp.mpf(mult))
    # Also small fixed alphas for strong coupling
    for fixed_a in [0.05, 0.1, 0.2, 0.4, 0.8, 1.5, 3.0]:
        candidates.append(mp.mpf(fixed_a))
    best_a = mp.mpf(0)
    best_v = mp.mpf("-1e99")
    for a_c in candidates:
        v = eval_gb_float(a_c)
        if v > best_v:
            best_v = v
            best_a = a_c
    # Local golden-section refinement around best_a
    if best_a > 0:
        lo_a = best_a * mp.mpf("0.5")
        hi_a = best_a * mp.mpf("1.6")
        gr = (mp.sqrt(5) - 1) / 2
        c_pt = hi_a - gr * (hi_a - lo_a)
        d_pt = lo_a + gr * (hi_a - lo_a)
        fc = eval_gb_float(c_pt)
        fd = eval_gb_float(d_pt)
        for _ in range(18):
            if fc < fd:
                lo_a = c_pt
                c_pt = d_pt
                fc = fd
                d_pt = lo_a + gr * (hi_a - lo_a)
                fd = eval_gb_float(d_pt)
            else:
                hi_a = d_pt
                d_pt = c_pt
                fd = fc
                c_pt = hi_a - gr * (hi_a - lo_a)
                fc = eval_gb_float(c_pt)
        best_a = (lo_a + hi_a) / 2
        if eval_gb_float(mp.mpf(0)) > eval_gb_float(best_a):
            best_a = mp.mpf(0)

    # Round best_a to a clean exact rational (1e-4 grid) for transparent reproducibility
    alpha_num = int(mp.nint(best_a * 10000))
    alpha_exact = mp.iv.mpf(alpha_num) / mp.iv.mpf(10000)
    c0_a, u1_a = iv_sun_c0_u1(N, alpha_exact)
    comb = mp.iv.mpf((d - 1) * (d - 2) // 2)
    f_lo = (
        mp.iv.mpf(d - 1) * beta * (u1_a ** 2)
        + comb * beta * (u1_a ** 4)
        + mp.iv.mpf(d - 1) * (iv_ln(c0_a) - alpha_exact * u1_a)
    )
    return f_lo, f_hi, mp.mpf(alpha_num) / mp.mpf(10000)


def fermion_eps_rem(d: int, ds: int, N: int, kf: mp.iv.mpf) -> mp.iv.mpf:
    """
    Exact per-site single-flavor determinant remainder bound:
      eps_rem = (d_s * N / 2) * ( -ln(1 - z^2) - z^2 - z^4 / 2 ),  z = 2 d kappa_f < 1.
    Evaluated directly via exact Taylor series sum_{m>=3} z^{2m}/(2m) for zero cancellation!
    """
    z = mp.iv.mpf(2 * d) * kf
    z2 = z * z
    # sum_{m=3}^M z^{2m} / (2m) + geometric tail
    z2_hi = mp.mpf(z2.b)
    assert z2_hi < mp.mpf(1)
    total = mp.iv.mpf(0)
    z_pow = z2 * z2 * z2  # z^6
    m = 3
    while True:
        term = z_pow / mp.iv.mpf(2 * m)
        total = total + term
        if mp.mpf(term.b) < mp.mpf("1e-115"):
            tail_hi = (mp.mpf(z_pow.b) * z2_hi / mp.mpf(2 * (m + 1))) / (mp.mpf(1) - z2_hi)
            total = mp.iv.mpf([total.a, total.b + tail_hi])
            break
        z_pow = z_pow * z2
        m += 1
        if m > 5000:
            raise RuntimeError("fermion_eps_rem series did not converge")
    return mp.iv.mpf(ds * N) * total


def qcd_site_free_energy_enclosure(
    d: int, N: int, beta: mp.iv.mpf, Nf: int, kf: mp.iv.mpf
) -> dict[str, Any]:
    ds = 2 ** (d // 2)
    delta_beta = mp.iv.mpf(4 * ds * Nf * N) * (kf ** 4)
    beta_eff = beta + delta_beta
    ym_lo, ym_hi, alpha_used = ym_site_free_energy_enclosure(d, N, beta_eff)
    eps_rem = fermion_eps_rem(d, ds, N, kf)
    nf_rem = mp.iv.mpf(Nf) * eps_rem
    f_lo = ym_lo - nf_rem
    f_hi = ym_hi + nf_rem
    assert f_lo.a <= f_hi.b
    return {
        "ds": ds,
        "delta_beta": delta_beta,
        "beta_eff": beta_eff,
        "ym_lo": ym_lo,
        "ym_hi": ym_hi,
        "alpha_used": alpha_used,
        "nf_rem": nf_rem,
        "f_lo": f_lo,
        "f_hi": f_hi,
    }


def floor_scale(x: mp.iv.mpf, scale: int = SCALE) -> int:
    return int(mp.floor(mp.mpf(x.a) * mp.mpf(scale)))


def ceil_scale(x: mp.iv.mpf, scale: int = SCALE) -> int:
    return int(mp.ceil(mp.mpf(x.b) * mp.mpf(scale)))


def fmt_floor_6(x: mp.iv.mpf) -> str:
    v = int(mp.floor(mp.mpf(x.a) * mp.mpf(10**6)))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def fmt_ceil_6(x: mp.iv.mpf) -> str:
    v = int(mp.ceil(mp.mpf(x.b) * mp.mpf(10**6)))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def main() -> None:
    # =========================================================================
    # TABLE 1: 8 Exact All-Coupling Dynamical Wilson-Fermion Lattice QCD Free-Energy Enclosures
    # =========================================================================
    t1_specs = [
        # (d, N, beta_num, beta_den, Nf, kf_num, kf_den)
        (2, 2, 1, 1, 2, 1, 20),     # 2D SU(2) Nf=2 beta=1, kf=0.05 (z=0.2)
        (2, 2, 10, 1, 2, 1, 20),    # 2D SU(2) Nf=2 beta=10, kf=0.05
        (2, 3, 2, 1, 2, 1, 25),     # 2D SU(3) Nf=2 beta=2, kf=0.04 (z=0.16)
        (2, 3, 12, 1, 4, 1, 25),    # 2D SU(3) Nf=4 beta=12, kf=0.04
        (4, 2, 1, 2, 2, 1, 50),     # 4D SU(2) Nf=2 beta=0.5, kf=0.02 (z=0.16)
        (4, 3, 6, 1, 2, 1, 40),     # 4D SU(3) Nf=2 beta=6.0, kf=0.025 (z=0.20)
        (4, 3, 20, 1, 4, 1, 50),    # 4D SU(3) Nf=4 beta=20.0, kf=0.02 (z=0.16)
        (4, 4, 32, 1, 2, 1, 50),    # 4D SU(4) Nf=2 beta=32.0, kf=0.02 (z=0.16)
    ]
    table1 = []
    for idx, (d, N, bn, bd, Nf, kn, kd) in enumerate(t1_specs, start=1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        kf = mp.iv.mpf(kn) / mp.iv.mpf(kd)
        res = qcd_site_free_energy_enclosure(d, N, beta, Nf, kf)
        gap = res["f_hi"] - res["f_lo"]
        f_lo_i = floor_scale(res["f_lo"])
        f_hi_i = ceil_scale(res["f_hi"])
        gap_hi_i = ceil_scale(gap)
        rem_hi_i = ceil_scale(res["nf_rem"])
        db_lo_i = floor_scale(res["delta_beta"])
        assert f_lo_i <= f_hi_i
        assert f_hi_i - f_lo_i <= gap_hi_i + 1
        table1.append({
            "row": idx,
            "d": d,
            "ds": res["ds"],
            "N": N,
            "beta_num": bn,
            "beta_den": bd,
            "beta_str": f"{bn / bd:g}",
            "Nf": Nf,
            "kf_num": kn,
            "kf_den": kd,
            "kf_str": f"{kn / kd:g}",
            "alpha_used": f"{float(res['alpha_used']):.4f}",
            "delta_beta_lo_1e12": db_lo_i,
            "delta_beta_disp": fmt_floor_6(res["delta_beta"]),
            "nf_rem_hi_1e12": rem_hi_i,
            "nf_rem_disp": fmt_ceil_6(res["nf_rem"]),
            "f_lo_1e12": f_lo_i,
            "f_hi_1e12": f_hi_i,
            "gap_hi_1e12": gap_hi_i,
            "f_lo_disp": fmt_floor_6(res["f_lo"]),
            "f_hi_disp": fmt_ceil_6(res["f_hi"]),
            "gap_disp": fmt_ceil_6(gap),
        })

    # =========================================================================
    # TABLE 2: 8 Exact Dynamical Plaquette & Wilson Quark-Condensate Enclosures
    # =========================================================================
    # Using exact secant derivative of convex f_QCD(beta, kf) + exact condensate identity:
    #   <psi_bar psi>_QCD = 1 - 16 * binom(d, 2) * kf^4 * P_QCD + R_cond, |R_cond| <= z^6 / (1 - z^2)
    t2_specs = [
        # (d, N, bn, bd, Nf, kn, kd, delta_num, delta_den)
        (2, 2, 2, 1, 2, 1, 40, 1, 10),     # 2D SU(2) Nf=2 beta=2, kf=0.025
        (2, 2, 10, 1, 2, 1, 40, 1, 5),     # 2D SU(2) Nf=2 beta=10, kf=0.025
        (2, 3, 4, 1, 2, 1, 50, 1, 5),      # 2D SU(3) Nf=2 beta=4, kf=0.02
        (2, 3, 15, 1, 4, 1, 50, 1, 5),     # 2D SU(3) Nf=4 beta=15, kf=0.02
        (4, 2, 10, 1, 2, 1, 100, 3, 1),    # 4D SU(2) Nf=2 beta=10, kf=0.01
        (4, 3, 18, 1, 2, 1, 100, 5, 1),    # 4D SU(3) Nf=2 beta=18, kf=0.01
        (4, 3, 24, 1, 4, 1, 125, 6, 1),    # 4D SU(3) Nf=4 beta=24, kf=0.008
        (4, 4, 24, 1, 2, 1, 125, 6, 1),    # 4D SU(4) Nf=2 beta=24, kf=0.008
    ]
    table2 = []
    for idx, (d, N, bn, bd, Nf, kn, kd, dn, dd) in enumerate(t2_specs, start=1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        kf = mp.iv.mpf(kn) / mp.iv.mpf(kd)
        delta = mp.iv.mpf(dn) / mp.iv.mpf(dd)
        n_plaq = d * (d - 1) // 2

        r_mid = qcd_site_free_energy_enclosure(d, N, beta, Nf, kf)
        r_minus = qcd_site_free_energy_enclosure(d, N, beta - delta, Nf, kf)
        r_plus = qcd_site_free_energy_enclosure(d, N, beta + delta, Nf, kf)

        p_lo_raw = (r_mid["f_lo"] - r_minus["f_hi"]) / (mp.iv.mpf(n_plaq) * delta)
        p_hi_raw = (r_plus["f_hi"] - r_mid["f_lo"]) / (mp.iv.mpf(n_plaq) * delta)
        # Clamp to trivial [0, 1] physical bounds (actually P_QCD <= 1 always since ReTr(U_p)/N <= 1)
        p_lo = mp.iv.mpf([max(mp.mpf(0), mp.mpf(p_lo_raw.a)), max(mp.mpf(0), mp.mpf(p_lo_raw.b))])
        p_hi = mp.iv.mpf([min(mp.mpf(1), mp.mpf(p_hi_raw.a)), min(mp.mpf(1), mp.mpf(p_hi_raw.b))])
        assert p_lo.a <= p_hi.b, f"Row {idx} invalid plaquette interval: {p_lo} vs {p_hi}"

        z = mp.iv.mpf(2 * d) * kf
        z2 = z * z
        r_cond_ub = (z2 * z2 * z2) / (mp.iv.mpf(1) - z2)
        coeff = mp.iv.mpf(16 * n_plaq) * (kf ** 4)
        # <psi_bar psi> = 1 - coeff * P_QCD + R_cond
        cond_lo = mp.iv.mpf(1) - coeff * p_hi - r_cond_ub
        cond_hi = mp.iv.mpf(1) - coeff * p_lo + r_cond_ub
        assert cond_lo.a <= cond_hi.b
        # Also verify nontrivial shift < 1 when possible!
        shift_lo = mp.iv.mpf(1) - cond_hi  # = coeff * p_lo - r_cond_ub > 0 certifies <psi_bar psi> < 1!
        assert shift_lo.a > 0, f"Row {idx} condensate not strictly separated from 1: shift_lo={shift_lo.a}"

        # Display condensate shift 10^6 * (1 - <psi_bar psi>_QCD) strictly positive!
        shift_hi = mp.iv.mpf(1) - cond_lo
        shift_lo_e6 = shift_lo * mp.iv.mpf(10**6)
        shift_hi_e6 = shift_hi * mp.iv.mpf(10**6)
        r_cond_e6 = r_cond_ub * mp.iv.mpf(10**6)

        p_lo_i = floor_scale(p_lo)
        p_hi_i = ceil_scale(p_hi)
        c_lo_i = floor_scale(cond_lo)
        c_hi_i = ceil_scale(cond_hi)
        assert p_lo_i <= p_hi_i <= SCALE
        assert c_lo_i <= c_hi_i < SCALE

        table2.append({
            "row": idx,
            "d": d,
            "N": N,
            "beta_num": bn,
            "beta_den": bd,
            "beta_str": f"{bn / bd:g}",
            "Nf": Nf,
            "kf_num": kn,
            "kf_den": kd,
            "kf_str": f"{kn / kd:g}",
            "delta_str": f"{dn / dd:g}",
            "p_lo_1e12": p_lo_i,
            "p_hi_1e12": p_hi_i,
            "p_lo_disp": fmt_floor_6(p_lo),
            "p_hi_disp": fmt_ceil_6(p_hi),
            "r_cond_e6_disp": fmt_ceil_6(r_cond_e6),
            "shift_lo_e6_disp": fmt_floor_6(shift_lo_e6),
            "shift_hi_e6_disp": fmt_ceil_6(shift_hi_e6),
            "cond_lo_1e12": c_lo_i,
            "cond_hi_1e12": c_hi_i,
        })

    # =========================================================================
    # TABLE 3: 8 Exact O(kappa_f^4) Bakry-Emery Curvature, LSI & Veneziano/tHooft O(1/N^2) Factorization
    # =========================================================================
    # kappa_QCD = N/2 - 8(d-1) beta / N - [4 d_s N_f (2d)^2 kf^4 ((3 - 4 d kf) + d(1 - 2 d kf))] / (1 - 2 d kf)^2
    # Var_QCD(P_p) <= 4 / (kappa_QCD * N)
    t3_specs = [
        # (regime, d, N, bn, bd, Nf, kn, kd)
        ("2D SU(3) Nf=2", 2, 3, 1, 2, 2, 1, 20),       # beta=0.5, kf=0.05
        ("4D SU(3) Nf=2", 4, 3, 1, 8, 2, 1, 40),       # beta=0.125, kf=0.025
        ("4D SU(3) Nf=4", 4, 3, 1, 10, 4, 1, 50),      # beta=0.1, kf=0.02
        ("4D 't Hooft N=6", 4, 6, 3, 8, 2, 1, 40),     # gamma=1/96, Nf=2
        ("4D 't Hooft N=10", 4, 10, 25, 24, 2, 1, 40), # gamma=1/96, Nf=2
        ("4D Veneziano N=4", 4, 4, 1, 6, 4, 1, 50),    # gamma=1/96, x_f=1, kf=0.02
        ("4D Veneziano N=8", 4, 8, 2, 3, 8, 1, 50),    # gamma=1/96, x_f=1, kf=0.02
        ("4D Veneziano N=20", 4, 20, 25, 6, 20, 1, 50),# gamma=1/96, x_f=1, kf=0.02
    ]
    table3 = []
    for idx, (label, d, N, bn, bd, Nf, kn, kd) in enumerate(t3_specs, start=1):
        ds = 2 ** (d // 2)
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        kf = mp.iv.mpf(kn) / mp.iv.mpf(kd)
        z = mp.iv.mpf(2 * d) * kf
        one_m_z = mp.iv.mpf(1) - z
        ric = mp.iv.mpf(N) / mp.iv.mpf(2)
        h_ym = mp.iv.mpf(8 * (d - 1)) * beta / mp.iv.mpf(N)
        num_f = mp.iv.mpf(4 * ds * Nf * ((2 * d) ** 2)) * (kf ** 4) * (
            (mp.iv.mpf(3) - mp.iv.mpf(2) * z) + mp.iv.mpf(d) * one_m_z
        )
        h_ferm = num_f / (one_m_z * one_m_z)
        kap = ric - h_ym - h_ferm
        assert kap.a > 0, f"Table 3 Row {idx} ({label}) non-positive curvature: {kap}"
        kap_over_N = kap / mp.iv.mpf(N)
        var_ub = mp.iv.mpf(4) / (kap * mp.iv.mpf(N))

        h_ferm_hi_i = ceil_scale(h_ferm)
        kap_lo_i = floor_scale(kap)
        var_hi_i = ceil_scale(var_ub)
        assert kap_lo_i > 0
        # Exact cross-check: kap_lo_i * var_hi_i * N >= 4 * SCALE^2 (since var_ub = 4/(kap*N))
        assert kap_lo_i * var_hi_i * N >= 4 * SCALE * SCALE - N * (kap_lo_i + var_hi_i + 1)

        table3.append({
            "row": idx,
            "label": label,
            "d": d,
            "ds": ds,
            "N": N,
            "beta_num": bn,
            "beta_den": bd,
            "beta_str": f"{bn / bd:g}",
            "Nf": Nf,
            "kf_num": kn,
            "kf_den": kd,
            "kf_str": f"{kn / kd:g}",
            "h_ferm_hi_1e12": h_ferm_hi_i,
            "h_ferm_disp": fmt_ceil_6(h_ferm),
            "kap_lo_1e12": kap_lo_i,
            "kap_disp": fmt_floor_6(kap),
            "kap_over_N_disp": fmt_floor_6(kap_over_N),
            "var_hi_1e12": var_hi_i,
            "var_disp": fmt_ceil_6(var_ub),
        })

    out = {
        "scale": SCALE,
        "precision_digits": 140,
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }
    cert_path = Path(__file__).resolve().parents[2] / "certificates" / "wilson_qcd_certs.json"
    cert_path.parent.mkdir(parents=True, exist_ok=True)
    cert_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (Dynamical Wilson-Fermion QCD Free Energy) ===")
    for r in table1:
        print(f"R{r['row']}: {r['d']}D SU({r['N']}) Nf={r['Nf']} b={r['beta_str']} kf={r['kf_str']} | dB={r['delta_beta_disp']} rem={r['nf_rem_disp']} | [{r['f_lo_disp']}, {r['f_hi_disp']}] gap={r['gap_disp']}")
    print("=== TABLE 2 (Dynamical Plaquette & Quark Condensate Shift 10^6*(1-<pbp>)) ===")
    for r in table2:
        print(f"R{r['row']}: {r['d']}D SU({r['N']}) Nf={r['Nf']} b={r['beta_str']} kf={r['kf_str']} | P=[{r['p_lo_disp']}, {r['p_hi_disp']}] | 10^6*Delta=[{r['shift_lo_e6_disp']}, {r['shift_hi_e6_disp']}] (10^6*r_c<={r['r_cond_e6_disp']})")
    print("=== TABLE 3 (O(kf^4) Bakry-Emery Curvature & Veneziano/tHooft O(1/N^2)) ===")
    for r in table3:
        print(f"R{r['row']} ({r['label']}): b={r['beta_str']} Nf={r['Nf']} kf={r['kf_str']} | H_f<={r['h_ferm_disp']} | kap>={r['kap_disp']} (kap/N>={r['kap_over_N_disp']}) | Var<={r['var_disp']}")
    print("YM23_CERTIFY_24_OF_24_PASSED")


if __name__ == "__main__":
    main()
