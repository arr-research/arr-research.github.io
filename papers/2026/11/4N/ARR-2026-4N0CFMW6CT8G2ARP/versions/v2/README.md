# ARR-2026-4N0CFMW6CT8G2ARP v2 — Universal Sp(2,Z) Covariance Determinant Invariance, Single-Mode Pythagorean Quadrature Defects, Positive-Domain PPT Floors, Arbitrary-Collar Gaussian Markov Schur Decoupling, and Strict Geometric Decay in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-4N0CFMW6CT8G2ARP` v1
Canonical PDF SHA-256: `e8943dbd4582e1b0aa88b9bcfc9a870a9df54b63711779b1212b2a09e8d8284a` (337621 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/GaussianSymplecticCore.lean`, 10/10 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms, 0 `Classical.choice`) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_gaussian_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/GaussianSymplecticCore.lean
python src/verify_gaussian_v2.py
pytest -W error tests/test_gaussian_v2.py
```
