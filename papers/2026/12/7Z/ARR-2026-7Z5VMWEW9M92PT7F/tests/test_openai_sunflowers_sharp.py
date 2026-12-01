from __future__ import annotations

import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT.joinpath("src", "verify_openai_sunflowers_sharp.py")
CERT = ROOT.joinpath("data", "openai_sunflowers_sharp_certs.json")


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


def test_confocal_ellipse_and_2d_strip() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m1 = data["M1_2d_strip_and_confocal_ellipse"]
    assert m1["status"] == "PASS"
    assert m1["speedup_floor_by_r"]["100"] >= 100
    assert m1["confocal_ellipse_grid_checks"] >= 200
    assert m1["inscribed_rect_squared_area_ratio"] == "4/3"


def test_parity_split_lemma82_and_lean_audit() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m3 = data["M3_exact_parity_split_lemma82_and_frobenius"]
    assert m3["status"] == "PASS"
    assert m3["even_n60_compression_ratio_floor"] >= 400
    assert m3["exact_parity_split_lemma82_checks"] >= 3000
    audit = ROOT.joinpath("data", "lean_axioms_audit.txt").read_text(encoding="utf-8")
    assert "sorryAx" not in audit
    assert "Classical.choice" not in audit
    assert audit.count("depends on axioms:") == 8
