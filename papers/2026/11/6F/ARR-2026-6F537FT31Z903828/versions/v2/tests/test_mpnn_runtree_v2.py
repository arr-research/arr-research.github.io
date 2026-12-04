from fractions import Fraction
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_mpnn_runtree_v2 as mod


def test_ast_zero_float_clean():
    audit = mod.ast_audit_self()
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0, "clean": 1}


def test_parametric_base_trichotomy_and_gaps():
    res = mod.certify_parametric_tape_encoding()
    sweeps = {row["k"]: row for row in res["alphabet_sweeps"]}
    assert sweeps[2]["collision_value"] == "2"
    assert sweeps[3]["b_k_plus_1_gap"] == "1/3"
    assert sweeps[3]["b_k_plus_2_gap"] == "1/2"
    assert sweeps[3]["b_k_plus_2_unit_margin"] == "1/4"
    assert sweeps[6]["b_k_plus_2_gap"] == "2/7"


def test_full_mpnn_accepts_and_corruptions_up_to_h4():
    rep = mod.certify_all()
    acc = {r["h"]: r for r in rep["pillar3_mpnn_accepts"]}
    assert acc[1]["nodes"] == 3 and acc[1]["mpnn_output"] == "1"
    assert acc[2]["nodes"] == 7 and acc[2]["mpnn_output"] == "1"
    assert acc[3]["nodes"] == 15 and acc[3]["mpnn_output"] == "1"
    assert acc[4]["nodes"] == 31 and acc[4]["leaves"] == 16 and acc[4]["mpnn_output"] == "1"
    corr = {r["case"]: r for r in rep["pillar3_mpnn_corruptions"]}
    assert Fraction(corr["h3_leaf_r_plus_1_5"]["mpnn_output"]) == Fraction(3, 5)
    assert Fraction(corr["h4_internal_mid_plus_3_10"]["mpnn_output"]) == Fraction(2, 5)
    assert Fraction(corr["h4_leaf_state_plus_1_saturated"]["mpnn_output"]) == Fraction(0)


def test_degree2_vs_degree3_capacity_threshold():
    rep = mod.certify_all()
    for row in rep["pillar4_degree_capacity"]:
        L = row["L"]
        assert row["max_deg2_ball"] == 2 * L + 1
        assert row["deg3_tree_nodes"] == (1 << (L + 1)) - 1
        assert row["strict_dom"] == (L >= 2)
