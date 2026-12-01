import json
import pathlib
import subprocess
import sys

WORK = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = WORK.joinpath("src", "verify_spectral_rank_lambda2_sharp.py")
CERT_PATH = WORK.joinpath("data", "spectral_rank_lambda2_sharp_certs.json")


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
        "1_SCHUR_ZERO_BRIDGED_TURAN_ALL_RANKS",
        "2_BIPARTITE_RANK4_CLASSIFICATION",
        "3_SHARP_BOUNDS_AND_MIN_ORDER_N66_N69",
        "4_RANK_LE_3_INERTIA_OBSTRUCTION",
        "5_AST_ZERO_FLOAT_AUDIT",
    ]:
        assert key in data["checks"]
        assert "PASS" in data["checks"][key]


def test_paw_and_n66_sols_recorded():
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert "Paw<=n/10" in data["checks"]["3_SHARP_BOUNDS_AND_MIN_ORDER_N66_N69"]
    assert "40 n=66 sols" in data["checks"]["3_SHARP_BOUNDS_AND_MIN_ORDER_N66_N69"]


def test_deterministic_cert_hash():
    first = json.loads(CERT_PATH.read_text(encoding="utf-8"))["cert_sha256"]
    subprocess.run([sys.executable, "-W", "error", str(SCRIPT)], check=True)
    second = json.loads(CERT_PATH.read_text(encoding="utf-8"))["cert_sha256"]
    assert first == second
