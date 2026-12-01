# Standalone Lean 4.36.0 Core (`ExactSignedHermitianBrouwerCore.lean`)

This directory contains the standalone, Mathlib-free Lean 4.36.0 mechanization of the
algebraic identities, pointwise inequalities, blowup spectrum/excess identities,
vertex-deletion algebra, and exact rational numerical certificates for
**ARR-2026-5KKKR2GY2E9MZT2S** (*The Exact Universal Signed and Hermitian Brouwer Constant $3/2^{7/3}$*).

## Verification Command

```bash
lean -DwarningAsError=true ExactSignedHermitianBrouwerCore.lean
```

## Audit Summary

- **Toolchain:** `leanprover/lean4:v4.36.0` (0 Mathlib imports)
- **Public theorems:** `15` (`11` universally quantified constructive theorems + `4` zero-axiom `decide` kernel certificates)
- **Axioms:** `0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool` (only `[propext, Quot.sound]` or zero axioms)
