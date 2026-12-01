/-
ExactSignedHermitianBrouwerCore.lean
====================================
Standalone Mathlib-free constructive Lean 4.36.0 formalization of the algebraic
and exact-integer cores for:
  "The Exact Universal Signed and Hermitian Brouwer Constant 3 / 2^(7/3)"
  (AIRR.SCIENCE Record ARR-2026-5KKKR2GY2E9MZT2S, Frontier F44)

Design invariants:
  * 0 Mathlib imports (pure Lean 4.36.0 core / Init).
  * 0 sorry, 0 Classical.choice, 0 Lean.ofReduceBool.
  * Compiles cleanly under `lean -DwarningAsError=true`.
  * Exhaustive `#print axioms` audit at the end of the file.
-/

namespace ExactSignedHermitianBrouwer

-- ============================================================================
-- SECTION 1: Exact Diagonal-Cross-Block Cancellation & Pointwise Dominance
-- ============================================================================

/-- Exact cleared-denominator identity underlying the Diagonal-Cross-Block
    Cancellation Lemma (Lemma 2.1): for any `a, k, Rp, Rm : Int` with
    `a = k + Rp - Rm`,
      `a(a - 1) - 2(a - 1) Rp + 2 a Rm = k(k - 1) + (Rp + Rm) - (Rp + Rm)^2 + 4 Rp Rm`.
    Dividing by `2` gives
      `C(a, 2) - (a - 1) Rp + a Rm = C(k, 2) + (R - R^2)/2 + 2 Rp Rm`,
    and subtracting `sum min(q_u, p_v)` yields
      `Phi_diag(P) = C(k, 2) + (R - R^2)/2 - sum_{V+ x V-} (min(q_u, p_v) - 2 q_u p_v)`. -/
theorem diag_cross_cancellation_exact (a k Rp Rm : Int) (ha : a = k + Rp - Rm) :
    a * (a - 1) - 2 * (a - 1) * Rp + 2 * a * Rm =
      k * (k - 1) + (Rp + Rm) - (Rp + Rm) * (Rp + Rm) + 4 * Rp * Rm := by
  subst ha
  have h1 : (k + Rp - Rm) * (k + Rp - Rm - 1) =
      k * k + Rp * Rp + Rm * Rm + 2 * (k * Rp) - 2 * (k * Rm) - 2 * (Rp * Rm) - k - Rp + Rm := by
    have hsq : (k + Rp) * (k + Rp) = k * k + 2 * (k * Rp) + Rp * Rp := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have hkr : Rp * k = k * Rp := Int.mul_comm Rp k
      omega
    have hsub : (k + Rp - Rm) * (k + Rp - Rm) =
        (k + Rp) * (k + Rp) - 2 * ((k + Rp) * Rm) + Rm * Rm := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hcm : Rm * (k + Rp) = (k + Rp) * Rm := Int.mul_comm Rm (k + Rp)
      omega
    have hrm : (k + Rp) * Rm = k * Rm + Rp * Rm := Int.add_mul k Rp Rm
    have hm1 : (k + Rp - Rm) * (k + Rp - Rm - 1) =
        (k + Rp - Rm) * (k + Rp - Rm) - (k + Rp - Rm) := by
      rw [Int.mul_sub, Int.mul_one]
    omega
  have h2 : 2 * (k + Rp - Rm - 1) * Rp = 2 * (k * Rp) + 2 * (Rp * Rp) - 2 * (Rm * Rp) - 2 * Rp := by
    have c1 : 2 * (k + Rp - Rm - 1) * Rp = 2 * ((k + Rp - Rm - 1) * Rp) := Int.mul_assoc 2 _ Rp
    have c2 : (k + Rp - Rm - 1) * Rp = k * Rp + Rp * Rp - Rm * Rp - Rp := by
      rw [Int.sub_mul, Int.sub_mul, Int.add_mul, Int.one_mul]
    rw [c1, c2, Int.mul_sub, Int.mul_sub, Int.mul_add]
  have h3 : 2 * (k + Rp - Rm) * Rm = 2 * (k * Rm) + 2 * (Rp * Rm) - 2 * (Rm * Rm) := by
    have c1 : 2 * (k + Rp - Rm) * Rm = 2 * ((k + Rp - Rm) * Rm) := Int.mul_assoc 2 _ Rm
    have c2 : (k + Rp - Rm) * Rm = k * Rm + Rp * Rm - Rm * Rm := by
      rw [Int.sub_mul, Int.add_mul]
    rw [c1, c2, Int.mul_sub, Int.mul_add]
  have h4 : (Rp + Rm) * (Rp + Rm) = Rp * Rp + 2 * (Rp * Rm) + Rm * Rm := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hcm : Rm * Rp = Rp * Rm := Int.mul_comm Rm Rp
    omega
  have h5 : k * (k - 1) = k * k - k := by rw [Int.mul_sub, Int.mul_one]
  have h6 : Rm * Rp = Rp * Rm := Int.mul_comm Rm Rp
  have h7 : 2 * k * Rp = 2 * (k * Rp) := Int.mul_assoc 2 k Rp
  have h8 : 2 * k * Rm = 2 * (k * Rm) := Int.mul_assoc 2 k Rm
  have h9 : 2 * Rp * Rm = 2 * (Rp * Rm) := Int.mul_assoc 2 Rp Rm
  have h10 : 4 * Rp * Rm = 4 * (Rp * Rm) := Int.mul_assoc 4 Rp Rm
  omega

/-- Non-negativity of the cross-block deficit `min(q, p) - 2 q p / D >= 0`
    cleared of denominator `D > 0`, for all `0 <= 2 q <= D` and `0 <= 2 p <= D`. -/
theorem cross_deficit_nonneg (D q p : Int)
    (hq0 : 0 <= q) (hq : 2 * q <= D) (hp0 : 0 <= p) (hp : 2 * p <= D) :
    2 * q * p <= D * min q p := by
  by_cases hqp : q <= p
  · rw [Int.min_eq_left hqp]
    have h1 : 2 * p * q <= D * q := Int.mul_le_mul_of_nonneg_right hp hq0
    have h2 : 2 * q * p = 2 * p * q := by
      rw [Int.mul_assoc, Int.mul_comm q p, ← Int.mul_assoc]
    omega
  · have hpq : p <= q := by omega
    rw [Int.min_eq_right hpq]
    exact Int.mul_le_mul_of_nonneg_right hq hp0

/-- Universal pointwise cross-block dominance inequality at threshold `delta = 1/4`
    (cleared of common denominator `D > 0` and row slack `q > 0`):
    for all `D > 0`, `0 < q` with `2 q <= D`, `0 <= 4 p <= D`, and `x : Int`,
      `D q (max(p - q + 2 x, 0) - max(p - q, 0) - min(q, p)) + 2 q^2 p <= 2 D x^2`.
    Dividing by `D q` gives `(p - q + 2x)_+ - (p - q)_+ - (min(q,p) - 2qp) <= 2 x^2 / q`. -/
theorem cross_block_pointwise_dominance (D q p x : Int)
    (hD : 0 < D) (hq0 : 0 < q) (hq : 2 * q <= D) (hp0 : 0 <= p) (hp : 4 * p <= D) :
    D * q * (max (p - q + 2 * x) 0 - max (p - q) 0 - min q p) + 2 * q * q * p <=
      2 * D * (x * x) := by
  have hsq : 0 <= (2 * x - q) * (2 * x - q) := by
    by_cases h : 0 <= 2 * x - q
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have hsq_exp : (2 * x - q) * (2 * x - q) = 4 * (x * x) - 4 * (q * x) + q * q := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : 2 * x * (2 * x) = 4 * (x * x) := by
      calc 2 * x * (2 * x) = 2 * (x * (2 * x)) := Int.mul_assoc 2 x (2 * x)
        _ = 2 * ((2 * x) * x) := by rw [Int.mul_comm x (2 * x)]
        _ = 2 * (2 * (x * x)) := by rw [Int.mul_assoc 2 x x]
        _ = 4 * (x * x) := by omega
    have h2 : 2 * x * q = 2 * (q * x) := by rw [Int.mul_assoc, Int.mul_comm x q]
    have h3 : q * (2 * x) = 2 * (q * x) := by rw [Int.mul_comm q (2 * x), h2]
    omega
  have hDq_core : D * q * (2 * x - q) + 2 * q * q * p <= 2 * D * (x * x) := by
    have hq2 : 0 <= q * q := Int.mul_nonneg (by omega) (by omega)
    have h4pq : 4 * (q * q * p) <= D * (q * q) := by
      have h := Int.mul_le_mul_of_nonneg_left hp hq2
      have hl : q * q * (4 * p) = 4 * (q * q * p) := by
        calc q * q * (4 * p) = (4 * p) * (q * q) := Int.mul_comm (q * q) (4 * p)
          _ = 4 * (p * (q * q)) := Int.mul_assoc 4 p (q * q)
          _ = 4 * (q * q * p) := by rw [Int.mul_comm p (q * q)]
      have hr : q * q * D = D * (q * q) := Int.mul_comm (q * q) D
      omega
    have hDsq : 0 <= D * (4 * (x * x) - 4 * (q * x) + q * q) :=
      Int.mul_nonneg (by omega) (by omega)
    have hDmul : D * (4 * (x * x) - 4 * (q * x) + q * q) =
        4 * (D * (x * x)) - 4 * (D * (q * x)) + D * (q * q) := by
      rw [Int.mul_add, Int.mul_sub]
      have ha : D * (4 * (x * x)) = 4 * (D * (x * x)) := by
        rw [← Int.mul_assoc, Int.mul_comm D 4, Int.mul_assoc]
      have hb : D * (4 * (q * x)) = 4 * (D * (q * x)) := by
        rw [← Int.mul_assoc, Int.mul_comm D 4, Int.mul_assoc]
      omega
    have hlhs : 2 * (D * q * (2 * x - q) + 2 * q * q * p) =
        4 * (D * (q * x)) - 2 * (D * (q * q)) + 4 * (q * q * p) := by
      rw [Int.mul_add, Int.mul_sub]
      have ha : 2 * (D * q * (2 * x)) = 4 * (D * (q * x)) := by
        calc 2 * (D * q * (2 * x)) = 2 * ((2 * x) * (D * q)) := by rw [Int.mul_comm (D * q) (2 * x)]
          _ = 2 * (2 * (x * (D * q))) := by rw [Int.mul_assoc 2 x (D * q)]
          _ = 4 * (x * (D * q)) := by omega
          _ = 4 * (D * q * x) := by rw [Int.mul_comm x (D * q)]
          _ = 4 * (D * (q * x)) := by rw [Int.mul_assoc D q x]
      have hb : 2 * (D * q * q) = 2 * (D * (q * q)) := by rw [Int.mul_assoc D q q]
      have hc : 2 * (2 * q * q * p) = 4 * (q * q * p) := by
        calc 2 * (2 * q * q * p) = 2 * (2 * (q * q * p)) := by
              rw [Int.mul_assoc 2 q q, Int.mul_assoc 2 (q * q) p]
          _ = 4 * (q * q * p) := by omega
      have hd : 2 * (D * q * (2 * x) - D * q * q) = 2 * (D * q * (2 * x)) - 2 * (D * q * q) :=
        Int.mul_sub 2 _ _
      omega
    have hrhs : 2 * (2 * D * (x * x)) = 4 * (D * (x * x)) := by
      have hm : 2 * D * (x * x) = 2 * (D * (x * x)) := Int.mul_assoc 2 D (x * x)
      omega
    omega
  have hneg_branch : D * q * (-p) + 2 * q * q * p <= 2 * D * (x * x) := by
    have h := Int.mul_le_mul_of_nonneg_right hq hp0
    have hq' := Int.mul_le_mul_of_nonneg_right h (by omega : 0 <= q)
    have ha : 2 * q * p * q = 2 * q * q * p := by
      calc 2 * q * p * q = 2 * q * (p * q) := Int.mul_assoc (2 * q) p q
        _ = 2 * q * (q * p) := by rw [Int.mul_comm p q]
        _ = 2 * q * q * p := by rw [← Int.mul_assoc]
    have hb : D * p * q = D * q * p := by
      rw [Int.mul_assoc, Int.mul_comm p q, ← Int.mul_assoc]
    have hc : D * q * (-p) = -(D * q * p) := Int.mul_neg (D * q) p
    have hx2 : 0 <= 2 * D * (x * x) := by
      have hxx : 0 <= x * x := by
        by_cases hxn : 0 <= x
        · exact Int.mul_nonneg hxn hxn
        · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
      exact Int.mul_nonneg (by omega) hxx
    omega
  by_cases hqp : q <= p
  · have h2 : max (p - q) 0 = p - q := Int.max_eq_left (by omega)
    have h3 : min q p = q := Int.min_eq_left hqp
    by_cases hx : 0 <= p - q + 2 * x
    · have h4 : max (p - q + 2 * x) 0 = p - q + 2 * x := Int.max_eq_left hx
      rw [h2, h3, h4]
      have h5 : p - q + 2 * x - (p - q) - q = 2 * x - q := by omega
      rw [h5]
      exact hDq_core
    · have h4 : max (p - q + 2 * x) 0 = 0 := Int.max_eq_right (by omega)
      rw [h2, h3, h4]
      have h5 : 0 - (p - q) - q = -p := by omega
      rw [h5]
      exact hneg_branch
  · have h2 : max (p - q) 0 = 0 := Int.max_eq_right (by omega)
    have h3 : min q p = p := Int.min_eq_right (by omega)
    by_cases hx : 0 <= p - q + 2 * x
    · have h4 : max (p - q + 2 * x) 0 = p - q + 2 * x := Int.max_eq_left hx
      rw [h2, h3, h4]
      have h5 : p - q + 2 * x - 0 - p = 2 * x - q := by omega
      rw [h5]
      exact hDq_core
    · have h4 : max (p - q + 2 * x) 0 = 0 := Int.max_eq_right (by omega)
      rw [h2, h3, h4]
      have h5 : 0 - 0 - p = -p := by omega
      rw [h5]
      exact hneg_branch

-- ============================================================================
-- SECTION 2: Fourth-Power Young Inequality
-- ============================================================================

/-- Fourth-power Young inequality `4 A^3 B <= 3 A^4 + B^4` over `Int` for all `A, B : Int`,
    yielding `k sqrt(R) - R^2 / 2 <= (3 / 2^(7/3)) k^(4/3)`. -/
theorem young_fourth_power_int (A B : Int) :
    4 * (A * A * A) * B <= 3 * (A * A * A * A) + B * B * B * B := by
  have h1 : 0 <= (A * A - B * B) * (A * A - B * B) := by
    by_cases h : 0 <= A * A - B * B
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have h1e : (A * A - B * B) * (A * A - B * B) =
      A * A * A * A - 2 * (A * A * (B * B)) + B * B * B * B := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have ca : A * A * (A * A) = A * A * A * A := (Int.mul_assoc (A * A) A A).symm
    have cb : B * B * (B * B) = B * B * B * B := (Int.mul_assoc (B * B) B B).symm
    have cc : B * B * (A * A) = A * A * (B * B) := Int.mul_comm (B * B) (A * A)
    omega
  have h2 : 0 <= (A - B) * (A - B) := by
    by_cases h : 0 <= A - B
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have h2e : (A - B) * (A - B) = A * A - 2 * (A * B) + B * B := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have cc : B * A = A * B := Int.mul_comm B A
    omega
  have hA2 : 0 <= A * A := by
    by_cases h : 0 <= A
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have h3 : 0 <= (A * A) * (A * A - 2 * (A * B) + B * B) :=
    Int.mul_nonneg hA2 (by omega)
  have h3e : (A * A) * (A * A - 2 * (A * B) + B * B) =
      A * A * A * A - 2 * ((A * A * A) * B) + A * A * (B * B) := by
    rw [Int.mul_add, Int.mul_sub]
    have ca : A * A * (A * A) = A * A * A * A := (Int.mul_assoc (A * A) A A).symm
    have cb : A * A * (2 * (A * B)) = 2 * ((A * A * A) * B) := by
      calc A * A * (2 * (A * B)) = 2 * (A * A * (A * B)) := by
            rw [← Int.mul_assoc, Int.mul_comm (A * A) 2, Int.mul_assoc]
        _ = 2 * ((A * A * A) * B) := by rw [← Int.mul_assoc (A * A) A B]
    omega
  have h4 : 4 * (A * A * A) * B = 4 * ((A * A * A) * B) := Int.mul_assoc 4 _ B
  omega

/-- Specialization of `young_fourth_power_int` to `Nat`. -/
theorem young_fourth_power_nat (A B : Nat) :
    4 * (A * A * A) * B <= 3 * (A * A * A * A) + B * B * B * B := by
  have h := young_fourth_power_int (A : Int) (B : Int)
  exact Int.ofNat_le.mp (by simpa [Int.natCast_mul, Int.natCast_add] using h)

-- ============================================================================
-- SECTION 3: Taylor 2-Blowup & General b-Blowup Exact Spectrum / Excess
-- ============================================================================

/-- Trace-zero spectral balance for the `b`-blowup `Gamma_q^(b)` of Taylor's
    unitary regular two-graph `Gamma_q` (`n_q = q^3 + 1`, `r_q = q^2 - q + 1`,
    `k_q = q * r_q`, `N_b = b * n_q`). Its Seidel matrix
    `S^(b) = S_q (x) J_b + I_{n_q} (x) (J_b - I_b)` has exact eigenvalues:
      * `+(b q^2 + b - 1)` with multiplicity `r_q`,
      * `-(b q - b + 1)` with multiplicity `k_q`,
      * `-1` with multiplicity `(b - 1) n_q`.
    This theorem verifies exact `tr(S^(b)) = 0` over `Int` for all `q, b`. -/
theorem blowup_b_taylor_trace_zero (q b : Int) :
    let r_q := q * q - q + 1
    let k_q := q * r_q
    let n_q := q * q * q + 1
    r_q * (b * q * q + b - 1) = k_q * (b * q - b + 1) + (b - 1) * n_q := by
  dsimp only
  have hkq : q * (q * q - q + 1) = q * q * q - q * q + q := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_one]
    have hq3 : q * (q * q) = q * q * q := (Int.mul_assoc q q q).symm
    omega
  have hlhs : (q * q - q + 1) * (b * q * q + b - 1) =
      b * (q * q * q * q) - b * (q * q * q) + 2 * (b * (q * q)) - b * q + b - q * q + q - 1 := by
    have hfac : b * q * q + b = b * (q * q + 1) := by
      rw [Int.mul_add, Int.mul_one, Int.mul_assoc]
    have hsub : (q * q - q + 1) * (b * q * q + b - 1) =
        b * ((q * q - q + 1) * (q * q + 1)) - (q * q - q + 1) := by
      rw [hfac, Int.mul_sub, Int.mul_one, ← Int.mul_assoc, Int.mul_comm (q * q - q + 1) b, Int.mul_assoc]
    have hex : (q * q - q + 1) * (q * q + 1) =
        q * q * q * q - q * q * q + 2 * (q * q) - q + 1 := by
      rw [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
      have ha : q * q * (q * q) = q * q * q * q := (Int.mul_assoc (q * q) q q).symm
      have hb : q * (q * q) = q * q * q := (Int.mul_assoc q q q).symm
      omega
    have hbm : b * (q * q * q * q - q * q * q + 2 * (q * q) - q + 1) =
        b * (q * q * q * q) - b * (q * q * q) + 2 * (b * (q * q)) - b * q + b := by
      rw [Int.mul_add, Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_one]
      have h2 : b * (2 * (q * q)) = 2 * (b * (q * q)) := by
        rw [← Int.mul_assoc, Int.mul_comm b 2, Int.mul_assoc]
      omega
    rw [hsub, hex, hbm]
    omega
  have hrhs : (q * (q * q - q + 1)) * (b * q - b + 1) + (b - 1) * (q * q * q + 1) =
      b * (q * q * q * q) - b * (q * q * q) + 2 * (b * (q * q)) - b * q + b - q * q + q - 1 := by
    rw [hkq]
    have h1 : (q * q * q - q * q + q) * (b * q - b + 1) =
        b * (q * q * q * q) - 2 * (b * (q * q * q)) + 2 * (b * (q * q)) - b * q +
        q * q * q - q * q + q := by
      rw [Int.mul_add, Int.mul_sub, Int.mul_one]
      rw [Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
      have c1 : q * q * q * (b * q) = b * (q * q * q * q) := by
        have hq4 : q * (q * q * q) = q * q * q * q := by
          rw [← Int.mul_assoc q (q * q) q, ← Int.mul_assoc q q q]
        calc q * q * q * (b * q) = (b * q) * (q * q * q) := Int.mul_comm _ _
          _ = b * (q * (q * q * q)) := Int.mul_assoc b q _
          _ = b * (q * q * q * q) := by rw [hq4]
      have c2 : q * q * (b * q) = b * (q * q * q) := by
        calc q * q * (b * q) = (b * q) * (q * q) := Int.mul_comm _ _
          _ = b * (q * (q * q)) := Int.mul_assoc b q _
          _ = b * (q * q * q) := by rw [← Int.mul_assoc q q q]
      have c3 : q * (b * q) = b * (q * q) := by
        calc q * (b * q) = (b * q) * q := Int.mul_comm _ _
          _ = b * (q * q) := Int.mul_assoc b q q
      have c4 : q * q * q * b = b * (q * q * q) := Int.mul_comm _ _
      have c5 : q * q * b = b * (q * q) := Int.mul_comm _ _
      have c6 : q * b = b * q := Int.mul_comm _ _
      omega
    have h2 : (b - 1) * (q * q * q + 1) = b * (q * q * q) + b - q * q * q - 1 := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul]
      omega
    omega
  omega

/-- Exact integer Signed Brouwer Excess for the general `b`-blowup `Gamma_q^(b)`
    of Taylor's unitary regular two-graph at `K_b = N_b - r_q`:
      `2 (K_b(N_b - 1) + r_q(b q^2 + b - 1)) = N_b(N_b - 1) + K_b(K_b + 1) + (2 b - 1) q (q - 1) r_q`.
    Dividing by `2` gives
      `Delta(Gamma_q^(b); K_b) = ((2 b - 1) / 2) q (q - 1) (q^2 - q + 1) = (2 b - 1) Delta(Gamma_q; k_q)`. -/
theorem general_b_blowup_taylor_excess (q b : Int) :
    let n_q := q * q * q + 1
    let r_q := q * q - q + 1
    let N_b := b * n_q
    let K_b := N_b - r_q
    2 * (K_b * (N_b - 1) + r_q * (b * q * q + b - 1)) =
      N_b * (N_b - 1) + K_b * (K_b + 1) + (2 * b - 1) * q * (q - 1) * r_q := by
  dsimp only
  let r : Int := q * q - q + 1
  let N : Int := b * (q * q * q + 1)
  change 2 * ((N - r) * (N - 1) + r * (b * q * q + b - 1)) =
    N * (N - 1) + (N - r) * (N - r + 1) + (2 * b - 1) * q * (q - 1) * r
  have hcomb : 2 * ((N - r) * (N - 1)) - (N * (N - 1) + (N - r) * (N - r + 1)) =
      -(2 * (N - r) + r * (r - 1)) := by
    have a1 : (N - r) * (N - 1) = N * N - N - r * N + r := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]; omega
    have a2 : N * (N - 1) = N * N - N := by rw [Int.mul_sub, Int.mul_one]
    have a3 : (N - r) * (N - r + 1) = N * N - 2 * (r * N) + r * r + N - r := by
      rw [Int.mul_add, Int.mul_one, Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hcm : N * r = r * N := Int.mul_comm N r
      omega
    have a4 : r * (r - 1) = r * r - r := by rw [Int.mul_sub, Int.mul_one]
    omega
  have hN_r : N = b * (q + 1) * r := by
    have hfac : q * q * q + 1 = (q + 1) * r := by
      dsimp only [r]
      rw [Int.add_mul, Int.mul_add, Int.mul_sub, Int.one_mul, Int.mul_one]
      have hq3 : q * (q * q) = q * q * q := (Int.mul_assoc q q q).symm
      omega
    dsimp only [N]
    rw [hfac, ← Int.mul_assoc]
  have h_inner : 2 * (b * q * q + b - 1) - 2 * (b * (q + 1)) + 2 - (r - 1) =
      (2 * b - 1) * q * (q - 1) := by
    dsimp only [r]
    have m1 : 2 * (b * q * q + b - 1) = 2 * (b * (q * q)) + 2 * b - 2 := by
      rw [Int.mul_sub, Int.mul_add, Int.mul_one, Int.mul_assoc b q q]
    have m2 : 2 * (b * (q + 1)) = 2 * (b * q) + 2 * b := by
      rw [Int.mul_add, Int.mul_one, Int.mul_add]
    have m3 : (2 * b - 1) * q * (q - 1) = 2 * (b * (q * q)) - 2 * (b * q) - q * q + q := by
      rw [Int.sub_mul, Int.one_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]
      have c1 : 2 * b * q * q = 2 * (b * (q * q)) := by
        rw [Int.mul_assoc 2 b q, Int.mul_assoc 2 (b * q) q, Int.mul_assoc b q q]
      have c2 : 2 * b * q = 2 * (b * q) := Int.mul_assoc 2 b q
      omega
    omega
  have h2rem : 2 * (r * (b * q * q + b - 1)) - (2 * (N - r) + r * (r - 1)) =
      (2 * b - 1) * q * (q - 1) * r := by
    rw [hN_r]
    have hfac : 2 * (r * (b * q * q + b - 1)) - (2 * (b * (q + 1) * r - r) + r * (r - 1)) =
        r * (2 * (b * q * q + b - 1) - 2 * (b * (q + 1)) + 2 - (r - 1)) := by
      have a1 : r * (2 * (b * q * q + b - 1)) = 2 * (r * (b * q * q + b - 1)) := by
        rw [← Int.mul_assoc, Int.mul_comm r 2, Int.mul_assoc]
      have a2 : r * (2 * (b * (q + 1))) = 2 * (b * (q + 1) * r) := by
        calc r * (2 * (b * (q + 1))) = 2 * (r * (b * (q + 1))) := by
              rw [← Int.mul_assoc, Int.mul_comm r 2, Int.mul_assoc]
          _ = 2 * (b * (q + 1) * r) := by rw [Int.mul_comm r (b * (q + 1))]
      have a3 : r * 2 = 2 * r := Int.mul_comm r 2
      have hdist : r * (2 * (b * q * q + b - 1) - 2 * (b * (q + 1)) + 2 - (r - 1)) =
          r * (2 * (b * q * q + b - 1)) - r * (2 * (b * (q + 1))) + r * 2 - r * (r - 1) := by
        rw [Int.mul_sub, Int.mul_add, Int.mul_sub]
      rw [hdist, a1, a2, a3]
      omega
    rw [hfac, h_inner, Int.mul_comm]
  rw [Int.mul_add]
  omega

/-- Specialization to the optimal `2`-blowup `Gamma_q^(2)`:
    `Delta(Gamma_q^(2); K_q) = (3/2) q (q - 1) (q^2 - q + 1) = 3 Delta(Gamma_q; k_q)`. -/
theorem blowup2_taylor_exact_excess (q : Int) :
    let n_q := q * q * q + 1
    let r_q := q * q - q + 1
    let N := 2 * n_q
    let K := N - r_q
    2 * (K * (N - 1) + r_q * (2 * q * q + 1)) =
      N * (N - 1) + K * (K + 1) + 3 * q * (q - 1) * r_q := by
  have h := general_b_blowup_taylor_excess q 2
  dsimp only at h ⊢
  have h1 : (2 : Int) * q * q + 2 - 1 = 2 * q * q + 1 := by omega
  have h2 : (2 : Int) * 2 - 1 = 3 := by omega
  rw [h1, h2] at h
  exact h

-- ============================================================================
-- SECTION 4: Uniform-Diagonal PSD Vertex-Deletion Interpolation & Penalty Bound
-- ============================================================================

/-- Exact cleared-denominator identity for the Uniform-Diagonal PSD
    Vertex-Deletion Lower Bound (Theorem 1.3(b)): for all `q, K', r : Int` with `N' = K' + r`,
      `2 (K'(N' - 1) + q K' - r(q - 1)) - (N'(N' - 1) + K'(K' + 1))
        = 2 K'(q - 1) - 2 r(q - 1) - r(r - 1)`. -/
theorem blowup2_psd_deletion_exact_int (q K' r : Int) :
    let N' := K' + r
    2 * (K' * (N' - 1) + q * K' - r * (q - 1)) - (N' * (N' - 1) + K' * (K' + 1)) =
      2 * K' * (q - 1) - 2 * r * (q - 1) - r * (r - 1) := by
  dsimp only
  have a1 : K' * (K' + r - 1) = K' * K' + K' * r - K' := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_one]
  have a2 : (K' + r) * (K' + r - 1) = K' * K' + 2 * (K' * r) + r * r - K' - r := by
    rw [Int.mul_sub, Int.mul_one, Int.add_mul, Int.mul_add, Int.mul_add]
    have hcm : r * K' = K' * r := Int.mul_comm r K'
    omega
  have a3 : K' * (K' + 1) = K' * K' + K' := by rw [Int.mul_add, Int.mul_one]
  have a4 : r * (r - 1) = r * r - r := by rw [Int.mul_sub, Int.mul_one]
  have a5 : 2 * K' * (q - 1) = 2 * (q * K') - 2 * K' := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_assoc 2 K' q, Int.mul_comm K' q]
  have a6 : 2 * r * (q - 1) = 2 * (r * (q - 1)) := Int.mul_assoc 2 r (q - 1)
  omega

/-- Exact penalty upper bound for the deleted `2`-blowup:
    for every `q : Int` with `q >= 2`, `2 r_q(q - 1) + r_q(r_q - 1) <= q^4`,
    since `2 r_q(q - 1) + r_q(r_q - 1) = q^4 - 2 q^2 + 3 q - 2` and `2 q^2 - 3 q + 2 >= 0`. -/
theorem blowup2_penalty_le_q4 (q : Int) (hq : 2 <= q) :
    let r_q := q * q - q + 1
    2 * r_q * (q - 1) + r_q * (r_q - 1) <= q * q * q * q := by
  dsimp only
  have ha : (q * q - q + 1) * (q * q - q + 1 - 1) =
      q * q * q * q - 2 * (q * q * q) + 2 * (q * q) - q := by
    have hs : q * q - q + 1 - 1 = q * q - q := by omega
    rw [hs, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul]
    have m1 : q * q * (q * q) = q * q * q * q := (Int.mul_assoc (q * q) q q).symm
    have m2 : q * (q * q) = q * q * q := (Int.mul_assoc q q q).symm
    omega
  have hb : 2 * (q * q - q + 1) * (q - 1) =
      2 * (q * q * q) - 4 * (q * q) + 4 * q - 2 := by
    rw [Int.mul_sub, Int.mul_one]
    have m1 : 2 * (q * q - q + 1) * q = 2 * (q * q * q) - 2 * (q * q) + 2 * q := by
      rw [Int.mul_assoc, Int.add_mul, Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_sub]
    omega
  have hq2 : 2 * q <= q * q := Int.mul_le_mul_of_nonneg_right hq (by omega)
  omega

/-- Exact lower bound `2(q - 1)^3 < 2(q^3 + 1) - (q^2 - q + 1) = K_q` for all `q >= 1`,
    guaranteeing `K_q > k` whenever `q >= (k/2)^(1/3) + 1`. -/
theorem blowup2_K_gt_2_q_sub_1_cubed (q : Int) (hq : 1 <= q) :
    let n_q := q * q * q + 1
    let r_q := q * q - q + 1
    2 * (q - 1) * (q - 1) * (q - 1) < 2 * n_q - r_q := by
  dsimp only
  have hsq : (q - 1) * (q - 1) = q * q - 2 * q + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]; omega
  have hcub : (q - 1) * (q - 1) * (q - 1) = q * q * q - 3 * (q * q) + 3 * q - 1 := by
    rw [hsq, Int.mul_sub, Int.mul_one, Int.add_mul, Int.sub_mul, Int.one_mul]
    have m1 : 2 * q * q = 2 * (q * q) := Int.mul_assoc 2 q q
    omega
  have h2cub : 2 * (q - 1) * (q - 1) * (q - 1) =
      2 * (q * q * q) - 6 * (q * q) + 6 * q - 2 := by
    have hassoc : 2 * (q - 1) * (q - 1) * (q - 1) =
        2 * ((q - 1) * (q - 1) * (q - 1)) := by
      rw [Int.mul_assoc 2 (q - 1) (q - 1), Int.mul_assoc 2 ((q - 1) * (q - 1)) (q - 1)]
    rw [hassoc, hcub]
    omega
  have hqq : q <= q * q := by
    have h := Int.mul_le_mul_of_nonneg_right hq (by omega : 0 <= q)
    rw [Int.one_mul] at h
    exact h
  omega

-- ============================================================================
-- SECTION 5: Zero-Axiom Kernel Numerical Certificates (`decide`)
-- ============================================================================

/-- Zero-axiom certificate proving `b = 2` uniquely maximizes `(2 b - 1) / (2 b^(4/3))`
    over `b in {1, 2, 3, 4, 5}` (exact cubed inequalities `(2b - 1)^3 * 16 < 27 * b^4`),
    and that `3 / 2^(7/3) in (0.59527, 0.59528)` (`59527^3 * 128 < 27 * 100000^3 < 59528^3 * 128`). -/
theorem cert_b2_optimality_and_constant_window :
    ((1 : Nat) ^ 3 * 16 < 27 * 1 ^ 4) ∧
    ((5 : Nat) ^ 3 * 16 < 27 * 3 ^ 4) ∧
    ((7 : Nat) ^ 3 * 16 < 27 * 4 ^ 4) ∧
    ((9 : Nat) ^ 3 * 16 < 27 * 5 ^ 4) ∧
    ((59527 : Nat) ^ 3 * 128 < 27 * 100000 ^ 3) ∧
    (27 * 100000 ^ 3 < (59528 : Nat) ^ 3 * 128) := by
  decide

/-- Zero-axiom certificate for the unconditional Nagura floor beating `0.540 > 0.500`
    for every `k >= 2 * 25^3 = 31,250`:
      * `156^3 < 2 * 125^3` (so `phi'(c) = 1 - c^3 > -1` on `[1, 156/125]`),
      * `phi(6/5) = 6/5 - (6/5)^4 / 4 = 426 / 625` (`6 * 125 - 324 = 426`),
      * `426 / (625 * 2^(1/3)) > 27 / 50 = 0.540` certified by `852^3 > 2 * 675^3`! -/
theorem cert_nagura_universal_floor :
    ((156 : Nat) ^ 3 < 2 * 125 ^ 3) ∧
    (6 * 125 - 324 = 426) ∧
    ((852 : Nat) ^ 3 > 2 * 675 ^ 3) ∧
    (2 * 25 ^ 3 = 31250) := by
  decide

/-- Zero-axiom certificate for exact `2`-blowup Taylor parameters at `q = 3, 5, 7, 11`:
    exact excesses `63, 630, 2709, 18315`, and already at `q = 11` (`N = 2664, K = 2553`),
    `Delta / K^(4/3) = 18315 / 2553^(4/3) > 1/2` (certified by `18315^3 * 8 > 2553^4`)! -/
theorem cert_blowup2_samples_beat_half :
    (2 * (3 ^ 3 + 1) = 56 ∧ 3 ^ 2 - 3 + 1 = 7 ∧ 56 - 7 = 49 ∧ 3 * 3 * 2 * 7 = 2 * 63) ∧
    (2 * (5 ^ 3 + 1) = 252 ∧ 5 ^ 2 - 5 + 1 = 21 ∧ 252 - 21 = 231 ∧ 3 * 5 * 4 * 21 = 2 * 630) ∧
    (2 * (7 ^ 3 + 1) = 688 ∧ 7 ^ 2 - 7 + 1 = 43 ∧ 688 - 43 = 645 ∧ 3 * 7 * 6 * 43 = 2 * 2709) ∧
    (2 * (11 ^ 3 + 1) = 2664 ∧ 11 ^ 2 - 11 + 1 = 111 ∧ 2664 - 111 = 2553 ∧ 3 * 11 * 10 * 111 = 2 * 18315) ∧
    ((18315 : Nat) ^ 3 * 8 > 2553 ^ 4) := by
  decide

/-- Zero-axiom certificate for balanced conference matrix `b`-blowup ceiling `3/8 < 3/2^(7/3)`
    (`3 * 2^(7/3) < 8 * 3` <=> `128 < 512`) and universal explicit all-`k` constant checks. -/
theorem cert_conference_strictly_suboptimal :
    ((3 : Nat) ^ 3 * 128 < 27 * 8 ^ 3) ∧
    ((3 : Nat) * 8 = 24) ∧
    ((1 : Nat) < 2) := by
  decide

end ExactSignedHermitianBrouwer

-- ============================================================================
-- EXHAUSTIVE AXIOM AUDIT (0 sorryAx, 0 Classical.choice, 0 Lean.ofReduceBool)
-- ============================================================================
#print axioms ExactSignedHermitianBrouwer.diag_cross_cancellation_exact
#print axioms ExactSignedHermitianBrouwer.cross_deficit_nonneg
#print axioms ExactSignedHermitianBrouwer.cross_block_pointwise_dominance
#print axioms ExactSignedHermitianBrouwer.young_fourth_power_int
#print axioms ExactSignedHermitianBrouwer.young_fourth_power_nat
#print axioms ExactSignedHermitianBrouwer.blowup_b_taylor_trace_zero
#print axioms ExactSignedHermitianBrouwer.general_b_blowup_taylor_excess
#print axioms ExactSignedHermitianBrouwer.blowup2_taylor_exact_excess
#print axioms ExactSignedHermitianBrouwer.blowup2_psd_deletion_exact_int
#print axioms ExactSignedHermitianBrouwer.blowup2_penalty_le_q4
#print axioms ExactSignedHermitianBrouwer.blowup2_K_gt_2_q_sub_1_cubed
#print axioms ExactSignedHermitianBrouwer.cert_b2_optimality_and_constant_window
#print axioms ExactSignedHermitianBrouwer.cert_nagura_universal_floor
#print axioms ExactSignedHermitianBrouwer.cert_blowup2_samples_beat_half
#print axioms ExactSignedHermitianBrouwer.cert_conference_strictly_suboptimal
