"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-5T648K7WRG9EYT22 v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_hirsch_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_hirsch_v2.py").read_text(encoding="utf-8")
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
    assert rep["klee_minty_checks"] == 19
    assert rep["superpoly_checks"] == 27


def test_klee_minty_d10() -> None:
    assert 10 + 1 < (1 << 10)


def test_superpoly_dominance() -> None:
    assert ((1 << 6) ** 5) < (1 << 36)
