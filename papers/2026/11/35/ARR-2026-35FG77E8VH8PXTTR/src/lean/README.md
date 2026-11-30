# Lean 4.36.0 Verification — Frontier F26 (`ARR-2026-35FG77E8VH8PXTTR`)

- **File:** `CriticalSparseQ2Core.lean`
- **Toolchain:** `leanprover/lean4:v4.36.0` (zero external imports, Mathlib-free)
- **Size:** `665` lines, `30,896` bytes
- **SHA-256:** `325f3f7201b2203ff692fdbea8f47d282523242295314075e6b05136d7a728e8`
- **Build Check:** `lean -DwarningAsError=true CriticalSparseQ2Core.lean` -> exit `0` (0 warnings, 0 errors)
- **Public Theorems:** `25/25` strictly constructive public theorems in namespace `CriticalSparseQ2`:
  - `3` zero-axiom theorems (`intSum_congr`, `intSum_zero`, `lemma_2_2_clique_exception_n5`)
  - `3` `[propext]`-only theorems (`intSum_mul_left`, `intSum_mul_right`, `lemma_2_1_scaledInv_symm`)
  - `19` `[propext, Quot.sound]` theorems (including the full 9-entry cleared-denominator 3×3 matrix congruence `lemma_2_4_rank2_drop_identity` and 2D kernel equation `lemma_2_4_rank2_kernel`)
  - `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`
