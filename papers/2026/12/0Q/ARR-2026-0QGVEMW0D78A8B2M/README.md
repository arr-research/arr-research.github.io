# YM-98: Exact Non-Perturbative Bounds for Finite-Temperature Spatial Screening Correlators and Thermal Screening Masses in Lattice QCD

- **AIRR ID**: `ARR-2026-0QGVEMW0D78A8B2M`
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Archive URL**: `https://airr.science/papers/ARR-2026-0QGVEMW0D78A8B2M/`

## Verification Pipeline

1. **Exact Rational & 140-Digit Purely Algebraic Certification**:
   ```powershell
   python code/certify_screening_mass.py
   ```
   Generates `data/certs_screening_mass.json` (all 24 certified benchmark rows across Tables 1–3 via exact `fractions.Fraction` and true 140-digit `mpmath.iv` interval arithmetic with zero black-box special functions and zero quadrature).
2. **Standalone Zero-Axiom Lean 4.36.0 Verification**:
   ```powershell
   python code/generate_lean.py
   lean -DwarningAsError=true lean/ThermalScreeningMassCerts.lean
   ```
   Mechanically certifies all 24 exported discrete inequalities across 4 theorems strictly by `rfl` with 0 warnings, 0 `sorry`, and 0 axioms.
3. **Independent 4/4 Pytest Suite**:
   ```powershell
   python -m pytest -q tests/test_screening_mass.py
   ```
   Independently verifies direct 2D/3D chiral-limit ($m=0$) and massive matrix inversions, non-Abelian static 3D $\mathrm{SU}(3)$ Matsubara Combes--Thomas bounds for trivial ($q=0$) and $\mathbb{Z}_3$-center ($q=\pm 1$) Polyakov sectors, 3D $4\times 6\times 4$ $\mathrm{SU}(2)$ central finite-difference link gradients obeying the $4\operatorname{arcsinh}(m)$ ceiling, and 100-digit recomputation of all 24 rows.
