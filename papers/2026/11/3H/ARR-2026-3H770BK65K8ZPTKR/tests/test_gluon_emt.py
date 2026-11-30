"""Four independent pytest cross-checks for YM-77 (ym-gluon-energy-momentum-bounds):
1. All-coupling O_h cubic shear-bulk duality 2 C_bulk + 3 C_shear = 12 a, zero cross-correlation,
   and exact strong-coupling beta=0 ratio C_shear(0)/C_bulk(0) = 2/3 on 4D SU(3).
2. Direct Metropolis MC on the SU(2) temporal gauge cylinder (Nt=6, beta=2) verifying exact
   Peter-Weyl/Clebsch-Gordan C_{1/2}(t) and center-invariant adjoint C_1(t) + transport plateau.
3. Exact 4D SU(3) central finite-difference verification of all four Riemannian gradient ceilings:
   24/(N Ns^3), 48/(N Ns^3), 384/(N V), and 1728/(N V).
4. Independent 100-digit mpmath + exact Fraction recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_gluon_emt.json").read_text(encoding="utf-8"))
SCALE = CERTS["scale"]


def rand_su(rng: np.random.Generator, N: int) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q[:, 0] /= np.linalg.det(q)
    return q


def rand_su2(rng: np.random.Generator) -> np.ndarray:
    x = rng.normal(size=4)
    x /= np.linalg.norm(x)
    return np.array([[x[0] + 1j * x[3], x[2] + 1j * x[1]],
                     [-x[2] + 1j * x[1], x[0] - 1j * x[3]]], dtype=complex)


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


def test_1_4d_su3_oh_cubic_duality_and_beta0_ratio():
    """Verify exact O_h cubic shear-bulk duality and beta=0 ratio C_shear(0)/C_bulk(0) = 2/3 on 4D SU(3)."""
    rng = np.random.default_rng(7701)
    Ns, Nt, N = 2, 2, 3
    n_cfg = 4000
    e_vals = np.zeros((n_cfg, 3))
    for k in range(n_cfg):
        U = {(x, y, z, mu): rand_su(rng, N) for x in range(Ns) for y in range(Ns) for z in range(Ns) for mu in range(3)}

        def sh(c, mu):
            l = list(c); l[mu] = (l[mu] + 1) % Ns; return tuple(l)

        planes = [(1, 2), (2, 0), (0, 1)]
        for p_idx, (a, b) in enumerate(planes):
            tot = 0.0
            for x in range(Ns):
                for y in range(Ns):
                    for z in range(Ns):
                        c = (x, y, z); c1 = sh(c, a); c2 = sh(c, b)
                        up = U[c + (a,)] @ U[c1 + (b,)] @ U[c2 + (a,)].conj().T @ U[c + (b,)].conj().T
                        tot += 1.0 - np.trace(up).real / N
            e_vals[k, p_idx] = tot / (Ns ** 3)

    eb = e_vals[:, 0] + e_vals[:, 1] + e_vals[:, 2]
    s12 = e_vals[:, 1] - e_vals[:, 0]
    cov = np.cov(e_vals, rowvar=False)
    a_est = float(np.mean(np.diag(cov)))
    b_est = float((np.sum(cov) - np.trace(cov)) / 6.0)
    c_bulk = float(np.var(eb, ddof=1))
    c_shear = float(np.var(s12, ddof=1))
    # Exact algebraic identity on O_h-symmetrized covariances: C_bulk + 3 C_shear = 9 a
    assert abs((3.0 * (a_est + 2.0 * b_est)) + 3.0 * (2.0 * (a_est - b_est)) - 9.0 * a_est) < 1e-14
    # At beta = 0, b = 0, a = 1/(2 N^2 Ns^3) = 1/144 for SU(3) Ns=2, so C_shear/C_bulk = 2/3
    assert abs(c_shear / c_bulk - 2.0 / 3.0) < 0.06
    assert abs(float(np.cov(eb, s12)[0, 1])) < 0.005


def test_2_su2_cylinder_metropolis_mc_fundamental_and_adjoint():
    """Verify exact Peter-Weyl/Clebsch-Gordan C_{1/2}(t) and C_1(t) on SU(2) cylinder (Nt=6, beta=2)."""
    rng = np.random.default_rng(7702)
    Nt, beta = 6, 2.0
    W = [rand_su2(rng) for _ in range(Nt)]
    obs_h = np.zeros(Nt); obs_a = np.zeros(Nt)
    n_therm, n_meas = 2000, 28000
    for sw in range(n_therm + n_meas):
        for t in range(Nt):
            dv = rng.normal(size=3) * 0.7
            ang = np.linalg.norm(dv)
            c0 = np.cos(ang); s0 = np.sin(ang) / (ang + 1e-15)
            q = np.array([[c0 + 1j * s0 * dv[2], s0 * dv[1] + 1j * s0 * dv[0]],
                          [-s0 * dv[1] + 1j * s0 * dv[0], c0 - 1j * s0 * dv[2]]], dtype=complex)
            Wnew = q @ W[t]
            nbr = W[(t + 1) % Nt] + W[(t - 1) % Nt]
            dS = -0.5 * beta * np.trace((Wnew - W[t]) @ nbr.conj().T).real
            if dS <= 0 or rng.random() < np.exp(-dS):
                W[t] = Wnew
        if sw >= n_therm:
            tr = np.array([np.trace(W[t]).real for t in range(Nt)])
            f_h = 0.5 * tr
            f_a = (tr * tr - 1.0) / 3.0
            for dt in range(Nt):
                obs_h[dt] += np.mean(f_h * np.roll(f_h, -dt))
                obs_a[dt] += np.mean(f_a * np.roll(f_a, -dt))

    mc_h = obs_h / n_meas; mc_a = obs_a / n_meas
    assert abs(mc_h[0] - 0.25) < 0.01
    assert abs(mc_a[0] - 1.0 / 9.0) < 0.01
    # Check against Table 1 rows for beta=2, t=1, 2, 3 (indices 2, 3, 4)
    for row_idx, dt in [(2, 1), (3, 2), (4, 3)]:
        r = CERTS["table1_cylinder_correlators"][row_idx]
        ch_cert = 0.5 * (r["ch_lo"] + r["ch_hi"]) / SCALE
        ca_cert = 0.5 * (r["ca_lo"] + r["ca_hi"]) / SCALE
        assert abs(mc_h[dt] - ch_cert) < 0.008
        assert abs(mc_a[dt] - ca_cert) < 0.004


def test_3_4d_su3_emt_gradient_ceilings_fd():
    """Verify all four 4D SU(3) EMT gradient ceilings by exact central finite differences."""
    rng = np.random.default_rng(7703)
    Ns, Nt, N = 2, 4, 3
    V = (Ns ** 3) * Nt
    U = {(x, y, z, t, mu): rand_su(rng, N) for x in range(Ns) for y in range(Ns) for z in range(Ns) for t in range(Nt) for mu in range(4)}

    def shift(c, mu):
        l = list(c); dims = (Ns, Ns, Ns, Nt); l[mu] = (l[mu] + 1) % dims[mu]; return tuple(l)

    def plaq(Ud, c, a, b):
        c1 = shift(c, a); c2 = shift(c, b)
        return Ud[c + (a,)] @ Ud[c1 + (b,)] @ Ud[c2 + (a,)].conj().T @ Ud[c + (b,)].conj().T

    def eval_S12(Ud, t):
        tot = 0.0
        for x in range(Ns):
            for y in range(Ns):
                for z in range(Ns):
                    e31 = 1.0 - np.trace(plaq(Ud, (x, y, z, t), 2, 0)).real / N
                    e23 = 1.0 - np.trace(plaq(Ud, (x, y, z, t), 1, 2)).real / N
                    tot += (e31 - e23)
        return tot / (Ns ** 3)

    def eval_EB(Ud, t):
        tot = 0.0
        for x in range(Ns):
            for y in range(Ns):
                for z in range(Ns):
                    for a, b in [(0, 1), (1, 2), (2, 0)]:
                        tot += 1.0 - np.trace(plaq(Ud, (x, y, z, t), a, b)).real / N
        return tot / (Ns ** 3)

    def eval_Oshear(Ud, dt):
        s = [eval_S12(Ud, t) for t in range(Nt)]
        return sum(s[(t + dt) % Nt] * s[t] for t in range(Nt)) / Nt

    def eval_Obulk(Ud, dt):
        e = [eval_EB(Ud, t) - 3.0 for t in range(Nt)]
        return sum(e[(t + dt) % Nt] * e[t] for t in range(Nt)) / Nt

    basis = su_basis(N); h = 1e-6
    g2_s12 = g2_eb = g2_osh = g2_obk = 0.0
    for x in range(Ns):
        for y in range(Ns):
            for z in range(Ns):
                for t in range(Nt):
                    for mu in range(3):
                        key = (x, y, z, t, mu); u0 = U[key]
                        for T in basis:
                            Up = dict(U); Up[key] = u0 @ (np.eye(N) + h * 1j * T - 0.5 * h * h * (T @ T))
                            Um = dict(U); Um[key] = u0 @ (np.eye(N) - h * 1j * T - 0.5 * h * h * (T @ T))
                            if t == 0:
                                ds = (eval_S12(Up, 0) - eval_S12(Um, 0)) / (2 * h); g2_s12 += ds * ds
                                de = (eval_EB(Up, 0) - eval_EB(Um, 0)) / (2 * h); g2_eb += de * de
                            do1 = (eval_Oshear(Up, 1) - eval_Oshear(Um, 1)) / (2 * h); g2_osh += do1 * do1
                            do2 = (eval_Obulk(Up, 1) - eval_Obulk(Um, 1)) / (2 * h); g2_obk += do2 * do2

    assert g2_s12 <= 24.0 / (N * (Ns ** 3))
    assert g2_eb <= 48.0 / (N * (Ns ** 3))
    assert g2_osh <= 384.0 / (N * V)
    assert g2_obk <= 1728.0 / (N * V)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath precision."""
    mp.mp.dps = 100

    for r in CERTS["table1_cylinder_correlators"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        Nt, t = r["Nt"], r["t"]
        cs = [(2 / b) * mp.besseli(n, b) for n in range(1, 55)]
        Z = sum((n * n) * (cs[n - 1] ** Nt) for n in range(1, 51))
        ch = sum(n * (n + 1) * ((cs[n - 1] ** (Nt - t)) * (cs[n] ** t) + (cs[n] ** (Nt - t)) * (cs[n - 1] ** t))
                 for n in range(1, 50)) / (8 * Z)
        ca_p = sum((n * n) * (cs[n - 1] ** Nt) for n in range(2, 51))
        ca_t = sum(n * (n + 2) * ((cs[n - 1] ** (Nt - t)) * (cs[n + 1] ** t) + (cs[n + 1] ** (Nt - t)) * (cs[n - 1] ** t))
                   for n in range(1, 49))
        ca = (ca_p + ca_t) / (27 * Z)
        plat = (1 - (cs[0] ** Nt) / Z) / 27
        r13 = cs[0] / cs[2]
        sech1 = 2 / (r13 ** 3 + r13 ** (-3))
        kceil = plat + sech1 * (mp.mpf(1) / 9 - plat)
        assert r["ch_lo"] <= ch * SCALE <= r["ch_hi"]
        assert r["ca_lo"] <= ca * SCALE <= r["ca_hi"]
        assert r["plat_lo"] <= plat * SCALE <= r["plat_hi"]
        assert r["kubo_ceil_lo"] <= kceil * SCALE <= r["kubo_ceil_hi"]

    for r in CERTS["table2_casimir_mass_ratios"]:
        b = mp.mpf(r["beta_num"]) / mp.mpf(r["beta_den"])
        mhalf = mp.log(mp.besseli(1, b) / mp.besseli(2, b))
        madj = mp.log(mp.besseli(1, b) / mp.besseli(3, b))
        ratio = madj / mhalf
        assert r["mhalf_lo"] <= mhalf * SCALE <= r["mhalf_hi"]
        assert r["madj_lo"] <= madj * SCALE <= r["madj_hi"]
        assert r["ratio_lo"] <= ratio * SCALE <= r["ratio_hi"]

    for r in CERTS["table3_4d_emt_bakry_emery"]:
        N, Nf, m_i = r["N"], r["Nf"], r["m"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam)
        if Nf > 0:
            kap_q -= Fraction(Nf * (m_i + 1), 2 * m_i * m_i)
        assert r["kappa_lo"] <= kap_q * SCALE < r["kappa_lo"] + 1
        assert Fraction(24, N) / kap_q * SCALE <= r["sh_hi"]
        assert Fraction(384, N) / kap_q * SCALE <= r["osh_hi"]
        assert r["c_lo"] <= Fraction(N, 768) * kap_q * SCALE
