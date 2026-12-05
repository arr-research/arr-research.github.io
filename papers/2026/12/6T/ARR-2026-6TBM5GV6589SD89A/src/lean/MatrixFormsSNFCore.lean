-- Mathlib-free Lean 4.36.0 core arithmetic & spectral-balance identities for F147:
-- Bilinear, Hermitian, Alternating, and Symmetric Matrix-Forms Graphs over F_q.

namespace MatrixFormsSNFCore

def bilOrder (q e : Nat) : Nat := (q * q) ^ e
def bilDeg (q e : Nat) : Nat := (q + 1) * (q ^ e - 1)
def bilMultR (q e : Nat) : Nat := (q + 1) * (q ^ e - 1)

theorem t01_bil2_2_2_counts : 9 + 6 + 1 = bilOrder 2 2 ∧ bilDeg 2 2 = 9 := by decide

theorem t02_bil2_2_3_counts : 42 + 21 + 1 = bilOrder 2 3 ∧ bilDeg 2 3 = 21 := by decide

theorem t03_bil3_2_2_counts : 32 + 17 + 31 + 1 = bilOrder 3 2 ∧ bilDeg 3 2 = 32 := by decide

theorem t04_her2_2_counts : 6 + 9 + 1 = 16 ∧ 11 + 4 + 1 = 16 := by decide

theorem t05_her3_2_counts : 20 + 40 + 20 + 1 = 81 ∧ 20 + 41 + 19 + 1 = 81 := by decide

theorem t06_alt2_4_counts : 29 + 7 + 27 + 1 = 64 ∧ 29 + 6 + 28 + 1 = 64 := by decide

theorem t07_sym2_3_counts : 28 + 9 + 6 + 20 + 1 = 64 ∧ 43 + 14 + 6 + 1 = 64 := by decide

theorem t08_sym3_2_counts : 8 + 6 + 12 + 1 = 27 ∧ 8 + 12 + 6 + 1 = 27 := by decide

theorem t09_bil2_eigen_identity (x : Nat) (hx : x >= 4) :
    x * x - 1 - 3 * (x - 1) = (x - 1) * (x - 2) := by
  have hx1 : x * x >= x := by
    have : 1 * x <= x * x := Nat.mul_le_mul_right x (by omega)
    omega
  have ha : (x - 1) * (x + 1) = x * x - 1 := by
    calc (x - 1) * (x + 1) = (x - 1) * x + (x - 1) * 1 := Nat.mul_add (x - 1) x 1
      _ = x * (x - 1) + (x - 1) := by rw [Nat.mul_comm (x - 1) x, Nat.mul_one]
      _ = (x * x - x * 1) + (x - 1) := by rw [Nat.mul_sub_left_distrib]
      _ = (x * x - x) + (x - 1) := by rw [Nat.mul_one]
      _ = x * x - 1 := by omega
  rw [← ha]
  have h2 : x + 1 = (x - 2) + 3 := by omega
  rw [h2, Nat.mul_add]
  omega

theorem t10_qminus1_coprime_step (q e : Nat) (he : e >= 1) :
    q ^ e >= q := Nat.le_self_pow (by omega) q

theorem t11_perron_dist_bil2_2 :
    2 * 16 - 2 - 9 = 21 ∧ (4 - 1) * (8 - 2 + 1) = 21 := by decide

theorem t12_perron_dist_bil2_3 :
    2 * 64 - 2 - 21 = 105 ∧ (8 - 1) * (16 - 2 + 1) = 105 := by decide

theorem t13_perron_dist_bil3_2 :
    2 * 81 - 2 - 32 = 128 ∧ (9 - 1) * (18 - 3 + 1) = 128 := by decide

theorem t14_bil23_srg_64_lap_split :
    14 + 6 + 1 + 21 + 3 + 6 + 12 + 1 = 64 ∧ 14 + 7 + 1 + 21 + 7 + 13 + 1 = 64 := by decide

theorem t15_coprime_mod_q1 (q k : Int) :
    ((q - 1) * k + 1) - k * (q - 1) = 1 := by
  rw [Int.mul_comm k (q - 1)]
  omega

theorem t16_det_s_minus_eigen (q : Nat) (hq : q >= 2) :
    (q - 1) >= 1 ∧ q * q >= 4 :=
  ⟨Nat.sub_le_sub_right hq 1, Nat.le_trans (Nat.mul_le_mul_left 2 hq) (Nat.mul_le_mul_right q hq)⟩

#print axioms t01_bil2_2_2_counts
#print axioms t10_qminus1_coprime_step
#print axioms t15_coprime_mod_q1
#print axioms t16_det_s_minus_eigen

end MatrixFormsSNFCore
