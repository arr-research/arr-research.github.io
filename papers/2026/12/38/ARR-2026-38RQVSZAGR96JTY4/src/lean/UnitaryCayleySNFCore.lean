-- Mathlib-free Lean 4.36.0 core arithmetic & spectral-balance lemmas for F150:
-- Unitary Cayley Graphs X_n = Cay(Z_n, Z_n^\times).

namespace UnitaryCayleySNFCore

theorem t01_pk_counts_3_2 : 2 + 6 + 1 = 9 ∧ (3 + 1) * 3 - 2 = 10 := by decide
theorem t02_pk_counts_3_3 : 2 + 23 + 1 + 1 = 27 ∧ 2 * (9 - 2) = 14 ∧ 7 * (4 * 9 - 2) = 238 := by decide
theorem t03_pk_counts_5_2 : 4 + 17 + 3 + 1 = 25 ∧ 2 * (5 - 2) = 6 ∧ 3 * (6 * 5 - 2) = 84 := by decide
theorem t04_pk_counts_7_2 : 6 + 37 + 5 + 1 = 49 ∧ 2 * (7 - 2) = 10 ∧ 5 * (8 * 7 - 2) = 270 := by decide
theorem t05_2k_counts :
    2 + 1 + 1 = 4 ∧
    2 + 4 + 1 + 1 = 8 ∧ 2 * 10 = 20 ∧
    2 + 12 + 1 + 1 = 16 ∧ 6 * 22 = 132 ∧
    2 + 28 + 1 + 1 = 32 ∧ 14 * 46 = 644 := by decide

theorem t06_2p_crown_counts :
    2 + 3 + 1 + 4 = 10 ∧ 6 * (5 - 4) = 6 ∧
    2 + 4 + 2 + 6 = 14 ∧ 2 * (7 - 4) = 6 ∧
    2 + 9 + 1 + 10 = 22 ∧ 6 * (11 - 4) = 42 ∧
    2 + 10 + 1 + 1 + 12 = 26 ∧ 2 * (13 - 4) = 18 := by decide

theorem t07_3q_collapse_counts :
    7 + 1 + 2 + 1 + 4 = 15 ∧
    9 + 3 + 3 + 6 = 21 ∧
    13 + 7 + 1 + 2 + 10 = 33 ∧
    15 + 9 + 1 + 1 + 1 + 12 = 39 := by decide

theorem t08_5_7_full_rank : 11 + 13 + 6 + 4 + 1 = 35 ∧ 15 + 25 + 10 + 1 + 3 + 1 = 55 := by decide

theorem t09_pq_sum_check (p q : Nat) (hp : p >= 3) (hq : q >= 5) :
    (p - 1) * (q - 1) + (p - 1) + (q - 1) + 1 = p * q := by
  have h1 : (p - 1) * (q - 1) + (p - 1) = (p - 1) * q := by
    have hq1 : q - 1 + 1 = q := by omega
    calc (p - 1) * (q - 1) + (p - 1) = (p - 1) * (q - 1) + (p - 1) * 1 := by rw [Nat.mul_one]
      _ = (p - 1) * ((q - 1) + 1) := (Nat.mul_add (p - 1) (q - 1) 1).symm
      _ = (p - 1) * q := by rw [hq1]
  have hp1 : p - 1 + 1 = p := by omega
  calc (p - 1) * (q - 1) + (p - 1) + (q - 1) + 1
      = (p - 1) * q + q := by omega
    _ = (p - 1) * q + 1 * q := by rw [Nat.one_mul]
    _ = ((p - 1) + 1) * q := (Nat.add_mul (p - 1) 1 q).symm
    _ = p * q := by rw [hp1]

theorem t10_3q_rank_split (q : Nat) (hq : q >= 5) :
    (q + 2) + (q - 4) + 3 + (q - 1) = 3 * q := by omega

theorem t11_2p_rank_split (p : Nat) (hp : p >= 5) :
    2 + (p - 3) + 2 + (p - 1) = 2 * p := by omega

theorem t12_pk_exp_sum (n p : Nat) (hn : n >= 2 * p) (hp : p >= 3) :
    (p - 1) + (n - 2 * p + 2) + (p - 2) + 1 = n := by omega

theorem t13_two_pow_exp_sum (n : Nat) (hn : n >= 8) :
    2 + (n - 4) + 2 = n := by omega

theorem t14_eig_pq_three_vanish (p : Nat) :
    p = 3 → p - 3 = 0 := by omega

theorem t15_eig_pq_top_identity (a b : Nat) :
    a * b + 2 * (a + b) + 3 = (a + 1) * (b + 1) + (a + 1) + (b + 1) := by
  have h1 : (a + 1) * (b + 1) = a * b + a + b + 1 := by
    calc (a + 1) * (b + 1) = (a + 1) * b + (a + 1) * 1 := Nat.mul_add (a + 1) b 1
      _ = (a * b + 1 * b) + (a + 1) := by rw [Nat.add_mul, Nat.mul_one]
      _ = a * b + a + b + 1 := by omega
  omega

theorem t16_det_2pow_val (q : Nat) (hq : q >= 4) :
    2 * (q - 1) + 2 = 2 * q := by omega

#print axioms t01_pk_counts_3_2
#print axioms t06_2p_crown_counts
#print axioms t09_pq_sum_check
#print axioms t12_pk_exp_sum
#print axioms t15_eig_pq_top_identity

end UnitaryCayleySNFCore
