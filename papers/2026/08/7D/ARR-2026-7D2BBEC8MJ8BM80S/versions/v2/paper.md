# Cellulation-Independent Boundary Gauge Averaging and Sharp Class-Sector Gaps in Two-Dimensional Yang–Mills

**Record:** `ARR-2026-7D2BBEC8MJ8BM80S` (Version 2)  
**Author:** Lluis Eriksson, Independent Researcher, Östersund, Sweden (`editor@airr.science`)  
**Date:** 2026-12-05

## Abstract

Let $\mathsf{G}$ be a nontrivial compact connected Lie group ($\dim(\mathsf{G}) \ge 1$) equipped with a bi-invariant Riemannian metric and normalized Haar probability measure. For two-dimensional $\mathsf{G}$ Yang–Mills lattice gauge theory with heat-kernel face weights, we prove a self-contained finite theorem on every regular finite piecewise-linear (PL) annular cellulation that maps the boundary-conditioned edge integral to the physical class-function transfer kernel:

$$Z_t(g,h) = \int_{\mathsf{G}} p_t(g x h^{-1} x^{-1})\,\mathrm{d}x = \sum_{\lambda \in \widehat{\mathsf{G}}} e^{-t c_\lambda} \chi_\lambda(g)\overline{\chi_\lambda(h)}.$$

Because $\dim(\mathsf{G}) \ge 1$, the nontrivial dual $\widehat{\mathsf{G}} \setminus \{\mathbf{1}\}$ is nonempty and $c_*(\mathsf{G}) = \min_{\lambda \ne \mathbf{1}} c_\lambda > 0$ exists. On the mean-zero class subspace $L^2_{\mathrm{cl}}(\mathsf{G})^0$, the transfer operator $T_t$ satisfies $\|T_t|_{L^2_{\mathrm{cl}}(\mathsf{G})^0}\| = e^{-t c_*(\mathsf{G})}$ and $\operatorname{gap}(T_t) = 1 - e^{-t c_*(\mathsf{G})}$, with equality space precisely the linear span of irreducible characters with Casimir $c_\lambda = c_*(\mathsf{G})$. For $\mathrm{SU}(2)$ in the stated normalization, $c_*(\mathrm{SU}(2)) = 3/4$ uniquely at the fundamental mode $n=1$; the central quotient $\mathrm{SO}(3) = \mathrm{SU}(2)/\{\pm I\}$ raises the minimum to $c_*(\mathrm{SO}(3)) = 2$ (exact ratio $8/3$).

## Summary of Version 2 Repairs and Verification Artifacts

1. **Formal Definition of Regular Finite PL Cellulation (Definition 3.1) and PL Radial Cut (Lemma 3.5):** Excludes loops, pinched faces, and wild non-PL edges so PL general position in Lemma 3.5 is self-contained (including explicit bigon subdivision and duplicated cut vertices $w_1^\pm, w_2^\pm$).
2. **Pointwise Fixed-Boundary Disk Collapse (Lemma 3.6) and Repaired Radial-Cut Disintegration (Lemma 3.7):**
   - Lemma 3.6 proves fixed-boundary disk collapse *pointwise* for every frozen boundary assignment $u_{\partial D}$ using a boundary-rooted internal spanning forest $T_{\mathrm{int}}$ ($k_v = 1$ on all boundary vertices $V(\partial D)$) and planar dual-tree Migdal face merging, eliminating any tied-vs-untied cut-edge gap.
   - Lemma 3.7 handles arbitrary cut lengths $m \ge 1$ via explicit interior gauge fixing along $\alpha = (e_1, \ldots, e_m)$ (with $k_{w_1} = k_{w_2} = 1$), explicit boundary prefixes $a_1, b_1$, Haar bi-invariant shift $x = a_1^{-1} y b_1$, and centrality of $A_D$, leading to Proposition 3.8 and Theorem 3.9.
3. **Nontrivial Group Hypothesis ($\dim(\mathsf{G}) \ge 1$):** Added throughout Theorem 1.1, Section 5, Theorem 5.1, Corollary 5.2, and Proposition 5.4, with Remark 1.2 separating the degenerate case $\mathsf{G} = \{1\}$.
4. **All-$L^2$ Parseval Strict Reflection Positivity (Appendix A):** Direct Parseval proof of strict positivity for all $F \in L^2_{\mathrm{cl}}(\mathsf{G}) \setminus \{0\}$.
5. **Archived Zero-Import Lean 4.36.0 Kernel (`lean/YangMillsClassGapCore.lean`):** 44/44 public theorems audited in `data/lean_axioms_audit.txt`, 0 `sorry`, 0 warnings under `lean -DwarningAsError=true`, 0 custom axioms.
6. **Archived Exact-`Fraction`/`Int` Python Verifier (`src/verify_ym2d_v2.py`, `tests/test_ym2d_v2.py`):** AST 0/0/0 (zero floats), 7/7 `pytest -W error`, directly integrating 5 distinct multi-edge $S_3$ annular cellulations (including a strictly regular zero-pinched-vertex 2-quadrilateral annulus and a 3-face cellulation with a genuine interior vertex) and 3 multi-edge $Q_8$ annular cellulations plus exact rational Chebyshev/Catalan $\mathrm{SU}(2)$ Weyl character orthogonality.
