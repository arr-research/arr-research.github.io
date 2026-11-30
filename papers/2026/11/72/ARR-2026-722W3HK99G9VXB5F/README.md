# YM-95: Exact All-Coupling Bounds, $U(1)_A$--$O(4)$ Splitting Identities, Exact 1D $\mathrm{SU}(2)/\mathrm{SU}(3)$ Susceptibilities, and $O(m^{-10})$ Bakry--\'Emery Concentration for the Staggered Chiral Susceptibility

- **AIRR ID**: `ARR-2026-722W3HK99G9VXB5F`
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Archive URL**: `https://airr.science/papers/ARR-2026-722W3HK99G9VXB5F/`

## Verification Pipeline

1. **Exact Rational & 140-Digit Certification**:
   ```powershell
   python code/certify_chiral_susceptibility.py
   ```
   Generates `data/certs_chiral_susceptibility.json` (all 24 certified benchmark rows across Tables 1–3 via exact `fractions.Fraction` and true 140-digit `mpmath.iv` interval arithmetic).
2. **Standalone Zero-Axiom Lean 4.36.0 Verification**:
   ```powershell
   python code/generate_lean.py
   lean -DwarningAsError=true lean/ChiralSusceptibilityCerts.lean
   ```
   Mechanically certifies all 24 exported discrete inequalities across 4 theorems strictly by `rfl` with 0 warnings, 0 `sorry`, and 0 axioms.
3. **Independent 4/4 Pytest Suite**:
   ```powershell
   python -m pytest -q tests/test_chiral_susceptibility.py
   ```
   Independently verifies 2D free staggered matrix inversions & central finite differences, 40,000-sample 1D $\mathrm{SU}(2)/\mathrm{SU}(3)$ Haar Monte Carlo, 3D `4x4x4` $\mathrm{SU}(2)$ Riemannian finite-difference gradients & 4D `4x4x4x4` trace identity, and 100-digit recomputation of all 24 rows.
