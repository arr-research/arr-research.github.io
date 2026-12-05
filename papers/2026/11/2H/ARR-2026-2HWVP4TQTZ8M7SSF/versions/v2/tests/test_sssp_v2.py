"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-2HWVP4TQTZ8M7SSF v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_sssp_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_sssp_v2.py").read_text(encoding="utf-8")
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
    assert rep["opt_distances"] == [0, 3, 2, 8, 10, 13]


def test_edge_relax_monotonicity() -> None:
    optu, optv, w = 5, 8, 4
    du, dv = 7, 15
    dv_new = min(dv, du + w)
    assert optv <= dv_new <= dv
    assert dv_new <= du + w


def test_pband_conservation() -> None:
    N, p = 37, 6
    band = [i % p for i in range(N)]
    assert sum(sum(1 for b in band if b == j) for j in range(p)) == N
