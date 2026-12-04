#!/usr/bin/env python3
"""Pytest verification suite for ARR-2026-4A8FSJ64DF9SNABH v2 (exact-Q, zero floats)."""
from __future__ import annotations

import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import verify_gaussian_steering_v2 as v


def test_ast_zero_float_clean() -> None:
    src_path = pathlib.Path(__file__).resolve().parents[1] / "src" / "verify_gaussian_steering_v2.py"
    res = v.ast_zero_float_audit(src_path)
    assert res["clean"] is True
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["banned_imports"] == 0


def test_sparse_rational_projectors_universal_and_equal_share() -> None:
    for k in (2, 3, 4, 5, 6, 8):
        r = v.build_sparse_projector(k, Fraction(1, k))
        assert r["trace"] == k and r["rank"] == k and r["all_diag_gt_half"] is True
    for m in (1, 2, 3):
        k = 2 * m * m
        r = v.build_sparse_projector(k, Fraction(1, m))
        assert r["trace"] == k and r["rank"] == k
        assert r["equal_share_k_over_2k_minus_1"] is True
        assert r["pair_diag"] == f"{k}/{2 * k - 1}"
        assert r["apex_diag"] == f"{k}/{2 * k - 1}"


def test_nonisotropic_multimode_steering_squeezing_invariance() -> None:
    res = v.certify_nonisotropic_multimode_steering()
    by_name = {r["case"]: r for r in res}
    assert by_name["k2_boundary_zeroT"]["steerable"] is False
    assert by_name["k2_above_zeroT"]["steerable"] is True
    assert by_name["k3_unequal_above_zeroT"]["steerable"] is True
    assert by_name["k3_unequal_thermal_collapse"]["steerable"] is False
    assert by_name["k4_unequal_thermal_survives"]["steerable"] is True
    assert by_name["k4_unequal_thermal_boundary"]["steerable"] is False


def test_thermal_monogamy_collapse_and_wigner_triangle() -> None:
    tw = v.certify_thermal_monogamy_and_wigner()
    assert len(tw["thermal_collapse_table"]) == 5
    assert len(tw["wigner_thermal_heralding_checks"]) == 4
