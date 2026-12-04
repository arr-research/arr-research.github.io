"""Pytest suite for verify_fermionic_ky_fan.py (works in both repo and AIRR python/ layouts)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
CANDIDATES = [
    HERE.parent / "scripts" / "verify_fermionic_ky_fan.py",
    HERE.parent / "verify_fermionic_ky_fan.py",
]
MOD_PATH = next((p for p in CANDIDATES if p.exists()), None)
assert MOD_PATH is not None, f"Could not locate verify_fermionic_ky_fan.py in {CANDIDATES}"

spec = importlib.util.spec_from_file_location("verify_fermionic_ky_fan", MOD_PATH)
assert spec is not None and spec.loader is not None
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_zero_float_ast() -> None:
    mod.audit_zero_float_ast(MOD_PATH)


def test_theorem_1_exact_pt_spectrum() -> None:
    mod.verify_theorem_1_exact_pt_spectrum()


def test_theorem_2_coincidence_dichotomy() -> None:
    mod.verify_theorem_2_coincidence_dichotomy()


def test_theorem_3_first_interblock_and_exact_table() -> None:
    mod.verify_theorem_3_first_interblock_and_exact_table()


def test_theorem_4_universal_breakdown() -> None:
    mod.verify_theorem_4_universal_breakdown()


def test_theorem_5_quantum_witnesses() -> None:
    mod.verify_theorem_5_quantum_witnesses()
