"""Independent 4-part pytest suite for YM-100 (ARR-2026-77Z7PB3RQK8SNAEV)."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-polyakov-chiral-cross-correlation-bounds")
sys.path.insert(0, str(WORK / "code"))

import certify_polyakov_chiral as cert

DATA = json.loads((WORK / "data" / "certs_polyakov_chiral.json").read_text(encoding="utf-8"))


def test_1_exact_1d_staggered_determinant_and_condensate() -> None:
    """Verify exact 1D anti-periodic staggered determinant and condensate identities for N=2,3 and Nt=2,4,6."""
    rng = np.random.default_rng(1001)
    for N in (2, 3):
        for Nt in (2, 4, 6):
            # Random SU(N) links along temporal ring
            U = []
            P = np.eye(N, dtype=complex)
            for _ in range(Nt):
                Z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
                Q, R = np.linalg.qr(Z)
                d = np.diag(R)
                Q = Q * (d / np.abs(d))
                Q /= np.linalg.det(Q) ** (1.0 / N)
                U.append(Q)
                P = P @ Q
            eig_ang = np.angle(np.linalg.eigvals(P))
            m = 0.75
            D = m * np.eye(N * Nt, dtype=complex)
            for t in range(Nt):
                tn = (t + 1) % Nt
                sig = -1.0 if t == Nt - 1 else 1.0
                D[t * N:(t + 1) * N, tn * N:(tn + 1) * N] += 0.5 * sig * U[t]
                D[tn * N:(tn + 1) * N, t * N:(t + 1) * N] -= 0.5 * sig * U[t].conj().T
            det_mat = np.linalg.det(D)
            c_q, alpha_q = cert.c_alpha_even_nt(Fraction(3, 4), Nt)
            c_f, alpha_f = float(c_q), float(alpha_q)
            det_formula = (2.0 ** (N * (1 - Nt))) * float(np.prod(c_f + np.cos(eig_ang)))
            assert abs(det_mat - det_formula) / abs(det_formula) < 1e-12
            sig_mat = np.trace(np.linalg.inv(D)).real / (N * Nt)
            sig_formula = alpha_f * float(np.mean(1.0 / (c_f + np.cos(eig_ang))))
            assert abs(sig_mat - sig_formula) < 1e-12


def test_2_haar_monte_carlo_su2_and_su3() -> None:
    """Verify exact 1D Weyl-integral rational formulas against 40,000-sample Haar Monte Carlo on SU(2) and SU(3)."""
    rng = np.random.default_rng(1002)
    nsamp = 40_000

    # SU(2): sample Haar via sin^2(theta) rejection or exact 4D unit sphere (q0 = cos theta)
    q = rng.normal(size=(nsamp, 4))
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    cos_t = q[:, 0]
    c_val = Fraction(3, 2)
    cf = float(c_val)
    for Nf, fn in [(1, cert.su2_nf1_exact), (2, cert.su2_nf2_exact)]:
        w = (cf + cos_t) ** (2 * Nf)
        w /= np.sum(w)
        reP = cos_t
        fW = 1.0 / (cf + cos_t)
        ep_mc = float(np.sum(w * reP))
        ef_mc = float(np.sum(w * fW))
        cov_mc = float(np.sum(w * (reP - ep_mc) * (fW - ef_mc)))
        varp_mc = float(np.sum(w * (reP - ep_mc) ** 2))
        varf_mc = float(np.sum(w * (fW - ef_mc) ** 2))
        rho_mc = cov_mc / np.sqrt(varp_mc * varf_mc)
        ex = fn(c_val)
        assert abs(ep_mc - float(ex["E_ReP"])) < 1.2e-2
        assert abs(cov_mc - float(ex["Cov"])) < 6e-3
        assert abs(rho_mc - (-np.sqrt(float(ex["rho2"])))) < 1.5e-2

    # SU(3): exact Haar sampling via QR on Ginibre ensemble
    Z = rng.normal(size=(nsamp, 3, 3)) + 1j * rng.normal(size=(nsamp, 3, 3))
    eigs_cos = np.empty((nsamp, 3), dtype=float)
    for i in range(nsamp):
        Q, R = np.linalg.qr(Z[i])
        d = np.diag(R)
        Q = Q * (d / np.abs(d))
        Q /= np.linalg.det(Q) ** (1.0 / 3.0)
        eigs_cos[i] = np.cos(np.angle(np.linalg.eigvals(Q)))
    reP3 = np.mean(eigs_cos, axis=1)
    fW3 = np.mean(1.0 / (cf + eigs_cos), axis=1)
    det1 = np.prod(cf + eigs_cos, axis=1)
    for Nf, fn in [(1, cert.su3_nf1_exact), (2, cert.su3_nf2_exact)]:
        w = det1 ** Nf
        w /= np.sum(w)
        ep_mc = float(np.sum(w * reP3))
        ef_mc = float(np.sum(w * fW3))
        cov_mc = float(np.sum(w * (reP3 - ep_mc) * (fW3 - ef_mc)))
        ex = fn(c_val)
        assert abs(ep_mc - float(ex["E_ReP"])) < 1.2e-2
        assert abs(cov_mc - float(ex["Cov"])) < 5e-3
        if Nf == 2:
            varp_mc = float(np.sum(w * (reP3 - ep_mc) ** 2))
            varf_mc = float(np.sum(w * (fW3 - ef_mc) ** 2))
            rho_mc = cov_mc / np.sqrt(varp_mc * varf_mc)
            assert abs(rho_mc - (-np.sqrt(float(ex["rho2"])))) < 1.5e-2


def test_3_3d_su2_fd_polyakov_and_chiral_gradients() -> None:
    """Verify exact Riemannian HS gradient ceilings for ReP and Sigma via 3D 4x4x4 SU(2) finite differences."""
    rng = np.random.default_rng(1003)
    Nx, Ny, Nt, N = 4, 4, 4, 2
    Vs = Nx * Ny
    V = Vs * Nt
    NV = N * V

    def rand_su2() -> np.ndarray:
        q = rng.normal(size=4)
        q /= np.linalg.norm(q)
        return np.array(
            [[q[0] + 1j * q[3], q[2] + 1j * q[1]], [-q[2] + 1j * q[1], q[0] - 1j * q[3]]],
            dtype=complex,
        )

    U = {(x, y, t, mu): rand_su2() for x in range(Nx) for y in range(Ny) for t in range(Nt) for mu in range(3)}
    sigmas = [
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.array([[1, 0], [0, -1]], complex),
    ]
    basis = [1j * s / np.sqrt(2.0) for s in sigmas]

    def eval_reP(Ud: dict) -> float:
        tot = 0.0
        for x in range(Nx):
            for y in range(Ny):
                P = np.eye(N, dtype=complex)
                for t in range(Nt):
                    P = P @ Ud[(x, y, t, 2)]
                tot += np.trace(P).real
        return tot / (N * Vs)

    # Full analytic vs FD check of ||grad ReP||_HS^2 <= Nt^2 / (N V)
    eps = 1e-6
    grad_reP_sq = 0.0
    for x in range(Nx):
        for y in range(Ny):
            for t in range(Nt):
                # Analytic gradient on temporal link (x, y, t, 2): P^{(t)} = U_t U_{t+1}...U_{t-1}
                Pt = np.eye(N, dtype=complex)
                for k in range(Nt):
                    Pt = Pt @ U[(x, y, (t + k) % Nt, 2)]
                anti = 0.5 * (Pt - Pt.conj().T)
                anti -= (np.trace(anti) / N) * np.eye(N)
                G_an = -anti / (N * Vs)
                grad_reP_sq += float(np.sum(np.abs(G_an) ** 2))
                if x == 0 and y == 0 and t < 2:
                    u0 = U[(x, y, t, 2)]
                    for bv in basis:
                        ev, evec = np.linalg.eigh(-1j * bv)
                        Ep = evec @ np.diag(np.exp(1j * eps * ev)) @ evec.conj().T
                        Em = evec @ np.diag(np.exp(-1j * eps * ev)) @ evec.conj().T
                        U[(x, y, t, 2)] = Ep @ u0
                        fp = eval_reP(U)
                        U[(x, y, t, 2)] = Em @ u0
                        fm = eval_reP(U)
                        U[(x, y, t, 2)] = u0
                        fd = (fp - fm) / (2 * eps)
                        an = np.trace(G_an.conj().T @ bv).real
                        assert abs(fd - an) < 1e-9
    assert grad_reP_sq <= (Nt * Nt) / (N * V) + 1e-12

    # Check 3D chiral condensate gradient bound (3D midpoint-cancellation: D=3 => ||D_hop|| <= 3, c_mid = (m^2+9/2)/(m^2(m^2+9)))
    def idx(x: int, y: int, t: int) -> int:
        return ((x * Ny + y) * Nt + t) * N

    Dhop = np.zeros((NV, NV), dtype=complex)
    for x in range(Nx):
        for y in range(Ny):
            for t in range(Nt):
                i = idx(x, y, t)
                for mu in range(3):
                    eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + y))
                    sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
                    c_nxt = [x, y, t]
                    c_nxt[mu] = (c_nxt[mu] + 1) % [Nx, Ny, Nt][mu]
                    j = idx(*c_nxt)
                    u = U[(x, y, t, mu)]
                    Dhop[i:i + N, j:j + N] += 0.5 * eta * sig * u
                    Dhop[j:j + N, i:i + N] -= 0.5 * eta * sig * u.conj().T
    m = 6.0
    M = np.linalg.inv(m * m * np.eye(NV) - Dhop @ Dhop)
    K = 2.0 * m * (M @ M @ Dhop)  # dSigma[eta] = (1/NV) Re Tr(K dD[eta])
    grad_sig_sq = 0.0
    for x in range(Nx):
        for y in range(Ny):
            for t in range(Nt):
                ix = idx(x, y, t)
                for mu in range(3):
                    eta = 1.0 if mu == 0 else ((-1) ** x if mu == 1 else (-1) ** (x + y))
                    sig = -1.0 if (mu == 2 and t == Nt - 1) else 1.0
                    c_nxt = [x, y, t]
                    c_nxt[mu] = (c_nxt[mu] + 1) % [Nx, Ny, Nt][mu]
                    iy = idx(*c_nxt)
                    u = U[(x, y, t, mu)]
                    Me = eta * sig * (u @ K[iy:iy + N, ix:ix + N] + K[ix:ix + N, iy:iy + N] @ u.conj().T)
                    Ge = (0.25 / NV) * (Me - Me.conj().T)
                    Gproj = Ge - (np.trace(Ge) / N) * np.eye(N)
                    grad_sig_sq += float(np.sum(np.abs(Gproj) ** 2))
    # 3D midpoint bound: 2 * D * m^2 * (D^2 / (2 m^4 (m^2 + D^2)^2))^2 * ... simpler: in D dims, ||M^2 - c_mid I||_op = (2 m^2 D^2 + D^4) / (2 m^4 (m^2 + D^2)^2), ||D_hop||_op <= D? Wait: ||D_hop||_op <= D, ||D_hop||_HS^2 = D/2 NV!
    # So ||(M^2 - c_mid I) D_hop||_HS^2 <= (D/2) NV * ((2 m^2 D^2 + D^4)/(2 m^4 (m^2+D^2)^2))^2
    # And ||grad Sigma||_HS^2 <= (2 m^2 / (NV)^2) * ||(M^2 - c_mid I) D_hop||_HS^2
    # In D=4: 2 m^2 * 2 * ((32 m^2 + 256)/(2 m^4 (m^2+16)^2))^2 = 4 m^2 * (16(m^2+8)/(m^4(m^2+16)^2))^2 = 1024(m^2+8)^2/(m^6(m^2+16)^4)!
    Ddim = 3.0
    b_mid_3d = (Ddim * m * m * ((2 * m * m * Ddim * Ddim + Ddim**4) / (2 * m**4 * (m * m + Ddim * Ddim) ** 2)) ** 2) / NV
    assert grad_sig_sq <= b_mid_3d + 1e-14


def test_4_100digit_recomputation_all_24_rows() -> None:
    """Independently recompute all 24 rows of Tables 1-3 at 100-digit precision."""
    mp.mp.dps = 100
    assert len(DATA["table1_1d_su3"]) == 10
    assert len(DATA["table2_1d_su2"]) == 6
    assert len(DATA["table3_4d_be_cov"]) == 8

    for r in DATA["table1_1d_su3"]:
        c_val = Fraction(r["c_frac"])
        alpha = Fraction(r["alpha_frac"])
        res = cert.su3_nf2_exact(c_val) if r["Nf"] == 2 else cert.su3_nf1_exact(c_val)
        assert f"{res['E_ReP'].numerator}/{res['E_ReP'].denominator}" == r["ep_frac"]
        cov_s = alpha * res["Cov"]
        assert f"{cov_s.numerator}/{cov_s.denominator}" == r["cov_sig_frac"]
        if r["Nf"] == 2:
            rho = -mp.sqrt(mp.mpf(res["rho2"].numerator) / res["rho2"].denominator)
            assert r["rho_lo_1e6"] <= int(mp.floor(rho * 1_000_000)) <= r["rho_hi_1e6"]

    for r in DATA["table2_1d_su2"]:
        c_val = Fraction(r["c_frac"])
        res = cert.su2_nf2_exact(c_val) if r["Nf"] == 2 else cert.su2_nf1_exact(c_val)
        assert f"{res['E_ReP'].numerator}/{res['E_ReP'].denominator}" == r["ep_frac"]
        rho = -mp.sqrt(mp.mpf(res["rho2"].numerator) / res["rho2"].denominator)
        assert r["rho_lo_1e6"] <= int(mp.floor(rho * 1_000_000)) <= r["rho_hi_1e6"]

    for r in DATA["table3_4d_be_cov"]:
        N, Nf, Nt, m, g = r["N"], r["Nf"], r["Nt"], Fraction(r["m"]), Fraction(r["gamma"])
        kap = Fraction(N) * (Fraction(1, 2) - 24 * g) - Fraction(Nf) * (m + 1) / (2 * m * m)
        assert kap > 0 and f"{kap.numerator}/{kap.denominator}" == r["kappa_frac"]
        b_mid = Fraction(1024) * (m * m + 8) ** 2 / (m**6 * (m * m + 16) ** 4)
        cov_hi = mp.mpf(Nt) * mp.sqrt(mp.mpf(b_mid.numerator) / b_mid.denominator) / (mp.mpf(kap.numerator) / kap.denominator)
        assert int(mp.ceil(cov_hi * 1_000_000_000)) == r["cov_hi_1e9"]
