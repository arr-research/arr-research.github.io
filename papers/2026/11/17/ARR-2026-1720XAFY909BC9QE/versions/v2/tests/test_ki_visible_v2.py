from fractions import Fraction
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_ki_visible_v2 as mod


def test_ast_zero_float_clean():
    audit = mod.ast_audit_self()
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0, "clean": 1}


def test_ricochet_and_orthogonal_families():
    res = mod.certify_ricochet_and_orthogonal_families()
    assert res["ricochet_D3_verified"]
    assert len(res["orthogonal_families"]) == 4
    assert all(r["orthogonal_and_two_copy_invariant"] for r in res["orthogonal_families"])


def test_3d_bloch_dichotomy_and_qutrit():
    res = mod.certify_bloch_and_qutrit()
    by_case = {r["case"]: r for r in res["bloch_cases"]}
    assert by_case["fig2a_commuting_mixed"]["commutes"] is True
    assert by_case["fig2b_pure_nonorth"]["purity_0"] == "1"
    assert by_case["fig2c_mixed_noncomm"]["purity_0"] == "41/50"
    assert by_case["fig2c_mixed_noncomm"]["comm_frob_norm_sq"] == "128/625"
    assert res["qutrit_erasure_pure_cores_verified"] is True


def test_sectors_sharp_lemma14_and_collins():
    res = mod.certify_sectors_lemma14_and_collins()
    assert res["sector_excess"] == "1/12"
    assert res["collins_k10"] == "1/5"
    assert Fraction(res["collins_k11"]) == Fraction(21, 121) < Fraction(2, 11)
    assert res["ln_m_lower_bound_gt_97"] is True
    assert res["asymptotic_nonadditivity_certified"] is True
