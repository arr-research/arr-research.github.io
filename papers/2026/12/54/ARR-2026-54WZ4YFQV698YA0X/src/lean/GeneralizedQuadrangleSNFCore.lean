-- Mathlib-free Lean 4.36.0 core algebraic & multiplicity identities for F152:
-- Generalized Quadrangles GQ(s, t) across (A, L, Q, D).

namespace GeneralizedQuadrangleSNFCore

def gqOrder (s t : Nat) : Nat := (s + 1) * (s * t + 1)
def gqDeg (s t : Nat) : Nat := s * (t + 1)
def gqComplDeg (s t : Nat) : Nat := s * s * t
def gqTopDistDiag (s t : Nat) : Nat := 2 * s * s * t + s * t + s

theorem t01_gq_vertex_counts :
    gqOrder 2 2 = 15 ∧ gqDeg 2 2 = 6 ∧
    gqOrder 2 4 = 27 ∧ gqDeg 2 4 = 10 ∧
    gqOrder 3 3 = 40 ∧ gqDeg 3 3 = 12 ∧
    gqOrder 4 2 = 45 ∧ gqDeg 4 2 = 12 := by decide

theorem t02_gq_large_vertex_counts :
    gqOrder 3 5 = 64 ∧ gqDeg 3 5 = 18 ∧
    gqOrder 4 4 = 85 ∧ gqDeg 4 4 = 20 ∧
    gqOrder 5 3 = 96 ∧ gqDeg 5 3 = 20 ∧
    gqOrder 3 9 = 112 ∧ gqDeg 3 9 = 30 ∧
    gqOrder 5 5 = 156 ∧ gqDeg 5 5 = 30 := by decide

theorem t03_gq_compl_degree_identity (s t : Nat) :
    gqOrder s t = 1 + gqDeg s t + gqComplDeg s t := by
  unfold gqOrder gqDeg gqComplDeg
  have h1 : (s + 1) * (s * t + 1) = s * s * t + s * t + s + 1 := by
    calc (s + 1) * (s * t + 1)
        = (s + 1) * (s * t) + (s + 1) * 1 := Nat.mul_add (s + 1) (s * t) 1
      _ = (s * (s * t) + 1 * (s * t)) + (s + 1) := by rw [Nat.add_mul, Nat.mul_one]
      _ = s * s * t + s * t + s + 1 := by
          rw [Nat.one_mul, ← Nat.mul_assoc]; omega
  have h2 : s * (t + 1) = s * t + s := by
    rw [Nat.mul_add, Nat.mul_one]
  omega

theorem t04_gq_multiplicity_balance (s t : Nat) :
    (s + t) + s * t * (s + 1) * (t + 1) + s * s * (s * t + 1)
      = (s + t) * gqOrder s t := by
  unfold gqOrder
  have ha : s * t * s = s * s * t := by
    rw [Nat.mul_assoc, Nat.mul_comm t s, ← Nat.mul_assoc]
  have hm : s * t * (s + 1) * (t + 1)
      = s * s * t * t + s * s * t + s * t * t + s * t := by
    have p0 : s * t * (s + 1) = s * s * t + s * t := by
      rw [Nat.mul_add, Nat.mul_one, ha]
    rw [p0, Nat.mul_add, Nat.mul_one, Nat.add_mul]
    omega
  have hb : s * s * (s * t) = s * s * t * s := by
    calc s * s * (s * t) = (s * s * s) * t := (Nat.mul_assoc (s * s) s t).symm
      _ = (s * (s * s)) * t := by rw [← Nat.mul_assoc s s s]
      _ = (s * s * t) * s := by
          rw [Nat.mul_comm s (s * s), Nat.mul_assoc (s * s) s t, Nat.mul_comm s t, ← Nat.mul_assoc (s * s) t s]
  have hq : s * s * (s * t + 1) = s * s * t * s + s * s := by
    rw [Nat.mul_add, Nat.mul_one, hb]
  have hr : (s + t) * ((s + 1) * (s * t + 1))
      = s * s * t * s + s * s * t * t + s * s * t + s * t * t + s * s + s * t + s + t := by
    have p1 : (s + 1) * (s * t + 1) = s * s * t + s * t + s + 1 := by
      rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, ← Nat.mul_assoc]; omega
    rw [p1, Nat.add_mul]
    simp only [Nat.mul_add, Nat.mul_one]
    have e1 : s * (s * s * t) = s * s * t * s := Nat.mul_comm s (s * s * t)
    have e2 : s * (s * t) = s * s * t := (Nat.mul_assoc s s t).symm
    have e3 : t * (s * s * t) = s * s * t * t := Nat.mul_comm t (s * s * t)
    have e4 : t * (s * t) = s * t * t := Nat.mul_comm t (s * t)
    have e5 : t * s = s * t := Nat.mul_comm t s
    rw [e1, e2, e3, e4, e5]; omega
  rw [hm, hq, hr]; omega

theorem t05_w3_q43_multiplicity_values :
    (3 + 3) + 3 * 3 * 4 * 4 + 9 * 10 = 6 * 40 ∧
    6 * 24 = 144 ∧ 6 * 15 = 90 := by decide

theorem t06_w5_q45_multiplicity_values :
    (5 + 5) + 5 * 5 * 6 * 6 + 25 * 26 = 10 * 156 ∧
    10 * 90 = 900 ∧ 10 * 65 = 650 := by decide

theorem t07_laplacian_gap_identity (s t : Nat) :
    (s + 1) * (t + 1) - (s * t + 1) = s + t := by
  have h : (s + 1) * (t + 1) = s * t + s + t + 1 := by
    rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]; omega
  omega

theorem t08_signless_gap_identity (s t : Nat) (hs : s >= 1) :
    (s * (t + 2) - 1) - (s - 1) * (t + 1) = s + t := by
  have h1 : s * (t + 2) = s * t + 2 * s := by rw [Nat.mul_add, Nat.mul_comm s 2]
  have h2 : (s - 1) * (t + 1) + (t + 1) = s * (t + 1) := by
    have hs1 : s - 1 + 1 = s := by omega
    calc (s - 1) * (t + 1) + (t + 1)
        = (s - 1) * (t + 1) + 1 * (t + 1) := by rw [Nat.one_mul]
      _ = ((s - 1) + 1) * (t + 1) := (Nat.add_mul (s - 1) 1 (t + 1)).symm
      _ = s * (t + 1) := by rw [hs1]
  have h3 : s * (t + 1) = s * t + s := by rw [Nat.mul_add, Nat.mul_one]
  omega

theorem t09_distance_gap_identity (s t : Nat) (ht : t >= 1) :
    (s + 1) + (t - 1) = s + t := by omega

theorem t10_top_distance_eig_identity (s t : Nat) :
    2 * gqOrder s t - 2 - gqDeg s t = gqTopDistDiag s t := by
  unfold gqOrder gqDeg gqTopDistDiag
  have h1 : (s + 1) * (s * t + 1) = s * s * t + s * t + s + 1 := by
    rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, ← Nat.mul_assoc]; omega
  have h2 : s * (t + 1) = s * t + s := by rw [Nat.mul_add, Nat.mul_one]
  have h3 : 2 * s * s * t = 2 * (s * s * t) := by
    rw [Nat.mul_assoc 2 s s, Nat.mul_assoc 2 (s * s) t]
  rw [h1, h2, h3, Nat.mul_add, Nat.mul_add, Nat.mul_add]; omega

theorem t11_kirchhoff_div_counts :
    5 ^ 9 * 9 ^ 5 = 15 * (5 ^ 8 * 3 ^ 9) ∧
    17 ^ 50 * 25 ^ 34 = 85 * (17 ^ 49 * 5 ^ 67) := by decide

theorem t12_w3_vs_q43_rank2_split :
    16 + 8 + 15 + 1 = 40 ∧
    10 + 14 + 6 + 9 + 1 = 40 ∧
    16 - 10 = 6 := by decide

theorem t13_gq_s2_distance_unit_identity (s : Nat) :
    (2 : Nat) + (s - 1) - (s + 1) = 0 ∨ s = 0 := by omega

theorem t14_q5_minus_2_distance_collapse :
    7 + 14 + 5 + 1 = 27 ∧ 9 * 42 = 378 := by decide

theorem t15_t2_star_o4_dual_pair_orders :
    gqOrder 3 5 = 64 ∧ gqOrder 5 3 = 96 ∧
    gqOrder 2 4 = 27 ∧ gqOrder 4 2 = 45 := by decide

theorem t16_q4_top_factor_checks :
    66 * 4 = 264 ∧ 76 * 5 = 380 ∧ 148 * 15 = 2220 := by decide

#print axioms t01_gq_vertex_counts
#print axioms t02_gq_large_vertex_counts
#print axioms t03_gq_compl_degree_identity
#print axioms t04_gq_multiplicity_balance
#print axioms t05_w3_q43_multiplicity_values
#print axioms t06_w5_q45_multiplicity_values
#print axioms t07_laplacian_gap_identity
#print axioms t08_signless_gap_identity
#print axioms t09_distance_gap_identity
#print axioms t10_top_distance_eig_identity
#print axioms t11_kirchhoff_div_counts
#print axioms t12_w3_vs_q43_rank2_split
#print axioms t13_gq_s2_distance_unit_identity
#print axioms t14_q5_minus_2_distance_collapse
#print axioms t15_t2_star_o4_dual_pair_orders
#print axioms t16_q4_top_factor_checks

end GeneralizedQuadrangleSNFCore
