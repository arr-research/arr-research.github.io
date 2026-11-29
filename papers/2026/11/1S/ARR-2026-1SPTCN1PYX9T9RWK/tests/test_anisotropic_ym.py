"""
Independent 60-digit verification and JSON/Lean/LaTeX parity tests for YM-21.
"""
from __future__ import annotations

import json
import re
from fractions import Fraction
from pathlib import Path

from mpmath import mp

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "certificates" / "anisotropic_ym_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "AnisotropicYMCerts.lean"
TEX_PATH = ROOT / "paper" / "main.tex"


def indep_c0(N: int, alpha: mp.mpf) -> mp.mpf:
    mp.dps = 65
    if N == 2:
        return (2 / alpha) * mp.besseli(1, alpha)
    x = alpha / N
    qm = max(30, int(3.0 * float(x)) + 25)
    bc = {k: mp.besseli(k, x) for k in range(qm + N + 4)}
    gI = lambda idx: bc[abs(idx)]
    zs = mp.mpf(0)
    for q in range(qm + 1):
        M = mp.matrix([[gI(l - j + q) for l in range(N)] for j in range(N)])
        zs += (1 if q == 0 else 2) * mp.det(M)
    return zs


def test_table1_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t1 = data["table1_strict_hierarchy"]
    assert len(t1) == 8
    for r in t1:
        d = r["d"]
        bs = mp.mpf(Fraction(r["beta_s"]).numerator) / mp.mpf(Fraction(r["beta_s"]).denominator)
        bt = mp.mpf(Fraction(r["beta_t"]).numerator) / mp.mpf(Fraction(r["beta_t"]).denominator)
        rs = mp.mpf(r["rho_s"])
        rt = mp.mpf(r["rho_t"])
        Ft = (rt / 2) * ((1 + rt) ** (2 * d - 3) - (1 - rt) ** (2 * d - 3))
        Fst = (rt / 2) * ((1 + rt) * (1 + rs) ** (2 * d - 4) - (1 - rt) * (1 - rs) ** (2 * d - 4))
        Fss = (rs / 2) * ((1 + rt) ** 2 * (1 + rs) ** (2 * d - 5) - (1 - rt) ** 2 * (1 - rs) ** (2 * d - 5))
        assert Ft <= 1 and Fst <= 1 and Fss <= 1
        sig_s_lo = -mp.log(mp.tanh(bs) / (rs ** 4))
        sig_t_lo = -mp.log(mp.tanh(bt) / (rt ** 4))
        if r["mode"] == "sigma_s > sigma_t":
            f_hi_0 = (d - 2) * mp.log(indep_c0(2, mp.mpf(d - 1) / 2 * bs))
            f_lo_t = (d - 1) * mp.log(indep_c0(2, bt))
            sig_hi = -mp.log((f_lo_t - f_hi_0) / ((d - 1) * bt))
            assert mp.mpf(r["sig_small_lo_dec"]) <= sig_t_lo < sig_hi <= mp.mpf(r["sig_small_hi_dec"]) < mp.mpf(r["sig_large_lo_dec"]) <= sig_s_lo
        else:
            f_hi_0 = (d - 1) * mp.log(indep_c0(2, bt))
            f_lo_s = (d - 2) * mp.log(indep_c0(2, bs))
            n_s = (d - 1) * (d - 2) // 2
            sig_hi = -mp.log((f_lo_s - f_hi_0) / (n_s * bs))
            assert mp.mpf(r["sig_small_lo_dec"]) <= sig_s_lo < sig_hi <= mp.mpf(r["sig_small_hi_dec"]) < mp.mpf(r["sig_large_lo_dec"]) <= sig_t_lo


def test_table2_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t2 = data["table2_anisotropic_enclosures"]
    assert len(t2) == 8
    for r in t2:
        d, N = r["d"], r["N"]
        bs = mp.mpf(r["bs_num"]) / mp.mpf(r["bs_den"])
        bt = mp.mpf(r["bt_num"]) / mp.mpf(r["bt_den"])
        n_s = (d - 1) * (d - 2) // 2
        f_lo = (d - 1) * mp.log(indep_c0(N, bt))
        if r["ub_method"] == "KS":
            f_hi = (d - 1) * mp.log(indep_c0(N, bt)) + n_s * bs
        else:
            w = mp.mpf(r["w_witness"])
            f_hi = (d - 1) * w * mp.log(indep_c0(N, bt / w)) + (d - 2) * (1 - w) * mp.log(indep_c0(N, (d - 1) * bs / (2 * (1 - w))))
        e_cl = (d - 1) * bt + n_s * bs
        assert mp.mpf(r["f_lo_dec"]) <= f_lo < f_hi <= mp.mpf(r["f_hi_dec"]) < e_cl


def test_table3_independent_60dps() -> None:
    mp.dps = 65
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    t3a = data["table3_bakry_and_tension_ub"]["bakry_emery"]
    t3b = data["table3_bakry_and_tension_ub"]["temporal_tension_ub"]
    assert len(t3a) == 4 and len(t3b) == 4
    for r in t3a:
        d, N = r["d"], r["N"]
        bs = Fraction(r["bs_num"], r["bs_den"])
        bt = Fraction(r["bt_num"], r["bt_den"])
        k_aniso = min(Fraction(N, 2) - Fraction(8 * (d - 1), N) * bt,
                      Fraction(N, 2) - Fraction(8, N) * bt - Fraction(8 * (d - 2), N) * bs)
        var_ub = Fraction(4, N) / k_aniso
        assert mp.mpf(r["k_aniso_lo_dec"]) <= mp.mpf(k_aniso.numerator) / k_aniso.denominator
        assert mp.mpf(r["var_ub_hi_dec"]) >= mp.mpf(var_ub.numerator) / var_ub.denominator
    for r in t3b:
        d, N = r["d"], r["N"]
        bs = mp.mpf(Fraction(r["beta_s"]).numerator) / Fraction(r["beta_s"]).denominator
        bt = mp.mpf(Fraction(r["beta_t"]).numerator) / Fraction(r["beta_t"]).denominator
        bt0 = mp.mpf(Fraction(r["beta_t0"]).numerator) / Fraction(r["beta_t0"]).denominator
        n_s = (d - 1) * (d - 2) // 2
        f_lo = (d - 1) * mp.log(indep_c0(N, bt))
        f_hi0 = (d - 1) * mp.log(indep_c0(N, bt0)) + n_s * bs
        p_lo = (f_lo - f_hi0) / ((d - 1) * (bt - bt0))
        sig_hi = -mp.log(p_lo)
        assert mp.mpf(r["p_t_lo_dec"]) <= p_lo
        assert mp.mpf(r["sig_t_hi_dec"]) >= sig_hi


def test_lean_and_latex_parity() -> None:
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    assert "sorry" not in lean_txt
    assert not re.search(r"^\s*import\s+", lean_txt, re.M)
    for r in data["table1_strict_hierarchy"]:
        assert str(r["sig_small_lo_scaled"]) in lean_txt
        assert str(r["sig_large_lo_scaled"]) in lean_txt
    for r in data["table2_anisotropic_enclosures"]:
        assert str(r["f_lo_scaled"]) in lean_txt
        assert str(r["f_hi_scaled"]) in lean_txt
    for r in data["table3_bakry_and_tension_ub"]["bakry_emery"]:
        assert str(r["k_aniso_lo_scaled"]) in lean_txt
    for r in data["table3_bakry_and_tension_ub"]["temporal_tension_ub"]:
        assert str(r["sig_t_hi_scaled"]) in lean_txt

    if TEX_PATH.exists():
        tex = TEX_PATH.read_text(encoding="utf-8")
        for r in data["table1_strict_hierarchy"]:
            assert r["sig_small_lo_dec"] in tex and r["sig_small_hi_dec"] in tex and r["sig_large_lo_dec"] in tex
        for r in data["table2_anisotropic_enclosures"]:
            assert r["f_lo_dec"] in tex and r["f_hi_dec"] in tex and r["gap_hi_dec"] in tex
        for r in data["table3_bakry_and_tension_ub"]["bakry_emery"]:
            assert r["k_aniso_lo_dec"] in tex and r["var_ub_hi_dec"] in tex
        for r in data["table3_bakry_and_tension_ub"]["temporal_tension_ub"]:
            assert r["p_t_lo_dec"] in tex and r["sig_t_hi_dec"] in tex
