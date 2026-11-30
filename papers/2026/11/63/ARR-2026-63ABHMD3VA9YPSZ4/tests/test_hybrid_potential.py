"""Independent 4-test cross-check suite for YM-66 (ARR-2026-63ABHMD3VA9YPSZ4):
1. Direct Haar Monte Carlo cross-check of the exact 4-plaquette SU(2) closed-tube
   C_{Sigma_g^+}, C_{Pi_u}, and hybrid gap Delta E_hyb at (beta_t=2, beta_s=2).
2. Exact 64-point Gauss-Legendre Weyl quadrature cross-check of Table 2 (T=0
   2D SU(2) hybrid overlap ratio tanh(r * sigma_2D(beta))).
3. Finite-difference verification of the 4D directional link-multiplicity
   gradient bound ||grad C_hat_{Sigma_g^+ / Pi_u}(1, 1)||_HS^2 <= 24 / (N V).
4. Independent 100-digit recomputation of all 22 certified JSON rows.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_hybrid_potential.json"
SCALE = 10**12


def random_su2_batch(rng: np.random.Generator, n: int) -> np.ndarray:
    x = rng.normal(size=(n, 4))
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    # Quaternion (a, b, c, d) -> SU(2): [[a+id, b+ic], [-b+ic, a-id]]
    return x


def quat_mul(q1: np.ndarray, q2: np.ndarray) -> np.ndarray:
    a1, b1, c1, d1 = q1[:, 0], q1[:, 1], q1[:, 2], q1[:, 3]
    a2, b2, c2, d2 = q2[:, 0], q2[:, 1], q2[:, 2], q2[:, 3]
    return np.stack([
        a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2,
        a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
        a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2,
        a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2,
    ], axis=1)


def quat_conj(q: np.ndarray) -> np.ndarray:
    r = q.copy()
    r[:, 1:] *= -1.0
    return r


def random_sun(rng: np.random.Generator, n: int) -> np.ndarray:
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    det = np.linalg.det(q)
    q[:, 0] /= det
    return q


def random_su_algebra_basis(n: int) -> list[np.ndarray]:
    basis = []
    for i in range(n):
        for j in range(i + 1, n):
            m1 = np.zeros((n, n), dtype=complex)
            m1[i, j] = 1.0 / np.sqrt(2.0)
            m1[j, i] = -1.0 / np.sqrt(2.0)
            basis.append(m1)
            m2 = np.zeros((n, n), dtype=complex)
            m2[i, j] = 1j / np.sqrt(2.0)
            m2[j, i] = 1j / np.sqrt(2.0)
            basis.append(m2)
    for k in range(1, n):
        mk = np.zeros((n, n), dtype=complex)
        for i in range(k):
            mk[i, i] = 1j
        mk[k, k] = -1j * k
        mk /= np.linalg.norm(mk)
        basis.append(mk)
    return basis


def test_1_su2_tube_direct_haar_mc() -> None:
    """Direct importance-sampled Haar integral over SU(2)^3 for the exact
    4-plaquette two-staple tube at (beta_t=2, beta_s=2) vs Table 1 row 3."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    row = data["table1_su2_tube_hybrid_gap"][2]  # bt=2, bs=2
    rng = np.random.default_rng(6601)
    M = 250000
    A = random_su2_batch(rng, M)
    B = random_su2_batch(rng, M)
    H0 = random_su2_batch(rng, M)
    H0B = quat_mul(H0, B)
    H1 = quat_mul(quat_conj(A), H0B)
    # (1/2) Tr(U) = q_0
    bt, bs = 2.0, 2.0
    logw = bt * (A[:, 0] + B[:, 0]) + bs * (H0[:, 0] + H1[:, 0])
    logw -= np.max(logw)
    w = np.exp(logw)
    wsum = float(np.sum(w))
    c_pp = float(np.sum(w * A[:, 0]) / wsum)
    c_pm = float(np.sum(w * H0B[:, 0]) / wsum)
    c_sig = 0.5 * (c_pp + c_pm)
    c_pi = 0.5 * (c_pp - c_pm)
    gap = math.log(c_sig / c_pi)
    assert abs(c_sig - row["c_sig_lo_12"] / SCALE) < 0.008
    assert abs(c_pi - row["c_pi_lo_12"] / SCALE) < 0.005
    assert abs(gap - row["gap_lo_12"] / SCALE) < 0.05


def test_2_2d_t0_overlap_weyl_quadrature() -> None:
    """Cross-check Table 2 static-slice hybrid overlap tanh(r * sigma_2D(beta))
    via 64-point Gauss-Legendre Weyl quadrature."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    nodes, weights = np.polynomial.legendre.leggauss(64)
    theta = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights * (2.0 / np.pi) * (np.sin(theta) ** 2)
    c = np.cos(theta)
    for row in data["table2_2d_t0_overlap"]:
        b = row["beta_num"] / row["beta_den"]
        r = row["r"]
        boltz = np.exp(b * c - b)
        u = float(np.sum(w * boltz * c) / np.sum(w * boltz))
        sig2d = -math.log(u)
        c_sig0 = 0.5 * (1.0 + u ** (2 * r))
        c_pi0 = 0.5 * (1.0 - u ** (2 * r))
        rat0 = math.tanh(r * sig2d)
        assert abs(c_sig0 - row["c_sig0_lo_12"] / SCALE) < 1e-11
        assert abs(c_pi0 - row["c_pi0_lo_12"] / SCALE) < 1e-11
        assert abs(rat0 - row["ratio0_lo_12"] / SCALE) < 1e-11


def test_3_4d_hybrid_loop_gradient_bound_fd() -> None:
    """Verify ||grad C_hat_{Sigma_g^+}(1,1)||_HS^2 <= 24/(N V) and
    ||grad C_hat_{Pi_u}(1,1)||_HS^2 <= 24/(N V) by central finite differences
    on a 4x4x4 (dir 1, 2, 4) SU(2) lattice."""
    rng = np.random.default_rng(6603)
    N = 2
    L = 4
    V = L * L * L
    basis = random_su_algebra_basis(N)
    eps = 1e-7
    # U[mu, x1, x2, t] for mu in {0(x1), 1(x2), 2(t)}
    U = np.empty((3, L, L, L, N, N), dtype=complex)
    for mu in range(3):
        for x1 in range(L):
            for x2 in range(L):
                for t in range(L):
                    U[mu, x1, x2, t] = random_sun(rng, N)

    def eval_hyb() -> tuple[float, float]:
        tot_pp = 0.0
        tot_pm = 0.0
        for x1 in range(L):
            x1p = (x1 + 1) % L
            for x2 in range(L):
                x2p = (x2 + 1) % L
                x2m = (x2 - 1) % L
                for t in range(L):
                    tp = (t + 1) % L
                    # W_+ at t: (x1,x2,t)->(x1,x2p,t)->(x1p,x2p,t)->(x1p,x2,t)
                    wp0 = U[1, x1, x2, t] @ U[0, x1, x2p, t] @ U[1, x1p, x2, t].conj().T
                    wp1 = U[1, x1, x2, tp] @ U[0, x1, x2p, tp] @ U[1, x1p, x2, tp].conj().T
                    wm1 = U[1, x1, x2m, tp].conj().T @ U[0, x1, x2m, tp] @ U[1, x1p, x2m, tp]
                    lt_r = U[2, x1p, x2, t]
                    lt_0 = U[2, x1, x2, t]
                    tot_pp += float(np.real(np.trace(wp0 @ lt_r @ wp1.conj().T @ lt_0.conj().T)) / N)
                    tot_pm += float(np.real(np.trace(wp0 @ lt_r @ wm1.conj().T @ lt_0.conj().T)) / N)
        c_pp = tot_pp / V
        c_pm = tot_pm / V
        return 0.5 * (c_pp + c_pm), 0.5 * (c_pp - c_pm)

    g2_sig = 0.0
    g2_pi = 0.0
    for mu in range(3):
        for x1 in range(L):
            for x2 in range(L):
                for t in range(L):
                    orig = U[mu, x1, x2, t].copy()
                    for T in basis:
                        e_p = np.eye(N) + eps * T + 0.5 * (eps ** 2) * (T @ T)
                        e_m = np.eye(N) - eps * T + 0.5 * (eps ** 2) * (T @ T)
                        U[mu, x1, x2, t] = orig @ e_p
                        sp, pp = eval_hyb()
                        U[mu, x1, x2, t] = orig @ e_m
                        sm, pm = eval_hyb()
                        U[mu, x1, x2, t] = orig
                        g2_sig += ((sp - sm) / (2.0 * eps)) ** 2
                        g2_pi += ((pp - pm) / (2.0 * eps)) ** 2
    cap = 24.0 / (N * V)
    assert g2_sig <= cap + 1e-7
    assert g2_pi <= cap + 1e-7


def test_4_recompute_all_22_json_rows_100dps() -> None:
    """Independently recompute all 22 certified rows at 100-digit precision."""
    mp.mp.dps = 100
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    assert data["total_rows"] == 22
    tol = mp.mpf("1e-70")

    for row in data["table1_su2_tube_hybrid_gap"]:
        bt = mp.mpf(row["bt_num"]) / mp.mpf(row["bt_den"])
        bs = mp.mpf(row["bs_num"]) / mp.mpf(row["bs_den"])
        ct = [(2 / bt) * mp.besseli(n + 1, bt) for n in range(45)]
        cs = [(2 / bs) * mp.besseli(n + 1, bs) for n in range(45)]
        z = sum(((n + 1) ** 2) * (ct[n] ** 2) * (cs[n] ** 2) for n in range(44))
        nsig = sum((n + 1) * (n + 2) * ct[n] * ct[n + 1] * ((cs[n] + cs[n + 1]) ** 2) for n in range(44))
        npi = sum((n + 1) * (n + 2) * ct[n] * ct[n + 1] * ((cs[n] - cs[n + 1]) ** 2) for n in range(44))
        csig = nsig / (4 * z)
        cpi = npi / (4 * z)
        gap = mp.log(csig / cpi)
        assert mp.mpf(row["c_sig_lo_12"]) / SCALE - tol <= csig <= mp.mpf(row["c_sig_hi_12"]) / SCALE + tol
        assert mp.mpf(row["c_pi_lo_12"]) / SCALE - tol <= cpi <= mp.mpf(row["c_pi_hi_12"]) / SCALE + tol
        assert mp.mpf(row["gap_lo_12"]) / SCALE - tol <= gap <= mp.mpf(row["gap_hi_12"]) / SCALE + tol

    for row in data["table2_2d_t0_overlap"]:
        b = mp.mpf(row["beta_num"]) / mp.mpf(row["beta_den"])
        r = row["r"]
        u = mp.besseli(2, b) / mp.besseli(1, b)
        csig0 = (1 + u ** (2 * r)) / 2
        cpi0 = (1 - u ** (2 * r)) / 2
        rat0 = cpi0 / csig0
        assert mp.mpf(row["c_sig0_lo_12"]) / SCALE - tol <= csig0 <= mp.mpf(row["c_sig0_hi_12"]) / SCALE + tol
        assert mp.mpf(row["c_pi0_lo_12"]) / SCALE - tol <= cpi0 <= mp.mpf(row["c_pi0_hi_12"]) / SCALE + tol
        assert mp.mpf(row["ratio0_lo_12"]) / SCALE - tol <= rat0 <= mp.mpf(row["ratio0_hi_12"]) / SCALE + tol

    for row in data["table3_4d_qcd_hybrid_conc"]:
        N = mp.mpf(row["N"])
        Nf = mp.mpf(row["Nf"])
        g = mp.mpf(row["gamma_num"]) / mp.mpf(row["gamma_den"])
        m = mp.mpf(row["m_num"]) / mp.mpf(row["m_den"])
        K = mp.mpf(row["K_loop"])
        kap = N * (mp.mpf(1) / 2 - 24 * g) - Nf * (m + 1) / (2 * m * m)
        var_ub = K / (N * kap)
        c_hyb = (N * kap) / (2 * K)
        assert mp.mpf(row["kappa_lo_12"]) / SCALE <= kap + tol
        assert var_ub <= mp.mpf(row["v_var_ub_hi_12"]) / SCALE + tol
        assert mp.mpf(row["c_hyb_lo_12"]) / SCALE <= c_hyb + tol
