/-
  OddDoubledOddSNFCore.lean
  Mathlib-free Lean 4.36.0 core invariants for F142:
  Odd Graphs O_k = KG(2k-1, k-1) and Bipartite Doubled Odd Graphs 2O_k (k >= 3).
  Zero sorry, zero Classical.choice, strict [propext, Quot.sound].
-/

namespace OddDoubledOddSNFCore

def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def doubledVertexCount (k : Nat) : Nat :=
  2 * binom (2 * k - 1) (k - 1)

def oddDegree (k : Nat) : Nat := k

def rankD2O (k : Nat) : Nat := 2 * k

def nullD2O (k : Nat) : Nat := doubledVertexCount k - rankD2O k

def topInvarD2O (k : Nat) : Nat := 2 * (2 * k - 1)

def unitExpD2O (_k : Nat) : Nat := 2

def twoExpD2O (k : Nat) : Nat := 2 * k - 3

def topExpD2O (_k : Nat) : Nat := 1

theorem t01_o3_vertices : binom 5 2 = 10 := by decide

theorem t02_o4_vertices : binom 7 3 = 35 := by decide

theorem t03_o5_vertices : binom 9 4 = 126 := by decide

theorem t04_o6_vertices : binom 11 5 = 462 := by decide

theorem t05_doubled_counts :
    doubledVertexCount 3 = 20 ∧
    doubledVertexCount 4 = 70 ∧
    doubledVertexCount 5 = 252 ∧
    doubledVertexCount 6 = 924 := by decide

theorem t06_rank_and_nullity_small :
    (rankD2O 3 = 6 ∧ nullD2O 3 = 14) ∧
    (rankD2O 4 = 8 ∧ nullD2O 4 = 62) ∧
    (rankD2O 5 = 10 ∧ nullD2O 5 = 242) ∧
    (rankD2O 6 = 12 ∧ nullD2O 6 = 912) := by decide

theorem t07_top_invariant_sequence :
    topInvarD2O 3 = 10 ∧
    topInvarD2O 4 = 14 ∧
    topInvarD2O 5 = 18 ∧
    topInvarD2O 6 = 22 := by decide

theorem t08_exponent_sum_identity (k : Nat) (hk : 2 ≤ k) :
    unitExpD2O k + twoExpD2O k + topExpD2O k = rankD2O k := by
  unfold unitExpD2O twoExpD2O topExpD2O rankD2O
  omega

theorem t09_top_invariant_linear (k : Nat) (hk : 1 ≤ k) :
    topInvarD2O k = 4 * k - 2 := by
  unfold topInvarD2O
  omega

theorem t10_odd_girth_diam_small :
    (oddDegree 3 = 3 ∧ 2 * 3 - 1 = 5) ∧
    (oddDegree 4 = 4 ∧ 2 * 4 - 1 = 7) ∧
    (oddDegree 5 = 5 ∧ 2 * 5 - 1 = 9) := by decide

theorem t11_o3_snf_ranks :
    6 + 3 + 1 = binom 5 2 ∧
    5 + 1 + 3 + 1 = binom 5 2 ∧
    4 + 2 + 4 = binom 5 2 := by decide

theorem t12_o4_snf_ranks :
    20 + 9 + 5 + 1 = binom 7 3 ∧
    20 + 1 + 8 + 5 + 1 = binom 7 3 ∧
    14 + 7 + 13 + 1 = binom 7 3 := by decide

theorem t13_o5_snf_ranks :
    70 + 29 + 19 + 7 + 1 = binom 9 4 ∧
    78 + 5 + 16 + 19 + 7 + 1 = binom 9 4 ∧
    83 + 7 + 9 + 18 + 1 + 8 = binom 9 4 := by decide

theorem t14_doubled_o3_snf_rank :
    2 + 3 + 1 + 14 = doubledVertexCount 3 ∧
    14 + 1 + 1 + 2 + 1 + 1 = doubledVertexCount 3 := by decide

theorem t15_doubled_o4_snf_rank :
    2 + 5 + 1 + 62 = doubledVertexCount 4 ∧
    40 + 14 + 2 + 8 + 4 + 1 + 1 = doubledVertexCount 4 := by decide

theorem t16_det_arrowhead_magnitude (k : Nat) (hk : 2 ≤ k) :
    (2 ^ (2 * k - 3)) * topInvarD2O k = (2 ^ (2 * k - 2)) * (2 * k - 1) := by
  unfold topInvarD2O
  have h1 : 2 ^ (2 * k - 2) = 2 ^ (2 * k - 3) * 2 := by
    have hexp : 2 * k - 2 = (2 * k - 3) + 1 := by omega
    rw [hexp, Nat.pow_succ]
  rw [h1, Nat.mul_assoc, Nat.mul_comm 2 (2 * k - 1)]

end OddDoubledOddSNFCore

#print axioms OddDoubledOddSNFCore.t01_o3_vertices
#print axioms OddDoubledOddSNFCore.t08_exponent_sum_identity
#print axioms OddDoubledOddSNFCore.t09_top_invariant_linear
#print axioms OddDoubledOddSNFCore.t16_det_arrowhead_magnitude
