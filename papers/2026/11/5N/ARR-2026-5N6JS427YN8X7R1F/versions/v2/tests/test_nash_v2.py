"""Exact-Q pytest suite + AST 0/0/0 gate for ARR-2026-5N6JS427YN8X7R1F v2."""
from __future__ import annotations

import ast
import pathlib
import sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_nash_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_nash_v2.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    banned_imports = 0
    banned = {"numpy", "scipy", "sympy", "torch", "pandas", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports += 1
    assert (float_lits, float_calls, banned_imports) == (0, 0, 0)


def test_verify_all_passes() -> None:
    rep = mod.verify_all()
    assert rep["status"] == "pass"
    assert rep["dmp_profiles_checked"] == 7
    assert rep["kite_reg1"] == "1/10"


def test_dmp_matching_pennies_exact_half() -> None:
    A = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    B = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
    _, _, r1, r2 = mod.dmp_half_nash(A, B, 0)
    assert r1 == Fraction(1, 2) and r2 == Fraction(0)


def test_one_fifth_strictly_below_one_third() -> None:
    assert Fraction(1, 5) < Fraction(1, 3)
    assert Fraction(1, 3) - Fraction(1, 5) == Fraction(2, 15)
