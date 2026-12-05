# ARR-2026-0WKHQBJJDA8C4VPT v2 — Universal Nonnegative Slack-Matrix Factorization Heredity, Cartesian-Product Extension Complexity Subadditivity xc(P x Q) <= xc(P) + xc(Q), and Fooling-Set Nonnegative Rank Lower Bounds in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-0WKHQBJJDA8C4VPT` v1 (`arr:version:c7bf1adb-21d6-465b-86c1-0b782cbcf80b`)
Canonical PDF SHA-256: `55445f90e678c0b3d26d690d2e241a39fc1b3a63a3d73710dc88e29327cdf891` (327766 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/ExtComplexityCore.lean`, 8/8 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_extcomp_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/ExtComplexityCore.lean
python src/verify_extcomp_v2.py
pytest -W error tests/test_extcomp_v2.py
```
