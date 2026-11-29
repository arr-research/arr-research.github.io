from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "python"))

import certify_glueball_ratio as cg  # noqa: E402


def test_pieri_moments_exact():
    # SU(2): V_{2k} = Catalan(k) * ... wait: int_{SU(2)} (2 cos theta)^{2k} (2/pi) sin^2 theta dtheta = C_k (Catalan numbers: 1, 1, 2, 5, 14, 42)
    # Wait: (2 Re Tr U) = 4 cos theta! So V_0=1, V_2=4, V_4=32, V_6=320, V_8=3584!
    v2 = cg.exact_pieri_moments(2, 8)
    assert v2 == [1, 0, 4, 0, 32, 0, 320, 0, 3584]
    # SU(3): V_0=1, V_1=0, V_2=2, V_3=2 (det!), V_4=12
    v3 = cg.exact_pieri_moments(3, 4)
    assert v3[:5] == [1, 0, 2, 2, 12]


def test_exact_leading_asymptotics_su2_and_su3():
    v2 = cg.exact_pieri_moments(2, 24)
    v3 = cg.exact_pieri_moments(3, 24)
    c2 = cg.certify_case("t2", 4, 2, Fraction(1, 10**8), v2)
    c3 = cg.certify_case("t3", 4, 3, Fraction(1, 10**8), v3)
    # m_G / sigma_fund must bracket 4 strictly and tighten toward 4
    assert 2.9 < c2["ratio1_lo"] < 4.0 < c2["ratio1_hi"] < 5.2
    assert 2.8 < c3["ratio1_lo"] < 4.0 < c3["ratio1_hi"] < 5.4
    assert c2["rem_over_cube_hi"] < 1e-14
    assert c3["rem_over_cube_hi"] < 1e-13


def test_all_22_certificates_pass():
    res = cg.run_all_certificates(None)
    assert res["all_passed"] is True
    assert len(res["certificates"]) == 22
    for c in res["certificates"]:
        assert c["PASS"] is True
        assert 0 < c["sigma_lo"] < c["sigma_hi"]
        assert 0 < c["mG_lo"] < c["mG_hi"]
        assert 2.0 < c["ratio1_lo"] < 4.0 < c["ratio1_hi"] < 7.0
        assert c["rem_over_cube_hi"] < 0.2


def test_monotonic_tightening_toward_four():
    v3 = cg.exact_pieri_moments(3, 30)
    c_coarse = cg.certify_case("c1", 4, 3, Fraction(1, 10**5), v3)
    c_fine = cg.certify_case("c2", 4, 3, Fraction(1, 10**10), v3)
    assert c_fine["ratio1_lo"] > c_coarse["ratio1_lo"]
    assert c_fine["ratio1_hi"] < c_coarse["ratio1_hi"]
