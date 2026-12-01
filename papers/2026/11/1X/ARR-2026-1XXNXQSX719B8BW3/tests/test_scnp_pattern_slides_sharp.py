import sys
from pathlib import Path
import pytest

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))
import verify_scnp_pattern_slides_sharp as vs


@pytest.fixture(scope="module")
def all_certs():
    return vs.run_all()


def test_ast_zero_float_purity(all_certs):
    assert all_certs["ast_zero_float_audit"] == {"float_consts": 0, "float_calls": 0, "div_ops": 0}


def test_atz_if_direction_and_minimal_box(all_certs):
    assert all_certs["check_1"]["total_r4_to_r8"] == 867
    assert all_certs["check_2"]["total_4231_verified"] == 225


def test_boundary_lifts_and_open_problem_3(all_certs):
    c4 = all_certs["check_4"]
    assert c4["s5_bad_pairs"] == 77
    assert c4["s5_zero_exact_slide"] == 14
    assert c4["s5_zero_val_end_ABC"] == 8
    assert c4["s5_zero_shift_pm1"] == 24
    assert c4["shah_counterexample"]["chains"] == 2688
    assert c4["shah_counterexample"]["slides"]["A_exact_slide"] == 0
    assert c4["shah_counterexample"]["slides"]["B_mset_end_slide"] == 0
    assert c4["shah_counterexample"]["slides"]["D_any_val_slide"] == 0


def test_ov11_arbitrary_k_shift_and_infinite_non_slide_families(all_certs):
    c6 = all_certs["check_6_ov11_infinite_families"]
    assert c6["stretched_cubes_k_verified"] == [1, 2, 3, 4, 5, 6]
    assert c6["all_cubes_zero_pmj_shifts"] is True
    assert c6["non_slide_lifts_n_verified"] == [5, 6, 7, 8]
    assert c6["all_lifts_zero_ABC"] is True
    assert all_certs["paper_id"] == "ARR-2026-1XXNXQSX719B8BW3"
    assert len(all_certs["sha256"]) == 64
