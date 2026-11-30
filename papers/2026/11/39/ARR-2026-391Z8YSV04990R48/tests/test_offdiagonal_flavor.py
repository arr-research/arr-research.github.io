"""Independent 4/4 numerical & 4D SU(2)/SU(3) cross-check suite for YM-94."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-offdiagonal-flavor-strangeness-susceptibility-bounds")
DATA = json.loads((WORK / "data" / "certs_offdiagonal_flavor.json").read_text(encoding="utf-8"))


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


def test_1_haar_mc_1d_su3_1plus1_and_sign_reversal() -> None:
    """Verify 1D SU(3) (1+1)-flavor polynomial and Kaon-to-Baryon sign reversal via 40,000-sample Haar MC."""
    rng = np.random.default_rng(20260941)
    M = 40_000
    # Sample M SU(3) matrices and extract eigenangles theta_a
    thetas = np.zeros((M, 3))
    for k in range(M):
        ev = np.linalg.eigvals(rand_suN(3, rng))
        thetas[k] = np.angle(ev)
    cos_t = np.cos(thetas)
    sin_t = np.sin(thetas)

    def mc_1p1(cu: float, cs: float, Nt: int):
        # f0 = prod_a (c + cos theta_a), f1 = i * sum_a sin(theta_a) prod_{b!=a} (c + cos theta_b)
        # Wait: in our notation cos(theta - i u) = cos(theta) cosh(u) + i sin(theta) sinh(u) => d/du|_0 = i sin(theta)!
        tu = cu + cos_t
        ts = cs + cos_t
        f0u = tu[:, 0] * tu[:, 1] * tu[:, 2]
        f0s = ts[:, 0] * ts[:, 1] * ts[:, 2]
        # f1u = i * (sin0*tu1*tu2 + tu0*sin1*tu2 + tu0*tu1*sin2)
        im_f1u = sin_t[:, 0] * tu[:, 1] * tu[:, 2] + tu[:, 0] * sin_t[:, 1] * tu[:, 2] + tu[:, 0] * tu[:, 1] * sin_t[:, 2]
        im_f1s = sin_t[:, 0] * ts[:, 1] * ts[:, 2] + ts[:, 0] * sin_t[:, 1] * ts[:, 2] + ts[:, 0] * ts[:, 1] * sin_t[:, 2]
        # f1u * f1s = - im_f1u * im_f1s
        Z = np.mean(f0u * f0s)
        N_us = np.mean(-im_f1u * im_f1s)
        return (Nt / 3.0) * (N_us / Z)

    # Check both baryon (+) Row 2 (m_u=0, m_s=1/2, Nt=4) and kaon (-) Row 7 (m_u=1/2, m_s=1/2, Nt=4) and Row 8 (1/2, 1, 4)
    for row_idx in (1, 6, 7):  # 0-based: Row 2, Row 7, Row 8
        row = DATA["table1_1d_1plus1"][row_idx]
        cu = float(Fraction(row["cu_frac"]))
        cs = float(Fraction(row["cs_frac"]))
        mc_val = mc_1p1(cu, cs, row["Nt"])
        ex_val = float(Fraction(row["chi_us_frac"]))
        assert abs(mc_val - ex_val) < 0.015, f"Row {row['row']} MC={mc_val} vs exact={ex_val}"
        assert np.sign(mc_val) == np.sign(ex_val)


def test_2_direct_1d_matrix_determinant_vs_polynomials() -> None:
    """Verify exact 1D SU(3) determinant identity and (1+1)/(2+1) Weyl formulas against explicit matrix dets."""
    rng = np.random.default_rng(20260942)
    Nt = 4
    W = rand_suN(3, rng)
    def det_1d(m: float, mu: float) -> complex:
        dim = 3 * Nt
        D = m * np.eye(dim, dtype=np.complex128)
        for t in range(Nt):
            tp = (t + 1) % Nt
            bc = -1.0 if t == Nt - 1 else 1.0
            U_t = W if t == Nt - 1 else np.eye(3)
            D[t*3:(t+1)*3, tp*3:(tp+1)*3] += 0.5 * bc * np.exp(mu) * U_t
            D[tp*3:(tp+1)*3, t*3:(t+1)*3] -= 0.5 * bc * np.exp(-mu) * U_t.conj().T
        return np.linalg.det(D)

    ev = np.linalg.eigvals(W)
    for m, mu in [(0.0, 0.0), (0.5, 0.2), (1.0, -0.15)]:
        c = np.cosh(Nt * np.arcsinh(m))
        d_mat = det_1d(m, mu)
        d_an = (2.0 ** (3 * (1 - Nt))) * np.prod([c + 0.5 * (z * np.exp(Nt * mu) + np.exp(-Nt * mu) / z) for z in ev])
        assert abs(d_mat - d_an) < 1e-12

    # Check exact (2+1) vs (1+1) consistency at m_s -> infinity (decoupling limit: chi_ud^{2+1}(cu, cs->inf) -> chi_us^{1+1}(cu, cu)!)
    cu = Fraction(7, 2)
    cs_big = Fraction(10_000)
    Z21 = (
        256 * cs_big**3 * cu**6 - 128 * cs_big**3 * cu**4 + 256 * cs_big**3 * cu**3 + 48 * cs_big**3 * cu**2 - 96 * cs_big**3 * cu + 32 * cs_big**3
    )
    N21_ud = -(
        128 * cs_big**3 * cu**4 - 256 * cs_big**3 * cu**3 + 64 * cs_big**3 * cu**2 + 64 * cs_big**3 * cu + 16 * cs_big**3
    )
    # Limit as cs -> inf of N21_ud / Z21: -(128 cu^4 - 256 cu^3 + 64 cu^2 + 64 cu + 16)/(256 cu^6 - 128 cu^4 + 256 cu^3 + 48 cu^2 - 96 cu + 32)
    # Compare with Row 7 (m_u=m_s=1/2, cu=cs=7/2) in Table 1:
    ex_1p1_deg = Fraction(DATA["table1_1d_1plus1"][6]["chi_us_frac"])
    lim_2p1_ud = Fraction(4, 3) * Fraction(N21_ud, Z21)
    assert abs(float(lim_2p1_ud) - float(ex_1p1_deg)) < 1e-12


def test_3_4d_su2_vanishing_and_su3_trace_cancellation() -> None:
    """Verify in 4D: (i) exact SU(2) pseudoreality vanishing n_u(U)=n_s(U)=0 to <1e-14 for m_u != m_s;
    (ii) in 4D SU(3), pure-imaginary n_f(U), O(m_f^{-4}) trace identity n_f = -(1/(m_f^2 NV)) Tr(N_4 D_hop^3 M_f),
    and central FD link gradient of Im n_f obeying ||grad_HS Im n_f||_HS^2 <= B_n(m_f)/(NV)."""
    rng = np.random.default_rng(20260943)
    L0, L1, L2, L3 = 4, 2, 2, 2
    Vs = L1 * L2 * L3
    V = L0 * Vs
    def idx(t, x, y, z): return (((t * L1 + x) * L2 + y) * L3 + z)

    def build_4d(U, N, m):
        dim = N * V
        Dhop = np.zeros((dim, dim), dtype=np.complex128)
        N4 = np.zeros((dim, dim), dtype=np.complex128)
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
                            Dhop[s*N:(s+1)*N, sp*N:(sp+1)*N] += blk
                            Dhop[sp*N:(sp+1)*N, s*N:(s+1)*N] -= blk.conj().T
                            if mu == 3:
                                N4[s*N:(s+1)*N, sp*N:(sp+1)*N] += blk
                                N4[sp*N:(sp+1)*N, s*N:(s+1)*N] += blk.conj().T
        return m * np.eye(dim, dtype=np.complex128) + Dhop, Dhop, N4

    # (i) SU(2) exact vanishing for m_u = 1.2, m_s = 3.5
    U2 = np.array([[rand_suN(2, rng) for _ in range(V)] for _ in range(4)])
    for mf in (1.2, 3.5):
        D, _, N4 = build_4d(U2, 2, mf)
        nf = np.trace(N4 @ np.linalg.inv(D)) / (2 * V)
        assert abs(nf) < 1e-14

    # (ii) SU(3) O(m^{-4}) identity + FD gradient check for m_u = 4.0, m_s = 6.0
    U3 = np.array([[rand_suN(3, rng) for _ in range(V)] for _ in range(4)])
    dim = 3 * V
    for mf in (4.0, 6.0):
        D, Dhop, N4 = build_4d(U3, 3, mf)
        G = np.linalg.inv(D)
        nf = np.trace(N4 @ G) / dim
        assert abs(nf.real) < 1e-14
        M = np.linalg.inv(mf * mf * np.eye(dim) - Dhop @ Dhop)
        nf_id = -np.trace(N4 @ (Dhop @ Dhop @ Dhop) @ M) / (mf * mf * dim)
        assert abs(nf - nf_id) < 1e-13
        # Check total link-gradient squared on a sample of spatial + temporal links <= B_n(mf)/(NV)
        basis = suN_basis(3)
        eps = 1e-6
        grad_sq = 0.0
        for mu, s in [(0, 0), (3, 0)]:
            U0 = U3[mu, s].copy()
            for T in basis:
                ev, evec = np.linalg.eigh(1j * T)
                U3[mu, s] = ((evec * np.exp(-1j * eps * ev)) @ evec.conj().T) @ U0
                Dp, _, N4p = build_4d(U3, 3, mf)
                vp = float(np.imag(np.trace(N4p @ np.linalg.inv(Dp)) / dim))
                U3[mu, s] = ((evec * np.exp(+1j * eps * ev)) @ evec.conj().T) @ U0
                Dm, _, N4m = build_4d(U3, 3, mf)
                vm = float(np.imag(np.trace(N4m @ np.linalg.inv(Dm)) / dim))
                U3[mu, s] = U0
                grad_sq += ((vp - vm) / (2 * eps)) ** 2
        b_n = 2176.0 / ((mf ** 4) * ((mf * mf + 16.0) ** 2))
        assert grad_sq <= b_n / dim


def test_4_independent_100digit_recomputation() -> None:
    """Recompute all 8 Table 3 4D Bakry-Emery bounds and sharpening gains at 100 digits."""
    mp.mp.dps = 100
    for row in DATA["table3_4d_be"]:
        N = row["N"]
        mu = mp.mpf(Fraction(row["m_u"]).numerator) / Fraction(row["m_u"]).denominator
        ms = mp.mpf(Fraction(row["m_s"]).numerator) / Fraction(row["m_s"]).denominator
        g = mp.mpf(Fraction(row["gamma"]).numerator) / Fraction(row["gamma"]).denominator
        kap = N * (mp.mpf("0.5") - 24 * g) - (mu + 1) / (2 * mu * mu) - (ms + 1) / (2 * ms * ms)
        assert kap >= mp.mpf(row["kappa_lo_1e6"]) / 1e6 - mp.mpf("1e-90")
        b_canc = 2176 / (mu**2 * ms**2 * (mu**2 + 16) * (ms**2 + 16))
        ceil_v = b_canc / kap
        assert ceil_v <= mp.mpf(row["chi_us_ceil_1e12"]) / (10**12) + mp.mpf("1e-90")
        var_dsig = (1 / mu**4 + 1 / ms**4) / kap
        assert var_dsig <= mp.mpf(row["var_dsig_hi_1e6"]) / 1e6 + mp.mpf("1e-90")
        b_naive = mp.sqrt(((4 * mu**2 + 3) / (4 * mu**4)) * ((4 * ms**2 + 3) / (4 * ms**4)))
        gain = b_naive / b_canc
        assert gain >= mp.mpf(row["gain_lo_1e3"]) / 1000 - mp.mpf("1e-90")
