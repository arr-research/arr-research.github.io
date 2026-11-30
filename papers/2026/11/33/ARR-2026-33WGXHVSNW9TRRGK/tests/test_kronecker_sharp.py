import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_kronecker_sharp as v


def test_ast_purity():
    res = v.ast_purity_check(pathlib.Path(v.__file__).resolve())
    assert res["pass"] and res["floats"] == 0 and res["truedivs"] == 0


def test_sharp_pole_gap_classification():
    res = v.suite1_sharp_pole_gap_classification()
    assert res["pass"]
    gaps = {r["m"]: r["sharp_min_circ_gap"] for r in res["results"]}
    assert gaps == {3: 0, 4: 8, 5: 17, 6: 26, 7: 37, 8: 50}


def test_m3_two_class_and_erratum():
    res = v.suite2_m3_two_class_and_erratum()
    assert res["pass"] and res["c_3_exact"] == "1/48" and res["J_3_exact"] == "1/243"


def test_gue_cumulants_and_schwinger():
    res = v.suite3_gue_cumulants_and_schwinger()
    assert res["pass"] and res["R_m_lt_1_for_m_ge_6"]


def test_m4_zero_holes_and_table():
    res = v.suite4_m4_zero_holes_and_table()
    assert res["pass"] and res["k4_1_to_4"] == [0, 1, 1, 5] and res["k5_1_to_3"] == [0, 0, 1]
