"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-7B10MGCZ808B4TNQ v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_freeprob_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_freeprob_v2.py").read_text(encoding="utf-8")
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
    assert rep["catalan_prefix"] == [1, 1, 2, 5, 14, 42]


def test_symplectic_self_commute() -> None:
    assert mod.symp_form((1, 1, 0), (1, 0, 1), (1, 1, 0), (1, 0, 1)) == 0


def test_order6_inversion() -> None:
    k2, k4, k6 = 3, -2, 7
    m4 = k4 + 2 * k2 * k2
    m6 = k6 + 6 * k4 * k2 + 5 * (k2 ** 3)
    assert m6 - 6 * m4 * k2 + 7 * (k2 ** 3) == k6
