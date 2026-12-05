# ARR-2026-5V4TDD4KME94RA75 v2 — Universal Abel Summation by Parts, Arbitrary-n Pigeonhole Maximin-Share Upper Bounds, Cleared-Denominator (1-eps)-MMS Preservation, and Checkpoint Rounding Guarantees in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-5V4TDD4KME94RA75` v1 (`arr:version:7c68f610-6b76-474c-a4f9-f711807963ef`)
Canonical PDF SHA-256: `7dd8ce8c7ad962f388869af4546b0340d1f31a9c4cc55e71f801cff33feac47f` (319610 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/AsymptoticMMSCore.lean`, 7/7 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_mms_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/AsymptoticMMSCore.lean
python src/verify_mms_v2.py
pytest -W error tests/test_mms_v2.py
```
