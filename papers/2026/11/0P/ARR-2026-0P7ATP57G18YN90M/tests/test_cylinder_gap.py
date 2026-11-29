import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "python"))
import certify_cylinder_gap as ccg


def test_su3_moments_up_to_24():
    moms = ccg.compute_su3_retrace_moments(24)
    assert len(moms) == 25
    assert moms[:7] == [
        Fraction(1), Fraction(0), Fraction(1, 2), Fraction(1, 4),
        Fraction(3, 4), Fraction(15, 16), Fraction(65, 32),
    ]
    # Every moment is strictly nonnegative by Schur character positivity
    assert all(m >= 0 for m in moms)


def test_riccati_bessel_double_enclosure():
    res = ccg.certify_su2_cylinders()
    assert len(res) == 8
    for name, c in res.items():
        assert c["PASS"] is True, name
        assert c["riccati_gap_lo"] < c["gap_lo"] <= c["gap_hi"] < c["riccati_gap_hi"]
        assert c["riccati_norm2_lo"] < c["norm2_lo"] <= c["norm2_hi"] < 1.0


def test_su3_cylinders_and_trace_dominance():
    moms = ccg.compute_su3_retrace_moments(24)
    res = ccg.certify_su3_cylinders(moms)
    assert len(res) == 6
    for name, c in res.items():
        assert c["PASS"] is True, name
        assert c["conv_r3_lo"] < c["r3_lo"] <= c["r3_hi"] < 1.0
        assert c["norm2_lo"] > 0.0
        assert c["certified_gap_lo"] > 0.0
    # Verify exact fundamental dominance is proven rigorously via trace-tail at strong coupling
    assert res["su3_L2_b03"]["exact_fund_dominance"] is True


def test_all_20_certificates_export():
    ccg.main()
    p = os.path.join(os.path.dirname(__file__), "..", "certificates", "cylinder_gap_certs.json")
    data = json.load(open(p, encoding="utf-8"))
    assert len(data["su2_cylinders"]) == 8
    assert len(data["su3_cylinders"]) == 6
    assert len(data["spatial_slabs"]) == 6
    for grp in ("su2_cylinders", "su3_cylinders", "spatial_slabs"):
        for k, v in data[grp].items():
            assert v["PASS"] is True, k
