"""True 140-digit mpmath.iv interval certification for YM-73:
Exact Non-Perturbative Bounds for Lattice QCD Spatial Meson Screening Correlators,
All-Coupling Combes-Thomas Screening Mass Floors, Exact (1+1)D Matsubara-Polyakov
2*pi*T Thresholds, and Exponentially Distance-Decaying 4D Bakry-Emery Concentration.

Zero black-box special functions, zero numerical quadrature.
Certified at mp.mp.dps = 140, mp.iv.dps = 140, outward-rounded at scale 10^12.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
SCALE_IV = mp.iv.mpf(SCALE)


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def frac_iv(num: int, den: int = 1):
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def iv_sqrt_exact(x):
    a = iv_lo(x); b = iv_hi(x)
    assert a > 0
    y_lo = mp.mpf(1) if a < 1 else mp.mpf(a)
    for _ in range(36):
        y_lo = (y_lo + a / y_lo) / 2
    y_hi = mp.mpf(1) if b < 1 else mp.mpf(b)
    for _ in range(36):
        y_hi = (y_hi + b / y_hi) / 2
    eps = mp.mpf(10) ** (-130)
    y_lo *= (1 - eps); y_hi *= (1 + eps)
    assert iv_hi(mp.iv.mpf(y_lo) * mp.iv.mpf(y_lo)) <= a
    assert iv_lo(mp.iv.mpf(y_hi) * mp.iv.mpf(y_hi)) >= b
    return mp.iv.mpf([y_lo, y_hi])


def iv_pow_int(x, n: int):
    res = mp.iv.mpf(1); base = x; k = n
    while k > 0:
        if k & 1:
            res = res * base
        base = base * base
        k >>= 1
    return res


def iv_log_exact(x):
    """Certified 140-digit natural log via argument reduction (repeated sqrt) + atanh series.
    Zero black-box special functions.
    """
    assert iv_lo(x) > 0
    # Reduce x -> y = x^(1/2^k) so |y - 1| < 1e-4, then ln(x) = 2^k * ln(y)
    # Using ln(y) = 2 * sum_{n=0}^{M} t^(2n+1)/(2n+1) with t = (y-1)/(y+1)
    y = x
    k = 0
    while iv_hi(y) > mp.mpf("1.001") or iv_lo(y) < mp.mpf("0.999"):
        y = iv_sqrt_exact(y)
        k += 1
    t = (y - mp.iv.mpf(1)) / (y + mp.iv.mpf(1))
    t2 = t * t
    term = t
    s = mp.iv.mpf(0)
    M = 45  # |t| < 5e-4 => |t|^(2M+3) < 10^(-300)
    for n in range(M + 1):
        s = s + term / mp.iv.mpf(2 * n + 1)
        term = term * t2
    # Remainder bound: |R| <= |t|^(2M+3) / ((2M+3) * (1 - |t|^2))
    t_abs_hi = max(abs(iv_lo(t)), abs(iv_hi(t)))
    assert t_abs_hi < mp.mpf("0.01")
    rem = (t_abs_hi ** (2 * M + 3)) / ((2 * M + 3) * (1 - t_abs_hi * t_abs_hi))
    s_encl = mp.iv.mpf([iv_lo(s) - rem, iv_hi(s) + rem])
    return mp.iv.mpf(2 ** (k + 1)) * s_encl


def iv_asinh_exact(x):
    """Certified 140-digit arcsinh(x) = ln(x + sqrt(1 + x^2)) for x >= 0."""
    if iv_hi(x) == 0 and iv_lo(x) == 0:
        return mp.iv.mpf(0)
    return iv_log_exact(x + iv_sqrt_exact(mp.iv.mpf(1) + x * x))


def out_scaled(x) -> tuple[int, int]:
    lo_f = iv_lo(x * SCALE_IV)
    hi_f = iv_hi(x * SCALE_IV)
    lo_i = int(mp.floor(lo_f))
    hi_i = int(mp.ceil(hi_f))
    assert mp.mpf(lo_i) <= lo_f and mp.mpf(hi_i) >= hi_f
    return lo_i, hi_i


def fmt6(lo12: int, hi12: int) -> tuple[str, str]:
    lo6 = lo12 // 10**6
    hi6 = (hi12 + 10**6 - 1) // 10**6
    return f"{lo6 / 1e6:.6f}", f"{hi6 / 1e6:.6f}"


def phi_ct_iv(d: int, m_iv):
    """Exact optimal Combes-Thomas envelope Phi(d, m) = inf_{0 <= a < asinh(m)} e^{-a*d}/(m - sinh(a)).
    Returns (exp_alpha_star, Phi(d, m), Phi(d, m)^2).
    """
    if d == 0 or iv_hi(mp.iv.mpf(d) * m_iv) <= 1:
        phi = mp.iv.mpf(1) / m_iv
        return mp.iv.mpf(1), phi, phi * phi
    d_iv = mp.iv.mpf(d)
    disc = d_iv * d_iv * (m_iv * m_iv + mp.iv.mpf(1)) - mp.iv.mpf(1)
    ea = (d_iv * m_iv + iv_sqrt_exact(disc)) / mp.iv.mpf(d + 1)
    sh = (ea - mp.iv.mpf(1) / ea) / mp.iv.mpf(2)
    denom = m_iv - sh
    assert iv_lo(denom) > 0
    ea_d = iv_pow_int(ea, d)
    phi = mp.iv.mpf(1) / (ea_d * denom)
    return ea, phi, phi * phi


def eval_2d_polyakov_row(Nt: int, theta_label: str, sin2_list: list, m_frac: Fraction) -> dict:
    """Exact 140-digit (1+1)D static-Polyakov thermal screening observables.
    sin2_list holds exact 140-digit interval enclosures of sin^2(((2k+1)pi +- theta)/Nt)
    for all 2*Nt modes (k=0..Nt-1, sgn=+-1).
    """
    assert len(sin2_list) == 2 * Nt
    m = frac_iv(m_frac.numerator, m_frac.denominator)
    m2 = m * m
    # Exact screening mass M_scr = 2 * asinh(sqrt(m^2 + min_mode sin^2))
    min_s2_lo = min(iv_lo(s2) for s2 in sin2_list)
    # Find the exact mode achieving minimum
    min_s2 = min(sin2_list, key=lambda s2: iv_lo(s2))
    assert iv_lo(min_s2) == min_s2_lo
    M_scr = mp.iv.mpf(2) * iv_asinh_exact(iv_sqrt_exact(m2 + min_s2))

    # Exact spatial screening correlators C(z=0), C(z=2), C(z=4) and susceptibility chi_scr
    C0 = mp.iv.mpf(0)
    C2 = mp.iv.mpf(0)
    C4 = mp.iv.mpf(0)
    chi = mp.iv.mpf(0)
    for s2 in sin2_list:
        Mk2 = m2 + s2
        Mk = iv_sqrt_exact(Mk2)
        one_p_Mk2 = mp.iv.mpf(1) + Mk2
        emu = Mk + iv_sqrt_exact(one_p_Mk2)  # exp(mu_k)
        em2 = mp.iv.mpf(1) / (emu * emu)     # exp(-2 mu_k)
        em4 = em2 * em2                      # exp(-4 mu_k)
        em8 = em4 * em4                      # exp(-8 mu_k)
        C0 = C0 + mp.iv.mpf(1) / one_p_Mk2
        C2 = C2 + em4 / one_p_Mk2
        C4 = C4 + em8 / one_p_Mk2
        chi = chi + mp.iv.mpf(1) / (Mk * iv_sqrt_exact(one_p_Mk2))
    norm = mp.iv.mpf(2 * Nt)
    C0 = C0 / norm; C2 = C2 / norm; C4 = C4 / norm; chi = chi / norm
    return {"M_scr": M_scr, "C0": C0, "C2": C2, "C4": C4, "chi": chi}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Table 1: 8 rows — Exact all-coupling Combes-Thomas screening envelope Phi(d, m)^2
    # at m = 1 (2*asinh(1) = 1.762747...) across d in {0, 1, 2, 3, 4, 6, 8, 10}, plus m = 1/2 comparison!
    m1 = frac_iv(1, 1)
    m_half = frac_iv(1, 2)
    M_floor_1 = mp.iv.mpf(2) * iv_asinh_exact(m1)
    M_floor_half = mp.iv.mpf(2) * iv_asinh_exact(m_half)
    t1_ds = [0, 1, 2, 3, 4, 6, 8, 10]
    t1_rows = []
    for d in t1_ds:
        ea1, phi1, phi1_sq = phi_ct_iv(d, m1)
        ea_h, phi_h, phi_h_sq = phi_ct_iv(d, m_half)
        ea1_lo, ea1_hi = out_scaled(ea1)
        p1_lo, p1_hi = out_scaled(phi1_sq)
        ph_lo, ph_hi = out_scaled(phi_h_sq)
        t1_rows.append({
            "d": d,
            "ea1_lo": ea1_lo, "ea1_hi": ea1_hi, "ea1_6": fmt6(ea1_lo, ea1_hi),
            "phi1_sq_lo": p1_lo, "phi1_sq_hi": p1_hi, "phi1_sq_6": fmt6(p1_lo, p1_hi),
            "phih_sq_lo": ph_lo, "phih_sq_hi": ph_hi, "phih_sq_6": fmt6(ph_lo, ph_hi),
        })

    # Table 2: 6 rows — Exact (1+1)D static-Polyakov Matsubara 2*pi*T threshold vs center-twist collapse
    # at m = 1/5 across Nt=4 (theta in {0, pi/3, pi/2, 2pi/3, pi}) and Nt=6 (theta=0),
    # ALL using pure exact radicals sqrt(2), sqrt(3) — ZERO trig special functions!
    sq2 = iv_sqrt_exact(mp.iv.mpf(2))
    sq3 = iv_sqrt_exact(mp.iv.mpf(3))
    s_0 = mp.iv.mpf(0)
    s_12_lo = (mp.iv.mpf(2) - sq3) / mp.iv.mpf(4)   # sin^2(pi/12)
    s_12_hi = (mp.iv.mpf(2) + sq3) / mp.iv.mpf(4)   # sin^2(5pi/12)
    s_8_lo = (mp.iv.mpf(2) - sq2) / mp.iv.mpf(4)    # sin^2(pi/8)
    s_8_hi = (mp.iv.mpf(2) + sq2) / mp.iv.mpf(4)    # sin^2(3pi/8)
    s_6 = frac_iv(1, 4)                              # sin^2(pi/6)
    s_4 = frac_iv(1, 2)                              # sin^2(pi/4)
    s_3 = frac_iv(3, 4)                              # sin^2(pi/3)
    s_2 = mp.iv.mpf(1)                               # sin^2(pi/2)

    m_t2 = Fraction(1, 5)
    t2_specs = [
        # Nt=4: 2*Nt = 8 modes ((2k+1)pi +- theta)/4 for k=0,1,2,3
        (4, "0",      [s_4]*8),
        (4, "pi/3",   [s_6, s_3, s_3, s_6, s_3, s_6, s_6, s_3]),
        (4, "pi/2",   [s_8_lo, s_8_hi, s_8_hi, s_8_lo, s_8_hi, s_8_lo, s_8_lo, s_8_hi]),
        (4, "2pi/3",  [s_12_lo, s_12_hi, s_12_hi, s_12_lo, s_12_hi, s_12_lo, s_12_lo, s_12_hi]),
        (4, "pi",     [s_0, s_2, s_2, s_0, s_2, s_0, s_0, s_2]),
        # Nt=6, theta=0: 12 modes (pi/6 x4, pi/2 x4, 5pi/6 x4 => s_6 x8, s_2 x4)
        (6, "0",      [s_6]*8 + [s_2]*4),
    ]
    t2_rows = []
    for Nt, th_lbl, s2_list in t2_specs:
        r = eval_2d_polyakov_row(Nt, th_lbl, s2_list, m_t2)
        M_lo, M_hi = out_scaled(r["M_scr"])
        C0_lo, C0_hi = out_scaled(r["C0"])
        C2_lo, C2_hi = out_scaled(r["C2"])
        chi_lo, chi_hi = out_scaled(r["chi"])
        t2_rows.append({
            "Nt": Nt, "theta": th_lbl, "m": "1/5",
            "M_lo": M_lo, "M_hi": M_hi, "M_6": fmt6(M_lo, M_hi),
            "C0_lo": C0_lo, "C0_hi": C0_hi, "C0_6": fmt6(C0_lo, C0_hi),
            "C2_lo": C2_lo, "C2_hi": C2_hi, "C2_6": fmt6(C2_lo, C2_hi),
            "chi_lo": chi_lo, "chi_hi": chi_hi, "chi_6": fmt6(chi_lo, chi_hi),
        })

    # Table 3: 8 rows — Dynamical 4D SU(N) QCD (Nf=2, kappa_QCD > 0) EXPONENTIALLY DISTANCE-DECAYING
    # Combes-Thomas-Bakry-Emery variance ceilings & Herbst rates for C_PP^scr(z):
    #   V*Var(C_PP^scr(z)) <= 2 * Phi(d, m)^2 / (N * m^4 * kappa_QCD)
    #   c_scr(z)           =  N * m^4 * kappa_QCD / (4 * Phi(d, m)^2)
    t3_specs = [
        (3, Fraction(1, 100), 3, 0),
        (3, Fraction(1, 100), 3, 1),
        (3, Fraction(1, 100), 3, 2),
        (3, Fraction(1, 100), 3, 3),
        (3, Fraction(1, 100), 3, 4),
        (3, Fraction(1, 100), 4, 2),
        (4, Fraction(1, 100), 3, 2),
        (6, Fraction(1, 100), 3, 2),
    ]
    t3_rows = []
    for N, gam, m_int, d in t3_specs:
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m_int + 1, m_int * m_int)
        assert kap_q > 0
        kap_iv = frac_iv(kap_q.numerator, kap_q.denominator)
        m_iv = mp.iv.mpf(m_int)
        _, _, phi_sq = phi_ct_iv(d, m_iv)
        v_iv = mp.iv.mpf(2) * phi_sq / (mp.iv.mpf(N * (m_int**4)) * kap_iv)
        c_iv = mp.iv.mpf(N * (m_int**4)) * kap_iv / (mp.iv.mpf(4) * phi_sq)
        gain_iv = (mp.iv.mpf(1) / (m_iv * m_iv)) / phi_sq  # tightening factor over uniform d=0 bound

        kap_lo = (kap_q.numerator * SCALE) // kap_q.denominator
        _, v_hi = out_scaled(v_iv)
        c_lo, _ = out_scaled(c_iv)
        g_lo, _ = out_scaled(gain_iv)

        t3_rows.append({
            "N": N, "gamma_num": gam.numerator, "gamma_den": gam.denominator, "m": m_int, "d": d, "Nf": 2,
            "kappa_num": kap_q.numerator, "kappa_den": kap_q.denominator,
            "kappa_lo": kap_lo, "kappa_6_lo": f"{(kap_lo // 10**6) / 1e6:.6f}",
            "v_hi": v_hi, "v_6_hi": f"{((v_hi + 10**6 - 1) // 10**6) / 1e6:.6f}",
            "c_lo": c_lo, "c_6_lo": f"{(c_lo // 10**6) / 1e6:.6f}",
            "gain_lo": g_lo, "gain_6_lo": f"{(g_lo // 10**6) / 1e6:.6f}",
        })

    M1_lo, M1_hi = out_scaled(M_floor_1)
    Mh_lo, Mh_hi = out_scaled(M_floor_half)

    out = {
        "paper": "YM-73",
        "dps": 140,
        "scale": SCALE,
        "universal_floors": {
            "m1_lo": M1_lo, "m1_hi": M1_hi, "m1_6": fmt6(M1_lo, M1_hi),
            "mhalf_lo": Mh_lo, "mhalf_hi": Mh_hi, "mhalf_6": fmt6(Mh_lo, Mh_hi),
        },
        "table1_combes_thomas_envelope": t1_rows,
        "table2_2d_matsubara_polyakov": t2_rows,
        "table3_4d_qcd_exp_bakry_emery": t3_rows,
    }
    out_path = data_dir / "certs_meson_screening.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(f"UNIVERSAL FLOORS: 2*asinh(1)={fmt6(M1_lo, M1_hi)}, 2*asinh(1/2)={fmt6(Mh_lo, Mh_hi)}")
    print("=== TABLE 1 (Combes-Thomas Envelope Phi(d, m)^2) ===")
    for r in t1_rows:
        print(f"d={r['d']:2d}: ea(m=1)={r['ea1_6']} Phi^2(m=1)={r['phi1_sq_6']} Phi^2(m=1/2)={r['phih_sq_6']}")
    print("=== TABLE 2 ((1+1)D Matsubara-Polyakov m=1/5) ===")
    for r in t2_rows:
        print(f"Nt={r['Nt']} th={r['theta']:>5}: M_scr={r['M_6']} C0={r['C0_6']} C2={r['C2_6']} chi={r['chi_6']}")
    print("=== TABLE 3 (4D QCD Exp-Decaying Bakry-Emery Nf=2) ===")
    for r in t3_rows:
        print(f"N={r['N']} g={r['gamma_num']}/{r['gamma_den']} m={r['m']} d={r['d']}: kap>={r['kappa_6_lo']} VVar<={r['v_6_hi']} c>={r['c_6_lo']} gain>={r['gain_6_lo']}")
    print(f"Wrote {out_path} ({len(t1_rows)+len(t2_rows)+len(t3_rows)} rows).")


if __name__ == "__main__":
    main()
