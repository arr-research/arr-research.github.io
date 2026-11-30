"""Four independent pytest cross-checks for YM-73 (ym-meson-screening-mass-bounds):
1. All-coupling Combes-Thomas exponential decay bound & exact spatial screening sum rule on random 4D SU(3).
2. Exact (1+1)D static-Polyakov Matsubara-twisted screening correlators vs. direct matrix inversion (Nt=4,6).
3. Exponentially distance-decaying 4D Combes-Thomas-Bakry-Emery gradient ceiling on an even 4^4 torus + 4D SU(3) FD.
4. Independent 100-digit mpmath + exact Fraction recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_meson_screening.json").read_text(encoding="utf-8"))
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


def phi_ct_float(d: int, m: float) -> float:
    if d == 0 or d * m <= 1.0:
        return 1.0 / m
    ea = (d * m + np.sqrt(d * d * (m * m + 1.0) - 1.0)) / (d + 1.0)
    sh = 0.5 * (ea - 1.0 / ea)
    return (ea ** (-d)) / (m - sh)


def test_1_4d_combes_thomas_and_sum_rule():
    """Verify exact Re(D_alpha) >= (m - sinh(alpha)) I, Combes-Thomas ceiling, and sum rule on 4D SU(3)."""
    rng = np.random.default_rng(7301)
    Nx, Ny, Nz, Nt, N = 2, 2, 6, 4, 3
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
    m = 0.85
    D = m * np.eye(V * N, dtype=complex)
    for i in range(V):
        c = coords(i)
        for mu in range(4):
            cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]
            j = idx(tuple(cp))
            sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
            e = eta(c, mu) * sig; u = U[(i, mu)]
            D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
            D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T

    # Check Re(W_alpha D W_alpha^{-1}) >= (m - sinh(alpha)) I
    alpha = 0.6 * np.arcsinh(m)
    w = np.repeat([np.exp(alpha * min(coords(i)[2], Nz - coords(i)[2])) for i in range(V)], N)
    Da = (w[:, None]) * D * (1.0 / w[None, :])
    lmin = np.linalg.eigvalsh(0.5 * (Da + Da.conj().T))[0]
    assert lmin >= m - np.sinh(alpha) - 1e-12

    G = np.linalg.inv(D)
    C = np.zeros(Nz)
    for i in range(V):
        zi = coords(i)[2]
        for j in range(V):
            zj = coords(j)[2]
            blk = G[i * N:(i + 1) * N, j * N:(j + 1) * N]
            C[(zj - zi) % Nz] += np.sum(np.abs(blk) ** 2).real / (N * V)

    # Exact spatial screening sum rule == zeta_1 == chi_ch / m
    z1 = np.trace(G.conj().T @ G).real / (N * V)
    ch = np.trace(G).real / (N * V)
    assert abs(np.sum(C) - z1) < 1e-12
    assert abs(ch / m - z1) < 1e-12
    for z in range(Nz):
        assert abs(C[z] - C[(Nz - z) % Nz]) < 1e-12
        d = min(z, Nz - z)
        assert 0 < C[z] <= phi_ct_float(d, m) ** 2 + 1e-14


def test_2_2d_matsubara_polyakov_exact():
    """Verify Table 2 exact (1+1)D static-Polyakov screening correlators against direct matrix inversion."""
    Nz = 80
    m = 0.2
    th_map = {"0": 0.0, "pi/3": np.pi / 3, "pi/2": np.pi / 2, "2pi/3": 2 * np.pi / 3, "pi": np.pi}
    for row in CERTS["table2_2d_matsubara_polyakov"]:
        Nt = row["Nt"]
        th = th_map[row["theta"]]
        D = m * np.eye(2 * Nt * Nz, dtype=complex)
        W = np.diag([np.exp(1j * th), np.exp(-1j * th)])

        def idx2(z, t):
            return (z % Nz) * Nt + (t % Nt)

        for z in range(Nz):
            for t in range(Nt):
                i = idx2(z, t)
                jz = idx2(z + 1, t)
                D[2 * i:2 * i + 2, 2 * jz:2 * jz + 2] += 0.5 * np.eye(2)
                D[2 * jz:2 * jz + 2, 2 * i:2 * i + 2] -= 0.5 * np.eye(2)
                jt = idx2(z, t + 1)
                ez = 1.0 if z % 2 == 0 else -1.0
                Ut = np.eye(2) if t < Nt - 1 else -W
                D[2 * i:2 * i + 2, 2 * jt:2 * jt + 2] += 0.5 * ez * Ut
                D[2 * jt:2 * jt + 2, 2 * i:2 * i + 2] -= 0.5 * ez * Ut.conj().T
        G = np.linalg.inv(D)
        C = np.zeros(Nz)
        for t in range(Nt):
            i = idx2(0, t)
            for z in range(Nz):
                for tp in range(Nt):
                    j = idx2(z, tp)
                    blk = G[2 * i:2 * i + 2, 2 * j:2 * j + 2]
                    C[z] += np.sum(np.abs(blk) ** 2).real / (2 * Nt)

        c0_cert = 0.5 * (row["C0_lo"] + row["C0_hi"]) / SCALE
        c2_cert = 0.5 * (row["C2_lo"] + row["C2_hi"]) / SCALE
        chi_cert = 0.5 * (row["chi_lo"] + row["chi_hi"]) / SCALE
        assert abs(C[0] - c0_cert) / c0_cert < 1e-6
        assert abs(C[2] - c2_cert) / c2_cert < 1e-6
        assert abs(np.sum(C) - chi_cert) / chi_cert < 1e-6


def test_3_4d_exp_decaying_gradient_ceiling():
    """Verify exponentially distance-decaying 4D gradient ceiling on 4^4 even torus + 4D SU(3) FD."""
    rng = np.random.default_rng(7303)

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

        def build_D(Ud):
            D = m * np.eye(V * N, dtype=complex)
            for i in range(V):
                c = coords(i)
                for mu in range(4):
                    cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]
                    j = idx(tuple(cp))
                    sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
                    e = eta(c, mu) * sig; u = Ud[(i, mu)]
                    D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                    D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
            return D

        D = build_D(U)
        G = np.linalg.inv(D)
        basis = su_basis(N)
        P_slices = [np.repeat([1.0 if coords(i)[2] == s else 0.0 for i in range(V)], N) for s in range(Nz)]

        for dz in range(Nz // 2 + 1):
            Tz = np.zeros((V * N, V * N), dtype=complex)
            for s in range(Nz):
                Tz += P_slices[(s + dz) % Nz][:, None] * G.conj().T * P_slices[s][None, :]
            M = 2.0 * (G @ Tz @ G)
            g2 = 0.0
            for i in range(V):
                c = coords(i)
                for mu in range(4):
                    cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                    sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
                    e = eta(c, mu) * sig; u = U[(i, mu)]
                    for T in basis:
                        val = -0.5 * e * (np.trace(M[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                          + np.trace(M[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                        g2 += val * val
                        if fd_check and i == 0 and mu == 2 and T is basis[0]:
                            h = 1e-6

                            def eval_c(u_new):
                                Dt = D.copy()
                                Dt[i * N:(i + 1) * N, j * N:(j + 1) * N] = 0.5 * e * u_new
                                Dt[j * N:(j + 1) * N, i * N:(i + 1) * N] = -0.5 * e * u_new.conj().T
                                Gt = np.linalg.inv(Dt)
                                return sum(
                                    np.sum(np.abs(P_slices[(s + dz) % Nz][:, None] * Gt * P_slices[s][None, :]) ** 2).real
                                    for s in range(Nz)
                                ) / (N * V)

                            up = u @ (np.eye(N) + h * (1j * T) - 0.5 * h * h * (T @ T))
                            um = u @ (np.eye(N) - h * (1j * T) - 0.5 * h * h * (T @ T))
                            assert abs((eval_c(up) - eval_c(um)) / (2 * h) - val) < 1e-8

            d = min(dz, Nz - dz)
            ceil = 2.0 * (phi_ct_float(d, m) ** 2) / (N * V * (m ** 4))
            assert g2 <= ceil

    check_lat(4, 4, 4, 4, 2, 1.5, fd_check=False)
    check_lat(2, 2, 6, 4, 3, 1.5, fd_check=True)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath precision."""
    mp.mp.dps = 100

    def phi_mp(d: int, m):
        if d == 0 or d * m <= 1:
            return mp.mpf(1), 1 / m
        ea = (d * m + mp.sqrt(d * d * (m * m + 1) - 1)) / (d + 1)
        sh = (ea - 1 / ea) / 2
        return ea, (ea ** (-d)) / (m - sh)

    assert CERTS["universal_floors"]["m1_lo"] <= 2 * mp.asinh(1) * SCALE <= CERTS["universal_floors"]["m1_hi"]
    assert CERTS["universal_floors"]["mhalf_lo"] <= 2 * mp.asinh(mp.mpf("0.5")) * SCALE <= CERTS["universal_floors"]["mhalf_hi"]

    for r in CERTS["table1_combes_thomas_envelope"]:
        d = r["d"]
        ea1, p1 = phi_mp(d, mp.mpf(1))
        _, ph = phi_mp(d, mp.mpf("0.5"))
        assert r["ea1_lo"] <= ea1 * SCALE <= r["ea1_hi"]
        assert r["phi1_sq_lo"] <= (p1 * p1) * SCALE <= r["phi1_sq_hi"]
        assert r["phih_sq_lo"] <= (ph * ph) * SCALE <= r["phih_sq_hi"]

    th_map = {"0": mp.mpf(0), "pi/3": mp.pi / 3, "pi/2": mp.pi / 2, "2pi/3": 2 * mp.pi / 3, "pi": mp.pi}
    m = mp.mpf(1) / 5
    for r in CERTS["table2_2d_matsubara_polyakov"]:
        Nt = r["Nt"]
        th = th_map[r["theta"]]
        M_scr = 2 * mp.asinh(mp.sqrt(m**2 + mp.sin((mp.pi - th) / Nt) ** 2))
        C0 = C2 = chi = mp.mpf(0)
        for sgn in [+1, -1]:
            for k in range(Nt):
                om = mp.sin(((2 * k + 1) * mp.pi + sgn * th) / Nt)
                Mk2 = m**2 + om**2
                muk = mp.asinh(mp.sqrt(Mk2))
                C0 += 1 / (1 + Mk2)
                C2 += mp.exp(-4 * muk) / (1 + Mk2)
                chi += 1 / mp.sqrt(Mk2 * (1 + Mk2))
        C0 /= (2 * Nt); C2 /= (2 * Nt); chi /= (2 * Nt)
        assert r["M_lo"] <= M_scr * SCALE <= r["M_hi"]
        assert r["C0_lo"] <= C0 * SCALE <= r["C0_hi"]
        assert r["C2_lo"] <= C2 * SCALE <= r["C2_hi"]
        assert r["chi_lo"] <= chi * SCALE <= r["chi_hi"]

    for r in CERTS["table3_4d_qcd_exp_bakry_emery"]:
        N, m_i, d = r["N"], r["m"], r["d"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m_i + 1, m_i * m_i)
        assert r["kappa_lo"] <= kap_q * SCALE < r["kappa_lo"] + 1
        kap = mp.mpf(kap_q.numerator) / mp.mpf(kap_q.denominator)
        _, p = phi_mp(d, mp.mpf(m_i))
        v = 2 * p * p / (N * (m_i**4) * kap)
        c = N * (m_i**4) * kap / (4 * p * p)
        g = (1 / mp.mpf(m_i**2)) / (p * p)
        assert v * SCALE <= r["v_hi"]
        assert r["c_lo"] <= c * SCALE
        assert r["gain_lo"] <= g * SCALE
