# YM-64 (`ARR-2026-46RV4V8FPV827TJD`)

**Title:** *Exact Non-Perturbative Bounds for Flavor-Singlet vs. Non-Singlet Meson Correlators, Disconnected Hairpin Sum Rules, and Large-$N$ OZI Suppression in $\mathrm{SU}(N)$ Lattice QCD*  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Verification & Reproduction

1. **140-digit interval certification** (exact polynomial Chebyshev recurrences, zero black-box special functions, zero quadrature):
   ```powershell
   python code/certify_hairpin.py
   ```
   Generates 22 certified outward-rounded rows at scale $10^{12}$ in `data/certs_hairpin.json`.

2. **Standalone zero-axiom Lean 4.36.0 check**:
   ```powershell
   lean -DwarningAsError=true lean/HairpinCerts.lean
   ```
   Verifies all 6 theorems (`0` `sorry`, `0` axioms).

3. **Independent `pytest` cross-check suite** (4 tests):
   ```powershell
   pytest -q tests/test_hairpin.py
   ```
