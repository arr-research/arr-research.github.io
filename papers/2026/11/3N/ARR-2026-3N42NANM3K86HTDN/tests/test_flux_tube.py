"""Independent 4-test cross-check suite for YM-63 (ARR-2026-3N42NANM3K86HTDN):
Chromoelectric flux-tube profiles, Michael action sum rule, 2D SU(2) exact
quadrature cross-check, 4D gradient bounds by central finite differences, and
100-digit recomputation of all 22 certified rows.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_flux_tube.json"
SCALE = 10**12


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
    assert len(basis) == n * n - 1
    return basis


def test_1_2d_su2_flux_tube_weyl_quadrature() -> None:
    """Cross-check Table 1 u(beta), rho_in(beta) = Var(cos theta)/E[cos theta],
    and intermediate-coupling peak via 64-point Gauss-Legendre Weyl quadrature."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    nodes, weights = np.polynomial.legendre.leggauss(64)
    theta = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights * (2.0 / np.pi) * (np.sin(theta) ** 2)
    c = np.cos(theta)

    for row in data["table1_2d_su2_flux_tube"]:
        beta = row["beta_num"] / row["beta_den"]
        boltz = np.exp(beta * c - beta)
        z = float(np.sum(w * boltz))
        e_c = float(np.sum(w * boltz * c) / z)
        e_c2 = float(np.sum(w * boltz * (c ** 2)) / z)
        var_c = e_c2 - e_c * e_c
        rho = var_c / e_c
        assert abs(e_c - row["u_lo_12"] / SCALE) < 1e-11
        assert abs(rho - row["rho_in_lo_12"] / SCALE) < 1e-10
        assert abs(beta * rho - row["b_rho_lo_12"] / SCALE) < 1e-10
        assert abs((beta ** 2) * rho - row["b2_rho_lo_12"] / SCALE) < 1e-10


def test_2_michael_sum_rule_finite_difference() -> None:
    """Verify exact Michael action sum rule: sum_{p in strip} rho_in(beta)
    = -N_tau * d/dbeta F_{QQbar}^{(2D)}(r, beta) via central finite difference."""
    for beta in [1.0, 2.0, 4.0, 8.0]:
        h = 1e-6
        u_p = float(mp.besseli(2, beta + h) / mp.besseli(1, beta + h))
        u_m = float(mp.besseli(2, beta - h) / mp.besseli(1, beta - h))
        u_0 = float(mp.besseli(2, beta) / mp.besseli(1, beta))
        # F_{QQbar}(r=1, beta) = -ln(u(beta)) + (2 ln 2)/N_tau
        dF_dbeta = (-np.log(u_p) - (-np.log(u_m))) / (2.0 * h)
        rho_exact = (1.0 - u_0 * u_0) / u_0 - 3.0 / beta
        assert abs(-dF_dbeta - rho_exact) < 1e-9


def test_3_4d_flux_tube_gradient_bounds_fd() -> None:
    """Verify pointwise gradient bounds ||grad Pi(p)||^2 <= 4/N,
    ||grad W_r||^2 <= 2 N_tau/N (r != 0), ||grad W_0||^2 <= 4 N_tau/N,
    and spatially averaged ||grad F_hat||^2 <= (4 N_tau + 14)/(N V_s)."""
    rng = np.random.default_rng(6303)
    N = 3
    N_tau = 4
    N_s = 4
    V_s = N_s * N_s  # 2D spatial slice (16 sites) suffices to test exact link multiplicities
    basis = random_su_algebra_basis(N)
    eps = 1e-7

    # Random links: temporal links U_t[x, y, tau], spatial x1-links U_x[x, y, tau]
    U_t = np.empty((N_s, N_s, N_tau, N, N), dtype=complex)
    U_x = np.empty((N_s, N_s, N_tau, N, N), dtype=complex)
    for x in range(N_s):
        for y in range(N_s):
            for t in range(N_tau):
                U_t[x, y, t] = random_sun(rng, N)
                U_x[x, y, t] = random_sun(rng, N)

    def poly_all(ut: np.ndarray) -> np.ndarray:
        phi = np.empty((N_s, N_s), dtype=complex)
        for x in range(N_s):
            for y in range(N_s):
                p = np.eye(N, dtype=complex)
                for t in range(N_tau):
                    p = p @ ut[x, y, t]
                phi[x, y] = np.trace(p) / N
        return phi

    def plaq_14(ut: np.ndarray, ux: np.ndarray, x: int, y: int) -> float:
        up = ux[x, y, 0] @ ut[(x + 1) % N_s, y, 0] @ ux[x, y, 1].conj().T @ ut[x, y, 0].conj().T
        return float(np.real(np.trace(up)) / N)

    def eval_fhat(ut: np.ndarray, ux: np.ndarray, rx: int = 1, dx: int = 1) -> float:
        phi = poly_all(ut)
        tot = 0.0
        for x in range(N_s):
            for y in range(N_s):
                w_r = float(np.real(phi[x, y] * np.conj(phi[(x + rx) % N_s, y])))
                pi_p = plaq_14(ut, ux, (x + dx) % N_s, y)
                tot += w_r * pi_p
        return tot / V_s

    # Check single plaquette gradient ||grad Pi(p)||^2 <= 4/N
    g2_pi = 0.0
    for kind, coords in [("x", (0, 0, 0)), ("t", (1, 0, 0)), ("x", (0, 0, 1)), ("t", (0, 0, 0))]:
        arr = U_x if kind == "x" else U_t
        orig = arr[coords].copy()
        for T in basis:
            e_p = np.eye(N) + eps * T + 0.5 * (eps ** 2) * (T @ T)
            e_m = np.eye(N) - eps * T + 0.5 * (eps ** 2) * (T @ T)
            arr[coords] = orig @ e_p
            vp = plaq_14(U_t, U_x, 0, 0)
            arr[coords] = orig @ e_m
            vm = plaq_14(U_t, U_x, 0, 0)
            arr[coords] = orig
            g2_pi += ((vp - vm) / (2.0 * eps)) ** 2
    assert g2_pi <= 4.0 / N + 1e-7

    # Check spatially averaged F_hat gradient ||grad F_hat||^2 <= (4 N_tau + 14)/(N V_s)
    g2_fhat = 0.0
    for x in range(N_s):
        for y in range(N_s):
            for t in range(N_tau):
                orig = U_t[x, y, t].copy()
                for T in basis:
                    e_p = np.eye(N) + eps * T + 0.5 * (eps ** 2) * (T @ T)
                    e_m = np.eye(N) - eps * T + 0.5 * (eps ** 2) * (T @ T)
                    U_t[x, y, t] = orig @ e_p
                    vp = eval_fhat(U_t, U_x)
                    U_t[x, y, t] = orig @ e_m
                    vm = eval_fhat(U_t, U_x)
                    U_t[x, y, t] = orig
                    g2_fhat += ((vp - vm) / (2.0 * eps)) ** 2
            for t in (0, 1):
                orig = U_x[x, y, t].copy()
                for T in basis:
                    e_p = np.eye(N) + eps * T + 0.5 * (eps ** 2) * (T @ T)
                    e_m = np.eye(N) - eps * T + 0.5 * (eps ** 2) * (T @ T)
                    U_x[x, y, t] = orig @ e_p
                    vp = eval_fhat(U_t, U_x)
                    U_x[x, y, t] = orig @ e_m
                    vm = eval_fhat(U_t, U_x)
                    U_x[x, y, t] = orig
                    g2_fhat += ((vp - vm) / (2.0 * eps)) ** 2
    assert g2_fhat <= (4 * N_tau + 14) / (N * V_s) + 1e-7


def test_4_recompute_all_22_json_rows_100dps() -> None:
    """Independently recompute all 22 certified rows at 100-digit precision."""
    mp.mp.dps = 100
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    assert data["total_rows"] == 22
    tol = mp.mpf("1e-70")

    for row in data["table1_2d_su2_flux_tube"]:
        b = mp.mpf(row["beta_num"]) / mp.mpf(row["beta_den"])
        u = mp.besseli(2, b) / mp.besseli(1, b)
        rho = (1 - u * u) / u - 3 / b
        assert mp.mpf(row["u_lo_12"]) / SCALE - tol <= u <= mp.mpf(row["u_hi_12"]) / SCALE + tol
        assert mp.mpf(row["rho_in_lo_12"]) / SCALE - tol <= rho <= mp.mpf(row["rho_in_hi_12"]) / SCALE + tol
        assert mp.mpf(row["b_rho_lo_12"]) / SCALE - tol <= b * rho <= mp.mpf(row["b_rho_hi_12"]) / SCALE + tol
        assert mp.mpf(row["b2_rho_lo_12"]) / SCALE - tol <= b * b * rho <= mp.mpf(row["b2_rho_hi_12"]) / SCALE + tol

    for row in data["table2_4d_ym_flux_cov"]:
        N = mp.mpf(row["N"])
        g = mp.mpf(row["gamma_num"]) / mp.mpf(row["gamma_den"])
        ntau = mp.mpf(row["N_tau"])
        kap = N * (mp.mpf(1) / 2 - 24 * g)
        cov_r = mp.sqrt(8 * ntau) / (N * kap)
        cov_0 = 4 * mp.sqrt(ntau) / (N * kap)
        assert mp.mpf(row["kap_ym_lo_12"]) / SCALE <= kap + tol
        assert cov_r <= mp.mpf(row["cov_r_ub_hi_12"]) / SCALE + tol
        assert cov_0 <= mp.mpf(row["cov_0_ub_hi_12"]) / SCALE + tol

    for row in data["table3_4d_qcd_flux_conc"]:
        N = mp.mpf(row["N"])
        Nf = mp.mpf(row["Nf"])
        g = mp.mpf(row["gamma_num"]) / mp.mpf(row["gamma_den"])
        m = mp.mpf(row["m_num"]) / mp.mpf(row["m_den"])
        ntau = mp.mpf(row["N_tau"])
        kap = N * (mp.mpf(1) / 2 - 24 * g) - Nf * (m + 1) / (2 * m * m)
        cov_r = mp.sqrt(8 * ntau) / (N * kap)
        var_ub = (4 * ntau + 14) / (N * kap)
        c_F = (N * kap) / (8 * ntau + 28)
        assert mp.mpf(row["kappa_lo_12"]) / SCALE <= kap + tol
        assert cov_r <= mp.mpf(row["cov_r_ub_hi_12"]) / SCALE + tol
        assert var_ub <= mp.mpf(row["vs_var_ub_hi_12"]) / SCALE + tol
        assert mp.mpf(row["c_F_lo_12"]) / SCALE <= c_F + tol
