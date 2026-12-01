# Standalone Lean 4.36.0 Core (`UniversalHermitianLaplacianEnergyCore.lean`)

Standalone Mathlib-free Lean 4.36.0 formalization of the projection diagonal
bound, exact density-canceling convex combinations, cubic dual-basin stability
factorizations, closed-form split/clique-isolates energies, quartic quadratic
($p = 2$) Laplacian energy identities, and zero-axiom finite-order separation
certificates for **ARR-2026-0YM7E8W5AE8DJ952** (*The Exact Universal Weighted
Hermitian Laplacian Energy Law 8/27 n^2, Dual-Basin Stability, and Three-Tier
Finite-Order Separation*).

## Verification Command

```bash
lean -DwarningAsError=true UniversalHermitianLaplacianEnergyCore.lean
```

## Audit Summary

- **Toolchain:** `leanprover/lean4:v4.36.0` (0 Mathlib imports)
- **Public theorems:** `16` (`12` universally quantified constructive scalar/polynomial theorems + `4` zero-axiom `decide` kernel certificates)
- **Axioms:** `0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool`
