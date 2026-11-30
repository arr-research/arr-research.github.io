# Complete Characterization of Two Distinct Eigenvalues at the Critical Sparse-Complement Boundary e(Gbar) = n - 2 via Faithful Chord Lifts and Closed-Form Spectral Drops

**AIRR ID:** `ARR-2026-35FG77E8VH8PXTTR` (`v1`)
**Author:** Lluis Eriksson (`editor@airr.science`)
**Date:** 2026-11-30
**Canonical PDF:** `paper.pdf` (16 pages, 1,180,165 bytes, SHA-256 `9c76ff083d372030b200d604a88d3a971841ff6fc1ec113c6a1bd02b041a0670`)

## Abstract

In the inverse eigenvalue problem for graphs (IEP-G), the parameter q(G) denotes the minimum number of distinct eigenvalues over all real symmetric matrices with off-diagonal zero-nonzero pattern G. Recently, Nguyen (arXiv:2611.09111) resolved the Sparse-Complement Conjecture by proving q(G) = 2 whenever e(Gbar) <= n - 3 (n >= 3). At the critical boundary e(Gbar) = n - 2, Barrett, Fallat, Furst, and Tait (ELA 42, 2026) characterized all bipartite complements, showing q(G) = 2 fails iff Gbar is a double star plus an isolated vertex S(a,b) + K_1 (a + b = n - 3). We completely settle the critical e(Gbar) = n - 2 boundary for all graphs of order n >= 4: across all non-bipartite complements H = Gbar with e(H) = n - 2, q(G) = 2 holds unconditionally for every n >= 6, with the unique non-bipartite exception across all orders being H = K_3 + 2K_1 at n = 5 (G = K_2 v bar(K_3), q(G) = 3). Combined with the bipartite classification, q(G) = 2 holds at e(Gbar) = n - 2 iff Gbar is neither S(a,b) + K_1 nor K_3 + 2K_1. Our self-contained proof introduces a 1-Chord-1-Dimension Faithful Lift, a closed-form Rank-2 Spectral-Drop Identity D_a G_0 D_a = I_3 - u u^T, a Generic t-Leaf Submersion, and a Rank-3 Orthogonal-Pair + Leaf Submersion. Core algebraic identities, obstructions, lift lemmas, degeneracy-excess bounds, and exact integer-scaled involutions are formalized in standalone Mathlib-free constructive Lean 4.36.0 (CriticalSparseQ2Core.lean, 665 lines, 25/25 public theorems, 0 Classical.choice, 0 sorry, -DwarningAsError=true), complemented by a zero-dependency zero-float exact rational Python suite certifying all 36 non-isomorphic complements at e(H) = n - 2 (n = 4..7) and five explicit rational SSP involutions.

## Main Results

1. **Theorem 1.1 (Complete Characterization at $e(\overline{G}) = n - 2$):** For every graph $G$ of order $n \ge 4$ with $e(\overline{G}) = n - 2$, $q(G) = 2$ holds iff $\overline{G} \notin \{S(a, b) \sqcup K_1 : a + b = n - 3\} \cup \{K_3 \sqcup 2K_1 \text{ (at } n=5\text{)}\}$. In particular, every non-bipartite complement at $e(H) = n - 2$ for all $n \ge 6$ satisfies $q(\overline{H}) = 2$ unconditionally.
2. **Theorem 1.2 (Exact Rational SSP Involutions):** Explicit rational $Q \in O_{\mathrm{sym}}(n, \mathbb{Q})$ with full SSP rank for $\mathrm{paw} \sqcup 2K_1$, $K_3 \sqcup K_2 \sqcup K_1$, $(K_3 + 2\text{ leaves}) \sqcup 2K_1$, $K_3 \sqcup 2K_2$ (zero isolated vertices), and $K_4 \sqcup 4K_1$.

## Formal & Computational Verification

- **Lean 4.36.0 (`src/lean/CriticalSparseQ2Core.lean`):** 665 lines, 30,896 bytes, SHA-256 `325f3f7201b2203ff692fdbea8f47d282523242295314075e6b05136d7a728e8`; 25/25 strictly constructive public theorems (3 zero-axiom, 3 `[propext]`, 19 `[propext, Quot.sound]`, 0 `Classical.choice`, 0 `sorryAx`, 0 `Lean.ofReduceBool`, `-DwarningAsError=true` exit 0).
- **Exact Rational Python (`src/python/verify_critical_q2.py`):** Zero-dependency, zero-float stdlib Python suite reproducing `data/verification_summary.json`.
