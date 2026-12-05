"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-06KPNWVHZG9PVRQA v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_introots_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_introots_v2.py").read_text(encoding="utf-8")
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
    assert rep["factor_div_checks"] == 270
    assert rep["graeffe_checks"] == 39


def test_graeffe_root_squares() -> None:
    p = [-6, 11, -6, 1]  # roots 1, 2, 3 -> squared roots 1, 4, 9
    pe, po = p[0::2], p[1::2]
    for r in (1, 2, 3):
        t = r * r
        assert mod.eval_poly(pe, t) ** 2 - t * (mod.eval_poly(po, t) ** 2) == 0


def test_pellet_exclusion() -> None:
    assert abs(-6 * 100 + 11 * 10 - 6) < abs(1000)
    assert mod.eval_poly([-6, 11, -6, 1], 10) != 0
