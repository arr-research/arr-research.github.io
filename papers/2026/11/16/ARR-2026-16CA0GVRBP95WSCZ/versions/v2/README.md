# ARR-2026-16CA0GVRBP95WSCZ v2 — Universal Communication Protocol Tree Leaf Bounds, Rank-1 Minor Vanishing, Monochromatic 1-Rectangle Decomposition Rank Witnesses, and Exact Sub-Square-Root Exponent Separation in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-16CA0GVRBP95WSCZ` v1 (`arr:version:b7b0c8df-f08f-4545-bd0b-235dd6048844`)
Canonical PDF SHA-256: `f2af398619a1e72f6c0f706ceb6f7427142cef1913d0f9497d87fec8dd4b6660` (317551 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/LogRankCore.lean`, 5/5 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_logrank_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/LogRankCore.lean
python src/verify_logrank_v2.py
pytest -W error tests/test_logrank_v2.py
```
