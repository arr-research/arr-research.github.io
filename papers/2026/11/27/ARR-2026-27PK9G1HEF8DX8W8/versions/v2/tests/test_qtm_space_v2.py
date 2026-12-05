"""Pytest suite for ARR-2026-27PK9G1HEF8DX8W8 v2 (zero-float exact-Q)."""

from __future__ import annotations

import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_qtm_space_v2 as v


def test_ast_zero_float() -> None:
    audit = v.ast_audit_self(pathlib.Path(v.__file__))
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_zk_fooling_sets() -> None:
    res = v.verify_zk_word_problem_and_fooling_sets()
    classes = [r["classes"] for r in res["zk_fooling_sets"]]
    assert classes == [25, 64, 81]


def test_binary_counter_amortized() -> None:
    res = v.verify_binary_counter_amortized()
    assert res["max_N"] == 2048
    assert res["checkpoints"][-1]["total_flips"] == 4095


def test_l1_gap_and_towers() -> None:
    res = v.verify_l1_acceptance_gap_and_towers()
    assert res["l1_uv"] == "3/4"
    assert res["acceptance_gap"] == "3/8"
