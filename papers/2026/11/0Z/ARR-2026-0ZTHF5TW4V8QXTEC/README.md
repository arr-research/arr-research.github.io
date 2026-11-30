# YM-75: Exact Non-Perturbative Bounds for Lattice QCD $\mathrm{U}(1)_A$ Isovector Scalar–Pseudoscalar Splitting

**AIRR ID:** `ARR-2026-0ZTHF5TW4V8QXTEC`  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Rigorous, cluster-expansion-free non-perturbative bounds for the staggered isovector $\mathrm{U}(1)_A$ chiral-splitting correlator $\widehat{\Delta}_{U(1)_A}(t; U) := \widehat{C}_\pi(t; U) - \widehat{C}_\delta(t; U)$ and integrated $\mathrm{U}(1)_A$ susceptibility $\widehat{\chi}_{U(1)_A}(U) := \widehat{\chi}_\pi(U) - \widehat{\chi}_\delta(U)$ in $\mathrm{SU}(N)$ lattice QCD ($N \ge 2$, $m > 0$):
1. **All-coupling $\mathrm{U}(1)_A$ positivity, susceptibility sum rule, and two-propagator Combes–Thomas envelope (Theorem 2.1):** Configuration-by-configuration positivity $\widehat{\Delta}_{U(1)_A}(t; U) = \frac{2m^2}{NV}\sum_s \|P_{s+t} H^{-1} P_s\|_{\HS}^2 \ge 0$, reflection symmetry, exact integrated sum rule $\widehat{\chi}_{U(1)_A}(U) = 2 m^2 \widehat{\zeta}_2(U) \in (0, 2/m^2]$, and exact two-propagator Combes–Thomas ceiling $\widehat{\Delta}_{U(1)_A}(t; U) \le 2 m^2 \Psi(d, m)^2$ proving $M_{U(1)_A} \ge 2\operatorname{arcsinh}(m)$ at arbitrary coupling $\beta \ge 0$.
2. **Exact $1$D $\mathrm{SU}(2)$ $\mathrm{U}(1)_A$ correlator, unconditional sea-quark suppression, and three-regime chiral restoration (Theorem 3.1):** Exact odd-$t$ vanishing, closed forms for $N_f \in \{0, 1, 2\}$ (including the exact rational $N_f = 2$ cancellation $\Delta_{U(1)_A}(t) = \frac{2(\sinh^2(\mu(N_\tau - t)) + \sinh^2(\mu t))}{(1+m^2)(\cosh^2(N_\tau\mu) + 1/4)}$), unconditional Chebyshev sea-quark suppression $\Delta_{U(1)_A}(N_f + 1) < \Delta_{U(1)_A}(N_f)$ for every $m > 0$ and even $t$, and the sharp three-regime $m \to 0^+$ transition ($N_f = 0$ non-analytic linear $2 N_\tau^2 m$, $N_f = 1$ quadratic with non-analytic cubic $-2 N_\tau^4 m^3$, $N_f \ge 2$ pure real-analytic even-in-$m$ restoration).
3. **Exponentially distance-decaying $4$D Bakry–Émery concentration (Theorem 4.1):** On even $4$D tori ($N_\mu \ge 4$, $\kappa_{\QCD} > 0$), $\|\nabla \widehat{\Delta}_{U(1)_A}(t)\|_{\HS}^2 \le \frac{32\,\Psi(d, m)^2}{N V m^2}$ and $\|\nabla\widehat{\chi}_{U(1)_A}\|_{\HS}^2 \le \frac{32}{N V m^6}$, yielding $\Theta(d^4 e^{-2\operatorname{arcsinh}(m)\,d}/(N^2 V))$ variance ceilings and $> 2.46 \times 10^8\times$ tightening at $m = 3, d = 8$.

## Reproducibility
```powershell
python src/python/certify_u1a_splitting.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/U1aSplittingCerts.lean
pytest tests/test_u1a_splitting.py -v
```
