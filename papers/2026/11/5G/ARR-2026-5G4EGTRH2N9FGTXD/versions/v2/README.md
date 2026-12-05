# ARR-2026-5G4EGTRH2N9FGTXD v2 — Universal Arbitrary-Player Cauchy-Schwarz Path-Length Bridges, Self-Play Energy Margins, 2x2 Adjugate Perron Fixed Points, and Exact Mercator Sensitivity Bounds in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-5G4EGTRH2N9FGTXD` v1 (`arr:version:ccacd03f-ebe0-4d29-9b43-1ab1e3efbc71`)
Canonical PDF SHA-256: `3278aa183670c2c3f40c17262f175dae1410a079fc3de04b26ab8372f57bf711` (319352 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/LinearSwapRegretCore.lean`, 8/8 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_swap_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/LinearSwapRegretCore.lean
python src/verify_swap_v2.py
pytest -W error tests/test_swap_v2.py
```
