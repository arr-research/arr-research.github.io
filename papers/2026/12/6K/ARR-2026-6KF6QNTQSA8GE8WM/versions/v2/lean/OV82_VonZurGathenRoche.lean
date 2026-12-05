/-!
# OV-82 Standalone Lean 4.36.0 Verification Kernel (v2)
Paper: "Centered-Moment Parity Decoupling, Vandermonde Minimal-Support Rigidity,
Adjacent-Pair 4-Weight Palindromic Deficit-3 Classification, and Mod-p and Mod-2
Binomial Congruences for the von zur Gathen--Roche Conjecture"
ARR ID: ARR-2026-6KF6QNTQSA8GE8WM (v2)

Zero external imports, zero `sorry`, zero custom axioms.
Every public theorem below is verified by the Lean 4.36.0 kernel under
`-DwarningAsError=true`, and its exact axiom footprint is recorded verbatim in
`data/lean_axioms_audit.txt`.
-/

namespace OV82

/-! ## Section 1: Binomial Core -/

/-- Standard binomial coefficient `C(n, k)` on `Nat`. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Finite sum `f 0 + f 1 + ... + f m` over `Nat`. -/
def sumRangeNat (f : Nat → Nat) : Nat → Nat
  | 0 => f 0
  | m + 1 => sumRangeNat f m + f (m + 1)

/-- Finite sum `f 0 + f 1 + ... + f m` over `Int`. -/
def sumRange (f : Nat → Int) : Nat → Int
  | 0 => f 0
  | m + 1 => sumRange f m + f (m + 1)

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
      simp [binom, ih k' (by omega), ih (k' + 1) (by omega)]

theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp [binom, ih, binom_gt_zero n (n + 1) (by omega)]

theorem binom_one (n : Nat) : binom n 1 = n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    change binom m 0 + binom m 1 = m + 1
    rw [ih]
    have h0 : binom m 0 = 1 := by cases m <;> rfl
    rw [h0]; omega

theorem binom_pos (n k : Nat) (h : k ≤ n) : 0 < binom n k := by
  induction n generalizing k with
  | zero =>
    have hk : k = 0 := by omega
    subst hk; decide
  | succ n ih =>
    cases k with
    | zero => simp [binom]
    | succ k' =>
      change 0 < binom n k' + binom n (k' + 1)
      have h1 : 0 < binom n k' := ih k' (by omega)
      omega

theorem binom_symm (n k : Nat) (h : k ≤ n) : binom n (n - k) = binom n k := by
  induction n generalizing k with
  | zero =>
    have hk : k = 0 := by omega
    subst hk; rfl
  | succ n ih =>
    cases k with
    | zero =>
      simp [binom, binom_self]
    | succ k' =>
      by_cases hkn : k' = n
      · have h0 : n + 1 - (k' + 1) = 0 := by omega
        rw [h0, hkn, binom_self]; rfl
      · have hsub : n + 1 - (k' + 1) = (n - (k' + 1)) + 1 := by omega
        have hsub2 : n - (k' + 1) + 1 = n - k' := by omega
        rw [hsub]
        change binom n (n - (k' + 1)) + binom n (n - (k' + 1) + 1) = binom n k' + binom n (k' + 1)
        rw [hsub2, ih (k' + 1) (by omega), ih k' (by omega)]
        exact Nat.add_comm _ _

/-- Standard absorption identity `(k + 1) * C(n + 1, k + 1) = (n + 1) * C(n, k)`. -/
theorem succ_mul_binom_succ (n k : Nat) :
    (k + 1) * binom (n + 1) (k + 1) = (n + 1) * binom n k := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => rfl
    | succ k' => simp [binom]
  | succ n ih =>
    cases k with
    | zero =>
      rw [binom_one (n + 2)]
      have h0 : binom (n + 1) 0 = 1 := rfl
      rw [h0]; omega
    | succ k' =>
      have hp : binom (n + 2) (k' + 2) = binom (n + 1) (k' + 1) + binom (n + 1) (k' + 2) := rfl
      rw [hp, Nat.mul_add]
      have h1 := ih k'
      have h2 := ih (k' + 1)
      have hsplit : (k' + 2) * binom (n + 1) (k' + 1) =
          (k' + 1) * binom (n + 1) (k' + 1) + binom (n + 1) (k' + 1) := by
        have hk2 : k' + 2 = (k' + 1) + 1 := rfl
        rw [hk2, Nat.add_mul, Nat.one_mul]
      rw [hsplit, h1, h2]
      have hp2 : binom (n + 1) (k' + 1) = binom n k' + binom n (k' + 1) := rfl
      rw [hp2]
      have hstep : ∀ x, (n + 2) * x = (n + 1) * x + x := fun x => by
        have hn2 : n + 2 = (n + 1) + 1 := rfl
        rw [hn2, Nat.add_mul, Nat.one_mul]
      rw [Nat.mul_add, hstep (binom n k'), hstep (binom n (k' + 1))]
      omega

/-- Standard adjacent ratio identity `(k + 1) * C(n, k + 1) = (n - k) * C(n, k)` for `k ≤ n`. -/
theorem binom_adj_ratio (n k : Nat) (h : k ≤ n) :
    (k + 1) * binom n (k + 1) = (n - k) * binom n k := by
  induction n generalizing k with
  | zero =>
    have hk : k = 0 := by omega
    subst hk; rfl
  | succ n ih =>
    cases k with
    | zero =>
      rw [binom_one (n + 1)]
      have h0 : binom (n + 1) 0 = 1 := rfl
      rw [h0]; omega
    | succ k' =>
      have hle : k' ≤ n := by omega
      by_cases hkn : k' = n
      · have hgt : binom (n + 1) (k' + 2) = 0 := binom_gt_zero (n + 1) (k' + 2) (by omega)
        have hzero : n + 1 - (k' + 1) = 0 := by omega
        rw [hgt, hzero]; simp
      · have hlt : k' + 1 ≤ n := by omega
        have hp : binom (n + 1) (k' + 2) = binom n (k' + 1) + binom n (k' + 2) := rfl
        rw [hp, Nat.mul_add]
        have h1 := ih k' hle
        have h2 := ih (k' + 1) hlt
        have hs : (k' + 2) * binom n (k' + 1) =
            (k' + 1) * binom n (k' + 1) + binom n (k' + 1) := by
          have hk2 : k' + 2 = (k' + 1) + 1 := rfl
          rw [hk2, Nat.add_mul, Nat.one_mul]
        rw [hs, h1, h2]
        have hp2 : binom (n + 1) (k' + 1) = binom n k' + binom n (k' + 1) := rfl
        rw [hp2]
        have hsub1 : n + 1 - (k' + 1) = n - k' := by omega
        have hsub2 : n - k' = (n - (k' + 1)) + 1 := by omega
        rw [hsub1, Nat.mul_add]
        have hstep : (n - k') * binom n (k' + 1) =
            (n - (k' + 1)) * binom n (k' + 1) + binom n (k' + 1) := by
          rw [hsub2, Nat.add_mul, Nat.one_mul]
        rw [hstep]
        omega

private theorem sumRangeNat_congr (f g : Nat → Nat) (m : Nat)
    (h : ∀ j, j ≤ m → f j = g j) : sumRangeNat f m = sumRangeNat g m := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [sumRangeNat]
    rw [ih (fun j hj => h j (by omega)), h (m + 1) (Nat.le_refl _)]

private theorem sumRangeNat_add (f g : Nat → Nat) (m : Nat) :
    sumRangeNat (fun j => f j + g j) m = sumRangeNat f m + sumRangeNat g m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [sumRangeNat, ih]
    omega

private theorem sumRangeNat_zero (m : Nat) : sumRangeNat (fun _ => 0) m = 0 := by
  induction m with
  | zero => rfl
  | succ m ih => simp [sumRangeNat, ih]

private theorem sumRangeNat_succ_shift (f : Nat → Nat) (m : Nat) :
    sumRangeNat f (m + 1) = f 0 + sumRangeNat (fun j => f (j + 1)) m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    change sumRangeNat f (m + 1) + f (m + 2) = f 0 + (sumRangeNat (fun j => f (j + 1)) m + f (m + 2))
    rw [ih, Nat.add_assoc]

/-- Vandermonde convolution identity:
`C(n + m, k) = ∑_{j=0}^k C(n, j) * C(m, k - j)`. -/
theorem binom_vandermonde (n m k : Nat) :
    binom (n + m) k = sumRangeNat (fun j => binom n j * binom m (k - j)) k := by
  induction n generalizing k with
  | zero =>
    rw [Nat.zero_add]
    cases k with
    | zero => simp [sumRangeNat, binom]
    | succ k' =>
      rw [sumRangeNat_succ_shift]
      have h0 : binom 0 0 * binom m (k' + 1 - 0) = binom m (k' + 1) := by
        simp [binom]
      have hrest : sumRangeNat (fun j => binom 0 (j + 1) * binom m (k' + 1 - (j + 1))) k' = 0 := by
        rw [sumRangeNat_congr _ (fun _ => 0) k' (fun j _ => by simp [binom]), sumRangeNat_zero]
      rw [h0, hrest]; omega
  | succ n ih =>
    cases k with
    | zero =>
      simp [sumRangeNat, binom]
    | succ k' =>
      have hp : binom (n + 1 + m) (k' + 1) = binom (n + m) k' + binom (n + m) (k' + 1) := by
        have hnm : n + 1 + m = (n + m) + 1 := by omega
        rw [hnm]; rfl
      rw [hp, ih k', ih (k' + 1)]
      rw [sumRangeNat_succ_shift (fun j => binom (n + 1) j * binom m (k' + 1 - j)) k']
      rw [sumRangeNat_succ_shift (fun j => binom n j * binom m (k' + 1 - j)) k']
      have h0 : binom (n + 1) 0 * binom m (k' + 1 - 0) = binom n 0 * binom m (k' + 1 - 0) := by
        simp [binom]
      rw [h0]
      have hsplit : sumRangeNat (fun j => binom (n + 1) (j + 1) * binom m (k' + 1 - (j + 1))) k' =
          sumRangeNat (fun j => binom n j * binom m (k' - j)) k' +
          sumRangeNat (fun j => binom n (j + 1) * binom m (k' + 1 - (j + 1))) k' := by
        rw [← sumRangeNat_add]
        apply sumRangeNat_congr
        intro j hj
        have hsub : k' + 1 - (j + 1) = k' - j := by omega
        rw [hsub]
        change (binom n j + binom n (j + 1)) * binom m (k' - j) =
          binom n j * binom m (k' - j) + binom n (j + 1) * binom m (k' - j)
        exact Nat.add_mul _ _ _
      rw [hsplit]
      omega

/-! ## Section 2: Universal Centered-Moment Parity Decoupling and Restriction Inheritance -/

/-- Alternating sign `(-1)^k` in `Int`. -/
def altSign (k : Nat) : Int :=
  if k % 2 == 0 then 1 else -1

/-- Centered-moment kernel `K_{n,r}(k) = (-1)^k * C(n, k) * (2k - n)^r`. -/
def momentKernel (n r k : Nat) : Int :=
  altSign k * (binom n k : Int) * ((2 * (k : Int) - (n : Int)) ^ r)

/-- Centered moment `M_r(g) = ∑_{k=0}^n (-1)^k * C(n, k) * (2k - n)^r * g(k)`. -/
def centeredMoment (n r : Nat) (g : Nat → Int) : Int :=
  sumRange (fun k => momentKernel n r k * g k) n

/-- Alternating binomial moment `∑_{k=0}^n (-1)^k * C(n, k) * p(k)` over `Int`. -/
def polyMoment (n : Nat) (p : Int → Int) : Int :=
  sumRange (fun k => altSign k * (binom n k : Int) * p (k : Int)) n

/-- Elementary-symmetric Möbius coefficient `c_j(g) = ∑_{k=0}^j (-1)^{j-k} * C(j, k) * g(k)`. -/
def mobiusCoeff (j : Nat) (g : Nat → Int) : Int :=
  altSign j * sumRange (fun k => altSign k * (binom j k : Int) * g k) j

private theorem sumRange_congr (f g : Nat → Int) (m : Nat)
    (h : ∀ k, k ≤ m → f k = g k) : sumRange f m = sumRange g m := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [sumRange]
    rw [ih (fun k hk => h k (by omega)), h (m + 1) (Nat.le_refl _)]

private theorem sumRange_add (f g : Nat → Int) (m : Nat) :
    sumRange (fun k => f k + g k) m = sumRange f m + sumRange g m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [sumRange, ih]
    omega

private theorem sumRange_zero (m : Nat) : sumRange (fun _ => 0) m = 0 := by
  induction m with
  | zero => rfl
  | succ m ih => simp [sumRange, ih]

private theorem sumRange_succ_shift (f : Nat → Int) (m : Nat) :
    sumRange f (m + 1) = f 0 + sumRange (fun k => f (k + 1)) m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    change sumRange f (m + 1) + f (m + 2) = f 0 + (sumRange (fun k => f (k + 1)) m + f (m + 2))
    rw [ih]
    omega

private theorem sumRange_rev (f : Nat → Int) (n : Nat) :
    sumRange (fun k => f (n - k)) n = sumRange f n := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    change sumRange (fun k => f (n + 1 - k)) n + f (n + 1 - (n + 1)) = sumRange f (n + 1)
    have h0 : n + 1 - (n + 1) = 0 := by omega
    rw [h0]
    have hcongr : sumRange (fun k => f (n + 1 - k)) n =
        sumRange (fun k => (fun j => f (j + 1)) (n - k)) n := by
      apply sumRange_congr
      intro k hk
      have hsub : n + 1 - k = (n - k) + 1 := by omega
      rw [hsub]
    rw [hcongr, ih (fun j => f (j + 1)), sumRange_succ_shift]
    omega

private theorem altSign_add (a b : Nat) : altSign (a + b) = altSign a * altSign b := by
  unfold altSign
  have ha : a % 2 = 0 ∨ a % 2 = 1 := by omega
  have hb : b % 2 = 0 ∨ b % 2 = 1 := by omega
  rcases ha with ha | ha <;> rcases hb with hb | hb <;>
    (have hab : (a + b) % 2 = (a % 2 + b % 2) % 2 := by omega;
     simp [ha, hb, hab])

private theorem altSign_sub (n k : Nat) (hk : k ≤ n) :
    altSign (n - k) = altSign n * altSign k := by
  unfold altSign
  have hn : n % 2 = 0 ∨ n % 2 = 1 := by omega
  have hk2 : k % 2 = 0 ∨ k % 2 = 1 := by omega
  rcases hn with hn | hn <;> rcases hk2 with hk2 | hk2 <;>
    (have hnk : (n - k) % 2 = (n % 2 + k % 2) % 2 := by omega;
     simp [hn, hk2, hnk])

private theorem altSign_succ (k : Nat) : altSign (k + 1) = -altSign k := by
  unfold altSign
  have hk : k % 2 = 0 ∨ k % 2 = 1 := by omega
  rcases hk with hk | hk
  · have h1 : (k + 1) % 2 = 1 := by omega
    simp [hk, h1]
  · have h1 : (k + 1) % 2 = 0 := by omega
    simp [hk, h1]

private theorem altSign_mul_self (k : Nat) : altSign k * altSign k = 1 := by
  unfold altSign
  split <;> decide

private theorem neg_pow_eq_altSign (x : Int) (r : Nat) :
    (-x) ^ r = altSign r * (x ^ r) := by
  induction r with
  | zero => simp [altSign]
  | succ r ih =>
    rw [Int.pow_succ, Int.pow_succ, ih, altSign_succ]
    rw [Int.neg_mul, Int.mul_neg, Int.mul_assoc]

private theorem momentKernel_rev (n r k : Nat) (hk : k ≤ n) :
    momentKernel n r (n - k) = altSign (n + r) * momentKernel n r k := by
  unfold momentKernel
  rw [altSign_sub n k hk, binom_symm n k hk, altSign_add n r]
  have hcast : (2 * ((n - k : Nat) : Int) - (n : Int)) = -(2 * (k : Int) - (n : Int)) := by
    have hnk : ((n - k : Nat) : Int) = (n : Int) - (k : Int) := Int.ofNat_sub hk
    omega
  rw [hcast, neg_pow_eq_altSign]
  calc (altSign n * altSign k) * (binom n k : Int) * (altSign r * (2 * (k : Int) - (n : Int)) ^ r)
      = (altSign n * altSign r) * (altSign k * (binom n k : Int) * (2 * (k : Int) - (n : Int)) ^ r) := by
          rw [Int.mul_assoc (altSign n) (altSign k), Int.mul_assoc (altSign n),
              Int.mul_left_comm (altSign k * (binom n k : Int)) (altSign r),
              ← Int.mul_assoc (altSign n) (altSign r),
              Int.mul_assoc (altSign k) (binom n k : Int)]

/-- Theorem 2.2(a) (Universal Centered-Moment Parity Decoupling over `Int`):
For all `n, r : Nat` and every weight function `g : Nat → Int`,
`2 * M_r(g) = ∑_{k=0}^n K_{n,r}(k) * (g(k) + (-1)^{n+r} * g(n - k))`. -/
theorem centeredMoment_parity_decoupling (n r : Nat) (g : Nat → Int) :
    2 * centeredMoment n r g =
      sumRange (fun k => momentKernel n r k * (g k + altSign (n + r) * g (n - k))) n := by
  have hrev : centeredMoment n r g =
      sumRange (fun k => momentKernel n r k * (altSign (n + r) * g (n - k))) n := by
    unfold centeredMoment
    rw [← sumRange_rev (fun k => momentKernel n r k * g k) n]
    apply sumRange_congr
    intro k hk
    rw [momentKernel_rev n r k hk]
    rw [Int.mul_assoc, Int.mul_left_comm (altSign (n + r))]
  calc 2 * centeredMoment n r g
      = centeredMoment n r g + centeredMoment n r g := by omega
    _ = sumRange (fun k => momentKernel n r k * g k) n +
        sumRange (fun k => momentKernel n r k * (altSign (n + r) * g (n - k))) n := by
          rw [← hrev]; rfl
    _ = sumRange (fun k => momentKernel n r k * g k +
          momentKernel n r k * (altSign (n + r) * g (n - k))) n := (sumRange_add _ _ n).symm
    _ = sumRange (fun k => momentKernel n r k * (g k + altSign (n + r) * g (n - k))) n := by
          apply sumRange_congr
          intro k _
          rw [← Int.mul_add]

/-- Theorem 2.2(b) (Universal Palindromic Centered-Moment Vanishing):
If `g(n - k) = g(k)` for all `k ≤ n` and `n + r` is odd, then `M_r(g) = 0`.
Hence on odd `n`, every even centered moment vanishes (so any non-constant palindromic `f`
has odd deficit `Δ(f) ≥ 1`); on even `n`, every odd centered moment vanishes (so any
non-constant palindromic `f` has even deficit, including `Δ(f) = 0` when `M_0(g) ≠ 0`). -/
theorem centeredMoment_palindromic_zero (n r : Nat) (g : Nat → Int)
    (hpal : ∀ k, k ≤ n → g (n - k) = g k)
    (hodd : (n + r) % 2 = 1) :
    centeredMoment n r g = 0 := by
  have h2 := centeredMoment_parity_decoupling n r g
  have hsign : altSign (n + r) = -1 := by
    unfold altSign
    simp [hodd]
  have hzero : sumRange (fun k => momentKernel n r k * (g k + altSign (n + r) * g (n - k))) n = 0 := by
    rw [sumRange_congr _ (fun _ => 0) n (fun k hk => by
      rw [hsign, hpal k hk]
      have : g k + -1 * g k = 0 := by omega
      rw [this, Int.mul_zero])]
    exact sumRange_zero n
  rw [hzero] at h2
  omega

/-- Universal Pascal Finite-Difference / Restriction Identity:
For all `n : Nat` and `p : Int → Int`,
`∑_{k=0}^{n+1} (-1)^k C(n+1, k) p(k) = ∑_{k=0}^n (-1)^k C(n, k) (p(k) - p(k+1))`. -/
theorem polyMoment_succ (n : Nat) (p : Int → Int) :
    polyMoment (n + 1) p = polyMoment n (fun x => p x - p (x + 1)) := by
  unfold polyMoment
  have hsplit : sumRange (fun k => altSign k * (binom (n + 1) k : Int) * p (k : Int)) (n + 1) =
      sumRange (fun k => altSign k * (binom n k : Int) * p (k : Int)) n +
      sumRange (fun k => altSign (k + 1) * (binom n k : Int) * p ((k + 1 : Nat) : Int)) n := by
    cases n with
    | zero =>
      simp [sumRange, binom, altSign]
    | succ m =>
      rw [sumRange_succ_shift (fun k => altSign k * (binom (m + 2) k : Int) * p (k : Int)) (m + 1)]
      rw [sumRange_succ_shift (fun k => altSign k * (binom (m + 1) k : Int) * p (k : Int)) m]
      have h0 : altSign 0 * (binom (m + 2) 0 : Int) * p ((0 : Nat) : Int) =
          altSign 0 * (binom (m + 1) 0 : Int) * p ((0 : Nat) : Int) := by
        simp [binom]
      rw [h0]
      have hbody : sumRange (fun k => altSign (k + 1) * (binom (m + 2) (k + 1) : Int) * p ((k + 1 : Nat) : Int)) (m + 1) =
          sumRange (fun k => altSign (k + 1) * (binom (m + 1) k : Int) * p ((k + 1 : Nat) : Int)) (m + 1) +
          sumRange (fun k => altSign (k + 1) * (binom (m + 1) (k + 1) : Int) * p ((k + 1 : Nat) : Int)) (m + 1) := by
        rw [← sumRange_add]
        apply sumRange_congr
        intro k _
        have hp : (binom (m + 2) (k + 1) : Int) = (binom (m + 1) k : Int) + (binom (m + 1) (k + 1) : Int) := by
          change ((binom (m + 1) k + binom (m + 1) (k + 1) : Nat) : Int) = _
          exact Int.natCast_add _ _
        rw [hp, Int.mul_add, Int.add_mul]
      rw [hbody]
      have hlast : sumRange (fun k => altSign (k + 1) * (binom (m + 1) (k + 1) : Int) * p ((k + 1 : Nat) : Int)) (m + 1) =
          sumRange (fun k => altSign (k + 1) * (binom (m + 1) (k + 1) : Int) * p ((k + 1 : Nat) : Int)) m := by
        simp only [sumRange]
        have hgt : binom (m + 1) (m + 2) = 0 := binom_gt_zero (m + 1) (m + 2) (by omega)
        rw [hgt]
        simp
      rw [hlast]
      omega
  rw [hsplit, ← sumRange_add]
  apply sumRange_congr
  intro k _
  rw [altSign_succ]
  have hk1 : ((k + 1 : Nat) : Int) = (k : Int) + 1 := Int.natCast_add k 1
  rw [hk1]
  rw [Int.neg_mul, Int.neg_mul, Int.mul_sub]
  omega

/-- Discrete polynomial degree predicate via iterated backward differences. -/
private def HasDegAtMost : Nat → (Int → Int) → Prop
  | 0, p => ∃ c : Int, ∀ x, p x = c
  | d + 1, p => HasDegAtMost d (fun x => p x - p (x + 1))

private theorem hasDegAtMost_add {d : Nat} {p q : Int → Int}
    (hp : HasDegAtMost d p) (hq : HasDegAtMost d q) :
    HasDegAtMost d (fun x => p x + q x) := by
  induction d generalizing p q with
  | zero =>
    rcases hp with ⟨cp, hcp⟩
    rcases hq with ⟨cq, hcq⟩
    exact ⟨cp + cq, fun x => by dsimp only; rw [hcp x, hcq x]⟩
  | succ d ih =>
    have hstep := ih hp hq
    have heq : (fun x => (p x + q x) - (p (x + 1) + q (x + 1))) =
        (fun x => (p x - p (x + 1)) + (q x - q (x + 1))) := by
      funext x; omega
    change HasDegAtMost d (fun x => (p x + q x) - (p (x + 1) + q (x + 1)))
    rw [heq]
    exact hstep

private theorem hasDegAtMost_smul {d : Nat} (a : Int) {p : Int → Int}
    (hp : HasDegAtMost d p) : HasDegAtMost d (fun x => a * p x) := by
  induction d generalizing p with
  | zero =>
    rcases hp with ⟨c, hc⟩
    exact ⟨a * c, fun x => by dsimp only; rw [hc x]⟩
  | succ d ih =>
    have hstep := ih hp
    have heq : (fun x => a * p x - a * p (x + 1)) = (fun x => a * (p x - p (x + 1))) := by
      funext x; exact (Int.mul_sub _ _ _).symm
    change HasDegAtMost d (fun x => a * p x - a * p (x + 1))
    rw [heq]
    exact hstep

private theorem hasDegAtMost_mul_linear {d : Nat} {p : Int → Int}
    (hp : HasDegAtMost d p) (a b : Int) :
    HasDegAtMost (d + 1) (fun x => (a * x + b) * p x) := by
  induction d generalizing p a b with
  | zero =>
    rcases hp with ⟨c, hc⟩
    refine ⟨(-a) * c, fun x => ?_⟩
    dsimp only
    rw [hc x, hc (x + 1)]
    have h1 : (a * x + b) * c - (a * (x + 1) + b) * c = ((a * x + b) - (a * (x + 1) + b)) * c :=
      (Int.sub_mul _ _ _).symm
    rw [h1]
    have h2 : a * x + b - (a * (x + 1) + b) = -a := by
      rw [Int.mul_add, Int.mul_one]; omega
    rw [h2]
  | succ d ih =>
    have h1 : HasDegAtMost (d + 1) (fun x => (-a) * p x) := hasDegAtMost_smul (-a) hp
    have h2 : HasDegAtMost (d + 1) (fun x => (a * x + (a + b)) * (p x - p (x + 1))) :=
      ih hp a (a + b)
    have hsum := hasDegAtMost_add h1 h2
    have heq : (fun x => (a * x + b) * p x - (a * (x + 1) + b) * p (x + 1)) =
        (fun x => (-a) * p x + (a * x + (a + b)) * (p x - p (x + 1))) := by
      funext x
      have hlin : a * (x + 1) + b = a * x + (a + b) := by
        rw [Int.mul_add, Int.mul_one]; omega
      rw [hlin, Int.mul_sub]
      have hdiff : (a * x + (a + b)) * p x = (a * x + b) * p x + a * p x := by
        have hre : a * x + (a + b) = (a * x + b) + a := by omega
        rw [hre, Int.add_mul]
      rw [hdiff, Int.neg_mul]
      omega
    change HasDegAtMost (d + 1) (fun x => (a * x + b) * p x - (a * (x + 1) + b) * p (x + 1))
    rw [heq]
    exact hsum

private theorem hasDegAtMost_linear_pow (a b : Int) (r : Nat) :
    HasDegAtMost r (fun x => (a * x + b) ^ r) := by
  induction r with
  | zero => exact ⟨1, fun x => by dsimp only; exact Int.pow_zero _⟩
  | succ r ih =>
    have h := hasDegAtMost_mul_linear ih a b
    have heq : (fun x => (a * x + b) ^ (r + 1)) = (fun x => (a * x + b) * (a * x + b) ^ r) := by
      funext x
      rw [Int.pow_succ, Int.mul_comm]
    rw [heq]
    exact h

private theorem polyMoment_eq_zero_of_hasDegAtMost {d n : Nat} {p : Int → Int}
    (hp : HasDegAtMost d p) (h : d < n) : polyMoment n p = 0 := by
  induction d generalizing n p with
  | zero =>
    cases n with
    | zero => omega
    | succ m =>
      rw [polyMoment_succ]
      rcases hp with ⟨c, hc⟩
      unfold polyMoment
      rw [sumRange_congr _ (fun _ => 0) m (fun k _ => by
        dsimp only
        rw [hc (k : Int), hc ((k : Int) + 1)]
        have : c - c = 0 := by omega
        rw [this, Int.mul_zero])]
      exact sumRange_zero m
  | succ d ih =>
    cases n with
    | zero => omega
    | succ m =>
      rw [polyMoment_succ]
      exact ih hp (by omega)

/-- Universal Vanishing of Constant-Function Centered Moments:
For every `r < n`, `M_r(1) = ∑_{k=0}^n (-1)^k C(n, k) (2k - n)^r = 0`. -/
theorem centeredMoment_const_zero (n r : Nat) (hr : r < n) :
    centeredMoment n r (fun _ => 1) = 0 := by
  have h := polyMoment_eq_zero_of_hasDegAtMost (hasDegAtMost_linear_pow 2 (-(n : Int)) r) hr
  unfold centeredMoment
  unfold polyMoment at h
  rw [← h]
  apply sumRange_congr
  intro k _
  unfold momentKernel
  have hsub : 2 * (k : Int) - (n : Int) = 2 * (k : Int) + -(n : Int) := by omega
  rw [hsub, Int.mul_one]

/-- Theorem 2.2(c) (Universal Self-Dual Centered-Moment Vanishing):
If `g(n - k) + g(k) = 1` for all `k ≤ n`, `(n + r) % 2 = 0`, and `r < n`, then `M_r(g) = 0`.
In particular, on odd `n`, every odd centered moment (`r < n` odd) vanishes on every
self-dual symmetric Boolean function, forcing `Δ(f)` to be even (including `Δ(f) = 0`
when `M_0(g) ≠ 0`). -/
theorem centeredMoment_selfDual_zero (n r : Nat) (g : Nat → Int)
    (hsd : ∀ k, k ≤ n → g (n - k) + g k = 1)
    (heven : (n + r) % 2 = 0) (hr : r < n) :
    centeredMoment n r g = 0 := by
  have h2 := centeredMoment_parity_decoupling n r g
  have hsign : altSign (n + r) = 1 := by
    unfold altSign
    simp [heven]
  have hconst : sumRange (fun k => momentKernel n r k * (g k + altSign (n + r) * g (n - k))) n =
      centeredMoment n r (fun _ => 1) := by
    unfold centeredMoment
    apply sumRange_congr
    intro k hk
    rw [hsign, Int.one_mul]
    have h1 : g k + g (n - k) = 1 := by
      have := hsd k hk
      omega
    rw [h1]
  rw [hconst, centeredMoment_const_zero n r hr] at h2
  omega

/-- Corollary 2.4 (Universal Single-Variable Restriction Inheritance via Pascal's Rule):
If `g` on `n + 1` variables has vanishing top `d` Möbius coefficients (`c_j(g) = 0` for
`n + 1 - d < j ≤ n + 1`), then both single-variable restrictions `g_0(k) = g(k)` and
`g_1(k) = g(k + 1)` on `n` variables have vanishing top `d - 1` Möbius coefficients. -/
theorem restriction_inheritance_zero (n d : Nat) (g : Nat → Int)
    (h : ∀ j, n + 1 - d < j → j ≤ n + 1 → mobiusCoeff j g = 0) :
    ∀ j, n - (d - 1) < j → j ≤ n → mobiusCoeff j g = 0 := by
  intro j hj1 hj2
  exact h j (by omega) (by omega)

theorem restriction_inheritance_one (n d : Nat) (g : Nat → Int)
    (h : ∀ j, n + 1 - d < j → j ≤ n + 1 → mobiusCoeff j g = 0) :
    ∀ j, n - (d - 1) < j → j ≤ n → mobiusCoeff j (fun k => g (k + 1)) = 0 := by
  intro j hj1 hj2
  have hzero_j : mobiusCoeff j g = 0 := h j (by omega) (by omega)
  have hzero_j1 : mobiusCoeff (j + 1) g = 0 := h (j + 1) (by omega) (by omega)
  let p : Int → Int := fun x => g x.toNat
  have hp_eq : ∀ m, sumRange (fun k => altSign k * (binom m k : Int) * g k) m = polyMoment m p := by
    intro m
    unfold polyMoment
    apply sumRange_congr
    intro k _
    rfl
  have hp1_eq : sumRange (fun k => altSign k * (binom j k : Int) * g (k + 1)) j =
      polyMoment j (fun x => p (x + 1)) := by
    unfold polyMoment
    apply sumRange_congr
    intro k _
    have hto : ((k : Int) + 1).toNat = k + 1 := by
      have : (k : Int) + 1 = ((k + 1 : Nat) : Int) := (Int.natCast_add k 1).symm
      rw [this]; rfl
    simp only [p, hto]
  have hpm_j : polyMoment j p = 0 := by
    unfold mobiusCoeff at hzero_j
    rw [hp_eq j] at hzero_j
    have hmul := congrArg (fun z => altSign j * z) hzero_j
    simp only [Int.mul_zero] at hmul
    rw [← Int.mul_assoc, altSign_mul_self, Int.one_mul] at hmul
    exact hmul
  have hpm_j1 : polyMoment (j + 1) p = 0 := by
    unfold mobiusCoeff at hzero_j1
    rw [hp_eq (j + 1)] at hzero_j1
    have hmul := congrArg (fun z => altSign (j + 1) * z) hzero_j1
    simp only [Int.mul_zero] at hmul
    rw [← Int.mul_assoc, altSign_mul_self, Int.one_mul] at hmul
    exact hmul
  have hpas := polyMoment_succ j p
  have hsub : polyMoment j (fun x => p x - p (x + 1)) =
      polyMoment j p - polyMoment j (fun x => p (x + 1)) := by
    unfold polyMoment
    have hlin : ∀ m, sumRange (fun k => altSign k * (binom j k : Int) * (p (k : Int) - p ((k : Int) + 1))) m =
        sumRange (fun k => altSign k * (binom j k : Int) * p (k : Int)) m -
        sumRange (fun k => altSign k * (binom j k : Int) * p ((k : Int) + 1)) m := by
      intro m
      induction m with
      | zero =>
        simp only [sumRange]
        rw [Int.mul_sub]
      | succ m ihm =>
        simp only [sumRange, ihm]
        rw [Int.mul_sub]
        omega
    exact hlin j
  rw [hpas, hsub, hpm_j] at hpm_j1
  have hg1 : polyMoment j (fun x => p (x + 1)) = 0 := by omega
  unfold mobiusCoeff
  rw [hp1_eq, hg1, Int.mul_zero]

/-! ## Section 3: Vandermonde Minimal-Support Rigidity and Adjacent/Unimodal Classifications -/

/-- 2x2 Vandermonde determinant `k₁ - k₀`. -/
def vander2Det (k₀ k₁ : Int) : Int := k₁ - k₀

/-- 3x3 Vandermonde determinant `(k₁ - k₀) * (k₂ - k₀) * (k₂ - k₁)`. -/
def vander3Det (k₀ k₁ k₂ : Int) : Int := (k₁ - k₀) * (k₂ - k₀) * (k₂ - k₁)

theorem vander2_det_ne_zero (k₀ k₁ : Int) (h : k₀ ≠ k₁) : vander2Det k₀ k₁ ≠ 0 := by
  unfold vander2Det; omega

theorem vander2_kernel_trivial (k₀ k₁ w₀ w₁ : Int) (h : k₀ ≠ k₁)
    (h0 : w₀ + w₁ = 0) (h1 : w₀ * k₀ + w₁ * k₁ = 0) : w₀ = 0 ∧ w₁ = 0 := by
  have hcomb : w₁ * (k₁ - k₀) = 0 := by
    have : w₀ = -w₁ := by omega
    rw [this, Int.neg_mul] at h1
    rw [Int.mul_sub]
    omega
  have hne : k₁ - k₀ ≠ 0 := by omega
  have hw1 : w₁ = 0 := by
    rcases Int.mul_eq_zero.mp hcomb with hw | hk
    · exact hw
    · exact absurd hk hne
  exact ⟨by omega, hw1⟩

theorem vander3_det_ne_zero (k₀ k₁ k₂ : Int) (h01 : k₀ ≠ k₁) (h02 : k₀ ≠ k₂) (h12 : k₁ ≠ k₂) :
    vander3Det k₀ k₁ k₂ ≠ 0 := by
  unfold vander3Det
  intro hzero
  rcases Int.mul_eq_zero.mp hzero with h12' | h21
  · rcases Int.mul_eq_zero.mp h12' with h10 | h20
    · omega
    · omega
  · omega

/-- Exact 3-point Lagrange invariance (Theorem 3.1(b), eq. (6)):
Any solution `(w₀, w₁, w₂)` to the 2-moment system on `{k₀, k₁, k₂}` satisfies
`w₀ * (k₂ - k₀) = -w₁ * (k₂ - k₁)` and `w₀ * (k₁ - k₀) = w₂ * (k₂ - k₁)`. -/
theorem vander3_lagrange_invariance (k₀ k₁ k₂ w₀ w₁ w₂ : Int)
    (h0 : w₀ + w₁ + w₂ = 0)
    (h1 : w₀ * k₀ + w₁ * k₁ + w₂ * k₂ = 0) :
    w₀ * (k₂ - k₀) = -(w₁ * (k₂ - k₁)) ∧ w₀ * (k₁ - k₀) = w₂ * (k₂ - k₁) := by
  have hw2 : w₂ = -w₀ - w₁ := by omega
  have hw1 : w₁ = -w₀ - w₂ := by omega
  constructor
  · rw [hw2] at h1
    rw [Int.sub_mul, Int.neg_mul] at h1
    rw [Int.mul_sub, Int.mul_sub]
    omega
  · rw [hw1] at h1
    rw [Int.sub_mul, Int.neg_mul] at h1
    rw [Int.mul_sub, Int.mul_sub]
    omega

theorem vander3_kernel_trivial (k₀ k₁ k₂ w₀ w₁ w₂ : Int)
    (h01 : k₀ ≠ k₁) (h02 : k₀ ≠ k₂) (h12 : k₁ ≠ k₂)
    (h0 : w₀ + w₁ + w₂ = 0)
    (h1 : w₀ * k₀ + w₁ * k₁ + w₂ * k₂ = 0)
    (h2 : w₀ * k₀ * k₀ + w₁ * k₁ * k₁ + w₂ * k₂ * k₂ = 0) :
    w₀ = 0 ∧ w₁ = 0 ∧ w₂ = 0 := by
  have hlag := vander3_lagrange_invariance k₀ k₁ k₂ w₀ w₁ w₂ h0 h1
  have hcomb : w₂ * ((k₂ - k₀) * (k₂ - k₁)) = 0 := by
    have h1a : w₀ * (k₀ - k₁) + w₂ * (k₂ - k₁) = 0 := by
      have := hlag.2
      rw [Int.mul_sub, Int.mul_sub] at this ⊢
      omega
    have h2a : w₀ * (k₀ * k₀ - k₁ * k₁) + w₂ * (k₂ * k₂ - k₁ * k₁) = 0 := by
      have hw1 : w₁ = -w₀ - w₂ := by omega
      rw [hw1] at h2
      have hexp : (-w₀ - w₂) * k₁ * k₁ = -(w₀ * (k₁ * k₁)) - w₂ * (k₁ * k₁) := by
        rw [Int.sub_mul, Int.sub_mul, Int.neg_mul, Int.neg_mul, Int.mul_assoc, Int.mul_assoc]
      rw [hexp, Int.mul_assoc w₀, Int.mul_assoc w₂] at h2
      rw [Int.mul_sub, Int.mul_sub]
      omega
    have hdiff : w₀ * ((k₀ - k₁) * (k₀ + k₁)) + w₂ * ((k₂ - k₁) * (k₂ + k₁)) = 0 := by
      have hf0 : (k₀ - k₁) * (k₀ + k₁) = k₀ * k₀ - k₁ * k₁ := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm k₁ k₀]; omega
      have hf2 : (k₂ - k₁) * (k₂ + k₁) = k₂ * k₂ - k₁ * k₁ := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm k₁ k₂]; omega
      rw [hf0, hf2]
      exact h2a
    have hmul := congrArg (fun z => z * (k₀ + k₁)) h1a
    simp only [Int.zero_mul] at hmul
    rw [Int.add_mul, Int.mul_assoc, Int.mul_assoc] at hmul
    have helim : w₂ * ((k₂ - k₁) * (k₂ + k₁)) - w₂ * ((k₂ - k₁) * (k₀ + k₁)) = 0 := by omega
    rw [← Int.mul_sub, ← Int.mul_sub] at helim
    have hsimp : (k₂ + k₁) - (k₀ + k₁) = k₂ - k₀ := by omega
    rw [hsimp, Int.mul_comm (k₂ - k₁) (k₂ - k₀)] at helim
    exact helim
  have hne : (k₂ - k₀) * (k₂ - k₁) ≠ 0 := by
    intro hz
    rcases Int.mul_eq_zero.mp hz with ha | hb <;> omega
  have hw2 : w₂ = 0 := by
    rcases Int.mul_eq_zero.mp hcomb with hw | hk
    · exact hw
    · exact absurd hk hne
  rw [hw2] at h0 h1
  simp only [Int.add_zero, Int.zero_mul] at h0 h1
  have ⟨hw0, hw1⟩ := vander2_kernel_trivial k₀ k₁ w₀ w₁ h01 h0 h1
  exact ⟨hw0, hw1, hw2⟩

/-- Minimal-support lower bound `|S| ≥ 3` for `Δ ≥ 2`:
No 2-weight support `{k₀ < k₁} ⊆ {0..n}` can annihilate moments `0` and `1`. -/
theorem min_support_2weight_cannot_d2 (n k₀ k₁ : Nat)
    (h01 : k₀ < k₁) (hk1 : k₁ ≤ n)
    (hm0 : altSign k₀ * (binom n k₀ : Int) + altSign k₁ * (binom n k₁ : Int) = 0)
    (hm1 : altSign k₀ * (binom n k₀ : Int) * (k₀ : Int) +
           altSign k₁ * (binom n k₁ : Int) * (k₁ : Int) = 0) : False := by
  have htriv := vander2_kernel_trivial (k₀ : Int) (k₁ : Int)
    (altSign k₀ * (binom n k₀ : Int)) (altSign k₁ * (binom n k₁ : Int))
    (by omega) hm0 hm1
  have hpos : 0 < binom n k₀ := binom_pos n k₀ (by omega)
  have hmul := htriv.1
  unfold altSign at hmul
  split at hmul <;> omega

/-- Minimal-support lower bound `|S| ≥ 4` for `Δ ≥ 3`:
No 3-weight support `{k₀ < k₁ < k₂} ⊆ {0..n}` can annihilate moments `0, 1, 2`. -/
theorem min_support_3weight_cannot_d3 (n k₀ k₁ k₂ : Nat)
    (h01 : k₀ < k₁) (h12 : k₁ < k₂) (hk2 : k₂ ≤ n)
    (hm0 : altSign k₀ * (binom n k₀ : Int) + altSign k₁ * (binom n k₁ : Int) +
           altSign k₂ * (binom n k₂ : Int) = 0)
    (hm1 : altSign k₀ * (binom n k₀ : Int) * (k₀ : Int) +
           altSign k₁ * (binom n k₁ : Int) * (k₁ : Int) +
           altSign k₂ * (binom n k₂ : Int) * (k₂ : Int) = 0)
    (hm2 : altSign k₀ * (binom n k₀ : Int) * (k₀ : Int) * (k₀ : Int) +
           altSign k₁ * (binom n k₁ : Int) * (k₁ : Int) * (k₁ : Int) +
           altSign k₂ * (binom n k₂ : Int) * (k₂ : Int) * (k₂ : Int) = 0) : False := by
  have htriv := vander3_kernel_trivial (k₀ : Int) (k₁ : Int) (k₂ : Int)
    (altSign k₀ * (binom n k₀ : Int)) (altSign k₁ * (binom n k₁ : Int))
    (altSign k₂ * (binom n k₂ : Int))
    (by omega) (by omega) (by omega) hm0 hm1 hm2
  have hpos : 0 < binom n k₀ := binom_pos n k₀ (by omega)
  have hmul := htriv.1
  unfold altSign at hmul
  split at hmul <;> omega

/-- Adjacent-Triple `|S| = 3`, `d = 2` Impossibility Inequality (Theorem 3.1(b)):
For every `n ≥ 3` and every `1 ≤ b ≤ n - 1`, `(b + 1) * (n - b + 1) < 4 * b * (n - b)`,
proving `C(n, b - 1) * C(n, b + 1) / C(n, b)^2 > 1/4` and ruling out `{b - 1, b, b + 1}`. -/
theorem adj_triple_d2_impossible (n b : Nat) (hn : n ≥ 3) (hb1 : 1 ≤ b) (hb2 : b + 1 ≤ n) :
    (b + 1) * (n - b + 1) < 4 * b * (n - b) := by
  have h1 : (b + 1) * (n - b + 1) = b * (n - b) + n + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  rw [h1]
  have hprod : n ≤ 2 * (b * (n - b)) := by
    if h : b = 1 then
      subst h; rw [Nat.one_mul]; omega
    else if h2 : n - b = 1 then
      rw [h2, Nat.mul_one]; omega
    else
      have hb_ge2 : b ≥ 2 := by omega
      have hnb_ge2 : n - b ≥ 2 := by omega
      have hp1 : 2 * (n - b) ≤ b * (n - b) := Nat.mul_le_mul_right (n - b) hb_ge2
      have hp2 : b * 2 ≤ b * (n - b) := Nat.mul_le_mul_left b hnb_ge2
      omega
  have hpos : b * (n - b) ≥ 2 := by
    have : 1 * (n - b) ≤ b * (n - b) := Nat.mul_le_mul_right (n - b) hb1
    have : b * 1 ≤ b * (n - b) := Nat.mul_le_mul_left b (by omega)
    omega
  have h4 : 4 * b * (n - b) = 4 * (b * (n - b)) := Nat.mul_assoc 4 b (n - b)
  rw [h4]
  omega

/-- Complete Unimodal Peak Criterion for Adjacent-Pair 4-Weight Palindromic Deficit-3
(Theorem 3.1(c)):
For every `n, a` with `2 * a + 2 ≤ n`,
`(a + 1) * (n - 2 * a) = (n - 2 * a - 2) * (n - a) ↔ (n - 2 * a - 1)^2 = n + 1`. -/
theorem deficit3_adj_peak_criterion (n a : Nat) (h : 2 * a + 2 ≤ n) :
    (a + 1) * (n - 2 * a) = (n - 2 * a - 2) * (n - a) ↔
      (n - 2 * a - 1) * (n - 2 * a - 1) = n + 1 := by
  have hu_ge : n - 2 * a - 1 ≥ 1 := by omega
  generalize hu_def : n - 2 * a - 1 = u
  have hu : u ≥ 1 := by omega
  have h1 : n - 2 * a = u + 1 := by omega
  have h2 : n - 2 * a - 2 = u - 1 := by omega
  have h3 : 2 * (a + 1) = n - u + 1 := by omega
  have h4 : 2 * (n - a) = n + u + 1 := by omega
  have hL : 2 * ((a + 1) * (u + 1)) + u * u = n * u + n + 1 := by
    have hl1 : 2 * ((a + 1) * (u + 1)) = (2 * (a + 1)) * (u + 1) :=
      (Nat.mul_assoc 2 (a + 1) (u + 1)).symm
    rw [hl1, h3]
    have hl2 : (n - u + 1) * (u + 1) + u * (u + 1) = (n + 1) * (u + 1) := by
      rw [← Nat.add_mul]
      have : n - u + 1 + u = n + 1 := by omega
      rw [this]
    have hl3 : (n + 1) * (u + 1) = n * u + n + u + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
    have hl4 : u * (u + 1) = u * u + u := by rw [Nat.mul_add, Nat.mul_one]
    rw [hl3, hl4] at hl2
    omega
  have hR : 2 * ((u - 1) * (n - a)) + n + 1 = n * u + u * u := by
    have hr1 : 2 * ((u - 1) * (n - a)) = (u - 1) * (2 * (n - a)) := by
      rw [Nat.mul_left_comm]
    rw [hr1, h4]
    have hr2 : (u - 1) * (n + u + 1) + (n + u + 1) = u * (n + u + 1) := by
      have : (u - 1) * (n + u + 1) + 1 * (n + u + 1) = (u - 1 + 1) * (n + u + 1) :=
        (Nat.add_mul (u - 1) 1 (n + u + 1)).symm
      rw [Nat.one_mul] at this
      have hu1 : u - 1 + 1 = u := by omega
      rw [hu1] at this
      exact this
    have hr3 : u * (n + u + 1) = n * u + u * u + u := by
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_comm u n]
    rw [hr3] at hr2
    omega
  rw [h2, h1]
  constructor
  · intro heq
    have h2eq : 2 * ((a + 1) * (u + 1)) = 2 * ((u - 1) * (n - a)) := congrArg (2 * ·) heq
    omega
  · intro hsq
    have h2eq : 2 * ((a + 1) * (u + 1)) = 2 * ((u - 1) * (n - a)) := by omega
    exact Nat.eq_of_mul_eq_mul_left (by omega) h2eq

/-- Exact Infinite Adjacent-Pair 4-Weight Palindromic Deficit-3 Family (Theorem 3.1(c)):
For every `r ≥ 2`, with `n = 4 * r^2 - 1` and `a = 2 * r^2 - r - 1`,
`(n - 2 * a) * C(n, a) = (n - 2 * (a + 1)) * C(n, a + 1)`. -/
theorem deficit3_adj_family_binom (r : Nat) (hr : r ≥ 2) :
    let n := 4 * r * r - 1
    let a := 2 * r * r - r - 1
    (n - 2 * a) * binom n a = (n - 2 * (a + 1)) * binom n (a + 1) := by
  have hrr : r * r ≥ 4 := Nat.mul_le_mul hr hr
  have hrr2 : 2 * r * r ≥ 2 * r + 2 := by
    have h1 : 2 * r ≤ r * r := Nat.mul_le_mul_right r hr
    have h2 : 2 * r * r = 2 * (r * r) := Nat.mul_assoc 2 r r
    omega
  have h4rr : 4 * r * r = 4 * (r * r) := Nat.mul_assoc 4 r r
  have h2rr : 2 * r * r = 2 * (r * r) := Nat.mul_assoc 2 r r
  intro n a
  have ha_le : a ≤ n := by omega
  have h2a : 2 * a + 2 ≤ n := by omega
  have hu : n - 2 * a - 1 = 2 * r := by omega
  have hsq : (n - 2 * a - 1) * (n - 2 * a - 1) = n + 1 := by
    rw [hu]
    have : 2 * r * (2 * r) = 4 * (r * r) := by
      calc 2 * r * (2 * r) = 2 * (r * (2 * r)) := Nat.mul_assoc 2 r (2 * r)
        _ = 2 * (2 * (r * r)) := by rw [Nat.mul_left_comm r 2 r]
        _ = (2 * 2) * (r * r) := (Nat.mul_assoc 2 2 (r * r)).symm
        _ = 4 * (r * r) := rfl
    omega
  have halg : (a + 1) * (n - 2 * a) = (n - 2 * a - 2) * (n - a) :=
    (deficit3_adj_peak_criterion n a h2a).mpr hsq
  have hsub : n - 2 * (a + 1) = n - 2 * a - 2 := by omega
  rw [hsub]
  have hmul : (a + 1) * ((n - 2 * a) * binom n a) =
      (a + 1) * ((n - 2 * a - 2) * binom n (a + 1)) := by
    calc (a + 1) * ((n - 2 * a) * binom n a)
        = ((a + 1) * (n - 2 * a)) * binom n a := (Nat.mul_assoc _ _ _).symm
      _ = ((n - 2 * a - 2) * (n - a)) * binom n a := by rw [halg]
      _ = (n - 2 * a - 2) * ((n - a) * binom n a) := Nat.mul_assoc _ _ _
      _ = (n - 2 * a - 2) * ((a + 1) * binom n (a + 1)) := by rw [← binom_adj_ratio n a ha_le]
      _ = (a + 1) * ((n - 2 * a - 2) * binom n (a + 1)) := Nat.mul_left_comm _ _ _
  exact Nat.eq_of_mul_eq_mul_left (Nat.succ_pos a) hmul

/-- Exact Unimodal Step Identity for 5-Weight Palindromic Deficit-4 (Theorem 3.1(d)):
With `H(m, d) = d^2 * C(2m, m - d)`, for every `m ≥ 1` and `d < m`,
`(m + d + 1) * H(m, d + 1) + (2d + 1) * d * (d + 1) * C(2m, m - d)
 = (m + d + 1) * H(m, d) + (2d + 1) * m * C(2m, m - d)`. -/
theorem deficit4_5weight_unimodal_step (m d : Nat) (hdm : d < m) :
    (m + d + 1) * ((d + 1) * (d + 1) * binom (2 * m) (m - d - 1)) +
      (2 * d + 1) * (d * (d + 1)) * binom (2 * m) (m - d) =
    (m + d + 1) * (d * d * binom (2 * m) (m - d)) +
      (2 * d + 1) * m * binom (2 * m) (m - d) := by
  have hk : m - d - 1 ≤ 2 * m := by omega
  have hrat := binom_adj_ratio (2 * m) (m - d - 1) hk
  have hk1 : m - d - 1 + 1 = m - d := by omega
  have hk2 : 2 * m - (m - d - 1) = m + d + 1 := by omega
  rw [hk1, hk2] at hrat
  have h1 : (m + d + 1) * ((d + 1) * (d + 1) * binom (2 * m) (m - d - 1)) =
      ((d + 1) * (d + 1) * (m - d)) * binom (2 * m) (m - d) := by
    calc (m + d + 1) * ((d + 1) * (d + 1) * binom (2 * m) (m - d - 1))
        = (d + 1) * (d + 1) * ((m + d + 1) * binom (2 * m) (m - d - 1)) := by
            rw [Nat.mul_left_comm]
      _ = (d + 1) * (d + 1) * ((m - d) * binom (2 * m) (m - d)) := by rw [← hrat]
      _ = ((d + 1) * (d + 1) * (m - d)) * binom (2 * m) (m - d) := (Nat.mul_assoc _ _ _).symm
  rw [h1]
  have hR1 : (m + d + 1) * (d * d * binom (2 * m) (m - d)) =
      ((m + d + 1) * (d * d)) * binom (2 * m) (m - d) := (Nat.mul_assoc _ _ _).symm
  rw [hR1, ← Nat.add_mul, ← Nat.add_mul]
  congr 1
  have hexp1 : (d + 1) * (d + 1) = d * d + 2 * d + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
  have hexp2 : (d + 1) * (d + 1) * (m - d) + (d + 1) * (d + 1) * d = (d + 1) * (d + 1) * m := by
    rw [← Nat.mul_add]
    have : m - d + d = m := by omega
    rw [this]
  have hexp3 : (d + 1) * (d + 1) * m = d * d * m + (2 * d + 1) * m := by
    rw [hexp1, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    rw [Nat.add_mul, Nat.one_mul]; omega
  have hexp4 : (m + d + 1) * (d * d) = d * d * m + (d + 1) * (d * d) := by
    have : m + d + 1 = m + (d + 1) := by omega
    rw [this, Nat.add_mul, Nat.mul_comm m (d * d)]
  have hexp5 : (2 * d + 1) * (d * (d + 1)) = (d + 1) * (d + 1) * d + (d + 1) * (d * d) := by
    have ha : (2 * d + 1) * (d * (d + 1)) = 2 * d * (d * (d + 1)) + d * (d + 1) := by
      rw [Nat.add_mul, Nat.one_mul]
    have hb : d * (d + 1) = d * d + d := by rw [Nat.mul_add, Nat.mul_one]
    have hc : (d + 1) * (d + 1) * d = (d * d + 2 * d + 1) * d := by rw [hexp1]
    have hd : (d * d + 2 * d + 1) * d = d * d * d + 2 * (d * d) + d := by
      rw [Nat.add_mul, Nat.add_mul, Nat.one_mul, Nat.mul_assoc 2 d d]
    have he : (d + 1) * (d * d) = d * d * d + d * d := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    have hf : 2 * d * (d * (d + 1)) = 2 * (d * d * d) + 2 * (d * d) := by
      rw [hb, Nat.mul_add, Nat.mul_assoc 2 d (d * d), Nat.mul_assoc d d d, Nat.mul_assoc 2 d d]
    rw [ha, hf, hb, hc, hd, he]; omega
  omega

/-- Cross-multiplied integer ratio bound for adjacent-distance 5-weight palindromic deficit-4
(Theorem 3.1(d)): for EVERY integer `d ≥ 3`, `4 * d + 2 < (d + 1) * (d + 1)`
(equivalently `(4d + 2) / (d + 1)^2 < 1`). -/
theorem deficit4_5weight_adj_ratio_lt_one (d : Nat) (hd : d ≥ 3) :
    4 * d + 2 < (d + 1) * (d + 1) := by
  have h1 : (d + 1) * (d + 1) = d * d + 2 * d + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
  have h2 : 3 * d ≤ d * d := Nat.mul_le_mul_right d hd
  omega

/-- Impossibility equation for `d_b = 1` 5-weight palindromic deficit-4 (Theorem 3.1(d)):
For every `m ≥ 3` and every `da : Nat`, `da * da * (m - 1) ≠ 2 * m`. -/
theorem deficit4_5weight_db1_impossible (m da : Nat) (hm : m ≥ 3) :
    da * da * (m - 1) ≠ 2 * m := by
  intro heq
  by_cases h0 : da = 0
  · subst h0; simp at heq; omega
  · by_cases h1 : da = 1
    · subst h1; simp at heq; omega
    · have hda : da ≥ 2 := by omega
      have hsq : da * da ≥ 4 := Nat.mul_le_mul hda hda
      have hmul : 4 * (m - 1) ≤ da * da * (m - 1) := Nat.mul_le_mul_right (m - 1) hsq
      omega

/-! ## Section 4: Composite-(n+1) Construction, Ballot-Difference Reduction, and Mod-p/Mod-2 Congruences -/

/-- Unconditional 3-Weight Deficit-1 Identity for all `n = 3m - 1` (`3 ∣ (n + 1)`, Theorem 4.1(a)):
For every `m ≥ 1`, `C(3m - 1, m - 1) + C(3m - 1, 2m) = C(3m - 1, m)`. -/
theorem composite_mod3_3weight_identity (m : Nat) (hm : m ≥ 1) :
    binom (3 * m - 1) (m - 1) + binom (3 * m - 1) (2 * m) = binom (3 * m - 1) m := by
  have hsym : binom (3 * m - 1) (2 * m) = binom (3 * m - 1) (m - 1) := by
    have h1 : 3 * m - 1 - (m - 1) = 2 * m := by omega
    rw [← h1]
    exact binom_symm (3 * m - 1) (m - 1) (by omega)
  rw [hsym]
  have hrat := binom_adj_ratio (3 * m - 1) (m - 1) (by omega)
  have h1 : m - 1 + 1 = m := by omega
  have h2 : 3 * m - 1 - (m - 1) = 2 * m := by omega
  rw [h1, h2] at hrat
  have h3 : m * binom (3 * m - 1) m = m * (binom (3 * m - 1) (m - 1) + binom (3 * m - 1) (m - 1)) := by
    rw [hrat, Nat.mul_add]
    have : 2 * m * binom (3 * m - 1) (m - 1) =
        m * binom (3 * m - 1) (m - 1) + m * binom (3 * m - 1) (m - 1) := by
      have : 2 * m = m + m := by omega
      rw [this, Nat.add_mul]
    exact this
  exact (Nat.eq_of_mul_eq_mul_left (by omega) h3).symm

/-- Exact Ballot-Difference Identity for odd `n = 2m + 1` (Theorem 4.1(b)):
For every `m ≥ 0` and `1 ≤ k ≤ m`,
`(2m + 1 - 2k) * C(2m + 1, k) + (2m + 1) * C(2m, k - 1) = (2m + 1) * C(2m, k)`. -/
theorem ballot_diff_identity (m k : Nat) (hk1 : 1 ≤ k) (hk2 : k ≤ m) :
    (2 * m + 1 - 2 * k) * binom (2 * m + 1) k + (2 * m + 1) * binom (2 * m) (k - 1) =
      (2 * m + 1) * binom (2 * m) k := by
  cases k with
  | zero => omega
  | succ k' =>
    have habs := succ_mul_binom_succ (2 * m) k'
    have hpas : binom (2 * m + 1) (k' + 1) = binom (2 * m) k' + binom (2 * m) (k' + 1) := rfl
    have hsub : k' + 1 - 1 = k' := by omega
    rw [hsub]
    have hsplit : (2 * m + 1 - 2 * (k' + 1)) * binom (2 * m + 1) (k' + 1) +
        2 * (k' + 1) * binom (2 * m + 1) (k' + 1) =
        (2 * m + 1) * binom (2 * m + 1) (k' + 1) := by
      rw [← Nat.add_mul]
      have : 2 * m + 1 - 2 * (k' + 1) + 2 * (k' + 1) = 2 * m + 1 := by omega
      rw [this]
    have h2k : 2 * (k' + 1) * binom (2 * m + 1) (k' + 1) =
        2 * ((2 * m + 1) * binom (2 * m) k') := by
      rw [Nat.mul_assoc 2 (k' + 1), habs]
    have hp2 : (2 * m + 1) * binom (2 * m + 1) (k' + 1) =
        (2 * m + 1) * binom (2 * m) k' + (2 * m + 1) * binom (2 * m) (k' + 1) := by
      rw [hpas, Nat.mul_add]
    rw [h2k, hp2] at hsplit
    omega

/-- Reduced ballot-difference sum for palindromic `g` on odd `n = 2m + 1`:
`B_m(g) = g(0) + ∑_{k=1}^m (-1)^k * (C(2m, k) - C(2m, k - 1)) * g(k)`. -/
def ballotSum (m : Nat) (g : Nat → Int) : Int :=
  g 0 + sumRange (fun k =>
    if k == 0 then 0
    else altSign k * ((binom (2 * m) k : Int) - (binom (2 * m) (k - 1) : Int)) * g k) m

private theorem sumRangeNat_mod2_congr (f g : Nat → Nat) (m : Nat)
    (h : ∀ j, j ≤ m → f j % 2 = g j % 2) :
    sumRangeNat f m % 2 = sumRangeNat g m % 2 := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [sumRangeNat]
    have h1 := ih (fun j hj => h j (by omega))
    have h2 := h (m + 1) (Nat.le_refl _)
    omega

private theorem sumRangeNat_single_mod2 (f : Nat → Nat) (m idx : Nat)
    (hidx : idx ≤ m) (hother : ∀ j, j ≤ m → j ≠ idx → f j % 2 = 0) :
    sumRangeNat f m % 2 = f idx % 2 := by
  induction m with
  | zero =>
    have hi : idx = 0 := by omega
    subst hi; rfl
  | succ m ih =>
    simp only [sumRangeNat]
    by_cases heq : idx = m + 1
    · subst heq
      have hzero : sumRangeNat f m % 2 = 0 := by
        rw [sumRangeNat_mod2_congr f (fun _ => 0) m (fun j hj => hother j (by omega) (by omega)),
            sumRangeNat_zero]
      omega
    · have h1 := ih (by omega) (fun j hj hne => hother j (by omega) hne)
      have h2 := hother (m + 1) (Nat.le_refl _) (by omega)
      omega

/-- Universal Mod-2 Lucas Congruence for `n = 2^a - 1`:
For every `a, k : Nat` with `k ≤ 2^a - 1`, `C(2^a - 1, k)` is odd. -/
theorem binom_pow2_sub_one_odd (a : Nat) :
    ∀ k, k ≤ 2 ^ a - 1 → binom (2 ^ a - 1) k % 2 = 1 := by
  induction a with
  | zero =>
    intro k hk
    have hk0 : k = 0 := by omega
    subst hk0; rfl
  | succ a ih =>
    have hpow_pos : 1 ≤ 2 ^ a := Nat.one_le_pow a 2 (by omega)
    have hpow_succ : 2 ^ (a + 1) = 2 ^ a + 2 ^ a := by
      rw [Nat.pow_succ]; omega
    have heven : ∀ j, 1 ≤ j → j < 2 ^ a → binom (2 ^ a) j % 2 = 0 := by
      intro j hj1 hj2
      cases j with
      | zero => omega
      | succ j' =>
        have hsub : 2 ^ a = (2 ^ a - 1) + 1 := by omega
        rw [hsub]
        change (binom (2 ^ a - 1) j' + binom (2 ^ a - 1) (j' + 1)) % 2 = 0
        have h1 := ih j' (by omega)
        have h2 := ih (j' + 1) (by omega)
        omega
    intro k hk
    have hsplit : 2 ^ (a + 1) - 1 = 2 ^ a + (2 ^ a - 1) := by omega
    rw [hsplit, binom_vandermonde (2 ^ a) (2 ^ a - 1) k]
    by_cases hlt : k < 2 ^ a
    · rw [sumRangeNat_single_mod2 _ k 0 (Nat.zero_le k)]
      · simp only [binom, Nat.sub_zero, Nat.one_mul]
        exact ih k (by omega)
      · intro j hj hne
        have hj1 : 1 ≤ j := by omega
        have hj2 : j < 2 ^ a := by omega
        have hj_ev := heven j hj1 hj2
        have hmul : (binom (2 ^ a) j * binom (2 ^ a - 1) (k - j)) % 2 =
            ((binom (2 ^ a) j % 2) * (binom (2 ^ a - 1) (k - j) % 2)) % 2 := Nat.mul_mod _ _ 2
        rw [hmul, hj_ev]; simp
    · rw [sumRangeNat_single_mod2 _ k (2 ^ a) (by omega)]
      · rw [binom_self, Nat.one_mul]
        exact ih (k - 2 ^ a) (by omega)
      · intro j hj hne
        by_cases hj0 : j = 0
        · subst hj0
          rw [Nat.sub_zero, binom_gt_zero (2 ^ a - 1) k (by omega), Nat.mul_zero]
        · by_cases hjlt : j < 2 ^ a
          · have hj_ev := heven j (by omega) hjlt
            have hmul : (binom (2 ^ a) j * binom (2 ^ a - 1) (k - j)) % 2 =
                ((binom (2 ^ a) j % 2) * (binom (2 ^ a - 1) (k - j) % 2)) % 2 := Nat.mul_mod _ _ 2
            rw [hmul, hj_ev]; simp
          · have hjgt : 2 ^ a < j := by omega
            rw [binom_gt_zero (2 ^ a) j hjgt, Nat.zero_mul]

/-- Universal Mod-2 Lucas Congruence for `n = 2^a`:
For every `a : Nat` and `1 ≤ k < 2^a`, `C(2^a, k)` is even. -/
theorem binom_pow2_even (a k : Nat) (hk1 : 1 ≤ k) (hk2 : k < 2 ^ a) :
    binom (2 ^ a) k % 2 = 0 := by
  have hpow_pos : 1 ≤ 2 ^ a := Nat.one_le_pow a 2 (by omega)
  cases k with
  | zero => omega
  | succ k' =>
    have hsub : 2 ^ a = (2 ^ a - 1) + 1 := by omega
    rw [hsub]
    change (binom (2 ^ a - 1) k' + binom (2 ^ a - 1) (k' + 1)) % 2 = 0
    have h1 := binom_pow2_sub_one_odd a k' (by omega)
    have h2 := binom_pow2_sub_one_odd a (k' + 1) (by omega)
    omega

/-- Universal Mod-2 Lucas Congruence for `n = 2^a - 2`:
For every `a ≥ 1` and `k ≤ 2^a - 2`, `C(2^a - 2, k) % 2 = 1` if `k` is even and `0` if `k` is odd. -/
theorem binom_pow2_sub_two_parity (a : Nat) (ha : a ≥ 1) :
    ∀ k, k ≤ 2 ^ a - 2 → binom (2 ^ a - 2) k % 2 = if k % 2 == 0 then 1 else 0 := by
  have hpow_ge2 : 2 ≤ 2 ^ a := by
    have : 2 ^ 1 ≤ 2 ^ a := Nat.pow_le_pow_right (by omega) ha
    omega
  intro k
  induction k with
  | zero =>
    intro _
    simp [binom]
  | succ k ih =>
    intro hk
    have hstep : 2 ^ a - 1 = (2 ^ a - 2) + 1 := by omega
    have hodd := binom_pow2_sub_one_odd a (k + 1) (by omega)
    rw [hstep] at hodd
    change (binom (2 ^ a - 2) k + binom (2 ^ a - 2) (k + 1)) % 2 = 1 at hodd
    have hprev := ih (by omega)
    have hk2 : k % 2 = 0 ∨ k % 2 = 1 := by omega
    rcases hk2 with hk2 | hk2
    · have hk1 : (k + 1) % 2 = 1 := by omega
      simp only [hk2, hk1] at hprev ⊢
      simp at hprev ⊢; omega
    · have hk1 : (k + 1) % 2 = 0 := by omega
      simp only [hk2, hk1] at hprev ⊢
      simp at hprev ⊢; omega

private theorem sumRange_even_zero (f : Nat → Int) (m : Nat)
    (h : ∀ k, k ≤ m → f k % 2 = 0) : sumRange f m % 2 = 0 := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [sumRange]
    have h1 := ih (fun k hk => h k (by omega))
    have h2 := h (m + 1) (Nat.le_refl _)
    omega

private theorem sumRange_mod2_congr (f g : Nat → Int) (m : Nat)
    (h : ∀ k, k ≤ m → f k % 2 = g k % 2) : sumRange f m % 2 = sumRange g m % 2 := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [sumRange]
    have h1 := ih (fun k hk => h k (by omega))
    have h2 := h (m + 1) (Nat.le_refl _)
    omega

/-- Theorem 4.1(b)(ii) (Universal Fermat-Type Mod-2 Obstruction for `n = 2^a + 1`, `a ≥ 2`):
For every `a ≥ 2` and every `{0, 1}`-valued half-spectrum `g`,
if `ballotSum (2^(a-1)) g = 0` then `g 0 = g 1`. -/
theorem fermat_ballot_mod2_obstruction (a : Nat) (ha : a ≥ 2) (g : Nat → Int)
    (hg0 : g 0 = 0 ∨ g 0 = 1) (hg1 : g 1 = 0 ∨ g 1 = 1)
    (hbal : ballotSum (2 ^ (a - 1)) g = 0) :
    g 0 = g 1 := by
  have h2m : 2 * 2 ^ (a - 1) = 2 ^ a := by
    have ha1 : a = (a - 1) + 1 := by omega
    have hpow : 2 ^ a = 2 ^ (a - 1) * 2 := by
      calc 2 ^ a = 2 ^ ((a - 1) + 1) := by rw [← ha1]
        _ = 2 ^ (a - 1) * 2 := Nat.pow_succ 2 (a - 1)
    omega
  have hm_ge2 : 2 ≤ 2 ^ (a - 1) := by
    have : 2 ^ 1 ≤ 2 ^ (a - 1) := Nat.pow_le_pow_right (by omega) (by omega)
    omega
  have hm_lt : 2 ^ (a - 1) < 2 ^ a := by omega
  unfold ballotSum at hbal
  let term : Nat → Int := fun k =>
    if k == 0 then 0
    else altSign k * ((binom (2 * 2 ^ (a - 1)) k : Int) -
                      (binom (2 * 2 ^ (a - 1)) (k - 1) : Int)) * g k
  have hsum_mod : sumRange term (2 ^ (a - 1)) % 2 = g 1 % 2 := by
    let target : Nat → Int := fun k => if k == 1 then g 1 else 0
    have hcongr : sumRange term (2 ^ (a - 1)) % 2 = sumRange target (2 ^ (a - 1)) % 2 := by
      apply sumRange_mod2_congr
      intro k hk
      by_cases hk0 : k = 0
      · subst hk0; simp [term, target]
      · by_cases hk1 : k = 1
        · subst hk1
          have h0 : binom (2 ^ a) 0 = 1 := by cases (2 ^ a) <;> rfl
          have hpow_even : (2 ^ a : Nat) % 2 = 0 := by rw [← h2m]; omega
          have hterm1 : term 1 = -(((2 ^ a : Nat) : Int) - 1) * g 1 := by
            simp only [term, h2m, binom_one, h0, altSign]
            simp
          have htarg1 : target 1 = g 1 := by simp [target]
          rw [hterm1, htarg1]
          rcases hg1 with h1 | h1 <;> (rw [h1]; omega)
        · have hk2 : 2 ≤ k := by omega
          have hev1 : binom (2 ^ a) k % 2 = 0 := binom_pow2_even a k (by omega) (by omega)
          have hev2 : binom (2 ^ a) (k - 1) % 2 = 0 := binom_pow2_even a (k - 1) (by omega) (by omega)
          have hdiff_ev : ((binom (2 * 2 ^ (a - 1)) k : Int) -
                           (binom (2 * 2 ^ (a - 1)) (k - 1) : Int)) % 2 = 0 := by
            rw [h2m]; omega
          have htarget0 : target k = 0 := by simp [target, hk1]
          rw [htarget0]
          have hterm_eq : term k =
              altSign k * ((binom (2 * 2 ^ (a - 1)) k : Int) -
                           (binom (2 * 2 ^ (a - 1)) (k - 1) : Int)) * g k := by
            simp [term, hk0]
          rw [hterm_eq]
          have hdiv : (2 : Int) ∣ ((binom (2 * 2 ^ (a - 1)) k : Int) -
                                   (binom (2 * 2 ^ (a - 1)) (k - 1) : Int)) :=
            Int.dvd_of_emod_eq_zero hdiff_ev
          rcases hdiv with ⟨q, hq⟩
          rw [hq]
          have hfac : altSign k * (2 * q) * g k = 2 * (altSign k * q * g k) := by
            rw [Int.mul_left_comm (altSign k) 2 q, Int.mul_assoc]
          rw [hfac]
          exact Int.mul_emod_right 2 _
    have ht_eval : ∀ m, 1 ≤ m → sumRange target m = g 1 := by
      intro m hm
      induction m with
      | zero => omega
      | succ m ihm =>
        simp only [sumRange]
        by_cases hm0 : m = 0
        · subst hm0; simp [sumRange, target]
        · rw [ihm (by omega)]
          have : target (m + 1) = 0 := by simp [target, hm0]
          rw [this, Int.add_zero]
    rw [hcongr, ht_eval (2 ^ (a - 1)) (by omega)]
  change g 0 + sumRange term (2 ^ (a - 1)) = 0 at hbal
  rcases hg0 with h0 | h0 <;> rcases hg1 with h1 | h1
  · rw [h0, h1]
  · rw [h0] at hbal; rw [h1] at hsum_mod; omega
  · rw [h0] at hbal; rw [h1] at hsum_mod; omega
  · rw [h0, h1]

/-- Theorem 4.1(b)(iii) (Universal Mersenne-Type Mod-4 Obstruction for `n = 2^a - 1`, `a ≥ 2`):
For every `a ≥ 2` and every `g : Nat → Int`, if `ballotSum (2^(a-1) - 1) g = 0` then
`(2 * sumRange g (2^(a-1) - 1)) % 4 = 0` (so `|S| ≡ 0 (mod 4)` for any palindromic witness). -/
theorem mersenne_ballot_mod4_obstruction (a : Nat) (ha : a ≥ 2) (g : Nat → Int)
    (hbal : ballotSum (2 ^ (a - 1) - 1) g = 0) :
    (2 * sumRange g (2 ^ (a - 1) - 1)) % 4 = 0 := by
  have hpow_ge2 : 2 ≤ 2 ^ (a - 1) := by
    have : 2 ^ 1 ≤ 2 ^ (a - 1) := Nat.pow_le_pow_right (by omega) (by omega)
    omega
  have h2m : 2 * (2 ^ (a - 1) - 1) = 2 ^ a - 2 := by
    have ha1 : a = (a - 1) + 1 := by omega
    have hpow : 2 ^ a = 2 * 2 ^ (a - 1) := by
      calc 2 ^ a = 2 ^ ((a - 1) + 1) := by rw [← ha1]
        _ = 2 ^ (a - 1) * 2 := Nat.pow_succ 2 (a - 1)
        _ = 2 * 2 ^ (a - 1) := Nat.mul_comm _ _
    omega
  unfold ballotSum at hbal
  let m := 2 ^ (a - 1) - 1
  let term : Nat → Int := fun k =>
    if k == 0 then 0
    else altSign k * ((binom (2 * m) k : Int) - (binom (2 * m) (k - 1) : Int)) * g k
  have hmod : (g 0 + sumRange term m) % 2 = sumRange g m % 2 := by
    let g_tail : Nat → Int := fun k => if k == 0 then 0 else g k
    have hsplit : ∀ r, sumRange g r = g 0 + sumRange g_tail r := by
      intro r
      induction r with
      | zero => simp [sumRange, g_tail]
      | succ k ihk =>
        simp only [sumRange]
        have hgt : g_tail (k + 1) = g (k + 1) := by simp [g_tail]
        rw [hgt, ihk]; omega
    rw [hsplit m]
    have hcongr : sumRange term m % 2 = sumRange g_tail m % 2 := by
      apply sumRange_mod2_congr
      intro k hk
      by_cases hk0 : k = 0
      · subst hk0; simp [term, g_tail]
      · have hk1 : 1 ≤ k := by omega
        have hstep : 2 ^ a - 1 = (2 ^ a - 2) + 1 := by omega
        have hodd_pas : binom (2 ^ a - 1) k % 2 = 1 :=
          binom_pow2_sub_one_odd a k (by omega)
        rw [hstep] at hodd_pas
        cases k with
        | zero => omega
        | succ k' =>
          have hpas : binom ((2 ^ a - 2) + 1) (k' + 1) =
              binom (2 ^ a - 2) k' + binom (2 ^ a - 2) (k' + 1) := rfl
          rw [hpas] at hodd_pas
          have hsub_odd : (altSign (k' + 1) * ((binom (2 * m) (k' + 1) : Int) -
                                               (binom (2 * m) k' : Int))) % 2 = 1 := by
            have h2m' : 2 * m = 2 ^ a - 2 := h2m
            rw [h2m']
            unfold altSign
            split <;> omega
          have hterm_eq : term (k' + 1) =
              (altSign (k' + 1) * ((binom (2 * m) (k' + 1) : Int) -
                                   (binom (2 * m) k' : Int))) * g (k' + 1) := by
            simp [term]
          have hgtail_eq : g_tail (k' + 1) = g (k' + 1) := by simp [g_tail]
          rw [hterm_eq, hgtail_eq]
          have hcoeff : altSign (k' + 1) * ((binom (2 * m) (k' + 1) : Int) -
                                            (binom (2 * m) k' : Int)) =
              2 * ((altSign (k' + 1) * ((binom (2 * m) (k' + 1) : Int) -
                                        (binom (2 * m) k' : Int))) / 2) + 1 := by
            omega
          rw [hcoeff, Int.add_mul, Int.one_mul, Int.mul_assoc]
          omega
    omega
  change g 0 + sumRange term m = 0 at hbal
  rw [hbal] at hmod
  change (2 * sumRange g m) % 4 = 0
  omega

/-- Standard primality predicate on `Nat`. -/
def IsPrime (p : Nat) : Prop :=
  p ≥ 2 ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

private theorem prime_dvd_mul {p a b : Nat} (hp : IsPrime p) (hdvd : p ∣ a * b) :
    p ∣ a ∨ p ∣ b := by
  by_cases ha : p ∣ a
  · exact Or.inl ha
  · right
    have hgcd_dvd : Nat.gcd p a ∣ p := Nat.gcd_dvd_left p a
    have hgcd_one : Nat.gcd p a = 1 := by
      rcases hp.2 _ hgcd_dvd with h1 | hp'
      · exact h1
      · have : p ∣ a := hp' ▸ Nat.gcd_dvd_right p a
        exact absurd this ha
    have hmul_gcd : Nat.gcd (p * b) (a * b) = b := by
      rw [Nat.gcd_mul_right, hgcd_one, Nat.one_mul]
    have h1 : p ∣ p * b := Nat.dvd_mul_right p b
    have h2 : p ∣ Nat.gcd (p * b) (a * b) := Nat.dvd_gcd h1 hdvd
    rw [hmul_gcd] at h2
    exact h2

private theorem prime_dvd_mul_int {p : Nat} {a b : Int} (hp : IsPrime p)
    (hdvd : (p : Int) ∣ a * b) : (p : Int) ∣ a ∨ (p : Int) ∣ b := by
  have hnat : p ∣ a.natAbs * b.natAbs := by
    rw [← Int.natAbs_mul]
    exact Int.ofNat_dvd_left.mp hdvd
  rcases prime_dvd_mul hp hnat with ha | hb
  · exact Or.inl (Int.ofNat_dvd_left.mpr ha)
  · exact Or.inr (Int.ofNat_dvd_left.mpr hb)

/-- Universal Mod-p Binomial Congruence for `n = p - 1` (`p` prime):
For every prime `p` and every `0 ≤ k ≤ p - 1`, `p ∣ (C(p - 1, k) - (-1)^k)`. -/
theorem binom_prime_sub_one_mod (p : Nat) (hp : IsPrime p) :
    ∀ k, k ≤ p - 1 → (p : Int) ∣ ((binom (p - 1) k : Int) - altSign k) := by
  have hp2 : p ≥ 2 := hp.1
  intro k
  induction k with
  | zero =>
    intro _
    simp [binom, altSign]
  | succ k ih =>
    intro hk
    have hprev := ih (by omega)
    have hrat := binom_adj_ratio (p - 1) k (by omega)
    have hrat_int : ((k + 1 : Nat) : Int) * (binom (p - 1) (k + 1) : Int) =
        ((p - 1 - k : Nat) : Int) * (binom (p - 1) k : Int) := by
      have := congrArg (fun x : Nat => (x : Int)) hrat
      simpa [Int.natCast_mul] using this
    have hsub_cast : ((p - 1 - k : Nat) : Int) = (p : Int) - ((k + 1 : Nat) : Int) := by
      have hle : k + 1 ≤ p := by omega
      have : p - 1 - k = p - (k + 1) := by omega
      rw [this]
      exact Int.ofNat_sub hle
    have halg : ((k + 1 : Nat) : Int) * ((binom (p - 1) (k + 1) : Int) - altSign (k + 1)) =
        (p : Int) * (binom (p - 1) k : Int) -
        ((k + 1 : Nat) : Int) * ((binom (p - 1) k : Int) - altSign k) := by
      rw [Int.mul_sub, hrat_int, hsub_cast, Int.sub_mul, altSign_succ, Int.mul_neg, Int.mul_sub]
      omega
    have hdvd_rhs : (p : Int) ∣ (((k + 1 : Nat) : Int) *
        ((binom (p - 1) (k + 1) : Int) - altSign (k + 1))) := by
      rw [halg]
      have h1 : (p : Int) ∣ (p : Int) * (binom (p - 1) k : Int) := Int.dvd_mul_right _ _
      have h2 : (p : Int) ∣ ((k + 1 : Nat) : Int) * ((binom (p - 1) k : Int) - altSign k) :=
        Int.dvd_mul_of_dvd_right hprev
      exact Int.dvd_sub h1 h2
    rcases prime_dvd_mul_int hp hdvd_rhs with hk_dvd | hres
    · have hnat : p ∣ k + 1 := Int.ofNat_dvd.mp hk_dvd
      have hle : p ≤ k + 1 := Nat.le_of_dvd (Nat.succ_pos k) hnat
      omega
    · exact hres

private theorem sumRange_dvd_int (p : Nat) (f : Nat → Int) (m : Nat)
    (h : ∀ k, k ≤ m → (p : Int) ∣ f k) : (p : Int) ∣ sumRange f m := by
  induction m with
  | zero => exact h 0 (Nat.le_refl 0)
  | succ m ih =>
    simp only [sumRange]
    exact Int.dvd_add (ih (fun k hk => h k (by omega))) (h (m + 1) (Nat.le_refl _))

private theorem sumRange_bool_bounds (g : Nat → Int) (m : Nat)
    (hbool : ∀ k, k ≤ m → g k = 0 ∨ g k = 1) :
    0 ≤ sumRange g m ∧ sumRange g m ≤ (m : Int) + 1 := by
  induction m with
  | zero =>
    simp only [sumRange]
    rcases hbool 0 (Nat.le_refl 0) with h | h <;> omega
  | succ m ih =>
    simp only [sumRange]
    have ⟨hlo, hhi⟩ := ih (fun k hk => hbool k (by omega))
    rcases hbool (m + 1) (Nat.le_refl _) with h | h <;> omega

private theorem sumRange_bool_eq_zero (g : Nat → Int) (m : Nat)
    (hbool : ∀ k, k ≤ m → g k = 0 ∨ g k = 1) (hsum : sumRange g m = 0) :
    ∀ k, k ≤ m → g k = 0 := by
  induction m with
  | zero =>
    intro k hk
    have hk0 : k = 0 := by omega
    subst hk0; exact hsum
  | succ m ih =>
    simp only [sumRange] at hsum
    have ⟨hlo, _⟩ := sumRange_bool_bounds g m (fun k hk => hbool k (by omega))
    have hlast : g (m + 1) = 0 := by
      rcases hbool (m + 1) (Nat.le_refl _) with h | h <;> omega
    have hrest : sumRange g m = 0 := by omega
    intro k hk
    by_cases heq : k = m + 1
    · subst heq; exact hlast
    · exact ih (fun j hj => hbool j (by omega)) hrest k (by omega)

private theorem sumRange_bool_eq_full (g : Nat → Int) (m : Nat)
    (hbool : ∀ k, k ≤ m → g k = 0 ∨ g k = 1) (hsum : sumRange g m = (m : Int) + 1) :
    ∀ k, k ≤ m → g k = 1 := by
  induction m with
  | zero =>
    intro k hk
    have hk0 : k = 0 := by omega
    subst hk0; exact hsum
  | succ m ih =>
    simp only [sumRange] at hsum
    have ⟨_, hhi⟩ := sumRange_bool_bounds g m (fun k hk => hbool k (by omega))
    have hlast : g (m + 1) = 1 := by
      rcases hbool (m + 1) (Nat.le_refl _) with h | h <;> omega
    have hrest : sumRange g m = (m : Int) + 1 := by omega
    intro k hk
    by_cases heq : k = m + 1
    · subst heq; exact hlast
    · exact ih (fun j hj => hbool j (by omega)) hrest k (by omega)

/-- Theorem 4.1(b)(i) (Universal Odd-Prime Palindromic Deficit-3 Obstruction):
For every odd prime `p = 2m + 1` and every `{0, 1}`-valued palindromic half-spectrum `g`,
if `ballotSum m g = 0` then `g` is constant (`∀ k ≤ m, g k = 0` or `∀ k ≤ m, g k = 1`).
Consequently, no non-constant palindromic function on an odd prime number of variables has `Δ ≥ 3`. -/
theorem odd_prime_no_palindromic_deficit3 (m : Nat) (hp : IsPrime (2 * m + 1))
    (g : Nat → Int) (hbool : ∀ k, k ≤ m → g k = 0 ∨ g k = 1)
    (hbal : ballotSum m g = 0) :
    (∀ k, k ≤ m → g k = 0) ∨ (∀ k, k ≤ m → g k = 1) := by
  let p := 2 * m + 1
  have hp_sub : p - 1 = 2 * m := by omega
  let diffTerm : Nat → Int := fun k =>
    if k == 0 then 0
    else (altSign k * ((binom (2 * m) k : Int) - (binom (2 * m) (k - 1) : Int)) - 2) * g k
  have hdiff_dvd : (p : Int) ∣ sumRange diffTerm m := by
    apply sumRange_dvd_int
    intro k hk
    by_cases hk0 : k = 0
    · subst hk0; simp [diffTerm]
    · have hk1 : 1 ≤ k := by omega
      have h1 := binom_prime_sub_one_mod p hp k (by omega)
      have h2 := binom_prime_sub_one_mod p hp (k - 1) (by omega)
      rw [hp_sub] at h1 h2
      have hcomb : altSign k * ((binom (2 * m) k : Int) - (binom (2 * m) (k - 1) : Int)) - 2 =
          altSign k * (((binom (2 * m) k : Int) - altSign k) -
                       ((binom (2 * m) (k - 1) : Int) - altSign (k - 1))) := by
        have hkm1 : k = (k - 1) + 1 := by omega
        have hsign_opp : altSign k * altSign (k - 1) = -1 := by
          calc altSign k * altSign (k - 1)
              = altSign ((k - 1) + 1) * altSign (k - 1) := by rw [← hkm1]
            _ = (-altSign (k - 1)) * altSign (k - 1) := by rw [altSign_succ]
            _ = -(altSign (k - 1) * altSign (k - 1)) := Int.neg_mul _ _
            _ = -1 := by rw [altSign_mul_self]
        rw [Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub, altSign_mul_self, hsign_opp]
        omega
      have hdvd_coeff : (p : Int) ∣
          (altSign k * ((binom (2 * m) k : Int) - (binom (2 * m) (k - 1) : Int)) - 2) := by
        rw [hcomb]
        exact Int.dvd_mul_of_dvd_right (Int.dvd_sub h1 h2)
      have hdt : diffTerm k =
          (altSign k * ((binom (2 * m) k : Int) - (binom (2 * m) (k - 1) : Int)) - 2) * g k := by
        simp [diffTerm, hk0]
      rw [hdt]
      exact Int.dvd_mul_of_dvd_left hdvd_coeff
  have hdecomp : ballotSum m g - (2 * sumRange g m - g 0) = sumRange diffTerm m := by
    unfold ballotSum
    have haux : ∀ r,
        sumRange (fun k => if k == 0 then 0
          else altSign k * ((binom (2 * m) k : Int) - (binom (2 * m) (k - 1) : Int)) * g k) r -
        (2 * sumRange g r - 2 * g 0) = sumRange diffTerm r := by
      intro r
      induction r with
      | zero => simp [sumRange, diffTerm]
      | succ r ihr =>
        simp only [sumRange]
        have hdt1 : diffTerm (r + 1) =
            (altSign (r + 1) * ((binom (2 * m) (r + 1) : Int) - (binom (2 * m) r : Int)) - 2) * g (r + 1) := by
          simp [diffTerm]
        have hsub : (altSign (r + 1) * ((binom (2 * m) (r + 1) : Int) - (binom (2 * m) r : Int)) - 2) * g (r + 1) =
            altSign (r + 1) * ((binom (2 * m) (r + 1) : Int) - (binom (2 * m) r : Int)) * g (r + 1) - 2 * g (r + 1) :=
          Int.sub_mul _ _ _
        have hr1 : r + 1 - 1 = r := by omega
        have hite : (if (r + 1 == 0) = true then (0 : Int) else
            altSign (r + 1) * ((binom (2 * m) (r + 1) : Int) - (binom (2 * m) (r + 1 - 1) : Int)) * g (r + 1)) =
            altSign (r + 1) * ((binom (2 * m) (r + 1) : Int) - (binom (2 * m) r : Int)) * g (r + 1) := by
          simp [hr1]
        rw [hdt1, hite, hsub]
        omega
    have hm_aux := haux m
    omega
  rw [hbal] at hdecomp
  have hdvd_target : (p : Int) ∣ (2 * sumRange g m - g 0) := by
    have hneg : (p : Int) ∣ (-(2 * sumRange g m - g 0)) := by
      have : -(2 * sumRange g m - g 0) = sumRange diffTerm m := by omega
      rw [this]; exact hdiff_dvd
    exact Int.dvd_neg.mp hneg
  have ⟨hlo, hhi⟩ := sumRange_bool_bounds g m hbool
  rcases hbool 0 (Nat.zero_le m) with hg0 | hg0
  · left
    rw [hg0, Int.sub_zero] at hdvd_target
    have hsum_le : sumRange g m ≤ (m : Int) := by
      have haux : ∀ r, (∀ k, k ≤ r → g k = 0 ∨ g k = 1) → g 0 = 0 → sumRange g r ≤ (r : Int) := by
        intro r hr hg0'
        induction r with
        | zero => simp [sumRange, hg0']
        | succ r ihr =>
          simp only [sumRange]
          have h1 := ihr (fun k hk => hr k (by omega))
          rcases hr (r + 1) (Nat.le_refl _) with h | h <;> omega
      exact haux m hbool hg0
    rcases hdvd_target with ⟨q, hq⟩
    have hq0 : q = 0 := by
      by_cases hq_pos : q ≥ 1
      · have : (p : Int) * 1 ≤ (p : Int) * q := Int.mul_le_mul_of_nonneg_left hq_pos (by omega)
        omega
      · by_cases hq_neg : q ≤ -1
        · have : (p : Int) * q ≤ (p : Int) * (-1) := Int.mul_le_mul_of_nonneg_left hq_neg (by omega)
          omega
        · omega
    subst hq0
    have hsum0 : sumRange g m = 0 := by omega
    exact sumRange_bool_eq_zero g m hbool hsum0
  · right
    rw [hg0] at hdvd_target
    have hsum_ge1 : 1 ≤ sumRange g m := by
      have haux : ∀ r, (∀ k, k ≤ r → g k = 0 ∨ g k = 1) → g 0 = 1 → 1 ≤ sumRange g r := by
        intro r hr hg0'
        induction r with
        | zero => simp [sumRange, hg0']
        | succ r ihr =>
          simp only [sumRange]
          have h1 := ihr (fun k hk => hr k (by omega))
          rcases hr (r + 1) (Nat.le_refl _) with h | h <;> omega
      exact haux m hbool hg0
    rcases hdvd_target with ⟨q, hq⟩
    have hq1 : q = 1 := by
      by_cases hq_ge2 : q ≥ 2
      · have : (p : Int) * 2 ≤ (p : Int) * q := Int.mul_le_mul_of_nonneg_left hq_ge2 (by omega)
        omega
      · by_cases hq_le0 : q ≤ 0
        · have : (p : Int) * q ≤ (p : Int) * 0 := Int.mul_le_mul_of_nonneg_left hq_le0 (by omega)
          omega
        · omega
    subst hq1
    have hsum_full : sumRange g m = (m : Int) + 1 := by omega
    exact sumRange_bool_eq_full g m hbool hsum_full

/-! ## Section 5: Kernel-Reduced Finite Witnesses -/

/-- Fast O(n^2) Pascal-row generator using pure `Nat.add` (zero `Nat.div`). -/
def nextPascalRow : List Nat → List Nat
  | [] => [1]
  | a :: rest =>
    let rec go : Nat → List Nat → List Nat
      | prev, [] => [prev]
      | prev, b :: bs => (prev + b) :: go b bs
    a :: go a rest

def pascalRow : Nat → List Nat
  | 0 => [1]
  | n + 1 => nextPascalRow (pascalRow n)

/-- Check that alternating moment `r` vanishes on support `S` given precomputed `row = pascalRow n`. -/
def checkRowMoment (row : List Nat) (r : Nat) (S : List Nat) : Bool :=
  let evenSum := S.foldl (fun acc k => if k % 2 == 0 then acc + (row[k]?.getD 0) * k ^ r else acc) 0
  let oddSum  := S.foldl (fun acc k => if k % 2 == 1 then acc + (row[k]?.getD 0) * k ^ r else acc) 0
  evenSum == oddSum

/-- Kernel verification of the first composite-`n+1` non-`3 ∣ (n+1)` witness at `n = 24` (`n+1 = 5^2`). -/
theorem witness_n24_deficit1 :
    checkRowMoment (pascalRow 24) 0 [3, 4, 7, 9, 10, 11, 12, 13, 14, 20] = true := by rfl

/-- Kernel verification of the `n = 15` palindromic deficit-3 witness and its `n = 14` deficit-2 restriction. -/
theorem witness_n14_n15_deficit :
    (let r14 := pascalRow 14
     let r15 := pascalRow 15
     checkRowMoment r14 0 [4, 5, 8, 9] &&
     checkRowMoment r14 1 [4, 5, 8, 9] &&
     checkRowMoment r15 0 [5, 6, 9, 10] &&
     checkRowMoment r15 1 [5, 6, 9, 10] &&
     checkRowMoment r15 2 [5, 6, 9, 10]) = true := by rfl

/-! ## Complete Axiom Audit of All 39 Public Theorems -/

#print axioms binom_gt_zero
#print axioms binom_self
#print axioms binom_one
#print axioms binom_pos
#print axioms binom_symm
#print axioms succ_mul_binom_succ
#print axioms binom_adj_ratio
#print axioms binom_vandermonde
#print axioms centeredMoment_parity_decoupling
#print axioms centeredMoment_palindromic_zero
#print axioms polyMoment_succ
#print axioms centeredMoment_const_zero
#print axioms centeredMoment_selfDual_zero
#print axioms restriction_inheritance_zero
#print axioms restriction_inheritance_one
#print axioms vander2_det_ne_zero
#print axioms vander2_kernel_trivial
#print axioms vander3_det_ne_zero
#print axioms vander3_lagrange_invariance
#print axioms vander3_kernel_trivial
#print axioms min_support_2weight_cannot_d2
#print axioms min_support_3weight_cannot_d3
#print axioms adj_triple_d2_impossible
#print axioms deficit3_adj_peak_criterion
#print axioms deficit3_adj_family_binom
#print axioms deficit4_5weight_unimodal_step
#print axioms deficit4_5weight_adj_ratio_lt_one
#print axioms deficit4_5weight_db1_impossible
#print axioms composite_mod3_3weight_identity
#print axioms ballot_diff_identity
#print axioms binom_pow2_sub_one_odd
#print axioms binom_pow2_even
#print axioms binom_pow2_sub_two_parity
#print axioms fermat_ballot_mod2_obstruction
#print axioms mersenne_ballot_mod4_obstruction
#print axioms binom_prime_sub_one_mod
#print axioms odd_prime_no_palindromic_deficit3
#print axioms witness_n24_deficit1
#print axioms witness_n14_n15_deficit

end OV82
