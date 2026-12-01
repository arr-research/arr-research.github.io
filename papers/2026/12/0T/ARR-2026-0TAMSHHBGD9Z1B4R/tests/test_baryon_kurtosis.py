"""Independent pytest cross-checks for YM-101 (ARR-2026-0TAMSHHBGD9Z1B4R)."""
from __future__ import annotations

import ast
import json
import math
from fractions import Fraction
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-fourth-order-baryon-kurtosis-ratio-bounds")
DATA = json.loads((WORK / "data" / "certs_baryon_kurtosis.json").read_text(encoding="utf-8"))


def test_zero_float_audit_and_row_counts():
    src = (WORK / "code" / "certify_baryon_kurtosis.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    fl_lits = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    fl_calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]
    assert len(fl_lits) == 0 and len(fl_calls) == 0
    assert DATA["row_counts"] == {"table1": 10, "table2": 6, "table3": 8, "total": 24}


def _su3_baryon_Z_numeric(nf: int, c: float, mu_B: float, n_grid: int = 48) -> float:
    """Direct 2D SU(3) maximal-torus Weyl integration of Z^{(Nf)}(c; mu_B)."""
    dt = 2.0 * math.pi / n_grid
    tot = 0.0
    mu_q = mu_B / 3.0
    ch, sh = math.cosh(mu_q), math.sinh(mu_q)
    for i in range(n_grid):
        t1 = (i + 0.37) * dt
        for j in range(n_grid):
            t2 = (j + 0.61) * dt
            t3 = -(t1 + t2)
            ths = (t1, t2, t3)
            w_haar = 1.0
            for a in range(3):
                for b in range(a + 1, 3):
                    s = math.sin(0.5 * (ths[a] - ths[b]))
                    w_haar *= 4.0 * s * s
            d_val = 1.0 + 0.0j
            for th in ths:
                d_val *= (c + math.cos(th) * ch + 1j * math.sin(th) * sh)
            tot += w_haar * (d_val.real ** nf if False else (d_val ** nf).real)
    return tot / (6.0 * n_grid * n_grid)


def test_1d_su3_weyl_numeric_matches_exact_cumulants():
    # Use 5-point central finite difference of ln Z(mu_B) around mu_B = 0 with h = 0.05
    h = 0.05
    for row in [DATA["table1"][0], DATA["table1"][2], DATA["table1"][4], DATA["table1"][7]]:
        nf = row["Nf"]
        c = float(Fraction(row["c"]))
        f0 = math.log(_su3_baryon_Z_numeric(nf, c, 0.0))
        f1 = math.log(_su3_baryon_Z_numeric(nf, c, h))
        f2 = math.log(_su3_baryon_Z_numeric(nf, c, 2 * h))
        f3 = math.log(_su3_baryon_Z_numeric(nf, c, 3 * h))
        # High-order even finite differences (since f(-x) = f(x)):
        chi2_num = (-f2 / 6.0 + 8.0 * f1 / 3.0 - 2.5 * f0) / (h * h)
        chi4_num = (2.0 * f2 - 8.0 * f1 + 6.0 * f0) / (h**4)
        # Better 6th-order for chi4: (-f3/3 + 4*f2 - 13*f1 + 28/3*f0)/h^4?
        # Standard symmetric 4th deriv O(h^4): (-f3/3 + 4*f2 - 13*f1 + 28/3*f0) -> check:
        # for x^4: (-81/3 + 64 - 13) = 24! for x^2: (-9/3 + 16 - 13) = 0! for x^6: (-729/3 + 256 - 13) = 0!
        chi4_num = (-f3 / 3.0 + 4.0 * f2 - 13.0 * f1 + (28.0 / 3.0) * f0) / (h**4)
        chi2_ex = float(Fraction(row["chi2_frac"]))
        chi4_ex = float(Fraction(row["chi4_frac"]))
        assert abs(chi2_num - chi2_ex) < 1e-6
        assert abs(chi4_num - chi4_ex) < 1e-5


def test_all_N_chiral_trichotomy_and_su2_weyl():
    # Direct 1D SU(2) Weyl integration for Nf=1 at c=1 and c=3/2
    for c_str, exp_ratio in [("1", Fraction(-1, 5)), ("3/2", Fraction(2, 5))]:
        c = float(Fraction(c_str))
        n_g = 200
        def z_su2(mu):
            tot = 0.0
            ch, sh = math.cosh(mu / 2.0), math.sinh(mu / 2.0)
            for k in range(n_g):
                th = (k + 0.5) * math.pi / n_g
                w = (2.0 / math.pi) * (math.sin(th) ** 2) * (math.pi / n_g)
                d = (c + math.cos(th) * ch + 1j * math.sin(th) * sh) * (c + math.cos(th) * ch - 1j * math.sin(th) * sh)
                tot += w * d.real
            return tot
        h = 0.05
        f0, f1, f2, f3 = [math.log(z_su2(k * h)) for k in range(4)]
        c2 = (-f2 / 6.0 + 8.0 * f1 / 3.0 - 2.5 * f0) / (h * h)
        c4 = (-f3 / 3.0 + 4.0 * f2 - 13.0 * f1 + (28.0 / 3.0) * f0) / (h**4)
        assert abs(c4 / c2 - float(exp_ratio)) < 1e-6


def test_4d_bakry_emery_and_sb_bounds():
    for r in DATA["table2"]:
        N = r["N"]
        sb_ex = 6.0 / (math.pi**2 * N * N)
        assert float(r["sb_ratio_encl"][0]) <= sb_ex <= float(r["sb_ratio_encl"][1])
    for r in DATA["table3"]:
        N, nf = r["N"], r["Nf"]
        m, g = Fraction(r["m"]), Fraction(r["gamma"])
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g) - Fraction(nf) * (m + 1) / (2 * m * m)
        assert kap == Fraction(r["kappa_frac"]) and kap > 0
        bm = Fraction(1216 * N) / (m**8)
        assert float(Fraction(nf) * bm / kap) <= r["db_hi_1e9"] / 1e9
        assert float(Fraction(nf * nf) * bm / (Fraction(N * N) * kap)) <= r["db_baryon_hi_1e9"] / 1e9
