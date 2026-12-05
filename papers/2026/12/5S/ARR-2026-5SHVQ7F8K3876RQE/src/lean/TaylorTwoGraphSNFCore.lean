-- Mathlib-free Lean 4.36.0 core arithmetic & invariant-balance identities for F145:
-- Taylor Graphs and Antipodal Two-Graph Covers SNF.

namespace TaylorTwoGraphSNFCore

theorem t01_conference_order_mod4 (k : Nat) : (4 * k + 1 + 1) % 2 = 0 := by omega

theorem t02_cover_order_even (v : Nat) : 2 * v = v + v := by omega

theorem t03_taylor_degree_sum (v k c1 : Nat) (hk : k = v - 1) (hv : v >= 1) (hc1 : c1 <= k) :
    1 + (k - c1) + c1 = v := by omega

theorem t04_dist_partition_balance (q : Nat) (hq_odd : q % 2 = 1) :
    (q + 3) / 2 + (q - 1) / 2 + 1 + q = 2 * (q + 1) := by omega

theorem t05_conf_q5_snf_d : 6 + 1 + 5 = 12 := by decide

theorem t06_conf_q9_singularity : 4 + 2 + 14 = 20 := by decide

theorem t07_conf_q13_snf_d : 14 + 1 + 13 = 28 := by decide

theorem t08_conf_q17_snf_d : 10 + 8 + 1 + 17 = 36 ∧ (17 - 9) / 4 = 2 ∧ 6 * ((17 - 9) / 4) = 12 := by decide

theorem t09_conf_q25_snf_d : 14 + 12 + 1 + 25 = 52 ∧ (25 - 9) / 4 = 4 ∧ 6 * ((25 - 9) / 4) = 24 := by decide

theorem t10_conf_q29_snf_d : 16 + 14 + 1 + 29 = 60 ∧ (29 - 9) / 4 = 5 ∧ 6 * ((29 - 9) / 4) = 30 := by decide

theorem t11_conf_q37_snf_d : 20 + 18 + 1 + 37 = 76 ∧ (37 - 9) / 4 = 7 ∧ 6 * ((37 - 9) / 4) = 42 := by decide

theorem t12_rook4_eigen3_collapse : 6 + 1 + 25 = 32 ∧ (16 - 1) + 10 = 25 := by decide

theorem t13_t8_eigen3_collapse : 7 + 1 + 48 = 56 ∧ (28 - 1) + 21 = 48 := by decide

theorem t14_q25_c5_vs_n5_rank_sum :
    (9 + 8 + 9 = 26) ∧ (11 + 4 + 11 = 26) ∧ (34 + 8 + 10 = 52) ∧ (36 + 4 + 12 = 52) := by decide

theorem t15_halving_double_identity (s d : Int) (hpar : (3 + 3 * d - s) % 2 = 0) :
    (3 : Int) - 2 * ((3 + 3 * d - s) / 2) = s - 3 * d := by omega

theorem t16_det_factor_tq (q t : Int) (hq : q - 9 = 4 * t) :
    (q - 9) * (q - 9) = 16 * (t * t) := by
  rw [hq]
  calc
    (4 * t) * (4 * t) = 4 * (t * (4 * t)) := Int.mul_assoc 4 t (4 * t)
    _ = 4 * ((4 * t) * t) := by rw [Int.mul_comm t (4 * t)]
    _ = 4 * (4 * (t * t)) := by rw [Int.mul_assoc 4 t t]
    _ = (4 * 4) * (t * t) := (Int.mul_assoc 4 4 (t * t)).symm
    _ = 16 * (t * t) := rfl

#print axioms t01_conference_order_mod4
#print axioms t04_dist_partition_balance
#print axioms t11_conf_q37_snf_d
#print axioms t16_det_factor_tq

end TaylorTwoGraphSNFCore
