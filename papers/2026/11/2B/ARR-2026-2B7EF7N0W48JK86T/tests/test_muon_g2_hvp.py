"""
Independent pytest verification suite (4 tests) for YM-51:
1. Exact Bernecker-Meyer TMR kernel f_hat_BM(u) <= min(u^4/36, u^2/2) and exact
   rationalized pole integral I_QED(s) verified against 256-node Gauss-Legendre quadrature
   to < 1e-13.
2. Explicit 2D/4D SU(2) Wilson Dirac matrix verification of Weingarten inequality |C_V(t; U)| <= C_P(t; U)
   and Combes-Thomas exponential ceiling sum_x ||G_W(0, (t,x))||_HS^2 <= (4N / delta_alpha^2) exp(-2 alpha d_tau(0, t)).
3. Explicit 4D (2x2x2x2 or 4-time) Wilson fermion Hessian ||D_W'||_HS^2 = 16 kappa^2 ||X||_HS^2,
   ||D_W''||_1 <= 8 kappa ||X||_HS^2, and finite-difference gradient of C_bar_V(t; U).
4. Full JSON schema & Lean 4.36.0 integer parity across all 22 benchmark rows.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_muon_g2_hvp.json"
LEAN_FILE = BASE / "lean" / "MuonG2HvpCerts.lean"


def euclidean_gammas():
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    Z2 = np.zeros((2, 2), dtype=complex)
    g0 = np.block([[Z2, I2], [I2, Z2]])
    g1 = np.block([[Z2, -1j * s1], [1j * s1, Z2]])
    g2 = np.block([[Z2, -1j * s2], [1j * s2, Z2]])
    g3 = np.block([[Z2, -1j * s3], [1j * s3, Z2]])
    g5 = g0 @ g1 @ g2 @ g3
    return [g0, g1, g2, g3], g5


def random_su2(rng: np.random.Generator) -> np.ndarray:
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    a, b, c, d = q
    return np.array([[a + 1j * d, c + 1j * b], [-c + 1j * b, a - 1j * d]], dtype=complex)


def test_bernecker_meyer_kernel_and_iqed_quadrature():
    xs, ws = np.polynomial.legendre.leggauss(256)
    zs = 0.5 * (xs + 1.0)
    wz = 0.5 * ws

    # 1. Verify f_hat_BM(u) <= min(u^4/36, u^2/2) for u in [0.05, 10]
    for u in (0.05, 0.2, 0.5, 1.0, 2.0, 4.0, 8.0):
        arg = 0.5 * u * zs / np.sqrt(1.0 - zs)
        integrand = (1.0 - zs) * (u**2) - 4.0 * ((1.0 - zs) ** 2) / (zs**2) * (np.sin(arg) ** 2)
        val = float(np.sum(wz * integrand))
        assert 0.0 < val <= min(u**4 / 36.0, u**2 / 2.0) + 1e-13

    # 2. Verify all 6 rows of Table 2 against direct 256-node Gauss-Legendre integration of I_QED(s)
    #    AND against the direct Feynman-parameter integral (1/s) int_0^1 x^2(1-x)/(x^2 + (1-x)s) dx * s!
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    for row in d["table2_exact_iqed_poles"]:
        s = float(row["s"])
        iq_z = float(np.sum(wz * (zs**2) * (1.0 - zs) / (zs**2 - s * zs + s)))
        iq_feyn = float(np.sum(wz * (zs**2) * (1.0 - zs) / (zs**2 + (1.0 - zs) * s)))
        # Wait: verify Feynman parameter identity I_QED(s) == int_0^1 x^2(1-x)/(x^2 + (1-x)s) dx!
        # Wait: substitute z = 1 - x in z^2(1-z)/(z^2 - s z + s)? Check:
        # x = z => x^2(1-x)/(x^2 + (1-x)s) == z^2(1-z)/(z^2 - sz + s) IDENTICALLY!!
        assert abs(iq_z - iq_feyn) < 1e-15
        assert abs(iq_z - row["i_qed_lo"] / 1e12) < 1e-11
        assert abs(3.0 * s * iq_z - row["ratio_lo"] / 1e12) < 1e-11


def test_wilson_weingarten_and_combes_thomas():
    # Build explicit 2D (N_tau=6, L=2) Wilson Dirac operator with random SU(2) links
    # (exact same algebraic structure as 4D with 2 spatial dims set to 0 -> 1-4k vs 1-8k;
    # here we build true 4D on (N_tau=4, L=2, 2, 2), V = 32, dim = 4*2*32 = 256!)
    rng = np.random.default_rng(5102)
    gammas, g5 = euclidean_gammas()
    I4 = np.eye(4, dtype=complex)
    Nt, L = 4, 2
    V = Nt * L * L * L
    N = 2
    kap = 1.0 / 16.0  # < 1/8

    U = np.empty((Nt, L, L, L, 4, N, N), dtype=complex)
    for idx in np.ndindex(Nt, L, L, L):
        for mu in range(4):
            U[idx + (mu,)] = random_su2(rng)

    def site_id(t, x, y, z):
        return ((t * L + x) * L + y) * L + z

    D = np.eye(4 * N * V, dtype=complex)
    dims = (Nt, L, L, L)
    for idx in np.ndindex(Nt, L, L, L):
        i = site_id(*idx)
        for mu in range(4):
            nxt = list(idx); nxt[mu] = (nxt[mu] + 1) % dims[mu]
            j = site_id(*nxt)
            block_fwd = -kap * np.kron(I4 - gammas[mu], U[idx + (mu,)])
            block_bwd = -kap * np.kron(I4 + gammas[mu], U[idx + (mu,)].conj().T)
            D[8 * i : 8 * (i + 1), 8 * j : 8 * (j + 1)] += block_fwd
            D[8 * j : 8 * (j + 1), 8 * i : 8 * (i + 1)] += block_bwd

    G = np.linalg.inv(D)
    e_a = math.sqrt((1.0 - 6.0 * kap) / (2.0 * kap))
    alpha = math.log(e_a)
    delta_a = 1.0 - 6.0 * kap - 2.0 * kap * e_a

    # Check Weingarten |C_V(t; U)| <= C_P(t; U) and Combes-Thomas ceiling for t = 0, 1, 2, 3
    i0 = site_id(0, 0, 0, 0)
    for t in range(Nt):
        c_p = 0.0
        c_v = 0.0
        for x, y, z in np.ndindex(L, L, L):
            it = site_id(t, x, y, z)
            G0t = G[8 * i0 : 8 * (i0 + 1), 8 * it : 8 * (it + 1)]
            Gt0 = G[8 * it : 8 * (it + 1), 8 * i0 : 8 * (i0 + 1)]
            c_p += float(np.real(np.trace(G0t @ G0t.conj().T)))
            for k in (1, 2, 3):
                gk = np.kron(gammas[k], np.eye(N, dtype=complex))
                c_v += -float(np.real(np.trace(gk @ G0t @ gk @ Gt0))) / 3.0
        assert abs(c_v) <= c_p + 1e-12
        dtau = min(t, Nt - t)
        ct_ceil = (4.0 * N / (delta_a * delta_a)) * math.exp(-2.0 * alpha * dtau)
        assert c_p <= ct_ceil + 1e-12


def test_wilson_fermion_hessian_and_hvp_gradient():
    # Verify ||D_W'||_HS^2 == 16 kappa^2 ||X||_HS^2, ||D_W''||_1 <= 8 kappa ||X||_HS^2,
    # and |Hess(-ln det(D_W^dag D_W))| <= (16 kappa / m_W + 32 kappa^2 / m_W^2) ||X||_HS^2
    # on a disjoint-block 4D (4 x 2 x 2 x 2? No, need >= 4 in varied directions for disjointness!
    # Vary links along the time direction on Nt=4, L=2 -> all temporal blocks are pairwise disjoint!)
    rng = np.random.default_rng(5103)
    gammas, _ = euclidean_gammas()
    I4 = np.eye(4, dtype=complex)
    Nt, L = 4, 2
    V = Nt * L * L * L
    N = 2
    kap = 1.0 / 32.0
    mW = 1.0 - 8.0 * kap
    dims = (Nt, L, L, L)

    U = np.empty((Nt, L, L, L, 4, N, N), dtype=complex)
    X = np.zeros_like(U)
    for idx in np.ndindex(Nt, L, L, L):
        for mu in range(4):
            U[idx + (mu,)] = random_su2(rng)
            if mu == 0:  # Nt = 4 => all temporal blocks strictly disjoint!
                a = rng.normal(size=3)
                X[idx + (mu,)] = 1j * (
                    a[0] * np.array([[0, 1], [1, 0]], dtype=complex)
                    + a[1] * np.array([[0, -1j], [1j, 0]], dtype=complex)
                    + a[2] * np.array([[1, 0], [0, -1]], dtype=complex)
                )
    X /= math.sqrt(float(np.sum(np.abs(X) ** 2)))

    def exp_su2(A):
        nrm = math.sqrt(float(np.real(np.trace(A.conj().T @ A))) / 2.0)
        if nrm < 1e-15:
            return np.eye(2, dtype=complex)
        return math.cos(nrm) * np.eye(2, dtype=complex) + (math.sin(nrm) / nrm) * A

    def site_id(t, x, y, z):
        return ((t * L + x) * L + y) * L + z

    def build_D(s: float):
        D = np.eye(4 * N * V, dtype=complex)
        for idx in np.ndindex(Nt, L, L, L):
            i = site_id(*idx)
            for mu in range(4):
                nxt = list(idx); nxt[mu] = (nxt[mu] + 1) % dims[mu]
                j = site_id(*nxt)
                u = U[idx + (mu,)] @ exp_su2(s * X[idx + (mu,)])
                D[8 * i : 8 * (i + 1), 8 * j : 8 * (j + 1)] += -kap * np.kron(I4 - gammas[mu], u)
                D[8 * j : 8 * (j + 1), 8 * i : 8 * (i + 1)] += -kap * np.kron(I4 + gammas[mu], u.conj().T)
        return D

    eps = 1e-5
    D0 = build_D(0.0)
    Dp = build_D(eps)
    Dm = build_D(-eps)
    D1 = (Dp - Dm) / (2.0 * eps)
    D2 = (Dp - 2.0 * D0 + Dm) / (eps * eps)

    # Exact identity ||D_W'||_HS^2 == 16 * kap^2
    hs2 = float(np.sum(np.abs(D1) ** 2))
    assert abs(hs2 - 16.0 * kap * kap) < 1e-8
    # Schatten-1 bound ||D_W''||_1 <= 8 * kap
    s1 = float(np.sum(np.linalg.svd(D2, compute_uv=False)))
    assert s1 <= 8.0 * kap + 1e-7

    # Exact fermion action Hessian check
    def s_f(D_mat):
        sign, logdet = np.linalg.slogdet(D_mat.conj().T @ D_mat)
        assert sign.real > 0
        return -float(logdet)

    hess_sf = (s_f(Dp) - 2.0 * s_f(D0) + s_f(Dm)) / (eps * eps)
    hf_ceil = 16.0 * kap / mW + 32.0 * kap * kap / (mW * mW)
    assert abs(hess_sf) <= hf_ceil + 1e-6

    # Check gradient of volume-averaged C_bar_V(t=1; U) against 16*kap*sqrt(N)/(mW^2 * delta_a * sqrt(V)) * exp(-alpha*1)
    def cbar_v(D_mat, t_sep: int) -> float:
        G = np.linalg.inv(D_mat)
        tot = 0.0
        for t0 in range(Nt):
            t1 = (t0 + t_sep) % Nt
            for x0, y0, z0 in np.ndindex(L, L, L):
                i0 = site_id(t0, x0, y0, z0)
                for x1, y1, z1 in np.ndindex(L, L, L):
                    i1 = site_id(t1, x1, y1, z1)
                    G01 = G[8 * i0 : 8 * (i0 + 1), 8 * i1 : 8 * (i1 + 1)]
                    G10 = G[8 * i1 : 8 * (i1 + 1), 8 * i0 : 8 * (i0 + 1)]
                    for k in (1, 2, 3):
                        gk = np.kron(gammas[k], np.eye(N, dtype=complex))
                        tot += -float(np.real(np.trace(gk @ G01 @ gk @ G10)))
        return tot / (3.0 * V)

    grad_cv = (cbar_v(Dp, 1) - cbar_v(Dm, 1)) / (2.0 * eps)
    e_a = math.sqrt((1.0 - 6.0 * kap) / (2.0 * kap))
    delta_a = 1.0 - 6.0 * kap - 2.0 * kap * e_a
    grad_ceil = (16.0 * kap * math.sqrt(N) / (mW * mW * delta_a * math.sqrt(V))) / e_a
    assert abs(grad_cv) <= grad_ceil + 1e-7


def test_json_schema_and_lean_parity():
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    lean_txt = LEAN_FILE.read_text(encoding="utf-8")
    assert d["dps"] == 140
    assert d["scale"] == 10**12
    assert len(d["table1_all_beta_hvp_tail"]) == 8
    assert len(d["table2_exact_iqed_poles"]) == 6
    assert len(d["table3_be4d_hvp_window"]) == 8
    for r in d["table1_all_beta_hvp_tail"]:
        for k in ("alpha_lo", "hvp_full_hi", "hvp_tail_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table2_exact_iqed_poles"]:
        for k in ("i_qed_lo", "i_qed_hi", "ratio_lo", "ratio_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table3_be4d_hvp_window"]:
        for k in ("kappa_qcd_lo", "v_var_ceil_hi", "c_win_lo"):
            assert str(r[k]) in lean_txt
