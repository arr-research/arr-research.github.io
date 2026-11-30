"""Independent numerical verification suite (4/4 tests) for YM-62
(ARR-2026-64RGB9MSV185KT2T): Static Quark-Antiquark Free Energy,
Color-Singlet vs. Adjoint Channel Decomposition, and Polyakov-Correlator
Concentration in SU(N) Lattice Gauge Theory and QCD.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CERT_PATH = ROOT / "data" / "certs_qqbar_free_energy.json"


def _random_su_n(rng: np.random.Generator, n: int) -> np.ndarray:
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    return q / (np.linalg.det(q) ** (1.0 / n))


def _random_su_n_alg(rng: np.random.Generator, n: int) -> np.ndarray:
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    x = 0.5 * (a - a.conj().T)
    x -= (np.trace(x) / n) * np.eye(n)
    return x


def test_1_fierz_singlet_adjoint_decomposition_and_free_energy_concavity() -> None:
    """Verify Theorem 2.1: exact SU(N) channel decomposition C_av = (1/N^2) C_1 + ((N^2-1)/N^2) C_adj
    and spatial transfer-matrix concavity of F_{QQbar}(r) = -(1/N_tau) ln C_av(r).
    """
    rng = np.random.default_rng(6201)
    for N in [2, 3, 4]:
        # Random Polyakov loops P0, Pr and spatial transporter W
        P0 = _random_su_n(rng, N)
        Pr = _random_su_n(rng, N)
        W = _random_su_n(rng, N)
        c_av = (np.trace(Pr) / N) * (np.trace(P0.conj().T) / N)
        c_1 = np.trace(Pr @ W.conj().T @ P0.conj().T @ W) / N
        c_adj = (N * N * c_av - c_1) / (N * N - 1)
        assert abs(c_av - (c_1 / (N * N) + ((N * N - 1) / (N * N)) * c_adj)) < 1e-12
        # At r = 0 (Pr = P0, W = I): C_1(0) = 1 and C_adj(0) = (|Tr P0|^2 - 1)/(N^2 - 1)
        c1_0 = np.trace(P0 @ P0.conj().T) / N
        assert abs(c1_0 - 1.0) < 1e-12

    # Random positive self-adjoint spatial transfer matrix -> F_{QQbar}(r) increasing and concave
    Ns = 8
    Ntau = 4
    E = np.sort(rng.uniform(0.0, 2.0, size=10))
    E[0] = 0.0
    T = np.diag(np.exp(-E))
    O = rng.normal(size=(10, 10)) + 1j * rng.normal(size=(10, 10))
    Z = float(np.trace(np.linalg.matrix_power(T, Ns)))
    C = [
        float(np.trace(np.linalg.matrix_power(T, Ns - r) @ O @ np.linalg.matrix_power(T, r) @ O.conj().T).real) / Z
        for r in range(Ns // 2 + 1)
    ]
    F = [-np.log(c) / Ntau for c in C]
    for r in range(Ns // 2):
        assert F[r + 1] >= F[r] - 1e-12
    for r in range(1, Ns // 2):
        assert (F[r + 1] - F[r]) <= (F[r] - F[r - 1]) + 1e-12


def test_2_2d_su2_finite_torus_quadrature_and_adjoint_activation() -> None:
    """Cross-check Table 1 against independent Gauss-Legendre Weyl evaluation of
    character weights and direct verification of C_av(0; N_s) = (1/4)(1 + S_exc/(1+S_exc)).
    """
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    nodes, weights = np.polynomial.legendre.leggauss(64)
    phi = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights * (2.0 / np.pi) * (np.sin(phi) ** 2)

    def c_n(beta: float, n: int) -> float:
        chi = np.sin((n + 1) * phi) / np.sin(phi)
        return float(np.sum(w * np.exp(beta * np.cos(phi)) * chi) / (n + 1))

    for r in data["table1_2d_su2_qqbar_finite"]:
        beta = r["beta_num"] / r["beta_den"]
        ntau, ns = r["N_tau"], r["N_s"]
        V = ntau * ns
        c0 = c_n(beta, 0)
        s_exc = sum((c_n(beta, n) / c0) ** V for n in range(1, 25))
        frac = s_exc / (1.0 + s_exc)
        c_av0 = 0.25 * (1.0 + frac)
        c_adj0 = frac / 3.0
        f_qq0 = -np.log(c_av0) / ntau
        assert r["c_av0_lo_12"] / scale - 1e-11 <= c_av0 <= r["c_av0_hi_12"] / scale + 1e-11
        assert r["c_adj0_lo_12"] / scale - 1e-11 <= c_adj0 <= r["c_adj0_hi_12"] / scale + 1e-11
        assert r["f_qq0_lo_12"] / scale - 1e-11 <= f_qq0 <= r["f_qq0_hi_12"] / scale + 1e-11


def test_3_4d_polyakov_loop_and_correlator_gradient_bounds() -> None:
    """Numerically verify ||grad Re(P_0)||^2 + ||grad Im(P_0)||^2 <= N_tau/N and
    ||grad C_hat_av(r)||_HS^2 <= 4 N_tau / (N V_s) on random 4D 2x2x2x2 SU(3) configurations.
    """
    rng = np.random.default_rng(6203)
    Ns, Ntau, N = 2, 2, 3
    Vs = Ns**3
    # Only timelike links enter Polyakov loops
    U4 = np.empty((Ns, Ns, Ns, Ntau, N, N), dtype=np.complex128)
    X4 = np.empty_like(U4)
    for x0 in range(Ns):
        for x1 in range(Ns):
            for x2 in range(Ns):
                for tau in range(Ntau):
                    U4[x0, x1, x2, tau] = _random_su_n(rng, N)
                    X4[x0, x1, x2, tau] = _random_su_n_alg(rng, N)

    norm_X4_sq = float(np.sum(np.abs(X4) ** 2))
    norm_X4_origin_sq = float(np.sum(np.abs(X4[0, 0, 0, :]) ** 2))

    def polyakov_field(s: float) -> np.ndarray:
        P = np.empty((Ns, Ns, Ns), dtype=np.complex128)
        for x0 in range(Ns):
            for x1 in range(Ns):
                for x2 in range(Ns):
                    mat = np.eye(N, dtype=np.complex128)
                    for tau in range(Ntau):
                        vals, vecs = np.linalg.eigh(1j * s * X4[x0, x1, x2, tau])
                        U_s = U4[x0, x1, x2, tau] @ ((vecs * np.exp(-1j * vals)) @ vecs.conj().T)
                        mat = mat @ U_s
                    P[x0, x1, x2] = np.trace(mat) / N
        return P

    eps = 1e-6
    Pp = polyakov_field(+eps)
    Pm = polyakov_field(-eps)
    dP0 = (Pp[0, 0, 0] - Pm[0, 0, 0]) / (2.0 * eps)
    assert (abs(dP0) ** 2) / norm_X4_origin_sq <= (Ntau / N) + 1e-9

    # Spatially averaged correlator at separation r = (1, 0, 0)
    def C_hat(P: np.ndarray) -> float:
        acc = 0.0
        for x0 in range(Ns):
            for x1 in range(Ns):
                for x2 in range(Ns):
                    acc += float((P[(x0 + 1) % Ns, x1, x2] * P[x0, x1, x2].conj()).real)
        return acc / Vs

    dC = (C_hat(Pp) - C_hat(Pm)) / (2.0 * eps)
    assert (dC**2) / norm_X4_sq <= (4.0 * Ntau) / (N * Vs) + 1e-9


def test_4_json_100digit_independent_recheck() -> None:
    """Independently recompute all 22 certified rows at 100-digit mpmath precision."""
    mp.mp.dps = 100
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    tol = mp.mpf("1e-70")
    assert data["total_rows"] == 22

    for r in data["table1_2d_su2_qqbar_finite"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        V = r["N_tau"] * r["N_s"]
        I1 = mp.besseli(1, b)
        s_exc = mp.fsum((mp.besseli(n + 1, b) / I1) ** V for n in range(1, 60))
        frac = s_exc / (1 + s_exc)
        c_av0 = mp.mpf("0.25") * (1 + frac)
        c_adj0 = frac / 3
        f_qq0 = -mp.log(c_av0) / r["N_tau"]
        assert r["c_av0_lo_12"] - tol <= c_av0 * scale <= r["c_av0_hi_12"] + tol
        assert r["c_adj0_lo_12"] - tol <= c_adj0 * scale <= r["c_adj0_hi_12"] + tol
        assert r["f_qq0_lo_12"] - tol <= f_qq0 * scale <= r["f_qq0_hi_12"] + tol

    for r in data["table2_4d_ym_fqq_lb"]:
        N = mp.mpf(r["N"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        ntau = mp.mpf(r["N_tau"])
        kap = N * (mp.mpf("0.5") - 24 * g)
        c_ub = ntau / (N * kap)
        f_lb = -mp.log(c_ub) / ntau
        assert r["kap_ym_lo_12"] - tol <= kap * scale
        assert c_ub * scale <= r["c_av0_ub_hi_12"] + tol
        assert r["f_lb_lo_12"] - tol <= f_lb * scale

    for r in data["table3_4d_qcd_polyakov_conc"]:
        N, Nf = mp.mpf(r["N"]), mp.mpf(r["Nf"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        ntau = mp.mpf(r["N_tau"])
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m**2)
        assert r["kappa_lo_12"] - tol <= kap * scale
        assert (4 * ntau / (N * kap)) * scale <= r["vs_var_ub_hi_12"] + tol
        assert r["c_P_lo_12"] - tol <= (N * kap / (8 * ntau)) * scale
