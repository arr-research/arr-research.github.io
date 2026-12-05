# ARR-2026-1E5QXZDKD291RAWQ v2 — Universal 2x2 Matrix Clifford Algebra Relations, 2x2 and 3x3 Permanent-vs-Determinant Characteristic-2 Collapse, and Arbitrary-Dimension Single-Bit Hamming Steps in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-1E5QXZDKD291RAWQ` v1
Canonical PDF SHA-256: `5c3498146fdaef504a9fc93f2257c0bd23a03d53960c2147a94a0d489a1135f1` (297517 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/VpVnpSeparationCore.lean`, 6/6 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms, 0 `Classical.choice`) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_vpvnp_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/VpVnpSeparationCore.lean
python src/verify_vpvnp_v2.py
pytest -W error tests/test_vpvnp_v2.py
```
