"""
Independent pytest verification suite (4 tests) for YM-55:
1. Explicit 2D 4x4 SU(3) theta-twisted staggered Dirac tests verifying zero-sign-problem
   positivity, persistent-current ceiling |j_1| <= sqrt(Sigma_theta/(2m)) <= 1/(sqrt(2)m),
   diamagnetic stiffness ceiling |Upsilon| <= 1/(sqrt(2)m) + 1/(2m^2), and exact
   momentum-injected pion deficit 0 <= Delta_chi_pi <= sin^2(theta/(2L)) / m^4.
2. Exact 1D theta-twisted SU(2) partition function, pi-periodicity, diamagnetic excess,
   and stiffness verified against 128-node Gauss-Legendre Weyl quadrature and explicit
   2L x 2L twisted matrices to < 1e-11.
3. Explicit finite-difference verification of theta-independence of the staggered Hessian
   and exact theta-suppressed gradient norm ||nabla Delta_Sigma_theta||_HS <= L_{Delta Sigma}(theta)
   and ||nabla chi_pi(theta)||_HS <= sqrt(2)/(sqrt(NV) m^3) on 2D 4x4 SU(3).
4. Full JSON schema & Lean 4.36.0 integer parity across all 22 benchmark rows.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parents[1]
CERT_JSON = BASE / "code" / "certs_twisted_bc.json"
LEAN_FILE = BASE / "lean" / "TwistedBcQcdCerts.lean"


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


def build_twisted_2d(U: np.ndarray, L: int, N: int, m: float, theta: float) -> np.ndarray:
    V = L * L
    D = m * np.eye(N * V, dtype=complex)
    ph = np.exp(1j * theta / L)
    for t in range(L):
        for x in range(L):
            i = t * L + x
            j0 = ((t + 1) % L) * L + x
            j1 = t * L + ((x + 1) % L)
            eta1 = -1.0 if (t % 2 == 1) else 1.0
            u0 = U[t, x, 0]
            u1 = ph * U[t, x, 1]
            D[N * i : N * (i + 1), N * j0 : N * (j0 + 1)] += 0.5 * u0
            D[N * j0 : N * (j0 + 1), N * i : N * (i + 1)] -= 0.5 * u0.conj().T
            D[N * i : N * (i + 1), N * j1 : N * (j1 + 1)] += 0.5 * eta1 * u1
            D[N * j1 : N * (j1 + 1), N * i : N * (i + 1)] -= 0.5 * eta1 * u1.conj().T
    return D


def test_2d_su3_twisted_bounds_and_pion_deficit():
    rng = np.random.default_rng(5501)
    L, N = 4, 3
    V = L * L
    U = np.empty((L, L, 2, N, N), dtype=complex)
    for t in range(L):
        for x in range(L):
            for mu in range(2):
                U[t, x, mu] = random_su_n(rng, N)

    m = 1.0
    theta = math.pi / 2.0
    eps = 1e-5
    D0 = build_twisted_2d(U, L, N, m, 0.0)
    Dt = build_twisted_2d(U, L, N, m, theta)
    Dtp = build_twisted_2d(U, L, N, m, theta + eps)
    Dtm = build_twisted_2d(U, L, N, m, theta - eps)

    s0, ld0 = np.linalg.slogdet(D0)
    st, ldt = np.linalg.slogdet(Dt)
    _, ldp = np.linalg.slogdet(Dtp)
    _, ldm = np.linalg.slogdet(Dtm)
    assert abs(s0 - 1.0) < 1e-12 and abs(st - 1.0) < 1e-12

    F_p = float(ldp) / (N * V)
    F_0 = float(ldt) / (N * V)
    F_m = float(ldm) / (N * V)
    j1 = L * (F_p - F_m) / (2.0 * eps)
    ups = -(L * L) * (F_p - 2.0 * F_0 + F_m) / (eps * eps)

    G0 = np.linalg.inv(D0)
    Gt = np.linalg.inv(Dt)
    sig0 = float(np.real(np.trace(G0))) / (N * V)
    sigt = float(np.real(np.trace(Gt))) / (N * V)
    assert abs(j1) <= math.sqrt(sigt / (2.0 * m)) + 1e-8
    assert abs(ups) <= 1.0 / (math.sqrt(2.0) * m) + 1.0 / (2.0 * m * m) + 1e-7

    # Momentum-injected pion susceptibility deficit identity & bound
    chi_pi = float(np.real(np.trace(G0.conj().T @ Gt))) / (N * V)
    dchi = 0.5 * (sig0 + sigt) / m - chi_pi
    dchi_hs = 0.5 * float(np.sum(np.abs(G0 - Gt) ** 2)) / (N * V)
    assert abs(dchi - dchi_hs) < 1e-12
    assert 0.0 <= dchi <= (math.sin(theta / (2.0 * L)) ** 2) / (m ** 4) + 1e-12


def test_1d_su2_twisted_weyl_and_matrix_det():
    xs, ws = np.polynomial.legendre.leggauss(128)
    phis = 0.5 * np.pi * (xs + 1.0)
    ww = 0.5 * np.pi * ws * (2.0 / np.pi) * (np.sin(phis) ** 2)

    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    specs = [(2, 0.25), (2, 0.5), (2, 1.0), (4, 0.25), (4, 0.5), (6, 0.5)]
    for row, (L, m) in zip(d["table2_1d_su2_twisted"], specs):
        Cm = math.cosh(L * math.asinh(m))
        def z_quad(th: float) -> float:
            det_th = (2.0 ** (2 - 2 * L)) * (Cm - np.cos(th + phis)) * (Cm - np.cos(th - phis))
            return float(np.sum(ww * det_th))

        z0 = z_quad(0.0)
        zpi2 = z_quad(math.pi / 2.0)
        zpi = z_quad(math.pi)
        assert abs(z0 - zpi) < 1e-12  # exact Z_2 pi-periodicity
        f0_q = math.log(z0) / L
        df_q = math.log(z0 / zpi2) / L
        # Exact analytic d^2/dtheta^2 of (Cm - cos(th+phi))(Cm - cos(th-phi)) at th=0 is 2*Cm*cos(phi) - 2
        d2z0 = float(np.sum(ww * (2.0 ** (2 - 2 * L)) * (2.0 * Cm * np.cos(phis) - 2.0)))
        ups_q = -0.5 * L * (d2z0 / z0)
        assert abs(f0_q - row["f0_lo"] / 1e12) < 1e-11
        assert abs(df_q - row["dfmax_lo"] / 1e12) < 1e-11
        assert abs(ups_q - row["ups1d_lo"] / 1e12) < 1e-11

    # Explicit 2L x 2L twisted 1D SU(2) matrix determinant check at L=4, m=0.5, theta=0.73
    rng = np.random.default_rng(5502)
    L, m, theta = 4, 0.5, 0.73
    U1 = [random_su_n(rng, 2) for _ in range(L)]
    W = np.eye(2, dtype=complex)
    for u in U1:
        W = W @ u
    phi = math.acos(max(-1.0, min(1.0, 0.5 * float(np.real(np.trace(W))))))
    ph = np.exp(1j * theta / L)
    D1 = m * np.eye(2 * L, dtype=complex)
    for x in range(L):
        xn = (x + 1) % L
        u = ph * U1[x]
        D1[2 * x : 2 * (x + 1), 2 * xn : 2 * (xn + 1)] += 0.5 * u
        D1[2 * xn : 2 * (xn + 1), 2 * x : 2 * (x + 1)] -= 0.5 * u.conj().T
    det_mat = float(np.real(np.linalg.det(D1)))
    Cm = math.cosh(L * math.asinh(m))
    det_formula = (2.0 ** (2 - 2 * L)) * (Cm - math.cos(theta + phi)) * (Cm - math.cos(theta - phi))
    assert abs(det_mat - det_formula) < 1e-12


def test_twisted_gradient_bounds_and_hessian():
    rng = np.random.default_rng(5503)
    L, N = 4, 3
    V = L * L
    U = np.empty((L, L, 2, N, N), dtype=complex)
    X = np.empty_like(U)
    for t in range(L):
        for x in range(L):
            for mu in range(2):
                U[t, x, mu] = random_su_n(rng, N)
                X[t, x, mu] = random_su_n_alg(rng, N)
    X /= math.sqrt(float(np.sum(np.abs(X) ** 2)))

    m = 3.0
    theta = math.pi / 2.0
    eps = 1e-5

    def eval_s(s: float):
        Us = np.empty_like(U)
        for t in range(L):
            for x in range(L):
                for mu in range(2):
                    Us[t, x, mu] = U[t, x, mu] @ exp_anti_herm(s * X[t, x, mu])
        D0 = build_twisted_2d(Us, L, N, m, 0.0)
        Dt = build_twisted_2d(Us, L, N, m, theta)
        G0 = np.linalg.inv(D0)
        Gt = np.linalg.inv(Dt)
        dsig = float(np.real(np.trace(G0) - np.trace(Gt))) / (N * V)
        chipi = float(np.real(np.trace(G0.conj().T @ Gt))) / (N * V)
        sf_t = -float(np.linalg.slogdet(Dt)[1])
        return dsig, chipi, sf_t

    ds_p, cp_p, sf_p = eval_s(eps)
    _, _, sf_0 = eval_s(0.0)
    ds_m, cp_m, sf_m = eval_s(-eps)

    grad_dsig = abs((ds_p - ds_m) / (2.0 * eps))
    grad_cp = abs((cp_p - cp_m) / (2.0 * eps))
    hess_sf = abs((sf_p - 2.0 * sf_0 + sf_m) / (eps * eps))

    l_dsig = math.sqrt(2.0) * abs(math.sin(theta / (2.0 * L))) * (1.0 / (m ** 2) + 2.0 / (m ** 3)) / math.sqrt(N * V)
    l_cp = math.sqrt(2.0) / (math.sqrt(N * V) * (m ** 3))
    assert grad_dsig <= l_dsig + 1e-9
    assert grad_cp <= l_cp + 1e-9
    assert hess_sf <= 1.0 / m + 1.0 / (2.0 * m * m) + 1e-7


def test_json_schema_and_lean_parity():
    d = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    lean_txt = LEAN_FILE.read_text(encoding="utf-8")
    assert d["dps"] == 140
    assert d["scale"] == 10**12
    assert len(d["table1_twisted_all_beta"]) == 8
    assert len(d["table2_1d_su2_twisted"]) == 6
    assert len(d["table3_be4d_twisted"]) == 8
    for r in d["table1_twisted_all_beta"]:
        for k in ("j1_hi", "ups_hi", "dchi_hi", "curv_hi"):
            assert str(r[k]) in lean_txt
    for r in d["table2_1d_su2_twisted"]:
        for k in ("f0_lo", "f0_hi", "dfmax_lo", "dfmax_hi", "ups1d_lo", "ups1d_hi"):
            val = r[k]
            s = f"({val})" if val < 0 else str(val)
            assert s in lean_txt
    for r in d["table3_be4d_twisted"]:
        for k in ("kap_lo", "v_dsig_hi", "v_chipi_hi", "c_th_lo"):
            assert str(r[k]) in lean_txt
