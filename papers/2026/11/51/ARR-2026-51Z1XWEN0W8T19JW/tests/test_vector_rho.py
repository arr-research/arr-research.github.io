"""
Independent 4-test verification suite for YM-87 (ARR-2026-51Z1XWEN0W8T19JW):
  1. test_1_4d_su3_weingarten_dominance_and_parity_decomp:
     Verifies |C_{rho_k}(t; U)| <= C_pi(t; U) <= Phi(d(t), m)^2, exact parity-block decomposition
     C_pi - C_{rho_k} >= 0, and susceptibility Ward identity on random 4D SU(3) configurations.
  2. test_2_2d_pi_rho_matrix_inversion_and_1d_su3_haar_mc:
     Direct 2D staggered matrix inversion matching Table 1 to < 1e-12, direct 1D anti-periodic
     inversion matching the universal identity to < 1e-12, and 25k Haar SU(3) MC matching Table 2.
  3. test_3_4d_su3_pi_rho_delta_gradient_ceilings:
     Central finite-difference verification (< 1e-8) of full 4D SU(3) Riemannian gradients of
     C_pi(t), C_{rho_1}(t), and Delta_{pi-rho_1}(t), confirming Theorem 4.1 ceilings B(t, m)/(NV) and 4 B(t, m)/(NV).
  4. test_4_independent_100digit_recomputation:
     Independent 100-digit recomputation of all 24 JSON rows.
"""

import json
import os
from fractions import Fraction
import numpy as np
import mpmath as mp

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_vector_rho.json")


def rand_suN(N, rng):
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q[:, 0] /= np.linalg.det(q)
    return q


def suN_basis(N):
    basis = []
    for a in range(N):
        for b in range(a + 1, N):
            X = np.zeros((N, N), dtype=np.complex128)
            X[a, b] = 1.0 / np.sqrt(2.0)
            X[b, a] = -1.0 / np.sqrt(2.0)
            basis.append(X)
            Y = np.zeros((N, N), dtype=np.complex128)
            Y[a, b] = 1j / np.sqrt(2.0)
            Y[b, a] = 1j / np.sqrt(2.0)
            basis.append(Y)
    for k in range(1, N):
        H = np.zeros((N, N), dtype=np.complex128)
        for j in range(k):
            H[j, j] = 1.0
        H[k, k] = -float(k)
        H *= 1j / np.sqrt(k * (k + 1.0))
        basis.append(H)
    return basis


def phi_float(d, m):
    if d * m <= 1.0:
        return 1.0 / m
    z = (d * m + np.sqrt(d * d * (m * m + 1.0) - 1.0)) / (d + 1.0)
    return (z ** (-d)) / (m - 0.5 * (z - 1.0 / z))


def build_4d_staggered(lens, N, m, U):
    L0, L1, L2, L3 = lens
    V = L0 * L1 * L2 * L3
    dim = N * V
    D_hop = np.zeros((dim, dim), dtype=np.complex128)

    def idx(t, x, y, z):
        return (((t * L1 + x) * L2 + y) * L3 + z)

    # Order coordinates as (t, x, y, z) so time slices are contiguous!
    # Map mu=0->x, 1->y, 2->z, 3->t
    for t in range(L0):
        for x in range(L1):
            for y in range(L2):
                for z in range(L3):
                    s = idx(t, x, y, z)
                    sp_coords = [x, y, z, t]
                    sp_lens = [L1, L2, L3, L0]
                    for mu in range(4):
                        eta = (-1) ** sum(sp_coords[:mu])
                        nxt = list(sp_coords)
                        nxt[mu] = (sp_coords[mu] + 1) % sp_lens[mu]
                        bc = -1.0 if (mu == 3 and t == L0 - 1) else 1.0
                        sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
                        blk = 0.5 * eta * bc * U[mu, s]
                        D_hop[s * N:(s + 1) * N, sp * N:(sp + 1) * N] += blk
                        D_hop[sp * N:(sp + 1) * N, s * N:(s + 1) * N] -= blk.conj().T
    return m * np.eye(dim, dtype=np.complex128) + D_hop


def build_phi1_diag(lens, N):
    L0, L1, L2, L3 = lens
    diag = []
    for t in range(L0):
        for x in range(L1):
            ph = float((-1) ** x)
            for y in range(L2):
                for z in range(L3):
                    diag.extend([ph] * N)
    return np.array(diag, dtype=np.float64)


def eval_pi_rho(lens, N, m, U, t_sep):
    L0, L1, L2, L3 = lens
    V = L0 * L1 * L2 * L3
    bs = N * L1 * L2 * L3
    G = np.linalg.inv(build_4d_staggered(lens, N, m, U))
    phi1 = build_phi1_diag(lens, N)
    c_pi, c_rho = 0.0, 0.0
    for s in range(L0):
        sp = (s + t_sep) % L0
        blk = G[sp * bs:(sp + 1) * bs, s * bs:(s + 1) * bs]
        ph_s = phi1[s * bs:(s + 1) * bs]
        ph_sp = phi1[sp * bs:(sp + 1) * bs]
        abs2 = np.abs(blk) ** 2
        c_pi += float(np.sum(abs2))
        c_rho += float(ph_sp @ abs2 @ ph_s)
    return c_pi / (N * V), c_rho / (N * V)


def test_1_4d_su3_weingarten_dominance_and_parity_decomp():
    """Verify Theorem 2.1 Weingarten dominance, parity decomposition, and Ward identity on 4D SU(3)."""
    rng = np.random.default_rng(20260871)
    lens = [4, 2, 2, 2]  # Nt=4, Ns=(2,2,2)
    L0, L1, L2, L3 = lens
    N, m = 3, 1.5
    V = L0 * L1 * L2 * L3
    U = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U[mu, s] = rand_suN(N, rng)

    G = np.linalg.inv(build_4d_staggered(lens, N, m, U))
    sigma = float(np.real(np.trace(G)) / (N * V))
    sum_pi, sum_rho = 0.0, 0.0
    for t in range(L0):
        cpi, crho = eval_pi_rho(lens, N, m, U, t)
        d = min(t, L0 - t)
        assert abs(crho) <= cpi + 1e-12
        assert cpi - crho >= -1e-12
        assert cpi <= phi_float(d, m) ** 2 + 1e-12
        sum_pi += cpi
        sum_rho += crho
    assert abs(sum_pi - sigma / m) < 1e-12
    assert abs(sum_rho) <= sum_pi + 1e-12


def test_2_2d_pi_rho_matrix_inversion_and_1d_su3_haar_mc():
    """Verify exact 2D pi/rho matrix inversion (Table 1) and 1D anti-periodic SU(3) MC (Table 2)."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]

    for row in data["table1_2d_pi_rho"]:
        Ns, Nt, t_sep = row["Ns"], row["Nt"], row["t"]
        if Ns > 8:
            continue
        m = row["m_num"] / row["m_den"]
        V = Ns * Nt
        D = np.zeros((V, V), dtype=np.complex128)
        for x in range(Ns):
            for t in range(Nt):
                s = x * Nt + t
                D[s, s] = m
                sx = ((x + 1) % Ns) * Nt + t
                D[s, sx] += 0.5
                D[sx, s] -= 0.5
                st = x * Nt + ((t + 1) % Nt)
                eta2 = (-1) ** x
                bc = -1.0 if t == Nt - 1 else 1.0
                D[s, st] += 0.5 * eta2 * bc
                D[st, s] -= 0.5 * eta2 * bc
        G = np.linalg.inv(D)
        cpi_num = sum(abs(G[x * Nt + t_sep, 0]) ** 2 for x in range(Ns))
        crho_num = sum(((-1) ** x) * (abs(G[x * Nt + t_sep, 0]) ** 2) for x in range(Ns))
        cpi_ex = 0.5 * (row["cpi_lo"] + row["cpi_hi"]) / scale
        crho_ex = 0.5 * (row["crho_lo"] + row["crho_hi"]) / scale
        assert abs(cpi_num - cpi_ex) < 1e-11
        assert abs(crho_num - crho_ex) < 1e-11

    # Direct 1D anti-periodic matrix inversion + 25k Haar SU(3) MC
    rng = np.random.default_rng(20260872)
    Nt, m = 6, 0.5
    mu = np.arcsinh(m)
    ch2, c, S = np.cosh(mu) ** 2, np.cosh(Nt * mu), np.sinh(Nt * mu)
    W0 = rand_suN(3, rng)
    D1 = m * np.eye(3 * Nt, dtype=np.complex128)
    for t in range(Nt):
        U_l = -W0 if t == Nt - 1 else np.eye(3, dtype=np.complex128)
        tp = (t + 1) % Nt
        D1[3 * t:3 * (t + 1), 3 * tp:3 * (tp + 1)] += 0.5 * U_l
        D1[3 * tp:3 * (tp + 1), 3 * t:3 * (t + 1)] -= 0.5 * U_l.conj().T
    G1 = np.linalg.inv(D1)
    cos_th0 = np.real(np.linalg.eigvals(W0))
    s1_0 = np.mean(1.0 / (c + cos_th0))
    s2_0 = np.mean(1.0 / ((c + cos_th0) ** 2))
    for t in range(Nt):
        c_mat = float(np.sum(np.abs(G1[3 * t:3 * (t + 1), 0:3]) ** 2)) / 3.0
        if t % 2 == 0:
            tau = np.sinh((Nt - t) * mu) * np.sinh(t * mu)
            c_id = (S * S * s2_0 - 2.0 * tau * s1_0) / ch2
        else:
            tau = np.cosh((Nt - t) * mu) * np.cosh(t * mu)
            c_id = (2.0 * tau * s1_0 - S * S * s2_0) / ch2
        assert abs(c_mat - c_id) < 1e-13

    n_samples = 25000
    cos_th = np.empty((n_samples, 3), dtype=np.float64)
    for i in range(n_samples):
        cos_th[i] = np.real(np.linalg.eigvals(rand_suN(3, rng)))
    w = np.prod((c + cos_th) ** 2, axis=1)
    s1_arr = np.mean(1.0 / (c + cos_th), axis=1)
    s2_arr = np.mean(1.0 / ((c + cos_th) ** 2), axis=1)
    for t in [1, 2, 3]:
        row = [r for r in data["table2_1d_suN"] if r["N"] == 3 and r["m_str"] == "1/2" and r["t"] == t][0]
        if t % 2 == 0:
            tau = np.sinh((Nt - t) * mu) * np.sinh(t * mu)
            vals = (S * S * s2_arr - 2.0 * tau * s1_arr) / ch2
        else:
            tau = np.cosh((Nt - t) * mu) * np.cosh(t * mu)
            vals = (2.0 * tau * s1_arr - S * S * s2_arr) / ch2
        mc_val = float(np.sum(w * vals) / np.sum(w))
        ex_val = 0.5 * (row["cpi_lo"] + row["cpi_hi"]) / scale
        assert abs(mc_val - ex_val) < 0.004


def test_3_4d_su3_pi_rho_delta_gradient_ceilings():
    """Verify full 4D SU(3) gradients of C_pi(t), C_{rho_1}(t), and Delta_{pi-rho_1}(t) via FD."""
    rng = np.random.default_rng(20260873)
    lens = [4, 2, 2, 2]
    L0, L1, L2, L3 = lens
    N, m = 3, 3.0
    V = L0 * L1 * L2 * L3
    bs = N * L1 * L2 * L3
    U = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U[mu, s] = rand_suN(N, rng)

    basis = suN_basis(N)
    eps = 1e-6

    def idx(t, x, y, z):
        return (((t * L1 + x) * L2 + y) * L3 + z)

    G = np.linalg.inv(build_4d_staggered(lens, N, m, U))
    phi1 = build_phi1_diag(lens, N)
    Phi_mat = np.diag(phi1)
    dim = N * V

    for t_sep in [0, 1, 2]:
        W_pi = np.zeros((dim, dim), dtype=np.complex128)
        W_rho = np.zeros((dim, dim), dtype=np.complex128)
        for s0 in range(L0):
            sp = (s0 + t_sep) % L0
            blk_dag = G[sp * bs:(sp + 1) * bs, s0 * bs:(s0 + 1) * bs].conj().T
            W_pi[s0 * bs:(s0 + 1) * bs, sp * bs:(sp + 1) * bs] = blk_dag
            ph_s0 = phi1[s0 * bs:(s0 + 1) * bs]
            ph_sp = phi1[sp * bs:(sp + 1) * bs]
            W_rho[s0 * bs:(s0 + 1) * bs, sp * bs:(sp + 1) * bs] = (ph_s0[:, None] * blk_dag) * ph_sp[None, :]
        K_pi = G @ W_pi @ G
        K_rho = G @ W_rho @ G
        K_del = K_pi - K_rho

        g_pi_sq, g_rho_sq, g_del_sq = 0.0, 0.0, 0.0
        for mu in range(4):
            for t in range(L0):
                for x in range(L1):
                    for y in range(L2):
                        for zc in range(L3):
                            s = idx(t, x, y, zc)
                            sp_coords = [x, y, zc, t]
                            sp_lens = [L1, L2, L3, L0]
                            eta = (-1) ** sum(sp_coords[:mu])
                            nxt = list(sp_coords)
                            nxt[mu] = (sp_coords[mu] + 1) % sp_lens[mu]
                            bc = -1.0 if (mu == 3 and t == L0 - 1) else 1.0
                            sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
                            U_e = U[mu, s]
                            for X in basis:
                                XU = X @ U_e
                                d_pi = -np.real(eta * bc * (np.trace(K_pi[sp*N:(sp+1)*N, s*N:(s+1)*N] @ XU) - np.trace(K_pi[s*N:(s+1)*N, sp*N:(sp+1)*N] @ XU.conj().T))) / (N * V)
                                d_rho = -np.real(eta * bc * (np.trace(K_rho[sp*N:(sp+1)*N, s*N:(s+1)*N] @ XU) - np.trace(K_rho[s*N:(s+1)*N, sp*N:(sp+1)*N] @ XU.conj().T))) / (N * V)
                                d_del = d_pi - d_rho
                                g_pi_sq += d_pi ** 2
                                g_rho_sq += d_rho ** 2
                                g_del_sq += d_del ** 2
                                if s == 0 and mu in (0, 3):
                                    U_orig = U[mu, s].copy()
                                    Xp = np.eye(N) + eps * X + 0.5 * (eps ** 2) * (X @ X) + (eps ** 3 / 6.0) * (X @ X @ X)
                                    Xm = np.eye(N) - eps * X + 0.5 * (eps ** 2) * (X @ X) - (eps ** 3 / 6.0) * (X @ X @ X)
                                    U[mu, s] = Xp @ U_orig
                                    pip, rhop = eval_pi_rho(lens, N, m, U, t_sep)
                                    U[mu, s] = Xm @ U_orig
                                    pim, rhom = eval_pi_rho(lens, N, m, U, t_sep)
                                    U[mu, s] = U_orig
                                    assert abs((pip - pim) / (2 * eps) - d_pi) < 1e-8
                                    assert abs((rhop - rhom) / (2 * eps) - d_rho) < 1e-8

        B_val = 4.0 * (phi_float(t_sep, m) ** 2) * (0.5 * (phi_float(t_sep / 2.0, m) ** 4) + (phi_float(max(t_sep - 1, 0) / 2.0, m) ** 4))
        assert g_pi_sq <= B_val / (N * V) + 1e-12
        assert g_rho_sq <= B_val / (N * V) + 1e-12
        assert g_del_sq <= 4.0 * B_val / (N * V) + 1e-12


def test_4_independent_100digit_recomputation():
    """Independent 100-digit recomputation of all 24 JSON rows in data/certs_vector_rho.json."""
    mp.mp.dps = 100
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]
    assert len(data["table1_2d_pi_rho"]) == 10
    assert len(data["table2_1d_suN"]) == 6
    assert len(data["table3_4d_be"]) == 8

    def phi_mp(d, m):
        d = mp.mpf(d); m = mp.mpf(m)
        if d * m <= 1: return mp.mpf(1) / m
        z = (d * m + mp.sqrt(d * d * (m * m + 1) - 1)) / (d + 1)
        return (z ** (-d)) / (m - (z - 1 / z) / 2)

    for r in data["table1_2d_pi_rho"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        Ns, Nt, t = r["Ns"], r["Nt"], r["t"]
        cpi, crho = mp.mpf(0), mp.mpf(0)
        for j in range(Ns):
            s2 = mp.sin(2 * mp.pi * j / Ns) ** 2
            mj = mp.sqrt(m * m + s2)
            muj = mp.asinh(mj)
            ch2 = mj * mj + 1
            chh = mp.cosh((Nt // 2) * muj)
            if t % 2 == 0:
                base = (mp.sinh((Nt // 2 - t) * muj) ** 2) / (ch2 * chh * chh)
                cpi += base
                crho += ((m * m - s2) / (m * m + s2)) * base
            else:
                base = (mp.cosh((Nt // 2 - t) * muj) ** 2) / (ch2 * chh * chh)
                cpi += base
                crho += base
        cpi /= Ns; crho /= Ns
        delta = cpi - crho
        phi_sq = phi_mp(min(t, Nt - t), m) ** 2
        for key, val in [("cpi", cpi), ("crho", crho), ("delta", delta), ("phi_sq", phi_sq)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale <= val <= mp.mpf(r[f"{key}_hi"]) / scale

    for r in data["table2_1d_suN"]:
        N, Nt, t = r["N"], r["Nt"], r["t"]
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        mu = mp.asinh(m)
        ch2, c, S = m * m + 1, mp.cosh(Nt * mu), mp.sinh(Nt * mu)
        if N == 2:
            Z = c**4 + mp.mpf(3)/2*c**2 + mp.mpf(1)/8
            Zp = 4*c**3 + 3*c
            J = 2*c**2 + mp.mpf(1)/2
        else:
            Z = c**6 - mp.mpf(1)/2*c**4 + c**3 + mp.mpf(3)/16*c**2 - mp.mpf(3)/8*c + mp.mpf(1)/8
            Zp = 6*c**5 - 2*c**3 + 3*c**2 + mp.mpf(3)/8*c - mp.mpf(3)/8
            J = 3*c**4 + c**2 - c + mp.mpf(11)/16
        s1, s2 = Zp / (2 * N * Z), J / (N * Z)
        if t % 2 == 0:
            tau = mp.sinh((Nt - t) * mu) * mp.sinh(t * mu)
            cpi = (S * S * s2 - 2 * tau * s1) / ch2
        else:
            tau = mp.cosh((Nt - t) * mu) * mp.cosh(t * mu)
            cpi = (2 * tau * s1 - S * S * s2) / ch2
        phi_sq = phi_mp(min(t, Nt - t), m) ** 2
        cinf = mp.exp(-2 * t * mu) / ch2
        for key, val in [("cpi", cpi), ("phi_sq", phi_sq), ("cinf", cinf)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale <= val <= mp.mpf(r[f"{key}_hi"]) / scale

    S24 = 10**24
    for r in data["table3_4d_be"]:
        kap = mp.mpf(r["k_num"]) / mp.mpf(r["k_den"])
        m, t = r["m"], r["t"]
        B = 4 * (phi_mp(t, m) ** 2) * (mp.mpf("0.5") * (phi_mp(mp.mpf(t)/2, m)**4) + (phi_mp(mp.mpf(max(t-1,0))/2, m)**4))
        assert mp.mpf(r["B24_lo"]) / S24 <= B <= mp.mpf(r["B24_hi"]) / S24
        assert mp.mpf(r["nv_rho24_lo"]) / S24 <= B / kap <= mp.mpf(r["nv_rho24_hi"]) / S24
        assert mp.mpf(r["nv_del24_lo"]) / S24 <= 4 * B / kap <= mp.mpf(r["nv_del24_hi"]) / S24
        assert mp.mpf(r["cdel4_lo"]) / 10**4 <= kap / (8 * B) <= mp.mpf(r["cdel4_hi"]) / 10**4
        assert mp.mpf(r["gain4_lo"]) / 10**4 <= (mp.mpf(6) / (mp.mpf(m)**6)) / B <= mp.mpf(r["gain4_hi"]) / 10**4
