# Exact All-Coupling Twisted Eguchi–Kawai Matrix Models and 't Hooft Twisted-Torus $\mathrm{SU}(N)$ Lattice Yang–Mills Theory: Closed-Form $2$D Partition Functions, Graph-Matching Enclosures, and Bakry–Émery Large-$N$ Factorization

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-7NCRCYCTE3805S20` (v1)  
**URL:** https://airr.science/papers/ARR-2026-7NCRCYCTE3805S20/

## Verification Summary

1. **140-digit zero-quadrature `mpmath.iv` certification (`src/python/certify_tek_bounds.py`):**
   - Computes 24 certified benchmarks across 2D, 3D, and 4D Twisted Eguchi–Kawai (TEK) matrix models and twisted-torus $\mathrm{SU}(N)$ lattice Yang–Mills theory:
     - **Table 1 (8 rows):** Exact closed-form 2D $\mathrm{SU}(2)$ TEK partition functions $Z_{\mathrm{TEK}}^{(2)}(\beta; 1) = (I_0(\beta) - e^{-\beta})/\beta$ (twisted) vs. $Z_{\mathrm{TEK}}^{(2)}(\beta; 0) = (e^\beta - I_0(\beta))/\beta$ (untwisted), proving $Z_{\mathrm{TEK}}^{(2)}(\beta; 1)/c_0(\beta) \to 1/2$ while $Z_{\mathrm{TEK}}^{(2)}(\beta; 0)/c_0(\beta) \sim \sqrt{\pi\beta/2} \to \infty$.
     - **Table 2 (8 rows):** All-coupling 3D & 4D $\mathrm{SU}(2)$ TEK free-energy enclosures via exact $K_d$ graph-matching Hölder upper bounds and exact Schur-lemma twist-eater Gibbs–Bogoliubov lower bounds.
     - **Table 3 (8 rows):** Non-asymptotic $O(1/N^2)$ Bakry–Émery large-$N$ factorization bounds across symmetric-twist gauge groups $N = m^2 \in \{4, 9, 16, 25\}$ in 3D and 4D, highlighting the exact factor-of-2 variance ratio ($M_2 = 8$ in single-site TEK vs. $M_2 = 4$ on $L \ge 2$ tori).
2. **Standalone zero-import, zero-axiom Lean 4.36.0 verifier (`src/lean/TekBoundsCerts.lean`):**
   - Compiles cleanly under `lean -DwarningAsError=true` with exit code `0`, `0` `sorry`, and `0` axioms across 5 theorems.
3. **Independent test suite (`tests/test_tek_bounds.py`):**
   - Independent 60-digit cross-checks of all 24 benchmarks plus exact JSON/Lean/LaTeX parity.
