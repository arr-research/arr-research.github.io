import ast
import hashlib
import json
from pathlib import Path
import sys

WORK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK / "src"))

import verify_ov83_motzkin as vm


def test_zero_float_ast_audit() -> None:
    src_path = WORK / "src" / "verify_ov83_motzkin.py"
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
    pinned_path = WORK / "data" / "ov83_verification_results.json"
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    live = vm.run_all()
    assert live == pinned
    payload = json.dumps(live, indent=2, sort_keys=True)
    sha16 = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    assert sha16 == "3ff02e0309367ca4"


def test_core_theorems_and_cartier_certificates() -> None:
    data = json.loads((WORK / "data" / "ov83_verification_results.json").read_text(encoding="utf-8"))
    assert data["kummer_unbounded_all_ok"] is True
    assert data["trinomial_bridge_ok"] is True
    m8 = data["mod8_results"]
    assert m8["pair_count_formula_ok"] is True
    assert m8["master_A_mod8_ok"] is True
    assert m8["master_B_mod8_ok"] is True
    assert m8["duality_3c_mod8_ok"] is True
    assert m8["shift_4_mod8_ok"] is True
    assert m8["tetrachotomy_all_odd_b_c_ok"] is True
    assert m8["odd_b_even_c_zero_v2_ok"] is True

    p3 = data["p2_classification"]["3"]
    assert p3["avoiding_classes"] == []
    assert p3["non_avoiding_count"] == 6
    assert p3["max_minimal_witness"] == [4, 14]

    p5 = data["p2_classification"]["5"]
    assert p5["avoiding_classes"] == [1, 18, 23]
    assert p5["non_avoiding_count"] == 17
    assert p5["max_minimal_witness"] == [6, 224]
    assert all(
        c["crosscheck_0_to_250_ok"]
        and not c["hits_zero_p2"]
        and c["independent_certificate_audit_ok"]
        for c in p5["avoiding_certificates"]
    )

    p7 = data["p2_classification"]["7"]
    assert p7["avoiding_classes"] == [5, 12, 19, 25]
    assert p7["non_avoiding_count"] == 38
    assert p7["max_minimal_witness"] == [20, 832]
    assert all(
        c["crosscheck_0_to_250_ok"]
        and not c["hits_zero_p2"]
        and c["independent_certificate_audit_ok"]
        for c in p7["avoiding_certificates"]
    )


def test_lean_axioms_audit_clean() -> None:
    audit_path = WORK / "data" / "lean_axioms_audit.txt"
    text = audit_path.read_text(encoding="utf-8")
    assert "sorryAx" not in text
    assert "error" not in text.lower()
    expected = [
        "'OV83.pow_ge_succ' depends on axioms: [propext, Quot.sound]",
        "'OV83.zero_borrow_kummer_bound' depends on axioms: [propext, Quot.sound]",
        "'OV83.odd_sq_mod8' depends on axioms: [propext, Quot.sound]",
        "'OV83.cubic_cancellation_mod8' depends on axioms: [propext, Quot.sound]",
        "'OV83.duality_square_mod8' depends on axioms: [propext, Quot.sound]",
        "'OV83.mod8_tetrachotomy_typeI' depends on axioms: [propext, Classical.choice, Quot.sound]",
        "'OV83.mod8_tetrachotomy_typeII' depends on axioms: [propext, Classical.choice, Quot.sound]",
        "'OV83.mod2_parity_law' depends on axioms: [propext, Quot.sound]",
        "'OV83.cartier_degree_closure' depends on axioms: [propext, Classical.choice, Quot.sound]",
        "'OV83.witness_p3_all6_nonavoiding' does not depend on any axioms",
        "'OV83.witness_kummer_sharp_examples' does not depend on any axioms",
    ]
    for line in expected:
        assert line in text
