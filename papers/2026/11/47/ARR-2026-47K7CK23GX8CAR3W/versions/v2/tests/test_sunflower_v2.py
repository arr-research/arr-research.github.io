"""Exact-Z/Q pytest suite + AST 0/0/0 gate for ARR-2026-47K7CK23GX8CAR3W v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_sunflower_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_sunflower_v2.py").read_text(encoding="utf-8")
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
    assert rep["rp2_family_size"] == 20
    assert rep["rp2_triples_checked"] == 1140
    assert rep["rp2_sunflower_free"] is True


def test_supermultiplicative_product_preserves_sunflower_freeness() -> None:
    # Product of 2-element 3-sunflower-free block family with itself gives 4-element 2-uniform 3-SF-free family
    f1 = [frozenset({0}), frozenset({1})]
    prod = [a | frozenset(x + 2 for x in b) for a in f1 for b in f1]
    assert len(prod) == 4
    assert mod.is_antichain(prod)
    assert not mod.has_r_sunflower(prod, 3)


def test_crossover_k_star_values() -> None:
    assert mod.erdos_rado_crossover(3, 4) == 4
    assert mod.erdos_rado_crossover(3, 10) == 12
    assert mod.erdos_rado_crossover(3, 20) == 25
    assert mod.erdos_rado_crossover(3, 50) == 65
    assert mod.erdos_rado_crossover(4, 30) == 25
