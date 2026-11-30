import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_odd_prime_group_poly_sharp as v


def test_ast_purity():
    res = v.ast_purity_check(pathlib.Path(v.__file__).resolve())
    assert res["pass"] and res["floats"] == 0 and res["truedivs"] == 0


def test_bch_frobenius_noncollision():
    res = v.suite1_bch_frobenius_noncollision()
    assert res["pass"] and len(res["fields"]) == 3


def test_weyl_heisenberg_and_burnside():
    res = v.suite2_weyl_heisenberg_and_burnside()
    assert res["pass"] and len(res["groups"]) == 2


def test_p3_reduction_yes_and_no():
    res = v.suite3_p3_reduction_yes_and_no()
    assert res["pass"] and not res["k5_4_colorable"]


def test_unary_cyclic_and_laminar_cosetgen():
    res = v.suite4_unary_cyclic_and_prime_power_cosetgen()
    assert res["pass"] and len(res["prime_power_cosetgen_cases"]) == 5
