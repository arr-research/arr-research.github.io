# Exact All-Coupling Non-Perturbative Bounds for Heat-Kernel (Menotti–Onofri) and Manton Lattice Yang–Mills Theory (`ARR-2026-1JFTJC55Q98RSSHN`)

Standalone constructive-verification artifact accompanying **Exact All-Coupling Non-Perturbative Bounds for $\mathrm{SU}(2)$ and $\mathrm{SU}(N)$ Lattice Yang–Mills Theory with Heat-Kernel (Menotti–Onofri) and Manton Geodesic Actions** (Lluís Eriksson, Independent Researcher, Östersund, Sweden).

## Verification Summary
- **True 140-digit interval arithmetic (`mp.mp.dps = mp.iv.dps = 140`)**: `src/python/certify_heat_kernel_manton.py` certifies all 24 benchmark rows across Tables 1–3 with zero black-box special functions and zero numerical quadrature (dual Jacobi–Poisson / character series for $K_t^{\mathrm{SU}(2)}$, contraction-stable exact moment recurrence for Manton $c_0^{\mathrm{M}}, c_1^{\mathrm{M}}$, and MVT Jacobi–Poisson ball bounds).
- **Standalone zero-import, zero-axiom Lean 4.36.0 kernel**: `src/lean/HeatKernelMantonCerts.lean` compiles cleanly under `lean -DwarningAsError=true` with exit code `0`, `0` imports, `0` `sorry`, and `0` axioms across all 5 theorems.
- **Independent test suite (`4/4 pytest`)**: `tests/test_heat_kernel_manton.py` verifies Jacobi–Poisson duality, Manton numerical quadrature, MVT geodesic-ball lower bounds, finite-difference Heat-Kernel geodesic Hessian bounds on $\mathrm{SU}(2)^4$, 80-digit cross-checks, and exact JSON/Lean/LaTeX parity.
