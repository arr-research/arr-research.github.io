-- Mathlib-free Lean 4.36.0 core arithmetic & Chebyshev-R/U lemmas for F157:
-- Bipyramids 2K_1 v C_n vs. Double-Hub Cycle Cones K_2 v C_n across (A, L, Q, D).

namespace BipyramidDoubleHubConesSNFCore

def chebR : Nat → Nat
  | 0 => 1
  | 1 => 5
  | k + 2 => 4 * chebR (k + 1) - chebR k

def chebU2 : Nat → Nat
  | 0 => 0
  | 1 => 1
  | m + 2 => 4 * chebU2 (m + 1) - chebU2 m

theorem t01_cheb_r_values :
    chebR 2 = 19 ∧ chebR 3 = 71 ∧ chebR 4 = 265 ∧ chebR 5 = 989 ∧ chebR 7 = 13775 := by decide

theorem t02_cheb_u2_values :
    chebU2 2 = 4 ∧ chebU2 3 = 15 ∧ chebU2 4 = 56 ∧ chebU2 5 = 209 ∧
    chebU2 6 = 780 ∧ chebU2 7 = 2911 ∧ chebU2 8 = 10864 ∧ chebU2 9 = 40545 := by decide

theorem t03_bipyr_odd_l_gcd :
    Nat.gcd 5 (chebR 2) = 1 ∧
    Nat.gcd 15 (chebR 7) = 5 ∧
    Nat.gcd 17 (chebR 7) = 1 := by decide

theorem t04_bipyr_even_tau_products :
    2 * 8 * 24 = 6 * 4 * chebU2 2 ^ 2 ∧
    3 * 15 * 180 = 6 * 6 * chebU2 3 ^ 2 ∧
    4 * 112 * 336 = 6 * 8 * chebU2 4 ^ 2 ∧
    9 * 40545 * 486540 = 6 * 18 * chebU2 9 ^ 2 := by decide

theorem t05_double_hub_even_tau_products :
    24 * 24 = 6 * 6 * chebU2 2 ^ 2 ∧
    15 * 720 = 6 * 8 * chebU2 3 ^ 2 ∧
    112 * 1680 = 6 * 10 * chebU2 4 ^ 2 ∧
    5 * 40545 * 973080 = 6 * 20 * chebU2 9 ^ 2 := by decide

theorem t06_odd_l_exp_balance (n : Nat) (hn : n >= 2) :
    (n - 2) + 1 + 1 + 1 + 1 = n + 2 := by omega

theorem t07_double_hub_d_odd_balance (n : Nat) :
    (n + 1) + 1 = n + 2 := by omega

theorem t08_double_hub_d_even_balance (n : Nat) :
    n + 1 + 1 = n + 2 := by omega

theorem t09_bipyr_d_4m_balance (n : Nat) (hn : n >= 2) :
    (n - 2) + 2 + 1 + 1 = n + 2 := by omega

theorem t10_bipyr_d_odd_values :
    4 * (5 - 4) = 4 ∧ 4 * (7 - 4) = 12 ∧ 4 * (9 - 4) = 20 ∧
    4 * (11 - 4) = 28 ∧ 4 * (15 - 4) = 44 ∧ 4 * (17 - 4) = 52 := by decide

theorem t11_bipyr_d_even_values :
    6 * (6 - 4) = 12 ∧ 10 * (10 - 4) = 60 ∧ 14 * (14 - 4) = 140 ∧
    8 * (8 - 4) / 4 = 8 ∧ 12 * (12 - 4) / 4 = 24 ∧ 16 * (16 - 4) / 4 = 48 := by decide

theorem t12_bipyr_adj_4m_balance (n : Nat) (hn : n >= 2) :
    (n - 2) + 1 + 3 = n + 2 := by omega

theorem t13_double_hub_adj_2mod4 (n : Nat) :
    n + 1 + 1 = n + 2 := by omega

theorem t14_double_hub_adj_4m_balance (n : Nat) (hn : n >= 1) :
    (n - 1) + 1 + 2 = n + 2 := by omega

theorem t15_cheb_u_r_product :
    chebU2 7 = 41 * 71 ∧ chebU2 9 = 153 * 265 := by decide

theorem t16_twin_hub_gap_identities (n : Nat) (hn : n >= 4) :
    4 * (n - 4) + 16 = 4 * n := by omega

#print axioms t01_cheb_r_values
#print axioms t04_bipyr_even_tau_products
#print axioms t06_odd_l_exp_balance
#print axioms t09_bipyr_d_4m_balance
#print axioms t16_twin_hub_gap_identities

end BipyramidDoubleHubConesSNFCore
