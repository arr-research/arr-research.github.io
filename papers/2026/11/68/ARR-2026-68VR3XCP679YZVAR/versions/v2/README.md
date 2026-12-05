# ARR-2026-68VR3XCP679YZVAR v2 — Universal Unambiguous-Witness Closure, Exact Binary-Search Lex-Max Interval Halving, Single-Query Promise Soundness, and Tally-Encoding Injectivity in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-68VR3XCP679YZVAR` v1 (`arr:version:093d46ee-9b6b-42c4-a81b-8e87d1812436`)
Canonical PDF SHA-256: `04936bcc98057640260403a08cab105e5e018677c2ff579704675251a5651419` (318255 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/UnambiguousHierCore.lean`, 6/6 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_unambig_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/UnambiguousHierCore.lean
python src/verify_unambig_v2.py
pytest -W error tests/test_unambig_v2.py
```
