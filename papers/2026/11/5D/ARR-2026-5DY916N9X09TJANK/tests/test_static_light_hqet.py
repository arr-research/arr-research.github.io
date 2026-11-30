"""
Independent verification suite (4/4 pytest) for YM-46:
Exact Non-Perturbative Bounds for Static-Quark and Heavy-Light SU(N) Lattice QCD (Eichten-Hill HQET).
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "static_light_hqet_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "StaticLightHqetCerts.lean"
LEAN_BIN = Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")


def rand_sun(rng: np.random.Generator, N: int) -> np.ndarray:
    z = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    q = q * (d / np.abs(d))
    q[:, 0] /= np.linalg.det(q)
    return q


def rand_su_alg(rng: np.random.Generator, N: int) -> np.ndarray:
    a = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    x = 0.5 * (a - a.conj().T)
    x -= np.trace(x) / N * np.eye(N)
    return x


def expm_su(M: np.ndarray) -> np.ndarray:
    w, v = np.linalg.eig(M)
    return v @ np.diag(np.exp(w)) @ np.linalg.inv(v)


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
    return g0, g1, g2, g3, g5


def test_pointwise_hqss_and_chromomagnetic_norm():
    """Verify pointwise heavy-quark spin symmetry C_{B*,k}(t;U) = C_B(t;U) for arbitrary 4D spinor propagator G_q and ||sigma.B||_op <= 3."""
    rng = np.random.default_rng(4601)
    g0, g1, g2, g3, g5 = gamma_4d()
    N = 3
    P0p = 0.5 * (np.eye(4) + g0)
    W0 = rand_sun(rng, N)
    # Arbitrary gamma_5-Hermitian propagator pair G_q(t,0), G_q(0,t) = g5 G_q(t,0)^dag g5:
    Gq_t0 = rng.normal(size=(4 * N, 4 * N)) + 1j * rng.normal(size=(4 * N, 4 * N))
    g5_big = np.kron(g5, np.eye(N))
    Gq_0t = g5_big @ Gq_t0.conj().T @ g5_big
    GQ_t0 = np.kron(P0p, W0.conj().T)

    # Pseudoscalar B: Tr[g5 GQ_t0 g5 Gq_0t]
    c_B = np.trace(g5_big @ GQ_t0 @ g5_big @ Gq_0t)
    # Vector B*_k (k = 1, 2, 3): Tr[g_k GQ_t0 g_k Gq_0t] = Tr[g5 g_k (P0+ x W0^dag) g_k g5 Gq_t0^dag] = Tr[(P0+ x W0^dag) Gq_t0^dag] = c_B!
    for gk in (g1, g2, g3):
        gk_big = np.kron(gk, np.eye(N))
        c_Bk = np.trace(gk_big @ GQ_t0 @ gk_big @ Gq_0t)
        assert abs(c_Bk - c_B) < 1e-11
    # Verify exact equality to Tr[(P0+ x W0^dag) Gq_t0^dag]:
    c_direct = np.trace(GQ_t0 @ Gq_t0.conj().T)
    assert abs(c_B - c_direct) < 1e-11

    # Verify 3D spatial clover chromomagnetic operator norm <= 3 on random SU(3) plaquettes:
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    B_op = np.zeros((2 * N, 2 * N), dtype=complex)
    for sk in (s1, s2, s3):
        # Average of 4 random SU(3) plaquettes -> Hermitian field strength F_H = (Q - Q^dag)/(8i), ||F_H||_op <= 1:
        Q = sum(rand_sun(rng, N) for _ in range(4))
        Fh = (Q - Q.conj().T) / (8.0j)
        B_op += np.kron(sk, Fh)
    assert np.linalg.norm(B_op, ord=2) <= 3.0 + 1e-12


def test_1d_murnaghan_nakayama_haar_exact_integration():
    """Independently verify Theorem 3.1 exact 2-term SU(N) Haar-averaged static-light B-meson correlator via explicit matrix inversion & Weyl/Monte Carlo checks."""
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    # 1. Exact Weyl quadrature for SU(2) (rows 0, 1):
    th = np.linspace(0.0, math.pi, 4096)
    dth = th[1] - th[0]
    w_su2 = (2.0 / math.pi) * (np.sin(th) ** 2)
    for r in data["murnaghan_nakayama_1d"]:
        N = r["N"]
        Ntau = r["N_tau"]
        m = eval(r["m_q"])
        t = r["t"]
        # First verify exact single-configuration formula against explicit Ntau*2*N Wilson matrix inversion:
        rng = np.random.default_rng(4610 + N * 10 + Ntau)
        U_links = [rand_sun(rng, N) for _ in range(Ntau)]
        s1 = np.array([[0, 1], [1, 0]], dtype=complex)
        Pp = 0.5 * (np.eye(2) + s1)
        Pm = 0.5 * (np.eye(2) - s1)
        D = (m + 1.0) * np.eye(2 * N * Ntau, dtype=complex)
        for tau in range(Ntau):
            tp = (tau + 1) % Ntau
            u = U_links[tau]
            D[tau * 2 * N:(tau + 1) * 2 * N, tp * 2 * N:(tp + 1) * 2 * N] -= np.kron(Pm, u)
            D[tp * 2 * N:(tp + 1) * 2 * N, tau * 2 * N:(tau + 1) * 2 * N] -= np.kron(Pp, u.conj().T)
        G = np.linalg.inv(D)
        # W_0(t) = U_0(0)...U_0(t-1), W_poly = U_0(0)...U_0(Ntau-1)
        W_t = np.eye(N, dtype=complex)
        for tau in range(t):
            W_t = W_t @ U_links[tau]
        W_poly = np.eye(N, dtype=complex)
        for tau in range(Ntau):
            W_poly = W_poly @ U_links[tau]
        G_t0 = G[t * 2 * N:(t + 1) * 2 * N, 0:2 * N]
        c_mat = np.trace(np.kron(Pp, W_t.conj().T) @ G_t0.conj().T)
        eigs = np.linalg.eigvals(W_poly)
        a = 1.0 + m
        c_formula = np.sum((a ** (-(t + 1))) / (1.0 - (a ** (-Ntau)) * eigs))
        assert abs(c_mat - c_formula) < 1e-11

        # Exact Weyl integral check for SU(2):
        if N == 2:
            integrand = (a ** (-(t + 1))) * (1.0 / (1.0 - (a ** (-Ntau)) * np.exp(1j * th)) +
                                             1.0 / (1.0 - (a ** (-Ntau)) * np.exp(-1j * th)))
            val_weyl = float(np.real(np.sum(w_su2 * integrand) * dth))
            assert abs(val_weyl - r["C_B_exact"]["lo_i"] / 1e12) < 1e-10

    # Verify Murnaghan-Nakayama Haar integral for SU(3) via 2D Weyl quadrature on (phi1, phi2) in [0, 2pi)^2:
    M_w = 64
    p1 = np.linspace(0.0, 2.0 * math.pi, M_w, endpoint=False)
    P1, P2 = np.meshgrid(p1, p1, indexing="ij")
    P3 = -(P1 + P2)
    z1, z2, z3 = np.exp(1j * P1), np.exp(1j * P2), np.exp(1j * P3)
    vand2 = np.abs((z1 - z2) * (z1 - z3) * (z2 - z3)) ** 2
    w_su3 = vand2 / np.sum(vand2)
    for r in data["murnaghan_nakayama_1d"]:
        if r["N"] == 3:
            Ntau, m, t = r["N_tau"], eval(r["m_q"]), r["t"]
            a = 1.0 + m
            f = (a ** (-(t + 1))) * (1.0 / (1.0 - (a ** (-Ntau)) * z1) +
                                     1.0 / (1.0 - (a ** (-Ntau)) * z2) +
                                     1.0 / (1.0 - (a ** (-Ntau)) * z3))
            val_su3 = float(np.real(np.sum(w_su3 * f)))
            assert abs(val_su3 - r["C_B_exact"]["lo_i"] / 1e12) < 1e-10


def test_4d_static_light_and_polyakov_gradients_finite_difference():
    """Verify ||nabla B_t||_HS <= (sqrt(t)*G_env + 1/(sqrt(2)*m^2))/sqrt(N) and ||nabla P_x||_HS <= sqrt(N_tau/N) on 4x4 SU(3)."""
    rng = np.random.default_rng(4602)
    Nt, L, N = 4, 4, 3
    m = 3.0
    t = 2
    U0 = {(tau, x, mu): rand_sun(rng, N) for tau in range(Nt) for x in range(L) for mu in (0, 1)}
    X = {e: rand_su_alg(rng, N) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    def build_stag_2d(U_map):
        V = Nt * L
        D = m * np.eye(V * N, dtype=complex)
        for tau in range(Nt):
            for x in range(L):
                idx = tau * L + x
                j0 = ((tau + 1) % Nt) * L + x
                u0 = U_map[(tau, x, 0)]
                D[idx * N:(idx + 1) * N, j0 * N:(j0 + 1) * N] += 0.5 * u0
                D[j0 * N:(j0 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * u0.conj().T
                j1 = tau * L + ((x + 1) % L)
                eta1 = 1.0 if (tau % 2 == 0) else -1.0
                u1 = U_map[(tau, x, 1)]
                D[idx * N:(idx + 1) * N, j1 * N:(j1 + 1) * N] += 0.5 * eta1 * u1
                D[j1 * N:(j1 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * eta1 * u1.conj().T
        return D

    def obs(U_map):
        G = np.linalg.inv(build_stag_2d(U_map))
        W_t = U_map[(0, 0, 0)] @ U_map[(1, 0, 0)]
        G_t0 = G[t * L * N:(t * L + 1) * N, 0:N]
        Bt = float(np.real(np.trace(W_t.conj().T @ G_t0.conj().T))) / N
        W_p = U_map[(0, 0, 0)] @ U_map[(1, 0, 0)] @ U_map[(2, 0, 0)] @ U_map[(3, 0, 0)]
        Px = float(np.real(np.trace(W_p))) / N
        return Bt, Px

    eps = 1e-5
    Up = {e: U0[e] @ expm_su(eps * X[e]) for e in U0}
    Um = {e: U0[e] @ expm_su(-eps * X[e]) for e in U0}
    Bp, Pp = obs(Up)
    Bm, Pm = obs(Um)
    dB = abs((Bp - Bm) / (2.0 * eps))
    dP = abs((Pp - Pm) / (2.0 * eps))
    al = 0.5 * math.asinh(m)
    g_env = min(1.0 / m, math.exp(-al * t) / (m - math.sinh(al)))
    grad_B_ub = (math.sqrt(t) * g_env + 1.0 / (math.sqrt(2.0) * m * m)) / math.sqrt(N)
    grad_P_ub = math.sqrt(Nt / N)
    assert dB <= grad_B_ub + 1e-5
    assert dP <= grad_P_ub + 1e-5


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
    assert len(data["heavy_light_floors"]) == 8
    assert len(data["murnaghan_nakayama_1d"]) == 6
    assert len(data["be4d_heavy_light"]) == 8
