# ARR-2026-3M3D0JXMHQ8TCRPK (v1)

**Title:** The Vorticity-Immune Subspace, Kirchhoff Circulation Rank, and Exact Topological Obstructions to Non-Reversible Acceleration of Finite Markov Chains  
**Author:** Lluis Eriksson (ORCID: 0009-0006-7494-9040)  
**Canonical Manuscript:** paper.pdf (17 pages, SHA-256: fe861387619d55f5b7f3b2ac25673db1d66d22ed533408c4dc2b3f3bf8b15d4d)  
**Verification Repository:** https://github.com/lluiseriksson/kirchhoff-vorticity-markov (1.0.3)

## Verification Summary (ARR-VERIFY-1.0)
- **Schur-complement variance & holding-time decomposition (Theorem 2.1):** Verified across 25 random connected weighted graphs (
 in [5, 10]) to max relative error 2.78e-15 / 2.95e-15; shorted limit matches gamma = 1e4 to 1.05e-8.
- **Exhaustive Graph Atlas verification (Theorems 3.1, 4.2, 4.3(a), Remark 4.4):** Zero mismatches across all 1,252 vertex-non-empty non-isomorphic graphs (1 <= n <= 7) plus 213 connected Erdos-Renyi graphs (5 <= n <= 13).
- **50-digit mpmath Chebyshev trace formula (Theorem 5.1(b)):** Max absolute error 4.11e-48.
- **Automated test suite:** 4/4 pytests passing in 	ests/test_kirchhoff_vorticity.py.
