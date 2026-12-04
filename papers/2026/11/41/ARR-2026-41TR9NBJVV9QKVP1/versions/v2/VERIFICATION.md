# Verification Summary — ARR-2026-41TR9NBJVV9QKVP1 v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 24 audited primary theorems (60 total declarations across 1,349 lines in `src/lean/FairDivisionMMSV2.lean`), zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 custom axioms (`AuditAxioms.lean`: 16 `{propext, Quot.sound}`, 8 `{propext, Classical.choice, Quot.sound}`).
- **Zero-Float AST-Audited Verifier & BnB Proof-Tree Certifier:** `src/python/verify_mms_v2.py` (4,749 AST nodes, 0 float/division violations) certifying 6 goods instances (5 strictly non-tight, up to 46,790 verified BnB nodes), 4 chores instances (3 strictly non-tight), end-to-end 1/2-MMS bag-filling & ordered-instance lifting up to `(n=100, m=1000)`, Abel summation (`m<=500`), 2,450 deadline-slot checks, and 20 Markov/dual-price checks.
- **Adversarial Red-Team Suite:** 8/8 suites passing in `src/python/test_redteam.py` (rejecting AST float tampers, forged goods/chores BnB proof trees, and running live Lean 4.36.0 + 24-theorem axiom audit).
- **Verification Report SHA-256:** `408d966221f569a45ea4256e463d8f69e66645d4f9e7e72a405ecd1ca96629c3`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/asymptotic-mms-allocation-certificates-v2.
