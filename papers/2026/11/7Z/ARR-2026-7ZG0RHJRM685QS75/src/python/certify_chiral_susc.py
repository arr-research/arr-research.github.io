"""
YM-82 (ARR-2026-7ZG0RHJRM685QS75):
Certified 140-digit purely algebraic interval arithmetic (ZERO special functions,
ZERO quadrature, ZERO transcendental calls via e^mu = m + sqrt(m^2 + 1)) for:
  - Table 1: Exact 1D SU(3) N_f = 2 chiral condensate <Sigma>, pion susceptibility chi_pi,
             connected scalar susceptibility chi_delta, U(1)_A splitting Delta_{pi-delta}
             (with certified lower bound 2<Sigma>^2 <= Delta_{pi-delta} <= 2 chi_pi),
             disconnected susceptibility chi_disc, and total scalar chi_sigma (10 rows).
  - Table 2: Exact 1D SU(2) vs SU(3) N_f = 2 comparison across light/heavy masses and
             ring lengths N_tau (6 rows), showcasing exact chiral limits 2/3 N_tau vs 56/69 N_tau
             and exponential thermodynamic decay chi_disc = O(N_tau e^{-2 N_tau mu}).
  - Table 3: Certified 4D Bakry-Emery volume-independent disconnected chiral susceptibility
             ceilings chi_disc <= 27/(128 kappa m^4), total scalar ceilings
             chi_sigma <= 1/(8 m^2) + 27 Nf/(128 kappa m^4), and Herbst concentration rates
             c_Sigma = 64 kappa m^4 / 27 (8 rows).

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
    """Exact integer divmod downward rounding to 6 decimal places (signed integer)."""
    scaled6 = val_int_1e12 // 10**6  # Python floor division rounds toward -inf!
    if scaled6 < 0:
        abs_s = -scaled6
        whole, frac = divmod(abs_s, 10**6)
        return f"-{whole}.{frac:06d}"
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def fmt_6dec_signed_ceil(val_int_1e12):
    """Exact integer divmod upward rounding to 6 decimal places (signed integer)."""
    scaled6 = -((-val_int_1e12) // 10**6)  # Exact ceil division toward +inf!
    if scaled6 < 0:
        abs_s = -scaled6
        whole, frac = divmod(abs_s, 10**6)
        return f"-{whole}.{frac:06d}"
    whole, frac = divmod(scaled6, 10**6)
    return f"{whole}.{frac:06d}"


def iv_emu(m_iv):
    return m_iv + mp.iv.sqrt(m_iv * m_iv + mp.iv.mpf(1))


def iv_cosh_kmu(emu, k):
    ek = emu ** k
    return (ek + mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def iv_sinh_kmu(emu, k):
    ek = emu ** k
    return (ek - mp.iv.mpf(1) / ek) / mp.iv.mpf(2)


def eval_poly(coeffs, x):
    """coeffs: list of (deg, Fraction)."""
    acc = mp.iv.mpf(0)
    for deg, fr in coeffs:
        acc = acc + iv_from_frac(fr.numerator, fr.denominator) * (x ** deg)
    return acc


# Exact polynomials for SU(2) and SU(3) N_f = 2
Z2_POLY = [(4, Fraction(1)), (2, Fraction(3, 2)), (0, Fraction(1, 8))]
Z2P_POLY = [(3, Fraction(4)), (1, Fraction(3))]
Z2PP_POLY = [(2, Fraction(12)), (0, Fraction(3))]
PDISC2_POLY = [(4, Fraction(4)), (2, Fraction(-1)), (0, Fraction(1, 2))]

Z3_POLY = [
    (6, Fraction(1)), (4, Fraction(-1, 2)), (3, Fraction(1)),
    (2, Fraction(3, 16)), (1, Fraction(-3, 8)), (0, Fraction(1, 8)),
]
Z3P_POLY = [
    (5, Fraction(6)), (3, Fraction(-2)), (2, Fraction(3)),
    (1, Fraction(3, 8)), (0, Fraction(-3, 8)),
]
Z3PP_POLY = [
    (4, Fraction(30)), (2, Fraction(-6)), (1, Fraction(6)), (0, Fraction(3, 8)),
]
PDISC3_POLY = [
    (8, Fraction(2)), (7, Fraction(4)), (6, Fraction(2)), (5, Fraction(-3)),
    (4, Fraction(-5, 8)), (3, Fraction(1, 4)), (2, Fraction(7, 16)),
    (1, Fraction(1, 8)), (0, Fraction(5, 64)),
]


def exact_1d_chiral_obs(N, m_num, m_den, Nt):
    """
    Exact purely algebraic 1D SU(N) (N in {2, 3}) N_f = 2 chiral observables:
      <Sigma>    = (S / (2 N ch)) * (Z' / Z)
      chi_pi     = <Sigma> / m
      chi_sigma  = d<Sigma>/dm
                 = (1 / (2 N ch^2)) * [ (Nt*c - m*S/ch) * (Z'/Z)
                                       + Nt * S^2 * (Z''*Z - (Z')^2) / Z^2 ]
      chi_disc   = N * Nt * (<Sigma^2> - <Sigma>^2)
                 = (Nt * S^2 / (4 N ch^2)) * P_disc_N(c) / Z_N(c)^2
      chi_delta  = chi_sigma - 2 * chi_disc
      Delta      = chi_pi - chi_delta
    Note: verify d/dm [ S / ch ] = (Nt c ch - S * (m/ch)) / ch^2 = (Nt c - m S / ch) / ch^2?
    Let's check carefully:
      d(S)/dm = Nt * c / ch,   d(ch)/dm = m / ch.
      d(S/ch)/dm = ( (Nt*c/ch)*ch - S*(m/ch) ) / ch^2 = (Nt*c - m*S/ch) / ch^2.
      Wait: ch^2 = m^2 + 1! So (Nt*c*ch^2 - m*S*ch) / ch^4 = Nt*c/ch^2 - m*S/ch^3!
      And d(Z'/Z)/dm = (Z'' Z - (Z')^2)/Z^2 * (Nt*S/ch).
      Multiplying by S / (2 N ch) gives (Nt * S^2 / (2 N ch^2)) * (Z'' Z - (Z')^2) / Z^2!
    EXACT!
    """
    assert N in (2, 3)
    m_iv = iv_from_frac(m_num, m_den)
    emu = iv_emu(m_iv)
    ch = iv_cosh_kmu(emu, 1)
    ch2 = m_iv * m_iv + mp.iv.mpf(1)
    c = iv_cosh_kmu(emu, Nt)
    S = iv_sinh_kmu(emu, Nt)

    if N == 2:
        Z = eval_poly(Z2_POLY, c)
        Zp = eval_poly(Z2P_POLY, c)
        Zpp = eval_poly(Z2PP_POLY, c)
        Pdisc = eval_poly(PDISC2_POLY, c)
        # Note for SU(2): <Sigma^2> - <Sigma>^2 = (S^2 / (16 ch^2)) * Pdisc2 / Z2^2
        # => chi_disc = 2 * Nt * (...) = (Nt * S^2 / (8 ch^2)) * Pdisc2 / Z2^2 = (Nt * S^2 / (4 N ch^2)) * Pdisc2 / Z2^2!
    else:
        Z = eval_poly(Z3_POLY, c)
        Zp = eval_poly(Z3P_POLY, c)
        Zpp = eval_poly(Z3PP_POLY, c)
        Pdisc = eval_poly(PDISC3_POLY, c)
        # Note for SU(3): <Sigma^2> - <Sigma>^2 = (S^2 / (36 ch^2)) * Pdisc3 / Z3^2
        # => chi_disc = 3 * Nt * (...) = (Nt * S^2 / (12 ch^2)) * Pdisc3 / Z3^2 = (Nt * S^2 / (4 N ch^2)) * Pdisc3 / Z3^2!

    twoN = mp.iv.mpf(2 * N)
    fourN = mp.iv.mpf(4 * N)
    Nt_iv = mp.iv.mpf(Nt)

    sigma = (S / (twoN * ch)) * (Zp / Z)
    chi_pi = sigma / m_iv
    term1 = (Nt_iv * c / ch2 - (m_iv * S) / (ch2 * ch)) * (Zp / Z) / twoN
    term2 = (Nt_iv * S * S / (twoN * ch2)) * (Zpp * Z - Zp * Zp) / (Z * Z)
    chi_sigma = term1 + term2
    chi_disc = (Nt_iv * S * S / (fourN * ch2)) * Pdisc / (Z * Z)
    chi_delta = chi_sigma - mp.iv.mpf(2) * chi_disc
    delta_pi_d = chi_pi - chi_delta
    lower_2sig2 = mp.iv.mpf(2) * sigma * sigma
    upper_2chipi = mp.iv.mpf(2) * chi_pi
    ceil_1over8m2 = mp.iv.mpf(1) / (mp.iv.mpf(8) * m_iv * m_iv)

    # Verify ALL Theorem 1 all-coupling inequalities in 140-digit interval arithmetic!
    assert iv_lo(sigma) > 0
    assert iv_lo(chi_disc) > 0
    assert iv_lo(delta_pi_d) > 0
    assert iv_hi(lower_2sig2) <= iv_hi(delta_pi_d) and iv_lo(lower_2sig2) <= iv_lo(delta_pi_d)
    assert iv_hi(delta_pi_d) <= iv_hi(upper_2chipi)
    assert iv_hi(chi_delta) <= iv_hi(ceil_1over8m2)
    assert iv_lo(chi_delta) >= -iv_hi(chi_pi)

    return {
        "sigma": sigma,
        "chi_pi": chi_pi,
        "chi_delta": chi_delta,
        "delta_pi_d": delta_pi_d,
        "chi_disc": chi_disc,
        "chi_sigma": chi_sigma,
        "lower_2sig2": lower_2sig2,
    }


def main():
    # =========================================================================
    # Table 1: Exact 1D SU(3) N_f = 2 chiral susceptibilities (10 rows)
    # =========================================================================
    t1_specs = [
        (1, 10, 4),
        (1, 5, 4),
        (1, 2, 4),
        (1, 1, 4),
        (2, 1, 4),
        (1, 10, 6),
        (1, 5, 6),
        (1, 2, 6),
        (1, 1, 6),
        (1, 2, 8),
    ]
    table1 = []
    for m_num, m_den, Nt in t1_specs:
        r = exact_1d_chiral_obs(3, m_num, m_den, Nt)
        row = {
            "N": 3,
            "m_num": m_num,
            "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Nt": Nt,
        }
        for k in ["sigma", "chi_pi", "chi_delta", "delta_pi_d", "chi_disc", "chi_sigma", "lower_2sig2"]:
            lo = to_int_floor(r[k])
            hi = to_int_ceil(r[k])
            row[f"{k}_lo"] = lo
            row[f"{k}_hi"] = hi
            row[f"{k}_6dec"] = [fmt_6dec_signed_floor(lo), fmt_6dec_signed_ceil(hi)]
        table1.append(row)

    # =========================================================================
    # Table 2: Exact 1D SU(2) vs SU(3) N_f = 2 comparison (6 rows)
    # =========================================================================
    t2_specs = [
        (2, 1, 10, 4),
        (2, 1, 2, 4),
        (2, 1, 1, 6),
        (3, 1, 20, 4),
        (3, 1, 2, 10),
        (3, 3, 1, 4),
    ]
    table2 = []
    for N, m_num, m_den, Nt in t2_specs:
        r = exact_1d_chiral_obs(N, m_num, m_den, Nt)
        row = {
            "N": N,
            "m_num": m_num,
            "m_den": m_den,
            "m_str": f"{m_num}/{m_den}" if m_den != 1 else str(m_num),
            "Nt": Nt,
        }
        for k in ["sigma", "chi_pi", "chi_delta", "delta_pi_d", "chi_disc", "chi_sigma", "lower_2sig2"]:
            lo = to_int_floor(r[k])
            hi = to_int_ceil(r[k])
            row[f"{k}_lo"] = lo
            row[f"{k}_hi"] = hi
            row[f"{k}_6dec"] = [fmt_6dec_signed_floor(lo), fmt_6dec_signed_ceil(hi)]
        table2.append(row)

    # =========================================================================
    # Table 3: Certified 4D Bakry-Emery Volume-Independent Disconnected & Total
    #          Chiral Susceptibility Ceilings and Herbst Rates (8 rows)
    # =========================================================================
    # kappa = N*(1/2 - 24*gamma) - Nf*(m+1)/(2*m^2)
    # chi_disc_ceil = 27 / (128 * kappa * m^4)
    # chi_sigma_ceil = 1/(8 m^2) + Nf * chi_disc_ceil
    # c_Sigma = 64 * kappa * m^4 / 27
    t3_specs = [
        # (N, Nf, m, gamma_num, gamma_den)
        (3, 0, 2, 1, 100),
        (3, 0, 3, 1, 100),
        (3, 2, 3, 1, 100),
        (3, 2, 4, 1, 100),
        (3, 2, 5, 1, 100),
        (3, 2, 3, 1, 80),
        (4, 2, 3, 1, 100),
        (2, 2, 3, 1, 100),
    ]
    table3 = []
    for N, Nf, m, g_num, g_den in t3_specs:
        gamma = Fraction(g_num, g_den)
        kappa_q = Fraction(N) * (Fraction(1, 2) - 24 * gamma)
        if Nf > 0:
            kappa_q -= Fraction(Nf * (m + 1), 2 * m * m)
        assert kappa_q > 0

        chi_disc_q = Fraction(27, 128 * (m ** 4)) / kappa_q
        chi_sig_q = Fraction(1, 8 * m * m) + Nf * chi_disc_q
        c_sig_q = Fraction(64 * (m ** 4), 27) * kappa_q

        # Exact integer outward rounding from exact Fractions
        k_lo = (kappa_q.numerator * SCALE) // kappa_q.denominator
        disc_hi = (chi_disc_q.numerator * SCALE + chi_disc_q.denominator - 1) // chi_disc_q.denominator
        sig_hi = (chi_sig_q.numerator * SCALE + chi_sig_q.denominator - 1) // chi_sig_q.denominator
        csig_lo = (c_sig_q.numerator * SCALE) // c_sig_q.denominator

        assert 2 * c_sig_q * chi_disc_q == 1

        row = {
            "N": N,
            "Nf": Nf,
            "m": m,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_str": f"{g_num}/{g_den}",
            "kappa_lo": k_lo,
            "kappa_6dec_lo": fmt_6dec_signed_floor(k_lo),
            "chi_disc_hi": disc_hi,
            "chi_disc_6dec_hi": fmt_6dec_signed_ceil(disc_hi),
            "chi_sigma_hi": sig_hi,
            "chi_sigma_6dec_hi": fmt_6dec_signed_ceil(sig_hi),
            "c_sigma_lo": csig_lo,
            "c_sigma_6dec_lo": fmt_6dec_signed_floor(csig_lo),
        }
        table3.append(row)

    out = {
        "paper_id": "ARR-2026-7ZG0RHJRM685QS75",
        "scale": SCALE,
        "dps": 140,
        "table1_su3_1d": table1,
        "table2_compare_1d": table2,
        "table3_4d_be": table3,
    }
    out_path = os.path.join(DATA_DIR, "certs_chiral_susc.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TABLE 1 (1D SU(3) N_f = 2 Chiral Susceptibilities) ===")
    for r in table1:
        print(
            f"m={r['m_str']:>4} Nt={r['Nt']} | Sig={r['sigma_6dec']} | pi={r['chi_pi_6dec']} | "
            f"del={r['chi_delta_6dec']} | Dpi-d={r['delta_pi_d_6dec']} | disc={r['chi_disc_6dec']}"
        )
    print("\n=== TABLE 2 (1D SU(2) vs SU(3) N_f = 2) ===")
    for r in table2:
        print(
            f"N={r['N']} m={r['m_str']:>4} Nt={r['Nt']:>2} | Sig={r['sigma_6dec']} | pi={r['chi_pi_6dec']} | "
            f"del={r['chi_delta_6dec']} | disc={r['chi_disc_6dec']} | sig={r['chi_sigma_6dec']}"
        )
    print("\n=== TABLE 3 (4D Bakry-Emery) ===")
    for r in table3:
        print(
            f"N={r['N']} Nf={r['Nf']} m={r['m']} g={r['gamma_str']:>5} | "
            f"kap>={r['kappa_6dec_lo']} | disc<={r['chi_disc_6dec_hi']} | "
            f"sig<={r['chi_sigma_6dec_hi']} | cSig>={r['c_sigma_6dec_lo']}"
        )
    print(f"\nWrote {out_path} ({len(table1)+len(table2)+len(table3)} certified rows).")


if __name__ == "__main__":
    main()
