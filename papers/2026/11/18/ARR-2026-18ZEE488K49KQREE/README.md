# Exact Non-Perturbative Bounds for $\mathrm{SU}(N)$ Lattice QCD in External Abelian Magnetic Fields

- **AIRR Public ID**: `ARR-2026-18ZEE488K49KQREE` (YM-40)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-18ZEE488K49KQREE/>

## Overview

This repository contains the analytical, numerical, and formal verification artifacts for **YM-40**, establishing four cluster-expansion-free, non-perturbative theorems for $\mathrm{SU}(N)$ lattice gauge theories in external Abelian magnetic fields:

1. **Pointwise Brydges–Fröhlich–Seiler Diamagnetic Dominance for $\mathrm{SU}(N) \times \mathrm{U}(1)$ Scalar QCD**: Convergent hopping-expansion proof that $\det K(U, u) \ge \det K(I_N, 1)$ pointwise for every $(U, u) \in \mathrm{SU}(N)^{|E|} \times \mathrm{U}(1)^{|E|}$ and $m > 0$.
2. **Exact $2$D Staggered Lattice Magnetic Catalysis & Landen Mass-Renormalization Duality**: Two-line convexity proof that $\Sigma_{\mathrm{st}}^{(2\mathrm{D})}(m, \Phi = \pi) > \Sigma_{\mathrm{st}}^{(2\mathrm{D})}(m, \Phi = 0)$ for every $m > 0$, zero-quadrature 140-digit hypergeometric series certifying catalysis enhancement up to $2.92\times$ at $m = 1/4$, and the exact Landen duality $\Sigma_{\mathrm{st}}^{(2\mathrm{D})}(2m\sqrt{m^2+2}, \pi) = \frac{1}{2m}\Sigma_{\mathrm{st}}^{(2\mathrm{D})}(m, 0)$.
3. **All-Coupling $4$D Magnetized QCD Positivity & Magnetization Ceilings**: Strict single-flavor positivity $\det D_f(U, u_f(b)) > 0$ and $b$-uniform all-$\beta$ magnetization and condensate-sensitivity ceilings for periodic sinusoidal magnetic fields.
4. **Full Dynamical $4$D Magnetized QCD Bakry–Émery Curvature & $b$-Uniform Susceptibility Ceiling**: Exact $b$-independent fermion Hessian floor $\kappa_{\mathrm{mag}} = N(\frac{1}{2} - 24\gamma) - (\frac{2}{m} + \frac{1}{m^2}) > 0$ yielding a volume- and field-strength-uniform magnetic susceptibility ceiling for physical $N_f = 2$ quark charges $(q_u, q_d) = (+2/3, -1/3)$.

## Reproducibility

```bash
python src/python/certify_magnetized_qcd.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/MagnetizedQcdCerts.lean
pytest tests/test_magnetized_qcd.py -v
```
