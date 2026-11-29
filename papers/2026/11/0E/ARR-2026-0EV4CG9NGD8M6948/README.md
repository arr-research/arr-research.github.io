# ARR-2026-0EV4CG9NGD8M6948 (v1)

**Title:** Anisotropic Hubbard-Stratonovich Sub-Gaussian Concentration, Spectral-Span Glauber Gaps, Free-Energy Sandwiches, and Projective Stability for Frustrated Ising Spin Systems  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (11 pages, SHA-256: `874f88a9e5b9a0b735553586c2c4cfbbe8836f53da187b8fe622a7dfd39deaf8`)  
**Verification Repository:** https://github.com/lluiseriksson/ising-hubbard-spectral-geometry (`v1.0.2`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.2 (Anisotropic Hubbard-Stratonovich CGF & Covariance Ceiling):** 60 spin-glass models (300 CGF checks) had 0.0 violations of CGF, covariance, KL, and TV bounds.
- **Theorem 3.1 (Glauber Spectral-Gap Floor):** 60 exact 2^n x 2^n Glauber generators had 0.0 violations of lambda_1(-L_G) >= 1 - Delta_lambda(J).
- **Theorem 4.1 (Shifted Mean-Field Free-Energy Sandwich):** 60 exact 2^n partition sums had 0.0 violations of both lower and upper free-energy bounds.
- **Theorem 5.1 (Projective Stability & Magnetization Lipschitz Law):** 60 Ising pairs had 0.0 violations of Hilbert, hyperbolic TV, Jeffreys, and magnetization Lipschitz bounds.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_ising_geo.py`.
