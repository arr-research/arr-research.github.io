from pathlib import Path
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "verify_unitary_mult_finite_free.py"
sys.path.insert(0, str(ROOT / "scripts"))

import verify_unitary_mult_finite_free as v


def test_zero_float_ast_audit():
    res = v.ast_audit_zero_float(SCRIPT)
    assert res["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert res["float_literals"] == 0
    assert res["banned_calls"] == 0
    assert res["banned_imports"] == 0


def test_calogero_moser_identities():
    res = v.verify_calogero_moser_identities()
    assert res["n=2"]["exact_diff"] == "0"
    assert res["n=3"]["exact_diff"] == "0"
    assert res["n=4"]["exact_diff"] == "0"


def test_bezout_schur_cohn_bridge():
    res = v.verify_bezout_schur_cohn_bridge()
    for n in [2, 3, 4, 5, 6, 7]:
        assert res[f"symbolic_K_eq_nB_n={n}"] == "EXACT_ZERO"
    for n in [2, 3, 4]:
        assert res[f"root_CPC_eq_K_n={n}"] == "EXACT_ZERO"


def test_unitary_stam_n2_n3_n4_and_Un():
    res = v.verify_unitary_stam_n2_n3_n4_and_Un()
    assert "EXACT_ZERO" in res["n3_exact_schur_product"]
    assert res["n3_exact_rational_Phi3_Psi3"] == "EXACT_MATCH"
    assert res["n4_exact_schur_and_SOS"] == "EXACT_ZERO_BOUNDARY_AND_SOS"
    for n in [3, 4, 5, 6, 7]:
        assert res[f"Un_rank2_and_boundary_n={n}"] == "EXACT_RANK2_PSD_AND_ZERO_BOUNDARY"


def test_cramer_rao_and_exact_examples():
    cr = v.verify_cramer_rao_trigonometric_identity()
    for n in [2, 3, 4]:
        assert cr[f"n={n}"] == "UNITARY_AND_MULTIPLICATIVE_CRAMER_RAO_EXACT_ZERO"
    ex = v.verify_exact_rational_unitary_and_positive_examples()
    for n in [2, 3, 4]:
        assert ex[f"Qi_exact_n={n}"]["Delta_K_Sylvester_minors_positive"] == n - 1
    for n in [2, 3, 4, 5]:
        assert sp.Rational(ex[f"P_pos_NoGo_exact_n={n}"]["gap"]) < 0
        assert sp.Rational(ex[f"P_pos_NoGo_exact_n={n}"]["Rayleigh_quotient"]) > 1
