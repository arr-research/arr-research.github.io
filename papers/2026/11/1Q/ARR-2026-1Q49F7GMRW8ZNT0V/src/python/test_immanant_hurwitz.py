"""Pytest unit tests covering Theorems 1-4 and Conjectures A-B."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import pytest
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

import verify_immanant_hurwitz as vih


def test_theorem1_universal_half_plane_and_sharpness():
    res = vih.verify_theorem1()
    assert res["schur_identity"] == "verified"
    assert res["jacobi_identity_n2_n4"] == "verified"
    assert res["sharpness_limit_Bkk_Rkk"] == "3/4"
    assert res["kantorovich_numerator"] == "verified"
    assert res["random_min_excess_over_3n4_minus_1"] > 0.0
    for n_val, err in res["saturation_errors_at_y1e-4"].items():
        assert err < 1e-2, f"Saturation check failed at n={n_val}: err={err}"


def test_theorem2_small_n_separation_and_quartet():
    res = vih.verify_theorem2()
    assert res["n3_boundary_sos"] == "verified"
    assert res["n3_G0_G2_G4_G6_decomposition"] == "verified"
    assert res["n3_G2_circle_identity"] == "verified"
    assert res["n3_imm21_boundary_nonvanishing"] == "verified"
    assert res["n4_per4_and_imm22_invariants"] == "verified"
    assert res["n4_Delta3_formulas"] == "verified"


def test_theorem3_rank1_lam1_le4_laguerre_b2_hooks():
    res = vih.verify_theorem3()
    assert res["master_formula_n3_n5"] == "verified"
    assert res["lam1_le_4_D2_min_coeff"] >= 1
    assert res["lam1_le_4_D3_min_coeff"] >= 1
    assert res["lam1_eq_3_D2_min_coeff"] >= 1
    assert res["laguerre_rectangles_w1_4_k1_4"] == "verified"
    assert set(res["rouche_K_certified"]) == {7, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 25}
    assert set(res["rouche_M_certified"]) == set(range(9, 21))


def test_theorem4_catalan_destabilization_and_negative_certs():
    res = vih.verify_theorem4()
    assert res["two_row_gen_fn_k1_4"] == "verified"
    cat = res["catalan_minors_k1_7"]
    for k in range(1, 5):
        assert cat[k]["all_pos_P"] is True
    for k in range(5, 8):
        assert cat[k]["all_pos_P"] is False
        assert cat[k]["Delta_4_R"] < 0
    assert res["Delta3_true_verified"] is True
    assert res["Delta4_true_verified"] is True
    assert all(c > 0 for c in res["g7_shifted_at_5_coeffs"])

    certs = res["negative_integer_certs"]
    assert certs["2^15_1_1_on_J2^16"]["deg_Q"] == 31
    assert int(certs["2^15_1_1_on_J2^16"]["last_minor_exact"]) < 0
    assert certs["2^15_1_1_on_J2^16"]["max_root_real_part"] > 0.0
    assert certs["3_3_3_on_J3^3"]["deg_Q"] == 9
    assert int(certs["3_3_3_on_J3^3"]["last_minor_exact"]) < 0
    assert certs["4_4_on_J4^2"]["deg_Q"] == 8
    assert int(certs["4_4_on_J4^2"]["last_minor_exact"]) < 0


def test_conjectures_a_and_b():
    res = vih.verify_conjectures()
    assert res["conjA_min_re_31_over_21"] > 0.0
    assert res["conjA_min_re_22_over_21"] > 0.0
    assert res["conjA_counterexample_b3_b2_4_over_31_at_0.5i"] < 0.0
    assert res["conjA_counterexample_b3_b2_4_over_22_at_0.01i"] < 0.0
    assert res["conjB_ulc_inequalities_checked_n1_9"] > 0


def test_explicit_2_15_1_1_crossing_from_k15_to_k16():
    """Verify (2^{14}, 1, 1) on J_2^{15} is strictly Hurwitz stable while (2^{15}, 1, 1) destabilizes."""
    x = sp.Symbol("x")
    for k_val, expect_stable in [(15, True), (16, False)]:
        P = 0
        for m in range(1, k_val + 1):
            c_t = math.comb(2 * m, m - 1) - (math.comb(2 * m, m - 2) if m >= 2 else 0)
            P += math.comb(k_val, m) * (2 ** (k_val - m)) * c_t * (x * (x + 2)) ** m
        cs = sp.Poly(sp.expand(P), x).all_coeffs()
        while cs and cs[-1] == 0:
            cs.pop()
        minors = vih.hurwitz_minors_exact(cs)
        assert all(m > 0 for m in minors) is expect_stable
