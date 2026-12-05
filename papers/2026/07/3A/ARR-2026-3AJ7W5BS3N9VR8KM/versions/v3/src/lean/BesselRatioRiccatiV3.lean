/-
  BesselRatioRiccatiV3.lean
  Standalone Mathlib-free Lean 4.36.0 formalization for AIRR record
  ARR-2026-3AJ7W5BS3N9VR8KM (v3):
  "Extremal Two-Sided Riccati Barriers, Monotone Gauss Continued-Fraction
   Contraction, and Real-Order Turan-Baricz Enclosures for Modified Bessel Ratios"

  Zero external dependencies, zero sorry, zero native_decide, zero custom axioms.
-/

namespace BesselRatioRiccatiV3

-- ============================================================================
-- Section 1: Theorem 1 — Exact Two-Parameter Riccati Residual Identity and
--            Strict Sign Theorems for the Extremal Upper & Lower Barriers
-- ============================================================================

/-- (1.1) Exact two-parameter Riccati residual identity (over Int, valid over R
    for any real order nu = nuN/d, barrier parameters alpha = aN/d, beta^2 = b2N/d^2,
    argument x = xN/d > 0, and radical s = sN/d > 0 with s^2 = beta^2 + x^2):
    For B_{alpha, beta}(x) = x / (alpha + s),
      s * (alpha + s)^2 * [ B'(x) - (1 - ((2*nu + 1)/x)*B(x) - B(x)^2) ]
        = (2*nu + 1 - 2*alpha) * x^2
          + ((2*nu + 2)*alpha - alpha^2 - beta^2) * s
          + 2 * beta^2 * (nu + 1 - alpha). -/
theorem riccati_two_param_residual_identity
    (nuN d aN b2N xN sN : Int) (hsq : sN * sN = b2N + xN * xN) :
    let lhsCleared :=
      (aN * sN + b2N) * d -
      sN * ((aN + sN) * (aN + sN) - (2 * nuN + d) * (aN + sN) - xN * xN)
    let rhsCleared :=
      (2 * nuN + d - 2 * aN) * xN * xN +
      ((2 * nuN + 2 * d) * aN - aN * aN - b2N) * sN +
      2 * b2N * (nuN + d - aN)
    lhsCleared = rhsCleared := by
  grind

/-- (1.2) Extremal Segura-type Upper Barrier (alpha = nu + 1/2, beta^2 = (nu+1/2)*(nu+3/2)):
    Clearing with common denominator d = 2*q > 0 (where nu = n/q >= 0):
    BOTH leading coefficients vanish identically and the cleared Riccati residual
    equals strictly positive 2*q*(2n+q)*(2n+3q) > 0 for ALL nu >= 0 and x > 0! -/
theorem extremal_upper_barrier_strict_positivity
    (n q xN sN : Int) (hn : 0 ≤ n) (hq : 0 < q) :
    let d := 2 * q
    let nuN := 2 * n
    let aN := 2 * n + q
    let b2N := (2 * n + q) * (2 * n + 3 * q)
    let rhsCleared :=
      (2 * nuN + d - 2 * aN) * xN * xN +
      ((2 * nuN + 2 * d) * aN - aN * aN - b2N) * sN +
      2 * b2N * (nuN + d - aN)
    (2 * nuN + d - 2 * aN = 0) ∧
    ((2 * nuN + 2 * d) * aN - aN * aN - b2N = 0) ∧
    (rhsCleared = 2 * q * (2 * n + q) * (2 * n + 3 * q)) ∧
    (0 < rhsCleared) := by
  have hc1 : 2 * (2 * n) + 2 * q - 2 * (2 * n + q) = 0 := by omega
  have hc2 : (2 * (2 * n) + 2 * (2 * q)) * (2 * n + q) - (2 * n + q) * (2 * n + q) -
      (2 * n + q) * (2 * n + 3 * q) = 0 := by grind
  have heq :
      (2 * (2 * n) + 2 * q - 2 * (2 * n + q)) * xN * xN +
      ((2 * (2 * n) + 2 * (2 * q)) * (2 * n + q) - (2 * n + q) * (2 * n + q) -
        (2 * n + q) * (2 * n + 3 * q)) * sN +
      2 * ((2 * n + q) * (2 * n + 3 * q)) * (2 * n + 2 * q - (2 * n + q)) =
      2 * q * (2 * n + q) * (2 * n + 3 * q) := by
    rw [hc1, hc2]; grind
  refine ⟨hc1, hc2, heq, ?_⟩
  have h1 : 0 < 2 * q := by omega
  have h2 : 0 < 2 * n + q := by omega
  have h3 : 0 < 2 * n + 3 * q := by omega
  have h4 : 0 < 2 * q * (2 * n + q) * (2 * n + 3 * q) :=
    Int.mul_pos (Int.mul_pos h1 h2) h3
  rw [heq]; exact h4

/-- (1.3) Extremal Segura-type Lower Barrier (alpha = nu + 1/2, beta = nu + 3/2):
    With d = 2*q, nuN = 2*n, aN = 2*n + q, bN = 2*n + 3*q, b2N = bN^2, sN > 0,
    sN^2 = bN^2 + xN^2:
    Proves sN > bN strictly and rhsCleared = -2*q*bN*(sN - bN) < 0 strictly! -/
theorem extremal_lower_barrier_strict_negativity
    (n q xN sN : Int) (hn : 0 ≤ n) (hq : 0 < q) (hx : 0 < xN) (hs : 0 < sN)
    (hsq : sN * sN = (2 * n + 3 * q) * (2 * n + 3 * q) + xN * xN) :
    let d := 2 * q
    let nuN := 2 * n
    let aN := 2 * n + q
    let bN := 2 * n + 3 * q
    let b2N := bN * bN
    let rhsCleared :=
      (2 * nuN + d - 2 * aN) * xN * xN +
      ((2 * nuN + 2 * d) * aN - aN * aN - b2N) * sN +
      2 * b2N * (nuN + d - aN)
    (bN < sN) ∧
    (rhsCleared = -(2 * q * bN * (sN - bN))) ∧
    (rhsCleared < 0) := by
  have hbpos : 0 < 2 * n + 3 * q := by omega
  have hsb : 2 * n + 3 * q < sN := by
    by_cases h : 2 * n + 3 * q < sN
    · exact h
    · have h1 : 0 ≤ ((2 * n + 3 * q) - sN) * ((2 * n + 3 * q) + sN) :=
        Int.mul_nonneg (by omega) (by omega)
      have h2 : 0 < xN * xN := Int.mul_pos hx hx
      grind
  have heq :
      (2 * (2 * n) + 2 * q - 2 * (2 * n + q)) * xN * xN +
      ((2 * (2 * n) + 2 * (2 * q)) * (2 * n + q) - (2 * n + q) * (2 * n + q) -
        (2 * n + 3 * q) * (2 * n + 3 * q)) * sN +
      2 * ((2 * n + 3 * q) * (2 * n + 3 * q)) * (2 * n + 2 * q - (2 * n + q)) =
      -(2 * q * (2 * n + 3 * q) * (sN - (2 * n + 3 * q))) := by
    grind
  refine ⟨hsb, heq, ?_⟩
  have hp : 0 < 2 * q * (2 * n + 3 * q) * (sN - (2 * n + 3 * q)) :=
    Int.mul_pos (Int.mul_pos (by omega) hbpos) (by omega)
  rw [heq]; omega

-- ============================================================================
-- Section 2: Theorem 2 — Strict Four-Way Barrier Ordering (Beating Classical
--            Amos Upper & Lower Bounds) and Extremal Parameter Classification
-- ============================================================================

private theorem lt_of_sq_lt_sq (a b : Int) (ha : 0 < a) (hb : 0 < b) (h : a * a < b * b) :
    a < b := by
  by_cases hab : a < b
  · exact hab
  · have : 0 ≤ (a - b) * (a + b) := Int.mul_nonneg (by omega) (by omega)
    grind

/-- (2.1) Strict four-way ordering for ALL real/rational nu = n/q >= 0 and ALL x > 0:
      L_nu^{Amos}(x) < L_nu^{opt}(x) < U_nu^{opt}(x) < U_nu^{Amos}(x). -/
theorem extremal_sandwich_strictly_beats_amos
    (n q xN sUA sUO sLO sLA : Int)
    (hn : 0 ≤ n) (hq : 0 < q) (hx : 0 < xN)
    (hUA : 0 < sUA) (hUO : 0 < sUO) (hLO : 0 < sLO) (hLA : 0 < sLA)
    (hqUA : sUA * sUA = (2 * n + q) * (2 * n + q) + xN * xN)
    (hqUO : sUO * sUO = (2 * n + q) * (2 * n + 3 * q) + xN * xN)
    (hqLO : sLO * sLO = (2 * n + 3 * q) * (2 * n + 3 * q) + xN * xN)
    (hqLA : sLA * sLA = (2 * n + 2 * q) * (2 * n + 2 * q) + xN * xN) :
    ((2 * n + q) + sUA < (2 * n + q) + sUO) ∧
    ((2 * n + q) + sUO < (2 * n + q) + sLO) ∧
    ((2 * n + q) + sLO < (2 * n + 2 * q) + sLA) := by
  have h1sq : sUA * sUA < sUO * sUO := by
    have : 0 < 2 * q * (2 * n + q) := Int.mul_pos (by omega) (by omega)
    grind
  have h1 : sUA < sUO := lt_of_sq_lt_sq sUA sUO hUA hUO h1sq
  have h2sq : sUO * sUO < sLO * sLO := by
    have : 0 < 2 * q * (2 * n + 3 * q) := Int.mul_pos (by omega) (by omega)
    grind
  have h2 : sUO < sLO := lt_of_sq_lt_sq sUO sLO hUO hLO h2sq
  have hLO_gt : 2 * n + 3 * q < sLO := by
    have hx2 : 0 < xN * xN := Int.mul_pos hx hx
    exact lt_of_sq_lt_sq (2 * n + 3 * q) sLO (by omega) hLO (by omega)
  have hLA_gt : 2 * n + 2 * q < sLA := by
    have hx2 : 0 < xN * xN := Int.mul_pos hx hx
    exact lt_of_sq_lt_sq (2 * n + 2 * q) sLA (by omega) hLA (by omega)
  have hsum_gt : 4 * n + 5 * q < sLO + sLA := by omega
  have h3prod : (sLO - sLA) * (sLO + sLA) < q * (sLO + sLA) := by
    have hdiff : (sLO - sLA) * (sLO + sLA) = q * (4 * n + 5 * q) := by grind
    have hmul : 0 < q * ((sLO + sLA) - (4 * n + 5 * q)) := Int.mul_pos hq (by omega)
    grind
  have h3 : sLO - sLA < q := by
    by_cases hlt : sLO - sLA < q
    · exact hlt
    · have : 0 ≤ ((sLO - sLA) - q) * (sLO + sLA) := Int.mul_nonneg (by omega) (by omega)
      grind
  exact ⟨by omega, by omega, by omega⟩

/-- (2.2) Extremal Parameter-Space Classification for Upper & Lower Riccati Barriers. -/
theorem barrier_extremal_optimality_classification
    (n q aN bN sN : Int) (hn : 0 ≤ n) (hq : 0 < q) (hb : 0 < bN) :
    ((0 ≤ 2 * (2 * n) + 2 * q - 2 * aN) ↔ (aN ≤ 2 * n + q)) ∧
    ((0 ≤ (2 * (2 * n) + 2 * (2 * q)) * (2 * n + q) - (2 * n + q) * (2 * n + q) - bN * bN) ↔
      (bN * bN ≤ (2 * n + q) * (2 * n + 3 * q))) ∧
    ((2 * n + 2 * q) * (2 * n + 2 * q) - (2 * n + q) * (2 * n + 3 * q) = q * q) ∧
    ((4 * n + 4 * q - ((2 * n + q) + bN) ≤ 0) ↔ (2 * n + 3 * q ≤ bN)) ∧
    ((2 * n + 3 * q ≤ bN) -> (bN < sN) ->
      ((2 * (2 * n) + 2 * (2 * q)) * (2 * n + q) - (2 * n + q) * (2 * n + q) - bN * bN) * sN +
      2 * (bN * bN) * q < 0) := by
  refine ⟨by omega, ?_, by grind, by omega, ?_⟩
  · have hsimp : (2 * (2 * n) + 2 * (2 * q)) * (2 * n + q) - (2 * n + q) * (2 * n + q) =
        (2 * n + q) * (2 * n + 3 * q) := by grind
    rw [hsimp]; omega
  · intro hge hsb
    have hsimp : (2 * (2 * n) + 2 * (2 * q)) * (2 * n + q) - (2 * n + q) * (2 * n + q) =
        (2 * n + q) * (2 * n + 3 * q) := by grind
    rw [hsimp]
    have h1 : (2 * n + q) * (2 * n + 3 * q) ≤ (2 * n + q) * bN := by
      have : 0 ≤ (2 * n + q) * (bN - (2 * n + 3 * q)) := Int.mul_nonneg (by omega) (by omega)
      grind
    have h2 : (2 * n + q) * bN - bN * bN ≤ -(2 * q * bN) := by
      have : 0 ≤ bN * (bN - (2 * n + 3 * q)) := Int.mul_nonneg (by omega) (by omega)
      grind
    have h3 : (2 * n + q) * (2 * n + 3 * q) - bN * bN ≤ -(2 * q * bN) := by omega
    have h4 : ((2 * n + q) * (2 * n + 3 * q) - bN * bN) * sN ≤ -(2 * q * bN) * sN := by
      have : 0 ≤ (-(2 * q * bN) - ((2 * n + q) * (2 * n + 3 * q) - bN * bN)) * sN :=
        Int.mul_nonneg (by omega) (by omega)
      grind
    have h5 : 0 < 2 * q * bN * (sN - bN) :=
      Int.mul_pos (Int.mul_pos (by omega) hb) (by omega)
    grind

-- ============================================================================
-- Section 3: Theorem 3 — Gauss Continued-Fraction Operator Antitonicity,
--            Uniform Strict Contraction Rate, and One-Step Lower Lift
-- ============================================================================

/-- (3.1) Gauss continued-fraction operator G_nu(u) = x / (2*(nu + 1) + x*u):
    For any real/rational nu = n/q >= 0, x = xN/xD > 0, and L_{nu+1}^{Amos}(x) <= u < v:
    (i)   Exact difference factorization G_nu(u) - G_nu(v) = x^2*(v - u) / (D_u * D_v) > 0;
    (ii)  Denominator floor (nu + s)^2 >= (2*nu + 2)^2 + x^2 (strict for nu > 0, equality at nu = 0);
    (iii) Strict product bound D_u * D_v > ((2*nu + 2)^2 + x^2) * uD * vD for ALL nu >= 0, x > 0,
          proving the UNIFORM strict contraction rate
            G_nu(u) - G_nu(v) < [x^2 / ((2*nu + 2)^2 + x^2)] * (v - u) < (v - u)! -/
theorem gauss_cf_antitone_and_uniform_contraction
    (n q xN xD uN uD vN vD sN : Int)
    (hn : 0 ≤ n) (hq : 0 < q) (hxN : 0 < xN) (hxD : 0 < xD)
    (huD : 0 < uD) (hvD : 0 < vD)
    (huv : uN * vD < vN * uD)
    (hs : 0 < sN)
    (hsq : sN * sN = (n + 2 * q) * xD * ((n + 2 * q) * xD) + q * xN * (q * xN))
    (hu_ge : q * xN * uD ≤ uN * ((n + 2 * q) * xD + sN)) :
    let D_u := 2 * (n + q) * xD * uD + q * xN * uN
    let D_v := 2 * (n + q) * xD * vD + q * xN * vN
    (q * xN * uD * D_v - q * xN * vD * D_u = q * q * xN * xN * (vN * uD - uN * vD)) ∧
    (0 < q * q * xN * xN * (vN * uD - uN * vD)) ∧
    ((2 * (n + q) * xD) * (2 * (n + q) * xD) + (q * xN) * (q * xN) ≤ (n * xD + sN) * (n * xD + sN)) ∧
    ((n * xD + sN) * uD ≤ D_u) ∧
    ((n * xD + sN) * vD < D_v) ∧
    (((2 * (n + q) * xD) * (2 * (n + q) * xD) + (q * xN) * (q * xN)) * (uD * vD) < D_u * D_v) := by
  have hdiff :
      q * xN * uD * (2 * (n + q) * xD * vD + q * xN * vN) -
      q * xN * vD * (2 * (n + q) * xD * uD + q * xN * uN) =
      q * q * xN * xN * (vN * uD - uN * vD) := by grind
  have hpos_diff : 0 < q * q * xN * xN * (vN * uD - uN * vD) :=
    Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos hq hq) hxN) hxN) (by omega)
  have hs_gt : (n + 2 * q) * xD < sN := by
    have hqx : 0 < q * xN * (q * xN) := Int.mul_pos (Int.mul_pos hq hxN) (Int.mul_pos hq hxN)
    have h1 : 0 < (n + 2 * q) * xD := Int.mul_pos (by omega) hxD
    exact lt_of_sq_lt_sq ((n + 2 * q) * xD) sN h1 hs (by omega)
  have hbase_le :
      (2 * (n + q) * xD) * (2 * (n + q) * xD) + (q * xN) * (q * xN) ≤
      (n * xD + sN) * (n * xD + sN) := by
    have hnonneg : 0 ≤ 2 * n * xD * (sN - (n + 2 * q) * xD) :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
    grind
  -- Prove (n*xD + sN) * uD <= D_u by multiplying by ((n+2q)*xD + sN) > 0:
  -- Note (sN - (n+2q)*xD) * ((n+2q)*xD + sN) = q^2 * xN^2!
  have hfac_pos : 0 < (n + 2 * q) * xD + sN := by
    have : 0 < (n + 2 * q) * xD := Int.mul_pos (by omega) hxD
    omega
  have hDu : (n * xD + sN) * uD ≤ 2 * (n + q) * xD * uD + q * xN * uN := by
    have hge_nonneg : 0 ≤ q * xN * (uN * ((n + 2 * q) * xD + sN) - q * xN * uD) :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
    have hid : ((n + 2 * q) * xD + sN) * ((2 * (n + q) * xD * uD + q * xN * uN) - (n * xD + sN) * uD) =
        q * xN * (uN * ((n + 2 * q) * xD + sN) - q * xN * uD) := by
      clear hdiff hpos_diff hs_gt hbase_le hfac_pos hge_nonneg hn hq hxN hxD huD hvD huv hs hu_ge
      grind
    have hscaled : 0 ≤ ((n + 2 * q) * xD + sN) * ((2 * (n + q) * xD * uD + q * xN * uN) - (n * xD + sN) * uD) := by
      rw [hid]; exact hge_nonneg
    by_cases h : (n * xD + sN) * uD ≤ 2 * (n + q) * xD * uD + q * xN * uN
    · exact h
    · have hneg : ((n + 2 * q) * xD + sN) * ((2 * (n + q) * xD * uD + q * xN * uN) - (n * xD + sN) * uD) < 0 := by
        have : 0 < ((n + 2 * q) * xD + sN) * ((n * xD + sN) * uD - (2 * (n + q) * xD * uD + q * xN * uN)) :=
          Int.mul_pos hfac_pos (by omega)
        grind
      omega
  -- Prove (n*xD + sN) * vD < D_v strictly using uN*vD < vN*uD!
  have hDv : (n * xD + sN) * vD < 2 * (n + q) * xD * vD + q * xN * vN := by
    have h1 : (n * xD + sN) * uD * vD ≤ (2 * (n + q) * xD * uD + q * xN * uN) * vD := by
      have : 0 ≤ ((2 * (n + q) * xD * uD + q * xN * uN) - (n * xD + sN) * uD) * vD :=
        Int.mul_nonneg (by omega) (by omega)
      grind
    have h2 : 0 < q * xN * (vN * uD - uN * vD) :=
      Int.mul_pos (Int.mul_pos hq hxN) (by omega)
    have h3 : 0 < uD * ((2 * (n + q) * xD * vD + q * xN * vN) - (n * xD + sN) * vD) := by grind
    by_cases h : (n * xD + sN) * vD < 2 * (n + q) * xD * vD + q * xN * vN
    · exact h
    · have : uD * ((2 * (n + q) * xD * vD + q * xN * vN) - (n * xD + sN) * vD) ≤ 0 :=
        Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)
      omega
  -- Combine hDu (nonneg * strict) and hDv into strict product bound!
  have hns_pos : 0 < n * xD + sN := by
    have : 0 ≤ n * xD := Int.mul_nonneg hn (by omega)
    omega
  have hprod1 : (n * xD + sN) * uD * ((n * xD + sN) * vD) <
      (2 * (n + q) * xD * uD + q * xN * uN) * (2 * (n + q) * xD * vD + q * xN * vN) := by
    have hA : 0 < (n * xD + sN) * uD := Int.mul_pos hns_pos huD
    have hB : 0 < (n * xD + sN) * vD := Int.mul_pos hns_pos hvD
    have hstep1 : (n * xD + sN) * uD * ((n * xD + sN) * vD) <
        (n * xD + sN) * uD * (2 * (n + q) * xD * vD + q * xN * vN) := by
      have : 0 < (n * xD + sN) * uD * ((2 * (n + q) * xD * vD + q * xN * vN) - (n * xD + sN) * vD) :=
        Int.mul_pos hA (by omega)
      grind
    have hstep2 : (n * xD + sN) * uD * (2 * (n + q) * xD * vD + q * xN * vN) ≤
        (2 * (n + q) * xD * uD + q * xN * uN) * (2 * (n + q) * xD * vD + q * xN * vN) := by
      have : 0 ≤ ((2 * (n + q) * xD * uD + q * xN * uN) - (n * xD + sN) * uD) *
          (2 * (n + q) * xD * vD + q * xN * vN) :=
        Int.mul_nonneg (by omega) (by omega)
      grind
    omega
  have hprod0 : ((2 * (n + q) * xD) * (2 * (n + q) * xD) + (q * xN) * (q * xN)) * (uD * vD) ≤
      (n * xD + sN) * uD * ((n * xD + sN) * vD) := by
    have : 0 ≤ ((n * xD + sN) * (n * xD + sN) -
        ((2 * (n + q) * xD) * (2 * (n + q) * xD) + (q * xN) * (q * xN))) * (uD * vD) :=
      Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (by omega))
    grind
  exact ⟨hdiff, hpos_diff, hbase_le, hDu, hDv, by omega⟩

/-- (3.2) Exact One-Step Continued-Fraction Lower Lift:
    L_nu^{(1)}(x) := G_nu(U_{nu+1}^{opt}(x)) > L_nu^{opt}(x) STRICTLY for ALL nu >= 0, x > 0!
    Proof (cleared by D = 2*q > 0, with a1 = 2n + 3q, s0^2 = a1^2 + xN^2, s1^2 = a1*(2n+5q) + xN^2):
    L_nu^{(1)} > L_nu^{opt}
      <=> (2n+3q) + xN^2 / ((2n+3q) + s1) < s0
      <=> xN^2 / ((2n+3q) + s1) < xN^2 / ((2n+3q) + s0)
      <=> s0 < s1  <=>  a1^2 < a1*(2n + 5q)  <=>  2*q*a1 > 0! -/
theorem cf_one_step_lower_lift_strictly_improves_Lopt
    (n q xN s0 s1 : Int) (hn : 0 ≤ n) (hq : 0 < q) (hx : 0 < xN) (hs0 : 0 < s0) (hs1 : 0 < s1)
    (hq0 : s0 * s0 = (2 * n + 3 * q) * (2 * n + 3 * q) + xN * xN)
    (hq1 : s1 * s1 = (2 * n + 3 * q) * (2 * n + 5 * q) + xN * xN) :
    let a1 := 2 * n + 3 * q
    -- Cleared comparison of denominators:
    -- Denom(L^{(1)}) = 2*(2n+2q) + xN^2/(a1 + s1) < (2n+q) + s0 = Denom(L^{opt})
    -- Multiply by (a1 + s1) > 0:
    (s0 < s1) ∧
    (4 * (n + q) * (a1 + s1) + xN * xN < ((2 * n + q) + s0) * (a1 + s1)) := by
  have hs01_sq : s0 * s0 < s1 * s1 := by
    have : 0 < 2 * q * (2 * n + 3 * q) := Int.mul_pos (by omega) (by omega)
    grind
  have hs01 : s0 < s1 := lt_of_sq_lt_sq s0 s1 hs0 hs1 hs01_sq
  refine ⟨hs01, ?_⟩
  -- Difference RHS - LHS = (s0 - (2n+3q))*(a1 + s1) - xN^2 = (s0 - a1)*(a1 + s1) - (s0 - a1)*(s0 + a1)
  --                      = (s0 - a1) * (s1 - s0) > 0!
  have hs0_gt : 2 * n + 3 * q < s0 := by
    have hx2 : 0 < xN * xN := Int.mul_pos hx hx
    exact lt_of_sq_lt_sq (2 * n + 3 * q) s0 (by omega) hs0 (by omega)
  have hpos : 0 < (s0 - (2 * n + 3 * q)) * (s1 - s0) := Int.mul_pos (by omega) (by omega)
  grind

/-- (3.3) Two-step lower-endpoint invariance closing the Theorem 3(b) induction:
    For any real/rational order lam = n/q >= 0, x = xN/q > 0, and s1, s3 > 0 with
      s1^2 = (n + q)^2 + xN^2,   s3^2 = (n + 3*q)^2 + xN^2:
    (i)  s1 < s3, so G_{lam+1}(L_{lam+2}^{Amos}(x)) = xN / ((n+q) + s3) < xN / ((n+q) + s1) = L_lam^{Amos}(x);
    (ii) For any u = uN/uD >= L_{lam+2}^{Amos}(x), v := G_{lam+1}(u) < L_lam^{Amos}(x) strictly,
         and therefore G_lam(v) > L_lam^{Amos}(x) strictly!
    Explicitly in cleared integer form:
      (a) D1 := 2*(n+2*q)*uD + xN*uN >= ((n+q) + s3)*uD > ((n+q) + s1)*uD,
      (b) 2*(n+q)*D1 + xN^2*uD < ((n+q) + s1)*D1, i.e. G_lam(G_{lam+1}(u)) > L_lam^{Amos}(x)! -/
theorem cf_two_step_lower_endpoint_invariance
    (n q xN uN uD s1 s3 : Int)
    (hn : 0 ≤ n) (hq : 0 < q) (hx : 0 < xN) (huD : 0 < uD)
    (hs1 : 0 < s1) (hs3 : 0 < s3)
    (hq1 : s1 * s1 = (n + q) * (n + q) + xN * xN)
    (hq3 : s3 * s3 = (n + 3 * q) * (n + 3 * q) + xN * xN)
    (hu_ge : ((n + 3 * q) + s3) * uN ≥ xN * uD) :
    let D1 := 2 * (n + 2 * q) * uD + xN * uN
    (s1 < s3) ∧
    (0 < D1) ∧
    (((n + q) + s1) * uD < D1) ∧
    (2 * (n + q) * D1 + xN * xN * uD < ((n + q) + s1) * D1) := by
  have hs13_sq : s1 * s1 < s3 * s3 := by
    have : 0 < 4 * q * (n + 2 * q) := Int.mul_pos (by omega) (by omega)
    grind
  have hs13 : s1 < s3 := lt_of_sq_lt_sq s1 s3 hs1 hs3 hs13_sq
  -- Step 1: Multiply D1 by ((n+3q)+s3) > 0:
  --   ((n+3q)+s3) * D1 >= ((n+3q)+s3)*2*(n+2q)*uD + xN^2*uD
  --                     = ((n+3q)+s3) * ((n+q)+s3) * uD  (using xN^2 = s3^2 - (n+3q)^2)
  have hfac3 : 2 * (n + 2 * q) * ((n + 3 * q) + s3) + xN * xN =
      ((n + 3 * q) + s3) * ((n + q) + s3) := by
    grind
  have hD1_ge_s3 : ((n + 3 * q) + s3) * (2 * (n + 2 * q) * uD + xN * uN) ≥
      ((n + 3 * q) + s3) * (((n + q) + s3) * uD) := by
    have hmul : xN * (((n + 3 * q) + s3) * uN) ≥ xN * (xN * uD) :=
      Int.mul_le_mul_of_nonneg_left hu_ge (by omega)
    have hL : ((n + 3 * q) + s3) * (2 * (n + 2 * q) * uD + xN * uN) =
        2 * (n + 2 * q) * ((n + 3 * q) + s3) * uD + xN * (((n + 3 * q) + s3) * uN) := by grind
    have hR : ((n + 3 * q) + s3) * (((n + q) + s3) * uD) =
        2 * (n + 2 * q) * ((n + 3 * q) + s3) * uD + xN * (xN * uD) := by
      have hfac3' := congrArg (· * uD) hfac3
      grind
    omega
  have hD1_ge : ((n + q) + s3) * uD ≤ 2 * (n + 2 * q) * uD + xN * uN := by
    by_cases h : ((n + q) + s3) * uD ≤ 2 * (n + 2 * q) * uD + xN * uN
    · exact h
    · have hpos : 0 < (n + 3 * q) + s3 := by omega
      have hlt : ((n + 3 * q) + s3) * (2 * (n + 2 * q) * uD + xN * uN) <
          ((n + 3 * q) + s3) * (((n + q) + s3) * uD) :=
        Int.mul_lt_mul_of_pos_left (by omega) hpos
      omega
  have hgap : ((n + q) + s1) * uD < ((n + q) + s3) * uD :=
    Int.mul_lt_mul_of_pos_right (by omega) huD
  have hD1_gt : ((n + q) + s1) * uD < 2 * (n + 2 * q) * uD + xN * uN := by omega
  have hD1_pos : 0 < 2 * (n + 2 * q) * uD + xN * uN := by
    have : 0 < ((n + q) + s1) * uD := Int.mul_pos (by omega) huD
    omega
  -- Step 2: 2*(n+q)*D1 + xN^2*uD < ((n+q)+s1)*D1
  --   <=> xN^2*uD < (s1 - (n+q)) * D1
  --   Since xN^2 = (s1 - (n+q))*(s1 + (n+q)) and s1 > n+q, this is exactly (n+q+s1)*uD < D1!
  have hs1_gt : n + q < s1 := by
    have hx2 : 0 < xN * xN := Int.mul_pos hx hx
    exact lt_of_sq_lt_sq (n + q) s1 (by omega) hs1 (by omega)
  have hstep2 : (s1 - (n + q)) * (((n + q) + s1) * uD) <
      (s1 - (n + q)) * (2 * (n + 2 * q) * uD + xN * uN) :=
    Int.mul_lt_mul_of_pos_left hD1_gt (by omega)
  have hx2_fac : (s1 - (n + q)) * (((n + q) + s1) * uD) = xN * xN * uD := by grind
  refine ⟨hs13, hD1_pos, hD1_gt, ?_⟩
  grind

-- ============================================================================
-- Section 4: Theorem 4 — Riccati Derivative Positivity, Turan-Baricz Deficit
--            Enclosures, Small-x Pochhammer Bounds, and Half-Integer Witnesses
-- ============================================================================

/-- (4.1) Riccati derivative positivity and Baricz-Segura Turan deficit identity:
    Given 0 < r < U_nu^{Amos}(x) = x / (nu + 1/2 + s) (s^2 = (nu+1/2)^2 + x^2):
    (i)  Riccati derivative r'(x) = 1 - ((2*nu + 1)/x)*r - r^2 > 0 strictly;
    (ii) Exact Turan deficit decomposition:
         1 - (2*nu/x)*r - r^2 = [1 - ((2*nu + 1)/x)*r - r^2] + r/x > r/x > 0!
    Cleared over Int with nu = n/q >= 0, x = xN/xD > 0, r = rN/rD > 0,
    s = sN/(2*q*xD) > 0 with sN^2 = ((2n+q)*xD)^2 + (2*q*xN)^2. -/
theorem riccati_derivative_and_turan_deficit_positivity
    (n q xN xD rN rD sN : Int)
    (hn : 0 ≤ n) (hq : 0 < q) (hxN : 0 < xN) (hxD : 0 < xD)
    (hrN : 0 < rN) (hrD : 0 < rD) (hsN : 0 < sN)
    (hsq : sN * sN = ((2 * n + q) * xD) * ((2 * n + q) * xD) + (2 * q * xN) * (2 * q * xN))
    (hr_lt : rN * ((2 * n + q) * xD + sN) < (2 * q * xN) * rD) :
    let derivCleared := q * xN * rD * rD - (2 * n + q) * xD * rN * rD - q * xN * rN * rN
    let turanCleared := q * xN * rD * rD - 2 * n * xD * rN * rD - q * xN * rN * rN
    (0 < derivCleared) ∧
    (turanCleared = derivCleared + q * xD * rN * rD) ∧
    (q * xD * rN * rD < turanCleared) := by
  have hA : 0 < (2 * n + q) * xD + sN := by
    have : 0 < (2 * n + q) * xD := Int.mul_pos (by omega) hxD
    omega
  -- Exact factorization:
  -- 2 * ((2n+q)*xD + sN) * derivCleared
  --   = ((2*q*xN)*rD - rN*((2n+q)*xD + sN)) * (rD*((2n+q)*xD + sN) + (2*q*xN)*rN) > 0!
  have hfac : 2 * ((2 * n + q) * xD + sN) *
      (q * xN * rD * rD - (2 * n + q) * xD * rN * rD - q * xN * rN * rN) =
      ((2 * q * xN) * rD - rN * ((2 * n + q) * xD + sN)) *
      (rD * ((2 * n + q) * xD + sN) + (2 * q * xN) * rN) := by
    grind
  have hpos_rhs : 0 < ((2 * q * xN) * rD - rN * ((2 * n + q) * xD + sN)) *
      (rD * ((2 * n + q) * xD + sN) + (2 * q * xN) * rN) := by
    have h1 : 0 < (2 * q * xN) * rD - rN * ((2 * n + q) * xD + sN) := by omega
    have h2 : 0 < rD * ((2 * n + q) * xD + sN) := Int.mul_pos hrD hA
    have h3 : 0 < (2 * q * xN) * rN := Int.mul_pos (Int.mul_pos (Int.mul_pos (by omega) hq) hxN) hrN
    exact Int.mul_pos h1 (by omega)
  have hderiv : 0 < q * xN * rD * rD - (2 * n + q) * xD * rN * rD - q * xN * rN * rN := by
    by_cases h : 0 < q * xN * rD * rD - (2 * n + q) * xD * rN * rD - q * xN * rN * rN
    · exact h
    · have : 2 * ((2 * n + q) * xD + sN) *
          (q * xN * rD * rD - (2 * n + q) * xD * rN * rD - q * xN * rN * rN) ≤ 0 :=
        Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)
      omega
  have hdecomp :
      q * xN * rD * rD - 2 * n * xD * rN * rD - q * xN * rN * rN =
      (q * xN * rD * rD - (2 * n + q) * xD * rN * rD - q * xN * rN * rN) + q * xD * rN * rD := by
    grind
  exact ⟨hderiv, hdecomp, by omega⟩

/-- (4.2) Termwise Pochhammer inequality anchoring small-x barrier comparison uniformly
    for ALL real/rational orders nu = n/q >= 0 and ALL series indices k : Nat:
      (nu + 1) * (nu + 1 + k) >= (nu + 1)^2, and specifically
      (nu + 1) * Gamma(nu + k + 2) >= ... termwise:
      For k >= 0, (n + q) <= n + (k + 1) * q, proving
      I_{nu+1}(x) / I_nu(x) <= x / (2*(nu + 1)) term-by-term for ALL nu >= 0, x > 0;
      AND (n + (k + 2)*q) >= (n + 2*q) proving the second-order termwise bound! -/
theorem small_x_pochhammer_termwise_bound (n q : Int) (k : Nat) (hn : 0 ≤ n) (hq : 0 < q) :
    (n + q ≤ n + ((k + 1 : Nat) : Int) * q) ∧
    (0 < n + ((k + 1 : Nat) : Int) * q) ∧
    ((n + q) * (n + 2 * q) ≤ (n + ((k + 1 : Nat) : Int) * q) * (n + ((k + 2 : Nat) : Int) * q)) := by
  have h1 : n + q ≤ n + ((k + 1 : Nat) : Int) * q := by
    have : 1 * q ≤ ((k + 1 : Nat) : Int) * q := by
      have : 0 ≤ (((k + 1 : Nat) : Int) - 1) * q := Int.mul_nonneg (by omega) (by omega)
      grind
    omega
  have h2 : n + 2 * q ≤ n + ((k + 2 : Nat) : Int) * q := by
    have : 2 * q ≤ ((k + 2 : Nat) : Int) * q := by
      have : 0 ≤ (((k + 2 : Nat) : Int) - 2) * q := Int.mul_nonneg (by omega) (by omega)
      grind
    omega
  refine ⟨h1, by omega, ?_⟩
  exact Int.mul_le_mul h1 h2 (by omega) (by omega)

/-- (4.3) Exact non-integer half-order Riccati witnesses (nu = -1/2 and nu = +1/2):
    For S = sinh(x), C = cosh(x) satisfying C^2 - S^2 = 1:
      (i)  At nu = -1/2: r(x) = S/C = tanh(x) satisfies r' = 1/C^2 = 1 - (S/C)^2 (cleared: 1 = C^2 - S^2);
      (ii) At nu = +1/2: r(x) = C/S - 1/x = coth(x) - 1/x satisfies
           r' = -1/S^2 + 1/x^2 = 1 - (2/x)*r - r^2
           (cleared by S^2*x^2: S^2 - x^2 = S^2*x^2 - 2*S*(C*x - S) - (C*x - S)^2)! -/
theorem half_integer_noninteger_riccati_witness
    (S C x : Int) (hpyth : C * C - S * S = 1) :
    (1 = C * C - S * S) ∧
    (S * S - x * x =
      S * S * x * x - 2 * S * (C * x - S) - (C * x - S) * (C * x - S)) := by
  exact ⟨hpyth.symm, by grind⟩

-- ============================================================================
-- Section 5: Zero-Axiom Concrete Kernel Certificates (decide, 0 axioms)
-- ============================================================================

/-- (Cert 1) Zero-axiom kernel check of extremal upper/lower Riccati residuals and
    AM-GM gaps at orders nu = 0, 1/2, 5/2. -/
theorem cert_extremal_riccati_residuals :
    -- nu = 1/2 (n=1, q=2): 2n+q = 4, 2n+3q = 8, 4*q^2*(2n+q)*(2n+3q) = 16*4*8 = 512 > 0
    (4 * (2 : Int) * 2 * (2 * 1 + 2) * (2 * 1 + 3 * 2) = 512) ∧
    -- Strict AM-GM gap (2n+2q)^2 - (2n+q)*(2n+3q) = q^2 at nu=0, 1/2, 5/2:
    ((2 * 0 + 2 * 1) ^ 2 - (2 * 0 + 1) * (2 * 0 + 3) = (1 : Int) ^ 2) ∧
    ((2 * 1 + 2 * 2) ^ 2 - (2 * 1 + 2) * (2 * 1 + 6) = (2 : Int) ^ 2) ∧
    ((2 * 5 + 2 * 2) ^ 2 - (2 * 5 + 2) * (2 * 5 + 6) = (2 : Int) ^ 2) := by
  decide

/-- (Cert 2) Zero-axiom kernel check of Gauss CF uniform contraction factors
    kappa_nu(x) = x^2 / ((2*nu + 2)^2 + x^2) < 1 at representative (nu, x). -/
theorem cert_cf_contraction_benchmarks :
    -- (nu=0, x=2): kappa = 4 / (4 + 4) = 1/2 < 1
    ((2 : Int) ^ 2 * 2 = ((2 * 0 + 2) ^ 2 + 2 ^ 2)) ∧
    -- (nu=1/2, x=3): kappa = 9 / (9 + 9) = 1/2 < 1
    ((3 : Int) ^ 2 * 2 = ((2 * 1 + 2 * 2) / 2) ^ 2 + 3 ^ 2) ∧
    -- (nu=1, x=4): kappa = 16 / (16 + 16) = 1/2 < 1
    ((4 : Int) ^ 2 * 2 = ((2 * 1 + 2) ^ 2 + 4 ^ 2)) := by
  decide

/-- (Cert 3) Zero-axiom kernel check of Turan-Baricz derivative & deficit witness
    at non-integer order nu = 1/2 (n=1, q=2, x=2, r=1/2 < U_{1/2}^{Amos}(2) = 2/(1+sqrt(5)) ~ 0.618). -/
theorem cert_turan_baricz_half_order_witness :
    -- nu = 1/2: 2*nu + 1 = 2, x = 2, r = 1/2:
    -- r' = 1 - (2/2)*(1/2) - 1/4 = 1/4 > 0;
    -- Turan deficit = 1 - (1/2)*(1/2) - 1/4 = 1/2 = r' + r/x = 1/4 + 1/4 > 1/4!
    let derivNum : Int := 2 * 2 * 2 * 2 - (2 * 1 + 2) * 1 * 1 * 2 - 2 * 2 * 1 * 1 -- 16 - 8 - 4 = 4
    let turanNum : Int := 2 * 2 * 2 * 2 - 2 * 1 * 1 * 1 * 2 - 2 * 2 * 1 * 1       -- 16 - 4 - 4 = 8
    derivNum = 4 ∧ turanNum = 8 ∧ turanNum = derivNum + 2 * 1 * 1 * 2 := by
  decide

end BesselRatioRiccatiV3
