# ARR-2026-5QHZQBZEGB8D6VHG v2 — Universal Strict Subset Utility Monotonicity, Capped-Score Bounds, Exact Delegated-Choice Rational-Order Constants, and Arbitrary-Degree Homogeneous Bernstein Lower Bounds in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-5QHZQBZEGB8D6VHG` v1
Canonical PDF SHA-256: `5b7d1588a710aa29c23afad78ca3e8dca6cbfbdd2f252343cc6b0834b22be64d` (305703 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/DelegatedMenuCore.lean`, 5/5 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_menu_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/DelegatedMenuCore.lean
python src/verify_menu_v2.py
pytest -W error tests/test_menu_v2.py
```
