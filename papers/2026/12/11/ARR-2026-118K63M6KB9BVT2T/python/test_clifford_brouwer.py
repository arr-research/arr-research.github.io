"""Pytest suite for Non-Abelian Gauge-Covariant Brouwer Theory & Clifford-Radon-Hurwitz Bott Periodicity."""

from verify_clifford_brouwer import (
    cert_ast_audit,
    cert_bott_periodicity,
    cert_k4_z2_vs_u1,
    cert_k5_su2,
    cert_k6_su2,
    cert_k10_so8_dyadic,
    cert_kerdock_k128,
    nu2,
    radon_hurwitz,
)


def test_ast_zero_float():
    res = cert_ast_audit()
    assert res["ast_pure_zero_float"] is True
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["banned_imports"] == []


def test_k4_z2_vs_u1_separation():
    res = cert_k4_z2_vs_u1()
    assert res["z2_total_signings"] == 64
    assert res["H_sq_equals_3I4"] is True
    assert res["z2_max_S2_exact"] == "7 + sqrt(5)"
    assert res["u1_sic_S2_exact"] == "6 + 2*sqrt(3)"


def test_k5_su2_exact_clifford():
    res = cert_k5_su2()
    assert res["all_10_links_exact_SU2"] is True
    assert res["brouwer_bound"] == 16


def test_k6_su2_exact_clifford():
    res = cert_k6_su2()
    assert res["all_15_links_exact_SU2"] is True
    assert res["brouwer_bound"] == 25


def test_k10_so8_dyadic_rational():
    res = cert_k10_so8_dyadic()
    assert res["all_45_links_exact_SO8_det1"] is True
    assert res["denominators"] == [1, 8, 16]
    assert res["normalized_S64"] == 84
    assert res["excess"] == 3


def test_bott_periodicity_and_non_monotonicity():
    res = cert_bott_periodicity()
    assert res["su2_beats_odd_ranks_k5_k6"] is True
    assert 8 in res["first_resonances_d_le_128"]
    # Explicit non-monotonicity check: SU(2) > SU(3)
    assert 2 * nu2(2) + 4 == 6 > 4 == 2 * nu2(3) + 4
    # Exact octonionic resonance at d = 8 and d = 128
    assert radon_hurwitz(8) + 2 == 10 == 2 * nu2(8) + 4
    assert radon_hurwitz(128) + 2 == 18 == 2 * nu2(128) + 4


def test_kerdock_k128_real_mub():
    res = cert_kerdock_k128()
    assert res["kerdock_set_size"] == 8
    assert res["real_mubs_verified"] == 8
    assert res["exact_excess_lower_bound"] == 216
