"""Four independent pytest cross-checks for YM-70 (ym-pion-decay-pcac-bounds):
1. Exact 4D SU(3) configuration-by-configuration matrix PCAC identity, correlator reality,
   GMOR sum rule, and unitary time-reflection symmetry R D(U) R^dag = D(U^T).
2. 200k-sample direct Haar Monte Carlo on 1D SU(2) Nf=2 (Nt=6) matching Table 1 plus
   exact SU(3) pointwise check of the 4|Nt Polyakov-loop blindness dichotomy across Nt=4,6,8,10.
3. Exact 4D SU(3) Riemannian gradient ceiling verification (||grad Sigma||^2 <= 1/(2NV m^4),
   ||grad C_PP(t)||^2 <= 2/(NV m^6), ||grad C_AP(t)||^2 <= (m^2+4)/(NV m^6)) on an even 4^4
   torus (V=256, N=2) and 4x2^3 SU(3) finite-difference check.
4. Independent 100-digit mpmath recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_pion_decay_pcac.json").read_text(encoding="utf-8"))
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


def test_1_exact_4d_pcac_and_time_reflection():
    """Verify exact matrix PCAC, correlator reality, GMOR sum rule, and unitary R on 4D SU(3)."""
    rng = np.random.default_rng(7001)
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

    def eps(c):
        return 1.0 if sum(c) % 2 == 0 else -1.0

    U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}
    UT = {}
    for i in range(V):
        x, y, z, t = coords(i)
        for mu in range(3):
            UT[(i, mu)] = U[(idx((x, y, z, (-t) % Nt)), mu)]
        UT[(i, 3)] = U[(idx((x, y, z, (-t - 1) % Nt)), 3)].conj().T

    m = 0.65

    def build(Ud):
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
        Es, As = [], []
        for t in range(Nt):
            Et = np.zeros((V * N, V * N), dtype=complex)
            At = np.zeros((V * N, V * N), dtype=complex)
            for i in range(V):
                c = coords(i)
                if c[3] == t:
                    ep = eps(c)
                    Et[i * N:(i + 1) * N, i * N:(i + 1) * N] = ep * np.eye(N)
                    cp = list(c); cp[3] = (cp[3] + 1) % Nt
                    j = idx(tuple(cp))
                    e3 = eta(c, 3); u = Ud[(i, 3)]
                    At[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e3 * ep * u
                    At[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e3 * ep * u.conj().T
            Es.append(Et); As.append(At)
        return D, Es, As

    D, Es, As = build(U)
    DT, EsT, AsT = build(UT)
    G = np.linalg.inv(D)

    # 1. Exact matrix PCAC identity
    for t in range(Nt):
        diff = (As[t] - As[(t - 1) % Nt]) - (Es[t] @ D + D @ Es[t] - 2.0 * m * Es[t])
        assert np.max(np.abs(diff)) < 1e-14

    # 2. Correlator reality, PCAC Ward identity, and GMOR sum rule
    Ns3 = Ns**3
    Sig0 = np.trace(Es[0] @ Es[0] @ G) / (N * Ns3)
    assert abs(Sig0.imag) < 1e-14 and 0 < Sig0.real <= 1.0 / m
    CPP = [np.trace(Es[t] @ G @ Es[0] @ G) / (N * Ns3) for t in range(Nt)]
    CAP = [np.trace(As[t] @ G @ Es[0] @ G) / (N * Ns3) for t in range(Nt)]
    for t in range(Nt):
        assert abs(CPP[t].imag) < 1e-14 and CPP[t].real >= 0.0
        assert abs(CAP[t].imag) < 1e-14
        lhs = CAP[t] - CAP[(t - 1) % Nt]
        rhs = (2.0 * Sig0 if t == 0 else 0.0) - 2.0 * m * CPP[t]
        assert abs(lhs - rhs) < 1e-13
    assert abs(m * sum(x.real for x in CPP) - Sig0.real) < 1e-13

    # 3. Exact unitary time-reflection operator R
    R = np.zeros((V * N, V * N), dtype=complex)
    for i in range(V):
        x, y, z, t = coords(i)
        j = idx((x, y, z, (-t) % Nt))
        R[i * N:(i + 1) * N, j * N:(j + 1) * N] = (1.0 if t % 2 == 0 else -1.0) * np.eye(N)
    assert np.max(np.abs(R @ D @ R.conj().T - DT)) < 1e-14
    for t in range(Nt):
        assert np.max(np.abs(R @ Es[t] @ R.conj().T - EsT[(-t) % Nt])) < 1e-14
        assert np.max(np.abs(R @ As[t] @ R.conj().T + AsT[(-t - 1) % Nt])) < 1e-14


def test_2_1d_su2_haar_mc_and_parity_dichotomy():
    """Verify Table 1 via 200k Haar MC on SU(2) Nf=2 and exact SU(3) Polyakov blindness for 4|Nt."""
    rng = np.random.default_rng(7002)
    # Sample 200,000 Haar-random SU(2) matrices via uniform S^3; cos(theta) = q_0
    n_mc = 200_000
    g = rng.normal(size=(n_mc, 4))
    cos_th = g[:, 0] / np.linalg.norm(g, axis=1)

    Nt = 6
    for row in CERTS["table1_1d_su2_nf2_mass_scan"][::3]:
        m = row["m_num"] / row["m_den"]
        mu = np.arcsinh(m)
        c = np.cosh(Nt * mu); s = np.sinh(Nt * mu); ch = np.cosh(mu)
        w = (c + cos_th) ** 4
        sig_th = s / (ch * (c + cos_th))
        iap_th = ((np.tanh(Nt * mu / 2.0) / ch) * sig_th
                  + 2.0 * m * m * (1.0 + c * cos_th) / (ch * ch * (c + cos_th) ** 2)) / (2.0 * m)
        sig_mc = float(np.sum(w * sig_th) / np.sum(w))
        iap_mc = float(np.sum(w * iap_th) / np.sum(w))
        sig_cert = 0.5 * (row["sig_lo"] + row["sig_hi"]) / SCALE
        iap_cert = 0.5 * (row["iap_lo"] + row["iap_hi"]) / SCALE
        assert abs(sig_mc - sig_cert) < 4e-3, f"m={m}: {sig_mc} vs {sig_cert}"
        assert abs(iap_mc - iap_cert) < 6e-3, f"m={m}: {iap_mc} vs {iap_cert}"

    # Verify exact SU(3) Polyakov-loop blindness for Nt in {4, 8} and exact parity remainder for {6, 10}
    for Nt_chk in [4, 6, 8, 10]:
        m = 0.25
        mu = np.arcsinh(m); c = np.cosh(Nt_chk * mu); s = np.sinh(Nt_chk * mu); ch = np.cosh(mu)
        U3 = rand_su(rng, 3)
        evals = np.linalg.eigvals(U3)
        ths = np.angle(evals)
        sig_avg = 0.0; iap_avg = 0.0
        for th in ths:
            D1 = np.zeros((Nt_chk, Nt_chk), dtype=complex)
            for t in range(Nt_chk):
                D1[t, t] = m
                tp = (t + 1) % Nt_chk
                u = -np.exp(1j * th) if t == Nt_chk - 1 else 1.0
                D1[t, tp] += 0.5 * u
                D1[tp, t] -= 0.5 * np.conj(u)
            G1 = np.linalg.inv(D1)
            sig_avg += np.trace(G1).real / (3.0 * Nt_chk)
            iap_avg += m * sum(min(t, Nt_chk - t) * abs(G1[t, 0]) ** 2 for t in range(Nt_chk)) / 3.0
        if Nt_chk % 4 == 0:
            assert abs((2.0 * m * iap_avg / sig_avg) - np.tanh(Nt_chk * mu / 2.0) / ch) < 1e-12
        else:
            rem = sum(2 * m * m * (1 + c * np.cos(th)) / (ch * ch * (c + np.cos(th)) ** 2) for th in ths) / 3.0
            assert abs(2.0 * m * iap_avg - ((np.tanh(Nt_chk * mu / 2.0) / ch) * sig_avg + rem)) < 1e-12


def test_3_4d_riemannian_gradient_ceilings():
    """Verify exact 4D Riemannian gradient ceilings on an even 4^4 SU(2) torus (V=256)
    and cross-check analytic derivatives against central finite differences on 4D SU(3)."""
    rng = np.random.default_rng(7003)

    def check_lattice(Nt: int, Ns: int, N: int, m: float, fd_links: int = 0):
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

        def eps(c):
            return 1.0 if sum(c) % 2 == 0 else -1.0

        U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}

        def eval_obs(Ud):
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
            G = np.linalg.inv(D)
            sig = np.trace(G).real / (N * V)
            # Slice blocks
            t_idx = [np.array([i * N + a for i in range(V) if coords(i)[3] == t for a in range(N)]) for t in range(Nt)]
            eps_vec = np.array([eps(coords(i)) for i in range(V) for _ in range(N)])
            # C_PP_avg(t=1) = (1/(NV)) sum_s Tr(E_{s+1} G E_s G)
            cpp1 = 0.0
            for s in range(Nt):
                sp = (s + 1) % Nt
                G_sp_s = G[np.ix_(t_idx[sp], t_idx[s])]
                cpp1 += float(np.sum(np.abs(G_sp_s) ** 2))
            cpp1 /= (N * V)
            # C_AP_avg(t=0) = (1/(NV)) sum_s Tr(A_s G E_s G)
            cap0 = 0.0
            for i in range(V):
                c = coords(i); ep = eps(c); e3 = eta(c, 3); s = c[3]
                cp = list(c); cp[3] = (cp[3] + 1) % Nt; j = idx(tuple(cp))
                u = Ud[(i, 3)]
                # (G E_s G)_{j, i} = sum_{k in slice s} G_{j,k} eps(k) G_{k,i}
                G_j_s = G[j * N:(j + 1) * N, t_idx[s]]
                G_s_i = G[t_idx[s], i * N:(i + 1) * N]
                GEG_ji = (G_j_s * eps_vec[t_idx[s]]) @ G_s_i
                G_i_s = G[i * N:(i + 1) * N, t_idx[s]]
                G_s_j = G[t_idx[s], j * N:(j + 1) * N]
                GEG_ij = (G_i_s * eps_vec[t_idx[s]]) @ G_s_j
                cap0 += 0.5 * e3 * ep * (np.trace(u @ GEG_ji) - np.trace(u.conj().T @ GEG_ij)).real
            cap0 /= (N * V)
            return sig, cpp1, cap0, D, G

        sig0, cpp1_0, cap0_0, D, G = eval_obs(U)
        basis = su_basis(N)

        # Analytic exact gradients for all 4V links!
        G2 = G @ G
        Es = []
        As = []
        for t in range(Nt):
            Et = np.zeros((V * N, V * N), dtype=complex)
            At = np.zeros((V * N, V * N), dtype=complex)
            for i in range(V):
                c = coords(i)
                if c[3] == t:
                    ep = eps(c)
                    Et[i * N:(i + 1) * N, i * N:(i + 1) * N] = ep * np.eye(N)
                    cp = list(c); cp[3] = (cp[3] + 1) % Nt; j = idx(tuple(cp))
                    e3 = eta(c, 3); u = U[(i, 3)]
                    At[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e3 * ep * u
                    At[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e3 * ep * u.conj().T
            Es.append(Et); As.append(At)

        M_cpp1 = sum(G @ Es[s] @ G @ Es[(s + 1) % Nt] @ G + G @ Es[(s + 1) % Nt] @ G @ Es[s] @ G for s in range(Nt))
        M_cap0 = sum(G @ Es[s] @ G @ As[s] @ G + G @ As[s] @ G @ Es[s] @ G for s in range(Nt))
        GEGs = [G @ Es[s] @ G for s in range(Nt)]

        g2_sig = 0.0; g2_cpp1 = 0.0; g2_cap0 = 0.0
        for i in range(V):
            c = coords(i); ep = eps(c); s = c[3]
            for mu in range(4):
                cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                e = eta(c, mu); u = U[(i, mu)]
                for T in basis:
                    d_sig = -0.5 * e * (np.trace(G2[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                        + np.trace(G2[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    d_cpp = -0.5 * e * (np.trace(M_cpp1[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                        + np.trace(M_cpp1[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    d_cap = -0.5 * e * (np.trace(M_cap0[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                        + np.trace(M_cap0[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    if mu == 3:
                        d_cap += 0.5 * e * ep * (np.trace(GEGs[s][j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                                 + np.trace(GEGs[s][i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    g2_sig += d_sig * d_sig
                    g2_cpp1 += d_cpp * d_cpp
                    g2_cap0 += d_cap * d_cap

                    # Finite-difference spot check
                    if fd_links > 0 and i == 0 and mu in (0, 3) and T is basis[0]:
                        h = 1e-6
                        Up = dict(U); Um = dict(U)
                        ep_m = np.eye(N) + h * (1j * T) - 0.5 * h * h * (T @ T)
                        em_m = np.eye(N) - h * (1j * T) - 0.5 * h * h * (T @ T)
                        Up[(i, mu)] = u @ ep_m; Um[(i, mu)] = u @ em_m
                        sp, cp_p, ap_p, _, _ = eval_obs(Up)
                        sm, cp_m, ap_m, _, _ = eval_obs(Um)
                        assert abs((sp - sm) / (2 * h) - d_sig) < 1e-7
                        assert abs((cp_p - cp_m) / (2 * h) - d_cpp) < 1e-7
                        assert abs((ap_p - ap_m) / (2 * h) - d_cap) < 1e-7

        assert g2_sig <= 1.0 / (2.0 * N * V * m**4)
        assert g2_cpp1 <= 2.0 / (N * V * m**6)
        assert g2_cap0 <= (m * m + 4.0) / (N * V * m**6)

    # Full 4^4 even torus SU(2) (V=256, N_tau=N_s=4 >= 4 even)
    check_lattice(Nt=4, Ns=4, N=2, m=1.3, fd_links=0)
    # 4D SU(3) with central finite-difference spot check
    check_lattice(Nt=4, Ns=2, N=3, m=1.2, fd_links=2)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath precision."""
    mp.mp.dps = 100

    def eval_1d_mp(Nt: int, m_f: Fraction, Nf: int):
        m = mp.mpf(m_f.numerator) / mp.mpf(m_f.denominator)
        mu = mp.asinh(m)
        c = mp.cosh(Nt * mu); s = mp.sinh(Nt * mu); ch = mp.cosh(mu)
        if Nf == 1:
            Z = c**2 + mp.mpf(1) / 4
            sig = s * c / (ch * Z)
        else:
            Z = c**4 + mp.mpf(3) / 2 * c**2 + mp.mpf(1) / 8
            sig = s * c * (c**2 + mp.mpf(3) / 4) / (ch * Z)
        # Use exact master identity!
        if Nt % 4 == 0:
            iap = (mp.tanh(Nt * mu / 2) / ch) * sig / (2 * m)
        else:
            # Exact integral of (1 + c*cos)/(c + cos)^2 against (2/pi) sin^2 (c+cos)^{2 Nf}:
            # For Nf=1: integral of (1 + c*cos) * (2/pi) sin^2 = 1.
            # For Nf=2: integral of (1 + c*cos)*(c + cos)^2 * (2/pi) sin^2
            #         = integral of (c^2 + (2c + c^3)cos + (1 + 2c^2)cos^2 + c cos^3) = c^2 + (1 + 2c^2)/4 = (6c^2 + 1)/4!
            rem_num = mp.mpf(1) if Nf == 1 else (6 * c**2 + 1) / 4
            rem = (2 * m**2 / (ch**2 * Z)) * rem_num
            iap = ((mp.tanh(Nt * mu / 2) / ch) * sig + rem) / (2 * m)
        rg = 2 * m * iap / sig
        fpi2 = 2 * m * iap**2 / sig
        return sig, iap, rg, fpi2

    for r in CERTS["table1_1d_su2_nf2_mass_scan"]:
        sig, iap, rg, fpi2 = eval_1d_mp(6, Fraction(r["m_num"], r["m_den"]), 2)
        assert r["sig_lo"] <= sig * SCALE <= r["sig_hi"]
        assert r["iap_lo"] <= iap * SCALE <= r["iap_hi"]
        assert r["rg_lo"] <= rg * SCALE <= r["rg_hi"]
        assert r["fpi2_lo"] <= fpi2 * SCALE <= r["fpi2_hi"]

    for r in CERTS["table2_1d_su2_sea_quark_screening"]:
        s1, _, rg1, _ = eval_1d_mp(r["Nt"], Fraction(1, 4), 1)
        s2, _, rg2, _ = eval_1d_mp(r["Nt"], Fraction(1, 4), 2)
        assert r["sig_nf1_lo"] <= s1 * SCALE <= r["sig_nf1_hi"]
        assert r["sig_nf2_lo"] <= s2 * SCALE <= r["sig_nf2_hi"]
        assert r["ratio_sig_lo"] <= (s2 / s1) * SCALE <= r["ratio_sig_hi"]
        assert r["rg_nf1_lo"] <= rg1 * SCALE <= r["rg_nf1_hi"]
        assert r["rg_nf2_lo"] <= rg2 * SCALE <= r["rg_nf2_hi"]

    for r in CERTS["table3_4d_qcd_bakry_emery"]:
        N, m = r["N"], r["m"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m + 1, m * m)
        assert r["kappa_lo"] <= kap * SCALE < r["kappa_lo"] + 1
        assert (Fraction(1, 2 * N * m**4) / kap) * SCALE <= r["var_sig_hi"]
        assert (Fraction(2, N * m**6) / kap) * SCALE <= r["var_pp_hi"]
        assert (Fraction(m * m + 4, N * m**6) / kap) * SCALE <= r["var_ap_hi"]
        assert r["c_ap_lo"] <= (Fraction(N * m**6, 2 * (m * m + 4)) * kap) * SCALE
