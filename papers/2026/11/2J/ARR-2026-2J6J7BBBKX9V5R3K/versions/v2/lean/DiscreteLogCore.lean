/-
  ARR-2026-2J6J7BBBKX9V5R3K v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal SL_2(Z) Unimodular Multiplicativity & Inversion, Factoring-Free Bezout
  Modular Solvability, Characteristic-2/3 Frobenius Additivity, and 2x2 Moore Determinant Factorization.
-/

namespace DiscreteLogCore

/-! ## Section 1: Universal SL_2(Z) Multiplicativity & Unimodular Inversion -/

def det2 (a b c d : Int) : Int := a * d - b * c

/-- Theorem 1 (Universal 2x2 Determinant Multiplicativity & SL_2(Z) Adjugate Inverse):
    For ALL integer matrices A = [[a,b],[c,d]] and B = [[e,f],[g,h]]:
      (a) det(A * B) = det(A) * det(B);
      (b) if det(A) = 1, then A * [[d,-b],[-c,a]] = I_2 identically! -/
theorem sl2_det_mul_and_inv (a b c d e f g h : Int) :
    (det2 (a * e + b * g) (a * f + b * h) (c * e + d * g) (c * f + d * h) =
      det2 a b c d * det2 e f g h) ∧
    (det2 a b c d = 1 →
      a * d + b * (-c) = 1 ∧ a * (-b) + b * a = 0 ∧
      c * d + d * (-c) = 0 ∧ c * (-b) + d * a = 1) := by
  have h4 : ∀ p q r s : Int, (p * q) * (r * s) = (p * r) * (q * s) := by
    intro p q r s
    calc (p * q) * (r * s) = p * (q * (r * s)) := Int.mul_assoc _ _ _
      _ = p * ((q * r) * s) := by rw [Int.mul_assoc q r s]
      _ = p * ((r * q) * s) := by rw [Int.mul_comm q r]
      _ = p * (r * (q * s)) := by rw [Int.mul_assoc r q s]
      _ = (p * r) * (q * s) := (Int.mul_assoc _ _ _).symm
  constructor
  · unfold det2
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [h4 a e c f, h4 a e d h, h4 b g c f, h4 b g d h]
    rw [h4 a f c e, h4 a f d g, h4 b h c e, h4 b h d g]
    have c1 : a * c * (e * f) = a * c * (f * e) := by rw [Int.mul_comm e f]
    have c2 : b * d * (g * h) = b * d * (h * g) := by rw [Int.mul_comm g h]
    have c3 : b * c * (g * f) = b * c * (f * g) := by rw [Int.mul_comm g f]
    have c4 : a * d * (e * h) = a * d * (e * h) := rfl
    have c5 : b * c * (h * e) = b * c * (e * h) := by rw [Int.mul_comm h e]
    have c6 : a * d * (f * g) = a * d * (f * g) := rfl
    rw [c1, c2, c3, c5]
    omega
  · intro hdet
    unfold det2 at hdet
    refine ⟨?_, ?_, ?_, ?_⟩
    · rw [Int.mul_neg]; omega
    · rw [Int.mul_neg, Int.mul_comm b a]; omega
    · rw [Int.mul_neg, Int.mul_comm d c]; omega
    · rw [Int.mul_neg, Int.mul_comm c b, Int.mul_comm d a]; omega

/-! ## Section 2: Factoring-Free Bezout Modular Solvability -/

/-- Theorem 2 (Universal Factoring-Free Modular Congruence Solver via Bezout Witness):
    For ALL a, m, u, v, b : Int with u*a + v*m = 1, setting x := u * b yields
      (a * x) % m = b % m identically (without factoring m)! -/
theorem bezout_modular_solve (a m u v b : Int) (hbez : u * a + v * m = 1) :
    (a * (u * b)) % m = b % m := by
  have hrew : a * (u * b) = b + m * (-(v * b)) := by
    have h1 : a * (u * b) = (u * a) * b := by
      calc a * (u * b) = (a * u) * b := (Int.mul_assoc a u b).symm
        _ = (u * a) * b := by rw [Int.mul_comm a u]
    have h2 : u * a = 1 - v * m := by omega
    rw [h1, h2, Int.sub_mul, Int.one_mul, Int.mul_neg]
    have h3 : (v * m) * b = m * (v * b) := by
      calc (v * m) * b = (m * v) * b := by rw [Int.mul_comm v m]
        _ = m * (v * b) := Int.mul_assoc m v b
    rw [h3]; omega
  rw [hrew, Int.add_mul_emod_self_left]

/-! ## Section 3: Characteristic-2/3 Frobenius Additivity & 2x2 Moore Determinant -/

/-- Theorem 3 (Universal Characteristic-2 and Characteristic-3 Frobenius Additivity):
    For ALL x, y : Int:
      (a) ((x + y)^2 - (x^2 + y^2)) % 2 = 0;
      (b) ((x + y)^3 - (x^3 + y^3)) % 3 = 0! -/
theorem frobenius_char2_char3 (x y : Int) :
    ((x + y) * (x + y) - (x * x + y * y)) % 2 = 0 ∧
    ((x + y) * (x + y) * (x + y) - (x * x * x + y * y * y)) % 3 = 0 := by
  have hsq : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
  constructor
  · have h2 : (x + y) * (x + y) - (x * x + y * y) = 2 * (x * y) := by rw [hsq]; omega
    rw [h2]; exact Int.mul_emod_right 2 (x * y)
  · have hcu : (x + y) * (x + y) * (x + y) - (x * x * x + y * y * y) = 3 * (x * x * y + x * y * y) := by
      rw [hsq, Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
      have t1 : 2 * (x * y) * x = 2 * (x * x * y) := by
        calc 2 * (x * y) * x = 2 * (x * y * x) := Int.mul_assoc 2 (x * y) x
          _ = 2 * (x * (y * x)) := by rw [Int.mul_assoc x y x]
          _ = 2 * (x * (x * y)) := by rw [Int.mul_comm y x]
          _ = 2 * (x * x * y) := by rw [Int.mul_assoc x x y]
      have t2 : 2 * (x * y) * y = 2 * (x * y * y) := by
        rw [Int.mul_assoc 2 (x * y) y]
      have t3 : y * y * x = x * y * y := by
        calc y * y * x = x * (y * y) := Int.mul_comm (y * y) x
          _ = x * y * y := (Int.mul_assoc x y y).symm
      rw [t1, t2, t3]; omega
    rw [hcu]; exact Int.mul_emod_right 3 (x * x * y + x * y * y)

def ipow (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * ipow x n

/-- Theorem 4 (Universal 2x2 Moore Determinant Factorization):
    For EVERY degree q : Nat and ALL a, b : Int:
      a * b^(q + 1) - b * a^(q + 1) = (a * b) * (b^q - a^q)! -/
theorem moore_2x2_det_factor (q : Nat) (a b : Int) :
    a * ipow b (q + 1) - b * ipow a (q + 1) = (a * b) * (ipow b q - ipow a q) := by
  have hb : ipow b (q + 1) = b * ipow b q := rfl
  have ha : ipow a (q + 1) = a * ipow a q := rfl
  rw [hb, ha, Int.mul_sub, ← Int.mul_assoc a b, ← Int.mul_assoc b a, Int.mul_comm b a]

end DiscreteLogCore
