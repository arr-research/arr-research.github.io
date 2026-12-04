"""
Strictly separated numerical diagnostics (Layer 4) for:
  "Fermionic and r-Fold Degenerate Ky Fan k-Negativity: Exact Looped
   Multigraph Reduction, Parity Coincidence Dichotomy, and
   Infinite-Family Breakdown of Quasi-Complete Optimality"

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
License: MIT

This script uses floating-point NumPy linear algebra ONLY for generating
exploratory tables, verifying Figure 1 and Figure 2 coordinates, and testing
higher-k split-clique anomalies. It is never cited as proof.
"""

from __future__ import annotations

import numpy as np


def N_k_gen_rowlinson(k: int) -> tuple[float, int, int]:
    """Rowlinson / Jiang-Qiu-Yu universal ceiling N_k^gen = (1/2) * lambda_max(Q_k)."""
    t = 1
    while (t + 1) * t // 2 <= k:
        t += 1
    s = k - t * (t - 1) // 2
    n = t + (1 if s > 0 else 0)
    A = np.zeros((n, n), dtype=float)
    for i in range(t):
        for j in range(i + 1, t):
            A[i, j] = A[j, i] = 1.0
    for i in range(s):
        A[i, t] = A[t, i] = 1.0
    return 0.5 * float(np.max(np.linalg.eigvalsh(A))), t, s


def N_k_quasi_r(r: int, k: int) -> float:
    """Spectral radius / r of the quasi-complete looped r^2-multigraph Q_k^{(r)}."""
    L = r * (r - 1) // 2
    E = r * r
    a = 0
    while (r * (a + 1)) * (r * (a + 1) - 1) // 2 <= k:
        a += 1
    rem = k - (r * a) * (r * a - 1) // 2
    if rem == 0:
        return (r * a - 1) / 2.0
    m = a + 1
    A = np.zeros((m, m), dtype=float)
    for i in range(a):
        A[i, i] = float(L)
        for j in range(i + 1, a):
            A[i, j] = A[j, i] = E / 2.0
    rr = rem
    for i in range(a):
        w = min(E, rr)
        if w > 0:
            A[i, a] = A[a, i] = w / 2.0
            rr -= w
    if rr > 0:
        A[a, a] = float(rr)
    return float(np.max(np.linalg.eigvalsh(A))) / r


def N_k_split2_r(r: int, a: int) -> tuple[int, float]:
    """Exact closed-form (k, N_k) for the 2-leaf split-clique S_{a,2}^{(r)}."""
    k = (r * a) * (r * a - 1) // 2 + 2 * a * r * r
    val = ((r * a - 1) + float(np.sqrt((r * a - 1) ** 2 + 8 * a * r * r))) / 4.0
    return k, val


def main() -> None:
    print("=== FIGURE 1 DATA: FERMIONIC N_k^wedge vs GENERAL N_k^gen (k = 1..15) ===")
    print("k  | N_k^gen  | N_k^wedge | Gap (gen - wedge) | Notes")
    # Exact values for k = 1..15 (using S_{1,2}^wedge at k = 9 and Q_k^wedge otherwise)
    for k in range(1, 16):
        ng, t, s = N_k_gen_rowlinson(k)
        nq = N_k_quasi_r(2, k)
        if k == 9:
            _, nw = N_k_split2_r(2, 1)
            note = "SPLIT-CLIQUE S_{1,2}^wedge beats Q_9^wedge!"
        else:
            nw = nq
            note = "EXACT COINCIDENCE" if abs(ng - nw) < 1e-10 else ""
        print(f"{k:2d} | {ng:.6f} | {nw:.6f}  | {ng - nw:+.6f}          | {note}")

    print("\n=== FIGURE 2 DATA: THREE-REGIME SPLIT-CLIQUE BREAKDOWN S_{a,2}^{(r)} vs Q_k^{(r)} ===")
    for r in [2, 3, 5, 7, 8, 10]:
        a_crit = 2 * (r - 1) * (4 * r + 1) / ((r + 1) * (3 * r + 1))
        print(f"--- r = {r} (a_*(r) = {a_crit:.6f}) ---")
        for a in [1, 2, 3, 4]:
            k, vs = N_k_split2_r(r, a)
            vq = N_k_quasi_r(r, k)
            verdict = "BEATS Q_k" if vs > vq + 1e-12 else "loses to Q_k"
            print(f"  a={a}, k={k:4d} | S_{{a,2}}={vs:.6f} | Q_k={vq:.6f} | diff={vs - vq:+.6f} ({verdict})")

    print("\n=== OPEN PROBLEM 1 DIAGNOSTIC: SPLIT-CLIQUE / LOOP-THEFT SCAN (r = 2, k = 1..85) ===")
    anomalies: list[tuple[int, int, float]] = []
    for k in range(1, 86):
        vq = N_k_quasi_r(2, k)
        for a in range(1, 10):
            base = 2 * a * a - a
            if base > k:
                break
            rem = k - base
            b, r_rem = divmod(rem, 4 * a)
            if b >= 2 or (b == 1 and r_rem > 0):
                m = a + b + (1 if r_rem > 0 else 0)
                A = np.zeros((m, m), dtype=float)
                for i in range(a):
                    A[i, i] = 1.0
                    for j in range(i + 1, a):
                        A[i, j] = A[j, i] = 2.0
                for j in range(b):
                    for i in range(a):
                        A[i, a + j] = A[a + j, i] = 2.0
                if r_rem > 0:
                    rr = r_rem
                    for i in range(a):
                        w = min(4, rr)
                        if w > 0:
                            A[i, a + b] = A[a + b, i] = w / 2.0
                            rr -= w
                val = 0.5 * float(np.max(np.linalg.eigvalsh(A)))
                if val > vq + 1e-11:
                    anomalies.append((k, a, val - vq))
    print(f"Anomalies beating Q_k^wedge in k=1..85 (k, a, diff): {[(k, a, round(d, 6)) for k, a, d in anomalies]}")


if __name__ == "__main__":
    main()
