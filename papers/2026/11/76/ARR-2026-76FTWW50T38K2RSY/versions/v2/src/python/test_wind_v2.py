"""Automated pytest suite for ARR-2026-76FTWW50T38K2RSY v2."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import sys
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_wind_v2 as ver


@pytest.fixture(scope="module")
def full_result():
    return ver.run_full_verification(write_output=False)


def test_zero_float_ast_audit():
    vpath = ROOT / "scripts" / "verify_wind_v2.py"
    viols = ver.ast_audit_source(vpath.read_text(encoding="utf-8"), filename=str(vpath))
    assert viols == [], f"AST audit violations: {viols}"


def test_full_37site_census_and_red_team(full_result):
    res = full_result
    assert res["all_checks_passed"] is True
    assert res["ast_audit"] == "ZERO_FLOAT_AST_CLEAN"
    assert res["ast_violations"] == 0
    assert res["red_team_rejected"] == 24
    assert res["red_team_total"] == 24
    c = res["summary"]["us_37site_census"]
    assert c["sites_total"] == 37
    assert c["hourly_observations_total"] == 324120
    assert c["sites_with_reversals"] == 37
    assert c["total_equal_rating_pairs"] == 15788
    assert c["total_reversals"] == 779
    assert c["fl_vs_ge_reversed_sites"] == 29


def test_continuum_quadratic_duals_falsify_plugin(full_result):
    res = full_result
    nd = res["summary"]["focal_sites"]["ND Northern-Flat Lands"]
    mn = res["summary"]["focal_sites"]["MN Southwestern-Flat Lands"]
    assert nd["plugin_falsified_by_variance_dual"] is True
    assert mn["plugin_falsified_by_variance_dual"] is True
    assert Fraction(nd["quadratic_moment"]["dual_lb"]) < Fraction(nd["quadratic_moment"]["primal_lb"]) < 0
    assert 0 < Fraction(nd["quadratic_moment"]["primal_ub"]) < Fraction(nd["quadratic_moment"]["dual_ub"]) < Fraction(nd["plugin_4mean"])
    assert Fraction(mn["quadratic_moment"]["dual_lb"]) < Fraction(mn["quadratic_moment"]["primal_lb"]) < 0
    assert 0 < Fraction(mn["quadratic_moment"]["primal_ub"]) < Fraction(mn["quadratic_moment"]["dual_ub"]) < Fraction(mn["plugin_4mean"])


def test_hinge_recovery_and_knot_aligned_zero_error(full_result):
    res = full_result
    for sid in ("ND Northern-Flat Lands", "MN Southwestern-Flat Lands"):
        f = res["summary"]["focal_sites"][sid]
        assert f["hinge_recovery_exact_error"] == "0"
        assert f["knot_aligned_exact_error"] == "0"
