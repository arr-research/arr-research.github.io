"""
Independent 4-test verification suite for YM-89 (ARR-2026-4KD9JT8Z049YBTE3):
  1. test_1_4d_su3_sum_rule_and_chiral_static_magnetic_bounds:
     Verifies m*Sigma + sigma_sp + eps_F = 1, reality, uniform bounds |eps_F| <= min(1, 1/(2m)),
     and chiral m = 0 static 3D SU(3) magnetic-sector upper/lower bounds on eps_F and sigma_sp.
  2. test_2_2d_qgp_matrix_inversion_and_1d_su3_haar_mc:
     Direct 2D staggered matrix inversion (including m = 0!) matching Table 1 to < 1e-11,
     direct 1D anti-periodic inversion, and 25k Haar SU(3) MC matching Table 2.
  3. test_3_4d_su3_eps_and_anisotropy_fd_gradients:
     Central finite-difference verification (< 1e-8) of full 4D SU(3) Riemannian gradients of
     eps_F(U) and A_F(U), confirming Theorem 4.1 ceilings B_eps/(NV) and B_A/(NV).
  4. test_4_independent_100digit_recomputation:
     Independent 100-digit recomputation of all 24 JSON rows.
"""

import json
import os
from fractions import Fraction
import numpy as np
import mpmath as mp

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_qgp_pressure.json")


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
            X = np.zeros((N, N), dtype=np.complex128); X[a, b] = 1.0 / np.sqrt(2.0); X[b, a] = -1.0 / np.sqrt(2.0)
            basis.append(X)
            Y = np.zeros((N, N), dtype=np.complex128); Y[a, b] = 1j / np.sqrt(2.0); Y[b, a] = 1j / np.sqrt(2.0)
            basis.append(Y)
    for k in range(1, N):
        H = np.zeros((N, N), dtype=np.complex128)
        for j in range(k):
            H[j, j] = 1.0
        H[k, k] = -float(k)
        H *= 1j / np.sqrt(k * (k + 1.0))
        basis.append(H)
    return basis


def build_4d_parts(lens, N, m, U):
    L0, L1, L2, L3 = lens
    V = L0 * L1 * L2 * L3
    dim = N * V
    Dsp = np.zeros((dim, dim), dtype=np.complex128)
    Dt = np.zeros((dim, dim), dtype=np.complex128)

    def idx(t, x, y, z):
        return (((t * L1 + x) * L2 + y) * L3 + z)

    for t in range(L0):
        for x in range(L1):
            for y in range(L2):
                for z in range(L3):
                    s = idx(t, x, y, z)
                    sc = [x, y, z, t]; sl = [L1, L2, L3, L0]
                    for mu in range(4):
                        eta = (-1) ** sum(sc[:mu])
                        nxt = list(sc); nxt[mu] = (sc[mu] + 1) % sl[mu]
                        bc = -1.0 if (mu == 3 and t == L0 - 1) else 1.0
                        sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
                        blk = 0.5 * eta * bc * U[mu, s]
                        if mu < 3:
                            Dsp[s * N:(s + 1) * N, sp * N:(sp + 1) * N] += blk
                            Dsp[sp * N:(sp + 1) * N, s * N:(s + 1) * N] -= blk.conj().T
                        else:
                            Dt[s * N:(s + 1) * N, sp * N:(sp + 1) * N] += blk
                            Dt[sp * N:(sp + 1) * N, s * N:(s + 1) * N] -= blk.conj().T
    return m * np.eye(dim, dtype=np.complex128) + Dsp + Dt, Dsp, Dt


def test_1_4d_su3_sum_rule_and_chiral_static_magnetic_bounds():
    rng = np.random.default_rng(20260891)
    lens = [4, 2, 2, 2]
    L0, L1, L2, L3 = lens
    N = 3
    V = L0 * L1 * L2 * L3

    # General 4D SU(3) at m = 1.5
    U = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U[mu, s] = rand_suN(N, rng)
    m = 1.5
    D, Dsp, Dt = build_4d_parts(lens, N, m, U)
    G = np.linalg.inv(D)
    tr_e = np.trace(Dt @ G) / (N * V)
    tr_s = np.trace(Dsp @ G) / (N * V)
    sig = float(np.real(np.trace(G)) / (N * V))
    assert abs(np.imag(tr_e)) < 1e-13 and abs(np.imag(tr_s)) < 1e-13
    eps_f, sig_sp = float(np.real(tr_e)), float(np.real(tr_s))
    assert abs(m * sig + sig_sp + eps_f - 1.0) < 1e-13
    assert abs(eps_f) <= min(1.0, 0.5 / m) + 1e-13
    assert 0.0 <= 1.0 - m * sig <= 16.0 / (m * m + 16.0) + 1e-13

    # Static 3D magnetic sector at exact chiral limit m = 0!
    def idx(t, x, y, z):
        return (((t * L1 + x) * L2 + y) * L3 + z)

    U_st = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(3):
        for x in range(L1):
            for y in range(L2):
                for z in range(L3):
                    u0 = rand_suN(N, rng)
                    for t in range(L0):
                        U_st[mu, idx(t, x, y, z)] = u0
    for s in range(V):
        U_st[3, s] = np.eye(N, dtype=np.complex128)
    D0, Dsp0, Dt0 = build_4d_parts(lens, N, 0.0, U_st)
    G0 = np.linalg.inv(D0)
    eps0 = float(np.real(np.trace(Dt0 @ G0)) / (N * V))
    sp0 = float(np.real(np.trace(Dsp0 @ G0)) / (N * V))
    lb0 = float(np.mean([np.sin((2 * r + 1) * np.pi / L0)**2 / (9.0 + np.sin((2 * r + 1) * np.pi / L0)**2) for r in range(L0)]))
    assert abs(eps0 + sp0 - 1.0) < 1e-13
    assert lb0 - 1e-13 <= eps0 <= 1.0 + 1e-13
    assert sp0 >= -1e-13


def test_2_2d_qgp_matrix_inversion_and_1d_su3_haar_mc():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]

    for row in data["table1_2d_qgp"]:
        Ns, Nt = row["Ns"], row["Nt"]
        if Ns > 8:
            continue
        m = row["m_num"] / row["m_den"]
        V = Ns * Nt
        Dsp = np.zeros((V, V), dtype=np.complex128)
        Dt = np.zeros((V, V), dtype=np.complex128)
        for x in range(Ns):
            for t in range(Nt):
                s = x * Nt + t
                sx = ((x + 1) % Ns) * Nt + t
                Dsp[s, sx] += 0.5; Dsp[sx, s] -= 0.5
                st = x * Nt + ((t + 1) % Nt)
                eta2 = (-1) ** x
                bc = -1.0 if t == Nt - 1 else 1.0
                Dt[s, st] += 0.5 * eta2 * bc; Dt[st, s] -= 0.5 * eta2 * bc
        G = np.linalg.inv(m * np.eye(V, dtype=np.complex128) + Dsp + Dt)
        eps_num = float(np.real(np.trace(Dt @ G)) / V)
        sp_num = float(np.real(np.trace(Dsp @ G)) / V)
        af_num = eps_num - sp_num
        assert abs(eps_num - 0.5 * (row["eps_lo"] + row["eps_hi"]) / scale) < 1e-11
        assert abs(sp_num - 0.5 * (row["sp_lo"] + row["sp_hi"]) / scale) < 1e-11
        assert abs(af_num - 0.5 * (row["af_lo"] + row["af_hi"]) / scale) < 1e-11

    # 1D anti-periodic SU(3) direct inversion + 25k Haar MC
    rng = np.random.default_rng(20260892)
    Nt, m = 4, 0.5
    mu = np.arcsinh(m)
    c, S = np.cosh(Nt * mu), np.sinh(Nt * mu)
    W0 = rand_suN(3, rng)
    Dt1 = np.zeros((3 * Nt, 3 * Nt), dtype=np.complex128)
    for t in range(Nt):
        Ul = -W0 if t == Nt - 1 else np.eye(3, dtype=np.complex128)
        tp = (t + 1) % Nt
        Dt1[3 * t:3 * (t + 1), 3 * tp:3 * (tp + 1)] += 0.5 * Ul
        Dt1[3 * tp:3 * (tp + 1), 3 * t:3 * (t + 1)] -= 0.5 * Ul.conj().T
    G1 = np.linalg.inv(m * np.eye(3 * Nt, dtype=np.complex128) + Dt1)
    eps1_mat = float(np.real(np.trace(Dt1 @ G1)) / (3 * Nt))
    cos_th0 = np.real(np.linalg.eigvals(W0))
    eps1_id = 1.0 - (m * S / np.sqrt(m * m + 1.0)) * float(np.mean(1.0 / (c + cos_th0)))
    assert abs(eps1_mat - eps1_id) < 1e-13

    n_samples = 25000
    cos_th = np.empty((n_samples, 3), dtype=np.float64)
    for i in range(n_samples):
        cos_th[i] = np.real(np.linalg.eigvals(rand_suN(3, rng)))
    w = np.prod((c + cos_th) ** 2, axis=1)
    s1_arr = np.mean(1.0 / (c + cos_th), axis=1)
    mc_eps = float(np.sum(w * (1.0 - (m * S / np.sqrt(m * m + 1.0)) * s1_arr)) / np.sum(w))
    row = [r for r in data["table2_1d_suN"] if r["N"] == 3 and r["m_str"] == "1/2" and r["Nt"] == 4][0]
    assert abs(mc_eps - 0.5 * (row["eps_lo"] + row["eps_hi"]) / scale) < 0.004


def test_3_4d_su3_eps_and_anisotropy_fd_gradients():
    rng = np.random.default_rng(20260893)
    lens = [4, 2, 2, 2]
    L0, L1, L2, L3 = lens
    N, m = 3, 2.0
    V = L0 * L1 * L2 * L3
    U = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U[mu, s] = rand_suN(N, rng)

    D, Dsp, Dt = build_4d_parts(lens, N, m, U)
    G = np.linalg.inv(D)
    Ke = G @ Dt @ G
    Ka = G @ (Dt - (1.0 / 3.0) * Dsp) @ G
    basis = suN_basis(N)
    eps_fd = 1e-6

    def idx(t, x, y, z):
        return (((t * L1 + x) * L2 + y) * L3 + z)

    ge_sq, ga_sq = 0.0, 0.0
    for mu in range(4):
        for t in range(L0):
            for x in range(L1):
                for y in range(L2):
                    for zc in range(L3):
                        s = idx(t, x, y, zc)
                        sc = [x, y, zc, t]; sl = [L1, L2, L3, L0]
                        eta = (-1) ** sum(sc[:mu])
                        nxt = list(sc); nxt[mu] = (sc[mu] + 1) % sl[mu]
                        bc = -1.0 if (mu == 3 and t == L0 - 1) else 1.0
                        sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
                        Ue = U[mu, s]
                        Me = (G - Ke) if mu == 3 else (-Ke)
                        Ma = (G - Ka) if mu == 3 else (-(1.0 / 3.0) * G - Ka)
                        for X in basis:
                            de = 0.5 * eta * bc * np.real(np.trace(Me[sp * N:(sp + 1) * N, s * N:(s + 1) * N] @ X @ Ue + Me[s * N:(s + 1) * N, sp * N:(sp + 1) * N] @ Ue.conj().T @ X)) / (N * V)
                            da = 0.5 * eta * bc * np.real(np.trace(Ma[sp * N:(sp + 1) * N, s * N:(s + 1) * N] @ X @ Ue + Ma[s * N:(s + 1) * N, sp * N:(sp + 1) * N] @ Ue.conj().T @ X)) / (N * V)
                            ge_sq += de ** 2
                            ga_sq += da ** 2
                            if s == 0 and mu in (0, 3):
                                Uo = U[mu, s].copy()
                                Xp = np.eye(N) + eps_fd * X + 0.5 * eps_fd**2 * (X @ X) + (eps_fd**3 / 6.0) * (X @ X @ X)
                                Xm = np.eye(N) - eps_fd * X + 0.5 * eps_fd**2 * (X @ X) - (eps_fd**3 / 6.0) * (X @ X @ X)
                                U[mu, s] = Xp @ Uo; Dp, Dspp, Dtp = build_4d_parts(lens, N, m, U); Gp = np.linalg.inv(Dp)
                                ep = float(np.real(np.trace(Dtp @ Gp)) / (N * V)); ap = ep - float(np.real(np.trace(Dspp @ Gp)) / (3 * N * V))
                                U[mu, s] = Xm @ Uo; Dm, Dspm, Dtm = build_4d_parts(lens, N, m, U); Gm = np.linalg.inv(Dm)
                                em = float(np.real(np.trace(Dtm @ Gm)) / (N * V)); am = em - float(np.real(np.trace(Dspm @ Gm)) / (3 * N * V))
                                U[mu, s] = Uo
                                assert abs((ep - em) / (2 * eps_fd) - de) < 1e-8
                                assert abs((ap - am) / (2 * eps_fd) - da) < 1e-8

    b_eps = (m * m + 2 * m + 2) / (2.0 * m ** 4)
    b_af = (5 * m * m + 24 * m + 36) / (9.0 * m ** 4)
    assert ge_sq <= b_eps / (N * V) + 1e-12
    assert ga_sq <= b_af / (N * V) + 1e-12


def test_4_independent_100digit_recomputation():
    mp.mp.dps = 100
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]
    assert len(data["table1_2d_qgp"]) == 10
    assert len(data["table2_1d_suN"]) == 6
    assert len(data["table3_4d_be"]) == 8

    for r in data["table1_2d_qgp"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        Ns, Nt = r["Ns"], r["Nt"]
        eps, sp = mp.mpf(0), mp.mpf(0)
        for j in range(Ns):
            s2 = mp.sin(2 * mp.pi * j / Ns) ** 2
            mj2 = m * m + s2
            if mj2 < mp.mpf("1e-80"):
                eps += 1
            else:
                mj = mp.sqrt(mj2)
                th = mp.tanh((Nt / mp.mpf(2)) * mp.asinh(mj)) / mp.sqrt(mj2 + 1)
                eps += 1 - mj * th
                sp += (s2 / mj) * th
        eps /= Ns; sp /= Ns; af = eps - sp
        lb = sum(mp.sin((2 * k + 1) * mp.pi / Nt)**2 / (m * m + 1 + mp.sin((2 * k + 1) * mp.pi / Nt)**2) for k in range(Nt)) / Nt
        for key, val in [("eps", eps), ("sp", sp), ("af", af), ("lb", lb)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale - mp.mpf("1e-90") <= val <= mp.mpf(r[f"{key}_hi"]) / scale + mp.mpf("1e-90")

    for r in data["table2_1d_suN"]:
        N, Nt = r["N"], r["Nt"]
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        mu = mp.asinh(m)
        c, S = mp.cosh(Nt * mu), mp.sinh(Nt * mu)
        if N == 2:
            Z = c**4 + mp.mpf(3)/2*c**2 + mp.mpf(1)/8
            Zp = 4*c**3 + 3*c
        else:
            Z = c**6 - mp.mpf(1)/2*c**4 + c**3 + mp.mpf(3)/16*c**2 - mp.mpf(3)/8*c + mp.mpf(1)/8
            Zp = 6*c**5 - 2*c**3 + 3*c**2 + mp.mpf(3)/8*c - mp.mpf(3)/8
        s1 = Zp / (2 * N * Z)
        eps = 1 - (m * S / mp.sqrt(m * m + 1)) * s1
        einf = 1 - m / mp.sqrt(m * m + 1)
        ep = (mp.mpf(2) ** (2 * N)) * Z * mp.exp(-2 * N * Nt * mu)
        for key, val in [("eps", eps), ("inf", einf), ("ep", ep)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale <= val <= mp.mpf(r[f"{key}_hi"]) / scale

    for r in data["table3_4d_be"]:
        N, Nf, m = r["N"], r["Nf"], r["m"]
        kap = Fraction(N) * (Fraction(1, 2) - Fraction(24, 100)) - Fraction(Nf * (m + 1), 2 * m * m)
        be = Fraction(m * m + 2 * m + 2, 2 * m ** 4)
        ba = Fraction(5 * m * m + 24 * m + 36, 9 * m ** 4)
        assert kap == Fraction(r["k_num"], r["k_den"])
        assert be == Fraction(r["be_num"], r["be_den"])
        assert ba == Fraction(r["ba_num"], r["ba_den"])
        assert Fraction(r["kappa_lo"], scale) <= kap
        assert be / kap <= Fraction(r["ve_hi"], scale)
        assert ba / kap <= Fraction(r["va_hi"], scale)
        assert Fraction(r["ce_lo"], scale) <= kap / (2 * be)
        assert Fraction(r["ca_lo"], scale) <= kap / (2 * ba)
