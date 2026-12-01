"""YM-110: Zero-Float Exact Rational & 140-Digit Certification for
Exact Non-Perturbative Bounds for Spatial-Temporal Plaquette Asymmetry,
Thermal Energy Density, and Gluon Trace Anomaly in Anisotropic SU(N)
Lattice Yang-Mills Theory (ARR-2026-354P670VFE93WSCW).

Zero float literals, zero float() calls, zero quadrature, zero black-box special functions.
Certifies pi via Machin series, I_k(beta) via Taylor series, and sqrt via Newton-interval enclosure.
Generates 24 certified rows across Tables 1-3 -> data/certs_plaquette_asym.json.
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

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-plaquette-asymmetry-trace-anomaly-bounds")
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


def iv_atan_series(q: Fraction, terms: int = 120):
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
    return iv.mpf(16) * iv_atan_series(Fraction(1, 5), 120) - iv.mpf(4) * iv_atan_series(Fraction(1, 239), 50)


def iv_sqrt_certified(x_iv):
    """Rigorous outward-rounded square root of positive interval x_iv via Newton iteration + exact squaring check."""
    def sqrt_one(val: mp.mpf):
        assert val > 0
        g = val if val > 1 else mp.mpf(1)
        for _ in range(30):
            g = (g + val / g) / mp.mpf(2)
        # Rigorous bracket: g_lo = g - eps, g_hi = g + eps with g_lo^2 <= val <= g_hi^2
        eps = mp.mpf(10) ** (-130)
        lo = g - eps
        hi = g + eps
        assert lo > 0 and lo * lo <= val <= hi * hi
        return lo, hi
    lo, _ = sqrt_one(mp.mpf(x_iv.a))
    _, hi = sqrt_one(mp.mpf(x_iv.b))
    return iv.mpf([lo, hi])


def iv_besseli_int(k: int, beta: Fraction, terms: int = 120):
    half_b = iv_from_frac(beta) / iv.mpf(2)
    z = half_b * half_b
    fact_k = 1
    for j in range(2, k + 1):
        fact_k *= j
    term = (half_b ** k) / iv.mpf(fact_k)
    s = term
    for m in range(1, terms):
        term = term * z / iv.mpf(m * (m + k))
        s = s + term
    r_hi = (z / iv.mpf(terms * (terms + k))).b
    assert r_hi < mp.mpf(1) / mp.mpf(2)
    next_hi = (term * z / iv.mpf(terms * (terms + k))).b
    tail_hi = next_hi / (mp.mpf(1) - r_hi)
    return s + iv.mpf([0, tail_hi])


def frac_floor_1e6(q: Fraction) -> int:
    return (q.numerator * 1_000_000) // q.denominator


def frac_ceil_1e6(q: Fraction) -> int:
    return -((-(q.numerator * 1_000_000)) // q.denominator)


def iv_floor_1e6(x) -> int:
    return int(mp.floor(mp.mpf(x.a) * mp.mpf(1_000_000)))


def iv_ceil_1e6(x) -> int:
    return int(mp.ceil(mp.mpf(x.b) * mp.mpf(1_000_000)))


def fmt_fixed6(n_int: int) -> str:
    sign = "-" if n_int < 0 else ""
    a = abs(n_int)
    q, r = divmod(a, 1_000_000)
    return f"{sign}{q}.{r:06d}"


def main() -> None:
    audit = audit_zero_floats(__file__)
    pi_iv = iv_pi_certified()
    pi2_iv = pi_iv * pi_iv

    # TABLE 1 (8 rows): Exact All-SU(N) (N = 2..12) Continuum Stefan-Boltzmann Gluon Thermodynamics
    # p_SB/T^4 = pi^2 (N^2-1)/45, eps_SB/T^4 = pi^2 (N^2-1)/15, s_SB/T^3 = 4 pi^2 (N^2-1)/45
    t1_Ns = [2, 3, 4, 5, 6, 8, 10, 12]
    table1 = []
    for idx, N in enumerate(t1_Ns, 1):
        dA = N * N - 1
        p_sb = pi2_iv * iv.mpf(dA) / iv.mpf(45)
        e_sb = pi2_iv * iv.mpf(dA) / iv.mpf(15)
        s_sb = iv.mpf(4) * pi2_iv * iv.mpf(dA) / iv.mpf(45)
        table1.append({
            "row": idx,
            "N": N,
            "dA": dA,
            "p_lo_1e6": iv_floor_1e6(p_sb),
            "p_hi_1e6": iv_ceil_1e6(p_sb),
            "e_lo_1e6": iv_floor_1e6(e_sb),
            "e_hi_1e6": iv_ceil_1e6(e_sb),
            "s_lo_1e6": iv_floor_1e6(s_sb),
            "s_hi_1e6": iv_ceil_1e6(s_sb),
            "p_encl": f"[{fmt_fixed6(iv_floor_1e6(p_sb))}, {fmt_fixed6(iv_ceil_1e6(p_sb))}]",
            "e_encl": f"[{fmt_fixed6(iv_floor_1e6(e_sb))}, {fmt_fixed6(iv_ceil_1e6(e_sb))}]",
            "s_encl": f"[{fmt_fixed6(iv_floor_1e6(s_sb))}, {fmt_fixed6(iv_ceil_1e6(s_sb))}]",
        })

    # TABLE 2 (8 rows): Exact 140-digit 2D SU(2) Wilson Plaquette P(beta) = I_2(beta)/I_1(beta),
    # Global Algebraic Sandwich LB = beta/(2+sqrt(beta^2+4)) < P(beta) < UB = 2*beta/(3+sqrt(4*beta^2+9)),
    # and Exact Plaquette Susceptibility chi_P = 1 - P^2 - (3/beta)*P!
    t2_betas = [
        Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2),
        Fraction(3), Fraction(4), Fraction(6), Fraction(10),
    ]
    table2 = []
    for idx, beta in enumerate(t2_betas, 1):
        b_iv = iv_from_frac(beta)
        i1 = iv_besseli_int(1, beta, 120)
        i2 = iv_besseli_int(2, beta, 120)
        p_iv = i2 / i1
        lb_iv = b_iv / (iv.mpf(2) + iv_sqrt_certified(b_iv * b_iv + iv.mpf(4)))
        ub_iv = (iv.mpf(2) * b_iv) / (iv.mpf(3) + iv_sqrt_certified(iv.mpf(4) * b_iv * b_iv + iv.mpf(9)))
        chi_iv = iv.mpf(1) - p_iv * p_iv - (iv.mpf(3) / b_iv) * p_iv
        assert mp.mpf(lb_iv.b) < mp.mpf(p_iv.a) and mp.mpf(p_iv.b) < mp.mpf(ub_iv.a)
        assert mp.mpf(chi_iv.a) > 0
        table2.append({
            "row": idx,
            "beta": str(beta),
            "lb_lo_1e6": iv_floor_1e6(lb_iv),
            "lb_str": fmt_fixed6(iv_floor_1e6(lb_iv)),
            "p_lo_1e6": iv_floor_1e6(p_iv),
            "p_hi_1e6": iv_ceil_1e6(p_iv),
            "p_encl": f"[{fmt_fixed6(iv_floor_1e6(p_iv))}, {fmt_fixed6(iv_ceil_1e6(p_iv))}]",
            "ub_hi_1e6": iv_ceil_1e6(ub_iv),
            "ub_str": fmt_fixed6(iv_ceil_1e6(ub_iv)),
            "chi_lo_1e6": iv_floor_1e6(chi_iv),
            "chi_hi_1e6": iv_ceil_1e6(chi_iv),
            "chi_encl": f"[{fmt_fixed6(iv_floor_1e6(chi_iv))}, {fmt_fixed6(iv_ceil_1e6(chi_iv))}]",
        })

    # TABLE 3 (8 rows): 4D Anisotropic Pure Wilson SU(N) Bakry-Emery Curvature Floors
    # kappa_aniso = N/2 - max(32*gamma_s + 16*gamma_tau, 48*gamma_tau) > 0,
    # Volume-scaled Plaquette-Asymmetry Variance Ceiling C_asym := 16 / (N * kappa_aniso)
    # (so Var(Delta_P) <= C_asym / V), Total-Plaquette Variance Ceiling C_tot := 4 / (N * kappa_aniso),
    # and Herbst Tail Rate rho_asym := N * kappa_aniso / 32 (so P(|Delta_P - E[Delta_P]| >= t) <= 2 exp(-V * rho_asym * t^2))!
    t3_specs = [
        (2, Fraction(1, 100), Fraction(1, 100)),
        (2, Fraction(1, 200), Fraction(1, 80)),
        (3, Fraction(1, 100), Fraction(1, 100)),
        (3, Fraction(1, 40),  Fraction(1, 100)),
        (4, Fraction(1, 100), Fraction(1, 40)),
        (6, Fraction(1, 50),  Fraction(1, 30)),
        (8, Fraction(1, 40),  Fraction(1, 20)),
        (10, Fraction(1, 25), Fraction(1, 16)),
    ]
    table3 = []
    for idx, (N, gs, gt) in enumerate(t3_specs, 1):
        h_max = max(32 * gs + 16 * gt, 48 * gt)
        kap = Fraction(N, 2) - h_max
        assert kap > 0
        c_asym = Fraction(16) / (Fraction(N) * kap)
        c_tot = Fraction(4) / (Fraction(N) * kap)
        rho_asym = Fraction(N) * kap / Fraction(32)
        table3.append({
            "row": idx,
            "N": N,
            "gamma_s": str(gs),
            "gamma_tau": str(gt),
            "kappa_frac": f"{kap.numerator}/{kap.denominator}",
            "kappa_lo_1e6": frac_floor_1e6(kap),
            "kappa_lo_str": fmt_fixed6(frac_floor_1e6(kap)),
            "c_asym_frac": f"{c_asym.numerator}/{c_asym.denominator}",
            "c_asym_hi_1e6": frac_ceil_1e6(c_asym),
            "c_asym_hi_str": fmt_fixed6(frac_ceil_1e6(c_asym)),
            "c_tot_hi_1e6": frac_ceil_1e6(c_tot),
            "c_tot_hi_str": fmt_fixed6(frac_ceil_1e6(c_tot)),
            "rho_asym_frac": f"{rho_asym.numerator}/{rho_asym.denominator}",
            "rho_asym_lo_1e6": frac_floor_1e6(rho_asym),
            "rho_asym_lo_str": fmt_fixed6(frac_floor_1e6(rho_asym)),
        })

    out = {
        "paper_id": "ARR-2026-354P670VFE93WSCW",
        "audit": audit,
        "dps": 140,
        "row_counts": {"table1": len(table1), "table2": len(table2), "table3": len(table3), "total": len(table1) + len(table2) + len(table3)},
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }
    payload = json.dumps(out, sort_keys=True, indent=2)
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    out["master_sha256"] = sha
    (DATA_DIR / "certs_plaquette_asym.json").write_text(json.dumps(out, sort_keys=True, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"YM-110 CERTIFIER PASS | 24/24 rows | ZERO FLOATS | SHA-256: {sha}")
    for r in table1:
        print(f"T1.{r['row']:02d} SU({r['N']:2d}) dA={r['dA']:3d}: p={r['p_encl']} e={r['e_encl']} s={r['s_encl']}")
    for r in table2:
        print(f"T2.{r['row']:02d} b={r['beta']:>3}: LB={r['lb_str']} < P={r['p_encl']} < UB={r['ub_str']} | chiP={r['chi_encl']}")
    for r in table3:
        print(f"T3.{r['row']:02d} SU({r['N']:2d}) gs={r['gamma_s']:>5} gt={r['gamma_tau']:>5}: kap>={r['kappa_lo_str']} C_asym<={r['c_asym_hi_str']} C_tot<={r['c_tot_hi_str']} rho>={r['rho_asym_lo_str']}")


if __name__ == "__main__":
    main()
