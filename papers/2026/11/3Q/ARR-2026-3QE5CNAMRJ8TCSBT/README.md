# ARR-2026-3QE5CNAMRJ8TCSBT (v1)

**Title:** Sharp Non-Asymptotic Shadow-Energy Geometry, Symmetric Splitting Metrics, Nonlinear Peano-Kernel Defects, and Conformal Dissipation for Symplectic Integrators  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (13 pages, SHA-256: `b3207864f61ec549368559a0d054c086df806f66078fad9c74a3709f59087e64`)  
**Verification Repository:** https://github.com/lluiseriksson/symplectic-shadow-energy-geometry (`v1.0.3`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.1 (All-Orders Modified Hamiltonian & Energy Hierarchy):** 75 coupled oscillators matched exact modified flow to 2.32e-14, invariant drifts <= 5.28e-15, and 0.0 envelope/phase violations.
- **Theorem 3.1 (Universal Diagonal Invariant Metrics):** 60 palindromic splitting schemes matched diagonal symmetry to 2.22e-16, metric invariance to 5.04e-16, with 0.0 envelope violations.
- **Theorem 4.1 (Nonlinear Peano-Kernel Shadow-Energy Defects):** 60 stiff nonlinear potentials matched Peano integrals to 1.53e-14, cubic sharpness to 2.88e-15, with 0.0 stiffness-independent bound violations.
- **Theorem 5.1 (Conformal Symplectic Splitting & Optimal Damping):** 60 damped systems matched determinant to 2.22e-16, underdamped modulus to 3.33e-16, and nonlinear dissipation to 1.11e-15.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_symplectic_geo.py`.
