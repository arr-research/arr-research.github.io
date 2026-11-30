"""
YM-84 (ARR-2026-357FQBW32E8EWR2G):
Certified 140-digit purely algebraic interval arithmetic (ZERO black-box special functions,
ZERO quadrature, ZERO transcendental calls via e^mu = m + sqrt(m^2 + 1)) for:
  - Table 1: Exact 1D SU(3) N_f = 2 static-light B-meson correlator <C_B(t)>,
             two-body variance Var(C_B(t)), and all-coupling Combes-Thomas ceiling Phi(d, m)
             across light/heavy masses, even/odd t (showing sign flip at even t and exact
             chiral odd-t limit 1), and ring lengths N_tau (10 rows).
  - Table 2: Exact 1D SU(2) vs SU(3) N_f = 2 static-light comparison (6 rows), showcasing
             universal configuration-wise identities C_B(t_even) = cosh(t mu) Sigma - sinh(t mu)/cosh(mu)
             and C_B(t_odd) = cosh(t mu)/cosh(mu) - sinh(t mu) Sigma, plus N_tau -> inf saturation
             e^{-t arcsinh(m)} / sqrt(m^2 + 1).
  - Table 3: Certified 4D Bakry-Emery exponentially distance-decaying variance ceilings
             N V Var(C_bar_B(t)) <= B(t, m) / kappa_QCD, Herbst concentration rates
             c_B(t, m) = kappa_QCD / (2 B(t, m)), and exponential Gain(t, m) = B(0, m) / B(t, m)
             via two-sided Combes-Thomas conjugation Q_s D_{-a}^{-1} (e^{-a rho} P_t^dag e^{-a rho}) D_a^{-1} Q_{s'} (8 rows).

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


def fmt_6dec_signed_floor(val_int_1e12):
    scaled6 = val_int_1e12 // 10**6
    if scaled6 < 0:
        whole, frac = divmod(-scaled6, 10**6)
        return f"-{whole}.{frac:06d}"
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def fmt_6dec_signed_ceil(val_int_1e12):
    scaled6 = -((-val_int_1e12) // 10**6)
    if scaled6 < 0:
        whole, frac = divmod(-scaled6, 10**6)
        return f"-{whole}.{frac:06d}"
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def fmt_sci_hi(x_iv, sig=4):
    val = iv_hi(x_iv)
    assert val > 0
    e = int(mp.floor(mp.log10(val)))
    scaled = val * mp.power(10, sig - 1 - e)
    m_int = int(mp.ceil(scaled))
    if m_int >= 10**sig:
        m_int //= 10
        e += 1
    q, rem = divmod(m_int, 10**(sig - 1))
    return f"{q}.{rem:0{sig-1}d}e{e:+03d}"


def fmt_sci_lo(x_iv, sig=4):
    val = iv_lo(x_iv)
    assert val > 0
    e = int(mp.floor(mp.log10(val)))
    scaled = val * mp.power(10, sig - 1 - e)
    m_int = int(mp.floor(scaled))
    if m_int < 10**(sig - 1):
        m_int *= 10
        e -= 1
    q, rem = divmod(m_int, 10**(sig - 1))
    return f"{q}.{rem:0{sig-1}d}e{e:+03d}"


def iv_emu(m_iv):
    return m_iv + mp.iv.sqrt(m_iv * m_iv + mp.iv.mpf(1))


def iv_cosh_kmu(emu, k):
    ek = emu ** k
    return (ek + mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def iv_sinh_kmu(emu, k):
    ek = emu ** k
    return (ek - mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def iv_phi_half_int(two_d_int, m_iv):
    """
    Purely algebraic 140-digit Combes-Thomas envelope Phi(d, m) for half-integer d = two_d_int / 2 >= 0!
      Phi(d, m) = inf_{0 <= a < mu} e^{-a d} / (m - sinh a)
                = 1/m  if d*m <= 1,
                = z_*^{-d} / (m - (z_* - z_*^{-1})/2)  if d*m > 1,
    where z_* = (d*m + sqrt(d^2(m^2+1) - 1)) / (d + 1) > 1.
    For half-integer d = k/2, z_*^{-d} = (sqrt(z_*))^{-k} — 100% purely algebraic!
    """
    if two_d_int == 0:
        return mp.iv.mpf(1) / m_iv
    d = iv_from_frac(two_d_int, 2)
    if iv_hi(d * m_iv) <= mp.mpf(1):
        return mp.iv.mpf(1) / m_iv
    disc = d * d * (m_iv * m_iv + mp.iv.mpf(1)) - mp.iv.mpf(1)
    z = (d * m_iv + mp.iv.sqrt(disc)) / (d + mp.iv.mpf(1))
    sinh_a = (z - mp.iv.mpf(1) / z) / mp.iv.mpf(2)
    denom = m_iv - sinh_a
    assert iv_lo(denom) > 0
    if two_d_int % 2 == 0:
        z_pow = z ** (two_d_int // 2)
    else:
        z_pow = mp.iv.sqrt(z) ** two_d_int
    return (mp.iv.mpf(1) / z_pow) / denom


def eval_poly(coeffs, x):
    acc = mp.iv.mpf(0)
    for deg, fr in coeffs:
        acc = acc + iv_from_frac(fr.numerator, fr.denominator) * (x ** deg)
    return acc


Z2_POLY = [(4, Fraction(1)), (2, Fraction(3, 2)), (0, Fraction(1, 8))]
Z2P_POLY = [(3, Fraction(4)), (1, Fraction(3))]
PDISC2_POLY = [(4, Fraction(4)), (2, Fraction(-1)), (0, Fraction(1, 2))]

Z3_POLY = [
    (6, Fraction(1)), (4, Fraction(-1, 2)), (3, Fraction(1)),
    (2, Fraction(3, 16)), (1, Fraction(-3, 8)), (0, Fraction(1, 8)),
]
Z3P_POLY = [
    (5, Fraction(6)), (3, Fraction(-2)), (2, Fraction(3)),
    (1, Fraction(3, 8)), (0, Fraction(-3, 8)),
]
PDISC3_POLY = [
    (8, Fraction(2)), (7, Fraction(4)), (6, Fraction(2)), (5, Fraction(-3)),
    (4, Fraction(-5, 8)), (3, Fraction(1, 4)), (2, Fraction(7, 16)),
    (1, Fraction(1, 8)), (0, Fraction(5, 64)),
]


def exact_1d_heavy_light(N, m_num, m_den, Nt, t):
    """
    Exact 1D SU(N) (N in {2, 3}) N_f = 2 static-light B-meson correlator and variance:
      even t: C_B(t; W) = cosh(t mu) Sigma(W) - sinh(t mu) / cosh(mu)
      odd  t: C_B(t; W) = cosh(t mu) / cosh(mu) - sinh(t mu) Sigma(W)
    where <Sigma> = (S / (2 N ch)) * (Z'_N / Z_N)
      and Var(Sigma) = (S^2 / (4 N^2 ch^2)) * P_{disc,N}(c) / Z_N(c)^2.
    """
    assert N in (2, 3)
    m_iv = iv_from_frac(m_num, m_den)
    emu = iv_emu(m_iv)
    ch = iv_cosh_kmu(emu, 1)
    ch2 = m_iv * m_iv + mp.iv.mpf(1)
    c = iv_cosh_kmu(emu, Nt)
    S = iv_sinh_kmu(emu, Nt)
    cht = iv_cosh_kmu(emu, t)
    sht = iv_sinh_kmu(emu, t)

    if N == 2:
        Z, Zp, Pdisc = eval_poly(Z2_POLY, c), eval_poly(Z2P_POLY, c), eval_poly(PDISC2_POLY, c)
    else:
        Z, Zp, Pdisc = eval_poly(Z3_POLY, c), eval_poly(Z3P_POLY, c), eval_poly(PDISC3_POLY, c)

    sigma = (S / (mp.iv.mpf(2 * N) * ch)) * (Zp / Z)
    var_sig = (S * S / (mp.iv.mpf(4 * N * N) * ch2)) * Pdisc / (Z * Z)

    if t % 2 == 0:
        cb = cht * sigma - sht / ch
        var_cb = (cht * cht) * var_sig
    else:
        cb = cht / ch - sht * sigma
        var_cb = (sht * sht) * var_sig

    d = min(t, Nt - t)
    phi_d = iv_phi_half_int(2 * d, m_iv)
    cb_inf = (mp.iv.mpf(1) / (emu ** t)) / ch

    # Verify all-coupling Combes-Thomas ceiling |<C_B(t)>| <= Phi(d, m)
    assert max(abs(iv_lo(cb)), abs(iv_hi(cb))) <= iv_hi(phi_d)

    return {
        "cb": cb,
        "var_cb": var_cb,
        "phi_d": phi_d,
        "cb_inf": cb_inf,
    }


def main():
    # =========================================================================
    # Table 1: Exact 1D SU(3) N_f = 2 static-light B-meson correlator (10 rows)
    # =========================================================================
    t1_specs = [
        (1, 10, 4, 1),
        (1, 10, 4, 2),
        (1, 2, 4, 1),
        (1, 2, 4, 2),
        (1, 2, 4, 3),
        (1, 1, 4, 2),
        (1, 2, 6, 1),
        (1, 2, 6, 2),
        (1, 2, 6, 3),
        (1, 2, 6, 4),
    ]
    table1 = []
    for m_num, m_den, Nt, t in t1_specs:
        r = exact_1d_heavy_light(3, m_num, m_den, Nt, t)
        cb_lo, cb_hi = to_int_floor(r["cb"]), to_int_ceil(r["cb"])
        v_lo, v_hi = to_int_floor(r["var_cb"]), to_int_ceil(r["var_cb"])
        p_lo, p_hi = to_int_floor(r["phi_d"]), to_int_ceil(r["phi_d"])
        i_lo, i_hi = to_int_floor(r["cb_inf"]), to_int_ceil(r["cb_inf"])
        table1.append({
            "N": 3, "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Nt": Nt, "t": t, "d": min(t, Nt - t),
            "cb_lo": cb_lo, "cb_hi": cb_hi,
            "cb_6dec": [fmt_6dec_signed_floor(cb_lo), fmt_6dec_signed_ceil(cb_hi)],
            "var_lo": v_lo, "var_hi": v_hi,
            "var_6dec": [fmt_6dec_signed_floor(v_lo), fmt_6dec_signed_ceil(v_hi)],
            "phi_lo": p_lo, "phi_hi": p_hi,
            "phi_6dec": [fmt_6dec_signed_floor(p_lo), fmt_6dec_signed_ceil(p_hi)],
            "cbinf_lo": i_lo, "cbinf_hi": i_hi,
            "cbinf_6dec": [fmt_6dec_signed_floor(i_lo), fmt_6dec_signed_ceil(i_hi)],
        })

    # =========================================================================
    # Table 2: Exact 1D SU(2) vs SU(3) N_f = 2 comparison (6 rows)
    # =========================================================================
    t2_specs = [
        (2, 1, 10, 4, 1),
        (2, 1, 2, 4, 2),
        (2, 1, 2, 6, 3),
        (3, 1, 100, 4, 1),
        (3, 1, 2, 10, 3),
        (3, 2, 1, 6, 3),
    ]
    table2 = []
    for N, m_num, m_den, Nt, t in t2_specs:
        r = exact_1d_heavy_light(N, m_num, m_den, Nt, t)
        cb_lo, cb_hi = to_int_floor(r["cb"]), to_int_ceil(r["cb"])
        v_lo, v_hi = to_int_floor(r["var_cb"]), to_int_ceil(r["var_cb"])
        p_lo, p_hi = to_int_floor(r["phi_d"]), to_int_ceil(r["phi_d"])
        i_lo, i_hi = to_int_floor(r["cb_inf"]), to_int_ceil(r["cb_inf"])
        table2.append({
            "N": N, "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Nt": Nt, "t": t, "d": min(t, Nt - t),
            "cb_lo": cb_lo, "cb_hi": cb_hi,
            "cb_6dec": [fmt_6dec_signed_floor(cb_lo), fmt_6dec_signed_ceil(cb_hi)],
            "var_lo": v_lo, "var_hi": v_hi,
            "var_6dec": [fmt_6dec_signed_floor(v_lo), fmt_6dec_signed_ceil(v_hi)],
            "phi_lo": p_lo, "phi_hi": p_hi,
            "phi_6dec": [fmt_6dec_signed_floor(p_lo), fmt_6dec_signed_ceil(p_hi)],
            "cbinf_lo": i_lo, "cbinf_hi": i_hi,
            "cbinf_6dec": [fmt_6dec_signed_floor(i_lo), fmt_6dec_signed_ceil(i_hi)],
        })

    # =========================================================================
    # Table 3: Certified 4D Bakry-Emery exponentially distance-decaying
    #          concentration for C_bar_B(t) (0 <= t <= Nt/2, gamma=1/100) (8 rows)
    #   B(t, m) = (1/2) Phi(t/2, m)^4 + (t Phi(t, m) + Phi(max(t-1,0)/2, m)^2)^2
    #   N V Var(C_bar_B(t)) <= B(t, m) / kappa_QCD
    #   c_B(t, m) = kappa_QCD / (2 B(t, m))   [rate per N V]
    #   Gain(t, m) = B(0, m) / B(t, m)        [B(0, m) = 3 / (2 m^4)]
    # =========================================================================
    t3_specs = [
        # (N, Nf, m, t) at gamma = 1/100
        (3, 0, 3, 0),
        (3, 0, 3, 2),
        (3, 0, 3, 4),
        (3, 0, 3, 6),
        (3, 2, 3, 4),
        (3, 2, 3, 6),
        (3, 2, 4, 6),
        (4, 2, 3, 6),
    ]
    table3 = []
    for N, Nf, m, t in t3_specs:
        g = Fraction(1, 100)
        kap_q = Fraction(N) * (Fraction(1, 2) - 24 * g)
        if Nf > 0:
            kap_q -= Fraction(Nf * (m + 1), 2 * m * m)
        assert kap_q > 0
        kap_iv = iv_from_frac(kap_q.numerator, kap_q.denominator)
        m_iv = mp.iv.mpf(m)

        phi_t = iv_phi_half_int(2 * t, m_iv)
        phi_half = iv_phi_half_int(t, m_iv)
        phi_tm1_half = iv_phi_half_int(max(t - 1, 0), m_iv)

        B_val = iv_from_frac(1, 2) * (phi_half ** 4) + (mp.iv.mpf(t) * phi_t + (phi_tm1_half ** 2)) ** 2
        B0_val = iv_from_frac(3, 2 * (m ** 4))
        nv_var = B_val / kap_iv
        c_B = kap_iv / (mp.iv.mpf(2) * B_val)
        gain = B0_val / B_val

        k_lo = (kap_q.numerator * SCALE) // kap_q.denominator
        S18 = 10**18
        b_lo, b_hi = to_int_floor(B_val, S18), to_int_ceil(B_val, S18)
        nv_lo, nv_hi = to_int_floor(nv_var, S18), to_int_ceil(nv_var, S18)
        cb_r_lo, cb_r_hi = to_int_floor(c_B, 10**6), to_int_ceil(c_B, 10**6)
        g_lo, g_hi = to_int_floor(gain, 10**6), to_int_ceil(gain, 10**6)

        table3.append({
            "N": N, "Nf": Nf, "m": m, "t": t,
            "gamma_num": 1, "gamma_den": 100,
            "kappa_lo": k_lo,
            "kappa_6dec_lo": fmt_6dec_signed_floor(k_lo),
            "B18_lo": b_lo, "B18_hi": b_hi,
            "nv_var18_lo": nv_lo, "nv_var18_hi": nv_hi,
            "cB6_lo": cb_r_lo, "cB6_hi": cb_r_hi,
            "gain6_lo": g_lo, "gain6_hi": g_hi,
            "B_sci_hi": fmt_sci_hi(B_val),
            "nv_var_sci_hi": fmt_sci_hi(nv_var),
            "cB_sci_lo": fmt_sci_lo(c_B),
            "gain_sci_lo": fmt_sci_lo(gain),
        })

    out = {
        "paper_id": "ARR-2026-357FQBW32E8EWR2G",
        "scale": SCALE,
        "dps": 140,
        "table1_su3_1d": table1,
        "table2_compare_1d": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_heavy_light.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (1D SU(3) N_f = 2 Static-Light B-Meson) ===")
    for r in table1:
        print(
            f"m={r['m_str']:>4} Nt={r['Nt']} t={r['t']} | CB={r['cb_6dec']} | "
            f"Var={r['var_6dec']} | Phi={r['phi_6dec']} | inf={r['cbinf_6dec']}"
        )
    print("\n=== TABLE 2 (1D SU(2) vs SU(3) N_f = 2) ===")
    for r in table2:
        print(
            f"N={r['N']} m={r['m_str']:>5} Nt={r['Nt']:>2} t={r['t']} | CB={r['cb_6dec']} | "
            f"Var={r['var_6dec']} | inf={r['cbinf_6dec']}"
        )
    print("\n=== TABLE 3 (4D Bakry-Emery Heavy-Light Concentration) ===")
    for r in table3:
        print(
            f"N={r['N']} Nf={r['Nf']} m={r['m']} t={r['t']} | kap>={r['kappa_6dec_lo']} | "
            f"B<={r['B_sci_hi']} | NV*Var<={r['nv_var_sci_hi']} | cB>={r['cB_sci_lo']} | Gain>={r['gain_sci_lo']}"
        )
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
