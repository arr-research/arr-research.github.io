# Bidirectional Divergent ($-\infty$ vs. $+\infty$) Representation Curvature Chasms on Finite Heisenberg Groups, Pillai GCD-Sum Laws, Matrix-Pencil Stabilization, and $\mathrm{SU}(3)$ MBD Entanglement-Witness Chasms

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Licenses:** MIT (code & Lean 4), CC-BY-4.0 (manuscript), CC0-1.0 (metadata), AIRR-FOUNDER-1.0  

## Overview

Companion formal-verification and exact zero-float symbolic artifact repository proving:

1. **Block-Laplacian Splitting & Bidirectional Divergent $(-\infty\text{ vs. }+\infty)$ Chasm on $H_3(\mathbb{Z}/d\mathbb{Z})$:**
   - Exact orthogonal Schur splitting $S_+^{(d)} = \frac{d+2}{2}I_{d-1} + L(\mathcal{G}_{\mathrm{comm}}(d)) \succeq \frac{d+2}{2}I_{d-1}$ and $S_-^{(d)} = \frac{d+2}{2}I_{d-1} - 2J_{d-1} + Q(\mathcal{G}_{\mathrm{comm}}(d))$.
   - Exact prime law $\kappa_{\mathrm{BE}}(\mathrm{Cay}(H_3(\mathbb{F}_p), S_{\mathrm{Weyl}})) = -\frac{3(p-2)}{2}\to -\infty$ alongside exact full Laplacian spectrum $\{0^{(1)}, (p-\sqrt{p})^{(p(p-1))}, p^{(2(p-1))}, (p+\sqrt{p})^{(p(p-1))}, (2p)^{((p-1)(p^2-p-1))}\}$.
   - Self-contained two-state Ando joint-concavity proof of $\kappa_\theta^{\mathrm{cb}}(\mathcal{L}_{\pi_d, S_{\mathrm{Weyl}}}) \ge \frac{d+2}{2} = \kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{\pi_d, S_{\mathrm{Weyl}}})\to +\infty$ for every symmetric Kubo–Ando mean $\theta$ (and $\alpha_{\mathrm{CMLSI}}\ge d+2\to +\infty$).
   - Simultaneous exact Lin–Lu–Yau Ollivier–Ricci primal-dual chasm $-(d-2)\to -\infty$ vs. $+d\to +\infty$ for all $d\ge 2$.
2. **Composite Divisor-Class Laws, Universal Pillai Divergence & Minimal $S_2$ Law:**
   - Exact prime-square ($d=p^2$) and distinct-semiprime ($d=pq$, including rational root $-35/2$ at $d=15$) closed forms.
   - Universal Pillai gcd-sum bound $\kappa_{\mathrm{BE}} \le -\frac{3(d-2)}{2} + \frac{2(P(d)-2d+1)}{d-1} \le -\frac{3(d-2)}{2} + 8\sqrt{d}\to -\infty$ for all $d\ge 3$.
   - Minimal 2-generator $S_2$ stability law: $0, -\frac{3}{2}, -2$ identically for all $d\ge 4$ and $H_3(\mathbb{Z})$, vs. $\kappa_\theta^{\mathrm{cb}}(\mathcal{L}_{\pi_d, S_2})\ge 0$.
3. **Exact $d(d^2-1)\times d(d^2-1)$ Matrix-Pencil Stabilization & Entanglement-Witness Dichotomy:**
   - $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}) = \kappa_{\mathrm{BE}}(\mathcal{L}\otimes\mathrm{id}_{M_d}) = \kappa_{\mathrm{BE}}^{\mathrm{cb,sa}}(\mathcal{L}) = \kappa_{\mathrm{BE}}^{\mathrm{sa}}(\mathcal{L}\otimes\mathrm{id}_{M_{2d}}) = \sup\{\kappa\in\mathbb{R} : \mathbf{M}_{\Gamma_2} - \kappa\mathbf{M}_{\Gamma_1}\succeq 0\}$.
   - $\mathbf{M}_{\Gamma_2} - \kappa\mathbf{M}_{\Gamma_1}$ is a genuine quantum entanglement witness on $\mathbb{C}^{d^2-1}\otimes\mathbb{C}^d$ if and only if $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}) < \kappa \le \kappa_{\mathrm{BE}}(\mathcal{L})$.
4. **Complete Miller–Blichfeldt–Dickson $\mathrm{SU}(3)$ Atlas & PPT Entanglement Sign-Flip:**
   - Zero-float exact number-field $24\times 24$ $\mathrm{LDL}^\dagger$ certification of complete sign-flip chasms across all 7 iconic MBD $\mathrm{SU}(3)$ subgroups ($\Delta(27), \Delta(54), S_4, \Sigma(60)\cong A_5, \Sigma(168)\cong\mathrm{PSL}(2,7), \Sigma(216\times 3), \Sigma(360\times 3)\cong 3\cdot A_6$).
   - Exact algebraic root $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{S_4}) = (9-\sqrt{65})/4$ and exact scale-100 PPT entanglement-witness decompositions $\mathbf{M} = P + Q^{T_B}$ certifying the Octahedral $S_4$ ancilla drop ($\kappa_{\mathrm{BE}}\ge 9/10 > (9-\sqrt{65})/4$) and the entanglement-induced curvature sign-flip on $\Sigma(36\times 3)$ ($\kappa_{\mathrm{BE}}\ge +1/10 > 0 > \kappa_{\mathrm{BE}}^{\mathrm{cb}}$).

## 1-Command Verification

```bash
# 1. AST-audited zero-float SymPy verification (6 suites, 0 floats)
python python/verify_zero_float.py

# 2. Standalone zero-dependency Lean 4.36.0 verification (23 theorems, 0 sorry, 0 warnings)
lean -DwarningAsError=true -o lean/HeisenbergSU3Chasms.olean lean/HeisenbergSU3Chasms.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
```
