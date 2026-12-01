# YM-96 (`ARR-2026-3XZF496SM08S6VSW`)

**Title:** Exact Non-Perturbative Bounds for the Axial $U(1)_A$ Anomaly Susceptibility in Lattice QCD: Matsubara Chiral Restoration, $81\times$ $\mathrm{SU}(3)$ Center-Sector Suppression, Exact 1D Rational Slopes, and $O(m^{-12})$ 4D Bakry--\'Emery Concentration
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Reproducibility

1. Regenerate all 24 exact rational & 140-digit purely algebraic interval benchmark rows (`data/certs_u1a.json`):
   ```bash
   python code/certify_u1a.py
   ```
2. Regenerate and check the standalone zero-axiom Lean 4.36.0 certificate:
   ```bash
   python code/generate_lean.py
   lean -DwarningAsError=true lean/AxialU1ACerts.lean
   ```
3. Run the independent 4-part numerical, 40,000-sample Haar MC, static 3D $\mathrm{SU}(3)$, and 3D $\mathrm{SU}(2)$ finite-difference test suite:
   ```bash
   pytest -q tests/test_u1a.py
   ```
