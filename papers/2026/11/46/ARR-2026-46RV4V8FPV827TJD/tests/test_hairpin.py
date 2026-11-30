"""Independent 4-test cross-check suite for YM-64 (ARR-2026-46RV4V8FPV827TJD):
1. All-coupling staggered identities (McKean-Singer zero-sum rule sum_t q(t) = 0,
   reality of q(t) and s(t), connected C_pi(0) lower bound) on random 4x4 SU(3) lattices.
2. Exact 1D SU(2) Table 1 cross-check via 64-point Gauss-Legendre Weyl quadrature.
3. Pointwise gradient bound ||grad q(0)||_HS^2, ||grad s(0)||_HS^2 <= N/(2 V_s m^4)
   by central finite differences on a random 4x4 SU(3) lattice.
4. Independent 100-digit recomputation of all 22 JSON benchmark rows.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "certs_hairpin.json"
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
    return basis


def build_staggered_2d(U_x: np.ndarray, U_t: np.ndarray, m: float) -> tuple[np.ndarray, np.ndarray]:
    ns, nt, n, _ = U_x.shape
    v = ns * nt
    D = m * np.eye(n * v, dtype=complex)
    eps_vec = np.zeros(n * v, dtype=float)
    for x in range(ns):
        for t in range(nt):
            idx = x * nt + t
            eps_vec[idx * n:(idx + 1) * n] = (-1) ** (x + t)
            # x-hop (eta_1 = 1)
            xp = (x + 1) % ns
            idx_xp = xp * nt + t
            D[idx * n:(idx + 1) * n, idx_xp * n:(idx_xp + 1) * n] += 0.5 * U_x[x, t]
            D[idx_xp * n:(idx_xp + 1) * n, idx * n:(idx + 1) * n] -= 0.5 * U_x[x, t].conj().T
            # t-hop (eta_2 = (-1)^x)
            eta_t = (-1) ** x
            tp = (t + 1) % nt
            idx_tp = x * nt + tp
            D[idx * n:(idx + 1) * n, idx_tp * n:(idx_tp + 1) * n] += 0.5 * eta_t * U_t[x, t]
            D[idx_tp * n:(idx_tp + 1) * n, idx * n:(idx + 1) * n] -= 0.5 * eta_t * U_t[x, t].conj().T
    return D, eps_vec


def test_1_all_coupling_zero_sum_and_cpi_lb() -> None:
    """Verify McKean-Singer zero-sum rule sum_t q(t) = 0, reality of q(t) & s(t),
    non-vanishing individual q(t), and C_pi(0) >= N m^2 / (m^2 + d^2)^2."""
    rng = np.random.default_rng(6401)
    ns, nt, n = 4, 4, 3
    m = 1.5
    U_x = np.empty((ns, nt, n, n), dtype=complex)
    U_t = np.empty((ns, nt, n, n), dtype=complex)
    for x in range(ns):
        for t in range(nt):
            U_x[x, t] = random_sun(rng, n)
            U_t[x, t] = random_sun(rng, n)
    D, eps_vec = build_staggered_2d(U_x, U_t, m)
    G = np.linalg.inv(D)
    qs = []
    ss = []
    for t in range(nt):
        idx_list = []
        for x in range(ns):
            base = (x * nt + t) * n
            idx_list.extend(range(base, base + n))
        G_tt = G[np.ix_(idx_list, idx_list)]
        eps_t = eps_vec[idx_list]
        s_t = np.trace(G_tt) / ns
        q_t = np.sum(eps_t * np.diag(G_tt)) / ns
        assert abs(s_t.imag) < 1e-12 and s_t.real > 0.0 and s_t.real <= n / m + 1e-12
        assert abs(q_t.imag) < 1e-12 and abs(q_t.real) <= n / m + 1e-12
        ss.append(s_t.real)
        qs.append(q_t.real)
        if t == 0:
            cpi0 = float(np.sum(np.abs(G_tt) ** 2)) / ns
            # In d=2, ||K_0||_op <= 2 -> C_pi(0) >= N m^2 / (m^2 + 4)^2
            assert cpi0 >= n * (m ** 2) / ((m ** 2 + 4.0) ** 2) - 1e-12
    assert abs(sum(qs)) < 1e-12
    assert max(abs(val) for val in qs) > 1e-5


def test_2_1d_su2_hairpin_weyl_quadrature() -> None:
    """Cross-check Table 1 1D SU(2) D_sc, chi_pi, and ratio via 64-point Gauss-Legendre."""
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    nodes, weights = np.polynomial.legendre.leggauss(64)
    phi = 0.5 * np.pi * (nodes + 1.0)
    w_haar = 0.5 * np.pi * weights * (2.0 / np.pi) * (np.sin(phi) ** 2)

    for row in data["table1_1d_su2_hairpin"]:
        nt = row["N_tau"]
        m = row["m_num"] / row["m_den"]
        th = np.arcsinh(m)
        cm = np.cosh(nt * th)
        am = 2.0 * np.sinh(nt * th) / np.sqrt(1.0 + m * m)
        det = (cm - np.cos(phi)) ** 2
        s_phi = am / (cm - np.cos(phi))
        z = float(np.sum(w_haar * det))
        es = float(np.sum(w_haar * det * s_phi) / z)
        es2 = float(np.sum(w_haar * det * (s_phi ** 2)) / z)
        d_sc = es2 - es * es
        chi_pi = es / m
        ratio = (nt * d_sc) / chi_pi
        assert abs(d_sc - row["D_sc_lo_12"] / SCALE) < 1e-11
        assert abs(chi_pi - row["chi_pi_lo_12"] / SCALE) < 1e-11
        assert abs(ratio - row["ratio_lo_12"] / SCALE) < 1e-11


def test_3_gradient_bound_q0_s0_fd() -> None:
    """Verify ||grad q(0)||_HS^2 <= N/(2 V_s m^4) and ||grad s(0)||_HS^2 <= N/(2 V_s m^4)
    by central finite differences on a 4x4 SU(3) lattice."""
    rng = np.random.default_rng(6403)
    ns, nt, n = 4, 4, 3
    m = 2.0
    eps = 1e-7
    basis = random_su_algebra_basis(n)

    U_x = np.empty((ns, nt, n, n), dtype=complex)
    U_t = np.empty((ns, nt, n, n), dtype=complex)
    for x in range(ns):
        for t in range(nt):
            U_x[x, t] = random_sun(rng, n)
            U_t[x, t] = random_sun(rng, n)

    idx0 = []
    for x in range(ns):
        base = (x * nt + 0) * n
        idx0.extend(range(base, base + n))

    def eval_s0_q0() -> tuple[float, float]:
        D, eps_vec = build_staggered_2d(U_x, U_t, m)
        G = np.linalg.inv(D)
        G00 = G[np.ix_(idx0, idx0)]
        s0 = float(np.real(np.trace(G00)) / ns)
        q0 = float(np.real(np.sum(eps_vec[idx0] * np.diag(G00))) / ns)
        return s0, q0

    g2_s = 0.0
    g2_q = 0.0
    for arr in (U_x, U_t):
        for x in range(ns):
            for t in range(nt):
                orig = arr[x, t].copy()
                for T in basis:
                    e_p = np.eye(n) + eps * T + 0.5 * (eps ** 2) * (T @ T)
                    e_m = np.eye(n) - eps * T + 0.5 * (eps ** 2) * (T @ T)
                    arr[x, t] = orig @ e_p
                    sp, qp = eval_s0_q0()
                    arr[x, t] = orig @ e_m
                    sm, qm = eval_s0_q0()
                    arr[x, t] = orig
                    g2_s += ((sp - sm) / (2.0 * eps)) ** 2
                    g2_q += ((qp - qm) / (2.0 * eps)) ** 2
    cap = n / (2.0 * ns * (m ** 4))
    assert g2_s <= cap + 1e-7
    assert g2_q <= cap + 1e-7


def test_4_recompute_all_22_json_rows_100dps() -> None:
    """Independently recompute all 22 certified rows at 100-digit precision."""
    mp.mp.dps = 100
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    assert data["total_rows"] == 22
    tol = mp.mpf("1e-70")

    for row in data["table1_1d_su2_hairpin"]:
        nt = row["N_tau"]
        m = mp.mpf(row["m_num"]) / mp.mpf(row["m_den"])
        th = mp.asinh(m)
        cm = mp.cosh(nt * th)
        am = 2 * mp.sinh(nt * th) / mp.sqrt(1 + m * m)
        denom = 4 * cm * cm + 1
        d_sc = 4 * am * am / (denom * denom)
        chi_pi = 4 * am * cm / (m * denom)
        ratio = nt * m * am / (cm * denom)
        assert mp.mpf(row["D_sc_lo_12"]) / SCALE - tol <= d_sc <= mp.mpf(row["D_sc_hi_12"]) / SCALE + tol
        assert mp.mpf(row["chi_pi_lo_12"]) / SCALE - tol <= chi_pi <= mp.mpf(row["chi_pi_hi_12"]) / SCALE + tol
        assert mp.mpf(row["ratio_lo_12"]) / SCALE - tol <= ratio <= mp.mpf(row["ratio_hi_12"]) / SCALE + tol

    for row in data["table2_4d_cpi_lb"]:
        N = mp.mpf(row["N"])
        m = mp.mpf(row["m_num"]) / mp.mpf(row["m_den"])
        cpi_lb = N * m * m / ((m * m + 16) ** 2)
        tr_cap = N / m
        assert mp.mpf(row["cpi0_lb_lo_12"]) / SCALE <= cpi_lb + tol
        assert tr_cap <= mp.mpf(row["tr_cap_hi_12"]) / SCALE + tol

    for row in data["table3_4d_qcd_ozi_hairpin"]:
        N = mp.mpf(row["N"])
        Nf = mp.mpf(row["Nf"])
        g = mp.mpf(row["gamma_num"]) / mp.mpf(row["gamma_den"])
        m = mp.mpf(row["m_num"]) / mp.mpf(row["m_den"])
        kap = N * (mp.mpf(1) / 2 - 24 * g) - Nf * (m + 1) / (2 * m * m)
        d_ub = N / (2 * (m ** 4) * kap)
        ozi_ub = Nf * ((m * m + 16) ** 2) / (2 * (m ** 6) * kap)
        c_H = (m ** 4) * kap / N
        assert mp.mpf(row["kappa_lo_12"]) / SCALE <= kap + tol
        assert d_ub <= mp.mpf(row["d_ub_hi_12"]) / SCALE + tol
        assert ozi_ub <= mp.mpf(row["ozi_ub_hi_12"]) / SCALE + tol
        assert mp.mpf(row["c_H_lo_12"]) / SCALE <= c_H + tol
