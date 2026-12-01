import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src" / "verify_conjecture_c_sharp_ext.py"
CERT = ROOT / "data" / "conjecture_c_sharp_ext_certs.json"


def test_ast_zero_float_and_div() -> None:
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    float_calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]
    divs = [n for n in ast.walk(tree) if isinstance(n, ast.Div)]
    assert len(floats) == 0 and len(float_calls) == 0 and len(divs) == 0


def test_script_runs_and_deterministic_sha() -> None:
    r1 = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    assert "OVERALL: ALL PASS" in r1.stdout
    b1 = CERT.read_bytes()
    h1 = hashlib.sha256(b1).hexdigest()
    r2 = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    assert "OVERALL: ALL PASS" in r2.stdout
    b2 = CERT.read_bytes()
    h2 = hashlib.sha256(b2).hexdigest()
    assert b1 == b2 and h1 == h2


def test_all_four_modules_pass() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    assert data["overall"] == "ALL PASS"
    assert len(data["M1_riad_q5_odd_primes"]) == 6
    assert data["M2_p2_extraspecial_2_1_4_minus"]["order"] == 32
    assert data["M2_p2_extraspecial_2_1_4_minus"]["Q_zeros_minus_type"] == 6
    assert data["M3_universal_le24_exclusion_and_minimality"]["excluded_orders_2_to_24"] == 23
    assert data["M3_universal_le24_exclusion_and_minimality"]["order_reduction_floor"] == 2166998
    assert len(data["M4_q7_infinite_family"]) == 8


def test_lean_axiom_audit_clean() -> None:
    audit = (ROOT / "data" / "lean_axioms_audit.txt").read_text(encoding="utf-8")
    assert "sorryAx" not in audit
    assert "Classical.choice" not in audit
    for name in (
        "covering_union_bound_min_6_factors",
        "c5xc5_and_cqxq_covering_exact",
        "p_part_obstructions_general_dim",
        "mod24_exponent_two_all_divisors",
        "universal_order_le_24_covering_obstruction",
        "extraspecial_2_1_4_minus_order5_aut_cert",
        "exact_order_degree_and_min_primes_cert",
    ):
        assert name in audit
