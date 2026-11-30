"""True 140-digit mpmath.iv interval certification for YM-72:
Exact Non-Perturbative Bounds for Lattice QCD Dirac Spectral Moments zeta_p,
Exact 1D SU(2) Quenched Chiral Divergence vs. Leutwyler-Smilga Finiteness
Threshold (p <= 2*Nf + 1), and 4D Bakry-Emery Chiral-Annihilation Concentration.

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
    for _ in range(32):
        y_lo = (y_lo + a / y_lo) / 2
    y_hi = mp.mpf(1) if b < 1 else mp.mpf(b)
    for _ in range(32):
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


def eval_1d_moments(Nt: int, m_frac: Fraction) -> dict:
    """Exact 140-digit zeta_1 and zeta_2 for Nf in {0, 1, 2} on 1D SU(2) staggered ring."""
    m = frac_iv(m_frac.numerator, m_frac.denominator)
    m2 = m * m
    ch = iv_sqrt_exact(mp.iv.mpf(1) + m2)
    ch2 = ch * ch
    emu = m + ch
    em_inv = ch - m
    c = (iv_pow_int(emu, Nt) + iv_pow_int(em_inv, Nt)) / mp.iv.mpf(2)
    s = (iv_pow_int(emu, Nt) - iv_pow_int(em_inv, Nt)) / mp.iv.mpf(2)
    c2 = c * c; c4 = c2 * c2
    Nt_iv = mp.iv.mpf(Nt)

    A = Nt_iv * s * s
    B = s * (mp.iv.mpf(1) + mp.iv.mpf(2) * m2) / (m * ch) - Nt_iv * c
    denom_z2 = mp.iv.mpf(2) * m2 * ch2

    # I1 = <1/(c+cos)>_{Nf}, I2 = <1/(c+cos)^2>_{Nf}
    I1_0 = mp.iv.mpf(2) * (c - s)
    I2_0 = mp.iv.mpf(2) * (c - s) / s

    Z1 = c2 + frac_iv(1, 4)
    I1_1 = c / Z1
    I2_1 = mp.iv.mpf(1) / Z1

    Z2 = c4 + frac_iv(3, 2) * c2 + frac_iv(1, 8)
    I1_2 = c * (c2 + frac_iv(3, 4)) / Z2
    I2_2 = (c2 + frac_iv(1, 4)) / Z2

    pref_z1 = s / (m * ch)
    z1_0 = pref_z1 * I1_0
    z1_1 = pref_z1 * I1_1
    z1_2 = pref_z1 * I1_2

    z2_0 = (A * I2_0 + B * I1_0) / denom_z2
    z2_1 = (A * I2_1 + B * I1_1) / denom_z2
    z2_2 = (A * I2_2 + B * I1_2) / denom_z2

    return {
        "z1_0": z1_0, "z1_1": z1_1, "z1_2": z1_2,
        "z2_0": z2_0, "z2_1": z2_1, "z2_2": z2_2,
        "ls_ratio_2": z2_2 / (z1_2 * z1_2),
    }


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Table 1: 10 rows — Nt=6 mass scan showing quenched O(1/m) divergence of zeta_2(Nf=0)
    # versus finite convergence of zeta_2(Nf=1) -> 304/5 = 60.8 and zeta_2(Nf=2) -> 632/21 = 30.095238!
    t1_masses = [
        Fraction(1, 100), Fraction(1, 50), Fraction(1, 20), Fraction(1, 10),
        Fraction(3, 20), Fraction(1, 4), Fraction(2, 5), Fraction(7, 10),
        Fraction(1, 1), Fraction(3, 2),
    ]
    t1_rows = []
    for mf in t1_masses:
        r = eval_1d_moments(6, mf)
        z1_2_lo, z1_2_hi = out_scaled(r["z1_2"])
        z2_0_lo, z2_0_hi = out_scaled(r["z2_0"])
        z2_1_lo, z2_1_hi = out_scaled(r["z2_1"])
        z2_2_lo, z2_2_hi = out_scaled(r["z2_2"])
        ls_lo, ls_hi = out_scaled(r["ls_ratio_2"])
        t1_rows.append({
            "Nt": 6,
            "m_num": mf.numerator, "m_den": mf.denominator,
            "m_str": f"{mf.numerator}/{mf.denominator}" if mf.denominator > 1 else str(mf.numerator),
            "z1_2_lo": z1_2_lo, "z1_2_hi": z1_2_hi, "z1_2_6": fmt6(z1_2_lo, z1_2_hi),
            "z2_0_lo": z2_0_lo, "z2_0_hi": z2_0_hi, "z2_0_6": fmt6(z2_0_lo, z2_0_hi),
            "z2_1_lo": z2_1_lo, "z2_1_hi": z2_1_hi, "z2_1_6": fmt6(z2_1_lo, z2_1_hi),
            "z2_2_lo": z2_2_lo, "z2_2_hi": z2_2_hi, "z2_2_6": fmt6(z2_2_lo, z2_2_hi),
            "ls2_lo": ls_lo, "ls2_hi": ls_hi, "ls2_6": fmt6(ls_lo, ls_hi),
        })

    # Table 2: 4 rows — Exact rational Leutwyler-Smilga chiral limits at Nt = 6 across Nf in {1, 2, 3, 4}
    #   zeta_1(0+) = 2*(Nf+1)/(4*Nf+1) * Nt
    #   zeta_2(0+) = Nt*(Nf+1)/(3*(4*Nf+1)) * [ 3*Nt^2*(2*Nf+1)/(4*Nf-1) - (Nt^2 - 4) ]
    #   LS_2(Nf)   = zeta_2(0+) / zeta_1(0+)^2
    #   p_max(Nf)  = 2*Nf + 1
    t2_rows = []
    Nt = 6
    for Nf in [1, 2, 3, 4]:
        z1_q = Fraction(2 * (Nf + 1) * Nt, 4 * Nf + 1)
        z2_q = Fraction(Nt * (Nf + 1), 3 * (4 * Nf + 1)) * (
            Fraction(3 * Nt * Nt * (2 * Nf + 1), 4 * Nf - 1) - Fraction(Nt * Nt - 4, 1)
        )
        ls_q = z2_q / (z1_q * z1_q)

        def rat_pair(f: Fraction) -> tuple[int, int]:
            return (f.numerator * SCALE) // f.denominator, (f.numerator * SCALE + f.denominator - 1) // f.denominator

        z1_lo, z1_hi = rat_pair(z1_q)
        z2_lo, z2_hi = rat_pair(z2_q)
        ls_lo, ls_hi = rat_pair(ls_q)
        t2_rows.append({
            "Nf": Nf, "Nt": Nt, "p_max": 2 * Nf + 1,
            "z1_num": z1_q.numerator, "z1_den": z1_q.denominator,
            "z1_lo": z1_lo, "z1_hi": z1_hi, "z1_6": fmt6(z1_lo, z1_hi),
            "z2_num": z2_q.numerator, "z2_den": z2_q.denominator,
            "z2_lo": z2_lo, "z2_hi": z2_hi, "z2_6": fmt6(z2_lo, z2_hi),
            "ls_num": ls_q.numerator, "ls_den": ls_q.denominator,
            "ls_lo": ls_lo, "ls_hi": ls_hi, "ls_6": fmt6(ls_lo, ls_hi),
        })

    # Table 3: 8 rows — Dynamical 4D SU(N) QCD (Nf=2) Bakry-Emery chiral-annihilation concentration
    # for zeta_1 (coeff 27/128) and zeta_2 (coeff 3125/5832)!
    #   V*Var(zeta_1_hat) <= 27 / (128 * N * m^6 * kappa_QCD),    c_1 = 64 * N * m^6 * kappa_QCD / 27
    #   V*Var(zeta_2_hat) <= 3125 / (5832 * N * m^10 * kappa_QCD), c_2 = 2916 * N * m^10 * kappa_QCD / 3125
    t3_specs = [
        (3, Fraction(1, 200), 3),
        (3, Fraction(1, 100), 3),
        (3, Fraction(1, 100), 4),
        (3, Fraction(1, 80), 4),
        (4, Fraction(1, 100), 3),
        (4, Fraction(1, 100), 4),
        (6, Fraction(1, 100), 3),
        (8, Fraction(1, 100), 3),
    ]
    t3_rows = []
    for N, gam, m_int in t3_specs:
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m_int + 1, m_int * m_int)
        assert kap_q > 0
        v1_q = Fraction(27, 128 * N * (m_int**6)) / kap_q
        c1_q = Fraction(64 * N * (m_int**6), 27) * kap_q
        v2_q = Fraction(3125, 5832 * N * (m_int**10)) / kap_q
        c2_q = Fraction(2916 * N * (m_int**10), 3125) * kap_q

        def rat_lo12(f: Fraction) -> int:
            return (f.numerator * SCALE) // f.denominator

        def rat_hi12(f: Fraction) -> int:
            return (f.numerator * SCALE + f.denominator - 1) // f.denominator

        kap_lo = rat_lo12(kap_q)
        v1_hi = rat_hi12(v1_q)
        c1_lo = rat_lo12(c1_q)
        v2_hi = rat_hi12(v2_q)
        c2_lo = rat_lo12(c2_q)

        t3_rows.append({
            "N": N, "gamma_num": gam.numerator, "gamma_den": gam.denominator, "m": m_int, "Nf": 2,
            "kappa_num": kap_q.numerator, "kappa_den": kap_q.denominator,
            "kappa_lo": kap_lo, "kappa_6_lo": f"{(kap_lo // 10**6) / 1e6:.6f}",
            "v1_hi": v1_hi, "v1_6_hi": f"{((v1_hi + 10**6 - 1) // 10**6) / 1e6:.6f}",
            "c1_lo": c1_lo, "c1_6_lo": f"{(c1_lo // 10**6) / 1e6:.6f}",
            "v2_hi": v2_hi, "v2_6_hi": f"{((v2_hi + 10**6 - 1) // 10**6) / 1e6:.6f}",
            "c2_lo": c2_lo, "c2_6_lo": f"{(c2_lo // 10**6) / 1e6:.6f}",
        })

    out = {
        "paper": "YM-72",
        "dps": 140,
        "scale": SCALE,
        "table1_1d_su2_moments_mass_scan": t1_rows,
        "table2_leutwyler_smilga_chiral_limits": t2_rows,
        "table3_4d_qcd_bakry_emery": t3_rows,
    }
    out_path = data_dir / "certs_dirac_spectral_moments.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (1D SU(2) Nt=6 Spectral Moments) ===")
    for r in t1_rows:
        print(f"m={r['m_str']:>5}: z1_2=[{r['z1_2_6'][0]},{r['z1_2_6'][1]}] z2_0=[{r['z2_0_6'][0]},{r['z2_0_6'][1]}] z2_1=[{r['z2_1_6'][0]},{r['z2_1_6'][1]}] z2_2=[{r['z2_2_6'][0]},{r['z2_2_6'][1]}]")
    print("=== TABLE 2 (Leutwyler-Smilga Chiral Limits Nt=6) ===")
    for r in t2_rows:
        print(f"Nf={r['Nf']} (p_max={r['p_max']}): z1={r['z1_num']}/{r['z1_den']} ({r['z1_6'][0]}) z2={r['z2_num']}/{r['z2_den']} ({r['z2_6'][0]}) LS2={r['ls_num']}/{r['ls_den']} ({r['ls_6'][0]})")
    print("=== TABLE 3 (4D QCD Nf=2) ===")
    for r in t3_rows:
        print(f"N={r['N']} g={r['gamma_num']}/{r['gamma_den']} m={r['m']}: kap>={r['kappa_6_lo']} VVar1<={r['v1_6_hi']} c1>={r['c1_6_lo']} VVar2<={r['v2_6_hi']} c2>={r['c2_6_lo']}")
    print(f"Wrote {out_path} ({len(t1_rows)+len(t2_rows)+len(t3_rows)} rows).")


if __name__ == "__main__":
    main()
