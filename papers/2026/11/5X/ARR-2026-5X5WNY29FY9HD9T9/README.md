# Exact All-Coupling Static Potential Concavity, Plaquette-to-Tension Upper Bounds $\sigma_{\mathrm{fund}} \le -\ln P_d$, and Universal Adjoint String Breaking $\sigma_{\mathrm{adj}} = 0$ in $d$-Dimensional $\mathrm{SU}(N)$ Lattice Yang--Mills Theory

- **AIRR ID**: `ARR-2026-5X5WNY29FY9HD9T9`
- **URL**: https://airr.science/papers/ARR-2026-5X5WNY29FY9HD9T9/
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary

This repository contains the complete LaTeX manuscript, $140$-digit zero-quadrature `mpmath.iv` certifier (`src/python/certify_potential_screening.py`), independent `pytest` verification suite (`tests/test_potential_screening.py`), and standalone zero-import, zero-axiom Lean 4.36.0 verifier (`src/lean/PotentialScreeningCerts.lean`) proving three non-perturbative all-coupling theorems for $d$-dimensional ($d \ge 3$) $\mathrm{SU}(N)$ ($N \ge 2$) Wilson lattice Yang--Mills theory:

1. **Exact Site- and Bond-Hyperplane Reflection-Positive Rectangular Wilson-Loop Log-Convexity & Plaquette-to-Tension Bound**: Proves $W_\lambda(R, T)^2 \le W_\lambda(R-1, T) W_\lambda(R+1, T)$ and $W_\lambda(R, T)^2 \le W_\lambda(R, T-1) W_\lambda(R, T+1)$ for all $G \in \{\mathrm{SU}(N), \mathrm{U}(N)\}$, all irreps $\lambda$, and all $\beta > 0$, yielding Bachas potential concavity/monotonicity and $\sigma_\lambda \le V_\lambda(R)/R \le (-\ln W_\lambda(R, T))/(RT) \le -\ln W_\lambda(1, 1)$.
2. **All-Coupling Fundamental String-Tension Upper Bound & Explicit Weak-Coupling Decay**: Identifying $W_{\mathrm{fund}}(1, 1) = P_d(G, \beta)$ and combining with $(d-1)$-ladder / axial-gauge Gibbs--Bogoliubov convexity lower bounds yields $\sigma_{\mathrm{fund}}(G, d, \beta) \le -\ln P_d^{\mathrm{lo}}(G, \beta) \le \frac{\dim G}{d}\frac{\ln\beta}{\beta} + O(\beta^{-1}) \to 0$ as $\beta \to \infty$ for all $d \ge 2, N \ge 2$.
3. **Universal All-Coupling Adjoint String Breaking for General $\mathrm{SU}(N)$ ($N \ge 2$, $d \ge 3$)**: Using the $\mathrm{PSU}(N)$-invariant adjoint plaquette field $\widetilde F^a(U) := \sum_{b, c} f_{abc} R_{bc}(U)$ (exact $L^2$ norm $\frac{N}{N^2 - 1}$ and exact 8-link Peter--Weyl eigenvalue $c_{\mathrm{adj}}(\mathrm{SU}(N), \beta)^8 > 0$), proves the volume- and distance-uniform bound $V_{\mathrm{adj}, L_s}(\mathrm{SU}(N), d, \beta; R) \le 8\ln(e^\beta / c_{\mathrm{adj}}(\mathrm{SU}(N), \beta)) + 4(8d - 19)\beta < \infty$, hence $\sigma_{\mathrm{adj}}(\mathrm{SU}(N), d, \beta) = 0$ unconditionally for all $N \ge 2, d \ge 3, \beta > 0$.
