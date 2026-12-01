from __future__ import annotations

import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT.joinpath("src", "verify_shift_invariant_pcp_sharp.py")
CERT = ROOT.joinpath("data", "shift_invariant_pcp_sharp_certs.json")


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


def test_functional_graph_classification_spectrum() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m5 = data["M5_functional_graph_classification"]
    assert m5["status"] == "PASS"
    spec = {row["m"]: row for row in m5["period_spectrum_m2_to_12"]}
    assert spec[6]["expected_isomorphism_classes"] == 3
    assert sorted(int(k) for k in spec[6]["realized_period_counts"]) == [1, 3, 6]
    assert spec[12]["expected_isomorphism_classes"] == 5
    assert sorted(int(k) for k in spec[12]["realized_period_counts"]) == [1, 3, 4, 6, 12]


def test_sharp_pole_sandwich_and_lean_audit() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m4 = data["M4_open_problem_3_and_sharp_pole_law"]
    assert m4["status"] == "PASS"
    assert m4["sharp_pole_sandwich_checks"] == 28
    assert all(row["B_at_lo_lt_1"] and row["B_at_up_ge_1"] for row in m4["sample_sharp_brackets"])
    audit = ROOT.joinpath("data", "lean_axioms_audit.txt").read_text(encoding="utf-8")
    assert "Classical.choice" not in audit
    assert "sorryAx" not in audit
    assert audit.count("depends on axioms:") == 22
