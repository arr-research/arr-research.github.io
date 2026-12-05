# ARR-2026-08SHSTASY28VGB31 v2 Verification Archive

Standalone zero-import exact-rational Lean 4.36.0 proofs and exact-Q Python verification suite for:
*Exact-Rational Lean 4 Mechanization of Marton Sequential Maximal Coupling, Sharp Leaf-Rectangle Restoration, and Optimal Omega(n^(2/3)) Scaling for Gap Hamming Distance Disambiguations*.

## Contents
- `paper.pdf`, `paper.tex`, `refs.bib`, `paper.md`: Complete 5-page manuscript.
- `lean/GhdDisambigProtocol.lean`, `lean/lean-toolchain`: Zero-import Lean 4.36.0 proofs (35/35 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`).
- `data/lean_axioms_audit.txt`: Exact `#print axioms` output for all 35 public Lean theorems.
- `src/verify_ghd_disambig_v2.py`: Stdlib-only exact-Q verifier (AST `0/0/0`).
- `tests/test_ghd_disambig_v2.py`: `pytest -W error` test suite (4/4 tests).
- `data/verification_report.json`: Reproducible exact verification certificate.

## Quick Verification
```bash
lean -DwarningAsError=true lean/GhdDisambigProtocol.lean
python src/verify_ghd_disambig_v2.py
pytest -W error tests/test_ghd_disambig_v2.py
```
