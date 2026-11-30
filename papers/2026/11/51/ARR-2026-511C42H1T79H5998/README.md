# YM-47 (`ARR-2026-511C42H1T79H5998`): Exact Non-Perturbative Axial Ward Identity (GMOR), Banks--Casher Enclosures, and 4D Bakry--Emery Sub-Gaussian Chiral Concentration for SU(N) Lattice QCD

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Summary of Certified Results
1. **Theorem 2.1 (Pointwise Axial Ward Identity, Sharp Spectral Bounds & Two-Sided Banks--Casher Sandwich):** Pointwise $\chi_\pi(U; m) = \bar{\Sigma}(U; m)/m$, sharp all-coupling bounds on $\bar{\Sigma}$, $\chi_\pi$, and $\chi_{\mathrm{conn}}$ (with exact transition at $m = d/\sqrt{3}$), and two-sided finite-volume Banks--Casher bounds on $N_V(\Lambda_0; U)$.
2. **Theorem 3.1 (Exact 1D & 2D Gauss AGM Spectral Integrals):** Exact zero-black-box Gauss AGM representation $\bar{\Sigma}_{2\mathrm{D}}(m) = m/[(m^2+1)\mathrm{AGM}(1, \sqrt{m^4+2m^2}/(m^2+1))] < \bar{\Sigma}_{1\mathrm{D}}(m)$ and 2D logarithmic vanishing / $\chi_{\mathrm{conn}}^{(2\mathrm{D})}$ sign flip.
3. **Theorem 4.1 (4D Dynamical Bakry--Emery GMOR Fluctuation & Herbst Sub-Gaussian Concentration):** Full dynamical 4D $\mathrm{SU}(N)$ staggered QCD curvature $\kappa_{\mathrm{QCD}} > 0$ proving volume-uniform ceilings on $V\mathrm{Var}(\chi_\pi)$, $V\mathrm{Var}(\chi_{\mathrm{conn}})$ and $\Theta(N^2 V)$ Herbst sub-Gaussian exponential concentration of $\bar{\Sigma}$, $\chi_\pi$, and $\chi_{\mathrm{conn}}$.

## Reproduction
```powershell
python src/python/certify_gmor_banks_casher.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/GmorBanksCasherCerts.lean
pytest -q tests/test_gmor_banks_casher.py
```
All 22 benchmark rows are certified at true 140-digit `mpmath.iv` precision (`mp.mp.dps = mp.iv.dps = 140`), cross-checked by 4/4 `pytest`, and their $10^{12}$-scaled integer inequalities are verified in standalone zero-axiom Lean 4.36.0.
