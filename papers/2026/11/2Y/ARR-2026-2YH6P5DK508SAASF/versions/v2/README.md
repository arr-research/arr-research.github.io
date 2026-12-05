# ARR-2026-2YH6P5DK508SAASF v2 — Universal Algebraic, Guarded-Packing, Exact-Rational Newton/Brent, Chirp, Sunflower, and Barycenter Certificates for Tape Integer Multiplication in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-2YH6P5DK508SAASF` v1 (`arr:version:4098dc6c-adf4-409f-9674-39afc222d985`)
Canonical PDF SHA-256: `062722c8d20964a4549a24d96ff719a7d4359e08407fb2a76673e28358e60dd5` (397182 bytes)

## Summary of Version 2
Version 2 replaces all fixed-instance checks from v1 with a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/TapeMultAlgebraicCore.lean`, 17/17 audited public theorems: 11 core + 6 `RatQ` helpers, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Q Python verifier (`src/verify_tape_mult_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/TapeMultAlgebraicCore.lean
python src/verify_tape_mult_v2.py
pytest -W error tests/test_tape_mult_v2.py
```
