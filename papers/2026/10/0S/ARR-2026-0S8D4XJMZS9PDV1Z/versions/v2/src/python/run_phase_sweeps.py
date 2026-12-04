"""
Reproducible high-precision CLARABEL SDP sweep & bisection script for
ARR-2026-0S8D4XJMZS9PDV1Z v2.

Computes:
  1. n=5 adaptive gap curves across eta in [0, 1] for L=inf, coherent L=1 (pos=0), and measured L=1.
  2. Consistent threshold bisection at BOTH Delta = 1e-7 and Delta = 1e-6 for all three regimes.
  3. Causal-order sweep pos in {0, 1, 2, 3, 4, 5} for eta in {0.50, 0.70, 0.85, 0.95}.

Saves results/phase_sweeps.json, consumed directly by scripts/generate_figures.py.
"""

from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import sys
import numpy as np
import cvxpy as cp

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))
from generate_certificates import build_null_basis_int, build_objective_W_q, parallel_opt_q

RESULTS_DIR = ROOT.joinpath("results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def solve_gap_sdp(n: int, eta: float, kind: str, cal_pos: int = 0) -> float:
    """Solve the comb SDP (CLARABEL for N<=32, SCS for N=64) and return beta_par - beta."""
    if eta <= 0.0 or eta >= 1.0:
        return 0.0
    eta_q = Fraction(eta).limit_denominator(1_000_000)
    coherent = (kind == "cohL1")
    m = n + 1 if coherent else n
    N = 1 << m
    classes, B_null = build_null_basis_int(n, coherent=coherent, cal_pos=cal_pos)
    W_q = build_objective_W_q(n, eta_q, kind, cal_pos=cal_pos)
    W_np = np.array([[float(v) for v in row] for row in W_q])
    bpar = float(parallel_opt_q(n, eta_q))

    if N <= 32:
        U_n, _, _ = np.linalg.svd(np.array(B_null, dtype=float), full_matrices=False)
        W_red = U_n.T @ W_np @ U_n
        lam = cp.Variable()
        M = cp.reshape(lam, (1, 1), order="C")
        for k in range(1, m + 1):
            half = 1 << (k - 1)
            sz = 1 << k
            B = cp.Variable((half, half))
            E0 = np.zeros((sz, half))
            E1 = np.zeros((sz, half))
            for i in range(half):
                E0[2 * i, i] = 1.0
                E1[2 * i + 1, i] = 1.0
            M = E0 @ M @ E0.T + E1 @ M @ E1.T + E0 @ B @ E1.T + E1 @ B.T @ E0.T
        prob = cp.Problem(cp.Minimize(lam), [M >> 0, U_n.T @ M @ U_n - W_red >> 0])
        prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-12, tol_gap_rel=1e-12, tol_feas=1e-12)
        beta = 1.0 - float(prob.value)
        return max(0.0, bpar - beta)

    # N = 64: primal with SCS (1-2s per solve, <1e-8 accuracy)
    Q = cp.Variable((N, N), symmetric=True)
    R = cp.Variable((N, N), symmetric=True)
    cons = [Q >> 0, R >> 0, Q - R >> 0]
    cur = Q
    for k in range(m, 0, -1):
        sz = 1 << k
        e = np.arange(0, sz, 2)
        o = np.arange(1, sz, 2)
        cons.append(cur[np.ix_(e, o)] == 0)
        cur = cur[np.ix_(e, e)] + cur[np.ix_(o, o)]
    cons.append(cur == 1)
    for cls in classes:
        cons.append(cp.sum(R[:, cls], axis=1) == 0)
    prob = cp.Problem(cp.Maximize(cp.sum(cp.multiply(W_np, R))), cons)
    prob.solve(solver=cp.SCS, eps=1e-8, max_iters=10000)
    beta = 1.0 - float(prob.value)
    return max(0.0, bpar - beta)


def bisect_threshold(kind: str, lo: float, hi: float, target_gap: float, steps: int = 10) -> float:
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        g = solve_gap_sdp(5, mid, kind, cal_pos=0)
        if g > target_gap:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def main():
    etas = [0.00, 0.10, 0.20, 0.30, 0.325, 0.33, 0.35, 0.40, 0.45,
            0.50, 0.55, 0.60, 0.635, 0.64, 0.66, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00]
    gap_inf = []
    gap_coh = []
    gap_meas = []
    for eta in etas:
        gi = solve_gap_sdp(5, eta, "Linf")
        gc = solve_gap_sdp(5, eta, "cohL1", cal_pos=0)
        gm = solve_gap_sdp(5, eta, "measL1")
        gap_inf.append(gi)
        gap_coh.append(gc)
        gap_meas.append(gm)
        print(f"eta={eta:.3f} | Linf={gi:.8f} | coh={gc:.8f} | meas={gm:.8f}", flush=True)

    # Consistent threshold bisections at Delta = 1e-7 and Delta = 1e-6
    thresholds = {
        "Linf_1e7": bisect_threshold("Linf", 0.320, 0.335, 1e-7),
        "Linf_1e6": bisect_threshold("Linf", 0.320, 0.335, 1e-6),
        "cohL1_1e7": bisect_threshold("cohL1", 0.320, 0.335, 1e-7),
        "cohL1_1e6": bisect_threshold("cohL1", 0.320, 0.335, 1e-6),
        "measL1_1e7": bisect_threshold("measL1", 0.630, 0.645, 1e-7),
        "measL1_1e6": bisect_threshold("measL1", 0.630, 0.645, 1e-6),
    }
    print("THRESHOLDS:", json.dumps(thresholds, indent=2), flush=True)

    # Causal-order sweep pos = 0..5 for eta in {0.50, 0.70, 0.85, 0.95}
    pos_sweeps = {}
    for eta in [0.50, 0.70, 0.85, 0.95]:
        vals = [solve_gap_sdp(5, eta, "cohL1", cal_pos=p) for p in range(6)]
        pos_sweeps[f"{eta:.2f}"] = vals
        print(f"pos_sweep eta={eta:.2f}: {[round(v * 1e3, 4) for v in vals]}", flush=True)

    out = {
        "etas": etas,
        "gap_inf": gap_inf,
        "gap_coh": gap_coh,
        "gap_meas": gap_meas,
        "thresholds": thresholds,
        "pos_sweeps": pos_sweeps,
    }
    RESULTS_DIR.joinpath("phase_sweeps.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("PHASE_SWEEPS_SAVED_OK", flush=True)


if __name__ == "__main__":
    main()
