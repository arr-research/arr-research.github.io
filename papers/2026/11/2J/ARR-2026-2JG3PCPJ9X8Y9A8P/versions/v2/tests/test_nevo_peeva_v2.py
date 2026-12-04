import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import verify_nevo_peeva_v2 as v


def test_ast_zero_float_clean():
    res = v.ast_zero_float_audit(ROOT / "src" / "verify_nevo_peeva_v2.py")
    assert res["clean"] is True
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["banned_imports"] == 0


def test_12v_icosahedral_uniqueness():
    res = v.verify_12_vertex_icosahedral_uniqueness()
    assert res["d5_inequivalent_profiles"] == 10
    assert res["total_survivors"] == 1
    assert res["unique_icosahedron"] is True


def test_rp2_21v_and_moore_family_exact_homology():
    n, tris = v.build_rp2_21v()
    st = v.check_flag_no_square(n, tris)
    assert st["V"] == 21 and st["E"] == 60 and st["F"] == 40
    assert st["is_flag_no_square_2complex"] is True
    hom = v.reduced_betti_2complex(n, tris)
    assert hom["F2"]["b2_tilde"] == 1
    assert hom["Q"]["b2_tilde"] == 0
    assert hom["F3"]["b2_tilde"] == 0

    for m in (2, 3, 5, 6):
        nm, tm, be = v.build_moore_km(m)
        assert nm == 10 * m + 6
        assert v.check_flag_no_square(nm, tm)["is_flag_no_square_2complex"] is True
        du = v.check_dual_connectivity(nm, tm, be)
        assert du["dual_graph_connected"] is True
        assert du["every_interior_edge_deg_2"] is True
        assert du["boundary_edge_multiplicities"] == [m]
        hm = v.reduced_betti_2complex(nm, tm, primes=(0, 2, 3, 5))
        assert hm["Q"]["b2_tilde"] == 0
        for p in (2, 3, 5):
            assert hm[f"F{p}"]["b2_tilde"] == (1 if m % p == 0 else 0)


def test_hall_and_takayama_benchmarks():
    hb = v.verify_hall_engine_and_takayama_benchmarks()
    assert hb["c5_takayama_q2_saturated"] is True
    assert hb["non_gap_free_lemma12_fails_on_2K3"] is True
