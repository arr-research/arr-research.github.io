# Verification Summary — ARR-2026-79CS7K6ZE58JYRQ7 v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across 1,628 lines in `src/lean/AlphaBetaContV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 `partial`, 0 custom axioms (`AuditAxioms.lean`: 14 strictly constructive in `⊆ {propext, Quot.sound}`, 6 adding only `Classical.choice`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_alphabeta_v2.py` (5,759 AST nodes, 0 float/division violations) verifying the 36->18 Wikipedia tree across 17 windows, 25 Knuth-Moore best/worst (b,d) pairs up to 15,625->249 leaves, 200 deterministic stress trees, and unambiguous early-win Tic-Tac-Toe (255,168->7,330 at ply 0; 21->7 at ply 5 [0,4,1,2,6]).
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + exact 20-theorem name-by-name axiom audit).
- **Verification Report SHA-256:** `e4e450461ca8a25575d368677eaaa49e8d9a67b4d98223b258077777cfb6811e`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/alphabeta-monadic-continuations-certificates-v2.
