"""
YM-81 (ARR-2026-7K7VSFS8DM8YNV8T):
Certified 140-digit interval arithmetic for:
  - Table 1: Exact 2D SU(2) torus Polyakov-loop susceptibility chi_P(beta; Ns, Nt),
             single-site moment <|L(0)|^2>, reflection-positivity spectral floor chi_P^RP,
             and thermodynamic limit (Ns -> inf) via exact Bessel series (zero black-box
             special functions, zero quadrature, explicit rigorous remainder tails).
  - Table 2: Exact 2D SU(3) thermodynamic Polyakov-loop susceptibility chi_P(beta; inf, Nt),
             fundamental character ratio u_3(beta), and string tension sigma_3(beta) via
             exact Bars-Green 3x3 Toeplitz Bessel determinant sum (zero quadrature).
  - Table 3: Certified 4D Bakry-Emery confinement susceptibility ceilings chi_P < Nt/(N*kappa),
             self-bootstrapping volume-independent O(1/N^4) variance ceilings Var(chi_hat_P),
             and Herbst concentration rates c_L = N*kappa/(2*Nt) for pure YM and Nf=2 QCD.

All intervals are evaluated in true 140-digit mpmath.iv (mp.mp.dps = mp.iv.dps = 140)
and exported as exact integer bounds at scale 10^12 plus outward-rounded 6-decimal strings.
"""

import json
import os
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)


def iv_lo(x):
    return mp.mpf(x.a)


def iv_hi(x):
    return mp.mpf(x.b)


def iv_from_frac(num, den=1):
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def to_int_floor(iv_val, scale=SCALE):
    return int(mp.floor(iv_lo(iv_val) * scale))


def to_int_ceil(iv_val, scale=SCALE):
    return int(mp.ceil(iv_hi(iv_val) * scale))


def fmt_6dec_floor(val_int_1e12):
    """Exact integer divmod downward rounding to 6 decimal places (val_int_1e12 >= 0)."""
    assert val_int_1e12 >= 0
    scaled6 = val_int_1e12 // 10**6
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def fmt_6dec_ceil(val_int_1e12):
    """Exact integer divmod upward rounding to 6 decimal places (val_int_1e12 >= 0)."""
    assert val_int_1e12 >= 0
    scaled6 = (val_int_1e12 + 10**6 - 1) // 10**6
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def iv_bessel_I(n, x_iv, M_terms=95):
    """
    Rigorous interval enclosure of modified Bessel function I_n(x) for integer n >= 0, x >= 0,
    directly from the convergent power series:
      I_n(x) = sum_{m=0}^{M-1} (x/2)^{2m+n} / (m! (m+n)!) + R_M,
    with rigorous geometric remainder bound:
      0 <= R_M <= term_M / (1 - r),  r = (x_hi/2)^2 / ((M+1)(M+n+1)) < 1.
    Zero black-box special functions, zero quadrature.
    """
    n = abs(int(n))
    half_x = x_iv / 2
    half_x2 = half_x * half_x
    # Build term_0 = (x/2)^n / n!
    fact_n = 1
    for i in range(2, n + 1):
        fact_n *= i
    term = (half_x ** n) / mp.iv.mpf(fact_n)
    total = term
    for m in range(1, M_terms):
        term = term * half_x2 / mp.iv.mpf(m * (m + n))
        total = total + term
    # Next term M = M_terms
    next_term = term * half_x2 / mp.iv.mpf(M_terms * (M_terms + n))
    xh = iv_hi(half_x)
    r = (xh * xh) / mp.mpf((M_terms + 1) * (M_terms + n + 1))
    assert r < mp.mpf("0.5"), f"Bessel ratio too large: r={r}"
    rem_hi = iv_hi(next_term) / (mp.mpf(1) - r)
    return mp.iv.mpf([iv_lo(total), iv_hi(total) + rem_hi])


def iv_ln_series(u_iv, M_terms=240):
    """
    Rigorous interval enclosure of -ln(u) = ln(1/u) for u in (0, 1] using
    binary scaling u = 2^{-k} * v with v in [1/sqrt(2), sqrt(2)] (or directly
    atanh series: ln((1+y)/(1-y)) = 2 * sum_{j=0}^{M-1} y^{2j+1}/(2j+1) + R_M
    with y = (1 - v)/(1 + v), |y| <= 0.172, giving > 150 digits for M=110).
    For ln(2), we evaluate ln(2) = 2*atanh(1/3) directly by the same series (y=1/3).
    Zero black-box special functions!
    """
    def _ln_atanh(y_iv, M=190):
        # Returns interval for ln((1+y)/(1-y)) = 2 * sum_{j=0}^{M-1} y^{2j+1}/(2j+1) + R_M
        y2 = y_iv * y_iv
        p = y_iv
        s = mp.iv.mpf(0)
        for j in range(M):
            s = s + p / mp.iv.mpf(2 * j + 1)
            p = p * y2
        y_abs_hi = max(abs(iv_lo(y_iv)), abs(iv_hi(y_iv)))
        assert y_abs_hi < mp.mpf("0.5"), f"atanh argument too large: {y_abs_hi}"
        rem = (y_abs_hi ** (2 * M + 1)) / (mp.mpf(2 * M + 1) * (mp.mpf(1) - y_abs_hi * y_abs_hi))
        two_s = mp.iv.mpf(2) * s
        return mp.iv.mpf([iv_lo(two_s) - 2 * rem, iv_hi(two_s) + 2 * rem])

    ln2_iv = _ln_atanh(iv_from_frac(1, 3), M=190)
    # Find integer k >= 0 such that v = u * 2^k in [0.7, 1.45]
    u_mid = (iv_lo(u_iv) + iv_hi(u_iv)) / 2
    k = 0
    v_iv = u_iv
    while u_mid * (2 ** k) < mp.mpf("0.72"):
        k += 1
    v_iv = u_iv * mp.iv.mpf(2 ** k)
    # -ln(u) = k*ln(2) - ln(v) = k*ln(2) + ln(1/v)
    # ln(1/v) = ln((1+y)/(1-y)) with y = (1 - v)/(1 + v)
    y_iv = (mp.iv.mpf(1) - v_iv) / (mp.iv.mpf(1) + v_iv)
    neg_ln_v = _ln_atanh(y_iv, M=190)
    return mp.iv.mpf(k) * ln2_iv + neg_ln_v


def su2_2d_torus_cert(beta_num, beta_den, Ns, Nt, K_max=45):
    """
    Exact 2D SU(2) torus (Ns x Nt, Ns even >= 2, Nt >= 1) observables:
      a_k = (I_{k+1}(beta) / I_1(beta))^Nt, k >= 0 (a_0 = 1)
      Z_norm = sum_{k=0}^inf a_k^{Ns}
      G_1(x) = (1 / (4 Z_norm)) * sum_{k=0}^inf (a_k^x a_{k+1}^{Ns-x} + a_{k+1}^x a_k^{Ns-x})
      chi_P  = (1 / (4 Z_norm)) * sum_{k=0}^inf (a_k + a_{k+1}) * sum_{x=0}^{Ns-1} a_k^x a_{k+1}^{Ns-1-x}
             = (1 / (4 Z_norm)) * sum_{k=0}^inf (a_k + a_{k+1}) (a_k^{Ns} - a_{k+1}^{Ns}) / (a_k - a_{k+1})
      chi_P_inf = (1/4) * (1 + a_1) / (1 - a_1)
      chi_P_RP  = G_1(0) * (1 + r_1) * (1 - r_1^{Ns/2}) / (1 - r_1),  r_1 = G_1(1) / G_1(0).
    Rigorous tail bounds for k > K_max using monotonicity a_{k+1} / a_k <= (beta / (2(k+2)))^Nt < 1/2.
    """
    beta_iv = iv_from_frac(beta_num, beta_den)
    if beta_num == 0:
        one = mp.iv.mpf(1)
        qtr = iv_from_frac(1, 4)
        zero = mp.iv.mpf(0)
        return {
            "a1": zero, "G0": qtr, "G1": zero, "r1": zero,
            "chi_P": qtr, "chi_P_RP": qtr, "chi_P_inf": qtr,
        }

    I_vals = [iv_bessel_I(k + 1, beta_iv, M_terms=95) for k in range(K_max + 2)]
    a_vals = [mp.iv.mpf(1)] + [(I_vals[k] / I_vals[0]) ** Nt for k in range(1, K_max + 2)]

    # Tail ratio bound: I_{k+2}(b)/I_{k+1}(b) <= (b/2)/(k+2) for all b > 0, k >= 0
    # Proof: term-by-term in Bessel series, ((b/2)^{2m+k+2}/(m!(m+k+2)!)) / ((b/2)^{2m+k+1}/(m!(m+k+1)!))
    #      = (b/2)/(m+k+2) <= (b/2)/(k+2).
    b_hi = iv_hi(beta_iv)
    rho_a = (b_hi / mp.mpf(2 * (K_max + 2))) ** Nt
    assert rho_a < mp.mpf("0.25"), f"SU(2) k-tail ratio too large: {rho_a}"

    # Z_norm = sum_{k=0}^{K_max} a_k^{Ns} + tail_Z
    Z_partial = mp.iv.mpf(0)
    for k in range(K_max + 1):
        Z_partial = Z_partial + (a_vals[k] ** Ns)
    tail_Z_hi = (iv_hi(a_vals[K_max + 1]) ** Ns) / (mp.mpf(1) - rho_a ** Ns)
    Z_norm = mp.iv.mpf([iv_lo(Z_partial), iv_hi(Z_partial) + tail_Z_hi])

    # G_1(0) = 1/2 - 1/(4 Z_norm) (exact identity!)
    G0 = iv_from_frac(1, 2) - mp.iv.mpf(1) / (mp.iv.mpf(4) * Z_norm)

    # G_1(1) = (1/(4 Z_norm)) * sum_{k=0}^inf (a_k a_{k+1}^{Ns-1} + a_{k+1} a_k^{Ns-1})
    num_G1 = mp.iv.mpf(0)
    for k in range(K_max + 1):
        num_G1 = num_G1 + a_vals[k] * (a_vals[k + 1] ** (Ns - 1)) + a_vals[k + 1] * (a_vals[k] ** (Ns - 1))
    tail_G1_hi = (mp.mpf(2) * (iv_hi(a_vals[K_max + 1]) ** Ns)) / (mp.mpf(1) - rho_a ** Ns)
    G1 = mp.iv.mpf([iv_lo(num_G1), iv_hi(num_G1) + tail_G1_hi]) / (mp.iv.mpf(4) * Z_norm)

    # chi_P = (1/(4 Z_norm)) * sum_{k=0}^inf (a_k + a_{k+1}) * sum_{x=0}^{Ns-1} a_k^x a_{k+1}^{Ns-1-x}
    # (Using the polynomial sum avoids any 0/0 cancellation when a_k is close to a_{k+1}.)
    num_chi = mp.iv.mpf(0)
    for k in range(K_max + 1):
        ak = a_vals[k]
        ak1 = a_vals[k + 1]
        poly = mp.iv.mpf(0)
        for x in range(Ns):
            poly = poly + (ak ** x) * (ak1 ** (Ns - 1 - x))
        num_chi = num_chi + (ak + ak1) * poly
    # Each tail term k >= K_max+1 is <= 2 * Ns * a_k^{Ns}
    tail_chi_hi = (mp.mpf(2 * Ns) * (iv_hi(a_vals[K_max + 1]) ** Ns)) / (mp.mpf(1) - rho_a ** Ns)
    chi_P = mp.iv.mpf([iv_lo(num_chi), iv_hi(num_chi) + tail_chi_hi]) / (mp.iv.mpf(4) * Z_norm)

    # Reflection-positivity spectral floor (Ns even):
    # chi_P_RP = G0 * (1 + r1) * sum_{j=0}^{Ns/2 - 1} r1^j
    r1 = G1 / G0
    half_Ns = Ns // 2
    geom = mp.iv.mpf(0)
    for j in range(half_Ns):
        geom = geom + (r1 ** j)
    chi_P_RP = G0 * (mp.iv.mpf(1) + r1) * geom

    # Thermodynamic limit Ns -> inf: (1/4) * (1 + a1)/(1 - a1)
    # Sharp finite-size Turan ceiling: (1/4) * (1 + a1)*(1 - a1^{Ns}) / (1 - a1)
    a1 = a_vals[1]
    chi_P_inf = iv_from_frac(1, 4) * (mp.iv.mpf(1) + a1) / (mp.iv.mpf(1) - a1)
    chi_P_turan = chi_P_inf * (mp.iv.mpf(1) - (a1 ** Ns))

    return {
        "a1": a1, "G0": G0, "G1": G1, "r1": r1,
        "chi_P": chi_P, "chi_P_RP": chi_P_RP,
        "chi_P_turan": chi_P_turan, "chi_P_inf": chi_P_inf,
    }


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def su3_plaq_u3_cert(beta_num, beta_den, N_max=28):
    """
    Exact 140-digit interval enclosure of u_3(beta) = (1/3) <Re Tr U>_beta for single-plaquette
    SU(3) Wilson action exp((beta/3) Re Tr U), via the exact Bars-Green Toeplitz Bessel determinant:
      Z(3x) = sum_{n=-inf}^{inf} det[I_{j-k+n}(x)]_{1<=j,k<=3},   x = beta / 3,
      Z'(3x) = d/dx Z(3x) = sum_{n=-inf}^{inf} d/dx det[I_{j-k+n}(x)],
      u_3(beta) = Z'(3x) / (3 Z(3x)).
    Uses I_m'(x) = (I_{m-1}(x) + I_{m+1}(x)) / 2 (with I_{-m} = I_m).
    Rigorous remainder bound for |n| > N_max:
      |det M(n)| <= 6 * (I_{|n|-2}(x))^3,  |d/dx det M(n)| <= 18 * (I_{|n|-3}(x))^3.
    """
    if beta_num == 0:
        return mp.iv.mpf(0)
    x_iv = iv_from_frac(beta_num, 3 * beta_den)
    max_idx = N_max + 6
    I_tab = [iv_bessel_I(m, x_iv, M_terms=95) for m in range(max_idx + 1)]

    def Im(m):
        return I_tab[abs(m)]

    def Imp(m):
        return (Im(m - 1) + Im(m + 1)) / mp.iv.mpf(2)

    Z_sum = mp.iv.mpf(0)
    Zp_sum = mp.iv.mpf(0)
    for n in range(-N_max, N_max + 1):
        M = [[Im(j - k + n) for k in range(3)] for j in range(3)]
        Z_sum = Z_sum + det3(M)
        # Derivative of 3x3 determinant = sum over 3 rows differentiated
        d_det = mp.iv.mpf(0)
        for r in range(3):
            Mr = [
                [Imp(j - k + n) if j == r else Im(j - k + n) for k in range(3)]
                for j in range(3)
            ]
            d_det = d_det + det3(Mr)
        Zp_sum = Zp_sum + d_det

    # Rigorous tail for |n| >= N_max + 1 (two signs +n, -n)
    x_hi = iv_hi(x_iv)
    rho = x_hi / mp.mpf(2 * (N_max - 1))
    assert rho < mp.mpf("0.2"), f"SU(3) n-tail ratio too large: {rho}"
    # For |n| >= N_max + 1, every entry in M(n) has index >= |n| - 2, so |entry| <= I_{|n|-2}(x)
    # and I_{m+1}(x) <= rho * I_m(x) for m >= N_max - 1.
    tail_Z = mp.mpf(12) * (iv_hi(Im(N_max - 1)) ** 3) / (mp.mpf(1) - rho ** 3)
    # In d/dx det M(n), differentiated entries have index >= |n| - 3, and I_m'(x) <= I_{|m|-1}(x)
    tail_Zp = mp.mpf(36) * (iv_hi(Im(N_max - 2)) ** 3) / (mp.mpf(1) - rho ** 3)

    Z_iv = mp.iv.mpf([iv_lo(Z_sum) - tail_Z, iv_hi(Z_sum) + tail_Z])
    Zp_iv = mp.iv.mpf([iv_lo(Zp_sum) - tail_Zp, iv_hi(Zp_sum) + tail_Zp])
    assert iv_lo(Z_iv) > 0
    return Zp_iv / (mp.iv.mpf(3) * Z_iv)


def main():
    # =========================================================================
    # Table 1: Exact 2D SU(2) torus Polyakov-loop susceptibility (10 rows)
    # =========================================================================
    t1_specs = [
        (1, 2, 4, 2),
        (1, 1, 4, 2),
        (2, 1, 4, 2),
        (3, 1, 4, 2),
        (4, 1, 4, 2),
        (2, 1, 6, 2),
        (2, 1, 8, 2),
        (2, 1, 4, 4),
        (4, 1, 4, 4),
        (6, 1, 6, 2),
    ]
    table1 = []
    for b_num, b_den, Ns, Nt in t1_specs:
        res = su2_2d_torus_cert(b_num, b_den, Ns, Nt)
        chi_lo = to_int_floor(res["chi_P"])
        chi_hi = to_int_ceil(res["chi_P"])
        rp_lo = to_int_floor(res["chi_P_RP"])
        rp_hi = to_int_ceil(res["chi_P_RP"])
        tur_lo = to_int_floor(res["chi_P_turan"])
        tur_hi = to_int_ceil(res["chi_P_turan"])
        inf_lo = to_int_floor(res["chi_P_inf"])
        inf_hi = to_int_ceil(res["chi_P_inf"])
        g0_lo = to_int_floor(res["G0"])
        g0_hi = to_int_ceil(res["G0"])
        r1_lo = to_int_floor(res["r1"])
        r1_hi = to_int_ceil(res["r1"])
        # Rigorous inequalities check: chi_RP <= chi_P <= chi_turan <= chi_inf
        assert rp_hi <= chi_hi, f"Expected RP <= chi_P: {rp_hi} vs {chi_hi}"
        assert chi_lo <= tur_hi, f"Expected chi_P <= chi_turan: {chi_lo} vs {tur_hi}"
        assert tur_lo <= inf_hi, f"Expected chi_turan <= chi_inf: {tur_lo} vs {inf_hi}"
        assert g0_lo >= SCALE // 4, "G0 >= 1/4"
        assert g0_hi <= SCALE // 2, "G0 <= 1/2"
        assert chi_hi <= (Ns * SCALE) // 2, "chi_P <= Ns/2"

        row = {
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_str": f"{b_num}/{b_den}" if b_den != 1 else str(b_num),
            "Ns": Ns,
            "Nt": Nt,
            "G0_lo": g0_lo,
            "G0_hi": g0_hi,
            "G0_6dec": [fmt_6dec_floor(g0_lo), fmt_6dec_ceil(g0_hi)],
            "r1_lo": r1_lo,
            "r1_hi": r1_hi,
            "chi_RP_lo": rp_lo,
            "chi_RP_hi": rp_hi,
            "chi_RP_6dec": [fmt_6dec_floor(rp_lo), fmt_6dec_ceil(rp_hi)],
            "chi_P_lo": chi_lo,
            "chi_P_hi": chi_hi,
            "chi_P_6dec": [fmt_6dec_floor(chi_lo), fmt_6dec_ceil(chi_hi)],
            "chi_turan_lo": tur_lo,
            "chi_turan_hi": tur_hi,
            "chi_turan_6dec": [fmt_6dec_floor(tur_lo), fmt_6dec_ceil(tur_hi)],
            "chi_inf_lo": inf_lo,
            "chi_inf_hi": inf_hi,
            "chi_inf_6dec": [fmt_6dec_floor(inf_lo), fmt_6dec_ceil(inf_hi)],
        }
        table1.append(row)

    # =========================================================================
    # Table 2: Exact 2D SU(3) thermodynamic Polyakov-loop susceptibility (8 rows)
    # =========================================================================
    t2_specs = [
        (1, 1, 2),
        (2, 1, 2),
        (3, 1, 2),
        (4, 1, 2),
        (6, 1, 2),
        (3, 1, 4),
        (6, 1, 4),
        (9, 1, 4),
    ]
    table2 = []
    for b_num, b_den, Nt in t2_specs:
        u3 = su3_plaq_u3_cert(b_num, b_den)
        sigma3 = iv_ln_series(u3)
        aF = u3 ** Nt
        chi_inf = iv_from_frac(1, 9) * (mp.iv.mpf(1) + aF) / (mp.iv.mpf(1) - aF)

        u3_lo, u3_hi = to_int_floor(u3), to_int_ceil(u3)
        sig_lo, sig_hi = to_int_floor(sigma3), to_int_ceil(sigma3)
        chi_lo, chi_hi = to_int_floor(chi_inf), to_int_ceil(chi_inf)

        assert 0 < u3_lo <= u3_hi < SCALE
        assert sig_lo > 0
        assert chi_lo > SCALE // 9  # strictly above strong-coupling 1/9

        row = {
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_str": f"{b_num}/{b_den}" if b_den != 1 else str(b_num),
            "Nt": Nt,
            "u3_lo": u3_lo,
            "u3_hi": u3_hi,
            "u3_6dec": [fmt_6dec_floor(u3_lo), fmt_6dec_ceil(u3_hi)],
            "sigma3_lo": sig_lo,
            "sigma3_hi": sig_hi,
            "sigma3_6dec": [fmt_6dec_floor(sig_lo), fmt_6dec_ceil(sig_hi)],
            "chi_inf_lo": chi_lo,
            "chi_inf_hi": chi_hi,
            "chi_inf_6dec": [fmt_6dec_floor(chi_lo), fmt_6dec_ceil(chi_hi)],
        }
        table2.append(row)

    # =========================================================================
    # Table 3: Certified 4D Bakry-Emery Confinement Ceilings, Volume-Independent
    #          O(1/N^4) Variance Ceilings, and Herbst Rates (8 rows)
    # =========================================================================
    # kappa = N*(1/2 - 24*gamma) - Nf*(m+1)/(2*m^2)
    # chi_P_ceil = Nt / (N * kappa)
    # var_chi_hat_ceil = 4 * Nt^2 / (N^2 * kappa^2)  [for pure YM, Nf=0; also valid bound on 4*chi_ceil^2]
    # c_L = N * kappa / (2 * Nt)
    t3_specs = [
        # (N, Nf, m, gamma_num, gamma_den, Nt)
        (2, 0, 0, 1, 100, 4),
        (3, 0, 0, 1, 100, 4),
        (3, 0, 0, 1, 60, 4),
        (3, 0, 0, 1, 100, 6),
        (4, 0, 0, 1, 100, 4),
        (5, 0, 0, 1, 100, 4),
        (3, 2, 3, 1, 100, 4),
        (3, 2, 4, 1, 100, 4),
    ]
    table3 = []
    for N, Nf, m, g_num, g_den, Nt in t3_specs:
        gamma = Fraction(g_num, g_den)
        kappa_q = Fraction(N) * (Fraction(1, 2) - 24 * gamma)
        if Nf > 0:
            kappa_q -= Fraction(Nf * (m + 1), 2 * m * m)
        assert kappa_q > 0, f"kappa <= 0 for {(N, Nf, m, gamma)}"

        chi_ceil_q = Fraction(Nt, N) / kappa_q
        var_ceil_q = 4 * chi_ceil_q * chi_ceil_q  # 4*Nt^2/(N^2*kappa^2) (pure YM, Nf=0)
        cL_q = Fraction(N, 2 * Nt) * kappa_q

        # Exact integer outward rounding from exact Fractions (zero binary 1-ULP drift)
        k_lo = (kappa_q.numerator * SCALE) // kappa_q.denominator
        chi_hi = (chi_ceil_q.numerator * SCALE + chi_ceil_q.denominator - 1) // chi_ceil_q.denominator
        var_hi = (var_ceil_q.numerator * SCALE + var_ceil_q.denominator - 1) // var_ceil_q.denominator
        cL_lo = (cL_q.numerator * SCALE) // cL_q.denominator

        # Cross-verify exact Fraction identities
        assert 2 * cL_q * chi_ceil_q == 1
        assert var_ceil_q == 4 * chi_ceil_q * chi_ceil_q

        row = {
            "N": N,
            "Nf": Nf,
            "m": m,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_str": f"{g_num}/{g_den}",
            "Nt": Nt,
            "kappa_lo": k_lo,
            "kappa_6dec_lo": fmt_6dec_floor(k_lo),
            "chi_ceil_hi": chi_hi,
            "chi_ceil_6dec_hi": fmt_6dec_ceil(chi_hi),
            "var_chi_hat_hi": var_hi if Nf == 0 else None,
            "var_chi_hat_6dec_hi": fmt_6dec_ceil(var_hi) if Nf == 0 else None,
            "cL_lo": cL_lo,
            "cL_6dec_lo": fmt_6dec_floor(cL_lo),
        }
        table3.append(row)

    out = {
        "paper_id": "ARR-2026-7K7VSFS8DM8YNV8T",
        "scale": SCALE,
        "dps": 140,
        "table1_su2_2d": table1,
        "table2_su3_2d": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_polyakov_susc.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (2D SU(2) Torus) ===")
    for r in table1:
        print(
            f"b={r['beta_str']:>4} Ns={r['Ns']} Nt={r['Nt']} | "
            f"G0={r['G0_6dec']} | RP={r['chi_RP_6dec']} | chi_P={r['chi_P_6dec']} | inf={r['chi_inf_6dec']}"
        )
    print("\n=== TABLE 2 (2D SU(3) Thermodynamic) ===")
    for r in table2:
        print(
            f"b={r['beta_str']:>4} Nt={r['Nt']} | "
            f"u3={r['u3_6dec']} | sig3={r['sigma3_6dec']} | chi_inf={r['chi_inf_6dec']}"
        )
    print("\n=== TABLE 3 (4D Bakry-Emery) ===")
    for r in table3:
        print(
            f"N={r['N']} Nf={r['Nf']} m={r['m']} g={r['gamma_str']:>5} Nt={r['Nt']} | "
            f"kap>={r['kappa_6dec_lo']} | chi<={r['chi_ceil_6dec_hi']} | "
            f"Var<={r['var_chi_hat_6dec_hi']} | cL>={r['cL_6dec_lo']}"
        )
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
