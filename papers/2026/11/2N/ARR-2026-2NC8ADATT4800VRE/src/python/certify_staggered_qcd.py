#!/usr/bin/env python3
"""
certify_staggered_qcd.py — 140-digit zero-quadrature interval-arithmetic certifier
for YM-26 (ARR-2026-2NC8ADATT4800VRE):
  Exact All-Mass, All-Coupling Free-Energy, Chiral-Condensate, and Bakry-Emery
  Veneziano Large-N Bounds for d-Dimensional SU(N) Lattice QCD with Dynamical
  Staggered (Kogut-Susskind) Fermions.

Zero black-box special functions, zero numerical quadrature, zero 64-bit IEEE-754
intermediate rounding in any certified bound. Direct mp.floor / mp.ceil outward
integers at scale 10^12 for zero-axiom Lean 4.36.0 verification.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140
SCALE = 10**12
SCALE_MP = mp.mpf(SCALE)


# ---------------------------------------------------------------------------
# Pure zero-quadrature 140-digit interval primitives
# ---------------------------------------------------------------------------

def iv_exp(x: mp.iv.mpf) -> mp.iv.mpf:
    return mp.iv.exp(x)


def iv_ln(x: mp.iv.mpf) -> mp.iv.mpf:
    if x.a <= 0:
        raise ValueError(f"iv_ln domain error: [{x.a}, {x.b}]")
    return mp.iv.log(x)


def iv_sqrt(x: mp.iv.mpf) -> mp.iv.mpf:
    if x.a < 0:
        raise ValueError(f"iv_sqrt domain error: [{x.a}, {x.b}]")
    return mp.iv.sqrt(x)


def iv_bessel_i(nu: int, x: mp.iv.mpf) -> mp.iv.mpf:
    """Exact Maclaurin series + geometric tail enclosure for I_nu(x), nu >= 0, x >= 0."""
    n = abs(nu)
    if x.b == 0:
        return mp.iv.mpf(1) if n == 0 else mp.iv.mpf(0)
    hx = x / mp.iv.mpf(2)
    hx2 = hx * hx
    # Starting term: (x/2)^n / n!
    fact_n = mp.mpf(1)
    for k in range(2, n + 1):
        fact_n *= k
    term = (hx ** n) / mp.iv.mpf(fact_n)
    total = term
    x_hi = mp.mpf(x.b)
    k = 0
    while True:
        k += 1
        term = term * hx2 / mp.iv.mpf(k * (k + n))
        total = total + term
        ratio = (x_hi * x_hi) / (mp.mpf(4) * mp.mpf((k + 1) * (k + 1 + n)))
        if ratio < mp.mpf("0.5") and mp.mpf(term.b) < mp.mpf("1e-132"):
            tail = mp.mpf(term.b) * ratio / (mp.mpf(1) - ratio)
            return mp.iv.mpf([mp.mpf(total.a), mp.mpf(total.b) + tail])


def iv_det(mat: list[list[mp.iv.mpf]]) -> mp.iv.mpf:
    """Exact Laplace/Leibniz determinant for small N <= 4 in mpmath.iv."""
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
        acc = mp.iv.mpf(0)
        for col in range(4):
            sub = [[mat[r][c] for c in range(4) if c != col] for r in range(1, 4)]
            s = mat[0][col] * iv_det(sub)
            acc = acc + s if col % 2 == 0 else acc - s
        return acc
    raise ValueError(f"Unsupported N={n}")


def iv_sun_c0_u1(N: int, alpha: mp.iv.mpf, need_u1: bool = True) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """
    Exact 140-digit Bars-Green single-link integral:
      c_0(SU(N), alpha) = int_{SU(N)} exp((alpha/N) Re Tr U) dU
      u_1(SU(N), alpha) = d/d(alpha) ln c_0(SU(N), alpha)
    Zero black-box special functions, zero quadrature.
    """
    if alpha.b == 0:
        return mp.iv.mpf(1), mp.iv.mpf(0)
    if N == 2:
        i1 = iv_bessel_i(1, alpha)
        c0 = mp.iv.mpf(2) * i1 / alpha
        if not need_u1:
            return c0, mp.iv.mpf(0)
        i2 = iv_bessel_i(2, alpha)
        return c0, i2 / i1

    x = alpha / mp.iv.mpf(N)
    x_hi = mp.mpf(x.b)
    q_max = max(14, int(math.ceil(float(x_hi) * 2.2)) + 20)
    # Increase q_max until Hadamard tail < 1e-120
    while True:
        m0 = q_max + 1 - (N - 1)
        if m0 >= 1:
            i_m0 = mp.mpf(iv_bessel_i(m0, mp.iv.mpf(x_hi)).b)
            i_m1 = mp.mpf(iv_bessel_i(m0 + 1, mp.iv.mpf(x_hi)).b)
            ratio = (i_m1 / i_m0) ** N if i_m0 > 0 else mp.mpf(0)
            if ratio < mp.mpf("0.5"):
                n_had = mp.mpf(N) ** (mp.mpf(N) / mp.mpf(2))
                tail_est = mp.mpf(2) * n_had * (i_m0 ** N) / (mp.mpf(1) - ratio)
                if tail_est < mp.mpf("1e-118"):
                    break
        q_max += 6

    max_idx = q_max + N + 2
    I_tbl = [iv_bessel_i(k, x) for k in range(max_idx + 1)]

    def getI(k: int) -> mp.iv.mpf:
        return I_tbl[abs(k)]

    def det_q(q: int) -> mp.iv.mpf:
        M = [[getI(j - k + q) for k in range(N)] for j in range(N)]
        return iv_det(M)

    def ddet_q_dx(q: int) -> mp.iv.mpf:
        acc = mp.iv.mpf(0)
        for row in range(N):
            M = [
                [
                    (getI(j - k + q - 1) + getI(j - k + q + 1)) / mp.iv.mpf(2)
                    if j == row
                    else getI(j - k + q)
                    for k in range(N)
                ]
                for j in range(N)
            ]
            acc = acc + iv_det(M)
        return acc

    c0_sum = det_q(0)
    dc0_sum = ddet_q_dx(0) if need_u1 else mp.iv.mpf(0)
    for q in range(1, q_max + 1):
        c0_sum = c0_sum + mp.iv.mpf(2) * det_q(q)
        if need_u1:
            dc0_sum = dc0_sum + mp.iv.mpf(2) * ddet_q_dx(q)

    # Rigorous Hadamard tail for |q| >= q_max + 1
    m0 = q_max + 1 - (N - 1)
    i_m0 = mp.mpf(iv_bessel_i(m0, mp.iv.mpf(x_hi)).b)
    i_m1 = mp.mpf(iv_bessel_i(m0 + 1, mp.iv.mpf(x_hi)).b)
    ratio = (i_m1 / i_m0) ** N
    assert ratio < mp.mpf("0.5")
    n_had = mp.mpf(N) ** (mp.mpf(N) / mp.mpf(2))
    geom = mp.mpf(1) / (mp.mpf(1) - ratio)
    tail_c0 = mp.mpf(2) * n_had * (i_m0 ** N) * geom
    c0 = mp.iv.mpf([mp.mpf(c0_sum.a) - tail_c0, mp.mpf(c0_sum.b) + tail_c0])
    if not need_u1:
        return c0, mp.iv.mpf(0)
    # For derivative, each row has I'_k = (I_{k-1}+I_{k+1})/2 <= I_{|k|-1} -> bound via m0 - 1
    i_dm0 = mp.mpf(iv_bessel_i(max(0, m0 - 1), mp.iv.mpf(x_hi)).b)
    tail_dc0 = mp.mpf(2) * mp.mpf(N) * n_had * (i_dm0 ** N) * geom
    dc0_dx = mp.iv.mpf([mp.mpf(dc0_sum.a) - tail_dc0, mp.mpf(dc0_sum.b) + tail_dc0])
    u1 = dc0_dx / (mp.iv.mpf(N) * c0)
    return c0, u1


def ym_site_free_energy_enclosure(d: int, N: int, beta: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf, mp.mpf]:
    """
    Exact thermodynamic-limit per-site pure-YM free-energy enclosure:
      f_lo <= f_YM^{site}(d, N, beta) <= f_hi.
    Returns (f_lo_iv, f_hi_iv, alpha_witness_used).
    """
    if d == 2:
        c0, _ = iv_sun_c0_u1(N, beta, need_u1=False)
        ln_c0 = iv_ln(c0)
        return ln_c0, ln_c0, mp.mpf(beta.mid)

    c0_ub, _ = iv_sun_c0_u1(N, mp.iv.mpf(d) / mp.iv.mpf(2) * beta, need_u1=False)
    f_hi = mp.iv.mpf(d - 1) * iv_ln(c0_ub)

    b_mid = mp.mpf(beta.mid)
    if b_mid == 0:
        return mp.iv.mpf(0), mp.iv.mpf(0), mp.mpf(0)

    def eval_gb_float(a_val: mp.mpf) -> mp.mpf:
        """Fast 64-bit heuristic ONLY to locate a clean rational witness alpha (certified below at 140-digit mp.iv)."""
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
            iv_vals = ive(ks, xf)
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

    candidates = [mp.mpf(0)]
    for mult in [0.1, 0.25, 0.5, 0.8, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0]:
        candidates.append(b_mid * mp.mpf(mult))
    for fixed_a in [0.05, 0.1, 0.2, 0.4, 0.8, 1.5, 3.0]:
        candidates.append(mp.mpf(fixed_a))
    best_a = mp.mpf(0)
    best_v = mp.mpf("-1e99")
    for a_c in candidates:
        v = eval_gb_float(a_c)
        if v > best_v:
            best_v = v
            best_a = a_c
    if best_a > 0:
        lo_a = best_a * mp.mpf("0.5")
        hi_a = best_a * mp.mpf("1.6")
        phi_g = (mp.sqrt(5) - 1) / 2
        for _ in range(36):
            c1 = hi_a - phi_g * (hi_a - lo_a)
            c2 = lo_a + phi_g * (hi_a - lo_a)
            if eval_gb_float(c1) < eval_gb_float(c2):
                lo_a = c1
            else:
                hi_a = c2
        best_a = (lo_a + hi_a) / 2
        if eval_gb_float(best_a) <= 0:
            best_a = mp.mpf(0)

    # Snap witness to clean 4-decimal rational and certify strictly at 140-digit mp.iv!
    alpha_int = int(round(float(best_a) * 10000))
    alpha_iv = mp.iv.mpf(alpha_int) / mp.iv.mpf(10000)
    if alpha_int == 0:
        f_lo = mp.iv.mpf(0)
    else:
        c0_a, u1_a = iv_sun_c0_u1(N, alpha_iv, need_u1=True)
        comb = (d - 1) * (d - 2) // 2
        f_lo = (
            mp.iv.mpf(d - 1) * beta * (u1_a ** 2)
            + mp.iv.mpf(comb) * beta * (u1_a ** 4)
            + mp.iv.mpf(d - 1) * (iv_ln(c0_a) - alpha_iv * u1_a)
        )
        if f_lo.a < 0:
            alpha_int = 0
            f_lo = mp.iv.mpf(0)
    return f_lo, f_hi, mp.mpf(alpha_int) / mp.mpf(10000)


# ---------------------------------------------------------------------------
# Staggered QCD Hermite quadratic spectral coefficients (ALL m0 > 0)
# ---------------------------------------------------------------------------

def iv_hermite_c_minus_abs(d: int, m0: mp.iv.mpf) -> mp.iv.mpf:
    """
    |c_-(d, m0)| > 0 for Hermite lower quadratic on g(t) = 1/2 ln(m0^2 + t) at nodes (0, d/2, d/2):
      c_- = [g(0) - g(d/2) + g'(d/2) (d/2)] / (d/2)^2 < 0
      |c_-| = [1/2 ln(1 + d/(2 m0^2)) - d / (4 (m0^2 + d/2))] / (d/2)^2 > 0.
    """
    m2 = m0 * m0
    hd = mp.iv.mpf(d) / mp.iv.mpf(2)
    num = mp.iv.mpf(1) / mp.iv.mpf(2) * iv_ln(mp.iv.mpf(1) + hd / m2) - hd / (mp.iv.mpf(2) * (m2 + hd))
    return num / (hd * hd)


def iv_hermite_c_plus_abs(d: int, m0: mp.iv.mpf) -> mp.iv.mpf:
    """
    |c_+(d, m0)| > 0 for Hermite upper quadratic on g(t) = 1/2 ln(m0^2 + t) at nodes (d/2, d/2, d^2):
      c_+ = [g(d^2) - g(d/2) - g'(d/2)(d^2 - d/2)] / (d^2 - d/2)^2 < 0
      |c_+| = [(d^2 - d/2)/(2(m0^2 + d/2)) - 1/2 ln((m0^2 + d^2)/(m0^2 + d/2))] / (d^2 - d/2)^2 > 0.
    """
    m2 = m0 * m0
    hd = mp.iv.mpf(d) / mp.iv.mpf(2)
    d2 = mp.iv.mpf(d * d)
    span = d2 - hd
    num = span / (mp.iv.mpf(2) * (m2 + hd)) - mp.iv.mpf(1) / mp.iv.mpf(2) * iv_ln((m2 + d2) / (m2 + hd))
    return num / (span * span)


def iv_staggered_fe_enclosure(
    d: int, N: int, beta: mp.iv.mpf, Nstag: mp.iv.mpf, m0: mp.iv.mpf
) -> tuple[mp.iv.mpf, mp.iv.mpf, mp.iv.mpf, mp.iv.mpf, mp.mpf]:
    """
    Theorem 2.2: Exact all-mass (m0 > 0), all-coupling (beta >= 0) per-site free-energy enclosure:
      f_lo <= f_KS(d, N, beta, Nstag, m0) <= f_hi
    Returns (f_lo, f_hi, db_lo, db_hi, alpha_lo_witness).
    """
    m2 = m0 * m0
    hd = mp.iv.mpf(d) / mp.iv.mpf(2)
    var_const = mp.iv.mpf(d * (2 * d - 1)) / mp.iv.mpf(8)
    g_mid = mp.iv.mpf(1) / mp.iv.mpf(2) * iv_ln(m2 + hd)

    c_lo_abs = iv_hermite_c_minus_abs(d, m0)
    c_hi_abs = iv_hermite_c_plus_abs(d, m0)

    db_lo = Nstag * mp.iv.mpf(N) * c_lo_abs / mp.iv.mpf(2)
    db_hi = Nstag * mp.iv.mpf(N) * c_hi_abs / mp.iv.mpf(2)

    beta_eff_lo = beta + db_lo
    beta_eff_hi = beta + db_hi

    f_ym_lo, _, alpha_lo = ym_site_free_energy_enclosure(d, N, beta_eff_lo)
    _, f_ym_hi, _ = ym_site_free_energy_enclosure(d, N, beta_eff_hi)

    const_lo = Nstag * mp.iv.mpf(N) * (g_mid - c_lo_abs * var_const)
    const_hi = Nstag * mp.iv.mpf(N) * (g_mid - c_hi_abs * var_const)

    f_lo = const_lo + f_ym_lo
    f_hi = const_hi + f_ym_hi
    return f_lo, f_hi, db_lo, db_hi, alpha_lo


def iv_h_ks_branches(d: int, Nstag: mp.iv.mpf, m0: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf, mp.iv.mpf, str]:
    """
    Theorem 4.1: Exact all-mass dual-branch staggered fermion Hessian bound:
      H_raw = Nstag * (mu_1(d, m0) + 1/(2 m0^2)),
        where mu_1(d, m0) = d/(m0^2 + d^2) if m0 >= d else 1/(2 m0).
      H_sub = Nstag * (d^3/(m0^2 (m0^2 + d^2)) + d^2/(m0^3 sqrt(m0^2 + d^2)) + d^2/(2 m0^2 (m0^2 + d^2))).
    Returns (H_raw, H_sub, H_best, winning_branch).
    """
    m2 = m0 * m0
    d_iv = mp.iv.mpf(d)
    d2 = d_iv * d_iv
    d3 = d2 * d_iv
    if m0.a >= d:
        mu1 = d_iv / (m2 + d2)
    elif m0.b <= d:
        mu1 = mp.iv.mpf(1) / (mp.iv.mpf(2) * m0)
    else:
        mu1 = mp.iv.mpf(1) / (mp.iv.mpf(2) * m0)
    h_raw = Nstag * (mu1 + mp.iv.mpf(1) / (mp.iv.mpf(2) * m2))
    h_sub = Nstag * (
        d3 / (m2 * (m2 + d2))
        + d2 / (m0 * m2 * iv_sqrt(m2 + d2))
        + d2 / (mp.iv.mpf(2) * m2 * (m2 + d2))
    )
    if h_sub.b < h_raw.b:
        return h_raw, h_sub, h_sub, "sub"
    return h_raw, h_sub, h_raw, "raw"


# ---------------------------------------------------------------------------
# Outward rounding helpers (zero IEEE-754 intermediate rounding)
# ---------------------------------------------------------------------------

def floor_1e12(x: mp.mpf) -> int:
    return int(mp.floor(mp.mpf(x) * SCALE_MP))


def ceil_1e12(x: mp.mpf) -> int:
    return int(mp.ceil(mp.mpf(x) * SCALE_MP))


def fmt_floor_6(val_1e12: int) -> str:
    """Outward downward rounding from exact 10^12 integer to 6 decimal places."""
    q = val_1e12 // 10**6
    if q < 0:
        aq = -q
        return f"-{aq // 10**6}.{aq % 10**6:06d}"
    return f"{q // 10**6}.{q % 10**6:06d}"


def fmt_ceil_6(val_1e12: int) -> str:
    """Outward upward rounding from exact 10^12 integer to 6 decimal places."""
    q = -((-val_1e12) // 10**6)
    if q < 0:
        aq = -q
        return f"-{aq // 10**6}.{aq % 10**6:06d}"
    return f"{q // 10**6}.{q % 10**6:06d}"


# ---------------------------------------------------------------------------
# Main certification routine (24 benchmarks across Tables 1-3)
# ---------------------------------------------------------------------------

def main() -> None:
    out_dir = Path(__file__).resolve().parents[2] / "certificates"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Table 1: 8 All-Mass, All-Coupling Free-Energy Enclosures (light m0 < d AND heavy m0 > d!)
    # (d, N, beta_num, beta_den, beta_str, Nstag, m0_num, m0_den, m0_str)
    t1_specs = [
        (2, 2, 1, 1, "1",   1, 1, 2, "0.5"),   # 2D SU(2) light m0=0.5 < d=2
        (2, 2, 10, 1, "10", 1, 1, 1, "1"),     # 2D SU(2) light m0=1 < d=2
        (2, 3, 4, 1, "4",   1, 1, 1, "1"),     # 2D SU(3) light m0=1 < d=2
        (2, 3, 12, 1, "12", 2, 3, 1, "3"),     # 2D SU(3) heavy m0=3 > d=2
        (4, 2, 2, 1, "2",   1, 1, 1, "1"),     # 4D SU(2) light m0=1 < d=4
        (4, 3, 6, 1, "6",   1, 2, 1, "2"),     # 4D SU(3) light m0=2 < d=4
        (4, 3, 20, 1, "20", 2, 2, 1, "2"),     # 4D SU(3) light m0=2 < d=4
        (4, 4, 32, 1, "32", 1, 5, 1, "5"),     # 4D SU(4) heavy m0=5 > d=4
    ]
    table1 = []
    for idx, (d, N, bn, bd, bstr, nst, mn, md, mstr) in enumerate(t1_specs, 1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        Nstag = mp.iv.mpf(nst)
        m0 = mp.iv.mpf(mn) / mp.iv.mpf(md)
        f_lo, f_hi, db_lo, db_hi, a_lo = iv_staggered_fe_enclosure(d, N, beta, Nstag, m0)
        assert f_lo.a < f_hi.b, f"T1 Row {idx}: inverted interval!"
        f_lo_i = floor_1e12(f_lo.a)
        f_hi_i = ceil_1e12(f_hi.b)
        gap_i = f_hi_i - f_lo_i
        db_lo_i = floor_1e12(db_lo.a)
        db_hi_i = ceil_1e12(db_hi.b)
        table1.append({
            "row": idx, "d": d, "N": N,
            "beta_num": bn, "beta_den": bd, "beta_str": bstr,
            "Nstag": nst, "m0_num": mn, "m0_den": md, "m0_str": mstr,
            "alpha_lo_used": f"{float(a_lo):.4f}",
            "db_lo_1e12": db_lo_i, "db_hi_1e12": db_hi_i,
            "db_lo_disp": fmt_floor_6(db_lo_i), "db_hi_disp": fmt_ceil_6(db_hi_i),
            "f_lo_1e12": f_lo_i, "f_hi_1e12": f_hi_i, "gap_1e12": gap_i,
            "f_lo_disp": fmt_floor_6(f_lo_i), "f_hi_disp": fmt_ceil_6(f_hi_i),
            "gap_disp": fmt_ceil_6(gap_i),
        })
        print(f"T1 R{idx}: {d}D SU({N}) b={bstr} Nst={nst} m0={mstr} -> "
              f"[{fmt_floor_6(f_lo_i)}, {fmt_ceil_6(f_hi_i)}] gap={fmt_ceil_6(gap_i)} a={float(a_lo):.4f}")

    # Table 2: 8 All-Mass Dynamical Plaquette & Staggered Chiral Condensate Enclosures
    # (d, N, beta_num, beta_den, beta_str, Nstag, m0_num, m0_den, m0_str, delta_num, delta_den, delta_str)
    t2_specs = [
        (2, 2, 2, 1, "2",   1, 1, 1, "1",   1, 1, "1"),    # 2D SU(2) light m0=1 < d=2
        (2, 2, 10, 1, "10", 1, 3, 2, "1.5", 1, 1, "1"),    # 2D SU(2) light m0=1.5 < d=2
        (2, 3, 4, 1, "4",   1, 3, 2, "1.5", 1, 1, "1"),    # 2D SU(3) light m0=1.5 < d=2
        (2, 3, 15, 1, "15", 2, 5, 2, "2.5", 1, 2, "0.5"),  # 2D SU(3) heavy m0=2.5 > d=2
        (4, 2, 10, 1, "10", 1, 2, 1, "2",   3, 1, "3"),    # 4D SU(2) light m0=2 < d=4
        (4, 3, 18, 1, "18", 1, 2, 1, "2",   5, 1, "5"),    # 4D SU(3) light m0=2 < d=4
        (4, 3, 24, 1, "24", 2, 3, 1, "3",   6, 1, "6"),    # 4D SU(3) light m0=3 < d=4
        (4, 4, 24, 1, "24", 1, 5, 1, "5",   6, 1, "6"),    # 4D SU(4) heavy m0=5 > d=4
    ]
    table2 = []
    for idx, (d, N, bn, bd, bstr, nst, mn, md, mstr, dn, dd, dstr) in enumerate(t2_specs, 1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        delta = mp.iv.mpf(dn) / mp.iv.mpf(dd)
        Nstag = mp.iv.mpf(nst)
        m0 = mp.iv.mpf(mn) / mp.iv.mpf(md)
        comb = mp.iv.mpf(d * (d - 1) // 2)

        f_lo_b, f_hi_b, _, _, a_b = iv_staggered_fe_enclosure(d, N, beta, Nstag, m0)
        _, f_hi_bm, _, _, _ = iv_staggered_fe_enclosure(d, N, beta - delta, Nstag, m0)
        _, f_hi_bp, _, _, _ = iv_staggered_fe_enclosure(d, N, beta + delta, Nstag, m0)

        p_lo_raw = (f_lo_b - f_hi_bm) / (comb * delta)
        p_hi_raw = (f_hi_bp - f_lo_b) / (comb * delta)
        p_lo_val = max(mp.mpf(-1), mp.mpf(p_lo_raw.a))
        p_hi_val = min(mp.mpf(1), mp.mpf(p_hi_raw.b))
        assert p_lo_val > 0, f"T2 Row {idx}: P_lo <= 0 ({p_lo_val})!"
        assert p_lo_val <= p_hi_val, f"T2 Row {idx}: P_lo > P_hi!"

        # Theorem 3.1 exact two-line chiral condensate bracket:
        # Sigma_J = m0 / (m0^2 + d/2)
        # gamma_+ = m0 / ((m0^2 + d/2)^2 (m0^2 + d^2))
        # gamma_- = 1  / (m0 (m0^2 + d/2)^2)
        # var_hi = d(2d-1)/8 - 1/2 binom(d,2) P_-
        # var_lo = d(2d-1)/8 - 1/2 binom(d,2) P_+
        # Sigma_- = Sigma_J + gamma_+ * var_lo
        # Sigma_+ = Sigma_J + gamma_- * var_hi
        m2 = m0 * m0
        hd = mp.iv.mpf(d) / mp.iv.mpf(2)
        d2 = mp.iv.mpf(d * d)
        var_const = mp.iv.mpf(d * (2 * d - 1)) / mp.iv.mpf(8)
        sig_j = m0 / (m2 + hd)
        gamma_plus = m0 / (((m2 + hd) ** 2) * (m2 + d2))
        gamma_minus = mp.iv.mpf(1) / (m0 * ((m2 + hd) ** 2))

        var_lo_iv = var_const - comb * mp.iv.mpf(p_hi_val) / mp.iv.mpf(2)
        var_hi_iv = var_const - comb * mp.iv.mpf(p_lo_val) / mp.iv.mpf(2)
        assert var_lo_iv.a > 0, f"T2 Row {idx}: var_lo <= 0!"

        sig_lo_iv = sig_j + gamma_plus * var_lo_iv
        sig_hi_iv = sig_j + gamma_minus * var_hi_iv
        # Also verify secant UB >= sig_hi_iv or check min
        sig_secant_ub = mp.iv.mpf(1) / m0 - hd / (m0 * (m2 + d2))
        assert sig_hi_iv.b < sig_secant_ub.a, f"T2 Row {idx}: Hermite UB did not beat secant!"

        p_lo_i = floor_1e12(p_lo_val)
        p_hi_i = ceil_1e12(p_hi_val)
        sig_j_i = floor_1e12(sig_j.a)
        sig_lo_i = floor_1e12(sig_lo_iv.a)
        sig_hi_i = ceil_1e12(sig_hi_iv.b)
        assert sig_lo_i > sig_j_i, f"T2 Row {idx}: Sigma_- <= Sigma_J!"
        assert sig_lo_i < sig_hi_i

        table2.append({
            "row": idx, "d": d, "N": N,
            "beta_num": bn, "beta_den": bd, "beta_str": bstr,
            "Nstag": nst, "m0_num": mn, "m0_den": md, "m0_str": mstr,
            "delta_num": dn, "delta_den": dd, "delta_str": dstr,
            "alpha_b_used": f"{float(a_b):.4f}",
            "p_lo_1e12": p_lo_i, "p_hi_1e12": p_hi_i,
            "p_lo_disp": fmt_floor_6(p_lo_i), "p_hi_disp": fmt_ceil_6(p_hi_i),
            "sig_j_1e12": sig_j_i, "sig_j_disp": fmt_floor_6(sig_j_i),
            "sig_lo_1e12": sig_lo_i, "sig_hi_1e12": sig_hi_i,
            "sig_lo_disp": fmt_floor_6(sig_lo_i), "sig_hi_disp": fmt_ceil_6(sig_hi_i),
        })
        print(f"T2 R{idx}: {d}D SU({N}) b={bstr} m0={mstr} -> P in [{fmt_floor_6(p_lo_i)}, {fmt_ceil_6(p_hi_i)}] "
              f"SigJ={fmt_floor_6(sig_j_i)} Sig in [{fmt_floor_6(sig_lo_i)}, {fmt_ceil_6(sig_hi_i)}] a={float(a_b):.4f}")

    # Table 3: 8 All-Mass Dual-Branch Bakry-Emery Curvature & Large-N Factorization Certificates
    # Including LIGHT QUARKS (m0 = 1.0, 2.0, 3.0 < d = 4!) in BOTH 't Hooft AND Veneziano limits,
    # PLUS heavy-quark O(1/m0^4) subtracted-branch crossover (m0 = 5.0 > d = 4)!
    t3_specs = [
        ("2D SU(3) light",         2, 3,  1,  4, "1/4",   1,  2, 1, "2"),    # 2D SU(3) m0=2 (at boundary)
        ("4D SU(3) light",         4, 3,  1,  8, "1/8",   1,  2, 1, "2"),    # 4D SU(3) m0=2 < d=4!
        ("4D 't Hooft (N=6)",      4, 6,  3,  8, "3/8",   1,  1, 1, "1"),    # 4D light m0=1 < d=4, gamma=1/96!
        ("4D 't Hooft (N=10)",     4, 10, 25, 24, "25/24", 1, 1, 1, "1"),    # 4D light m0=1 < d=4, gamma=1/96!
        ("4D 't Hooft (N=20)",     4, 20, 25, 6, "25/6",  1,  1, 1, "1"),    # 4D light m0=1 < d=4, gamma=1/96!
        ("4D Veneziano (N=4)",     4, 4,  1,  6, "1/6",   2,  3, 1, "3"),    # 4D light m0=3 < d=4, x_stag=1/2!
        ("4D Veneziano (N=10)",    4, 10, 25, 24, "25/24", 5, 3, 1, "3"),    # 4D light m0=3 < d=4, x_stag=1/2!
        ("4D Veneziano heavy (N=20)", 4, 20, 25, 6, "25/6", 10, 5, 1, "5"),  # 4D heavy m0=5 > d=4 (sub branch!)
    ]
    table3 = []
    for idx, (lbl, d, N, bn, bd, bstr, nst, mn, md, mstr) in enumerate(t3_specs, 1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        Nstag = mp.iv.mpf(nst)
        m0 = mp.iv.mpf(mn) / mp.iv.mpf(md)
        _, _, h_ks, branch = iv_h_ks_branches(d, Nstag, m0)
        ric = mp.iv.mpf(N) / mp.iv.mpf(2)
        h_ym = mp.iv.mpf(8 * (d - 1)) * beta / mp.iv.mpf(N)
        kap = ric - h_ym - h_ks
        assert kap.a > 0, f"T3 Row {idx}: kappa_KS <= 0 ({kap.a})!"
        kap_over_n = kap / mp.iv.mpf(N)
        var_ub = mp.iv.mpf(4) / (kap * mp.iv.mpf(N))

        h_ks_i = ceil_1e12(h_ks.b)
        kap_i = floor_1e12(kap.a)
        kap_n_i = floor_1e12(kap_over_n.a)
        var_i = max(ceil_1e12(var_ub.b), (4 * SCALE * SCALE + kap_i * N - 1) // (kap_i * N))

        table3.append({
            "row": idx, "label": lbl, "d": d, "N": N,
            "beta_num": bn, "beta_den": bd, "beta_str": bstr,
            "Nstag": nst, "m0_num": mn, "m0_den": md, "m0_str": mstr,
            "branch": branch,
            "h_ks_hi_1e12": h_ks_i, "h_ks_disp": fmt_ceil_6(h_ks_i),
            "kap_lo_1e12": kap_i, "kap_disp": fmt_floor_6(kap_i),
            "kap_over_N_1e12": kap_n_i, "kap_over_N_disp": fmt_floor_6(kap_n_i),
            "var_hi_1e12": var_i, "var_disp": fmt_ceil_6(var_i),
        })
        print(f"T3 R{idx}: {lbl:26s} m0={mstr} [{branch}] -> H={fmt_ceil_6(h_ks_i)} "
              f"kap={fmt_floor_6(kap_i)} kap/N={fmt_floor_6(kap_n_i)} Var<={fmt_ceil_6(var_i)}")

    payload = {
        "scale": SCALE,
        "precision_digits": 140,
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }
    out_path = out_dir / "staggered_qcd_certs.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"\nWrote 24 certified benchmarks to {out_path}")


if __name__ == "__main__":
    main()
