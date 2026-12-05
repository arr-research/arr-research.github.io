"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-35T3DP66VF8YK9DC v2."""
from __future__ import annotations

import ast
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_torus_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_torus_v2.py").read_text(encoding="utf-8")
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
    assert rep["forward_diff_checks"] > 100
    assert rep["crt_checks"] == 110


def test_fwd_diff_factorial_and_vanishing() -> None:
    assert mod.fwd_diff(5, lambda t: t ** 4, 7) == 0
    assert mod.fwd_diff(5, lambda t: t ** 5, -2) == math.factorial(5)


def test_crt_and_sym_mod_exact() -> None:
    x = mod.crt_two(3, 8, 17, 25)
    assert x % 8 == 3 and x % 25 == 17
    for m in (3, 7, 12, 19):
        for a in range(-30, 31):
            r = mod.sym_mod(a, m)
            assert -m < 2 * r <= m and (a - r) % m == 0
