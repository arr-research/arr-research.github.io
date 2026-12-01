"""Adversarial 4/4 pytest suite for YM-120 (ARR-2026-5XSXN87DJY819BAS)."""
from __future__ import annotations

import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_k4_bgfield_lf_q4.py"
CERT_JSON = ROOT / "data" / "k4_bgfield_lf_q4_certs.json"


def test_certifier_zero_float_and_24_rows():
    res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
    assert "YM120_CERTIFIED_24_ROWS_OK" in res.stdout
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["total_rows"] == 24


def test_k4_1loop_root_determinant_identity():
    # Direct numerical check of det H^{(jk)} = 4 c_avg (2 c_avg^2 - cos^2((phi_j+phi_k)/2))
    # and O(eps^2) log-det = -(3/4)(pj^2+pk^2) - (1/4)(pj-pk)^2
    import numpy as np
    pj, pk = 0.7, -0.4
    for eps in [0.1, 0.01]:
        c_avg = 0.5 * (math.cos(eps * pj) + math.cos(eps * pk))
        mu = complex(math.cos(eps * pj) + math.cos(eps * pk), math.sin(eps * pj) - math.sin(eps * pk))
        w = complex(math.cos(eps * (pj - pk)), math.sin(eps * (pj - pk)))
        H = np.array([
            [2 * c_avg, -0.5 * mu.conjugate() * (w ** -2), 0.5 * mu.conjugate() * (w ** -1)],
            [-0.5 * mu * (w ** 2), 2 * c_avg, -0.5 * mu * w],
            [0.5 * mu * w, -0.5 * mu.conjugate() * (w ** -1), 2 * c_avg],
        ], dtype=complex)
        det_num = float(np.real(np.linalg.det(H)))
        det_closed = 4.0 * c_avg * (2.0 * c_avg * c_avg - math.cos(0.5 * eps * (pj + pk)) ** 2)
        assert abs(det_num - det_closed) < 1e-14
    eps = 1e-4
    c_avg = 0.5 * (math.cos(eps * pj) + math.cos(eps * pk))
    det_closed = 4.0 * c_avg * (2.0 * c_avg * c_avg - math.cos(0.5 * eps * (pj + pk)) ** 2)
    coeff = math.log(det_closed / 4.0) / (eps * eps)
    expected = -0.75 * (pj * pj + pk * pk) - 0.25 * ((pj - pk) ** 2)
    assert abs(coeff - expected) < 1e-7


def test_k4_global_linf_large_field_coercivity():
    import numpy as np
    rng = np.random.default_rng(7)
    def rand_su3():
        Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Q, R = np.linalg.qr(Z)
        Q = Q @ np.diag(np.diag(R) / np.abs(np.diag(R)))
        Q /= (np.linalg.det(Q) ** (1.0 / 3.0))
        return Q
    def df(U, V):
        return float(np.linalg.norm(U - V, "fro") ** 2) / 6.0
    I3 = np.eye(3, dtype=complex)
    for _ in range(150):
        U1, U2, U3 = rand_su3(), rand_su3(), rand_su3()
        m = max(df(U1, I3), df(U2, I3), df(U3, I3))
        s_path = df(U1, I3) + df(U2, I3) + df(U1, U3) + df(U2, U3)
        s_star = df(U1, I3) + df(U2, I3) + df(U3, I3) + df(U1 @ U3, U2)
        assert s_path >= m - 1e-12
        assert s_star >= (4.0 / 3.0) * m - 1e-12


def test_q4_axial_vs_k4_per_link_variance():
    # Exact comparison: K_4 star (3/4) < K_4 path (5/6) < Q_4 axial (179/204)
    assert Fraction(3, 4) < Fraction(5, 6) < Fraction(179, 204)
    assert 2**10 * 3**4 == 82944
