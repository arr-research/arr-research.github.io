# Standalone Lean 4.36.0 Core — Frontier F33 (`ARR-2026-4A0ZVFDF8H8MWA0S`)

- File: `GoodSlopesFiniteRingsCore.lean` (`439` lines, `19,188` bytes)
- SHA-256: `ff647856e2eb0478348b9e8d579559422c7da5d25c6a4024cc38071551637fbb`
- Toolchain: `leanprover/lean4:v4.36.0` (Mathlib-free, standalone)
- Compilation command: `lean -DwarningAsError=true GoodSlopesFiniteRingsCore.lean` (exit 0)
- Audited axiom footprint across all `17` public theorems:
  - `7` zero-axiom theorems (`thm_coprime_product_bound` and all `6` concrete finite-ring certificates `cert_F2_dual_swap_clique2`, `cert_F3_dual_swap_clique3`, `cert_F2_eps3_shift_clique2`, `cert_F2_xy_nonchain_shift_clique2`, `cert_F4_x_F2_super_totient_5`, `cert_F3_x_F3_super_totient_7`, each checking `listNodup`),
  - `4` `[propext]` theorems,
  - `6` `[propext, Quot.sound]` theorems,
  - `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`.
