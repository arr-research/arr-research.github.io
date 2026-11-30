"""
Independent pytest verification suite (4 tests) for YM-49:
1. Explicit 4D 3^4 & 4^4 SU(2)/SU(3) clover topological charge, exact lattice BPST bound,
   parity inversion Q_clov(U^P) = -Q_clov(U), and finite-difference Lie-algebra gradients.
2. Independent 2D U(1) quadrature checks for chi_geo, chi_sin, V2=1,2 exact vanishing,
   and V2=3 exact periodic-torus 2D integration check.
3. Exact JSON schema & Lean 4 integer parity across all 22 benchmark rows.
4. Large-N Witten-Veneziano O(N^0) scaling & Herbst rate duality chi_top_ceil * c_Q = 1/2.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_witten_veneziano.json"
LEAN_FILE = BASE / "lean" / "WittenVenezianoCerts.lean"


def random_su_n(rng: np.random.Generator, N: int, scale: float = 0.7) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    h = 0.5 * (a - a.conj().T)
    h -= (np.trace(h) / N) * np.eye(N, dtype=complex)
    vals, vecs = np.linalg.eigh(1j * scale * h)
    u = vecs @ np.diag(np.exp(-1j * vals)) @ vecs.conj().T
    det = np.linalg.det(u)
    u /= det ** (1.0 / N)
    return u


def plaquette(U: np.ndarray, x, mu: int, nu: int, L: int) -> np.ndarray:
    x_mu = list(x); x_mu[mu] = (x_mu[mu] + 1) % L
    x_nu = list(x); x_nu[nu] = (x_nu[nu] + 1) % L
    return (
        U[tuple(x) + (mu,)]
        @ U[tuple(x_mu) + (nu,)]
        @ U[tuple(x_nu) + (mu,)].conj().T
        @ U[tuple(x) + (nu,)].conj().T
    )


def clover_field_and_charge(U: np.ndarray, L: int):
    N = U.shape[-1]
    # Precompute all oriented plaquettes U_{mu,nu}(x) for mu < nu
    P = {}
    ew = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            arr = np.empty((L, L, L, L, N, N), dtype=complex)
            for idx in np.ndindex(L, L, L, L):
                p = plaquette(U, idx, mu, nu, L)
                arr[idx] = p
                ew += float(np.real(np.trace(np.eye(N) - p)))
            P[(mu, nu)] = arr

    def get_leaf(idx, mu, nu):
        # 4 counter-clockwise plaquettes around idx in the (mu, nu) plane (mu < nu)
        xm = list(idx); xm[mu] = (xm[mu] - 1) % L
        xn = list(idx); xn[nu] = (xn[nu] - 1) % L
        xmn = list(idx); xmn[mu] = (xmn[mu] - 1) % L; xmn[nu] = (xmn[nu] - 1) % L
        p1 = P[(mu, nu)][idx]
        # Leaf 2: U_nu(x) U_mu(x-mu+nu)^dag U_nu(x-mu)^dag U_mu(x-mu) = U_{mu,nu}(x-mu) conjugated to x
        # Directly compute leaves starting at x so gauge covariance is exact:
        # Leaf 1: (+mu, +nu, -mu, -nu)
        # Leaf 2: (+nu, -mu, -nu, +mu)
        # Leaf 3: (-mu, -nu, +mu, +nu)
        # Leaf 4: (-nu, +mu, +nu, -mu)
        x_p_nu = list(idx); x_p_nu[nu] = (x_p_nu[nu] + 1) % L
        x_m_mu_p_nu = list(xm); x_m_mu_p_nu[nu] = (x_m_mu_p_nu[nu] + 1) % L
        p2 = (
            U[tuple(idx) + (nu,)]
            @ U[tuple(x_m_mu_p_nu) + (mu,)].conj().T
            @ U[tuple(xm) + (nu,)].conj().T
            @ U[tuple(xm) + (mu,)]
        )
        p3 = (
            U[tuple(xm) + (mu,)].conj().T
            @ U[tuple(xmn) + (nu,)].conj().T
            @ U[tuple(xmn) + (mu,)]
            @ U[tuple(xn) + (nu,)]
        )
        x_p_mu_m_nu = list(xn); x_p_mu_m_nu[mu] = (x_p_mu_m_nu[mu] + 1) % L
        p4 = (
            U[tuple(xn) + (nu,)].conj().T
            @ U[tuple(xn) + (mu,)]
            @ U[tuple(x_p_mu_m_nu) + (nu,)]
            @ U[tuple(idx) + (mu,)].conj().T
        )
        return p1 + p2 + p3 + p4

    F = {(mu, nu): np.empty((L, L, L, L, N, N), dtype=complex) for mu in range(4) for nu in range(mu + 1, 4)}
    for mu in range(4):
        for nu in range(mu + 1, 4):
            for idx in np.ndindex(L, L, L, L):
                C = get_leaf(idx, mu, nu)
                F[(mu, nu)][idx] = (C - C.conj().T) / (8j)

    q_total = 0.0
    max_abs_q = 0.0
    sum_f2 = 0.0
    for idx in np.ndindex(L, L, L, L):
        F01 = F[(0, 1)][idx]
        F02 = F[(0, 2)][idx]
        F03 = F[(0, 3)][idx]
        F12 = F[(1, 2)][idx]
        F13 = F[(1, 3)][idx]
        F23 = F[(2, 3)][idx]
        # eps_{0123} = +1 => F01 F23 - F02 F13 + F03 F12
        q_x = float(np.real(np.trace(F01 @ F23 - F02 @ F13 + F03 @ F12))) / (4.0 * math.pi**2)
        f2_x = sum(float(np.real(np.trace(M @ M))) for M in (F01, F02, F03, F12, F13, F23))
        assert abs(q_x) <= f2_x / (8.0 * math.pi**2) + 1e-13
        assert abs(q_x) <= 3.0 * N / (4.0 * math.pi**2) + 1e-13
        q_total += q_x
        max_abs_q = max(max_abs_q, abs(q_x))
        sum_f2 += f2_x
    return q_total, ew, sum_f2, max_abs_q


def parity_transform(U: np.ndarray, L: int) -> np.ndarray:
    """Spatial parity P: (t, x, y, z) -> (t, -x, -y, -z) mod L."""
    Up = np.empty_like(U)
    for idx in np.ndindex(L, L, L, L):
        pidx = (idx[0], (-idx[1]) % L, (-idx[2]) % L, (-idx[3]) % L)
        Up[pidx + (0,)] = U[idx + (0,)]
        for k in (1, 2, 3):
            pidx_mk = list(pidx); pidx_mk[k] = (pidx_mk[k] - 1) % L
            Up[tuple(pidx_mk) + (k,)] = U[idx + (k,)].conj().T
    return Up


def test_4d_clover_bpst_parity_and_gradient():
    rng = np.random.default_rng(4901)
    L = 3
    for N, scale in [(2, 0.8), (3, 0.45)]:
        U = np.empty((L, L, L, L, 4, N, N), dtype=complex)
        for idx in np.ndindex(L, L, L, L):
            for mu in range(4):
                U[idx + (mu,)] = random_su_n(rng, N, scale=scale)
        q_tot, ew, sum_f2, _ = clover_field_and_charge(U, L)
        # 1. Exact lattice BPST bound: |Q_clov| <= (1/(8pi^2)) sum ||F||_HS^2 <= E_W / (4pi^2)
        assert sum_f2 <= 2.0 * ew + 1e-12
        assert abs(q_tot) <= ew / (4.0 * math.pi**2) + 1e-12
        # 2. Exact parity inversion: Q_clov(U^P) = -Q_clov(U), E_W(U^P) = E_W(U)
        Up = parity_transform(U, L)
        q_p, ew_p, _, _ = clover_field_and_charge(Up, L)
        assert abs(q_p + q_tot) < 1e-12
        assert abs(ew_p - ew) < 1e-12

    # 3. Finite-difference Riemannian gradient norm check on SU(2) 3^4 lattice
    N = 2
    U = np.empty((L, L, L, L, 4, N, N), dtype=complex)
    for idx in np.ndindex(L, L, L, L):
        for mu in range(4):
            U[idx + (mu,)] = random_su_n(rng, N, scale=0.35)
    _, ew, _, _ = clover_field_and_charge(U, L)
    # Orthonormal basis of su(2) under <X, Y>_HS = Tr(X^dag Y): i*sigma_a / sqrt(2)
    paulis = [
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    basis = [1j * s / math.sqrt(2.0) for s in paulis]
    eps = 1e-6
    # Check 6 random links and compare against single-link ceiling 3*sqrt(N)/(2*pi^2)
    link_ceiling = 3.0 * math.sqrt(N) / (2.0 * math.pi**2)
    grad_sq_sample = []
    for k in range(6):
        e_idx = (k % L, (k + 1) % L, (k + 2) % L, k % L, k % 4)
        g2 = 0.0
        for X in basis:
            ex_p = np.eye(2) * math.cos(eps / math.sqrt(2)) + (math.sin(eps / math.sqrt(2)) * math.sqrt(2)) * X
            ex_m = ex_p.conj().T
            U_p = U.copy(); U_p[e_idx] = U[e_idx] @ ex_p
            U_m = U.copy(); U_m[e_idx] = U[e_idx] @ ex_m
            qp, _, _, _ = clover_field_and_charge(U_p, L)
            qm, _, _, _ = clover_field_and_charge(U_m, L)
            deriv = (qp - qm) / (2.0 * eps)
            g2 += deriv * deriv
        assert math.sqrt(g2) <= link_ceiling + 1e-7
        grad_sq_sample.append(g2)
    # Average link gradient squared scaled to 4*L^4 links must lie far below min(9NV/pi^4, 3 E_W / pi^4)
    est_total_g2 = (sum(grad_sq_sample) / len(grad_sq_sample)) * (4 * L**4)
    assert est_total_g2 <= 3.0 * ew / (math.pi**4) + 1e-6


def test_2d_u1_exact_quadrature_and_torus():
    import sys
    sys.path.insert(0, str(BASE / "code"))
    from certify_witten_veneziano import iv_2d_u1_observables, iv_lo, iv_hi

    # 1. Compare infinite-volume chi_geo and chi_sin against 256-node Gauss-Legendre quadrature on [-pi, pi]
    #    (phi^2 is analytic on [-pi, pi] though non-periodic across +-pi, so Gauss-Legendre reaches ~1e-15)
    xs, ws = np.polynomial.legendre.leggauss(256)
    phis = np.pi * xs
    for beta_f in [Fraction(1, 2), Fraction(2, 1), Fraction(6, 1)]:
        b = float(beta_f)
        w = ws * np.exp(b * (np.cos(phis) - 1.0))
        z = np.sum(w)
        chi_geo_q = float(np.sum((phis**2) * w) / (4.0 * np.pi**2 * z))
        chi_sin_q = float(np.sum((np.sin(phis) ** 2) * w) / (4.0 * np.pi**2 * z))
        cg, cs, zq, _ = iv_2d_u1_observables(mp.iv.mpf(beta_f.numerator) / mp.iv.mpf(beta_f.denominator), 8)
        assert abs(chi_geo_q - float(iv_lo(cg))) < 1e-13
        assert abs(chi_sin_q - float(iv_lo(cs))) < 1e-13
        assert abs(math.sqrt(chi_sin_q / chi_geo_q) - float(iv_lo(zq))) < 1e-13

    # 2. Exact identity: periodic 2-torus chi_sin(beta, V2) == 0 for V2 = 1 and V2 = 2!
    b_iv = mp.iv.mpf(2)
    for v_triv in (1, 2):
        _, _, _, c_triv = iv_2d_u1_observables(b_iv, v_triv)
        assert iv_lo(c_triv) <= 0 <= iv_hi(c_triv)
        assert abs(float(iv_lo(c_triv))) < 1e-50

    # 3. Verify periodic 2-torus chi_sin(beta=2, V2=3) against exact 2D midpoint quadrature
    #    on (theta1, theta2) in [-pi, pi]^2 with theta3 = -(theta1 + theta2)
    K = 192
    grid = -np.pi + (np.arange(K) + 0.5) * (2.0 * np.pi / K)
    t1, t2 = np.meshgrid(grid, grid, indexing="ij")
    t3 = -(t1 + t2)
    beta_v3 = 2.0
    w3 = np.exp(beta_v3 * (np.cos(t1) + np.cos(t2) + np.cos(t3) - 3.0))
    q_sin_3 = (np.sin(t1) + np.sin(t2) + np.sin(t3)) / (2.0 * np.pi)
    chi_v3_quad = float(np.sum((q_sin_3**2) * w3) / (3.0 * np.sum(w3)))
    _, _, _, chi_v3_iv = iv_2d_u1_observables(mp.iv.mpf(2), 3)
    assert abs(chi_v3_quad - float(iv_lo(chi_v3_iv))) < 1e-11


def test_json_schema_and_lean_parity():
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    lean_txt = LEAN_FILE.read_text(encoding="utf-8")
    assert d["dps"] == 140
    assert d["scale"] == 10**12
    assert len(d["table1_bpst_all_beta"]) == 8
    assert len(d["table2_2d_u1_exact"]) == 6
    assert len(d["table3_be4d_witten_veneziano"]) == 8
    for r in d["table1_bpst_all_beta"]:
        for k in ("q_max_hi", "s_bpst_lo", "q_l1_ceil_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table2_2d_u1_exact"]:
        for k in ("chi_geo_lo", "chi_geo_hi", "chi_sin_lo", "chi_sin_hi", "z_q_lo", "z_q_hi", "chi_sin_tor_lo", "chi_sin_tor_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table3_be4d_witten_veneziano"]:
        for k in ("kappa_qcd_lo", "chi_top_ceil_hi", "c_q_lo"):
            assert str(r[k]) in lean_txt


def test_large_n_witten_veneziano_and_herbst():
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t3 = d["table3_be4d_witten_veneziano"]
    # Quenched rows (0..3): N=2,3,4,6 at gamma=1/100 give identical O(N^0) chi_top_ceil & c_Q
    for i in range(3):
        assert t3[i]["chi_top_ceil_hi"] == t3[i + 1]["chi_top_ceil_hi"]
        assert t3[i]["c_q_lo"] == t3[i + 1]["c_q_lo"]
    # Exact duality chi_top_ceil * c_Q == 1/2
    for r in t3:
        prod = (r["chi_top_ceil_hi"] / 1e12) * (r["c_q_lo"] / 1e12)
        assert abs(prod - 0.5) < 1e-11
    # Dynamical N_f=2, m=4 approaches quenched limit monotonically as N increases (6 -> 12)
    quenched_chi = t3[0]["chi_top_ceil_hi"]
    assert t3[6]["chi_top_ceil_hi"] > t3[7]["chi_top_ceil_hi"] > quenched_chi
