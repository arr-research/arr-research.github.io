"""Pytest suite for verify_simplicial_brouwer.py (works in both repo scripts/ and AIRR python/ layouts)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
CANDIDATES = [
    HERE.parent / "scripts" / "verify_simplicial_brouwer.py",
    HERE.parent / "verify_simplicial_brouwer.py",
]
MOD_PATH = next((p for p in CANDIDATES if p.exists()), None)
assert MOD_PATH is not None, f"Could not locate verify_simplicial_brouwer.py in {CANDIDATES}"

spec = importlib.util.spec_from_file_location("verify_simplicial_brouwer", MOD_PATH)
assert spec is not None and spec.loader is not None
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_zero_float_ast() -> None:
    mod.audit_zero_float_ast(MOD_PATH)


def test_theorem_1_cone_shift_and_ridge_realization() -> None:
    mod.verify_theorem_1_cone_shift_and_ridge_realization()


def test_theorem_2_k1_rigidity_and_oriented_deficit() -> None:
    mod.verify_theorem_2_k1_rigidity_and_oriented_deficit()


def test_theorem_3_tetrahedron_exhaustive_trichotomy() -> None:
    mod.verify_theorem_3_tetrahedron_exhaustive_trichotomy()


def test_theorem_4_infinite_families_and_hierarchy() -> None:
    mod.verify_theorem_4_infinite_families_and_hierarchy()


def test_theorem_5_fano_exhaustive_256_and_pg23() -> None:
    mod.verify_theorem_5_fano_exhaustive_256_and_pg23()
