# ARR-2026-352ESGYHXQ9Y0VDJ (v1)

**Title:** Endemic Markov Factorization, Sharp Thompson Contraction, Volterra-KL Lyapunov Laws, and Green-Kubo Perron-Centrality Control for Multigroup SIS Epidemic Networks  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (12 pages, SHA-256: `f606b5c405a8c5ff1bf25d4201f09fa034a5d2f4c5a18ddd59d005edbd5a2165`)  
**Verification Repository:** https://github.com/lluiseriksson/sis-epidemic-markov-geometry (`v1.0.3`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.1 (Threshold Dichotomy, Endemic Envelope & Thompson Contraction):** 75 networks had 0.0 violations across subcritical exponential decay, supercritical box containment, and nonlinear/linear Thompson contraction.
- **Theorem 3.1 (Endemic Markov Factorization & M-Matrix Sensitivities):** 75 networks matched Jacobian factorization to 6.75e-14, pi*-conservation to 2.00e-14, sensitivities to 8.92e-9, with 0.0 abscissa/elasticity violations.
- **Theorem 4.1 (Volterra-KL Lyapunov Decomposition & Global Decay):** 60 networks matched instantaneous dissipation to 1.67e-14 with 0.0 global exponential envelope violations.
- **Theorem 5.1 (Green-Kubo Hessian & Perron-Centrality Control):** 60 networks matched gradient to 1.68e-10, Green-Kubo Hessian to 3.15e-5, PSD floor >= -6.80e-16, and convex R0 floor with 0.0 violation.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_sis_network.py`.
