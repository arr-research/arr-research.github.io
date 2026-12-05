# ARR-2026-4RHFZFBVBA886AX3 v2 — Square-Root-of-Unity GCD Divisor Extraction, Conditional CRT Recovery, Euler QNR Certificates, Arbitrary-Dimension 2^k Walsh-Hadamard Parseval Theory, and SL_2(Z) Generator Discriminant Invariance in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-4RHFZFBVBA886AX3` v1 (`arr:version:b901a3cd-7da0-4bb1-91ae-d073f883d389`)
Canonical PDF SHA-256: `b25b8ae9a012e75281f41fa1358a5e4a82ab5bc4f3b279b80c453618c835aa78` (366566 bytes)

## Summary of Version 2
Version 2 replaces fixed finite witnesses from v1 with a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/DeterministicFactoringCore.lean`, 12/12 audited public theorems: 7 core theorems + 5 helper lemmas, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-integer Python verifier (`src/verify_det_factoring_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/DeterministicFactoringCore.lean
python src/verify_det_factoring_v2.py
pytest -W error tests/test_det_factoring_v2.py
```
