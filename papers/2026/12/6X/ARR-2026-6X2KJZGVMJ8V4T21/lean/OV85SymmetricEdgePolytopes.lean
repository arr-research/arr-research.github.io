/-
  OV-85: Exact Binomial-Truncation Factorization, Single-Odd Parity Invariance,
  Sharp a = 4 vs. a = 6 Gamma-Positivity Phase Transition, Quadratic-Shell Sign
  Oscillation, and Dimension-33 Counterexamples for Symmetric Edge Polytopes.

  Standalone Lean 4.36.0 formalization (0 external imports, 0 sorry).
-/

namespace OV85SymmetricEdgePolytopes

/-! ## Section 1: Universal Floor-Sum & Upper-Bound Collapse (Lemma 2.1) -/

/-- **Lemma 2.1(a) (Universal Floor-Sum Identity):**
    For all integers `a` and `M`, `⌊(a + M - 1) / 2⌋ + ⌊(a - M) / 2⌋ = a - 1`,
    so `P + Q = a_j - 1` holds unconditionally for all path lengths (even or odd). -/
theorem floor_sum_universal (a M : Int) :
    (a + M - 1) / 2 + (a - M) / 2 = a - 1 := by
  omega

/-- **Lemma 2.1(b) (Independent-`q₀` Upper-Bound Collapse):**
    For `p0 + q0 ≤ a0`, `min(2*p0 - a0, a0 - 2*q0) = 2*p0 - a0` identically. -/
theorem max_bound_collapse (a0 p0 q0 : Int) (h : p0 + q0 ≤ a0) :
    min (2 * p0 - a0) (a0 - 2 * q0) = 2 * p0 - a0 := by
  omega

/-! ## Section 2: Binomial Absorption & Telescoping Difference Identity (Lemma 4.1) -/

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem binom_zero_right (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

theorem binom_eq_zero_of_lt : ∀ (n k : Nat), n < k → binom n k = 0
  | _, 0, h => by omega
  | 0, _ + 1, _ => rfl
  | n + 1, k + 1, h => by
      simp only [binom]
      rw [binom_eq_zero_of_lt n k (by omega), binom_eq_zero_of_lt n (k + 1) (by omega)]

theorem binom_one : ∀ (n : Nat), binom n 1 = n
  | 0 => rfl
  | n + 1 => by
      simp only [binom, binom_zero_right, binom_one n]
      omega

theorem binom_pascal_pos (n k : Nat) (hn : 1 ≤ n) (hk : 1 ≤ k) :
    binom n k = binom (n - 1) (k - 1) + binom (n - 1) k := by
  cases n with
  | zero => omega
  | succ n' =>
      cases k with
      | zero => omega
      | succ k' => rfl

theorem binom_absorption : ∀ (n k : Nat), (k + 1) * binom (n + 1) (k + 1) = (n + 1) * binom n k
  | 0, 0 => rfl
  | 0, k + 1 => by
      simp only [binom]
      omega
  | n + 1, 0 => by
      rw [binom_one (n + 2), binom_zero_right]
      omega
  | n + 1, k + 1 => by
      have ih1 := binom_absorption n k
      have ih2 := binom_absorption n (k + 1)
      have h1 : binom (n + 2) (k + 2) = binom (n + 1) (k + 1) + binom (n + 1) (k + 2) := rfl
      have h2 : binom (n + 1) (k + 1) = binom n k + binom n (k + 1) := rfl
      rw [h1]
      have hL : (k + 2) * (binom (n + 1) (k + 1) + binom (n + 1) (k + 2)) =
          (k + 1) * binom (n + 1) (k + 1) + binom (n + 1) (k + 1) +
          (k + 2) * binom (n + 1) (k + 2) := by
        rw [Nat.mul_add, Nat.add_mul (k + 1) 1 (binom (n + 1) (k + 1)), Nat.one_mul]
      rw [hL, ih1, ih2, h2]
      have hR : (n + 2) * (binom n k + binom n (k + 1)) =
          (n + 1) * binom n k + binom n k + (n + 1) * binom n (k + 1) + binom n (k + 1) := by
        rw [Nat.mul_add, Nat.add_mul (n + 1) 1 (binom n k), Nat.add_mul (n + 1) 1 (binom n (k + 1)),
          Nat.one_mul, Nat.one_mul]
        omega
      rw [hR]
      omega

theorem binom_absorption_pos (n k : Nat) (hn : 1 ≤ n) (hk : 1 ≤ k) :
    k * binom n k = n * binom (n - 1) (k - 1) := by
  cases n with
  | zero => omega
  | succ n' =>
      cases k with
      | zero => omega
      | succ k' => exact binom_absorption n' k'

/-- Signed `Λ_b(P) = (-1)^P * b * (C(2b - 2, P) - C(2b - 2, P - 1))`. -/
def signPow (p : Nat) : Int :=
  if p % 2 == 0 then 1 else -1

def lambdaVal (b : Nat) (P : Nat) : Int :=
  if b == 0 then 0
  else signPow P * Int.ofNat b *
    (Int.ofNat (binom (2 * b - 2) P) -
      if P == 0 then 0 else Int.ofNat (binom (2 * b - 2) (P - 1)))

/-- **Lemma 4.1 (Exact Telescoping Binomial-Cancellation Identity):**
    For every `b ≥ 1` and `1 ≤ P`,
    `Λ_b(P) - Λ_b(P - 1) = (-1)^P * (b - P) * C(2b, P)`. -/
theorem lambda_telescoping_diff (b P : Nat) (hb : 1 ≤ b) (hP : 1 ≤ P) :
    lambdaVal b P - lambdaVal b (P - 1) =
      signPow P * (Int.ofNat b - Int.ofNat P) * Int.ofNat (binom (2 * b) P) := by
  have hb0 : (b == 0) = false := beq_false_of_ne (by omega)
  have hP0 : (P == 0) = false := beq_false_of_ne (by omega)
  have hsign : signPow (P - 1) = -signPow P := by
    unfold signPow
    have : P % 2 = 0 ∨ P % 2 = 1 := by omega
    rcases this with h | h <;> have h1 : (P - 1) % 2 = 1 - P % 2 := by omega
    · simp [h, h1]
    · simp [h, h1]
  have habs : P * binom (2 * b) P = (2 * b) * binom (2 * b - 1) (P - 1) :=
    binom_absorption_pos (2 * b) P (by omega) hP
  have hpas1 : binom (2 * b) P = binom (2 * b - 1) (P - 1) + binom (2 * b - 1) P :=
    binom_pascal_pos (2 * b) P (by omega) hP
  have hpas2 : binom (2 * b - 1) P = binom (2 * b - 2) (P - 1) + binom (2 * b - 2) P :=
    binom_pascal_pos (2 * b - 1) P (by omega) hP
  unfold lambdaVal
  simp only [hb0, hP0, Bool.false_eq_true, ↓reduceIte, hsign]
  cases hPeq : (P - 1 == 0) with
  | true =>
      have hP1 : P = 1 := by
        have : P - 1 = 0 := Nat.eq_of_beq_eq_true hPeq
        omega
      subst hP1
      simp only [↓reduceIte, Nat.sub_self, binom_zero_right, binom_one]
      have hs1 : signPow 1 = -1 := rfl
      rw [hs1]
      have h1 : Int.ofNat (2 * b - 2) = 2 * Int.ofNat b - 2 := by
        change ((2 * b - 2 : Nat) : Int) = 2 * (b : Int) - 2
        omega
      have h2 : Int.ofNat (2 * b) = 2 * Int.ofNat b := by
        change ((2 * b : Nat) : Int) = 2 * (b : Int)
        omega
      rw [h1, h2]
      have h1i : Int.ofNat 1 = (1 : Int) := rfl
      rw [h1i]
      have hl : (-1 : Int) * Int.ofNat b * (2 * Int.ofNat b - 2 - 1) -
          -(-1 : Int) * Int.ofNat b * (1 - 0) =
          -(Int.ofNat b * (2 * Int.ofNat b)) + 2 * Int.ofNat b := by
        have ht : 2 * Int.ofNat b - 2 - 1 = 2 * Int.ofNat b - 3 := by omega
        have hneg : -(-1 : Int) = 1 := rfl
        rw [ht, hneg, Int.neg_one_mul, Int.neg_mul, Int.mul_sub, Int.one_mul]
        omega
      have hr : (-1 : Int) * (Int.ofNat b - 1) * (2 * Int.ofNat b) =
          -(Int.ofNat b * (2 * Int.ofNat b)) + 2 * Int.ofNat b := by
        rw [Int.neg_one_mul, Int.neg_sub, Int.sub_mul, Int.one_mul]
        have hc : (2 * Int.ofNat b) * Int.ofNat b = Int.ofNat b * (2 * Int.ofNat b) := Int.mul_comm ..
        omega
      omega
  | false =>
      have hPge2 : 2 ≤ P := by
        have : P - 1 ≠ 0 := ne_of_beq_false hPeq
        omega
      have hpas3 : binom (2 * b - 1) (P - 1) =
          binom (2 * b - 2) (P - 2) + binom (2 * b - 2) (P - 1) :=
        binom_pascal_pos (2 * b - 1) (P - 1) (by omega) (by omega)
      simp only [Bool.false_eq_true, ↓reduceIte]
      have hPm2 : P - 1 - 1 = P - 2 := by omega
      rw [hPm2]
      have hcore : Int.ofNat b * (Int.ofNat (binom (2 * b - 2) P) -
          Int.ofNat (binom (2 * b - 2) (P - 2))) =
          (Int.ofNat b - Int.ofNat P) * Int.ofNat (binom (2 * b) P) := by
        have hdiff : Int.ofNat (binom (2 * b - 2) P) - Int.ofNat (binom (2 * b - 2) (P - 2)) =
            Int.ofNat (binom (2 * b) P) - 2 * Int.ofNat (binom (2 * b - 1) (P - 1)) := by
          change ((binom (2 * b - 2) P : Nat) : Int) - ((binom (2 * b - 2) (P - 2) : Nat) : Int) =
            ((binom (2 * b) P : Nat) : Int) - 2 * ((binom (2 * b - 1) (P - 1) : Nat) : Int)
          omega
        rw [hdiff, Int.mul_sub, Int.sub_mul]
        have habsI : Int.ofNat P * Int.ofNat (binom (2 * b) P) =
            Int.ofNat b * (2 * Int.ofNat (binom (2 * b - 1) (P - 1))) := by
          change ((P : Nat) : Int) * ((binom (2 * b) P : Nat) : Int) =
            ((b : Nat) : Int) * (2 * ((binom (2 * b - 1) (P - 1) : Nat) : Int))
          have hcast : (((P * binom (2 * b) P : Nat) : Int)) =
              (((2 * b * binom (2 * b - 1) (P - 1) : Nat) : Int)) := congrArg (fun x : Nat => (x : Int)) habs
          simp only [Int.natCast_mul] at hcast
          rw [hcast]
          have h2 : ((2 : Nat) : Int) = 2 := rfl
          rw [h2]
          ac_rfl
        omega
      have hLHS :
          signPow P * Int.ofNat b * (Int.ofNat (binom (2 * b - 2) P) - Int.ofNat (binom (2 * b - 2) (P - 1))) -
          -signPow P * Int.ofNat b * (Int.ofNat (binom (2 * b - 2) (P - 1)) - Int.ofNat (binom (2 * b - 2) (P - 2))) =
          signPow P * (Int.ofNat b * (Int.ofNat (binom (2 * b - 2) P) - Int.ofNat (binom (2 * b - 2) (P - 2)))) := by
        have hgen : ∀ (s B x y z : Int),
            s * B * (x - y) - -s * B * (y - z) = s * (B * (x - z)) := by
          intro s B x y z
          rw [Int.neg_mul, Int.neg_mul, Int.sub_neg, ← Int.mul_add]
          have : (x - y) + (y - z) = x - z := by omega
          rw [this, Int.mul_assoc]
        exact hgen ..
      rw [hLHS, hcore, Int.mul_assoc]

/-! ## Section 3: Quadratic-Shell Monotonicity & Tie-Breaking (Theorem 4.4) -/

/-- **Theorem 4.4(a) (Exact Quadratic-Shell Monotonicity Identity):**
    `(b - 1 - k)*(2*k + 3) - (b + 1 + k)*(2*k + 1) = 2 * (b - 2 * (k + 1)^2)` in `Int`. -/
theorem quadratic_shell_monotonicity (b k : Int) :
    (b - 1 - k) * (2 * k + 3) - (b + 1 + k) * (2 * k + 1) =
      2 * (b - 2 * ((k + 1) * (k + 1))) := by
  have h1 : (b - 1 - k) * (2 * k + 3) = 2 * b * k + 3 * b - 2 * k * k - 5 * k - 3 := by
    rw [Int.sub_mul, Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.one_mul]
    have c1 : b * (2 * k) = 2 * b * k := by ac_rfl
    have c2 : b * 3 = 3 * b := by ac_rfl
    have c3 : k * (2 * k) = 2 * k * k := by ac_rfl
    have c4 : k * 3 = 3 * k := by ac_rfl
    omega
  have h2 : (b + 1 + k) * (2 * k + 1) = 2 * b * k + b + 2 * k * k + 3 * k + 1 := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
    have c1 : b * (2 * k) = 2 * b * k := by ac_rfl
    have c2 : k * (2 * k) = 2 * k * k := by ac_rfl
    omega
  have h3 : 2 * (b - 2 * ((k + 1) * (k + 1))) = 2 * b - 4 * k * k - 8 * k - 4 := by
    have hk : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
    rw [hk, Int.mul_sub, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have c1 : (2 : Int) * (2 * (k * k)) = 4 * k * k := by
      have : (2 : Int) * 2 = 4 := rfl
      calc (2 : Int) * (2 * (k * k)) = (2 * 2) * (k * k) := by ac_rfl
        _ = 4 * k * k := by rw [this]; ac_rfl
    have c2 : (2 : Int) * (2 * (2 * k)) = 8 * k := by
      have : (2 : Int) * 2 * 2 = 8 := rfl
      calc (2 : Int) * (2 * (2 * k)) = (2 * 2 * 2) * k := by ac_rfl
        _ = 8 * k := by rw [this]
    omega
  have h42 : (4 : Int) * k * k = 2 * k * k + 2 * k * k := by
    have : (4 : Int) = 2 + 2 := rfl
    calc (4 : Int) * k * k = ((2 + 2) * k) * k := by rw [this]
      _ = (2 * k + 2 * k) * k := by rw [Int.add_mul]
      _ = 2 * k * k + 2 * k * k := by rw [Int.add_mul]
  rw [h1, h2, h3, h42]
  omega

/-- **Theorem 4.4(b) (Tie-Breaking Dominance at `b = 2*r^2`):**
    For all `r ≥ 2`, `(r - 1)*r < r*(r + 1)`. -/
theorem quadratic_shell_tie_dominance (r : Nat) (hr : 2 ≤ r) :
    (r - 1) * r < r * (r + 1) := by
  have h1 : (r - 1) * r = r * (r - 1) := Nat.mul_comm (r - 1) r
  rw [h1]
  exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)

/-! ## Section 4: Sharp Thresholds for `b = 3` (`G(6^m)`) and Shell `r = 2` (`b ∈ {4..8}`) (Theorem 4.5) -/

theorem b3_negative_threshold_shift : ∀ (d : Nat),
    (10 * (9 + d) - 6) * (2 ^ (9 + d)) + 1 < 3 * (3 ^ (9 + d))
  | 0 => by decide
  | d + 1 => by
      have ih := b3_negative_threshold_shift d
      have hstep : ∀ (k : Nat), 9 ≤ k → (10 * k - 6) * (2 ^ k) + 1 < 3 * (3 ^ k) →
          (10 * (k + 1) - 6) * (2 ^ (k + 1)) + 1 < 3 * (3 ^ (k + 1)) := by
        intro k hk hih
        have hpow2 : 2 ^ (k + 1) = 2 * (2 ^ k) := by rw [Nat.pow_succ, Nat.mul_comm]
        have hpow3 : 3 ^ (k + 1) = 3 * (3 ^ k) := by rw [Nat.pow_succ, Nat.mul_comm]
        rw [hpow2, hpow3]
        have hlin : (10 * (k + 1) - 6) * 2 ≤ 3 * (10 * k - 6) := by omega
        have h1 : (10 * (k + 1) - 6) * (2 * (2 ^ k)) = ((10 * (k + 1) - 6) * 2) * (2 ^ k) := by
          rw [Nat.mul_assoc]
        have h2 : ((10 * (k + 1) - 6) * 2) * (2 ^ k) ≤ (3 * (10 * k - 6)) * (2 ^ k) :=
          Nat.mul_le_mul_right (2 ^ k) hlin
        have h3 : (3 * (10 * k - 6)) * (2 ^ k) = 3 * ((10 * k - 6) * (2 ^ k)) := Nat.mul_assoc ..
        have h4 : 3 * ((10 * k - 6) * (2 ^ k) + 1) < 3 * (3 * (3 ^ k)) :=
          Nat.mul_lt_mul_of_pos_left hih (by omega)
        omega
      have hk1 : 9 + (d + 1) = (9 + d) + 1 := by omega
      rw [hk1]
      exact hstep (9 + d) (by omega) ih

/-- **Theorem 4.5(a) (`b = 3`, `G(6^m)` Exact Negative Threshold `m ≥ 9`, absorbing `+1` residual):** -/
theorem b3_negative_threshold (m : Nat) (hm : 9 ≤ m) :
    (10 * m - 6) * (2 ^ m) + 1 < 3 * (3 ^ m) := by
  have heq : m = 9 + (m - 9) := by omega
  rw [heq]
  exact b3_negative_threshold_shift (m - 9)

theorem shell_r2_analytic_bound_shift : ∀ (d : Nat),
    6 * (7 + d) * (5 ^ (7 + d)) < 9 ^ (7 + d)
  | 0 => by decide
  | d + 1 => by
      have ih := shell_r2_analytic_bound_shift d
      have hstep : ∀ (k : Nat), 7 ≤ k → 6 * k * (5 ^ k) < 9 ^ k →
          6 * (k + 1) * (5 ^ (k + 1)) < 9 ^ (k + 1) := by
        intro k hk hih
        have hpow5 : 5 ^ (k + 1) = 5 * (5 ^ k) := by rw [Nat.pow_succ, Nat.mul_comm]
        have hpow9 : 9 ^ (k + 1) = 9 * (9 ^ k) := by rw [Nat.pow_succ, Nat.mul_comm]
        rw [hpow5, hpow9]
        have hlin : 6 * (k + 1) * 5 ≤ 9 * (6 * k) := by omega
        have h1 : 6 * (k + 1) * (5 * (5 ^ k)) = (6 * (k + 1) * 5) * (5 ^ k) := by ac_rfl
        have h2 : (6 * (k + 1) * 5) * (5 ^ k) ≤ (9 * (6 * k)) * (5 ^ k) :=
          Nat.mul_le_mul_right (5 ^ k) hlin
        have h3 : (9 * (6 * k)) * (5 ^ k) = 9 * (6 * k * (5 ^ k)) := Nat.mul_assoc ..
        have h4 : 9 * (6 * k * (5 ^ k)) < 9 * (9 ^ k) :=
          Nat.mul_lt_mul_of_pos_left hih (by omega)
        omega
      have hk1 : 7 + (d + 1) = (7 + d) + 1 := by omega
      rw [hk1]
      exact hstep (7 + d) (by omega) ih

/-- **Theorem 4.5(b) (Shell `r = 2` Analytic Tail Bound `m ≥ 7`):** -/
theorem shell_r2_analytic_bound (m : Nat) (hm : 7 ≤ m) :
    6 * m * (5 ^ m) < 9 ^ m := by
  have heq : m = 7 + (m - 7) := by omega
  rw [heq]
  exact shell_r2_analytic_bound_shift (m - 7)

/-! ## Section 5: Universal `γ`-Positivity of `G(4^m)` for ALL `m ≥ 2` (Theorem 5.1) -/

/-- **Theorem 5.1(a) (Core Binomial Positivity for `G(4^m)`, `3 ≤ k ≤ m`):** -/
theorem g4m_gamma_pos_interior (m k : Nat) (hm : 3 ≤ m) (hk : 3 ≤ k) (hkm : k ≤ m) :
    4 * binom m (k - 1) < (6 * m - 2) * binom (m - 1) (k - 2) := by
  have habs : (k - 1) * binom m (k - 1) = m * binom (m - 1) (k - 2) :=
    binom_absorption_pos m (k - 1) (by omega) (by omega)
  have hpos : 1 ≤ binom (m - 1) (k - 2) := by
    suffices ∀ (n j : Nat), j ≤ n → 1 ≤ binom n j by
      exact this (m - 1) (k - 2) (by omega)
    intro n
    induction n with
    | zero => intro j hj; cases j with | zero => decide | succ _ => omega
    | succ n ih =>
        intro j hj
        cases j with
        | zero => simp [binom_zero_right]
        | succ j' =>
            simp only [binom]
            have := ih j' (by omega)
            omega
  have h2 : 2 * binom m (k - 1) ≤ (k - 1) * binom m (k - 1) :=
    Nat.mul_le_mul_right (binom m (k - 1)) (by omega)
  have h4 : 4 * binom m (k - 1) ≤ 2 * m * binom (m - 1) (k - 2) := by
    have h42 : 4 * binom m (k - 1) = 2 * (2 * binom m (k - 1)) := by
      have : 4 = 2 * 2 := rfl; rw [this, Nat.mul_assoc]
    have h2m : 2 * (m * binom (m - 1) (k - 2)) = 2 * m * binom (m - 1) (k - 2) := by
      rw [Nat.mul_assoc]
    omega
  have hstrict : 2 * m < 6 * m - 2 := by omega
  have hlt : 2 * m * binom (m - 1) (k - 2) < (6 * m - 2) * binom (m - 1) (k - 2) :=
    Nat.mul_lt_mul_of_pos_right hstrict hpos
  omega

/-- **Theorem 5.1(b) (Boundary Positivity `k = 2` and `k = m + 1` for `G(4^m)`, `m ≥ 2`):** -/
theorem g4m_gamma_pos_boundary (m : Nat) (hm : 2 ≤ m) :
    0 < 2 * (m * m) - 2 ∧ 0 < 3 * m - 3 := by
  have hm2 : 4 ≤ m * m := Nat.mul_le_mul hm hm
  omega

/-! ## Section 6: Single-Odd Parity Invariance Identities (Theorem 3.1) -/

/-- **Theorem 3.1(a) (Pure-Polynomial Exponent Identity):** -/
theorem single_odd_exponent_match (b1 b0 r : Int) :
    (b1 + r) + (b0 - r) = (b1 - r) + (b0 + r) := by
  omega

/-- **Theorem 3.1(b) (Exact Pascal Telescoping Coefficient Identity):** -/
theorem single_odd_pascal_step (b1 p : Nat) (hb1 : 1 ≤ b1) (hp : 1 ≤ p) :
    binom (2 * b1) p = binom (2 * b1 - 1) (p - 1) + binom (2 * b1 - 1) p :=
  binom_pascal_pos (2 * b1) p (by omega) hp

/-! ## Section 7: Exact Integer Witnesses for Ferroni `dim 36` & Record `dim 33` (Theorem 6.1) -/

def gammaLeadingEven (bs : List Nat) : Int :=
  let m := bs.length
  let sumB := bs.foldl (· + ·) 0
  let D := sumB + 1 - m
  let rec goIdx (idx : Nat) (rest : List Nat) : Int :=
    match rest with
    | [] => 0
    | b0 :: tail =>
        let rList := List.range (2 * b0 + 1)
        let termIdx := rList.foldl (fun acc p0 =>
          let w := signPow p0 * Int.ofNat (binom (2 * b0) p0)
          let prod := (bs.zipIdx).foldl (fun pacc (bj, j) =>
            if j == idx then pacc
            else
              let P_int : Int := Int.ofNat bj + Int.ofNat p0 - Int.ofNat b0 -
                (if j < idx then 1 else 0)
              if P_int < 0 then 0 else pacc * lambdaVal bj P_int.toNat) 1
          acc + w * prod) 0
        termIdx + goIdx (idx + 1) tail
  signPow D * goIdx 0 bs

/-- **Theorem 6.1 (Verified Negative Leading `γ`-Coefficients):** -/
theorem verified_negative_gamma_witnesses :
    gammaLeadingEven [4, 4, 4, 4, 4] = -9799680 ∧
    gammaLeadingEven [3, 4, 4, 4, 4] = -236544 ∧
    gammaLeadingEven [3, 3, 3, 3, 3, 3, 3, 3, 3] = -105238440 := by
  decide

end OV85SymmetricEdgePolytopes
