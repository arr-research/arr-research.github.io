# ARR-2026-6KYEM760529VAR7T v2 — Universal Arbitrary-Dimension Euclidean Cauchy-Schwarz and Triangle Laws, Collinear Subdivision, Finite Point-Set Directional Width Minkowski Additivity, and Polygon Perimeter Contraction in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-6KYEM760529VAR7T` v1 (`arr:version:d1e10345-c8dd-4421-b6de-1b56fb70c9aa`)
Canonical PDF SHA-256: `41d20b19ce875d325bf5c2c6a8cd22d601afec522d8b76d469f76781d3092af2` (328830 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/EuclideanMeanWidthCore.lean`, 19/19 audited public theorems: 4 core theorems + 15 `sumInt`/`maxFin`/`minFin` lemmas, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_euclidean_width_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/EuclideanMeanWidthCore.lean
python src/verify_euclidean_width_v2.py
pytest -W error tests/test_euclidean_width_v2.py
```
