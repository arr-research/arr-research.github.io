# Lean 4.36.0 Verification — Frontier F28 (`ARR-2026-5AHS2CYXRE85R99Z`)

- **File:** `CompatibleZeroSumEvenCore.lean`
- **Toolchain:** `leanprover/lean4:v4.36.0` (zero external imports, Mathlib-free)
- **Size:** `462` lines, `20,218` bytes
- **SHA-256:** `0cf867afcc1c3c16527429e10f094cb1cb23b298708262c630458eb1c36705ad`
- **Build Check:** `lean -DwarningAsError=true CompatibleZeroSumEvenCore.lean` -> exit `0` (0 warnings, 0 errors)
- **Public Theorems:** `28/28` strictly constructive public theorems in namespace `CompatibleZeroSumEven`:
  - `17` zero-axiom theorems (including `thm_K4_six_distinct`, `thm_K4_block_sums`, `four_block_coset_zero_sum`, `zsmulNat_add_neg_cancel`, the full `Z_2 × Z_4` partition/coverage/compatibility certificate `cert_Z2xZ4_h02_partition`, and cyclic-sum checks on `Z_4` and `Z_6`)
  - `2` `[propext]`-only theorems (`flipEdge_self`, `flipPath_telescopes`)
  - `9` `[propext, Quot.sound]` theorems (including `thm_q2_lift_zero_sum`, `sumRange_two_pow_mod`, `two_pow_dvd_of_dvd_mul_odd`, `thm_case1_fourblock_bound` proving `2 * 2^(d-2) ≤ m ∧ 2^(d-2) < m ∧ 2 ≤ m`, `thm_case4_a_exists_count`, `thm_q2_r_mod4_2_unique_involution`)
  - `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`
