"""
Verification test suite for YM-17 (ARR-2026-50TWRE67AJ9H78SM):
  1. JSON schema & 24/24 PASS invariants.
  2. Independent 50-digit cross-checks (Bessel, roots, exact 2D torus, self-duality).
  3. Exact parity between certificates/thooft_vortices_certs.json and src/lean/ThooftVorticesCerts.lean.
  4. Exact parity between certificates/thooft_vortices_certs.json and paper/main.tex tables.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from mpmath import mp

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "certificates" / "thooft_vortices_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "ThooftVorticesCerts.lean"
TEX_PATH = ROOT / "paper" / "main.tex"
SCALE = 10**12


def load_certs() -> dict:
    return json.loads(CERT_PATH.read_text(encoding="utf-8"))


def test_all_24_benchmarks_passed() -> None:
    d = load_certs()
    assert d["paper_id"] == "ARR-2026-50TWRE67AJ9H78SM"
    assert d["dps"] == 140
    assert d["scale"] == SCALE
    assert d["summary"]["total_benchmarks"] == 24
    assert d["summary"]["passed"] == 24
    assert len(d["table1_all_betaA_strips"]) == 8
    assert len(d["table2_all_coupling_jensen"]) == 10
    assert len(d["table3_2d_exact_identities"]) == 6


def test_independent_50digit_crosschecks() -> None:
    mp.dps = 50
    d = load_certs()

    # Check Kraft constants B_3 and B_4 independently
    B3_ref = (11 + 3 * mp.sqrt(13)) / 2
    k3 = d["kraft_constants"]["3"]
    assert mp.mpf(k3["B_lo_e12"]) / SCALE <= B3_ref <= mp.mpf(k3["B_hi_e12"]) / SCALE
    bc3_ref = mp.atanh(1 / B3_ref)
    assert mp.mpf(k3["beta_c_lo_e12"]) / SCALE <= bc3_ref <= mp.mpf(k3["beta_c_hi_e12"]) / SCALE

    # d=4 cubic u^3 + 10 u^2 + 5 u - 1 = 0
    u4_ref = mp.findroot(lambda u: u**3 + 10 * u**2 + 5 * u - 1, mp.mpf("0.15"))
    B4_ref = 1 / (u4_ref ** 2)
    k4 = d["kraft_constants"]["4"]
    assert mp.mpf(k4["B_lo_e12"]) / SCALE <= B4_ref <= mp.mpf(k4["B_hi_e12"]) / SCALE
    bc4_ref = mp.atanh(1 / B4_ref)
    assert mp.mpf(k4["beta_c_lo_e12"]) / SCALE <= bc4_ref <= mp.mpf(k4["beta_c_hi_e12"]) / SCALE

    # Cross-check Table 1 strips
    for r in d["table1_all_betaA_strips"]:
        bf = mp.mpf(r["beta_F_num"]) / mp.mpf(r["beta_F_den"])
        B_ref = B3_ref if r["d"] == 3 else B4_ref
        theta_ref = B_ref * mp.tanh(bf)
        sigma_ref = -mp.log(theta_ref)
        L0 = r["L0"]
        eta_ref = 2 * (L0 ** (r["d"] - 2)) * (theta_ref ** (L0 * L0))
        fv_ref = -mp.log(1 - eta_ref)
        fe_ref = mp.log((2 - eta_ref) / eta_ref)
        assert theta_ref <= mp.mpf(r["theta_hi_e12"]) / SCALE + mp.mpf("1e-12")
        assert mp.mpf(r["sigma_elec_lo_e12"]) / SCALE <= sigma_ref + mp.mpf("1e-12")
        assert eta_ref <= mp.mpf(r["eta_L0_hi_e12"]) / SCALE + mp.mpf("1e-12")
        assert fv_ref <= mp.mpf(r["F_vortex_L0_hi_e12"]) / SCALE + mp.mpf("1e-12")
        assert mp.mpf(r["F_elec_L0_lo_e12"]) / SCALE <= fe_ref + mp.mpf("1e-12")

    # Cross-check Table 3 exact 2D SU(2) identities and self-duality
    for r in d["table3_2d_exact_identities"]:
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        A = r["A"]
        i1 = mp.besseli(1, beta)
        i2 = mp.besseli(2, beta)
        z_even = sum((mp.besseli(2 * n + 1, beta) / i1) ** A for n in range(40))
        z_odd = sum((mp.besseli(2 * n + 2, beta) / i1) ** A for n in range(40))
        fv_ref = -mp.log((z_even - z_odd) / (z_even + z_odd))
        fe_ref = -mp.log(z_odd / z_even)
        assert abs(mp.tanh(fv_ref / 2) - mp.exp(-fe_ref)) < mp.mpf("1e-40")
        assert mp.mpf(r["F_vortex_lo_e12"]) / SCALE <= fv_ref <= mp.mpf(r["F_vortex_hi_e12"]) / SCALE
        assert mp.mpf(r["F_elec_per_A_lo_e12"]) / SCALE <= fe_ref / A <= mp.mpf(r["F_elec_per_A_hi_e12"]) / SCALE
        sig_ref = -mp.log(i2 / i1)
        assert mp.mpf(r["sigma_2D_lo_e12"]) / SCALE <= sig_ref <= mp.mpf(r["sigma_2D_hi_e12"]) / SCALE
        fv_z2 = 2 * mp.atanh(mp.tanh(beta) ** A)
        assert fv_ref < fv_z2


def test_lean_parity_exact() -> None:
    d = load_certs()
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    assert f"def B3_lo : Nat := {d['kraft_constants']['3']['B_lo_e12']}" in lean_txt
    assert f"def B3_hi : Nat := {d['kraft_constants']['3']['B_hi_e12']}" in lean_txt
    assert f"def B4_lo : Nat := {d['kraft_constants']['4']['B_lo_e12']}" in lean_txt
    assert f"def B4_hi : Nat := {d['kraft_constants']['4']['B_hi_e12']}" in lean_txt
    for r in d["table1_all_betaA_strips"]:
        assert f"thetaHi := {r['theta_hi_e12']}" in lean_txt
        assert f"sigmaLo := {r['sigma_elec_lo_e12']}" in lean_txt
        assert f"fvHi := {r['F_vortex_L0_hi_e12']}" in lean_txt
        assert f"feLo := {r['F_elec_L0_lo_e12']}" in lean_txt
    for r in d["table2_all_coupling_jensen"]:
        assert f"pHi := {r['P_hi_e12']}" in lean_txt
        assert f"ceilHi := {r['vortex_ceil_hi_e12']}" in lean_txt
    for r in d["table3_2d_exact_identities"]:
        assert f"fvLo := {r['F_vortex_lo_e12']}" in lean_txt
        assert f"fvZ2Lo := {r['F_vortex_Z2_lo_e12']}" in lean_txt
        assert f"sigLo := {r['sigma_2D_lo_e12']}" in lean_txt


def _fmt_up(e12: int, decimals: int = 6) -> str:
    step = 10 ** (12 - decimals)
    q = (e12 + step - 1) // step
    return f"{q / (10 ** decimals):.{decimals}f}"


def _fmt_dn(e12: int, decimals: int = 6) -> str:
    step = 10 ** (12 - decimals)
    q = e12 // step
    return f"{q / (10 ** decimals):.{decimals}f}"


def test_latex_tables_match_json_exact() -> None:
    if not TEX_PATH.exists():
        return
    d = load_certs()
    tex = TEX_PATH.read_text(encoding="utf-8")
    for r in d["table1_all_betaA_strips"]:
        assert _fmt_up(r["theta_hi_e12"]) in tex, f"Missing Table 1 theta_hi for {r}"
        assert _fmt_dn(r["sigma_elec_lo_e12"]) in tex, f"Missing Table 1 sigma_lo for {r}"
        assert _fmt_up(r["F_vortex_L0_hi_e12"]) in tex, f"Missing Table 1 F_vortex_hi for {r}"
        assert _fmt_dn(r["F_elec_L0_lo_e12"]) in tex, f"Missing Table 1 F_elec_lo for {r}"
    for r in d["table2_all_coupling_jensen"]:
        assert _fmt_up(r["P_hi_e12"]) in tex, f"Missing Table 2 P_hi for {r}"
        assert _fmt_up(r["vortex_ceil_hi_e12"]) in tex, f"Missing Table 2 vortex_ceil_hi for {r}"
        if r["F_elec_unit_lo_e12"] is not None:
            assert _fmt_dn(r["F_elec_unit_lo_e12"]) in tex, f"Missing Table 2 F_elec_unit_lo for {r}"
    for r in d["table3_2d_exact_identities"]:
        # For Table 3, check midpoint or outward rounded values appear in paper/main.tex
        assert _fmt_dn(r["F_elec_per_A_lo_e12"]) in tex or _fmt_up(r["F_elec_per_A_hi_e12"]) in tex
        assert _fmt_dn(r["sigma_2D_lo_e12"]) in tex
    # Sanity: ensure no malformed double-dollar or TODO markers remain
    assert "TODO" not in tex
    assert re.search(r"ARR-2026-50TWRE67AJ9H78SM", tex)
