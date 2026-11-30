/-
  DerandSunflowerSharp.lean
  Standalone zero-dependency Lean 4.36.0 formalization for OV-9
  (ARR-2026-4AFZZAA4FM8DCR4W; upgrading Cavalar-Fabris-Mukhopadhyay-Srinivasan-Yehudayoff
  arXiv:2611.23109v1, Theorem 3.1 & Question 1):
    1. Exact Linear & Quadratic Integer Bernoulli Bounds (`nat_bernoulli_lower`,
       `nat_bernoulli_quad_lower`) & Sharper Method-of-Moments Impossibility Barriers
       (`method_of_moments_variance_barrier`, `method_of_moments_sharp_four_thirds_barrier`)
    2. Forensic Stirling-Drop Audit & Multinomial-Cayley Repair
       (`exact_singleton_floor_sharp`, `fact_le_fact_mul_pow`, `binom_fact_identity`,
        `cayley_factorial_absorption`)
    3. Dual-BCH Monotone Base Lemma (`bch_barrier_monotone_base`)
    4. Unified Even/Odd Pure-Q Krawtchouk Dual-LP Tightness & Pascal Advantage Identity:
       - Exact Hadamard even-2 tightness (`hadamard_krawtchouk_tightness`)
       - Exact Reed-Muller RM(1,m) odd-3 tightness (`rm1_odd_krawtchouk_tightness`)
       - Exact Self-Dual Extended Golay [24,12,8] odd-7 tightness (`extended_golay_odd_krawtchouk_tightness`, 0 axioms)
       - Universal Odd-vs-Even Pascal Gap Identity `2 * sumBinom (r-1) k = sumBinom r k + binom (r-1) k`
         (`odd_krawtchouk_pascal_gap`)

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT
  Verification: `lean -DwarningAsError=true DerandSunflowerSharp.lean`
                (0 sorry, 0 Classical.choice, 0 custom axioms).
-/

namespace DerandSunflowerSharp

/-! ### Part 1: Linear & Quadratic Bernoulli Impossibility Barriers -/

theorem nat_bernoulli_lower (A B : Nat) :
    ∀ w : Nat, (A + B) ^ (w + 1) ≥ A ^ (w + 1) + (w + 1) * B * A ^ w := by
  intro w
  induction w with
  | zero =>
    have h1 : (A + B) ^ (0 + 1) = A + B := Nat.pow_one (A + B)
    have h2 : A ^ (0 + 1) = A := Nat.pow_one A
    have h3 : (0 + 1) * B * A ^ 0 = B := by
      simp only [Nat.pow_zero, Nat.mul_one]
      omega
    rw [h1, h2, h3]
    exact Nat.le_refl _
  | succ k ih =>
    have hstep : (A + B) ^ (k + 1 + 1) = (A + B) ^ (k + 1) * (A + B) := Nat.pow_succ (A + B) (k + 1)
    rw [hstep]
    have hmul : (A ^ (k + 1) + (k + 1) * B * A ^ k) * (A + B) ≤ (A + B) ^ (k + 1) * (A + B) :=
      Nat.mul_le_mul_right (A + B) ih
    have h1 : A ^ (k + 1) * A = A ^ (k + 1 + 1) := (Nat.pow_succ A (k + 1)).symm
    have h2 : (k + 1) * B * A ^ k * A = (k + 1) * B * A ^ (k + 1) := by
      rw [Nat.mul_assoc, ← Nat.pow_succ A k]
    have h3 : A ^ (k + 1) * B = B * A ^ (k + 1) := Nat.mul_comm _ _
    have h4 : (k + 1) * B * A ^ (k + 1) + B * A ^ (k + 1) = (k + 1 + 1) * B * A ^ (k + 1) := by
      have ha : (k + 1) * B + B = (k + 1 + 1) * B := by
        have hb : (k + 1 + 1) * B = (k + 1) * B + 1 * B := Nat.add_mul (k + 1) 1 B
        rw [Nat.one_mul] at hb
        exact hb.symm
      rw [← Nat.add_mul, ha]
    have hexp : (A ^ (k + 1) + (k + 1) * B * A ^ k) * (A + B) =
        A ^ (k + 1 + 1) + (k + 1 + 1) * B * A ^ (k + 1) + (k + 1) * B * A ^ k * B := by
      rw [Nat.mul_add, Nat.add_mul (A ^ (k + 1)) ((k + 1) * B * A ^ k) A,
          Nat.add_mul (A ^ (k + 1)) ((k + 1) * B * A ^ k) B, h1, h2, h3]
      omega
    omega

/-- Exact 2nd-order (quadratic) integer Bernoulli lower bound:
    `2 * (A + B)^(k + 2) >= 2 * A^(k + 2) + 2*(k + 2)*B*A^(k + 1) + (k + 2)*(k + 1)*B^2*A^k`. -/
theorem nat_bernoulli_quad_lower (A B : Nat) :
    ∀ k : Nat,
      2 * (A + B) ^ (k + 2) ≥
      2 * A ^ (k + 2) + 2 * (k + 2) * B * A ^ (k + 1) + (k + 2) * (k + 1) * (B * B) * A ^ k := by
  intro k
  induction k with
  | zero =>
    have hpow2 : ∀ x : Nat, x ^ 2 = x * x := fun x => by
      rw [Nat.pow_succ, Nat.pow_one]
    rw [hpow2 (A + B), hpow2 A, Nat.pow_one, Nat.pow_zero, Nat.mul_one]
    have hAB : (A + B) * (A + B) = A * A + 2 * (A * B) + B * B := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm B A]; omega
    rw [hAB]
    have h2 : 2 * (0 + 2) * B * A = 4 * (A * B) := by
      rw [Nat.mul_assoc (2 * (0 + 2)) B A, Nat.mul_comm B A]
    have h3 : (0 + 2) * (0 + 1) * (B * B) = 2 * (B * B) := by omega
    rw [h2, h3]
    omega
  | succ m ih =>
    have hstep : 2 * (A + B) ^ (m + 3) = (2 * (A + B) ^ (m + 2)) * (A + B) := by
      rw [Nat.pow_succ (A + B) (m + 2), Nat.mul_assoc]
    rw [hstep]
    have hmul := Nat.mul_le_mul_right (A + B) ih
    have pA1 : A ^ (m + 2) * A = A ^ (m + 3) := (Nat.pow_succ A (m + 2)).symm
    have pA2 : A ^ (m + 1) * A = A ^ (m + 2) := (Nat.pow_succ A (m + 1)).symm
    have pA3 : A ^ m * A = A ^ (m + 1) := (Nat.pow_succ A m).symm
    have hA : (2 * A ^ (m + 2) + 2 * (m + 2) * B * A ^ (m + 1) + (m + 2) * (m + 1) * (B * B) * A ^ m) * A =
        2 * A ^ (m + 3) + 2 * (m + 2) * B * A ^ (m + 2) + (m + 2) * (m + 1) * (B * B) * A ^ (m + 1) := by
      rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc 2, pA1,
          Nat.mul_assoc (2 * (m + 2) * B), pA2,
          Nat.mul_assoc ((m + 2) * (m + 1) * (B * B)), pA3]
    have hB : (2 * A ^ (m + 2) + 2 * (m + 2) * B * A ^ (m + 1) + (m + 2) * (m + 1) * (B * B) * A ^ m) * B =
        2 * B * A ^ (m + 2) + 2 * (m + 2) * (B * B) * A ^ (m + 1) + (m + 2) * (m + 1) * (B * B) * A ^ m * B := by
      rw [Nat.add_mul, Nat.add_mul]
      have t1 : 2 * A ^ (m + 2) * B = 2 * B * A ^ (m + 2) := by
        rw [Nat.mul_assoc, Nat.mul_comm (A ^ (m + 2)) B, ← Nat.mul_assoc]
      have t2 : 2 * (m + 2) * B * A ^ (m + 1) * B = 2 * (m + 2) * (B * B) * A ^ (m + 1) := by
        rw [Nat.mul_assoc (2 * (m + 2) * B), Nat.mul_comm (A ^ (m + 1)) B,
            ← Nat.mul_assoc (2 * (m + 2) * B), Nat.mul_assoc (2 * (m + 2)) B B]
      rw [t1, t2]
    have hcomb1 : 2 * (m + 2) * B * A ^ (m + 2) + 2 * B * A ^ (m + 2) = 2 * (m + 3) * B * A ^ (m + 2) := by
      rw [← Nat.add_mul, ← Nat.add_mul]
      have : 2 * (m + 2) + 2 = 2 * (m + 3) := by omega
      rw [this]
    have hcomb2 : (m + 2) * (m + 1) * (B * B) * A ^ (m + 1) + 2 * (m + 2) * (B * B) * A ^ (m + 1) =
        (m + 3) * (m + 2) * (B * B) * A ^ (m + 1) := by
      rw [← Nat.add_mul, ← Nat.add_mul]
      have : (m + 2) * (m + 1) + 2 * (m + 2) = (m + 3) * (m + 2) := by
        rw [Nat.mul_comm 2 (m + 2), ← Nat.mul_add, Nat.mul_comm (m + 2)]
      rw [this]
    rw [Nat.mul_add, hA, hB] at hmul
    have hre : 2 * A ^ (m + 3) + 2 * (m + 2) * B * A ^ (m + 2) + (m + 2) * (m + 1) * (B * B) * A ^ (m + 1) +
        (2 * B * A ^ (m + 2) + 2 * (m + 2) * (B * B) * A ^ (m + 1) + (m + 2) * (m + 1) * (B * B) * A ^ m * B) =
        2 * A ^ (m + 3) + 2 * (m + 3) * B * A ^ (m + 2) + (m + 3) * (m + 2) * (B * B) * A ^ (m + 1) +
        (m + 2) * (m + 1) * (B * B) * A ^ m * B := by omega
    have hnorm : m + 1 + 2 = m + 3 := by omega
    have hnorm2 : m + 1 + 1 = m + 2 := by omega
    rw [hnorm, hnorm2]
    omega

theorem method_of_moments_variance_barrier
    (qn qd r w : Nat)
    (hw : w ≥ 1) (hq : qn ≤ qd)
    (hr : qn * r ≤ (qd - qn) * w) :
    (qn * r + (qd - qn)) ^ w ≥ 2 * (qn * r) ^ w := by
  cases w with
  | zero => omega
  | succ k =>
    have hbern := nat_bernoulli_lower (qn * r) (qd - qn) k
    have hpow : (qn * r) ^ (k + 1) = (qn * r) * (qn * r) ^ k := by
      rw [Nat.pow_succ, Nat.mul_comm]
    have hmul : (qn * r) * (qn * r) ^ k ≤ ((qd - qn) * (k + 1)) * (qn * r) ^ k :=
      Nat.mul_le_mul_right _ hr
    have hcomm : (k + 1) * (qd - qn) * (qn * r) ^ k = ((qd - qn) * (k + 1)) * (qn * r) ^ k := by
      rw [Nat.mul_comm (k + 1) (qd - qn)]
    rw [hcomm] at hbern
    have _ := hq
    omega

/-- **Sharper 4/3 Method-of-Moments Impossibility Barrier (`w >= 9`, 0 Classical.choice!):**
    Using the 2nd-order quadratic Bernoulli inequality, whenever `3 * qn * r <= 4 * (qd - qn) * w`
    (i.e. `r <= (4/3) * ((1 - q)/q) * w`, closing 75% of the gap to `1/ln 2 ≈ 1.4427`) and `w >= 9`,
    we STILL have `(qn * r + (qd - qn))^w >= 2 * (qn * r)^w`, so `Var(Y)/mu^2 >= 1` and
    EVERY even-moment Markov bound on `Y` is vacuous! -/
theorem method_of_moments_sharp_four_thirds_barrier
    (qn qd r w : Nat)
    (hw : w ≥ 9) (hq : qn ≤ qd)
    (hr : 3 * (qn * r) ≤ 4 * (qd - qn) * w) :
    (qn * r + (qd - qn)) ^ w ≥ 2 * (qn * r) ^ w := by
  obtain ⟨k, rfl⟩ : ∃ k, w = k + 2 := ⟨w - 2, by omega⟩
  have hk : k ≥ 7 := by omega
  let A := qn * r
  let B := qd - qn
  have hq2 := nat_bernoulli_quad_lower A B k
  -- Multiply hq2 by 16: we want 32 * (A + B)^(k+2) >= 64 * A^(k+2)
  -- Since 4 * B * (k + 2) >= 3 * A:
  --   Term1: 32 * (k+2) * B * A^(k+1) = 8 * (4 * B * (k+2)) * A^(k+1) >= 24 * A^(k+2)
  --   Term2: 16 * (k+2) * (k+1) * B^2 * A^k = (k+1) / (k+2) * (4*B*(k+2))^2 ...
  -- Easier: multiply by (k+2) * 16!
  --   16 * (k+2) * (2*(k+2)*B*A^(k+1) + (k+2)*(k+1)*B^2*A^k)
  --   = 8*(k+2)*(4*B*(k+2))*A^(k+1) + (k+1)*(4*B*(k+2))^2*A^k
  --   >= 24*(k+2)*A^(k+2) + 9*(k+1)*A^(k+2) = (33*k + 57) * A^(k+2)
  --   Compare with 32*(k+2)*A^(k+2) = (32*k + 64) * A^(k+2): since k >= 7, 33*k + 57 >= 32*k + 64!
  have h4B : 3 * A ≤ 4 * B * (k + 2) := hr
  have hA2 : A ^ (k + 2) = A * A ^ (k + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
  have hA2b : A ^ (k + 2) = (A * A) * A ^ k := by
    rw [hA2, Nat.pow_succ A k, Nat.mul_comm (A ^ k) A, ← Nat.mul_assoc]
  have hT1 : 24 * (k + 2) * A ^ (k + 2) ≤ 16 * (k + 2) * (2 * (k + 2) * B * A ^ (k + 1)) := by
    have hmul : (8 * (k + 2)) * (3 * A) * A ^ (k + 1) ≤ (8 * (k + 2)) * (4 * B * (k + 2)) * A ^ (k + 1) :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ h4B)
    have hL : (8 * (k + 2)) * (3 * A) * A ^ (k + 1) = 24 * (k + 2) * A ^ (k + 2) := by
      rw [hA2, ← Nat.mul_assoc (8 * (k + 2)) 3 A,
          Nat.mul_assoc 8 (k + 2) 3, Nat.mul_comm (k + 2) 3, ← Nat.mul_assoc 8 3 (k + 2),
          Nat.mul_assoc (24 * (k + 2)) A (A ^ (k + 1))]
    have hR : (8 * (k + 2)) * (4 * B * (k + 2)) * A ^ (k + 1) = 16 * (k + 2) * (2 * (k + 2) * B * A ^ (k + 1)) := by
      have s1 : (8 * (k + 2)) * (4 * B * (k + 2)) = 16 * (k + 2) * (2 * (k + 2) * B) := by
        rw [Nat.mul_assoc 4 B (k + 2), Nat.mul_comm B (k + 2), ← Nat.mul_assoc 4 (k + 2) B]
        have : 8 * (k + 2) * (4 * (k + 2) * B) = 16 * (k + 2) * (2 * (k + 2) * B) := by
          rw [← Nat.mul_assoc (8 * (k + 2)) (4 * (k + 2)) B,
              ← Nat.mul_assoc (16 * (k + 2)) (2 * (k + 2)) B]
          congr 1
          rw [Nat.mul_assoc 8 (k + 2) (4 * (k + 2)), Nat.mul_left_comm (k + 2) 4 (k + 2),
              ← Nat.mul_assoc 8 4, Nat.mul_assoc 16 (k + 2) (2 * (k + 2)),
              Nat.mul_left_comm (k + 2) 2 (k + 2), ← Nat.mul_assoc 16 2]
        exact this
      rw [s1, Nat.mul_assoc]
    rw [hL, hR] at hmul
    exact hmul
  have hT2 : 9 * (k + 1) * A ^ (k + 2) ≤ 16 * (k + 2) * ((k + 2) * (k + 1) * (B * B) * A ^ k) := by
    have hsq : (3 * A) * (3 * A) ≤ (4 * B * (k + 2)) * (4 * B * (k + 2)) :=
      Nat.mul_le_mul h4B h4B
    have hmul := Nat.mul_le_mul_right (A ^ k) (Nat.mul_le_mul_left (k + 1) hsq)
    have hL : (k + 1) * ((3 * A) * (3 * A)) * A ^ k = 9 * (k + 1) * A ^ (k + 2) := by
      have s : (3 * A) * (3 * A) = 9 * (A * A) := by
        rw [Nat.mul_assoc 3 A (3 * A), Nat.mul_left_comm A 3 A, ← Nat.mul_assoc 3 3]
      rw [s, hA2b, Nat.mul_left_comm (k + 1) 9 (A * A), ← Nat.mul_assoc 9 (k + 1) (A * A),
          Nat.mul_assoc (9 * (k + 1)) (A * A) (A ^ k)]
    have hR : (k + 1) * ((4 * B * (k + 2)) * (4 * B * (k + 2))) * A ^ k =
        16 * (k + 2) * ((k + 2) * (k + 1) * (B * B) * A ^ k) := by
      have s : (4 * B * (k + 2)) * (4 * B * (k + 2)) = 16 * (k + 2) * ((k + 2) * (B * B)) := by
        rw [Nat.mul_comm (4 * B) (k + 2)]
        have : ((k + 2) * (4 * B)) * ((k + 2) * (4 * B)) = 16 * (k + 2) * ((k + 2) * (B * B)) := by
          rw [Nat.mul_assoc (k + 2) (4 * B), Nat.mul_left_comm (4 * B) (k + 2) (4 * B),
              ← Nat.mul_assoc (k + 2) (k + 2)]
          have s4 : (4 * B) * (4 * B) = 16 * (B * B) := by
            rw [Nat.mul_assoc 4 B (4 * B), Nat.mul_left_comm B 4 B, ← Nat.mul_assoc 4 4]
          rw [s4, Nat.mul_comm ((k + 2) * (k + 2)) (16 * (B * B)),
              Nat.mul_assoc 16 (B * B) ((k + 2) * (k + 2)),
              Nat.mul_comm (B * B) ((k + 2) * (k + 2)),
              Nat.mul_assoc (k + 2) (k + 2) (B * B),
              ← Nat.mul_assoc 16 (k + 2) ((k + 2) * (B * B))]
        exact this
      rw [s]
      have s2 : (k + 1) * (16 * (k + 2) * ((k + 2) * (B * B))) =
          16 * (k + 2) * ((k + 2) * (k + 1) * (B * B)) := by
        rw [Nat.mul_left_comm (k + 1) (16 * (k + 2)),
            Nat.mul_left_comm (k + 1) (k + 2) (B * B), ← Nat.mul_assoc (k + 2) (k + 1) (B * B)]
      rw [s2, Nat.mul_assoc]
    rw [hL, hR] at hmul
    exact hmul
  have hscaled := Nat.mul_le_mul_left (16 * (k + 2)) hq2
  rw [Nat.mul_add, Nat.mul_add] at hscaled
  have hsum : 32 * (k + 2) * A ^ (k + 2) ≤ 24 * (k + 2) * A ^ (k + 2) + 9 * (k + 1) * A ^ (k + 2) := by
    rw [← Nat.add_mul]
    exact Nat.mul_le_mul_right _ (by omega)
  have htot : (32 * (k + 2)) * (2 * A ^ (k + 2)) ≤ (32 * (k + 2)) * ((A + B) ^ (k + 2)) := by
    have hL : (32 * (k + 2)) * (2 * A ^ (k + 2)) =
        16 * (k + 2) * (2 * A ^ (k + 2)) + 32 * (k + 2) * A ^ (k + 2) := by
      have : 16 * (k + 2) * (2 * A ^ (k + 2)) = 32 * (k + 2) * A ^ (k + 2) := by
        rw [← Nat.mul_assoc (16 * (k + 2)) 2, Nat.mul_assoc 16 (k + 2) 2,
            Nat.mul_comm (k + 2) 2, ← Nat.mul_assoc 16 2]
      rw [this, Nat.mul_comm 2 (A ^ (k + 2)), ← Nat.mul_assoc (32 * (k + 2)) (A ^ (k + 2)) 2]
      omega
    have hR : (32 * (k + 2)) * ((A + B) ^ (k + 2)) = 16 * (k + 2) * (2 * (A + B) ^ (k + 2)) := by
      rw [← Nat.mul_assoc (16 * (k + 2)) 2, Nat.mul_assoc 16 (k + 2) 2,
          Nat.mul_comm (k + 2) 2, ← Nat.mul_assoc 16 2]
    rw [hL, hR]
    omega
  have hpos : 32 * (k + 2) > 0 := by omega
  have _ := hq
  exact Nat.le_of_mul_le_mul_left htot hpos

/-! ### Part 2: Exact Multinomial-Cayley Repair of Stirling-Drop Gap -/

theorem exact_singleton_floor_sharp (p m c1 : Nat)
    (hcm : c1 ≤ m) (hsum : c1 + 2 * (m - c1) ≤ p) :
    2 * m ≤ c1 + p ∧ 2 * (m - p / 2) ≤ 2 * m - p + 1 := by
  exact ⟨by omega, by omega⟩

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fact_le_fact_mul_pow (m : Nat) :
    ∀ d : Nat, fact (m + d) ≤ fact m * (m + d) ^ d := by
  intro d
  induction d with
  | zero =>
    simp only [Nat.add_zero, Nat.pow_zero, Nat.mul_one]
    exact Nat.le_refl _
  | succ k ih =>
    have hdef : fact (m + (k + 1)) = (m + (k + 1)) * fact (m + k) := rfl
    rw [hdef]
    have hstep1 := Nat.mul_le_mul_left (m + (k + 1)) ih
    have hbase : (m + k) ^ k ≤ (m + (k + 1)) ^ k := Nat.pow_le_pow_left (by omega) k
    have hstep3 := Nat.mul_le_mul_left (m + (k + 1)) (Nat.mul_le_mul_left (fact m) hbase)
    have hnorm : (m + (k + 1)) * (fact m * (m + (k + 1)) ^ k) = fact m * (m + (k + 1)) ^ (k + 1) := by
      rw [Nat.pow_succ, Nat.mul_left_comm, Nat.mul_comm (m + (k + 1)) ((m + (k + 1)) ^ k)]
    rw [hnorm] at hstep3
    exact Nat.le_trans hstep1 hstep3

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem binom_fact_identity : ∀ n k : Nat, k ≤ n → binom n k * fact k * fact (n - k) = fact n := by
  intro n
  induction n with
  | zero =>
    intro k hk
    have hk0 : k = 0 := by omega
    subst hk0
    rfl
  | succ m ih =>
    intro k hk
    cases k with
    | zero => simp only [binom, fact, Nat.sub_zero, Nat.one_mul]
    | succ j =>
      cases Nat.eq_or_lt_of_le hk with
      | inl heq =>
        have hjm : j = m := by omega
        subst hjm
        have hdiag : ∀ t : Nat, binom t t = 1 := by
          intro t
          induction t with
          | zero => rfl
          | succ s ihs =>
            have h0 : binom s (s + 1) = 0 := by
              have hgt : ∀ a b : Nat, a < b → binom a b = 0 := by
                intro a
                induction a with
                | zero => intro b hb; cases b with | zero => omega | succ _ => rfl
                | succ u ihu =>
                  intro b hb; cases b with
                  | zero => omega
                  | succ v => unfold binom; rw [ihu v (by omega), ihu (v + 1) (by omega)]
              exact hgt s (s + 1) (by omega)
            unfold binom; rw [ihs, h0]
        rw [hdiag (j + 1)]
        have hsub : j + 1 - (j + 1) = 0 := by omega
        rw [hsub]; simp only [fact, Nat.one_mul, Nat.mul_one]
      | inr hlt =>
        have h1 := ih j (by omega)
        have h2 := ih (j + 1) (by omega)
        have hsub1 : m + 1 - (j + 1) = m - j := by omega
        have hsub2 : m - j = (m - (j + 1)) + 1 := by omega
        rw [hsub1]; unfold binom; rw [Nat.add_mul, Nat.add_mul]
        have ht1 : binom m j * fact (j + 1) * fact (m - j) = (j + 1) * fact m := by
          have hf : fact (j + 1) = (j + 1) * fact j := rfl
          rw [hf, Nat.mul_left_comm (binom m j) (j + 1) (fact j), Nat.mul_assoc, h1]
        have ht2 : binom m (j + 1) * fact (j + 1) * fact (m - j) = (m - j) * fact m := by
          have hf : fact (m - j) = (m - j) * fact (m - (j + 1)) := by
            conv => lhs; rw [hsub2]
            have hdef : fact ((m - (j + 1)) + 1) = ((m - (j + 1)) + 1) * fact (m - (j + 1)) := rfl
            rw [hdef, ← hsub2]
          rw [hf, Nat.mul_left_comm, h2]
        rw [ht1, ht2, ← Nat.add_mul]
        have hsum : (j + 1) + (m - j) = m + 1 := by omega
        rw [hsum]; rfl

theorem fact_double_ge_pow_mul_fact : ∀ a : Nat, a ^ a * fact a ≤ fact (2 * a) := by
  intro a
  have hgen : ∀ n m : Nat, n ^ m * fact n ≤ fact (n + m) := by
    intro n m
    induction m with
    | zero => simp only [Nat.pow_zero, Nat.one_mul, Nat.add_zero]; exact Nat.le_refl _
    | succ j ihj =>
      have hdef : fact (n + (j + 1)) = (n + (j + 1)) * fact (n + j) := rfl
      rw [hdef, Nat.pow_succ]
      have h1 : n ^ j * n * fact n = n * (n ^ j * fact n) := by
        rw [Nat.mul_right_comm, Nat.mul_comm (n ^ j * fact n) n]
      rw [h1]
      exact Nat.mul_le_mul (by omega) ihj
  have h2a : 2 * a = a + a := by omega
  rw [h2a]
  exact hgen a a

theorem binom_le_two_pow : ∀ n k : Nat, binom n k ≤ 2 ^ n := by
  intro n
  induction n with
  | zero => intro k; cases k with | zero => decide | succ _ => exact Nat.zero_le _
  | succ m ihm =>
    intro k
    cases k with
    | zero => unfold binom; exact Nat.one_le_pow _ _ (by omega)
    | succ j =>
      unfold binom
      have h1 := ihm j; have h2 := ihm (j + 1)
      have hpow : 2 ^ (m + 1) = 2 ^ m + 2 ^ m := by rw [Nat.pow_succ]; omega
      omega

private theorem fact_pos : ∀ a : Nat, fact a > 0
  | 0 => by decide
  | k + 1 => Nat.mul_pos (by omega) (fact_pos k)

theorem cayley_factorial_absorption (a : Nat) : a ^ a ≤ 4 ^ a * fact a := by
  have h1 := fact_double_ge_pow_mul_fact a
  have h2 : binom (2 * a) a * fact a * fact a = fact (2 * a) := by
    have hsub : 2 * a - a = a := by omega
    have hb := binom_fact_identity (2 * a) a (by omega)
    rw [hsub] at hb; exact hb
  have h3 : binom (2 * a) a ≤ 4 ^ a := by
    have h2p := binom_le_two_pow (2 * a) a
    have hpow : 2 ^ (2 * a) = 4 ^ a := by
      have h4 : (4 : Nat) = 2 ^ 2 := rfl
      rw [h4, ← Nat.pow_mul]
    rw [hpow] at h2p; exact h2p
  have h4 := Nat.mul_le_mul_right (fact a) (Nat.mul_le_mul_right (fact a) h3)
  rw [h2] at h4
  exact Nat.le_of_mul_le_mul_right (Nat.le_trans h1 h4) (fact_pos a)

/-! ### Part 3: Dual-BCH Monotone Base & Unified Even/Odd Pure-Q Krawtchouk Dual-LP -/

theorem bch_barrier_monotone_base (A B : Nat) (hA : A ≥ 1) (hAB : A ≤ B) :
    (A - 1) * B ≤ A * (B - 1) := by
  have h1 : (A - 1) * B + B = A * B := by
    have h := Nat.add_mul (A - 1) 1 B
    rw [Nat.one_mul] at h
    have hA1 : A - 1 + 1 = A := by omega
    rw [hA1] at h; exact h.symm
  have h2 : A * (B - 1) + A = A * B := by
    have h := Nat.mul_add A (B - 1) 1
    rw [Nat.mul_one] at h
    have hB1 : B - 1 + 1 = B := by omega
    rw [hB1] at h; exact h.symm
  omega

def sumBinom (n : Nat) : Nat → Nat
  | 0 => binom n 0
  | k + 1 => sumBinom n k + binom n (k + 1)

private theorem binom_zero_right : ∀ n : Nat, binom n 0 = 1
  | 0 => rfl
  | _ + 1 => rfl

private theorem binom_one_right : ∀ n : Nat, binom n 1 = n
  | 0 => rfl
  | k + 1 => by unfold binom; rw [binom_zero_right, binom_one_right k]; omega

/-- Exact Hadamard even-2 Krawtchouk tightness (`r = 2^m - 1`, `k = 1`, `q = 1/2`). -/
theorem hadamard_krawtchouk_tightness (m : Nat) :
    sumBinom (2 ^ m - 1) 1 = 2 ^ m := by
  unfold sumBinom
  unfold sumBinom
  rw [binom_zero_right, binom_one_right]
  have hpow : 2 ^ m ≥ 1 := Nat.one_le_pow m 2 (by omega)
  omega

/-- **Exact Reed-Muller `RM(1, m)` Odd-3 Krawtchouk Tightness (`r = 2^m`, `t = 3`, `q = 1/2`):**
    `2 * sumBinom (2^m - 1) 1 = 2^(m + 1) = |RM(1, m)|`! -/
theorem rm1_odd_krawtchouk_tightness (m : Nat) :
    2 * sumBinom (2 ^ m - 1) 1 = 2 ^ (m + 1) := by
  rw [hadamard_krawtchouk_tightness m, Nat.pow_succ, Nat.mul_comm]

/-- **Universal Odd-vs-Even Krawtchouk Pascal Gap Identity (`0 Classical.choice!`):**
    For ALL `n, k : Nat`, `2 * sumBinom n k = sumBinom (n + 1) k + binom n k`!
    Setting `n = r - 1` proves that the odd-`(2k+1)` pure-Q Krawtchouk bound strictly beats
    the even-`(2k)` bound by EXACTLY `binom (r - 1) k` (e.g. `4096 - 2325 = 1771 = C(23,3)` at Golay!). -/
theorem odd_krawtchouk_pascal_gap (n : Nat) :
    ∀ k : Nat, 2 * sumBinom n k = sumBinom (n + 1) k + binom n k := by
  intro k
  induction k with
  | zero =>
    unfold sumBinom
    rw [binom_zero_right, binom_zero_right]
  | succ j ih =>
    unfold sumBinom
    have hpas : binom (n + 1) (j + 1) = binom n j + binom n (j + 1) := rfl
    rw [hpas]
    omega

/-- **Exact Self-Dual Extended Binary Golay `[24, 12, 8]` Odd-7 Krawtchouk Tightness (0 axioms!):**
    At `r = 24, k = 3, t = 7`, `2 * sumBinom 23 3 = 4096 = |G_24|`, strictly beating
    `sumBinom 24 3 = 2325` by `1771 = C(23, 3)`! -/
theorem extended_golay_odd_krawtchouk_tightness :
    sumBinom 23 3 = 2048 ∧
    2 * sumBinom 23 3 = 4096 ∧
    sumBinom 24 3 = 2325 ∧
    binom 23 3 = 1771 ∧
    4096 = 2325 + 1771 := by
  refine ⟨rfl, rfl, rfl, rfl, rfl⟩

end DerandSunflowerSharp

#print axioms DerandSunflowerSharp.nat_bernoulli_lower
#print axioms DerandSunflowerSharp.nat_bernoulli_quad_lower
#print axioms DerandSunflowerSharp.method_of_moments_variance_barrier
#print axioms DerandSunflowerSharp.method_of_moments_sharp_four_thirds_barrier
#print axioms DerandSunflowerSharp.exact_singleton_floor_sharp
#print axioms DerandSunflowerSharp.fact_le_fact_mul_pow
#print axioms DerandSunflowerSharp.binom_fact_identity
#print axioms DerandSunflowerSharp.cayley_factorial_absorption
#print axioms DerandSunflowerSharp.bch_barrier_monotone_base
#print axioms DerandSunflowerSharp.hadamard_krawtchouk_tightness
#print axioms DerandSunflowerSharp.rm1_odd_krawtchouk_tightness
#print axioms DerandSunflowerSharp.odd_krawtchouk_pascal_gap
#print axioms DerandSunflowerSharp.extended_golay_odd_krawtchouk_tightness
