"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-0AP007VWQM9T0879 v2."""
from __future__ import annotations

import ast
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_koszul_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_koszul_v2.py").read_text(encoding="utf-8")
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
    assert rep["koszul_checks"] == 6
    assert rep["euler_checks"] == 8


def test_eulerian_rows_match_factorials() -> None:
    for n in range(1, 8):
        assert sum(mod.eulerian(n, k) for k in range(n)) == math.factorial(n)


def test_farkas_dual_witness() -> None:
    A = [[1, 2], [2, 4], [-1, -2]]
    w = [2, -1, 0]
    z = [1, 0, 0]
    assert all(sum(w[i] * A[i][j] for i in range(3)) == 0 for j in range(2))
    assert sum(w[i] * z[i] for i in range(3)) != 0
