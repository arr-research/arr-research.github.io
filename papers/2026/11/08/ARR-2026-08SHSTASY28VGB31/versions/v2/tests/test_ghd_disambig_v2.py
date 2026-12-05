from fractions import Fraction
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_ghd_disambig_v2 as mod


def test_ast_zero_float_clean():
    audit = mod.ast_audit_self()
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0, "clean": 1}


def test_marton_couplings_and_even_parity_sharpness():
    res = mod.certify_marton_couplings()
    by_fam = {r["family"]: r for r in res}
    assert by_fam["even_parity_m3"]["col_Z"] == "1/4" and by_fam["even_parity_m3"]["exact_sharp"]
    assert by_fam["even_parity_m4"]["col_Z"] == "1/8" and by_fam["even_parity_m4"]["exact_sharp"]
    assert by_fam["even_parity_m5"]["col_Z"] == "1/16" and by_fam["even_parity_m5"]["exact_sharp"]
    assert Fraction(by_fam["biased_product_m4"]["ratio"]) <= Fraction(1)
    assert Fraction(by_fam["hamming_ball_m5_r2"]["ratio"]) <= Fraction(1)


def test_leaf_restoration_sharp_6_25():
    certs = mod.certify_leaf_restoration()
    by_c = {c["case"]: c for c in certs}
    assert by_c["d2_sharp_err0_1_100"]["sharp_lb"] == "3/50"
    assert by_c["d2_sharp_err0_1_100"]["dahiya_lb"] == "1/20"
    assert Fraction(by_c["d2_sharp_err0_1_100"]["best_leaf_mass"]) >= Fraction(3, 50)
    assert Fraction(by_c["d3_8leaves_balanced"]["best_leaf_mass"]) >= Fraction(3, 100)


def test_ghd_contradictions_and_recurrence_trajectories():
    ghd = mod.certify_ghd_planted_contradictions()
    assert len(ghd) == 3 and all(r["all_pairs_zero_on_AxB"] for r in ghd)
    traj = mod.certify_recurrence_trajectories()
    assert len(traj) == 3 and all(r["final_ratio_le_gamma"] for r in traj)
    assert all(Fraction(r["margin_below_gamma"]) > 0 for r in traj)
