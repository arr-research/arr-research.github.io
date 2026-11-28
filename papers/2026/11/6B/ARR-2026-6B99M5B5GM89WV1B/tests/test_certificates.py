"""
test_certificates.py — Automated verification test suite for
"One-Factorization Polymer Bounds and Sharp Complex Zero-Free Discs
 for d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory"
"""
import json
import math
import os
import sys
from fractions import Fraction
import numpy as np
import mpmath as mp

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src", "python"))

import certify_zerofree as cz


def test_su2_exact_integrals_vs_quadrature():
    # Integrate smoothly on [0, pi/2] (no cusp at pi/2!) where 4/pi int_0^{pi/2} cos^m sin^2 = J_m
    nodes, weights = np.polynomial.legendre.leggauss(64)
    th = 0.25 * np.pi * (nodes + 1.0)
    w = 0.25 * np.pi * weights * (4.0 / np.pi) * (np.sin(th) ** 2)
    for m in range(1, 13):
        exact = cz.iv_hi(cz.J_iv(m))
        num = float(np.sum(w * (np.cos(th) ** m)))
        assert abs(exact - num) < 1e-14, f"Mismatch at m={m}: {exact} vs {num}"


def test_su2_chi1_L3_antiderivative():
    nodes, weights = np.polynomial.legendre.leggauss(256)
    th = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights * (2.0 / np.pi) * (np.sin(th) ** 2)
    num = float(np.sum(w * (np.abs(4 * np.cos(th) ** 2 - 1) ** 3)))

    def F(t):
        return 0.5 * (t + math.sin(2 * t) - math.sin(4 * t) / 4 - math.sin(6 * t) / 6 - math.sin(8 * t) / 8)

    exact = (4.0 / math.pi) * (2.0 * F(math.pi / 3.0) - F(math.pi / 2.0))
    assert abs(exact - num) < 1e-6  # piecewise smooth at pi/3


def test_su3_laurent_moments_vs_weyl_grid():
    ng = 96
    pts = np.linspace(-np.pi, np.pi, ng, endpoint=False) + np.pi / ng
    A, B = np.meshgrid(pts, pts)
    C = -(A + B)
    V2 = (4 * np.sin(0.5 * (A - B)) ** 2) * (4 * np.sin(0.5 * (A - C)) ** 2) * (4 * np.sin(0.5 * (B - C)) ** 2)
    W = V2 / (6.0 * ng ** 2)
    TR = np.exp(1j * A) + np.exp(1j * B) + np.exp(1j * C)
    om = np.exp(2j * np.pi / 3.0)
    re0, re1, re2 = np.real(TR), np.real(om * TR), np.real((om ** 2) * TR)

    for m in range(1, 7):
        mm = cz.SU3_MOMENTS[m]
        h0, h1, h2 = re0 ** m, re1 ** m, re2 ** m
        p1 = (h0 + (om ** 2) * h1 + om * h2) / 3.0
        p0 = (h0 + h1 + h2) / 3.0
        mean_num = float(np.sum(W * np.real(p0)))
        assert abs(float(mm["mean"]) - mean_num) < 1e-12
        p0c = p0 - mean_num
        assert abs(float(mm["l2_1"]) - float(np.sum(W * np.abs(p1) ** 2))) <= 1e-12 * max(1.0, float(mm["l2_1"]))
        assert abs(float(mm["l4_1"]) - float(np.sum(W * np.abs(p1) ** 4))) <= 1e-12 * max(1.0, float(mm["l4_1"]))
        assert abs(float(mm["l2_0"]) - float(np.sum(W * np.abs(p0c) ** 2))) <= 1e-12 * max(1.0, float(mm["l2_0"]))
        assert abs(float(mm["l4_0"]) - float(np.sum(W * np.abs(p0c) ** 4))) <= 1e-12 * max(1.0, float(mm["l4_0"]))


def test_k4_and_k6_one_factorizations():
    # K_4: 3 perfect matchings covering all 6 unordered pairs
    M4 = [
        {(0, 1), (2, 3)},
        {(0, 2), (1, 3)},
        {(0, 3), (1, 2)},
    ]
    all4 = {(i, j) for i in range(4) for j in range(i + 1, 4)}
    assert set().union(*M4) == all4
    assert sum(len(m) for m in M4) == len(all4)
    for m in M4:
        verts = [v for e in m for v in e]
        assert len(verts) == len(set(verts)) == 4

    # K_6: 5 perfect matchings covering all 15 unordered pairs
    M6 = [
        {(0, 5), (1, 4), (2, 3)},
        {(1, 5), (2, 0), (3, 4)},
        {(2, 5), (3, 1), (4, 0)},
        {(3, 5), (4, 2), (0, 1)},
        {(4, 5), (0, 3), (1, 2)},
    ]
    M6_norm = [{(min(a, b), max(a, b)) for a, b in m} for m in M6]
    all6 = {(i, j) for i in range(6) for j in range(i + 1, 6)}
    assert set().union(*M6_norm) == all6
    assert sum(len(m) for m in M6_norm) == len(all6)
    for m in M6_norm:
        verts = [v for e in m for v in e]
        assert len(verts) == len(set(verts)) == 6


def test_all_9_certificates_pass():
    with open(os.path.join(ROOT, "certificates", "certificates.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    certs = data["certificates"]
    assert len(certs) == 9
    for name, c in certs.items():
        assert c["PASS"] is True, f"Certificate {name} failed!"
        for k, r in c["ratios"].items():
            assert r < 1.0, f"Certificate {name} ratio {k}={r} >= 1"


def test_su2_4d_beats_previous_record():
    with open(os.path.join(ROOT, "certificates", "certificates.json"), "r", encoding="utf-8") as f:
        certs = json.load(f)["certificates"]
    assert certs["su2_4d_nocube"]["r_float"] >= 0.153
    assert certs["su2_4d_L3"]["r_float"] >= 0.171
    assert certs["su2_4d_L4"]["r_float"] >= 0.175
    assert certs["su3_4d_L3"]["r_float"] >= 0.323
    assert certs["su3_4d_L4"]["r_float"] >= 0.332
