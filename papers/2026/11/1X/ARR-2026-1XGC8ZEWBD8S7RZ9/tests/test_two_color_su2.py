"""
Independent verification suite (4/4 pytest) for YM-48:
Exact Non-Perturbative Bounds for Two-Color SU(2) Lattice QCD at Finite Baryon Chemical Potential.
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "two_color_su2_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "TwoColorSu2DensityCerts.lean"
LEAN_BIN = Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")


def rand_su2(rng: np.random.Generator) -> np.ndarray:
    v = rng.normal(size=4)
    v /= np.linalg.norm(v)
    a, b, c, d = v
    return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]], dtype=complex)


def rand_su2_alg(rng: np.random.Generator) -> np.ndarray:
    x = rng.normal(size=3)
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    return 1j * (x[0] * s1 + x[1] * s2 + x[2] * s3)


def expm_su2(M: np.ndarray) -> np.ndarray:
    w, v = np.linalg.eig(M)
    return v @ np.diag(np.exp(w)) @ np.linalg.inv(v)


def build_su2_stag_2d(U_map, Nt: int, L: int, m: float, mu: float) -> np.ndarray:
    V = Nt * L
    N = 2
    D = m * np.eye(V * N, dtype=complex)
    ep, em = math.exp(mu), math.exp(-mu)
    for t in range(Nt):
        for x in range(L):
            idx = t * L + x
            j0 = ((t + 1) % Nt) * L + x
            u0 = U_map[(t, x, 0)]
            D[idx * N:(idx + 1) * N, j0 * N:(j0 + 1) * N] += 0.5 * ep * u0
            D[j0 * N:(j0 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * em * u0.conj().T
            j1 = t * L + ((x + 1) % L)
            eta1 = 1.0 if (t % 2 == 0) else -1.0
            u1 = U_map[(t, x, 1)]
            D[idx * N:(idx + 1) * N, j1 * N:(j1 + 1) * N] += 0.5 * eta1 * u1
            D[j1 * N:(j1 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * eta1 * u1.conj().T
    return D


def test_pseudoreal_kramers_positivity_and_diquark_ward():
    """Verify tau_2 D^* tau_2 = D, real det D >= 0 across sub- and supercritical mu, pressure shift, and Gor'kov-Nambu diquark Ward identity."""
    rng = np.random.default_rng(4801)
    Nt, L = 4, 4
    V = Nt * L
    U = {(t, x, mu_dir): rand_su2(rng) for t in range(Nt) for x in range(L) for mu_dir in (0, 1)}
    tau2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    T2 = np.kron(np.eye(V), tau2)
    m = 1.0
    # Test both subcritical mu = 0.5 and supercritical mu = 1.5 > arsinh(1):
    for mu in [0.5, 1.5]:
        D = build_su2_stag_2d(U, Nt, L, m, mu)
        assert np.linalg.norm(T2 @ D.conj() @ T2 - D) < 1e-12
        sign, logabs = np.linalg.slogdet(D)
        assert abs(sign - 1.0) < 1e-10  # strictly real & positive even at supercritical mu = 1.5!
        # Gor'kov-Nambu diquark Ward identity for j = 0.4:
        j = 0.4
        M_gn = np.block([[D, j * np.eye(2 * V)], [-j * np.eye(2 * V), D.conj().T]])
        _, log_gn = np.linalg.slogdet(M_gn)
        _, log_pos = np.linalg.slogdet(D.conj().T @ D + (j ** 2) * np.eye(2 * V))
        assert abs(log_gn - log_pos) < 1e-10
        inv_pos = np.linalg.inv(D.conj().T @ D + (j ** 2) * np.eye(2 * V))
        chi_diq = float(np.real(np.trace(inv_pos))) / (2 * V)
        delta_diq = j * chi_diq
        assert 0 < delta_diq <= 1.0 / j + 1e-12
    # Verify subcritical pressure shift bound at mu = 0.5:
    D0 = build_su2_stag_2d(U, Nt, L, m, 0.0)
    Dmu = build_su2_stag_2d(U, Nt, L, m, 0.5)
    _, ld0 = np.linalg.slogdet(D0)
    _, ldmu = np.linalg.slogdet(Dmu)
    assert abs(ldmu - ld0) / V <= 2.0 * math.log(m / (m - math.sinh(0.5))) + 1e-12


def test_1d_exact_su2_partition_function_and_baryon_density():
    """Independently verify Theorem 3.1 exact 1D SU(2) determinant, Weyl integral, and Table 2 to 1e-10."""
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    th = np.linspace(0.0, math.pi, 4096)
    dth = th[1] - th[0]
    w_su2 = (2.0 / math.pi) * (np.sin(th) ** 2)
    for r in data["exact_1d_su2"]:
        Nt = r["N_tau"]
        m = eval(r["m"])
        mu = eval(r["mu"])
        # 1. Verify exact 1D determinant formula against explicit 2*Nt x 2*Nt matrix determinant at random SU(2) links:
        rng = np.random.default_rng(4810 + Nt)
        U_links = [rand_su2(rng) for _ in range(Nt)]
        D = m * np.eye(2 * Nt, dtype=complex)
        ep, em = math.exp(mu), math.exp(-mu)
        for tau in range(Nt):
            tp = (tau + 1) % Nt
            u = U_links[tau]
            D[2 * tau:2 * tau + 2, 2 * tp:2 * tp + 2] += 0.5 * ep * u
            D[2 * tp:2 * tp + 2, 2 * tau:2 * tau + 2] -= 0.5 * em * u.conj().T
        det_mat = float(np.real(np.linalg.det(D)))
        W = np.eye(2, dtype=complex)
        for u in U_links:
            W = W @ u
        cos_th = 0.5 * float(np.real(np.trace(W)))
        cm = math.cosh(Nt * math.asinh(m))
        det_formula = (2.0 ** (2 - 2 * Nt)) * ((cm - math.cosh(Nt * mu) * cos_th) ** 2 + (math.sinh(Nt * mu) ** 2) * (1.0 - cos_th ** 2))
        assert abs(det_mat - det_formula) / max(1.0, abs(det_formula)) < 1e-11
        # 2. Verify Weyl Haar integral matches Table 2 Z_1D and finite-difference d(ln Z)/d(mu) matches nB_1D:
        det_th = (2.0 ** (2 - 2 * Nt)) * ((cm - math.cosh(Nt * mu) * np.cos(th)) ** 2 + (math.sinh(Nt * mu) ** 2) * (np.sin(th) ** 2))
        z_weyl = float(np.sum(w_su2 * det_th) * dth)
        assert abs(z_weyl - r["Z_1D"]["lo_i"] / 1e12) / max(1.0, z_weyl) < 1e-9
        eps = 1e-6
        zp = (2.0 ** (2 - 2 * Nt)) * (cm ** 2 + math.sinh(Nt * (mu + eps)) ** 2 + 0.25)
        zm = (2.0 ** (2 - 2 * Nt)) * (cm ** 2 + math.sinh(Nt * (mu - eps)) ** 2 + 0.25)
        nb_fd = (math.log(zp) - math.log(zm)) / (2.0 * eps * Nt)
        assert abs(nb_fd - r["nB_1D"]["lo_i"] / 1e12) < 1e-9


def test_4d_su2_finite_mu_hessian_and_density_gradient_finite_difference():
    """Verify |Hess(-ln det D)| <= cosh(mu)/delta + cosh(2mu)/(2 delta^2) and ||nabla n_B||_HS on 4x4 SU(2)."""
    rng = np.random.default_rng(4802)
    Nt, L = 4, 4
    V = Nt * L
    m, mu = 3.0, 0.4
    U0 = {(t, x, d_dir): rand_su2(rng) for t in range(Nt) for x in range(L) for d_dir in (0, 1)}
    X = {e: rand_su2_alg(rng) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    def dmu_D(U_map):
        ep, em = math.exp(mu), math.exp(-mu)
        M = np.zeros((2 * V, 2 * V), dtype=complex)
        for t in range(Nt):
            for x in range(L):
                idx = t * L + x
                j0 = ((t + 1) % Nt) * L + x
                u0 = U_map[(t, x, 0)]
                M[2 * idx:2 * idx + 2, 2 * j0:2 * j0 + 2] += 0.5 * ep * u0
                M[2 * j0:2 * j0 + 2, 2 * idx:2 * idx + 2] += 0.5 * em * u0.conj().T
        return M

    eps = 1e-4
    vals_S, vals_nB = [], []
    for s in (-eps, 0.0, eps):
        Us = {e: U0[e] @ expm_su2(s * X[e]) for e in U0}
        D = build_su2_stag_2d(Us, Nt, L, m, mu)
        _, ld = np.linalg.slogdet(D)
        vals_S.append(-float(ld))
        G = np.linalg.inv(D)
        vals_nB.append(float(np.real(np.trace(G @ dmu_D(Us)))) / V)
    hess_fd = (vals_S[2] - 2.0 * vals_S[1] + vals_S[0]) / (eps ** 2)
    grad_fd = abs((vals_nB[2] - vals_nB[0]) / (2.0 * eps))
    delta = m - math.sinh(mu)
    h_ub = math.cosh(mu) / delta + math.cosh(2.0 * mu) / (2.0 * delta * delta)
    g_ub = math.sqrt(math.cosh(2.0 * mu) / V) * (1.0 / delta + math.cosh(mu) / (delta * delta))
    assert abs(hess_fd) <= h_ub + 1e-4
    assert grad_fd <= g_ub + 1e-5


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
    assert len(data["all_coupling_su2"]) == 8
    assert len(data["exact_1d_su2"]) == 6
    assert len(data["be4d_su2_density"]) == 8
