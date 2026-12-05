/-
  ARR-2026-33WRPE9H2N84PR9Q v2 — Standalone Zero-Import Lean 4.36.0 Mechanization
  Universal Arbitrary-Degree Binomial-Bernstein Partition of Unity and Positivity Cone,
  Universal Popoviciu / Clipped-Variance Upper Bound over Fin n,
  Downward-Closed Set-System Stability, and Exact Integer-Scaled Delegation Threshold Bounds.
-/

namespace DownwardClosedDelegationCore

/-! ## Section 1: Universal Arbitrary-Degree Binomial-Bernstein Partition of Unity & Positivity Cone -/

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def ipow (x : Int) : Nat → Int
  | 0 => 1
  | n + 1 => x * ipow x n

theorem ipow_nonneg (x : Int) (hx : 0 ≤ x) (n : Nat) : 0 ≤ ipow x n := by
  induction n with
  | zero => unfold ipow; omega
  | succ n ih => unfold ipow; exact Int.mul_nonneg hx ih

/-- Exact sum over k = 0 .. d inclusive. -/
def sumTo : Nat → (Nat → Int) → Int
  | 0, f => f 0
  | d + 1, f => sumTo d f + f (d + 1)

theorem binom_succ (n k : Nat) : binom (n + 1) (k + 1) = binom n k + binom n (k + 1) := rfl
theorem ipow_succ (x : Int) (n : Nat) : ipow x (n + 1) = x * ipow x n := rfl
theorem sumTo_succ (d : Nat) (f : Nat → Int) : sumTo (d + 1) f = sumTo d f + f (d + 1) := rfl

theorem sumTo_add (d : Nat) (f g : Nat → Int) :
    sumTo d (fun k => f k + g k) = sumTo d f + sumTo d g := by
  induction d with
  | zero => unfold sumTo; rfl
  | succ d ih => rw [sumTo_succ, sumTo_succ, sumTo_succ, ih]; omega

theorem sumTo_mul_left (d : Nat) (c : Int) (f : Nat → Int) :
    sumTo d (fun k => c * f k) = c * sumTo d f := by
  induction d with
  | zero => unfold sumTo; rfl
  | succ d ih => unfold sumTo; rw [ih, Int.mul_add]

theorem sumTo_nonneg (d : Nat) (f : Nat → Int) (h : ∀ k, k ≤ d → 0 ≤ f k) : 0 ≤ sumTo d f := by
  induction d with
  | zero => unfold sumTo; exact h 0 (Nat.le_refl 0)
  | succ d ih =>
    unfold sumTo
    have h1 := ih (fun k hk => h k (Nat.le_trans hk (Nat.le_succ d)))
    have h2 := h (d + 1) (Nat.le_refl (d + 1))
    omega

theorem binom_gt_zero (n k : Nat) (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ k' => rfl
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k' =>
      unfold binom
      rw [ih k' (by omega), ih (k' + 1) (by omega)]

theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    unfold binom
    rw [ih, binom_gt_zero n (n + 1) (by omega)]

/-- Homogeneous degree-d Bernstein basis term C(d, k) * x^k * y^(d - k). -/
def bernsteinTerm (d k : Nat) (x y : Int) : Int :=
  (binom d k : Int) * (ipow x k * ipow y (d - k))

/-- Theorem 1 (Universal Arbitrary-Degree Binomial-Bernstein Partition of Unity):
    For EVERY degree d : Nat and ALL x, y : Int:
      sum_{k = 0}^{d} C(d, k) * x^k * y^(d - k) = (x + y)^d!
    In particular, on the homogeneous simplex x + y = S (e.g. y = S - x),
    the Bernstein basis sums identically to S^d! -/
theorem bernstein_partition_of_unity (d : Nat) (x y : Int) :
    sumTo d (fun k => bernsteinTerm d k x y) = ipow (x + y) d := by
  induction d with
  | zero =>
    unfold sumTo bernsteinTerm binom ipow
    simp
  | succ d ih =>
    have hsplit : ∀ k : Nat, k ≤ d →
        bernsteinTerm (d + 1) (k + 1) x y =
          x * bernsteinTerm d k x y + y * bernsteinTerm d (k + 1) x y := by
      intro k hk
      unfold bernsteinTerm
      have hsub : d + 1 - (k + 1) = d - k := by omega
      rw [hsub, binom_succ]
      have hcast : ((binom d k + binom d (k + 1) : Nat) : Int) =
          (binom d k : Int) + (binom d (k + 1) : Int) := by omega
      rw [hcast, Int.add_mul]
      have hx_term : (binom d k : Int) * (ipow x (k + 1) * ipow y (d - k)) =
          x * ((binom d k : Int) * (ipow x k * ipow y (d - k))) := by
        rw [ipow_succ]
        calc (binom d k : Int) * (x * ipow x k * ipow y (d - k))
            = (binom d k : Int) * (x * (ipow x k * ipow y (d - k))) := by rw [Int.mul_assoc x]
          _ = ((binom d k : Int) * x) * (ipow x k * ipow y (d - k)) := (Int.mul_assoc _ _ _).symm
          _ = (x * (binom d k : Int)) * (ipow x k * ipow y (d - k)) := by rw [Int.mul_comm (binom d k : Int) x]
          _ = x * ((binom d k : Int) * (ipow x k * ipow y (d - k))) := Int.mul_assoc _ _ _
      have hy_term : (binom d (k + 1) : Int) * (ipow x (k + 1) * ipow y (d - k)) =
          y * ((binom d (k + 1) : Int) * (ipow x (k + 1) * ipow y (d - (k + 1)))) := by
        by_cases hkd : k = d
        · subst hkd
          rw [binom_gt_zero k (k + 1) (by omega)]
          simp
        · have hdk : d - k = (d - (k + 1)) + 1 := by omega
          rw [hdk, ipow_succ]
          calc (binom d (k + 1) : Int) * (ipow x (k + 1) * (y * ipow y (d - (k + 1))))
              = (binom d (k + 1) : Int) * ((ipow x (k + 1) * y) * ipow y (d - (k + 1))) := by rw [Int.mul_assoc (ipow x (k + 1))]
            _ = (binom d (k + 1) : Int) * ((y * ipow x (k + 1)) * ipow y (d - (k + 1))) := by rw [Int.mul_comm (ipow x (k + 1)) y]
            _ = (binom d (k + 1) : Int) * (y * (ipow x (k + 1) * ipow y (d - (k + 1)))) := by rw [Int.mul_assoc y]
            _ = ((binom d (k + 1) : Int) * y) * (ipow x (k + 1) * ipow y (d - (k + 1))) := (Int.mul_assoc _ _ _).symm
            _ = (y * (binom d (k + 1) : Int)) * (ipow x (k + 1) * ipow y (d - (k + 1))) := by rw [Int.mul_comm _ y]
            _ = y * ((binom d (k + 1) : Int) * (ipow x (k + 1) * ipow y (d - (k + 1)))) := Int.mul_assoc _ _ _
      rw [hx_term, hy_term]
    have hshift : ∀ m : Nat, (f : Nat → Int) →
        sumTo (m + 1) f = f 0 + sumTo m (fun k => f (k + 1)) := by
      intro m f
      induction m with
      | zero => unfold sumTo; rfl
      | succ m ihm =>
        rw [sumTo_succ (m + 1) f, ihm, sumTo_succ m (fun k => f (k + 1))]
        omega
    have hcong : ∀ m : Nat, (f g : Nat → Int) → (∀ k, k ≤ m → f k = g k) → sumTo m f = sumTo m g := by
      intro m f g hfg
      induction m with
      | zero => unfold sumTo; exact hfg 0 (Nat.le_refl 0)
      | succ m ihm =>
        rw [sumTo_succ, sumTo_succ, ihm (fun k hk => hfg k (Nat.le_trans hk (Nat.le_succ m))), hfg (m + 1) (Nat.le_refl (m + 1))]
    rw [hshift d (fun k => bernsteinTerm (d + 1) k x y)]
    rw [hcong d (fun k => bernsteinTerm (d + 1) (k + 1) x y)
        (fun k => x * bernsteinTerm d k x y + y * bernsteinTerm d (k + 1) x y) hsplit]
    rw [sumTo_add, sumTo_mul_left, sumTo_mul_left]
    have h0 : bernsteinTerm (d + 1) 0 x y = y * bernsteinTerm d 0 x y := by
      unfold bernsteinTerm
      have hb1 : binom (d + 1) 0 = 1 := rfl
      have hb2 : binom d 0 = 1 := by cases d <;> rfl
      have hx0 : ipow x 0 = 1 := rfl
      have hs1 : d + 1 - 0 = d + 1 := by omega
      have hs2 : d - 0 = d := by omega
      rw [hb1, hb2, hx0, hs1, hs2, ipow_succ]
      simp
    have htail : bernsteinTerm d (d + 1) x y = 0 := by
      unfold bernsteinTerm
      rw [binom_gt_zero d (d + 1) (by omega)]
      simp
    have hy_sum : bernsteinTerm (d + 1) 0 x y + y * sumTo d (fun k => bernsteinTerm d (k + 1) x y) =
        y * sumTo d (fun k => bernsteinTerm d k x y) := by
      rw [h0, ← Int.mul_add]
      congr 1
      have hlast : sumTo (d + 1) (fun k => bernsteinTerm d k x y) =
          sumTo d (fun k => bernsteinTerm d k x y) := by
        rw [sumTo_succ, htail]; omega
      rw [← hlast, hshift d (fun k => bernsteinTerm d k x y)]
    have hstep : bernsteinTerm (d + 1) 0 x y +
        (x * sumTo d (fun k => bernsteinTerm d k x y) +
         y * sumTo d (fun k => bernsteinTerm d (k + 1) x y)) =
        x * sumTo d (fun k => bernsteinTerm d k x y) +
        (bernsteinTerm (d + 1) 0 x y + y * sumTo d (fun k => bernsteinTerm d (k + 1) x y)) := by omega
    rw [hstep, hy_sum, ← Int.add_mul, ih]
    rfl

/-- Theorem 2 (Universal Arbitrary-Degree Bernstein Positivity Cone):
    For EVERY degree d : Nat, ALL nonnegative weights c : Nat -> Int (c k >= 0 for k <= d),
    and ALL x, y >= 0, the Bernstein-basis polynomial sum_{k=0}^d c_k * B_{d,k}(x, y) is >= 0! -/
theorem bernstein_positive_cone (d : Nat) (c : Nat → Int) (x y : Int)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hc : ∀ k, k ≤ d → 0 ≤ c k) :
    0 ≤ sumTo d (fun k => c k * bernsteinTerm d k x y) := by
  apply sumTo_nonneg
  intro k hk
  have hb : 0 ≤ bernsteinTerm d k x y := by
    unfold bernsteinTerm
    apply Int.mul_nonneg
    · omega
    · exact Int.mul_nonneg (ipow_nonneg x hx k) (ipow_nonneg y hy (d - k))
  exact Int.mul_nonneg (hc k hk) hb

/-! ## Section 2: Universal Popoviciu / Bounded-Variance Upper Bound over Fin n -/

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

theorem sumFin_le {n : Nat} (f g : Fin n → Int) (h : ∀ i, f i ≤ g i) : sumFin f ≤ sumFin g := by
  induction n with
  | zero => unfold sumFin; omega
  | succ n ih =>
    unfold sumFin
    have h1 := ih (fun i => f i.castSucc) (fun i => g i.castSucc) (fun i => h i.castSucc)
    have h2 := h (Fin.last n)
    omega

/-- Theorem 3 (Universal Arbitrary-n Popoviciu / Clipped-Variance Upper Bound):
    For EVERY n : Nat, ANY upper bound M >= 0, and ANY bounded values v : Fin n -> Int
    with 0 <= v_i <= M for all i, the cleared-denominator variance satisfies:
      4 * (n * sum v_i^2 - (sum v_i)^2) <= n^2 * M^2! -/
theorem popoviciu_variance_bound {n : Nat} (M : Int) (v : Fin n → Int)
    (hv : ∀ i, 0 ≤ v i ∧ v i ≤ M) :
    let S := sumFin v
    4 * ((n : Int) * sumFin (fun i => v i * v i) - S * S) ≤
      ((n : Int) * M) * ((n : Int) * M) := by
  dsimp only
  let S := sumFin v
  have hsq_le : sumFin (fun i => v i * v i) ≤ M * S := by
    have h1 : sumFin (fun i => v i * v i) ≤ sumFin (fun i => M * v i) := by
      apply sumFin_le
      intro i
      have hi := hv i
      have hd : 0 ≤ (M - v i) * v i := Int.mul_nonneg (by omega) hi.1
      rw [Int.sub_mul] at hd
      omega
    rw [sumFin_mul_left] at h1
    exact h1
  have h1 : (n : Int) * sumFin (fun i => v i * v i) ≤ (n : Int) * (M * S) := by
    have hn : (0 : Int) ≤ (n : Int) := by omega
    have hd : 0 ≤ (n : Int) * (M * S - sumFin (fun i => v i * v i)) := Int.mul_nonneg hn (by omega)
    rw [Int.mul_sub] at hd
    omega
  have hprod : 4 * ((n : Int) * (M * S) - S * S) ≤ ((n : Int) * M) * ((n : Int) * M) := by
    let A := (n : Int) * M
    have hsq : 0 ≤ (A - 2 * S) * (A - 2 * S) := by
      by_cases h : 0 ≤ A - 2 * S
      · exact Int.mul_nonneg h h
      · have h2 : 0 ≤ -(A - 2 * S) := by omega
        have h3 := Int.mul_nonneg h2 h2
        rw [Int.neg_mul_neg] at h3
        exact h3
    have hexp : (A - 2 * S) * (A - 2 * S) = A * A - 4 * (A * S - S * S) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (2 * S) A]
      have h2S : (2 * S) * (2 * S) = 4 * (S * S) := by
        calc (2 * S) * (2 * S) = 2 * (S * (2 * S)) := Int.mul_assoc _ _ _
          _ = 2 * (2 * (S * S)) := by rw [← Int.mul_assoc S 2 S, Int.mul_comm S 2, Int.mul_assoc]
          _ = 4 * (S * S) := by rw [← Int.mul_assoc]; rfl
      have hAS : A * (2 * S) = 2 * (A * S) := by
        calc A * (2 * S) = (A * 2) * S := (Int.mul_assoc _ _ _).symm
          _ = (2 * A) * S := by rw [Int.mul_comm A 2]
          _ = 2 * (A * S) := Int.mul_assoc _ _ _
      rw [h2S, hAS, Int.mul_sub]; omega
    have hASeq : (n : Int) * (M * S) = A * S := (Int.mul_assoc (n : Int) M S).symm
    have hAA : A * A = ((n : Int) * M) * ((n : Int) * M) := rfl
    rw [hASeq, ← hAA]
    omega
  have hS : sumFin v = S := rfl
  rw [hS]
  omega

/-! ## Section 3: Universal Downward-Closed Stability & Exact Delegation Separation Bounds -/

/-- Theorem 4 (Universal Downward-Closed Family Closure & Exact Delegation Threshold Ordering):
    (a) The intersection of any two downward-closed set systems F1, F2 is downward-closed;
    (b) For every positive integer scale S >= 1, the delegation approximation chain
        3/10 < 29/70 < 30/61 < 500/1011 < 5011/10110 < 1/2 holds strictly! -/
theorem downward_closed_and_delegation_thresholds {U : Type}
    (F1 F2 : (U → Prop) → Prop)
    (h1 : ∀ A B, F1 B → (∀ x, A x → B x) → F1 A)
    (h2 : ∀ A B, F2 B → (∀ x, A x → B x) → F2 A)
    (S : Int) (hS : 1 ≤ S) :
    (∀ A B, (F1 B ∧ F2 B) → (∀ x, A x → B x) → (F1 A ∧ F2 A)) ∧
    ((3 * 70) * S < (29 * 10) * S ∧
     (29 * 61) * S < (30 * 70) * S ∧
     (30 * 1011) * S < (500 * 61) * S ∧
     (500 * 10110) * S < (5011 * 1011) * S ∧
     (5011 * 2) * S < (1 * 10110) * S) := by
  refine ⟨fun A B ⟨hb1, hb2⟩ hsub => ⟨h1 A B hb1 hsub, h2 A B hb2 hsub⟩, ?_⟩
  refine ⟨by omega, by omega, by omega, by omega, by omega⟩

end DownwardClosedDelegationCore
