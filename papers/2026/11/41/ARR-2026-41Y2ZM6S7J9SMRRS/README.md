# YM-70: Exact Non-Perturbative Bounds for Lattice QCD Pseudoscalar Decay Constants, Axial Ward–Takahashi Identities, 1D Polyakov-Loop Blindness, and 4D Bakry–Émery Concentration

- **AIRR ID**: `ARR-2026-41Y2ZM6S7J9SMRRS` (`v1`)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **URL**: https://airr.science/papers/ARR-2026-41Y2ZM6S7J9SMRRS/

## Verification Artifacts
- `code/certify_pion_decay_pcac.py`: True 140-digit `mpmath.iv` interval certification (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating all 22 benchmark rows in `data/certs_pion_decay_pcac.json` at scale $10^{12}$.
- `code/generate_lean.py` → `lean/PionDecayPcacCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 verification kernel (`lean -DwarningAsError=true`, 7 theorems, `0` `sorry`, `0` axioms).
- `tests/test_pion_decay_pcac.py`: 4 independent `pytest` cross-checks (exact 4D $\mathrm{SU}(3)$ matrix PCAC + unitary time reflection $R$, 200k-sample direct Haar MC on 1D $\mathrm{SU}(2)$ + pointwise $\mathrm{SU}(3)$ $4 \mid N_\tau$ Polyakov-blindness check, full $4^4$ even-torus + 4D $\mathrm{SU}(3)$ finite-difference Riemannian gradient ceilings, and 100-digit independent recomputation of all 22 rows).
