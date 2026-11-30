# YM-91: Exact Non-Perturbative Bounds for Lattice QCD Momentum-Projected Meson Correlators and Dispersion Relations (`ARR-2026-0XC8YP5EVA8HWV0M`)

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Paper ID:** `ARR-2026-0XC8YP5EVA8HWV0M`

## Verification & Reproduction

1. **Exact Rational & 140-Digit Interval Certification (24 rows across Tables 1–3):**
   ```bash
   python code/certify_meson_dispersion.py
   ```
   Generates `data/certs_meson_dispersion.json` using exact rational Chebyshev identities (`fractions.Fraction`) and purely algebraic 140-digit `mpmath.iv` (`mp.mp.dps = mp.iv.dps = 140`, zero special functions, zero numerical quadrature, zero `float()` rounding).
2. **Independent 4/4 Numerical & 4D SU(3) Finite-Difference Verification:**
   ```bash
   pytest -q tests/test_meson_dispersion.py
   ```
   Independently verifies: (1) direct 2D matrix inversion for all 10 Table 1 rows plus exact Parseval point-to-point sum rules (`1/4, 4/25, 1/100, 1/25`); (2) all 6 Table 2 dispersion benchmarks; (3) exact 4D $\mathrm{SU}(3)$ momentum-splitting operator identity, chiral-condensate susceptibility sandwich, and central finite-difference 4D $\mathrm{SU}(3)$ link gradients at $\mathbf{p} = (\pi/2, 0, 0)$ matching $K_{t, \mathbf{p}}$ to `< 1e-10`; (4) independent 100-digit recomputation.
3. **Standalone Zero-Axiom Lean 4.36.0 Verification:**
   ```bash
   python code/generate_lean.py
   lean -DwarningAsError=true lean/MesonDispersionCerts.lean
   ```
   Verifies all 24 exported discrete inequalities (`4` theorems, `0` imports, `0` `sorry`, `0` axioms). Analytic proofs (Theorems 2.1, 3.1, and 4.1) are proved in `paper/main.tex`.
