"""
YM-87 (ARR-2026-51Z1XWEN0W8T19JW):
Certified 140-digit purely algebraic interval arithmetic (mp.mp.dps = mp.iv.dps = 140,
ZERO black-box special functions, ZERO quadrature, ZERO transcendental calls) for:
  - Table 1: Exact 2D staggered pseudoscalar C_pi(t), local vector C_{rho_1}(t), Weingarten
             splitting Delta_{pi-rho}(t) = C_pi(t) - C_{rho_1}(t) >= 0, and all-coupling
             Combes-Thomas ceiling Phi(d(t), m)^2 across Ns in {4, 6, 8, 12} (10 rows),
             exhibiting both positive heavy-quark C_{rho_1} and negative oscillating light-quark C_{rho_1}.
  - Table 2: Exact 1D anti-periodic SU(2) and SU(3) N_f = 2 pseudoscalar correlator <C_pi^{1D}(t)>
             via exact rational polynomials Z_N(c) and J_N(c) (J_2 = 2c^2 + 1/2, J_3 = 3c^4 + c^2 - c + 11/16)
             against Phi(d(t), m)^2 and Nt -> inf limit e^{-2 t mu}/(m^2 + 1) (6 rows).
  - Table 3: Certified 4D Bakry-Emery exponentially distance-decaying concentration ceilings for
             C_pi(t), C_{rho_k}(t) (prefactor B(t, m)) and Weingarten splitting Delta_{pi-rho_k}(t)
             (prefactor 4 B(t, m)) at gamma = 1/100 (decay rate 4 arcsinh(m), > 3.69e11x gain at t = 6!) (8 rows).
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


def spatial_sin2_list(Ns):
    """Exact quadratic-radical list of (multiplicity, sin^2(2*pi*j/Ns)) for Ns in {4, 6, 8, 12}."""
    if Ns == 4:
        return [(2, iv_from_frac(0, 1)), (2, iv_from_frac(1, 1))]
    if Ns == 6:
        return [(2, iv_from_frac(0, 1)), (4, iv_from_frac(3, 4))]
    if Ns == 8:
        return [(2, iv_from_frac(0, 1)), (4, iv_from_frac(1, 2)), (2, iv_from_frac(1, 1))]
    if Ns == 12:
        return [
            (2, iv_from_frac(0, 1)),
            (4, iv_from_frac(1, 4)),
            (4, iv_from_frac(3, 4)),
            (2, iv_from_frac(1, 1)),
        ]
    raise ValueError(f"Unsupported Ns={Ns}")


def exact_2d_pi_rho(m_num, m_den, Ns, Nt, t):
    """Exact 2D free staggered C_pi(t), C_{rho_1}(t), and Delta_{pi-rho}(t) (anti-periodic temporal BCs)."""
    assert Nt % 2 == 0 and 0 <= t < Nt
    m_iv = iv_from_frac(m_num, m_den)
    m2 = m_iv * m_iv
    modes = spatial_sin2_list(Ns)
    c_pi = mp.iv.mpf(0)
    c_rho = mp.iv.mpf(0)
    for mult, s2 in modes:
        mj2 = m2 + s2
        mj = mp.iv.sqrt(mj2)
        emu = iv_emu(mj)
        ch2 = mj2 + mp.iv.mpf(1)
        ch_half = iv_cosh_kmu(emu, Nt // 2)
        diff = abs(Nt // 2 - t)
        if t % 2 == 0:
            sh_d = iv_sinh_kmu(emu, diff)
            base = (sh_d * sh_d) / (ch2 * ch_half * ch_half)
            c_pi = c_pi + mp.iv.mpf(mult) * base
            c_rho = c_rho + mp.iv.mpf(mult) * ((m2 - s2) / mj2) * base
        else:
            ch_d = iv_cosh_kmu(emu, diff)
            base = (ch_d * ch_d) / (ch2 * ch_half * ch_half)
            c_pi = c_pi + mp.iv.mpf(mult) * base
            c_rho = c_rho + mp.iv.mpf(mult) * base
    c_pi = c_pi / mp.iv.mpf(Ns)
    c_rho = c_rho / mp.iv.mpf(Ns)
    delta = c_pi - c_rho
    d = min(t, Nt - t)
    phi_sq = iv_phi_half_int(2 * d, m_iv) ** 2
    assert iv_lo(delta) >= -mp.mpf("1e-120")
    assert max(abs(iv_lo(c_rho)), abs(iv_hi(c_rho))) <= iv_hi(c_pi) + mp.mpf("1e-120")
    assert iv_hi(c_pi) <= iv_hi(phi_sq)
    return {"c_pi": c_pi, "c_rho": c_rho, "delta": delta, "phi_sq": phi_sq}


def eval_poly(coeffs, x):
    acc = mp.iv.mpf(0)
    for deg, fr in coeffs:
        acc = acc + iv_from_frac(fr.numerator, fr.denominator) * (x ** deg)
    return acc


# Anti-periodic 1D N_f = 2 exact Weyl polynomials
Z2_AP = [(4, Fraction(1)), (2, Fraction(3, 2)), (0, Fraction(1, 8))]
Z2P_AP = [(3, Fraction(4)), (1, Fraction(3))]
J2_AP = [(2, Fraction(2)), (0, Fraction(1, 2))]

Z3_AP = [
    (6, Fraction(1)), (4, Fraction(-1, 2)), (3, Fraction(1)),
    (2, Fraction(3, 16)), (1, Fraction(-3, 8)), (0, Fraction(1, 8)),
]
Z3P_AP = [
    (5, Fraction(6)), (3, Fraction(-2)), (2, Fraction(3)),
    (1, Fraction(3, 8)), (0, Fraction(-3, 8)),
]
J3_AP = [(4, Fraction(3)), (2, Fraction(1)), (1, Fraction(-1)), (0, Fraction(11, 16))]


def exact_1d_pi_ap(N, m_num, m_den, Nt, t):
    """Exact 1D anti-periodic SU(N) (N in {2, 3}) N_f = 2 pseudoscalar correlator <C_pi^{1D}(t)>."""
    assert N in (2, 3) and Nt % 2 == 0 and 0 <= t < Nt
    m_iv = iv_from_frac(m_num, m_den)
    emu = iv_emu(m_iv)
    ch2 = m_iv * m_iv + mp.iv.mpf(1)
    c = iv_cosh_kmu(emu, Nt)
    S = iv_sinh_kmu(emu, Nt)
    if N == 2:
        Z, Zp, J = eval_poly(Z2_AP, c), eval_poly(Z2P_AP, c), eval_poly(J2_AP, c)
    else:
        Z, Zp, J = eval_poly(Z3_AP, c), eval_poly(Z3P_AP, c), eval_poly(J3_AP, c)
    s1 = (Zp / Z) / mp.iv.mpf(2 * N)
    s2 = (J / Z) / mp.iv.mpf(N)
    if t % 2 == 0:
        tau = iv_sinh_kmu(emu, Nt - t) * iv_sinh_kmu(emu, t)
        c_pi = (S * S * s2 - mp.iv.mpf(2) * tau * s1) / ch2
    else:
        tau = iv_cosh_kmu(emu, Nt - t) * iv_cosh_kmu(emu, t)
        c_pi = (mp.iv.mpf(2) * tau * s1 - S * S * s2) / ch2
    d = min(t, Nt - t)
    phi_sq = iv_phi_half_int(2 * d, m_iv) ** 2
    c_inf = (mp.iv.mpf(1) / (emu ** (2 * t))) / ch2
    assert iv_lo(c_pi) > 0 and iv_hi(c_pi) <= iv_hi(phi_sq)
    return {"c_pi": c_pi, "phi_sq": phi_sq, "c_inf": c_inf}


def main():
    # Table 1: Exact 2D pi vs rho_1 Weingarten splitting (10 rows)
    t1_specs = [
        # (m_num, m_den, Ns, Nt, t)
        (1, 4, 4, 8, 0),
        (1, 4, 4, 8, 2),
        (1, 2, 4, 8, 0),
        (1, 2, 4, 8, 2),
        (1, 2, 6, 8, 0),
        (1, 2, 6, 8, 2),
        (1, 2, 8, 8, 2),
        (1, 2, 12, 8, 2),
        (1, 1, 6, 8, 2),
        (2, 1, 6, 8, 2),
    ]
    table1 = []
    for m_num, m_den, Ns, Nt, t in t1_specs:
        r = exact_2d_pi_rho(m_num, m_den, Ns, Nt, t)
        pi_lo, pi_hi = to_int_floor(r["c_pi"]), to_int_ceil(r["c_pi"])
        rh_lo, rh_hi = to_int_floor(r["c_rho"]), to_int_ceil(r["c_rho"])
        dl_lo, dl_hi = to_int_floor(r["delta"]), to_int_ceil(r["delta"])
        ph_lo, ph_hi = to_int_floor(r["phi_sq"]), to_int_ceil(r["phi_sq"])
        table1.append({
            "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Ns": Ns, "Nt": Nt, "t": t, "d": min(t, Nt - t),
            "cpi_lo": pi_lo, "cpi_hi": pi_hi,
            "cpi_6dec": [fmt_6dec_signed_floor(pi_lo), fmt_6dec_signed_ceil(pi_hi)],
            "crho_lo": rh_lo, "crho_hi": rh_hi,
            "crho_6dec": [fmt_6dec_signed_floor(rh_lo), fmt_6dec_signed_ceil(rh_hi)],
            "delta_lo": dl_lo, "delta_hi": dl_hi,
            "delta_6dec": [fmt_6dec_signed_floor(dl_lo), fmt_6dec_signed_ceil(dl_hi)],
            "phi_sq_lo": ph_lo, "phi_sq_hi": ph_hi,
            "phi_sq_6dec": [fmt_6dec_signed_floor(ph_lo), fmt_6dec_signed_ceil(ph_hi)],
        })

    # Table 2: Exact 1D anti-periodic SU(2) and SU(3) N_f = 2 (6 rows)
    t2_specs = [
        (2, 1, 2, 6, 1),
        (2, 1, 2, 6, 2),
        (3, 1, 2, 6, 1),
        (3, 1, 2, 6, 2),
        (3, 1, 2, 6, 3),
        (3, 1, 1, 6, 2),
    ]
    table2 = []
    for N, m_num, m_den, Nt, t in t2_specs:
        r = exact_1d_pi_ap(N, m_num, m_den, Nt, t)
        pi_lo, pi_hi = to_int_floor(r["c_pi"]), to_int_ceil(r["c_pi"])
        ph_lo, ph_hi = to_int_floor(r["phi_sq"]), to_int_ceil(r["phi_sq"])
        in_lo, in_hi = to_int_floor(r["c_inf"]), to_int_ceil(r["c_inf"])
        table2.append({
            "N": N, "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Nt": Nt, "t": t, "d": min(t, Nt - t),
            "cpi_lo": pi_lo, "cpi_hi": pi_hi,
            "cpi_6dec": [fmt_6dec_signed_floor(pi_lo), fmt_6dec_signed_ceil(pi_hi)],
            "phi_sq_lo": ph_lo, "phi_sq_hi": ph_hi,
            "phi_sq_6dec": [fmt_6dec_signed_floor(ph_lo), fmt_6dec_signed_ceil(ph_hi)],
            "cinf_lo": in_lo, "cinf_hi": in_hi,
            "cinf_6dec": [fmt_6dec_signed_floor(in_lo), fmt_6dec_signed_ceil(in_hi)],
        })

    # Table 3: Certified 4D Bakry-Emery concentration for C_pi(t), C_{rho_k}(t), and Delta_{pi-rho_k}(t) (8 rows)
    #   N V Var(C_pi(t)), N V Var(C_{rho_k}(t)) <= B(t, m) / kappa_QCD
    #   N V Var(Delta_{pi-rho_k}(t))            <= 4 B(t, m) / kappa_QCD
    #   Herbst rate for Delta_{pi-rho_k}(t): c_Delta = kappa_QCD / (8 B(t, m))
    t3_specs = [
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
    S24 = 10**24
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

        B_val = mp.iv.mpf(4) * (phi_t ** 2) * (iv_from_frac(1, 2) * (phi_half ** 4) + (phi_tm1_half ** 4))
        B0_val = iv_from_frac(6, m ** 6)
        nv_rho = B_val / kap_iv
        nv_del = mp.iv.mpf(4) * B_val / kap_iv
        c_del = kap_iv / (mp.iv.mpf(8) * B_val)
        gain = B0_val / B_val

        k_lo = (kap_q.numerator * SCALE) // kap_q.denominator
        table3.append({
            "N": N, "Nf": Nf, "m": m, "t": t,
            "k_num": kap_q.numerator, "k_den": kap_q.denominator,
            "kappa_lo": k_lo, "kappa_6dec_lo": fmt_6dec_signed_floor(k_lo),
            "B24_lo": to_int_floor(B_val, S24), "B24_hi": to_int_ceil(B_val, S24),
            "nv_rho24_lo": to_int_floor(nv_rho, S24), "nv_rho24_hi": to_int_ceil(nv_rho, S24),
            "nv_del24_lo": to_int_floor(nv_del, S24), "nv_del24_hi": to_int_ceil(nv_del, S24),
            "cdel4_lo": to_int_floor(c_del, 10**4), "cdel4_hi": to_int_ceil(c_del, 10**4),
            "gain4_lo": to_int_floor(gain, 10**4), "gain4_hi": to_int_ceil(gain, 10**4),
            "B_sci_hi": fmt_sci_hi(B_val),
            "nv_rho_sci_hi": fmt_sci_hi(nv_rho),
            "nv_del_sci_hi": fmt_sci_hi(nv_del),
            "cdel_sci_lo": fmt_sci_lo(c_del),
            "gain_sci_lo": fmt_sci_lo(gain),
        })

    out = {
        "paper_id": "ARR-2026-51Z1XWEN0W8T19JW",
        "scale": SCALE,
        "dps": 140,
        "table1_2d_pi_rho": table1,
        "table2_1d_suN": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_vector_rho.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (2D pi vs rho_1 Weingarten Splitting) ===")
    for r in table1:
        print(f"m={r['m_str']:>3} Ns={r['Ns']:>2} Nt={r['Nt']} t={r['t']} | pi={r['cpi_6dec']} | rho={r['crho_6dec']} | Delta={r['delta_6dec']} | Phi^2={r['phi_sq_6dec']}")
    print("\n=== TABLE 2 (1D Anti-Periodic SU(2)/SU(3) N_f = 2) ===")
    for r in table2:
        print(f"N={r['N']} m={r['m_str']:>3} Nt={r['Nt']} t={r['t']} | pi={r['cpi_6dec']} | Phi^2={r['phi_sq_6dec']} | inf={r['cinf_6dec']}")
    print("\n=== TABLE 3 (4D Bakry-Emery pi/rho/Delta Concentration) ===")
    for r in table3:
        print(f"N={r['N']} Nf={r['Nf']} m={r['m']} t={r['t']} | kap>={r['kappa_6dec_lo']} | NV*Var(rho)<={r['nv_rho_sci_hi']} | NV*Var(Del)<={r['nv_del_sci_hi']} | c_Del>={r['cdel_sci_lo']} | Gain>={r['gain_sci_lo']}")
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
