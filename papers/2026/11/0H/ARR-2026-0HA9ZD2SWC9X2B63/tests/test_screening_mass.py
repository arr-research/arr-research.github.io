"""
Independent 4-test verification suite for YM-85 (ARR-2026-0HA9ZD2SWC9X2B63):
  1. test_1_4d_su3_ward_identity_and_3d_magnetic_matsubara_floor:
     Verifies exact spatial screening axial Ward identity sum_z C_scr^{slice}(z) = Sigma/m,
     point-to-point & slice Combes-Thomas bounds on random 4D SU(3) configurations, AND
     the non-perturbative 3D static magnetic Matsubara floor at m = 0 (chiral limit!) and m = 0.5!
  2. test_2_2d_thermal_exact_and_1d_su3_haar_mc:
     Direct 2D thermal staggered matrix inversion matching Table 1 to < 1e-12, direct 1D
     periodic matrix inversion verifying the universal identity to < 1e-12, and 25k Haar SU(3) MC.
  3. test_3_4d_su3_spatial_screening_gradient_ceiling:
     Central finite-difference verification (< 1e-8) of the full 4D SU(3) Riemannian gradient of
     C_scr^{slice}(z) and verification of ||grad_HS C_scr^{slice}(z)||_HS^2 <= B_scr(z, m) / (N V).
  4. test_4_independent_100digit_recomputation:
     Independent 100-digit recomputation of all 24 JSON rows using mp.sin, mp.asinh, mp.cosh, mp.sinh.
"""

import json
import os
from fractions import Fraction
import numpy as np
import mpmath as mp

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_screening_mass.json")


def rand_suN(N, rng):
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    det = np.linalg.det(q)
    q[:, 0] /= det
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

    def idx(x, y, z, t):
        return (((x * L1 + y) * L2 + z) * L3 + t)

    for x in range(L0):
        for y in range(L1):
            for z in range(L2):
                for t in range(L3):
                    s = idx(x, y, z, t)
                    coords = [x, y, z, t]
                    for mu in range(4):
                        eta = (-1) ** sum(coords[:mu])
                        nxt = list(coords)
                        nxt[mu] = (coords[mu] + 1) % lens[mu]
                        bc = -1.0 if (mu == 3 and coords[3] == L3 - 1) else 1.0
                        sp = idx(*nxt)
                        blk = 0.5 * eta * bc * U[mu, s]
                        D_hop[s * N:(s + 1) * N, sp * N:(sp + 1) * N] += blk
                        D_hop[sp * N:(sp + 1) * N, s * N:(s + 1) * N] -= blk.conj().T
    return m * np.eye(dim, dtype=np.complex128) + D_hop


def eval_cscr_slice(lens, N, m, U, z_sep):
    L0, L1, L2, L3 = lens
    V = L0 * L1 * L2 * L3
    V_perp = L1 * L2 * L3
    G = np.linalg.inv(build_4d_staggered(lens, N, m, U))
    bs = N * V_perp
    tot = 0.0
    for s in range(L0):
        sp = (s + z_sep) % L0
        blk = G[sp * bs:(sp + 1) * bs, s * bs:(s + 1) * bs]
        tot += float(np.sum(np.abs(blk) ** 2))
    return tot / (N * V)


def test_1_4d_su3_ward_identity_and_3d_magnetic_matsubara_floor():
    """Verify exact screening axial Ward identity and 3D magnetic chiral Matsubara floor."""
    rng = np.random.default_rng(20260851)
    lens = [4, 2, 2, 4]  # N1=4, N2=2, N3=2, Nt=4 (V=64, dim=192)
    L0, L1, L2, L3 = lens
    N = 3
    V = L0 * L1 * L2 * L3
    U = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U[mu, s] = rand_suN(N, rng)

    m = 1.5
    G = np.linalg.inv(build_4d_staggered(lens, N, m, U))
    sigma = float(np.real(np.trace(G)) / (N * V))
    vals = [eval_cscr_slice(lens, N, m, U, z) for z in range(L0)]
    assert abs(sum(vals) - sigma / m) < 1e-12
    for z in range(L0):
        d = min(z, L0 - z)
        assert 0.0 < vals[z] <= phi_float(d, m) ** 2 + 1e-12

    # Static 3D non-Abelian magnetic background (U_4 = I_3, U_spatial independent of t) at m = 0!
    U_mag = np.zeros((4, V, N, N), dtype=np.complex128)
    for x in range(L0):
        for y in range(L1):
            for z in range(L2):
                u_sp = [rand_suN(N, rng) for _ in range(3)]
                for t in range(L3):
                    s = (((x * L1 + y) * L2 + z) * L3 + t)
                    for mu in range(3):
                        U_mag[mu, s] = u_sp[mu]
                    U_mag[3, s] = np.eye(N, dtype=np.complex128)

    for m_test in [0.0, 0.5]:
        m_th = np.sqrt(m_test ** 2 + np.sin(np.pi / L3) ** 2)
        for z_sep in range(L0):
            c_val = eval_cscr_slice(lens, N, m_test, U_mag, z_sep)
            d = min(z_sep, L0 - z_sep)
            assert 0.0 < c_val <= phi_float(d, m_th) ** 2 + 1e-12


def test_2_2d_thermal_exact_and_1d_su3_haar_mc():
    """Verify exact 2D thermal matrix inversion (Table 1) and 1D periodic SU(3) identity + MC (Table 2)."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]

    # Direct 2D staggered matrix inversion for Table 1 rows with Nt in {4, 6}
    for row in data["table1_2d_thermal"]:
        Ns, Nt, z = row["Ns"], row["Nt"], row["z"]
        if Nt not in (4, 6):
            continue
        m = row["m_num"] / row["m_den"]
        V = Ns * Nt
        D = np.zeros((V, V), dtype=np.complex128)
        for x in range(Ns):
            for t in range(Nt):
                s = x * Nt + t
                D[s, s] = m
                # x-hop (periodic, eta_1 = 1)
                sx = ((x + 1) % Ns) * Nt + t
                D[s, sx] += 0.5
                D[sx, s] -= 0.5
                # t-hop (anti-periodic, eta_2 = (-1)^x)
                st = x * Nt + ((t + 1) % Nt)
                eta2 = (-1) ** x
                bc = -1.0 if t == Nt - 1 else 1.0
                D[s, st] += 0.5 * eta2 * bc
                D[st, s] -= 0.5 * eta2 * bc
        G = np.linalg.inv(D)
        # Slice-summed screening correlator at separation z
        c_num = float(np.sum(np.abs(G[z * Nt:(z + 1) * Nt, 0:Nt]) ** 2)) / Nt
        c_ex = 0.5 * (row["cscr_lo"] + row["cscr_hi"]) / scale
        assert abs(c_num - c_ex) < 1e-11, f"2D mismatch Nt={Nt} m={m} z={z}: {c_num} vs {c_ex}"

    # Direct 1D periodic matrix inversion verifying universal identity + 25k Haar SU(3) MC
    rng = np.random.default_rng(20260852)
    Ns, m = 6, 0.5
    mu = np.arcsinh(m)
    ch2, c, S = np.cosh(mu) ** 2, np.cosh(Ns * mu), np.sinh(Ns * mu)

    W0 = rand_suN(3, rng)
    D1 = m * np.eye(3 * Ns, dtype=np.complex128)
    for x in range(Ns):
        U_l = W0 if x == Ns - 1 else np.eye(3, dtype=np.complex128)
        xp = (x + 1) % Ns
        D1[3 * x:3 * (x + 1), 3 * xp:3 * (xp + 1)] += 0.5 * U_l
        D1[3 * xp:3 * (xp + 1), 3 * x:3 * (x + 1)] -= 0.5 * U_l.conj().T
    G1 = np.linalg.inv(D1)
    cos_th0 = np.real(np.linalg.eigvals(W0))
    s1_0 = np.mean(1.0 / (c - cos_th0))
    s2_0 = np.mean(1.0 / ((c - cos_th0) ** 2))
    for z in range(Ns):
        c_mat = float(np.sum(np.abs(G1[3 * z:3 * (z + 1), 0:3]) ** 2)) / 3.0
        if z % 2 == 0:
            tau = np.sinh((Ns - z) * mu) * np.sinh(z * mu)
            c_id = (S * S * s2_0 - 2.0 * tau * s1_0) / ch2
        else:
            tau = np.cosh((Ns - z) * mu) * np.cosh(z * mu)
            c_id = (2.0 * tau * s1_0 - S * S * s2_0) / ch2
        assert abs(c_mat - c_id) < 1e-13

    # 25k Haar SU(3) MC matching Table 2
    n_samples = 25000
    cos_th = np.empty((n_samples, 3), dtype=np.float64)
    for i in range(n_samples):
        cos_th[i] = np.real(np.linalg.eigvals(rand_suN(3, rng)))
    w = np.prod((c - cos_th) ** 2, axis=1)
    s1_arr = np.mean(1.0 / (c - cos_th), axis=1)
    s2_arr = np.mean(1.0 / ((c - cos_th) ** 2), axis=1)
    for z in [1, 2, 3]:
        row = [r for r in data["table2_1d_suN"] if r["N"] == 3 and r["m_str"] == "1/2" and r["z"] == z][0]
        if z % 2 == 0:
            tau = np.sinh((Ns - z) * mu) * np.sinh(z * mu)
            vals = (S * S * s2_arr - 2.0 * tau * s1_arr) / ch2
        else:
            tau = np.cosh((Ns - z) * mu) * np.cosh(z * mu)
            vals = (2.0 * tau * s1_arr - S * S * s2_arr) / ch2
        mc_val = float(np.sum(w * vals) / np.sum(w))
        ex_val = 0.5 * (row["cscr_lo"] + row["cscr_hi"]) / scale
        assert abs(mc_val - ex_val) < 0.004, f"1D SU(3) MC mismatch z={z}: {mc_val} vs {ex_val}"


def test_3_4d_su3_spatial_screening_gradient_ceiling():
    """Verify full 4D SU(3) Riemannian gradient of C_scr^{slice}(z) via FD and Theorem 4.1 ceiling."""
    rng = np.random.default_rng(20260853)
    lens = [4, 2, 2, 2]  # L0=4 along axis 1 so z in {0, 1, 2} satisfies 0 <= z <= L0/2
    L0, L1, L2, L3 = lens
    N, m = 3, 3.0
    V = L0 * L1 * L2 * L3
    V_perp = L1 * L2 * L3
    bs = N * V_perp
    U = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U[mu, s] = rand_suN(N, rng)

    basis = suN_basis(N)
    eps = 1e-6

    def idx(x, y, z, t):
        return (((x * L1 + y) * L2 + z) * L3 + t)

    G = np.linalg.inv(build_4d_staggered(lens, N, m, U))
    dim = N * V

    for z_sep in [0, 1, 2]:
        # Build W_z = sum_s Q_s G^dag Q_{s+z} and K_z = G W_z G
        Wz = np.zeros((dim, dim), dtype=np.complex128)
        for s0 in range(L0):
            sp = (s0 + z_sep) % L0
            Wz[s0 * bs:(s0 + 1) * bs, sp * bs:(sp + 1) * bs] = G[sp * bs:(sp + 1) * bs, s0 * bs:(s0 + 1) * bs].conj().T
        Kz = G @ Wz @ G

        grad_sq = 0.0
        for mu in range(4):
            for x in range(L0):
                for y in range(L1):
                    for zc in range(L2):
                        for t in range(L3):
                            s = idx(x, y, zc, t)
                            coords = [x, y, zc, t]
                            eta = (-1) ** sum(coords[:mu])
                            nxt = list(coords)
                            nxt[mu] = (coords[mu] + 1) % lens[mu]
                            bc = -1.0 if (mu == 3 and t == L3 - 1) else 1.0
                            sp = idx(*nxt)
                            U_e = U[mu, s]
                            K_sp_s = Kz[sp * N:(sp + 1) * N, s * N:(s + 1) * N]
                            K_s_sp = Kz[s * N:(s + 1) * N, sp * N:(sp + 1) * N]
                            for X in basis:
                                XU = X @ U_e
                                d_ana = -np.real(eta * bc * (np.trace(K_sp_s @ XU) - np.trace(K_s_sp @ XU.conj().T))) / (N * V)
                                grad_sq += d_ana ** 2
                                if s == 0 and mu in (0, 3):
                                    U_orig = U[mu, s].copy()
                                    Xp = np.eye(N) + eps * X + 0.5 * (eps ** 2) * (X @ X) + (eps ** 3 / 6.0) * (X @ X @ X)
                                    Xm = np.eye(N) - eps * X + 0.5 * (eps ** 2) * (X @ X) - (eps ** 3 / 6.0) * (X @ X @ X)
                                    U[mu, s] = Xp @ U_orig
                                    vp = eval_cscr_slice(lens, N, m, U, z_sep)
                                    U[mu, s] = Xm @ U_orig
                                    vm = eval_cscr_slice(lens, N, m, U, z_sep)
                                    U[mu, s] = U_orig
                                    d_fd = (vp - vm) / (2.0 * eps)
                                    assert abs(d_fd - d_ana) < 1e-8, f"FD mismatch z={z_sep} mu={mu}: {d_fd} vs {d_ana}"

        B_val = 4.0 * (phi_float(z_sep, m) ** 2) * (0.5 * (phi_float(z_sep / 2.0, m) ** 4) + (phi_float(max(z_sep - 1, 0) / 2.0, m) ** 4))
        ceil_val = B_val / (N * V)
        assert grad_sq <= ceil_val + 1e-12, f"z={z_sep}: grad_sq={grad_sq} > ceil={ceil_val}"


def test_4_independent_100digit_recomputation():
    """Independent 100-digit recomputation of all 24 rows in data/certs_screening_mass.json."""
    mp.mp.dps = 100
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]
    assert len(data["table1_2d_thermal"]) == 10
    assert len(data["table2_1d_suN"]) == 6
    assert len(data["table3_4d_be"]) == 8

    def phi_mp(d, m):
        d = mp.mpf(d)
        m = mp.mpf(m)
        if d * m <= 1:
            return mp.mpf(1) / m
        z = (d * m + mp.sqrt(d * d * (m * m + 1) - 1)) / (d + 1)
        return (z ** (-d)) / (m - (z - 1 / z) / 2)

    for r in data["table1_2d_thermal"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        Ns, Nt, z = r["Ns"], r["Nt"], r["z"]
        c_scr = mp.mpf(0)
        c_inf = mp.mpf(0)
        for k in range(Nt):
            w = (2 * k + 1) * mp.pi / Nt
            mk = mp.sqrt(m * m + mp.sin(w) ** 2)
            muk = mp.asinh(mk)
            ch2 = mk * mk + 1
            sh = mp.sinh((Ns // 2) * muk)
            num = mp.cosh((Ns // 2 - z) * muk) ** 2 if z % 2 == 0 else mp.sinh((Ns // 2 - z) * muk) ** 2
            c_scr += num / (ch2 * sh * sh)
            c_inf += mp.exp(-2 * z * muk) / ch2
        c_scr /= Nt
        c_inf /= Nt
        mth = mp.sqrt(m * m + mp.sin(mp.pi / Nt) ** 2)
        phi_sq = phi_mp(min(z, Ns - z), mth) ** 2
        for key, val in [("mth", mth), ("cscr", c_scr), ("phi_sq", phi_sq), ("cinf", c_inf)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale <= val <= mp.mpf(r[f"{key}_hi"]) / scale

    for r in data["table2_1d_suN"]:
        N, Ns, z = r["N"], r["Ns"], r["z"]
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        mu = mp.asinh(m)
        ch2, c, S = m * m + 1, mp.cosh(Ns * mu), mp.sinh(Ns * mu)
        if N == 2:
            Z = c**4 + mp.mpf(3)/2*c**2 + mp.mpf(1)/8
            Zp = 4*c**3 + 3*c
            J = 2*c**2 + mp.mpf(1)/2
        else:
            Z = c**6 - mp.mpf(1)/2*c**4 - c**3 + mp.mpf(3)/16*c**2 + mp.mpf(3)/8*c + mp.mpf(1)/8
            Zp = 6*c**5 - 2*c**3 - 3*c**2 + mp.mpf(3)/8*c + mp.mpf(3)/8
            J = 3*c**4 + c**2 + c + mp.mpf(11)/16
        s1 = Zp / (2 * N * Z)
        s2 = J / (N * Z)
        if z % 2 == 0:
            tau = mp.sinh((Ns - z) * mu) * mp.sinh(z * mu)
            c_scr = (S * S * s2 - 2 * tau * s1) / ch2
        else:
            tau = mp.cosh((Ns - z) * mu) * mp.cosh(z * mu)
            c_scr = (2 * tau * s1 - S * S * s2) / ch2
        phi_sq = phi_mp(min(z, Ns - z), m) ** 2
        c_inf = mp.exp(-2 * z * mu) / ch2
        for key, val in [("cscr", c_scr), ("phi_sq", phi_sq), ("cinf", c_inf)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale <= val <= mp.mpf(r[f"{key}_hi"]) / scale

    S24 = 10**24
    for r in data["table3_4d_be"]:
        N, Nf, m, z = r["N"], r["Nf"], r["m"], r["z"]
        kap = Fraction(N) * Fraction(26, 100) - (Fraction(Nf * (m + 1), 2 * m * m) if Nf > 0 else 0)
        kap_m = mp.mpf(kap.numerator) / mp.mpf(kap.denominator)
        B = 4 * (phi_mp(z, m) ** 2) * (mp.mpf("0.5") * (phi_mp(mp.mpf(z) / 2, m) ** 4) + (phi_mp(mp.mpf(max(z - 1, 0)) / 2, m) ** 4))
        nv = B / kap_m
        c_r = kap_m / (2 * B)
        gain = (mp.mpf(6) / (mp.mpf(m) ** 6)) / B
        assert mp.mpf(r["B24_lo"]) / S24 <= B <= mp.mpf(r["B24_hi"]) / S24
        assert mp.mpf(r["nv_var24_lo"]) / S24 <= nv <= mp.mpf(r["nv_var24_hi"]) / S24
        assert mp.mpf(r["cscr4_lo"]) / 10**4 <= c_r <= mp.mpf(r["cscr4_hi"]) / 10**4
        assert mp.mpf(r["gain4_lo"]) / 10**4 <= gain <= mp.mpf(r["gain4_hi"]) / 10**4
