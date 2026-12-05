# ARR-2026-422KRPSP0Q96DTVT v2 — Universal Strict-Potential Acyclicity of Chamber Digraphs, Flag Mask Counting Recurrence and Sign-Flip Injectivity, Half-Space Convexity, and Positive Orthant Sign-Flip Ascent in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-422KRPSP0Q96DTVT` v1 (`arr:version:43a2b1d6-4fba-4a51-8352-265429fb8301`)
Canonical PDF SHA-256: `4e061922d6352d98724e5453b245891c8d66b47c028d6d667e37e66267516a6b` (316498 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/ChamberDagSignCore.lean`, 7/7 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_chamber_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/ChamberDagSignCore.lean
python src/verify_chamber_v2.py
pytest -W error tests/test_chamber_v2.py
```
