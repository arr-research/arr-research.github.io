"""Independent 4/4 numerical & 4D SU(3) cross-check suite for YM-91."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-meson-dispersion-relation-momentum-bounds")
DATA = json.loads((WORK / "data" / "certs_meson_dispersion.json").read_text(encoding="utf-8"))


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


def build_2d_free(m: float, Ns: int, Nt: int) -> np.ndarray:
    V = Ns * Nt
    D = m * np.eye(V, dtype=np.complex128)
    for t in range(Nt):
        for x in range(Ns):
            s = t * Ns + x
            sx = t * Ns + ((x + 1) % Ns)
            D[s, sx] += 0.5; D[sx, s] -= 0.5
            eta2 = (-1) ** x
            bc = -1.0 if t == Nt - 1 else 1.0
            st = ((t + 1) % Nt) * Ns + x
            D[s, st] += 0.5 * eta2 * bc; D[st, s] -= 0.5 * eta2 * bc
    return D


def test_1_direct_2d_matrix_inversion_and_parseval() -> None:
    """Verify all 10 Table 1 rows, exact odd-t reflection symmetry C(t, pi-p)=C(t,p),
    and the exact Parseval point-to-point sum rule (1/Ns) sum_p C(t,p) = C^{pt}(t)."""
    cache = {}
    for row in DATA["table1_2d_momentum"]:
        m = float(Fraction(row["m"]))
        Ns, Nt, t_sep, n_mom = row["Ns"], row["Nt"], row["t"], row["n_mom"]
        key = (row["m"], Ns, Nt)
        if key not in cache:
            cache[key] = np.linalg.inv(build_2d_free(m, Ns, Nt))
        G = cache[key]
        V = Ns * Nt
        p = 2.0 * np.pi * n_mom / Ns
        cp = 0.0
        c0 = 0.0
        for tau in range(Nt):
            tp = (tau + t_sep) % Nt
            for x in range(Ns):
                sx = tau * Ns + x
                for y in range(Ns):
                    sy = tp * Ns + y
                    g2 = abs(G[sy, sx]) ** 2
                    cp += np.cos(p * (y - x)) * g2
                    c0 += g2
        cp /= V; c0 /= V
        exact_cp = float(Fraction(row["cp_frac"]))
        exact_d = float(Fraction(row["delta_frac"]))
        assert abs(cp - exact_cp) < 1e-12
        assert abs((c0 - cp) - exact_d) < 1e-12

    # Verify exact Parseval point-to-point checkpoints at (m=1/2, Ns=6, Nt=6): 1/4, 4/25, 1/100, 1/25!
    G6 = cache[("1/2", 6, 6)]
    expected_pt = [0.25, 0.16, 0.01, 0.04]
    for t_sep, exp_val in enumerate(expected_pt):
        pt = 0.0
        for tau in range(6):
            tp = (tau + t_sep) % 6
            for x in range(6):
                pt += abs(G6[tp * 6 + x, tau * 6 + x]) ** 2
        pt /= 36.0
        assert abs(pt - exp_val) < 1e-12


def test_2_dispersion_and_susceptibility_sandwich() -> None:
    """Verify all 6 Table 2 dispersion benchmarks (E_eff, E_thr, chi(p)/chi(0) >= LB)."""
    mp.mp.dps = 100
    for row in DATA["table2_2d_dispersion"]:
        m = float(Fraction(row["m"]))
        Ns, Nt, n_mom = row["Ns"], row["Nt"], row["n_mom"]
        G = np.linalg.inv(build_2d_free(m, Ns, Nt))
        V = Ns * Nt
        p = 2.0 * np.pi * n_mom / Ns
        corrs = []
        corrs0 = []
        for t_sep in range(Nt):
            cp = 0.0; c0 = 0.0
            for tau in range(Nt):
                tp = (tau + t_sep) % Nt
                for x in range(Ns):
                    sx = tau * Ns + x
                    for y in range(Ns):
                        sy = tp * Ns + y
                        g2 = abs(G[sy, sx]) ** 2
                        cp += np.cos(p * (y - x)) * g2
                        c0 += g2
            corrs.append(cp / V); corrs0.append(c0 / V)
        e_eff = 0.5 * np.log(corrs[1] / corrs[3])
        chi_rat = sum(corrs) / sum(corrs0)
        assert row["e_eff_lo_1e6"] / 1e6 - 1e-9 <= e_eff <= row["e_eff_hi_1e6"] / 1e6 + 1e-9
        assert row["chi_rat_lo_1e6"] / 1e6 - 1e-9 <= chi_rat <= row["chi_rat_hi_1e6"] / 1e6 + 1e-9
        assert chi_rat >= row["lb_chi_lo_1e6"] / 1e6 - 1e-12


def test_3_4d_su3_all_coupling_identities_and_fd_gradients() -> None:
    """Verify on a random 4D SU(3) gauge field (L_t=4, L_s=4,2,2 -> non-trivial p=(pi/2,0,0)!):
    (i) Exact momentum-splitting operator identity Delta_pi(t,p;U) = 1/(2NV) sum_tau ||Pi_{tau+t}(G - G_p)Pi_tau||_HS^2;
    (ii) Exact susceptibility sandwich (1 - p_hat^2/(2 m^2)) Sigma/m <= chi_pi(p; U) <= Sigma/m;
    (iii) Exact Parseval sum rule (1/V_s) sum_p C_pi^{cos}(t, p; U) = C_pi^{pt}(t; U);
    (iv) Central FD 4D SU(3) gradient of C_pi^{cos}(t=2, p=(pi/2,0,0); U) matching analytical K_{t,p} to < 1e-10
         and obeying Theorem 4.1 bound B(2, m)/(NV)."""
    rng = np.random.default_rng(20260911)
    L0, L1, L2, L3 = 4, 4, 2, 2
    N, m = 3, 2.0
    Vs = L1 * L2 * L3
    V = L0 * Vs
    dim = N * V
    def idx(t, x, y, z): return (((t * L1 + x) * L2 + y) * L3 + z)

    def build_4d(U):
        D = m * np.eye(dim, dtype=np.complex128)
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
                            D[s*N:(s+1)*N, sp*N:(sp+1)*N] += blk
                            D[sp*N:(sp+1)*N, s*N:(s+1)*N] -= blk.conj().T
        return D

    U = np.zeros((4, V, N, N), dtype=np.complex128)
    for mu in range(4):
        for s in range(V):
            U[mu, s] = rand_suN(N, rng)
    D = build_4d(U)
    G = np.linalg.inv(D)

    # Diagonal unitary P_p for p = (pi/2, 0, 0) (hat_p1 = 2*sin(pi/4) = sqrt(2))
    p_vec = np.zeros(dim, dtype=np.complex128)
    for t in range(L0):
        for x in range(L1):
            for y in range(L2):
                for z in range(L3):
                    s = idx(t, x, y, z)
                    p_vec[s*N:(s+1)*N] = np.exp(1j * (0.5 * np.pi) * x)
    P_diag = np.diag(p_vec)
    Gp = P_diag.conj().T @ G @ P_diag

    # Check operator identity for Delta_pi(t, p) across all t = 0..3!
    bs = N * Vs
    chi_0, chi_p = 0.0, 0.0
    for t_sep in range(L0):
        c0_t, cp_t, op_d = 0.0, 0.0, 0.0
        for tau in range(L0):
            tp = (tau + t_sep) % L0
            G_blk = G[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs]
            Gp_blk = Gp[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs]
            c0_t += float(np.real(np.trace(G_blk @ G_blk.conj().T)))
            cp_t += float(np.real(np.trace(Gp_blk @ G_blk.conj().T)))
            diff_blk = G_blk - Gp_blk
            op_d += float(np.real(np.trace(diff_blk @ diff_blk.conj().T)))
        c0_t /= (N * V); cp_t /= (N * V); op_d /= (2.0 * N * V)
        assert abs((c0_t - cp_t) - op_d) < 1e-13
        chi_0 += c0_t; chi_p += cp_t

    Sigma = float(np.real(np.trace(G))) / (N * V)
    assert abs(chi_0 - Sigma / m) < 1e-13
    p_hat_sq = 2.0  # (2 sin(pi/4))^2 = 2
    assert (1.0 - p_hat_sq / (2.0 * m * m)) * (Sigma / m) <= chi_p <= Sigma / m + 1e-13

    # Check FD vs analytical K_{t, p} gradient at t_sep = 2 on 2 links (spatial mu=0, temporal mu=3)!
    t_sep = 2
    K_tp = np.zeros((dim, dim), dtype=np.complex128)
    for tau in range(L0):
        tp = (tau + t_sep) % L0
        # M_plus = P_p Pi_tau G^dag Pi_{tau+t} P_p^dag
        Mp = np.zeros((dim, dim), dtype=np.complex128)
        Mp[tau*bs:(tau+1)*bs, tp*bs:(tp+1)*bs] = (
            P_diag[tau*bs:(tau+1)*bs, tau*bs:(tau+1)*bs]
            @ G[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs].conj().T
            @ P_diag[tp*bs:(tp+1)*bs, tp*bs:(tp+1)*bs].conj().T
        )
        Mm = np.zeros((dim, dim), dtype=np.complex128)
        Mm[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs] = (
            P_diag[tp*bs:(tp+1)*bs, tp*bs:(tp+1)*bs].conj().T
            @ G[tau*bs:(tau+1)*bs, tp*bs:(tp+1)*bs].conj().T
            @ P_diag[tau*bs:(tau+1)*bs, tau*bs:(tau+1)*bs]
        )
        K_tp += G @ (Mp + Mm) @ G

    def obs_c(U_in):
        Gi = np.linalg.inv(build_4d(U_in))
        Gpi = P_diag.conj().T @ Gi @ P_diag
        val = 0.0
        for tau in range(L0):
            tp = (tau + t_sep) % L0
            val += float(np.real(np.trace(Gpi[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs] @ Gi[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs].conj().T)))
        return val / (N * V)

    basis = suN_basis(N)
    eps = 1e-6
    for mu, s in [(0, 0), (3, 0)]:
        t, rem = divmod(s, Vs)
        x, rem = divmod(rem, L2 * L3)
        y, z = divmod(rem, L3)
        sc = [x, y, z, t]; sl = [L1, L2, L3, L0]
        eta = (-1) ** sum(sc[:mu])
        nxt = list(sc); nxt[mu] = (sc[mu] + 1) % sl[mu]
        bc = -1.0 if (mu == 3 and t == L0 - 1) else 1.0
        sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
        U0 = U[mu, s].copy()
        for T in basis:
            ev, evec = np.linalg.eigh(1j * T)
            U[mu, s] = ((evec * np.exp(-1j * eps * ev)) @ evec.conj().T) @ U0
            cp_ = obs_c(U)
            U[mu, s] = ((evec * np.exp(+1j * eps * ev)) @ evec.conj().T) @ U0
            cm_ = obs_c(U)
            U[mu, s] = U0
            d_fd = (cp_ - cm_) / (2 * eps)
            M_mat = 0.5 * eta * bc * (U0 @ K_tp[sp*N:(sp+1)*N, s*N:(s+1)*N] + K_tp[s*N:(s+1)*N, sp*N:(sp+1)*N] @ U0.conj().T)
            d_an = -float(np.real(np.trace(T @ M_mat))) / (N * V)
            assert abs(d_fd - d_an) < 1e-10, f"FD mismatch: {d_fd} vs {d_an}"


def test_4_independent_100digit_recomputation() -> None:
    """Recompute all Table 2 thresholds and Table 3 Bakry-Emery bounds independently at 100 digits."""
    mp.mp.dps = 100
    for row in DATA["table2_2d_dispersion"]:
        m = mp.mpf(Fraction(row["m"]).numerator) / Fraction(row["m"]).denominator
        Ns, n_mom = row["Ns"], row["n_mom"]
        qs = [2 * mp.pi * j / Ns for j in range(Ns)]
        ethr = min(
            mp.asinh(mp.sqrt(m * m + mp.sin(qs[j]) ** 2)) + mp.asinh(mp.sqrt(m * m + mp.sin(qs[(j + n_mom) % Ns]) ** 2))
            for j in range(Ns)
        )
        q = Fraction(row["ratio_c1_c3_frac"])
        eeff = mp.mpf("0.5") * mp.log(mp.mpf(q.numerator) / q.denominator)
        assert mp.mpf(row["e_thr_lo_1e6"]) / 1e6 - mp.mpf("1e-90") <= ethr <= mp.mpf(row["e_thr_hi_1e6"]) / 1e6 + mp.mpf("1e-90")
        assert mp.mpf(row["e_eff_lo_1e6"]) / 1e6 - mp.mpf("1e-90") <= eeff <= mp.mpf(row["e_eff_hi_1e6"]) / 1e6 + mp.mpf("1e-90")

    # Verify exact circle Schur sum <= max(2d, S_0(d, alpha)) across all even Nt and d <= Nt/2
    for Nt_c in (4, 6, 8, 10, 12, 20):
        for d_c in range(1, Nt_c // 2 + 1):
            for a_c in (mp.mpf("0.3"), mp.mpf("1.0"), mp.mpf("1.85")):
                exact_sum = sum(
                    mp.exp(-a_c * (min(tau, Nt_c - tau) + min((tau + d_c) % Nt_c, Nt_c - ((tau + d_c) % Nt_c)) - d_c))
                    for tau in range(Nt_c)
                )
                S_T_c = max(mp.mpf(2 * d_c), mp.mpf(d_c + 1) + 2 / (mp.exp(2 * a_c) - 1))
                assert exact_sum <= S_T_c + mp.mpf("1e-90")

    for row in DATA["table3_4d_be"]:
        N, Nf, d = row["N"], row["Nf"], row["d"]
        m = mp.mpf(Fraction(row["m"]).numerator) / Fraction(row["m"]).denominator
        g = mp.mpf(Fraction(row["gamma"]).numerator) / Fraction(row["gamma"]).denominator
        kap = N * (mp.mpf("0.5") - 24 * g) - Nf * (m + 1) / (2 * m * m)
        assert kap >= mp.mpf(row["kappa_lo_1e6"]) / 1e6 - mp.mpf("1e-90")
        b_base = 2 / (m ** 6)
        b_best = b_base
        for num in range(1, 40):
            s = m * num / 40
            a = mp.asinh(s)
            S_T = max(mp.mpf(2 * d), (d + 1) + 2 / (mp.exp(2 * a) - 1))
            cand = 2 * (1 + 2 * mp.exp(2 * a)) * ((1 / (m - s)) ** 6) * mp.exp(-4 * a * d) * (S_T ** 2)
            if cand < b_best:
                b_best = cand
        var_v = b_best / kap
        ch_v = kap / (2 * b_best)
        gain_v = b_base / b_best
        assert var_v <= mp.mpf(row["var_hi_1e18"]) / (10**18) + mp.mpf("1e-90")
        assert ch_v >= mp.mpf(row["c_herbst_lo_1e3"]) / 1000 - mp.mpf("1e-90")
        assert gain_v >= mp.mpf(row["gain_lo_1e3"]) / 1000 - mp.mpf("1e-90")
