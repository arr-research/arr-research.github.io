"""
Strictly separated numerical diagnostics (Layer 4) for:
  "Kloosterman Magic States, Exact Discrete Wigner Negativity Bounds,
   and Affine Blocking-Set Obstructions in Odd Prime Dimensions"

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
License: MIT

Uses floating-point NumPy ONLY to reproduce Figure 1 and Figure 2 coordinates
and compare Kloosterman magic states |chi_p>, principal-character states |1_p>,
elementary Hölder/Weil lower bounds, Haar-random benchmarks, and Sato-Tate limit.
Never cited as proof.
"""

from __future__ import annotations

import numpy as np


def kloosterman_sum(p: int, c: int) -> float:
    """Real-valued Kloosterman sum K_p(c) = sum_{u=1}^{p-1} exp(-2*pi*i*c*(u+u^{-1})/p)."""
    u = np.arange(1, p, dtype=int)
    u_inv = np.array([pow(int(x), p - 2, p) for x in u], dtype=int)
    phases = (-c * (u + u_inv)) % p
    return float(np.sum(np.cos(2.0 * np.pi * phases / p)))


def main() -> None:
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 47, 71, 101, 151, 199]
    sato_tate = 8.0 / (3.0 * np.pi)
    haar_lim = np.sqrt(2.0 / np.pi)
    print(f"=== FIGURE 1 DATA: ||W_{{|chi_p>}}||_1 / sqrt(p) vs SATO-TATE ({sato_tate:.6f}) & HAAR ({haar_lim:.6f}) ===")
    print("  p | ||W_chi||_1/sqrt(p) | Holder/sqrt(p) | Weil/sqrt(p) | ||W_1||_1 | #neg(chi)/p^2")
    for p in primes:
        ks = [kloosterman_sum(p, c) for c in range(1, p)]
        l1_chi = 3.0 / p + sum(abs(x) for x in ks) / p
        m2 = p * p - 2 * p - 1
        m4_ub = 4 * p**3 - 6 * p**2 - 6 * p - 2
        holder = 3.0 / p + (m2**1.5) / (p * np.sqrt(m4_ub))
        weil = 3.0 / p + m2 / (2.0 * p**1.5)
        l1_one = (
            1.0 / p
            + (p - 1) / (p * (p - 1))
            + (p - 1) * (p - 2) / (p * (p - 1))
            + (1.0 / p) * sum(abs(2.0 * np.cos(4.0 * np.pi * c / p)) for c in range(1, p))
        )
        eps = 1 if p % 4 == 1 else -1
        n_neg_c = sum(1 for x in ks if eps * x < -1e-10)
        n_neg = (1 if eps < 0 else 2 * (p - 1)) + (p - 1) * n_neg_c
        print(
            f"{p:3d} | {l1_chi/np.sqrt(p):19.6f} | {holder/np.sqrt(p):14.6f} | "
            f"{weil/np.sqrt(p):12.6f} | {l1_one:9.6f} | {n_neg/(p*p):.4f}"
        )

    print("\n=== FIGURE 2 DATA: QUTRIT (d=3) EXACT SUBSET CEILING vs CAUCHY-SCHWARZ BOUND ===")
    d = 3
    exact_d3 = {
        1: 1.0 / 3.0,
        2: 1.0 / 3.0,
        3: (2.0 * np.cos(np.pi / 9.0) - 1.0) / 3.0,
        4: (np.sqrt(3.0) - 1.0) / 3.0,
        5: (np.sqrt(13.0) - 3.0) / 6.0,
        6: 0.0,
    }
    for k in range(1, 7):
        cs = (-k + np.sqrt(k * (d - 1) * (d * d - k))) / (d * d)
        print(f"k={k}: Lambda_k(3)={exact_d3[k]:.6f} | CS_k(3)={cs:.6f} | k/3={k/3:.6f}")


if __name__ == "__main__":
    main()
