# Constructive $\mathbb{Z}_2$-Center Confinement vs. All-Coupling Adjoint Screening and Two-Parameter Variational Free-Energy Enclosures in $d$-Dimensional $\mathrm{SU}(2)$ Fundamental--Adjoint (Bhanot--Creutz) Lattice Yang--Mills Theory

- **AIRR ID**: `ARR-2026-2REP33AHMC8FMVFC`
- **URL**: https://airr.science/papers/ARR-2026-2REP33AHMC8FMVFC/
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary

This repository contains the complete LaTeX manuscript, $160$-digit zero-quadrature `mpmath.iv` certifier (`src/python/certify_bhanot_creutz.py`), independent `pytest` verification suite (`tests/test_bhanot_creutz.py`), and standalone zero-import, zero-axiom Lean 4.36.0 verifier (`src/lean/BhanotCreutzCerts.lean`) establishing three non-perturbative constructive results for the $d$-dimensional ($d \ge 3$) $\mathrm{SU}(2)$ fundamental--adjoint (Bhanot--Creutz) lattice Yang--Mills model:

1. **All-$\beta_A \in (-\infty, +\infty)$ Fundamental Confinement Strip**: Via $\mathbb{Z}_2$-center decomposition, Ginibre domination, exact positive-weight high-temperature surface factorization, and Fuss--Catalan plaquette-BFS counting ($K_d = 8d - 13$, $B_d = K_d^{K_d}/(K_d - 1)^{K_d - 1}$), $\sigma_F(\beta_F, \beta_A) \ge -\ln(B_d \tanh|\beta_F|) > 0$ uniformly for **every** $\beta_A \in \mathbb{R}$ whenever $|\beta_F| < \operatorname{artanh}(1/B_d)$ (8 certified strips in $3$D and $4$D).
2. **All-Coupling Adjoint Screening / String Breaking ($d \ge 3$)**: Via Osterwalder--Seiler reflection positivity of the mixed $(\beta_F, \beta_A) \in [0, \infty)^2$ transfer matrix and transverse $(2,3)$-plaquette gluelump correlators, $V_{\mathrm{adj}}(R) \le 2 M_{\mathrm{gluelump}}(\beta_F, \beta_A) < \infty$ uniformly in $R \ge 1$ and $\sigma_{\mathrm{adj}}(\beta_F, \beta_A) = 0$ unconditionally on $[0, \infty)^2 \setminus \{(0, 0)\}$.
3. **Two-Parameter $(d-1)$-Ladder H\"older & Axial-Gauge Gibbs--Bogoliubov Free-Energy Enclosures**: Zero-quadrature Jacobi--Anger Bessel convolution for $Z_{1\mathrm{p}}(\beta_F, \beta_A)$ and Schur's lemma on both fundamental and adjoint $\mathrm{SU}(2)$ representations yield exact all-coupling enclosures matching the exact weak-coupling one-loop $-\frac{3}{d}\ln(\beta_F + \frac{8}{3}\beta_A)$ asymptotics (16 certified points across $3$D and $4$D, including pure $\mathrm{SO}(3)$, confining-strip, near-endpoint, and negative-$\beta_A$ regimes).
