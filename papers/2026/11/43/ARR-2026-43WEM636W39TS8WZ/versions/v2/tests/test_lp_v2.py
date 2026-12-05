"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-43WEM636W39TS8WZ v2."""
from __future__ import annotations

import ast
import pathlib
import sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_lp_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_lp_v2.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    banned_imports = 0
    banned = {"numpy", "scipy", "sympy", "torch", "pandas", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports += 1
    assert (float_lits, float_calls, banned_imports) == (0, 0, 0)


def test_verify_all_passes() -> None:
    rep = mod.verify_all()
    assert rep["status"] == "pass"
    assert rep["lp_optimal_value"] == "9"
    assert rep["duality_gap"] == "0"
    assert rep["farkas_cert_dot"] == "-1"


def test_weak_duality_suboptimal_primal() -> None:
    A = [[Fraction(1), Fraction(1)], [Fraction(2), Fraction(1)], [Fraction(0), Fraction(1)]]
    c = [Fraction(3), Fraction(2)]
    b = [Fraction(4), Fraction(5), Fraction(3)]
    x_sub = [Fraction(2), Fraction(1)]
    y_star = [Fraction(1), Fraction(1), Fraction(0)]
    assert all(xi >= 0 for xi in x_sub)
    assert all(mod.dot(row, x_sub) <= bi for row, bi in zip(A, b))
    assert all(yi >= 0 for yi in y_star)
    assert all(sum(y_star[i] * A[i][j] for i in range(len(A))) >= c[j] for j in range(len(c)))
    assert mod.dot(c, x_sub) == Fraction(8) <= mod.dot(b, y_star) == Fraction(9)


def test_contraction_factor_monotonic() -> None:
    for k in range(1, 11):
        assert Fraction(1, 2) ** (k + 1) < Fraction(1, 2) ** k
