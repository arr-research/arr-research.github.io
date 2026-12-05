#!/usr/bin/env python3
"""Zero-float pytest suite for ARR-2026-5HG8P9BAQ78C5AB2 v2."""

from __future__ import annotations

import pathlib
import sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_aqft_petz_v2 as v  # noqa: E402


def test_ast_zero_float_clean() -> None:
    here = pathlib.Path(__file__).resolve()
    verifier = ROOT / "scripts" / "verify_aqft_petz_v2.py"
    res = v.ast_audit_zero_float([verifier, here])
    assert res["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert res["violations"] == 0


def test_suite_a_ac_duality_and_takesaki_obstruction() -> None:
    a = v.run_suite_a()
    assert a["duality_max_error"] == "0"
    assert a["schrodinger_state_preservation_error"] == "0"
    assert a["takesaki_unital_ce_X_01"] == "4/5"
    assert a["takesaki_failure_defect_abs"] == "1/5"
    assert a["omega_pairing_gap_exact"] == "9/520"
    assert a["takesaki_pythagorean_ce_defect_max"] == "0"
    assert a["takesaki_pythagorean_omega_gap_offdiag"] == "0"
    assert a["takesaki_pythagorean_omega_gap_diag"] == "-576/8125"
    assert a["takesaki_tracial_mixed_I4_gap"] == "-3/20"
    assert a["takesaki_pure_rank1_C_omega_gap_max_64pairs"] == "0"


def test_suite_b_witm8_unrot_fails_vs_twirled_succeeds() -> None:
    b = v.run_suite_b()
    assert b["trace_witM8"] == "159699"
    assert Fraction(b["unrot_minus_CMI_lower_bound"]) > Fraction(0, 1)
    assert Fraction(b["twirled_minus_CMI_upper_bound"]) < Fraction(0, 1)


def test_suite_c_d_e_markov_decay_and_redteam() -> None:
    a = v.run_suite_a()
    b = v.run_suite_b()
    c = v.run_suite_c()
    d = v.run_suite_d()
    e = v.run_suite_e(a, b)
    assert c["cq_markov_factorization_defect"] == "0"
    assert c["cq_markov_CMI_contains_zero"] is True
    assert c["bhattacharyya_cs_deficit"] == "275"
    assert Fraction(c["caves_jensen_kl_minus_neg_ln_Fsq_lower"]) > Fraction(0, 1)
    assert Fraction(c["caves_jensen_noncomm_2x2_margin_lower"]) > Fraction(0, 1)
    assert Fraction(c["caves_jensen_tightness_ratio_delta_1_64_lower"]) > Fraction(99, 100)
    assert d["c_FR_verified"] == "1"
    for row in d["distance_sweep"]:
        assert Fraction(row["E_rec_mid"]) <= Fraction(row["I_split_mid"]) <= Fraction(row["exp_envelope"])
    assert e["mutations_detected"] == 24
    assert e["mutations_total"] == 24
