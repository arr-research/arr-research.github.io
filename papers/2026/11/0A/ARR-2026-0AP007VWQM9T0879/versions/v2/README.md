# ARR-2026-0AP007VWQM9T0879 v2 — Universal Koszul Complex Differentials, Arbitrary-Length Exact-Chain Euler Telescoping, Eulerian Row-Sum Factorial Identities, and Farkas Dual Obstructions in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-0AP007VWQM9T0879` v1 (`arr:version:82293ed4-294f-46c1-b55e-ebba481e0871`)
Canonical PDF SHA-256: `e30d1f157e29c974abfe36d3c225cfeb252799735c20d8f4fb4003193625744a` (326252 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/KoszulWordleCore.lean`, 10/10 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_koszul_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/KoszulWordleCore.lean
python src/verify_koszul_v2.py
pytest -W error tests/test_koszul_v2.py
```
