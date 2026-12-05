"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-5G4EGTRH2N9FGTXD v2."""
from __future__ import annotations

import ast
from fractions import Fraction
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_swap_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_swap_v2.py").read_text(encoding="utf-8")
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
    assert rep["energy_checks"] == 12
    assert rep["perron_checks"] == 4


def test_adjugate_perron_exact() -> None:
    D, a, b = 13, 4, 7
    v1, v2 = b, D - a
    assert a * v1 + b * v2 == D * v1
    assert (D - a) * v1 + (D - b) * v2 == D * v2


def test_mercator_margin_exact() -> None:
    assert Fraction(23581, 34020) < Fraction(11, 15)
    assert Fraction(4, 15) > Fraction(1, 16)
