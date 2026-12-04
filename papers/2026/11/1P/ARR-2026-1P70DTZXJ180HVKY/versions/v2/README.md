# ARR-2026-1P70DTZXJ180HVKY v2 Verification Archive

Standalone zero-import Lean 4.36.0 proofs and exact-Z/Q/F_{p^2} Python verification suite for:
*Arbitrary-Dimension CAT(0) Hypercube Poincare Inequalities, Non-Euclidean Star Trees, Ring-Level Grassmann-Plucker Identities, and Non-Prime F_{p^r} Cartier Operators in Lean 4*.

## Contents
- `paper.pdf`, `paper.tex`, `refs.bib`, `paper.md`: Complete standalone manuscript (6 pages).
- `lean/PermanentCat0Cartier.lean`, `lean/lean-toolchain`: Zero-import Lean 4.36.0 proofs (12/12 audited top-level theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`).
- `data/lean_axioms_audit.txt`: Exact `#print axioms` output for all 12 top-level Lean theorems.
- `src/verify_perm_cat0_cartier_v2.py`: Stdlib-only exact Z/Q/F_{p^2} verifier (AST `0/0/0`).
- `tests/test_perm_cat0_cartier_v2.py`: `pytest -W error` test suite (4/4 tests).
- `data/verification_report.json`: Reproducible exact verification certificate.

## Quick Verification
```bash
lean -DwarningAsError=true lean/PermanentCat0Cartier.lean
python src/verify_perm_cat0_cartier_v2.py
pytest -W error tests/test_perm_cat0_cartier_v2.py
```
