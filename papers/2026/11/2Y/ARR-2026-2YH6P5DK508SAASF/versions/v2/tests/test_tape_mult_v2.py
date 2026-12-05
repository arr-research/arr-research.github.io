"""Pytest suite for ARR-2026-2YH6P5DK508SAASF v2 (zero-float exact-Q)."""

from __future__ import annotations

import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import verify_tape_mult_v2 as v


def test_ast_zero_float_and_cyclic_shifts() -> None:
    audit = v.ast_audit_self(pathlib.Path(v.__file__))
    assert audit == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}
    cs = v.verify_cyclic_shifts_and_involutions()
    assert cs["verified_triples"] == sum(m * m for m in range(1, 25))
    assert cs["all_involutions_and_shifts_exact"] is True


def test_odd_char_swap_and_guarded_packing() -> None:
    sw = v.verify_odd_char_swap_diagonalization()
    assert sw["count_odd_primes"] == 13
    gp = v.verify_guarded_lane_packing()
    assert gp["carry_bleed_errors"] == 0
    assert gp["multi_lane_8x16_unpacked"] == [131070, 66666, 65535, 65536, 65535, 65535, 65535, 65535]


def test_newton_brent_and_bluestein_hadamard() -> None:
    nb = v.verify_newton_and_brent_reductions()
    assert len(nb["newton_recip_trace"]) == 5
    assert len(nb["newton_inv_sqrt_cases"]) == 7
    assert nb["heron_checks"] == 399 * 29
    bh = v.verify_bluestein_and_hadamard()
    assert bh["bluestein_exact_match"] is True


def test_sunflower_barycenter_and_wire_gap() -> None:
    sbw = v.verify_sunflower_barycenter_and_wire_gap()
    assert sbw["sunflower_exhaustive_checks"] == sum(2 * (1 << k) for k in range(7))
    assert len(sbw["wire_gap_witnesses"]) == 7
    assert sbw["wire_gap_witnesses"][-1]["gap_b2_minus_2a2"] == 1
