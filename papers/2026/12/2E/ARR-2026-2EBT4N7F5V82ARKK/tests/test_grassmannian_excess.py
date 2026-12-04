from __future__ import annotations

import json
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_grassmannian_excess as mod  # noqa: E402


def test_ast_audit_strict_zero_float() -> None:
    assert mod.ast_audit(Path(mod.__file__).resolve()) == (0, 0, 0)


def test_all_ds_existence_and_quartic_discriminants() -> None:
    rep = mod.run_all_checks(write_report=False)
    assert rep["overall"] == "ALL_PASS"
    assert rep["q3_discriminants_s2_to_s10"]["6"] == -124
    assert rep["q3_discriminants_s2_to_s10"]["7"] == 388
    assert rep["window_4_3"] == [0, 5, 8, 9, 8, 5, 0]
    assert rep["window_5_2"] == [0, 1, 0]


def test_pinned_report_matches_all_d_ge_6_linear_law() -> None:
    rep_path = Path(__file__).resolve().parents[1] / "data" / "verification_report.json"
    saved = json.loads(rep_path.read_text(encoding="utf-8"))
    assert saved["minimal_seeds"]["3"]["n"] == 96
    assert saved["minimal_seeds"]["4"]["n"] == 20
    assert saved["minimal_seeds"]["5"]["n"] == 10
    assert saved["minimal_seeds"]["6"]["n"] == 10
    assert saved["minimal_seeds"]["7"]["n"] == 11
    assert saved["minimal_seeds"]["8"]["n"] == 12
