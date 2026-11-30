"""
YM-85 (ARR-2026-0HA9ZD2SWC9X2B63):
Certified 140-digit purely algebraic interval arithmetic (ZERO black-box special functions,
ZERO quadrature, ZERO transcendental calls) for:
  - Table 1: Exact 2D finite-temperature spatial meson screening correlator C_scr^{2D}(z; m, Ns, Nt)
             for Nt in {4, 6, 8, 12} (purely algebraic sin^2((2k+1)pi/Nt)!) including exact chiral
             limit m = 0, exact thermal Matsubara ceiling Phi(d_s(z), m_th)^2 with
             m_th = sqrt(m^2 + sin^2(pi/Nt)), and infinite-Ns saturation (10 rows).
  - Table 2: Exact 1D spatial-ring SU(2) and SU(3) N_f = 2 interacting screening correlator
             <C_scr^{1D}(z)> via exact rational closed forms in c = cosh(Ns mu), verified against
             all-coupling ceiling Phi(d_s(z), m)^2 and Ns -> inf limit e^{-2 z mu} / (m^2 + 1) (6 rows).
  - Table 3: Certified 4D Bakry-Emery exponentially distance-decaying variance ceilings
             N V Var(C_scr^{slice}(z)) <= B_scr(z, m) / kappa_QCD, Herbst concentration rates
             c_scr(z, m) = kappa_QCD / (2 B_scr(z, m)), and monotone exponential Gain(z, m) = B_scr(0, m)/B_scr(z, m)
             via two-sided spatial Combes-Thomas conjugation (decay rate 4 arcsinh(m), > 10^11x at m=3, z=6!) (8 rows).

All intervals use true 140-digit mpmath.iv (mp.mp.dps = mp.iv.dps = 140) and exact integer divmod rounding.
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
    """Purely algebraic 140-digit Combes-Thomas envelope Phi(d, m) for d = two_d_int / 2."""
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


def matsubara_sin2_list(Nt):
    """Exact purely algebraic list of sin^2((2k+1)pi/Nt) with multiplicities for Nt in {4, 6, 8, 12}."""
    s2 = mp.iv.sqrt(mp.iv.mpf(2))
    s3 = mp.iv.sqrt(mp.iv.mpf(3))
    if Nt == 4:
        return [(4, iv_from_frac(1, 2))]
    if Nt == 6:
        return [(4, iv_from_frac(1, 4)), (2, iv_from_frac(1, 1))]
    if Nt == 8:
        return [(4, (mp.iv.mpf(2) - s2) / mp.iv.mpf(4)), (4, (mp.iv.mpf(2) + s2) / mp.iv.mpf(4))]
    if Nt == 12:
        return [
            (4, (mp.iv.mpf(2) - s3) / mp.iv.mpf(4)),
            (4, iv_from_frac(1, 2)),
            (4, (mp.iv.mpf(2) + s3) / mp.iv.mpf(4)),
        ]
    raise ValueError(f"Unsupported Nt={Nt}")


def exact_2d_thermal_screening(m_num, m_den, Ns, Nt, z):
    """
    Exact 2D finite-temperature spatial meson screening correlator:
      C_scr^{2D}(z) = (1 / Nt) sum_k |G_z^{(k)}|^2
    where for each Matsubara mode with sin^2(omega_k):
      m_k = sqrt(m^2 + sin^2(omega_k)), mu_k = arcsinh(m_k),
      |G_z^{(k)}|^2 = cosh^2((Ns/2 - z) mu_k) / (cosh^2(mu_k) sinh^2((Ns/2) mu_k))  [z even]
                    = sinh^2((Ns/2 - z) mu_k) / (cosh^2(mu_k) sinh^2((Ns/2) mu_k))  [z odd]
    and infinite-Ns limit: C_scr^{(inf)}(z) = (1 / Nt) sum_k e^{-2 z mu_k} / (m_k^2 + 1).
    """
    assert Ns % 2 == 0 and 0 <= z < Ns
    m_iv = iv_from_frac(m_num, m_den)
    modes = matsubara_sin2_list(Nt)
    c_scr = mp.iv.mpf(0)
    c_inf = mp.iv.mpf(0)
    m_th = None
    for mult, s2w in modes:
        mk2 = m_iv * m_iv + s2w
        mk = mp.iv.sqrt(mk2)
        if m_th is None:
            m_th = mk  # lowest Matsubara mode is first
        emu = iv_emu(mk)
        ch2 = mk2 + mp.iv.mpf(1)
        sh_half = iv_sinh_kmu(emu, Ns // 2)
        diff = abs(Ns // 2 - z)
        if z % 2 == 0:
            num = iv_cosh_kmu(emu, diff) ** 2
        else:
            num = iv_sinh_kmu(emu, diff) ** 2
        term = num / (ch2 * sh_half * sh_half)
        term_inf = (mp.iv.mpf(1) / (emu ** (2 * z))) / ch2
        c_scr = c_scr + mp.iv.mpf(mult) * term
        c_inf = c_inf + mp.iv.mpf(mult) * term_inf

    c_scr = c_scr / mp.iv.mpf(Nt)
    c_inf = c_inf / mp.iv.mpf(Nt)
    d = min(z, Ns - z)
    phi_th_sq = iv_phi_half_int(2 * d, m_th) ** 2
    assert iv_hi(c_scr) <= iv_hi(phi_th_sq)
    return {
        "c_scr": c_scr,
        "c_inf": c_inf,
        "phi_th_sq": phi_th_sq,
        "m_th": m_th,
    }


def eval_poly(coeffs, x):
    acc = mp.iv.mpf(0)
    for deg, fr in coeffs:
        acc = acc + iv_from_frac(fr.numerator, fr.denominator) * (x ** deg)
    return acc


# Periodic spatial-ring N_f = 2 polynomials: w(W) = prod_a (c - cos theta_a)^2
Z2_PER = [(4, Fraction(1)), (2, Fraction(3, 2)), (0, Fraction(1, 8))]
Z2P_PER = [(3, Fraction(4)), (1, Fraction(3))]
J2_PER = [(2, Fraction(2)), (0, Fraction(1, 2))]

Z3_PER = [
    (6, Fraction(1)), (4, Fraction(-1, 2)), (3, Fraction(-1)),
    (2, Fraction(3, 16)), (1, Fraction(3, 8)), (0, Fraction(1, 8)),
]
Z3P_PER = [
    (5, Fraction(6)), (3, Fraction(-2)), (2, Fraction(-3)),
    (1, Fraction(3, 8)), (0, Fraction(3, 8)),
]
J3_PER = [(4, Fraction(3)), (2, Fraction(1)), (1, Fraction(1)), (0, Fraction(11, 16))]


def exact_1d_spatial_screening(N, m_num, m_den, Ns, z):
    """
    Exact 1D periodic spatial-ring SU(N) (N in {2, 3}) N_f = 2 screening correlator:
      even z: <C_scr(z)> = (1/ch^2) [ (S^2 / N) (J_N / Z_N) - (tau_z / N) (Z'_N / Z_N) ]
      odd  z: <C_scr(z)> = (1/ch^2) [ (tau_z / N) (Z'_N / Z_N) - (S^2 / N) (J_N / Z_N) ]
    where tau_z = sinh((Ns-z)mu) sinh(z mu) [even z], cosh((Ns-z)mu) cosh(z mu) [odd z].
    """
    assert N in (2, 3) and Ns % 2 == 0 and 0 <= z < Ns
    m_iv = iv_from_frac(m_num, m_den)
    emu = iv_emu(m_iv)
    ch2 = m_iv * m_iv + mp.iv.mpf(1)
    c = iv_cosh_kmu(emu, Ns)
    S = iv_sinh_kmu(emu, Ns)

    if N == 2:
        Z, Zp, J = eval_poly(Z2_PER, c), eval_poly(Z2P_PER, c), eval_poly(J2_PER, c)
    else:
        Z, Zp, J = eval_poly(Z3_PER, c), eval_poly(Z3P_PER, c), eval_poly(J3_PER, c)

    s1 = (Zp / Z) / mp.iv.mpf(2 * N)  # <(1/N) sum 1/(c - cos theta)>
    s2 = (J / Z) / mp.iv.mpf(N)       # <(1/N) sum 1/(c - cos theta)^2>

    if z % 2 == 0:
        tau = iv_sinh_kmu(emu, Ns - z) * iv_sinh_kmu(emu, z)
        c_scr = (S * S * s2 - mp.iv.mpf(2) * tau * s1) / ch2
    else:
        tau = iv_cosh_kmu(emu, Ns - z) * iv_cosh_kmu(emu, z)
        c_scr = (mp.iv.mpf(2) * tau * s1 - S * S * s2) / ch2

    d = min(z, Ns - z)
    phi_sq = iv_phi_half_int(2 * d, m_iv) ** 2
    c_inf = (mp.iv.mpf(1) / (emu ** (2 * z))) / ch2
    assert iv_lo(c_scr) > 0 and iv_hi(c_scr) <= iv_hi(phi_sq)
    return {"c_scr": c_scr, "phi_sq": phi_sq, "c_inf": c_inf}


def main():
    # =========================================================================
    # Table 1: Exact 2D finite-temperature spatial screening correlator (10 rows)
    # =========================================================================
    t1_specs = [
        # (m_num, m_den, Ns, Nt, z)
        (0, 1, 8, 4, 1),
        (0, 1, 8, 4, 2),
        (0, 1, 8, 4, 3),
        (0, 1, 8, 6, 2),
        (0, 1, 8, 8, 2),
        (0, 1, 8, 12, 2),
        (1, 2, 8, 4, 2),
        (1, 2, 8, 4, 3),
        (1, 2, 8, 6, 3),
        (1, 1, 8, 4, 3),
    ]
    table1 = []
    for m_num, m_den, Ns, Nt, z in t1_specs:
        r = exact_2d_thermal_screening(m_num, m_den, Ns, Nt, z)
        c_lo, c_hi = to_int_floor(r["c_scr"]), to_int_ceil(r["c_scr"])
        p_lo, p_hi = to_int_floor(r["phi_th_sq"]), to_int_ceil(r["phi_th_sq"])
        i_lo, i_hi = to_int_floor(r["c_inf"]), to_int_ceil(r["c_inf"])
        mth_lo, mth_hi = to_int_floor(r["m_th"]), to_int_ceil(r["m_th"])
        table1.append({
            "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Ns": Ns, "Nt": Nt, "z": z, "d": min(z, Ns - z),
            "mth_lo": mth_lo, "mth_hi": mth_hi,
            "mth_6dec": [fmt_6dec_floor(mth_lo), fmt_6dec_ceil(mth_hi)],
            "cscr_lo": c_lo, "cscr_hi": c_hi,
            "cscr_6dec": [fmt_6dec_floor(c_lo), fmt_6dec_ceil(c_hi)],
            "phi_sq_lo": p_lo, "phi_sq_hi": p_hi,
            "phi_sq_6dec": [fmt_6dec_floor(p_lo), fmt_6dec_ceil(p_hi)],
            "cinf_lo": i_lo, "cinf_hi": i_hi,
            "cinf_6dec": [fmt_6dec_floor(i_lo), fmt_6dec_ceil(i_hi)],
        })

    # =========================================================================
    # Table 2: Exact 1D periodic spatial-ring SU(2) vs SU(3) N_f = 2 (6 rows)
    # =========================================================================
    t2_specs = [
        # (N, m_num, m_den, Ns, z)
        (2, 1, 2, 6, 1),
        (2, 1, 2, 6, 2),
        (3, 1, 2, 6, 1),
        (3, 1, 2, 6, 2),
        (3, 1, 2, 6, 3),
        (3, 1, 1, 6, 2),
    ]
    table2 = []
    for N, m_num, m_den, Ns, z in t2_specs:
        r = exact_1d_spatial_screening(N, m_num, m_den, Ns, z)
        c_lo, c_hi = to_int_floor(r["c_scr"]), to_int_ceil(r["c_scr"])
        p_lo, p_hi = to_int_floor(r["phi_sq"]), to_int_ceil(r["phi_sq"])
        i_lo, i_hi = to_int_floor(r["c_inf"]), to_int_ceil(r["c_inf"])
        table2.append({
            "N": N, "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Ns": Ns, "z": z, "d": min(z, Ns - z),
            "cscr_lo": c_lo, "cscr_hi": c_hi,
            "cscr_6dec": [fmt_6dec_floor(c_lo), fmt_6dec_ceil(c_hi)],
            "phi_sq_lo": p_lo, "phi_sq_hi": p_hi,
            "phi_sq_6dec": [fmt_6dec_floor(p_lo), fmt_6dec_ceil(p_hi)],
            "cinf_lo": i_lo, "cinf_hi": i_hi,
            "cinf_6dec": [fmt_6dec_floor(i_lo), fmt_6dec_ceil(i_hi)],
        })

    # =========================================================================
    # Table 3: Certified 4D Bakry-Emery exponentially distance-decaying
    #          spatial screening concentration (gamma = 1/100, 0 <= z <= Ns/2) (8 rows)
    #   B_scr(z, m) = 4 Phi(z, m)^2 [ (1/2) Phi(z/2, m)^4 + Phi(max(z-1,0)/2, m)^4 ]
    #   B_scr(0, m) = 6 / m^6
    #   N V Var(C_scr^{slice}(z)) <= B_scr(z, m) / kappa_QCD
    #   c_scr(z, m) = kappa_QCD / (2 B_scr(z, m))
    #   Gain(z, m) = B_scr(0, m) / B_scr(z, m)
    # =========================================================================
    t3_specs = [
        # (N, Nf, m, z) at gamma = 1/100
        (3, 0, 3, 0),
        (3, 0, 3, 2),
        (3, 0, 3, 4),
        (3, 0, 3, 6),
        (3, 2, 3, 2),
        (3, 2, 3, 4),
        (3, 2, 3, 6),
        (4, 2, 3, 4),
    ]
    table3 = []
    S18 = 10**18
    for N, Nf, m, z in t3_specs:
        g = Fraction(1, 100)
        kap_q = Fraction(N) * (Fraction(1, 2) - 24 * g)
        if Nf > 0:
            kap_q -= Fraction(Nf * (m + 1), 2 * m * m)
        assert kap_q > 0
        kap_iv = iv_from_frac(kap_q.numerator, kap_q.denominator)
        m_iv = mp.iv.mpf(m)

        phi_z = iv_phi_half_int(2 * z, m_iv)
        phi_half = iv_phi_half_int(z, m_iv)
        phi_zm1_half = iv_phi_half_int(max(z - 1, 0), m_iv)

        B_val = mp.iv.mpf(4) * (phi_z ** 2) * (iv_from_frac(1, 2) * (phi_half ** 4) + (phi_zm1_half ** 4))
        B0_val = iv_from_frac(6, m ** 6)
        nv_var = B_val / kap_iv
        c_scr_r = kap_iv / (mp.iv.mpf(2) * B_val)
        gain = B0_val / B_val

        k_lo = (kap_q.numerator * SCALE) // kap_q.denominator
        # Use 10^24 scale for tiny B_scr(6, 3) ~ 2.4e-14 so integer bounds have >= 10 significant digits!
        S24 = 10**24
        b_lo, b_hi = to_int_floor(B_val, S24), to_int_ceil(B_val, S24)
        nv_lo, nv_hi = to_int_floor(nv_var, S24), to_int_ceil(nv_var, S24)
        c_r_lo, c_r_hi = to_int_floor(c_scr_r, 10**4), to_int_ceil(c_scr_r, 10**4)
        g_lo, g_hi = to_int_floor(gain, 10**4), to_int_ceil(gain, 10**4)

        table3.append({
            "N": N, "Nf": Nf, "m": m, "z": z,
            "gamma_num": 1, "gamma_den": 100,
            "kappa_lo": k_lo,
            "kappa_6dec_lo": fmt_6dec_floor(k_lo),
            "B24_lo": b_lo, "B24_hi": b_hi,
            "nv_var24_lo": nv_lo, "nv_var24_hi": nv_hi,
            "cscr4_lo": c_r_lo, "cscr4_hi": c_r_hi,
            "gain4_lo": g_lo, "gain4_hi": g_hi,
            "B_sci_hi": fmt_sci_hi(B_val),
            "nv_var_sci_hi": fmt_sci_hi(nv_var),
            "cscr_sci_lo": fmt_sci_lo(c_scr_r),
            "gain_sci_lo": fmt_sci_lo(gain),
        })

    out = {
        "paper_id": "ARR-2026-0HA9ZD2SWC9X2B63",
        "scale": SCALE,
        "dps": 140,
        "table1_2d_thermal": table1,
        "table2_1d_suN": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_screening_mass.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (2D Thermal Spatial Screening) ===")
    for r in table1:
        print(
            f"m={r['m_str']:>3} Ns={r['Ns']} Nt={r['Nt']:>2} z={r['z']} | m_th={r['mth_6dec']} | "
            f"C_scr={r['cscr_6dec']} | Phi_th^2={r['phi_sq_6dec']} | inf={r['cinf_6dec']}"
        )
    print("\n=== TABLE 2 (1D Spatial-Ring SU(2)/SU(3) N_f = 2) ===")
    for r in table2:
        print(
            f"N={r['N']} m={r['m_str']:>3} Ns={r['Ns']} z={r['z']} | C_scr={r['cscr_6dec']} | "
            f"Phi^2={r['phi_sq_6dec']} | inf={r['cinf_6dec']}"
        )
    print("\n=== TABLE 3 (4D Bakry-Emery Spatial Screening Concentration) ===")
    for r in table3:
        print(
            f"N={r['N']} Nf={r['Nf']} m={r['m']} z={r['z']} | kap>={r['kappa_6dec_lo']} | "
            f"B<={r['B_sci_hi']} | NV*Var<={r['nv_var_sci_hi']} | c>={r['cscr_sci_lo']} | Gain>={r['gain_sci_lo']}"
        )
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
