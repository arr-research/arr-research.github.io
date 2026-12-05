"""Pytest suite for ARR-2026-5YWN4YZAA09TS9RM v2 (zero-float exact-Q)."""

from __future__ import annotations

import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_state_sum_v2 as v


def test_ast_zero_float() -> None:
    audit = v.ast_audit_self(pathlib.Path(v.__file__))
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_paths_and_cycles_potts() -> None:
    res = v.verify_paths_and_cycles_potts()
    assert res["matrix_path_cycle_checks"] == 4 * 5 * 6


def test_rooted_trees_dp() -> None:
    res = v.verify_rooted_trees_dp()
    assert res["trees_verified"] == 6


def test_ladders_and_grids() -> None:
    res = v.verify_2xn_ladder_and_square_grids()
    assert res["grid_3x3_bruteforce_match"] is True
    assert len(res["ladder_2x5_samples"]) == 3
