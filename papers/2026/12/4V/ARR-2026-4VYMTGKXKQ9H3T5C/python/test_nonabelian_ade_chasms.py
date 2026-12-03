"""Pytest suite for Layer 2 zero-float exact symbolic verification."""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
VERIFIER_DIR = HERE if (HERE / "verify_nonabelian_ade_chasms.py").exists() else (ROOT / "scripts")
sys.path.insert(0, str(VERIFIER_DIR))

import verify_nonabelian_ade_chasms as v  # noqa: E402


def test_zero_float_ast_clean() -> None:
    report = v.audit_zero_float_ast(VERIFIER_DIR / "verify_nonabelian_ade_chasms.py")
    assert report["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert report["violations"] == 0


def test_theorem_3_1_and_3_2() -> None:
    r1 = v.verify_theorem_3_1_su2_axis_moment_dichotomy()
    assert r1["two_axis_det_zero"] is True
    r2 = v.verify_theorem_3_2_nonabelian_transference()
    assert r2["s3_order"] == 6
    assert r2["s3_intertwining_verified"] is True
    assert r2["projective_phase_cancellation"] is True


def test_theorem_4_1_ade_chasms() -> None:
    res = v.verify_theorem_4_1_ade_su2_chasms()
    assert res["E6_2T_A4"]["order"] == 12
    assert res["E7_2O_S4"]["order"] == 24
    assert res["E8_2I_A5"]["order"] == 60
    assert res["E7_2O_S4"]["cay_be"] == "-1"
    assert res["E8_2I_A5"]["cay_be"] == "-1"


def test_theorem_5_1_and_5_2() -> None:
    res = v.verify_theorem_5_1_and_5_2_knn_and_k3()
    assert res["knn_cyclic_shifts_verified"] == [2, 3, 4]
    assert res["k3_ordered_det_num_terms"] == 15
    assert res["k3_ordered_det_min_coeff"] == 243
