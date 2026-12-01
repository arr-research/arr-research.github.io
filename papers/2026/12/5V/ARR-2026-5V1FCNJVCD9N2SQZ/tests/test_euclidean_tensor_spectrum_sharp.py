from __future__ import annotations

import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT.joinpath("src", "verify_euclidean_tensor_spectrum_sharp.py")
CERT = ROOT.joinpath("data", "euclidean_tensor_spectrum_sharp_certs.json")


def test_ast_zero_float_zero_div() -> None:
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    float_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    divs = [n for n in ast.walk(tree) if isinstance(n, ast.Div)]
    assert len(floats) == 0 and len(float_calls) == 0 and len(divs) == 0


def test_verifier_passes_and_is_deterministic() -> None:
    r1 = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    assert "OVERALL: ALL PASS" in r1.stdout
    b1 = CERT.read_bytes()
    h1 = hashlib.sha256(b1).hexdigest()
    r2 = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    assert "OVERALL: ALL PASS" in r2.stdout
    b2 = CERT.read_bytes()
    assert b1 == b2
    assert hashlib.sha256(b2).hexdigest() == h1
    assert b"\r\n" not in b1


def test_sharp_six_party_and_3d_crossing() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m1 = data["M1_six_party_and_quadratic_stability"]
    assert m1["status"] == "PASS"
    assert m1["H_rat_r1_3"] == "135/71"
    assert m1["H_rat_r1"] == "28/15"
    assert m1["saving_boost_r1"] == "32/15"
    assert m1["eisenstein_exact_quadratic_stability_checks"] >= 50
    m2 = data["M2_2d_and_3d_crossing_pareto"]
    assert m2["status"] == "PASS"
    assert m2["three_wire_3d_psd_and_4cut_certs"] >= 100


def test_lazy_walk_two_sided_and_lean_audit() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m4 = data["M4_lazy_walk_two_sided_sharp"]
    assert m4["status"] == "PASS"
    assert m4["two_sided_sandwich_checks"] == 256
    assert m4["variational_optimality_checks"] == 96
    audit = ROOT.joinpath("data", "lean_axioms_audit.txt").read_text(encoding="utf-8")
    assert "Classical.choice" not in audit
    assert "sorryAx" not in audit
    assert audit.count("depends on axioms:") == 11
