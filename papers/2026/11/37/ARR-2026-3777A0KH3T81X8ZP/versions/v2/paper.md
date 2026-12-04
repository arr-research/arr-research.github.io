# Superadditivity Obstructions, Unbounded Non-Crossing Bipartition Failure, and Decomposable-Semiring Mechanization of Strassen Asymptotic Spectrum Interpolation

**Author:** Lluis Eriksson (Independent Researcher, Ostersund, Sweden, `editor@airr.science`)  
**Record:** `ARR-2026-3777A0KH3T81X8ZP` (`v2`, supersedes `v1`)  
**Date:** 2026-12-04  

## Abstract
Version 2 retracts Version 1's erroneous claim that the unregularized flattening-rank geometric mean `w_theta(T) = prod_j rk_j(T)^{theta_j}` lies in Strassen's asymptotic spectrum `Delta(T_3)`, repairs all scalar-only Lean and `vartheta(C_7)` boundary overclaims, and establishes:

1. **Abstract Decomposable-Semiring & Real-Matrix Mechanization (Theorems 2.1-2.2):** Standalone zero-import Lean 4.36.0 (`lean/StrassenSpectrumObstruction.lean`, 12 public theorems, 0 sorry, 0 warnings, 0 custom axioms; 11/12 theorems avoid Classical.choice) proving submultiplicativity and subadditivity of `A`-decomposition length, universal spectral-point domination of Vrana-Zuiddam restriction candidates, and arbitrary-ring finite-matrix direct-sum and Kronecker rank factorizations.
2. **Exact Superadditivity Dichotomy & Unbounded Cubic Divergence (Theorem 3.1):** Strict superadditivity `w_theta(T_1 (+) T_2) > w_theta(T_1) + w_theta(T_2)` iff restricted flattening-rank vectors are non-proportional, and unbounded divergence `w(T_m) / F_w(T_m) = (2m+1) / (3 m^{2/3}) -> infty` on `T_m = <m,1,1> (+) <1,m,1> (+) <1,1,m>` governed by `(2m+1)^3 - 27m^2 = (m-1)^2(8m+1) > 0`.
3. **All-r, All-t in (0,1), All-k >= 5 Unbounded B-Goodness Failure (Theorem 4.2):** Explicit `S_3 wr S_r`-invariant irreducible family `a^(2r) = a_1^(2r) + a_2^(2r) in B` with disjoint-support bipartition ranks `(2r+1, 2r+1)` vs `(1, 2r)` and `(2r, 1)`, strictly violating B-goodness at every `t in (0, 1)` via `(2r+1) - (2r)^t - (2r)^{1-t} = ((2r)^t - 1)((2r)^{1-t} - 1) > 0` with unbounded ratio `~ (2r)^{min(t, 1-t)} -> infty`.
4. **12-Digit Root-Free Chebyshev Bracket for `vartheta(C_7)` & W_3 Witness (Theorem 5.1):** Exact rational enclosure of width `< 2e-12` on `8t^3 - 4t^2 - 4t + 1` plus exact `Z[omega]` / `Q` Python suite (`src/verify_strassen_v2.py`, AST 0/0/0, `4/4 pytest -W error`).
