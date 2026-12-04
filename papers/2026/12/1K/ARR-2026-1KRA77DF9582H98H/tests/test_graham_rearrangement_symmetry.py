"""Fast zero-float pytest suite for OV-75 (ARR-2026-1KRA77DF9582H98H)."""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("src")
DATA_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("data")
sys.path.insert(0, str(SRC_DIR))

import verify_graham_rearrangement_symmetry as verifier


def test_ast_zero_float_policy() -> None:
    assert verifier.ast_audit(SRC_DIR.joinpath("verify_graham_rearrangement_symmetry.py")) == (0, 0, 0)


def test_live_all_groups_order_le_12_and_exact_le_8_symmetries() -> None:
    # Live run covers all 23 nontrivial groups |G| <= 12 (13,583 subsets) + exact
    # multiplicities on all 13 groups |G| <= 8 + Q_8 rigidity in < 3.5 seconds!
    rep = verifier.run_verification(max_order=12, write_report=False)
    assert rep["groups_checked"] == 23
    assert rep["total_subsets_certified"] == 13583
    assert rep["q8_rigidity"] == {
        "v6_count": 48,
        "v7_count": 48,
        "pos6": [(2, 6), (3, 6)],
        "pos7": [(3, 6, 7), (4, 3, 7)],
    }
    assert rep["order_le_8_checks"]["strong_zero_by_group"]["S_3"] == 5
    assert rep["order_le_8_checks"]["strong_zero_by_group"]["D_4"] == 5
    assert rep["order_le_8_checks"]["strong_zero_by_group"]["Q_8"] == 5


def test_pinned_order_le_14_report_and_digest() -> None:
    pinned_path = DATA_DIR.joinpath("verification_report.json")
    assert pinned_path.exists()
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    assert pinned["arr_id"] == "ARR-2026-1KRA77DF9582H98H"
    assert pinned["ast_audit"] == [0, 0, 0]
    assert pinned["groups_checked"] == 26
    assert pinned["total_subsets_certified"] == 34060
    body = {k: v for k, v in pinned.items() if k != "sha256_16"}
    expected_digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    assert pinned["sha256_16"] == expected_digest
