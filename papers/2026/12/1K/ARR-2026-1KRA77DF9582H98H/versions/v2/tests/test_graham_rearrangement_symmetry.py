"""Live zero-float pytest suite for ARR-2026-1KRA77DF9582H98H (v2).

Recomputes all group-axiom checks, pairwise non-isomorphism across all 26 groups of
order <= 14, exact |G| <= 8 multiplicities and Q_8 free Aut(Q_8)-orbit rigidity,
and the complete 34,060-subset |G| <= 14 Graham certification live on every test run.
"""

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


def test_all_26_groups_axioms_and_pairwise_non_isomorphism() -> None:
    groups = verifier.all_groups_order_2_to_14()
    assert len(groups) == 26
    fps = verifier.verify_pairwise_non_isomorphic(groups)
    assert len(fps) == 26
    # Verify exact distinct fingerprints for same-order groups (4, 6, 8, 9, 10, 12, 14)
    assert fps["Z_4"] != fps["V_4"]
    assert fps["Z_6"] != fps["S_3"]
    assert len({tuple(str(x) for x in fps[g]) for g in ("Z_8", "Z_4xZ_2", "Z_2^3", "D_4", "Q_8")}) == 5
    assert fps["Z_9"] != fps["Z_3^2"]
    assert fps["Z_10"] != fps["D_5"]
    assert len({tuple(str(x) for x in fps[g]) for g in ("Z_12", "Z_6xZ_2", "A_4", "D_6", "Dic_3")}) == 5
    assert fps["Z_14"] != fps["D_7"]
    # Explicit sanity check on exact bijection isomorphism tester
    assert verifier.are_groups_isomorphic(verifier.make_cyclic(6), verifier.make_cyclic(6))
    assert not verifier.are_groups_isomorphic(verifier.make_dihedral(4), verifier.make_q8())
    assert not verifier.are_groups_isomorphic(verifier.make_dihedral(6), verifier.make_dic3())
    assert not verifier.are_groups_isomorphic(verifier.make_a4(), verifier.make_dic3())


def test_q8_rigidity_and_free_aut_orbit_decomposition_live() -> None:
    q8 = verifier.make_q8()
    rep = verifier.verify_q8_rigidity_exact(q8)
    assert rep == {
        "aut_q8_order": 24,
        "v6_count": 48,
        "v7_count": 48,
        "v6_aut_orbit_sizes": [24, 24],
        "v7_aut_orbit_sizes": [24, 24],
        "pos6": [(2, 6), (3, 6)],
        "pos7": [(3, 6, 7), (4, 3, 7)],
    }


def test_live_full_order_le_14_census_and_exact_le_8_symmetries() -> None:
    # Recomputes ALL 26 groups (|G| <= 14, 34,060 subsets) and all 793 exact |G| <= 8
    # multiplicity / symmetry checks live (not merely hashing a saved JSON file).
    live = verifier.run_verification(max_order=14, write_report=False)
    assert live["groups_checked"] == 26
    assert live["pairwise_non_isomorphic_all_26"] is True
    assert live["total_subsets_certified"] == 34060
    checks = live["order_le_8_checks"]
    assert checks["cyclic_divisibility_checks"] == 793
    assert checks["even_symmetric_parity_checks"] == 148
    assert checks["dihedral_2k_checks"] == 195
    assert checks["s3_conjugate_involution_sharpness_verified"] is True
    assert checks["abelianization_obstruction_checks"] == 651
    assert checks["abelian_vstr_zero_sum_bicond_checks"] == 508
    assert checks["size3_exact_formula_checks"] == 221
    assert checks["prefix_v3_exact_by_group"] == {"S_3": 54, "Z_8": 180, "D_4": 200, "Q_8": 180}
    assert checks["strong_zero_by_group"] == {
        "Z_2": 0, "Z_3": 1, "Z_4": 1, "V_4": 1, "Z_5": 3, "Z_6": 5, "S_3": 5,
        "Z_7": 9, "Z_8": 15, "Z_4xZ_2": 15, "Z_2^3": 15, "D_4": 5, "Q_8": 5,
    }

    # Verify live recomputation matches the pinned report byte-for-byte in canonical JSON & digest
    pinned_path = DATA_DIR.joinpath("verification_report.json")
    assert pinned_path.exists()
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    live_normalized = json.loads(json.dumps(live, sort_keys=True))
    assert live_normalized == pinned
    body = {k: v for k, v in pinned.items() if k != "sha256_16"}
    expected_digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    assert pinned["sha256_16"] == expected_digest
