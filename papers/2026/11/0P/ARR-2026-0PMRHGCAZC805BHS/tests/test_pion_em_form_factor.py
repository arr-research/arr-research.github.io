"""Four independent pytest cross-checks for YM-71 (ym-pion-em-form-factor-bounds):
1. Exact 4D SU(3) conserved vector-current matrix identity V_d(t) - V_d(t-1) = [P_t, D(U)],
   exact piecewise-constant 3-point pion EM correlator C_{PV_d P}(tf, tJ) with exact jump
   Q_+ - Q_- = C_PP(tf; U), exact constancy of C_{VV}(t; U) on 1 <= t <= Nt-1, exact tadpole
   cancellation, and exact unitary time-reflection R V_d(t) R^dag = -V_d(-t-1).
2. 200k-sample direct Haar MC on 1D SU(2) (Nt=6, Nf=0,1,2) matching Table 1 across all four
   ordering regimes plus exact algebraic crossing checks at c01 and c12.
3. Exact 4D Riemannian gradient ceilings ||grad C_VV_hat(t)||^2 <= (2m^2+1)/(NV m^6) and
   ||grad C_PVP_hat(tf, tJ)||^2 <= (m^2+4)/(NV m^8) on an even 4^4 torus plus 4D SU(3)
   central finite-difference spot checks.
4. Independent 100-digit mpmath + exact Fraction recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_pion_em_form_factor.json").read_text(encoding="utf-8"))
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


def test_1_exact_4d_vector_ward_and_3pt_plateau():
    """Verify 4D SU(3) vector conservation, 3-pt EM plateau jump, C_VV constancy, and tadpole cancellation."""
    rng = np.random.default_rng(7101)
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

    m = 0.7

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
        Ps, Es, Vs, Ks = [], [], [], []
        for t in range(Nt):
            Pt = np.zeros((V * N, V * N), dtype=complex)
            Et = np.zeros((V * N, V * N), dtype=complex)
            Vt = np.zeros((V * N, V * N), dtype=complex)
            Kt = np.zeros((V * N, V * N), dtype=complex)
            for i in range(V):
                c = coords(i)
                if c[3] == t:
                    Pt[i * N:(i + 1) * N, i * N:(i + 1) * N] = np.eye(N)
                    Et[i * N:(i + 1) * N, i * N:(i + 1) * N] = eps(c) * np.eye(N)
                    cp = list(c); cp[3] = (cp[3] + 1) % Nt; j = idx(tuple(cp))
                    e3 = eta(c, 3); u = Ud[(i, 3)]
                    Vt[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e3 * u
                    Vt[j * N:(j + 1) * N, i * N:(i + 1) * N] += 0.5 * e3 * u.conj().T
                    Kt[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e3 * u
                    Kt[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e3 * u.conj().T
            Ps.append(Pt); Es.append(Et); Vs.append(Vt); Ks.append(Kt)
        return D, Ps, Es, Vs, Ks

    D, Ps, Es, Vs, Ks = build(U)
    DT, _, _, VsT, _ = build(UT)
    G = np.linalg.inv(D)
    Ns3 = Ns**3

    # 1. Exact vector conservation matrix identity & V_4(t)^2 = (1/4)(P_t + P_{t+1})
    for t in range(Nt):
        assert np.max(np.abs((Vs[t] - Vs[(t - 1) % Nt]) - (Ps[t] @ D - D @ Ps[t]))) < 1e-14
        assert np.max(np.abs(Vs[t] @ Vs[t] - 0.25 * (Ps[t] + Ps[(t + 1) % Nt]))) < 1e-14

    # 2. Exact piecewise-constant 3-point pion EM correlator and jump Q_+ - Q_- = C_PP(tf)
    for tf in [1, 2, 3]:
        cpp = np.trace(Es[tf] @ G @ Es[0] @ G) / (N * Ns3)
        c3 = [np.trace(Es[tf] @ G @ Vs[tJ] @ G @ Es[0] @ G) / (N * Ns3) for tJ in range(Nt)]
        for tJ in range(tf):
            assert abs(c3[tJ] - c3[0]) < 1e-13
        for tJ in range(tf, Nt):
            assert abs(c3[tJ] - c3[tf]) < 1e-13
        assert abs((c3[0] - c3[tf]) - cpp) < 1e-13

    # 3. Exact C_VV constancy on 1..Nt-1 and exact tadpole cancellation
    cvv = [-np.trace(Vs[t] @ G @ Vs[0] @ G) / (N * Ns3) for t in range(Nt)]
    tad = np.trace(Ks[0] @ G) / (N * Ns3)
    for t in range(Nt):
        assert abs(cvv[t].imag) < 1e-14
    for t in range(1, Nt):
        assert abs(cvv[t] - cvv[1]) < 1e-13
    assert abs((tad + sum(cvv)) - Nt * cvv[1]) < 1e-13

    # 4. Exact unitary time-reflection R
    R = np.zeros((V * N, V * N), dtype=complex)
    for i in range(V):
        x, y, z, t = coords(i)
        j = idx((x, y, z, (-t) % Nt))
        R[i * N:(i + 1) * N, j * N:(j + 1) * N] = (1.0 if t % 2 == 0 else -1.0) * np.eye(N)
    assert np.max(np.abs(R @ D @ R.conj().T - DT)) < 1e-14
    for t in range(Nt):
        assert np.max(np.abs(R @ Vs[t] @ R.conj().T + VsT[(-t - 1) % Nt])) < 1e-14


def test_2_1d_su2_haar_mc_and_order_reversal():
    """Verify Table 1 via 200k Haar MC on SU(2) across all 4 regimes and exact crossing thresholds."""
    rng = np.random.default_rng(7102)
    n_mc = 200_000
    g = rng.normal(size=(n_mc, 4))
    cos_th = g[:, 0] / np.linalg.norm(g, axis=1)

    Nt = 6
    # Check one row from each of the 4 ordering regimes: idx 0 (1/20), 2 (1/10), 3 (3/25), 5 (4/25)
    for idx_r in [0, 2, 3, 5]:
        row = CERTS["table1_1d_su2_susceptibility_reversal"][idx_r]
        m = row["m_num"] / row["m_den"]
        c = np.cosh(Nt * np.arcsinh(m))
        obs = (1.0 + c * cos_th) / (c + cos_th) ** 2
        for Nf, key in [(0, "chi0"), (1, "chi1"), (2, "chi2")]:
            w = (c + cos_th) ** (2 * Nf)
            mc = float(np.sum(w * obs) / np.sum(w))
            cert = 0.5 * (row[f"{key}_lo"] + row[f"{key}_hi"]) / SCALE
            assert abs(mc - cert) < 6e-3, f"m={m} Nf={Nf}: {mc} vs {cert}"

    # Verify exact algebraic crossings c01 and c12
    c01 = np.sqrt(2.0 + np.sqrt(13.0)) / 2.0
    c12 = np.sqrt((7.0 + np.sqrt(57.0)) / 8.0)
    assert abs(2.0 * (c01 - np.sqrt(c01**2 - 1.0)) ** 2 - 1.0 / (c01**2 + 0.25)) < 1e-14
    assert abs(1.0 / (c12**2 + 0.25) - (6.0 * c12**2 + 1.0) / (4.0 * (c12**4 + 1.5 * c12**2 + 0.125))) < 1e-14


def test_3_4d_riemannian_gradient_ceilings():
    """Verify ||grad C_VV_hat(t)||^2 <= (2m^2+1)/(NV m^6) and ||grad C_PVP_hat(tf,tJ)||^2 <= (m^2+4)/(NV m^8)."""
    rng = np.random.default_rng(7103)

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

        def eps(c):
            return 1.0 if sum(c) % 2 == 0 else -1.0

        U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}

        def build_and_eval(Ud):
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
            Es, Vs = [], []
            for t in range(Nt):
                Et = np.zeros((V * N, V * N), dtype=complex)
                Vt = np.zeros((V * N, V * N), dtype=complex)
                for i in range(V):
                    c = coords(i)
                    if c[3] == t:
                        Et[i * N:(i + 1) * N, i * N:(i + 1) * N] = eps(c) * np.eye(N)
                        cp = list(c); cp[3] = (cp[3] + 1) % Nt; j = idx(tuple(cp))
                        e3 = eta(c, 3); u = Ud[(i, 3)]
                        Vt[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e3 * u
                        Vt[j * N:(j + 1) * N, i * N:(i + 1) * N] += 0.5 * e3 * u.conj().T
                Es.append(Et); Vs.append(Vt)
            # C_VV_hat(t=1) and Re C_PVP_hat(tf=2, tJ=0)
            cvv1 = -sum(np.trace(Vs[(s + 1) % Nt] @ G @ Vs[s] @ G).real for s in range(Nt)) / (N * V)
            cpvp = sum(np.trace(Es[(s + 2) % Nt] @ G @ Vs[s] @ G @ Es[s] @ G).real for s in range(Nt)) / (N * V)
            return cvv1, cpvp, G, Es, Vs

        _, _, G, Es, Vs = build_and_eval(U)
        basis = su_basis(N)

        # Analytic resolvent matrices M_vv and M_pvp (for -1/(NV) Tr(M dD))
        M_vv = -sum(G @ Vs[s] @ G @ Vs[(s + 1) % Nt] @ G + G @ Vs[(s + 1) % Nt] @ G @ Vs[s] @ G for s in range(Nt))
        M_pvp = sum(
            G @ Es[s] @ G @ Es[(s + 2) % Nt] @ G @ Vs[s] @ G
            + G @ Vs[s] @ G @ Es[s] @ G @ Es[(s + 2) % Nt] @ G
            + G @ Es[(s + 2) % Nt] @ G @ Vs[s] @ G @ Es[s] @ G
            for s in range(Nt)
        )
        # Explicit temporal-link matrices for dV_4(r):
        # For C_VV_hat(1): -(1/(NV)) sum_s Tr(V_{s+1} G V_s G) -> dV_r couples to -(G V_{r-1} G + G V_{r+1} G)
        # For C_PVP_hat(2, 0): +(1/(NV)) sum_s Tr(E_{s+2} G V_s G E_s G) -> dV_r couples to +(G E_r G E_{r+2} G)
        K_vv = [-(G @ Vs[(r - 1) % Nt] @ G + G @ Vs[(r + 1) % Nt] @ G) for r in range(Nt)]
        K_pvp = [G @ Es[r] @ G @ Es[(r + 2) % Nt] @ G for r in range(Nt)]

        g2_vv = 0.0; g2_pvp = 0.0
        for i in range(V):
            c = coords(i); r = c[3]
            for mu in range(4):
                cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                e = eta(c, mu); u = U[(i, mu)]
                for T in basis:
                    # dD: +(1/2)*e*(|i><j| u iT + |j><i| iT u^dag)
                    # dV_4: +(1/2)*e*(|i><j| u iT - |j><i| iT u^dag) [since (u exp(iT))^dag = exp(-iT) u^dag]
                    dvv = -0.5 * e * (np.trace(M_vv[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                      + np.trace(M_vv[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    dpvp = -0.5 * e * (np.trace(M_pvp[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                       + np.trace(M_pvp[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    if mu == 3:
                        dvv += 0.5 * e * (np.trace(K_vv[r][j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                          - np.trace(K_vv[r][i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                        dpvp += 0.5 * e * (np.trace(K_pvp[r][j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                           - np.trace(K_pvp[r][i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / (N * V)
                    g2_vv += dvv * dvv
                    g2_pvp += dpvp * dpvp

                    if fd_check and i == 0 and mu in (0, 3) and T is basis[0]:
                        h = 1e-6
                        Up = dict(U); Um = dict(U)
                        ep_m = np.eye(N) + h * (1j * T) - 0.5 * h * h * (T @ T)
                        em_m = np.eye(N) - h * (1j * T) - 0.5 * h * h * (T @ T)
                        Up[(i, mu)] = u @ ep_m; Um[(i, mu)] = u @ em_m
                        vp, pp, _, _, _ = build_and_eval(Up)
                        vm, pm, _, _, _ = build_and_eval(Um)
                        assert abs((vp - vm) / (2 * h) - dvv) < 1e-7
                        assert abs((pp - pm) / (2 * h) - dpvp) < 1e-7

        assert g2_vv <= (2.0 * m * m + 1.0) / (N * V * m**6)
        assert g2_pvp <= (m * m + 4.0) / (N * V * m**8)

    # Full even 4^4 torus SU(2) (V=256) + 4D SU(3) with central finite-difference spot check
    check_lattice(Nt=4, Ns=4, N=2, m=1.3, fd_check=False)
    check_lattice(Nt=4, Ns=2, N=3, m=1.2, fd_check=True)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath + exact Fraction precision."""
    mp.mp.dps = 100

    for r in CERTS["table1_1d_su2_susceptibility_reversal"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        mu = mp.asinh(m)
        c = mp.cosh(6 * mu)
        x0 = 2 * mp.exp(-12 * mu)
        x1 = 1 / (c**2 + mp.mpf(1) / 4)
        x2 = (6 * c**2 + 1) / (4 * (c**4 + mp.mpf(3) / 2 * c**2 + mp.mpf(1) / 8))
        assert r["c_lo"] <= c * SCALE <= r["c_hi"]
        assert r["chi0_lo"] <= x0 * SCALE <= r["chi0_hi"]
        assert r["chi1_lo"] <= x1 * SCALE <= r["chi1_hi"]
        assert r["chi2_lo"] <= x2 * SCALE <= r["chi2_hi"]

    for r in CERTS["table2_all_nf_order_reversal"]:
        Nf = r["Nf"]
        chiral = Fraction(2 * (Nf + 1), 4 * Nf + 1)
        assert r["chiral_lo"] <= chiral * SCALE <= r["chiral_hi"]
        # Recompute Nf=0..3 via exact 200-pt Weyl quadrature check at m=1/4
        c = mp.cosh(6 * mp.asinh(mp.mpf(1) / 4))
        val_m2 = mp.quad(lambda th: (2 / mp.pi) * mp.sin(th)**2 * (1 + c * mp.cos(th)) * (c + mp.cos(th))**(2 * Nf - 2), [0, mp.pi]) / \
                 mp.quad(lambda th: (2 / mp.pi) * mp.sin(th)**2 * (c + mp.cos(th))**(2 * Nf), [0, mp.pi])
        assert r["m2_lo"] <= val_m2 * SCALE <= r["m2_hi"]

    for r in CERTS["table3_4d_qcd_bakry_emery"]:
        N, m = r["N"], r["m"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m + 1, m * m)
        assert r["kappa_lo"] <= kap * SCALE < r["kappa_lo"] + 1
        assert (Fraction(2 * m * m + 1, N * m**6) / kap) * SCALE <= r["var_vv_hi"]
        assert r["c_vv_lo"] <= (Fraction(N * m**6, 2 * (2 * m * m + 1)) * kap) * SCALE
        assert (Fraction(m * m + 4, N * m**8) / kap) * SCALE <= r["var_pvp_hi"]
        assert r["c_pvp_lo"] <= (Fraction(N * m**8, 2 * (m * m + 4)) * kap) * SCALE
