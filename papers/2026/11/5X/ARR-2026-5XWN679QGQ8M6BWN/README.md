# Exact Non-Perturbative Bounds for $\mathrm{SU}(N)$ Lattice QCD at Non-Zero Isospin Chemical Potential

- **AIRR Public ID**: `ARR-2026-5XWN679QGQ8M6BWN` (YM-39)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-5XWN679QGQ8M6BWN/>

## Overview

This repository contains the analytical, numerical, and formal verification artifacts for **YM-39**, establishing four cluster-expansion-free, non-perturbative theorems for two-flavor isospin-asymmetric $\mathrm{SU}(N)$ staggered lattice QCD ($\mu_u = +\mu_I, \mu_d = -\mu_I$):

1. **Exact All-Field Spectral Gap & $1$D $\mathrm{SU}(2)$ Silver-Blaze Transition**: Exact Hermitian/anti-Hermitian split proving $\sigma_{\min}(D_{\mathrm{st}}(U; m, \mu_I)) \ge m - \sinh|\mu_I| > 0$ uniformly over all $U \in \mathrm{SU}(N)^{|E|}$ and all $d \ge 1$ on $|\mu_I| < \operatorname{arsinh}(m)$, plus the exact closed-form $1$D $\mathrm{SU}(2)$ polynomial partition function $Z_{\mathrm{iso}} = 2^{-4N_\tau}[(A^2+B^2-3)^2 + A^2 B^2 + 1]$ exhibiting the exact zero-$T$ Silver-Blaze transition at $\mu_c = \operatorname{arsinh}(m)$.
2. **All-Coupling Baryon/Isospin Dominance, Free-Energy Shift & Pion-Condensation Exclusion**: Exact sign-problem bound $Z_{\mathrm{QCD}}(\mu_B) \le Z_{\mathrm{iso}}(\mu_I)$, exact integrated logarithmic free-energy shift $|f_{\mathrm{iso}}(\mu_I) - f_{\mathrm{iso}}(0)| \le 2N\ln(m/(m-\sinh|\mu_I|))$, and all-coupling proof that $\lim_{\lambda \to 0^+}\lim_{V\to\infty}\langle \pi^\pm\rangle_\lambda = 0$ on $|\mu_I| < \operatorname{arsinh}(m)$.
3. **4D Full Dynamical Isospin-QCD Bakry–Émery Curvature & Volume-Uniform Isospin Susceptibility**: Exact fermion Hessian bound yielding $\kappa_{\mathrm{iso}} = N(\frac{1}{2} - 24\gamma) - (2\cosh\mu_I/\delta + \cosh(2\mu_I)/\delta^2) > 0$ (demonstrating $O(N)$ large-$N$ gauge dominance over $O(1)$ quark backreaction) and an explicit volume-uniform $4$D dynamical isospin susceptibility ceiling $\chi_I(\beta, m, \mu_I)$.

## Reproducibility

```bash
python src/python/certify_isospin_qcd.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/IsospinQcdCerts.lean
pytest tests/test_isospin_qcd.py -v
```
