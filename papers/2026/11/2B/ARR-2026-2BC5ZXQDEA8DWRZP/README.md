# YM-53 (`ARR-2026-2BC5ZXQDEA8DWRZP`)

**Exact Non-Perturbative Bounds for Bifundamental $\mathrm{SU}(N_c)\times\mathrm{SU}(N_w)$ Product-Group Lattice Gauge Theory: All-Coupling Trace-Sum-Rule Free-Energy Sandwiches, Exact $1$D $\mathrm{SU}(2)\times\mathrm{SU}(2)$ Inter-Sector Polyakov Locking, and $4$D Product-Manifold Bakry–Émery Decoupling**

## Verification Artifacts
- `code/certify_bifund_product.py`: True 140-digit outward-rounded `mpmath.iv` interval certification (`mp.mp.dps = 140`, `mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `code/certs_bifund_product.json` across 22 benchmark rows (Tables 1–3).
- `code/generate_lean.py` & `lean/BifundProductQcdCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 arithmetic kernel (`lean -DwarningAsError=true`, `0` sorry, `0` axioms).
- `tests/test_bifund_product.py`: 4 independent `pytest` cross-checks (explicit $4\times 4$ $\mathrm{SU}(3)\times\mathrm{SU}(2)$ trace sum rule & Jensen determinant/condensate bounds; 64×64 Gauss–Legendre Weyl quadrature & explicit $4N_\tau\times 4N_\tau$ anti-periodic matrix determinants; finite-difference color–weak tangent orthogonality & product-manifold fermion Hessian; full JSON/Lean integer parity).
