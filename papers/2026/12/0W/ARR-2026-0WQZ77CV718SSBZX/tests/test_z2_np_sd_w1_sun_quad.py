#!/usr/bin/env python3
"""
4/4 pytest independent cross-check suite for YM-156 (ARR-2026-0WQZ77CV718SSBZX).
"""

from __future__ import annotations

import ast
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent


def test_theorem_21_z2_parity_tilt_and_wigner_np():
    # 1. Exact Z_2 parity symmetrization identity on S^3 for arbitrary H_even + H_odd and tau-even Q = x^2
    xn, wn = np.polynomial.legendre.leggauss(256)
    wx = (2.0 / math.pi) * wn * np.sqrt(np.maximum(0.0, 1.0 - xn * xn))
    H_even = 0.3 * (xn ** 2) - 0.1 * (xn ** 4)
    H_odd = 0.7 * xn + 0.2 * (xn ** 3)
    Q = xn ** 2
    lhs = float(np.sum(wx * Q * np.exp(-(H_even + H_odd))) / np.sum(wx * np.exp(-(H_even + H_odd))))
    rhs = float(np.sum(wx * Q * np.exp(-H_even) * np.cosh(H_odd)) / np.sum(wx * np.exp(-H_even) * np.cosh(H_odd)))
    assert abs(lhs - rhs) < 1e-14

    # 2. Verify F_NP(M) beats e^M and matches numerical grid NP maximization on [-1, 1]
    data = json.loads((ROOT / "certified_tables.json").read_text(encoding="utf-8"))
    ord_idx = np.argsort(Q)[::-1]
    vs = Q[ord_idx]
    ws = wx[ord_idx]
    cw = np.cumsum(ws)
    cv = np.cumsum(ws * vs)
    for idx, M in [(3, 0.25), (4, 0.5), (5, 1.0), (6, 2.0)]:
        em = math.exp(-M)
        f_num = 4.0 * float(np.max((cv + em * (cv[-1] - cv)) / (cw + em * (cw[-1] - cw))))
        lo = float(data["table1"][idx]["lower"])
        hi = float(data["table1"][idx]["upper"])
        assert abs(f_num - 0.5 * (lo + hi)) < 1e-4
        assert hi < math.exp(M)
        assert hi < 4.0


def test_theorem_31_all_dimension_sd_kr_poincare_ratio():
    # Direct numerical integration of I_d = int_0^pi sin^d(theta) dtheta for d = 1..10
    xn, wn = np.polynomial.legendre.leggauss(128)
    th = 0.5 * math.pi * (xn + 1.0)
    wt = 0.5 * math.pi * wn

    def R_d(d: int) -> float:
        Id = float(np.sum(wt * (np.sin(th) ** d)))
        Idm1 = float(np.sum(wt * (np.sin(th) ** (d - 1))))
        return math.sqrt((d + 1.0) / d) * (Id / Idm1)

    Rs = [R_d(d) for d in range(1, 11)]
    # Check exact closed forms d = 1..4
    assert abs(Rs[0] - 2.0 * math.sqrt(2.0) / math.pi) < 1e-13
    assert abs(Rs[1] - math.pi * math.sqrt(6.0) / 8.0) < 1e-13
    assert abs(Rs[2] - 16.0 * math.sqrt(3.0) / (9.0 * math.pi)) < 1e-13
    assert abs(Rs[3] - 9.0 * math.pi * math.sqrt(5.0) / 64.0) < 1e-13
    # Check strict monotonicity, exact pairing identity, and two-sided Wallis-Poincare bracket
    for d in range(1, 10):
        assert Rs[d - 1] < Rs[d] < 1.0
        assert abs(Rs[d - 1] * Rs[d] - math.sqrt(1.0 - 1.0 / ((d + 1) ** 2))) < 1e-13
    for d in range(2, 11):
        assert (1.0 - 1.0 / (d * d)) ** 0.25 < Rs[d - 1] < (1.0 - 1.0 / ((d + 1) ** 2)) ** 0.25


def test_theorem_41_sun_4link_ceiling_and_kstaple_envelope():
    rng = np.random.default_rng(156)

    def rand_suN(N: int) -> np.ndarray:
        Z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        Q, R = np.linalg.qr(Z)
        d = np.diagonal(R)
        Q = Q * (d / np.abs(d))[None, :]
        det = np.linalg.det(Q)
        Q[:, 0] /= det
        return Q

    def rand_suN_alg(N: int) -> np.ndarray:
        A = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        X = 0.5 * (A - A.conj().T)
        X -= np.trace(X) / N * np.eye(N)
        return X

    # 1. Verify exact +4 attainment for N = 2, 3, 4, 5 at W = diag(-1, -1, 1, ..., 1)
    for N in (2, 3, 4, 5):
        W = np.eye(N, dtype=complex)
        W[0, 0] = -1.0
        W[1, 1] = -1.0
        assert abs(np.linalg.det(W) - 1.0) < 1e-14
        X = np.zeros((N, N), dtype=complex)
        X[0, 0] = 1j / math.sqrt(2.0)
        X[1, 1] = -1j / math.sqrt(2.0)
        val = float(np.real(np.trace(W @ (4.0 * (X @ X)))))
        assert abs(val - 4.0) < 1e-14

    # 2. Verify K=8 envelope min(28, 16 + 2 ||M||_op) on random SU(3) & SU(4) staples
    for N in (3, 4):
        K = 8
        for _ in range(25):
            S = [rand_suN(N) for _ in range(K)]
            X = [rand_suN_alg(N) for _ in range(K)]
            Y = [rand_suN_alg(N) for _ in range(K)]
            nrm = math.sqrt(sum(float(np.real(np.trace(a.conj().T @ a + b.conj().T @ b))) for a, b in zip(X, Y)))
            X = [a / nrm for a in X]
            Y = [b / nrm for b in Y]
            M = sum(S)
            dM = sum(S[a] @ (X[a] + Y[a]) for a in range(K))
            ddM = sum(S[a] @ (X[a] @ X[a] + 2 * (X[a] @ Y[a]) + Y[a] @ Y[a]) for a in range(K))
            w_dd = float(np.real(np.trace(dM.conj().T @ dM)) + np.real(np.trace(M.conj().T @ ddM)))
            m_op = float(np.linalg.norm(M, ord=2))
            assert w_dd <= min(28.0, 16.0 + 2.0 * m_op) + 1e-11


def test_zero_float_audit_and_24_certified_rows():
    cert_py = ROOT / "certify_z2_np_sd_w1_sun_quad.py"
    tree = ast.parse(cert_py.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float")

    data = json.loads((ROOT / "certified_tables.json").read_text(encoding="utf-8"))
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0}
    assert data["precision_dps"] == 140
    total = 0
    for key in ("table1", "table2", "table3"):
        rows = data[key]
        assert len(rows) == 8
        for r in rows:
            assert float(r["lower"]) <= float(r["upper"])
            total += 1
    assert total == 24
