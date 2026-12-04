"""Pytest verification suite for OV-50 (ARR-2026-4V740JJ6F98GABMZ)."""

import hashlib
import json
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_transvection_lsi_ext as vtl


def test_ast_zero_float_and_zero_div() -> None:
    script = SRC_DIR.joinpath("verify_transvection_lsi_ext.py")
    assert vtl.ast_audit_self(script) == (0, 0, 0)


def test_m1_matrix_enum_and_Hk_spectrum() -> None:
    m1 = vtl.verify_m1_exact_matrix_enumeration()
    assert m1["status"] == "PASS"
    assert m1["group_checks"]["SL_3(F_3)"]["T_size"] == 104
    assert m1["spectral_eigen_checks"]["H_3_2_3"]["lam2_min"] == "18/20"


def test_m2_spectral_and_m3_strict_lb() -> None:
    m2 = vtl.verify_m2_multipartite_spectral_lsi_bounds()
    m3 = vtl.verify_m3_strict_lower_bounds_and_k33_two_shell()
    assert m2["status"] == "PASS"
    assert m2["q101_n20_improvement_factor_gt"] == 156
    assert m3["status"] == "PASS"
    assert m3["strict_lb_pairs_verified"] == 10


def test_m4_erdos_borwein_and_deterministic_json() -> None:
    m4 = vtl.verify_m4_erdos_borwein_and_q_euler()
    assert m4["status"] == "PASS"
    r1 = vtl.run_all()
    r2 = vtl.run_all()
    assert r1["cert_sha256"] == r2["cert_sha256"]
    assert r1["file_sha256"] == r2["file_sha256"]
    cert_path = SRC_DIR.parent.joinpath("data", "transvection_lsi_ext_certs.json")
    loaded = json.loads(cert_path.read_text(encoding="utf-8"))
    recomputed = hashlib.sha256(
        json.dumps(loaded["payload"], sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    assert loaded["cert_sha256"] == recomputed == r1["cert_sha256"]
