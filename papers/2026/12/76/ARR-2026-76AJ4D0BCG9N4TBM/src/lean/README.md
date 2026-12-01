# Constructive Lean 4.36.0 Core — Frontier F48 (`ARR-2026-76AJ4D0BCG9N4TBM`)

- **File:** `NormalizedDistanceLaplacianEnergyCore.lean` (481 lines, standalone, zero Mathlib dependencies)
- **Toolchain:** `leanprover/lean4:v4.36.0`
- **Verification command:**
  ```bash
  lean -DwarningAsError=true NormalizedDistanceLaplacianEnergyCore.lean
  ```
- **Axiom profile (audited via `#print axioms` on all 14 public theorems):**
  - 12 constructive theorems depending only on `[propext]` or `[propext, Quot.sound]`
  - 2 zero-axiom kernel `decide` certificates (`cert_sp4_3_exact_energy_bounds`, `cert_phase_transition_and_finite_n_exact`)
  - **0 `Classical.choice`**, **0 `sorryAx`**, **0 `Lean.ofReduceBool`**
