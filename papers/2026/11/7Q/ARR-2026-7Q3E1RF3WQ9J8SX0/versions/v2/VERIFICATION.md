# Verification Summary — ARR-2026-7Q3E1RF3WQ9J8SX0 v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across 1,273 lines in `src/lean/GridNoGoV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 `partial`, 0 custom axioms (`AuditAxioms.lean`: 1 axiom-free + 19 standard `{propext, Classical.choice, Quot.sound}`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_nogo_v2.py` (3,286 AST nodes, 0 float/division violations) verifying 15 canonical graphs up to Grid(2,4) (L8) and 4 mirror-pairing unions G+G, checkerboard reserves h=1..6 + P5 counterexample, Coins-are-Lava linearity t=0..100, and B2CL gates.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + exact 20-theorem name-by-name axiom audit).
- **Verification Report SHA-256:** `d34063c51b16a35e810c398fc6155a9b095997c0240ab6ce064236d1eef75eaf`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/grid-nogo-combinatorial-certificates-v2.
