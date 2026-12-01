import json
import pathlib
import subprocess
import sys

WORK = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = WORK.joinpath("src", "verify_bqpp_am_sandwich_sharp.py")
CERT_PATH = WORK.joinpath("data", "bqpp_am_sandwich_sharp_certs.json")


def test_verifier_runs_clean_under_w_error():
    proc = subprocess.run(
        [sys.executable, "-W", "error", str(SCRIPT)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "OVERALL: ALL PASS" in proc.stdout
    assert "AST_AUDIT: 0 float_lits, 0 float_calls, 0 ast.Div -> PASS" in proc.stdout


def test_cert_json_present_and_well_formed():
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert len(data["cert_sha256"]) == 64
    for key in [
        "1_AM_BQP0_FULL_STATEVECTOR_THRESHOLDS",
        "2_PRODUCT_COPY_AMPLIFICATION_SBP",
        "3_EXPLICIT_GEOM_LAGRANGE_MEASURE",
        "4_AARONSON_CORE_AND_EVEN_COLLAPSE",
        "5_AST_ZERO_FLOAT_AUDIT",
    ]:
        assert key in data["checks"]
        assert "PASS" in data["checks"][key]


def test_fractional_p_and_r5_minimality_recorded():
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert "r*=7 minimal" in data["checks"]["2_PRODUCT_COPY_AMPLIFICATION_SBP"]
    assert "fractional" in data["checks"]["3_EXPLICIT_GEOM_LAGRANGE_MEASURE"]


def test_deterministic_cert_hash():
    first = json.loads(CERT_PATH.read_text(encoding="utf-8"))["cert_sha256"]
    subprocess.run([sys.executable, "-W", "error", str(SCRIPT)], check=True)
    second = json.loads(CERT_PATH.read_text(encoding="utf-8"))["cert_sha256"]
    assert first == second
