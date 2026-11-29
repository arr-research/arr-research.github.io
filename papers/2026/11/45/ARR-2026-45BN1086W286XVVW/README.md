# Exact Non-Perturbative Bounds for $\mathrm{SU}(N)$ Twisted-Mass Lattice QCD

- **AIRR Public ID**: `ARR-2026-45BN1086W286XVVW` (YM-41)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-45BN1086W286XVVW/>

## Overview

This repository contains the analytical, $140$-digit numerical, and zero-axiom Lean 4.36.0 verification artifacts for **YM-41**, establishing four cluster-expansion-free, rigorous non-perturbative theorems for two-flavor $\mathrm{SU}(N)$ twisted-mass Wilson lattice QCD ($D_{\mathrm{tm}} = D_W(U; m_0)\otimes I_2 + i\mu_q\gamma_5\otimes\tau_3$):

1. **Exact All-Coupling Unconditional Spectral Gap, Supercritical Reflection Duality, and Charged-Pion Ward Enclosure (Theorem 2.1)**: Exact unitarity of each directional Wilson hopping operator $W_\mu(U)$ gives $m_0 \le |Q_W| \le m_0 + 2d$ ($m_0 > 0$), unconditional real strict positivity $\det D_{\mathrm{tm}} = \det(Q_W^2 + \mu_q^2) \ge \delta_{\mathrm{tm}}^{2 n_s N V} > 0$ for all $m_0 \in \mathbb{R}$ and $\mu_q \neq 0$, exact pointwise $\mu_q \leftrightarrow -\mu_q$ even symmetry, exact all-coupling Wilson-doubler reflection duality $Z_{\mathrm{tm}}(\beta, -(m_0+2d), \mu_q) \equiv Z_{\mathrm{tm}}(\beta, m_0, \mu_q)$, two-sided Wilson free-energy sandwich, and the exact all-coupling charged-pion susceptibility Ward identity $\chi_{\pi^\pm} = \Sigma_P/(2\mu_q)$.
2. **Exact $1$D $\mathrm{SU}(2)$ Dynamical Polynomial Partition Function and Supercritical Flat Band (Theorem 2.2)**: Exact three-term polynomial $Z_{\mathrm{tm},\mathrm{SU}(2)}^{(1\mathrm{D})} = C_{N_\tau}^4 + \frac{3}{2} C_{N_\tau}^2 D_{N_\tau}^2 + \frac{1}{8} D_{N_\tau}^4$, exact algebraic thermodynamic condensate $\Sigma_P^{(1\mathrm{D})}(m_0, \mu_q) = 8\mu_q/\sqrt{(m_0^2+\mu_q^2)((m_0+2)^2+\mu_q^2)}$, exact $m_0 \leftrightarrow -(m_0+2)$ finite-volume duality, and exact gauge-independent flat band at $m_0 = -1$ ($|\langle\frac{1}{2}\Tr P\rangle| = 0$).
3. **Exact $2$D Bilinear Spectral Bounds and Symmetric-Midpoint Hypergeometric Condensate (Theorem 3.1)**: Multilinearity of $\lambda_{\mathrm{tm}}^2(\mathbf{k})$ in $(\cos k_1, \cos k_2)$ and exact zero-quadrature hypergeometric condensate $\Sigma_P^{(2\mathrm{D})}(-2, \mu_q) = \frac{4N\mu_q}{2+\mu_q^2} S\!\left(\frac{4}{(2+\mu_q^2)^2}\right)$.
4. **$4$D Dynamical Bakry–Émery Curvature at Maximal Twist ($m_0 = 0$) and Supercritical Aoki Region ($m_0 < 0$) (Theorem 4.1)**: Self-contained derivation of $\Ric + \Hess(S_W + S_{\mathrm{tm}}) \ge \kappa_{\mathrm{tm}} I$ with $\kappa_{\mathrm{tm}} = N(\frac{1}{2} - 24\gamma) - (\frac{8}{\delta_{\mathrm{tm}}} + \frac{8}{\delta_{\mathrm{tm}}^2}) > 0$ valid even at $m_0 = 0$ and $m_0 < 0$, yielding $\mathrm{LSI}(\kappa_{\mathrm{tm}})$, volume-uniform dynamical pseudoscalar susceptibility $|\chi_P^{\mathrm{dyn}}|$, and $4$D Aoki-phase exclusion.

## Reproducibility

```bash
python src/python/certify_twisted_mass_qcd.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/TwistedMassQcdCerts.lean
pytest tests/test_twisted_mass_qcd.py -v
```
