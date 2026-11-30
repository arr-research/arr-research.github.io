# Exact All-Coupling Non-Perturbative Bounds for Lüscher's Lattice Yang–Mills Gradient Flow (Wilson Flow) on $\mathrm{SU}(N)^{|E|}$

- **AIRR Public ID**: `ARR-2026-7YZ5JKPDJ895XVC1` (YM-33)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-7YZ5JKPDJ895XVC1/>

## Overview

This repository contains the complete, reproducible analytical, numerical, and formal verification artifacts for **YM-33**, proving exact non-perturbative bounds for Lüscher's lattice Yang–Mills gradient flow (Wilson flow) on $\mathrm{SU}(N)^{|E|}$ across all dimensions $d \ge 2$ and all colors $N \ge 2$, without perturbative expansions, cluster expansions, numerical quadrature, or black-box special functions:

1. **Exact Liouville Laplacian Identity & Volume-Independent $N$-Uniform Two-Sided Lipschitz Envelopes** on $\mathrm{SU}(N)^{|E|}$:
   - Exact Laplace–Beltrami identity $N\Delta_{\mathrm{LB}} S_W(V) = 4(N^2 - 1)(|P| - S_W(V))$ and exact Jacobian contraction bounds for every finite lattice $\Lambda$ and flow time $\tau \ge 0$.
   - Exact $N$-independent Riemannian Hessian bound $\|N\,\mathrm{Hess}\,S_W(V)\|_{\mathrm{op}} \le 8(d-1)$ implying two-sided diffeomorphism distortion $e^{-8(d-1)\tau} \le \|d\Phi_\tau(V)[X]\|_{\mathrm{HS}}/\|X\|_{\mathrm{HS}} \le e^{8(d-1)\tau}$ uniformly in lattice volume and $N \ge 2$.
2. **Exact Closed-Form $2$D $\mathrm{SU}(2)$ Haar-Initialized Gradient Flow & Lüscher Trivializing-Map Free-Energy Bounds**:
   - Exact flowed energy $E_{\mathrm{flow}}^{2\mathrm{D}}(0,\tau) = \frac{2x^2(3+x)}{(1+x)^3}$ ($x = e^{-4\tau}$) proved by 4-term Poisson-kernel Fourier orthogonality.
   - Exact closed-form Kullback–Leibler divergence $D_{\mathrm{KL}}(\mu_\tau^{(1)} \| \mu_{\mathrm{Haar}}^{(1)}) = 12\tau - 6\ln(\frac{2}{1+x}) + \frac{3(1-x)^2}{2(1+x)^2}$ proved directly from the exact Liouville identity $\frac{d}{d\tau} D_{\mathrm{KL}} = 12(1 - E_{\mathrm{flow}}^{2\mathrm{D}})$.
   - Exact lifting to any open $2$D lattice via a maximal-tree trivializing diffeomorphism $\widetilde{\Psi}_\tau$, yielding rigorous all-coupling free-energy lower bounds within $0.15\%$ of the exact thermodynamic free energy at $\beta = 500$.
3. **Exact Pushforward Log-Sobolev Inequality, Herbst Concentration, and $O(1/N^2)$ Planar Variance Bounds for Lüscher's $\tau^2 E_p(\tau)$**:
   - Volume-uniform pushforward LSI constant $\rho_{\mathrm{LS}}(\tau)/N \ge \kappa_0(d,\gamma) e^{-16(d-1)\tau}$ for all $N \ge 2$, $\gamma < \frac{1}{16(d-1)}$, and all $\tau \ge 0$.
   - Non-perturbative $O(1/N^2)$ variance bound $N^2 \operatorname{Var}_{\mu_\tau}(\tau^2 E_p) \le 4\tau^4 e^{16(d-1)\tau}/\kappa_0(d,\gamma)$ and sub-Gaussian Herbst concentration uniformly in lattice volume.

## Reproducibility

```bash
python src/python/certify_gradient_flow.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/GradientFlowCerts.lean
pytest tests/test_gradient_flow.py -v
```
