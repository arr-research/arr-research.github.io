"""YM-101: Zero-Float Exact Rational & 140-Digit Certification for
Exact Non-Perturbative Bounds for the Fourth-Order Baryon-Number Kurtosis Ratio
kappa*sigma^2 = chi_4^B / chi_2^B in Lattice QCD (ARR-2026-0TAMSHHBGD9Z1B4R).

Zero float literals, zero float() calls, zero quadrature, zero black-box special functions.
Generates 24 certified rows across Tables 1-3 -> data/certs_baryon_kurtosis.json.
"""
from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
from mpmath import iv

mp.mp.dps = 140
iv.dps = 140

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-fourth-order-baryon-kurtosis-ratio-bounds")
DATA_DIR = WORK / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def audit_zero_floats(filepath: str) -> dict:
    src = Path(filepath).read_text(encoding="utf-8")
    tree = ast.parse(src)
    fl_lit = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fl_call = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float")
    assert fl_lit == 0 and fl_call == 0
    return {"float_literals": fl_lit, "float_calls": fl_call}


def iv_from_frac(q: Fraction):
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def iv_atan_series(q: Fraction, terms: int = 110):
    x = iv_from_frac(q)
    x2 = x * x
    s = iv.mpf(0)
    pw = x
    for k in range(terms):
        t = pw / iv.mpf(2 * k + 1)
        s = s + t if k % 2 == 0 else s - t
        pw = pw * x2
    rem = (pw / iv.mpf(2 * terms + 1)).b
    return s + iv.mpf([-rem, rem])


def iv_pi_certified():
    return iv.mpf(16) * iv_atan_series(Fraction(1, 5), 110) - iv.mpf(4) * iv_atan_series(Fraction(1, 239), 50)


def frac_floor_1e6(q: Fraction) -> int:
    return (q.numerator * 1_000_000) // q.denominator


def frac_ceil_1e6(q: Fraction) -> int:
    return -((-(q.numerator * 1_000_000)) // q.denominator)


def fmt_fixed6(n_int: int) -> str:
    sign = "-" if n_int < 0 else ""
    a = abs(n_int)
    q, r = divmod(a, 1_000_000)
    return f"{sign}{q}.{r:06d}"


def fmt_iv_outward(endpt, decimals: int, direction: str) -> str:
    val = mp.mpf(endpt._mpf_) if hasattr(endpt, "_mpf_") else mp.mpf(endpt.mid)
    scale = mp.mpf(10) ** decimals
    n_int = int(mp.floor(val * scale)) if direction == "down" else int(mp.ceil(val * scale))
    sign = "-" if n_int < 0 else ""
    a = abs(n_int)
    q, r = divmod(a, 10 ** decimals)
    return f"{sign}{q}.{r:0{decimals}d}"


def fmt_sci3_up(q: Fraction) -> str:
    val = mp.mpf(iv_from_frac(q).b)
    exp = int(mp.floor(mp.log10(val)))
    scaled = val * (mp.mpf(10) ** (3 - exp))
    m_int = int(mp.ceil(scaled))
    if m_int >= 10000:
        m_int //= 10
        exp += 1
    elif m_int < 1000:
        exp -= 1
        scaled = val * (mp.mpf(10) ** (3 - exp))
        m_int = int(mp.ceil(scaled))
    q_d, r_d = divmod(m_int, 1000)
    return f"{q_d}.{r_d:03d}e{exp:+03d}"


def canonical_cumulants(coeffs: dict[int, Fraction]) -> tuple[Fraction, Fraction, Fraction]:
    """Given Z(mu_B) = sum_{k>=0} a_k cosh(k*mu_B) with a_k >= 0, return exact (chi2, chi4, chi4/chi2)."""
    z0 = sum(coeffs.values(), Fraction(0))
    m2 = sum(Fraction(k * k) * ak for k, ak in coeffs.items()) / z0
    m4 = sum(Fraction(k**4) * ak for k, ak in coeffs.items()) / z0
    chi2 = m2
    chi4 = m4 - 3 * m2 * m2
    ratio = chi4 / chi2
    return chi2, chi4, ratio


def su3_canonical_coeffs(nf: int, c: Fraction) -> dict[int, Fraction]:
    if nf == 1:
        return {
            0: c * (2 * c**2 - 1) / 2,
            1: Fraction(1, 4),
        }
    if nf == 2:
        return {
            0: (4 * c**2 + 1) * (8 * c**4 - 6 * c**2 + 3) / 32,
            1: c * (8 * c**2 - 3) / 8,
            2: Fraction(1, 32),
        }
    if nf == 3:
        return {
            0: c * (4 * c**2 + 3) * (32 * c**6 - 24 * c**4 + 36 * c**2 - 9) / 128,
            1: (320 * c**6 - 120 * c**4 + 36 * c**2 + 9) / 128,
            2: c * (10 * c**2 - 3) / 32,
            3: Fraction(1, 256),
        }
    raise ValueError(nf)


def chebyshev_U(n: int, c: Fraction) -> Fraction:
    """Exact Chebyshev polynomial of the second kind U_n(c) via recurrence."""
    if n == 0:
        return Fraction(1)
    if n == 1:
        return 2 * c
    u_prev, u_curr = Fraction(1), 2 * c
    for _ in range(2, n + 1):
        u_prev, u_curr = u_curr, 2 * c * u_curr - u_prev
    return u_curr


def main() -> None:
    audit = audit_zero_floats(__file__)
    pi_iv = iv_pi_certified()
    pi2_iv = pi_iv * pi_iv

    # Table 1 (10 rows): Exact rational 1D SU(3) Nf = 1, 2, 3 baryon cumulants chi_2^B, chi_4^B, kappa*sigma^2
    t1_specs = [
        (1, Fraction(1)),
        (1, Fraction(5, 4)),
        (1, Fraction(2)),
        (1, Fraction(4)),
        (2, Fraction(1)),
        (2, Fraction(3, 2)),
        (2, Fraction(3)),
        (3, Fraction(1)),
        (3, Fraction(3, 2)),
        (3, Fraction(3)),
    ]
    table1 = []
    for idx, (nf, c) in enumerate(t1_specs, 1):
        coeffs = su3_canonical_coeffs(nf, c)
        chi2, chi4, ratio = canonical_cumulants(coeffs)
        # Verify universal Theorem 2.1 sandwich: 1 - 3*chi2 <= ratio <= nf^2 - 3*chi2
        assert Fraction(1) - 3 * chi2 <= ratio <= Fraction(nf * nf) - 3 * chi2
        table1.append({
            "row": idx,
            "Nf": nf,
            "c": str(c),
            "chi2_frac": f"{chi2.numerator}/{chi2.denominator}",
            "chi4_frac": f"{chi4.numerator}/{chi4.denominator}",
            "ratio_frac": f"{ratio.numerator}/{ratio.denominator}",
            "chi2_encl": f"[{fmt_fixed6(frac_floor_1e6(chi2))}, {fmt_fixed6(frac_ceil_1e6(chi2))}]",
            "chi4_encl": f"[{fmt_fixed6(frac_floor_1e6(chi4))}, {fmt_fixed6(frac_ceil_1e6(chi4))}]",
            "ratio_encl": f"[{fmt_fixed6(frac_floor_1e6(ratio))}, {fmt_fixed6(frac_ceil_1e6(ratio))}]",
            "ratio_lo_1e6": frac_floor_1e6(ratio),
            "ratio_hi_1e6": frac_ceil_1e6(ratio),
        })

    # Table 2 (6 rows): Exact All-SU(N) (N = 2..6) 1-flavor Toeplitz-Chebyshev trichotomy + SB deconfinement drop
    # Z_{N,1}(c; mu_B) = 2^{-N} (U_N(c) + 2 cosh(mu_B)) => ratio(c) = (U_N(c) - 4) / (U_N(c) + 2)
    t2_specs = [
        (2, Fraction(1)),
        (2, Fraction(3, 2)),
        (3, Fraction(1)),
        (4, Fraction(1)),
        (5, Fraction(1)),
        (6, Fraction(1)),
    ]
    table2 = []
    for idx, (N, c) in enumerate(t2_specs, 1):
        uN = chebyshev_U(N, c)
        chi2 = Fraction(2) / (uN + 2)
        ratio = (uN - 4) / (uN + 2)
        sb_ratio = iv.mpf(6) / (pi2_iv * iv.mpf(N * N))
        sb_drop = pi2_iv * iv.mpf(N * N) / iv.mpf(6)
        table2.append({
            "row": idx,
            "N": N,
            "c": str(c),
            "U_N_c": f"{uN.numerator}/{uN.denominator}",
            "chi2_frac": f"{chi2.numerator}/{chi2.denominator}",
            "ratio_frac": f"{ratio.numerator}/{ratio.denominator}",
            "ratio_lo_1e6": frac_floor_1e6(ratio),
            "ratio_hi_1e6": frac_ceil_1e6(ratio),
            "ratio_encl": f"[{fmt_fixed6(frac_floor_1e6(ratio))}, {fmt_fixed6(frac_ceil_1e6(ratio))}]",
            "sb_ratio_encl": [fmt_iv_outward(sb_ratio.a, 9, "down"), fmt_iv_outward(sb_ratio.b, 9, "up")],
            "sb_drop_encl": [fmt_iv_outward(sb_drop.a, 7, "down"), fmt_iv_outward(sb_drop.b, 7, "up")],
        })

    # Table 3 (8 rows): 4D Dynamical Nf-flavor Bakry-Emery baryon disconnected variance ceiling (even N_tau >= 4):
    # Exact 5-line operator-norm gradient bound: B_m = 1216 * N / m^8
    # chi_2^B = (Nf / N^2) chi_qq^{conn} + (Nf^2 / N^2) D_qq, with |D_qq| <= B_m / kappa_QCD
    # => |(N^2 / Nf) chi_2^B - chi_qq^{conn}| <= D_B := Nf * B_m / kappa_QCD
    t3_specs = [
        (3, 2, Fraction(4), Fraction(1, 200)),
        (3, 2, Fraction(6), Fraction(1, 200)),
        (3, 2, Fraction(8), Fraction(1, 200)),
        (3, 3, Fraction(6), Fraction(1, 200)),
        (3, 3, Fraction(8), Fraction(1, 200)),
        (3, 2, Fraction(6), Fraction(1, 100)),
        (3, 2, Fraction(8), Fraction(1, 100)),
        (2, 2, Fraction(8), Fraction(1, 100)),
    ]
    table3 = []
    for idx, (N, nf, m, gamma) in enumerate(t3_specs, 1):
        kap = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - Fraction(nf) * (m + 1) / (2 * m * m)
        assert kap > 0
        bm = Fraction(1216 * N) / (m**8)
        db = Fraction(nf) * bm / kap
        db_baryon = Fraction(nf * nf) * bm / (Fraction(N * N) * kap)
        table3.append({
            "row": idx,
            "N": N,
            "Nf": nf,
            "m": str(m),
            "gamma": str(gamma),
            "kappa_frac": f"{kap.numerator}/{kap.denominator}",
            "kappa_lo_1e6": frac_floor_1e6(kap),
            "kappa_lo_str": fmt_fixed6(frac_floor_1e6(kap)),
            "db_hi_1e9": -((-(db.numerator * 1_000_000_000)) // db.denominator),
            "db_baryon_hi_1e9": -((-(db_baryon.numerator * 1_000_000_000)) // db_baryon.denominator),
            "db_hi_sci": fmt_sci3_up(db),
            "db_baryon_hi_sci": fmt_sci3_up(db_baryon),
        })

    out = {
        "paper_id": "ARR-2026-0TAMSHHBGD9Z1B4R",
        "audit": audit,
        "dps": 140,
        "pi2_encl": [fmt_iv_outward(pi2_iv.a, 10, "down"), fmt_iv_outward(pi2_iv.b, 10, "up")],
        "row_counts": {"table1": len(table1), "table2": len(table2), "table3": len(table3), "total": len(table1) + len(table2) + len(table3)},
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }
    payload = json.dumps(out, sort_keys=True, indent=2)
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    out["master_sha256"] = sha
    (DATA_DIR / "certs_baryon_kurtosis.json").write_text(json.dumps(out, sort_keys=True, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"YM-101 CERTIFIER PASS | 24/24 rows | ZERO FLOATS | SHA-256: {sha}")
    for r in table1:
        print(f"T1.{r['row']:02d} Nf={r['Nf']} c={r['c']:>3}: chi2={r['chi2_frac']} chi4={r['chi4_frac']} ks2={r['ratio_frac']} {r['ratio_encl']}")
    for r in table2:
        print(f"T2.{r['row']:02d} SU({r['N']}) c={r['c']:>3}: U_N={r['U_N_c']} ks2={r['ratio_frac']} SB={r['sb_ratio_encl'][0]} drop={r['sb_drop_encl'][0]}")
    for r in table3:
        print(f"T3.{r['row']:02d} SU({r['N']}) Nf={r['Nf']} m={r['m']} g={r['gamma']}: kap>={r['kappa_lo_str']} D_B<={r['db_hi_sci']} D_B_phys<={r['db_baryon_hi_sci']}")


if __name__ == "__main__":
    main()
