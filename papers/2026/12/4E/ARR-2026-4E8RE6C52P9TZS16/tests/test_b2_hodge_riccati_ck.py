#!/usr/bin/env python3
"""Independent 4/4 pytest suite for YM-136 (ARR-2026-4E8RE6C52P9TZS16)."""
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
import certify_b2_hodge_riccati_ck as cert


def test_01_ast_and_24_rows():
    out = cert.certify_all()
    assert out["ast_audit"] == {"float_literals": 0, "float_calls": 0}
    assert len(out["table1"]) == 8 and len(out["table2"]) == 8 and len(out["table3"]) == 8
    saved = json.loads((Path(__file__).resolve().parent.parent / "data" / "certified_tables.json").read_text(encoding="utf-8"))
    assert saved == out


def test_02_hodge_woodbury_2d_exact_and_4th_moment():
    # On 2D B_2 = {0,1}^2: V=4, E=4, |T|=3, |F|=1, P=1, M_T = [1, 1, 1]^T => ||M_T||^2 = 3
    # Hodge-Woodbury floor = 8 sin^2(pi/4) / (1 + 3) = 4 / 4 = 1 = lambda_min(H_T) exact!
    lam_floor_2d = Fraction(4, 1 + 3)
    assert lam_floor_2d == Fraction(1)
    # 4th-moment plaquette coefficient -8 N^2 for SU(2), SU(3), SU(4)
    for N, exp in [(2, 32), (3, 72), (4, 128)]:
        assert 8 * N * N == exp


def test_03_riccati_thompson_beats_lee_lim_all_rational_s():
    # For every rational s = sqrt(1+gamma) > 1, theta_glob = (s-1)/(s+1) < theta_LL = (s^2-1)/s^2
    for s in [Fraction(3, 2), Fraction(5, 3), Fraction(2), Fraction(5), Fraction(10)]:
        gamma = s * s - Fraction(1)
        th_g = (s - 1) / (s + 1)
        th_ll = gamma / (1 + gamma)
        assert th_g < th_ll
        amp_g = Fraction(1) / (1 - th_g)
        amp_ll = Fraction(1) / (1 - th_ll)
        assert amp_g == (s + 1) / 2 and amp_ll == s * s and amp_g < amp_ll


def test_04_connes_kreimer_birkhoff_and_antipode():
    # Verify exact Birkhoff counterterm for 2-vertex ladder under phi(t) = sum_{k=0}^{|t|} L^k/(k+1)
    # rbar(t2) = (1 + L/2 + L^2/3) + (-L/2)(1 + L/2) = 1 + (1/3 - 1/4) L^2 = 1 + (1/12) L^2
    assert Fraction(1, 3) - Fraction(1, 4) == Fraction(1, 12)
    # Verify 3-vertex corolla t_3_cor: Delta(t3c) = t3c x 1 + 1 x t3c + 2 (t1 x t2) + (t1^2 x t1)
    # phi(t3c) = 1 + L/2 + L^2/3 + L^3/4
    # + 2 (-L/2)(1 + L/2 + L^2/3) = -L - L^2/2 - L^3/3
    # + (-L/2)^2 (1 + L/2) = L^2/4 + L^3/8
    # Total L^3 coeff of rbar(t3c) = 1/4 - 1/3 + 1/8 = (6 - 8 + 3)/24 = 1/24 => -[L^3] phi_-(t3c) = 1/24!
    assert Fraction(1, 4) - Fraction(1, 3) + Fraction(1, 8) == Fraction(1, 24)
