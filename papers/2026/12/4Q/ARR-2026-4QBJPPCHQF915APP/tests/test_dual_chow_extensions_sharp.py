import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_dual_chow_extensions_sharp as mod


def test_ast_zero_float():
    res = mod.verify_ast_zero_float()
    assert "0/0/0" in res and "PASS" in res


def test_truncation_and_paving_coloop():
    assert "PASS" in mod.verify_module_1_truncation_augmentation()
    assert "PASS" in mod.verify_module_2_paving_coloop_and_barriers()


def test_rank4_sharpness_and_copaving():
    assert "PASS" in mod.verify_module_3_rank4_sharpness_and_bcel()
    assert "PASS" in mod.verify_module_5_corank2_copaving_closed_form()


def test_full_ledger_and_original_upgrades():
    payload = mod.main()
    assert payload["paper_id"] == "ARR-2026-4QBJPPCHQF915APP"
    assert payload["upgrades"]["null3_checks"] > 5000
    assert payload["upgrades"]["inversive_q23_wd_diff"] == -2148743168
    assert len(payload["upgrades"]["n57_family"]) == 4
    assert payload["upgrades"]["n57_family"][0]["n"] == 57
    assert payload["upgrades"]["n57_family"][0]["coloop_z2_diff"] == -2
