"""
Seeded reproducible numerical exploration for the Open Problems in:
  "The Cartan Symmetric Space Synchronization Dichotomy"

NOTE: This script uses floating-point Riemannian gradient ascent and is STRICTLY
separated from the AST-pure zero-float exact verification suite in
scripts/verify_cartan_symmetric_sync.py. Its outputs support ONLY the numerical
remarks on Open Problems 1 and 2 (never any proved theorem).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def rand_su(rng: np.random.Generator, d: int) -> np.ndarray:
    A = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
    Q, R = np.linalg.qr(A)
    Q = Q * np.exp(-1j * np.angle(np.diag(R)))
    Q[:, 0] *= np.exp(-1j * np.angle(np.linalg.det(Q)))
    return Q


def search_su_so_cycles(d: int, n_nodes: int, trials: int, seed: int) -> dict[str, object]:
    rng = np.random.default_rng(seed)
    edges = [(k, (k + 1) % n_nodes) for k in range(n_nodes)]
    e_max = float(d * len(edges))
    traps = 0
    min_energy_gap = float("inf")
    for _ in range(trials):
        Ss = [U @ U.T for U in (rand_su(rng, d) for _ in range(n_nodes))]
        gnorm = 1.0
        for _it in range(1200):
            grads = [np.zeros((d, d), dtype=complex) for _ in range(n_nodes)]
            for i, j in edges:
                grads[i] += Ss[j]
                grads[j] += Ss[i]
            gnorm = 0.0
            for i in range(n_nodes):
                G = 0.5 * (grads[i] + grads[i].T)
                V = 0.5 * (G - Ss[i] @ G.conj().T @ Ss[i])
                V -= (np.trace(Ss[i].conj().T @ V) / d) * Ss[i]
                gnorm += float(np.real(np.trace(V.conj().T @ V)))
                X = Ss[i].conj().T @ V
                Ss[i] = Ss[i] @ expm(0.15 * X)
                Ss[i] = 0.5 * (Ss[i] + Ss[i].T)
            if gnorm < 1e-16:
                break
        energy = float(sum(np.real(np.trace(Ss[i].conj().T @ Ss[j])) for i, j in edges))
        gap = e_max - energy
        min_energy_gap = min(min_energy_gap, gap)
        if gap > 1e-2 and gnorm < 1e-10:
            traps += 1
    return {
        "space": f"SU({d})/SO({d})",
        "graph": f"C_{n_nodes}",
        "trials": trials,
        "seed": seed,
        "spurious_traps_found": traps,
        "min_sync_gap": round(min_energy_gap, 8),
    }


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    summary = {
        "note": "Seeded floating-point exploration for Open Problem 1 only; zero theorems depend on this file.",
        "runs": [
            search_su_so_cycles(3, 5, 12, 20260305),
            search_su_so_cycles(3, 6, 12, 20260306),
            search_su_so_cycles(3, 7, 12, 20260307),
            search_su_so_cycles(4, 5, 12, 20260405),
            search_su_so_cycles(4, 6, 12, 20260406),
            search_su_so_cycles(4, 7, 12, 20260407),
        ],
    }
    out_path = DATA_DIR / "adversarial_open_problems.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({len(summary['runs'])} runs)")


if __name__ == "__main__":
    main()
