import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_welsh_chromatic_sharp as v


def test_ast_zero_float_audit():
    assert v.run_ast_audit() == (0, 0, 0)


def test_del_contract_and_golden_threshold():
    res = v.verify_del_contract_and_golden()
    assert res["del_contract_graphs"] == 14
    assert res["c34_fail_at_13_5"] is True


def test_wheels_closures_and_c4_books():
    res = v.verify_wheels_and_books()
    assert res["c6_km_0_7_fail_at_11_5"] is True
    assert res["b_ge3_fail_at_9_4"] is True


def test_complete_bipartite_and_k3_even_all_k():
    res = v.verify_bipartite_complete()
    assert res["k24_sos"] is True
    assert res["k4_dual_window_fail"] is True
    assert res["kab_4_to_10_all_fail_count"] == 28
