# The Higher-Dimensional Signed and Hermitian Simplicial Brouwer Chasm

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Manuscript `CC-BY-4.0`, Code & Lean 4 `MIT`

## Overview

This repository accompanies the manuscript *The Higher-Dimensional Signed and Hermitian Simplicial Brouwer Chasm: Universal Ridge-Degree-2 Realization, Bush–Hadamard Blowups, and Linear-Hypergraph Spectral Ceilings*.

### Main Results
1. **Cone Spectral Shift & Universal Ridge-Degree-2 Realization (Theorem 2.1):** For every graph $G$ and every $r\ge 1$, the $(r-1)$-fold cone satisfies $B_r(\operatorname{Cone}^{r-1}(G))^T B_r(\operatorname{Cone}^{r-1}(G)) = B_1(G)^T B_1(G) + (r-1)I_{|E(G)|}$, yielding the oriented simplicial cone-Brouwer benchmark $S_k(L_{r-1}^+(\operatorname{Cone}^{r-1}(G))) = f_r + \binom{k+1}{2} + (r-1)k = f_r + \frac{k(k+2r-1)}{2}$. Conversely, on the $(r+1)$-simplex boundary $\partial\Delta^{r+1} = K_{r+2}^{(r)}$ ($f_r = r+2$), every ridge has degree exactly $2$, so every zero-diagonal Hermitian unit-modulus matrix $M \in \mathbb{C}^{(r+2)\times(r+2)}$ (in particular every real Seidel matrix) is realized identically as $B_\phi^* B_\phi = (r+1)I_{r+2} + M$ for a $U(1)$-twisted coboundary on $\partial\Delta^{r+1}$.
2. **Universal $k=1$ Tightness & Oriented Holonomy Deficit (Theorem 3.1):** Every $(r+1)$-uniform linear hypergraph $\mathcal{H} = (V, E)$ ($|E|=m$) with any $U(1)$-twist $\phi$ obeys $\lambda_1(L^\phi(\mathcal{H})) \le m + r$, with equality iff $\mathcal{L}(\mathcal{H}) = K_m$ and $G_\phi$ is switching-equivalent to $(r+1)I_m + (J_m - I_m)$ (saturated by books, signless $\partial\Delta^{r+1}$, and every signless projective plane $Q(PG(2,q))$, whereas canonical oriented $L_{r-1}^+(\partial\Delta^{r+1})$ suffers strict holonomy deficit $\lambda_1 = r+2 < 2r+2$).
3. **Intersecting-Hypergraph Cauchy–Schwarz Ceiling & Tetrahedron Trichotomy (Theorem 4.1):** Every $m$-edge pairwise-intersecting $(r+1)$-uniform linear hypergraph obeys $S_k(L^\phi(\mathcal{H})) \le k(r+1) + \sqrt{k(m-k)(m-1)}$. Exhaustive zero-float certification over all $2^3 = 8$ gauge classes of $\partial\Delta^3 = K_4^{(2)}$ ($r=2, f_2=4$) yields the sharp $k=2$ trichotomy breaking the cone-Brouwer ceiling $5$:
   $$4\;\;(\text{oriented/signless}) \;<\; 5\;\;(\text{cone bound}) \;<\; 3+\sqrt{5}\;\;(\mathbb{Z}_2\text{-signed max}) \;<\; 2+2\sqrt{3}\;\;(U(1)\text{-Hermitian max}).$$
4. **Infinite Breakdown & Three-Tier Linear-Slope Hierarchy (Theorem 5.1):**
   - Balanced $3$-part Seidel signings on $\partial\Delta^{3t-1}$ ($r=3t-2$) achieve $S_2 - f_r = \frac{7}{3}r + \frac{2}{3}$.
   - Quaternionic $U(1)$ blowups $U_4 \otimes J_t - I_{4t}$ on $\partial\Delta^{4t-1}$ ($r=4t-2$) achieve $S_2 - f_r = \frac{3+\sqrt{3}}{2}r + (\sqrt{3}-1)$, establishing the strict three-tier linear-slope hierarchy $2r < \frac{7}{3}r < \frac{3+\sqrt{3}}{2}r < (1+\sqrt{2})r$.
   - Sylvester–Bush Hadamard blowups $W_{4^d} \otimes J_t - I_{4^d t}$ ($q = 2^d$, $k_d = 2^{d-1}(2^d+1)$) achieve purely real $\mathbb{Z}_2$-signed excess $(k_d + \frac{2^d-1}{2})r + (2^d-1)$, exceeding the cone-Brouwer linear slope by $+\frac{2^d-1}{2}r = \Theta(\sqrt{k_d}\,r) \to \infty$ for every $d\ge 1$.
5. **Universal $U(1)$-Twisted Linear-Hypergraph Bound & Exhaustive Signed Fano Plane (Theorem 6.1):** Proves $0 \preceq B_\phi^* D^{-1} B_\phi \preceq (r+1)I_E \implies S_k(L^\phi(\mathcal{H})) \le \sum_{i=1}^{(r+1)k} d_i^\downarrow(\mathcal{H}) \le |E| + \binom{(r+1)k}{2}$ for every $U(1)$-twisted linear $(r+1)$-hypergraph in 7 lines (generalizing Lew 2025), and exhaustively certifies all $2^8 = 256$ gauge classes of the signed Fano plane $PG(2,2)$ with zero floats, yielding exact global maxima $P_{k=2}(\lambda) = (\lambda-1)(\lambda^3-10\lambda^2+24\lambda-8)^2$ ($S_2-7 \approx 5.9879 > 5$) and $P_{k=3}(\lambda) = \lambda(\lambda^2-9\lambda+16)(\lambda^2-6\lambda+4)^2$ ($S_3-7 = \frac{7+\sqrt{17}+4\sqrt{5}}{2} \approx 10.0337 > 9$).

## Verification & Reproducibility

### Layer 1: Standalone Lean 4.36.0 (Zero Mathlib)
```bash
lean -DwarningAsError=true -o lean/SignedSimplicialBrouwer.olean lean/SignedSimplicialBrouwer.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
rm -f lean/SignedSimplicialBrouwer.olean
```
Audits all **18 auxiliary integer/polynomial declarations** (`0 sorry`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`, standard core axioms only).

### Layer 2: AST-Audited Zero-Float SymPy & `pytest`
In the GitHub repository layout (`scripts/` + `tests/`):
```bash
python scripts/verify_simplicial_brouwer.py
pytest -v
```
In the packaged AIRR archive layout (`python/` + `python/tests/`):
```bash
python python/verify_simplicial_brouwer.py
pytest -v python/tests
```

### Layer 4: Strictly Separated Numerical Diagnostics
```bash
python scripts/exploratory_simplicial_probes.py
```
