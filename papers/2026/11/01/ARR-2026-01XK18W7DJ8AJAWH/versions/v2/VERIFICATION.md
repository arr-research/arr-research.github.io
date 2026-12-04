# Verification Summary — ARR-2026-01XK18W7DJ8AJAWH v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across 5,095 lines in `src/lean/CnotHardnessV2.lean`, zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 custom axioms (`AuditAxioms.lean`: 6 `{propext, Quot.sound}`, 14 `{propext, Classical.choice, Quot.sound}`).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_cnot_v2.py` (6,460 AST nodes, 0 float/division violations) verifying 9 Lemma 2 graphs up to `GL(176, 2)` (`G(C_5)`, 327 exact CNOT gates), 4 free-SWAP + clean-ancilla circuits, and 4 Lemma 3 Case-(a)/(b) recursive gate-elimination traces.
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (AST tamper rejection, Lemma 2 forgery rejection, `B_G` involution/synth corruption, free-SWAP/ancilla rules, Case-(a) & Case-(b) incomplete-circuit rejection, and live Lean 4.36.0 compile + regex-parsed 6/14 axiom audit).
- **Verification Report SHA-256:** `ce8a6a91b6ce19c38f6d8d51f4582e33f9ae2a12a0420b1b654faf5b8f5363c2`
- **GitHub CI (`v1.0.1`):** Green on `main` and `v1.0.1` at https://github.com/lluiseriksson/optimal-cnot-hardness-certificates-v2.
