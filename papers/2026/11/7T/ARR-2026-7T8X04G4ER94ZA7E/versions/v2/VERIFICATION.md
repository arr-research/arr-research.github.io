# Verification Summary — ARR-2026-7T8X04G4ER94ZA7E v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across `src/lean/VinogradovExtV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 `partial`, 0 custom axioms (`AuditAxioms.lean`: 5 `[propext, Quot.sound]` + 15 `[propext, Classical.choice, Quot.sound]`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_vinogradov_v2.py` (3,148 AST nodes, 0 violations) verifying J_{2,2} (9 primes + F_{25}), J_{3,3} (6 primes), higher moments, Legendre orthogonality (14 primes, 10,462 pairs), 57 Paley extractor trials up to F_{97}, and 108 exact-bigint Wan-Zhang checks.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + exact 20-theorem axiom audit).
- **Verification Report SHA-256:** `8d1085c07a5791b29f7a5feed1be1c54c5892b8ec4bb19928f8b6aa335d168ea`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/vinogradov-extractors-certificates-v2.
