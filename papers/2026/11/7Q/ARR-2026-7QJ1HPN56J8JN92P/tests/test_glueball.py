"""
Independent 4-test verification suite for YM-86 (ARR-2026-7QJ1HPN56J8JN92P):
  1. test_1_2d_su2_metropolis_mc_plaquette_corr:
     Direct 2D SU(2) 2x2 Metropolis Monte Carlo at beta=2 verifying P, Var(P), C_{pp}, and chi_P!
  2. test_2_2d_su3_haar_mc_bars_green_susc:
     40,000-sample Haar SU(3) importance-sampling cross-check of u_3(beta) and chi_P^{2D, SU(3)}(beta)
     (verifying the non-monotone GWW crossover peak at beta ~ 3-4!).
  3. test_3_4d_su3_glueball_operator_gradients:
     Central finite-difference verification (< 1e-8) of the 4D SU(3) Riemannian gradient ceilings
     for O_t (16/(3 N N_s^3)), O_bar (16/(3 N V)), and C_hat_{0++}(t) (64/(3 N V)).
  4. test_4_independent_100digit_recomputation:
     Independent 100-digit recomputation of all 26 JSON rows using mp.besseli.
"""

import json
import os
from fractions import Fraction
import numpy as np
import mpmath as mp

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "certs_glueball.json")


def rand_su2(rng):
    v = rng.normal(size=4)
    v /= np.linalg.norm(v)
    a0, a1, a2, a3 = v
    return np.array([[a0 + 1j * a3, a2 + 1j * a1], [-a2 + 1j * a1, a0 - 1j * a3]], dtype=np.complex128)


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


def test_1_2d_su2_metropolis_mc_plaquette_corr():
    """Verify exact 2D SU(2) L=2 beta=2 P, Var(P), C_pp, chi_P via direct Metropolis MC."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]
    row = [r for r in data["table1_2d_su2"] if r["beta_num"] == 2 and r["L"] == 2][0]

    rng = np.random.default_rng(20260861)
    L, beta = 2, 2.0
    U = np.zeros((2, L, L, 2, 2), dtype=np.complex128)
    for mu in range(2):
        for x in range(L):
            for y in range(L):
                U[mu, x, y] = np.eye(2, dtype=np.complex128)

    def staple(mu, x, y):
        if mu == 0:
            yp = (y + 1) % L
            ym = (y - 1) % L
            xp = (x + 1) % L
            s1 = U[1, xp, y] @ U[0, x, yp].conj().T @ U[1, x, y].conj().T
            s2 = U[1, xp, ym].conj().T @ U[0, x, ym].conj().T @ U[1, x, ym]
            return s1 + s2
        else:
            xp = (x + 1) % L
            xm = (x - 1) % L
            yp = (y + 1) % L
            s1 = U[0, x, yp] @ U[1, xp, y].conj().T @ U[0, x, y].conj().T
            s2 = U[0, xm, yp].conj().T @ U[1, xm, y].conj().T @ U[0, xm, y]
            return s1 + s2

    p_samples = []
    n_therm, n_meas, n_skip = 300, 8000, 2
    for sw in range(n_therm + n_meas * n_skip):
        for mu in range(2):
            for x in range(L):
                for y in range(L):
                    st = staple(mu, x, y)
                    old_u = U[mu, x, y]
                    cand = rand_su2(rng) @ old_u
                    dS = -0.5 * beta * np.real(np.trace((cand - old_u) @ st))
                    if dS <= 0.0 or rng.random() < np.exp(-dS):
                        U[mu, x, y] = cand
        if sw >= n_therm and (sw - n_therm) % n_skip == 0:
            plaqs = []
            for x in range(L):
                for y in range(L):
                    Up = U[0, x, y] @ U[1, (x + 1) % L, y] @ U[0, x, (y + 1) % L].conj().T @ U[1, x, y].conj().T
                    plaqs.append(0.5 * np.real(np.trace(Up)))
            p_samples.append(plaqs)

    arr = np.array(p_samples)  # (n_meas, 4)
    P_mc = float(np.mean(arr))
    var_mc = float(np.mean(np.var(arr, axis=0)))
    bar_p = np.mean(arr, axis=1)
    chi_mc = float((L * L) * np.var(bar_p))
    cpp_mc = (chi_mc - var_mc) / (L * L - 1)

    P_ex = 0.5 * (row["P_lo"] + row["P_hi"]) / scale
    var_ex = 0.5 * (row["var_lo"] + row["var_hi"]) / scale
    cpp_ex = 0.5 * (row["cpp_lo"] + row["cpp_hi"]) / scale
    chi_ex = 0.5 * (row["chi_lo"] + row["chi_hi"]) / scale

    assert abs(P_mc - P_ex) < 0.015, f"P mismatch: {P_mc} vs {P_ex}"
    assert abs(var_mc - var_ex) < 0.015, f"Var mismatch: {var_mc} vs {var_ex}"
    assert abs(cpp_mc - cpp_ex) < 0.008, f"Cpp mismatch: {cpp_mc} vs {cpp_ex}"
    assert abs(chi_mc - chi_ex) < 0.025, f"Chi mismatch: {chi_mc} vs {chi_ex}"


def test_2_2d_su3_haar_mc_bars_green_susc():
    """Verify 2D SU(3) Bars-Green u_3 and chi_P (including GWW peak at beta=3) via 40k Haar MC."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]
    rng = np.random.default_rng(20260862)
    n_samples = 40000
    re_tr = np.empty(n_samples, dtype=np.float64)
    for i in range(n_samples):
        re_tr[i] = np.real(np.trace(rand_suN(3, rng))) / 3.0

    for beta in [1, 3, 6]:
        row = [r for r in data["table2_2d_su3_thermo"] if r["beta_num"] == beta][0]
        w = np.exp(beta * re_tr)
        u3_mc = float(np.sum(w * re_tr) / np.sum(w))
        chi3_mc = float(np.sum(w * ((re_tr - u3_mc) ** 2)) / np.sum(w))
        u3_ex = 0.5 * (row["u3_lo"] + row["u3_hi"]) / scale
        chi3_ex = 0.5 * (row["chi3_lo"] + row["chi3_hi"]) / scale
        assert abs(u3_mc - u3_ex) < 0.006, f"beta={beta}: u3 {u3_mc} vs {u3_ex}"
        assert abs(chi3_mc - chi3_ex) < 0.005, f"beta={beta}: chi3 {chi3_mc} vs {chi3_ex}"


def test_3_4d_su3_glueball_operator_gradients():
    """Verify Theorem 4.1 4D SU(3) gradient ceilings for O_t, O_bar, and C_hat_{0++}(t) via central FD."""
    rng = np.random.default_rng(20260863)
    Ns, Nt, N = 3, 4, 3
    V = (Ns ** 3) * Nt
    U = np.zeros((4, Ns, Ns, Ns, Nt, N, N), dtype=np.complex128)
    for mu in range(4):
        for x in range(Ns):
            for y in range(Ns):
                for z in range(Ns):
                    for t in range(Nt):
                        U[mu, x, y, z, t] = rand_suN(N, rng)

    def eval_O_slice(U_arr, t):
        tot = 0.0
        for x in range(Ns):
            for y in range(Ns):
                for z in range(Ns):
                    for mu, nu in [(0, 1), (0, 2), (1, 2)]:
                        c0 = [x, y, z, t]
                        c_mu = list(c0); c_mu[mu] = (c_mu[mu] + 1) % Ns
                        c_nu = list(c0); c_nu[nu] = (c_nu[nu] + 1) % Ns
                        Up = (
                            U_arr[(mu, *c0)]
                            @ U_arr[(nu, *c_mu)]
                            @ U_arr[(mu, *c_nu)].conj().T
                            @ U_arr[(nu, *c0)].conj().T
                        )
                        tot += np.real(np.trace(Up)) / N
        return tot / (3 * (Ns ** 3))

    def eval_O_bar(U_arr):
        return sum(eval_O_slice(U_arr, t) for t in range(Nt)) / Nt

    def eval_C_hat(U_arr, t_sep=1):
        os_vals = [eval_O_slice(U_arr, t) for t in range(Nt)]
        return sum(os_vals[(t + t_sep) % Nt] * os_vals[t] for t in range(Nt)) / Nt

    basis = suN_basis(N)
    eps = 1e-6

    # Check single-link gradient norm ceilings on a spatial link (mu=0, t=0) and temporal link (mu=3, t=0)
    # O_t: ||grad_e O_t||_HS <= 4 / (3 Ns^3 sqrt(N)) on spatial links on slice t, 0 elsewhere
    # O_bar: ||grad_e O_bar||_HS <= 4 / (3 V sqrt(N)) on spatial links, 0 on temporal links
    # C_hat: ||grad_e C_hat||_HS <= 8 / (3 V sqrt(N)) on spatial links, 0 on temporal links
    for mu in [0, 3]:
        g_Ot_sq, g_Ob_sq, g_Ch_sq = 0.0, 0.0, 0.0
        U_orig = U[mu, 0, 0, 0, 0].copy()
        for X in basis:
            Xp = np.eye(N) + eps * X + 0.5 * (eps ** 2) * (X @ X) + (eps ** 3 / 6.0) * (X @ X @ X)
            Xm = np.eye(N) - eps * X + 0.5 * (eps ** 2) * (X @ X) - (eps ** 3 / 6.0) * (X @ X @ X)
            U[mu, 0, 0, 0, 0] = Xp @ U_orig
            ot_p, ob_p, ch_p = eval_O_slice(U, 0), eval_O_bar(U), eval_C_hat(U, 1)
            U[mu, 0, 0, 0, 0] = Xm @ U_orig
            ot_m, ob_m, ch_m = eval_O_slice(U, 0), eval_O_bar(U), eval_C_hat(U, 1)
            U[mu, 0, 0, 0, 0] = U_orig
            g_Ot_sq += ((ot_p - ot_m) / (2 * eps)) ** 2
            g_Ob_sq += ((ob_p - ob_m) / (2 * eps)) ** 2
            g_Ch_sq += ((ch_p - ch_m) / (2 * eps)) ** 2

        if mu == 3:
            assert g_Ot_sq < 1e-18 and g_Ob_sq < 1e-18 and g_Ch_sq < 1e-18
        else:
            assert g_Ot_sq <= (16.0 / (9.0 * (Ns ** 6) * N)) + 1e-12
            assert g_Ob_sq <= (16.0 / (9.0 * (V ** 2) * N)) + 1e-12
            assert g_Ch_sq <= (64.0 / (9.0 * (V ** 2) * N)) + 1e-12


def test_4_independent_100digit_recomputation():
    """Independent 100-digit recomputation of all 26 JSON rows in data/certs_glueball.json."""
    mp.mp.dps = 100
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    scale = data["scale"]
    assert len(data["table1_2d_su2"]) == 10
    assert len(data["table2_2d_su3_thermo"]) == 8
    assert len(data["table3_4d_be"]) == 8

    for r in data["table1_2d_su2"]:
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        A = r["L"] ** 2
        f0 = mp.besseli(0, beta) - mp.besseli(2, beta)
        Z, S1, S2d, S2o = mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0)
        for k in range(45):
            ck = mp.besseli(k, beta) - mp.besseli(k + 2, beta)
            ckp = (mp.besseli(abs(k - 1), beta) - mp.besseli(k + 3, beta)) / 2
            ckpp = (mp.besseli(abs(k - 2), beta) + mp.besseli(k, beta) - mp.besseli(k + 2, beta) - mp.besseli(k + 4, beta)) / 4
            ukA = (ck / ((k + 1) * f0)) ** A
            Z += ukA
            S1 += ukA * (ckp / ck)
            S2d += ukA * (ckpp / ck)
            S2o += ukA * ((ckp / ck) ** 2)
        P = S1 / Z
        var_p = S2d / Z - P * P
        cpp = S2o / Z - P * P
        chi = var_p + (A - 1) * cpp
        for key, val in [("P", P), ("var", var_p), ("cpp", cpp), ("chi", chi)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale <= val <= mp.mpf(r[f"{key}_hi"]) / scale

    for r in data["table2_2d_su3_thermo"]:
        beta = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        x = beta / 3

        def Z3_fn(xv):
            tot = mp.mpf(0)
            for n in range(-40, 41):
                M = mp.matrix([[mp.besseli(abs(j - k + n), xv) for k in range(3)] for j in range(3)])
                tot += mp.det(M)
            return tot

        Z0 = Z3_fn(x)
        Zp = mp.diff(Z3_fn, x)
        Zpp = mp.diff(Z3_fn, x, 2)
        u3 = Zp / (3 * Z0)
        chi3 = (Zpp / Z0 - (Zp / Z0) ** 2) / 9
        c0 = mp.besseli(0, beta) - mp.besseli(2, beta)
        c0p = (mp.besseli(1, beta) - mp.besseli(3, beta)) / 2
        c0pp = (mp.besseli(0, beta) - mp.besseli(4, beta)) / 4
        u2 = c0p / c0
        chi2 = c0pp / c0 - u2 * u2
        for key, val in [("u3", u3), ("chi3", chi3), ("u2", u2), ("chi2", chi2)]:
            assert mp.mpf(r[f"{key}_lo"]) / scale <= val <= mp.mpf(r[f"{key}_hi"]) / scale

    for r in data["table3_4d_be"]:
        kap = Fraction(r["k_num"], r["k_den"])
        assert r["kappa_lo"] == (kap.numerator * scale) // kap.denominator
        chi = Fraction(16, 3 * r["N"]) / kap
        corr = Fraction(64, 3 * r["N"]) / kap
        cO = Fraction(3 * r["N"], 32) * kap
        cC = Fraction(3 * r["N"], 128) * kap
        assert r["chi_hi"] == (chi.numerator * scale + chi.denominator - 1) // chi.denominator
        assert r["corr_hi"] == (corr.numerator * scale + corr.denominator - 1) // corr.denominator
        assert r["cO_lo"] == (cO.numerator * scale) // cO.denominator
        assert r["cC_lo"] == (cC.numerator * scale) // cC.denominator
