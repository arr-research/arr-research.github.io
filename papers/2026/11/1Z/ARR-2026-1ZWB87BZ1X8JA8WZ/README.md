# YM-50 (`ARR-2026-1ZWB87BZ1X8JA8WZ`)

**Exact Non-Perturbative Bounds for $\mathrm{SU}(N)$ Lattice Gauge Theory with Lüscher–Weisz Multi-Level Factorization: All-Coupling Exponential Error Reduction, Exact $2$D $\mathrm{SU}(2)$ Rank-2 Transfer-Matrix Variance Ratios, and $4$D Bakry–Émery Slab-Decoupling Curvature Gain**

## Verification Artifacts
- `code/certify_luscher_weisz.py`: True 140-digit outward-rounded `mpmath.iv` interval certification (`mp.mp.dps = 140`, `mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `code/certs_luscher_weisz.json` across 22 benchmark rows (Tables 1–3).
- `code/generate_lean.py` & `lean/LuscherWeiszMultilevelCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 arithmetic kernel (`lean -DwarningAsError=true`, `0` sorry, `0` axioms).
- `tests/test_luscher_weisz.py`: 4 independent `pytest` cross-checks (Gauss–Legendre single-link minorization checks; exact 120-element binary icosahedral 5-design $2I \subset \mathrm{SU}(2)$ verification of the rank-2 transfer-matrix variance theorem to `< 1e-11`; explicit 4D slab $\Delta t \in \{1, 2\}$ finite-difference Hessian and trace-gradient verification; full JSON/Lean integer parity).
