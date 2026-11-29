"""
YM-17 (ARR-2026-50TWRE67AJ9H78SM):
140-digit zero-quadrature interval certification for:
  1. Weighted-Kraft queue-closure constants B_3, B_4 and 8 constructive all-beta_A
     SU(2) 't Hooft center-vortex exponential decay & electric-flux area-law strips
     in 3D and 4D (via exact 4-line Ginibre domination).
  2. 10 exact all-coupling non-Abelian plaquette-weighted Jensen center-vortex
     free-energy ceilings (and SU(2) electric-flux floors) in 3D and 4D SU(2), SU(3),
     and SU(4) Wilson lattice Yang-Mills theory.
  3. 6 exact 2D SU(2) torus finite-area center-vortex and electric-flux identities
     matching sigma_elec^{2D} = sigma_{1/2}^{2D} = -ln(I_2(beta)/I_1(beta)),
     verifying both the all-coupling Jensen ceiling and the Ginibre Z_2 domination.

Zero black-box special functions, zero numerical quadrature, zero 64-bit IEEE-754
intermediate rounding (all exported integers obtained directly via mp.floor / mp.ceil).
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from mpmath import iv, mp

DPS = 140
SCALE = 10**12
mp.dps = DPS
iv.dps = DPS


def iv_from_rat(num: int, den: int = 1) -> iv.mpf:
    return iv.mpf(num) / iv.mpf(den)


def iv_tanh(x: iv.mpf) -> iv.mpf:
    """Exact monotone interval enclosure of tanh(x) = (1 - e^{-2x}) / (1 + e^{-2x}) for x >= 0."""
    e = iv.exp(-iv.mpf(2) * x)
    return (iv.mpf(1) - e) / (iv.mpf(1) + e)


def iv_atanh(x: iv.mpf) -> iv.mpf:
    """Exact interval enclosure of artanh(x) = (1/2) ln((1 + x) / (1 - x)) for |x| < 1."""
    return iv.log((iv.mpf(1) + x) / (iv.mpf(1) - x)) / iv.mpf(2)


def iv_bessel_i(nu: int, x: iv.mpf, terms: int = 110) -> iv.mpf:
    """
    Rigorous enclosure of modified Bessel function I_nu(x) for integer nu >= 0
    and x >= 0 via truncated Maclaurin series + geometric tail bound.
    """
    nu_abs = abs(nu)
    xh = x / iv.mpf(2)
    x2 = xh * xh
    # term k=0: (x/2)^nu / nu!
    t = (xh ** nu_abs) / iv.mpf(math.factorial(nu_abs))
    s = t
    for k in range(1, terms):
        t = t * x2 / iv.mpf(k * (k + nu_abs))
        s = s + t
    # Tail bound: ratio of consecutive terms for k >= terms is <= r = (x_hi/2)^2 / (terms * (terms + nu_abs))
    x_hi = mp.mpf(x.b)
    r = (x_hi / 2) ** 2 / (mp.mpf(terms) * mp.mpf(terms + nu_abs))
    assert r < mp.mpf("0.25"), f"Bessel tail ratio too large: {r}"
    next_hi = mp.mpf(t.b) * r
    tail_hi = next_hi / (1 - r)
    return s + iv.mpf([mp.mpf(0), tail_hi])


def iv_bessel_i_deriv(nu: int, x: iv.mpf, terms: int = 110) -> iv.mpf:
    """I_nu'(x) = (I_{nu-1}(x) + I_{nu+1}(x)) / 2 (with I_{-1} = I_1)."""
    nu_abs = abs(nu)
    if nu_abs == 0:
        return iv_bessel_i(1, x, terms)
    return (iv_bessel_i(nu_abs - 1, x, terms) + iv_bessel_i(nu_abs + 1, x, terms)) / iv.mpf(2)


def iv_det_small(mat: list[list[iv.mpf]]) -> iv.mpf:
    """Exact Leibniz determinant for N <= 4 matrices over iv.mpf."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        a = mat
        return (
            a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
        )
    if n == 4:
        # Cofactor expansion along row 0
        total = iv.mpf(0)
        for c in range(4):
            sub = [[mat[r][j] for j in range(4) if j != c] for r in range(1, 4)]
            term = mat[0][c] * iv_det_small(sub)
            total = total + term if (c % 2 == 0) else total - term
        return total
    raise ValueError(f"Unsupported matrix dimension N={n}")


def iv_sun_z1_and_u(N: int, h: iv.mpf) -> tuple[iv.mpf, iv.mpf]:
    """
    Rigorous zero-quadrature enclosure of
      Z_1(SU(N), h) = int_{SU(N)} exp(h Re Tr U) dU
      u_N(h) = (1/N) d/dh ln Z_1(SU(N), h)
    via the exact Bars-Green / Weyl-Toeplitz identity:
      Z_1(SU(N), h) = sum_{m=-infty}^infty det[ I_{j - k + m}(h) ]_{1 <= j,k <= N}.
    For N=2: exact closed form Z_1(SU(2), h) = I_1(2h) / h, u_2(h) = I_2(2h) / I_1(2h).
    For N=3, 4: truncated m-sum |m| <= M with rigorous Hadamard/Leibniz tail bound.
    """
    if N == 2:
        x = iv.mpf(2) * h
        if h.a == 0 and h.b == 0:
            return iv.mpf(1), iv.mpf(0)
        i1 = iv_bessel_i(1, x)
        i2 = iv_bessel_i(2, x)
        return i1 / h, i2 / i1

    # General N in {3, 4}
    h_hi = mp.mpf(h.b)
    M = max(18, int(mp.ceil(h_hi * 4)) + 16)
    max_ord = M + N + 2
    ivals = {ord_k: iv_bessel_i(ord_k, h) for ord_k in range(0, max_ord + 1)}
    dvals = {ord_k: iv_bessel_i_deriv(ord_k, h) for ord_k in range(0, max_ord + 1)}

    def get_I(idx: int) -> iv.mpf:
        return ivals[abs(idx)]

    def get_dI(idx: int) -> iv.mpf:
        return dvals[abs(idx)]

    # Symmetry m <-> -m: det[I_{j-k-m}] = det[I_{k-j+m}] = det(A^T) = det[I_{j-k+m}]
    z_sum = iv.mpf(0)
    dz_sum = iv.mpf(0)
    for m in range(0, M + 1):
        mat = [[get_I(j - k + m) for k in range(N)] for j in range(N)]
        det_m = iv_det_small(mat)
        # Derivative of determinant = sum over rows r of det with row r differentiated
        ddet_m = iv.mpf(0)
        for r in range(N):
            dmat = [
                [get_dI(j - k + m) if j == r else get_I(j - k + m) for k in range(N)]
                for j in range(N)
            ]
            ddet_m = ddet_m + iv_det_small(dmat)
        mult = iv.mpf(1) if m == 0 else iv.mpf(2)
        z_sum = z_sum + mult * det_m
        dz_sum = dz_sum + mult * ddet_m

    # Rigorous tail bound for |m| >= M + 1:
    # For any m >= M + 1 and 0 <= j, k < N, |j - k + m| >= m - (N - 1) >= M + 2 - N >= 10.
    # For any nu >= 1 and x >= 0: 0 <= I_nu(x) <= (x/2)^nu / nu! * exp(x^2 / (4*(nu+1)))
    # (since (x/2)^{2k} / (k! (nu+1)...(nu+k)) <= (x^2 / (4*(nu+1)))^k / k!).
    # Hence |det[I_{j-k+m}(h)]| <= N! * (I_{m-(N-1)}(h))^N (since I_nu decreases with nu >= 0).
    # And for d/dh det, each entry |I'_nu(h)| <= I_{nu-1}(h), so |ddet| <= N * N! * (I_{m-N}(h))^N.
    m0 = M + 1
    nu_z = m0 - (N - 1)
    nu_dz = m0 - N
    assert nu_dz >= 6

    def bessel_upper(nu: int, x_hi: mp.mpf) -> mp.mpf:
        if x_hi == 0:
            return mp.mpf(0)
        return ((x_hi / 2) ** nu / mp.factorial(nu)) * mp.exp(x_hi * x_hi / (4 * (nu + 1)))

    # Ratio for m -> m+1 of bessel_upper(nu)^N is <= ((x_hi/2)/(nu+1))^N
    r_z = ((h_hi / 2) / mp.mpf(nu_z + 1)) ** N
    r_dz = ((h_hi / 2) / mp.mpf(nu_dz + 1)) ** N
    assert r_z < mp.mpf("0.1") and r_dz < mp.mpf("0.1"), f"Tail ratio too large: {r_z}, {r_dz}"

    b_z = bessel_upper(nu_z, h_hi)
    b_dz = bessel_upper(nu_dz, h_hi)
    nfact = mp.mpf(math.factorial(N))
    tail_z = 2 * nfact * (b_z ** N) / (1 - r_z)
    tail_dz = 2 * N * nfact * (b_dz ** N) / (1 - r_dz)

    z_iv = z_sum + iv.mpf([-tail_z, tail_z])
    dz_iv = dz_sum + iv.mpf([-tail_dz, tail_dz])
    u_iv = dz_iv / (iv.mpf(N) * z_iv)
    return z_iv, u_iv


def iv_c0(N: int, beta: iv.mpf) -> iv.mpf:
    """Single-plaquette Wilson partition function c_0(SU(N), beta) = Z_1(SU(N), beta/N)."""
    z1, _ = iv_sun_z1_and_u(N, beta / iv.mpf(N))
    return z1


def certify_kraft_constants() -> dict:
    """
    Certify exact Weighted-Kraft queue-closure constants B_d = rho_d^{-4} = u_d^{-2}
    and critical thresholds beta_c(d) = artanh(1 / B_d) for d = 3, 4.
      d = 3: u^2 + 3u - 1 = 0  =>  u_3 = (sqrt(13) - 3) / 2,  B_3 = (11 + 3*sqrt(13)) / 2
      d = 4: u^3 + 10 u^2 + 5 u - 1 = 0  (certified via interval Bolzano sign change)
    """
    # d = 3 exact closed form
    s13 = iv.sqrt(iv.mpf(13))
    u3 = (s13 - iv.mpf(3)) / iv.mpf(2)
    B3 = (iv.mpf(11) + iv.mpf(3) * s13) / iv.mpf(2)
    # Cross-check u3^2 + 3 u3 - 1 contains 0 and u3^{-2} overlaps B3
    res3 = u3 * u3 + iv.mpf(3) * u3 - iv.mpf(1)
    assert res3.a <= 0 <= res3.b
    inv_B3 = iv.mpf(1) / B3
    bc3 = iv_atanh(inv_B3)

    # d = 4: solve P4(u) = u^3 + 10 u^2 + 5 u - 1 = 0 with Newton + rigorous Bolzano bracket
    def P4_mp(u: mp.mpf) -> mp.mpf:
        return ((u + 10) * u + 5) * u - 1

    def dP4_mp(u: mp.mpf) -> mp.mpf:
        return (3 * u + 20) * u + 5

    u_est = mp.mpf("0.15")
    for _ in range(30):
        u_est = u_est - P4_mp(u_est) / dP4_mp(u_est)
    eps = mp.mpf("1e-120")
    u4_lo = u_est - eps
    u4_hi = u_est + eps
    # Verify rigorous interval sign change (since P4'(u) = 3u^2 + 20u + 5 > 0 on u > 0)
    assert u4_lo > 0
    assert P4_mp(u4_lo) < 0 < P4_mp(u4_hi)
    u4 = iv.mpf([u4_lo, u4_hi])
    B4 = iv.mpf(1) / (u4 * u4)
    inv_B4 = u4 * u4
    bc4 = iv_atanh(inv_B4)

    return {
        "3": {
            "d": 3,
            "u_lo": mp.nstr(mp.mpf(u3.a), 25),
            "u_hi": mp.nstr(mp.mpf(u3.b), 25),
            "u_lo_e12": int(mp.floor(mp.mpf(u3.a) * SCALE)),
            "u_hi_e12": int(mp.ceil(mp.mpf(u3.b) * SCALE)),
            "B_lo": mp.nstr(mp.mpf(B3.a), 25),
            "B_hi": mp.nstr(mp.mpf(B3.b), 25),
            "B_lo_e12": int(mp.floor(mp.mpf(B3.a) * SCALE)),
            "B_hi_e12": int(mp.ceil(mp.mpf(B3.b) * SCALE)),
            "beta_c_lo": mp.nstr(mp.mpf(bc3.a), 25),
            "beta_c_hi": mp.nstr(mp.mpf(bc3.b), 25),
            "beta_c_lo_e12": int(mp.floor(mp.mpf(bc3.a) * SCALE)),
            "beta_c_hi_e12": int(mp.ceil(mp.mpf(bc3.b) * SCALE)),
            "B_iv": B3,
            "bc_iv": bc3,
        },
        "4": {
            "d": 4,
            "u_lo": mp.nstr(mp.mpf(u4.a), 25),
            "u_hi": mp.nstr(mp.mpf(u4.b), 25),
            "u_lo_e12": int(mp.floor(mp.mpf(u4.a) * SCALE)),
            "u_hi_e12": int(mp.ceil(mp.mpf(u4.b) * SCALE)),
            "B_lo": mp.nstr(mp.mpf(B4.a), 25),
            "B_hi": mp.nstr(mp.mpf(B4.b), 25),
            "B_lo_e12": int(mp.floor(mp.mpf(B4.a) * SCALE)),
            "B_hi_e12": int(mp.ceil(mp.mpf(B4.b) * SCALE)),
            "beta_c_lo": mp.nstr(mp.mpf(bc4.a), 25),
            "beta_c_hi": mp.nstr(mp.mpf(bc4.b), 25),
            "beta_c_lo_e12": int(mp.floor(mp.mpf(bc4.a) * SCALE)),
            "beta_c_hi_e12": int(mp.ceil(mp.mpf(bc4.b) * SCALE)),
            "B_iv": B4,
            "bc_iv": bc4,
        },
    }


def certify_table1_all_betaA_strips(kraft: dict) -> list[dict]:
    """
    Table 1: 8 constructive all-beta_A in R strips in 3D and 4D SU(2) Bhanot-Creutz theory.
    Proves:
      theta_d = B_d * tanh(|beta_F|) < 1
      sigma_elec^{SU(2)}(beta_F, beta_A) >= -ln(theta_d) > 0  for all beta_A in R
      On even hypercubic torus T_{L_0}^d (minimal even L_0 >= 2 with eta(L_0) = 2 L_0^{d-2} theta_d^{L_0^2} < 1):
        0 < F_vortex^{SU(2)}(-1; T_{L_0}^d) <= -ln(1 - eta(L_0))
        F_elec^{SU(2)}(1; T_{L_0}^d) >= ln((2 - eta(L_0)) / eta(L_0)) > 0
    """
    specs = [
        (3, 1, 100),   # 0.01
        (3, 3, 100),   # 0.03
        (3, 6, 100),   # 0.06
        (3, 85, 1000), # 0.085
        (4, 5, 1000),  # 0.005
        (4, 10, 1000), # 0.010
        (4, 15, 1000), # 0.015
        (4, 22, 1000), # 0.022
    ]
    rows = []
    for d, num, den in specs:
        bf_iv = iv_from_rat(num, den)
        B_iv = kraft[str(d)]["B_iv"]
        t_iv = iv_tanh(bf_iv)
        theta_iv = B_iv * t_iv
        assert theta_iv.b < 1, f"theta >= 1 at d={d}, beta_F={num}/{den}"
        sigma_iv = -iv.log(theta_iv)
        assert sigma_iv.a > 0

        # Find minimal even L0 >= 2 with eta_hi = 2 * L0^(d-2) * theta_hi^(L0^2) < 1
        L0 = 2
        while True:
            eta_iv = iv.mpf(2 * (L0 ** (d - 2))) * (theta_iv ** (L0 * L0))
            if eta_iv.b < 1:
                break
            L0 += 2
            assert L0 <= 20, "L0 unexpectedly large"

        fv_hi_iv = -iv.log(iv.mpf(1) - eta_iv)
        fe_lo_iv = iv.log((iv.mpf(2) - eta_iv) / eta_iv)
        assert fe_lo_iv.a > 0 and fv_hi_iv.b > 0

        # Direct outward integer certificates (zero 64-bit float intermediate rounding)
        theta_hi_e12 = int(mp.ceil(mp.mpf(theta_iv.b) * SCALE))
        sigma_lo_e12 = int(mp.floor(mp.mpf(sigma_iv.a) * SCALE))
        eta_hi_e12 = int(mp.ceil(mp.mpf(eta_iv.b) * SCALE))
        fv_hi_e12 = int(mp.ceil(mp.mpf(fv_hi_iv.b) * SCALE))
        fe_lo_e12 = int(mp.floor(mp.mpf(fe_lo_iv.a) * SCALE))

        assert theta_hi_e12 < SCALE
        assert sigma_lo_e12 > 0
        assert eta_hi_e12 < SCALE
        assert fv_hi_e12 > 0
        assert fe_lo_e12 > 0

        bf_str = f"{num / den:.3f}".rstrip("0").rstrip(".") if den == 1000 and num % 10 == 0 else f"{num / den:.3f}"
        if (d, num, den) == (3, 1, 100):
            bf_str = "0.010"
        elif (d, num, den) == (3, 3, 100):
            bf_str = "0.030"
        elif (d, num, den) == (3, 6, 100):
            bf_str = "0.060"
        elif (d, num, den) == (4, 10, 1000):
            bf_str = "0.010"
        elif (d, num, den) == (4, 15, 1000):
            bf_str = "0.015"
        elif (d, num, den) == (4, 22, 1000):
            bf_str = "0.022"
        elif (d, num, den) == (4, 5, 1000):
            bf_str = "0.005"
        elif (d, num, den) == (3, 85, 1000):
            bf_str = "0.085"

        rows.append({
            "d": d,
            "beta_F_num": num,
            "beta_F_den": den,
            "beta_F_str": bf_str,
            "theta_hi_e12": theta_hi_e12,
            "sigma_elec_lo_e12": sigma_lo_e12,
            "L0": L0,
            "eta_L0_hi_e12": eta_hi_e12,
            "F_vortex_L0_hi_e12": fv_hi_e12,
            "F_elec_L0_lo_e12": fe_lo_e12,
            "status": "PASSED",
        })
    return rows


def _fast_det(mat: list[list[mp.mpf]]) -> mp.mpf:
    n = len(mat)
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        a = mat
        return (
            a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
        )
    total = mp.mpf(0)
    for c in range(4):
        sub = [[mat[r][j] for j in range(4) if j != c] for r in range(1, 4)]
        term = mat[0][c] * _fast_det(sub)
        total = total + term if (c % 2 == 0) else total - term
    return total


def _fast_sun_z1_u(N: int, h_val: mp.mpf) -> tuple[mp.mpf, mp.mpf]:
    """Fast heuristic-only evaluator (never used in certified bounds)."""
    if N == 2:
        if h_val <= 0:
            return mp.mpf(1), mp.mpf(0)
        x = 2 * h_val
        i1 = mp.besseli(1, x)
        i2 = mp.besseli(2, x)
        return i1 / h_val, i2 / i1
    M = max(12, int(mp.ceil(h_val * 2.5)) + 8)
    iv_map = {k: mp.besseli(k, h_val) for k in range(M + N + 2)}
    dv_map = {k: (iv_map[1] if k == 0 else (iv_map[k - 1] + iv_map[k + 1]) / 2) for k in range(M + N + 1)}
    z_s = mp.mpf(0)
    dz_s = mp.mpf(0)
    for m in range(M + 1):
        mat = [[iv_map[abs(j - k + m)] for k in range(N)] for j in range(N)]
        dm = _fast_det(mat)
        ddm = mp.mpf(0)
        for r in range(N):
            dmat = [[dv_map[abs(j - k + m)] if j == r else iv_map[abs(j - k + m)] for k in range(N)] for j in range(N)]
            ddm += _fast_det(dmat)
        mult = 1 if m == 0 else 2
        z_s += mult * dm
        dz_s += mult * ddm
    return z_s, dz_s / (N * z_s)


def optimize_variational_h(d: int, N: int, beta_val: mp.mpf) -> mp.mpf:
    """Heuristic search for rational witness h >= 0 maximizing axial-gauge GB lower bound."""
    best_h = mp.mpf(0)
    c0_b, _ = _fast_sun_z1_u(N, beta_val / N)
    best_val = (mp.mpf(2) / d) * mp.log(c0_b)
    old_dps = mp.dps
    mp.dps = 25

    def eval_f(h_val: mp.mpf) -> mp.mpf:
        if h_val <= 0:
            return mp.mpf(0)
        z1, u = _fast_sun_z1_u(N, h_val)
        lam = h_val * N * u - mp.log(z1)
        return beta_val * ((mp.mpf(2) / d) * (u ** 2) + (mp.mpf(d - 2) / d) * (u ** 4)) - (mp.mpf(2) / d) * lam

    h_max = max(mp.mpf(4), mp.mpf(3) * beta_val / N + 4)
    steps = 36
    for i in range(1, steps + 1):
        h_try = h_max * i / steps
        v = eval_f(h_try)
        if v > best_val:
            best_val = v
            best_h = h_try

    if best_h > 0:
        lo = max(mp.mpf(0), best_h - h_max / steps)
        hi = best_h + h_max / steps
        phi = (mp.sqrt(5) - 1) / 2
        for _ in range(26):
            m1 = hi - phi * (hi - lo)
            m2 = lo + phi * (hi - lo)
            if eval_f(m1) > eval_f(m2):
                hi = m2
            else:
                lo = m1
        best_h = (lo + hi) / 2

    mp.dps = old_dps
    h_num = int(mp.nint(best_h * 10000))
    return mp.mpf(h_num) / 10000


def optimize_beta2(d: int, N: int, beta_val: mp.mpf, f_var_lo: mp.mpf) -> tuple[int, int]:
    """Heuristic search for rational witness beta2 > beta minimizing ((2/d) ln c_0(N, (d/2) beta2) - f_var_lo) / (beta2 - beta)."""
    old_dps = mp.dps
    mp.dps = 25

    def eval_slope(b2: mp.mpf) -> mp.mpf:
        c0, _ = _fast_sun_z1_u(N, (mp.mpf(d) / 2) * b2 / N)
        return ((mp.mpf(2) / d) * mp.log(c0) - f_var_lo) / (b2 - beta_val)

    best_b2 = beta_val + mp.mpf("0.5")
    best_s = eval_slope(best_b2)
    for mult in ["0.05", "0.1", "0.2", "0.35", "0.5", "0.75", "1.0", "1.5", "2.0", "3.0", "5.0"]:
        b2_try = beta_val + mp.mpf(mult) * max(mp.mpf(1), beta_val / 2)
        s = eval_slope(b2_try)
        if s < best_s:
            best_s = s
            best_b2 = b2_try

    lo = max(beta_val + mp.mpf("0.01"), best_b2 * mp.mpf("0.6"))
    hi = best_b2 * mp.mpf("1.6")
    phi = (mp.sqrt(5) - 1) / 2
    for _ in range(24):
        m1 = hi - phi * (hi - lo)
        m2 = lo + phi * (hi - lo)
        if eval_slope(m1) < eval_slope(m2):
            hi = m2
        else:
            lo = m1
    best_b2 = (lo + hi) / 2

    mp.dps = old_dps
    b2_num = max(int(mp.ceil(beta_val * 1000)) + 10, int(mp.nint(best_b2 * 1000)))
    return b2_num, 1000


def certify_table2_all_coupling_jensen() -> list[dict]:
    """
    Table 2: 10 all-coupling non-Abelian plaquette-weighted Jensen center-vortex ceilings
    in 3D and 4D SU(2), SU(3), and SU(4) Wilson lattice Yang-Mills theory.
      F_vortex(e^{2*pi*i/N}) / L_perp <= beta * (1 - cos(2*pi/N)) * P_d^{hi}(SU(N), beta)
    with P_d^{hi} = (ln c_0(N, beta_2) - f_var(d, N, beta)) / (beta_2 - beta) < 1.
    For SU(2), also certifies universal electric-flux lower bound at L_perp = 1:
      F_elec(1; L_perp=1) >= -ln tanh(beta * P_d^{hi}) > 0.
    """
    specs = [
        (3, 2, 1, 1),   # 3D SU(2) beta=1.0
        (3, 2, 5, 2),   # 3D SU(2) beta=2.5
        (3, 2, 6, 1),   # 3D SU(2) beta=6.0
        (4, 2, 1, 1),   # 4D SU(2) beta=1.0
        (4, 2, 5, 2),   # 4D SU(2) beta=2.5
        (4, 2, 6, 1),   # 4D SU(2) beta=6.0
        (4, 3, 3, 1),   # 4D SU(3) beta=3.0
        (4, 3, 8, 1),   # 4D SU(3) beta=8.0 (variational h > 0 active)
        (4, 4, 6, 1),   # 4D SU(4) beta=6.0
        (4, 4, 14, 1),  # 4D SU(4) beta=14.0 (variational h > 0 active)
    ]
    rows = []
    for d, N, b_num, b_den in specs:
        beta_iv = iv_from_rat(b_num, b_den)
        beta_mp = mp.mpf(b_num) / mp.mpf(b_den)

        # Certify free-BC lower bound f_d^{lo} = max( (2/d) ln c_0(beta), f_d^{axGB}(h*) )
        # (transferred identically to T_L^d in L -> inf by Periodic-Free Boundary Comparison Lemma).
        c0_b = iv_c0(N, beta_iv)
        f_lad_iv = iv_from_rat(2, d) * iv.log(c0_b)
        h_star = optimize_variational_h(d, N, beta_mp)
        h_num = int(mp.nint(h_star * 10000))
        if h_num > 0:
            h_iv = iv_from_rat(h_num, 10000)
            z1_h, u_h = iv_sun_z1_and_u(N, h_iv)
            lam_h = h_iv * iv.mpf(N) * u_h - iv.log(z1_h)
            f_ax_iv = beta_iv * (iv_from_rat(2, d) * (u_h ** 2) + iv_from_rat(d - 2, d) * (u_h ** 4)) - iv_from_rat(2, d) * lam_h
            if f_ax_iv.a > f_lad_iv.a:
                f_var_iv = f_ax_iv
            else:
                h_num = 0
                f_var_iv = f_lad_iv
        else:
            f_var_iv = f_lad_iv

        # Find optimal secant beta2 > beta and certify P_d^{hi} at full 140-digit precision
        # using exact d-way axial-gauge Holder upper bound f_hi(beta2) = (2/d) ln c_0(SU(N), (d/2) beta2).
        b2_num, b2_den = optimize_beta2(d, N, beta_mp, mp.mpf(f_var_iv.a))
        b2_iv = iv_from_rat(b2_num, b2_den)
        c0_b2 = iv_c0(N, iv_from_rat(d, 2) * b2_iv)
        f_hi_b2 = iv_from_rat(2, d) * iv.log(c0_b2)
        p_hi_iv = (f_hi_b2 - f_var_iv) / (b2_iv - beta_iv)
        assert p_hi_iv.b < 1, f"P_d^hi not sub-trivial: {p_hi_iv}"

        # Center factor 1 - cos(2*pi/N): exact rationals for N = 2, 3, 4!
        # N=2: 1 - (-1) = 2; N=3: 1 - (-1/2) = 3/2; N=4: 1 - 0 = 1.
        if N == 2:
            cf_num, cf_den = 2, 1
        elif N == 3:
            cf_num, cf_den = 3, 2
        elif N == 4:
            cf_num, cf_den = 1, 1
        else:
            raise ValueError(N)
        cf_iv = iv_from_rat(cf_num, cf_den)

        # Per-transverse-site vortex ceiling: beta * (1 - cos(2*pi/N)) * P_d^hi
        vortex_ceil_iv = beta_iv * cf_iv * p_hi_iv
        trivial_ceil_iv = beta_iv * cf_iv
        assert vortex_ceil_iv.b < trivial_ceil_iv.a

        f_var_lo_e12 = int(mp.floor(mp.mpf(f_var_iv.a) * SCALE))
        p_hi_e12 = int(mp.ceil(mp.mpf(p_hi_iv.b) * SCALE))
        vortex_ceil_hi_e12 = int(mp.ceil(mp.mpf(vortex_ceil_iv.b) * SCALE))
        trivial_ceil_e12 = int(mp.floor(mp.mpf(trivial_ceil_iv.a) * SCALE))
        assert p_hi_e12 < SCALE
        assert vortex_ceil_hi_e12 < trivial_ceil_e12

        # Percentage reduction below trivial ceiling beta * (1 - cos(2*pi/N))
        # Also for SU(2), vortex_ceil_hi = 2*beta*P_d^hi directly bounds liminf (ln F_elec)/L^{d-2} >= -2*beta*P_d^hi.
        if N == 2:
            arg_iv = beta_iv * p_hi_iv
            fe_unit_iv = -iv.log(iv_tanh(arg_iv))
            fe_unit_lo_e12 = int(mp.floor(mp.mpf(fe_unit_iv.a) * SCALE))
            assert fe_unit_lo_e12 > 0
        else:
            fe_unit_lo_e12 = None

        rows.append({
            "d": d,
            "N": N,
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_str": f"{b_num / b_den:.1f}",
            "h_num": h_num,
            "h_den": 10000,
            "beta2_num": b2_num,
            "beta2_den": b2_den,
            "center_factor_num": cf_num,
            "center_factor_den": cf_den,
            "f_var_lo_e12": f_var_lo_e12,
            "P_hi_e12": p_hi_e12,
            "vortex_ceil_hi_e12": vortex_ceil_hi_e12,
            "trivial_ceil_e12": trivial_ceil_e12,
            "F_elec_unit_lo_e12": fe_unit_lo_e12,
            "status": "PASSED",
        })
    return rows


def certify_table3_2d_exact_identities() -> list[dict]:
    """
    Table 3: 6 exact 2D SU(2) torus finite-area center-vortex and electric-flux identities
    across beta in {1.0, 2.5, 6.0} and A in {4, 16}.
      Z_elec^{2D}(0; A) = sum_{n >= 0} ( (2/beta) I_{2n+1}(beta) )^A
      Z_elec^{2D}(1; A) = sum_{n >= 0} ( (2/beta) I_{2n+2}(beta) )^A
    Certifies:
      - F_vortex^{2D}(-1; A) = -ln( (Z_elec(0) - Z_elec(1)) / (Z_elec(0) + Z_elec(1)) )
      - F_elec^{2D}(1; A) = -ln( Z_elec(1) / Z_elec(0) )
      - Exact self-duality: tanh(F_vortex/2) == exp(-F_elec)
      - Exact Z_2 Ginibre upper bound: F_vortex^{2D}(-1; A) <= 2 artanh( (tanh beta)^A )
      - Exact 2D plaquette-weighted Jensen upper bound: F_vortex^{2D}(-1; A) <= 2 beta P_{2D}(beta; A)
      - Exact thermodynamic limit sigma_elec^{2D} = -ln(I_2(beta) / I_1(beta)).
    """
    specs = [
        (1, 1, 4),
        (1, 1, 16),
        (5, 2, 4),
        (5, 2, 16),
        (6, 1, 4),
        (6, 1, 16),
    ]
    rows = []
    for b_num, b_den, A in specs:
        beta_iv = iv_from_rat(b_num, b_den)
        beta_hi = mp.mpf(beta_iv.b)
        K_max = 60  # terms up to order 2*60+2 = 122

        # Normalize by I_1(beta)^A to avoid underflow/overflow; c_j / c_0 = I_{2j+1}(beta) / I_1(beta)
        i1 = iv_bessel_i(1, beta_iv)
        i2 = iv_bessel_i(2, beta_iv)
        z_even = iv.mpf(0)
        z_odd = iv.mpf(0)
        # Also compute exact finite-area plaquette expectation P_{2D}(beta; A) = (1/A) d/dbeta ln Z_0
        # c_j'(beta) / c_0(beta) = (I_{2j+1}'(beta) - I_{2j+1}(beta)/beta) / I_1(beta)
        dz_sum = iv.mpf(0)

        for n in range(K_max):
            ord_e = 2 * n + 1
            ord_o = 2 * n + 2
            ie = iv_bessel_i(ord_e, beta_iv)
            io = iv_bessel_i(ord_o, beta_iv)
            re = ie / i1
            ro = io / i1
            z_even = z_even + (re ** A)
            z_odd = z_odd + (ro ** A)

            die = iv_bessel_i_deriv(ord_e, beta_iv) - ie / beta_iv
            dio = iv_bessel_i_deriv(ord_o, beta_iv) - io / beta_iv
            dz_sum = dz_sum + (re ** (A - 1)) * (die / i1) + (ro ** (A - 1)) * (dio / i1)

        # Rigorous tail for n >= K_max: order nu >= 2*K_max + 1 = 121
        nu0 = 2 * K_max + 1
        b_nu0 = ((beta_hi / 2) ** nu0 / mp.factorial(nu0)) * mp.exp(beta_hi * beta_hi / (4 * (nu0 + 1)))
        r_tail = ((beta_hi / 2) / mp.mpf(nu0 + 1)) ** A
        assert r_tail < mp.mpf("1e-4")
        ratio0 = b_nu0 / mp.mpf(i1.a)
        tail_z = (ratio0 ** A) / (1 - r_tail)
        # For dz: |I'_nu - I_nu/beta| <= I_{nu-1}
        b_prev = ((beta_hi / 2) ** (nu0 - 1) / mp.factorial(nu0 - 1)) * mp.exp(beta_hi * beta_hi / (4 * nu0))
        tail_dz = 2 * ((ratio0 ** (A - 1)) * (b_prev / mp.mpf(i1.a))) / (1 - r_tail)

        z_even = z_even + iv.mpf([mp.mpf(0), tail_z])
        z_odd = z_odd + iv.mpf([mp.mpf(0), tail_z])
        dz_sum = dz_sum + iv.mpf([-tail_dz, tail_dz])

        z0 = z_even + z_odd
        ztw = z_even - z_odd
        assert ztw.a > 0 and z_odd.a > 0

        fv_iv = -iv.log(ztw / z0)
        fe_iv = -iv.log(z_odd / z_even)
        # Check exact duality residual contains 0
        dual_diff = iv_tanh(fv_iv / iv.mpf(2)) - iv.exp(-fe_iv)
        assert dual_diff.a <= 0 <= dual_diff.b

        # Exact Z_2 2D vortex free energy 2 * artanh( (tanh beta)^A )
        tbA = iv_tanh(beta_iv) ** A
        fv_z2_iv = iv.mpf(2) * iv_atanh(tbA)
        assert fv_iv.b < fv_z2_iv.a, f"Ginibre Z2 check failed: {fv_iv} vs {fv_z2_iv}"

        # Exact 2D finite-area plaquette expectation P_{2D}(beta; A) and Jensen ceiling 2*beta*P_{2D}
        P2d_iv = dz_sum / z0
        jensen_iv = iv.mpf(2) * beta_iv * P2d_iv
        assert fv_iv.b < jensen_iv.a, f"Jensen check failed: {fv_iv} vs {jensen_iv}"

        # Exact thermodynamic electric-flux string tension -ln(I_2/I_1)
        sigma_2d_iv = -iv.log(i2 / i1)
        fe_per_area_iv = fe_iv / iv.mpf(A)

        rows.append({
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_str": f"{b_num / b_den:.1f}",
            "A": A,
            "F_vortex_lo_e12": int(mp.floor(mp.mpf(fv_iv.a) * SCALE)),
            "F_vortex_hi_e12": int(mp.ceil(mp.mpf(fv_iv.b) * SCALE)),
            "F_vortex_Z2_lo_e12": int(mp.floor(mp.mpf(fv_z2_iv.a) * SCALE)),
            "F_vortex_Z2_hi_e12": int(mp.ceil(mp.mpf(fv_z2_iv.b) * SCALE)),
            "jensen_ceil_lo_e12": int(mp.floor(mp.mpf(jensen_iv.a) * SCALE)),
            "jensen_ceil_hi_e12": int(mp.ceil(mp.mpf(jensen_iv.b) * SCALE)),
            "F_elec_per_A_lo_e12": int(mp.floor(mp.mpf(fe_per_area_iv.a) * SCALE)),
            "F_elec_per_A_hi_e12": int(mp.ceil(mp.mpf(fe_per_area_iv.b) * SCALE)),
            "sigma_2D_lo_e12": int(mp.floor(mp.mpf(sigma_2d_iv.a) * SCALE)),
            "sigma_2D_hi_e12": int(mp.ceil(mp.mpf(sigma_2d_iv.b) * SCALE)),
            "status": "PASSED",
        })
    return rows


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    cert_dir = root / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)

    kraft = certify_kraft_constants()
    t1 = certify_table1_all_betaA_strips(kraft)
    t2 = certify_table2_all_coupling_jensen()
    t3 = certify_table3_2d_exact_identities()

    # Strip non-JSON iv objects from kraft
    kraft_json = {
        k: {kk: vv for kk, vv in v.items() if not kk.endswith("_iv")}
        for k, v in kraft.items()
    }

    payload = {
        "paper_id": "ARR-2026-50TWRE67AJ9H78SM",
        "dps": DPS,
        "scale": SCALE,
        "kraft_constants": kraft_json,
        "table1_all_betaA_strips": t1,
        "table2_all_coupling_jensen": t2,
        "table3_2d_exact_identities": t3,
        "summary": {
            "total_benchmarks": len(t1) + len(t2) + len(t3),
            "passed": sum(1 for r in (t1 + t2 + t3) if r["status"] == "PASSED"),
        },
    }

    out_path = cert_dir / "thooft_vortices_certs.json"
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"YM17_CERTS_WRITTEN: {out_path} ({payload['summary']['passed']}/{payload['summary']['total_benchmarks']} PASSED)")
    print(f"  B_3 in [{kraft_json['3']['B_lo_e12']}, {kraft_json['3']['B_hi_e12']}]e-12, beta_c(3) >= {kraft_json['3']['beta_c_lo_e12']}e-12")
    print(f"  B_4 in [{kraft_json['4']['B_lo_e12']}, {kraft_json['4']['B_hi_e12']}]e-12, beta_c(4) >= {kraft_json['4']['beta_c_lo_e12']}e-12")
    for r in t1:
        print(f"  T1 d={r['d']} |bF|={r['beta_F_str']} th<={r['theta_hi_e12']}e-12 sig>={r['sigma_elec_lo_e12']}e-12 L0={r['L0']} Fv<={r['F_vortex_L0_hi_e12']}e-12 Fe>={r['F_elec_L0_lo_e12']}e-12")
    for r in t2:
        print(f"  T2 d={r['d']} SU({r['N']}) b={r['beta_str']} h={r['h_num']}/10000 P<={r['P_hi_e12']}e-12 ceil<={r['vortex_ceil_hi_e12']}e-12 (<{r['trivial_ceil_e12']}e-12) Fe1>={r['F_elec_unit_lo_e12']}")
    for r in t3:
        print(f"  T3 2D b={r['beta_str']} A={r['A']} Fv=[{r['F_vortex_lo_e12']},{r['F_vortex_hi_e12']}]e-12 Z2>={r['F_vortex_Z2_lo_e12']}e-12 Jen>={r['jensen_ceil_lo_e12']}e-12 Fe/A=[{r['F_elec_per_A_lo_e12']},{r['F_elec_per_A_hi_e12']}]e-12 sig2D={r['sigma_2D_lo_e12']}e-12")


if __name__ == "__main__":
    main()
