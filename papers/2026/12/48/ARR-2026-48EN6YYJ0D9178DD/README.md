# Fermionic and $r$-Fold Degenerate Ky Fan $k$-Negativity: Exact Looped Multigraph Reduction, Parity Coincidence Dichotomy, and Infinite-Family Breakdown of Quasi-Complete Optimality

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Manuscript `CC-BY-4.0`, Code & Lean 4 `MIT`

## Overview

This repository accompanies the manuscript *Fermionic and $r$-Fold Degenerate Ky Fan $k$-Negativity: Exact Looped Multigraph Reduction, Parity Coincidence Dichotomy, and Infinite-Family Breakdown of Quasi-Complete Optimality*, extending the Ky Fan $k$-negativity framework of Jiang, Qiu, and Yu (`arXiv:2609.06617`) to the $2$-fermion antisymmetric subspace $\mathcal{D}(\bigwedge^2\mathbb{C}^d)$ ($r=2$) and catalytic $r$-level maximally-entangled-ancilla states $\mathcal{D}(\mathcal{V}_r)$ ($r\ge 2$).

### Main Results
1. **Exact Looped $r^2$-Multigraph Reduction (Theorem 2.2):** Reduces $\mathcal{N}_k^{(r)} = \sup_{\rho\in\mathcal{D}^{(r)}}\mathcal{N}_k(\rho)$ to $\frac{1}{r}\max \lambda_{\max}(D_{\mathbf{s}} + \frac{1}{2}W)$ over looped $r^2$-multigraphs with loop capacities $L_r = \binom{r}{2}$, edge capacities $r^2$, and total budget $k$, attained on shifted (bi-monotone) configurations.
2. **Exact Coincidence Dichotomy (Theorem 3.1):** Proves via Rowlinson's (1988) uniqueness of $Q_k$ and Perron–Frobenius block multiplicities that $\mathcal{N}_k^\wedge = \mathcal{N}_k^{\mathrm{gen}}$ iff $k\in\{\binom{2m}{2}-1,\binom{2m}{2}: m\ge 1\}\setminus\{0\}$, while for $r\ge 3$, $\mathcal{N}_k^{(r)} = \mathcal{N}_k^{\mathrm{gen}}$ iff $k\in\{\binom{rm}{2}: m\ge 1\}$.
3. **Universal First Inter-Block Law & Exact Fermionic Table (Theorem 4.1):** Proves $\mathcal{N}_k^{(r)} = k/r$ ($1\le k\le L_r$) and $\mathcal{N}_{L_r+t}^{(r)} = (L_r + \sqrt{L_r^2 + t^2})/(2r)$ ($1\le t\le r^2$) for all $r\ge 2$ (yielding $\mathcal{N}_3^\wedge = \frac{1+\sqrt{5}}{4} = \varphi/2$, $19.1\%$ below $\mathcal{N}_3^{\mathrm{gen}}=1$), plus exact zero-float $LDL^T$ certification of all $780$ shifted looped $4$-multigraphs for $1\le k\le 10$ (including $\mathcal{N}_9^\wedge = \frac{1+\sqrt{33}}{4}$).
4. **Infinite-Family Breakdown of Quasi-Complete Optimality & Three-Regime Transition (Theorem 5.2):** Along $k_{r,a} = \binom{ra}{2} + 2ar^2$, the $2$-leaf split-clique $S_{a,2}^{(r)}$ achieves $\frac{ra-1+\sqrt{(ra-1)^2+8ar^2}}{4}$ and strictly beats $Q_{k_{r,a}}^{(r)}$ iff $a > \frac{2(r-1)(4r+1)}{(r+1)(3r+1)}$ ($a\ge 1$ for $r=2$, $a\ge 2$ for $3\le r\le 7$, $a\ge 3$ for $r\ge 8$).
5. **Quantum Information Witnesses (Theorem 6.1):** Local-unitary-invariant fermionic exclusion (certifying the $3$-level isotropic state for $p > \frac{7+3\sqrt{5}}{16} \approx 0.8568$), exact commuting partial-transpose spectrum of antisymmetric isotropic states for Slater-number certification, and mixed-state ceilings $\|\rho^{T_B}\|_\infty \le 1/r$ and $p_3(\rho)\le \frac{1}{r}\operatorname{Tr}(\rho^2)$.

## Verification & Reproducibility

### Layer 1: Standalone Lean 4.36.0 (Zero Mathlib)
```bash
lean -DwarningAsError=true -o lean/FermionicKyFanMultigraph.olean lean/FermionicKyFanMultigraph.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
rm -f lean/FermionicKyFanMultigraph.olean
```
Audits all **28 declarations** (`0 sorry`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`, standard core axioms only).

### Layer 2: AST-Audited Zero-Float SymPy & `pytest`
In the GitHub repository layout (`scripts/` + `tests/`):
```bash
python scripts/verify_fermionic_ky_fan.py
pytest -v
```
In the packaged AIRR archive layout (`python/` + `python/tests/`):
```bash
python python/verify_fermionic_ky_fan.py
pytest -v python/tests
```

### Layer 4: Strictly Separated Numerical Diagnostics
Reproduces Figure 1 and Figure 2 coordinates (never cited as proof):
```bash
python scripts/exploratory_fermionic_probes.py   # or python python/exploratory_fermionic_probes.py
```
