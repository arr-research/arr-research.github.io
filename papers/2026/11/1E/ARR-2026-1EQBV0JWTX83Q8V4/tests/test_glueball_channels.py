"""
Independent 4-check pytest verification suite for YM-67:
1. Direct Haar Monte Carlo over SU(2)^5 validating Table 1 exact 6-face cube
   mean plaquette, face-pair covariance, G_{0++}, G_{2++}, and R_{2/0}.
2. Direct random SU(N) Haar check validating Table 2 exact beta=0 variance
   (1 + delta_{N,2}) / (2 N^2) for N = 2, 3, 4.
3. Exact central finite-difference Riemannian gradient check on a 4D SU(3) lattice
   validating ||grad S_{0++}||_HS^2 <= 16/(N*V_s), ||grad S_{2++}||_HS^2 <= 12/(N*V_s),
   ||grad C_hat_{0++}||_HS^2 <= 192/(N*V), and ||grad C_hat_{2++}||_HS^2 <= 96/(N*V).
4. Independent 100-digit mpmath recomputation verifying every single one of the
   22 JSON certificate rows in data/certs_glueball_channels.json.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "certs_glueball_channels.json").read_text(encoding="utf-8"))
SCALE = DATA["scale"]


def sample_su2_quats(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    """Uniform Haar samples on S^3 ~ SU(2) as unit quaternions (w, x, y, z)."""
    q = rng.normal(size=shape + (4,))
    q /= np.linalg.norm(q, axis=-1, keepdims=True)
    return q


def quat_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    w1, x1, y1, z1 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    w2, x2, y2, z2 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2,
    ], axis=-1)


def test_1_su2_cube_haar_mc():
    """Importance-sampled Haar MC on SU(2)^5 matches Table 1 exact cube series."""
    rng = np.random.default_rng(20261130)
    n_samp = 400_000
    g = sample_su2_quats(rng, (n_samp, 5))
    prod = g[:, 0]
    for k in range(1, 5):
        prod = quat_mul(prod, g[:, k])
    # 6th face g6 = prod^{-1}, whose w-component equals prod[..., 0] = (1/2) Tr(g6)
    p = np.concatenate([g[..., 0], prod[:, 0:1]], axis=1)  # shape (n_samp, 6), each in [-1, 1]
    s_sum = p.sum(axis=1)

    for beta_str, beta_val in [("1/2", 0.5), ("1", 1.0)]:
        row = next(r for r in DATA["table1_su2_cube_glueball"] if r["beta"] == beta_str)
        logw = beta_val * s_sum
        logw -= logw.max()
        w = np.exp(logw)
        w /= w.sum()

        u_mc = float(np.sum(w * (s_sum / 6.0)))
        p1_sq_mc = float(np.sum(w * np.mean(p * p, axis=1)))
        # All 15 distinct pairs: sum_{a != b} p_a p_b = (sum p_a)^2 - sum p_a^2
        p1p2_mc = float(np.sum(w * ((s_sum * s_sum - np.sum(p * p, axis=1)) / 30.0)))
        cov_mc = p1p2_mc - u_mc * u_mc
        var_mc = p1_sq_mc - u_mc * u_mc
        g0_mc = var_mc + 5.0 * cov_mc
        g2_mc = var_mc - cov_mc
        r20_mc = g2_mc / g0_mc

        assert abs(u_mc - row["u_cube_lo"] / SCALE) < 2e-3
        assert abs(cov_mc - row["cov12_lo"] / SCALE) < 1.5e-3
        assert abs(g0_mc - row["G0_cube_lo"] / SCALE) < 3e-3
        assert abs(g2_mc - row["G2_cube_lo"] / SCALE) < 3e-3
        assert abs(r20_mc - row["R20_cube_lo"] / SCALE) < 1e-2


def test_2_haar_zero_coupling_all_n():
    """Verify exact beta=0 Haar variance (1 + delta_{N,2}) / (2 N^2) for N = 2, 3, 4."""
    rng = np.random.default_rng(6702)
    n_samp = 80_000
    for N in [2, 3, 4]:
        # Sample Haar U(N) via QR decomposition (Mezzadri) then project to SU(N)
        z = rng.normal(size=(n_samp, N, N)) + 1j * rng.normal(size=(n_samp, N, N))
        q, r = np.linalg.qr(z)
        diag = np.diagonal(r, axis1=-2, axis2=-1)
        ph = diag / np.abs(diag)
        u = q * ph[:, None, :]
        det = np.linalg.det(u)
        u *= (det ** (-1.0 / N))[:, None, None]
        p = np.real(np.trace(u, axis1=-2, axis2=-1)) / N
        var_mc = float(np.var(p))
        exact = (2.0 if N == 2 else 1.0) / (2.0 * N * N)
        assert abs(var_mc - exact) < 3e-3


def test_3_4d_riemannian_gradient_ceilings():
    """Verify exact Riemannian HS gradient ceilings on a 4D SU(3) torus (2 x 2^3)."""
    rng = np.random.default_rng(6703)
    N = 3
    Nt, Ns = 2, 2
    Vs = Ns ** 3
    V = Nt * Vs

    # Build orthonormal basis of su(3) with Tr(T_a^dagger T_b) = delta_{ab}
    basis = []
    for i in range(N):
        for j in range(i + 1, N):
            m1 = np.zeros((N, N), dtype=complex)
            m1[i, j] = 1j / np.sqrt(2)
            m1[j, i] = 1j / np.sqrt(2)
            basis.append(m1)
            m2 = np.zeros((N, N), dtype=complex)
            m2[i, j] = 1.0 / np.sqrt(2)
            m2[j, i] = -1.0 / np.sqrt(2)
            basis.append(m2)
    for k in range(1, N):
        mk = np.zeros((N, N), dtype=complex)
        for j in range(k):
            mk[j, j] = 1j
        mk[k, k] = -1j * k
        mk /= np.linalg.norm(mk, "fro")
        basis.append(mk)
    assert len(basis) == N * N - 1

    # Random SU(3) configuration U[t, x, y, z, mu] (mu=0,1,2 spatial, mu=3 temporal)
    U = np.zeros((Nt, Ns, Ns, Ns, 4, N, N), dtype=complex)
    for idx in np.ndindex(Nt, Ns, Ns, Ns, 4):
        z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        q, r = np.linalg.qr(z)
        d = np.diag(r)
        u = q * (d / np.abs(d))[None, :]
        u *= np.linalg.det(u) ** (-1.0 / N)
        U[idx] = u

    def slice_plaquettes(cfg):
        # Returns P[t, plane] for plane 0=(1,2), 1=(2,0), 2=(0,1)
        planes = [(1, 2), (2, 0), (0, 1)]
        P = np.zeros((Nt, 3))
        for t in range(Nt):
            for pi, (a, b) in enumerate(planes):
                acc = 0.0
                for x in range(Ns):
                    for y in range(Ns):
                        for z in range(Ns):
                            c = [x, y, z]
                            ca = c.copy(); ca[a] = (ca[a] + 1) % Ns
                            cb = c.copy(); cb[b] = (cb[b] + 1) % Ns
                            u1 = cfg[t, c[0], c[1], c[2], a]
                            u2 = cfg[t, ca[0], ca[1], ca[2], b]
                            u3 = cfg[t, cb[0], cb[1], cb[2], a].conj().T
                            u4 = cfg[t, c[0], c[1], c[2], b].conj().T
                            acc += np.real(np.trace(u1 @ u2 @ u3 @ u4)) / N
                P[t, pi] = acc / Vs
        return P

    def eval_observables(cfg):
        P = slice_plaquettes(cfg)
        s0 = (P[:, 0] + P[:, 1] + P[:, 2]) / np.sqrt(3.0)
        s2 = (P[:, 0] - P[:, 1]) / np.sqrt(2.0)
        c0_t1 = float(np.mean(s0 * np.roll(s0, -1)))
        c2_t1 = float(np.mean(s2 * np.roll(s2, -1)))
        return s0[0], s2[0], c0_t1, c2_t1

    eps = 1e-6
    grad_sq = np.zeros(4)
    for idx in np.ndindex(Nt, Ns, Ns, Ns, 4):
        u0 = U[idx].copy()
        for T_a in basis:
            # First-order skew-Hermitian exponential via exact matrix exp (padé / eig)
            w, v = np.linalg.eigh(-1j * T_a)
            ep = v @ np.diag(np.exp(1j * eps * w)) @ v.conj().T
            em = v @ np.diag(np.exp(-1j * eps * w)) @ v.conj().T
            U[idx] = ep @ u0
            vp = np.array(eval_observables(U))
            U[idx] = em @ u0
            vm = np.array(eval_observables(U))
            d = (vp - vm) / (2.0 * eps)
            grad_sq += d * d
        U[idx] = u0

    assert grad_sq[0] <= 16.0 / (N * Vs) + 1e-6
    assert grad_sq[1] <= 12.0 / (N * Vs) + 1e-6
    assert grad_sq[2] <= 192.0 / (N * V) + 1e-6
    assert grad_sq[3] <= 96.0 / (N * V) + 1e-6


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath precision."""
    mp.mp.dps = 100
    for row in DATA["table1_su2_cube_glueball"]:
        b = mp.mpf(row["beta_num"]) / mp.mpf(row["beta_den"])
        Nmax = 65
        cs = [mp.mpf(2) / b * mp.besseli(n + 1, b) for n in range(Nmax + 3)]
        Z = S1 = S12 = S11 = mp.mpf(0)
        for n in range(Nmax):
            dn = mp.mpf(n + 1)
            d2 = dn * dn
            cp = ((mp.mpf(n) * cs[n - 1] if n >= 1 else mp.mpf(0)) + mp.mpf(n + 2) * cs[n + 1]) / (2 * dn)
            cpp = (
                (mp.mpf(n - 1) * cs[n - 2] if n >= 2 else mp.mpf(0))
                + (mp.mpf(1) if n == 0 else mp.mpf(2)) * dn * cs[n]
                + mp.mpf(n + 3) * cs[n + 2]
            ) / (4 * dn)
            Z += d2 * cs[n] ** 6
            S1 += d2 * cs[n] ** 5 * cp
            S12 += d2 * cs[n] ** 4 * cp * cp
            S11 += d2 * cs[n] ** 5 * cpp
        u = S1 / Z
        cov12 = S12 / Z - u * u
        var1 = S11 / Z - u * u
        g0 = var1 + 5 * cov12
        g2 = var1 - cov12
        r20 = g2 / g0
        for key, val in [("u_cube", u), ("cov12", cov12), ("G0_cube", g0), ("G2_cube", g2), ("R20_cube", r20)]:
            assert row[f"{key}_lo"] <= val * SCALE <= row[f"{key}_hi"]

    for row in DATA["table2_haar_zero_coupling"]:
        val = mp.mpf(row["num"]) / mp.mpf(row["den"])
        assert row["haar_var_lo"] <= val * SCALE <= row["haar_var_hi"]

    for row in DATA["table3_4d_qcd_glueball_concentration"]:
        N = mp.mpf(row["N"])
        g = mp.mpf(row["gamma_num"]) / mp.mpf(row["gamma_den"])
        Nf = mp.mpf(row["Nf"])
        m = mp.mpf(row["m"])
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m * m)
        assert row["kappa_lo"] <= kap * SCALE <= row["kappa_hi"]
        assert (16 / (N * kap)) * SCALE <= row["G0_cap_hi"]
        assert (12 / (N * kap)) * SCALE <= row["G2_cap_hi"]
        assert (192 / (N * kap)) * SCALE <= row["VVar0_hi"]
        assert (96 / (N * kap)) * SCALE <= row["VVar2_hi"]
        assert row["c0_lo"] <= (N * kap / 384) * SCALE
        assert row["c2_lo"] <= (N * kap / 192) * SCALE
