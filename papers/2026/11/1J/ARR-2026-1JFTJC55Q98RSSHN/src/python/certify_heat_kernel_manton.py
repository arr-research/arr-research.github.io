"""Certified 140-digit interval arithmetic generator for YM-30:
Exact All-Coupling Non-Perturbative Bounds for SU(2) and SU(N) Lattice Yang-Mills Theory
with Heat-Kernel (Menotti-Onofri) and Manton Geodesic Actions (ARR-2026-1JFTJC55Q98RSSHN).

CRITICAL PRECISION RULE: sets BOTH mp.mp.dps = 140 AND mp.iv.dps = 140.
Zero black-box special functions, zero numerical quadrature, zero IEEE-754 intermediate rounding.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
IV = mp.iv


def iv_rat(num: int, den: int):
    return IV.mpf(num) / IV.mpf(den)


def floor_1e12(x) -> int:
    return int(mp.floor(mp.mpf(x.a) * mp.mpf(SCALE)))


def ceil_1e12(x) -> int:
    return int(mp.ceil(mp.mpf(x.b) * mp.mpf(SCALE)))


def fmt6_lo(n: int) -> str:
    q = n // 10**6
    sign = "-" if q < 0 else ""
    aq = abs(q)
    return f"{sign}{aq // 10**6}.{aq % 10**6:06d}"


def fmt6_hi(n: int) -> str:
    q = -((-n) // 10**6)
    sign = "-" if q < 0 else ""
    aq = abs(q)
    return f"{sign}{aq // 10**6}.{aq % 10**6:06d}"


def iv_sin(x):
    """Exact Maclaurin series + alternating/geometric remainder for sin(x) in 140-digit mpmath.iv."""
    x2 = x * x
    term = x
    tot = term
    x2_hi = mp.mpf(x2.b)
    k = 0
    while True:
        k += 1
        term = -term * x2 / IV.mpf((2 * k) * (2 * k + 1))
        tot = tot + term
        ratio_hi = x2_hi / mp.mpf((2 * k + 2) * (2 * k + 3))
        if ratio_hi < mp.mpf("0.5"):
            rem = max(abs(mp.mpf(term.a)), abs(mp.mpf(term.b))) * ratio_hi / (mp.mpf(1) - ratio_hi)
            if rem < mp.mpf("1e-132"):
                return tot + IV.mpf([-rem, rem])


def iv_cos(x):
    """Exact Maclaurin series + remainder for cos(x) in 140-digit mpmath.iv."""
    x2 = x * x
    term = IV.mpf(1)
    tot = term
    x2_hi = mp.mpf(x2.b)
    k = 0
    while True:
        k += 1
        term = -term * x2 / IV.mpf((2 * k - 1) * (2 * k))
        tot = tot + term
        ratio_hi = x2_hi / mp.mpf((2 * k + 1) * (2 * k + 2))
        if ratio_hi < mp.mpf("0.5"):
            rem = max(abs(mp.mpf(term.a)), abs(mp.mpf(term.b))) * ratio_hi / (mp.mpf(1) - ratio_hi)
            if rem < mp.mpf("1e-132"):
                return tot + IV.mpf([-rem, rem])


def iv_besseli_series(nu: int, x):
    """Exact Maclaurin series + geometric tail for I_nu(x) in 140-digit mpmath.iv."""
    n = abs(nu)
    if mp.mpf(x.b) == 0:
        return IV.mpf(1) if n == 0 else IV.mpf(0)
    xh = x / IV.mpf(2)
    xh2 = xh * xh
    term = (xh ** n) / IV.mpf(math.factorial(n))
    tot = term
    xh2_hi = mp.mpf(xh2.b)
    m = 0
    while True:
        m += 1
        term = term * xh2 / IV.mpf(m * (n + m))
        tot = tot + term
        ratio_hi = xh2_hi / mp.mpf((m + 1) * (n + m + 1))
        if ratio_hi < mp.mpf("0.5"):
            rem = mp.mpf(term.b) * ratio_hi / (mp.mpf(1) - ratio_hi)
            if rem < mp.mpf("1e-132") * max(mp.mpf(1), mp.mpf(tot.a)):
                return tot + IV.mpf([mp.mpf(0), rem])


def iv_K_su2_zero(t_iv):
    """Exact 140-digit enclosure of K_t^{SU(2)}(0) = sum_{m=1}^inf m^2 exp(-t(m^2-1)/4)
    using character series for t >= 1 and Jacobi-Poisson dual series for t < 1, with rigorous tails.
    """
    t_lo = mp.mpf(t_iv.a)
    t_hi = mp.mpf(t_iv.b)
    if t_lo >= mp.mpf("0.5"):
        # Character series: sum_{m=1}^M m^2 exp(-t(m^2-1)/4) + tail
        M = int(math.ceil(math.sqrt(1.0 + 4.0 * 320.0 / float(t_lo)))) + 10
        tot = IV.mpf(0)
        for m in range(1, M + 1):
            tot = tot + IV.mpf(m * m) * IV.exp(-t_iv * IV.mpf(m * m - 1) / IV.mpf(4))
        # Tail for m >= M+1: ratio of (m+1)^2 e^{-t((m+1)^2-1)/4} to m^2 e^{-t(m^2-1)/4} <= ((M+2)/(M+1))^2 e^{-t(2M+3)/4}
        m0 = M + 1
        r = (mp.mpf(m0 + 1) / mp.mpf(m0)) ** 2 * mp.exp(-t_lo * mp.mpf(2 * m0 + 1) / mp.mpf(4))
        assert r < mp.mpf("0.5")
        t0 = mp.mpf(m0 * m0) * mp.exp(-t_lo * mp.mpf(m0 * m0 - 1) / mp.mpf(4))
        rem = t0 / (mp.mpf(1) - r)
        return tot + IV.mpf([mp.mpf(0), rem])
    else:
        # Jacobi-Poisson series: e^{t/4} (2 sqrt(pi) / t^{3/2}) [1 + 2 sum_{n=1}^N (1 - 8 pi^2 n^2 / t) e^{-4 pi^2 n^2 / t}]
        pi_iv = IV.pi
        pi2 = pi_iv * pi_iv
        pref = IV.exp(t_iv / IV.mpf(4)) * (IV.mpf(2) * IV.sqrt(pi_iv)) / (t_iv * IV.sqrt(t_iv))
        N = max(10, int(math.ceil(math.sqrt(320.0 * float(t_hi) / (4.0 * math.pi**2)))) + 5)
        s = IV.mpf(1)
        for n in range(1, N + 1):
            u2 = IV.mpf(4 * n * n) * pi2
            s = s + IV.mpf(2) * (IV.mpf(1) - IV.mpf(2) * u2 / t_iv) * IV.exp(-u2 / t_iv)
        # Tail bound for n >= N+1: each |term| <= 2 * (8 pi^2 n^2 / t_lo) e^{-4 pi^2 n^2 / t_hi}
        n0 = N + 1
        pi2_hi = mp.mpf(pi2.b)
        pi2_lo = mp.mpf(pi2.a)
        r = (mp.mpf(n0 + 1) / mp.mpf(n0)) ** 2 * mp.exp(-mp.mpf(4 * (2 * n0 + 1)) * pi2_lo / t_hi)
        assert r < mp.mpf("0.5")
        t0 = mp.mpf(2) * (mp.mpf(8 * n0 * n0) * pi2_hi / t_lo + mp.mpf(1)) * mp.exp(-mp.mpf(4 * n0 * n0) * pi2_lo / t_hi)
        rem = t0 / (mp.mpf(1) - r)
        return pref * (s + IV.mpf([-rem, rem]))


def iv_K_su2_lb_elementary(t_iv):
    """Elementary 1-line lower bound K_t^{lb}(t) = 1 - sum_{m=2}^inf m^2 exp(-t(m^2-1)/4)."""
    t_lo = mp.mpf(t_iv.a)
    M = int(math.ceil(math.sqrt(1.0 + 4.0 * 320.0 / float(t_lo)))) + 10
    s = IV.mpf(0)
    for m in range(2, M + 1):
        s = s + IV.mpf(m * m) * IV.exp(-t_iv * IV.mpf(m * m - 1) / IV.mpf(4))
    m0 = M + 1
    r = (mp.mpf(m0 + 1) / mp.mpf(m0)) ** 2 * mp.exp(-t_lo * mp.mpf(2 * m0 + 1) / mp.mpf(4))
    assert r < mp.mpf("0.5")
    t0 = mp.mpf(m0 * m0) * mp.exp(-t_lo * mp.mpf(m0 * m0 - 1) / mp.mpf(4))
    rem = t0 / (mp.mpf(1) - r)
    return IV.mpf(1) - (s + IV.mpf([mp.mpf(0), rem]))


def iv_A2_su2(t_iv):
    """Exact 140-digit enclosure of A_2(t) = sum_{m=2}^inf [m^2(m^2-1)/6] exp(-t(m^2-1)/4)."""
    t_lo = mp.mpf(t_iv.a)
    M = int(math.ceil(math.sqrt(1.0 + 4.0 * 320.0 / float(t_lo)))) + 10
    s = IV.mpf(0)
    for m in range(2, M + 1):
        coeff = (m * m * (m * m - 1)) // 6
        s = s + IV.mpf(coeff) * IV.exp(-t_iv * IV.mpf(m * m - 1) / IV.mpf(4))
    m0 = M + 1
    r = (mp.mpf(m0 + 1) / mp.mpf(m0)) ** 4 * mp.exp(-t_lo * mp.mpf(2 * m0 + 1) / mp.mpf(4))
    assert r < mp.mpf("0.5")
    c0 = (m0 * m0 * (m0 * m0 - 1)) // 6
    t0 = mp.mpf(c0) * mp.exp(-t_lo * mp.mpf(m0 * m0 - 1) / mp.mpf(4))
    rem = t0 / (mp.mpf(1) - r)
    return s + IV.mpf([mp.mpf(0), rem])


def iv_eta_poisson_err(t_iv, delta_iv):
    """Rigorous MVT Jacobi-Poisson relative error eta_t(delta) such that for ALL theta in [0, delta] (0 < delta < pi):
      K_t^{SU(2)}(theta) >= e^{t/4} (2 sqrt(pi)/t^{3/2}) * exp(-theta^2 / t) * (1 - eta_t(delta)).
    """
    pi_iv = IV.pi
    sin_d = iv_sin(delta_iv)
    fac = (IV.mpf(2) * delta_iv) / sin_d

    t_lo = mp.mpf(t_iv.a)
    t_hi = mp.mpf(t_iv.b)
    d_hi = mp.mpf(delta_iv.b)
    pi_lo = mp.mpf(pi_iv.a)
    pi_hi = mp.mpf(pi_iv.b)

    err_hi = mp.mpf(0)
    N = max(8, int(math.ceil((math.sqrt(320.0 * float(t_hi)) + float(d_hi)) / (2.0 * math.pi))) + 4)
    for n in range(1, N + 1):
        # Exponent: ((2 pi n - delta)^2 - delta^2) / t = 4 pi n (pi n - delta) / t
        exp_lo = mp.mpf(4 * n) * pi_lo * (mp.mpf(n) * pi_lo - d_hi) / t_hi
        assert exp_lo > 0
        u_hi = mp.mpf(2 * n) * pi_hi + d_hi
        err_hi += (mp.mpf(1) + mp.mpf(2) * u_hi * u_hi / t_lo) * mp.exp(-exp_lo)
    n0 = N + 1
    u0_hi = mp.mpf(2 * n0) * pi_hi + d_hi
    exp0_lo = mp.mpf(4 * n0) * pi_lo * (mp.mpf(n0) * pi_lo - d_hi) / t_hi
    step_lo = mp.mpf(4) * pi_lo * (mp.mpf(2 * n0 + 1) * pi_lo - d_hi) / t_hi
    r = ((u0_hi + mp.mpf(2) * pi_hi) / u0_hi) ** 2 * mp.exp(-step_lo)
    assert r < mp.mpf("0.5")
    t0 = (mp.mpf(1) + mp.mpf(2) * u0_hi * u0_hi / t_lo) * mp.exp(-exp0_lo)
    err_hi += t0 / (mp.mpf(1) - r)
    return fac * IV.mpf([mp.mpf(0), err_hi])


def iv_manton_su2_c0_c1(beta_iv):
    """Exact zero-quadrature 140-digit enclosures of SU(2) Manton integrals:
      c0^M(beta) = (2/pi) int_0^pi sin^2(th) exp(-beta * th^2 / 2) dth
                 = sum_{j=1}^inf (-1)^{j-1} (2*pi)^{2j} / (2j)! * M_j(beta),
      c1^M(beta) = (2/pi) int_0^pi sin(th) sin(2 th) exp(-beta * th^2 / 2) dth
                 = sum_{j=1}^inf (-1)^{j-1} ((3*pi)^{2j} - pi^{2j}) / (2j)! * M_j(beta),
    where M_j(beta) := int_0^1 u^{2j} exp(-a u^2) du (a = beta * pi^2 / 2) satisfies the
    purely positive backward recurrence M_j = (e^{-a} + 2 a M_{j+1}) / (2j + 1) with ZERO cancellation!
    """
    pi_iv = IV.pi
    pi2 = pi_iv * pi_iv
    a_iv = (beta_iv * pi2) / IV.mpf(2)
    ea_iv = IV.exp(-a_iv)
    a_hi = mp.mpf(a_iv.b)

    # Outer j-series depends only on 3*pi ~ 9.425 (independent of beta!): J = 85 gives tail < 1e-135
    J = 90
    # Choose J_start > J large enough that backward recurrence contracts initial uncertainty [0, 1/(2*J_start+1)] below 1e-135 at j = J
    # Contraction factor per step from k to k-1 is 2*a / (2k - 1); choose J_start so prod_{k=J+1}^{J_start} (2a/(2k-1)) < 1e-140
    J_start = max(J + 120, int(math.ceil(float(a_hi) * 4.5)) + 260)
    M = [None] * (J_start + 1)
    M[J_start] = IV.mpf([mp.mpf(0), mp.mpf(1) / mp.mpf(2 * J_start + 1)])
    for j in range(J_start - 1, 0, -1):
        M[j] = (ea_iv + IV.mpf(2) * a_iv * M[j + 1]) / IV.mpf(2 * j + 1)

    c0_tot = IV.mpf(0)
    c1_tot = IV.mpf(0)
    p1 = IV.mpf(1)  # pi^{2j}
    p2 = IV.mpf(1)  # (2*pi)^{2j}
    p3 = IV.mpf(1)  # (3*pi)^{2j}
    four_pi2 = IV.mpf(4) * pi2
    nine_pi2 = IV.mpf(9) * pi2
    fact_2j = IV.mpf(1)
    for j in range(1, J + 1):
        p1 = p1 * pi2
        p2 = p2 * four_pi2
        p3 = p3 * nine_pi2
        fact_2j = fact_2j * IV.mpf((2 * j - 1) * (2 * j))
        sign = IV.mpf(1) if (j % 2 == 1) else IV.mpf(-1)
        c0_tot = c0_tot + sign * (p2 / fact_2j) * M[j]
        c1_tot = c1_tot + sign * ((p3 - p1) / fact_2j) * M[j]

    # Rigorous tail bound for j >= J+1 (since 0 < M_j <= 1/(2j+1)):
    # |(3*pi)^{2j} / (2j)!| * M_j <= (3*pi)^{2j} / (2j+1)!
    tp_hi = mp.mpf(3) * mp.mpf(pi_iv.b)
    j0 = J + 1
    r = (tp_hi * tp_hi) / mp.mpf((2 * j0 + 2) * (2 * j0 + 3))
    assert r < mp.mpf("0.5")
    t0 = (tp_hi ** (2 * j0)) / mp.mpf(math.factorial(2 * j0 + 1))
    rem = t0 / (mp.mpf(1) - r)
    assert rem < mp.mpf("1e-125")
    return c0_tot + IV.mpf([-rem, rem]), c1_tot + IV.mpf([-rem, rem])


def iv_wilson_su2_c0(beta_iv):
    """Exact 140-digit SU(2) Wilson integral c0^W,0(beta) = e^{-beta} (2/beta) I_1(beta) = e^{-beta} [I_0(beta) - I_2(beta)]."""
    # Recall int_{SU(2)} e^{-beta(1 - cos th)} dU = e^{-beta} (2/pi) int_0^pi sin^2(th) e^{beta cos th} dth = e^{-beta} [I_0(beta) - I_2(beta)]!
    return IV.exp(-beta_iv) * (iv_besseli_series(0, beta_iv) - iv_besseli_series(2, beta_iv))


def main():
    root = Path(__file__).resolve().parents[2]
    cert_dir = root / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)

    # =========================================================================
    # TABLE 1: Exact 2D SU(2) Heat-Kernel vs Manton vs Wilson Thermodynamics & String Tensions (8 rows)
    # Matching weak-coupling normalization: beta_M = beta_W = beta, t = 2 / beta!
    # =========================================================================
    t1_betas = [(1, 2), (1, 1), (2, 1), (3, 1), (4, 1), (6, 1), (8, 1), (12, 1)]
    table1 = []
    for bnum, bden in t1_betas:
        b_iv = iv_rat(bnum, bden)
        t_iv = IV.mpf(2) / b_iv  # t = 2 / beta

        # Exact 2D Heat-Kernel (normalized by K_t(0)): f2d^{HK,0} = -ln K_t(0), sig_{1/2}^{HK} = 3t/4, sig_1^{HK} = 2t (ratio = 8/3 EXACT!)
        k0 = iv_K_su2_zero(t_iv)
        f_hk0 = -IV.log(k0)
        sig_hk = iv_rat(3, 4) * t_iv

        # Exact 2D Manton: f2d^{M,0} = ln c0^M(beta), sig_{1/2}^M = -ln(c1^M / (2 c0^M))
        c0_m, c1_m = iv_manton_su2_c0_c1(b_iv)
        f_m0 = IV.log(c0_m)
        sig_m = -IV.log(c1_m / (IV.mpf(2) * c0_m))

        # Exact 2D Wilson (0-normalized e^{-beta(1-cos th)}) and pi^2/4 Wilson sandwich:
        c0_w = iv_wilson_su2_c0(b_iv)
        f_w0 = IV.log(c0_w)
        c0_w_pi = iv_wilson_su2_c0((IV.pi * IV.pi / IV.mpf(4)) * b_iv)
        f_w0_pi = IV.log(c0_w_pi)

        # Verify exact sandwich f_w0(pi^2/4 beta) <= f_m0(beta) <= f_w0(beta) and tiny width!
        assert mp.mpf(f_w0_pi.b) <= mp.mpf(f_m0.a) and mp.mpf(f_m0.b) <= mp.mpf(f_w0.a)
        assert mp.mpf(f_m0.b) - mp.mpf(f_m0.a) < mp.mpf("1e-90")
        assert mp.mpf(f_hk0.b) - mp.mpf(f_hk0.a) < mp.mpf("1e-120")

        table1.append({
            "beta_num": bnum,
            "beta_den": bden,
            "beta_str": f"{bnum}/{bden}" if bden > 1 else f"{bnum}",
            "t_num": 2 * bden,
            "t_den": bnum,
            "f_w0_pi_lo_1e12": floor_1e12(f_w0_pi),
            "f_m0_lo_1e12": floor_1e12(f_m0),
            "f_m0_hi_1e12": ceil_1e12(f_m0),
            "f_w0_hi_1e12": ceil_1e12(f_w0),
            "f_hk0_lo_1e12": floor_1e12(f_hk0),
            "f_hk0_hi_1e12": ceil_1e12(f_hk0),
            "sig_m_lo_1e12": floor_1e12(sig_m),
            "sig_hk_lo_1e12": floor_1e12(sig_hk),
        })

    # =========================================================================
    # TABLE 2: All-Coupling 3D & 4D SU(2) Heat-Kernel Semigroup Free-Energy Enclosures (8 rows)
    # Unnormalized f_d^{HK}(t) = lim V^{-1} ln int prod_p K_t(U_p) dU >= 0
    # Upper bound (exact semigroup Holder): d=3 -> ln K_{2t}(0); d=4 -> 3 ln K_{2t}(0)
    # Lower bound: max(0, ball restriction with witness eps in (0, pi/4))
    # =========================================================================
    t2_specs = [
        # (d, t_num, t_den, eps_num, eps_den) — Schur-averaged ball Jensen witnesses near exact opt sqrt(5t/(4(d-1)))
        (3, 1, 20, 18, 100),  # t = 1/20 (beta_HK = 40)
        (3, 1, 40, 12, 100),  # t = 1/40 (beta_HK = 80)
        (3, 1, 80, 9, 100),   # t = 1/80 (beta_HK = 160)
        (3, 1, 160, 6, 100),  # t = 1/160 (beta_HK = 320)
        (4, 1, 10, 20, 100),  # t = 1/10 (beta_HK = 20)
        (4, 1, 20, 14, 100),  # t = 1/20 (beta_HK = 40)
        (4, 1, 40, 10, 100),  # t = 1/40 (beta_HK = 80)
        (4, 1, 80, 7, 100),   # t = 1/80 (beta_HK = 160)
    ]
    table2 = []
    for d, tnum, tden, enum, eden in t2_specs:
        t_iv = iv_rat(tnum, tden)
        eps_iv = iv_rat(enum, eden)
        # Upper bound via exact semigroup Holder:
        k2t = iv_K_su2_zero(IV.mpf(2) * t_iv)
        f_ub = IV.log(k2t) if d == 3 else IV.mpf(3) * IV.log(k2t)

        # Schur-averaged geodesic-ball Gibbs variational lower bound on B_eps(I):
        sin_e = iv_sin(eps_iv)
        cos_e = iv_cos(eps_iv)
        vol_ball = (eps_iv - sin_e * cos_e) / IV.pi
        u1 = (IV.mpf(2) * (sin_e ** 3)) / (IV.mpf(3) * (eps_iv - sin_e * cos_e))
        d2 = IV.mpf(2) * eps_iv
        d4 = IV.mpf(4) * eps_iv
        gam2 = (d2 * d2) / (IV.mpf(1) - iv_cos(d2))
        gam4 = (d4 * d4) / (IV.mpf(1) - iv_cos(d4))
        eta2 = iv_eta_poisson_err(t_iv, d2)
        eta4 = iv_eta_poisson_err(t_iv, d4)
        assert mp.mpf(eta2.b) < mp.mpf("0.5") and mp.mpf(eta4.b) < mp.mpf("0.5")
        log_pref = t_iv / IV.mpf(4) + IV.log(IV.mpf(2) * IV.sqrt(IV.pi)) - iv_rat(3, 2) * IV.log(t_iv)
        e_temp = log_pref + IV.log(IV.mpf(1) - eta2) - (gam2 / t_iv) * (IV.mpf(1) - u1 * u1)
        e_spat = log_pref + IV.log(IV.mpf(1) - eta4) - (gam4 / t_iv) * (IV.mpf(1) - (u1 ** 4))
        f_ball = (
            IV.mpf(d - 1) * e_temp
            + iv_rat((d - 1) * (d - 2), 2) * e_spat
            + IV.mpf(d - 1) * IV.log(vol_ball)
        )
        f_lo = f_ball if mp.mpf(f_ball.a) > 0 else IV.mpf(0)
        assert mp.mpf(f_lo.a) > 0 and mp.mpf(f_lo.b) <= mp.mpf(f_ub.a), f"d={d} t={tnum}/{tden} f_ball={f_ball} f_ub={f_ub}"

        # Also compute 0-normalized f_d^{HK,0} = f_d^{HK} - C(d,2) ln K_t(0)
        kt = iv_K_su2_zero(t_iv)
        nplanes = d * (d - 1) // 2
        shift = IV.mpf(nplanes) * IV.log(kt)
        f0_lo = f_lo - shift
        f0_ub = f_ub - shift

        table2.append({
            "d": d,
            "t_num": tnum,
            "t_den": tden,
            "t_str": f"{tnum}/{tden}",
            "eps_num": enum,
            "eps_den": eden,
            "eps_str": f"{enum/eden:.2f}",
            "f_lo_1e12": floor_1e12(f_lo),
            "f_ub_1e12": ceil_1e12(f_ub),
            "f0_lo_1e12": floor_1e12(f0_lo),
            "f0_ub_1e12": ceil_1e12(f0_ub),
        })

    # =========================================================================
    # TABLE 3A: Strong-Coupling Z2 Confinement for Heat-Kernel & Manton SU(2) (4 rows)
    # TABLE 3B: Exact Heat-Kernel SU(2) Bakry-Emery Curvature & Plaquette Variance (4 rows)
    # =========================================================================
    rho3 = iv_rat(55, 100)
    rho4 = iv_rat(39, 100)
    t3_conf_specs = [
        ("HK", 3, 6, 1, rho3),       # t = 6 (beta_HK = 1/3)
        ("HK", 4, 8, 1, rho4),       # t = 8 (beta_HK = 1/4)
        ("Manton", 3, 1, 40, rho3),  # beta = 1/40 = 0.025 -> pi^2/4 * beta = 0.061685 < rho3^4 = 0.0915
        ("Manton", 4, 1, 125, rho4), # beta = 1/125 = 0.008 -> pi^2/4 * beta = 0.019739 < rho4^4 = 0.0231
    ]
    table3_conf = []
    for act, d, pnum, pden, rho_iv in t3_conf_specs:
        rho4_iv = rho_iv ** 4
        if act == "HK":
            t_iv = iv_rat(pnum, pden)
            k0 = iv_K_su2_zero(t_iv)
            klb = iv_K_su2_lb_elementary(t_iv)
            assert mp.mpf(klb.a) > 0
            tau = (k0 - klb) / (k0 + klb)
            param_str = f"t={pnum}"
        else:
            b_iv = iv_rat(pnum, pden)
            arg = (IV.pi * IV.pi / IV.mpf(4)) * b_iv
            ep = IV.exp(arg)
            em = IV.exp(-arg)
            tau = (ep - em) / (ep + em)
            param_str = f"beta={pnum}/{pden}"
        assert mp.mpf(tau.b) < mp.mpf(rho4_iv.a)
        sig_lb = -IV.log(tau / rho4_iv)
        assert mp.mpf(sig_lb.a) > 0
        table3_conf.append({
            "action": act,
            "d": d,
            "param_num": pnum,
            "param_den": pden,
            "param_str": param_str,
            "tau_ub_1e12": ceil_1e12(tau),
            "sig_lo_1e12": floor_1e12(sig_lb),
        })

    t3_be_specs = [
        (2, 5, 1),   # t = 5, d = 2
        (3, 5, 1),   # t = 5, d = 3
        (4, 11, 2),  # t = 5.5, d = 4 (beta_HK = 4/11 = 0.3636, 4.36x deeper than Wilson 1/12!)
        (4, 7, 1),   # t = 7, d = 4
    ]
    table3_be = []
    for d, tnum, tden in t3_be_specs:
        t_iv = iv_rat(tnum, tden)
        klb = iv_K_su2_lb_elementary(t_iv)
        a2 = iv_A2_su2(t_iv)
        hess_iv = IV.mpf(8 * (d - 1)) * a2 / klb
        kap_iv = IV.mpf(1) - hess_iv
        assert mp.mpf(kap_iv.a) > 0
        var_iv = IV.mpf(2) / kap_iv
        klb_lo = floor_1e12(klb)
        a2_ub = ceil_1e12(a2)
        hess_ub = max(ceil_1e12(hess_iv), (8 * (d - 1) * a2_ub * SCALE + klb_lo - 1) // klb_lo)
        kap_lo = min(floor_1e12(kap_iv), SCALE - hess_ub)
        assert kap_lo > 0
        var_ub = max(ceil_1e12(var_iv), (2 * SCALE * SCALE + kap_lo - 1) // kap_lo)
        table3_be.append({
            "d": d,
            "t_num": tnum,
            "t_den": tden,
            "t_str": f"{tnum}/{tden}" if tden > 1 else f"{tnum}",
            "klb_lo_1e12": klb_lo,
            "a2_ub_1e12": a2_ub,
            "hess_ub_1e12": hess_ub,
            "kap_lo_1e12": kap_lo,
            "var_ub_1e12": var_ub,
        })

    payload = {
        "paper_id": "ARR-2026-1JFTJC55Q98RSSHN",
        "precision": {"mp_dps": 140, "iv_dps": 140, "scale": SCALE},
        "table1": table1,
        "table2": table2,
        "table3_conf": table3_conf,
        "table3_be": table3_be,
    }
    (cert_dir / "heat_kernel_manton_certs.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== TABLE 1 (2D SU(2) Wilson-Manton-HK Comparison) ===")
    for r in table1:
        print(
            f"beta={r['beta_str']:>4}  f_W(pi^2/4 b)={fmt6_lo(r['f_w0_pi_lo_1e12'])} <= "
            f"f_M=[{fmt6_lo(r['f_m0_lo_1e12'])}, {fmt6_hi(r['f_m0_hi_1e12'])}] <= f_W={fmt6_hi(r['f_w0_hi_1e12'])}  "
            f"f_HK={fmt6_lo(r['f_hk0_lo_1e12'])}  sig_M={fmt6_lo(r['sig_m_lo_1e12'])}  sig_HK={fmt6_lo(r['sig_hk_lo_1e12'])}"
        )
    print("=== TABLE 2 (3D/4D SU(2) Heat-Kernel Semigroup Enclosures) ===")
    for r in table2:
        print(
            f"d={r['d']} t={r['t_str']:>4} (eps={r['eps_str']})  "
            f"f_HK=[{fmt6_lo(r['f_lo_1e12'])}, {fmt6_hi(r['f_ub_1e12'])}]  "
            f"f_HK0=[{fmt6_lo(r['f0_lo_1e12'])}, {fmt6_hi(r['f0_ub_1e12'])}]"
        )
    print("=== TABLE 3A (Z2 Confinement for HK & Manton) ===")
    for r in table3_conf:
        print(f"{r['action']:>6} d={r['d']} {r['param_str']:>10}  tau_ub={fmt6_hi(r['tau_ub_1e12'])}  sig_lo={fmt6_lo(r['sig_lo_1e12'])}")
    print("=== TABLE 3B (Heat-Kernel SU(2) Bakry-Emery Curvature) ===")
    for r in table3_be:
        print(
            f"d={r['d']} t={r['t_str']:>4}  klb={fmt6_lo(r['klb_lo_1e12'])}  a2={fmt6_hi(r['a2_ub_1e12'])}  "
            f"hess={fmt6_hi(r['hess_ub_1e12'])}  kap={fmt6_lo(r['kap_lo_1e12'])}  var={fmt6_hi(r['var_ub_1e12'])}"
        )
    print("YM30_CERTS_GENERATED_OK")


if __name__ == "__main__":
    main()
