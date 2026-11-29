from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import mpmath as mp
from certify_gww import (
    certify_strong_bo,
    certify_weak_and_critical,
    certify_winding_split,
    iv_besseli_series,
    iv_besselj_series,
    iv_hi,
    iv_lo,
    iv_toeplitz_Z_and_deriv,
)


def test_series_match_reference_bessel() -> None:
    mp.mp.dps = 120
    s = mp.iv.mpf("2.4")
    for n in [0, 1, 3, 7]:
        iv_i = iv_besseli_series(n, s)
        ref_i = mp.besseli(n, mp.mpf("2.4"))
        assert iv_lo(iv_i) <= ref_i <= iv_hi(iv_i)
    for k in [3, 5, 9]:
        iv_j = iv_besselj_series(k, s)
        ref_j = mp.besselj(k, mp.mpf("2.4"))
        assert iv_lo(iv_j) <= ref_j <= iv_hi(iv_j)


def test_telescoping_jacobi_matches_su2_exact() -> None:
    # Exact SU(2) identity: Z_{SU(2)}(s) = I_1(2s) / s
    mp.mp.dps = 80
    s = mp.iv.mpf("1.5")
    res = certify_winding_split("test_su2", 2, Fraction(8, 3))
    assert res["PASS"] is True
    Z_su_exact = mp.besseli(1, mp.mpf("3.0")) / mp.mpf("1.5")
    f_su_exact = mp.log(Z_su_exact) / 4
    assert res["f_su_lo"] <= float(f_su_exact) <= res["f_su_hi"]


def test_borodin_okounkov_and_weak_mehta() -> None:
    c_bo = certify_strong_bo("test_bo", 4, Fraction(5, 2))
    assert c_bo["PASS"] is True
    assert c_bo["bo_gap_lo"] <= c_bo["gap_exact_lo"] <= c_bo["gap_exact_hi"] <= c_bo["bo_gap_hi"]
    c_wk = certify_weak_and_critical("test_wk", 4, Fraction(1, 1))
    assert c_wk["PASS"] is True
    assert c_wk["f_u_hi"] <= c_wk["f_mehta_hi"]


def test_saved_certificate_bundle() -> None:
    bundle = json.loads((ROOT / "certificates" / "gww_phase_certs.json").read_text(encoding="utf-8"))
    assert bundle["all_passed"] is True
    assert len(bundle["certificates"]) == 26
    assert all(c["PASS"] is True for c in bundle["certificates"])
