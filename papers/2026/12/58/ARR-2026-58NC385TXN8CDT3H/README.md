# Finite Free Otto–Villani Theory: Exact Transport-Entropy, Log-Sobolev, HWI, and Vieta–Sturm–Liouville Spectral Curvature Inequalities Across Classical Weyl Chambers

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Code & Lean 4 formalization under MIT; manuscript under CC-BY-4.0.

## Overview

This repository establishes a unified, non-asymptotic deterministic **Finite Free Otto–Villani Theory** across all four classical root-system ensembles of random matrix theory and orthogonal polynomials—**Hermite** ($A_{d-1}$, finite free additive convolution $\boxplus_d$), **Circular Unitary** ($\widetilde{A}_{d-1}$, unitary convolution $\star_d$), **Laguerre** ($B_d/C_d$, $\alpha > -1$), and **Jacobi** ($BC_d$, $\alpha,\beta > -1$)—valid for every finite degree $d \ge 2$:

1. **Theorem 1 (Unified Finite-Free Otto–Villani Quartet Across All Four Classical Weyl Chambers):**  
   In canonical Weyl coordinates—Euclidean roots $x \in \mathcal{W}_d$ (Hermite $\mathrm{He}_d$), circular angles $\theta \in \mathcal{A}_d/\mathbf{1}$ (roots of unity $z^d-1$), singular values $y_i = \sqrt{\lambda_i} \in \mathcal{W}_d^+$ (Laguerre $L_d^{(\alpha)}$, $\alpha > -1$), and angular cosines $\theta_i = \arccos(x_i) \in (0,\pi)_<^d$ (Jacobi $P_d^{(\alpha,\beta)}$, $\alpha,\beta > -1$)—the log-gas free energy $F$ is globally $\kappa_{\mathrm{glob}}$-strongly convex with exact closed-form constants:
   $$\kappa_{\mathrm{Herm}} = \frac{1}{2}, \qquad \kappa_{\mathbb{T}} = \frac{d}{4}, \qquad \kappa_{\mathrm{Lag}} = 1, \qquad \kappa_{\mathrm{Jac}} = \frac{(\sqrt{\alpha+1}+\sqrt{\beta+1})^2}{4} + \frac{d-1}{2}.$$
   This establishes exact finite-degree **Talagrand ($T_2$)**, **Log-Sobolev (LSI)**, **HWI**, and **exponential contraction** inequalities for every $d \ge 2$, with sharp equality characterizations distinguishing centered chambers ($\nabla^2 F \succ \kappa_{\mathrm{glob}} I$, equality iff $q = q^\star$) from uncentered Hermite (equality along the translation ray $x = x^\star + c\mathbf{1}$).

2. **Theorem 2 & Corollary 4.2 (Vieta–Sturm–Liouville Linearization, $\boxplus_d$/$\star_d$ Convolution Semigroup Contraction & Equilibrium Spectra):**  
   Under the Vieta root-to-coefficient map, the nonlinear gradient flow $\dot{q} = -\nabla F(q)$ in all four Weyl chambers conjugates identically to the classical linear Sturm–Liouville PDEs, coinciding directly with the finite-free additive Ornstein–Uhlenbeck semigroup $p_t = D_{e^{-t/2}}(p_0) \boxplus_d D_{\sqrt{1-e^{-t}}}(\mathrm{He}_d)$ and the unitary heat convolution semigroup $p_t = p_0 \star_d \mathcal{N}_{\mathbb{T},t}$, and yielding a unified derivation of the classical Calogero–Moser equilibrium Hessian spectra:
   - Hermite $\mathrm{He}_d$: $\{k/2 : k = 1, \dots, d\}$;
   - Circular $z^d - 1$: $\{k(d-k)/2 : k = 0, \dots, d-1\}$ (via the real $d$-dimensional self-inversive tangent space $T_{z^d-1}\mathcal{U}_d$);
   - Laguerre $L_d^{(\alpha)}$: $\{2k : k = 1, \dots, d\}$ (independent of $\alpha > -1$);
   - Jacobi $P_d^{(\alpha,\beta)}$: $\{k(2d+\alpha+\beta+1-k)/2 : k = 1, \dots, d\}$.

3. **Theorem 3 (Universal Factor-of-2 Curvature–Spectral Gap Law & Scaling Sharpness):**  
   Across all four classical root systems, $\lambda_{\min}(\nabla^2 F^\star)/\kappa_{\mathrm{glob}} \to 2$ as $d \to \infty$ (exact $2$ for all $d \ge 2, \alpha > -1$ in Laguerre and centered Hermite). Radial dilation $q = R q^\star$ ($R \to \infty$) proves global sharpness of $\kappa_{\mathrm{Herm}} = \frac{1}{2}$ (centered) and $\kappa_{\mathrm{Lag}} = 1$ for both $T_2$ and LSI.

4. **Theorem 4 (Fixed-Variance Hermite Phase Transition for $d = 3$ vs.\ ALL $d \ge 4$, Asymptotic Collapse to $\frac{1}{2}$, & Circular $d = 3$ Gap):**  
   On the centered fixed-variance sphere $\mathcal{S}_d = \{x \in \mathcal{W}_d : \sum x_i = 0, \sum x_i^2 = d(d-1)\}$:
   - For $d = 3$, $\kappa_{\mathrm{LSI}}^{\mathrm{var}}(3) = \frac{3}{2}$ exactly via $\Delta(\phi)^2 = 108\sin^2(3\phi)$.
   - For **every $d \ge 4$**, $\kappa_{\mathrm{LSI}}^{\mathrm{var}}(d) < \frac{3}{2}$ strictly (10 descending integer witnesses for $4 \le d \le 13$ certified purely rationally in SymPy + closed-form $1$-outlier + scaled $\mathrm{He}_{d-1}$ analytic proof for all $d \ge 14$ with $161d^2 - 1887d - 3494 > 0$ verified in Lean 4!).
   - As $d \to \infty$, single-outlier condensation drives an exact asymptotic collapse back to the unrestricted curvature: $\lim_{d\to\infty} \kappa_{\mathrm{LSI}}^{\mathrm{var}}(d) = \frac{1}{2} = \kappa_{\mathrm{Herm}}$.
   - On the circular alcove $\mathcal{A}_3$, the Weierstrass witness $\theta = (2\alpha, \alpha, 0)$ with $\tan(\alpha/2) = 3/2$ certifies $\exp(1/32) < 28561/27648$, proving $\frac{3}{4} \le \kappa_{\mathrm{LSI}}(\mathbb{T}, 3) < 1$ strictly.

## Four-Layer Verification Architecture

1. **Standalone Lean 4.36.0 (`lean/FiniteFreeOttoVillani.lean`, `lean/AuditAxioms.lean`):** 25 constructive integer-ring algebraic and polynomial-positivity lemmas compiled under `-DwarningAsError=true` with zero Mathlib imports, `0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool`, and `0 Lean.trustCompiler` (pure `[propext, Quot.sound]`).
2. **AST-Pure Zero-Float Exact SymPy Verifier (`scripts/verify_finite_free_otto_villani.py`, mirrored under `python/` in the AIRR archive; `tests/test_finite_free_otto_villani.py`):** Self-audited `ZERO_FLOAT_AST_CLEAN`, `master_sha256: efb787cf2cc1083f6b52faaf534babf537a9173ce2c48bcb4e5c4b62fd67ec03`.
3. **Analytic Proofs (`paper/main.tex`):** Complete self-contained proofs of all theorems, lemmas, and corollaries.
4. **Segregated Open-Problem Numerics (`scripts/adversarial_open_problems.py`):** Fixed-seed (`20261203`) exploratory probes strictly separated from proved claims.
