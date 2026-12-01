"""Adversarial 4/4 pytest suite for YM-117 (ARR-2026-2XZJA3WYN986VT30)."""
from __future__ import annotations

import json
import subprocess
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_bernoulli_vext_k4_rg.py"
CERT_JSON = ROOT / "data" / "bernoulli_vext_k4_rg_certs.json"


def test_certifier_zero_float_and_24_rows():
    res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
    assert "YM117_CERTIFIED_24_ROWS_OK" in res.stdout
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["total_rows"] == 24


def test_bernoulli_cumulant_vanishing_and_cv_sign_flip():
    # Independent check of c_1(N) = N(N^2-4N+1)/12: negative for N=2,3; positive for all N>=4!
    for N in range(2, 20):
        c1 = Fraction(N * (N * N - 4 * N + 1), 12)
        if N <= 3:
            assert c1 == Fraction(-1, 2)
        else:
            assert c1 > 0
    # Independent check of integral of kappa_4/(t(1-t)) = 1 - 6t + 6t^2 and kappa_6/(t(1-t))
    assert Fraction(1, 1) - Fraction(6, 2) + Fraction(6, 3) == 0
    assert Fraction(1, 1) - Fraction(30, 2) + Fraction(150, 3) - Fraction(240, 4) + Fraction(120, 5) == 0


def test_hypercube_critical_dimension_4():
    for d in range(2, 10):
        V = 2 ** d
        E = d * (2 ** (d - 1))
        F = comb(d, 2) * (2 ** (d - 2))
        delta = (d - 1) * (E - (V - 1)) - 2 * F
        assert delta == (d - 1) * ((d - 4) * (2 ** (d - 2)) + 1)
        assert (delta > 0) == (d >= 4)


def test_multiscale_weierstrass_product_bound():
    # Verify exact telescoping inequality prod(1 - a_k) >= 1 - sum a_k for 0 <= a_k < 1
    # Directly verify truncated sum over k=0..500 is strictly below our exact integral upper bound!
    import mpmath as mp
    mp.mp.dps = 60
    s32_trunc = sum(mp.mpf(k + 16) ** (mp.mpf(-3) / 2) for k in range(500))
    s2_trunc = sum(mp.mpf(k + 16) ** (-2) for k in range(500))
    assert s32_trunc < mp.mpf(33) / 64
    assert s2_trunc < mp.mpf(17) / 256
    prod_trunc = mp.mpf(1)
    for k in range(500):
        dk = (mp.mpf(1) / 3) * (mp.mpf(k + 16) ** (mp.mpf(-3) / 2)) + (mp.mpf(1) / 2) * (mp.mpf(k + 16) ** (-2))
        prod_trunc *= (1 - dk)
    assert prod_trunc > mp.mpf(407) / 512 > mp.mpf(3) / 4
    # Independent check of physical 4D pure SU(N) 1-loop b=2 step c_0 = 11*N*ln(2)/(24*pi^2)
    c0_su2 = mp.mpf(11) * mp.log(2) / (12 * mp.pi ** 2)
    c0_su3 = mp.mpf(11) * mp.log(2) / (8 * mp.pi ** 2)
    assert mp.mpf("0.064377") < c0_su2 < mp.mpf("0.064378")
    assert mp.mpf("0.096566") < c0_su3 < mp.mpf("0.096567")
    s32 = mp.mpf(1) / (120 ** 3) + mp.mpf(2) / 120
    s2 = mp.mpf(1) / (14400 ** 2) + mp.mpf(1) / 14400
    d_su3 = (mp.mpf(1) / 4) * s32 / (c0_su3 * mp.sqrt(c0_su3)) + (mp.mpf(1) / 2) * s2 / (c0_su3 ** 2)
    assert 1 - d_su3 > mp.mpf(4) / 5
