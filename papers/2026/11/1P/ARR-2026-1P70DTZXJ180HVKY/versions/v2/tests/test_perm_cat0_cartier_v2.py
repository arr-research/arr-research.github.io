#!/usr/bin/env python3
"""Pytest verification suite for ARR-2026-1P70DTZXJ180HVKY v2 (exact-Z/Q/F_{p^2}, zero floats)."""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import verify_perm_cat0_cartier_v2 as v


def test_ast_zero_float_clean() -> None:
    src_path = pathlib.Path(__file__).resolve().parents[1] / "src" / "verify_perm_cat0_cartier_v2.py"
    res = v.ast_zero_float_audit(src_path)
    assert res["clean"] is True
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["banned_imports"] == 0


def test_perm_det_hc_and_plucker() -> None:
    pdh = v.certify_perm_det_hc()
    assert len(pdh) == 3 and all(x["mod2_equal"] for x in pdh)
    pl = v.certify_grassmann_plucker()
    assert pl["gr25_3term_relations_verified"] == 5
    assert pl["gr36_4term_relation_zero"] is True


def test_cat0_startree_excess_and_hypercube_enflo() -> None:
    c = v.certify_cat0_startree_and_hypercube()
    assert c["t4_4pt_exhaustive_ok"] is True
    assert [x["poincare_ratio"] for x in c["star_poincare_excess"]] == ["4/3", "3/2", "8/5", "5/3", "7/4"]
    assert all(x["enflo_holds"] for x in c["hypercube_cat0_checks"])


def test_nonprime_finite_field_cartier_operator() -> None:
    res = v.certify_nonprime_cartier()
    assert len(res) == 3
    assert all(x["nontrivial_twist"] and x["period_2_restored"] and x["cartier_kills_df"] and x["p_inv_linear"] for x in res)
