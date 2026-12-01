"""Independent pytest cross-checks for YM-110 (ARR-2026-354P670VFE93WSCW)."""
from __future__ import annotations

import ast
import json
import math
from fractions import Fraction
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-plaquette-asymmetry-trace-anomaly-bounds")
DATA = json.loads((WORK / "data" / "certs_plaquette_asym.json").read_text(encoding="utf-8"))


def test_zero_float_audit_and_row_counts():
    src = (WORK / "code" / "certify_plaquette_asym.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    fl_lits = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    fl_calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]
    assert len(fl_lits) == 0
    assert len(fl_calls) == 0
    assert DATA["row_counts"] == {"table1": 8, "table2": 8, "table3": 8, "total": 24}


def test_table1_stefan_boltzmann_gluon_thermo():
    pi2 = math.pi ** 2
    for r in DATA["table1"]:
        N = r["N"]
        dA = N * N - 1
        assert r["dA"] == dA
        p = pi2 * dA / 45.0
        e = pi2 * dA / 15.0
        s = 4.0 * pi2 * dA / 45.0
        assert r["p_lo_1e6"] / 1e6 <= p <= r["p_hi_1e6"] / 1e6
        assert r["e_lo_1e6"] / 1e6 <= e <= r["e_hi_1e6"] / 1e6
        assert r["s_lo_1e6"] / 1e6 <= s <= r["s_hi_1e6"] / 1e6


def _su2_plaquette_quadrature(beta: float, n_grid: int = 2000) -> tuple[float, float]:
    """Independent 1D Haar quadrature on SU(2):
    P(beta) = <cos(th)> and chi_P(beta) = Var(cos(th)) under measure exp(beta cos th) sin^2(th) dth.
    """
    dth = math.pi / n_grid
    z = 0.0
    m1 = 0.0
    m2 = 0.0
    for i in range(n_grid):
        th = (i + 0.5) * dth
        c = math.cos(th)
        w = math.exp(beta * c) * (math.sin(th) ** 2)
        z += w
        m1 += w * c
        m2 += w * c * c
    p = m1 / z
    chi = m2 / z - p * p
    return p, chi


def test_table2_2d_su2_plaquette_quadrature_and_sandwich():
    for r in DATA["table2"]:
        beta = float(Fraction(r["beta"]))
        p_num, chi_num = _su2_plaquette_quadrature(beta)
        lb = beta / (2.0 + math.sqrt(beta * beta + 4.0))
        ub = (2.0 * beta) / (3.0 + math.sqrt(4.0 * beta * beta + 9.0))
        assert lb < p_num < ub
        assert r["p_lo_1e6"] / 1e6 - 1e-6 <= p_num <= r["p_hi_1e6"] / 1e6 + 1e-6
        assert r["chi_lo_1e6"] / 1e6 - 1e-6 <= chi_num <= r["chi_hi_1e6"] / 1e6 + 1e-6


def test_table3_4d_anisotropic_bakry_emery():
    for r in DATA["table3"]:
        N = r["N"]
        gs = Fraction(r["gamma_s"])
        gt = Fraction(r["gamma_tau"])
        kap = Fraction(N, 2) - max(32 * gs + 16 * gt, 48 * gt)
        assert kap == Fraction(r["kappa_frac"])
        assert kap > 0
        c_asym = Fraction(16) / (Fraction(N) * kap)
        c_tot = Fraction(4) / (Fraction(N) * kap)
        rho = Fraction(N) * kap / Fraction(32)
        assert float(c_asym) <= r["c_asym_hi_1e6"] / 1e6
        assert float(c_tot) <= r["c_tot_hi_1e6"] / 1e6
        assert float(rho) >= r["rho_asym_lo_1e6"] / 1e6
