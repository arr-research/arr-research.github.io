"""Fast zero-float pytest suite for OV-76 (ARR-2026-442MK6HWZA8EFS4G)."""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("src")
DATA_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("data")
sys.path.insert(0, str(SRC_DIR))

import verify_olson_eggleton_erdos as verifier


def test_ast_zero_float_policy() -> None:
    assert verifier.ast_audit(SRC_DIR.joinpath("verify_olson_eggleton_erdos.py")) == (0, 0, 0)


def test_live_all_44_abelian_groups_order_le_28_and_theorems() -> None:
    # Live exact verification of all 44 nontrivial abelian groups |G| <= 28,
    # pairwise non-isomorphism spectra, Theorem 1 (d=2..10), Theorem 2 (q=2..28 + Vandermonde),
    # and Theorem 3 (Z_3^3 -> Z_3^4 lifting) in ~2 seconds!
    rep = verifier.run_verification(max_order=28, write_report=False)
    assert rep["groups_checked"] == 44
    assert rep["beating_zq2_parameters"] == [3, 5]
    assert rep["vandermonde_determinant_checks"] == 28
    assert rep["groups"]["Z_9"]["olson_constant"] == 5
    assert rep["groups"]["Z_3xZ_3"]["olson_constant"] == 4
    assert rep["groups"]["Z_25"]["olson_constant"] == 8
    assert rep["groups"]["Z_5xZ_5"]["olson_constant"] == 7
    assert rep["groups"]["Z_3xZ_3xZ_3"]["olson_constant"] == 7
    assert rep["groups"]["Z_2xZ_2xZ_4"]["olson_constant"] == 6


def test_pinned_order_le_36_report_and_digest() -> None:
    pinned_path = DATA_DIR.joinpath("verification_report.json")
    assert pinned_path.exists()
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    assert pinned["arr_id"] == "ARR-2026-442MK6HWZA8EFS4G"
    assert pinned["ast_audit"] == [0, 0, 0]
    assert pinned["groups_checked"] == 61
    assert pinned["beating_zq2_parameters"] == [3, 5]
    assert pinned["groups"]["Z_34"]["olson_constant"] == 9
    assert pinned["groups"]["Z_2xZ_4xZ_4"]["olson_constant"] == 8
    assert pinned["groups"]["Z_2xZ_2xZ_2xZ_2xZ_2"]["olson_constant"] == 6
    body = {k: v for k, v in pinned.items() if k != "sha256_16"}
    expected_digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    assert pinned["sha256_16"] == expected_digest
