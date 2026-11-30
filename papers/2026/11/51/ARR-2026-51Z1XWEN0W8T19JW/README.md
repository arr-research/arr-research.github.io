# YM-87 (`ARR-2026-51Z1XWEN0W8T19JW`): Exact Non-Perturbative Bounds for Lattice QCD Vector-Meson ($\rho$) Correlators and Pseudoscalar--Vector Weingarten Splittings

**Author:** Lluís Eriksson (`Independent Researcher, Östersund, Sweden`)  
**Repository / Paper ID:** `ARR-2026-51Z1XWEN0W8T19JW`

## Overview
Cluster-expansion-free constructive bounds and certified benchmarks for lattice QCD local staggered vector-meson ($\rho_k$) correlators, pseudoscalar ($\pi$) dominance, and Weingarten $\pi$--$\rho_k$ splittings:

1. **Theorem 2.1 (All-Coupling 4D Weingarten Dominance, Exact Parity-Block Splitting & Combes--Thomas Ceilings):** For any $D$-dimensional periodic-spatial / anti-periodic-temporal $\mathrm{SU}(N)$ gauge configuration $U$, bare mass $m > 0$, and spatial polarization $k \in \{1,\dots,D-1\}$,
   $$|C_{\rho_k}(t; U)| \le C_\pi(t; U) \le \Phi(d(t), m)^2, \qquad \Delta_{\pi-\rho_k}(t; U) := C_\pi(t; U) - C_{\rho_k}(t; U) = \frac{2}{NV}\sum_{\substack{x, y : y_D - x_D \equiv t \\ x_k \not\equiv y_k \pmod{2}}} \|G(y, x; U)\|_{\mathrm{HS}}^2 \ge 0,$$
   together with the exact susceptibility Ward identity $\sum_{t=0}^{N_\tau - 1} C_\pi(t; U) = \Sigma(U)/m \ge \sum_{t=0}^{N_\tau - 1} C_{\rho_k}(t; U)$.
2. **Theorem 3.1 (Exact 2D Staggered $\pi$--$\rho_1$ Splitting & Exact 1D $\mathrm{SU}(2)/\mathrm{SU}(3)$ $N_f=2$ Algebraic Closed Forms):** Exact quadratic-radical evaluation of $C_\pi^{2\mathrm{D}}(t)$, $C_{\rho_1}^{2\mathrm{D}}(t)$, and $\Delta_{\pi-\rho_1}^{2\mathrm{D}}(t)$ for $N_s \in \{4, 6, 8, 12\}$ (revealing exact odd-$t$ equality $C_{\rho_1}^{2\mathrm{D}}(t) = C_\pi^{2\mathrm{D}}(t)$ and even-$t$ splitting with a light-quark sign change of $C_{\rho_1}^{2\mathrm{D}}(0)$ at $m_* \approx 0.380$ for $N_s=6, N_\tau=8$), plus exact rational Weyl polynomials for 1D anti-periodic $\mathrm{SU}(2)/\mathrm{SU}(3)$ $N_f = 2$.
3. **Theorem 4.1 (4D Bakry--Émery Exponentially Distance-Decaying Concentration):** At strong coupling $\kappa_{\mathrm{QCD}} := N(\frac{1}{2} - 24\gamma) - \frac{N_f(m+1)}{2m^2} > 0$,
   $$N V\,\mathrm{Var}(C_{\rho_k}(t)) \le \frac{B(t, m)}{\kappa_{\mathrm{QCD}}}, \qquad N V\,\mathrm{Var}(\Delta_{\pi-\rho_k}(t)) \le \frac{4 B(t, m)}{\kappa_{\mathrm{QCD}}},$$
   with $B(t, m) = 4\,\Phi(t, m)^2\big(\frac{1}{2}\Phi(t/2, m)^4 + \Phi(\max(t-1,0)/2, m)^4\big)$, yielding monotone exponential decay at asymptotic rate $4\operatorname{arcsinh}(m)$ and a certified $> 3.69 \times 10^{11}\times$ gain over the distance-independent $6/m^6$ ceiling at $m = 3, t = 6$.

## Reproducing All Artifacts
```powershell
python code/certify_vector_rho.py        # 140-digit purely algebraic interval certificates (24 rows)
python code/generate_lean.py             # Generates standalone Lean 4.36.0 checker
lean -DwarningAsError=true lean/VectorRhoCerts.lean   # 4/4 theorems, 0 warnings, 0 axioms
pytest -v tests/test_vector_rho.py       # 4/4 independent numerical / 4D SU(3) FD / MC / 100-digit tests
tectonic paper/main.tex                  # Builds paper/main.pdf
```
