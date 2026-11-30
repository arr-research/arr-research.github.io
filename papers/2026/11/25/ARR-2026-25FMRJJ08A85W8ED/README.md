# Exact Non-Perturbative Bounds for $\mathrm{SU}(N)$ Lattice Yang–Mills Theory with Schrödinger-Functional and Open Boundary Conditions

- **AIRR Public ID**: `ARR-2026-25FMRJJ08A85W8ED` (YM-37)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-25FMRJJ08A85W8ED/>

## Overview

This repository contains the analytical, numerical, and formal verification artifacts for **YM-37**, establishing four cluster-expansion-free, non-perturbative theorems for $\mathrm{SU}(N)$ lattice Yang–Mills theory under Schrödinger-Functional (SF) and Open Boundary Conditions (OBC):

1. **Exact $2$D $\mathrm{SU}(N)$ Schrödinger Functional & $\mathrm{SU}(2)$ Non-Perturbative Running Coupling**: Exact character-expansion partition function $Z_{\mathrm{SF}}^{(2\mathrm{D})}(C, C'; \beta, L, T) = \sum_R \lambda_R(\beta)^{LT}\chi_R(C)\overline{\chi_R(C')}$, exact zero-quadrature Bessel series for $\bar{g}_{\mathrm{SF}}^2(\beta, L, T; \pi/4)$ across the strong-to-weak crossover, and exact $2$D $\mathrm{U}(1)$ Villain proof that OBC eliminates finite-volume topological freezing identically ($\chi_t^{\mathrm{OBC}} = (4\pi^2\beta)^{-1} > \chi_t^{\mathrm{PBC}}$ for all $V \ge 1$).
2. **All-Coupling Transfer-Matrix Bracket & $O(1/T)$ Boundary-to-Bulk Convergence ($d \ge 2$, $N \ge 2$)**: Elementary self-contained proof of Osterwalder–Seiler transfer-matrix positivity $\mathcal{T} \ge 0$, establishing the exact all-coupling two-sided free-energy bracket $f_{\mathrm{OBC}}(\beta, L, T) \le f_\infty(\beta, L) \le f_{\mathrm{PBC}}(\beta, L, T)$, SF diamagnetic positivity $Z_{\mathrm{SF}}^{\mathrm{sym}}(W, W') \le \sqrt{Z_{\mathrm{SF}}^{\mathrm{sym}}(W, W) Z_{\mathrm{SF}}^{\mathrm{sym}}(W', W')}$, and $L$-/$N$-uniform $O(1/T)$ convergence $0 \le f_{\mathrm{PBC}} - f_{\mathrm{OBC}} \le \frac{\beta}{T}[d - 1 + \frac{1}{2}\binom{d-1}{2}]$ ($= \frac{9\beta}{2T}$ in $d=4$).
3. **4D $\mathrm{SU}(N)$ Boundary-Enhanced Bakry–Émery Curvature & Weighted Poincaré Inequality**: Exact dynamical-link Hessian bounds proving strictly enhanced boundary Ricci curvature ($\kappa_{\mathrm{bdry}}^{\mathrm{OBC}} = N(\frac{1}{2} - 12\gamma)$ and $\kappa_{\mathrm{bdry}}^{\mathrm{SF}} = N(\frac{1}{2} - 18\gamma)$ vs bulk $\kappa_{\mathrm{bulk}} = N(\frac{1}{2} - 24\gamma)$), a 3-line site-weighted Bakry–Émery Poincaré inequality sharpening the $4$D SF boundary-response variance bound $\operatorname{Var}_\eta(\partial_\eta S_{\mathrm{SF}})$ by up to $2.94\times$, and an exact $O(1)$ Witten–Veneziano bound $\chi_t^{\mathrm{OBC}} \le 9/(\pi^4 \tilde{\kappa}_{\mathrm{bulk}})$ with zero boundary penalty.

## Reproducibility

```bash
python src/python/certify_sf_obc.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/SchrodingerFunctionalObcCerts.lean
pytest tests/test_sf_obc.py -v
```
