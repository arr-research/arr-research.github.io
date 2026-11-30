import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import verify_subgraph_nondiag as mod


def test_A4_minimal_general():
    res = mod.verify_A4_minimal_general()
    assert res["status"] == "PASS"
    assert res["dimension"] == 4
    assert res["taylor_diff_k0_to_30_at_beta1"] == "0"


def test_A5_minimal_loopless():
    res = mod.verify_A5_minimal_loopless()
    assert res["status"] == "PASS"
    assert res["dimension"] == 5
    assert res["loopless"] is True
    assert res["k0_to_25_exact_binomial_match"] is True


def test_A5_minimal_two_J2():
    res = mod.verify_A5_minimal_two_J2()
    assert res["status"] == "PASS"
    assert res["dimension"] == 5
    assert res["max_jordan_block_size"] == 2
    assert res["k0_to_24_exact_formula_match"] is True


def test_unweighted_01_digraphs():
    res = mod.verify_unweighted_01_digraphs()
    assert res["status"] == "PASS"
    assert res["simple_01_12v_sqrt6"]["edges"] == 24
    assert res["simple_01_19v_beta1"]["edges"] == 52
    assert res["simple_01_19v_beta1"]["taylor_diff_k0_to_24_at_beta1"] == "0"


def test_sharpness_obstructions():
    res = mod.verify_sharpness_obstructions()
    assert res["status"] == "PASS"
    assert res["general_minimal_counterexample_dim"] == 4
    assert res["loopless_minimal_counterexample_dim"] == 5
    assert res["index_le_2_minimal_counterexample_dim"] == 5
