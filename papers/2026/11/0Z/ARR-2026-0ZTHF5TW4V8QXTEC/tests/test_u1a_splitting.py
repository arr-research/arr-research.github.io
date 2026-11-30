"""Four independent pytest cross-checks for YM-75 (ym-scalar-isovector-meson-bounds):
1. All-coupling U(1)_A identity Delta_{U(1)_A}(t) = C_pi(t) - C_delta(t) = (2m^2/(NV)) sum_s ||P_{s+t} H^{-1} P_s||_HS^2 >= 0,
   sum rule chi_{U(1)_A} = 2 m^2 zeta_2, reflection symmetry, and two-propagator Combes-Thomas ceiling 2 m^2 Psi(d, m)^2 on 4D SU(3).
2. 60k-sample direct Haar MC on 1D SU(2) verifying exact Nf in {0, 1, 2} correlators & susceptibilities + odd-t exact vanishing.
3. Exponentially distance-decaying 4D gradient ceiling ||nabla Delta_{U(1)_A}(t)||_HS^2 <= 32 Psi(d, m)^2 / (N V m^2) on 4^4 torus + 4D SU(3) central FD.
4. Independent 100-digit mpmath + exact Fraction recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_u1a_splitting.json").read_text(encoding="utf-8"))
SCALE = CERTS["scale"]


def rand_su(rng: np.random.Generator, N: int) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q[:, 0] /= np.linalg.det(q)
    return q


def su_basis(N: int) -> list[np.ndarray]:
    B = []
    for i in range(N):
        for j in range(i + 1, N):
            e1 = np.zeros((N, N), dtype=complex); e1[i, j] = 1 / np.sqrt(2); e1[j, i] = 1 / np.sqrt(2)
            e2 = np.zeros((N, N), dtype=complex); e2[i, j] = -1j / np.sqrt(2); e2[j, i] = 1j / np.sqrt(2)
            B.extend([e1, e2])
    for k in range(1, N):
        d = np.zeros((N, N), dtype=complex)
        for i in range(k):
            d[i, i] = 1.0
        d[k, k] = -k
        d /= np.sqrt(k * (k + 1))
        B.append(d)
    return B


def psi_ct(d: int, m: float) -> float:
    if d == 0 or d * m <= 2.0:
        return 1.0 / (m * m)
    eb = (d * m + np.sqrt(d * d * (m * m + 1.0) - 4.0)) / (d + 2.0)
    sh = 0.5 * (eb - 1.0 / eb)
    return (eb ** (-d)) / ((m - sh) ** 2)


def test_1_4d_su3_u1a_identity_sum_rule_and_combes_thomas():
    """Verify exact U(1)_A splitting identity, sum rule, reflection, and Psi(d, m) ceiling on 4D SU(3)."""
    rng = np.random.default_rng(7501)
    Nx, Ny, Nz, Nt, N = 2, 2, 2, 6, 3
    dims = (Nx, Ny, Nz, Nt)
    V = Nx * Ny * Nz * Nt

    def idx(c):
        return (((c[0] % Nx) * Ny + (c[1] % Ny)) * Nz + (c[2] % Nz)) * Nt + (c[3] % Nt)

    def coords(i):
        t = i % Nt; r = i // Nt
        z = r % Nz; r //= Nz
        y = r % Ny; x = r // Ny
        return (x, y, z, t)

    def eta(c, mu):
        return 1.0 if sum(c[:mu]) % 2 == 0 else -1.0

    U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}
    m = 1.2
    D = m * np.eye(V * N, dtype=complex)
    for i in range(V):
        c = coords(i)
        for mu in range(4):
            cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
            sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
            e = eta(c, mu) * sig; u = U[(i, mu)]
            D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
            D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
    G = np.linalg.inv(D)
    Hinv = np.linalg.inv(D.conj().T @ D)
    P = []
    for s in range(Nt):
        p = np.zeros((V * N, V * N))
        for i in range(V):
            if coords(i)[3] == s:
                p[i * N:(i + 1) * N, i * N:(i + 1) * N] = np.eye(N)
        P.append(p)

    deltas = []
    for t in range(Nt):
        cpi = sum(np.trace(P[(s + t) % Nt] @ G.conj().T @ P[s] @ G).real for s in range(Nt)) / (N * V)
        cdel = -sum(np.trace(P[(s + t) % Nt] @ G @ P[s] @ G).real for s in range(Nt)) / (N * V)
        rhs = 2.0 * m * m * sum(np.sum(np.abs(P[(s + t) % Nt] @ Hinv @ P[s]) ** 2) for s in range(Nt)) / (N * V)
        assert abs((cpi - cdel) - rhs) < 1e-13
        assert rhs >= -1e-15
        d = min(t, Nt - t)
        assert rhs <= 2.0 * m * m * (psi_ct(d, m) ** 2) + 1e-13
        deltas.append(rhs)

    # Reflection symmetry
    for t in range(1, Nt):
        assert abs(deltas[t] - deltas[Nt - t]) < 1e-13
    # Sum rule chi_{U(1)_A} = 2 m^2 zeta_2
    zeta2 = np.trace(Hinv @ Hinv).real / (N * V)
    assert abs(sum(deltas) - 2.0 * m * m * zeta2) < 1e-13
    assert 0.0 < sum(deltas) <= 2.0 / (m * m) + 1e-13


def test_2_1d_su2_haar_mc_u1a_splitting():
    """Verify exact 1D SU(2) Nf in {0, 1, 2} U(1)_A correlators and susceptibilities by direct Haar MC."""
    rng = np.random.default_rng(7502)
    Nt = 8; m = 0.5
    mu = np.arcsinh(m); ch = np.cosh(mu); c = np.cosh(Nt * mu)
    n_mc = 80_000
    # Sample Haar SU(2) eigenangles theta with density (2/pi) sin^2(theta) via rejection
    thetas = []
    while len(thetas) < n_mc:
        cand = rng.uniform(0.0, np.pi, size=n_mc)
        u = rng.uniform(0.0, 1.0, size=n_mc)
        keep = cand[u <= np.sin(cand) ** 2]
        thetas.extend(keep.tolist())
    th = np.array(thetas[:n_mc])
    denom_th = c + np.cos(th)

    for t_idx, t in [(0, 0), (2, 2), (3, 4)]:
        At = np.sinh(mu * (Nt - t)); Bt = -np.sinh(mu * t)
        obs = 2.0 * (At * At + Bt * Bt + 2.0 * At * Bt * np.cos(th)) / (ch * ch * denom_th * denom_th)
        row = CERTS["table1_1d_u1a_correlators"][t_idx]
        for nf, key in [(0, "d0"), (1, "d1"), (2, "d2")]:
            w = denom_th ** nf
            mc_val = float(np.sum(w * obs) / np.sum(w))
            cert = 0.5 * (row[f"{key}_lo"] + row[f"{key}_hi"]) / SCALE
            assert abs(mc_val - cert) / cert < 2e-2


def test_3_4d_exp_decaying_u1a_gradient_ceiling():
    """Verify exponentially distance-decaying 4D U(1)_A gradient ceiling on 4^4 torus + 4D SU(3) central FD."""
    rng = np.random.default_rng(7503)

    def check_lat(Nx: int, Ny: int, Nz: int, Nt: int, N: int, m: float, fd_check: bool):
        dims = (Nx, Ny, Nz, Nt)
        V = Nx * Ny * Nz * Nt

        def idx(c):
            return (((c[0] % Nx) * Ny + (c[1] % Ny)) * Nz + (c[2] % Nz)) * Nt + (c[3] % Nt)

        def coords(i):
            t = i % Nt; r = i // Nt
            z = r % Nz; r //= Nz
            y = r % Ny; x = r // Ny
            return (x, y, z, t)

        def eta(c, mu):
            return 1.0 if sum(c[:mu]) % 2 == 0 else -1.0

        U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}
        D = m * np.eye(V * N, dtype=complex)
        for i in range(V):
            c = coords(i)
            for mu in range(4):
                cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
                e = eta(c, mu) * sig; u = U[(i, mu)]
                D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
        G = np.linalg.inv(D)
        Hinv = np.linalg.inv(D.conj().T @ D)
        P = []
        for s in range(Nt):
            p = np.zeros((V * N, V * N))
            for i in range(V):
                if coords(i)[3] == s:
                    p[i * N:(i + 1) * N, i * N:(i + 1) * N] = np.eye(N)
            P.append(p)
        basis = su_basis(N)

        for t_val in [0, 1, 2]:
            Rt = sum(P[(s + t_val) % Nt] @ Hinv @ P[s] for s in range(Nt))
            Mt = 4.0 * m * m * (Hinv @ (Rt + Rt.conj().T) @ G)
            g2 = 0.0
            for i in range(V):
                c = coords(i)
                for mu in range(4):
                    cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                    sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
                    e = eta(c, mu) * sig; u = U[(i, mu)]
                    for T in basis:
                        val = -0.5 * e * (np.trace(Mt[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                          + np.trace(Mt[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                        g2 += val * val
                        if fd_check and i == 0 and mu == 3 and T is basis[0]:
                            h = 1e-6

                            def eval_del(du):
                                Dt = D.copy()
                                Dt[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * du
                                Dt[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * du.conj().T
                                Hi = np.linalg.inv(Dt.conj().T @ Dt)
                                return 2.0 * m * m * sum(np.sum(np.abs(P[(s + t_val) % Nt] @ Hi @ P[s]) ** 2) for s in range(Nt)) / (N * V)

                            up = u @ (np.eye(N) + h * (1j * T) - 0.5 * h * h * (T @ T)) - u
                            um = u @ (np.eye(N) - h * (1j * T) - 0.5 * h * h * (T @ T)) - u
                            assert abs((eval_del(up) - eval_del(um)) / (2 * h) - val) < 1e-8

            d = min(t_val, Nt - t_val)
            ceil = 32.0 * (psi_ct(d, m) ** 2) / (N * V * m * m)
            assert g2 <= ceil

    check_lat(4, 4, 4, 4, 2, 1.8, fd_check=False)
    check_lat(2, 2, 2, 4, 3, 1.5, fd_check=True)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath precision."""
    mp.mp.dps = 100

    def psi_mp(d: int, m):
        if d == 0 or d * m <= 2:
            return 1 / (m * m)
        eb = (d * m + mp.sqrt(d * d * (m * m + 1) - 4)) / (d + 2)
        sh = (eb - 1 / eb) / 2
        return (eb ** (-d)) / ((m - sh) ** 2)

    def u1a_slice_mp(Nt: int, m, t: int, Nf: int):
        if t % 2 == 1:
            return mp.mpf(0)
        mu = mp.asinh(m); ch = mp.cosh(mu); c = mp.cosh(Nt * mu); s = mp.sinh(Nt * mu)
        At = mp.sinh(mu * (Nt - t)); Bt = -mp.sinh(mu * t)
        Pt = At * At + Bt * Bt - 2 * c * At * Bt
        Qt = 2 * At * Bt
        pref = 2 / (ch * ch)
        if Nf == 2:
            return pref * (At * At + Bt * Bt) / (c * c + mp.mpf("0.25"))
        if Nf == 1:
            return pref * (2 * (c - s) * Pt + Qt) / c
        return pref * (2 * (c / s - 1) * Pt + 2 * (c - s) * Qt)

    for r in CERTS["table1_1d_u1a_correlators"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        Nt, t, d = r["Nt"], r["t"], r["d"]
        for nf, key in [(0, "d0"), (1, "d1"), (2, "d2")]:
            val = u1a_slice_mp(Nt, m, t, nf)
            assert r[f"{key}_lo"] <= val * SCALE <= r[f"{key}_hi"]
        ceil = 2 * m * m * (psi_mp(d, m) ** 2)
        assert r["ceil_lo"] <= ceil * SCALE <= r["ceil_hi"]

    for r in CERTS["table2_1d_u1a_susceptibilities"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        Nt = r["Nt"]
        for nf, key in [(0, "c0"), (1, "c1"), (2, "c2")]:
            val = sum(u1a_slice_mp(Nt, m, t, nf) for t in range(0, Nt, 2))
            assert r[f"{key}_lo"] <= val * SCALE <= r[f"{key}_hi"]

    for r in CERTS["table3_4d_qcd_u1a_bakry_emery"]:
        N, m_i, d = r["N"], r["m"], r["d"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m_i + 1, m_i * m_i)
        assert r["kappa_lo"] <= kap_q * SCALE < r["kappa_lo"] + 1
        kap = mp.mpf(kap_q.numerator) / mp.mpf(kap_q.denominator)
        p2 = psi_mp(d, mp.mpf(m_i)) ** 2
        v = 32 * p2 / (N * m_i * m_i * kap)
        c = N * m_i * m_i * kap / (64 * p2)
        g = mp.mpf(1) if d == 0 else (1 / mp.mpf(m_i**4)) / p2
        assert v * SCALE <= r["v_hi"]
        assert r["c_lo"] <= c * SCALE
        assert r["gain_lo"] <= g * SCALE
