# ARR-2026-0M50Y891ZT9MZR7P (v1)

**Title:** Backward Heat-Flow Collapse Times of Real-Rooted Polynomials: Universal Gap-Fisher-Variance Hierarchies, Exact Dyson-Stieltjes Trace Laws, Hermite Phase Transitions, and Hard-Edge Entire-Function Scaling  
**Author:** Lluis Eriksson (ORCID: 0009-0006-7494-9040)  
**Canonical Manuscript:** `paper.pdf` (21 pages, SHA-256: `57031af878ee98d72190970c915df0d5564bae06f9d7d7fc9a0c754407d7b34c`)  
**Verification Repository:** https://github.com/lluiseriksson/polynomial-heat-collapse (`v1.0.1`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorems 2.2 & 3.1 (universal sandwich, Dyson-Stieltjes algebra, Costa concavity):** Commutator collapse max rel err `5.01e-16`; critical-point orthogonality max rel err `4.80e-12`; `Tr(L^2) = 2 Tr(BL)` and `||L-B||_F = ||B||_F` max rel err `3.60e-16` / `3.75e-16`; exact dissipation `S_2` trace and quartic-sum laws max rel err `1.27e-15` / `8.92e-16`.
- **Theorem 4.1 (exact cubic & symmetric quartic Hermite phase transition):** Cubic max err `1.22e-15` (`tau_*`) and `2.66e-15` (`Phi_3`); symmetric quartic max err `<= 8.88e-16` away from 4-fold Hermite degeneracy (`3.76e-9` at `b/a = sqrt(3)+sqrt(2)`).
- **Theorem 5.1 (ultraspherical Jacobi closed forms & hard-edge entire-function scaling):** Closed-form `Phi_d` and `sigma^2/(d-1)` max rel err `5.41e-16` / `3.75e-16` across `alpha in {-1/2, 0, 1/2, 1, 2}`; 40-digit `mpmath.iv` interval-arithmetic Laguerre certificates (remainder bounds `< 10^{-100}`) certify `L_{-1/2}(18.5; 26.0) < -3.15e-5`, `L_0(26.67; 42.0) < -1.64e-5`, `L_{1/2}(36.67; 61.0) < -2.12e-6`.
- **Automated test suite:** `3/3` pytest modules passing in `tests/test_polynomial_heat_collapse.py`.
