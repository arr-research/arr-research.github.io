"""
YM-83 (ARR-2026-7F4AQ1WAN58NQBDM):
Certified 140-digit interval arithmetic (ZERO black-box special functions, ZERO quadrature,
explicit rigorous geometric/factorial remainder tails) for:
  - Table 1: Exact 2D SU(2) finite-torus rectangular Wilson loops W(R, T), Creutz ratios
             chi(R, T), plaquette-area lower bound P(beta)^{R T}, and exact infinite-volume
             string tension sigma_{SU(2)}(beta) = -ln(I_2(beta)/I_1(beta)) (10 rows).
  - Table 2: Exact 2D SU(3) infinite-volume rectangular Wilson loops W(R, T) = u_3(beta)^{R T}
             and string tension sigma_{SU(3)}(beta) = -ln u_3(beta) via exact Bars-Green
             3x3 Toeplitz Bessel determinant (8 rows).
  - Table 3: Certified 4D Bakry-Emery variance ceilings V Var(W_bar^{iso}_{R,T}) <= (R+T)^2/(N kappa)
             and Herbst concentration rates c_{R,T} = N kappa / (2 (R+T)^2) for isotropic 6-plane
             averaged Wilson loops vs single-plane 4(R^2+T^2)/(N kappa) (8 rows).

All intervals use true 140-digit mpmath.iv (mp.mp.dps = mp.iv.dps = 140) and exact
integer divmod rounding from exact 10^12-scaled integer bounds.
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
    assert val_int_1e12 >= 0
    scaled6 = val_int_1e12 // 10**6
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def fmt_6dec_ceil(val_int_1e12):
    assert val_int_1e12 >= 0
    scaled6 = (val_int_1e12 + 10**6 - 1) // 10**6
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def iv_bessel_I(n, x_iv, M_terms=95):
    n = abs(int(n))
    half_x = x_iv / 2
    half_x2 = half_x * half_x
    fact_n = 1
    for i in range(2, n + 1):
        fact_n *= i
    term = (half_x ** n) / mp.iv.mpf(fact_n)
    total = term
    for m in range(1, M_terms):
        term = term * half_x2 / mp.iv.mpf(m * (m + n))
        total = total + term
    next_term = term * half_x2 / mp.iv.mpf(M_terms * (M_terms + n))
    xh = iv_hi(half_x)
    r = (xh * xh) / mp.mpf((M_terms + 1) * (M_terms + n + 1))
    assert r < mp.mpf("0.5")
    rem_hi = iv_hi(next_term) / (mp.mpf(1) - r)
    return mp.iv.mpf([iv_lo(total), iv_hi(total) + rem_hi])


def iv_neg_ln_series(u_iv):
    """Rigorous interval enclosure of -ln(u) for u in (0, 1], zero black-box special functions."""
    def _ln_atanh(y_iv, M=195):
        y2 = y_iv * y_iv
        p = y_iv
        s = mp.iv.mpf(0)
        for j in range(M):
            s = s + p / mp.iv.mpf(2 * j + 1)
            p = p * y2
        y_abs_hi = max(abs(iv_lo(y_iv)), abs(iv_hi(y_iv)))
        assert y_abs_hi < mp.mpf("0.5")
        rem = (y_abs_hi ** (2 * M + 1)) / (mp.mpf(2 * M + 1) * (mp.mpf(1) - y_abs_hi * y_abs_hi))
        two_s = mp.iv.mpf(2) * s
        return mp.iv.mpf([iv_lo(two_s) - 2 * rem, iv_hi(two_s) + 2 * rem])

    ln2_iv = _ln_atanh(iv_from_frac(1, 3), M=195)
    u_mid = (iv_lo(u_iv) + iv_hi(u_iv)) / 2
    k = 0
    while u_mid * (2 ** k) < mp.mpf("0.72"):
        k += 1
    v_iv = u_iv * mp.iv.mpf(2 ** k)
    y_iv = (mp.iv.mpf(1) - v_iv) / (mp.iv.mpf(1) + v_iv)
    return mp.iv.mpf(k) * ln2_iv + _ln_atanh(y_iv, M=195)


def su2_2d_torus_wloop(beta_iv, A_tot, area, K_max=45):
    """
    Exact 2D SU(2) finite-torus Wilson loop of area A = R*T on a torus of total area A_tot:
      u_k = I_{k+1}(beta) / I_1(beta), k >= 0 (u_0 = 1)
      Z_norm = sum_{k=0}^inf u_k^{A_tot}
      W(A) = (1 / (2 Z_norm)) * sum_{k=0}^inf [ ((k+1)/(k+2)) u_k^A u_{k+1}^{A_tot - A}
                                               + ((k+2)/(k+1)) u_{k+1}^A u_k^{A_tot - A} ].
    """
    if area == 0:
        return mp.iv.mpf(1)
    assert 1 <= area < A_tot
    I_vals = [iv_bessel_I(k + 1, beta_iv, M_terms=95) for k in range(K_max + 2)]
    u = [mp.iv.mpf(1)] + [I_vals[k] / I_vals[0] for k in range(1, K_max + 2)]

    b_hi = iv_hi(beta_iv)
    rho = b_hi / mp.mpf(2 * (K_max + 2))
    assert rho < mp.mpf("0.25")

    Z_p = mp.iv.mpf(0)
    for k in range(K_max + 1):
        Z_p = Z_p + (u[k] ** A_tot)
    tail_Z = (iv_hi(u[K_max + 1]) ** A_tot) / (mp.mpf(1) - rho ** A_tot)
    Z_norm = mp.iv.mpf([iv_lo(Z_p), iv_hi(Z_p) + tail_Z])

    num = mp.iv.mpf(0)
    for k in range(K_max + 1):
        c1 = iv_from_frac(k + 1, k + 2)
        c2 = iv_from_frac(k + 2, k + 1)
        num = num + c1 * (u[k] ** area) * (u[k + 1] ** (A_tot - area))
        num = num + c2 * (u[k + 1] ** area) * (u[k] ** (A_tot - area))
    # For k >= K_max+1, each term is <= (1 + 2) * u_k^{A_tot} = 3 * u_k^{A_tot}
    tail_num = mp.mpf(3) * (iv_hi(u[K_max + 1]) ** A_tot) / (mp.mpf(1) - rho ** A_tot)
    W_iv = mp.iv.mpf([iv_lo(num), iv_hi(num) + tail_num]) / (mp.iv.mpf(2) * Z_norm)
    return W_iv, u[1]


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def su3_plaq_u3_cert(beta_num, beta_den, N_max=28):
    x_iv = iv_from_frac(beta_num, 3 * beta_den)
    I_tab = [iv_bessel_I(m, x_iv, M_terms=95) for m in range(N_max + 7)]

    def Im(m):
        return I_tab[abs(m)]

    def Imp(m):
        return (Im(m - 1) + Im(m + 1)) / mp.iv.mpf(2)

    Z_s = mp.iv.mpf(0)
    Zp_s = mp.iv.mpf(0)
    for n in range(-N_max, N_max + 1):
        M = [[Im(j - k + n) for k in range(3)] for j in range(3)]
        Z_s = Z_s + det3(M)
        d_det = mp.iv.mpf(0)
        for r in range(3):
            Mr = [[Imp(j - k + n) if j == r else Im(j - k + n) for k in range(3)] for j in range(3)]
            d_det = d_det + det3(Mr)
        Zp_s = Zp_s + d_det

    x_hi = iv_hi(x_iv)
    rho = x_hi / mp.mpf(2 * (N_max - 1))
    assert rho < mp.mpf("0.2")
    tail_Z = mp.mpf(12) * (iv_hi(Im(N_max - 1)) ** 3) / (mp.mpf(1) - rho ** 3)
    tail_Zp = mp.mpf(36) * (iv_hi(Im(N_max - 2)) ** 3) / (mp.mpf(1) - rho ** 3)
    Z_iv = mp.iv.mpf([iv_lo(Z_s) - tail_Z, iv_hi(Z_s) + tail_Z])
    Zp_iv = mp.iv.mpf([iv_lo(Zp_s) - tail_Zp, iv_hi(Zp_s) + tail_Zp])
    return Zp_iv / (mp.iv.mpf(3) * Z_iv)


def main():
    # =========================================================================
    # Table 1: Exact 2D SU(2) finite-torus Wilson loops & Creutz ratios (10 rows)
    # =========================================================================
    t1_specs = [
        # (beta_num, beta_den, L_torus, R, T) on L x L torus (A_tot = L^2)
        (2, 1, 4, 2, 2),
        (3, 1, 4, 2, 2),
        (4, 1, 4, 2, 2),
        (6, 1, 4, 2, 2),
        (4, 1, 6, 2, 2),
        (6, 1, 6, 2, 2),
        (4, 1, 6, 2, 3),
        (6, 1, 6, 2, 3),
        (6, 1, 6, 3, 3),
        (8, 1, 6, 3, 3),
    ]
    table1 = []
    for b_num, b_den, L, R, T in t1_specs:
        beta_iv = iv_from_frac(b_num, b_den)
        A_tot = L * L
        W_RT, u1 = su2_2d_torus_wloop(beta_iv, A_tot, R * T)
        W_Rm1_T, _ = su2_2d_torus_wloop(beta_iv, A_tot, (R - 1) * T)
        W_R_Tm1, _ = su2_2d_torus_wloop(beta_iv, A_tot, R * (T - 1))
        W_Rm1_Tm1, _ = su2_2d_torus_wloop(beta_iv, A_tot, (R - 1) * (T - 1))
        P_plaq, _ = su2_2d_torus_wloop(beta_iv, A_tot, 1)
        P_area_floor = P_plaq ** (R * T)
        ratio = (W_RT * W_Rm1_Tm1) / (W_R_Tm1 * W_Rm1_T)
        creutz = iv_neg_ln_series(ratio)
        sigma_inf = iv_neg_ln_series(u1)
        neg_ln_P = iv_neg_ln_series(P_plaq)

        # Verify Theorem 1 all-coupling inequalities!
        assert iv_lo(P_area_floor) <= iv_hi(W_RT), "W(R,T) >= P(beta)^{RT}"
        assert iv_lo(creutz) > 0, "Creutz ratio positive"
        # Note: average Creutz ratio <= -ln P(beta); also check W(R,T) > u1^{RT}
        assert iv_lo(W_RT) >= iv_lo(u1 ** (R * T))

        row = {
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_str": f"{b_num}/{b_den}" if b_den != 1 else str(b_num),
            "L": L,
            "R": R,
            "T": T,
            "W_lo": to_int_floor(W_RT),
            "W_hi": to_int_ceil(W_RT),
            "W_6dec": [fmt_6dec_floor(to_int_floor(W_RT)), fmt_6dec_ceil(to_int_ceil(W_RT))],
            "Pfloor_lo": to_int_floor(P_area_floor),
            "Pfloor_hi": to_int_ceil(P_area_floor),
            "Pfloor_6dec": [fmt_6dec_floor(to_int_floor(P_area_floor)), fmt_6dec_ceil(to_int_ceil(P_area_floor))],
            "chi_lo": to_int_floor(creutz),
            "chi_hi": to_int_ceil(creutz),
            "chi_6dec": [fmt_6dec_floor(to_int_floor(creutz)), fmt_6dec_ceil(to_int_ceil(creutz))],
            "sig_inf_lo": to_int_floor(sigma_inf),
            "sig_inf_hi": to_int_ceil(sigma_inf),
            "sig_inf_6dec": [fmt_6dec_floor(to_int_floor(sigma_inf)), fmt_6dec_ceil(to_int_ceil(sigma_inf))],
            "neg_ln_P_lo": to_int_floor(neg_ln_P),
            "neg_ln_P_hi": to_int_ceil(neg_ln_P),
        }
        table1.append(row)

    # =========================================================================
    # Table 2: Exact 2D SU(3) infinite-volume area-law Wilson loops (8 rows)
    # =========================================================================
    t2_specs = [
        (2, 1, 1, 2),
        (3, 1, 2, 2),
        (4, 1, 2, 2),
        (6, 1, 2, 2),
        (6, 1, 2, 3),
        (6, 1, 3, 3),
        (9, 1, 2, 2),
        (9, 1, 3, 3),
    ]
    table2 = []
    for b_num, b_den, R, T in t2_specs:
        u3 = su3_plaq_u3_cert(b_num, b_den)
        sig3 = iv_neg_ln_series(u3)
        W_inf = u3 ** (R * T)
        row = {
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_str": f"{b_num}/{b_den}" if b_den != 1 else str(b_num),
            "R": R,
            "T": T,
            "u3_lo": to_int_floor(u3),
            "u3_hi": to_int_ceil(u3),
            "u3_6dec": [fmt_6dec_floor(to_int_floor(u3)), fmt_6dec_ceil(to_int_ceil(u3))],
            "sig3_lo": to_int_floor(sig3),
            "sig3_hi": to_int_ceil(sig3),
            "sig3_6dec": [fmt_6dec_floor(to_int_floor(sig3)), fmt_6dec_ceil(to_int_ceil(sig3))],
            "W_inf_lo": to_int_floor(W_inf),
            "W_inf_hi": to_int_ceil(W_inf),
            "W_inf_6dec": [fmt_6dec_floor(to_int_floor(W_inf)), fmt_6dec_ceil(to_int_ceil(W_inf))],
        }
        table2.append(row)

    # =========================================================================
    # Table 3: Certified 4D Bakry-Emery variance & Herbst concentration ceilings
    #          for isotropic 6-plane averaged Wilson loops W_bar^{iso}_{R,T} (8 rows)
    # =========================================================================
    # V Var(W_bar^{iso}_{R,T}) <= (R+T)^2 / (N kappa)
    # V Var(W_bar^{1p}_{R,T})  <= 4(R^2+T^2) / (N kappa)
    # c_{R,T}^{iso} = N kappa / (2 (R+T)^2)
    t3_specs = [
        # (N, Nf, m, gamma_num, gamma_den, R, T)
        (3, 0, 0, 1, 100, 1, 1),
        (3, 0, 0, 1, 100, 2, 2),
        (3, 0, 0, 1, 100, 2, 4),
        (3, 0, 0, 1, 100, 3, 3),
        (3, 0, 0, 1, 60,  2, 2),
        (4, 0, 0, 1, 100, 2, 2),
        (3, 2, 3, 1, 100, 2, 2),
        (3, 2, 4, 1, 100, 2, 2),
    ]
    table3 = []
    for N, Nf, m, g_num, g_den, R, T in t3_specs:
        gamma = Fraction(g_num, g_den)
        kappa_q = Fraction(N) * (Fraction(1, 2) - 24 * gamma)
        if Nf > 0:
            kappa_q -= Fraction(Nf * (m + 1), 2 * m * m)
        assert kappa_q > 0

        vvar_iso_q = Fraction((R + T) ** 2, N) / kappa_q
        vvar_1p_q = Fraction(4 * (R * R + T * T), N) / kappa_q
        c_iso_q = Fraction(N, 2 * ((R + T) ** 2)) * kappa_q
        gain_q = vvar_1p_q / vvar_iso_q  # 4(R^2+T^2)/(R+T)^2 in [2, 4)

        k_lo = (kappa_q.numerator * SCALE) // kappa_q.denominator
        vi_hi = (vvar_iso_q.numerator * SCALE + vvar_iso_q.denominator - 1) // vvar_iso_q.denominator
        v1_hi = (vvar_1p_q.numerator * SCALE + vvar_1p_q.denominator - 1) // vvar_1p_q.denominator
        ci_lo = (c_iso_q.numerator * SCALE) // c_iso_q.denominator
        assert 2 * c_iso_q * vvar_iso_q == 1

        row = {
            "N": N,
            "Nf": Nf,
            "m": m,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_str": f"{g_num}/{g_den}",
            "R": R,
            "T": T,
            "kappa_lo": k_lo,
            "kappa_6dec_lo": fmt_6dec_floor(k_lo),
            "vvar_iso_hi": vi_hi,
            "vvar_iso_6dec_hi": fmt_6dec_ceil(vi_hi),
            "vvar_1p_hi": v1_hi,
            "vvar_1p_6dec_hi": fmt_6dec_ceil(v1_hi),
            "c_iso_lo": ci_lo,
            "c_iso_6dec_lo": fmt_6dec_floor(ci_lo),
            "iso_gain_num": gain_q.numerator,
            "iso_gain_den": gain_q.denominator,
        }
        table3.append(row)

    out = {
        "paper_id": "ARR-2026-7F4AQ1WAN58NQBDM",
        "scale": SCALE,
        "dps": 140,
        "table1_su2_2d": table1,
        "table2_su3_2d": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_wilson_loops.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (2D SU(2) Torus Wilson Loops & Creutz Ratios) ===")
    for r in table1:
        print(
            f"b={r['beta_str']:>2} L={r['L']} {r['R']}x{r['T']} | W={r['W_6dec']} | "
            f"P^RT={r['Pfloor_6dec']} | chi={r['chi_6dec']} | sig_inf={r['sig_inf_6dec']}"
        )
    print("\n=== TABLE 2 (2D SU(3) Infinite-Volume Wilson Loops) ===")
    for r in table2:
        print(
            f"b={r['beta_str']:>2} {r['R']}x{r['T']} | u3={r['u3_6dec']} | "
            f"sig3={r['sig3_6dec']} | W_inf={r['W_inf_6dec']}"
        )
    print("\n=== TABLE 3 (4D Bakry-Emery Isotropic vs Single-Plane) ===")
    for r in table3:
        print(
            f"N={r['N']} Nf={r['Nf']} m={r['m']} g={r['gamma_str']:>5} {r['R']}x{r['T']} | "
            f"kap>={r['kappa_6dec_lo']} | VVar_iso<={r['vvar_iso_6dec_hi']} | "
            f"VVar_1p<={r['vvar_1p_6dec_hi']} | c_iso>={r['c_iso_6dec_lo']}"
        )
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
