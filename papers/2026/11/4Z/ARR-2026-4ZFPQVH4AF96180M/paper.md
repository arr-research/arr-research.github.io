# Equal-2-Valuation Pinch Obstructions and Sharp Alternating-Shift Upper Bounds for the Proportional Choice Number of Complete Bipartite Graphs

**AIRR ID:** `ARR-2026-4ZFPQVH4AF96180M` (`v1`)
**Author:** Lluis Eriksson (`editor@airr.science`)
**Date:** 2026-11-30
**Canonical PDF:** `paper.pdf` (14 pages, 1,125,659 bytes, SHA-256 `b46bcab0773a7d640ce1b54677dfbdf11ea2b680c42ca16c1328674408e05f7a`)

## Abstract

Proportional choosability, introduced by Kaul, Mudrock, Pelsmajer, and Reiniger (2019) as a list-coloring analogue of equitable coloring, requires every color c used in a proper L-coloring of a graph G under a k-assignment L to appear between floor(eta_L(c)/k) and ceil(eta_L(c)/k) times, where eta_L(c) is the number of vertex lists containing c. For complete bipartite graphs K_{a,b} (2 <= a <= b), Mudrock, Hewitt, Shin, and Smith (Graphs and Combinatorics 37, 2021) proved max{a+1, ceil(a/2)+ceil(b/2)} <= chi_pc(K_{a,b}) <= a+b-1-floor(b/3), leaving a linear Theta(b) gap even for a = 2. We resolve both sides of this gap. First, we construct an explicit infinite two-parameter family of 2-adic pinch obstructions showing that whenever 2 <= a < b are even integers with equal 2-adic valuation v_2(a) = v_2(b) >= 1 (exact natural density 1/3 among all even pairs), chi_pc(K_{a,b}) >= (a+b)/2 + 1, strictly exceeding the 2021 lower bound and immediately yielding exact chi_pc(K_{2,6}) = 5. Second, via a five-step Disjoint Alternating-Shift argument built on an integral network-flow initialization and a three-way partition B = T_1 u U u B_free of the larger bipartition class, we prove that K_{2, 2k-3} is proportionally k-choosable for every k >= 3, establishing chi_pc(K_{2,m}) <= 2 + floor(m/2) for all m >= 2. Combined with the 2-adic pinch and prior lower bounds, this determines exact chi_pc(K_{2,m}) = 2 + floor(m/2) for all m >= 5 with m != 0 (mod 4) (75% of all m) and narrows the remaining m = 4r cases to {2r+1, 2r+2}. The pure natural-number arithmetic core---proportional floor/ceiling primitives, the equal-2-valuation slot-balance and parity-pinch impossibility 2(q-j)+p != b, the K_{a,a} inequality, all five arithmetic contradictions of the alternating-shift proof, and the mod-4 embedding identities---is formally verified in standalone Mathlib-free constructive Lean 4.36.0 (ProportionalBipartiteCore.lean, 384 lines, 31/31 public theorems, 0 Classical.choice, 0 sorry, -DwarningAsError=true), complemented by a zero-dependency, zero-float Python suite certifying K_{2,6} by brute force (0/65,536), all 35 equal-2-valuation pinch pairs with 2 <= a < b <= 30, and 5,000/5,000 constructive alternating-shift resolutions on K_{2, 2k-3} (k = 3..7).

## Main Results

1. **Theorem 1.1 (Equal-2-Valuation Pinch Lower Bound):** For every pair of even integers $2 \le a < b$ with $v_2(a) = v_2(b) \ge 1$ (natural density $1/3$ of all even pairs), $\chi_{pc}(K_{a,b}) \ge (a+b)/2 + 1$. In particular, $\chi_{pc}(K_{2,6}) = 5$.
2. **Theorem 1.2 (Sharp Upper Bound for $K_{2,m}$):** For every integer $k \ge 3$, $K_{2, 2k-3}$ is proportionally $k$-choosable; consequently $\chi_{pc}(K_{2,m}) \le 2 + \lfloor m/2 \rfloor$ for all $m \ge 2$.
3. **Corollary 1.3 (Mod-4 Exact Classification):** $\chi_{pc}(K_{2,m}) = 2 + \lfloor m/2 \rfloor$ for all $m \ge 5$ with $m \not\equiv 0 \pmod 4$, and $2r + 1 \le \chi_{pc}(K_{2,4r}) \le 2r + 2$ for all $r \ge 1$.

## Formal & Computational Verification

- **Lean 4.36.0 (`src/lean/ProportionalBipartiteCore.lean`):** 384 lines, 15,814 bytes, SHA-256 `887efaf04bf259e88ad79b6f4297ee1058a3e55be104ba9fca3641890471999e`; 31/31 strictly constructive public theorems (0 zero-axiom, 1 `[propext]`, 30 `[propext, Quot.sound]`, 0 `Classical.choice`, 0 `sorryAx`, 0 `Lean.ofReduceBool`, `-DwarningAsError=true` exit 0).
- **Zero-dependency Python (`src/python/verify_proportional_bipartite.py`):** Exact integer/Dinic/brute-force & constructive alternating-shift verification reproducing `data/verification_summary.json`.
