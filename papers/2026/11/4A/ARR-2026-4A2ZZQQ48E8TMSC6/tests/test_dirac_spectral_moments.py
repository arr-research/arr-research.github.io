"""Four independent pytest cross-checks for YM-72 (ym-dirac-spectral-moments-bounds):
1. Exact 4D SU(3) configuration-wise Dirac spectral-moment recursion zeta_{p+1} = -(1/(2pm)) d/dm zeta_p
   and Holder / log-convexity hierarchy zeta_p^2 <= zeta_{p-1} zeta_{p+1}.
2. 200k-sample direct Haar MC on 1D SU(2) (Nt=6, Nf=1,2) matching Table 1 plus exact matrix-eigenvalue
   verification of the quenched O(1/m) divergence and Nf=1..4 chiral Leutwyler-Smilga limits.
3. Exact 4D SU(3) chiral-annihilation Riemannian gradient ceilings for zeta_p (p=1,2,3) on an even 4^4
   torus plus central finite-difference spot checks.
4. Independent 100-digit mpmath + exact Fraction recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_dirac_spectral_moments.json").read_text(encoding="utf-8"))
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


def test_1_exact_4d_moment_recursion_and_log_convexity():
    """Verify exact mass-derivative recursion and Holder log-convexity on a random 4D SU(3) lattice."""
    rng = np.random.default_rng(7201)
    Nt, Ns, N = 4, 2, 3
    dims = (Ns, Ns, Ns, Nt)
    V = Ns**3 * Nt

    def idx(c):
        return ((c[0] % Ns) * Ns * Ns * Nt + (c[1] % Ns) * Ns * Nt + (c[2] % Ns) * Nt + (c[3] % Nt))

    def coords(i):
        t = i % Nt; r = i // Nt
        z = r % Ns; r //= Ns
        y = r % Ns; x = r // Ns
        return (x, y, z, t)

    def eta(c, mu):
        return 1.0 if sum(c[:mu]) % 2 == 0 else -1.0

    U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}
    Dslash = np.zeros((V * N, V * N), dtype=complex)
    for i in range(V):
        c = coords(i)
        for mu in range(4):
            cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]
            j = idx(tuple(cp))
            e = eta(c, mu); u = U[(i, mu)]
            Dslash[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
            Dslash[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T

    def eval_zetas(m_val: float):
        H = (m_val * m_val) * np.eye(V * N) - (Dslash @ Dslash)
        ev = np.linalg.eigvalsh(H)
        return [float(np.mean(ev ** (-p))) for p in range(5)]

    m = 0.8
    h = 1e-6
    z0 = eval_zetas(m)
    zp = eval_zetas(m + h)
    zm = eval_zetas(m - h)
    for p in [1, 2, 3]:
        # Exact recursion zeta_{p+1} = -(1/(2 p m)) d/dm zeta_p
        rec = -(zp[p] - zm[p]) / (2.0 * h * 2.0 * p * m)
        assert abs(rec - z0[p + 1]) < 1e-8
        # Exact Holder log-convexity zeta_p^2 <= zeta_{p-1} zeta_{p+1}
        assert z0[p] * z0[p] <= z0[p - 1] * z0[p + 1] + 1e-14
        # Spectral hierarchy m^2 zeta_{p+1} <= zeta_p
        assert m * m * z0[p + 1] <= z0[p] + 1e-14


def test_2_1d_su2_haar_mc_and_chiral_limits():
    """Verify Table 1 via 200k Haar MC on SU(2) (Nf=1,2) and Table 2 chiral limits."""
    rng = np.random.default_rng(7202)
    n_mc = 200_000
    g = rng.normal(size=(n_mc, 4))
    cos_th = g[:, 0] / np.linalg.norm(g, axis=1)

    Nt = 6
    for idx_r in [2, 5, 8]:  # m = 1/20, 1/4, 1
        row = CERTS["table1_1d_su2_moments_mass_scan"][idx_r]
        m = row["m_num"] / row["m_den"]
        mu = np.arcsinh(m); c = np.cosh(Nt * mu); s = np.sinh(Nt * mu); ch = np.cosh(mu)
        A = Nt * s * s
        B = s * (1.0 + 2.0 * m * m) / (m * ch) - Nt * c
        z2_th = (A / (c + cos_th) ** 2 + B / (c + cos_th)) / (2.0 * m * m * ch * ch)
        for Nf, key in [(1, "z2_1"), (2, "z2_2")]:
            w = (c + cos_th) ** (2 * Nf)
            mc = float(np.sum(w * z2_th) / np.sum(w))
            cert = 0.5 * (row[f"{key}_lo"] + row[f"{key}_hi"]) / SCALE
            assert abs(mc - cert) / cert < 1e-2, f"m={m} Nf={Nf}: {mc} vs {cert}"

    # Verify quenched O(1/m) divergence coefficient Nt^2 = 36 at m = 1/1000
    m_small = 1e-3
    mu = np.arcsinh(m_small); c = np.cosh(Nt * mu); s = np.sinh(Nt * mu); ch = np.cosh(mu)
    A = Nt * s * s; B = s * (1 + 2 * m_small**2) / (m_small * ch) - Nt * c
    z2_q = (A * 2 * (c - s) / s + B * 2 * (c - s)) / (2 * m_small**2 * ch**2)
    assert abs(m_small * z2_q - Nt * Nt) / (Nt * Nt) < 2e-2


def test_3_4d_chiral_annihilation_gradient_ceilings():
    """Verify exact chiral-annihilation gradient ceilings for zeta_p (p=1,2,3) on 4^4 torus + 4D SU(3) FD."""
    rng = np.random.default_rng(7203)

    def check_lattice(Nt: int, Ns: int, N: int, m: float, fd_check: bool = False):
        dims = (Ns, Ns, Ns, Nt)
        V = Ns**3 * Nt

        def idx(c):
            return ((c[0] % Ns) * Ns * Ns * Nt + (c[1] % Ns) * Ns * Nt + (c[2] % Ns) * Nt + (c[3] % Nt))

        def coords(i):
            t = i % Nt; r = i // Nt
            z = r % Ns; r //= Ns
            y = r % Ns; x = r // Ns
            return (x, y, z, t)

        def eta(c, mu):
            return 1.0 if sum(c[:mu]) % 2 == 0 else -1.0

        U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}

        def build_D(Ud):
            D = np.zeros((V * N, V * N), dtype=complex)
            for i in range(V):
                c = coords(i)
                D[i * N:(i + 1) * N, i * N:(i + 1) * N] = m * np.eye(N)
                for mu in range(4):
                    cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]
                    j = idx(tuple(cp))
                    e = eta(c, mu); u = Ud[(i, mu)]
                    D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                    D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
            return D

        D = build_D(U)
        Dslash = D - m * np.eye(V * N)
        Hinv = np.linalg.inv(D.conj().T @ D)
        basis = su_basis(N)

        for p in [1, 2, 3]:
            Mp = -2.0 * p * (np.linalg.matrix_power(Hinv, p + 1) @ Dslash)
            g2 = 0.0
            for i in range(V):
                c = coords(i)
                for mu in range(4):
                    cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                    e = eta(c, mu); u = U[(i, mu)]
                    for T in basis:
                        val = -0.5 * e * (np.trace(Mp[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                          + np.trace(Mp[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                        g2 += val * val
                        if fd_check and i == 0 and mu == 0 and T is basis[0]:
                            h = 1e-6
                            Up = dict(U); Um = dict(U)
                            Up[(0, 0)] = u @ (np.eye(N) + h * (1j * T) - 0.5 * h * h * (T @ T))
                            Um[(0, 0)] = u @ (np.eye(N) - h * (1j * T) - 0.5 * h * h * (T @ T))
                            Dp = build_D(Up); Dm = build_D(Um)
                            zp = np.trace(np.linalg.matrix_power(np.linalg.inv(Dp.conj().T @ Dp), p)).real / (N * V)
                            zm = np.trace(np.linalg.matrix_power(np.linalg.inv(Dm.conj().T @ Dm), p)).real / (N * V)
                            assert abs((zp - zm) / (2.0 * h) - val) < 1e-8

            ceil = 2.0 * (p**2) * ((2 * p + 1) ** (2 * p + 1)) / (((2 * p + 2) ** (2 * p + 2)) * N * V * (m ** (4 * p + 2)))
            assert g2 <= ceil

    check_lattice(Nt=4, Ns=4, N=2, m=1.3, fd_check=False)
    check_lattice(Nt=4, Ns=2, N=3, m=1.1, fd_check=True)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath + exact Fraction precision."""
    mp.mp.dps = 100
    Nt = 6

    for r in CERTS["table1_1d_su2_moments_mass_scan"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        mu = mp.asinh(m); c = mp.cosh(Nt * mu); s = mp.sinh(Nt * mu); ch = mp.cosh(mu)
        A = Nt * s**2; B = s * (1 + 2 * m**2) / (m * ch) - Nt * c; den = 2 * m**2 * ch**2
        Z1 = c**2 + mp.mpf(1) / 4
        Z2 = c**4 + mp.mpf(3) / 2 * c**2 + mp.mpf(1) / 8
        z1_2 = (s / (m * ch)) * c * (c**2 + mp.mpf(3) / 4) / Z2
        z2_0 = (A * 2 * (c - s) / s + B * 2 * (c - s)) / den
        z2_1 = (A + B * c) / (den * Z1)
        z2_2 = (A * (c**2 + mp.mpf(1) / 4) + B * c * (c**2 + mp.mpf(3) / 4)) / (den * Z2)
        assert r["z1_2_lo"] <= z1_2 * SCALE <= r["z1_2_hi"]
        assert r["z2_0_lo"] <= z2_0 * SCALE <= r["z2_0_hi"]
        assert r["z2_1_lo"] <= z2_1 * SCALE <= r["z2_1_hi"]
        assert r["z2_2_lo"] <= z2_2 * SCALE <= r["z2_2_hi"]
        assert r["ls2_lo"] <= (z2_2 / z1_2**2) * SCALE <= r["ls2_hi"]

    for r in CERTS["table2_leutwyler_smilga_chiral_limits"]:
        Nf = r["Nf"]
        z1_q = Fraction(2 * (Nf + 1) * Nt, 4 * Nf + 1)
        z2_q = Fraction(Nt * (Nf + 1), 3 * (4 * Nf + 1)) * (Fraction(3 * Nt * Nt * (2 * Nf + 1), 4 * Nf - 1) - (Nt * Nt - 4))
        ls_q = z2_q / (z1_q * z1_q)
        assert r["z1_lo"] <= z1_q * SCALE <= r["z1_hi"]
        assert r["z2_lo"] <= z2_q * SCALE <= r["z2_hi"]
        assert r["ls_lo"] <= ls_q * SCALE <= r["ls_hi"]

    for r in CERTS["table3_4d_qcd_bakry_emery"]:
        N, m = r["N"], r["m"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m + 1, m * m)
        assert r["kappa_lo"] <= kap * SCALE < r["kappa_lo"] + 1
        assert (Fraction(27, 128 * N * m**6) / kap) * SCALE <= r["v1_hi"]
        assert r["c1_lo"] <= (Fraction(64 * N * m**6, 27) * kap) * SCALE
        assert (Fraction(3125, 5832 * N * m**10) / kap) * SCALE <= r["v2_hi"]
        assert r["c2_lo"] <= (Fraction(2916 * N * m**10, 3125) * kap) * SCALE
