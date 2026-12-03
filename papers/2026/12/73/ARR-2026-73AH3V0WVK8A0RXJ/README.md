# Universal Non-Abelian Operator Plaquette Formula, Sum-of-Squares Floor $2-d$, Cocycle Rigidity of $\mathbb{Z}_2$ Frustration Graphs, and Macroscopic Clifford Half-Flux Curvature Separation on Hypercubes

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)

This repository contains the complete four-layer formal and symbolic verification artifacts accompanying the manuscript *Universal Non-Abelian Operator Plaquette Formula, Sum-of-Squares Floor $2-d$, Cocycle Rigidity of $\mathbb{Z}_2$ Frustration Graphs, and Macroscopic Clifford Half-Flux Curvature Separation on Hypercubes*.

## Main Results

1. **Universal Non-Abelian $U(r)$ Block Plaquette Formula & Exact $SU(2)$ Isotropic Spectrum (Theorem 3.1):**
   For every $d \ge 2$, every fiber rank $r \ge 1$, and every $U(r)$ connection $\sigma : E_d \to U(r)$ on the hypercube $Q_d$ with oriented incident plaquette holonomies $H_{ij} \in U(r)$ ($H_{ji} = H_{ij}^*$), $\ker(S_{\mathrm{W}}(\mathbf{H}_x)) \subseteq \ker(\mathbf{B}(\mathbf{H}_x))$ holds automatically and
   $$\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, \sigma)(x) = \lambda_{\min}\!\left(2 I_{dr} + 2 W(\mathbf{H}_x) - \mathbf{B}(\mathbf{H}_x)\, S_{\mathrm{W}}(\mathbf{H}_x)^+ \, \mathbf{B}(\mathbf{H}_x)^*\right).$$
   For $H_{ij}(\varepsilon) = \exp(i\varepsilon F_{ij})$, the infinitesimal limit equals $\lambda_{\min}(2I_{dr} - \mathbf{D}_F C_F^+ \mathbf{D}_F^*)$, and on $Q_3$ the non-abelian $SU(2)$ isotropic field $(e^{i\varepsilon\sigma_x}, e^{i\varepsilon\sigma_y}, e^{i\varepsilon\sigma_z})$ has exact $6\times 6$ spectrum $\{-\sin\varepsilon\text{ (mult 2)},\; 2\text{ (mult 2)},\; 1+\cos\varepsilon+\sin\varepsilon\text{ (mult 2)}\}$ for all $\varepsilon \in (0,\pi]$.

2. **"The Book" Non-Abelian Operator Sum-of-Squares Floor & Triple-Plaquette Cocycle Rigidity (Theorem 4.1):**
   Resolving Open Problem 1 of Eriksson (`ARR-2026-3XBC589PAR9ZGV7M`), we prove the exact operator sum-of-squares identity
   $$2\min_w \Gamma_2^\sigma(f)(x) - (2 - d)\|u\|_2^2 = \left\|\sum_{i=1}^d u_i\right\|_2^2 + \sum_{1\le i < j \le d}\left\|\frac{I_r - H_{ij}}{2}\,c + u_i - H_{ij} u_j\right\|_2^2 \ge 0,$$
   establishing the universal non-abelian floor $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, \sigma) \ge 2 - d$ across all $d\ge 2, r\ge 1$, with exact equality multiplicity $\dim\ker(M - (2-d)I_{dr}) = \dim\mathcal{F} - \dim\mathcal{F}_0$, where $\mathcal{F} = \{v_1\in\mathbb{C}^r : H_{1i}H_{ij}H_{j1}v_1 = v_1\;\forall i,j\}$.

3. **Unique Global Extremality of Complete Bipartite $\mathbb{Z}_2$ Frustration Graphs & $U(1)$ Coboundaries (Theorem 5.1):**
   Resolving Open Problem 3 of Eriksson (`ARR-2026-3XBC589PAR9ZGV7M`), over all $2^{\binom{d}{2}}-1$ nonempty simple graphs $H_F$ on $[d]$, $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, \sigma_{H_F}) \ge 2 - d$ with equality **if and only if** $H_F$ is complete bipartite $K_{a,b}$ ($a,b\ge 1$, $a+b=d$). For $U(1)$ fields, equality holds iff $\phi_{ij} \equiv \alpha_i - \alpha_j \pmod{2\pi}$ is a nonzero exact 1-coboundary.

4. **Exact Clifford Half-Flux Spectrum & Macroscopic Linear-in-$d$ Non-Abelian vs Abelian Separation (Theorem 6.1):**
   For every $d\ge 3$ and Hermitian Clifford generators $\{e_1,\dots,e_d\}\subset U(r)$, the pure half-flux field $H_{ij} = e_i e_j$ ($H_{ij}^2 = -I_r$, $\mathrm{Tr}(H_{ij})=0$) collapses to $M(Q_d,\mathbf{H}_{\mathrm{Clif}}) = 2I_{dr} - d\, V_2 V_2^*$, saturating the universal floor $2-d$ with exact spectrum $\{2-d\text{ (mult }r\text{)},\; 2\text{ (mult }(d-1)r\text{)}\}$. By contrast, every abelian $U(1)$ pure half-flux field ($\phi_{ij}\in\{\pm\pi/2\}$) satisfies $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d,\Phi_{\pm\pi/2}) \ge \frac{5-3d}{4}$ (exact $1-\sqrt{3}$ at $d=3$), proving an unconditional linear-in-$d$ separation $\ge \max(2-\sqrt{3}, \frac{d-3}{4}) \to +\infty$, complemented by an explicit global all-half-flux $SU(2)$ cube on $Q_3$ with curvature $-1$.

## Layered Verification & Quick Reproduction

| Layer | Files | Scope |
|---|---|---|
| Layer 1: Lean 4.36.0 | `lean/NonAbelianHypercubeRicci.lean`, `lean/AuditAxioms.lean` | Standalone zero-Mathlib (`-DwarningAsError=true`, `0 sorry`, standard core axioms only): 16 theorems including $2\times 2$ non-abelian unitary SOS floor on $Q_3$, all-dimension `Fin d` graph-theoretic uniqueness of complete bipartite $\mathbb{Z}_2$ minimizers, Pauli/Clifford half-flux relations, global $SU(2)$ cube, calculus-free abelian convex square identity, and $SU(2)$ Yang–Mills commutator slope. |
| Layer 2: Zero-Float SymPy | `scripts/verify_nonabelian_hypercube.py`, `tests/test_nonabelian_hypercube.py` | AST-audited zero-float (`ZERO_FLOAT_AST_CLEAN`, `5/5 pytest`): 14x14 rational non-commuting $SU(2)$ elimination on $Q_3$, exact all-$\varepsilon$ $\{-\sin\varepsilon, 2, 1+\cos\varepsilon+\sin\varepsilon\}$ spectrum, 8x8 SOS matrix factorization, exhaustive 63-graph $\mathbb{Z}_2$ check on $Q_4$, exact Clifford $M=2I-d V_2 V_2^*$ ($d=3,4,5$), and all-8-vertex global $SU(2)$ cube spectra. |
| Layer 3: Analytic Proofs | `paper/main.tex`, `paper/main.pdf` | Self-contained analytic proofs for arbitrary $d \ge 2$ and $r \ge 1$. |
| Layer 4: Exploratory Probes | `scripts/exploratory_nonabelian_probes.py` | Strictly separated numerical diagnostics reproducing Figures 1–2. Never cited as proof. |

```bash
# Layer 1: Lean 4.36.0 + Axiom Audit
lean -DwarningAsError=true -o lean/NonAbelianHypercubeRicci.olean lean/NonAbelianHypercubeRicci.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean

# Layer 2: Zero-Float SymPy + pytest
python scripts/verify_nonabelian_hypercube.py
pytest -v

# Layer 4: Exploratory numerical diagnostics (strictly separated)
python scripts/exploratory_nonabelian_probes.py
```

## License
- Code & Lean 4 formalization: MIT (`LICENSE`)
- Manuscript: CC-BY-4.0
