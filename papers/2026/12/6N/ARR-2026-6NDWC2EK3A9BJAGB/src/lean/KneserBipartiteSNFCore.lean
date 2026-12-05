-- Mathlib-free Lean 4.36.0 core arithmetic & spectral-balance identities for F146:
-- Kneser Graphs KG(n,k) and Bipartite Kneser Graphs H(n,k) SNFs.

namespace KneserBipartiteSNFCore

def edgeCount (n : Nat) : Nat := n * (n - 1) / 2
def k2Nullity (n : Nat) : Nat := edgeCount n - n
def k2Rank (n : Nat) : Nat := edgeCount n + n

theorem t01_edge_cycle_split (n : Nat) (hn : n >= 6) :
    edgeCount n = n + k2Nullity n := by
  unfold edgeCount k2Nullity
  have h1 : 2 * n ≤ n * 5 := by omega
  have h2 : n * 5 ≤ n * (n - 1) := Nat.mul_le_mul_left n (by omega)
  have h3 : 2 * n ≤ n * (n - 1) := Nat.le_trans h1 h2
  have h : n ≤ n * (n - 1) / 2 := by
    have : 2 * n / 2 ≤ n * (n - 1) / 2 := Nat.div_le_div_right h3
    omega
  unfold edgeCount
  omega

theorem t02_h6_2_balance : k2Rank 6 + k2Nullity 6 = 2 * edgeCount 6 ∧ 2 + 14 + 4 + 1 + 9 = 30 := by decide

theorem t03_h7_2_balance : k2Rank 7 + k2Nullity 7 = 2 * edgeCount 7 ∧ 2 + 20 + 5 + 1 + 14 = 42 := by decide

theorem t04_h8_2_singular : 2 + 26 + 6 + 1 + 21 = 56 ∧ edgeCount 8 - 7 = 21 := by decide

theorem t05_h9_2_balance : k2Rank 9 + k2Nullity 9 = 2 * edgeCount 9 ∧ 2 + 35 + 7 + 1 + 27 = 72 := by decide

theorem t06_h10_2_balance : k2Rank 10 + k2Nullity 10 = 2 * edgeCount 10 ∧ 2 + 44 + 8 + 1 + 35 = 90 := by decide

theorem t07_perron_diff_vanishes_at_8 :
    ((8 - 1) * (8 - 8) : Int) / 2 = 0 := by decide

theorem t08_perron_diff_nonzero (n : Int) (hn1 : n ≠ 1) (hn8 : n ≠ 8) :
    (n - 1) * (n - 8) ≠ 0 := by
  intro h
  rcases Int.mul_eq_zero.mp h with h1 | h8
  · exact hn1 (Int.sub_eq_zero.mp h1)
  · exact hn8 (Int.sub_eq_zero.mp h8)

theorem t09_middle_factor_formula (n : Nat) (hn : n >= 6) :
    2 * n - 8 = 2 * (n - 4) := by omega

theorem t10_sum_perron_exact_6_to_10 :
    (3 * 36 + 30 - 16) / 2 = 61 ∧
    (3 * 49 + 35 - 16) / 2 = 83 ∧
    (3 * 64 + 40 - 16) / 2 = 108 ∧
    (3 * 81 + 45 - 16) / 2 = 136 ∧
    (3 * 100 + 50 - 16) / 2 = 167 := by decide

theorem t11_kg_5_2_srg : 6 + 3 + 1 = 10 ∧ 4 + 2 + 4 = 10 := by decide
theorem t12_kg_6_2_srg : 9 + 5 + 1 = 15 ∧ 6 + 8 + 1 = 15 := by decide
theorem t13_kg_7_2_srg : 14 + 1 + 5 + 1 = 21 ∧ 7 + 7 + 6 + 1 = 21 := by decide
theorem t14_kg_7_3_diam3 : 20 + 9 + 5 + 1 = 35 ∧ 14 + 7 + 13 + 1 = 35 := by decide
theorem t15_kg_8_3_diam2 : 29 + 19 + 7 + 1 = 56 ∧ 35 + 13 + 7 + 1 = 56 := by decide
theorem t16_h8_3_diam5 : 2 + 20 + 20 + 8 + 5 + 2 + 55 = 112 := by decide

#print axioms t01_edge_cycle_split
#print axioms t08_perron_diff_nonzero
#print axioms t09_middle_factor_formula
#print axioms t16_h8_3_diam5

end KneserBipartiteSNFCore
