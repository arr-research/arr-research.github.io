# YM-52 (`ARR-2026-00TP8EW7F88HR9R2`)

**Exact Non-Perturbative Bounds for Non-Degenerate $(1 + 1 + 1)$-Flavor $\mathrm{SU}(N)$ Lattice QCD: Geometric/RMS Determinant Sandwich, Kaon–Pion Axial Ward Identities, Exact $1$D Three-Flavor $\mathrm{SU}(2)$ Free Energy, and $4$D Bakry–Émery Isospin & Strangeness Concentration**

## Verification Artifacts
- `code/certify_nondeg_flavor.py`: True 140-digit outward-rounded `mpmath.iv` interval certification (`mp.mp.dps = 140`, `mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `code/certs_nondeg_flavor.json` across 22 benchmark rows (Tables 1–3).
- `code/generate_lean.py` & `lean/NondegFlavorQcdCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 arithmetic kernel (`lean -DwarningAsError=true`, `0` sorry, `0` axioms).
- `tests/test_nondeg_flavor.py`: 4 independent `pytest` cross-checks (explicit $4\times 4$ $\mathrm{SU}(3)$ pointwise geometric/RMS determinant sandwich, kaon/pion axial Ward identities, and GMO sum rule; 128-node Gauss–Legendre Weyl integral & explicit $2N_\tau\times 2N_\tau$ matrix determinants; finite-difference isospin-splitting gradient & 3-flavor fermion Hessian; full JSON/Lean integer parity).
