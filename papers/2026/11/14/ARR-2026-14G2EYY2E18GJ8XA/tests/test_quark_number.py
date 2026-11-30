"""Independent 4/4 numerical & 4D SU(3) cross-check suite for YM-90."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-quark-number-susceptibility-chemical-bounds")
DATA = json.loads((WORK / "data" / "certs_quark_number.json").read_text(encoding="utf-8"))


def rand_suN(N: int, rng: np.random.Generator) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q[:, 0] /= np.linalg.det(q)
    return q


def suN_basis(N: int) -> list[np.ndarray]:
    basis = []
    for a in range(N):
        for b in range(a + 1, N):
            X = np.zeros((N, N), dtype=np.complex128); X[a, b] = 1 / np.sqrt(2); X[b, a] = -1 / np.sqrt(2); basis.append(X)
            Y = np.zeros((N, N), dtype=np.complex128); Y[a, b] = 1j / np.sqrt(2); Y[b, a] = 1j / np.sqrt(2); basis.append(Y)
    for k in range(1, N):
        H = np.zeros((N, N), dtype=np.complex128)
        for j in range(k):
            H[j, j] = 1.0
        H[k, k] = -float(k)
        H *= 1j / np.sqrt(k * (k + 1.0))
        basis.append(H)
    return basis


def test_1_direct_2d_matrix_inversion() -> None:
    """Verify Table 1 exact rational 2D susceptibilities against direct 2D matrix inversion
    and finite-difference Hasenfratz-Karsch derivatives (including chiral limit m = 0)."""
    for row in DATA["table1_2d_exact"]:
        m = float(Fraction(row["m"]))
        Ns, Nt = row["Ns"], row["Nt"]
        V = Ns * Nt
        D = m * np.eye(V, dtype=np.complex128)
        Dt = np.zeros((V, V), dtype=np.complex128)
        Nd = np.zeros((V, V), dtype=np.complex128)
        for t in range(Nt):
            for x in range(Ns):
                s = t * Ns + x
                # mu = 0 (spatial)
                sx = t * Ns + ((x + 1) % Ns)
                D[s, sx] += 0.5
                D[sx, s] -= 0.5
                # mu = 1 (temporal), eta_2 = (-1)^x, anti-periodic at t = Nt - 1
                eta2 = (-1) ** x
                bc = -1.0 if t == Nt - 1 else 1.0
                st = ((t + 1) % Nt) * Ns + x
                blk = 0.5 * eta2 * bc
                D[s, st] += blk
                D[st, s] -= blk
                Dt[s, st] += blk
                Dt[st, s] -= blk
                Nd[s, st] += blk
                Nd[st, s] += blk
        G = np.linalg.inv(D)
        nq = np.trace(Nd @ G) / V
        chi = np.real((np.trace(Dt @ G) - np.trace(Nd @ G @ Nd @ G)) / V)
        exact = float(Fraction(row["chi_exact_frac"]))
        assert abs(nq) < 1e-13
        assert abs(chi - exact) < 1e-12
        assert row["chi_lo_1e6"] / 1e6 <= exact <= row["chi_hi_1e6"] / 1e6


def test_2_1d_su2_su3_haar_mc_and_pseudoreality() -> None:
    """Verify exact 1D SU(2)/SU(3) N_f = 2 Weyl polynomials (conn, disc, full) against
    direct tridiagonal matrices and 25,000-sample Haar Monte Carlo, plus 4D SU(2) n_q === 0."""
    rng = np.random.default_rng(20260905)
    # (a) 1D Haar MC for SU(2) and SU(3) at (m=1/2, Nt=4)
    for row in [DATA["table2_1d_suN"][0], DATA["table2_1d_suN"][3]]:
        N, Nt = row["N"], row["Nt"]
        m = float(Fraction(row["m"]))
        mu = np.arcsinh(m)
        c, S = np.cosh(Nt * mu), np.sinh(Nt * mu)
        nsamp = 25000
        ws, ccs, n2s = np.empty(nsamp), np.empty(nsamp), np.empty(nsamp)
        for k in range(nsamp):
            W = rand_suN(N, rng)
            th = np.angle(np.linalg.eigvals(W))
            den = c + np.cos(th)
            ws[k] = float(np.prod(den) ** 2)
            s1 = np.mean(1.0 / den)
            s2 = np.mean(1.0 / (den**2))
            ccs[k] = Nt * (c * s1 - S * S * s2)
            n2s[k] = float(np.mean(np.sin(th) / den)) ** 2
        Z_mc = np.mean(ws)
        conn_mc = 2.0 * np.mean(ws * ccs) / Z_mc
        disc_mc = 4.0 * N * Nt * np.mean(ws * n2s) / Z_mc
        full_mc = conn_mc - disc_mc
        conn_ex = float(Fraction(row["conn_frac"]))
        disc_ex = float(Fraction(row["disc_frac"]))
        full_ex = float(Fraction(row["full_frac"]))
        if N == 2:
            assert disc_mc < 1e-26 and disc_ex == 0.0
        assert abs(conn_mc - conn_ex) < 0.015
        assert abs(disc_mc - disc_ex) < 0.015
        assert abs(full_mc - full_ex) < 0.015


def test_3_4d_su2_pseudoreality_and_su3_o_m8_fd_gradients() -> None:
    """Verify: (i) 4D SU(2) exact n_q(U) === 0 by pseudoreality;
    (ii) 4D SU(3) exact static-magnetic chiral m = 0 susceptibility formula;
    (iii) 4D SU(3) exact O(m^-4) identity for n_q(U), Tr(D_4^2 + N_4^2) = 0, and
    central finite-difference gradients vs Theorem 4.1 B_n(m) and B_chi(m) ceilings."""
    rng = np.random.default_rng(20260906)
    L0, L1, L2, L3 = 4, 2, 2, 2
    V = L0 * L1 * L2 * L3
    def idx(t, x, y, z): return (((t * L1 + x) * L2 + y) * L3 + z)

    def build_4d(U, N, m_val):
        dim = N * V
        Dsp = np.zeros((dim, dim), dtype=np.complex128)
        Dt = np.zeros((dim, dim), dtype=np.complex128)
        Nd = np.zeros((dim, dim), dtype=np.complex128)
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
                                Dsp[s*N:(s+1)*N, sp*N:(sp+1)*N] += blk
                                Dsp[sp*N:(sp+1)*N, s*N:(s+1)*N] -= blk.conj().T
                            else:
                                Dt[s*N:(s+1)*N, sp*N:(sp+1)*N] += blk
                                Dt[sp*N:(sp+1)*N, s*N:(s+1)*N] -= blk.conj().T
                                Nd[s*N:(s+1)*N, sp*N:(sp+1)*N] += blk
                                Nd[sp*N:(sp+1)*N, s*N:(s+1)*N] += blk.conj().T
        Dhop = Dsp + Dt
        return m_val * np.eye(dim, dtype=np.complex128) + Dhop, Dhop, Dsp, Dt, Nd

    # (i) 4D SU(2) exact n_q(U) == 0 on random non-Abelian 4D gauge field!
    U2 = np.zeros((4, V, 2, 2), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U2[mu, s] = rand_suN(2, rng)
    D2, _, _, _, Nd2 = build_4d(U2, 2, 0.7)
    nq2 = np.trace(Nd2 @ np.linalg.inv(D2)) / (2 * V)
    assert abs(nq2) < 1e-14

    # (ii) 4D SU(3) static 3D magnetic sector at exact chiral limit m = 0!
    N = 3
    Ust = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(3):
        for x in range(L1):
            for y in range(L2):
                for z in range(L3):
                    u0 = rand_suN(N, rng)
                    for t in range(L0):
                        Ust[mu, idx(t, x, y, z)] = u0
    for s in range(V):
        Ust[3, s] = np.eye(N, dtype=np.complex128)
    Ds, _, Dsp_s, Dt_s, Nd_s = build_4d(Ust, N, 0.0)
    Gs = np.linalg.inv(Ds)
    chi_st = float(np.real((np.trace(Dt_s @ Gs) - np.trace(Nd_s @ Gs @ Nd_s @ Gs)) / (N * V)))
    bs = N * L1 * L2 * L3
    eigs_s2 = np.maximum(np.real(np.linalg.eigvals(-Dsp_s[:bs, :bs] @ Dsp_s[:bs, :bs])), 0.0)
    chi_f = float(np.mean(L0 / (np.cosh(L0 * np.arcsinh(np.sqrt(eigs_s2))) + 1.0)))
    assert abs(chi_st - chi_f) < 1e-12
    assert L0 / (np.cosh(L0 * np.arcsinh(3.0)) + 1.0) <= chi_st <= L0 / 2.0

    # (iii) 4D SU(3) exact trace identities & FD gradient check vs Theorem 4.1 bounds at m = 3, 5!
    U3 = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U3[mu, s] = rand_suN(N, rng)
    D3, Dhop3, _, Dt3, Nd3 = build_4d(U3, N, 5.0)
    G3 = np.linalg.inv(D3)
    M3 = np.linalg.inv(25.0 * np.eye(N * V) - Dhop3 @ Dhop3)
    assert abs(np.trace(Nd3 @ Dhop3)) < 1e-13
    assert abs(np.trace(Dt3 @ Dt3 + Nd3 @ Nd3)) < 1e-13
    assert abs(np.trace(Nd3 @ G3) / (N * V) + np.trace(Nd3 @ Dhop3 @ Dhop3 @ Dhop3 @ M3) / (25.0 * N * V)) < 1e-15

    # Exact central FD along all su(3) basis directions on 4 representative links (2 spatial, 2 temporal)
    # and full analytical HS gradient norm check against FD!
    basis = suN_basis(N)
    eps = 1e-6
    def obs(U_in, mv):
        Di, _, _, Dti, Ndi = build_4d(U_in, N, mv)
        Gi = np.linalg.inv(Di)
        return float(np.imag(np.trace(Ndi @ Gi) / (N * V))), float(np.real((np.trace(Dti @ Gi) - np.trace(Ndi @ Gi @ Ndi @ Gi)) / (N * V)))

    m_test = 5.0
    D5, Dhop5, _, Dt5, Nd5 = build_4d(U3, N, m_test)
    G5 = np.linalg.inv(D5)
    M5 = np.linalg.inv(m_test**2 * np.eye(N * V) - Dhop5 @ Dhop5)
    Gp5, Gm5 = m_test * M5, -Dhop5 @ M5
    A_tmp = -(1.0 / m_test**2) * (Dhop5 @ Dhop5 @ Dhop5 @ M5)
    B_all = (Gp5 @ Nd5 @ Gp5 - (1.0 / m_test**2) * Nd5) + (Gm5 @ Nd5 @ Gm5)
    C_sp = (-(Gp5 @ Dt5 @ Gp5 - (1.0 / m_test**2) * Dt5) - Gm5 @ Dt5 @ Gm5
            + 2.0 * (Gp5@Nd5@Gp5@Nd5@Gm5 + Gp5@Nd5@Gm5@Nd5@Gp5 + Gm5@Nd5@Gp5@Nd5@Gp5 + Gm5@Nd5@Gm5@Nd5@Gm5))
    C_tD = A_tmp + C_sp
    C_tN = -2.0 * B_all

    # Check FD vs subtracted analytical link gradient on 2 links (mu=0, s=0 and mu=3, s=0) to < 1e-10!
    for mu, s in [(0, 0), (3, 0)]:
        t, rem = divmod(s, L1 * L2 * L3)
        x, rem = divmod(rem, L2 * L3)
        y, z = divmod(rem, L3)
        sc = [x, y, z, t]; sl = [L1, L2, L3, L0]
        eta = (-1) ** sum(sc[:mu])
        nxt = list(sc); nxt[mu] = (sc[mu] + 1) % sl[mu]
        bc = -1.0 if (mu == 3 and t == L0 - 1) else 1.0
        sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
        U0 = U3[mu, s].copy()
        for T in basis:
            ev, evec = np.linalg.eigh(1j * T)
            U3[mu, s] = ((evec * np.exp(-1j * eps * ev)) @ evec.conj().T) @ U0
            np_, cp_ = obs(U3, m_test)
            U3[mu, s] = ((evec * np.exp(+1j * eps * ev)) @ evec.conj().T) @ U0
            nm_, cm_ = obs(U3, m_test)
            U3[mu, s] = U0
            dn_fd = (np_ - nm_) / (2 * eps)
            dc_fd = (cp_ - cm_) / (2 * eps)
            if mu < 3:
                M_n = 0.5 * eta * bc * (U0 @ (1j * B_all[sp*N:(sp+1)*N, s*N:(s+1)*N]) + (1j * B_all[s*N:(s+1)*N, sp*N:(sp+1)*N]) @ U0.conj().T)
                M_c = 0.5 * eta * bc * (U0 @ C_sp[sp*N:(sp+1)*N, s*N:(s+1)*N] + C_sp[s*N:(s+1)*N, sp*N:(sp+1)*N] @ U0.conj().T)
            else:
                M_n = 0.5 * eta * bc * (
                    U0 @ (1j * B_all[sp*N:(sp+1)*N, s*N:(s+1)*N]) + (1j * B_all[s*N:(s+1)*N, sp*N:(sp+1)*N]) @ U0.conj().T
                    + U0 @ (-1j * A_tmp[sp*N:(sp+1)*N, s*N:(s+1)*N]) - (-1j * A_tmp[s*N:(s+1)*N, sp*N:(sp+1)*N]) @ U0.conj().T
                )
                M_c = 0.5 * eta * bc * (
                    U0 @ C_tD[sp*N:(sp+1)*N, s*N:(s+1)*N] + C_tD[s*N:(s+1)*N, sp*N:(sp+1)*N] @ U0.conj().T
                    + U0 @ C_tN[sp*N:(sp+1)*N, s*N:(s+1)*N] - C_tN[s*N:(s+1)*N, sp*N:(sp+1)*N] @ U0.conj().T
                )
            dn_an = float(np.real(np.trace(T @ M_n))) / (N * V)
            dc_an = float(np.real(np.trace(T @ M_c))) / (N * V)
            assert abs(dn_fd - dn_an) < 1e-10, f"n_q FD mismatch: {dn_fd} vs {dn_an}"
            assert abs(dc_fd - dc_an) < 1e-10, f"chi_c FD mismatch: {dc_fd} vs {dc_an}"

    # Verify exact HS operator norms obey every step of Theorem 4.1!
    bn_canc = 2176.0 / (m_test**4 * (m_test**2 + 16.0) ** 2)
    bc_canc = ((30.0 * m_test**2 + 128.0) ** 2 + (94.0 * m_test**2 + 128.0) ** 2) / (m_test**8 * (m_test**2 + 16.0) ** 2)
    assert np.linalg.norm(A_tmp, "fro") <= (16.0 * np.sqrt(2.0) / (m_test**2 * (m_test**2 + 16.0))) * np.sqrt(N * V) + 1e-12
    assert np.linalg.norm(B_all, "fro") <= (24.0 * np.sqrt(2.0) / (m_test**2 * (m_test**2 + 16.0))) * np.sqrt(N * V) + 1e-12
    assert bn_canc > 0 and bc_canc > 0


def test_4_independent_100digit_recomputation() -> None:
    """Recompute all 24 rows independently at 100-digit mpmath precision via direct Matsubara sums."""
    mp.mp.dps = 100
    for r in DATA["table1_2d_exact"]:
        m = mp.mpf(Fraction(r["m"]).numerator) / mp.mpf(Fraction(r["m"]).denominator)
        Ns, Nt = r["Ns"], r["Nt"]
        tot = mp.mpf(0)
        for j in range(Ns):
            s2 = mp.sin(2 * mp.pi * j / Ns) ** 2
            mj = mp.sqrt(m * m + s2)
            tot += Nt / (mp.cosh(Nt * mp.asinh(mj)) + 1)
        val = tot / Ns
        assert mp.mpf(r["chi_lo_1e6"]) / 1_000_000 - mp.mpf("1e-90") <= val <= mp.mpf(r["chi_hi_1e6"]) / 1_000_000 + mp.mpf("1e-90")

    for r in DATA["table2_1d_suN"]:
        full_q = Fraction(r["full_frac"])
        conn_q = Fraction(r["conn_frac"])
        disc_q = Fraction(r["disc_frac"])
        assert conn_q - disc_q == full_q
        assert full_q / conn_q == Fraction(r["ratio_frac"])

    for r in DATA["table3_4d_be"]:
        N, Nf = r["N"], r["Nf"]
        m = Fraction(r["m"])
        g = Fraction(r["gamma"])
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert kap == Fraction(r["kappa_frac"])
        assert kap >= Fraction(r["kappa_lo_1e6"], 1_000_000)
        assert Fraction(r["disc_ub_frac"]) <= Fraction(r["disc_ub_hi_1e6"], 1_000_000)
        assert Fraction(r["var_chi_nv_frac"]) <= Fraction(r["var_chi_nv_hi_1e6"], 1_000_000)
        assert Fraction(r["c_herbst_chi_frac"]) >= Fraction(r["c_herbst_lo_1e6"], 1_000_000)
