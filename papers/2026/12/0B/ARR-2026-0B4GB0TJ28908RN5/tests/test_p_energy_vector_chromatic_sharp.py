from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_p_energy_vector_chromatic_sharp as v


def test_ast_zero_float_audit():
    assert v.ast_zero_float_audit(ROOT / "src" / "verify_p_energy_vector_chromatic_sharp.py") == (0, 0, 0)


def test_srg_krein_3_2_and_lemma21_barriers():
    m1 = v.verify_module_1_srg_krein_3_2()
    assert m1["Q_monomials"] == 66 and m1["Q_min_coeff"] == 8 and m1["Q_big_const"] == -1024
    m2 = v.verify_module_2_lemma21_dim3_and_global_pc2()
    assert len(m2["bridge_witnesses_p_gt_3_2"]) == 5


def test_line_graphs_and_all_theta_kantorovich_specht():
    m3 = v.verify_module_3_line_graphs_and_twin_traces()
    assert len(m3["line_graphs_all_p_gt_1"]) == 6
    m4 = v.verify_module_4_all_theta_kantorovich_specht()
    assert len(m4["exact_2point_attainment"]) == 5


def test_full_suite_and_json_digest():
    res = v.run_all_verifications(write_json=True)
    assert res["overall"] == "ALL PASS"
    json_path = ROOT / "data" / "p_energy_vector_chromatic_sharp_certs.json"
    assert hashlib.sha256(json_path.read_bytes()).hexdigest() == res["json_sha256"]
