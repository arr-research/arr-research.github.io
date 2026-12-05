# ARR-2026-0RD4KBMT418VAS9J v2 — Universal 2x2 Determinant Multiplicativity and Adjugate-Cofactor Identities, Arbitrary-Graph Cut-Edge Bounds, and Dyadic-Placement Subdivision in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-0RD4KBMT418VAS9J` v1 (`arr:version:d301f197-fdbc-4ede-94ce-e51e690a5a78`)
Canonical PDF SHA-256: `46f5888fbd72017db6a9abdf9e0d014794b68b6e61c5acd79d745b83f9c076f0` (309838 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/ValiantHierarchyCore.lean`, 5/5 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z Python verifier (`src/verify_valiant_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/ValiantHierarchyCore.lean
python src/verify_valiant_v2.py
pytest -W error tests/test_valiant_v2.py
```
