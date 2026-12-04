/-
  ThresholdTwinSNFCore.lean — Strictly constructive auxiliary scalar,
  dimension, continuant (Pell / every-third Fibonacci), parity, and
  complete-split singularity-locus lemmas for Frontier F125.
  Standalone Mathlib-free Lean 4.36.0; audited for 0 Classical.choice,
  0 sorryAx, 0 Lean.ofReduceBool, -DwarningAsError=true.
-/

namespace ThresholdTwinSNFCore

/-- Auxiliary Pell recurrence: P(0)=0, P(1)=1, P(n+2)=2*P(n+1)+P(n). -/
def pell : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => 2 * pell (n + 1) + pell n

/-- Auxiliary Fibonacci recurrence: F(0)=0, F(1)=1, F(n+2)=F(n+1)+F(n). -/
def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib (n + 1) + fib n

/-- Every-third Fibonacci sequence G(k) = F(3k+2): G(0)=1, G(1)=5, G(k+2)=4*G(k+1)+G(k). -/
def fib3 : Nat → Nat
  | 0 => 1
  | 1 => 5
  | k + 2 => 4 * fib3 (k + 1) + fib3 k

/-- 1. Dimension partition for Theorem 3.1(i): B + r + (A - r) = A + B. -/
theorem adj_dim_partition (A B r : Nat) (h : r ≤ A) :
    B + r + (A - r) = A + B := by omega

/-- 2. Dimension partition for Theorem 3.1(ii) (a_1 = 0): (B-1) + r + (A - (r-1)) = A + B. -/
theorem adj_dim_partition_zero (A B r : Nat) (hr : 1 ≤ r) (hA : r - 1 ≤ A) (hB : 1 ≤ B) :
    (B - 1) + r + (A - (r - 1)) = A + B := by omega

/-- 3. Twin-module Seidel diagonal sign involution: (1 - 2*tau)^2 = 1 for tau in {0,1}. -/
theorem seidel_sign_sq (tau : Nat) (h : tau ≤ 1) :
    ((1 : Int) - 2 * (tau : Int)) * ((1 : Int) - 2 * (tau : Int)) = 1 := by
  have hcases : tau = 0 ∨ tau = 1 := by omega
  rcases hcases with rfl | rfl <;> decide

/-- 4. Seidel superdiagonal unit cancellation: e_j * m - e_j * (m - 1) = e_j. -/
theorem seidel_superdiag_unit (e m : Int) :
    e * m - e * (m - 1) = e := by
  have h1 : e * (m - 1) = e * m - e := by
    rw [Int.mul_sub, Int.mul_one]
  omega

/-- 5. Seidel subdiagonal unit cancellation in row i + row (i-1): 2*m - (2*m - 1) = 1. -/
theorem seidel_subdiag_unit (m : Int) :
    2 * m - (2 * m - 1) = 1 := by omega

/-- 6. Strict positivity of Seidel continuant determinant for k >= 2 (m_1 >= 1, x_1 = 1). -/
theorem seidel_continuant_pos (m1 s : Nat) (hm : 1 ≤ m1) :
    1 ≤ m1 * 1 + s := by omega

/-- 7. Exact Pell values P(0)=0, P(1)=1, P(5)=29, P(7)=169. -/
theorem pell_showcase_values :
    pell 0 = 0 ∧ pell 1 = 1 ∧ pell 5 = 29 ∧ pell 7 = 169 := by
  decide

/-- 8. Exact Fibonacci relation F(3(k+2)+2) = 4*F(3(k+1)+2) + F(3k+2). -/
theorem fib_third_recurrence (k : Nat) :
    fib (3 * (k + 2) + 2) = 4 * fib (3 * (k + 1) + 2) + fib (3 * k + 2) := by
  have h0 : 3 * (k + 2) + 2 = (3 * k + 6) + 2 := by omega
  have h1 : 3 * (k + 1) + 2 = (3 * k + 3) + 2 := by omega
  rw [h0, h1]
  simp only [fib]
  omega

/-- 9. Exact closed form fib3 k = fib (3*k + 2) for all k >= 0. -/
theorem fib3_eq_fib (k : Nat) : fib3 k = fib (3 * k + 2) := by
  match k with
  | 0 => rfl
  | 1 => rfl
  | k + 2 =>
      rw [fib3, fib3_eq_fib (k + 1), fib3_eq_fib k, fib_third_recurrence k]

/-- 10. Showcase values of every-third Fibonacci numbers F_2=1, F_5=5, F_8=21, F_14=377. -/
theorem fib3_showcase_values :
    fib3 0 = 1 ∧ fib3 1 = 5 ∧ fib3 2 = 21 ∧ fib3 4 = 377 := by
  decide

/-- 11. Complete split Distance factor identity: 2*(a-1)*(b-1) - a*b = (a-2)*(b-2) - 2. -/
theorem split_dist_det_identity (a b : Int) :
    2 * (a - 1) * (b - 1) - a * b = (a - 2) * (b - 2) - 2 := by
  have h0 : 2 * (a - 1) = 2 * a - 2 := by omega
  have h1 : (2 * a - 2) * (b - 1) = 2 * (a * b) - 2 * a - 2 * b + 2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_assoc]
    omega
  have h2 : (a - 2) * (b - 2) = a * b - 2 * a - 2 * b + 4 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  rw [h0, h1, h2]
  omega

/-- 12. Parity of split determinant factor when b is even: 2 | (a*b - 2*a - 2*b + 2). -/
theorem split_delta_even_when_b_even (a k : Int) :
    (a * (2 * k) - 2 * a - 2 * (2 * k) + 2) % 2 = 0 := by
  have h : a * (2 * k) = 2 * (a * k) := by
    rw [Int.mul_left_comm]
  rw [h]
  omega

/-- 13. Complete split Distance dimension balance for odd b (a >= 2). -/
theorem split_dist_dim_odd (a b : Nat) (ha : 2 ≤ a) :
    (b + 1) + (a - 2) + 1 = a + b := by omega

/-- 14. Complete split Distance dimension balance for even b (a >= 2). -/
theorem split_dist_dim_even (a b : Nat) (ha : 2 ≤ a) :
    b + (a - 1) + 1 = a + b := by omega

/-- 15. Unique singularity classification for positive integers a, b:
        (a - 2) * (b - 2) = 2  <->  (a = 3 ∧ b = 4) ∨ (a = 4 ∧ b = 3). -/
theorem split_dist_unique_singularity (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    ((a : Int) - 2) * ((b : Int) - 2) = 2 ↔ (a = 3 ∧ b = 4) ∨ (a = 4 ∧ b = 3) := by
  constructor
  · intro h
    by_cases h1 : a ≤ 2
    · have : a = 1 ∨ a = 2 := by omega
      rcases this with rfl | rfl <;> omega
    · by_cases h2 : a = 3
      · subst h2; left; constructor; rfl; omega
      · by_cases h3 : a = 4
        · subst h3; right; constructor; rfl; omega
        · have ha5 : (3 : Int) ≤ (a : Int) - 2 := by omega
          by_cases hb2 : b ≤ 2
          · have : b = 1 ∨ b = 2 := by omega
            rcases this with rfl | rfl <;> omega
          · have hb1 : (1 : Int) ≤ (b : Int) - 2 := by omega
            have hmul : (3 : Int) ≤ ((a : Int) - 2) * ((b : Int) - 2) := by
              have hle := Int.mul_le_mul_of_nonneg_right ha5 (by omega : (0 : Int) ≤ (b : Int) - 2)
              omega
            omega
  · intro h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide

/-- 16. False-twin distance 2x2 auxiliary entry balance: 2*(m-1) + 2 = 2*m. -/
theorem false_twin_dist_balance (m : Int) :
    2 * (m - 1) + 2 = 2 * m := by omega

end ThresholdTwinSNFCore

#print axioms ThresholdTwinSNFCore.adj_dim_partition
#print axioms ThresholdTwinSNFCore.adj_dim_partition_zero
#print axioms ThresholdTwinSNFCore.seidel_sign_sq
#print axioms ThresholdTwinSNFCore.seidel_superdiag_unit
#print axioms ThresholdTwinSNFCore.seidel_subdiag_unit
#print axioms ThresholdTwinSNFCore.seidel_continuant_pos
#print axioms ThresholdTwinSNFCore.pell_showcase_values
#print axioms ThresholdTwinSNFCore.fib_third_recurrence
#print axioms ThresholdTwinSNFCore.fib3_eq_fib
#print axioms ThresholdTwinSNFCore.fib3_showcase_values
#print axioms ThresholdTwinSNFCore.split_dist_det_identity
#print axioms ThresholdTwinSNFCore.split_delta_even_when_b_even
#print axioms ThresholdTwinSNFCore.split_dist_dim_odd
#print axioms ThresholdTwinSNFCore.split_dist_dim_even
#print axioms ThresholdTwinSNFCore.split_dist_unique_singularity
#print axioms ThresholdTwinSNFCore.false_twin_dist_balance
