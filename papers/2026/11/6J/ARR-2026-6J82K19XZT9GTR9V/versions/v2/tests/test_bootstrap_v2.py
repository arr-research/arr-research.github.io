"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-6J82K19XZT9GTR9V v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_bootstrap_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_bootstrap_v2.py").read_text(encoding="utf-8")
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
    assert rep["diag_percolated"] is True
    assert rep["tower_values"] == [1, 2, 4, 16, 65536]


def test_halfspace_unique_entry() -> None:
    # Outside {x0 <= 3} at x = (4, 2, -1), only (-1, 0, 0) enters {x0 <= 3}
    x = (4, 2, -1)
    entries = []
    for c in range(3):
        for delta in (-1, 1):
            y = list(x)
            y[c] += delta
            if y[0] <= 3:
                entries.append((c, delta))
    assert entries == [(0, -1)]


def test_tower_strict_growth() -> None:
    t = 1
    for _ in range(4):
        assert t < (1 << t)
        t = 1 << t
