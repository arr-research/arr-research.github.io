# Verification Summary — ARR-2026-6W84HHWBAA927T02 v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 36 top-level theorems across 1,660 lines (`src/lean/TapeMultiplicationV2.lean`), zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 custom axioms (`AuditAxioms.lean`: 3 `{propext}`, 24 `{propext, Quot.sound}`, 9 `{propext, Classical.choice, Quot.sound}`).
- **AST-Audited Zero-Float Verifier:** `src/python/verify_v2.py` (4,832 AST nodes, 0 float/import/division violations) verifying arbitrary-depth WHT (`k=1..10`, `L<=1024`, 56 2D block factorizations), 2,080 Mersenne-GCD pairs, exact unsigned/balanced-signed CRT up to 4096-bit products, exhaustive integer Newton `isqrt` (`N=0..10000` + 4096-bit worst-case + order-256 reciprocal), Pell-Lucas unpaid-entropy hierarchy (`j=0..16`, gap `< 10^-11`), exact `F(m)=ceil(2*sqrt(m))` (`m=1..1000`), and constructive `Theta(n*sqrt(log2 n))` thresholds.
- **Adversarial Red-Team Suite:** 17/17 suites passing in `src/python/test_redteam.py` (including exhaustive Donoho-Stark over all 6,560 nonzero ternary vectors in `{-1,0,1}^8` and live Lean 4.36.0 + axiom audit).
- **Verification Report SHA-256:** `9d7e03c45d9ecf65f692dfe4abbf71525366fdcb2f328c847ff2cdb8b3e3cf28`
- **GitHub CI (`v1.0.1`):** Green on `main` and `v1.0.1` at https://github.com/lluiseriksson/tape-multiplication-certificates-v2.
