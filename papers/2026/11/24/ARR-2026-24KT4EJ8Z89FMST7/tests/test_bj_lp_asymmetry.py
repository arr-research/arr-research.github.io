import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import verify_bj_lp_asymmetry as mod


def test_complex_collapse_identities():
    res = mod.verify_complex_collapse_identities()
    assert res["status"] == "PASS"


def test_p4_exact_sos_and_extremizer():
    res = mod.verify_p4_exact_sos_and_extremizer()
    assert res["status"] == "PASS"
    assert res["complex_sos_monomials_verified"] == 9


def test_p3_exact_and_extremizer():
    res = mod.verify_p3_exact_and_extremizer()
    assert res["status"] == "PASS"


def test_boundary_asymptotic_constants():
    res = mod.verify_boundary_asymptotic_constants()
    assert res["status"] == "PASS"
    assert res["C_inf_formula"] == "1 + 3*ln(2)"
