# Standalone Constructive Lean 4.36.0 Core — Frontier F30 (`ARR-2026-54S4DN3GFX947RB8`)

- **File:** `VariableEvenCompatibleZeroSumCore.lean`
- **Size:** 365 lines, 16,800 bytes
- **SHA-256:** `4d1abfdfad2f5b82ff444045884be9f4a5e35f01f23d3293b29a768975baaee2`
- **Toolchain:** Lean 4.36.0 (Mathlib-free, zero external imports)
- **Compilation:** `lean -DwarningAsError=true VariableEvenCompatibleZeroSumCore.lean` (exit code 0, zero warnings)
- **Public theorem axiom audit (`31/31` strictly constructive):**
  - `9` zero-axiom theorems (`elem2_add_zero`, `thm_elem_abelian_n_minus_2_barrier`, `thm_case1_Fu_zero_sum`, `thm_case1_neg_Fu_zero_sum`, `elem2_coset_pair_sum`, `thm_case3_66_split_part1`, `thm_case3_66_split_part2`, `cert_Z8_total_sum_nonzero`, `cert_Z2xZ2xZ4_h010_6_6_4_partition`)
  - `1` `[propext]`-only theorem (`cert_Z2_3_no_size6_zerosum`)
  - `21` `[propext, Quot.sound]` theorems (Case 1, Case 2 quota/good-orbit bounds, and Case 3 Hall Min-Cut inequalities)
  - `0` uses of `Classical.choice`, `0` uses of `sorryAx`, `0` uses of `Lean.ofReduceBool`
