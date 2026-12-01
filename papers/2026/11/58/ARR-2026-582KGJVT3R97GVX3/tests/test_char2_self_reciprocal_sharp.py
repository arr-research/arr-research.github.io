import sys
from pathlib import Path
import pytest

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))
import verify_char2_self_reciprocal_sharp as vc


@pytest.fixture(scope="module")
def all_certs():
    return vc.run_all()


def test_ast_zero_float_purity(all_certs):
    assert all_certs["ast_zero_float_audit"] == {"float_consts": 0, "float_calls": 0, "div_ops": 0}


def test_bijection_and_exact_mobius_inversion(all_certs):
    assert all_certs["check_1_bijection"]["cases_checked"] == 12
    c2 = all_certs["check_2_kloosterman_and_mobius"]
    assert c2["exact_W_identities_verified"] == 72
    assert c2["exact_mobius_N_identities_verified"] == 72
    assert all_certs["check_3_linear_L_parseval"]["autocorrelation_identities"] == 57


def test_universal_v2_and_composite_mod2n_congruences(all_certs):
    c4 = all_certs["check_4_universal_congruences"]
    assert c4["universal_v2_congruences_verified"] == 912
    assert c4["composite_mod2n_congruences_verified"] == 912
    assert c4["mixed_parity_2kp_verified"] == 228


def test_exact_half_factor_equidistribution_classification(all_certs):
    c5 = all_certs["check_5_equidistribution_classification"]
    assert c5["pairs_certified_n_ge_3"] == 176
    assert c5["exact_quartic_D"] == {
        "F_2": "0/1",
        "F_4": "1/2",
        "F_8": "9/16",
        "F_16": "13/32",
        "F_32": "85/256",
    }
    assert c5["exact_half_factor_exceptions"] == [["F_4", 2], ["F_8", 2]]
    assert all_certs["paper_id"] == "ARR-2026-582KGJVT3R97GVX3"
    assert len(all_certs["sha256"]) == 64
