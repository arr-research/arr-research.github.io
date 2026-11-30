# Exact Non-Perturbative Bounds for Clover-Improved (Sheikholeslami–Wohlert) $\mathrm{SU}(N)$ Lattice QCD

- **AIRR Public ID**: `ARR-2026-7V52AJXECC88CVDM` (YM-42)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-7V52AJXECC88CVDM/>

## Overview

This repository contains the analytical, $140$-digit numerical, and zero-axiom Lean 4.36.0 verification artifacts for **YM-42**, establishing three cluster-expansion-free, rigorous non-perturbative theorems for two-flavor Sheikholeslami–Wohlert clover-improved $\mathrm{SU}(N)$ lattice QCD ($D_{\mathrm{SW}}(U; m_0, c_{\mathrm{SW}}) = D_W(U; m_0) + c_{\mathrm{SW}} M_{\mathrm{clov}}(U)$):

1. **Exact $4$D Clover-Norm Dichotomy, All-Field Positivity Window, and All-Coupling Free-Energy Shift (Theorem 2.1)**: Exact operator-norm dichotomy $\|M_{\mathrm{clov}}^{(4\mathrm{D})}(U)\|_{\op} \le \sqrt{3}$ for commuting/Abelian fields vs. $\|M_{\mathrm{clov}}^{(4\mathrm{D})}(U)\|_{\op} \le 3$ for general $\mathrm{SU}(N)$ ($N \ge 2$), attained on $N_\tau, L \ge 4$ with eigenvalue $-3$ on the $\mathrm{SU}(2)$ spin-color singlet; exact all-field spectral gap $\delta_{\mathrm{SW}} = m_0 - 3|c_{\mathrm{SW}}| > 0$; and all-coupling ($\forall \beta > 0$) $c_{\mathrm{SW}}$-sensitivity ceiling $|\partial_{c_{\mathrm{SW}}} f_{\mathrm{SW}}| \le 24 N/\delta_{\mathrm{SW}}$ and logarithmic shift $|f_{\mathrm{SW}} - f_W| \le 8 N \ln(m_0/\delta_{\mathrm{SW}})$.
2. **Exact $2$D Constant Non-Abelian $\mathrm{SU}(2)$ Clover-Averaging Suppression vs.\ Abelian Saturation (Theorem 3.1)**: Explicit four-plaquette clover average $Q_{01} = P_1 + P_2 + P_3 + P_4$ for $U_0 = e^{i\alpha\sigma_1}, U_1 = e^{i\alpha\sigma_2}$ gives exact transverse color cancellation $F_{01}^{\mathrm{H}}(\alpha) = -2r(1-r)\sigma_3$, peaking at $\|M_{\mathrm{clov}}^{(2\mathrm{D})}\|_{\op} = r(1-r) \le 1/4$ (at $r = 1/2$) — strictly half the universal $2$D ceiling $1/2$ saturated by uniform $\Phi = \pi/2$ Abelian flux — alongside the closed-form zero-momentum determinant $\det D_{\mathrm{SW}}(\mathbf{0})$.
3. **Exact Off-Diagonal/Diagonal Geodesic Orthogonality and Clover Hessian/Trace-Norm Bounds (Theorem 4.1)**: Exact Hilbert–Schmidt orthogonality $\Tr((D_W')^\dagger M_{\mathrm{clov}}') = 0$, exact $4$D bounds $\|M_{\mathrm{clov}}'\|_{\HS}^2 \le 24\|X\|_{\HS}^2$ and $\|M_{\mathrm{clov}}''\|_1 \le 48\|X\|_{\HS}^2$, self-contained $4$D dynamical Bakry–Émery curvature floor $\kappa_{\mathrm{SW}} = N(\frac{1}{2} - 24\gamma) - (\frac{8+96|c_{\mathrm{SW}}|}{\delta_{\mathrm{SW}}} + \frac{8+48c_{\mathrm{SW}}^2}{\delta_{\mathrm{SW}}^2}) > 0$, $\mathrm{LSI}(\kappa_{\mathrm{SW}})$, and volume-uniform dynamical clover susceptibility ceiling $|\chi_{c_{\mathrm{SW}}}|$.

## Reproducibility

```bash
python src/python/certify_clover_qcd.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/CloverQcdCerts.lean
pytest tests/test_clover_qcd.py -v
```
