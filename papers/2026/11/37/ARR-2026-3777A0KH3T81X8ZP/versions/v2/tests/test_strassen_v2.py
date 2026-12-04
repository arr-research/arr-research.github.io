import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import verify_strassen_v2 as v


def test_ast_zero_float_clean():
    res = v.ast_zero_float_audit(ROOT / "src" / "verify_strassen_v2.py")
    assert res["clean"] is True
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["banned_imports"] == 0


def test_benchmarks_and_cubic_divergence_Tm():
    assert list(v.flattening_ranks_3(v.tensor_direct_sum_3(v.tensor_matmul(1, 2, 1), v.tensor_matmul(1, 1, 2))[1])) == [3, 4, 3]
    assert list(v.flattening_ranks_3(v.tensor_direct_sum_3(v.tensor_w3(), v.tensor_matmul(1, 2, 3))[1])) == [4, 8, 5]
    for m in (1, 2, 3, 4):
        tm = v.tensor_direct_sum_3(
            v.tensor_direct_sum_3(v.tensor_matmul(m, 1, 1), v.tensor_matmul(1, m, 1)),
            v.tensor_matmul(1, 1, m),
        )
        assert list(v.flattening_ranks_3(tm[1])) == [2 * m + 1] * 3


def test_bgood_5tensor_family_r1_r2_r3():
    for r in (1, 2, 3):
        rec = v.build_bgood_5tensor_family(r)
        assert rec["group_invariance_Z_omega"] is True
        assert rec["all_concise"] is True
        assert rec["exact_rank_formula_holds"] is True


def test_c7_12digit_and_w3_c5():
    res = v.verify_c7_12digit_chebyshev_and_w3()
    assert res["c7_p_L_neg"] is True
    assert res["c7_p_U_pos"] is True
    assert res["c7_theta_width_lt_2e_minus12"] is True
    assert res["w3_8entry_z_eps_ok"] is True
    assert res["c5_strong_square_indep_size_5_ok"] is True
