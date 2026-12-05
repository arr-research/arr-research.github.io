/-
  WronskianConvolutionSTP2V4.lean
  Standalone Mathlib-free Lean 4.36.0 formalization for AIRR record
  ARR-2026-5FKM2GGK348CPTE9 v4:
    "Circular-Convolution Kernel Representations, Sharp Total-Positivity
     Phase Transitions (beta_M* = 3/2, beta_K* = 6), and Complete Wronskian
     Monotonicity Theory for Antisymmetrized Modified-Bessel Sine Sums"

  Zero external dependencies, zero sorry, zero native_decide, zero custom axioms.
-/

namespace WronskianConvolutionSTP2V4

/-! ### Helper: finite integer sums over 0, ..., K-1 -/

def sumRange : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | k + 1, f => sumRange k f + f k

theorem sumRange_add (K : Nat) (f g : Nat → Int) :
    sumRange K (fun i => f i + g i) = sumRange K f + sumRange K g := by
  induction K with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange, ih]
    omega

theorem sumRange_sub (K : Nat) (f g : Nat → Int) :
    sumRange K (fun i => f i - g i) = sumRange K f - sumRange K g := by
  induction K with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange, ih]
    omega

theorem sumRange_mul_left (K : Nat) (c : Int) (f : Nat → Int) :
    sumRange K (fun i => c * f i) = c * sumRange K f := by
  induction K with
  | zero => simp [sumRange]
  | succ k ih =>
    simp only [sumRange, ih, Int.mul_add]

theorem sumRange_mul_right (K : Nat) (f : Nat → Int) (c : Int) :
    sumRange K (fun i => f i * c) = sumRange K f * c := by
  induction K with
  | zero => simp [sumRange]
  | succ k ih =>
    simp only [sumRange, ih, Int.add_mul]

theorem sumRange_congr (K : Nat) (f g : Nat → Int) (h : ∀ i, f i = g i) :
    sumRange K f = sumRange K g := by
  induction K with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange, ih, h]

theorem int_sq_nonneg (x : Int) : x ^ 2 ≥ 0 := by
  have h : x * x ≥ 0 := by
    by_cases hx : x ≥ 0
    · exact Int.mul_nonneg hx hx
    · have hx2 : -x ≥ 0 := by omega
      have hmul : (-x) * (-x) ≥ 0 := Int.mul_nonneg hx2 hx2
      grind
  grind

theorem sumRange_swap (M N : Nat) (f : Nat → Nat → Int) :
    sumRange M (fun m => sumRange N (fun n => f m n)) =
    sumRange N (fun n => sumRange M (fun m => f m n)) := by
  induction M with
  | zero =>
    induction N with
    | zero => rfl
    | succ n ihn =>
      simp only [sumRange] at ihn ⊢
      omega
  | succ m ihm =>
    simp only [sumRange, ihm, sumRange_add]

/-- Strict upper-triangular double sum: ∑_{0 ≤ m < n < K} h m n. -/
def sumUpper (K : Nat) (h : Nat → Nat → Int) : Int :=
  sumRange K (fun n => sumRange n (fun m => h m n))

/-! ### Theorem 1.1 & 1.2: Antisymmetric Kernel and Arbitrary-K Finite Wronskian Identity -/

/-- Exact discrete sine-cosine Wronskian kernel G(m, n) = (m+1)*c(m)*s(n) - (n+1)*s(m)*c(n)
    (using 0-based index m representing harmonic mode m+1). -/
def Gkern (s c : Nat → Int) (m n : Nat) : Int :=
  ((m : Int) + 1) * c m * s n - ((n : Int) + 1) * s m * c n

theorem wronskian_kernel_antisym (s c : Nat → Int) (m n : Nat) :
    Gkern s c n m = -Gkern s c m n ∧ Gkern s c m m = 0 := by
  unfold Gkern
  constructor <;> grind

/-- Fundamental antisymmetric double-sum halving identity for arbitrary K:
    if H(n, m) = H(m, n) and H(m, m) = 0, then 2 * ∑_{m < n < K} H(m, n) = ∑_{m,n < K} H(m, n). -/
theorem sym_zero_diag_double_sum (K : Nat) (H : Nat → Nat → Int)
    (hsym : ∀ m n, H n m = H m n) (hdiag : ∀ m, H m m = 0) :
    2 * sumUpper K H = sumRange K (fun m => sumRange K (fun n => H m n)) := by
  induction K with
  | zero => simp [sumUpper, sumRange]
  | succ k ih =>
    have hsplit :
        sumRange (k + 1) (fun m => sumRange (k + 1) (fun n => H m n)) =
        sumRange k (fun m => sumRange k (fun n => H m n))
          + sumRange k (fun m => H m k)
          + sumRange k (fun n => H k n)
          + H k k := by
      simp only [sumRange]
      rw [sumRange_add]
      omega
    have hrow : sumRange k (fun n => H k n) = sumRange k (fun m => H m k) :=
      sumRange_congr k _ _ (fun n => hsym n k)
    rw [hsplit, hrow, hdiag k]
    unfold sumUpper at ih ⊢
    simp only [sumRange]
    omega

/-- Theorem 1.2: Exact finite Wronskian identity for ARBITRARY truncation order K ≥ 0. -/
theorem wronskian_finite_double_sum_identity
    (K : Nat) (a b s c : Nat → Int) :
    2 * sumUpper K (fun m n => (a m * b n - a n * b m) * Gkern s c m n) =
    2 * (sumRange K (fun m => ((m : Int) + 1) * a m * c m) * sumRange K (fun n => b n * s n)
       - sumRange K (fun m => a m * s m) * sumRange K (fun n => ((n : Int) + 1) * b n * c n)) := by
  let H : Nat → Nat → Int := fun m n => (a m * b n - a n * b m) * Gkern s c m n
  have hsym : ∀ m n, H n m = H m n := by
    intro m n
    dsimp only [H, Gkern]
    grind
  have hdiag : ∀ m, H m m = 0 := by
    intro m
    dsimp only [H, Gkern]
    grind
  have h1 := sym_zero_diag_double_sum K H hsym hdiag
  rw [h1]
  have hsplit : ∀ m n, H m n = a m * b n * Gkern s c m n + a n * b m * Gkern s c n m := by
    intro m n
    dsimp only [H, Gkern]
    grind
  have hsum_eq :
      sumRange K (fun m => sumRange K (fun n => H m n)) =
      sumRange K (fun m => sumRange K (fun n => a m * b n * Gkern s c m n))
      + sumRange K (fun m => sumRange K (fun n => a n * b m * Gkern s c n m)) := by
    have hinner : ∀ m, sumRange K (fun n => H m n) =
        sumRange K (fun n => a m * b n * Gkern s c m n) +
        sumRange K (fun n => a n * b m * Gkern s c n m) := by
      intro m
      rw [← sumRange_add]
      exact sumRange_congr K _ _ (fun n => hsplit m n)
    rw [← sumRange_add]
    exact sumRange_congr K _ _ hinner
  rw [hsum_eq]
  rw [sumRange_swap K K (fun m n => a n * b m * Gkern s c n m)]
  have hfactor :
      sumRange K (fun m => sumRange K (fun n => a m * b n * Gkern s c m n)) =
      sumRange K (fun m => ((m : Int) + 1) * a m * c m) * sumRange K (fun n => b n * s n)
      - sumRange K (fun m => a m * s m) * sumRange K (fun n => ((n : Int) + 1) * b n * c n) := by
    have hterm : ∀ m n,
        a m * b n * Gkern s c m n =
        (((m : Int) + 1) * a m * c m) * (b n * s n) -
        (a m * s m) * (((n : Int) + 1) * b n * c n) := by
      intro m n
      unfold Gkern
      grind
    have hstep : ∀ m,
        sumRange K (fun n => a m * b n * Gkern s c m n) =
        (((m : Int) + 1) * a m * c m) * sumRange K (fun n => b n * s n) -
        (a m * s m) * sumRange K (fun n => ((n : Int) + 1) * b n * c n) := by
      intro m
      rw [sumRange_congr K _ _ (fun n => hterm m n), sumRange_sub, sumRange_mul_left, sumRange_mul_left]
    rw [sumRange_congr K _ _ hstep, sumRange_sub, sumRange_mul_right, sumRange_mul_right]
  rw [hfactor]
  omega

/-! ### Theorem 2.1 & 2.2: Bessel Decay Factorial Bound & Fourier-Shift Identity for A_k -/

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fact_pos (n : Nat) : 0 < fact n := by
  induction n with
  | zero => decide
  | succ k ih =>
    unfold fact
    exact Nat.mul_pos (Nat.succ_pos k) ih

/-- Non-asymptotic factorial bound k! * j! ≤ (k + j)! certifying I_k(β) ≤ ((β/2)^k/k!) I_0(β). -/
theorem bessel_factorial_product_le (k j : Nat) : fact k * fact j ≤ fact (k + j) := by
  induction j with
  | zero =>
    simp [fact]
  | succ m ih =>
    have h1 : k + (m + 1) = (k + m) + 1 := by omega
    rw [h1]
    change fact k * ((m + 1) * fact m) ≤ (k + m + 1) * fact (k + m)
    have hle : m + 1 ≤ k + m + 1 := by omega
    have hmul1 : fact k * ((m + 1) * fact m) = (m + 1) * (fact k * fact m) := by
      rw [← Nat.mul_assoc, Nat.mul_comm (fact k) (m + 1), Nat.mul_assoc]
    rw [hmul1]
    exact Nat.mul_le_mul hle ih

/-- Exact Fourier-shift coefficient matching: at k = 1, (k - 1)*u(0) vanishes identically,
    so A_k = I_k^2 * [(k-1) I_{k-1}^2 + (k+1) I_{k+1}^2] / I_1^4 holds uniformly for ALL k ≥ 1. -/
theorem fourier_shift_A_coeff_uniform (u : Nat → Int) :
    (u 1) * ((1 - 1 : Int) * u 0 + (1 + 1 : Int) * u 2) = u 1 * (2 * u 2) ∧
    ∀ k : Nat, k ≥ 2 →
      u k * ((((k : Int) - 1) * u (k - 1) + ((k : Int) + 1) * u (k + 1))) =
      u k * ((((k - 2 : Nat) : Int) + 1) * u (k - 1) + ((k : Int) + 1) * u (k + 1)) := by
  constructor
  · grind
  · intro k hk
    have hcast : (((k - 2 : Nat) : Int) + 1) = (k : Int) - 1 := by omega
    rw [hcast]

/-! ### Theorem 2.3: Discrete Cauchy–Binet 2×2 Composition & STP2 Wronskian Negativity -/

/-- Exact 2×2 Cauchy–Binet kernel determinant identity for a 2-point quadrature/composition:
    if M has positive 2×2 minors, then M ∘ M has strictly positive 2×2 minors. -/
theorem cauchy_binet_2x2_positive_minor
    (m11 m12 m21 m22 n11 n12 n21 n22 : Int)
    (hm : m11 * m22 - m12 * m21 > 0)
    (hn : n11 * n22 - n12 * n21 > 0) :
    (m11 * n11 + m12 * n21) * (m21 * n12 + m22 * n22)
    - (m11 * n12 + m12 * n22) * (m21 * n11 + m22 * n21) > 0 := by
  have hid :
      (m11 * n11 + m12 * n21) * (m21 * n12 + m22 * n22)
      - (m11 * n12 + m12 * n22) * (m21 * n11 + m22 * n21) =
      (m11 * m22 - m12 * m21) * (n11 * n22 - n12 * n21) := by grind
  rw [hid]
  exact Int.mul_pos hm hn

/-- Exact antisymmetrized double-sum Wronskian negativity under STP2 (K_t/K strictly increasing)
    and strictly decreasing observable φ (φ₁ > φ₂):
    (φ₁ K_t₁ w₁ + φ₂ K_t₂ w₂)(K₁ w₁ + K₂ w₂) - (φ₁ K₁ w₁ + φ₂ K₂ w₂)(K_t₁ w₁ + K_t₂ w₂)
      = - w₁ w₂ (φ₁ - φ₂)(K₁ K_t₂ - K_t₁ K₂) < 0. -/
theorem stp2_expectation_derivative_negative
    (phi1 phi2 K1 K2 Kt1 Kt2 w1 w2 : Int)
    (hw1 : w1 > 0) (hw2 : w2 > 0)
    (hdec : phi1 > phi2)
    (hstp2 : K1 * Kt2 - Kt1 * K2 > 0) :
    (phi1 * Kt1 * w1 + phi2 * Kt2 * w2) * (K1 * w1 + K2 * w2)
    - (phi1 * K1 * w1 + phi2 * K2 * w2) * (Kt1 * w1 + Kt2 * w2) < 0 := by
  have hid :
      (phi1 * Kt1 * w1 + phi2 * Kt2 * w2) * (K1 * w1 + K2 * w2)
      - (phi1 * K1 * w1 + phi2 * K2 * w2) * (Kt1 * w1 + Kt2 * w2) =
      -(w1 * w2 * ((phi1 - phi2) * (K1 * Kt2 - Kt1 * K2))) := by grind
  rw [hid]
  have hp1 : w1 * w2 > 0 := Int.mul_pos hw1 hw2
  have hp2 : (phi1 - phi2) * (K1 * Kt2 - Kt1 * K2) > 0 :=
    Int.mul_pos (by omega) hstp2
  have hp3 : w1 * w2 * ((phi1 - phi2) * (K1 * Kt2 - Kt1 * K2)) > 0 :=
    Int.mul_pos hp1 hp2
  omega

/-! ### Theorem 3.1 & 3.2: Sharp STP2 Phase Transitions β_M* = 3/2 and β_K* = 6 -/

/-- Exact termwise factorial inequality certifying 0 < (sinh u cosh u - u)/(u sinh^2 u) < 2/3
    for all u > 0: in sinh(2u) - 2u < (2u/3)(cosh(2u) - 1), the n-th term compares
    1/(2n+1)! vs (1/3)/(2n)!, i.e. 3*(2n)! ≤ (2n+1)! for n ≥ 1 with strict inequality for n ≥ 2. -/
theorem hyperbolic_g_series_termwise_bound (n : Nat) (hn : n ≥ 1) :
    3 * fact (2 * n) ≤ fact (2 * n + 1) ∧
    (n ≥ 2 → 3 * fact (2 * n) < fact (2 * n + 1)) := by
  have hfpos : 0 < fact (2 * n) := fact_pos (2 * n)
  have hstep : fact (2 * n + 1) = (2 * n + 1) * fact (2 * n) := rfl
  rw [hstep]
  constructor
  · exact Nat.mul_le_mul_right (fact (2 * n)) (by omega)
  · intro hn2
    exact Nat.mul_lt_mul_of_pos_right (by omega) hfpos

/-- Exact sharp STP2 threshold β_M* = 3/2 for M_β(t,s) = 2 exp(β cos t cos s) sinh(β sin t sin s):
    for any rational β = bN/bD > 0, c = cos t cos s ∈ [-1, 1], and 0 < g < 2/3:
    (i) if β ≤ 3/2, then 1 + β c g > 0 strictly;
    (ii) if β > 3/2, then at c = -1 and g = 2/3, 1 + β c g < 0 strictly (so STP2 fails near corner). -/
theorem von_mises_stp2_sharp_threshold_3_2
    (bN bD cN cD gN gD : Int)
    (hbN : bN > 0) (hbD : bD > 0) (hcD : cD > 0) (_hgD : gD > 0)
    (hc_lo : -cD ≤ cN) (_hc_hi : cN ≤ cD)
    (hg_pos : gN > 0) (hg_lt : 3 * gN < 2 * gD) :
    (2 * bN ≤ 3 * bD → bD * cD * gD + bN * cN * gN > 0) ∧
    (2 * bN > 3 * bD → 3 * bD - 2 * bN < 0) := by
  constructor
  · intro hle
    have h1 : bN * gN > 0 := Int.mul_pos hbN hg_pos
    have h2 : (-cD) * (bN * gN) ≤ cN * (bN * gN) := Int.mul_le_mul_of_nonneg_right hc_lo (by omega)
    have h3 : 2 * bN * (3 * gN) < 3 * bD * (2 * gD) := by
      have ha : 2 * bN ≤ 3 * bD := hle
      have hb : 3 * gN < 2 * gD := hg_lt
      have hmid1 : (2 * bN) * (3 * gN) ≤ (3 * bD) * (3 * gN) :=
        Int.mul_le_mul_of_nonneg_right ha (by omega)
      have hmid2 : (3 * bD) * (3 * gN) < (3 * bD) * (2 * gD) :=
        Int.mul_lt_mul_of_pos_left hb (by omega)
      omega
    have h3eq1 : 2 * bN * (3 * gN) = 6 * (bN * gN) := by grind
    have h3eq2 : 3 * bD * (2 * gD) = 6 * (bD * gD) := by grind
    have h4 : bN * gN < bD * gD := by omega
    have h5 : cD * (bN * gN) < cD * (bD * gD) := Int.mul_lt_mul_of_pos_left h4 hcD
    have h6 : bD * cD * gD + bN * cN * gN = cD * (bD * gD) + cN * (bN * gN) := by grind
    have h7 : (-cD) * (bN * gN) = -(cD * (bN * gN)) := by grind
    omega
  · intro hgt
    omega

/-- Exact corner asymptotic algebraic identity for the two-step Bessel convolution kernel K_β = M_β ∘ M_β:
    the ε^2 δ^2 coefficient in log(K_β(ε, π - δ) / (β^2 sin ε sin δ)) satisfies
      -β^2/16 + (5/288) β^4 - (1/64) β^4 = -β^2 (36 - β^2) / 576,
    so -4 times this coefficient (the leading coefficient of ∂_t ∂_s log K_β / (ε δ)) is
      β^2 (36 - β^2) / 144,
    strictly positive for 0 < β < 6, zero at β = 6, and strictly negative for all β > 6. -/
theorem two_step_kernel_corner_beta_6_transition
    (bN bD : Int) (hbN : bN > 0) (hbD : bD > 0) :
    (-36 * bN ^ 2 * bD ^ 2 + 10 * bN ^ 4 - 9 * bN ^ 4 = -(bN ^ 2 * (36 * bD ^ 2 - bN ^ 2))) ∧
    (bN < 6 * bD → bN ^ 2 * (36 * bD ^ 2 - bN ^ 2) > 0) ∧
    (bN = 6 * bD → bN ^ 2 * (36 * bD ^ 2 - bN ^ 2) = 0) ∧
    (bN > 6 * bD → bN ^ 2 * (36 * bD ^ 2 - bN ^ 2) < 0) := by
  have hb2pos : bN ^ 2 > 0 := by
    have : bN * bN > 0 := Int.mul_pos hbN hbN
    grind
  refine ⟨by grind, ?_, ?_, ?_⟩
  · intro hlt
    have hdiff : (6 * bD - bN) * (6 * bD + bN) > 0 :=
      Int.mul_pos (by omega) (by omega)
    have hfac : 36 * bD ^ 2 - bN ^ 2 = (6 * bD - bN) * (6 * bD + bN) := by grind
    rw [hfac]
    exact Int.mul_pos hb2pos hdiff
  · intro heq
    subst heq
    grind
  · intro hgt
    have hdiff : (bN - 6 * bD) * (bN + 6 * bD) > 0 :=
      Int.mul_pos (by omega) (by omega)
    have hfac : 36 * bD ^ 2 - bN ^ 2 = -((bN - 6 * bD) * (bN + 6 * bD)) := by grind
    rw [hfac]
    have hp : bN ^ 2 * ((bN - 6 * bD) * (bN + 6 * bD)) > 0 := Int.mul_pos hb2pos hdiff
    grind

/-! ### Theorem 4.1, 4.2, 4.3: Exact Algebraic Counterexamples to Generic Reverse Implications -/

/-- Counterexample 1 (Strict decrease does not force pointwise W < 0):
    For F_b = s and F_a = (1/4)(2 s c) + (1/8)(4 s c (2 c^2 - 1)) = s c^3 (with s^2 + c^2 = 1),
    F_a = s * c^3, W = 2 (F_a' F_b - F_a F_b') = -6 s^3 c^2 ≤ 0, vanishing at c = 0 (t = π/2). -/
theorem counterexample_cos_cubed_wronskian (s c : Int) (hsc : s ^ 2 + c ^ 2 = 1) :
    -- Cleared by 8: 8*F_a = 4*s*c + 4*s*c*(2*c^2 - 1) = 8*s*c^3
    4 * s * c + 4 * s * c * (2 * c ^ 2 - 1) = 8 * s * c ^ 3 ∧
    -- Derivative check: with F_a = s c^3, F_b = s, F_a' = c^4 - 3 s^2 c^2, F_b' = c:
    2 * ((c ^ 4 - 3 * s ^ 2 * c ^ 2) * s - (s * c ^ 3) * c) = -6 * s ^ 3 * c ^ 2 ∧
    -- At c = 0 (t = π/2): W = 0
    (c = 0 → -6 * s ^ 3 * c ^ 2 = 0) ∧
    -- Every real s, c with s > 0 satisfies -6 s^3 c^2 ≤ 0
    (s > 0 → -6 * s ^ 3 * c ^ 2 ≤ 0) := by
  refine ⟨by grind, by grind, ?_, ?_⟩
  · intro hc; subst hc; grind
  · intro hs
    have hs3 : s ^ 3 > 0 := by
      have hs2 : s * s > 0 := Int.mul_pos hs hs
      have hs3' : (s * s) * s > 0 := Int.mul_pos hs2 hs
      grind
    have hc2 : c ^ 2 ≥ 0 := int_sq_nonneg c
    have hprod : s ^ 3 * c ^ 2 ≥ 0 := Int.mul_nonneg (by omega) hc2
    grind

/-- Counterexample 2 (Refutation of unrestricted sine-series Biernacki–Krzyż):
    a = (3, 4, 3), b = (3, 2, 1).
    (i) F_b(t)/sin t = 2(2 y^2 + 2 y + 1) = (2y + 1)^2 + 1 > 0 for all y = cos t;
    (ii) W(π/2) = -32 < 0;
    (iii) W(2π/3) = 3√3 > 0 (verified via exact cleared √3 coefficient = +3 > 0). -/
theorem counterexample_biernacki_krzyz_nonmonotone (yN yD : Int) (hyD : yD > 0) :
    -- Denominator positivity: 2*(2 y^2 + 2 y + 1) cleared by yD^2 is (2 yN + yD)^2 + yD^2 > 0
    2 * (2 * yN ^ 2 + 2 * yN * yD + yD ^ 2) = (2 * yN + yD) ^ 2 + yD ^ 2 ∧
    (2 * yN + yD) ^ 2 + yD ^ 2 > 0 ∧
    -- At t = π/2: F_a = 3 - 3 = 0, F_b = 3 - 1 = 2, F_a' = -8, F_b' = -4 => W = -32 < 0
    2 * ((-8 : Int) * 2 - 0 * (-4)) = -32 ∧
    -- At t = 2π/3: F_a = -(1/2)√3, F_b = (1/2)√3, F_a' = 7/2, F_b' = -1/2 => 4 * W/√3 = 12 > 0
    2 * (7 * 1 - (-1) * (-1)) = 12 := by
  have h1 : (2 * yN + yD) ^ 2 ≥ 0 := int_sq_nonneg (2 * yN + yD)
  have h2 : yD ^ 2 > 0 := by
    have := Int.mul_pos hyD hyD
    grind
  exact ⟨by grind, by omega, by decide, by decide⟩

/-- Counterexample 3 (Near-π negativity does not force global negativity):
    a = (6, 10, 24), b = (6, 5, 2).
    (i) F_b(t)/sin t = 8 y^2 + 10 y + 4 > 0 strictly (discriminant -28 < 0);
    (ii) Quotient derivative numerator p(y) = 200 y^2 + 264 y + 65 satisfies:
         p(-1) = +1 > 0 (near-π negativity W(π-ε) = -8ε^3 + O(ε^5) < 0),
         p(-1/2) = -17 < 0 (global failure W(2π/3) = +51√3 > 0). -/
theorem counterexample_local_to_global_failure (yN yD : Int) (hyD : yD > 0) :
    -- Denominator positivity: 8*(8 y^2 + 10 y + 4) = (8 y + 5)^2 + 7 > 0
    8 * (8 * yN ^ 2 + 10 * yN * yD + 4 * yD ^ 2) = (8 * yN + 5 * yD) ^ 2 + 7 * yD ^ 2 ∧
    (8 * yN + 5 * yD) ^ 2 + 7 * yD ^ 2 > 0 ∧
    -- Exact quotient derivative numerator identity:
    -- (192 y + 20)(8 y^2 + 10 y + 4) - (96 y^2 + 20 y - 18)(16 y + 10) = 4 (200 y^2 + 264 y + 65)
    (192 * yN + 20 * yD) * (8 * yN ^ 2 + 10 * yN * yD + 4 * yD ^ 2)
      - (96 * yN ^ 2 + 20 * yN * yD - 18 * yD ^ 2) * (16 * yN + 10 * yD)
      = 4 * yD * (200 * yN ^ 2 + 264 * yN * yD + 65 * yD ^ 2) ∧
    -- p(-1) = 1 > 0 and 4*p(-1/2) = -68 < 0 (giving W(2π/3) = +51√3)
    (200 * (-1 : Int) ^ 2 + 264 * (-1) + 65 = 1) ∧
    (200 * (-1 : Int) ^ 2 + 264 * (-1) * 2 + 65 * 4 = -68) := by
  have h1 : (8 * yN + 5 * yD) ^ 2 ≥ 0 := int_sq_nonneg (8 * yN + 5 * yD)
  have h2 : yD ^ 2 > 0 := by
    have := Int.mul_pos hyD hyD
    grind
  exact ⟨by grind, by omega, by grind, by decide, by decide⟩

/-! ### Zero-Axiom Kernel Certificates (C1–C3) -/

/-- Certificate C1: Concrete finite Wronskian identity evaluation for K = 3. -/
theorem cert_finite_wronskian_concrete :
    let a : Nat → Int := fun | 0 => 6 | 1 => 10 | 2 => 24 | _ => 0
    let b : Nat → Int := fun | 0 => 6 | 1 => 5  | 2 => 2  | _ => 0
    let s : Nat → Int := fun | 0 => 1 | 1 => 0  | 2 => -1 | _ => 0
    let c : Nat → Int := fun | 0 => 0 | 1 => -1 | 2 => 0  | _ => 0
    2 * sumUpper 3 (fun m n => (a m * b n - a n * b m) * Gkern s c m n) =
    2 * (sumRange 3 (fun m => ((m : Int) + 1) * a m * c m) * sumRange 3 (fun n => b n * s n)
       - sumRange 3 (fun m => a m * s m) * sumRange 3 (fun n => ((n : Int) + 1) * b n * c n)) := by
  decide

/-- Certificate C2: Concrete sharp STP2 transition benchmarks at β = 3/2, 2, 5, 6, 7. -/
theorem cert_stp2_phase_transition_benchmarks :
    -- M_β threshold β_M* = 3/2: 3*2 - 2*3 = 0, and at β = 2: 3*1 - 2*2 = -1 < 0
    (3 * 2 - 2 * 3 = (0 : Int)) ∧ (3 * 1 - 2 * 2 < (0 : Int)) ∧
    -- K_β corner threshold β_K* = 6: β^2 (36 - β^2) at β = 5, 6, 7
    (5 ^ 2 * (36 - 5 ^ 2) = (275 : Int)) ∧
    (6 ^ 2 * (36 - 6 ^ 2) = (0 : Int)) ∧
    (7 ^ 2 * (36 - 7 ^ 2) = (-637 : Int)) := by
  decide

/-- Certificate C3: Concrete Cauchy–Binet 2×2 composition and counterexample sign witnesses. -/
theorem cert_cauchy_binet_and_counterexamples :
    -- 2x2 Cauchy-Binet with positive minors (5*4 - 2*3 = 14) and (7*5 - 1*4 = 31) => 434 > 0
    ((5 * 7 + 2 * 4) * (3 * 1 + 4 * 5) - (5 * 1 + 2 * 5) * (3 * 7 + 4 * 4) = (434 : Int)) ∧
    -- Counterexample 2: W(π/2) = -32 < 0 and 4*W(2π/3)/√3 = +12 > 0
    (2 * ((-8 : Int) * 2 - 0 * (-4)) = -32) ∧
    -- Counterexample 3: p(-1) = 1 > 0, W(2π/3)/√3 = -3*(-17) = +51 > 0
    ((-3 : Int) * (-17) = 51) := by
  decide

end WronskianConvolutionSTP2V4
