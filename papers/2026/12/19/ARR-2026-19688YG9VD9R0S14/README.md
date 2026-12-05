# The Universal Simplex Lorentzian Wall for Biased-Graph Cycle-Rooted Spanning Forests

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Licenses:** Manuscript `CC-BY-4.0`; Lean 4 formalization and Python verification suite `MIT`.

## Main Results

Bridging Brändén–Huh's theory of Lorentzian polynomials, Kenyon's cycle-rooted spanning forests (CRSFs), Zaslavsky's biased/gain graphs, and Borcea–Brändén real stability, we establish four exact structural theorems for the $\alpha$-weighted CRSF generating polynomial $P_{G,\mathcal{B}}(x; \alpha) := \sum_{F \in \mathcal{B}(G,\mathcal{B})} \alpha^{c(F)} \prod_{e \in F} x_e$ ($\alpha > 0$):

1. **Universal Simplex Lorentzian Wall $\alpha_c(r) = \frac{2r}{r-1}$ (Theorem 2.3):**
   - By Euler's formula, tree-median theta transitivity, and Sylvester's law of inertia, every $(n-2)$-contraction $\partial_S P_{G,\mathcal{B}}(x;\alpha)$ of any biased multigraph $(G, \mathcal{B})$ pulls back linearly from the canonical $(r+2)$-variable form $F_{\alpha, r}(X_1, X_2, Y_1, \dots, Y_r) = X_1 X_2 + (X_1 + X_2)\sum_{j=1}^r Y_j + \alpha \sum_{i < j} Y_i Y_j$.
   - $P_{G,\mathcal{B}}(x; \alpha)$ is Lorentzian if and only if $\alpha \le \alpha_c^{\mathrm{Lor}}(G,\mathcal{B}) = \frac{2r^*}{r^*-1}$ (or $+\infty$ if $r^* < 2$).
   - **Consequences:** Every signed graph ($\mathbb{Z}_2$) obeys the exact dichotomy $\alpha_c^{\mathrm{Lor}}(G,\sigma) \in \{4, +\infty\}$; every finite-group gain graph ($|\Gamma| = m \ge 2$) is universally Lorentzian on $(0, \frac{2m}{m-1}]$; and every bicircular matroid (and every biased graph) is universally Lorentzian on $(0, 2]$.
2. **Spherical Metric Unification & Exact $\lambda_c = 1$ Unitary Holonomy Boundary (Theorem 3.1):**
   - For any unit-sphere embedding $u_1, \dots, u_r \in S^{D-1}$ with squared-distance weights $W_{ij} = \|u_i - u_j\|^2 = 2 - 2\langle u_i, u_j\rangle$, the $\lambda$-scaled Hessian obeys the exact rank-$1$-minus-Gram identity $H(\lambda) = \frac{1}{2}(a+2b)(a+2b)^\top + 2(\lambda-1)bb^\top - \frac{1}{2}e_-e_-^\top - 2\lambda G(u)$.
   - Consequently, every $\lambda$-scaled $\mathrm{U}(1)$-bundle Kenyon CRSF polynomial is universally Lorentzian for all $\lambda \in (0, 1]$, with sharp boundary $\lambda_c = 1$ (top eigenvalue $2r+1$) for every zero-centroid holonomy (including every $\mathbb{Z}_m$ character).
   - $\alpha_c(r) = \frac{2r}{r-1}$ equals both the squared edge length of the regular $(r-1)$-simplex inscribed in $S^{r-2}$ and the character-orthogonality average $\mathbb{E}_{g \ne 1}[|1 - \chi(g)|^2]$, proving that $\mathbb{Z}_2$ ($\alpha_c = 4$) and $\mathbb{Z}_3$ ($\alpha_c = 3$) are the unique nontrivial finite groups whose uniform Lorentzian wall coincides with a universal Real-Stable $\mathrm{U}(1)$ Kirchhoff determinant.
3. **Isolated-Point & Empty Real-Stability Collapse on $H_{2,2}$ (Theorem 4.1):**
   - Signed $H_{2,2}^{\mathbb{Z}_2}$ (45 bases): Lorentzian on $(0, 4]$, Real Stable **only** at the isolated Kirchhoff point $\{4\}$ (exact witness $\Delta_{0,2} = 4\alpha^2(\alpha - 4)$).
   - $\mathbb{Z}_3$-gain $H_{2,2}^{\mathbb{Z}_3}$ (46 bases): Lorentzian on $(0, 3]$, Real Stable **only** at the isolated Hermitian Kirchhoff point $\{3\}$ (exact witness $\Delta_{4,7} = -\frac{1}{16}\alpha^2(3 - \alpha)^4$).
   - $\mathbb{Z}_4$-gain $H_{2,2}^{\mathbb{Z}_4}$ (56 bases): Lorentzian on $(0, \frac{8}{3}]$, Real Stable on $\emptyset$ (single constant integer witness $\Delta_{2,5} = -81\alpha^2$).
   - Bicircular $H_{2,2}$ (66 bases): Lorentzian on $(0, \frac{8}{3}]$, fails Real Stability on $(\frac{467}{198}, \frac{8}{3}]$ (exact witness $\Delta_{4,5} = -9\alpha^2(198\alpha - 467)$).
4. **Exact $n = 5 \to 6$ Phase Transition of All-Negative Complete Graphs $(K_n, -)$ (Theorem 5.1):**
   - For $n \in \{3, 4, 5\}$, $\mathrm{Lor}(K_n, -) = \mathrm{RS}(K_n, -) = (0, +\infty)$.
   - For every $n \ge 6$, via the simple 6-vertex, 10-edge subgraph $S_{2,2}$ (105 bases) contracting identically to $H_{2,2}^{\mathbb{Z}_2}$, $\mathrm{Lor}(K_n, -) = (0, 4]$ while $\mathrm{RS}(K_n, -) = \{4\}$ collapses discontinuously to a single isolated point.

## Verification

### Layer 1: Standalone Lean 4.36.0 (Zero Mathlib, Zero `sorry`, `-DwarningAsError=true`)
```bash
cd lean
lean -DwarningAsError=true -o BiasedGraphLorentzianWall.olean BiasedGraphLorentzianWall.lean
LEAN_PATH=. lean -DwarningAsError=true AuditAxioms.lean
```
Audits **17 universal theorems** using standard core Lean axioms only (`propext`, `Classical.choice`, `Quot.sound`).

### Layer 2: AST-Audited Zero-Float Python / SymPy Suite
```bash
pytest -v
python scripts/verify_lorentzian_wall.py
```
Runs 5/5 exact symbolic and Sturm-root tests (`ZERO_FLOAT_AST_CLEAN`).
