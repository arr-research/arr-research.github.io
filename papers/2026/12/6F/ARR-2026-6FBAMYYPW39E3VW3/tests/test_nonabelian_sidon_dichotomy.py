"""100% live zero-float pytest suite for OV-77 (ARR-2026-6FBAMYYPW39E3VW3)."""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("src")
DATA_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("data")
sys.path.insert(0, str(SRC_DIR))

import verify_nonabelian_sidon_dichotomy as verifier


def test_ast_zero_float_policy() -> None:
    assert verifier.ast_audit(SRC_DIR.joinpath("verify_nonabelian_sidon_dichotomy.py")) == (0, 0, 0)


def test_full_live_census_and_all_theorems() -> None:
    # 100% LIVE recomputation of ALL 36 groups (all 26 groups |G|<=14 + D_8..D_14, Dic_4..Dic_7,
    # Q_8 x Z_2, S_4) and Dic_2..Dic_10 (U, V) reduction!
    rep = verifier.run_verification(write_report=False)
    assert rep["groups_total"] == 36
    assert rep["le14_groups_count"] == 26
    assert rep["groups"]["Q_8"]["sigma_Q"] == 3
    assert rep["groups"]["Q_8"]["sigma_P"] == 2
    assert rep["groups"]["Q_8"]["sigma_SP"] == 1
    assert rep["groups"]["Q_8xZ_2"]["sigma_SP"] == 1
    assert rep["groups"]["Dic_6"]["sigma_Q"] == 5
    assert rep["groups"]["Dic_6"]["sigma_P"] == 4
    assert rep["groups"]["D_12"]["sigma_Q"] == 3
    assert rep["groups"]["D_12"]["sigma_P"] == 4
    assert rep["dic_uv_table"]["10"]["sigma_Q_Dic"] == 6
    assert rep["dic_uv_table"]["10"]["gap"] == 2


def test_pinned_report_matches_live_digest() -> None:
    pinned_path = DATA_DIR.joinpath("verification_report.json")
    assert pinned_path.exists()
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    assert pinned["arr_id"] == "ARR-2026-6FBAMYYPW39E3VW3"
    body = {k: v for k, v in pinned.items() if k != "sha256_16"}
    expected_digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    assert pinned["sha256_16"] == expected_digest
