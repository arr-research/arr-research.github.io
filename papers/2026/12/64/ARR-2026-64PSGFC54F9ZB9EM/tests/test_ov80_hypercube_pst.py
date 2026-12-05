"""Live zero-float pytest suite for OV-80 (ARR-2026-64PSGFC54F9ZB9EM)."""

from __future__ import annotations

import json
from pathlib import Path
import sys

WORK_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK_DIR.joinpath("scripts")))

import verify_ov80_hypercube_pst as v80  # noqa: E402


def test_zero_float_ast_audit() -> None:
    script_path = WORK_DIR.joinpath("scripts").joinpath("verify_ov80_hypercube_pst.py")
    assert v80.ast_zero_float_audit(script_path) == (0, 0, 0)


def test_live_matches_pinned_json() -> None:
    pinned_path = WORK_DIR.joinpath("data").joinpath("ov80_verified_results.json")
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    live = v80.compute_all_results()
    assert live == pinned["results"]


def test_flagship_theorem_witnesses() -> None:
    # Theorem 3.1(b)-(c): power-of-2 vs 2^m+1 dichotomy and sharp ceiling records
    for m in range(1, 7):
        n_pow = 1 << m
        assert all(v80.pst_single_log_criterion(n_pow, r) == (True, 1) for r in range(1, n_pow + 1))
        n_plus = n_pow + 1
        passing = [r for r in range(1, n_plus + 1) if v80.pst_single_log_criterion(n_plus, r)[0]]
        assert passing == [1, n_plus]
    # Exact first single-distance speed records
    for L, expected_n, expected_r in [(2, 6, 3), (3, 14, 7), (4, 22, 7), (5, 38, 7), (6, 70, 7), (7, 142, 15), (8, 270, 15)]:
        assert v80.pst_single_log_criterion(expected_n, expected_r) == (True, L)
    # Theorem 4.1: first universal-dimension failures at n=10 (M=5), n=68 (M=34), n=134 (M=67)
    assert not v80.pst_single_log_criterion(10, 3)[0]
    assert not v80.pst_single_log_criterion(68, 5)[0]
    assert not v80.pst_single_log_criterion(134, 7)[0]
    # Theorem 5.1(b): mod-4 attainment at n=13 (t=6) and n=14 (t=6)
    ok13, t13, _ = v80.pst_multi_inversion(13, [2, 3, 6, 7, 10, 11])
    assert (ok13, t13) == (True, 6)
    ok14, t14, _ = v80.pst_multi_inversion(14, [3, 7, 11])
    assert (ok14, t14) == (True, 6)


def test_lean_axioms_audit_exact_and_sorry_free() -> None:
    audit_path = WORK_DIR.joinpath("data").joinpath("lean_axioms_audit.txt")
    lines = [ln.strip() for ln in audit_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    expected = [
        "'OV80.binomSumTo_eq_pow' depends on axioms: [propext, Quot.sound]",
        "'OV80.even_eq_odd_binomSum' depends on axioms: [propext, Classical.choice, Quot.sound]",
        "'OV80.krawtchouk_inversion_up_to_12' does not depend on any axioms",
        "'OV80.v2_lt_self' depends on axioms: [propext, Classical.choice, Quot.sound]",
        "'OV80.sieveExp_strict_mono_on_UHalf' depends on axioms: [propext, Classical.choice, Quot.sound]",
        "'OV80.irrationality_zero_run_gap' depends on axioms: [propext, Classical.choice, Quot.sound]",
        "'OV80.parseval_even_delta_strict' depends on axioms: [propext, Quot.sound]",
        "'OV80.parseval_even_card_contradiction' depends on axioms: [propext, Quot.sound]",
        "'OV80.two_pow_succ_gt_add_two' depends on axioms: [propext, Quot.sound]",
        "'OV80.ceiling_family_2_to_14' does not depend on any axioms",
    ]
    assert lines == expected
