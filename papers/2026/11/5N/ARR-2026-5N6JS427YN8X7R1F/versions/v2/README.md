# ARR-2026-5N6JS427YN8X7R1F v2 — Universal Bimatrix Best-Response Domination, Exact 1/2-Approximate Nash Equilibrium Existence, and Cleared-Denominator 1/5-Approximate Kite Regret Closure in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-5N6JS427YN8X7R1F` v1 (`arr:version:5633c884-ebe9-4ba2-9959-31fcbfd3a8d8`)
Canonical PDF SHA-256: `e5a49dedf8068280c27494c313e19d4179fba44cbf329aa263601ccadb1fe9a7` (339759 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/ApproxNashCore.lean`, 8/8 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_nash_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/ApproxNashCore.lean
python src/verify_nash_v2.py
pytest -W error tests/test_nash_v2.py
```
