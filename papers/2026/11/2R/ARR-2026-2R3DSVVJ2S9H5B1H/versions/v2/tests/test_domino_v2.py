"""Exact-Z pytest suite + AST 0/0/0 gate for ARR-2026-2R3DSVVJ2S9H5B1H v2."""
from __future__ import annotations

import ast
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_domino_v2 as mod


def test_ast_zero_float_and_stdlib_only() -> None:
    src = (ROOT / "src" / "verify_domino_v2.py").read_text(encoding="utf-8")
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
    assert rep["parity_checks"] == 441
    assert rep["divisibility_boost_checks"] == 80


def test_checkerboard_obstruction_mutilated_board() -> None:
    # 8x8 board minus opposite corners (0,0) and (7,7) has 30 parity-0 and 32 parity-1 cells
    cells = [(x, y) for x in range(8) for y in range(8) if (x, y) not in {(0, 0), (7, 7)}]
    c0 = sum(1 for x, y in cells if (x + y) % 2 == 0)
    c1 = sum(1 for x, y in cells if (x + y) % 2 == 1)
    assert c0 == 30 and c1 == 32 and c0 != c1


def test_laurent_boost_exact() -> None:
    assert ((3 ** 4) - 1) * (1 + 3 ** 4 + 3 ** 8) == (3 ** 12) - 1
