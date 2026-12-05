from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

import verify_set_coloring_erdos_gyarfas_sharp_complete as mod


def test_ast_audit() -> None:
    assert mod.self_ast_audit() == (0, 0, 0)


def test_verifier_end_to_end() -> None:
    mod.main()
    rpt_path = Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    data = json.loads(rpt_path.read_text(encoding="utf-8"))
    assert data["overall"] == "ALL PASS"
    assert data["arr_id"] == "ARR-2026-7XGSB2R0M69XZARR"
    assert data["version"] == "v2"
    assert data["ast_audit"] == [0, 0, 0]
    assert data["check1_exhaustive_hull_and_moon_moser"]["graphs_audited"] == 33860
    assert data["check2_turan_threshold_gt_p_minus_1"]["pairs_verified"] == 676
    assert len(data["check3_finite_field_linear_period_attainment"]["constructions"]) == 7
    assert data["check4_5_divisor_exact_moon_moser"]["divisor_pairs_exact"] == 103
    assert data["check9_divisor_convex_chord_upper_bound"]["status"] == "PASS"


def test_finite_field_exhaustive_and_pigeonhole_modes() -> None:
    assert mod.verify_finite_field_coloring_prime(2, 3, True) == (8, 4, 8, "exhaustive_Kp")
    assert mod.verify_finite_field_coloring_prime(3, 2, True) == (9, 3, 9, "exhaustive_Kp")
    assert mod.verify_gf4_k2() == (16, 4, 16, "exhaustive_Kp")
    assert mod.verify_finite_field_coloring_prime(5, 2, False) == (25, 5, 25, "functional_pigeonhole")
    assert mod.verify_finite_field_coloring_prime(7, 2, False) == (49, 7, 49, "functional_pigeonhole")


def test_turan_complement_edges() -> None:
    assert mod.turan_complement_edges(6, 2) == 6
    assert mod.turan_complement_edges(9, 3) == 9
    assert mod.turan_complement_edges(10, 3) == 12


def test_divisor_convex_chord_exact_endpoints_and_sandwich() -> None:
    # n = 12 has divisors r in {2, 3, 4, 6}
    lam2 = Fraction(3) - Fraction(2 * (12 - 4), 2 * 10)
    lam3 = Fraction(3) - Fraction(2 * (12 - 6), 3 * 10)
    assert mod.divisor_chord_upper_bound(12, 2, 3, lam2) == Fraction(2 * 11, 10)
    assert mod.divisor_chord_upper_bound(12, 2, 3, lam3) == Fraction(3 * 11, 9)
    lam_mid = Fraction(1, 2) * (lam2 + lam3)
    ub = mod.divisor_chord_upper_bound(12, 2, 3, lam_mid)
    lb = Fraction(2 * 11, 32 - 10 * lam_mid)
    assert lb < ub


def test_binomial_exact() -> None:
    assert mod.comb_exact(6, 2) == 15
    assert mod.comb_exact(6, 3) == 20
    assert mod.comb_exact(10, 4) == 210
