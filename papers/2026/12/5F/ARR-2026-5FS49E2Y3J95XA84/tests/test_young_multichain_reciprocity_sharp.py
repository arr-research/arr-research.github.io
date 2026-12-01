import json
import pathlib
import subprocess
import sys

WORK = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = WORK.joinpath("src", "verify_young_multichain_reciprocity_sharp.py")
CERT_PATH = WORK.joinpath("data", "young_multichain_reciprocity_sharp_certs.json")


def test_verifier_runs_clean_under_w_error():
    proc = subprocess.run(
        [sys.executable, "-W", "error", str(SCRIPT)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "OVERALL: ALL PASS" in proc.stdout


def test_cert_json_present_and_well_formed():
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert len(data["sha256"]) == 64
    assert data["overall"] == "ALL PASS"
    assert data["theorem_4_parity_cancellation_and_quasipoly"]["quasipolynomial_A2_m3_verified_n2_120"] is True
    assert data["theorem_4_parity_cancellation_and_quasipoly"]["exact_snellman_n1000_ratio_num"] == 1018124216064


def test_zero_float_literals_in_verifier():
    import ast
    src = SCRIPT.read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    float_calls = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    assert float_lits == 0 and float_calls == 0


def test_deterministic_cert_hash():
    first = json.loads(CERT_PATH.read_text(encoding="utf-8"))["sha256"]
    subprocess.run([sys.executable, "-W", "error", str(SCRIPT)], check=True)
    second = json.loads(CERT_PATH.read_text(encoding="utf-8"))["sha256"]
    assert first == second
