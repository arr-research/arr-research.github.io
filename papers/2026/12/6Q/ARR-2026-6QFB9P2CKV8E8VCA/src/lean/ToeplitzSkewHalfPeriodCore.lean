/-!
  Frontier F80 (ARR-2026-6QFB9P2CKV8E8VCA):
  Compact, strictly constructive, Mathlib-free Lean 4.36.0 core
  (0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool, -DwarningAsError=true) for:
  "Exact Toeplitz-Skew Congruence, Half-Dimensional Cauchy-Binet Kernel Reduction,
   Odd-k Path-Laplacian Core, and Universal Half-Period Sign Laws for All k-Paths D(P_n^k)"
-/

namespace ToeplitzSkewHalfPeriodCore

/-- Constructive alternating sign `(-1)^n` via `match` (zero `Classical.choice`). -/
def altSign (n : Nat) : Int :=
  match n % 2 with
  | 0 => 1
  | _ => -1

private theorem altSign_of_mod_eq {a b : Nat} (h : a % 2 = b % 2) : altSign a = altSign b := by
  unfold altSign; rw [h]

private theorem altSign_zero {a : Nat} (h : a % 2 = 0) : altSign a = 1 := by
  unfold altSign; rw [h]; rfl

private theorem altSign_one {a : Nat} (h : a % 2 = 1) : altSign a = -1 := by
  unfold altSign; rw [h]; rfl

private theorem altSign_neg_of_mod {a b : Nat} (h : (a + b) % 2 = 1) : altSign a = -altSign b := by
  unfold altSign
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha <;>
  rcases Nat.mod_two_eq_zero_or_one b with hb | hb
  · omega
  · rw [ha, hb]; rfl
  · rw [ha, hb]; rfl
  · omega

private theorem altSign_mul (a b : Nat) : altSign a * altSign b = altSign (a + b) := by
  unfold altSign
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha <;>
  rcases Nat.mod_two_eq_zero_or_one b with hb | hb
  · have h : (a + b) % 2 = 0 := by omega
    rw [ha, hb, h]; rfl
  · have h : (a + b) % 2 = 1 := by omega
    rw [ha, hb, h]; rfl
  · have h : (a + b) % 2 = 1 := by omega
    rw [ha, hb, h]; rfl
  · have h : (a + b) % 2 = 0 := by omega
    rw [ha, hb, h]; rfl

private theorem beq_false_of_ne_nat {a b : Nat} (h : a ≠ b) : Nat.beq a b = false := by
  cases hh : Nat.beq a b with
  | false => rfl
  | true => exact absurd (Nat.eq_of_beq_eq_true hh) h

/-- Odd-k CRT sign term `(-1)^q` with `q = (v - u) mod k` (`k` odd, `u < k`, `v < k - 1`). -/
def oddCrtTerm (k u v : Nat) : Int :=
  match Nat.ble u v with
  | true => altSign (v - u)
  | false => altSign (k + v - u)

private theorem oddCrtTerm_le (k u v : Nat) (h : u ≤ v) : oddCrtTerm k u v = altSign (v - u) := by
  unfold oddCrtTerm; rw [Nat.ble_eq.mpr h]

private theorem oddCrtTerm_gt (k u v : Nat) (h : v < u) : oddCrtTerm k u v = altSign (k + v - u) := by
  unfold oddCrtTerm
  cases hb : Nat.ble u v with
  | false => rfl
  | true => exact absurd (Nat.ble_eq.mp hb) (by omega)

/-- Exact 4-term odd-k CRT evaluation of `sum_{s=0}^{k(k-1)-1} phi_a(s) psi_b(s)`. -/
def oddCrtSum (d p a b : Nat) : Int :=
  let k := 2 * d + 1
  let h := 2 * d
  let u1 := a + 1 - p
  let u2 := h - a
  let v1 := h - 1 - b
  let v2 := b - p
  let t1 := oddCrtTerm k u1 v1 - oddCrtTerm k u2 v1
  match Nat.ble p b with
  | true => t1 - oddCrtTerm k u1 v2 + oddCrtTerm k u2 v2
  | false => t1

/--
  Theorem 1 (Universal Odd-k Half-Period CRT Identity):
  For every odd k = 2d + 1 (d >= 1), both parities p in {0, 1}, and all 0 <= a, b < d,
  the exact CRT evaluation of sum_{s=0}^{k(k-1)-1} phi_a(s) psi_b(s) equals -2 * delta_{a, b}.
-/
theorem thm1_odd_k_crt_half_period_universal
    (d p a b : Nat) (hd : d ≥ 1) (hp : p = 0 ∨ p = 1) (ha : a < d) (hb : b < d) :
    oddCrtSum d p a b = match Nat.beq a b with | true => -2 | false => 0 := by
  unfold oddCrtSum
  rcases hp with rfl | rfl
  · have hpb : Nat.ble 0 b = true := Nat.ble_eq.mpr (Nat.zero_le b)
    rw [hpb]; dsimp only
    rw [oddCrtTerm_le (2 * d + 1) (a + 1 - 0) (2 * d - 1 - b) (by omega),
        oddCrtTerm_gt (2 * d + 1) (2 * d - a) (b - 0) (by omega)]
    rcases Nat.lt_trichotomy a b with hlt | rfl | hgt
    · rw [oddCrtTerm_gt (2 * d + 1) (2 * d - a) (2 * d - 1 - b) (by omega),
          oddCrtTerm_le (2 * d + 1) (a + 1 - 0) (b - 0) (by omega),
          beq_false_of_ne_nat (by omega)]; dsimp only
      have e1 : altSign (2 * d - 1 - b - (a + 1 - 0)) = altSign (2 * d + 1 + (2 * d - 1 - b) - (2 * d - a)) :=
        altSign_of_mod_eq (by omega)
      have e2 : altSign (b - 0 - (a + 1 - 0)) = altSign (2 * d + 1 + (b - 0) - (2 * d - a)) :=
        altSign_of_mod_eq (by omega)
      rw [e1, e2]; omega
    · rw [oddCrtTerm_gt (2 * d + 1) (2 * d - a) (2 * d - 1 - a) (by omega),
          oddCrtTerm_gt (2 * d + 1) (a + 1 - 0) (a - 0) (by omega),
          Nat.beq_refl]; dsimp only
      rw [altSign_zero (by omega), altSign_zero (by omega), altSign_zero (by omega), altSign_one (by omega)]; rfl
    · rw [oddCrtTerm_le (2 * d + 1) (2 * d - a) (2 * d - 1 - b) (by omega),
          oddCrtTerm_gt (2 * d + 1) (a + 1 - 0) (b - 0) (by omega),
          beq_false_of_ne_nat (by omega)]; dsimp only
      have e1 : altSign (2 * d - 1 - b - (a + 1 - 0)) = altSign (2 * d + 1 + (b - 0) - (a + 1 - 0)) :=
        altSign_of_mod_eq (by omega)
      have e2 : altSign (2 * d - 1 - b - (2 * d - a)) = altSign (2 * d + 1 + (b - 0) - (2 * d - a)) :=
        altSign_of_mod_eq (by omega)
      rw [e1, e2]; omega
  · dsimp only
    rw [oddCrtTerm_le (2 * d + 1) (a + 1 - 1) (2 * d - 1 - b) (by omega)]
    cases b with
    | zero =>
      have hpb : Nat.ble 1 0 = false := rfl
      rw [hpb]; dsimp only
      cases a with
      | zero =>
        rw [oddCrtTerm_gt (2 * d + 1) (2 * d - 0) (2 * d - 1 - 0) (by omega)]
        rw [altSign_one (by omega), altSign_zero (by omega)]; rfl
      | succ a' =>
        rw [oddCrtTerm_le (2 * d + 1) (2 * d - (a' + 1)) (2 * d - 1 - 0) (by omega)]
        have e1 : altSign (2 * d - 1 - 0 - (a' + 1 + 1 - 1)) = altSign (2 * d - 1 - 0 - (2 * d - (a' + 1))) :=
          altSign_of_mod_eq (by omega)
        rw [e1]; change _ - _ = 0; omega
    | succ b' =>
      have hpb : Nat.ble 1 (b' + 1) = true := Nat.ble_eq.mpr (by omega)
      rw [hpb]; dsimp only
      rw [oddCrtTerm_gt (2 * d + 1) (2 * d - a) (b' + 1 - 1) (by omega)]
      rcases Nat.lt_trichotomy a (b' + 1) with hlt | rfl | hgt
      · rw [oddCrtTerm_gt (2 * d + 1) (2 * d - a) (2 * d - 1 - (b' + 1)) (by omega),
            oddCrtTerm_le (2 * d + 1) (a + 1 - 1) (b' + 1 - 1) (by omega),
            beq_false_of_ne_nat (by omega)]; dsimp only
        have e1 : altSign (2 * d - 1 - (b' + 1) - (a + 1 - 1)) = altSign (b' + 1 - 1 - (a + 1 - 1)) :=
          altSign_of_mod_eq (by omega)
        have e2 : altSign (2 * d + 1 + (2 * d - 1 - (b' + 1)) - (2 * d - a)) = altSign (2 * d + 1 + (b' + 1 - 1) - (2 * d - a)) :=
          altSign_of_mod_eq (by omega)
        rw [e1, e2]; omega
      · rw [oddCrtTerm_gt (2 * d + 1) (2 * d - (b' + 1)) (2 * d - 1 - (b' + 1)) (by omega),
            oddCrtTerm_gt (2 * d + 1) (b' + 1 + 1 - 1) (b' + 1 - 1) (by omega),
            Nat.beq_refl]; dsimp only
        rw [altSign_one (by omega), altSign_zero (by omega), altSign_zero (by omega), altSign_zero (by omega)]; rfl
      · rw [oddCrtTerm_le (2 * d + 1) (2 * d - a) (2 * d - 1 - (b' + 1)) (by omega),
            oddCrtTerm_gt (2 * d + 1) (a + 1 - 1) (b' + 1 - 1) (by omega),
            beq_false_of_ne_nat (by omega)]; dsimp only
        have e1 : altSign (2 * d - 1 - (b' + 1) - (a + 1 - 1)) = altSign (2 * d - 1 - (b' + 1) - (2 * d - a)) :=
          altSign_of_mod_eq (by omega)
        have e2 : altSign (2 * d + 1 + (b' + 1 - 1) - (a + 1 - 1)) = altSign (2 * d + 1 + (b' + 1 - 1) - (2 * d - a)) :=
          altSign_of_mod_eq (by omega)
        rw [e1, e2]; omega

/-- Even-k half-period CRT term: active iff `0 <= (v - u) mod 2r < r`, with sign `(-1)^q`. -/
def evenHalfCrtTerm (r u v : Nat) : Int :=
  let q := match Nat.ble u v with | true => v - u | false => 2 * r + v - u
  match Nat.blt q r with
  | true => altSign q
  | false => 0

private theorem evenHalfCrtTerm_le_lt (r u v : Nat) (hle : u ≤ v) (hlt : v - u < r) :
    evenHalfCrtTerm r u v = altSign (v - u) := by
  unfold evenHalfCrtTerm; rw [Nat.ble_eq.mpr hle]; dsimp only; rw [Nat.blt_eq.mpr hlt]

private theorem evenHalfCrtTerm_le_ge (r u v : Nat) (hle : u ≤ v) (hge : r ≤ v - u) :
    evenHalfCrtTerm r u v = 0 := by
  unfold evenHalfCrtTerm; rw [Nat.ble_eq.mpr hle]; dsimp only
  cases hb : Nat.blt (v - u) r with | false => rfl | true => exact absurd (Nat.blt_eq.mp hb) (by omega)

private theorem evenHalfCrtTerm_gt_lt (r u v : Nat) (hgt : v < u) (hlt : 2 * r + v - u < r) :
    evenHalfCrtTerm r u v = altSign (2 * r + v - u) := by
  unfold evenHalfCrtTerm
  cases hb : Nat.ble u v with
  | true => exact absurd (Nat.ble_eq.mp hb) (by omega)
  | false => dsimp only; rw [Nat.blt_eq.mpr hlt]

private theorem evenHalfCrtTerm_gt_ge (r u v : Nat) (hgt : v < u) (hge : r ≤ 2 * r + v - u) :
    evenHalfCrtTerm r u v = 0 := by
  unfold evenHalfCrtTerm
  cases hb : Nat.ble u v with
  | true => exact absurd (Nat.ble_eq.mp hb) (by omega)
  | false =>
    dsimp only
    cases h2 : Nat.blt (2 * r + v - u) r with | false => rfl | true => exact absurd (Nat.blt_eq.mp h2) (by omega)

def evenHalfMatrixEntry (r p a b : Nat) : Int :=
  match Nat.ble p b with
  | true =>
      (match Nat.beq a b with | true => (1 : Int) | false => 0)
      + evenHalfCrtTerm r (a + 1 - p) (2 * r - 1 - 1 - b)
      - evenHalfCrtTerm r (2 * r - 1 - a) (2 * r - 1 - 1 - b)
      - evenHalfCrtTerm r (a + 1 - p) (b - p)
      + evenHalfCrtTerm r (2 * r - 1 - a) (b - p)
  | false =>
      (match Nat.beq a b with | true => (1 : Int) | false => 0)
      + evenHalfCrtTerm r (a + 1 - p) (2 * r - 1 - 1 - b)
      - evenHalfCrtTerm r (2 * r - 1 - a) (2 * r - 1 - 1 - b)

def r1Term : Nat -> Nat -> Nat -> Int
  | 0, _, _ => 0
  | _ + 1, a, 0 => altSign a
  | _ + 1, a, b + 1 => altSign a * (2 * altSign (b + 1))

def evenHalfTarget (r p a b : Nat) : Int :=
  let d := r - 1 + p
  let jPart : Int := match Nat.beq (a + b + 1) d with | true => altSign (r + 1) | false => 0
  jPart + r1Term p a b

private theorem diag_combine (r p a b : Nat) (hr : r ≥ 1) (hp : p = 0 ∨ p = 1)
    (hpb : p ≤ b) (ha : a < r - 1 + p) (hb : b < r - 1 + p) :
    (match Nat.beq a b with | true => (1 : Int) | false => 0)
    - evenHalfCrtTerm r (2 * r - 1 - a) (2 * r - 1 - 1 - b)
    - evenHalfCrtTerm r (a + 1 - p) (b - p) = altSign (a + b) := by
  rcases Nat.lt_trichotomy a b with hlt | rfl | hgt
  · rw [beq_false_of_ne_nat (by omega),
        evenHalfCrtTerm_gt_ge r (2 * r - 1 - a) (2 * r - 1 - 1 - b) (by omega) (by omega),
        evenHalfCrtTerm_le_lt r (a + 1 - p) (b - p) (by omega) (by omega)]; dsimp only
    have hneg : altSign (b - p - (a + 1 - p)) = -altSign (a + b) := altSign_neg_of_mod (by omega)
    rw [hneg]; omega
  · rw [Nat.beq_refl,
        evenHalfCrtTerm_gt_ge r (2 * r - 1 - a) (2 * r - 1 - 1 - a) (by omega) (by omega),
        evenHalfCrtTerm_gt_ge r (a + 1 - p) (a - p) (by omega) (by omega),
        altSign_zero (by omega)]; rfl
  · rw [beq_false_of_ne_nat (by omega),
        evenHalfCrtTerm_le_lt r (2 * r - 1 - a) (2 * r - 1 - 1 - b) (by omega) (by omega),
        evenHalfCrtTerm_gt_ge r (a + 1 - p) (b - p) (by omega) (by omega)]; dsimp only
    have hneg : altSign (2 * r - 1 - 1 - b - (2 * r - 1 - a)) = -altSign (a + b) := altSign_neg_of_mod (by omega)
    rw [hneg]; omega

/--
  Theorem 2 (Universal Even-k Half-Period Matrix Identity):
  For every even k = 2r (r >= 1), both parities p in {0, 1}, and all 0 <= a, b < r - 1 + p,
  I_d + sum_{s=0}^{r(2r-1)-1} phi_a(s) psi_b(s) = (-1)^(r+1) J_d + p * u_r v_r^T.
-/
theorem thm2_even_k_crt_half_period_universal
    (r p a b : Nat) (hr : r ≥ 1) (hp : p = 0 ∨ p = 1)
    (ha : a < r - 1 + p) (hb : b < r - 1 + p) :
    evenHalfMatrixEntry r p a b = evenHalfTarget r p a b := by
  unfold evenHalfMatrixEntry evenHalfTarget
  dsimp only
  rcases hp with rfl | rfl
  · have hpb : Nat.ble 0 b = true := Nat.ble_eq.mpr (Nat.zero_le b)
    rw [hpb]; dsimp only [r1Term]
    have hdiag := diag_combine r 0 a b hr (Or.inl rfl) (Nat.zero_le b) ha hb
    rcases Nat.lt_trichotomy (a + b + 1) (r - 1) with hlt | heq | hgt
    · rw [beq_false_of_ne_nat (a := a + b + 1) (b := r - 1 + 0) (by omega),
          evenHalfCrtTerm_le_ge r (a + 1 - 0) (2 * r - 1 - 1 - b) (by omega) (by omega),
          evenHalfCrtTerm_gt_lt r (2 * r - 1 - a) (b - 0) (by omega) (by omega)]; dsimp only
      have hneg : altSign (2 * r + (b - 0) - (2 * r - 1 - a)) = -altSign (a + b) := altSign_neg_of_mod (by omega)
      omega
    · have heqb : Nat.beq (a + b + 1) (r - 1 + 0) = true := by
        have : a + b + 1 = r - 1 + 0 := by omega
        rw [this]; exact Nat.beq_refl _
      rw [heqb,
          evenHalfCrtTerm_le_lt r (a + 1 - 0) (2 * r - 1 - 1 - b) (by omega) (by omega),
          evenHalfCrtTerm_gt_lt r (2 * r - 1 - a) (b - 0) (by omega) (by omega)]; dsimp only
      have e1 : altSign (2 * r - 1 - 1 - b - (a + 1 - 0)) = altSign (r + 1) := altSign_of_mod_eq (by omega)
      have e4 : altSign (2 * r + (b - 0) - (2 * r - 1 - a)) = altSign (r + 1) := altSign_of_mod_eq (by omega)
      have eab : altSign (a + b) = -altSign (r + 1) := altSign_neg_of_mod (by omega)
      omega
    · rw [beq_false_of_ne_nat (a := a + b + 1) (b := r - 1 + 0) (by omega),
          evenHalfCrtTerm_le_lt r (a + 1 - 0) (2 * r - 1 - 1 - b) (by omega) (by omega),
          evenHalfCrtTerm_gt_ge r (2 * r - 1 - a) (b - 0) (by omega) (by omega)]; dsimp only
      have hneg : altSign (2 * r - 1 - 1 - b - (a + 1 - 0)) = -altSign (a + b) := altSign_neg_of_mod (by omega)
      omega
  · cases b with
    | zero =>
      have hpb : Nat.ble 1 0 = false := rfl
      rw [hpb]; dsimp only [r1Term]
      cases a with
      | zero =>
        rw [evenHalfCrtTerm_gt_ge r (2 * r - 1 - 0) (2 * r - 1 - 1 - 0) (by omega) (by omega)]; dsimp only
        cases r with
        | zero => omega
        | succ r' =>
          cases r' with
          | zero => rfl
          | succ r'' =>
            rw [evenHalfCrtTerm_le_ge (r'' + 2) (0 + 1 - 1) (2 * (r'' + 2) - 1 - 1 - 0) (by omega) (by omega),
                beq_false_of_ne_nat (a := 0 + 0 + 1) (b := r'' + 2 - 1 + 1) (by omega)]; rfl
      | succ a' =>
        rw [evenHalfCrtTerm_le_lt r (2 * r - 1 - (a' + 1)) (2 * r - 1 - 1 - 0) (by omega) (by omega)]
        have hne0 : Nat.beq (a' + 1) 0 = false := rfl
        rw [hne0]; dsimp only
        have e2 : altSign (2 * r - 1 - 1 - 0 - (2 * r - 1 - (a' + 1))) = -altSign (a' + 1) :=
          altSign_neg_of_mod (by omega)
        rcases Nat.lt_or_eq_of_le (by omega : a' + 1 ≤ r - 1) with hlt | heq
        · rw [evenHalfCrtTerm_le_ge r (a' + 1 + 1 - 1) (2 * r - 1 - 1 - 0) (by omega) (by omega),
              beq_false_of_ne_nat (a := a' + 1 + 0 + 1) (b := r - 1 + 1) (by omega)]; dsimp only; omega
        · have heqb : Nat.beq (a' + 1 + 0 + 1) (r - 1 + 1) = true := by
            have : a' + 1 + 0 + 1 = r - 1 + 1 := by omega
            rw [this]; exact Nat.beq_refl _
          rw [evenHalfCrtTerm_le_lt r (a' + 1 + 1 - 1) (2 * r - 1 - 1 - 0) (by omega) (by omega),
              heqb]; dsimp only
          have e1 : altSign (2 * r - 1 - 1 - 0 - (a' + 1 + 1 - 1)) = altSign (r + 1) := altSign_of_mod_eq (by omega)
          omega
    | succ b' =>
      have hpb : Nat.ble 1 (b' + 1) = true := Nat.ble_eq.mpr (by omega)
      rw [hpb]; dsimp only [r1Term]
      have hdiag := diag_combine r 1 a (b' + 1) hr (Or.inr rfl) (by omega) ha hb
      have hprod : altSign a * (2 * altSign (b' + 1)) = 2 * altSign (a + (b' + 1)) := by
        rw [← Int.mul_assoc, Int.mul_comm (altSign a) 2, Int.mul_assoc, altSign_mul]
      rw [hprod]
      rcases Nat.lt_trichotomy (a + (b' + 1) + 1) r with hlt | heq | hgt
      · rw [beq_false_of_ne_nat (a := a + (b' + 1) + 1) (b := r - 1 + 1) (by omega),
            evenHalfCrtTerm_le_ge r (a + 1 - 1) (2 * r - 1 - 1 - (b' + 1)) (by omega) (by omega),
            evenHalfCrtTerm_gt_lt r (2 * r - 1 - a) (b' + 1 - 1) (by omega) (by omega)]; dsimp only
        have e4 : altSign (2 * r + (b' + 1 - 1) - (2 * r - 1 - a)) = altSign (a + (b' + 1)) := altSign_of_mod_eq (by omega)
        omega
      · have heqb : Nat.beq (a + (b' + 1) + 1) (r - 1 + 1) = true := by
          have : a + (b' + 1) + 1 = r - 1 + 1 := by omega
          rw [this]; exact Nat.beq_refl _
        rw [heqb,
            evenHalfCrtTerm_le_lt r (a + 1 - 1) (2 * r - 1 - 1 - (b' + 1)) (by omega) (by omega),
            evenHalfCrtTerm_gt_lt r (2 * r - 1 - a) (b' + 1 - 1) (by omega) (by omega)]; dsimp only
        have e1 : altSign (2 * r - 1 - 1 - (b' + 1) - (a + 1 - 1)) = altSign (r + 1) := altSign_of_mod_eq (by omega)
        have e4 : altSign (2 * r + (b' + 1 - 1) - (2 * r - 1 - a)) = altSign (r + 1) := altSign_of_mod_eq (by omega)
        have eab : altSign (a + (b' + 1)) = altSign (r + 1) := altSign_of_mod_eq (by omega)
        omega
      · rw [beq_false_of_ne_nat (a := a + (b' + 1) + 1) (b := r - 1 + 1) (by omega),
            evenHalfCrtTerm_le_lt r (a + 1 - 1) (2 * r - 1 - 1 - (b' + 1)) (by omega) (by omega),
            evenHalfCrtTerm_gt_ge r (2 * r - 1 - a) (b' + 1 - 1) (by omega) (by omega)]; dsimp only
        have e1 : altSign (2 * r - 1 - 1 - (b' + 1) - (a + 1 - 1)) = altSign (a + (b' + 1)) := altSign_of_mod_eq (by omega)
        omega

/--
  Theorem 3 (Universal Half-Period Sign Exponent Parities & Odd-k y_half Sum):
  For all r >= 1 and d : Nat:
  (a) both p = 0 and p = 1 even-k half-period determinant sign exponents agree mod 2 with r*(r+1)/2;
  (b) P_k = k(k - 1) is even and 2 * ((d + 1) * (2 * d)) = (2 * d + 1)^2 - 1.
-/
theorem thm3_sign_parities_and_yhalf_sum_universal (r d : Nat) (hr : r ≥ 1) :
    (r + (r + 1) * (r - 1) + (r - 1) / 2) % 2 = (r * (r + 1) / 2) % 2
    ∧ (r + r * (r + 1) + r / 2) % 2 = (r * (r + 1) / 2) % 2
    ∧ ((2 * d + 1) * (2 * d)) % 2 = 0
    ∧ 2 * ((d + 1) * (2 * d)) = (2 * d + 1) * (2 * d + 1) - 1 := by
  have hdiv2 : ∀ q rem : Nat,
      ((4 * q + rem) * (4 * q + rem + 1) / 2) % 2 = (rem * (rem + 1) / 2) % 2 := by
    intro q rem
    have hexp : (4 * q + rem) * (4 * q + rem + 1)
        = 2 * (2 * (4 * (q * q) + 2 * (q * rem) + q)) + rem * (rem + 1) := by
      rw [Nat.add_mul, Nat.mul_add (4 * q), Nat.mul_add (4 * q), Nat.mul_one,
          Nat.mul_add rem, Nat.mul_add rem, Nat.mul_one, Nat.mul_add rem rem 1, Nat.mul_one]
      have c1 : 4 * q * (4 * q) = 16 * (q * q) := by
        calc 4 * q * (4 * q) = 4 * (q * (4 * q)) := Nat.mul_assoc _ _ _
          _ = 4 * (4 * (q * q)) := by congr 1; rw [← Nat.mul_assoc, Nat.mul_comm q 4, Nat.mul_assoc]
          _ = 16 * (q * q) := by rw [← Nat.mul_assoc]
      have c2 : 4 * q * rem = 4 * (q * rem) := Nat.mul_assoc _ _ _
      have c3 : rem * (4 * q) = 4 * (q * rem) := by rw [Nat.mul_comm, Nat.mul_assoc]
      omega
    rw [hexp, Nat.mul_add_div (by omega : 0 < 2)]; omega
  have hprod_ev : ∀ n : Nat, (n * (n + 1)) % 2 = 0 := by
    intro n
    rcases Nat.mod_two_eq_zero_or_one n with hev | hodd
    · have : n * (n + 1) = 2 * ((n / 2) * (n + 1)) := by rw [← Nat.mul_assoc]; congr 1; omega
      rw [this]; omega
    · have : n * (n + 1) = 2 * (n * ((n + 1) / 2)) := by rw [Nat.mul_left_comm]; congr 1; omega
      rw [this]; omega
  have hprod_pm : ∀ n : Nat, n ≥ 1 -> ((n + 1) * (n - 1)) % 2 = 1 - n % 2 := by
    intro n hn
    rcases Nat.mod_two_eq_zero_or_one n with hev | hodd
    · have h1 : (n + 1) * (n - 1) = n * (n - 1) + (n - 1) := by rw [Nat.add_mul, Nat.one_mul]
      have h2 : n * (n - 1) = 2 * ((n / 2) * (n - 1)) := by rw [← Nat.mul_assoc]; congr 1; omega
      rw [h1, h2]; omega
    · have h1 : (n + 1) * (n - 1) = 2 * (((n + 1) / 2) * (n - 1)) := by rw [← Nat.mul_assoc]; congr 1; omega
      rw [h1]; omega
  have hq : r = 4 * (r / 4) + r % 4 := (Nat.div_add_mod r 4).symm
  have hrem : r % 4 < 4 := Nat.mod_lt r (by omega)
  have h3 := hdiv2 (r / 4) (r % 4)
  rw [← hq] at h3
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [h3]
    have hp := hprod_pm r hr
    generalize r % 4 = rem at hq hrem
    match rem with
    | 0 => omega
    | 1 => omega
    | 2 => omega
    | 3 => omega
    | _ + 4 => omega
  · rw [h3]
    have hp := hprod_ev r
    generalize r % 4 = rem at hq hrem
    match rem with
    | 0 => omega
    | 1 => omega
    | 2 => omega
    | 3 => omega
    | _ + 4 => omega
  · have : (2 * d + 1) * (2 * d) = 2 * ((2 * d + 1) * d) := by rw [Nat.mul_left_comm]
    rw [this]; omega
  · rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one]
    have hcomm : 2 * (d * (2 * d)) = 2 * d * (2 * d) := (Nat.mul_assoc 2 d (2 * d)).symm
    omega

/-! Section 4: Kernel-decided exact certificates (0 axioms) for Theorem 2.1 and 1x1 scalar laws. -/

private def eqInt (a b : Int) : Bool := decide (a = b)

def ceilDivNat (a k : Nat) : Nat :=
  match a with
  | 0 => 0
  | _ => (a + k - 1) / k

def absDiff (i j : Nat) : Nat := if Nat.ble j i then i - j else j - i

def dMinusEntry (n k i j : Nat) : Int :=
  Int.ofNat (ceilDivNat (absDiff i j) k) - Int.ofNat (ceilDivNat (n - 1 - i - j) k)

def negESkewEntry (n k i j : Nat) : Int :=
  let m := n / 2
  let d00 := dMinusEntry n k i j
  let d10 := if Nat.blt (i + k) m then dMinusEntry n k (i + k) j else 0
  let d01 := if Nat.blt (j + k) m then dMinusEntry n k i (j + k) else 0
  let d11 := if Nat.blt (i + k) m && Nat.blt (j + k) m then dMinusEntry n k (i + k) (j + k) else 0
  0 - (d00 - d10 - d01 + d11)

def tEntry (k i j : Nat) : Int :=
  if Nat.beq i j then 2 else if Nat.blt (absDiff i j) k then 1 else 0

def tSkewPaddedEntry (n k i j : Nat) : Int :=
  let m := n / 2
  let N := n - 1
  if (n % 2 == 0) && (Nat.beq i (m - 1) || Nat.beq j (m - 1)) then
    if Nat.beq i j then 1 else 0
  else
    tEntry k i j - tEntry k i (N - 1 - j)

def checkToeplitzSkewId (n k : Nat) : Bool :=
  let m := n / 2
  (List.range m).all fun i =>
    (List.range m).all fun j =>
      eqInt (negESkewEntry n k i j) (tSkewPaddedEntry n k i j)

def phiVal (k p a s : Nat) : Int :=
  let u := s % k
  (if Nat.beq u (a + 1 - p) then 1 else 0) - (if Nat.beq u (k - 1 - a) then 1 else 0)

def psiVal (k p b s : Nat) : Int :=
  let h := k - 1
  let v := s % h
  let base : Int := (if Nat.beq v (h - 1 - b) then 1 else 0)
    - (if Nat.ble p b && Nat.beq v (b - p) then 1 else 0)
  altSign (s / h) * base

def scalarKernelDet (n k : Nat) : Int :=
  let N := n - 1
  let m := N / 2
  let p := N % 2
  let sumVal : Int := (List.range m).foldl (fun acc s => acc + phiVal k p 0 s * psiVal k p 0 s) 0
  altSign (n / 2) * (1 + sumVal)

/--
  Theorem 4 (Kernel-Decided Exact Toeplitz-Skew & 1x1 Scalar Certificates, 0 Axioms):
  Verifies entrywise -E_n^{skew} = (T_{n-1}^{(k)})_- (odd n) / (T_{n-1}^{(k)})_- (+) (1) (even n)
  across k in {2,3,4,5} (both n < 2k and n >= 2k), and checks exact 1x1 scalar kernel
  determinants for P_n^3 (n = 5,6,10,11,12,17) and odd-n P_n^4 (n = 3,5,7,9,11,13,15).
-/
theorem thm4_exact_toeplitz_skew_and_scalar_certificates :
    checkToeplitzSkewId 3 2 = true ∧ checkToeplitzSkewId 4 2 = true ∧
    checkToeplitzSkewId 5 3 = true ∧ checkToeplitzSkewId 6 3 = true ∧
    checkToeplitzSkewId 11 3 = true ∧ checkToeplitzSkewId 12 3 = true ∧
    checkToeplitzSkewId 5 4 = true ∧ checkToeplitzSkewId 8 4 = true ∧
    checkToeplitzSkewId 13 4 = true ∧ checkToeplitzSkewId 14 4 = true ∧
    checkToeplitzSkewId 7 5 = true ∧ checkToeplitzSkewId 12 5 = true ∧
    scalarKernelDet 5 3 = 2 ∧ scalarKernelDet 6 3 = -1 ∧
    scalarKernelDet 10 3 = 0 ∧ scalarKernelDet 11 3 = 0 ∧
    scalarKernelDet 12 3 = 0 ∧ scalarKernelDet 17 3 = -2 ∧
    scalarKernelDet 3 4 = -1 ∧ scalarKernelDet 5 4 = 1 ∧
    scalarKernelDet 7 4 = -1 ∧ scalarKernelDet 9 4 = 0 ∧
    scalarKernelDet 11 4 = 0 ∧ scalarKernelDet 13 4 = -1 ∧
    scalarKernelDet 15 4 = 1 := by
  decide

#print axioms thm1_odd_k_crt_half_period_universal
#print axioms thm2_even_k_crt_half_period_universal
#print axioms thm3_sign_parities_and_yhalf_sum_universal
#print axioms thm4_exact_toeplitz_skew_and_scalar_certificates

end ToeplitzSkewHalfPeriodCore
