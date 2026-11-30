# YM-44 (`ARR-2026-69F7HSKXXS84KR0J`): Exact Non-Perturbative Bounds for Stout-Smeared SU(N) Lattice Gauge Theory and Dynamical QCD

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Summary of Certified Results
1. **Theorem 2.1 (Global Diffeomorphism Window & All-Coupling Free-Energy Stability):** For $\rho < [8(d-1)]^{-1}$ ($\rho < 1/24$ in $d=4$), every $n_{\mathrm{st}}$-step Morningstar--Peardon stout map $\mathcal{S}_\rho^{n_{\mathrm{st}}}$ is a global diffeomorphism on $\mathrm{SU}(N)^{|E|}$ with $(1 - 8(d-1)\rho)^{n_{\mathrm{st}}} \le \sigma(d\mathcal{S}_\rho^{n_{\mathrm{st}}}) \le (1 + 8(d-1)\rho)^{n_{\mathrm{st}}}$, and $|f_{\mathrm{stout}}^{(n_{\mathrm{st}})} - f_{\mathrm{QCD}}| \le 2 d(d-1) N_f N n_{\mathrm{st}} \rho / m$ for all $\beta > 0$.
2. **Theorem 3.1 (Exact Single-Plaquette SU(2) Stout Dynamics):** Exact 1D discrete map $\theta_{k+1} = \theta_k - 4\rho\sin\theta_k$ ($P_k = \cos\theta_k$) with bifurcation thresholds $\rho = 1/4$ (cubic superlinear convergence) and $\rho = 1/2$ (period-doubling instability).
3. **Theorem 4.1 (4D Dynamical Stout-Smeared Bakry--Emery Curvature):** Exact second-Duhamel + Minkowski bound $\sum_e \|\widetilde{U}_e''\|_1 \le ((1+24\rho)^2 + 192\rho)\|X\|_{\mathrm{HS}}^2$, yielding $\kappa_{\mathrm{stout}} > 0$, $\mathrm{LSI}(\kappa_{\mathrm{stout}})$, and volume-uniform $\chi_{\mathrm{disc}}^{\mathrm{stout}} \le (1+24\rho)^2 / (2 N m^4 \kappa_{\mathrm{stout}})$.

## Reproduction
```powershell
python src/python/certify_stout_qcd.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/StoutSmearedQcdCerts.lean
pytest -q tests/test_stout_qcd.py
```
All 22 benchmarks are certified at true 140-digit `mpmath.iv` precision (`mp.mp.dps = mp.iv.dps = 140`), cross-checked by 4/4 `pytest`, and their $10^{12}$-scaled integer inequalities are verified in standalone zero-axiom Lean 4.36.0.
