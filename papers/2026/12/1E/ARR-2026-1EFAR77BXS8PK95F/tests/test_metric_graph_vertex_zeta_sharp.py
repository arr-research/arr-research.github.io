import sys
import pathlib

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

from fractions import Fraction
import verify_metric_graph_vertex_zeta_sharp as mod


def test_ast_zero_float_and_zero_div():
    fc, fcall, dops = mod.ast_audit_self()
    assert (fc, fcall, dops) == (0, 0, 0)


def test_catalan_and_positive_int_cdn():
    # Exact c_d(-m) 3-way check and c_d(n) sign classification
    assert mod.c_dm_poly(3, 2) == Fraction(3, 1)
    assert mod.c_dm_poly(4, 3) == Fraction(72, 1)
    assert mod.c_dm_poly(1, 4) == Fraction(-29, 1)
    assert mod.c_dm_poly(2, 7) == Fraction(0, 1)
    assert mod.c_dn_positive_int(1, 1) == Fraction(-1, 16)
    assert mod.c_dn_positive_int(2, 3) == Fraction(0, 1)
    assert mod.c_dn_positive_int(3, 2) == Fraction(2, 81) - Fraction(3, 64)
    assert mod.c_dn_positive_int(3, 2) == mod.c_dn_from_hypergeom_limit(3, 2)


def test_dipole_and_star_exact_laurent():
    for d in (2, 3, 4, 5):
        for k in (2, 3, 4):
            assert mod.exact_dipole_zeta1_closed(d, k) == mod.exact_dipole_zeta1_laurent(d, k)
    for d in (1, 2, 3, 4, 5):
        for k in (1, 2, 3, 4):
            assert mod.exact_star_zeta1_closed(d, k) == mod.exact_star_zeta1_laurent(d, k)


def test_full_certificate_ledger():
    cert = mod.run_all_verifications()
    assert cert["status"] == "ALL_PASS"
    assert cert["test2_finite_mesh_traces"]["checked_traces"] == 32
    assert cert["test5_kirchhoff_zeta1"]["dipole_checks"] == 19
    assert cert["test5_kirchhoff_zeta1"]["star_checks"] == 25
    assert len(cert["sha256"]) == 64
