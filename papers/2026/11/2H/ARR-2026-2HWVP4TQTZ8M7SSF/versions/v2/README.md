# ARR-2026-2HWVP4TQTZ8M7SSF v2 — Universal Shortest-Path Edge Relaxation Soundness, Nonnegative Walk Monotonicity, Optimal Substructure, and Exact p-Band Partition Conservation in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-2HWVP4TQTZ8M7SSF` v1 (`arr:version:b62f58cb-9877-4929-bfe5-5a3994c6e3c5`)
Canonical PDF SHA-256: `633789dd50c1ba77772037083d2a7c8a278eb258156e2edb2362a21a6f041497` (329253 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/AlmostLinearSSSPCore.lean`, 4/4 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_sssp_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/AlmostLinearSSSPCore.lean
python src/verify_sssp_v2.py
pytest -W error tests/test_sssp_v2.py
```
