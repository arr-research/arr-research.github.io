# YM-25: Exact All-Coupling $\mathrm{SU}(2)$ Georgi–Glashow (Adjoint-Higgs) Lattice Yang–Mills Theory

- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-7MD056ZQEG9MZT71` (v1)
- **URL:** https://airr.science/papers/ARR-2026-7MD056ZQEG9MZT71/

## Summary of Main Results (Fixed Lattice Spacing $a = 1$, Cluster-Expansion-Free)

1. **Simultaneous $\kappa$-Uniform Fundamental Confinement and $\beta$-Independent Adjoint String Breaking (Theorem 2.1):** Because the adjoint-Higgs action preserves global $Z(\mathrm{SU}(2)) = \mathbb{Z}_2$ center symmetry at every $\kappa \in [0, \infty]$, Ginibre $\mathbb{Z}_2$ domination + Weighted-Kraft queue closure proves $\underline{\sigma}_{\mathrm{fund}}^{\mathrm{GG}}(d, \beta, \kappa) \ge -\ln(\tanh|\beta|/\rho_d^4) > 0$ uniformly across ALL $\kappa \in [0, \infty]$ (including the $\kappa = \infty$ compact $\mathrm{U}(1)$ London limit), while a single-site adjoint-Higgs Rayleigh–Ritz trial state on the Osterwalder–Seiler transfer matrix simultaneously proves $V_{\mathrm{adj}, L_s}^{\mathrm{GG}}(d, \beta, \kappa; R) \le 2\ln(1/m(\kappa)) + 8(d - 1)\kappa < \infty$ ($\sigma_{\mathrm{adj}} = 0$) for all $\beta \ge 0$ and $\kappa > 0$ via the exact Langevin function $m(\kappa) = \coth\kappa - 1/\kappa$.
2. **All-Coupling Free-Energy Enclosures & Compact $\mathrm{U}(1)$ London Reduction (Theorem 3.1):** $(U, \Phi)$-variable $d$-way axial-gauge Hölder upper bounds paired with exact factorized Abelian-Higgs unitary-gauge Gibbs–Bogoliubov lower bounds enclose $f_{\mathrm{GG}}(d, \beta, \kappa)$ across all $(\beta, \kappa) \in [0, \infty)^2$, recovering both $\kappa = 0$ pure $\mathrm{SU}(2)$ and the $\kappa \to \infty$ compact $\mathrm{U}(1)$ London limit.
3. **Sharp Bakry–Émery Ricci Curvature & Log-Sobolev Inequality (Theorem 4.1):** Exact unitary-gauge Hessian bound $|\operatorname{Hess}(-S_{\mathrm{Higgs}})(X, X)| \le 2\kappa\|X\|_{\mathrm{HS}}^2$ (attained sharply at $U = I_2, X = i\sigma_1$) yields $\kappa_{\mathrm{GG}} = 1 - 4(d - 1)\beta - 2\kappa > 0$ and $\operatorname{Var}_{\mathrm{GG}}(P_p) \le 2/\kappa_{\mathrm{GG}}$ uniformly in volume.

## Reproducibility & Verification

```bash
python src/python/certify_georgi_glashow.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/GeorgiGlashowCerts.lean
pytest -q
```
