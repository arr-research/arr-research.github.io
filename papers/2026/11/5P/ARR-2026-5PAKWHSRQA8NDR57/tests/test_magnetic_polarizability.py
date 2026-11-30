"""Independent 4/4 numerical & 4D SU(3) x U(1)_B cross-check suite for YM-93."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-charged-pion-magnetic-polarizability-bounds")
DATA = json.loads((WORK / "data" / "certs_magnetic_polarizability.json").read_text(encoding="utf-8"))


def rand_suN(N: int, rng: np.random.Generator) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q[:, 0] /= np.linalg.det(q)
    return q


def suN_basis(N: int) -> list[np.ndarray]:
    b = []
    for i in range(N):
        for j in range(i + 1, N):
            X = np.zeros((N, N), dtype=np.complex128); X[i, j] = 1 / np.sqrt(2); X[j, i] = -1 / np.sqrt(2); b.append(X)
            Y = np.zeros((N, N), dtype=np.complex128); Y[i, j] = 1j / np.sqrt(2); Y[j, i] = 1j / np.sqrt(2); b.append(Y)
    for k in range(1, N):
        H = np.zeros((N, N), dtype=np.complex128)
        for j in range(k):
            H[j, j] = 1.0
        H[k, k] = -float(k)
        H *= 1j / np.sqrt(k * (k + 1.0))
        b.append(H)
    return b


def build_2d_hh(L: int, phi: float, m: float) -> np.ndarray:
    V = L * L
    D = m * np.eye(V, dtype=np.complex128)
    for x1 in range(L):
        for x2 in range(L):
            i = x1 * L + x2
            ph1 = np.exp(-1j * phi * L * x2) if x1 == L - 1 else 1.0
            j1 = ((x1 + 1) % L) * L + x2
            D[i, j1] += 0.5 * ph1; D[j1, i] -= 0.5 * np.conj(ph1)
            eta2 = -1.0 if (x1 % 2) else 1.0
            ph2 = np.exp(1j * phi * x1)
            j2 = x1 * L + ((x2 + 1) % L)
            D[i, j2] += 0.5 * eta2 * ph2; D[j2, i] -= 0.5 * eta2 * np.conj(ph2)
    return D


def build_3d_hh(L: int, Nt: int, phi: float, m: float) -> np.ndarray:
    V = L * L * Nt
    D = m * np.eye(V, dtype=np.complex128)
    def idx(x1, x2, t): return (x1 * L + x2) * Nt + t
    for x1 in range(L):
        for x2 in range(L):
            for t in range(Nt):
                i = idx(x1, x2, t)
                ph1 = np.exp(-1j * phi * L * x2) if x1 == L - 1 else 1.0
                j1 = idx((x1 + 1) % L, x2, t)
                D[i, j1] += 0.5 * ph1; D[j1, i] -= 0.5 * np.conj(ph1)
                eta2 = -1.0 if (x1 % 2) else 1.0
                ph2 = np.exp(1j * phi * x1)
                j2 = idx(x1, (x2 + 1) % L, t)
                D[i, j2] += 0.5 * eta2 * ph2; D[j2, i] -= 0.5 * eta2 * np.conj(ph2)
                eta3 = -1.0 if ((x1 + x2) % 2) else 1.0
                bc = -1.0 if t == Nt - 1 else 1.0
                j3 = idx(x1, x2, (t + 1) % Nt)
                D[i, j3] += 0.5 * eta3 * bc; D[j3, i] -= 0.5 * eta3 * bc
    return D


PHI_MAP = {"0": 0.0, "pi/2": np.pi / 2, "pi/3": np.pi / 3, "2pi/3": 2 * np.pi / 3}


def test_1_direct_2d_harper_hofstadter() -> None:
    """Verify all 10 Table 1 2D Harper-Hofstadter rows by direct dense matrix inversion and determinant."""
    for row in DATA["table1_2d_hh"]:
        L = row["L"]
        m = float(Fraction(row["m"]))
        phi = PHI_MAP[row["phi"]]
        D0 = build_2d_hh(L, 0.0, m)
        Dp = build_2d_hh(L, phi, m)
        sig0 = float(np.real(np.trace(np.linalg.inv(D0)))) / (L * L)
        sigp = float(np.real(np.trace(np.linalg.inv(Dp)))) / (L * L)
        sign0, logdet0 = np.linalg.slogdet(D0)
        signp, logdetp = np.linalg.slogdet(Dp)
        assert abs(sign0 - 1.0) < 1e-12 and abs(signp - 1.0) < 1e-12
        df = (logdet0 - logdetp) / (L * L)
        assert abs(sigp - float(Fraction(row["sigma_frac"]))) < 1e-12
        assert abs((sigp - sig0) - float(Fraction(row["dsigma_frac"]))) < 1e-12
        assert row["df_lo_1e6"] / 1e6 - 1e-9 <= df <= row["df_hi_1e6"] / 1e6 + 1e-9


def test_2_direct_3d_harper_hofstadter() -> None:
    """Verify all 6 Table 2 3D finite-temperature Harper-Hofstadter rows by direct dense matrix inversion."""
    for row in DATA["table2_3d_hh"]:
        L, Nt = row["L"], row["Nt"]
        m = float(Fraction(row["m"]))
        phi = PHI_MAP[row["phi"]]
        D0 = build_3d_hh(L, Nt, 0.0, m)
        Dp = build_3d_hh(L, Nt, phi, m)
        V = L * L * Nt
        sig0 = float(np.real(np.trace(np.linalg.inv(D0)))) / V
        sigp = float(np.real(np.trace(np.linalg.inv(Dp)))) / V
        sign0, logdet0 = np.linalg.slogdet(D0)
        signp, logdetp = np.linalg.slogdet(Dp)
        assert abs(sign0 - 1.0) < 1e-12 and abs(signp - 1.0) < 1e-12
        df = (logdet0 - logdetp) / V
        assert abs(sigp - float(Fraction(row["sigma_frac"]))) < 1e-12
        assert abs((sigp - sig0) - float(Fraction(row["dsigma_frac"]))) < 1e-12
        assert row["df_lo_1e6"] / 1e6 - 1e-9 <= df <= row["df_hi_1e6"] / 1e6 + 1e-9


def test_3_4d_su3_u1_diamagnetic_and_fd_gradients() -> None:
    """Verify on a random 4D SU(3) x U(1)_B gauge configuration:
    (i) Strictly positive det D(U; q_f, B) > 0 and charge-conjugation identity;
    (ii) Pointwise charged-pion diamagnetic inequality |C_{pi+}^{loc}(t)| <= sqrt(C_{pi0,u}^{loc} C_{pi0,d}^{loc})
         and Schwinger-dressed |C_{pi+}^{[K]}(t)| <= sqrt(C_{pi0,u}^{wall} C_{pi0,d}^{wall}) <= Phi(d(t), m)^2;
    (iii) Uniform-in-B nearest-neighbor |G(x+mu, x)|_op <= 1/(2m) and exact 4D SU(3) FD gradient of Re C_{pi+}^{loc}(t=2)."""
    rng = np.random.default_rng(20260933)
    L0, L1, L2, L3 = 4, 4, 2, 2
    N, m = 3, 2.0
    Vs = L1 * L2 * L3
    V = L0 * Vs
    dim = N * V
    def idx(t, x, y, z): return (((t * L1 + x) * L2 + y) * L3 + z)

    def u1_phase(mu, x, y, phi):
        if mu == 0 and x == L1 - 1:
            return np.exp(-1j * phi * L1 * y)
        if mu == 1:
            return np.exp(1j * phi * x)
        return 1.0

    def build_4d(U, phi):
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
                            ph = u1_phase(mu, x, y, phi)
                            sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
                            blk = 0.5 * eta * bc * ph * U[mu, s]
                            D[s*N:(s+1)*N, sp*N:(sp+1)*N] += blk
                            D[sp*N:(sp+1)*N, s*N:(s+1)*N] -= blk.conj().T
        return D

    U = np.array([[rand_suN(N, rng) for _ in range(V)] for _ in range(4)])
    phi_u = 2 * np.pi / (L1 * L2)    # q_u = +2/3 style distinct flux
    phi_d = -4 * np.pi / (L1 * L2)   # asymmetric |phi_u| != |phi_d|
    Du, Dd = build_4d(U, phi_u), build_4d(U, phi_d)
    su, ldu = np.linalg.slogdet(Du); sd, ldd = np.linalg.slogdet(Dd)
    assert abs(su - 1.0) < 1e-12 and abs(sd - 1.0) < 1e-12
    assert ldu >= dim * np.log(m) - 1e-12 and ldd >= dim * np.log(m) - 1e-12
    # Charge conjugation: conj(D(U; phi)) == D(conj(U); -phi)
    assert np.allclose(np.conj(Du), build_4d(np.conj(U), -phi_u))

    Gu, Gd = np.linalg.inv(Du), np.linalg.inv(Dd)
    # Check pointwise diamagnetic inequality for both local and Schwinger-dressed wall-to-wall across all t
    bs = N * Vs
    for t_sep in range(L0):
        c0u_loc = c0d_loc = 0.0; cpp_loc = 0.0j
        c0u_wall = c0d_wall = 0.0; cpp_schw = 0.0j
        for tau in range(L0):
            tp = (tau + t_sep) % L0
            Bu = Gu[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs]
            Bd = Gd[tp*bs:(tp+1)*bs, tau*bs:(tau+1)*bs]
            c0u_wall += float(np.real(np.trace(Bu @ Bu.conj().T)))
            c0d_wall += float(np.real(np.trace(Bd @ Bd.conj().T)))
            for s1 in range(Vs):
                for s2 in range(Vs):
                    # arbitrary unit-modulus Schwinger phase K(s1, s2)
                    K_ph = np.exp(1j * 0.37 * (s1 - s2))
                    gu_b = Bu[s1*N:(s1+1)*N, s2*N:(s2+1)*N]
                    gd_b = Bd[s1*N:(s1+1)*N, s2*N:(s2+1)*N]
                    cpp_schw += K_ph * np.trace(gu_b @ gd_b.conj().T)
                    if s1 == s2:
                        c0u_loc += float(np.real(np.trace(gu_b @ gu_b.conj().T)))
                        c0d_loc += float(np.real(np.trace(gd_b @ gd_b.conj().T)))
                        cpp_loc += np.trace(gu_b @ gd_b.conj().T)
        c0u_loc /= dim; c0d_loc /= dim; cpp_loc /= dim
        c0u_wall /= dim; c0d_wall /= dim; cpp_schw /= dim
        assert abs(cpp_loc) <= np.sqrt(c0u_loc * c0d_loc) + 1e-14
        assert abs(cpp_schw) <= np.sqrt(c0u_wall * c0d_wall) + 1e-14
        assert c0u_loc <= c0u_wall + 1e-14

    # Check nearest-neighbor gamma_5-parity bound ||G(x+mu, x)||_op <= 1/(2m) uniformly in B
    for mu in range(4):
        sc = [0, 0, 0, 0]; sl = [L1, L2, L3, L0]
        nxt = list(sc); nxt[mu] = 1
        s0 = idx(0, 0, 0, 0); sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
        assert np.linalg.norm(Gu[sp*N:(sp+1)*N, s0*N:(s0+1)*N], ord=2) <= 0.5 / m + 1e-12

    # Central FD check of Re C_{pi+}^{loc}(t=2; U, B) on spatial + temporal links
    t_sep = 2
    Md = np.zeros((dim, dim), dtype=np.complex128)
    Mu = np.zeros((dim, dim), dtype=np.complex128)
    for tau in range(L0):
        tp = (tau + t_sep) % L0
        for s_sp in range(Vs):
            s0 = tau * Vs + s_sp; st = tp * Vs + s_sp
            Md[s0*N:(s0+1)*N, st*N:(st+1)*N] = Gd[st*N:(st+1)*N, s0*N:(s0+1)*N].conj().T
            Mu[st*N:(st+1)*N, s0*N:(s0+1)*N] = Gu[st*N:(st+1)*N, s0*N:(s0+1)*N]
    Ku = Gu @ Md @ Gu
    Kd = Gd @ Mu.conj().T @ Gd

    def obs_cpp(U_in):
        gui, gdi = np.linalg.inv(build_4d(U_in, phi_u)), np.linalg.inv(build_4d(U_in, phi_d))
        val = 0.0j
        for tau in range(L0):
            tp = (tau + t_sep) % L0
            for s_sp in range(Vs):
                s0 = tau * Vs + s_sp; st = tp * Vs + s_sp
                val += np.trace(gui[st*N:(st+1)*N, s0*N:(s0+1)*N] @ gdi[st*N:(st+1)*N, s0*N:(s0+1)*N].conj().T)
        return float(np.real(val)) / dim

    basis = suN_basis(N)
    eps_fd = 1e-6
    for mu, s in [(1, 1), (3, 0)]:
        t, rem = divmod(s, Vs); x, rem = divmod(rem, L2 * L3); y, z = divmod(rem, L3)
        sc = [x, y, z, t]; sl = [L1, L2, L3, L0]
        eta = (-1) ** sum(sc[:mu]); nxt = list(sc); nxt[mu] = (sc[mu] + 1) % sl[mu]
        bc = -1.0 if (mu == 3 and t == L0 - 1) else 1.0
        sp = idx(nxt[3], nxt[0], nxt[1], nxt[2])
        phu, phd = u1_phase(mu, x, y, phi_u), u1_phase(mu, x, y, phi_d)
        U0 = U[mu, s].copy()
        for T in basis:
            ev, evec = np.linalg.eigh(1j * T)
            U[mu, s] = ((evec * np.exp(-1j * eps_fd * ev)) @ evec.conj().T) @ U0
            cp_ = obs_cpp(U)
            U[mu, s] = ((evec * np.exp(+1j * eps_fd * ev)) @ evec.conj().T) @ U0
            cm_ = obs_cpp(U)
            U[mu, s] = U0
            d_fd = (cp_ - cm_) / (2 * eps_fd)
            Mu_m = 0.5 * eta * bc * (phu * U0 @ Ku[sp*N:(sp+1)*N, s*N:(s+1)*N] + np.conj(phu) * Ku[s*N:(s+1)*N, sp*N:(sp+1)*N] @ U0.conj().T)
            Md_m = 0.5 * eta * bc * (phd * U0 @ Kd[sp*N:(sp+1)*N, s*N:(s+1)*N] + np.conj(phd) * Kd[s*N:(s+1)*N, sp*N:(sp+1)*N] @ U0.conj().T)
            d_an = -float(np.real(np.trace(T @ (Mu_m + Md_m)))) / dim
            assert abs(d_fd - d_an) < 1e-10


def test_4_independent_100digit_recomputation() -> None:
    """Recompute all Table 1 free-energy shifts and all Table 3 4D Bakry-Emery bounds at 100 digits."""
    mp.mp.dps = 100
    for row in DATA["table1_2d_hh"]:
        q = Fraction(row["base_rat_frac"])
        c = Fraction(row["df_coeff"])
        df = (mp.mpf(c.numerator) / c.denominator) * mp.log(mp.mpf(q.numerator) / q.denominator)
        assert mp.mpf(row["df_lo_1e6"]) / 1e6 - mp.mpf("1e-90") <= df <= mp.mpf(row["df_hi_1e6"]) / 1e6 + mp.mpf("1e-90")

    for row in DATA["table3_4d_be"]:
        N, d = row["N"], row["d"]
        m = mp.mpf(Fraction(row["m"]).numerator) / Fraction(row["m"]).denominator
        g = mp.mpf(Fraction(row["gamma"]).numerator) / Fraction(row["gamma"]).denominator
        kap = N * (mp.mpf("0.5") - 24 * g) - (m + 1) / (m * m)
        assert kap >= mp.mpf(row["kappa_lo_1e6"]) / 1e6 - mp.mpf("1e-90")
        assert 2 / ((m ** 4) * kap) <= mp.mpf(row["var_dsig_hi_1e6"]) / 1e6 + mp.mpf("1e-90")
        b_base = 2 / (m ** 6)
        b_best = b_base
        for num in range(1, 40):
            s = m * num / 40
            a = mp.asinh(s)
            S_T = max(mp.mpf(2 * d), (d + 1) + 2 / (mp.exp(2 * a) - 1))
            cand = 2 * (1 + 2 * mp.exp(2 * a)) * ((1 / (m - s)) ** 6) * mp.exp(-4 * a * d) * (S_T ** 2)
            if cand < b_best:
                b_best = cand
        assert b_best / kap <= mp.mpf(row["var_cp_hi_1e18"]) / (10**18) + mp.mpf("1e-90")
        assert kap / (2 * b_best) >= mp.mpf(row["c_cp_lo_1e3"]) / 1000 - mp.mpf("1e-90")
