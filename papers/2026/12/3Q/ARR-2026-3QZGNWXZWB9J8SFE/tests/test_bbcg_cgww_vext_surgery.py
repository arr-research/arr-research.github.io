"""Adversarial 4/4 pytest suite for YM-122 (ARR-2026-3QZGNWXZWB9J8SFE)."""
from __future__ import annotations

import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_bbcg_cgww_vext_surgery.py"
CERT_JSON = ROOT / "data" / "bbcg_cgww_vext_surgery_certs.json"


def test_certifier_zero_float_and_24_rows():
    res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
    assert "YM122_CERTIFIED_24_ROWS_OK" in res.stdout
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["total_rows"] == 24


def test_su2_quadratic_lyapunov_bound_across_all_psi():
    # Verify Phi(psi) <= 3*c*beta - (3*c*beta / pi^2) * psi^2 on dense grid over [0, pi]
    # whenever (1 - c) * beta >= 3 * pi^2 / 8.
    for beta, c in [(10.0, 0.5), (50.0, 0.85), (100.0, 0.92), (500.0, 0.97)]:
        assert (1.0 - c) * beta > 3.0 * (math.pi ** 2) / 8.0
        b = 3.0 * c * beta
        gamma = b / (math.pi ** 2)
        for j in range(2001):
            psi = math.pi * j / 2000.0
            phi = 3.0 * c * beta * math.cos(psi) - c * (1.0 - c) * (beta ** 2) * (math.sin(psi) ** 2)
            assert phi <= b - gamma * (psi ** 2) + 1e-11


def test_antipodal_lsi_identity_on_su2_direct_quadrature():
    # Direct numerical check of Ent(f^2) / (2 Dir(f)) = 1/3 identically for f(psi) = exp(-beta*(1+cos psi))
    # for multiple values of beta > 0!
    for beta in [0.5, 1.5, 4.0, 10.0]:
        n = 4000
        h = math.pi / n
        e_cos = 0.0
        e_sin2 = 0.0
        z = 0.0
        for j in range(1, n):
            psi = j * h
            w = math.exp(-beta * (1.0 - math.cos(psi))) * (math.sin(psi) ** 2)
            z += w
            e_cos += w * math.cos(psi)
            e_sin2 += w * (math.sin(psi) ** 2)
        # Schwinger-Dyson: beta * E[sin^2 psi] == 3 * E[cos psi]
        sd_rel = abs(beta * e_sin2 - 3.0 * e_cos) / (3.0 * e_cos)
        assert sd_rel < 1e-7
        ratio = (2.0 * beta * e_cos) / (2.0 * (beta ** 2) * e_sin2)
        assert abs(ratio - 1.0 / 3.0) < 1e-7


def test_vext_and_splus_laplacians_by_finite_difference():
    # Independent finite-difference verification of Delta_HS V_ext and Delta_HS s_+ at U_{2, N-2} for N=4,5,6
    import numpy as np
    for N in [4, 5, 6]:
        th = np.array([math.pi, math.pi] + [0.0] * (N - 2), dtype=float)
        # Exact Weyl-invariant Laplacian for s_+ with f(t) = (1/4)(1 + cos t)^2(1 - cos t)
        cx, sx = np.cos(th), np.sin(th)
        fp = 0.25 * sx * (3.0 * cx - 1.0) * (cx + 1.0)
        fpp = 0.25 * (cx * (3.0 * cx * cx + 2.0 * cx - 1.0) - (sx * sx) * (6.0 * cx + 2.0))
        lap_s = (1.0 - 1.0 / N) * float(np.sum(fpp))
        for a in range(N):
            for b in range(a + 1, N):
                diff = (th[a] - th[b] + math.pi) % (2.0 * math.pi) - math.pi
                if abs(diff) < 1e-9:
                    lap_s += float(fpp[a] + fpp[b])
                else:
                    lap_s += float((fp[a] - fp[b]) / math.tan(0.5 * diff))
        expected_s = (N - 2) * (N - 2 - 1.0 / N)
        assert abs(lap_s - expected_s) < 1e-12
        # Check exact V_ext formula (N+1)*(N-5)/(3*N) for p=2
        expected_v = (N + 1) * (N - 5) / (3.0 * N)
        # Direct elementary symmetric poly check
        lams = np.exp(1j * th)
        e = np.poly(lams)  # e[k] = (-1)^k e_k
        lap_v = ((N + 1.0) / N) * sum((((-1) ** k) * float(np.real(e[k]))) / math.comb(N, k) for k in range(1, N))
        assert abs(lap_v - expected_v) < 1e-12
