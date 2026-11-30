# YM-71: Exact Non-Perturbative Bounds for Lattice QCD Conserved Vector-Current Correlators, Pion Electromagnetic Form-Factor Plateaus, Exact 1D Susceptibility Order Reversal, and 4D Bakry–Émery Concentration

- **AIRR ID**: `ARR-2026-0PMRHGCAZC805BHS` (`v1`)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **URL**: https://airr.science/papers/ARR-2026-0PMRHGCAZC805BHS/

## Verification Artifacts
- `code/certify_pion_em_form_factor.py`: True 140-digit `mpmath.iv` interval certification (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating all 22 benchmark rows in `data/certs_pion_em_form_factor.json` at scale $10^{12}$.
- `code/generate_lean.py` → `lean/PionEmFormFactorCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 verification kernel (`lean -DwarningAsError=true`, 7 theorems, `0` `sorry`, `0` axioms).
- `tests/test_pion_em_form_factor.py`: 4 independent `pytest` cross-checks (exact 4D $\mathrm{SU}(3)$ vector conservation + 3-pt EM plateau jump + $C_{V_d V_d}$ constancy + tadpole cancellation + unitary $R$, 200k-sample direct Haar MC on 1D $\mathrm{SU}(2)$ across all 4 ordering regimes + exact crossing thresholds, full $4^4$ even-torus + 4D $\mathrm{SU}(3)$ finite-difference Riemannian gradient ceilings, and 100-digit independent recomputation of all 22 rows).
