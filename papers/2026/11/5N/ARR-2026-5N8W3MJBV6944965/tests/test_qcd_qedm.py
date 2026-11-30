"""
Independent pytest verification suite (4 tests) for YM-57:
1. Explicit 2D 4x4 SU(3) + non-compact QED_M photon tests verifying zero sign problem,
   charge-conjugation invariance det D(U^*, -A) == det D(U, A), and pointwise
   electromagnetic pion-splitting bound 0 <= Delta_chi_EM <= (Delta e)^2 ||A||_2^2 / (4 V m^4).
2. Exact 1D SU(2) + QED_M coupled partition function & EM shift verified against 2D
   Gauss-Legendre x Gauss-Hermite quadrature across all 6 rows of Table 2 to < 1e-11.
3. Explicit finite-difference verification of exact gluon-photon tangent orthogonality
   ||D_st'||_HS^2 == (1/2)||X||_HS^2 + (N e_f^2 / 2)||a||_2^2, Schatten-1 bound on D_st'',
   and dynamical fermion Hessian ceiling on 2D 4x4 SU(3) x R^{|E|}.
4. Full JSON schema & Lean 4.36.0 integer parity across all 22 benchmark rows.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_qcd_qedm.json"
LEAN_FILE = BASE / "lean" / "QcdQedMCerts.lean"


def random_su_n(rng: np.random.Generator, N: int) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    h = 0.5 * (a - a.conj().T)
    h -= (np.trace(h) / N) * np.eye(N, dtype=complex)
    vals, vecs = np.linalg.eigh(1j * h)
    u = vecs @ np.diag(np.exp(-1j * vals)) @ vecs.conj().T
    u /= np.linalg.det(u) ** (1.0 / N)
    return u


def random_su_n_alg(rng: np.random.Generator, N: int) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    h = 0.5 * (a - a.conj().T)
    h -= (np.trace(h) / N) * np.eye(N, dtype=complex)
    return h


def exp_anti_herm(X: np.ndarray) -> np.ndarray:
    vals, vecs = np.linalg.eigh(1j * X)
    return vecs @ np.diag(np.exp(-1j * vals)) @ vecs.conj().T


def build_qcd_qedm_2d(U: np.ndarray, A: np.ndarray, L: int, N: int, m: float, ef: float) -> np.ndarray:
    V = L * L
    D = m * np.eye(N * V, dtype=complex)
    for t in range(L):
        for x in range(L):
            i = t * L + x
            j0 = ((t + 1) % L) * L + x
            j1 = t * L + ((x + 1) % L)
            eta1 = -1.0 if (t % 2 == 1) else 1.0
            u0 = np.exp(1j * ef * A[t, x, 0]) * U[t, x, 0]
            u1 = np.exp(1j * ef * A[t, x, 1]) * U[t, x, 1]
            D[N * i : N * (i + 1), N * j0 : N * (j0 + 1)] += 0.5 * u0
            D[N * j0 : N * (j0 + 1), N * i : N * (i + 1)] -= 0.5 * u0.conj().T
            D[N * i : N * (i + 1), N * j1 : N * (j1 + 1)] += 0.5 * eta1 * u1
            D[N * j1 : N * (j1 + 1), N * i : N * (i + 1)] -= 0.5 * eta1 * u1.conj().T
    return D


def test_2d_su3_qedm_positivity_charge_conj_and_em_splitting():
    rng = np.random.default_rng(5701)
    L, N = 4, 3
    V = L * L
    U = np.empty((L, L, 2, N, N), dtype=complex)
    for t in range(L):
        for x in range(L):
            for mu in range(2):
                U[t, x, mu] = random_su_n(rng, N)
    A = rng.normal(scale=0.8, size=(L, L, 2))

    m = 1.0
    eu, ed = 0.2, -0.1  # Delta e = 0.3
    Du = build_qcd_qedm_2d(U, A, L, N, m, eu)
    Dd = build_qcd_qedm_2d(U, A, L, N, m, ed)
    Du_cc = build_qcd_qedm_2d(U.conj(), -A, L, N, m, eu)

    su, ldu = np.linalg.slogdet(Du)
    sd, ldd = np.linalg.slogdet(Dd)
    scc, ldcc = np.linalg.slogdet(Du_cc)
    assert abs(su - 1.0) < 1e-12 and abs(sd - 1.0) < 1e-12 and abs(scc - 1.0) < 1e-12
    assert abs(ldu - ldcc) < 1e-12  # exact charge-conjugation invariance!

    Gu = np.linalg.inv(Du)
    Gd = np.linalg.inv(Dd)
    sigu = float(np.real(np.trace(Gu))) / (N * V)
    sigd = float(np.real(np.trace(Gd))) / (N * V)
    chi_pip = float(np.real(np.trace(Gu.conj().T @ Gd))) / (N * V)
    dchi_em = 0.5 * (sigu + sigd) / m - chi_pip
    dchi_hs = 0.5 * float(np.sum(np.abs(Gu - Gd) ** 2)) / (N * V)
    assert abs(dchi_em - dchi_hs) < 1e-12
    sin_bound = float(np.sum(np.sin(0.5 * (eu - ed) * A) ** 2)) / (V * (m ** 4))
    quad_bound = ((eu - ed) ** 2) * float(np.sum(A * A)) / (4.0 * V * (m ** 4))
    assert 0.0 <= dchi_em <= sin_bound + 1e-12 <= quad_bound + 1e-12


def test_1d_su2_qedm_coupled_quadrature():
    xs_phi, ws_phi = np.polynomial.legendre.leggauss(64)
    phis = 0.5 * np.pi * (xs_phi + 1.0)
    w_phi = 0.5 * np.pi * ws_phi * (2.0 / np.pi) * (np.sin(phis) ** 2)

    # Gauss-Hermite for standard normal Z ~ N(0, 1): E[f(Z)] = sum (w_h / sqrt(pi)) f(sqrt(2) x_h)
    xh, wh = np.polynomial.hermite.hermgauss(64)
    w_z = wh / math.sqrt(math.pi)
    zs = math.sqrt(2.0) * xh

    phi_g, z_g = np.meshgrid(phis, zs, indexing="ij")
    w2 = np.outer(w_phi, w_z)

    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    specs = [
        (2, 0.5, 0.2, 0.5),
        (2, 0.5, 0.5, 0.5),
        (2, 0.5, 1.0, 0.5),
        (4, 0.25, 0.5, 0.5),
        (4, 0.5, 0.5, 0.5),
        (6, 0.5, 0.5, 0.5),
    ]
    for row, (Nt, m, ef, mg) in zip(d["table2_1d_su2_qedm"], specs):
        Cm = math.cosh(Nt * math.asinh(m))
        sigma = math.sqrt(Nt) * ef / mg
        Phi = sigma * z_g
        det_val = (2.0 ** (2 - 2 * Nt)) * (Cm - np.cos(Phi + phi_g)) * (Cm - np.cos(Phi - phi_g))
        z_q = float(np.sum(w2 * det_val))
        z0 = (2.0 ** (2 - 2 * Nt)) * (Cm * Cm + 0.25)
        fe_q = math.log(z_q) / Nt
        df_q = math.log(z0 / z_q) / Nt
        assert abs(fe_q - row["fe_lo"] / 1e12) < 1e-11
        assert abs(df_q - row["dfem_lo"] / 1e12) < 1e-11


def test_gluon_photon_orthogonality_and_hessian():
    rng = np.random.default_rng(5702)
    L, N = 4, 3
    U = np.empty((L, L, 2, N, N), dtype=complex)
    X = np.empty_like(U)
    for t in range(L):
        for x in range(L):
            for mu in range(2):
                U[t, x, mu] = random_su_n(rng, N)
                X[t, x, mu] = random_su_n_alg(rng, N)
    A = rng.normal(scale=0.5, size=(L, L, 2))
    a_dir = rng.normal(size=(L, L, 2))
    tot = math.sqrt(float(np.sum(np.abs(X) ** 2)) + float(np.sum(a_dir ** 2)))
    X /= tot
    a_dir /= tot
    nx2 = float(np.sum(np.abs(X) ** 2))
    na2 = float(np.sum(a_dir ** 2))

    m, ef = 5.0, 0.4
    eps = 1e-5

    def build_s(s: float):
        Us = np.empty_like(U)
        for t in range(L):
            for x in range(L):
                for mu in range(2):
                    Us[t, x, mu] = U[t, x, mu] @ exp_anti_herm(s * X[t, x, mu])
        return build_qcd_qedm_2d(Us, A + s * a_dir, L, N, m, ef)

    D0 = build_s(0.0)
    Dp = build_s(eps)
    Dm = build_s(-eps)
    D1 = (Dp - Dm) / (2.0 * eps)
    D2 = (Dp - 2.0 * D0 + Dm) / (eps * eps)

    # Exact gluon-photon orthogonality: ||D'||_HS^2 == (1/2)||X||_HS^2 + (N ef^2 / 2)||a||_2^2
    hs2 = float(np.sum(np.abs(D1) ** 2))
    exp_hs2 = 0.5 * nx2 + 0.5 * N * (ef * ef) * na2
    assert abs(hs2 - exp_hs2) < 1e-8

    # Schatten-1 bound: ||D''||_1 <= 2 ||X||_HS^2 + 2 N ef^2 ||a||_2^2
    s1 = float(np.sum(np.linalg.svd(D2, compute_uv=False)))
    assert s1 <= 2.0 * nx2 + 2.0 * N * (ef * ef) * na2 + 1e-7

    # Exact fermion action Hessian bound
    sf_p = -float(np.linalg.slogdet(Dp)[1])
    sf_0 = -float(np.linalg.slogdet(D0)[1])
    sf_m = -float(np.linalg.slogdet(Dm)[1])
    hess_sf = abs((sf_p - 2.0 * sf_0 + sf_m) / (eps * eps))
    hm = 2.0 / m + 1.0 / (2.0 * m * m)
    assert hess_sf <= hm * (nx2 + N * (ef * ef) * na2) + 1e-7


def test_json_schema_and_lean_parity():
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    lean_txt = LEAN_FILE.read_text(encoding="utf-8")
    assert d["dps"] == 140
    assert d["scale"] == 10**12
    assert len(d["table1_quenched_em"]) == 8
    assert len(d["table2_1d_su2_qedm"]) == 6
    assert len(d["table3_be4d_qcd_qedm"]) == 8
    for r in d["table1_quenched_em"]:
        for k in ("q_ceil_hi", "pw_cap_hi", "a2_cap_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table2_1d_su2_qedm"]:
        for k in ("fe_lo", "fe_hi", "dfem_lo", "dfem_hi"):
            val = r[k]
            s = f"({val})" if val < 0 else str(val)
            assert s in lean_txt
    for r in d["table3_be4d_qcd_qedm"]:
        for k in ("kap_lo", "v_cov_hi", "em_dyn_hi", "c_g_lo"):
            assert str(r[k]) in lean_txt
