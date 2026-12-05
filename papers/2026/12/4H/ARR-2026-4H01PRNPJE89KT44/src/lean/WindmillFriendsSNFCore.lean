-- Mathlib-free Lean 4.36.0 core arithmetic & rank-balance lemmas for F151:
-- Windmill and Friendship Graphs W(t, m) = K_1 \vee (t K_m).

namespace WindmillFriendsSNFCore

def windOrder (t m : Nat) : Nat := 1 + t * m

theorem t01_w2_counts :
    windOrder 2 2 = 5 ∧ 2 * 2 * 1 = 4 ∧ 2 * 2 * 3 = 12 ∧
    windOrder 2 3 = 7 ∧ 2 * 3 * 2 = 12 ∧ 2 * 3 * 4 = 24 := by decide

theorem t02_w3_counts :
    windOrder 3 3 = 10 ∧ 3 * 3 * 2 = 18 ∧ 3 * 3 * 4 = 36 ∧
    windOrder 3 5 = 16 ∧ 3 * 5 * 4 = 60 ∧ 3 * 5 * 6 = 90 := by decide

theorem t03_w4_counts :
    windOrder 4 4 = 17 ∧ 4 * 4 * 3 = 48 ∧ 4 * 4 * 5 = 80 ∧
    windOrder 4 5 = 21 ∧ 4 * 5 * 4 = 80 ∧ 4 * 5 * 6 = 120 := by decide

theorem t04_w5_counts :
    windOrder 5 3 = 16 ∧ 5 * 3 * 2 = 30 ∧ 5 * 3 * 4 = 60 ∧
    windOrder 5 5 = 26 ∧ 5 * 5 * 4 = 100 ∧ 5 * 5 * 6 = 150 := by decide

theorem t05_q_subtop_identities :
    (2 - 1) * (2 * 2 - 1) = 3 ∧
    (3 - 1) * (2 * 3 - 1) = 10 ∧
    (4 - 1) * (2 * 4 - 1) = 21 ∧
    (5 - 1) * (2 * 5 - 1) = 36 := by decide

theorem t06_a_d_exp_sum (t m : Nat) (ht : t >= 2) (hm : m >= 1) :
    (t * m - t + 2) + (t - 2) + 1 = windOrder t m := by
  have h1 : t * m >= t := by
    calc t * m >= t * 1 := Nat.mul_le_mul_left t hm
      _ = t := Nat.mul_one t
  unfold windOrder
  omega

theorem t07_l_exp_sum (t m : Nat) (hm : m >= 1) :
    t + t * (m - 1) + 1 = windOrder t m := by
  have h1 : t + t * (m - 1) = t * m := by
    have hm1 : 1 + (m - 1) = m := by omega
    calc t + t * (m - 1) = t * 1 + t * (m - 1) := by rw [Nat.mul_one]
      _ = t * (1 + (m - 1)) := (Nat.mul_add t 1 (m - 1)).symm
      _ = t * m := by rw [hm1]
  unfold windOrder
  omega

theorem t08_q_exp_sum (t m : Nat) (ht : t >= 2) (hm : m >= 2) :
    t + (t * (m - 2) + 2) + (t - 2) + 1 = windOrder t m := by
  have h1 : t + t * (m - 2) + t = t * m := by
    have hm2 : 1 + (m - 2) + 1 = m := by omega
    calc t + t * (m - 2) + t
        = t * 1 + t * (m - 2) + t * 1 := by rw [Nat.mul_one]
      _ = t * (1 + (m - 2)) + t * 1 := by rw [← Nat.mul_add]
      _ = t * (1 + (m - 2) + 1) := by rw [← Nat.mul_add]
      _ = t * m := by rw [hm2]
  unfold windOrder
  omega

theorem t09_a_minor_gcd (m : Nat) (hm : m >= 2) :
    (2 * m - 1) - 2 * (m - 1) = 1 := by omega

theorem t10_q_gcd_step (m : Nat) (hm : m >= 2) :
    (2 * m - 1) - (m - 1) = m := by omega

theorem t11_hub_clique_deg (t m : Nat) :
    t * m + t * (m * m) = t * m * (1 + m) := by
  rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc]

theorem t12_friend_det_4_2 : 2 ^ 0 * 3 ^ 3 * 4 * 2 = 216 := by decide
theorem t13_w_sum_det_check (t : Nat) : (t + 1) + (t - 1) = 2 * t ∨ t = 0 := by omega
theorem t14_m_minus_plus (m : Nat) (hm : m >= 2) : (m + 1) - (m - 1) = 2 := by omega
theorem t15_d_gap_identity (t m : Nat) (hm : m >= 1) :
    (t * m) * (m + 1) - (t * m) * (m - 1) = 2 * (t * m) := by
  have h1 : (m + 1) - (m - 1) = 2 := by omega
  calc t * m * (m + 1) - t * m * (m - 1)
      = t * m * ((m + 1) - (m - 1)) := (Nat.mul_sub_left_distrib (t * m) (m + 1) (m - 1)).symm
    _ = t * m * 2 := by rw [h1]
    _ = 2 * (t * m) := Nat.mul_comm (t * m) 2
theorem t16_schur_hub_balance (m : Nat) : 2 * m - (m + 1) + 1 = m ∨ m = 0 := by omega

#print axioms t01_w2_counts
#print axioms t06_a_d_exp_sum
#print axioms t07_l_exp_sum
#print axioms t08_q_exp_sum
#print axioms t15_d_gap_identity

end WindmillFriendsSNFCore
