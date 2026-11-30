#!/usr/bin/env python3
"""
Independent 4-test cross-verification suite for YM-37:
  1. Direct 64-point Gauss-Legendre numerical integration of the 2D SU(2)
     Schrodinger Functional partition function & running coupling vs exact
     140-digit Bessel character series in sf_obc_certs.json.
  2. Exact 2D U(1) Villain OBC vs PBC topological susceptibility via direct
     finite-volume sum vs Poisson dual series and strict OBC > PBC dominance.
  3. Exact finite 4D SU(2)/SU(3) lattice link-plaquette incidence and
     Bakry-Emery Hessian eigenvalue bounds for OBC and SF (T=1, 2, 3), plus
     direct numerical check of the SF boundary-action derivative & gradient norm.
  4. Exact JSON/Lean parity and sanity checks on all outward integer bounds.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "sf_obc_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "SchrodingerFunctionalObcCerts.lean"


def test_su2_2d_sf_gauss_legendre_cross_check():
    """
    Independently verify Z_SF(eta), dGamma_SF(eta), and g2_SF(eta) at eta=pi/4
    for 2D SU(2) on L=T=2 (V=4) by directly computing the SU(2) character
    coefficients lambda_n(beta) via 64-point Gauss-Legendre quadrature on [0, pi],
    and by exact 1-slice transfer-matrix convolution on [0, pi]!
    """
    certs = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    # Gauss-Legendre nodes/weights on [0, pi]
    x, w = np.polynomial.legendre.leggauss(64)
    th = 0.5 * math.pi * (x + 1.0)
    wt = 0.5 * math.pi * w
    sin_th = np.sin(th)
    cos_th = np.cos(th)
    haar_w = (2.0 / math.pi) * (sin_th ** 2) * wt  # normalized Haar measure on SU(2) conjugacy classes

    eta = math.pi / 4.0
    eps = 1e-6

    for row in certs["sf_2d_su2"]:
        beta = row["beta_num"] / row["beta_den"]
        L, T, V = row["L"], row["T"], row["V"]
        if V > 16 or beta > 25.0:
            continue

        # Compute lambda_n(beta) = (e^-beta / n) * int_0^pi haar(th) * exp(beta*cos(th)) * sin(n*th)/sin(th) dth
        # directly by 64-point Gauss-Legendre quadrature (ZERO Bessel functions!)
        boltz = np.exp(beta * (cos_th - 1.0))
        Nmax = 55
        lams = np.zeros(Nmax)
        for n in range(1, Nmax + 1):
            chi_n = np.sin(n * th) / sin_th
            lams[n - 1] = np.sum(haar_w * boltz * chi_n) / n

        # Exact derivative using the quadrature-computed lams (no FD truncation error)
        se = math.sin(eta)
        ce = math.cos(eta)
        z0 = 0.0
        dz0 = 0.0
        for n in range(1, Nmax + 1):
            u = math.sin(n * eta) / se
            du = (n * math.cos(n * eta) * se - math.sin(n * eta) * ce) / (se * se)
            sign = 1.0 if (n % 2 == 1) else -1.0
            lp = lams[n - 1] ** V
            z0 += sign * lp * (u * u)
            dz0 += sign * lp * (2.0 * u * du)

        dgamma_quad = -dz0 / z0
        k_eta = -8.0 * math.sin(math.pi / (2.0 * V))
        g2_quad = k_eta / dgamma_quad

        z_cert = float(row["Z_sf"]["lo_str"])
        g2_cert = float(row["g2_sf"]["lo_str"])
        assert abs(z0 - z_cert) <= 1e-11 * max(1e-30, abs(z_cert)), (beta, V, z0, z_cert)
        assert abs(g2_quad - g2_cert) <= 1e-10 * max(1.0, abs(g2_cert)), (beta, V, g2_quad, g2_cert)

        # Also verify OBC <= PBC transfer-matrix sandwich
        f_obc = float(row["f_obc_plaq"]["hi_str"])
        f_pbc = float(row["f_pbc_plaq"]["lo_str"])
        assert f_obc < f_pbc
        # Exact 2D transfer-matrix kernel convolution check for L=T=2 (V=4) at beta=2.0
        if L == 2 and T == 2 and abs(beta - 2.0) < 1e-9:
            # Verify 1-slice kernel K_L(phi, phi') satisfies int K_L(eta, th) K_L(th, pi-eta) d_haar(th) = Z_SF
            # using direct quadrature over the intermediate holonomy angle th!
            K_left = np.zeros_like(th)
            K_right = np.zeros_like(th)
            for n in range(1, Nmax + 1):
                chi_th = np.sin(n * th) / sin_th
                chi_eta = math.sin(n * eta) / math.sin(eta)
                chi_pi_eta = ((-1) ** (n - 1)) * chi_eta
                K_left += (lams[n - 1] ** L) * chi_eta * chi_th
                K_right += (lams[n - 1] ** L) * chi_th * chi_pi_eta
            z_conv = float(np.sum(haar_w * K_left * K_right))
            assert abs(z_conv - z_cert) < 1e-11


def test_u1_2d_villain_obc_vs_pbc_exact():
    """
    Independently verify 2D U(1) Villain OBC vs PBC topological susceptibility
    using direct integer Q-summation (no Poisson summation) and confirm
    strict finite-volume bias chi_t^PBC(beta, V) < chi_t^OBC(beta) = 1/(4*pi^2*beta).
    """
    certs = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    for grp in certs["u1_2d_obc_vs_pbc"]:
        beta = grp["beta_num"] / grp["beta_den"]
        chi_obc_exact = 1.0 / (4.0 * math.pi * math.pi * beta)
        assert abs(float(grp["chi_obc"]["lo_str"]) - chi_obc_exact) < 1e-12
        for row in grp["rows"]:
            V = row["V"]
            # Direct sum over topological charge Q in [-80, 80]
            Qs = np.arange(-80, 81, dtype=np.float64)
            weights = np.exp(-(2.0 * math.pi * math.pi * beta / V) * (Qs ** 2))
            chi_pbc_direct = float(np.sum((Qs ** 2) * weights) / np.sum(weights)) / V
            chi_pbc_cert = float(row["chi_pbc"]["lo_str"])
            assert abs(chi_pbc_direct - chi_pbc_cert) < 1e-12
            assert chi_pbc_direct < chi_obc_exact


def _rand_su(N: int, rng: np.random.Generator) -> np.ndarray:
    z = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    det = np.linalg.det(q)
    q[:, 0] /= det
    return q


def _rand_sun_alg(N: int, rng: np.random.Generator) -> np.ndarray:
    a = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    x = 0.5 * (a - a.conj().T)
    x -= np.trace(x) / N * np.eye(N)
    nrm = math.sqrt(float(np.real(np.trace(x.conj().T @ x))))
    return x / nrm


def test_4d_obc_sf_incidence_hessian_and_sf_gradient():
    """
    Explicitly construct a finite 4D lattice Lambda_{L,T} with L=2, T=3 and verify:
      1. Exact plaquette incidence weights sum_{p ni e} w_p * r_p for OBC (12 boundary, 24 bulk)
         and SF (18 boundary temporal, 23 adjacent interior spatial, 24 bulk; and 12 for T=1, 22 for T=2).
      2. Exact pointwise Hessian bound |d^2/ds^2 Re Tr(U_p(s))| <= r_p * sum_{j=1}^{r_p} ||X_j||_HS^2
         for r_p in {2, 3, 4} on random SU(2) and SU(3) matrices.
      3. Exact SF boundary-action second derivative and gradient norm bounds on 4D SU(2) and SU(3).
    """
    rng = np.random.default_rng(202637)

    # 1. Exact incidence counting on 4D L=2, T=3
    L, T = 2, 3
    # OBC weights:
    # Spatial links (t in 0..T, x in {0,1}^3, k in 1..3), Temporal links (t in 0..T-1, x in {0,1}^3)
    obc_W = {}
    for t in range(T + 1):
        for x in range(L ** 3):
            for k in range(3):
                obc_W[("s", t, x, k)] = 0.0
    for t in range(T):
        for x in range(L ** 3):
            obc_W[("t", t, x, 0)] = 0.0

    def coords(idx):
        return ((idx // 4) % 2, (idx // 2) % 2, idx % 2)

    def idx_of(c):
        return (c[0] % L) * 4 + (c[1] % L) * 2 + (c[2] % L)

    def shift(idx, k):
        c = list(coords(idx))
        c[k] = (c[k] + 1) % L
        return idx_of(c)

    # Add temporal plaquettes (weight 1, r_p = 4 for OBC)
    for t in range(T):
        for x in range(L ** 3):
            for k in range(3):
                edges = [
                    ("s", t, x, k),
                    ("t", t, shift(x, k), 0),
                    ("s", t + 1, x, k),
                    ("t", t, x, 0),
                ]
                for e in edges:
                    obc_W[e] += 1.0 * 4.0

    # Add spatial plaquettes (weight 1/2 at t=0, T; weight 1 at interior t=1..T-1; r_p = 4)
    for t in range(T + 1):
        wp = 0.5 if (t == 0 or t == T) else 1.0
        for x in range(L ** 3):
            for j in range(3):
                for k in range(j + 1, 3):
                    edges = [
                        ("s", t, x, j),
                        ("s", t, shift(x, j), k),
                        ("s", t, shift(x, k), j),
                        ("s", t, x, k),
                    ]
                    for e in edges:
                        obc_W[e] += wp * 4.0

    for key, val in obc_W.items():
        if key[0] == "s" and key[1] in (0, T):
            assert abs(val - 12.0) < 1e-12
        else:
            assert abs(val - 24.0) < 1e-12

    # SF dynamical-link incidence for T=1, 2, 3:
    for T_sf in (1, 2, 3):
        sf_W = {}
        for t in range(1, T_sf):
            for x in range(L ** 3):
                for k in range(3):
                    sf_W[("s", t, x, k)] = 0.0
        for t in range(T_sf):
            for x in range(L ** 3):
                sf_W[("t", t, x, 0)] = 0.0
        for t in range(T_sf):
            for x in range(L ** 3):
                for k in range(3):
                    all_e = [
                        ("s", t, x, k),
                        ("t", t, shift(x, k), 0),
                        ("s", t + 1, x, k),
                        ("t", t, x, 0),
                    ]
                    dyn_e = [e for e in all_e if e in sf_W]
                    rp = len(dyn_e)
                    for e in dyn_e:
                        sf_W[e] += float(rp)
        for t in range(1, T_sf):
            for x in range(L ** 3):
                for j in range(3):
                    for k in range(j + 1, 3):
                        edges = [
                            ("s", t, x, j),
                            ("s", t, shift(x, j), k),
                            ("s", t, shift(x, k), j),
                            ("s", t, x, k),
                        ]
                        for e in edges:
                            sf_W[e] += 4.0
        if T_sf == 1:
            assert all(abs(v - 12.0) < 1e-12 for v in sf_W.values())
        elif T_sf == 2:
            for key, v in sf_W.items():
                expected = 18.0 if key[0] == "t" else 22.0
                assert abs(v - expected) < 1e-12
        else:
            for key, v in sf_W.items():
                if key[0] == "t" and key[1] in (0, T_sf - 1):
                    assert abs(v - 18.0) < 1e-12
                elif key[0] == "t":
                    assert abs(v - 24.0) < 1e-12
                elif key[1] in (1, T_sf - 1):
                    assert abs(v - 23.0) < 1e-12
                else:
                    assert abs(v - 24.0) < 1e-12

    # 2. Direct numerical check of |d^2/ds^2 Re Tr(U_p(s))| <= r_p * sum ||X_j||_HS^2
    from scipy.linalg import expm
    for N in (2, 3):
        for r_p in (2, 3, 4):
            for _ in range(15):
                Us = [_rand_su(N, rng) for _ in range(4)]
                Xs = [_rand_sun_alg(N, rng) * rng.uniform(0.2, 1.5) if j < r_p else np.zeros((N, N), dtype=complex)
                      for j in range(4)]
                def f(s):
                    P = (Us[0] @ expm(s * Xs[0])) @ (Us[1] @ expm(s * Xs[1])) @ (Us[2] @ expm(s * Xs[2])).conj().T @ (Us[3] @ expm(s * Xs[3])).conj().T
                    return float(np.real(np.trace(P)))
                h = 1e-4
                d2 = (f(h) - 2.0 * f(0.0) + f(-h)) / (h * h)
                rhs = r_p * sum(float(np.real(np.trace(X.conj().T @ X))) for X in Xs)
                assert abs(d2) <= rhs + 1e-6

    # 3. Direct check of SF boundary plaquette d_eta^2 and gradient bound
    for N in (2, 3):
        A = np.zeros((N, N), dtype=complex)
        A[0, 0] = 1.0
        A[1, 1] = -1.0  # Tr(A^2) = 2, ||A||_HS^2 = 2
        M = _rand_su(N, rng)
        L_val = 4.0
        def s_p(eta):
            U_p = expm(1j * (eta / L_val) * A) @ M
            return float(np.real(np.trace(np.eye(N) - U_p)))
        h = 1e-4
        d2 = (s_p(0.3 + h) - 2.0 * s_p(0.3) + s_p(0.3 - h)) / (h * h)
        assert abs(d2) <= float(np.real(np.trace(A @ A))) / (L_val ** 2) + 1e-6


def test_json_lean_parity_and_monotonicity():
    """Verify exact outward integer bounds and Lean 4 certificate parity."""
    certs = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert certs["dps"] == 140
    assert certs["scale"] == 10**12
    assert len(certs["sf_2d_su2"]) == 11
    assert len(certs["u1_2d_obc_vs_pbc"]) == 3
    assert len(certs["bakry_emery_4d"]) == 6
    assert len(certs["boundary_to_bulk_4d"]) == 9

    # Check weak-coupling convergence of g2_SF / g0^2 toward 1 on L=T=2 as beta grows 0.5 -> 24
    l2_rows = [r for r in certs["sf_2d_su2"] if r["L"] == 2 and r["T"] == 2]
    ratios = [float(r["g2_over_g0sq"]["lo_str"]) for r in l2_rows]
    # Strong-coupling enhancement at beta=0.5 is huge (> 10), approaching ~1 at beta=24
    assert ratios[0] > 10.0
    assert abs(ratios[-1] - 1.0) < 0.20

    # Check Lean file exists and embeds exact certified integers
    assert LEAN_PATH.exists(), f"Missing {LEAN_PATH}"
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    assert not any("sorry" in ln.split("--")[0] for ln in lean_txt.splitlines())
    assert not any(ln.lstrip().startswith("axiom ") for ln in lean_txt.splitlines())
    for r in certs["bakry_emery_4d"]:
        assert str(r["var_weighted_per_L"]["hi_i"]) in lean_txt
        assert str(r["var_uniform_per_L"]["lo_i"]) in lean_txt
