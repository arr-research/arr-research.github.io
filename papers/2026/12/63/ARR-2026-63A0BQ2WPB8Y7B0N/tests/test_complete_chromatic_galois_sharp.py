import sys
import pathlib

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

from fractions import Fraction
import verify_complete_chromatic_galois_sharp as mod


def test_ast_zero_float_and_zero_div():
    fc, fcall, dops = mod.ast_audit(mod.__file__)
    assert (fc, fcall, dops) == (0, 0, 0)


def test_gauss_routh_wall_and_8v_brute_force():
    t1 = mod.check_path_clique_dp_vs_recurrence()
    assert t1["universal_vertex"] == 4
    t2 = mod.check_gauss_routh_wall_all_d()
    assert t2["status"] == "EXACT_ALL_11_DEGREES"


def test_totally_complex_v4_and_d4_dp():
    v4 = mod.construct_and_verify_benchmark("V4", [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(1)], check_dp=True)
    assert v4["V"] == 281 and v4["r"] == 277 and v4["K"] == 5 and v4["C"] == 1
    d4 = mod.construct_and_verify_benchmark("D4", [Fraction(2), Fraction(0), Fraction(0), Fraction(0), Fraction(1)], check_dp=True)
    assert d4["dp_verified"] is True


def test_full_certificate_ledger():
    cert = mod.run_all_verifications()
    assert cert["status"] == "ALL_PASS"
    assert len(cert["t3_benchmarks"]) == 9
    assert len(cert["sha256"]) == 64
