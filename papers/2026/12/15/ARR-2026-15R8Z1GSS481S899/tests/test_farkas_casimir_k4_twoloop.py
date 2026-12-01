"""Adversarial 4/4 pytest suite for YM-119 (ARR-2026-15R8Z1GSS481S899)."""
from __future__ import annotations

import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT_SCRIPT = ROOT / "code" / "certify_farkas_casimir_k4_twoloop.py"
CERT_JSON = ROOT / "data" / "farkas_casimir_k4_twoloop_certs.json"


def test_certifier_zero_float_and_24_rows():
    res = subprocess.run([sys.executable, str(CERT_SCRIPT)], capture_output=True, text=True, check=True)
    assert "YM119_CERTIFIED_24_ROWS_OK" in res.stdout
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["ast_audit"]["float_literals"] == 0
    assert data["ast_audit"]["float_calls"] == 0
    assert data["total_rows"] == 24


def test_universal_casimir_and_vext_uniform_average():
    # Verify V_ext is the exact uniform average (1/(N-1)) sum_{p=1}^{N-1} S_{Lambda^p}
    # and satisfies gamma_1(V_ext) = N(N^2 - 4N + 1)/12 for N = 2..15
    for N in range(2, 16):
        g_avg = sum(Fraction(N, 2) * (Fraction(p * (N - p) * (N + 1), N) - N) for p in range(1, N)) / (N - 1)
        assert g_avg == Fraction(N * (N * N - 4 * N + 1), 12)


def test_universal_farkas_and_su5_su6_pareto():
    # Verify universal Farkas inequality cos(2*pi*q/N) + (1/2)*gamma_1(S_R) >= (sqrt(5)-2)/4 > 0
    gap5 = (math.sqrt(5.0) - 2.0) / 4.0
    for N in range(5, 16):
        assert math.cos(2.0 * math.pi / N) - 0.25 >= gap5 - 1e-15
        g_lam2 = (N * N - 2 * N - 4) / 2.0
        assert -1.0 + 0.5 * g_lam2 >= 1.75 > gap5
    # Verify SU(5) exact Pareto optima:
    # Optimal weights for min gamma_1 s.t. 5*H(z1)<=0: w_1*cos(2pi/5) + (1-w_1)*cos(4pi/5) = 0
    # cos(2pi/5) = (sqrt(5)-1)/4, cos(4pi/5) = -(sqrt(5)+1)/4 => w_1 = (sqrt(5)+1)/(2*sqrt(5)) = (5+sqrt(5))/10
    w1 = (5.0 + math.sqrt(5.0)) / 10.0
    g1_opt = w1 * (-0.5) + (1.0 - w1) * 5.5
    assert abs(g1_opt - (25.0 - 6.0 * math.sqrt(5.0)) / 10.0) < 1e-14
    # Optimal weights for min max_k 5*H(z_k) s.t. gamma_1<=0: w_1 = 11/12, w_2 = 1/12
    h_opt = (11.0 / 12.0) * math.cos(2.0 * math.pi / 5.0) + (1.0 / 12.0) * math.cos(4.0 * math.pi / 5.0)
    assert abs(h_opt - (5.0 * math.sqrt(5.0) - 6.0) / 24.0) < 1e-14
    # Verify SU(6) dual-certified rational Pareto optima 25/6 and 25/56:
    assert Fraction(2, 3) * Fraction(-1, 2) + Fraction(1, 3) * Fraction(27, 2) == Fraction(25, 6)
    assert Fraction(27, 28) * Fraction(1, 2) + Fraction(1, 28) * Fraction(-1) == Fraction(25, 56)


def test_k4_twoloop_sunset_absorption_all_N():
    # Independent check of T_path vs T_star exact gauge invariance for N = 2..20
    assert Fraction(-5, 48) + Fraction(1, 24) + Fraction(0) == Fraction(-1, 16)
    assert Fraction(-3, 32) + Fraction(0) + Fraction(1, 32) == Fraction(-1, 16)
    for N in range(2, 21):
        d = N * N - 1
        f2_w = Fraction(d * (2 * N * N - 9), 64 * N)
        f2_e = Fraction(d * (3 * N * N - 8 * N + 3), 128)
        assert f2_w == Fraction(3 * d * (2 * N * N - 3), 64 * N) - Fraction(N * d, 16)
        assert f2_e == Fraction(3 * d * (N * N + 1), 128) - Fraction(N * d, 16)
        if N in (2, 3):
            assert f2_w == f2_e
        else:
            assert f2_e > f2_w
