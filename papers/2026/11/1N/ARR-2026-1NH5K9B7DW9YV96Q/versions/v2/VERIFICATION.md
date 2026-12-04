# Verification Summary — ARR-2026-1NH5K9B7DW9YV96Q v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 26 audited primary theorems across 2,115 lines in `src/lean/CartierLaurentV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 custom axioms (`AuditAxioms.lean`: 17 `{propext, Quot.sound}`, 9 `{propext, Classical.choice, Quot.sound}`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_cartier_v2.py` (4,327 AST nodes, 0 float/division violations) verifying 8 prime fields (p=2..23), Cartier exact sequence & pole contraction from N=100 across 6 primes, d x d matrix Cartier projection & residue-pin eigenvectors up to 8x8 over F_17, and 12 super-polynomial crossover thresholds.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + strict regex-parsed 17/9 axiom audit).
- **Verification Report SHA-256:** `bd17a54025d33b3dcc2f891e3dc51cd084906b5b957f12934b5a3c9961b6fc8c`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/cartier-laurent-residue-certificates-v2.
