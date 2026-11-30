# YM-48 (`ARR-2026-1XGC8ZEWBD8S7RZ9`): Exact Non-Perturbative Bounds for Two-Color SU(2) Lattice QCD at Finite Baryon Chemical Potential

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Summary of Certified Results
1. **Theorem 2.1 (Pseudoreal Kramers Positivity, All-Coupling Pressure Shift & Diquark Ward Identity):** Exact $\det D_{\mathrm{st}}(U; m, \mu) \ge 0$ for all $\mu \in \mathbb{R}$ and $N_f \ge 1$, subcritical spectral gap $\delta_\mu = m - \sinh|\mu| > 0$, pointwise baryon-density ceiling $|n_B(U)| \le 2\cosh\mu / \delta_\mu$, exact pressure shift $|p_{\mathrm{SU}(2)}(\beta, m, \mu) - p_{\mathrm{SU}(2)}(\beta, m, 0)| \le 2 N_f\ln(m/\delta_\mu)$, and all-$\mu$ Gor'kov--Nambu diquark Ward identity $\chi_{\mathrm{diq}} = \Delta_{\mathrm{diq}}/j$.
2. **Theorem 3.1 (Exact 1D SU(2) Partition Function & Silver-Blaze / Pauli Saturation):** Closed-form $Z_{1\mathrm{D}}^{\mathrm{SU}(2)}(N_\tau; m, \mu) = 2^{2-2N_\tau}(\cosh^2(N_\tau\operatorname{arsinh} m) + \sinh^2(N_\tau\mu) + \frac{1}{4})$ and $\langle n_B\rangle_{1\mathrm{D}}$ converging as $N_\tau \to \infty$ to the exact $0 \to 1 \to 2$ step function at $\mu_c = \operatorname{arsinh}(m)$.
3. **Theorem 4.1 (4D Dynamical Finite-Density Bakry--Emery Curvature):** Full dynamical 4D two-color finite-density curvature $\kappa_{\mathrm{SU}(2)} = (1 - 48\gamma) - N_f(\frac{\cosh\mu}{\delta_\mu} + \frac{\cosh(2\mu)}{2\delta_\mu^2}) > 0$ yielding $\mathrm{LSI}(\kappa_{\mathrm{SU}(2)})$ and volume-uniform $\chi_B^{\mathrm{disc}}$.

## Reproduction
```powershell
python src/python/certify_two_color_su2.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/TwoColorSu2DensityCerts.lean
pytest -q tests/test_two_color_su2.py
```
All 22 benchmark rows are certified at true 140-digit `mpmath.iv` precision (`mp.mp.dps = mp.iv.dps = 140`), cross-checked by 4/4 `pytest`, and their $10^{12}$-scaled integer inequalities are verified in standalone zero-axiom Lean 4.36.0.
