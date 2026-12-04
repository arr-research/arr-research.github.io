import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.joinpath("src")))
import verify_pinwheel_covering_delta4_stability as mod


def test_ast_and_m1():
    assert mod.self_ast_audit() == (0, 0, 0)
    res = mod.run_module_m1_k3_stability()
    assert res["status"] == "PASS"


def test_m2_delta4_exact():
    res = mod.run_module_m2_delta4_exact()
    assert res["status"] == "PASS"
    assert res["exact_survivors"] == [[2, 1, 3, 1, 5, 1], [3, 1, 5, 3, 7, 1]]


def test_m3_delta4_second():
    res = mod.run_module_m3_delta4_second()
    assert res["status"] == "PASS"
    assert res["exact_final_survivors"] == [[2, 1, 3, 1, 5, 1], [3, 1, 4, 2, 5, 1], [3, 2, 4, 1, 7, 1]]


def test_m4_k5_and_general_k():
    res = mod.run_module_m4_k5_and_general_k()
    assert res["status"] == "PASS"
    assert res["k5_stability_boosted_cutoff"] == 15
