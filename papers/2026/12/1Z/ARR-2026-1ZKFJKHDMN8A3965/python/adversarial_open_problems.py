"""
Segregated seeded numerical explorer for Open Problems in:
  "The Universal Coadjoint Orbit, Mixed Quantum State, and Flag-Manifold
   Synchronization Dichotomy" (Lluis Eriksson, 2026).

STRICT SEPARATION NOTICE:
  All theorems in the paper are proved analytically and verified with ZERO floats
  in scripts/verify_coadjoint_flag_sync.py and lean/CoadjointFlagSync.lean.
  This script is strictly segregated exploratory numerics (fixed seed = 20261203)
  probing Open Problems 1 and 2 (Bures quantum fidelity landscapes on mixed
  qutrit orbits and multi-restart gradient ascent on Fl_H(1,1,1) and Fl_R(1,1,1)).
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm, sqrtm


REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = REPO_ROOT / "data" / "adversarial_open_problems.json"


def rand_u(d: int, rng: np.random.Generator) -> np.ndarray:
    Z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    Q, R = np.linalg.qr(Z)
    ph = np.diag(R) / np.abs(np.diag(R))
    return Q * ph[None, :]


def bures_fidelity(rho1: np.ndarray, rho2: np.ndarray) -> float:
    s1 = sqrtm(rho1)
    M = s1 @ rho2 @ s1
    M = 0.5 * (M + M.conj().T)
    evals = np.clip(np.linalg.eigvalsh(M), 0.0, None)
    return float(np.sum(np.sqrt(evals)) ** 2)


def probe_bures_on_c5(lams: list[float], n_trials: int, rng: np.random.Generator) -> dict:
    """Riemannian gradient ascent for Bures fidelity energy E_Bures = sum_{C_5} F(rho_k, rho_{k+1})
    on mixed quantum density-matrix orbit O_lambda^C (d=3)."""
    d = len(lams)
    L = np.diag(lams)
    N = 5
    eps = 1e-6
    n_sync = 0
    n_trap = 0
    max_non_sync_val = -1.0
    for _ in range(n_trials):
        Us = [rand_u(d, rng) for _ in range(N)]
        lr = 0.15
        for step in range(250):
            rhos = [U @ L @ U.conj().T for U in Us]
            # Finite-difference Riemannian gradient in su(d) basis
            grads = []
            for k in range(N):
                rk = rhos[k]
                rn1 = rhos[(k - 1) % N]
                rn2 = rhos[(k + 1) % N]
                # Exact gradient of tr(sqrt(sqrt(r1) r2 sqrt(r1)))^2 via symmetric numerical derivative
                # along skew-Hermitian basis E_ab
                G = np.zeros((d, d), dtype=complex)
                for a in range(d):
                    for b in range(a + 1, d):
                        for E in [
                            (np.eye(d)[a:a+1].T @ np.eye(d)[b:b+1] - np.eye(d)[b:b+1].T @ np.eye(d)[a:a+1]) / np.sqrt(2),
                            1j * (np.eye(d)[a:a+1].T @ np.eye(d)[b:b+1] + np.eye(d)[b:b+1].T @ np.eye(d)[a:a+1]) / np.sqrt(2),
                        ]:
                            Up = Us[k] @ expm(eps * E)
                            Um = Us[k] @ expm(-eps * E)
                            rp = Up @ L @ Up.conj().T
                            rm = Um @ L @ Um.conj().T
                            fp = bures_fidelity(rp, rn1) + bures_fidelity(rp, rn2)
                            fm = bures_fidelity(rm, rn1) + bures_fidelity(rm, rn2)
                            G += ((fp - fm) / (2 * eps)) * E
                grads.append(G)
            Us = [Us[k] @ expm(lr * grads[k]) for k in range(N)]
            if max(np.linalg.norm(g) for g in grads) < 1e-5:
                break
        rhos = [U @ L @ U.conj().T for U in Us]
        val = sum(bures_fidelity(rhos[k], rhos[(k + 1) % N]) for k in range(N))
        spread = max(np.linalg.norm(rhos[k] - rhos[0]) for k in range(1, N))
        if spread < 1e-2:
            n_sync += 1
        else:
            n_trap += 1
            max_non_sync_val = max(max_non_sync_val, val)
    return {
        "spectrum": lams,
        "graph": "C_5",
        "trials": n_trials,
        "converged_to_sync": n_sync,
        "non_sync_endpoints": n_trap,
        "max_non_sync_energy": round(max_non_sync_val, 6) if n_trap > 0 else None,
    }


def probe_hs_on_c5_quaternionic(lams: list[float], n_trials: int, rng: np.random.Generator) -> dict:
    """Riemannian gradient ascent for Hilbert-Schmidt synchronization on non-Kahler Fl_H(1,1,1) on C_5."""
    d = len(lams)
    L = np.diag(lams + lams)
    N = 5
    n_sync = 0
    for _ in range(n_trials):
        Us = []
        for _k in range(N):
            A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            A = 0.5 * (A - A.conj().T)
            B = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            B = 0.5 * (B + B.T)
            X = np.block([[A, -B.conj()], [B, A.conj()]])
            Us.append(expm(X))
        for _step in range(400):
            rhos = [U @ L @ U.conj().T for U in Us]
            max_g = 0.0
            new_Us = []
            for k in range(N):
                H = rhos[(k - 1) % N] + rhos[(k + 1) % N]
                # Riemannian gradient on orbit in sp(d): [H, rho_k] (skew-symplectic!)
                G = H @ rhos[k] - rhos[k] @ H
                max_g = max(max_g, float(np.linalg.norm(G)))
                new_Us.append(expm(0.08 * G) @ Us[k])
            Us = new_Us
            if max_g < 1e-6:
                break
        rhos = [U @ L @ U.conj().T for U in Us]
        spread = max(np.linalg.norm(rhos[k] - rhos[0]) for k in range(1, N))
        if spread < 1e-2:
            n_sync += 1
    return {
        "manifold": "Fl_H(1,1,1)",
        "spectrum": lams,
        "graph": "C_5",
        "trials": n_trials,
        "converged_to_sync": n_sync,
        "spurious_traps_found": n_trials - n_sync,
    }


def main() -> None:
    rng = np.random.default_rng(20261203)
    res = {
        "seed": 20261203,
        "disclaimer": "Exploratory numerics for Open Problems only; not used to prove any theorem.",
        "open_problem_1_bures_fidelity_qutrit_c5": probe_bures_on_c5([0.6, 0.3, 0.1], 12, rng),
        "open_problem_sanity_quaternionic_flag_c5": probe_hs_on_c5_quaternionic([2.0, 1.0, 0.0], 24, rng),
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
