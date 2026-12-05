/-
  DenseClusteringDyadicV3.lean
  Standalone Mathlib-free Lean 4.36.0 formalization for AIRR record
  ARR-2026-31ED4MTKC18JPSDE v3:
    "Elementary Dyadic Norm-Boost, Quantitative Finite-Time Spectral Gap
     Stability, and Sharp Counterexamples for the Dense-Family Transfer-Operator
     Clustering Criterion"

  Zero external dependencies, zero sorry, zero native_decide, zero custom axioms.
-/

namespace DenseClusteringDyadicV3

/-! ### Section 1: Abstract Vacuum-Projection Algebra & Connected Correlator Identity -/

/-- Exact 2×2 matrix representation over Int for concrete operator/counterexample proofs. -/
structure Mat2 where
  a11 : Int
  a12 : Int
  a21 : Int
  a22 : Int
  deriving DecidableEq

def Mat2.mul (A B : Mat2) : Mat2 :=
  ⟨A.a11 * B.a11 + A.a12 * B.a21, A.a11 * B.a12 + A.a12 * B.a22,
   A.a21 * B.a11 + A.a22 * B.a21, A.a21 * B.a12 + A.a22 * B.a22⟩

def Mat2.sub (A B : Mat2) : Mat2 :=
  ⟨A.a11 - B.a11, A.a12 - B.a12, A.a21 - B.a21, A.a22 - B.a22⟩

def Mat2.smul (c : Int) (A : Mat2) : Mat2 :=
  ⟨c * A.a11, c * A.a12, c * A.a21, c * A.a22⟩

def Mat2.id : Mat2 := ⟨1, 0, 0, 1⟩

def Mat2.pow : Mat2 → Nat → Mat2
  | _, 0 => Mat2.id
  | A, n + 1 => Mat2.mul (Mat2.pow A n) A

def Mat2.apply (A : Mat2) (v1 v2 : Int) : Int × Int :=
  (A.a11 * v1 + A.a12 * v2, A.a21 * v1 + A.a22 * v2)

def dot2 (u v : Int × Int) : Int := u.1 * v.1 + u.2 * v.2

def normSq2 (v : Int × Int) : Int := dot2 v v

/-- Theorem 1.1: Abstract vacuum-projection power identity for arbitrary n ∈ ℕ.
    In any associative ring/algebra (modeled abstractly via an arbitrary type α with
    multiplication, subtraction, and transfer data T*P = P, P*T = P, P*P = P),
    setting S = T - P yields S^{n+1} = T^{n+1} - P for every n ≥ 0. -/
theorem vacuum_projection_power_identity
    {α : Type} (mul sub : α → α → α)
    (T P : α)
    (h_dist_r : ∀ x y z, mul (sub x y) z = sub (mul x z) (mul y z))
    (h_dist_l : ∀ x y z, mul x (sub y z) = sub (mul x y) (mul x z))
    (h_sub_sub : ∀ x y z, sub (sub x y) (sub z z) = sub x y)
    (h_assoc : ∀ x y z, mul (mul x y) z = mul x (mul y z))
    (hTP : mul T P = P) (hPT : mul P T = P) (hPP : mul P P = P) :
    let pow : α → Nat → α := fun A n => Nat.rec A (fun _ acc => mul acc A) n
    ∀ n : Nat, pow (sub T P) n = sub (pow T n) P := by
  intro pow n
  induction n with
  | zero => rfl
  | succ k ih =>
    change mul (pow (sub T P) k) (sub T P) = sub (mul (pow T k) T) P
    rw [ih, h_dist_r, h_dist_l, h_dist_l, hPT, hPP]
    have hpowTP : ∀ m : Nat, mul (pow T m) P = P := by
      intro m
      induction m with
      | zero => exact hTP
      | succ j ihj =>
        change mul (mul (pow T j) T) P = P
        rw [h_assoc, hTP, ihj]
    rw [hpowTP k]
    exact h_sub_sub (mul (pow T k) T) P P

/-- Theorem 1.2: Connected two-point correlator identity and even-time norm-squared identity
    for symmetric matrices (cleared over Int):
    if A is symmetric (a12 = a21), then ⟨v, A^2 v⟩ = ‖A v‖^2 for all v ∈ Int². -/
theorem symmetric_even_time_norm_sq (A : Mat2) (hsym : A.a12 = A.a21) (v1 v2 : Int) :
    dot2 (v1, v2) (Mat2.apply (Mat2.mul A A) v1 v2) = normSq2 (Mat2.apply A v1 v2) := by
  simp only [dot2, normSq2, Mat2.apply, Mat2.mul, hsym]
  grind

/-- Theorem 2.3: Scalar Int triangle and nonneg-scaling inequalities modeling
    linear subspace closure of D_{r,ψ}(S) constants (for any nonnegative bounds Cu, Cv ≥ 0
    and scalar s ≥ 0, w ≤ u + v implies w ≤ (Cu + Cv)*p with 0 ≤ Cu + Cv, and s*u ≤ (s*Cu)*p with 0 ≤ s*Cu). -/
theorem decay_domain_subspace_closure
    (u v w p Cu Cv s : Int)
    (hCu : 0 ≤ Cu) (hCv : 0 ≤ Cv) (hs : 0 ≤ s)
    (htri : w ≤ u + v) (hu : u ≤ Cu * p) (hv : v ≤ Cv * p) :
    (w ≤ (Cu + Cv) * p) ∧ (s * u ≤ (s * Cu) * p) ∧ (0 ≤ Cu + Cv) ∧ (0 ≤ s * Cu) := by
  refine ⟨?_, ?_, by omega, Int.mul_nonneg hs hCu⟩
  · have : (Cu + Cv) * p = Cu * p + Cv * p := by grind
    omega
  · have hmul : s * u ≤ s * (Cu * p) := Int.mul_le_mul_of_nonneg_left hu hs
    have hassoc : s * (Cu * p) = (s * Cu) * p := by grind
    omega

/-! ### Section 2: Elementary Dyadic Norm-Boost & Bernoulli Prefactor Elimination -/

/-- Helper: integer power non-negativity. -/
theorem int_pow_nonneg (x : Int) (hx : 0 ≤ x) (n : Nat) : 0 ≤ x ^ n := by
  induction n with
  | zero => rw [Int.pow_zero]; omega
  | succ k ih =>
    rw [Int.pow_succ]
    exact Int.mul_nonneg ih hx

/-- Helper: integer power positivity. -/
theorem int_pow_pos (x : Int) (hx : 0 < x) (n : Nat) : 0 < x ^ n := by
  induction n with
  | zero => rw [Int.pow_zero]; omega
  | succ k ih =>
    rw [Int.pow_succ]
    exact Int.mul_pos ih hx

/-- Helper: monotonicity of non-negative integer powers. -/
theorem int_pow_le_pow (a b : Int) (ha : 0 ≤ a) (hab : a ≤ b) (n : Nat) : a ^ n ≤ b ^ n := by
  induction n with
  | zero => rw [Int.pow_zero, Int.pow_zero]; omega
  | succ k ih =>
    rw [Int.pow_succ, Int.pow_succ]
    have h1 : a ^ k * a ≤ b ^ k * a := Int.mul_le_mul_of_nonneg_right ih ha
    have hb_pow : 0 ≤ b ^ k := int_pow_nonneg b (by omega) k
    have h2 : b ^ k * a ≤ b ^ k * b := Int.mul_le_mul_of_nonneg_left hab hb_pow
    omega

/-- Helper: power of product over Int. -/
theorem int_mul_pow (x y : Int) (n : Nat) : (x * y) ^ n = x ^ n * y ^ n := by
  induction n with
  | zero => rw [Int.pow_zero, Int.pow_zero, Int.pow_zero]; omega
  | succ k ih =>
    rw [Int.pow_succ, Int.pow_succ, Int.pow_succ, ih]
    grind

/-- Theorem 3.1a: Log-convexity implies monotonicity of (a(n)/a(0))^(1/n) for all n ≥ 1
    in exact cleared integer form a(n)^(n+1) ≤ a(0) * a(n+1)^n. -/
theorem log_convex_ratio_monotone
    (a : Nat → Int)
    (hpos : ∀ m, 0 < a m)
    (hconv : ∀ m, 1 ≤ m → a m * a m ≤ a (m - 1) * a (m + 1)) :
    ∀ n : Nat, 1 ≤ n → a n ^ (n + 1) ≤ a 0 * a (n + 1) ^ n := by
  intro n hn
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero =>
      have h1 : a 1 * a 1 ≤ a 0 * a 2 := hconv 1 (by omega)
      rw [Int.pow_succ, Int.pow_succ, Int.pow_zero]
      have ha1 : a 1 ^ 1 = a 1 := by rw [Int.pow_succ, Int.pow_zero]; omega
      have ha2 : a 2 ^ 1 = a 2 := by rw [Int.pow_succ, Int.pow_zero]; omega
      have hpow1 : (1 : Int) * a 1 = a 1 := by omega
      rw [hpow1, ha2]
      exact h1
    | succ j =>
      let m := j + 1
      have hm_ge : 1 ≤ m := by omega
      have ih_m : a m ^ (m + 1) ≤ a 0 * a (m + 1) ^ m := ih hm_ge
      have hconv_step : a (m + 1) * a (m + 1) ≤ a m * a (m + 2) := hconv (m + 1) (by omega)
      have hsq_nn : 0 ≤ a (m + 1) * a (m + 1) := Int.mul_nonneg (by have := hpos (m + 1); omega) (by have := hpos (m + 1); omega)
      have hpow_conv : (a (m + 1) * a (m + 1)) ^ (m + 1) ≤ (a m * a (m + 2)) ^ (m + 1) :=
        int_pow_le_pow (a (m + 1) * a (m + 1)) (a m * a (m + 2)) hsq_nn hconv_step (m + 1)
      rw [int_mul_pow, int_mul_pow] at hpow_conv
      have hAm2_pos : 0 ≤ a (m + 2) ^ (m + 1) := int_pow_nonneg (a (m + 2)) (by have := hpos (m + 2); omega) (m + 1)
      have hmul_rhs : a m ^ (m + 1) * a (m + 2) ^ (m + 1) ≤ (a 0 * a (m + 1) ^ m) * a (m + 2) ^ (m + 1) :=
        Int.mul_le_mul_of_nonneg_right ih_m hAm2_pos
      have hchain : a (m + 1) ^ (m + 1) * a (m + 1) ^ (m + 1) ≤ (a 0 * a (m + 1) ^ m) * a (m + 2) ^ (m + 1) :=
        Int.le_trans hpow_conv hmul_rhs
      have hLHS_eq : a (m + 1) ^ (m + 1) * a (m + 1) ^ (m + 1) = a (m + 1) ^ m * a (m + 1) ^ (m + 2) := by
        rw [← Int.pow_add, ← Int.pow_add]
        have hexp : m + 1 + (m + 1) = m + (m + 2) := by omega
        exact congrArg (a (m + 1) ^ ·) hexp
      have hRHS_eq : (a 0 * a (m + 1) ^ m) * a (m + 2) ^ (m + 1) = a (m + 1) ^ m * (a 0 * a (m + 2) ^ (m + 1)) := by grind
      rw [hLHS_eq, hRHS_eq] at hchain
      have hpm_pos : 0 < a (m + 1) ^ m := int_pow_pos (a (m + 1)) (hpos (m + 1)) m
      exact Int.le_of_mul_le_mul_left hchain hpm_pos

/-- Theorem 2.1: Exact single-step dyadic Cauchy–Schwarz norm inequality in Int²:
    for symmetric A, ‖A v‖^4 = ⟨v, A^2 v⟩^2 ≤ ‖v‖^2 * ‖A^2 v‖^2. -/
theorem dyadic_cauchy_schwarz_step_2d (A : Mat2) (hsym : A.a12 = A.a21) (v1 v2 : Int) :
    (normSq2 (Mat2.apply A v1 v2)) ^ 2 ≤
    normSq2 (v1, v2) * normSq2 (Mat2.apply (Mat2.mul A A) v1 v2) := by
  have heq := symmetric_even_time_norm_sq A hsym v1 v2
  rw [← heq]
  let w := Mat2.apply (Mat2.mul A A) v1 v2
  have hlagrange : normSq2 (v1, v2) * normSq2 w - (dot2 (v1, v2) w) ^ 2 =
      (v1 * w.2 - v2 * w.1) * (v1 * w.2 - v2 * w.1) := by
    simp only [normSq2, dot2]
    grind
  have hsq : 0 ≤ (v1 * w.2 - v2 * w.1) * (v1 * w.2 - v2 * w.1) := by
    by_cases h : 0 ≤ v1 * w.2 - v2 * w.1
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(v1 * w.2 - v2 * w.1) := by omega
      have hmul := Int.mul_nonneg hn hn
      grind
  show (dot2 (v1, v2) w) ^ 2 ≤ normSq2 (v1, v2) * normSq2 w
  omega

/-- Theorem 2.2: Universal iterated dyadic norm-boost inequality for ARBITRARY k ∈ ℕ!
    Given any non-negative sequence a : Nat → Int satisfying the dyadic Cauchy–Schwarz
    recurrence a(m)^2 ≤ a(0) * a(2*m) for all m ≥ 1 (e.g. a(m) = ‖S^m v‖), we have
      a(1)^(2^k) ≤ a(0)^(2^k - 1) * a(2^k)   for EVERY k ∈ ℕ! -/
theorem dyadic_norm_boost_iterated
    (a : Nat → Int)
    (hnonneg : ∀ m, 0 ≤ a m)
    (hstep : ∀ m, 1 ≤ m → a m * a m ≤ a 0 * a (2 * m)) :
    ∀ k : Nat, a 1 ^ (2 ^ k) ≤ a 0 ^ (2 ^ k - 1) * a (2 ^ k) := by
  intro k
  induction k with
  | zero =>
    change a 1 ^ 1 ≤ a 0 ^ 0 * a 1
    grind
  | succ j ih =>
    have hpow_split : 2 ^ (j + 1) = 2 ^ j + 2 ^ j := by
      have : 2 ^ (j + 1) = 2 ^ j * 2 := rfl
      omega
    have h2pos : 1 ≤ 2 ^ j := Nat.one_le_two_pow
    have hexp_sub : (2 ^ j - 1) + (2 ^ j - 1) + 1 = 2 ^ (j + 1) - 1 := by omega
    have hLHS : a 1 ^ (2 ^ (j + 1)) = a 1 ^ (2 ^ j) * a 1 ^ (2 ^ j) := by
      rw [hpow_split, Int.pow_add]
    have hposL : 0 ≤ a 1 ^ (2 ^ j) := int_pow_nonneg (a 1) (hnonneg 1) (2 ^ j)
    have hposR : 0 ≤ a 0 ^ (2 ^ j - 1) * a (2 ^ j) :=
      Int.mul_nonneg (int_pow_nonneg (a 0) (hnonneg 0) (2 ^ j - 1)) (hnonneg (2 ^ j))
    have hsq : a 1 ^ (2 ^ j) * a 1 ^ (2 ^ j) ≤
        (a 0 ^ (2 ^ j - 1) * a (2 ^ j)) * (a 0 ^ (2 ^ j - 1) * a (2 ^ j)) :=
      Int.mul_le_mul ih ih hposL hposR
    have hstep_j : a (2 ^ j) * a (2 ^ j) ≤ a 0 * a (2 * 2 ^ j) := hstep (2 ^ j) h2pos
    have hpow_2j : 2 * 2 ^ j = 2 ^ (j + 1) := by
      have : 2 ^ (j + 1) = 2 ^ j * 2 := rfl
      omega
    rw [hpow_2j] at hstep_j
    have hA0sq : 0 ≤ a 0 ^ (2 ^ j - 1) * a 0 ^ (2 ^ j - 1) :=
      Int.mul_nonneg (int_pow_nonneg (a 0) (hnonneg 0) (2 ^ j - 1))
                     (int_pow_nonneg (a 0) (hnonneg 0) (2 ^ j - 1))
    have hmul_step : (a 0 ^ (2 ^ j - 1) * a 0 ^ (2 ^ j - 1)) * (a (2 ^ j) * a (2 ^ j)) ≤
        (a 0 ^ (2 ^ j - 1) * a 0 ^ (2 ^ j - 1)) * (a 0 * a (2 ^ (j + 1))) :=
      Int.mul_le_mul_of_nonneg_left hstep_j hA0sq
    have hrearr1 : (a 0 ^ (2 ^ j - 1) * a (2 ^ j)) * (a 0 ^ (2 ^ j - 1) * a (2 ^ j)) =
        (a 0 ^ (2 ^ j - 1) * a 0 ^ (2 ^ j - 1)) * (a (2 ^ j) * a (2 ^ j)) := by grind
    have hrearr2 : (a 0 ^ (2 ^ j - 1) * a 0 ^ (2 ^ j - 1)) * (a 0 * a (2 ^ (j + 1))) =
        (a 0 ^ (2 ^ j - 1) * a 0 ^ (2 ^ j - 1) * a 0) * a (2 ^ (j + 1)) := by grind
    have hpow_comb : a 0 ^ (2 ^ j - 1) * a 0 ^ (2 ^ j - 1) * a 0 = a 0 ^ (2 ^ (j + 1) - 1) := by
      rw [← Int.pow_add, ← Int.pow_succ]
      exact congrArg (a 0 ^ ·) hexp_sub
    rw [hLHS]
    rw [hrearr1] at hsq
    rw [hrearr2, hpow_comb] at hmul_step
    omega

/-- Theorem 2.3: Exact cleared Bernoulli inequality: for integers q > 0, d ≥ 0, and all N ∈ ℕ,
      (q + d)^N ≥ q^N + N * d * q^(N - 1)  (written cleanly as q * (q + d)^N ≥ q^(N+1) + N*d*q^N). -/
theorem bernoulli_cleared_inequality (q d : Int) (hq : 0 < q) (hd : 0 ≤ d) :
    ∀ N : Nat, q * (q + d) ^ N ≥ q ^ (N + 1) + (N : Int) * d * q ^ N := by
  intro N
  induction N with
  | zero =>
    rw [Int.pow_zero, Int.pow_zero, Int.pow_succ, Int.pow_zero]
    grind
  | succ m ih =>
    have hqp : 0 ≤ q + d := by omega
    have hmul : (q + d) * (q * (q + d) ^ m) ≥ (q + d) * (q ^ (m + 1) + (m : Int) * d * q ^ m) :=
      Int.mul_le_mul_of_nonneg_left ih hqp
    have hLHS : (q + d) * (q * (q + d) ^ m) = q * (q + d) ^ (m + 1) := by
      rw [Int.pow_succ]
      grind
    have hqm : 0 ≤ q ^ m := int_pow_nonneg q (by omega) m
    have hrem : 0 ≤ (m : Int) * (d * d) * q ^ m := by
      have hd2 : 0 ≤ d * d := Int.mul_nonneg hd hd
      have h1 : 0 ≤ (m : Int) * (d * d) := Int.mul_nonneg (by omega) hd2
      exact Int.mul_nonneg h1 hqm
    have hRHS : (q + d) * (q ^ (m + 1) + (m : Int) * d * q ^ m) =
        q ^ (m + 2) + ((m + 1 : Nat) : Int) * d * q ^ (m + 1) + (m : Int) * (d * d) * q ^ m := by
      have hcast : ((m + 1 : Nat) : Int) = (m : Int) + 1 := by omega
      have hq1 : q ^ (m + 1) = q ^ m * q := Int.pow_succ q m
      have hq2 : q ^ (m + 2) = q ^ (m + 1) * q := Int.pow_succ q (m + 1)
      rw [hq2, hq1, hcast]
      grind
    rw [hLHS, hRHS] at hmul
    show q * (q + d) ^ (m + 1) ≥ q ^ (m + 2) + ((m + 1 : Nat) : Int) * d * q ^ (m + 1)
    omega

/-- Theorem 2.4: Complete prefactor elimination via dyadic norm-boost + Bernoulli! -/
theorem dyadic_prefactor_elimination_contradiction
    (a0 a1 r C : Int) (ha0 : 0 < a0) (hr : 0 < r) (hC : 0 ≤ C)
    (hgt : a0 * r < a1)
    (hbound : ∀ k : Nat, a1 ^ (2 ^ k) ≤ a0 ^ (2 ^ k - 1) * C * r ^ (2 ^ k)) :
    False := by
  let q := a0 * r
  let d := a1 - a0 * r
  have hq : 0 < q := Int.mul_pos ha0 hr
  have hd : 0 < d := by omega
  have h2pow_gt : ∀ n : Nat, n < 2 ^ n := by
    intro n
    induction n with
    | zero => decide
    | succ m ihm =>
      have : 2 ^ (m + 1) = 2 ^ m * 2 := rfl
      omega
  let k : Nat := (r * C).toNat + 1
  let N : Nat := 2 ^ k
  have hN_pos : 1 ≤ N := Nat.one_le_two_pow
  have hN_gt : (r * C) < (N : Int) := by
    have hk_lt : k < 2 ^ k := h2pow_gt k
    have hrc_nn : 0 ≤ r * C := Int.mul_nonneg (by omega) hC
    have hto : ((r * C).toNat : Int) = r * C := Int.toNat_of_nonneg hrc_nn
    omega
  have hB := bernoulli_cleared_inequality q d hq (by omega) N
  have hqd : q + d = a1 := by grind
  rw [hqd] at hB
  have hbd := hbound k
  have hmul_a0 : a0 * a1 ^ N ≤ a0 * (a0 ^ (N - 1) * C * r ^ N) :=
    Int.mul_le_mul_of_nonneg_left hbd (by omega)
  have ha0_pow : a0 * a0 ^ (N - 1) = a0 ^ N := by
    have hN1 : N - 1 + 1 = N := by omega
    rw [← hN1, Int.pow_succ]
    grind
  have hq_pow : a0 ^ N * r ^ N = q ^ N := by
    show a0 ^ N * r ^ N = (a0 * r) ^ N
    clear hB hbd hmul_a0 ha0_pow hN_pos hN_gt hqd
    induction N with
    | zero => rw [Int.pow_zero, Int.pow_zero, Int.pow_zero]; omega
    | succ m ihm =>
      rw [Int.pow_succ, Int.pow_succ, Int.pow_succ, ← ihm]
      grind
  have ha0_bd : a0 * a1 ^ N ≤ C * q ^ N := by
    have hrew : a0 * (a0 ^ (N - 1) * C * r ^ N) = C * (a0 * a0 ^ (N - 1) * r ^ N) := by grind
    rw [hrew, ha0_pow, hq_pow] at hmul_a0
    exact hmul_a0
  have hq_bd : q * a1 ^ N ≤ (r * C) * q ^ N := by
    have hmul_r := Int.mul_le_mul_of_nonneg_left ha0_bd (by omega : 0 ≤ r)
    have h1 : r * (a0 * a1 ^ N) = q * a1 ^ N := by grind
    have h2 : r * (C * q ^ N) = (r * C) * q ^ N := by grind
    rw [h1, h2] at hmul_r
    exact hmul_r
  have hqN_pos : 0 < q ^ N := int_pow_pos q hq N
  have hqN1_pos : 0 < q ^ (N + 1) := int_pow_pos q hq (N + 1)
  have hNd_ge : (N : Int) * d ≥ (N : Int) := by
    have := Int.mul_le_mul_of_nonneg_left (by omega : (1 : Int) ≤ d) (by omega : (0 : Int) ≤ (N : Int))
    omega
  have hgt_pow : (r * C) * q ^ N < (N : Int) * d * q ^ N :=
    Int.mul_lt_mul_of_pos_right (by omega) hqN_pos
  omega

/-! ### Section 3: Sharp Counterexamples & Transfer-Operator Benchmarks -/

/-- Theorem 3.1: Non-normal Jordan obstruction (self-adjointness is essential).
    For J = [[0, M], [0, 0]], J^2 = 0 identically (so every vector decays at rate r = 0
    for all n ≥ 2), yet ‖J e₂‖^2 = M^2 can be arbitrarily large! -/
theorem jordan_nonnormal_counterexample (M : Int) (hM : 0 < M) :
    let J : Mat2 := ⟨0, M, 0, 0⟩
    (Mat2.mul J J = ⟨0, 0, 0, 0⟩) ∧
    (normSq2 (Mat2.apply J 0 1) = M * M) ∧
    (0 < M * M) := by
  refine ⟨?_, ?_, Int.mul_pos hM hM⟩
  · unfold Mat2.mul; simp
  · unfold normSq2 dot2 Mat2.apply; grind

/-- Theorem 3.2: Varying-rate obstruction (a COMMON exponential rate is essential).
    For mode rates r_j = 1 - 1/(j+2) < 1, every mode j satisfies r_j < 1 strictly,
    yet for ANY target rate r = p/q < 1 (0 ≤ p < q), choosing mode j = q yields r_j > r! -/
theorem varying_rate_no_common_gap (p q : Int) (hp : 0 ≤ p) (hpq : p < q) :
    let j : Int := q
    (j + 1 < j + 2) ∧ (p * (j + 2) < q * (j + 1)) := by
  constructor
  · omega
  · have h1 : q + 1 ≤ (q - p) * (q + 1) := by
      have := Int.mul_le_mul_of_nonneg_right (by omega : 1 ≤ q - p) (by omega : 0 ≤ q + 1)
      omega
    have hdiff : q * (q + 1) - p * (q + 2) = (q - p) * (q + 1) - p := by grind
    omega

/-- Theorem 3.3: Sharp similarity distortion for non-self-adjoint S = A D A⁻¹. -/
theorem similarity_distortion_exact_witness (r g : Int) :
    let A : Mat2 := ⟨1, g, 0, 1⟩
    let Ainv : Mat2 := ⟨1, -g, 0, 1⟩
    let D : Mat2 := ⟨r, 0, 0, -r⟩
    let S := Mat2.mul (Mat2.mul A D) Ainv
    (Mat2.mul A Ainv = Mat2.id) ∧
    (S = ⟨r, -2 * g * r, 0, -r⟩) ∧
    (Mat2.mul S S = Mat2.smul (r * r) Mat2.id) ∧
    (normSq2 (Mat2.apply S 0 1) = r * r * (1 + 4 * g * g)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold Mat2.mul Mat2.id; simp; omega
  · unfold Mat2.mul; simp; grind
  · unfold Mat2.mul Mat2.smul Mat2.id; simp; grind
  · unfold Mat2.mul normSq2 dot2 Mat2.apply; simp; grind

/-- Theorem 4.3b: Exact sharp equality witness A = diag(s, 1) R_{pi/4}, D = diag(r, -r)
    (cleared by 2*s over Int), proving S = (0, s*r; r/s, 0) satisfies S^2 = r^2 I and ‖S e₂‖ = s*r = κ(A)*r. -/
theorem similarity_sharp_equality_witness (r s : Int) :
    let R : Mat2 := ⟨1, -1, 1, 1⟩
    let Rinv : Mat2 := ⟨1, 1, -1, 1⟩
    let Asc : Mat2 := Mat2.mul ⟨s, 0, 0, 1⟩ R
    let Ainv_sc : Mat2 := Mat2.mul Rinv ⟨1, 0, 0, s⟩
    let D : Mat2 := ⟨r, 0, 0, -r⟩
    let S_full := Mat2.mul (Mat2.mul Asc D) Ainv_sc
    let S_cleared : Mat2 := ⟨0, s * s * r, r, 0⟩
    (Mat2.mul Asc Ainv_sc = Mat2.smul (2 * s) Mat2.id) ∧
    (S_full = Mat2.smul 2 S_cleared) ∧
    (Mat2.mul S_cleared S_cleared = Mat2.smul (s * s * r * r) Mat2.id) ∧
    (normSq2 (Mat2.apply S_cleared 0 1) = (s * s * r) * (s * s * r)) := by
  intro R Rinv Asc Ainv_sc D S_full S_cleared
  have hAsc : Asc = ⟨s, -s, 1, 1⟩ := by
    change Mat2.mul ⟨s, 0, 0, 1⟩ ⟨1, -1, 1, 1⟩ = ⟨s, -s, 1, 1⟩
    unfold Mat2.mul; simp
  have hAinv : Ainv_sc = ⟨1, s, -1, s⟩ := by
    change Mat2.mul ⟨1, 1, -1, 1⟩ ⟨1, 0, 0, s⟩ = ⟨1, s, -1, s⟩
    unfold Mat2.mul; simp
  refine ⟨?_, ?_, ?_, ?_⟩
  · show Mat2.mul Asc Ainv_sc = Mat2.smul (2 * s) Mat2.id
    rw [hAsc, hAinv]
    unfold Mat2.mul Mat2.smul Mat2.id; simp; grind
  · show Mat2.mul (Mat2.mul Asc D) Ainv_sc = Mat2.smul 2 S_cleared
    rw [hAsc, hAinv]
    have hAD : Mat2.mul ⟨s, -s, 1, 1⟩ ⟨r, 0, 0, -r⟩ = ⟨s * r, s * r, r, -r⟩ := by
      unfold Mat2.mul; simp; grind
    change Mat2.mul (Mat2.mul ⟨s, -s, 1, 1⟩ ⟨r, 0, 0, -r⟩) ⟨1, s, -1, s⟩ = Mat2.smul 2 ⟨0, s * s * r, r, 0⟩
    rw [hAD]
    unfold Mat2.mul Mat2.smul; simp; grind
  · unfold Mat2.mul Mat2.smul Mat2.id; simp; grind
  · unfold normSq2 dot2 Mat2.apply; simp; grind

/-- Theorem 4.4: Exact 2×2 symmetric Ising transfer operator benchmark constructed directly from T - P.
    For T_scaled = [[p, q], [q, p]] (representing T = (1/(p+q)) [[p, q], [q, p]] with p > q > 0)
    and vacuum projection P_one = [[1,1],[1,1]] (so P = 1/2 * P_one):
    S_scaled := 2*T_scaled - (p+q)*P_one = (p-q)*[[1,-1],[-1,1]] satisfies S_scaled * (1, 1) = (0, 0),
    S_scaled^2 = 2*(p-q)*S_scaled, and ‖S_scaled v‖^2 = 2*(p-q)^2*(v1-v2)^2. -/
theorem ising_2x2_transfer_operator_exact_gap (p q : Int) :
    let T_sc : Mat2 := ⟨p, q, q, p⟩
    let P_one : Mat2 := ⟨1, 1, 1, 1⟩
    let S : Mat2 := Mat2.sub (Mat2.smul 2 T_sc) (Mat2.smul (p + q) P_one)
    (S = ⟨p - q, -(p - q), -(p - q), p - q⟩) ∧
    (Mat2.apply S 1 1 = (0, 0)) ∧
    (Mat2.mul S S = Mat2.smul (2 * (p - q)) S) ∧
    (∀ v1 v2 : Int, normSq2 (Mat2.apply S v1 v2) = 2 * (p - q) * (p - q) * (v1 - v2) * (v1 - v2)) := by
  intro T_sc P_one S
  have hS : S = ⟨p - q, -(p - q), -(p - q), p - q⟩ := by
    change Mat2.sub (Mat2.smul 2 ⟨p, q, q, p⟩) (Mat2.smul (p + q) ⟨1, 1, 1, 1⟩) = ⟨p - q, -(p - q), -(p - q), p - q⟩
    unfold Mat2.sub Mat2.smul; simp; grind
  refine ⟨hS, ?_, ?_, ?_⟩
  · rw [hS]; unfold Mat2.apply; simp; grind
  · rw [hS]; unfold Mat2.mul Mat2.smul; simp; grind
  · intro v1 v2; rw [hS]; unfold normSq2 dot2 Mat2.apply; grind

/-! ### Section 4: Zero-Axiom Kernel Certificates (C1–C3, decide, 0 axioms) -/

/-- Certificate C1: Concrete dyadic norm-boost check for k = 4 (2^4 = 16) at a(0)=1, a(m)=2^m / 3^m. -/
theorem cert_dyadic_norm_boost_k4 :
    ((2 * 3 ^ 15 : Int) ^ 16 = (3 ^ 16 : Int) ^ 15 * (2 ^ 16 : Int)) := by
  decide

/-- Certificate C2: Concrete non-normal Jordan, shear, and sharp equality witnesses (evaluated on Mat2). -/
theorem cert_nonnormal_and_similarity_witnesses :
    let J : Mat2 := ⟨0, 1000, 0, 0⟩
    let A : Mat2 := ⟨1, 10, 0, 1⟩
    let Ainv : Mat2 := ⟨1, -10, 0, 1⟩
    let D : Mat2 := ⟨1, 0, 0, -1⟩
    let S_shear := Mat2.mul (Mat2.mul A D) Ainv
    let S_eq : Mat2 := ⟨0, 25, 1, 0⟩
    (Mat2.mul J J = ⟨0, 0, 0, 0⟩) ∧
    (normSq2 (Mat2.apply J 0 1) = 1000000) ∧
    (normSq2 (Mat2.apply S_shear 0 1) = 401) ∧
    (normSq2 (Mat2.apply S_eq 0 1) = 625) := by
  decide

/-- Certificate C3: Concrete 2×2 Ising transfer matrix gap (p = 5, q = 1 => λ₁ = 4/6 = 2/3). -/
theorem cert_ising_2x2_gap_benchmark :
    let S : Mat2 := ⟨4, -4, -4, 4⟩
    (Mat2.apply S 1 1 = (0, 0)) ∧
    (Mat2.mul S S = Mat2.smul 8 S) ∧
    (normSq2 (Mat2.apply S 1 0) = 32) := by
  decide

end DenseClusteringDyadicV3
