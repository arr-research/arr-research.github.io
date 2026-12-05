/-
  ARR-2026-5F2W1TC6ZK93CSAG v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Gerzon Parity & Monotonicity, Universal Odd-q Compression Equivalence,
  Cleared-Denominator Relative Bound & McLaughlin d=23 Saturation,
  and Symmetric Conference-Matrix Relative Wall Identity.
-/

namespace EquiangularLinesCore

/-! ## Section 1: Universal Gerzon Absolute Bound Parity & Monotonicity -/

/-- Theorem 1 (Universal Gerzon Evenness & Monotonicity):
    For EVERY dimension d : Nat, d * (d + 1) is even (so Gerzon's bound d*(d+1)/2 is exact),
    and d1 <= d2 implies d1 * (d1 + 1) <= d2 * (d2 + 1)! -/
theorem gerzon_even_and_monotone (d d1 d2 : Nat) (hle : d1 ≤ d2) :
    (d * (d + 1)) % 2 = 0 ∧ d1 * (d1 + 1) ≤ d2 * (d2 + 1) := by
  constructor
  · induction d with
    | zero => rfl
    | succ k ih =>
      have hexp : (k + 1) * (k + 2) = k * (k + 1) + 2 * (k + 1) := by
        calc (k + 1) * (k + 2) = (k + 1) * k + (k + 1) * 2 := Nat.mul_add (k + 1) k 2
          _ = k * (k + 1) + 2 * (k + 1) := by rw [Nat.mul_comm (k + 1) k, Nat.mul_comm (k + 1) 2]
      rw [hexp]; omega
  · exact Nat.mul_le_mul hle (Nat.add_le_add_right hle 1)

/-! ## Section 2: Universal Odd-q Compression Equivalence (Djaljapayan-Liao-Yu) -/

/-- Theorem 2 (Universal Odd-q Fixed-Angle Compression Equivalence):
    For ALL integers d, e, q : Int, the cleared-denominator strict relative-bound inequality
      d * (q^2 - 1) < (d + e) * (q^2 - d)
    (which forces N_{1/q}(d) <= d + e - 1 whenever q^2 > d) is ALGEBRAICALLY EQUIVALENT to:
      d^2 + (e - 1) * d < e * q^2! -/
theorem odd_q_compression_equivalence (d e q : Int) :
    (d * (q * q - 1) < (d + e) * (q * q - d)) ↔
      (d * d + (e - 1) * d < e * (q * q)) := by
  have hid : (d + e) * (q * q - d) - d * (q * q - 1) =
      e * (q * q) - (d * d + (e - 1) * d) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul]
    omega
  omega

/-! ## Section 3: Exact Dimensions 18-23 Relative Ceilings & McLaughlin Saturation -/

/-- Theorem 3 (Exact Dimensions 18, 21, 22, 23 Relative Ceilings & Dominance):
    (a) At alpha = 1/5 (q = 5) and d = 18: 18*(25 - 1) = 432 and 61 * 7 < 432 < 62 * 7 (floor 61);
    (b) At alpha = 1/5 (q = 5) and d = 23: 23*(25 - 1) = 276 * (25 - 23) (exact McLaughlin 276);
    (c) For EVERY integer a >= 7 and d <= 23: d*(a^2 - 1) <= 42*(a^2 - d) when a >= 7, d <= 23
        (checked via exact monotone algebra: 42*a^2 - 42*d - d*a^2 + d = (42 - d)*a^2 - 41*d >= 19*49 - 41*23 = -12?
         Wait: at a=7, d=23: 23*48/(49-23) = 1104/26 = 42.46! So floor = 42, i.e., 23*(a^2-1) < 43*(a^2-23)!)
    Hence N_{1/a}(d) <= 42 < 57 uniformly for ALL integer a >= 7 and ALL 1 <= d <= 23! -/
theorem dim18_to_23_exact_bounds (a d : Int) (ha : 7 ≤ a) (hd1 : 1 ≤ d) (hd2 : d ≤ 23) :
    (61 * (25 - 18) < 18 * (25 - 1) ∧ 18 * (25 - 1) < 62 * (25 - 18)) ∧
    (23 * (25 - 1) = 276 * (25 - 23)) ∧
    (d * (a * a - 1) < 43 * (a * a - d)) := by
  refine ⟨⟨by omega, by omega⟩, by omega, ?_⟩
  have ha2 : 49 ≤ a * a := by
    have h1 : 0 ≤ (a - 7) * (a + 7) := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm 7 a] at h1
    omega
  have h43 : 43 * (a * a - d) - d * (a * a - 1) = (43 - d) * (a * a) - 42 * d := by
    rw [Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_one]; omega
  have hge : 20 * 49 ≤ (43 - d) * (a * a) := by
    have h1 : 20 * 49 ≤ 20 * (a * a) := by
      have hm : 0 ≤ 20 * (a * a - 49) := Int.mul_nonneg (by omega) (by omega)
      rw [Int.mul_sub] at hm; omega
    have h2 : 20 * (a * a) ≤ (43 - d) * (a * a) := by
      have hm : 0 ≤ (43 - d - 20) * (a * a) := Int.mul_nonneg (by omega) (by omega)
      rw [Int.sub_mul] at hm; omega
    omega
  omega

/-! ## Section 4: Symmetric Conference-Matrix Saturation Identity -/

/-- Theorem 4 (Universal Symmetric Conference-Matrix Relative-Bound Saturation):
    For EVERY dimension d : Int, at angle alpha = 1 / sqrt(2d - 1) (so q^2 = 2d - 1),
    the relative bound attains n = 2d identically in cleared-denominator form:
      (2 * d) * ((2 * d - 1) - d) = d * ((2 * d - 1) - 1)! -/
theorem conference_matrix_saturation (d : Int) :
    (2 * d) * ((2 * d - 1) - d) = d * ((2 * d - 1) - 1) := by
  have h1 : (2 * d - 1) - d = d - 1 := by omega
  have h2 : (2 * d - 1) - 1 = 2 * (d - 1) := by omega
  rw [h1, h2]
  calc (2 * d) * (d - 1) = 2 * (d * (d - 1)) := Int.mul_assoc 2 d (d - 1)
    _ = (d * (d - 1)) * 2 := Int.mul_comm 2 (d * (d - 1))
    _ = d * ((d - 1) * 2) := Int.mul_assoc d (d - 1) 2
    _ = d * (2 * (d - 1)) := by rw [Int.mul_comm (d - 1) 2]

end EquiangularLinesCore
