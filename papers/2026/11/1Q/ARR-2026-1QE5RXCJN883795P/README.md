# YM-43 (`ARR-2026-1QE5RXCJN883795P`): Exact Non-Perturbative Meson, Baryon, and OZI-Suppression Bounds for SU(N) Lattice QCD

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Summary of Certified Results
1. **Theorem 2.1 (All-Coupling Weingarten Dominance & Periodic Combes--Thomas Mass Floors):** Pointwise pseudoscalar dominance and heavy--light arithmetic-mean inequality for all $\beta > 0$, plus zero-boundary-artifact periodic Combes--Thomas floors $M_{\Gamma_{12}}^{\mathrm{st}} \ge \operatorname{arsinh}(m_1) + \operatorname{arsinh}(m_2)$, $M_{\mathcal{B}_N}^{\mathrm{st}} \ge N\operatorname{arsinh}(m)$ and $M_{\Gamma_{12}}^{\mathrm{W}} \ge \ln(1+m_1)+\ln(1+m_2)$, $M_{\mathcal{B}_N}^{\mathrm{W}} \ge N\ln(1+m)$.
2. **Theorem 3.1 (Exact 1D Correlators):** Closed-form 1D staggered and Wilson meson and $N$-quark baryon correlators saturating all four Combes--Thomas decay exponents identically.
3. **Theorem 4.1 (4D Dynamical Bakry--Emery OZI & Mixing Suppression):** Full dynamical 4D $\mathrm{SU}(N)$ staggered QCD curvature $\kappa_{\mathrm{QCD}} > 0$ proving $\mathrm{Var}(\mathcal{O}_p) \le 4/(N\kappa_{\mathrm{QCD}}) = O(N^{-2})$, $\mathrm{Var}(L_y), \chi_{\mathrm{disc}} \le (2 N m^4 \kappa_{\mathrm{QCD}})^{-1} = O(N^{-2} m^{-4})$, and $|\mathrm{Cov}(\mathcal{O}_p, L_y)| \le \sqrt{2}/(N m^2 \kappa_{\mathrm{QCD}}) = O(N^{-2} m^{-2})$.

## Reproduction
```powershell
python src/python/certify_meson_baryon_ozi.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/MesonBaryonOziCerts.lean
pytest -q tests/test_meson_baryon_ozi.py
```
All 22 benchmarks are certified at true 140-digit `mpmath.iv` precision (`mp.mp.dps = mp.iv.dps = 140`), cross-checked by 4/4 `pytest`, and their $10^{12}$-scaled integer inequalities are verified in standalone zero-axiom Lean 4.36.0.
