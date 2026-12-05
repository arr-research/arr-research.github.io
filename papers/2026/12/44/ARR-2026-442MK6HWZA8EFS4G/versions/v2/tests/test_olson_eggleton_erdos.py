"""Live zero-float pytest suite for ARR-2026-442MK6HWZA8EFS4G (v2)."""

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
    assert verifier.ast_audit(pathlib.Path(__file__)) == (0, 0, 0)


def test_theorem1_half_square_d2_to_12() -> None:
    res = verifier.verify_theorem1_cyclic_and_split_family()
    assert len(res) == 11
    for d in range(2, 13):
        assert res[str(d)]["sigma_star"] == (d * d) // 2 + 1


def test_davenport_families_witnesses() -> None:
    dav = verifier.verify_davenport_families_witnesses()
    assert dav["Z3_3_size"] == 6 and dav["Z3_3_sigma_star"] == 26
    assert dav["Z3_4_size"] == 8 and dav["Z3_4_sigma_star"] == 80
    assert dav["Wk_Z2r_x_Z2k"]["k=1"]["size"] == 1
    assert dav["Wk_Z2r_x_Z2k"]["k=2"]["size"] == 5
    assert dav["Wk_Z2r_x_Z2k"]["k=3"]["size"] == 13


def test_live_all_61_abelian_groups_order_le_36_and_matches_pinned_report() -> None:
    """Live exact verification across ALL 61 nontrivial abelian groups 2 <= |G| <= 36,
    all single-coset Z_{q^2} moduli 2 <= q <= 36 (with exhaustive B_0 check for q <= 12
    and exact actual |Sigma*(A)| for every q <= 36), Subocz cyclic maximality, and
    1:1 equality against the pinned data/verification_report.json."""
    live = verifier.run_verification(max_order=36, write_report=False)
    assert live["groups_checked"] == 61
    assert live["subocz_cyclic_maximality_verified"] is True
    assert live["beating_zq2_parameters"] == [3, 5]
    assert live["groups"]["Z_9"]["olson_constant"] == 5
    assert live["groups"]["Z_3xZ_3"]["olson_constant"] == 4
    assert live["groups"]["Z_25"]["olson_constant"] == 8
    assert live["groups"]["Z_5xZ_5"]["olson_constant"] == 7
    assert live["groups"]["Z_3xZ_3xZ_3"]["olson_constant"] == 7
    assert live["groups"]["Z_2xZ_2xZ_4"]["olson_constant"] == 6
    assert live["groups"]["Z_2xZ_4xZ_4"]["olson_constant"] == 8
    assert live["groups"]["Z_2xZ_2xZ_2xZ_2xZ_2"]["olson_constant"] == 6
    assert live["groups"]["Z_34"]["olson_constant"] == 9
    assert live["zq2_anomaly_check"]["3"]["actual_witness_sigma_star"] == 8
    assert live["zq2_anomaly_check"]["5"]["actual_witness_sigma_star"] == 24
    assert live["zq2_anomaly_check"]["4"]["sigma_star_lower_bound"] == 13
    assert live["zq2_anomaly_check"]["4"]["actual_witness_sigma_star"] == 15
    assert live["zq2_anomaly_check"]["6"]["sigma_star_lower_bound"] == 33
    assert live["zq2_anomaly_check"]["6"]["actual_witness_sigma_star"] == 35
    assert live["zq2_anomaly_check"]["8"]["sigma_star_lower_bound"] == 61
    assert live["zq2_anomaly_check"]["8"]["actual_witness_sigma_star"] == 63
    assert live["exhaustive_q_le_12_b0_checked"] == 277

    pinned_path = DATA_DIR.joinpath("verification_report.json")
    assert pinned_path.exists()
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    assert pinned["arr_id"] == "ARR-2026-442MK6HWZA8EFS4G"
    assert pinned["ast_audit"] == [0, 0, 0]
    assert pinned == live

    body = {k: v for k, v in pinned.items() if k != "sha256_16"}
    expected_digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    assert pinned["sha256_16"] == expected_digest
