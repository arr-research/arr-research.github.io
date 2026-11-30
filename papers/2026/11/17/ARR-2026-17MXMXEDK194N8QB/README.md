# YM-76: Exact Non-Perturbative Bounds for Lattice QCD N-Quark Baryon (Nucleon) Correlators

**AIRR ID:** `ARR-2026-17MXMXEDK194N8QB`  
**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Rigorous, cluster-expansion-free non-perturbative bounds for local color-singlet $N$-quark staggered baryon correlators $\widehat{C}_B(t; U)$ in $\mathrm{SU}(N)$ lattice QCD ($N \ge 2$, $m > 0$):
1. **All-coupling Weingarten & Combes–Thomas baryon–pion hierarchy (Theorem 2.1):** Configuration-wise fixed-source Weingarten inequality $|\widehat{C}_B^{(x)}(t; U)| \le \widehat{C}_{PP}^{(x)}(t; U)^{N/2}$, unconditional Jensen-free dynamical-expectation hierarchy $|\langle \widehat{C}_B(t) \rangle| \le \Phi(d, m)^{N-2}\langle \widehat{C}_{PP}(t) \rangle \le \Phi(d, m)^N$, and exact all-coupling mass floors $M_B \ge M_\pi + (N-2)\operatorname{arcsinh}(m)$ and $M_B \ge N\operatorname{arcsinh}(m)$ (in $\mathrm{SU}(3)$, $M_N \ge M_\pi + \operatorname{arcsinh}(m)$ and $M_N \ge 3\operatorname{arcsinh}(m)$).
2. **Exact all-$N$ 1D $\mathrm{SU}(N)$ $N_f = 1$ Schur-orthogonality baryon correlator (Theorem 3.1):** Exact closed form $C_B(t; m, N_\tau, N, N_f = 1) = \frac{2^N}{\cosh^N\mu}\frac{A_t^N + B_t^N}{\sinh((N+1)N_\tau\mu)/\sinh(N_\tau\mu) + 2}$ for every $N \ge 2$, proving exact $N_\tau \to \infty$ saturation of $M_B = N\operatorname{arcsinh}(m)$, exact fermionic-vs-bosonic midpoint dichotomy ($C_B(N_\tau/2) = 0$ identically for odd $N$ and $4 \mid N_\tau$ vs. strictly positive for even $N$ or $N_\tau \equiv 2 \pmod 4$), and exact rational chiral odd-$t$ plateau $2^{N+1}/(N+3)$.
3. **Exponentially distance-decaying 4D Jacobi-adjugate Bakry–Émery concentration (Theorem 4.1):** Combining Jacobi's determinant variation, a sharp cyclic adjugate Hilbert–Schmidt inequality $\|\operatorname{adj}(A)\|_{\HS}^2 \le \|A\|_{\op}^{2N-4}\|A\|_{\HS}^2$, and Combes–Thomas slice bounds proves $\|\nabla \widehat{C}_B(t)\|_{\HS}^2 \le \frac{N\,\Phi(d, m)^{2N-2}}{2 V m^4}$, yielding $\Theta(d^{2N-2} e^{-2(N-1)\operatorname{arcsinh}(m)\,d}/V)$ variance ceilings and $\Theta(d^{-(2N-2)} e^{2(N-1)\operatorname{arcsinh}(m)\,d})$ Herbst rates ($> 2.46 \times 10^8\times$ tightening for $\mathrm{SU}(3)$ nucleons at $m = 3, d = 4$).

## Reproducibility
```powershell
python src/python/certify_baryon_correlator.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/BaryonCorrelatorCerts.lean
pytest tests/test_baryon_correlator.py -v
```
