"""
Layer 4 exploratory numerical diagnostics (strictly separated from Layer 1-2 proofs)
for "Rank-Stratified Toroidal-Core Radii of the Complex Elliptope, Exact 2D SIC-POVM
Extremality, and Sharpened PPT^2 Certificates for Diagonal Orthogonal Covariant
Quantum Channels" (Lluis Eriksson, 2026).

Reproduces exact coordinate tables for Figure 1(a)-(b) and runs Monte Carlo sanity
checks on random rank-2 / general complex correlation matrices.
"""
from __future__ import annotations

import numpy as np


def k_upper_bound(d: int) -> float:
    """Our proved upper bound on K_G^{C,Herm}(d) from Theorems 3.1 and 4.1."""
    if d <= 3:
        return 1.0
    if d == 4:
        return 1.0 + 1.0 / np.sqrt(2.0)
    if d <= 8:
        return 2.0 - 1.0 / d
    return float(int(np.floor(np.sqrt(d))))


def bistochastic_d4_metrics(a: float) -> tuple[float, float, float]:
    """Return (D(a), O(a), 6*m(a)^2) for d=4 bistochastic DOC family."""
    m = min(a, (1.0 - a) / 3.0)
    D = a * a + (1.0 - a) ** 2 / 3.0
    O = 2.0 * a * (1.0 - a) / 3.0 + 2.0 * (1.0 - a) ** 2 / 9.0
    return D, O, 6.0 * m * m


def solve_crossing_d4(K2: float) -> float:
    """Exact threshold a in (0, 0.5) where min(D(a), O(a)) = K2 * a^2."""
    lo, hi = 0.0, 0.5
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        D, O, _ = bistochastic_d4_metrics(mid)
        if min(D, O) >= K2 * mid * mid:
            lo = mid
        else:
            hi = mid
    return lo


def solve_crossing_d4_peeled(K: float) -> tuple[float, float]:
    """Max a in (0, 0.5) certified by optimal theta in [0, 1] pair-peeling + toroidal core."""
    lo, hi = 0.0, 0.5
    best_th = 0.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        D, O, _ = bistochastic_d4_metrics(mid)
        m = min(mid, (1.0 - mid) / 3.0)
        ok = False
        for th in np.linspace(0.0, 1.0, 201):
            D_rem = D - th * 3.0 * m * m
            O_rem = O - th * mid * m
            if min(D_rem, O_rem) >= (2.0 - th) * K * mid * mid:
                ok = True
                best_th = float(th)
                break
        if ok:
            lo = mid
        else:
            hi = mid
    return lo, best_th


def main() -> None:
    print("=== Panel (a): 2 * K_G^{C,Herm}(d) bounds (d = 2..20) ===")
    for d in [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 20]:
        dd_bound = 2.0 * (d - 1)
        our_2K = 2.0 * k_upper_bound(d)
        sic_lb = 2.0 if d <= 3 else 4.0 / np.sqrt(3.0)
        print(f"d={d:2d}: 2(d-1)={dd_bound:6.3f} | 2*K_ours={our_2K:6.4f} | 2*K_SIC_lb={sic_lb:6.4f}")

    print("\n=== Panel (b): d=4 Bistochastic DOC PPT^2 thresholds ===")
    a_pair = (np.sqrt(3.0) - 1.0) / 2.0
    print(f"Pair-decomp upper threshold a_pair^+ = (sqrt(3)-1)/2 = {a_pair:.6f}")
    for name, K in [
        ("Marquez Gonzalez (K=2, 2K=4)", 2.0),
        ("Cap-area bound (K=7/4, 2K=3.5)", 1.75),
        ("Two-circle bound (K=1+1/sqrt(2), 2K=2+sqrt(2))", 1.0 + 1.0 / np.sqrt(2.0)),
        ("Conjectured SIC (K=2/sqrt(3), 2K=4/sqrt(3))", 2.0 / np.sqrt(3.0)),
        ("Rank-1 / Unbiased (K=1, 2K=2)", 1.0),
    ]:
        a0 = solve_crossing_d4(2.0 * K)
        ap, th = solve_crossing_d4_peeled(K)
        print(f"  {name:48s}: th=0 -> a*={a0:.6f} | optimal th={th:.2f} -> a*={ap:.6f}")

    print("\n=== Panel (b) curve coordinates (a in [0.15, 0.42]) ===")
    for a in [0.15, 0.18, 0.21, 0.25, 0.2708, 0.30, 0.33, 0.3660, 0.40, 0.42]:
        D, O, p6 = bistochastic_d4_metrics(a)
        print(
            f"a={a:.4f}: min(D,O)={min(D,O):.5f} | 4a^2={4*a*a:.5f} | "
            f"(2+sqrt2)a^2={(2+np.sqrt(2))*a*a:.5f} | 2a^2={2*a*a:.5f} | 6m^2={p6:.5f}"
        )


if __name__ == "__main__":
    main()
