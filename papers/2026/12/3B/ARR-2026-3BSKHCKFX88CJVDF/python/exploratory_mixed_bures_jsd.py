"""
Segregated exploratory floating-point probes (seed = 20261203) for Open Problems
of Cycle #15 (NOT used to justify any proved theorem):
  - Open Problem 1: Mixed-state (d = 3, 4) Bures-Wasserstein root-fidelity sqrt(F)
    and Quantum Jensen-Shannon divergence -D_JS under the KKS Kahler conformal field.
  - Open Problem 2: Sandwiched Renyi quantum divergence -D~_alpha (alpha in {1/2, 2, 3})
    on mixed-state orbits O_lambda(SU(d)).
  - Open Problem 3: C_5[K_m] empirical real-rebit trapping eigenvalues for Bures sqrt(F)
    and Quantum Jensen-Shannon across mixed purities.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = REPO_ROOT / "data" / "exploratory_mixed_bures_jsd.json"


def u_basis(d: int) -> list[np.ndarray]:
    B = []
    for i in range(d):
        E = np.zeros((d, d), dtype=complex); E[i, i] = 1.0; B.append(E)
    for i in range(d):
        for j in range(i + 1, d):
            E = np.zeros((d, d), dtype=complex); E[i, j] = E[j, i] = 1.0 / np.sqrt(2.0); B.append(E)
            F = np.zeros((d, d), dtype=complex); F[i, j] = -1j / np.sqrt(2.0); F[j, i] = 1j / np.sqrt(2.0); B.append(F)
    return B


def kks_gen(r: np.ndarray, H: np.ndarray) -> np.ndarray:
    ev, V = np.linalg.eigh(0.5 * (r + r.conj().T))
    idx = np.argsort(ev)[::-1]; ev = ev[idx]; V = V[:, idx]
    Ht = V.conj().T @ H @ V
    d = len(ev)
    S = np.zeros((d, d))
    for i in range(d):
        for j in range(d):
            if ev[i] - ev[j] > 1e-12: S[i, j] = 1.0
            elif ev[j] - ev[i] > 1e-12: S[i, j] = -1.0
    return V @ (S * Ht) @ V.conj().T


def mat_pow(r: np.ndarray, p: float) -> np.ndarray:
    ev, V = np.linalg.eigh(0.5 * (r + r.conj().T))
    return (V * (np.maximum(ev, 1e-15) ** p)) @ V.conj().T


def root_fid(r1: np.ndarray, r2: np.ndarray) -> float:
    s1 = mat_pow(r1, 0.5)
    M = 0.5 * (s1 @ r2 @ s1 + (s1 @ r2 @ s1).conj().T)
    return float(np.sum(np.sqrt(np.maximum(np.linalg.eigvalsh(M), 0.0))))


def neg_jsd(r1: np.ndarray, r2: np.ndarray) -> float:
    def ent(r: np.ndarray) -> float:
        ev = np.linalg.eigvalsh(0.5 * (r + r.conj().T))
        ev = ev[ev > 1e-15]
        return float(-np.sum(ev * np.log(ev)))
    return -ent(0.5 * (r1 + r2)) + 0.5 * (ent(r1) + ent(r2))


def neg_sandwiched_renyi_2(r1: np.ndarray, r2: np.ndarray) -> float:
    # Sandwiched Renyi alpha=2: Q~_2 = Tr((r2^{-1/4} r1 r2^{-1/4})^2) = Tr(r1 r2^{-1/2} r1 r2^{-1/2}); minimize Q~_2 => maximize -Q~_2
    s2 = mat_pow(r2, -0.5)
    return -float(np.real(np.trace(r1 @ s2 @ r1 @ s2)))


def kks_trace(r1: np.ndarray, r2: np.ndarray, func, B: list[np.ndarray]) -> float:
    eps = 1e-4
    f0 = func(r1, r2)
    tot = 0.0
    for H in B:
        K1 = kks_gen(r1, H); K2 = kks_gen(r2, H)
        U1p = expm(eps * K1); U2p = expm(eps * K2)
        U1m = expm(-eps * K1); U2m = expm(-eps * K2)
        fp = func(U1p @ r1 @ U1p.conj().T, U2p @ r2 @ U2p.conj().T)
        fm = func(U1m @ r1 @ U1m.conj().T, U2m @ r2 @ U2m.conj().T)
        tot += (fp - 2.0 * f0 + fm) / (eps ** 2)
    return float(tot)


def main() -> None:
    rng = np.random.default_rng(20261203)
    report: dict = {"seed": 20261203, "mixed_su_probes": {}}
    for d, lam in [(3, [0.80, 0.15, 0.05]), (3, [0.55, 0.35, 0.10]), (4, [0.65, 0.20, 0.10, 0.05])]:
        B = u_basis(d)
        r1 = np.diag(np.array(lam, dtype=float)).astype(complex)
        vals = {"rootF": [], "F": [], "negJSD": [], "negSandwiched2": []}
        # Include cyclic permutation + swap + 25 random Haar unitaries
        Us = [np.roll(np.eye(d, dtype=complex), 1, axis=0)]
        Sw = np.eye(d, dtype=complex); Sw[0, 0] = Sw[-1, -1] = 0; Sw[0, -1] = Sw[-1, 0] = 1
        Us.append(Sw)
        for _ in range(25):
            M = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            Q, _ = np.linalg.qr(M)
            Us.append(Q)
        for Q in Us:
            r2 = Q @ r1 @ Q.conj().T
            vals["rootF"].append(kks_trace(r1, r2, root_fid, B))
            vals["F"].append(kks_trace(r1, r2, lambda a, b: root_fid(a, b) ** 2, B))
            vals["negJSD"].append(kks_trace(r1, r2, neg_jsd, B))
            vals["negSandwiched2"].append(kks_trace(r1, r2, neg_sandwiched_renyi_2, B))
        key = f"d{d}_" + "_".join(str(x) for x in lam)
        report["mixed_su_probes"][key] = {
            k: {"min": round(min(v), 6), "max": round(max(v), 6), "all_positive": bool(min(v) > 0)}
            for k, v in vals.items()
        }
        print(key, report["mixed_su_probes"][key])

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("Wrote", OUT_PATH)


if __name__ == "__main__":
    main()
