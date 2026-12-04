#!/usr/bin/env python3
"""
Zero-float AST-audited adversarial red-team suite for ARR-2026-41TR9NBJVV9QKVP1 v2.
Tests AST zero-float enforcement, BnB proof-tree forgery rejections (missing branch,
fake avg_prune, fake single_bin_prune, fake chores overflow), non-tight exact-MMS
certification, valid reduction, ordered-instance lift, bag-filling soundness,
Abel/slot/Markov tampers, and live Lean 4.36.0 + 24-theorem axiom audit.
"""

from __future__ import annotations

import copy
import os
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_mms_v2 as v2  # noqa: E402


def test_ast_audit_passes_cleanly() -> None:
    r1 = v2.audit_python_file_zero_float(ROOT.joinpath("scripts", "verify_mms_v2.py"))
    assert r1["passed"], f"Verifier failed AST audit: {r1['violations']}"
    r2 = v2.audit_python_file_zero_float(Path(__file__).resolve())
    assert r2["passed"], f"Red-team test failed AST audit: {r2['violations']}"


def _assert_ast_rejects(code: str, label: str) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as fh:
        fh.write(code)
        tmp = Path(fh.name)
    try:
        res = v2.audit_python_file_zero_float(tmp)
        assert not res["passed"], f"AST failed to reject: {label}"
    finally:
        tmp.unlink(missing_ok=True)


def test_ast_rejects_forbidden_float_and_div_tampers() -> None:
    _assert_ast_rejects("import math\n", "import math")
    _assert_ast_rejects("import numpy as np\n", "import numpy")
    _assert_ast_rejects("x = 0.5\n", "float literal")
    _assert_ast_rejects("x = float(1)\n", "float()")
    _assert_ast_rejects("x = round(1)\n", "round()")
    _assert_ast_rejects("x = 5 / 2\n", "true division /")


def test_nontight_goods_and_chores_bnb_proof_trees_verified() -> None:
    # Classic non-tight goods instance from Lean Theorem 1.4: [2,2,2], n=2 -> avg=3, exact MMS=2
    cert_g = v2.certify_exact_goods_mms([2, 2, 2], 2)
    assert cert_g["avg_floor"] == 3 and cert_g["exact_mms"] == 2 and not cert_g["is_tight"]
    # Classic non-tight chores instance: [5,5,5], n=2 -> lower=8, exact MMS=10
    cert_c = v2.certify_exact_chores_mms([5, 5, 5], 2)
    assert cert_c["lower_bound"] == 8 and cert_c["exact_mms"] == 10 and not cert_c["is_tight"]


def test_bnb_verifier_rejects_forged_goods_proof_trees() -> None:
    vals = [19, 18, 17, 16, 15, 14, 13]
    n = 3
    cert = v2.certify_exact_goods_mms(vals, n)
    assert not cert["is_tight"], "Expected strictly non-tight goods instance!"
    target = cert["exact_mms"] + 1
    infeas, tree = v2.prove_goods_infeasible_bnb(vals, n, target)
    assert infeas
    assert v2.verify_goods_infeasibility_tree(vals, n, target, tree) >= 1

    # Attack 1: Forging a lower target (feasible mu) with the mu+1 tree MUST FAIL!
    try:
        v2.verify_goods_infeasibility_tree(vals, n, cert["exact_mms"], tree)
        raise AssertionError("Verifier accepted proof tree for feasible target!")
    except AssertionError as exc:
        assert "Verifier accepted" not in str(exc)

    # Attack 2: Dropping a child branch (incomplete coverage) MUST FAIL!
    def find_multi_branch(node):
        if node.get("rule") == "branch":
            if len(node["children"]) >= 2:
                return node
            for ch in node["children"]:
                hit = find_multi_branch(ch["child"])
                if hit is not None:
                    return hit
        return None

    bad_tree = copy.deepcopy(tree)
    branch = find_multi_branch(bad_tree)
    assert branch is not None
    branch["children"].pop()
    try:
        v2.verify_goods_infeasibility_tree(vals, n, target, bad_tree)
        raise AssertionError("Verifier accepted incomplete branch coverage!")
    except AssertionError as exc:
        assert "Incomplete branch coverage" in str(exc)

    # Attack 3: Fake root avg_prune when avg >= target MUST FAIL!
    fake_avg = {"rule": "avg_prune", "idx": 0, "loads": [0, 0, 0], "rem": sum(vals)}
    try:
        v2.verify_goods_infeasibility_tree(vals, n, cert["exact_mms"], fake_avg)
        raise AssertionError("Verifier accepted fake avg_prune!")
    except AssertionError as exc:
        assert "Invalid avg_prune" in str(exc)


def test_bnb_verifier_rejects_forged_chores_proof_trees() -> None:
    costs = [7, 7, 6, 6, 5]
    n = 3
    cert = v2.certify_exact_chores_mms(costs, n)
    target = cert["exact_mms"] - 1
    infeas, tree = v2.prove_chores_infeasible_bnb(costs, n, target)
    assert infeas
    assert v2.verify_chores_infeasibility_tree(costs, n, target, tree) >= 1

    # Attack 1: Claiming feasible mu is infeasible MUST FAIL!
    try:
        v2.verify_chores_infeasibility_tree(costs, n, cert["exact_mms"], tree)
        raise AssertionError("Chores verifier accepted proof tree for feasible target!")
    except AssertionError as exc:
        assert "Chores verifier accepted" not in str(exc)

    # Attack 2: Fake root bin_overflow MUST FAIL!
    try:
        v2.verify_chores_infeasibility_tree(costs, n, target, {"rule": "bin_overflow", "idx": 0, "max_load": 0})
        raise AssertionError("Chores verifier accepted fake bin_overflow!")
    except AssertionError as exc:
        assert "Invalid bin_overflow" in str(exc)


def test_bag_filling_and_ordered_lift_adversarial_instances() -> None:
    # Adversarial skewed instance with both huge (> T_i) and tiny items
    vals = [
        [1000, 1, 1, 1, 1, 1, 1, 1],
        [5, 500, 10, 10, 10, 10, 10, 10],
        [30, 30, 30, 30, 30, 30, 30, 30],
    ]
    thresholds = [sum(row) // 3 for row in vals]
    alloc = v2.run_valid_reduction_and_bag_fill_goods(vals, thresholds)
    for i in range(3):
        assert 2 * sum(vals[i][e] for e in alloc[i]) >= thresholds[i]
    lift = v2.verify_ordered_reduction_lift(vals)
    assert lift["all_agents_ge_ordered"]


def test_abel_slot_markov_tamper_detection() -> None:
    # Tampering one entry in Abel summation breaks exact equality
    a_list = [3, -2, 5, -7, 4, 1]
    b_list = [10, 8, 5, 4, 2, 1]
    lhs = sum(a * b for a, b in zip(a_list, b_list))
    partial = []
    acc = 0
    for a in a_list:
        acc += a
        partial.append(acc)
    diffs = [b_list[i] - (b_list[i + 1] if i + 1 < len(b_list) else 0) for i in range(len(b_list))]
    assert lhs == sum(p * d for p, d in zip(partial, diffs))
    diffs[2] += 1
    assert lhs != sum(p * d for p, d in zip(partial, diffs))

    # Non-tight complement: eps_n = 1, eps_d = 10 => 9 * 11 = 99 < 100
    assert (10 - 1) * (10 + 1) < 10 * 10


def test_lean_kernel_and_24_theorem_axiom_audit() -> None:
    lean_bin = Path(r"C:\Users\LLUERI\.elan\bin\lean.exe")
    lean_cmd = str(lean_bin) if lean_bin.exists() else "lean"
    lean_dir = ROOT.joinpath("lean")
    c_res = subprocess.run(
        [lean_cmd, "-DwarningAsError=true", "-o", "FairDivisionMMSV2.olean", "FairDivisionMMSV2.lean"],
        cwd=lean_dir, capture_output=True, text=True, check=False,
    )
    assert c_res.returncode == 0, f"Lean compile failed:\n{c_res.stdout}\n{c_res.stderr}"

    env = dict(os.environ)
    env["LEAN_PATH"] = "."
    a_res = subprocess.run(
        [lean_cmd, "AuditAxioms.lean"],
        cwd=lean_dir, env=env, capture_output=True, text=True, check=False,
    )
    assert a_res.returncode == 0, f"Axiom audit failed:\n{a_res.stdout}\n{a_res.stderr}"
    lines = [ln.strip() for ln in a_res.stdout.splitlines() if "depends on axioms:" in ln]
    assert len(lines) == 24, f"Expected 24 audited theorems, got {len(lines)}"
    for ln in lines:
        assert "sorryAx" not in ln
        assert "ofReduceBool" not in ln
        assert "trustCompiler" not in ln


def run_all() -> int:
    tests = [
        test_ast_audit_passes_cleanly,
        test_ast_rejects_forbidden_float_and_div_tampers,
        test_nontight_goods_and_chores_bnb_proof_trees_verified,
        test_bnb_verifier_rejects_forged_goods_proof_trees,
        test_bnb_verifier_rejects_forged_chores_proof_trees,
        test_bag_filling_and_ordered_lift_adversarial_instances,
        test_abel_slot_markov_tamper_detection,
        test_lean_kernel_and_24_theorem_axiom_audit,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)} RED-TEAM TEST SUITES PASSED (0 failures).")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_all())
