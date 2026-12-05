-- Mathlib-free Lean 4.36.0 core arithmetic & Fibonacci/Lucas lemmas for F156:
-- Wheel Graphs W_n = K_1 v C_n and Fan Graphs F_n = K_1 v P_n across (A, L, Q, D).

namespace WheelFanChebyshevSNFCore

def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib (n + 1) + fib n

def luc : Nat → Nat
  | 0 => 2
  | 1 => 1
  | n + 2 => luc (n + 1) + luc n

theorem t01_fib_values :
    fib 4 = 3 ∧ fib 6 = 8 ∧ fib 8 = 21 ∧ fib 10 = 55 ∧ fib 12 = 144 := by decide

theorem t02_luc_values :
    luc 5 = 11 ∧ luc 7 = 29 ∧ luc 9 = 76 ∧ luc 11 = 199 ∧ luc 13 = 521 := by decide

theorem t03_wheel_tree_identities :
    luc 10 - 2 = luc 5 ^ 2 ∧
    luc 12 - 2 = 5 * fib 6 ^ 2 ∧
    luc 14 - 2 = luc 7 ^ 2 ∧
    luc 16 - 2 = 5 * fib 8 ^ 2 := by decide

theorem t04_fan_laplacian_fib2n :
    fib 8 = 21 ∧ fib 10 = 55 ∧ fib 12 = 144 ∧ fib 14 = 377 ∧ fib 16 = 987 := by decide

theorem t05_wheel_q_gcds :
    Nat.gcd (4 * 4) (fib 4) = 1 ∧
    Nat.gcd (4 * 5) (fib 5) = 5 ∧
    Nat.gcd (4 * 6) (fib 6) = 8 ∧
    Nat.gcd (4 * 9) (fib 9) = 2 ∧
    Nat.gcd (4 * 10) (fib 10) = 5 ∧
    Nat.gcd (4 * 12) (fib 12) = 48 := by decide

theorem t06_wheel_q_det_products :
    3 * 48 = 4 * 4 * fib 4 ^ 2 ∧
    5 * 5 * 20 = 4 * 5 * fib 5 ^ 2 ∧
    8 * 8 * 24 = 4 * 6 * fib 6 ^ 2 ∧
    2 * 34 * 612 = 4 * 9 * fib 9 ^ 2 ∧
    48 * 144 * 144 = 4 * 12 * fib 12 ^ 2 := by decide

theorem t07_wheel_lap_exp_balance (n : Nat) (hn : n >= 2) :
    (n - 2) + 1 + 1 + 1 = n + 1 := by omega

theorem t08_fan_lap_exp_balance (n : Nat) (hn : n >= 1) :
    (n - 1) + 1 + 1 = n + 1 := by omega

theorem t09_wheel_q_exp_balance (n : Nat) (hn : n >= 2) :
    (n - 2) + 1 + 1 + 1 = n + 1 := by omega

theorem t10_wheel_dist_even_balance (n : Nat) (hn : n >= 2) :
    (n - 2) + 2 + 1 = n + 1 := by omega

theorem t11_fan_dist_odd_balance (n : Nat) (hn : n >= 1) :
    (n - 1) + 2 = n + 1 := by omega

theorem t12_fan_adj_mod4_3_balance (n : Nat) (hn : n >= 1) :
    (n - 1) + 1 + 1 = n + 1 := by omega

theorem t13_fan_dist_pronic_values :
    (4 / 2) * (4 / 2 + 1) = 6 ∧
    (6 / 2) * (6 / 2 + 1) = 12 ∧
    (8 / 2) * (8 / 2 + 1) = 20 ∧
    (10 / 2) * (10 / 2 + 1) = 30 ∧
    (12 / 2) * (12 / 2 + 1) = 42 := by decide

theorem t14_fan_dist_square_roots :
    (5 + 1) / 2 = 3 ∧ (7 + 1) / 2 = 4 ∧ (9 + 1) / 2 = 5 ∧ (11 + 1) / 2 = 6 := by decide

theorem t15_wheel_adj_4m_balance (n : Nat) (hn : n >= 2) :
    (n - 2) + 1 + 2 = n + 1 := by omega

theorem t16_fib_luc_addition :
    luc 5 = fib 4 + fib 6 ∧
    luc 7 = fib 6 + fib 8 ∧
    luc 9 = fib 8 + fib 10 := by decide

#print axioms t01_fib_values
#print axioms t03_wheel_tree_identities
#print axioms t07_wheel_lap_exp_balance
#print axioms t10_wheel_dist_even_balance
#print axioms t16_fib_luc_addition

end WheelFanChebyshevSNFCore
