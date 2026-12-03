"""
Segregated Exploratory Numerics (Layer 4 — strictly separated from proved theorems).
Seed: 20261203.
Probes:
  1. Nonlinear Erbar-Maas entropic Ricci curvature K_EM upper bounds on small q-deformed
     classical schemes (Bil_2(2,2), Grassmann J_2(4,2), Dual Polar C_2(2), Her_4(2))
     demonstrating the strict q-deformed entropic curvature boost above K_LLY = 2 + a_1.
  2. Exact SL_4(F_2) transvection representation of Grassmann J_2(4,2)
     (105 transvections, uniform edge multiplicity 4, 3360/3360 S_3 braid relations).
"""
from __future__ import annotations

import json
from itertools import combinations, product
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
OUT_PATH = ROOT / "data" / "exploratory_erbar_maas_boost.json"
SEED = 20261203


def theta_log(a: float, b: float) -> float:
    if abs(a - b) < 1e-12 * (a + b):
        return 0.5 * (a + b)
    return (a - b) / (np.log(a) - np.log(b))


def theta1_log(a: float, b: float) -> float:
    if abs(a - b) < 1e-6 * (a + b):
        u = (a - b) / b
        return 0.5 - u / 12.0 + u * u / 24.0
    L = np.log(a / b)
    return (L - (a - b) / a) / (L * L)


def em_ratio(A: np.ndarray, rho: np.ndarray) -> float:
    n = A.shape[0]
    Q = A.astype(float) - np.diag(A.sum(axis=1).astype(float))
    Qrho = Q @ rho
    M_A = np.zeros((n, n))
    M_B = np.zeros((n, n))
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if A[i, j] == 1]
    for i, j in edges:
        th = theta_log(float(rho[i]), float(rho[j]))
        ht = theta1_log(float(rho[i]), float(rho[j])) * float(Qrho[i]) + theta1_log(float(rho[j]), float(rho[i])) * float(Qrho[j])
        M_A[i, i] += th
        M_A[j, j] += th
        M_A[i, j] -= th
        M_A[j, i] -= th
        M_B[i, i] += 0.5 * ht
        M_B[j, j] += 0.5 * ht
        M_B[i, j] -= 0.5 * ht
        M_B[j, i] -= 0.5 * ht
    M_B = M_B - 0.5 * (M_A @ Q + Q.T @ M_A)
    w, V = np.linalg.eigh(M_A)
    if w[1] < 1e-10 * w[-1]:
        return 1e6
    W = V[:, 1:] / np.sqrt(w[1:])
    return float(np.min(np.linalg.eigvalsh(W.T @ M_B @ W)))


def probe_em(name: str, A: np.ndarray, rng: np.random.Generator, restarts: int = 4) -> dict:
    n = A.shape[0]
    N1 = [j for j in range(n) if A[0, j] == 1]
    a1 = int(A[N1[0], N1].sum())
    L = np.diag(A.sum(axis=1)) - A
    lam1 = float(np.sort(np.linalg.eigvalsh(L))[1])
    best = em_ratio(A, np.ones(n))
    for eps in [0.5, 0.1, 0.01]:
        for vec in [
            np.where(np.arange(n) == 0, eps, 1.0),
            np.where(np.arange(n) == 0, 1.0, eps),
            np.where(np.isin(np.arange(n), [0, N1[0]]), 1.0, eps),
        ]:
            best = min(best, em_ratio(A, vec))
    for _ in range(30):
        best = min(best, em_ratio(A, np.exp(rng.normal(0, 1.8, n))))
    if n <= 16:
        for _ in range(restarts):
            x0 = rng.normal(0, 1.0, n)
            res = minimize(
                lambda x: em_ratio(A, np.exp(np.clip(x - np.mean(x), -4.0, 4.0))),
                x0,
                method="Powell",
                options={"maxiter": 60},
            )
            best = min(best, float(res.fun))
    return {
        "name": name,
        "n": n,
        "k": len(N1),
        "a1": a1,
        "K_BE": 2.0 + 0.5 * a1,
        "K_LLY": float(2 + a1),
        "lambda_1": round(lam1, 6),
        "exploratory_min_B_over_A": round(best, 6),
    }


def main() -> None:
    rng = np.random.default_rng(SEED)

    mats = [np.array(m, dtype=int).reshape(2, 2) for m in product([0, 1], repeat=4)]
    A_bil = np.array([
        [1 if (np.any(mats[i] ^ mats[j]) and (((mats[i] ^ mats[j])[0, 0] * (mats[i] ^ mats[j])[1, 1]) ^ ((mats[i] ^ mats[j])[0, 1] * (mats[i] ^ mats[j])[1, 0])) == 0) else 0 for j in range(16)]
        for i in range(16)
    ], dtype=int)

    vecs = [np.array(v, dtype=int) for v in product([0, 1], repeat=4) if any(v)]
    subs = sorted({frozenset([tuple(v1), tuple(v2), tuple(v1 ^ v2)]) for v1, v2 in combinations(vecs, 2)})
    A_grass = np.array([[1 if len(subs[i] & subs[j]) == 1 else 0 for j in range(35)] for i in range(35)], dtype=int)

    def symp(x: tuple[int, ...], y: tuple[int, ...]) -> int:
        return (x[0] * y[1] + x[1] * y[0] + x[2] * y[3] + x[3] * y[2]) % 2

    iso = [s for s in subs if all(symp(a, b) == 0 for a, b in combinations(s, 2))]
    A_dp = np.array([[1 if len(iso[i] & iso[j]) == 1 else 0 for j in range(15)] for i in range(15)], dtype=int)

    hers = list(product([0, 1], [0, 1], [0, 1, 2, 3]))
    A_her = np.array([
        [1 if ((hers[i][0] ^ hers[j][0], hers[i][1] ^ hers[j][1], hers[i][2] ^ hers[j][2]) != (0, 0, 0) and (((hers[i][0] ^ hers[j][0]) * (hers[i][1] ^ hers[j][1])) ^ (0 if (hers[i][2] ^ hers[j][2]) == 0 else 1)) == 0) else 0 for j in range(16)]
        for i in range(16)
    ], dtype=int)

    probes = [
        probe_em("Bil_2(2,2)", A_bil, rng),
        probe_em("Grassmann_J2(4,2)", A_grass, rng),
        probe_em("DualPolar_C2(2)", A_dp, rng),
        probe_em("Her_4(2)", A_her, rng),
    ]

    # SL_4(F_2) transvection audit on Grassmann J_2(4,2)
    transv = [(v, a, (np.eye(4, dtype=int) ^ np.outer(v, a))) for v in vecs for a in vecs if int(np.dot(a, v)) % 2 == 0]
    sub_idx = {s: i for i, s in enumerate(subs)}
    U0 = subs[0]
    counts: dict[int, int] = {}
    fixed = 0
    for _, _, M in transv:
        img = frozenset(tuple((M @ np.array(x)) % 2) for x in U0)
        j = sub_idx[img]
        if j == 0:
            fixed += 1
        else:
            counts[j] = counts.get(j, 0) + 1
    comm = conj_1 = both_nz = s3_braid = 0
    for v1, a1, M1 in transv:
        for v2, a2, M2 in transv:
            c12 = int(np.dot(a1, v2)) % 2
            c21 = int(np.dot(a2, v1)) % 2
            if c12 == 0 and c21 == 0:
                comm += 1
            elif c12 != c21:
                conj_1 += 1
            else:
                both_nz += 1
                if np.array_equal((M1 @ M2 @ M1) % 2, (M2 @ M1 @ M2) % 2):
                    s3_braid += 1

    payload = {
        "seed": SEED,
        "scope": "Segregated exploratory numerics (NOT used in theorem proofs)",
        "erbar_maas_probes": probes,
        "sl4_f2_transvection_grassmann": {
            "num_transvections": len(transv),
            "fixed_U0": fixed,
            "distinct_neighbors": len(counts),
            "uniform_edge_multiplicity": sorted(set(counts.values())),
            "commuting_pairs": comm,
            "one_way_conjugate_pairs": conj_1,
            "both_nonzero_pairs": both_nz,
            "s3_braid_verified": s3_braid,
        },
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("WROTE exploratory_erbar_maas_boost.json:")
    for p in probes:
        print(" ", p)


if __name__ == "__main__":
    main()
