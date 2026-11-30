# YM-89 (`ARR-2026-4KD9JT8Z049YBTE3`): Exact Non-Perturbative Bounds for Finite-Temperature Lattice QCD Quark--Gluon Plasma Energy Density, Pressure, and Enthalpy Anisotropy

**Author:** Lluís Eriksson (`Independent Researcher, Östersund, Sweden`)  
**Repository / Paper ID:** `ARR-2026-4KD9JT8Z049YBTE3`

## Overview
Cluster-expansion-free constructive bounds and certified benchmarks for finite-temperature lattice QCD quark temporal kinetic energy density $\varepsilon_F(U)$, spatial kinetic density $\sigma_{\mathrm{sp}}(U)$, UV-finite QGP enthalpy/entropy anisotropy $\mathcal{A}_F(U) := \varepsilon_F(U) - \frac{1}{D-1}\sigma_{\mathrm{sp}}(U)$, and thermal pressure factor $E_P(T)$:

1. **Theorem 2.1 (Configuration-Wise Energy--Pressure Sum Rule & Chiral Static-Magnetic Sector Floors):** For every $U \in \mathrm{SU}(N)^{|E|}$ and $m > 0$, $\varepsilon_F(U), \sigma_{\mathrm{sp}}(U) \in \mathbb{R}$, $m\Sigma(U) + \sigma_{\mathrm{sp}}(U) + \varepsilon_F(U) \equiv 1$, $|\varepsilon_F(U)| \le \frac{1}{2m}$, $|\sigma_{\mathrm{sp}}(U)| \le \frac{D-1}{2m}$, and $0 \le 1 - m\Sigma(U) \le \frac{D^2}{m^2 + D^2}$. Moreover, in arbitrary static non-Abelian $(D-1)$-dimensional magnetic backgrounds ($U_D = I_N$, including exact $m = 0$), anticommutation $\{D_D, D_{\mathrm{sp}}\} = 0$ enforces strict positivity and explicit Matsubara lower/upper bounds on $\varepsilon_F(U_{\mathrm{sp}}, I_N)$.
2. **Theorem 3.1 (Exact $2$D Thermal QGP Anisotropy & Exact $1$D $\mathrm{SU}(2)/\mathrm{SU}(3)$ $N_f = 2$ Thermal Equation of State):** Exact quadratic-radical $2$D benchmarks across $m \in \{0, 1/2, 1, 2\}$ (including exact rational checkpoints $\mathcal{A}_F^{2\mathrm{D}} = 1/5, 1/7, 1/6, 7/45, 1/9, 1/20, 1/27$), plus exact $1$D anti-periodic $\mathrm{SU}(2)/\mathrm{SU}(3)$ $N_f = 2$ quark energy density $\langle\varepsilon_F^{1\mathrm{D}}\rangle_N$ and algebraic thermal pressure exponential $E_P(T) := 2^{2N} Z_N(\cosh(N_\tau\mu)) e^{-2 N N_\tau\mu} > 1$.
3. **Theorem 4.1 (Volume-Independent $4$D Bakry--Émery Concentration for $\varepsilon_F(U)$ and $\mathcal{A}_F(U)$):** At strong coupling $\kappa_{\QCD} > 0$, Hilbert--Schmidt duality using $\|dD_D\|_{\HS}^2 = \frac{1}{2}\|\eta_{\mathrm{tmp}}\|_{\HS}^2$ and $\|dD_{\mathrm{sp}}\|_{\HS}^2 = \frac{1}{2}\|\eta_{\mathrm{sp}}\|_{\HS}^2$ proves $\|\nabla_{\HS}\varepsilon_F\|_{\HS}^2 \le \frac{m^2+2m+2}{2 m^4 NV}$ and $\|\nabla_{\HS}\mathcal{A}_F\|_{\HS}^2 \le \frac{5m^2+24m+36}{9 m^4 NV}$, yielding volume-independent $O((NV)^{-1})$ variance and sub-Gaussian Herbst concentration.

## Reproducing All Artifacts
```powershell
python code/certify_qgp_pressure.py      # 140-digit purely algebraic interval certificates (24 rows)
python code/generate_lean.py             # Generates standalone Lean 4.36.0 checker
lean -DwarningAsError=true lean/QgpPressureCerts.lean   # 4/4 theorems, 0 warnings, 0 axioms
pytest -v tests/test_qgp_pressure.py     # 4/4 independent numerical / 4D SU(3) FD / MC / 100-digit tests
tectonic paper/main.tex                  # Builds paper/main.pdf
```
