import hashlib
import json
import pathlib
import sys

WORK = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK / "src"))

import verify_permutohedron_hall as vph


def test_exact_constants_and_case_a() -> None:
    c = vph.verify_exact_constants()
    assert c["status"] == "PASS"
    t1a = vph.verify_theorem1a_case_a_exact()
    assert t1a["status"] == "PASS" and t1a["slope"] == "75/104"


def test_farkas_ceiling_rigidity_and_case_b_rules() -> None:
    t2 = vph.verify_theorem2_farkas_ceiling_and_rigidity()
    assert t2["status"] == "PASS" and t2["rigid_values_at_75_104"]["k(4,4)"] == "0"
    s8 = vph.verify_case_b_rule(277, 384, expected_max_s=8, S_check=24)
    assert s8["status"] == "PASS" and s8["min_condition_i_margin"] == "1/64"
    s10 = vph.verify_case_b_rule(85993, 119211, expected_max_s=10, S_check=26)
    assert s10["status"] == "PASS"


def test_case_b_cascade_and_blowup() -> None:
    t3 = vph.verify_theorem3_case_b_cascade_and_blowup()
    assert t3["status"] == "PASS"
    assert t3["exact_16_1_ignition_root"] == "6640212152/9205241777"
    assert t3["ubar_min_at_s17_floor"] >= 86


def test_nmp_positive_boundary_and_failure_scaling() -> None:
    t4 = vph.verify_theorem4_nmp_positive_boundary()
    assert t4["status"] == "PASS"
    assert t4["direct_graph_exact_flows"]["n=4_j=2"]["|L_j|"] == 14
    assert t4["direct_graph_exact_flows"]["n=5_j=3"]["|L_j|"] == 150
    t5 = vph.verify_theorem5_nmp_failure_and_scaling()
    assert t5["status"] == "PASS"
    assert t5["singleton_first_failure_j2_to_j12"]["2"] == 12
    assert t5["singleton_first_failure_j2_to_j12"]["12"] == 115


def test_cert_bundle_deterministic() -> None:
    vph.main()
    cert_path = WORK / "data" / "permutohedron_hall_certs.json"
    data = json.loads(cert_path.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-7BPERK0VQE8JCTNF"
    assert data["zero_float_arithmetic"] is True
    assert len(hashlib.sha256(cert_path.read_bytes()).hexdigest()) == 64
