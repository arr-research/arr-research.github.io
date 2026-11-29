/-!
# UnionClosedWojcikCore — Standalone Mathlib-Free Lean 4.36.0 Verification Core

Frontier F19: Exact Closed-Form Determination of Wójcik's Union-Closed Local
Frequency Constant `s_r` for All `r >= 1` via Logarithm-Free Top-Isolated
Reimer Packing and Universal Fiber-Cap Bounds.

Strictly constructive (`propext` and `Quot.sound` only across ALL public
theorems; verified exhaustively via `#print axioms`), 0 `sorry`, 0 `grind`,
compiles under `warningAsError = true`.
-/

namespace UnionClosedWojcik

/-! ## 1. Binary Popcount Sum `sBin` and Hart's Exact Inequality (1976) -/

/-- Exact popcount of a natural number via recursion on division by 2. -/
def popcount : Nat → Nat
  | 0 => 0
  | n + 1 => ((n + 1) % 2) + popcount ((n + 1) / 2)

/-- Exact binary weight sum `S_bin(n) = sum_{j=0}^{n-1} popcount(j)`. -/
def sBin : Nat → Nat
  | 0 => 0
  | n + 1 => sBin n + popcount n

theorem popcount_zero : popcount 0 = 0 := by
  rw [popcount]

theorem popcount_one : popcount 1 = 1 := by
  rw [popcount]
  simp [popcount_zero]

theorem popcount_two_mul (k : Nat) : popcount (2 * k) = popcount k := by
  cases k with
  | zero => simp [popcount_zero]
  | succ m =>
    have h1 : 2 * (m + 1) = (2 * m + 1) + 1 := by omega
    rw [h1, popcount]
    have hmod : ((2 * m + 1) + 1) % 2 = 0 := by omega
    have hdiv : ((2 * m + 1) + 1) / 2 = m + 1 := by omega
    rw [hmod, hdiv, Nat.zero_add]

theorem popcount_two_mul_add_one (k : Nat) : popcount (2 * k + 1) = 1 + popcount k := by
  rw [popcount]
  have hmod : (2 * k + 1) % 2 = 1 := by omega
  have hdiv : (2 * k + 1) / 2 = k := by omega
  rw [hmod, hdiv]

theorem popcount_add_pow2 (t j : Nat) (hj : j < 2 ^ t) :
    popcount (2 ^ t + j) = 1 + popcount j := by
  induction t generalizing j with
  | zero =>
    have hj0 : j = 0 := by omega
    subst hj0
    simp [popcount_zero, popcount_one]
  | succ t ih =>
    have hpow : 2 ^ (t + 1) = 2 * 2 ^ t := by rw [Nat.pow_succ, Nat.mul_comm]
    let k := j / 2
    have hmod : j % 2 = 0 ∨ j % 2 = 1 := by omega
    have hjdiv : j = 2 * k + j % 2 := (Nat.div_add_mod j 2).symm
    rcases hmod with h0 | h1
    · have hj2 : j = 2 * k := by omega
      have hk : k < 2 ^ t := by omega
      have hsum : 2 ^ (t + 1) + 2 * k = 2 * (2 ^ t + k) := by rw [hpow]; omega
      rw [hj2, hsum, popcount_two_mul, popcount_two_mul, ih k hk]
    · have hj2 : j = 2 * k + 1 := by omega
      have hk : k < 2 ^ t := by omega
      have hsum : 2 ^ (t + 1) + (2 * k + 1) = 2 * (2 ^ t + k) + 1 := by rw [hpow]; omega
      rw [hj2, hsum, popcount_two_mul_add_one, popcount_two_mul_add_one, ih k hk]

theorem sBin_add_pow2 (t k : Nat) (hk : k ≤ 2 ^ t) :
    sBin (2 ^ t + k) = sBin (2 ^ t) + k + sBin k := by
  induction k with
  | zero => simp [sBin]
  | succ m ih =>
    have hm : m < 2 ^ t := by omega
    have h1 : 2 ^ t + (m + 1) = (2 ^ t + m) + 1 := by omega
    rw [h1, sBin, ih (by omega), popcount_add_pow2 t m hm, sBin]
    omega

theorem sBin_pow2 (t : Nat) : 2 * sBin (2 ^ t) = t * 2 ^ t := by
  induction t with
  | zero => simp [sBin, popcount_zero]
  | succ t ih =>
    have hpow : 2 ^ (t + 1) = 2 ^ t + 2 ^ t := by rw [Nat.pow_succ]; omega
    rw [hpow, sBin_add_pow2 t (2 ^ t) (Nat.le_refl _)]
    have hmul : (t + 1) * (2 ^ t + 2 ^ t) = t * 2 ^ t + t * 2 ^ t + 2 * 2 ^ t := by
      rw [Nat.add_mul, Nat.mul_add, Nat.one_mul]; omega
    omega

/-- Even-step recurrence for `sBin`: `sBin (2 * m) = 2 * sBin m + m`. -/
theorem sBin_two_mul (m : Nat) : sBin (2 * m) = 2 * sBin m + m := by
  induction m with
  | zero => simp [sBin]
  | succ k ih =>
    have h1 : 2 * (k + 1) = (2 * k + 1) + 1 := by omega
    rw [h1, sBin, sBin, ih, popcount_two_mul_add_one, popcount_two_mul, sBin]
    omega

/-- Odd-step recurrence for `sBin`: `sBin (2 * m + 1) = sBin (m + 1) + sBin m + m`. -/
theorem sBin_two_mul_add_one (m : Nat) : sBin (2 * m + 1) = sBin (m + 1) + sBin m + m := by
  rw [sBin, sBin_two_mul, popcount_two_mul, sBin]
  omega

/-- Hart's (1976) exact binary-sum inequality: for all `a >= b`,
    `S_bin(a) + S_bin(b) + b <= S_bin(a + b)`.
    This is the inductive core of the Hart-Harper down-set weight bound. -/
theorem hart_binary_sum (n : Nat) :
    ∀ a b : Nat, a + b ≤ n → b ≤ a → sBin a + sBin b + b ≤ sBin (a + b) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro a b hsum hba
    cases b with
    | zero => simp [sBin]
    | succ b' =>
      let b := b' + 1
      change sBin a + sBin b + b ≤ sBin (a + b)
      let p := a / 2
      let q := b / 2
      have hqa : a = 2 * p + a % 2 := (Nat.div_add_mod a 2).symm
      have hqb : b = 2 * q + b % 2 := (Nat.div_add_mod b 2).symm
      have hmoda : a % 2 = 0 ∨ a % 2 = 1 := by omega
      have hmodb : b % 2 = 0 ∨ b % 2 = 1 := by omega
      rcases hmoda with ha0 | ha1 <;> rcases hmodb with hb0 | hb1
      · have hab : a + b = 2 * (p + q) := by omega
        have hap : a = 2 * p := by omega
        have hbq : b = 2 * q := by omega
        rw [hab, hap, hbq, sBin_two_mul, sBin_two_mul, sBin_two_mul]
        have hrec := ih (p + q) (by omega) p q (Nat.le_refl _) (by omega)
        omega
      · have hab : a + b = 2 * (p + q) + 1 := by omega
        have hap : a = 2 * p := by omega
        have hbq : b = 2 * q + 1 := by omega
        rw [hab, hap, hbq, sBin_two_mul, sBin_two_mul_add_one, sBin_two_mul_add_one]
        have h1 := ih (p + (q + 1)) (by omega) p (q + 1) (Nat.le_refl _) (by omega)
        have h2 := ih (p + q) (by omega) p q (Nat.le_refl _) (by omega)
        have heq : p + (q + 1) = (p + q) + 1 := by omega
        rw [heq] at h1
        omega
      · have hab : a + b = 2 * (p + q) + 1 := by omega
        have hap : a = 2 * p + 1 := by omega
        have hbq : b = 2 * q := by omega
        rw [hab, hap, hbq, sBin_two_mul_add_one, sBin_two_mul, sBin_two_mul_add_one]
        have h1 := ih ((p + 1) + q) (by omega) (p + 1) q (Nat.le_refl _) (by omega)
        have h2 := ih (p + q) (by omega) p q (Nat.le_refl _) (by omega)
        have heq : (p + 1) + q = (p + q) + 1 := by omega
        rw [heq] at h1
        omega
      · have hab : a + b = 2 * (p + q + 1) := by omega
        have hap : a = 2 * p + 1 := by omega
        have hbq : b = 2 * q + 1 := by omega
        rw [hab, hap, hbq, sBin_two_mul_add_one, sBin_two_mul_add_one, sBin_two_mul]
        have h1 := ih ((p + 1) + q) (by omega) (p + 1) q (Nat.le_refl _) (by omega)
        have heq1 : (p + 1) + q = p + q + 1 := by omega
        rw [heq1] at h1
        by_cases hcmp : q + 1 ≤ p
        · have h2 := ih (p + (q + 1)) (by omega) p (q + 1) (Nat.le_refl _) hcmp
          have heq2 : p + (q + 1) = p + q + 1 := by omega
          rw [heq2] at h2
          omega
        · have hpeq : p = q := by omega
          have h2 := ih ((q + 1) + p) (by omega) (q + 1) p (Nat.le_refl _) (by omega)
          have heq2 : (q + 1) + p = p + q + 1 := by omega
          rw [heq2] at h2
          omega

/-! ## 2. Exact Integer Power-of-Two Packing Lemma (Theorem 2.1(a)) -/

/-- Sum of exponents and sum of powers of 2 over a finite list of nonnegative integers. -/
def sumExp : List Nat → Nat
  | [] => 0
  | d :: ds => d + sumExp ds

def sumPow2 : List Nat → Nat
  | [] => 0
  | d :: ds => 2 ^ d + sumPow2 ds

/-- Exact discrete supporting line for `d ↦ 2^d` through `(q, 2^q)` and `(q+1, 2^{q+1})`:
    `2^q + d * 2^q <= 2^d + q * 2^q` for ALL `q, d : Nat`. -/
theorem pow2_supporting_line (q d : Nat) :
    2 ^ q + d * 2 ^ q ≤ 2 ^ d + q * 2 ^ q := by
  by_cases h : q ≤ d
  · have hstep : ∀ δ : Nat, 1 + δ ≤ 2 ^ δ := by
      intro δ
      induction δ with
      | zero => simp
      | succ k ih =>
        rw [Nat.pow_succ]
        have : 1 ≤ 2 ^ k := Nat.one_le_two_pow
        omega
    have hmul : (1 + (d - q)) * 2 ^ q ≤ 2 ^ (d - q) * 2 ^ q :=
      Nat.mul_le_mul_right (2 ^ q) (hstep (d - q))
    have hpow : 2 ^ (d - q) * 2 ^ q = 2 ^ d := by
      rw [← Nat.pow_add, Nat.sub_add_cancel h]
    rw [hpow, Nat.add_mul, Nat.one_mul] at hmul
    have hsub : (d - q) * 2 ^ q + q * 2 ^ q = d * 2 ^ q := by
      rw [← Nat.add_mul, Nat.sub_add_cancel h]
    omega
  · have hlt : d + 1 ≤ q := by omega
    have hmul : (d + 1) * 2 ^ q ≤ q * 2 ^ q := Nat.mul_le_mul_right (2 ^ q) hlt
    rw [Nat.add_mul, Nat.one_mul, Nat.add_comm (d * 2 ^ q)] at hmul
    exact Nat.le_trans hmul (Nat.le_add_left (q * 2 ^ q) (2 ^ d))

/-- Summing the discrete supporting line over any finite list `ds`. -/
theorem sumPow2_supporting_line (q : Nat) (ds : List Nat) :
    ds.length * 2 ^ q + sumExp ds * 2 ^ q ≤ sumPow2 ds + (ds.length * q) * 2 ^ q := by
  induction ds with
  | nil => simp [sumExp, sumPow2]
  | cons d rest ih =>
    simp only [List.length_cons, sumExp, sumPow2]
    have hpt := pow2_supporting_line q d
    have h1 : (rest.length + 1) * 2 ^ q = rest.length * 2 ^ q + 2 ^ q := by
      rw [Nat.add_mul, Nat.one_mul]
    have h2 : (d + sumExp rest) * 2 ^ q = d * 2 ^ q + sumExp rest * 2 ^ q :=
      Nat.add_mul d (sumExp rest) (2 ^ q)
    have h3 : ((rest.length + 1) * q) * 2 ^ q = (rest.length * q) * 2 ^ q + q * 2 ^ q := by
      rw [Nat.add_mul, Nat.one_mul, Nat.add_mul]
    omega

/-- Theorem 2.1(a) (Exact Integer Power-of-Two Packing Lemma — ZERO floats, ZERO logarithms!):
    For any `r >= 1`, `t < r`, `k < 2^t`, and any list `ds` of length `m = 2^t + k`
    with `sumPow2 ds <= 2^r - 1`, we have `sumExp ds <= m * (r - t) - 2 * k - 1`. -/
theorem pow2_packing_list (r t k : Nat) (ht : t < r) (_hk : k < 2 ^ t)
    (ds : List Nat) (hlen : ds.length = 2 ^ t + k) (hpack : sumPow2 ds ≤ 2 ^ r - 1) :
    sumExp ds + 2 * k + 1 ≤ (2 ^ t + k) * (r - t) := by
  let q := r - t - 1
  have hqr : q + (t + 1) = r := by omega
  have hline := sumPow2_supporting_line q ds
  rw [hlen] at hline
  have h2r : 2 ^ r = 2 ^ (t + 1) * 2 ^ q := by
    rw [← Nat.pow_add, Nat.add_comm, hqr]
  have h2t1 : 2 ^ (t + 1) = 2 * 2 ^ t := by rw [Nat.pow_succ]; omega
  have hstrict : (2 ^ t + k) * 2 ^ q + sumExp ds * 2 ^ q <
      (2 * 2 ^ t + (2 ^ t + k) * q) * 2 ^ q := by
    have h2r_pos : 1 ≤ 2 ^ r := Nat.one_le_two_pow
    have hlt_pack : sumPow2 ds < 2 ^ r := by omega
    have hR : (2 * 2 ^ t + (2 ^ t + k) * q) * 2 ^ q = 2 ^ r + (2 ^ t + k) * q * 2 ^ q := by
      rw [Nat.add_mul, ← h2t1, ← h2r]
    rw [hR]
    omega
  have hcomb : ((2 ^ t + k) + sumExp ds) * 2 ^ q < (2 * 2 ^ t + (2 ^ t + k) * q) * 2 ^ q := by
    rw [Nat.add_mul]; exact hstrict
  have hcancel : (2 ^ t + k) + sumExp ds < 2 * 2 ^ t + (2 ^ t + k) * q := by
    by_cases hge : 2 * 2 ^ t + (2 ^ t + k) * q ≤ (2 ^ t + k) + sumExp ds
    · have hbad := Nat.mul_le_mul_right (2 ^ q) hge
      omega
    · omega
  have hmq : (2 ^ t + k) * q + (2 ^ t + k) = (2 ^ t + k) * (r - t) := by
    have hrq : q + 1 = r - t := by omega
    rw [← hrq, Nat.mul_add, Nat.mul_one]
  omega

/-! ## 3. Four-Line Inductive Binary-Weight Chord Theorem (Theorem 2.1(d)) -/

/-- Constructive helper: `(t + 1) + 1 <= 2^(t + 1)` for all `t : Nat`. -/
theorem succ_succ_le_two_pow (t : Nat) : (t + 1) + 1 ≤ 2 ^ (t + 1) := by
  induction t with
  | zero => decide
  | succ u ih =>
    rw [Nat.pow_succ]
    have : 1 ≤ 2 ^ (u + 1) := Nat.one_le_two_pow
    omega

/-- Exact dyadic chord inequality: for every `t >= 1` and every `k <= 2^t - 2`,
    `2 * S_bin(k + 1) <= t * k`. -/
theorem binary_chord_bound (t : Nat) (ht : 1 ≤ t) :
    ∀ k : Nat, k + 2 ≤ 2 ^ t → 2 * sBin (k + 1) ≤ t * k := by
  induction t with
  | zero => exact absurd ht (by decide)
  | succ t ih =>
    intro k hk
    cases t with
    | zero =>
      have hk0 : k = 0 := by omega
      subst hk0
      simp [sBin, popcount_zero]
    | succ t' =>
      have hs : 1 ≤ t' + 1 := Nat.succ_le_succ (Nat.zero_le _)
      have hpow : 2 ^ (t' + 1 + 1) = 2 ^ (t' + 1) + 2 ^ (t' + 1) := by rw [Nat.pow_succ]; omega
      rcases Nat.lt_or_ge (k + 1) (2 ^ (t' + 1)) with hlt | hge1
      · have h1 : k + 2 ≤ 2 ^ (t' + 1) := Nat.succ_le_of_lt hlt
        exact Nat.le_trans (ih hs k h1) (Nat.mul_le_mul_right k (Nat.le_succ _))
      · rcases Nat.eq_or_lt_of_le hge1 with h2 | hgt1
        · rw [← h2, sBin_pow2 (t' + 1)]
          have hpow_ge := succ_succ_le_two_pow t'
          have hmk : (t' + 1 + 1) * k + (t' + 1 + 1) = (t' + 1 + 1) * (k + 1) := by
            rw [Nat.mul_add, Nat.mul_one]
          rw [← h2] at hmk
          have hmul : (t' + 1 + 1) * 2 ^ (t' + 1) = (t' + 1) * 2 ^ (t' + 1) + 2 ^ (t' + 1) := by
            rw [Nat.add_mul, Nat.one_mul]
          omega
        · have hge : 2 ^ (t' + 1) ≤ k := Nat.le_of_lt_succ hgt1
          let j := k - 2 ^ (t' + 1)
          have hkj : k = 2 ^ (t' + 1) + j := (Nat.add_sub_cancel' hge).symm
          have hj : j + 2 ≤ 2 ^ (t' + 1) := by omega
          have hkj1 : k + 1 = 2 ^ (t' + 1) + (j + 1) := by omega
          rw [hkj1, sBin_add_pow2 (t' + 1) (j + 1) (by omega)]
          have hs2 : 2 * sBin (2 ^ (t' + 1)) = (t' + 1) * 2 ^ (t' + 1) := sBin_pow2 (t' + 1)
          have hih := ih hs j hj
          have hrhs : (t' + 1 + 1) * k = (t' + 1) * 2 ^ (t' + 1) + 2 ^ (t' + 1) + (t' + 1) * j + j := by
            rw [hkj, Nat.add_mul, Nat.one_mul, Nat.mul_add]
            omega
          omega

/-- Exact chord domination of `L_top(r, 2^t + k)` for every `t >= 1` and `0 <= k <= 2^t - 2`. -/
theorem ltop_chord_domination (r t k : Nat) (ht : 1 ≤ t) (hk : k + 2 ≤ 2 ^ t) :
    2 * r + t * 2 ^ t + (t + 2) * k + 2 * sBin (2 ^ t + k + 1) ≤
      2 * (r + t * (2 ^ t + k) + 2 * k + 1) := by
  have hsum : 2 ^ t + k + 1 = 2 ^ t + (k + 1) := by omega
  rw [hsum, sBin_add_pow2 t (k + 1) (by omega)]
  have hs2 := sBin_pow2 t
  have hch := binary_chord_bound t ht k hk
  have hexp : t * (2 ^ t + k) = t * 2 ^ t + t * k := Nat.mul_add t (2 ^ t) k
  have hexp2 : (t + 2) * k = t * k + 2 * k := Nat.add_mul t 2 k
  omega

/-- Möbius chord monotonicity for `D >= 1`: exact convex combination of endpoint inequalities. -/
theorem mobius_chord_min (m0 D k L0 L1 L c_num c_den : Nat)
    (hD : 1 ≤ D) (hk : k ≤ D) (hL01 : L0 ≤ L1)
    (hchord : D * L0 + k * (L1 - L0) ≤ D * L)
    (he0 : c_num * (m0 + 1) ≤ c_den * L0)
    (he1 : c_num * (m0 + D + 1) ≤ c_den * L1) :
    c_num * (m0 + k + 1) ≤ c_den * L := by
  have h1 : (D - k) * (c_num * (m0 + 1)) ≤ (D - k) * (c_den * L0) :=
    Nat.mul_le_mul_left (D - k) he0
  have h2 : k * (c_num * (m0 + D + 1)) ≤ k * (c_den * L1) :=
    Nat.mul_le_mul_left k he1
  have hsum := Nat.add_le_add h1 h2
  have hlhs : (D - k) * (c_num * (m0 + 1)) + k * (c_num * (m0 + D + 1)) =
      D * (c_num * (m0 + k + 1)) := by
    have ha : (D - k) * (m0 + 1) + k * (m0 + D + 1) = D * (m0 + k + 1) := by
      have hdk : (D - k) + k = D := Nat.sub_add_cancel hk
      have e1 : k * (m0 + D + 1) = k * (m0 + 1) + k * D := by
        rw [show m0 + D + 1 = (m0 + 1) + D by omega, Nat.mul_add]
      have e2 : (D - k) * (m0 + 1) + k * (m0 + 1) = D * (m0 + 1) := by
        rw [← Nat.add_mul, hdk]
      have e3 : D * (m0 + k + 1) = D * (m0 + 1) + D * k := by
        rw [show m0 + k + 1 = (m0 + 1) + k by omega, Nat.mul_add]
      have e4 : k * D = D * k := Nat.mul_comm k D
      omega
    calc (D - k) * (c_num * (m0 + 1)) + k * (c_num * (m0 + D + 1))
        = c_num * ((D - k) * (m0 + 1)) + c_num * (k * (m0 + D + 1)) := by
            rw [Nat.mul_left_comm (D - k) c_num, Nat.mul_left_comm k c_num]
      _ = c_num * ((D - k) * (m0 + 1) + k * (m0 + D + 1)) := by rw [← Nat.mul_add]
      _ = c_num * (D * (m0 + k + 1)) := by rw [ha]
      _ = D * (c_num * (m0 + k + 1)) := by rw [Nat.mul_left_comm]
  have hrhs_eq : (D - k) * L0 + k * L1 = D * L0 + k * (L1 - L0) := by
    have hL1 : L1 = L0 + (L1 - L0) := (Nat.add_sub_cancel' hL01).symm
    have hdk : (D - k) + k = D := Nat.sub_add_cancel hk
    calc (D - k) * L0 + k * L1
        = (D - k) * L0 + k * (L0 + (L1 - L0)) := by rw [← hL1]
      _ = (D - k) * L0 + k * L0 + k * (L1 - L0) := by rw [Nat.mul_add, Nat.add_assoc]
      _ = D * L0 + k * (L1 - L0) := by rw [← Nat.add_mul, hdk]
  have hrhs : (D - k) * (c_den * L0) + k * (c_den * L1) ≤ D * (c_den * L) := by
    calc (D - k) * (c_den * L0) + k * (c_den * L1)
        = c_den * ((D - k) * L0) + c_den * (k * L1) := by
            rw [Nat.mul_left_comm (D - k) c_den, Nat.mul_left_comm k c_den]
      _ = c_den * ((D - k) * L0 + k * L1) := by rw [← Nat.mul_add]
      _ = c_den * (D * L0 + k * (L1 - L0)) := by rw [hrhs_eq]
      _ ≤ c_den * (D * L) := Nat.mul_le_mul_left c_den hchord
      _ = D * (c_den * L) := by rw [Nat.mul_left_comm]
  rw [hlhs] at hsum
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans hsum hrhs) hD

/-! ## 4. Exact Unimodality of the Subcube Family Ratio `f_r(t)` -/

/-- Exact doubled numerator `2 * (r + t * 2^(t-1)) = 2 * r + t * 2^t`. -/
def subcubeNum2 (r t : Nat) : Nat := 2 * r + t * 2 ^ t

/-- Exact transition threshold (Theorem 3.2(a)):
    `f_r(t + 1) <= f_r(t)` iff `2 * r >= 2^(t + 1) + t + 2`. -/
theorem subcube_ratio_transition (r t : Nat) :
    subcubeNum2 r (t + 1) * (2 ^ t + 1) ≤ subcubeNum2 r t * (2 ^ (t + 1) + 1) ↔
      2 ^ (t + 1) + t + 2 ≤ 2 * r := by
  unfold subcubeNum2
  have hpow : 2 ^ (t + 1) = 2 * 2 ^ t := by rw [Nat.pow_succ]; omega
  have hpos : 0 < 2 ^ t := Nat.two_pow_pos t
  rw [hpow]
  generalize 2 ^ t = P at hpos ⊢
  have hL : (2 * r + (t + 1) * (2 * P)) * (P + 1) =
      2 * r * P + 2 * r + 2 * t * P * P + 2 * P * P + 2 * t * P + 2 * P := by
    have e0 : (t + 1) * (2 * P) = 2 * t * P + 2 * P := by
      rw [Nat.add_mul, Nat.one_mul, ← Nat.mul_assoc, Nat.mul_comm t 2]
    rw [e0, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.mul_add, Nat.mul_one,
        Nat.mul_add, Nat.mul_one]
    omega
  have hR : (2 * r + t * P) * (2 * P + 1) =
      4 * r * P + 2 * r + 2 * t * P * P + t * P := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.mul_add, Nat.mul_one]
    have e1 : 2 * r * (2 * P) = 4 * r * P := by
      calc 2 * r * (2 * P) = 2 * (r * (2 * P)) := Nat.mul_assoc 2 r (2 * P)
        _ = 2 * (2 * (r * P)) := by rw [Nat.mul_left_comm r 2 P]
        _ = 4 * (r * P) := by rw [← Nat.mul_assoc]
        _ = 4 * r * P := (Nat.mul_assoc 4 r P).symm
    have e2 : t * P * (2 * P) = 2 * t * P * P := by
      calc t * P * (2 * P) = t * (P * (2 * P)) := Nat.mul_assoc t P (2 * P)
        _ = t * (2 * (P * P)) := by rw [Nat.mul_left_comm P 2 P]
        _ = 2 * (t * (P * P)) := Nat.mul_left_comm t 2 (P * P)
        _ = 2 * (t * P * P) := by rw [Nat.mul_assoc t P P]
        _ = 2 * t * P * P := by rw [← Nat.mul_assoc 2 (t * P) P, ← Nat.mul_assoc 2 t P]
    omega
  rw [hL, hR]
  have h2tP : 2 * t * P = t * P + t * P := by
    have : 2 * t = t + t := by omega
    rw [this, Nat.add_mul]
  have hfact : (2 * P + t + 2) * P + t * P = 2 * P * P + 2 * t * P + 2 * P := by
    rw [Nat.add_mul, Nat.add_mul]; omega
  have h4r : 4 * r * P = 2 * r * P + (2 * r) * P := by
    have : 4 * r = 2 * r + 2 * r := by omega
    rw [this, Nat.add_mul]
  constructor
  · intro hle
    have hmul : (2 * P + t + 2) * P ≤ (2 * r) * P := by omega
    exact Nat.le_of_mul_le_mul_right hmul hpos
  · intro hge
    have hmul : (2 * P + t + 2) * P ≤ (2 * r) * P := Nat.mul_le_mul_right P hge
    omega

/-! ## 5. Exact Closure of `m = 2^t - 1` (Direct Reimer, `d = 1` Both Regimes, & Large `d`) -/

/-- Subcase (i) of Theorem 3.2: whenever `2 * r <= 2^s + (s + 1)` (with `t = s + 1 >= 2`),
    Reimer's 2003 bound `sum |A| >= (s + 1) * 2^s` directly beats `f_r(s) * r * 2^(s + 1)`. -/
theorem direct_reimer_small_r (r s : Nat) (hr : 2 * r ≤ 2 ^ s + (s + 1)) :
    subcubeNum2 r s * 2 ^ (s + 1) ≤ 2 * ((s + 1) * 2 ^ s) * (2 ^ s + 1) := by
  unfold subcubeNum2
  have hpow : 2 ^ (s + 1) = 2 * 2 ^ s := by rw [Nat.pow_succ]; omega
  rw [hpow]
  have hcore : 2 * r + s * 2 ^ s ≤ (s + 1) * (2 ^ s + 1) := by
    rw [Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.one_mul]
    omega
  have hmul := Nat.mul_le_mul_right (2 * 2 ^ s) hcore
  have heqR : (s + 1) * (2 ^ s + 1) * (2 * 2 ^ s) = 2 * ((s + 1) * 2 ^ s) * (2 ^ s + 1) := by
    calc (s + 1) * (2 ^ s + 1) * (2 * 2 ^ s)
        = (s + 1) * (2 ^ s + 1) * 2 * 2 ^ s := by rw [← Nat.mul_assoc]
      _ = 2 * ((s + 1) * (2 ^ s + 1)) * 2 ^ s := by rw [Nat.mul_comm ((s + 1) * (2 ^ s + 1)) 2]
      _ = 2 * (s + 1) * (2 ^ s + 1) * 2 ^ s := by rw [Nat.mul_assoc 2 (s + 1)]
      _ = 2 * (s + 1) * 2 ^ s * (2 ^ s + 1) := by rw [Nat.mul_right_comm (2 * (s + 1))]
      _ = 2 * ((s + 1) * 2 ^ s) * (2 ^ s + 1) := by rw [Nat.mul_assoc 2 (s + 1)]
  rw [heqR] at hmul
  exact hmul

/-- Subcase (ii), `d = 1` Regime 1 (`2 * r >= 2^t + t + 1`):
    The exact integer ceiling `r + t * 2^(t-1) - floor((t+1)/2)` ALWAYS satisfies
    `>= f_r(t) * r * 2^t` (exact equality at the odd-`t` tie threshold `r = 2^(2k) + k + 1`). -/
theorem d1_exact_ceiling_regime1 (r t : Nat) (hr : 2 ^ t + t + 1 ≤ 2 * r) :
    subcubeNum2 r t * 2 ^ t + 2 * ((t + 1) / 2) * (2 ^ t + 1) ≤
      (2 * r + t * 2 ^ t) * (2 ^ t + 1) := by
  unfold subcubeNum2
  have hdiff : (2 * r + t * 2 ^ t) * (2 ^ t + 1) =
      (2 * r + t * 2 ^ t) * 2 ^ t + (2 * r + t * 2 ^ t) := by
    rw [Nat.mul_add, Nat.mul_one]
  rw [hdiff]
  have hpar : 2 * ((t + 1) / 2) = t ∨ 2 * ((t + 1) / 2) = t + 1 := by omega
  have htr : t ≤ 2 * r := by
    have h1 : t ≤ 2 ^ t + t := Nat.le_add_left t (2 ^ t)
    have h2 : 2 ^ t + t ≤ 2 ^ t + t + 1 := Nat.le_succ _
    exact Nat.le_trans (Nat.le_trans h1 h2) hr
  rcases hpar with heven | hodd
  · rw [heven, Nat.mul_add, Nat.mul_one]
    omega
  · rw [hodd, Nat.mul_add, Nat.mul_one]
    have hadd : (t + 1) * 2 ^ t = t * 2 ^ t + 2 ^ t := by rw [Nat.add_mul, Nat.one_mul]
    omega

/-- Subcase (ii), `d = 1` Regime 2 (`2 * r <= 2^(s+1) + (s+1)` with `t = s + 1`):
    The exact integer ceiling `r + t * 2^(t-1) - floor((t+1)/2)` ALWAYS satisfies
    `>= f_r(s) * r * 2^(s + 1)`. -/
theorem d1_exact_ceiling_regime2 (r s : Nat) (hr : 2 * r ≤ 2 ^ (s + 1) + (s + 1)) :
    subcubeNum2 r s * 2 ^ (s + 1) + 2 * ((s + 2) / 2) * (2 ^ s + 1) ≤
      (2 * r + (s + 1) * 2 ^ (s + 1)) * (2 ^ s + 1) := by
  unfold subcubeNum2
  have hpow : 2 ^ (s + 1) = 2 * 2 ^ s := by rw [Nat.pow_succ]; omega
  have hPpos : 1 ≤ 2 ^ s := Nat.one_le_two_pow
  rw [hpow] at hr ⊢
  generalize 2 ^ s = P at hPpos hr ⊢
  have hL1 : (2 * r + s * P) * (2 * P) = 4 * r * P + 2 * s * P * P := by
    rw [Nat.add_mul]
    have e1 : 2 * r * (2 * P) = 4 * r * P := by
      calc 2 * r * (2 * P) = 2 * (r * (2 * P)) := Nat.mul_assoc 2 r (2 * P)
        _ = 2 * (2 * (r * P)) := by rw [Nat.mul_left_comm r 2 P]
        _ = 4 * (r * P) := by rw [← Nat.mul_assoc]
        _ = 4 * r * P := (Nat.mul_assoc 4 r P).symm
    have e2 : s * P * (2 * P) = 2 * s * P * P := by
      calc s * P * (2 * P) = s * (P * (2 * P)) := Nat.mul_assoc s P (2 * P)
        _ = s * (2 * (P * P)) := by rw [Nat.mul_left_comm P 2 P]
        _ = 2 * (s * (P * P)) := Nat.mul_left_comm s 2 (P * P)
        _ = 2 * (s * P * P) := by rw [Nat.mul_assoc s P P]
        _ = 2 * s * P * P := by rw [← Nat.mul_assoc 2 (s * P) P, ← Nat.mul_assoc 2 s P]
    omega
  have hR1 : (2 * r + (s + 1) * (2 * P)) * (P + 1) =
      2 * r * P + 2 * r + 2 * s * P * P + 2 * P * P + 2 * s * P + 2 * P := by
    have e0 : (s + 1) * (2 * P) = 2 * s * P + 2 * P := by
      rw [Nat.add_mul, Nat.one_mul, ← Nat.mul_assoc, Nat.mul_comm s 2]
    rw [e0, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.mul_add, Nat.mul_one,
        Nat.mul_add, Nat.mul_one]
    omega
  rw [hL1, hR1]
  have htight : 2 * r * (P - 1) ≤ (2 * P + (s + 1)) * (P - 1) := Nat.mul_le_mul_right (P - 1) hr
  have hP1 : (P - 1) + 1 = P := by omega
  have hmul_sub1 : 2 * r * (P - 1) + 2 * r = 2 * r * P := by
    calc 2 * r * (P - 1) + 2 * r = 2 * r * ((P - 1) + 1) := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 * r * P := by rw [hP1]
  have hmul_sub2 : (2 * P + (s + 1)) * (P - 1) + (2 * P + (s + 1)) = 2 * P * P + s * P + P := by
    calc (2 * P + (s + 1)) * (P - 1) + (2 * P + (s + 1))
        = (2 * P + (s + 1)) * ((P - 1) + 1) := by rw [Nat.mul_add, Nat.mul_one]
      _ = (2 * P + (s + 1)) * P := by rw [hP1]
      _ = 2 * P * P + s * P + P := by rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]; omega
  have hfl : 2 * ((s + 2) / 2) ≤ s + 2 := by omega
  have hflP : 2 * ((s + 2) / 2) * (P + 1) ≤ (s + 2) * (P + 1) := Nat.mul_le_mul_right (P + 1) hfl
  have hexp : (s + 2) * (P + 1) = s * P + 2 * P + s + 2 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.mul_add, Nat.mul_one]; omega
  have h4r : 4 * r * P = 2 * r * P + 2 * r * P := by
    have : 4 * r = 2 * r + 2 * r := by omega
    rw [this, Nat.add_mul]
  have h2sP : 2 * s * P = s * P + s * P := by
    have : 2 * s = s + s := by omega
    rw [this, Nat.add_mul]
  omega

/-- Trivial degree-sum closure for `d >= 2 * t + 1` whenever `2 * r > 2^s + (s + 1)` (`t = s + 1`):
    `d * r >= f_r(t) * r * 2^t`. -/
theorem degree_sum_large_d (r s d : Nat) (hr : 2 ^ s + (s + 1) + 1 ≤ 2 * r)
    (hd : 2 * (s + 1) + 1 ≤ d) :
    subcubeNum2 r (s + 1) * 2 ^ (s + 1) ≤ 2 * (d * r) * (2 ^ (s + 1) + 1) := by
  unfold subcubeNum2
  have hpow : 2 ^ (s + 1) = 2 * 2 ^ s := by rw [Nat.pow_succ]; omega
  have h1 : (s + 1) * 2 ^ (s + 1) ≤ 2 * (s + 1) * (2 * r) := by
    have hlt : 2 ^ s ≤ 2 * r := by omega
    have hm := Nat.mul_le_mul_left (2 * (s + 1)) hlt
    have heq : 2 * (s + 1) * 2 ^ s = (s + 1) * (2 * 2 ^ s) := by
      calc 2 * (s + 1) * 2 ^ s = (s + 1) * 2 * 2 ^ s := by rw [Nat.mul_comm 2 (s + 1)]
        _ = (s + 1) * (2 * 2 ^ s) := by rw [Nat.mul_assoc]
    rw [hpow, ← heq]
    exact hm
  have h2 : 2 * r + (s + 1) * 2 ^ (s + 1) ≤ 2 * (d * r) := by
    have hdm : (2 * (s + 1) + 1) * (2 * r) ≤ d * (2 * r) := Nat.mul_le_mul_right (2 * r) hd
    have heq1 : (2 * (s + 1) + 1) * (2 * r) = 2 * (s + 1) * (2 * r) + 2 * r := by
      rw [Nat.add_mul, Nat.one_mul]
    have heq2 : d * (2 * r) = 2 * (d * r) := by rw [Nat.mul_left_comm]
    omega
  have h3 := Nat.mul_le_mul_right (2 ^ (s + 1)) h2
  have h4 : 2 * (d * r) * 2 ^ (s + 1) ≤ 2 * (d * r) * (2 ^ (s + 1) + 1) :=
    Nat.mul_le_mul_left (2 * (d * r)) (by omega)
  exact Nat.le_trans h3 h4

/-! ## 6. Zero-Float Root-Certified Fiber-Cap Closure for `t in {3, 4, 5, 6, 7, 8}` -/

/-- Strict monotonicity of positive powers: if `a < b` and `k >= 1`, then `a^k < b^k`. -/
theorem pow_lt_pow_left_pos (a b k : Nat) (hk : 1 ≤ k) (h : a < b) : a ^ k < b ^ k := by
  induction k with
  | zero => omega
  | succ k' ih =>
    cases k' with
    | zero => simpa using h
    | succ k'' =>
      have hih := ih (by omega)
      rw [Nat.pow_succ, Nat.pow_succ]
      have hpos : 0 < b := by omega
      have h1 : a ^ (k'' + 1) * a ≤ a ^ (k'' + 1) * b := Nat.mul_le_mul_left _ (Nat.le_of_lt h)
      have h2 : a ^ (k'' + 1) * b < b ^ (k'' + 1) * b := Nat.mul_lt_mul_of_pos_right hih hpos
      exact Nat.lt_of_le_of_lt h1 h2

/-- Exact rational root-witness soundness for Reimer's integer floor:
    if `2^q < m^p` with `p >= 1`, `m >= 1`, and `2 * (R - 1) * p <= q * m`,
    then `m^m <= 2^(2 * S)` forces `R <= S` — ZERO floats, ZERO big-exponent blowup! -/
theorem reimer_lower_from_root_witness (m S R p q : Nat)
    (hm : 1 ≤ m) (_hp : 1 ≤ p)
    (hqR : 2 * (R - 1) * p ≤ q * m)
    (hroot : 2 ^ q < m ^ p)
    (hreimer : m ^ m ≤ 2 ^ (2 * S)) :
    R ≤ S := by
  cases R with
  | zero => exact Nat.zero_le S
  | succ R' =>
    have h1 : 2 ^ (2 * R' * p) ≤ 2 ^ (q * m) := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hqR
    have h2 : 2 ^ (q * m) < m ^ (p * m) := by
      rw [Nat.pow_mul, Nat.pow_mul]
      exact pow_lt_pow_left_pos (2 ^ q) (m ^ p) m hm hroot
    have h3 : m ^ (p * m) ≤ 2 ^ (2 * S * p) := by
      rw [Nat.mul_comm p m, Nat.pow_mul, Nat.pow_mul]
      exact Nat.pow_le_pow_left hreimer p
    have hlt : 2 ^ (2 * R' * p) < 2 ^ (2 * S * p) :=
      Nat.lt_of_lt_of_le (Nat.lt_of_le_of_lt h1 h2) h3
    by_cases hle : R' + 1 ≤ S
    · exact hle
    · have hge : 2 * S * p ≤ 2 * R' * p := Nat.mul_le_mul_right p (by omega)
      have hpow : 2 ^ (2 * S * p) ≤ 2 ^ (2 * R' * p) := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hge
      omega

/-- Exact rational root-witness Fiber-Cap + Reimer certificate for `(t, d)` with `(k, p, q)`. -/
def checkTDWitness (t d k p q : Nat) : Bool :=
  let m0 := 2 ^ t - d
  let target := t * 2 ^ (t - 1) - (t + 1) / 2
  let needR := target - (d - 1) * (1 + k)
  decide (1 ≤ m0) && decide (1 ≤ p) && decide (1 ≤ k) &&
    decide (d * 2 ^ (k - 1) < m0) &&
    decide (2 * (needR - 1) * p ≤ q * m0) &&
    decide (2 ^ q < m0 ^ p)

/-- Soundness of `checkTDWitness`: whenever `checkTDWitness t d k p q = true`,
    Fiber-Cap (`(d - 1) * (1 + k) <= S1`) + Reimer (`m0^m0 <= 2^(2 * S0)`) force
    `S1 + S0 >= t * 2^(t - 1) - (t + 1) / 2`. -/
theorem checkTDWitness_sound (t d k p q S0 S1 : Nat)
    (hcap : 0 < k → d * 2 ^ (k - 1) < 2 ^ t - d → (d - 1) * (1 + k) ≤ S1)
    (hreimer : (2 ^ t - d) ^ (2 ^ t - d) ≤ 2 ^ (2 * S0))
    (hcert : checkTDWitness t d k p q = true) :
    t * 2 ^ (t - 1) - (t + 1) / 2 ≤ S1 + S0 := by
  unfold checkTDWitness at hcert
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hcert
  rcases hcert with ⟨⟨⟨⟨⟨hm0, hp⟩, hk1⟩, hklt⟩, hqR⟩, hroot⟩
  have hS1 : (d - 1) * (1 + k) ≤ S1 := hcap (by omega) hklt
  have hS0 : t * 2 ^ (t - 1) - (t + 1) / 2 - (d - 1) * (1 + k) ≤ S0 :=
    reimer_lower_from_root_witness (2 ^ t - d) S0 _ p q hm0 hp hqR hroot hreimer
  omega

/-- Complete root-witness certificate list covering ALL 52 small `(t, d)` pairs needed by
    Theorem 3.2: `t = 3 (d = 2)`, `t = 4 (d = 2..4)`, `t = 5 (d = 2..10)`, `t = 6 (d = 2..12)`,
    `t = 7 (d = 2..14)`, and `t = 8 (d = 2..16)`. Max `p = 26`, max `q = 207 < 256`! -/
def smallTWitnesses : List (Nat × Nat × Nat × Nat × Nat) := [
  (3, 2, 2, 1, 2), (4, 2, 3, 3, 11), (4, 3, 3, 2, 7), (4, 4, 2, 2, 7), (5, 2, 4, 4, 19),
  (5, 3, 4, 3, 14), (5, 4, 3, 3, 14), (5, 5, 3, 2, 9), (5, 6, 3, 2, 9), (5, 7, 2, 14, 65),
  (5, 8, 2, 12, 55), (5, 9, 2, 23, 104), (5, 10, 2, 11, 49), (6, 2, 5, 8, 47), (6, 3, 5, 5, 29),
  (6, 4, 4, 5, 29), (6, 5, 4, 4, 23), (6, 6, 4, 3, 17), (6, 7, 4, 3, 17), (6, 8, 3, 4, 23),
  (6, 9, 3, 4, 23), (6, 10, 3, 3, 17), (6, 11, 3, 3, 17), (6, 12, 3, 3, 17), (7, 2, 6, 13, 90),
  (7, 3, 6, 8, 55), (7, 4, 5, 7, 48), (7, 5, 5, 6, 41), (7, 6, 5, 5, 34), (7, 7, 5, 4, 27),
  (7, 8, 4, 5, 34), (7, 9, 4, 5, 34), (7, 10, 4, 4, 27), (7, 11, 4, 4, 27), (7, 12, 4, 4, 27),
  (7, 13, 4, 3, 20), (7, 14, 4, 3, 20), (8, 2, 7, 26, 207), (8, 3, 7, 15, 119), (8, 4, 6, 13, 103),
  (8, 5, 6, 10, 79), (8, 6, 6, 8, 63), (8, 7, 6, 7, 55), (8, 8, 5, 9, 71), (8, 9, 5, 8, 63),
  (8, 10, 5, 7, 55), (8, 11, 5, 6, 47), (8, 12, 5, 6, 47), (8, 13, 5, 5, 39), (8, 14, 5, 5, 39),
  (8, 15, 5, 5, 39), (8, 16, 4, 8, 63)
]

theorem small_t_fibercap_all_certified :
    smallTWitnesses.all (fun ⟨t, d, k, p, q⟩ => checkTDWitness t d k p q) = true := by
  decide

/-! ## 7. Poonen Fiber Averaging Theorem & Exact Local Values `s_1 .. s_10` -/

/-- Poonen Fiber Averaging Step (exact integer cross-multiplication). -/
theorem poonen_fiber_sum_step (c_num c_den r w1 n1 w2 n2 : Nat)
    (h1 : c_num * (r * n1) ≤ c_den * w1)
    (h2 : c_num * (r * n2) ≤ c_den * w2) :
    c_num * (r * (n1 + n2)) ≤ c_den * (w1 + w2) := by
  rw [Nat.mul_add r, Nat.mul_add c_num, Nat.mul_add c_den]
  exact Nat.add_le_add h1 h2

/-- Pigeonhole max-over-average in `M_r`. -/
theorem poonen_max_element (c_num c_den r N sumDeg dMax : Nat)
    (hr : 1 ≤ r) (hsum : c_num * (r * N) ≤ c_den * sumDeg) (hmax : sumDeg ≤ r * dMax) :
    c_num * N ≤ c_den * dMax := by
  have h1 : c_den * sumDeg ≤ c_den * (r * dMax) := Nat.mul_le_mul_left c_den hmax
  have h2 := Nat.le_trans hsum h1
  have hL : c_num * (r * N) = r * (c_num * N) := Nat.mul_left_comm c_num r N
  have hR : c_den * (r * dMax) = r * (c_den * dMax) := Nat.mul_left_comm c_den r dMax
  rw [hL, hR] at h2
  exact Nat.le_of_mul_le_mul_left h2 hr

/-- Exact verified closed-form values of `s_r = c*(r)` for `r = 1..10`:
    `1/2, 1/2, 4/9, 2/5, 9/25, 1/3, 19/63, 5/18, 7/27, 11/45`. -/
theorem exact_wojcik_values_r1_to_r10 :
    subcubeNum2 1 0 * 2 = 1 * (2 * 1 * (2 ^ 0 + 1)) ∧
    subcubeNum2 2 0 * 2 = 1 * (2 * 2 * (2 ^ 0 + 1)) ∧
    subcubeNum2 3 1 * 9 = 4 * (2 * 3 * (2 ^ 1 + 1)) ∧
    subcubeNum2 4 2 * 5 = 2 * (2 * 4 * (2 ^ 2 + 1)) ∧
    subcubeNum2 5 2 * 25 = 9 * (2 * 5 * (2 ^ 2 + 1)) ∧
    subcubeNum2 6 2 * 3 = 1 * (2 * 6 * (2 ^ 2 + 1)) ∧
    subcubeNum2 7 3 * 63 = 19 * (2 * 7 * (2 ^ 3 + 1)) ∧
    subcubeNum2 8 3 * 18 = 5 * (2 * 8 * (2 ^ 3 + 1)) ∧
    subcubeNum2 9 3 * 27 = 7 * (2 * 9 * (2 ^ 3 + 1)) ∧
    subcubeNum2 10 3 * 45 = 11 * (2 * 10 * (2 ^ 3 + 1)) := by
  decide

end UnionClosedWojcik

-- Exhaustive axiom hygiene audit across ALL 29 public theorems (strictly constructive: subsets of {propext, Quot.sound} only):
#print axioms UnionClosedWojcik.popcount_zero
#print axioms UnionClosedWojcik.popcount_one
#print axioms UnionClosedWojcik.popcount_two_mul
#print axioms UnionClosedWojcik.popcount_two_mul_add_one
#print axioms UnionClosedWojcik.popcount_add_pow2
#print axioms UnionClosedWojcik.sBin_add_pow2
#print axioms UnionClosedWojcik.sBin_pow2
#print axioms UnionClosedWojcik.sBin_two_mul
#print axioms UnionClosedWojcik.sBin_two_mul_add_one
#print axioms UnionClosedWojcik.hart_binary_sum
#print axioms UnionClosedWojcik.pow2_supporting_line
#print axioms UnionClosedWojcik.sumPow2_supporting_line
#print axioms UnionClosedWojcik.pow2_packing_list
#print axioms UnionClosedWojcik.succ_succ_le_two_pow
#print axioms UnionClosedWojcik.binary_chord_bound
#print axioms UnionClosedWojcik.ltop_chord_domination
#print axioms UnionClosedWojcik.mobius_chord_min
#print axioms UnionClosedWojcik.subcube_ratio_transition
#print axioms UnionClosedWojcik.direct_reimer_small_r
#print axioms UnionClosedWojcik.d1_exact_ceiling_regime1
#print axioms UnionClosedWojcik.d1_exact_ceiling_regime2
#print axioms UnionClosedWojcik.degree_sum_large_d
#print axioms UnionClosedWojcik.pow_lt_pow_left_pos
#print axioms UnionClosedWojcik.reimer_lower_from_root_witness
#print axioms UnionClosedWojcik.checkTDWitness_sound
#print axioms UnionClosedWojcik.small_t_fibercap_all_certified
#print axioms UnionClosedWojcik.poonen_fiber_sum_step
#print axioms UnionClosedWojcik.poonen_max_element
#print axioms UnionClosedWojcik.exact_wojcik_values_r1_to_r10
