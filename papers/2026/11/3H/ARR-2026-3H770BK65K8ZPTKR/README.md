# YM-77: Exact Non-Perturbative Bounds for Lattice Yang–Mills Gluon Energy–Momentum Tensor Correlators

**AIRR ID:** `ARR-2026-3H770BK65K8ZPTKR`  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Rigorous, cluster-expansion-free non-perturbative bounds for time-separated gluon energy–momentum tensor (EMT) correlators in $\mathrm{SU}(N)$ lattice Yang–Mills theory and QCD ($N \ge 2$):
1. **All-coupling $O_h$ cubic shear–bulk reflection-positivity duality & Meyer–Kubo midpoint ceilings (Theorem 2.1):** For pure-spatial magnetic bulk $\widehat{\mathcal{E}}_B(t)$ ($0^{++}$, $A_1^+$) and shear $\widehat{S}_{12}^{\mathrm{sp}}(t)$ ($2^{++}$, $E^+$) on any even $4$D torus at arbitrary $\beta \ge 0$, exact $O_h$ representation decomposition yields $C_{\mathrm{bulk}}^{\mathrm{sp}}(t) = 3(a(t) + 2 b(t)) \ge 0$, $C_{\mathrm{shear}}^{\mathrm{sp}}(t) = 2(a(t) - b(t)) \ge 0$, zero cross-correlation, universal plane-correlation window $-\frac{1}{2}a(t) \le b(t) \le a(t)$, exact duality $C_{\mathrm{bulk}}^{\mathrm{sp}}(t) + 3\, C_{\mathrm{shear}}^{\mathrm{sp}}(t) = 9\, a(t)$, reflection-positivity monotonicity and log-convexity, and the transport-subtracted Meyer–Kubo midpoint ceiling $C_\alpha^{\mathrm{sp}}(N_\tau/2) - w_0^{(\alpha)} \le \operatorname{sech}(M_\alpha N_\tau / 2)(C_\alpha^{\mathrm{sp}}(0) - w_0^{(\alpha)})$.
2. **Exact all-coupling $\mathrm{SU}(2)$ temporal gauge-cylinder transport-plateau & Casimir-ratio correlators (Theorem 3.1):** Exact Peter–Weyl / Clebsch–Gordan closed series for fundamental $C_{1/2}(t; \beta, N_\tau)$ and center-invariant adjoint $C_1(t; \beta, N_\tau)$, revealing an exact finite-temperature zero-frequency transport plateau $C_1^{\mathrm{plat}}(\beta, N_\tau) = \frac{1}{27}(1 - c_1(\beta)^{N_\tau}/Z_{\mathrm{cyl}}(\beta, N_\tau)) > 0$, self-contained Chu–Vandermonde proof of strict Bessel log-concavity $I_n(\beta)^2 > I_{n-1}(\beta)I_{n+1}(\beta)$ establishing the transport-subtracted Kubo midpoint inequality at every $\beta > 0$, and exact Casimir mass-ratio flow from $\lim_{\beta \to 0^+} M_1/M_{1/2} = 2$ to $\lim_{\beta \to \infty} M_1/M_{1/2} = 8/3 = C_2(1)/C_2(1/2)$.
3. **$4$D dynamical Bakry–Émery all-$t$ correlator ceilings & quadratic two-point estimator concentration (Theorem 4.1):** On even $4$D tori ($N_s, N_\tau \ge 4$, $\kappa_{\QCD} > 0$), $\|\nabla \widehat{S}_{12}^{\mathrm{sp}}(t)\|_{\HS}^2 \le \frac{24}{N N_s^3}$, $\|\nabla \widehat{\mathcal{E}}_B(t)\|_{\HS}^2 \le \frac{48}{N N_s^3}$, $\|\nabla \widehat{O}_{\mathrm{shear}}(t)\|_{\HS}^2 \le \frac{384}{N V}$, and $\|\nabla \widehat{O}_{\mathrm{bulk}}^{\mathrm{ctr}}(t)\|_{\HS}^2 \le \frac{1728}{N V}$, yielding explicit $O(1/(N^2 N_s^3))$ all-$t$ correlator ceilings $0 \le C_{\mathrm{shear}}^{\mathrm{sp}}(t) \le \frac{24}{N N_s^3 \kappa_{\mathrm{YM}}}$ and $O(1/(N^2 V))$ quadratic two-point estimator variances.

## Reproducibility
```powershell
python src/python/certify_gluon_emt.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/GluonEmtCerts.lean
pytest tests/test_gluon_emt.py -v
```
