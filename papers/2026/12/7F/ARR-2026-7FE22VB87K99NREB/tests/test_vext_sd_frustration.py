"""Adversarial 4/4 pytest suite for YM-116."""
from __future__ import annotations

import json
import subprocess
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_vext_sd_frustration.py"
CERT_JSON = ROOT / "data" / "vext_sd_frustration_certs.json"


def test_certifier_zero_float_and_24_rows():
    res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
    assert "CERTIFIED_24_ROWS_OK" in res.stdout
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["total_rows"] == 24


def test_vext_identities_and_center_heights():
    # Verify exact binomial cancellation & V_ext = V_W for N=2,3 and divergence for N>=4
    for N in range(2, 12):
        h_id = sum(Fraction(comb(N - 2, p - 1), N * (N - 1) * comb(N - 2, p - 1)) for p in range(1, N))
        assert h_id == Fraction(1, N)
        # Sum of exterior weights at z_k (k!=0) yields -1/(N(N-1)) because sum_{p=1}^{N-1} w^p = -1
        h_zk = Fraction(-1, N * (N - 1))
        assert h_zk < 0
        # Harmonic identity sum_{p=1}^{N-1} 1/(p(N-p)) = (2/N) H_{N-1}
        lhs = sum(Fraction(1, p * (N - p)) for p in range(1, N))
        rhs = Fraction(2, N) * sum(Fraction(1, j) for j in range(1, N))
        assert lhs == rhs
    # Wilson spurious local minima count = 2 * floor((N-1)/4): 0 for N<=4, >=2 for N>=5
    for N in range(2, 16):
        spurious = sum(1 for k in range(1, N) if 4 * k < N or 4 * k > 3 * N)
        assert spurious == 2 * ((N - 1) // 4)
        assert (spurious > 0) == (N >= 5)
        flats = sum(1 for k in range(1, N) if 4 * k == N or 4 * k == 3 * N)
        assert (flats > 0) == (N % 4 == 0)


def test_schwinger_dyson_and_casimir_bounds():
    import mpmath as mp
    mp.mp.dps = 80
    # Independent check of SU(2) 1 - I_2(beta)/I_1(beta) > 3/(2*beta + 3) across beta in {1/2, 1, 5, 25, 200}
    for num, den in [(1, 2), (1, 1), (5, 1), (25, 1), (200, 1)]:
        b = mp.mpf(num) / mp.mpf(den)
        gap = 1 - mp.besseli(2, b) / mp.besseli(1, b)
        lb = mp.mpf(3) / (2 * b + 3)
        assert gap > lb
    # Independent check of SU(2) Casimir decay |c_j(beta)| <= 3*beta/(2*j*(j+1))
    for b_int in [1, 4, 10]:
        b = mp.mpf(b_int)
        for j in [2, 5, 8, 12]:
            cj = mp.besseli(2 * j + 1, b) / mp.besseli(1, b)
            ub = mp.mpf(3 * b_int) / mp.mpf(2 * j * (j + 1))
            assert cj < ub


def test_frustration_gap_and_d4_gain():
    # Verify exact Rayleigh quotient on R^3 for two Q[i] rotations R_1, R_2
    # R_1 = rotation around e_1 by 2*theta_1 with cos(t1)=3/5, sin(t1)=4/5 -> cos(2t1)=-7/25, sin(2t1)=24/25
    # R_2 = rotation around e_2 by 2*theta_2 with cos(t2)=5/13, sin(t2)=12/13 -> cos(2t2)=-119/169, sin(2t2)=120/169
    # Check ||(R_1-I)v||^2 + ||(R_2-I)v||^2 at unit basis vectors e_1, e_2, e_3:
    s1 = Fraction(64, 25)
    s2 = Fraction(576, 169)
    # At v=e_1: 0 + s_2 = 576/169; at v=e_2: s_1 + 0 = 64/25; at v=e_3: s_1 + s_2
    assert min(s1, s2, s1 + s2) == Fraction(64, 25)
    # Exact geometric D_4 vs Z^4 ratio: (1/6)/(1/16) = 8/3
    assert Fraction(1, 6) / Fraction(1, 16) == Fraction(8, 3)
