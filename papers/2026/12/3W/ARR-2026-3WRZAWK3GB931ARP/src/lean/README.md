# Lean 4.36.0 Constructive Core — Frontier F49 (`ARR-2026-3WRZAWK3GB931ARP`)

Standalone Mathlib-free Lean 4.36.0 mechanization of the cleared-denominator algebraic
identities, list Cauchy--Schwarz inequalities, and exact rational arithmetic brackets
supporting *Exact Universal Spectral Spread $\frac{1}{2}$ for Diameter-$2$ Graphs,
Spectral Concentration Circles, and Ky Fan Partial-Sum Laws for the Normalized Distance
Laplacian*.

## Verification Command

```bash
lean -DwarningAsError=true NDLSpreadAndKyFanCore.lean
```

## Audit Summary
- **Public theorems:** 10 (9 constructive `[propext, Quot.sound]` + 1 zero-axiom `decide` certificate)
- **Axioms:** 0 `Classical.choice`, 0 `sorryAx`, 0 `Lean.ofReduceBool`
- **Scope boundary:** Matrix/graph spectra, eigenvalue ordering, and finite-graph enumeration remain in prose and the AST-audited zero-float exact $\mathbb{Z}/\mathbb{Q}$ Python verifier `src/python/verify_ndl_spread.py`.
