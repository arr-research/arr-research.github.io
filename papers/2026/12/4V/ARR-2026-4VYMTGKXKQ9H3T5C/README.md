# Coplanar-Axis Dichotomy in SU(2), Non-Abelian Equivariant Transference, Complete ADE Finite Gauge-Subgroup Curvature Chasms, Exact Complete Curvature of K_{n,n}, and Minimal Regular K_3/Qutrit Separation

[![Verify Non-Abelian SU(2) ADE Ricci Curvature Chasms](https://github.com/lluiseriksson/nonabelian-su2-ade-ricci-curvature-chasms/actions/workflows/ci.yml/badge.svg)](https://github.com/lluiseriksson/nonabelian-su2-ade-ricci-curvature-chasms/actions/workflows/ci.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Licenses:** Manuscript `CC-BY-4.0`, Verification Code & Lean 4 Formalization `MIT`  
**Release:** `v1.0.3`

---

## Main Theorems

1. **Theorem 3.1 (Universal $\mathrm{SU}(2)$ Axis-Moment Identity & Coplanar-Axis Dichotomy):**
   For every symmetric weighted unitary Lindblad generator $\mathcal{L}_S(X) = \sum_{s \in S} w(s)(U_s^* X U_s - X)$ on $M_2(\mathbb{C})$ with rotation axes $n_s \in S^2$ and angles $\theta_s \in (0, 2\pi)$:
   $$-\mathcal{L}_S\big|_{i\mathfrak{su}(2)} = (\operatorname{Tr} M) I_3 - M, \qquad M = 2\sum_{s\in S} w(s) v_s v_s^T = \sum_{s\in S} w(s)(1 - \cos\theta_s) n_s n_s^T \succeq 0,$$
   identifying the minimal effective Pauli weight as $w_3 = \lambda_{\min}(M)/2$. Consequently, for ergodic $\mathcal{L}_S$, $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{L}_S) = \kappa_{\mathrm{CM}}(\mathcal{L}_S) = \lambda_1(\mathcal{L}_S)$ (zero ancilla drop) if and only if the rotation axes $\{n_s\}$ are coplanar ($\det M = 0$). In particular, **every** ergodic 2-generator symmetric subset of $\mathrm{SU}(2)$ attains maximal complete entropic curvature $\lambda_1 > 0$.

2. **Theorem 3.2 (Universal Non-Abelian Equivariant Transference):**
   For every finite group $G$ and every ordinary or projective unitary representation $\pi: G \to U(d_\pi)$, the phase-canceling $*$-homomorphism $\Phi(X)(g) = \pi(g) X \pi(g)^*$ proves $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{L}_{\pi,S}) \ge \kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathrm{Cay}(G,S))$ and $\alpha_{\mathrm{CMLSI}}(\mathcal{L}_{\pi,S}) \ge \alpha_{\mathrm{CMLSI}}(\mathrm{Cay}(G,S))$, with equality for the left-regular representation $\lambda$.

3. **Theorem 4.1 (Complete ADE / Kleinian Finite $\mathrm{SU}(2)$ Gauge Subgroup Curvature Chasm Classification):**
   - **$A_m = C_{m+1}$ (reducible / non-ergodic pure-dephasing QMS):** $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{L}_{G,S}) = \gamma = \lambda_1$; zero chasm for $C_4/\mathbb{Z}_2 = K_2$ ($2=2$), strict reducible dephasing chasms for **every** $|\bar G|=n\ge 3$ (even or odd) via $S=\bar G\setminus\{1\}$ ($n > (n+2)/2 = \kappa_{\mathrm{CM}}^{\mathrm{cb}}(K_n)$) and, for $n\ge 5$, via $S=\{\omega,\omega^*\}$ ($4\sin^2(\pi/n) > 0 \ge \kappa_{\mathrm{CM}}^{\mathrm{cb}}(C_n)$).
   - **$D_4 = Q_8$ (unique irreducible / ergodic zero-chasm subgroup):** Abelian quotient $\mathbb{Z}_2\times\mathbb{Z}_2$ $\implies$ exact equality for every symmetric weighted $S$ (by abelian dual transference).
   - **$D_{n+2}$ ($2D_n / D_n$, $n \ge 3$, faithful in $\mathrm{SO}(3)$):** unbounded $n/2 \to \infty$ ratio ($n$ vs.\ $2 = \kappa_{\mathrm{CM}}^{\mathrm{cb}}(K_{n,n})$) and $0$-vs-positive chasm ($4\sin^2(\pi/(2n)) > 0$ vs.\ $\le 0$ on $C_{2n}$).
   - **$E_6$ (Binary Tetrahedral $2T / A_4$, $|G|=24$, $|\bar G|=12$):** $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathrm{Cay}(A_4, S)) \le \frac{3 - \sqrt{41}}{4} < -\frac{4}{5} < 0 < +1 = \kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{L}_{2T, S})$.
   - **$E_7$ (Binary Octahedral $2O / S_4$, $|G|=48$, $|\bar G|=24$):** $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathrm{Cay}(S_4, S)) \le -1 < 0 < \frac{1}{2} < 2 - \sqrt{2} = \kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{L}_{2O, S})$.
   - **$E_8$ (Binary Icosahedral $2I / A_5$, $|G|=120$, $|\bar G|=60$):** $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathrm{Cay}(A_5, S)) \le -1 < 0 < \frac{3}{4} < 3 - \sqrt{5} = \kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{L}_{2I, S})$.

4. **Theorems 5.1 & 5.2 (Exact Complete Curvature of $K_{n,n}$ & Minimal Regular $K_3$/Qutrit Separation):**
   - Self-contained cyclic-shift Lieb-concavity proof of $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(K_{n,n}) = 2$ for all $n \ge 2$.
   - Strict separation $\frac{5}{2} = \kappa_{\mathrm{CM}}^{\mathrm{cb}}(K_3) < \frac{27}{10} \le \kappa_{\mathrm{EM}}(K_3) < 3 = \lambda_1(K_3)$ on the unique minimal regular unweighted simple graph $K_3$, implying a strict complete-vs-classical phase-space curvature drop on the unit-weight 2-MUB 1-qutrit torus $K_3 \square K_3$.

## Verification Architecture

- **Layer 1 (Standalone Lean 4.36.0):** `lean/NonAbelianADERicciChasms.lean` + `lean/AuditAxioms.lean` — **19/19 theorems**, zero Mathlib, `-DwarningAsError=true`, `0 sorry`, standard core axioms `[propext, Classical.choice, Quot.sound]` only.
- **Layer 2 (Zero-Float SymPy):** `scripts/verify_nonabelian_ade_chasms.py` + `tests/test_nonabelian_ade_chasms.py` — **`ZERO_FLOAT_AST_CLEAN`**, **4/4 pytest passing**, exact $\mathbb{Q}(\sqrt{D})$ generation of $C_6/\mathbb{Z}_3, C_8/\mathbb{Z}_4, C_{10}/\mathbb{Z}_5, Q_8/\{\pm I\}, D_3, D_4, A_4, S_4, A_5$ and rational Schur-complement Bakry–Émery matrices (with strict $A_{22}\succ 0$ principal-minor checks), `master_sha256 = abe56f94c4d86a65195d53339b0ef168daec80d315d83d3411dae722bb787113`.
