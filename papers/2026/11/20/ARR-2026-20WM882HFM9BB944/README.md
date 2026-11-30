# YM-56: Exact Non-Perturbative Bounds for O(a^2) Symanzik / Luscher-Weisz Improved SU(N) Lattice Gauge Theory with 1x2 Rectangular Loops

- **AIRR ID:** `ARR-2026-20WM882HFM9BB944`
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Artifacts & Verification
1. `code/certify_symanzik_rect.py` -> `code/certs_symanzik_rect.json`: True 140-digit (`mp.mp.dps = mp.iv.dps = 140`) outward-rounded interval arithmetic certifying all 22 benchmark rows across Tables 1-3 (zero black-box special functions, zero numerical quadrature).
2. `lean/SymanzikRectQcdCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (`lean -DwarningAsError=true`) verifying all 22 benchmark rows, strict curvature threshold ordering (Wilson > Symanzik > Iwasaki > DBW2), and 4D large-$N$ Symanzik variance decay at scale $10^{12}$.
3. `tests/test_symanzik_rect.py`: 4 independent `pytest` cross-checks (2D $4\times 4$ $\mathrm{SU}(3)$ Symanzik Hessian & rectangle-gradient checks, 3D Gauss-Legendre spherical quadrature over $\mathrm{SU}(2)^2$ verifying all 6 rows of Table 2 to $< 10^{-11}$, single-$1\times 2$-loop $\ell=6$ Hessian check, and full JSON/Lean integer parity across all 22 rows).
