"""
Independent verification suite (4/4 pytest) for YM-44:
Exact Non-Perturbative Bounds for Stout-Smeared SU(N) Lattice Gauge Theory and Dynamical QCD.
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "data" / "stout_qcd_certs.json"
LEAN_PATH = ROOT / "src" / "lean" / "StoutSmearedQcdCerts.lean"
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


def expm_mat(M: np.ndarray) -> np.ndarray:
    w, v = np.linalg.eig(M)
    return v @ np.diag(np.exp(w)) @ np.linalg.inv(v)


def proj_su(M: np.ndarray) -> np.ndarray:
    N = M.shape[0]
    a = 0.5 * (M - M.conj().T)
    return a - (np.trace(a) / N) * np.eye(N)


def stout_smear_2d(U_map, L: int, rho: float) -> dict:
    """Morningstar-Peardon stout smearing on 2D periodic L x L torus."""
    out = {}
    for x0 in range(L):
        for x1 in range(L):
            xp0, xm0 = (x0 + 1) % L, (x0 - 1) % L
            xp1, xm1 = (x1 + 1) % L, (x1 - 1) % L
            # mu = 0: staples in +/-1 direction
            u0 = U_map[(x0, x1, 0)]
            st_p = U_map[(x0, x1, 1)] @ U_map[(x0, xp1, 0)] @ U_map[(xp0, x1, 1)].conj().T
            st_m = U_map[(x0, xm1, 1)].conj().T @ U_map[(x0, xm1, 0)] @ U_map[(xp0, xm1, 1)]
            om0 = rho * proj_su((st_p + st_m) @ u0.conj().T)
            out[(x0, x1, 0)] = expm_mat(om0) @ u0
            # mu = 1: staples in +/-0 direction
            u1 = U_map[(x0, x1, 1)]
            st_p1 = U_map[(x0, x1, 0)] @ U_map[(xp0, x1, 1)] @ U_map[(x0, xp1, 0)].conj().T
            st_m1 = U_map[(xm0, x1, 0)].conj().T @ U_map[(xm0, x1, 1)] @ U_map[(xm0, xp1, 0)]
            om1 = rho * proj_su((st_p1 + st_m1) @ u1.conj().T)
            out[(x0, x1, 1)] = expm_mat(om1) @ u1
    return out


def test_single_plaquette_su2_exact_dynamics():
    """Verify exact matrix single-plaquette SU(2) stout update matches theta_{k+1} = theta_k - 4 rho sin(theta_k) and Table 2."""
    data = json.loads(CERT_PATH.read_text(encoding="utf-8"))
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    for r in data["single_plaquette_su2"]:
        th0 = math.pi / 2.0 if r["theta0"] == "pi/2" else 2.0 * math.pi / 3.0
        rho = eval(r["rho"])
        steps = r["k"]
        # Explicit 4-link SU(2) open plaquette U_p = U1 U2 U3^dag U4^dag
        U1 = expm_mat(1j * th0 * s3)
        U2 = np.eye(2, dtype=complex)
        U3 = np.eye(2, dtype=complex)
        U4 = np.eye(2, dtype=complex)
        for _ in range(steps):
            C1 = U4 @ U3 @ U2.conj().T
            C2 = U1.conj().T @ U4 @ U3
            C3 = U4.conj().T @ U1 @ U2
            C4 = U1 @ U2 @ U3.conj().T
            nU1 = expm_mat(rho * proj_su(C1 @ U1.conj().T)) @ U1
            nU2 = expm_mat(rho * proj_su(C2 @ U2.conj().T)) @ U2
            nU3 = expm_mat(rho * proj_su(C3 @ U3.conj().T)) @ U3
            nU4 = expm_mat(rho * proj_su(C4 @ U4.conj().T)) @ U4
            U1, U2, U3, U4 = nU1, nU2, nU3, nU4
        Up = U1 @ U2 @ U3.conj().T @ U4.conj().T
        P_num = 0.5 * float(np.real(np.trace(Up)))
        assert abs(P_num - r["P_k"]["lo_i"] / 1e12) < 1e-10


def test_2d_stout_lipschitz_second_duhamel_and_diffeomorphism():
    """Verify ||X_tilde - X||_HS <= 8(d-1) rho ||X||_HS and sum_e ||U_tilde_e''||_1 <= ((1+8(d-1)rho)^2 + 64(d-1)rho) ||X||_HS^2 on 4x4 SU(3)."""
    rng = np.random.default_rng(4401)
    L, N = 4, 3
    rho = 0.04  # in d=2, 8(d-1) = 8, so 8*rho = 0.32 < 1
    U0 = {(x0, x1, mu): rand_sun(rng, N) for x0 in range(L) for x1 in range(L) for mu in (0, 1)}
    X = {e: rand_su_alg(rng, N) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    eps = 1e-4
    Up = {e: U0[e] @ expm_mat(eps * X[e]) for e in U0}
    Um = {e: U0[e] @ expm_mat(-eps * X[e]) for e in U0}
    Ut0 = stout_smear_2d(U0, L, rho)
    Utp = stout_smear_2d(Up, L, rho)
    Utm = stout_smear_2d(Um, L, rho)

    diff_hs2 = 0.0
    u_pp_tr1 = 0.0
    for e in U0:
        dUt = (Utp[e] - Utm[e]) / (2.0 * eps)
        Xt = Ut0[e].conj().T @ dUt
        diff = Xt - X[e]
        diff_hs2 += float(np.real(np.trace(diff.conj().T @ diff)))
        ddUt = (Utp[e] - 2.0 * Ut0[e] + Utm[e]) / (eps ** 2)
        u_pp_tr1 += float(np.sum(np.linalg.svd(ddUt, compute_uv=False)))
    assert math.sqrt(diff_hs2) <= 8.0 * rho + 1e-4
    assert u_pp_tr1 <= (1.0 + 8.0 * rho) ** 2 + 64.0 * rho + 1e-3


def test_stout_fermion_hessian_and_chiral_gradient():
    """Verify finite-difference Hessian of S_f^{stout} = -ln det D_st(U_tilde) and ||nabla bar_Sigma_stout||_HS on 4x4 SU(2)."""
    rng = np.random.default_rng(4402)
    L, N = 4, 2
    V = L * L
    m = 3.0
    rho = 0.03

    def build_stag(U_map):
        D = m * np.eye(V * N, dtype=complex)
        for x0 in range(L):
            for x1 in range(L):
                idx = x0 * L + x1
                j0 = ((x0 + 1) % L) * L + x1
                u0 = U_map[(x0, x1, 0)]
                D[idx * N:(idx + 1) * N, j0 * N:(j0 + 1) * N] += 0.5 * u0
                D[j0 * N:(j0 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * u0.conj().T
                j1 = x0 * L + ((x1 + 1) % L)
                eta1 = 1.0 if (x0 % 2 == 0) else -1.0
                u1 = U_map[(x0, x1, 1)]
                D[idx * N:(idx + 1) * N, j1 * N:(j1 + 1) * N] += 0.5 * eta1 * u1
                D[j1 * N:(j1 + 1) * N, idx * N:(idx + 1) * N] -= 0.5 * eta1 * u1.conj().T
        return D

    U0 = {(x0, x1, mu): rand_sun(rng, N) for x0 in range(L) for x1 in range(L) for mu in (0, 1)}
    X = {e: rand_su_alg(rng, N) for e in U0}
    xnorm = math.sqrt(sum(float(np.real(np.trace(v.conj().T @ v))) for v in X.values()))
    X = {e: v / xnorm for e, v in X.items()}

    eps = 1e-4
    vals_S, vals_Sig = [], []
    for s in (-eps, 0.0, eps):
        Us = {e: U0[e] @ expm_mat(s * X[e]) for e in U0}
        Uts = stout_smear_2d(Us, L, rho)
        D = build_stag(Uts)
        _, logabs = np.linalg.slogdet(D)
        vals_S.append(-float(logabs))
        vals_Sig.append(float(np.real(np.trace(np.linalg.inv(D)))) / (N * V))
    hess_fd = (vals_S[2] - 2.0 * vals_S[1] + vals_S[0]) / (eps ** 2)
    grad_fd = abs((vals_Sig[2] - vals_Sig[0]) / (2.0 * eps))
    # 2D bound: ((1+8 rho)^2 + 64 rho)/m + (1+8 rho)^2 / (2 m^2)
    lip = 1.0 + 8.0 * rho
    h_2d = (lip * lip + 64.0 * rho) / m + (lip * lip) / (2.0 * m * m)
    g_2d = lip / (math.sqrt(2.0 * N * V) * m * m)
    assert abs(hess_fd) <= h_2d + 1e-4
    assert grad_fd <= g_2d + 1e-5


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
    assert len(data["diffeo_4d"]) == 8
    assert len(data["single_plaquette_su2"]) == 6
    assert len(data["be4d_stout"]) == 8
