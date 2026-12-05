# Verification Summary — ARR-2026-2TTA0WSQBT89X964 v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 16 public declarations (13 universal `Nat -> Int` and `MatPowVec` theorems depending only on `[propext]`, `[propext, Quot.sound]`, or `[propext, Classical.choice, Quot.sound]`, plus 3 zero-axiom `decide` certificates; `0 sorry`, `0 native_decide`, `0` custom axioms), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Directed-Rounding Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), exact `Fraction` + `isqrt` outward rounding (`bits=100`, 28-term Taylor `exp_iv`) across 5 suites (`suite_a=22`, `suite_b=5` even-horizon denominators and `7` covariance decay checks, `suite_c=3` odd-N counterexample families, `suite_d=128` minorization checks across 5 models + `64` coupled `L=3` entry-bound checks across `6` benchmarks plus physical `beta=gamma=1/2` gap `1 - exp(-8)`, `suite_e_red_team=24/24` live rejections).
- **Pytest Suite:** `4/4` passing.
- **PDF Quality & Branding:** 10 pages, `0 Overfull`, `0 Underfull`, `0 Type3`, AIRR left-margin Page-1 stamp + `check_pdf_presentation.py` PASSED.
- **Master SHA-256:** `315046e54f281a9a98483e1d9afa829e1a1fea4ea84b66f1ee1988ebdf538482`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/spatial-z2-gibbs-transfer-bridge-v2.
