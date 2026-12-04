/-!
# Exact-Fp/Z Cartier Operator, Laurent Pole-Cancellation, and d x d Residue-Pin
# Eigenvector Certificates in Standalone Lean 4.36.0 (Zero Mathlib)

Major Revision (v2) of ARR-2026-1NH5K9B7DW9YV96Q.
Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden — editor@airr.science)
License: MIT

Zero external dependencies, zero `sorry`, zero `native_decide`, zero custom axioms,
compiled with `-DwarningAsError=true`.
-/

namespace CartierLaurentV2

/-! ============================================================================
    PILLAR 1: Arbitrary Prime Field F_p, Binomial Divisibility, Freshman's Dream,
              Fermat's Little Theorem, and Field Inverses
    ============================================================================ -/

/-- Prime predicate via Euclid's lemma (characterizes prime numbers p ≥ 2). -/
def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ a b : Nat, p ∣ a * b → p ∣ a ∨ p ∣ b

theorem IsPrime.pos {p : Nat} (hp : IsPrime p) : 0 < p := by
  have := hp.1; omega

theorem IsPrime.gt_one {p : Nat} (hp : IsPrime p) : 1 < p := by
  have := hp.1; omega

theorem IsPrime.not_dvd_of_pos_lt {p a : Nat} (ha0 : 0 < a) (hap : a < p) : ¬ (p ∣ a) := by
  intro ⟨k, hk⟩
  cases k with
  | zero => simp at hk; omega
  | succ k' =>
    have : p * (k' + 1) ≥ p := by
      rw [Nat.mul_succ]; omega
    omega

/-- Equivalence with the classical divisor characterization of primality. -/
theorem isPrime_divisors {p : Nat} (hp : IsPrime p) (d : Nat) (hd : d ∣ p) :
    d = 1 ∨ d = p := by
  rcases hd with ⟨q, hq⟩
  have hpos : 0 < p := hp.pos
  have hd_pos : 0 < d := by
    cases d with
    | zero => simp at hq; omega
    | succ _ => exact Nat.succ_pos _
  have hq_pos : 0 < q := by
    cases q with
    | zero => simp at hq; omega
    | succ _ => exact Nat.succ_pos _
  have hd_le : d ≤ p := by
    rw [hq]
    exact Nat.le_mul_of_pos_right d hq_pos
  have hq_le : q ≤ p := by
    rw [hq]
    exact Nat.le_mul_of_pos_left q hd_pos
  have hdvd : p ∣ d * q := ⟨1, by rw [Nat.mul_one]; exact hq.symm⟩
  cases hp.2 d q hdvd with
  | inl hpd =>
    have hp_le_d : p ≤ d := Nat.le_of_dvd hd_pos hpd
    exact Or.inr (Nat.le_antisymm hd_le hp_le_d)
  | inr hpq =>
    have hp_le_q : p ≤ q := Nat.le_of_dvd hq_pos hpq
    have hqp : q = p := Nat.le_antisymm hq_le hp_le_q
    rw [hqp] at hq
    have hmul : 1 * p = d * p := by rw [Nat.one_mul]; exact hq
    have hd1 : 1 = d := Nat.eq_of_mul_eq_mul_right hpos hmul
    exact Or.inl hd1.symm

/-- Standard binomial coefficient C(n, k). -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem binom_zero_right (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [binom, ih]
    have hgt : ∀ m k, m < k → binom m k = 0 := by
      intro m
      induction m with
      | zero =>
        intro k hk
        cases k with
        | zero => omega
        | succ k' => rfl
      | succ m ihm =>
        intro k hk
        cases k with
        | zero => omega
        | succ k' =>
          simp only [binom]
          rw [ihm k' (by omega), ihm (k' + 1) (by omega)]
    rw [hgt n (n + 1) (by omega)]

theorem binom_eq_zero_of_lt {n k : Nat} (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ k' => rfl
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k' =>
      simp only [binom]
      rw [ih (by omega), ih (by omega)]

/-- Absorption identity: (k + 1) * C(n + 1, k + 1) = (n + 1) * C(n, k). -/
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
      simp only [binom, binom_zero_right, Nat.mul_one]
      have h1 : ∀ m, binom m 1 = m := by
        intro m
        induction m with
        | zero => rfl
        | succ m ihm => simp [binom, binom_zero_right, ihm]; omega
      rw [h1 n]; omega
    | succ k' =>
      -- Goal: (k'+2) * binom (n+2) (k'+2) = (n+2) * binom (n+1) (k'+1)
      have hL := ih k'
      have hR := ih (k' + 1)
      -- binom (n+2) (k'+2) = binom (n+1) (k'+1) + binom (n+1) (k'+2)
      -- Multiply by (k'+2):
      -- = (k'+2) * binom (n+1) (k'+1) + (k'+2) * binom (n+1) (k'+2)
      -- = (k'+1) * binom (n+1) (k'+1) + binom (n+1) (k'+1) + (n+1) * binom n (k'+1)
      -- = (n+1) * binom n k' + binom (n+1) (k'+1) + (n+1) * binom n (k'+1)
      -- = (n+1) * (binom n k' + binom n (k'+1)) + binom (n+1) (k'+1)
      -- = (n+2) * binom (n+1) (k'+1)
      change (k' + 2) * (binom (n + 1) (k' + 1) + binom (n + 1) (k' + 2)) =
             (n + 2) * binom (n + 1) (k' + 1)
      rw [Nat.mul_add, hR]
      have hstep : (k' + 2) * binom (n + 1) (k' + 1) =
          (k' + 1) * binom (n + 1) (k' + 1) + binom (n + 1) (k' + 1) := by
        have : k' + 2 = (k' + 1) + 1 := by omega
        rw [this, Nat.add_mul, Nat.one_mul]
      rw [hstep, hL]
      have hbinom : binom (n + 1) (k' + 1) = binom n k' + binom n (k' + 1) := rfl
      have hdist : (n + 1) * binom n k' + (n + 1) * binom n (k' + 1) =
          (n + 1) * binom (n + 1) (k' + 1) := by
        rw [← Nat.mul_add, ← hbinom]
      have hfinal : (n + 2) * binom (n + 1) (k' + 1) =
          (n + 1) * binom (n + 1) (k' + 1) + binom (n + 1) (k' + 1) := by
        have : n + 2 = (n + 1) + 1 := by omega
        rw [this, Nat.add_mul, Nat.one_mul]
      omega

/-- Theorem 1 (Pillar 1): For every prime p and 0 < k < p, p divides C(p, k). -/
theorem prime_dvd_binom {p k : Nat} (hp : IsPrime p) (hk0 : 0 < k) (hkp : k < p) :
    p ∣ binom p k := by
  have hp1 : 1 ≤ p := by have := hp.1; omega
  have h1 : k * binom p k = p * binom (p - 1) (k - 1) := by
    have hp_eq : p = (p - 1) + 1 := by omega
    have hk_eq : k = (k - 1) + 1 := by omega
    conv => lhs; rw [hk_eq, hp_eq]
    conv => rhs; rw [hp_eq]
    exact succ_mul_binom_succ (p - 1) (k - 1)
  have hdvd : p ∣ k * binom p k := ⟨binom (p - 1) (k - 1), h1⟩
  cases hp.2 k (binom p k) hdvd with
  | inl hpk => exact False.elim (IsPrime.not_dvd_of_pos_lt hk0 hkp hpk)
  | inr hpb => exact hpb

/-- Finite sum over `0, 1, ..., n - 1`. -/
def sumNat (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumNat f n + f n

theorem sumNat_add (f g : Nat → Nat) (n : Nat) :
    sumNat (fun i => f i + g i) n = sumNat f n + sumNat g n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sumNat, ih]; omega

theorem sumNat_mul_left (c : Nat) (f : Nat → Nat) (n : Nat) :
    sumNat (fun i => c * f i) n = c * sumNat f n := by
  induction n with
  | zero => simp [sumNat]
  | succ n ih => simp only [sumNat, ih, Nat.mul_add]

theorem sumNat_mul_right (f : Nat → Nat) (c : Nat) (n : Nat) :
    sumNat (fun i => f i * c) n = sumNat f n * c := by
  induction n with
  | zero => simp [sumNat]
  | succ n ih => simp only [sumNat, ih, Nat.add_mul]

theorem sumNat_congr {f g : Nat → Nat} {n : Nat} (h : ∀ i, i < n → f i = g i) :
    sumNat f n = sumNat g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumNat]
    rw [ih (fun i hi => h i (by omega)), h n (by omega)]

theorem dvd_sumNat {p : Nat} {f : Nat → Nat} {n : Nat} (h : ∀ i, i < n → p ∣ f i) :
    p ∣ sumNat f n := by
  induction n with
  | zero => exact ⟨0, by simp [sumNat]⟩
  | succ n ih =>
    simp only [sumNat]
    exact Nat.dvd_add (ih (fun i hi => h i (by omega))) (h n (by omega))

theorem sumNat_shift (f : Nat → Nat) (n : Nat) :
    sumNat f (n + 1) = f 0 + sumNat (fun i => f (i + 1)) n := by
  induction n with
  | zero => simp [sumNat]
  | succ n ih =>
    change sumNat f (n + 1) + f (n + 1) = f 0 + (sumNat (fun i => f (i + 1)) n + f (n + 1))
    rw [ih]
    omega

theorem sumNat_zero_of_all_zero {f : Nat → Nat} {n : Nat}
    (h : ∀ i, i < n → f i = 0) : sumNat f n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumNat]
    rw [ih (fun i hi => h i (by omega)), h n (by omega)]

theorem sumNat_single {f : Nat → Nat} {n k0 : Nat} (hk : k0 < n)
    (hzero : ∀ i, i < n → i ≠ k0 → f i = 0) :
    sumNat f n = f k0 := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [sumNat]
    by_cases hkn : k0 = n
    · subst hkn
      have hpre : sumNat f k0 = 0 :=
        sumNat_zero_of_all_zero (fun i hi => hzero i (by omega) (by omega))
      rw [hpre, Nat.zero_add]
    · have hklt : k0 < n := by omega
      have hlast : f n = 0 := hzero n (by omega) (by omega)
      rw [ih hklt (fun i hi hne => hzero i (by omega) hne), hlast, Nat.add_zero]

/-- Binomial theorem over Nat: (a + b)^n = ∑_{k=0}^n C(n, k) a^k b^{n-k}. -/
theorem nat_binomial_theorem (a b n : Nat) :
    (a + b) ^ n = sumNat (fun k => binom n k * a ^ k * b ^ (n - k)) (n + 1) := by
  induction n with
  | zero => simp [sumNat, binom]
  | succ n ih =>
    rw [Nat.pow_succ, ih, Nat.mul_add]
    -- Split (a + b)^n * a + (a + b)^n * b
    rw [← sumNat_mul_right _ a, ← sumNat_mul_right _ b]
    -- Rewrite RHS by splitting k = 0 and k = n + 1
    -- Left term: ∑_{k=0}^n C(n,k) a^{k+1} b^{n-k}
    -- Right term: ∑_{k=0}^n C(n,k) a^k b^{n+1-k}
    --           = b^{n+1} + ∑_{k=0}^{n-1} C(n,k+1) a^{k+1} b^{n-k}
    have hL : sumNat (fun k => binom n k * a ^ k * b ^ (n - k) * a) (n + 1) =
        sumNat (fun k => binom n k * a ^ (k + 1) * b ^ (n - k)) n + a ^ (n + 1) := by
      simp only [sumNat, binom_self, Nat.sub_self, Nat.pow_zero, Nat.one_mul, Nat.mul_one,
                 ← Nat.pow_succ]
      congr 1
      apply sumNat_congr
      intro k _
      rw [Nat.pow_succ]
      have : binom n k * a ^ k * b ^ (n - k) * a = binom n k * (a ^ k * a) * b ^ (n - k) := by
        rw [Nat.mul_assoc (binom n k * a ^ k), Nat.mul_comm (b ^ (n - k)) a,
            ← Nat.mul_assoc (binom n k * a ^ k), Nat.mul_assoc (binom n k)]
      exact this
    have hR : sumNat (fun k => binom n k * a ^ k * b ^ (n - k) * b) (n + 1) =
        b ^ (n + 1) + sumNat (fun k => binom n (k + 1) * a ^ (k + 1) * b ^ (n - k)) n := by
      rw [sumNat_shift]
      congr 1
      · simp [binom_zero_right, Nat.pow_succ]
      · apply sumNat_congr
        intro k hk
        have hsub : n - (k + 1) + 1 = n - k := by omega
        rw [Nat.mul_assoc (binom n (k + 1) * a ^ (k + 1)), ← Nat.pow_succ, Nat.succ_eq_add_one, hsub]
    rw [hL, hR]
    -- Target RHS: sumNat (fun k => binom (n+1) k * a^k * b^{n+1-k}) (n+2)
    have hRHS : sumNat (fun k => binom (n + 1) k * a ^ k * b ^ (n + 1 - k)) (n + 2) =
        b ^ (n + 1) +
        sumNat (fun k => (binom n k + binom n (k + 1)) * a ^ (k + 1) * b ^ (n - k)) n +
        a ^ (n + 1) := by
      change sumNat (fun k => binom (n + 1) k * a ^ k * b ^ (n + 1 - k)) (n + 1) +
             binom (n + 1) (n + 1) * a ^ (n + 1) * b ^ (n + 1 - (n + 1)) = _
      simp only [binom_self, Nat.sub_self, Nat.pow_zero, Nat.one_mul, Nat.mul_one]
      congr 1
      rw [sumNat_shift]
      congr 1
      · simp [binom_zero_right]
      · apply sumNat_congr
        intro k _
        have hsub : n + 1 - (k + 1) = n - k := by omega
        rw [hsub]
        rfl
    rw [hRHS]
    have hcomb : sumNat (fun k => (binom n k + binom n (k + 1)) * a ^ (k + 1) * b ^ (n - k)) n =
        sumNat (fun k => binom n k * a ^ (k + 1) * b ^ (n - k)) n +
        sumNat (fun k => binom n (k + 1) * a ^ (k + 1) * b ^ (n - k)) n := by
      rw [← sumNat_add]
      apply sumNat_congr
      intro k _
      rw [Nat.add_mul, Nat.add_mul]
    rw [hcomb]
    omega

/-- Theorem 2 (Pillar 1): Freshman's Dream over Z/pZ for EVERY prime p. -/
theorem fp_freshman_dream {p : Nat} (hp : IsPrime p) (a b : Nat) :
    (a + b) ^ p % p = (a ^ p + b ^ p) % p := by
  have hp2 : 2 ≤ p := hp.1
  rw [nat_binomial_theorem a b p]
  -- Split off k = 0 and k = p
  have hp_eq : p + 1 = (p - 1) + 2 := by omega
  have hsplit : sumNat (fun k => binom p k * a ^ k * b ^ (p - k)) (p + 1) =
      b ^ p + sumNat (fun k => binom p (k + 1) * a ^ (k + 1) * b ^ (p - (k + 1))) (p - 1) + a ^ p := by
    have hlast : sumNat (fun k => binom p k * a ^ k * b ^ (p - k)) (p + 1) =
        sumNat (fun k => binom p k * a ^ k * b ^ (p - k)) p + a ^ p := by
      simp [sumNat, binom_self]
    rw [hlast]
    congr 1
    have hp_succ : p = (p - 1) + 1 := by omega
    have hsh := sumNat_shift (fun k => binom p k * a ^ k * b ^ (p - k)) (p - 1)
    rw [← hp_succ] at hsh
    rw [hsh]
    simp [binom_zero_right]
  rw [hsplit]
  have hdvd : p ∣ sumNat (fun k => binom p (k + 1) * a ^ (k + 1) * b ^ (p - (k + 1))) (p - 1) := by
    apply dvd_sumNat
    intro k hk
    have hpb : p ∣ binom p (k + 1) := prime_dvd_binom hp (by omega) (by omega)
    rcases hpb with ⟨q, hq⟩
    refine ⟨q * a ^ (k + 1) * b ^ (p - (k + 1)), ?_⟩
    rw [hq, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_assoc]
  rcases hdvd with ⟨q, hq⟩
  rw [hq]
  have hrearr : b ^ p + p * q + a ^ p = (a ^ p + b ^ p) + p * q := by omega
  rw [hrearr, Nat.add_mul_mod_self_left]

/-- Theorem 3 (Pillar 1): Fermat's Little Theorem for EVERY prime p and ALL a : Nat. -/
theorem fp_fermat_little {p : Nat} (hp : IsPrime p) (a : Nat) :
    a ^ p % p = a % p := by
  induction a with
  | zero =>
    have hp1 : 1 ≤ p := by have := hp.1; omega
    have h0 : 0 ^ p = 0 := by
      cases p with
      | zero => omega
      | succ p' => rw [Nat.pow_succ]; simp
    rw [h0]
  | succ a ih =>
    rw [show a + 1 = a + 1 from rfl]
    rw [fp_freshman_dream hp a 1, Nat.one_pow]
    rw [Nat.add_mod, ih, ← Nat.add_mod]

/-- Modular inverse in F_p via Fermat's Little Theorem: a^{p-2} mod p. -/
def fpInv (p a : Nat) : Nat :=
  a ^ (p - 2) % p

theorem fpInv_lt {p : Nat} (hp : IsPrime p) (a : Nat) : fpInv p a < p :=
  Nat.mod_lt _ hp.pos

/-- Theorem 4 (Pillar 1): Exact field inverse for EVERY prime p and EVERY a with p ∤ a. -/
theorem fp_mul_inv_eq_one {p a : Nat} (hp : IsPrime p) (ha : ¬ (p ∣ a)) :
    (a * fpInv p a) % p = 1 := by
  have hp2 : 2 ≤ p := hp.1
  unfold fpInv
  rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
  have hpow : a * a ^ (p - 2) = a ^ (p - 1) := by
    have : p - 1 = (p - 2) + 1 := by omega
    rw [this, Nat.pow_succ, Nat.mul_comm]
  rw [hpow]
  -- Show p ∣ a * (a^(p-1) - 1) or directly via (a * a^(p-1)) % p = a % p
  have hflt : (a * a ^ (p - 1)) % p = a % p := by
    have : a * a ^ (p - 1) = a ^ p := by
      have hp1 : p = (p - 1) + 1 := by omega
      conv => rhs; rw [hp1]
      rw [Nat.pow_succ, Nat.mul_comm]
    rw [this]
    exact fp_fermat_little hp a
  have ha_pos : 0 < a := by
    cases a with
    | zero => exact False.elim (ha ⟨0, by simp⟩)
    | succ _ => exact Nat.succ_pos _
  have hpow_pos : 0 < a ^ (p - 1) := Nat.pow_pos ha_pos
  have hdvd_diff : p ∣ a * (a ^ (p - 1) - 1) := by
    have hmul_sub : a * (a ^ (p - 1) - 1) + a = a * a ^ (p - 1) := by
      rw [Nat.mul_sub_left_distrib, Nat.mul_one]
      have hge : a ≤ a * a ^ (p - 1) := Nat.le_mul_of_pos_right a hpow_pos
      omega
    have hmod_eq : (a * (a ^ (p - 1) - 1) + a) % p = a % p := by
      rw [hmul_sub]; exact hflt
    have hmod0 : (a * (a ^ (p - 1) - 1)) % p = 0 := by
      have h1 := Nat.add_mod (a * (a ^ (p - 1) - 1)) a p
      rw [h1] at hmod_eq
      have hlt1 : (a * (a ^ (p - 1) - 1)) % p < p := Nat.mod_lt _ hp.pos
      have hlt2 : a % p < p := Nat.mod_lt _ hp.pos
      by_cases hsum : (a * (a ^ (p - 1) - 1)) % p + a % p < p
      · rw [Nat.mod_eq_of_lt hsum] at hmod_eq; omega
      · have hsub : ((a * (a ^ (p - 1) - 1)) % p + a % p) % p =
            (a * (a ^ (p - 1) - 1)) % p + a % p - p := by
          rw [Nat.mod_eq_sub_mod (by omega)]
          exact Nat.mod_eq_of_lt (by omega)
        rw [hsub] at hmod_eq; omega
    exact Nat.dvd_of_mod_eq_zero hmod0
  cases hp.2 a (a ^ (p - 1) - 1) hdvd_diff with
  | inl hpa => exact False.elim (ha hpa)
  | inr hpd =>
    rcases hpd with ⟨q, hq⟩
    have heq : a ^ (p - 1) = p * q + 1 := by omega
    rw [heq, Nat.mul_comm p q, Nat.mul_add_mod_self_right]
    exact Nat.mod_eq_of_lt hp.gt_one

/-- Concrete primality checker for small/medium primes using divisor elimination. -/
theorem isPrime_of_dvd_all {p : Nat} (hp2 : 2 ≤ p)
    (hdiv : ∀ d, d ∣ p → d = 1 ∨ d = p) : IsPrime p := by
  refine ⟨hp2, ?_⟩
  intro a b hab
  -- Euclid's lemma via GCD: g = gcd p a divides p, so g = 1 or g = p
  have hgp : Nat.gcd p a ∣ p := Nat.gcd_dvd_left p a
  have hga : Nat.gcd p a ∣ a := Nat.gcd_dvd_right p a
  cases hdiv (Nat.gcd p a) hgp with
  | inr hgp_eq =>
    left
    rw [← hgp_eq]; exact hga
  | inl hcop =>
    right
    -- gcd(p, a) = 1 and p ∣ a * b ⟹ p ∣ b via Nat.Coprime.dvd_of_dvd_mul_left
    exact Nat.Coprime.dvd_of_dvd_mul_left hcop hab

/-! ============================================================================
    PILLAR 2: Formal Laurent Polynomials F_p[t, t⁻¹], Cauchy Multiplication,
              Frobenius f^p, Formal Derivative D, and Residue Res_0
    ============================================================================ -/

/-- Exact integer-indexed sum `∑_{k = lo}^{lo + len - 1} f k`. -/
def sumInt (f : Int → Nat) (lo : Int) : Nat → Nat
  | 0 => 0
  | n + 1 => sumInt f lo n + f (lo + (n : Int))

theorem sumInt_zero_of_all_zero {f : Int → Nat} {lo : Int} {n : Nat}
    (h : ∀ k : Int, lo ≤ k → k < lo + (n : Int) → f k = 0) :
    sumInt f lo n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumInt]
    rw [ih (fun k h1 h2 => h k h1 (by omega)), h (lo + (n : Int)) (by omega) (by omega)]

theorem sumInt_congr {f g : Int → Nat} {lo : Int} {n : Nat}
    (h : ∀ k : Int, lo ≤ k → k < lo + (n : Int) → f k = g k) :
    sumInt f lo n = sumInt g lo n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumInt]
    rw [ih (fun k h1 h2 => h k h1 (by omega)), h (lo + (n : Int)) (by omega) (by omega)]

theorem sumInt_mod_congr {p : Nat} {f g : Int → Nat} {lo : Int} {n : Nat}
    (h : ∀ k : Int, lo ≤ k → k < lo + (n : Int) → f k % p = g k % p) :
    sumInt f lo n % p = sumInt g lo n % p := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumInt]
    rw [Nat.add_mod, ih (fun k h1 h2 => h k h1 (by omega)),
        h (lo + (n : Int)) (by omega) (by omega), ← Nat.add_mod]

theorem sumInt_add (f g : Int → Nat) (lo : Int) (n : Nat) :
    sumInt (fun k => f k + g k) lo n = sumInt f lo n + sumInt g lo n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sumInt, ih]; omega

theorem sumInt_mul_left (c : Nat) (f : Int → Nat) (lo : Int) (n : Nat) :
    sumInt (fun k => c * f k) lo n = c * sumInt f lo n := by
  induction n with
  | zero => simp [sumInt]
  | succ n ih => simp only [sumInt, ih, Nat.mul_add]

theorem sumInt_mul_right (f : Int → Nat) (c : Nat) (lo : Int) (n : Nat) :
    sumInt (fun k => f k * c) lo n = sumInt f lo n * c := by
  induction n with
  | zero => simp [sumInt]
  | succ n ih => simp only [sumInt, ih, Nat.add_mul]

theorem sumInt_append (f : Int → Nat) (lo : Int) (n m : Nat) :
    sumInt f lo (n + m) = sumInt f lo n + sumInt f (lo + (n : Int)) m := by
  induction m with
  | zero => simp [sumInt]
  | succ m ih =>
    rw [← Nat.add_assoc]
    simp only [sumInt, ih]
    have hidx : lo + ((n + m : Nat) : Int) = lo + (n : Int) + (m : Int) := by omega
    rw [hidx]; omega

theorem sumInt_swap (f : Int → Int → Nat) (lo1 : Int) (n1 : Nat) (lo2 : Int) (n2 : Nat) :
    sumInt (fun i => sumInt (fun j => f i j) lo2 n2) lo1 n1 =
    sumInt (fun j => sumInt (fun i => f i j) lo1 n1) lo2 n2 := by
  induction n1 with
  | zero =>
    simp only [sumInt]
    symm
    exact sumInt_zero_of_all_zero (fun _ _ _ => rfl)
  | succ n1 ih =>
    simp only [sumInt]
    rw [ih, ← sumInt_add]

/-- Expanding the window of `sumInt` preserves the sum when `f` vanishes outside `[lo, lo + n)`. -/
theorem sumInt_expand {f : Int → Nat} {lo1 lo2 : Int} {n1 n2 : Nat}
    (hlo : lo2 ≤ lo1) (hhi : lo1 + (n1 : Int) ≤ lo2 + (n2 : Int))
    (hsupp : ∀ k : Int, k < lo1 ∨ lo1 + (n1 : Int) ≤ k → f k = 0) :
    sumInt f lo2 n2 = sumInt f lo1 n1 := by
  let a : Nat := Int.toNat (lo1 - lo2)
  let b : Nat := Int.toNat ((lo2 + (n2 : Int)) - (lo1 + (n1 : Int)))
  have ha : (a : Int) = lo1 - lo2 := by omega
  have hb : (b : Int) = (lo2 + (n2 : Int)) - (lo1 + (n1 : Int)) := by omega
  have hn2 : n2 = a + n1 + b := by omega
  rw [hn2, sumInt_append, sumInt_append]
  have h1 : sumInt f lo2 a = 0 :=
    sumInt_zero_of_all_zero (fun k _ hk => hsupp k (Or.inl (by omega)))
  have hlo_eq : lo2 + (a : Int) = lo1 := by omega
  have h3 : sumInt f (lo2 + ((a + n1 : Nat) : Int)) b = 0 :=
    sumInt_zero_of_all_zero (fun k hk _ => hsupp k (Or.inr (by omega)))
  rw [h1, hlo_eq, h3]; omega

/-- Reindexing `sumInt` by translation `k ↦ c - k`. -/
theorem sumInt_reflect (f : Int → Nat) (c lo : Int) (n : Nat) :
    sumInt (fun k => f (c - k)) lo n =
    sumInt f (c - (lo + (n : Int)) + 1) n := by
  induction n generalizing lo with
  | zero => rfl
  | succ n ih =>
    -- LHS = sumInt (c - ·) lo n + f (c - (lo + n))
    -- RHS = sumInt f (c - lo - n) (n + 1) = f (c - lo - n) + sumInt f (c - lo - n + 1) n
    change sumInt (fun k => f (c - k)) lo n + f (c - (lo + (n : Int))) =
           sumInt f (c - (lo + ((n + 1 : Nat) : Int)) + 1) (n + 1)
    rw [ih lo]
    have hsplit : sumInt f (c - (lo + ((n + 1 : Nat) : Int)) + 1) (n + 1) =
        sumInt f (c - (lo + ((n + 1 : Nat) : Int)) + 1) 1 +
        sumInt f ((c - (lo + ((n + 1 : Nat) : Int)) + 1) + (1 : Nat)) n := by
      have := sumInt_append f (c - (lo + ((n + 1 : Nat) : Int)) + 1) 1 n
      rw [Nat.add_comm 1 n] at this
      exact this
    rw [hsplit]
    simp only [sumInt, Nat.zero_add]
    have h1 : c - (lo + ((n + 1 : Nat) : Int)) + 1 + ((0 : Nat) : Int) = c - (lo + (n : Int)) := by omega
    have h2 : c - (lo + ((n + 1 : Nat) : Int)) + 1 + ((1 : Nat) : Int) = c - (lo + (n : Int)) + 1 := by omega
    rw [h1, h2]; omega

/-- Picking out a single nonzero term in `sumInt`. -/
theorem sumInt_single {f : Int → Nat} {lo k0 : Int} {n : Nat}
    (hk1 : lo ≤ k0) (hk2 : k0 < lo + (n : Int))
    (hzero : ∀ k : Int, k ≠ k0 → f k = 0) :
    sumInt f lo n = f k0 := by
  let a : Nat := Int.toNat (k0 - lo)
  let b : Nat := Int.toNat ((lo + (n : Int)) - (k0 + 1))
  have ha : (a : Int) = k0 - lo := by omega
  have hb : (b : Int) = (lo + (n : Int)) - (k0 + 1) := by omega
  have hn : n = a + 1 + b := by omega
  rw [hn, sumInt_append, sumInt_append]
  have h1 : sumInt f lo a = 0 :=
    sumInt_zero_of_all_zero (fun k _ hk => hzero k (by omega))
  have h2 : sumInt f (lo + (a : Int)) 1 = f k0 := by
    simp only [sumInt, Nat.zero_add]
    have : lo + (a : Int) + ((0 : Nat) : Int) = k0 := by omega
    rw [this]
  have h3 : sumInt f (lo + ((a + 1 : Nat) : Int)) b = 0 :=
    sumInt_zero_of_all_zero (fun k hk _ => hzero k (by omega))
  rw [h1, h2, h3]; omega

/-- Formal Laurent polynomial over F_p = Z/pZ with finite integer support `[lo, lo + span)`. -/
structure Laurent (p : Nat) where
  coeff : Int → Nat
  lo : Int
  span : Nat
  mod_lt : ∀ k : Int, coeff k < p
  supp : ∀ k : Int, k < lo ∨ lo + (span : Int) ≤ k → coeff k = 0

/-- Semantic equality of Laurent polynomials (identical coefficient function on all of Z). -/
def Laurent.Equiv {p : Nat} (f g : Laurent p) : Prop :=
  ∀ k : Int, f.coeff k = g.coeff k

theorem Laurent.Equiv.refl {p : Nat} (f : Laurent p) : f.Equiv f := fun _ => rfl
theorem Laurent.Equiv.symm {p : Nat} {f g : Laurent p} (h : f.Equiv g) : g.Equiv f :=
  fun k => (h k).symm
theorem Laurent.Equiv.trans {p : Nat} {f g h : Laurent p} (h1 : f.Equiv g) (h2 : g.Equiv h) :
    f.Equiv h := fun k => (h1 k).trans (h2 k)

/-- Zero Laurent polynomial. -/
def lZero {p : Nat} (hp : IsPrime p) : Laurent p where
  coeff := fun _ => 0
  lo := 0
  span := 0
  mod_lt := fun _ => hp.pos
  supp := fun _ _ => rfl

/-- Monomial `c * t^d` in F_p[t, t⁻¹]. -/
def lMono {p : Nat} (hp : IsPrime p) (c : Nat) (d : Int) : Laurent p where
  coeff := fun k => if k = d then c % p else 0
  lo := d
  span := 1
  mod_lt := fun k => by
    by_cases h : k = d
    · simp only [h, ↓reduceIte]; exact Nat.mod_lt c hp.pos
    · simp only [h, ↓reduceIte]; exact hp.pos
  supp := fun k hk => by
    have hne : k ≠ d := by omega
    simp [hne]

/-- Multiplicative identity `1 = t^0`. -/
def lOne {p : Nat} (hp : IsPrime p) : Laurent p := lMono hp 1 0

/-- Addition of Laurent polynomials. -/
def lAdd {p : Nat} (hp : IsPrime p) (f g : Laurent p) : Laurent p :=
  let lo' := min f.lo g.lo
  let hi' := max (f.lo + (f.span : Int)) (g.lo + (g.span : Int))
  { coeff := fun k => (f.coeff k + g.coeff k) % p
    lo := lo'
    span := Int.toNat (hi' - lo')
    mod_lt := fun _ => Nat.mod_lt _ hp.pos
    supp := fun k hk => by
      have hf : f.coeff k = 0 := by
        apply f.supp k
        cases hk with
        | inl h => exact Or.inl (by omega)
        | inr h => exact Or.inr (by omega)
      have hg : g.coeff k = 0 := by
        apply g.supp k
        cases hk with
        | inl h => exact Or.inl (by omega)
        | inr h => exact Or.inr (by omega)
      rw [hf, hg]; simp }

/-- Negation `-f` in F_p[t, t⁻¹]. -/
def lNeg {p : Nat} (hp : IsPrime p) (f : Laurent p) : Laurent p where
  coeff := fun k => (p - f.coeff k) % p
  lo := f.lo
  span := f.span
  mod_lt := fun _ => Nat.mod_lt _ hp.pos
  supp := fun k hk => by rw [f.supp k hk, Nat.sub_zero, Nat.mod_self]

/-- Subtraction `f - g`. -/
def lSub {p : Nat} (hp : IsPrime p) (f g : Laurent p) : Laurent p :=
  lAdd hp f (lNeg hp g)

/-- Scalar multiplication `c · f` in F_p[t, t⁻¹]. -/
def lScale {p : Nat} (hp : IsPrime p) (c : Nat) (f : Laurent p) : Laurent p where
  coeff := fun k => (c * f.coeff k) % p
  lo := f.lo
  span := f.span
  mod_lt := fun _ => Nat.mod_lt _ hp.pos
  supp := fun k hk => by rw [f.supp k hk, Nat.mul_zero, Nat.zero_mod]

/-- Exact Cauchy convolution multiplication in F_p[t, t⁻¹]. -/
def lMul {p : Nat} (hp : IsPrime p) (f g : Laurent p) : Laurent p where
  coeff := fun k => sumInt (fun i => f.coeff i * g.coeff (k - i)) f.lo f.span % p
  lo := f.lo + g.lo
  span := f.span + g.span
  mod_lt := fun _ => Nat.mod_lt _ hp.pos
  supp := fun k hk => by
    have h0 : sumInt (fun i => f.coeff i * g.coeff (k - i)) f.lo f.span = 0 := by
      apply sumInt_zero_of_all_zero
      intro i hi1 hi2
      have hg0 : g.coeff (k - i) = 0 := by
        apply g.supp (k - i)
        cases hk with
        | inl h => exact Or.inl (by omega)
        | inr h => exact Or.inr (by omega)
      rw [hg0, Nat.mul_zero]
    rw [h0, Nat.zero_mod]

/-- Helper: Cauchy sum is invariant under expanding the summation window beyond `f.supp`. -/
theorem lMul_coeff_expand {p : Nat} (hp : IsPrime p) (f g : Laurent p) (k : Int)
    (lo' : Int) (span' : Nat) (hlo : lo' ≤ f.lo) (hhi : f.lo + (f.span : Int) ≤ lo' + (span' : Int)) :
    (lMul hp f g).coeff k = sumInt (fun i => f.coeff i * g.coeff (k - i)) lo' span' % p := by
  change sumInt (fun i => f.coeff i * g.coeff (k - i)) f.lo f.span % p = _
  congr 1
  symm
  exact sumInt_expand hlo hhi (fun i hi => by rw [f.supp i hi, Nat.zero_mul])

theorem lAdd_comm {p : Nat} (hp : IsPrime p) (f g : Laurent p) :
    (lAdd hp f g).Equiv (lAdd hp g f) := by
  intro k; simp only [lAdd, Nat.add_comm]

theorem lAdd_assoc {p : Nat} (hp : IsPrime p) (f g h : Laurent p) :
    (lAdd hp (lAdd hp f g) h).Equiv (lAdd hp f (lAdd hp g h)) := by
  intro k
  simp only [lAdd]
  rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  conv => rhs; rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  rw [Nat.add_assoc]

theorem lAdd_zero_right {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lAdd hp f (lZero hp)).Equiv f := by
  intro k
  simp only [lAdd, lZero, Nat.add_zero]
  exact Nat.mod_eq_of_lt (f.mod_lt k)

theorem lAdd_neg_self {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lAdd hp f (lNeg hp f)).Equiv (lZero hp) := by
  intro k
  simp only [lAdd, lNeg, lZero]
  have hlt := f.mod_lt k
  rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
  have hsum : f.coeff k + (p - f.coeff k) = p := by omega
  rw [hsum, Nat.mod_self]

theorem lMul_congr {p : Nat} (hp : IsPrime p) {f1 f2 g1 g2 : Laurent p}
    (hf : f1.Equiv f2) (hg : g1.Equiv g2) :
    (lMul hp f1 g1).Equiv (lMul hp f2 g2) := by
  intro k
  let lo' := min f1.lo f2.lo
  let hi' := max (f1.lo + (f1.span : Int)) (f2.lo + (f2.span : Int))
  let sp' := Int.toNat (hi' - lo')
  rw [lMul_coeff_expand hp f1 g1 k lo' sp' (by omega) (by omega)]
  rw [lMul_coeff_expand hp f2 g2 k lo' sp' (by omega) (by omega)]
  congr 1
  apply sumInt_congr
  intro i _ _
  rw [hf i, hg (k - i)]

theorem lAdd_congr {p : Nat} (hp : IsPrime p) {f1 f2 g1 g2 : Laurent p}
    (hf : f1.Equiv f2) (hg : g1.Equiv g2) :
    (lAdd hp f1 g1).Equiv (lAdd hp f2 g2) := by
  intro k; simp only [lAdd, hf k, hg k]

theorem lMul_one_right {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lMul hp f (lOne hp)).Equiv f := by
  intro k
  change sumInt (fun i => f.coeff i * (if k - i = 0 then 1 % p else 0)) f.lo f.span % p = f.coeff k
  by_cases hmem : f.lo ≤ k ∧ k < f.lo + (f.span : Int)
  · have hsing := sumInt_single (f := fun i => f.coeff i * (if k - i = 0 then 1 % p else 0))
      hmem.1 hmem.2 (fun i hi => by
        have hne : k - i ≠ 0 := by omega
        simp [hne])
    rw [hsing]
    have hk0 : k - k = 0 := by omega
    simp only [hk0, ↓reduceIte, Nat.mod_eq_of_lt hp.gt_one, Nat.mul_one]
    exact Nat.mod_eq_of_lt (f.mod_lt k)
  · have hzero : sumInt (fun i => f.coeff i * (if k - i = 0 then 1 % p else 0)) f.lo f.span = 0 := by
      apply sumInt_zero_of_all_zero
      intro i h1 h2
      have hne : k - i ≠ 0 := by omega
      simp [hne]
    rw [hzero, Nat.zero_mod]
    symm
    apply f.supp k
    by_cases hlt : k < f.lo
    · exact Or.inl hlt
    · exact Or.inr (by omega)

/-- Theorem 5a (Pillar 2): Commutativity of Cauchy multiplication in F_p[t, t⁻¹]. -/
theorem lMul_comm {p : Nat} (hp : IsPrime p) (f g : Laurent p) :
    (lMul hp f g).Equiv (lMul hp g f) := by
  intro k
  -- Expand both to a common symmetric window covering f.supp and k - g.supp
  let loF := min f.lo (k - (g.lo + (g.span : Int)) + 1)
  let hiF := max (f.lo + (f.span : Int)) (k - g.lo + 1)
  let sp := Int.toNat (hiF - loF)
  have hloF : loF ≤ f.lo := by omega
  have hhiF : f.lo + (f.span : Int) ≤ loF + (sp : Int) := by omega
  rw [lMul_coeff_expand hp f g k loF sp hloF hhiF]
  have href : sumInt (fun i => f.coeff i * g.coeff (k - i)) loF sp =
      sumInt (fun j => g.coeff j * f.coeff (k - j)) (k - (loF + (sp : Int)) + 1) sp := by
    have h1 : sumInt (fun i => f.coeff i * g.coeff (k - i)) loF sp =
        sumInt (fun i => g.coeff (k - i) * f.coeff (k - (k - i))) loF sp := by
      apply sumInt_congr
      intro i _ _
      have : k - (k - i) = i := by omega
      rw [this, Nat.mul_comm]
    rw [h1]
    exact sumInt_reflect (fun j => g.coeff j * f.coeff (k - j)) k loF sp
  rw [href]
  have hloG : k - (loF + (sp : Int)) + 1 ≤ g.lo := by omega
  have hhiG : g.lo + (g.span : Int) ≤ (k - (loF + (sp : Int)) + 1) + (sp : Int) := by omega
  rw [← lMul_coeff_expand hp g f k (k - (loF + (sp : Int)) + 1) sp hloG hhiG]

/-- Theorem 5b (Pillar 2): Left distributivity of multiplication over addition in F_p[t, t⁻¹]. -/
theorem lMul_add {p : Nat} (hp : IsPrime p) (f g h : Laurent p) :
    (lMul hp f (lAdd hp g h)).Equiv (lAdd hp (lMul hp f g) (lMul hp f h)) := by
  intro k
  change sumInt (fun i => f.coeff i * ((g.coeff (k - i) + h.coeff (k - i)) % p)) f.lo f.span % p =
         (sumInt (fun i => f.coeff i * g.coeff (k - i)) f.lo f.span % p +
          sumInt (fun i => f.coeff i * h.coeff (k - i)) f.lo f.span % p) % p
  rw [← Nat.add_mod, ← sumInt_add]
  apply sumInt_mod_congr
  intro i _ _
  rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, Nat.mul_add]

theorem lAdd_mul {p : Nat} (hp : IsPrime p) (f g h : Laurent p) :
    (lMul hp (lAdd hp f g) h).Equiv (lAdd hp (lMul hp f h) (lMul hp g h)) :=
  (lMul_comm hp (lAdd hp f g) h).trans <|
    (lMul_add hp h f g).trans <|
      lAdd_congr hp (lMul_comm hp h f) (lMul_comm hp h g)

/-- Theorem 5c (Pillar 2): Associativity of Cauchy multiplication in F_p[t, t⁻¹]. -/
theorem lMul_assoc {p : Nat} (hp : IsPrime p) (f g h : Laurent p) :
    (lMul hp (lMul hp f g) h).Equiv (lMul hp f (lMul hp g h)) := by
  intro k
  -- LHS: ∑_{u ∈ supp(f·g)} (∑_{i ∈ supp(f)} f_i g_{u-i} % p) * h_{k-u} % p
  -- RHS: ∑_{i ∈ supp(f)} f_i * (∑_{j ∈ supp(g)} g_j h_{k-i-j} % p) % p
  change sumInt (fun u => (sumInt (fun i => f.coeff i * g.coeff (u - i)) f.lo f.span % p) * h.coeff (k - u))
           (f.lo + g.lo) (f.span + g.span) % p =
         sumInt (fun i => f.coeff i * (sumInt (fun j => g.coeff j * h.coeff (k - i - j)) g.lo g.span % p))
           f.lo f.span % p
  have hLHS : sumInt (fun u => (sumInt (fun i => f.coeff i * g.coeff (u - i)) f.lo f.span % p) * h.coeff (k - u))
                (f.lo + g.lo) (f.span + g.span) % p =
              sumInt (fun u => sumInt (fun i => f.coeff i * g.coeff (u - i) * h.coeff (k - u)) f.lo f.span)
                (f.lo + g.lo) (f.span + g.span) % p := by
    apply sumInt_mod_congr
    intro u _ _
    rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← sumInt_mul_right]
  have hRHS : sumInt (fun i => f.coeff i * (sumInt (fun j => g.coeff j * h.coeff (k - i - j)) g.lo g.span % p))
                f.lo f.span % p =
              sumInt (fun i => sumInt (fun j => f.coeff i * g.coeff j * h.coeff (k - i - j)) g.lo g.span)
                f.lo f.span % p := by
    apply sumInt_mod_congr
    intro i _ _
    rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← sumInt_mul_left]
    congr 1
    apply sumInt_congr
    intro j _ _
    rw [Nat.mul_assoc]
  rw [hLHS, hRHS, sumInt_swap]
  congr 1
  apply sumInt_congr
  intro i hi1 hi2
  -- Show ∑_{u ∈ [f.lo+g.lo, f.lo+g.lo+f.span+g.span)} f_i g_{u-i} h_{k-u}
  --    = ∑_{j ∈ [g.lo, g.lo+g.span)} f_i g_j h_{k-i-j}
  -- Reindex j = u - i via shifting window [g.lo + i, g.lo + i + g.span)
  have hshift : ∀ (lo : Int) (sp : Nat),
      sumInt (fun u => f.coeff i * g.coeff (u - i) * h.coeff (k - u)) (lo + i) sp =
      sumInt (fun j => f.coeff i * g.coeff j * h.coeff (k - i - j)) lo sp := by
    intro lo sp
    induction sp with
    | zero => rfl
    | succ sp ih =>
      simp only [sumInt, ih]
      have h1 : lo + i + (sp : Int) - i = lo + (sp : Int) := by omega
      have h2 : k - (lo + i + (sp : Int)) = k - i - (lo + (sp : Int)) := by omega
      rw [h1, h2]
  rw [← hshift g.lo g.span]
  exact sumInt_expand (by omega) (by omega) (fun u hu => by
    have hg0 : g.coeff (u - i) = 0 := g.supp (u - i) (by omega)
    rw [hg0, Nat.mul_zero, Nat.zero_mul])

/-- Power `f^n` in F_p[t, t⁻¹]. -/
def lPow {p : Nat} (hp : IsPrime p) (f : Laurent p) : Nat → Laurent p
  | 0 => lOne hp
  | n + 1 => lMul hp (lPow hp f n) f

theorem lPow_congr {p : Nat} (hp : IsPrime p) {f g : Laurent p} (h : f.Equiv g) (n : Nat) :
    (lPow hp f n).Equiv (lPow hp g n) := by
  induction n with
  | zero => exact Laurent.Equiv.refl _
  | succ n ih => exact lMul_congr hp ih h

theorem lMono_mul {p : Nat} (hp : IsPrime p) (c1 c2 : Nat) (d1 d2 : Int) :
    (lMul hp (lMono hp c1 d1) (lMono hp c2 d2)).Equiv (lMono hp (c1 * c2) (d1 + d2)) := by
  intro k
  simp only [lMul, lMono, sumInt, Nat.zero_add]
  have hidx : d1 + ((0 : Nat) : Int) = d1 := by omega
  rw [hidx]
  simp only [↓reduceIte]
  by_cases hk : k = d1 + d2
  · have hsub : k - d1 = d2 := by omega
    rw [hsub]
    simp only [hk, ↓reduceIte]
    rw [← Nat.mul_mod]
  · have hsub : k - d1 ≠ d2 := by omega
    simp only [hk, hsub, ↓reduceIte, Nat.mul_zero, Nat.zero_mod]

theorem lMono_pow {p : Nat} (hp : IsPrime p) (c : Nat) (d : Int) (n : Nat) :
    (lPow hp (lMono hp c d) n).Equiv (lMono hp (c ^ n) ((n : Int) * d)) := by
  induction n with
  | zero =>
    intro k; simp [lPow, lOne, lMono]
  | succ n ih =>
    have h1 := lMul_congr hp ih (Laurent.Equiv.refl (lMono hp c d))
    have h2 := lMono_mul hp (c ^ n) c ((n : Int) * d) d
    have h3 : (lMono hp (c ^ n * c) ((n : Int) * d + d)).Equiv
        (lMono hp (c ^ (n + 1)) (((n + 1 : Nat) : Int) * d)) := by
      intro k
      have hd : (n : Int) * d + d = ((n + 1 : Nat) : Int) * d := by
        rw [Int.natCast_add, Int.natCast_one, Int.add_mul, Int.one_mul]
      rw [Nat.pow_succ, hd]
    exact h1.trans (h2.trans h3)

/-- Finite sum of Laurent polynomials over `0 .. n-1`. -/
def lSum {p : Nat} (hp : IsPrime p) (F : Nat → Laurent p) : Nat → Laurent p
  | 0 => lZero hp
  | n + 1 => lAdd hp (lSum hp F n) (F n)

theorem lSum_coeff {p : Nat} (hp : IsPrime p) (F : Nat → Laurent p) (n : Nat) (k : Int) :
    (lSum hp F n).coeff k = sumNat (fun i => (F i).coeff k) n % p := by
  induction n with
  | zero => simp [lSum, lZero, sumNat]
  | succ n ih =>
    simp only [lSum, lAdd, sumNat, ih]
    rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]

theorem lScale_mul_left {p : Nat} (hp : IsPrime p) (c : Nat) (f g : Laurent p) :
    (lMul hp (lScale hp c f) g).Equiv (lScale hp c (lMul hp f g)) := by
  intro k
  change sumInt (fun i => ((c * f.coeff i) % p) * g.coeff (k - i)) f.lo f.span % p =
         (c * (sumInt (fun i => f.coeff i * g.coeff (k - i)) f.lo f.span % p)) % p
  rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← sumInt_mul_left]
  apply sumInt_mod_congr
  intro i _ _
  rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, Nat.mul_assoc]

theorem lScale_add {p : Nat} (hp : IsPrime p) (c1 c2 : Nat) (f : Laurent p) :
    (lScale hp (c1 + c2) f).Equiv (lAdd hp (lScale hp c1 f) (lScale hp c2 f)) := by
  intro k
  simp only [lScale, lAdd]
  rw [Nat.add_mul, Nat.add_mod]

theorem lScale_zero {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lScale hp 0 f).Equiv (lZero hp) := by
  intro k; simp [lScale, lZero]

theorem lScale_one {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lScale hp 1 f).Equiv f := by
  intro k; simp only [lScale, Nat.one_mul]; exact Nat.mod_eq_of_lt (f.mod_lt k)

theorem lScale_dvd_zero {p : Nat} (hp : IsPrime p) {c : Nat} (hc : p ∣ c) (f : Laurent p) :
    (lScale hp c f).Equiv (lZero hp) := by
  intro k
  rcases hc with ⟨q, hq⟩
  simp only [lScale, lZero, hq, Nat.mul_assoc, Nat.mul_mod_right]

theorem lMul_sum_right {p : Nat} (hp : IsPrime p) (F : Nat → Laurent p) (n : Nat) (g : Laurent p) :
    (lMul hp (lSum hp F n) g).Equiv (lSum hp (fun i => lMul hp (F i) g) n) := by
  induction n with
  | zero =>
    intro k
    simp only [lSum, lMul, lZero, sumInt, Nat.zero_mod]
  | succ n ih =>
    simp only [lSum]
    exact (lAdd_mul hp (lSum hp F n) (F n) g).trans (lAdd_congr hp ih (Laurent.Equiv.refl _))

/-- Binomial theorem in the Laurent polynomial ring F_p[t, t⁻¹]. -/
theorem laurent_binomial_theorem {p : Nat} (hp : IsPrime p) (f g : Laurent p) (n : Nat) :
    (lPow hp (lAdd hp f g) n).Equiv
      (lSum hp (fun k => lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) (n + 1)) := by
  induction n with
  | zero =>
    intro k
    simp only [lPow, lSum, lAdd, lZero, lScale, binom, Nat.sub_self, Nat.one_mul, Nat.zero_add]
    have h1 := lMul_one_right hp (lOne hp) k
    rw [h1, Nat.mod_eq_of_lt ((lOne hp).mod_lt k), Nat.mod_eq_of_lt ((lOne hp).mod_lt k)]
  | succ n ih =>
    -- Expand (f+g)^{n+1} = (f+g)^n * f + (f+g)^n * g via ih
    have hstep1 : (lPow hp (lAdd hp f g) (n + 1)).Equiv
        (lAdd hp (lMul hp (lSum hp (fun k => lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) (n + 1)) f)
                 (lMul hp (lSum hp (fun k => lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) (n + 1)) g)) :=
      (lMul_congr hp ih (Laurent.Equiv.refl _)).trans (lMul_add hp _ f g)
    -- Push * f and * g inside lSum
    have hF := lMul_sum_right hp (fun k => lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) (n + 1) f
    have hG := lMul_sum_right hp (fun k => lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) (n + 1) g
    -- Compare coefficients directly at every degree d : Int
    intro d
    rw [hstep1 d]
    simp only [lAdd]
    rw [hF d, hG d, lSum_coeff, lSum_coeff, lSum_coeff]
    rw [Nat.add_mod, Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod]
    -- Simplify individual summands
    have htermF : ∀ k, k < n + 1 →
        (lMul hp (lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) f).coeff d =
        (lScale hp (binom n k) (lMul hp (lPow hp f (k + 1)) (lPow hp g (n - k)))).coeff d := by
      intro k _
      have ha : (lMul hp (lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) f).Equiv
          (lScale hp (binom n k) (lMul hp (lMul hp (lPow hp f k) (lPow hp g (n - k))) f)) :=
        lScale_mul_left hp _ _ _
      have hb : (lMul hp (lMul hp (lPow hp f k) (lPow hp g (n - k))) f).Equiv
          (lMul hp (lPow hp f (k + 1)) (lPow hp g (n - k))) :=
        (lMul_assoc hp _ _ _).trans <|
          (lMul_congr hp (Laurent.Equiv.refl _) (lMul_comm hp _ _)).trans <|
            (lMul_assoc hp _ _ _).symm
      rw [ha d]
      simp only [lScale, hb d]
    have htermG : ∀ k, k < n + 1 →
        (lMul hp (lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) g).coeff d =
        (lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n + 1 - k)))).coeff d := by
      intro k hk
      have ha : (lMul hp (lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n - k)))) g).Equiv
          (lScale hp (binom n k) (lMul hp (lMul hp (lPow hp f k) (lPow hp g (n - k))) g)) :=
        lScale_mul_left hp _ _ _
      have hsub : n + 1 - k = (n - k) + 1 := by omega
      have hb : (lMul hp (lMul hp (lPow hp f k) (lPow hp g (n - k))) g).Equiv
          (lMul hp (lPow hp f k) (lPow hp g (n + 1 - k))) := by
        rw [hsub]
        exact lMul_assoc hp (lPow hp f k) (lPow hp g (n - k)) g
      rw [ha d]
      simp only [lScale, hb d]
    rw [sumNat_congr htermF, sumNat_congr htermG]
    -- Now combine sums just like in Nat binomial theorem, modulo p!
    let T : Nat → Nat := fun k => (lMul hp (lPow hp f k) (lPow hp g (n + 1 - k))).coeff d
    have hLsplit : sumNat (fun k => (lScale hp (binom n k) (lMul hp (lPow hp f (k + 1)) (lPow hp g (n - k)))).coeff d) (n + 1) % p =
        (sumNat (fun k => binom n k * T (k + 1)) n + T (n + 1)) % p := by
      simp only [sumNat, lScale, binom_self, Nat.one_mul]
      have hlast : (lMul hp (lPow hp f (n + 1)) (lPow hp g (n - n))).coeff d = T (n + 1) := by
        simp [T]
      rw [hlast]
      rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
      have hmod : ∀ m (F : Nat → Nat), sumNat (fun i => F i % p) m % p = sumNat F m % p := by
        intro m F
        induction m with
        | zero => rfl
        | succ m ihm =>
          simp only [sumNat]
          rw [Nat.add_mod, ihm, Nat.mod_mod, ← Nat.add_mod]
      have hsub_eq : ∀ k, k < n →
          (binom n k * (lMul hp (lPow hp f (k + 1)) (lPow hp g (n - k))).coeff d) % p =
          (binom n k * T (k + 1)) % p := by
        intro k _
        have : n + 1 - (k + 1) = n - k := by omega
        simp [T, this]
      have hLHS_mod : sumNat (fun k => (binom n k * (lMul hp (lPow hp f (k + 1)) (lPow hp g (n - k))).coeff d) % p) n % p =
          sumNat (fun k => binom n k * T (k + 1)) n % p := by
        rw [sumNat_congr hsub_eq]
        exact hmod n (fun k => binom n k * T (k + 1))
      rw [Nat.add_mod, hLHS_mod, ← Nat.add_mod]
    have hRsplit : sumNat (fun k => (lScale hp (binom n k) (lMul hp (lPow hp f k) (lPow hp g (n + 1 - k)))).coeff d) (n + 1) % p =
        (T 0 + sumNat (fun k => binom n (k + 1) * T (k + 1)) n) % p := by
      rw [sumNat_shift]
      simp only [lScale, binom_zero_right, Nat.one_mul]
      have h0 : (lMul hp (lPow hp f 0) (lPow hp g (n + 1 - 0))).coeff d = T 0 := by simp [T]
      rw [h0]
      rw [Nat.add_mod, Nat.mod_mod]
      have hmod : ∀ m (F : Nat → Nat), sumNat (fun i => F i % p) m % p = sumNat F m % p := by
        intro m F
        induction m with
        | zero => rfl
        | succ m ihm =>
          simp only [sumNat]
          rw [Nat.add_mod, ihm, Nat.mod_mod, ← Nat.add_mod]
      have := hmod n (fun k => binom n (k + 1) * T (k + 1))
      rw [this, ← Nat.add_mod]
    have hRHSsplit : sumNat (fun k => (lScale hp (binom (n + 1) k) (lMul hp (lPow hp f k) (lPow hp g (n + 1 - k)))).coeff d) (n + 2) % p =
        (T 0 + sumNat (fun k => (binom n k + binom n (k + 1)) * T (k + 1)) n + T (n + 1)) % p := by
      have hmod : ∀ m (F : Nat → Nat), sumNat (fun i => F i % p) m % p = sumNat F m % p := by
        intro m F
        induction m with
        | zero => rfl
        | succ m ihm =>
          simp only [sumNat]
          rw [Nat.add_mod, ihm, Nat.mod_mod, ← Nat.add_mod]
      change sumNat (fun k => (binom (n + 1) k * T k) % p) (n + 2) % p = _
      rw [hmod]
      congr 1
      change sumNat (fun k => binom (n + 1) k * T k) (n + 1) + binom (n + 1) (n + 1) * T (n + 1) = _
      simp only [binom_self, Nat.one_mul]
      congr 1
      rw [sumNat_shift]
      simp only [binom_zero_right, Nat.one_mul]
      congr 1
    rw [Nat.add_mod, hLsplit, hRsplit, ← Nat.add_mod, hRHSsplit]
    have hcomb : sumNat (fun k => (binom n k + binom n (k + 1)) * T (k + 1)) n =
        sumNat (fun k => binom n k * T (k + 1)) n +
        sumNat (fun k => binom n (k + 1) * T (k + 1)) n := by
      rw [← sumNat_add]
      apply sumNat_congr
      intro k _; rw [Nat.add_mul]
    rw [hcomb]
    congr 1
    omega

/-- Freshman's Dream in the Laurent polynomial ring F_p[t, t⁻¹]: (f + g)^p ≡ f^p + g^p. -/
theorem laurent_freshman_dream {p : Nat} (hp : IsPrime p) (f g : Laurent p) :
    (lPow hp (lAdd hp f g) p).Equiv (lAdd hp (lPow hp f p) (lPow hp g p)) := by
  have hp2 : 2 ≤ p := hp.1
  intro d
  rw [laurent_binomial_theorem hp f g p d, lSum_coeff]
  let S : Nat → Nat := fun k =>
    (lScale hp (binom p k) (lMul hp (lPow hp f k) (lPow hp g (p - k)))).coeff d
  have hsplit : sumNat S (p + 1) =
      S 0 + sumNat (fun k => S (k + 1)) (p - 1) + S p := by
    have hlast : sumNat S (p + 1) = sumNat S p + S p := rfl
    rw [hlast]; congr 1
    have hp_s : p = (p - 1) + 1 := by omega
    conv => lhs; rw [hp_s]
    rw [sumNat_shift]
  rw [hsplit]
  have hmid : sumNat (fun k => S (k + 1)) (p - 1) = 0 := by
    apply sumNat_zero_of_all_zero
    intro k hk
    have hpb : p ∣ binom p (k + 1) := prime_dvd_binom hp (by omega) (by omega)
    exact lScale_dvd_zero hp hpb _ d
  rw [hmid, Nat.add_zero]
  have hS0 : S 0 = (lPow hp g p).coeff d := by
    simp only [S, binom_zero_right, Nat.sub_zero, lPow]
    have h1 := lScale_one hp (lMul hp (lOne hp) (lPow hp g p)) d
    have h2 := (lMul_comm hp (lOne hp) (lPow hp g p)).trans (lMul_one_right hp (lPow hp g p)) d
    rw [h1, h2]
  have hSp : S p = (lPow hp f p).coeff d := by
    simp only [S, binom_self, Nat.sub_self, lPow]
    have h1 := lScale_one hp (lMul hp (lPow hp f p) (lOne hp)) d
    have h2 := lMul_one_right hp (lPow hp f p) d
    rw [h1, h2]
  rw [hS0, hSp, Nat.add_comm]
  rfl

/-- Frobenius endomorphism `f^(p)(t) = ∑_k f_k t^{pk}` on F_p[t, t⁻¹]. -/
def lFrob {p : Nat} (hp : IsPrime p) (f : Laurent p) : Laurent p where
  coeff := fun k => if k % (p : Int) = 0 then f.coeff (k / (p : Int)) else 0
  lo := (p : Int) * f.lo
  span := p * f.span
  mod_lt := fun k => by
    by_cases h : k % (p : Int) = 0
    · simp only [h, ↓reduceIte]; exact f.mod_lt _
    · simp only [h, ↓reduceIte]; exact hp.pos
  supp := fun k hk => by
    by_cases h : k % (p : Int) = 0
    · simp only [h, ↓reduceIte]
      have hp_pos : (0 : Int) < (p : Int) := by have := hp.pos; omega
      have hmul : (p : Int) * (k / (p : Int)) = k := by
        have := Int.mul_ediv_add_emod k (p : Int)
        omega
      apply f.supp (k / (p : Int))
      cases hk with
      | inl hlt =>
        left
        by_cases hge : f.lo ≤ k / (p : Int)
        · have : (p : Int) * f.lo ≤ (p : Int) * (k / (p : Int)) :=
            Int.mul_le_mul_of_nonneg_left hge (by omega)
          omega
        · omega
      | inr hge =>
        right
        by_cases hlt : k / (p : Int) < f.lo + (f.span : Int)
        · have hle : k / (p : Int) + 1 ≤ f.lo + (f.span : Int) := by omega
          have h1 : (p : Int) * (k / (p : Int) + 1) ≤ (p : Int) * (f.lo + (f.span : Int)) :=
            Int.mul_le_mul_of_nonneg_left hle (by omega)
          have h2 : (p : Int) * (f.lo + (f.span : Int)) = (p : Int) * f.lo + ((p * f.span : Nat) : Int) := by
            rw [Int.mul_add, Int.natCast_mul]
          have h3 : (p : Int) * (k / (p : Int) + 1) = k + (p : Int) := by
            rw [Int.mul_add, Int.mul_one, hmul]
          omega
        · omega
    · simp [h]

theorem lFrob_add {p : Nat} (hp : IsPrime p) (f g : Laurent p) :
    (lFrob hp (lAdd hp f g)).Equiv (lAdd hp (lFrob hp f) (lFrob hp g)) := by
  intro k
  simp only [lFrob, lAdd]
  by_cases h : k % (p : Int) = 0
  · simp [h]
  · simp [h]

/-- Exact monomial decomposition of any Laurent polynomial over its support window. -/
theorem laurent_eq_sum_monomials {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    f.Equiv (lSum hp (fun i => lMono hp (f.coeff (f.lo + (i : Int))) (f.lo + (i : Int))) f.span) := by
  intro k
  rw [lSum_coeff]
  by_cases hmem : f.lo ≤ k ∧ k < f.lo + (f.span : Int)
  · let idx : Nat := Int.toNat (k - f.lo)
    have hidx_lt : idx < f.span := by omega
    have hidx_eq : f.lo + (idx : Int) = k := by omega
    have hsing := sumNat_single
      (f := fun i => (lMono hp (f.coeff (f.lo + (i : Int))) (f.lo + (i : Int))).coeff k)
      hidx_lt
      (fun i _ hne => by
        have hne' : k ≠ f.lo + (i : Int) := by omega
        simp [lMono, hne'])
    rw [hsing]
    simp only [lMono, hidx_eq, ↓reduceIte]
    rw [Nat.mod_eq_of_lt (f.mod_lt k), Nat.mod_eq_of_lt (f.mod_lt k)]
  · have hzero : sumNat (fun i => (lMono hp (f.coeff (f.lo + (i : Int))) (f.lo + (i : Int))).coeff k) f.span = 0 := by
      apply sumNat_zero_of_all_zero
      intro i hi
      have hne : k ≠ f.lo + (i : Int) := by omega
      simp [lMono, hne]
    rw [hzero, Nat.zero_mod]
    apply f.supp k
    by_cases hlt : k < f.lo
    · exact Or.inl hlt
    · exact Or.inr (by omega)

/-- Theorem 6 (Pillar 2): Exact Frobenius identity `(f(t))^p ≡ f^(p)(t) = ∑ f_k t^{pk}`
    for EVERY prime p and EVERY Laurent polynomial f ∈ F_p[t, t⁻¹]. -/
theorem lPow_prime_eq_lFrob {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lPow hp f p).Equiv (lFrob hp f) := by
  -- Prove for any finite sum of monomials first
  have hsum : ∀ (n : Nat) (F : Nat → Laurent p),
      (∀ i, (lPow hp (F i) p).Equiv (lFrob hp (F i))) →
      (lPow hp (lSum hp F n) p).Equiv (lFrob hp (lSum hp F n)) := by
    intro n F hF
    induction n with
    | zero =>
      intro k
      have h0 : ∀ n, 1 ≤ n → (lPow hp (lZero hp) n).Equiv (lZero hp) := by
        intro n hn
        cases n with
        | zero => omega
        | succ n' =>
          intro d
          change sumInt (fun i => (lPow hp (lZero hp) n').coeff i * (lZero hp).coeff (d - i))
                   (lPow hp (lZero hp) n').lo (lPow hp (lZero hp) n').span % p = 0
          have hz : sumInt (fun i => (lPow hp (lZero hp) n').coeff i * (lZero hp).coeff (d - i))
              (lPow hp (lZero hp) n').lo (lPow hp (lZero hp) n').span = 0 :=
            sumInt_zero_of_all_zero (fun _ _ _ => Nat.mul_zero _)
          rw [hz, Nat.zero_mod]
      simp only [lSum]
      rw [h0 p (by have := hp.1; omega) k]
      simp only [lFrob, lZero]
      split <;> rfl
    | succ n ih =>
      simp only [lSum]
      exact (laurent_freshman_dream hp (lSum hp F n) (F n)).trans <|
        (lAdd_congr hp ih (hF n)).trans (lFrob_add hp (lSum hp F n) (F n)).symm
  -- Prove for every monomial `lMono hp c d` using Fermat's Little Theorem!
  have hmono : ∀ (c : Nat) (d : Int),
      (lPow hp (lMono hp c d) p).Equiv (lFrob hp (lMono hp c d)) := by
    intro c d k
    rw [lMono_pow hp c d p k]
    simp only [lMono, lFrob]
    by_cases hk : k = (p : Int) * d
    · have hmod : ((p : Int) * d) % (p : Int) = 0 := Int.mul_emod_right _ _
      have hp0 : (p : Int) ≠ 0 := by have := hp.pos; omega
      have hdiv : ((p : Int) * d) / (p : Int) = d := Int.mul_ediv_cancel_left d hp0
      rw [hk]
      simp only [hmod, hdiv, ↓reduceIte]
      exact fp_fermat_little hp c
    · simp only [hk, ↓reduceIte]
      by_cases hmod : k % (p : Int) = 0
      · simp only [hmod, ↓reduceIte]
        have hne : k / (p : Int) ≠ d := by
          intro heq
          have hmul : (p : Int) * (k / (p : Int)) = k := by
            have := Int.mul_ediv_add_emod k (p : Int)
            omega
          rw [heq] at hmul
          exact hk hmul.symm
        simp [hne]
      · simp [hmod]
  -- Combine via laurent_eq_sum_monomials!
  have hdec := laurent_eq_sum_monomials hp f
  have h1 := lPow_congr hp hdec p
  have h2 := hsum f.span (fun i => lMono hp (f.coeff (f.lo + (i : Int))) (f.lo + (i : Int)))
    (fun i => hmono _ _)
  have h3 : (lFrob hp (lSum hp (fun i => lMono hp (f.coeff (f.lo + (i : Int))) (f.lo + (i : Int))) f.span)).Equiv (lFrob hp f) := by
    intro k
    simp only [lFrob]
    by_cases hm : k % (p : Int) = 0
    · simp only [hm, ↓reduceIte]; exact (hdec (k / (p : Int))).symm
    · simp [hm]
  exact h1.trans (h2.trans h3)

/-- Helper: integer residue `(k % p)` as a `Nat < p`. -/
def intModNat (k : Int) (p : Nat) : Nat :=
  Int.toNat (k % (p : Int))

theorem intModNat_lt {p : Nat} (hp : IsPrime p) (k : Int) : intModNat k p < p := by
  unfold intModNat
  have hp_pos : (0 : Int) < (p : Int) := by have := hp.pos; omega
  have h1 : 0 ≤ k % (p : Int) := Int.emod_nonneg k (by omega)
  have h2 : k % (p : Int) < (p : Int) := Int.emod_lt_of_pos k hp_pos
  omega

theorem intModNat_add {p : Nat} (hp : IsPrime p) (a b : Int) :
    intModNat (a + b) p = (intModNat a p + intModNat b p) % p := by
  unfold intModNat
  have hp_pos : (0 : Int) < (p : Int) := by have := hp.pos; omega
  have ha0 := Int.emod_nonneg a (by omega : (p : Int) ≠ 0)
  have hb0 := Int.emod_nonneg b (by omega : (p : Int) ≠ 0)
  have hab0 := Int.emod_nonneg (a + b) (by omega : (p : Int) ≠ 0)
  have h1 : (a + b) % (p : Int) = (a % (p : Int) + b % (p : Int)) % (p : Int) := Int.add_emod a b (p : Int)
  have hcast : ((Int.toNat (a % (p : Int)) + Int.toNat (b % (p : Int)) : Nat) : Int) =
      a % (p : Int) + b % (p : Int) := by omega
  have hmod_cast : (((Int.toNat (a % (p : Int)) + Int.toNat (b % (p : Int))) % p : Nat) : Int) =
      (a % (p : Int) + b % (p : Int)) % (p : Int) := by
    rw [Int.natCast_emod, hcast]
  omega

/-- Formal derivative `D(f)(t) = ∑_k (k mod p) f_k t^{k-1}` on F_p[t, t⁻¹]. -/
def lDeriv {p : Nat} (hp : IsPrime p) (f : Laurent p) : Laurent p where
  coeff := fun m => (intModNat (m + 1) p * f.coeff (m + 1)) % p
  lo := f.lo - 1
  span := f.span
  mod_lt := fun _ => Nat.mod_lt _ hp.pos
  supp := fun m hm => by
    have hf0 : f.coeff (m + 1) = 0 := f.supp (m + 1) (by omega)
    rw [hf0, Nat.mul_zero, Nat.zero_mod]

/-- Formal residue `Res_0(f dt) = [t⁻¹] f = f.coeff (-1)`. -/
def lRes {p : Nat} (f : Laurent p) : Nat := f.coeff (-1)

/-- Theorem 7 (Pillar 2): Exact Leibniz product rule `D(f · g) ≡ D(f) · g + f · D(g)`. -/
theorem lDeriv_leibniz {p : Nat} (hp : IsPrime p) (f g : Laurent p) :
    (lDeriv hp (lMul hp f g)).Equiv
      (lAdd hp (lMul hp (lDeriv hp f) g) (lMul hp f (lDeriv hp g))) := by
  intro m
  -- Expand D(f · g) at degree m:
  -- = intModNat (m + 1) p * (∑_{i ∈ supp(f)} f_i g_{m+1-i}) % p
  -- Split m + 1 = i + (m + 1 - i) mod p!
  change (intModNat (m + 1) p *
           (sumInt (fun i => f.coeff i * g.coeff (m + 1 - i)) f.lo f.span % p)) % p =
         (sumInt (fun j => ((intModNat (j + 1) p * f.coeff (j + 1)) % p) * g.coeff (m - j)) (f.lo - 1) f.span % p +
          sumInt (fun i => f.coeff i * ((intModNat (m - i + 1) p * g.coeff (m - i + 1)) % p)) f.lo f.span % p) % p
  -- Reindex the first RHS sum by i = j + 1:
  have hshift : ∀ (lo : Int) (sp : Nat),
      sumInt (fun j => ((intModNat (j + 1) p * f.coeff (j + 1)) % p) * g.coeff (m - j)) (lo - 1) sp =
      sumInt (fun i => ((intModNat i p * f.coeff i) % p) * g.coeff (m + 1 - i)) lo sp := by
    intro lo sp
    induction sp with
    | zero => rfl
    | succ sp ih =>
      simp only [sumInt, ih]
      have h1 : lo - 1 + (sp : Int) + 1 = lo + (sp : Int) := by omega
      have h2 : m - (lo - 1 + (sp : Int)) = m + 1 - (lo + (sp : Int)) := by omega
      rw [h1, h2]
  rw [hshift f.lo f.span]
  rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← sumInt_mul_left]
  rw [← Nat.add_mod, ← sumInt_add]
  apply sumInt_mod_congr
  intro i _ _
  have hsplit : m + 1 = i + (m + 1 - i) := by omega
  have hsub : m - i + 1 = m + 1 - i := by omega
  rw [hsub]
  -- Both sides mod p equal `(intModNat i p + intModNat (m + 1 - i) p) * f_i * g_{m+1-i} % p`
  have hL : (intModNat (m + 1) p * (f.coeff i * g.coeff (m + 1 - i))) % p =
      ((intModNat i p + intModNat (m + 1 - i) p) * (f.coeff i * g.coeff (m + 1 - i))) % p := by
    have hm1 : intModNat (m + 1) p = (intModNat i p + intModNat (m + 1 - i) p) % p := by
      rw [hsplit, intModNat_add hp i (m + 1 - i)]
      have : i + (m + 1 - i) - i = m + 1 - i := by omega
      rw [this]
    rw [hm1, Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod]
  rw [hL, Nat.add_mul, Nat.add_mod]
  conv => rhs; rw [Nat.add_mod]
  congr 1; congr 1
  · conv => rhs; rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, Nat.mul_assoc]
  · conv => rhs; rw [Nat.mul_mod (f.coeff i), Nat.mod_mod, ← Nat.mul_mod]
    have hcomm : f.coeff i * (intModNat (m + 1 - i) p * g.coeff (m + 1 - i)) =
        intModNat (m + 1 - i) p * (f.coeff i * g.coeff (m + 1 - i)) := by
      rw [← Nat.mul_assoc, Nat.mul_comm (f.coeff i), Nat.mul_assoc]
    rw [hcomm]

/-- Theorem 8 (Pillar 2): Exact kernel of formal derivative:
    `D(f) ≡ 0 ↔ ∃ g, f ≡ g^p` (exact p-th powers in F_p[t, t⁻¹]). -/
theorem lDeriv_ker_iff_frob {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lDeriv hp f).Equiv (lZero hp) ↔ ∃ g : Laurent p, f.Equiv (lPow hp g p) := by
  constructor
  · intro hker
    -- Construct g(m) = f(p * m)!
    have hp_pos : (0 : Int) < (p : Int) := by have := hp.pos; omega
    let loG : Int := f.lo / (p : Int) - 1
    let hiG : Int := (f.lo + (f.span : Int)) / (p : Int) + 2
    let g : Laurent p :=
      { coeff := fun m => f.coeff ((p : Int) * m)
        lo := loG
        span := Int.toNat (hiG - loG)
        mod_lt := fun m => f.mod_lt _
        supp := fun m hm => by
          apply f.supp ((p : Int) * m)
          have hdiv1 := Int.mul_ediv_add_emod f.lo (p : Int)
          have hmod1_0 := Int.emod_nonneg f.lo (by omega : (p : Int) ≠ 0)
          have hmod1_p := Int.emod_lt_of_pos f.lo hp_pos
          have hdiv2 := Int.mul_ediv_add_emod (f.lo + (f.span : Int)) (p : Int)
          have hmod2_0 := Int.emod_nonneg (f.lo + (f.span : Int)) (by omega : (p : Int) ≠ 0)
          have hmod2_p := Int.emod_lt_of_pos (f.lo + (f.span : Int)) hp_pos
          cases hm with
          | inl hlt =>
            left
            have hle : m + 1 ≤ f.lo / (p : Int) - 1 := by omega
            have hmul : (p : Int) * (m + 1) ≤ (p : Int) * (f.lo / (p : Int) - 1) :=
              Int.mul_le_mul_of_nonneg_left hle (by omega)
            rw [Int.mul_add, Int.mul_one, Int.mul_sub, Int.mul_one] at hmul
            omega
          | inr hge =>
            right
            have hle : (f.lo + (f.span : Int)) / (p : Int) + 2 ≤ m := by omega
            have hmul : (p : Int) * ((f.lo + (f.span : Int)) / (p : Int) + 2) ≤ (p : Int) * m :=
              Int.mul_le_mul_of_nonneg_left hle (by omega)
            rw [Int.mul_add] at hmul
            have h2p : (p : Int) * 2 = (p : Int) + (p : Int) := by omega
            omega }
    refine ⟨g, fun k => ?_⟩
    rw [lPow_prime_eq_lFrob hp g k]
    simp only [lFrob, g]
    by_cases hm : k % (p : Int) = 0
    · simp only [hm, ↓reduceIte]
      have hmul : (p : Int) * (k / (p : Int)) = k := by
        have := Int.mul_ediv_add_emod k (p : Int)
        omega
      rw [hmul]
    · simp only [hm, ↓reduceIte]
      -- From D(f) ≡ 0 at degree k - 1, (intModNat k p * f.coeff k) % p = 0
      have hdk := hker (k - 1)
      simp only [lDeriv, lZero] at hdk
      have hk1 : k - 1 + 1 = k := by omega
      rw [hk1] at hdk
      have hdvd : p ∣ intModNat k p * f.coeff k := Nat.dvd_of_mod_eq_zero hdk
      have hpos : 0 < intModNat k p := by
        unfold intModNat
        have h0 := Int.emod_nonneg k (by omega : (p : Int) ≠ 0)
        omega
      have hlt : intModNat k p < p := intModNat_lt hp k
      cases hp.2 (intModNat k p) (f.coeff k) hdvd with
      | inl hpm => exact False.elim (IsPrime.not_dvd_of_pos_lt hpos hlt hpm)
      | inr hpf =>
        have hf_lt := f.mod_lt k
        cases hf0 : f.coeff k with
        | zero => rfl
        | succ c =>
          rw [hf0] at hpf hf_lt
          exact False.elim (IsPrime.not_dvd_of_pos_lt (Nat.succ_pos c) hf_lt hpf)
  · rintro ⟨g, hfg⟩ m
    simp only [lDeriv, lZero]
    rw [hfg (m + 1), lPow_prime_eq_lFrob hp g (m + 1)]
    simp only [lFrob]
    by_cases hm : (m + 1) % (p : Int) = 0
    · simp only [hm, ↓reduceIte]
      have hz : intModNat (m + 1) p = 0 := by unfold intModNat; rw [hm]; rfl
      rw [hz, Nat.zero_mul, Nat.zero_mod]
    · simp only [hm, ↓reduceIte, Nat.mul_zero, Nat.zero_mod]

/-- Theorem 9 (Pillar 2): Residue annihilation of exact derivatives: `Res_0(D(f) dt) = 0`. -/
theorem lRes_deriv_eq_zero {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    lRes (lDeriv hp f) = 0 := by
  simp only [lRes, lDeriv]
  have h0 : (-1 : Int) + 1 = 0 := by omega
  rw [h0]
  have hz : intModNat 0 p = 0 := by unfold intModNat; simp
  rw [hz, Nat.zero_mul, Nat.zero_mod]

/-! ============================================================================
    PILLAR 3: The Characteristic-p Cartier Operator C_p, Exact Sequence,
              Pole-Order Contraction, and Finite-Step Simple-Pole Stabilization
    ============================================================================ -/

/-- The characteristic-p Cartier operator `C_p : F_p[t, t⁻¹] dt → F_p[t, t⁻¹] dt`:
    `(C_p f)(m) = f(p * m + (p - 1))`. -/
def lCartier {p : Nat} (hp : IsPrime p) (f : Laurent p) : Laurent p :=
  let loC : Int := f.lo / (p : Int) - 2
  let hiC : Int := (f.lo + (f.span : Int)) / (p : Int) + 2
  { coeff := fun m => f.coeff ((p : Int) * m + ((p - 1 : Nat) : Int))
    lo := loC
    span := Int.toNat (hiC - loC)
    mod_lt := fun m => f.mod_lt _
    supp := fun m hm => by
      have hp_pos : (0 : Int) < (p : Int) := by have := hp.pos; omega
      have hdiv1 := Int.mul_ediv_add_emod f.lo (p : Int)
      have hmod1_0 := Int.emod_nonneg f.lo (by omega : (p : Int) ≠ 0)
      have hmod1_p := Int.emod_lt_of_pos f.lo hp_pos
      have hdiv2 := Int.mul_ediv_add_emod (f.lo + (f.span : Int)) (p : Int)
      have hmod2_0 := Int.emod_nonneg (f.lo + (f.span : Int)) (by omega : (p : Int) ≠ 0)
      have hmod2_p := Int.emod_lt_of_pos (f.lo + (f.span : Int)) hp_pos
      apply f.supp ((p : Int) * m + ((p - 1 : Nat) : Int))
      cases hm with
      | inl hlt =>
        left
        have hle : m + 1 ≤ f.lo / (p : Int) - 2 := by omega
        have hmul : (p : Int) * (m + 1) ≤ (p : Int) * (f.lo / (p : Int) - 2) :=
          Int.mul_le_mul_of_nonneg_left hle (by omega)
        rw [Int.mul_add, Int.mul_one, Int.mul_sub] at hmul
        have h2p : (p : Int) * 2 = (p : Int) + (p : Int) := by omega
        omega
      | inr hge =>
        right
        have hle : (f.lo + (f.span : Int)) / (p : Int) + 2 ≤ m := by omega
        have hmul : (p : Int) * ((f.lo + (f.span : Int)) / (p : Int) + 2) ≤ (p : Int) * m :=
          Int.mul_le_mul_of_nonneg_left hle (by omega)
        rw [Int.mul_add] at hmul
        have h2p : (p : Int) * 2 = (p : Int) + (p : Int) := by omega
        omega }

theorem lCartier_congr {p : Nat} (hp : IsPrime p) {f g : Laurent p} (h : f.Equiv g) :
    (lCartier hp f).Equiv (lCartier hp g) :=
  fun m => h ((p : Int) * m + ((p - 1 : Nat) : Int))

/-- Iterated Cartier operator `C_p^r`. -/
def lCartierIter {p : Nat} (hp : IsPrime p) : Nat → Laurent p → Laurent p
  | 0, f => f
  | r + 1, f => lCartier hp (lCartierIter hp r f)

/-- Theorem 10 (Pillar 3): F_p-linearity of the Cartier operator C_p. -/
theorem lCartier_linear {p : Nat} (hp : IsPrime p) (c : Nat) (f g : Laurent p) :
    (lCartier hp (lAdd hp f g)).Equiv (lAdd hp (lCartier hp f) (lCartier hp g)) ∧
    (lCartier hp (lScale hp c f)).Equiv (lScale hp c (lCartier hp f)) :=
  ⟨fun _ => rfl, fun _ => rfl⟩

/-- Theorem 11 (Pillar 3): The Fundamental Cartier Projection Formula:
    `C_p(f^p · g) ≡ f · C_p(g)` for EVERY prime p and ALL f, g ∈ F_p[t, t⁻¹]. -/
theorem lCartier_projection {p : Nat} (hp : IsPrime p) (f g : Laurent p) :
    (lCartier hp (lMul hp (lPow hp f p) g)).Equiv (lMul hp f (lCartier hp g)) := by
  have hfg := lCartier_congr hp (lMul_congr hp (lPow_prime_eq_lFrob hp f) (Laurent.Equiv.refl g))
  intro m
  rw [hfg m]
  change sumInt (fun i => (lFrob hp f).coeff i * g.coeff ((p : Int) * m + ((p - 1 : Nat) : Int) - i))
           ((p : Int) * f.lo) (p * f.span) % p =
         sumInt (fun j => f.coeff j * g.coeff ((p : Int) * (m - j) + ((p - 1 : Nat) : Int)))
           f.lo f.span % p
  congr 1
  -- Prove exact block-splitting identity: for any lo, sp,
  -- ∑_{i ∈ [p*lo, p*(lo+sp))} (if p ∣ i then F(i/p) else 0) = ∑_{j ∈ [lo, lo+sp)} F(j)!
  have hblock : ∀ (F : Int → Nat) (lo : Int) (sp : Nat),
      sumInt (fun i => if i % (p : Int) = 0 then F (i / (p : Int)) else 0)
        ((p : Int) * lo) (p * sp) =
      sumInt F lo sp := by
    intro F lo sp
    induction sp with
    | zero => simp [sumInt]
    | succ sp ih =>
      rw [Nat.mul_succ, sumInt_append, ih]
      simp only [sumInt]
      congr 1
      -- The last block of length p = 1 + (p - 1) starts at p * (lo + sp);
      -- element 0 gives F (lo + sp), and elements 1..(p-1) have nonzero mod p!
      have hstart : (p : Int) * lo + ((p * sp : Nat) : Int) = (p : Int) * (lo + (sp : Int)) := by
        rw [Int.mul_add, Int.natCast_mul]
      rw [hstart]
      have hp_split : 1 + (p - 1) = p := by have := hp.1; omega
      have happ := sumInt_append (fun i => if i % (p : Int) = 0 then F (i / (p : Int)) else 0)
        ((p : Int) * (lo + (sp : Int))) 1 (p - 1)
      rw [hp_split] at happ
      rw [happ]
      have hfirst : sumInt (fun i => if i % (p : Int) = 0 then F (i / (p : Int)) else 0)
          ((p : Int) * (lo + (sp : Int))) 1 = F (lo + (sp : Int)) := by
        simp only [sumInt, Nat.zero_add]
        have h0 : (p : Int) * (lo + (sp : Int)) + ((0 : Nat) : Int) = (p : Int) * (lo + (sp : Int)) := by omega
        rw [h0]
        have hmod : ((p : Int) * (lo + (sp : Int))) % (p : Int) = 0 := Int.mul_emod_right _ _
        have hp0 : (p : Int) ≠ 0 := by have := hp.pos; omega
        have hdiv : ((p : Int) * (lo + (sp : Int))) / (p : Int) = lo + (sp : Int) :=
          Int.mul_ediv_cancel_left _ hp0
        simp only [hmod, hdiv, ↓reduceIte]
      have hrest : sumInt (fun i => if i % (p : Int) = 0 then F (i / (p : Int)) else 0)
          ((p : Int) * (lo + (sp : Int)) + ((1 : Nat) : Int)) (p - 1) = 0 := by
        apply sumInt_zero_of_all_zero
        intro i hi1 hi2
        have hr_pos : (0 : Int) < i - (p : Int) * (lo + (sp : Int)) := by omega
        have hr_lt : i - (p : Int) * (lo + (sp : Int)) < (p : Int) := by have := hp.1; omega
        have hmod_ne : i % (p : Int) ≠ 0 := by
          have hi_eq : i = (p : Int) * (lo + (sp : Int)) + (i - (p : Int) * (lo + (sp : Int))) := by omega
          rw [hi_eq, Int.mul_add_emod_self_left,
              Int.emod_eq_of_lt (by omega) hr_lt]
          omega
        simp [hmod_ne]
      rw [hfirst, hrest, Nat.add_zero]
  have hrew : sumInt (fun i => (lFrob hp f).coeff i * g.coeff ((p : Int) * m + ((p - 1 : Nat) : Int) - i))
        ((p : Int) * f.lo) (p * f.span) =
      sumInt (fun i => if i % (p : Int) = 0 then
        f.coeff (i / (p : Int)) * g.coeff ((p : Int) * (m - i / (p : Int)) + ((p - 1 : Nat) : Int)) else 0)
        ((p : Int) * f.lo) (p * f.span) := by
    apply sumInt_congr
    intro i _ _
    simp only [lFrob]
    by_cases hm : i % (p : Int) = 0
    · simp only [hm, ↓reduceIte]
      have hmul : (p : Int) * (i / (p : Int)) = i := by
        have := Int.mul_ediv_add_emod i (p : Int); omega
      have harg : (p : Int) * m + ((p - 1 : Nat) : Int) - i =
          (p : Int) * (m - i / (p : Int)) + ((p - 1 : Nat) : Int) := by
        rw [Int.mul_sub, hmul]; omega
      rw [harg]
    · simp [hm]
  rw [hrew]
  exact hblock (fun j => f.coeff j * g.coeff ((p : Int) * (m - j) + ((p - 1 : Nat) : Int))) f.lo f.span

/-- Explicit constructive antiderivative `lAntideriv hp g` for any `g` in `ker(C_p)`. -/
def lAntideriv {p : Nat} (hp : IsPrime p) (g : Laurent p) : Laurent p where
  coeff := fun k =>
    if k % (p : Int) = 0 then 0
    else (fpInv p (intModNat k p) * g.coeff (k - 1)) % p
  lo := g.lo + 1
  span := g.span
  mod_lt := fun k => by
    by_cases h : k % (p : Int) = 0
    · simp only [h, ↓reduceIte]; exact hp.pos
    · simp only [h, ↓reduceIte]; exact Nat.mod_lt _ hp.pos
  supp := fun k hk => by
    by_cases h : k % (p : Int) = 0
    · simp [h]
    · simp only [h, ↓reduceIte]
      have hg0 : g.coeff (k - 1) = 0 := g.supp (k - 1) (by omega)
      rw [hg0, Nat.mul_zero, Nat.zero_mod]

/-- Theorem 12a (Pillar 3): Exact differentials lie in `ker(C_p)`: `C_p(D(f)) ≡ 0`. -/
theorem lCartier_deriv_eq_zero {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    (lCartier hp (lDeriv hp f)).Equiv (lZero hp) := by
  intro m
  simp only [lCartier, lDeriv, lZero]
  have harg : (p : Int) * m + ((p - 1 : Nat) : Int) + 1 = (p : Int) * (m + 1) := by
    have hp1 : 1 ≤ p := by have := hp.1; omega
    have hsub : ((p - 1 : Nat) : Int) + 1 = (p : Int) := by omega
    rw [Int.add_assoc, hsub, Int.mul_add, Int.mul_one]
  rw [harg]
  have hz : intModNat ((p : Int) * (m + 1)) p = 0 := by
    unfold intModNat
    rw [Int.mul_emod_right]; rfl
  rw [hz, Nat.zero_mul, Nat.zero_mod]

/-- Theorem 12b (Pillar 3): Exact Cartier kernel characterization:
    `C_p(g) ≡ 0 ↔ ∃ f, D(f) ≡ g` (complete exactness of `im(D) = ker(C_p)`). -/
theorem lCartier_ker_iff_im_deriv {p : Nat} (hp : IsPrime p) (g : Laurent p) :
    (lCartier hp g).Equiv (lZero hp) ↔ ∃ f : Laurent p, (lDeriv hp f).Equiv g := by
  constructor
  · intro hker
    refine ⟨lAntideriv hp g, fun m => ?_⟩
    simp only [lDeriv, lAntideriv]
    have hm1 : m + 1 - 1 = m := by omega
    by_cases hdiv : (m + 1) % (p : Int) = 0
    · simp only [hdiv, ↓reduceIte, Nat.mul_zero, Nat.zero_mod]
      -- Write m + 1 = p * q, so m = p * (q - 1) + (p - 1)!
      let q : Int := (m + 1) / (p : Int)
      have hmul : (p : Int) * q = m + 1 := by
        have := Int.mul_ediv_add_emod (m + 1) (p : Int); dsimp [q]; omega
      have hmq : (p : Int) * (q - 1) + ((p - 1 : Nat) : Int) = m := by
        have hp1 : 1 ≤ p := by have := hp.1; omega
        rw [Int.mul_sub, Int.mul_one, hmul]; omega
      have h0 := hker (q - 1)
      simp only [lCartier, lZero, hmq] at h0
      exact h0.symm
    · simp only [hdiv, ↓reduceIte, hm1]
      -- Simplify `(intModNat (m+1) p * ((fpInv p (intModNat (m+1) p) * g.coeff m) % p)) % p = g.coeff m`
      rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← Nat.mul_assoc]
      have hpos : 0 < intModNat (m + 1) p := by
        unfold intModNat
        have h0 := Int.emod_nonneg (m + 1) (by have := hp.pos; omega : (p : Int) ≠ 0)
        omega
      have hlt : intModNat (m + 1) p < p := intModNat_lt hp (m + 1)
      have hndvd : ¬ (p ∣ intModNat (m + 1) p) := IsPrime.not_dvd_of_pos_lt hpos hlt
      have hinv := fp_mul_inv_eq_one hp hndvd
      rw [Nat.mul_mod, hinv, Nat.one_mul, Nat.mod_mod]
      exact Nat.mod_eq_of_lt (g.mod_lt m)
  · rintro ⟨f, hfg⟩
    exact (lCartier_congr hp hfg.symm).trans (lCartier_deriv_eq_zero hp f)

/-- Theorem 12c (Pillar 3): Surjectivity of the Cartier operator:
    `C_p(h^p · t^{p-1}) ≡ h` for every `h ∈ F_p[t, t⁻¹]`. -/
theorem lCartier_surjective {p : Nat} (hp : IsPrime p) (h : Laurent p) :
    (lCartier hp (lMul hp (lPow hp h p) (lMono hp 1 ((p - 1 : Nat) : Int)))).Equiv h := by
  have h1 := lCartier_projection hp h (lMono hp 1 ((p - 1 : Nat) : Int))
  have h2 : (lCartier hp (lMono hp 1 ((p - 1 : Nat) : Int))).Equiv (lOne hp) := by
    intro m
    simp only [lCartier, lOne, lMono]
    have hp_pos : (0 : Int) < (p : Int) := by have := hp.pos; omega
    by_cases hm : m = 0
    · subst hm; simp
    · have hne : (p : Int) * m + ((p - 1 : Nat) : Int) ≠ ((p - 1 : Nat) : Int) := by
        intro heq
        have hpm : (p : Int) * m = 0 := by omega
        cases Int.mul_eq_zero.mp hpm with
        | inl h0 => omega
        | inr h0 => exact hm h0
      simp [hm, hne]
  exact h1.trans ((lMul_congr hp (Laurent.Equiv.refl h) h2).trans (lMul_one_right hp h))

/-- Theorem 13 (Pillar 3): Exact residue invariance under C_p and all iterates C_p^r:
    `Res_0(C_p^r(f)) = Res_0(f)`. -/
theorem lCartier_res_invariant {p : Nat} (hp : IsPrime p) (f : Laurent p) :
    lRes (lCartier hp f) = lRes f := by
  simp only [lRes, lCartier]
  have hp1 : 1 ≤ p := by have := hp.1; omega
  have hidx : (p : Int) * (-1) + ((p - 1 : Nat) : Int) = -1 := by omega
  rw [hidx]

theorem lCartierIter_res_invariant {p : Nat} (hp : IsPrime p) (r : Nat) (f : Laurent p) :
    lRes (lCartierIter hp r f) = lRes f := by
  induction r with
  | zero => rfl
  | succ r ih =>
    simp only [lCartierIter]
    rw [lCartier_res_invariant hp, ih]

/-- Pole-order bound predicate: `f` has pole order ≤ N (no nonzero terms below t^{-N}). -/
def HasPoleOrderLe {p : Nat} (f : Laurent p) (N : Nat) : Prop :=
  ∀ k : Int, k < -(N : Int) → f.coeff k = 0

/-- Theorem 14 (Pillar 3): Exact pole-order contraction under C_p:
    `HasPoleOrderLe f N → HasPoleOrderLe (C_p f) ((N + p - 1) / p)`.
    Strictly contracts whenever `N ≥ 2` and fixes `N ≤ 1`. -/
theorem lCartier_pole_contraction {p : Nat} (hp : IsPrime p) (f : Laurent p) (N : Nat)
    (hN : HasPoleOrderLe f N) :
    HasPoleOrderLe (lCartier hp f) ((N + p - 1) / p) := by
  intro m hm
  simp only [lCartier]
  apply hN
  have hp2 : 2 ≤ p := hp.1
  let Q : Nat := (N + p - 1) / p
  have hQ_bound : N ≤ p * Q := by
    have hdiv := Nat.div_add_mod (N + p - 1) p
    have hmod_lt : (N + p - 1) % p < p := Nat.mod_lt _ hp.pos
    dsimp [Q]; omega
  -- Since m < -(Q : Int), we have m ≤ -(Q : Int) - 1, so p*m + (p-1) ≤ -p*Q - 1 ≤ -(N : Int) - 1 < -(N : Int)
  have hm_le : m ≤ -(Q : Int) - 1 := by omega
  have hmul : (p : Int) * m ≤ (p : Int) * (-(Q : Int) - 1) :=
    Int.mul_le_mul_of_nonneg_left hm_le (by omega)
  have hmul_eq : (p : Int) * (-(Q : Int) - 1) = -((p * Q : Nat) : Int) - (p : Int) := by
    rw [Int.mul_sub, Int.mul_neg, Int.mul_one, Int.natCast_mul]
  have hmul2 : (p : Int) * m ≤ -((p * Q : Nat) : Int) - (p : Int) := by
    rw [← hmul_eq]; exact hmul
  have hQ_int : (N : Int) ≤ ((p * Q : Nat) : Int) := by omega
  omega

/-- Strict contraction helper for `N ≥ 2` and `p ≥ 2`. -/
theorem pole_contraction_strict {p N : Nat} (hp : 2 ≤ p) (hN : 2 ≤ N) :
    (N + p - 1) / p < N := by
  have hlt : N + p - 1 < p * N := by
    have h1 : 2 * N ≤ p * N := Nat.mul_le_mul_right N hp
    have h2 : p * 2 ≤ p * N := Nat.mul_le_mul_left p hN
    omega
  exact Nat.div_lt_of_lt_mul hlt

/-- Theorem 15 (Pillar 3): Finite-step simple-pole stabilization under iterated Cartier C_p^r:
    if `HasPoleOrderLe f N` and `N ≤ p^r`, then `C_p^r(f)` has at most a simple pole (`≤ 1`)
    and its sole polar coefficient equals `Res_0(f)`. -/
theorem lCartierIter_simple_pole_stabilization {p : Nat} (hp : IsPrime p) :
    ∀ (r N : Nat) (f : Laurent p),
      HasPoleOrderLe f N → N ≤ p ^ r →
      HasPoleOrderLe (lCartierIter hp r f) 1 ∧ (lCartierIter hp r f).coeff (-1) = lRes f
  | 0, N, f, hN, hle => by
    have hN1 : N ≤ 1 := by simp at hle; exact hle
    refine ⟨fun k hk => hN k (by omega), rfl⟩
  | r + 1, N, f, hN, hle => by
    have hstep := lCartier_pole_contraction hp f N hN
    -- Show (N + p - 1) / p ≤ p ^ r!
    have hdiv_le : (N + p - 1) / p ≤ p ^ r := by
      have hp_pos : 0 < p := hp.pos
      have hpow_le : N ≤ p ^ r * p := by rw [← Nat.pow_succ]; exact hle
      have hlt : N + p - 1 < (p ^ r + 1) * p := by
        rw [Nat.add_mul, Nat.one_mul]; omega
      have hdiv_lt : (N + p - 1) / p < p ^ r + 1 := Nat.div_lt_of_lt_mul (by rw [Nat.mul_comm]; exact hlt)
      omega
    -- Rewrite lCartierIter hp (r + 1) f = lCartierIter hp r (lCartier hp f)
    have hcomm : ∀ k (g : Laurent p), lCartierIter hp (k + 1) g = lCartierIter hp k (lCartier hp g) := by
      intro k
      induction k with
      | zero => intro _; rfl
      | succ k ihk =>
        intro g
        change lCartier hp (lCartierIter hp (k + 1) g) = lCartier hp (lCartierIter hp k (lCartier hp g))
        rw [ihk g]
    rw [hcomm r f]
    have ⟨hpole, hres⟩ := lCartierIter_simple_pole_stabilization hp r ((N + p - 1) / p) (lCartier hp f) hstep hdiv_le
    refine ⟨hpole, ?_⟩
    rw [hres, lCartier_res_invariant hp f]

/-- Theorem 16 (Pillar 3): Every Cartier fixed point `C_p(f) ≡ f` has at most a simple pole
    (all higher-order poles `t^{-2}, t^{-3}, ...` vanish identically!). -/
theorem lCartier_fixed_point_simple_pole {p : Nat} (hp : IsPrime p) (f : Laurent p)
    (hfix : (lCartier hp f).Equiv f) :
    HasPoleOrderLe f 1 := by
  have hiter : ∀ r, (lCartierIter hp r f).Equiv f := by
    intro r
    induction r with
    | zero => exact Laurent.Equiv.refl f
    | succ r ih => exact (lCartier_congr hp ih).trans hfix
  let N : Nat := Int.toNat (-f.lo)
  have hN : HasPoleOrderLe f N := by
    intro k hk
    apply f.supp k
    left; omega
  -- For r = N, we always have N ≤ 2^N ≤ p^N!
  have hle_pow : ∀ m, m ≤ p ^ m := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.pow_succ]
      have hp2 : 2 ≤ p := hp.1
      have hpos : 1 ≤ p ^ m := Nat.pow_pos hp.pos
      have : p ^ m * 2 ≤ p ^ m * p := Nat.mul_le_mul_left (p ^ m) hp2
      omega
  have ⟨hpole, _⟩ := lCartierIter_simple_pole_stabilization hp N N f hN (hle_pow N)
  intro k hk
  rw [← hiter N k]
  exact hpole k hk

/-! ============================================================================
    PILLAR 4: Arbitrary-Dimension d x d Matrices over F_p, Cartier Matrix
              Projection, and Residue-Pin Eigenvector / Leading-Pole Theorems
    ============================================================================ -/

/-- Exact d-dimensional vector over F_p (all entries `< p`). -/
structure FpVec (p d : Nat) where
  val : Fin d → Nat
  mod_lt : ∀ i, val i < p

/-- Exact d × d matrix over F_p (all entries `< p`). -/
structure FpMat (p d : Nat) where
  entry : Fin d → Fin d → Nat
  mod_lt : ∀ i j, entry i j < p

/-- Exact finite sum over `Fin d` via `sumNat`. -/
def sumFin {d : Nat} (f : Fin d → Nat) : Nat :=
  sumNat (fun j => if hj : j < d then f ⟨j, hj⟩ else 0) d

theorem sumFin_congr {d : Nat} {f g : Fin d → Nat} (h : ∀ j, f j = g j) :
    sumFin f = sumFin g := by
  unfold sumFin
  apply sumNat_congr
  intro j hj
  simp only [hj, ↓reduceDIte, h ⟨j, hj⟩]

theorem sumFin_add {d : Nat} (f g : Fin d → Nat) :
    sumFin (fun j => f j + g j) = sumFin f + sumFin g := by
  unfold sumFin
  rw [← sumNat_add]
  apply sumNat_congr
  intro j hj
  simp only [hj, ↓reduceDIte]

/-- Matrix-vector product `A * v` over F_p^d. -/
def matVecMul {p d : Nat} (hp : IsPrime p) (A : FpMat p d) (v : FpVec p d) : FpVec p d where
  val := fun i => sumFin (fun j => A.entry i j * v.val j) % p
  mod_lt := fun _ => Nat.mod_lt _ hp.pos

/-- Scalar-vector product `λ * v` over F_p^d. -/
def vecScale {p d : Nat} (hp : IsPrime p) (lam : Nat) (v : FpVec p d) : FpVec p d where
  val := fun i => (lam * v.val i) % p
  mod_lt := fun _ => Nat.mod_lt _ hp.pos

/-- Eigenvector predicate `A v = λ v` in F_p^d. -/
def IsEigenvector {p d : Nat} (hp : IsPrime p) (A : FpMat p d) (lam : Nat) (v : FpVec p d) : Prop :=
  ∀ i : Fin d, (matVecMul hp A v).val i = (vecScale hp lam v).val i

/-- Laurent vector `v(t) ∈ F_p[t, t⁻¹]^d` and Laurent matrix `A(t) ∈ Mat_d(F_p[t, t⁻¹])`. -/
abbrev LaurentVec (p d : Nat) := Fin d → Laurent p
abbrev LaurentMat (p d : Nat) := Fin d → Fin d → Laurent p

/-- Coordinatewise Laurent sum over `Fin d`. -/
def lSumFin {p d : Nat} (hp : IsPrime p) (F : Fin d → Laurent p) : Laurent p :=
  lSum hp (fun j => if hj : j < d then F ⟨j, hj⟩ else lZero hp) d

theorem lSumFin_coeff {p d : Nat} (hp : IsPrime p) (F : Fin d → Laurent p) (k : Int) :
    (lSumFin hp F).coeff k = sumFin (fun j => (F j).coeff k) % p := by
  unfold lSumFin sumFin
  rw [lSum_coeff]
  congr 1
  apply sumNat_congr
  intro j hj
  simp only [hj, ↓reduceDIte]

/-- Laurent matrix-vector product `(A(t) v(t))_i = ∑_j A_{ij}(t) v_j(t)`. -/
def lMatVecMul {p d : Nat} (hp : IsPrime p) (A : LaurentMat p d) (v : LaurentVec p d) : LaurentVec p d :=
  fun i => lSumFin hp (fun j => lMul hp (A i j) (v j))

/-- Constant matrix lifted to `Mat_d(F_p[t, t⁻¹])`. -/
def constLaurentMat {p d : Nat} (hp : IsPrime p) (A : FpMat p d) : LaurentMat p d :=
  fun i j => lMono hp (A.entry i j) 0

/-- Coordinatewise Cartier operator on Laurent vectors. -/
def lCartierVec {p d : Nat} (hp : IsPrime p) (v : LaurentVec p d) : LaurentVec p d :=
  fun i => lCartier hp (v i)

/-- Coordinatewise iterated Cartier operator `C_p^r` on Laurent vectors. -/
def lCartierIterVec {p d : Nat} (hp : IsPrime p) (r : Nat) (v : LaurentVec p d) : LaurentVec p d :=
  fun i => lCartierIter hp r (v i)

/-- Coordinatewise residue vector `Res_0(v) ∈ F_p^d`. -/
def lResVec {p d : Nat} (v : LaurentVec p d) : FpVec p d where
  val := fun i => lRes (v i)
  mod_lt := fun i => (v i).mod_lt (-1)

/-- Coordinatewise coefficient vector `[t^k] v ∈ F_p^d`. -/
def lCoeffVec {p d : Nat} (v : LaurentVec p d) (k : Int) : FpVec p d where
  val := fun i => (v i).coeff k
  mod_lt := fun i => (v i).mod_lt k

theorem lCartier_lSum {p : Nat} (hp : IsPrime p) (F : Nat → Laurent p) (n : Nat) :
    (lCartier hp (lSum hp F n)).Equiv (lSum hp (fun i => lCartier hp (F i)) n) := by
  induction n with
  | zero => intro _; rfl
  | succ n ih =>
    intro m
    change ((lSum hp F n).coeff ((p : Int) * m + ((p - 1 : Nat) : Int)) +
            (F n).coeff ((p : Int) * m + ((p - 1 : Nat) : Int))) % p =
           ((lSum hp (fun i => lCartier hp (F i)) n).coeff m +
            (lCartier hp (F n)).coeff m) % p
    have hL : (lSum hp F n).coeff ((p : Int) * m + ((p - 1 : Nat) : Int)) =
              (lCartier hp (lSum hp F n)).coeff m := rfl
    rw [hL, ih m]
    rfl

/-- Theorem 17 (Pillar 4): Exact Cartier matrix projection for arbitrary d × d Frobenius-twisted
    matrices `A(t^p)`: `C_p(A(t^p) v(t)) ≡ A(t) C_p(v(t))`. -/
theorem lCartier_matVec_projection {p d : Nat} (hp : IsPrime p)
    (A : LaurentMat p d) (v : LaurentVec p d) :
    let Afrob : LaurentMat p d := fun i j => lPow hp (A i j) p
    ∀ i : Fin d, (lCartierVec hp (lMatVecMul hp Afrob v) i).Equiv
                 (lMatVecMul hp A (lCartierVec hp v) i) := by
  intro Afrob i
  unfold lCartierVec lMatVecMul lSumFin
  have h1 := lCartier_lSum hp (fun j => if hj : j < d then lMul hp (Afrob i ⟨j, hj⟩) (v ⟨j, hj⟩) else lZero hp) d
  intro m
  rw [h1 m, lSum_coeff, lSum_coeff]
  congr 1
  apply sumNat_congr
  intro j hj
  simp only [hj, ↓reduceDIte]
  exact lCartier_projection hp (A i ⟨j, hj⟩) (v ⟨j, hj⟩) m

/-- Helper: constant matrix-vector multiplication acts coefficient-by-coefficient on every degree k. -/
theorem constLaurentMat_mul_coeff {p d : Nat} (hp : IsPrime p)
    (A : FpMat p d) (v : LaurentVec p d) (i : Fin d) (k : Int) :
    (lMatVecMul hp (constLaurentMat hp A) v i).coeff k =
    (matVecMul hp A (lCoeffVec v k)).val i := by
  unfold lMatVecMul constLaurentMat matVecMul lCoeffVec
  dsimp only
  rw [lSumFin_coeff]
  unfold sumFin
  have hmod : ∀ n (F : Nat → Nat), sumNat (fun j => F j % p) n % p = sumNat F n % p := by
    intro n F
    induction n with
    | zero => rfl
    | succ n ih =>
      simp only [sumNat]
      rw [Nat.add_mod, ih, Nat.mod_mod, ← Nat.add_mod]
  rw [← hmod d (fun j => if hj : j < d then A.entry i ⟨j, hj⟩ * (v ⟨j, hj⟩).coeff k else 0)]
  congr 1
  apply sumNat_congr
  intro j hj
  simp only [hj, ↓reduceDIte]
  simp only [lMul, lMono, sumInt, Nat.zero_add]
  have h0 : (0 : Int) + ((0 : Nat) : Int) = 0 := by omega
  have hk0 : k - 0 = k := by omega
  rw [h0, hk0]
  simp only [↓reduceIte, Nat.mod_eq_of_lt (A.mod_lt i ⟨j, hj⟩)]

/-- Theorem 18 (Pillar 4): Exact d × d Residue-Pin Eigenvector Invariance Theorem!
    If `A ∈ Mat_d(F_p)`, `λ ∈ F_p`, and `v(t) ∈ F_p[t, t⁻¹]^d` satisfies
    `A v(t) - λ v(t) ∈ ker(C_p)` (equivalently `A v(t) - λ v(t) = D(w(t))` by Thm 12b), then:
    (1) Every iterated Cartier projection `C_p^r(v)` (`r ≥ 1`) is an EXACT eigenvector of `A`
        at EVERY Laurent degree `k ∈ Z`!
    (2) The residue vector `Res_0(v) ∈ F_p^d` is an EXACT eigenvector of `A`:
        `A · Res_0(v) = λ · Res_0(v)`! -/
theorem residue_pin_eigenvector_invariance {p d : Nat} (hp : IsPrime p)
    (A : FpMat p d) (lam : Nat) (v : LaurentVec p d)
    (hker : ∀ i : Fin d,
      (lCartier hp (lSub hp (lMatVecMul hp (constLaurentMat hp A) v i) (lScale hp lam (v i)))).Equiv (lZero hp)) :
    (∀ (r : Nat), 1 ≤ r → ∀ (k : Int), IsEigenvector hp A lam (lCoeffVec (lCartierIterVec hp r v) k)) ∧
    IsEigenvector hp A lam (lResVec v) := by
  -- Step 1: Prove `C_p(A v) ≡ A C_p(v)` directly for constant matrix A!
  have hcomm_const : ∀ (u : LaurentVec p d) (i : Fin d),
      (lCartier hp (lMatVecMul hp (constLaurentMat hp A) u i)).Equiv
      (lMatVecMul hp (constLaurentMat hp A) (lCartierVec hp u) i) := by
    intro u i m
    simp only [lCartier]
    rw [constLaurentMat_mul_coeff hp A u i, constLaurentMat_mul_coeff hp A (lCartierVec hp u) i]
    rfl
  -- Step 2: From `C_p(A v - lam v) ≡ 0`, deduce `A (C_p v) ≡ lam (C_p v)`!
  have hstep1 : ∀ (i : Fin d) (k : Int),
      (lMatVecMul hp (constLaurentMat hp A) (lCartierVec hp v) i).coeff k =
      (lScale hp lam (lCartierVec hp v i)).coeff k := by
    intro i k
    have h0 := hker i k
    simp only [lCartier, lSub, lAdd, lNeg, lZero] at h0
    let a := (lMatVecMul hp (constLaurentMat hp A) v i).coeff ((p : Int) * k + ((p - 1 : Nat) : Int))
    let b := (lScale hp lam (v i)).coeff ((p : Int) * k + ((p - 1 : Nat) : Int))
    have ha_lt : a < p := (lMatVecMul hp (constLaurentMat hp A) v i).mod_lt _
    have hb_lt : b < p := (lScale hp lam (v i)).mod_lt _
    -- From `(a + (p - b) % p) % p = 0` with `a, b < p`, deduce `a = b`!
    have hab : a = b := by
      have hmod0 : (a + (p - b)) % p = 0 := by
        rw [Nat.add_mod, ← Nat.mod_mod (p - b) p, ← Nat.add_mod]
        exact h0
      have hsum_lt : a + (p - b) < 2 * p := by omega
      rcases Nat.dvd_of_mod_eq_zero hmod0 with ⟨q, hq⟩
      cases q with
      | zero => simp at hq; omega
      | succ q' =>
        cases q' with
        | zero => simp at hq; omega
        | succ q'' =>
          have hge : p * (q'' + 1 + 1) ≥ p * 2 := Nat.mul_le_mul_left p (by omega)
          have h2 : p * 2 = 2 * p := Nat.mul_comm p 2
          omega
    have hL := hcomm_const v i k
    simp only [lCartier] at hL
    rw [← hL]
    exact hab
  -- Step 3: Propagate to all iterates `r ≥ 1` by induction!
  have hiter : ∀ (r : Nat), 1 ≤ r → ∀ (i : Fin d) (k : Int),
      (lMatVecMul hp (constLaurentMat hp A) (lCartierIterVec hp r v) i).coeff k =
      (lScale hp lam (lCartierIterVec hp r v i)).coeff k := by
    intro r hr
    induction r with
    | zero => omega
    | succ r ih =>
      cases r with
      | zero => exact hstep1
      | succ r' =>
        intro i k
        have ih' := ih (by omega)
        have hEq : (lMatVecMul hp (constLaurentMat hp A) (lCartierIterVec hp (r' + 1) v) i).Equiv
                   (lScale hp lam (lCartierIterVec hp (r' + 1) v i)) := ih' i
        have hC := lCartier_congr hp hEq k
        have hcomm_r := hcomm_const (lCartierIterVec hp (r' + 1) v) i k
        change (lMatVecMul hp (constLaurentMat hp A) (lCartierVec hp (lCartierIterVec hp (r' + 1) v)) i).coeff k = _
        rw [← hcomm_r, hC]
        rfl
  constructor
  · intro r hr k i
    have hEq := hiter r hr i k
    rw [constLaurentMat_mul_coeff hp A (lCartierIterVec hp r v) i k] at hEq
    exact hEq
  · intro i
    have h1 := hiter 1 (by omega) i (-1)
    rw [constLaurentMat_mul_coeff hp A (lCartierIterVec hp 1 v) i (-1)] at h1
    have hcoeff_res : ∀ j : Fin d, (lCoeffVec (lCartierIterVec hp 1 v) (-1)).val j = (lResVec v).val j := by
      intro j
      exact lCartier_res_invariant hp (v j)
    have hL : (matVecMul hp A (lCoeffVec (lCartierIterVec hp 1 v) (-1))).val i =
              (matVecMul hp A (lResVec v)).val i := by
      unfold matVecMul; dsimp only; congr 1
      exact sumFin_congr (fun j => by rw [hcoeff_res j])
    have hR : (lScale hp lam (lCartierIterVec hp 1 v i)).coeff (-1) =
              (vecScale hp lam (lResVec v)).val i := by
      simp only [lScale, vecScale, lResVec]
      congr 1; congr 1
      exact lCartier_res_invariant hp (v i)
    rw [← hL, h1, hR]

/-- Theorem 19 (Pillar 4): General d × d Laurent Pole-Cancellation Leading-Vector Pin!
    If matrix Laurent pencil `A(t)` has pole order ≤ L and vector `v(t)` has pole order ≤ M,
    then the coefficient of `t^{-(L+M)}` in `A(t) v(t)` equals the exact matrix-vector product
    `A_{-L} · v_{-M}` in F_p^d. In particular, canceling the leading pole `t^{-(L+M)}` forces
    `A_{-L} · v_{-M} = 0` (`v_{-M} ∈ ker(A_{-L})`)! -/
theorem laurent_pole_cancellation_leading_pin {p d : Nat} (hp : IsPrime p)
    (A : LaurentMat p d) (v : LaurentVec p d) (L M : Nat)
    (hA : ∀ i j : Fin d, HasPoleOrderLe (A i j) L)
    (hv : ∀ j : Fin d, HasPoleOrderLe (v j) M) :
    let A_lead : FpMat p d := ⟨fun i j => (A i j).coeff (-(L : Int)), fun i j => (A i j).mod_lt _⟩
    let v_lead : FpVec p d := ⟨fun j => (v j).coeff (-(M : Int)), fun j => (v j).mod_lt _⟩
    (∀ i : Fin d, (lMatVecMul hp A v i).coeff (-((L + M : Nat) : Int)) = (matVecMul hp A_lead v_lead).val i) ∧
    ((∀ i : Fin d, (lMatVecMul hp A v i).coeff (-((L + M : Nat) : Int)) = 0) →
     ∀ i : Fin d, (matVecMul hp A_lead v_lead).val i = 0) := by
  intro A_lead v_lead
  have hmain : ∀ i : Fin d, (lMatVecMul hp A v i).coeff (-((L + M : Nat) : Int)) =
      (matVecMul hp A_lead v_lead).val i := by
    intro i
    unfold lMatVecMul matVecMul
    dsimp only
    rw [lSumFin_coeff]
    unfold sumFin
    have hmod : ∀ n (F : Nat → Nat), sumNat (fun j => F j % p) n % p = sumNat F n % p := by
      intro n F
      induction n with
      | zero => rfl
      | succ n ih =>
        simp only [sumNat]
        rw [Nat.add_mod, ih, Nat.mod_mod, ← Nat.add_mod]
    rw [← hmod d (fun j => if hj : j < d then A_lead.entry i ⟨j, hj⟩ * v_lead.val ⟨j, hj⟩ else 0)]
    congr 1
    apply sumNat_congr
    intro j hj
    simp only [hj, ↓reduceDIte]
    -- Show `(lMul hp (A i ⟨j, hj⟩) (v ⟨j, hj⟩)).coeff (-(L+M)) = (A_{ij}(-L) * v_j(-M)) % p`!
    let f := A i ⟨j, hj⟩
    let g := v ⟨j, hj⟩
    change sumInt (fun k => f.coeff k * g.coeff (-((L + M : Nat) : Int) - k)) f.lo f.span % p =
           (f.coeff (-(L : Int)) * g.coeff (-(M : Int))) % p
    congr 1
    by_cases hmem : f.lo ≤ -(L : Int) ∧ -(L : Int) < f.lo + (f.span : Int)
    · have hsing := sumInt_single
        (f := fun k => f.coeff k * g.coeff (-((L + M : Nat) : Int) - k))
        hmem.1 hmem.2
        (fun k hne => by
          by_cases hlt : k < -(L : Int)
          · rw [hA i ⟨j, hj⟩ k hlt, Nat.zero_mul]
          · have hgt : -(L : Int) < k := by omega
            have hsub : -((L + M : Nat) : Int) - k < -(M : Int) := by omega
            rw [hv ⟨j, hj⟩ _ hsub, Nat.mul_zero])
      rw [hsing]
      have hsub : -((L + M : Nat) : Int) - (-(L : Int)) = -(M : Int) := by omega
      rw [hsub]
    · have hzero : sumInt (fun k => f.coeff k * g.coeff (-((L + M : Nat) : Int) - k)) f.lo f.span = 0 := by
        apply sumInt_zero_of_all_zero
        intro k h1 h2
        have hne : k ≠ -(L : Int) := by omega
        by_cases hlt : k < -(L : Int)
        · rw [hA i ⟨j, hj⟩ k hlt, Nat.zero_mul]
        · have hsub : -((L + M : Nat) : Int) - k < -(M : Int) := by omega
          rw [hv ⟨j, hj⟩ _ hsub, Nat.mul_zero]
      rw [hzero]
      have hf0 : f.coeff (-(L : Int)) = 0 := by
        apply f.supp (-(L : Int))
        by_cases hlt : -(L : Int) < f.lo
        · exact Or.inl hlt
        · exact Or.inr (by omega)
      rw [hf0, Nat.zero_mul]
  exact ⟨hmain, fun h0 i => by rw [← hmain i, h0 i]⟩

/-! ============================================================================
    PILLAR 5: Exact Super-Polynomial Crossover Inequality with Tight Hypothesis
              `u ≥ k + 1` (Resolving v1's Omitted-Hypothesis Error)
    ============================================================================ -/

/-- Theorem 20 (Pillar 5): Exact super-polynomial dominance `2^(u^5) > (2^(u^4))^k`
    for ALL `u, k : Nat` with tight hypothesis `u ≥ k + 1`, plus exact tightness
    counterexample at `u = k = 1` (`2^(1^5) = (2^(1^4))^1 = 2`). -/
theorem superpoly_crossover_exact :
    (∀ u k : Nat, k + 1 ≤ u → (2 ^ (u ^ 4)) ^ k < 2 ^ (u ^ 5)) ∧
    ((2 ^ (1 ^ 4)) ^ 1 = 2 ^ (1 ^ 5)) := by
  constructor
  · intro u k huk
    rw [← Nat.pow_mul]
    have hpos : 0 < u ^ 4 := Nat.pow_pos (by omega : 0 < u)
    have hexp : u ^ 4 * k < u ^ 5 := by
      have hu5 : u ^ 5 = u ^ 4 * u := by rw [Nat.pow_succ]
      rw [hu5]
      exact Nat.mul_lt_mul_of_pos_left (by omega : k < u) hpos
    exact Nat.pow_lt_pow_right (by omega : 1 < 2) hexp
  · rfl

end CartierLaurentV2


