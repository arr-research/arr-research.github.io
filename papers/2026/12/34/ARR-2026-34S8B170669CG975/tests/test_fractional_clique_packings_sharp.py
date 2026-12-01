from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_fractional_clique_packings_sharp as v


def test_ast_zero_float_audit():
    assert v.ast_zero_float_audit(ROOT / "src" / "verify_fractional_clique_packings_sharp.py") == (0, 0, 0)


def test_complete_classification_M_r_and_r_plus_1():
    res = v.verify_module_1_complete_classification_M_r_and_r_plus_1()
    assert res["non_tight_vertices_P4_P5"] == 0
    assert res["sharp_global_l2_constant_ratios"] == {"r=4": "1/6", "r=5": "1/6", "r=6": "1/6"}


def test_johnson_sharp_l2_ball_and_local_stability():
    res = v.verify_module_2_johnson_sharp_l2_ball_and_local_stability()
    assert len(res["outside_lin_lp_verified"]) == 3


def test_turan_deficit_gram_rigidity_and_json_digest():
    res = v.run_all_verifications(write_json=True)
    assert res["overall"] == "ALL PASS"
    json_path = ROOT / "data" / "fractional_clique_packings_sharp_certs.json"
    assert hashlib.sha256(json_path.read_bytes()).hexdigest() == res["json_sha256"]
