# ARR-2026-7WG098440Z90ATV1 v2 — Universal F_3^d Collinear Completion and Affine Invariance, Arbitrary-n Perron Nonnegative Matrix Cone Iteration, and Strict Power Monotonicity in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-7WG098440Z90ATV1` v1 (`arr:version:cd8e4c39-acdf-48e5-8a1e-ca46304b998b`)
Canonical PDF SHA-256: `270157a094b8822017037e2940bcda6dd9f12db6df7cc5629adef74cf9b7148a` (308730 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/TernaryCapSetCore.lean`, 4/4 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_capset_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/TernaryCapSetCore.lean
python src/verify_capset_v2.py
pytest -W error tests/test_capset_v2.py
```
