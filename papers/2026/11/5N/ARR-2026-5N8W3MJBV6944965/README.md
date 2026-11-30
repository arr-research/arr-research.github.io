# YM-57: Exact Non-Perturbative Bounds for Dynamical 4D Lattice QCD + Massive-Photon Electrodynamics (QED_M)

- **AIRR ID:** `ARR-2026-5N8W3MJBV6944965`
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Artifacts & Verification
1. `code/certify_qcd_qedm.py` -> `code/certs_qcd_qedm.json`: True 140-digit (`mp.mp.dps = mp.iv.dps = 140`) outward-rounded interval arithmetic certifying all 22 benchmark rows across Tables 1-3 (zero black-box special functions, zero numerical quadrature).
2. `lean/QcdQedMCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (`lean -DwarningAsError=true`) verifying all 22 benchmark rows, strict monotonicity of the 1D electromagnetic free-energy shift with $e_f$, and 4D large-$N$ gluon-photon decoupling at scale $10^{12}$.
3. `tests/test_qcd_qedm.py`: 4 independent `pytest` cross-checks (2D $4\times 4$ $\mathrm{SU}(3) \times \mathbb{R}^{|E|}$ positivity, charge-conjugation invariance, and electromagnetic pion splitting; 64x64 Gauss-Legendre x Gauss-Hermite 1D coupled quadrature across all 6 rows of Table 2 to $< 10^{-11}$; finite-difference gluon-photon tangent orthogonality & fermion Hessian; and full JSON/Lean integer parity across all 22 rows).
