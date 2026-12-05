from __future__ import annotations

import ast
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT.joinpath("src", "verify_openai_sunflowers_sharp.py")
CERT = ROOT.joinpath("data", "verification_report.json")
AUDIT = ROOT.joinpath("data", "lean_axioms_audit.txt")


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
    assert m1["speedup_floor_by_r"] == {"4": 0, "10": 3, "20": 4, "50": 32, "100": 161}
    assert m1["rho_boost_floor_by_r"] == {"4": 1, "10": 2, "20": 2, "50": 8, "100": 19}
    assert m1["confocal_pythagorean_boundary_checks"] == 225
    assert m1["confocal_exact_grid_checks"] == 495
    assert m1["inscribed_rect_squared_area_ratio"] == "4/3"


def test_equality_filter_and_behrend() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m2 = data["M2_equality_filter_and_behrend"]
    assert m2["status"] == "PASS"
    assert m2["matching_pairs_checked"] == 1360
    assert m2["behrend_modulus_sharpness_checks"] == 252
    assert m2["young_alpha_99_100_coeff"] == "25/99"


def test_parity_split_prime_power_and_frobenius() -> None:
    data = json.loads(CERT.read_text(encoding="utf-8"))
    m3 = data["M3_exact_parity_split_lemma82_and_frobenius"]
    assert m3["status"] == "PASS"
    assert m3["n_range_verified"] == "1..60"
    assert m3["failure_witness_checks"] == 60
    assert m3["prime_power_instantiation_checks"] == 60
    assert m3["even_n60_int_ratio_floor"] == 412
    assert m3["even_n60_pp_ratio_floor"] == 410
    assert m3["frobenius_prime_powers_checked"] == 18
    assert m3["frobenius_binomial_checks"] == 263
    assert len(m3["threshold_table_n1_to_20_plus"]) == 22


def test_lean_axiom_audit_zero_choice_zero_sorry() -> None:
    audit = AUDIT.read_text(encoding="utf-8")
    assert "sorryAx" not in audit
    assert "Classical.choice" not in audit
    expected_theorems = [
        "OpenAISunflowersSharpExt.trapezoid_quadratic_semiperimeter_bound",
        "OpenAISunflowersSharpExt.confocal_ellipse_exact_characterization",
        "OpenAISunflowersSharpExt.optimal_strip_margin_inscribed_rectangle",
        "OpenAISunflowersSharpExt.weighted_young_split_tradeoff",
        "OpenAISunflowersSharpExt.f2_xor_perfect_matching_universal",
        "OpenAISunflowersSharpExt.behrend_sphere_broadcast_rigidity_and_modulus_sharpness",
        "OpenAISunflowersSharpExt.lemma82_majority_winner_200x_sharp_threshold",
        "OpenAISunflowersSharpExt.lemma82_exact_parity_split_sharp_thresholds",
        "OpenAISunflowersSharpExt.lemma82_prime_power_instantiation_n1_to_20",
        "OpenAISunflowersSharpExt.lemma81_remaining_degree_degeneration_and_frobenius",
    ]
    for thm in expected_theorems:
        assert thm in audit, f"Missing theorem in audit: {thm}"
