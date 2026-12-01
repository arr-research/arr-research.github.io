# Standalone Lean 4.36.0 Core (`WeightedHermitianSquareEnergyCore.lean`)

Standalone Mathlib-free Lean 4.36.0 formalization of the algebraic identities,
Cauchy-Schwarz edge-coupling inequalities, exact rational extremal family
`K_{m^4 + 1}(1, m/(m^2 + 1))`, odd-cycle cosine thresholds, and exact integer
certificates for **ARR-2026-5FEY5KS48Z86RRND** (*Exact Sharp Spanning-Tree and
Doubly Nonnegative Bounds for Weighted Hermitian Square Energy*).

## Verification Command

```bash
lean -DwarningAsError=true WeightedHermitianSquareEnergyCore.lean
```

## Audit Summary

- **Toolchain:** `leanprover/lean4:v4.36.0` (0 Mathlib imports)
- **Public theorems:** `15` (`12` universally quantified constructive scalar/algebraic theorems + `3` zero-axiom `decide` kernel certificates)
- **Axioms:** `0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool`
