/-
  ARR-2026-5T648K7WRG9EYT22 v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal 1-Lipschitz Potential Walk-Length Lower Bound, Corollary 14.3 Projective
  Scaling Algebraic Inversion, Klee-Minty Exponential Pivot Separation,
  and Superpolynomial Degree Dominance 2^(r^2) > (2^r)^k.
-/

namespace HirschMoveCore

/-! ## Section 1: Universal 1-Lipschitz Potential Walk-Length Lower Bound -/

inductive Walk {V : Type} (Step : V → V → Prop) : V → V → Nat → Prop
  | nil (u : V) : Walk Step u u 0
  | cons {u v w : V} {k : Nat} (hs : Step u v) (rest : Walk Step v w k) : Walk Step u w (k + 1)

/-- Theorem 1 (Universal 1-Lipschitz Potential Walk-Length Lower Bound):
    For ANY vertex type V, ANY step relation Step, ANY potential pi : V -> Int satisfying
    -1 <= pi(v) - pi(u) <= 1 along every step, and ANY k-step walk from u to w:
      pi(w) - pi(u) <= k  AND  pi(u) - pi(w) <= k!
    Hence no walk shorter than |pi(w) - pi(u)| can exist! -/
theorem lipschitz_walk_lower_bound {V : Type} (Step : V → V → Prop) (pi : V → Int)
    (hlip : ∀ a b, Step a b → -1 ≤ pi b - pi a ∧ pi b - pi a ≤ 1)
    {u w : V} {k : Nat} (hw : Walk Step u w k) :
    pi w - pi u ≤ (k : Int) ∧ pi u - pi w ≤ (k : Int) := by
  induction hw with
  | nil _ => omega
  | cons hs _ ih =>
    have hstep := hlip _ _ hs
    omega

/-! ## Section 2: Projective Doubly-Stochastic Packing Inversion Identity -/

/-- Theorem 2 (Universal Cleared-Denominator Projective Packing Inversion Identity):
    For ALL h, s, x : Int with 1 + s > 0 and h > 0, the projective map
    y = h*x / (1 + s) satisfies exact cleared-denominator inversion:
      (1 + s) * h - h * s = h  AND  (h * x) * (1 + s) = x * ((1 + s) * h)! -/
theorem projective_packing_inversion (h s x : Int) (hh : 0 < h) (hs : 0 < 1 + s) :
    ((1 + s) * h - h * s = h) ∧
    (0 < (1 + s) * h) ∧
    ((h * x) * (1 + s) = x * ((1 + s) * h)) := by
  refine ⟨?_, Int.mul_pos hs hh, ?_⟩
  · rw [Int.add_mul, Int.one_mul, Int.mul_comm s h]; omega
  · calc (h * x) * (1 + s) = (x * h) * (1 + s) := by rw [Int.mul_comm h x]
      _ = x * (h * (1 + s)) := Int.mul_assoc x h (1 + s)
      _ = x * ((1 + s) * h) := by rw [Int.mul_comm h (1 + s)]

/-! ## Section 3: Klee-Minty Exponential Separation & Superpolynomial Dominance -/

def pow2 : Nat → Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

theorem pow2_pos (n : Nat) : 1 ≤ pow2 n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ n ih => unfold pow2; omega

theorem pow2_strict_mono {a b : Nat} (h : a < b) : pow2 a < pow2 b := by
  induction b with
  | zero => omega
  | succ b ih =>
    change pow2 a < 2 * pow2 b
    by_cases heq : a = b
    · subst heq; have := pow2_pos a; omega
    · have hlt := ih (by omega)
      have := pow2_pos b
      omega

theorem pow2_add (a b : Nat) : pow2 (a + b) = pow2 a * pow2 b := by
  induction a with
  | zero => simp [pow2]
  | succ a ih =>
    have h1 : a + 1 + b = (a + b) + 1 := by omega
    rw [h1]
    change 2 * pow2 (a + b) = (2 * pow2 a) * pow2 b
    rw [ih, Nat.mul_assoc]

def npow (base : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => base * npow base k

theorem npow_pow2 (r k : Nat) : npow (pow2 r) k = pow2 (r * k) := by
  induction k with
  | zero => simp [npow, pow2]
  | succ k ih =>
    change pow2 r * npow (pow2 r) k = pow2 (r * (k + 1))
    rw [ih, Nat.mul_add, Nat.mul_one, Nat.add_comm, pow2_add]

/-- Theorem 3 (Universal Klee-Minty Exponential Pivot Separation):
    For EVERY dimension d >= 2, d < 2^d - 1 (equivalently d + 1 < 2^d)! -/
theorem klee_minty_exp_separation (d : Nat) (hd : 2 ≤ d) :
    d + 1 < pow2 d := by
  induction d with
  | zero => omega
  | succ m ih =>
    cases m with
    | zero => omega
    | succ m' =>
      cases m' with
      | zero => decide
      | succ k =>
        have hprev : k + 2 + 1 < pow2 (k + 2) := ih (by omega)
        change k + 3 + 1 < 2 * pow2 (k + 2)
        omega

/-- Theorem 4 (Universal Superpolynomial Degree Dominance):
    For EVERY r, k : Nat with k + 1 <= r, (2^r)^k < 2^(r^2)! -/
theorem superpoly_degree_dominance (r k : Nat) (h : k + 1 ≤ r) :
    npow (pow2 r) k < pow2 (r * r) := by
  rw [npow_pow2]
  apply pow2_strict_mono
  have hr : 0 < r := by omega
  have hlt : k < r := by omega
  have hmul : r * k < r * r := Nat.mul_lt_mul_of_pos_left hlt hr
  exact hmul

end HirschMoveCore
