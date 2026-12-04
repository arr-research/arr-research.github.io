from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

import verify_sum_product_power_cascade as v


def test_ast_zero_float_and_m1_exhaustive_power_lp():
    assert v.ast_zero_float_audit(Path(v.__file__).resolve()) == (0, 0, 0)
    m1 = v.verify_m1_exhaustive_power_lp()
    assert len(m1["families"]) == 3
    assert m1["families"][2]["valid_orderings"] == 5040


def test_m2_unimodality_and_freezing_cascades():
    m2 = v.verify_m2_unimodality_and_cascades()
    assert m2["unimodality_grid_checks"] == 72
    assert len(m2["cascades"]) == 5


def test_m3_mixed_exponent_and_golden_ratio():
    m3 = v.verify_m3_mixed_and_golden_ratio()
    assert m3["p2q2_grid_checks"] == 28
    assert len(m3["uniform_m2_thresholds"]) == 6


def test_m4_recurrence_gaps_and_lemma46():
    m4 = v.verify_m4_recurrence_gaps_and_lemma46()
    assert m4["recurrence_and_gap_grid_checks"] == 25
    assert m4["lemma46_witness"]["in_F_plus_F2F2"] is True
    assert m4["lemma46_witness"]["in_F4"] is False
    assert m4["lemma46_witness"]["in_F2F3"] is False
