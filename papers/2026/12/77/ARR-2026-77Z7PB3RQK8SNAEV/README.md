# YM-100 (`ARR-2026-77Z7PB3RQK8SNAEV`)

**Title:** Exact 1D Polyakov--Chiral Anti-Correlation and Non-Perturbative 4D Bakry--\'Emery Cross-Covariance Bounds in Staggered Lattice QCD
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Reproducibility

1. Regenerate all 24 exact rational & 140-digit interval benchmark rows (`data/certs_polyakov_chiral.json`):
   ```bash
   python code/certify_polyakov_chiral.py
   ```
2. Regenerate and check the standalone zero-axiom Lean 4.36.0 certificate:
   ```bash
   python code/generate_lean.py
   lean -DwarningAsError=true lean/PolyakovChiralCerts.lean
   ```
3. Run the independent 4-part numerical, 40,000-sample Haar Monte Carlo, and 3D SU(2) finite-difference test suite:
   ```bash
   pytest -q tests/test_polyakov_chiral.py
   ```
