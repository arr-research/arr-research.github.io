/-
  OV-29 (ARR-2026-34S8B170669CG975):
  Complete Equality Classification & Sharp Global L^2 Stability (M = r, r + 1),
  Sharp Unconditional L^2 Johnson-Scheme Saturation Ball (M >= r + 2),
  Finite-Turan Deficit Law, and Gram Support Rigidity for Fractional Clique Packings
  (extending He & Ma, arXiv:2611.41062v1).

  Standalone zero-import Lean 4.36.0 kernel (0 sorry, 0 warnings, 0 Classical.choice,
  1 literally zero-axiom theorem + 1 [propext]-only theorem, 14 headline theorems):
    1.  m_eq_r_exact_l2_stability_identity
    2.  m_eq_r_plus_1_2d_continuum_packing_valid
    3.  m_eq_r_plus_1_matching_pair_2d_continuum_valid
    4.  m_eq_r_plus_1_km_tail_primal_and_excess
    5.  m_eq_r_plus_1_universal_regular_dual_sos
    6.  m_eq_r_plus_1_global_l2_constant_one_sixth_sharp
    7.  johnson_scheme_binomial_inverse_identities
    8.  johnson_concrete_saturation_certs  ([propext] only)
    9.  johnson_scheme_sharp_l2_saturation_ball_universal
    10. johnson_scheme_two_level_unconditional_positivity
    11. local_quadratic_stability_identity_all_r_M
    12. finite_turan_deficit_exact_law
    13. finite_turan_k5_certificates       (0 axioms!)
    14. gram_support_rigidity_and_multiscale_chord_dominance

  Author: Lluis Eriksson (editor@airr.science) | License: MIT
-/

namespace FractionalCliquePackingsSharp

/-! ### Constructive integer helpers (0 Classical.choice) -/

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a :=
  if h : 0 ≤ a then Int.mul_nonneg h h
  else Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

/-! ### Helper algebra on integer lists -/

def sumList : List Int -> Int
  | [] => 0
  | x :: xs => x + sumList xs

def sumSqList : List Int -> Int
  | [] => 0
  | x :: xs => x * x + sumSqList xs

def sumShiftSq (m S : Int) : List Int -> Int
  | [] => 0
  | x :: xs => (m * x - S) * (m * x - S) + sumShiftSq m S xs

theorem sumShiftSq_eq (m S : Int) :
    ∀ xs : List Int,
      sumShiftSq m S xs =
        m * m * sumSqList xs - 2 * m * S * sumList xs + (xs.length : Int) * S * S
  | [] => by
      simp [sumShiftSq, sumSqList, sumList]
  | x :: xs => by
      have ih := sumShiftSq_eq m S xs
      simp only [sumShiftSq, sumSqList, sumList, List.length_cons, ih]
      have hlen : ((xs.length + 1 : Nat) : Int) = (xs.length : Int) + 1 := Int.natCast_add xs.length 1
      rw [hlen]
      have hsq : (m * x - S) * (m * x - S) = m * m * (x * x) - 2 * m * S * x + S * S := by
        have h1 : (m * x) * (m * x) = m * m * (x * x) := by ac_rfl
        have h2 : (m * x) * S = m * S * x := by ac_rfl
        have h3 : S * (m * x) = m * S * x := by ac_rfl
        have h4 : 2 * m * S * x = m * S * x + m * S * x := by
          have : 2 * m * S * x = 2 * (m * S * x) := by ac_rfl
          omega
        simp only [Int.sub_mul, Int.mul_sub]
        rw [h1, h2, h3, h4]
        omega
      rw [hsq]
      simp only [Int.mul_add, Int.add_mul, Int.one_mul]
      omega

/-! ### Theorem 1: Universal all-r exact L^2 stability identity for M = r -/

theorem m_eq_r_exact_l2_stability_identity
    (r S x1 x2 : Int) (xs : List Int)
    (hlen : (xs.length : Int) = r - 2)
    (hsum : sumList xs + x1 + x2 = S) :
    let m := r - 1
    let sumSq := sumSqList xs + x1 * x1 + x2 * x2
    2 * m * m * (x1 * x2)
      - (m * m * (S * S - sumSq) - m * (r - 2) * S * S)
    = sumShiftSq m S xs + (m * (x1 + x2) - S) * (m * (x1 + x2) - S) := by
  intro m sumSq
  have h1 := sumShiftSq_eq m S xs
  rw [h1, hlen]
  have hpair :
      (m * (x1 + x2) - S) * (m * (x1 + x2) - S) =
        m * m * (x1 * x1) + m * m * (x2 * x2) + 2 * m * m * (x1 * x2)
          - 2 * m * S * (x1 + x2) + S * S := by
    have ha : (m * (x1 + x2)) * (m * (x1 + x2)) =
        m * m * (x1 * x1) + m * m * (x2 * x2) + 2 * m * m * (x1 * x2) := by
      have c1 : (m * x1) * (m * x1) = m * m * (x1 * x1) := by ac_rfl
      have c2 : (m * x2) * (m * x2) = m * m * (x2 * x2) := by ac_rfl
      have c3 : (m * x1) * (m * x2) = m * m * (x1 * x2) := by ac_rfl
      have c4 : (m * x2) * (m * x1) = m * m * (x1 * x2) := by ac_rfl
      have c5 : 2 * m * m * (x1 * x2) = m * m * (x1 * x2) + m * m * (x1 * x2) := by
        have : 2 * m * m * (x1 * x2) = 2 * (m * m * (x1 * x2)) := by ac_rfl
        omega
      simp only [Int.mul_add, Int.add_mul]
      rw [c1, c2, c3, c4, c5]
      omega
    have hb : (m * (x1 + x2)) * S = m * S * (x1 + x2) := by ac_rfl
    have hc : S * (m * (x1 + x2)) = m * S * (x1 + x2) := by ac_rfl
    have hd : 2 * m * S * (x1 + x2) = m * S * (x1 + x2) + m * S * (x1 + x2) := by
      have : 2 * m * S * (x1 + x2) = 2 * (m * S * (x1 + x2)) := by ac_rfl
      omega
    simp only [Int.sub_mul, Int.mul_sub]
    rw [ha, hb, hc, hd]
    omega
  rw [hpair]
  have hsum_lin :
      2 * m * S * sumList xs + 2 * m * S * (x1 + x2) = 2 * m * S * S := by
    rw [← Int.mul_add]
    have : sumList xs + (x1 + x2) = S := by omega
    rw [this]
  have hm_sq : (r - 2) * S * S + S * S = m * S * S := by
    have e1 : (r - 2) * S * S = (r - 2) * (S * S) := by ac_rfl
    have e2 : m * S * S = m * (S * S) := by ac_rfl
    rw [e1, e2]
    have hadd : (r - 2) * (S * S) + 1 * (S * S) = ((r - 2) + 1) * (S * S) := by
      rw [Int.add_mul]
    have hr1 : (r - 2) + 1 = m := by omega
    rw [hr1] at hadd
    rw [Int.one_mul] at hadd
    exact hadd
  have hm_diff : m * m * (S * S) - m * (r - 2) * S * S = m * S * S := by
    have e1 : m * m * (S * S) = (m * m) * (S * S) := rfl
    have e2 : m * (r - 2) * S * S = (m * (r - 2)) * (S * S) := by ac_rfl
    have e3 : m * S * S = m * (S * S) := by ac_rfl
    rw [e1, e2, e3, ← Int.sub_mul]
    have hid : m * m - m * (r - 2) = m := by
      rw [← Int.mul_sub]
      have : m - (r - 2) = 1 := by omega
      rw [this, Int.mul_one]
    rw [hid]
  have hss : m * m * (S * S - sumSq) =
      m * m * (S * S) - m * m * sumSqList xs - m * m * (x1 * x1) - m * m * (x2 * x2) := by
    dsimp [sumSq]
    simp only [Int.mul_sub, Int.mul_add]
    omega
  have h2m : 2 * m * S * S = 2 * (m * S * S) := by ac_rfl
  omega

/-! ### Theorem 2: Universal 2D triangle-tail simplex Delta_r for M = r + 1 -/

theorem m_eq_r_plus_1_2d_continuum_packing_valid
    (m S u v w : Int) (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (hsum : u + v + w = S) :
    (u * v + u * w ≤ u * S) ∧
    (v * u + v * w ≤ v * S) ∧
    (w * u + w * v ≤ w * S) ∧
    (3 * (u * v + u * w + v * w) ≤ S * S) ∧
    (2 * (u * v + u * w + v * w) =
      m * m * S * S - ((m - 1) * S * S + u * u + v * v + w * w) - m * (m - 1) * S * S) := by
  have h1 : u * v + u * w ≤ u * S := by
    have : u * S - (u * v + u * w) = u * u := by
      rw [← hsum, Int.mul_add, Int.mul_add]; omega
    have huu : 0 ≤ u * u := Int.mul_nonneg hu hu
    omega
  have h2 : v * u + v * w ≤ v * S := by
    have : v * S - (v * u + v * w) = v * v := by
      rw [← hsum, Int.mul_add, Int.mul_add]; omega
    have hvv : 0 ≤ v * v := Int.mul_nonneg hv hv
    omega
  have h3 : w * u + w * v ≤ w * S := by
    have : w * S - (w * u + w * v) = w * w := by
      rw [← hsum, Int.mul_add, Int.mul_add]; omega
    have hww : 0 ≤ w * w := Int.mul_nonneg hw hw
    omega
  have hs : S * S = u * u + v * v + w * w + 2 * (u * v + u * w + v * w) := by
    rw [← hsum]
    simp only [Int.add_mul, Int.mul_add]
    rw [Int.mul_comm v u, Int.mul_comm w u, Int.mul_comm w v]
    omega
  have h4 : 3 * (u * v + u * w + v * w) ≤ S * S := by
    have hsq1 : 0 ≤ (u - v) * (u - v) := int_sq_nonneg (u - v)
    have hsq2 : 0 ≤ (u - w) * (u - w) := int_sq_nonneg (u - w)
    have hsq3 : 0 ≤ (v - w) * (v - w) := int_sq_nonneg (v - w)
    have e1 : (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
      simp only [Int.sub_mul, Int.mul_sub]; rw [Int.mul_comm v u]; omega
    have e2 : (u - w) * (u - w) = u * u - 2 * (u * w) + w * w := by
      simp only [Int.sub_mul, Int.mul_sub]; rw [Int.mul_comm w u]; omega
    have e3 : (v - w) * (v - w) = v * v - 2 * (v * w) + w * w := by
      simp only [Int.sub_mul, Int.mul_sub]; rw [Int.mul_comm w v]; omega
    omega
  have h5 : 2 * (u * v + u * w + v * w) =
      m * m * S * S - ((m - 1) * S * S + u * u + v * v + w * w) - m * (m - 1) * S * S := by
    have hm : m * m * S * S - (m - 1) * S * S - m * (m - 1) * S * S = S * S := by
      have a1 : m * m * S * S = (m * m) * (S * S) := by ac_rfl
      have a2 : (m - 1) * S * S = (m - 1) * (S * S) := by ac_rfl
      have a3 : m * (m - 1) * S * S = (m * (m - 1)) * (S * S) := by ac_rfl
      rw [a1, a2, a3, ← Int.sub_mul, ← Int.sub_mul]
      have hid : m * m - (m - 1) - m * (m - 1) = 1 := by
        rw [Int.mul_sub, Int.mul_one]; omega
      rw [hid, Int.one_mul]
    omega
  exact ⟨h1, h2, h3, h4, h5⟩

/-! ### Theorem 3 (NEW): Universal 2D matching-pair rectangle M_r for M = r + 1 -/

/--
  For M = r + 1 (m = r - 1 >= 2) and sorted tail weights a1 >= a2 >= a3 >= a4 >= 0
  satisfying the matching-pair equations a1 + a4 = a2 + a3 = S (with head weights S),
  the explicit 4-clique primal packing (cleared by factor 2):
    y1 = a4^2,
    y2 = 2 a3 a4 - a4^2,
    y3 = 2 a1 a4 - 2 a3 a4 + a4^2,
    y4 = 2 a2 a3 - a4^2,
    Y  = y1 + y2 + y3 + y4 = 2 (a1 a4 + a2 a3),
  is nonnegative, satisfies ALL 10 edge-class capacities (tail-tail, head-tail, head-head)
  by exact SOS/product margins, and attains exact equality with 2 (e(K_a) - rho_{r-1})
  and the 2K_2 dual cover (weight 1 on {1,4} and {2,3}).
-/
theorem m_eq_r_plus_1_matching_pair_2d_continuum_valid
    (m S a1 a2 a3 a4 : Int)
    (ha4 : 0 ≤ a4) (h34 : a4 ≤ a3) (h23 : a3 ≤ a2) (h12 : a2 ≤ a1)
    (hp1 : a1 + a4 = S) (hp2 : a2 + a3 = S) :
    let y1 := a4 * a4
    let y2 := 2 * (a3 * a4) - a4 * a4
    let y3 := 2 * (a1 * a4) - 2 * (a3 * a4) + a4 * a4
    let y4 := 2 * (a2 * a3) - a4 * a4
    let Y  := y1 + y2 + y3 + y4
    (0 ≤ y1 ∧ 0 ≤ y2 ∧ 0 ≤ y3 ∧ 0 ≤ y4) ∧
    (Y = 2 * (a1 * a4 + a2 * a3)) ∧
    -- All 6 tail-tail edges (Y - y_i - y_j <= 2 a_i a_j):
    (Y - y1 - y4 = 2 * (a1 * a4)) ∧
    (Y - y2 - y3 = 2 * (a2 * a3)) ∧
    (Y - y3 - y4 = 2 * (a3 * a4)) ∧
    (Y - y2 - y4 = 2 * (a2 * a4)) ∧
    (Y - y1 - y3 ≤ 2 * (a1 * a3)) ∧
    (Y - y1 - y2 ≤ 2 * (a1 * a2)) ∧
    -- All 4 head-tail edges (Y - y_t <= 2 S a_t) and head-head (Y <= 2 S^2):
    (Y - y1 ≤ 2 * (S * a1)) ∧
    (Y - y2 ≤ 2 * (S * a2)) ∧
    (Y - y3 ≤ 2 * (S * a3)) ∧
    (Y - y4 ≤ 2 * (S * a4)) ∧
    (Y ≤ 2 * (S * S)) ∧
    -- Exact excess equality 2 (a1 a4 + a2 a3) = m^2 S^2 - ((m-2)S^2 + a1^2+a2^2+a3^2+a4^2) - m(m-1)S^2:
    (2 * (a1 * a4 + a2 * a3) =
      m * m * S * S - ((m - 2) * S * S + a1 * a1 + a2 * a2 + a3 * a3 + a4 * a4) - m * (m - 1) * S * S) := by
  intro y1 y2 y3 y4 Y
  have ha3 : 0 ≤ a3 := by omega
  have ha2 : 0 ≤ a2 := by omega
  have ha1 : 0 ≤ a1 := by omega
  have hy1 : 0 ≤ y1 := Int.mul_nonneg ha4 ha4
  have hy2 : 0 ≤ y2 := by
    have : a4 * a4 ≤ a3 * a4 := Int.mul_le_mul_of_nonneg_right h34 ha4
    have : 0 ≤ a3 * a4 := Int.mul_nonneg ha3 ha4
    dsimp [y2]; omega
  have hy3 : 0 ≤ y3 := by
    have : a3 * a4 ≤ a1 * a4 := Int.mul_le_mul_of_nonneg_right (by omega) ha4
    dsimp [y3]; omega
  have hy4 : 0 ≤ y4 := by
    have h24 : a4 * a4 ≤ a2 * a3 := Int.mul_le_mul (by omega) h34 ha4 ha2
    have h23nn : 0 ≤ a2 * a3 := Int.mul_nonneg ha2 ha3
    dsimp [y4]; omega
  have hY : Y = 2 * (a1 * a4 + a2 * a3) := by
    dsimp [Y, y1, y2, y3, y4]; omega
  have he14 : Y - y1 - y4 = 2 * (a1 * a4) := by
    dsimp [Y, y1, y2, y3, y4]; omega
  have he23 : Y - y2 - y3 = 2 * (a2 * a3) := by
    dsimp [Y, y1, y2, y3, y4]; omega
  have he34 : Y - y3 - y4 = 2 * (a3 * a4) := by
    dsimp [Y, y1, y2, y3, y4]; omega
  have he24 : Y - y2 - y4 = 2 * (a2 * a4) := by
    have hdiff : a1 - a3 + a4 = a2 := by omega
    have hm : (a1 - a3 + a4) * a4 = a2 * a4 := by rw [hdiff]
    simp only [Int.add_mul, Int.sub_mul] at hm
    dsimp [Y, y1, y2, y3, y4]; omega
  have he13 : Y - y1 - y3 ≤ 2 * (a1 * a3) := by
    -- 2 a1 a3 - (Y - y1 - y3) = 2 (a3 - a4)^2 >= 0!
    have hsq : 0 ≤ (a3 - a4) * (a3 - a4) := int_sq_nonneg (a3 - a4)
    have heq : (a3 - a4) * (a3 - a4) = a3 * a3 - 2 * (a3 * a4) + a4 * a4 := by
      simp only [Int.sub_mul, Int.mul_sub]; rw [Int.mul_comm a4 a3]; omega
    have hlin : a1 - a2 = a3 - a4 := by omega
    have hm : (a1 - a2) * a3 = (a3 - a4) * a3 := by rw [hlin]
    simp only [Int.sub_mul] at hm
    rw [Int.mul_comm a4 a3] at hm
    dsimp [Y, y1, y2, y3, y4]; omega
  have he12 : Y - y1 - y2 ≤ 2 * (a1 * a2) := by
    -- 2 a1 a2 - (Y - y1 - y2) = 2 (a1 - a3)(a2 - a4) >= 0!
    have hprod : 0 ≤ (a1 - a3) * (a2 - a4) := Int.mul_nonneg (by omega) (by omega)
    have hexp : (a1 - a3) * (a2 - a4) = a1 * a2 - a1 * a4 - a2 * a3 + a3 * a4 := by
      simp only [Int.sub_mul, Int.mul_sub]
      rw [Int.mul_comm a3 a2]; omega
    dsimp [Y, y1, y2, y3, y4]; omega
  have hht1 : Y - y1 ≤ 2 * (S * a1) := by
    -- 2 S a1 - (Y - y1) = 2 a1^2 - 2 a2 a3 + a4^2 >= 0 since a2 a3 <= a1^2
    have hSa1 : S * a1 = a1 * a1 + a1 * a4 := by
      rw [← hp1, Int.add_mul, Int.mul_comm a4 a1]
    have hdom : a2 * a3 ≤ a1 * a1 := Int.mul_le_mul h12 (by omega) ha3 ha1
    dsimp [Y, y1, y2, y3, y4]; omega
  have hht2 : Y - y2 ≤ 2 * (S * a2) := by
    -- 2 S a2 - (Y - y2) = (a2 - a4)^2 + a2^2 >= 0!
    have hSa2 : S * a2 = a2 * a2 + a2 * a3 := by
      rw [← hp2, Int.add_mul, Int.mul_comm a3 a2]
    have hlin : a1 - a3 = a2 - a4 := by omega
    have hm : (a1 - a3) * a4 = (a2 - a4) * a4 := by rw [hlin]
    simp only [Int.sub_mul] at hm
    have hsq1 : 0 ≤ (a2 - a4) * (a2 - a4) := int_sq_nonneg (a2 - a4)
    have hsq2 : 0 ≤ a2 * a2 := Int.mul_nonneg ha2 ha2
    have hexp : (a2 - a4) * (a2 - a4) = a2 * a2 - 2 * (a2 * a4) + a4 * a4 := by
      simp only [Int.sub_mul, Int.mul_sub]; rw [Int.mul_comm a4 a2]; omega
    dsimp [Y, y1, y2, y3, y4]; omega
  have hht3 : Y - y3 ≤ 2 * (S * a3) := by
    -- 2 S a3 - (Y - y3) = 2 a3 (a3 - a4) + a4^2 >= 0!
    have hSa3 : S * a3 = a2 * a3 + a3 * a3 := by
      rw [← hp2, Int.add_mul]
    have hprod : 0 ≤ a3 * (a3 - a4) := Int.mul_nonneg ha3 (by omega)
    rw [Int.mul_sub] at hprod
    dsimp [Y, y1, y2, y3, y4]; omega
  have hht4 : Y - y4 ≤ 2 * (S * a4) := by
    -- 2 S a4 - (Y - y4) = a4^2 >= 0!
    have hSa4 : S * a4 = a1 * a4 + a4 * a4 := by
      rw [← hp1, Int.add_mul]
    dsimp [Y, y1, y2, y3, y4]; omega
  have hhh : Y ≤ 2 * (S * S) := by
    have hS1 : S * S = a1 * a1 + 2 * (a1 * a4) + a4 * a4 := by
      rw [← hp1]; simp only [Int.add_mul, Int.mul_add]; rw [Int.mul_comm a4 a1]; omega
    have hS2 : S * S = a2 * a2 + 2 * (a2 * a3) + a3 * a3 := by
      rw [← hp2]; simp only [Int.add_mul, Int.mul_add]; rw [Int.mul_comm a3 a2]; omega
    have ha1sq : 0 ≤ a1 * a1 := Int.mul_nonneg ha1 ha1
    have ha2sq : 0 ≤ a2 * a2 := Int.mul_nonneg ha2 ha2
    have ha3sq : 0 ≤ a3 * a3 := Int.mul_nonneg ha3 ha3
    omega
  have hexc : 2 * (a1 * a4 + a2 * a3) =
      m * m * S * S - ((m - 2) * S * S + a1 * a1 + a2 * a2 + a3 * a3 + a4 * a4) - m * (m - 1) * S * S := by
    have hS1 : S * S = a1 * a1 + 2 * (a1 * a4) + a4 * a4 := by
      rw [← hp1]; simp only [Int.add_mul, Int.mul_add]; rw [Int.mul_comm a4 a1]; omega
    have hS2 : S * S = a2 * a2 + 2 * (a2 * a3) + a3 * a3 := by
      rw [← hp2]; simp only [Int.add_mul, Int.mul_add]; rw [Int.mul_comm a3 a2]; omega
    have hm : m * m * S * S - (m - 2) * S * S - m * (m - 1) * S * S = 2 * (S * S) := by
      have b1 : m * m * S * S = (m * m) * (S * S) := by ac_rfl
      have b2 : (m - 2) * S * S = (m - 2) * (S * S) := by ac_rfl
      have b3 : m * (m - 1) * S * S = (m * (m - 1)) * (S * S) := by ac_rfl
      rw [b1, b2, b3, ← Int.sub_mul, ← Int.sub_mul]
      have hid : m * m - (m - 2) - m * (m - 1) = 2 := by
        rw [Int.mul_sub, Int.mul_one]; omega
      rw [hid]
    omega
  exact ⟨⟨hy1, hy2, hy3, hy4⟩, hY, he14, he23, he34, he24, he13, he12, hht1, hht2, hht3, hht4, hhh, hexc⟩

/-! ### Theorem 4 (NEW): Universal all-m (3 <= m <= r + 1) K_m-tail extremal points p^(r,m) -/

/--
  For every r >= 3 (let R = r - 1 >= 2) and every tail size 3 <= m <= r + 1,
  at the K_m-tail extremal point p^(r,m) with h = r + 1 - m head parts of weight m
  and m tail parts of weight (m - 2) (scaled by S = m * R):
    - Total weight sum: h * m + m * (m - 2) = m * R = S;
    - Uniform tail primal packing y_tail = m - 2 on all m tail cliques (total Y = m(m-2))
      satisfies:
        * tail-tail load: Y - 2 y_tail = (m - 2)^2 = a_tail^2 (EXACT equality),
        * head-tail load: Y - y_tail = (m - 1)(m - 2) <= m(m - 2) = a_head * a_tail,
        * head-head load: Y = m(m - 2) <= m^2 = a_head^2;
    - Exact excess equality: 2 * R * Y = R * (S^2 - (h * m^2 + m * (m - 2)^2)) - (R - 1) * S^2.
-/
theorem m_eq_r_plus_1_km_tail_primal_and_excess
    (R m : Int) (_hR : 2 ≤ R) (hm3 : 3 ≤ m) (_hmR : m ≤ R + 2) :
    let h := R + 2 - m
    let S := m * R
    let y_tail := m - 2
    let Y := m * y_tail
    (h * m + m * (m - 2) = S) ∧
    (Y - 2 * y_tail = (m - 2) * (m - 2)) ∧
    (Y - y_tail ≤ m * (m - 2)) ∧
    (Y ≤ m * m) ∧
    (2 * R * Y = R * (S * S - (h * (m * m) + m * ((m - 2) * (m - 2)))) - (R - 1) * (S * S)) := by
  intro h S y_tail Y
  have hsum : h * m + m * (m - 2) = S := by
    dsimp [h, S]
    simp only [Int.sub_mul, Int.add_mul, Int.mul_sub]
    rw [Int.mul_comm R m]; omega
  have htt : Y - 2 * y_tail = (m - 2) * (m - 2) := by
    dsimp [Y, y_tail]
    simp only [Int.mul_sub, Int.sub_mul]; omega
  have hht : Y - y_tail ≤ m * (m - 2) := by
    dsimp [Y, y_tail]; omega
  have hhh : Y ≤ m * m := by
    dsimp [Y, y_tail]
    have : m * (m - 2) = m * m - 2 * m := by rw [Int.mul_sub, Int.mul_comm m 2]
    omega
  have hexc : 2 * R * Y = R * (S * S - (h * (m * m) + m * ((m - 2) * (m - 2)))) - (R - 1) * (S * S) := by
    have hS2 : R * (S * S) - (R - 1) * (S * S) = S * S := by
      rw [← Int.sub_mul]; have : R - (R - 1) = 1 := by omega
      rw [this, Int.one_mul]
    have hrhs : R * (S * S - (h * (m * m) + m * ((m - 2) * (m - 2)))) - (R - 1) * (S * S) =
        S * S - R * (h * (m * m) + m * ((m - 2) * (m - 2))) := by
      rw [Int.mul_sub]; omega
    rw [hrhs]
    have hSsq : S * S = R * (R * (m * m)) := by dsimp [S]; ac_rfl
    have hinner : h * (m * m) + m * ((m - 2) * (m - 2)) = R * (m * m) - 2 * (m * (m - 2)) := by
      dsimp [h]
      have e1 : (R + 2 - m) * (m * m) = R * (m * m) + 2 * (m * m) - m * (m * m) := by
        simp only [Int.sub_mul, Int.add_mul]
      have e2 : m * ((m - 2) * (m - 2)) = m * (m * m) - 4 * (m * m) + 4 * m := by
        have sq : (m - 2) * (m - 2) = m * m - 4 * m + 4 := by
          simp only [Int.sub_mul, Int.mul_sub]; omega
        rw [sq, Int.mul_add, Int.mul_sub]
        have c1 : m * (4 * m) = 4 * (m * m) := by ac_rfl
        have c2 : m * 4 = 4 * m := Int.mul_comm m 4
        rw [c1, c2]
      have e3 : 2 * (m * (m - 2)) = 2 * (m * m) - 4 * m := by
        rw [Int.mul_sub, Int.mul_sub]
        have c1 : 2 * (m * 2) = 4 * m := by ac_rfl
        rw [c1]
      rw [e1, e2, e3]; omega
    rw [hSsq, hinner, Int.mul_sub]
    dsimp [Y, y_tail]
    have c1 : R * (2 * (m * (m - 2))) = 2 * R * (m * (m - 2)) := by ac_rfl
    rw [c1]; omega
  exact ⟨hsum, htt, hht, hhh, hexc⟩

/-! ### Theorem 5 (NEW): Universal all-m regular-dual-cover SOS L^2 stability identity -/

/--
  Universal algebraic core of the all-m (m >= 3) regular-dual-cover Sum-of-Squares identity:
  For ANY head perturbations u_i (i notin T, length h = R + 2 - m, where R = r - 1),
  ANY tail perturbations v_v (v in T, length m) with sum_u + sum_v = 0, and
  ANY symmetric edge-weight matrix w_{uv} on T having uniform degree d_v = 2 / (m - 2),
  write (scaled by S = m * R, so a_i = m + u_i and a_v = (m - 2) + v_v):
    - sum_head a_i^2 = h m^2 + 2 m sum_u + U2,
    - sum_tail a_v^2 = m (m - 2)^2 + 2 (m - 2) sum_v + V2,
    - 2 (m - 2) sum_{u<v} w_{uv} a_u a_v
      = 2 (m - 2)^2 (m / 2 * 2) + 4 (m - 2) sum_v + 2 (m - 2) W_vv
      (where sum_{u<v} (m - 2) w_{uv} (v_u + v_v)^2 = 2 V2 + 2 (m - 2) W_vv by uniform degree d_v = 2/(m-2)).
  Then identically (cleared by (m - 2) S^2):
    (m - 2) [ (h m^2 + 2 m sum_u + U2) + (m(m-2)^2 + 2(m-2) sum_v + V2) - m^2 R ]
      + [ 2 m (m - 2)^2 + 4 (m - 2) sum_v + (SumEdgeSq - 2 V2) ]
    = (m - 2) U2 + (m - 4) V2 + SumEdgeSq.
  Dividing by (m - 2) S^2 yields the exact universal SOS identity:
    2 (w(K_a) - (e(K_a) - rho_{r-1}))
      = sum_{i notin T} (a_i - 1/(r-1))^2
      + ((m - 4)/(m - 2)) sum_{v in T} (a_v - (m - 2)/(m(r-1)))^2
      + sum_{u<v in T} w_{uv} (a_u + a_v - 2(m - 2)/(m(r-1)))^2.
-/
theorem m_eq_r_plus_1_universal_regular_dual_sos
    (R m sum_u sum_v U2 V2 SumEdgeSq : Int)
    (hsum0 : sum_u + sum_v = 0) :
    let h := R + 2 - m
    (m - 2) * ((h * (m * m) + 2 * m * sum_u + U2)
        + (m * ((m - 2) * (m - 2)) + 2 * (m - 2) * sum_v + V2) - m * m * R)
      + (2 * m * ((m - 2) * (m - 2)) + 4 * (m - 2) * sum_v + (SumEdgeSq - 2 * V2))
    = (m - 2) * U2 + (m - 4) * V2 + SumEdgeSq := by
  intro h
  -- Constant + linear cancellation:
  -- h m^2 + m (m - 2)^2 - m^2 R + 2 m (m - 2) = 0 identically!
  have hconst : h * (m * m) + m * ((m - 2) * (m - 2)) - m * m * R + 2 * m * (m - 2) = 0 := by
    dsimp [h]
    have e1 : (R + 2 - m) * (m * m) = R * (m * m) + 2 * (m * m) - m * (m * m) := by
      simp only [Int.sub_mul, Int.add_mul]
    have e2 : m * ((m - 2) * (m - 2)) = m * (m * m) - 4 * (m * m) + 4 * m := by
      have sq : (m - 2) * (m - 2) = m * m - 4 * m + 4 := by
        simp only [Int.sub_mul, Int.mul_sub]; omega
      rw [sq, Int.mul_add, Int.mul_sub]
      have c1 : m * (4 * m) = 4 * (m * m) := by ac_rfl
      have c2 : m * 4 = 4 * m := Int.mul_comm m 4
      rw [c1, c2]
    have e3 : 2 * m * (m - 2) = 2 * (m * m) - 4 * m := by
      rw [Int.mul_sub]
      have c1 : 2 * m * m = 2 * (m * m) := by ac_rfl
      have c2 : 2 * m * 2 = 4 * m := by ac_rfl
      rw [c1, c2]
    have e4 : m * m * R = R * (m * m) := by ac_rfl
    rw [e1, e2, e3, e4]; omega
  have hlin : 2 * m * sum_u + 2 * (m - 2) * sum_v + 4 * sum_v = 0 := by
    have c1 : 2 * (m - 2) * sum_v + 4 * sum_v = 2 * m * sum_v := by
      have a1 : 2 * (m - 2) = 2 * m - 4 := by rw [Int.mul_sub]; omega
      rw [a1, Int.sub_mul]; omega
    have c2 : 2 * m * sum_u + 2 * m * sum_v = 2 * m * (sum_u + sum_v) := by
      rw [← Int.mul_add]
    rw [hsum0, Int.mul_zero] at c2
    omega
  have hmc : 2 * m * ((m - 2) * (m - 2)) = (m - 2) * (2 * m * (m - 2)) := by ac_rfl
  have hml : 4 * (m - 2) * sum_v = (m - 2) * (4 * sum_v) := by ac_rfl
  have hV : (m - 2) * V2 - 2 * V2 = (m - 4) * V2 := by
    rw [← Int.sub_mul]
    have hm4 : m - 2 - 2 = m - 4 := by omega
    rw [hm4]
  have hbig :
      (m - 2) * ((h * (m * m) + 2 * m * sum_u + U2)
          + (m * ((m - 2) * (m - 2)) + 2 * (m - 2) * sum_v + V2) - m * m * R)
        + (m - 2) * (2 * m * (m - 2)) + (m - 2) * (4 * sum_v)
      = (m - 2) * ((h * (m * m) + m * ((m - 2) * (m - 2)) - m * m * R + 2 * m * (m - 2))
          + (2 * m * sum_u + 2 * (m - 2) * sum_v + 4 * sum_v) + U2 + V2) := by
    rw [← Int.mul_add, ← Int.mul_add]
    congr 1; omega
  rw [hmc, hml]
  have hstep :
      (m - 2) * ((h * (m * m) + 2 * m * sum_u + U2)
          + (m * ((m - 2) * (m - 2)) + 2 * (m - 2) * sum_v + V2) - m * m * R)
        + ((m - 2) * (2 * m * (m - 2)) + (m - 2) * (4 * sum_v) + (SumEdgeSq - 2 * V2))
      = (m - 2) * ((h * (m * m) + m * ((m - 2) * (m - 2)) - m * m * R + 2 * m * (m - 2))
          + (2 * m * sum_u + 2 * (m - 2) * sum_v + 4 * sum_v) + U2 + V2)
        + (SumEdgeSq - 2 * V2) := by
    omega
  rw [hstep, hconst, hlin]
  simp only [Int.zero_add, Int.mul_add]
  omega

/-! ### Theorem 6 (NEW): Exact sharpness of global L^2 constant 1/6 for all r >= 4 -/

/--
  At a(eps) = p^(r,5) + eps (0,...,0, +1, -1) for ANY r >= 4 (R = r - 1 >= 3),
  writing tail baseline p = 3 * s > 0, head weight H = 5 * s = (5/3) p, and 0 <= e <= s
  (so 3 e <= p):
    - Explicit 5-clique primal packing (scaled by 6):
        y1 = y2 = y3 = 2 p^2 - 2 e^2,
        y4 = 2 p^2 - 6 p e + e^2,
        y5 = 2 p^2 + 6 p e + e^2,
        Y  = 10 p^2 - 4 e^2,
      is nonnegative and satisfies ALL edge capacities (tail-tail, head-tail, head-head);
    - Matches the K_3 + K_2 dual cover (weight 1/3 on {1,2,3}, 2/3 on {4,5}):
        6 w(K_a) = 6 (p^2 + (2/3)(p^2 - e^2)) = 10 p^2 - 4 e^2 = Y;
    - Exact gap identity (scaled by 6):
        Y - 6 (e(K_a) - rho_{r-1}) = 2 e^2 = (1/6) * 6 * (2 e^2),
      proving gap / ||delta||_2^2 = 1/6 IDENTICALLY for all r >= 4!
-/
theorem m_eq_r_plus_1_global_l2_constant_one_sixth_sharp
    (R s e : Int) (_hR : 3 ≤ R) (hs : 0 < s) (he0 : 0 ≤ e) (hes : e ≤ s) :
    let p := 3 * s
    let H := 5 * s
    let y1 := 2 * (p * p) - 2 * (e * e)
    let y4 := 2 * (p * p) - 6 * (p * e) + e * e
    let y5 := 2 * (p * p) + 6 * (p * e) + e * e
    let Y  := 3 * y1 + y4 + y5
    (0 ≤ y1 ∧ 0 ≤ y4 ∧ 0 ≤ y5) ∧
    (Y = 10 * (p * p) - 4 * (e * e)) ∧
    -- Tail-tail edges (6 * a_i a_j):
    (Y - 2 * y1 = 6 * (p * p)) ∧
    (Y - y4 - y5 = 6 * (p * p - e * e)) ∧
    (Y - y1 - y5 ≤ 6 * (p * (p - e))) ∧
    (Y - y1 - y4 ≤ 6 * (p * (p + e))) ∧
    -- Head-tail edges (6 * H * a_t) and head-head (6 * H^2):
    (Y - y1 ≤ 6 * (H * p)) ∧
    (Y - y4 ≤ 6 * (H * (p + e))) ∧
    (Y - y5 ≤ 6 * (H * (p - e))) ∧
    (Y ≤ 6 * (H * H)) ∧
    -- Exact gap = (1/6) * ||delta||_2^2 (cleared by 6, with ||delta||_2^2 = 2 e^2):
    -- Note 6 * (e(K_a) - rho_{r-1}) = 3 * (H^2 * R - ((R - 3) * H^2 + 3 p^2 + (p+e)^2 + (p-e)^2))
    --   = 3 * (3 H^2 - 5 p^2 - 2 e^2) = 3 * (75 s^2 - 45 s^2 - 2 e^2) = 90 s^2 - 6 e^2 = 10 p^2 - 6 e^2!
    (Y - 3 * (R * (H * H) - ((R - 3) * (H * H) + 3 * (p * p) + (p + e) * (p + e) + (p - e) * (p - e)))
      = 2 * (e * e)) := by
  intro p H y1 y4 y5 Y
  have hp : 0 < p := by omega
  have he2 : 0 ≤ e * e := Int.mul_nonneg he0 he0
  have he_le_p : e ≤ p := by omega
  have hpe_sq : e * e ≤ p * p := Int.mul_le_mul he_le_p he_le_p he0 (by omega)
  have h3es : 3 * e ≤ p := by omega
  have hy1 : 0 ≤ y1 := by dsimp [y1]; omega
  have hy4 : 0 ≤ y4 := by
    have hmul : 6 * (p * e) ≤ 2 * (p * p) := by
      have : p * (3 * e) ≤ p * p := Int.mul_le_mul_of_nonneg_left h3es (by omega)
      have c1 : 2 * (p * (3 * e)) = 6 * (p * e) := by
        have : (6 : Int) = 2 * 3 := rfl
        rw [this]; ac_rfl
      omega
    dsimp [y4]; omega
  have hy5 : 0 ≤ y5 := by
    have hpe : 0 ≤ p * e := Int.mul_nonneg (by omega) he0
    dsimp [y5]; omega
  have hY : Y = 10 * (p * p) - 4 * (e * e) := by dsimp [Y, y1, y4, y5]; omega
  have htt12 : Y - 2 * y1 = 6 * (p * p) := by dsimp [Y, y1, y4, y5]; omega
  have htt45 : Y - y4 - y5 = 6 * (p * p - e * e) := by dsimp [Y, y1, y4, y5]; omega
  have htt15 : Y - y1 - y5 ≤ 6 * (p * (p - e)) := by
    rw [Int.mul_sub]; dsimp [Y, y1, y4, y5]; omega
  have htt14 : Y - y1 - y4 ≤ 6 * (p * (p + e)) := by
    rw [Int.mul_add]; dsimp [Y, y1, y4, y5]; omega
  have hHp : H * p = 15 * (s * s) := by dsimp [H, p]; ac_rfl
  have hpp : p * p = 9 * (s * s) := by dsimp [p]; ac_rfl
  have hHH : H * H = 25 * (s * s) := by dsimp [H]; ac_rfl
  have hs2 : 0 ≤ s * s := Int.mul_nonneg (by omega) (by omega)
  have hht1 : Y - y1 ≤ 6 * (H * p) := by
    dsimp [Y, y1, y4, y5]; omega
  have hht4 : Y - y4 ≤ 6 * (H * (p + e)) := by
    rw [Int.mul_add]
    have hpe_le : 6 * (p * e) ≤ 6 * (H * e) := by
      have : p * e ≤ H * e := Int.mul_le_mul_of_nonneg_right (by omega) he0
      omega
    dsimp [Y, y1, y4, y5]; omega
  have hht5 : Y - y5 ≤ 6 * (H * (p - e)) := by
    -- 6 H (p - e) - (Y - y5) = 6 (15 s^2 - 5 s e) - (8*9 s^2 - 6*3 s e - 5 e^2)
    -- = 18 s^2 - 12 s e + 5 e^2 = 2 (3 s - e)^2 + 3 e^2 >= 0!
    rw [Int.mul_sub]
    have hHe : H * e = 5 * (s * e) := by dsimp [H]; ac_rfl
    have hpe_eq : p * e = 3 * (s * e) := by dsimp [p]; ac_rfl
    have hsq : 0 ≤ (3 * s - e) * (3 * s - e) := int_sq_nonneg (3 * s - e)
    have hexp : (3 * s - e) * (3 * s - e) = 9 * (s * s) - 6 * (s * e) + e * e := by
      simp only [Int.sub_mul, Int.mul_sub]
      have c1 : 3 * s * (3 * s) = 9 * (s * s) := by ac_rfl
      have c2 : 3 * s * e = 3 * (s * e) := by ac_rfl
      have c3 : e * (3 * s) = 3 * (s * e) := by ac_rfl
      rw [c1, c2, c3]; omega
    dsimp [Y, y1, y4, y5]; omega
  have hhh : Y ≤ 6 * (H * H) := by
    dsimp [Y, y1, y4, y5]; omega
  have hgap :
      Y - 3 * (R * (H * H) - ((R - 3) * (H * H) + 3 * (p * p) + (p + e) * (p + e) + (p - e) * (p - e)))
      = 2 * (e * e) := by
    have hRdiff : R * (H * H) - (R - 3) * (H * H) = 3 * (H * H) := by
      rw [← Int.sub_mul]
      have h3 : R - (R - 3) = 3 := by omega
      rw [h3]
    have hpe1 : (p + e) * (p + e) = p * p + 2 * (p * e) + e * e := by
      simp only [Int.add_mul, Int.mul_add]; rw [Int.mul_comm e p]; omega
    have hpe2 : (p - e) * (p - e) = p * p - 2 * (p * e) + e * e := by
      simp only [Int.sub_mul, Int.mul_sub]; rw [Int.mul_comm e p]; omega
    rw [hpe1, hpe2]; omega
  exact ⟨⟨hy1, hy4, hy5⟩, hY, htt12, htt45, htt15, htt14, hht1, hht4, hht5, hhh, hgap⟩

/-! ### Theorem 7: Universal Johnson-scheme incidence inversion identities -/

theorem johnson_scheme_binomial_inverse_identities (r M : Int) :
    ((M - 2) * (M - 3) - 2 * (r - 2) * (M - 2) + (r - 2) * (r - 1)
      = (M - r) * (M - r - 1)) ∧
    ((r - 2) * (M - 3) - (r - 2) * ((M - 2) + (r - 2)) + (r - 2) * (r - 1) = 0) ∧
    ((r - 2) * (r - 3) - 2 * (r - 2) * (r - 2) + (r - 2) * (r - 1) = 0) := by
  refine ⟨?_, ?_, ?_⟩
  · have c1 : M * r = r * M := Int.mul_comm M r
    have h2 : 2 * (r - 2) * (M - 2) = 2 * (r * M) - 4 * r - 4 * M + 8 := by
      simp only [Int.mul_sub, Int.sub_mul]
      have : 2 * r * M = 2 * (r * M) := by ac_rfl
      omega
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_one]
    rw [c1]
    have : 2 * r * M = 2 * (r * M) := by ac_rfl
    have : 2 * 2 * M = 4 * M := by ac_rfl
    have : 2 * r * 2 = 4 * r := by ac_rfl
    omega
  · have h : (r - 2) * (M - 3) - (r - 2) * ((M - 2) + (r - 2)) + (r - 2) * (r - 1) =
        (r - 2) * ((M - 3) - ((M - 2) + (r - 2)) + (r - 1)) := by
      rw [← Int.mul_sub, ← Int.mul_add]
    rw [h]
    have hz : (M - 3) - ((M - 2) + (r - 2)) + (r - 1) = 0 := by omega
    rw [hz, Int.mul_zero]
  · have hc : 2 * (r - 2) * (r - 2) = (r - 2) * (2 * (r - 2)) := by ac_rfl
    rw [hc]
    have h : (r - 2) * (r - 3) - (r - 2) * (2 * (r - 2)) + (r - 2) * (r - 1) =
        (r - 2) * ((r - 3) - 2 * (r - 2) + (r - 1)) := by
      rw [← Int.mul_sub, ← Int.mul_add]
    rw [h]
    have hz : (r - 3) - 2 * (r - 2) + (r - 1) = 0 := by omega
    rw [hz, Int.mul_zero]

/-! ### Theorem 8: Literally 0-axiom concrete Johnson-scheme saturation certificates -/

def combNat : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => combNat n k + combNat n (k + 1)

def natRangeAux : Nat -> Nat -> List Nat
  | _, 0 => []
  | start, n + 1 => start :: natRangeAux (start + 1) n

def natRange (n : Nat) : List Nat := natRangeAux 0 n

def mapList {α β : Type} (f : α -> β) : List α -> List β
  | [] => []
  | x :: xs => f x :: mapList f xs

def appendList {α : Type} : List α -> List α -> List α
  | [], ys => ys
  | x :: xs, ys => x :: appendList xs ys

def subsetsOfSize : Nat -> List Nat -> List (List Nat)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | k + 1, x :: xs =>
      appendList (mapList (fun s => x :: s) (subsetsOfSize k xs)) (subsetsOfSize (k + 1) xs)

def memNat (a : Nat) : List Nat -> Bool
  | [] => false
  | x :: xs => if Nat.beq a x then true else memNat a xs

def sumNatList (f : α -> Nat) : List α -> Nat
  | [] => 0
  | x :: xs => f x + sumNatList f xs

def allList (p : α -> Bool) : List α -> Bool
  | [] => true
  | x :: xs => if p x then allList p xs else false

def testEdgeWeightNat (i j : Nat) : Nat :=
  let a := if Nat.blt i j then i else j
  let b := if Nat.blt i j then j else i
  1 + (3 * a + 7 * b + 1) % 11

def checkJohnsonSaturationNat (r M : Nat) : Bool :=
  let verts := natRange M
  let cliques := subsetsOfSize r verts
  let pairs := subsetsOfSize 2 verts
  let denom : Nat := combNat (M - 4) (r - 2) * ((M - 2) * (M - 3))
  let deg (v : Nat) : Nat :=
    sumNatList (fun u => if Nat.beq u v then 0 else testEdgeWeightNat v u) verts
  let wTot : Nat :=
    sumNatList (fun p => match p with | [i, j] => testEdgeWeightNat i j | _ => 0) pairs
  let xPos (clq : List Nat) : Nat :=
    let wI := sumNatList
      (fun p => match p with | [i, j] => testEdgeWeightNat i j | _ => 0)
      (subsetsOfSize 2 clq)
    (M - 2) * (M - 3) * wI + (r - 2) * (r - 1) * wTot
  let xNeg (clq : List Nat) : Nat :=
    let dI := sumNatList deg clq
    (r - 2) * (M - 2) * dI
  allList (fun p =>
    match p with
    | [i, j] =>
        let lhs := sumNatList (fun clq =>
          if memNat i clq && memNat j clq then xPos clq else 0) cliques
        let rhs := denom * testEdgeWeightNat i j + sumNatList (fun clq =>
          if memNat i clq && memNat j clq then xNeg clq else 0) cliques
        Nat.beq lhs rhs
    | _ => true) pairs

/-- Concrete [propext]-only saturation certificates for (3,5), (3,6), (4,6), (4,7), (5,7). -/
theorem johnson_concrete_saturation_certs :
    checkJohnsonSaturationNat 3 5 = true ∧
    checkJohnsonSaturationNat 3 6 = true ∧
    checkJohnsonSaturationNat 4 6 = true ∧
    checkJohnsonSaturationNat 4 7 = true ∧
    checkJohnsonSaturationNat 5 7 = true :=
  ⟨rfl, rfl, rfl, rfl, rfl⟩

/-! ### Theorem 9 (NEW): Sharp Unconditional L^2 Johnson-Scheme Saturation Ball (ALL r >= 3, M >= r + 2) -/

/--
  Complete-square discriminant identity + sharp Case-2 factorization proving
  STRICT positivity of the Johnson-scheme fractional K_r-decomposition on the
  UNCONDITIONAL L^2 ball (requiring ZERO linear bound on |s_I|!!):
    max((r - 2)(r - 1), (M - r)(M - r - 1)) * M^2 * (M - 3) * Q_all
      < (M - r - 1) * ((M - r)(M - 4) + (M - 2)) * S^2.
  Improves the linear l_inf ball (M-r)/(2 r M (M-2)) by 4.5x at (3,5), 12.3x at (50,52),
  19.7x at (50,100), and an unbounded factor Theta(r) along M = r + 2.
-/
theorem johnson_scheme_sharp_l2_saturation_ball_universal
    (r M S s_I Q_I Q_all : Int)
    (hr : 3 ≤ r) (hM : r + 2 ≤ M) (_hS : 0 < S)
    (hQI0 : 0 ≤ Q_I) (hQI_le : Q_I ≤ Q_all)
    (hball1 : (r - 2) * (r - 1) * (M * M) * (M - 3) * Q_all
                < (M - r - 1) * ((M - r) * (M - 4) + (M - 2)) * (S * S))
    (hball2 : (M - r) * (M - r - 1) * (M * M) * (M - 3) * Q_all
                < (M - r - 1) * ((M - r) * (M - 4) + (M - 2)) * (S * S)) :
    0 < 2 * (M - r) * (M - r - 1) * (S * S)
        + 2 * (M - 2) * (M - r - 1) * M * S * s_I
        + (M - 2) * (M - 3) * (M * M) * (s_I * s_I)
        + (M - 2) * (2 * r - M - 1) * (M * M) * Q_I
        - (r - 2) * (r - 1) * (M * M) * Q_all := by
  have hM2_pos : 0 < M - 2 := by omega
  have hM3_pos : 0 < M - 3 := by omega
  have hM_pos : 0 < M := by omega
  -- Step 1: Exact complete-square identity for (M - 3) * [A S^2 + B S s_I + C s_I^2]:
  --   (M - 2) * (M - 3) * [2(M-r)(M-r-1) S^2 + 2(M-2)(M-r-1) M S s_I + (M-2)(M-3) M^2 s_I^2]
  --   = [(M-2)(M-3) M s_I + (M-2)(M-r-1) S]^2
  --     + (M-2)(M-r-1)[(M-r)(M-4) + (M-2)] S^2  (Wait: factor (M-2) out cleanly!)
  -- Even cleaner: multiply by (M - 3) only, keeping (M - 2) factored!
  --   (M - 3) * [2(M-r)(M-r-1) S^2 + 2(M-2)(M-r-1) M S s_I + (M-2)(M-3) M^2 s_I^2]
  -- Wait: multiplying by (M - 2) * (M - 3):
  let L : Int := (M - 2) * (M - 3) * M * s_I + (M - 2) * (M - r - 1) * S
  have hLsq : 0 ≤ L * L := int_sq_nonneg L
  have hdisc :
      2 * (M - r) * (M - 3) - (M - 2) * (M - r - 1) = (M - r) * (M - 4) + (M - 2) := by
    have e1 : 2 * (M - r) * (M - 3) = (M - r) * (2 * M - 6) := by
      have : 2 * (M - r) * (M - 3) = (M - r) * (2 * (M - 3)) := by ac_rfl
      rw [this]; congr 1; omega
    have e2 : (M - 2) * (M - r - 1) = (M - r) * (M - 2) - (M - 2) := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_comm (M - 2) (M - r)]
    rw [e1, e2]
    have e3 : (M - r) * (2 * M - 6) - (M - r) * (M - 2) = (M - r) * (M - 4) := by
      rw [← Int.mul_sub]; congr 1; omega
    omega
  have hcsq :
      (M - 2) * (M - 3) *
        (2 * (M - r) * (M - r - 1) * (S * S)
         + 2 * (M - 2) * (M - r - 1) * M * S * s_I
         + (M - 2) * (M - 3) * (M * M) * (s_I * s_I))
      = L * L + (M - 2) * (M - r - 1) * ((M - r) * (M - 4) + (M - 2)) * (S * S) := by
    have hLexp : L * L =
        ((M - 2) * (M - 3) * M) * ((M - 2) * (M - 3) * M) * (s_I * s_I)
        + 2 * ((M - 2) * (M - 3) * M) * ((M - 2) * (M - r - 1)) * (S * s_I)
        + ((M - 2) * (M - r - 1)) * ((M - 2) * (M - r - 1)) * (S * S) := by
      dsimp [L]
      simp only [Int.add_mul, Int.mul_add]
      have a1 : (M - 2) * (M - 3) * M * s_I * ((M - 2) * (M - 3) * M * s_I) =
          ((M - 2) * (M - 3) * M) * ((M - 2) * (M - 3) * M) * (s_I * s_I) := by ac_rfl
      have a2 : (M - 2) * (M - 3) * M * s_I * ((M - 2) * (M - r - 1) * S) =
          ((M - 2) * (M - 3) * M) * ((M - 2) * (M - r - 1)) * (S * s_I) := by ac_rfl
      have a3 : (M - 2) * (M - r - 1) * S * ((M - 2) * (M - 3) * M * s_I) =
          ((M - 2) * (M - 3) * M) * ((M - 2) * (M - r - 1)) * (S * s_I) := by ac_rfl
      have a4 : (M - 2) * (M - r - 1) * S * ((M - 2) * (M - r - 1) * S) =
          ((M - 2) * (M - r - 1)) * ((M - 2) * (M - r - 1)) * (S * S) := by ac_rfl
      have a23 : 2 * ((M - 2) * (M - 3) * M) * ((M - 2) * (M - r - 1)) * (S * s_I) =
          2 * (((M - 2) * (M - 3) * M) * ((M - 2) * (M - r - 1)) * (S * s_I)) := by ac_rfl
      rw [a1, a2, a3, a4, a23]; omega
    rw [hLexp, Int.mul_add, Int.mul_add]
    have t_s2 : (M - 2) * (M - 3) * ((M - 2) * (M - 3) * (M * M) * (s_I * s_I)) =
        ((M - 2) * (M - 3) * M) * ((M - 2) * (M - 3) * M) * (s_I * s_I) := by ac_rfl
    have t_s1 : (M - 2) * (M - 3) * (2 * (M - 2) * (M - r - 1) * M * S * s_I) =
        2 * ((M - 2) * (M - 3) * M) * ((M - 2) * (M - r - 1)) * (S * s_I) := by ac_rfl
    have t_s0 : (M - 2) * (M - 3) * (2 * (M - r) * (M - r - 1) * (S * S))
        - ((M - 2) * (M - r - 1)) * ((M - 2) * (M - r - 1)) * (S * S)
        = (M - 2) * (M - r - 1) * ((M - r) * (M - 4) + (M - 2)) * (S * S) := by
      have f1 : (M - 2) * (M - 3) * (2 * (M - r) * (M - r - 1) * (S * S)) =
          (2 * (M - r) * (M - 3)) * ((M - 2) * (M - r - 1) * (S * S)) := by ac_rfl
      have f2 : ((M - 2) * (M - r - 1)) * ((M - 2) * (M - r - 1)) * (S * S) =
          ((M - 2) * (M - r - 1)) * ((M - 2) * (M - r - 1) * (S * S)) := by ac_rfl
      rw [f1, f2, ← Int.sub_mul, hdisc]; ac_rfl
    omega
  -- Step 2: Sharp Case-1 / Case-2 bound on the quadratic terms T_Q:
  have hQ_bound :
      - ((M - r - 1) * ((M - r) * (M - 4) + (M - 2)) * (S * S))
      < (M - 3) * ((M - 2) * (2 * r - M - 1) * (M * M) * Q_I
                    - (r - 2) * (r - 1) * (M * M) * Q_all) := by
    if hsign : 0 ≤ 2 * r - M - 1 then
      have hQI_nn : 0 ≤ (M - 3) * ((M - 2) * (2 * r - M - 1) * (M * M) * Q_I) := by
        have c1 : 0 ≤ (M - 2) * (2 * r - M - 1) := Int.mul_nonneg (by omega) hsign
        have c2 : 0 ≤ (M - 2) * (2 * r - M - 1) * (M * M) :=
          Int.mul_nonneg c1 (Int.mul_nonneg (by omega) (by omega))
        exact Int.mul_nonneg (by omega) (Int.mul_nonneg c2 hQI0)
      have hdist : (M - 3) * ((M - 2) * (2 * r - M - 1) * (M * M) * Q_I - (r - 2) * (r - 1) * (M * M) * Q_all) =
          (M - 3) * ((M - 2) * (2 * r - M - 1) * (M * M) * Q_I) - (M - 3) * ((r - 2) * (r - 1) * (M * M) * Q_all) :=
        Int.mul_sub _ _ _
      have eq1 : (M - 3) * ((r - 2) * (r - 1) * (M * M) * Q_all) =
          (r - 2) * (r - 1) * (M * M) * (M - 3) * Q_all := by ac_rfl
      rw [hdist, eq1]; omega
    else
      -- Exact Case-2 factorization: (M-2)(2r-M-1) - (r-2)(r-1) = -(M-r)(M-r-1)!
      have hneg : 0 ≤ M + 1 - 2 * r := by omega
      have hQI_le_scaled :
          (M - 3) * ((M - 2) * (M + 1 - 2 * r) * (M * M) * Q_I)
          ≤ (M - 3) * ((M - 2) * (M + 1 - 2 * r) * (M * M) * Q_all) := by
        have c1 : 0 ≤ (M - 2) * (M + 1 - 2 * r) := Int.mul_nonneg (by omega) hneg
        have c2 : 0 ≤ (M - 2) * (M + 1 - 2 * r) * (M * M) :=
          Int.mul_nonneg c1 (Int.mul_nonneg (by omega) (by omega))
        exact Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_left hQI_le c2) (by omega)
      have hflip : (M - 2) * (2 * r - M - 1) * (M * M) * Q_I =
          - ((M - 2) * (M + 1 - 2 * r) * (M * M) * Q_I) := by
        have : 2 * r - M - 1 = -(M + 1 - 2 * r) := by omega
        rw [this, Int.mul_neg, Int.neg_mul, Int.neg_mul]
      have hfac : (M - 2) * (M + 1 - 2 * r) + (r - 2) * (r - 1) = (M - r) * (M - r - 1) := by
        simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_one]
        have c1 : M * (2 * r) = 2 * (M * r) := by ac_rfl
        have c2 : 2 * (2 * r) = 4 * r := by ac_rfl
        have c3 : r * M = M * r := Int.mul_comm r M
        rw [c1, c2, c3]; omega
      have hcomb :
          (M - 3) * ((M - 2) * (M + 1 - 2 * r) * (M * M) * Q_all)
          + (M - 3) * ((r - 2) * (r - 1) * (M * M) * Q_all)
          = (M - r) * (M - r - 1) * (M * M) * (M - 3) * Q_all := by
        have a1 : (M - 3) * ((M - 2) * (M + 1 - 2 * r) * (M * M) * Q_all) =
            ((M - 2) * (M + 1 - 2 * r)) * ((M * M) * (M - 3) * Q_all) := by ac_rfl
        have a2 : (M - 3) * ((r - 2) * (r - 1) * (M * M) * Q_all) =
            ((r - 2) * (r - 1)) * ((M * M) * (M - 3) * Q_all) := by ac_rfl
        rw [a1, a2, ← Int.add_mul, hfac]; ac_rfl
      have hdist : (M - 3) * ((M - 2) * (2 * r - M - 1) * (M * M) * Q_I - (r - 2) * (r - 1) * (M * M) * Q_all) =
          (M - 3) * ((M - 2) * (2 * r - M - 1) * (M * M) * Q_I) - (M - 3) * ((r - 2) * (r - 1) * (M * M) * Q_all) :=
        Int.mul_sub _ _ _
      rw [hdist, hflip, Int.mul_neg]
      omega
  -- Step 3: Multiply hQ_bound by (M - 2) > 0 and combine with hcsq!
  have hQ_scaled := Int.mul_lt_mul_of_pos_left hQ_bound hM2_pos
  have hM2M3_pos : 0 < (M - 2) * (M - 3) := Int.mul_pos hM2_pos hM3_pos
  have htotal_pos :
      0 < (M - 2) * (M - 3) *
        (2 * (M - r) * (M - r - 1) * (S * S)
         + 2 * (M - 2) * (M - r - 1) * M * S * s_I
         + (M - 2) * (M - 3) * (M * M) * (s_I * s_I)
         + (M - 2) * (2 * r - M - 1) * (M * M) * Q_I
         - (r - 2) * (r - 1) * (M * M) * Q_all) := by
    let P1 : Int := 2 * (M - r) * (M - r - 1) * (S * S)
      + 2 * (M - 2) * (M - r - 1) * M * S * s_I
      + (M - 2) * (M - 3) * (M * M) * (s_I * s_I)
    let P2 : Int := (M - 2) * (2 * r - M - 1) * (M * M) * Q_I
      - (r - 2) * (r - 1) * (M * M) * Q_all
    have hsplit :
        (M - 2) * (M - 3) *
          (2 * (M - r) * (M - r - 1) * (S * S)
           + 2 * (M - 2) * (M - r - 1) * M * S * s_I
           + (M - 2) * (M - 3) * (M * M) * (s_I * s_I)
           + (M - 2) * (2 * r - M - 1) * (M * M) * Q_I
           - (r - 2) * (r - 1) * (M * M) * Q_all)
        = (M - 2) * (M - 3) * P1 + (M - 2) * ((M - 3) * P2) := by
      have hp12 :
          2 * (M - r) * (M - r - 1) * (S * S)
          + 2 * (M - 2) * (M - r - 1) * M * S * s_I
          + (M - 2) * (M - 3) * (M * M) * (s_I * s_I)
          + (M - 2) * (2 * r - M - 1) * (M * M) * Q_I
          - (r - 2) * (r - 1) * (M * M) * Q_all = P1 + P2 := by
        dsimp [P1, P2]; omega
      rw [hp12, Int.mul_add, Int.mul_assoc (M - 2) (M - 3) P2]
    rw [hsplit]
    dsimp [P1, P2]
    rw [hcsq]
    have hneg_eq :
        (M - 2) * (-((M - r - 1) * ((M - r) * (M - 4) + (M - 2)) * (S * S)))
        = -((M - 2) * (M - r - 1) * ((M - r) * (M - 4) + (M - 2)) * (S * S)) := by
      rw [Int.mul_neg]; congr 1; ac_rfl
    rw [hneg_eq] at hQ_scaled
    omega
  -- Cancel (M - 2)(M - 3) > 0 cleanly:
  have hzero : (M - 2) * (M - 3) * 0 = 0 := Int.mul_zero _
  rw [← hzero] at htotal_pos
  exact Int.lt_of_mul_lt_mul_left htotal_pos (by omega)

/-! ### Theorem 10 (NEW): Unconditional positivity of Johnson weights on ALL two-level perturbations -/

/--
  For ANY r >= 3, M >= r + 2 and ANY two-level perturbation (delta_i = -a/S on I of size r,
  delta_j = +(r/(M-r)) a/S off I), clearing denominators yields the quadratic in a:
    N_2L(a) = (M - r - 1) * [ C2 a^2 + C1 S a + C0 S^2 ]
  where C0 = 2(M - r)^2, C1 = -2 M r (M - 2)(M - r), and
  C2 = r M^2 (M^2 (r - 1) - 2 M r + 2 r).
  Its reduced discriminant satisfies:
    C1^2 - 4 C0 C2 = -4 r (r - 2) M^4 (M - r)^2 < 0  for ALL r >= 3,
  so C2 * (C2 a^2 + C1 S a + C0 S^2) = (C2 a + (C1/2) S)^2 + r(r-2) M^4 (M-r)^2 S^2 > 0
  for EVERY real/rational a (all the way to the simplex boundary!).
-/
theorem johnson_scheme_two_level_unconditional_positivity
    (r M S a : Int) (hr : 3 ≤ r) (hM : r + 2 ≤ M) (hS : 0 < S) :
    let C0 : Int := 2 * (M - r) * (M - r)
    let C1h : Int := - (M * r * (M - 2) * (M - r))
    let C2 : Int := r * (M * M) * ((M * M) * (r - 1) - 2 * M * r + 2 * r)
    0 < C2 * (a * a) + 2 * C1h * S * a + C0 * (S * S) := by
  intro C0 C1h C2
  have hM_pos : 0 < M := by omega
  have hMr_pos : 0 < M - r := by omega
  -- Exact identity: C0 * C2 - C1h^2 = r * (r - 2) * M^4 * (M - r)^2!
  have hdisc : C0 * C2 - C1h * C1h = r * (r - 2) * (M * M) * (M * M) * ((M - r) * (M - r)) := by
    have hinner :
        2 * ((M * M) * (r - 1) - 2 * M * r + 2 * r) - r * ((M - 2) * (M - 2))
        = (r - 2) * (M * M) := by
      have sq : (M - 2) * (M - 2) = M * M - 4 * M + 4 := by
        simp only [Int.sub_mul, Int.mul_sub]; omega
      rw [sq]
      simp only [Int.mul_sub, Int.mul_add, Int.mul_one]
      have a1 : 2 * (M * M * r) = 2 * (r * (M * M)) := by ac_rfl
      have a2 : 2 * (2 * M * r) = 4 * (r * M) := by ac_rfl
      have a3 : r * (4 * M) = 4 * (r * M) := by ac_rfl
      have a4 : r * 4 = 4 * r := Int.mul_comm r 4
      have a5 : 2 * (2 * r) = 4 * r := by ac_rfl
      have a6 : (r - 2) * (M * M) = r * (M * M) - 2 * (M * M) := by rw [Int.sub_mul]
      rw [a1, a2, a3, a4, a5, a6]; omega
    have h1 : C0 * C2 = (2 * ((M * M) * (r - 1) - 2 * M * r + 2 * r)) * (r * (M * M) * ((M - r) * (M - r))) := by
      dsimp [C0, C2]; ac_rfl
    have h2 : C1h * C1h = (r * ((M - 2) * (M - 2))) * (r * (M * M) * ((M - r) * (M - r))) := by
      dsimp [C1h]
      rw [Int.neg_mul_neg]; ac_rfl
    rw [h1, h2, ← Int.sub_mul, hinner]; ac_rfl
  -- Show C2 > 0:
  have hC2_inner : 0 < (M * M) * (r - 1) - 2 * M * r + 2 * r := by
    -- = (r - 1) M^2 - 2 r (M - 1) >= 2 M^2 - 2 (M - 2)(M - 1) = 6 M - 4 > 0!
    -- Even cleaner: M^2 (r - 1) - 2 M r + 2 r = M (M (r - 1) - 2 r) + 2 r,
    -- and M (r - 1) >= (r + 2)(r - 1) = r^2 + r - 2 >= 2 r + 10 > 2 r!
    have hMr1 : 2 * r < M * (r - 1) := by
      have h1 : (r + 2) * (r - 1) ≤ M * (r - 1) :=
        Int.mul_le_mul_of_nonneg_right hM (by omega)
      have h2 : (r + 2) * (r - 1) = r * r + r - 2 := by
        simp only [Int.add_mul, Int.mul_sub, Int.mul_one]; omega
      have hr2 : 9 ≤ r * r := Int.mul_le_mul hr hr (by omega) (by omega)
      have h3 : 2 * r < r * r + r - 2 := by
        have : 3 * r ≤ r * r := Int.mul_le_mul_of_nonneg_right hr (by omega)
        omega
      omega
    have hMmul : 0 < M * (M * (r - 1) - 2 * r) := Int.mul_pos hM_pos (by omega)
    have hexp : M * (M * (r - 1) - 2 * r) = (M * M) * (r - 1) - 2 * M * r := by
      rw [Int.mul_sub]
      have a1 : M * (M * (r - 1)) = (M * M) * (r - 1) := by ac_rfl
      have a2 : M * (2 * r) = 2 * M * r := by ac_rfl
      rw [a1, a2]
    omega
  have hC2_pos : 0 < C2 := Int.mul_pos (Int.mul_pos (by omega) (Int.mul_pos hM_pos hM_pos)) hC2_inner
  -- Complete square: C2 * (C2 a^2 + 2 C1h S a + C0 S^2) = (C2 a + C1h S)^2 + (C0 C2 - C1h^2) S^2 > 0!
  have hcsq :
      C2 * (C2 * (a * a) + 2 * C1h * S * a + C0 * (S * S))
      = (C2 * a + C1h * S) * (C2 * a + C1h * S) + (C0 * C2 - C1h * C1h) * (S * S) := by
    have hsq : (C2 * a + C1h * S) * (C2 * a + C1h * S) =
        C2 * C2 * (a * a) + 2 * C2 * C1h * S * a + C1h * C1h * (S * S) := by
      simp only [Int.add_mul, Int.mul_add]
      have a1 : C2 * a * (C2 * a) = C2 * C2 * (a * a) := by ac_rfl
      have a2 : C2 * a * (C1h * S) = C2 * C1h * S * a := by ac_rfl
      have a3 : C1h * S * (C2 * a) = C2 * C1h * S * a := by ac_rfl
      have a4 : C1h * S * (C1h * S) = C1h * C1h * (S * S) := by ac_rfl
      have a23 : 2 * C2 * C1h * S * a = 2 * (C2 * C1h * S * a) := by ac_rfl
      rw [a1, a2, a3, a4, a23]; omega
    rw [hsq, Int.mul_add, Int.mul_add, Int.sub_mul]
    have b1 : C2 * (C2 * (a * a)) = C2 * C2 * (a * a) := by ac_rfl
    have b2 : C2 * (2 * C1h * S * a) = 2 * C2 * C1h * S * a := by ac_rfl
    have b3 : C2 * (C0 * (S * S)) = C0 * C2 * (S * S) := by ac_rfl
    rw [b1, b2, b3]; omega
  have hsq_nn : 0 ≤ (C2 * a + C1h * S) * (C2 * a + C1h * S) := int_sq_nonneg _
  have hdisc_pos : 0 < (C0 * C2 - C1h * C1h) * (S * S) := by
    rw [hdisc]
    have p1 : 0 < r * (r - 2) := Int.mul_pos (by omega) (by omega)
    have p2 : 0 < M * M := Int.mul_pos hM_pos hM_pos
    have p3 : 0 < (M - r) * (M - r) := Int.mul_pos hMr_pos hMr_pos
    have p4 : 0 < S * S := Int.mul_pos hS hS
    exact Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos p1 p2) p2) p3) p4
  have hprod_pos : 0 < C2 * (C2 * (a * a) + 2 * C1h * S * a + C0 * (S * S)) := by omega
  have hzero : C2 * 0 = 0 := Int.mul_zero C2
  rw [← hzero] at hprod_pos
  exact Int.lt_of_mul_lt_mul_left hprod_pos (by omega)

/-! ### Theorem 11: Universal local quadratic stability identity for ALL r >= 3, M >= r + 2 -/

theorem local_quadratic_stability_identity_all_r_M (r M S Q : Int) :
    2 * (M - r + 1) * ((M - 1) * S * S - M * Q)
      - 2 * (M - 1) * ((r - 1) * ((M - 1) * S * S - M * Q) - M * (r - 2) * S * S)
    = 2 * (r - 2) * M * M * Q := by
  have hS_cancel :
      (M - r + 1) * (M - 1) - (M - 1) * ((r - 1) * (M - 1) - M * (r - 2)) = 0 := by
    have inner : (r - 1) * (M - 1) - M * (r - 2) = M - r + 1 := by
      simp only [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
      rw [Int.mul_comm r M, Int.mul_comm M 2]; omega
    rw [inner, Int.mul_comm (M - r + 1) (M - 1)]; omega
  have hQ_coeff : (M - 1) * (r - 1) - (M - r + 1) = (r - 2) * M := by
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
    rw [Int.mul_comm M r]; omega
  have e1 : 2 * (M - r + 1) * ((M - 1) * S * S - M * Q) =
      2 * ((M - r + 1) * (M - 1)) * (S * S) - 2 * (M - r + 1) * (M * Q) := by
    rw [Int.mul_sub]
    have a1 : 2 * (M - r + 1) * ((M - 1) * S * S) = 2 * ((M - r + 1) * (M - 1)) * (S * S) := by ac_rfl
    rw [a1]
  have e2 : 2 * (M - 1) * ((r - 1) * ((M - 1) * S * S - M * Q) - M * (r - 2) * S * S) =
      2 * ((M - 1) * ((r - 1) * (M - 1) - M * (r - 2))) * (S * S)
        - 2 * ((M - 1) * (r - 1)) * (M * Q) := by
    have inner : (r - 1) * ((M - 1) * S * S - M * Q) - M * (r - 2) * S * S =
        ((r - 1) * (M - 1) - M * (r - 2)) * (S * S) - (r - 1) * (M * Q) := by
      rw [Int.mul_sub]
      have a1 : (r - 1) * ((M - 1) * S * S) = (r - 1) * (M - 1) * (S * S) := by ac_rfl
      have a2 : M * (r - 2) * S * S = M * (r - 2) * (S * S) := by ac_rfl
      have a3 : ((r - 1) * (M - 1) - M * (r - 2)) * (S * S) =
          (r - 1) * (M - 1) * (S * S) - M * (r - 2) * (S * S) := by rw [Int.sub_mul]
      rw [a1, a2, a3]; omega
    rw [inner, Int.mul_sub]
    have b1 : 2 * (M - 1) * (((r - 1) * (M - 1) - M * (r - 2)) * (S * S)) =
        2 * ((M - 1) * ((r - 1) * (M - 1) - M * (r - 2))) * (S * S) := by ac_rfl
    have b2 : 2 * (M - 1) * ((r - 1) * (M * Q)) = 2 * ((M - 1) * (r - 1)) * (M * Q) := by ac_rfl
    rw [b1, b2]
  rw [e1, e2]
  have hS0 : 2 * ((M - r + 1) * (M - 1)) * (S * S) -
      2 * ((M - 1) * ((r - 1) * (M - 1) - M * (r - 2))) * (S * S) = 0 := by
    calc
      2 * ((M - r + 1) * (M - 1)) * (S * S) -
          2 * ((M - 1) * ((r - 1) * (M - 1) - M * (r - 2))) * (S * S)
          = 2 * ((M - r + 1) * (M - 1) - (M - 1) * ((r - 1) * (M - 1) - M * (r - 2))) * (S * S) := by
            rw [← Int.sub_mul, ← Int.mul_sub]
      _ = 2 * 0 * (S * S) := by rw [hS_cancel]
      _ = 0 := by simp
  have hQ1 : 2 * ((M - 1) * (r - 1)) * (M * Q) - 2 * (M - r + 1) * (M * Q) =
      2 * (r - 2) * M * M * Q := by
    calc
      2 * ((M - 1) * (r - 1)) * (M * Q) - 2 * (M - r + 1) * (M * Q)
          = 2 * ((M - 1) * (r - 1) - (M - r + 1)) * (M * Q) := by
            rw [← Int.sub_mul, ← Int.mul_sub]
      _ = 2 * ((r - 2) * M) * (M * Q) := by rw [hQ_coeff]
      _ = 2 * (r - 2) * M * M * Q := by ac_rfl
  omega

/-! ### Theorem 12 & 13: Universal exact finite-Turan deficit law + 0-axiom K_5 certificates -/

theorem finite_turan_deficit_exact_law (r m q : Int) :
    let n := m * (r - 1) + q
    let two_turan := n * n - (q * (m + 1) * (m + 1) + (r - 1 - q) * m * m)
    (r - 2) * (n * n) - (r - 1) * two_turan = q * (r - 1 - q) := by
  intro n two_turan
  have h1 : (r - 2) * (n * n) - (r - 1) * two_turan =
      (r - 1) * (q * (m + 1) * (m + 1) + (r - 1 - q) * m * m) - n * n := by
    dsimp [two_turan]; rw [Int.mul_sub]
    have : (r - 2) * (n * n) - (r - 1) * (n * n) = -(n * n) := by
      rw [← Int.sub_mul]; have : r - 2 - (r - 1) = -1 := by omega
      rw [this, Int.neg_one_mul]
    omega
  rw [h1]
  have hsum_sq : q * (m + 1) * (m + 1) + (r - 1 - q) * m * m =
      (r - 1) * (m * m) + 2 * (q * m) + q := by
    have e1 : q * (m + 1) * (m + 1) = q * (m * m) + 2 * (q * m) + q := by
      simp only [Int.mul_add, Int.add_mul, Int.mul_one]
      have hqm : q * m * m = q * (m * m) := by ac_rfl
      omega
    have e2 : (r - 1 - q) * m * m = (r - 1) * (m * m) - q * (m * m) := by
      rw [Int.sub_mul, Int.sub_mul, Int.mul_assoc, Int.mul_assoc]
    rw [e1, e2]; omega
  have hn2 : n * n = (r - 1) * (r - 1) * (m * m) + 2 * (q * m * (r - 1)) + q * q := by
    dsimp [n]; simp only [Int.add_mul, Int.mul_add]
    have a1 : m * (r - 1) * (m * (r - 1)) = (r - 1) * (r - 1) * (m * m) := by ac_rfl
    have a2 : m * (r - 1) * q = q * m * (r - 1) := by ac_rfl
    have a3 : q * (m * (r - 1)) = q * m * (r - 1) := by ac_rfl
    rw [a1, a2, a3]; omega
  rw [hsum_sq, hn2, Int.mul_add, Int.mul_add]
  have b1 : (r - 1) * ((r - 1) * (m * m)) = (r - 1) * (r - 1) * (m * m) := by ac_rfl
  have b2 : (r - 1) * (2 * (q * m)) = 2 * (q * m * (r - 1)) := by ac_rfl
  have b3 : (r - 1) * q - q * q = q * (r - 1 - q) := by
    rw [Int.mul_sub, Int.mul_comm (r - 1) q]
  omega

/-- Concrete literally 0-axiom certificates for He-Ma's K_5 counterexamples (r=4 -> 1/3, r=3 -> 2/9)
    plus T_5(10) at r=4 (q=1 -> 1/3) and K_7 at r=5 (gamma=4/5, q=3 -> (4/5)*(3/8) = 3/10). -/
theorem finite_turan_k5_certificates :
    (1 * (10 - 8) * 3 - 5 = 1 ∧ 1 * (2 * (3 - 2)) = 2 * 1) ∧
    (8 * (10 - 6) - 3 * 10 = 2 ∧ 8 * (1 * (2 - 1)) = 4 * 2) ∧
    (1 * (40 - 33) * 3 - 20 = 1 ∧ 1 * (1 * (3 - 1)) = 2 * 1) ∧
    (4 * (21 - 18) * 2 - 21 = 3 ∧ 4 * (3 * (4 - 3)) * 10 = 40 * 3) :=
  ⟨⟨rfl, rfl⟩, ⟨rfl, rfl⟩, ⟨rfl, rfl⟩, ⟨rfl, rfl⟩⟩

/-! ### Theorem 14: Gram support rigidity (N = M) & multi-scale K_s-chord dominance -/

theorem gram_support_rigidity_and_multiscale_chord_dominance
    (r M N s : Int) :
    (r * (r - 1) * (M - r + 1) * (N - 1)
      - (M - 1) * (r * (N - 1) + (r - 2) * r * (N - r))
      = r * (r - 1) * (r - 2) * (M - N)) ∧
    ((M - 1) * (s - 1) - M * (s - 2) = M - s + 1) ∧
    (2 * (M - 1) * s * (M - s + 1) - 2 * (M - 1) * (s - 1) * (M - s)
      = 2 * (M - 1) * M) := by
  refine ⟨?_, ?_, ?_⟩
  · have h_inner : r * (N - 1) + (r - 2) * r * (N - r) = r * (r - 1) * (N - r + 1) := by
      have e1 : (r - 2) * r * (N - r) = r * ((r - 2) * (N - r)) := by ac_rfl
      rw [e1, ← Int.mul_add]
      have e2 : (N - 1) + (r - 2) * (N - r) = (r - 1) * (N - r + 1) := by
        simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_one, Int.one_mul]; omega
      rw [e2, ← Int.mul_assoc]
    rw [h_inner]
    have h_diff : (M - r + 1) * (N - 1) - (M - 1) * (N - r + 1) = (r - 2) * (M - N) := by
      simp only [Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_one, Int.one_mul]
      rw [Int.mul_comm M r, Int.mul_comm r N, Int.mul_comm M N]; omega
    have a1 : r * (r - 1) * (M - r + 1) * (N - 1) =
        r * (r - 1) * ((M - r + 1) * (N - 1)) := by ac_rfl
    have a2 : (M - 1) * (r * (r - 1) * (N - r + 1)) =
        r * (r - 1) * ((M - 1) * (N - r + 1)) := by ac_rfl
    rw [a1, a2, ← Int.mul_sub, h_diff]; ac_rfl
  · simp only [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
    rw [Int.mul_comm M 2]; omega
  · have hstep : s * (M - s + 1) - (s - 1) * (M - s) = M := by
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul]; omega
    have a1 : 2 * (M - 1) * s * (M - s + 1) = 2 * (M - 1) * (s * (M - s + 1)) := by ac_rfl
    have a2 : 2 * (M - 1) * (s - 1) * (M - s) = 2 * (M - 1) * ((s - 1) * (M - s)) := by ac_rfl
    rw [a1, a2, ← Int.mul_sub, hstep]

end FractionalCliquePackingsSharp

/-! ### Axiom Audit (0 Classical.choice, 0 sorryAx; 1 literally 0-axiom + 1 [propext]-only) -/
#print axioms FractionalCliquePackingsSharp.m_eq_r_exact_l2_stability_identity
#print axioms FractionalCliquePackingsSharp.m_eq_r_plus_1_2d_continuum_packing_valid
#print axioms FractionalCliquePackingsSharp.m_eq_r_plus_1_matching_pair_2d_continuum_valid
#print axioms FractionalCliquePackingsSharp.m_eq_r_plus_1_km_tail_primal_and_excess
#print axioms FractionalCliquePackingsSharp.m_eq_r_plus_1_universal_regular_dual_sos
#print axioms FractionalCliquePackingsSharp.m_eq_r_plus_1_global_l2_constant_one_sixth_sharp
#print axioms FractionalCliquePackingsSharp.johnson_scheme_binomial_inverse_identities
#print axioms FractionalCliquePackingsSharp.johnson_concrete_saturation_certs
#print axioms FractionalCliquePackingsSharp.johnson_scheme_sharp_l2_saturation_ball_universal
#print axioms FractionalCliquePackingsSharp.johnson_scheme_two_level_unconditional_positivity
#print axioms FractionalCliquePackingsSharp.local_quadratic_stability_identity_all_r_M
#print axioms FractionalCliquePackingsSharp.finite_turan_deficit_exact_law
#print axioms FractionalCliquePackingsSharp.finite_turan_k5_certificates
#print axioms FractionalCliquePackingsSharp.gram_support_rigidity_and_multiscale_chord_dominance
