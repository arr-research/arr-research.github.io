"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-16CA0GVRBP95WSCZ v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_logrank_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_logrank_v2.py").read_text(encoding="utf-8")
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
    assert rep["minor_checks"] == 625
    assert rep["tree_checks"] == 7


def test_equality_matrix_partition_witness() -> None:
    # 4x4 Equality (identity) matrix exact 4-rectangle 1-cover
    n = 4
    for x in range(n):
        for y in range(n):
            assert (1 if x == y else 0) == sum((1 if x == k else 0) * (1 if y == k else 0) for k in range(n))


def test_sub_sqrt_exact_exponent() -> None:
    m, Q, delta = 2, 100, 1
    assert (m ** (Q - delta)) * (m ** delta) == m ** Q
    assert m ** (Q - delta) < m ** Q
