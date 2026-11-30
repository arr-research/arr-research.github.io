"""
YM-86 (ARR-2026-7QJ1HPN56J8JN92P):
Certified 140-digit interval arithmetic (mp.mp.dps = mp.iv.dps = 140, ZERO black-box special
functions, ZERO quadrature — convergent Bessel/Bars-Green power series with explicit rigorous
factorial remainder tails!) for:
  - Table 1: Exact 2D SU(2) finite-torus (T_L^2) plaquette expectation P(beta; L), single-plaquette
             variance Var(P), off-diagonal topological connected correlator C_{pp}(beta; L) = Var_{w_R}(c_R'/c_R),
             and global plaquette susceptibility chi_P^{2D}(beta; L) = Var(P) + (L^2 - 1) C_{pp} (10 rows).
  - Table 2: Exact 2D SU(3) thermodynamic (L -> inf) plaquette P_inf(beta) = u_3(beta), exact
             plaquette susceptibility chi_P^{2D, SU(3)}(beta) = d/dbeta u_3(beta) via Bars-Green
             Toeplitz Bessel determinant, and comparison against SU(2) infinite-volume susceptibility (8 rows).
  - Table 3: Certified 4D Bakry-Emery scalar 0++ glueball variance ceilings G_{0++}(0) <= 16/(3 N kappa_QCD),
             0++ susceptibility ceiling chi_{0++} <= 16/(3 N kappa_QCD), two-slice correlator estimator
             variance ceiling V Var(C_hat_{0++}(t)) <= 64/(3 N kappa_QCD), and Herbst rates (exact rational
             arithmetic with integer floor/ceil!) (8 rows).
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
    scaled6 = val_int_1e12 // 10**6
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def fmt_6dec_ceil(val_int_1e12):
    scaled6 = (val_int_1e12 + 10**6 - 1) // 10**6
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def iv_besseli(n, x_iv, K=90):
    """Certified 140-digit modified Bessel function I_n(x) for n >= 0, x > 0 with rigorous tail."""
    n = abs(int(n))
    half_x = x_iv / mp.iv.mpf(2)
    hx2 = half_x * half_x
    # term_0 = (x/2)^n / n!
    fact_n = mp.mpf(1)
    for j in range(2, n + 1):
        fact_n *= j
    term = (half_x ** n) / mp.iv.mpf(fact_n)
    acc = term
    for k in range(1, K):
        term = term * hx2 / mp.iv.mpf(k * (k + n))
        acc = acc + term
    # Rigorous geometric tail bound: next_term / (1 - r) where r = (x/2)^2 / (K*(K+n)) < 1/2
    next_hi = iv_hi(term) * iv_hi(hx2) / (mp.mpf(K) * mp.mpf(K + n))
    r_hi = iv_hi(hx2) / (mp.mpf(K) * mp.mpf(K + n))
    assert r_hi < mp.mpf("0.5")
    rem = next_hi / (mp.mpf(1) - r_hi)
    return acc + mp.iv.mpf([0, rem])


def su2_c_and_derivs(k, beta_iv):
    """
    For SU(2) irrep j = k/2 (k >= 0, d = k + 1):
      c_k(beta) = (2(k+1)/beta) I_{k+1}(beta)   [since int_{SU(2)} e^{beta cos theta} chi_j dU = (2j+1) 2/beta I_{2j+1}(beta)]
      WAIT: check exact normalization!
      chi_j(theta) = sin((k+1)theta)/sin(theta), Haar = (2/pi) sin^2(theta) dtheta on [0, pi].
      c_k(beta) = (2/pi) int_0^pi e^{beta cos theta} sin((k+1)theta) sin(theta) dtheta
                = (1/pi) int_0^pi e^{beta cos theta} [cos(k theta) - cos((k+2)theta)] dtheta
                = I_k(beta) - I_{k+2}(beta) = (2(k+1)/beta) I_{k+1}(beta) !
      Differentiating w.r.t. beta using I'_m = (I_{m-1} + I_{m+1})/2:
      c'_k(beta)  = (1/2) [ (I_{k-1} + I_{k+1}) - (I_{k+1} + I_{k+3}) ] = (I_{|k-1|} - I_{k+3}) / 2 !
      c''_k(beta) = (1/4) [ I_{|k-2|} + I_k - I_{k+2} - I_{k+4} ]   (with I_{-m} = I_m)!
      Check k=0: c_0 = I_0 - I_2 = (2/beta) I_1;
                 c'_0 = (I_1 - I_3)/2 = I'_0 - I'_2;
                 c''_0 = (I_2 + I_0 - I_2 - I_4)/4? Wait: d/dbeta (I_1 - I_3)/2 = ((I_0 + I_2) - (I_2 + I_4))/4 = (I_0 - I_4)/4!
                 Check general k: d/dbeta (I_{k-1} - I_{k+3})/2 = (I_{|k-2|} + I_k - I_{k+2} - I_{k+4})/4!
                 Check k=0: I_{|-2|} + I_0 - I_2 - I_4 = I_2 + I_0 - I_2 - I_4 = I_0 - I_4! EXACT!!
                 Check k=1: c'_1 = (I_0 - I_4)/2; d/dbeta = (2 I_1 - I_3 - I_5)/4 = (I_1 + I_1 - I_3 - I_5)/4 = (I_{|-1|} + I_1 - I_3 - I_5)/4! EXACT!!
    """
    I_km2 = iv_besseli(abs(k - 2), beta_iv)
    I_km1 = iv_besseli(abs(k - 1), beta_iv)
    I_k = iv_besseli(k, beta_iv)
    I_kp2 = iv_besseli(k + 2, beta_iv)
    I_kp3 = iv_besseli(k + 3, beta_iv)
    I_kp4 = iv_besseli(k + 4, beta_iv)

    ck = I_k - I_kp2
    ckp = (I_km1 - I_kp3) / mp.iv.mpf(2)
    ckpp = (I_km2 + I_k - I_kp2 - I_kp4) / mp.iv.mpf(4)
    return ck, ckp, ckpp


def exact_2d_su2_plaquette_corr(beta_num, beta_den, L, K_irrep=30):
    """
    Exact 2D SU(2) finite-torus (A = L^2) plaquette expectation P(beta; L),
    single-plaquette variance Var(P), off-diagonal connected correlator C_{pp}(beta; L),
    and global plaquette susceptibility chi_P^{2D}(beta; L) = Var(P) + (A - 1) C_{pp}.
    """
    beta_iv = iv_from_frac(beta_num, beta_den)
    A = L * L
    # Divide all c_k by c_0 so u_k = c_k / ((k+1) c_0) <= 1, keeping powers well-scaled!
    # Wait: Z = sum_{k>=0} (k+1)^2 * (c_k / (k+1))^A = sum_{k>=0} (k+1)^{2-A} c_k^A !!
    # WAIT A SECOND! CHECK THE GENUS-1 TORUS WEIGHT!
    # On T^2 (chi = 0), Z = sum_R (c_R / d_R)^A = sum_{k>=0} (c_k / (k+1))^A !
    # Let f_k(beta) := c_k(beta) / (k + 1) = (2/beta) I_{k+1}(beta) !
    # CHECK: f_k'(beta) / f_k(beta) = c_k'(beta) / c_k(beta), and f_k''/f_k = c_k''/c_k!
    # So Z_T2(beta) = sum_{k>=0} f_k(beta)^A !
    # Normalize by f_0(beta)^A: let u_k = f_k / f_0 = I_{k+1}(beta) / I_1(beta)!
    c0, c0p, c0pp = su2_c_and_derivs(0, beta_iv)
    f0 = c0  # since k+1 = 1

    # Compute sums:
    # Z_norm = sum u_k^A
    # S1     = sum u_k^A * (c'_k / c_k)      => P = S1 / Z_norm
    # S2_d   = sum u_k^A * (c''_k / c_k)     => <P_p^2> = S2_d / Z_norm
    # S2_o   = sum u_k^A * (c'_k / c_k)^2    => <P_{p1} P_{p2}> = S2_o / Z_norm
    Z_norm = mp.iv.mpf(0)
    S1 = mp.iv.mpf(0)
    S2_d = mp.iv.mpf(0)
    S2_o = mp.iv.mpf(0)
    for k in range(K_irrep):
        ck, ckp, ckpp = su2_c_and_derivs(k, beta_iv)
        fk = ck / mp.iv.mpf(k + 1)
        uk = fk / f0
        ukA = uk ** A
        r1 = ckp / ck
        r2 = ckpp / ck
        Z_norm = Z_norm + ukA
        S1 = S1 + ukA * r1
        S2_d = S2_d + ukA * r2
        S2_o = S2_o + ukA * r1 * r1

    # Rigorous tail for k >= K_irrep:
    # Since I_{k+1}(beta) <= (beta/2)^{k+1} / (k+1)! * e^{beta^2/4}, u_k <= ((beta/2)^k / (k+1)!) * (beta/2 / I_1(beta)) * e^{beta^2/4}
    # Even simpler: I_{k+1}(beta) / I_k(beta) < beta / (2 k) for all k >= 1, so for k >= K_irrep, u_k <= u_{K-1} * q^{k-(K-1)}
    I_K = iv_besseli(K_irrep, beta_iv)
    I_1 = iv_besseli(1, beta_iv)
    u_last_hi = iv_hi(I_K / I_1)
    q_hi = iv_hi(beta_iv) / (2 * K_irrep)
    assert q_hi < mp.mpf("0.5")
    tail_Z = (u_last_hi ** A) / (mp.mpf(1) - q_hi ** A)
    # Rigorous bound: |c'_k|, |c''_k| <= (k+1) c_0 => |c'_k/c_k|, |c''_k/c_k| <= 1/u_k,
    # so u_k^A |c'_k/c_k| <= u_k^{A-1} and u_k^A (c'_k/c_k)^2 <= u_k^{A-2} (with A = L^2 >= 4).
    tail_1 = (u_last_hi ** (A - 1)) / (mp.mpf(1) - q_hi ** (A - 1))
    tail_2 = (u_last_hi ** (A - 2)) / (mp.mpf(1) - q_hi ** (A - 2))
    Z_norm = Z_norm + mp.iv.mpf([0, tail_Z])
    S1 = S1 + mp.iv.mpf([-tail_1, tail_1])
    S2_d = S2_d + mp.iv.mpf([-tail_1, tail_1])
    S2_o = S2_o + mp.iv.mpf([0, tail_2])

    P = S1 / Z_norm
    var_p = S2_d / Z_norm - P * P
    c_pp = S2_o / Z_norm - P * P
    chi_p = var_p + mp.iv.mpf(A - 1) * c_pp
    assert iv_lo(var_p) > 0 and iv_lo(c_pp) >= 0 and iv_lo(chi_p) > 0
    return {"P": P, "var_p": var_p, "c_pp": c_pp, "chi_p": chi_p}


def su3_bars_green_Z_Zp_Zpp(beta_iv, N_sum=35):
    """
    Certified 140-digit Bars-Green Toeplitz Bessel determinant for SU(3):
      Z(3x) = sum_{n=-inf}^{inf} det [ I_{|j-k+n|}(x) ]_{1<=j,k<=3}   at x = beta / 3
    with exact analytic 1st and 2nd derivatives w.r.t. x via I'_m = (I_{|m-1|} + I_{m+1})/2
    and I''_m = (I_{|m-2|} + 2 I_m + I_{m+2})/4!
    Then:
      P_inf^{SU(3)}(beta) = u_3(beta) = Z'(3x) / (3 Z(3x))
      chi_P^{2D, SU(3)}(beta) = d/dbeta u_3(beta) = (1/9) [ Z''(3x)/Z(3x) - (Z'(3x)/Z(3x))^2 ]!
    """
    x = beta_iv / mp.iv.mpf(3)
    # Precompute I_m(x) for m = 0..N_sum+6
    I_tbl = [iv_besseli(m, x, K=85) for m in range(N_sum + 7)]

    def get_I(m):
        return I_tbl[abs(m)]

    def get_Ip(m):
        return (get_I(m - 1) + get_I(m + 1)) / mp.iv.mpf(2)

    def get_Ipp(m):
        return (get_I(m - 2) + mp.iv.mpf(2) * get_I(m) + get_I(m + 2)) / mp.iv.mpf(4)

    def det3(M):
        return (
            M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        )

    Z = mp.iv.mpf(0)
    Zp = mp.iv.mpf(0)
    Zpp = mp.iv.mpf(0)
    for n in range(-N_sum, N_sum + 1):
        A = [[get_I(j - k + n) for k in range(3)] for j in range(3)]
        Ap = [[get_Ip(j - k + n) for k in range(3)] for j in range(3)]
        App = [[get_Ipp(j - k + n) for k in range(3)] for j in range(3)]
        Z = Z + det3(A)
        # First derivative of det3 by row rule:
        d1 = (
            det3([Ap[0], A[1], A[2]])
            + det3([A[0], Ap[1], A[2]])
            + det3([A[0], A[1], Ap[2]])
        )
        Zp = Zp + d1
        # Second derivative of det3 by row rule:
        d2 = (
            det3([App[0], A[1], A[2]])
            + det3([A[0], App[1], A[2]])
            + det3([A[0], A[1], App[2]])
            + mp.iv.mpf(2) * (
                det3([Ap[0], Ap[1], A[2]])
                + det3([Ap[0], A[1], Ap[2]])
                + det3([A[0], Ap[1], Ap[2]])
            )
        )
        Zpp = Zpp + d2

    # Rigorous tail for |n| > N_sum:
    # Each term |det3(A_n)| <= 6 * I_{N_sum - 1}(x)^3 (and derivatives bounded by same factor with 3x and 9x)
    I_tail_hi = iv_hi(I_tbl[N_sum - 1])
    q_hi = iv_hi(x) / (2 * (N_sum - 1))
    assert q_hi < mp.mpf("0.2")
    rem_Z = 2 * 6 * (I_tail_hi ** 3) / (mp.mpf(1) - q_hi ** 3)
    rem_Zp = 3 * rem_Z
    rem_Zpp = 9 * rem_Z
    Z = Z + mp.iv.mpf([-rem_Z, rem_Z])
    Zp = Zp + mp.iv.mpf([-rem_Zp, rem_Zp])
    Zpp = Zpp + mp.iv.mpf([-rem_Zpp, rem_Zpp])

    u3 = Zp / (mp.iv.mpf(3) * Z)
    chi_su3 = (Zpp / Z - (Zp / Z) ** 2) / mp.iv.mpf(9)
    assert iv_lo(u3) > 0 and iv_lo(chi_su3) > 0
    return u3, chi_su3


def exact_2d_su2_thermo(beta_iv):
    """Exact 2D SU(2) thermodynamic P_inf = I_2/I_1 = c'_0/c_0 and chi_P = d/dbeta P_inf."""
    c0, c0p, c0pp = su2_c_and_derivs(0, beta_iv)
    P_inf = c0p / c0
    chi_inf = c0pp / c0 - P_inf * P_inf
    return P_inf, chi_inf


def main():
    # =========================================================================
    # Table 1: Exact 2D SU(2) finite-torus plaquette variance & C_pp (10 rows)
    # =========================================================================
    t1_specs = [
        (1, 1, 2),
        (2, 1, 2),
        (4, 1, 2),
        (1, 1, 4),
        (2, 1, 4),
        (4, 1, 4),
        (6, 1, 4),
        (4, 1, 6),
        (6, 1, 6),
        (8, 1, 6),
    ]
    table1 = []
    for b_num, b_den, L in t1_specs:
        r = exact_2d_su2_plaquette_corr(b_num, b_den, L)
        p_lo, p_hi = to_int_floor(r["P"]), to_int_ceil(r["P"])
        v_lo, v_hi = to_int_floor(r["var_p"]), to_int_ceil(r["var_p"])
        c_lo, c_hi = to_int_floor(r["c_pp"]), to_int_ceil(r["c_pp"])
        x_lo, x_hi = to_int_floor(r["chi_p"]), to_int_ceil(r["chi_p"])
        table1.append({
            "beta_num": b_num, "beta_den": b_den,
            "beta_str": str(b_num) if b_den == 1 else f"{b_num}/{b_den}",
            "L": L,
            "P_lo": p_lo, "P_hi": p_hi,
            "P_6dec": [fmt_6dec_floor(p_lo), fmt_6dec_ceil(p_hi)],
            "var_lo": v_lo, "var_hi": v_hi,
            "var_6dec": [fmt_6dec_floor(v_lo), fmt_6dec_ceil(v_hi)],
            "cpp_lo": c_lo, "cpp_hi": c_hi,
            "cpp_6dec": [fmt_6dec_floor(c_lo), fmt_6dec_ceil(c_hi)],
            "chi_lo": x_lo, "chi_hi": x_hi,
            "chi_6dec": [fmt_6dec_floor(x_lo), fmt_6dec_ceil(x_hi)],
        })

    # =========================================================================
    # Table 2: Exact 2D thermodynamic SU(3) Bars-Green vs SU(2) (8 rows)
    # =========================================================================
    t2_betas = [(1, 1), (2, 1), (3, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1)]
    table2 = []
    for b_num, b_den in t2_betas:
        b_iv = iv_from_frac(b_num, b_den)
        u3, chi3 = su3_bars_green_Z_Zp_Zpp(b_iv)
        u2, chi2 = exact_2d_su2_thermo(b_iv)
        u3_lo, u3_hi = to_int_floor(u3), to_int_ceil(u3)
        x3_lo, x3_hi = to_int_floor(chi3), to_int_ceil(chi3)
        u2_lo, u2_hi = to_int_floor(u2), to_int_ceil(u2)
        x2_lo, x2_hi = to_int_floor(chi2), to_int_ceil(chi2)
        table2.append({
            "beta_num": b_num, "beta_den": b_den,
            "beta_str": str(b_num),
            "u3_lo": u3_lo, "u3_hi": u3_hi,
            "u3_6dec": [fmt_6dec_floor(u3_lo), fmt_6dec_ceil(u3_hi)],
            "chi3_lo": x3_lo, "chi3_hi": x3_hi,
            "chi3_6dec": [fmt_6dec_floor(x3_lo), fmt_6dec_ceil(x3_hi)],
            "u2_lo": u2_lo, "u2_hi": u2_hi,
            "u2_6dec": [fmt_6dec_floor(u2_lo), fmt_6dec_ceil(u2_hi)],
            "chi2_lo": x2_lo, "chi2_hi": x2_hi,
            "chi2_6dec": [fmt_6dec_floor(x2_lo), fmt_6dec_ceil(x2_hi)],
        })

    # =========================================================================
    # Table 3: Certified 4D Bakry-Emery 0++ glueball bounds (exact rationals!) (8 rows)
    #   G_{0++}(0), chi_{0++} <= 16 / (3 N kappa_QCD)
    #   V Var(C_hat_{0++}(t)) <= 64 / (3 N kappa_QCD)
    #   Herbst rate for O_bar: c_O = (3 N kappa_QCD) / 32
    #   Herbst rate for C_hat_{0++}(t): c_C = (3 N kappa_QCD) / 128
    # =========================================================================
    t3_specs = [
        # (N, Nf, gamma_num, gamma_den, m)
        (2, 0, 1, 100, 0),
        (3, 0, 1, 200, 0),
        (3, 0, 1, 100, 0),
        (3, 0, 1, 60,  0),
        (4, 0, 1, 100, 0),
        (3, 2, 1, 100, 3),
        (3, 2, 1, 100, 4),
        (4, 2, 1, 100, 3),
    ]
    table3 = []
    for N, Nf, g_num, g_den, m in t3_specs:
        g = Fraction(g_num, g_den)
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g)
        if Nf > 0:
            kap -= Fraction(Nf * (m + 1), 2 * m * m)
        assert kap > 0
        chi_ceil = Fraction(16, 3 * N) / kap
        corr_ceil = Fraction(64, 3 * N) / kap
        c_O = Fraction(3 * N, 32) * kap
        c_C = Fraction(3 * N, 128) * kap

        def frac_fl(fr):
            return (fr.numerator * SCALE) // fr.denominator

        def frac_ce(fr):
            return (fr.numerator * SCALE + fr.denominator - 1) // fr.denominator

        k_lo = frac_fl(kap)
        chi_hi = frac_ce(chi_ceil)
        corr_hi = frac_ce(corr_ceil)
        cO_lo = frac_fl(c_O)
        cC_lo = frac_fl(c_C)
        table3.append({
            "N": N, "Nf": Nf,
            "gamma_num": g_num, "gamma_den": g_den,
            "gamma_str": f"{g_num}/{g_den}",
            "m": m,
            "k_num": kap.numerator, "k_den": kap.denominator,
            "kappa_lo": k_lo, "kappa_6dec_lo": fmt_6dec_floor(k_lo),
            "chi_hi": chi_hi, "chi_6dec_hi": fmt_6dec_ceil(chi_hi),
            "corr_hi": corr_hi, "corr_6dec_hi": fmt_6dec_ceil(corr_hi),
            "cO_lo": cO_lo, "cO_6dec_lo": fmt_6dec_floor(cO_lo),
            "cC_lo": cC_lo, "cC_6dec_lo": fmt_6dec_floor(cC_lo),
        })

    out = {
        "paper_id": "ARR-2026-7QJ1HPN56J8JN92P",
        "scale": SCALE,
        "dps": 140,
        "table1_2d_su2": table1,
        "table2_2d_su3_thermo": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_glueball.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (2D SU(2) Finite-Torus Plaquette Correlator) ===")
    for r in table1:
        print(f"beta={r['beta_str']:>2} L={r['L']} | P={r['P_6dec']} | Var={r['var_6dec']} | C_pp={r['cpp_6dec']} | chi={r['chi_6dec']}")
    print("\n=== TABLE 2 (2D SU(3) Bars-Green vs SU(2) Thermodynamic) ===")
    for r in table2:
        print(f"beta={r['beta_str']:>2} | u3={r['u3_6dec']} chi3={r['chi3_6dec']} | u2={r['u2_6dec']} chi2={r['chi2_6dec']}")
    print("\n=== TABLE 3 (4D Bakry-Emery 0++ Glueball Bounds) ===")
    for r in table3:
        print(f"N={r['N']} Nf={r['Nf']} g={r['gamma_str']:>5} m={r['m']} | kap>={r['kappa_6dec_lo']} | chi<={r['chi_6dec_hi']} | corr<={r['corr_6dec_hi']} | cO>={r['cO_6dec_lo']} | cC>={r['cC_6dec_lo']}")
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
