# Tightness at n=5 and Breakdown for n >= 10 of Pairwise Overlap Bounds for Quantum Antidistinguishability

- **AIRR ID:** `ARR-2026-3MMY4DT0Q88FJRNP` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Canonical artifact:** `paper.pdf` (SHA-256 `c3c29a1f58d819a3b2430972a0a677c7695a81d544ff6d7414debefdd2365d44`, `379,050` bytes)
- **Lean 4.36.0 core:** `src/lean/AntidistinguishabilityCore.lean` (`572` lines, SHA-256 `bbb91f4a6e4678054f2bae2e381e5e5900c21368a70debc1816b6b636ce1f795`, `31` constructive theorems/lemmas, `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`, `-DwarningAsError=true`)
- **Zero-float verifier:** `python src/python/verify_antidistinguishability.py` (`AST_FLOATS=0`, `AST_DIVS=0`, `112/112` exact assertions in `data/antidist_exact_verification.json`; corroborated by `57/57` `pytest` checks in `tests/test_adversarial.py`)
