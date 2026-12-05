"""Pytest suite for ARR-2026-4RHFZFBVBA886AX3 v2 (zero-float exact arithmetic)."""

from __future__ import annotations

import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_det_factoring_v2 as v


def test_ast_zero_float() -> None:
    audit = v.ast_audit_self(pathlib.Path(v.__file__))
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_miller_and_crt_splitting() -> None:
    res = v.verify_miller_and_crt_splitting()
    assert res["semiprimes_factored"] == 16 * 15 // 2


def test_euler_qnr_and_wht_parseval() -> None:
    qnr = v.verify_euler_qnr_and_multiplicative_closure()
    assert qnr["odd_primes_checked"] == 45
    assert qnr["total_qnr_certificates"] == 2090
    wht = v.verify_wht_involution_and_parseval()
    assert wht["dimensions_verified"] == 9


def test_gauss_reduction() -> None:
    gr = v.verify_gauss_reduction()
    assert gr["forms_reduced"] == 6
