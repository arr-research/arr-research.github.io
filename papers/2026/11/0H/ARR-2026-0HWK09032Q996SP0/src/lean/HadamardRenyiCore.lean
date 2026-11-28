/-
  HadamardRenyiCore.lean
  Standalone Lean 4.36.0 (zero Mathlib, zero sorry, zero grind, zero custom axioms)
  machine-checked algebraic kernel for Frontier F6:
  "Symmetric Renyi Entropic Uncertainty for Complex Hadamard Matrices:
   Hermite-l1 Concentration Envelopes, Mobius Symmetrization, and the
   Anomalous First-Order Phase Transition at alpha_c(N)"
  Author: Lluis Eriksson (editor@airr.science), AIRR.SCIENCE
-/

namespace HadamardRenyiCore

/-! ### Private algebraic helper lemmas -/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← heq]
    exact Int.mul_nonneg h' h'

private theorem mul_swap_mid (a b c d : Int) :
    (a * b) * (c * d) = (a * c) * (b * d) := by
  calc (a * b) * (c * d) = a * (b * (c * d)) := Int.mul_assoc _ _ _
    _ = a * (c * (b * d)) := by rw [Int.mul_left_comm b c d]
    _ = (a * c) * (b * d) := (Int.mul_assoc _ _ _).symm

private theorem sq_mul_sq (a b : Int) :
    (a * a) * (b * b) = (a * b) * (a * b) := mul_swap_mid a a b b

private theorem expand_sq_sub (a b : Int) :
    (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  omega

private theorem expand_sq_add (a b : Int) :
    (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
  omega

/-! ### 1. Exact Quartic Hermite Certificate (Lemma 2.1, alpha = 2) -/

/-- Exact Hermite quadratic majorant Q_{2,M,b}(u) for u^4 on [0, M]. -/
def hermiteQuad (M b u : Int) : Int :=
  (M * M + 2 * (b * M) + 3 * (b * b)) * (u * u)
  - 2 * b * ((M + b) * (M + b)) * u
  + (b * b) * (M * (M + 2 * b))

/-- Theorem 1: Exact quartic factorization Q_{2,M,b}(u) - u^4 = (u - b)^2 (M - u)(M + u + 2b). -/
theorem hermite_quartic_identity (M b u : Int) :
    hermiteQuad M b u - (u * u) * (u * u) =
      ((u - b) * (u - b)) * ((M - u) * (M + u + 2 * b)) := by
  unfold hermiteQuad
  have hsq : (u - b) * (u - b) = u * u - 2 * (u * b) + b * b := expand_sq_sub u b
  have hM : (M - u) * (M + u + 2 * b) = M * M + 2 * (b * M) - u * u - 2 * (u * b) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have c1 : M * u = u * M := Int.mul_comm M u
    have c2 : M * (2 * b) = 2 * (b * M) := by
      rw [Int.mul_comm M (2 * b), Int.mul_assoc 2 b M]
    have c3 : u * (2 * b) = 2 * (u * b) := by
      rw [Int.mul_comm u (2 * b), Int.mul_assoc 2 b u, Int.mul_comm b u]
    omega
  rw [hsq, hM]
  have hYY : (2 * (u * b)) * (2 * (u * b)) = 4 * ((b * b) * (u * u)) := by
    calc (2 * (u * b)) * (2 * (u * b))
        = (2 * 2) * ((u * b) * (u * b)) := mul_swap_mid 2 (u * b) 2 (u * b)
      _ = 4 * ((b * u) * (b * u)) := by rw [Int.mul_comm u b]; rfl
      _ = 4 * ((b * b) * (u * u)) := by rw [← sq_mul_sq b u]
  have hWY : ((M * M + 2 * (b * M)) + b * b) * (2 * (u * b)) =
      2 * b * ((M + b) * (M + b)) * u := by
    have hmb : (M + b) * (M + b) = (M * M + 2 * (b * M)) + b * b := by
      rw [expand_sq_add M b, Int.mul_comm M b]
    rw [← hmb]
    calc ((M + b) * (M + b)) * (2 * (u * b))
        = ((M + b) * (M + b)) * ((2 * b) * u) := by
            rw [Int.mul_comm u b, ← Int.mul_assoc 2 b u]
      _ = (((M + b) * (M + b)) * (2 * b)) * u := (Int.mul_assoc _ _ _).symm
      _ = ((2 * b) * ((M + b) * (M + b))) * u := by rw [Int.mul_comm _ (2 * b)]
  have hWZ : (M * M + 2 * (b * M)) * (b * b) = (b * b) * (M * (M + 2 * b)) := by
    have hm2 : M * (M + 2 * b) = M * M + 2 * (b * M) := by
      rw [Int.mul_add, Int.mul_comm M (2 * b), Int.mul_assoc 2 b M]
    rw [hm2, Int.mul_comm _ (b * b)]
  have hgen : ∀ (X Y Z W : Int), Y * Y = 4 * (Z * X) →
      (X - Y + Z) * (W - X - Y) = (W + 3 * Z) * X - (W + Z) * Y + W * Z - X * X := by
    intro X Y Z W hY
    rw [Int.add_mul, Int.sub_mul]
    repeat rw [Int.mul_sub]
    rw [hY]
    have c1 : X * W = W * X := Int.mul_comm X W
    have c2 : Y * W = W * Y := Int.mul_comm Y W
    have c3 : Y * X = X * Y := Int.mul_comm Y X
    have c4 : Z * W = W * Z := Int.mul_comm Z W
    have c5 : Z * Y = Y * Z := Int.mul_comm Z Y
    have c6 : (W + 3 * Z) * X = W * X + 3 * (Z * X) := by
      rw [Int.add_mul, Int.mul_assoc 3 Z X]
    have c7 : (W + Z) * Y = W * Y + Z * Y := Int.add_mul W Z Y
    rw [c1, c2, c3, c4, c5, c6, c7]
    omega
  have hRHS := hgen (u * u) (2 * (u * b)) (b * b) (M * M + 2 * (b * M)) hYY
  rw [hRHS, hWY, hWZ]

/-- Theorem 2: Nonnegativity of the quartic Hermite deficit on [0, M] for b >= 0. -/
theorem hermite_quartic_nonneg (M b u : Int) (_hM : 0 ≤ M) (hb : 0 ≤ b)
    (hu0 : 0 ≤ u) (huM : u ≤ M) :
    (u * u) * (u * u) ≤ hermiteQuad M b u := by
  have hid := hermite_quartic_identity M b u
  have hsq : 0 ≤ (u - b) * (u - b) := sq_nonneg (u - b)
  have hMu : 0 ≤ M - u := Int.sub_nonneg.mpr huM
  have hsum : 0 ≤ M + u + 2 * b := by omega
  have hprod : 0 ≤ ((u - b) * (u - b)) * ((M - u) * (M + u + 2 * b)) :=
    Int.mul_nonneg hsq (Int.mul_nonneg hMu hsum)
  omega

/-- Theorem 3: Exact equality at both u = b and u = M. -/
theorem hermite_quartic_exact_nodes (M b : Int) :
    hermiteQuad M b b = (b * b) * (b * b) ∧ hermiteQuad M b M = (M * M) * (M * M) := by
  constructor
  · have h := hermite_quartic_identity M b b
    have hz : ((b - b) * (b - b)) * ((M - b) * (M + b + 2 * b)) = 0 := by simp
    omega
  · have h := hermite_quartic_identity M b M
    have hz : ((M - b) * (M - b)) * ((M - M) * (M + M + 2 * b)) = 0 := by simp
    omega

/-! ### 2. Universal Leading-Term, Tail-Height, and Ellipse Completion Identities -/

/-- Theorem 4: Universal leading-term bound N x^2 - 2 s x y + 1 - N(1 - y^2) x^2 = (sxy - 1)^2 >= 0. -/
theorem leading_term_deficit_sq (s x y : Int) :
    ((s * s) * (x * x) - 2 * (s * x * y) + 1) - (s * s) * (1 - y * y) * (x * x) =
      (s * x * y - 1) * (s * x * y - 1) := by
  rw [expand_sq_sub (s * x * y) 1]
  rw [Int.mul_sub, Int.sub_mul]
  have h1 : (s * s) * 1 * (x * x) = (s * s) * (x * x) := by simp
  have h2 : (s * s) * (y * y) * (x * x) = (s * x * y) * (s * x * y) := by
    calc (s * s) * (y * y) * (x * x)
        = (s * s) * (x * x) * (y * y) := by
            rw [Int.mul_assoc (s * s) (y * y) (x * x), Int.mul_comm (y * y) (x * x), ← Int.mul_assoc]
      _ = ((s * x) * (s * x)) * (y * y) := by rw [sq_mul_sq s x]
      _ = (s * x * y) * (s * x * y) := sq_mul_sq (s * x) y
  have h3 : (s * x * y) * 1 = s * x * y := Int.mul_one _
  rw [h1, h2, h3]
  omega

/-- Theorem 5: Universal tail-height ceilings (cleared denominators by D > 0):
    (i) (D - y)(s x + D) >= 0 (gives b_1 <= 1/s), and (ii) D^2 - y^2 >= 0 (gives b_1 <= y/s). -/
theorem tail_height_bounds (s x y D : Int) (hs : 0 < s) (hx : 0 ≤ x)
    (hy0 : 0 ≤ y) (hyD : y ≤ D) :
    0 ≤ (D - y) * (s * x + D) ∧ 0 ≤ D * D - y * y := by
  have hDy : 0 ≤ D - y := Int.sub_nonneg.mpr hyD
  have hsx : 0 ≤ s * x := Int.mul_nonneg (Int.le_of_lt hs) hx
  have hD0 : 0 ≤ D := Int.le_trans hy0 hyD
  have hsum1 : 0 ≤ s * x + D := by omega
  have hsum2 : 0 ≤ D + y := by omega
  have hdiff : D * D - y * y = (D - y) * (D + y) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm y D]; omega
  refine ⟨Int.mul_nonneg hDy hsum1, ?_⟩
  rw [hdiff]
  exact Int.mul_nonneg hDy hsum2

/-- Theorem 6: Exact XCAP ellipse square-completion identity 2 N x^2 + N y^2 - 4 s x y = 2(s x - y)^2 + (N - 2) y^2. -/
theorem xcap_ellipse_identity (s x y : Int) :
    2 * ((s * s) * (x * x)) + (s * s) * (y * y) - 4 * (s * x * y) =
      2 * ((s * x - y) * (s * x - y)) + (s * s - 2) * (y * y) := by
  rw [expand_sq_sub (s * x) y, ← sq_mul_sq s x]
  rw [Int.mul_add, Int.mul_sub, Int.sub_mul]
  have a1 : 2 * (2 * ((s * x) * y)) = 4 * (s * x * y) := by
    rw [← Int.mul_assoc 2 2 (s * x * y)]; rfl
  rw [a1]
  omega

/-! ### 3. Exact Mobius-in-w Symmetrization Determinant & Endpoint Factorization (Theorem 3.1) -/

/-- Theorem 7: Exact Mobius-in-w determinant identity (homogenized with denominator q, u = p/q):
    D_hom (q^2 + p^2) - C_hom = -(s p - q)^2 (s^2 q^2 - 2 s p q + q^2). -/
theorem mobius_determinant_identity (s p q : Int) :
    let t := s * p - q
    (s * s) * (2 * (s * p) - q) * q * (q * q + p * p)
      - ((s * s) * (s * s) * (p * p) * (q * q) + 4 * ((s * s) * (p * p) * (q * q))
         - 4 * ((s * p) * q * (q * q)) + (q * q) * (q * q))
    = -((t * t) * ((s * s) * (q * q) - 2 * ((s * p) * q) + q * q)) := by
  dsimp only
  have hsp2 : (s * s) * (p * p) = (s * p) * (s * p) := sq_mul_sq s p
  have hL1 : (s * s) * (2 * (s * p) - q) * q * (q * q + p * p) =
      (2 * ((s * p) * q) - q * q) * ((s * s) * (q * q) + (s * p) * (s * p)) := by
    have hq : (2 * (s * p) - q) * q = 2 * ((s * p) * q) - q * q := by
      rw [Int.sub_mul, Int.mul_assoc 2 (s * p) q]
    calc (s * s) * (2 * (s * p) - q) * q * (q * q + p * p)
        = ((2 * (s * p) - q) * q) * ((s * s) * (q * q + p * p)) := by
            rw [Int.mul_assoc (s * s) (2 * (s * p) - q) q, Int.mul_comm (s * s) _, Int.mul_assoc]
      _ = (2 * ((s * p) * q) - q * q) * ((s * s) * (q * q) + (s * s) * (p * p)) := by
            rw [hq, Int.mul_add]
      _ = (2 * ((s * p) * q) - q * q) * ((s * s) * (q * q) + (s * p) * (s * p)) := by rw [hsp2]
  have hL2 : (s * s) * (s * s) * (p * p) * (q * q) = (s * s) * ((s * p) * (s * p)) * (q * q) := by
    rw [Int.mul_assoc (s * s) (s * s) (p * p), hsp2]
  rw [hL1, hL2, hsp2]
  -- Abstract over A = s*p, S = s*s, Q = q*q (using Q = q*q only in (2Aq)^2 = 4 A^2 Q)
  have hcore : ∀ (A S qv : Int),
      let Q := qv * qv
      (2 * (A * qv) - Q) * (S * Q + A * A)
        - (S * (A * A) * Q + 4 * ((A * A) * Q) - 4 * (A * qv * Q) + Q * Q)
      = -(((A - qv) * (A - qv)) * (S * Q - 2 * (A * qv) + Q)) := by
    intro A S qv
    dsimp only
    rw [expand_sq_sub A qv]
    -- Expand LHS_1
    have eL : (2 * (A * qv) - qv * qv) * (S * (qv * qv) + A * A) =
        2 * (S * (A * qv) * (qv * qv)) + 2 * ((A * A) * (A * qv))
        - S * (qv * qv) * (qv * qv) - (A * A) * (qv * qv) := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add]
      have c1 : 2 * (A * qv) * (S * (qv * qv)) = 2 * (S * (A * qv) * (qv * qv)) := by
        rw [Int.mul_assoc 2 (A * qv) (S * (qv * qv)), Int.mul_left_comm (A * qv) S (qv * qv)]
        rw [← Int.mul_assoc S (A * qv) (qv * qv)]
      have c2 : 2 * (A * qv) * (A * A) = 2 * ((A * A) * (A * qv)) := by
        rw [Int.mul_assoc 2 (A * qv) (A * A), Int.mul_comm (A * qv) (A * A)]
      have c3 : (qv * qv) * (S * (qv * qv)) = S * (qv * qv) * (qv * qv) := by
        rw [Int.mul_comm (qv * qv) (S * (qv * qv))]
      have c4 : (qv * qv) * (A * A) = (A * A) * (qv * qv) := Int.mul_comm _ _
      rw [c1, c2, c3, c4]; omega
    -- Expand RHS
    have eR : (A * A - 2 * (A * qv) + qv * qv) * (S * (qv * qv) - 2 * (A * qv) + qv * qv) =
        S * (A * A) * (qv * qv) - 2 * ((A * A) * (A * qv)) + 5 * ((A * A) * (qv * qv))
        - 2 * (S * (A * qv) * (qv * qv)) + S * (qv * qv) * (qv * qv)
        - 4 * ((A * qv) * (qv * qv)) + (qv * qv) * (qv * qv) := by
      rw [Int.add_mul, Int.sub_mul]
      repeat rw [Int.mul_add]
      repeat rw [Int.mul_sub]
      have p1 : (A * A) * (S * (qv * qv)) = S * (A * A) * (qv * qv) := by
        rw [Int.mul_left_comm (A * A) S (qv * qv), ← Int.mul_assoc S (A * A) (qv * qv)]
      have p2 : (A * A) * (2 * (A * qv)) = 2 * ((A * A) * (A * qv)) := by
        rw [Int.mul_left_comm (A * A) 2 (A * qv)]
      have p3 : 2 * (A * qv) * (S * (qv * qv)) = 2 * (S * (A * qv) * (qv * qv)) := by
        rw [Int.mul_assoc 2 (A * qv) (S * (qv * qv)), Int.mul_left_comm (A * qv) S (qv * qv)]
        rw [← Int.mul_assoc S (A * qv) (qv * qv)]
      have p4 : 2 * (A * qv) * (2 * (A * qv)) = 4 * ((A * A) * (qv * qv)) := by
        calc (2 * (A * qv)) * (2 * (A * qv))
            = (2 * 2) * ((A * qv) * (A * qv)) := mul_swap_mid 2 (A * qv) 2 (A * qv)
          _ = 4 * ((A * A) * (qv * qv)) := by rw [← sq_mul_sq A qv]; rfl
      have p5 : (qv * qv) * (S * (qv * qv)) = S * (qv * qv) * (qv * qv) := by
        rw [Int.mul_comm (qv * qv) (S * (qv * qv))]
      have p6 : (qv * qv) * (2 * (A * qv)) = 2 * ((A * qv) * (qv * qv)) := by
        rw [Int.mul_comm (qv * qv) (2 * (A * qv)), Int.mul_assoc 2 (A * qv) (qv * qv)]
      have p7 : 2 * (A * qv) * (qv * qv) = 2 * ((A * qv) * (qv * qv)) := Int.mul_assoc 2 (A * qv) (qv * qv)
      rw [p1, p2, p3, p4, p5, p6, p7]
      omega
    rw [eL, eR]
    omega
  exact hcore (s * p) (s * s) q

/-- Theorem 8: Strict negativity of the Mobius determinant on the feasible interval 1/s < p/q <= (s+1)/(2s). -/
theorem mobius_determinant_neg (s p q : Int) (hs : 1 < s) (hq : 0 < q)
    (hlo : q < s * p) (hhi : 2 * (s * p) ≤ (s + 1) * q) :
    -(((s * p - q) * (s * p - q)) * ((s * s) * (q * q) - 2 * ((s * p) * q) + q * q)) < 0 := by
  have ht_pos : 0 < s * p - q := by omega
  have ht2_pos : 0 < (s * p - q) * (s * p - q) := Int.mul_pos ht_pos ht_pos
  have h1 : 2 * (s * p) * q ≤ (s + 1) * q * q :=
    Int.mul_le_mul_of_nonneg_right hhi (Int.le_of_lt hq)
  have h1' : 2 * ((s * p) * q) ≤ (s + 1) * (q * q) := by
    rw [← Int.mul_assoc 2 (s * p) q, ← Int.mul_assoc (s + 1) q q]; exact h1
  have hsq : (s * s) * (q * q) - (s + 1) * (q * q) + q * q = (s * (s - 1)) * (q * q) := by
    have a2 : s * (s - 1) = s * s - s := by rw [Int.mul_sub, Int.mul_one]
    rw [a2, Int.sub_mul, Int.add_mul, Int.one_mul]; omega
  have hss1 : 0 < s * (s - 1) := Int.mul_pos (by omega) (by omega)
  have hfac_pos : 0 < (s * (s - 1)) * (q * q) := Int.mul_pos hss1 (Int.mul_pos hq hq)
  have hmid_pos : 0 < (s * s) * (q * q) - 2 * ((s * p) * q) + q * q := by omega
  have hprod : 0 < ((s * p - q) * (s * p - q)) * ((s * s) * (q * q) - 2 * ((s * p) * q) + q * q) :=
    Int.mul_pos ht2_pos hmid_pos
  omega

/-- Theorem 9: Exact diagonal log-derivative endpoint factorization (cleared by 4 s):
    4 s * Q(u_max) = (s - 1)^2 * ((alpha - 2) * s - 2) for u_max = (s + 1)/(2 s). -/
theorem endpoint_log_deriv_factorization (s a : Int) :
    a * (s - 1) * s * (s - 1) - (s + 1) * s * (s - 1) - (s - 2) * (s + 1) * (s - 1) =
      ((s - 1) * (s - 1)) * ((a - 2) * s - 2) := by
  have h1 : a * (s - 1) * s * (s - 1) = (a * s) * ((s - 1) * (s - 1)) := by
    calc a * (s - 1) * s * (s - 1)
        = (a * s) * (s - 1) * (s - 1) := by
            rw [Int.mul_assoc a (s - 1) s, Int.mul_comm (s - 1) s, ← Int.mul_assoc a s (s - 1)]
      _ = (a * s) * ((s - 1) * (s - 1)) := Int.mul_assoc _ _ _
  have h2 : (s + 1) * s * (s - 1) + (s - 2) * (s + 1) * (s - 1) =
      (2 * s + 2) * ((s - 1) * (s - 1)) := by
    have c1 : (s + 1) * s * (s - 1) = (s + 1) * (s * (s - 1)) := Int.mul_assoc _ _ _
    have c2 : (s - 2) * (s + 1) * (s - 1) = (s + 1) * ((s - 2) * (s - 1)) := by
      rw [Int.mul_comm (s - 2) (s + 1), Int.mul_assoc]
    rw [c1, c2, ← Int.mul_add]
    have c3 : s * (s - 1) + (s - 2) * (s - 1) = (2 * (s - 1)) * (s - 1) := by
      rw [← Int.add_mul]
      have : s + (s - 2) = 2 * (s - 1) := by omega
      rw [this]
    rw [c3]
    calc (s + 1) * (2 * (s - 1) * (s - 1))
        = ((s + 1) * 2) * ((s - 1) * (s - 1)) := by
            rw [Int.mul_assoc 2 (s - 1) (s - 1), ← Int.mul_assoc (s + 1) 2 ((s - 1) * (s - 1))]
      _ = (2 * s + 2) * ((s - 1) * (s - 1)) := by
            have : (s + 1) * 2 = 2 * s + 2 := by omega
            rw [this]
  have h3 : (a - 2) * s - 2 = a * s - (2 * s + 2) := by
    rw [Int.sub_mul]; omega
  have hR : ((s - 1) * (s - 1)) * ((a - 2) * s - 2) =
      (a * s) * ((s - 1) * (s - 1)) - (2 * s + 2) * ((s - 1) * (s - 1)) := by
    rw [h3, Int.mul_sub, Int.mul_comm ((s - 1) * (s - 1)) (a * s), Int.mul_comm ((s - 1) * (s - 1)) (2 * s + 2)]
  rw [hR]; omega

/-! ### 4. Exact v_+(N) Collision Probability, N=2 Bound, and Universal 1D Bernstein Identity (Theorem 4.1) -/

/-- Theorem 10: Exact cleared-denominator identity for S_2(v_+(N)):
    (s+1)^3 + (s-1) = s * (s^2 + 3 s + 4), giving p_0^2 + (N-1) p_1^2 = (s^2 + 3s + 4) / (4 s (s+1)). -/
theorem vplus_collision_identity (s : Int) :
    (s + 1) * (s + 1) * (s + 1) + (s - 1) = s * (s * s + 3 * s + 4) := by
  rw [expand_sq_add s 1]
  have hL : (s * s + 2 * (s * 1) + 1 * 1) * (s + 1) = s * (s * s) + 3 * (s * s) + 3 * s + 1 := by
    simp only [Int.mul_one]
    rw [Int.mul_add, Int.mul_one, Int.add_mul, Int.add_mul, Int.one_mul]
    have a1 : s * s * s = s * (s * s) := Int.mul_assoc s s s
    have a2 : 2 * s * s = 2 * (s * s) := Int.mul_assoc 2 s s
    rw [a1, a2]; omega
  have hR : s * (s * s + 3 * s + 4) = s * (s * s) + 3 * (s * s) + 4 * s := by
    rw [Int.mul_add, Int.mul_add]
    have a3 : s * (3 * s) = 3 * (s * s) := by
      rw [Int.mul_comm s (3 * s), Int.mul_assoc 3 s s]
    have a4 : s * 4 = 4 * s := Int.mul_comm s 4
    rw [a3, a4]
  rw [hL, hR]
  omega

/-- Theorem 11: Exact N = 2 collision uncertainty bound (9 - c^2 <= 9) and exact rational values at N = 4, 9, 16. -/
theorem exact_small_N_collision_values (c : Int) :
    9 - c * c ≤ 9 ∧
    (2 * 2 + 3 * 2 + 4 : Int) * 12 = 7 * (4 * 2 * (2 + 1)) ∧
    (3 * 3 + 3 * 3 + 4 : Int) * 24 = 11 * (4 * 3 * (3 + 1)) ∧
    (4 * 4 + 3 * 4 + 4 : Int) * 5 = 2 * (4 * 4 * (4 + 1)) := by
  refine ⟨?_, by decide, by decide, by decide⟩
  have h : 0 ≤ c * c := sq_nonneg c
  omega

/-- Exact Bernstein polynomial coefficients (scaled by 3) of the universal 1D Landau-Pollak identity. -/
def bernB0 (s : Int) : Int := 12 * (s * s * s) + 60 * (s * s) + 48 * s - 24
def bernB1 (s : Int) : Int := 6 * (s * s * s) + 42 * (s * s) + 40 * s - 8
def bernB2 (s : Int) : Int := 4 * (s * s * s) + 28 * (s * s) + 32 * s
def bernB3 (s : Int) : Int := 3 * (s * s * s) + 21 * (s * s) + 24 * s

/-- Theorem 12: Exact power-to-Bernstein identity for the universal 1D Landau-Pollak cubic P_s(u) on [0, 1]
    (scaled by 3 for exact integer arithmetic, homogenized by denominator d > 0 with u = k/d, v = d - k). -/
theorem landau_pollak_bernstein_identity (s k d : Int) :
    let v := d - k
    let a0 := 4 * (s * s * s) + 20 * (s * s) + 16 * s - 8
    let a1 := -6 * (s * s * s) - 18 * (s * s) - 8 * s + 16
    let a2 := 4 * (s * s * s) + 4 * (s * s) - 8
    let a3 := -(s * s * s) + s * s
    3 * (a0 * (d * d * d) + a1 * (k * d * d) + a2 * (k * k * d) + a3 * (k * k * k)) =
      bernB0 s * (v * v * v)
      + 3 * bernB1 s * (k * v * v)
      + 3 * bernB2 s * (k * k * v)
      + bernB3 s * (k * k * k) := by
  dsimp only
  unfold bernB0 bernB1 bernB2 bernB3
  have hgen : ∀ (A0 A1 A2 A3 : Int),
      3 * (A0 * (d * d * d) + A1 * (k * d * d) + A2 * (k * k * d) + A3 * (k * k * k)) =
        (3 * A0) * ((d - k) * (d - k) * (d - k))
        + 3 * (3 * A0 + A1) * (k * (d - k) * (d - k))
        + 3 * (3 * A0 + 2 * A1 + A2) * (k * k * (d - k))
        + (3 * (A0 + A1 + A2 + A3)) * (k * k * k) := by
    intro A0 A1 A2 A3
    have hdk2 : (d - k) * (d - k) = d * d - 2 * (k * d) + k * k := by
      rw [expand_sq_sub d k, Int.mul_comm d k]
    have hdk3 : (d - k) * (d - k) * (d - k) =
        d * d * d - 3 * (k * d * d) + 3 * (k * k * d) - k * k * k := by
      rw [hdk2, Int.mul_sub, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
      have c1 : 2 * (k * d) * d = 2 * (k * d * d) := Int.mul_assoc 2 (k * d) d
      have c2 : d * d * k = k * d * d := by
        rw [Int.mul_comm (d * d) k, ← Int.mul_assoc k d d]
      have c3 : 2 * (k * d) * k = 2 * (k * k * d) := by
        rw [Int.mul_assoc 2 (k * d) k, Int.mul_assoc k d k, Int.mul_comm d k, ← Int.mul_assoc k k d]
      rw [c1, c2, c3]; omega
    have hkdk2 : k * (d - k) * (d - k) = k * d * d - 2 * (k * k * d) + k * k * k := by
      rw [Int.mul_assoc k (d - k) (d - k), hdk2, Int.mul_add, Int.mul_sub]
      have c1 : k * (d * d) = k * d * d := (Int.mul_assoc k d d).symm
      have c2 : k * (2 * (k * d)) = 2 * (k * k * d) := by
        rw [Int.mul_left_comm k 2 (k * d), ← Int.mul_assoc k k d]
      have c3 : k * (k * k) = k * k * k := (Int.mul_assoc k k k).symm
      rw [c1, c2, c3]
    have hk2dk : k * k * (d - k) = k * k * d - k * k * k := Int.mul_sub (k * k) d k
    rw [hdk3, hkdk2, hk2dk]
    have r1 : (3 * A0) * (d * d * d - 3 * (k * d * d) + 3 * (k * k * d) - k * k * k) =
        3 * (A0 * (d * d * d)) - 9 * (A0 * (k * d * d)) + 9 * (A0 * (k * k * d)) - 3 * (A0 * (k * k * k)) := by
      simp only [Int.mul_add, Int.mul_sub]
      have p1 : (3 * A0) * (d * d * d) = 3 * (A0 * (d * d * d)) := Int.mul_assoc 3 A0 _
      have p2 : (3 * A0) * (3 * (k * d * d)) = 9 * (A0 * (k * d * d)) := by
        calc (3 * A0) * (3 * (k * d * d)) = (3 * 3) * (A0 * (k * d * d)) := mul_swap_mid 3 A0 3 _
          _ = 9 * (A0 * (k * d * d)) := rfl
      have p3 : (3 * A0) * (3 * (k * k * d)) = 9 * (A0 * (k * k * d)) := by
        calc (3 * A0) * (3 * (k * k * d)) = (3 * 3) * (A0 * (k * k * d)) := mul_swap_mid 3 A0 3 _
          _ = 9 * (A0 * (k * k * d)) := rfl
      have p4 : (3 * A0) * (k * k * k) = 3 * (A0 * (k * k * k)) := Int.mul_assoc 3 A0 _
      rw [p1, p2, p3, p4]
    have r2 : 3 * (3 * A0 + A1) * (k * d * d - 2 * (k * k * d) + k * k * k) =
        9 * (A0 * (k * d * d)) + 3 * (A1 * (k * d * d))
        - 18 * (A0 * (k * k * d)) - 6 * (A1 * (k * k * d))
        + 9 * (A0 * (k * k * k)) + 3 * (A1 * (k * k * k)) := by
      have hc : 3 * (3 * A0 + A1) = 9 * A0 + 3 * A1 := by
        rw [Int.mul_add, ← Int.mul_assoc 3 3 A0]; rfl
      rw [hc]
      simp only [Int.mul_add, Int.mul_sub, Int.add_mul]
      have q1 : (9 * A0) * (k * d * d) = 9 * (A0 * (k * d * d)) := Int.mul_assoc 9 A0 _
      have q2 : (3 * A1) * (k * d * d) = 3 * (A1 * (k * d * d)) := Int.mul_assoc 3 A1 _
      have q3 : (9 * A0) * (2 * (k * k * d)) = 18 * (A0 * (k * k * d)) := by
        calc (9 * A0) * (2 * (k * k * d)) = (9 * 2) * (A0 * (k * k * d)) := mul_swap_mid 9 A0 2 _
          _ = 18 * (A0 * (k * k * d)) := rfl
      have q4 : (3 * A1) * (2 * (k * k * d)) = 6 * (A1 * (k * k * d)) := by
        calc (3 * A1) * (2 * (k * k * d)) = (3 * 2) * (A1 * (k * k * d)) := mul_swap_mid 3 A1 2 _
          _ = 6 * (A1 * (k * k * d)) := rfl
      have q5 : (9 * A0) * (k * k * k) = 9 * (A0 * (k * k * k)) := Int.mul_assoc 9 A0 _
      have q6 : (3 * A1) * (k * k * k) = 3 * (A1 * (k * k * k)) := Int.mul_assoc 3 A1 _
      rw [q1, q2, q3, q4, q5, q6]; omega
    have r3 : 3 * (3 * A0 + 2 * A1 + A2) * (k * k * d - k * k * k) =
        9 * (A0 * (k * k * d)) + 6 * (A1 * (k * k * d)) + 3 * (A2 * (k * k * d))
        - 9 * (A0 * (k * k * k)) - 6 * (A1 * (k * k * k)) - 3 * (A2 * (k * k * k)) := by
      have hc : 3 * (3 * A0 + 2 * A1 + A2) = 9 * A0 + 6 * A1 + 3 * A2 := by
        rw [Int.mul_add, Int.mul_add, ← Int.mul_assoc 3 3 A0, ← Int.mul_assoc 3 2 A1]; rfl
      rw [hc, Int.mul_sub]
      repeat rw [Int.add_mul]
      have s1 : (9 * A0) * (k * k * d) = 9 * (A0 * (k * k * d)) := Int.mul_assoc 9 A0 _
      have s2 : (6 * A1) * (k * k * d) = 6 * (A1 * (k * k * d)) := Int.mul_assoc 6 A1 _
      have s3 : (3 * A2) * (k * k * d) = 3 * (A2 * (k * k * d)) := Int.mul_assoc 3 A2 _
      have s4 : (9 * A0) * (k * k * k) = 9 * (A0 * (k * k * k)) := Int.mul_assoc 9 A0 _
      have s5 : (6 * A1) * (k * k * k) = 6 * (A1 * (k * k * k)) := Int.mul_assoc 6 A1 _
      have s6 : (3 * A2) * (k * k * k) = 3 * (A2 * (k * k * k)) := Int.mul_assoc 3 A2 _
      rw [s1, s2, s3, s4, s5, s6]; omega
    have r4 : (3 * (A0 + A1 + A2 + A3)) * (k * k * k) =
        3 * (A0 * (k * k * k)) + 3 * (A1 * (k * k * k)) + 3 * (A2 * (k * k * k)) + 3 * (A3 * (k * k * k)) := by
      repeat rw [Int.mul_add]
      repeat rw [Int.add_mul]
      rw [Int.mul_assoc 3 A0 _, Int.mul_assoc 3 A1 _, Int.mul_assoc 3 A2 _, Int.mul_assoc 3 A3 _]
    rw [r1, r2, r3, r4]
    repeat rw [Int.mul_add]
    omega
  have hinst := hgen (4 * (s * s * s) + 20 * (s * s) + 16 * s - 8)
                     (-6 * (s * s * s) - 18 * (s * s) - 8 * s + 16)
                     (4 * (s * s * s) + 4 * (s * s) - 8)
                     (-(s * s * s) + s * s)
  have hb2 : 3 * (4 * (s * s * s) + 20 * (s * s) + 16 * s - 8) +
      2 * (-6 * (s * s * s) - 18 * (s * s) - 8 * s + 16) +
      (4 * (s * s * s) + 4 * (s * s) - 8) =
      4 * (s * s * s) + 28 * (s * s) + 32 * s := by omega
  have hb1 : 3 * (4 * (s * s * s) + 20 * (s * s) + 16 * s - 8) +
      (-6 * (s * s * s) - 18 * (s * s) - 8 * s + 16) =
      6 * (s * s * s) + 42 * (s * s) + 40 * s - 8 := by omega
  have hb0 : 3 * (4 * (s * s * s) + 20 * (s * s) + 16 * s - 8) =
      12 * (s * s * s) + 60 * (s * s) + 48 * s - 24 := by omega
  have hb3 : 3 * ((4 * (s * s * s) + 20 * (s * s) + 16 * s - 8) +
      (-6 * (s * s * s) - 18 * (s * s) - 8 * s + 16) +
      (4 * (s * s * s) + 4 * (s * s) - 8) + (-(s * s * s) + s * s)) =
      3 * (s * s * s) + 21 * (s * s) + 24 * s := by omega
  rw [hb2, hb1, hb0, hb3] at hinst
  exact hinst

/-- Theorem 13: Strict positivity of all four Bernstein coefficients for every s >= 1,
    hence nonnegativity of the 1D Landau-Pollak deficit for all s >= 1 and 0 <= k <= d. -/
theorem landau_pollak_bernstein_pos (s k d : Int) (hs : 1 ≤ s) (hk0 : 0 ≤ k) (hkd : k ≤ d) :
    0 < bernB0 s ∧ 0 < bernB1 s ∧ 0 < bernB2 s ∧ 0 < bernB3 s ∧
    0 ≤ bernB0 s * ((d - k) * (d - k) * (d - k))
      + 3 * bernB1 s * (k * (d - k) * (d - k))
      + 3 * bernB2 s * (k * k * (d - k))
      + bernB3 s * (k * k * k) := by
  have hs0 : 0 ≤ s := by omega
  have hs2 : 1 ≤ s * s := by
    have : 1 * 1 ≤ s * s := Int.mul_le_mul hs hs (by omega) hs0
    omega
  have hs3 : 1 ≤ s * s * s := by
    have : 1 * 1 ≤ (s * s) * s := Int.mul_le_mul hs2 hs (by omega) (by omega)
    omega
  have h0 : 0 < bernB0 s := by unfold bernB0; omega
  have h1 : 0 < bernB1 s := by unfold bernB1; omega
  have h2 : 0 < bernB2 s := by unfold bernB2; omega
  have h3 : 0 < bernB3 s := by unfold bernB3; omega
  have hv : 0 ≤ d - k := Int.sub_nonneg.mpr hkd
  have t0 : 0 ≤ bernB0 s * ((d - k) * (d - k) * (d - k)) :=
    Int.mul_nonneg (Int.le_of_lt h0) (Int.mul_nonneg (Int.mul_nonneg hv hv) hv)
  have t1 : 0 ≤ 3 * bernB1 s * (k * (d - k) * (d - k)) :=
    Int.mul_nonneg (by omega) (Int.mul_nonneg (Int.mul_nonneg hk0 hv) hv)
  have t2 : 0 ≤ 3 * bernB2 s * (k * k * (d - k)) :=
    Int.mul_nonneg (by omega) (Int.mul_nonneg (Int.mul_nonneg hk0 hk0) hv)
  have t3 : 0 ≤ bernB3 s * (k * k * k) :=
    Int.mul_nonneg (Int.le_of_lt h3) (Int.mul_nonneg (Int.mul_nonneg hk0 hk0) hk0)
  exact ⟨h0, h1, h2, h3, by omega⟩

/-! ### 5. Double-Root Cancellation & Rational Decoupling Weight Positivity (Theorems 5.1 & 6.1) -/

/-- Theorem 14: Exact double-root cancellation (D^2 + X^2) - 2 D X = (D - X)^2 >= 0,
    driving the anomalous 1/(log N)^2 critical scaling at alpha -> 1^+. -/
theorem double_root_cancellation (X D : Int) :
    (D * D + X * X) - 2 * (D * X) = (D - X) * (D - X) ∧ 0 ≤ (D * D + X * X) - 2 * (D * X) := by
  have hid : (D * D + X * X) - 2 * (D * X) = (D - X) * (D - X) := by
    rw [expand_sq_sub D X]; omega
  refine ⟨hid, ?_⟩
  rw [hid]
  exact sq_nonneg (D - X)

/-- Theorem 15: Exact global strict positivity of the degree-2 rational decoupling denominator
    8 q^2 (D^2 - (a/q) t D + 2 t^2) = (4 q t - a D)^2 + (8 q^2 - a^2) D^2 > 0 whenever a^2 < 8 q^2. -/
theorem rational_weight_denom_pos (a q t D : Int) (_hq : 0 < q) (hD : 0 < D)
    (ha : a * a < 8 * (q * q)) :
    0 < 8 * ((q * q) * (D * D)) - 8 * ((a * D) * (q * t)) + 16 * ((q * q) * (t * t)) := by
  have hsq : (4 * (q * t) - a * D) * (4 * (q * t) - a * D) =
      16 * ((q * q) * (t * t)) - 8 * ((a * D) * (q * t)) + (a * a) * (D * D) := by
    rw [expand_sq_sub (4 * (q * t)) (a * D)]
    have c1 : (4 * (q * t)) * (4 * (q * t)) = 16 * ((q * q) * (t * t)) := by
      calc (4 * (q * t)) * (4 * (q * t))
          = (4 * 4) * ((q * t) * (q * t)) := mul_swap_mid 4 (q * t) 4 (q * t)
        _ = 16 * ((q * q) * (t * t)) := by rw [← sq_mul_sq q t]; rfl
    have c2 : 2 * (4 * (q * t) * (a * D)) = 8 * ((a * D) * (q * t)) := by
      rw [Int.mul_assoc 4 (q * t) (a * D), ← Int.mul_assoc 2 4 _, Int.mul_comm (q * t) (a * D)]
      rfl
    have c3 : (a * D) * (a * D) = (a * a) * (D * D) := (sq_mul_sq a D).symm
    rw [c1, c2, c3]
  have h1 : 0 ≤ (4 * (q * t) - a * D) * (4 * (q * t) - a * D) := sq_nonneg _
  have h2 : 0 < (8 * (q * q) - a * a) * (D * D) :=
    Int.mul_pos (by omega) (Int.mul_pos hD hD)
  rw [Int.sub_mul, Int.mul_assoc 8 (q * q) (D * D)] at h2
  omega

end HadamardRenyiCore
