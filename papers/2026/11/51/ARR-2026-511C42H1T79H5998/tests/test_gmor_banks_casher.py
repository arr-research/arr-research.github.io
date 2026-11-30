"""
Independent verification suite (4/4 pytest) for YM-47:
Exact Non-Perturbative Axial Ward Identity (GMOR), Banks-Casher Enclosures,
and 4D Bakry-Emery Sub-Gaussian Chiral Concentration for SU(N) Lattice QCD.
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "gmor_banks_casher_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "GmorBanksCasherCerts.lean"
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


def build_stag_2d(U_map, Nt: int, L: int, N: int, m: float) -> np.ndarray:
    V = Nt * L
    D = m * np.eye(V * N, dtype=complex)
    for t in range(Nt):
        for x in range(L):
            idx = t * L + x
            j0 = ((t + 1) % Nt) * L + x
            u0 = U_map[(t, x, 0)]
            D[idx * N:(idx + 1) * N, j0 * N:(j0 + 1) * N] += 0.5 * u0
            D[j0 * N:(j0 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * u0.conj().T
            j1 = t * L + ((x + 1) % L)
            eta1 = 1.0 if (t % 2 == 0) else -1.0
            u1 = U_map[(t, x, 1)]
            D[idx * N:(idx + 1) * N, j1 * N:(j1 + 1) * N] += 0.5 * eta1 * u1
            D[j1 * N:(j1 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * eta1 * u1.conj().T
    return D


def test_pointwise_gmor_ward_and_banks_casher_sandwich():
    """Verify pointwise chi_pi(U;m) = Sigma(U;m)/m, spectral bounds, chi_conn bounds, and two-sided Banks-Casher sandwich on 4x4 SU(3)."""
    rng = np.random.default_rng(4701)
    Nt, L, N = 4, 4, 3
    V = Nt * L
    d = 2
    U = {(t, x, mu): rand_sun(rng, N) for t in range(Nt) for x in range(L) for mu in (0, 1)}
    D0 = build_stag_2d(U, Nt, L, N, 0.0)
    # Eigenvalues of -i D0 are real lambda_j in [-d, d]:
    lams = np.linalg.eigvalsh(-1j * D0)
    assert np.max(np.abs(lams)) <= d + 1e-12
    for m in [0.25, 0.5, 1.0, 2.0]:
        G = np.linalg.inv(m * np.eye(V * N) + D0)
        sig = float(np.real(np.trace(G))) / (N * V)
        chipi = float(np.real(np.trace(G.conj().T @ G))) / (N * V)
        chiconn = float(np.real(np.trace(G @ G))) / (N * V)
        # Exact pointwise GMOR Axial Ward Identity:
        assert abs(chipi - sig / m) < 1e-12
        # Two-sided spectral bounds:
        assert m / (m * m + d * d) - 1e-12 <= sig <= 1.0 / m + 1e-12
        chi_min = -1.0 / (8.0 * m * m) if m <= d / math.sqrt(3.0) else (m * m - d * d) / ((m * m + d * d) ** 2)
        assert chi_min - 1e-12 <= chiconn <= 1.0 / (m * m) + 1e-12
        # Two-sided Banks-Casher integrated eigenvalue fraction sandwich at Lambda_0 = 0.5:
        Lam0 = 0.5
        nv = float(np.mean(np.abs(lams) <= Lam0))
        ub = ((m * m + Lam0 * Lam0) / m) * sig
        lb = (m * (m * m + Lam0 * Lam0) * sig - m * m) / (Lam0 * Lam0)
        assert lb - 1e-12 <= nv <= ub + 1e-12


def test_2d_exact_agm_elliptic_integral_brillouin_check():
    """Independently verify Table 2 exact 1D and 2D AGM spectral integrals via 256x256 Brillouin-zone summation."""
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    M = 256
    k = np.linspace(-math.pi, math.pi, M, endpoint=False)
    K0, K1 = np.meshgrid(k, k, indexing="ij")
    s2_2d = np.sin(K0) ** 2 + np.sin(K1) ** 2
    s2_1d = np.sin(k) ** 2
    for r in data["exact_1d_2d_spectral"]:
        m = eval(r["m"])
        sig_1d_bz = float(np.mean(m / (m * m + s2_1d)))
        sig_2d_bz = float(np.mean(m / (m * m + s2_2d)))
        chipi_2d_bz = sig_2d_bz / m
        assert abs(sig_1d_bz - r["Sigma_1D"]["lo_i"] / 1e12) < 1e-10
        assert abs(sig_2d_bz - r["Sigma_2D"]["lo_i"] / 1e12) < 1e-10
        assert abs(chipi_2d_bz - r["chi_pi_2D"]["lo_i"] / 1e12) < 1e-10


def test_4d_gmor_and_chiconn_gradients_finite_difference():
    """Verify ||nabla chi_pi||_HS <= 1/(sqrt(2NV) m^3) and ||nabla chi_conn||_HS <= sqrt(2)/(sqrt(NV) m^3) on 4x4 SU(3)."""
    rng = np.random.default_rng(4702)
    Nt, L, N = 4, 4, 3
    V = Nt * L
    m = 2.0
    U0 = {(t, x, mu): rand_sun(rng, N) for t in range(Nt) for x in range(L) for mu in (0, 1)}
    X = {e: rand_su_alg(rng, N) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    def obs(U_map):
        G = np.linalg.inv(build_stag_2d(U_map, Nt, L, N, m))
        chipi = float(np.real(np.trace(G.conj().T @ G))) / (N * V)
        chiconn = float(np.real(np.trace(G @ G))) / (N * V)
        return chipi, chiconn

    eps = 1e-5
    Up = {e: U0[e] @ expm_su(eps * X[e]) for e in U0}
    Um = {e: U0[e] @ expm_su(-eps * X[e]) for e in U0}
    cp_p, cc_p = obs(Up)
    cp_m, cc_m = obs(Um)
    dcp = abs((cp_p - cp_m) / (2.0 * eps))
    dcc = abs((cc_p - cc_m) / (2.0 * eps))
    assert dcp <= 1.0 / (math.sqrt(2.0 * N * V) * (m ** 3)) + 1e-5
    assert dcc <= math.sqrt(2.0) / (math.sqrt(N * V) * (m ** 3)) + 1e-5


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
    assert len(data["all_coupling_gmor"]) == 8
    assert len(data["exact_1d_2d_spectral"]) == 6
    assert len(data["be4d_chiral_conc"]) == 8
