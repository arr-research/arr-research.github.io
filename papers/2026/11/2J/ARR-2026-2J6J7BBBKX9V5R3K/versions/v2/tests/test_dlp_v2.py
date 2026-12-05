"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-2J6J7BBBKX9V5R3K v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_dlp_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_dlp_v2.py").read_text(encoding="utf-8")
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
    assert rep["sl2_checks"] == 16
    assert rep["frobenius_checks"] == 49


def test_bezout_composite_406901() -> None:
    a, m, b = 17, 406901, 9876
    u = pow(a, -1, m)
    assert (a * (u * b)) % m == b % m


def test_moore_det_factorization() -> None:
    a, b, q = 3, 5, 4
    assert a * (b ** (q + 1)) - b * (a ** (q + 1)) == (a * b) * (b ** q - a ** q)
