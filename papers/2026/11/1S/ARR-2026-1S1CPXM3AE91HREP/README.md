# ARR-2026-1S1CPXM3AE91HREP (v1)

**Title:** Exact Schatten-p Finsler Contraction Constants of the Discrete Algebraic Riccati Map: Process-Measurement Noise-Floor Splitting, Sharp Global Lipschitz Law, and Two-Phase Invariant-Box Transitions  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (12 pages, SHA-256: `329513c44a1347ed6b846ec03180fd66e005f0c117c717df42bddb0cdbca3ef1`)  
**Verification Repository:** https://github.com/lluiseriksson/riccati-schatten-contraction (`v1.0.2`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.2 (Process-Measurement Noise-Floor Splitting & Schatten-p Jacobian Norm):** 160 random systems (n in {2, 3, 5, 8}, including singular A) matched I - M M^T = Sigma_Q + Sigma_R to 1.25e-14, exact Schatten-p Jacobian norm ||D Phi(X)||_{S_p} = ||M(X)||_op^2 across p in {1, 2, inf} to 8.88e-16, and trace sum = n to 3.29e-14.
- **Theorem 3.1 (Exact Global Schatten-p Lipschitz Law & Two-Phase Invariant Box):** 150 random systems (6 Phase I, 144 Phase II) showed 0 violations of global/box Jacobian and geodesic contraction across p in {1, 2, inf}, with exact attainment at X* = (1+gamma)^{-1/2} R^{-1} matched to 2.66e-15.
- **Theorems 4.1 & 5.1 (Fixed-Point Trace Identity, Commuting Systems, Banach Certificates & Perturbation Stability):** Fixed-point trace identity matched to 6.22e-15, commuting closed-form fixed point matched to 1.69e-14, and 0 violations of a posteriori error certificates and two-sided model-perturbation stability bounds.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_riccati_contraction.py`.
