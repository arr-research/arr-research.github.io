"""Pytest suite for The Stabilizer and Hypergraph-State Chromatic Chasm."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for cand in (ROOT / "scripts", ROOT):
    if (cand / "verify_stabilizer_chromatic.py").exists():
        sys.path.insert(0, str(cand))
        break

import verify_stabilizer_chromatic as vsc  # noqa: E402


def test_zero_float_ast() -> None:
    vsc.audit_zero_float_ast(Path(vsc.__file__).resolve())


def test_theorem_1_quantum_rigidity_and_disjunctive_product() -> None:
    res = vsc.verify_theorem_1()
    assert res["rm22_edges"] == 12


def test_theorem_2_odd_prime_collapse_vs_cubic_qutrit_chasm() -> None:
    res = vsc.verify_theorem_2()
    assert res["odd_prime_quad_checked"] == {(3, 1): 3, (3, 2): 27, (5, 1): 5, (5, 2): 125}
    assert res["grm332_spec"] == {560: 1, 20: 924, -7: 560, -16: 630, -70: 72}
    assert res["grm332_alpha_ub"] == 225


def test_theorem_3_real_graph_state_n4_threshold() -> None:
    res = vsc.verify_theorem_3()
    assert res["rm24_spec"] == {435: 1, 51: 35, 3: 840, -29: 120, -45: 28}
    assert res["rm24_alpha"] == 36
    assert res["rm24_bent_alpha"] == 16
    assert res["rm24_rank2_sols"] == 16
    assert res["rm24_coset_colors"] == 32


def test_theorem_4_complex_flat_stabilizer_n3_threshold() -> None:
    res = vsc.verify_theorem_4()
    assert res["cf3_spec"] == {161: 1, 25: 21, 17: 7, 9: 7, 5: 168, 1: 168, -3: 56, -15: 28, -23: 56}
    assert res["cf3_alpha"] == 36
    assert res["cf3_dsatur_colors"] <= 27


def test_theorem_5_pure_sign_free_graph_state_contrast() -> None:
    res = vsc.verify_theorem_5()
    assert res[1]["chi"] == 1
    assert res[2]["chi"] == 1
    assert res[3]["chi"] == 2
    assert res[4]["chi"] == 2
    assert res[4]["edge_counts"] == {3: 4, 5: 6}
    assert res[5]["deg"] == 317
    assert res[5]["triangle"] is not None
