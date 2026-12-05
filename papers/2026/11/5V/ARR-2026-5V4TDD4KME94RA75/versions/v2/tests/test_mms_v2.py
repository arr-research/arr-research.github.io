"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-5V4TDD4KME94RA75 v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_mms_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_mms_v2.py").read_text(encoding="utf-8")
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
    assert rep["abel_checks"] == 8
    assert rep["checkpoint_ratio"] == "19/20"


def test_abel_identity_exact() -> None:
    a = [2, -1, 4, 3]
    b = [1, 3, 2, 5, 7]
    pref = [0, 2, 1, 5, 8]
    assert sum(a[i] * b[i] for i in range(4)) + sum(pref[i + 1] * (b[i + 1] - b[i]) for i in range(4)) == pref[4] * b[4]


def test_mms_pigeonhole_cap() -> None:
    v = [14, 19, 21, 16]
    assert 4 * min(v) <= sum(v)
