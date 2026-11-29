"""
Exact 140-digit outward-rounded interval certification (ZERO black-box special functions,
ZERO numerical quadrature) for SU(N) Lattice N=1 Super-Yang-Mills (Nf_adj = 1/2 Majorana
gluinos) and Dynamical Adjoint QCD:
  1. Parity-constrained FIFO link-queue Kraft Z2 confinement thresholds & string-tension
     lower bounds for all even N >= 2, independent of kappa_f and Nf_adj.
  2. Exact 4th-order Bhanot-Creutz adjoint plaquette extraction, O((2*d*kappa_f)^6) tail,
     exact d-way Holder + axial-gauge upper bounds & Schur-averaged axial-gauge variational
     lower bounds for SU(2) and SU(3), plus exact gluino condensate enclosures.
  3. Exact adjoint-fermion Bakry-Emery Ricci curvature & N-independent planar curvature
     floor kappa_AdjQCD / N = 1/2 - 8(d-1)gamma - Nf_adj * n_s * h_adj(d, kappa_f) > 0,
     certifying LSI, Herbst master-field concentration, and O(1/N^2) planar factorization.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140 digits!
mp.mp.dps = 140
mp.iv.dps = 140

SCALE_EXP = 12
SCALE_INT = 10 ** SCALE_EXP


def iv_const(val) -> mp.iv.mpf:
    return mp.iv.mpf(val)


def iv_rat(num: int, den: int) -> mp.iv.mpf:
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_abs_hi(x: mp.iv.mpf) -> mp.mpf:
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


def iv_to_scaled_bounds(x: mp.iv.mpf, scale: int = SCALE_INT) -> tuple[int, int]:
    """Direct mp.floor / mp.ceil outward integer projection with ZERO IEEE-754 rounding."""
    s = mp.mpf(scale)
    lo = int(mp.floor(iv_lo(x) * s))
    hi = int(mp.ceil(iv_hi(x) * s))
    assert lo <= hi, f"Interval inversion: {lo} > {hi}"
    return lo, hi


def iv_exp_series(x: mp.iv.mpf) -> mp.iv.mpf:
    """Self-contained interval exp(x) via argument halving + Taylor series + exact tail."""
    k = 0
    y = x
    while iv_abs_hi(y) > mp.mpf("0.25"):
        y = y / iv_const(2)
        k += 1
    N = 120
    s = iv_const(1)
    term = iv_const(1)
    for n in range(1, N + 1):
        term = term * y / iv_const(n)
        s = s + term
    rad = iv_abs_hi(y)
    tail = (rad ** (N + 1)) / mp.factorial(N + 1) * mp.mpf(2)
    s = s + mp.iv.mpf([-tail, tail])
    for _ in range(k):
        s = s * s
    return s


def iv_ln_series(x: mp.iv.mpf) -> mp.iv.mpf:
    """Self-contained interval ln(x) for x > 0 via sqrt-reduction + atanh series."""
    assert iv_lo(x) > 0, f"ln domain error: {x}"
    mid_val = (iv_lo(x) + iv_hi(x)) / 2
    p = int(mp.floor(mp.log(mid_val) / mp.log(2)))
    if p >= 0:
        scale = iv_const(1 << p)
        y = x / scale
    else:
        scale = iv_const(1 << (-p))
        y = x * scale
    r = 0
    while max(abs(iv_lo(y) - 1), abs(iv_hi(y) - 1)) > mp.mpf("0.05"):
        y = mp.iv.sqrt(y)
        r += 1

    def ln_near_one(z: mp.iv.mpf) -> mp.iv.mpf:
        u = (z - iv_const(1)) / (z + iv_const(1))
        u2 = u * u
        M = 110
        acc = iv_const(0)
        pow_u = u
        for m in range(M + 1):
            acc = acc + pow_u / iv_const(2 * m + 1)
            pow_u = pow_u * u2
        umax = iv_abs_hi(u)
        tail = mp.mpf(2) * (umax ** (2 * M + 3)) / (mp.mpf(2 * M + 3) * (1 - umax * umax))
        return iv_const(2) * acc + mp.iv.mpf([-tail, tail])

    ln_y = ln_near_one(y) * iv_const(1 << r)
    if p == 0:
        return ln_y
    t = iv_const(2)
    for _ in range(6):
        t = mp.iv.sqrt(t)
    ln2 = ln_near_one(t) * iv_const(64)
    return ln_y + iv_const(p) * ln2


def iv_tanh_series(x: mp.iv.mpf) -> mp.iv.mpf:
    e2x = iv_exp_series(iv_const(2) * x)
    return (e2x - iv_const(1)) / (e2x + iv_const(1))


def iv_bessel_I(n: int, z: mp.iv.mpf) -> mp.iv.mpf:
    """Self-contained positive-term Taylor series for modified Bessel I_n(z), n >= 0, z >= 0."""
    n = abs(n)
    half_z = z / iv_const(2)
    half_z2 = half_z * half_z
    zmax = iv_abs_hi(z)
    K = max(140, int(4.0 * float(zmax)) + 140)
    term = iv_const(1)
    for j in range(1, n + 1):
        term = term * half_z / iv_const(j)
    acc = term
    for k in range(1, K + 1):
        term = term * half_z2 / (iv_const(k) * iv_const(n + k))
        acc = acc + term
    r_tail = (zmax / 2) ** 2 / (mp.mpf(K + 1) * mp.mpf(n + K + 1))
    assert r_tail < mp.mpf("0.5"), f"Bessel truncation too small: r_tail={r_tail}"
    next_mag = iv_abs_hi(term) * r_tail
    tail = next_mag / (1 - r_tail)
    return acc + mp.iv.mpf([mp.mpf(0), tail])


def iv_c0_su2(beta: mp.iv.mpf) -> mp.iv.mpf:
    """Exact SU(2) single-plaquette partition function c0(beta; 2) = (2/beta) I_1(beta) = sum_{k>=0} (beta/2)^{2k}/(k!(k+1)!)."""
    half_b2 = (beta / iv_const(2)) ** 2
    bmax = iv_abs_hi(beta)
    K = max(140, int(4.0 * float(bmax)) + 140)
    term = iv_const(1)
    acc = term
    for k in range(1, K + 1):
        term = term * half_b2 / (iv_const(k) * iv_const(k + 1))
        acc = acc + term
    r_tail = (bmax / 2) ** 2 / (mp.mpf(K + 1) * mp.mpf(K + 2))
    assert r_tail < mp.mpf("0.5")
    tail = iv_abs_hi(term) * r_tail / (1 - r_tail)
    return acc + mp.iv.mpf([mp.mpf(0), tail])


def iv_c_bc_su2(beta: mp.iv.mpf, beta_a: mp.iv.mpf) -> mp.iv.mpf:
    """
    EXACT SU(2) Bhanot-Creutz single-plaquette partition function with ZERO quadrature & ZERO cancellation.
    Every term in the double series is strictly nonnegative for beta >= 0, beta_A >= 0!
    """
    bmax = iv_abs_hi(beta)
    amax = iv_abs_hi(beta_a)
    M = max(80, int(12.0 * float(amax)) + 80)
    J = max(140, int(4.0 * float(bmax)) + 140)
    b_half2 = (beta / iv_const(2)) ** 2

    total = iv_const(0)
    ba_pow_fac = iv_const(1)
    cat_m = iv_const(1)
    for m in range(M + 1):
        term_j = cat_m
        s_m = term_j
        for j in range(J):
            num = iv_const(2 * (2 * m + 2 * j + 1))
            den = iv_const((m + j + 2) * (2 * j + 2) * (2 * j + 1))
            term_j = term_j * num * b_half2 / den
            s_m = s_m + term_j
        r_j = (bmax * bmax) / (mp.mpf(2 * J + 2) * mp.mpf(2 * J + 1))
        assert r_j < mp.mpf("0.5"), f"SU(2) BC j-tail ratio too large: {r_j}"
        tail_j = iv_abs_hi(term_j) * r_j / (1 - r_j)
        s_m = s_m + mp.iv.mpf([mp.mpf(0), tail_j])

        total = total + ba_pow_fac * s_m
        if m < M:
            ba_pow_fac = ba_pow_fac * beta_a / iv_const(m + 1)
            cat_m = cat_m * iv_const(2 * (2 * m + 1)) / iv_const(m + 2)

    r_m = (mp.mpf(4) * amax) / mp.mpf(M + 2)
    assert r_m < mp.mpf("0.5"), f"SU(2) BC m-tail ratio too large: {r_m}"
    m_tail_base = ((mp.mpf(4) * amax) ** (M + 1)) / mp.factorial(M + 1)
    exp_bmax = iv_hi(iv_exp_series(iv_const(bmax)))
    tail_m = exp_bmax * m_tail_base / (1 - r_m)
    total = total + mp.iv.mpf([mp.mpf(0), tail_m])
    return iv_exp_series(-beta_a) * total


def iv_c0_su3(beta: mp.iv.mpf) -> mp.iv.mpf:
    """EXACT SU(3) single-plaquette partition function via Toeplitz-Bessel determinant."""
    x = beta / iv_const(3)
    xmax = iv_abs_hi(x)
    M = max(45, int(3.0 * float(xmax)) + 45)
    I_vals = [iv_bessel_I(n, x) for n in range(M + 3)]

    def get_I(k: int) -> mp.iv.mpf:
        return I_vals[abs(k)]

    def det3(m: int) -> mp.iv.mpf:
        a00, a01, a02 = get_I(m), get_I(m + 1), get_I(m + 2)
        a10, a11, a12 = get_I(m - 1), get_I(m), get_I(m + 1)
        a20, a21, a22 = get_I(m - 2), get_I(m - 1), get_I(m)
        return (
            a00 * (a11 * a22 - a12 * a21)
            - a01 * (a10 * a22 - a12 * a20)
            + a02 * (a10 * a21 - a11 * a20)
        )

    total = det3(0)
    for m in range(1, M + 1):
        total = total + iv_const(2) * det3(m)

    I0_hi = iv_hi(I_vals[0])
    r_m = ((xmax / 2) ** 3) / (mp.mpf(M) ** 3)
    assert r_m < mp.mpf("0.5"), f"SU(3) det tail ratio too large: {r_m}"
    lead = ((xmax / 2) ** (3 * (M + 1))) / (mp.factorial(M - 1) ** 3)
    tail = mp.mpf(12) * (I0_hi ** 3) * lead / (1 - r_m)
    return total + mp.iv.mpf([-tail, tail])


def iv_u1_su3(alpha: mp.iv.mpf) -> mp.iv.mpf:
    """Exact u_1(alpha) = (1/3) E_{nu_alpha}[Re Tr U] = (d/d(3*alpha)) ln c0(3*alpha; 3)."""
    x = alpha
    xmax = iv_abs_hi(x)
    M = max(45, int(3.0 * float(xmax)) + 45)
    I_vals = [iv_bessel_I(n, x) for n in range(M + 4)]

    def get_I(k: int) -> mp.iv.mpf:
        return I_vals[abs(k)]

    def get_dI(k: int) -> mp.iv.mpf:
        return (get_I(k - 1) + get_I(k + 1)) / iv_const(2)

    def det3_and_deriv(m: int) -> tuple[mp.iv.mpf, mp.iv.mpf]:
        A = [[get_I(c - r + m) for c in range(3)] for r in range(3)]
        dA = [[get_dI(c - r + m) for c in range(3)] for r in range(3)]

        def d3(M3):
            return (
                M3[0][0] * (M3[1][1] * M3[2][2] - M3[1][2] * M3[2][1])
                - M3[0][1] * (M3[1][0] * M3[2][2] - M3[1][2] * M3[2][0])
                + M3[0][2] * (M3[1][0] * M3[2][1] - M3[1][1] * M3[2][0])
            )

        val = d3(A)
        dval = (
            d3([dA[0], A[1], A[2]])
            + d3([A[0], dA[1], A[2]])
            + d3([A[0], A[1], dA[2]])
        )
        return val, dval

    c_tot, dc_tot = det3_and_deriv(0)
    for m in range(1, M + 1):
        v, dv = det3_and_deriv(m)
        c_tot = c_tot + iv_const(2) * v
        dc_tot = dc_tot + iv_const(2) * dv

    I0_hi = iv_hi(I_vals[0])
    r_m = ((xmax / 2) ** 3) / (mp.mpf(M) ** 3)
    assert r_m < mp.mpf("0.5")
    lead_c = ((xmax / 2) ** (3 * (M + 1))) / (mp.factorial(M - 1) ** 3)
    tail_c = mp.mpf(12) * (I0_hi ** 3) * lead_c / (1 - r_m)
    lead_dc = ((xmax / 2) ** (3 * (M + 1) - 1)) / (mp.factorial(M - 2) ** 3)
    tail_dc = mp.mpf(36) * (I0_hi ** 3) * lead_dc / (1 - r_m)

    c_tot = c_tot + mp.iv.mpf([-tail_c, tail_c])
    dc_tot = dc_tot + mp.iv.mpf([-tail_dc, tail_dc])
    return dc_tot / (iv_const(3) * c_tot)


def z2_parity_kraft_threshold(d: int, x_num: int, x_den: int) -> dict:
    """
    Certify exact parity-constrained FIFO link-queue Kraft Z2 confinement threshold w0(d)
    for d >= 3 (m = 2d - 3):
      Z_odd(x)  = ((1+x)^m - (1-x)^m) / 2
      Z_even(x) = ((1+x)^m + (1-x)^m) / 2
      B = max(Z_odd(x), Z_even(x)) >= 1
      w0 = x / B^3
    """
    m = 2 * d - 3
    x = iv_rat(x_num, x_den)
    xp = (iv_const(1) + x) ** m
    xm = (iv_const(1) - x) ** m
    z_odd = (xp - xm) / iv_const(2)
    z_even = (xp + xm) / iv_const(2)
    B = z_even if z_even.a >= z_odd.b else z_odd
    assert B.a >= 1 and B.a >= z_odd.b and B.a >= z_even.b or (z_even.a >= z_odd.b)
    # Rigorous upper bound on max(Z_odd, Z_even): take interval containing max
    B_hi = max(z_odd.b, z_even.b)
    B_lo = max(z_odd.a, z_even.a)
    B_iv = mp.iv.mpf([B_lo, B_hi])
    w0 = x / (B_iv ** 3)
    # Critical beta_crit = atanh(w0) = 0.5 * ln((1+w0)/(1-w0))
    beta_crit = iv_const(1) / iv_const(2) * iv_ln_series((iv_const(1) + w0) / (iv_const(1) - w0))
    return {
        "d": d,
        "m": m,
        "x_num": x_num,
        "x_den": x_den,
        "z_odd": z_odd,
        "z_even": z_even,
        "B": B_iv,
        "w0": w0,
        "beta_crit": beta_crit,
    }


def eps6_tail(d: int, kappa_f: mp.iv.mpf, nf_adj: mp.iv.mpf, N: int) -> mp.iv.mpf:
    """Exact O((2*d*kappa_f)^6) free-energy remainder bound per site on bipartite Lambda (L >= 6 even)."""
    n_s = 1 << (d // 2)
    d_A = N * N - 1
    r = iv_const(2 * d) * kappa_f
    r2 = r * r
    assert r2.b < 1, f"Subcritical condition 2*d*kappa_f < 1 violated: {r}"
    # 0.5 * (-ln(1 - r^2) - r^2 - r^4/2)
    series_tail = (-iv_ln_series(iv_const(1) - r2) - r2 - (r2 * r2) / iv_const(2)) / iv_const(2)
    return nf_adj * iv_const(n_s * d_A) * series_tail


def h_adj_cost(d: int, kappa_f: mp.iv.mpf) -> mp.iv.mpf:
    """Exact N-independent adjoint-fermion Hessian curvature cost function h_adj(d, kappa_f)."""
    r = iv_const(2 * d) * kappa_f
    r2 = r * r
    assert r2.b < 1
    r6 = r2 * r2 * r2
    one_m_r2 = iv_const(1) - r2
    term4 = iv_const(64 * (d - 1)) * (kappa_f ** 4)
    term_h2 = (iv_const(2) / iv_const(d)) * r6 / one_m_r2
    term_h1 = (iv_const(2) / iv_const(d * d)) * r6 * (iv_const(5) - iv_const(3) * r2) / (one_m_r2 * one_m_r2)
    return term4 + term_h2 + term_h1


def su2_schur_lower_bound(d: int, beta: mp.iv.mpf, beta_a: mp.iv.mpf, eps6: mp.iv.mpf, alpha_val: float) -> mp.iv.mpf:
    alpha = iv_const(str(alpha_val))
    two_a = iv_const(2) * alpha
    I1 = iv_bessel_I(1, two_a)
    I2 = iv_bessel_I(2, two_a)
    I3 = iv_bessel_I(3, two_a)
    u1 = I2 / I1
    u_adj = I3 / I1
    ln_c0 = iv_ln_series(iv_c0_su2(two_a))
    term_axial = iv_const(d - 1) * (
        beta * (u1 ** 2)
        + iv_const(3) * beta_a * (u_adj ** 2)
        - two_a * u1
        + ln_c0
    )
    n_trans = (d - 1) * (d - 2) // 2
    term_trans = iv_const(n_trans) * (
        beta * (u1 ** 4)
        + iv_const(3) * beta_a * (u_adj ** 4)
    )
    return term_axial + term_trans - eps6


def su3_schur_lower_bound(d: int, beta: mp.iv.mpf, beta_a: mp.iv.mpf, eps6: mp.iv.mpf, alpha_val: float) -> mp.iv.mpf:
    alpha = iv_const(str(alpha_val))
    three_a = iv_const(3) * alpha
    u1 = iv_u1_su3(alpha)
    # Rigorous lower bound on u_adj = (1/8) E[|Tr U|^2 - 1] >= max(0, (9*u1^2 - 1)/8)
    u_adj_cand = (iv_const(9) * (u1 ** 2) - iv_const(1)) / iv_const(8)
    u_adj_lb = u_adj_cand if u_adj_cand.a > 0 else iv_const(0)
    ln_c0 = iv_ln_series(iv_c0_su3(three_a))
    term_axial = iv_const(d - 1) * (
        beta * (u1 ** 2)
        + iv_const(8) * beta_a * (u_adj_lb ** 2)
        - three_a * u1
        + ln_c0
    )
    n_trans = (d - 1) * (d - 2) // 2
    term_trans = iv_const(n_trans) * (
        beta * (u1 ** 4)
        + iv_const(8) * beta_a * (u_adj_lb ** 4)
    )
    return term_axial + term_trans - eps6


def find_best_alpha_su2(d: int, beta_f: float, beta_a_f: float) -> float:
    """Heuristic float scan ONLY to select a witness alpha; all certified bounds use 140-digit iv."""
    # Evaluate cheaply with float mpmath
    with mp.workdps(30):
        best_a, best_v = 0.0, -1e100
        candidates = [0.05, 0.1, 0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 14.0, 18.0, 24.0, 30.0, 40.0, 50.0, 65.0, 80.0]
        if beta_f > 0:
            for mult in [0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5, 3.0, 3.5, 4.0]:
                candidates.append(round(mult * beta_f, 4))
        for a in sorted(set(candidates)):
            if a <= 0:
                continue
            z = mp.mpf(2) * mp.mpf(a)
            i1, i2, i3 = mp.besseli(1, z), mp.besseli(2, z), mp.besseli(3, z)
            u1, ua = i2 / i1, i3 / i1
            lnc = mp.log(2 * i1 / z)
            v = (d - 1) * (beta_f * u1**2 + 3 * beta_a_f * ua**2 - z * u1 + lnc) + ((d - 1) * (d - 2) // 2) * (beta_f * u1**4 + 3 * beta_a_f * ua**4)
            if float(v) > best_v:
                best_v = float(v)
                best_a = a
        # Local refinement around best_a
        lo = max(0.01, best_a * 0.6)
        hi = best_a * 1.5 + 0.5
        for step in range(40):
            a = round(lo + (hi - lo) * step / 39, 4)
            z = mp.mpf(2) * mp.mpf(a)
            i1, i2, i3 = mp.besseli(1, z), mp.besseli(2, z), mp.besseli(3, z)
            u1, ua = i2 / i1, i3 / i1
            lnc = mp.log(2 * i1 / z)
            v = (d - 1) * (beta_f * u1**2 + 3 * beta_a_f * ua**2 - z * u1 + lnc) + ((d - 1) * (d - 2) // 2) * (beta_f * u1**4 + 3 * beta_a_f * ua**4)
            if float(v) > best_v:
                best_v = float(v)
                best_a = a
    return best_a


def find_best_alpha_su3(d: int, beta_f: float, beta_a_f: float) -> float:
    with mp.workdps(25):
        best_a, best_v = 0.1, -1e100
        candidates = [0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 15.0, 20.0, 25.0, 30.0]
        if beta_f > 0:
            for mult in [0.4, 0.7, 1.0, 1.3, 1.6, 2.0, 2.5]:
                candidates.append(round(mult * beta_f, 3))

        def eval_su3(a: float) -> float:
            x = mp.mpf(a)
            # Quick Toeplitz sum m=-18..18
            I = [mp.besseli(k, x) for k in range(23)]
            def gI(k): return I[abs(k)]
            def gdI(k): return (gI(k - 1) + gI(k + 1)) / 2
            def d3(M3):
                return (M3[0][0]*(M3[1][1]*M3[2][2]-M3[1][2]*M3[2][1])
                        - M3[0][1]*(M3[1][0]*M3[2][2]-M3[1][2]*M3[2][0])
                        + M3[0][2]*(M3[1][0]*M3[2][1]-M3[1][1]*M3[2][0]))
            c, dc = mp.mpf(0), mp.mpf(0)
            for m in range(0, 19):
                w = 1 if m == 0 else 2
                A = [[gI(c_ - r_ + m) for c_ in range(3)] for r_ in range(3)]
                dA = [[gdI(c_ - r_ + m) for c_ in range(3)] for r_ in range(3)]
                c += w * d3(A)
                dc += w * (d3([dA[0], A[1], A[2]]) + d3([A[0], dA[1], A[2]]) + d3([A[0], A[1], dA[2]]))
            u1 = dc / (3 * c)
            ua = max(mp.mpf(0), (9 * u1**2 - 1) / 8)
            lnc = mp.log(c)
            v = (d - 1) * (beta_f * u1**2 + 8 * beta_a_f * ua**2 - 3 * x * u1 + lnc) + ((d - 1) * (d - 2) // 2) * (beta_f * u1**4 + 8 * beta_a_f * ua**4)
            return float(v)

        for a in sorted(set(candidates)):
            if a <= 0:
                continue
            v = eval_su3(a)
            if v > best_v:
                best_v = v
                best_a = a
        lo = max(0.05, best_a * 0.65)
        hi = best_a * 1.45 + 0.3
        for step in range(25):
            a = round(lo + (hi - lo) * step / 24, 3)
            v = eval_su3(a)
            if v > best_v:
                best_v = v
                best_a = a
    return best_a


def run_all() -> dict:
    # ------------------------------------------------------------------
    # Table 1: Parity-Constrained FIFO Kraft Z2 Confinement Thresholds &
    # Center-Preserving Fundamental String-Tension Lower Bounds (all even N >= 2)
    # ------------------------------------------------------------------
    # Optimize witness x for d=3 (m=3) and d=4 (m=5)
    t1_d3 = z2_parity_kraft_threshold(3, 258, 1000)   # x = 0.258 -> w0 ~ 0.1494
    t1_d4 = z2_parity_kraft_threshold(4, 142, 1000)   # x = 0.142 -> w0 ~ 0.0811

    confinement_rows = []
    # Exact 2D + Certified 3D & 4D string-tension lower bounds (uniform in kappa_f < 1/(2d), all Nf_adj)
    conf_specs = [
        ("2D_beta_0p50", 2, 1, 2, None),
        ("2D_beta_1p00", 2, 1, 1, None),
        ("2D_beta_2p00", 2, 2, 1, None),
        ("3D_beta_0p05", 3, 1, 20, t1_d3),
        ("3D_beta_0p10", 3, 1, 10, t1_d3),
        ("3D_beta_0p14", 3, 7, 50, t1_d3),
        ("4D_beta_0p02", 4, 1, 50, t1_d4),
        ("4D_beta_0p05", 4, 1, 20, t1_d4),
        ("4D_beta_0p07", 4, 7, 100, t1_d4),
    ]
    for label, d, b_num, b_den, thresh in conf_specs:
        beta = iv_rat(b_num, b_den)
        th_b = iv_tanh_series(beta)
        if d == 2:
            sigma_lb = -iv_ln_series(th_b)
            w0_lo, w0_hi = SCALE_INT, SCALE_INT
        else:
            w0 = thresh["w0"]
            assert th_b.b < w0.a, f"beta above threshold for {label}"
            sigma_lb = iv_ln_series(w0 / th_b)
            w0_lo, w0_hi = iv_to_scaled_bounds(w0)
        s_lo, s_hi = iv_to_scaled_bounds(sigma_lb)
        assert s_lo > 0
        confinement_rows.append({
            "label": label,
            "d": d,
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_str": f"{b_num / b_den:.2f}",
            "w0_lo_1e12": w0_lo,
            "w0_hi_1e12": w0_hi,
            "sigma_lb_lo_1e12": s_lo,
            "sigma_lb_hi_1e12": s_hi,
            "width_sigma": float(sigma_lb.b - sigma_lb.a),
        })

    thresholds_out = {}
    for name, info in [("d3", t1_d3), ("d4", t1_d4)]:
        w_lo, w_hi = iv_to_scaled_bounds(info["w0"])
        bc_lo, bc_hi = iv_to_scaled_bounds(info["beta_crit"])
        b_lo, b_hi = iv_to_scaled_bounds(info["B"])
        thresholds_out[name] = {
            "d": info["d"],
            "m": info["m"],
            "x_num": info["x_num"],
            "x_den": info["x_den"],
            "B_lo_1e12": b_lo,
            "B_hi_1e12": b_hi,
            "w0_lo_1e12": w_lo,
            "w0_hi_1e12": w_hi,
            "beta_crit_lo_1e12": bc_lo,
            "beta_crit_hi_1e12": bc_hi,
        }

    # ------------------------------------------------------------------
    # Table 2: Exact All-Coupling Free-Energy & Gluino Condensate Enclosures
    # for 4D N=1 SYM (Nf_adj = 1/2) & 2-Flavor Adjoint QCD (SU(2) & SU(3))
    # ------------------------------------------------------------------
    fe_specs = [
        # (label, d, N, beta_num, beta_den, kf_num, kf_den, nf_num, nf_den)
        ("4D_SU2_SYM_b1_k0p04",   4, 2, 1, 1, 4, 100, 1, 2),
        ("4D_SU2_SYM_b4_k0p05",   4, 2, 4, 1, 5, 100, 1, 2),
        ("4D_SU2_SYM_b10_k0p05",  4, 2, 10, 1, 5, 100, 1, 2),
        ("4D_SU2_SYM_b20_k0p04",  4, 2, 20, 1, 4, 100, 1, 2),
        ("4D_SU2_Adj2_b4_k0p04",  4, 2, 4, 1, 4, 100, 2, 1),
        ("4D_SU3_SYM_b2_k0p04",   4, 3, 2, 1, 4, 100, 1, 2),
        ("4D_SU3_SYM_b6_k0p05",   4, 3, 6, 1, 5, 100, 1, 2),
        ("4D_SU3_SYM_b12_k0p04",  4, 3, 12, 1, 4, 100, 1, 2),
    ]
    free_energy_rows = []
    for label, d, N, b_num, b_den, kf_num, kf_den, nf_num, nf_den in fe_specs:
        n_s = 1 << (d // 2)
        d_A = N * N - 1
        beta = iv_rat(b_num, b_den)
        kf = iv_rat(kf_num, kf_den)
        nf = iv_rat(nf_num, nf_den)
        beta_a = iv_const(4 * n_s) * nf * (kf ** 4)
        e6 = eps6_tail(d, kf, nf, N)

        # Upper bound via exact d-way Holder + axial gauge:
        # f_d <= (d-1) * ln c_BC((d/2)*beta, (d/2)*beta_A; N) + eps6
        half_d_b = iv_const(d) * beta / iv_const(2)
        half_d_ba = iv_const(d) * beta_a / iv_const(2)
        if N == 2:
            c_bc_hi = iv_c_bc_su2(half_d_b, half_d_ba)
            f_ub = iv_const(d - 1) * iv_ln_series(c_bc_hi) + e6
            alpha_star = find_best_alpha_su2(d, b_num / b_den, float(beta_a.b))
            f_lb = su2_schur_lower_bound(d, beta, beta_a, e6, alpha_star)
        else:
            # For SU(3), exact Toeplitz c0((d/2)*beta; 3) * exp(d_A * (d/2)*beta_A) bounds c_BC from above
            c0_hi = iv_c0_su3(half_d_b)
            f_ub = iv_const(d - 1) * (iv_ln_series(c0_hi) + iv_const(d_A) * half_d_ba) + e6
            alpha_star = find_best_alpha_su3(d, b_num / b_den, float(beta_a.b))
            f_lb = su3_schur_lower_bound(d, beta, beta_a, e6, alpha_star)

        assert f_lb.b <= f_ub.a, f"Free energy inversion for {label}: lb={f_lb}, ub={f_ub}"

        # Gluino condensate exact universal enclosure:
        # Sigma_gluino in [1 - 16*C(d,2)*kf^4 - r^6/(1-r^2), 1 + (16*C(d,2)/d_A)*kf^4 + r^6/(1-r^2)]
        r = iv_const(2 * d) * kf
        r2 = r * r
        r6_tail = (r2 * r2 * r2) / (iv_const(1) - r2)
        comb_d = d * (d - 1) // 2
        sig_lb = iv_const(1) - iv_const(16 * comb_d) * (kf ** 4) - r6_tail
        sig_ub = iv_const(1) + iv_rat(16 * comb_d, d_A) * (kf ** 4) + r6_tail

        flb_lo, _ = iv_to_scaled_bounds(f_lb)
        _, fub_hi = iv_to_scaled_bounds(f_ub)
        slb_lo, _ = iv_to_scaled_bounds(sig_lb)
        _, sub_hi = iv_to_scaled_bounds(sig_ub)
        ba_lo, ba_hi = iv_to_scaled_bounds(beta_a)
        e6_lo, e6_hi = iv_to_scaled_bounds(e6)
        assert flb_lo < fub_hi
        assert slb_lo < sub_hi

        free_energy_rows.append({
            "label": label,
            "d": d,
            "N": N,
            "beta_num": b_num,
            "beta_den": b_den,
            "kf_num": kf_num,
            "kf_den": kf_den,
            "nf_num": nf_num,
            "nf_den": nf_den,
            "alpha_witness": alpha_star,
            "beta_A_lo_1e12": ba_lo,
            "beta_A_hi_1e12": ba_hi,
            "eps6_hi_1e12": e6_hi,
            "f_lb_lo_1e12": flb_lo,
            "f_ub_hi_1e12": fub_hi,
            "gap_1e12": fub_hi - flb_lo,
            "sigma_gluino_lb_1e12": slb_lo,
            "sigma_gluino_ub_1e12": sub_hi,
            "iv_width_flb": float(f_lb.b - f_lb.a),
            "iv_width_fub": float(f_ub.b - f_ub.a),
        })

    # ------------------------------------------------------------------
    # Table 3: Exact Planar Bakry-Emery Curvature Floor kappa_AdjQCD / N,
    # LSI Constant, and O(1/N^2) Planar Factorization for N=1 SYM & AdjQCD
    # ------------------------------------------------------------------
    curv_specs = [
        # (label, d, gamma_num, gamma_den, kf_num, kf_den, nf_num, nf_den)
        ("4D_SYM_g0_k0p04",      4, 0, 1,   4, 100, 1, 2),
        ("4D_SYM_g0_k0p06",      4, 0, 1,   6, 100, 1, 2),
        ("4D_SYM_g0_k0p08",      4, 0, 1,   8, 100, 1, 2),
        ("4D_SYM_g0p01_k0p05",   4, 1, 100, 5, 100, 1, 2),
        ("4D_SYM_g0p015_k0p06",  4, 3, 200, 6, 100, 1, 2),
        ("4D_SYM_g0p02_k0p04",   4, 1, 50,  4, 100, 1, 2),
        ("4D_Adj1_g0p01_k0p05",  4, 1, 100, 5, 100, 1, 1),
        ("4D_Adj2_g0p01_k0p05",  4, 1, 100, 5, 100, 2, 1),
        ("4D_Adj3h_g0p005_k0p06", 4, 1, 200, 6, 100, 3, 2),
    ]
    curvature_rows = []
    for label, d, g_num, g_den, kf_num, kf_den, nf_num, nf_den in curv_specs:
        n_s = 1 << (d // 2)
        gamma = iv_rat(g_num, g_den)
        kf = iv_rat(kf_num, kf_den)
        nf = iv_rat(nf_num, nf_den)
        h_val = h_adj_cost(d, kf)
        ferm_cost = nf * iv_const(n_s) * h_val
        gauge_cost = iv_const(8 * (d - 1)) * gamma
        k_planar = iv_rat(1, 2) - gauge_cost - ferm_cost
        assert k_planar.a > 0, f"Curvature non-positive for {label}: {k_planar}"
        # LSI constant times N: N * C_LSI = 1 / k_planar
        n_clsi = iv_const(1) / k_planar
        # Exact rational check! Since k_planar is an EXACT rational function of gamma and kf!
        kp_lo, kp_hi = iv_to_scaled_bounds(k_planar)
        fc_lo, fc_hi = iv_to_scaled_bounds(ferm_cost)
        clsi_lo, clsi_hi = iv_to_scaled_bounds(n_clsi)
        assert kp_lo > 0
        curvature_rows.append({
            "label": label,
            "d": d,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "kf_num": kf_num,
            "kf_den": kf_den,
            "nf_num": nf_num,
            "nf_den": nf_den,
            "ferm_cost_hi_1e12": fc_hi,
            "k_planar_lo_1e12": kp_lo,
            "k_planar_hi_1e12": kp_hi,
            "n_clsi_hi_1e12": clsi_hi,
            "iv_width_kp": float(k_planar.b - k_planar.a),
        })

    # Also compute exact 4D N=1 SYM critical kappa_f^max (at gamma=0) by bisection in 140-digit iv
    lo_k, hi_k = mp.mpf("0.080"), mp.mpf("0.090")
    for _ in range(120):
        mid = (lo_k + hi_k) / 2
        val = iv_rat(1, 2) - iv_const(2) * h_adj_cost(4, iv_const(mid))
        if val.a > 0:
            lo_k = mid
        else:
            hi_k = mid
    kf_max_iv = mp.iv.mpf([lo_k, hi_k])
    kfm_lo, kfm_hi = iv_to_scaled_bounds(kf_max_iv)

    result = {
        "precision_dps": 140,
        "scale_exp": SCALE_EXP,
        "z2_thresholds": thresholds_out,
        "confinement_table": confinement_rows,
        "free_energy_table": free_energy_rows,
        "curvature_table": curvature_rows,
        "sym_4d_kf_max_lo_1e12": kfm_lo,
        "sym_4d_kf_max_hi_1e12": kfm_hi,
    }
    return result


if __name__ == "__main__":
    data = run_all()
    out_path = Path(__file__).resolve().parents[2] / "data" / "n1_sym_adjoint_qcd_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")
    print("Z2 Thresholds:", {k: (v["w0_lo_1e12"] / 1e12, v["beta_crit_lo_1e12"] / 1e12) for k, v in data["z2_thresholds"].items()})
    print("4D N=1 SYM kf_max (gamma=0):", data["sym_4d_kf_max_lo_1e12"] / 1e12, "..", data["sym_4d_kf_max_hi_1e12"] / 1e12)
    print("\nConfinement rows:")
    for r in data["confinement_table"]:
        print(f"  {r['label']:16s} sigma_lb >= {r['sigma_lb_lo_1e12']/1e12:.6f} (w={r['width_sigma']:.2e})")
    print("\nFree-energy & gluino condensate rows:")
    for r in data["free_energy_table"]:
        print(f"  {r['label']:24s} f in [{r['f_lb_lo_1e12']/1e12:.6f}, {r['f_ub_hi_1e12']/1e12:.6f}] gap={r['gap_1e12']/1e12:.4f} a*={r['alpha_witness']} Sig in [{r['sigma_gluino_lb_1e12']/1e12:.6f}, {r['sigma_gluino_ub_1e12']/1e12:.6f}]")
    print("\nPlanar curvature rows:")
    for r in data["curvature_table"]:
        print(f"  {r['label']:22s} k_planar >= {r['k_planar_lo_1e12']/1e12:.6f}  N*C_LSI <= {r['n_clsi_hi_1e12']/1e12:.4f} (w={r['iv_width_kp']:.2e})")
