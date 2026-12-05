# ARR-2026-3NGWG4AB1Y9WNB4P v2 — Universal Kantorovich Weak Duality, Exact Lin-Lu-Yau Curvature of Extremal Joins, Bonnet-Myers Bounds, and Girth-5 Obstructions in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-3NGWG4AB1Y9WNB4P` v1 (`arr:version:bd9df602-d8e3-4807-b6ea-5e6671f6e1c1`)
Canonical PDF SHA-256: `49b1260f4c06f0b7eed00f38a68e7d5b205c919c96767f5f57a98fba377b03a5` (413066 bytes)

## Summary of Version 2
Version 2 replaces fixed-instance checks from v1 with a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/LinLuYauCurvature.lean`, 27/27 audited public theorems: 7 core theorems + 20 `RatQ`/`sumFin` infrastructure lemmas, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Q Python primal-dual verifier (`src/verify_lly_curvature_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/LinLuYauCurvature.lean
python src/verify_lly_curvature_v2.py
pytest -W error tests/test_lly_curvature_v2.py
```
