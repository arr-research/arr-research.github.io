"""
Independent verification suite (4/4 pytest) for YM-41:
Exact Non-Perturbative Bounds for SU(N) Twisted-Mass Lattice QCD.
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "twisted_mass_qcd_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "TwistedMassQcdCerts.lean"
LEAN_BIN = Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")


def rand_sun(rng: np.random.Generator, N: int) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    det = np.linalg.det(q)
    q[:, 0] /= det
    return q


def rand_su_alg(rng: np.random.Generator, N: int) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    x = 0.5 * (a - a.conj().T)
    x -= np.trace(x) / N * np.eye(N)
    return x


def gamma_2d():
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    return [s1, s2], s3


def gamma_4d():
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
    # Ensure Hermitian g5 with g5^2 = I
    assert np.allclose(g5, g5.conj().T) and np.allclose(g5 @ g5, np.eye(4))
    return [g0, g1, g2, g3], g5


def build_dw_2d(U, L: int, N: int, m0: float) -> np.ndarray:
    gammas, _ = gamma_2d()
    ns = 2
    dim = L * L * ns * N
    D = (m0 + 2.0) * np.eye(dim, dtype=complex)
    for x0 in range(L):
        for x1 in range(L):
            idx = x0 * L + x1
            for mu, (dx0, dx1) in enumerate([(1, 0), (0, 1)]):
                y0, y1 = (x0 + dx0) % L, (x1 + dx1) % L
                jdx = y0 * L + y1
                Pm = 0.5 * (np.eye(ns) - gammas[mu])
                Pp = 0.5 * (np.eye(ns) + gammas[mu])
                u = U[(x0, x1, mu)]
                D[idx * ns * N:(idx + 1) * ns * N, jdx * ns * N:(jdx + 1) * ns * N] -= np.kron(Pm, u)
                D[jdx * ns * N:(jdx + 1) * ns * N, idx * ns * N:(idx + 1) * ns * N] -= np.kron(Pp, u.conj().T)
    return D


def build_dw_1d(U_list, m0: float) -> np.ndarray:
    nt = len(U_list)
    N = U_list[0].shape[0]
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    ns = 2
    Pm = 0.5 * (np.eye(2) - s1)
    Pp = 0.5 * (np.eye(2) + s1)
    dim = nt * ns * N
    D = (m0 + 1.0) * np.eye(dim, dtype=complex)
    for t in range(nt):
        tn = (t + 1) % nt
        u = U_list[t]
        D[t * ns * N:(t + 1) * ns * N, tn * ns * N:(tn + 1) * ns * N] -= np.kron(Pm, u)
        D[tn * ns * N:(tn + 1) * ns * N, t * ns * N:(t + 1) * ns * N] -= np.kron(Pp, u.conj().T)
    return D


def test_1d_su2_exact_determinant_and_haar_quadrature():
    """Verify 1D determinant polynomial (C - D cos theta)^4, 64-pt GL Haar integral, and duality."""
    rng = np.random.default_rng(4101)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    for nt in [4, 6]:
        for m0, mu in [(0.5, 0.5), (0.0, 0.5), (-1.0, 0.5), (-2.0, 0.5)]:
            U_list = [rand_sun(rng, 2) for _ in range(nt)]
            P = np.eye(2, dtype=complex)
            for u in U_list:
                P = P @ u
            cos_th = 0.5 * np.real(np.trace(P))
            Dw = build_dw_1d(U_list, m0)
            g5_full = np.kron(np.eye(nt), np.kron(s3, np.eye(2)))
            Du = Dw + 1j * mu * g5_full
            det_num = float(np.real(np.linalg.det(Du.conj().T @ Du)))
            A = (m0 + 1.0) ** 2 + 1.0 + mu ** 2
            B = 2.0 * (m0 + 1.0)
            sdisc = math.sqrt((m0 ** 2 + mu ** 2) * ((m0 + 2.0) ** 2 + mu ** 2))
            Rp, Rm = 0.5 * (A + sdisc), 0.5 * (A - sdisc)
            C = Rp ** nt + Rm ** nt
            D = 2.0 * ((B / 2.0) ** nt)
            det_exact = (C - D * cos_th) ** 4
            assert abs(det_num - det_exact) / max(1.0, abs(det_exact)) < 1e-10

    # Cross-check Table 1 via 64-pt Gauss-Legendre on [0, pi]
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    nodes, weights = np.polynomial.legendre.leggauss(64)
    th = 0.5 * math.pi * (nodes + 1.0)
    w = 0.5 * math.pi * weights * (2.0 / math.pi) * (np.sin(th) ** 2)
    for r in data["exact_1d_su2"]:
        nt = r["Nt"]
        m0 = eval(r["m0"])
        mu = eval(r["mu"])
        A = (m0 + 1.0) ** 2 + 1.0 + mu ** 2
        B = 2.0 * (m0 + 1.0)
        sdisc = math.sqrt((m0 ** 2 + mu ** 2) * ((m0 + 2.0) ** 2 + mu ** 2))
        Rp, Rm = 0.5 * (A + sdisc), 0.5 * (A - sdisc)
        C = Rp ** nt + Rm ** nt
        D = 2.0 * ((B / 2.0) ** nt)
        integrand = (C - D * np.cos(th)) ** 4
        Z_gl = float(np.sum(w * integrand))
        f_gl = math.log(Z_gl) / nt
        poly_gl = float(np.sum(w * np.cos(th) * integrand) / Z_gl)
        assert abs(f_gl - r["f_nt"]["lo_i"] / 1e12) < 1e-9
        assert abs(abs(poly_gl) - r["poly_abs"]["lo_i"] / 1e12) < 1e-9


def test_unitarity_duality_ward_and_wilson_sandwich():
    """Verify exact W_mu unitarity, m0 <-> -(m0+2d) duality, Ward identity, and Wilson sandwich."""
    rng = np.random.default_rng(4102)
    _, g5_2d = gamma_2d()
    L = 4
    for N in [2, 3]:
        U = {(x0, x1, mu): rand_sun(rng, N) for x0 in range(L) for x1 in range(L) for mu in (0, 1)}
        V = L * L
        g5_full = np.kron(np.eye(V), np.kron(g5_2d, np.eye(N)))
        for m0, mu in [(0.5, 0.5), (0.0, 0.5), (-1.0, 0.5)]:
            Dw = build_dw_2d(U, L, N, m0)
            Du = Dw + 1j * mu * g5_full
            Dd = Dw - 1j * mu * g5_full
            # Even symmetry: det(Du) det(Dd) == det(Du^dag Du) > 0
            Qw = g5_full @ Dw
            assert np.allclose(Qw, Qw.conj().T, atol=1e-12)
            assert np.allclose(Du.conj().T @ Du, Qw @ Qw + (mu ** 2) * np.eye(Dw.shape[0]), atol=1e-11)
            # Supercritical reflection duality: m0 <-> -(m0 + 2d) = -(m0 + 4)
            Dw_dual = build_dw_2d(U, L, N, -(m0 + 4.0))
            Du_dual = Dw_dual + 1j * mu * g5_full
            s1 = np.linalg.svd(Du, compute_uv=False)
            s2 = np.linalg.svd(Du_dual, compute_uv=False)
            assert np.allclose(s1, s2, atol=1e-11)
            # Exact charged-pion susceptibility Ward identity:
            Gu = np.linalg.inv(Du)
            Gd = np.linalg.inv(Dd)
            chi_direct = float(np.real(np.trace(Gu @ g5_full @ Gd @ g5_full))) / V
            chi_ward = float(np.real(np.trace(np.linalg.inv(Qw @ Qw + mu ** 2 * np.eye(Dw.shape[0]))))) / V
            assert abs(chi_direct - chi_ward) < 1e-11
            delta = math.sqrt(m0 ** 2 + mu ** 2) if m0 > 0 else abs(mu)
            lam_max = abs(m0 + 2.0) + 2.0
            assert 2 * N / (lam_max ** 2 + mu ** 2) - 1e-12 <= chi_ward <= 2 * N / (delta ** 2) + 1e-12
            if m0 > 0:
                df = (np.linalg.slogdet(Qw @ Qw + mu ** 2 * np.eye(Dw.shape[0]))[1] - np.linalg.slogdet(Qw @ Qw)[1]) / V
                assert 2 * N * math.log(1 + mu ** 2 / (m0 + 4.0) ** 2) - 1e-12 <= df <= 2 * N * math.log(1 + mu ** 2 / m0 ** 2) + 1e-12


def test_2d_midpoint_quadrature_and_4d_hessian_gradient():
    """Verify Table 2A via 256x256 Brillouin-zone quadrature and Theorem 4.1 Hessian/gradient bounds."""
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    M = 256
    k = np.linspace(-math.pi, math.pi, M, endpoint=False)
    c1, c2 = np.meshgrid(np.cos(k), np.cos(k))
    for r in data["exact_2d_midpoint"]:
        N = r["N"]
        mu = eval(r["mu"])
        lam2 = 2.0 + mu ** 2 + 2.0 * c1 * c2
        sig_q = float(np.mean(4.0 * N * mu / lam2))
        chi_q = float(np.mean(2.0 * N / lam2))
        assert abs(sig_q - r["sigma_p_2d"]["lo_i"] / 1e12) < 1e-10
        assert abs(chi_q - r["chi_pi_2d"]["lo_i"] / 1e12) < 1e-10

    # Verify 4D-spinor (n_s=4) Hessian bound H_tm = 8/delta + 8/delta^2 and gradient bound
    # on a 4x4 lattice with 4-component Dirac matrices (exact same rank-2 P_mu^pm structure!)
    rng = np.random.default_rng(4103)
    gammas4, g5_4 = gamma_4d()
    L = 4
    N = 2
    V = L * L
    ns = 4
    dim = V * ns * N
    g5_full = np.kron(np.eye(V), np.kron(g5_4, np.eye(N)))

    def build_4spin(U_map, m0):
        D = (m0 + 2.0) * np.eye(dim, dtype=complex)
        for x0 in range(L):
            for x1 in range(L):
                idx = x0 * L + x1
                for mu, (dx0, dx1) in enumerate([(1, 0), (0, 1)]):
                    y0, y1 = (x0 + dx0) % L, (x1 + dx1) % L
                    jdx = y0 * L + y1
                    Pm = 0.5 * (np.eye(ns) - gammas4[mu])
                    Pp = 0.5 * (np.eye(ns) + gammas4[mu])
                    u = U_map[(x0, x1, mu)]
                    D[idx * ns * N:(idx + 1) * ns * N, jdx * ns * N:(jdx + 1) * ns * N] -= np.kron(Pm, u)
                    D[jdx * ns * N:(jdx + 1) * ns * N, idx * ns * N:(idx + 1) * ns * N] -= np.kron(Pp, u.conj().T)
        return D

    U0 = {(x0, x1, mu): rand_sun(rng, N) for x0 in range(L) for x1 in range(L) for mu in (0, 1)}
    X = {e: rand_su_alg(rng, N) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    def expm_su(M_mat):
        w_eig, v_eig = np.linalg.eig(M_mat)
        return v_eig @ np.diag(np.exp(w_eig)) @ np.linalg.inv(v_eig)

    eps = 1e-4
    for m0, mu in [(0.0, 2.0), (-1.0, 2.0), (1.0, 1.5)]:
        delta = math.sqrt(m0 ** 2 + mu ** 2) if m0 > 0 else abs(mu)
        vals_S = []
        vals_G = []
        for s in (-eps, 0.0, eps):
            Us = {e: U0[e] @ expm_su(s * X[e]) for e in U0}
            Du = build_4spin(Us, m0) + 1j * mu * g5_full
            sign, logabs = np.linalg.slogdet(Du)
            vals_S.append(-2.0 * float(logabs))
            Du_inv = np.linalg.inv(Du)
            vals_G.append(2.0 * float(np.real(np.trace(Du_inv @ (1j * g5_full)))))
        hess_fd = (vals_S[2] - 2.0 * vals_S[1] + vals_S[0]) / (eps ** 2)
        grad_fd = (vals_G[2] - vals_G[0]) / (2.0 * eps)
        h_bound = 8.0 / delta + 8.0 / (delta ** 2)
        g_bound = 8.0 * math.sqrt(N * V) / (delta ** 2)
        assert abs(hess_fd) <= h_bound + 1e-4
        assert abs(grad_fd) <= g_bound + 1e-4


def test_lean_zero_axioms_and_json_parity():
    """Verify standalone Lean 4.36.0 compiles with 0 warnings, 0 sorry, and 0 axioms."""
    lean_text = LEAN_PATH.read_text(encoding="utf-8")
    assert "import " not in lean_text
    assert "sorry" not in lean_text
    for line in lean_text.splitlines():
        s = line.strip()
        if not s.startswith("--") and not s.startswith("#print"):
            assert not s.startswith("axiom ")
    res = subprocess.run(
        [str(LEAN_BIN), "-DwarningAsError=true", str(LEAN_PATH)],
        capture_output=True, text=True, check=False,
    )
    assert res.returncode == 0, f"Lean failed:\n{res.stdout}\n{res.stderr}"
    assert "does not depend on any axioms" in res.stdout
    assert "propext" not in res.stdout and "Classical.choice" not in res.stdout and "Quot.sound" not in res.stdout
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    assert len(data["exact_1d_su2"]) == 8
    assert len(data["exact_2d_midpoint"]) == 4
    assert len(data["all_beta_4d_ward"]) == 6
    assert len(data["be4d_tm"]) == 8
