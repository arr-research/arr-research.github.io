from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC_DIR))

import verify_three_gap_silver_mean_exact as mod


def test_ast_hygiene_zero_float_zero_div():
    assert mod.check_ast_hygiene(Path(mod.__file__).resolve()) == (0, 0, 0)


def test_full_verification_all_pass():
    report = mod.verify_all()
    assert report["cert"]["overall"] == "ALL PASS"
    assert report["cert"]["module_M1_silver_mean_Qsqrt2"]["status"] == "PASS"
    assert report["cert"]["module_M2_entropy_exact_and_isolation"]["status"] == "PASS"
    assert report["cert"]["module_M3_all_10_cells_and_V_boxes"]["status"] == "PASS"
    assert report["cert"]["module_M4_renyi_bridge_and_convergents"]["status"] == "PASS"


def test_q2_silver_mean_exact_identities():
    from fractions import Fraction
    s = (Fraction(-1, 1), Fraction(1, 1))
    one = (Fraction(1, 1), Fraction(0, 1))
    # (1 + s)/(1 + s^2) = (1 + sqrt(2))/2
    den = mod.q2_add(one, mod.q2_mul(s, s))
    assert mod.q2_div(mod.q2_add(one, s), den) == (Fraction(1, 2), Fraction(1, 2))
    # s/(1 + s^2) = sqrt(2)/4
    assert mod.q2_div(s, den) == (Fraction(0, 1), Fraction(1, 4))


def test_exact_variance_midpoint_corners():
    from fractions import Fraction
    assert mod.V_exact_i0(Fraction(1, 4), Fraction(0, 1), Fraction(2, 5)) == Fraction(19, 100)
    assert mod.V_exact_i0(Fraction(1, 3), Fraction(1, 4), Fraction(2, 5)) == Fraction(824, 4225)
    assert mod.V_exact_i0(Fraction(7, 18), Fraction(1, 3), Fraction(2, 5)) == Fraction(15681, 93025)
