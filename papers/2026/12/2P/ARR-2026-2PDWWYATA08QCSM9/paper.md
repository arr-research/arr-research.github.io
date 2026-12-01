# Exact Home-Only Covers, Dirichlet-Divisor Harmonic Super-Grids, Sharp Bipartite Barriers, and 19.3x Exponent Compression for Metric Tree Covers

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-2PDWWYATA08QCSM9` (`v1`)  
**Date:** 2026-12-01

## Abstract

Recent work of Petruschka, Petruschka, and Tzalik (arXiv:2611.36129v1) shows that any k-tree Ramsey cover of distortion alpha for an n-point metric space can be compressed into an O(sqrt(k))-tree non-Ramsey cover of distortion O(alpha) via a bipartite pivot-labeling grid and a recursive splitting scheme, leaving open exact home-only cover thresholds, information-theoretic limits of bipartite pivot-labeling, sharper recursion constants below 450/K^2, and tightness of the 3*alpha pivot lemma. We resolve all four questions with exact combinatorial proofs and standalone Lean 4.36.0 / zero-float Python verification. First (Theorem 2.1), we classify zero-loss home-only covers completely: H(1) = 1, H(2) = 2, and H(k) = ceil(k/2) + 1 for every k >= 3, via an explicit paired-star construction and an odd-k single-center obstruction that sharpens the counting lower bound by +1. Second (Theorem 3.2), we prove a universal quadratic barrier 2L^2 >= m + 1 for deterministic (L, m) bipartite pivot-labeling schemes (ruling out o(sqrt(m)) schemes) and establish the exact optimum m*(2) = 3 via an entry-count pigeonhole argument. Third (Theorem 3.3), we introduce the Dirichlet-Divisor Harmonic Block Super-Grid construction achieving capacity D(L) = sum_{j=1}^L floor(L/j) for every L >= 1 via greedy pigeonhole column matching, strictly surpassing rectangular grids for all 1 <= L <= 10 (m(2)=3, m(3)=5, m(4)=8, ..., m(10)=27) and slashing the exact-alpha vs. pivot-recursion DP crossover from k = 39 (K = 20) down to k = 27 (K = 14). Fourth (Theorems 4.1 and 5.1), a half-matrix rectangular recursion compresses the asymptotic exponent constant from 450 to (C*)^2 = 12 + 8*sqrt(2) < 23.32 (>19.3x compression), yields a uniform all-k bound L_half(k)^2 <= 25k without additive constant, and proves exact 3*alpha tightness of Property (P) on three points. All core theorems are machine-checked in standalone Lean 4.36.0 (13 theorems, 0 sorry, 0 custom axioms) and an AST-audited zero-float Python suite (4/4 pytest).

## Verification Artifacts

- Standalone Lean 4.36.0 formalization (`lean -DwarningAsError=true`, 13 theorems, zero `sorry`, zero custom axioms): `lean/TreeCoverHarmonicSharp.lean`
- Deterministic pure-Python zero-float verifier (`pytest` 4/4 pass): `src/verify_tree_cover_harmonic_sharp.py`, `tests/test_tree_cover_harmonic_sharp.py`
- SHA-256-sealed JSON certificate ledger: `data/tree_cover_harmonic_sharp_certs.json`
