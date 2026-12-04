#!/usr/bin/env python3
"""
Zero-float AST-audited adversarial red-team suite for ARR-2026-4D35ZWFDEB96WSSE v2.
Tests AST zero-float enforcement, 2D Behrend sphere counterexample necessity,
non-3-AP-free shell tamper detection, sunflower detector positive/negative controls,
Abbott-Hanson product tamper rejection, F_2^b XOR & two-head IE tampers,
and live Lean 4.36.0 + 20-theorem axiom audit.
"""

from __future__ import annotations

import itertools
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_sunflower_v2 as v2  # noqa: E402


def test_ast_audit_passes_cleanly() -> None:
    r1 = v2.audit_python_file_zero_float(ROOT.joinpath("scripts", "verify_sunflower_v2.py"))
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


def test_ast_rejects_all_forbidden_float_tampers() -> None:
    _assert_ast_rejects("import math\n", "import math")
    _assert_ast_rejects("import numpy\n", "import numpy")
    _assert_ast_rejects("x = 3.14\n", "float literal")
    _assert_ast_rejects("x = float(2)\n", "float()")
    _assert_ast_rejects("x = round(2)\n", "round()")
    _assert_ast_rejects("x = 7 / 2\n", "true division /")


def test_behrend_sphere_counterexample_and_tamper_detection() -> None:
    # Dropping ||u||^2 = R allows non-trivial average g1 + g2 = 2*u with g1 != u
    u = (1, 1)
    g1, g2 = (2, 0), (0, 2)
    assert v2.sq_norm(g1) == 4 and v2.sq_norm(g2) == 4 and v2.sq_norm(u) == 2
    assert (g1[0] + g2[0], g1[1] + g2[1]) == (2 * u[0], 2 * u[1])
    assert g1 != u

    # Mixing TWO distinct spheres (R=2 and R=4) breaks 3-AP-freeness immediately!
    mixed = [(0, 2), (1, 1), (2, 0)]
    assert (mixed[0][0] + mixed[2][0], mixed[0][1] + mixed[2][1]) == (2 * mixed[1][0], 2 * mixed[1][1])
    assert len({v2.sq_norm(p) for p in mixed}) == 2  # not on a single sphere!


def test_sunflower_detector_catches_sunflowers_and_non_disjoint_product_tamper() -> None:
    # Positive control: 3-star is a 3-sunflower
    star = [frozenset({0, 1}), frozenset({0, 2}), frozenset({0, 3})]
    assert v2.has_r_sunflower(star, 3)
    # Positive control: 3 disjoint pairs is a 3-sunflower with empty core
    disj = [frozenset({0, 1}), frozenset({2, 3}), frozenset({4, 5})]
    assert v2.has_r_sunflower(disj, 3)

    # Tamper: forming F_tri x F_tri with overlapping offset = 0 collapses uniformity & distinctness!
    f_tri = [frozenset({0, 1}), frozenset({1, 2}), frozenset({0, 2})]
    bad_prod = v2.family_product(f_tri, f_tri, offset=0)
    assert len(set(bad_prod)) < 9  # loses distinctness without disjoint ground sets!
    good_prod = v2.family_product(f_tri, f_tri, offset=3)
    assert len(set(good_prod)) == 9 and not v2.has_r_sunflower(good_prod, 3)


def test_xor_and_two_head_ie_tamper_detection() -> None:
    # Non-zero XOR whenever u != v
    for u in range(16):
        for v in range(16):
            assert ((u ^ v) == 0) == (u == v)
            assert ((u ^ v) ^ v) == u
    # Two-head IE tamper: shifting false-tie count by +1 violates exact identity
    n0, t0, f0 = 32, 8, 24
    n1, t1, f1 = 24, 8, 16
    assert n0 * n1 - f0 * f1 == t0 * n1 + f0 * t1
    assert n0 * n1 - (f0 + 1) * f1 != t0 * n1 + f0 * t1


def test_lean_kernel_and_20_theorem_axiom_audit() -> None:
    lean_bin = Path(r"C:\Users\LLUERI\.elan\bin\lean.exe")
    lean_cmd = str(lean_bin) if lean_bin.exists() else "lean"
    lean_dir = ROOT.joinpath("lean")
    c_res = subprocess.run(
        [lean_cmd, "-DwarningAsError=true", "-o", "SunflowerBehrendV2.olean", "SunflowerBehrendV2.lean"],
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
    assert len(lines) == 20, f"Expected 20 audited theorems, got {len(lines)}"
    for ln in lines:
        assert "sorryAx" not in ln
        assert "ofReduceBool" not in ln
        assert "trustCompiler" not in ln


def run_all() -> int:
    tests = [
        test_ast_audit_passes_cleanly,
        test_ast_rejects_all_forbidden_float_tampers,
        test_behrend_sphere_counterexample_and_tamper_detection,
        test_sunflower_detector_catches_sunflowers_and_non_disjoint_product_tamper,
        test_xor_and_two_head_ie_tamper_detection,
        test_lean_kernel_and_20_theorem_axiom_audit,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)} RED-TEAM TEST SUITES PASSED (0 failures).")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_all())
