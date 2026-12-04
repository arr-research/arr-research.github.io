#!/usr/bin/env python3
"""Pytest verification suite for ARR-2026-55XADDGK3Q8TES2E v2 (zero-float exact discrete checks)."""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import verify_ouh_v2 as v


def test_ast_zero_float_clean() -> None:
    src_path = pathlib.Path(__file__).resolve().parents[1] / "src" / "verify_ouh_v2.py"
    res = v.ast_zero_float_audit(src_path)
    assert res["clean"] is True
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["banned_imports"] == 0


def test_multilength_loose_tower_tightness_grid() -> None:
    for d in (1, 2, 3, 4):
        for h in (0, 1, 2, 3):
            res = v.simulate_chained_multilength_tower(d, h)
            assert res["exact_tightness"] is True
            assert res["actual_rounds"] == d * (h + 1)
            assert res["final_witness_count"] == d * (h + 1)


def test_dot_operator_and_soup_finite_slice_collapses() -> None:
    res = v.certify_dot_operator_and_soup_collapses()
    assert len(res["dot_operator_regimes"]) == 2
    assert all(r["exact_oup_uniqueness"] for r in res["dot_operator_regimes"])
    assert len(res["soup_regimes"]) == 2
    assert all(r["exact_soup_uniqueness"] for r in res["soup_regimes"])


def test_guardedness_boundary_and_spike_adversary() -> None:
    g = v.certify_guardedness_1_vs_2_boundary()
    assert g["consistent_oracles_enumerated"] == 16
    assert g["single_query_unguarded_impossible"] is True
    assert g["two_adaptive_query_invariant_output"] is True
    assert g["two_adaptive_query_distinct_branches"] == ["0", "1"]
    sp = v.certify_spike_adversary_lower_bound()
    assert [s["max_queries"] for s in sp] == [3, 7, 15, 31]
