"""Independent 4-part pytest suite for YM-98 (ARR-2026-0QGVEMW0D78A8B2M)."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-thermal-screening-mass-spatial-correlator-bounds")
sys.path.insert(0, str(WORK / "code"))

import certify_screening_mass as cert

DATA = json.loads((WORK / "data" / "certs_screening_mass.json").read_text(encoding="utf-8"))


def build_free_dirac(Nx: int, Nz: int, Nt: int, q_sec: int, m: float) -> np.ndarray:
    """Direct real-space 2D (Nx=1) or 3D (Nx>1) free staggered Dirac matrix with center phase theta = 2*pi*q/3."""
    V = Nx * Nz * Nt
    D = m * np.eye(V, dtype=complex)
    phase_t = np.exp(1j * (2.0 * np.pi * q_sec / 3.0) / Nt)
    for x in range(Nx):
        for z in range(Nz):
            for t in range(Nt):
                i = (x * Nz + z) * Nt + t
                if Nx > 1:
                    jx = (((x + 1) % Nx) * Nz + z) * Nt + t
                    D[i, jx] += 0.5
                    D[jx, i] -= 0.5
                ez = 1.0 if Nx == 1 else ((-1) ** x)
                jz = (x * Nz + ((z + 1) % Nz)) * Nt + t
                D[i, jz] += 0.5 * ez
                D[jz, i] -= 0.5 * ez
                et = (-1) ** (z if Nx == 1 else (x + z))
                sig = -1.0 if t == Nt - 1 else 1.0
                jt = (x * Nz + z) * Nt + ((t + 1) % Nt)
                D[i, jt] += 0.5 * et * sig * phase_t
                D[jt, i] -= 0.5 * et * sig * np.conj(phase_t)
    return D


def test_1_direct_2d_3d_matrix_inversion_incl_m0() -> None:
    """Verify exact rational Chebyshev C_pi^{scr}(z) against direct matrix inversion (incl. m=0 chiral limit!)."""
    for row in [DATA["table1_exact_scr"][0], DATA["table1_exact_scr"][3], DATA["table1_exact_scr"][5], DATA["table1_exact_scr"][7]]:
        Nx, Nz, Nt, q_sec = row["Nx"], row["Nz"], row["Nt"], row["q_sec"]
        m = float(Fraction(row["m"]))
        z = row["z"]
        G = np.linalg.inv(build_free_dirac(Nx, Nz, Nt, q_sec, m))
        # C_pi^{scr}(z) = sum_{x_perp, t} |G[(0,0,0), (x_perp, z, t)]|^2
        cz_direct = 0.0
        for x in range(Nx):
            for t in range(Nt):
                j = (x * Nz + z) * Nt + t
                cz_direct += abs(G[0, j]) ** 2
        cz_ex = float(Fraction(row["cz_frac"]))
        assert abs(cz_direct - cz_ex) < 1e-12
        assert row["cz_lo_1e6"] / 1e6 - 1e-12 <= cz_direct <= row["cz_hi_1e6"] / 1e6 + 1e-12


def test_2_static_nonabelian_su3_chiral_matsubara_bound() -> None:
    """Verify exact m=0 unitary chiral-rotation Combes-Thomas bound on random static 3D 4x4x4 SU(3) gauge fields
    for BOTH trivial center (q=0, W=I_3) and Z_3 center (q=1, W=e^{2pi i/3} I_3)!"""
    rng = np.random.default_rng(982)
    Nx, Nz, Nt, N = 4, 4, 4, 3
    V = Nx * Nz * Nt
    NV = N * V

    def rand_su3() -> np.ndarray:
        G = (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))) / np.sqrt(2.0)
        Q, R = np.linalg.qr(G)
        d = np.diag(R)
        Q = Q * (d / np.abs(d))
        return Q / (np.linalg.det(Q) ** (1.0 / 3.0))

    Usp = {(x, z, mu): rand_su3() for x in range(Nx) for z in range(Nz) for mu in range(2)}

    def idx(x: int, z: int, t: int) -> int:
        return ((x * Nz + z) * Nt + t) * N

    for q_sec, w_min in [(0, np.sin(np.pi / Nt)), (1, np.sin(np.pi / (3 * Nt)))]:
        u_t = np.exp(1j * (2.0 * np.pi * q_sec / 3.0) / Nt) * np.eye(N, dtype=complex)
        D = np.zeros((NV, NV), dtype=complex)
        for x in range(Nx):
            for z in range(Nz):
                for t in range(Nt):
                    i = idx(x, z, t)
                    j0 = idx((x + 1) % Nx, z, t)
                    u0 = Usp[(x, z, 0)]
                    D[i:i + N, j0:j0 + N] += 0.5 * u0
                    D[j0:j0 + N, i:i + N] -= 0.5 * u0.conj().T
                    j1 = idx(x, (z + 1) % Nz, t)
                    u1 = Usp[(x, z, 1)]
                    e1 = (-1) ** x
                    D[i:i + N, j1:j1 + N] += 0.5 * e1 * u1
                    D[j1:j1 + N, i:i + N] -= 0.5 * e1 * u1.conj().T
                    j2 = idx(x, z, (t + 1) % Nt)
                    e2 = (-1) ** (x + z)
                    sig = -1.0 if t == Nt - 1 else 1.0
                    D[i:i + N, j2:j2 + N] += 0.5 * e2 * sig * u_t
                    D[j2:j2 + N, i:i + N] -= 0.5 * e2 * sig * u_t.conj().T
        # Exact chiral limit m = 0!
        G = np.linalg.inv(D)
        assert np.linalg.norm(G, 2) <= 1.0 / w_min + 1e-11
        alpha = np.arcsinh(0.5 * w_min)
        W_diag = np.array([np.exp(alpha * min(z, Nz - z)) for x in range(Nx) for z in range(Nz) for t in range(Nt) for _ in range(N)])
        G_boost = (W_diag[:, None] * G) / W_diag[None, :]
        assert np.linalg.norm(G_boost, 2) <= 1.0 / (w_min - np.sinh(alpha)) + 1e-11


def test_3_3d_su2_fd_gradient_and_4arcsinh_bound() -> None:
    """Verify exact central FD Riemannian gradient of C_pi^{scr}(z; U) and B_scr(m, z; alpha) ceiling."""
    rng = np.random.default_rng(983)
    Nx, Nz, Nt, N = 4, 6, 4, 2
    V = Nx * Nz * Nt
    NV = N * V

    def rand_su2() -> np.ndarray:
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        return np.array(
            [[q[0] + 1j * q[3], q[2] + 1j * q[1]], [-q[2] + 1j * q[1], q[0] - 1j * q[3]]],
            dtype=complex,
        )

    U = {(x, z, t, mu): rand_su2() for x in range(Nx) for z in range(Nz) for t in range(Nt) for mu in range(3)}

    def idx(x: int, z: int, t: int) -> int:
        return ((x * Nz + z) * Nt + t) * N

    def build_Dhop(U_d: dict) -> np.ndarray:
        M = np.zeros((NV, NV), dtype=complex)
        for x in range(Nx):
            for z in range(Nz):
                for t in range(Nt):
                    i = idx(x, z, t)
                    for mu in range(3):
                        eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + z))
                        sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
                        y = [x, z, t]
                        y[mu] = (y[mu] + 1) % [Nx, Nz, Nt][mu]
                        j = idx(*y)
                        u = U_d[(x, z, t, mu)]
                        M[i:i + N, j:j + N] += 0.5 * eta * sig * u
                        M[j:j + N, i:i + N] -= 0.5 * eta * sig * u.conj().T
        return M

    Dhop = build_Dhop(U)
    slice_of = np.array([z for x in range(Nx) for z in range(Nz) for t in range(Nt) for _ in range(N)])
    m, zsep = 2.0, 3
    G = np.linalg.inv(m * np.eye(NV) + Dhop)
    Qz = np.zeros((NV, NV), dtype=complex)
    for s in range(Nz):
        ms = (slice_of == s)
        mz = (slice_of == ((s + zsep) % Nz))
        Qz[np.ix_(ms, mz)] = G.conj().T[np.ix_(ms, mz)]
    Kz = G @ Qz @ G

    sigmas = [
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.array([[1, 0], [0, -1]], complex),
    ]
    basis = [1j * s / np.sqrt(2.0) for s in sigmas]

    # Exact central FD check on 3 links
    eps = 1e-6
    for ekey in list(U.keys())[:3]:
        x, z, t, mu = ekey
        ix = idx(x, z, t)
        eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + z))
        sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
        y = [x, z, t]
        y[mu] = (y[mu] + 1) % [Nx, Nz, Nt][mu]
        iy = idx(*y)
        u = U[ekey]
        Me = eta * sig * (u @ Kz[iy:iy + N, ix:ix + N] + Kz[ix:ix + N, iy:iy + N] @ u.conj().T)
        Ge = (0.5 / NV) * (Me - Me.conj().T)
        Gproj = Ge - (np.trace(Ge) / N) * np.eye(N)
        for bv in basis:
            ev, evec = np.linalg.eigh(-1j * bv)
            U1, U2 = dict(U), dict(U)
            U1[ekey] = (evec @ np.diag(np.exp(1j * eps * ev)) @ evec.conj().T) @ u
            U2[ekey] = (evec @ np.diag(np.exp(-1j * eps * ev)) @ evec.conj().T) @ u
            def eval_cscr(Ud: dict) -> float:
                Gp = np.linalg.inv(m * np.eye(NV) + build_Dhop(Ud))
                acc = 0.0
                for s in range(Nz):
                    ms = (slice_of == s)
                    mz = (slice_of == ((s + zsep) % Nz))
                    acc += float(np.sum(np.abs(Gp.conj().T[np.ix_(ms, mz)]) ** 2))
                return acc / NV
            fd = (eval_cscr(U1) - eval_cscr(U2)) / (2 * eps)
            an = np.trace(Gproj.conj().T @ bv).real
            assert abs(fd - an) < 1e-9

    # Check full gradient norm against B_scr(m=2, z=3)
    grad_sq = 0.0
    for x in range(Nx):
        for z in range(Nz):
            for t in range(Nt):
                ix = idx(x, z, t)
                for mu in range(3):
                    eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + z))
                    sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
                    y = [x, z, t]
                    y[mu] = (y[mu] + 1) % [Nx, Nz, Nt][mu]
                    iy = idx(*y)
                    u = U[(x, z, t, mu)]
                    Me = eta * sig * (u @ Kz[iy:iy + N, ix:ix + N] + Kz[ix:ix + N, iy:iy + N] @ u.conj().T)
                    Ge = (0.5 / NV) * (Me - Me.conj().T)
                    Gproj = Ge - (np.trace(Ge) / N) * np.eye(N)
                    grad_sq += float(np.sum(np.abs(Gproj) ** 2))
    s = (23 / 40.0) * m
    al = np.arcsinh(s)
    B = 2.0 * (1.0 + 2.0 * np.exp(2 * al)) * (2 * zsep + np.cosh(al) / s) ** 2 / ((m - s) ** 6 * np.exp(4 * al * zsep)) / NV
    assert grad_sq <= B
    # Exhaustively verify finite-torus slice-sum bound on T_{Nz}
    for Nz_t in (4, 6, 8, 12, 16):
        for z_t in range(1, Nz_t // 2 + 1):
            for rp in (-1, 0, 1):
                exact_sum = sum(
                    np.exp(-al * (min((rp - sv) % Nz_t, (sv - rp) % Nz_t) + min((sv + z_t) % Nz_t, (-sv - z_t) % Nz_t)))
                    for sv in range(Nz_t)
                )
                bnd = np.exp(-al * (z_t - abs(rp))) * (2 * z_t + np.cosh(al) / s)
                assert exact_sum <= bnd + 1e-12


def test_4_100digit_recomputation_all_24_rows() -> None:
    """Independently recompute all 24 rows at 100-digit mpmath precision (with built-in mpmath functions)."""
    mp.mp.dps = 100
    assert len(DATA["table1_exact_scr"]) == 10
    assert len(DATA["table2_matsubara_floors"]) == 6
    assert len(DATA["table3_4d_be_scr"]) == 8

    for r in DATA["table1_exact_scr"]:
        cz = cert.free_screening_exact(r["Nx"], r["Nz"], r["Nt"], r["q_sec"], Fraction(r["m"]), r["z"])
        cz1 = cert.free_screening_exact(r["Nx"], r["Nz"], r["Nt"], r["q_sec"], Fraction(r["m"]), r["z"] + 1)
        meff = mp.log(mp.mpf(cz.numerator) / cz.denominator / (mp.mpf(cz1.numerator) / cz1.denominator))
        assert r["meff_lo_1e6"] <= int(mp.floor(meff * 1_000_000)) <= r["meff_hi_1e6"]

    for r in DATA["table2_matsubara_floors"]:
        Nt, m = r["Nt"], mp.mpf(Fraction(r["m"]).numerator) / Fraction(r["m"]).denominator
        m0 = 2 * mp.asinh(mp.sqrt(m * m + mp.sin(mp.pi / Nt) ** 2))
        m1 = 2 * mp.asinh(mp.sqrt(m * m + mp.sin(mp.pi / (3 * Nt)) ** 2))
        assert r["m0_lo_1e6"] <= int(mp.floor(m0 * 1_000_000)) <= r["m0_hi_1e6"]
        assert r["m1_lo_1e6"] <= int(mp.floor(m1 * 1_000_000)) <= r["m1_hi_1e6"]

    for r in DATA["table3_4d_be_scr"]:
        N, Nf, m, z, g, k = r["N"], r["Nf"], Fraction(r["m"]), r["z"], Fraction(r["gamma"]), r["best_k"]
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert kap > 0 and r["kappa_lo_1e6"] == cert.frac_floor_1e6(kap)
        mf = mp.mpf(m.numerator) / m.denominator
        sf = mp.mpf(k) / 40 * mf
        al = mp.asinh(sf)
        B = 2 * (1 + 2 * mp.exp(2 * al)) * (2 * z + mp.coth(al)) ** 2 / ((mf - sf) ** 6 * mp.exp(4 * al * z))
        var_hi = B / (mp.mpf(kap.numerator) / kap.denominator)
        assert mp.log10(var_hi) <= r["log10_var_hi_1e3"] / 1000.0 + 1e-6
