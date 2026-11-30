import sys
from pathlib import Path
import pytest

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))
import verify_alon_tarsi_ohba_sharp as vs


@pytest.fixture(scope="module")
def all_certs():
    return vs.run_all()


def test_ast_zero_float_purity(all_certs):
    assert all_certs["ast_zero_float_audit"] == {"float_literals": 0, "float_calls": 0, "div_ops": 0}


def test_extremal_q3_classification(all_certs):
    c1 = all_certs["certificates"][0]
    assert c1["n_range_verified"] == [2, 200]
    assert c1["classification_n_range"] == [5, 50]


def test_double_odd_dixon_and_F3_exact(all_certs):
    c2 = all_certs["certificates"][1]
    assert c2["single_odd_triples_verified"] == 125
    assert c2["double_odd_dixon_triples_verified"] == 810
    assert c2["sporadic_k333_central_zero"] is True
    assert c2["sporadic_k333_deg6_coeff"] != 0
    assert c2["small_n_monomial_witnesses"] == 6
    assert c2["triples_n10_to_60_certified"] > 5000


def test_complementary_mod3_and_hyperbola(all_certs):
    c3 = all_certs["certificates"][2]
    assert c3["complementary_mod3_checks"] > 10000
    assert c3["hyperbola_equiv_triples"] > 1000


def test_complete_closure_m1_2_to_6_and_seal(all_certs):
    c4 = all_certs["certificates"][3]
    assert c4["rays_closed_count"] == 11
    assert c4["max_ray_degree"] == 92
    assert c4["total_hyperbola_graphs"] == 145
    assert all_certs["paper_id"] == "ARR-2026-041XT6CP8F9NR86C"
    assert len(all_certs["sha256"]) == 64
