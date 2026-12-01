import sys
from pathlib import Path
import pytest

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))
import verify_chromatic_galois_sharp as vc


@pytest.fixture(scope="module")
def all_certs():
    return vc.run_all()


def test_ast_zero_float_purity(all_certs):
    assert all_certs["ast_zero_float_audit"] == {"float_consts": 0, "float_calls": 0, "div_ops": 0}


def test_benchmarks_and_order_le_8_closure(all_certs):
    b = all_certs["benchmarks"]
    assert b["sig11_10v"]["nV"] == 10 and b["sig11_10v"]["direct_adj_verified"] is True
    assert b["z3_245v"]["nV"] == 245 and b["z3_245v"]["direct_adj_verified"] is True
    c = all_certs["chromatic_realizations"]
    assert c["Z7"]["nV"] == 54339507
    assert c["Z8"]["nV"] == 426250
    assert c["Q8"]["nV"] == 833598230


def test_ov13_a4_and_nonsolvable_a5_realizations(all_certs):
    c = all_certs["chromatic_realizations"]
    assert c["A4"]["nV"] == 150 and c["A4"]["disc_sqrt"] == 163 and c["A4"]["direct_adj_verified"] is True
    assert c["A5"]["nV"] == 3139 and c["A5"]["disc_sqrt"] == 6625


def test_domination_q_sqrt_neg11_and_sharpness(all_certs):
    d = all_certs["domination"]
    assert d["G7_poly"] == [0, 0, 0, 20, 32, 21, 7, 1]
    assert d["G7_disc"] == -11 and d["G7_dom_covered"] is False
    assert d["n_le_6_sole_quad_fields"] == [-3, -2, -1, 5]
    assert d["n_le_6_a4_quartics"] == 0
    assert all_certs["paper_id"] == "ARR-2026-6EKG8GSSR38XZBPH"
    assert len(all_certs["sha256"]) == 64
