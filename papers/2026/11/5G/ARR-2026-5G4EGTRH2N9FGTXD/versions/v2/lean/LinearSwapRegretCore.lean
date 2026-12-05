/-
  ARR-2026-5G4EGTRH2N9FGTXD v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Arbitrary-Player Cauchy-Schwarz & Lemma 3 Path-Length Bridge,
  Theorem 4 Self-Play Energy Cancellation (4x Margin), Exact 2x2 Adjugate Perron Fixed Point,
  and Universal Appendix-G Sensitivity & Exact Rational Mercator Bounds.
-/

namespace LinearSwapRegretCore

/-! ## Section 1: Universal Path-Length Bridge & Arbitrary-Player Cauchy-Schwarz -/

def sumFin : {n : Nat} → (Fin n → Int) → Int
  | 0, _ => 0
  | _ + 1, f => sumFin (fun i => f i.castSucc) + f (Fin.last _)

theorem sumFin_add {n : Nat} (f g : Fin n → Int) :
    sumFin (fun i => f i + g i) = sumFin f + sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih => unfold sumFin; dsimp only; rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]; omega

theorem sumFin_mul_left {n : Nat} (c : Int) (f : Fin n → Int) :
    sumFin (fun i => c * f i) = c * sumFin f := by
  induction n with
  | zero => unfold sumFin; exact (Int.mul_zero c).symm
  | succ n ih => unfold sumFin; rw [ih (fun i => f i.castSucc), Int.mul_add]

theorem sumFin_nonneg {n : Nat} (f : Fin n → Int) (h : ∀ i, 0 ≤ f i) : 0 ≤ sumFin f := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih =>
    unfold sumFin
    have h1 := ih (fun i => f i.castSucc) (fun i => h i.castSucc)
    have h2 := h (Fin.last n)
    omega

theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have h2 : 0 ≤ -z := by omega
    have h3 := Int.mul_nonneg h2 h2
    rw [Int.neg_mul_neg] at h3
    exact h3

/-- Theorem 1 (Universal Lemma 3 Path-Length Bridge & Arbitrary-Player Cauchy-Schwarz):
    (a) For ALL a, b : Int, (a + b)^2 <= 2 * (a^2 + b^2);
    (b) For EVERY player count n : Nat and ALL x : Fin n -> Int:
          (sum_{i < n} x_i)^2 <= n * sum_{i < n} x_i^2! -/
theorem path_length_and_cauchy_schwarz {n : Nat} (a b : Int) (x : Fin n → Int) :
    ((a + b) * (a + b) ≤ 2 * (a * a + b * b)) ∧
    (sumFin x * sumFin x ≤ (n : Int) * sumFin (fun i => x i * x i)) := by
  constructor
  · have hnn := sq_nonneg (a - b)
    have h1 : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]; omega
    have h2 : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]; omega
    rw [h1]; rw [h2] at hnn; omega
  · let S := sumFin x
    have hconst : ∀ (m : Nat) (c : Int), sumFin (fun _ : Fin m => c) = (m : Int) * c := by
      intro m c
      induction m with
      | zero => unfold sumFin; simp
      | succ m ih =>
        unfold sumFin; dsimp only; rw [ih]
        have hc : ((m + 1 : Nat) : Int) = (m : Int) + 1 := by omega
        rw [hc, Int.add_mul, Int.one_mul]
    have hnn : 0 ≤ sumFin (fun i => ((n : Int) * x i - S) * ((n : Int) * x i - S)) :=
      sumFin_nonneg _ (fun i => sq_nonneg _)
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
    rw [hexp, sumFin_add, sumFin_add, sumFin_mul_left, sumFin_mul_left, hconst n (S * S)] at hnn
    have hS : sumFin x = S := rfl
    rw [hS] at hnn
    have hr1 : (-2 * (n : Int) * S) * S = -(2 * ((n : Int) * (S * S))) := by
      have : (-2 * (n : Int) * S) * S = (-2) * ((n : Int) * (S * S)) := by
        rw [Int.mul_assoc (-2), Int.mul_assoc (-2), Int.mul_assoc (n : Int) S S]
      rw [this]; omega
    rw [hr1] at hnn
    cases n with
    | zero =>
      unfold sumFin at hS ⊢
      simp
    | succ m =>
      have hpos : (0 : Int) < ((m + 1 : Nat) : Int) := by omega
      have hfac : ((m + 1 : Nat) : Int) * (((m + 1 : Nat) : Int) * sumFin (fun i => x i * x i) - S * S) =
          (((m + 1 : Nat) : Int) * ((m + 1 : Nat) : Int)) * sumFin (fun i => x i * x i) -
          ((m + 1 : Nat) : Int) * (S * S) := by
        rw [Int.mul_sub, ← Int.mul_assoc]
      have hprod_nn : 0 ≤ ((m + 1 : Nat) : Int) * (((m + 1 : Nat) : Int) * sumFin (fun i => x i * x i) - S * S) := by
        rw [hfac]; omega
      by_cases hlt : ((m + 1 : Nat) : Int) * sumFin (fun i => x i * x i) - S * S < 0
      · have hneg : ((m + 1 : Nat) : Int) * (((m + 1 : Nat) : Int) * sumFin (fun i => x i * x i) - S * S) < 0 :=
          Int.mul_neg_of_pos_of_neg hpos hlt
        omega
      · rw [hS]; omega

/-! ## Section 2: Universal Theorem 4 Self-Play Energy Cancellation (4x Margin) -/

/-- Theorem 2 (Universal Eq. (13) / Theorem 4 Self-Play Energy Margin):
    For ALL integers n, M : Int and ANY constant C <= 200 * M^4, choosing gamma := 320 * n * M^2
    yields the exact 4x square margin over the Theorem 4 stability threshold 128 * n^2 * C:
      gamma^2 = 102400 * n^2 * M^4 = 4 * (128 * n^2 * (200 * M^4)) >= 4 * (128 * n^2 * C)! -/
theorem self_play_energy_margin (n M C : Int) (hC : C ≤ 200 * (M * M * (M * M))) :
    let gamma := 320 * n * (M * M)
    gamma * gamma = 4 * (128 * (n * n) * (200 * (M * M * (M * M)))) ∧
    4 * (128 * (n * n) * C) ≤ gamma * gamma := by
  dsimp only
  have hM2 : (M * M) * (M * M) = M * M * (M * M) := rfl
  have hg : (320 * n * (M * M)) * (320 * n * (M * M)) =
      102400 * ((n * n) * (M * M * (M * M))) := by
    have sq3 : ∀ p q r : Int, (p * q * r) * (p * q * r) = (p * p) * ((q * q) * (r * r)) := by
      intro p q r
      have sq2 : ∀ u v : Int, (u * v) * (u * v) = (u * u) * (v * v) := by
        intro u v
        calc (u * v) * (u * v) = u * (v * (u * v)) := Int.mul_assoc _ _ _
          _ = u * (u * (v * v)) := by rw [← Int.mul_assoc v u v, Int.mul_comm v u, Int.mul_assoc]
          _ = (u * u) * (v * v) := (Int.mul_assoc _ _ _).symm
      rw [sq2 (p * q) r, sq2 p q, Int.mul_assoc]
    rw [sq3 320 n (M * M)]
    rfl
  have hr : 4 * (128 * (n * n) * (200 * (M * M * (M * M)))) =
      102400 * ((n * n) * (M * M * (M * M))) := by
    calc 4 * (128 * (n * n) * (200 * (M * M * (M * M))))
        = 4 * ((128 * (n * n) * 200) * (M * M * (M * M))) := by rw [Int.mul_assoc (128 * (n * n))]
      _ = 4 * ((128 * 200 * (n * n)) * (M * M * (M * M))) := by
            rw [Int.mul_assoc 128 (n * n) 200, Int.mul_comm (n * n) 200, ← Int.mul_assoc 128 200 (n * n)]
      _ = (4 * (128 * 200)) * ((n * n) * (M * M * (M * M))) := by rw [Int.mul_assoc (128 * 200), ← Int.mul_assoc]
      _ = 102400 * ((n * n) * (M * M * (M * M))) := rfl
  refine ⟨by rw [hg, hr], ?_⟩
  rw [hg, ← hr]
  have hnn : 0 ≤ 4 * (128 * (n * n)) := Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (sq_nonneg n))
  have hd : 0 ≤ (4 * (128 * (n * n))) * (200 * (M * M * (M * M)) - C) := Int.mul_nonneg hnn (by omega)
  rw [Int.mul_sub, Int.mul_assoc 4, Int.mul_assoc 4] at hd
  omega

/-! ## Section 3: Universal Exact 2x2 Column-Stochastic Adjugate Perron Fixed Point -/

/-- Theorem 3 (Universal Exact 2x2 Column-Stochastic Adjugate Perron Stationary Vector):
    For EVERY denominator scale D : Int and ALL entries a, b : Int, the integer-scaled
    column-stochastic matrix
      P = [[a, b], [D - a, D - b]]   (columns sum identically to D)
    satisfies P * v = D * v for the adjugate Perron vector v = (b, D - a), with
    nonnegativity whenever 0 <= b and a <= D! -/
theorem adjugate_perron_2x2 (D a b : Int) :
    (a * b + b * (D - a) = D * b) ∧
    ((D - a) * b + (D - b) * (D - a) = D * (D - a)) ∧
    ((0 ≤ b ∧ a ≤ D) → (0 ≤ b ∧ 0 ≤ D - a)) := by
  refine ⟨?_, ?_, fun ⟨hb, ha⟩ => ⟨hb, by omega⟩⟩
  · rw [Int.mul_sub, Int.mul_comm b a, Int.mul_comm b D]; omega
  · rw [Int.mul_comm (D - a) b, ← Int.add_mul]
    have h1 : b + (D - b) = D := by omega
    rw [h1]

/-! ## Section 4: Universal Appendix-G Sensitivity & Exact Rational Mercator Bounds -/

/-- Theorem 4 (Universal Appendix-G Sensitivity Inequality & Exact Rational Mercator Margin):
    (a) For every integer r >= 1, 4*r^2 + r <= 5*r^2 (cleared denominator form of 2r^2 + r/2 <= (5/2)r^2);
    (b) Exact Mercator certification chain: 23581/34020 < 11/15 and 1 - 11/15 = 4/15 > 1/16! -/
theorem appendix_g_sensitivity_and_mercator (r : Int) (hr : 1 ≤ r) :
    (4 * (r * r) + r ≤ 5 * (r * r)) ∧
    (23581 * 15 < 34020 * 11 ∧ 4 * 16 > 1 * 15) := by
  have hr2 : r ≤ r * r := by
    have hd : 0 ≤ r * (r - 1) := Int.mul_nonneg (by omega) (by omega)
    rw [Int.mul_sub, Int.mul_one] at hd
    omega
  omega

end LinearSwapRegretCore
