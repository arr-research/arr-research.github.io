# Exact Complete and PPT Entropic Ricci Curvature of Quantum Depolarizing Semigroups

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden · `editor@airr.science`)  
**Licenses:** Code & Lean 4 proofs under MIT; manuscript under CC-BY-4.0; metadata under CC0-1.0.  
**AI Disclosure:** Authored using Google Antigravity as an interactive mathematical discovery, proof-auditing, exact symbolic verification, and Lean 4 formalization assistant.

## Main Results

1. **Universal Conserved-Weight Boundary Linearization (Theorem 2.1 & Corollary 2.2):** For every symmetric (detailed-balance) tracial QMS $\mathcal{L}$ on $M_d(\mathbb{C})$ and every bipartite state $\sigma \in \mathcal{D}_+(\mathbb{C}^d \otimes \mathbb{C}^k)$, appending a conserved-weight classical register $\rho_w = w\tau_{dk}\otimes|0\rangle\langle 0| + (1-w)\sigma\otimes|1\rangle\langle 1|$ preserves exact entanglement class membership and linearizes the nonlinear Carlen–Maas Hessian onto operator-valued Bakry–Émery geometry ($\kappa_{\mathrm{CM}}^{\mathcal{C}}(\mathcal{L}) \le \kappa_{\mathrm{BE}}^{\mathcal{C}}(\mathcal{L})$ for $\mathcal{C} \in \{\mathrm{CQ}, \mathrm{sep}, \mathrm{PPT}, \mathrm{cb}\}$). Immediately certifies negative PPT-bound-entangled nonlinear Carlen–Maas curvature $\kappa_{\mathrm{CM}}^{\mathrm{PPT}}(\mathcal{L}_{8/25}) \le -\frac{6138301}{300495200} < -\frac{1}{50} < 0$, resolving Open Problem 2 of `ARR-2026-34CRXH2XH98HCA4Z`.
2. **Exact Complete Kubo–Ando Gradient Estimate & Curvature of $\mathcal{L}_{\mathrm{dep}}^{(d)}$ (Theorem 3.3 & Corollary 3.4):** $\mathrm{GE}_\Lambda^{\mathrm{cb}}\!\left(\frac{1}{2}+\frac{1}{d^2},\infty\right)$ for every Kubo–Ando operator mean $\Lambda$ and all $d \ge 2$, matching our Bell witness to prove $\kappa_{\mathrm{CM}}^{\mathrm{cb}}(\mathcal{L}_{\mathrm{dep}}^{(d)}) = \frac{1}{2}+\frac{1}{d^2}$. Strictly improves Münch–Wirth–Zhang's Pimsner–Popa complete intertwining lower bound $\frac{1}{2}+\frac{1}{d^2+1}$ for all $d \ge 2$ and sharpens $\mathrm{CMLSI}(\mathcal{L}_{\mathrm{dep}}^{(d)}) \ge 1 + \frac{2}{d^2}$ (qubits: $\frac{3}{2} > \frac{7}{5}$).
3. **Exact PPT/Separable/CQ Collapse & Zero-Entanglement Tensorization Failure (Theorem 3.5):** Via $\widetilde{W}^{T_3} = \mathrm{SWAP}_{13}\otimes I_2$, $\mathrm{GE}_\Lambda^{\mathrm{PPT}}\!\left(\frac{1}{2}+\frac{1}{d+1},\infty\right)$ and $\kappa_{\mathrm{CM}}^{\mathrm{cb}} = \frac{1}{2}+\frac{1}{d^2} < \kappa_{\mathrm{CM}}^{\mathrm{PPT}} = \kappa_{\mathrm{CM}}^{\mathrm{sep}} = \kappa_{\mathrm{CM}}^{\mathrm{CQ}} = \frac{1}{2}+\frac{1}{d+1} < \kappa_{\mathrm{BE}}^{\mathrm{Herm}} = \frac{1}{2}+\frac{1}{d}$ for all $d\ge 2$. Even on a single qubit ($d=2$) with 1 classical bit ancilla (zero entanglement), Carlen–Maas curvature drops strictly from $1$ to $\frac{5}{6}$.
4. **Exact All-$d$ Non-Tracial Gibbs Depolarizing Curvature Laws (Theorem 4.1):** For $\mathcal{L}_\sigma(X)=\mathrm{Tr}(\sigma X)I_d - X$, $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_\sigma) = \frac{1}{2}+\frac{1}{\mathrm{Tr}(\sigma^{-1})} < \kappa_{\mathrm{BE}}^{\mathrm{PPT}}(\mathcal{L}_\sigma) = \kappa_{\mathrm{BE}}^{\mathrm{sep}}(\mathcal{L}_\sigma) = \frac{1}{2}+\frac{p_{\min}}{1+p_{\min}}$, uniquely maximized at $\sigma = I_d/d$ and freezing as $T \to 0$.

## Reproducing All Machine-Checked Artifacts

### 1. Standalone Pure Lean 4.36.0 (`Init` only — 35 theorems, 0 `sorry`, 0 `native_decide`)
```bash
lean -DwarningAsError=true lean/CarlenMaasDepolarizingExact.lean
```

### 2. AST-Audited Zero-Float SymPy Verifier (5/5 suites, `ZERO_FLOAT_AST_CLEAN`)
```bash
python verify/verify_zero_float.py
```
Deterministic `master_sha256`: `95bc30dcc8101423a98c4b047c2eb7d7c3c8e3723a2358109d46b451459514c1`
