from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_higher_order_mds_sharp as v


def test_ast_zero_float_audit():
    assert v.ast_zero_float_audit(ROOT / "src" / "verify_higher_order_mds_sharp.py") == (0, 0, 0)


def test_char2_and_char3_extensions():
    m1 = v.verify_module_1_char2_hyperoval()
    assert m1["char2_q_plus_2_sizes"] == [4, 6, 10, 18]
    assert m1["pg3_rational_ext_counts"] == {"2": 3, "4": 6, "8": 0}
    m2 = v.verify_module_2_char3_axis_and_octahedral()
    assert m2["q3_ext_size"] == 5 and m2["q9_universal_collision_verified"] is True


def test_twisted_cubic_and_rinf_complete_classification():
    m3 = v.verify_module_3_twisted_cubic_nogo()
    assert m3["lines_p3"] == [130, 84, 84]
    assert m3["lines_p5"] == [806, 331, 306]
    assert m3["lines_p7"] == [2850, 694, 0]
    m4 = v.verify_module_4_rinf_complete_classification()
    assert m4["total_da_pairs_checked"] == 406
    assert m4["genus1_hasse_verified_curves_q_17_19_23"] == 294


def test_full_suite_and_json_digest():
    res = v.run_all_verifications(write_json=True)
    assert res["overall"] == "ALL PASS"
    assert res["module_5_dim3_mds_stabilization"] == {"checked_4tuples_q4_n6": 1365, "checked_4tuples_q3_n5": 210}
    json_path = ROOT / "data" / "higher_order_mds_sharp_certs.json"
    assert hashlib.sha256(json_path.read_bytes()).hexdigest() == res["json_sha256"]
