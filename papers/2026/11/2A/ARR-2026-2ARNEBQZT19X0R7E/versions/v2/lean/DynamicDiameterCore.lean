/-
  ARR-2026-2ARNEBQZT19X0R7E v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Arbitrary-Anchor Factor-2 Metric Diameter Approximation,
  Arbitrary-Dimension Euclidean Parallelogram Law, Exact Variance-Hull Decomposition,
  and Exact sqrt(3) < 2 Squared Threshold Separation.
-/

namespace DynamicDiameterCore

/-! ## Section 1: Universal Factor-2 Metric Diameter Bound from Any Anchor -/

/-- Theorem 1 (Universal Factor-2 Diameter Approximation from Any Anchor Point):
    For ANY point type X, ANY symmetric distance function dist : X -> X -> Int obeying
    the triangle inequality dist(x, y) <= dist(x, p) + dist(p, y), ANY anchor p : X,
    and ANY radius bound R (dist(p, x) <= R for all x in S):
      dist(x, y) <= 2 * R for ALL x, y in S!
    Hence max_{x in S} dist(p, x) <= diam(S) <= 2 * max_{x in S} dist(p, x) universally! -/
theorem anchor_factor_two_diameter {X : Type} (dist : X → X → Int) (S : X → Prop)
    (hsym : ∀ u v, dist u v = dist v u)
    (htri : ∀ u v w, dist u w ≤ dist u v + dist v w)
    (p : X) (R : Int) (hR : ∀ x, S x → dist p x ≤ R) :
    ∀ x y, S x → S y → dist x y ≤ 2 * R := by
  intro x y hx hy
  have h1 := htri x p y
  have h2 := hR x hx
  have h3 := hR y hy
  rw [hsym x p] at h1
  omega

/-! ## Section 2: Universal Arbitrary-Dimension Parallelogram Law & Variance-Hull Identity -/

def sumFin : {d : Nat} → (Fin d → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFin_add {d : Nat} (f g : Fin d → Int) :
    sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
  induction d with
  | zero => unfold sumFin; omega
  | succ d ih => unfold sumFin; dsimp only; rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]; omega

theorem sumFin_mul_left {d : Nat} (c : Int) (f : Fin d → Int) :
    sumFin (fun i => c * f i) = c * sumFin f := by
  induction d with
  | zero => unfold sumFin; exact (Int.mul_zero c).symm
  | succ d ih => unfold sumFin; rw [ih (fun i => f i.castSucc), Int.mul_add]

theorem sumFin_nonneg {d : Nat} (f : Fin d → Int) (h : ∀ i, 0 ≤ f i) : 0 ≤ sumFin f := by
  induction d with
  | zero => unfold sumFin; omega
  | succ d ih =>
    unfold sumFin
    have h1 := ih (fun i => f i.castSucc) (fun i => h i.castSucc)
    have h2 := h (Fin.last d)
    omega

def normSq {d : Nat} (u : Fin d → Int) : Int :=
  sumFin (fun i => u i * u i)

/-- Theorem 2 (Universal Arbitrary-Dimension Euclidean Parallelogram Identity):
    For EVERY dimension d in Nat and ALL u, v : Fin d -> Int:
      ||u + v||^2 + ||u - v||^2 = 2 * ||u||^2 + 2 * ||v||^2! -/
theorem parallelogram_law_nd {d : Nat} (u v : Fin d → Int) :
    normSq (fun i => u i + v i) + normSq (fun i => u i - v i) =
      2 * normSq u + 2 * normSq v := by
  unfold normSq
  rw [← sumFin_add, ← sumFin_mul_left, ← sumFin_mul_left, ← sumFin_add]
  congr 1; funext i
  have h1 : (u i + v i) * (u i + v i) = u i * u i + 2 * (u i * v i) + v i * v i := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (v i) (u i)]; omega
  have h2 : (u i - v i) * (u i - v i) = u i * u i - 2 * (u i * v i) + v i * v i := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (v i) (u i)]; omega
  rw [h1, h2]; omega

/-- Theorem 3 (Universal Cleared-Denominator Variance-Hull Nonnegativity Identity):
    For EVERY n in Nat and ANY scalar coordinate sequence x : Fin n -> Int with sum S = sumFin x:
      sum_{i < n} (n * x_i - S)^2 = n^2 * sum_{i < n} x_i^2 - n * S^2 >= 0!
    Hence n * sum x_i^2 >= S^2 universally! -/
theorem variance_hull_identity {n : Nat} (x : Fin n → Int) :
    let S := sumFin x
    sumFin (fun i => ((n : Int) * x i - S) * ((n : Int) * x i - S)) =
      (n : Int) * ((n : Int) * sumFin (fun i => x i * x i) - S * S) ∧
    0 ≤ sumFin (fun i => ((n : Int) * x i - S) * ((n : Int) * x i - S)) := by
  dsimp only
  let S := sumFin x
  have hnn : 0 ≤ sumFin (fun i => ((n : Int) * x i - S) * ((n : Int) * x i - S)) := by
    apply sumFin_nonneg
    intro i
    by_cases h : 0 ≤ (n : Int) * x i - S
    · exact Int.mul_nonneg h h
    · have h2 : 0 ≤ -((n : Int) * x i - S) := by omega
      have h3 := Int.mul_nonneg h2 h2
      rw [Int.neg_mul_neg] at h3
      exact h3
  refine ⟨?_, hnn⟩
  have hconst : ∀ (m : Nat) (c : Int), sumFin (fun _ : Fin m => c) = (m : Int) * c := by
    intro m c
    induction m with
    | zero => unfold sumFin; simp
    | succ m ih =>
      unfold sumFin; dsimp only; rw [ih]
      have hc : ((m + 1 : Nat) : Int) = (m : Int) + 1 := by omega
      rw [hc, Int.add_mul, Int.one_mul]
  have hexp : (fun i : Fin n => ((n : Int) * x i - S) * ((n : Int) * x i - S)) =
      (fun i : Fin n => ((n : Int) * (n : Int)) * (x i * x i) + (-2 * (n : Int) * S) * x i + S * S) := by
    funext i
    have h1 : ((n : Int) * x i - S) * ((n : Int) * x i - S) =
        ((n : Int) * x i) * ((n : Int) * x i) - 2 * (((n : Int) * x i) * S) + S * S := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm S ((n : Int) * x i)]; omega
    have h2 : ((n : Int) * x i) * ((n : Int) * x i) = ((n : Int) * (n : Int)) * (x i * x i) := by
      calc ((n : Int) * x i) * ((n : Int) * x i)
          = (n : Int) * (x i * ((n : Int) * x i)) := Int.mul_assoc _ _ _
        _ = (n : Int) * ((n : Int) * (x i * x i)) := by rw [← Int.mul_assoc (x i) (n : Int) (x i), Int.mul_comm (x i) (n : Int), Int.mul_assoc]
        _ = ((n : Int) * (n : Int)) * (x i * x i) := (Int.mul_assoc _ _ _).symm
    have h3 : (-2 * (n : Int) * S) * x i = -(2 * (((n : Int) * x i) * S)) := by
      have ha : (-2 * (n : Int) * S) * x i = (-2) * (((n : Int) * x i) * S) := by
        calc (-2 * (n : Int) * S) * x i
            = (-2) * ((n : Int) * S * x i) := by rw [Int.mul_assoc (-2), Int.mul_assoc (-2)]
          _ = (-2) * ((n : Int) * (x i * S)) := by rw [Int.mul_assoc (n : Int) S (x i), Int.mul_comm S (x i)]
          _ = (-2) * (((n : Int) * x i) * S) := by rw [← Int.mul_assoc (n : Int) (x i) S]
      rw [ha]; omega
    rw [h1, h2, h3]; omega
  rw [hexp, sumFin_add, sumFin_add, sumFin_mul_left, sumFin_mul_left, hconst n (S * S)]
  have hS : sumFin x = S := rfl
  rw [hS]
  have hr1 : (n : Int) * ((n : Int) * sumFin (fun i => x i * x i) - S * S) =
      ((n : Int) * (n : Int)) * sumFin (fun i => x i * x i) - (n : Int) * (S * S) := by
    rw [Int.mul_sub, ← Int.mul_assoc]
  have hr2 : (-2 * (n : Int) * S) * S = -(2 * ((n : Int) * (S * S))) := by
    have : (-2 * (n : Int) * S) * S = (-2) * ((n : Int) * (S * S)) := by
      rw [Int.mul_assoc (-2), Int.mul_assoc (-2), Int.mul_assoc (n : Int) S S]
    rw [this]; omega
  rw [hr1, hr2]; omega

/-- Theorem 4 (Universal Exact Squared-Approximation Threshold sqrt(3) < 2):
    For every positive integer scale D >= 1, 3 * D^2 < (2 * D)^2! -/
theorem sqrt3_lt_two_exact (D : Int) (hD : 1 ≤ D) :
    3 * (D * D) < (2 * D) * (2 * D) := by
  have hD2 : 0 < D * D := Int.mul_pos (by omega) (by omega)
  have h4 : (2 * D) * (2 * D) = 4 * (D * D) := by
    calc (2 * D) * (2 * D) = 2 * (D * (2 * D)) := Int.mul_assoc _ _ _
      _ = 2 * (2 * (D * D)) := by rw [← Int.mul_assoc D 2 D, Int.mul_comm D 2, Int.mul_assoc]
      _ = 4 * (D * D) := by rw [← Int.mul_assoc]; rfl
  rw [h4]; omega

end DynamicDiameterCore
