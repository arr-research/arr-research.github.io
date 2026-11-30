# YM-66 (`ARR-2026-63ABHMD3VA9YPSZ4`)

**Title:** *Exact Non-Perturbative Bounds for Static Hybrid ($Q\bar{Q}g$) Gluonic-Excitation Potentials, Exact $\mathrm{SU}(2)$ Two-Staple Tube Hybrid Gaps, and $4$D Bakry–Émery Hybrid-Loop Concentration in $\mathrm{SU}(N)$ Lattice Gauge Theory and QCD*  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Verification & Reproduction

1. **140-digit interval certification** (exact Bessel power series + geometric tails, zero black-box special functions, zero quadrature):
   ```powershell
   python code/certify_hybrid_potential.py
   ```
   Generates 22 certified outward-rounded rows at scale $10^{12}$ in `data/certs_hybrid_potential.json`.

2. **Standalone zero-axiom Lean 4.36.0 check**:
   ```powershell
   lean -DwarningAsError=true lean/HybridPotentialCerts.lean
   ```
   Verifies all 6 theorems (`0` `sorry`, `0` axioms).

3. **Independent `pytest` cross-check suite** (4 tests):
   ```powershell
   pytest -q tests/test_hybrid_potential.py
   ```
