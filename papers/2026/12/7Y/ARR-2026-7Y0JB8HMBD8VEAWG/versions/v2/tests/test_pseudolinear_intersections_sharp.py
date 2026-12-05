import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))

import verify_pseudolinear_intersections_sharp as mod


def test_ast_zero_float_and_stdlib_only():
    res = mod.check_5_ast_zero_float_audit()
    assert res["status"] == "PASS"
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["ast_div_nodes"] == 0
    assert res["disallowed_imports"] == 0


def test_parametric_capacity_and_both_12v_forest_witnesses():
    res = mod.check_1_parametric_capacity_and_forest_witnesses()
    assert res["status"] == "PASS"
    assert res["k7_unique"] == [(1, 4, 4)]
    assert res["strict_gains_mu20_D10"] == 111
    assert res["T12_verified"] is True
    assert res["F12_verified"] is True


def test_extremal_classification_and_star_triangle_exhaustive():
    res = mod.check_2_extremal_classification_and_star_triangle()
    assert res["status"] == "PASS"
    assert res["nonempty_simple_graphs_v3_to_v6"] == 33860
    assert res["intersecting_graphs_star_or_triangle"] == 299


def test_odd_odd_25_exact_z_and_full_strict_gp():
    res = mod.check_3_odd_odd_exact_realizations()
    assert res["status"] == "PASS"
    assert res["odd_odd_verified"] == 25
    assert res["odd_odd_strict_gp"] == 25


def test_even_even_even_odd_transition_graphs_and_multi_triangles():
    res = mod.check_4_even_parity_and_multi_triangle_realizations()
    assert res["status"] == "PASS"
    assert res["even_even_verified_and_strict_gp"] == 16
    assert res["even_odd_verified_and_strict_gp"] == 20
    assert res["multi_triangle_strict_gp_totals"] == {"3": 18, "4": 36, "5": 60}


def test_transition_graph_exact_cycles_even_even_and_even_odd():
    # Direct unit test confirming true full transition graph H uses both P and Q consecutive sides
    P_ee = mod.build_even_fan(4, 1, 10, False, 3)
    Q_ee = mod.build_even_fan(6, 10, 1, True, 11)
    X, e_cnt, c, mu, _, H_edges, _ = mod.analyze_polygon_pair(P_ee, Q_ee)
    assert (X, e_cnt, c, mu) == (24, 0, 10, 0)
    comps, degs = mod.graph_component_sizes(c, H_edges)
    assert comps == [4, 6] and all(d == 2 for d in degs)

    P_eo = mod.build_even_fan(4, 1, 10, False, 5)
    Q_eo = mod.build_odd_comb_for_even(5, 13)
    X2, e_cnt2, c2, mu2, _, H_edges2, _ = mod.analyze_polygon_pair(P_eo, Q_eo)
    assert (X2, e_cnt2, c2, mu2) == (16, 4, 5, 0)
    comps2, degs2 = mod.graph_component_sizes(c2, H_edges2)
    assert comps2 == [5] and all(d == 2 for d in degs2)
