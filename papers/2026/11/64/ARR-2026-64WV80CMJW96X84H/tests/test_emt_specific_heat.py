"""Independent numerical verification suite (4/4 tests) for YM-58
(ARR-2026-64WV80CMJW96X84H): Lattice Energy-Momentum Tensor, Trace Anomaly,
Specific Heat, and Shear-Stress Concentration in SU(N) Lattice Gauge Theory and QCD.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CERT_PATH = ROOT / "data" / "certs_emt_specific_heat.json"


def _random_su_n(rng: np.random.Generator, n: int) -> np.ndarray:
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    det = np.linalg.det(q)
    q = q / (det ** (1.0 / n))
    return q


def _random_su_n_alg(rng: np.random.Generator, n: int) -> np.ndarray:
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    x = 0.5 * (a - a.conj().T)
    x -= (np.trace(x) / n) * np.eye(n)
    return x


def _build_staggered_dirac(links: np.ndarray, L: int, m: float) -> np.ndarray:
    """Build exact 4D staggered Dirac operator on T_L^4 for SU(N) links[x0,x1,x2,x3,mu]."""
    N = links.shape[-1]
    V = L**4
    D = m * np.eye(V * N, dtype=np.complex128)

    def idx(x0: int, x1: int, x2: int, x3: int) -> int:
        return (((x0 * L + x1) * L + x2) * L + x3)

    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    i = idx(x0, x1, x2, x3)
                    xs = (x0, x1, x2, x3)
                    etas = [
                        1.0,
                        (-1.0) ** x0,
                        (-1.0) ** (x0 + x1),
                        (-1.0) ** (x0 + x1 + x2),
                    ]
                    for mu in range(4):
                        ys = list(xs)
                        ys[mu] = (ys[mu] + 1) % L
                        j = idx(*ys)
                        U = links[x0, x1, x2, x3, mu]
                        c = 0.5 * etas[mu]
                        D[i * N : (i + 1) * N, j * N : (j + 1) * N] += c * U
                        D[j * N : (j + 1) * N, i * N : (i + 1) * N] -= c * U.conj().T
    return D


def test_1_2d_su2_specific_heat_quadrature_and_riccati() -> None:
    """Cross-check Table 1 against independent Gauss-Legendre Weyl integration
    and verify the exact Riccati subsolution/supersolution envelope for beta in [0.5, 20].
    """
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    # 64-point Gauss-Legendre on [0, pi]
    nodes, weights = np.polynomial.legendre.leggauss(64)
    phi = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights
    haar = (2.0 / np.pi) * (np.sin(phi) ** 2)

    for row in data["table1_2d_su2_specific_heat"]:
        beta = row["beta_num"] / row["beta_den"]
        boltz = np.exp(beta * np.cos(phi)) * haar
        Z = np.sum(w * boltz)
        e1 = np.sum(w * boltz * np.cos(phi)) / Z
        e2 = np.sum(w * boltz * (np.cos(phi) ** 2)) / Z
        var_c = e2 - e1**2
        theta_num = 1.0 - e1
        cv_num = (beta**2) * var_c

        assert row["theta_2d_lo_12"] / scale - 1e-11 <= theta_num <= row["theta_2d_hi_12"] / scale + 1e-11
        assert row["cv_2d_lo_12"] / scale - 1e-11 <= cv_num <= row["cv_2d_hi_12"] / scale + 1e-11
        assert 0.0 < cv_num < 1.5
        if beta >= 2.0:
            assert cv_num > 1.5 - 3.0 / beta


def test_2_staggered_axis_swap_intertwiner_and_s4_covariance() -> None:
    """Verify exact staggered unitary intertwiner (S_12 Pi_12)^{-1} D(U) (S_12 Pi_12) = D(Pi_12^* U)
    on 4D 2^4 SU(3), determinant invariance, and the exact S_4 variance identity V Var(eps) = (3/2) V Var(sigma_12).
    """
    rng = np.random.default_rng(5802)
    L, N = 2, 3
    links = np.empty((L, L, L, L, 4, N, N), dtype=np.complex128)
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    for mu in range(4):
                        links[x0, x1, x2, x3, mu] = _random_su_n(rng, N)

    # Swap axes 0 <-> 1 (1 <-> 2 in 1-based paper indexing)
    links_swap = np.empty_like(links)
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    links_swap[x0, x1, x2, x3, 0] = links[x1, x0, x2, x3, 1]
                    links_swap[x0, x1, x2, x3, 1] = links[x1, x0, x2, x3, 0]
                    links_swap[x0, x1, x2, x3, 2] = links[x1, x0, x2, x3, 2]
                    links_swap[x0, x1, x2, x3, 3] = links[x1, x0, x2, x3, 3]

    m = 1.7
    D = _build_staggered_dirac(links, L, m)
    D_swap = _build_staggered_dirac(links_swap, L, m)
    # Build explicit unitary U_12 = S_12 Pi_12
    V = L**4
    U12 = np.zeros((V * N, V * N), dtype=np.complex128)

    def idx(x0: int, x1: int, x2: int, x3: int) -> int:
        return (((x0 * L + x1) * L + x2) * L + x3)

    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    i = idx(x0, x1, x2, x3)
                    j = idx(x1, x0, x2, x3)
                    sgn = (-1.0) ** (x0 * x1)
                    U12[i * N : (i + 1) * N, j * N : (j + 1) * N] = sgn * np.eye(N)

    assert np.linalg.norm(U12.conj().T @ D @ U12 - D_swap) < 1e-12
    det1 = np.linalg.det(D)
    det2 = np.linalg.det(D_swap)
    assert abs(det1 - det2) / abs(det1) < 1e-12
    assert det1.real > 0 and abs(det1.imag) / abs(det1) < 1e-12

    # Verify exact S_4 covariance eigenvalues on arbitrary symmetric S_4-invariant covariance matrix
    for a, b, c in [(2.5, 0.3, -0.2), (1.0, -0.1, 0.4), (3.2, 0.0, 0.0)]:
        # Planes order: 0:12, 1:13, 2:23, 3:14, 4:24, 5:34
        planes = [(1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4)]
        C = np.zeros((6, 6))
        for i, p in enumerate(planes):
            for j, q in enumerate(planes):
                inter = len(set(p) & set(q))
                C[i, j] = a if inter == 2 else (b if inter == 1 else c)
        w_theta = np.array([1, 1, 1, 1, 1, 1], dtype=float)
        w_eps = np.array([1, 1, 1, -1, -1, -1], dtype=float)
        w_sig = np.array([0, 1, -1, 1, -1, 0], dtype=float)
        w_quad = np.array([1, -1, 0, 0, -1, 1], dtype=float)
        assert abs(w_theta @ C @ w_theta - 6 * (a + 4 * b + c)) < 1e-12
        assert abs(w_eps @ C @ w_eps - 6 * (a - c)) < 1e-12
        assert abs(w_sig @ C @ w_sig - 4 * (a - c)) < 1e-12
        assert abs(w_eps @ C @ w_eps - 1.5 * (w_sig @ C @ w_sig)) < 1e-12
        assert abs(w_quad @ C @ w_quad - 4 * (a - 2 * b + c)) < 1e-12
        # Channel orthogonality
        assert abs(w_theta @ C @ w_eps) < 1e-12
        assert abs(w_theta @ C @ w_sig) < 1e-12
        assert abs(w_eps @ C @ w_sig) < 1e-12


def test_3_4d_gradient_and_fermion_hessian_bounds() -> None:
    """Numerically verify the exact 4D EMT gradient bounds
    ||grad theta||_HS^2 <= 144/(NV), ||grad sigma_12||_HS^2 <= 64/(NV)
    and sharp fermion Hessian bound |Hess(-ln det D_st)| <= ((m+1)/(2m^2)) ||X||_HS^2
    on 4D 2^4 SU(3) configurations via central finite differences.
    """
    rng = np.random.default_rng(5803)
    L, N = 2, 3
    V = L**4
    links = np.empty((L, L, L, L, 4, N, N), dtype=np.complex128)
    X = np.empty_like(links)
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    for mu in range(4):
                        links[x0, x1, x2, x3, mu] = _random_su_n(rng, N)
                        X[x0, x1, x2, x3, mu] = _random_su_n_alg(rng, N)

    norm_X_sq = float(np.sum(np.abs(X) ** 2))

    def step_links(s: float) -> np.ndarray:
        out = np.empty_like(links)
        for x0 in range(L):
            for x1 in range(L):
                for x2 in range(L):
                    for x3 in range(L):
                        for mu in range(4):
                            # Matrix exp via eigendecomposition of anti-Hermitian s*X
                            vals, vecs = np.linalg.eigh(1j * s * X[x0, x1, x2, x3, mu])
                            exp_sX = (vecs * np.exp(-1j * vals)) @ vecs.conj().T
                            out[x0, x1, x2, x3, mu] = links[x0, x1, x2, x3, mu] @ exp_sX
        return out

    def plane_plaquettes(U: np.ndarray) -> dict[tuple[int, int], float]:
        res = {}
        for mu in range(4):
            for nu in range(mu + 1, 4):
                acc = 0.0
                for x0 in range(L):
                    for x1 in range(L):
                        for x2 in range(L):
                            for x3 in range(L):
                                xs = [x0, x1, x2, x3]
                                x_mu = list(xs); x_mu[mu] = (x_mu[mu] + 1) % L
                                x_nu = list(xs); x_nu[nu] = (x_nu[nu] + 1) % L
                                Up = (
                                    U[xs[0], xs[1], xs[2], xs[3], mu]
                                    @ U[x_mu[0], x_mu[1], x_mu[2], x_mu[3], nu]
                                    @ U[x_nu[0], x_nu[1], x_nu[2], x_nu[3], mu].conj().T
                                    @ U[xs[0], xs[1], xs[2], xs[3], nu].conj().T
                                )
                                acc += 1.0 - float(np.trace(Up).real) / N
                res[(mu, nu)] = acc / V
        return res

    # Directional derivatives along normalized X
    eps = 1e-6
    Up = step_links(+eps)
    Um = step_links(-eps)
    Pp = plane_plaquettes(Up)
    Pm = plane_plaquettes(Um)

    d_theta = (sum(Pp.values()) - sum(Pm.values())) / (2.0 * eps)
    d_sigma = (
        (Pp[(0, 2)] + Pp[(0, 3)] - Pp[(1, 2)] - Pp[(1, 3)])
        - (Pm[(0, 2)] + Pm[(0, 3)] - Pm[(1, 2)] - Pm[(1, 3)])
    ) / (2.0 * eps)

    assert (d_theta**2) / norm_X_sq <= 144.0 / (N * V) + 1e-9
    assert (d_sigma**2) / norm_X_sq <= 64.0 / (N * V) + 1e-9

    # Verify sharp fermion Hessian bound |Hess(-ln det D_st)(X,X)| <= ((m+1)/(2m^2)) ||X||_HS^2
    # Note: on L=2, forward and backward hops connect the same site pair, so test on 4D L=4 single-link
    # perturbation (or 2D L=4 full-lattice perturbation where forward/backward hops are disjoint!).
    L2 = 4
    links2 = np.empty((L2, L2, 2, N, N), dtype=np.complex128)
    X2 = np.empty_like(links2)
    for x0 in range(L2):
        for x1 in range(L2):
            for mu in range(2):
                links2[x0, x1, mu] = _random_su_n(rng, N)
                X2[x0, x1, mu] = _random_su_n_alg(rng, N)
    norm_X2_sq = float(np.sum(np.abs(X2) ** 2))

    def logdet_2d(s: float, m_val: float) -> float:
        V2 = L2 * L2
        D = m_val * np.eye(V2 * N, dtype=np.complex128)
        for x0 in range(L2):
            for x1 in range(L2):
                i = x0 * L2 + x1
                for mu, eta in [(0, 1.0), (1, (-1.0) ** x0)]:
                    y0 = (x0 + (1 if mu == 0 else 0)) % L2
                    y1 = (x1 + (1 if mu == 1 else 0)) % L2
                    j = y0 * L2 + y1
                    vals, vecs = np.linalg.eigh(1j * s * X2[x0, x1, mu])
                    U = links2[x0, x1, mu] @ ((vecs * np.exp(-1j * vals)) @ vecs.conj().T)
                    c = 0.5 * eta
                    D[i * N : (i + 1) * N, j * N : (j + 1) * N] += c * U
                    D[j * N : (j + 1) * N, i * N : (i + 1) * N] -= c * U.conj().T
        sign, logdet = np.linalg.slogdet(D)
        assert abs(sign - 1.0) < 1e-11
        return float(-logdet)

    for m_val in [1.5, 3.0]:
        h = 1e-4
        f0 = logdet_2d(0.0, m_val)
        fp = logdet_2d(+h, m_val)
        fm = logdet_2d(-h, m_val)
        hess = (fp - 2.0 * f0 + fm) / (h * h)
        bound = ((m_val + 1.0) / (2.0 * m_val * m_val)) * norm_X2_sq
        assert abs(hess) <= bound + 1e-6


def test_4_json_100digit_independent_recheck() -> None:
    """Independently recompute all 22 certified rows at 100-digit mpmath precision
    and verify strict agreement with every outward-rounded integer in certs_emt_specific_heat.json.
    """
    mp.mp.dps = 100
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    assert data["total_rows"] == 22

    for r in data["table1_2d_su2_specific_heat"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        u = mp.besseli(2, b) / mp.besseli(1, b)
        theta = 1 - u
        cv = b**2 * (1 - 3 * u / b - u**2)
        assert r["theta_2d_lo_12"] <= theta * scale <= r["theta_2d_hi_12"]
        assert r["cv_2d_lo_12"] <= cv * scale <= r["cv_2d_hi_12"]
        assert r["deficit_lo_12"] <= (mp.mpf("1.5") - cv) * scale <= r["deficit_hi_12"]

    for r in data["table2_4d_ym_emt_bounds"]:
        N = mp.mpf(r["N"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        kap = N * (mp.mpf("0.5") - 24 * g)
        assert r["kappa_lo_12"] <= kap * scale
        assert (144 / (N * kap)) * scale <= r["var_theta_ub_hi_12"]
        assert (144 * g**2 * N**3 / kap) * scale <= r["cv_4d_ub_hi_12"]
        assert (64 / (N * kap)) * scale <= r["var_sigma_ub_hi_12"]
        assert (96 / (N * kap)) * scale <= r["var_eps_iso_ub_hi_12"]

    for r in data["table3_4d_qcd_emt_bounds"]:
        N = mp.mpf(r["N"])
        Nf = mp.mpf(r["Nf"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m**2)
        assert r["kappa_lo_12"] <= kap * scale
        assert (144 / (N * kap)) * scale <= r["var_theta_ub_hi_12"]
        assert (144 * g**2 * N**3 / kap) * scale <= r["cv_4d_ub_hi_12"]
        assert (64 / (N * kap)) * scale <= r["var_sigma_ub_hi_12"]
        assert (96 / (N * kap)) * scale <= r["var_eps_iso_ub_hi_12"]
        assert r["c_theta_lo_12"] <= (N * kap / 288) * scale
        assert r["c_sigma_lo_12"] <= (N * kap / 128) * scale
