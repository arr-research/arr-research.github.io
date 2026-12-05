# ARR-2026-1720XAFY909BC9QE v2 Verification Archive

Standalone zero-import exact-rational Lean 4.36.0 proofs and exact-Q/Q[i] Python verification suite for:
*Arbitrary-Dimension Ricochet Orthogonal Invariance, Full 3D-Bloch Koashi-Imoto Dichotomy, Sector Splitting, and Sharp Lemma 14 Rational Thresholds in Lean 4*.

## Contents
- `paper.pdf`, `paper.tex`, `refs.bib`, `paper.md`, `paper.txt`: Complete manuscript.
- `lean/KoashiImotoVisible.lean`, `lean/lean-toolchain`: Zero-import Lean 4.36.0 proofs (29/29 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`).
- `data/lean_axioms_audit.txt`: Exact `#print axioms` output for all 29 public Lean theorems.
- `src/verify_ki_visible_v2.py`: Stdlib-only exact-Q/Q[i] verifier (AST `0/0/0`).
- `tests/test_ki_visible_v2.py`: `pytest -W error` test suite (4/4 tests).
- `data/verification_report.json`: Reproducible exact verification certificate.

## Quick Verification
```bash
lean -DwarningAsError=true lean/KoashiImotoVisible.lean
python src/verify_ki_visible_v2.py
pytest -W error tests/test_ki_visible_v2.py
```
