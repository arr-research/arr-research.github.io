# YM-68: Exact Non-Perturbative Bounds for Lattice QCD Equation of State, Conformal Trace Anomaly, Speed-of-Sound Ceilings, and Pressure–Energy Concentration

- **AIRR ID**: `ARR-2026-20EC0H16MQ8RRVBW` (`v1`)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **URL**: https://airr.science/papers/ARR-2026-20EC0H16MQ8RRVBW/

## Verification Artifacts
- `code/certify_eos_trace_anomaly.py`: True 140-digit `mpmath.iv` interval certification (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating all 22 benchmark rows in `data/certs_eos_trace_anomaly.json` at scale $10^{12}$.
- `code/generate_lean.py` → `lean/EosTraceAnomalyCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 verification kernel (`lean -DwarningAsError=true`, 6 theorems, `0` `sorry`, `0` axioms).
- `tests/test_eos_trace_anomaly.py`: 4 independent `pytest` cross-checks (350k-sample direct Haar MC on a $2\times 2$ periodic $\mathrm{SU}(2)$ torus, Riccati barrier & conformal $c_s^2$ identity check, 4D $\mathrm{SU}(3)$ central finite-difference Riemannian gradient check, and 100-digit independent recomputation of all 22 rows).
