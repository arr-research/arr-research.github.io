# Lean 4.36.0 Verification — Frontier F29 (`ARR-2026-5CHB287HSE8VCSWD`)

- **File:** `ExactProportionalK2mCore.lean`
- **Toolchain:** `leanprover/lean4:v4.36.0` (zero external imports, Mathlib-free)
- **Size:** `357` lines, `16,456` bytes
- **SHA-256:** `f51775325056e23da054c2d487d39b69128c0cd0929c0d785cfd814fec091819`
- **Build Check:** `lean -DwarningAsError=true ExactProportionalK2mCore.lean` -> exit `0` (0 warnings, 0 errors)
- **Public Theorems:** `26/26` strictly constructive public theorems in namespace `ExactProportionalK2m`:
  - `1` zero-axiom theorem (`thm_gap_vs_mhss2021`)
  - `0` `[propext]`-only theorems
  - `25` `[propext, Quot.sound]` theorems (pure constructive `Nat` division/inequality/parity proofs via `omega`)
  - `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`
