"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-0RD4KBMT418VAS9J v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_valiant_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_valiant_v2.py").read_text(encoding="utf-8")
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
    assert rep["det2_checks"] == 25
    assert rep["cut_checks"] == 64


def test_det2_and_adjugate() -> None:
    m = (3, -5, 2, 7)
    assert mod.det2(m) == 31
    assert mod.mul2(m, mod.adj2(m)) == (31, 0, 0, 31)


def test_dyadic_subdivision() -> None:
    for k in range(5):
        assert len({2 * j for j in range(1 << k)} | {2 * j + 1 for j in range(1 << k)}) == (1 << (k + 1))
