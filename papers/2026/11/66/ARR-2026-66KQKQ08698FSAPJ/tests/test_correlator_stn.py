"""Independent numerical verification suite (4/4 tests) for YM-59
(ARR-2026-66KQKQ08698FSAPJ): Transfer-Matrix Correlators, Effective-Mass
Monotonicity, and Signal-to-Noise Ceilings in SU(N) Lattice Gauge Theory and QCD.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CERT_PATH = ROOT / "data" / "certs_correlator_stn.json"


def _random_su_n(rng: np.random.Generator, n: int) -> np.ndarray:
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q = q / (np.linalg.det(q) ** (1.0 / n))
    return q


def _random_su_n_alg(rng: np.random.Generator, n: int) -> np.ndarray:
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    x = 0.5 * (a - a.conj().T)
    x -= (np.trace(x) / n) * np.eye(n)
    return x


def test_1_finite_ntau_transfer_matrix_logconvexity_and_stn_ceiling() -> None:
    """Verify Theorem 2.1 (log-convexity, effective-mass monotonicity, and
    exact finite-N_tau Lepage-Parisi StN ceiling) on random positive self-adjoint
    transfer matrices T and zero-mean symmetry-odd Hermitian operators O.
    """
    rng = np.random.default_rng(5901)
    dim = 12
    for N_tau in [6, 8, 10]:
        # Block-diagonal Z_2 symmetry: even sector (0..5), odd sector (6..11)
        E_even = np.sort(rng.uniform(0.0, 2.0, size=dim // 2))
        E_even[0] = 0.0
        E_odd = np.sort(rng.uniform(0.3, 2.5, size=dim // 2))
        E = np.concatenate([E_even, E_odd])
        T = np.diag(np.exp(-E))
        # Symmetry-odd Hermitian operator O maps even <-> odd
        B = rng.normal(size=(dim // 2, dim // 2))
        O = np.zeros((dim, dim))
        O[: dim // 2, dim // 2 :] = B
        O[dim // 2 :, : dim // 2] = B.T
        O2 = O @ O
        Z = float(np.trace(np.linalg.matrix_power(T, N_tau)))

        C = []
        V = []
        for t in range(N_tau // 2 + 1):
            Tt = np.linalg.matrix_power(T, t)
            Tnt = np.linalg.matrix_power(T, N_tau - t)
            ct = float(np.trace(Tnt @ O @ Tt @ O)) / Z
            c2t = float(np.trace(Tnt @ O2 @ Tt @ O2)) / Z
            C.append(ct)
            V.append(c2t - ct * ct)

        # Log-convexity and effective-mass monotonicity on 0 <= t <= N_tau/2 - 1
        for t in range(1, N_tau // 2):
            assert C[t] ** 2 <= C[t - 1] * C[t + 1] + 1e-12
        meff = [np.log(C[t] / C[t + 1]) for t in range(N_tau // 2)]
        for t in range(len(meff) - 1):
            assert meff[t] >= meff[t + 1] - 1e-12
        assert meff[-1] >= -1e-12

        # Universal StN ceiling at every t >= 1
        for t in range(1, N_tau // 2 + 1):
            assert V[t] >= C[0] ** 2 - C[t] ** 2 - 1e-12
            stn = C[t] / np.sqrt(V[t])
            stn_ceil = C[t] / np.sqrt(C[0] ** 2 - C[t] ** 2)
            assert stn <= stn_ceil + 1e-12


def test_2_2d_su2_character_transfer_matrix_and_clebsch_gordan_stn() -> None:
    """Cross-check Table 1 and Table 2 against direct Weyl Gauss-Legendre integration
    of the 2D SU(2) transfer kernel and Clebsch-Gordan decomposition chi_{1/2}^2 = 1 + chi_1.
    """
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    nodes, weights = np.polynomial.legendre.leggauss(64)
    phi = 0.5 * np.pi * (nodes + 1.0)
    w = 0.5 * np.pi * weights
    haar = (2.0 / np.pi) * (np.sin(phi) ** 2)

    def char_coeff(beta: float, n: int) -> float:
        chi = np.sin((n + 1) * phi) / np.sin(phi)
        return float(np.sum(w * np.exp(beta * np.cos(phi)) * chi * haar) / (n + 1))

    # Verify Clebsch-Gordan identity chi_{1/2}^2 = 1 + chi_1 pointwise
    chi_h = np.sin(2 * phi) / np.sin(phi)
    chi_1 = np.sin(3 * phi) / np.sin(phi)
    assert np.max(np.abs(chi_h**2 - (1.0 + chi_1))) < 1e-12

    for r in data["table1_2d_su2_stn"]:
        beta = r["beta_num"] / r["beta_den"]
        L, t = r["L"], r["t"]
        c0 = char_coeff(beta, 0)
        c1 = char_coeff(beta, 1)
        c2 = char_coeff(beta, 2)
        C_t = (c1 / c0) ** (L * t)
        V_t = 1.0 + (c2 / c0) ** (L * t) - C_t**2
        stn = C_t / np.sqrt(V_t)
        assert r["C_t_lo_12"] / scale - 1e-11 <= C_t <= r["C_t_hi_12"] / scale + 1e-11
        assert r["V_t_lo_12"] / scale - 1e-11 <= V_t <= r["V_t_hi_12"] / scale + 1e-11
        assert r["stn_exact_lo_12"] / scale - 1e-11 <= stn <= r["stn_exact_hi_12"] / scale + 1e-11

    # Table 2 multi-state effective mass
    c0_4 = char_coeff(4.0, 0)
    c1_4 = char_coeff(4.0, 1)
    c3_4 = char_coeff(4.0, 3)
    for r in data["table2_2d_su2_effmass"]:
        t = r["t"]
        Ct = (c1_4 / c0_4) ** (2 * t) + (c3_4 / c0_4) ** (2 * t)
        Ct1 = (c1_4 / c0_4) ** (2 * (t + 1)) + (c3_4 / c0_4) ** (2 * (t + 1))
        meff = np.log(Ct / Ct1)
        assert r["meff_lo_12"] / scale - 1e-11 <= meff <= r["meff_hi_12"] / scale + 1e-11


def test_3_4d_shear_glueball_and_empirical_correlator_gradient_bounds() -> None:
    """Numerically verify ||grad G(tau)||_HS^2 <= 24/(N V_s) and
    ||grad C_hat_G(t)||_HS^2 <= 384/(N V) on random 4D 2^4 SU(3) configurations.
    """
    rng = np.random.default_rng(5903)
    Nt, Ns, N = 2, 2, 3
    Vs = Ns**3
    V = Nt * Vs
    links = np.empty((Ns, Ns, Ns, Nt, 4, N, N), dtype=np.complex128)
    X = np.empty_like(links)
    for x0 in range(Ns):
        for x1 in range(Ns):
            for x2 in range(Ns):
                for tau in range(Nt):
                    for mu in range(4):
                        links[x0, x1, x2, tau, mu] = _random_su_n(rng, N)
                        X[x0, x1, x2, tau, mu] = _random_su_n_alg(rng, N)

    norm_X_sq = float(np.sum(np.abs(X) ** 2))

    def step(s: float) -> np.ndarray:
        out = np.empty_like(links)
        for x0 in range(Ns):
            for x1 in range(Ns):
                for x2 in range(Ns):
                    for tau in range(Nt):
                        for mu in range(4):
                            vals, vecs = np.linalg.eigh(1j * s * X[x0, x1, x2, tau, mu])
                            out[x0, x1, x2, tau, mu] = links[x0, x1, x2, tau, mu] @ (
                                (vecs * np.exp(-1j * vals)) @ vecs.conj().T
                            )
        return out

    def G_slices(U: np.ndarray) -> np.ndarray:
        G = np.zeros(Nt)
        for tau in range(Nt):
            acc = 0.0
            for x0 in range(Ns):
                for x1 in range(Ns):
                    for x2 in range(Ns):
                        # Plaquette (0,2) minus plaquette (1,2) in 0-based (13 - 23 in 1-based)
                        Up13 = (
                            U[x0, x1, x2, tau, 0]
                            @ U[(x0 + 1) % Ns, x1, x2, tau, 2]
                            @ U[x0, x1, (x2 + 1) % Ns, tau, 0].conj().T
                            @ U[x0, x1, x2, tau, 2].conj().T
                        )
                        Up23 = (
                            U[x0, x1, x2, tau, 1]
                            @ U[x0, (x1 + 1) % Ns, x2, tau, 2]
                            @ U[x0, x1, (x2 + 1) % Ns, tau, 1].conj().T
                            @ U[x0, x1, x2, tau, 2].conj().T
                        )
                        acc += (1.0 - float(np.trace(Up13).real) / N) - (
                            1.0 - float(np.trace(Up23).real) / N
                        )
            G[tau] = acc / Vs
        return G

    eps = 1e-6
    Gp = G_slices(step(+eps))
    Gm = G_slices(step(-eps))
    dG0 = (Gp[0] - Gm[0]) / (2.0 * eps)
    # Only spatial links on tau=0 contribute to G(0)
    norm_X_slice0_sq = float(np.sum(np.abs(X[:, :, :, 0, :3]) ** 2))
    assert (dG0**2) / norm_X_slice0_sq <= 24.0 / (N * Vs) + 1e-9

    # Empirical correlator C_hat(t=1)
    Cp = float(np.mean([Gp[(tau + 1) % Nt] * Gp[tau] for tau in range(Nt)]))
    Cm = float(np.mean([Gm[(tau + 1) % Nt] * Gm[tau] for tau in range(Nt)]))
    dC = (Cp - Cm) / (2.0 * eps)
    assert (dC**2) / norm_X_sq <= 384.0 / (N * V) + 1e-9


def test_4_json_100digit_independent_recheck() -> None:
    """Independently recompute all 22 rows at 100-digit mpmath precision."""
    mp.mp.dps = 100
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    scale = data["scale"]
    assert data["total_rows"] == 22

    for r in data["table1_2d_su2_stn"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        L, t = r["L"], r["t"]
        I1, I2, I3 = mp.besseli(1, b), mp.besseli(2, b), mp.besseli(3, b)
        C = (I2 / I1) ** (L * t)
        V = 1 + (I3 / I1) ** (L * t) - C**2
        stn = C / mp.sqrt(V)
        ceil = C / mp.sqrt(1 - C**2)
        assert r["C_t_lo_12"] <= C * scale <= r["C_t_hi_12"]
        assert r["stn_exact_lo_12"] <= stn * scale <= r["stn_exact_hi_12"]
        assert ceil * scale <= r["stn_ceil_hi_12"]

    b4 = mp.mpf(4)
    I1, I2, I4 = mp.besseli(1, b4), mp.besseli(2, b4), mp.besseli(4, b4)
    Eh = 2 * mp.log(I1 / I2)
    for r in data["table2_2d_su2_effmass"]:
        t = r["t"]
        Ct = (I2 / I1) ** (2 * t) + (I4 / I1) ** (2 * t)
        Ct1 = (I2 / I1) ** (2 * (t + 1)) + (I4 / I1) ** (2 * (t + 1))
        meff = mp.log(Ct / Ct1)
        assert r["meff_lo_12"] <= meff * scale <= r["meff_hi_12"]
        assert r["excess_lo_12"] <= (meff - Eh) * scale <= r["excess_hi_12"]

    for r in data["table3_4d_qcd_correlator"]:
        N, Nf = mp.mpf(r["N"]), mp.mpf(r["Nf"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m**2)
        assert r["kappa_lo_12"] <= kap * scale
        assert (24 / (N * kap)) * scale <= r["vs_cg0_ub_hi_12"]
        assert (2304 / (N**2 * kap**2)) * scale <= r["v_vs_var_chat_ub_hi_12"]
        assert r["c_G_lo_12"] <= (N * kap / 48) * scale
        assert r["c_C_lo_12"] <= (N * kap / 768) * scale
