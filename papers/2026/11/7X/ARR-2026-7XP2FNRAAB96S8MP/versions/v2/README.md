# ARR-2026-7XP2FNRAAB96S8MP v2 — Universal Arbitrary-Dimension Lazy-Walk Mass Conservation and PSD Squares, Return-Probability Collision Lower Bounds, Discrete Dirichlet Cut Exactness, and Bernoulli Bounds in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-7XP2FNRAAB96S8MP` v1 (`arr:version:759851c6-b883-4e0f-b2ea-c88b308d4ea4`)
Canonical PDF SHA-256: `99a8515e439e2ca1cb20d55085db6599541e60dd9ef22f5b88fd392d75699df3` (372524 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/ExpansionLazyWalkCore.lean`, 26/26 audited public theorems: 4 core theorems + 22 `RatQ`/`sumFin` infrastructure lemmas, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_expansion_walk_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/ExpansionLazyWalkCore.lean
python src/verify_expansion_walk_v2.py
pytest -W error tests/test_expansion_walk_v2.py
```
