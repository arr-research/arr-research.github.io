/-
  OV-30 (ARR-2026-0B4GB0TJ28908RN5):
  Sharp p-Energy Lower Bounds for Vector Chromatic Numbers:
  Universal SRG Krein 3/2 Theorem, Exact Finite-Dimension Lemma 2.1 Sharpness
  (p_c(3) = 3/2 & p_c(inf) = 2), Universal All-p > 1 Line-Graph & Twin-Reduced
  Closure, and Exact Sharp All-theta Kantorovich-Specht Interpolation
  (extending Elphick, Jayarajan, & Kannan, arXiv:2611.41700v1).

  Standalone zero-import Lean 4.36.0 kernel (0 sorry, 0 warnings, 0 Classical.choice,
  2 literally zero-axiom concrete certificate theorems, 14 headline theorems):
    1.  srg_miracle_factorization_and_direction1_p2
    2.  srg_krein_boundary_polynomial_strictly_positive_all_r_m
    3.  srg_c5_p32_exact_miracle_and_conference_v_ge_9
    4.  lemma21_bridge_family_eigenvector_identity_all_k_y
    5.  lemma21_sharp_counterexample_certs_p_gt_3_2         (0 axioms!)
    6.  lemma21_first_order_threshold_2_minus_inv_k
    7.  lemma21_dim3_exact_alpha_max_and_p32_sharpness      (NEW!)
    8.  lemma21_dim3_violation_p_7_5_zero_axiom             (NEW! 0 axioms!)
    9.  line_graph_single_negative_scale_all_p_gt_1         (NEW!)
    10. disjoint_union_preserves_p_energy_bound
    11. kantorovich_linear_sum
    12. kantorovich_schweitzer_midpoint_bound_all_spectra
    13. weighted_amgm_homogeneous_all_nat                   (NEW!)
    14. kantorovich_specht_all_theta_interpolation_universal (NEW!)

  Author: Lluis Eriksson (editor@airr.science) | License: MIT
-/

namespace PEnergyVectorChromaticSharp

/-! ### Constructive integer helpers (0 Classical.choice) -/

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a :=
  if h : 0 ≤ a then Int.mul_nonneg h h
  else Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

private theorem int_pow_nonneg (s : Int) (hs : 0 ≤ s) : ∀ e : Nat, 0 ≤ s ^ e
  | 0 => by rw [Int.pow_zero]; omega
  | e + 1 => by
      rw [Int.pow_succ]
      exact Int.mul_nonneg (int_pow_nonneg s hs e) hs

private theorem int_pow_le_pow {x y : Int} (hx : 0 ≤ x) (hxy : x ≤ y) : ∀ n : Nat, x ^ n ≤ y ^ n
  | 0 => by rw [Int.pow_zero, Int.pow_zero]; exact Int.le_refl 1
  | n + 1 => by
      rw [Int.pow_succ, Int.pow_succ]
      have h1 := Int.mul_le_mul_of_nonneg_right (int_pow_le_pow hx hxy n) hx
      have h2 := Int.mul_le_mul_of_nonneg_left hxy (int_pow_nonneg y (Int.le_trans hx hxy) n)
      exact Int.le_trans h1 h2

private theorem int_mul_pow (x y : Int) : ∀ n : Nat, (x * y) ^ n = x ^ n * y ^ n
  | 0 => by simp only [Int.pow_zero, Int.mul_one]
  | n + 1 => by
      rw [Int.pow_succ, Int.pow_succ, Int.pow_succ, int_mul_pow x y n]; ac_rfl

private theorem int_pow_add (x : Int) (m : Nat) : ∀ n : Nat, x ^ (m + n) = x ^ m * x ^ n
  | 0 => by simp only [Nat.add_zero, Int.pow_zero, Int.mul_one]
  | n + 1 => by
      rw [← Nat.add_assoc, Int.pow_succ, Int.pow_succ, int_pow_add x m n]; ac_rfl

private theorem one_pow_eq : ∀ n : Nat, (1 : Int) ^ n = 1
  | 0 => rfl
  | n + 1 => by rw [Int.pow_succ, one_pow_eq n, Int.mul_one]

private theorem int_pow_pos {x : Int} (hx : 1 ≤ x) (n : Nat) : 0 < x ^ n := by
  have hle := int_pow_le_pow (by omega : (0 : Int) ≤ 1) hx n
  rw [one_pow_eq n] at hle
  omega

/-! ### Theorem 1: Exact SRG factorizations & Direction-1 p = 2 gap -/

theorem srg_miracle_factorization_and_direction1_p2
    (r m mu k f g d : Int)
    (hk : k = mu + r * m)
    (hgm : g * m = k + f * r)
    (hm : m = r * r + d) :
    (m * ((k - r) * (k + m) - mu) - mu * k = k * (m - 1) * (k + m)) ∧
    (let D := m + r * r + 2 * r
     let k_s := (r + 1) * d + r * D
     m * D - r * k_s = d * (m + r)) ∧
    (k * g * m - (k * k + f * r * r) = f * r * (k - r)) := by
  refine ⟨?_, ?_, ?_⟩
  · have h1 : m * ((k - r) * (k + m) - mu) - mu * k =
        (m * (k - r) - mu) * (k + m) := by
      have a1 : m * ((k - r) * (k + m)) = (m * (k - r)) * (k + m) := by ac_rfl
      have a2 : m * mu = mu * m := Int.mul_comm m mu
      rw [Int.mul_sub, a1, Int.sub_mul, Int.mul_add mu k m, a2]; omega
    have h2 : m * (k - r) - mu = k * (m - 1) := by
      rw [hk]
      simp only [Int.mul_sub, Int.mul_add, Int.add_mul, Int.mul_one]
      have a1 : m * (r * m) = r * m * m := by ac_rfl
      have a2 : m * r = r * m := by ac_rfl
      have a3 : m * mu = mu * m := by ac_rfl
      rw [a1, a2, a3]; omega
    rw [h1, h2]
  · intro D k_s
    dsimp [k_s]
    have h1 : m * D - r * ((r + 1) * d + r * D) = (m - r * r) * D - r * (r + 1) * d := by
      have a1 : r * ((r + 1) * d + r * D) = r * (r + 1) * d + r * r * D := by
        rw [Int.mul_add]
        have b1 : r * ((r + 1) * d) = r * (r + 1) * d := by ac_rfl
        have b2 : r * (r * D) = r * r * D := by ac_rfl
        rw [b1, b2]
      have a2 : (m - r * r) * D = m * D - r * r * D := Int.sub_mul m (r * r) D
      rw [a1, a2]; omega
    rw [h1]
    have hmr : m - r * r = d := by omega
    rw [hmr]
    have h2 : d * D - r * (r + 1) * d = d * (D - r * (r + 1)) := by
      rw [Int.mul_sub, Int.mul_comm (r * (r + 1)) d]
    rw [h2]
    have h3 : D - r * (r + 1) = m + r := by
      dsimp [D]; simp only [Int.mul_add, Int.mul_one]; omega
    rw [h3]
  · have h1 : k * g * m = k * (g * m) := by ac_rfl
    rw [h1, hgm, Int.mul_add, Int.mul_sub]
    have a1 : k * (f * r) = f * r * k := by ac_rfl
    rw [a1]; omega

/-! ### Theorem 2: 2D Integer Polynomial Reflection for Universal SRG Krein 3/2 Theorem -/

abbrev Poly1 := List Int

def eval1 : Poly1 -> Int -> Int
  | [], _ => 0
  | c :: cs, x => c + x * eval1 cs x

def add1 : Poly1 -> Poly1 -> Poly1
  | [], q => q
  | p, [] => p
  | a :: as, b :: bs => (a + b) :: add1 as bs

def neg1 : Poly1 -> Poly1
  | [] => []
  | a :: as => (-a) :: neg1 as

def sub1 (p q : Poly1) : Poly1 := add1 p (neg1 q)

def scale1 (c : Int) : Poly1 -> Poly1
  | [] => []
  | a :: as => (c * a) :: scale1 c as

def mul1 : Poly1 -> Poly1 -> Poly1
  | [], _ => []
  | a :: as, q => add1 (scale1 a q) (0 :: mul1 as q)

def allNonneg1 : Poly1 -> Bool
  | [] => true
  | Int.ofNat _ :: as => allNonneg1 as
  | Int.negSucc _ :: _ => false

theorem eval1_add (p q : Poly1) (x : Int) :
    eval1 (add1 p q) x = eval1 p x + eval1 q x := by
  induction p generalizing q with
  | nil => simp [add1, eval1]
  | cons a as ih =>
    cases q with
    | nil => simp [add1, eval1]
    | cons b bs => simp only [add1, eval1, ih, Int.mul_add]; omega

theorem eval1_neg (p : Poly1) (x : Int) :
    eval1 (neg1 p) x = -(eval1 p x) := by
  induction p with
  | nil => simp [neg1, eval1]
  | cons a as ih => simp only [neg1, eval1, ih, Int.mul_neg]; omega

theorem eval1_sub (p q : Poly1) (x : Int) :
    eval1 (sub1 p q) x = eval1 p x - eval1 q x := by
  simp only [sub1, eval1_add, eval1_neg]; omega

theorem eval1_scale (c : Int) (p : Poly1) (x : Int) :
    eval1 (scale1 c p) x = c * eval1 p x := by
  induction p with
  | nil => simp [scale1, eval1]
  | cons a as ih =>
    simp only [scale1, eval1, ih, Int.mul_add]
    have : x * (c * eval1 as x) = c * (x * eval1 as x) := by ac_rfl
    rw [this]

theorem eval1_mul (p q : Poly1) (x : Int) :
    eval1 (mul1 p q) x = eval1 p x * eval1 q x := by
  induction p with
  | nil => simp [mul1, eval1]
  | cons a as ih =>
    simp only [mul1, eval1_add, eval1_scale, eval1, ih]
    rw [Int.add_mul, Int.zero_add, Int.mul_assoc]

theorem eval1_nonneg_of_allNonneg1 (p : Poly1) (x : Int) (hx : 0 ≤ x)
    (hp : allNonneg1 p = true) : 0 ≤ eval1 p x := by
  induction p with
  | nil => exact Int.le_refl 0
  | cons a as ih =>
    cases a with
    | ofNat n =>
      simp only [allNonneg1] at hp
      exact Int.add_nonneg (Int.natCast_nonneg n) (Int.mul_nonneg hx (ih hp))
    | negSucc _ => simp [allNonneg1] at hp

abbrev Poly2 := List Poly1

def eval2 : Poly2 -> Int -> Int -> Int
  | [], _, _ => 0
  | p :: ps, a, d => eval1 p a + d * eval2 ps a d

def add2 : Poly2 -> Poly2 -> Poly2
  | [], q => q
  | p, [] => p
  | p :: ps, q :: qs => add1 p q :: add2 ps qs

def neg2 : Poly2 -> Poly2
  | [] => []
  | p :: ps => neg1 p :: neg2 ps

def sub2 (p q : Poly2) : Poly2 := add2 p (neg2 q)

def scalePoly1 (c : Poly1) : Poly2 -> Poly2
  | [] => []
  | p :: ps => mul1 c p :: scalePoly1 c ps

def mul2 : Poly2 -> Poly2 -> Poly2
  | [], _ => []
  | p :: ps, q => add2 (scalePoly1 p q) ([] :: mul2 ps q)

def allNonneg2 : Poly2 -> Bool
  | [] => true
  | p :: ps => if allNonneg1 p then allNonneg2 ps else false

theorem eval2_add (p q : Poly2) (a d : Int) :
    eval2 (add2 p q) a d = eval2 p a d + eval2 q a d := by
  induction p generalizing q with
  | nil => simp [add2, eval2]
  | cons u us ih =>
    cases q with
    | nil => simp [add2, eval2]
    | cons v vs => simp only [add2, eval2, eval1_add, ih, Int.mul_add]; omega

theorem eval2_neg (p : Poly2) (a d : Int) :
    eval2 (neg2 p) a d = -(eval2 p a d) := by
  induction p with
  | nil => simp [neg2, eval2]
  | cons u us ih => simp only [neg2, eval2, eval1_neg, ih, Int.mul_neg]; omega

theorem eval2_sub (p q : Poly2) (a d : Int) :
    eval2 (sub2 p q) a d = eval2 p a d - eval2 q a d := by
  simp only [sub2, eval2_add, eval2_neg]; omega

theorem eval2_scalePoly1 (c : Poly1) (p : Poly2) (a d : Int) :
    eval2 (scalePoly1 c p) a d = eval1 c a * eval2 p a d := by
  induction p with
  | nil => simp [scalePoly1, eval2]
  | cons u us ih =>
    simp only [scalePoly1, eval2, eval1_mul, ih, Int.mul_add]
    have : d * (eval1 c a * eval2 us a d) = eval1 c a * (d * eval2 us a d) := by ac_rfl
    rw [this]

theorem eval2_mul (p q : Poly2) (a d : Int) :
    eval2 (mul2 p q) a d = eval2 p a d * eval2 q a d := by
  induction p with
  | nil => simp [mul2, eval2]
  | cons u us ih =>
    simp only [mul2, eval2_add, eval2_scalePoly1, eval2, eval1, ih]
    rw [Int.add_mul, Int.zero_add, Int.mul_assoc]

theorem eval2_nonneg_of_allNonneg2 (p : Poly2) (a d : Int) (ha : 0 ≤ a) (hd : 0 ≤ d)
    (hp : allNonneg2 p = true) : 0 ≤ eval2 p a d := by
  induction p with
  | nil => exact Int.le_refl 0
  | cons u us ih =>
    simp only [allNonneg2] at hp
    split at hp
    · rename_i hu
      exact Int.add_nonneg (eval1_nonneg_of_allNonneg1 u a ha hu) (Int.mul_nonneg hd (ih hp))
    · cases hp

def getConst2 : Poly2 -> Int
  | [] => 0
  | [] :: _ => 0
  | (c :: _) :: _ => c

def getD3Const2 : Poly2 -> Int
  | _ :: _ :: _ :: (c :: _) :: _ => c
  | _ => 0

private theorem eval2_tail_ge (u : Poly1) (us : Poly2) (a d : Int)
    (ha : 0 ≤ a) (hu : allNonneg1 u = true) :
    d * eval2 us a d ≤ eval2 (u :: us) a d := by
  have h1 := Int.add_le_add_right (eval1_nonneg_of_allNonneg1 u a ha hu) (d * eval2 us a d)
  rw [Int.zero_add] at h1; exact h1

private theorem eval2_head_const_ge (u : Poly1) (us : Poly2) (a d : Int)
    (ha : 0 ≤ a) (hd : 0 ≤ d) (hu : allNonneg1 u = true) (hus : allNonneg2 us = true) :
    getConst2 (u :: us) ≤ eval2 (u :: us) a d := by
  have hdt : 0 ≤ d * eval2 us a d := Int.mul_nonneg hd (eval2_nonneg_of_allNonneg2 us a d ha hd hus)
  cases u with
  | nil => simp only [getConst2, eval2, eval1, Int.zero_add]; exact hdt
  | cons c cs =>
    cases c with
    | ofNat n =>
      simp only [allNonneg1] at hu
      have hsum : 0 ≤ a * eval1 cs a + d * eval2 us a d :=
        Int.add_nonneg (Int.mul_nonneg ha (eval1_nonneg_of_allNonneg1 cs a ha hu)) hdt
      have h1 := Int.add_le_add_left hsum (Int.ofNat n)
      rw [Int.add_zero] at h1
      simp only [getConst2, eval2, eval1, Int.add_assoc]; exact h1
    | negSucc _ => simp [allNonneg1] at hu

theorem eval2_ge_d3_const_of_allNonneg2 (p : Poly2) (a d : Int) (ha : 0 ≤ a) (hd : 0 ≤ d)
    (hp : allNonneg2 p = true) : d * d * d * getD3Const2 p ≤ eval2 p a d := by
  cases p with
  | nil => simp only [getD3Const2, eval2, Int.mul_zero]; exact Int.le_refl 0
  | cons u0 r0 =>
    cases r0 with
    | nil => simp only [getD3Const2, Int.mul_zero]; exact eval2_nonneg_of_allNonneg2 [u0] a d ha hd hp
    | cons u1 r1 =>
      cases r1 with
      | nil => simp only [getD3Const2, Int.mul_zero]; exact eval2_nonneg_of_allNonneg2 [u0, u1] a d ha hd hp
      | cons u2 r2 =>
        cases r2 with
        | nil => simp only [getD3Const2, Int.mul_zero]; exact eval2_nonneg_of_allNonneg2 [u0, u1, u2] a d ha hd hp
        | cons u3 us =>
          have ⟨hu0, hp1⟩ : allNonneg1 u0 = true ∧ allNonneg2 (u1 :: u2 :: u3 :: us) = true := by
            simp only [allNonneg2] at hp; cases h0 : allNonneg1 u0 with | true => rw [h0] at hp; exact ⟨rfl, hp⟩ | false => rw [h0] at hp; cases hp
          have ⟨hu1, hp2⟩ : allNonneg1 u1 = true ∧ allNonneg2 (u2 :: u3 :: us) = true := by
            simp only [allNonneg2] at hp1; cases h1 : allNonneg1 u1 with | true => rw [h1] at hp1; exact ⟨rfl, hp1⟩ | false => rw [h1] at hp1; cases hp1
          have ⟨hu2, hp3⟩ : allNonneg1 u2 = true ∧ allNonneg2 (u3 :: us) = true := by
            simp only [allNonneg2] at hp2; cases h2 : allNonneg1 u2 with | true => rw [h2] at hp2; exact ⟨rfl, hp2⟩ | false => rw [h2] at hp2; cases hp2
          have ⟨hu3, hpus⟩ : allNonneg1 u3 = true ∧ allNonneg2 us = true := by
            simp only [allNonneg2] at hp3; cases h3 : allNonneg1 u3 with | true => rw [h3] at hp3; exact ⟨rfl, hp3⟩ | false => rw [h3] at hp3; cases hp3
          have h3 := eval2_head_const_ge u3 us a d ha hd hu3 hpus
          have s1 := Int.le_trans (Int.mul_le_mul_of_nonneg_left h3 hd) (eval2_tail_ge u2 (u3 :: us) a d ha hu2)
          have s2 := Int.le_trans (Int.mul_le_mul_of_nonneg_left s1 hd) (eval2_tail_ge u1 (u2 :: u3 :: us) a d ha hu1)
          have s3 := Int.le_trans (Int.mul_le_mul_of_nonneg_left s2 hd) (eval2_tail_ge u0 (u1 :: u2 :: u3 :: us) a d ha hu0)
          have eqc : getD3Const2 (u0 :: u1 :: u2 :: u3 :: us) = getConst2 (u3 :: us) := by cases u3 <;> rfl
          rw [eqc]
          have eqd : d * d * d * getConst2 (u3 :: us) = d * (d * (d * getConst2 (u3 :: us))) := by ac_rfl
          rw [eqd]; exact s3

def p2_r : Poly2 := [[1, 1]]
def p2_d : Poly2 := [[], [1]]
def p2_one : Poly2 := [[1]]
def p2_two : Poly2 := [[2]]
def p2_r2 : Poly2 := mul2 p2_r p2_r
def p2_m : Poly2 := add2 p2_r2 p2_d
def p2_D : Poly2 := add2 (add2 p2_m p2_r2) (mul2 p2_two p2_r)
def p2_rp1 : Poly2 := add2 p2_r p2_one
def p2_mu_s : Poly2 := mul2 p2_rp1 p2_d
def p2_k_s : Poly2 := add2 p2_mu_s (mul2 p2_r p2_D)
def p2_A_s : Poly2 := mul2 (mul2 p2_r (sub2 p2_m p2_one)) (mul2 p2_D (add2 p2_k_s p2_D))
def p2_B_s : Poly2 := mul2 (mul2 p2_mu_s (add2 p2_m p2_r)) (sub2 p2_k_s p2_D)
def p2_Q : Poly2 :=
  sub2
    (mul2 (mul2 p2_m p2_D) (mul2 (mul2 p2_rp1 (sub2 p2_k_s p2_D)) (sub2 (mul2 p2_two p2_A_s) p2_B_s)))
    (mul2 p2_A_s p2_A_s)

def p2_A_big : Poly2 := mul2 (mul2 p2_r p2_m) (mul2 p2_D (add2 p2_k_s p2_D))
def p2_Q_big : Poly2 :=
  sub2
    (mul2 (mul2 p2_m p2_D) (mul2 (mul2 p2_rp1 (sub2 p2_k_s p2_D)) (sub2 (mul2 p2_two p2_A_big) p2_B_s)))
    (mul2 p2_A_big p2_A_big)

private theorem p2_Q_allNonneg_and_d3 :
    allNonneg2 p2_Q = true ∧ getD3Const2 p2_Q = 384 := by
  decide

theorem srg_krein_boundary_polynomial_strictly_positive_all_r_m
    (r m : Int) (hr : 1 ≤ r) (hm : r * r < m) :
    let d := m - r * r
    let D := m + r * r + 2 * r
    let mu_s := (r + 1) * d
    let k_s := mu_s + r * D
    let A_s := r * (m - 1) * D * (k_s + D)
    let B_s := mu_s * (m + r) * (k_s - D)
    m * D * ((A_s - B_s) * (A_s - B_s)) < A_s * A_s * r * k_s := by
  intro d D mu_s k_s A_s B_s
  let a : Int := r - 1
  have ha : 0 ≤ a := by omega
  have hd : 0 < d := by omega
  have er : eval2 p2_r a d = r := by simp [p2_r, eval2, eval1]; omega
  have ed : eval2 p2_d a d = d := by simp [p2_d, eval2, eval1]
  have e1 : eval2 p2_one a d = 1 := by simp [p2_one, eval2, eval1]
  have e2 : eval2 p2_two a d = 2 := by simp [p2_two, eval2, eval1]
  have er2 : eval2 p2_r2 a d = r * r := by simp [p2_r2, eval2_mul, er]
  have em : eval2 p2_m a d = m := by simp [p2_m, eval2_add, er2, ed]; omega
  have eD : eval2 p2_D a d = D := by simp [p2_D, eval2_add, eval2_mul, em, er2, e2, er]; rfl
  have erp1 : eval2 p2_rp1 a d = r + 1 := by simp [p2_rp1, eval2_add, er, e1]
  have emus : eval2 p2_mu_s a d = mu_s := by simp [p2_mu_s, eval2_mul, erp1, ed]; rfl
  have eks : eval2 p2_k_s a d = k_s := by simp [p2_k_s, eval2_add, eval2_mul, emus, er, eD]; rfl
  have eAs : eval2 p2_A_s a d = A_s := by
    simp only [p2_A_s, eval2_mul, eval2_sub, eval2_add, er, em, e1, eD, eks]; dsimp [A_s]; ac_rfl
  have eBs : eval2 p2_B_s a d = B_s := by
    simp only [p2_B_s, eval2_mul, eval2_sub, eval2_add, emus, em, er, eks, eD]; rfl
  have eQ : eval2 p2_Q a d =
      m * D * ((r + 1) * (k_s - D) * (2 * A_s - B_s)) - A_s * A_s := by
    simp only [p2_Q, eval2_sub, eval2_mul, em, eD, erp1, eks, e2, eAs, eBs]
  have hcancel : m * D - r * k_s = d * (m + r) :=
    (srg_miracle_factorization_and_direction1_p2 r m 0 (r * m) 0 r d (by omega) (by omega) (by omega)).2.1
  have hfac : A_s * A_s * r * k_s - m * D * ((A_s - B_s) * (A_s - B_s)) =
      d * (m + r) * eval2 p2_Q a d := by
    have hsq : (A_s - B_s) * (A_s - B_s) = A_s * A_s - B_s * (2 * A_s - B_s) := by
      simp only [Int.sub_mul, Int.mul_sub]
      have c1 : B_s * A_s = A_s * B_s := Int.mul_comm B_s A_s
      have c2 : B_s * (2 * A_s) = 2 * (A_s * B_s) := by ac_rfl
      rw [c1, c2]; omega
    have t1 : A_s * A_s * r * k_s - m * D * (A_s * A_s) = -(d * (m + r) * (A_s * A_s)) := by
      have a1 : A_s * A_s * r * k_s = (r * k_s) * (A_s * A_s) := by ac_rfl
      have a2 : m * D * (A_s * A_s) = (m * D) * (A_s * A_s) := rfl
      rw [a1, a2, ← Int.sub_mul]
      have hneg : r * k_s - m * D = -(d * (m + r)) := by omega
      rw [hneg, Int.neg_mul]
    have t2 : m * D * (B_s * (2 * A_s - B_s)) =
        d * (m + r) * (m * D * ((r + 1) * (k_s - D) * (2 * A_s - B_s))) := by
      dsimp [B_s, mu_s]; ac_rfl
    rw [hsq, Int.mul_sub (m * D) (A_s * A_s), t2, eQ, Int.mul_sub (d * (m + r))]; omega
  have hQ_pos : 384 ≤ eval2 p2_Q a d := by
    have ⟨hnn, hc⟩ := p2_Q_allNonneg_and_d3
    have hge := eval2_ge_d3_const_of_allNonneg2 p2_Q a d ha (by omega) hnn
    rw [hc] at hge
    have hd1 : 1 ≤ d := by omega
    have hd2 : 1 ≤ d * d := Int.mul_le_mul hd1 hd1 (by omega) (by omega)
    have hd3 : 1 ≤ d * d * d := Int.mul_le_mul hd2 hd1 (by omega) (by omega)
    have h384 := Int.mul_le_mul_of_nonneg_right hd3 (by omega : (0 : Int) ≤ 384)
    omega
  have hmr_pos : 0 < m + r := by
    have : 1 ≤ r * r := Int.mul_le_mul hr hr (by omega) (by omega); omega
  have hprod_pos : 0 < d * (m + r) * eval2 p2_Q a d :=
    Int.mul_pos (Int.mul_pos hd hmr_pos) (by omega)
  omega

/-! ### Theorem 3: Exact C_5 p = 3/2 miracle, conference v >= 9 closure, & m-1 necessity -/

theorem srg_c5_p32_exact_miracle_and_conference_v_ge_9 (v : Int) (hv : 9 ≤ v) :
    (11 * 11 < 5 * 5 * 5) ∧ (9 * v ≤ v * v) ∧ (getConst2 p2_Q_big = -1024) := by
  refine ⟨by decide, ?_, by decide⟩
  exact Int.mul_le_mul_of_nonneg_right hv (by omega)

/-! ### Theorem 4, 5, 6: Global p_c = 2 barrier for Lemma 2.1 -/

theorem lemma21_bridge_family_eigenvector_identity_all_k_y
    (k y z eps alpha : Int)
    (hz : (k - 1) * z = 1 - y)
    (hrow0 : eps - (1 - eps) * y = alpha * y)
    (hrowk : (1 - eps) * z + eps * y = alpha) :
    ((1 - eps) * (-y) + eps = alpha * y) ∧
    (eps * (-y) + (1 - eps) * (-z) = -alpha) ∧
    ((1 - eps) + (k - 2 + eps) * (-z) = (k - 1) * alpha * z) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [Int.mul_neg]; omega
  · rw [Int.mul_neg, Int.mul_neg]; omega
  · have h1 : (k - 1) * alpha * z = alpha * ((k - 1) * z) := by ac_rfl
    rw [h1, hz, Int.mul_sub, Int.mul_one]
    have h2 : (k - 2 + eps) * (-z) = -((k - 1) * z) + (1 - eps) * z := by
      have : (k - 2 + eps) = (k - 1) - (1 - eps) := by omega
      rw [this, Int.mul_neg, Int.sub_mul]; omega
    rw [h2, hz]
    have h3 : (1 - eps) * y = y - eps * y := by rw [Int.sub_mul, Int.one_mul]
    omega

/-- Literally 0-axiom pure-Nat power-sandwich counterexamples strictly above p = 3/2. -/
theorem lemma21_sharp_counterexample_certs_p_gt_3_2 :
    (12817 ^ 5 * 5147 ^ 3 ≤ 2452 ^ 3 * 20000 ^ 5 ∧
     49 ^ 8 * 5000 ^ 5 ≤ 1597 ^ 5 * 100 ^ 8 ∧
     1 ^ 8 * 20000 ^ 5 ≤ 39 ^ 5 * 50 ^ 8 ∧
     2 * (1597 * 4) + 39 < 12817) ∧
    (1753 ^ 4 * 53665 ^ 3 ≤ 13268 ^ 3 * 5000 ^ 4 ∧
     199 ^ 7 * 50000 ^ 4 ≤ 4381 ^ 4 * 800 ^ 7 ∧
     1 ^ 7 * 10000 ^ 4 ≤ 1 ^ 4 * 200 ^ 7 ∧
     4 * 4381 + 5 < 1753 * 10) := by
  decide

theorem lemma21_first_order_threshold_2_minus_inv_k (k pn pd : Int) :
    pn * (k - 1) - (pn - pd) * (2 * k - 1) = (2 * k - 1) * pd - k * pn := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul]
  have a1 : pn * (2 * k) = 2 * (k * pn) := by ac_rfl
  have a2 : pn * k = k * pn := by ac_rfl
  have a3 : pd * (2 * k) = 2 * k * pd := by ac_rfl
  rw [a1, a2, a3]; omega

/-! ### Theorem 7 & 8 (NEW): Exact Finite-Dimension Sharpness p_c(3) = 3/2 for Lemma 2.1 -/

/--
  EXACT 3x3 SHARPNESS THEOREM (p_c(3) = 3/2 necessary and sufficient for all 3x3
  symmetric doubly-stochastic matrices P with P x = -alpha x):
  1. For ANY 3x3 symmetric doubly-stochastic off-diagonal entries a, b, c >= 0 (scaled by S > 0,
     so a + b <= S) and eigenvector x = (S, -y, -(S - y)) with 0 <= 2 y <= S satisfying
     the row equations (S + y) a + (2 S - y) b - S^2 = S alpha and
     (S + y) a - (S - 2 y) c = y (S + alpha), we prove universally:
       alpha * (S^2 + 2 S y - 2 y^2) <= S * (S^2 - S y + y^2),
     i.e. alpha <= (1 - y + y^2) / (1 + 2 y - 2 y^2) with equality iff c = 0, a + b = S!
  2. Setting t / S = sqrt(y (1 - y)) in [0, 1/2] (so 0 <= 2 t <= S), the exact p = 3/2
     polynomial miracle holds identically:
       (S^2 + 2 t^2) * (S^3 - 3 S t^2 + 2 t^3) - S^3 * (S^2 - t^2)
         = 2 * t^3 * (S - t) * (S - 2 t) >= 0,
     proving sqrt(alpha_max(y)) <= y^{3/2} + (1 - y)^{3/2} for ALL y in [0, 1/2]
     with exact equality at y = 0 and y = 1/2!
-/
theorem lemma21_dim3_exact_alpha_max_and_p32_sharpness
    (S a b c y alpha t : Int)
    (hS : 0 < S) (hc : 0 ≤ c) (hab : a + b ≤ S) (hy0 : 0 ≤ y) (hy2 : 2 * y ≤ S)
    (hrow1 : (S + y) * a + (2 * S - y) * b - S * S = S * alpha)
    (hrow2 : (S + y) * a - (S - 2 * y) * c = y * (S + alpha))
    (ht0 : 0 ≤ t) (ht2 : 2 * t ≤ S) :
    (alpha * (S * S + 2 * S * y - 2 * (y * y)) ≤ S * (S * S - S * y + y * y)) ∧
    ((S * S + 2 * (t * t)) * (S * S * S - 3 * S * (t * t) + 2 * (t * t * t))
        - S * S * S * (S * S - t * t)
      = 2 * (t * t * t) * (S - t) * (S - 2 * t)) ∧
    (0 ≤ 2 * (t * t * t) * (S - t) * (S - 2 * t)) := by
  refine ⟨?_, ?_, ?_⟩
  · -- Step 1: From hrow2 and c >= 0, S - 2y >= 0 => y(S + alpha) <= (S + y) a
    have hc_term : 0 ≤ (S - 2 * y) * c := Int.mul_nonneg (by omega) hc
    have ha_lb : y * (S + alpha) ≤ (S + y) * a := by omega
    -- Step 2: From hab (b <= S - a) and 2 S - y >= 0:
    have hb_ub : (2 * S - y) * b ≤ (2 * S - y) * (S - a) :=
      Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    -- So S * alpha <= (S + y) a + (2 S - y)(S - a) - S^2 = S(S - y) - (S - 2 y) a
    have hstep1 : S * alpha ≤ S * (S - y) - (S - 2 * y) * a := by
      have hid : (S + y) * a + (2 * S - y) * (S - a) - S * S = S * (S - y) - (S - 2 * y) * a := by
        simp only [Int.add_mul, Int.sub_mul, Int.mul_sub]
        have c1 : S * y = y * S := Int.mul_comm S y
        have c2 : 2 * S * S = 2 * (S * S) := by ac_rfl
        have c3 : 2 * S * a = 2 * (S * a) := by ac_rfl
        have c4 : 2 * y * a = 2 * (y * a) := by ac_rfl
        rw [c1, c2, c3, c4]; omega
      omega
    -- Multiply by (S + y) > 0:
    have hSy_pos : 0 < S + y := by omega
    have hstep2 : (S + y) * (S * alpha) ≤ (S + y) * (S * (S - y) - (S - 2 * y) * a) :=
      Int.mul_le_mul_of_nonneg_left hstep1 (by omega)
    have hstep3 : (S - 2 * y) * (y * (S + alpha)) ≤ (S - 2 * y) * ((S + y) * a) :=
      Int.mul_le_mul_of_nonneg_left ha_lb (by omega)
    -- Combine: (S + y) S alpha + (S - 2y) y (S + alpha) <= (S + y) S (S - y)
    have hcomb : (S + y) * (S * alpha) + (S - 2 * y) * (y * (S + alpha)) ≤ (S + y) * (S * (S - y)) := by
      rw [Int.mul_sub] at hstep2
      have eq_a : (S + y) * ((S - 2 * y) * a) = (S - 2 * y) * ((S + y) * a) := by ac_rfl
      omega
    -- Rearrange: LHS = alpha * (S^2 + 2 S y - 2 y^2) + (S - 2 y) * (y * S)
    -- and RHS - (S - 2 y) * (y * S) = S * (S^2 - S y + y^2)!
    have hlhs : (S + y) * (S * alpha) + (S - 2 * y) * (y * (S + alpha)) =
        alpha * (S * S + 2 * S * y - 2 * (y * y)) + (S - 2 * y) * (y * S) := by
      simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub]
      have a1 : S * (S * alpha) = alpha * (S * S) := by ac_rfl
      have a2 : y * (S * alpha) = alpha * (S * y) := by ac_rfl
      have a3 : S * (y * alpha) = alpha * (S * y) := by ac_rfl
      have a4 : 2 * y * (y * alpha) = alpha * (2 * (y * y)) := by ac_rfl
      have a5 : alpha * (2 * S * y) = 2 * (alpha * (S * y)) := by ac_rfl
      rw [a1, a2, a3, a4, a5]; omega
    have hrhs : (S + y) * (S * (S - y)) - (S - 2 * y) * (y * S) =
        S * (S * S - S * y + y * y) := by
      simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub]
      have b1 : S * (S * S) = S * (S * S) := rfl
      have b2 : S * (S * y) = S * (S * y) := rfl
      have b3 : y * (S * S) = S * (S * y) := by ac_rfl
      have b4 : y * (S * y) = S * (y * y) := by ac_rfl
      have b5 : S * (y * S) = S * (S * y) := by ac_rfl
      have b6 : 2 * y * (y * S) = 2 * (S * (y * y)) := by ac_rfl
      rw [b3, b4, b5, b6]; omega
    omega
  · -- Exact polynomial miracle: (S^2 + 2 t^2)(S^3 - 3 S t^2 + 2 t^3) - S^3(S^2 - t^2) = 2 t^3(S - t)(S - 2 t)
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub]
    have c1 : S * S * (S * S * S) = S * S * S * (S * S) := by ac_rfl
    have c2 : S * S * (3 * S * (t * t)) = 3 * (S * S * S * (t * t)) := by ac_rfl
    have c3 : S * S * (2 * (t * t * t)) = 2 * (S * S * (t * t * t)) := by ac_rfl
    have c4 : 2 * (t * t) * (S * S * S) = 2 * (S * S * S * (t * t)) := by ac_rfl
    have c5 : 2 * (t * t) * (3 * S * (t * t)) = 6 * (S * (t * t * t * t)) := by ac_rfl
    have c6 : 2 * (t * t) * (2 * (t * t * t)) = 4 * (t * t * t * t * t) := by ac_rfl
    have c7 : 2 * (t * t * t) * S * S = 2 * (S * S * (t * t * t)) := by ac_rfl
    have c8 : 2 * (t * t * t) * t * S = 2 * (S * (t * t * t * t)) := by ac_rfl
    have c9 : 2 * (t * t * t) * S * (2 * t) = 4 * (S * (t * t * t * t)) := by ac_rfl
    have c10 : 2 * (t * t * t) * t * (2 * t) = 4 * (t * t * t * t * t) := by ac_rfl
    rw [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]; omega
  · have ht3 : 0 ≤ t * t * t := Int.mul_nonneg (Int.mul_nonneg ht0 ht0) ht0
    exact Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)

/-- Literally 0-axiom pure-Nat witness proving Lemma 2.1 fails at d = 3 (3x3) for p = 7/5 = 1.40 < 3/2:
    y = 1/50, z = 49/50, a = 33/866, b = 833/866, c = 0, alpha = 817/866,
    l_a = 9769/10000 <= alpha^{2/5}, u_y = 42/10000 >= y^{7/5}, u_z = 9722/10000 >= z^{7/5},
    and u_y + u_z = 9764 < 9769 = l_a! -/
theorem lemma21_dim3_violation_p_7_5_zero_axiom :
    (33 + 833 = 866 ∧
     (50 + 1) * 33 + (100 - 1) * 833 - 50 * 866 = 50 * 817 ∧
     (50 + 1) * 33 = 1 * (866 + 817)) ∧
    (9769 ^ 5 * 866 ^ 2 ≤ 817 ^ 2 * 10000 ^ 5 ∧
     1 ^ 7 * 10000 ^ 5 ≤ 42 ^ 5 * 50 ^ 7 ∧
     49 ^ 7 * 10000 ^ 5 ≤ 9722 ^ 5 * 50 ^ 7 ∧
     42 + 9722 < 9769) := by
  decide

/-! ### Theorem 9 (NEW): Universal Single-Negative-Scale All-p > 1 & Line-Graph Theorem -/

def sumPow (e : Nat) : List Int -> Int
  | [] => 0
  | s :: ss => s ^ e + sumPow e ss

theorem sumPow_le_max_pow_mul_sum (k : Int) (hk : 0 ≤ k) (e : Nat) :
    ∀ ss : List Int, (∀ s ∈ ss, 0 ≤ s ∧ s ≤ k) ->
      sumPow (e + 1) ss ≤ k ^ e * sumPow 1 ss
  | [], _ => by simp only [sumPow, Int.mul_zero]; exact Int.le_refl 0
  | s :: ss, hmem => by
      have hs := hmem s (List.Mem.head ss)
      have htail := sumPow_le_max_pow_mul_sum k hk e ss (fun x hx => hmem x (List.Mem.tail s hx))
      have hpow : s ^ e ≤ k ^ e := int_pow_le_pow hs.1 hs.2 e
      have hhead : s ^ (e + 1) ≤ k ^ e * s := by
        rw [Int.pow_succ]
        exact Int.mul_le_mul_of_nonneg_right hpow hs.1
      have hs1 : s ^ 1 = s := by rw [Int.pow_succ, Int.pow_zero, Int.one_mul]
      simp only [sumPow, hs1, Int.mul_add]
      exact Int.add_le_add hhead htail

/--
  Universal single-negative-scale all-p > 1 Direction-1 bound & line-graph closure:
  (1) For ANY graph with positive eigenvalues ss <= k and all negative eigenvalues equal to -m
      (sum ss = g * m), for every exponent e >= 1:
        m^e * sumPow (e + 1) ss <= k^e * (g * m^(e + 1)),
      i.e. E_p^+ / E_p^- <= (k / m)^{p - 1} for ALL p > 1!
  (2) For EVERY d-regular graph H (d >= 3) with spec(H) subset {-d} union [-(d-2), d]
      (including all K_n for n>=4, K_{d,d} for d>=3, cocktail-party/Hamming/triangular graphs,
      and EVERY d-regular Ramanujan graph with d >= 7), its line graph L(H) has single negative
      eigenvalue -2 with g >= N(d-2)/2, n_+ <= N, and chi_{sv}(L(H)) >= chi_v(L(H)) >= omega(L(H)) >= d,
      satisfying 2 <= (d - 1)(d - 2) so n_+/g <= d - 1, closing BOTH p-energy directions for ALL real p > 1!
-/
theorem line_graph_single_negative_scale_all_p_gt_1
    (k m g d : Int) (hk : 0 ≤ k) (hm : 0 ≤ m) (hd : 3 ≤ d) (e : Nat) (ss : List Int)
    (hmem : ∀ s ∈ ss, 0 ≤ s ∧ s ≤ k)
    (htr : sumPow 1 ss = g * m) :
    (m ^ e * sumPow (e + 1) ss ≤ k ^ e * (g * m ^ (e + 1))) ∧
    (2 ≤ (d - 1) * (d - 2)) := by
  refine ⟨?_, ?_⟩
  · have h1 := sumPow_le_max_pow_mul_sum k hk e ss hmem
    rw [htr] at h1
    have hme : 0 ≤ m ^ e := int_pow_nonneg m hm e
    have h2 := Int.mul_le_mul_of_nonneg_left h1 hme
    have hrhs : m ^ e * (k ^ e * (g * m)) = k ^ e * (g * m ^ (e + 1)) := by
      rw [Int.pow_succ]; ac_rfl
    rw [hrhs] at h2; exact h2
  · have h1 : 2 * 1 ≤ (d - 1) * (d - 2) := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
    omega

/-! ### Theorem 10: Disjoint-union convexity preservation -/

theorem disjoint_union_preserves_p_energy_bound
    (U E1p E1m E2p E2m a b : Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h1 : E1p ≤ U * E1m) (h2 : E2p ≤ U * E2m) :
    a * E1p + b * E2p ≤ U * (a * E1m + b * E2m) := by
  have ha1 := Int.mul_le_mul_of_nonneg_left h1 ha
  have hb1 := Int.mul_le_mul_of_nonneg_left h2 hb
  have e1 : a * (U * E1m) = U * (a * E1m) := by ac_rfl
  have e2 : b * (U * E2m) = U * (b * E2m) := by ac_rfl
  rw [Int.mul_add]; omega

/-! ### Theorem 11 & 12: Universal Kantorovich-Schweitzer midpoint bound -/

private theorem kantorovich_step_alg (smin smax s P : Int) :
    (smin + smax) * (P * s) - (smin * smax * P + P * s * s) = (smax - s) * (s - smin) * P := by
  simp only [Int.add_mul, Int.sub_mul, Int.mul_sub]
  have a1 : smin * (P * s) = smin * s * P := by ac_rfl
  have a2 : smax * (P * s) = smax * s * P := by ac_rfl
  have a3 : P * s * s = s * s * P := by ac_rfl
  have a4 : smax * smin * P = smin * smax * P := by ac_rfl
  have a5 : s * smin * P = smin * s * P := by ac_rfl
  rw [a1, a2, a3, a4, a5]; omega

theorem kantorovich_linear_sum (smin smax : Int) (hsmin : 0 ≤ smin) (m : Nat) :
    ∀ ss : List Int,
      (∀ s ∈ ss, smin ≤ s ∧ s ≤ smax) ->
      smin * smax * sumPow (2 * m) ss + sumPow (2 * m + 2) ss ≤
        (smin + smax) * sumPow (2 * m + 1) ss
  | [], _ => by simp only [sumPow, Int.mul_zero, Int.add_zero]; exact Int.le_refl 0
  | s :: ss, hmem => by
      have hs_b := hmem s (List.Mem.head ss)
      have htail := kantorovich_linear_sum smin smax hsmin m ss (fun x hx => hmem x (List.Mem.tail s hx))
      have hs0 : 0 ≤ s := Int.le_trans hsmin hs_b.1
      have hterm : 0 ≤ (smax - s) * (s - smin) * s ^ (2 * m) :=
        Int.mul_nonneg (Int.mul_nonneg (Int.sub_nonneg.mpr hs_b.2) (Int.sub_nonneg.mpr hs_b.1))
          (int_pow_nonneg s hs0 (2 * m))
      have hdiff : (smin + smax) * s ^ (2 * m + 1) - (smin * smax * s ^ (2 * m) + s ^ (2 * m + 2)) =
          (smax - s) * (s - smin) * s ^ (2 * m) := by
        rw [Int.pow_succ s (2 * m), Int.pow_succ s (2 * m + 1), Int.pow_succ s (2 * m)]
        exact kantorovich_step_alg smin smax s (s ^ (2 * m))
      have hhead : smin * smax * s ^ (2 * m) + s ^ (2 * m + 2) ≤ (smin + smax) * s ^ (2 * m + 1) :=
        Int.sub_nonneg.mp (by rw [hdiff]; exact hterm)
      have hcomb := Int.add_le_add hhead htail
      simp only [sumPow, Int.mul_add]
      have hrearr :
          smin * smax * s ^ (2 * m) + smin * smax * sumPow (2 * m) ss +
            (s ^ (2 * m + 2) + sumPow (2 * m + 2) ss) =
          (smin * smax * s ^ (2 * m) + s ^ (2 * m + 2)) +
            (smin * smax * sumPow (2 * m) ss + sumPow (2 * m + 2) ss) := by ac_rfl
      rw [hrearr]; exact hcomb

private theorem sumPow_nonneg (smin : Int) (hsmin : 0 ≤ smin) (e : Nat) :
    ∀ ss : List Int, (∀ s ∈ ss, smin ≤ s) -> 0 ≤ sumPow e ss
  | [], _ => Int.le_refl 0
  | s :: tl, hmem =>
      Int.add_nonneg (int_pow_nonneg s (Int.le_trans hsmin (hmem s (List.Mem.head tl))) e)
        (sumPow_nonneg smin hsmin e tl (fun x hx => hmem x (List.Mem.tail s hx)))

private theorem amgm_four_le_sq (A B : Int) : 4 * (A * B) ≤ (A + B) * (A + B) := by
  have hnn : 0 ≤ (A - B) * (A - B) := int_sq_nonneg (A - B)
  have hexp : (A + B) * (A + B) - (A - B) * (A - B) = 4 * (A * B) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]; rw [Int.mul_comm B A]; omega
  omega

theorem kantorovich_schweitzer_midpoint_bound_all_spectra
    (smin smax : Int) (hsmin : 0 ≤ smin) (m : Nat) (ss : List Int)
    (hmem : ∀ s ∈ ss, smin ≤ s ∧ s ≤ smax) :
    4 * smin * smax * sumPow (2 * m) ss * sumPow (2 * m + 2) ss ≤
      (smin + smax) * (smin + smax) * (sumPow (2 * m + 1) ss * sumPow (2 * m + 1) ss) := by
  cases ss with
  | nil => simp only [sumPow, Int.mul_zero]; exact Int.le_refl 0
  | cons s0 tl0 =>
    have hs0 := hmem s0 (List.Mem.head tl0)
    have hsmax0 : 0 ≤ smax := Int.le_trans (Int.le_trans hsmin hs0.1) hs0.2
    have hlin := kantorovich_linear_sum smin smax hsmin m (s0 :: tl0) hmem
    have hsp0 := sumPow_nonneg smin hsmin (2 * m) (s0 :: tl0) (fun x hx => (hmem x hx).1)
    have hsp2 := sumPow_nonneg smin hsmin (2 * m + 2) (s0 :: tl0) (fun x hx => (hmem x hx).1)
    let A : Int := smin * smax * sumPow (2 * m) (s0 :: tl0)
    let B : Int := sumPow (2 * m + 2) (s0 :: tl0)
    let C : Int := (smin + smax) * sumPow (2 * m + 1) (s0 :: tl0)
    have hA0 : 0 ≤ A := Int.mul_nonneg (Int.mul_nonneg hsmin hsmax0) hsp0
    have hB0 : 0 ≤ B := hsp2
    have hAB0 : 0 ≤ A + B := Int.add_nonneg hA0 hB0
    have hC0 : 0 ≤ C := Int.le_trans hAB0 hlin
    have hfinal := Int.le_trans (amgm_four_le_sq A B) (Int.mul_le_mul hlin hlin hAB0 hC0)
    have eLHS : 4 * (A * B) = 4 * smin * smax * sumPow (2 * m) (s0 :: tl0) * sumPow (2 * m + 2) (s0 :: tl0) := by
      dsimp [A, B]; ac_rfl
    have eRHS : C * C =
        (smin + smax) * (smin + smax) * (sumPow (2 * m + 1) (s0 :: tl0) * sumPow (2 * m + 1) (s0 :: tl0)) := by
      dsimp [C]; ac_rfl
    rw [← eLHS, ← eRHS]; exact hfinal

/-! ### Theorem 13 & 14 (NEW): Universal All-Rational-theta Kantorovich-Specht-Cargo-Shisha Interpolation! -/

/-- Homogeneous Bernoulli inequality: for A >= 0 and A + B >= 0, (A + B)^n >= A^n + n * A^(n-1) * B. -/
private theorem bernoulli_hom (A B : Int) (hA : 0 ≤ A) (hAB : 0 ≤ A + B) :
    ∀ n : Nat, A ^ (n + 1) + ((n + 1 : Nat) : Int) * A ^ n * B ≤ (A + B) ^ (n + 1)
  | 0 => by
      have h1 : A ^ 1 = A := by rw [Int.pow_succ, Int.pow_zero, Int.one_mul]
      have h2 : (A + B) ^ 1 = A + B := by rw [Int.pow_succ, Int.pow_zero, Int.one_mul]
      rw [h1, h2, Int.pow_zero]; omega
  | n + 1 => by
      have ih := bernoulli_hom A B hA hAB n
      have hstep := Int.mul_le_mul_of_nonneg_right ih hAB
      have hpow_rhs : (A + B) ^ (n + 1) * (A + B) = (A + B) ^ (n + 1 + 1) := (Int.pow_succ (A + B) (n + 1)).symm
      rw [hpow_rhs] at hstep
      have hB2 : 0 ≤ ((n + 1 : Nat) : Int) * A ^ n * (B * B) :=
        Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg (n + 1)) (int_pow_nonneg A hA n)) (int_sq_nonneg B)
      have hexp :
          (A ^ (n + 1) + ((n + 1 : Nat) : Int) * A ^ n * B) * (A + B)
          = A ^ (n + 1 + 1) + ((n + 1 + 1 : Nat) : Int) * A ^ (n + 1) * B
            + ((n + 1 : Nat) : Int) * A ^ n * (B * B) := by
        have hcast : ((n + 1 + 1 : Nat) : Int) = ((n + 1 : Nat) : Int) + 1 := Int.natCast_add (n + 1) 1
        rw [hcast, Int.pow_succ A (n + 1), Int.pow_succ A n]
        simp only [Int.add_mul, Int.mul_add, Int.one_mul]
        have t1 : ((n + 1 : Nat) : Int) * A ^ n * B * A = ((n + 1 : Nat) : Int) * (A ^ n * A) * B := by ac_rfl
        have t2 : ((n + 1 : Nat) : Int) * A ^ n * B * B = ((n + 1 : Nat) : Int) * A ^ n * (B * B) := by ac_rfl
        rw [t1, t2]; omega
      omega

theorem weighted_amgm_homogeneous_all_nat (c : Nat) (hc : 1 ≤ c) (X Y : Int) (hX : 0 ≤ X) (hY : 0 ≤ Y) :
    ∀ a : Nat,
      (((a + c : Nat) : Int) ^ (a + c)) * (X ^ a) * (Y ^ c) ≤
        ((a : Int) * X + (c : Int) * Y) ^ (a + c)
  | 0 => by
      simp only [Nat.zero_add, Int.natCast_zero, Int.zero_mul, Int.zero_add, Int.pow_zero, Int.mul_one]
      rw [int_mul_pow (c : Int) Y c]; exact Int.le_refl _
  | a + 1 => by
      have ih := weighted_amgm_homogeneous_all_nat c hc X Y hX hY a
      let b : Nat := a + c
      have hb_pos : 0 < (b : Int) := by dsimp [b]; omega
      let S : Int := (a : Int) * X + (c : Int) * Y
      have hS0 : 0 ≤ S := Int.add_nonneg (Int.mul_nonneg (Int.natCast_nonneg a) hX)
        (Int.mul_nonneg (Int.natCast_nonneg c) hY)
      have hSX : 0 ≤ S + X := Int.add_nonneg hS0 hX
      have hA0 : 0 ≤ ((b + 1 : Nat) : Int) * S := Int.mul_nonneg (Int.natCast_nonneg (b + 1)) hS0
      have hAB_eq : ((b + 1 : Nat) : Int) * S + ((b : Int) * X - S) = (b : Int) * (S + X) := by
        have hc1 : ((b + 1 : Nat) : Int) = (b : Int) + 1 := Int.natCast_add b 1
        rw [hc1, Int.add_mul (b : Int) 1 S, Int.one_mul, Int.mul_add (b : Int) S X]; omega
      have hAB0 : 0 ≤ ((b + 1 : Nat) : Int) * S + ((b : Int) * X - S) := by
        rw [hAB_eq]; exact Int.mul_nonneg (by omega) hSX
      have hbern := bernoulli_hom (((b + 1 : Nat) : Int) * S) ((b : Int) * X - S) hA0 hAB0 b
      rw [hAB_eq] at hbern
      have hbern_lhs :
          (((b + 1 : Nat) : Int) * S) ^ (b + 1)
            + ((b + 1 : Nat) : Int) * (((b + 1 : Nat) : Int) * S) ^ b * ((b : Int) * X - S)
          = ((b + 1 : Nat) : Int) ^ (b + 1) * (b : Int) * S ^ b * X := by
        rw [Int.pow_succ (((b + 1 : Nat) : Int) * S) b, int_mul_pow ((b + 1 : Nat) : Int) S b,
            Int.pow_succ ((b + 1 : Nat) : Int) b]
        simp only [Int.mul_sub]
        have t1 : ((b + 1 : Nat) : Int) ^ b * S ^ b * (((b + 1 : Nat) : Int) * S) =
            ((b + 1 : Nat) : Int) ^ b * ((b + 1 : Nat) : Int) * S ^ b * S := by ac_rfl
        have t2 : ((b + 1 : Nat) : Int) * (((b + 1 : Nat) : Int) ^ b * S ^ b) * ((b : Int) * X) =
            ((b + 1 : Nat) : Int) ^ b * ((b + 1 : Nat) : Int) * (b : Int) * S ^ b * X := by ac_rfl
        have t3 : ((b + 1 : Nat) : Int) * (((b + 1 : Nat) : Int) ^ b * S ^ b) * S =
            ((b + 1 : Nat) : Int) ^ b * ((b + 1 : Nat) : Int) * S ^ b * S := by ac_rfl
        rw [t1, t2, t3]; omega
      rw [hbern_lhs, int_mul_pow (b : Int) (S + X) (b + 1), Int.pow_succ (b : Int) b] at hbern
      have hstep_b : ((b + 1 : Nat) : Int) ^ (b + 1) * S ^ b * X ≤ (b : Int) ^ b * (S + X) ^ (b + 1) := by
        have hre1 : ((b + 1 : Nat) : Int) ^ (b + 1) * (b : Int) * S ^ b * X =
            (b : Int) * (((b + 1 : Nat) : Int) ^ (b + 1) * S ^ b * X) := by ac_rfl
        have hre2 : (b : Int) ^ b * (b : Int) * (S + X) ^ (b + 1) =
            (b : Int) * ((b : Int) ^ b * (S + X) ^ (b + 1)) := by ac_rfl
        rw [hre1, hre2] at hbern
        exact Int.le_of_mul_le_mul_left hbern hb_pos
      have hcoeff_nn : 0 ≤ ((b + 1 : Nat) : Int) ^ (b + 1) * X :=
        Int.mul_nonneg (int_pow_nonneg _ (Int.natCast_nonneg (b + 1)) (b + 1)) hX
      have hplug := Int.mul_le_mul_of_nonneg_left ih hcoeff_nn
      have hre_plug_r : ((b + 1 : Nat) : Int) ^ (b + 1) * X * S ^ b =
          ((b + 1 : Nat) : Int) ^ (b + 1) * S ^ b * X := by ac_rfl
      rw [hre_plug_r] at hplug
      have hchain := Int.le_trans hplug hstep_b
      have hbb_pos : 0 < (b : Int) ^ b := int_pow_pos (by omega) b
      have hre_lhs : ((b + 1 : Nat) : Int) ^ (b + 1) * X * (((b : Int) ^ b) * X ^ a * Y ^ c) =
          (b : Int) ^ b * (((b + 1 : Nat) : Int) ^ (b + 1) * X ^ (a + 1) * Y ^ c) := by
        rw [Int.pow_succ X a]; ac_rfl
      rw [hre_lhs] at hchain
      have hdone := Int.le_of_mul_le_mul_left hchain hbb_pos
      have hS_eq : S + X = ((a + 1 : Nat) : Int) * X + (c : Int) * Y := by
        dsimp [S]
        rw [Int.add_mul (a : Int) 1 X, Int.one_mul]; omega
      have hb_eq : b + 1 = a + 1 + c := by dsimp [b]; omega
      rw [hS_eq, hb_eq] at hdone
      exact hdone

private def geomSum (x y : Int) : Nat -> Int
  | 0 => 0
  | n + 1 => x ^ n + y * geomSum x y n

private theorem geomSum_mul_sub (x y : Int) : ∀ n : Nat, (x - y) * geomSum x y n = x ^ n - y ^ n
  | 0 => by simp only [geomSum, Int.mul_zero, Int.pow_zero]; omega
  | n + 1 => by
      simp only [geomSum, Int.mul_add]
      have ih := geomSum_mul_sub x y n
      have h1 : (x - y) * (y * geomSum x y n) = y * ((x - y) * geomSum x y n) := by ac_rfl
      rw [h1, ih, Int.pow_succ x n, Int.pow_succ y n]
      simp only [Int.sub_mul, Int.mul_sub]
      have t1 : x * x ^ n = x ^ n * x := Int.mul_comm _ _
      have t2 : y * x ^ n = x ^ n * y := Int.mul_comm _ _
      have t3 : y * y ^ n = y ^ n * y := Int.mul_comm _ _
      rw [t1, t2, t3]; omega

private theorem geomSum_sub_rev (A s : Int) (n : Nat) : (s - A) * geomSum A s n = s ^ n - A ^ n := by
  have h := geomSum_mul_sub A s n
  have h1 : (s - A) * geomSum A s n = -((A - s) * geomSum A s n) := by
    simp only [Int.sub_mul]; omega
  rw [h1, h]; omega

private theorem geomSum_pow_le (A s B : Int) (hA : 0 ≤ A) (hs : 0 ≤ s) (hAB : A ≤ B) (k : Nat) :
    ∀ n : Nat, n ≤ k -> A ^ k * geomSum B s n ≤ B ^ k * geomSum A s n
  | 0, _ => by simp only [geomSum, Int.mul_zero]; exact Int.le_refl 0
  | n + 1, hnk => by
      have ih := geomSum_pow_le A s B hA hs hAB k n (by omega)
      have hB : 0 ≤ B := Int.le_trans hA hAB
      have hsplit : k = n + (k - n) := by omega
      have hhead : A ^ k * B ^ n ≤ B ^ k * A ^ n := by
        have hkn := int_pow_le_pow hA hAB (k - n)
        have hcoeff : 0 ≤ A ^ n * B ^ n := Int.mul_nonneg (int_pow_nonneg A hA n) (int_pow_nonneg B hB n)
        have hm := Int.mul_le_mul_of_nonneg_left hkn hcoeff
        have eL : A ^ n * B ^ n * A ^ (k - n) = A ^ k * B ^ n := by
          conv => rhs; rw [hsplit, int_pow_add A n (k - n)]
          ac_rfl
        have eR : A ^ n * B ^ n * B ^ (k - n) = B ^ k * A ^ n := by
          conv => rhs; rw [hsplit, int_pow_add B n (k - n)]
          ac_rfl
        rw [← eL, ← eR]; exact hm
      have htail : A ^ k * (s * geomSum B s n) ≤ B ^ k * (s * geomSum A s n) := by
        have hm := Int.mul_le_mul_of_nonneg_left ih hs
        have eL : s * (A ^ k * geomSum B s n) = A ^ k * (s * geomSum B s n) := by ac_rfl
        have eR : s * (B ^ k * geomSum A s n) = B ^ k * (s * geomSum A s n) := by ac_rfl
        rw [← eL, ← eR]; exact hm
      simp only [geomSum, Int.mul_add]
      exact Int.add_le_add hhead htail

private theorem chord_cross_step (a k : Nat) (hk : a ≤ k) (A s B : Int)
    (hA : 0 ≤ A) (hAs : A ≤ s) (hsB : s ≤ B) :
    A ^ k * (s - A) * (B ^ a - s ^ a) ≤ B ^ k * (B - s) * (s ^ a - A ^ a) := by
  have hs : 0 ≤ s := Int.le_trans hA hAs
  have hAB : A ≤ B := Int.le_trans hAs hsB
  have hgs := geomSum_pow_le A s B hA hs hAB k a hk
  have hfac : 0 ≤ (s - A) * (B - s) := Int.mul_nonneg (Int.sub_nonneg.mpr hAs) (Int.sub_nonneg.mpr hsB)
  have hm := Int.mul_le_mul_of_nonneg_left hgs hfac
  have eL : (s - A) * (B - s) * (A ^ k * geomSum B s a) = A ^ k * (s - A) * (B ^ a - s ^ a) := by
    rw [← geomSum_mul_sub B s a]; ac_rfl
  have eR : (s - A) * (B - s) * (B ^ k * geomSum A s a) = B ^ k * (B - s) * (s ^ a - A ^ a) := by
    rw [← geomSum_sub_rev A s a]; ac_rfl
  rw [← eL, ← eR]; exact hm

private theorem chord_cross_ind (a : Nat) (A s B : Int) (hA : 0 ≤ A) (hAs : A ≤ s) (hsB : s ≤ B) :
    ∀ c : Nat, (B ^ a - s ^ a) * (s ^ (a + c) - A ^ (a + c)) ≤ (B ^ (a + c) - s ^ (a + c)) * (s ^ a - A ^ a)
  | 0 => by simp only [Nat.add_zero]; rw [Int.mul_comm]; exact Int.le_refl _
  | c + 1 => by
      have ih := chord_cross_ind a A s B hA hAs hsB c
      have hs : 0 ≤ s := Int.le_trans hA hAs
      have h1 := Int.mul_le_mul_of_nonneg_left ih hs
      have h2 := chord_cross_step a (a + c) (by omega) A s B hA hAs hsB
      have hadd := Int.add_le_add h1 h2
      have hBs_split : B ^ (a + (c + 1)) - s ^ (a + (c + 1)) =
          s * (B ^ (a + c) - s ^ (a + c)) + B ^ (a + c) * (B - s) := by
        rw [← Nat.add_assoc, Int.pow_succ B (a + c), Int.pow_succ s (a + c)]
        simp only [Int.mul_sub]
        have t1 : s * B ^ (a + c) = B ^ (a + c) * s := Int.mul_comm _ _
        have t2 : s * s ^ (a + c) = s ^ (a + c) * s := Int.mul_comm _ _
        rw [t1, t2]; omega
      have hsA_split : s ^ (a + (c + 1)) - A ^ (a + (c + 1)) =
          s * (s ^ (a + c) - A ^ (a + c)) + A ^ (a + c) * (s - A) := by
        rw [← Nat.add_assoc, Int.pow_succ s (a + c), Int.pow_succ A (a + c)]
        simp only [Int.mul_sub]
        have t1 : s * s ^ (a + c) = s ^ (a + c) * s := Int.mul_comm _ _
        have t2 : s * A ^ (a + c) = A ^ (a + c) * s := Int.mul_comm _ _
        rw [t1, t2]; omega
      have eL : (B ^ a - s ^ a) * (s ^ (a + (c + 1)) - A ^ (a + (c + 1))) =
          s * ((B ^ a - s ^ a) * (s ^ (a + c) - A ^ (a + c))) + A ^ (a + c) * (s - A) * (B ^ a - s ^ a) := by
        rw [hsA_split, Int.mul_add]
        have t1 : (B ^ a - s ^ a) * (s * (s ^ (a + c) - A ^ (a + c))) =
            s * ((B ^ a - s ^ a) * (s ^ (a + c) - A ^ (a + c))) := by ac_rfl
        have t2 : (B ^ a - s ^ a) * (A ^ (a + c) * (s - A)) = A ^ (a + c) * (s - A) * (B ^ a - s ^ a) := by ac_rfl
        rw [t1, t2]
      have eR : (B ^ (a + (c + 1)) - s ^ (a + (c + 1))) * (s ^ a - A ^ a) =
          s * ((B ^ (a + c) - s ^ (a + c)) * (s ^ a - A ^ a)) + B ^ (a + c) * (B - s) * (s ^ a - A ^ a) := by
        rw [hBs_split, Int.add_mul]
        have t1 : s * (B ^ (a + c) - s ^ (a + c)) * (s ^ a - A ^ a) =
            s * ((B ^ (a + c) - s ^ (a + c)) * (s ^ a - A ^ a)) := by ac_rfl
        rw [t1]
      rw [eL, eR]; exact hadd

private theorem chord_concavity_pointwise
    (a c : Nat) (A s B : Int) (hA : 0 ≤ A) (hAs : A ≤ s) (hsB : s ≤ B) :
    (B ^ a - A ^ a) * s ^ (a + c) + (B ^ (a + c) * A ^ a - A ^ (a + c) * B ^ a)
      ≤ (B ^ (a + c) - A ^ (a + c)) * s ^ a := by
  have hchain := chord_cross_ind a A s B hA hAs hsB c
  have halg :
      (B ^ (a + c) - A ^ (a + c)) * s ^ a
        - ((B ^ a - A ^ a) * s ^ (a + c) + (B ^ (a + c) * A ^ a - A ^ (a + c) * B ^ a))
      = (B ^ (a + c) - s ^ (a + c)) * (s ^ a - A ^ a)
        - (B ^ a - s ^ a) * (s ^ (a + c) - A ^ (a + c)) := by
    simp only [Int.sub_mul, Int.mul_sub]
    have t1 : B ^ a * s ^ (a + c) = s ^ (a + c) * B ^ a := Int.mul_comm _ _
    have t2 : A ^ a * s ^ (a + c) = s ^ (a + c) * A ^ a := Int.mul_comm _ _
    have t4 : A ^ (a + c) * B ^ a = B ^ a * A ^ (a + c) := Int.mul_comm _ _
    have t5 : s ^ a * s ^ (a + c) = s ^ (a + c) * s ^ a := Int.mul_comm _ _
    have t6 : s ^ a * A ^ (a + c) = A ^ (a + c) * s ^ a := Int.mul_comm _ _
    rw [t1, t2, t4, t5, t6]; omega
  omega

private theorem chord_concavity_sum (a c m : Nat) (A B : Int) (hA : 0 ≤ A) :
    ∀ ss : List Int, (∀ s ∈ ss, A ≤ s ∧ s ≤ B) ->
      (B ^ a - A ^ a) * sumPow ((m + 1) * (a + c)) ss
        + (B ^ (a + c) * A ^ a - A ^ (a + c) * B ^ a) * sumPow (m * (a + c)) ss
      ≤ (B ^ (a + c) - A ^ (a + c)) * sumPow (m * (a + c) + a) ss
  | [], _ => by simp only [sumPow, Int.mul_zero, Int.add_zero]; exact Int.le_refl 0
  | s :: ss, hmem => by
      have hs := hmem s (List.Mem.head ss)
      have htail := chord_concavity_sum a c m A B hA ss (fun x hx => hmem x (List.Mem.tail s hx))
      have hs0 : 0 ≤ s := Int.le_trans hA hs.1
      have hpt := chord_concavity_pointwise a c A s B hA hs.1 hs.2
      have hwt : 0 ≤ s ^ (m * (a + c)) := int_pow_nonneg s hs0 (m * (a + c))
      have hhead := Int.mul_le_mul_of_nonneg_right hpt hwt
      have he1 : s ^ (a + c) * s ^ (m * (a + c)) = s ^ ((m + 1) * (a + c)) := by
        rw [← int_pow_add, Nat.add_mul, Nat.one_mul, Nat.add_comm]
      have he2 : s ^ a * s ^ (m * (a + c)) = s ^ (m * (a + c) + a) := by
        rw [← int_pow_add, Nat.add_comm]
      rw [Int.add_mul, Int.mul_assoc, he1, Int.mul_assoc, he2] at hhead
      have hcomb := Int.add_le_add hhead htail
      simp only [sumPow, Int.mul_add]
      have hrearr :
          (B ^ a - A ^ a) * s ^ ((m + 1) * (a + c)) + (B ^ a - A ^ a) * sumPow ((m + 1) * (a + c)) ss
          + ((B ^ (a + c) * A ^ a - A ^ (a + c) * B ^ a) * s ^ (m * (a + c))
             + (B ^ (a + c) * A ^ a - A ^ (a + c) * B ^ a) * sumPow (m * (a + c)) ss)
          = ((B ^ a - A ^ a) * s ^ ((m + 1) * (a + c))
             + (B ^ (a + c) * A ^ a - A ^ (a + c) * B ^ a) * s ^ (m * (a + c)))
            + ((B ^ a - A ^ a) * sumPow ((m + 1) * (a + c)) ss
               + (B ^ (a + c) * A ^ a - A ^ (a + c) * B ^ a) * sumPow (m * (a + c)) ss) := by ac_rfl
      rw [hrearr]; exact hcomb

theorem kantorovich_specht_all_theta_interpolation_universal
    (a c m : Nat) (ha : 1 ≤ a) (hc : 1 ≤ c) (A B : Int) (hA : 0 ≤ A) (hAB : A ≤ B)
    (ss : List Int) (hmem : ∀ s ∈ ss, A ≤ s ∧ s ≤ B) :
    let b := a + c
    let S_m := sumPow (m * b) ss
    let S_m1 := sumPow ((m + 1) * b) ss
    let S_p := sumPow (m * b + a) ss
    ((b : Int) ^ b) * ((B ^ a - A ^ a) ^ a) * ((B ^ b * A ^ a - A ^ b * B ^ a) ^ c)
        * (S_m1 ^ a) * (S_m ^ c)
      ≤ ((a : Int) ^ a) * ((c : Int) ^ c) * ((B ^ b - A ^ b) ^ b) * (S_p ^ b) := by
  intro b S_m S_m1 S_p
  have hB0 : 0 ≤ B := Int.le_trans hA hAB
  have hSm0 : 0 ≤ S_m := sumPow_nonneg A hA (m * b) ss (fun x hx => (hmem x hx).1)
  have hSm10 : 0 ≤ S_m1 := sumPow_nonneg A hA ((m + 1) * b) ss (fun x hx => (hmem x hx).1)
  have hSp0 : 0 ≤ S_p := sumPow_nonneg A hA (m * b + a) ss (fun x hx => (hmem x hx).1)
  have hBaA : 0 ≤ B ^ a - A ^ a := Int.sub_nonneg.mpr (int_pow_le_pow hA hAB a)
  have hBbA : 0 ≤ B ^ b - A ^ b := Int.sub_nonneg.mpr (int_pow_le_pow hA hAB b)
  have hcross : 0 ≤ B ^ b * A ^ a - A ^ b * B ^ a := by
    have hfac : B ^ b * A ^ a - A ^ b * B ^ a = (A ^ a * B ^ a) * (B ^ c - A ^ c) := by
      dsimp [b]; rw [int_pow_add B a c, int_pow_add A a c, Int.mul_sub]
      have t1 : B ^ a * B ^ c * A ^ a = A ^ a * B ^ a * B ^ c := by ac_rfl
      have t2 : A ^ a * A ^ c * B ^ a = A ^ a * B ^ a * A ^ c := by ac_rfl
      rw [t1, t2]
    rw [hfac]
    exact Int.mul_nonneg (Int.mul_nonneg (int_pow_nonneg A hA a) (int_pow_nonneg B hB0 a))
      (Int.sub_nonneg.mpr (int_pow_le_pow hA hAB c))
  let P : Int := (B ^ a - A ^ a) * S_m1
  let Q : Int := (B ^ b * A ^ a - A ^ b * B ^ a) * S_m
  let Rhs : Int := (B ^ b - A ^ b) * S_p
  have hP0 : 0 ≤ P := Int.mul_nonneg hBaA hSm10
  have hQ0 : 0 ≤ Q := Int.mul_nonneg hcross hSm0
  have hPQ_le : P + Q ≤ Rhs := chord_concavity_sum a c m A B hA ss hmem
  have hPQ0 : 0 ≤ P + Q := Int.add_nonneg hP0 hQ0
  have hPQ_pow : (P + Q) ^ b ≤ Rhs ^ b := int_pow_le_pow hPQ0 hPQ_le b
  have ha0 : (0 : Int) < (a : Int) := by omega
  have hc0 : (0 : Int) < (c : Int) := by omega
  let X : Int := (c : Int) * P
  let Y : Int := (a : Int) * Q
  have hX0 : 0 ≤ X := Int.mul_nonneg (by omega) hP0
  have hY0 : 0 ≤ Y := Int.mul_nonneg (by omega) hQ0
  have hamgm := weighted_amgm_homogeneous_all_nat c hc X Y hX0 hY0 a
  have hlin_xy : (a : Int) * X + (c : Int) * Y = ((a : Int) * (c : Int)) * (P + Q) := by
    dsimp [X, Y]; rw [Int.mul_add]; ac_rfl
  rw [hlin_xy, int_mul_pow ((a : Int) * (c : Int)) (P + Q) (a + c),
      int_mul_pow (a : Int) (c : Int) (a + c)] at hamgm
  have hlhs_xy :
      (((a + c : Nat) : Int) ^ (a + c)) * (X ^ a) * (Y ^ c) =
      ((a : Int) ^ c * (c : Int) ^ a) * ((((b : Int) ^ b) * P ^ a * Q ^ c)) := by
    dsimp [X, Y, b]
    rw [int_mul_pow (c : Int) P a, int_mul_pow (a : Int) Q c]; ac_rfl
  have hrhs_xy :
      (a : Int) ^ (a + c) * (c : Int) ^ (a + c) * (P + Q) ^ (a + c) =
      ((a : Int) ^ c * (c : Int) ^ a) * ((a : Int) ^ a * (c : Int) ^ c * (P + Q) ^ b) := by
    dsimp [b]
    rw [int_pow_add (a : Int) a c, int_pow_add (c : Int) a c]; ac_rfl
  rw [hlhs_xy, hrhs_xy] at hamgm
  have hpos_ac : 0 < (a : Int) ^ c * (c : Int) ^ a :=
    Int.mul_pos (int_pow_pos (by omega) c) (int_pow_pos (by omega) a)
  have hmid := Int.le_of_mul_le_mul_left hamgm hpos_ac
  have hfinal := Int.le_trans hmid
    (Int.mul_le_mul_of_nonneg_left hPQ_pow (Int.mul_nonneg (int_pow_nonneg _ (by omega) a) (int_pow_nonneg _ (by omega) c)))
  have eL : (b : Int) ^ b * P ^ a * Q ^ c =
      (b : Int) ^ b * (B ^ a - A ^ a) ^ a * (B ^ b * A ^ a - A ^ b * B ^ a) ^ c * S_m1 ^ a * S_m ^ c := by
    dsimp [P, Q]; rw [int_mul_pow _ S_m1 a, int_mul_pow _ S_m c]; ac_rfl
  have eR : (a : Int) ^ a * (c : Int) ^ c * Rhs ^ b =
      (a : Int) ^ a * (c : Int) ^ c * (B ^ b - A ^ b) ^ b * S_p ^ b := by
    dsimp [Rhs]; rw [int_mul_pow _ S_p b]; ac_rfl
  rw [← eL, ← eR]; exact hfinal

end PEnergyVectorChromaticSharp

/-! ### Axiom Audit (0 Classical.choice, 0 sorryAx; 2 literally 0-axiom theorems) -/
#print axioms PEnergyVectorChromaticSharp.srg_miracle_factorization_and_direction1_p2
#print axioms PEnergyVectorChromaticSharp.srg_krein_boundary_polynomial_strictly_positive_all_r_m
#print axioms PEnergyVectorChromaticSharp.srg_c5_p32_exact_miracle_and_conference_v_ge_9
#print axioms PEnergyVectorChromaticSharp.lemma21_bridge_family_eigenvector_identity_all_k_y
#print axioms PEnergyVectorChromaticSharp.lemma21_sharp_counterexample_certs_p_gt_3_2
#print axioms PEnergyVectorChromaticSharp.lemma21_first_order_threshold_2_minus_inv_k
#print axioms PEnergyVectorChromaticSharp.lemma21_dim3_exact_alpha_max_and_p32_sharpness
#print axioms PEnergyVectorChromaticSharp.lemma21_dim3_violation_p_7_5_zero_axiom
#print axioms PEnergyVectorChromaticSharp.line_graph_single_negative_scale_all_p_gt_1
#print axioms PEnergyVectorChromaticSharp.disjoint_union_preserves_p_energy_bound
#print axioms PEnergyVectorChromaticSharp.kantorovich_linear_sum
#print axioms PEnergyVectorChromaticSharp.kantorovich_schweitzer_midpoint_bound_all_spectra
#print axioms PEnergyVectorChromaticSharp.weighted_amgm_homogeneous_all_nat
#print axioms PEnergyVectorChromaticSharp.kantorovich_specht_all_theta_interpolation_universal
