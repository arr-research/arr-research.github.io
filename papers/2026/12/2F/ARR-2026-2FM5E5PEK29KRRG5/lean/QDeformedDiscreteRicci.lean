/-
  QDeformedDiscreteRicci.lean
  Standalone zero-Mathlib Lean 4.36.0 constructive integer-ring formalization
  for:
    "Exact Bakry-Emery and Lin-Lu-Yau Curvatures, Erbar-Maas Entropic Lower
     Bounds, and the Lichnerowicz Chasm Across All Five q-Deformed Classical
     Association Schemes"
  Author: Lluis Eriksson (2026), MIT License.
  Target axioms: pure constructive [propext, Quot.sound] only
  (0 sorryAx, 0 Classical.choice, 0 Lean.ofReduceBool, 0 Lean.trustCompiler).
-/

namespace QDeformedDiscreteRicci

-- Helper: nonnegativity of product of nonnegative integers
private theorem int_mul_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Int.mul_nonneg ha hb

private theorem int_mul_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a * b :=
  Int.mul_pos ha hb

-- =========================================================================
-- Part I: Universal Amply-Regular Bakry-Emery Schur Complement Identities
-- =========================================================================

/-- (1) Complete-square identity for distance-2 vertices in Gamma_2 (unit c_2 = 1):
    (1/4) z^2 - y*z + (3/4) y^2 = (1/4)(z - 2y)^2 - (1/4) y^2 (scaled by 4). -/
theorem dist2_complete_square (y z : Int) :
    z * z - 4 * y * z + 3 * y * y = (z - 2 * y) * (z - 2 * y) - y * y := by
  have h1 : (z - 2 * y) * (z - 2 * y) = z * z - 4 * (y * z) + 4 * (y * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have c1 : z * (2 * y) = 2 * (y * z) := by
      rw [← Int.mul_assoc, Int.mul_comm z 2, Int.mul_assoc, Int.mul_comm z y]
    have c2 : 2 * y * z = 2 * (y * z) := Int.mul_assoc 2 y z
    have c3 : 2 * y * (2 * y) = 4 * (y * y) := by
      rw [Int.mul_assoc 2 y (2 * y), ← Int.mul_assoc y 2 y, Int.mul_comm y 2, Int.mul_assoc 2 y y, ← Int.mul_assoc 2 2 (y * y)]
      omega
    rw [c1, c2, c3]
    omega
  have c4 : 4 * y * z = 4 * (y * z) := Int.mul_assoc 4 y z
  have c5 : 3 * y * y = 3 * (y * y) := Int.mul_assoc 3 y y
  rw [h1, c4, c5]
  omega

/-- (1b) General-c_2 complete-square identity for distance-2 vertices in Gamma_2:
    (c_2/4) w^2 - s*w = (c_2/4)(w - (2/c_2)s)^2 - (1/c_2)s^2, cleared by 4*c_2:
    c_2 * (c_2 * w^2 - 4 * s * w) = (c_2 * w - 2 * s)^2 - 4 * s^2. -/
theorem dist2_general_c2_complete_square (c2 w s : Int) :
    c2 * (c2 * (w * w) - 4 * (s * w))
      = (c2 * w - 2 * s) * (c2 * w - 2 * s) - 4 * (s * s) := by
  have hL : c2 * (c2 * (w * w) - 4 * (s * w))
      = (c2 * w) * (c2 * w) - 4 * (c2 * w * s) := by
    rw [Int.mul_sub]
    have a1 : c2 * (c2 * (w * w)) = (c2 * w) * (c2 * w) := by
      calc
        c2 * (c2 * (w * w)) = (c2 * c2) * (w * w) := (Int.mul_assoc _ _ _).symm
        _ = (c2 * c2) * w * w := (Int.mul_assoc (c2 * c2) w w).symm
        _ = c2 * (c2 * w) * w := by rw [Int.mul_assoc c2 c2 w]
        _ = c2 * (w * c2) * w := by rw [Int.mul_comm c2 w]
        _ = (c2 * w) * c2 * w := by rw [← Int.mul_assoc c2 w c2]
        _ = (c2 * w) * (c2 * w) := Int.mul_assoc (c2 * w) c2 w
    have a2 : c2 * (4 * (s * w)) = 4 * (c2 * w * s) := by
      calc
        c2 * (4 * (s * w)) = 4 * (c2 * (s * w)) := by rw [← Int.mul_assoc, Int.mul_comm c2 4, Int.mul_assoc]
        _ = 4 * (c2 * (w * s)) := by rw [Int.mul_comm s w]
        _ = 4 * (c2 * w * s) := by rw [← Int.mul_assoc c2 w s]
    rw [a1, a2]
  have hR : (c2 * w - 2 * s) * (c2 * w - 2 * s)
      = (c2 * w) * (c2 * w) - 4 * (c2 * w * s) + 4 * (s * s) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have b1 : c2 * w * (2 * s) = 2 * (c2 * w * s) := by
      rw [← Int.mul_assoc, Int.mul_comm (c2 * w) 2, Int.mul_assoc]
    have b2 : 2 * s * (c2 * w) = 2 * (c2 * w * s) := by
      rw [Int.mul_assoc, Int.mul_comm s (c2 * w)]
    have b3 : 2 * s * (2 * s) = 4 * (s * s) := by
      rw [Int.mul_assoc 2 s (2 * s), ← Int.mul_assoc s 2 s, Int.mul_comm s 2, Int.mul_assoc 2 s s, ← Int.mul_assoc 2 2 (s * s)]
      omega
    rw [b1, b2, b3]
    omega
  rw [hL, hR]
  omega

/-- (2) Universal constant-vector eigenvalue of 2S on N_1(x):
    2*(2S*1) = (2k + a_1) - 4*a_1 + 2*k - 4*b_1 = 4 + a_1
    whenever b_1 = k - 1 - a_1. -/
theorem amply_regular_const_eig (k a1 b1 : Int) (hb : b1 = k - 1 - a1) :
    (2 * k + a1) - 4 * a1 + 2 * k - 4 * b1 = 4 + a1 := by
  omega

/-- (3) Equivalence of Bakry-Emery saturation on 1^perp:
    (2k + a_1) - 4*e_A1 - 4*e_BBT/c_2 >= 4 + a_1
    <=> 2*c_2*e_A1 + 2*e_BBT <= c_2*(k - 2) (scaled by 2*c_2). -/
theorem saturation_equiv_scaled (k a1 c2 eA1 eBBT : Int) :
    c2 * (2 * k + a1) - 4 * c2 * eA1 - 4 * eBBT - c2 * (4 + a1)
      = 2 * (c2 * (k - 2) - (2 * c2 * eA1 + 2 * eBBT)) := by
  have h1 : c2 * (2 * k + a1) - c2 * (4 + a1) = 2 * (c2 * (k - 2)) := by
    calc
      c2 * (2 * k + a1) - c2 * (4 + a1)
        = c2 * ((2 * k + a1) - (4 + a1)) := by rw [Int.mul_sub]
      _ = c2 * (2 * (k - 2)) := by congr 1; omega
      _ = 2 * (c2 * (k - 2)) := by
          rw [← Int.mul_assoc, Int.mul_comm c2 2, Int.mul_assoc]
  have h2 : 4 * c2 * eA1 + 4 * eBBT = 2 * (2 * c2 * eA1 + 2 * eBBT) := by
    have a1 : 4 * c2 * eA1 = 4 * (c2 * eA1) := Int.mul_assoc 4 c2 eA1
    have a2 : 2 * c2 * eA1 = 2 * (c2 * eA1) := Int.mul_assoc 2 c2 eA1
    rw [a1, a2]
    omega
  omega

-- =========================================================================
-- Part II: Bilinear Forms Bil_q(d, e) Exact Local Bose-Mesner Saturation
-- =========================================================================

/-- (4) Bil_q(d, e) exact row-sum identity for BB^T (cleared by (q - 1)):
    n2 + (E - q)*(D - q) + (D - q)*(E - q) + n2*(q^2 - q + 1) = n2 * q * (q + 1)
    where (q - 1)*n2 = (D - q)*(E - q). -/
theorem bil_bbt_row_sum (q D E : Int) :
    (D - q) * (E - q)
      + (q - 1) * (E - q) * (D - q)
      + (q - 1) * (D - q) * (E - q)
      + (D - q) * (E - q) * (q * q - q + 1)
    = (D - q) * (E - q) * (q * (q + 1)) := by
  have hL :
      (D - q) * (E - q)
        + (q - 1) * (E - q) * (D - q)
        + (q - 1) * (D - q) * (E - q)
        + (D - q) * (E - q) * (q * q - q + 1)
      = (D - q) * (E - q) * (1 + (q - 1) + (q - 1) + (q * q - q + 1)) := by
    have c1 : (q - 1) * (E - q) * (D - q) = (D - q) * (E - q) * (q - 1) := by
      calc
        (q - 1) * (E - q) * (D - q) = ((q - 1) * ((E - q) * (D - q))) := Int.mul_assoc _ _ _
        _ = ((E - q) * (D - q)) * (q - 1) := Int.mul_comm _ _
        _ = (D - q) * (E - q) * (q - 1) := by rw [Int.mul_comm (E - q) (D - q)]
    have c2 : (q - 1) * (D - q) * (E - q) = (D - q) * (E - q) * (q - 1) := by
      calc
        (q - 1) * (D - q) * (E - q) = (q - 1) * ((D - q) * (E - q)) := Int.mul_assoc _ _ _
        _ = (D - q) * (E - q) * (q - 1) := Int.mul_comm _ _
    rw [c1, c2]
    have h0 : (D - q) * (E - q) = (D - q) * (E - q) * 1 := (Int.mul_one _).symm
    calc
      (D - q) * (E - q)
        + (D - q) * (E - q) * (q - 1)
        + (D - q) * (E - q) * (q - 1)
        + (D - q) * (E - q) * (q * q - q + 1)
        = (D - q) * (E - q) * 1
          + (D - q) * (E - q) * (q - 1)
          + (D - q) * (E - q) * (q - 1)
          + (D - q) * (E - q) * (q * q - q + 1) := by rw [← h0]
      _ = (D - q) * (E - q) * (1 + (q - 1))
          + (D - q) * (E - q) * (q - 1)
          + (D - q) * (E - q) * (q * q - q + 1) := by rw [← Int.mul_add]
      _ = (D - q) * (E - q) * (1 + (q - 1) + (q - 1))
          + (D - q) * (E - q) * (q * q - q + 1) := by rw [← Int.mul_add]
      _ = (D - q) * (E - q) * (1 + (q - 1) + (q - 1) + (q * q - q + 1)) := by rw [← Int.mul_add]
  rw [hL]
  congr 1
  have hq : 1 + (q - 1) + (q - 1) + (q * q - q + 1) = q * q + q := by omega
  rw [hq, Int.mul_add, Int.mul_one]

/-- (5) Bil_q(d, e) V_row excess numerator (D - 1)*(E + 1) > 0 for D, E >= 4. -/
theorem bil_excess_row_pos (D E : Int) (hD : 4 ≤ D) (hE : 4 ≤ E) :
    0 < (D - 1) * (E + 1) := by
  exact int_mul_pos (by omega) (by omega)

/-- (6) Bil_q(d, e) V_sc excess numerator > 0 for q >= 2, D >= q^2, E >= q^2:
    D*E*(q + 2) - q*(D + E + 1) > 0. -/
theorem bil_excess_sc_pos (q D E : Int) (hq : 2 ≤ q) (hD : q * q ≤ D) (hE : q * q ≤ E) :
    0 < D * E * (q + 2) - q * (D + E + 1) := by
  have hD4 : 4 ≤ D := by
    have : 4 ≤ q * q := nlinarith_fallback_q hq
    omega
  have hE4 : 4 ≤ E := by
    have : 4 ≤ q * q := nlinarith_fallback_q hq
    omega
  -- Write D*E*(q+2) - q*(D+E+1) = (D - 1)*(E - 1)*q + 2*D*E - 2*q
  have hEq :
      D * E * (q + 2) - q * (D + E + 1)
      = (D - 1) * (E - 1) * q + 2 * (D * E - q) := by
    have a1 : D * E * (q + 2) = D * E * q + 2 * (D * E) := by
      rw [Int.mul_add, Int.mul_comm (D * E) 2]
    have a2 : (D - 1) * (E - 1) * q = D * E * q - D * q - E * q + q := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
      rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.one_mul]
      omega
    have a3 : q * (D + E + 1) = D * q + E * q + q := by
      rw [Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_comm q D, Int.mul_comm q E]
    omega
  rw [hEq]
  have t1 : 0 < (D - 1) * (E - 1) * q :=
    int_mul_pos (int_mul_pos (by omega) (by omega)) (by omega)
  have hqq : q ≤ q * q := by
    have := int_mul_nonneg (show 0 ≤ q by omega) (show 0 ≤ q - 1 by omega)
    rw [Int.mul_sub, Int.mul_one] at this; omega
  have hDE : q < D * E := by
    have hqD : q ≤ D := by omega
    have := int_mul_pos (show 0 < D by omega) (show 0 < E - 1 by omega)
    rw [Int.mul_sub, Int.mul_one] at this; omega
  omega
where
  nlinarith_fallback_q {q : Int} (hq : 2 ≤ q) : 4 ≤ q * q := by
    have h := int_mul_nonneg (show 0 ≤ q - 2 by omega) (show 0 ≤ q + 2 by omega)
    rw [Int.sub_mul, Int.mul_add, Int.mul_add] at h
    have h2 : 2 * q = q * 2 := Int.mul_comm 2 q
    omega

/-- (7) Bil_q(d, e) V_rc excess numerator > 0 for q >= 2, D >= 4, E >= 4:
    D*E*(q + 2) + (q - 2)*(D + E) - 3*q + 2 > 0. -/
theorem bil_excess_rc_pos (q D E : Int) (hq : 2 ≤ q) (hD : 4 ≤ D) (hE : 4 ≤ E) :
    0 < D * E * (q + 2) + (q - 2) * (D + E) - 3 * q + 2 := by
  have h1 : 0 ≤ (q - 2) * (D + E) := int_mul_nonneg (by omega) (by omega)
  have h2 : 16 ≤ D * E := by
    have h := int_mul_nonneg (show 0 ≤ D - 4 by omega) (show 0 ≤ E - 4 by omega)
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub] at h
    have c1 : 4 * E = E * 4 := Int.mul_comm 4 E
    omega
  have h3 : 16 * (q + 2) ≤ D * E * (q + 2) := by
    have h := int_mul_nonneg (show 0 ≤ D * E - 16 by omega) (show 0 ≤ q + 2 by omega)
    rw [Int.sub_mul] at h
    omega
  omega

-- =========================================================================
-- Part III: Grassmann J_q(n, k) Exact Local Bose-Mesner Saturation
-- =========================================================================

/-- (8) Grassmann J_q(n, k) exact row-sum identity for BB^T:
    b_1 + (M-1)*q*q*(K-1) + (K-1)*q*q*(M-1) + b_1*q^2 = b_1 * (q + 1)^2
    where b_1 = (K - 1)*(M - 1)*q. -/
theorem grassmann_bbt_row_sum (q K M : Int) :
    let b1 := (K - 1) * (M - 1) * q
    b1 + (M - 1) * q * (q * (K - 1)) + (K - 1) * q * (q * (M - 1)) + b1 * (q * q)
      = b1 * ((q + 1) * (q + 1)) := by
  intro b1
  have c1 : (M - 1) * q * (q * (K - 1)) = b1 * q := by
    dsimp [b1]
    calc
      (M - 1) * q * (q * (K - 1))
        = (M - 1) * q * ((K - 1) * q) := by rw [Int.mul_comm q (K - 1)]
      _ = ((M - 1) * q) * (K - 1) * q := (Int.mul_assoc _ _ _).symm
      _ = ((K - 1) * ((M - 1) * q)) * q := by rw [Int.mul_comm ((M - 1) * q) (K - 1)]
      _ = (K - 1) * (M - 1) * q * q := by rw [← Int.mul_assoc (K - 1) (M - 1) q]
  have c2 : (K - 1) * q * (q * (M - 1)) = b1 * q := by
    dsimp [b1]
    calc
      (K - 1) * q * (q * (M - 1))
        = (K - 1) * q * ((M - 1) * q) := by rw [Int.mul_comm q (M - 1)]
      _ = ((K - 1) * q) * (M - 1) * q := (Int.mul_assoc _ _ _).symm
      _ = (K - 1) * (q * (M - 1)) * q := by rw [Int.mul_assoc (K - 1) q (M - 1)]
      _ = (K - 1) * ((M - 1) * q) * q := by rw [Int.mul_comm q (M - 1)]
      _ = (K - 1) * (M - 1) * q * q := by rw [← Int.mul_assoc (K - 1) (M - 1) q]
  rw [c1, c2]
  have hR : (q + 1) * (q + 1) = 1 + q + q + q * q := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.one_mul]; omega
  rw [hR, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_one]

/-- (9) Grassmann J_q(n, k) V_h excess numerator K*q*(M*(q - 1) + 2) > 0 for q >= 1, K >= 2, M >= 2. -/
theorem grassmann_excess_h_pos (q K M : Int) (hq : 1 ≤ q) (hK : 2 ≤ K) (hM : 2 ≤ M) :
    0 < K * q * (M * (q - 1) + 2) := by
  have h1 : 0 ≤ M * (q - 1) := int_mul_nonneg (by omega) (by omega)
  exact int_mul_pos (int_mul_pos (by omega) (by omega)) (by omega)

/-- (10) Grassmann J_q(n, k) V_f excess numerator > 0 for q >= 1, K >= 2, M >= 2:
    q * (K*M*(q^2 + 2*q - 1) + 2*K + 2*M - 2) > 0. -/
theorem grassmann_excess_f_pos (q K M : Int) (hq : 1 ≤ q) (hK : 2 ≤ K) (hM : 2 ≤ M) :
    0 < q * (K * M * (q * q + 2 * q - 1) + 2 * K + 2 * M - 2) := by
  have hq2 : 1 ≤ q * q := int_mul_pos (by omega) (by omega)
  have hKM : 0 < K * M := int_mul_pos (by omega) (by omega)
  have hterm : 0 < K * M * (q * q + 2 * q - 1) := int_mul_pos hKM (by omega)
  exact int_mul_pos (by omega) (by omega)

/-- (11) Grassmann J_q(n, k) V_hw excess numerator > 0 for q >= 1, K >= 2, M >= 2. -/
theorem grassmann_excess_hw_pos (q K M : Int) (hq : 1 ≤ q) (hK : 2 ≤ K) (hM : 2 ≤ M) :
    0 < q * (K * M * (q * q + 2 * q - 1) + 2 * K * (q + 1) + 2 * M * (q + 1)) := by
  have hq2 : 1 ≤ q * q := int_mul_pos (by omega) (by omega)
  have t1 : 0 < K * M * (q * q + 2 * q - 1) := int_mul_pos (int_mul_pos (by omega) (by omega)) (by omega)
  have t2 : 0 < 2 * K * (q + 1) := int_mul_pos (by omega) (by omega)
  have t3 : 0 < 2 * M * (q + 1) := int_mul_pos (by omega) (by omega)
  exact int_mul_pos (by omega) (by omega)

-- =========================================================================
-- Part IV: Dual Polar, Hermitian Forms, and Alternating Forms Saturation
-- =========================================================================

/-- (12) Dual Polar exact row-sum identity: b_1 + b_1 * q = b_1 * (q + 1). -/
theorem dual_polar_bbt_row_sum (b1 q : Int) :
    b1 + b1 * q = b1 * (q + 1) := by
  rw [Int.mul_add, Int.mul_one, Int.add_comm]

/-- (13) Dual Polar V_h and V_f excess positivity for q >= 1, K >= 2, F >= 1. -/
theorem dual_polar_excess_nonneg (q K F : Int) (hq : 1 ≤ q) (hK : 2 ≤ K) (hF : 1 ≤ F) :
    0 ≤ F * K * (q - 1) ∧ 0 < F * (K * (q - 1) + 2) := by
  have h1 : 0 ≤ K * (q - 1) := int_mul_nonneg (by omega) (by omega)
  constructor
  · exact int_mul_nonneg (int_mul_nonneg (by omega) (by omega)) (by omega)
  · exact int_mul_pos (by omega) (by omega)

/-- (14) Hermitian Forms Her_{q^2}(n) V_h excess K*(q - 2)*(q + 1) >= 0 for q >= 2, K >= 2,
    and EXACT EINSTEIN ISOTROPY (= 0) at q = 2 for every n >= 2! -/
theorem hermitian_excess_and_einstein (q K : Int) (hq : 2 ≤ q) (hK : 2 ≤ K) :
    0 ≤ K * (q - 2) * (q + 1) ∧ K * (2 - 2) * (2 + 1) = 0 := by
  constructor
  · exact int_mul_nonneg (int_mul_nonneg (by omega) (by omega)) (by omega)
  · omega

/-- (15) Hermitian Forms Her_{q^2}(n) V_f excess K*(q - 2)*(q + 1) + 2 > 0 for q >= 2, K >= 2. -/
theorem hermitian_excess_f_pos (q K : Int) (hq : 2 ≤ q) (hK : 2 ≤ K) :
    0 < K * (q - 2) * (q + 1) + 2 := by
  have h := (hermitian_excess_and_einstein q K hq hK).1
  omega

/-- (16) Alternating Forms Alt_q(n) V_1 excess (Q*q + 1)*(Q*q^2 - 1) > 0 for q >= 2, Q >= 4. -/
theorem alt_excess_v1_pos (q Q : Int) (hq : 2 ≤ q) (hQ : 4 ≤ Q) :
    0 < (Q * q + 1) * (Q * (q * q) - 1) := by
  have hq2 : 4 ≤ q * q := by
    have h := int_mul_nonneg (show 0 ≤ q - 2 by omega) (show 0 ≤ q + 2 by omega)
    rw [Int.sub_mul, Int.mul_add, Int.mul_add] at h
    have c : 2 * q = q * 2 := Int.mul_comm 2 q
    omega
  have hQq : 0 < Q * q := int_mul_pos (by omega) (by omega)
  have hQqq : 16 ≤ Q * (q * q) := by
    have h := int_mul_nonneg (show 0 ≤ Q - 4 by omega) (show 0 ≤ q * q - 4 by omega)
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub] at h
    have c : 4 * (q * q) = (q * q) * 4 := Int.mul_comm 4 (q * q)
    omega
  exact int_mul_pos (by omega) (by omega)

/-- (17) Alternating Forms Alt_q(n) V_2 excess (Q*q - 1)*(Q*q^2 + 2*Q + 2*q - 1) > 0 for q >= 2, Q >= 4. -/
theorem alt_excess_v2_pos (q Q : Int) (hq : 2 ≤ q) (hQ : 4 ≤ Q) :
    0 < (Q * q - 1) * (Q * (q * q) + 2 * Q + 2 * q - 1) := by
  have hQq : 8 ≤ Q * q := by
    have h := int_mul_nonneg (show 0 ≤ Q - 4 by omega) (show 0 ≤ q - 2 by omega)
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub] at h
    have c : 4 * q = q * 4 := Int.mul_comm 4 q
    omega
  have hQqq : 0 < Q * (q * q) := int_mul_pos (by omega) (int_mul_pos (by omega) (by omega))
  exact int_mul_pos (by omega) (by omega)

/-- (17b) Alternating Forms Alt_q(n) V_f excess Q^2*q*(q^2 + 2) - Q*q*(q + 1) - 1 > 0 for q >= 2, Q >= 4. -/
theorem alt_excess_f_pos (q Q : Int) (hq : 2 ≤ q) (hQ : 4 ≤ Q) :
    0 < (Q * Q) * q * (q * q + 2) - Q * q * (q + 1) - 1 := by
  have h1 : q + 1 ≤ q * q + 2 := by
    have h := int_mul_nonneg (show 0 ≤ q - 2 by omega) (show 0 ≤ q + 1 by omega)
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_one] at h
    have c : 2 * q = q * 2 := Int.mul_comm 2 q
    omega
  have hQ2 : 4 * Q ≤ Q * Q := by
    have h := int_mul_nonneg (show 0 ≤ Q - 4 by omega) (show 0 ≤ Q by omega)
    rw [Int.sub_mul] at h; omega
  have hQq_pos : 0 < Q * q := int_mul_pos (by omega) (by omega)
  have h2 : Q * q + 1 ≤ (Q * Q) * q := by
    have h := int_mul_nonneg (show 0 ≤ Q * Q - 4 * Q by omega) (show 0 ≤ q by omega)
    rw [Int.sub_mul, Int.mul_assoc 4 Q q] at h
    omega
  have h3a : (Q * q + 1) * (q + 1) ≤ (Q * Q) * q * (q + 1) := by
    have h := int_mul_nonneg (show 0 ≤ (Q * Q) * q - (Q * q + 1) by omega) (show 0 ≤ q + 1 by omega)
    rw [Int.sub_mul] at h; omega
  have h3b : (Q * Q) * q * (q + 1) ≤ (Q * Q) * q * (q * q + 2) := by
    have h := int_mul_nonneg (show 0 ≤ (Q * Q) * q by omega) (show 0 ≤ (q * q + 2) - (q + 1) by omega)
    rw [Int.mul_sub] at h; omega
  have h4 : (Q * q + 1) * (q + 1) = Q * q * (q + 1) + (q + 1) := by
    rw [Int.add_mul, Int.one_mul]
  omega

-- =========================================================================
-- Part V: Unified Class-2 Bipartite Degree d_bip >= 1 (Lin-Lu-Yau = 2 + a_1)
-- =========================================================================

/-- (18) Bil_q(d, e) and Her_{q^2}(n) Class-2 bipartite degrees:
    d_bip(Bil) = q^2 - q + 1 >= 3 and d_bip(Her) = q^2 - q - 1 >= 1 for all q >= 2. -/
theorem dbip_bil_her_pos (q : Int) (hq : 2 ≤ q) :
    3 ≤ q * q - q + 1 ∧ 1 ≤ q * q - q - 1 := by
  have h := int_mul_nonneg (show 0 ≤ q - 2 by omega) (show 0 ≤ q + 1 by omega)
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_one] at h
  have c : 2 * q = q * 2 := Int.mul_comm 2 q
  constructor
  · omega
  · omega

/-- (19) Grassmann J_q(n, k) and Dual Polar Class-2 bipartite degrees:
    d_bip(Grassmann) = q^2 >= 4 and d_bip(Dual Polar) = q >= 2 for all q >= 2. -/
theorem dbip_grassmann_dp_pos (q : Int) (hq : 2 ≤ q) :
    4 ≤ q * q ∧ 2 ≤ q := by
  have h := int_mul_nonneg (show 0 ≤ q - 2 by omega) (show 0 ≤ q + 2 by omega)
  rw [Int.sub_mul, Int.mul_add, Int.mul_add] at h
  have c : 2 * q = q * 2 := Int.mul_comm 2 q
  constructor
  · omega
  · exact hq

/-- (20) Alternating Forms Alt_q(n) Class-2 bipartite degree:
    d_bip(Alt) = q^4 - q^3 + q = q * (q^2*(q - 1) + 1) >= 10 for all q >= 2. -/
theorem dbip_alt_pos (q : Int) (hq : 2 ≤ q) :
    10 ≤ q * (q * q * (q - 1) + 1) := by
  have hq2 : 4 ≤ q * q := (dbip_grassmann_dp_pos q hq).1
  have h1 : 4 ≤ q * q * (q - 1) := by
    have h := int_mul_nonneg (show 0 ≤ q * q - 4 by omega) (show 0 ≤ q - 1 by omega)
    rw [Int.sub_mul] at h
    omega
  have h2 : 10 ≤ q * (q * q * (q - 1) + 1) := by
    have h := int_mul_nonneg (show 0 ≤ q - 2 by omega) (show 0 ≤ q * q * (q - 1) + 1 - 5 by omega)
    rw [Int.sub_mul, Int.mul_sub] at h
    have c : 2 * (q * q * (q - 1) + 1) = (q * q * (q - 1) + 1) * 2 := Int.mul_comm _ _
    omega
  exact h2

-- =========================================================================
-- Part VI: Erbar-Maas F_q-Line + Triangle + 4-Cycle Bochner Identities
-- =========================================================================

/-- (21) Exact F_q-line + non-collinear triangle curvature budget identity (scaled by 2):
    (q + 2) + (a_1 - (q - 2)) = 4 + a_1 = 2 * (2 + a_1 / 2) = alpha_MLSI lower bound! -/
theorem em_fq_line_triangle_sum (q a1 : Int) :
    (q + 2) + (a1 - (q - 2)) = 4 + a1 := by
  omega

/-- (22) Exact 4-cycle Bochner concavity factorization identity (scaled by 2):
    (th2 - th1)*u^2 + (th1 - th2)*v^2 + 2*(th1*u*(u - v) + th2*v*(v - u))
      = (th1 + th2) * (u - v)^2 >= 0! -/
theorem em_four_cycle_square (th1 th2 u v : Int) :
    (th2 - th1) * (u * u) + (th1 - th2) * (v * v) + 2 * (th1 * u * (u - v) + th2 * v * (v - u))
      = (th1 + th2) * ((u - v) * (u - v)) := by
  have h1 : th1 * u * (u - v) = th1 * (u * u) - th1 * (u * v) := by
    rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc]
  have h2 : th2 * v * (v - u) = th2 * (v * v) - th2 * (u * v) := by
    rw [Int.mul_sub, Int.mul_assoc, Int.mul_assoc, Int.mul_comm v u]
  have h3 : (th2 - th1) * (u * u) = th2 * (u * u) - th1 * (u * u) := Int.sub_mul _ _ _
  have h4 : (th1 - th2) * (v * v) = th1 * (v * v) - th2 * (v * v) := Int.sub_mul _ _ _
  have h5 : (th1 + th2) * ((u - v) * (u - v))
      = (th1 + th2) * (u * u) + (th1 + th2) * (v * v) - 2 * ((th1 + th2) * (u * v)) := by
    have sq : (u - v) * (u - v) = u * u + v * v - 2 * (u * v) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]; omega
    have c2 : (th1 + th2) * (2 * (u * v)) = 2 * ((th1 + th2) * (u * v)) := by
      rw [← Int.mul_assoc, Int.mul_comm (th1 + th2) 2, Int.mul_assoc]
    rw [sq, Int.mul_sub, Int.mul_add, c2]
  rw [h1, h2, h3, h4, h5]
  rw [Int.add_mul, Int.add_mul, Int.add_mul]
  omega

/-- (23) Exact triangle Bochner concavity excess identity (scaled by 2):
    (c - th_ab)*u^2 + 2*th_ab*u^2 = (c + th_ab)*u^2 >= th_ab*u^2 for c >= 0! -/
theorem em_triangle_concavity_excess (c th_ab u : Int) (hc : 0 ≤ c) :
    (c - th_ab) * (u * u) + 2 * th_ab * (u * u) = (c + th_ab) * (u * u)
      ∧ th_ab * (u * u) ≤ (c + th_ab) * (u * u) := by
  have heq : (c - th_ab) * (u * u) + 2 * th_ab * (u * u) = (c + th_ab) * (u * u) := by
    rw [Int.sub_mul, Int.add_mul, Int.mul_assoc 2]; omega
  constructor
  · exact heq
  · rw [Int.add_mul]
    have hu2 : 0 ≤ u * u := by
      by_cases hu : 0 ≤ u
      · exact int_mul_nonneg hu hu
      · have hnu : 0 ≤ -u := by omega
        have := int_mul_nonneg hnu hnu
        rw [Int.neg_mul_neg] at this; exact this
    have hcu : 0 ≤ c * (u * u) := int_mul_nonneg hc hu2
    omega

-- =========================================================================
-- Part VII: Universal Classical-Parameter Lichnerowicz Chasm
-- =========================================================================

/-- (24) Exact Universal Classical-Parameter Lichnerowicz Chasm Identity:
    Let BD = 1 + b * BD1 (i.e. [D]_b = 1 + b * [D-1]_b),
    k = be * BD, a_1 = al*(BD - 1) + be - 1, th_1 = BD1*(be - al) - 1.
    Then (k - th_1) - (2 + a_1) = (b - 1) * (be - al) * BD1!
    Instantly vanishes at b = 1 (Hamming/Johnson Lichnerowicz sharpness)
    and is strictly positive whenever b >= 2, be > al, BD1 >= 1! -/
theorem universal_lichnerowicz_chasm (b al be BD1 : Int) :
    let BD := 1 + b * BD1
    let k := be * BD
    let a1 := al * (BD - 1) + be - 1
    let th1 := BD1 * (be - al) - 1
    (k - th1) - (2 + a1) = (b - 1) * (be - al) * BD1 := by
  intro BD k a1 th1
  dsimp [BD, k, a1, th1]
  have h1 : be * (1 + b * BD1) = be + be * b * BD1 := by
    rw [Int.mul_add, Int.mul_one, ← Int.mul_assoc]
  have h2 : al * (1 + b * BD1 - 1) = al * b * BD1 := by
    have : 1 + b * BD1 - 1 = b * BD1 := by omega
    rw [this, ← Int.mul_assoc]
  have h3 : BD1 * (be - al) = be * BD1 - al * BD1 := by
    rw [Int.mul_sub, Int.mul_comm BD1 be, Int.mul_comm BD1 al]
  have h4 : (b - 1) * (be - al) * BD1
      = be * b * BD1 - al * b * BD1 - be * BD1 + al * BD1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.one_mul]
    rw [Int.sub_mul, Int.sub_mul, Int.sub_mul]
    rw [Int.mul_comm b be, Int.mul_comm b al]
    omega
  rw [h1, h2, h3, h4]
  omega

/-- (25) Hermitian Forms Her_{q^2}(n) Spectral Gap & Exponential Lichnerowicz Chasm:
    For q >= 2 and Q = q^{2n - 2} >= q^2 >= 4,
    lambda_1 = Q * (q - 1) > q = K_LLY (chasm = Q*(q-1) - q >= 2)! -/
theorem hermitian_spectral_gap_chasm (q Q : Int) (hq : 2 ≤ q) (hQ : q * q ≤ Q) :
    2 ≤ Q * (q - 1) - q := by
  have hq2 : 4 ≤ q * q := (dbip_grassmann_dp_pos q hq).1
  have hQ4 : 4 ≤ Q := by omega
  have h1 : Q * (q - 1) - q = (Q - 2) * (q - 1) + (q - 2) := by
    rw [Int.mul_sub, Int.mul_one, Int.sub_mul, Int.mul_sub, Int.mul_one]; omega
  rw [h1]
  have h2 : 2 ≤ (Q - 2) * (q - 1) := by
    have h := int_mul_nonneg (show 0 ≤ Q - 4 by omega) (show 0 ≤ q - 1 by omega)
    rw [Int.sub_mul] at h
    omega
  omega

end QDeformedDiscreteRicci
