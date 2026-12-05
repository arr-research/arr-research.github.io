"""Pytest suite for ARR-2026-2PYB1D74ZA82NV1H v2 (zero-float exact-Q)."""

from __future__ import annotations

import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_pauli_fourier_v2 as v


def test_ast_zero_float() -> None:
    audit = v.ast_audit_self(pathlib.Path(v.__file__))
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_fourier_and_parity_spectrum() -> None:
    res = v.verify_fourier_and_parity_spectrum()
    assert res["dimensions_verified"] == 8
    assert res["rows"][-1]["parity_top_coeff"] == 256


def test_pauli_symplectic_and_weights() -> None:
    res = v.verify_pauli_symplectic_and_weights()
    assert res["n2_exhaustive_triples"] == 4096
    assert res["n2_anticommuting_pairs"] == 120


def test_full_report_pass() -> None:
    rep = v.run_all_verifications()
    assert rep["status"] == "PASS"
