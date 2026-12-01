import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))

import verify_pseudolinear_intersections_sharp as mod


def test_ast_zero_float():
    assert "PASS" in mod.check_5_ast_zero_float_audit()


def test_parametric_capacity_and_k7_witness():
    res = mod.check_1_parametric_capacity_and_forest_witnesses()
    assert "k7 unique at D_surv=1" in res


def test_extremal_classification_and_star_triangle():
    res = mod.check_2_extremal_classification_and_star_triangle()
    assert "Star-or-Triangle" in res


def test_exact_z_realizations_all_parities_and_k5():
    r3 = mod.check_3_odd_odd_exact_realizations()
    r4 = mod.check_4_even_parity_and_multi_triangle_realizations()
    assert "25/25 odd-odd pairs" in r3
    assert "k=5 (60)" in r4
