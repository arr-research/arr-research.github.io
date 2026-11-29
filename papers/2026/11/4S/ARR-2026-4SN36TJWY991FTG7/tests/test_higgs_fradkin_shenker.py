"""
Independent 60-digit verification and JSON/Lean/LaTeX parity tests for YM-20.
"""
from __future__ import annotations

import json
import re
from fractions import Fraction
from pathlib import Path

from mpmath import mp

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "certificates" / "higgs_fradkin_shenker_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "HiggsFradkinShenkerCerts.lean"
TEX_PATH = ROOT / "paper" / "main.tex"


def indep_c0_u1(N: int, alpha: mp.mpf) -> tuple[mp.mpf, mp.mpf]:
    mp.dps = 65
    if N == 2:
        i1 = mp.besseli(1, alpha)
        i2 = mp.besseli(2, alpha)
        return (2 / alpha) * i1, i2 / i1
    x = alpha / N
    qm = max(30, int(3.0 * float(x)) + 25)
    bc = {k: mp.besseli(k, x) for k in range(qm + N + 4)}
    def gI(idx: int) -> mp.mpf:
        return bc[abs(idx)]
    def gIp(idx: int) -> mp.mpf:
        return (gI(idx - 1) + gI(idx + 1)) / 2
    zs = mp.mpf(0)
    dzs = mp.mpf(0)
    for q in range(qm + 1):
        M = mp.matrix([[gI(l - j + q) for l in range(N)] for j in range(N)])
        dv = mp.det(M)
        ddv = mp.mpf(0)
        for r in range(N):
            Mr = mp.matrix([[gIp(l - j + q) if j == r else M[j, l] for l in range(N)] for j in range(N)])
            ddv += mp.det(Mr)
        mult = 1 if q == 0 else 2
        zs += mult * dv
        dzs += mult * ddv
    return zs, dzs / (N * zs)


def test_table1_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_string_breaking"]
    assert len(t1) == 8
    for r in t1:
        k = mp.mpf(r["kappa_num"]) / mp.mpf(r["kappa_den"])
        _, u1 = indep_c0_u1(r["N"], k)
        v_ub = 2 * mp.log(1 / u1) + 8 * (r["d"] - 1) * k
        assert mp.mpf(r["u1_lo_dec"]) <= u1
        assert mp.mpf(r["v_ub_dec"]) >= v_ub
        assert abs(mp.mpf(r["v_ub_dec"]) - v_ub) < mp.mpf("2e-6")


def test_table2_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t2a = data["table2_mass_gap_and_bakry_emery"]["higgs_dobrushin"]
    t2b = data["table2_mass_gap_and_bakry_emery"]["bakry_emery"]
    assert len(t2a) == 4 and len(t2b) == 4
    c_half = mp.mpf(1) / 3 - mp.sqrt(3) / (4 * mp.pi)
    for r in t2a:
        d = r["d"]
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        k = mp.mpf(r["kappa_num"]) / mp.mpf(r["kappa_den"])
        x_sin = ((d - 1) * b + mp.sqrt(((d - 1) * b) ** 2 + 3 * k)) / k
        tail = (2 / c_half) * mp.exp(4 * (d - 1) * b - k / 2)
        alpha = 6 * mp.sqrt(2) * (d - 1) * b * mp.sqrt(x_sin ** 2 + tail)
        m_lb = -mp.log(alpha)
        assert alpha < 1 and m_lb > 0
        assert mp.mpf(r["alpha_dob_hi_dec"]) >= alpha
        assert mp.mpf(r["m_higgs_lo_dec"]) <= m_lb
        assert abs(mp.mpf(r["m_higgs_lo_dec"]) - m_lb) < mp.mpf("2e-6")

    for r in t2b:
        d, N = r["d"], r["N"]
        b = Fraction(r["beta_num"], r["beta_den"])
        k = Fraction(r["kappa_num"], r["kappa_den"])
        denom = Fraction(N * N, 1) - 16 * (d - 1) * b - 2 * k
        assert denom > 0
        k_be = mp.mpf(denom.numerator) / mp.mpf(denom.denominator * 2 * N)
        var_ub = mp.mpf(8 * denom.denominator) / mp.mpf(denom.numerator)
        assert mp.mpf(r["kappa_be_lo_dec"]) <= k_be
        assert mp.mpf(r["var_ub_hi_dec"]) >= var_ub


def test_table3_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t3 = data["table3_free_energy_enclosures"]
    assert len(t3) == 8
    for r in t3:
        d, N = r["d"], r["N"]
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        k = mp.mpf(r["kappa_num"]) / mp.mpf(r["kappa_den"])
        c0_b, _ = indep_c0_u1(N, (mp.mpf(d) / 2) * b)
        c0_k, _ = indep_c0_u1(N, mp.mpf(d) * k)
        f_hi = (mp.mpf(2) / d) * mp.log(c0_b) + (mp.mpf(2) / (d * (d - 1))) * mp.log(c0_k)
        if r["lb_method"] == "uGB":
            h = mp.mpf(r["h_num"]) / mp.mpf(r["h_den"])
            c0_h, u_h = indep_c0_u1(N, N * h)
            lam_h = N * h * u_h - mp.log(c0_h)
            f_lo = b * (u_h ** 4) + (mp.mpf(2) / (d - 1)) * (k * u_h - lam_h)
        else:
            c0_b0, _ = indep_c0_u1(N, b)
            c0_k0, _ = indep_c0_u1(N, k)
            f_lo = (mp.mpf(2) / d) * mp.log(c0_b0) + (mp.mpf(2) / (d * (d - 1))) * mp.log(c0_k0)
        e_cl = b + (mp.mpf(2) / (d - 1)) * k
        assert mp.mpf(r["f_lo_dec"]) <= f_lo < f_hi <= mp.mpf(r["f_hi_dec"]) < e_cl
        assert mp.mpf(r["gap_hi_dec"]) >= f_hi - f_lo


def test_lean_and_latex_parity() -> None:
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    assert "sorry" not in lean_txt
    assert not re.search(r"^\s*import\s+", lean_txt, re.M)
    for r in data["table1_string_breaking"]:
        assert str(r["v_ub_scaled"]) in lean_txt
    for r in data["table2_mass_gap_and_bakry_emery"]["higgs_dobrushin"]:
        assert str(r["alpha_dob_hi_scaled"]) in lean_txt
        assert str(r["m_higgs_lo_scaled"]) in lean_txt
    for r in data["table2_mass_gap_and_bakry_emery"]["bakry_emery"]:
        assert str(r["kappa_be_lo_scaled"]) in lean_txt
        assert str(r["var_ub_hi_scaled"]) in lean_txt
    for r in data["table3_free_energy_enclosures"]:
        assert str(r["f_lo_scaled"]) in lean_txt
        assert str(r["f_hi_scaled"]) in lean_txt

    if TEX_PATH.exists():
        tex = TEX_PATH.read_text(encoding="utf-8")
        for r in data["table1_string_breaking"]:
            assert r["u1_lo_dec"] in tex and r["v_ub_dec"] in tex
        for r in data["table2_mass_gap_and_bakry_emery"]["higgs_dobrushin"]:
            assert r["alpha_dob_hi_dec"] in tex and r["m_higgs_lo_dec"] in tex
        for r in data["table2_mass_gap_and_bakry_emery"]["bakry_emery"]:
            assert r["kappa_be_lo_dec"] in tex and r["var_ub_hi_dec"] in tex
        for r in data["table3_free_energy_enclosures"]:
            assert r["f_lo_dec"] in tex and r["f_hi_dec"] in tex and r["gap_hi_dec"] in tex
