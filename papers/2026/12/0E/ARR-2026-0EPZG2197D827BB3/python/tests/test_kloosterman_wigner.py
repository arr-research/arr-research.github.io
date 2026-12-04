"""Pytest suite for verify_kloosterman_wigner.py (works in both repo and AIRR python/ layouts)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
CANDIDATES = [
    HERE.parent / "scripts" / "verify_kloosterman_wigner.py",
    HERE.parent / "verify_kloosterman_wigner.py",
]
MOD_PATH = next((p for p in CANDIDATES if p.exists()), None)
assert MOD_PATH is not None, f"Could not locate verify_kloosterman_wigner.py in {CANDIDATES}"

spec = importlib.util.spec_from_file_location("verify_kloosterman_wigner", MOD_PATH)
assert spec is not None and spec.loader is not None
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_zero_float_ast() -> None:
    mod.audit_zero_float_ast(MOD_PATH)


def test_theorem_1_kloosterman_wigner() -> None:
    mod.verify_theorem_1_kloosterman_wigner()


def test_theorem_2_salie_fourth_moment() -> None:
    mod.verify_theorem_2_salie_fourth_moment()


def test_theorem_3_qutrit_exhaustive_and_cs() -> None:
    mod.verify_theorem_3_qutrit_exhaustive_and_cs()


def test_theorem_4_two_axes_and_sidon() -> None:
    mod.verify_theorem_4_two_axes_and_sidon()


def test_theorem_5_depolarizing_thresholds() -> None:
    mod.verify_theorem_5_depolarizing_thresholds()
