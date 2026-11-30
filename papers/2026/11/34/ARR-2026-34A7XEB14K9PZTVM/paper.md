# Universal Shadow Collapse and Exact Steiner Values for Set-Coloring Ramsey Numbers of Matchings with Multiple Intersections

**AIRR ID:** `ARR-2026-34A7XEB14K9PZTVM` (`v1`)
**Author:** Lluis Eriksson (`editor@airr.science`)
**Date:** 2026-11-30
**Canonical PDF:** `paper.pdf` (14 pages, 1,243,331 bytes, SHA-256 `ed4d7026d3b62e07cdf4b162c9efef68a672ca9f17174677f4c40139d2025987`)

## Abstract

For integers r >= s >= t >= 1 and a graph G, the set-coloring Ramsey number with multiple intersections R(G; r, s, t), introduced by Chen, Ding, Fan, Hu, Jiang, and Wang (arXiv:2611.15376, 2026), is the least N such that every edge-coloring chi: E(K_N) -> binom([r], s) contains a copy of G whose edges share at least t common colors. We prove that for every matching mK_2 (m >= 2) and every s > t >= 2, R(mK_2; r, s, t) collapses strictly below the shadow bound R(mK_2; binom(r, t), binom(s, t), 1) by an asymptotic multiplicative factor approaching 1/2: writing B = binom(s, t) >= 3, L = 4m - 5, D_0(s, t) = sum_{j=2}^{min(s-t+1, B-1)} binom(B-1, j), and D = (m-1) D_0(s, t), we prove unconditionally (m-1) P(r, s, t) + m + 1 <= R(mK_2; r, s, t) <= floor((8 L (m-1) binom(r, t) + (2 L B + 2 D + 1)^2) / (8 L B)) + 1 for all r >= s (Theorem 1.1). Comparing against the t = 1 shadow bound, we determine the exact asymptotic collapse ratio ceil(B/2)/B for m = 2 (an exact factor of 1/2 for every even binom(s, t)) and prove strict multiplicative separation <= ceil((B+1)/2)/B < 1 for all m >= 2 via an explicit deterministic affine-slope construction (Theorem 1.2). For (m, s, t) = (2, 3, 2), a sharp three-class quadratic elimination (F(m_0, m_1, m_2) <= 42) proves R(2K_2; r, 3, 2) <= floor(binom(r, 2)/3) + 3 for all r >= 3, yielding exact equality R(2K_2; r, 3, 2) = r(r - 1)/6 + 3 for every Steiner Triple System order r = 1, 3 (mod 6) and R(2K_2; 5, 3, 2) = 6 (Theorem 1.3). Nineteen core algebraic/elimination lemmas, the abstract covering schema, and three concrete finite coloring certificates are formally verified in standalone Mathlib-free constructive Lean 4.36.0 (SetColoringMatchingShadowCollapseCore.lean, 488 lines, 4 zero-axiom, 2 [propext], 13 [propext, Quot.sound], 0 Classical.choice, 0 sorry, -DwarningAsError=true), complemented by a zero-float Python suite certifying 8 exact backtracking values, 8 STS constructions up to K_119, 9 general packing colorings, 6 complementary-clique colorings, 7 t = 1 lower-bound colorings (3 disjoint-star m = 2 and 4 affine-slope m >= 3), and 17,576 quadratic grid points (0 failures).

## Main Theorems

- **Theorem 1.1 (Universal Shadow Collapse):** For all $m \ge 2$ and $r \ge s > t \ge 2$, $(m-1)P(r,s,t)+m+1 \le R(mK_2; r, s, t) \le \lfloor (8 L (m-1)\binom{r}{t} + (2 L B + 2 D + 1)^2)/(8 L B) \rfloor + 1$.
- **Theorem 1.2 (Exact Shadow Separation):** For $m = 2$, $\lim_{r \to \infty} R(2K_2; r, s, t) / R(2K_2; \binom{r}{t}, B, 1) = \lceil B/2 \rceil / B$ ($1/2$ for all even $B = \binom{s}{t}$); for all $m \ge 2$, $\limsup \le \lceil (B+1)/2 \rceil / B < 1$.
- **Theorem 1.3 (Exact Steiner Triple System Values):** For all $r \ge 3$, $R(2K_2; r, 3, 2) \le \lfloor \binom{r}{2}/3 \rfloor + 3$, giving exact equality $R(2K_2; r, 3, 2) = r(r-1)/6 + 3$ for every $r \equiv 1, 3 \pmod{6}$ and $R(2K_2; 5, 3, 2) = 6$.

## Formal & Computational Verification

- **Lean 4.36.0 (`src/lean/SetColoringMatchingShadowCollapseCore.lean`):** 488 lines, 24,080 bytes, SHA-256 `b09259839a1d5a6c1d9e4a522b8333e30792dd73c150ffefc94fd1f3782db792`; 19/19 strictly constructive public theorems (4 zero-axiom, 2 `[propext]`, 13 `[propext, Quot.sound]`, 0 `Classical.choice`, 0 `sorryAx`, 0 `Lean.ofReduceBool`, `-DwarningAsError=true` exit 0).
- **Zero-float Python (`src/python/verify_set_coloring_matching_shadow_collapse.py`):** Certifies 8 exact backtracking values, 8 STS constructions up to $K_{119}$, 9 general packing colorings ($m \in \{2,3,4\}$), 6 complementary-clique colorings, 7 affine-slope $t=1$ colorings, and 17,576 quadratic grid points (0 failures).
