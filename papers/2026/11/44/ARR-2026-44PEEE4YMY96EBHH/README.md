# ARR-2026-44PEEE4YMY96EBHH (v1)

**Title:** Bhattacharyya-Volatility Laplacian Decompositions, Harmonic-Risk Duality, Universal Factor-of-2 Le Cam Sandwiches, and Exact Chernoff Tensorization Exponents for chi^2 Strong Data-Processing Inequalities  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (16 pages, SHA-256: `fb1447af29894b285b7cdce7c8eb2b82dceb95872dca3a5db807cffd3ed4c866`)  
**Verification Repository:** https://github.com/lluiseriksson/sdpi-bhattacharyya-laplacian (`v1.0.1`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.2 (Bhattacharyya-Volatility Laplacian Decomposition):** 480 random channels across `m in {2,3,4,6}, n in {2,3,5,7}` matched exact splitting to `4.72e-16` with zero Weyl/trace violations; lazy cycle `W_20` achieved `0.0` volatility and exact `sin^2(pi/20)` (`20.0x` gain over unnormalized `L_BC`); `Z_12` Fourier-Bhattacharyya inequality held across all 11 non-trivial characters.
- **Theorem 3.1 (Harmonic-Risk Duality & Saturation Rigidity):** 200 random channels matched posterior-covariance identities to `<= 2.13e-14`; all 4 regimes and 3 saturation classes verified in Table 1.
- **Theorem 4.1 (Factor-of-2 Le Cam Sandwich):** 150 random multi-input channels showed `0` violations and `Z_eps` at `eps = 1e-4` achieved `eta/LC = 1.99990000 = 2 - eps`.
- **Theorem 5.1 (Chernoff Exponents & Parity sech-Lattice Law):** Product-prior invariance to `1.11e-16`, finite-`d` Chebyshev sandwich verified `d = 1..7`, and `BSC(0.10)^d` at `d = 500, 501` matched `S_0(alpha)` and `S_1(alpha)` within `0.24%` and `0.27%`.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_sdpi_bhattacharyya.py`.
