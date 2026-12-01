"""YM-96: Exact Rational and 140-Digit Purely Algebraic Certification for
Exact Non-Perturbative Bounds for the Axial U(1)_A Anomaly Susceptibility in Lattice QCD
(ARR-2026-3XZF496SM08S6VSW).

Zero black-box special functions, zero numerical quadrature, zero float() formatting.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-axial-u1-anomaly-susceptibility-bounds")
DATA_DIR = WORK / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_from_frac(q: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(q.numerator) / mp.iv.mpf(q.denominator)


def format_fixed6_int(n_int: int) -> str:
    sign = "-" if n_int < 0 else ""
    a = abs(n_int)
    q, r = divmod(a, 1_000_000)
    return f"{sign}{q}.{r:06d}"


def format_sci3_outward(val: mp.mpf, direction: str) -> str:
    assert val > 0
    exp = int(mp.floor(mp.log10(val)))
    scaled = val * (mp.mpf(10) ** (3 - exp))
    m_int = int(mp.ceil(scaled)) if direction == "up" else int(mp.floor(scaled))
    if m_int >= 10000:
        m_int //= 10
        exp += 1
    elif m_int < 1000:
        exp -= 1
        scaled = val * (mp.mpf(10) ** (3 - exp))
        m_int = int(mp.ceil(scaled)) if direction == "up" else int(mp.floor(scaled))
    q, r = divmod(m_int, 1000)
    return f"{q}.{r:03d}e{exp:+03d}"


def frac_floor_1e6(q: Fraction) -> int:
    return (q.numerator * 1_000_000) // q.denominator


def frac_ceil_1e6(q: Fraction) -> int:
    return -((-(q.numerator * 1_000_000)) // q.denominator)


# Purely algebraic 140-digit pi & sin (ZERO black-box special functions!)
def atan_small_iv(x: mp.iv.mpf, terms: int = 160) -> mp.iv.mpf:
    s = mp.iv.mpf(0)
    x2 = x * x
    p = x
    for k in range(terms):
        term = p / mp.iv.mpf(2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        p = p * x2
    rem = iv_hi(abs(p)) / mp.mpf(2 * terms + 1)
    return s + mp.iv.mpf([-rem, rem])


def pi_iv() -> mp.iv.mpf:
    return mp.iv.mpf(16) * atan_small_iv(mp.iv.mpf(1) / 5) - mp.iv.mpf(4) * atan_small_iv(mp.iv.mpf(1) / 239)


def sin_iv(x: mp.iv.mpf, terms: int = 80) -> mp.iv.mpf:
    s = mp.iv.mpf(0)
    x2 = x * x
    p = x
    fact = mp.iv.mpf(1)
    for k in range(terms):
        if k > 0:
            p = p * x2
            fact = fact * mp.iv.mpf((2 * k) * (2 * k + 1))
        term = p / fact
        s = s + term if k % 2 == 0 else s - term
    rem = iv_hi(abs(p * x2)) / iv_lo(fact * mp.iv.mpf((2 * terms) * (2 * terms + 1)))
    return s + mp.iv.mpf([-rem, rem])


def c_alpha_even_nt(m: Fraction, Nt: int) -> tuple[Fraction, Fraction]:
    assert Nt >= 2 and Nt % 2 == 0 and m > 0
    K = Nt // 2
    a = Fraction(1) + 2 * m * m
    b = 2 * m * (1 + m * m)
    ck, ak = Fraction(1), Fraction(0)
    for _ in range(K):
        ck, ak = a * ck + b * ak, 2 * m * ck + a * ak
    return ck, ak


def su3_nf2_f_g2(c: Fraction) -> tuple[Fraction, Fraction]:
    Q = 16 * c**6 - 8 * c**4 + 16 * c**3 + 3 * c**2 - 6 * c + 2
    ef = (48 * c**5 - 16 * c**3 + 24 * c**2 + 3 * c - 3) / (3 * Q)
    eg2 = (48 * c**4 + 16 * c**2 - 16 * c + 11) / (3 * Q)
    return ef, eg2


def su2_nf2_f_g2(c: Fraction) -> tuple[Fraction, Fraction]:
    Q = 8 * c**4 + 12 * c * c + 1
    ef = 2 * c * (4 * c * c + 3) / Q
    eg2 = 2 * (4 * c * c + 1) / Q
    return ef, eg2


def su2_nf1_f_g2(c: Fraction) -> tuple[Fraction, Fraction]:
    Q = 4 * c * c + 1
    return 4 * c / Q, Fraction(4) / Q


def chi_u1a_1d_exact(N: int, Nf: int, Nt: int, m: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Return (c, <chi_{U(1)_A}>, <chi_{U(1)_A}> / m^2) as exact Fractions."""
    c, al = c_alpha_even_nt(m, Nt)
    dal = (Nt * c - m * al) / (1 + m * m)
    if N == 3 and Nf == 2:
        ef, eg2 = su3_nf2_f_g2(c)
    elif N == 2 and Nf == 2:
        ef, eg2 = su2_nf2_f_g2(c)
    elif N == 2 and Nf == 1:
        ef, eg2 = su2_nf1_f_g2(c)
    else:
        raise ValueError
    chi = (al / m - dal) * ef + Nt * al * al * eg2
    return c, chi, chi / (m * m)


def chiral_slope_exact(N: int, Nf: int, Nt: int) -> Fraction:
    """Exact chiral-limit quadratic slope lim_{m->0+} <chi_{U(1)_A}> / m^2."""
    if N == 3 and Nf == 2:
        ef1, eg21 = su3_nf2_f_g2(Fraction(1))
    elif N == 2 and Nf == 2:
        ef1, eg21 = su2_nf2_f_g2(Fraction(1))
    elif N == 2 and Nf == 1:
        ef1, eg21 = su2_nf1_f_g2(Fraction(1))
    else:
        raise ValueError
    return Fraction(Nt**3) * eg21 - Fraction(Nt * (Nt * Nt - 4), 3) * ef1


def main() -> None:
    PI = pi_iv()

    # TABLE 1: 10 exact rational 1D SU(3) (Nf=2) and SU(2) (Nf=1,2) U(1)_A susceptibility rows
    # Including exact chiral-limit quadratic restoration slope lim_{m->0+} chi_{U(1)_A}/m^2!
    t1_specs = [
        (3, 2, 2, Fraction(1, 10)),
        (3, 2, 2, Fraction(1, 4)),
        (3, 2, 2, Fraction(1, 2)),
        (3, 2, 2, Fraction(1)),
        (3, 2, 4, Fraction(1, 10)),
        (3, 2, 4, Fraction(1, 4)),
        (3, 2, 4, Fraction(1, 2)),
        (2, 2, 2, Fraction(1, 4)),
        (2, 2, 4, Fraction(1, 4)),
        (2, 1, 2, Fraction(1, 4)),
    ]
    table1 = []
    for idx, (N, Nf, Nt, m) in enumerate(t1_specs, 1):
        c, chi, ratio = chi_u1a_1d_exact(N, Nf, Nt, m)
        slope = chiral_slope_exact(N, Nf, Nt)
        # Verify universal all-coupling sandwich: 2 m^2/(m^2+1)^2 <= chi <= 2/m^2
        lo_s = 2 * m * m / ((m * m + 1) ** 2)
        hi_s = Fraction(2) / (m * m)
        assert lo_s <= chi <= hi_s
        assert chi > 0 and slope > 0
        table1.append({
            "row": idx, "N": N, "Nf": Nf, "Nt": Nt, "m": str(m),
            "c_frac": f"{c.numerator}/{c.denominator}",
            "chi_frac": f"{chi.numerator}/{chi.denominator}",
            "ratio_frac": f"{ratio.numerator}/{ratio.denominator}",
            "slope_frac": f"{slope.numerator}/{slope.denominator}",
            "chi_lo_1e6": frac_floor_1e6(chi), "chi_hi_1e6": frac_ceil_1e6(chi),
            "ratio_lo_1e6": frac_floor_1e6(ratio), "ratio_hi_1e6": frac_ceil_1e6(ratio),
            "slope_lo_1e6": frac_floor_1e6(slope), "slope_hi_1e6": frac_ceil_1e6(slope),
            "chi_str": f"[{format_fixed6_int(frac_floor_1e6(chi))}, {format_fixed6_int(frac_ceil_1e6(chi))}]",
            "ratio_str": f"[{format_fixed6_int(frac_floor_1e6(ratio))}, {format_fixed6_int(frac_ceil_1e6(ratio))}]",
            "slope_str": f"[{format_fixed6_int(frac_floor_1e6(slope))}, {format_fixed6_int(frac_ceil_1e6(slope))}]",
        })

    # TABLE 2: 6 certified 140-digit static non-Abelian SU(3) Matsubara U(1)_A restoration ceilings
    # Comparing trivial center q=0 vs Z_3 center q=+-1 (ratio climbs monotonically toward 3^4 = 81 as m->0, Nt->infty!)
    t2_specs = [
        (4,  Fraction(1, 10)),
        (6,  Fraction(1, 10)),
        (8,  Fraction(1, 20)),
        (12, Fraction(1, 50)),
        (4,  Fraction(1, 4)),
        (6,  Fraction(1, 4)),
    ]
    table2 = []
    for idx, (Nt, m) in enumerate(t2_specs, 1):
        w0 = sin_iv(PI / mp.iv.mpf(Nt))
        w1 = sin_iv(PI / mp.iv.mpf(3 * Nt))
        m2 = iv_from_frac(m * m)
        c0 = mp.iv.mpf(2) * m2 / ((m2 + w0 * w0) ** 2)
        c1 = mp.iv.mpf(2) * m2 / ((m2 + w1 * w1) ** 2)
        sup_ratio = c1 / c0  # how much larger Z_3 ceiling is than trivial-center q=0 ceiling (approaches 81!)
        assert iv_lo(sup_ratio) > mp.mpf(1)
        table2.append({
            "row": idx, "Nt": Nt, "m": str(m),
            "c0_hi_1e6": int(mp.ceil(iv_hi(c0) * 1_000_000)),
            "c1_hi_1e6": int(mp.ceil(iv_hi(c1) * 1_000_000)),
            "ratio_lo_1e6": int(mp.floor(iv_lo(sup_ratio) * 1_000_000)),
            "ratio_hi_1e6": int(mp.ceil(iv_hi(sup_ratio) * 1_000_000)),
            "c0_hi_str": format_fixed6_int(int(mp.ceil(iv_hi(c0) * 1_000_000))),
            "c1_hi_str": format_fixed6_int(int(mp.ceil(iv_hi(c1) * 1_000_000))),
            "ratio_str": f"[{format_fixed6_int(int(mp.floor(iv_lo(sup_ratio) * 1_000_000)))}, {format_fixed6_int(int(mp.ceil(iv_hi(sup_ratio) * 1_000_000)))}]",
        })

    # TABLE 3: 8 certified 4D dynamical Bakry-Emery O(m^{-12}) midpoint-cancellation U(1)_A concentration rows
    #   B_A^{spec}(m) = 3125 / (1458 m^6)      (optimal un-subtracted spectral gradient ceiling)
    #   B_A^{mid}(m)  = 4096 (3 m^4 + 48 m^2 + 256)^2 / (m^8 (m^2 + 16)^6)   (O(m^{-12}) midpoint-cancellation ceiling!)
    #   B_A^*(m)      = min(B_A^{spec}(m), B_A^{mid}(m))
    #   NV Var_QCD(chi_{U(1)_A}) <= B_A^*(m) / kappa_QCD
    #   Gain = B_A^{spec}(m) / B_A^*(m) = O(m^6)!
    t3_specs = [
        (3, 2, Fraction(6),  Fraction(1, 200)),
        (3, 2, Fraction(8),  Fraction(1, 200)),
        (3, 2, Fraction(10), Fraction(1, 200)),
        (3, 2, Fraction(12), Fraction(1, 200)),
        (3, 2, Fraction(16), Fraction(1, 200)),
        (3, 2, Fraction(12), Fraction(1, 100)),
        (3, 3, Fraction(10), Fraction(1, 100)),
        (2, 2, Fraction(12), Fraction(1, 100)),
    ]
    table3 = []
    for idx, (N, Nf, m, gamma) in enumerate(t3_specs, 1):
        kappa = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert kappa > 0
        b_spec = Fraction(3125, 1458) / (m**6)
        b_mid = Fraction(4096) * (3 * m**4 + 48 * m * m + 256) ** 2 / ((m**8) * ((m * m + 16) ** 6))
        b_star = min(b_spec, b_mid)
        assert b_mid < b_spec
        var_hi = b_star / kappa
        gain = b_spec / b_star
        assert gain > 1
        table3.append({
            "row": idx, "N": N, "Nf": Nf, "m": str(m), "gamma": str(gamma),
            "kappa_frac": f"{kappa.numerator}/{kappa.denominator}",
            "kappa_lo_1e6": frac_floor_1e6(kappa),
            "var_hi_1e12": -((-(var_hi.numerator * 1_000_000_000_000)) // var_hi.denominator),
            "gain_lo_1e3": (gain.numerator * 1_000) // gain.denominator,
            "kappa_lo_str": format_fixed6_int(frac_floor_1e6(kappa)),
            "var_hi_sci": format_sci3_outward(iv_hi(iv_from_frac(var_hi)), "up"),
            "gain_lo_sci": format_sci3_outward(iv_lo(iv_from_frac(gain)), "down"),
        })

    out = {
        "paper_id": "ARR-2026-3XZF496SM08S6VSW",
        "dps": 140,
        "table1_1d_u1a": table1,
        "table2_matsubara_u1a": table2,
        "table3_4d_be_u1a": table3,
    }
    (DATA_DIR / "certs_u1a.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (1D Exact Rational U(1)_A Susceptibility & Chiral Slope) ===")
    for r in table1:
        print(f"R{r['row']:02d} SU({r['N']}) Nf={r['Nf']} Nt={r['Nt']} m={r['m']:>4}: chi={r['chi_str']} chi/m^2={r['ratio_str']} slope={r['slope_str']}")
    print("\n=== TABLE 2 (Static Non-Abelian SU(3) Matsubara U(1)_A Ceilings: q=0 vs Z_3) ===")
    for r in table2:
        print(f"R{r['row']:02d} Nt={r['Nt']:2d} m={r['m']:>4}: chi(q=0)<={r['c0_hi_str']} chi(Z3)<={r['c1_hi_str']} Z3/q0={r['ratio_str']}")
    print("\n=== TABLE 3 (4D Dynamical Bakry-Emery O(m^{-12}) U(1)_A Concentration) ===")
    for r in table3:
        print(f"R{r['row']:02d} SU({r['N']}) Nf={r['Nf']} m={r['m']:>2} g={r['gamma']:>5}: kap>={r['kappa_lo_str']} NV*Var<={r['var_hi_sci']} gain>={r['gain_lo_sci']}x")


if __name__ == "__main__":
    main()
