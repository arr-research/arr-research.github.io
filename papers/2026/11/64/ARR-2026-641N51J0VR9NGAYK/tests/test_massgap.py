import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "python"))
import certify_massgap as cm


def test_extremal_forests():
    info = cm.verify_forests()
    assert info["d3_mod3_uniform_degree"] == 7
    assert info["d4_mod2_uniform_degree"] == 12
    assert info["d_ge_4_parity_lift_mask"] == 3
    assert info["d_ge_4_lift_verified_on_all_16_residues"] is True


def test_su3_exact_retrace_moments():
    moms = cm.compute_su3_retrace_moments(10)
    expected = [
        Fraction(1), Fraction(0), Fraction(1, 2), Fraction(1, 4),
        Fraction(3, 4), Fraction(15, 16), Fraction(65, 32), Fraction(231, 64),
        Fraction(973, 128), Fraction(1995, 128), Fraction(4347, 128),
    ]
    assert moms[:11] == expected


def test_dimensional_crossover():
    # In d = 3, mod-3 forest c* = 1/7 strictly beats 3D even-star c*_star(3) = (sqrt(17)-3)/8
    c_for3 = 1.0 / 7.0
    c_star3 = (17 ** 0.5 - 3.0) / 8.0
    assert c_for3 > c_star3
    # In d >= 4, even-star strictly beats Jensen forest 1/(6d-12)
    for d in (4, 5, 6, 7, 8):
        c_star_d = ((4 * d * d - 8 * d + 5) ** 0.5 - (2 * d - 3)) / (4 * (d - 1))
        assert c_star_d > 1.0 / (6 * d - 12)


def test_all_18_certificates_pass():
    cm.main()
    p = os.path.join(os.path.dirname(__file__), "..", "certificates", "massgap_certs.json")
    data = json.load(open(p, encoding="utf-8"))
    assert len(data["certificates"]) == 18
    for name, c in data["certificates"].items():
        assert c["PASS"] is True, name
        assert c["theta_hi"] < 1.0, name
        assert c["one_minus_theta_lo"] > 0.0, name
        assert c["direct_decay_rate_lo"] > 0.0, name
    # Verify SU(3) 4D Weingarten-Russo-Dye reaches 0.3055 and 3D reaches 0.472
    assert data["certificates"]["su3_4d_bew_star"]["beta_float"] >= 0.3055
    assert data["certificates"]["su3_3d_bew_forest3"]["beta_float"] >= 0.472
    assert data["certificates"]["su3_5d_bew_star"]["beta_float"] >= 0.226
    assert data["certificates"]["su3_6d_bew_star"]["beta_float"] >= 0.180
    # Verify 3D SU(2) mod-3 forest reaches 0.571 > 3D star 0.5615
    assert data["certificates"]["su2_3d_forest3"]["beta_float"] >= 0.571
