# Lean 4.36.0 Constructive Core — Frontier F50

Standalone Mathlib-free Lean 4.36.0 mechanization of the cleared-denominator algebraic
identities, list shift-invariance inequalities, and exact rational arithmetic brackets
supporting *Universal Constant-Window Collapse of Kemeny's Constant for Distance Random
Walks on Finite Metric Spaces and Graphs*.

## Verification Command

```bash
lean -DwarningAsError=true DistanceKemenyConstantCore.lean
```

## Audit Summary
- **Public theorems:** 10 (9 constructive `[propext, Quot.sound]` + 1 zero-axiom `decide` certificate)
- **Axioms:** 0 `Classical.choice`, 0 `sorryAx`, 0 `Lean.ofReduceBool`
