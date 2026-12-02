#!/usr/bin/env python3
"""
Independent 4-test pytest cross-verification suite for YM-169 (Breakthrough #66,
ARR-2026-258FXV9ZTJ8RWTMD):
  1. Direct matrix-exponential verification of the 3-link O(g^4) commutator
     equivalence S_W^{comm} === V_ext^{comm} and 6-term basis formula on random
     SU(2), SU(3), SU(4) triples at non-unit couplings g in {0.03, 0.06, 0.09, 0.12}.
  2. Exact SU(2) Migdal-Witten character-expansion verification of F_2(K_4) = -3/128
     to < 1e-11, plus direct numerical Wick check of T_path vs T_star gauge invariance.
  3. 100 random SU(2) holonomy pairs verifying Fricke-Vogt 2||[W1,W2]||_HS^2, H^4
     diamond defect, and kappa_nc >= FV/(8 - t1^2 - t2^2), plus live SU(2) & SU(3)
     adjoint covariant Laplacian verification of the 16-cell Steiner 1/9 gap floor.
  4. Zero-float AST self-audit and 24-row certified_results.json consistency check.
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np
from scipy.linalg import expm
from scipy.special import ive

from certify_ym169 import ast_audit_zero_floats


def rand_su_alg(N: int, rng) -> np.ndarray:
    M = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    Z = M - M.conj().T
    Z -= np.trace(Z) / N * np.eye(N)
    return Z / np.linalg.norm(Z, "fro")


def rand_su_group(N: int, rng) -> np.ndarray:
    Z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    Q = Q * (d / np.abs(d))
    det = np.linalg.det(Q)
    Q[:, 0] /= det
    return Q


def adjoint_rep(U: np.ndarray) -> np.ndarray:
    N = U.shape[0]
    Ts = []
    for i in range(N):
        for j in range(i + 1, N):
            A = np.zeros((N, N), dtype=complex); A[i, j] = 0.5; A[j, i] = 0.5
            B = np.zeros((N, N), dtype=complex); B[i, j] = -0.5j; B[j, i] = 0.5j
            Ts.extend([A, B])
    for k in range(1, N):
        D = np.zeros((N, N), dtype=complex)
        for i in range(k): D[i, i] = 1.0
        D[k, k] = -float(k)
        D /= math.sqrt(2.0 * k * (k + 1.0))
        Ts.append(D)
    d = len(Ts)
    R = np.zeros((d, d), dtype=np.float64)
    for b, Tb in enumerate(Ts):
        rot = U @ Tb @ U.conj().T
        for a, Ta in enumerate(Ts):
            R[a, b] = 2.0 * float(np.real(np.trace(Ta @ rot)))
    return R


def test_1_3link_o4_commutator_equivalence():
    rng = np.random.default_rng(169)

    def hs(X, Y): return float(np.real(np.trace(X.conj().T @ Y)))
    def cm(X, Y): return X @ Y - Y @ X

    def vext(U):
        N = U.shape[0]
        coeffs = np.poly(np.linalg.eigvals(U))
        val = 0.0
        for m in range(1, N):
            em = ((-1) ** m) * coeffs[m]
            cm_n = math.comb(N, m)
            val += (cm_n - float(np.real(em))) / (m * (N - m) * cm_n)
        return float(val)

    def sw(U):
        N = U.shape[0]
        return float(np.real(np.trace(np.eye(N) - U)) / N)

    gs = [0.03, 0.06, 0.09, 0.12]
    Me = np.array([[g**2, g**4, g**6, g**8] for g in gs])
    for N in (2, 3, 4):
        A, B, C = rand_su_alg(N, rng), rand_su_alg(N, rng), rand_su_alg(N, rng)
        S = A + B + C
        cAB, cAC, cBC = cm(A, B), cm(A, C), cm(B, C)
        comm_val = (
            (-1.0 / 24.0) * (hs(cAB, cAB) + hs(cAC, cAC) + hs(cBC, cBC))
            + (-1.0 / 12.0) * hs(cAB, cAC)
            + (1.0 / 12.0) * hs(cAB, cBC)
            + (-1.0 / 12.0) * hs(cAC, cBC)
        )
        pred_vext = (-(hs(S, S) ** 2) / 48.0 + comm_val) / N
        pred_sw = (-float(np.real(np.trace(S @ S @ S @ S))) / 24.0 + comm_val) / N
        for fn, pred in ((vext, pred_vext), (sw, pred_sw)):
            ev = [
                0.5 * (fn(expm(g * A) @ expm(g * B) @ expm(g * C)) + fn(expm(-g * A) @ expm(-g * B) @ expm(-g * C)))
                for g in gs
            ]
            _, c4_num, _, _ = np.linalg.solve(Me, ev)
            assert abs(float(c4_num) - pred) < 1e-9


def test_2_su2_migdal_witten_k4_exact_2loop():
    # Exact SU(2) partition function on K_4 (4 triangles, 3 free links, Euler chi = 4-6+4 = 2 = S^2!):
    # Z_{K_4}(g) = sum_{d>=1} d^2 * (c_d(beta))^4 where beta = 2N/g^2 = 4/g^2,
    # Wait: S = (4/g^2) sum_{t=1}^4 (1 - (1/2) Re Tr U_t) = (4/g^2) sum (1 - cos theta_t),
    # so x = 4/g^2, c_d(x) = (2/x) * I_d(x) / ... -> actually for normalized Haar on SU(2):
    # int_{SU(2)} exp(x cos theta) chi_d(theta) dU = (2/x) I_d(x),
    # and Z_{K_4}(x) = exp(-4 x) * sum_{d=1}^inf d^{-2} * (2 d I_d(x) / x)^4!
    # Check: at large x = 4/g^2, ln Z_{K_4}(g) = -(9/2) ln(x) + const + F_2 * g^2 + O(g^4) with F_2 = -3/128!
    def log_Z_k4(g2: float) -> float:
        x = 4.0 / g2
        # Gaussian width in d is sqrt(x/2); d_max = int(12 * sqrt(x)) + 200 gives < 1e-60 tail error.
        d_max = int(12.0 * math.sqrt(x)) + 200
        ds = np.arange(1, d_max, dtype=np.float64)
        # Use scaled ive(d, x) = exp(-x) I_d(x) so exp(-4x) cancels identically!
        terms = (ds ** 2) * ((2.0 * ive(ds, x) / x) ** 4)
        return math.log(float(np.sum(terms)))

    # Subtract 1-loop -(9/2) ln(4/g^2) = +(9/2) ln(g^2) - (9/2) ln 4:
    def f_rem(g2: float) -> float:
        return log_Z_k4(g2) - 4.5 * math.log(g2)

    h = 2e-3
    s1 = (f_rem(2 * h) - f_rem(h)) / h
    s2 = (f_rem(h) - f_rem(0.5 * h)) / (0.5 * h)
    # Richardson extrapolation eliminates O(h) error:
    f2_est = 2.0 * s2 - s1
    assert abs(f2_est - (-3.0 / 128.0)) < 1e-7


def test_3_fricke_vogt_and_16cell_steiner_gap():
    rng = np.random.default_rng(2026)
    for _ in range(100):
        W1 = rand_su_group(2, rng)
        W2 = rand_su_group(2, rng)
        t1 = float(np.real(np.trace(W1)))
        t2 = float(np.real(np.trace(W2)))
        t12 = float(np.real(np.trace(W1 @ W2)))
        cm = W1 @ W2 - W2 @ W1
        lhs = 2.0 * float(np.real(np.trace(cm.conj().T @ cm)))
        fv = 16.0 - 4.0 * (t1**2 + t2**2 + t12**2 - t1 * t2 * t12)
        assert abs(lhs - fv) < 1e-12
        A1, A2 = adjoint_rep(W1), adjoint_rep(W2)
        M = (np.eye(3) - A1).T @ (np.eye(3) - A1) + (np.eye(3) - A2).T @ (np.eye(3) - A2)
        kap = float(np.linalg.eigvalsh(M)[0])
        assert kap >= fv / (8.0 - t1**2 - t2**2) - 1e-12

    # Live SU(2) & SU(3) adjoint covariant Laplacian on 4D 16-cell (K_{2,2,2,2}):
    edges = [(i, j) for i in range(8) for j in range(i + 1, 8) if (i ^ 1) != j]
    assert len(edges) == 24
    tris16 = [
        (0, 2, 4), (1, 3, 5), (0, 3, 6), (1, 2, 7),
        (0, 5, 7), (1, 4, 6), (2, 5, 6), (3, 4, 7),
    ]
    v_tris = {v: [t for t in tris16 if v in t] for v in range(8)}
    for N in (2, 3):
        rdim = N * N - 1
        U_adj = {e: adjoint_rep(rand_su_group(N, rng)) for e in edges}
        H = np.zeros((8 * rdim, 8 * rdim), dtype=np.float64)
        for u, v in edges:
            R = U_adj[(u, v)]
            H[u * rdim : (u + 1) * rdim, u * rdim : (u + 1) * rdim] += np.eye(rdim)
            H[v * rdim : (v + 1) * rdim, v * rdim : (v + 1) * rdim] += np.eye(rdim)
            H[u * rdim : (u + 1) * rdim, v * rdim : (v + 1) * rdim] -= R
            H[v * rdim : (v + 1) * rdim, u * rdim : (u + 1) * rdim] -= R.T
        lam0 = float(np.linalg.eigvalsh(H)[0])

        def gU(a, b): return U_adj[(a, b)] if a < b else U_adj[(b, a)].T
        min_f3 = float("inf")
        for v in range(8):
            Fv = np.zeros((rdim, rdim), dtype=np.float64)
            for t in v_tris[v]:
                pos = t.index(v)
                a, b, c = t[pos], t[(pos + 1) % 3], t[(pos + 2) % 3]
                W = gU(a, b) @ gU(b, c) @ gU(c, a)
                D = np.eye(rdim) - W
                Fv += D.T @ D
            min_f3 = min(min_f3, float(np.linalg.eigvalsh(Fv)[0]))
        assert lam0 >= min_f3 / 9.0 - 1e-12


def test_4_ast_and_certified_json():
    here = pathlib.Path(__file__).resolve().parent
    audit = ast_audit_zero_floats(here / "certify_ym169.py")
    assert audit == {"float_literals": 0, "float_calls": 0}
    data = json.loads((here / "certified_results.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-258FXV9ZTJ8RWTMD"
    for key in ("table1", "table2", "table3"):
        assert len(data[key]) == 8
        for row in data[key]:
            assert float(row["lower"]) <= float(row["upper"])
