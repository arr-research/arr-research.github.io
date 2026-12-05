# Verification Summary — ARR-2026-2CVQQQDQ0N9S3TDX v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across `src/lean/TrifferentV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 `partial`, 0 custom axioms (`AuditAxioms.lean`: 1 axiom-free + 3 `[propext]` + 16 `[propext, Classical.choice, Quot.sound]`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_trifferent_v2.py` (4,476 AST nodes, 0 violations) corroborating all optimal codes n=1..5, 17 subcodes, 5,184 AGL(1,9) distinct-pair transitions, 729 tetracode triples, 198 Turan values, 180 density tuples, 119 binomial inversions, and 120 exact-integer artanh tail brackets.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + exact 20-theorem axiom audit).
- **Verification Report SHA-256:** `f1f9a883cff94e344b9b4127a661b6470bea62354bc6e2eedb437bdbfa03a5ae`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/trifferent-codes-certificates-v2.
