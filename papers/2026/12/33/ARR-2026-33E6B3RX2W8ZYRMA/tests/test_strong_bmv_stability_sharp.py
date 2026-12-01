import sys
import pathlib

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

import verify_strong_bmv_stability_sharp as mod


def test_ast_zero_float_and_zero_div():
    fc, fcall, dops = mod.ast_audit(mod.__file__)
    assert (fc, fcall, dops) == (0, 0, 0)


def test_l2_palindromic_coeffs():
    assert [mod.d_mk_exact(3, k) for k in range(1)] == [4]
    assert [mod.d_mk_exact(4, k) for k in range(3)] == [7, 26, 7]
    assert [mod.d_mk_exact(5, k) for k in range(5)] == [11, 41, 96, 41, 11]


def test_indefinite_log_separation():
    res = mod.check_theorem2_indefinite_dichotomy()
    assert res["witnesses"][0]["m"] == 5 and res["witnesses"][-1]["ratio_floor"] >= 15


def test_full_certificate_ledger():
    cert = mod.run_all_verifications()
    assert cert["status"] == "ALL_PASS"
    assert len(cert["sha256"]) == 64
