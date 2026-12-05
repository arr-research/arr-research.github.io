# ARR-2026-06KPNWVHZG9PVRQA v2 — Universal Integer Polynomial Factor Divisibility, Constant-Term Root Divisibility, Graeffe Root-Squaring Identity, and Pellet Dominant-Term Root Exclusion in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-06KPNWVHZG9PVRQA` v1 (`arr:version:27eeca62-4aaf-4dca-a7bf-e488c4c3b240`)
Canonical PDF SHA-256: `b18111adcdf5f1714871872272e2021e52b6e2ca1d1f5e311cf2ea0e9ea034f2` (300717 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/IntRootFindingCore.lean`, 7/7 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_introots_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/IntRootFindingCore.lean
python src/verify_introots_v2.py
pytest -W error tests/test_introots_v2.py
```
