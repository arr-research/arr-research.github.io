# ARR-2026-11XGR6WRJ28K9SMJ (v1)

**Title:** Repulsion-Laplacian Variance Decomposition, Sharp Signed/Unsigned Sub-Gaussian Concentration, Canonical-Correlation Conditioning, and Trace-Finsler Stability of Determinantal Point Processes  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (10 pages, SHA-256: `0979ad1e2a15f969711f106899b2967c5da843c1114011cc675e28e8c99e4bcb`)  
**Verification Repository:** https://github.com/lluiseriksson/dpp-repulsion-geometry (`v1.0.1`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.1 (Repulsion-Laplacian Variance Decomposition):** 45 exact 2^n enumerations matched variance to 1.78e-15 and projection boundary-cut hyperuniformity to 2.22e-16, with 0 signed/unsigned ceiling violations.
- **Theorem 3.1 (Exponential-Tilting Closure & Sub-Gaussian Concentration):** 30 DPPs (including projection DPPs) matched tilted marginals to 5.55e-16 with 0 sub-Gaussian CGF violations.
- **Theorem 4.1 (Schur Conditioning & Canonical-Correlation Law):** 50 L-ensembles matched Schur marginals to 3.89e-16, repulsion trace drop to 6.66e-16, and canonical-correlation inclusion law to 2.08e-17.
- **Theorem 5.1 (Trace-Finsler Isometry & Stability):** 60 L-ensemble pairs showed 0 Hilbert/TV/Jeffreys violations, with exact isometry d_H = d_1 on all diagonal and Loewner-ordered non-commuting pairs.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_dpp_geometry.py`.
