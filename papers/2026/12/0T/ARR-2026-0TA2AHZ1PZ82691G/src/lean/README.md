# Standalone Constructive Lean 4.36.0 Core — Frontier F39 (`ARR-2026-0TA2AHZ1PZ82691G`)

- **File:** `SrgSedentarinessCore.lean`
- **Toolchain:** `leanprover/lean4:v4.36.0` (zero Mathlib dependencies)
- **Size:** 439 lines, 22,969 bytes
- **SHA-256:** `f9f7f356393c13a41e7b696439bf4f67094555bf64b586766e55808cea4fe1c0`
- **Build command:** `lean -DwarningAsError=true SrgSedentarinessCore.lean` (exit code 0, zero warnings)
- **Axiom profile (all 23 public theorems audited via `#print axioms`):**
  - 9 zero-axiom `rfl` kernel certificates (`cert_petersen`, `cert_petersen_comp`, `cert_paley9`, `cert_clebsch`, `cert_shrikhande`, `cert_paulus26`, `cert_schlafli`, `cert_cocktail_K3x2`, `cert_cocktail_K4x2_false`)
  - 14 `[propext, Quot.sound]` theorems (Diophantine classification of `A in {-2, -1}`, complementary trace rigidity `r + s = -1`, exact 1-parameter classification & 2-adic parity obstruction for Families IIIa/IIIb, integral conference margin `m^2 >= 2m + 3`, multipartite cocktail-party iff `m = 2`, cleared-denominator rational certificates for Family III and odd cocktail party, and sporadic non-Cayley SRGs Hoffman-Singleton / Higman-Sims / McLaughlin)
  - **0 `Classical.choice`**, **0 `sorryAx`**, **0 `Lean.ofReduceBool`**

## Scope Boundary
This standalone Lean 4.36.0 core mechanizes the algebraic, Diophantine, 2-adic parity, and cleared-denominator rational-inequality core of Theorems 1.1–1.3. Complex-analytic steps (algebraic integrality of unit-circle roots, Bézout unit-circle root construction, Kronecker density for non-square conference graphs, and trigonometric bounds on the unit circle) are proved in full detail in the manuscript prose and independently audited in `src/python/verify_srg_sedentariness.py`.
