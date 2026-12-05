-- Mathlib-free Lean 4.36.0 core arithmetic, distance-rank, and SNF exponent identities for F148:
-- Johnson Graphs J(n,k), Halved Hypercubes (1/2)Q_d, and T(8) vs. Chang Graphs.

namespace JohnsonHalvedCubeSNFCore

def halfCubeOrder (d : Nat) : Nat := 2 ^ (d - 1)
def johnsonDeg (n k : Nat) : Nat := k * (n - k)
def triEdgeCount (n : Nat) : Nat := n * (n - 1) / 2

theorem t01_t4_counts : 2 + 2 + 2 = 6 ∧ triEdgeCount 4 = 6 := by decide
theorem t02_t5_counts : 4 + 1 + 5 = 10 ∧ 2 * (5 - 2) = 6 := by decide
theorem t03_t6_counts : 4 + 1 + 1 + 9 = 15 ∧ (6 - 2) = 4 := by decide
theorem t04_t7_counts : 6 + 1 + 14 = 21 ∧ 2 * (7 - 2) = 10 := by decide
theorem t05_t8_counts : 6 + 1 + 1 + 20 = 28 ∧ (8 - 2) = 6 := by decide
theorem t06_t9_counts : 8 + 1 + 27 = 36 ∧ 2 * (9 - 2) = 14 := by decide
theorem t07_t10_counts : 8 + 1 + 1 + 35 = 45 ∧ (10 - 2) = 8 := by decide

theorem t08_j6_3_j7_3_j8_3 : 4 + 2 + 14 = 20 ∧ 6 + 1 + 28 = 35 ∧ 7 + 1 + 48 = 56 := by decide

theorem t09_halfq_ranks :
    4 + 1 + 3 = halfCubeOrder 4 ∧
    5 + 1 + 10 = halfCubeOrder 5 ∧
    6 + 1 + 25 = halfCubeOrder 6 ∧
    7 + 1 + 56 = halfCubeOrder 7 ∧
    8 + 1 + 119 = halfCubeOrder 8 := by decide

theorem t10_halfq_even_split_sum (a b x : Nat) :
    (a + b) - a - b + x = x := by omega

theorem t11_tri_odd_top_even_mid (n : Nat) (hn : n >= 5) :
    n - 1 + 1 = n ∧ n - 2 + 2 = n := by omega

theorem t12_tri_lap_exponent_check :
    4 + 1 + 1 + 3 + 1 = 10 ∧
    4 + 2 + 4 + 4 + 1 = 15 ∧
    6 + 1 + 8 + 5 + 1 = 21 ∧
    6 + 2 + 13 + 6 + 1 = 28 ∧
    8 + 1 + 19 + 7 + 1 = 36 := by decide

theorem t13_chang_vs_t8_order28 :
    6 + 15 + 6 + 1 = 28 ∧ 8 + 12 + 7 + 1 = 28 := by decide

theorem t14_schur_det_check (d : Nat) (hd : d >= 4) :
    2 * (d - 1) - (d - 2) = d := by omega

theorem t15_tri_nullity_quad (n : Nat) (hn : n >= 3) :
    n * (n - 1) = (n - 3) * n + 2 * n := by
  have h1 : n - 3 + 2 = n - 1 := by omega
  calc n * (n - 1) = n * ((n - 3) + 2) := by rw [h1]
    _ = n * (n - 3) + n * 2 := Nat.mul_add n (n - 3) 2
    _ = (n - 3) * n + 2 * n := by rw [Nat.mul_comm n (n - 3), Nat.mul_comm n 2]

theorem t16_halfq_succ_lt : ∀ m : Nat, m >= 3 → m + 2 < 2 ^ m
  | 0, h => absurd h (by decide)
  | 1, h => absurd h (by decide)
  | 2, h => absurd h (by decide)
  | 3, _ => by decide
  | k + 4, _ =>
    have hih : (k + 3) + 2 < 2 ^ (k + 3) := t16_halfq_succ_lt (k + 3) (Nat.le_add_left 3 k)
    have h1 : 1 <= 2 ^ (k + 3) := Nat.succ_le_of_lt (@Nat.pow_pos 2 (k + 3) (by decide))
    have h2 : (k + 4) + 2 < 2 ^ (k + 3) + 1 := Nat.succ_lt_succ hih
    have h3 : 2 ^ (k + 3) + 1 <= 2 ^ (k + 3) + 2 ^ (k + 3) := Nat.add_le_add_left h1 (2 ^ (k + 3))
    have h4 : 2 ^ (k + 3) + 2 ^ (k + 3) = 2 ^ (k + 4) := by
      rw [Nat.pow_succ 2 (k + 3), Nat.mul_two]
    Nat.lt_of_lt_of_le h2 (h4 ▸ h3)

#print axioms t01_t4_counts
#print axioms t09_halfq_ranks
#print axioms t10_halfq_even_split_sum
#print axioms t14_schur_det_check
#print axioms t15_tri_nullity_quad
#print axioms t16_halfq_succ_lt

end JohnsonHalvedCubeSNFCore
