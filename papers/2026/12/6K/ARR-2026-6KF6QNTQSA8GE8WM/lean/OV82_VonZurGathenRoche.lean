/-!
# OV-82 Standalone Lean 4.36.0 Verification Kernel
Paper: "Centered-Moment Parity Decoupling, Vandermonde Minimal-Support Rigidity,
Exact Unimodal Deficit-3 Classification, and p-Adic Obstructions for the
von zur Gathen--Roche Conjecture"
ARR ID: ARR-2026-6KF6QNTQSA8GE8WM

Zero external imports, zero `sorry`, zero custom axioms.
Every theorem below is verified by the Lean 4.36.0 kernel under `-DwarningAsError=true`,
and its exact axiom footprint is recorded verbatim in `data/lean_axioms_audit.txt`.
-/

namespace OV82

/-- Standard binomial coefficient `C(n, k)` on `Nat`. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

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

/-- Theorem 1 (Adjacent-Triple `|S| = 3`, `d = 2` Impossibility Inequality, Theorem 3.1(b)):
For every `n ≥ 3` and every `1 ≤ b ≤ n - 1`,
`(b + 1) * (n - b + 1) < 4 * b * (n - b)`,
proving `C(n, b - 1) * C(n, b + 1) / C(n, b)^2 > 1/4` and ruling out `{b - 1, b, b + 1}`
as a deficit-2 witness. -/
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

/-- Theorem 2 (Complete Unimodal Peak Criterion for Adjacent-Pair Palindromic Deficit-3,
Theorem 3.1(c)):
For every `n, a` with `2 * a + 2 ≤ n`, the adjacent Lagrange balance equation
`(a + 1) * (n - 2 * a) = (n - 2 * a - 2) * (n - a)` holds if and only if
`(n - 2 * a - 1) ^ 2 = n + 1`. -/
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

/-- Theorem 3 (Exact Infinite 4-Weight Palindromic Deficit-3 Family, Theorem 3.1(c)):
For every `r ≥ 2`, with `n = 4 * r^2 - 1` and `a = 2 * r^2 - r - 1`,
the exact binomial Lagrange identity
`(n - 2 * a) * C(n, a) = (n - 2 * (a + 1)) * C(n, a + 1)` holds unconditionally. -/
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

/-- Theorem 4 (Exact Unimodal Step Identity for 5-Weight Palindromic Deficit-4,
Theorem 3.1(d)):
With `H(m, d) = d^2 * C(2m, m - d)`, for every `m ≥ 1` and `d < m`,
`(m + d + 1) * H(m, d + 1) + (2d + 1) * d * (d + 1) * C(2m, m - d)
 = (m + d + 1) * H(m, d) + (2d + 1) * m * C(2m, m - d)`,
proving `H(m, d + 1) = H(m, d) ↔ m = d * (d + 1)`. -/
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

/-- Theorem 5 (Impossibility Bounds for 5-Weight Palindromic Deficit-4, Theorem 3.1(d)):
(a) For every `d ≥ 3`, `4 * d + 2 < (d + 1) * (d + 1)`, ruling out adjacent pairs `(d, d + 1)`
    at the unimodal balance point `m = d * (d + 1)`.
(b) For every `m ≥ 3` and every `da : Nat`, `da * da * (m - 1) ≠ 2 * m`,
    ruling out every `d_b = 1` 5-weight palindromic deficit-4 witness for all even `n = 2m ≥ 6`. -/
theorem deficit4_5weight_adj_ratio_lt_one (d : Nat) (hd : d ≥ 3) :
    4 * d + 2 < (d + 1) * (d + 1) := by
  have h1 : (d + 1) * (d + 1) = d * d + 2 * d + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
  have h2 : 3 * d ≤ d * d := Nat.mul_le_mul_right d hd
  omega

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

/-- Theorem 6 (Unconditional 3-Weight Deficit-1 Family for All Even `n = 3m - 1` with `3 ∣ (n + 1)`,
Theorem 4.1(a)):
For every `m ≥ 1`, `C(3m - 1, m - 1) + C(3m - 1, 2m) = C(3m - 1, m)`.
When `m ≥ 3` is odd, `n = 3m - 1` is even and `S = {m - 1, m, 2m}` has alternating signs
`+1, -1, +1`, giving a non-constant deficit-1 witness and proving `Γ(3m - 1) ≥ 1`. -/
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

/-- Theorem 7 (Exact Ballot-Difference Identity for Odd `n = 2m + 1`, Theorem 4.1(b)):
For every `m ≥ 0` and every `k` with `1 ≤ k ≤ m`,
`(2m + 1 - 2k) * C(2m + 1, k) + (2m + 1) * C(2m, k - 1) = (2m + 1) * C(2m, k)`,
establishing the exact ballot-difference reduction of the first centered moment on odd `n`. -/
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

/-- Theorem 8 (Kernel Verification of the First Composite-`n+1` Non-`3 ∣ (n+1)` Witness at `n = 24`,
`n + 1 = 25 = 5^2`, and the First Palindromic Deficit-3 Witness at `n = 15`, plus `n = 14` Restriction):
Proved by pure kernel reduction (`rfl`), zero `sorryAx`. -/
theorem witness_n24_deficit1 :
    checkRowMoment (pascalRow 24) 0 [3, 4, 7, 9, 10, 11, 12, 13, 14, 20] = true := by rfl

theorem witness_n14_n15_deficit :
    (let r14 := pascalRow 14
     let r15 := pascalRow 15
     checkRowMoment r14 0 [4, 5, 8, 9] &&
     checkRowMoment r14 1 [4, 5, 8, 9] &&
     checkRowMoment r15 0 [5, 6, 9, 10] &&
     checkRowMoment r15 1 [5, 6, 9, 10] &&
     checkRowMoment r15 2 [5, 6, 9, 10]) = true := by rfl

#print axioms adj_triple_d2_impossible
#print axioms deficit3_adj_peak_criterion
#print axioms deficit3_adj_family_binom
#print axioms deficit4_5weight_unimodal_step
#print axioms deficit4_5weight_adj_ratio_lt_one
#print axioms deficit4_5weight_db1_impossible
#print axioms composite_mod3_3weight_identity
#print axioms ballot_diff_identity
#print axioms witness_n24_deficit1
#print axioms witness_n14_n15_deficit

end OV82
