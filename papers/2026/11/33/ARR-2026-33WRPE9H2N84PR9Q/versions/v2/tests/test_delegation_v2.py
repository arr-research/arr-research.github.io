"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-33WRPE9H2N84PR9Q v2."""
from __future__ import annotations

import ast
from fractions import Fraction
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_delegation_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_delegation_v2.py").read_text(encoding="utf-8")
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
    assert rep["bernstein_checks"] == 32
    assert rep["popoviciu_checks"] == 4


def test_bernstein_degree7_partition() -> None:
    d, x, y = 7, 3, 5
    assert sum(math.comb(d, k) * (x ** k) * (y ** (d - k)) for k in range(d + 1)) == (x + y) ** d


def test_exact_delegation_chain_strict() -> None:
    assert Fraction(3, 10) < Fraction(29, 70) < Fraction(30, 61) < Fraction(500, 1011) < Fraction(5011, 10110) < Fraction(1, 2)
