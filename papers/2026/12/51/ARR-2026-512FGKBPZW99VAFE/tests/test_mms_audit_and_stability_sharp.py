import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.joinpath("src")))
import verify_mms_audit_and_stability_sharp as mod


def test_ast_zero_float():
    res = mod.verify_ast_zero_float()
    assert "0/0/0" in res and "PASS" in res


def test_fan_chen_forensic_audit():
    assert "PASS" in mod.verify_mod1_fan_chen_lemma_a1_bernstein()
    assert "PASS" in mod.verify_mod2_fan_chen_prop23_and_small_k()


def test_sharp_lower_bound_and_baseline_constants():
    assert "PASS" in mod.verify_mod3_sharp_lower_bound_209_34()
    assert "PASS" in mod.verify_mod4_explicit_bernoulli_stability_201()
    assert "PASS" in mod.verify_mod5_uniform_effective_stability_1201()


def test_sharpened_stability_177_25_1041_and_ledger():
    payload = mod.main()
    assert payload["paper_id"] == "ARR-2026-512FGKBPZW99VAFE"
    assert payload["upgrades"]["C_Bern_sharp"] == 177
    assert payload["upgrades"]["C_5k_sharp"] == 25
    assert payload["upgrades"]["C_eff_k7_sharp"] == 1041
    assert payload["upgrades"]["uniform_1041_2d_subrects"] == 6
