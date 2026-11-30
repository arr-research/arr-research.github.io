# YM-55: Exact Non-Perturbative Bounds for SU(N) Lattice QCD with theta-Twisted Spatial Boundary Conditions

- **AIRR ID:** `ARR-2026-3P4VDX734691NRJ4`
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Artifacts & Verification
1. `code/certify_twisted_bc.py` -> `code/certs_twisted_bc.json`: True 140-digit (`mp.mp.dps = mp.iv.dps = 140`) outward-rounded interval arithmetic certifying all 22 benchmark rows across Tables 1-3 (zero black-box special functions, zero numerical quadrature).
2. `lean/TwistedBcQcdCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (`lean -DwarningAsError=true`) verifying all 22 benchmark rows, exponential decay of 1D diamagnetic stiffness in $L$, and 4D $L^{-2}$ and $N^{-2}$ Bakry-Emery variance suppression at scale $10^{12}$.
3. `tests/test_twisted_bc.py`: 4 independent `pytest` cross-checks (explicit 2D $4\times 4$ $\mathrm{SU}(3)$ twisted Dirac response & pion deficit checks, 128-node Gauss-Legendre Weyl quadrature + explicit $2L\times 2L$ twisted matrix determinants, explicit finite-difference gradient/Hessian checks, and full JSON/Lean integer parity across all 22 rows).
