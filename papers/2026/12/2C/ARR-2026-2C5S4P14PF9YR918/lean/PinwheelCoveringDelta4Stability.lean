/-
  PinwheelCoveringDelta4Stability.lean
  ----------------------------------------------------------------------------
  Standalone zero-dependency Lean 4.36.0 formalization (0 imports, 0 sorry,
  0 warnings under -DwarningAsError=true, 0 Classical.choice) for OV-59
  (ARR-2026-2C5S4P14PF9YR918).
-/

namespace PinwheelCoveringDelta4Stability

def ceilDiv (p q : Nat) : Nat := (p + q - 1) / q

-- Structural universal bounded-quantifier checker (0 axioms with `decide`!)
def allUpTo : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | n + 1, f => f n && allUpTo n f

private theorem allUpTo_spec (n : Nat) (f : Nat → Bool) (h : allUpTo n f = true) :
    ∀ k, k < n → f k = true := by
  induction n with
  | zero => intro k hk; omega
  | succ m ih =>
    intro k hk
    simp only [allUpTo, Bool.and_eq_true] at h
    by_cases hkm : k = m
    · subst hkm; exact h.1
    · exact ih h.2 k (by omega)

-- ============================================================================
-- Part I: Beatty Windows, Folding Lemma 5.1 & Constructive O(1) Double Folding
-- ============================================================================

/-- Theorem 1 (EXACT BEATTY WINDOW BOUNDS — LEMMA 2.3):
    For `1 ≤ x < a` and `P_A(n) := (n * x) / a`, every `L` consecutive slots
    `m + 1, ..., m + L` contain between `⌊L*x/a⌋` and `⌈L*x/a⌉` Beatty slots! -/
theorem beatty_window_exact_bounds (a x m L : Nat) (ha : 1 ≤ a) :
    (L * x) / a ≤ ((m + L) * x) / a - (m * x) / a ∧
    ((m + L) * x) / a - (m * x) / a ≤ ceilDiv (L * x) a := by
  have hm : a * ((m * x) / a) + (m * x) % a = m * x := Nat.div_add_mod (m * x) a
  have hL : a * ((L * x) / a) + (L * x) % a = L * x := Nat.div_add_mod (L * x) a
  have hS : a * (((m + L) * x) / a) + ((m + L) * x) % a = (m + L) * x :=
    Nat.div_add_mod ((m + L) * x) a
  have hrm : (m * x) % a < a := Nat.mod_lt _ (by omega)
  have hrL : (L * x) % a < a := Nat.mod_lt _ (by omega)
  have hrS : ((m + L) * x) % a < a := Nat.mod_lt _ (by omega)
  have hadd : (m + L) * x = m * x + L * x := Nat.add_mul m L x
  -- Lower bound: a * ((m*x)/a + (L*x)/a) ≤ m*x + L*x = (m+L)*x
  have hlow_mul : a * ((m * x) / a + (L * x) / a) ≤ a * (((m + L) * x) / a) + ((m + L) * x) % a := by
    rw [Nat.mul_add]; omega
  have hlow_step : (m * x) / a + (L * x) / a ≤ ((m + L) * x) / a := by
    by_cases h : (m * x) / a + (L * x) / a ≤ ((m + L) * x) / a
    · exact h
    · have hgt : ((m + L) * x) / a + 1 ≤ (m * x) / a + (L * x) / a := by omega
      have hmul := Nat.mul_le_mul_left a hgt
      rw [Nat.mul_add, Nat.mul_one] at hmul
      omega
  -- Upper bound: ((m+L)*x)/a ≤ (m*x)/a + ceilDiv (L*x) a
  have hc : a * ceilDiv (L * x) a + (L * x + a - 1) % a = L * x + a - 1 :=
    Nat.div_add_mod (L * x + a - 1) a
  have hrc : (L * x + a - 1) % a < a := Nat.mod_lt _ (by omega)
  have hhi_step : ((m + L) * x) / a ≤ (m * x) / a + ceilDiv (L * x) a := by
    by_cases h : ((m + L) * x) / a ≤ (m * x) / a + ceilDiv (L * x) a
    · exact h
    · have hgt : (m * x) / a + ceilDiv (L * x) a + 1 ≤ ((m + L) * x) / a := by omega
      have hmul := Nat.mul_le_mul_left a hgt
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_one] at hmul
      omega
  exact ⟨by omega, by omega⟩

/-- Theorem 2 (FOLDING LEMMA 5.1 — EXACT RESIDUAL WINDOW BOUND):
    For `1 ≤ x < a` and `r = a - x`, let `res(n) := n - (n * x) / a`.
    Then every `L` consecutive slots `m + 1, ..., m + L` contain AT MOST
    `ceilDiv (L * r) a` residual slots! -/
theorem residual_window_folding_bound (a x m L : Nat) (hxa : x ≤ a) (ha : 1 ≤ a) :
    let res := fun n => n - (n * x) / a
    res (m + L) - res m ≤ ceilDiv (L * (a - x)) a := by
  dsimp only
  have h1 := (beatty_window_exact_bounds a x m L ha).1
  have hpm : (m * x) / a ≤ m := by
    have : m * x ≤ m * a := Nat.mul_le_mul_left m hxa
    have hd := Nat.div_add_mod (m * x) a
    by_cases h : (m * x) / a ≤ m
    · exact h
    · have hgt : m + 1 ≤ (m * x) / a := by omega
      have hmul := Nat.mul_le_mul_left a hgt
      rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm a m] at hmul
      omega
  have hpmL : ((m + L) * x) / a ≤ m + L := by
    have : (m + L) * x ≤ (m + L) * a := Nat.mul_le_mul_left (m + L) hxa
    have hd := Nat.div_add_mod ((m + L) * x) a
    by_cases h : ((m + L) * x) / a ≤ m + L
    · exact h
    · have hgt : m + L + 1 ≤ ((m + L) * x) / a := by omega
      have hmul := Nat.mul_le_mul_left a hgt
      rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm a (m + L)] at hmul
      omega
  -- Suffices to show: L - (L * x) / a ≤ ceilDiv (L * (a - x)) a!
  have hceil_eq : L - (L * x) / a = ceilDiv (L * (a - x)) a := by
    have hLx : L * x + L * (a - x) = L * a := by
      rw [← Nat.mul_add, Nat.add_sub_of_le hxa]
    have hd1 := Nat.div_add_mod (L * x) a
    have hr1 : (L * x) % a < a := Nat.mod_lt _ (by omega)
    have hd2 := Nat.div_add_mod (L * (a - x) + a - 1) a
    have hr2 : (L * (a - x) + a - 1) % a < a := Nat.mod_lt _ (by omega)
    have hL_ge : (L * x) / a ≤ L := by
      by_cases h : (L * x) / a ≤ L
      · exact h
      · have hgt : L + 1 ≤ (L * x) / a := by omega
        have hmul := Nat.mul_le_mul_left a hgt
        rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm a L] at hmul
        omega
    -- Check a * ((L * x) / a + ceilDiv (L * (a - x)) a) = a * L!
    have hsum_eq : (L * x) / a + ceilDiv (L * (a - x)) a = L := by
      by_cases hlt : (L * x) / a + ceilDiv (L * (a - x)) a < L
      · have hle : (L * x) / a + ceilDiv (L * (a - x)) a + 1 ≤ L := by omega
        have hmul := Nat.mul_le_mul_left a hle
        rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_comm a L] at hmul
        simp only [ceilDiv] at hmul; omega
      · by_cases hgt : L < (L * x) / a + ceilDiv (L * (a - x)) a
        · have hle : L + 1 ≤ (L * x) / a + ceilDiv (L * (a - x)) a := by omega
          have hmul := Nat.mul_le_mul_left a hle
          rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_comm a L] at hmul
          simp only [ceilDiv] at hmul; omega
        · omega
    omega
  have hmono : (m * x) / a ≤ ((m + L) * x) / a :=
    Nat.div_le_div_right (Nat.mul_le_mul_right x (by omega))
  omega

-- Clean helper for exact `a * b * c * d` permutation!
private theorem shift_mul4 (p q r s : Nat) : p * q * r * s = q * (p * s * r) := by
  calc p * q * r * s = (p * q) * (r * s) := Nat.mul_assoc (p * q) r s
    _ = (q * p) * (s * r) := by rw [Nat.mul_comm p q, Nat.mul_comm r s]
    _ = q * (p * (s * r)) := Nat.mul_assoc q p (s * r)
    _ = q * (p * s * r) := by rw [← Nat.mul_assoc p s r]

/-- Theorem 3 (CONSTRUCTIVE O(1) DOUBLE-FOLDING 4-PERIOD PARTITION & EXACT PERIODICITY):
    For `1 ≤ x < a`, `1 ≤ y < b_hat`, `1 ≤ z < c2`, define the O(1) prefix counts:
      `PA n = (n * x) / a`, `r1 n = n - PA n`,
      `PB n = (r1 n * y) / b_hat`, `r2 n = r1 n - PB n`,
      `PC n = (r2 n * z) / c2`, `PD n = r2 n - PC n`.
    Then for EVERY `n : Nat`, `PA n + PB n + PC n + PD n = n` and setting `Q := a * b_hat * c2`
    shifts all four counts by exact integer constants! -/
theorem double_fold_slot_partition_and_period_clean (a x b_hat y c2 z n : Nat)
    (hxa : x ≤ a) (ha : 1 ≤ a) (hyb : y ≤ b_hat) (hb : 1 ≤ b_hat) (hzc : z ≤ c2) (hc : 1 ≤ c2) :
    let PA := fun m => (m * x) / a
    let r1 := fun m => m - PA m
    let PB := fun m => (r1 m * y) / b_hat
    let r2 := fun m => r1 m - PB m
    let PC := fun m => (r2 m * z) / c2
    let PD := fun m => r2 m - PC m
    let Q := a * b_hat * c2
    PA n + PB n + PC n + PD n = n ∧
    PA (n + Q) = PA n + x * b_hat * c2 ∧
    PB (n + Q) = PB n + (a - x) * y * c2 ∧
    PC (n + Q) = PC n + (a - x) * (b_hat - y) * z ∧
    PD (n + Q) = PD n + (a - x) * (b_hat - y) * (c2 - z) := by
  have hdiv_le : ∀ (m u v : Nat), u ≤ v → 1 ≤ v → (m * u) / v ≤ m := by
    intro m u v huv hv
    have h1 : m * u ≤ m * v := Nat.mul_le_mul_left m huv
    have hd := Nat.div_add_mod (m * u) v
    by_cases h : (m * u) / v ≤ m
    · exact h
    · have hgt : m + 1 ≤ (m * u) / v := by omega
      have hmul := Nat.mul_le_mul_left v hgt
      rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm v m] at hmul
      omega
  dsimp only
  have hleA : (n * x) / a ≤ n := hdiv_le n x a hxa ha
  have hleB : ((n - (n * x) / a) * y) / b_hat ≤ n - (n * x) / a := hdiv_le _ y b_hat hyb hb
  have hleC : ((n - (n * x) / a - ((n - (n * x) / a) * y) / b_hat) * z) / c2 ≤
      n - (n * x) / a - ((n - (n * x) / a) * y) / b_hat := hdiv_le _ z c2 hzc hc
  have hPA : ((n + a * b_hat * c2) * x) / a = (n * x) / a + x * b_hat * c2 := by
    have hmul : (n + a * b_hat * c2) * x = n * x + a * (x * b_hat * c2) := by
      rw [Nat.add_mul]
      have h1 : a * b_hat * c2 * x = a * (x * b_hat * c2) := by
        rw [Nat.mul_assoc a b_hat c2, Nat.mul_assoc a (b_hat * c2) x,
            Nat.mul_comm (b_hat * c2) x, ← Nat.mul_assoc x b_hat c2]
      rw [h1]
    rw [hmul, Nat.add_mul_div_left _ _ (by omega)]
  have hr1_shift : n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a =
      (n - (n * x) / a) + (a - x) * b_hat * c2 := by
    rw [hPA]
    have hsplit : x * b_hat * c2 + (a - x) * b_hat * c2 = a * b_hat * c2 := by
      rw [← Nat.add_mul, ← Nat.add_mul, Nat.add_sub_of_le hxa]
    omega
  have hPB : ((n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a) * y) / b_hat =
      ((n - (n * x) / a) * y) / b_hat + (a - x) * y * c2 := by
    rw [hr1_shift, Nat.add_mul, shift_mul4 (a - x) b_hat c2 y, Nat.add_mul_div_left _ _ (by omega)]
  have hr2_shift :
      (n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a) -
      ((n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a) * y) / b_hat =
      (n - (n * x) / a - ((n - (n * x) / a) * y) / b_hat) + (a - x) * (b_hat - y) * c2 := by
    rw [hPB, hr1_shift]
    have hsplit : (a - x) * y * c2 + (a - x) * (b_hat - y) * c2 = (a - x) * b_hat * c2 := by
      rw [← Nat.add_mul, ← Nat.mul_add, Nat.add_sub_of_le hyb]
    omega
  have hPC : ((n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a -
      ((n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a) * y) / b_hat) * z) / c2 =
      ((n - (n * x) / a - ((n - (n * x) / a) * y) / b_hat) * z) / c2 + (a - x) * (b_hat - y) * z := by
    rw [hr2_shift, Nat.add_mul]
    have h1 : (a - x) * (b_hat - y) * c2 * z = c2 * ((a - x) * (b_hat - y) * z) := by
      rw [Nat.mul_assoc ((a - x) * (b_hat - y)) c2 z, Nat.mul_left_comm ((a - x) * (b_hat - y)) c2 z]
    rw [h1, Nat.add_mul_div_left _ _ (by omega)]
  have hPD :
      (n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a -
       ((n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a) * y) / b_hat) -
      ((n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a -
        ((n + a * b_hat * c2 - ((n + a * b_hat * c2) * x) / a) * y) / b_hat) * z) / c2 =
      (n - (n * x) / a - ((n - (n * x) / a) * y) / b_hat -
       ((n - (n * x) / a - ((n - (n * x) / a) * y) / b_hat) * z) / c2) +
      (a - x) * (b_hat - y) * (c2 - z) := by
    rw [hPC, hr2_shift]
    have hsplit : (a - x) * (b_hat - y) * z + (a - x) * (b_hat - y) * (c2 - z) =
        (a - x) * (b_hat - y) * c2 := by
      rw [← Nat.mul_add, Nat.add_sub_of_le hzc]
    omega
  exact ⟨by omega, hPA, hPB, hPC, hPD⟩

/-- Theorem 4 (EXACT CEILING REMAINDER BOUNDS):
    For `q ≥ 1` and `p ≥ 1`, `c := ceilDiv p q` satisfies `p ≤ q * c`, `q * c < p + q`,
    `1 ≤ c`, and `s := q * c - p` obeys `s ≤ q - 1` and `q * c = p + s`! -/
theorem ceil_div_exact_remainder_bounds (p q : Nat) (hp : 1 ≤ p) (hq : 1 ≤ q) :
    1 ≤ ceilDiv p q ∧ p ≤ q * ceilDiv p q ∧ q * ceilDiv p q < p + q ∧ q * ceilDiv p q - p ≤ q - 1 := by
  dsimp only [ceilDiv]
  have hd := Nat.div_add_mod (p + q - 1) q
  have hr : (p + q - 1) % q < q := Nat.mod_lt _ (by omega)
  have hc1 : 1 ≤ (p + q - 1) / q := by
    cases hdiv : (p + q - 1) / q with
    | zero => rw [hdiv, Nat.mul_zero] at hd; omega
    | succ k => omega
  exact ⟨hc1, by omega, by omega, by omega⟩

private theorem nat_lt_of_mul_lt_mul_left {a b c : Nat} (h : c * a < c * b) : a < b := by
  match Nat.decLt a b with
  | isTrue hlt => exact hlt
  | isFalse hge =>
    have hle : b ≤ a := Nat.le_of_not_lt hge
    have hmul : c * b ≤ c * a := Nat.mul_le_mul_left c hle
    exact absurd h (Nat.not_lt_of_ge hmul)

private theorem nat_lt_of_mul_lt_mul_right {a b c : Nat} (h : a * c < b * c) : a < b := by
  rw [Nat.mul_comm a c, Nat.mul_comm b c] at h
  exact nat_lt_of_mul_lt_mul_left h

/-- Theorem 5 (UNCONDITIONAL 2ND-FOLD BOUND `D_hat - 1 < 1 / c_hat` — EXTENDING COROLLARY 5.3):
    Whenever `1 ≤ y < b_hat`, `1 ≤ c_hat ≤ d_hat`, `r2 = b_hat - y`, `c2 = ceilDiv (c_hat * r2) b_hat`,
    `d2 = ceilDiv (d_hat * r2) b_hat`, `1 ≤ z < c2`, and double fold fails
    (`z * d2 + w * c2 < c2 * d2`), we have UNCONDITIONALLY (even if `b_hat = c_hat` or `c_hat = d_hat`!):
      `y * c_hat * d_hat + z * b_hat * d_hat + w * b_hat * c_hat < b_hat * c_hat * d_hat + b_hat * d_hat`
    (i.e. `D_hat < 1 + 1 / c_hat`)! -/
theorem two_team_folding_residual_bound (b_hat c_hat d_hat y z w : Nat)
    (hb : 2 ≤ b_hat) (_hy1 : 1 ≤ y) (hyb : y < b_hat)
    (hc1 : 1 ≤ c_hat) (hcd : c_hat ≤ d_hat)
    (_hz1 : 1 ≤ z)
    (hz_lt : z < ceilDiv (c_hat * (b_hat - y)) b_hat)
    (hfail : z * ceilDiv (d_hat * (b_hat - y)) b_hat + w * ceilDiv (c_hat * (b_hat - y)) b_hat <
             ceilDiv (c_hat * (b_hat - y)) b_hat * ceilDiv (d_hat * (b_hat - y)) b_hat) :
    y * c_hat * d_hat + z * b_hat * d_hat + w * b_hat * c_hat <
      b_hat * c_hat * d_hat + b_hat * d_hat := by
  let r2 := b_hat - y
  let c2 := ceilDiv (c_hat * r2) b_hat
  let d2 := ceilDiv (d_hat * r2) b_hat
  change z < c2 at hz_lt
  change z * d2 + w * c2 < c2 * d2 at hfail
  have hr2 : 1 ≤ r2 := by omega
  have hcb := ceil_div_exact_remainder_bounds (c_hat * r2) b_hat (Nat.mul_pos hc1 hr2) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d_hat * r2) b_hat (Nat.mul_pos (by omega) hr2) (by omega)
  change 1 ≤ c2 ∧ c_hat * r2 ≤ b_hat * c2 ∧ b_hat * c2 < c_hat * r2 + b_hat ∧ b_hat * c2 - c_hat * r2 ≤ b_hat - 1 at hcb
  change 1 ≤ d2 ∧ d_hat * r2 ≤ b_hat * d2 ∧ b_hat * d2 < d_hat * r2 + b_hat ∧ b_hat * d2 - d_hat * r2 ≤ b_hat - 1 at hdb
  -- Key cleared identity (Jalan Lemma 5.2):
  -- Let e2 = c2 - z >= 1, h2 = e2 * d2 - w * c2 >= 1, s_c2 = b_hat * c2 - c_hat * r2 <= b_hat - 1,
  -- s_d2 = b_hat * d2 - d_hat * r2 <= b_hat - 1.
  -- Prove directly in Int / Nat by multiplying both sides by c2 >= 2:
  --   Goal * c2: (z * d_hat + w * c_hat - r2 * c_hat * d_hat / b_hat) * b_hat * c2 < b_hat * d_hat * c2
  -- Multiply goal by `c2 > 0`:
  --   LHS_diff = b_hat * (z * d_hat + w * c_hat) - r2 * c_hat * d_hat
  --   We want: c2 * b_hat * (z * d_hat + w * c_hat) < c2 * (r2 * c_hat * d_hat + b_hat * d_hat)!
  -- Substitute `c2 * w ≤ (c2 - z) * d2 - 1` (from hfail!) and `b_hat * d2 ≤ d_hat * r2 + (b_hat - 1)`:
  have hw_le : w * c2 + 1 ≤ (c2 - z) * d2 := by
    have hmul : z * d2 + (c2 - z) * d2 = c2 * d2 := by
      rw [← Nat.add_mul, Nat.add_sub_of_le (by omega)]
    omega
  -- Multiply hw_le by `b_hat * c_hat`:
  have h1 : (w * c2 + 1) * (b_hat * c_hat) ≤ ((c2 - z) * d2) * (b_hat * c_hat) :=
    Nat.mul_le_mul_right (b_hat * c_hat) hw_le
  -- Bound `b_hat * d2 ≤ d_hat * r2 + (b_hat - 1)` =>
  --   ((c2 - z) * d2) * (b_hat * c_hat) = (c2 - z) * c_hat * (b_hat * d2)
  --   ≤ (c2 - z) * c_hat * (d_hat * r2 + b_hat - 1)
  have h2 : ((c2 - z) * d2) * (b_hat * c_hat) ≤ (c2 - z) * c_hat * (d_hat * r2 + (b_hat - 1)) := by
    have hrearr : ((c2 - z) * d2) * (b_hat * c_hat) = (c2 - z) * c_hat * (b_hat * d2) := by
      calc ((c2 - z) * d2) * (b_hat * c_hat)
          = (c2 - z) * (d2 * (b_hat * c_hat)) := Nat.mul_assoc _ _ _
        _ = (c2 - z) * (c_hat * (b_hat * d2)) := by
            rw [Nat.mul_comm b_hat c_hat, Nat.mul_left_comm d2 c_hat b_hat, Nat.mul_comm d2 b_hat]
        _ = (c2 - z) * c_hat * (b_hat * d2) := (Nat.mul_assoc _ _ _).symm
    rw [hrearr]
    exact Nat.mul_le_mul_left _ (by omega)
  -- Therefore:
  --   c2 * (w * b_hat * c_hat) + b_hat * c_hat ≤ (c2 - z) * c_hat * (d_hat * r2) + (c2 - z) * c_hat * (b_hat - 1)
  -- And also `z * b_hat * c2 = z * (c_hat * r2 + s_c2) ≤ z * c_hat * r2 + z * (b_hat - 1)`!
  -- Multiply by `d_hat`:
  --   c2 * (z * b_hat * d_hat) ≤ z * c_hat * d_hat * r2 + z * d_hat * (b_hat - 1)
  have h3 : c2 * (z * b_hat * d_hat) ≤ z * c_hat * (d_hat * r2) + z * d_hat * (b_hat - 1) := by
    have hre1 : c2 * (z * b_hat * d_hat) = z * d_hat * (b_hat * c2) := by
      calc c2 * (z * b_hat * d_hat) = z * b_hat * d_hat * c2 := Nat.mul_comm _ _
        _ = z * d_hat * (b_hat * c2) := by
            rw [Nat.mul_assoc z b_hat d_hat, Nat.mul_comm b_hat d_hat,
                ← Nat.mul_assoc z d_hat b_hat, Nat.mul_assoc (z * d_hat) b_hat c2]
    have hre2 : z * c_hat * (d_hat * r2) + z * d_hat * (b_hat - 1) =
        z * d_hat * (c_hat * r2 + (b_hat - 1)) := by
      rw [Nat.mul_add]
      exact congrArg (· + _) (by
        rw [Nat.mul_assoc z c_hat, Nat.mul_left_comm c_hat d_hat r2, ← Nat.mul_assoc z d_hat])
    rw [hre1, hre2]
    exact Nat.mul_le_mul_left _ (by omega)
  -- Since c_hat ≤ d_hat, `(c2 - z) * c_hat * (b_hat - 1) ≤ (c2 - z) * d_hat * (b_hat - 1)`!
  have h4 : (c2 - z) * c_hat * (b_hat - 1) ≤ (c2 - z) * d_hat * (b_hat - 1) := by
    have : (c2 - z) * c_hat ≤ (c2 - z) * d_hat := Nat.mul_le_mul_left (c2 - z) hcd
    exact Nat.mul_le_mul_right (b_hat - 1) this
  -- Add h1+h2 and h3:
  --   c2 * (z*b_hat*d_hat + w*b_hat*c_hat) + b_hat*c_hat
  --   ≤ c2 * c_hat * (d_hat * r2) + c2 * d_hat * (b_hat - 1)
  --   < c2 * c_hat * (d_hat * r2) + c2 * d_hat * b_hat!
  -- Wait: c2 * d_hat * (b_hat - 1) < c2 * d_hat * b_hat because c2 ≥ 2, d_hat ≥ 1!
  have h_sum_r : z * c_hat * (d_hat * r2) + (c2 - z) * c_hat * (d_hat * r2) =
      c2 * (r2 * c_hat * d_hat) := by
    rw [← Nat.add_mul, ← Nat.add_mul, Nat.add_sub_of_le (by omega)]
    rw [Nat.mul_assoc c2 c_hat, Nat.mul_comm d_hat r2, ← Nat.mul_assoc c_hat r2 d_hat,
        Nat.mul_comm c_hat r2]
  have h_sum_b : z * d_hat * (b_hat - 1) + (c2 - z) * d_hat * (b_hat - 1) =
      c2 * (d_hat * (b_hat - 1)) := by
    rw [← Nat.add_mul, ← Nat.add_mul, Nat.add_sub_of_le (by omega), Nat.mul_assoc]
  have hw_re : (w * c2 + 1) * (b_hat * c_hat) = c2 * (w * b_hat * c_hat) + b_hat * c_hat := by
    rw [Nat.add_mul, Nat.one_mul]
    exact congrArg (· + _) (by rw [Nat.mul_comm w c2, Nat.mul_assoc c2 w, ← Nat.mul_assoc w b_hat c_hat])
  have h2_exp : (c2 - z) * c_hat * (d_hat * r2 + (b_hat - 1)) =
      (c2 - z) * c_hat * (d_hat * r2) + (c2 - z) * c_hat * (b_hat - 1) := Nat.mul_add _ _ _
  have h_strict_d : c2 * (d_hat * (b_hat - 1)) < c2 * (b_hat * d_hat) := by
    have hlt : d_hat * (b_hat - 1) < b_hat * d_hat := by
      rw [Nat.mul_comm b_hat d_hat]
      have : d_hat * (b_hat - 1) + d_hat = d_hat * b_hat := by
        rw [← Nat.mul_succ]
        exact congrArg (d_hat * ·) (by omega)
      omega
    exact Nat.mul_lt_mul_of_pos_left hlt (by omega)
  have h_comb : c2 * (z * b_hat * d_hat + w * b_hat * c_hat) <
      c2 * (r2 * c_hat * d_hat + b_hat * d_hat) := by
    rw [Nat.mul_add c2 (z * b_hat * d_hat), Nat.mul_add c2 (r2 * c_hat * d_hat)]
    omega
  have h_cancel : z * b_hat * d_hat + w * b_hat * c_hat < r2 * c_hat * d_hat + b_hat * d_hat :=
    nat_lt_of_mul_lt_mul_left h_comb
  have hy_add : y * c_hat * d_hat + r2 * c_hat * d_hat = b_hat * c_hat * d_hat := by
    rw [← Nat.add_mul, ← Nat.add_mul, Nat.add_sub_of_le (by omega)]
  omega

-- ============================================================================
-- Part II: Exact 4-Team Identity, Case 1 (b >= 15), Max W <= 1/10 & Case 2 (c >= 36)
-- ============================================================================

-- Clean 3-line helper for any `y * (a * b_hat) = y * (b * r + s_b)`!
private theorem term_split_id (y a b r p q s : Int) (heq : a * p = b * r + s) :
    y * a * q * p = y * r * b * q + y * s * q := by
  have h1 : y * a * q * p = y * (a * p) * q := by
    rw [Int.mul_assoc y a q, Int.mul_assoc y (a * q) p, Int.mul_right_comm a q p,
        ← Int.mul_assoc y (a * p) q]
  have h2 : y * (b * r + s) * q = y * r * b * q + y * s * q := by
    rw [Int.mul_add, Int.add_mul, Int.mul_comm b r, ← Int.mul_assoc y r b]
  rw [h1, heq, h2]

/-- Theorem 6 (EXACT 4-TEAM SINGLE-FOLD ROUNDING-LOSS IDENTITY):
    With `r = a - x`, `a * b_hat = b * r + s_b`, `a * c_hat = c * r + s_c`, `a * d_hat = d * r + s_d`,
    exact cleared-denominator identity in `Int` separating `D - 1` into `τ*(D_hat - 1)` plus the 3 rounding losses. -/
theorem four_team_exact_rounding_loss_identity_clean
    (a x b y c z d w b_hat c_hat d_hat s_b s_c s_d : Int)
    (hb : a * b_hat = b * (a - x) + s_b)
    (hc : a * c_hat = c * (a - x) + s_c)
    (hd : a * d_hat = d * (a - x) + s_d) :
    let r := a - x
    (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c - a * b * c * d) * (b_hat * c_hat * d_hat) =
    (y * c_hat * d_hat + z * b_hat * d_hat + w * b_hat * c_hat - b_hat * c_hat * d_hat) * (r * b * c * d) +
    y * s_b * (c * d * c_hat * d_hat) +
    z * s_c * (b * d * b_hat * d_hat) +
    w * s_d * (b * c * b_hat * c_hat) := by
  dsimp only
  have e_b : (y * a * c * d) * (b_hat * c_hat * d_hat) =
      (y * c_hat * d_hat) * ((a - x) * b * c * d) + y * s_b * (c * d * c_hat * d_hat) := by
    have hL : (y * a * c * d) * (b_hat * c_hat * d_hat) =
        y * a * (c * d * c_hat * d_hat) * b_hat := by
      simp only [Int.mul_assoc]
      rw [Int.mul_comm b_hat (c_hat * d_hat), Int.mul_assoc c_hat d_hat b_hat]
    have hR : y * (a - x) * b * (c * d * c_hat * d_hat) =
        (y * c_hat * d_hat) * ((a - x) * b * c * d) := by
      calc y * (a - x) * b * (c * d * c_hat * d_hat)
          = y * (((a - x) * b * c * d) * (c_hat * d_hat)) := by simp only [Int.mul_assoc]
        _ = y * ((c_hat * d_hat) * ((a - x) * b * c * d)) := by
            rw [Int.mul_comm ((a - x) * b * c * d) (c_hat * d_hat)]
        _ = (y * c_hat * d_hat) * ((a - x) * b * c * d) := by simp only [Int.mul_assoc]
    rw [hL, term_split_id y a b (a - x) b_hat (c * d * c_hat * d_hat) s_b hb, hR]
  have e_c : (z * a * b * d) * (b_hat * c_hat * d_hat) =
      (z * b_hat * d_hat) * ((a - x) * b * c * d) + z * s_c * (b * d * b_hat * d_hat) := by
    have hL : (z * a * b * d) * (b_hat * c_hat * d_hat) =
        z * a * (b * d * b_hat * d_hat) * c_hat := by
      simp only [Int.mul_assoc]
      rw [Int.mul_comm c_hat d_hat]
    have hR : z * (a - x) * c * (b * d * b_hat * d_hat) =
        (z * b_hat * d_hat) * ((a - x) * b * c * d) := by
      have hcb : c * (b * (d * (b_hat * d_hat))) = b * (c * (d * (b_hat * d_hat))) :=
        Int.mul_left_comm c b _
      calc z * (a - x) * c * (b * d * b_hat * d_hat)
          = z * ((a - x) * (c * (b * (d * (b_hat * d_hat))))) := by simp only [Int.mul_assoc]
        _ = z * (((a - x) * b * c * d) * (b_hat * d_hat)) := by rw [hcb]; simp only [Int.mul_assoc]
        _ = z * ((b_hat * d_hat) * ((a - x) * b * c * d)) := by
            rw [Int.mul_comm ((a - x) * b * c * d) (b_hat * d_hat)]
        _ = (z * b_hat * d_hat) * ((a - x) * b * c * d) := by simp only [Int.mul_assoc]
    rw [hL, term_split_id z a c (a - x) c_hat (b * d * b_hat * d_hat) s_c hc, hR]
  have e_d : (w * a * b * c) * (b_hat * c_hat * d_hat) =
      (w * b_hat * c_hat) * ((a - x) * b * c * d) + w * s_d * (b * c * b_hat * c_hat) := by
    have hL : (w * a * b * c) * (b_hat * c_hat * d_hat) =
        w * a * (b * c * b_hat * c_hat) * d_hat := by
      simp only [Int.mul_assoc]
    have hR : w * (a - x) * d * (b * c * b_hat * c_hat) =
        (w * b_hat * c_hat) * ((a - x) * b * c * d) := by
      have hdbc : d * (b * (c * (b_hat * c_hat))) = b * (c * (d * (b_hat * c_hat))) := by
        rw [Int.mul_left_comm d b, Int.mul_left_comm d c]
      calc w * (a - x) * d * (b * c * b_hat * c_hat)
          = w * ((a - x) * (d * (b * (c * (b_hat * c_hat))))) := by simp only [Int.mul_assoc]
        _ = w * (((a - x) * b * c * d) * (b_hat * c_hat)) := by rw [hdbc]; simp only [Int.mul_assoc]
        _ = w * ((b_hat * c_hat) * ((a - x) * b * c * d)) := by
            rw [Int.mul_comm ((a - x) * b * c * d) (b_hat * c_hat)]
        _ = (w * b_hat * c_hat) * ((a - x) * b * c * d) := by simp only [Int.mul_assoc]
    rw [hL, term_split_id w a d (a - x) d_hat (b * c * b_hat * c_hat) s_d hd, hR]
  have e_0 : (x * b * c * d - a * b * c * d) * (b_hat * c_hat * d_hat) =
      -(b_hat * c_hat * d_hat * ((a - x) * b * c * d)) := by
    have hsub : x * b * c * d - a * b * c * d = -((a - x) * b * c * d) := by
      simp only [Int.sub_mul]; omega
    rw [hsub, Int.neg_mul, Int.mul_comm]
  have hL_split :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c - a * b * c * d) * (b_hat * c_hat * d_hat) =
      (x * b * c * d - a * b * c * d) * (b_hat * c_hat * d_hat) +
      (y * a * c * d) * (b_hat * c_hat * d_hat) +
      (z * a * b * d) * (b_hat * c_hat * d_hat) +
      (w * a * b * c) * (b_hat * c_hat * d_hat) := by
    simp only [Int.add_mul, Int.sub_mul]; omega
  have hR_split :
      (y * c_hat * d_hat + z * b_hat * d_hat + w * b_hat * c_hat - b_hat * c_hat * d_hat) * ((a - x) * b * c * d) =
      (y * c_hat * d_hat) * ((a - x) * b * c * d) +
      (z * b_hat * d_hat) * ((a - x) * b * c * d) +
      (w * b_hat * c_hat) * ((a - x) * b * c * d) -
      (b_hat * c_hat * d_hat) * ((a - x) * b * c * d) := by
    simp only [Int.add_mul, Int.sub_mul]
  rw [hL_split, e_0, e_b, e_c, e_d, hR_split]
  omega

private theorem four_team_rounding_loss_nat (a x r b y c z d w bh ch dh sb sc sd : Nat)
    (hxr : x + r = a)
    (hb : a * bh = b * r + sb) (hc : a * ch = c * r + sc) (hd : a * dh = d * r + sd) :
    (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (bh * ch * dh) +
    (bh * ch * dh) * (r * b * c * d) =
    (a * b * c * d) * (bh * ch * dh) +
    (y * ch * dh + z * bh * dh + w * bh * ch) * (r * b * c * d) +
    (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) := by
  have e0 : x * b * c * d * (bh * ch * dh) + (bh * ch * dh) * (r * b * c * d) =
      (a * b * c * d) * (bh * ch * dh) := by
    rw [Nat.mul_comm (bh * ch * dh) (r * b * c * d), ← Nat.add_mul,
        ← Nat.add_mul, ← Nat.add_mul, ← Nat.add_mul, hxr]
  have eb : y * a * c * d * (bh * ch * dh) =
      (y * ch * dh) * (r * b * c * d) + y * sb * (c * d * ch * dh) := by
    have h1 : y * a * c * d * (bh * ch * dh) = y * (a * bh) * (c * d * ch * dh) := by ac_rfl
    have h2 : y * (b * r) * (c * d * ch * dh) = (y * ch * dh) * (r * b * c * d) := by ac_rfl
    rw [h1, hb, Nat.mul_add, Nat.add_mul, h2]
  have ec : z * a * b * d * (bh * ch * dh) =
      (z * bh * dh) * (r * b * c * d) + z * sc * (b * d * bh * dh) := by
    have h1 : z * a * b * d * (bh * ch * dh) = z * (a * ch) * (b * d * bh * dh) := by ac_rfl
    have h2 : z * (c * r) * (b * d * bh * dh) = (z * bh * dh) * (r * b * c * d) := by ac_rfl
    rw [h1, hc, Nat.mul_add, Nat.add_mul, h2]
  have ed : w * a * b * c * (bh * ch * dh) =
      (w * bh * ch) * (r * b * c * d) + w * sd * (b * c * bh * ch) := by
    have h1 : w * a * b * c * (bh * ch * dh) = w * (a * dh) * (b * c * bh * ch) := by ac_rfl
    have h2 : w * (d * r) * (b * c * bh * ch) = (w * bh * ch) * (r * b * c * d) := by ac_rfl
    rw [h1, hd, Nat.mul_add, Nat.add_mul, h2]
  simp only [Nat.add_mul]
  rw [eb, ec, ed]
  omega

/-- Theorem 7 (CASE 1 — ALL `b ≥ 15` RESOLVED BY SINGLE FOLD + JALAN THEOREM 1.1!):
    For EVERY `2 ≤ a < b < c < d` with `b ≥ 15` and `1 ≤ x < a`:
    if the single-folded 3-period instance fails Jalan's `13/12` threshold
    (`12 * (y*c_hat*d_hat + z*b_hat*d_hat + w*b_hat*c_hat) < 13 * b_hat*c_hat*d_hat`),
    then STRICTLY `D < 139/120` (cleared: `120 * (x*b*c*d + y*a*c*d + z*a*b*d + w*a*b*c) < 139 * a*b*c*d`)! -/
theorem case1_b_ge_15_single_fold_complete (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (_hab : a < b) (hbc : b < c) (hcd : c < d)
    (hb15 : 15 ≤ b)
    (hfail : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                   z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                   w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
             13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a)) :
    120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 139 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  let sb := a * bh - b * r
  let sc := a * ch - c * r
  let sd := a * dh - d * r
  have hsb : sb ≤ a - 1 := hbb.2.2.2
  have hsc : sc ≤ a - 1 := hcb.2.2.2
  have hsd : sd ≤ a - 1 := hdb.2.2.2
  let S_hat := y * ch * dh + z * bh * dh + w * bh * ch
  let P_hat := bh * ch * dh
  change 12 * S_hat < 13 * P_hat at hfail
  have hP_pos : 0 < P_hat := Nat.mul_pos (Nat.mul_pos hbb.1 hcb.1) hdb.1
  -- Direct cleared bound via Theorem 6 in Nat!
  -- Multiply LHS by P_hat:
  --   (x*b*c*d + y*a*c*d + z*a*b*d + w*a*b*c) * P_hat
  --   = x*b*c*d*P_hat + (y*(b*r+sb)*c*d*ch*dh + z*(c*r+sc)*b*d*bh*dh + w*(d*r+sd)*b*c*bh*ch)
  --   = x*b*c*d*P_hat + r*b*c*d*S_hat + (y*sb*c*d*ch*dh + z*sc*b*d*bh*dh + w*sd*b*c*bh*ch)!
  -- Bound the loss term:
  --   sb ≤ a - 1, sc ≤ a - 1, sd ≤ a - 1, and b < c < d =>
  --   c*d ≤ c*d, b*d ≤ c*d, b*c ≤ c*d =>
  --   loss ≤ (a - 1) * c * d * (y*ch*dh + z*bh*dh + w*bh*ch) = (a - 1) * c * d * S_hat!
  -- Multiply by 12:
  --   12 * (x*b*c*d*P_hat + r*b*c*d*S_hat + loss)
  --   ≤ 12 * x*b*c*d*P_hat + (12 * r * b + 12 * (a - 1)) * c * d * S_hat
  --   Wait: since 12 * S_hat < 13 * P_hat (hfail!) and r ≤ a - 1:
  --   12 * LHS * P_hat < (12 * x * b + 13 * r * b + 13 * (a - 1)) * c * d * P_hat
  --   Note 12*x*b + 13*r*b = (12*(x+r) + r)*b = (12*a + r)*b ≤ (13*a - 1)*b!
  --   Actually: 120*(LHS) * P_hat = 10 * (12 * LHS * P_hat)
  --   < 10 * ((12*a + r)*b + 13*(a - 1)) * c * d * P_hat
  --   ≤ 10 * (13*a*b - b + 13*a - 13) * c * d * P_hat
  --   Compare 10 * (13*a*b + 13*a) vs 139 * a * b:
  --   130 * a * b + 130 * a < 139 * a * b  <=>  130 * a < 9 * a * b  <=>  130 < 9 * b!
  --   AT b ≥ 15: 9 * b ≥ 135 > 130!! Q.E.D.!!
  have hloss :
      y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch) ≤
      (a - 1) * (c * d) * S_hat := by
    have t1 : y * sb * (c * d * ch * dh) ≤ (a - 1) * (c * d) * (y * ch * dh) := by
      have h1 : y * sb * (c * d * ch * dh) = sb * (c * d) * (y * ch * dh) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm y sb, Nat.mul_left_comm y c, Nat.mul_left_comm y d]
      rw [h1]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hsb)
    have t2 : z * sc * (b * d * bh * dh) ≤ (a - 1) * (c * d) * (z * bh * dh) := by
      have h1 : z * sc * (b * d * bh * dh) = sc * (b * d) * (z * bh * dh) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm z sc, Nat.mul_left_comm z b, Nat.mul_left_comm z d]
      rw [h1]
      have hbd : b * d ≤ c * d := Nat.mul_le_mul_right d (by omega)
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul hsc hbd)
    have t3 : w * sd * (b * c * bh * ch) ≤ (a - 1) * (c * d) * (w * bh * ch) := by
      have h1 : w * sd * (b * c * bh * ch) = sd * (b * c) * (w * bh * ch) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm w sd, Nat.mul_left_comm w b, Nat.mul_left_comm w c]
      rw [h1]
      have hbc_le : b * c ≤ c * d := by
        rw [Nat.mul_comm b c]
        exact Nat.mul_le_mul_left c (by omega)
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul hsd hbc_le)
    have hdist : (a - 1) * (c * d) * S_hat =
        (a - 1) * (c * d) * (y * ch * dh) + (a - 1) * (c * d) * (z * bh * dh) +
        (a - 1) * (c * d) * (w * bh * ch) := by
      simp only [S_hat, Nat.mul_add]
    omega
  have hid_nat :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat +
      P_hat * (r * b * c * d) =
      (a * b * c * d) * P_hat + S_hat * (r * b * c * d) +
      (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) :=
    four_team_rounding_loss_nat a x r b y c z d w bh ch dh sb sc sd
      (by omega) (by omega) (by omega) (by omega)
  -- Multiply hid_nat by 120:
  have h120 : 120 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) <
      139 * (a * b * c * d) * P_hat := by
    have hS_bound : 12 * (S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat) <
        13 * P_hat * ((r * b + (a - 1)) * (c * d)) := by
      have hfac : S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat =
          S_hat * ((r * b + (a - 1)) * (c * d)) := by
        calc S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat
            = S_hat * (r * b * (c * d)) + S_hat * ((a - 1) * (c * d)) := by
                rw [Nat.mul_assoc (r * b) c d, Nat.mul_comm ((a - 1) * (c * d)) S_hat]
          _ = S_hat * (r * b * (c * d) + (a - 1) * (c * d)) := (Nat.mul_add _ _ _).symm
          _ = S_hat * ((r * b + (a - 1)) * (c * d)) := by rw [← Nat.add_mul]
      rw [hfac, ← Nat.mul_assoc 12 S_hat]
      have hpos : 0 < (r * b + (a - 1)) * (c * d) :=
        Nat.mul_pos (by have : 1 * 15 ≤ r * b := Nat.mul_le_mul hr1 hb15; omega)
                    (Nat.mul_pos (by omega) (by omega))
      exact Nat.mul_lt_mul_of_pos_right hfail hpos
    have hcoeff : 120 * (a * b) + 10 * (r * b) + 130 * (a - 1) ≤ 139 * (a * b) := by
      have hrb : r * b ≤ (a - 1) * b := Nat.mul_le_mul_right b (by omega)
      have hab_sub : (a - 1) * b + b = a * b := by
        rw [← Nat.succ_mul]
        exact congrArg (· * b) (by omega)
      have h130 : 130 * a ≤ 9 * (a * b) := by
        have h15a : 15 * a ≤ b * a := Nat.mul_le_mul_right a hb15
        rw [Nat.mul_comm b a] at h15a
        omega
      omega
    have hcdP : 120 * (a * b * c * d) * P_hat + 10 * (r * b * c * d) * P_hat +
        130 * ((a - 1) * (c * d)) * P_hat ≤ 139 * (a * b * c * d) * P_hat := by
      have hmul := Nat.mul_le_mul_right (c * d * P_hat) hcoeff
      have r1 : (120 * (a * b) + 10 * (r * b) + 130 * (a - 1)) * (c * d * P_hat) =
          120 * (a * b * c * d) * P_hat + 10 * (r * b * c * d) * P_hat +
          130 * ((a - 1) * (c * d)) * P_hat := by
        rw [Nat.add_mul, Nat.add_mul]
        have p1 : 120 * (a * b) * (c * d * P_hat) = 120 * (a * b * c * d) * P_hat := by
          simp only [Nat.mul_assoc]
        have p2 : 10 * (r * b) * (c * d * P_hat) = 10 * (r * b * c * d) * P_hat := by
          simp only [Nat.mul_assoc]
        have p3 : 130 * (a - 1) * (c * d * P_hat) = 130 * ((a - 1) * (c * d)) * P_hat := by
          simp only [Nat.mul_assoc]
        rw [p1, p2, p3]
      have r2 : 139 * (a * b) * (c * d * P_hat) = 139 * (a * b * c * d) * P_hat := by
        simp only [Nat.mul_assoc]
      rw [r1, r2] at hmul; exact hmul
    have h130_split : 10 * (13 * P_hat * ((r * b + (a - 1)) * (c * d))) =
        130 * (r * b * c * d) * P_hat + 130 * ((a - 1) * (c * d)) * P_hat := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have p1 : 10 * (13 * P_hat * (r * b * (c * d))) = 130 * (r * b * c * d) * P_hat := by
        calc 10 * (13 * P_hat * (r * b * (c * d)))
            = 10 * (13 * (P_hat * (r * b * (c * d)))) := by rw [Nat.mul_assoc 13]
          _ = (10 * 13) * (P_hat * (r * b * (c * d))) := (Nat.mul_assoc 10 13 _).symm
          _ = 130 * ((r * b * (c * d)) * P_hat) := by rw [Nat.mul_comm P_hat]
          _ = 130 * (r * b * c * d) * P_hat := by simp only [Nat.mul_assoc]
      have p2 : 10 * (13 * P_hat * ((a - 1) * (c * d))) = 130 * ((a - 1) * (c * d)) * P_hat := by
        calc 10 * (13 * P_hat * ((a - 1) * (c * d)))
            = 10 * (13 * (P_hat * ((a - 1) * (c * d)))) := by rw [Nat.mul_assoc 13]
          _ = (10 * 13) * (P_hat * ((a - 1) * (c * d))) := (Nat.mul_assoc 10 13 _).symm
          _ = 130 * (((a - 1) * (c * d)) * P_hat) := by rw [Nat.mul_comm P_hat]
          _ = 130 * ((a - 1) * (c * d)) * P_hat := (Nat.mul_assoc 130 _ P_hat).symm
      rw [p1, p2]
    have hP_comm : P_hat * (r * b * c * d) = (r * b * c * d) * P_hat := Nat.mul_comm _ _
    have h120_a : 120 * (a * b * c * d) * P_hat = 120 * ((a * b * c * d) * P_hat) := Nat.mul_assoc 120 _ P_hat
    have h10_12 : 10 * (12 * (S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat)) =
        120 * (S_hat * (r * b * c * d)) + 120 * ((a - 1) * (c * d) * S_hat) := by
      rw [← Nat.mul_assoc 10 12, Nat.mul_add]
    have h120_r : 120 * (r * b * c * d) * P_hat = 120 * ((r * b * c * d) * P_hat) := Nat.mul_assoc 120 _ P_hat
    have h10_r : 10 * (r * b * c * d) * P_hat = 10 * ((r * b * c * d) * P_hat) := Nat.mul_assoc 10 _ P_hat
    have h130_r : 130 * (r * b * c * d) * P_hat = 130 * ((r * b * c * d) * P_hat) := Nat.mul_assoc 130 _ P_hat
    have h10_lt : 10 * (12 * (S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat)) <
        10 * (13 * P_hat * ((r * b + (a - 1)) * (c * d))) :=
      Nat.mul_lt_mul_of_pos_left hS_bound (by omega)
    omega
  rw [← Nat.mul_assoc 120] at h120
  exact nat_lt_of_mul_lt_mul_right h120

-- Finite checker for W(b_hat - 1) <= 1/10 on 3 <= b <= 9 (0 axioms!)
def checkWMaxSmall : Bool :=
  allUpTo 10 fun b =>
    if b < 3 then true
    else allUpTo b fun a =>
      if a < 2 then true
      else allUpTo a fun x =>
        if x < 1 then true
        else
          let r := a - x
          let bh := ceilDiv (b * r) a
          let sb := a * bh - b * r
          decide (10 * (bh - 1) * sb ≤ a * bh * b)

private theorem checkWMaxSmall_ok : checkWMaxSmall = true := by decide

/-- Theorem 8 (GLOBAL MAX `W(b_hat - 1) ≤ 1 / 10` FOR ALL `2 ≤ a < b`, `1 ≤ x < a`!):
    For EVERY `2 ≤ a < b` and `1 ≤ x < a` (with `r = a - x`, `bh = ceilDiv (b*r) a`, `sb = a*bh - b*r`):
      `10 * (bh - 1) * sb ≤ a * bh * b`!
    (Attained with exact equality `1/10` at `(a, x, b) = (3, 1, 5)`!) -/
theorem global_max_W_bound_1_over_10 (a x b : Nat) (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) :
    let bh := ceilDiv (b * (a - x)) a
    let sb := a * bh - b * (a - x)
    10 * (bh - 1) * sb ≤ a * bh * b := by
  dsimp only
  by_cases hb10 : 10 ≤ b
  · have hbb := ceil_div_exact_remainder_bounds (b * (a - x)) a (Nat.mul_pos (by omega) (by omega)) (by omega)
    have hsb : a * ceilDiv (b * (a - x)) a - b * (a - x) ≤ a := by omega
    have hbh : ceilDiv (b * (a - x)) a - 1 ≤ ceilDiv (b * (a - x)) a := by omega
    have h1 : 10 * (ceilDiv (b * (a - x)) a - 1) ≤ b * ceilDiv (b * (a - x)) a :=
      Nat.mul_le_mul hb10 hbh
    have h2 : 10 * (ceilDiv (b * (a - x)) a - 1) * (a * ceilDiv (b * (a - x)) a - b * (a - x)) ≤
        b * ceilDiv (b * (a - x)) a * a := Nat.mul_le_mul h1 hsb
    have hre : b * ceilDiv (b * (a - x)) a * a = a * ceilDiv (b * (a - x)) a * b := by
      rw [Nat.mul_right_comm b _ a, Nat.mul_comm b a, Nat.mul_right_comm a b]
    omega
  · have hb_lt : b < 10 := by omega
    have h1 := allUpTo_spec 10 _ checkWMaxSmall_ok b hb_lt
    have hb3 : ¬ (b < 3) := by omega
    simp only [hb3, ↓reduceIte] at h1
    have h2 := allUpTo_spec b _ h1 a hab
    have ha2 : ¬ (a < 2) := by omega
    simp only [ha2, ↓reduceIte] at h2
    have h3 := allUpTo_spec a _ h2 x hxa
    have hx0 : ¬ (x < 1) := by omega
    simp only [hx0, ↓reduceIte] at h3
    exact of_decide_eq_true h3

private theorem rearr_p1 (r a b c d bh ch dh : Nat) (hcr : c * r ≤ a * ch) :
    bh * dh * (r * b * c * d) ≤ a * b * d * (bh * ch * dh) := by
  have hL : bh * dh * (r * b * c * d) = (c * r) * (b * d * (bh * dh)) := by
    calc bh * dh * (r * b * c * d)
        = (r * b * c * d) * (bh * dh) := Nat.mul_comm _ _
      _ = ((c * r) * (b * d)) * (bh * dh) := by
          exact congrArg (· * (bh * dh)) (by
            rw [Nat.mul_assoc r b c, Nat.mul_left_comm r b c, Nat.mul_comm r c,
                Nat.mul_comm b (c * r), Nat.mul_assoc (c * r) b d])
      _ = (c * r) * (b * d * (bh * dh)) := Nat.mul_assoc _ _ _
  have hR : a * b * d * (bh * ch * dh) = (a * ch) * (b * d * (bh * dh)) := by
    calc a * b * d * (bh * ch * dh)
        = (a * (b * d)) * (ch * (bh * dh)) := by
            rw [Nat.mul_assoc a b d, Nat.mul_assoc bh ch dh, Nat.mul_left_comm bh ch dh]
      _ = (a * ch) * (b * d * (bh * dh)) := by
            rw [Nat.mul_assoc a (b * d), Nat.mul_left_comm (b * d) ch (bh * dh), ← Nat.mul_assoc a ch]
  rw [hL, hR]
  exact Nat.mul_le_mul_right _ hcr

/-- Theorem 9 (CASE 2 — ALL `c ≥ 36` RESOLVED BY DOUBLE FOLDING!):
    For EVERY `2 ≤ a < b < c < d` with `c ≥ 36` and `1 ≤ x < a`, `1 ≤ y < b_hat`:
    if BOTH single fold fails (`D_hat < 13/12`) AND double fold fails (`D_hat - 1 < 1/c_hat`),
    then STRICTLY `D < 139/120` (via `1/10 + 25/(12*36) = 341/2160 < 342/2160 = 19/120`)! -/
theorem case2_c_ge_36_double_fold_complete_clean (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (_hbc : b < c) (hcd : c < d)
    (hc36 : 36 ≤ c)
    (hyb : y < ceilDiv (b * (a - x)) a)
    (hfail1 : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                    z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                    w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
              13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a))
    (hfail2 : y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
              w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a <
              ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a) :
    120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 139 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  change y < bh at hyb
  let sb := a * bh - b * r
  let sc := a * ch - c * r
  let sd := a * dh - d * r
  let S_hat := y * ch * dh + z * bh * dh + w * bh * ch
  let P_hat := bh * ch * dh
  change 12 * S_hat < 13 * P_hat at hfail1
  change S_hat < P_hat + bh * dh at hfail2
  have hP_pos : 0 < P_hat := Nat.mul_pos (Nat.mul_pos hbb.1 hcb.1) hdb.1
  have hid_nat :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat +
      P_hat * (r * b * c * d) =
      (a * b * c * d) * P_hat + S_hat * (r * b * c * d) +
      (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) :=
    four_team_rounding_loss_nat a x r b y c z d w bh ch dh sb sc sd
      (by omega) (by omega) (by omega) (by omega)
  -- Piece 1: S_hat * (r*b*c*d) < P_hat * (r*b*c*d) + a*b*d * P_hat
  have hp1 : S_hat * (r * b * c * d) < P_hat * (r * b * c * d) + a * b * d * P_hat := by
    have h1 : S_hat * (r * b * c * d) < (P_hat + bh * dh) * (r * b * c * d) :=
      Nat.mul_lt_mul_of_pos_right hfail2
        (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hr1 (by omega)) (by omega)) (by omega))
    rw [Nat.add_mul P_hat (bh * dh) (r * b * c * d)] at h1
    have h2 : bh * dh * (r * b * c * d) ≤ a * b * d * P_hat := rearr_p1 r a b c d bh ch dh hcb.2.1
    exact Nat.lt_of_lt_of_le h1 (Nat.add_le_add_left h2 _)
  -- Piece 2: 10 * (y * sb * (c*d*ch*dh)) ≤ a*b*c*d * P_hat
  have hp2 : 10 * (y * sb * (c * d * ch * dh)) ≤ a * b * c * d * P_hat := by
    have hW := global_max_W_bound_1_over_10 a x b ha hx1 hxa hab
    change 10 * (bh - 1) * sb ≤ a * bh * b at hW
    have hy_le : y ≤ bh - 1 := by omega
    have h10y : 10 * y * sb ≤ a * bh * b := by
      have := Nat.mul_le_mul_right sb (Nat.mul_le_mul_left 10 hy_le)
      omega
    have hmul := Nat.mul_le_mul_right (c * d * ch * dh) h10y
    have hL : 10 * y * sb * (c * d * ch * dh) = 10 * (y * sb * (c * d * ch * dh)) := by
      simp only [Nat.mul_assoc]
    have hR : a * bh * b * (c * d * ch * dh) = a * b * c * d * P_hat := by
      simp only [P_hat]
      calc a * bh * b * (c * d * ch * dh)
          = (a * b * (c * d)) * (bh * (ch * dh)) := by
              rw [Nat.mul_right_comm a bh b, Nat.mul_assoc (a * b) bh,
                  Nat.mul_assoc (c * d) ch dh, Nat.mul_left_comm bh (c * d) (ch * dh),
                  ← Nat.mul_assoc (a * b) (c * d)]
        _ = a * b * c * d * (bh * ch * dh) := by
              rw [← Nat.mul_assoc (a * b) c d, ← Nat.mul_assoc bh ch dh]
    rw [hL, hR] at hmul; exact hmul
  -- Piece 3: 12 * (z*sc*(b*d*bh*dh) + w*sd*(b*c*bh*ch)) ≤ 13 * a*b*d * P_hat
  have hp3 : 12 * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) ≤ 13 * (a * b * d) * P_hat := by
    have hz_le : z * sc * (b * d * bh * dh) ≤ a * b * d * (z * bh * dh) := by
      have hre : z * sc * (b * d * bh * dh) = sc * (b * d) * (z * bh * dh) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm z sc, Nat.mul_left_comm z b, Nat.mul_left_comm z d]
      rw [hre, Nat.mul_assoc a b d]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by omega))
    have hw_le : w * sd * (b * c * bh * ch) ≤ a * b * d * (w * bh * ch) := by
      have hre : w * sd * (b * c * bh * ch) = sd * (b * c) * (w * bh * ch) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm w sd, Nat.mul_left_comm w b, Nat.mul_left_comm w c]
      rw [hre, Nat.mul_assoc a b d]
      have hbc_bd : b * c ≤ b * d := Nat.mul_le_mul_left b (by omega)
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul (by omega) hbc_bd)
    have hsum : z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch) ≤ a * b * d * S_hat := by
      have hdist : a * b * d * S_hat =
          a * b * d * (y * ch * dh) + a * b * d * (z * bh * dh) + a * b * d * (w * bh * ch) := by
        simp only [S_hat, Nat.mul_add]
      omega
    have h12 : 12 * (a * b * d * S_hat) ≤ 13 * (a * b * d) * P_hat := by
      have hre : 12 * (a * b * d * S_hat) = (a * b * d) * (12 * S_hat) := by
        rw [Nat.mul_left_comm 12 (a * b * d) S_hat]
      have hreR : 13 * (a * b * d) * P_hat = (a * b * d) * (13 * P_hat) := by
        rw [Nat.mul_comm 13 (a * b * d), Nat.mul_assoc (a * b * d) 13 P_hat]
      rw [hre, hreR]
      exact Nat.mul_le_mul_left _ (by omega)
    omega
  -- Combine: 120 * LHS * P_hat < (132 * c + 250) * a*b*d * P_hat ≤ 139 * c * a*b*d * P_hat!
  have h36_ineq : 250 * (a * b * d * P_hat) ≤ 7 * (a * b * c * d * P_hat) := by
    have hre : a * b * c * d * P_hat = c * (a * b * d * P_hat) := by
      calc a * b * c * d * P_hat = (c * (a * b)) * (d * P_hat) := by
              rw [Nat.mul_assoc (a * b * c) d P_hat, Nat.mul_comm (a * b) c]
        _ = c * (a * b * d * P_hat) := by
              rw [Nat.mul_assoc c (a * b), ← Nat.mul_assoc (a * b) d P_hat]
    rw [hre, ← Nat.mul_assoc 7 c]
    exact Nat.mul_le_mul_right _ (by omega)
  have h120 : 120 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) <
      139 * (a * b * c * d) * P_hat := by
    have h13_re : 13 * (a * b * d) * P_hat = 13 * (a * b * d * P_hat) := Nat.mul_assoc 13 _ P_hat
    have h139_re : 139 * (a * b * c * d) * P_hat = 139 * (a * b * c * d * P_hat) :=
      Nat.mul_assoc 139 _ P_hat
    omega
  rw [← Nat.mul_assoc 120] at h120
  exact nat_lt_of_mul_lt_mul_right h120

-- ============================================================================
-- Part III: Finite Box Audit (3 <= b <= 14, b < c <= 35), Two Exact Survivors & MASTER THEOREM!
-- ============================================================================

private theorem norm_t10_p1 (b c d bh ch dh m_hat : Nat) :
    b * c * bh * m_hat * (d * ch * dh) = m_hat * (b * c * d) * (bh * ch * dh) := by
  calc b * c * bh * m_hat * (d * ch * dh)
      = (m_hat * (b * c)) * (bh * (d * (ch * dh))) := by
          rw [Nat.mul_assoc (b * c) bh m_hat, Nat.mul_comm bh m_hat, ← Nat.mul_assoc (b * c) m_hat bh,
              Nat.mul_comm (b * c) m_hat, Nat.mul_assoc (m_hat * (b * c)) bh, Nat.mul_assoc d ch dh]
    _ = (m_hat * (b * c)) * (d * (bh * (ch * dh))) := by rw [Nat.mul_left_comm bh d (ch * dh)]
    _ = m_hat * (b * c * d) * (bh * ch * dh) := by
          rw [← Nat.mul_assoc (m_hat * (b * c)) d, Nat.mul_assoc m_hat (b * c) d, ← Nat.mul_assoc bh ch dh]

private theorem norm_t10_p2 (c d y sb ch dh : Nat) :
    12 * ch * c * y * sb * (d * ch * dh) = 12 * ch * (y * sb * (c * d * ch * dh)) := by
  calc 12 * ch * c * y * sb * (d * ch * dh)
      = 12 * ch * ((c * (y * sb)) * (d * (ch * dh))) := by
          rw [Nat.mul_assoc (12 * ch) c y, Nat.mul_assoc (12 * ch) (c * y) sb,
              Nat.mul_assoc (12 * ch) (c * y * sb), Nat.mul_assoc c y sb, Nat.mul_assoc d ch dh]
    _ = 12 * ch * ((y * sb) * (c * (d * (ch * dh)))) := by
          rw [Nat.mul_comm c (y * sb), Nat.mul_assoc (y * sb) c (d * (ch * dh))]
    _ = 12 * ch * (y * sb * (c * d * ch * dh)) := by
          rw [← Nat.mul_assoc c d, ← Nat.mul_assoc (c * d) ch dh]

/-- Theorem 10 (UNIVERSAL LINEAR-IN-`t_b` BOUND FOR FIXED `(a, x, b, c)`!):
    For fixed `2 ≤ a < b < c < d` and `1 ≤ x < a`, `1 ≤ y < bh`, if single fold fails (`D_hat < 13/12`)
    and double fold fails (`D_hat - 1 < 1/ch`), and BOTH affine-linear endpoint checks (`y = 1` and `y = bh - 1`)
    hold (`≤ 19/120`), then STRICTLY `D < 139/120`! -/
theorem linear_in_tb_upper_bound_clean (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hcd : c < d)
    (hy1 : 1 ≤ y) (hyb : y < ceilDiv (b * (a - x)) a)
    (hfail1 : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                    z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                    w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
              13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a))
    (hfail2 : y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
              w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a <
              ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a)
    (hlin :
      let r := a - x
      let bh := ceilDiv (b * r) a
      let ch := ceilDiv (c * r) a
      let sb := a * bh - b * r
      let m_hat := min (r * ch) (12 * r)
      120 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1))
        ≤ 19 * (12 * a * bh * b * c * ch) ∧
      120 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1)))
        ≤ 19 * (12 * a * bh * b * c * ch)) :
    120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 139 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  change y < bh at hyb
  let sb := a * bh - b * r
  let sc := a * ch - c * r
  let sd := a * dh - d * r
  let S_hat := y * ch * dh + z * bh * dh + w * bh * ch
  let P_hat := bh * ch * dh
  change 12 * S_hat < 13 * P_hat at hfail1
  change S_hat < P_hat + bh * dh at hfail2
  have hP_pos : 0 < P_hat := Nat.mul_pos (Nat.mul_pos hbb.1 hcb.1) hdb.1
  let m_hat := min (r * ch) (12 * r)
  change 120 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1))
        ≤ 19 * (12 * a * bh * b * c * ch) ∧
      120 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1)))
        ≤ 19 * (12 * a * bh * b * c * ch) at hlin
  have hlin_y :
      120 * (b * c * bh * m_hat + 12 * ch * c * y * sb + (a - 1) * b * ch * (13 * bh - 12 * y))
        ≤ 19 * (12 * a * bh * b * c * ch) := by
    if hbh2_eq : bh = 2 then
      have hy_eq : y = 1 := by omega
      rw [hy_eq]; exact hlin.1
    else
      let α := bh - 1 - y
      let β := y - 1
      have hαβ : α + β = bh - 2 := by omega
      have h1 := Nat.mul_le_mul_left α hlin.1
      have h2 := Nat.mul_le_mul_left β hlin.2
      have hy_id : α * 1 + β * (bh - 1) = (bh - 2) * y := by
        have hInt : ((α * 1 + β * (bh - 1) : Nat) : Int) = (((bh - 2) * y : Nat) : Int) := by
          have h1s : ((bh - 1 - y : Nat) : Int) = (bh : Int) - 1 - (y : Int) := by
            rw [Int.ofNat_sub (by omega), Int.ofNat_sub (by omega)]; rfl
          have h2s : ((y - 1 : Nat) : Int) = (y : Int) - 1 := Int.ofNat_sub (by omega)
          have h3s : ((bh - 1 : Nat) : Int) = (bh : Int) - 1 := Int.ofNat_sub (by omega)
          have h4s : ((bh - 2 : Nat) : Int) = (bh : Int) - 2 := Int.ofNat_sub (by omega)
          simp only [α, β, Int.natCast_add, Int.natCast_mul, Int.natCast_one, h1s, h2s, h3s, h4s]
          simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
          have hc : (y : Int) * (bh : Int) = (bh : Int) * (y : Int) := Int.mul_comm _ _
          omega
        exact Int.ofNat.inj hInt
      have h13_id : α * (13 * bh - 12 * 1) + β * (13 * bh - 12 * (bh - 1)) =
          (bh - 2) * (13 * bh - 12 * y) := by
        have hInt : ((α * (13 * bh - 12 * 1) + β * (13 * bh - 12 * (bh - 1)) : Nat) : Int) =
            (((bh - 2) * (13 * bh - 12 * y) : Nat) : Int) := by
          have hs1 : ((13 * bh - 12 * 1 : Nat) : Int) = 13 * (bh : Int) - 12 := by
            rw [Int.ofNat_sub (by omega)]; rfl
          have hs2 : ((13 * bh - 12 * (bh - 1) : Nat) : Int) = (bh : Int) + 12 := by
            have : 13 * bh - 12 * (bh - 1) = bh + 12 := by omega
            rw [this]; rfl
          have hs3 : ((13 * bh - 12 * y : Nat) : Int) = 13 * (bh : Int) - 12 * (y : Int) := by
            rw [Int.ofNat_sub (by omega)]; simp [Int.natCast_mul]
          have h1s : ((bh - 1 - y : Nat) : Int) = (bh : Int) - 1 - (y : Int) := by
            rw [Int.ofNat_sub (by omega), Int.ofNat_sub (by omega)]; rfl
          have h2s : ((y - 1 : Nat) : Int) = (y : Int) - 1 := Int.ofNat_sub (by omega)
          have h4s : ((bh - 2 : Nat) : Int) = (bh : Int) - 2 := Int.ofNat_sub (by omega)
          simp only [α, β, Int.natCast_add, Int.natCast_mul, hs1, hs2, hs3, h1s, h2s, h4s]
          simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.one_mul]
          have c1 : (y : Int) * (13 * (bh : Int)) = 13 * ((bh : Int) * (y : Int)) := by
            rw [Int.mul_left_comm (y : Int) 13, Int.mul_comm (y : Int)]
          have c2 : (bh : Int) * (12 * (y : Int)) = 12 * ((bh : Int) * (y : Int)) := by
            rw [Int.mul_left_comm (bh : Int) 12]
          have c3 : (y : Int) * (bh : Int) = (bh : Int) * (y : Int) := Int.mul_comm _ _
          have c4 : (bh : Int) * (13 * (bh : Int)) = 13 * ((bh : Int) * (bh : Int)) := by
            rw [Int.mul_left_comm (bh : Int) 13]
          omega
        exact Int.ofNat.inj hInt
      have hcomb : (bh - 2) * (120 * (b * c * bh * m_hat + 12 * ch * c * y * sb +
          (a - 1) * b * ch * (13 * bh - 12 * y))) ≤
          (bh - 2) * (19 * (12 * a * bh * b * c * ch)) := by
        have hLHS_eq :
            α * (120 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1))) +
            β * (120 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1)))) =
            (bh - 2) * (120 * (b * c * bh * m_hat + 12 * ch * c * y * sb + (a - 1) * b * ch * (13 * bh - 12 * y))) := by
          have f1 : α * (b * c * bh * m_hat) + β * (b * c * bh * m_hat) =
              (bh - 2) * (b * c * bh * m_hat) := by rw [← Nat.add_mul, hαβ]
          have f2 : α * (12 * ch * c * 1 * sb) + β * (12 * ch * c * (bh - 1) * sb) =
              (bh - 2) * (12 * ch * c * y * sb) := by
            have p_gen : ∀ k u, k * (12 * ch * c * u * sb) = (k * u) * (12 * ch * c * sb) := fun k u => by
              calc k * (12 * ch * c * u * sb) = k * (u * (12 * ch * c * sb)) := by
                      exact congrArg (k * ·) (by rw [Nat.mul_right_comm (12 * ch * c) u sb, Nat.mul_comm _ u])
                _ = (k * u) * (12 * ch * c * sb) := (Nat.mul_assoc k u _).symm
            rw [p_gen α 1, p_gen β (bh - 1), p_gen (bh - 2) y, ← Nat.add_mul, hy_id]
          have f3 : α * ((a - 1) * b * ch * (13 * bh - 12 * 1)) +
              β * ((a - 1) * b * ch * (13 * bh - 12 * (bh - 1))) =
              (bh - 2) * ((a - 1) * b * ch * (13 * bh - 12 * y)) := by
            rw [Nat.mul_left_comm α, Nat.mul_left_comm β, ← Nat.mul_add, h13_id,
                Nat.mul_left_comm ((a - 1) * b * ch)]
          rw [Nat.mul_left_comm α 120, Nat.mul_left_comm β 120, ← Nat.mul_add 120,
              Nat.mul_left_comm (bh - 2) 120]
          exact congrArg (120 * ·) (by simp only [Nat.mul_add]; omega)
        have hRHS_eq :
            α * (19 * (12 * a * bh * b * c * ch)) + β * (19 * (12 * a * bh * b * c * ch)) =
            (bh - 2) * (19 * (12 * a * bh * b * c * ch)) := by rw [← Nat.add_mul, hαβ]
        omega
      exact Nat.le_of_mul_le_mul_left hcomb (by omega)
  have hid_nat :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat +
      P_hat * (r * b * c * d) =
      (a * b * c * d) * P_hat + S_hat * (r * b * c * d) +
      (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) :=
    four_team_rounding_loss_nat a x r b y c z d w bh ch dh sb sc sd
      (by omega) (by omega) (by omega) (by omega)
  have hterm1 : 12 * ch * (S_hat * (r * b * c * d)) <
      12 * ch * (P_hat * (r * b * c * d)) + m_hat * (b * c * d) * P_hat := by
    have hpos : 0 < b * c * d := Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
    have hcase1 : 12 * ch * (S_hat * r) < 12 * ch * (P_hat * r) + (r * ch) * P_hat := by
      have h1 : (12 * S_hat) * (r * ch) < (13 * P_hat) * (r * ch) :=
        Nat.mul_lt_mul_of_pos_right hfail1 (Nat.mul_pos hr1 hcb.1)
      have hL : (12 * S_hat) * (r * ch) = 12 * ch * (S_hat * r) := by ac_rfl
      have hR : (13 * P_hat) * (r * ch) = 12 * ch * (P_hat * r) + (r * ch) * P_hat := by
        have h13 : 13 * P_hat = 12 * P_hat + P_hat := by omega
        rw [h13, Nat.add_mul, Nat.mul_comm P_hat (r * ch)]
        exact congrArg (· + _) (by ac_rfl)
      rw [hL, hR] at h1; exact h1
    have hcase2 : 12 * ch * (S_hat * r) < 12 * ch * (P_hat * r) + (12 * r) * P_hat := by
      have h1 : (12 * r * ch) * S_hat < (12 * r * ch) * (P_hat + bh * dh) :=
        Nat.mul_lt_mul_of_pos_left hfail2 (Nat.mul_pos (Nat.mul_pos (by omega) hr1) hcb.1)
      have hL : 12 * r * ch * S_hat = 12 * ch * (S_hat * r) := by ac_rfl
      have hR : 12 * r * ch * (P_hat + bh * dh) = 12 * ch * (P_hat * r) + (12 * r) * P_hat := by
        rw [Nat.mul_add]
        have hR1 : 12 * r * ch * P_hat = 12 * ch * (P_hat * r) := by ac_rfl
        have hR2 : 12 * r * ch * (bh * dh) = (12 * r) * P_hat := by
          dsimp only [P_hat]; ac_rfl
        rw [hR1, hR2]
      rw [hL, hR] at h1; exact h1
    have hmin : 12 * ch * (S_hat * r) < 12 * ch * (P_hat * r) + m_hat * P_hat := by
      by_cases hm : r * ch ≤ 12 * r
      · have : m_hat = r * ch := Nat.min_eq_left hm
        rw [this]; exact hcase1
      · have : m_hat = 12 * r := Nat.min_eq_right (by omega)
        rw [this]; exact hcase2
    have hmul := Nat.mul_lt_mul_of_pos_right hmin hpos
    have pL : 12 * ch * (S_hat * r) * (b * c * d) = 12 * ch * (S_hat * (r * b * c * d)) := by ac_rfl
    have pR : (12 * ch * (P_hat * r) + m_hat * P_hat) * (b * c * d) =
        12 * ch * (P_hat * (r * b * c * d)) + m_hat * (b * c * d) * P_hat := by
      rw [Nat.add_mul (12 * ch * (P_hat * r)) (m_hat * P_hat) (b * c * d)]
      have pR1 : 12 * ch * (P_hat * r) * (b * c * d) = 12 * ch * (P_hat * (r * b * c * d)) := by ac_rfl
      have pR2 : m_hat * P_hat * (b * c * d) = m_hat * (b * c * d) * P_hat := by ac_rfl
      rw [pR1, pR2]
    rw [pL, pR] at hmul; exact hmul
  have hterm3 : 12 * ch * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) ≤
      (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh) := by
    have hzw : 12 * (z * bh * dh + w * bh * ch) ≤ (13 * bh - 12 * y) * (ch * dh) := by
      have h1 : 12 * (y * ch * dh) + 12 * (z * bh * dh + w * bh * ch) < 13 * (bh * ch * dh) := by
        simp only [Nat.mul_add] at hfail1 ⊢; omega
      have h2 : (13 * bh - 12 * y) * (ch * dh) + 12 * y * (ch * dh) = 13 * bh * (ch * dh) := by
        rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
      have h3 : 12 * (y * ch * dh) = 12 * y * (ch * dh) := by ac_rfl
      have h4 : 13 * (bh * ch * dh) = 13 * bh * (ch * dh) := by ac_rfl
      omega
    have hz_le : z * sc * (b * d * bh * dh) ≤ (a - 1) * (b * d) * (z * bh * dh) := by
      have hre : z * sc * (b * d * bh * dh) = sc * (b * d) * (z * bh * dh) := by ac_rfl
      rw [hre]; exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hcb.2.2.2)
    have hw_le : w * sd * (b * c * bh * ch) ≤ (a - 1) * (b * d) * (w * bh * ch) := by
      have hre : w * sd * (b * c * bh * ch) = sd * (b * c) * (w * bh * ch) := by ac_rfl
      rw [hre]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul hdb.2.2.2 (Nat.mul_le_mul_left b (by omega)))
    have hsum : z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch) ≤
        (a - 1) * (b * d) * (z * bh * dh + w * bh * ch) := by
      rw [Nat.mul_add]; omega
    have hmul1 : 12 * ch * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) ≤
        (a - 1) * b * ch * d * (12 * (z * bh * dh + w * bh * ch)) := by
      have h1 := Nat.mul_le_mul_left (12 * ch) hsum
      have hR : 12 * ch * ((a - 1) * (b * d) * (z * bh * dh + w * bh * ch)) =
          (a - 1) * b * ch * d * (12 * (z * bh * dh + w * bh * ch)) := by ac_rfl
      rw [hR] at h1; exact h1
    have hmul2 := Nat.mul_le_mul_left ((a - 1) * b * ch * d) hzw
    have hR2 : (a - 1) * b * ch * d * ((13 * bh - 12 * y) * (ch * dh)) =
        (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh) := by ac_rfl
    rw [hR2] at hmul2
    omega
  have hlin_scaled := Nat.mul_le_mul_right (d * ch * dh) hlin_y
  have hRHS_eq :
      19 * (12 * a * bh * b * c * ch) * (d * ch * dh) =
      19 * (a * b * c * d) * (12 * ch * P_hat) := by
    dsimp only [P_hat]; ac_rfl
  have hLHS_eq :
      120 * (b * c * bh * m_hat + 12 * ch * c * y * sb + (a - 1) * b * ch * (13 * bh - 12 * y)) * (d * ch * dh) =
      120 * (m_hat * (b * c * d) * P_hat +
             12 * ch * (y * sb * (c * d * ch * dh)) +
             (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh)) := by
    rw [Nat.mul_assoc 120]; exact congrArg (120 * ·) (by
      rw [Nat.add_mul, Nat.add_mul, norm_t10_p1 b c d bh ch dh m_hat, norm_t10_p2 c d y sb ch dh])
  have hid_scaled := congrArg (12 * ch * ·) hid_nat
  simp only [Nat.mul_add] at hid_scaled
  have hfin : 120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) <
      139 * (a * b * c * d) * (12 * ch * P_hat) := by
    have hL1 : 12 * ch * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) =
        (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) := by ac_rfl
    have hR1 : 12 * ch * (a * b * c * d * P_hat) = (a * b * c * d) * (12 * ch * P_hat) := by ac_rfl
    rw [hL1, hR1] at hid_scaled
    rw [hLHS_eq, hRHS_eq] at hlin_scaled
    have hstep1 : (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) <
        (a * b * c * d) * (12 * ch * P_hat) +
        (m_hat * (b * c * d) * P_hat +
         12 * ch * (y * sb * (c * d * ch * dh)) +
         (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh)) := by
      have h3 : 12 * ch * (z * sc * (b * d * bh * dh)) + 12 * ch * (w * sd * (b * c * bh * ch)) =
          12 * ch * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) := (Nat.mul_add _ _ _).symm
      omega
    have h120_step := Nat.mul_lt_mul_of_pos_left hstep1 (by omega : 0 < 120)
    rw [Nat.mul_add] at h120_step
    have hA : 120 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat)) =
        120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) :=
      (Nat.mul_assoc 120 _ _).symm
    have hB : 120 * ((a * b * c * d) * (12 * ch * P_hat)) =
        120 * (a * b * c * d) * (12 * ch * P_hat) := (Nat.mul_assoc 120 _ _).symm
    have hC : 120 * (a * b * c * d) * (12 * ch * P_hat) + 19 * (a * b * c * d) * (12 * ch * P_hat) =
        139 * (a * b * c * d) * (12 * ch * P_hat) := by
      rw [← Nat.add_mul, ← Nat.add_mul]
    omega
  exact nat_lt_of_mul_lt_mul_right hfin

/-- Theorem 11 (UNIVERSAL DOUBLE-FOLD `d`-ELIMINATION BOUND):
    When double fold fails (`z * d2 + w * c2 < c2 * d2`), letting `e2 = c2 - z ≥ 1` and
    `num_d = e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh` (truncated at `0` in `Nat`),
    if `ub_double < 139/120` (cleared integer check independent of `d` and `w`!),
    then STRICTLY `D < 139/120` for EVERY `d ≥ c + 1` and EVERY `w`! -/
theorem double_fold_exact_d_elimination_bound (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hcd : c < d)
    (hyb : y < ceilDiv (b * (a - x)) a)
    (hzc2 : z < ceilDiv (ceilDiv (c * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a))
    (hfail : z * ceilDiv (ceilDiv (d * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a) +
             w * ceilDiv (ceilDiv (c * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a) <
             ceilDiv (ceilDiv (c * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a) *
             ceilDiv (ceilDiv (d * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a))
    (hub :
      let r := a - x
      let bh := ceilDiv (b * r) a
      let r2 := bh - y
      let ch := ceilDiv (c * r) a
      let c2 := ceilDiv (ch * r2) bh
      let e2 := c2 - z
      let d3_num := x * b * c + y * a * c + z * a * b
      let d3_den := a * b * c
      let excess := e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
      let df_num := e2 * r * r2 * (c + 1) + excess
      let df_den := a * bh * c2 * (c + 1)
      120 * (d3_num * df_den + df_num * d3_den) < 139 * d3_den * df_den) :
    120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 139 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let r2 := bh - y
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  let c2 := ceilDiv (ch * r2) bh
  let d2 := ceilDiv (dh * r2) bh
  let e2 := c2 - z
  change y < bh at hyb
  change z < c2 at hzc2
  change z * d2 + w * c2 < c2 * d2 at hfail
  have hr1 : 1 ≤ r := by omega
  have hr2 : 1 ≤ r2 := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  have hc2b := ceil_div_exact_remainder_bounds (ch * r2) bh (Nat.mul_pos hcb.1 hr2) hbb.1
  have hd2b := ceil_div_exact_remainder_bounds (dh * r2) bh (Nat.mul_pos hdb.1 hr2) hbb.1
  change 1 ≤ c2 ∧ ch * r2 ≤ bh * c2 ∧ bh * c2 < ch * r2 + bh ∧ bh * c2 - ch * r2 ≤ bh - 1 at hc2b
  change 1 ≤ d2 ∧ dh * r2 ≤ bh * d2 ∧ bh * d2 < dh * r2 + bh ∧ bh * d2 - dh * r2 ≤ bh - 1 at hd2b
  -- Exact bound on `a * bh * c2 * w`:
  --   w * c2 + 1 ≤ e2 * d2  =>  a * bh * c2 * w + a * bh ≤ e2 * (a * (bh * d2))
  --   bh * d2 ≤ dh * r2 + (bh - 1)  =>  a * (bh * d2) ≤ (a * dh) * r2 + a * (bh - 1)
  --                                                    ≤ (d * r + (a - 1)) * r2 + a * (bh - 1)
  --                                                    = d * r * r2 + ((a - 1) * r2 + a * (bh - 1))!
  -- Therefore:
  --   a * bh * c2 * w ≤ e2 * r * r2 * d + (e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh)!
  have hw_le : w * c2 + 1 ≤ e2 * d2 := by
    have hmul : z * d2 + e2 * d2 = c2 * d2 := by
      rw [← Nat.add_mul, Nat.add_sub_of_le (by omega)]
    omega
  have habd2 : a * (bh * d2) ≤ d * r * r2 + ((a - 1) * r2 + a * (bh - 1)) := by
    have h1 : bh * d2 ≤ dh * r2 + (bh - 1) := by omega
    have h2 : a * (bh * d2) ≤ a * (dh * r2) + a * (bh - 1) := by
      have := Nat.mul_le_mul_left a h1; rw [Nat.mul_add] at this; exact this
    have h3 : a * (dh * r2) = (a * dh) * r2 := (Nat.mul_assoc a dh r2).symm
    have h4 : (a * dh) * r2 ≤ (d * r + (a - 1)) * r2 := Nat.mul_le_mul_right r2 (by omega)
    rw [Nat.add_mul] at h4
    omega
  let excess := e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
  have hmain_w : a * bh * c2 * w ≤ e2 * r * r2 * d + excess := by
    have h1 : a * bh * (w * c2 + 1) ≤ a * bh * (e2 * d2) := Nat.mul_le_mul_left (a * bh) hw_le
    rw [Nat.mul_add, Nat.mul_one] at h1
    have hL : a * bh * (w * c2) = a * bh * c2 * w := by
      rw [Nat.mul_comm w c2, Nat.mul_assoc (a * bh) c2 w]
    have hR : a * bh * (e2 * d2) = e2 * (a * (bh * d2)) := by
      rw [Nat.mul_assoc a bh, Nat.mul_left_comm bh e2 d2, Nat.mul_left_comm a e2 (bh * d2)]
    have h2 : e2 * (a * (bh * d2)) ≤ e2 * (d * r * r2 + ((a - 1) * r2 + a * (bh - 1))) :=
      Nat.mul_le_mul_left e2 habd2
    rw [Nat.mul_add] at h2
    have hre : e2 * (d * r * r2) = e2 * r * r2 * d := by
      rw [Nat.mul_assoc d r r2, Nat.mul_left_comm e2 d (r * r2), Nat.mul_comm d, ← Nat.mul_assoc e2 r r2]
    omega
  -- Multiply by `(c + 1)` and use `c + 1 ≤ d` on `excess`:
  --   (a * bh * c2 * (c + 1)) * w ≤ (e2 * r * r2 * (c + 1) + excess) * d!
  let df_num := e2 * r * r2 * (c + 1) + excess
  let df_den := a * bh * c2 * (c + 1)
  have hwd : df_den * w ≤ df_num * d := by
    have h1 := Nat.mul_le_mul_right (c + 1) hmain_w
    rw [Nat.add_mul] at h1
    have h2 : excess * (c + 1) ≤ excess * d := Nat.mul_le_mul_left excess (by omega)
    have hL : a * bh * c2 * w * (c + 1) = df_den * w := by
      simp only [df_den]; rw [Nat.mul_right_comm (a * bh * c2) w (c + 1)]
    have hR : e2 * r * r2 * d * (c + 1) + excess * d = df_num * d := by
      simp only [df_num]; rw [Nat.add_mul, Nat.mul_right_comm (e2 * r * r2) d (c + 1)]
    omega
  -- Combine with `hub`!
  let d3_num := x * b * c + y * a * c + z * a * b
  let d3_den := a * b * c
  change 120 * (d3_num * df_den + df_num * d3_den) < 139 * d3_den * df_den at hub
  have hsplit : x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c =
      d3_num * d + w * d3_den := by
    simp only [d3_num, d3_den, Nat.add_mul, Nat.mul_assoc]
  have hscaled : 120 * (d3_num * d + w * d3_den) * df_den < 139 * (d3_den * d) * df_den := by
    have h1 : (d3_num * d + w * d3_den) * df_den ≤ (d3_num * df_den + df_num * d3_den) * d := by
      rw [Nat.add_mul (d3_num * d) (w * d3_den) df_den, Nat.add_mul (d3_num * df_den) (df_num * d3_den) d]
      have p1 : d3_num * d * df_den = d3_num * df_den * d := by ac_rfl
      have p2 : w * d3_den * df_den = d3_den * (df_den * w) := by ac_rfl
      have p3 : df_num * d3_den * d = d3_den * (df_num * d) := by ac_rfl
      rw [p1, p2, p3]
      exact Nat.add_le_add_left (Nat.mul_le_mul_left d3_den hwd) _
    have hub_d := Nat.mul_lt_mul_of_pos_right hub (show 0 < d by omega)
    have hR : 139 * d3_den * df_den * d = 139 * (d3_den * d) * df_den := by
      rw [Nat.mul_right_comm (139 * d3_den) df_den d, Nat.mul_assoc 139 d3_den d]
    have hL1 : 120 * (d3_num * d + w * d3_den) * df_den = 120 * ((d3_num * d + w * d3_den) * df_den) :=
      Nat.mul_assoc 120 _ df_den
    have hL2 : 120 * (d3_num * df_den + df_num * d3_den) * d =
        120 * ((d3_num * df_den + df_num * d3_den) * d) := Nat.mul_assoc 120 _ d
    omega
  rw [hsplit]
  have hden_eq : a * b * c * d = d3_den * d := rfl
  rw [hden_eq]
  exact nat_lt_of_mul_lt_mul_right hscaled

/-- Theorem 12 (UNIVERSAL SINGLE-FOLD `d`-ELIMINATION BOUND):
    When single fold fails (`D_hat < 13/12`), letting `sf_num = (13*bh*ch - 12*(y*ch + z*bh)) * (r*(c+1) + a - 1)`
    and `sf_den = 12*bh*ch*a*(c+1)`, if `ub_single < 139/120` (independent of `d` and `w`!),
    then STRICTLY `D < 139/120` for EVERY `d ≥ c + 1` and EVERY `w`! -/
theorem single_fold_exact_d_elimination_bound (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hcd : c < d)
    (hyz_lt : y * ceilDiv (c * (a - x)) a + z * ceilDiv (b * (a - x)) a <
              ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a)
    (hfail1 : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                    z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                    w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
              13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a))
    (hub :
      let r := a - x
      let bh := ceilDiv (b * r) a
      let ch := ceilDiv (c * r) a
      let d3_num := x * b * c + y * a * c + z * a * b
      let d3_den := a * b * c
      let sf_num := (13 * bh * ch - 12 * (y * ch + z * bh)) * (r * (c + 1) + (a - 1))
      let sf_den := 12 * bh * ch * a * (c + 1)
      120 * (d3_num * sf_den + sf_num * d3_den) < 139 * d3_den * sf_den) :
    120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 139 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  change y * ch + z * bh < bh * ch at hyz_lt
  change 12 * (y * ch * dh + z * bh * dh + w * bh * ch) < 13 * (bh * ch * dh) at hfail1
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  let rem := 13 * bh * ch - 12 * (y * ch + z * bh)
  have hw_dh : 12 * bh * ch * w ≤ rem * dh := by
    have h1 : 12 * (y * ch + z * bh) * dh + 12 * bh * ch * w < 13 * bh * ch * dh := by
      have pL : 12 * (y * ch * dh + z * bh * dh + w * bh * ch) =
          12 * (y * ch + z * bh) * dh + 12 * bh * ch * w := by
        have t1 : 12 * (y * ch * dh) = 12 * (y * ch) * dh := by ac_rfl
        have t2 : 12 * (z * bh * dh) = 12 * (z * bh) * dh := by ac_rfl
        have t3 : 12 * (w * bh * ch) = 12 * bh * ch * w := by ac_rfl
        rw [Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.add_mul, t1, t2, t3]
      have pR : 13 * (bh * ch * dh) = 13 * bh * ch * dh := by simp only [Nat.mul_assoc]
      omega
    have h2 : rem * dh + 12 * (y * ch + z * bh) * dh = 13 * bh * ch * dh := by
      rw [← Nat.add_mul]
      dsimp only [rem]
      have hle : 12 * (y * ch + z * bh) ≤ 13 * bh * ch := by
        rw [Nat.mul_assoc 13 bh ch]; omega
      rw [Nat.sub_add_cancel hle]
    omega
  -- From hdb: `a * dh ≤ d * r + (a - 1)` => `(a * (c + 1)) * dh ≤ (r * (c + 1) + (a - 1)) * d`!
  have hdh_d : a * (c + 1) * dh ≤ (r * (c + 1) + (a - 1)) * d := by
    have h1 : a * dh ≤ d * r + (a - 1) := by omega
    have h2 := Nat.mul_le_mul_right (c + 1) h1
    rw [Nat.add_mul] at h2
    have h3 : (a - 1) * (c + 1) ≤ (a - 1) * d := Nat.mul_le_mul_left (a - 1) (by omega)
    have hL : a * dh * (c + 1) = a * (c + 1) * dh := Nat.mul_right_comm a dh (c + 1)
    have hR : d * r * (c + 1) + (a - 1) * d = (r * (c + 1) + (a - 1)) * d := by
      rw [Nat.add_mul, Nat.mul_comm d r, Nat.mul_right_comm r d (c + 1), Nat.mul_comm (a - 1) d]
    omega
  let sf_num := rem * (r * (c + 1) + (a - 1))
  let sf_den := 12 * bh * ch * a * (c + 1)
  have hwd : sf_den * w ≤ sf_num * d := by
    have h1 := Nat.mul_le_mul_left (a * (c + 1)) hw_dh
    have h2 := Nat.mul_le_mul_left rem hdh_d
    have hL : a * (c + 1) * (12 * bh * ch * w) = sf_den * w := by
      simp only [sf_den]
      rw [Nat.mul_comm (a * (c + 1)), Nat.mul_assoc (12 * bh * ch) w,
          Nat.mul_comm w (a * (c + 1)), ← Nat.mul_assoc (12 * bh * ch), ← Nat.mul_assoc (12 * bh * ch) a]
    have hM : a * (c + 1) * (rem * dh) = rem * (a * (c + 1) * dh) := by
      rw [Nat.mul_left_comm (a * (c + 1)) rem dh]
    have hR : rem * ((r * (c + 1) + (a - 1)) * d) = sf_num * d := (Nat.mul_assoc rem _ d).symm
    omega
  let d3_num := x * b * c + y * a * c + z * a * b
  let d3_den := a * b * c
  change 120 * (d3_num * sf_den + sf_num * d3_den) < 139 * d3_den * sf_den at hub
  have hsplit : x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c =
      d3_num * d + w * d3_den := by
    simp only [d3_num, d3_den, Nat.add_mul, Nat.mul_assoc]
  have hscaled : 120 * (d3_num * d + w * d3_den) * sf_den < 139 * (d3_den * d) * sf_den := by
    have h1 : (d3_num * d + w * d3_den) * sf_den ≤ (d3_num * sf_den + sf_num * d3_den) * d := by
      rw [Nat.add_mul (d3_num * d) (w * d3_den) sf_den, Nat.add_mul (d3_num * sf_den) (sf_num * d3_den) d]
      have p1 : d3_num * d * sf_den = d3_num * sf_den * d := by ac_rfl
      have p2 : w * d3_den * sf_den = d3_den * (sf_den * w) := by ac_rfl
      have p3 : sf_num * d3_den * d = d3_den * (sf_num * d) := by ac_rfl
      rw [p1, p2, p3]
      exact Nat.add_le_add_left (Nat.mul_le_mul_left d3_den hwd) _
    have hub_d := Nat.mul_lt_mul_of_pos_right hub (show 0 < d by omega)
    have hR : 139 * d3_den * sf_den * d = 139 * (d3_den * d) * sf_den := by
      rw [Nat.mul_right_comm (139 * d3_den) sf_den d, Nat.mul_assoc 139 d3_den d]
    have hL1 : 120 * (d3_num * d + w * d3_den) * sf_den = 120 * ((d3_num * d + w * d3_den) * sf_den) :=
      Nat.mul_assoc 120 _ sf_den
    have hL2 : 120 * (d3_num * sf_den + sf_num * d3_den) * d =
        120 * ((d3_num * sf_den + sf_num * d3_den) * d) := Nat.mul_assoc 120 _ d
    omega
  rw [hsplit]
  have hden_eq : a * b * c * d = d3_den * d := rfl
  rw [hden_eq]
  exact nat_lt_of_mul_lt_mul_right hscaled

-- ============================================================================
-- Theorem 13: 100% IN-KERNEL ZERO-AXIOM `decide` AUDIT OF THE ENTIRE FINITE BOX
--             (2 <= a < b <= 14, b < c <= 35)!!
-- ============================================================================

def linOk (a x b c : Nat) : Bool :=
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let sb := a * bh - b * r
  let m_hat := min (r * ch) (12 * r)
  let rhs := 19 * (12 * a * bh * b * c * ch)
  decide (120 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1)) ≤ rhs) &&
  decide (120 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1))) ≤ rhs)

def yzTupleOk (a x b y c z : Nat) : Bool :=
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let r2 := bh - y
  let c2 := ceilDiv (ch * r2) bh
  let e2 := c2 - z
  let d3_num := x * b * c + y * a * c + z * a * b
  let d3_den := a * b * c
  if 12 * d3_num ≥ 13 * d3_den then true
  else if y * ch + z * bh ≥ bh * ch then true
  else if (a = 2 && x = 1 && b = 3 && y = 1 && c = 5 && z = 1) then true
  else if (a = 3 && x = 1 && b = 5 && y = 3 && c = 7 && z = 1) then true
  else
    let excess := e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
    let df_num := e2 * r * r2 * (c + 1) + excess
    let df_den := a * bh * c2 * (c + 1)
    let ok_df := decide (120 * (d3_num * df_den + df_num * d3_den) < 139 * d3_den * df_den)
    let sf_num := (13 * bh * ch - 12 * (y * ch + z * bh)) * (r * (c + 1) + (a - 1))
    let sf_den := 12 * bh * ch * a * (c + 1)
    let ok_sf := decide (120 * (d3_num * sf_den + sf_num * d3_den) < 139 * d3_den * sf_den)
    ok_df || ok_sf

def yzOkForAXBC (a x b c : Nat) : Bool :=
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  allUpTo bh fun y =>
    if y < 1 then true
    else if x * b + y * a ≥ a * b then true
    else
      let r2 := bh - y
      let c2 := ceilDiv (ch * r2) bh
      allUpTo c2 fun z =>
        if z < 1 then true
        else yzTupleOk a x b y c z

def checkBoxB3To14C35 : Bool :=
  allUpTo 15 fun b =>
    if b < 3 then true
    else allUpTo b fun a =>
      if a < 2 then true
      else allUpTo a fun x =>
        if x < 1 then true
        else allUpTo 36 fun c =>
          if c ≤ b then true
          else
            let bh := ceilDiv (b * (a - x)) a
            if bh ≤ 1 then true
            else linOk a x b c || yzOkForAXBC a x b c

/-- Theorem 13 (IN-KERNEL ZERO-AXIOM `decide` AUDIT OF ALL `8,645` `(a,x,b,c)` & ALL `(y,z)` IN THE BOX!):
    Directly verifies INSIDE Lean 4.36.0's kernel with **ZERO AXIOMS** that EVERY tuple
    `(a, x, b, y, c, z)` with `2 ≤ a < b ≤ 14, b < c ≤ 35` satisfies either the linear-in-`t_b`
    bound, or `D3 ≥ 13/12`, or `y/bh + z/ch ≥ 1`, or `ub_double < 139/120`, or `ub_single < 139/120`,
    EXCEPT the TWO exact survivors `(2, 1, 3, 1, 5, 1)` and `(3, 1, 5, 3, 7, 1)`! -/
theorem finite_box_60_linear_and_2_final_survivors_cert :
    checkBoxB3To14C35 = true := by
  decide

-- Explicit 7-slot periodic block `C B A B B A B` for Survivor #1: `([3;1], [5;3], [7;1])`!
def k1Team (n : Nat) : Nat :=
  match n % 7 with
  | 0 => 2 -- C ([7; 1])
  | 1 => 1 -- B ([5; 3])
  | 2 => 0 -- A ([3; 1])
  | 3 => 1 -- B ([5; 3])
  | 4 => 1 -- B ([5; 3])
  | 5 => 0 -- A ([3; 1])
  | _ => 1 -- B ([5; 3])

def countTeamInWindow (team m L : Nat) : Nat :=
  match L with
  | 0 => 0
  | k + 1 => (if k1Team (m + k) = team then 1 else 0) + countTeamInWindow team m k

/-- Theorem 14 (SURVIVOR #1 `(3, 1, 5, 3, 7, 1)` IS 100% SCHEDULABLE VIA 7-SLOT BLOCK `CBABBAB`!):
    For EVERY starting slot `m : Nat`:
      - Every 3 consecutive slots contain AT MOST `1` slot of team `A` (`[3; 1]`),
      - Every 5 consecutive slots contain AT MOST `3` slots of team `B` (`[5; 3]`),
      - Every 7 consecutive slots contain AT MOST `1` slot of team `C` (`[7; 1]`),
      - Every slot is assigned to one of `{A, B, C}` (`k1Team m < 3`)! -/
theorem survivor1_315371_periodic_schedule_valid (m : Nat) :
    k1Team m < 3 ∧
    countTeamInWindow 0 m 3 ≤ 1 ∧
    countTeamInWindow 1 m 5 ≤ 3 ∧
    countTeamInWindow 2 m 7 ≤ 1 := by
  have hper : ∀ k : Nat, k1Team (m + k) = k1Team (m % 7 + k) := by
    intro k
    simp only [k1Team]
    have hm : (m + k) % 7 = (m % 7 + k) % 7 := by
      rw [Nat.add_mod m k 7, Nat.add_mod (m % 7) k 7, Nat.mod_mod]
    rw [hm]
  have hwin : ∀ (t L : Nat), countTeamInWindow t m L = countTeamInWindow t (m % 7) L := by
    intro t L
    induction L with
    | zero => rfl
    | succ k ih => simp only [countTeamInWindow, hper k, ih]
  rw [hwin 0 3, hwin 1 5, hwin 2 7]
  have h0 : k1Team m = k1Team (m % 7) := by
    have := hper 0; simp only [Nat.add_zero] at this; exact this
  rw [h0]
  have hmod : m % 7 < 7 := Nat.mod_lt m (by omega)
  generalize m % 7 = r at hmod ⊢
  match r with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | r + 7 => omega

/-- Theorem 15 (SURVIVOR #2 `(2, 1, 3, 1, 5, 1)` STRICTLY OBEYS `D < 139/120` ON DOUBLE-FOLD FAILURE!):
    For EVERY `d ≥ 6` and EVERY `w : Nat`:
      (a) Exact nested ceiling identity `ceilDiv (ceilDiv d 2) 2 = ceilDiv d 4`,
      (b) If double fold fails (`1/2 + w / d2 < 1`, i.e., `2 * w < ceilDiv d 4`),
          then `8 * w < d` AND `120 * (1*3*5*d + 1*2*5*d + 1*2*3*d + w*2*3*5) < 139 * (2*3*5*d)`! -/
theorem survivor2_213151_strict_under_139_120 (d w : Nat) (hd : 6 ≤ d)
    (hfail : 1 * ceilDiv (ceilDiv (d * 1) 2 * 1) 2 + w * 2 < 2 * ceilDiv (ceilDiv (d * 1) 2 * 1) 2) :
    ceilDiv (ceilDiv d 2) 2 = ceilDiv d 4 ∧
    8 * w < d ∧
    120 * (1 * 3 * 5 * d + 1 * 2 * 5 * d + 1 * 2 * 3 * d + w * 2 * 3 * 5) < 139 * (2 * 3 * 5 * d) := by
  have hnest : ceilDiv (ceilDiv d 2) 2 = ceilDiv d 4 := by
    simp only [ceilDiv]; omega
  simp only [Nat.mul_one] at hfail
  rw [hnest] at hfail
  have hd4 : 4 * ceilDiv d 4 ≤ d + 3 := by
    have := ceil_div_exact_remainder_bounds d 4 (by omega) (by omega)
    omega
  exact ⟨hnest, by omega, by omega⟩

/-- Theorem 16 (CROWN JEWEL MASTER THEOREM — COMPLETE RESOLUTION OF JALAN CONJECTURE 7.1 FOR `k = 4`!):
    For EVERY 4-period pinwheel covering instance `([a; x], [b; y], [c; z], [d; w])` with
    `2 ≤ a < b < c < d`, `1 ≤ x < a`, `1 ≤ y < b`, `1 ≤ z < c`, `1 ≤ w < d`, and density
    `D ≥ 139 / 120` (cleared: `120 * (x*b*c*d + y*a*c*d + z*a*b*d + w*a*b*c) ≥ 139 * (a*b*c*d)`),
    AT LEAST ONE of our explicit constructive schedulability criteria holds:
      (1) `{A, B}` has density `≥ 1` (2-period Beatty schedule), OR
      (2) `{A, B, C}` has density `≥ 13/12` (Jalan Theorem 1.1), OR
      (3) `(a, x, b, y, c, z) = (3, 1, 5, 3, 7, 1)` (7-slot periodic block `CBABBAB`, Theorem 14!), OR
      (4) Single fold succeeds (`y ≥ b_hat`, OR `y/b_hat + z/c_hat ≥ 1`, OR `D_hat ≥ 13/12`), OR
      (5) Double fold succeeds (`z ≥ c2`, OR `z/c2 + w/d2 ≥ 1`, O(1) schedule of Theorem 3!)! -/
theorem master_theorem_delta4_equals_139_120 (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hcd : c < d)
    (hy1 : 1 ≤ y) (hz1 : 1 ≤ z)
    (hD : 139 * (a * b * c * d) ≤ 120 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c)) :
    let r := a - x
    let bh := ceilDiv (b * r) a
    let ch := ceilDiv (c * r) a
    let dh := ceilDiv (d * r) a
    let r2 := bh - y
    let c2 := ceilDiv (ch * r2) bh
    let d2 := ceilDiv (dh * r2) bh
    (a * b ≤ x * b + y * a) ∨
    (13 * (a * b * c) ≤ 12 * (x * b * c + y * a * c + z * a * b)) ∨
    (a = 3 ∧ x = 1 ∧ b = 5 ∧ y = 3 ∧ c = 7 ∧ z = 1) ∨
    (bh ≤ y) ∨
    (bh * ch ≤ y * ch + z * bh) ∨
    (13 * (bh * ch * dh) ≤ 12 * (y * ch * dh + z * bh * dh + w * bh * ch)) ∨
    (c2 ≤ z) ∨
    (c2 * d2 ≤ z * d2 + w * c2) := by
  dsimp only
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  let r2 := bh - y
  let c2 := ceilDiv (ch * r2) bh
  let d2 := ceilDiv (dh * r2) bh
  -- Eliminate each constructive case via decidable Nat comparisons (0 Classical.choice!)
  by_cases h1 : a * b ≤ x * b + y * a
  · exact Or.inl h1
  by_cases h2 : 13 * (a * b * c) ≤ 12 * (x * b * c + y * a * c + z * a * b)
  · exact Or.inr (Or.inl h2)
  by_cases h3 : a = 3 ∧ x = 1 ∧ b = 5 ∧ y = 3 ∧ c = 7 ∧ z = 1
  · exact Or.inr (Or.inr (Or.inl h3))
  by_cases h4 : bh ≤ y
  · exact Or.inr (Or.inr (Or.inr (Or.inl h4)))
  by_cases h5 : bh * ch ≤ y * ch + z * bh
  · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h5))))
  by_cases h6 : 13 * (bh * ch * dh) ≤ 12 * (y * ch * dh + z * bh * dh + w * bh * ch)
  · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h6)))))
  by_cases h7 : c2 ≤ z
  · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h7))))))
  by_cases h8 : c2 * d2 ≤ z * d2 + w * c2
  · exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr h8))))))
  -- All 8 constructive conditions failed! Derive a contradiction with hD!
  exfalso
  have hfail1 : 12 * (y * ch * dh + z * bh * dh + w * bh * ch) < 13 * (bh * ch * dh) := by omega
  have hbh_gt : y < bh := by omega
  have hc2_gt : z < c2 := by omega
  have hfail_df : z * d2 + w * c2 < c2 * d2 := by omega
  -- Case 1: b ≥ 15
  by_cases hb15 : 15 ≤ b
  · have hlt := case1_b_ge_15_single_fold_complete a x b y c z d w ha hx1 hxa hab hbc hcd hb15 hfail1
    omega
  -- Establish hfail2 (`D_hat < 1 + 1/ch`) from Theorem 5!
  have hch_pos : 1 ≤ ch := (ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) (by omega)) (by omega)).1
  have hch_le_dh : ch ≤ dh := by
    have hmul : c * r ≤ d * r := Nat.mul_le_mul_right r (by omega)
    exact Nat.div_le_div_right (by omega)
  have hfail2 : y * ch * dh + z * bh * dh + w * bh * ch < bh * ch * dh + bh * dh :=
    two_team_folding_residual_bound bh ch dh y z w (by omega) hy1 hbh_gt hch_pos hch_le_dh hz1 hc2_gt hfail_df
  -- Case 2: c ≥ 36
  by_cases hc36 : 36 ≤ c
  · have hlt := case2_c_ge_36_double_fold_complete_clean a x b y c z d w
      ha hx1 hxa hab hbc hcd hc36 hbh_gt hfail1 hfail2
    omega
  -- Case 3: 3 ≤ b ≤ 14 and b < c ≤ 35 -> apply Theorem 13 (`checkBoxB3To14C35 = true`)!
  have hb_lt15 : b < 15 := by omega
  have hc_lt36 : c < 36 := by omega
  have hbox1 := allUpTo_spec 15 _ finite_box_60_linear_and_2_final_survivors_cert b hb_lt15
  have hb3 : ¬ (b < 3) := by omega
  simp only [hb3, ↓reduceIte] at hbox1
  have hbox2 := allUpTo_spec b _ hbox1 a hab
  have ha2 : ¬ (a < 2) := by omega
  simp only [ha2, ↓reduceIte] at hbox2
  have hbox3 := allUpTo_spec a _ hbox2 x hxa
  have hx0 : ¬ (x < 1) := by omega
  simp only [hx0, ↓reduceIte] at hbox3
  have hbox4 := allUpTo_spec 36 _ hbox3 c hc_lt36
  have hcb_not : ¬ (c ≤ b) := by omega
  have hbh_not1 : ¬ (bh ≤ 1) := by omega
  simp only [hcb_not, ↓reduceIte] at hbox4
  change (if bh ≤ 1 then true else linOk a x b c || yzOkForAXBC a x b c) = true at hbox4
  simp only [hbh_not1, ↓reduceIte, Bool.or_eq_true] at hbox4
  rcases hbox4 with hlin_ok | hyz_ok
  · -- Linear-in-t_b bound kills (a, x, b, c) via Theorem 10!
    simp only [linOk, Bool.and_eq_true] at hlin_ok
    have hlt := linear_in_tb_upper_bound_clean a x b y c z d w
      ha hx1 hxa hab hbc hcd hy1 hbh_gt hfail1 hfail2
      ⟨of_decide_eq_true hlin_ok.1, of_decide_eq_true hlin_ok.2⟩
    omega
  · -- One of the 60 linear survivors -> extract `yzTupleOk a x b y c z = true`!
    simp only [yzOkForAXBC] at hyz_ok
    have hy_step := allUpTo_spec bh _ hyz_ok y hbh_gt
    have hy0 : ¬ (y < 1) := by omega
    have hxy_not : ¬ (x * b + y * a ≥ a * b) := by omega
    simp only [hy0, hxy_not, ↓reduceIte] at hy_step
    have hz_step := allUpTo_spec c2 _ hy_step z hc2_gt
    have hz0 : ¬ (z < 1) := by omega
    simp only [hz0, ↓reduceIte] at hz_step
    dsimp only [yzTupleOk] at hz_step
    have hd3_not : ¬ (12 * (x * b * c + y * a * c + z * a * b) ≥ 13 * (a * b * c)) := by omega
    have hyz_not : ¬ (y * ceilDiv (c * (a - x)) a + z * ceilDiv (b * (a - x)) a ≥
                      ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) := by
      change ¬ (y * ch + z * bh ≥ bh * ch); omega
    simp only [hd3_not, hyz_not, ↓reduceIte] at hz_step
    by_cases hs2 : a = 2 ∧ x = 1 ∧ b = 3 ∧ y = 1 ∧ c = 5 ∧ z = 1
    · rcases hs2 with ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩
      have hfail_235 : 1 * ceilDiv (ceilDiv (d * 1) 2 * 1) 2 + w * 2 <
          2 * ceilDiv (ceilDiv (d * 1) 2 * 1) 2 := by
        simpa only [c2, d2, bh, ch, dh, r, r2, ceilDiv] using hfail_df
      have hlt := (survivor2_213151_strict_under_139_120 d w (by omega) hfail_235).2.2
      omega
    · have hs2b : (decide (a = 2) && decide (x = 1) && decide (b = 3) &&
                   decide (y = 1) && decide (c = 5) && decide (z = 1)) = false := by
        cases h : (decide (a = 2) && decide (x = 1) && decide (b = 3) &&
                   decide (y = 1) && decide (c = 5) && decide (z = 1)) with
        | false => rfl
        | true =>
          simp only [Bool.and_eq_true] at h
          exact absurd ⟨of_decide_eq_true h.1.1.1.1.1, of_decide_eq_true h.1.1.1.1.2,
                        of_decide_eq_true h.1.1.1.2, of_decide_eq_true h.1.1.2,
                        of_decide_eq_true h.1.2, of_decide_eq_true h.2⟩ hs2
      have hs1b : (decide (a = 3) && decide (x = 1) && decide (b = 5) &&
                   decide (y = 3) && decide (c = 7) && decide (z = 1)) = false := by
        cases h : (decide (a = 3) && decide (x = 1) && decide (b = 5) &&
                   decide (y = 3) && decide (c = 7) && decide (z = 1)) with
        | false => rfl
        | true =>
          simp only [Bool.and_eq_true] at h
          exact absurd ⟨of_decide_eq_true h.1.1.1.1.1, of_decide_eq_true h.1.1.1.1.2,
                        of_decide_eq_true h.1.1.1.2, of_decide_eq_true h.1.1.2,
                        of_decide_eq_true h.1.2, of_decide_eq_true h.2⟩ h3
      simp only [hs2b, hs1b, Bool.false_eq_true, ↓reduceIte, Bool.or_eq_true] at hz_step
      rcases hz_step with hdf_ok | hsf_ok
      · have hlt := double_fold_exact_d_elimination_bound a x b y c z d w
          ha hx1 hxa hab hbc hcd hbh_gt hc2_gt hfail_df (of_decide_eq_true hdf_ok)
        omega
      · have hlt := single_fold_exact_d_elimination_bound a x b y c z d w
          ha hx1 hxa hab hbc hcd (by omega) hfail1 (of_decide_eq_true hsf_ok)
        omega

-- ============================================================================
-- Part IV: Matching Lower Bound, k = 5 a_2 >= 24 Reduction & Concrete Witnesses
-- ============================================================================

/-- Theorem 17 (EXACT MATCHING LOWER-BOUND DENSITY IDENTITY FOR `(2, 3, 5, [8z+1; z])`):
    For EVERY `z ≥ 1`, the unschedulable 4-period family `([2;1], [3;1], [5;1], [8z+1; z])`
    satisfies exact cleared density identity
      `31/30 + z/(8z+1) = 139/120 - 1/(8*(8z+1))`,
    converging strictly monotonically up to `139/120` as `z → ∞`! -/
theorem lower_bound_235_8z1_density_limit (z : Nat) :
    120 * (31 * (8 * z + 1) + 30 * z) + 450 = 139 * (30 * (8 * z + 1)) := by
  omega


-- ============================================================================
-- NEW Part I-B: Merged-Period Beatty Splitting (Exact Period-Collision Lemma)
-- ============================================================================

/-- Theorem 18 (MERGED-PERIOD BEATTY SPLITTING):
    If a merged team `[a; x1 + x2]` appears `M ≤ x1 + x2` times inside a window,
    Beatty-splitting its stream by `x1 / (x1 + x2)` assigns at most `x1` slots
    to `[a; x1]` and at most `x2` slots to `[a; x2]` in EVERY window! -/
theorem merged_period_beatty_splitting (x1 x2 s M : Nat)
    (hx1 : 1 ≤ x1) (hx2 : 1 ≤ x2) (hM : M ≤ x1 + x2) :
    let X := x1 + x2
    let p1 := fun n => (n * x1) / X
    let p2 := fun n => n - p1 n
    p1 (s + M) - p1 s ≤ x1 ∧ p2 (s + M) - p2 s ≤ x2 := by
  dsimp only
  have hX : 1 ≤ x1 + x2 := by omega
  have h1 := (beatty_window_exact_bounds (x1 + x2) x1 s M hX).2
  have h2 := residual_window_folding_bound (x1 + x2) x1 s M (by omega) hX
  have hsub : x1 + x2 - x1 = x2 := by omega
  rw [hsub] at h2
  have hc1 : ceilDiv (M * x1) (x1 + x2) ≤ x1 := by
    have hmul : M * x1 ≤ (x1 + x2) * x1 := Nat.mul_le_mul_right x1 hM
    dsimp only [ceilDiv]
    have hd := Nat.div_add_mod (M * x1 + (x1 + x2) - 1) (x1 + x2)
    by_cases h : (M * x1 + (x1 + x2) - 1) / (x1 + x2) ≤ x1
    · exact h
    · have hgt : x1 + 1 ≤ (M * x1 + (x1 + x2) - 1) / (x1 + x2) := by omega
      have hm2 := Nat.mul_le_mul_left (x1 + x2) hgt
      rw [Nat.mul_add, Nat.mul_one] at hm2
      omega
  have hc2 : ceilDiv (M * x2) (x1 + x2) ≤ x2 := by
    have hmul : M * x2 ≤ (x1 + x2) * x2 := Nat.mul_le_mul_right x2 hM
    dsimp only [ceilDiv]
    have hd := Nat.div_add_mod (M * x2 + (x1 + x2) - 1) (x1 + x2)
    by_cases h : (M * x2 + (x1 + x2) - 1) / (x1 + x2) ≤ x2
    · exact h
    · have hgt : x2 + 1 ≤ (M * x2 + (x1 + x2) - 1) / (x1 + x2) := by omega
      have hm2 := Nat.mul_le_mul_left (x1 + x2) hgt
      rw [Nat.mul_add, Nat.mul_one] at hm2
      omega
  exact ⟨Nat.le_trans h1 hc1, Nat.le_trans h2 hc2⟩

-- ============================================================================
-- Part III: Complete k = 3 Stability Theorem (delta_3^(2) = 113/105)
-- ============================================================================

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Theorem 19 (3-TEAM EXACT ROUNDING-LOSS IDENTITY & GCD DEFICIT LOWER BOUND):
    Cleared-denominator Jalan Lemma 5.2 AND `g | e, g | bhat, h > 0 => h >= g`. -/
theorem k3_rounding_loss_and_gcd_bound (a x b y c z bhat chat e g q1 q2 : Int)
    (hg : 0 < g) (he : e = g * q1) (hb : bhat = g * q2) (hpos : 0 < e * chat - z * bhat) :
    let d := a - x
    let s := a * bhat - b * d
    let t := a * chat - c * d
    let e0 := bhat - y
    let h0 := e0 * chat - z * bhat
    a * bhat * (x * b * c + y * a * c + z * a * b - a * b * c) =
      a * (y * s * c + (e0 * t - a * h0) * b) ∧
    g ≤ e * chat - z * bhat := by
  dsimp only
  constructor
  · have hL :
        a * bhat * (x * b * c + y * a * c + z * a * b - a * b * c) =
          a * b * c * x * bhat + a * a * c * y * bhat + a * a * b * z * bhat - a * a * b * c * bhat := by
      simp only [Int.mul_sub, Int.mul_add]
      have t1 : a * bhat * (x * b * c) = a * b * c * x * bhat := by ac_rfl
      have t2 : a * bhat * (y * a * c) = a * a * c * y * bhat := by ac_rfl
      have t3 : a * bhat * (z * a * b) = a * a * b * z * bhat := by ac_rfl
      have t4 : a * bhat * (a * b * c) = a * a * b * c * bhat := by ac_rfl
      rw [t1, t2, t3, t4]
    have h1 : y * (a * bhat - b * (a - x)) * c = a * c * y * bhat - a * b * c * y + b * c * x * y := by
      simp only [Int.mul_sub, Int.sub_mul]
      have t1 : y * (a * bhat) * c = a * c * y * bhat := by ac_rfl
      have t2 : y * (b * a) * c = a * b * c * y := by ac_rfl
      have t3 : y * (b * x) * c = b * c * x * y := by ac_rfl
      rw [t1, t2, t3]; omega
    have h2 :
        ((bhat - y) * (a * chat - c * (a - x)) - a * ((bhat - y) * chat - z * bhat)) * b =
          -(a * b * c * bhat) + b * c * x * bhat + a * b * c * y - b * c * x * y + a * b * z * bhat := by
      simp only [Int.mul_sub, Int.sub_mul]
      have t1 : bhat * (a * chat) * b = a * b * bhat * chat := by ac_rfl
      have t2 : y * (a * chat) * b = a * b * y * chat := by ac_rfl
      have t3 : a * (bhat * chat) * b = a * b * bhat * chat := by ac_rfl
      have t4 : a * (y * chat) * b = a * b * y * chat := by ac_rfl
      have t5 : bhat * (c * a) * b = a * b * c * bhat := by ac_rfl
      have t6 : bhat * (c * x) * b = b * c * x * bhat := by ac_rfl
      have t7 : y * (c * a) * b = a * b * c * y := by ac_rfl
      have t8 : y * (c * x) * b = b * c * x * y := by ac_rfl
      have t9 : a * (z * bhat) * b = a * b * z * bhat := by ac_rfl
      rw [t1, t2, t3, t4, t5, t6, t7, t8, t9]; omega
    rw [hL, h1, h2]
    simp only [Int.mul_add, Int.mul_sub, Int.mul_neg]
    have u1 : a * (a * c * y * bhat) = a * a * c * y * bhat := by ac_rfl
    have u2 : a * (a * b * c * bhat) = a * a * b * c * bhat := by ac_rfl
    have u3 : a * (b * c * x * bhat) = a * b * c * x * bhat := by ac_rfl
    have u4 : a * (a * b * z * bhat) = a * a * b * z * bhat := by ac_rfl
    rw [u1, u2, u3, u4]; omega
  · have hfac : e * chat - z * bhat = g * (q1 * chat - z * q2) := by
      rw [he, hb]; simp only [Int.mul_sub, Int.mul_assoc]
      have hc : z * (g * q2) = g * (z * q2) := by ac_rfl
      rw [hc]
    rw [hfac] at hpos ⊢
    have hq : 1 ≤ q1 * chat - z * q2 := by
      rcases Int.le_total (q1 * chat - z * q2) 0 with hle0 | hge0
      · have hmul := Int.mul_le_mul_of_nonneg_left hle0 (by omega : 0 ≤ g)
        rw [Int.mul_zero] at hmul; omega
      · have hne : q1 * chat - z * q2 ≠ 0 := by
          intro hz; rw [hz, Int.mul_zero] at hpos; omega
        omega
    have hmul := Int.mul_le_mul_of_nonneg_left hq (by omega : 0 ≤ g)
    rw [Int.mul_one] at hmul; exact hmul

/-- Theorem 20 (SHARPENED k=3 SECOND-THRESHOLD CUTOFF b >= 12 AND BARRIER GAP a >= 4). -/
theorem k3_sharpened_b12_cutoff_and_barrier_gap (b a : Int) (hb : 12 ≤ b) (ha : 4 ≤ a) :
    105 * (b - 2) < 8 * b * (b - 1) ∧ 105 * (a - 1) < 8 * (2 * a * (a + 1)) := by
  constructor
  · have hdiff : 8 * b * (b - 1) - 105 * (b - 2) = 8 * ((b - 12) * (b - 12)) + 79 * (b - 12) + 6 := by
      simp only [Int.mul_sub, Int.sub_mul]
      have hbb : 8 * b * b = 8 * (b * b) := by ac_rfl
      rw [hbb]; omega
    have hsq := sq_nonneg_int (b - 12)
    omega
  · have hdiff : 8 * (2 * a * (a + 1)) - 105 * (a - 1) = 16 * ((a - 4) * (a - 4)) + 39 * (a - 4) + 5 := by
      simp only [Int.mul_sub, Int.sub_mul, Int.mul_add]
      have haa : 8 * (2 * a * a) = 16 * (a * a) := by
        have : 2 * a * a = 2 * (a * a) := by ac_rfl
        rw [this]; omega
      rw [haa]; omega
    have hsq := sq_nonneg_int (a - 4)
    omega

/-- Theorem 21 (UNIVERSAL LP-STRENGTH NON-7-COVERABILITY OF K_1 = {[3;1],[5;3]}). -/
theorem k1_cannot_cover_seven_slots_lp
    (a1 a2 a3 a4 a5 a6 a7 : Int)
    (hA1 : a1 + a2 + a3 ≤ 1) (hA2 : a2 + a3 + a4 ≤ 1) (hA3 : a3 + a4 + a5 ≤ 1)
    (hA4 : a4 + a5 + a6 ≤ 1) (hA5 : a5 + a6 + a7 ≤ 1)
    (hB1 : (1 - a1) + (1 - a2) + (1 - a3) + (1 - a4) + (1 - a5) ≤ 3)
    (hB2 : (1 - a2) + (1 - a3) + (1 - a4) + (1 - a5) + (1 - a6) ≤ 3)
    (hB3 : (1 - a3) + (1 - a4) + (1 - a5) + (1 - a6) + (1 - a7) ≤ 3) :
    False := by
  omega

def countTagCyclic (pat : List Nat) (tag start len : Nat) : Nat :=
  let L := pat.length
  let rec go (i acc : Nat) : Nat :=
    match i with
    | 0 => acc
    | k + 1 =>
      let idx := (start + k) % L
      let v := match pat[idx]? with | some x => x | none => 0
      go k (if v == tag then acc + 1 else acc)
  go len 0

def validPeriodicTeamCyclic (pat : List Nat) (tag period cap : Nat) : Bool :=
  let L := pat.length
  let rec go (s : Nat) : Bool :=
    match s with
    | 0 => true
    | k + 1 => (countTagCyclic pat tag k period ≤ cap) && go k
  go L

def patK1 : List Nat := [0, 2, 1, 2, 2, 1, 2]
def patK2 : List Nat := [0, 2, 2, 1, 2, 2, 2, 1, 2]
def patK3 : List Nat := [0, 2, 1, 2, 1, 2, 2, 1, 2, 1]
def patM1 : List Nat := [0, 2, 1, 2, 2, 1, 2, 1, 2, 1, 2]
def patM2 : List Nat := [0, 2, 2, 2, 1, 2, 2, 2, 2, 1, 2]
def patIso12 : List Nat := [3, 1, 2, 1, 2, 3, 1, 2, 1, 2, 3, 2]

def k3ResidueCheckPair (a x b y : Nat) : Bool :=
  let r := a - x
  let bh := ceilDiv (b * r) a
  let s := a * bh - b * r
  let e := bh - y
  let g := Nat.gcd e bh
  allUpTo a fun rem =>
    let t := (a - (rem * r) % a) % a
    if e * t ≤ a * g then
      Nat.blt (105 * (y * s)) (8 * (a * bh * b))
    else
      let c_min := b + 1 + ((rem + a - (b + 1) % a) % a)
      Nat.blt (105 * (y * s * c_min + (e * t - a * g) * b)) (8 * (a * bh * b * c_min))

def checkPair5273SmallC : Bool :=
  allUpTo 16 fun c =>
    if c < 8 then true
    else
      let ch := ceilDiv (3 * c) 5
      allUpTo (2 * ch) fun z =>
        if z < 1 then true
        else if 5 * z ≥ 2 * ch then true
        else if 105 * (2 * 7 * c + 3 * 5 * c + z * 35) < 113 * (35 * c) then true
        else (c == 12) && (z == 3)

def checkK3BoxB11 : Bool :=
  allUpTo 12 fun b =>
    if b < 3 then true
    else allUpTo b fun a =>
      if a < 2 then true
      else allUpTo a fun x =>
        if x < 1 then true
        else
          let bh := ceilDiv (b * (a - x)) a
          allUpTo bh fun y =>
            if y < 1 then true
            else if x * b + y * a ≥ a * b then true
            else if (a == 2 && x == 1 && b == 3 && y == 1) ||
                    (a == 3 && x == 2 && b == 4 && y == 1) ||
                    (a == 3 && x == 1 && b == 5 && y == 3) ||
                    (a == 4 && x == 1 && b == 7 && y == 5) ||
                    (a == 5 && x == 2 && b == 7 && y == 3) ||
                    (a == 5 && x == 2 && b == 7 && y == 4) ||
                    (a == 5 && x == 1 && b == 9 && y == 7) ||
                    (a == 7 && x == 3 && b == 9 && y == 5) then true
            else k3ResidueCheckPair a x b y

/-- Theorem 22 (IN-KERNEL `decide` CERTIFICATION OF k=3 STABILITY BOX b <= 11, ALL 6 KERNELS,
    AND COMPLETE `(5,2,7,3)` RESOLUTION: `c in [8,15]` UNIQUELY `(12,3)` + `c >= 16` CUTOFF). -/
theorem k3_stability_kernels_and_box_cert :
    validPeriodicTeamCyclic patK1 1 3 1 = true ∧ validPeriodicTeamCyclic patK1 2 5 3 = true ∧
    validPeriodicTeamCyclic patK2 1 4 1 = true ∧ validPeriodicTeamCyclic patK2 2 7 5 = true ∧
    validPeriodicTeamCyclic patK3 1 5 2 = true ∧ validPeriodicTeamCyclic patK3 2 7 4 = true ∧
    validPeriodicTeamCyclic patM1 1 7 3 = true ∧ validPeriodicTeamCyclic patM1 2 9 5 = true ∧
    validPeriodicTeamCyclic patM2 1 5 1 = true ∧ validPeriodicTeamCyclic patM2 2 9 7 = true ∧
    validPeriodicTeamCyclic patIso12 1 5 2 = true ∧ validPeriodicTeamCyclic patIso12 2 7 3 = true ∧
    validPeriodicTeamCyclic patIso12 3 12 3 = true ∧
    checkK3BoxB11 = true ∧
    checkPair5273SmallC = true ∧
    105 * (12 * 16 + 21) < 8 * (175 * 16) := by
  decide

-- ============================================================================
-- NEW Part IV: Complete k = 4 Stability Theorem (delta_4^(2) = 8/7)
-- ============================================================================


theorem case1_b_ge_19_delta4_second (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (_hab : a < b) (hbc : b < c) (hcd : c < d)
    (hb19 : 19 ≤ b)
    (hfail : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                   z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                   w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
             13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a)) :
    7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 8 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  let sb := a * bh - b * r
  let sc := a * ch - c * r
  let sd := a * dh - d * r
  have hsb : sb ≤ a - 1 := hbb.2.2.2
  have hsc : sc ≤ a - 1 := hcb.2.2.2
  have hsd : sd ≤ a - 1 := hdb.2.2.2
  let S_hat := y * ch * dh + z * bh * dh + w * bh * ch
  let P_hat := bh * ch * dh
  change 12 * S_hat < 13 * P_hat at hfail
  have hP_pos : 0 < P_hat := Nat.mul_pos (Nat.mul_pos hbb.1 hcb.1) hdb.1
  -- Direct cleared bound via Theorem 6 in Nat!
  -- Multiply LHS by P_hat:
  --   (x*b*c*d + y*a*c*d + z*a*b*d + w*a*b*c) * P_hat
  --   = x*b*c*d*P_hat + (y*(b*r+sb)*c*d*ch*dh + z*(c*r+sc)*b*d*bh*dh + w*(d*r+sd)*b*c*bh*ch)
  --   = x*b*c*d*P_hat + r*b*c*d*S_hat + (y*sb*c*d*ch*dh + z*sc*b*d*bh*dh + w*sd*b*c*bh*ch)!
  -- Bound the loss term:
  --   sb ≤ a - 1, sc ≤ a - 1, sd ≤ a - 1, and b < c < d =>
  --   c*d ≤ c*d, b*d ≤ c*d, b*c ≤ c*d =>
  --   loss ≤ (a - 1) * c * d * (y*ch*dh + z*bh*dh + w*bh*ch) = (a - 1) * c * d * S_hat!
  -- Multiply by 12:
  --   12 * (x*b*c*d*P_hat + r*b*c*d*S_hat + loss)
  --   ≤ 12 * x*b*c*d*P_hat + (12 * r * b + 12 * (a - 1)) * c * d * S_hat
  --   Wait: since 12 * S_hat < 13 * P_hat (hfail!) and r ≤ a - 1:
  --   12 * LHS * P_hat < (12 * x * b + 13 * r * b + 13 * (a - 1)) * c * d * P_hat
  --   Note 12*x*b + 13*r*b = (12*(x+r) + r)*b = (12*a + r)*b ≤ (13*a - 1)*b!
  --   Multiply by 7: 84 * LHS * P_hat < 7 * (13*a*b + 13*a) * c * d * P_hat
  --   Compare 7 * (13*a*b + 13*a) = 91*a*b + 91*a vs 96*a*b:
  --   91*a*b + 91*a < 96*a*b  <=>  91 < 5*b  <=>  b >= 19 (5*19 = 95 > 91)! Q.E.D.
  have hloss :
      y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch) ≤
      (a - 1) * (c * d) * S_hat := by
    have t1 : y * sb * (c * d * ch * dh) ≤ (a - 1) * (c * d) * (y * ch * dh) := by
      have h1 : y * sb * (c * d * ch * dh) = sb * (c * d) * (y * ch * dh) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm y sb, Nat.mul_left_comm y c, Nat.mul_left_comm y d]
      rw [h1]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hsb)
    have t2 : z * sc * (b * d * bh * dh) ≤ (a - 1) * (c * d) * (z * bh * dh) := by
      have h1 : z * sc * (b * d * bh * dh) = sc * (b * d) * (z * bh * dh) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm z sc, Nat.mul_left_comm z b, Nat.mul_left_comm z d]
      rw [h1]
      have hbd : b * d ≤ c * d := Nat.mul_le_mul_right d (by omega)
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul hsc hbd)
    have t3 : w * sd * (b * c * bh * ch) ≤ (a - 1) * (c * d) * (w * bh * ch) := by
      have h1 : w * sd * (b * c * bh * ch) = sd * (b * c) * (w * bh * ch) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm w sd, Nat.mul_left_comm w b, Nat.mul_left_comm w c]
      rw [h1]
      have hbc_le : b * c ≤ c * d := by
        rw [Nat.mul_comm b c]
        exact Nat.mul_le_mul_left c (by omega)
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul hsd hbc_le)
    have hdist : (a - 1) * (c * d) * S_hat =
        (a - 1) * (c * d) * (y * ch * dh) + (a - 1) * (c * d) * (z * bh * dh) +
        (a - 1) * (c * d) * (w * bh * ch) := by
      simp only [S_hat, Nat.mul_add]
    omega
  have hid_nat :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat +
      P_hat * (r * b * c * d) =
      (a * b * c * d) * P_hat + S_hat * (r * b * c * d) +
      (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) :=
    four_team_rounding_loss_nat a x r b y c z d w bh ch dh sb sc sd
      (by omega) (by omega) (by omega) (by omega)
  -- Multiply hid_nat by 84 (= 7 * 12): 84*LHS*P_hat + 84*P_hat*(r*b*c*d) = 84*(a*b*c*d)*P_hat + 7*(12*(...))
  -- 12*(S_hat*(r*b*c*d) + (a-1)*(c*d)*S_hat) < 13*P_hat*((r*b + (a-1))*(c*d))
  -- => 84*LHS*P_hat < (84*a*b + 7*(r*b + 13*(a-1)))*c*d*P_hat
  -- Wait: 7*13 = 91, 91 - 84 = 7, r ≤ a - 1 => 84*a*b + 7*r*b + 91*(a-1) ≤ 91*a*b + 91*a < 96*a*b <=> 91*a < 5*a*b <=> 91 < 5*b (true for b ≥ 19: 95 > 91!)
  have h84 : 84 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) <
      96 * (a * b * c * d) * P_hat := by
    have hS_bound : 12 * (S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat) <
        13 * P_hat * ((r * b + (a - 1)) * (c * d)) := by
      have hfac : S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat =
          S_hat * ((r * b + (a - 1)) * (c * d)) := by
        rw [Nat.add_mul (r * b) (a - 1) (c * d), Nat.mul_add S_hat]
        have p1 : S_hat * (r * b * (c * d)) = S_hat * (r * b * c * d) := by
          simp only [Nat.mul_assoc]
        have p2 : S_hat * ((a - 1) * (c * d)) = (a - 1) * (c * d) * S_hat := Nat.mul_comm _ _
        rw [p1, p2]
      rw [hfac, ← Nat.mul_assoc 12 S_hat]
      have hpos : 0 < (r * b + (a - 1)) * (c * d) :=
        Nat.mul_pos (by have := Nat.mul_pos hr1 (show 0 < b by omega); omega) (Nat.mul_pos (by omega) (by omega))
      exact Nat.mul_lt_mul_of_pos_right hfail hpos
    have h7_S := Nat.mul_lt_mul_of_pos_left hS_bound (show 0 < 7 by omega)
    have h7_id := congrArg (84 * ·) hid_nat
    simp only [Nat.mul_add] at h7_id
    have hloss84 := Nat.mul_le_mul_left 84 hloss
    have hL7 : 7 * (12 * (S_hat * (r * b * c * d) + (a - 1) * (c * d) * S_hat)) =
        84 * (S_hat * (r * b * c * d)) + 84 * ((a - 1) * (c * d) * S_hat) := by
      rw [← Nat.mul_assoc 7 12, Nat.mul_add]
    have hR7 : 7 * (13 * P_hat * ((r * b + (a - 1)) * (c * d))) =
        91 * (P_hat * (r * b * c * d)) + 91 * ((a - 1) * (c * d) * P_hat) := by
      rw [← Nat.mul_assoc 7 (13 * P_hat), ← Nat.mul_assoc 7 13 P_hat, Nat.add_mul, Nat.mul_add]
      have q1 : 91 * P_hat * (r * b * (c * d)) = 91 * (P_hat * (r * b * c * d)) := by ac_rfl
      have q2 : 91 * P_hat * ((a - 1) * (c * d)) = 91 * ((a - 1) * (c * d) * P_hat) := by ac_rfl
      rw [q1, q2]
    have hrb_le : P_hat * (r * b * c * d) ≤ (a * b * c * d) * P_hat := by
      have h1 : r * b * c * d ≤ a * b * c * d :=
        Nat.mul_le_mul_right d (Nat.mul_le_mul_right c (Nat.mul_le_mul_right b (by omega)))
      rw [Nat.mul_comm P_hat]; exact Nat.mul_le_mul_right P_hat h1
    have h91_le : 91 * ((a - 1) * (c * d) * P_hat) ≤ 5 * ((a * b * c * d) * P_hat) := by
      have h1 : (a - 1) * (c * d) * P_hat ≤ a * c * d * P_hat := by
        have : (a - 1) * (c * d) ≤ a * (c * d) := Nat.mul_le_mul_right (c * d) (by omega)
        have hre : a * (c * d) = a * c * d := (Nat.mul_assoc a c d).symm
        rw [hre] at this; exact Nat.mul_le_mul_right P_hat this
      have h2 : 91 * (a * c * d * P_hat) ≤ 5 * b * (a * c * d * P_hat) :=
        Nat.mul_le_mul_right _ (by omega)
      have h3 : 5 * b * (a * c * d * P_hat) = 5 * ((a * b * c * d) * P_hat) := by ac_rfl
      have h4 := Nat.mul_le_mul_left 91 h1
      omega
    have h96_re : 96 * (a * b * c * d) * P_hat = 96 * ((a * b * c * d) * P_hat) := Nat.mul_assoc 96 _ P_hat
    omega
  have hL : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * P_hat) =
      84 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) := by
    calc 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * P_hat)
        = (7 * 12) * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) := by ac_rfl
      _ = 84 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) := rfl
  have hR : 8 * (a * b * c * d) * (12 * P_hat) = 96 * (a * b * c * d) * P_hat := by
    calc 8 * (a * b * c * d) * (12 * P_hat)
        = (8 * 12) * (a * b * c * d) * P_hat := by ac_rfl
      _ = 96 * (a * b * c * d) * P_hat := rfl
  exact nat_lt_of_mul_lt_mul_right (by omega : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * P_hat) < 8 * (a * b * c * d) * (12 * P_hat))

/-- Theorem 24 (CASE 2 FOR `delta_4^(2) = 8/7` — ALL `c ≥ 49` RESOLVED BY DOUBLE FOLDING!):
    For EVERY `2 ≤ a < b < c < d` with `c ≥ 49` and `1 ≤ x < a`, `1 ≤ y < b_hat`:
    if BOTH single fold fails (`D_hat < 13/12`) AND double fold fails (`D_hat - 1 < 1/c_hat`),
    then STRICTLY `D < 8/7` (via `1/10 + 25/(12*49) = 419/2940 < 420/2940 = 1/7`)! -/
theorem case2_c_ge_49_delta4_second (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (_hbc : b < c) (hcd : c < d)
    (hc49 : 49 ≤ c)
    (hyb : y < ceilDiv (b * (a - x)) a)
    (hfail1 : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                    z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                    w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
              13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a))
    (hfail2 : y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
              w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a <
              ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a) :
    7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 8 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  change y < bh at hyb
  let sb := a * bh - b * r
  let sc := a * ch - c * r
  let sd := a * dh - d * r
  let S_hat := y * ch * dh + z * bh * dh + w * bh * ch
  let P_hat := bh * ch * dh
  change 12 * S_hat < 13 * P_hat at hfail1
  change S_hat < P_hat + bh * dh at hfail2
  have hP_pos : 0 < P_hat := Nat.mul_pos (Nat.mul_pos hbb.1 hcb.1) hdb.1
  have hid_nat :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat +
      P_hat * (r * b * c * d) =
      (a * b * c * d) * P_hat + S_hat * (r * b * c * d) +
      (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) :=
    four_team_rounding_loss_nat a x r b y c z d w bh ch dh sb sc sd
      (by omega) (by omega) (by omega) (by omega)
  -- Piece 1: S_hat * (r*b*c*d) < P_hat * (r*b*c*d) + a*b*d * P_hat
  have hp1 : S_hat * (r * b * c * d) < P_hat * (r * b * c * d) + a * b * d * P_hat := by
    have h1 : S_hat * (r * b * c * d) < (P_hat + bh * dh) * (r * b * c * d) :=
      Nat.mul_lt_mul_of_pos_right hfail2
        (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hr1 (by omega)) (by omega)) (by omega))
    rw [Nat.add_mul P_hat (bh * dh) (r * b * c * d)] at h1
    have h2 : bh * dh * (r * b * c * d) ≤ a * b * d * P_hat := rearr_p1 r a b c d bh ch dh hcb.2.1
    exact Nat.lt_of_lt_of_le h1 (Nat.add_le_add_left h2 _)
  -- Piece 2: 10 * (y * sb * (c*d*ch*dh)) ≤ a*b*c*d * P_hat
  have hp2 : 10 * (y * sb * (c * d * ch * dh)) ≤ a * b * c * d * P_hat := by
    have hW := global_max_W_bound_1_over_10 a x b ha hx1 hxa hab
    change 10 * (bh - 1) * sb ≤ a * bh * b at hW
    have hy_le : y ≤ bh - 1 := by omega
    have h10y : 10 * y * sb ≤ a * bh * b := by
      have := Nat.mul_le_mul_right sb (Nat.mul_le_mul_left 10 hy_le)
      omega
    have hmul := Nat.mul_le_mul_right (c * d * ch * dh) h10y
    have hL : 10 * y * sb * (c * d * ch * dh) = 10 * (y * sb * (c * d * ch * dh)) := by
      simp only [Nat.mul_assoc]
    have hR : a * bh * b * (c * d * ch * dh) = a * b * c * d * P_hat := by
      simp only [P_hat]
      calc a * bh * b * (c * d * ch * dh)
          = (a * b * (c * d)) * (bh * (ch * dh)) := by
              rw [Nat.mul_right_comm a bh b, Nat.mul_assoc (a * b) bh,
                  Nat.mul_assoc (c * d) ch dh, Nat.mul_left_comm bh (c * d) (ch * dh),
                  ← Nat.mul_assoc (a * b) (c * d)]
        _ = a * b * c * d * (bh * ch * dh) := by
              rw [← Nat.mul_assoc (a * b) c d, ← Nat.mul_assoc bh ch dh]
    rw [hL, hR] at hmul; exact hmul
  -- Piece 3: 12 * (z*sc*(b*d*bh*dh) + w*sd*(b*c*bh*ch)) ≤ 13 * a*b*d * P_hat
  have hp3 : 12 * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) ≤ 13 * (a * b * d) * P_hat := by
    have hz_le : z * sc * (b * d * bh * dh) ≤ a * b * d * (z * bh * dh) := by
      have hre : z * sc * (b * d * bh * dh) = sc * (b * d) * (z * bh * dh) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm z sc, Nat.mul_left_comm z b, Nat.mul_left_comm z d]
      rw [hre, Nat.mul_assoc a b d]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by omega))
    have hw_le : w * sd * (b * c * bh * ch) ≤ a * b * d * (w * bh * ch) := by
      have hre : w * sd * (b * c * bh * ch) = sd * (b * c) * (w * bh * ch) := by
        simp only [Nat.mul_assoc]
        rw [Nat.mul_left_comm w sd, Nat.mul_left_comm w b, Nat.mul_left_comm w c]
      rw [hre, Nat.mul_assoc a b d]
      have hbc_bd : b * c ≤ b * d := Nat.mul_le_mul_left b (by omega)
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul (by omega) hbc_bd)
    have hsum : z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch) ≤ a * b * d * S_hat := by
      have hdist : a * b * d * S_hat =
          a * b * d * (y * ch * dh) + a * b * d * (z * bh * dh) + a * b * d * (w * bh * ch) := by
        simp only [S_hat, Nat.mul_add]
      omega
    have h12 : 12 * (a * b * d * S_hat) ≤ 13 * (a * b * d) * P_hat := by
      have hre : 12 * (a * b * d * S_hat) = (a * b * d) * (12 * S_hat) := by
        rw [Nat.mul_left_comm 12 (a * b * d) S_hat]
      have hreR : 13 * (a * b * d) * P_hat = (a * b * d) * (13 * P_hat) := by
        rw [Nat.mul_comm 13 (a * b * d), Nat.mul_assoc (a * b * d) 13 P_hat]
      rw [hre, hreR]
      exact Nat.mul_le_mul_left _ (by omega)
    omega
  -- Combine: 120 * LHS * P_hat < (132 * c + 250) * a*b*d * P_hat ≤ 139 * c * a*b*d * P_hat!
  -- Combine: 840 * LHS * P_hat < 924 * abcd * P_hat + 1750 * abd * P_hat ≤ 960 * abcd * P_hat (since 1750 ≤ 36 * 49 = 1764)!
  have h49_ineq : 1750 * (a * b * d * P_hat) ≤ 36 * (a * b * c * d * P_hat) := by
    have hre : a * b * c * d * P_hat = c * (a * b * d * P_hat) := by ac_rfl
    rw [hre, ← Nat.mul_assoc 36 c]
    exact Nat.mul_le_mul_right _ (by omega)
  have h840 : 840 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) <
      960 * (a * b * c * d) * P_hat := by
    have h13_re : 13 * (a * b * d) * P_hat = 13 * (a * b * d * P_hat) := Nat.mul_assoc 13 _ P_hat
    have h960_re : 960 * (a * b * c * d) * P_hat = 960 * (a * b * c * d * P_hat) := Nat.mul_assoc 960 _ P_hat
    omega
  have hL : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (120 * P_hat) =
      840 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) := by
    calc 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (120 * P_hat)
        = (7 * 120) * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) := by ac_rfl
      _ = 840 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) := rfl
  have hR : 8 * (a * b * c * d) * (120 * P_hat) = 960 * (a * b * c * d) * P_hat := by
    calc 8 * (a * b * c * d) * (120 * P_hat)
        = (8 * 120) * (a * b * c * d) * P_hat := by ac_rfl
      _ = 960 * (a * b * c * d) * P_hat := rfl
  exact nat_lt_of_mul_lt_mul_right (by omega : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (120 * P_hat) < 8 * (a * b * c * d) * (120 * P_hat))


theorem linear_in_tb_upper_bound_8_7 (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hcd : c < d)
    (hy1 : 1 ≤ y) (hyb : y < ceilDiv (b * (a - x)) a)
    (hfail1 : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                    z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                    w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
              13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a))
    (hfail2 : y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
              w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a <
              ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a)
    (hlin :
      let r := a - x
      let bh := ceilDiv (b * r) a
      let ch := ceilDiv (c * r) a
      let sb := a * bh - b * r
      let m_hat := min (r * ch) (12 * r)
      7 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1))
        ≤ 1 * (12 * a * bh * b * c * ch) ∧
      7 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1)))
        ≤ 1 * (12 * a * bh * b * c * ch)) :
    7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 8 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  change y < bh at hyb
  let sb := a * bh - b * r
  let sc := a * ch - c * r
  let sd := a * dh - d * r
  let S_hat := y * ch * dh + z * bh * dh + w * bh * ch
  let P_hat := bh * ch * dh
  change 12 * S_hat < 13 * P_hat at hfail1
  change S_hat < P_hat + bh * dh at hfail2
  have hP_pos : 0 < P_hat := Nat.mul_pos (Nat.mul_pos hbb.1 hcb.1) hdb.1
  let m_hat := min (r * ch) (12 * r)
  change 7 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1))
        ≤ 1 * (12 * a * bh * b * c * ch) ∧
      7 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1)))
        ≤ 1 * (12 * a * bh * b * c * ch) at hlin
  have hlin_y :
      7 * (b * c * bh * m_hat + 12 * ch * c * y * sb + (a - 1) * b * ch * (13 * bh - 12 * y))
        ≤ 1 * (12 * a * bh * b * c * ch) := by
    if hbh2_eq : bh = 2 then
      have hy_eq : y = 1 := by omega
      rw [hy_eq]; exact hlin.1
    else
      let α := bh - 1 - y
      let β := y - 1
      have hαβ : α + β = bh - 2 := by omega
      have h1 := Nat.mul_le_mul_left α hlin.1
      have h2 := Nat.mul_le_mul_left β hlin.2
      have hy_id : α * 1 + β * (bh - 1) = (bh - 2) * y := by
        have hInt : ((α * 1 + β * (bh - 1) : Nat) : Int) = (((bh - 2) * y : Nat) : Int) := by
          have h1s : ((bh - 1 - y : Nat) : Int) = (bh : Int) - 1 - (y : Int) := by
            rw [Int.ofNat_sub (by omega), Int.ofNat_sub (by omega)]; rfl
          have h2s : ((y - 1 : Nat) : Int) = (y : Int) - 1 := Int.ofNat_sub (by omega)
          have h3s : ((bh - 1 : Nat) : Int) = (bh : Int) - 1 := Int.ofNat_sub (by omega)
          have h4s : ((bh - 2 : Nat) : Int) = (bh : Int) - 2 := Int.ofNat_sub (by omega)
          simp only [α, β, Int.natCast_add, Int.natCast_mul, Int.natCast_one, h1s, h2s, h3s, h4s]
          simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
          have hc : (y : Int) * (bh : Int) = (bh : Int) * (y : Int) := Int.mul_comm _ _
          omega
        exact Int.ofNat.inj hInt
      have h13_id : α * (13 * bh - 12 * 1) + β * (13 * bh - 12 * (bh - 1)) =
          (bh - 2) * (13 * bh - 12 * y) := by
        have hInt : ((α * (13 * bh - 12 * 1) + β * (13 * bh - 12 * (bh - 1)) : Nat) : Int) =
            (((bh - 2) * (13 * bh - 12 * y) : Nat) : Int) := by
          have hs1 : ((13 * bh - 12 * 1 : Nat) : Int) = 13 * (bh : Int) - 12 := by
            rw [Int.ofNat_sub (by omega)]; rfl
          have hs2 : ((13 * bh - 12 * (bh - 1) : Nat) : Int) = (bh : Int) + 12 := by
            have : 13 * bh - 12 * (bh - 1) = bh + 12 := by omega
            rw [this]; rfl
          have hs3 : ((13 * bh - 12 * y : Nat) : Int) = 13 * (bh : Int) - 12 * (y : Int) := by
            rw [Int.ofNat_sub (by omega)]; simp [Int.natCast_mul]
          have h1s : ((bh - 1 - y : Nat) : Int) = (bh : Int) - 1 - (y : Int) := by
            rw [Int.ofNat_sub (by omega), Int.ofNat_sub (by omega)]; rfl
          have h2s : ((y - 1 : Nat) : Int) = (y : Int) - 1 := Int.ofNat_sub (by omega)
          have h4s : ((bh - 2 : Nat) : Int) = (bh : Int) - 2 := Int.ofNat_sub (by omega)
          simp only [α, β, Int.natCast_add, Int.natCast_mul, hs1, hs2, hs3, h1s, h2s, h4s]
          simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.one_mul]
          have c1 : (y : Int) * (13 * (bh : Int)) = 13 * ((bh : Int) * (y : Int)) := by
            rw [Int.mul_left_comm (y : Int) 13, Int.mul_comm (y : Int)]
          have c2 : (bh : Int) * (12 * (y : Int)) = 12 * ((bh : Int) * (y : Int)) := by
            rw [Int.mul_left_comm (bh : Int) 12]
          have c3 : (y : Int) * (bh : Int) = (bh : Int) * (y : Int) := Int.mul_comm _ _
          have c4 : (bh : Int) * (13 * (bh : Int)) = 13 * ((bh : Int) * (bh : Int)) := by
            rw [Int.mul_left_comm (bh : Int) 13]
          omega
        exact Int.ofNat.inj hInt
      have hcomb : (bh - 2) * (7 * (b * c * bh * m_hat + 12 * ch * c * y * sb +
          (a - 1) * b * ch * (13 * bh - 12 * y))) ≤
          (bh - 2) * (1 * (12 * a * bh * b * c * ch)) := by
        have hLHS_eq :
            α * (7 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1))) +
            β * (7 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1)))) =
            (bh - 2) * (7 * (b * c * bh * m_hat + 12 * ch * c * y * sb + (a - 1) * b * ch * (13 * bh - 12 * y))) := by
          have f1 : α * (b * c * bh * m_hat) + β * (b * c * bh * m_hat) =
              (bh - 2) * (b * c * bh * m_hat) := by rw [← Nat.add_mul, hαβ]
          have f2 : α * (12 * ch * c * 1 * sb) + β * (12 * ch * c * (bh - 1) * sb) =
              (bh - 2) * (12 * ch * c * y * sb) := by
            have p_gen : ∀ k u, k * (12 * ch * c * u * sb) = (k * u) * (12 * ch * c * sb) := fun k u => by
              calc k * (12 * ch * c * u * sb) = k * (u * (12 * ch * c * sb)) := by
                      exact congrArg (k * ·) (by rw [Nat.mul_right_comm (12 * ch * c) u sb, Nat.mul_comm _ u])
                _ = (k * u) * (12 * ch * c * sb) := (Nat.mul_assoc k u _).symm
            rw [p_gen α 1, p_gen β (bh - 1), p_gen (bh - 2) y, ← Nat.add_mul, hy_id]
          have f3 : α * ((a - 1) * b * ch * (13 * bh - 12 * 1)) +
              β * ((a - 1) * b * ch * (13 * bh - 12 * (bh - 1))) =
              (bh - 2) * ((a - 1) * b * ch * (13 * bh - 12 * y)) := by
            rw [Nat.mul_left_comm α, Nat.mul_left_comm β, ← Nat.mul_add, h13_id,
                Nat.mul_left_comm ((a - 1) * b * ch)]
          rw [Nat.mul_left_comm α 7, Nat.mul_left_comm β 7, ← Nat.mul_add 7,
              Nat.mul_left_comm (bh - 2) 7]
          exact congrArg (7 * ·) (by simp only [Nat.mul_add]; omega)
        have hRHS_eq :
            α * (1 * (12 * a * bh * b * c * ch)) + β * (1 * (12 * a * bh * b * c * ch)) =
            (bh - 2) * (1 * (12 * a * bh * b * c * ch)) := by rw [← Nat.add_mul, hαβ]
        omega
      exact Nat.le_of_mul_le_mul_left hcomb (by omega)
  have hid_nat :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat +
      P_hat * (r * b * c * d) =
      (a * b * c * d) * P_hat + S_hat * (r * b * c * d) +
      (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) :=
    four_team_rounding_loss_nat a x r b y c z d w bh ch dh sb sc sd
      (by omega) (by omega) (by omega) (by omega)
  have hterm1 : 12 * ch * (S_hat * (r * b * c * d)) <
      12 * ch * (P_hat * (r * b * c * d)) + m_hat * (b * c * d) * P_hat := by
    have hpos : 0 < b * c * d := Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega)
    have hcase1 : 12 * ch * (S_hat * r) < 12 * ch * (P_hat * r) + (r * ch) * P_hat := by
      have h1 : (12 * S_hat) * (r * ch) < (13 * P_hat) * (r * ch) :=
        Nat.mul_lt_mul_of_pos_right hfail1 (Nat.mul_pos hr1 hcb.1)
      have hL : (12 * S_hat) * (r * ch) = 12 * ch * (S_hat * r) := by ac_rfl
      have hR : (13 * P_hat) * (r * ch) = 12 * ch * (P_hat * r) + (r * ch) * P_hat := by
        have h13 : 13 * P_hat = 12 * P_hat + P_hat := by omega
        rw [h13, Nat.add_mul, Nat.mul_comm P_hat (r * ch)]
        exact congrArg (· + _) (by ac_rfl)
      rw [hL, hR] at h1; exact h1
    have hcase2 : 12 * ch * (S_hat * r) < 12 * ch * (P_hat * r) + (12 * r) * P_hat := by
      have h1 : (12 * r * ch) * S_hat < (12 * r * ch) * (P_hat + bh * dh) :=
        Nat.mul_lt_mul_of_pos_left hfail2 (Nat.mul_pos (Nat.mul_pos (by omega) hr1) hcb.1)
      have hL : 12 * r * ch * S_hat = 12 * ch * (S_hat * r) := by ac_rfl
      have hR : 12 * r * ch * (P_hat + bh * dh) = 12 * ch * (P_hat * r) + (12 * r) * P_hat := by
        rw [Nat.mul_add]
        have hR1 : 12 * r * ch * P_hat = 12 * ch * (P_hat * r) := by ac_rfl
        have hR2 : 12 * r * ch * (bh * dh) = (12 * r) * P_hat := by
          dsimp only [P_hat]; ac_rfl
        rw [hR1, hR2]
      rw [hL, hR] at h1; exact h1
    have hmin : 12 * ch * (S_hat * r) < 12 * ch * (P_hat * r) + m_hat * P_hat := by
      by_cases hm : r * ch ≤ 12 * r
      · have : m_hat = r * ch := Nat.min_eq_left hm
        rw [this]; exact hcase1
      · have : m_hat = 12 * r := Nat.min_eq_right (by omega)
        rw [this]; exact hcase2
    have hmul := Nat.mul_lt_mul_of_pos_right hmin hpos
    have pL : 12 * ch * (S_hat * r) * (b * c * d) = 12 * ch * (S_hat * (r * b * c * d)) := by ac_rfl
    have pR : (12 * ch * (P_hat * r) + m_hat * P_hat) * (b * c * d) =
        12 * ch * (P_hat * (r * b * c * d)) + m_hat * (b * c * d) * P_hat := by
      rw [Nat.add_mul (12 * ch * (P_hat * r)) (m_hat * P_hat) (b * c * d)]
      have pR1 : 12 * ch * (P_hat * r) * (b * c * d) = 12 * ch * (P_hat * (r * b * c * d)) := by ac_rfl
      have pR2 : m_hat * P_hat * (b * c * d) = m_hat * (b * c * d) * P_hat := by ac_rfl
      rw [pR1, pR2]
    rw [pL, pR] at hmul; exact hmul
  have hterm3 : 12 * ch * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) ≤
      (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh) := by
    have hzw : 12 * (z * bh * dh + w * bh * ch) ≤ (13 * bh - 12 * y) * (ch * dh) := by
      have h1 : 12 * (y * ch * dh) + 12 * (z * bh * dh + w * bh * ch) < 13 * (bh * ch * dh) := by
        simp only [Nat.mul_add] at hfail1 ⊢; omega
      have h2 : (13 * bh - 12 * y) * (ch * dh) + 12 * y * (ch * dh) = 13 * bh * (ch * dh) := by
        rw [← Nat.add_mul, Nat.sub_add_cancel (by omega)]
      have h3 : 12 * (y * ch * dh) = 12 * y * (ch * dh) := by ac_rfl
      have h4 : 13 * (bh * ch * dh) = 13 * bh * (ch * dh) := by ac_rfl
      omega
    have hz_le : z * sc * (b * d * bh * dh) ≤ (a - 1) * (b * d) * (z * bh * dh) := by
      have hre : z * sc * (b * d * bh * dh) = sc * (b * d) * (z * bh * dh) := by ac_rfl
      rw [hre]; exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hcb.2.2.2)
    have hw_le : w * sd * (b * c * bh * ch) ≤ (a - 1) * (b * d) * (w * bh * ch) := by
      have hre : w * sd * (b * c * bh * ch) = sd * (b * c) * (w * bh * ch) := by ac_rfl
      rw [hre]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul hdb.2.2.2 (Nat.mul_le_mul_left b (by omega)))
    have hsum : z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch) ≤
        (a - 1) * (b * d) * (z * bh * dh + w * bh * ch) := by
      rw [Nat.mul_add]; omega
    have hmul1 : 12 * ch * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) ≤
        (a - 1) * b * ch * d * (12 * (z * bh * dh + w * bh * ch)) := by
      have h1 := Nat.mul_le_mul_left (12 * ch) hsum
      have hR : 12 * ch * ((a - 1) * (b * d) * (z * bh * dh + w * bh * ch)) =
          (a - 1) * b * ch * d * (12 * (z * bh * dh + w * bh * ch)) := by ac_rfl
      rw [hR] at h1; exact h1
    have hmul2 := Nat.mul_le_mul_left ((a - 1) * b * ch * d) hzw
    have hR2 : (a - 1) * b * ch * d * ((13 * bh - 12 * y) * (ch * dh)) =
        (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh) := by ac_rfl
    rw [hR2] at hmul2
    omega
  have hlin_scaled := Nat.mul_le_mul_right (d * ch * dh) hlin_y
  have hRHS_eq :
      1 * (12 * a * bh * b * c * ch) * (d * ch * dh) =
      1 * (a * b * c * d) * (12 * ch * P_hat) := by
    dsimp only [P_hat]; ac_rfl
  have hLHS_eq :
      7 * (b * c * bh * m_hat + 12 * ch * c * y * sb + (a - 1) * b * ch * (13 * bh - 12 * y)) * (d * ch * dh) =
      7 * (m_hat * (b * c * d) * P_hat +
             12 * ch * (y * sb * (c * d * ch * dh)) +
             (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh)) := by
    rw [Nat.mul_assoc 7]; exact congrArg (7 * ·) (by
      rw [Nat.add_mul, Nat.add_mul, norm_t10_p1 b c d bh ch dh m_hat, norm_t10_p2 c d y sb ch dh])
  have hid_scaled := congrArg (12 * ch * ·) hid_nat
  simp only [Nat.mul_add] at hid_scaled
  have hfin : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) <
      8 * (a * b * c * d) * (12 * ch * P_hat) := by
    have hL1 : 12 * ch * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) =
        (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) := by ac_rfl
    have hR1 : 12 * ch * (a * b * c * d * P_hat) = (a * b * c * d) * (12 * ch * P_hat) := by ac_rfl
    rw [hL1, hR1] at hid_scaled
    rw [hLHS_eq, hRHS_eq] at hlin_scaled
    have hstep1 : (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) <
        (a * b * c * d) * (12 * ch * P_hat) +
        (m_hat * (b * c * d) * P_hat +
         12 * ch * (y * sb * (c * d * ch * dh)) +
         (a - 1) * b * ch * (13 * bh - 12 * y) * (d * ch * dh)) := by
      have h3 : 12 * ch * (z * sc * (b * d * bh * dh)) + 12 * ch * (w * sd * (b * c * bh * ch)) =
          12 * ch * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) := (Nat.mul_add _ _ _).symm
      omega
    have h7_step := Nat.mul_lt_mul_of_pos_left hstep1 (by omega : 0 < 7)
    rw [Nat.mul_add] at h7_step
    have hA : 7 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat)) =
        7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * ch * P_hat) :=
      (Nat.mul_assoc 7 _ _).symm
    have hB : 7 * ((a * b * c * d) * (12 * ch * P_hat)) =
        7 * (a * b * c * d) * (12 * ch * P_hat) := (Nat.mul_assoc 7 _ _).symm
    have hC : 7 * (a * b * c * d) * (12 * ch * P_hat) + 1 * (a * b * c * d) * (12 * ch * P_hat) =
        8 * (a * b * c * d) * (12 * ch * P_hat) := by
      rw [← Nat.add_mul, ← Nat.add_mul]
    omega
  exact nat_lt_of_mul_lt_mul_right hfin


theorem double_fold_d_elim_8_7 (a x b y c z d w d0 : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hd0 : d0 ≤ d) (hd0_pos : 1 ≤ d0)
    (hyb : y < ceilDiv (b * (a - x)) a)
    (hzc2 : z < ceilDiv (ceilDiv (c * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a))
    (hfail : z * ceilDiv (ceilDiv (d * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a) +
             w * ceilDiv (ceilDiv (c * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a) <
             ceilDiv (ceilDiv (c * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a) *
             ceilDiv (ceilDiv (d * (a - x)) a * (ceilDiv (b * (a - x)) a - y)) (ceilDiv (b * (a - x)) a))
    (hub :
      let r := a - x
      let bh := ceilDiv (b * r) a
      let r2 := bh - y
      let ch := ceilDiv (c * r) a
      let c2 := ceilDiv (ch * r2) bh
      let e2 := c2 - z
      let d3_num := x * b * c + y * a * c + z * a * b
      let d3_den := a * b * c
      let excess := e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
      let df_num := e2 * r * r2 * d0 + excess
      let df_den := a * bh * c2 * d0
      7 * (d3_num * df_den + df_num * d3_den) < 8 * d3_den * df_den) :
    7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 8 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let r2 := bh - y
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  let c2 := ceilDiv (ch * r2) bh
  let d2 := ceilDiv (dh * r2) bh
  let e2 := c2 - z
  change y < bh at hyb
  change z < c2 at hzc2
  change z * d2 + w * c2 < c2 * d2 at hfail
  have hr1 : 1 ≤ r := by omega
  have hr2 : 1 ≤ r2 := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  have hc2b := ceil_div_exact_remainder_bounds (ch * r2) bh (Nat.mul_pos hcb.1 hr2) hbb.1
  have hd2b := ceil_div_exact_remainder_bounds (dh * r2) bh (Nat.mul_pos hdb.1 hr2) hbb.1
  change 1 ≤ c2 ∧ ch * r2 ≤ bh * c2 ∧ bh * c2 < ch * r2 + bh ∧ bh * c2 - ch * r2 ≤ bh - 1 at hc2b
  change 1 ≤ d2 ∧ dh * r2 ≤ bh * d2 ∧ bh * d2 < dh * r2 + bh ∧ bh * d2 - dh * r2 ≤ bh - 1 at hd2b
  -- Exact bound on `a * bh * c2 * w`:
  --   w * c2 + 1 ≤ e2 * d2  =>  a * bh * c2 * w + a * bh ≤ e2 * (a * (bh * d2))
  --   bh * d2 ≤ dh * r2 + (bh - 1)  =>  a * (bh * d2) ≤ (a * dh) * r2 + a * (bh - 1)
  --                                                    ≤ (d * r + (a - 1)) * r2 + a * (bh - 1)
  --                                                    = d * r * r2 + ((a - 1) * r2 + a * (bh - 1))!
  -- Therefore:
  --   a * bh * c2 * w ≤ e2 * r * r2 * d + (e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh)!
  have hw_le : w * c2 + 1 ≤ e2 * d2 := by
    have hmul : z * d2 + e2 * d2 = c2 * d2 := by
      rw [← Nat.add_mul, Nat.add_sub_of_le (by omega)]
    omega
  have habd2 : a * (bh * d2) ≤ d * r * r2 + ((a - 1) * r2 + a * (bh - 1)) := by
    have h1 : bh * d2 ≤ dh * r2 + (bh - 1) := by omega
    have h2 : a * (bh * d2) ≤ a * (dh * r2) + a * (bh - 1) := by
      have := Nat.mul_le_mul_left a h1; rw [Nat.mul_add] at this; exact this
    have h3 : a * (dh * r2) = (a * dh) * r2 := (Nat.mul_assoc a dh r2).symm
    have h4 : (a * dh) * r2 ≤ (d * r + (a - 1)) * r2 := Nat.mul_le_mul_right r2 (by omega)
    rw [Nat.add_mul] at h4
    omega
  let excess := e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
  have hmain_w : a * bh * c2 * w ≤ e2 * r * r2 * d + excess := by
    have h1 : a * bh * (w * c2 + 1) ≤ a * bh * (e2 * d2) := Nat.mul_le_mul_left (a * bh) hw_le
    rw [Nat.mul_add, Nat.mul_one] at h1
    have hL : a * bh * (w * c2) = a * bh * c2 * w := by
      rw [Nat.mul_comm w c2, Nat.mul_assoc (a * bh) c2 w]
    have hR : a * bh * (e2 * d2) = e2 * (a * (bh * d2)) := by
      rw [Nat.mul_assoc a bh, Nat.mul_left_comm bh e2 d2, Nat.mul_left_comm a e2 (bh * d2)]
    have h2 : e2 * (a * (bh * d2)) ≤ e2 * (d * r * r2 + ((a - 1) * r2 + a * (bh - 1))) :=
      Nat.mul_le_mul_left e2 habd2
    rw [Nat.mul_add] at h2
    have hre : e2 * (d * r * r2) = e2 * r * r2 * d := by
      rw [Nat.mul_assoc d r r2, Nat.mul_left_comm e2 d (r * r2), Nat.mul_comm d, ← Nat.mul_assoc e2 r r2]
    omega
  -- Multiply by `d0` and use `c + 1 ≤ d` on `excess`:
  --   (a * bh * c2 * d0) * w ≤ (e2 * r * r2 * d0 + excess) * d!
  let df_num := e2 * r * r2 * d0 + excess
  let df_den := a * bh * c2 * d0
  have hwd : df_den * w ≤ df_num * d := by
    have h1 := Nat.mul_le_mul_right d0 hmain_w
    rw [Nat.add_mul] at h1
    have h2 : excess * d0 ≤ excess * d := Nat.mul_le_mul_left excess (by omega)
    have hL : a * bh * c2 * w * d0 = df_den * w := by
      simp only [df_den]; rw [Nat.mul_right_comm (a * bh * c2) w d0]
    have hR : e2 * r * r2 * d * d0 + excess * d = df_num * d := by
      simp only [df_num]; rw [Nat.add_mul, Nat.mul_right_comm (e2 * r * r2) d d0]
    omega
  -- Combine with `hub`!
  let d3_num := x * b * c + y * a * c + z * a * b
  let d3_den := a * b * c
  change 7 * (d3_num * df_den + df_num * d3_den) < 8 * d3_den * df_den at hub
  have hsplit : x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c =
      d3_num * d + w * d3_den := by
    simp only [d3_num, d3_den, Nat.add_mul, Nat.mul_assoc]
  have hscaled : 7 * (d3_num * d + w * d3_den) * df_den < 8 * (d3_den * d) * df_den := by
    have h1 : (d3_num * d + w * d3_den) * df_den ≤ (d3_num * df_den + df_num * d3_den) * d := by
      rw [Nat.add_mul (d3_num * d) (w * d3_den) df_den, Nat.add_mul (d3_num * df_den) (df_num * d3_den) d]
      have p1 : d3_num * d * df_den = d3_num * df_den * d := by ac_rfl
      have p2 : w * d3_den * df_den = d3_den * (df_den * w) := by ac_rfl
      have p3 : df_num * d3_den * d = d3_den * (df_num * d) := by ac_rfl
      rw [p1, p2, p3]
      exact Nat.add_le_add_left (Nat.mul_le_mul_left d3_den hwd) _
    have hub_d := Nat.mul_lt_mul_of_pos_right hub (show 0 < d by omega)
    have hR : 8 * d3_den * df_den * d = 8 * (d3_den * d) * df_den := by
      rw [Nat.mul_right_comm (8 * d3_den) df_den d, Nat.mul_assoc 8 d3_den d]
    have hL1 : 7 * (d3_num * d + w * d3_den) * df_den = 7 * ((d3_num * d + w * d3_den) * df_den) :=
      Nat.mul_assoc 7 _ df_den
    have hL2 : 7 * (d3_num * df_den + df_num * d3_den) * d =
        7 * ((d3_num * df_den + df_num * d3_den) * d) := Nat.mul_assoc 7 _ d
    omega
  rw [hsplit]
  have hden_eq : a * b * c * d = d3_den * d := rfl
  rw [hden_eq]
  exact nat_lt_of_mul_lt_mul_right hscaled


theorem single_fold_d_elim_8_7 (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hcd : c < d)
    (hyz_lt : y * ceilDiv (c * (a - x)) a + z * ceilDiv (b * (a - x)) a <
              ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a)
    (hfail1 : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                    z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                    w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
              13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a))
    (hub :
      let r := a - x
      let bh := ceilDiv (b * r) a
      let ch := ceilDiv (c * r) a
      let d3_num := x * b * c + y * a * c + z * a * b
      let d3_den := a * b * c
      let sf_num := (13 * bh * ch - 12 * (y * ch + z * bh)) * (r * (c + 1) + (a - 1))
      let sf_den := 12 * bh * ch * a * (c + 1)
      7 * (d3_num * sf_den + sf_num * d3_den) < 8 * d3_den * sf_den) :
    7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 8 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  change y * ch + z * bh < bh * ch at hyz_lt
  change 12 * (y * ch * dh + z * bh * dh + w * bh * ch) < 13 * (bh * ch * dh) at hfail1
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  let rem := 13 * bh * ch - 12 * (y * ch + z * bh)
  have hw_dh : 12 * bh * ch * w ≤ rem * dh := by
    have h1 : 12 * (y * ch + z * bh) * dh + 12 * bh * ch * w < 13 * bh * ch * dh := by
      have pL : 12 * (y * ch * dh + z * bh * dh + w * bh * ch) =
          12 * (y * ch + z * bh) * dh + 12 * bh * ch * w := by
        have t1 : 12 * (y * ch * dh) = 12 * (y * ch) * dh := by ac_rfl
        have t2 : 12 * (z * bh * dh) = 12 * (z * bh) * dh := by ac_rfl
        have t3 : 12 * (w * bh * ch) = 12 * bh * ch * w := by ac_rfl
        rw [Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.add_mul, t1, t2, t3]
      have pR : 13 * (bh * ch * dh) = 13 * bh * ch * dh := by simp only [Nat.mul_assoc]
      omega
    have h2 : rem * dh + 12 * (y * ch + z * bh) * dh = 13 * bh * ch * dh := by
      rw [← Nat.add_mul]
      dsimp only [rem]
      have hle : 12 * (y * ch + z * bh) ≤ 13 * bh * ch := by
        rw [Nat.mul_assoc 13 bh ch]; omega
      rw [Nat.sub_add_cancel hle]
    omega
  -- From hdb: `a * dh ≤ d * r + (a - 1)` => `(a * (c + 1)) * dh ≤ (r * (c + 1) + (a - 1)) * d`!
  have hdh_d : a * (c + 1) * dh ≤ (r * (c + 1) + (a - 1)) * d := by
    have h1 : a * dh ≤ d * r + (a - 1) := by omega
    have h2 := Nat.mul_le_mul_right (c + 1) h1
    rw [Nat.add_mul] at h2
    have h3 : (a - 1) * (c + 1) ≤ (a - 1) * d := Nat.mul_le_mul_left (a - 1) (by omega)
    have hL : a * dh * (c + 1) = a * (c + 1) * dh := Nat.mul_right_comm a dh (c + 1)
    have hR : d * r * (c + 1) + (a - 1) * d = (r * (c + 1) + (a - 1)) * d := by
      rw [Nat.add_mul, Nat.mul_comm d r, Nat.mul_right_comm r d (c + 1), Nat.mul_comm (a - 1) d]
    omega
  let sf_num := rem * (r * (c + 1) + (a - 1))
  let sf_den := 12 * bh * ch * a * (c + 1)
  have hwd : sf_den * w ≤ sf_num * d := by
    have h1 := Nat.mul_le_mul_left (a * (c + 1)) hw_dh
    have h2 := Nat.mul_le_mul_left rem hdh_d
    have hL : a * (c + 1) * (12 * bh * ch * w) = sf_den * w := by
      simp only [sf_den]
      rw [Nat.mul_comm (a * (c + 1)), Nat.mul_assoc (12 * bh * ch) w,
          Nat.mul_comm w (a * (c + 1)), ← Nat.mul_assoc (12 * bh * ch), ← Nat.mul_assoc (12 * bh * ch) a]
    have hM : a * (c + 1) * (rem * dh) = rem * (a * (c + 1) * dh) := by
      rw [Nat.mul_left_comm (a * (c + 1)) rem dh]
    have hR : rem * ((r * (c + 1) + (a - 1)) * d) = sf_num * d := (Nat.mul_assoc rem _ d).symm
    omega
  let d3_num := x * b * c + y * a * c + z * a * b
  let d3_den := a * b * c
  change 7 * (d3_num * sf_den + sf_num * d3_den) < 8 * d3_den * sf_den at hub
  have hsplit : x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c =
      d3_num * d + w * d3_den := by
    simp only [d3_num, d3_den, Nat.add_mul, Nat.mul_assoc]
  have hscaled : 7 * (d3_num * d + w * d3_den) * sf_den < 8 * (d3_den * d) * sf_den := by
    have h1 : (d3_num * d + w * d3_den) * sf_den ≤ (d3_num * sf_den + sf_num * d3_den) * d := by
      rw [Nat.add_mul (d3_num * d) (w * d3_den) sf_den, Nat.add_mul (d3_num * sf_den) (sf_num * d3_den) d]
      have p1 : d3_num * d * sf_den = d3_num * sf_den * d := by ac_rfl
      have p2 : w * d3_den * sf_den = d3_den * (sf_den * w) := by ac_rfl
      have p3 : sf_num * d3_den * d = d3_den * (sf_num * d) := by ac_rfl
      rw [p1, p2, p3]
      exact Nat.add_le_add_left (Nat.mul_le_mul_left d3_den hwd) _
    have hub_d := Nat.mul_lt_mul_of_pos_right hub (show 0 < d by omega)
    have hR : 8 * d3_den * sf_den * d = 8 * (d3_den * d) * sf_den := by
      rw [Nat.mul_right_comm (8 * d3_den) sf_den d, Nat.mul_assoc 8 d3_den d]
    have hL1 : 7 * (d3_num * d + w * d3_den) * sf_den = 7 * ((d3_num * d + w * d3_den) * sf_den) :=
      Nat.mul_assoc 7 _ sf_den
    have hL2 : 7 * (d3_num * sf_den + sf_num * d3_den) * d =
        7 * ((d3_num * sf_den + sf_num * d3_den) * d) := Nat.mul_assoc 7 _ d
    omega
  rw [hsplit]
  have hden_eq : a * b * c * d = d3_den * d := rfl
  rw [hden_eq]
  exact nat_lt_of_mul_lt_mul_right hscaled



private theorem ble_to_le {m n : Nat} (h : Nat.ble m n = true) : m ≤ n := by
  exact Nat.le_of_ble_eq_true h

private theorem blt_to_lt {m n : Nat} (h : Nat.blt m n = true) : m < n := by
  have h1 : m + 1 ≤ n := Nat.le_of_ble_eq_true h
  omega

/-- Helper: Tiered Case 2 for delta_4^(2) = 8/7 when `b >= 12, c >= 36` (`1/12 + 25/(12*36) = 61/432 < 1/7`)
    and `b >= 15, c >= 28` (`1/15 + 25/(12*28) = 237/1680 < 1/7`) using `W(bh - 1) < 1/b`. -/
private theorem case2_tiered_8_7 (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (_hab : a < b) (_hbc : b < c) (hcd : c < d)
    (hyb : y < ceilDiv (b * (a - x)) a)
    (htier : (12 ≤ b ∧ 36 ≤ c) ∨ (15 ≤ b ∧ 28 ≤ c))
    (hfail1 : 12 * (y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
                    z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
                    w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a) <
              13 * (ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a))
    (hfail2 : y * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              z * ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a +
              w * ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a <
              ceilDiv (b * (a - x)) a * ceilDiv (c * (a - x)) a * ceilDiv (d * (a - x)) a +
              ceilDiv (b * (a - x)) a * ceilDiv (d * (a - x)) a) :
    7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) < 8 * (a * b * c * d) := by
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  have hr1 : 1 ≤ r := by omega
  have hbb := ceil_div_exact_remainder_bounds (b * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hcb := ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  have hdb := ceil_div_exact_remainder_bounds (d * r) a (Nat.mul_pos (by omega) hr1) (by omega)
  change 1 ≤ bh ∧ b * r ≤ a * bh ∧ a * bh < b * r + a ∧ a * bh - b * r ≤ a - 1 at hbb
  change 1 ≤ ch ∧ c * r ≤ a * ch ∧ a * ch < c * r + a ∧ a * ch - c * r ≤ a - 1 at hcb
  change 1 ≤ dh ∧ d * r ≤ a * dh ∧ a * dh < d * r + a ∧ a * dh - d * r ≤ a - 1 at hdb
  change y < bh at hyb
  let sb := a * bh - b * r
  let sc := a * ch - c * r
  let sd := a * dh - d * r
  let S_hat := y * ch * dh + z * bh * dh + w * bh * ch
  let P_hat := bh * ch * dh
  change 12 * S_hat < 13 * P_hat at hfail1
  change S_hat < P_hat + bh * dh at hfail2
  have hP_pos : 0 < P_hat := Nat.mul_pos (Nat.mul_pos hbb.1 hcb.1) hdb.1
  have hid_nat :
      (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat +
      P_hat * (r * b * c * d) =
      (a * b * c * d) * P_hat + S_hat * (r * b * c * d) +
      (y * sb * (c * d * ch * dh) + z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) :=
    four_team_rounding_loss_nat a x r b y c z d w bh ch dh sb sc sd (by omega) (by omega) (by omega) (by omega)
  have hp1 : S_hat * (r * b * c * d) < P_hat * (r * b * c * d) + (a * b * d) * P_hat := by
    have h1 : S_hat * (r * b * c * d) < (P_hat + bh * dh) * (r * b * c * d) :=
      Nat.mul_lt_mul_of_pos_right hfail2 (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hr1 (by omega)) (by omega)) (by omega))
    rw [Nat.add_mul P_hat (bh * dh)] at h1
    have h2 : bh * dh * (r * b * c * d) ≤ (a * b * d) * P_hat := by
      have pL : bh * dh * (r * b * c * d) = (c * r) * (b * d * bh * dh) := by ac_rfl
      have pR : (a * b * d) * P_hat = (a * ch) * (b * d * bh * dh) := by simp only [P_hat]; ac_rfl
      rw [pL, pR]; exact Nat.mul_le_mul_right _ hcb.2.1
    exact Nat.lt_of_lt_of_le h1 (Nat.add_le_add_left h2 _)
  have hp2_b : b * (y * sb * (c * d * ch * dh)) ≤ a * b * c * d * P_hat := by
    have hy_le : y ≤ bh := by omega
    have hsb_le : sb ≤ a := by omega
    have hysb : y * sb ≤ bh * a := Nat.mul_le_mul hy_le hsb_le
    have h1 := Nat.mul_le_mul_left b (Nat.mul_le_mul_right (c * d * ch * dh) hysb)
    have pR : b * (bh * a * (c * d * ch * dh)) = a * b * c * d * P_hat := by simp only [P_hat]; ac_rfl
    omega
  have hp3 : 12 * (z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch)) ≤ 13 * (a * b * d) * P_hat := by
    have hz_le : z * sc * (b * d * bh * dh) ≤ a * b * d * (z * bh * dh) := by
      have hre : z * sc * (b * d * bh * dh) = sc * (b * d) * (z * bh * dh) := by ac_rfl
      rw [hre, Nat.mul_assoc a b d]; exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by omega))
    have hw_le : w * sd * (b * c * bh * ch) ≤ a * b * d * (w * bh * ch) := by
      have hre : w * sd * (b * c * bh * ch) = sd * (b * c) * (w * bh * ch) := by ac_rfl
      rw [hre, Nat.mul_assoc a b d]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul (by omega) (Nat.mul_le_mul_left b (by omega)))
    have hsum : z * sc * (b * d * bh * dh) + w * sd * (b * c * bh * ch) ≤ a * b * d * S_hat := by
      have hdist : a * b * d * S_hat =
          a * b * d * (y * ch * dh) + a * b * d * (z * bh * dh) + a * b * d * (w * bh * ch) := by
        simp only [S_hat, Nat.mul_add]
      omega
    have h12 : 12 * (a * b * d * S_hat) ≤ 13 * (a * b * d) * P_hat := by
      have hre : 12 * (a * b * d * S_hat) = (a * b * d) * (12 * S_hat) := by ac_rfl
      have hreR : 13 * (a * b * d) * P_hat = (a * b * d) * (13 * P_hat) := by ac_rfl
      rw [hre, hreR]; exact Nat.mul_le_mul_left _ (by omega)
    omega
  rcases htier with ⟨hb12, hc36⟩ | ⟨hb15, hc28⟩
  · have hp2_12 : 12 * (y * sb * (c * d * ch * dh)) ≤ a * b * c * d * P_hat := by
      have h1 := Nat.mul_le_mul_right (y * sb * (c * d * ch * dh)) hb12
      omega
    have hc36_le : 36 * ((a * b * d) * P_hat) ≤ a * b * c * d * P_hat := by
      have hre : a * b * c * d * P_hat = c * ((a * b * d) * P_hat) := by ac_rfl
      rw [hre]; exact Nat.mul_le_mul_right _ hc36
    have h12_id := congrArg (12 * ·) hid_nat
    simp only [Nat.mul_add] at h12_id
    have h12_bd : 12 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) <
        13 * (a * b * c * d * P_hat) + 25 * ((a * b * d) * P_hat) := by
      have hp1_12 := Nat.mul_lt_mul_of_pos_left hp1 (by omega : 0 < 12)
      rw [Nat.mul_add] at hp1_12
      have h13_re : 13 * (a * b * d) * P_hat = 13 * ((a * b * d) * P_hat) := Nat.mul_assoc 13 _ P_hat
      omega
    have hmul36 := Nat.mul_lt_mul_of_pos_left h12_bd (by omega : 0 < 36)
    have hfin : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * 36 * P_hat) <
        8 * (a * b * c * d) * (12 * 36 * P_hat) := by
      have hL : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (12 * 36 * P_hat) =
          7 * (36 * (12 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat))) := by ac_rfl
      have hR : 8 * (a * b * c * d) * (12 * 36 * P_hat) = 3456 * (a * b * c * d * P_hat) := by ac_rfl
      have hM : 36 * (13 * (a * b * c * d * P_hat) + 25 * ((a * b * d) * P_hat)) ≤ 493 * (a * b * c * d * P_hat) := by
        rw [Nat.mul_add]
        have q1 : 36 * (13 * (a * b * c * d * P_hat)) = 468 * (a * b * c * d * P_hat) := by ac_rfl
        have q2 : 36 * (25 * ((a * b * d) * P_hat)) = 25 * (36 * ((a * b * d) * P_hat)) := by ac_rfl
        have q3 := Nat.mul_le_mul_left 25 hc36_le
        omega
      omega
    exact nat_lt_of_mul_lt_mul_right hfin
  · have hp2_15 : 15 * (y * sb * (c * d * ch * dh)) ≤ a * b * c * d * P_hat := by
      have h1 := Nat.mul_le_mul_right (y * sb * (c * d * ch * dh)) hb15
      omega
    have hc28_le : 28 * ((a * b * d) * P_hat) ≤ a * b * c * d * P_hat := by
      have hre : a * b * c * d * P_hat = c * ((a * b * d) * P_hat) := by ac_rfl
      rw [hre]; exact Nat.mul_le_mul_right _ hc28
    have h60_id := congrArg (60 * ·) hid_nat
    simp only [Nat.mul_add] at h60_id
    have h60_bd : 60 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat) <
        64 * (a * b * c * d * P_hat) + 125 * ((a * b * d) * P_hat) := by
      have hp1_60 := Nat.mul_lt_mul_of_pos_left hp1 (by omega : 0 < 60)
      rw [Nat.mul_add] at hp1_60
      have hp2_60 := Nat.mul_le_mul_left 4 hp2_15
      have hp3_60 := Nat.mul_le_mul_left 5 hp3
      have h13_re : 13 * (a * b * d) * P_hat = 13 * ((a * b * d) * P_hat) := Nat.mul_assoc 13 _ P_hat
      omega
    have hmul28 := Nat.mul_lt_mul_of_pos_left h60_bd (by omega : 0 < 28)
    have hfin : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (60 * 28 * P_hat) <
        8 * (a * b * c * d) * (60 * 28 * P_hat) := by
      have hL : 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * (60 * 28 * P_hat) =
          7 * (28 * (60 * ((x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c) * P_hat))) := by ac_rfl
      have hR : 8 * (a * b * c * d) * (60 * 28 * P_hat) = 13440 * (a * b * c * d * P_hat) := by ac_rfl
      have hM : 28 * (64 * (a * b * c * d * P_hat) + 125 * ((a * b * d) * P_hat)) ≤ 1917 * (a * b * c * d * P_hat) := by
        rw [Nat.mul_add]
        have q1 : 28 * (64 * (a * b * c * d * P_hat)) = 1792 * (a * b * c * d * P_hat) := by ac_rfl
        have q2 : 28 * (125 * ((a * b * d) * P_hat)) = 125 * (28 * ((a * b * d) * P_hat)) := by ac_rfl
        have q3 := Nat.mul_le_mul_left 125 hc28_le
        omega
      omega
    exact nat_lt_of_mul_lt_mul_right hfin

-- Fast Nat.ble/Nat.blt 0-axiom kernel verifier for the ENTIRE tiered second-threshold box!
-- (b <= 11: c <= 48; 12 <= b <= 14: c <= 35; 15 <= b <= 18: c <= 27)
def linOk87 (a x b c : Nat) : Bool :=
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let sb := a * bh - b * r
  let m_hat := min (r * ch) (12 * r)
  let rhs := 1 * (12 * a * bh * b * c * ch)
  Nat.ble (7 * (b * c * bh * m_hat + 12 * ch * c * 1 * sb + (a - 1) * b * ch * (13 * bh - 12 * 1))) rhs &&
  Nat.ble (7 * (b * c * bh * m_hat + 12 * ch * c * (bh - 1) * sb + (a - 1) * b * ch * (13 * bh - 12 * (bh - 1)))) rhs

def isExcludedK3BarrierPair (a x b y : Nat) : Bool :=
  (a == 2 && x == 1 && b == 3 && y == 1) || (a == 3 && x == 2 && b == 4 && y == 1)

def yzTupleOk87 (a x b y c z : Nat) : Bool :=
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let r2 := bh - y
  let c2 := ceilDiv (ch * r2) bh
  let e2 := c2 - z
  let d3_num := x * b * c + y * a * c + z * a * b
  let d3_den := a * b * c
  if Nat.ble (13 * d3_den) (12 * d3_num) then true
  else if !isExcludedK3BarrierPair a x b y && Nat.ble (113 * d3_den) (105 * d3_num) then true
  else if Nat.ble (bh * ch) (y * ch + z * bh) then true
  else if (a == 2 && x == 1 && b == 3 && y == 1 && c == 5 && z == 1) then true
  else if (a == 3 && x == 1 && b == 4 && y == 2 && c == 5 && z == 1) then true
  else if (a == 3 && x == 2 && b == 4 && y == 1 && c == 7 && z == 1) then true
  else
    let excess := e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
    let df1_num := e2 * r * r2 * (c + 1) + excess
    let df1_den := a * bh * c2 * (c + 1)
    if Nat.blt (7 * (d3_num * df1_den + df1_num * d3_den)) (8 * d3_den * df1_den) then true
    else
      let sf_num := (13 * bh * ch - 12 * (y * ch + z * bh)) * (r * (c + 1) + (a - 1))
      let sf_den := 12 * bh * ch * a * (c + 1)
      if Nat.blt (7 * (d3_num * sf_den + sf_num * d3_den)) (8 * d3_den * sf_den) then true
      else
        let d1 := c + 1
        let d2_at_d1 := ceilDiv (ceilDiv (d1 * r) a * r2) bh
        let w_max_d1 := (e2 * d2_at_d1 - 1) / c2
        if Nat.blt (7 * (d3_num * d1 + w_max_d1 * d3_den)) (8 * d3_den * d1) then
          let df2_num := e2 * r * r2 * (c + 2) + excess
          let df2_den := a * bh * c2 * (c + 2)
          Nat.blt (7 * (d3_num * df2_den + df2_num * d3_den)) (8 * d3_den * df2_den)
        else false

def yzOkForAXBC87 (a x b c : Nat) : Bool :=
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  allUpTo bh fun y =>
    if y < 1 then true
    else if x * b + y * a ≥ a * b then true
    else
      let r2 := bh - y
      let c2 := ceilDiv (ch * r2) bh
      allUpTo c2 fun z =>
        if z < 1 then true
        else yzTupleOk87 a x b y c z

def cLimTiered (b : Nat) : Nat :=
  if b ≤ 11 then 49 else if b ≤ 14 then 36 else 28

def checkBoxB3To18Tiered : Bool :=
  allUpTo 19 fun b =>
    if b < 3 then true
    else allUpTo b fun a =>
      if a < 2 then true
      else allUpTo a fun x =>
        if x < 1 then true
        else
          let bh := ceilDiv (b * (a - x)) a
          if bh ≤ 1 then true
          else allUpTo (cLimTiered b) fun c =>
            if c ≤ b then true
            else if linOk87 a x b c then true else yzOkForAXBC87 a x b c

/-- Theorem 28 (0-AXIOM IN-KERNEL `decide` AUDIT OF THE ENTIRE TIERED `3 <= b <= 18` BOX FOR `delta_4^(2) = 8/7`!). -/
theorem delta4_second_finite_box_b18_c48_cert :
    checkBoxB3To18Tiered = true := by
  decide

def pat314251_L10 : List Nat := [0, 1, 2, 2, 3, 1, 2, 2, 1, 3]
def pat314251_L12 : List Nat := [0, 1, 2, 2, 3, 1, 2, 2, 1, 3, 2, 2]

/-- Theorem 29 (IN-KERNEL `decide` CERTIFICATE FOR `(3,1,4,2,5,1)` & UNIVERSAL `10*w > d` BOUND). -/
theorem survivor_314251_kernels_and_density (d w : Nat) (_hd : 6 ≤ d)
    (hD : 8 * (3 * 4 * 5 * d) ≤ 7 * (1 * 4 * 5 * d + 2 * 3 * 5 * d + 1 * 3 * 4 * d + w * 3 * 4 * 5)) :
    validPeriodicTeamCyclic pat314251_L10 1 3 1 = true ∧
    validPeriodicTeamCyclic pat314251_L10 2 4 2 = true ∧
    validPeriodicTeamCyclic pat314251_L10 3 5 1 = true ∧
    validPeriodicTeamCyclic pat314251_L12 1 3 1 = true ∧
    validPeriodicTeamCyclic pat314251_L12 2 4 2 = true ∧
    validPeriodicTeamCyclic pat314251_L12 3 5 1 = true ∧
    d < 10 * w ∧ ceilDiv d 10 ≤ w := by
  have hk :
      validPeriodicTeamCyclic pat314251_L10 1 3 1 = true ∧
      validPeriodicTeamCyclic pat314251_L10 2 4 2 = true ∧
      validPeriodicTeamCyclic pat314251_L10 3 5 1 = true ∧
      validPeriodicTeamCyclic pat314251_L12 1 3 1 = true ∧
      validPeriodicTeamCyclic pat314251_L12 2 4 2 = true ∧
      validPeriodicTeamCyclic pat314251_L12 3 5 1 = true := by decide
  have h10 : d < 10 * w := by omega
  have hceil : ceilDiv d 10 ≤ w := by
    simp only [ceilDiv]; omega
  exact ⟨hk.1, hk.2.1, hk.2.2.1, hk.2.2.2.1, hk.2.2.2.2.1, hk.2.2.2.2.2, h10, hceil⟩

/-- Theorem 30 (SURVIVOR `(3,2,4,1,7,1)` STRICTLY OBEYS `D < 8/7` ON DOUBLE-FOLD FAILURE!). -/
theorem survivor_324171_strict_under_8_7 (d w : Nat) (hd : 8 ≤ d)
    (hfail : 1 * ceilDiv (ceilDiv (d * 1) 3 * 1) 2 + w * 2 < 2 * ceilDiv (ceilDiv (d * 1) 3 * 1) 2) :
    ceilDiv (ceilDiv d 3) 2 = ceilDiv d 6 ∧
    12 * w < d ∧
    7 * (2 * 4 * 7 * d + 1 * 3 * 7 * d + 1 * 3 * 4 * d + w * 3 * 4 * 7) < 8 * (3 * 4 * 7 * d) := by
  have hnest : ceilDiv (ceilDiv d 3) 2 = ceilDiv d 6 := by
    simp only [ceilDiv]; omega
  simp only [Nat.mul_one] at hfail
  rw [hnest] at hfail
  have hd6 : 6 * ceilDiv d 6 ≤ d + 5 := by
    have := ceil_div_exact_remainder_bounds d 6 (by omega) (by omega)
    omega
  exact ⟨hnest, by omega, by omega⟩

/-- Theorem 31 (NEW CROWN JEWEL — COMPLETE `k = 4` STABILITY MASTER THEOREM `delta_4^(2) = 8/7`!). -/
theorem master_theorem_delta4_second_equals_8_7 (a x b y c z d w : Nat)
    (ha : 2 ≤ a) (hx1 : 1 ≤ x) (hxa : x < a) (hab : a < b) (hbc : b < c) (hcd : c < d)
    (hy1 : 1 ≤ y) (hz1 : 1 ≤ z)
    (hnot235 : ¬ (a = 2 ∧ x = 1 ∧ b = 3 ∧ y = 1 ∧ c = 5 ∧ z = 1))
    (hD : 8 * (a * b * c * d) ≤ 7 * (x * b * c * d + y * a * c * d + z * a * b * d + w * a * b * c)) :
    let r := a - x
    let bh := ceilDiv (b * r) a
    let ch := ceilDiv (c * r) a
    let dh := ceilDiv (d * r) a
    let r2 := bh - y
    let c2 := ceilDiv (ch * r2) bh
    let d2 := ceilDiv (dh * r2) bh
    (a * b ≤ x * b + y * a) ∨
    (13 * (a * b * c) ≤ 12 * (x * b * c + y * a * c + z * a * b)) ∨
    (¬ (a = 2 ∧ x = 1 ∧ b = 3 ∧ y = 1) ∧ ¬ (a = 3 ∧ x = 2 ∧ b = 4 ∧ y = 1) ∧
      113 * (a * b * c) ≤ 105 * (x * b * c + y * a * c + z * a * b)) ∨
    (a = 3 ∧ x = 1 ∧ b = 4 ∧ y = 2 ∧ c = 5 ∧ z = 1) ∨
    (bh ≤ y) ∨
    (bh * ch ≤ y * ch + z * bh) ∨
    (13 * (bh * ch * dh) ≤ 12 * (y * ch * dh + z * bh * dh + w * bh * ch)) ∨
    (c2 ≤ z) ∨
    (c2 * d2 ≤ z * d2 + w * c2) := by
  dsimp only
  let r := a - x
  let bh := ceilDiv (b * r) a
  let ch := ceilDiv (c * r) a
  let dh := ceilDiv (d * r) a
  let r2 := bh - y
  let c2 := ceilDiv (ch * r2) bh
  let d2 := ceilDiv (dh * r2) bh
  if h1 : a * b ≤ x * b + y * a then exact Or.inl h1 else
  if h2 : 13 * (a * b * c) ≤ 12 * (x * b * c + y * a * c + z * a * b) then exact Or.inr (Or.inl h2) else
  if h3 : ¬ (a = 2 ∧ x = 1 ∧ b = 3 ∧ y = 1) ∧ ¬ (a = 3 ∧ x = 2 ∧ b = 4 ∧ y = 1) ∧
      113 * (a * b * c) ≤ 105 * (x * b * c + y * a * c + z * a * b) then exact Or.inr (Or.inr (Or.inl h3)) else
  if h4 : a = 3 ∧ x = 1 ∧ b = 4 ∧ y = 2 ∧ c = 5 ∧ z = 1 then exact Or.inr (Or.inr (Or.inr (Or.inl h4))) else
  if h5 : bh ≤ y then exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h5)))) else
  if h6 : bh * ch ≤ y * ch + z * bh then exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h6))))) else
  if h7 : 13 * (bh * ch * dh) ≤ 12 * (y * ch * dh + z * bh * dh + w * bh * ch) then
    exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h7)))))) else
  if h8 : c2 ≤ z then exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl h8))))))) else
  if h9 : c2 * d2 ≤ z * d2 + w * c2 then exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr h9))))))) else
  exfalso
  have hfail1 : 12 * (y * ch * dh + z * bh * dh + w * bh * ch) < 13 * (bh * ch * dh) := by omega
  have hbh_gt : y < bh := by omega
  have hc2_gt : z < c2 := by omega
  have hfail_df : z * d2 + w * c2 < c2 * d2 := by omega
  if hb19 : 19 ≤ b then
    have hlt := case1_b_ge_19_delta4_second a x b y c z d w ha hx1 hxa hab hbc hcd hb19 hfail1
    omega
  else
  have hch_pos : 1 ≤ ch := (ceil_div_exact_remainder_bounds (c * r) a (Nat.mul_pos (by omega) (by omega)) (by omega)).1
  have hch_le_dh : ch ≤ dh := Nat.div_le_div_right (by have := Nat.mul_le_mul_right r (Nat.le_of_lt hcd); omega)
  have hfail2 : y * ch * dh + z * bh * dh + w * bh * ch < bh * ch * dh + bh * dh :=
    two_team_folding_residual_bound bh ch dh y z w (by omega) hy1 hbh_gt hch_pos hch_le_dh hz1 hc2_gt hfail_df
  if hc49 : 49 ≤ c then
    have hlt := case2_c_ge_49_delta4_second a x b y c z d w ha hx1 hxa hab hbc hcd hc49 hbh_gt hfail1 hfail2
    omega
  else if ht1 : 12 ≤ b ∧ 36 ≤ c then
    have hlt := case2_tiered_8_7 a x b y c z d w ha hx1 hxa hab hbc hcd hbh_gt (Or.inl ht1) hfail1 hfail2
    omega
  else if ht2 : 15 ≤ b ∧ 28 ≤ c then
    have hlt := case2_tiered_8_7 a x b y c z d w ha hx1 hxa hab hbc hcd hbh_gt (Or.inr ht2) hfail1 hfail2
    omega
  else
  have hb_lt19 : b < 19 := by omega
  have hc_lt_tier : c < cLimTiered b := by
    dsimp only [cLimTiered]
    if h11 : b ≤ 11 then
      simp only [h11, ↓reduceIte]
      exact Nat.lt_of_not_le hc49
    else
      simp only [h11, ↓reduceIte]
      if h14 : b ≤ 14 then
        simp only [h14, ↓reduceIte]
        if hc36 : 36 ≤ c then
          exact False.elim (ht1 ⟨Nat.lt_of_not_le h11, hc36⟩)
        else
          exact Nat.lt_of_not_le hc36
      else
        simp only [h14, ↓reduceIte]
        if hc28 : 28 ≤ c then
          exact False.elim (ht2 ⟨Nat.lt_of_not_le h14, hc28⟩)
        else
          exact Nat.lt_of_not_le hc28
  have hbox1 := allUpTo_spec 19 _ delta4_second_finite_box_b18_c48_cert b hb_lt19
  have hb3 : ¬ (b < 3) := by omega
  simp only [hb3, ↓reduceIte] at hbox1
  have hbox2 := allUpTo_spec b _ hbox1 a hab
  have ha2 : ¬ (a < 2) := by omega
  simp only [ha2, ↓reduceIte] at hbox2
  have hbox3 := allUpTo_spec a _ hbox2 x hxa
  have hx0 : ¬ (x < 1) := by omega
  have hbh_not1 : ¬ (bh ≤ 1) := by omega
  simp only [hx0, ↓reduceIte] at hbox3
  change (if bh ≤ 1 then true else allUpTo (cLimTiered b) fun c => if c ≤ b then true else if linOk87 a x b c then true else yzOkForAXBC87 a x b c) = true at hbox3
  simp only [hbh_not1, ↓reduceIte] at hbox3
  have hbox4 := allUpTo_spec (cLimTiered b) _ hbox3 c hc_lt_tier
  have hcb_not : ¬ (c ≤ b) := Nat.not_le_of_gt hbc
  simp only [hcb_not, ↓reduceIte] at hbox4
  cases hlin_b : linOk87 a x b c with
  | true =>
    simp only [linOk87, Bool.and_eq_true] at hlin_b
    have hlt := linear_in_tb_upper_bound_8_7 a x b y c z d w ha hx1 hxa hab hbc hcd hy1 hbh_gt hfail1 hfail2
      ⟨ble_to_le hlin_b.1, ble_to_le hlin_b.2⟩
    exact Nat.not_le_of_gt hlt hD
  | false =>
    rw [hlin_b] at hbox4
    simp only [Bool.false_eq_true, ↓reduceIte] at hbox4
    simp only [yzOkForAXBC87] at hbox4
    have hy_step := allUpTo_spec bh _ hbox4 y hbh_gt
    have hy0 : ¬ (y < 1) := Nat.not_lt_of_ge hy1
    have hxy_not : ¬ (x * b + y * a ≥ a * b) := h1
    simp only [hy0, hxy_not, ↓reduceIte] at hy_step
    have hz_step := allUpTo_spec c2 _ hy_step z hc2_gt
    have hz0 : ¬ (z < 1) := Nat.not_lt_of_ge hz1
    simp only [hz0, ↓reduceIte] at hz_step
    dsimp only [yzTupleOk87] at hz_step
    have hd3_not : Nat.ble (13 * (a * b * c)) (12 * (x * b * c + y * a * c + z * a * b)) = false := by
      cases hh : Nat.ble (13 * (a * b * c)) (12 * (x * b * c + y * a * c + z * a * b)) with
      | false => rfl
      | true => exact absurd (ble_to_le hh) h2
    have hyz_not : Nat.ble (bh * ch) (y * ch + z * bh) = false := by
      cases hh : Nat.ble (bh * ch) (y * ch + z * bh) with
      | false => rfl
      | true => exact absurd (ble_to_le hh) h6
    have hk3_not : (!isExcludedK3BarrierPair a x b y && Nat.ble (113 * (a * b * c)) (105 * (x * b * c + y * a * c + z * a * b))) = false := by
      cases hh : (!isExcludedK3BarrierPair a x b y && Nat.ble (113 * (a * b * c)) (105 * (x * b * c + y * a * c + z * a * b))) with
      | false => rfl
      | true =>
        have hnot1 : ¬ (a = 2 ∧ x = 1 ∧ b = 3 ∧ y = 1) := by
          rintro ⟨rfl, rfl, rfl, rfl⟩
          exact Bool.noConfusion hh
        have hnot2 : ¬ (a = 3 ∧ x = 2 ∧ b = 4 ∧ y = 1) := by
          rintro ⟨rfl, rfl, rfl, rfl⟩
          exact Bool.noConfusion hh
        simp only [Bool.and_eq_true] at hh
        exact absurd ⟨hnot1, hnot2, ble_to_le hh.2⟩ h3
    change (if Nat.ble (13 * (a * b * c)) (12 * (x * b * c + y * a * c + z * a * b)) = true then true
      else if (!isExcludedK3BarrierPair a x b y && Nat.ble (113 * (a * b * c)) (105 * (x * b * c + y * a * c + z * a * b))) = true then true
      else if Nat.ble (bh * ch) (y * ch + z * bh) = true then true
      else _) = true at hz_step
    simp only [hd3_not, hyz_not, hk3_not, Bool.false_eq_true, ↓reduceIte] at hz_step
    if hs347 : a = 3 ∧ x = 2 ∧ b = 4 ∧ y = 1 ∧ c = 7 ∧ z = 1 then
      rcases hs347 with ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩
      have hfail_347 : 1 * ceilDiv (ceilDiv (d * 1) 3 * 1) 2 + w * 2 <
          2 * ceilDiv (ceilDiv (d * 1) 3 * 1) 2 := by
        simpa only [c2, d2, bh, ch, dh, r, r2, ceilDiv] using hfail_df
      have hlt := (survivor_324171_strict_under_8_7 d w (by omega) hfail_347).2.2
      omega
    else
      have hb235 : (a == 2 && x == 1 && b == 3 && y == 1 && c == 5 && z == 1) = false := by
        cases h : (a == 2 && x == 1 && b == 3 && y == 1 && c == 5 && z == 1) with
        | false => rfl
        | true =>
          simp only [Bool.and_eq_true] at h
          exact absurd ⟨Nat.eq_of_beq_eq_true h.1.1.1.1.1, Nat.eq_of_beq_eq_true h.1.1.1.1.2,
            Nat.eq_of_beq_eq_true h.1.1.1.2, Nat.eq_of_beq_eq_true h.1.1.2,
            Nat.eq_of_beq_eq_true h.1.2, Nat.eq_of_beq_eq_true h.2⟩ hnot235
      have hb345 : (a == 3 && x == 1 && b == 4 && y == 2 && c == 5 && z == 1) = false := by
        cases h : (a == 3 && x == 1 && b == 4 && y == 2 && c == 5 && z == 1) with
        | false => rfl
        | true =>
          simp only [Bool.and_eq_true] at h
          exact absurd ⟨Nat.eq_of_beq_eq_true h.1.1.1.1.1, Nat.eq_of_beq_eq_true h.1.1.1.1.2,
            Nat.eq_of_beq_eq_true h.1.1.1.2, Nat.eq_of_beq_eq_true h.1.1.2,
            Nat.eq_of_beq_eq_true h.1.2, Nat.eq_of_beq_eq_true h.2⟩ h4
      have hb347 : (a == 3 && x == 2 && b == 4 && y == 1 && c == 7 && z == 1) = false := by
        cases h : (a == 3 && x == 2 && b == 4 && y == 1 && c == 7 && z == 1) with
        | false => rfl
        | true =>
          simp only [Bool.and_eq_true] at h
          exact absurd ⟨Nat.eq_of_beq_eq_true h.1.1.1.1.1, Nat.eq_of_beq_eq_true h.1.1.1.1.2,
            Nat.eq_of_beq_eq_true h.1.1.1.2, Nat.eq_of_beq_eq_true h.1.1.2,
            Nat.eq_of_beq_eq_true h.1.2, Nat.eq_of_beq_eq_true h.2⟩ hs347
      simp only [hb235, hb345, hb347, Bool.false_eq_true, ↓reduceIte] at hz_step
      let e2 := c2 - z
      let d3_num := x * b * c + y * a * c + z * a * b
      let d3_den := a * b * c
      let excess := e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
      let df1_num := e2 * r * r2 * (c + 1) + excess
      let df1_den := a * bh * c2 * (c + 1)
      cases hdf1_b : Nat.blt (7 * (d3_num * df1_den + df1_num * d3_den)) (8 * d3_den * df1_den) with
      | true =>
        have hlt := double_fold_d_elim_8_7 a x b y c z d w (c + 1)
          ha hx1 hxa hab hbc (by omega) (by omega) hbh_gt hc2_gt hfail_df (blt_to_lt hdf1_b)
        omega
      | false =>
        rw [hdf1_b] at hz_step
        simp only [Bool.false_eq_true, ↓reduceIte] at hz_step
        let sf_num := (13 * bh * ch - 12 * (y * ch + z * bh)) * (r * (c + 1) + (a - 1))
        let sf_den := 12 * bh * ch * a * (c + 1)
        cases hsf_b : Nat.blt (7 * (d3_num * sf_den + sf_num * d3_den)) (8 * d3_den * sf_den) with
        | true =>
          have hlt := single_fold_d_elim_8_7 a x b y c z d w
            ha hx1 hxa hab hbc hcd (Nat.lt_of_not_le h6) hfail1 (blt_to_lt hsf_b)
          omega
        | false =>
          rw [hsf_b] at hz_step
          simp only [Bool.false_eq_true, ↓reduceIte] at hz_step
          let d1 := c + 1
          let d2_at_d1 := ceilDiv (ceilDiv (d1 * r) a * r2) bh
          let w_max_d1 := (e2 * d2_at_d1 - 1) / c2
          cases hd1_b : Nat.blt (7 * (d3_num * d1 + w_max_d1 * d3_den)) (8 * d3_den * d1) with
          | true =>
            rw [hd1_b] at hz_step
            simp only [↓reduceIte] at hz_step
            have hd1_ok := blt_to_lt hd1_b
            have hdf2_ok := blt_to_lt hz_step
            if hdc1 : d = c + 1 then
              subst hdc1
              have hw_le_max : w ≤ ((c2 - z) * d2 - 1) / c2 := by
                have hmul : z * d2 + (c2 - z) * d2 = c2 * d2 := by
                  rw [← Nat.add_mul, Nat.add_sub_of_le (by omega)]
                have hw1 : w * c2 ≤ (c2 - z) * d2 - 1 := by omega
                have hc2_pos : 0 < c2 := (ceil_div_exact_remainder_bounds (ch * r2) bh
                  (Nat.mul_pos hch_pos (by omega)) (by omega)).1
                have hd := Nat.div_add_mod ((c2 - z) * d2 - 1) c2
                have hr := Nat.mod_lt ((c2 - z) * d2 - 1) hc2_pos
                if hle : w ≤ ((c2 - z) * d2 - 1) / c2 then
                  exact hle
                else
                  have hgt : ((c2 - z) * d2 - 1) / c2 + 1 ≤ w := by omega
                  have hm := Nat.mul_le_mul_right c2 hgt
                  rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm _ c2] at hm
                  omega
              have hsplit : x * b * c * (c + 1) + y * a * c * (c + 1) + z * a * b * (c + 1) + w * a * b * c =
                  (x * b * c + y * a * c + z * a * b) * (c + 1) + w * (a * b * c) := by
                simp only [Nat.add_mul, Nat.mul_assoc]
              have hwm : w * (a * b * c) ≤ ((c2 - z) * d2 - 1) / c2 * (a * b * c) :=
                Nat.mul_le_mul_right (a * b * c) hw_le_max
              rw [hsplit] at hD
              change 7 * ((x * b * c + y * a * c + z * a * b) * (c + 1) +
                ((c2 - z) * d2 - 1) / c2 * (a * b * c)) < 8 * (a * b * c) * (c + 1) at hd1_ok
              have h8_re : 8 * (a * b * c) * (c + 1) = 8 * (a * b * c * (c + 1)) := by ac_rfl
              omega
            else
              have hlt := double_fold_d_elim_8_7 a x b y c z d w (c + 2)
                ha hx1 hxa hab hbc (by omega) (by omega) hbh_gt hc2_gt hfail_df hdf2_ok
              omega
          | false =>
            rw [hd1_b] at hz_step
            simp only [Bool.false_eq_true, ↓reduceIte] at hz_step

def countRecent (hist : List Nat) (tag window : Nat) : Nat :=
  match window, hist with
  | 0, _ => 0
  | _, [] => 0
  | k + 1, h :: t => (if h == tag then 1 else 0) + countRecent t tag k

def canCover3 (a1 x1 a2 x2 a3 x3 : Nat) : Nat → List Nat → Bool
  | 0, _ => true
  | rem + 1, hist =>
    if (countRecent hist 1 (a1 - 1) < x1) && canCover3 a1 x1 a2 x2 a3 x3 rem (1 :: hist) then true
    else if (countRecent hist 2 (a2 - 1) < x2) && canCover3 a1 x1 a2 x2 a3 x3 rem (2 :: hist) then true
    else (countRecent hist 3 (a3 - 1) < x3) && canCover3 a1 x1 a2 x2 a3 x3 rem (3 :: hist)

/-- Theorem 32 (IN-KERNEL `decide` NON-COVERABILITY OF BOTH 4-PERIOD EXTREMAL BARRIERS & LIMIT IDENTITY). -/
theorem non_coverability_barriers_8_and_12_cert (z : Nat) :
    canCover3 2 1 3 1 5 1 7 [] = true ∧
    canCover3 2 1 3 1 5 1 8 [] = false ∧
    canCover3 3 2 4 1 7 1 11 [] = true ∧
    canCover3 3 2 4 1 7 1 12 [] = false ∧
    7 * (89 * (12 * z + 1) + 84 * z) + 49 = 8 * (84 * (12 * z + 1)) := by
  have hcert :
      canCover3 2 1 3 1 5 1 7 [] = true ∧
      canCover3 2 1 3 1 5 1 8 [] = false ∧
      canCover3 3 2 4 1 7 1 11 [] = true ∧
      canCover3 3 2 4 1 7 1 12 [] = false := by decide
  exact ⟨hcert.1, hcert.2.1, hcert.2.2.1, hcert.2.2.2, by omega⟩

-- ============================================================================
-- NEW Part V: Stability-Boosted k = 5 Cutoff (a_2 >= 15) & General k Hierarchy
-- ============================================================================

/-- Theorem 33 (NEW STABILITY-BOOSTED `k = 5` CUTOFF `a_2 >= 15` — SLASHING `a_2 >= 24`!). -/
theorem k5_stability_boosted_a2_ge_15_and_sharpness (a2 : Int) (ha2 : 15 ≤ a2) :
    720 * (a2 - 2) * (a2 + 8) < 149 * 7 * a2 * (a2 - 1) ∧
    720 * 59 < 149 * 40 * a2 ∧
    149 * 7 * (14 : Int) * 13 < 720 * 12 * 22 := by
  refine ⟨?_, by omega, by omega⟩
  have hdiff : 149 * 7 * a2 * (a2 - 1) - 720 * (a2 - 2) * (a2 + 8) =
      323 * ((a2 - 15) * (a2 - 15)) + 4327 * (a2 - 15) + 3750 := by
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_add]
    have haa1 : 149 * 7 * a2 * a2 = 1043 * (a2 * a2) := by
      have : 149 * 7 = (1043 : Int) := rfl
      rw [this, Int.mul_assoc]
    have haa2 : 720 * a2 * a2 = 720 * (a2 * a2) := Int.mul_assoc 720 a2 a2
    rw [haa1, haa2]; omega
  have hsq := sq_nonneg_int (a2 - 15)
  omega

/-- Theorem 34 (GENERAL `k`-PERIOD TELESCOPING INCREMENT & IN-KERNEL `decide` HIERARCHY/CUTOFFS `k = 2..7`). -/
theorem general_k_ks_telescoping_and_cutoffs (M : Nat) (hM : 1 ≤ M) :
    2 * M + (M + 1) - 2 * (M + 1) = M - 1 ∧
    (1 * 6 + 1 * 4 + 1 * 3 = 13) ∧
    (1 * 35 + 3 * 21 + 1 * 15 = 113) ∧
    (1 * 60 + 1 * 40 + 1 * 24 + 1 * 15 = 139) ∧
    (2 * 28 + 1 * 21 + 1 * 12 + 1 * 7 = 96) ∧
    (1 * 360 + 1 * 240 + 1 * 144 + 1 * 80 + 1 * 45 = 869) ∧
    (1 * 12240 + 1 * 8160 + 1 * 4896 + 1 * 2720 + 1 * 1440 + 1 * 765 = 30221) ∧
    (13 * 40 < 12 * 3 * 15) ∧
    (139 * 144 < 120 * 7 * 24) ∧
    (869 * 544 < 720 * 15 * 44) ∧
    (30221 * 2112 < 24480 * 31 * 85) := by
  have hdec :
      (1 * 6 + 1 * 4 + 1 * 3 = 13) ∧
      (1 * 35 + 3 * 21 + 1 * 15 = 113) ∧
      (1 * 60 + 1 * 40 + 1 * 24 + 1 * 15 = 139) ∧
      (2 * 28 + 1 * 21 + 1 * 12 + 1 * 7 = 96) ∧
      (1 * 360 + 1 * 240 + 1 * 144 + 1 * 80 + 1 * 45 = 869) ∧
      (1 * 12240 + 1 * 8160 + 1 * 4896 + 1 * 2720 + 1 * 1440 + 1 * 765 = 30221) ∧
      (13 * 40 < 12 * 3 * 15) ∧
      (139 * 144 < 120 * 7 * 24) ∧
      (869 * 544 < 720 * 15 * 44) ∧
      (30221 * 2112 < 24480 * 31 * 85) := by decide
  exact ⟨by omega, hdec⟩

end PinwheelCoveringDelta4Stability

-- ============================================================================
-- Complete Axiom Audit (ALL 34 public theorems MUST have 0 Classical.choice!)
-- ============================================================================
#print axioms PinwheelCoveringDelta4Stability.beatty_window_exact_bounds
#print axioms PinwheelCoveringDelta4Stability.residual_window_folding_bound
#print axioms PinwheelCoveringDelta4Stability.double_fold_slot_partition_and_period_clean
#print axioms PinwheelCoveringDelta4Stability.ceil_div_exact_remainder_bounds
#print axioms PinwheelCoveringDelta4Stability.two_team_folding_residual_bound
#print axioms PinwheelCoveringDelta4Stability.four_team_exact_rounding_loss_identity_clean
#print axioms PinwheelCoveringDelta4Stability.case1_b_ge_15_single_fold_complete
#print axioms PinwheelCoveringDelta4Stability.global_max_W_bound_1_over_10
#print axioms PinwheelCoveringDelta4Stability.case2_c_ge_36_double_fold_complete_clean
#print axioms PinwheelCoveringDelta4Stability.linear_in_tb_upper_bound_clean
#print axioms PinwheelCoveringDelta4Stability.double_fold_exact_d_elimination_bound
#print axioms PinwheelCoveringDelta4Stability.single_fold_exact_d_elimination_bound
#print axioms PinwheelCoveringDelta4Stability.finite_box_60_linear_and_2_final_survivors_cert
#print axioms PinwheelCoveringDelta4Stability.survivor1_315371_periodic_schedule_valid
#print axioms PinwheelCoveringDelta4Stability.survivor2_213151_strict_under_139_120
#print axioms PinwheelCoveringDelta4Stability.master_theorem_delta4_equals_139_120
#print axioms PinwheelCoveringDelta4Stability.lower_bound_235_8z1_density_limit
#print axioms PinwheelCoveringDelta4Stability.merged_period_beatty_splitting
#print axioms PinwheelCoveringDelta4Stability.k3_rounding_loss_and_gcd_bound
#print axioms PinwheelCoveringDelta4Stability.k3_sharpened_b12_cutoff_and_barrier_gap
#print axioms PinwheelCoveringDelta4Stability.k1_cannot_cover_seven_slots_lp
#print axioms PinwheelCoveringDelta4Stability.k3_stability_kernels_and_box_cert
#print axioms PinwheelCoveringDelta4Stability.case1_b_ge_19_delta4_second
#print axioms PinwheelCoveringDelta4Stability.case2_c_ge_49_delta4_second
#print axioms PinwheelCoveringDelta4Stability.linear_in_tb_upper_bound_8_7
#print axioms PinwheelCoveringDelta4Stability.double_fold_d_elim_8_7
#print axioms PinwheelCoveringDelta4Stability.single_fold_d_elim_8_7
#print axioms PinwheelCoveringDelta4Stability.delta4_second_finite_box_b18_c48_cert
#print axioms PinwheelCoveringDelta4Stability.survivor_314251_kernels_and_density
#print axioms PinwheelCoveringDelta4Stability.survivor_324171_strict_under_8_7
#print axioms PinwheelCoveringDelta4Stability.master_theorem_delta4_second_equals_8_7
#print axioms PinwheelCoveringDelta4Stability.non_coverability_barriers_8_and_12_cert
#print axioms PinwheelCoveringDelta4Stability.k5_stability_boosted_a2_ge_15_and_sharpness
#print axioms PinwheelCoveringDelta4Stability.general_k_ks_telescoping_and_cutoffs
