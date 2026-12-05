from __future__ import annotations

import hashlib
import math
from fractions import Fraction
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

from verify_grid_complexity_sharp_ext import (  # noqa: E402
    QSqrt2,
    ast_zero_float_audit,
    build_prime_grid_explicit,
    count_patterns_exact_qsqrt2,
    count_patterns_exact_rational,
    crt_combine,
    lucas_mod_p,
    run_all_verifications,
    verify_m1_perturbation,
    verify_m2_pascal_prime_and_crt,
    verify_m3_mixed_rotation_and_resonant_subsaturation,
    verify_m4_dss_kst_zarankiewicz,
)


def test_ast_zero_float_compliance() -> None:
    audit = ast_zero_float_audit(SRC_DIR.joinpath("verify_grid_complexity_sharp_ext.py"))
    assert audit == {"float_literals": 0, "float_calls": 0, "true_divisions": 0}


def test_deterministic_verification_report_matches_disk() -> None:
    cert, digest, nbytes = run_all_verifications(write_json=False)
    disk_path = ROOT_DIR.joinpath("data", "verification_report.json")
    assert disk_path.exists()
    raw = disk_path.read_bytes()
    assert b"\r\n" not in raw
    assert len(raw) == nbytes
    assert hashlib.sha256(raw).hexdigest() == digest
    assert cert["paper_id"] == "ARR-2026-59VXCW9R859V9BZS"
    assert cert["version"] == 2


def test_m1_perturbation_bounds_and_witnesses() -> None:
    m1 = verify_m1_perturbation()
    assert m1["sharp_witness_checks"] == 36
    assert m1["exhaustive_subset_checks"] == 486
    assert m1["finite_2d_shape_checks"] == 9
    assert m1["q_ary_incidence_checks"] == 2490
    assert m1["d4_audit_on_0_7"]["3"]["max_attained_on_0_7"] == 7
    assert m1["d4_audit_on_0_7"]["4"]["max_attained_on_0_7"] == 10
    assert m1["d4_audit_on_0_7"]["5"]["max_attained_on_0_7"] == 12


def test_m2_pascal_crt_zero_band_and_direct_comb() -> None:
    m2 = verify_m2_pascal_prime_and_crt()
    crt = {entry["M"]: entry for entry in m2["crt_zero_band_squarefree_suites"]}
    assert crt[6]["matrices_exhaustively_verified"] == 1296
    assert crt[10]["matrices_exhaustively_verified"] == 100
    assert crt[15]["matrices_exhaustively_verified"] == 225
    assert crt[30]["matrices_exhaustively_verified"] == 900

    direct = m2["direct_pascal_math_comb_audits"]
    assert direct["lucas_vs_math_comb_cross_checks"] == 6724
    assert direct["direct_crt_zero_band_M6_1x1_math_comb"] == 6
    for M in (6, 10, 15, 30):
        grid_info = direct["direct_math_comb_1x2_full_grids"][str(M)]
        assert grid_info["distinct_1x2_pairs_verified"] == M * M

    # Spot-check CRT Zero-Band isolation directly on math.comb for p = 5, D = 2, E = 3
    for a in (0, 7, 19, 24):
        for y in (0, 13, 62, 124):
            for qx in (0, 1, 2):
                lhs = math.comb((a + (5 ** 3) * qx) + y, a + (5 ** 3) * qx) % 5
                rhs = math.comb(a + (y % (5 ** 2)), a) % 5
                assert lhs == rhs
                assert lhs == lucas_mod_p(a + (5 ** 3) * qx, y, 5)

    # Check primitive-root compression widths
    comp = {entry["p"]: entry for entry in m2["primitive_root_compressed_suites"]}
    assert comp[3]["K_compressed"] == 2 and comp[3]["K_explicit"] == 2
    assert comp[5]["K_compressed"] == 3 and comp[5]["K_explicit"] == 4
    assert comp[7]["K_compressed"] == 4 and comp[7]["K_explicit"] == 6
    assert comp[11]["K_compressed"] == 5 and comp[11]["K_explicit"] == 10
    assert comp[13]["K_compressed"] == 5 and comp[13]["K_explicit"] == 12

    # Spot-check build_prime_grid_explicit & crt_combine roundtrip
    S2, T2, D2, sh2 = build_prime_grid_explicit(2, 1, 1)
    assert D2 == 2 and lucas_mod_p(sh2([[0]]) + S2[0], T2[0], 2) == 0
    assert crt_combine([1, 2, 4], [2, 3, 5]) == 29


def test_qsqrt2_exact_arithmetic_and_m3_rotations() -> None:
    # Exact Q(sqrt(2)) ordering and floor/frac_part identities
    theta = QSqrt2(-1, 1)  # sqrt(2) - 1 in (0, 1)
    assert QSqrt2(0) < theta < QSqrt2(1)
    assert theta.floor_int() == 0
    assert (-theta).floor_int() == -1
    assert (-theta).frac_part() == QSqrt2(2, -1)
    assert QSqrt2(0, 1).floor_int() == 1
    assert QSqrt2(0, -1).floor_int() == -2

    # Direct right-continuity spot check on colliding cut-points
    phases_q = [Fraction(0), Fraction(1, 5), Fraction(2, 5)]
    assert count_patterns_exact_rational(phases_q, Fraction(1, 5)) == 4
    phases_irr = [QSqrt2(0), theta, QSqrt2(Fraction(1, 3))]
    assert count_patterns_exact_qsqrt2(phases_irr, theta) <= 6

    m3 = verify_m3_mixed_rotation_and_resonant_subsaturation()
    assert m3["generic_phase_transition_checks"] == 200
    assert m3["lambda_half_odd_q_checks"] == 45
    assert m3["irrational_qsqrt2_critical_checks"] == 33
    assert m3["irrational_qsqrt2_collision_checks"] == 18
    assert m3["resonant_saturation_checks"] == 60
    assert m3["resonant_c1_subsaturation_exact_checks"] == 66
    assert m3["resonant_q7_c2_n3_subsets_checked"] == 35
    assert m3["resonant_q7_c2_n3_exact_G"] == 5


def test_m4_dss_kst_zarankiewicz() -> None:
    m4 = verify_m4_dss_kst_zarankiewicz()
    assert m4["dss_extension_checks"] == 160
    assert m4["dss_pascal_recurrence_checks"] == 1024
    assert m4["zarankiewicz_q2"] == {"F_dss": 3, "z_exact": 3}
    assert m4["zarankiewicz_q3"] == {"F_dss": 7, "z_exact": 6, "subgraphs_checked": 512}
    assert m4["zarankiewicz_q4"] == {"F_dss": 13, "z_exact": 9, "min_pairs_at_10_edges": 8}


def test_lean_axioms_audit_clean_and_complete() -> None:
    audit_path = ROOT_DIR.joinpath("data", "lean_axioms_audit.txt")
    raw = audit_path.read_bytes()
    assert b"\r\n" not in raw
    audit = raw.decode("utf-8")
    assert "sorryAx" not in audit
    assert "Classical.choice" not in audit
    lines = [ln for ln in audit.splitlines() if ln.strip()]
    assert len(lines) == 29
    assert all(ln.startswith("'GridComplexitySharpExt.") for ln in lines)
    zero_axiom_lines = [ln for ln in lines if "does not depend on any axioms" in ln]
    std_axiom_lines = [ln for ln in lines if "depends on axioms: [propext, Quot.sound]" in ln]
    assert len(zero_axiom_lines) == 5
    assert len(std_axiom_lines) == 24
