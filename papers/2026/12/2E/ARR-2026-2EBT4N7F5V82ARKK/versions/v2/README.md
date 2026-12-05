# ARR-2026-2EBT4N7F5V82ARKK v2 — Universal Threshold Analysis of the Grassmannian Dimension-Count Inequality Delta_{d,s}(r) >= 0 in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-2EBT4N7F5V82ARKK` v1 (`arr:version:1e69c1de-37fc-42d1-96b9-6ad8e517c3f8`)
Canonical PDF SHA-256: `6ff85e381333c62430bfa624d581a4f7328dfb5611b5f46fa9d02c2472ef1df3` (369921 bytes)

## Summary of Version 2
Version 2 delivers a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/GrassmannianExcessCore.lean`, 6/6 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-integer Python verifier (`src/verify_grassmannian_excess_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/GrassmannianExcessCore.lean
python src/verify_grassmannian_excess_v2.py
pytest -W error tests/test_grassmannian_excess_v2.py
```
