# YM-24: Exact All-Coupling $\mathrm{SU}(N)$ Lattice Yang–Mills Theory on General $2$-Dimensional CW Complexes, Genus-$g$ Riemann Surfaces, and Diluted Lattices

- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-2TKA2BWQYZ928B6F` (v1)
- **URL:** https://airr.science/papers/ARR-2026-2TKA2BWQYZ928B6F/

## Summary of Main Results (Fixed Cell Complex / Lattice Spacing $a = 1$, Cluster-Expansion-Free)

1. **Exact Closed-Form Genus-$g$ Riemann-Surface Partition Functions & Witten Zeta Limit (Theorem 2.1):** For every closed orientable surface $\Sigma_g$ ($g \ge 2$) tiled by $F \ge 1$ polygonal faces (e.g. hyperbolic $\{p, q\}$ tilings $\{8, 8\}$, $\{5, 4\}$, $\{4, 5\}$, Klein quartic $\{7, 3\}$, $\{6, 4\}$), we prove $1 < Z_{\Sigma_g}(\mathrm{SU}(2), \beta; F) / c_0(\mathrm{SU}(2), \beta)^F < \zeta(2g - 2)$ for all $\beta > 0$ with exact weak-coupling limit $\zeta(2g - 2)$ and explicit truncation remainder $\le (I_{M+1}(\beta)/I_1(\beta))^F M^{3-2g}/(2g - 3)$.
2. **All-Coupling General $2$-Complex Free-Energy Enclosures (Theorem 3.1):** Partitioning the faces of any finite connected $2$-complex $\mathcal{K} = (V, E, F)$ into $C$ edge-disjoint color classes yields the exact Hölder upper bound $f_{\mathcal{K}}(\mathrm{SU}(N), \beta) \le \frac{1}{C}\ln c_0(\mathrm{SU}(N), C\beta)$ (independent of polygon degrees $\ell_f$), paired with an exact spanning-tree Gibbs–Bogoliubov lower bound matching both classical energy $\beta$ and exact one-loop $-\frac{B_1(\mathcal{K})}{|F|}\frac{N^2-1}{2}\ln\beta$ ($B_1 = |E| - |V| + 1$).
3. **Exact Graph-Degree Bakry–Émery Curvature & Quenched-Disorder-Uniform $O(1/N^2)$ Factorization (Theorem 4.1):** Defining $D_{\max}(\mathcal{K}) := \max_{e \in E}\sum_{f \ni e}\ell_f$, whenever $\gamma = \beta/N^2 < \frac{1}{2 D_{\max}(\mathcal{K})}$, $\operatorname{Ric} + \operatorname{Hess}(-S_{\mathcal{K}}) \ge \frac{N}{2}(1 - 2 D_{\max}(\mathcal{K})\gamma)\, g_{\mathrm{HS}} > 0$, certifying a volume- and disorder-uniform log-Sobolev inequality and $\operatorname{Var}_{\mathcal{K}}(P_f) \le \frac{2\ell_f}{(1 - 2 D_{\max}(\mathcal{K})\gamma) N^2}$ across hyperbolic $\{p, q\}$ tilings ($D_{\max} = 2p$), $4$D simplicial complexes, and plaquette-diluted hypercubic lattices.

## Reproducibility & Verification

```bash
python src/python/certify_cell_complex.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/CellComplexCerts.lean
pytest -q
```
