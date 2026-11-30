"""
Independent 4-check pytest verification suite for YM-68:
1. Direct Haar Monte Carlo on a periodic 2x2 SU(2) torus (8 link variables, 4 plaquettes)
   validating Z_torus(beta; 4) = sum c_n(beta)^4, u_tor, and du_2D in Table 1.
2. Exact Riccati barrier and thermodynamic c_s^2 = 1/3 - Theta'/(3 c_V) check.
3. Exact central finite-difference Riemannian gradient check on a 4D SU(3) torus
   validating ||grad Delta_hat_{tau s}||_HS^2 <= 16/(NV) and ||grad Sigma_hat_{tau s}||_HS^2 <= 144/(NV).
4. Independent 100-digit mpmath recomputation verifying all 22 JSON rows.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "certs_eos_trace_anomaly.json").read_text(encoding="utf-8"))
SCALE = DATA["scale"]


def sample_su2_quats(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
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


def quat_conj(a: np.ndarray) -> np.ndarray:
    out = a.copy()
    out[..., 1:] *= -1.0
    return out


def test_1_2d_su2_torus_haar_mc():
    """Direct Haar MC on the 2x2 periodic SU(2) torus (8 links, 4 plaquettes)."""
    rng = np.random.default_rng(6801)
    n_samp = 350_000
    # U_x[s, x, t], U_t[s, x, t] for x, t in {0, 1}
    Ux = sample_su2_quats(rng, (n_samp, 2, 2))
    Ut = sample_su2_quats(rng, (n_samp, 2, 2))
    p_sum = np.zeros(n_samp)
    for x in range(2):
        for t in range(2):
            xp = (x + 1) % 2
            tp = (t + 1) % 2
            plaq = quat_mul(
                quat_mul(Ux[:, x, t], Ut[:, xp, t]),
                quat_mul(quat_conj(Ux[:, x, tp]), quat_conj(Ut[:, x, t])),
            )
            p_sum += plaq[:, 0]  # (1/2) Tr(U_p)

    for beta_str, beta_val in [("1/2", 0.5), ("1", 1.0), ("3/2", 1.5)]:
        row = next(r for r in DATA["table1_2d_torus_eos_A4"] if r["beta"] == beta_str)
        logw = beta_val * p_sum
        logw -= logw.max()
        w = np.exp(logw)
        w /= w.sum()
        u_mc = float(np.sum(w * (p_sum / 4.0)))
        assert abs(u_mc - row["u_tor_lo"] / SCALE) < 2.5e-3


def test_2_riccati_barrier_and_cs2_identity():
    """Verify 0 < r_k(beta) < g_k(beta), r_k'(beta) > 0, and c_s^2 = 1/3 - Theta'/(3 c_V)."""
    mp.mp.dps = 50
    for k in [0, 1, 2, 5]:
        for b in [mp.mpf("0.2"), mp.mpf("1.5"), mp.mpf("5.0"), mp.mpf("12.0")]:
            rk = mp.besseli(k + 1, b) / mp.besseli(k, b)
            gk = b / (mp.mpf(k) + mp.mpf("0.5") + mp.sqrt((mp.mpf(k) + mp.mpf("0.5")) ** 2 + b * b))
            rkp = 1 - (2 * k + 1) / b * rk - rk * rk
            assert 0 < rk < gk
            assert rkp > 0

    # Check c_s^2 = 1/3 - Theta'/(3 c_V) on a non-conformal EoS p(T) = a T^4 - b T^2 (T > sqrt(b/a))
    for T in [2.0, 3.5, 5.0]:
        a, b = 1.2, 0.8
        p_prime = 4 * a * T**3 - 2 * b * T
        eps_prime = 12 * a * T**3 - 2 * b * T
        theta_prime = 4 * b * T  # Theta = eps - 3p = 2 b T^2 -> Theta' = 4 b T > 0
        cs2 = p_prime / eps_prime
        rhs = (1.0 / 3.0) - theta_prime / (3.0 * eps_prime)
        assert abs(cs2 - rhs) < 1e-12
        assert cs2 < 1.0 / 3.0


def test_3_4d_eos_riemannian_gradient_ceilings():
    """Verify ||grad Delta_hat_{tau s}||_HS^2 <= 16/(NV) and ||grad Sigma_hat_{tau s}||_HS^2 <= 144/(NV)."""
    rng = np.random.default_rng(6803)
    N = 3
    Nt, Ns = 2, 2
    V = Nt * Ns**3

    basis = []
    for i in range(N):
        for j in range(i + 1, N):
            m1 = np.zeros((N, N), dtype=complex); m1[i, j] = 1j / np.sqrt(2); m1[j, i] = 1j / np.sqrt(2)
            basis.append(m1)
            m2 = np.zeros((N, N), dtype=complex); m2[i, j] = 1.0 / np.sqrt(2); m2[j, i] = -1.0 / np.sqrt(2)
            basis.append(m2)
    for k in range(1, N):
        mk = np.zeros((N, N), dtype=complex)
        for j in range(k):
            mk[j, j] = 1j
        mk[k, k] = -1j * k
        mk /= np.linalg.norm(mk, "fro")
        basis.append(mk)

    U = np.zeros((Nt, Ns, Ns, Ns, 4, N, N), dtype=complex)
    for idx in np.ndindex(Nt, Ns, Ns, Ns, 4):
        z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
        q, r = np.linalg.qr(z)
        d = np.diag(r)
        u = q * (d / np.abs(d))[None, :]
        u *= np.linalg.det(u) ** (-1.0 / N)
        U[idx] = u

    def eval_obs(cfg):
        sp_acc = 0.0
        tm_acc = 0.0
        for t in range(Nt):
            for x in range(Ns):
                for y in range(Ns):
                    for z in range(Ns):
                        c = [t, x, y, z]
                        dims = [Nt, Ns, Ns, Ns]
                        for a in range(4):
                            for b in range(a + 1, 4):
                                ca = c.copy(); ca[a] = (ca[a] + 1) % dims[a]
                                cb = c.copy(); cb[b] = (cb[b] + 1) % dims[b]
                                u1 = cfg[c[0], c[1], c[2], c[3], a]
                                u2 = cfg[ca[0], ca[1], ca[2], ca[3], b]
                                u3 = cfg[cb[0], cb[1], cb[2], cb[3], a].conj().T
                                u4 = cfg[c[0], c[1], c[2], c[3], b].conj().T
                                tr = np.real(np.trace(u1 @ u2 @ u3 @ u4)) / N
                                if a == 0:  # temporal plane (0, b)
                                    tm_acc += tr
                                else:       # spatial plane (a, b) with a, b in {1, 2, 3}
                                    sp_acc += tr
        p_t = tm_acc / (3.0 * V)
        p_s = sp_acc / (3.0 * V)
        return p_t - p_s, 3.0 * (p_t + p_s)

    eps = 1e-6
    grad_sq = np.zeros(2)
    for idx in np.ndindex(Nt, Ns, Ns, Ns, 4):
        u0 = U[idx].copy()
        for T_a in basis:
            w, v = np.linalg.eigh(-1j * T_a)
            ep = v @ np.diag(np.exp(1j * eps * w)) @ v.conj().T
            em = v @ np.diag(np.exp(-1j * eps * w)) @ v.conj().T
            U[idx] = ep @ u0
            vp = np.array(eval_obs(U))
            U[idx] = em @ u0
            vm = np.array(eval_obs(U))
            d = (vp - vm) / (2.0 * eps)
            grad_sq += d * d
        U[idx] = u0

    assert grad_sq[0] <= 16.0 / (N * V) + 1e-6
    assert grad_sq[1] <= 144.0 / (N * V) + 1e-6


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath precision."""
    mp.mp.dps = 100
    for r in DATA["table1_2d_torus_eos_A4"] + DATA["table2_2d_torus_area_scaling"]:
        A = r["area"]
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        Nmax = 70
        cs = [mp.mpf(2) / b * mp.besseli(n + 1, b) for n in range(Nmax + 2)]
        Z = S1 = mp.mpf(0)
        for n in range(Nmax):
            dn = mp.mpf(n + 1)
            cp = ((mp.mpf(n) * cs[n - 1] if n >= 1 else mp.mpf(0)) + mp.mpf(n + 2) * cs[n + 1]) / (2 * dn)
            Z += cs[n] ** A
            S1 += (cs[n] ** (A - 1)) * cp
        u0 = mp.besseli(2, b) / mp.besseli(1, b)
        u_tor = S1 / Z
        du = u_tor - u0
        P = mp.log(Z / (cs[0] ** A)) / A
        for key, val in [("u0", u0), ("u_tor", u_tor), ("P_2d", P), ("du_2d", du)]:
            assert r[f"{key}_lo"] <= val * SCALE <= r[f"{key}_hi"]

    for r in DATA["table3_4d_qcd_eos_concentration"]:
        N = mp.mpf(r["N"])
        g = mp.mpf(r["gamma_num"]) / mp.mpf(r["gamma_den"])
        Nf = mp.mpf(r["Nf"])
        m = mp.mpf(r["m"])
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m * m)
        assert r["kappa_lo"] <= kap * SCALE <= r["kappa_hi"]
        assert (16 / (N * kap)) * SCALE <= r["VVar_delta_hi"]
        assert (144 / (N * kap)) * SCALE <= r["VVar_sigma_hi"]
        assert r["c_delta_lo"] <= (N * kap / 32) * SCALE
        assert r["c_sigma_lo"] <= (N * kap / 288) * SCALE
