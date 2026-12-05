from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_euclidean_width_v2 as v


def test_ast_zero_float() -> None:
    res = v.ast_audit_self(ROOT / "src" / "verify_euclidean_width_v2.py")
    assert res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_euclidean_cs_triangle() -> None:
    res = v.verify_euclidean_cs_and_triangle()
    assert len(res["dimensions_checked"]) == 7


def test_pythagorean_collinear() -> None:
    res = v.verify_pythagorean_and_collinear()
    assert res["pythagorean_triples_verified"] == 36
    assert res["collinear_subdivisions_verified"] == 52


def test_directional_width_contraction() -> None:
    res = v.verify_directional_width_and_contraction()
    assert res["directions_verified"] == 6
    assert res["minkowski_exact_additivity"] is True
