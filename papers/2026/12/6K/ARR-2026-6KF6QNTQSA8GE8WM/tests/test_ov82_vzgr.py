import ast
import hashlib
import json
from pathlib import Path
import sys

WORK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK / "src"))

import verify_ov82_vzgr as vzgr


def test_zero_float_ast_audit() -> None:
    src_path = WORK / "src" / "verify_ov82_vzgr.py"
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    float_lits = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    float_calls = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "float"
    ]
    bad_imports = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
        and any(
            (alias.name if isinstance(node, ast.Import) else (node.module or "")).startswith(m)
            for m in ("math", "numpy", "scipy", "sympy", "mpmath")
            for alias in (node.names if isinstance(node, ast.Import) else [ast.alias(name="")])
        )
    ]
    assert (len(float_lits), len(float_calls), len(bad_imports)) == (0, 0, 0)


def test_live_matches_pinned_json_and_sha() -> None:
    pinned_path = WORK / "data" / "ov82_verification_results.json"
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    live = vzgr.run_all()
    assert live == pinned
    payload = json.dumps(live, indent=2, sort_keys=True)
    sha16 = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    assert sha16 == "4f5877b1ee87ac35"


def test_core_theorems_and_censuses() -> None:
    data = json.loads((WORK / "data" / "ov82_verification_results.json").read_text(encoding="utf-8"))
    assert data["self_dual_even_deficit_3_to_19_ok"] is True
    assert data["odd_primes_zero_palindromic_ge3"] is True
    assert data["all_padic_obstructions_ok"] is True
    assert data["palindromic_odd_zero_ge5_up_to_39"] is True
    assert data["palindromic_even_zero_ge4_6_to_38"] is True
    assert data["s3_d2_hits_up_to_400"] == []
    assert data["s4_pal_d3_exact_4r2_minus_1_match"] is True
    assert len(data["s4_pal_d3_up_to_1001"]["adjacent"]) == 14
    assert data["s4_pal_d3_up_to_1001"]["non_adjacent"] == []
    assert data["s5_pal_d4_hits_6_to_1000"] == []
    assert data["composite_mod3_3weight_family_odd_m_3_to_99_ok"] is True
    assert data["n24_witness_deficit"] == 1
    even_gammas = [(e["n"], e["gamma"]) for e in data["even_gamma_2_to_24"]]
    assert even_gammas == [
        (2, 0), (4, 0), (6, 0), (8, 1), (10, 0), (12, 0),
        (14, 2), (16, 0), (18, 0), (20, 1), (22, 0), (24, 1),
    ]
    odd_gammas = [(e["n"], e["gamma"]) for e in data["odd_gamma_3_to_23"]]
    assert odd_gammas == [
        (3, 1), (5, 1), (7, 1), (9, 1), (11, 1), (13, 1),
        (15, 3), (17, 1), (19, 1), (21, 1), (23, 1),
    ]
    pal_odd_hits = [
        (e["n"], e["palindromic_ge3_count"], e["min_support_size"])
        for e in data["palindromic_odd_3_to_39"]
        if e["palindromic_ge3_count"] > 0
    ]
    assert pal_odd_hits == [(15, 2, 4), (35, 2, 4)]


def test_lean_axioms_audit_clean() -> None:
    audit_path = WORK / "data" / "lean_axioms_audit.txt"
    text = audit_path.read_text(encoding="utf-8")
    assert "sorryAx" not in text
    assert "error" not in text.lower()
    expected_theorems = [
        ("OV82.adj_triple_d2_impossible", "[propext, Quot.sound]"),
        ("OV82.deficit3_adj_peak_criterion", "[propext, Quot.sound]"),
        ("OV82.deficit3_adj_family_binom", "[propext, Quot.sound]"),
        ("OV82.deficit4_5weight_unimodal_step", "[propext, Quot.sound]"),
        ("OV82.deficit4_5weight_adj_ratio_lt_one", "[propext, Quot.sound]"),
        ("OV82.deficit4_5weight_db1_impossible", "[propext, Quot.sound]"),
        ("OV82.composite_mod3_3weight_identity", "[propext, Quot.sound]"),
        ("OV82.ballot_diff_identity", "[propext, Quot.sound]"),
        ("OV82.witness_n24_deficit1", "[propext]"),
        ("OV82.witness_n14_n15_deficit", "[propext]"),
    ]
    for name, axioms in expected_theorems:
        assert f"'{name}' depends on axioms: {axioms}" in text
