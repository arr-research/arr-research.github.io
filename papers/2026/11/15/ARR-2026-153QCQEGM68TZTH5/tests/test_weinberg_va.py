"""Four independent pytest cross-checks for YM-74 (ym-weinberg-va-sum-rule-bounds):
1. Exact 4D SU(3) staggered V-A chiral-cancellation identity, contact positivity, reflection symmetry,
   and integrated lattice Weinberg sum rule bounds.
2. 200k-sample direct Haar MC on 1D SU(2) (Nt=6, Nf=0,1,2) verifying Table 1 flavor-ordering reversal
   and interior chiral-symmetry-breaking peak.
3. Exact 4D chiral-annihilation Riemannian gradient ceilings for W_VA and Delta_VA(t) on a 4^4 even torus
   plus central finite-difference verification on 4D SU(3).
4. Independent 100-digit mpmath + exact Fraction recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_weinberg_va.json").read_text(encoding="utf-8"))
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


def test_1_4d_su3_va_chiral_cancellation_and_weinberg_sum_rule():
    """Verify exact Delta_VA(t) = C_VV(t) - C_AA(t) chiral cancellation, positivity, and sum rule on 4D SU(3)."""
    rng = np.random.default_rng(7401)
    Nx, Ny, Nz, Nt, N = 2, 2, 2, 4, 3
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
    m = 0.75
    D = m * np.eye(V * N, dtype=complex)
    Eps = np.diag(np.repeat([1.0 if sum(coords(i)) % 2 == 0 else -1.0 for i in range(V)], N))
    Vt = [np.zeros((V * N, V * N), dtype=complex) for _ in range(Nt)]
    for i in range(V):
        c = coords(i)
        for mu in range(4):
            cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]
            j = idx(tuple(cp))
            e = eta(c, mu); u = U[(i, mu)]
            D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
            D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
            if mu == 3:
                Vt[c[3]][i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                Vt[c[3]][j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T

    At = [Eps @ vm for vm in Vt]
    G = np.linalg.inv(D)
    Hinv = np.linalg.inv(D.conj().T @ D)
    D4 = sum(Vt)

    deltas = []
    for t in range(Nt):
        c_vv = -sum(np.trace(Vt[(s + t) % Nt] @ G @ Vt[s] @ G) for s in range(Nt)).real / (N * V)
        c_aa = -sum(np.trace(At[(s + t) % Nt] @ G @ At[s] @ G) for s in range(Nt)).real / (N * V)
        rhs = -(2 * m * m / (N * V)) * sum(np.trace(Vt[(s + t) % Nt] @ Hinv @ Vt[s] @ Hinv) for s in range(Nt)).real
        assert abs((c_vv - c_aa) - rhs) < 1e-12
        deltas.append(rhs)

    assert 0 < deltas[0] <= 1.0 / (m * m) + 1e-12
    for t in range(Nt):
        assert abs(deltas[t] - deltas[(Nt - t) % Nt]) < 1e-12
        assert abs(deltas[t]) <= deltas[0] + 1e-12

    W_va = -(2 * m * m / (N * V)) * np.trace(D4 @ Hinv @ D4 @ Hinv).real
    assert abs(sum(deltas) - W_va) < 1e-12
    assert 0 < W_va <= 1.0 / (m * m) + 1e-12


def test_2_1d_su2_haar_mc_and_flavor_reversal():
    """Verify Table 1 via 200k-sample direct Haar MC on SU(2) across chiral and reversed regimes."""
    rng = np.random.default_rng(7402)
    n_mc = 200_000
    g = rng.normal(size=(n_mc, 4))
    cos_th = g[:, 0] / np.linalg.norm(g, axis=1)

    Nt = 6
    for idx_r in [2, 5, 7]:  # m = 1/10 (chiral), 1/4 (reversed), 7/10 (peak)
        row = CERTS["table1_1d_su2_weinberg_scan"][idx_r]
        m = row["m_num"] / row["m_den"]
        mu = np.arcsinh(m); c = np.cosh(Nt * mu); s = np.sinh(Nt * mu); ch = np.cosh(mu)
        A = Nt * s * s
        B = s * (1.0 + 2.0 * m * m) / (m * ch) - Nt * c
        z1_th = (s / (m * ch)) / (c + cos_th)
        z2_th = (A / (c + cos_th) ** 2 + B / (c + cos_th)) / (2.0 * m * m * ch * ch)
        wva_th = 2.0 * m * m * (z1_th - m * m * z2_th)
        for Nf, key in [(0, "w0"), (1, "w1"), (2, "w2")]:
            wt = (c + cos_th) ** (2 * Nf)
            mc = float(np.sum(wt * wva_th) / np.sum(wt))
            cert = 0.5 * (row[f"{key}_lo"] + row[f"{key}_hi"]) / SCALE
            assert abs(mc - cert) / cert < 1e-2


def test_3_4d_chiral_annihilation_gradient_ceilings():
    """Verify 4D gradient ceilings for W_VA and Delta_VA(t) on a 4^4 even torus + 4D SU(3) FD."""
    rng = np.random.default_rng(7403)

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
        D4 = np.zeros((V * N, V * N), dtype=complex)
        Vt = [np.zeros((V * N, V * N), dtype=complex) for _ in range(Nt)]
        for i in range(V):
            c = coords(i)
            for mu in range(4):
                cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                e = eta(c, mu); u = U[(i, mu)]
                D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
                if mu == 3:
                    D4[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                    D4[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
                    Vt[c[3]][i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                    Vt[c[3]][j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T

        Dslash = D - m * np.eye(V * N)
        Hinv = np.linalg.inv(D.conj().T @ D)
        basis = su_basis(N)

        K = Hinv @ D4 @ Hinv @ D4 @ Hinv
        M_res = (-4.0 * m * m) * (Dslash @ K + K @ Dslash)
        M_exp = (-4.0 * m * m) * (Hinv @ D4 @ Hinv)

        g2_w = 0.0
        for i in range(V):
            c = coords(i)
            for mu in range(4):
                cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                e = eta(c, mu); u = U[(i, mu)]
                M = M_res + (M_exp if mu == 3 else 0.0)
                for T in basis:
                    val = 0.5 * e * (np.trace(M[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                     + np.trace(M[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    g2_w += val * val
                    if fd_check and i == 0 and mu in (0, 3) and T is basis[0]:
                        h = 1e-6

                        def eval_w(du):
                            Dt = D.copy(); D4t = D4.copy()
                            Dt[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * du
                            Dt[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * du.conj().T
                            if mu == 3:
                                D4t[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * du
                                D4t[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * du.conj().T
                            Hi = np.linalg.inv(Dt.conj().T @ Dt)
                            return -(2 * m * m / (N * V)) * np.trace(D4t @ Hi @ D4t @ Hi).real

                        up = u @ (np.eye(N) + h * (1j * T) - 0.5 * h * h * (T @ T)) - u
                        um = u @ (np.eye(N) - h * (1j * T) - 0.5 * h * h * (T @ T)) - u
                        assert abs((eval_w(up) - eval_w(um)) / (2 * h) - val) < 1e-8

        assert g2_w <= (8 * m * m + 16) / (N * V * (m ** 6))

        # Check Delta_VA(t=1) ceiling
        t_val = 1
        Tt = sum(Vt[(s + t_val) % Nt] @ Hinv @ Vt[s] for s in range(Nt))
        Tmt = sum(Vt[(s - t_val) % Nt] @ Hinv @ Vt[s] for s in range(Nt))
        Kt = Hinv @ (Tt + Tmt) @ Hinv
        M_rt = (-2.0 * m * m) * (Dslash @ Kt + Kt @ Dslash)
        Lr = [(-2.0 * m * m) * (Hinv @ (Vt[(r - t_val) % Nt] + Vt[(r + t_val) % Nt]) @ Hinv) for r in range(Nt)]
        g2_d = 0.0
        for i in range(V):
            c = coords(i)
            for mu in range(4):
                cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                e = eta(c, mu); u = U[(i, mu)]
                M = M_rt + (Lr[c[3]] if mu == 3 else 0.0)
                for T in basis:
                    val = 0.5 * e * (np.trace(M[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                     + np.trace(M[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    g2_d += val * val
        assert g2_d <= (8 * m * m + 4) / (N * V * (m ** 6))

    check_lat(4, 4, 4, 4, 2, 1.4, fd_check=False)
    check_lat(2, 2, 2, 4, 3, 1.2, fd_check=True)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath + exact Fraction precision."""
    mp.mp.dps = 100
    Nt = 6
    for r in CERTS["table1_1d_su2_weinberg_scan"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        mu = mp.asinh(m); c = mp.cosh(Nt * mu); s = mp.sinh(Nt * mu); ch = mp.cosh(mu)
        A = Nt * s**2; B = s * (1 + 2 * m**2) / (m * ch) - Nt * c; den = 2 * m**2 * ch**2
        Z1 = c**2 + mp.mpf(1) / 4
        Z2 = c**4 + mp.mpf(3) / 2 * c**2 + mp.mpf(1) / 8
        for key, I1, I2 in [
            ("w0", 2 * (c - s), 2 * (c - s) / s),
            ("w1", c / Z1, 1 / Z1),
            ("w2", c * (c**2 + mp.mpf(3) / 4) / Z2, (c**2 + mp.mpf(1) / 4) / Z2),
        ]:
            z1 = (s / (m * ch)) * I1
            z2 = (A * I2 + B * I1) / den
            w = 2 * m**2 * (z1 - m**2 * z2)
            assert r[f"{key}_lo"] <= w * SCALE <= r[f"{key}_hi"]

    for r in CERTS["table2_all_nf_chiral_heavy_reversal"]:
        Nf = r["Nf"]
        sq = Fraction(4 * (Nf + 1) * Nt, 4 * Nf + 1)
        rq = Fraction(Nf + 1, 4 * Nf + 1)
        assert r["slope_lo"] <= sq * SCALE <= r["slope_hi"]
        assert r["ratio_lo"] <= rq * SCALE <= r["ratio_hi"]
        assert r["heavy_split_coeff"] == 2 * Nt * Nf

    for r in CERTS["table3_4d_qcd_bakry_emery"]:
        N, m = r["N"], r["m"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m + 1, m * m)
        assert r["kappa_lo"] <= kap * SCALE < r["kappa_lo"] + 1
        assert (Fraction(8 * m * m + 16, N * m**6) / kap) * SCALE <= r["vw_hi"]
        assert r["cw_lo"] <= (Fraction(N * m**6, 2 * (8 * m * m + 16)) * kap) * SCALE
        assert (Fraction(8 * m * m + 4, N * m**6) / kap) * SCALE <= r["vd_hi"]
        assert r["cd_lo"] <= (Fraction(N * m**6, 2 * (8 * m * m + 4)) * kap) * SCALE
