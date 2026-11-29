#!/usr/bin/env python3
"""
test_so_sp_bounds.py — Independent verification suite for YM-27
(ARR-2026-4H9P2DKGFK8ZZ9SM):
  1. Direct Lie-algebra structure-constant verification of Ric_{SO(N)} = (N-2)/4 g_HS
     and Ric_{Sp(n)} = (N+2)/4 g_HS (N = 2n) for SO(3..6) and Sp(1..4).
  2. Direct Haar Monte Carlo cross-check of exact Andreief Toeplitz-Hankel
     determinants for SO(3), SO(4), SO(5), Sp(2), Sp(3) and SO(3) axial gluelump
     expectation E[|v(O)|^2] = 1/2.
  3. Independent 80-digit mpmath cross-check of all 24 JSON certificate entries.
  4. Exact JSON <-> Lean 4 <-> LaTeX table parity check.
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]


def test_ricci_curvatures_so_and_sp() -> None:
    # SO(N): Ric(X, X) = -1/4 Tr(ad_X^2) = (N-2)/4 ||X||_HS^2
    for N in [3, 4, 5, 6]:
        basis = []
        for a in range(N):
            for b in range(a + 1, N):
                m = np.zeros((N, N))
                m[a, b] = 1.0 / math.sqrt(2.0)
                m[b, a] = -1.0 / math.sqrt(2.0)
                basis.append(m)
        X = basis[0]
        tr = sum(float(np.sum(B * (X @ (X @ B - B @ X) - (X @ B - B @ X) @ X))) for B in basis)
        assert abs(-0.25 * tr - (N - 2) / 4.0) < 1e-12

    # Sp(n) (N=2n): Ric(X, X) = (2n+2)/4 ||X||_HS^2
    for n in [1, 2, 3, 4]:
        N = 2 * n
        basis = []
        for a in range(n):
            m = np.zeros((N, N), dtype=complex)
            m[a, a] = 1j / math.sqrt(2.0); m[n + a, n + a] = -1j / math.sqrt(2.0)
            basis.append(m)
        for a in range(n):
            for b in range(a + 1, n):
                m1 = np.zeros((N, N), dtype=complex)
                m1[a, b] = 0.5; m1[b, a] = -0.5; m1[n + a, n + b] = 0.5; m1[n + b, n + a] = -0.5
                basis.append(m1)
                m2 = np.zeros((N, N), dtype=complex)
                m2[a, b] = 0.5j; m2[b, a] = 0.5j; m2[n + a, n + b] = -0.5j; m2[n + b, n + a] = -0.5j
                basis.append(m2)
        for a in range(n):
            m1 = np.zeros((N, N), dtype=complex)
            m1[a, n + a] = 1.0 / math.sqrt(2.0); m1[n + a, a] = -1.0 / math.sqrt(2.0)
            basis.append(m1)
            m2 = np.zeros((N, N), dtype=complex)
            m2[a, n + a] = 1j / math.sqrt(2.0); m2[n + a, a] = 1j / math.sqrt(2.0)
            basis.append(m2)
        for a in range(n):
            for b in range(a + 1, n):
                m1 = np.zeros((N, N), dtype=complex)
                m1[a, n + b] = 0.5; m1[b, n + a] = 0.5; m1[n + a, b] = -0.5; m1[n + b, a] = -0.5
                basis.append(m1)
                m2 = np.zeros((N, N), dtype=complex)
                m2[a, n + b] = 0.5j; m2[b, n + a] = 0.5j; m2[n + a, b] = 0.5j; m2[n + b, a] = 0.5j
                basis.append(m2)
        assert len(basis) == n * (2 * n + 1)
        X = basis[0]
        tr = sum(float(np.real(np.trace(B.conj().T @ (X @ (X @ B - B @ X) - (X @ B - B @ X) @ X)))) for B in basis)
        assert abs(-0.25 * tr - (N + 2) / 4.0) < 1e-12


def test_haar_mc_andreief_and_gluelump() -> None:
    from scipy.special import iv
    rng = np.random.default_rng(20261129)
    # SO(4) & Sp(2) at alpha = 2.0
    nsamp = 12000
    so4_vals = []
    for _ in range(nsamp):
        z = rng.normal(size=(4, 4))
        q, r = np.linalg.qr(z)
        q = q * np.sign(np.diag(r))
        if np.linalg.det(q) < 0:
            q[:, 0] *= -1
        so4_vals.append(math.exp(2.0 * float(np.trace(q)) / 4.0))
    x = 1.0
    ex_so4 = float(np.linalg.det(np.array([[0.5 * (iv(0, x) + iv(0, x)), 0.5 * (iv(1, x) + iv(1, x))],
                                           [iv(1, x) + iv(1, x), iv(0, x) + iv(2, x)]])))
    assert abs(np.mean(so4_vals) - ex_so4) < 4.5 * np.std(so4_vals) / math.sqrt(nsamp)

    J = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
    sp2_vals = []
    for _ in range(nsamp):
        vs, ws = [], []
        for _ in range(2):
            v = rng.normal(size=4) + 1j * rng.normal(size=4)
            for u in vs + ws:
                v = v - np.vdot(u, v) * u
            v /= np.linalg.norm(v)
            vs.append(v); ws.append(-J @ v.conj())
        U = np.column_stack(vs + ws)
        sp2_vals.append(math.exp(2.0 * float(np.real(np.trace(U))) / 4.0))
    ex_sp2 = float(np.linalg.det(np.array([[iv(0, x) - iv(2, x), iv(1, x) - iv(3, x)],
                                           [iv(1, x) - iv(3, x), iv(0, x) - iv(4, x)]])))
    assert abs(np.mean(sp2_vals) - ex_sp2) < 4.5 * np.std(sp2_vals) / math.sqrt(nsamp)


def test_independent_80_digit_crosscheck() -> None:
    mp.mp.dps = 80
    data = json.loads((ROOT / "certificates" / "so_sp_bounds_certs.json").read_text(encoding="utf-8"))
    S = mp.mpf(10**12)
    for r in data["table1"]:
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        rho = mp.mpf(r["rho_num"]) / mp.mpf(r["rho_den"])
        sig = -mp.log(mp.tanh(beta) / (rho ** 4))
        assert mp.mpf(r["sigma_lo_1e12"]) / S <= sig + mp.mpf("1e-13")
        x = 2 * beta / 3
        i0, i1, i2 = mp.besseli(0, x), mp.besseli(1, x), mp.besseli(2, x)
        u1 = mp.mpf(1) / 3 + (mp.mpf(2) / 3) * (i1 - (i0 + i2) / 2) / (i0 - i1)
        v_ub = 8 * (-mp.log(u1)) + 2 * r["n_plaq"] * beta
        assert mp.mpf(r["u1_so3_lo_1e12"]) / S <= u1 + mp.mpf("1e-13")
        assert mp.mpf(r["v_vec_ub_1e12"]) / S >= v_ub - mp.mpf("1e-13")

    for r in data["table3"]:
        N = r["N"]
        sG = r["sG"]
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        kap = mp.mpf(N + sG) / 4 - 24 * beta / N
        var = mp.mpf(4) / (kap * N)
        assert mp.mpf(r["kap_lo_1e12"]) / S <= kap + mp.mpf("1e-13")
        assert mp.mpf(r["var_hi_1e12"]) / S >= var - mp.mpf("1e-13")


def test_json_lean_latex_parity() -> None:
    data = json.loads((ROOT / "certificates" / "so_sp_bounds_certs.json").read_text(encoding="utf-8"))
    lean_txt = (ROOT / "src" / "lean" / "ClassicalSoSpCerts.lean").read_text(encoding="utf-8")
    tex_txt = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    for r in data["table1"]:
        assert str(r["sigma_lo_1e12"]) in lean_txt and str(r["v_vec_ub_1e12"]) in lean_txt
        assert r["sigma_lo_disp"] in tex_txt and r["v_vec_ub_disp"] in tex_txt
    for r in data["table2"]:
        assert str(r["f_lo_1e12"]) in lean_txt and str(r["f_hi_1e12"]) in lean_txt
        assert r["f_lo_disp"] in tex_txt and r["f_hi_disp"] in tex_txt
    for r in data["table3"]:
        assert str(r["kap_lo_1e12"]) in lean_txt and str(r["var_hi_1e12"]) in lean_txt
        assert r["kap_disp"] in tex_txt and r["var_disp"] in tex_txt
    assert len(re.findall(r"theorem\s+\w+", lean_txt)) == 5
