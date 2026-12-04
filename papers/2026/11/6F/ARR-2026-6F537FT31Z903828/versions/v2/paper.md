# Exact-Rational Lean 4 Mechanization of Degree-3 Local-Sum ReLU-MPNN Binary Run-Tree Verification, Parametric Base-b Tape Margins, and Degree-2 vs. Degree-3 Depth Thresholds

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)  
**Record:** `ARR-2026-6F537FT31Z903828` v2 (Major Extended Edition; supersedes v1)  
**Date:** 2026-12-04

## Abstract

Version 2 delivers a standalone, zero-import exact-rational (`RatQ`) Lean 4.36.0 mechanization (`lean/MpnnRunTreeRational.lean`, 44/44 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (`0/0/0`) stdlib-only exact-Q Python verifier (`src/verify_mpnn_runtree_v2.py`, `4/4 pytest -W error`) accompanying Salzer's degree-3 local-sum ReLU-MPNN satisfiability architecture (arXiv:2611.32595). It establishes:

1. **Parametric base-b rational tape encoding and base-optimality trichotomy (Theorems 2.1--2.2):** Directly over `RatQ` for any alphabet `{1..k}` and base `b >= k + 1`, exact push/pop inversion, interval preservation in `I_b = [1/(b-1), k/(b-1)]`, sharp wrong-pop separation gap `(b-k)/(b-1)`, and strict trichotomy (`b = k` exact collision, `b = k + 1` zero unit-boundary margin, `b = k + 2` minimal interior base with unit margin `1/(k+1)` and gap `2/(k+1)`).
2. **Exact ReLU-FNN polyhedral union recognizer with violation margin (Theorem 3.1):** Explicit nonnegativity hypotheses for `min_relu`, exact union zero-set `N_S(x) = 0 <-> x in S`, and quantitative lower bound `N_S(x) >= delta`.
3. **End-to-end arbitrary-height-h binary run-tree MPNN soundness, completeness, and corrupted-node rejection margin (Theorem 4.1):** For every height `h : Nat` (`2^(h+1)-1` nodes, `2^h` leaves, max degree `<= 3`), the `(h+2)`-layer local-sum ReLU-MPNN root output equals `1` iff there exists a valid `2^h`-step transition chain from `c_start` to an accepting configuration; any node incurring local error `>= eps` forces root output `<= max(0, 1 - eps)`.
4. **Sharp degree-2 vs. degree-3 L-hop capacity threshold and concrete exact-Q NTM execution (Theorem 5.1 & Table 1):** `2L + 1 < 2^(L+1) - 1` for all `L >= 2`, paired with full `(h+2)`-layer exact-Q MPNN execution for `h in {1,2,3,4}` (up to 16-step runs on 31-node trees) and exact corrupted-node rejection witnesses.

See `paper.pdf` for complete definitions, proofs, tables, and the Explicit Verification Boundary.
