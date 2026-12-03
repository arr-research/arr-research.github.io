# The Universal Coadjoint Orbit, Mixed Quantum State, and Flag-Manifold Synchronization Dichotomy

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Code & Lean 4 formalization under MIT; manuscript under CC-BY-4.0.

## Overview

This repository provides the complete formalization, AST-pure zero-float exact symbolic/rational verification suite, segregated exploratory Open-Problem numerics, and publication-grade LaTeX manuscript establishing a complete synchronization landscape dichotomy across **all compact coadjoint orbits** (classical and exceptional), **all mixed quantum density-matrix orbits**, and **all real, complex, and non-Kähler quaternionic flag manifolds**:

1. **Theorem 1 (Universal Coadjoint Orbit Benignness — All Compact Lie Groups, Metric-Independent):**  
   For every compact connected Lie group $G$ (classical $A_n, B_n, C_n, D_n$ and exceptional $G_2, F_4, E_6, E_7, E_8$) and every coadjoint orbit $\mathcal{O}_{X_0} = \operatorname{Ad}_G(X_0) \subset \mathfrak{g}$ (full or partial), the Kähler–Hilbert skew-symmetric operator $J_X = i(\Pi_X^+ - \Pi_X^-)$ yields the exact metric-independent trace identity
   $$T_{\mathcal{O}}^{\text{Kähler}}(X_1, X_2) = 2\operatorname{Tr}_{\mathfrak{g}}\!\big(\operatorname{ad}_{X_1}\operatorname{ad}_{X_2} + |\operatorname{ad}_{X_1}|\,|\operatorname{ad}_{X_2}|\big) = 8\big\|(A_1^+)^{1/2}(A_2^-)^{1/2}\big\|_{\mathrm{HS}}^2 > 0 \qquad \forall\, X_1 \neq X_2.$$
   Consequently, $\mu_c(\mathcal{O}) = 0$ universally across all connected positively weighted graphs, all $C^2$ strictly increasing convex potentials $\phi$, and **any smooth Riemannian metric** on $\mathcal{O}$ (with almost-global convergence for all real-analytic $\phi$, including Hilbert–Schmidt overlap and Gibbs–Boltzmann quantum kernels on mixed quantum state orbits $\mathcal{O}_\lambda^{\mathbb{C}}$).

2. **Theorem 2 (Telescoping Master $\beta$-Flag Identity & Non-Kähler Quaternionic Flag Benignness):**  
   Unifying $\mathbb{F} \in \{\mathbb{R}, \mathbb{C}, \mathbb{H}\}$ ($\beta \in \{1, 2, 4\}$) for arbitrary spectra $\lambda_1 \ge \dots \ge \lambda_d$ with gaps $\Delta_r = \lambda_r - \lambda_{r+1} \ge 0$ and cumulative projectors $\Pi_r = \sum_{a=1}^r P_a$,
   $$T_{\mathcal{O}_\lambda^{\mathbb{F}}}^{\text{sign}}(\rho_1, \rho_2) = \sum_{r,s=1}^{d-1} \Delta_r\Delta_s \left[4\beta\,\operatorname{tr}_{\mathbb{F}}\!\big(\Pi_r\overline{\widetilde{\Pi}}_s\big)\operatorname{tr}_{\mathbb{F}}\!\big(\overline{\Pi}_r\widetilde{\Pi}_s\big) + 4(\beta - 2)\,\big\|\Pi_r\widetilde{\Pi}_s\overline{\Pi}_r\big\|_{\mathrm{HS},\mathbb{F}}^2\right] \ge \frac{\beta}{(m-1)(\lambda_1 - \lambda_d)^2}\,\|\rho_1 - \rho_2\|_{\mathrm{HS},\mathbb{F}}^4.$$
   In particular, **every non-Kähler, non-coadjoint, non-symmetric quaternionic flag manifold $\mathrm{Fl}_{\mathbb{H}}(k_1,\dots,k_m) = \mathrm{Sp}(d)/(\mathrm{Sp}(k_1)\times\cdots\times\mathrm{Sp}(k_m))$** is universally strict-saddle benign ($\mu_c = 0$).

3. **Theorem 3 (Kähler–Hilbert Rigidity & Universal Failure of Induced-Euclidean / Calogero–Moser and Brockett Double-Bracket Flows):**  
   Among all equivariant skew-weight flows $A_H^{(w)}(\rho) = \sum_{a,b} w_{ab} P_a H P_b$ on $\mathcal{O}_\lambda^{\mathbb{C}}$ ($m \ge 3$ distinct eigenvalues), the first-order derivative along adjacent rotations satisfies
   $$\left.\frac{d}{dt}\right|_{t=0} T^{(w)}(\operatorname{rot}_{a,a+1}(t)) = -4\sum_{k \notin \{a,a+1\}} (\lambda_a - \lambda_k)(\lambda_{a+1} - \lambda_k)(w_{ak} - w_{a+1,k})^2 \le 0,$$
   proving that $w_{ab} = c\,\operatorname{sgn}(\lambda_a - \lambda_b)$ is **unique** up to global scaling. Both the projected Euclidean gradient flow (governed by the finite-free Calogero–Moser score vector $s_a(\lambda) = \sum_{k\neq a}(\lambda_a-\lambda_k)^{-1}$) and the Brockett double-bracket flow fail universally ($T < 0$) near the diagonal for every spectrum with $\ge 3$ distinct eigenvalues, with exact reciprocal threshold product $1/4$.

4. **Theorem 4 (Universal Real Flag-Manifold Obstruction $\mu_c(\mathcal{O}_\lambda^{\mathbb{R}}) \ge 3/5$):**  
   For every non-constant real spectrum $\lambda_1 \ge \dots \ge \lambda_d$ (any multiplicity tuple $(k_1,\dots,k_m)$), rotating one top-adjacent eigenvector pair by $k\pi/5$ on $C_5[K_m]$ yields a spurious local maximizer that is nondegenerate modulo $\mathrm{SO}(d)$ for every $m \ge 1$ (proved exactly in $\mathbb{Q}(\sqrt{5})$ across antiperiodic Fourier modes $\phi \in \{\pm\pi/5, \pm 3\pi/5, \pi\}$), establishing $\mu_c(\mathrm{Fl}_{\mathbb{R}}(k_1,\dots,k_m)) \ge 3/5$.

## Four-Layer Verification Architecture

1. **Standalone Lean 4.36.0 (`lean/CoadjointFlagSync.lean`, `lean/AuditAxioms.lean`):** 25 theorems compiled under `-DwarningAsError=true` with zero Mathlib imports, `0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool`, and `0 Lean.trustCompiler` (pure `[propext, Quot.sound]`).
2. **AST-Pure Zero-Float Exact SymPy Verifier (`scripts/verify_coadjoint_flag_sync.py`, `tests/test_coadjoint_flag_sync.py`):** Self-audited `ZERO_FLOAT_AST_CLEAN`, verifying all four theorems in exact arithmetic over $\mathbb{Q}$, $\mathbb{Q}(i)$, and $\mathbb{Q}(\sqrt{5})$, including explicit exact rational constructions of the 14-dimensional exceptional Lie algebra $\mathfrak{g}_2 = \operatorname{Der}(\mathbb{O})$ ($G_2/\mathbb{T}^2$ and $G_2/\mathrm{U}(2)$) and non-Kähler quaternionic flags $\mathrm{Fl}_{\mathbb{H}}(1,1,1)$ and $\mathrm{Fl}_{\mathbb{H}}(2,1,1)$ (`master_sha256: f58c1822660d172ca7541cdf8b5e31d00962bb1ba10e5f0b441d3d44902f2fad`).
3. **Analytic Manifold Proofs (`paper/main.tex`):** Complete self-contained proofs of all theorems, lemmas, and corollaries.
4. **Segregated Open-Problem Numerics (`scripts/adversarial_open_problems.py`):** Fixed-seed (`20261203`) exploratory probes strictly separated from proved claims.

## Quick Reproduction

```bash
# 1. Run AST-pure zero-float verification suite
pytest -v

# 2. Compile and axiom-audit Lean 4.36.0 formalization
cd lean
LEAN_PATH=. lean -DwarningAsError=true -o CoadjointFlagSync.olean CoadjointFlagSync.lean
LEAN_PATH=. lean -DwarningAsError=true AuditAxioms.lean
```
