# Verification Summary — ARR-2026-18H8TNNF498HXTTD v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across 1,287 lines in `src/lean/ConnSwitchV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 `partial`, 0 custom axioms (`AuditAxioms.lean`: 1 axiom-free + 3 `[propext, Quot.sound]` + 16 `[propext, Classical.choice, Quot.sound]`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_connswitch_v2.py` (5,453 AST nodes, 0 float/division violations) implementing exact integer Edmonds weighted matroid intersection with tight dual extraction across 9 named benchmarks + 20 deterministic stress trials (13,628 valid switch configurations exhaustively checked, 100% tight duals) and 10 complete-multipartite graphs.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + exact 20-theorem axiom audit).
- **Verification Report SHA-256:** `aaa1e46c2e694f7f1b569d4d1b9a8c92e7d89ab3e2a11beaa459e5bc7d385fbf`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/connectivity-switching-matroid-certificates-v2.
