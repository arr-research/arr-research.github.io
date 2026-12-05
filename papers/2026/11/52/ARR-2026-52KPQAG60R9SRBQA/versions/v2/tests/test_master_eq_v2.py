"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-52KPQAG60R9SRBQA v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_master_eq_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_master_eq_v2.py").read_text(encoding="utf-8")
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
    assert rep["convolution_checks"] == 12
    assert rep["secular_checks"] == 50
    assert rep["trace_steps"] == 12


def test_cauchy_convolution_composition() -> None:
    p = [3, -1, 2]
    q = [-2, 1]
    pq = mod.poly_mul(p, q)
    seq = lambda n: n ** 3 - 2 * n + 1
    for t in range(6):
        assert mod.apply_poly(pq, seq, t) == mod.apply_poly(p, lambda s: mod.apply_poly(q, seq, s), t)


def test_secular_double_root_annihilation() -> None:
    r = 3
    assert mod.apply_poly([r * r, -2 * r, 1], lambda n: n * (r ** n), 5) == 0
