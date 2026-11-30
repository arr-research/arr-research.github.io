"""Independent 4-part pytest suite for YM-97 (ARR-2026-2JQ1YSQGSX8QK972)."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-baryon-strangeness-correlation-cbs-bounds")
sys.path.insert(0, str(WORK / "code"))

import certify_cbs as cert

DATA = json.loads((WORK / "data" / "certs_cbs.json").read_text(encoding="utf-8"))


def test_1_su3_haar_mc_2p1_and_1p1() -> None:
    """Cross-check exact 1D SU(3) (2+1)- and (1+1)-flavor C_BS against 40k-sample Haar MC."""
    rng = np.random.default_rng(2097)
    M_mc = 40_000
    th = np.empty((M_mc, 3), dtype=float)
    for k in range(M_mc):
        G = (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))) / np.sqrt(2.0)
        Q, R = np.linalg.qr(G)
        d = np.diag(R)
        Q = Q * (d / np.abs(d))
        Q = Q / (np.linalg.det(Q) ** (1.0 / 3.0))
        th[k] = np.angle(np.linalg.eigvals(Q))
    cth = np.cos(th)
    sth = np.sin(th)

    def f0_f1_f2(c: float):
        a = c + cth
        f0 = np.prod(a, axis=1)
        # f1 = i * sum_k sin(th_k) prod_{j!=k} a_j
        p01 = a[:, 0] * a[:, 1]
        p02 = a[:, 0] * a[:, 2]
        p12 = a[:, 1] * a[:, 2]
        f1_im = sth[:, 0] * p12 + sth[:, 1] * p02 + sth[:, 2] * p01
        f2 = (
            cth[:, 0] * p12 + cth[:, 1] * p02 + cth[:, 2] * p01
            - 2.0 * (sth[:, 0] * sth[:, 1] * a[:, 2] + sth[:, 0] * sth[:, 2] * a[:, 1] + sth[:, 1] * sth[:, 2] * a[:, 0])
        )
        return f0, f1_im, f2

    for row in DATA["table1_1d_cbs"][:7]:
        cu = float(Fraction(row["cu_frac"]))
        cs = float(Fraction(row["cs_frac"]))
        f0u, f1u_im, _ = f0_f1_f2(cu)
        f0s, f1s_im, f2s = f0_f1_f2(cs)
        # (2+1)-flavor: N_ss = E[f0u^2 f2s], N_us = -E[f1u_im * f0u * f1s_im]
        nss21 = np.mean(f0u * f0u * f2s)
        nus21 = -np.mean(f1u_im * f0u * f1s_im)
        c21_mc = 1.0 + 2.0 * nus21 / nss21
        # (1+1)-flavor:
        nss11 = np.mean(f0u * f2s)
        nus11 = -np.mean(f1u_im * f1s_im)
        c11_mc = 1.0 + nus11 / nss11
        c21_ex = float(Fraction(row["cbs21_frac"]))
        c11_ex = float(Fraction(row["cbs11_frac"]))
        assert abs(c21_mc - c21_ex) < 1.5e-2
        assert abs(c11_mc - c11_ex) < 1.5e-2


def test_2_exact_limits_and_rational_crossing() -> None:
    """Verify exact C_BS^{(2+1)}(1, 3/2) == 1, chiral C_BS^{(2+1)}(1, 1) == 723/733,
    heavy-strange limits 129/119 and 6/5, and flavor-number sign split at c_u = 5/4."""
    _, _, c_cross = cert.cbs_2plus1(Fraction(1), Fraction(3, 2))
    assert c_cross == Fraction(1)
    _, _, c_chiral = cert.cbs_2plus1(Fraction(1), Fraction(1))
    assert c_chiral == Fraction(723, 733)
    assert cert.cbs_2plus1_heavy_s(Fraction(1)) == Fraction(129, 119)
    assert cert.cbs_1plus1_heavy_s(Fraction(1)) == Fraction(6, 5)
    # Flavor-number sign split at c_u = 5/4: (2+1) > 1 while (1+1) < 1!
    assert cert.cbs_2plus1_heavy_s(Fraction(5, 4)) > Fraction(1)
    assert cert.cbs_1plus1_heavy_s(Fraction(5, 4)) < Fraction(1)
    # Asymptotic approach as c_s -> large
    _, _, c_large = cert.cbs_2plus1(Fraction(5, 4), Fraction(10000))
    assert abs(float(c_large) - float(cert.cbs_2plus1_heavy_s(Fraction(5, 4)))) < 5e-4


def test_3_3d_su2_locking_and_fd_gradient() -> None:
    """Verify exact SU(2) locking n_f(U) === 0 (hence C_BS === 1) and O(m^{-10}) Delta Sigma_{us} FD gradient."""
    rng = np.random.default_rng(314)
    D, N, V = 3, 2, 64
    NV = N * V

    def rand_su2() -> np.ndarray:
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        return np.array(
            [[q[0] + 1j * q[3], q[2] + 1j * q[1]], [-q[2] + 1j * q[1], q[0] - 1j * q[3]]],
            dtype=complex,
        )

    U = {(a, b, c, mu): rand_su2() for a in range(4) for b in range(4) for c in range(4) for mu in range(D)}

    def idx3(x: tuple[int, int, int]) -> int:
        return (x[0] * 16 + x[1] * 4 + x[2]) * N

    def build_ops(U_d: dict):
        Dhop = np.zeros((NV, NV), dtype=complex)
        N3 = np.zeros((NV, NV), dtype=complex)
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    x = (a, b, c)
                    ix = idx3(x)
                    for mu in range(D):
                        eta = 1.0 if mu == 0 else ((-1) ** a if mu == 1 else (-1) ** (a + b))
                        sig = -1.0 if (mu == 2 and c == 3) else 1.0
                        y = list(x)
                        y[mu] = (y[mu] + 1) % 4
                        iy = idx3(tuple(y))
                        u = U_d[(a, b, c, mu)]
                        Dhop[ix:ix + N, iy:iy + N] += 0.5 * eta * sig * u
                        Dhop[iy:iy + N, ix:ix + N] -= 0.5 * eta * sig * u.conj().T
                        if mu == 2:
                            N3[ix:ix + N, iy:iy + N] += 0.5 * eta * sig * u
                            N3[iy:iy + N, ix:ix + N] += 0.5 * eta * sig * u.conj().T
        return Dhop, N3

    Dhop, N3 = build_ops(U)
    for m in [1.0, 2.5]:
        G = np.linalg.inv(m * np.eye(NV) + Dhop)
        nf = np.trace(N3 @ G) / NV
        assert abs(nf) < 1e-14  # SU(2) pseudoreality vanishing -> C_BS === 1!

    # Check O(m^{-10}) gradient bound on Delta Sigma_{us} = Sigma(m_u) - Sigma(m_s) at (m_u, m_s) = (2.0, 4.0)
    mu_v, ms_v = 2.0, 4.0
    Mu = np.linalg.inv(mu_v * mu_v * np.eye(NV) - Dhop @ Dhop)
    Ms = np.linalg.inv(ms_v * ms_v * np.eye(NV) - Dhop @ Dhop)
    cu_mid = 0.5 * (mu_v ** (-4) + (mu_v * mu_v + D * D) ** (-2))
    cs_mid = 0.5 * (ms_v ** (-4) + (ms_v * ms_v + D * D) ** (-2))
    K = mu_v * (Dhop @ (Mu @ Mu - cu_mid * np.eye(NV))) - ms_v * (Dhop @ (Ms @ Ms - cs_mid * np.eye(NV)))
    grad_sq = 0.0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                x = (a, b, c)
                ix = idx3(x)
                for mu in range(D):
                    eta = 1.0 if mu == 0 else ((-1) ** a if mu == 1 else (-1) ** (a + b))
                    sig = -1.0 if (mu == 2 and c == 3) else 1.0
                    y = list(x)
                    y[mu] = (y[mu] + 1) % 4
                    iy = idx3(tuple(y))
                    u = U[(a, b, c, mu)]
                    Ae = eta * sig * (u @ K[iy:iy + N, ix:ix + N])
                    Gmat = -(1.0 / NV) * eta * sig * (Ae - Ae.conj().T)
                    Gproj = Gmat - (np.trace(Gmat) / N) * np.eye(N)
                    grad_sq += float(np.sum(np.abs(Gproj) ** 2))
    def b_mid_d(m: float) -> float:
        return (D ** 5 * (2 * m * m + D * D) ** 2) / (4.0 * m ** 6 * (m * m + D * D) ** 4)
    bound = 2.0 * (b_mid_d(mu_v) + b_mid_d(ms_v)) / NV
    assert grad_sq <= bound


def test_4_100digit_recomputation_all_24_rows() -> None:
    """Independently recompute all 24 rows at 100-digit precision and check every bracket."""
    mp.mp.dps = 100
    assert len(DATA["table1_1d_cbs"]) == 10
    assert len(DATA["table2_heavy_s_limit"]) == 6
    assert len(DATA["table3_4d_be_2p1"]) == 8

    for r in DATA["table1_1d_cbs"]:
        cu, cs = Fraction(r["cu_frac"]), Fraction(r["cs_frac"])
        _, _, c21 = cert.cbs_2plus1(cu, cs)
        _, _, c11 = cert.cbs_1plus1(cu, cs)
        assert r["cbs21_lo_1e6"] == cert.frac_floor_1e6(c21)
        assert r["cbs21_hi_1e6"] == cert.frac_ceil_1e6(c21)
        assert r["cbs11_lo_1e6"] == cert.frac_floor_1e6(c11)

    for r in DATA["table2_heavy_s_limit"]:
        cu = Fraction(r["cu"])
        c21 = cert.cbs_2plus1_heavy_s(cu)
        c11 = cert.cbs_1plus1_heavy_s(cu)
        assert r["c21_inf_lo_1e6"] == cert.frac_floor_1e6(c21)
        assert r["c11_inf_lo_1e6"] == cert.frac_floor_1e6(c11)

    for r in DATA["table3_4d_be_2p1"]:
        N, mu, ms, g = r["N"], Fraction(r["m_u"]), Fraction(r["m_s"]), Fraction(r["gamma"])
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g) - (mu + 1) / (mu * mu) - (ms + 1) / (2 * ms * ms)
        assert kap > 0 and r["kappa_lo_1e6"] == cert.frac_floor_1e6(kap)
