"""Pytest regression suite for ARR-2026-297ZKYBZJ79WXA18 v2 exact-Q verifier."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_certified_opt_v2 as v2  # noqa: E402


def test_zero_float_ast_clean():
    audit = v2.audit_zero_float_ast(ROOT.joinpath("scripts").joinpath("verify_certified_opt_v2.py"))
    assert audit["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert audit["violation_count"] == 0


def test_full_verification_certificate_and_determinism():
    cert1 = v2.run_all_suites()
    cert2 = v2.run_all_suites()
    assert cert1["master_sha256"] == cert2["master_sha256"]
    assert cert1["suite_f_redteam"]["total_attacks"] == 74
    assert cert1["suite_f_redteam"]["rejected_attacks"] == 74
    assert cert1["suite_f_redteam"]["breaches"] == 0
    assert len(cert1["suite_b_exhaustive_circuits"]) == 8
    assert cert1["suite_d_monotone_lcp"]["nonsymmetric_monotone_lcp"]["is_symmetric"] is False
    assert cert1["suite_e_multivalue_mpg"]["mpg_large_multivalue_V128"]["num_strata"] == 4
