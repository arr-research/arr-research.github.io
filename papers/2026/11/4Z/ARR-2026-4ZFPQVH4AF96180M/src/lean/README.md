# Standalone Lean 4.36.0 Core for Frontier F27 (`ARR-2026-4ZFPQVH4AF96180M`)

- **File:** `ProportionalBipartiteCore.lean` (384 lines, 15,814 bytes)
- **SHA-256:** `887efaf04bf259e88ad79b6f4297ee1058a3e55be104ba9fca3641890471999e`
- **Toolchain:** `leanprover/lean4:v4.36.0` (zero external dependencies, no Mathlib)
- **Compilation:** `lean -DwarningAsError=true src/lean/ProportionalBipartiteCore.lean` exits `0` with zero warnings and zero errors.
- **Exhaustive `#print axioms` Audit (31/31 public theorems):**
  - `0` zero-axiom theorems
  - `1` `[propext]`-only theorem (`ProportionalBipartite.k_mul_propLower_le_eta`)
  - `30` `[propext, Quot.sound]` theorems
  - `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`.
