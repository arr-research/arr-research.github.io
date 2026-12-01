# Lean 4.36.0 Auxiliary Core — `ARR-2026-3HT44ESVZY95ABR7`

- **File:** `SignedBrouwerExactExponentCore.lean`
- **Toolchain:** `leanprover/lean4:v4.36.0` (standalone, Mathlib-free)
- **Size:** `274` lines, `13,311` bytes
- **SHA-256:** `5d85f4988e65eb69b840eb77f18be56e5e62591db85f3a8fb5289fe3bcbf0db9`
- **Build command:** `lean -DwarningAsError=true SignedBrouwerExactExponentCore.lean` (exit code `0`)
- **Axiom audit (`#print axioms` across all `13` public theorems):**
  - `6` zero-axiom kernel certificates (`cert_sharp_rational_constants`, `cert_taylor_q3`, `cert_taylor_q5`, `cert_taylor_q7`, `cert_taylor_q9`, `cert_taylor_q11`)
  - `7` strictly constructive `[propext, Quot.sound]` theorems (`am_gm_nat`, `layer_cake_chebyshev_product`, `young_fourth_power_nat`, `signed_complete_excess_algebra`, `taylor_unitary_params`, `taylor_exact_excess`, `cauchy_deleted_taylor_excess`)
  - `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`.
