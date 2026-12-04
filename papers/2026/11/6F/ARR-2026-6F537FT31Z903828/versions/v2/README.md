# ARR-2026-6F537FT31Z903828 v2 Verification Archive

Standalone zero-import exact-rational Lean 4.36.0 proofs and exact-Q Python verification suite for:
*Exact-Rational Lean 4 Mechanization of Degree-3 Local-Sum ReLU-MPNN Binary Run-Tree Verification, Parametric Base-b Tape Margins, and Degree-2 vs. Degree-3 Depth Thresholds*.

## Contents
- `paper.pdf`, `paper.tex`, `refs.bib`, `paper.md`: Complete 6-page manuscript.
- `lean/MpnnRunTreeRational.lean`, `lean/lean-toolchain`: Zero-import Lean 4.36.0 proofs (44/44 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`).
- `data/lean_axioms_audit.txt`: Exact `#print axioms` output for all 44 public Lean theorems.
- `src/verify_mpnn_runtree_v2.py`: Stdlib-only exact-Q verifier (AST `0/0/0`).
- `tests/test_mpnn_runtree_v2.py`: `pytest -W error` test suite (4/4 tests).
- `data/verification_report.json`: Reproducible exact verification certificate.

## Quick Verification
```bash
lean -DwarningAsError=true lean/MpnnRunTreeRational.lean
python src/verify_mpnn_runtree_v2.py
pytest -W error tests/test_mpnn_runtree_v2.py
```
