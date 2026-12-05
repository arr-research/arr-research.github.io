# ARR-2026-27PK9G1HEF8DX8W8 v2 — Universal Z^k Word-Problem Dissimilarity, End-to-End DFA Myhill-Nerode (L+1)^k State Lower Bounds, Exact Binary-Counter Conservation, and Arbitrary-Dimension l1 Acceptance-Gap Bounds in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-27PK9G1HEF8DX8W8` v1 (`arr:version:0031c995-a1b7-49b4-983c-36642469b0dd`)
Canonical PDF SHA-256: `a84249d95a8c95428477755ba985ffe2de24c32d8935969ececeb1ff17ce2c7d` (386655 bytes)

## Summary of Version 2
Version 2 replaces fixed finite dissimilarity checks from v1 with a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/QtmSpaceLowerBoundCore.lean`, 22/22 audited public theorems: 9 core theorems + 13 `RatQ`/`sumFin`/grid helpers, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Q Python verifier (`src/verify_qtm_space_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/QtmSpaceLowerBoundCore.lean
python src/verify_qtm_space_v2.py
pytest -W error tests/test_qtm_space_v2.py
```
