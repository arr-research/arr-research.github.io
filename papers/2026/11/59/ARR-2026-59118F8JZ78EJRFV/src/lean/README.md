# Standalone Lean 4.36.0 Formalization — Frontier F25 (`ARR-2026-59118F8JZ78EJRFV`)

This directory contains the standalone, Mathlib-free, strictly constructive Lean 4.36.0 formalization for:

> **Unconditional Linear-Edge Perfectly Pebblable Graphs, Razor-Sharp Cone Boundaries, and Infinite Level-Wise Refutation of the Almost Stacked Hypothesis on Paths**
> Lluis Eriksson (`editor@airr.science`)

## Files

- `UnconditionalPebblingCore.lean` (`1,662` lines, `77,879` bytes, SHA-256 `239a2847622e50b5d872d698c63161f0d9e8005aa6e2edca2ba3982ee22527f1`)
- `lean-toolchain` (`leanprover/lean4:v4.36.0`)
- `lakefile.toml` (standalone zero-dependency package configuration)

## Machine-Verified Scope & Axiom Audit

Compiling with `lean -DwarningAsError=true UnconditionalPebblingCore.lean` exits with status `0` and zero warnings.
An exhaustive `#print axioms` audit across all **42 public theorems** in namespace `UnconditionalPebbling` confirms:

- **Zero-axiom theorems:** `3` (`natSum_congr`, `natSum_le_of_le`, `pebReach_trans`)
- **`[propext]` only:** `7` (`natSum_mul_left`, `natSum_zero`, `natSum_single`, `total_of_stackedAt`, `total_singleCfg`, `memNat_eq_true_iff`, `memNat_eq_false_iff`)
- **`[propext, Quot.sound]`:** `32`
- **`Classical.choice`:** `0`
- **`sorryAx`:** `0`
- **`Lean.ofReduceBool`:** `0`

## Main Public Theorems

1. **Universal Clearing Lemmas (Section 2):**
   - `one_edge_clear_of_not_dvd3`: Any single-vertex stack of $m \ge 1$ pebbles with $3 \nmid m$ on any adjacent edge clears to 1 pebble.
   - `triangle_clear_ge_4`: Any single-vertex stack of $m \ge 4$ pebbles on any triangle vertex clears to 1 pebble.
2. **Theorem 1.1 Components (Section 3):**
   - `domino_walk_chain` & `theorem_1_1_cone_single_cluster_clear`: Full cone single-cluster domino clearing for all $c(h) \ge 2$ (including the 3-move triangle bypass at $c(h) = 4$).
   - `theorem_1_1_hub_budget_arith`: Exact hub-collapse arithmetic budget $c'(h) \ge r + 1$.
   - `theorem_1_1_cm2_two_gap_bound`: Abstract cyclic 2-gap Boolean mask inequality $|S| + 2r \le m$ for every $m$.
3. **Constructive Structural Primitives & Dense Split-Graph Benchmark (Section 4, crediting Csernák–Soukup `arXiv:2604.22341` & `arXiv:2610.09650`):**
   - `prop_4_2_indep_potential_step`, `prop_4_2_monotone_invariant_step`, `prop_4_2_monotone_invariant`, `prop_4_2_indep_lower_bound`, `prop_4_2_indep_ceiling`: Constructive Lean formalization of the $3\alpha(G) + 1$ independence obstruction (Csernák–Soukup `arXiv:2604.22341`, Theorem 5.1) over arbitrary `SimpleGraph n`.
   - `pebStep_from_oneTwo` & `lemma_4_1_oneTwo_path_extraction`: Exact $1$-$2$ state simple-path extraction over arbitrary `SimpleGraph n` (extending Csernák–Soukup `arXiv:2610.09650`, Proposition 6.2 to $\operatorname{stack}(G) = n + 1$ and driving our proof of Theorem 1.1(c)).
   - `prop_4_3_split_budget_lt`, `prop_4_3_split_budget_ge`, `prop_4_3_split_perfect_iff`: Exact `Nat` arithmetic hub-collapse budgets and $a \ge 2b$ equivalence for the dense complete split benchmark $S_{a,b}$ (Csernák–Soukup `arXiv:2604.22341`, Theorem 8.3).
4. **Theorem 1.2 — Infinite Level-Wise ASH Refutation on Paths (Section 5):**
   - `theorem_1_2_path_mod3_step`, `theorem_1_2_path_mod3_invariant`, `theorem_1_2_path_phi0_step`, `firstPos_spec`, `firstPos_eq_of_stackedAt`, `theorem_1_2_phi0_firstPos_step`, `theorem_1_2_phi0_firstPos_invariant`, `theorem_1_2_wk_unstackable`: Full-generality proof that $w^{(k)} = (1, 0, \dots, 0, 2, 2^k - 7)$ of size $2^k - 4$ is unstackable on $P_k$ for EVERY $k \ge 4$.
   - `theorem_1_2_binary_decomp`: Exact binary-decomposition identity $\sum_{j=2}^{k-2} 2^j = 2^{k-1} - 4$ for every $k \ge 4$.

## Reproduction

```bash
lean -DwarningAsError=true UnconditionalPebblingCore.lean
```
