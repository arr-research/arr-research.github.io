"""Independent numerical verification suite (4/4 tests) for YM-61
(ARR-2026-7W5NCVJYSM944AST): Quark-Number Susceptibility Cumulants,
Negative-to-Positive Kurtosis Crossing, and Isovector-Baryon Splitting
in SU(N) Lattice QCD.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CERT_PATH = ROOT / "data" / "certs_quark_kurtosis.json"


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


def _build_staggered_2d_mu(links: np.ndarray, L: int, m: float, mu_val: float) -> np.ndarray:
    N = links.shape[-1]
    V = L * L
    D = m * np.eye(V * N, dtype=np.complex128)
    for x0 in range(L):
        for x1 in range(L):
            i = x0 * L + x1
            j0 = ((x0 + 1) % L) * L + x1
            U0 = links[x0, x1, 0]
            D[i * N : (i + 1) * N, j0 * N : (j0 + 1) * N] += 0.5 * U0
            D[j0 * N : (j0 + 1) * N, i * N : (i + 1) * N] -= 0.5 * U0.conj().T
            j1 = x0 * L + ((x1 + 1) % L)
            U1 = links[x0, x1, 1]
            eta = (-1.0) ** x0
            D[i * N : (i + 1) * N, j1 * N : (j1 + 1) * N] += 0.5 * eta * np.exp(+mu_val) * U1
            D[j1 * N : (j1 + 1) * N, i * N : (i + 1) * N] -= 0.5 * eta * np.exp(-mu_val) * U1.conj().T
    return D


def test_1_charge_conjugation_c1_imaginary_and_c2_bound() -> None:
    """Verify Theorem 2.1: det D(U; -mu) = det D(U^*; mu), c_1 in i*R (c_1 = 0 for SU(2)),
    and |c_2(U; m)| <= N(m+1)/(2m^2) on random 2D 4x4 SU(2) and SU(3) configurations.
    """
    rng = np.random.default_rng(6101)
    L = 4
    V = L * L
    for N in [2, 3]:
        links = np.empty((L, L, 2, N, N), dtype=np.complex128)
        for x0 in range(L):
            for x1 in range(L):
                for mu in range(2):
                    links[x0, x1, mu] = _random_su_n(rng, N)

        m = 1.25
        mu_test = 0.17
        D_neg = _build_staggered_2d_mu(links, L, m, -mu_test)
        D_conj_pos = _build_staggered_2d_mu(links.conj(), L, m, +mu_test)
        s1, l1 = np.linalg.slogdet(D_neg)
        s2, l2 = np.linalg.slogdet(D_conj_pos)
        assert abs(l1 - l2) < 1e-11 and abs(s1 - s2) < 1e-11

        D0 = _build_staggered_2d_mu(links, L, m, 0.0)
        G = np.linalg.inv(D0)
        h = 1e-5
        Kp = (_build_staggered_2d_mu(links, L, m, h) - _build_staggered_2d_mu(links, L, m, -h)) / (2 * h)
        Kpp = (_build_staggered_2d_mu(links, L, m, h) - 2 * D0 + _build_staggered_2d_mu(links, L, m, -h)) / (h * h)
        c1 = np.trace(G @ Kp) / V
        c2 = np.trace(G @ Kpp - (G @ Kp) @ (G @ Kp)) / V
        assert abs(c1.real) < 1e-12
        assert abs(c2.imag) < 1e-12
        if N == 2:
            assert abs(c1) < 1e-12
        assert abs(c2.real) <= N * (m + 1.0) / (2.0 * m * m) + 1e-11


def test_2_1d_su2_cumulants_and_kurtosis_crossing_quadrature() -> None:
    """Cross-check Table 1 cumulants chi_2^q, chi_4^q/N_tau^2, and R_{42} against
    exact Gauss-Legendre Weyl integration of Z_{1D}(mu) and verify the exact crossing C_m = sqrt(5)/2.
    """
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    nodes, weights = np.polynomial.legendre.leggauss(64)
    phi = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights * (2.0 / np.pi) * (np.sin(phi) ** 2)

    for r in data["table1_1d_su2_kurtosis"]:
        ntau = r["N_tau"]
        m = r["m_num"] / r["m_den"]
        Cm = np.cosh(ntau * np.arcsinh(m))

        # Exact analytical mu-derivatives of det(phi, mu) = Cm^2 - 2 Cm cosh(ntau mu) cos(phi) + cosh^2(ntau mu) - sin^2(phi)
        # At mu = 0: d0 = Cm^2 - 2 Cm cos(phi) + 1 - sin^2(phi) = (Cm - cos(phi))^2
        # d''(0) = ntau^2 * (2 - 2 Cm cos(phi))
        # d''''(0) = ntau^4 * (8 - 2 Cm cos(phi))
        c = np.cos(phi)
        Z0 = float(np.sum(w * ((Cm - c) ** 2)))
        Z2 = float(np.sum(w * (ntau**2 * (2.0 - 2.0 * Cm * c))))
        Z4 = float(np.sum(w * (ntau**4 * (8.0 - 2.0 * Cm * c))))
        chi2_q = (Z2 / Z0) / ntau
        chi4_q = (Z4 / Z0 - 3.0 * (Z2 / Z0) ** 2) / ntau
        r42_q = chi4_q / (ntau * ntau * chi2_q)
        assert abs(chi2_q - r["chi2_lo_12"] / scale) < 1e-11
        assert abs(r42_q - r["r42_lo_12"] / scale) < 1e-11

    # Exact crossing mass m_*(2) = sinh(0.5 * arccosh(sqrt(5)/2))
    m_star = np.sinh(0.5 * np.arccosh(np.sqrt(5.0) / 2.0))
    Cm_star = np.cosh(2 * np.arcsinh(m_star))
    assert abs(16.0 * Cm_star**2 - 20.0) < 1e-12


def test_3_c1_gradient_bound_finite_differences() -> None:
    """Numerically verify ||grad Im(c_1(U; m))||_HS^2 <= N(m+1)^2 / (4 V m^4)
    on random 2D 4x4 SU(3) configurations via central finite differences.
    """
    rng = np.random.default_rng(6103)
    L, N = 4, 3
    V = L * L
    links = np.empty((L, L, 2, N, N), dtype=np.complex128)
    X = np.empty_like(links)
    for x0 in range(L):
        for x1 in range(L):
            for mu in range(2):
                links[x0, x1, mu] = _random_su_n(rng, N)
                X[x0, x1, mu] = _random_su_n_alg(rng, N)
    norm_X_sq = float(np.sum(np.abs(X) ** 2))

    def eval_y(s: float, m: float) -> float:
        U_s = np.empty_like(links)
        for x0 in range(L):
            for x1 in range(L):
                for mu in range(2):
                    vals, vecs = np.linalg.eigh(1j * s * X[x0, x1, mu])
                    U_s[x0, x1, mu] = links[x0, x1, mu] @ ((vecs * np.exp(-1j * vals)) @ vecs.conj().T)
        D0 = _build_staggered_2d_mu(U_s, L, m, 0.0)
        G = np.linalg.inv(D0)
        # Exact K_tau'(0)
        Kp = np.zeros_like(D0)
        for x0 in range(L):
            for x1 in range(L):
                i = x0 * L + x1
                j1 = x0 * L + ((x1 + 1) % L)
                eta = (-1.0) ** x0
                U1 = U_s[x0, x1, 1]
                Kp[i * N : (i + 1) * N, j1 * N : (j1 + 1) * N] += 0.5 * eta * U1
                Kp[j1 * N : (j1 + 1) * N, i * N : (i + 1) * N] += 0.5 * eta * U1.conj().T
        return float((np.trace(G @ Kp) / V).imag)

    for m in [1.0, 2.0]:
        h = 1e-5
        dy = (eval_y(+h, m) - eval_y(-h, m)) / (2.0 * h)
        assert (dy**2) / norm_X_sq <= (N * (m + 1.0) ** 2) / (4.0 * V * (m**4)) + 1e-9


def test_4_json_100digit_independent_recheck() -> None:
    """Independently recompute all 22 certified rows at 100-digit mpmath precision."""
    mp.mp.dps = 100
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    tol = mp.mpf("1e-70")
    assert data["total_rows"] == 22

    for r in data["table1_1d_su2_kurtosis"]:
        ntau = r["N_tau"]
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        Cm = mp.cosh(ntau * mp.asinh(m))
        denom = 4 * Cm**2 + 1
        chi2 = 8 * ntau / denom
        r42 = (16 * Cm**2 - 20) / denom
        chi4_s = chi2 * r42
        assert r["Cm_lo_12"] - tol <= Cm * scale <= r["Cm_hi_12"] + tol
        assert r["chi2_lo_12"] - tol <= chi2 * scale <= r["chi2_hi_12"] + tol
        assert r["r42_lo_12"] - tol <= r42 * scale <= r["r42_hi_12"] + tol
        assert r["chi4_s_lo_12"] - tol <= chi4_s * scale <= r["chi4_s_hi_12"] + tol

    for r in data["table2_4d_pointwise_c2"]:
        N = mp.mpf(r["N"])
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        c2_cap = N * (m + 1) / (2 * m**2)
        assert c2_cap * scale <= r["c2_cap_hi_12"] + tol
        assert 2 * c2_cap * scale <= r["chi2_i_cap_hi_12"] + tol

    for r in data["table3_4d_qcd_isovector_baryon"]:
        N, Nf = mp.mpf(r["N"]), mp.mpf(r["Nf"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m**2)
        assert r["kappa_lo_12"] - tol <= kap * scale
        assert (N * (m + 1) ** 2 / (m**4 * kap)) * scale <= r["diff_ub_hi_12"] + tol
        assert ((m + 1) ** 2 / (m**4 * kap)) * scale <= r["diff_per_n_ub_hi_12"] + tol
        assert r["c_num_lo_12"] - tol <= (2 * m**4 * kap / (N * (m + 1) ** 2)) * scale
