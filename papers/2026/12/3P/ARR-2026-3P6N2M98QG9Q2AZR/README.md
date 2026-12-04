# Rank-Stratified Toroidal-Core Radii of the Complex Elliptope, Exact 2D SIC-POVM Toroidal-Core Radius, and Sharpened PPT² Certificates for Diagonal Orthogonal Covariant Quantum Channels

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)

## Overview
This repository accompanies the manuscript establishing four self-contained theorems connecting the convex geometry of the complex elliptope $\mathcal{E}_d^{\mathbb{C}}$, the toroidal correlation polytope $\mathcal{T}_d = \operatorname{conv}\{u u^* : u \in \mathbb{T}^d\}$, 2D SIC-POVM / Bloch-sphere minimax geometry, and Christandl's $\mathrm{PPT}^2$ conjecture for Diagonal Orthogonal Covariant (DOC) quantum channels (building on Singh–Nechita 2021/2022, So–Zhang–Ye 2007, Fejes Tóth 1953 / Schütte 1955, and Márquez González `arXiv:2609.32979`):

1. **Theorem 3.2 (Frame-Coherence Phase-Splitting & Four-Line Recovery of $\lfloor\sqrt{d}\rfloor$):** Every rank-$r$ correlation matrix $M = V^*V \in \mathcal{E}_d^{\mathbb{C}}$ satisfies $(1 - \frac{1}{r\mu(V,U)})I_d + \frac{1}{r\mu(V,U)}M \in \mathcal{T}_d$ for every $U \in U(r)$, placing all unbiased frames ($\mu = 1/r$) directly in $\mathcal{T}_d$ and recovering $K_G^{\mathbb{C},\mathrm{Herm}}(d) \le \lfloor\sqrt{d}\rfloor$ in four lines via Li–Tam's extreme-point rank bound ($r^2 \le d$).
2. **Theorem 4.1 (Bloch-Sphere Hopf Reduction & Two-Circle Bound $K_G^{\mathbb{C},\mathrm{Herm}}(4) \le 1 + \frac{1}{\sqrt{2}}$):** Reduces rank-$2$ extreme points ($4 \le d \le 8$) to antipodal spherical cap covering $c_*(d)$ on $S^2$ ($K_G^{\mathbb{C},\mathrm{Herm}}(d) \le 1 + c_*(d)$), breaking the universal coefficient $4$ across all $4 \le d \le 8$ via self-contained cap area ($2 - \frac{1}{d}$) and the calculus-free two-circle identity $\frac{1}{2(1-t^2)} + \frac{1-t}{1+t} - 1 = \frac{(2t-1)^2}{2(1-t^2)} \ge 0$ at $d=4$ ($1 + \frac{1}{\sqrt{2}} \approx 1.7071$; further sharpenable via Fejes Tóth 1953 / Schütte 1955 toward the hexagonal-bipyramid lower bound $\sqrt{3/7}$).
3. **Theorem 5.1 (Exact 2D SIC-POVM Toroidal-Core Radius $\tau_{\mathbb{C}}(M_{\mathrm{SIC}}) = \frac{\sqrt{3}}{2}$):** Proves $\tau_{\mathbb{C}}(M_{\mathrm{SIC}}) = \frac{\sqrt{3}}{2}$ via an explicit 4-atom $\{\pm 1, \pm i\}^4$ decomposition and a five-line calculus-free 3-point DFT + square-completion dual witness proof, establishing $K_G^{\mathbb{C},\mathrm{Herm}}(d) \ge \frac{2}{\sqrt{3}} \approx 1.1547$ for all $d \ge 4$.
4. **Theorem 6.2 (Pair-Peeled Toroidal-Core $\mathrm{PPT}^2$ Certificates for DOC Channels):** Peels the $C_1$-interference block into $\binom{d}{2}$ separable $2\times 2$ PPT states, strictly improves Márquez González's (`arXiv:2609.32979`) universal $d=4$ mixing coefficient from $4$ to $2+\sqrt{2} \approx 3.4142$ (and $4 - \frac{2}{d} < 4$ for $5 \le d \le 8$, expanding the exact closed-form $d=4$ bistochastic threshold from $\frac{1}{4}$ to $\frac{1+3\sqrt{5+2\sqrt{2}}}{22+9\sqrt{2}} \approx 0.270497$), and proves unconditional zero-gap $\mathrm{PPT}^2$ across the entire continuous bistochastic family $a \in [0, 1]$ in every dimension $d \ge 2$ when normalized coherences lie in $\mathcal{T}_d$ (including all rank-1 and unbiased frames).

## Verification Pipeline

### Layer 1 — Standalone Lean 4.36.0 (`0 sorry`, standard core axioms only)
```bash
lean -DwarningAsError=true -o lean/ToroidalElliptopeDOC.olean lean/ToroidalElliptopeDOC.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
```
(`#print axioms` is Lean 4's executable kernel audit command.)

### Layer 2 — AST-Audited Zero-Float SymPy (`ZERO_FLOAT_AST_CLEAN`)
From the GitHub repository root:
```bash
python scripts/verify_toroidal_doc_ppt2.py
pytest -v
```
From the packaged AIRR deposit directory:
```bash
python python/verify_toroidal_doc_ppt2.py
pytest -v python/tests
```

### Layer 4 — Exploratory Numerical Diagnostics (Figure 1 data, never cited as proof)
```bash
python scripts/exploratory_toroidal_probes.py   # or python python/exploratory_toroidal_probes.py on AIRR
```

## Licensing
- Manuscript (`paper/main.tex`, `paper/main.pdf`): `CC-BY-4.0`.
- Code & Lean 4 formalization (`lean/`, `scripts/`, `tests/`): `MIT`.
