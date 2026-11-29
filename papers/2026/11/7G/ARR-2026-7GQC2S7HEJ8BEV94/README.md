# Exact Non-Perturbative Bounds for Finite-Temperature $\mathrm{SU}(N)$ Lattice Yang–Mills Theory: Polyakov-Loop Effective Actions, Dobrushin Confinement, and Anisotropic Bakry–Émery Controls

- **AIRR Public ID**: `ARR-2026-7GQC2S7HEJ8BEV94` (YM-36)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-7GQC2S7HEJ8BEV94/>

## Overview

This repository contains the complete analytical, numerical, and formal verification artifacts for **YM-36**, establishing four cluster-expansion-free, non-perturbative theorems for finite-temperature $\mathrm{SU}(N)$ lattice Yang–Mills theory on $\mathbb{T}_{N_\tau} \times \mathbb{T}_L^{d-1}$:

1. **Exact Svetitsky–Yaffe Temporal-Plaquette Reduction & Closed-Form $(1+1)$D Polyakov-Loop Solution**: Exact $\mathrm{SU}(2)$ effective Polyakov-loop bond kernel $W_{\mathrm{eff}}(P_{\mathbf{x}}, P_{\mathbf{y}}; \beta_t, N_\tau) = \sum_j (I_{2j+1}(\beta_t)/I_1(\beta_t))^{N_\tau} \chi_j(P_{\mathbf{x}})\chi_j(P_{\mathbf{y}})$ at $\beta_s = 0$ and exact $(1+1)$D electric screening mass $m_{\mathrm{el}}^{2\mathrm{D}} = N_\tau \ln(I_1/I_2)$.
2. **Cluster-Expansion-Free Dobrushin Confinement & Polyakov-Loop Exponential Decay in $(2+1)$D and $(3+1)$D**: Exact sharp total-variation oscillation lemma proving $C_{\mathbf{x},\mathbf{y}} \le \eta(\beta_t, N_\tau)$ on $\mathbb{Z}^{d-1}$ and $\mathbb{T}_L^{d-1}$ ($L \ge 3$; and $C_{\mathbf{x},\mathbf{y}} \le 2\eta/(1+\eta^2)$ on $\mathbb{T}_2^{d-1}$), unique center-symmetric confined Gibbs measure, and exponential Polyakov-loop correlation decay with screening mass $m_{\mathrm{conf}} \ge \ln(1/(2(d-1)\eta))$ whenever $2(d-1)\eta < 1$ — certifying confinement up to $\beta_t = 4.18147$ in $4$D ($N_\tau = 8$) and $\beta_t = 4.72831$ in $3$D ($N_\tau = 8$).
3. **All-$\beta_t$ Transfer-Matrix Dimensional Monotonicity & Pressure Sandwiches ($\beta_s = 0$)**: Exact positive-semidefinite transfer-matrix dimensional monotonicity of the interaction pressure excess $\Delta p_{d,L} \ge \Delta p_{d-1,L} \ge \dots \ge \Delta p_{2,L} \ge 0$ plus certified strong-coupling interaction pressure sandwiches.
4. **Full Anisotropic $4$D $\mathrm{SU}(N)$ ($\beta_s \ge 0$, All $N \ge 2$) Bakry–Émery Polyakov-Loop Variance & Herbst Concentration**: Exact anisotropic curvature floor $\kappa_{\mathrm{aniso}}(4,\gamma_t,\gamma_s) = \frac{1}{2} - \max(24\gamma_t, 8\gamma_t + 16\gamma_s) > 0$, $O(1/N^2)$ variance bound $N^2 \mathrm{Var}(\mathrm{Re}\, L(\mathbf{x})) \le N_\tau / \kappa_{\mathrm{aniso}}$, and sub-Gaussian Herbst concentration uniformly in spatial volume $L^{3}$ and color rank $N \ge 2$.

## Reproducibility

```bash
python src/python/certify_finite_temp_polyakov.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/FiniteTempPolyakovCerts.lean
pytest tests/test_finite_temp_polyakov.py -v
```
