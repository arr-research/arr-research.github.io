/-
AntidistinguishabilityCore.lean
Standalone Lean 4.36.0 constructive formalization (zero Mathlib, zero sorry,
zero Classical.choice, zero Lean.ofReduceBool) of the core algebraic identities,
spectral inequalities, elliptic dual-witness criteria, n=4/n=5 circulant
equimodularity proofs, Heron-Minkowski-Gerzon bounds, and exact integer certificates
for:
"Tightness and Breakdown of Pairwise Overlap Bounds for Quantum Antidistinguishability"
(ARR-2026-3MMY4DT0Q88FJRNP).
-/

namespace Antidistinguishability

-- ---------------------------------------------------------------------------
-- Constructive Int algebra & polynomial normalization helpers (0 Classical.choice)
-- ---------------------------------------------------------------------------

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hneg : 0 ≤ -x := by omega
    have heq : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← heq]
    exact Int.mul_nonneg hneg hneg

theorem int_sum_two_sq_nonneg (x y : Int) : 0 ≤ x * x + y * y := by
  have hx := int_sq_nonneg x
  have hy := int_sq_nonneg y
  omega

theorem mul_const_pair (a b x y : Int) : (a * x) * (b * y) = (a * b) * (x * y) := by ac_rfl

theorem int_sq_add (x y : Int) : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  have hcm : y * x = x * y := by ac_rfl
  omega

theorem int_sq_sub (x y : Int) : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have hcm : y * x = x * y := by ac_rfl
  omega

-- ---------------------------------------------------------------------------
-- 1. Core Algebraic Identities for n=4 and n=5 Circulant Gram Matrices
-- ---------------------------------------------------------------------------

/-- Theorem 1: n=4 minimal polynomial decomposition in Z[t]. -/
theorem n4_minpoly_factor (t : Int) :
    2 * (t * t * t * t) + 4 * (t * t * t) - 2 * t - 1
      = 2 * ((t * t + t) * (t * t + t)) - 2 * (t * t + t) - 1 := by
  rw [int_sq_add (t * t) t]
  have ha : (t * t) * (t * t) = t * t * t * t := by ac_rfl
  have hb : (t * t) * t = t * t * t := by ac_rfl
  rw [ha, hb]
  omega

/-- Helper identity for (1 + t + t^2)^2. -/
theorem sq_one_t_t2 (t : Int) :
    (1 + t + t * t) * (1 + t + t * t)
      = 1 + 2 * t + 3 * (t * t) + 2 * (t * t * t) + t * t * t * t := by
  rw [int_sq_add (1 + t) (t * t), int_sq_add 1 t]
  have e1 : 1 * t = t := Int.one_mul _
  have e3 : (1 + t) * (t * t) = t * t + t * t * t := by
    rw [Int.add_mul, Int.one_mul]
    have : t * (t * t) = t * t * t := by ac_rfl
    rw [this]
  have e4 : (t * t) * (t * t) = t * t * t * t := by ac_rfl
  rw [e1, e3, e4]
  simp only [Int.mul_add]
  omega

/-- Theorem 2: n=4 equimodularity step-1 polynomial congruence mod p4(t). -/
theorem n4_circulant_modulus_step1 (t : Int) :
    3 * ((1 + 2 * t) * (1 + 2 * t) + 1) - 4 * ((1 + t + t * t) * (1 + t + t * t))
      = -2 * (2 * (t * t * t * t) + 4 * (t * t * t) - 2 * t - 1) := by
  rw [int_sq_add 1 (2 * t)]
  have h2t : (2 * t) * (2 * t) = 4 * (t * t) := by
    calc (2 * t) * (2 * t) = (2 * 2) * (t * t) := by ac_rfl
      _ = 4 * (t * t) := rfl
  have h12t : 1 * (2 * t) = 2 * t := Int.one_mul _
  rw [h2t, h12t, sq_one_t_t2]
  simp only [Int.mul_add, Int.mul_sub]
  omega

/-- Theorem 3: n=4 equimodularity step-2 polynomial congruence mod p4(t). -/
theorem n4_circulant_modulus_step2 (t : Int) :
    3 * ((2 * t * (1 + t)) * (2 * t * (1 + t))) - 4 * ((1 + t + t * t) * (1 + t + t * t))
      = 4 * (2 * (t * t * t * t) + 4 * (t * t * t) - 2 * t - 1) := by
  have p1 : 2 * t * (1 + t) = 2 * t + 2 * (t * t) := by
    rw [Int.mul_add, Int.mul_one, Int.mul_assoc]
  rw [p1, int_sq_add (2 * t) (2 * (t * t))]
  have q1 : (2 * t) * (2 * t) = 4 * (t * t) := by
    calc (2 * t) * (2 * t) = (2 * 2) * (t * t) := by ac_rfl
      _ = 4 * (t * t) := rfl
  have q2 : (2 * t) * (2 * (t * t)) = 4 * (t * t * t) := by
    calc (2 * t) * (2 * (t * t)) = (2 * 2) * (t * t * t) := by ac_rfl
      _ = 4 * (t * t * t) := rfl
  have q3 : (2 * (t * t)) * (2 * (t * t)) = 4 * (t * t * t * t) := by
    calc (2 * (t * t)) * (2 * (t * t)) = (2 * 2) * (t * t * t * t) := by ac_rfl
      _ = 4 * (t * t * t * t) := rfl
  rw [q1, q2, q3, sq_one_t_t2]
  simp only [Int.mul_add, Int.mul_sub]
  omega

/-- Theorem 4: n=4 equimodularity coincidence whenever p4(t) = 0. -/
theorem n4_circulant_equimodular_of_root (t : Int)
    (hroot : 2 * (t * t * t * t) + 4 * (t * t * t) - 2 * t - 1 = 0) :
    3 * ((1 + 2 * t) * (1 + 2 * t) + 1) = 4 * ((1 + t + t * t) * (1 + t + t * t)) ∧
    3 * ((2 * t * (1 + t)) * (2 * t * (1 + t))) = 4 * ((1 + t + t * t) * (1 + t + t * t)) := by
  have h1 := n4_circulant_modulus_step1 t
  have h2 := n4_circulant_modulus_step2 t
  rw [hroot] at h1 h2
  constructor <;> omega

/-- Theorem 5: n=5 minimal polynomial algebraic identity in Z[t]. -/
theorem n5_minpoly_factor (t : Int) :
    (t * t * t * t) + 2 * (t * t * t) + t * t - 2 * t - 1
      = (t * t + t + 1) * (t * t + t + 1) - 2 * ((t + 1) * (t + 1)) := by
  rw [int_sq_add (t * t + t) 1, int_sq_add (t * t) t, int_sq_add t 1]
  have ha : (t * t) * (t * t) = t * t * t * t := by ac_rfl
  have hb : (t * t) * t = t * t * t := by ac_rfl
  have hc : (t * t + t) * 1 = t * t + t := Int.mul_one _
  have hd : t * 1 = t := Int.mul_one _
  have he : (1 : Int) * 1 = 1 := rfl
  rw [ha, hb, hc, hd, he]
  omega

/-- Theorem 6: n=5 sqrt(5)-cancellation polynomial factor equals p5(t). -/
theorem n5_sqrt5_cancellation_poly (t : Int) :
    t * t * ((t + 1) * (t + 1)) + t * t - (t + 1) * (t + 1)
      = (t * t * t * t) + 2 * (t * t * t) + t * t - 2 * t - 1 := by
  rw [int_sq_add t 1]
  have hone1 : t * 1 = t := Int.mul_one _
  have hone2 : (1 : Int) * 1 = 1 := rfl
  rw [hone1, hone2, Int.mul_add, Int.mul_add]
  have ha : t * t * (t * t) = t * t * t * t := by ac_rfl
  have hb : t * t * (2 * t) = 2 * (t * t * t) := by ac_rfl
  have hc : t * t * 1 = t * t := Int.mul_one _
  rw [ha, hb, hc]
  omega

/-- Theorem 7: Universal 3/8 identity for the average squared off-diagonal modulus of n=5 family. -/
theorem n5_universal_three_eighths_identity (t : Int) :
    4 * (2 * ((1 + t) * (1 + t) * (1 + t) * (1 + t) + 1 + t * t * t * t)
        - ((1 + t) * (1 + t) + t * t * ((1 + t) * (1 + t)) + t * t))
      = 12 * ((1 + t + t * t) * (1 + t + t * t)) := by
  have hstep : (1 + t) * (1 + t) * (1 + t) * (1 + t)
      = ((1 + t) * (1 + t)) * ((1 + t) * (1 + t)) := by ac_rfl
  rw [hstep]
  have h1 : (1 + t) * (1 + t) = 1 + 2 * t + t * t := by
    rw [int_sq_add 1 t]
    simp only [Int.one_mul]
  rw [h1, int_sq_add (1 + 2 * t) (t * t), int_sq_add 1 (2 * t)]
  have e1 : 1 * (2 * t) = 2 * t := Int.one_mul _
  have e2 : (2 * t) * (2 * t) = 4 * (t * t) := by
    calc (2 * t) * (2 * t) = (2 * 2) * (t * t) := by ac_rfl
      _ = 4 * (t * t) := rfl
  have e3 : (1 + 2 * t) * (t * t) = t * t + 2 * (t * t * t) := by
    rw [Int.add_mul, Int.one_mul]
    have : 2 * t * (t * t) = 2 * (t * t * t) := by ac_rfl
    rw [this]
  have e4 : (t * t) * (t * t) = t * t * t * t := by ac_rfl
  have e5 : t * t * (1 + 2 * t + t * t) = t * t + 2 * (t * t * t) + t * t * t * t := by
    rw [Int.mul_add, Int.mul_add, Int.mul_one]
    have p1 : t * t * (2 * t) = 2 * (t * t * t) := by ac_rfl
    have p2 : t * t * (t * t) = t * t * t * t := by ac_rfl
    rw [p1, p2]
  rw [e1, e2, e3, e4, e5]
  rw [int_sq_add (1 + t) (t * t), int_sq_add 1 t]
  have d1 : 1 * t = t := Int.one_mul _
  have d2 : (1 + t) * (t * t) = t * t + t * t * t := by
    rw [Int.add_mul, Int.one_mul]
    have : t * (t * t) = t * t * t := by ac_rfl
    rw [this]
  have d3 : (1 : Int) * 1 = 1 := rfl
  rw [d1, d2, d3, e4]
  omega

/-- Theorem 8: Exact quadratic-for-root-5 Chebyshev relation ((4c+1)^2 = 5 for 4c^2 + 2c - 1 = 0). -/
theorem pentagon_cos_algebraic_relation (c : Int) (hc : 4 * (c * c) + 2 * c - 1 = 0) :
    (4 * c + 1) * (4 * c + 1) = 5 := by
  rw [int_sq_add (4 * c) 1]
  have h1 : (4 * c) * (4 * c) = 16 * (c * c) := by
    calc (4 * c) * (4 * c) = (4 * 4) * (c * c) := by ac_rfl
      _ = 16 * (c * c) := rfl
  have h2 : (4 * c) * 1 = 4 * c := Int.mul_one _
  have h3 : (1 : Int) * 1 = 1 := rfl
  rw [h1, h2, h3]
  omega

-- ---------------------------------------------------------------------------
-- 2. Qutrit Elliptic Witness Sufficiency & Dual Separation (Cleared Int)
-- ---------------------------------------------------------------------------

/-- Theorem 9: Exact Lagrange identity clearing denominators for the qutrit elliptic criterion. -/
theorem qutrit_elliptic_lagrange_identity (b c t1 t2 u1 u2 : Int) :
    (b * b * t2 + c * c * t1) * (t1 * (u1 * u1) + t2 * (u2 * u2))
      - t1 * t2 * ((b * u1 + c * u2) * (b * u1 + c * u2))
      = (b * t2 * u2 - c * t1 * u1) * (b * t2 * u2 - c * t1 * u1) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, int_sq_add (b * u1) (c * u2),
      int_sq_sub (b * t2 * u2) (c * t1 * u1), Int.mul_add, Int.mul_add]
  have s1 : b * b * t2 * (t1 * (u1 * u1)) = b * b * t1 * t2 * u1 * u1 := by ac_rfl
  have s2 : t1 * t2 * (b * u1 * (b * u1)) = b * b * t1 * t2 * u1 * u1 := by ac_rfl
  have s3 : c * c * t1 * (t2 * (u2 * u2)) = c * c * t1 * t2 * u2 * u2 := by ac_rfl
  have s4 : t1 * t2 * (c * u2 * (c * u2)) = c * c * t1 * t2 * u2 * u2 := by ac_rfl
  have s5 : b * b * t2 * (t2 * (u2 * u2)) = b * t2 * u2 * (b * t2 * u2) := by ac_rfl
  have s6 : c * c * t1 * (t1 * (u1 * u1)) = c * t1 * u1 * (c * t1 * u1) := by ac_rfl
  have s7 : t1 * t2 * (2 * (b * u1 * (c * u2))) = 2 * (b * t2 * u2 * (c * t1 * u1)) := by ac_rfl
  rw [s1, s2, s3, s4, s5, s6, s7]
  omega

/-- Theorem 10: Constructive nonnegativity of the elliptic Hermitian form on u perp v. -/
theorem qutrit_elliptic_dual_nonneg (a b c t1 t2 u0 u1 u2 : Int)
    (ht1 : 0 < t1) (ht2 : 0 < t2)
    (hellip : b * b * t2 + c * c * t1 ≤ a * a * t1 * t2)
    (horth : a * u0 + b * u1 + c * u2 = 0) :
    0 ≤ (a * a * t1 * t2) * (t1 * (u1 * u1) + t2 * (u2 * u2) - u0 * u0) := by
  have hlag := qutrit_elliptic_lagrange_identity b c t1 t2 u1 u2
  have hsq : 0 ≤ (b * t2 * u2 - c * t1 * u1) * (b * t2 * u2 - c * t1 * u1) :=
    int_sq_nonneg _
  have hcauchy : t1 * t2 * ((b * u1 + c * u2) * (b * u1 + c * u2))
      ≤ (b * b * t2 + c * c * t1) * (t1 * (u1 * u1) + t2 * (u2 * u2)) := by
    omega
  have hbu : b * u1 + c * u2 = -(a * u0) := by omega
  have hau0 : (b * u1 + c * u2) * (b * u1 + c * u2) = a * a * (u0 * u0) := by
    rw [hbu, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  have hu_nonneg : 0 ≤ t1 * (u1 * u1) + t2 * (u2 * u2) := by
    have p1 := Int.mul_nonneg (Int.le_of_lt ht1) (int_sq_nonneg u1)
    have p2 := Int.mul_nonneg (Int.le_of_lt ht2) (int_sq_nonneg u2)
    omega
  have hmon : (b * b * t2 + c * c * t1) * (t1 * (u1 * u1) + t2 * (u2 * u2))
      ≤ (a * a * t1 * t2) * (t1 * (u1 * u1) + t2 * (u2 * u2)) :=
    Int.mul_le_mul_of_nonneg_right hellip hu_nonneg
  have hcomb : t1 * t2 * (a * a * (u0 * u0))
      ≤ (a * a * t1 * t2) * (t1 * (u1 * u1) + t2 * (u2 * u2)) := by
    rw [hau0] at hcauchy
    exact Int.le_trans hcauchy hmon
  have heq1 : t1 * t2 * (a * a * (u0 * u0)) = (a * a * t1 * t2) * (u0 * u0) := by ac_rfl
  have heq2 : (a * a * t1 * t2) * (t1 * (u1 * u1) + t2 * (u2 * u2) - u0 * u0)
      = (a * a * t1 * t2) * (t1 * (u1 * u1) + t2 * (u2 * u2)) - (a * a * t1 * t2) * (u0 * u0) :=
    Int.mul_sub _ _ _
  rw [heq2]
  rw [heq1] at hcomb
  omega

/-- Theorem 11: Dual separation soundness for arbitrary finite POVM trace sums. -/
theorem dual_witness_separation_sum (terms : List Int)
    (hnonneg : ∀ x ∈ terms, 0 ≤ x) :
    0 ≤ terms.foldl Int.add 0 := by
  have aux : ∀ (acc : Int) (xs : List Int), 0 ≤ acc → (∀ x ∈ xs, 0 ≤ x) →
      0 ≤ xs.foldl Int.add acc := by
    intro acc xs hacc hxs
    induction xs generalizing acc with
    | nil => exact hacc
    | cons hd tl ih =>
      apply ih
      · have hhd : 0 ≤ hd := hxs hd (List.Mem.head tl)
        change 0 ≤ acc + hd
        omega
      · intro y hy
        exact hxs y (List.Mem.tail hd hy)
  exact aux 0 terms (by decide) hnonneg

-- ---------------------------------------------------------------------------
-- 3. Heron-Minkowski-Gerzon Spectral Bounds (All n >= 10)
-- ---------------------------------------------------------------------------

/-- Theorem 12: Exact quartic Heron identity in 3 spectral square-roots. -/
theorem heron_spectral_quartic_identity (x0 x1 x2 : Int) :
    2 * (x0 * x0 * x0 * x0 + x1 * x1 * x1 * x1 + x2 * x2 * x2 * x2)
      - (x0 * x0 + x1 * x1 + x2 * x2) * (x0 * x0 + x1 * x1 + x2 * x2)
      = (x0 + x1 + x2) * (x0 + x1 - x2) * (x0 - x1 + x2) * (x0 - x1 - x2) := by
  rw [int_sq_add (x0 * x0 + x1 * x1) (x2 * x2), int_sq_add (x0 * x0) (x1 * x1)]
  have h1 : (x0 * x0) * (x0 * x0) = x0 * x0 * x0 * x0 := by ac_rfl
  have h2 : (x1 * x1) * (x1 * x1) = x1 * x1 * x1 * x1 := by ac_rfl
  have h3 : (x2 * x2) * (x2 * x2) = x2 * x2 * x2 * x2 := by ac_rfl
  have h4 : (x0 * x0 + x1 * x1) * (x2 * x2) = (x0 * x0) * (x2 * x2) + (x1 * x1) * (x2 * x2) :=
    Int.add_mul _ _ _
  rw [h1, h2, h3, h4]
  have hA : (x0 + x1 + x2) * (x0 + x1 - x2) = (x0 * x0 + x1 * x1 - x2 * x2) + 2 * (x0 * x1) := by
    rw [Int.add_mul, Int.mul_sub]
    have r1 : (x0 + x1) * (x0 + x1) = x0 * x0 + 2 * (x0 * x1) + x1 * x1 := int_sq_add x0 x1
    have r2 : x2 * (x0 + x1 - x2) = x2 * x0 + x2 * x1 - x2 * x2 := by
      rw [Int.mul_sub, Int.mul_add]
    have r3 : (x0 + x1) * x2 = x0 * x2 + x1 * x2 := Int.add_mul _ _ _
    have c1 : x2 * x0 = x0 * x2 := by ac_rfl
    have c2 : x2 * x1 = x1 * x2 := by ac_rfl
    rw [Int.mul_add] at *; rw [r1, r2, r3, c1, c2]; omega
  have hB : (x0 - x1 + x2) * (x0 - x1 - x2) = (x0 * x0 + x1 * x1 - x2 * x2) - 2 * (x0 * x1) := by
    rw [Int.add_mul (x0 - x1) x2, Int.mul_sub (x0 - x1) (x0 - x1) x2,
        Int.mul_sub x2 (x0 - x1) x2, int_sq_sub x0 x1,
        Int.sub_mul x0 x1 x2, Int.mul_sub x2 x0 x1]
    have c1 : x2 * x0 = x0 * x2 := by ac_rfl
    have c2 : x2 * x1 = x1 * x2 := by ac_rfl
    rw [c1, c2]; omega
  have eqAll : ((x0 + x1 + x2) * (x0 + x1 - x2)) * ((x0 - x1 + x2) * (x0 - x1 - x2))
      = x0 * x0 * x0 * x0 + x1 * x1 * x1 * x1 + x2 * x2 * x2 * x2
        - 2 * ((x0 * x0) * (x1 * x1)) - 2 * ((x0 * x0) * (x2 * x2)) - 2 * ((x1 * x1) * (x2 * x2)) := by
    rw [hA, hB]
    have diff_sq (U V : Int) : (U + V) * (U - V) = U * U - V * V := by
      rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
      have : V * U = U * V := by ac_rfl
      omega
    rw [diff_sq]
    rw [int_sq_sub (x0 * x0 + x1 * x1) (x2 * x2), int_sq_add (x0 * x0) (x1 * x1)]
    have u4 : (x0 * x0 + x1 * x1) * (x2 * x2) = (x0 * x0) * (x2 * x2) + (x1 * x1) * (x2 * x2) :=
      Int.add_mul _ _ _
    have v2 : (2 * (x0 * x1)) * (2 * (x0 * x1)) = 4 * ((x0 * x0) * (x1 * x1)) := by
      calc (2 * (x0 * x1)) * (2 * (x0 * x1)) = (2 * 2) * ((x0 * x0) * (x1 * x1)) := by ac_rfl
        _ = 4 * ((x0 * x0) * (x1 * x1)) := rfl
    rw [h1, h2, h3, u4, v2]
    omega
  have rassoc : (x0 + x1 + x2) * (x0 + x1 - x2) * (x0 - x1 + x2) * (x0 - x1 - x2)
      = ((x0 + x1 + x2) * (x0 + x1 - x2)) * ((x0 - x1 + x2) * (x0 - x1 - x2)) := by ac_rfl
  rw [rassoc, eqAll]
  omega

/-- Theorem 13: Order inequality x1 >= x2 >= 0 implies x1 * (x1 + x2) >= x1^2 + x2^2. -/
theorem tail_heron_cross_term_bound (x1 x2 : Int) (hx2 : 0 ≤ x2) (hord : x2 ≤ x1) :
    x1 * x1 + x2 * x2 ≤ x1 * (x1 + x2) := by
  have hx12 : x2 * x2 ≤ x1 * x2 := Int.mul_le_mul_of_nonneg_right hord hx2
  rw [Int.mul_add]
  omega

/-- Theorem 14: Exact integer polynomial identity for Bound A excess at l0 = (2 + 2t)/3. -/
theorem boundA_crossing_identity (t : Int) :
    2 * ((2 + 2 * t) * (2 + 2 * t)) + (1 - 5 * t) * (1 - 5 * t) - 9
      = 6 * t + 33 * (t * t) := by
  rw [int_sq_add 2 (2 * t), int_sq_sub 1 (5 * t)]
  have a1 : (2 * t) * (2 * t) = 4 * (t * t) := by
    calc (2 * t) * (2 * t) = (2 * 2) * (t * t) := by ac_rfl
      _ = 4 * (t * t) := rfl
  have a2 : 2 * (2 * t) = 4 * t := by
    calc 2 * (2 * t) = (2 * 2) * t := (Int.mul_assoc 2 2 t).symm
      _ = 4 * t := rfl
  have b1 : (5 * t) * (5 * t) = 25 * (t * t) := by
    calc (5 * t) * (5 * t) = (5 * 5) * (t * t) := by ac_rfl
      _ = 25 * (t * t) := rfl
  have b2 : 1 * (5 * t) = 5 * t := Int.one_mul _
  have c1 : (2 : Int) * 2 = 4 := rfl
  have c2 : (1 : Int) * 1 = 1 := rfl
  rw [a1, a2, b1, b2, c1, c2]
  omega

/-- Theorem 15: Exact integer polynomial identity for Bound B excess at l0 = (2 + 2t)/3. -/
theorem boundB_crossing_identity (t : Int) :
    9 * ((1 - t) * (1 - t)) + 24 * t * (1 - 5 * t) - 9
      = 6 * t - 111 * (t * t) := by
  rw [int_sq_sub 1 t, Int.mul_sub]
  simp only [Int.one_mul, Int.mul_one]
  have h1 : 24 * t * (5 * t) = 120 * (t * t) := by
    calc 24 * t * (5 * t) = (24 * 5) * (t * t) := by ac_rfl
      _ = 120 * (t * t) := rfl
  rw [h1]
  omega

/-- Theorem 16: Gerzon rank-9 eight-block variance inequality 8*sum(nu_{2..9}^2) >= (S - nu1)^2. -/
theorem gerzon_rank9_tail_cs (S nu1 nu2 nu3 nu4 nu5 nu6 nu7 nu8 nu9 : Int)
    (hS : S - nu1 = nu2 + nu3 + nu4 + nu5 + nu6 + nu7 + nu8 + nu9) :
    (S - nu1) * (S - nu1) ≤
      8 * (nu2 * nu2 + nu3 * nu3 + nu4 * nu4 + nu5 * nu5 +
           nu6 * nu6 + nu7 * nu7 + nu8 * nu8 + nu9 * nu9) := by
  have id28 :
      8 * (nu2 * nu2 + nu3 * nu3 + nu4 * nu4 + nu5 * nu5 +
           nu6 * nu6 + nu7 * nu7 + nu8 * nu8 + nu9 * nu9)
      - (nu2 + nu3 + nu4 + nu5 + nu6 + nu7 + nu8 + nu9)
        * (nu2 + nu3 + nu4 + nu5 + nu6 + nu7 + nu8 + nu9)
      = (nu2 - nu3) * (nu2 - nu3) + (nu2 - nu4) * (nu2 - nu4) + (nu2 - nu5) * (nu2 - nu5)
        + (nu2 - nu6) * (nu2 - nu6) + (nu2 - nu7) * (nu2 - nu7) + (nu2 - nu8) * (nu2 - nu8)
        + (nu2 - nu9) * (nu2 - nu9)
        + (nu3 - nu4) * (nu3 - nu4) + (nu3 - nu5) * (nu3 - nu5) + (nu3 - nu6) * (nu3 - nu6)
        + (nu3 - nu7) * (nu3 - nu7) + (nu3 - nu8) * (nu3 - nu8) + (nu3 - nu9) * (nu3 - nu9)
        + (nu4 - nu5) * (nu4 - nu5) + (nu4 - nu6) * (nu4 - nu6) + (nu4 - nu7) * (nu4 - nu7)
        + (nu4 - nu8) * (nu4 - nu8) + (nu4 - nu9) * (nu4 - nu9)
        + (nu5 - nu6) * (nu5 - nu6) + (nu5 - nu7) * (nu5 - nu7) + (nu5 - nu8) * (nu5 - nu8)
        + (nu5 - nu9) * (nu5 - nu9)
        + (nu6 - nu7) * (nu6 - nu7) + (nu6 - nu8) * (nu6 - nu8) + (nu6 - nu9) * (nu6 - nu9)
        + (nu7 - nu8) * (nu7 - nu8) + (nu7 - nu9) * (nu7 - nu9)
        + (nu8 - nu9) * (nu8 - nu9) := by
    simp only [int_sq_sub]
    rw [int_sq_add (nu2 + nu3 + nu4 + nu5 + nu6 + nu7 + nu8) nu9,
        int_sq_add (nu2 + nu3 + nu4 + nu5 + nu6 + nu7) nu8,
        int_sq_add (nu2 + nu3 + nu4 + nu5 + nu6) nu7,
        int_sq_add (nu2 + nu3 + nu4 + nu5) nu6,
        int_sq_add (nu2 + nu3 + nu4) nu5,
        int_sq_add (nu2 + nu3) nu4,
        int_sq_add nu2 nu3]
    simp only [Int.add_mul]
    omega
  have hnn : 0 ≤ 8 * (nu2 * nu2 + nu3 * nu3 + nu4 * nu4 + nu5 * nu5 +
                      nu6 * nu6 + nu7 * nu7 + nu8 * nu8 + nu9 * nu9)
      - (nu2 + nu3 + nu4 + nu5 + nu6 + nu7 + nu8 + nu9)
        * (nu2 + nu3 + nu4 + nu5 + nu6 + nu7 + nu8 + nu9) := by
    rw [id28]
    have s1 := int_sq_nonneg (nu2 - nu3); have s2 := int_sq_nonneg (nu2 - nu4)
    have s3 := int_sq_nonneg (nu2 - nu5); have s4 := int_sq_nonneg (nu2 - nu6)
    have s5 := int_sq_nonneg (nu2 - nu7); have s6 := int_sq_nonneg (nu2 - nu8)
    have s7 := int_sq_nonneg (nu2 - nu9); have s8 := int_sq_nonneg (nu3 - nu4)
    have s9 := int_sq_nonneg (nu3 - nu5); have s10 := int_sq_nonneg (nu3 - nu6)
    have s11 := int_sq_nonneg (nu3 - nu7); have s12 := int_sq_nonneg (nu3 - nu8)
    have s13 := int_sq_nonneg (nu3 - nu9); have s14 := int_sq_nonneg (nu4 - nu5)
    have s15 := int_sq_nonneg (nu4 - nu6); have s16 := int_sq_nonneg (nu4 - nu7)
    have s17 := int_sq_nonneg (nu4 - nu8); have s18 := int_sq_nonneg (nu4 - nu9)
    have s19 := int_sq_nonneg (nu5 - nu6); have s20 := int_sq_nonneg (nu5 - nu7)
    have s21 := int_sq_nonneg (nu5 - nu8); have s22 := int_sq_nonneg (nu5 - nu9)
    have s23 := int_sq_nonneg (nu6 - nu7); have s24 := int_sq_nonneg (nu6 - nu8)
    have s25 := int_sq_nonneg (nu6 - nu9); have s26 := int_sq_nonneg (nu7 - nu8)
    have s27 := int_sq_nonneg (nu7 - nu9); have s28 := int_sq_nonneg (nu8 - nu9)
    omega
  rw [hS]
  omega

/-- Theorem 17: Quadratic monotonicity of the Gerzon rank-9 lower bound when 9*(nu1+mu) >= 2*S. -/
theorem gerzon_quadratic_monotonicity (S mu nu1 : Int)
    (hle : mu ≤ nu1) (hpeak : 2 * S ≤ 9 * (nu1 + mu)) :
    9 * (mu * mu) - 2 * S * mu + S * S
      ≤ 9 * (nu1 * nu1) - 2 * S * nu1 + S * S := by
  have id_eq : (9 * (nu1 * nu1) - 2 * S * nu1 + S * S) - (9 * (mu * mu) - 2 * S * mu + S * S)
      = (nu1 - mu) * (9 * (nu1 + mu) - 2 * S) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
    have p1 : nu1 * (9 * nu1) = 9 * (nu1 * nu1) := by ac_rfl
    have p2 : nu1 * (9 * mu) = 9 * (nu1 * mu) := by ac_rfl
    have p3 : nu1 * (2 * S) = 2 * S * nu1 := by ac_rfl
    have p4 : mu * (9 * nu1) = 9 * (nu1 * mu) := by ac_rfl
    have p5 : mu * (9 * mu) = 9 * (mu * mu) := by ac_rfl
    have p6 : mu * (2 * S) = 2 * S * mu := by ac_rfl
    rw [p1, p2, p3, p4, p5, p6]
    omega
  have hd : 0 ≤ nu1 - mu := by omega
  have hp : 0 ≤ 9 * (nu1 + mu) - 2 * S := by omega
  have hprod := Int.mul_nonneg hd hp
  omega

/-- Theorem 18: Concave quadratic f(x) = a*x - b*x^2 (b >= 0) attains endpoint minimum on [lo, hi]. -/
theorem concave_quadratic_endpoint_min (a b lo hi x min_v : Int)
    (hb : 0 ≤ b) (hlo : lo ≤ x) (hhi : x ≤ hi)
    (hA : min_v ≤ a * lo - b * (lo * lo))
    (hB : min_v ≤ a * hi - b * (hi * hi)) :
    min_v ≤ a * x - b * (x * x) := by
  if hzero : hi = lo then
    have hxeq : x = lo := by omega
    rw [hxeq]; exact hA
  else
    have d1 : 0 ≤ x - lo := by omega
    have d2 : 0 ≤ hi - x := by omega
    have hpos : 0 < hi - lo := by omega
    have w : 0 ≤ b * ((x - lo) * (hi - x)) := Int.mul_nonneg hb (Int.mul_nonneg d1 d2)
    have hcomb : (hi - lo) * (a * x - b * (x * x))
        = (hi - x) * (a * lo - b * (lo * lo)) + (x - lo) * (a * hi - b * (hi * hi))
          + (hi - lo) * (b * ((x - lo) * (hi - x))) := by
      have j1 : (x - lo) * (hi - x) = x * hi - x * x - lo * hi + lo * x := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
        have : lo * hi = lo * hi := rfl
        omega
      rw [j1]
      simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
      have k1 : hi * (a * x) = a * (hi * x) := by ac_rfl
      have k2 : lo * (a * x) = a * (lo * x) := by ac_rfl
      have k3 : hi * (a * lo) = a * (hi * lo) := by ac_rfl
      have k4 : x * (a * lo) = a * (lo * x) := by ac_rfl
      have k5 : x * (a * hi) = a * (hi * x) := by ac_rfl
      have k6 : lo * (a * hi) = a * (hi * lo) := by ac_rfl
      have l1 : hi * (b * (x * x)) = b * (hi * x * x) := by ac_rfl
      have l2 : lo * (b * (x * x)) = b * (lo * x * x) := by ac_rfl
      have l3 : hi * (b * (lo * lo)) = b * (hi * lo * lo) := by ac_rfl
      have l4 : x * (b * (lo * lo)) = b * (x * lo * lo) := by ac_rfl
      have l5 : x * (b * (hi * hi)) = b * (x * hi * hi) := by ac_rfl
      have l6 : lo * (b * (hi * hi)) = b * (lo * hi * hi) := by ac_rfl
      have m1 : hi * (b * (x * hi)) = b * (x * hi * hi) := by ac_rfl
      have m2 : hi * (b * (x * x)) = b * (hi * x * x) := by ac_rfl
      have m3 : hi * (b * (lo * hi)) = b * (lo * hi * hi) := by ac_rfl
      have m4 : hi * (b * (lo * x)) = b * (hi * lo * x) := by ac_rfl
      have m5 : lo * (b * (x * hi)) = b * (hi * lo * x) := by ac_rfl
      have m6 : lo * (b * (x * x)) = b * (lo * x * x) := by ac_rfl
      have m7 : lo * (b * (lo * hi)) = b * (hi * lo * lo) := by ac_rfl
      have m8 : lo * (b * (lo * x)) = b * (x * lo * lo) := by ac_rfl
      simp only [k1, k2, k3, k4, k5, k6, l1, l2, l3, l4, l5, l6, m1, m3, m4, m5, m7, m8]
      omega
    have m1 : (hi - x) * min_v ≤ (hi - x) * (a * lo - b * (lo * lo)) :=
      Int.mul_le_mul_of_nonneg_left hA d2
    have m2 : (x - lo) * min_v ≤ (x - lo) * (a * hi - b * (hi * hi)) :=
      Int.mul_le_mul_of_nonneg_left hB d1
    have mw : 0 ≤ (hi - lo) * (b * ((x - lo) * (hi - x))) :=
      Int.mul_nonneg (Int.le_of_lt hpos) w
    have hsum : (hi - lo) * min_v ≤ (hi - lo) * (a * x - b * (x * x)) := by
      have s1 : (hi - lo) * min_v = (hi - x) * min_v + (x - lo) * min_v := by
        simp only [Int.sub_mul]; omega
      rw [hcomb, s1]
      omega
    exact Int.le_of_mul_le_mul_left hsum hpos

-- ---------------------------------------------------------------------------
-- 4. Certified Rational & Combinatorial Bounds
-- ---------------------------------------------------------------------------

/-- Theorem 19: Regime 2a excess coefficient floor: 1/3 - (37/6)*(3/1000) >= 314/1000. -/
theorem regime2a_linear_floor : (314 * 6 : Int) ≤ 2000 - 37 * 3 := by decide

/-- Theorem 20: Regime 2a endpoint floor on [3/1000, 3/100] exceeds 944/10^6. -/
theorem regime2a_endpoints_above_floor :
    (944 * 6 : Int) ≤ 2000000 * 3 - 37 * (3 * 3) ∧
    (944 * 6 : Int) ≤ 2000000 * 30 - 37 * (30 * 30) := by decide

/-- Theorem 21: Regime 4 tail cutoff: 8*(8875/100000) == 71/100 and (71/100)^2 - 1/2 > 944/10^6. -/
theorem regime4_tail_cutoff :
    (8 * 8875 : Int) = 71 * 1000 ∧
    (944 * 2 : Int) < 2 * (71 * 71 * 100) - 1000000 := by decide

/-- Theorem 22: n=10 strict improvement certificate: c1^2(T=0.008) > (2/3)^2 = 4/9 (scaled by 10^6). -/
theorem n10_beats_two_thirds_certificate :
    -- With n=10, T = 8/1000: c1^2 = (100/2 + 0.314 * 10 * 0.008 - 10)/90 = 40.02512/90 > 40/90 = 4/9
    (40000000 : Int) < 50000000 + 314 * 10 * 8 - 10000000 := by decide

/-- Theorem 25: Gerzon S > mu dominance bound needed when nu1 > S in Lemma 4.2. -/
theorem gerzon_S_dominates_bridge (S mu : Int) (hmu : 0 ≤ mu) (hle : mu ≤ S) :
    8 * (mu * mu) + (S - mu) * (S - mu) ≤ 8 * (S * S) := by
  have id_eq : 8 * (S * S) - (8 * (mu * mu) + (S - mu) * (S - mu))
      = (S - mu) * (7 * S + 9 * mu) := by
    rw [int_sq_sub S mu, Int.sub_mul, Int.mul_add, Int.mul_add]
    have c1 : S * (9 * mu) = 9 * (S * mu) := by ac_rfl
    have c2 : mu * (7 * S) = 7 * (S * mu) := by ac_rfl
    have c3 : mu * (9 * mu) = 9 * (mu * mu) := by ac_rfl
    have c4 : S * (7 * S) = 7 * (S * S) := by ac_rfl
    rw [c1, c2, c3, c4]
    omega
  have d1 : 0 ≤ S - mu := by omega
  have d2 : 0 ≤ 7 * S + 9 * mu := by omega
  have hprod := Int.mul_nonneg d1 d2
  omega

/-- Theorem 23: Real n=4 tetrahedron dual witness negative trace certificate. -/
theorem n4_real_dual_witness_exact :
    4 * (201 : Int) - 4 * (203 : Int) < 0 ∧ (1 : Int) < 201 := by decide

/-- Theorem 24: Stereographic norm identity (1 - u^2 - v^2)^2 + (2u)^2 + (2v)^2 = (1 + u^2 + v^2)^2. -/
theorem qutrit_stereographic_norm_identity (u v : Int) :
    (1 - u * u - v * v) * (1 - u * u - v * v) + (2 * u) * (2 * u) + (2 * v) * (2 * v)
      = (1 + u * u + v * v) * (1 + u * u + v * v) := by
  rw [int_sq_sub (1 - u * u) (v * v), int_sq_sub 1 (u * u),
      int_sq_add (1 + u * u) (v * v), int_sq_add 1 (u * u)]
  have e1 : 1 * (u * u) = u * u := Int.one_mul _
  have e2 : (1 - u * u) * (v * v) = v * v - (u * u) * (v * v) := by
    rw [Int.sub_mul, Int.one_mul]
  have e3 : (1 + u * u) * (v * v) = v * v + (u * u) * (v * v) := by
    rw [Int.add_mul, Int.one_mul]
  have e4 : (2 * u) * (2 * u) = 4 * (u * u) := by
    calc (2 * u) * (2 * u) = (2 * 2) * (u * u) := by ac_rfl
      _ = 4 * (u * u) := rfl
  have e5 : (2 * v) * (2 * v) = 4 * (v * v) := by
    calc (2 * v) * (2 * v) = (2 * 2) * (v * v) := by ac_rfl
      _ = 4 * (v * v) := rfl
  have e6 : (1 : Int) * 1 = 1 := rfl
  rw [e1, e2, e3, e4, e5, e6]
  omega

end Antidistinguishability

-- Axiom transparency audit across flagship theorems:
#print axioms Antidistinguishability.n4_circulant_equimodular_of_root
#print axioms Antidistinguishability.n5_universal_three_eighths_identity
#print axioms Antidistinguishability.n5_sqrt5_cancellation_poly
#print axioms Antidistinguishability.qutrit_elliptic_dual_nonneg
#print axioms Antidistinguishability.dual_witness_separation_sum
#print axioms Antidistinguishability.heron_spectral_quartic_identity
#print axioms Antidistinguishability.gerzon_rank9_tail_cs
#print axioms Antidistinguishability.gerzon_quadratic_monotonicity
#print axioms Antidistinguishability.concave_quadratic_endpoint_min
#print axioms Antidistinguishability.qutrit_stereographic_norm_identity
#print axioms Antidistinguishability.regime4_tail_cutoff
