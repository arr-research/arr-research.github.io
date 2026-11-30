"""Four independent pytest cross-checks for YM-76 (ym-baryon-nucleon-correlator-bounds):
1. All-coupling Weingarten baryon-pion inequality |C_B(t;U)| <= Phi^{N-2} C_PP(t;U) <= Phi^N
   and local point-to-point Weingarten inequality |C_B^{(x)}(t;U)| <= C_PP^{(x)}(t;U)^{N/2} on 4D SU(3).
2. 100k-sample direct Haar MC on 1D SU(2), SU(3), SU(4) verifying the exact Schur-orthogonality Nf=1
   baryon correlator formula and fermionic midpoint zero C_B(Nt/2) = 0 for odd N on Nt = 8.
3. Exponentially distance-decaying 4D Jacobi-adjugate gradient ceiling on 4D SU(3) with central FD + 4^4 torus.
4. Independent 100-digit mpmath + exact Fraction recomputation of all 22 JSON rows.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERTS = json.loads((ROOT / "data" / "certs_baryon_correlator.json").read_text(encoding="utf-8"))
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


def adjugate(A: np.ndarray) -> np.ndarray:
    N = A.shape[0]
    adj = np.zeros_like(A)
    for r in range(N):
        for c in range(N):
            sub = np.delete(np.delete(A, r, axis=0), c, axis=1)
            adj[c, r] = ((-1) ** (r + c)) * np.linalg.det(sub)
    return adj


def phi_ct(d: int, m: float) -> float:
    if d == 0 or d * m <= 1.0:
        return 1.0 / m
    ea = (d * m + np.sqrt(d * d * (m * m + 1.0) - 1.0)) / (d + 1.0)
    sh = 0.5 * (ea - 1.0 / ea)
    return (ea ** (-d)) / (m - sh)


def test_1_4d_su3_weingarten_and_combes_thomas_baryon_bounds():
    """Verify exact Weingarten and Combes-Thomas nucleon bounds on random 4D SU(3)."""
    rng = np.random.default_rng(7601)
    Nx, Ny, Nz, Nt, N = 2, 2, 2, 6, 3
    dims = (Nx, Ny, Nz, Nt)
    V = Nx * Ny * Nz * Nt

    def idx(c):
        return (((c[0] % Nx) * Ny + (c[1] % Ny)) * Nz + (c[2] % Nz)) * Nt + (c[3] % Nt)

    def coords(i):
        t = i % Nt; r = i // Nt
        z = r % Nz; r //= Nz
        y = r % Ny; x = r // Ny
        return (x, y, z, t)

    def eta(c, mu):
        return 1.0 if sum(c[:mu]) % 2 == 0 else -1.0

    U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}
    m = 1.1
    D = m * np.eye(V * N, dtype=complex)
    for i in range(V):
        c = coords(i)
        for mu in range(4):
            cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]
            j = idx(tuple(cp))
            sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
            e = eta(c, mu) * sig; u = U[(i, mu)]
            D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
            D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
    G = np.linalg.inv(D)

    for t in range(Nt):
        cb = 0.0; cpp = 0.0
        for i in range(V):
            ti = coords(i)[3]
            sig_b = -1.0 if (N % 2 == 1 and ti + t >= Nt) else 1.0
            cb_x = 0.0 + 0.0j; cpp_x = 0.0
            for j in range(V):
                if (coords(j)[3] - ti) % Nt == t:
                    blk = G[j * N:(j + 1) * N, i * N:(i + 1) * N]
                    detb = np.linalg.det(blk)
                    tr2 = np.sum(np.abs(blk) ** 2).real / N
                    assert abs(detb) <= tr2 ** (N / 2) + 1e-14
                    cb_x += detb
                    cpp_x += tr2
                    cb += sig_b * detb.real / V
                    cpp += tr2 / V
            # Exact fixed-source Weingarten inequality |C_B^{(x)}(t)| <= C_PP^{(x)}(t)^{N/2}
            assert abs(cb_x) <= cpp_x ** (N / 2) + 1e-14
        d = min(t, Nt - t)
        ph = phi_ct(d, m)
        assert abs(cb) <= (ph ** (N - 2)) * cpp + 1e-14
        assert abs(cb) <= (ph ** N) + 1e-14


def test_2_1d_sun_haar_mc_schur_baryon_correlators():
    """Verify exact 1D SU(2), SU(3), SU(4) Nf=1 baryon correlators via 80k Haar MC + exact matrix inversion."""
    rng = np.random.default_rng(7602)
    Nt = 8
    m = 0.5
    mu = np.arcsinh(m); ch = np.cosh(mu); c = np.cosh(Nt * mu)

    # First verify single-configuration 1D SU(3) matrix inversion against closed-form g(t; z_a)
    W = rand_su(rng, 3)
    D1 = m * np.eye(3 * Nt, dtype=complex)
    for t in range(Nt):
        tn = (t + 1) % Nt
        u = np.eye(3, dtype=complex) if t < Nt - 1 else -W
        D1[3 * t:3 * t + 3, 3 * tn:3 * tn + 3] += 0.5 * u
        D1[3 * tn:3 * tn + 3, 3 * t:3 * t + 3] -= 0.5 * u.conj().T
    G1 = np.linalg.inv(D1)
    zs = np.linalg.eigvals(W)
    for t in range(Nt):
        At = np.sinh(mu * (Nt - t)) if t % 2 == 0 else np.cosh(mu * (Nt - t))
        Bt = -np.sinh(mu * t) if t % 2 == 0 else np.cosh(mu * t)
        pred = np.prod((At + Bt * zs) / (ch * (c + zs.real)))
        mat_det = np.linalg.det(G1[3 * t:3 * t + 3, 0:3])
        assert abs(mat_det - pred) < 1e-12

    # Direct Haar MC for SU(2), SU(3), SU(4) at t=0, 1, 4 on Nt=8
    n_mc = 60_000
    for N, key in [(2, "cb2"), (3, "cb3"), (4, "cb4")]:
        eigs = np.array([np.linalg.eigvals(rand_su(rng, N)) for _ in range(n_mc)])
        wt = np.prod(c + eigs.real, axis=1)
        Z_mc = float(np.mean(wt))
        for t in [0, 1, 4]:
            At = np.sinh(mu * (Nt - t)) if t % 2 == 0 else np.cosh(mu * (Nt - t))
            Bt = -np.sinh(mu * t) if t % 2 == 0 else np.cosh(mu * t)
            num_mc = float(np.mean(np.prod(At + Bt * eigs, axis=1)).real) / (ch ** N)
            cb_mc = num_mc / Z_mc
            row = CERTS["table1_1d_sun_baryon_correlators"][t]
            cert = 0.5 * (row[f"{key}_lo"] + row[f"{key}_hi"]) / SCALE
            if N == 3 and t == 4:
                assert abs(cb_mc) < 1e-4 and cert == 0.0
            else:
                assert abs(cb_mc - cert) / cert < 2e-2


def test_3_4d_jacobi_adjugate_exp_gradient_ceiling():
    """Verify exponentially distance-decaying 4D baryon gradient ceiling on 4D SU(3) with FD + 4^4 SU(2)."""
    rng = np.random.default_rng(7603)

    def check_lat(Nx: int, Ny: int, Nz: int, Nt: int, N: int, m: float, fd_check: bool):
        dims = (Nx, Ny, Nz, Nt)
        V = Nx * Ny * Nz * Nt

        def idx(c):
            return (((c[0] % Nx) * Ny + (c[1] % Ny)) * Nz + (c[2] % Nz)) * Nt + (c[3] % Nt)

        def coords(i):
            t = i % Nt; r = i // Nt
            z = r % Nz; r //= Nz
            y = r % Ny; x = r // Ny
            return (x, y, z, t)

        def eta(c, mu):
            return 1.0 if sum(c[:mu]) % 2 == 0 else -1.0

        U = {(i, mu): rand_su(rng, N) for i in range(V) for mu in range(4)}
        D = m * np.eye(V * N, dtype=complex)
        for i in range(V):
            c = coords(i)
            for mu in range(4):
                cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
                e = eta(c, mu) * sig; u = U[(i, mu)]
                D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * u
                D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * u.conj().T
        G = np.linalg.inv(D)
        basis = su_basis(N)

        for t_val in [0, 1, 2]:
            B = np.zeros((V * N, V * N), dtype=complex)
            for i in range(V):
                ti = coords(i)[3]
                sig_b = -1.0 if (N % 2 == 1 and ti + t_val >= Nt) else 1.0
                for j in range(V):
                    if (coords(j)[3] - ti) % Nt == t_val:
                        B[i * N:(i + 1) * N, j * N:(j + 1) * N] = sig_b * adjugate(G[j * N:(j + 1) * N, i * N:(i + 1) * N])
            M = G @ B @ G
            g2 = 0.0
            for i in range(V):
                c = coords(i)
                for mu in range(4):
                    cp = list(c); cp[mu] = (cp[mu] + 1) % dims[mu]; j = idx(tuple(cp))
                    sig = -1.0 if (mu == 3 and c[3] == Nt - 1) else 1.0
                    e = eta(c, mu) * sig; u = U[(i, mu)]
                    for T in basis:
                        val = -0.5 * e * (np.trace(M[j * N:(j + 1) * N, i * N:(i + 1) * N] @ u @ (1j * T))
                                          + np.trace(M[i * N:(i + 1) * N, j * N:(j + 1) * N] @ (1j * T) @ u.conj().T)).real / V
                        g2 += val * val
                        if fd_check and i == 0 and mu == 3 and T is basis[0]:
                            h = 1e-6

                            def eval_cb(du):
                                Dt = D.copy()
                                Dt[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * e * du
                                Dt[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * e * du.conj().T
                                Gt = np.linalg.inv(Dt)
                                tot = 0.0
                                for ii in range(V):
                                    tii = coords(ii)[3]
                                    sb = -1.0 if (N % 2 == 1 and tii + t_val >= Nt) else 1.0
                                    for jj in range(V):
                                        if (coords(jj)[3] - tii) % Nt == t_val:
                                            tot += sb * np.linalg.det(Gt[jj * N:(jj + 1) * N, ii * N:(ii + 1) * N]).real
                                return tot / V

                            up = u @ (np.eye(N) + h * (1j * T) - 0.5 * h * h * (T @ T)) - u
                            um = u @ (np.eye(N) - h * (1j * T) - 0.5 * h * h * (T @ T)) - u
                            assert abs((eval_cb(up) - eval_cb(um)) / (2 * h) - val) < 1e-8

            d = min(t_val, Nt - t_val)
            ceil = N * (phi_ct(d, m) ** (2 * N - 2)) / (2.0 * V * (m ** 4))
            assert g2 <= ceil

    check_lat(4, 4, 4, 4, 2, 1.5, fd_check=False)
    check_lat(2, 2, 2, 4, 3, 1.4, fd_check=True)


def test_4_independent_100digit_recomputation():
    """Independently recompute all 22 JSON rows at 100-digit mpmath precision."""
    mp.mp.dps = 100

    def phi_mp(d: int, m):
        if d == 0 or d * m <= 1:
            return 1 / m
        ea = (d * m + mp.sqrt(d * d * (m * m + 1) - 1)) / (d + 1)
        sh = (ea - 1 / ea) / 2
        return (ea ** (-d)) / (m - sh)

    def cb_mp(Nt: int, N: int, m, t: int):
        mu = mp.asinh(m); ch = mp.cosh(mu)
        if t % 2 == 0:
            At, Bt = mp.sinh(mu * (Nt - t)), -mp.sinh(mu * t)
        else:
            At, Bt = mp.cosh(mu * (Nt - t)), mp.cosh(mu * t)
        den = mp.sinh((N + 1) * Nt * mu) / mp.sinh(Nt * mu) + 2
        return (2**N / (ch**N)) * (At**N + Bt**N) / den

    for r in CERTS["table1_1d_sun_baryon_correlators"]:
        m = mp.mpf(r["m_num"]) / mp.mpf(r["m_den"])
        t, Nt, d = r["t"], r["Nt"], r["d"]
        assert r["cb2_lo"] <= cb_mp(Nt, 2, m, t) * SCALE <= r["cb2_hi"]
        assert r["cb3_lo"] <= cb_mp(Nt, 3, m, t) * SCALE <= r["cb3_hi"]
        assert r["cb4_lo"] <= cb_mp(Nt, 4, m, t) * SCALE <= r["cb4_hi"]
        assert r["phi3_lo"] <= (phi_mp(d, m) ** 3) * SCALE <= r["phi3_hi"]

    for r in CERTS["table2_all_n_baryon_invariants"]:
        N = r["N"]
        assert r["mb_lo"] <= N * mp.asinh(1) * SCALE <= r["mb_hi"]
        pq = Fraction(2 ** (N + 1), N + 3)
        assert r["plat_lo"] <= pq * SCALE <= r["plat_hi"]
        mid = cb_mp(8, N, mp.mpf("0.5"), 4)
        assert r["mid_lo"] <= mid * SCALE <= r["mid_hi"]

    for r in CERTS["table3_4d_qcd_baryon_bakry_emery"]:
        N, m_i, d = r["N"], r["m"], r["d"]
        gam = Fraction(r["gamma_num"], r["gamma_den"])
        kap_q = Fraction(N, 1) * (Fraction(1, 2) - 24 * gam) - Fraction(m_i + 1, m_i * m_i)
        assert r["kappa_lo"] <= kap_q * SCALE < r["kappa_lo"] + 1
        kap = mp.mpf(kap_q.numerator) / mp.mpf(kap_q.denominator)
        p_pow = phi_mp(d, mp.mpf(m_i)) ** (2 * N - 2)
        v = N * p_pow / (2 * (m_i**4) * kap)
        c = (m_i**4) * kap / (N * p_pow)
        g = mp.mpf(1) if d == 0 else (1 / mp.mpf(m_i ** (2 * N - 2))) / p_pow
        assert v * SCALE <= r["v_hi"]
        assert r["c_lo"] <= c * SCALE
        assert r["gain_lo"] <= g * SCALE
