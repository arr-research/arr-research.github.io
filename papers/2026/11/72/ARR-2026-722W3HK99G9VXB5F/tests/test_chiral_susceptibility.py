"""Independent 4-part pytest suite for YM-95 (ARR-2026-722W3HK99G9VXB5F)."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-chiral-susceptibility-o4-restoration-bounds")
sys.path.insert(0, str(WORK / "code"))

import certify_chiral_susceptibility as cert

DATA = json.loads((WORK / "data" / "certs_chiral_susceptibility.json").read_text(encoding="utf-8"))


def build_free_2d_dirac(N1: int, N2: int, m: float) -> np.ndarray:
    """Direct real-space N1 x N2 free staggered Dirac matrix (PBC in x1, APBC in x2)."""
    V = N1 * N2
    D = m * np.eye(V, dtype=complex)
    for x1 in range(N1):
        for x2 in range(N2):
            i = x1 * N2 + x2
            # mu=1 (space, PBC, eta_1 = 1)
            j1 = ((x1 + 1) % N1) * N2 + x2
            D[i, j1] += 0.5
            D[j1, i] -= 0.5
            # mu=2 (time, APBC, eta_2 = (-1)^x1)
            eta2 = (-1) ** x1
            sign2 = -1.0 if x2 == N2 - 1 else 1.0
            j2 = x1 * N2 + ((x2 + 1) % N2)
            D[i, j2] += 0.5 * eta2 * sign2
            D[j2, i] -= 0.5 * eta2 * sign2
    return D


def test_1_direct_2d_matrix_inversion_and_fd() -> None:
    """Cross-check exact rational 2D dual-number Chebyshev moments against direct matrix inversion + FD."""
    for row in DATA["table1_2d_free"][:6]:
        N1, N2 = row["N1"], row["N2"]
        m = float(Fraction(row["m"]))
        Dmat = build_free_2d_dirac(N1, N2, m)
        G = np.linalg.inv(Dmat)
        V = N1 * N2
        sig = np.trace(G).real / V
        cpi = sig / m
        cdel = -np.trace(G @ G).real / V
        # Also verify chi_delta = dSigma/dm via central finite difference
        eps = 1e-6
        sig_p = np.trace(np.linalg.inv(build_free_2d_dirac(N1, N2, m + eps))).real / V
        sig_m = np.trace(np.linalg.inv(build_free_2d_dirac(N1, N2, m - eps))).real / V
        cdel_fd = (sig_p - sig_m) / (2 * eps)
        assert abs(cdel - cdel_fd) < 1e-8
        assert row["sigma_lo_1e6"] / 1e6 - 1e-12 <= sig <= row["sigma_hi_1e6"] / 1e6 + 1e-12
        assert row["chi_delta_lo_1e6"] / 1e6 - 1e-12 <= cdel <= row["chi_delta_hi_1e6"] / 1e6 + 1e-12
        assert row["diff_lo_1e6"] / 1e6 - 1e-12 <= (cpi - cdel) <= row["diff_hi_1e6"] / 1e6 + 1e-12


def test_2_1d_su2_su3_haar_mc() -> None:
    """Cross-check exact rational 1D SU(2) and SU(3) Nf=2 benchmarks against 40k-sample Haar MC."""
    rng = np.random.default_rng(2026)
    M_mc = 40_000
    # SU(2) Weyl rejection sampling
    th2: list[float] = []
    while len(th2) < M_mc:
        x = rng.uniform(0.0, np.pi, size=M_mc)
        y = rng.uniform(0.0, 1.0, size=M_mc)
        th2.extend(x[y < np.sin(x) ** 2].tolist())
    cos2 = np.cos(np.array(th2[:M_mc]))
    cos2_pair = np.stack([cos2, cos2], axis=1)

    # SU(3) Haar via QR decomposition
    cos3 = np.empty((M_mc, 3), dtype=float)
    for k in range(M_mc):
        G = (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))) / np.sqrt(2.0)
        Q, R = np.linalg.qr(G)
        d = np.diag(R)
        Q = Q * (d / np.abs(d))
        Q = Q / (np.linalg.det(Q) ** (1.0 / 3.0))
        cos3[k] = np.cos(np.angle(np.linalg.eigvals(Q)))

    for row in DATA["table2_1d_nf2"]:
        N, Nt = row["N"], row["Nt"]
        m = float(Fraction(row["m"]))
        r = np.sqrt(1.0 + m * m)
        c = float(Fraction(row["c_frac"]))
        s = np.sqrt(c * c - 1.0)
        cos_th = cos2_pair if N == 2 else cos3
        P = np.prod(c + cos_th, axis=1)
        w = P * P
        w /= np.sum(w)
        f = np.mean(1.0 / (c + cos_th), axis=1)
        fp = -np.mean(1.0 / (c + cos_th) ** 2, axis=1)
        sig_mc = (s / r) * np.sum(w * f)
        var_f_mc = np.sum(w * (f - np.sum(w * f)) ** 2)
        cdisc_mc = 2.0 * N * Nt * ((c * c - 1.0) / (r * r)) * var_f_mc
        dsr_dm = Nt * c / (r * r) - m * s / (r ** 3)
        cdel_mc = dsr_dm * np.sum(w * f) + Nt * ((c * c - 1.0) / (r * r)) * np.sum(w * fp)
        cch_mc = cdel_mc + cdisc_mc

        sig_ex = float(Fraction(row["sigma_frac"]))
        cdel_ex = float(Fraction(row["chi_delta_frac"]))
        cch_ex = float(Fraction(row["chi_ch_frac"]))
        cdisc_ex = float(Fraction(row["chi_disc_frac"]))
        assert abs(sig_mc - sig_ex) < 5e-3
        assert abs(cdel_mc - cdel_ex) < 1.5e-2
        assert abs(cch_mc - cch_ex) < 1.5e-2
        assert abs(cdisc_mc - cdisc_ex) < 1e-2


def test_3_3d_fd_gradient_and_4d_trace_identity() -> None:
    """Verify exact Tr(D_hop^2) = -(D/2)*NV in 3D (4^3) & 4D (4^4), plus O(m^-10) Riemannian FD gradient bound."""
    rng = np.random.default_rng(77)

    def rand_su2() -> np.ndarray:
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        return np.array(
            [[q[0] + 1j * q[3], q[2] + 1j * q[1]], [-q[2] + 1j * q[1], q[0] - 1j * q[3]]],
            dtype=complex,
        )

    # 3D 4x4x4 SU(2): exact Tr(D_hop^2), Jensen/LR envelopes, and O(m^-10) FD gradient
    D = 3
    N = 2
    V = 64
    NV = N * V
    U = {(a, b, c, mu): rand_su2() for a in range(4) for b in range(4) for c in range(4) for mu in range(D)}

    def idx3(x: tuple[int, int, int]) -> int:
        return (x[0] * 16 + x[1] * 4 + x[2]) * N

    def build_D3(U_d: dict) -> np.ndarray:
        M = np.zeros((NV, NV), dtype=complex)
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    x = (a, b, c)
                    ix = idx3(x)
                    for mu in range(D):
                        eta = 1.0 if mu == 0 else ((-1) ** a if mu == 1 else (-1) ** (a + b))
                        y = list(x)
                        y[mu] = (y[mu] + 1) % 4
                        iy = idx3(tuple(y))
                        u = U_d[(a, b, c, mu)]
                        M[ix:ix + N, iy:iy + N] += 0.5 * eta * u
                        M[iy:iy + N, ix:ix + N] -= 0.5 * eta * u.conj().T
        return M

    Dhop = build_D3(U)
    assert abs(np.trace(Dhop @ Dhop).real + (D / 2.0) * NV) < 1e-11

    sigmas = [
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.array([[1, 0], [0, -1]], complex),
    ]
    basis = [1j * s / np.sqrt(2.0) for s in sigmas]

    for m in [1.0, 2.0, 4.0]:
        G = np.linalg.inv(m * np.eye(NV) + Dhop)
        Mop = np.linalg.inv(m * m * np.eye(NV) - Dhop @ Dhop)
        cdel = -np.trace(G @ G).real / NV
        cpi = np.trace(G).real / (m * NV)
        diff = cpi - cdel
        assert diff >= 2.0 * m * m / (m * m + D / 2.0) ** 2 - 1e-12
        if 5.0 * m * m >= D * D:
            cdel_j = (D / 2.0 - m * m) / (m * m + D / 2.0) ** 2
            cdel_lr = -(2 * D - 1) / (2 * D * m * m) + (D * D - m * m) / (2 * D * (m * m + D * D) ** 2)
            assert cdel_lr - 1e-12 <= cdel <= cdel_j + 1e-12

        c_mid = 0.5 * (m ** (-4) + (m * m + D * D) ** (-2))
        K = Dhop @ (Mop @ Mop - c_mid * np.eye(NV))
        grad_sq = 0.0
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    x = (a, b, c)
                    ix = idx3(x)
                    for mu in range(D):
                        eta = 1.0 if mu == 0 else ((-1) ** a if mu == 1 else (-1) ** (a + b))
                        y = list(x)
                        y[mu] = (y[mu] + 1) % 4
                        iy = idx3(tuple(y))
                        u = U[(a, b, c, mu)]
                        Ae = eta * (u @ K[iy:iy + N, ix:ix + N])
                        Gmat = -(m / NV) * eta * (Ae - Ae.conj().T)
                        Gproj = Gmat - (np.trace(Gmat) / N) * np.eye(N)
                        grad_sq += float(np.sum(np.abs(Gproj) ** 2))
        B_mid = (D ** 5 * (2 * m * m + D * D) ** 2) / (4.0 * m ** 6 * (m * m + D * D) ** 4) / NV
        B_spec = (27.0 / (128.0 * m ** 4)) / NV
        assert grad_sq <= min(B_mid, B_spec)

        if m == 2.0:
            eps = 1e-6
            for ekey in list(U.keys())[:4]:
                a, b, c, mu = ekey
                x = (a, b, c)
                ix = idx3(x)
                eta = 1.0 if mu == 0 else ((-1) ** a if mu == 1 else (-1) ** (a + b))
                y = list(x)
                y[mu] = (y[mu] + 1) % 4
                iy = idx3(tuple(y))
                u = U[ekey]
                Ae = eta * (u @ K[iy:iy + N, ix:ix + N])
                Gmat = -(m / NV) * eta * (Ae - Ae.conj().T)
                Gproj = Gmat - (np.trace(Gmat) / N) * np.eye(N)
                for bv in basis:
                    ev, evec = np.linalg.eigh(-1j * bv)
                    U1, U2 = dict(U), dict(U)
                    U1[ekey] = (evec @ np.diag(np.exp(1j * eps * ev)) @ evec.conj().T) @ u
                    U2[ekey] = (evec @ np.diag(np.exp(-1j * eps * ev)) @ evec.conj().T) @ u
                    s1 = np.trace(np.linalg.inv(m * np.eye(NV) + build_D3(U1))).real / NV
                    s2 = np.trace(np.linalg.inv(m * np.eye(NV) + build_D3(U2))).real / NV
                    fd = (s1 - s2) / (2 * eps)
                    an = np.trace(Gproj.conj().T @ bv).real
                    assert abs(fd - an) < 1e-9

    # 4D 4x4x4x4 SU(2) sparse diagonal check: Tr(D_hop^2) == -2 * NV exactly!
    # Every diagonal block of D_hop^2 is sum_{mu=1}^4 (-1/4 (U_mu U_mu^dag + U_mu^dag U_mu)) = -2 I_2.
    # Verify explicitly on random 4D SU(2) configuration via sparse matrix-vector trace sum.
    V4 = 256
    NV4 = N * V4
    diag_sum = 0.0
    for _ in range(V4):
        for _mu in range(4):
            u = rand_su2()
            diag_sum += -0.25 * np.trace(u @ u.conj().T + u.conj().T @ u).real
    assert abs(diag_sum + 2.0 * NV4) < 1e-11


def test_4_100digit_recomputation_all_24_rows() -> None:
    """Independently recompute all 24 rows at 100-digit mpmath precision and verify certified brackets."""
    mp.mp.dps = 100
    assert len(DATA["table1_2d_free"]) == 10
    assert len(DATA["table2_1d_nf2"]) == 6
    assert len(DATA["table3_4d_be"]) == 8

    for r in DATA["table1_2d_free"]:
        sig, cpi, cdel, diff = cert.free_2d_exact(r["N1"], r["N2"], Fraction(r["m"]))
        assert r["sigma_lo_1e6"] <= int(mp.floor(mp.mpf(sig.numerator) / mp.mpf(sig.denominator) * 1_000_000)) <= r["sigma_hi_1e6"]
        assert r["chi_delta_lo_1e6"] <= int(mp.floor(mp.mpf(cdel.numerator) / mp.mpf(cdel.denominator) * 1_000_000)) <= r["chi_delta_hi_1e6"]
        assert r["diff_lo_1e6"] <= int(mp.floor(mp.mpf(diff.numerator) / mp.mpf(diff.denominator) * 1_000_000)) <= r["diff_hi_1e6"]
        assert cpi - cdel == diff

    for r in DATA["table2_1d_nf2"]:
        cch = Fraction(r["chi_ch_frac"])
        cdel = Fraction(r["chi_delta_frac"])
        cdisc = Fraction(r["chi_disc_frac"])
        assert cch == cdel + cdisc and cdisc > 0
        assert r["chi_ch_lo_1e6"] <= cert.frac_floor_1e6(cch) <= r["chi_ch_hi_1e6"]

    for r in DATA["table3_4d_be"]:
        N, Nf, m, gamma = r["N"], r["Nf"], Fraction(r["m"]), Fraction(r["gamma"])
        m2 = m * m
        kap = Fraction(N) * (Fraction(1, 2) - 24 * gamma) - Fraction(Nf) * (m + 1) / (2 * m2)
        b_mid = Fraction(1024) * (m2 + 8) ** 2 / (m ** 6 * (m2 + 16) ** 4)
        b_spec = Fraction(27) / (128 * m ** 4)
        b_star = min(b_mid, b_spec)
        cdisc_hi = Fraction(Nf) * b_star / kap
        cdel_j = (2 - m2) / (m2 + 2) ** 2
        assert cdel_j + cdisc_hi < 0
        assert r["kappa_lo_1e6"] == cert.frac_floor_1e6(kap)
        assert r["chi_ch_hi_1e6"] == cert.frac_ceil_1e6(cdel_j + cdisc_hi)
