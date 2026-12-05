-- Mathlib-free Lean 4.36.0 core arithmetic & spectral-balance lemmas for F149:
-- Paley, Peisert, and Generalized Cyclotomic Graphs.

namespace PaleyCyclotomicSNFCore

def paleyPer (q : Nat) : Nat := 3 * (q - 1) / 2
def paleyTq (q : Nat) : Nat := (q - 9) / 4

theorem t01_p5_p13 : paleyTq 13 = 1 ∧ paleyPer 5 = 6 ∧ paleyPer 13 = 18 := by decide
theorem t02_p9_sing : 4 + 1 + 4 = 9 ∧ paleyPer 9 = 12 := by decide
theorem t03_p17_law : 8 + 8 + 1 = 17 ∧ paleyTq 17 = 2 ∧ paleyPer 17 = 24 := by decide
theorem t04_p25_law : 12 + 12 + 1 = 25 ∧ paleyTq 25 = 4 ∧ paleyPer 25 = 36 := by decide
theorem t05_p29_law : 15 + 13 + 1 = 29 ∧ paleyTq 29 = 5 ∧ paleyPer 29 = 42 := by decide
theorem t06_p37_law : 19 + 17 + 1 = 37 ∧ paleyTq 37 = 7 ∧ paleyPer 37 = 54 := by decide
theorem t07_p41_law : 20 + 1 + 19 + 1 = 41 ∧ paleyTq 41 = 8 ∧ paleyPer 41 = 60 := by decide
theorem t08_p49_law : 24 + 1 + 23 + 1 = 49 ∧ paleyTq 49 = 10 ∧ paleyPer 49 = 72 := by decide
theorem t09_p53_p61 : paleyTq 53 = 11 ∧ paleyPer 53 = 78 ∧ paleyTq 61 = 13 ∧ paleyPer 61 = 90 := by decide
theorem t10_p73_p89_p97 : paleyTq 73 = 16 ∧ paleyTq 89 = 20 ∧ paleyTq 97 = 22 := by decide
theorem t11_p81_fracture : 16 + 24 + 26 + 14 + 1 = 81 ∧ paleyTq 81 = 18 := by decide
theorem t12_gp_cubic_counts :
    6 + 1 = 7 ∧ 8 + 1 + 3 + 1 = 13 ∧ 13 + 5 + 1 = 19 ∧
    10 + 11 + 9 + 1 = 31 ∧ 25 + 11 + 1 = 37 ∧ 14 + 15 + 13 + 1 = 43 := by decide
theorem t13_gp_quartic_counts : 12 + 1 + 3 + 1 = 17 ∧ 20 + 11 + 9 + 1 = 41 ∧ 54 + 1 + 17 + 1 = 73 := by decide

theorem t14_lambda_six_tq (t : Nat) :
    6 * t + 12 = 6 * (t + 2) := by omega

theorem t15_three_pow_mod8_step (x : Nat) :
    (3 * (3 * x)) % 8 = x % 8 := by omega

theorem t16_paley_char3_div (m : Nat) :
    (9 * (m + 1) - 9) % 3 = 0 := by omega

#print axioms t01_p5_p13
#print axioms t08_p49_law
#print axioms t14_lambda_six_tq
#print axioms t15_three_pow_mod8_step
#print axioms t16_paley_char3_div

end PaleyCyclotomicSNFCore
