# YM-72: Exact Non-Perturbative Bounds for Lattice QCD Dirac Spectral Moments

**AIRR ID:** `ARR-2026-4A2ZZQQ48E8TMSC6`  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Rigorous, cluster-expansion-free non-perturbative bounds for Kogut–Susskind staggered Dirac spectral moments $\widehat{\zeta}_p(U) = \frac{1}{NV}\operatorname{Tr}((D(U)^\dagger D(U))^{-p})$:
1. **All-coupling operator identities (Theorem 2.1):** Exact mass-derivative recursion $\widehat{\zeta}_{p+1} = -\frac{1}{2pm}\partial_m \widehat{\zeta}_p$, pseudoscalar susceptibility identity $\widehat{\zeta}_1 = \frac{1}{m}\widehat{\chi}_{\mathrm{ch}} = \sum_t \widehat{C}_{PP}(t)$, exact configuration-wise and ensemble-averaged Hölder log-convexity $\zeta_p^2 \le \zeta_{p-1}\zeta_{p+1}$, and universal Leutwyler–Smilga floor $\mathrm{LS}_2 = \zeta_2/\zeta_1^2 \ge 1$.
2. **Exact 1D $\mathrm{SU}(2)$ Leutwyler–Smilga finiteness threshold (Theorem 3.1):** Closed forms for $N_f \in \{0, 1, 2\}$, exact finiteness threshold $p \le 2 N_f + 1$ with $\Theta(m^{-(2p - 4 N_f - 3)})$ divergence for $p \ge 2 N_f + 2$, quenched $\zeta_2 \sim N_\tau^2/m$ blow-up vs. exact rational dynamical chiral limits $\zeta_2(0^+)$ and $\mathrm{LS}_2(0^+) \to \frac{N_\tau^2+8}{6N_\tau}$.
3. **4D dynamical QCD Bakry–Émery concentration (Theorem 4.1):** Exact chiral annihilation of $\pm m\,\delta\not{D}$ in $\delta(D^\dagger D)$ yielding sharp all-$p$ gradient ceilings $\|\nabla\widehat{\zeta}_p\|_{\mathrm{HS}}^2 \le \frac{2p^2(2p+1)^{2p+1}}{(2p+2)^{2p+2} NV m^{4p+2}}$ ($A_1 = \frac{27}{128}$, $A_2 = \frac{3125}{5832}$), $O(1/(N^2 V))$ variances, and $\Theta(N^2 V)$ Herbst concentration.

## Reproducibility
```powershell
python src/python/certify_dirac_spectral_moments.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/DiracSpectralMomentsCerts.lean
pytest tests/test_dirac_spectral_moments.py -v
```
