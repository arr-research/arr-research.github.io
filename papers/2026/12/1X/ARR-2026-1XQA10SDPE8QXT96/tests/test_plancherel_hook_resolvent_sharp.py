"""Pytest suite for OV-55 (ARR-2026-1XQA10SDPE8QXT96) pure-Q verifier."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

import verify_plancherel_hook_resolvent_sharp as mod


def test_ast_hygiene_and_m1():
    script_path = SRC_DIR.joinpath("verify_plancherel_hook_resolvent_sharp.py")
    assert mod.audit_script_ast(script_path) == (0, 0, 0)
    res = mod.verify_module_m1()
    assert res["total_partitions_enumerated"] == 271


def test_module_m2_half_integer_family_and_extinction():
    res = mod.verify_module_m2()
    assert res["catalan_free_term_checks"] == 120
    assert res["bufetov_telescoping_checks"] == 10


def test_module_m3_recurrences_and_delta_series():
    res = mod.verify_module_m3()
    assert res["zeilberger_grid_checks"] == 164
    assert res["delta_series_coeffs"] == [
        "1",
        "17/128",
        "159/32768",
        "-13831/4194304",
        "-3314981/2147483648",
    ]


def test_module_m4_beta_plancherel_and_durfee():
    res = mod.verify_module_m4()
    assert res["durfee_partitions_checked"] == 271
    assert res["strict_monotonicity_pairs"] == 70
