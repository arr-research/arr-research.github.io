# ARR-2026-5T648K7WRG9EYT22 v2 — Universal 1-Lipschitz Potential Walk-Length Lower Bounds, Projective Packing Inversion Identities, Klee-Minty Exponential Separations, and Superpolynomial Degree Dominance in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-5T648K7WRG9EYT22` v1 (`arr:version:039a03df-fb4f-4518-aab7-f3be1bb82fef`)
Canonical PDF SHA-256: `31390188bc09542511f857af336c68cd9310380178234b353c46f100774c9670` (331214 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/HirschMoveCore.lean`, 8/8 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_hirsch_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/HirschMoveCore.lean
python src/verify_hirsch_v2.py
pytest -W error tests/test_hirsch_v2.py
```
