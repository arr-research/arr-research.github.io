import sys
from pathlib import Path
import pytest

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))
import verify_terao_f121_sharp as vt


@pytest.fixture(scope="module")
def all_certs():
    return vt.run_all()


def test_ast_zero_float_purity(all_certs):
    assert all_certs["ast_zero_float_audit"] == {"float_literals": 0, "float_calls": 0, "div_ops": 0}


def test_symmetry_lattice_and_deletion_minimality(all_certs):
    c1 = all_certs["certificates"][0]
    c2 = all_certs["certificates"][1]
    assert c1["bad_primes"] == [2, 3]
    assert c1["b2"] == 195
    assert c1["mult7_joins_in_A"] == 15
    assert c2["max_restriction_size"] == 12


def test_realization_uniqueness_and_char23(all_certs):
    c3 = all_certs["certificates"][2]
    assert c3["forced_lines_from_frame_plus_H7"] == 22
    assert c3["char2_witness_norm"] == -8
    assert c3["char3_witness_norm"] == -27


def test_symbolic_zpsi_saito_and_p1_collapse(all_certs):
    c4 = all_certs["certificates"][3]
    assert c4["monomials_checked"] == 325
    assert c4["p1_adic_valuation"] == 2
    assert c4["c_clean_mod_p2"] == [10, 5]


def test_exact_hilbert_burch_pog_and_splitting(all_certs):
    c5 = all_certs["certificates"][4]
    c6 = all_certs["certificates"][5]
    assert c5["saito_burch_scalar_c"] == 6
    assert c5["gram_det_h2_mod11"] == 10
    assert c5["gram_det_h3_mod11"] == 1
    assert len(c5["V_h2_h3_f11_points"]) == 4
    assert c6["f13_free_dim13"] == 2
    assert c6["ramified_prime_disc"] == 31


def test_full_certificate_seal(all_certs):
    assert all_certs["paper_id"] == "ARR-2026-5W2RTK39VR9DD9VS"
    assert len(all_certs["certificates"]) == 6
    assert len(all_certs["sha256"]) == 64
