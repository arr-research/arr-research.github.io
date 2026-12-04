from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import verify_cerny_v2 as v


def test_zero_float_ast_audit() -> None:
    assert v.ast_audit(Path(v.__file__).resolve()) == (0, 0, 0)


def test_skew_bollobas_all_s_maxima_and_5_over_96() -> None:
    assert v.m_g_exact(2) == Fraction(5, 96)
    assert v.m_g_exact(3) == Fraction(3, 98)
    assert v.m_g_exact(4) == Fraction(13, 600)
    assert v.phi_s(2, Fraction(1, 4)) == Fraction(5, 96)
    assert v.g_fibre_part((3, 7)) == v.g_fibre_part((5, 5)) == 40
    assert v.g_fibre_part((4, 8)) == 74 > 70 == v.g_fibre_part((6, 6))


def test_monolith_realizability_extreme_partitions() -> None:
    for parts in ((2, 6), (4, 8), (2, 2, 5), (4, 4, 4, 4, 4, 22), (3, 3, 3, 3, 3, 3, 17)):
        n, gens, sigma = v.build_monolith_automaton(parts)
        gen_list = list(gens.values())
        assert v.is_strongly_connected(n, gen_list)
        assert v.is_synchronizing_pair_bfs(n, gen_list)
        congs = {v.generated_congruence(n, gen_list, (i, j)) for i in range(n) for j in range(i + 1, n)}
        assert congs == {sigma, (tuple(range(n)),)}


def test_full_verification_suite_and_report() -> None:
    report = v.run_all_checks()
    assert report["overall"] == "ALL_PASS"
    assert len(report["monolith_realizability_audits"]) == 18
    assert report["pair_sum_F_discrete_thresholds"]["6"]["first_multiple_of_s_n"] == 42
    assert report["pair_sum_F_discrete_thresholds"]["7"]["first_multiple_of_s_n"] == 35
    # Verify squarefree reduction consistency at s = 7 (D_7 = 18 -> sqrt(2))
    s7 = [row for row in report["pair_sum_F_classification"] if row["s"] == 7][0]
    assert s7["squarefree_radicand"] == 2
    assert s7["number_field"] == "Q(sqrt(2)) \\ Q"
