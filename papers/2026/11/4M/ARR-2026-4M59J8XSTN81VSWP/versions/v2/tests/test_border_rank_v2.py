from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_border_rank_v2 as v


def test_ast_zero_float() -> None:
    res = v.ast_audit_self(ROOT / "src" / "verify_border_rank_v2.py")
    assert res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_strassen_and_exponent() -> None:
    res = v.verify_strassen_2x2_and_exponent()
    assert res["tensor_2x2x2_entries_verified"] == 64
    assert res["exponent_bound_7_100_lt_2_281"] is True


def test_freivalds_and_trilinear() -> None:
    f_res = v.verify_freivalds_binary_cube_detection()
    assert f_res["min_detection_half_exact"] is True
    assert len(f_res["dimensions_checked"]) == 5
    t_res = v.verify_trilinear_trace_identity()
    assert len(t_res["trilinear_checks"]) == 4


def test_bini_border_rank_separation() -> None:
    res = v.verify_bini_border_rank_separation()
    assert res["border_rank_ub"] == 2
    assert res["exact_rank_lb"] == 3
    assert res["bini_determinant_grid_checked"] == 121
