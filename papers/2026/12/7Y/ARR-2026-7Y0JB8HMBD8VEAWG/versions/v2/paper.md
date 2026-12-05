# Parametric Double-Gadget Capacity, Exact 12-Vertex Forest Minimality, Extremal Transition-Graph Classification, and Exact-Z Realizations for Pseudolinear Polygon Intersections

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden · `editor@airr.science`)  
**Record:** `ARR-2026-7Y0JB8HMBD8VEAWG` · **Version:** `v2` (`arr:version:92494d62-6f36-4197-8792-a48c3f221699`) · **Date:** December 5, 2026  
**Canonical PDF SHA-256:** `252c92ad07057b657bb8d9955ab25b375638ba0d9dce2006695b0d3b90bb9b9b`

---

## Abstract

For two simple pseudolinear polygons $P$ and $Q$ with odd side counts $m, n \ge 3$ in a common simple affine pseudoline arrangement, Bakaev (`arXiv:2611.37919v1`) settled the Ackerman–Keszegh–Rote pseudolinear generalization of the 1993 Dillencourt–Mount–Saalfeld conjecture, proving $X(P, Q) \le (m - 1)(n - 1) + 2$ via a topological Eight-Side Lemma and a disjointness-graph cycle-rank inequality $c - \mu \le 4 \implies c - \mu \le 3$. Working above an explicit, self-contained combinatorial axiom interface **(A1)–(A4)** cleanly isolating Bakaev's topological and star-cut allocation inputs, we establish four structural sharpenings and verified constructions:

1. **Exact parametric double-gadget capacity law & 12-vertex forest minimality:** $k \le \mu(U) + \min(\mu(U), 2D) + 6 + \mathbf{1}_{D \ge 1} \le 2\mu(U) + 7$, backed by post-deletion nearness monotonicity, finite-list degree-2 confinement, a direct forest edge-counting proof of $D_{\mathrm{surv}} = 0 \implies k_P, k_Q \le 3$, uniqueness $k_{\mathrm{surv}} = 7 \iff (D_{\mathrm{surv}} = 1 \wedge k_P = k_Q = 4)$, and $V_{\min}(k_{\mathrm{surv}} = 7) = V_{\min}(k_{\mathrm{surv}} = 6; D_{\mathrm{surv}} = 0) = 12$ proved via $\mathrm{Fin}\,12 \hookrightarrow \mathrm{Fin}\,V$ and certified by minimal 12-vertex tree ($T_{12}$) and two-tree forest ($F_{12}$) witnesses.
2. **Complete exhaustive extremal transition-graph classification:** Across all $c \ge 3$ at $X = (m - 1)(n - 1) + 2 \iff c = \mu + 3$ under **(A1)–(A4)**, resolving all five regimes (including $c \in \{3, 4\}$ for star-plus-triangle and two distinct stars, and $3 \le c \le 7$ as well as $c \ge 8$ for $D \ge 1$ common stars), establishing exact ceilings ($c \le 5, 6, 7$, and $c \le 5$ with $\mu_{\mathrm{leaves}} \le 5 - c$ for $D = 0$ common stars), a strict even crossing-deficit gap $\Delta X \ge 2$ above each ceiling, unconditional $c \le 7$ for every $D = 0$ extremal pair, and large-component rigidity ($c \ge 8$) forcing a common star $H \cong K_{1, c-1}$ with $\sum_{V \ne U} \mu(V) \le 1$ and $D \ge \lceil (c - 6)/2 \rceil$.
3. **Standalone Lean 4.36.0 formalization:** All 14 public theorems in `lean/PseudolinearIntersectionsSharp.lean` (1,186 lines; 0 imports, 0 `sorry`, 0 warnings, 0 `Classical.choice`, 0 `Lean.ofReduceBool`, verbatim `#print axioms` audit in `data/lean_axioms_audit.txt`).
4. **Explicit closed-form integer constructions & corrected full transition graphs:** Odd–odd $(m - 1)(n - 1) + 2$ ($H \cong K_3$, 3 double gadgets; 25/25 pairs for $m, n \in \{3,5,7,9,11\}$), even–even $mn$ ($H \cong C_m \sqcup C_n$; 16/16 pairs for $m, n \in \{4,6,8,10\}$), even–odd $m(n - 1)$ ($H \cong C_n$; 20/20 pairs for $\{4,6,8,10\} \times \{3,5,7,9,11\}$), and simultaneous $k$-triangle systems attaining $3k(k - 1)$ crossings ($k \in \{3, 4, 5\} \to 18, 36, 60$), all 100% certified in full strict general position and with exact full transition graphs $H$.

---

## Key Results Summary

### Explicit Combinatorial Interface (A1)–(A4)
- **(A1)** Transition-graph type-subgraphs $H_P, H_Q \subseteq H$ are pairwise-incident with $E(H) = E(H_P) \cup E(H_Q)$, and $H$ is connected for odd $m, n \ge 3$ at $c \ge 2$ (`arXiv:2611.37919v1`, Sec. 2).
- **(A2)** Selected bases $\mathcal{S}(U)$ satisfy (a) at most 2 bases per neighbor (vertex-disjoint if 2), (b) pure-base vertex-disjointness, and (c) **explicit vertex-degree cap** $\deg_{\mathcal{S}}(v) \le 2$ (stated explicitly as part of the interface rather than derived from pure-base disjointness alone).
- **(A3)** Same-type distinct-neighbor bases are near in $U$, and Bakaev's surviving-type cap gives $k_P, k_Q \le 4$ in any cycle-breaking forest $F = U - W$ (`arXiv:2611.37919v1`, Lemma 5).
- **(A4)** Bakaev's Section 3 allocation inequalities: (a) two triangles $3 \le c \le 5$ with $\mu \ge 1$ if $c = 5$; (b) star + triangle ($c \ge 5$): $2(c - 3) \le \mu + 3$; (c) two distinct stars ($c \ge 5$): $2(c - 2) \le \mu + 6$ with $\mu \ge 1$ if $c = 5$; (d) common-star leaf allocation ($H \cong K_{1, c-1}$ centered at $U$, $c \ge 3$): $k(U) \ge 2(c - 1)$.

### Exhaustive Extremal Classification Table at $c = \mu + 3$ (all $c \ge 3$)

| Transition-graph regime (all $c \ge 3$) | Interface bound (A1)–(A4) | Extremal $(c, \mu)$ states | Gap above ceiling | Extra rigidity at equality |
| --- | --- | --- | --- | --- |
| Two triangles ($H_P, H_Q \cong K_3$) | $3 \le c \le 5$; $c = 5 \implies \mu \ge 1$ | $(3,0), (4,1), (5,2)$ | impossible ($c \ge 6$) | $c = 5 \implies \mu = 2$ |
| Star + triangle | $c \in \{3,4\}$ free; $c \ge 5 \implies 2(c-3) \le \mu + 3$ | $c \in \{3,4,5,6\}$, $\mu = c - 3$ | $c - \mu \le 1$ ($c \ge 7$) | $\Delta X \ge 2$ for $c \ge 7$ |
| Two distinct stars | $c \in \{3,4\}$ free; $c \ge 5 \implies 2(c-2) \le \mu + 6$ | $c \in \{3,4,5,6,7\}$, $\mu = c - 3$ | $c - \mu \le 1$ ($c \ge 8$) | $\Delta X \ge 2$ for $c \ge 8$ |
| Pure common star ($D = 0$) | $2(c - 1) \le \mu(U) + 6$ | $(3,0), (4,1), (5,2)$ | $c - \mu \le 1$ ($c \ge 6$) | $\mu_{\mathrm{leaves}} \le 5 - c$; all $D = 0$: $c \le 7$ |
| Double common star ($D \ge 1$) | $2(c - 1) \le \mu(U) + \min(\mu(U), 2D) + 7$ | $3 \le c \le 7$ and $c \ge 8$ (only!) | — | $\mu_{\mathrm{leaves}} \le 1$, $D \ge \max(1, \lceil(c-6)/2\rceil)$ |

### Exact-$\mathbb{Z}$ Geometric & Full Transition-Graph Certificates

| Family | Verified instances | Exact $X$ | $|E(G)|$ | $(c, \mu)$ / Full $H$ | Full strict GP | Lean 4 `rfl` (incl. $H$) |
| --- | --- | --- | --- | --- | --- | --- |
| Odd–odd $(P_m, Q_n)$ | 25/25 ($\{3,5,7,9,11\}^2$) | $(m-1)(n-1)+2$ | $m+n-3$ | $(3,0)$ / $K_3$ (3 double) | 25/25 | $(3,3)\to 6$, $(5,5)\to 18$ ($K_3$) |
| Even–even $(P_m, Q_n)$ | 16/16 ($\{4,6,8,10\}^2$) | $mn$ | $0$ | $(m+n,0)$ / $C_m \sqcup C_n$ | 16/16 | $(4,4)\to 16$ ($C_4 \sqcup C_4$) |
| Even–odd $(P_m, Q_n)$ | 20/20 ($\{4,6,8,10\} \times \{3,5,7,9,11\}$) | $m(n-1)$ | $m$ | $(n,0)$ / $C_n$ | 20/20 | $(4,3)\to 8$ ($C_3$), $(4,5)\to 16$ ($C_5$) |
| Multi-triangle ($k$ 3-gons) | 3/3 ($k \in \{3,4,5\}$) | $18, 36, 60$ | $3\binom{k}{2}$ | pairwise $K_3$ | 3/3 | $k = 3 \to 18$ |

See `paper.pdf` (canonical source of truth) and `paper.tex` for full proofs, closed-form vertex coordinate formulas, Figure 1, and the complete 14-theorem Lean 4.36.0 axiom audit table (`data/lean_axioms_audit.txt`).
