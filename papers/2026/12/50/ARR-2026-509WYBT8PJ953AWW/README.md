# Exact Hadamard-Square Entropic Ricci Curvature of Schur Multiplier Quantum Markov Semigroups

[![CI](https://github.com/lluiseriksson/schur-multiplier-ricci-hadamard-bezout/actions/workflows/ci.yml/badge.svg)](https://github.com/lluiseriksson/schur-multiplier-ricci-hadamard-bezout/actions/workflows/ci.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR.SCIENCE Record:** [`ARR-2026-509WYBT8PJ953AWW` v1](https://airr.science/papers/ARR-2026-509WYBT8PJ953AWW/)  
**License:** Code under MIT (`LICENSE`); manuscript under CC-BY-4.0.

## Overview

This repository provides the manuscript, vector figures, standalone zero-Mathlib (`Init`-only) Lean 4.36.0 formalization, and AST-audited zero-float Python verification suite for **ARR-2026-509WYBT8PJ953AWW v1**:

> *Exact Hadamard-Square Entropic Ricci Curvature of Schur Multiplier Quantum Markov Semigroups: Zero Entanglement Gap, Veronese–Bézout $2^r$ Rigidity, and Universal Kubo–Ando Bounds*

### Main Results
1. **Exact Hadamard-Square Gram Law & Zero Entanglement Gap (Theorem 2.1):** For every symmetric Schur-multiplier QMS $\mathcal{L}_A(X) = -A \circ X$ ($A_{ij} = \|v_i - v_j\|^2$ on $V = \{v_1,\dots,v_d\} \subset \mathbb{R}^r$),
   $$\kappa_{\mathrm{BE}}^{\mathrm{sa}}(\mathcal{L}_A) = \kappa_{\mathrm{BE}}^{\mathrm{PPT}}(\mathcal{L}_A) = \kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_A) = \min_{1 \le i \le d} \sup\bigl\{\kappa \ge 0 : G^{(i)} \circ G^{(i)} \ge \kappa\, G^{(i)}\bigr\},$$
   together with its dual Veronese–linear variational law, hereditary subset inequality, orthogonal Cartesian-product law, and self-contained boundary-linearization upper bound (Remark 2.2).
2. **Algebraic-Geometric Positivity Dichotomy & Unconditional All-$r$ Bézout Rigidity (Theorem 3.1 & Corollary 3.2):** $\mathrm{Aff}(r,\mathbb{R})$-invariance of positivity, exact generic transition at $d_{\mathrm{gen}}(r) = \binom{r+1}{2}+1$, unconditional all-dimension projective Bézout bound $|V \cap X| \le 2^{\dim X}\deg(X)$ yielding $|V| \le 2^r$ for **every** $r \ge 1$ (saturated by $M(Q_r)$) regardless of excess intersections, and exact zero-curvature collapse ($\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}} = \kappa_{\mathrm{BE}}^{\mathrm{cb}} = 0$) of all $C_n$ ($n \ge 5$) and all irreducible crystallographic root systems $A_r$ ($r \ge 2$), $B_r, C_r, D_r, F_4, E_6, E_7, E_8, G_2$.
3. **Exact Closed-Form Laws (Theorem 4.1):** General triangles $(a,b,c)$ with acute/obtuse phase transition at $\theta = \pi/2$, regular simplices $K_d$ ($(\frac{1}{2}+\frac{1}{d})L^2$), orthogonal-axis-scaled cross-polytopes $O\,\mathrm{diag}(\lambda_1,\dots,\lambda_r)\beta_r$ (specializing to $\frac{4}{r}$ for regular $\beta_r$ and $\frac{16}{33}$ for $\mathrm{diag}(2,1,1)\beta_3$), and affine parallelepipeds $M(Q_r)$ (giving exact $\frac{3}{10}$ for the $60^\circ$ unit rhombus).
4. **Weighted Harmonic-Mean Resolvent Identity & Universal Kubo–Ando Equivalence (Theorem 5.1):** Exact resolvent reduction of $\mathcal{B}_{H_s}(\rho, X)$ and an $\mathrm{Aff}(r,\mathbb{R})$-invariant edge-symmetric operator SOS proving $\mathrm{GE}_\Lambda^{\mathrm{cb}}(\kappa_{\mathrm{BE}}^{\mathrm{cb}}, \infty)$, exact equality $\kappa_{\mathrm{CM},\Lambda}^{\mathrm{cb}} = \kappa_{\mathrm{BE}}^{\mathrm{cb}} = \kappa_{\mathrm{BE}}^{\mathrm{sa}}$, and sharp $\mathrm{CMLSI} \ge 2\kappa_{\mathrm{BE}}^{\mathrm{cb}}$ for all affine parallelepipeds $M(Q_r)$, orthogonal-axis-scaled cross-polytopes $O\,\mathrm{diag}(\lambda)\beta_r$, regular simplices $K_d$ (self-contained Weyl-clock + Ando-transformer proof), and orthogonal products thereof, plus explicit strictly positive lower bounds for general sheared $M(\beta_r)$.

## Verification

- **Layer 1 (Lean 4.36.0, `Init`-only, scalar algebraic cores):**
  ```bash
  lean -DwarningAsError=true lean/SchurMultiplierRicci.lean
  ```
  17/17 standalone theorems, `0 sorry`, `0 warnings`, `0 native_decide`, zero external dependencies.
- **Layer 2 (AST-audited zero-float Python, exact matrix certificates):**
  ```bash
  pytest -s tests/test_verify.py
  ```
  `AST_AUDIT: ZERO_FLOAT_AST_CLEAN`, 5/5 exact certificates (`cert_1`..`cert_5`), deterministic `verify/c11_exact_certificate.json` with:
  ```text
  master_sha256: acb0c9a17aadc77601873e20ae79bc8724bef9ae829e02ae16a0d748c381f4a4
  ```
