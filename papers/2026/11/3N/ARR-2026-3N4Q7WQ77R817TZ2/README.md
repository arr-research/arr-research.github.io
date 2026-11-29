# ARR-2026-3N4Q7WQ77R817TZ2 (v1)

**Title:** Constant-Curvature Embeddability Spectra of Finite Metric Spaces: The Leaf-Tree Dichotomy, Sharp Gromov Curvature Ceilings, Unified Non-Euclidean Descartes Laws, and Canonical Phase Spectra  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (18 pages, SHA-256: `5e50892b69722e2d169161666c1d054806c450044317ccc55093bd3c17ce66cd`)  
**Verification Repository:** https://github.com/lluiseriksson/curvature-embeddability-spectra (`v1.0.5`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.1 (Exponential Ptolemy Inequality & Sharp Gromov Ceiling):** 10,000 random 4-point configurations in H^4_{-1} gave max Ptolemy ratio `0.99493689 <= 1` and `max delta = 0.64122830 < log 2`; 40-digit `mpmath` ideal regular quads at `r = 0.999999` attained `log 2 - delta = 5.000e-13`.
- **Theorem 3.2 (Complete Asymptotic Hyperbolic Embeddability Dichotomy):** 300/300 random ultrametrics (`n in {4,5,6,8}`, `K in [-100, 0]`) passed with `K_0 = 0`; 100/100 random strict leaf-trees (`n in {4,5,6,7}`, including 14 purely hyperbolic leaf-trees) satisfied `kappa_0 <= log(sqrt(n)+1)/(2 w_min)` with max ratio `0.318983`; 40-digit eigensolver confirmed `lambda_2(H(kappa)) > 0` for `K_{1,3}` and a degree-2 subdivided star.
- **Theorem 4.1 (Unified Non-Euclidean Descartes Law & Global Strict Monotonicity):** 1,275/1,275 exact star-curvature matches across 75 random stars (`n in {3,4,5,6,8}`, with 40-digit `mpmath` fallback when `kappa*diam > 12`), `min f_S'(K)/(2(n-2)) = 2.277941 >= 1`, and `max |K_*|/(|D_0|/(2(n-2))) = 0.396608 <= 1` (`0.456315` on regular simplex in Table 1).
- **Theorem 5.1 & Conjecture 5.2 (Six-Phase Taxonomy & Connectedness):** Exact singleton spectra for `C_4`-`C_8`, empty spectra for `Q_3, Q_4`, all 5 Klein-4 regimes in Table 2, and 1,200/1,200 random 4-, 5-, and 6-point metrics connected (`0` counterexamples).
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_curvature_embeddability.py`.
