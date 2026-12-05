# ARR-2026-33WRPE9H2N84PR9Q v2 — Universal Arbitrary-Degree Binomial-Bernstein Partition of Unity and Positivity Cones, Popoviciu Variance Bounds, and Downward-Closed Delegation Separations in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-33WRPE9H2N84PR9Q` v1 (`arr:version:6f8ec58e-36a3-4753-ba08-e0272ae2d40b`)
Canonical PDF SHA-256: `49fc07027cb3b2e93d3a2e1ac7c7526d4e0053bac642c11fdebe08deccf97981` (326012 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/DownwardClosedDelegationCore.lean`, 16/16 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_delegation_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/DownwardClosedDelegationCore.lean
python src/verify_delegation_v2.py
pytest -W error tests/test_delegation_v2.py
```
