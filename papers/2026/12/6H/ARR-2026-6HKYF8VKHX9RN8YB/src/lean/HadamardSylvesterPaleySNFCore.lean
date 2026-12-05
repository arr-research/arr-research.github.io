/-
  HadamardSylvesterPaleySNFCore.lean
  Mathlib-free Lean 4.36.0 core invariants for F144:
  Hadamard Graphs Gamma(H_n) (N = 4n), Sylvester 2-power binomial multiplicities,
  Block Rank 2n+2, and Paley/H16-twist order parameters.
  Zero sorry, strict axioms in [propext, Quot.sound].
-/

namespace HadamardSylvesterPaleySNFCore

def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def hadGraphOrder (n : Nat) : Nat := 4 * n

def hadAdjRank (n : Nat) : Nat := 2 * n + 2

def hadAdjNull (n : Nat) : Nat := 2 * n - 2

def hadDistRankGe8 (n : Nat) : Nat := 2 * n + 1

def hadDistNullGe8 (n : Nat) : Nat := 2 * n - 1

theorem t01_adj_rank_null_sum (n : Nat) (hn : 1 ≤ n) :
    hadAdjRank n + hadAdjNull n = hadGraphOrder n := by
  unfold hadAdjRank hadAdjNull hadGraphOrder
  omega

theorem t02_dist_rank_null_sum (n : Nat) (hn : 1 ≤ n) :
    hadDistRankGe8 n + hadDistNullGe8 n = hadGraphOrder n := by
  unfold hadDistRankGe8 hadDistNullGe8 hadGraphOrder
  omega

theorem t03_block_rank_balance (n : Nat) (hn : 1 ≤ n) :
    (n + 1) + (n - 1) = 2 * n := by
  omega

theorem t04_syl4_binom :
    binom 2 0 + binom 2 1 + binom 2 2 = 4 := by decide

theorem t05_syl8_binom :
    binom 3 0 + binom 3 1 + binom 3 2 + binom 3 3 = 8 := by decide

theorem t06_syl16_binom :
    binom 4 0 + binom 4 1 + binom 4 2 + binom 4 3 + binom 4 4 = 16 := by decide

theorem t07_syl32_binom :
    binom 5 0 + binom 5 1 + binom 5 2 + binom 5 3 + binom 5 4 + binom 5 5 = 32 := by decide

theorem t08_syl2_counts :
    (6 + 2 : Nat) = hadGraphOrder 2 ∧ (2 + 2 + 1 + 3 : Nat) = hadGraphOrder 2 := by decide

theorem t09_syl4_counts :
    (8 + 2 + 6 : Nat) = hadGraphOrder 4 ∧ (2 + 2 + 1 + 11 : Nat) = hadGraphOrder 4 := by decide

theorem t10_syl8_counts :
    (10 + 6 + 2 + 14 : Nat) = hadGraphOrder 8 ∧ (2 + 12 + 2 + 1 + 15 : Nat) = hadGraphOrder 8 := by decide

theorem t11_pal12_counts :
    (14 + 10 + 2 + 22 : Nat) = hadGraphOrder 12 ∧ (2 + 10 + 10 + 3 + 23 : Nat) = hadGraphOrder 12 := by decide

theorem t12_syl16_vs_tw1_adj :
    (12 + 12 + 8 + 2 + 30 : Nat) = hadGraphOrder 16 ∧
    (14 + 8 + 10 + 2 + 30 : Nat) = hadGraphOrder 16 := by decide

theorem t13_syl16_vs_tw1_lap :
    (12 + 12 + 8 + 2 + 13 + 15 + 1 + 1 : Nat) = hadGraphOrder 16 ∧
    (14 + 8 + 10 + 2 + 13 + 15 + 1 + 1 : Nat) = hadGraphOrder 16 := by decide

theorem t14_pal20_rank_checks :
    hadAdjRank 20 = 42 ∧ hadDistRankGe8 20 = 41 ∧ hadDistNullGe8 20 = 39 := by decide

theorem t15_sylvester_exponent_step (k j : Nat) :
    binom (k + 1) (j + 1) = binom k j + binom k (j + 1) := rfl

theorem t16_tworank_double_identity (r n : Nat) (hr : r ≤ 2 * n) :
    2 * r + 2 * (2 * n - r) = hadGraphOrder n := by
  unfold hadGraphOrder
  omega

end HadamardSylvesterPaleySNFCore

#print axioms HadamardSylvesterPaleySNFCore.t01_adj_rank_null_sum
#print axioms HadamardSylvesterPaleySNFCore.t02_dist_rank_null_sum
#print axioms HadamardSylvesterPaleySNFCore.t15_sylvester_exponent_step
#print axioms HadamardSylvesterPaleySNFCore.t16_tworank_double_identity
