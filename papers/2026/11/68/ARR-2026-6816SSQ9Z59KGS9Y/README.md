# Exact Bakry–Émery Ricci Curvature, Non-Asymptotic $O(1/N^2)$ Large-$N$ Wilson-Loop Factorization, Sub-Gaussian Concentration, and Schwinger–Dyson Plaquette Bounds in $d$-Dimensional $\mathrm{SU}(N)$ Lattice Yang–Mills Theory

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-6816SSQ9Z59KGS9Y` (v1)
- **URL:** `https://airr.science/papers/ARR-2026-6816SSQ9Z59KGS9Y/`

## Summary of Artifacts

- `paper/main.tex` / `paper/main.pdf`: Self-contained manuscript establishing: (1) exact Bakry–Émery Ricci curvature $\mathrm{Ric}_{\mathrm{SU}(N)^{|E|}} + \mathrm{Hess}(-S_W) \ge \frac{N}{2}(1 - 16(d - 1)\gamma)\,g_{\mathrm{HS}}$ ($\gamma = \beta/N^2 < \frac{1}{16(d-1)}$), yielding volume-uniform log-Sobolev, Poincaré, non-asymptotic $O(1/N^2)$ two-loop large-$N$ factorization, and sub-Gaussian Herbst concentration for arbitrary Wilson loops across all $N \ge 2$ and all lattice volumes; (2) exact all-coupling $\mathrm{U}(N)$ and $\mathrm{SU}(N)$ Schwinger–Dyson / Makeenko–Migdal single-plaquette loop equations and coupling-averaged $O(1/(N^2 |\mathcal{P}|))$ variance decay across all $\gamma > 0$; (3) 24 140-digit zero-quadrature benchmarks comparing Bakry–Émery bounds directly against exact finite-$N$ Weyl–Toeplitz single-plaquette variances.
- `src/python/certify_bakry_emery_largen.py` & `certificates/bakry_emery_largen_certs.json`: 24 benchmarks at 140-digit zero-quadrature `mpmath.iv`.
- `src/python/generate_lean.py` & `src/lean/BakryEmeryLargeNCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (4 theorems, `0` axioms).
- `tests/test_bakry_emery_largen.py`: End-to-end `pytest` verification including independent 50-digit cross-checks, Lean parity, and exact LaTeX table parity.
