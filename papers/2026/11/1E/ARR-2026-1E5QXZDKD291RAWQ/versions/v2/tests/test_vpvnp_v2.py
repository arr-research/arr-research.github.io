"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-1E5QXZDKD291RAWQ v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_vpvnp_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_vpvnp_v2.py").read_text(encoding="utf-8")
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
    assert rep["clifford_checks"] == 5
    assert rep["perm3_checks"] == 4
    assert rep["xor_flip_checks"] == 14


def test_perm3_j3_separation_and_mod2_collapse() -> None:
    J3 = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
    assert mod.perm3(J3) == 6
    assert mod.det3(J3) == 0
    assert (mod.perm3(J3) - mod.det3(J3)) % 2 == 0


def test_clifford_anticommutation_and_square() -> None:
    X, Z = (0, 1, 1, 0), (1, 0, 0, -1)
    assert mod.mat2_mul(X, Z) == (0, -1, 1, 0)
    assert mod.mat2_mul(Z, X) == (0, 1, -1, 0)
    L = (5, 12, 12, -5)
    assert mod.mat2_mul(L, L) == (169, 0, 0, 169)
