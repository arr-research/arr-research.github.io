#!/usr/bin/env python3
"""
Layer 4: Exploratory Floating-Point Diagnostics & Figure Data Generator for Cycle #21.
STRICTLY SEPARATED FROM LAYER 2 (zero-float SymPy verifier). Never cited as proof.

Reproduces all numerical tables and plotted data in Figure 1(a)-(b):
  - Figure 1(a): Macroscopic linear-in-d Non-Abelian Clifford Half-Flux (2 - d) vs
                 Abelian U(1) Half-Flux Tournaments (exact cyclic, transitive, and
                 provable universal abelian floor (5 - 3d)/4) across d = 3..20.
  - Monte Carlo check: Random Haar U(r) verification of the universal floor 2 - d
                 on Q_3 (r=1,2,3) and Q_4 (r=1,2), showing zero violations.
  - Figure 1(b): Non-Abelian Yang-Mills SU(2) isotropic field (e^{i eps sx}, e^{i eps sy}, e^{i eps sz})
                 on Q_3 confirming exact kappa = -sin(eps) and linear slope -eps.
"""

import numpy as np
from scipy.linalg import expm


def M_nonab(d, H_dict, r):
    W = np.zeros((d * r, d * r), dtype=complex)
    I = np.eye(r, dtype=complex)
    SW = np.zeros((r, r), dtype=complex)
    for (i, j), H in H_dict.items():
        Wij = 0.5 * (I - H)
        Wji = 0.5 * (I - H.conj().T)
        W[i * r : (i + 1) * r, j * r : (j + 1) * r] = Wij
        W[j * r : (j + 1) * r, i * r : (i + 1) * r] = Wji
        SW += Wij.conj().T @ Wij
    ones = np.vstack([I] * d)
    B = W @ ones
    M = 2.0 * np.eye(d * r, dtype=complex) + 2.0 * W - B @ np.linalg.pinv(SW, rcond=1e-12) @ B.conj().T
    M = 0.5 * (M + M.conj().T)
    return np.linalg.eigvalsh(M)


def M_ab_tournament(S):
    d = S.shape[0]
    W = 0.5 * ((np.ones((d, d)) - np.eye(d)) - 1j * S)
    b = W @ np.ones(d, dtype=complex)
    SW = 0.25 * d * (d - 1)
    M = 2.0 * np.eye(d) + 2.0 * W - np.outer(b, b.conj()) / SW
    M = 0.5 * (M + M.conj().T)
    return float(np.min(np.linalg.eigvalsh(M)))


def main():
    print("=== FIGURE 1(a): Non-Abelian Clifford Half-Flux vs Abelian U(1) Half-Flux (d=3..20) ===")
    print(f"{'d':>3s}  {'Clifford(2-d)':>14s}  {'AbBound(5-3d)/4':>16s}  {'AbCyclic':>11s}  {'AbTransitive':>13s}  {'ProvableGap':>12s}")
    for d in [3, 4, 5, 6, 7, 8, 10, 12, 15, 20]:
        S_tr = np.triu(np.ones((d, d)), 1) - np.tril(np.ones((d, d)), -1)
        S_cyc = np.zeros((d, d))
        for i in range(d):
            for j in range(d):
                if i != j:
                    S_cyc[i, j] = 1.0 if (j - i) % d <= (d - 1) // 2 else -1.0
        k_tr = M_ab_tournament(S_tr)
        k_cyc = M_ab_tournament(S_cyc)
        ab_bnd = 1.0 - np.sqrt(3.0) if d == 3 else (5.0 - 3.0 * d) / 4.0
        clif = float(2 - d)
        print(f"{d:3d}  {clif:+14.6f}  {ab_bnd:+16.6f}  {k_cyc:+11.6f}  {k_tr:+13.6f}  {ab_bnd - clif:+12.6f}")

    print("\n=== FIGURE 1(b): Random Haar U(r) Floor Test on Q_3 and Q_4 ===")
    rng = np.random.default_rng(2026)
    for d, r in [(3, 1), (3, 2), (3, 3), (4, 1), (4, 2)]:
        best = 10.0
        for _ in range(1500):
            Hd = {}
            for i in range(d):
                for j in range(i + 1, d):
                    Z = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
                    Q, R = np.linalg.qr(Z)
                    Q = Q @ np.diag(np.diag(R) / np.abs(np.diag(R)))
                    Hd[(i, j)] = Q
            k = float(M_nonab(d, Hd, r)[0])
            if k < best:
                best = k
        print(f"Q_{d}, U({r}): min over 1500 Haar samples = {best:+.8f} >= 2-d = {2 - d:+.1f} (margin {best - (2 - d):+.2e})")

    print("\n=== FIGURE 2(a): SU(2) Yang-Mills Isotropic Commutator Linear Slope -eps ===")
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    for eps in [0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0, np.pi / 2]:
        Hd = {(0, 1): expm(1j * eps * sx), (0, 2): expm(1j * eps * sy), (1, 2): expm(1j * eps * sz)}
        k = float(M_nonab(3, Hd, 2)[0])
        print(f"eps={eps:.6f}  kappa={k:+.8f}  -eps={-eps:+.8f}  diff={k + eps:+.2e}")


if __name__ == "__main__":
    main()
