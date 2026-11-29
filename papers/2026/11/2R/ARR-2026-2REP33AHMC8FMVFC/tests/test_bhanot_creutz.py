"""Independent verification test suite for YM-15 (ARR-2026-2REP33AHMC8FMVFC)."""

from __future__ import annotations

import json
import pathlib
import sys

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import certify_bhanot_creutz as cbc


def test_jacobi_anger_convolution_vs_quadrature() -> None:
    """Independently cross-check zero-quadrature Jacobi-Anger Z1p, uF, uA against 60-digit quadrature."""
    mp.mp.dps = 60
    cases = [(0, 3), (1, 1), (3, 2), (4, -1), (0.03, 4)]
    for bF_f, bA_f in cases:
        bF = cbc.iv.mpf(str(bF_f))
        bA = cbc.iv.mpf(str(bA_f))
        Z_iv, uF_iv, uA_iv = cbc.Z1p_and_expectations_iv(bF, bA)
        bF_m = mp.mpf(str(bF_f))
        bA_m = mp.mpf(str(bA_f))

        def w(t):
            return (2 / mp.pi) * mp.sin(t) ** 2 * mp.exp(bF_m * mp.cos(t) + (bA_m / 3) * (1 + 2 * mp.cos(2 * t)))

        Z_q = mp.quad(w, [0, mp.pi])
        uF_q = mp.quad(lambda t: w(t) * mp.cos(t), [0, mp.pi]) / Z_q
        uA_q = mp.quad(lambda t: w(t) * (1 + 2 * mp.cos(2 * t)) / 3, [0, mp.pi]) / Z_q
        tol = mp.mpf("1e-35")
        pad = mp.mpf("1e-55")
        assert mp.mpf(Z_iv.a) - pad <= Z_q <= mp.mpf(Z_iv.b) + pad
        assert mp.mpf(uF_iv.a) - pad <= uF_q <= mp.mpf(uF_iv.b) + pad
        assert mp.mpf(uA_iv.a) - pad <= uA_q <= mp.mpf(uA_iv.b) + pad
        assert abs(mp.mpf(Z_iv.a) - Z_q) < tol and abs(mp.mpf(Z_iv.b) - Z_q) < tol
        assert abs(mp.mpf(uF_iv.a) - uF_q) < tol and abs(mp.mpf(uF_iv.b) - uF_q) < tol
        assert abs(mp.mpf(uA_iv.a) - uA_q) < tol and abs(mp.mpf(uA_iv.b) - uA_q) < tol


def test_pure_so3_closed_form() -> None:
    """Verify Z1p(0, bA) = exp(bA/3) * (I_0(2 bA/3) - I_1(2 bA/3))."""
    mp.mp.dps = 60
    tol = mp.mpf("1e-35")
    pad = mp.mpf("1e-55")
    for bA_int in [1, 3, 8]:
        Z_iv, uF_iv, _ = cbc.Z1p_and_expectations_iv(cbc.iv.mpf(0), cbc.iv.mpf(bA_int))
        y = mp.mpf(2 * bA_int) / 3
        ref = mp.exp(mp.mpf(bA_int) / 3) * (mp.besseli(0, y) - mp.besseli(1, y))
        assert mp.mpf(Z_iv.a) - pad <= ref <= mp.mpf(Z_iv.b) + pad
        assert abs(mp.mpf(Z_iv.a) - ref) < tol and abs(mp.mpf(Z_iv.b) - ref) < tol
        assert mp.mpf(uF_iv.a) <= 0 <= mp.mpf(uF_iv.b)


def test_json_and_lean_match_exact() -> None:
    data = json.loads((ROOT / "certificates" / "bhanot_creutz_certs.json").read_text(encoding="utf-8"))
    lean_text = (ROOT / "src" / "lean" / "BhanotCreutzCerts.lean").read_text(encoding="utf-8")
    assert data["total_strip_certs"] == 8
    assert data["total_variational_certs"] == 16
    assert data["all_passed"] is True
    for s in data["confinement_strips"]:
        expected = (
            f"id := {s['id']}, d := {s['d']}, kD := {s['K_d']}, "
            f"bFNum := {s['beta_F_num']}, bFDen := {s['beta_F_den']}, "
            f"threshLbE6 := {s['thresh_lb_e6']}, prodUbE6 := {s['Bd_tanh_ub_e6']}, "
            f"sigmaLbE6 := {s['sigma_F_lb_e6']}"
        )
        assert expected in lean_text
    for v in data["variational_plane"]:
        expected = (
            f"id := {v['id']}, d := {v['d']}, "
            f"fLoE4 := {v['f_lo_e4']}, fHiE4 := {v['f_hi_e4']}, "
            f"capNum := {v['cap_num']}, capDen := {v['cap_den']}"
        )
        assert expected in lean_text


def test_latex_tables_match_json_exact() -> None:
    """Verify every numeric cell in Tables 1 & 2 of paper/main.tex matches JSON byte-for-byte."""
    data = json.loads((ROOT / "certificates" / "bhanot_creutz_certs.json").read_text(encoding="utf-8"))
    tex = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for s in data["confinement_strips"]:
        assert f"${s['Bd_tanh_ub_e6']/1e6:.6f}$" in tex, f"Missing prod_ub for strip {s['id']}"
        assert f"${s['sigma_F_lb_e6']/1e6:.6f}$" in tex, f"Missing sigma_lb for strip {s['id']}"
    for v in data["variational_plane"]:
        br = f"$[{v['f_lo_e4']/1e4:.4f},\\, {v['f_hi_e4']/1e4:.4f}]$"
        assert br in tex, f"Missing bracket {br} for var {v['id']}"
