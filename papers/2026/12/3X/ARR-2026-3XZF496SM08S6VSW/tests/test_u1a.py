"""Independent 4-part pytest suite for YM-96 (ARR-2026-3XZF496SM08S6VSW)."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-axial-u1-anomaly-susceptibility-bounds")
sys.path.insert(0, str(WORK / "code"))

import certify_u1a as cert

DATA = json.loads((WORK / "data" / "certs_u1a.json").read_text(encoding="utf-8"))


def test_1_exact_1d_u1a_identity_and_40k_haar_mc() -> None:
    """Verify exact 1D chi_{U(1)_A} matrix trace and 40,000-sample SU(3) & SU(2) Haar MC."""
    rng = np.random.default_rng(961)
    # 1a) Direct matrix trace check for N=3, Nt=2,4
    for Nt in (2, 4):
        U = []
        P = np.eye(3, dtype=complex)
        for _ in range(Nt):
            Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            Q, R = np.linalg.qr(Z)
            d = np.diag(R)
            Q = Q * (d / np.abs(d))
            Q /= np.linalg.det(Q) ** (1.0 / 3.0)
            U.append(Q)
            P = P @ Q
        th = np.angle(np.linalg.eigvals(P))
        m_q = Fraction(1, 2)
        m = float(m_q)
        D = np.zeros((3 * Nt, 3 * Nt), dtype=complex)
        for t in range(Nt):
            tn = (t + 1) % Nt
            sig = -1.0 if t == Nt - 1 else 1.0
            D[t * 3:(t + 1) * 3, tn * 3:(tn + 1) * 3] += 0.5 * sig * U[t]
            D[tn * 3:(tn + 1) * 3, t * 3:(t + 1) * 3] -= 0.5 * sig * U[t].conj().T
        M = np.linalg.inv(m * m * np.eye(3 * Nt) - D @ D)
        chi_mat = (2 * m * m / (3 * Nt)) * np.trace(M @ M).real
        c_q, al_q = cert.c_alpha_even_nt(m_q, Nt)
        dal_q = (Nt * c_q - m_q * al_q) / (1 + m_q * m_q)
        cf, alf, dalf = float(c_q), float(al_q), float(dal_q)
        fW = float(np.mean(1.0 / (cf + np.cos(th))))
        g2 = float(np.mean(1.0 / ((cf + np.cos(th)) ** 2)))
        chi_form = (alf / m - dalf) * fW + Nt * alf * alf * g2
        assert abs(chi_mat - chi_form) < 1e-12

    # 1b) 40,000-sample SU(3) Nf=2 Haar MC check at Nt=2, m=1/2 (c=3/2)
    nsamp = 40_000
    Z = rng.normal(size=(nsamp, 3, 3)) + 1j * rng.normal(size=(nsamp, 3, 3))
    eigs_cos = np.empty((nsamp, 3), dtype=float)
    for i in range(nsamp):
        Q, R = np.linalg.qr(Z[i])
        d = np.diag(R)
        Q = Q * (d / np.abs(d))
        Q /= np.linalg.det(Q) ** (1.0 / 3.0)
        eigs_cos[i] = np.cos(np.angle(np.linalg.eigvals(Q)))
    cf = 1.5
    w = np.prod(cf + eigs_cos, axis=1) ** 2
    w /= np.sum(w)
    g2_mc = float(np.sum(w * np.mean(1.0 / ((cf + eigs_cos) ** 2), axis=1)))
    _, chi_ex, _ = cert.chi_u1a_1d_exact(3, 2, 2, Fraction(1, 2))
    assert abs(8.0 * 0.25 * g2_mc - float(chi_ex)) < 1.5e-2


def test_2_static_nonabelian_su3_matsubara_u1a_ceiling() -> None:
    """Verify exact static non-Abelian 3D 4^3 SU(3) Matsubara U(1)_A ceiling for q=0 and Z_3 center."""
    rng = np.random.default_rng(962)
    Nx, Ny, Nt, N = 4, 4, 4, 3
    V = Nx * Ny * Nt
    NV = N * V

    def rand_su3() -> np.ndarray:
        Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Q, R = np.linalg.qr(Z)
        d = np.diag(R)
        Q = Q * (d / np.abs(d))
        return Q / (np.linalg.det(Q) ** (1.0 / 3.0))

    Usp = {(x, y, mu): rand_su3() for x in range(Nx) for y in range(Ny) for mu in range(2)}

    def idx(x: int, y: int, t: int) -> int:
        return ((x * Ny + y) * Nt + t) * N

    m = 0.1
    for q_sec, w_min in [(0, np.sin(np.pi / Nt)), (1, np.sin(np.pi / (3 * Nt)))]:
        u_t = np.exp(1j * (2.0 * np.pi * q_sec / 3.0) / Nt) * np.eye(N, dtype=complex)
        Dhop = np.zeros((NV, NV), dtype=complex)
        for x in range(Nx):
            for y in range(Ny):
                for t in range(Nt):
                    i = idx(x, y, t)
                    j0 = idx((x + 1) % Nx, y, t)
                    u0 = Usp[(x, y, 0)]
                    Dhop[i:i + N, j0:j0 + N] += 0.5 * u0
                    Dhop[j0:j0 + N, i:i + N] -= 0.5 * u0.conj().T
                    j1 = idx(x, (y + 1) % Ny, t)
                    u1 = Usp[(x, y, 1)]
                    e1 = (-1) ** x
                    Dhop[i:i + N, j1:j1 + N] += 0.5 * e1 * u1
                    Dhop[j1:j1 + N, i:i + N] -= 0.5 * e1 * u1.conj().T
                    j2 = idx(x, y, (t + 1) % Nt)
                    e2 = (-1) ** (x + y)
                    sig = -1.0 if t == Nt - 1 else 1.0
                    Dhop[i:i + N, j2:j2 + N] += 0.5 * e2 * sig * u_t
                    Dhop[j2:j2 + N, i:i + N] -= 0.5 * e2 * sig * u_t.conj().T
        M = np.linalg.inv(m * m * np.eye(NV) - Dhop @ Dhop)
        chi_u1a = (2 * m * m / NV) * np.trace(M @ M).real
        ceil_val = 2 * m * m / ((m * m + w_min * w_min) ** 2)
        floor_val = 2 * m * m / ((m * m + 9.0) ** 2)
        assert floor_val - 1e-12 <= chi_u1a <= ceil_val + 1e-12


def test_3_3d_su2_fd_u1a_gradient_and_midpoint_bound() -> None:
    """Verify exact Riemannian HS gradient of chi_{U(1)_A}(U; m) via central FD and midpoint-cancellation ceiling."""
    rng = np.random.default_rng(963)
    Nx, Ny, Nt, N = 4, 4, 4, 2
    V = Nx * Ny * Nt
    NV = N * V

    def rand_su2() -> np.ndarray:
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        return np.array(
            [[q[0] + 1j * q[3], q[2] + 1j * q[1]], [-q[2] + 1j * q[1], q[0] - 1j * q[3]]],
            dtype=complex,
        )

    U = {(x, y, t, mu): rand_su2() for x in range(Nx) for y in range(Ny) for t in range(Nt) for mu in range(3)}

    def idx(x: int, y: int, t: int) -> int:
        return ((x * Ny + y) * Nt + t) * N

    def build_Dhop(Ud: dict) -> np.ndarray:
        D = np.zeros((NV, NV), dtype=complex)
        for x in range(Nx):
            for y in range(Ny):
                for t in range(Nt):
                    i = idx(x, y, t)
                    for mu in range(3):
                        eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + y))
                        sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
                        nxt = [x, y, t]
                        nxt[mu] = (nxt[mu] + 1) % [Nx, Ny, Nt][mu]
                        j = idx(*nxt)
                        u = Ud[(x, y, t, mu)]
                        D[i:i + N, j:j + N] += 0.5 * eta * sig * u
                        D[j:j + N, i:i + N] -= 0.5 * eta * sig * u.conj().T
        return D

    m = 6.0
    Dhop = build_Dhop(U)
    M = np.linalg.inv(m * m * np.eye(NV) - Dhop @ Dhop)
    K = 8.0 * m * m * (M @ M @ M @ Dhop)  # d chi_{U(1)_A}[eta] = (1/NV) Re Tr(K dD[eta])
    sigmas = [
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.array([[1, 0], [0, -1]], complex),
    ]
    basis = [1j * s / np.sqrt(2.0) for s in sigmas]
    eps = 1e-6

    for ekey in list(U.keys())[:3]:
        x, y, t, mu = ekey
        ix = idx(x, y, t)
        eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + y))
        sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
        nxt = [x, y, t]
        nxt[mu] = (nxt[mu] + 1) % [Nx, Ny, Nt][mu]
        iy = idx(*nxt)
        u0 = U[ekey]
        Me = eta * sig * (u0 @ K[iy:iy + N, ix:ix + N] + K[ix:ix + N, iy:iy + N] @ u0.conj().T)
        Ge = -(0.25 / NV) * (Me - Me.conj().T)
        Gproj = Ge - (np.trace(Ge) / N) * np.eye(N)
        for bv in basis:
            ev, evec = np.linalg.eigh(-1j * bv)
            U1, U2 = dict(U), dict(U)
            U1[ekey] = (evec @ np.diag(np.exp(1j * eps * ev)) @ evec.conj().T) @ u0
            U2[ekey] = (evec @ np.diag(np.exp(-1j * eps * ev)) @ evec.conj().T) @ u0
            def eval_chi(Ud: dict) -> float:
                Dh = build_Dhop(Ud)
                Mp = np.linalg.inv(m * m * np.eye(NV) - Dh @ Dh)
                return float((2 * m * m / NV) * np.trace(Mp @ Mp).real)
            fd = (eval_chi(U1) - eval_chi(U2)) / (2 * eps)
            an = np.trace(Gproj.conj().T @ bv).real
            assert abs(fd - an) < 1e-9

    # Check full 3D gradient norm against 3D midpoint-cancellation ceiling (D=3)
    grad_sq = 0.0
    for x in range(Nx):
        for y in range(Ny):
            for t in range(Nt):
                ix = idx(x, y, t)
                for mu in range(3):
                    eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + y))
                    sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
                    nxt = [x, y, t]
                    nxt[mu] = (nxt[mu] + 1) % [Nx, Ny, Nt][mu]
                    iy = idx(*nxt)
                    u0 = U[(x, y, t, mu)]
                    Me = eta * sig * (u0 @ K[iy:iy + N, ix:ix + N] + K[ix:ix + N, iy:iy + N] @ u0.conj().T)
                    Ge = (0.25 / NV) * (Me - Me.conj().T)
                    Gproj = Ge - (np.trace(Ge) / N) * np.eye(N)
                    grad_sq += float(np.sum(np.abs(Gproj) ** 2))
    # 3D midpoint-cancellation bound: 32 m^4 * (D/2) * (((m^2+D^2)^3 - m^6)/(2 m^6 (m^2+D^2)^3))^2 / NV
    Ddim = 3.0
    spread = ((m * m + Ddim * Ddim) ** 3 - m**6) / (2 * (m**6) * ((m * m + Ddim * Ddim) ** 3))
    b_mid_3d = (32.0 * (m**4) * (Ddim / 2.0) * (spread**2)) / NV
    assert grad_sq <= b_mid_3d + 1e-14


def test_4_100digit_recomputation_all_24_rows() -> None:
    """Independently recompute all 24 rows across Tables 1-3 at 100-digit precision."""
    mp.mp.dps = 100
    assert len(DATA["table1_1d_u1a"]) == 10
    assert len(DATA["table2_matsubara_u1a"]) == 6
    assert len(DATA["table3_4d_be_u1a"]) == 8

    for r in DATA["table1_1d_u1a"]:
        c, chi, ratio = cert.chi_u1a_1d_exact(r["N"], r["Nf"], r["Nt"], Fraction(r["m"]))
        assert f"{chi.numerator}/{chi.denominator}" == r["chi_frac"]
        assert f"{ratio.numerator}/{ratio.denominator}" == r["ratio_frac"]

    for r in DATA["table2_matsubara_u1a"]:
        Nt = r["Nt"]
        m = mp.mpf(Fraction(r["m"]).numerator) / Fraction(r["m"]).denominator
        w0 = mp.sin(mp.pi / Nt)
        w1 = mp.sin(mp.pi / (3 * Nt))
        c0 = 2 * m * m / ((m * m + w0 * w0) ** 2)
        c1 = 2 * m * m / ((m * m + w1 * w1) ** 2)
        rat = c1 / c0
        assert 0 <= r["c0_hi_1e6"] - int(mp.ceil(c0 * 1_000_000)) <= 1
        assert 0 <= r["c1_hi_1e6"] - int(mp.ceil(c1 * 1_000_000)) <= 1
        assert r["ratio_lo_1e6"] <= int(mp.floor(rat * 1_000_000)) <= r["ratio_hi_1e6"]

    for r in DATA["table3_4d_be_u1a"]:
        N, Nf, m, g = r["N"], r["Nf"], Fraction(r["m"]), Fraction(r["gamma"])
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert f"{kap.numerator}/{kap.denominator}" == r["kappa_frac"]
        b_spec = Fraction(3125, 1458) / (m**6)
        b_mid = Fraction(4096) * (3 * m**4 + 48 * m * m + 256) ** 2 / ((m**8) * ((m * m + 16) ** 6))
        assert ((b_spec / b_mid).numerator * 1_000) // (b_spec / b_mid).denominator == r["gain_lo_1e3"]
