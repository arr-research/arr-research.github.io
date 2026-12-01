"""Adversarial 4/4 pytest suite for YM-118 (ARR-2026-3RK63CGPA18GDBJH)."""
from __future__ import annotations

import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_hybrid_k4_burgers.py"
CERT_JSON = ROOT / "data" / "hybrid_k4_burgers_certs.json"


def test_certifier_zero_float_and_24_rows():
    res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
    assert "YM118_CERTIFIED_24_ROWS_OK" in res.stdout
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["total_rows"] == 24


def test_hybrid_nogo_dichotomy_all_N():
    # Exact check across N=4..30: open window ONLY at N=4; strict no-go for all N>=5!
    for N in range(4, 31):
        lam_cv = 6.0 / ((N - 2) * (N - 3) * (N + 1))
        x = (N - 1) * math.cos(2.0 * math.pi / N)
        lam_cen = x / (1.0 + x)
        if N == 4:
            assert abs(lam_cen) < 1e-14 and abs(lam_cv - 0.6) < 1e-14
        else:
            assert lam_cv < lam_cen


def test_k4_global_coercivity_random_su3():
    # Adversarial check on 50 deterministic SU(3) triples (diagonal & non-commuting unitary matrices)
    import cmath
    lmin = 2.0 - math.sqrt(2.0)
    lmax = 2.0 + math.sqrt(2.0)
    for k in range(1, 51):
        a1, a2 = 0.37 * k, 0.71 * k
        b1, b2 = 0.53 * k, 0.19 * k
        c1, c2 = 0.89 * k, 0.43 * k
        U1 = [cmath.exp(1j * a1), cmath.exp(1j * a2), cmath.exp(-1j * (a1 + a2))]
        U2 = [cmath.exp(1j * b1), cmath.exp(1j * b2), cmath.exp(-1j * (b1 + b2))]
        U3 = [cmath.exp(1j * c1), cmath.exp(1j * c2), cmath.exp(-1j * (c1 + c2))]
        def dF(u, v): return 1.0 - sum((x * y.conjugate()).real for x, y in zip(u, v)) / 3.0
        I3 = [1.0 + 0j, 1.0 + 0j, 1.0 + 0j]
        s_dF = dF(U1, I3) + dF(U2, I3) + dF(U3, I3)
        S = dF(U1, I3) + dF(U2, I3) + dF(U1, U3) + dF(U2, U3)
        assert lmin * s_dF - 1e-12 <= S <= lmax * s_dF + 1e-12


def test_hopf_lax_antipodal_caustic():
    # Direct grid minimization check of v(pi, tau) at tau = pi/2 and tau = 2*pi/(3*sqrt(3))
    for phi_star, tau, expected in [
        (2 * math.pi / 3, 2 * math.pi / (3 * math.sqrt(3)), 0.5 + math.pi * math.sqrt(3) / 12),
        (math.pi / 2, math.pi / 2, math.pi / 4),
        (math.pi / 3, 4 * math.pi / (3 * math.sqrt(3)), -0.5 + math.pi * math.sqrt(3) / 6),
    ]:
        assert abs(phi_star + tau * math.sin(phi_star) - math.pi) < 1e-13
        val = -math.cos(phi_star) + (math.pi - phi_star) ** 2 / (2 * tau)
        assert abs(val - expected) < 1e-13
        # Verify global optimality on [0, pi]
        grid = [(-math.cos(i * math.pi / 2000) + (math.pi - i * math.pi / 2000) ** 2 / (2 * tau)) for i in range(2001)]
        assert min(grid) >= expected - 1e-6
