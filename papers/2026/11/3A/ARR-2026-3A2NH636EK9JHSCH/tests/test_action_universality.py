"""Independent verification test suite for YM-14 (ARR-2026-3A2NH636EK9JHSCH)."""

from __future__ import annotations

import json
import pathlib
import sys

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import certify_action_universality as cau


def test_bessel_series_vs_mpmath_reference() -> None:
    mp.mp.dps = 60
    for n in [0, 1, 2, 3, 5, 7]:
        for b in [1, 4, 10, 20]:
            val = cau.iv_besseli_series(n, cau.iv.mpf(b), K=180)
            ref = mp.besseli(n, b)
            assert abs(mp.mpf(val.a) - ref) < mp.mpf("1e-50")
            assert abs(mp.mpf(val.b) - ref) < mp.mpf("1e-50")


def test_manton_gauss_plus_tail_vs_quadrature() -> None:
    mp.mp.dps = 60
    for two_j in [0, 1, 2, 4]:
        n = two_j + 1
        for b in [2, 4, 10, 20]:
            encl = cau.iv_c_M_gauss(two_j, cau.iv.mpf(b))
            exact = (mp.mpf(2) / (mp.pi * n)) * mp.quad(
                lambda t: mp.sin(t) * mp.sin(n * t) * mp.exp(-b * t * t / 2),
                [0, mp.pi],
            )
            assert mp.mpf(encl.a) <= exact <= mp.mpf(encl.b)


def test_json_and_lean_match_exact() -> None:
    data = json.loads((ROOT / "certificates" / "action_universality_certs.json").read_text(encoding="utf-8"))
    lean_text = (ROOT / "src" / "lean" / "ActionUniversalityCerts.lean").read_text(encoding="utf-8")
    assert data["total_comparison_certs"] == 24
    assert data["total_crossing_certs"] == 6
    assert data["all_passed"] is True
    for c in data["comparison_certificates"]:
        expected = (
            f"id := {c['id']}, twoJ := {c['two_j']}, beta := {c['beta']}, "
            f"sMUbE6 := {c['sM_ub_e6']}, sHKNum := {c['sHK_num']}, sHKDen := {c['sHK_den']}, "
            f"sWLbE6 := {c['sW_lb_e6']}, casNum := {c['cas_num']}, casDen := {c['cas_den']}, "
            f"rWUbE6 := {c['rW_ub_e6']}, rMLbE6 := {c['rM_lb_e6']}, impLbE2 := {c['improvement_lb_e2']}"
        )
        assert expected in lean_text
    for c in data["crossing_certificates"]:
        expected = (
            f"twoJ := {c['two_j']}, betaLoE6 := {c['beta_star_lo_e6']}, "
            f"betaHiE6 := {c['beta_star_hi_e6']}, riccatiUb := {c['riccati_ub_int']}, "
            f"gpLbE6 := {c['g_prime_lb_e6']}"
        )
        assert expected in lean_text


def test_latex_tables_match_json_exact() -> None:
    """Verify every numeric cell in Table 1 and Table 2 of paper/main.tex matches JSON."""
    data = json.loads((ROOT / "certificates" / "action_universality_certs.json").read_text(encoding="utf-8"))
    tex = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for c in data["comparison_certificates"]:
        sm = f"${c['sM_ub_e6']/1e6:.6f}$"
        sw = f"${c['sW_lb_e6']/1e6:.6f}$"
        assert sm in tex and sw in tex, f"Missing tension cell for id={c['id']}"
        if c["two_j"] >= 2:
            rw = f"${c['rW_ub_e6']/1e6:.6f}$"
            rm = f"${c['rM_lb_e6']/1e6:.6f}$"
            imp = f"${c['improvement_lb_e2']/100:.2f}\\times$"
            assert rw in tex and rm in tex and imp in tex, f"Missing ratio cell for id={c['id']}"
    for c in data["crossing_certificates"]:
        br = f"$[{c['beta_star_lo_e6']/1e6:.6f},\\, {c['beta_star_hi_e6']/1e6:.6f}]$"
        gp = f"${c['g_prime_lb_e6']/1e6:.6f}$"
        bx = f"${c['left_subintervals']} + {c['right_subintervals']}$"
        assert br in tex and gp in tex and bx in tex, f"Missing crossing cell for 2j={c['two_j']}"
