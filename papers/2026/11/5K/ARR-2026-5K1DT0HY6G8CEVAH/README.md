# Exact All-Coupling Non-Perturbative Bounds for Lattice Yang–Mills Theory with Topological $\theta$-Term

- **AIRR Public ID**: `ARR-2026-5K1DT0HY6G8CEVAH` (YM-35)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-5K1DT0HY6G8CEVAH/>

## Overview

This repository contains the complete analytical, numerical, and formal verification artifacts for **YM-35**, establishing four cluster-expansion-free, non-perturbative theorems for lattice gauge theories with a topological $\theta$-term:

1. **Vafa–Witten Dominance, Imaginary-$\theta$ Convexity, and Exact $2$D Villain $\theta$-Vacuum**: General Vafa–Witten free-energy dominance $|Z_\Lambda(\beta,\theta)| \le Z_\Lambda(\beta, 0)$, strict convexity of $\psi_\Lambda(\beta, \theta_I) = |\Lambda|^{-1}\ln Z_\Lambda(\beta, i\theta_I)$, and exact closed-form solution of the $2$D $\mathrm{U}(1)$ Villain $\theta$-model on $\mathbb{T}_L^2$ ($\chi_t^{\mathrm{V}}(\beta) = \frac{1}{4\pi^2\beta}$, exact first-order Dashen CP-breaking transition at $\theta = \pi$).
2. **Exact Closed-Form Bessel Series for the $2$D Wilson $\mathrm{U}(1)$ $\theta$-Model**: Zero-quadrature series for $c_n^{\mathrm{W}}(\beta,\theta)$, exact topological susceptibility $\chi_t^{\mathrm{W}}(\beta) = \frac{1}{12} + \frac{1}{\pi^2 I_0(\beta)}\sum_{k=1}^\infty \frac{(-1)^k I_k(\beta)}{k^2}$, exact Dashen cusp degeneracy $c_0^{\mathrm{W}}(\beta,\pi) = c_1^{\mathrm{W}}(\beta,\pi)$, and certified large-$\beta$ convergence $4\pi^2\beta\chi_t^{\mathrm{W}}(\beta) \to 1$.
3. **Volume- and $N$-Uniform ($O(1)$ Witten–Veneziano Scaling) $4$D $\mathrm{SU}(N)$ Clover Topological Susceptibility & Sub-Gaussian Imaginary-$\theta$ Bounds**: Exact parity-odd $4$-leaf clover charge $Q_{\mathrm{clov}}(P_0 U) = -Q_{\mathrm{clov}}(U)$, sharp link gradient bound $\|\nabla_e Q_{\mathrm{clov}}\|_{\mathrm{HS}} \le \frac{3\sqrt{N}}{2\pi^2}$, Bakry–Émery Poincaré bound $\chi_t^{\mathrm{clov}}(\gamma, N) \le \frac{9}{\pi^4\kappa_0(4,\gamma)}$, and Herbst imaginary-$\theta$ excess bound $\psi_\Lambda(\gamma,\theta_I) - \psi_\Lambda(\gamma, 0) \le \frac{9}{2\pi^4\kappa_0(4,\gamma)}\theta_I^2$ uniform in $|\Lambda|$ and $N \ge 2$.
4. **All-Coupling $4$D $\mathrm{SU}(N)$ Admissible Clover Density & Imaginary-$\theta$ Free-Energy Shift Bounds**: Pointwise bound $|q_{\mathrm{clov}}(x)| \le \frac{3N}{4\pi^2}\varepsilon^2$ on Lüscher's admissible set $\mathcal{U}_\varepsilon$ and exact all-coupling shift $|\psi_{\Lambda,\varepsilon}(\beta, \theta_I) - \psi_{\Lambda,\varepsilon}(\beta, 0)| \le \frac{3N}{4\pi^2}\varepsilon^2|\theta_I|$.

## Reproducibility

```bash
python src/python/certify_theta_vacuum.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/ThetaVacuumCerts.lean
pytest tests/test_theta_vacuum.py -v
```
