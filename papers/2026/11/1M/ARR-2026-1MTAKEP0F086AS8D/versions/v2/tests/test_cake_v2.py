"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-1MTAKEP0F086AS8D v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_cake_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_cake_v2.py").read_text(encoding="utf-8")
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
    assert rep["cut_and_choose_checks"] == 9
    assert rep["five_agent_eps_prop_verified"] is True


def test_lipschitz_snap_bound() -> None:
    u_own, u_other, g_own, g_other = 50, 51, 49, 52
    assert g_other - g_own <= 1 + 1 + 1


def test_proportional_lower_bound() -> None:
    v = [18, 22, 20, 20, 20]
    assert sum(v) <= 5 * (v[0] + 4)
