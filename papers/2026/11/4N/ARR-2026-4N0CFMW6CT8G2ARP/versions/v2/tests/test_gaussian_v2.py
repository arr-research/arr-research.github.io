"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-4N0CFMW6CT8G2ARP v2."""
from __future__ import annotations

import ast
from fractions import Fraction
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_gaussian_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_gaussian_v2.py").read_text(encoding="utf-8")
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
    assert rep["symp_congruence_checks"] == 12
    assert rep["markov_schur_checks"] == 8
    assert rep["strict_decay_checks"] == 18


def test_symplectic_congruence_det_invariant() -> None:
    S = (3, 2, 1, 1)
    V = (7, 2, 2, 5)
    assert mod.mat_det2(S) == 1
    assert mod.mat_det2(mod.mat_mul2(mod.mat_mul2(S, V), mod.mat_trans2(S))) == mod.mat_det2(V)


def test_nonzero_collar_markov_schur_decoupling() -> None:
    A, B, C, D, E = 3, 2, 6, -1, 5
    u, v, w = 4, 7, -3
    Q = A * u * u + 2 * B * u * v + C * v * v + 2 * D * v * w + E * w * w
    rhs = E * (A * u + B * v) ** 2 + A * (E * w + D * v) ** 2 + (A * E * C - E * B * B - A * D * D) * v * v
    assert (A * E) * Q == rhs
    assert Fraction((2 - 2 * 1) ** 2, 8 * 1 * 2) == Fraction(0)
