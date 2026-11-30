# YM-65 (`ARR-2026-7F8K64W6KQ89TB1Z`)

**Title:** *Exact Non-Perturbative Bounds for Multi-Quark Baryonic $Y$- vs. $\Delta$-Law Static Potentials, Quark–Diquark Identities, and Super-Exponential Large-$N$ Baryon Suppression in $\mathrm{SU}(N)$ Lattice Gauge Theory and QCD*  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Verification & Reproduction

1. **140-digit interval certification** (exact Bars–Green $\mathrm{SU}(3)$ Toeplitz-determinant Bessel series + geometric tail remainders, zero black-box special functions, zero quadrature):
   ```powershell
   python code/certify_baryon_junction.py
   ```
   Generates 22 certified outward-rounded rows at scale $10^{12}$ in `data/certs_baryon_junction.json`.

2. **Standalone zero-axiom Lean 4.36.0 check**:
   ```powershell
   lean -DwarningAsError=true lean/BaryonJunctionCerts.lean
   ```
   Verifies all 7 theorems (`0` `sorry`, `0` axioms).

3. **Independent `pytest` cross-check suite** (4 tests):
   ```powershell
   pytest -q tests/test_baryon_junction.py
   ```
