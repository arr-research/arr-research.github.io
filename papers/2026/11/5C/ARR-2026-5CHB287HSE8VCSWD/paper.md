# Complete Determination of the Proportional Choice Number of K_{2,m} via Odd-k Universal-Parity Alternating Shifts

**AIRR ID:** `ARR-2026-5CHB287HSE8VCSWD` (`v1`)
**Author:** Lluis Eriksson (`editor@airr.science`)
**Date:** 2026-11-30
**Canonical PDF:** `paper.pdf` (15 pages, 1,158,989 bytes, SHA-256 `b894f962edbd9a00f50837b7dd20456c0e86192f0c68e2f406471a250a4c98c6`)

## Abstract

Proportional choosability, introduced by Kaul, Mudrock, Pelsmajer, and Reiniger (2019), is a list-coloring analogue of equitable coloring in which every color c appearing in eta_L(c) vertex lists of a k-assignment L on a graph G must be used between floor(eta_L(c)/k) and ceil(eta_L(c)/k) times in a proper L-coloring. For complete bipartite graphs K_{2,m}, Mudrock, Hewitt, Shin, and Smith (Graphs and Combinatorics 37, 2021) proved max{3, 1+ceil(m/2)} <= chi_pc(K_{2,m}) <= m + 1 - floor(m/3) (m >= 2). Recently, Eriksson (ARR-2026-4ZFPQVH4AF96180M, 2026) narrowed the gap to exact equality chi_pc(K_{2,m}) = 2 + floor(m/2) for all m >= 5 with m != 0 (mod 4) and left open whether chi_pc(K_{2,4r}) equals 2r + 1 or 2r + 2 for r >= 1. We resolve this open problem completely: for every odd integer k >= 3 (k = 2r + 1), the critical graph K_{2, 2k-2} = K_{2, 4r} is proportionally k-choosable, establishing chi_pc(K_{2,4r}) = 2r + 1 for all r >= 1. Combined with prior results, this yields the exact closed-form period-4 staircase formula for every integer m >= 1: chi_pc(K_{2,1}) = 2 and chi_pc(K_{2,m}) = ceil(m/2) + 1 + 1_{m = 2 (mod 4)} for all m >= 2, proving that the 2021 lower bound is exact for all m >= 2 except the 2-adic pinch class m = 2 (mod 4) (m >= 6), where it jumps by exactly +1. At the critical vertex count |V(K_{2, 2k-2})| = 2k, universal colors (eta_L(c) = 2k, forced multiplicity exactly 2) and tight boundary sets (|S| = |B_free| = k - 1) arise; our proof overcomes both obstructions via universal-color double-A/push-B swaps, slack-drop shifts, and two parity contradictions (2q' = k - 2 and k - 1 <= 2w_2' <= k - 2) that hold exclusively for odd k. All 26 arithmetic, proportional-bound, and odd-k parity contradictions are formally verified in standalone Mathlib-free constructive Lean 4.36.0 (ExactProportionalK2mCore.lean, 357 lines, 26/26 public theorems, 1 zero-axiom, 25 [propext, Quot.sound], 0 Classical.choice, 0 sorry, -DwarningAsError=true), while a zero-dependency, zero-float Python suite constructively verifies 6,000/6,000 instances on K_{2,4r} (r = 1..4), all 350 4-color and 2,145 5-color palette enumerations (2,425 deduplicated tuples, plus explicit audit of all 72 tight (1x6, 4x3) matrices) on K_{2,4}, all 145 2- to 4-color palette enumerations on K_{2,1}, and the aggregate rigid-demand parity-pinch audit for k = 3..10.

## Main Results

1. **Theorem 1.1 (Critical Odd-$k$ Proportional Choosability of $K_{2, 2k-2}$):** For every odd integer $k \ge 3$ ($k = 2r + 1$), $K_{2, 2k-2} = K_{2, 4r}$ is proportionally $k$-choosable.
2. **Corollary 1.2 (Complete Closed-Form Classification of $\chi_{pc}(K_{2,m})$):** $\chi_{pc}(K_{2,1}) = 2$ and $\chi_{pc}(K_{2,m}) = \lceil m/2 \rceil + 1 + \mathbf{1}_{m \equiv 2 \pmod 4}$ for every integer $m \ge 2$.

## Formal & Computational Verification

- **Lean 4.36.0 (`src/lean/ExactProportionalK2mCore.lean`):** 357 lines, 16,456 bytes, SHA-256 `f51775325056e23da054c2d487d39b69128c0cd0929c0d785cfd814fec091819`; 26/26 strictly constructive public theorems (1 zero-axiom, 25 `[propext, Quot.sound]`, 0 `Classical.choice`, 0 `sorryAx`, 0 `Lean.ofReduceBool`, `-DwarningAsError=true` exit 0).
- **Zero-dependency Python (`src/python/verify_exact_k2m.py`):** Constructively verifies 6,000/6,000 stress instances on $K_{2,4r}$ ($r=1..4$), all 350 4-color and 2,145 5-color palette enumerations (2,425 deduplicated tuples, plus explicit audit of all 72 tight $(1	imes 6, 4	imes 3)$ matrices) on $K_{2,4}$, 145 2- to 4-color palette enumerations on $K_{2,1}$, and the aggregate rigid-demand parity-pinch audit for $k = 3..10$.
