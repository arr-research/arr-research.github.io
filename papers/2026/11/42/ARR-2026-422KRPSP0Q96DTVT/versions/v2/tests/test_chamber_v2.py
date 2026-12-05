"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-422KRPSP0Q96DTVT v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_chamber_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_chamber_v2.py").read_text(encoding="utf-8")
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
    assert rep["dag_acyclic"] is True
    assert rep["dag_chambers"] == 8


def test_sign_flip_involution() -> None:
    s = (-2, 3, -5, 7)
    m = (True, False, True, True)
    t = mod.flip_signs(s, m)
    assert t == (2, 3, 5, -7)
    assert mod.flip_signs(t, m) == s


def test_strict_ascent_positive_weights() -> None:
    w = (1, 3, 5, 7)
    s = (-1, -2, -1, -3)
    t = mod.flip_signs(s, (False, True, False, False))
    assert mod.dot(w, t) > mod.dot(w, s)
