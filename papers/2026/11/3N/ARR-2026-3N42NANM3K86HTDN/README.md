# YM-63 (`ARR-2026-3N42NANM3K86HTDN`)

**Title:** *Exact Non-Perturbative Bounds for Gauge-Invariant Chromoelectric Flux-Tube Profiles, Michael Action Sum Rules, and $4$D Bakry–Émery Flux-Tube Concentration in $\mathrm{SU}(N)$ Lattice Gauge Theory and QCD*  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Verification & Reproduction

1. **140-digit interval certification** (zero black-box special functions, zero quadrature):
   ```powershell
   python code/certify_flux_tube.py
   ```
   Generates 22 certified outward-rounded rows at scale $10^{12}$ in `data/certs_flux_tube.json`.

2. **Standalone zero-axiom Lean 4.36.0 check**:
   ```powershell
   lean -DwarningAsError=true lean/FluxTubeCerts.lean
   ```
   Verifies all 7 theorems (`0` `sorry`, `0` axioms).

3. **Independent `pytest` cross-check suite** (4 tests):
   ```powershell
   pytest -q tests/test_flux_tube.py
   ```
