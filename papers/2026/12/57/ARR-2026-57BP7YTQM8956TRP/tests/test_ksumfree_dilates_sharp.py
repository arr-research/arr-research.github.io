import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))
import verify_ksumfree_dilates_sharp as v


def test_ast_zero_float_audit():
    audit = v.ast_audit(str(SRC_DIR.joinpath("verify_ksumfree_dilates_sharp.py")))
    assert audit == (0, 0, 0)


def test_adaptive_hybrid_bootstrap_constants():
    r5 = v.verify_t5_adaptive_hybrid_bootstrap()
    assert r5["C3_sharp"] == 24
    assert r5["C4_sharp"] == 864
    assert r5["C5_adaptive"] == 163840


def test_case0_gap_and_sharp_L1_stability():
    r6 = v.verify_t6_case0_gap_and_sharp_L1_stability()
    assert r6["case0_upper_bound"] == "11/108"
    assert r6["caseA_sharp_const"] == "7/4"
    assert r6["caseB_sharp_const"] == 4
    assert r6["global_const"] == 23


def test_full_suite_and_json_digest():
    out, digest = v.run_all_verifications(write_json=True)
    assert out["overall"] == "ALL PASS"
    assert out["t4_hegarty_9_certs_64_states"]["states_covered"] == 64
    assert len(digest) == 64
