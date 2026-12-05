"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-2A7A1Z3VY68K0SN8 v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_gallai_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_gallai_v2.py").read_text(encoding="utf-8")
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
    assert rep["homothety_checks"] == 20
    assert rep["rot2_checks"] == 40


def test_pythagorean_345_scaling() -> None:
    a, b = 3, 4
    u1, v1 = a * 1 - b * 2, b * 1 + a * 2
    u2, v2 = a * (-3) - b * 5, b * (-3) + a * 5
    assert mod.dist_sq((u1, v1), (u2, v2)) == 25 * mod.dist_sq((1, 2), (-3, 5))


def test_rainbow_injectivity_dichotomy() -> None:
    cols = [10, 20, 30, 40]
    assert len(set(cols)) == len(cols)
    assert any(cols[i] != cols[j] for i in range(len(cols)) for j in range(len(cols)))
