# Exact All-Coupling Non-Perturbative Bounds for 5D Domain-Wall (Cayley–Möbius) Lattice QCD under Lüscher's Admissibility Condition

- **AIRR Public ID**: `ARR-2026-3XKHH0DHP09HYBDM` (YM-34)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-3XKHH0DHP09HYBDM/>

## Overview

This repository contains the complete analytical, numerical, and formal verification artifacts for **YM-34**, establishing four cluster-expansion-free, non-perturbative theorems for 5D Cayley–Möbius (Kaplan–Shamir / Boriçi) Domain-Wall Lattice QCD under Lüscher's plaquette admissibility condition $\|I_N - U_p\|_{\mathrm{op}} \le \varepsilon$:

1. **Exact 5D-to-4D Schur-Complement Identity & Sharp Spectral Envelope** ($\mu_{\min}(d,\varepsilon) \le |H_W(U)| \le 2d - 1$, proved via exact unitarity of $U_\mu^{\mathrm{W}} = P_\mu^- V_\mu + P_\mu^+ V_\mu^\dagger$) with optimal Möbius scale $\alpha_* = (\mu_{\min}\mu_{\max})^{-1/2}$ and minimax contraction factor $q_* = (\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$.
2. **Volume- and $N$-Uniform $L_s$-Exponential Decay of Ginsparg–Wilson Violation & Residual Mass**: $\|\Delta_{\mathrm{GW}}^{(L_s)}\|_{\mathrm{op}} \le 2 q_*^{L_s}/(1 + q_*^{L_s})^2$ and $m_{\mathrm{res}}^{(L_s)} \le q_*^{L_s}/(1 + q_*^{L_s})^2$ for all even $L_s \ge 2$.
3. **Unconditional Single-Flavor Determinant Positivity, Exponential Free-Energy Convergence to Overlap QCD, and All-Coupling 4D $\mathrm{SU}(2)$ Enclosures**: $|f_{\Lambda,\varepsilon}^{\mathrm{DW}}(\beta, m, L_s) - f_{\Lambda,\varepsilon}^{\mathrm{ov}}(\beta, m)| \le N_f d_s N \frac{1-m}{m}\frac{q_*^{L_s}}{1+q_*^{L_s}}$ uniformly in volume $|\Lambda|$ and coupling $\beta \ge 0$, plus axial-tree 4D $\mathrm{SU}(2)$ enclosures locking the exact 1-loop $-\frac{9}{2}\ln\beta$ entropy slope across $\beta \in [0, 10^4]$.
4. **Volume-Uniform, $L_s$-Uniform, $\alpha$-Independent 5D DWF HMC Fermion Force Bound**: $\|F_e^{\mathrm{DW}}(U)\|_{\mathrm{HS}} \le N_f d_s \sqrt{N}(1-m)/(m\,\mu_{\min}(d,\varepsilon))$, proved via Neuberger's exact polar partial fraction and the trace-norm ideal inequality.

## Reproducibility

```bash
python src/python/certify_domain_wall.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/DomainWallCerts.lean
pytest tests/test_domain_wall.py -v
```
