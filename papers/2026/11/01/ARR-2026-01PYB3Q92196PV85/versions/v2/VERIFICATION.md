# Verification Summary — ARR-2026-01PYB3Q92196PV85 v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across 2,200 lines in `src/lean/EdgeReconV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 custom axioms (`AuditAxioms.lean`: 12 `{propext, Quot.sound}`, 8 `{propext, Classical.choice, Quot.sound}`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_edge_recon_v2.py` (2,720 AST nodes, 0 float/division violations) verifying 7 dense graphs up to 6!=720 permutations and 2^10=1,024 inclusion-exclusion subsets, the n=4, m=3 sharpness pair (K_{1,3} vs K_3 + K_1), and 20 exact prime Legendre factorial valuations up to 100!.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + exact 20-theorem name-by-name axiom set verification).
- **Verification Report SHA-256:** `b2e91dbfa127e5ddcc25924190e77317e5804046826f260a295ac1c098cfe75d`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/edge-reconstruction-certificates-v2.
