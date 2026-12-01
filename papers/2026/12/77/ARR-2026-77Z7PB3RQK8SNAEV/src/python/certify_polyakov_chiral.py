"""YM-100: Exact Rational and 140-Digit Interval Certification for
Exact 1D Polyakov-Chiral Anti-Correlation and Non-Perturbative 4D Bakry-Emery
Cross-Covariance Bounds in Staggered Lattice QCD (ARR-2026-77Z7PB3RQK8SNAEV).

Zero black-box special functions, zero numerical quadrature, zero float() formatting.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-polyakov-chiral-cross-correlation-bounds")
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


def iv_floor_1e6(x: mp.iv.mpf) -> int:
    return int(mp.floor(iv_lo(x) * 1_000_000))


def iv_ceil_1e6(x: mp.iv.mpf) -> int:
    return int(mp.ceil(iv_hi(x) * 1_000_000))


def c_alpha_even_nt(m: Fraction, Nt: int) -> tuple[Fraction, Fraction]:
    """Exact rational c = cosh(Nt * arcsinh(m)) and alpha = sinh(Nt * arcsinh(m)) / sqrt(1 + m^2)
    for any even Nt = 2K >= 2 and rational m >= 0, via exact Chebyshev recurrence:
      c_2 = 1 + 2 m^2, alpha_2 = 2 m
      c_{2(k+1)} = (1 + 2 m^2) c_{2k} + 2 m (1 + m^2) alpha_{2k}
      alpha_{2(k+1)} = 2 m c_{2k} + (1 + 2 m^2) alpha_{2k}.
    """
    assert Nt >= 2 and Nt % 2 == 0 and m >= 0
    K = Nt // 2
    a = Fraction(1) + 2 * m * m
    b = 2 * m * (1 + m * m)
    ck, ak = Fraction(1), Fraction(0)
    for _ in range(K):
        ck, ak = a * ck + b * ak, 2 * m * ck + a * ak
    return ck, ak


def eval_poly(coeffs: list[int], c: Fraction) -> Fraction:
    """Horner evaluation of polynomial sum coeffs[i] * c^(deg - i)."""
    acc = Fraction(0)
    for a in coeffs:
        acc = acc * c + a
    return acc


# ---------------------------------------------------------------------------
# Exact 1D SU(3) Weyl-integral rational formulas (Theorem 3.1)
# ---------------------------------------------------------------------------
def su3_nf1_exact(c: Fraction) -> dict[str, Fraction]:
    Q = 4 * c**3 - 2 * c + 1
    ep = (4 * c**2 + 2 * c - 1) / (6 * Q)
    ef = 2 * (6 * c**2 - 1) / (3 * Q)
    cov = -(8 * c**4 + 8 * c**3 - 2 * c**2 - 4 * c) / (9 * Q * Q)
    varp = (-(4 * c**2 + 2 * c - 1)**2 + 2 * Q * (4 * c**3 + 2 * c**2 + 1)) / (36 * Q * Q)
    return {"Z": Q / 4, "E_ReP": ep, "E_fW": ef, "Cov": cov, "VarP": varp}


def su3_nf2_exact(c: Fraction) -> dict[str, Fraction]:
    Q = 16 * c**6 - 8 * c**4 + 16 * c**3 + 3 * c**2 - 6 * c + 2
    ep = (64 * c**5 + 48 * c**4 - 16 * c**3 + 12 * c**2 + 16 * c - 5) / (12 * Q)
    ef = (48 * c**5 - 16 * c**3 + 24 * c**2 + 3 * c - 3) / (3 * Q)
    p10 = [512, 768, -128, -640, 32, 288, 40, 48, -12, -39, -1]
    cov = -eval_poly(p10, c) / (36 * Q * Q)
    p12_vp = [2048, 2048, -2048, -1024, 1536, 256, 544, 448, -664, -152, 174, 4, 11]
    varp = eval_poly(p12_vp, c) / (144 * Q * Q)
    p8_vf = [128, 256, 128, -192, -40, 16, 28, 8, 5]
    varf = eval_poly(p8_vf, c) / (9 * Q * Q)
    rho2 = (cov * cov) / (varp * varf)
    return {"Z": Q / 16, "E_ReP": ep, "E_fW": ef, "Cov": cov, "VarP": varp, "Varf": varf, "rho2": rho2}


# ---------------------------------------------------------------------------
# Exact 1D SU(2) Weyl-integral rational formulas (Theorem 2.1)
# ---------------------------------------------------------------------------
def su2_nf1_exact(c: Fraction) -> dict[str, Fraction]:
    Q = 4 * c * c + 1
    ep = 2 * c / Q
    ef = 4 * c / Q
    cov = -(4 * c * c - 1) / (Q * Q)
    varp = (8 * c**4 - 2 * c * c + 1) / (2 * Q * Q)
    varf = Fraction(4) / (Q * Q)
    rho2 = (cov * cov) / (varp * varf)
    return {"Z": Q / 4, "E_ReP": ep, "E_fW": ef, "Cov": cov, "VarP": varp, "Varf": varf, "rho2": rho2}


def su2_nf2_exact(c: Fraction) -> dict[str, Fraction]:
    Q = 8 * c**4 + 12 * c * c + 1
    ep = 4 * c * (2 * c * c + 1) / Q
    ef = 2 * c * (4 * c * c + 3) / Q
    cov = -(16 * c**6 + 6 * c * c - 1) / (Q * Q)
    varp = (128 * c**8 + 64 * c**6 + 120 * c**4 - 20 * c * c + 5) / (8 * Q * Q)
    varf = 2 * (8 * c**4 - 2 * c * c + 1) / (Q * Q)
    rho2 = (cov * cov) / (varp * varf)
    return {"Z": Q / 8, "E_ReP": ep, "E_fW": ef, "Cov": cov, "VarP": varp, "Varf": varf, "rho2": rho2}


def main() -> None:
    # TABLE 1: 10 exact rational 1D SU(3) (Nf=2 and Nf=1) Polyakov-chiral anti-correlation rows
    # Note: c = cosh(Nt * arcsinh(m)) and alpha = sinh(Nt * arcsinh(m))/sqrt(1+m^2) are EXACT rationals!
    # Row 1 sits at the exact chiral limit c -> 1+ (m -> 0+) for f_W; Rows 2-7 are Nf=2 finite (Nt, m);
    # Rows 8-10 are Nf=1 finite (Nt, m).
    t1_specs = [
        # (Nf, Nt, m_str, is_chiral_limit)
        (2, 2, "0",   True),   # Chiral limit c -> 1+ (m -> 0+), Nf=2
        (2, 2, "1/4", False),  # c = 9/8, alpha = 1/2
        (2, 2, "1/2", False),  # c = 3/2, alpha = 1
        (2, 2, "1",   False),  # c = 3,   alpha = 2
        (2, 4, "1/4", False),  # c = 49/32, alpha = 9/8
        (2, 4, "1/2", False),  # c = 7/2, alpha = 3
        (2, 2, "2",   False),  # c = 9,   alpha = 4
        (1, 2, "1/4", False),  # Nf=1, c = 9/8
        (1, 2, "1/2", False),  # Nf=1, c = 3/2
        (1, 2, "1",   False),  # Nf=1, c = 3
    ]
    table1 = []
    for idx, (Nf, Nt, m_str, is_chiral) in enumerate(t1_specs, 1):
        m = Fraction(m_str)
        if is_chiral:
            c_val, alpha = Fraction(1), Fraction(1)  # dimensionless f_W observable in c -> 1+ limit
        else:
            c_val, alpha = c_alpha_even_nt(m, Nt)
        res = su3_nf2_exact(c_val) if Nf == 2 else su3_nf1_exact(c_val)
        ep = res["E_ReP"]
        cov_f = res["Cov"]
        cov_sig = alpha * cov_f
        assert ep > 0 and cov_f < 0 and cov_sig < 0
        row_d = {
            "row": idx, "Nf": Nf, "Nt": Nt, "m": m_str, "is_chiral": is_chiral,
            "c_frac": f"{c_val.numerator}/{c_val.denominator}",
            "alpha_frac": f"{alpha.numerator}/{alpha.denominator}",
            "ep_frac": f"{ep.numerator}/{ep.denominator}",
            "cov_f_frac": f"{cov_f.numerator}/{cov_f.denominator}",
            "cov_sig_frac": f"{cov_sig.numerator}/{cov_sig.denominator}",
            "ep_lo_1e6": frac_floor_1e6(ep), "ep_hi_1e6": frac_ceil_1e6(ep),
            "cov_sig_lo_1e6": frac_floor_1e6(cov_sig), "cov_sig_hi_1e6": frac_ceil_1e6(cov_sig),
            "ep_str": f"[{format_fixed6_int(frac_floor_1e6(ep))}, {format_fixed6_int(frac_ceil_1e6(ep))}]",
            "cov_sig_str": f"[{format_fixed6_int(frac_floor_1e6(cov_sig))}, {format_fixed6_int(frac_ceil_1e6(cov_sig))}]",
        }
        if Nf == 2:
            rho2 = res["rho2"]
            assert Fraction(0) < rho2 < Fraction(1)
            rho_iv = -mp.iv.sqrt(iv_from_frac(rho2))
            row_d["rho2_frac"] = f"{rho2.numerator}/{rho2.denominator}"
            row_d["rho_lo_1e6"] = iv_floor_1e6(rho_iv)
            row_d["rho_hi_1e6"] = iv_ceil_1e6(rho_iv)
            row_d["rho_str"] = f"[{format_fixed6_int(row_d['rho_lo_1e6'])}, {format_fixed6_int(row_d['rho_hi_1e6'])}]"
        else:
            row_d["rho2_frac"] = None
            row_d["rho_lo_1e6"] = 0
            row_d["rho_hi_1e6"] = 0
            row_d["rho_str"] = "---"
        table1.append(row_d)

    # TABLE 2: 6 exact rational 1D SU(2) (Nf=1 and Nf=2) Polyakov-chiral anti-correlation rows
    t2_specs = [
        (1, 2, "0",   True),   # Chiral limit c -> 1+, Nf=1: rho = -3 sqrt(14)/14
        (1, 2, "1/2", False),  # c = 3/2, Nf=1
        (1, 2, "1",   False),  # c = 3,   Nf=1
        (2, 2, "0",   True),   # Chiral limit c -> 1+, Nf=2: rho = -2 sqrt(231)/33
        (2, 2, "1/2", False),  # c = 3/2, Nf=2
        (2, 4, "1/2", False),  # c = 7/2, Nf=2
    ]
    table2 = []
    for idx, (Nf, Nt, m_str, is_chiral) in enumerate(t2_specs, 1):
        m = Fraction(m_str)
        c_val, alpha = (Fraction(1), Fraction(1)) if is_chiral else c_alpha_even_nt(m, Nt)
        res = su2_nf2_exact(c_val) if Nf == 2 else su2_nf1_exact(c_val)
        ep = res["E_ReP"]
        cov_sig = alpha * res["Cov"]
        rho2 = res["rho2"]
        assert ep > 0 and cov_sig < 0 and Fraction(0) < rho2 < Fraction(1)
        rho_iv = -mp.iv.sqrt(iv_from_frac(rho2))
        r_lo, r_hi = iv_floor_1e6(rho_iv), iv_ceil_1e6(rho_iv)
        table2.append({
            "row": idx, "Nf": Nf, "Nt": Nt, "m": m_str, "is_chiral": is_chiral,
            "c_frac": f"{c_val.numerator}/{c_val.denominator}",
            "ep_frac": f"{ep.numerator}/{ep.denominator}",
            "cov_sig_frac": f"{cov_sig.numerator}/{cov_sig.denominator}",
            "rho2_frac": f"{rho2.numerator}/{rho2.denominator}",
            "ep_lo_1e6": frac_floor_1e6(ep), "ep_hi_1e6": frac_ceil_1e6(ep),
            "cov_sig_lo_1e6": frac_floor_1e6(cov_sig), "cov_sig_hi_1e6": frac_ceil_1e6(cov_sig),
            "rho_lo_1e6": r_lo, "rho_hi_1e6": r_hi,
            "ep_str": f"[{format_fixed6_int(frac_floor_1e6(ep))}, {format_fixed6_int(frac_ceil_1e6(ep))}]",
            "cov_sig_str": f"[{format_fixed6_int(frac_floor_1e6(cov_sig))}, {format_fixed6_int(frac_ceil_1e6(cov_sig))}]",
            "rho_str": f"[{format_fixed6_int(r_lo)}, {format_fixed6_int(r_hi)}]",
        })

    # TABLE 3: 8 certified 4D dynamical Bakry-Emery cross-covariance and Polyakov-variance bounds
    #   kappa_QCD = N*(1/2 - 24*gamma) - Nf*(m + 1)/(2*m^2) > 0
    #   B_Sigma^{naive}(m) = 1 / (2 m^4)
    #   B_Sigma^{mid}(m)   = 1024 (m^2 + 8)^2 / (m^6 (m^2 + 16)^4)
    #   B_Sigma^*(m)       = min(B_Sigma^{naive}(m), B_Sigma^{mid}(m))
    #   NV |Cov_QCD(ReP, Sigma)| <= Nt * sqrt(B_Sigma^*(m)) / kappa_QCD
    #   NV Var_QCD(ReP)          <= Nt^2 / kappa_QCD
    #   Gain = sqrt(B_Sigma^{naive}(m) / B_Sigma^*(m))
    t3_specs = [
        (3, 2, 4, Fraction(4),  Fraction(1, 200)),
        (3, 2, 4, Fraction(6),  Fraction(1, 200)),
        (3, 2, 4, Fraction(8),  Fraction(1, 200)),
        (3, 2, 4, Fraction(12), Fraction(1, 200)),
        (3, 2, 6, Fraction(8),  Fraction(1, 100)),
        (3, 2, 6, Fraction(12), Fraction(1, 100)),
        (3, 3, 4, Fraction(10), Fraction(1, 100)),
        (2, 2, 4, Fraction(10), Fraction(1, 100)),
    ]
    table3 = []
    for idx, (N, Nf, Nt, m, gamma) in enumerate(t3_specs, 1):
        kappa = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert kappa > 0
        b_naive = Fraction(1, 2) / (m**4)
        b_mid = Fraction(1024) * (m * m + 8)**2 / (m**6 * (m * m + 16)**4)
        b_star = min(b_naive, b_mid)
        assert b_mid < b_naive
        varp_hi = Fraction(Nt * Nt) / kappa
        cov_hi_iv = mp.iv.mpf(Nt) * mp.iv.sqrt(iv_from_frac(b_star)) / iv_from_frac(kappa)
        gain_iv = mp.iv.sqrt(iv_from_frac(b_naive / b_star))
        assert iv_lo(gain_iv) > mp.mpf(1)
        table3.append({
            "row": idx, "N": N, "Nf": Nf, "Nt": Nt, "m": str(m), "gamma": str(gamma),
            "kappa_frac": f"{kappa.numerator}/{kappa.denominator}",
            "kappa_lo_1e6": frac_floor_1e6(kappa),
            "varp_hi_1e6": frac_ceil_1e6(varp_hi),
            "cov_hi_1e9": int(mp.ceil(iv_hi(cov_hi_iv) * 1_000_000_000)),
            "gain_lo_1e3": int(mp.floor(iv_lo(gain_iv) * 1_000)),
            "kappa_lo_str": format_fixed6_int(frac_floor_1e6(kappa)),
            "varp_hi_str": format_fixed6_int(frac_ceil_1e6(varp_hi)),
            "cov_hi_sci": format_sci3_outward(iv_hi(cov_hi_iv), "up"),
            "gain_lo_str": f"{int(mp.floor(iv_lo(gain_iv) * 1_000)) // 1000}.{int(mp.floor(iv_lo(gain_iv) * 1_000)) % 1000:03d}",
        })

    # Exact shifted positivity coefficients (c = 1 + x) exported for zero-axiom Lean certification!
    shifted_pos = {
        "su3_nf1_neg_cov_1px": [8, 40, 70, 48, 10],
        "su3_nf2_neg_cov_1px": [512, 5888, 29824, 87424, 164000, 205664, 174888, 100112, 37396, 8401, 868],
        "su3_nf2_varf_1px": [128, 1280, 5504, 13120, 18840, 16624, 8796, 2576, 337],
    }

    out = {
        "paper_id": "ARR-2026-77Z7PB3RQK8SNAEV",
        "dps": 140,
        "shifted_positivity": shifted_pos,
        "table1_1d_su3": table1,
        "table2_1d_su2": table2,
        "table3_4d_be_cov": table3,
    }
    (DATA_DIR / "certs_polyakov_chiral.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (1D SU(3) Exact Rational Polyakov-Chiral Anti-Correlation) ===")
    for r in table1:
        lbl = "chiral" if r["is_chiral"] else f"Nt={r['Nt']},m={r['m']}"
        print(f"R{r['row']:02d} Nf={r['Nf']} {lbl:>10} c={r['c_frac']:>5}: E[ReP]={r['ep_str']} Cov={r['cov_sig_str']} rho={r['rho_str']}")
    print("\n=== TABLE 2 (1D SU(2) Exact Rational Polyakov-Chiral Anti-Correlation) ===")
    for r in table2:
        lbl = "chiral" if r["is_chiral"] else f"Nt={r['Nt']},m={r['m']}"
        print(f"R{r['row']:02d} Nf={r['Nf']} {lbl:>10} c={r['c_frac']:>5}: E[ReP]={r['ep_str']} Cov={r['cov_sig_str']} rho={r['rho_str']}")
    print("\n=== TABLE 3 (4D Dynamical Bakry-Emery Cross-Covariance & Polyakov Concentration) ===")
    for r in table3:
        print(f"R{r['row']:02d} SU({r['N']}) Nf={r['Nf']} Nt={r['Nt']} m={r['m']:>2} g={r['gamma']:>5}: kap>={r['kappa_lo_str']} NV|Cov|<={r['cov_hi_sci']} NV*VarP<={r['varp_hi_str']} gain>={r['gain_lo_str']}x")


if __name__ == "__main__":
    main()
