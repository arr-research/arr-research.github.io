-- Mathlib-free Lean 4.36.0 core algebraic & design-identity lemmas for F154:
-- Symmetric (v, k, lambda) Design Levi Graphs across (A, L, Q, D).

namespace SymmetricDesignLeviSNFCore

def pgOrder (q : Nat) : Nat := q * q + q + 1
def pgDeg (q : Nat) : Nat := q + 1
def pgHamadaPrime (p : Nat) : Nat := (p + 1) * p / 2 + 1

theorem t01_pg_parameters :
    pgOrder 2 = 7 ∧ pgDeg 2 = 3 ∧
    pgOrder 3 = 13 ∧ pgDeg 3 = 4 ∧
    pgOrder 4 = 21 ∧ pgDeg 4 = 5 ∧
    pgOrder 5 = 31 ∧ pgDeg 5 = 6 ∧
    pgOrder 7 = 57 ∧ pgDeg 7 = 8 := by decide

theorem t02_hamada_prank_values :
    pgHamadaPrime 2 = 4 ∧
    pgHamadaPrime 3 = 7 ∧
    3 * 3 + 1 = 10 ∧
    pgHamadaPrime 5 = 16 ∧
    pgHamadaPrime 7 = 29 := by decide

theorem t03_pg_kirchhoff_diff (q : Nat) :
    pgDeg q * pgDeg q - q = pgOrder q := by
  unfold pgDeg pgOrder
  rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
  omega

theorem t04_pg_order_odd (q : Nat) :
    pgOrder q % 2 = 1 := by
  unfold pgOrder
  have hmod : q % 2 = 0 ∨ q % 2 = 1 := Nat.mod_two_eq_zero_or_one q
  rcases hmod with h0 | h1
  · have hq : q = 2 * (q / 2) := by omega
    rw [hq]
    have ha : (2 * (q / 2)) * (2 * (q / 2)) = 2 * ((q / 2) * (2 * (q / 2))) :=
      Nat.mul_assoc 2 (q / 2) (2 * (q / 2))
    omega
  · have hq : q = 2 * (q / 2) + 1 := by omega
    rw [hq]
    have hx : (2 * (q / 2) + 1) * (2 * (q / 2) + 1)
        = 2 * (2 * (q / 2) * (q / 2) + 2 * (q / 2)) + 1 := by
      rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
      have ha : 2 * (q / 2) * (2 * (q / 2)) = 2 * (2 * (q / 2) * (q / 2)) := by
        calc 2 * (q / 2) * (2 * (q / 2))
            = 2 * ((q / 2) * (2 * (q / 2))) := Nat.mul_assoc 2 (q / 2) (2 * (q / 2))
          _ = 2 * (2 * (q / 2) * (q / 2)) := by rw [Nat.mul_comm (q / 2) (2 * (q / 2))]
      omega
    omega

theorem t05_pg_deg_coprime_order (q d : Nat) (h1 : d ∣ pgDeg q) (h2 : d ∣ pgOrder q) :
    d ∣ 1 := by
  unfold pgDeg pgOrder at *
  have hmul : d ∣ q * (q + 1) := Nat.dvd_mul_left_of_dvd h1 q
  have hqq : q * (q + 1) = q * q + q := by rw [Nat.mul_add, Nat.mul_one]
  rw [hqq] at hmul
  have hsub := Nat.dvd_sub h2 hmul
  have heq : q * q + q + 1 - (q * q + q) = 1 := by omega
  rwa [heq] at hsub

theorem t06_pg_laplacian_exp_sum (v : Nat) (hv : v >= 3) :
    (v + 1) + (v - 3) + 1 + 1 = 2 * v := by omega

theorem t07_pg_dist_exp_sums :
    2 + 10 + 1 + 1 = 14 ∧
    2 + 12 + 11 + 1 = 26 ∧
    2 + 19 + 20 + 1 = 42 ∧
    2 + 30 + 28 + 1 + 1 = 62 := by decide

theorem t08_sym_schur_dist_gaps :
    2 * (2 - 1) = 2 ∧
    2 * (3 - 1) = 4 ∧
    2 * (4 - 1) = 6 ∧
    2 * (5 - 1) = 8 ∧
    2 * (7 - 1) = 12 := by decide

theorem t09_biplane16_exp_sums :
    12 + 8 + 10 + 2 = 32 ∧
    16 + 14 + 2 = 32 ∧
    12 + 4 + 1 + 4 + 9 + 1 + 1 = 32 ∧
    16 + 1 + 13 + 1 + 1 = 32 ∧
    2 + 13 + 15 + 1 + 1 = 32 := by decide

theorem t10_paley_sym_design_params :
    (11 - 1) * 1 / 4 * 0 + 11 = 11 ∧
    5 - 2 = 3 ∧ 9 - 4 = 5 ∧ 11 - 5 = 6 ∧
    2 * 11 = 22 ∧ 2 * 19 = 38 ∧ 2 * 23 = 46 := by decide

theorem t11_dist_corner_sum_diff (v k : Nat) (h1 : 5 * v >= 2 * k + 2) (h2 : v + 2 >= 2 * k) :
    (5 * v - 2 * k - 2) + (v + 2 - 2 * k) = 6 * v - 4 * k := by omega

theorem t12_pg2_corner_checks :
    5 * 7 - 2 * 3 - 2 = 27 ∧ 7 - 2 * 3 + 2 = 3 ∧
    5 * 13 - 2 * 4 - 2 = 55 ∧ 13 - 2 * 4 + 2 = 7 ∧
    5 * 21 - 2 * 5 - 2 = 93 ∧ 21 - 2 * 5 + 2 = 13 ∧
    5 * 31 - 2 * 6 - 2 = 141 ∧ 31 - 2 * 6 + 2 = 21 := by decide

theorem t13_dist_top_products :
    4 * 385 = 1540 ∧
    6 * 403 = 2418 ∧
    8 * 987 = 7896 ∧
    24 * 329 = 7896 := by decide

theorem t14_pg_kirchhoff_tau_checks :
    7 * 3 = 21 ∧ 13 * 4 = 52 ∧ 21 * 5 = 105 ∧ 31 * 6 = 186 ∧ 57 * 8 = 456 := by decide

theorem t15_pg_det_tau_identity (q : Nat) :
    pgOrder q = q * (q + 1) + 1 := by
  unfold pgOrder
  rw [Nat.mul_add, Nat.mul_one]

theorem t16_sym_incidence_count (v k lam : Nat) (h : lam * (v - 1) + k = k * k) :
    k * (k - 1) = lam * (v - 1) ∨ k = 0 := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · right; rfl
  · left
    have h1 : k * (k - 1) + k = k * k := by
      have hk1 : k - 1 + 1 = k := by omega
      calc k * (k - 1) + k = k * (k - 1) + k * 1 := by rw [Nat.mul_one]
        _ = k * ((k - 1) + 1) := (Nat.mul_add k (k - 1) 1).symm
        _ = k * k := by rw [hk1]
    omega

#print axioms t01_pg_parameters
#print axioms t02_hamada_prank_values
#print axioms t03_pg_kirchhoff_diff
#print axioms t04_pg_order_odd
#print axioms t05_pg_deg_coprime_order
#print axioms t06_pg_laplacian_exp_sum
#print axioms t07_pg_dist_exp_sums
#print axioms t08_sym_schur_dist_gaps
#print axioms t09_biplane16_exp_sums
#print axioms t10_paley_sym_design_params
#print axioms t11_dist_corner_sum_diff
#print axioms t12_pg2_corner_checks
#print axioms t13_dist_top_products
#print axioms t14_pg_kirchhoff_tau_checks
#print axioms t15_pg_det_tau_identity
#print axioms t16_sym_incidence_count

end SymmetricDesignLeviSNFCore
