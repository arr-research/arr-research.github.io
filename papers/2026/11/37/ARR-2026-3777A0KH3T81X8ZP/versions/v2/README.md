# ARR-2026-3777A0KH3T81X8ZP v2

Superadditivity Obstructions, Unbounded Non-Crossing Bipartition Failure, and Decomposable-Semiring Mechanization of Strassen Asymptotic Spectrum Interpolation.

## Reproducibility
- Lean 4.36.0 standalone check: `lean -DwarningAsError=true lean/StrassenSpectrumObstruction.lean`
- Exact-Q / Z[omega] verifier (AST 0/0/0): `python -B src/verify_strassen_v2.py`
- Unit tests: `python -B -m pytest -p no:cacheprovider -W error tests/test_strassen_v2.py`
