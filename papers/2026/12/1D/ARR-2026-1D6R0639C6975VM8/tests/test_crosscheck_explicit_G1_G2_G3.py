from __future__ import annotations

import json
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import crosscheck_explicit_G1_G2_G3 as cc  # noqa: E402


def test_fast_explicit_G1_G2_crosscheck() -> None:
    """Fast (~2s) independent explicit-graph exact verification over all 2^19-1 and 2^34-1 subgraphs."""
    rep = cc.run_fast_G1_G2_crosscheck()
    assert rep["ast_audit"] == [0, 0, 0]
    assert rep["G1"]["hall_ratio"] == "15/4"
    assert rep["G2"]["hall_ratio"] == "11/3"
    assert rep["G1"]["max_2v_minus_7a"] == 2
    assert rep["G2"]["max_2v_minus_7a"] == 2
    assert rep["G1"]["max_alpha"] == 6
    assert rep["G2"]["max_alpha"] == 12


def test_pinned_G3_crosscheck_report_consistency() -> None:
    rep_path = Path(__file__).resolve().parents[1] / "data" / "crosscheck_G1_G2_G3.json"
    saved = json.loads(rep_path.read_text(encoding="utf-8"))
    assert saved["overall"] == "ALL_PASS"
    assert saved["G3"]["vertices"] == 49 and saved["G3"]["edges"] == 141
    assert saved["G3"]["hall_ratio"] == "11/3"
    assert saved["G3"]["max_2v_minus_7a"] == 2
    assert saved["G3"]["max_alpha"] == 18
    assert saved["G3"]["vmax_by_alpha"]["6"] == 22
    assert saved["G3"]["vmax_by_alpha"]["8"] == 29
    assert saved["G3"]["vmax_by_alpha"]["10"] == 36
