"""
Independent 60-digit verification and JSON/Lean/LaTeX parity tests for YM-22.
"""
from __future__ import annotations

import json
import re
from fractions import Fraction
from pathlib import Path

from mpmath import mp

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "certificates" / "tek_bounds_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "TekBoundsCerts.lean"
TEX_PATH = ROOT / "paper" / "main.tex"


def test_table1_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_2d_tek_exact"]
    assert len(t1) == 8
    for r in t1:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        c0 = (2 / b) * mp.besseli(1, b)
        if r["twist_k"] == 1:
            z = (mp.besseli(0, b) - mp.exp(-b)) / b
            p = (mp.besseli(1, b) + mp.exp(-b)) / (mp.besseli(0, b) - mp.exp(-b)) - 1 / b
        else:
            z = (mp.exp(b) - mp.besseli(0, b)) / b
            p = (mp.exp(b) - mp.besseli(1, b)) / (mp.exp(b) - mp.besseli(0, b)) - 1 / b
        f = mp.log(z)
        ratio = z / c0
        assert mp.mpf(r["f_dec"]) <= f and abs(mp.mpf(r["f_dec"]) - f) < mp.mpf("2e-6")
        assert mp.mpf(r["p_dec"]) <= p and abs(mp.mpf(r["p_dec"]) - p) < mp.mpf("2e-6")
        assert mp.mpf(r["ratio_dec"]) <= ratio and abs(mp.mpf(r["ratio_dec"]) - ratio) < mp.mpf("2e-6")


def test_table2_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t2 = data["table2_3d4d_tek_enclosures"]
    assert len(t2) == 8
    for r in t2:
        d, k = r["d"], r["twist_k"]
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        z2_3b = (mp.besseli(0, 3 * b) - mp.exp(-3 * b)) / (3 * b) if k == 1 else (mp.exp(3 * b) - mp.besseli(0, 3 * b)) / (3 * b)
        f_hi = mp.log(z2_3b) / 3
        h = mp.mpf(r["h_witness"])
        if h == 0:
            f_lo = (b / 4) if k == 0 else (-b / 4)
        else:
            i1 = mp.besseli(1, 2 * h)
            i2 = mp.besseli(2, 2 * h)
            i3 = mp.besseli(3, 2 * h)
            ua = i3 / i1
            lam = 2 * h * (i2 / i1) - mp.log(i1 / h)
            ep = ua ** 2 - mp.mpf("0.25") * (1 - ua) ** 2 if k == 1 else (1 + 6 * ua - 3 * ua ** 2) / 4
            f_lo = b * ep - (mp.mpf(2) / (d - 1)) * lam
        assert mp.mpf(r["f_lo_dec"]) <= f_lo < f_hi <= mp.mpf(r["f_hi_dec"]) < b
        assert mp.mpf(r["gap_hi_dec"]) >= f_hi - f_lo


def test_table3_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t3 = data["table3_bakry_emery_tek"]
    assert len(t3) == 8
    for r in t3:
        d, N = r["d"], r["N"]
        g = Fraction(r["g_num"], r["g_den"])
        one_m = Fraction(1, 1) - 16 * (d - 1) * g
        k_d = Fraction(N, 2) * one_m
        var_tek = Fraction(16, N * N) / one_m
        var_tor = Fraction(8, N * N) / one_m
        assert mp.mpf(r["kappa_lo_dec"]) <= mp.mpf(k_d.numerator) / k_d.denominator
        assert mp.mpf(r["var_tek_hi_dec"]) >= mp.mpf(var_tek.numerator) / var_tek.denominator
        assert mp.mpf(r["var_tor_hi_dec"]) >= mp.mpf(var_tor.numerator) / var_tor.denominator


def test_lean_and_latex_parity() -> None:
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    assert "sorry" not in lean_txt
    assert not re.search(r"^\s*import\s+", lean_txt, re.M)
    for r in data["table1_2d_tek_exact"]:
        assert str(r["ratio_lo_scaled"]) in lean_txt
    for r in data["table2_3d4d_tek_enclosures"]:
        assert str(r["f_lo_scaled"]) in lean_txt
        assert str(r["f_hi_scaled"]) in lean_txt
    for r in data["table3_bakry_emery_tek"]:
        assert str(r["kappa_lo_scaled"]) in lean_txt
        assert str(r["var_tek_hi_scaled"]) in lean_txt

    if TEX_PATH.exists():
        tex = TEX_PATH.read_text(encoding="utf-8")
        for r in data["table1_2d_tek_exact"]:
            assert r["f_dec"] in tex and r["p_dec"] in tex and r["ratio_dec"] in tex
        for r in data["table2_3d4d_tek_enclosures"]:
            assert r["f_lo_dec"] in tex and r["f_hi_dec"] in tex and r["gap_hi_dec"] in tex
        for r in data["table3_bakry_emery_tek"]:
            assert r["kappa_lo_dec"] in tex and r["var_tek_hi_dec"] in tex and r["var_tor_hi_dec"] in tex
