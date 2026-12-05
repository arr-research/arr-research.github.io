/-
  ARR-2026-2FNF76TQBF8W0SRK v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Arbitrary-n Gram Sum-of-Squares Zero Uniqueness, 2D Discrete-Tomography
  Basic-Switch X-Ray Invariance, Geometric-Sum (1 - x^m) Telescoping,
  and Legendre k=2 r^2-Cancellation & Parity Laws.
-/

namespace PolyReconfigCore

/-! ## Section 1: Universal Arbitrary-n Gram Sum-of-Squares Zero Uniqueness -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -z := by omega
    have h3 := Int.mul_nonneg h2 h2
    rw [Int.neg_mul_neg] at h3
    exact h3

theorem sq_eq_zero_iff (z : Int) : z * z = 0 ↔ z = 0 := by
  constructor
  · intro hz
    by_cases h0 : z = 0
    · exact h0
    · by_cases hpos : 0 < z
      · have := Int.mul_pos hpos hpos; omega
      · have hneg : 0 < -z := by omega
        have hp := Int.mul_pos hneg hneg
        rw [Int.neg_mul_neg] at hp; omega
  · intro h0; subst h0; rfl

/-- Theorem 1 (Universal Section 1.3 Gram-Zero Uniqueness over Fin n):
    For EVERY n : Nat and ANY vector p : Fin n -> Int:
      sum_{i < n} p_i^2 = 0  <->  (forall i : Fin n, p_i = 0)! -/
theorem gram_sum_squares_zero_iff {n : Nat} (p : Fin n → Int) :
    sumFin (fun i => p i * p i) = 0 ↔ ∀ i : Fin n, p i = 0 := by
  have hsum_nn : ∀ {m : Nat} (f : Fin m → Int), (∀ i, 0 ≤ f i) → 0 ≤ sumFin f := by
    intro m; induction m with
    | zero => intro f _; unfold sumFin; omega
    | succ m ih =>
      intro f hf; unfold sumFin
      have h1 := ih (fun i => f i.castSucc) (fun i => hf i.castSucc)
      have h2 := hf (Fin.last m); omega
  induction n with
  | zero =>
    constructor
    · intro _ i; exact Fin.elim0 i
    · intro _; rfl
  | succ m ih =>
    constructor
    · intro hzero i
      unfold sumFin at hzero
      dsimp only at hzero
      have hpre_nn : 0 ≤ sumFin (fun j : Fin m => p j.castSucc * p j.castSucc) :=
        hsum_nn _ (fun j => sq_nonneg (p j.castSucc))
      have hlast_nn : 0 ≤ p (Fin.last m) * p (Fin.last m) := sq_nonneg (p (Fin.last m))
      have hpre0 : sumFin (fun j : Fin m => p j.castSucc * p j.castSucc) = 0 := by omega
      have hlast0 : p (Fin.last m) * p (Fin.last m) = 0 := by omega
      by_cases hil : i = Fin.last m
      · subst hil; exact (sq_eq_zero_iff _).mp hlast0
      · have hlt : i.val < m := by
          have := i.isLt
          have hne : i.val ≠ m := by intro hv; apply hil; apply Fin.ext; exact hv
          omega
        let i' : Fin m := ⟨i.val, hlt⟩
        have hcast : i'.castSucc = i := Fin.ext rfl
        rw [← hcast]
        exact (ih (fun j => p j.castSucc)).mp hpre0 i'
    · intro hall
      unfold sumFin; dsimp only
      have hpre := (ih (fun j => p j.castSucc)).mpr (fun j => hall j.castSucc)
      have hlast := hall (Fin.last m)
      rw [hpre, hlast]; simp

/-! ## Section 2: 2D Discrete Tomography Switch & Geometric-Sum (1 - x^m) Telescoping -/

/-- Theorem 2 (Universal 2D Basic-Switch Row/Column X-Ray Invariance):
    For ALL entries a, b, c, d and ANY switch amplitude s : Int, adding the basic switch
    [[+s, -s], [-s, +s]] preserves both row sums and both column sums identically! -/
theorem basic_2d_switch_xray_invariant (a b c d s : Int) :
    ((a + s) + (b - s) = a + b) ∧
    ((c - s) + (d + s) = c + d) ∧
    ((a + s) + (c - s) = a + c) ∧
    ((b - s) + (d + s) = b + d) := by
  refine ⟨by omega, by omega, by omega, by omega⟩

def ipow (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * ipow x n

def geomSum (x : Int) : Nat → Int
  | 0 => 0
  | n + 1 => geomSum x n + ipow x n

/-- Theorem 3 (Universal (1 - x^m) Geometric-Sum Telescoping & x=1 Root Vanishing):
    For EVERY m : Nat and ALL x : Int:
      (a) (1 - x) * sum_{k=0}^{m-1} x^k = 1 - x^m;
      (b) 1 - 1^m = 0! -/
theorem geometric_telescoping_and_root1 (m : Nat) (x : Int) :
    (1 - x) * geomSum x m = 1 - ipow x m ∧ 1 - ipow 1 m = 0 := by
  constructor
  · induction m with
    | zero => unfold geomSum ipow; simp
    | succ m ih =>
      unfold geomSum
      rw [Int.mul_add, ih]
      have hstep : ipow x (m + 1) = x * ipow x m := rfl
      rw [hstep, Int.sub_mul, Int.one_mul]
      omega
  · induction m with
    | zero => rfl
    | succ m ih =>
      have hstep : ipow 1 (m + 1) = 1 * ipow 1 m := rfl
      rw [hstep, Int.one_mul]; exact ih

/-! ## Section 3: Theorem 1.6 k=2 r^2-Cancellation & Legendre Parity -/

/-- Theorem 4 (Universal Theorem 1.6 k=2 r^2-Cancellation & Legendre Parity):
    For ALL r, s, x : Int:
      (a) (1 - r^2) + r * (r - s) = 1 - r * s (exact r^2 cancellation);
      (b) 2*P_2(-x) = 2*P_2(x) (even) and 2*P_3(-x) = -(2*P_3(x)) (odd)! -/
theorem legendre_k2_cancel_and_parity (r s x : Int) :
    ((1 - r * r) + r * (r - s) = 1 - r * s) ∧
    (3 * ((-x) * (-x)) - 1 = 3 * (x * x) - 1) ∧
    (5 * ((-x) * (-x) * (-x)) - 3 * (-x) = -(5 * (x * x * x) - 3 * x)) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [Int.mul_sub]; omega
  · rw [Int.neg_mul_neg]
  · rw [Int.neg_mul_neg, Int.mul_neg, Int.mul_neg, Int.mul_neg]; omega

end PolyReconfigCore
