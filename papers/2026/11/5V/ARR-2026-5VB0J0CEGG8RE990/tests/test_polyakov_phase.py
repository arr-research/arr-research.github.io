"""Automated pytest suite for Paper YM-5 (ARR-2026-5VB0J0CEGG8RE990)."""

from fractions import Fraction
from pathlib import Path
import sys
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import certify_polyakov_phase as cpp


def test_bessel_series_matches_mpmath():
    x = cpp.iv_frac(Fraction(2, 1))
    i1 = cpp.iv_besseli_series(1, x)
    i2 = cpp.iv_besseli_series(2, x)
    ref1 = mp.besseli(1, 2)
    ref2 = mp.besseli(2, 2)
    assert cpp.iv_lo(i1) <= ref1 <= cpp.iv_hi(i1)
    assert cpp.iv_lo(i2) <= ref2 <= cpp.iv_hi(i2)


def test_riccati_analytic_bounds_sound():
    # Verify our closed-form uniform-in-Nt analytic bounds against direct Bessel sums at gamma = 1000
    g = mp.iv.mpf(1000)
    P0_hi, B0_lo, c_quad_hi = cpp.iv_riccati_analytic_bounds(g)
    i1 = mp.besseli(1, 1000)
    a0 = mp.besseli(0, 1000) / i1
    s0 = sum(mp.besseli(k, 1000) / i1 for k in range(1, 200))
    s2 = sum((k ** 2) * mp.besseli(k, 1000) / i1 for k in range(1, 200))
    s4 = sum((k ** 2) * (k ** 2 - 1) * mp.besseli(k, 1000) / i1 for k in range(1, 200))
    assert a0 + 2 * s0 <= cpp.iv_hi(P0_hi)
    assert cpp.iv_lo(B0_lo) <= s2
    assert (s4 / (3 * s2)) <= cpp.iv_hi(c_quad_hi)


def test_all_22_phase_transition_certificates():
    out = ROOT / "certificates" / "polyakov_phase_certs.json"
    res = cpp.run_all_certificates(out)
    assert res["all_passed"] is True
    assert len(res["confinement_certificates"]) == 14
    assert len(res["deconfinement_certificates"]) == 8
    for c in res["confinement_certificates"]:
        assert c["PASS"] is True
        assert c["dobrushin_hi"] < 1.0
        assert c["sigma_T_lo"] > 0.0
    for c in res["deconfinement_certificates"]:
        assert c["PASS"] is True
        assert c["lro_sign_lo"] > 0.0
        assert c["lro_polyakov_lo"] > 0.0


def test_4d_su2_phase_transition_bracketing():
    out = ROOT / "certificates" / "polyakov_phase_certs.json"
    res = cpp.run_all_certificates(out)
    confs = {(c["d"], c["N"], c["N_tau"]): c for c in res["confinement_certificates"]}
    deconfs = {(c["d"], c["N"], c["N_tau"]): c for c in res["deconfinement_certificates"]}
    for Nt in [1, 2, 4]:
        assert confs[(4, 2, Nt)]["beta_float"] < deconfs[(4, 2, Nt)]["beta_t"]
        assert confs[(4, 2, Nt)]["sigma_T_lo"] > 0.0
        assert deconfs[(4, 2, Nt)]["lro_polyakov_lo"] > 0.0
