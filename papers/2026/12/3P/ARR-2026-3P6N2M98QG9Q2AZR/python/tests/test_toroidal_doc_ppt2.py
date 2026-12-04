"""Pytest suite wrapping Layer 2 exact zero-float SymPy verification (supports both scripts/ and AIRR python/ layouts)."""
from __future__ import annotations

import importlib.util
from pathlib import Path


def _load_verifier():
    here = Path(__file__).resolve().parent
    candidates = [
        here.parent / "scripts" / "verify_toroidal_doc_ppt2.py",
        here.parent / "verify_toroidal_doc_ppt2.py",
        here / "verify_toroidal_doc_ppt2.py",
    ]
    for path in candidates:
        if path.exists():
            spec = importlib.util.spec_from_file_location("verify_toroidal_doc_ppt2", path)
            mod = importlib.util.module_from_spec(spec)
            assert spec is not None and spec.loader is not None
            spec.loader.exec_module(mod)
            return mod, path
    raise FileNotFoundError(f"Could not locate verify_toroidal_doc_ppt2.py in {candidates}")


MOD, VERIFIER_PATH = _load_verifier()


def test_zero_float_ast():
    MOD.audit_zero_float_ast(VERIFIER_PATH)


def test_theorem_3_1_rank_r_splitting():
    MOD.verify_theorem_3_1_rank_r_splitting()


def test_theorem_4_1_two_circle_and_bipyramid():
    MOD.verify_theorem_4_1_two_circle_and_bipyramid()


def test_theorem_5_1_sic_povm_exact():
    MOD.verify_theorem_5_1_sic_povm_exact()


def test_theorem_6_1_doc_composition_and_bistochastic():
    MOD.verify_theorem_6_1_doc_composition_and_bistochastic()
