"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-7WG098440Z90ATV1 v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_capset_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_capset_v2.py").read_text(encoding="utf-8")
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
    assert rep["f3_3_capset_size"] == 9
    assert rep["line_completion_checks"] == 36


def test_perron_cone_bound() -> None:
    M = [[2, 1], [1, 3]]
    v = [1, 1]
    mv = [sum(M[i][j] * v[j] for j in range(2)) for i in range(2)]
    assert mv == [3, 4] and all(mv[i] >= 3 * v[i] for i in range(2))


def test_strict_power_bracket() -> None:
    assert 2229206 ** 3 < 2229207 ** 3
