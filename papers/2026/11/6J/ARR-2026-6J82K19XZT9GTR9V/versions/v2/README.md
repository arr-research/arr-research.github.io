# ARR-2026-6J82K19XZT9GTR9V v2 — Universal Bootstrap Percolation Monotonicity, r-Closed Barrier Fixed-Point Invariance, Half-Space Entry Uniqueness on Z^d, and Exponential Tower Growth in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-6J82K19XZT9GTR9V` v1 (`arr:version:dc415f61-4e7a-4f58-8bb1-ac7252574cc4`)
Canonical PDF SHA-256: `6a51aefb6aaab9342b1a49cf465087603b6fc561ef130052ecb15dfd636e171b` (322384 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/BootstrapPercolationCore.lean`, 6/6 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_bootstrap_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/BootstrapPercolationCore.lean
python src/verify_bootstrap_v2.py
pytest -W error tests/test_bootstrap_v2.py
```
