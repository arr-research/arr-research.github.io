from __future__ import annotations

import json
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

import verify_set_coloring_erdos_gyarfas_sharp_complete as mod


def test_ast_audit() -> None:
    assert mod.self_ast_audit() == (0, 0, 0)


def test_verifier_end_to_end() -> None:
    mod.main()
    rpt_path = Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    data = json.loads(rpt_path.read_text(encoding="utf-8"))
    assert data["overall"] == "ALL PASS"
    assert data["arr_id"] == "ARR-2026-7XGSB2R0M69XZARR"
    assert data["ast_audit"] == [0, 0, 0]
    assert data["check1_exhaustive_hull_and_moon_moser"]["graphs_audited"] == 33860
    assert data["check2_turan_threshold_gt_p_minus_1"]["pairs_verified"] == 676
    assert len(data["check3_finite_field_linear_period_attainment"]["constructions"]) == 6
    assert data["check4_5_divisor_exact_moon_moser"]["divisor_pairs_exact"] == 103


def test_finite_field_and_gap() -> None:
    assert mod.verify_finite_field_coloring_prime(2, 3, True) == (8, 4, 8)
    assert mod.verify_finite_field_coloring_prime(3, 2, True) == (9, 3, 9)
    assert mod.verify_gf4_k2() == (16, 4, 16)


def test_turan_complement_edges() -> None:
    assert mod.turan_complement_edges(6, 2) == 6
    assert mod.turan_complement_edges(9, 3) == 9
    assert mod.turan_complement_edges(10, 3) == 12
