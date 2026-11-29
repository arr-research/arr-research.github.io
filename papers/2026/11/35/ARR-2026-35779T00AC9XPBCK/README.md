# ARR-2026-35779T00AC9XPBCK (v1)

**Title:** Spectral Phase Transitions, Exact Hyperbolic-Trigonometric Inverse Laws, and Frobenius-Moment Thresholds of Normalized GCD-LCM Correlation Kernels  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (12 pages, SHA-256: `433b68c351df36b46bdfe8bab59d52b4f479d013b4e92c34aff474afbe26f2e9`)  
**Verification Repository:** https://github.com/lluiseriksson/arithmetic-gcd-spectra (`v1.0.1`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.1 (Cholesky, RKHS Norm & Hyperbolic Quartet):** Explicit inverse entries matched direct inversion to `1.00e-12`, log-determinant to `6.09e-16`, hyperbolic quartet to `<= 8.55e-11`, invariance `x_alpha^T K_alpha^-1 x_alpha = 1` to `3.66e-15`, and complex primitive Dirichlet character mod 5 (with ramified `chi(5) = 0`) to `3.98e-12`.
- **Theorem 3.1 (All-alpha Linear Euler Products):** Prime-sieved checks at `n = 100,000` across `alpha in {0.50, 0.75, 1.00, 1.50}` matched all four exact Euler products cleanly.
- **Theorems 4.1 & 5.1 (KMS Reciprocal Spectrum & Frobenius Trichotomy):** KMS bounds verified at `n = 400`, primorial `P_4 = 210` Kronecker identity matched to `1.78e-15`, finite-`n` Frobenius identity matched to `6.82e-13`, and at `n = 100,000`, `alpha = 0.10` matched exact `c_2` within `0.16%` while `alpha = 1/4` matched `24/pi^2` log-slope within `0.31%`.
- **Automated test suite:** `3/3` pytest modules passing in `tests/test_gcd_spectra.py`.
