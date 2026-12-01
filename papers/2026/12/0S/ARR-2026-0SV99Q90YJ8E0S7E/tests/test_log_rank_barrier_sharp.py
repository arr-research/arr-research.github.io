import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))

import verify_log_rank_barrier_sharp as mod


def test_ast_zero_float():
    res = mod.ast_audit_self()
    assert res == {"float_lits": 0, "float_calls": 0, "div_ops": 0}


def test_theorem1_barrier_and_witnesses():
    res = mod.test_theorem1_sharp_parameter_barrier_and_witnesses()
    assert res["chudnovsky_witnesses_checked"] == 48
    assert len(res["generalized_checks"]) == 7


def test_theorem2_galois_rigidity():
    res = mod.test_theorem2_galois_crystallographic_and_prime_rigidity()
    assert res["gl2z_d12_order"] == 12
    assert res["allowed_drad_for_r2"] == [3, 4, 6, 8, 12]
    assert len(res["prime_eisenstein_verified"]) == 6


def test_theorem3_reciprocal_benchmarks():
    res = mod.test_theorem3_generalized_reciprocal_and_benchmarks()
    assert len(res["benchmarks"]) == 6
    names = {b["name"]: b["mu_ub"] for b in res["benchmarks"]}
    assert names["Lehmer L_10"] == 7
    assert names["Salem S_6"] == 5
    assert names["Even-reciprocal E_8 = S_4(x^2)"] == 4
