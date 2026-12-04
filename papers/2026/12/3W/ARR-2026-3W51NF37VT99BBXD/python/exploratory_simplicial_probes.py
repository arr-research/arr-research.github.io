"""Layer 4 strictly separated NumPy diagnostics for:
  'The Higher-Dimensional Signed and Hermitian Simplicial Brouwer Chasm'

Never cited as proof; reproduces Figure 1 (left: k = 2 three-tier slope hierarchy
across dimensions 2 <= r <= 30; right: Sylvester-Bush Hadamard surplus vs
asymptotic sqrt(k_d / 2) r) and Open Problem 3 PG(2, 3) / PG(2, 5) signed probes.
"""

from __future__ import annotations

import math
import numpy as np


def _pg2_incidence(q: int) -> np.ndarray:
    pts = []
    for x in range(q):
        for y in range(q):
            for z in range(q):
                if (x, y, z) == (0, 0, 0):
                    continue
                v = (x, y, z)
                for c in v:
                    if c != 0:
                        inv = pow(c, q - 2, q)
                        v = tuple((a * inv) % q for a in v)
                        break
                if v not in pts:
                    pts.append(v)
    m = len(pts)
    B = np.zeros((m, m))
    for i, p in enumerate(pts):
        for j, l in enumerate(pts):
            if (p[0] * l[0] + p[1] * l[1] + p[2] * l[2]) % q == 0:
                B[i, j] = 1.0
    return B


def main() -> None:
    print("=== FIGURE 1 LEFT: k = 2 EXCESS (S_2 - f_r) ACROSS DIMENSION r ON partial Delta^{r+1} ===")
    print("  r | Cone 2r+1 | 3-part Seidel (Z_2) | U_4 blowup (U(1)) | CS ceiling")
    for r in [2, 4, 6, 7, 10, 14, 16, 18, 22, 26, 30]:
        m = r + 2
        cone = 2 * r + 1
        best_seidel = -1e9
        for a in range(max(1, m // 3 - 1), min(m - 1, m // 3 + 2)):
            b = (m - a) // 2
            c = m - a - b
            Q = np.array([[a - 1, b, c], [a, b - 1, -c], [a, -b, c - 1]], dtype=float)
            s = np.sqrt([a, b, c])
            Qs = (s[:, None] * Q) / s[None, :]
            ev = np.sort(np.linalg.eigvalsh(Qs))[::-1]
            val = (r + 1 + ev[0]) + (r + 1 + ev[1]) - m
            best_seidel = max(best_seidel, val)
        u4_val = ((3.0 + math.sqrt(3.0)) / 2.0) * r + (math.sqrt(3.0) - 1.0)
        cs_val = 2 * (r + 1) + math.sqrt(2 * r * (r + 1)) - m
        print(f" {r:2d} | {cone:9d} | {best_seidel:19.4f} | {u4_val:17.4f} | {cs_val:10.4f}")

    print("\n=== FIGURE 1 RIGHT: SYLVESTER-BUSH HADAMARD W_{4^d} SURPLUS VS sqrt(k_d/2) ===")
    for d in [1, 2, 3, 4]:
        q = 2**d
        kd = q * (q + 1) // 2
        surplus = (q - 1) / 2.0
        asymp = math.sqrt(kd / 2.0)
        print(f"  d={d}, q={q:2d}, k_d={kd:3d}: Bush surplus=+{surplus:.4f} r | sqrt(k_d/2)={asymp:.4f} r")

    print("\n=== OPEN PROBLEM 3 PROBE: SIGNED PG(2, 3) AND PG(2, 5) HILL-CLIMBING ===")
    rng = np.random.default_rng(7)
    for q in (3, 5):
        B = _pg2_incidence(q)
        m = B.shape[0]
        inc = list(zip(*np.where(B > 0.5)))
        S = B * rng.choice([-1.0, 1.0], size=B.shape)
        ev = np.sort(np.linalg.eigvalsh(S @ S.T))[::-1]
        cv = float(ev[0] + ev[1] - m)
        for _ in range(300 if q == 3 else 150):
            i, j = inc[rng.integers(len(inc))]
            S[i, j] *= -1
            ev2 = np.sort(np.linalg.eigvalsh(S @ S.T))[::-1]
            v2 = float(ev2[0] + ev2[1] - m)
            if v2 >= cv:
                cv = v2
            else:
                S[i, j] *= -1
        print(f"  PG(2,{q}) r={q} m={m:2d}: cone 2r+1={2*q+1:2d} | signed hill-climb S_2 - m = {cv:.4f}")


if __name__ == "__main__":
    main()
