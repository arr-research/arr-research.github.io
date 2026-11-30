# YM-74: Exact Non-Perturbative Bounds for Lattice QCD Staggered Kinetic-Hopping Chiral-Difference Correlators

**AIRR ID:** `ARR-2026-153QCQEGM68TZTH5`  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Rigorous, cluster-expansion-free non-perturbative bounds for Kogut–Susskind staggered temporal kinetic-hopping chiral-difference correlators $\widehat{\Delta}_{\mathrm{ch}}(t; U) = \widehat{C}_{KK}(t; U) - \widehat{C}_{K_5 K_5}(t; U)$ and integrated spectral-energy sum rules $\widehat{W}_{\mathrm{ch}}(U) = \sum_t \widehat{\Delta}_{\mathrm{ch}}(t; U)$ built from the temporal hopping slice $\mathcal{K}_D(t)$ ($\sum_t \mathcal{K}_D(t) = \not{D}_D$) and its $\varepsilon$-chiral partner $\mathcal{K}_D^{(5)}(t) = \varepsilon \mathcal{K}_D(t)$:
1. **All-coupling chiral-invariant cancellation & kinetic sum rule (Theorem 2.1):** Exact configuration-wise cancellation of the $\not{D} H^{-1}$ sector, strict contact positivity $|\widehat{\Delta}_{\mathrm{ch}}(t; U)| \le \widehat{\Delta}_{\mathrm{ch}}(0; U) \le 1/m^2$, reflection symmetry, and for all even $N_\tau \ge 4$ strict positivity $0 < \widehat{W}_{\mathrm{ch}}(U) \le 1/m^2$ plus the exact 1D identity $\widehat{W}_{\mathrm{ch}}^{1\mathrm{D}} = 2 m^2(\widehat{\zeta}_1 - m^2 \widehat{\zeta}_2) \le \min(1/2, 1/m^2)$.
2. **Exact 1D $\mathrm{SU}(2)$ flavor-ordering reversal & interior peak (Theorem 3.1):** Closed forms for $N_f \in \{0, 1, 2\}$ ($N_\tau \ge 4$ even), complete all-$N_f$ reversal from strictly decreasing chiral slope $\frac{4(N_f+1)}{4N_f+1} N_\tau$ (quenched $4 N_\tau m^2 - 6 N_\tau^2 m^3 + O(m^4)$) to strictly increasing linear heavy-quark Polyakov splitting $2 N_\tau N_f e^{-2 N_\tau\mu}$, and an interior intermediate-mass peak strictly below $1/2$.
3. **4D dynamical QCD Bakry–Émery concentration (Theorem 4.1):** Bare-mass chiral annihilation in $\delta(D^\dagger D)$ yielding gradient ceilings $(8m^2+16)/(NV m^6)$ for $\widehat{W}_{\mathrm{ch}}$ and $(8m^2+4)/(NV m^6)$ for $\widehat{\Delta}_{\mathrm{ch}}(t)$, $O(1/(N^2 V))$ variances, and $\Theta(N^2 V)$ Herbst concentration.

## Reproducibility
```powershell
python src/python/certify_weinberg_va.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/WeinbergVaCerts.lean
pytest tests/test_weinberg_va.py -v
```
