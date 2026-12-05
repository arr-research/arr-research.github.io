"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-2ARNEBQZT19X0R7E v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_diameter_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_diameter_v2.py").read_text(encoding="utf-8")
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
    assert rep["pair_checks"] == 25
    assert rep["para_checks"] == 4


def test_variance_hull_exact_equality() -> None:
    seq = [3, -1, 5, 2, -4]
    n, S = len(seq), sum(seq)
    assert sum((n * x - S) ** 2 for x in seq) == n * (n * sum(x * x for x in seq) - S * S)


def test_sqrt3_strict_below_two() -> None:
    for D in (1, 10, 999):
        assert 3 * D * D < 4 * D * D
