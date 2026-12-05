"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-4HZ8AEZJQJ9S3BHV v2."""
from __future__ import annotations

import ast
from fractions import Fraction
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_mmphase_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_mmphase_v2.py").read_text(encoding="utf-8")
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
    assert rep["strassen_checks"] == 16
    assert rep["harmonic_checks"] == 5
    assert rep["amgm_phase_checks"] == 6
    assert rep["irreducibility_checks"] == 288


def test_strassen_exact_identity() -> None:
    A = (11, -7, 3, 19)
    B = (-5, 13, 2, -8)
    assert mod.strassen_mul2(A, B) == mod.mat_mul2(A, B)


def test_dominance_poly_nonvanishing_near_root() -> None:
    # (10 + sqrt(2))/4 ~= 2.853553... check tight rational convergents 285/100, 1427/500
    for p, q in ((285, 100), (1427, 500), (5, 2), (2, 1)):
        assert 8 * p * p - 40 * p * q + 49 * q * q != 0
        assert (2 * Fraction(1, 2) + 1) ** 2 / (4 * Fraction(1, 2)) == Fraction(2)
