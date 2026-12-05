"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-6F2FCZYGK691XS5S v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_polytope_xc_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_polytope_xc_v2.py").read_text(encoding="utf-8")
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
    assert len(rep["simplex_checks"]) == 6
    assert rep["diag_scaling_closure_ok"] is True


def test_simplex_diagonal() -> None:
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    assert mod.mat_mul(I4, I4) == I4


def test_nonneg_diagonal_scaling_closure() -> None:
    U = [[1, 2], [0, 3]]
    V = [[2, 1], [1, 0]]
    S = mod.mat_mul(U, V)
    alpha, beta = [3, 0], [5, 2]
    U_sc = [[alpha[i] * U[i][k] for k in range(2)] for i in range(2)]
    V_sc = [[V[k][j] * beta[j] for j in range(2)] for k in range(2)]
    assert all(x >= 0 for row in U_sc for x in row)
    assert all(x >= 0 for row in V_sc for x in row)
    assert mod.mat_mul(U_sc, V_sc) == [[alpha[i] * S[i][j] * beta[j] for j in range(2)] for i in range(2)]
