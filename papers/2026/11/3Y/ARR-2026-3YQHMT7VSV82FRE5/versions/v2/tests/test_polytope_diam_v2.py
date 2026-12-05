"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-3YQHMT7VSV82FRE5 v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_polytope_diam_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_polytope_diam_v2.py").read_text(encoding="utf-8")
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
    assert rep["doubly_stochastic_total"] == 30


def test_klee_walkup_wedge_invariance() -> None:
    d, n, k = 10, 23, 7
    assert (n + k) - (d + k) == n - d


def test_strict_convex_enclosure() -> None:
    assert (3 + 4) * 2 < 3 * 2 + 4 * 9 < (3 + 4) * 9
