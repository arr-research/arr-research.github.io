# Verification Summary — ARR-2026-4D35ZWFDEB96WSSE v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across 1,146 lines in `src/lean/SunflowerBehrendV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 custom axioms (`AuditAxioms.lean`: 3 `{propext}`, 10 `{propext, Quot.sound}`, 7 `{propext, Classical.choice, Quot.sound}`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_sunflower_v2.py` (2,359 AST nodes, 0 float/division violations) verifying 6 exact Behrend 3-AP-free shells in Z^m and base-(2d-1) Z, the 2D counterexample proving necessity of ||u||_2^2 = R, F_tri^(x t) (t=1..4 up to 81 sets), K_4^(x 2) (36 sets, 58,905 4-tuples verified 4-sunflower-free), 336 XOR head-tail checks, and exact 56 / 384 / 44,928 two-head IE false-tie cancellations.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + 20-theorem axiom audit).
- **Verification Report SHA-256:** `0310a4f0d1674d62b2b95f9d92f408ca1d95f164b137efa73ff312a20346484e`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/sunflower-behrend-certificates-v2.
