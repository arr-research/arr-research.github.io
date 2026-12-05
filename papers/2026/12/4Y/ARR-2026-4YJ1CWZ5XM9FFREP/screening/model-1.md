# Independent Blind Peer Review Report: `ARR-2026-4YJ1CWZ5XM9FFREP` (v1)

- **Protocol:** `ARR-ASSESS-1.0` / `ARR-CALIB-2026`
- **Evaluator:** `Google / hydrogen`
- **Canonical Stamped PDF (`v1.0.1`):** `paper.pdf` (`424725` bytes, SHA-256 `8012d7d67f400d86051ab2bce1f026cd95f252f67a2a7c4e677faede5d515789`)
- **Repository:** `https://github.com/lluiseriksson/hypercube-vertex-q4` (`v1.0.1`, commit `19e28c3e20627e4c9cccabf3d339ec745cd63503`)
- **Final Verdict:** **Accept** — **8.0 / 10.0** (`overall_stars`: **8**, `0` unresolved material objections)

## Summary of Contribution

This paper establishes the first direct flag-algebra lower bound on the 4-cube hitting-set density $\gamma_4 = 1 - \pi_v(Q_4)$ in the $n$-dimensional hypercube $Q_n$, proving the exact rational bounds
$$\pi_v(Q_4) \le \frac{2{,}175{,}888{,}163}{2{,}560{,}000{,}000} = 0.849956313671875 < \frac{17}{20}, \qquad \gamma_4 \ge \frac{384{,}111{,}837}{2{,}560{,}000{,}000} = 0.150043686328125 > \frac{3}{20}.$$
This surpasses both Rahil Baber's (2012) projection bound ($0.1155$) and the unproved $1/8$ projection barrier from $\gamma_3 = 1/4$, closing over $40.88\%$ of the gap to $1/5$ in the Ellis--Ivan--Leader (2024, 2025) $d \in \{3,4,5\}$ frontier, while unconditionally yielding an explicit all-$n$ finite envelope $B_4(n)$ with five sharp crossovers ($n \ge 40, 59, 94, 128, 70{,}939$), $\gamma_5 > 3/40$, a $771$-dimension beat over Alon--Krech--Szab\'o ($4 \le d \le 774$), and improved bounds for Nagy--Patk\'os (2026) Boolean-lattice chain covers and Alon (2024) $(4,15)$-erasure list-decodable binary codes.

## Independent Audit & Verification

1. **Exhaustiveness & Symmetry:** Independent brute-force checking across all $649 \times 256 = 166{,}144$ Case-1 candidates confirmed 0 mismatches (`164,460` valid $Q_4$-free reps); exact $B_4$- and $B_5$-invariance and byte-LUT equivalence against a naive brute-force evaluator on sampled reps and all 6 maximizers (`52,221,315,912`) passed with 0 discrepancies.
2. **Finite-$n$ Residuals & Exact Benchmarks:** All four residual denominators ($48 S^2 (n-3)$, $12 S^2 (n-3)$, $384 S^2 (n-4)$, $4 S^2 (n-2)(n-3)$) and all five shifted-cubic positive dominations were independently re-derived; independent branch-and-bound confirmed $g(6,4) \ge 6$ (hence $g(6,4) = 6$ exactly).
3. **Dual Zero-Float Python & Lean 4.31.0:** Both `verify_zero_float.py` (6/6 PASS, ~1 s) and `verify_cross_and_invariance.py` (5/5 PASS, <1 s) passed with zero `int/int` float divisions and verbatim exact `Fraction` `LHS == RHS` SOS identities on $Q_5$ and $Q_6$. Lean 4.31.0 compiled with 0 `sorry`/`admit`/`native_decide`, standard axioms only (`[]` on `witnessQ5_Q4_free`/`witnessQ6_Q4_free`), and honest scope delineation in Section 6.

## Round-2 Confirmation Addendum (`v1.0.1`)

All Round-1 minor prose, bibliographic, and portability items were verified directly on the re-stamped `v1.0.1` PDF (`8012d7d67f400d86051ab2bce1f026cd95f252f67a2a7c4e677faede5d515789`):
- Page 6 now prints the exact value $776^5 = 281{,}389{,}965{,}541{,}376 < 281{,}474{,}976{,}710{,}656 = 2^{48}$.
- Reference [6] renders uppercase $\pi_v(Q_3)$ and $Q_5$; Reference [5] cites *SIAM J. Discrete Math.* 39(2), 2025 (`doi:10.1137/24M1710413`); Reference [10] cites `arXiv:2606.29385`.
- `scripts/solve_cert_q4.py` uses a portable relative path; all 15 `MANIFEST.sha256` entries match; both zero-float verifiers re-verified cleanly.

**Final Calibrated Score:** **8.0 / 10.0** (`8 stars`, **Accept**, `0` unresolved material objections).
