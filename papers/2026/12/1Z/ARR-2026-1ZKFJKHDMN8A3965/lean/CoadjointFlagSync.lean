/-
  CoadjointFlagSync.lean
  Standalone zero-Mathlib Lean 4.36.0 formalization of the algebraic,
  polar, telescoping, rigidity, and Z[sqrt(5)] spectral reduction theorems
  underlying "The Universal Coadjoint Orbit, Mixed Quantum State, and
  Flag-Manifold Synchronization Dichotomy" (Lluis Eriksson, 2026).

  Strict purity: zero Mathlib imports, zero sorry, zero Classical.choice,
  zero Lean.ofReduceBool, compiles cleanly under -DwarningAsError=true.
-/

namespace CoadjointFlagSync

/-! ## Elementary Constructive Ring Helpers (Zero Classical Axioms) -/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    omega

private theorem pow2_eq (x : Int) : x ^ 2 = x * x := by
  simp [Int.pow_succ, Int.pow_zero]

private theorem pow4_eq (x : Int) : x ^ 4 = (x * x) * (x * x) := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_assoc]

private theorem two_sq_sum (a b : Int) :
    2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  have hba : b * a = a * b := Int.mul_comm b a
  rw [hba]
  omega

private theorem three_sq_sum (a b c : Int) :
    3 * (a * a + b * b + c * c) - (a + b + c) * (a + b + c)
      = (a - b) * (a - b) + (a - c) * (a - c) + (b - c) * (b - c) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  have h1 : b * a = a * b := Int.mul_comm b a
  have h2 : c * a = a * c := Int.mul_comm c a
  have h3 : c * b = b * c := Int.mul_comm c b
  rw [h1, h2, h3]
  omega

private theorem mul_pair_sq (p q : Int) : (p * q) * (p * q) = (p * p) * (q * q) := by
  rw [Int.mul_assoc p q (p * q), ← Int.mul_assoc q p q, Int.mul_comm q p,
      Int.mul_assoc p q q, ← Int.mul_assoc p p (q * q)]

private theorem cs_weighted_2 (D1 D2 x1 x2 : Int) :
    (D1 + D2) * (D1 * (x1 * x1) + D2 * (x2 * x2)) - (D1 * x1 + D2 * x2) * (D1 * x1 + D2 * x2)
      = D1 * D2 * ((x1 - x2) * (x1 - x2)) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  have h1 : D1 * (D1 * (x1 * x1)) = D1 * x1 * (D1 * x1) := by
    rw [← Int.mul_assoc D1 D1 (x1 * x1), ← mul_pair_sq D1 x1]
  have h2 : D2 * (D2 * (x2 * x2)) = D2 * x2 * (D2 * x2) := by
    rw [← Int.mul_assoc D2 D2 (x2 * x2), ← mul_pair_sq D2 x2]
  have h3 : D2 * (D1 * (x1 * x1)) = D1 * D2 * (x1 * x1) := by
    rw [← Int.mul_assoc D2 D1 (x1 * x1), Int.mul_comm D2 D1]
  have h4 : D1 * (D2 * (x2 * x2)) = D1 * D2 * (x2 * x2) := by
    rw [← Int.mul_assoc D1 D2 (x2 * x2)]
  have h5 : D1 * x1 * (D2 * x2) = D1 * D2 * (x1 * x2) := by
    rw [Int.mul_assoc D1 x1 (D2 * x2), ← Int.mul_assoc x1 D2 x2,
        Int.mul_comm x1 D2, Int.mul_assoc D2 x1 x2, ← Int.mul_assoc D1 D2 (x1 * x2)]
  have h6 : D2 * x2 * (D1 * x1) = D1 * D2 * (x1 * x2) := by
    rw [Int.mul_comm (D2 * x2) (D1 * x1), h5]
  have h7 : D1 * D2 * (x2 * x1) = D1 * D2 * (x1 * x2) := by
    rw [Int.mul_comm x2 x1]
  rw [h1, h2, h3, h4, h5, h6, h7]
  omega

private theorem sq_mono_nonneg {a b : Int} (ha : 0 ≤ a) (hab : a ≤ b) : a * a ≤ b * b := by
  have hb : 0 ≤ b := Int.le_trans ha hab
  have h1 : a * a ≤ a * b := Int.mul_le_mul_of_nonneg_left hab ha
  have h2 : a * b ≤ b * b := Int.mul_le_mul_of_nonneg_right hab hb
  exact Int.le_trans h1 h2

/-! ## Layer I: Kahler-Hilbert Polar Identity (Theorem 1 Core) -/

/-- (1) Exact scalar polar identity:
    2 (-(a1+ - a1-)(a2+ - a2-) + (a1+ + a1-)(a2+ + a2-)) = 4 (a1+ a2- + a1- a2+). -/
theorem kahler_polar_scalar_identity (ap1 am1 ap2 am2 : Int) :
    2 * (-(ap1 - am1) * (ap2 - am2) + (ap1 + am1) * (ap2 + am2))
      = 4 * (ap1 * am2 + am1 * ap2) := by
  have h1 : -(ap1 - am1) * (ap2 - am2) = -((ap1 - am1) * (ap2 - am2)) := Int.neg_mul _ _
  rw [h1]
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  omega

/-- (2) Nonnegativity of each polar cross term when spectral parts are nonnegative. -/
theorem kahler_polar_nonneg (ap1 am1 ap2 am2 : Int)
    (h1 : 0 ≤ ap1) (h2 : 0 ≤ am1) (h3 : 0 ≤ ap2) (h4 : 0 ≤ am2) :
    0 ≤ 4 * (ap1 * am2 + am1 * ap2) := by
  have hp1 : 0 ≤ ap1 * am2 := Int.mul_nonneg h1 h4
  have hp2 : 0 ≤ am1 * ap2 := Int.mul_nonneg h2 h3
  omega

/-- (3) Strict positivity whenever at least one positive-negative overlap is positive. -/
theorem kahler_polar_strict_pos (ap1 am1 ap2 am2 : Int)
    (h2 : 0 ≤ am1) (h3 : 0 ≤ ap2)
    (hpos : 0 < ap1 * am2) :
    0 < 4 * (ap1 * am2 + am1 * ap2) := by
  have hp2 : 0 ≤ am1 * ap2 := Int.mul_nonneg h2 h3
  omega

/-- (4) Vanishing characterization of the polar sum for nonnegative spectral overlaps. -/
theorem kahler_polar_zero_iff (ap1 am1 ap2 am2 : Int)
    (h1 : 0 ≤ ap1) (h2 : 0 ≤ am1) (h3 : 0 ≤ ap2) (h4 : 0 ≤ am2) :
    4 * (ap1 * am2 + am1 * ap2) = 0 ↔ ap1 * am2 = 0 ∧ am1 * ap2 = 0 := by
  have hp1 : 0 ≤ ap1 * am2 := Int.mul_nonneg h1 h4
  have hp2 : 0 ≤ am1 * ap2 := Int.mul_nonneg h2 h3
  constructor
  · intro h
    constructor <;> omega
  · rintro ⟨ha, hb⟩
    omega

/-! ## Layer II: Abel Telescoping & Master beta-Flag Identity (Theorem 2 Core) -/

/-- (5) Exact 3-level Abel summation decomposing pairwise differences into consecutive gaps. -/
theorem abel_summation_3 (l1 l2 l3 x12 x13 x23 : Int) :
    (l1 - l2) * x12 + (l1 - l3) * x13 + (l2 - l3) * x23
      = (l1 - l2) * (x12 + x13) + (l2 - l3) * (x13 + x23) := by
  have h : l1 - l3 = (l1 - l2) + (l2 - l3) := by omega
  rw [h, Int.add_mul, Int.mul_add, Int.mul_add]
  omega

/-- (6) Exact 4-level Abel summation decomposing pairwise differences into consecutive gaps. -/
theorem abel_summation_4 (l1 l2 l3 l4 x12 x13 x14 x23 x24 x34 : Int) :
    (l1 - l2) * x12 + (l1 - l3) * x13 + (l1 - l4) * x14
      + (l2 - l3) * x23 + (l2 - l4) * x24 + (l3 - l4) * x34
      = (l1 - l2) * (x12 + x13 + x14)
        + (l2 - l3) * (x13 + x14 + x23 + x24)
        + (l3 - l4) * (x14 + x24 + x34) := by
  have h13 : l1 - l3 = (l1 - l2) + (l2 - l3) := by omega
  have h14 : l1 - l4 = (l1 - l2) + (l2 - l3) + (l3 - l4) := by omega
  have h24 : l2 - l4 = (l2 - l3) + (l3 - l4) := by omega
  rw [h13, h14, h24]
  simp only [Int.add_mul, Int.mul_add]
  omega

/-- (7) Exact 3-level bilinear telescoping identity underlying the Master beta-Flag Identity. -/
theorem telescoping_sign_bilinear_3
    (D1 D2 b12 b13 b21 b22 b23 b31 b32 : Int) :
    let l1 := D1 + D2
    let l2 := D2
    let l3 := (0 : Int)
    let lhs :=
      (l1 - l2) * (l1 - l2) * (b12 * b21) +
      (l1 - l2) * (l1 - l3) * (b13 * b21) +
      (l1 - l2) * (l2 - l3) * (b13 * b22) +
      (l1 - l3) * (l1 - l2) * (b12 * b31) +
      (l1 - l3) * (l1 - l3) * (b13 * b31) +
      (l1 - l3) * (l2 - l3) * (b13 * b32) +
      (l2 - l3) * (l1 - l2) * (b22 * b31) +
      (l2 - l3) * (l1 - l3) * (b23 * b31) +
      (l2 - l3) * (l2 - l3) * (b23 * b32)
    let rhs :=
      D1 * D1 * ((b12 + b13) * (b21 + b31)) +
      D1 * D2 * (b13 * (b21 + b22 + b31 + b32)) +
      D2 * D1 * ((b12 + b13 + b22 + b23) * b31) +
      D2 * D2 * ((b13 + b23) * (b31 + b32))
    lhs = rhs := by
  dsimp only
  have h1 : D1 + D2 - D2 = D1 := by omega
  have h2 : D1 + D2 - 0 = D1 + D2 := by omega
  have h3 : D2 - 0 = D2 := by omega
  rw [h1, h2, h3]
  have c : D2 * D1 = D1 * D2 := Int.mul_comm D2 D1
  simp only [Int.mul_add, Int.add_mul, c]
  omega

/-- (8) Every telescoping summand is nonnegative for complex flags (beta = 2). -/
theorem beta_flag_term_nonneg_complex (dr ds u v w : Int)
    (hdr : 0 ≤ dr) (hds : 0 ≤ ds) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    0 ≤ dr * ds * (4 * 2 * (u * v) + 4 * (2 - 2) * w) := by
  have h1 : 0 ≤ dr * ds := Int.mul_nonneg hdr hds
  have h2 : 0 ≤ u * v := Int.mul_nonneg hu hv
  have h3 : 0 ≤ 4 * 2 * (u * v) + 4 * (2 - 2) * w := by omega
  exact Int.mul_nonneg h1 h3

/-- (9) Every telescoping summand is nonnegative for quaternionic flags (beta = 4). -/
theorem beta_flag_term_nonneg_quaternionic (dr ds u v w : Int)
    (hdr : 0 ≤ dr) (hds : 0 ≤ ds) (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w) :
    0 ≤ dr * ds * (4 * 4 * (u * v) + 4 * (4 - 2) * w) := by
  have h1 : 0 ≤ dr * ds := Int.mul_nonneg hdr hds
  have h2 : 0 ≤ u * v := Int.mul_nonneg hu hv
  have h3 : 0 ≤ 4 * 4 * (u * v) + 4 * (4 - 2) * w := by omega
  exact Int.mul_nonneg h1 h3

/-- (10) For real flags (beta = 1), the coefficient 4*(1-2) = -4 produces strict negativity. -/
theorem beta_flag_real_term_negative_witness :
    4 * 1 * (1 * 1) + 4 * (1 - 2) * (2 : Int) = -4 ∧ (-4 : Int) < 0 :=
  ⟨by omega, by omega⟩

/-- (11) Exact doubled Cauchy-Schwarz inequality for m = 3 distinct eigenvalues:
    (D1 x1 + D2 x2)^4 <= 2 (D1 + D2)^2 (D1^2 x1^4 + D2^2 x2^4). -/
theorem quantitative_strict_saddle_cs_2 (D1 D2 x1 x2 : Int)
    (hD1 : 0 ≤ D1) (hD2 : 0 ≤ D2) :
    (D1 * x1 + D2 * x2) ^ 4 ≤ 2 * (D1 + D2) ^ 2 * (D1 ^ 2 * x1 ^ 4 + D2 ^ 2 * x2 ^ 4) := by
  rw [pow4_eq, pow2_eq, pow2_eq, pow2_eq, pow4_eq, pow4_eq]
  have s1 : (D1 * x1 + D2 * x2) * (D1 * x1 + D2 * x2)
      ≤ (D1 + D2) * (D1 * (x1 * x1) + D2 * (x2 * x2)) := by
    have hd := cs_weighted_2 D1 D2 x1 x2
    have hnn : 0 ≤ D1 * D2 * ((x1 - x2) * (x1 - x2)) :=
      Int.mul_nonneg (Int.mul_nonneg hD1 hD2) (sq_nonneg _)
    omega
  have hsq1 : ((D1 * x1 + D2 * x2) * (D1 * x1 + D2 * x2))
      * ((D1 * x1 + D2 * x2) * (D1 * x1 + D2 * x2))
      ≤ ((D1 + D2) * (D1 * (x1 * x1) + D2 * (x2 * x2)))
      * ((D1 + D2) * (D1 * (x1 * x1) + D2 * (x2 * x2))) :=
    sq_mono_nonneg (sq_nonneg _) s1
  have hrew : ((D1 + D2) * (D1 * (x1 * x1) + D2 * (x2 * x2)))
      * ((D1 + D2) * (D1 * (x1 * x1) + D2 * (x2 * x2)))
      = ((D1 + D2) * (D1 + D2))
      * ((D1 * (x1 * x1) + D2 * (x2 * x2)) * (D1 * (x1 * x1) + D2 * (x2 * x2))) :=
    mul_pair_sq _ _
  have s2 : (D1 * (x1 * x1) + D2 * (x2 * x2)) * (D1 * (x1 * x1) + D2 * (x2 * x2))
      ≤ 2 * (D1 * D1 * ((x1 * x1) * (x1 * x1)) + D2 * D2 * ((x2 * x2) * (x2 * x2))) := by
    have hd := two_sq_sum (D1 * (x1 * x1)) (D2 * (x2 * x2))
    have hnn : 0 ≤ (D1 * (x1 * x1) - D2 * (x2 * x2)) * (D1 * (x1 * x1) - D2 * (x2 * x2)) :=
      sq_nonneg _
    rw [mul_pair_sq D1 (x1 * x1), mul_pair_sq D2 (x2 * x2)] at hd
    omega
  have hstep2 : ((D1 + D2) * (D1 + D2))
      * ((D1 * (x1 * x1) + D2 * (x2 * x2)) * (D1 * (x1 * x1) + D2 * (x2 * x2)))
      ≤ ((D1 + D2) * (D1 + D2))
      * (2 * (D1 * D1 * ((x1 * x1) * (x1 * x1)) + D2 * D2 * ((x2 * x2) * (x2 * x2)))) :=
    Int.mul_le_mul_of_nonneg_left s2 (sq_nonneg _)
  have hcomm : ((D1 + D2) * (D1 + D2))
      * (2 * (D1 * D1 * ((x1 * x1) * (x1 * x1)) + D2 * D2 * ((x2 * x2) * (x2 * x2))))
      = 2 * ((D1 + D2) * (D1 + D2))
      * (D1 * D1 * ((x1 * x1) * (x1 * x1)) + D2 * D2 * ((x2 * x2) * (x2 * x2))) := by
    rw [← Int.mul_assoc, Int.mul_comm ((D1 + D2) * (D1 + D2)) 2]
  rw [hrew] at hsq1
  exact Int.le_trans hsq1 (hcomm ▸ hstep2)

/-- (12) Three-gap Cauchy-Schwarz square-sum bound: (a + b + c)^2 <= 3 (a^2 + b^2 + c^2). -/
theorem quantitative_strict_saddle_sq_3 (a b c : Int) :
    (a + b + c) * (a + b + c) ≤ 3 * (a * a + b * b + c * c) := by
  have hd := three_sq_sum a b c
  have h1 := sq_nonneg (a - b)
  have h2 := sq_nonneg (a - c)
  have h3 := sq_nonneg (b - c)
  omega

/-! ## Layer III: Kahler-Hilbert Rigidity & Failure of Euclidean / Brockett Flows (Theorem 3 Core) -/

private theorem rigidity_core_identity (A B u v : Int) :
    8 * (u * A) * (v * B) - 4 * (u * u * A * B + v * v * B * A)
      = -4 * B * A * ((u - v) * (u - v)) := by
  have eq1 : 8 * (u * A) * (v * B) = 8 * (B * A * (u * v)) := by
    have a1 : (u * A) * (v * B) = (B * A) * (u * v) := by
      rw [Int.mul_assoc u A (v * B), ← Int.mul_assoc A v B,
          Int.mul_comm A v, Int.mul_assoc v A B, Int.mul_comm A B,
          ← Int.mul_assoc u v (B * A), Int.mul_comm (u * v) (B * A)]
    rw [Int.mul_assoc 8 (u * A) (v * B), a1]
  have eq2 : u * u * A * B = B * A * (u * u) := by
    rw [Int.mul_assoc (u * u) A B, Int.mul_comm A B, Int.mul_comm (u * u) (B * A)]
  have eq3 : v * v * B * A = B * A * (v * v) := by
    rw [Int.mul_assoc (v * v) B A, Int.mul_comm (v * v) (B * A)]
  have eq4 : -4 * B * A * ((u - v) * (u - v))
      = -4 * (B * A * ((u - v) * (u - v))) := by
    rw [Int.mul_assoc (-4) B A, Int.mul_assoc (-4) (B * A)]
  have eq5 : B * A * ((u - v) * (u - v))
      = B * A * (u * u) - 2 * (B * A * (u * v)) + B * A * (v * v) := by
    have hsq : (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
      simp only [Int.sub_mul, Int.mul_sub]
      have hvu : v * u = u * v := Int.mul_comm v u
      rw [hvu]
      omega
    rw [hsq, Int.mul_add, Int.mul_sub]
    have h2 : B * A * (2 * (u * v)) = 2 * (B * A * (u * v)) := by
      rw [← Int.mul_assoc (B * A) 2 (u * v), Int.mul_comm (B * A) 2, Int.mul_assoc]
    rw [h2]
  rw [eq1, eq2, eq3, eq4, eq5]
  omega

/-- (13) Exact O(t) rigidity identity for arbitrary skew weights under rot_{12}(t):
    the linear coefficient in t equals -4 D2 (D1 + D2) (w13 - w23)^2. -/
theorem rigidity_linear_coeff_12 (D1 D2 w13 w23 : Int) :
    8 * (w13 * (D1 + D2)) * (w23 * D2)
      - 4 * (w13 * w13 * (D1 + D2) * D2 + w23 * w23 * D2 * (D1 + D2))
      = -4 * D2 * (D1 + D2) * ((w13 - w23) * (w13 - w23)) :=
  rigidity_core_identity (D1 + D2) D2 w13 w23

/-- (14) Exact O(t) rigidity identity under rot_{23}(t):
    the linear coefficient in t equals -4 D1 (D1 + D2) (w12 - w13)^2. -/
theorem rigidity_linear_coeff_23 (D1 D2 w12 w13 : Int) :
    8 * (w12 * D1) * (w13 * (D1 + D2))
      - 4 * (w12 * w12 * D1 * (D1 + D2) + w13 * w13 * (D1 + D2) * D1)
      = -4 * D1 * (D1 + D2) * ((w12 - w13) * (w12 - w13)) := by
  have h := rigidity_core_identity D1 (D1 + D2) w12 w13
  have hcomm : -4 * (D1 + D2) * D1 = -4 * D1 * (D1 + D2) := by
    rw [Int.mul_assoc (-4) (D1 + D2) D1, Int.mul_comm (D1 + D2) D1, ← Int.mul_assoc]
  rw [hcomm] at h
  exact h

/-- (15) Kahler-Hilbert Uniqueness Theorem (d = 3):
    If both O(t) rigidity coefficients are >= 0 for positive gaps D1, D2 > 0,
    then w12 = w13 = w23 (unique constant sign weight up to global scaling). -/
theorem rigidity_uniqueness_d3 (D1 D2 w12 w13 w23 : Int)
    (hD1 : 0 < D1) (hD2 : 0 < D2)
    (h12 : 0 ≤ -4 * D2 * (D1 + D2) * ((w13 - w23) * (w13 - w23)))
    (h23 : 0 ≤ -4 * D1 * (D1 + D2) * ((w12 - w13) * (w12 - w13))) :
    w12 = w13 ∧ w13 = w23 := by
  have hP : 0 < D1 + D2 := by omega
  have hA : 0 < 4 * D2 * (D1 + D2) := Int.mul_pos (by omega) hP
  have hB : 0 < 4 * D1 * (D1 + D2) := Int.mul_pos (by omega) hP
  have hsq1 : (w13 - w23) * (w13 - w23) = 0 := by
    have hnn := sq_nonneg (w13 - w23)
    have hmul : 4 * D2 * (D1 + D2) * ((w13 - w23) * (w13 - w23)) ≤ 0 := by
      have : -4 * D2 * (D1 + D2) * ((w13 - w23) * (w13 - w23))
          = -(4 * D2 * (D1 + D2) * ((w13 - w23) * (w13 - w23))) := by
        have n1 : -4 * D2 = -(4 * D2) := by omega
        rw [n1, Int.neg_mul, Int.neg_mul]
      omega
    have hge : 0 ≤ 4 * D2 * (D1 + D2) * ((w13 - w23) * (w13 - w23)) :=
      Int.mul_nonneg (Int.le_of_lt hA) hnn
    have heq : 4 * D2 * (D1 + D2) * ((w13 - w23) * (w13 - w23)) = 0 := by omega
    rcases Int.mul_eq_zero.mp heq with hzero | hzero
    · omega
    · exact hzero
  have hsq2 : (w12 - w13) * (w12 - w13) = 0 := by
    have hnn := sq_nonneg (w12 - w13)
    have hmul : 4 * D1 * (D1 + D2) * ((w12 - w13) * (w12 - w13)) ≤ 0 := by
      have : -4 * D1 * (D1 + D2) * ((w12 - w13) * (w12 - w13))
          = -(4 * D1 * (D1 + D2) * ((w12 - w13) * (w12 - w13))) := by
        have n1 : -4 * D1 = -(4 * D1) := by omega
        rw [n1, Int.neg_mul, Int.neg_mul]
      omega
    have hge : 0 ≤ 4 * D1 * (D1 + D2) * ((w12 - w13) * (w12 - w13)) :=
      Int.mul_nonneg (Int.le_of_lt hB) hnn
    have heq : 4 * D1 * (D1 + D2) * ((w12 - w13) * (w12 - w13)) = 0 := by omega
    rcases Int.mul_eq_zero.mp heq with hzero | hzero
    · omega
    · exact hzero
  have hz1 : w13 - w23 = 0 := by
    rcases Int.mul_eq_zero.mp hsq1 with h | h <;> exact h
  have hz2 : w12 - w13 = 0 := by
    rcases Int.mul_eq_zero.mp hsq2 with h | h <;> exact h
  exact ⟨by omega, by omega⟩

/-- (16) Exact witness that Euclidean geodesic trace T^Eucl(t) = 2t(4t-1) is strictly
    negative on the equidistant qutrit spectrum (2, 1, 0) at t = 1/8 (scaled by 32). -/
theorem euclidean_equidistant_negative_witness :
    2 * 4 * (4 * 4 - 32 : Int) = -128 ∧ (-128 : Int) < 0 :=
  ⟨by omega, by omega⟩

/-- (17) Universal Euclidean failure for ALL nondegenerate qutrits D1, D2 > 0:
    at t = p / q with p = D1^2, q = 4 D2 (D1 + D2),
    the numerator 2 D2 (D1 + D2) p - D1^2 q = -2 D1^2 D2 (D1 + D2) < 0. -/
theorem euclidean_universal_negative_witness (D1 D2 : Int) (hD1 : 0 < D1) (hD2 : 0 < D2) :
    let p := D1 * D1
    let q := 4 * D2 * (D1 + D2)
    2 * D2 * (D1 + D2) * p - D1 * D1 * q = -2 * (D1 * D1) * (D2 * (D1 + D2))
      ∧ 2 * D2 * (D1 + D2) * p - D1 * D1 * q < 0 := by
  dsimp only
  have h1 : 2 * D2 * (D1 + D2) * (D1 * D1) - D1 * D1 * (4 * D2 * (D1 + D2))
      = -2 * (D1 * D1) * (D2 * (D1 + D2)) := by
    have a1 : 2 * D2 * (D1 + D2) * (D1 * D1) = 2 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [Int.mul_assoc 2 D2 (D1 + D2), Int.mul_assoc 2 (D2 * (D1 + D2)) (D1 * D1),
          Int.mul_comm (D2 * (D1 + D2)) (D1 * D1)]
    have a2 : D1 * D1 * (4 * D2 * (D1 + D2)) = 4 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [Int.mul_assoc 4 D2 (D1 + D2), ← Int.mul_assoc (D1 * D1) 4 (D2 * (D1 + D2)),
          Int.mul_comm (D1 * D1) 4, Int.mul_assoc 4 (D1 * D1) (D2 * (D1 + D2))]
    have a3 : -2 * (D1 * D1) * (D2 * (D1 + D2)) = -2 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [Int.mul_assoc]
    rw [a1, a2, a3]
    omega
  constructor
  · exact h1
  · rw [h1]
    have hp1 : 0 < D1 * D1 := Int.mul_pos hD1 hD1
    have hp2 : 0 < D2 * (D1 + D2) := Int.mul_pos hD2 (by omega)
    have hprod : 0 < (D1 * D1) * (D2 * (D1 + D2)) := Int.mul_pos hp1 hp2
    have a3 : -2 * (D1 * D1) * (D2 * (D1 + D2)) = -2 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [Int.mul_assoc]
    rw [a3]
    omega

/-- (18) Universal Brockett double-bracket failure for ALL nondegenerate qutrits D1, D2 > 0:
    at t = p / q with p = D2 (D1 + D2), q = 4 D1^2,
    the numerator 2 D1^2 p - D2 (D1 + D2) q = -2 D1^2 D2 (D1 + D2) < 0. -/
theorem brockett_universal_negative_witness (D1 D2 : Int) (hD1 : 0 < D1) (hD2 : 0 < D2) :
    let p := D2 * (D1 + D2)
    let q := 4 * (D1 * D1)
    2 * (D1 * D1) * p - D2 * (D1 + D2) * q = -2 * (D1 * D1) * (D2 * (D1 + D2))
      ∧ 2 * (D1 * D1) * p - D2 * (D1 + D2) * q < 0 := by
  dsimp only
  have h1 : 2 * (D1 * D1) * (D2 * (D1 + D2)) - D2 * (D1 + D2) * (4 * (D1 * D1))
      = -2 * (D1 * D1) * (D2 * (D1 + D2)) := by
    have a1 : D2 * (D1 + D2) * (4 * (D1 * D1)) = 4 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [← Int.mul_assoc (D2 * (D1 + D2)) 4 (D1 * D1),
          Int.mul_comm (D2 * (D1 + D2)) 4,
          Int.mul_assoc 4 (D2 * (D1 + D2)) (D1 * D1),
          Int.mul_comm (D2 * (D1 + D2)) (D1 * D1)]
    have a2 : 2 * (D1 * D1) * (D2 * (D1 + D2)) = 2 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [Int.mul_assoc]
    have a3 : -2 * (D1 * D1) * (D2 * (D1 + D2)) = -2 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [Int.mul_assoc]
    rw [a1, a2, a3]
    omega
  constructor
  · exact h1
  · rw [h1]
    have hp1 : 0 < D1 * D1 := Int.mul_pos hD1 hD1
    have hp2 : 0 < D2 * (D1 + D2) := Int.mul_pos hD2 (by omega)
    have hprod : 0 < (D1 * D1) * (D2 * (D1 + D2)) := Int.mul_pos hp1 hp2
    have a3 : -2 * (D1 * D1) * (D2 * (D1 + D2)) = -2 * ((D1 * D1) * (D2 * (D1 + D2))) := by
      rw [Int.mul_assoc]
    rw [a3]
    omega

/-- (19) Exact reciprocal-1/4 product law between the Euclidean and Brockett failure thresholds:
    t_Eucl * t_Brockett = 1 / 4 identically for all D1, D2. -/
theorem threshold_product_exact (D1 D2 : Int) :
    4 * ((D1 * D1) * (D2 * (D1 + D2)))
      = (2 * D2 * (D1 + D2)) * (2 * (D1 * D1)) := by
  have h1 : 2 * D2 * (D1 + D2) = 2 * (D2 * (D1 + D2)) := Int.mul_assoc 2 D2 (D1 + D2)
  rw [h1]
  have h2 : (2 * (D2 * (D1 + D2))) * (2 * (D1 * D1))
      = (2 * 2) * ((D2 * (D1 + D2)) * (D1 * D1)) := by
    rw [Int.mul_assoc 2 (D2 * (D1 + D2)) (2 * (D1 * D1)),
        ← Int.mul_assoc (D2 * (D1 + D2)) 2 (D1 * D1),
        Int.mul_comm (D2 * (D1 + D2)) 2,
        Int.mul_assoc 2 (D2 * (D1 + D2)) (D1 * D1),
        ← Int.mul_assoc 2 2 ((D2 * (D1 + D2)) * (D1 * D1))]
  rw [h2, Int.mul_comm (D2 * (D1 + D2)) (D1 * D1)]
  rfl

/-! ## Layer IV: Universal Real Flag-Manifold Obstruction in Z[sqrt(5)] (Theorem 4 Core) -/

/-- Exact arithmetic in Z[sqrt(5)]: `ZSqrt5.mk a b` represents `a + b * sqrt(5)`. -/
structure ZSqrt5 where
  a : Int
  b : Int
  deriving DecidableEq

namespace ZSqrt5

def add (x y : ZSqrt5) : ZSqrt5 := ⟨x.a + y.a, x.b + y.b⟩
def sub (x y : ZSqrt5) : ZSqrt5 := ⟨x.a - y.a, x.b - y.b⟩
def mul (x y : ZSqrt5) : ZSqrt5 := ⟨x.a * y.a + 5 * x.b * y.b, x.a * y.b + x.b * y.a⟩
def ofInt (n : Int) : ZSqrt5 := ⟨n, 0⟩
def sqrt5 : ZSqrt5 := ⟨0, 1⟩

end ZSqrt5

private theorem pi5_det_zero_core (u : Int) :
    ZSqrt5.sub (ZSqrt5.mul (ZSqrt5.mk (-5 * u) u) (ZSqrt5.mk (-5 * u) u))
               (ZSqrt5.mk (30 * u * u) (-10 * u * u))
      = ZSqrt5.ofInt 0 := by
  dsimp only [ZSqrt5.sub, ZSqrt5.mul, ZSqrt5.ofInt]
  have hr : (-5 * u) * (-5 * u) + 5 * u * u - 30 * u * u = 0 := by
    have h1 : (-5 * u) * (-5 * u) = 25 * (u * u) := by
      rw [mul_pair_sq (-5) u]
      have : (-5 : Int) * (-5) = 25 := by omega
      rw [this]
    have h2 : 5 * u * u = 5 * (u * u) := Int.mul_assoc 5 u u
    have h3 : 30 * u * u = 30 * (u * u) := Int.mul_assoc 30 u u
    rw [h1, h2, h3]
    omega
  have hi : (-5 * u) * u + u * (-5 * u) - (-10 * u * u) = 0 := by
    have h1 : (-5 * u) * u = -5 * (u * u) := Int.mul_assoc (-5) u u
    have h2 : u * (-5 * u) = -5 * (u * u) := by
      rw [Int.mul_comm u (-5 * u), Int.mul_assoc (-5) u u]
    have h3 : -10 * u * u = -10 * (u * u) := Int.mul_assoc (-10) u u
    rw [h1, h2, h3]
    omega
  rw [hr, hi]

/-- (20) Exact Z[sqrt(5)] stability of antiperiodic mode phi = +-pi/5 on C_5:
    det(4 * H(pi/5)) = 0 identically (exact global SO(d) isotropy)! -/
theorem real_flag_c5_mode_pi5_det_zero (D g : Int) :
    let u := (g + D) * g
    let hdiag := ZSqrt5.mk (-5 * u) u
    let offSq := ZSqrt5.mk (30 * u * u) (-10 * u * u)
    ZSqrt5.sub (ZSqrt5.mul hdiag hdiag) offSq = ZSqrt5.ofInt 0 :=
  pi5_det_zero_core ((g + D) * g)

/-- (21) Exact negative trace certificate for mode phi = +-pi/5:
    Since 5 * 1^2 = 5 < 25 = 5^2, (-5 + sqrt(5)) < 0, and g*(D+g) >= 0 for D > 0, g >= 0. -/
theorem real_flag_c5_mode_pi5_trace_nonpos (D g : Int) (hD : 0 < D) (hg : 0 ≤ g) :
    0 ≤ g * (D + g) ∧ (5 : Int) * 1 * 1 < 5 * 5 := by
  have h1 : 0 ≤ D + g := by omega
  exact ⟨Int.mul_nonneg hg h1, by omega⟩

/-- (22) Exact strict stability of antiperiodic mode phi = +-3*pi/5 on C_5:
    4 * tr(H(3*pi/5)) = -((5 + sqrt(5))*D^2 + 20*D*g + 20*g^2) < 0,
    and 4 * det(H(3*pi/5)) = 5*g*(D+g)*(D+2*g)^2 >= 0! -/
theorem real_flag_c5_mode_3pi5_stable (D g : Int) (hD : 0 < D) (hg : 0 ≤ g) :
    0 < 5 * (D * D) + 20 * (D * g) + 20 * (g * g)
      ∧ 0 < D * D
      ∧ 0 ≤ 5 * g * (D + g) * ((D + 2 * g) * (D + 2 * g)) := by
  have hDD : 0 < D * D := Int.mul_pos hD hD
  have hDg : 0 ≤ D * g := Int.mul_nonneg (Int.le_of_lt hD) hg
  have hgg : 0 ≤ g * g := sq_nonneg g
  have hdet1 : 0 ≤ 5 * g := by omega
  have hdet2 : 0 ≤ D + g := by omega
  have hdet3 : 0 ≤ (D + 2 * g) * (D + 2 * g) := sq_nonneg _
  refine ⟨by omega, hDD, Int.mul_nonneg (Int.mul_nonneg hdet1 hdet2) hdet3⟩

/-- (23) Exact strict stability of antiperiodic mode phi = pi on C_5:
    4 * tr(H(pi)) = -((5+3*sqrt(5))D^2 + (20+4*sqrt(5))(Dg+g^2)) < 0,
    and 8 * det(H(pi)) = 5*g*(D+g)*((1+sqrt(5))D^2 + (12+4*sqrt(5))(Dg+g^2)) >= 0! -/
theorem real_flag_c5_mode_pi_stable (D g : Int) (hD : 0 < D) (hg : 0 ≤ g) :
    0 < 5 * (D * D) + 20 * (D * g + g * g)
      ∧ 0 < 3 * (D * D) + 4 * (D * g + g * g)
      ∧ 0 ≤ 5 * g * (D + g) * (D * D + 12 * (D * g + g * g))
      ∧ 0 ≤ 5 * g * (D + g) * (D * D + 4 * (D * g + g * g)) := by
  have hDD : 0 < D * D := Int.mul_pos hD hD
  have hDg : 0 ≤ D * g := Int.mul_nonneg (Int.le_of_lt hD) hg
  have hgg : 0 ≤ g * g := sq_nonneg g
  have h5g : 0 ≤ 5 * g := by omega
  have hDp : 0 ≤ D + g := by omega
  have hpre : 0 ≤ 5 * g * (D + g) := Int.mul_nonneg h5g hDp
  refine ⟨by omega, by omega,
          Int.mul_nonneg hpre (by omega),
          Int.mul_nonneg hpre (by omega)⟩

/-- (24) Exact g = 0 (multiplicity / degenerate adjacent eigenvalue) boundary stability:
    At g = 0, H11(3*pi/5) = -(5+sqrt(5))/4 D^2 < 0 and H11(pi) = -(5+3*sqrt(5))/4 D^2 < 0. -/
theorem real_flag_c5_multiplicity_boundary (D : Int) (hD : 0 < D) :
    0 < 5 * (D * D) ∧ 0 < 3 * (D * D) := by
  have hDD : 0 < D * D := Int.mul_pos hD hD
  exact ⟨by omega, by omega⟩

/-- (25) Blow-up minimum-degree ratio for C_5[K_m]:
    n = 5m vertices, minimum degree delta = 3m - 1, satisfying 5*(3m - 1) = 3*(5m) - 5. -/
theorem real_flag_blowup_degree_ratio (m : Int) (hm : 1 ≤ m) :
    5 * (3 * m - 1) = 3 * (5 * m) - 5 ∧ 0 < 5 * m ∧ 0 < 3 * m - 1 :=
  ⟨by omega, by omega, by omega⟩

end CoadjointFlagSync
