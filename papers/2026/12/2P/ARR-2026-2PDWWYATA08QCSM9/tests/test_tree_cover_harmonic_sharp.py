import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))

import verify_tree_cover_harmonic_sharp as mod


def test_ast_zero_float():
    assert mod.ast_audit_self() == {"float_lits": 0, "float_calls": 0, "div_ops": 0}


def test_home_only_exact():
    res = mod.test_theorem1_home_only()
    assert res["even_k_checked"] == 14
    assert res["brute_H3_H5"] == "PASS"


def test_harmonic_supergrid_and_barrier():
    res = mod.test_theorem2_bipartite_and_harmonic_supergrid()
    assert res["H23_perms"] == 6
    assert res["H35_perms"] == 120
    assert res["H48_perms"] == 40320
    assert res["m_star_2_exact"] == 3


def test_recursion_crossover_and_3alpha():
    res = mod.test_theorem3_recursion_constants_and_crossover()
    assert res["crossover_k"] == 27
    assert res["crossover_K"] == 14
    assert res["N_checked_5sqrt"] == 10000
    assert mod.test_theorem4_distortion_3alpha()["tightness_3alpha"] == "PASS"
