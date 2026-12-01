"""Independent pytest cross-checks for YM-102 (ARR-2026-03B35EGDTT87XSWV)."""
from __future__ import annotations

import ast
import json
import math
from fractions import Fraction
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-quark-antiquark-free-energy-casimir-bounds")
DATA = json.loads((WORK / "data" / "certs_qqbar_casimir.json").read_text(encoding="utf-8"))


def test_zero_float_audit_and_row_counts():
    src = (WORK / "code" / "certify_qqbar_casimir.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    fl_lits = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    fl_calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]
    assert len(fl_lits) == 0
    assert len(fl_calls) == 0
    assert DATA["row_counts"] == {"table1": 8, "table2": 8, "table3": 8, "total": 24}


def test_table1_all_N_casimir_ordering():
    for r in DATA["table1"]:
        N = r["N"]
        as2 = Fraction(r["dC_AS2_frac"])
        adj = Fraction(r["dC_A_frac"])
        s2 = Fraction(r["dC_S2_frac"])
        gap = Fraction(r["gap_S2_A_frac"])
        assert as2 == Fraction(2 * (N - 2), N - 1)
        assert adj == Fraction(2 * N * N, N * N - 1)
        assert s2 == Fraction(2 * (N + 2), N + 1)
        assert gap == s2 - adj == Fraction(2 * (N - 2), N * N - 1)
        if N >= 3:
            assert 1 <= as2 < 2 < adj < s2
        else:
            assert as2 == 0 and adj == s2 == Fraction(8, 3)


def _su2_character_coeff_quadrature(two_j: int, beta: float, n_grid: int = 2000) -> float:
    """Independent 1D numerical quadrature of SU(2) character coefficient:
    c_j(beta) = (1/(2j+1)) * (2/pi) * int_0^pi exp(beta cos th) sin((2j+1) th) sin(th) dth.
    """
    dth = math.pi / n_grid
    acc = 0.0
    for i in range(n_grid):
        th = (i + 0.5) * dth
        acc += math.exp(beta * math.cos(th)) * math.sin((two_j + 1) * th) * math.sin(th)
    return (2.0 / math.pi) * (acc * dth) / (two_j + 1)


def test_table2_2d_su2_wilson_quadrature_crosscheck():
    for r in DATA["table2"]:
        two_j = r["two_j"]
        beta = float(Fraction(r["beta"]))
        c0 = _su2_character_coeff_quadrature(0, beta)
        cF = _su2_character_coeff_quadrature(1, beta)
        cR = _su2_character_coeff_quadrature(two_j, beta)
        rho_num = math.log(cR / c0) / math.log(cF / c0)
        lo = r["rho_lo_1e6"] / 1e6
        hi = r["rho_hi_1e6"] / 1e6
        assert lo - 1e-6 <= rho_num <= hi + 1e-6
        dC = float(Fraction(r["dC_frac"]))
        assert two_j < rho_num < dC


def test_table3_4d_bakry_emery_casimir_and_free_energy():
    for r in DATA["table3"]:
        N = r["N"]
        nt = r["N_tau"]
        gamma = Fraction(r["gamma"])
        kap = Fraction(N) * (Fraction(1, 2) - 24 * gamma)
        assert kap == Fraction(r["kappa_frac"])
        rep = r["rep"]
        if rep == "F":
            c2 = Fraction(N * N - 1, 2 * N)
        elif rep == "A":
            c2 = Fraction(N)
        else:
            c2 = Fraction((N - 2) * (N + 1), N)
        vR = Fraction(2 * nt) * c2 / (Fraction(N * N - 1) * kap)
        alphaR = Fraction(1, 2) / vR
        assert vR == Fraction(r["vR_frac"])
        assert alphaR == Fraction(r["alpha_frac"])
        assert float(vR) <= r["vR_hi_1e6"] / 1e6
        assert float(alphaR) >= r["alpha_lo_1e6"] / 1e6
        if rep != "A" and vR < 1:
            f_ex = -math.log(float(vR)) / nt
            assert r["F_floor_1e6"] / 1e6 <= f_ex
            assert abs(f_ex - r["F_floor_1e6"] / 1e6) < 2e-6
