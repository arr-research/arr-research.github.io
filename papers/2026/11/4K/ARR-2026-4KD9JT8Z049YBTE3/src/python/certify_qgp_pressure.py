"""
YM-89 (ARR-2026-4KD9JT8Z049YBTE3):
Certified 140-digit purely algebraic interval arithmetic (mp.mp.dps = mp.iv.dps = 140,
ZERO black-box special functions, ZERO quadrature, ZERO transcendental calls) for:
  - Table 1: Exact 2D finite-temperature staggered quark temporal kinetic density eps_F^{2D},
             spatial kinetic density sigma_sp^{2D}, UV-finite enthalpy/entropy anisotropy
             A_F^{2D} = eps_F^{2D} - sigma_sp^{2D}, and exact 2D chiral/magnetic lower floor
             across m in {0, 1/2, 1, 2}, Ns in {4, 6, 8, 12}, Nt in {4, 6, 8} (10 rows),
             including exact rational checkpoints (3/5, 2/5, 1/5), (4/7, 3/7, 1/7), (7/12, 5/12, 1/6),
             (4/9, 1/3, 1/9), and (7/27, 2/9, 1/27).
  - Table 2: Exact 1D anti-periodic SU(2) and SU(3) N_f = 2 quark energy density <eps_F^{1D}>_N =
             1 - m <Sigma^{1D}>_N and algebraic thermal pressure exponential
             E_P(T) := exp(Nt * Delta p_F^{1D}(T)) = 2^{2N} Z_N(cosh(Nt mu)) e^{-2N Nt mu} > 1
             via exact rational Weyl polynomials Z_2(c), Z_3(c) (6 rows).
  - Table 3: Certified 4D Bakry-Emery volume-independent variance ceilings and sub-Gaussian
             Herbst concentration rates for eps_F(U) (prefactor B_eps = (m^2+2m+2)/(2 m^4)) and
             QGP enthalpy anisotropy A_F(U) (prefactor B_A = (5 m^2+24 m+36)/(9 m^4)) at gamma=1/100 (8 rows).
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


def fmt_frac_floor_6dec(fr):
    val12 = (fr.numerator * SCALE) // fr.denominator
    return val12, fmt_6dec_signed_floor(val12)


def fmt_frac_ceil_6dec(fr):
    val12 = -((-(fr.numerator * SCALE)) // fr.denominator)
    return val12, fmt_6dec_signed_ceil(val12)


def iv_emu(m_iv):
    return m_iv + mp.iv.sqrt(m_iv * m_iv + mp.iv.mpf(1))


def iv_cosh_kmu(emu, k):
    ek = emu ** k
    return (ek + mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def iv_sinh_kmu(emu, k):
    ek = emu ** k
    return (ek - mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def iv_tanh_kmu(emu, k):
    e2k = emu ** (2 * k)
    return (e2k - mp.iv.mpf(1)) / (e2k + mp.iv.mpf(1))


def spatial_sin2_list(Ns):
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


def matsubara_sin2_list(Nt):
    """Exact quadratic-radical list of (multiplicity, sin^2((2r+1)*pi/Nt)) for Nt in {4, 6, 8}."""
    if Nt == 4:
        return [(4, iv_from_frac(1, 2))]
    if Nt == 6:
        return [(4, iv_from_frac(1, 4)), (2, iv_from_frac(1, 1))]
    if Nt == 8:
        s2 = mp.iv.sqrt(mp.iv.mpf(2))
        return [(4, (mp.iv.mpf(2) - s2) / mp.iv.mpf(4)), (4, (mp.iv.mpf(2) + s2) / mp.iv.mpf(4))]
    raise ValueError(f"Unsupported Nt={Nt}")


def exact_2d_qgp(m_num, m_den, Ns, Nt):
    assert Nt % 2 == 0 and Ns % 2 == 0
    m_iv = iv_from_frac(m_num, m_den)
    m2 = m_iv * m_iv
    modes = spatial_sin2_list(Ns)
    eps_acc = mp.iv.mpf(0)
    sp_acc = mp.iv.mpf(0)
    for mult, s2 in modes:
        if m_num == 0 and iv_hi(s2) == 0:
            eps_acc = eps_acc + mp.iv.mpf(mult)
        else:
            mj2 = m2 + s2
            mj = mp.iv.sqrt(mj2)
            emu = iv_emu(mj)
            th = iv_tanh_kmu(emu, Nt // 2) / mp.iv.sqrt(mj2 + mp.iv.mpf(1))
            eps_acc = eps_acc + mp.iv.mpf(mult) * (mp.iv.mpf(1) - mj * th)
            sp_acc = sp_acc + mp.iv.mpf(mult) * (s2 / mj) * th
    eps_f = eps_acc / mp.iv.mpf(Ns)
    sig_sp = sp_acc / mp.iv.mpf(Ns)
    a_f = eps_f - sig_sp
    # Exact static-magnetic 2D lower floor: (1/Nt) sum_r sin^2(w_r) / (m^2 + 1 + sin^2(w_r))
    lb_acc = mp.iv.mpf(0)
    for mult, w2 in matsubara_sin2_list(Nt):
        lb_acc = lb_acc + mp.iv.mpf(mult) * w2 / (m2 + mp.iv.mpf(1) + w2)
    eps_lb = lb_acc / mp.iv.mpf(Nt)
    assert iv_lo(eps_f) >= iv_lo(eps_lb) - mp.mpf("1e-120")
    assert iv_lo(a_f) > 0
    return {"eps": eps_f, "sp": sig_sp, "af": a_f, "eps_lb": eps_lb}


def eval_poly(coeffs, x):
    acc = mp.iv.mpf(0)
    for deg, fr in coeffs:
        acc = acc + iv_from_frac(fr.numerator, fr.denominator) * (x ** deg)
    return acc


Z2_AP = [(4, Fraction(1)), (2, Fraction(3, 2)), (0, Fraction(1, 8))]
Z2P_AP = [(3, Fraction(4)), (1, Fraction(3))]

Z3_AP = [
    (6, Fraction(1)), (4, Fraction(-1, 2)), (3, Fraction(1)),
    (2, Fraction(3, 16)), (1, Fraction(-3, 8)), (0, Fraction(1, 8)),
]
Z3P_AP = [
    (5, Fraction(6)), (3, Fraction(-2)), (2, Fraction(3)),
    (1, Fraction(3, 8)), (0, Fraction(-3, 8)),
]


def exact_1d_qgp(N, m_num, m_den, Nt):
    assert N in (2, 3) and Nt % 2 == 0
    m_iv = iv_from_frac(m_num, m_den)
    emu = iv_emu(m_iv)
    c = iv_cosh_kmu(emu, Nt)
    S = iv_sinh_kmu(emu, Nt)
    if N == 2:
        Z, Zp = eval_poly(Z2_AP, c), eval_poly(Z2P_AP, c)
    else:
        Z, Zp = eval_poly(Z3_AP, c), eval_poly(Z3P_AP, c)
    s1 = (Zp / Z) / mp.iv.mpf(2 * N)
    # 1D Sigma(W) = (S / sqrt(m^2 + 1)) * s1(W) -> eps_F = 1 - m * Sigma
    eps_1d = mp.iv.mpf(1) - (m_iv * S / mp.iv.sqrt(m_iv * m_iv + mp.iv.mpf(1))) * s1
    # Zero-temperature limit: 1 - m / sqrt(m^2 + 1)
    eps_inf = mp.iv.mpf(1) - m_iv / mp.iv.sqrt(m_iv * m_iv + mp.iv.mpf(1))
    # Exact algebraic thermal pressure factor E_P = 2^{2N} Z_N(c) e^{-2 N Nt mu} > 1
    ep_fac = mp.iv.mpf(2 ** (2 * N)) * Z / (emu ** (2 * N * Nt))
    assert iv_lo(eps_1d) > 0 and iv_hi(eps_1d) < 1
    assert iv_lo(ep_fac) > 1
    return {"eps": eps_1d, "eps_inf": eps_inf, "ep_fac": ep_fac}


def main():
    # Table 1: Exact 2D finite-temperature QGP energy, spatial kinetic, enthalpy anisotropy, and magnetic floor (10 rows)
    t1_specs = [
        (0, 1, 6, 4),
        (0, 1, 6, 6),
        (0, 1, 8, 4),
        (0, 1, 12, 4),
        (0, 1, 12, 8),
        (1, 2, 6, 4),
        (1, 2, 6, 6),
        (1, 2, 12, 4),
        (1, 1, 6, 4),
        (2, 1, 6, 4),
    ]
    table1 = []
    for m_num, m_den, Ns, Nt in t1_specs:
        r = exact_2d_qgp(m_num, m_den, Ns, Nt)
        e_lo, e_hi = to_int_floor(r["eps"]), to_int_ceil(r["eps"])
        s_lo, s_hi = to_int_floor(r["sp"]), to_int_ceil(r["sp"])
        a_lo, a_hi = to_int_floor(r["af"]), to_int_ceil(r["af"])
        l_lo, l_hi = to_int_floor(r["eps_lb"]), to_int_ceil(r["eps_lb"])
        table1.append({
            "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Ns": Ns, "Nt": Nt,
            "eps_lo": e_lo, "eps_hi": e_hi,
            "eps_6dec": [fmt_6dec_signed_floor(e_lo), fmt_6dec_signed_ceil(e_hi)],
            "sp_lo": s_lo, "sp_hi": s_hi,
            "sp_6dec": [fmt_6dec_signed_floor(s_lo), fmt_6dec_signed_ceil(s_hi)],
            "af_lo": a_lo, "af_hi": a_hi,
            "af_6dec": [fmt_6dec_signed_floor(a_lo), fmt_6dec_signed_ceil(a_hi)],
            "lb_lo": l_lo, "lb_hi": l_hi,
            "lb_6dec": [fmt_6dec_signed_floor(l_lo), fmt_6dec_signed_ceil(l_hi)],
        })

    # Table 2: Exact 1D anti-periodic SU(2)/SU(3) N_f = 2 quark energy density & thermal pressure factor (6 rows)
    t2_specs = [
        (2, 1, 2, 4),
        (2, 1, 2, 6),
        (3, 1, 2, 4),
        (3, 1, 2, 6),
        (3, 1, 1, 4),
        (3, 1, 1, 6),
    ]
    table2 = []
    for N, m_num, m_den, Nt in t2_specs:
        r = exact_1d_qgp(N, m_num, m_den, Nt)
        e_lo, e_hi = to_int_floor(r["eps"]), to_int_ceil(r["eps"])
        i_lo, i_hi = to_int_floor(r["eps_inf"]), to_int_ceil(r["eps_inf"])
        p_lo, p_hi = to_int_floor(r["ep_fac"]), to_int_ceil(r["ep_fac"])
        table2.append({
            "N": N, "m_num": m_num, "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Nt": Nt,
            "eps_lo": e_lo, "eps_hi": e_hi,
            "eps_6dec": [fmt_6dec_signed_floor(e_lo), fmt_6dec_signed_ceil(e_hi)],
            "inf_lo": i_lo, "inf_hi": i_hi,
            "inf_6dec": [fmt_6dec_signed_floor(i_lo), fmt_6dec_signed_ceil(i_hi)],
            "ep_lo": p_lo, "ep_hi": p_hi,
            "ep_6dec": [fmt_6dec_signed_floor(p_lo), fmt_6dec_signed_ceil(p_hi)],
        })

    # Table 3: Certified 4D Bakry-Emery exact rational concentration ceilings for eps_F and A_F at gamma = 1/100 (8 rows)
    t3_specs = [
        (2, 0, 2),
        (3, 0, 2),
        (3, 0, 3),
        (3, 2, 2),
        (3, 2, 3),
        (3, 2, 4),
        (4, 2, 3),
        (5, 2, 3),
    ]
    table3 = []
    for N, Nf, m in t3_specs:
        g = Fraction(1, 100)
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g)
        if Nf > 0:
            kap -= Fraction(Nf * (m + 1), 2 * m * m)
        assert kap > 0
        b_eps = Fraction(m * m + 2 * m + 2, 2 * m ** 4)
        b_af = Fraction(5 * m * m + 24 * m + 36, 9 * m ** 4)
        v_eps = b_eps / kap
        v_af = b_af / kap
        c_eps = kap / (2 * b_eps)
        c_af = kap / (2 * b_af)

        k_lo, k_str = fmt_frac_floor_6dec(kap)
        ve_hi, ve_str = fmt_frac_ceil_6dec(v_eps)
        va_hi, va_str = fmt_frac_ceil_6dec(v_af)
        ce_lo, ce_str = fmt_frac_floor_6dec(c_eps)
        ca_lo, ca_str = fmt_frac_floor_6dec(c_af)
        table3.append({
            "N": N, "Nf": Nf, "m": m,
            "k_num": kap.numerator, "k_den": kap.denominator,
            "be_num": b_eps.numerator, "be_den": b_eps.denominator,
            "ba_num": b_af.numerator, "ba_den": b_af.denominator,
            "kappa_lo": k_lo, "kappa_6dec": k_str,
            "ve_hi": ve_hi, "ve_6dec": ve_str,
            "va_hi": va_hi, "va_6dec": va_str,
            "ce_lo": ce_lo, "ce_6dec": ce_str,
            "ca_lo": ca_lo, "ca_6dec": ca_str,
        })

    out = {
        "paper_id": "ARR-2026-4KD9JT8Z049YBTE3",
        "scale": SCALE,
        "dps": 140,
        "table1_2d_qgp": table1,
        "table2_1d_suN": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_qgp_pressure.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (2D Thermal QGP Energy, Spatial Kinetic, Enthalpy Anisotropy & Magnetic Floor) ===")
    for r in table1:
        print(f"m={r['m_str']:>3} Ns={r['Ns']:>2} Nt={r['Nt']} | eps={r['eps_6dec']} | sp={r['sp_6dec']} | A_F={r['af_6dec']} | lb={r['lb_6dec']}")
    print("\n=== TABLE 2 (1D Anti-Periodic SU(2)/SU(3) N_f = 2 Energy & Thermal Pressure Factor) ===")
    for r in table2:
        print(f"N={r['N']} m={r['m_str']:>3} Nt={r['Nt']} | eps={r['eps_6dec']} | inf={r['inf_6dec']} | E_P={r['ep_6dec']}")
    print("\n=== TABLE 3 (4D Bakry-Emery Concentration for eps_F and A_F) ===")
    for r in table3:
        print(f"N={r['N']} Nf={r['Nf']} m={r['m']} | kap>={r['kappa_6dec']} | NV*Var(eps)<={r['ve_6dec']} | NV*Var(A_F)<={r['va_6dec']} | c_eps>={r['ce_6dec']} | c_A>={r['ca_6dec']}")
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
