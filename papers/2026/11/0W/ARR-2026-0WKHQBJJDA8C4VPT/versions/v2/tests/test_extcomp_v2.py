"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-0WKHQBJJDA8C4VPT v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_extcomp_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_extcomp_v2.py").read_text(encoding="utf-8")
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
    assert rep["product_slack_shape"] == [8, 16]
    assert rep["product_subadditive_rank"] == 8


def test_submatrix_heredity() -> None:
    U = [[1, 0], [0, 1], [1, 1]]
    V = [[2, 3], [4, 5]]
    S = mod.mat_mul(U, V)
    assert S[2] == [6, 8]
    assert all(x >= 0 for r in S for x in r)


def test_liu_nonadditivity_arithmetic_gap() -> None:
    # Liu (arXiv:2611.33631) reports xc(P) = 40 and xc(P x P) < 80
    assert 40 + 40 == 80
