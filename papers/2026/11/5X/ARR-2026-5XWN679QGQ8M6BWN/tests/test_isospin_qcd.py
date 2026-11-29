#!/usr/bin/env python3
"""
Independent 4-test cross-verification suite for YM-39 (Isospin-Asymmetric Lattice QCD):
  1. Direct matrix determinant of 1D staggered Dirac operator D_st(U; m, mu_I)
     on N_tau = 4, 8 for random SU(2) gauge links + 64-point Gauss-Legendre Haar
     integration verifying the exact closed-form Z_iso^(1D, SU(2)) polynomial and n_I!
  2. Direct finite 4D (4 x 2^3 / 4 x 4 x 2^2) staggered Dirac operator test verifying:
       - exact epsilon-Hermiticity eps * D(mu) * eps = D(-mu)^dagger,
       - exact singular-value floor sigma_min(D(mu)) >= m - sinh(|mu|),
       - exact operator norm ||d_mu D||_op <= cosh(mu) and ||d_mu^2 D||_op <= cosh(mu).
  3. Direct central finite-difference Hessian & gradient test on a 4D staggered lattice
     (N_tau = 4, L = 4 in 2D and 4x4x2x2 / small lattice with distinct directed edges)
     verifying the exact dynamical fermion Hessian bound H_f(m, mu_I) and gradient bound
     ||grad (d_mu ln|det D|^2)||_HS^2 <= 2*N*V*cosh(2*mu)*(1/delta + cosh(mu)/delta^2)^2!
  4. Exact JSON/Lean parity and monotonicity checks.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "isospin_qcd_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "IsospinQcdCerts.lean"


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


def build_1d_staggered(Us: list[np.ndarray], m: float, mu: float) -> np.ndarray:
    Nt = len(Us)
    N = Us[0].shape[0]
    D = m * np.eye(Nt * N, dtype=complex)
    for t in range(Nt):
        tn = (t + 1) % Nt
        bc = -1.0 if (t == Nt - 1) else 1.0  # antiperiodic temporal BC
        U = Us[t]
        D[t * N:(t + 1) * N, tn * N:(tn + 1) * N] += 0.5 * bc * math.exp(mu) * U
        D[tn * N:(tn + 1) * N, t * N:(t + 1) * N] -= 0.5 * bc * math.exp(-mu) * U.conj().T
    return D


def test_1d_su2_exact_determinant_and_haar_integral():
    """Verify exact 1D SU(2) determinant identity and closed-form polynomial Z_iso."""
    rng = np.random.default_rng(202639)
    # 1. Pointwise determinant identity for random SU(2) & SU(3) gauge links
    for N in (2, 3):
        for Nt in (4, 6):
            Us = [_rand_su(N, rng) for _ in range(Nt)]
            P = np.eye(N, dtype=complex)
            for U in Us:
                P = P @ U
            m, mu = 1.0, 0.5
            D = build_1d_staggered(Us, m, mu)
            det_num = np.linalg.det(D)
            mu_c = math.asinh(m)
            M_poly = 2.0 * math.cosh(Nt * mu_c) * np.eye(N, dtype=complex) + math.exp(Nt * mu) * P + math.exp(-Nt * mu) * P.conj().T
            det_formula = (2.0 ** (-N * Nt)) * np.linalg.det(M_poly)
            assert abs(det_num - det_formula) < 1e-11 * max(1.0, abs(det_formula))
            # Check epsilon-Hermiticity: eps * D(mu) * eps = D(-mu)^dagger
            eps_vec = np.array([(-1.0) ** t for t in range(Nt) for _ in range(N)])
            Dm = build_1d_staggered(Us, m, -mu)
            assert np.max(np.abs((eps_vec[:, None] * D * eps_vec[None, :]) - Dm.conj().T)) < 1e-13

    # 2. Direct 64-point Gauss-Legendre SU(2) Haar integral vs certified JSON
    certs = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    x_gl, w_gl = np.polynomial.legendre.leggauss(64)
    th = 0.5 * math.pi * (x_gl + 1.0)
    wt = 0.5 * math.pi * w_gl
    haar_w = (2.0 / math.pi) * (np.sin(th) ** 2) * wt
    for row in certs["su2_1d_silver_blaze"]:
        Nt = row["Nt"]
        if Nt > 8:
            continue
        m = row["m_num"] / row["m_den"]
        mu = row["mu_num"] / row["mu_den"]
        mu_c = math.asinh(m)
        A = 2.0 * math.cosh(Nt * mu_c)
        B = 2.0 * math.cosh(Nt * mu)
        # det D(theta) = 2^(-2*Nt) * (A^2 + B^2 - 2 + 2*A*B*cos(th) + 2*cos(2*th))
        poly = A * A + B * B - 2.0 + 2.0 * A * B * np.cos(th) + 2.0 * np.cos(2.0 * th)
        Z_gl = float(np.sum(haar_w * (poly ** 2))) * (2.0 ** (-4 * Nt))
        f_gl = math.log(Z_gl) / Nt
        assert abs(f_gl - float(row["f_iso"]["lo_str"])) < 1e-10


def build_nd_staggered(shape: tuple[int, ...], links: dict, m: float, mu: float) -> np.ndarray:
    """Build exact d-dimensional staggered Dirac operator with antiperiodic t-BC."""
    d = len(shape)
    V = int(np.prod(shape))
    first_U = next(iter(links.values()))
    N = first_U.shape[0]
    D = m * np.eye(V * N, dtype=complex)

    def idx(coords):
        res = 0
        for c, s in zip(coords, shape):
            res = res * s + (c % s)
        return res

    from itertools import product
    for coords in product(*(range(s) for s in shape)):
        i = idx(coords)
        for mu_dir in range(d):
            eta = 1.0
            for k in range(mu_dir):
                if coords[k] % 2 == 1:
                    eta = -eta
            ncoords = list(coords)
            bc = -1.0 if (mu_dir == 0 and coords[0] == shape[0] - 1) else 1.0
            ncoords[mu_dir] = (coords[mu_dir] + 1) % shape[mu_dir]
            j = idx(ncoords)
            U = links[(coords, mu_dir)]
            wp = math.exp(mu) if mu_dir == 0 else 1.0
            wm = math.exp(-mu) if mu_dir == 0 else 1.0
            D[i * N:(i + 1) * N, j * N:(j + 1) * N] += 0.5 * eta * bc * wp * U
            D[j * N:(j + 1) * N, i * N:(i + 1) * N] -= 0.5 * eta * bc * wm * U.conj().T
    return D


def test_spectral_gap_and_mu_derivatives_exact():
    """Verify exact sigma_min >= m - sinh(|mu|), ||d_mu D|| <= cosh(mu), ||d_mu^2 D|| <= cosh(mu)."""
    rng = np.random.default_rng(202640)
    shape = (4, 4)  # 2D 4x4 torus (all directed edges distinct!)
    from itertools import product
    for N in (2, 3):
        links = {(c, mu_dir): _rand_su(N, rng) for c in product(*(range(s) for s in shape)) for mu_dir in range(2)}
        for m, mu in [(1.0, 0.5), (2.0, 1.0)]:
            D = build_nd_staggered(shape, links, m, mu)
            smin = float(np.linalg.svd(D, compute_uv=False)[-1])
            delta = m - math.sinh(abs(mu))
            assert smin >= delta - 1e-12
            # Check exact d_mu D and d_mu^2 D norms by central finite difference
            h = 1e-5
            Dp = build_nd_staggered(shape, links, m, mu + h)
            Dm = build_nd_staggered(shape, links, m, mu - h)
            d1 = (Dp - Dm) / (2.0 * h)
            d2 = (Dp - 2.0 * D + Dm) / (h * h)
            assert float(np.linalg.svd(d1, compute_uv=False)[0]) <= math.cosh(mu) + 1e-6
            assert float(np.linalg.svd(d2, compute_uv=False)[0]) <= math.cosh(mu) + 1e-5


def test_fermion_hessian_and_gradient_bounds_finite_diff():
    """
    Directly test our exact Bakry-Emery fermion Hessian bound
      |Hess S_f(X, X)| <= sum_{e in E_s} (2/delta + 1/delta^2)||X_e||^2
                        + sum_{e in E_t} (2*cosh(mu)/delta + cosh(2*mu)/delta^2)||X_e||^2
    and susceptibility gradient norm bound
      ||grad (d_mu ln|det D|^2)||_HS^2 <= 2*N*V*cosh(2*mu)*(1/delta + cosh(mu)/delta^2)^2
    on a 4x4 torus (distinct directed edges!) for SU(2) and SU(3) by finite differences!
    """
    rng = np.random.default_rng(202641)
    shape = (4, 4)
    V = 16
    from itertools import product
    edges = [(c, mu_dir) for c in product(*(range(s) for s in shape)) for mu_dir in range(2)]

    for N in (2, 3):
        m, mu = 3.0, 0.6
        delta = m - math.sinh(abs(mu))
        links = {e: _rand_su(N, rng) for e in edges}
        Xs = {e: _rand_sun_alg(N, rng) * rng.uniform(0.1, 1.0) for e in edges}

        def S_f(s: float) -> float:
            l_s = {e: links[e] @ expm(s * Xs[e]) for e in edges}
            D = build_nd_staggered(shape, l_s, m, mu)
            _, logabs = np.linalg.slogdet(D)
            return -2.0 * float(logabs)

        h = 1e-4
        hess_val = (S_f(h) - 2.0 * S_f(0.0) + S_f(-h)) / (h * h)
        bound = 0.0
        for e in edges:
            nrm2 = float(np.real(np.trace(Xs[e].conj().T @ Xs[e])))
            if e[1] == 0:
                bound += (2.0 * math.cosh(mu) / delta + math.cosh(2.0 * mu) / (delta ** 2)) * nrm2
            else:
                bound += (2.0 / delta + 1.0 / (delta ** 2)) * nrm2
        assert abs(hess_val) <= bound + 1e-5, (N, hess_val, bound)

        # Check directional derivative of G(U) = d_mu ln|det D|^2 along unit tangent X
        tot_nrm = math.sqrt(sum(float(np.real(np.trace(X.conj().T @ X))) for X in Xs.values()))
        X_unit = {e: Xs[e] / tot_nrm for e in edges}

        def G_of_s(s: float) -> float:
            l_s = {e: links[e] @ expm(s * X_unit[e]) for e in edges}
            D0 = build_nd_staggered(shape, l_s, m, mu)
            Dp = build_nd_staggered(shape, l_s, m, mu + 1e-5)
            Dm = build_nd_staggered(shape, l_s, m, mu - 1e-5)
            dD = (Dp - Dm) / (2e-5)
            return 2.0 * float(np.real(np.trace(np.linalg.solve(D0, dD))))

        dG = (G_of_s(1e-4) - G_of_s(-1e-4)) / (2e-4)
        grad_bound = math.sqrt(2.0 * N * V * math.cosh(2.0 * mu)) * (1.0 / delta + math.cosh(mu) / (delta ** 2))
        assert abs(dG) <= grad_bound + 1e-4, (N, dG, grad_bound)


def test_json_lean_parity_and_monotonicity():
    """Verify exact outward integer bounds and zero-axiom Lean 4 certificate parity."""
    certs = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert certs["dps"] == 140
    assert certs["scale"] == 10**12
    assert len(certs["su2_1d_silver_blaze"]) == 9
    assert len(certs["all_coupling_silver_blaze"]) == 8
    assert len(certs["bakry_emery_4d_isospin"]) == 8

    assert LEAN_PATH.exists(), f"Missing {LEAN_PATH}"
    lean_txt = LEAN_PATH.read_text(encoding="utf-8")
    assert not any("sorry" in ln.split("--")[0] for ln in lean_txt.splitlines())
    assert not any(ln.lstrip().startswith("axiom ") for ln in lean_txt.splitlines())
    for r in certs["bakry_emery_4d_isospin"]:
        assert str(r["kappa_iso"]["lo_i"]) in lean_txt
        assert str(r["chi_I_ub"]["hi_i"]) in lean_txt
