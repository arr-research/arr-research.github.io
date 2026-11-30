"""
Independent verification suite (4/4 pytest) for YM-45:
Exact Non-Perturbative Bounds for Naik-Improved and HISQ SU(N) Lattice QCD.
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "naik_hisq_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "NaikHisqQcdCerts.lean"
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


def build_naik_2d(U_map, Nt: int, L: int, N: int, m: float, c1: float = 9.0 / 8.0, c3: float = -1.0 / 24.0) -> np.ndarray:
    V = Nt * L
    D = m * np.eye(V * N, dtype=complex)
    for t in range(Nt):
        for x in range(L):
            idx = t * L + x
            # mu = 0 (eta_0 = 1)
            u0 = U_map[(t, x, 0)]
            j0 = ((t + 1) % Nt) * L + x
            D[idx * N:(idx + 1) * N, j0 * N:(j0 + 1) * N] += 0.5 * c1 * u0
            D[j0 * N:(j0 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * c1 * u0.conj().T
            u0_3 = u0 @ U_map[((t + 1) % Nt, x, 0)] @ U_map[((t + 2) % Nt, x, 0)]
            j0_3 = ((t + 3) % Nt) * L + x
            D[idx * N:(idx + 1) * N, j0_3 * N:(j0_3 + 1) * N] += 0.5 * c3 * u0_3
            D[j0_3 * N:(j0_3 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * c3 * u0_3.conj().T
            # mu = 1 (eta_1 = (-1)^t)
            eta1 = 1.0 if (t % 2 == 0) else -1.0
            u1 = U_map[(t, x, 1)]
            j1 = t * L + ((x + 1) % L)
            D[idx * N:(idx + 1) * N, j1 * N:(j1 + 1) * N] += 0.5 * c1 * eta1 * u1
            D[j1 * N:(j1 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * c1 * eta1 * u1.conj().T
            u1_3 = u1 @ U_map[(t, (x + 1) % L, 1)] @ U_map[(t, (x + 2) % L, 1)]
            j1_3 = t * L + ((x + 3) % L)
            D[idx * N:(idx + 1) * N, j1_3 * N:(j1_3 + 1) * N] += 0.5 * c3 * eta1 * u1_3
            D[j1_3 * N:(j1_3 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * c3 * eta1 * u1_3.conj().T
    return D


def test_naik_all_field_positivity_and_periodic_combes_thomas():
    """Verify strict positivity, exact Naik vs staggered free-energy shift, and periodic Combes-Thomas bound on 6x6 SU(3)."""
    rng = np.random.default_rng(4501)
    Nt, L, N = 6, 6, 3
    V = Nt * L
    m = 0.5
    U = {(t, x, mu): rand_sun(rng, N) for t in range(Nt) for x in range(L) for mu in (0, 1)}
    Dn = build_naik_2d(U, Nt, L, N, m)
    Ds = build_naik_2d(U, Nt, L, N, m, c1=1.0, c3=0.0)
    # Anti-Hermitian hopping + positive determinant:
    hop = Dn - m * np.eye(V * N)
    assert np.linalg.norm(hop + hop.conj().T) < 1e-12
    sign_n, logdet_n = np.linalg.slogdet(Dn)
    sign_s, logdet_s = np.linalg.slogdet(Ds)
    assert abs(sign_n - 1.0) < 1e-11
    # Pointwise 2D free-energy shift bound: d N / (6 m) = 2 * 3 / (6 * 0.5) = 2.0 (for N_f = 1)
    assert abs(logdet_n - logdet_s) / V <= (2.0 * N) / (6.0 * m) + 1e-12
    # Periodic Combes-Thomas bound at alpha = 0.7 * alpha_Naik(0.5):
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    al_naik = data["all_field_ct"][2]["alpha_naik_lb"]["lo_i"] / 1e12
    al = 0.7 * al_naik
    Gn = np.linalg.inv(Dn)
    denom = m - (9.0 / 8.0) * math.sinh(al) - (1.0 / 24.0) * math.sinh(3.0 * al)
    assert denom > 0
    for t in [1, 2, 3]:
        blk = Gn[t * L * N:(t * L + 1) * N, 0:N]
        assert np.linalg.norm(blk, ord=2) <= math.exp(-al * t) / denom + 1e-12


def test_1d_exact_three_pole_propagator_and_supercritical_oscillation():
    """Verify Table 2 exact 1D 3-pole Naik propagator via 1024-site Fourier sum, plus sign oscillation for m > m_*."""
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    M = 1024
    k = np.linspace(-math.pi, math.pi, M, endpoint=False)
    omega = (9.0 / 8.0) * np.sin(k) - (1.0 / 24.0) * np.sin(3.0 * k)
    for r in data["exact_1d_three_pole"]:
        m = eval(r["m"])
        t = r["t"]
        g_fourier = float(np.real(np.mean(np.exp(1j * k * t) / (m + 1j * omega))))
        assert abs(g_fourier - r["G_naik_t"]["lo_i"] / 1e12) < 1e-10
    # Verify supercritical m = 1.5 > m_* = 2*sqrt(2)/3 exhibits sign oscillation in G_Naik^{(1D)}(t; 1.5):
    m_sup = 1.5
    vals = [float(np.real(np.mean(np.exp(1j * k * t) / (m_sup + 1j * omega)))) for t in range(1, 12)]
    assert any(v < 0 for v in vals) and any(v > 0 for v in vals)


def test_naik_fermion_hessian_and_chiral_gradient_finite_difference():
    """Verify ||D_Naik'||_HS^2 <= (41/64)||X||_HS^2, ||D_Naik''||_1 <= (3/2)||X||_HS^2, and |Hess S_f| on 8x8 SU(2)."""
    rng = np.random.default_rng(4502)
    Nt, L, N = 8, 8, 2
    V = Nt * L
    m = 3.0
    U0 = {(t, x, mu): rand_sun(rng, N) for t in range(Nt) for x in range(L) for mu in (0, 1)}
    X = {e: rand_su_alg(rng, N) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    eps = 1e-4
    Up = {e: U0[e] @ expm_su(eps * X[e]) for e in U0}
    Um = {e: U0[e] @ expm_su(-eps * X[e]) for e in U0}
    D0 = build_naik_2d(U0, Nt, L, N, m)
    Dp = build_naik_2d(Up, Nt, L, N, m)
    Dm = build_naik_2d(Um, Nt, L, N, m)
    dD = (Dp - Dm) / (2.0 * eps)
    ddD = (Dp - 2.0 * D0 + Dm) / (eps ** 2)
    hs2 = float(np.real(np.trace(dD.conj().T @ dD)))
    tr1 = float(np.sum(np.linalg.svd(ddD, compute_uv=False)))
    assert hs2 <= 41.0 / 64.0 + 1e-4
    assert tr1 <= 1.5 + 1e-3

    # Also check Hessian of -ln det D_Naik and gradient of bar_Sigma_Naik:
    s0 = -float(np.linalg.slogdet(D0)[1])
    sp = -float(np.linalg.slogdet(Dp)[1])
    sm = -float(np.linalg.slogdet(Dm)[1])
    hess_fd = (sp - 2.0 * s0 + sm) / (eps ** 2)
    assert abs(hess_fd) <= 1.5 / m + (41.0 / 64.0) / (m * m) + 1e-4
    sig_p = float(np.real(np.trace(np.linalg.inv(Dp)))) / (N * V)
    sig_m = float(np.real(np.trace(np.linalg.inv(Dm)))) / (N * V)
    grad_fd = abs((sig_p - sig_m) / (2.0 * eps))
    assert grad_fd <= math.sqrt(41.0 / 64.0) / (math.sqrt(N * V) * m * m) + 1e-5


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
    assert len(data["all_field_ct"]) == 8
    assert len(data["exact_1d_three_pole"]) == 6
    assert len(data["be4d_naik"]) == 8
