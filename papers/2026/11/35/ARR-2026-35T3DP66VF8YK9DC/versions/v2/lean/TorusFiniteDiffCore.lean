/-
  ARR-2026-35T3DP66VF8YK9DC v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Forward-Difference Operator Linearity & Monomial Vanishing,
  Constructive Two-Modulus Chinese Remainder Theorem, and Symmetric Torus Rounding Bounds.
-/

namespace TorusFiniteDiffCore

/-! ## Section 1: Universal Forward-Difference Operator on Z -/

/-- Recursive k-th forward difference operator (Delta^k f)(x) on f : Int -> Int. -/
def fwdDiff : Nat → (Int → Int) → Int → Int
  | 0, f, x => f x
  | k + 1, f, x => fwdDiff k f (x + 1) - fwdDiff k f x

/-- Helper: k-th forward difference of the zero function vanishes identically. -/
theorem fwdDiff_zero (k : Nat) (x : Int) : fwdDiff k (fun _ => 0) x = 0 := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih =>
    unfold fwdDiff
    rw [ih (x + 1), ih x]
    omega

/-- Theorem 1 (Universal Forward-Difference Linearity):
    For every order k in Nat, functions f, g : Int -> Int, scalar c : Int, and point x : Int:
      (a) Delta^k (f + g)(x) = Delta^k f(x) + Delta^k g(x)
      (b) Delta^k (c * f)(x) = c * Delta^k f(x). -/
theorem fwdDiff_linear (k : Nat) (f g : Int → Int) (c x : Int) :
    fwdDiff k (fun t => f t + g t) x = fwdDiff k f x + fwdDiff k g x ∧
    fwdDiff k (fun t => c * f t) x = c * fwdDiff k f x := by
  induction k generalizing x with
  | zero => exact ⟨rfl, rfl⟩
  | succ k ih =>
    have h1 := ih (x + 1)
    have h0 := ih x
    constructor
    · unfold fwdDiff
      rw [h1.1, h0.1]
      omega
    · unfold fwdDiff
      rw [h1.2, h0.2]
      exact (Int.mul_sub c (fwdDiff k f (x + 1)) (fwdDiff k f x)).symm

/-- Helper: Delta^(k+1) f x = Delta^k (fun t => f (t + 1) - f t) x. -/
theorem fwdDiff_succ_inner (k : Nat) (f : Int → Int) (x : Int) :
    fwdDiff (k + 1) f x = fwdDiff k (fun t => f (t + 1) - f t) x := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih =>
    unfold fwdDiff
    rw [ih (x + 1), ih x]

/-- Helper: constant functions have zero first forward difference. -/
theorem fwdDiff_const (k : Nat) (c x : Int) :
    fwdDiff (k + 1) (fun _ => c) x = 0 := by
  rw [fwdDiff_succ_inner]
  have hsub : (fun _ : Int => c - c) = (fun _ : Int => (0 : Int)) := by
    funext _; omega
  rw [hsub]
  exact fwdDiff_zero k x

/-- Integer power x^d on Int. -/
def ipow : Int → Nat → Int
  | _, 0 => 1
  | x, d + 1 => x * ipow x d

/-- Exact integer prefix sum sum_{j=0}^{n-1} f(j). -/
def sumUpTo : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumUpTo n f + f n

theorem fwdDiff_sumUpTo (k n : Nat) (F : Nat → Int → Int) (x : Int) :
    fwdDiff k (fun t => sumUpTo n (fun j => F j t)) x =
      sumUpTo n (fun j => fwdDiff k (F j) x) := by
  induction n with
  | zero =>
    unfold sumUpTo
    exact fwdDiff_zero k x
  | succ n ih =>
    unfold sumUpTo
    have hlin := (fwdDiff_linear k (fun t => sumUpTo n (fun j => F j t)) (F n) 1 x).1
    rw [hlin, ih]

/-- Helper: sumUpTo of zero terms is zero. -/
theorem sumUpTo_zero (n : Nat) (f : Nat → Int) (h : ∀ j, j < n → f j = 0) :
    sumUpTo n f = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    unfold sumUpTo
    rw [ih (fun j hj => h j (Nat.lt_succ_of_lt hj)), h n (Nat.lt_succ_self n)]
    omega

/-- Exact (x+1)^d - x^d polynomial expansion (degree strictly drops by 1). -/
theorem ipow_shift_sub (d : Nat) :
    ∃ (coeffs : Nat → Int), ∀ t : Int,
      ipow (t + 1) d - ipow t d = sumUpTo d (fun j => coeffs j * ipow t j) := by
  -- Helper: t * sumUpTo n (c j * t^j) = sumUpTo (n+1) (shifted c j * t^j)
  have hmul_sum : ∀ (n : Nat) (c : Nat → Int) (t : Int),
      t * sumUpTo n (fun j => c j * ipow t j) =
        sumUpTo (n + 1) (fun j => (if j = 0 then 0 else c (j - 1)) * ipow t j) := by
    intro n c t
    induction n with
    | zero =>
      unfold sumUpTo
      simp [sumUpTo]
    | succ n ih =>
      change t * (sumUpTo n (fun j => c j * ipow t j) + c n * ipow t n) =
             sumUpTo (n + 1) (fun j => (if j = 0 then 0 else c (j - 1)) * ipow t j) +
             (if n + 1 = 0 then 0 else c (n + 1 - 1)) * ipow t (n + 1)
      rw [Int.mul_add, ih]
      simp only [Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel]
      have hterm : t * (c n * ipow t n) = c n * ipow t (n + 1) := by
        change t * (c n * ipow t n) = c n * (t * ipow t n)
        rw [← Int.mul_assoc, Int.mul_comm t (c n), Int.mul_assoc]
      rw [hterm]
  have hadd_sum : ∀ (n : Nat) (f g : Nat → Int),
      sumUpTo n f + sumUpTo n g = sumUpTo n (fun j => f j + g j) := by
    intro n f g
    induction n with
    | zero => rfl
    | succ n ih =>
      unfold sumUpTo
      dsimp only
      rw [← ih]
      omega
  induction d with
  | zero =>
    refine ⟨fun _ => 0, fun t => ?_⟩
    unfold ipow sumUpTo; omega
  | succ d ih =>
    rcases ih with ⟨c, hc⟩
    refine ⟨fun j =>
      (if j = 0 then 0 else c (j - 1)) +
      (if j < d then c j else 0) +
      (if j = d then 1 else 0), fun t => ?_⟩
    have hstep : ipow (t + 1) (d + 1) - ipow t (d + 1) =
        t * (ipow (t + 1) d - ipow t d) + (ipow (t + 1) d - ipow t d) + ipow t d := by
      change (t + 1) * ipow (t + 1) d - t * ipow t d = _
      have h1 : (t + 1) * ipow (t + 1) d = t * ipow (t + 1) d + ipow (t + 1) d := by
        rw [Int.add_mul, Int.one_mul]
      have h2 : t * (ipow (t + 1) d - ipow t d) = t * ipow (t + 1) d - t * ipow t d :=
        Int.mul_sub t (ipow (t + 1) d) (ipow t d)
      omega
    rw [hstep, hc t, hmul_sum d c t]
    have hpad : sumUpTo d (fun j => c j * ipow t j) =
        sumUpTo (d + 1) (fun j => (if j < d then c j else 0) * ipow t j) := by
      have heq_pre : ∀ m : Nat, m ≤ d →
          sumUpTo m (fun j => c j * ipow t j) =
          sumUpTo m (fun j => (if j < d then c j else 0) * ipow t j) := by
        intro m
        induction m with
        | zero => intros; rfl
        | succ m ihm =>
          intro hm
          unfold sumUpTo
          rw [ihm (by omega)]
          have hlt : m < d := by omega
          simp [hlt]
      change sumUpTo d (fun j => c j * ipow t j) =
             sumUpTo d (fun j => (if j < d then c j else 0) * ipow t j) +
             (if d < d then c d else 0) * ipow t d
      rw [heq_pre d (Nat.le_refl d)]
      simp
    have hlast : ipow t d = sumUpTo (d + 1) (fun j => (if j = d then 1 else 0) * ipow t j) := by
      have hz : ∀ m : Nat, m ≤ d →
          sumUpTo m (fun j => (if j = d then 1 else 0) * ipow t j) = 0 := by
        intro m
        induction m with
        | zero => intros; rfl
        | succ m ihm =>
          intro hm
          unfold sumUpTo
          rw [ihm (by omega)]
          have hne : m ≠ d := by omega
          simp [hne]
      change ipow t d = sumUpTo d (fun j => (if j = d then 1 else 0) * ipow t j) +
                        (if d = d then 1 else 0) * ipow t d
      rw [hz d (Nat.le_refl d)]
      simp
    rw [hpad, hlast, hadd_sum, hadd_sum]
    -- Pointwise equality of summands
    have hpt : ∀ (m : Nat) (f g : Nat → Int), (∀ j, f j = g j) → sumUpTo m f = sumUpTo m g := by
      intro m f g hfg
      induction m with
      | zero => rfl
      | succ m ihm => unfold sumUpTo; rw [ihm, hfg m]
    apply hpt
    intro j
    rw [← Int.add_mul, ← Int.add_mul]

/-- Theorem 2 (Universal Finite-Difference Vanishing on Monomials of Degree < k):
    For EVERY degree d < k and EVERY point x : Int, Delta^k (t |-> t^d)(x) = 0. -/
theorem fwdDiff_ipow_vanish (k d : Nat) (hdk : d < k) (x : Int) :
    fwdDiff k (fun t => ipow t d) x = 0 := by
  induction k generalizing d x with
  | zero => omega
  | succ k ih =>
    rw [fwdDiff_succ_inner]
    rcases ipow_shift_sub d with ⟨coeffs, hcoeffs⟩
    have hfun : (fun t => ipow (t + 1) d - ipow t d) =
        (fun t => sumUpTo d (fun j => coeffs j * ipow t j)) := funext hcoeffs
    rw [hfun, fwdDiff_sumUpTo]
    apply sumUpTo_zero
    intro j hj
    have hlin := (fwdDiff_linear k (fun t => ipow t j) (fun _ => 0) (coeffs j) x).2
    rw [hlin, ih j (by omega) x]
    exact Int.mul_zero (coeffs j)

/-! ## Section 2: Constructive Chinese Remainder Theorem (CRT) -/

/-- Theorem 3 (Universal Constructive Two-Modulus CRT Existence & Uniqueness):
    For arbitrary moduli m, n : Int and Bezout witnesses u, v : Int with u*m + v*n = 1,
    for ANY residues a, b : Int, the witness x := a*v*n + b*u*m satisfies:
      (1) m | (x - a) and n | (x - b), and
      (2) any y : Int satisfying m | (y - a) and n | (y - b) satisfies (m * n) | (y - x). -/
theorem crt_constructive_and_unique (m n u v a b : Int) (hbez : u * m + v * n = 1) :
    let x := a * v * n + b * u * m
    (∃ k1 : Int, x - a = m * k1) ∧
    (∃ k2 : Int, x - b = n * k2) ∧
    (∀ y : Int, (∃ q1 : Int, y - a = m * q1) → (∃ q2 : Int, y - b = n * q2) →
      ∃ q : Int, y - x = (m * n) * q) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · refine ⟨b * u - a * u, ?_⟩
    have hvn : v * n = 1 - u * m := by omega
    have h1 : a * v * n = a * (v * n) := Int.mul_assoc a v n
    rw [h1, hvn, Int.mul_sub, Int.mul_one]
    have h2 : a * (u * m) = m * (a * u) := by
      rw [← Int.mul_assoc, Int.mul_comm (a * u) m]
    have h3 : b * u * m = m * (b * u) := Int.mul_comm (b * u) m
    rw [h2, h3, Int.mul_sub]
    omega
  · refine ⟨a * v - b * v, ?_⟩
    have hum : u * m = 1 - v * n := by omega
    have h1 : b * u * m = b * (u * m) := Int.mul_assoc b u m
    rw [h1, hum, Int.mul_sub, Int.mul_one]
    have h2 : b * (v * n) = n * (b * v) := by
      rw [← Int.mul_assoc, Int.mul_comm (b * v) n]
    have h3 : a * v * n = n * (a * v) := Int.mul_comm (a * v) n
    rw [h2, h3, Int.mul_sub]
    omega
  · intro y ⟨q1, hq1⟩ ⟨q2, hq2⟩
    -- Let d = y - x. Since m | (y - a) and m | (x - a), m | d; similarly n | d.
    -- Then d = d * (u*m + v*n) = (m*n) * (v*d1 + u*d2).
    have hvn : v * n = 1 - u * m := by omega
    have hum : u * m = 1 - v * n := by omega
    have hxm : (a * v * n + b * u * m) - a = m * (b * u - a * u) := by
      have h1 : a * v * n = a * (v * n) := Int.mul_assoc a v n
      rw [h1, hvn, Int.mul_sub, Int.mul_one]
      have h2 : a * (u * m) = m * (a * u) := by rw [← Int.mul_assoc, Int.mul_comm (a * u) m]
      have h3 : b * u * m = m * (b * u) := Int.mul_comm (b * u) m
      rw [h2, h3, Int.mul_sub]; omega
    have hxn : (a * v * n + b * u * m) - b = n * (a * v - b * v) := by
      have h1 : b * u * m = b * (u * m) := Int.mul_assoc b u m
      rw [h1, hum, Int.mul_sub, Int.mul_one]
      have h2 : b * (v * n) = n * (b * v) := by rw [← Int.mul_assoc, Int.mul_comm (b * v) n]
      have h3 : a * v * n = n * (a * v) := Int.mul_comm (a * v) n
      rw [h2, h3, Int.mul_sub]; omega
    let x := a * v * n + b * u * m
    let d1 := q1 - (b * u - a * u)
    let d2 := q2 - (a * v - b * v)
    have hdm : y - x = m * d1 := by
      have : y - x = (y - a) - (x - a) := by omega
      rw [this, hq1, hxm, ← Int.mul_sub]
    have hdn : y - x = n * d2 := by
      have : y - x = (y - b) - (x - b) := by omega
      rw [this, hq2, hxn, ← Int.mul_sub]
    refine ⟨u * d2 + v * d1, ?_⟩
    have h1 : y - x = (y - x) * (u * m + v * n) := by rw [hbez, Int.mul_one]
    rw [h1, Int.mul_add]
    have ht1 : (y - x) * (u * m) = (m * n) * (u * d2) := by
      rw [hdn]
      calc (n * d2) * (u * m)
          = n * (d2 * (u * m)) := Int.mul_assoc _ _ _
        _ = n * ((u * m) * d2) := by rw [Int.mul_comm d2 (u * m)]
        _ = n * (m * (u * d2)) := by rw [Int.mul_comm u m, Int.mul_assoc]
        _ = (n * m) * (u * d2) := (Int.mul_assoc _ _ _).symm
        _ = (m * n) * (u * d2) := by rw [Int.mul_comm n m]
    have ht2 : (y - x) * (v * n) = (m * n) * (v * d1) := by
      rw [hdm]
      calc (m * d1) * (v * n)
          = m * (d1 * (v * n)) := Int.mul_assoc _ _ _
        _ = m * ((v * n) * d1) := by rw [Int.mul_comm d1 (v * n)]
        _ = m * (n * (v * d1)) := by rw [Int.mul_comm v n, Int.mul_assoc]
        _ = (m * n) * (v * d1) := (Int.mul_assoc _ _ _).symm
    rw [ht1, ht2, ← Int.mul_add]

/-! ## Section 3: Universal Symmetric Torus Rounding & Modular Distance Bound -/

/-- Centered representative of a modulo m (for m > 0): maps into (-m/2, m/2]. -/
def symMod (a m : Int) : Int :=
  let r := a % m
  if 2 * r > m then r - m else r

/-- Theorem 4 (Universal Torus Symmetric-Rounding Distance Bound):
    For EVERY integer a and EVERY modulus m >= 1:
      (1) m | (a - symMod a m), and
      (2) -m < 2 * symMod a m <= m (optimal torus representative in (-1/2, 1/2]). -/
theorem symMod_congruent_and_bounded (a m : Int) (hm : 1 ≤ m) :
    (∃ q : Int, a - symMod a m = m * q) ∧
    (-m < 2 * symMod a m ∧ 2 * symMod a m ≤ m) := by
  have hm_pos : 0 < m := by omega
  have hmod_ge : 0 ≤ a % m := Int.emod_nonneg a (by omega)
  have hmod_lt : a % m < m := Int.emod_lt_of_pos a hm_pos
  have hdiv : m * (a / m) + a % m = a := Int.mul_ediv_add_emod a m
  unfold symMod
  dsimp only
  split
  · rename_i hgt
    refine ⟨⟨a / m + 1, ?_⟩, ?_⟩
    · rw [Int.mul_add, Int.mul_one]; omega
    · omega
  · rename_i hle
    refine ⟨⟨a / m, ?_⟩, ?_⟩
    · omega
    · omega

end TorusFiniteDiffCore
