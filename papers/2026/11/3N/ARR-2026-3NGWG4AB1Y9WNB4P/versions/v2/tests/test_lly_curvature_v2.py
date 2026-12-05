"""Pytest suite for ARR-2026-3NGWG4AB1Y9WNB4P v2 (zero-float exact-Q)."""

from __future__ import annotations

import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_lly_curvature_v2 as v


def test_ast_zero_float() -> None:
    audit = v.ast_audit_self(pathlib.Path(v.__file__))
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_kantorovich_strong_duality_joins() -> None:
    res = v.verify_kantorovich_strong_duality_joins()
    assert res["verified_join_instances"] == 72
    assert res["strong_duality_exact"] is True


def test_hypercubes_bonnet_myers() -> None:
    res = v.verify_hypercubes_and_bonnet_myers()
    assert len(res["hypercubes"]) == 7
    assert res["bonnet_myers_sharp_on_all_Qd"] is True


def test_girth5_obstruction() -> None:
    res = v.verify_girth5_obstruction_and_hall()
    assert res["petersen_witness_upper_bound"] == "0"
    assert res["girth5_grid_checked"] == 38 * 38
