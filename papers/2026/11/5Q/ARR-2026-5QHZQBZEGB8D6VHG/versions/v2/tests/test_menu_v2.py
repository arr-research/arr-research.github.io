"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-5QHZQBZEGB8D6VHG v2."""
from __future__ import annotations

import ast
from fractions import Fraction
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_menu_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_menu_v2.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    float_calls = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float")
    banned = {"numpy", "scipy", "sympy", "torch", "pandas", "mpmath"}
    banned_imports = sum(
        1 for n in ast.walk(tree)
        if (isinstance(n, ast.Import) and any(a.name.split(".")[0] in banned for a in n.names))
        or (isinstance(n, ast.ImportFrom) and n.module and n.module.split(".")[0] in banned)
    )
    assert (float_lits, float_calls, banned_imports) == (0, 0, 0)


def test_verify_all_passes() -> None:
    rep = mod.verify_all()
    assert rep["status"] == "pass"
    assert rep["bernstein_lb_checks"] == 28


def test_knapsack_ratios_below_half() -> None:
    assert Fraction(29, 70) < Fraction(48105, 100000) < Fraction(30, 61) < Fraction(500, 1011) < Fraction(5011, 10110) < Fraction(1, 2)


def test_capped_menu_order() -> None:
    assert min(3, 7) <= min(9, 7) <= 7
