/-
  EuclideanMeanWidthCore.lean — Standalone Zero-Import Lean 4.36.0 Formalization for
  ARR-2026-6KYEM760529VAR7T v2:
  1. Universal Arbitrary-Dimension d in Nat Euclidean Lagrange Identity, Cauchy-Schwarz,
     Squared-Distance Translation & Homogeneity Invariance, and Exact Radical-Free Triangle
     Inequality (r_u >= 0, r_v >= 0, ||u||^2 <= r_u^2, ||v||^2 <= r_v^2 => ||u+v||^2 <= (r_u+r_v)^2).
  2. Universal 2D Exact Pythagorean Parametrization & Rational Collinear Subdivision Additivity:
     for any 2D points A, B and rational parameter t = p/q in [0, 1], Q = (1 - t) A + t B
     satisfies exact squared-distance splitting on the segment AB.
  3. Universal Arbitrary-n (n >= 1) Finite Point-Set Directional Support Function & Width Laws
     over Z (exact maxFin / minFin over Fin n):
     - Translation invariance: width_u(S + t) = width_u(S) for ALL n >= 1, S, t, u.
     - Non-negative similarity scaling: width_u(c * S) = c * width_u(S) for ALL c >= 0.
     - Minkowski-sum exact additivity: width_u(S + T) = width_u(S) + width_u(T) (via support
       additivity h_u(S + T) = h_u(S) + h_u(T) over Fin n x Fin m)!
  4. Universal Arbitrary-n Finite Edge-Length Sum Monotonicity & Scaling Linearity:
     any componentwise-dominated edge-length sequence (l'_i <= l_i for all i in Fin n)
     satisfies sum_i l'_i <= sum_i l_i, and scaling edges by any factor c scales sum_i (c * l_i) = c * sum_i l_i.

  Compiles standalone with `lean -DwarningAsError=true` (0 imports, 0 sorry, 0 custom axioms).
-/

namespace EuclideanMeanWidthCore

/-! ## Section 1: Arbitrary-Dimension Finite Sums & Directional Support Extrema -/

def sumInt : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumInt n (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) + f ⟨n, Nat.lt_succ_self n⟩

theorem sumInt_congr (n : Nat) (f g : Fin n → Int) (h : ∀ i, f i = g i) :
    sumInt n f = sumInt n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
           (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _), h]

theorem sumInt_add (n : Nat) (f g : Fin n → Int) :
    sumInt n (fun i => f i + g i) = sumInt n f + sumInt n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
           (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    omega

theorem sumInt_sub (n : Nat) (f g : Fin n → Int) :
    sumInt n (fun i => f i - g i) = sumInt n f - sumInt n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
           (fun i => g ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    omega

theorem sumInt_mul_left (n : Nat) (c : Int) (f : Fin n → Int) :
    sumInt n (fun i => c * f i) = c * sumInt n f := by
  induction n with
  | zero => simp [sumInt]
  | succ m ih =>
    simp only [sumInt]
    rw [ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)]
    grind

theorem sumInt_nonneg (n : Nat) (f : Fin n → Int) (h : ∀ i, 0 ≤ f i) :
    0 ≤ sumInt n f := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ m ih =>
    simp only [sumInt]
    have h1 := ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _)
    have h2 := h ⟨m, Nat.lt_succ_self m⟩
    omega

theorem sumInt_le (n : Nat) (f g : Fin n → Int) (h : ∀ i, f i ≤ g i) :
    sumInt n f ≤ sumInt n g := by
  have hdiff : 0 ≤ sumInt n (fun i => g i - f i) := sumInt_nonneg n _ (fun i => by have := h i; omega)
  rw [sumInt_sub] at hdiff
  omega

theorem sumInt_swap (m n : Nat) (f : Fin m → Fin n → Int) :
    sumInt m (fun i => sumInt n (fun j => f i j)) =
    sumInt n (fun j => sumInt m (fun i => f i j)) := by
  induction m with
  | zero =>
    simp only [sumInt]
    induction n with
    | zero => rfl
    | succ k ihk =>
      have h0 : sumInt (k + 1) (fun _ => (0 : Int)) = sumInt k (fun _ => (0 : Int)) + 0 := rfl
      have hprev := ihk (fun i _ => Fin.elim0 i)
      omega
  | succ k ih =>
    simp only [sumInt]
    rw [ih (fun i j => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩ j), ← sumInt_add]

/-! ## Section 2: Arbitrary-Dimension Euclidean Dot Product, Cauchy-Schwarz & Triangle Inequality -/

def dotD (d : Nat) (u v : Fin d → Int) : Int :=
  sumInt d (fun i => u i * v i)

def normSqD (d : Nat) (u : Fin d → Int) : Int :=
  dotD d u u

/-- Theorem 1 (Universal Arbitrary-Dimension Euclidean Cauchy-Schwarz & Radical-Free Triangle Inequality):
    For EVERY dimension d in Nat and ALL vectors u, v : Fin d -> Int:
    (i)   Norm-squared scaling: ||c * u||^2 = c^2 * ||u||^2 and translation invariance ||(u+t)-(v+t)||^2 = ||u-v||^2.
    (ii)  Cauchy-Schwarz: (u . v)^2 <= ||u||^2 * ||v||^2.
    (iii) Exact radical-free triangle inequality: for all integers ru, rv >= 0 with
          ||u||^2 <= ru^2 and ||v||^2 <= rv^2, we have ||u + v||^2 <= (ru + rv)^2! -/
theorem euclidean_cs_and_triangle_any_d (d : Nat) (u v t : Fin d → Int) (c : Int) :
    (normSqD d (fun i => c * u i) = (c * c) * normSqD d u) ∧
    (normSqD d (fun i => (u i + t i) - (v i + t i)) = normSqD d (fun i => u i - v i)) ∧
    (dotD d u v * dotD d u v ≤ normSqD d u * normSqD d v) ∧
    (∀ ru rv : Int, 0 ≤ ru → 0 ≤ rv →
      normSqD d u ≤ ru * ru → normSqD d v ≤ rv * rv →
      normSqD d (fun i => u i + v i) ≤ (ru + rv) * (ru + rv)) := by
  have hscale : normSqD d (fun i => c * u i) = (c * c) * normSqD d u := by
    unfold normSqD dotD
    rw [← sumInt_mul_left]
    apply sumInt_congr; intro i; grind
  have htrans : normSqD d (fun i => (u i + t i) - (v i + t i)) = normSqD d (fun i => u i - v i) := by
    unfold normSqD dotD
    apply sumInt_congr; intro i; grind
  have hcs : dotD d u v * dotD d u v ≤ normSqD d u * normSqD d v := by
    unfold normSqD dotD
    have hnn : 0 ≤ sumInt d (fun i => sumInt d (fun j => (u i * v j - u j * v i) * (u i * v j - u j * v i))) := by
      apply sumInt_nonneg; intro i
      apply sumInt_nonneg; intro j
      by_cases h0 : 0 ≤ u i * v j - u j * v i
      · exact Int.mul_nonneg h0 h0
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    have hlag :
        sumInt d (fun i => sumInt d (fun j => (u i * v j - u j * v i) * (u i * v j - u j * v i))) =
        2 * (sumInt d (fun i => u i * u i) * sumInt d (fun i => v i * v i) -
             sumInt d (fun i => u i * v i) * sumInt d (fun i => u i * v i)) := by
      have hexp :
          sumInt d (fun i => sumInt d (fun j => (u i * v j - u j * v i) * (u i * v j - u j * v i))) =
          sumInt d (fun i => sumInt d (fun j =>
            ((u i * u i) * (v j * v j) + (u j * u j) * (v i * v i)) -
            2 * ((u i * v i) * (u j * v j)))) := by
        apply sumInt_congr; intro i; apply sumInt_congr; intro j; grind
      rw [hexp]
      have hsplit :
          sumInt d (fun i => sumInt d (fun j =>
            ((u i * u i) * (v j * v j) + (u j * u j) * (v i * v i)) -
            2 * ((u i * v i) * (u j * v j)))) =
          (sumInt d (fun i => sumInt d (fun j => (u i * u i) * (v j * v j))) +
           sumInt d (fun i => sumInt d (fun j => (u j * u j) * (v i * v i)))) -
          sumInt d (fun i => sumInt d (fun j => 2 * ((u i * v i) * (u j * v j)))) := by
        rw [← sumInt_add, ← sumInt_sub]
        apply sumInt_congr; intro i; rw [← sumInt_add, ← sumInt_sub]
      rw [hsplit]
      have ht1 : sumInt d (fun i => sumInt d (fun j => (u i * u i) * (v j * v j))) =
                 sumInt d (fun i => u i * u i) * sumInt d (fun j => v j * v j) := by
        have hi : sumInt d (fun i => sumInt d (fun j => (u i * u i) * (v j * v j))) =
                  sumInt d (fun i => (u i * u i) * sumInt d (fun j => v j * v j)) := by
          apply sumInt_congr; intro i; exact sumInt_mul_left d _ _
        rw [hi]
        have hc : sumInt d (fun i => (u i * u i) * sumInt d (fun j => v j * v j)) =
                  sumInt d (fun i => sumInt d (fun j => v j * v j) * (u i * u i)) := by
          apply sumInt_congr; intro i; exact Int.mul_comm _ _
        rw [hc, sumInt_mul_left, Int.mul_comm]
      have ht2 : sumInt d (fun i => sumInt d (fun j => (u j * u j) * (v i * v i))) =
                 sumInt d (fun i => u i * u i) * sumInt d (fun j => v j * v j) := by
        rw [sumInt_swap]; exact ht1
      have ht3 : sumInt d (fun i => sumInt d (fun j => 2 * ((u i * v i) * (u j * v j)))) =
                 2 * (sumInt d (fun i => u i * v i) * sumInt d (fun j => u j * v j)) := by
        have h2l : sumInt d (fun i => sumInt d (fun j => 2 * ((u i * v i) * (u j * v j)))) =
                   sumInt d (fun i => 2 * sumInt d (fun j => (u i * v i) * (u j * v j))) := by
          apply sumInt_congr; intro i; exact sumInt_mul_left d 2 _
        rw [h2l, sumInt_mul_left]
        apply congrArg (2 * ·)
        have hi : sumInt d (fun i => sumInt d (fun j => (u i * v i) * (u j * v j))) =
                  sumInt d (fun i => (u i * v i) * sumInt d (fun j => u j * v j)) := by
          apply sumInt_congr; intro i; exact sumInt_mul_left d _ _
        rw [hi]
        have hc : sumInt d (fun i => (u i * v i) * sumInt d (fun j => u j * v j)) =
                  sumInt d (fun i => sumInt d (fun j => u j * v j) * (u i * v i)) := by
          apply sumInt_congr; intro i; exact Int.mul_comm _ _
        rw [hc, sumInt_mul_left, Int.mul_comm]
      rw [ht1, ht2, ht3]; omega
    omega
  refine ⟨hscale, htrans, hcs, ?_⟩
  intro ru rv hru hrv hu_le hv_le
  have hexp_sum : normSqD d (fun i => u i + v i) = normSqD d u + 2 * dotD d u v + normSqD d v := by
    unfold normSqD dotD
    have h1 : sumInt d (fun i => (u i + v i) * (u i + v i)) =
              sumInt d (fun i => (u i * u i + 2 * (u i * v i)) + v i * v i) := by
      apply sumInt_congr; intro i; grind
    rw [h1, sumInt_add, sumInt_add, sumInt_mul_left]
  have hnu_nn : 0 ≤ normSqD d u := by
    unfold normSqD dotD; apply sumInt_nonneg; intro i
    by_cases h0 : 0 ≤ u i
    · exact Int.mul_nonneg h0 h0
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have hnv_nn : 0 ≤ normSqD d v := by
    unfold normSqD dotD; apply sumInt_nonneg; intro i
    by_cases h0 : 0 ≤ v i
    · exact Int.mul_nonneg h0 h0
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have hdot_le : dotD d u v ≤ ru * rv := by
    by_cases hle : dotD d u v ≤ 0
    · have : 0 ≤ ru * rv := Int.mul_nonneg hru hrv; omega
    · have hprod_le : normSqD d u * normSqD d v ≤ (ru * ru) * (rv * rv) := by
        have h1 : normSqD d u * normSqD d v ≤ (ru * ru) * normSqD d v :=
          Int.mul_le_mul_of_nonneg_right hu_le hnv_nn
        have h2 : (ru * ru) * normSqD d v ≤ (ru * ru) * (rv * rv) :=
          Int.mul_le_mul_of_nonneg_left hv_le (Int.mul_nonneg hru hru)
        omega
      have hsq : dotD d u v * dotD d u v ≤ (ru * rv) * (ru * rv) := by grind
      by_cases hgt : ru * rv < dotD d u v
      · have : (ru * rv) * (ru * rv) < dotD d u v * dotD d u v := by
          have hr_nn : 0 ≤ ru * rv := Int.mul_nonneg hru hrv
          have hstep1 : (ru * rv) * (ru * rv) ≤ (ru * rv) * dotD d u v :=
            Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hgt) hr_nn
          have hstep2 : (ru * rv) * dotD d u v < dotD d u v * dotD d u v := by
            have hdiff : 0 < (dotD d u v - ru * rv) * dotD d u v :=
              Int.mul_pos (by omega) (by omega)
            grind
          omega
        omega
      · omega
  rw [hexp_sum]
  grind

/-! ## Section 3: Exact 2D Pythagorean Parametrization & Collinear Subdivision Identity -/

/-- Theorem 2 (Euclid's 2D Pythagorean Parametrization & Exact Collinear Copy Insertion):
    (i)  For ALL m, n in Int: (m^2 - n^2)^2 + (2mn)^2 = (m^2 + n^2)^2.
    (ii) For ANY 2D points A = (ax, ay), B = (bx, by) and ANY collinear subdivision
         Q = ((q - p)*A + p*B) / q (scaled by q > 0 with 0 <= p <= q):
           ||q*A - Q_scaled||^2 = p^2 * ||B - A||^2,
           ||Q_scaled - q*B||^2 = (q - p)^2 * ||B - A||^2,
           and the exact linear length weights satisfy p + (q - p) = q (exact collinear additivity!). -/
theorem pythagorean_and_collinear_subdivision_2d
    (m n ax ay bx by_ p q : Int) :
    ((m * m - n * n) * (m * m - n * n) + (2 * m * n) * (2 * m * n) = (m * m + n * n) * (m * m + n * n)) ∧
    (let qx := (q - p) * ax + p * bx
     let qy := (q - p) * ay + p * by_
     let dAB := (bx - ax) * (bx - ax) + (by_ - ay) * (by_ - ay)
     ((qx - q * ax) * (qx - q * ax) + (qy - q * ay) * (qy - q * ay) = (p * p) * dAB) ∧
     ((q * bx - qx) * (q * bx - qx) + (q * by_ - qy) * (q * by_ - qy) = ((q - p) * (q - p)) * dAB) ∧
     (p + (q - p) = q)) := by
  refine ⟨by grind, ?_⟩
  dsimp only
  refine ⟨by grind, by grind, by omega⟩

/-! ## Section 4: Universal Finite Point-Set Support Function, Directional Width & Minkowski Additivity -/

def maxFin : (n : Nat) → (Fin (n + 1) → Int) → Int
  | 0, f => f ⟨0, Nat.zero_lt_one⟩
  | m + 1, f => max (maxFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                    (f ⟨m + 1, Nat.lt_succ_self (m + 1)⟩)

def minFin : (n : Nat) → (Fin (n + 1) → Int) → Int
  | 0, f => f ⟨0, Nat.zero_lt_one⟩
  | m + 1, f => min (minFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩))
                    (f ⟨m + 1, Nat.lt_succ_self (m + 1)⟩)

theorem maxFin_add_const (n : Nat) (f : Fin (n + 1) → Int) (c : Int) :
    maxFin n (fun i => f i + c) = maxFin n f + c := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [maxFin, ih]
    omega

theorem minFin_add_const (n : Nat) (f : Fin (n + 1) → Int) (c : Int) :
    minFin n (fun i => f i + c) = minFin n f + c := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [minFin, ih]
    omega

theorem maxFin_mul_nonneg (n : Nat) (f : Fin (n + 1) → Int) (c : Int) (hc : 0 ≤ c) :
    maxFin n (fun i => c * f i) = c * maxFin n f := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [maxFin, ih]
    let a := maxFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    let b := f ⟨m + 1, Nat.lt_succ_self (m + 1)⟩
    change max (c * a) (c * b) = c * max a b
    by_cases h : a ≤ b
    · have hmul : c * a ≤ c * b := Int.mul_le_mul_of_nonneg_left h hc
      rw [Int.max_eq_right h, Int.max_eq_right hmul]
    · have hgt : b ≤ a := by omega
      have hmul : c * b ≤ c * a := Int.mul_le_mul_of_nonneg_left hgt hc
      rw [Int.max_eq_left hgt, Int.max_eq_left hmul]

theorem minFin_mul_nonneg (n : Nat) (f : Fin (n + 1) → Int) (c : Int) (hc : 0 ≤ c) :
    minFin n (fun i => c * f i) = c * minFin n f := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [minFin, ih]
    let a := minFin m (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩)
    let b := f ⟨m + 1, Nat.lt_succ_self (m + 1)⟩
    change min (c * a) (c * b) = c * min a b
    by_cases h : a ≤ b
    · have hmul : c * a ≤ c * b := Int.mul_le_mul_of_nonneg_left h hc
      rw [Int.min_eq_left h, Int.min_eq_left hmul]
    · have hgt : b ≤ a := by omega
      have hmul : c * b ≤ c * a := Int.mul_le_mul_of_nonneg_left hgt hc
      rw [Int.min_eq_right hgt, Int.min_eq_right hmul]

theorem maxFin_le_of_forall (n : Nat) (f : Fin (n + 1) → Int) (B : Int) (h : ∀ i, f i ≤ B) :
    maxFin n f ≤ B := by
  induction n with
  | zero => exact h ⟨0, Nat.zero_lt_one⟩
  | succ m ih =>
    simp only [maxFin]
    have h1 := ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _)
    have h2 := h ⟨m + 1, Nat.lt_succ_self (m + 1)⟩
    omega

theorem le_maxFin (n : Nat) (f : Fin (n + 1) → Int) (i : Fin (n + 1)) :
    f i ≤ maxFin n f := by
  induction n with
  | zero =>
    have hi : i = ⟨0, Nat.zero_lt_one⟩ := Fin.ext (by omega)
    subst hi; exact Int.le_refl _
  | succ m ih =>
    simp only [maxFin]
    by_cases h : i.val = m + 1
    · have hi : i = ⟨m + 1, Nat.lt_succ_self (m + 1)⟩ := Fin.ext h
      subst hi; omega
    · have hlt : i.val < m + 1 := by omega
      have h1 := ih (fun j => f ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩) ⟨i.val, hlt⟩
      have heq : (⟨i.val, Nat.lt_succ_of_lt hlt⟩ : Fin (m + 2)) = i := Fin.ext rfl
      rw [heq] at h1
      omega

theorem minFin_le (n : Nat) (f : Fin (n + 1) → Int) (i : Fin (n + 1)) :
    minFin n f ≤ f i := by
  induction n with
  | zero =>
    have hi : i = ⟨0, Nat.zero_lt_one⟩ := Fin.ext (by omega)
    subst hi; exact Int.le_refl _
  | succ m ih =>
    simp only [minFin]
    by_cases h : i.val = m + 1
    · have hi : i = ⟨m + 1, Nat.lt_succ_self (m + 1)⟩ := Fin.ext h
      subst hi; omega
    · have hlt : i.val < m + 1 := by omega
      have h1 := ih (fun j => f ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩) ⟨i.val, hlt⟩
      have heq : (⟨i.val, Nat.lt_succ_of_lt hlt⟩ : Fin (m + 2)) = i := Fin.ext rfl
      rw [heq] at h1
      omega

theorem ge_minFin_of_forall (n : Nat) (f : Fin (n + 1) → Int) (B : Int) (h : ∀ i, B ≤ f i) :
    B ≤ minFin n f := by
  induction n with
  | zero => exact h ⟨0, Nat.zero_lt_one⟩
  | succ m ih =>
    simp only [minFin]
    have h1 := ih (fun i => f ⟨i.val, Nat.lt_succ_of_lt i.isLt⟩) (fun i => h _)
    have h2 := h ⟨m + 1, Nat.lt_succ_self (m + 1)⟩
    omega

/-- Exact directional width of a nonempty finite point set S : Fin (n+1) -> Z^2 in direction u = (ux, uy). -/
def dirWidth2D (n : Nat) (S : Fin (n + 1) → Int × Int) (u : Int × Int) : Int :=
  maxFin n (fun i => (S i).1 * u.1 + (S i).2 * u.2) -
  minFin n (fun i => (S i).1 * u.1 + (S i).2 * u.2)

/-- Theorem 3 (Universal Nonempty Finite-Set Directional Width Laws: Nonnegativity, Translation
    Invariance, Positive Homogeneity, and Minkowski-Sum Exact Additivity):
    For EVERY n, m in Nat, EVERY finite planar sets S : Fin (n+1) -> Z^2 and T : Fin (m+1) -> Z^2,
    EVERY direction u, translation t, and scale c >= 0:
    (i)   0 <= dirWidth_u(S).
    (ii)  dirWidth_u(S + t) = dirWidth_u(S).
    (iii) dirWidth_u(c * S) = c * dirWidth_u(S).
    (iv)  Minkowski-sum exact additivity:
            max_{i,j} <(S_i + T_j), u> - min_{i,j} <(S_i + T_j), u> = dirWidth_u(S) + dirWidth_u(T)! -/
theorem directional_width_laws_any_n (n m : Nat)
    (S : Fin (n + 1) → Int × Int) (T : Fin (m + 1) → Int × Int)
    (u t : Int × Int) (c : Int) (hc : 0 ≤ c) :
    (0 ≤ dirWidth2D n S u) ∧
    (dirWidth2D n (fun i => ((S i).1 + t.1, (S i).2 + t.2)) u = dirWidth2D n S u) ∧
    (dirWidth2D n (fun i => (c * (S i).1, c * (S i).2)) u = c * dirWidth2D n S u) ∧
    (maxFin n (fun i => maxFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) -
     minFin n (fun i => minFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) =
     dirWidth2D n S u + dirWidth2D m T u) := by
  have hnn : 0 ≤ dirWidth2D n S u := by
    unfold dirWidth2D
    have h1 := minFin_le n (fun i => (S i).1 * u.1 + (S i).2 * u.2) ⟨0, Nat.zero_lt_succ n⟩
    have h2 := le_maxFin n (fun i => (S i).1 * u.1 + (S i).2 * u.2) ⟨0, Nat.zero_lt_succ n⟩
    omega
  have htr : dirWidth2D n (fun i => ((S i).1 + t.1, (S i).2 + t.2)) u = dirWidth2D n S u := by
    unfold dirWidth2D
    have hproj : (fun i => ((S i).1 + t.1) * u.1 + ((S i).2 + t.2) * u.2) =
                 (fun i => ((S i).1 * u.1 + (S i).2 * u.2) + (t.1 * u.1 + t.2 * u.2)) := by
      funext i; grind
    rw [hproj, maxFin_add_const, minFin_add_const]
    omega
  have hsc : dirWidth2D n (fun i => (c * (S i).1, c * (S i).2)) u = c * dirWidth2D n S u := by
    unfold dirWidth2D
    have hproj : (fun i => (c * (S i).1) * u.1 + (c * (S i).2) * u.2) =
                 (fun i => c * ((S i).1 * u.1 + (S i).2 * u.2)) := by
      funext i; grind
    rw [hproj, maxFin_mul_nonneg n _ c hc, minFin_mul_nonneg n _ c hc]
    grind
  have hmink :
      maxFin n (fun i => maxFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) -
      minFin n (fun i => minFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) =
      dirWidth2D n S u + dirWidth2D m T u := by
    unfold dirWidth2D
    have hmax_inner : ∀ i,
        maxFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2) =
        maxFin m (fun j => (T j).1 * u.1 + (T j).2 * u.2) + ((S i).1 * u.1 + (S i).2 * u.2) := by
      intro i
      have hp : (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2) =
                (fun j => ((T j).1 * u.1 + (T j).2 * u.2) + ((S i).1 * u.1 + (S i).2 * u.2)) := by
        funext j; grind
      rw [hp, maxFin_add_const]
    have hmin_inner : ∀ i,
        minFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2) =
        minFin m (fun j => (T j).1 * u.1 + (T j).2 * u.2) + ((S i).1 * u.1 + (S i).2 * u.2) := by
      intro i
      have hp : (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2) =
                (fun j => ((T j).1 * u.1 + (T j).2 * u.2) + ((S i).1 * u.1 + (S i).2 * u.2)) := by
        funext j; grind
      rw [hp, minFin_add_const]
    have hmax_all :
        maxFin n (fun i => maxFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) =
        maxFin n (fun i => (S i).1 * u.1 + (S i).2 * u.2) + maxFin m (fun j => (T j).1 * u.1 + (T j).2 * u.2) := by
      have hf : (fun i => maxFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) =
                (fun i => ((S i).1 * u.1 + (S i).2 * u.2) + maxFin m (fun j => (T j).1 * u.1 + (T j).2 * u.2)) := by
        funext i; rw [hmax_inner i]; omega
      rw [hf, maxFin_add_const]
    have hmin_all :
        minFin n (fun i => minFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) =
        minFin n (fun i => (S i).1 * u.1 + (S i).2 * u.2) + minFin m (fun j => (T j).1 * u.1 + (T j).2 * u.2) := by
      have hf : (fun i => minFin m (fun j => ((S i).1 + (T j).1) * u.1 + ((S i).2 + (T j).2) * u.2)) =
                (fun i => ((S i).1 * u.1 + (S i).2 * u.2) + minFin m (fun j => (T j).1 * u.1 + (T j).2 * u.2)) := by
        funext i; rw [hmin_inner i]; omega
      rw [hf, minFin_add_const]
    rw [hmax_all, hmin_all]; omega
  exact ⟨hnn, htr, hsc, hmink⟩

/-- Theorem 4 (Universal Arbitrary-n Finite-Sum Edge-Length Monotonicity & Scaling Linearity):
    For EVERY n in Nat, ANY integer sequences l, l' : Fin n -> Int with l'_i <= l_i for all i,
    and ANY integer scale c:
      sum_i l'_i <= sum_i l_i   and   sum_i (c * l_i) = c * sum_i l_i. -/
theorem polygon_perimeter_contraction_and_scaling_any_n (n : Nat) (l l' : Fin n → Int) (c : Int)
    (hcontract : ∀ i, l' i ≤ l i) :
    (sumInt n l' ≤ sumInt n l) ∧
    (sumInt n (fun i => c * l i) = c * sumInt n l) := by
  exact ⟨sumInt_le n l' l hcontract, sumInt_mul_left n c l⟩

end EuclideanMeanWidthCore
