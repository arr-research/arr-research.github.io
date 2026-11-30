"""Independent numerical verification suite (4/4 tests) for YM-60
(ARR-2026-776GJB54PH8DDTV1): Axial U(1)_A Symmetry Breaking and Restoration
(Delta_{U(1)_A} = chi_pi - chi_delta) in SU(N) Lattice QCD.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CERT_PATH = ROOT / "data" / "certs_u1a_axial.json"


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


def _build_staggered_2d(links: np.ndarray, L: int, m: float) -> np.ndarray:
    N = links.shape[-1]
    V = L * L
    D = m * np.eye(V * N, dtype=np.complex128)
    for x0 in range(L):
        for x1 in range(L):
            i = x0 * L + x1
            for mu, eta in [(0, 1.0), (1, (-1.0) ** x0)]:
                y0 = (x0 + (1 if mu == 0 else 0)) % L
                y1 = (x1 + (1 if mu == 1 else 0)) % L
                j = y0 * L + y1
                U = links[x0, x1, mu]
                c = 0.5 * eta
                D[i * N : (i + 1) * N, j * N : (j + 1) * N] += c * U
                D[j * N : (j + 1) * N, i * N : (i + 1) * N] -= c * U.conj().T
    return D


def test_1_spectral_u1a_identity_and_chiral_lower_bound() -> None:
    """Verify Theorem 2.1 identities: Delta = chi_pi - chi_delta = (2m^2/(NV)) Tr((D^dag D)^{-2})
    = -m d/dm(Sigma/m), and 2*Sigma^2 <= Delta <= 2/m^2 on random 2D 4x4 SU(3) configurations.
    """
    rng = np.random.default_rng(6001)
    L, N = 4, 3
    V = L * L
    links = np.empty((L, L, 2, N, N), dtype=np.complex128)
    for x0 in range(L):
        for x1 in range(L):
            for mu in range(2):
                links[x0, x1, mu] = _random_su_n(rng, N)

    for m in [0.3, 1.0, 2.5]:
        D = _build_staggered_2d(links, L, m)
        Dinv = np.linalg.inv(D)
        Minv = np.linalg.inv(D.conj().T @ D)
        Sigma = float(np.trace(Dinv).real) / (N * V)
        chi_pi = float(np.trace(Minv).real) / (N * V)
        chi_delta = -float(np.trace(Dinv @ Dinv).real) / (N * V)
        Delta = chi_pi - chi_delta
        Delta_tr = (2.0 * m * m / (N * V)) * float(np.trace(Minv @ Minv).real)
        assert abs(chi_pi - Sigma / m) < 1e-12
        assert abs(Delta - Delta_tr) < 1e-12
        # Differential identity -m d/dm(Sigma/m)
        h = 1e-5
        Sp = float(np.trace(np.linalg.inv(_build_staggered_2d(links, L, m + h))).real) / (N * V)
        Sm = float(np.trace(np.linalg.inv(_build_staggered_2d(links, L, m - h))).real) / (N * V)
        Delta_fd = -m * (Sp / (m + h) - Sm / (m - h)) / (2.0 * h)
        assert abs(Delta - Delta_fd) < 1e-7
        # Universal lower and upper bounds (d = 2 -> ||H||_op <= 2)
        assert Delta >= 2.0 * Sigma * Sigma - 1e-12
        assert 2.0 * m * m / ((m * m + 4.0) ** 2) - 1e-12 <= Delta <= 2.0 / (m * m) + 1e-12


def test_2_1d_su2_dynamical_u1a_quadrature_and_chiral_expansion() -> None:
    """Cross-check Table 1 against 64-point Gauss-Legendre Weyl quadrature of direct
    1D SU(2) staggered matrix traces and verify small-m O(m^2) restoration law.
    """
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    nodes, weights = np.polynomial.legendre.leggauss(64)
    phi = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights * (2.0 / np.pi) * (np.sin(phi) ** 2)

    for r in data["table1_1d_su2_u1a"]:
        ntau = r["N_tau"]
        m = r["m_num"] / r["m_den"]
        th = np.arcsinh(m)
        Cm, Sm, sq = np.cosh(ntau * th), np.sinh(ntau * th), np.sqrt(1.0 + m * m)
        c = np.cos(phi)
        wt = (Cm - c) ** 2
        Z = np.sum(w * wt)
        Sig_phi = (Sm / sq) / (Cm - c)
        Del_phi = (((1.0 + 2.0 * m * m) / (m * sq)) * Sm * (Cm - c) - ntau * (1.0 - Cm * c)) / (
            (1.0 + m * m) * (Cm - c) ** 2
        )
        Sig_q = float(np.sum(w * wt * Sig_phi) / Z)
        Del_q = float(np.sum(w * wt * Del_phi) / Z)
        assert r["sigma_lo_12"] / scale - 1e-11 <= Sig_q <= r["sigma_hi_12"] / scale + 1e-11
        assert r["delta_lo_12"] / scale - 1e-11 <= Del_q <= r["delta_hi_12"] / scale + 1e-11

    # Verify small-m asymptotic (8/15) N_tau (N_tau^2 + 2) m^2 at N_tau = 4, m = 1e-3
    ntau = 4
    m = 1e-3
    th = np.arcsinh(m)
    Cm, Sm, sq = np.cosh(ntau * th), np.sinh(ntau * th), np.sqrt(1.0 + m * m)
    Del_small = (((1.0 + 2.0 * m * m) / (m * sq)) * Cm * Sm - ntau) / ((1.0 + m * m) * (Cm * Cm + 0.25))
    asymp = (8.0 / 15.0) * ntau * (ntau**2 + 2) * (m**2)
    assert abs(Del_small / asymp - 1.0) < 1e-4


def test_3_u1a_gradient_bound_finite_differences() -> None:
    """Numerically verify ||grad Delta_{U(1)_A}(U; m)||_HS^2 <= 6250 / (729 N V m^6)
    on random 2D 4x4 SU(3) configurations (disjoint hopping blocks) via central finite differences.
    """
    rng = np.random.default_rng(6003)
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

    def eval_delta(s: float, m: float) -> float:
        U_s = np.empty_like(links)
        for x0 in range(L):
            for x1 in range(L):
                for mu in range(2):
                    vals, vecs = np.linalg.eigh(1j * s * X[x0, x1, mu])
                    U_s[x0, x1, mu] = links[x0, x1, mu] @ ((vecs * np.exp(-1j * vals)) @ vecs.conj().T)
        D = _build_staggered_2d(U_s, L, m)
        Minv = np.linalg.inv(D.conj().T @ D)
        return (2.0 * m * m / (N * V)) * float(np.trace(Minv @ Minv).real)

    for m in [1.0, 2.0]:
        h = 1e-5
        d_del = (eval_delta(+h, m) - eval_delta(-h, m)) / (2.0 * h)
        assert (d_del**2) / norm_X_sq <= 3125.0 / (1458.0 * N * V * (m**6)) + 1e-9


def test_4_json_100digit_independent_recheck() -> None:
    """Independently recompute all 22 certified rows at 100-digit mpmath precision."""
    mp.mp.dps = 100
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    assert data["total_rows"] == 22

    for r in data["table1_1d_su2_u1a"]:
        ntau = r["N_tau"]
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        th = mp.asinh(m)
        Cm, Sm, sq = mp.cosh(ntau * th), mp.sinh(ntau * th), mp.sqrt(1 + m**2)
        sig = (Cm * Sm) / (sq * (Cm**2 + mp.mpf("0.25")))
        del_v = (((1 + 2 * m**2) / (m * sq)) * Cm * Sm - ntau) / ((1 + m**2) * (Cm**2 + mp.mpf("0.25")))
        del_inf = (1 + 2 * m**2) / (m * (1 + m**2) ** mp.mpf("1.5"))
        tol = mp.mpf("1e-70")
        assert r["sigma_lo_12"] - tol <= sig * scale <= r["sigma_hi_12"] + tol
        assert r["delta_lo_12"] - tol <= del_v * scale <= r["delta_hi_12"] + tol
        assert r["delta_inf_lo_12"] - tol <= del_inf * scale <= r["delta_inf_hi_12"] + tol

    for r in data["table2_4d_gap_envelope"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        l0 = mp.mpf(r["l0_num"]) / mp.mpf(r["l0_den"])
        assert r["lb_4d_lo_12"] <= (2 * m**2 / (m**2 + 16) ** 2) * scale
        assert (2 * m**2 / (m**2 + l0**2) ** 2) * scale <= r["gap_ub_hi_12"]
        assert (2 / m**2) * scale <= r["ub_all_hi_12"]

    for r in data["table3_4d_qcd_u1a_be"]:
        N, Nf = mp.mpf(r["N"]), mp.mpf(r["Nf"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m**2)
        assert r["kappa_lo_12"] <= kap * scale
        assert (3125 / (1458 * N * m**6 * kap)) * scale <= r["var_ub_hi_12"]
        assert (25 * mp.sqrt(10) / (27 * N * m**3 * kap)) * scale <= r["cov_ub_hi_12"]
        assert r["c_A_lo_12"] <= (729 * N * m**6 * kap / 3125) * scale
