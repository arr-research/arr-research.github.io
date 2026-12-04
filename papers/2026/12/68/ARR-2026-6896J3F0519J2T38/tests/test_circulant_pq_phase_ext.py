from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC_DIR))

import verify_circulant_pq_phase_ext as v


def test_ast_zero_float_and_m1():
    assert v.ast_zero_float_audit(Path(v.__file__).resolve()) == (0, 0, 0)
    m1 = v.verify_m1_phase_curve_and_universal_bound()
    assert len(m1["samples"]) == 5
    assert all(s["eulerian_overlap"] and s["gd_identity_overlap"] and s["below_B_max_inf"] for s in m1["samples"])


def test_m2_reentrant_phase_transition_and_asymptotics():
    m2 = v.verify_m2_reentrant_transition_and_asymptotics()
    assert m2["witness_q22"]["strict_reentrant_B"] == "327/2500"
    assert m2["witness_q202"]["Q"] == "101/100"


def test_m3_algebraic_ladder_and_cubic_free_q3():
    m3 = v.verify_m3_algebraic_ladder_and_cubic_free_q3() if hasattr(v, "verify_m3_algebraic_ladder_and_cubic_free_q3") else v.verify_m3_algebraic_ladder_and_q3_test()
    assert m3["Q_3_2_exact"] == "7/25"
    assert m3["Q_3_2_pythagorean"] == [7, 24, 25]
    assert m3["Q_2_exact"] == "1/3"


def test_m4_universal_all_q_landau_criticality():
    m4 = v.verify_m4_landau_criticality_all_q()
    assert m4["q2_boundary_point"]["J4"] == "4"
    assert len(m4["q2_perfect_square_grid"]) == 4
