# YM-67: Exact Non-Perturbative Bounds for Lattice Glueball $0^{++}$ vs. $2^{++}$ Plaquette Channels, Exact $3$D $\mathrm{SU}(2)$ Cube Crossover Splitting, and $4$D Bakry–Émery Glueball Concentration

- **AIRR ID**: `ARR-2026-1EQBV0JWTX83Q8V4` (`v1`)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **URL**: https://airr.science/papers/ARR-2026-1EQBV0JWTX83Q8V4/

## Verification Artifacts
- `code/certify_glueball_channels.py`: True 140-digit `mpmath.iv` interval certification (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating all 22 benchmark rows in `data/certs_glueball_channels.json` at scale $10^{12}$.
- `code/generate_lean.py` → `lean/GlueballCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 verification kernel (`lean -DwarningAsError=true`, 7 theorems, `0` `sorry`, `0` axioms).
- `tests/test_glueball_channels.py`: 4 independent `pytest` cross-checks (400k-sample $\mathrm{SU}(2)^5$ Haar MC, all-$N$ Haar variance check, 4D $\mathrm{SU}(3)$ central finite-difference Riemannian gradient check, and 100-digit independent recomputation of all 22 rows).
