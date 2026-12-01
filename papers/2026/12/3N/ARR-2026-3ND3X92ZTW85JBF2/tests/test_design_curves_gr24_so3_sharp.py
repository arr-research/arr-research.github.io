import pathlib
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import verify_design_curves_gr24_so3_sharp as mod


def test_ast_zero_float_audit():
    assert mod.run_ast_audit() == (0, 0, 0)


def test_frobenius_isometry_and_antipodal():
    x = (Fraction(3, 5), Fraction(4, 5), Fraction(0))
    y = (Fraction(5, 13), Fraction(0), Fraction(12, 13))
    dx = (Fraction(-4, 5), Fraction(3, 5), Fraction(2))
    dy = (Fraction(12, 13), Fraction(7), Fraction(-5, 13))
    P = mod.P_mat(x, y)
    assert mod.mat_mul4(P, P) == P
    assert mod.P_mat(tuple(-u for u in x), tuple(-v for v in y)) == P
    dP = mod.dP_mat(x, y, dx, dy)
    assert mod.frob_sq4(dP) == mod.dot(dx, dx) + mod.dot(dy, dy)


def test_resolvent_multilevel_and_km_t4_beat():
    s0, s2, s1 = mod.resolvent_so3_stats(2, Fraction(1, 4))
    assert s0**4 > s2 * s1 * (Fraction(277, 10) ** 2)
    assert 1215 * (355**2) * 100 < 16 * (113**2) * (277**2)
    g0, g2, g1 = mod.resolvent_gr24_stats(5, Fraction(1, 28))
    assert g0**4 > g2 * g1 * (Fraction(2338, 10) ** 2)


def test_full_main_certificate_ledger():
    payload = mod.main()
    assert payload["paper_id"] == "ARR-2026-3ND3X92ZTW85JBF2"
    assert len(payload["gr24_resolvent_boosts"]) == 4
    assert len(payload["so3_resolvent_boosts"]) == 4
    assert payload["gamma_3_oct"]["length_over_pi"] == 36
    assert payload["pure_geodesic_36"]["pol2_residuals_zero"] == 108
