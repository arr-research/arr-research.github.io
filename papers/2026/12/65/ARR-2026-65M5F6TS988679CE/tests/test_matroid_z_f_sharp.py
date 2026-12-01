import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.joinpath("src")))
import verify_matroid_z_f_sharp as v


def test_ast_zero_float_audit():
    assert v.run_ast_audit() == (0, 0, 0)


def test_sec1_universal_and_deletion():
    res = v.verify_sec1_universal_and_deletion()
    assert res["rk4_rk5_exact_formulas"] is True
    assert res["m97_z2_anchor"] == 981796552261343


def test_sec2_rank6_thresholds():
    res = v.verify_sec2_rank6_thresholds()
    assert res["r_min_F"] == 6
    assert res["z_rk6_pack_u33_min_q"] == 241


def test_sec3_complete_8of8_boolean_independence():
    res = v.verify_sec3_compression_and_full_8of8_independence()
    assert res["boolean_states_realized"] == 8
    assert res["n0_M97_exact"] == 2
