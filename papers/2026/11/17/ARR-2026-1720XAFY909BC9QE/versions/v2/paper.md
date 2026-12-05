# Arbitrary-Dimension Ricochet Orthogonal Invariance, Full 3D-Bloch Koashi-Imoto Dichotomy, Sector Splitting, and Sharp Lemma 14 Rational Thresholds in Lean 4

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)  
**Record:** `ARR-2026-1720XAFY909BC9QE` v2 (Major Extended Edition; supersedes v1)  
**Date:** 2026-12-04

## Abstract

Version 2 delivers a standalone, zero-import exact-rational (`RatQ`) Lean 4.36.0 mechanization (`lean/KoashiImotoVisible.lean`, 29/29 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (`0/0/0`) exact-Q/Q[i] Python verifier (`src/verify_ki_visible_v2.py`, `4/4 pytest -W error`) accompanying Polloreno (arXiv:2611.33129). It establishes:

1. **Arbitrary-dimension Ricochet identity and two-copy orthogonal invariance (Theorems 2.1--2.2):** For every `D : Nat` and all `A, B : MatQ D`, `((A (x) B)|Omega_D>) = A * B^T`, yielding `(O (x) O)|Omega_D> = |Omega_D>` and `(sO (x) sO)|Omega_D> = |Omega_D>` (`s in {-1, +1}`) for every orthogonal `O O^T = I_D`.
2. **Full 3D-Bloch Q[i] qubit Koashi-Imoto dichotomy (Theorem 3.1):** Commutativity `[rho_0, rho_1] = 0 <-> r_0 x r_1 = 0`, purity `Tr(rho^2) = 1 <-> ||r||^2 = 1`, exact commutator Frobenius norm `Tr(-[rho_0, rho_1]^2) = (1/2)||r_0 x r_1||^2`, and zero-axiom Fig. 2(c) witness (`r = 4/5`, purity `41/50 < 1`, comm norm^2 `128/625 > 0`).
3. **Exact rational KI sector splitting and Corollary 11 distillation asymmetry (Theorem 3.2):** Arbitrary finite-sector splitting `(I_XJ + sum q_j F_j) - (I_XJ + sum q_j chi_j) = sum q_j (F_j - chi_j)` and `R_cr - chi = D_{X->E} - D_{E->X}`.
4. **Sharp Lemma 14 rational bounds and exact Collins crossing (Theorems 4.1--4.2):** For all `0 < p <= 1/64`, `b = 4p(1-p) <= 63/1024 < 1/16`, `a^3 = (1-2p)^3 >= 29791/32768 > 3/4`, exact four-block normalization, exact Collins crossing `(1/k)(1 + 10/k) = 2/k` at `k = 10` and `< 2/k <-> k >= 11`, and repaired rational `ln 2` lower-bound asymptotic witness (`ln k >= 96 * 2^140` for integer `k = ceil(exp(96 * 2^140))`).

See `paper.pdf` for complete definitions, proofs, tables, and the Explicit Verification Boundary.
