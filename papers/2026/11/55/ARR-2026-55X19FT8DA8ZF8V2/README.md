# YM-73: Exact Non-Perturbative Bounds for Lattice QCD Spatial Meson Screening Correlators

**AIRR ID:** `ARR-2026-55X19FT8DA8ZF8V2`  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Rigorous, cluster-expansion-free non-perturbative bounds for finite-temperature spatial pseudoscalar meson screening correlators $\widehat{C}_{PP}^{\mathrm{scr}}(z; U)$ of Kogut–Susskind staggered fermions:
1. **All-coupling Combes–Thomas exponential screening bound (Theorem 2.1):** Configuration-wise ceiling $\widehat{C}_{PP}^{\mathrm{scr}}(z; U) \le \Phi(d_{N_z}(z, 0), m)^2$ with closed-form algebraic optimizer $e^{\alpha_*(d, m)} = \frac{d m + \sqrt{d^2(m^2+1) - 1}}{d + 1}$ ($d m > 1$), universal screening mass floor $M_{\mathrm{scr}} \ge 2\operatorname{arcsinh}(m)$ at every $\beta \ge 0$, reflection symmetry, and susceptibility sum rule $\sum_z \widehat{C}_{PP}^{\mathrm{scr}}(z; U) = \frac{1}{m}\widehat{\chi}_{\mathrm{ch}}(U)$.
2. **Exact $(1+1)$D Matsubara–Polyakov $2\pi T$ threshold and center-twist collapse (Theorem 3.1):** Exact all-$z$ single-exponential mode expansion for static $\mathrm{SU}(2)$ Polyakov holonomy $W = \operatorname{diag}(e^{i\theta}, e^{-i\theta})$, exact screening mass $M_{\mathrm{scr}}(\theta) = 2\operatorname{arcsinh}\!\sqrt{m^2 + \sin^2\frac{\pi-\theta}{N_\tau}}$ interpolating from $2\pi T$ ($\theta=0$) to $2\operatorname{arcsinh}(m)$ ($\theta=\pi$), and Chebyshev sea-quark/Polyakov enhancement.
3. **Exponentially distance-decaying 4D Bakry–Émery concentration (Theorem 4.1):** Combining Combes–Thomas slice norms with orthogonal-slice decomposition proves $V\operatorname{Var}(\widehat{C}_{PP}^{\mathrm{scr}}(z)) \le 2\Phi(d, m)^2/(N m^4 \kappa_{\mathrm{QCD}})$ and Herbst rate $c_{\mathrm{scr}}(z) = \Omega(N^2 e^{2\operatorname{arcsinh}(m)\,d})$, yielding $> 15{,}705\times$ tightening at $m = 3, d = 4$.

## Reproducibility
```powershell
python src/python/certify_meson_screening.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/MesonScreeningCerts.lean
pytest tests/test_meson_screening.py -v
```
