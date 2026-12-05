/-!
# Elementary Number Theory Core: Standalone Lean 4.36.0 Formalization

Zero-import, self-contained formalization over `Nat`, `Int`, and exact rationals `RatQ`
supporting ARR-2026-4TDCQEMJQ19GB8VE v2.

Main universally quantified theorems proved with zero `sorry` and zero custom axioms:
* Theorem A (`central_binom_bounds`, `binom_middle_div_by_prime`, `central_binom_div_by_prime`,
  `erdos_primorial_lt_pow4`, `chebyshev_binom_lower_pow2`, `chebyshev_prime_count_lower_exp`):
  Central binomial bounds, prime divisibility of middle binomial coefficients, Erdős's 1932
  primorial bound `primorial n < 4^n` for all `n ≥ 1`, and Chebyshev's exact integer lower bound.
* Theorem B (`legendre_valuation`, `legendre_digit_sum`, `central_binom_padicVal_bound`):
  Legendre's exact `p`-adic valuation of `n!`, the base-`p` digit-sum identity
  `(p - 1) * ν_p(n!) + s_p(n) = n`, and the central-binomial prime-power ceiling `p^{ν_p(C(2n,n))} ≤ 2n`.
* Theorem C (`divisorSummatory_eq_sum_floor`, `dirichlet_hyperbola_additive`,
  `dirichlet_hyperbola_exact`):
  Dirichlet's exact non-asymptotic hyperbola identity `D(n) = 2 ∑_{k=1}^{⌊√n⌋} ⌊n/k⌋ - ⌊√n⌋²`.
* Theorem D (`sum_divisors_mobius`, `mobius_sq_indicator`, `squarefree_count_mobius_exact`,
  `half_int_inv_sq_telescope`, `convex_quadratic_endpoint_bound`,
  `euler_mascheroni_telescoping_bound`, `rational_log_mertens_dirichlet_bounds`,
  `lattice_tile_outer_sq`, `lattice_tile_inner_sq`):
  Exact Möbius inversion and squarefree counting identity, telescoping half-integer inverse-square
  tail bound, algebraic quadratic-endpoint inequality, Euler–Mascheroni telescoping remainder bound,
  rational logarithm/Mertens/Dirichlet bracket inequalities, and Gauss circle unit-tile enclosures.
-/

namespace ElementaryNumberTheoryCore

/-! ## Section 0: Core Init Helpers -/

theorem strongInd {P : Nat → Prop} (step : ∀ n, (∀ m, m < n → P m) → P n) (n : Nat) : P n :=
  Nat.strongRecOn n step

theorem dvd_mul_right_of_dvd {d a : Nat} (h : d ∣ a) (b : Nat) : d ∣ a * b := by
  rcases h with ⟨k, rfl⟩
  exact ⟨k * b, Nat.mul_assoc d k b⟩

theorem dvd_mul_left_of_dvd {d b : Nat} (h : d ∣ b) (a : Nat) : d ∣ a * b := by
  rw [Nat.mul_comm]
  exact dvd_mul_right_of_dvd h a

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg hn hn
    have heq : (-x) * (-x) = x * x := by simp [Int.neg_mul, Int.mul_neg]
    rw [heq] at hm
    exact hm

/-! ## Section 1: Finite Sums, Products, Factorials, and Binomial Coefficients -/

def sumRange (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumRange f n + f n

def sum1To (f : Nat → Nat) (n : Nat) : Nat :=
  sumRange (fun k => f (k + 1)) n

def sumRangeInt (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => sumRangeInt f n + f n

def sum1ToInt (f : Nat → Int) (n : Nat) : Int :=
  sumRangeInt (fun k => f (k + 1)) n

def prodRange (f : Nat → Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => prodRange f n * f n

def prod1To (f : Nat → Nat) (n : Nat) : Nat :=
  prodRange (fun k => f (k + 1)) n

theorem sumRange_congr {f g : Nat → Nat} {n : Nat} (h : ∀ k, k < n → f k = g k) :
    sumRange f n = sumRange g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumRange]
    rw [ih (fun k hk => h k (Nat.lt_succ_of_lt hk)), h n (Nat.lt_succ_self n)]

theorem sum1To_congr {f g : Nat → Nat} {n : Nat} (h : ∀ k, 1 ≤ k → k ≤ n → f k = g k) :
    sum1To f n = sum1To g n := by
  apply sumRange_congr
  intro k hk
  exact h (k + 1) (Nat.succ_le_succ (Nat.zero_le k)) hk

theorem sumRangeInt_congr {f g : Nat → Int} {n : Nat} (h : ∀ k, k < n → f k = g k) :
    sumRangeInt f n = sumRangeInt g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumRangeInt]
    rw [ih (fun k hk => h k (Nat.lt_succ_of_lt hk)), h n (Nat.lt_succ_self n)]

theorem sum1ToInt_congr {f g : Nat → Int} {n : Nat} (h : ∀ k, 1 ≤ k → k ≤ n → f k = g k) :
    sum1ToInt f n = sum1ToInt g n := by
  apply sumRangeInt_congr
  intro k hk
  exact h (k + 1) (Nat.succ_le_succ (Nat.zero_le k)) hk

theorem sumRange_add (f g : Nat → Nat) (n : Nat) :
    sumRange (fun k => f k + g k) n = sumRange f n + sumRange g n := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange, ih]
    omega

theorem sum1To_add (f g : Nat → Nat) (n : Nat) :
    sum1To (fun k => f k + g k) n = sum1To f n + sum1To g n :=
  sumRange_add (fun k => f (k + 1)) (fun k => g (k + 1)) n

theorem sumRange_const (c n : Nat) : sumRange (fun _ => c) n = n * c := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange, ih, Nat.succ_mul]

theorem sum1To_const (c n : Nat) : sum1To (fun _ => c) n = n * c :=
  sumRange_const c n

theorem sumRange_le_sumRange {f g : Nat → Nat} {n : Nat} (h : ∀ k, k < n → f k ≤ g k) :
    sumRange f n ≤ sumRange g n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih =>
    simp only [sumRange]
    exact Nat.add_le_add (ih (fun k hk => h k (Nat.lt_succ_of_lt hk))) (h n (Nat.lt_succ_self n))

theorem sumRange_split (f : Nat → Nat) (a b : Nat) :
    sumRange f (a + b) = sumRange f a + sumRange (fun k => f (a + k)) b := by
  induction b with
  | zero => simp [sumRange]
  | succ b ih =>
    rw [← Nat.add_assoc, sumRange, ih, sumRange, Nat.add_assoc]

theorem sum1To_split (f : Nat → Nat) (a b : Nat) :
    sum1To f (a + b) = sum1To f a + sumRange (fun k => f (a + k + 1)) b := by
  unfold sum1To
  rw [sumRange_split]

theorem sum1To_split_le (f : Nat → Nat) {a b : Nat} (hab : a ≤ b) :
    sum1To f b = sum1To f a + sumRange (fun k => f (a + k + 1)) (b - a) := by
  have h := sum1To_split f a (b - a)
  have heq : a + (b - a) = b := by omega
  rw [heq] at h
  exact h

theorem sumRange_zero (n : Nat) : sumRange (fun _ => 0) n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sumRange, ih, Nat.add_zero]

theorem sumRange_swap (f : Nat → Nat → Nat) (m n : Nat) :
    sumRange (fun i => sumRange (fun j => f i j) n) m =
    sumRange (fun j => sumRange (fun i => f i j) m) n := by
  induction m with
  | zero =>
    simp only [sumRange]
    exact (sumRange_zero n).symm
  | succ m ihm =>
    simp only [sumRange]
    rw [ihm, ← sumRange_add]

theorem sumRange_le_of_mem {f : Nat → Nat} {n i : Nat} (hi : i < n) :
    f i ≤ sumRange f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [sumRange]
    by_cases h : i = n
    · subst h; exact Nat.le_add_left _ _
    · exact Nat.le_trans (ih (by omega)) (Nat.le_add_right _ _)

theorem sumRange_two_terms {f : Nat → Nat} {n i j : Nat}
    (hj : j < n) (hij : i < j) : f i + f j ≤ sumRange f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [sumRange]
    by_cases hjn : j = n
    · subst hjn
      exact Nat.add_le_add_right (sumRange_le_of_mem hij) _
    · exact Nat.le_trans (ih (by omega)) (Nat.le_add_right _ _)

theorem sumRange_three_terms {f : Nat → Nat} {n i j k : Nat}
    (hk : k < n) (hij : i < j) (hjk : j < k) :
    f i + f j + f k ≤ sumRange f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [sumRange]
    by_cases hkn : k = n
    · subst hkn
      exact Nat.add_le_add_right (sumRange_two_terms hjk hij) _
    · exact Nat.le_trans (ih (by omega)) (Nat.le_add_right _ _)

theorem sumRangeInt_add (f g : Nat → Int) (n : Nat) :
    sumRangeInt (fun k => f k + g k) n = sumRangeInt f n + sumRangeInt g n := by
  induction n with
  | zero => simp [sumRangeInt]
  | succ n ih =>
    simp only [sumRangeInt, ih]
    omega

theorem sum1ToInt_add (f g : Nat → Int) (n : Nat) :
    sum1ToInt (fun k => f k + g k) n = sum1ToInt f n + sum1ToInt g n :=
  sumRangeInt_add (fun k => f (k + 1)) (fun k => g (k + 1)) n

theorem sumRangeInt_zero (n : Nat) : sumRangeInt (fun _ => 0) n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sumRangeInt, ih, Int.add_zero]

theorem sumRangeInt_swap (f : Nat → Nat → Int) (m n : Nat) :
    sumRangeInt (fun i => sumRangeInt (fun j => f i j) n) m =
    sumRangeInt (fun j => sumRangeInt (fun i => f i j) m) n := by
  induction m with
  | zero =>
    simp only [sumRangeInt]
    exact (sumRangeInt_zero n).symm
  | succ m ihm =>
    simp only [sumRangeInt]
    rw [ihm, ← sumRangeInt_add]

theorem sum1ToInt_swap (f : Nat → Nat → Int) (m n : Nat) :
    sum1ToInt (fun i => sum1ToInt (fun j => f i j) n) m =
    sum1ToInt (fun j => sum1ToInt (fun i => f i j) m) n :=
  sumRangeInt_swap (fun i j => f (i + 1) (j + 1)) m n

theorem prodRange_congr {f g : Nat → Nat} {n : Nat} (h : ∀ k, k < n → f k = g k) :
    prodRange f n = prodRange g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [prodRange]
    rw [ih (fun k hk => h k (Nat.lt_succ_of_lt hk)), h n (Nat.lt_succ_self n)]

theorem prodRange_pos {f : Nat → Nat} {n : Nat} (h : ∀ k, k < n → 0 < f k) :
    0 < prodRange f n := by
  induction n with
  | zero => exact Nat.zero_lt_one
  | succ n ih =>
    simp only [prodRange]
    exact Nat.mul_pos (ih (fun k hk => h k (Nat.lt_succ_of_lt hk))) (h n (Nat.lt_succ_self n))

theorem prodRange_split (f : Nat → Nat) (a b : Nat) :
    prodRange f (a + b) = prodRange f a * prodRange (fun k => f (a + k)) b := by
  induction b with
  | zero => simp [prodRange]
  | succ b ih =>
    rw [← Nat.add_assoc, prodRange, ih, prodRange, Nat.mul_assoc]

theorem prod1To_split_le (f : Nat → Nat) {a b : Nat} (hab : a ≤ b) :
    prod1To f b = prod1To f a * prodRange (fun k => f (a + k + 1)) (b - a) := by
  unfold prod1To
  have heq : a + (b - a) = b := by omega
  have h := prodRange_split (fun k => f (k + 1)) a (b - a)
  rw [heq] at h
  rw [h]

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fact_pos (n : Nat) : 0 < fact n := by
  induction n with
  | zero => exact Nat.zero_lt_one
  | succ n ih => exact Nat.mul_pos (Nat.succ_pos n) ih

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem binom_eq_zero_of_lt {n k : Nat} (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ k => rfl
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k =>
      simp only [binom]
      rw [ih (by omega), ih (by omega)]

theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [binom, ih, binom_eq_zero_of_lt (Nat.lt_succ_self n)]

theorem binom_mul_fact (n k : Nat) (h : k ≤ n) :
    binom n k * (fact k * fact (n - k)) = fact n := by
  induction n generalizing k with
  | zero =>
    have hk : k = 0 := by omega
    subst hk; rfl
  | succ n ih =>
    cases k with
    | zero =>
      simp [binom, fact]
    | succ k =>
      by_cases hkn : k = n
      · subst hkn
        simp [binom_self, fact]
      · have hk_le : k ≤ n := by omega
        have hk1_le : k + 1 ≤ n := by omega
        have ih1 := ih k hk_le
        have ih2 := ih (k + 1) hk1_le
        have hsub1 : n - k = (n - (k + 1)) + 1 := by omega
        have hsub2 : n + 1 - (k + 1) = n - k := by omega
        rw [hsub2, binom, Nat.add_mul]
        have t1 : binom n k * (fact (k + 1) * fact (n - k)) = (k + 1) * fact n := by
          calc binom n k * (fact (k + 1) * fact (n - k))
              = binom n k * ((k + 1) * fact k * fact (n - k)) := rfl
            _ = (k + 1) * (binom n k * (fact k * fact (n - k))) := by
                rw [Nat.mul_assoc (k + 1), Nat.mul_left_comm]
            _ = (k + 1) * fact n := by rw [ih1]
        have t2 : binom n (k + 1) * (fact (k + 1) * fact (n - k)) = (n - k) * fact n := by
          have hfact_sub : fact (n - k) = (n - k) * fact (n - (k + 1)) := by
            conv => lhs; rw [hsub1]
            simp only [fact]
            rw [← hsub1]
          calc binom n (k + 1) * (fact (k + 1) * fact (n - k))
              = binom n (k + 1) * (fact (k + 1) * ((n - k) * fact (n - (k + 1)))) := by rw [hfact_sub]
            _ = (n - k) * (binom n (k + 1) * (fact (k + 1) * fact (n - (k + 1)))) := by
                rw [Nat.mul_left_comm (fact (k + 1)), Nat.mul_left_comm]
            _ = (n - k) * fact n := by rw [ih2]
        rw [t1, t2, ← Nat.add_mul]
        have hsum : k + 1 + (n - k) = n + 1 := by omega
        rw [hsum]
        rfl

theorem binom_symm (n k : Nat) (h : k ≤ n) : binom n (n - k) = binom n k := by
  have h1 := binom_mul_fact n k h
  have h2 := binom_mul_fact n (n - k) (Nat.sub_le n k)
  have hsub : n - (n - k) = k := Nat.sub_sub_self h
  rw [hsub, Nat.mul_comm (fact (n - k)) (fact k)] at h2
  have hpos : 0 < fact k * fact (n - k) := Nat.mul_pos (fact_pos k) (fact_pos (n - k))
  exact Nat.eq_of_mul_eq_mul_right hpos (h2.trans h1.symm)

theorem binom_step_identity (n k : Nat) (h : k < n) :
    (k + 1) * binom n (k + 1) = (n - k) * binom n k := by
  have h1 := binom_mul_fact n k (Nat.le_of_lt h)
  have h2 := binom_mul_fact n (k + 1) h
  have hsub : n - k = (n - (k + 1)) + 1 := by omega
  have hpos : 0 < fact k * fact (n - (k + 1)) := Nat.mul_pos (fact_pos k) (fact_pos (n - (k + 1)))
  apply Nat.eq_of_mul_eq_mul_right hpos
  have lhs_eq : (k + 1) * binom n (k + 1) * (fact k * fact (n - (k + 1))) = fact n := by
    calc (k + 1) * binom n (k + 1) * (fact k * fact (n - (k + 1)))
        = binom n (k + 1) * ((k + 1) * fact k * fact (n - (k + 1))) := by
          rw [Nat.mul_assoc (k + 1), Nat.mul_left_comm (k + 1), ← Nat.mul_assoc (k + 1)]
      _ = binom n (k + 1) * (fact (k + 1) * fact (n - (k + 1))) := rfl
      _ = fact n := h2
  have hfact_sub : fact (n - k) = (n - k) * fact (n - (k + 1)) := by
    conv => lhs; rw [hsub]; simp only [fact]; rw [← hsub]
  have rhs_eq : (n - k) * binom n k * (fact k * fact (n - (k + 1))) = fact n := by
    calc (n - k) * binom n k * (fact k * fact (n - (k + 1)))
        = binom n k * (fact k * ((n - k) * fact (n - (k + 1)))) := by
          rw [Nat.mul_assoc (n - k), Nat.mul_left_comm (n - k), Nat.mul_left_comm (fact k)]
      _ = binom n k * (fact k * fact (n - k)) := by rw [← hfact_sub]
      _ = fact n := h1
  exact lhs_eq.trans rhs_eq.symm

theorem sumRange_succ_shift (f : Nat → Nat) (m : Nat) :
    sumRange f (m + 1) = f 0 + sumRange (fun k => f (k + 1)) m := by
  induction m with
  | zero => simp [sumRange]
  | succ m ih =>
    calc sumRange f (m + 1 + 1)
        = sumRange f (m + 1) + f (m + 1) := rfl
      _ = (f 0 + sumRange (fun k => f (k + 1)) m) + f (m + 1) := by rw [ih]
      _ = f 0 + (sumRange (fun k => f (k + 1)) m + f (m + 1)) := Nat.add_assoc _ _ _

theorem binom_zero (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

theorem sum_binom_eq_pow2 (n : Nat) : sumRange (binom n) (n + 1) = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sumRange_succ_shift (binom (n + 1)) (n + 1)]
    have h0 : binom (n + 1) 0 = 1 := rfl
    have hstep : sumRange (fun k => binom (n + 1) (k + 1)) (n + 1) =
        sumRange (fun k => binom n k + binom n (k + 1)) (n + 1) := by
      apply sumRange_congr; intro k _; rfl
    rw [h0, hstep, sumRange_add]
    have hshift : 1 + sumRange (fun k => binom n (k + 1)) (n + 1) = sumRange (binom n) (n + 1) := by
      have h1 := sumRange_succ_shift (binom n) (n + 1)
      have hbz : binom n (n + 1) = 0 := binom_eq_zero_of_lt (Nat.lt_succ_self n)
      have hstep2 : sumRange (binom n) (n + 2) = sumRange (binom n) (n + 1) := by
        change sumRange (binom n) (n + 1) + binom n (n + 1) = _
        rw [hbz, Nat.add_zero]
      rw [hstep2, binom_zero n] at h1
      exact h1.symm
    have h2 : 2 ^ (n + 1) = 2 ^ n + 2 ^ n := by rw [Nat.pow_succ]; omega
    omega

theorem binom_le_succ_of_le_half {m k : Nat} (hk : k < m) :
    binom (2 * m) k ≤ binom (2 * m) (k + 1) := by
  have hstep := binom_step_identity (2 * m) k (by omega)
  have h1 : (k + 1) * binom (2 * m) k ≤ (2 * m - k) * binom (2 * m) k :=
    Nat.mul_le_mul_right _ (by omega)
  rw [← hstep] at h1
  exact Nat.le_of_mul_le_mul_left h1 (Nat.succ_pos k)

theorem binom_le_central (m k : Nat) : binom (2 * m) k ≤ binom (2 * m) m := by
  by_cases hgt : 2 * m < k
  · rw [binom_eq_zero_of_lt hgt]; exact Nat.zero_le _
  · by_cases hle : k ≤ m
    · have hmono : ∀ d, k + d ≤ m → binom (2 * m) k ≤ binom (2 * m) (k + d) := by
        intro d
        induction d with
        | zero => intro _; exact Nat.le_refl _
        | succ d ih =>
          intro hd
          exact Nat.le_trans (ih (by omega)) (binom_le_succ_of_le_half (by omega))
      have hres := hmono (m - k) (by omega)
      have heq : k + (m - k) = m := by omega
      rw [heq] at hres
      exact hres
    · rw [← binom_symm (2 * m) k (by omega)]
      have hmono : ∀ d, (2 * m - k) + d ≤ m →
          binom (2 * m) (2 * m - k) ≤ binom (2 * m) ((2 * m - k) + d) := by
        intro d
        induction d with
        | zero => intro _; exact Nat.le_refl _
        | succ d ih =>
          intro hd
          exact Nat.le_trans (ih (by omega)) (binom_le_succ_of_le_half (by omega))
      have hres := hmono (m - (2 * m - k)) (by omega)
      have heq : 2 * m - k + (m - (2 * m - k)) = m := by omega
      rw [heq] at hres
      exact hres

/-! ## Section 2: Primality, Bézout's Identity, and Euclid's Lemma -/

def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

def hasDivisorIn (n : Nat) : Nat → Nat → Bool
  | _, 0 => false
  | d, fuel + 1 =>
    if d * d > n then false
    else if n % d == 0 then true
    else hasDivisorIn n (d + 1) fuel

def isPrimeBool (n : Nat) : Bool :=
  if n < 2 then false else !(hasDivisorIn n 2 n)

private theorem hasDivisorIn_true_iff (n d fuel : Nat) (hd : 2 ≤ d)
    (hfuel : n < d + fuel) :
    hasDivisorIn n d fuel = true ↔ ∃ k, d ≤ k ∧ k * k ≤ n ∧ k ∣ n := by
  induction fuel generalizing d with
  | zero =>
    simp only [hasDivisorIn]
    constructor
    · intro h; contradiction
    · rintro ⟨k, hdk, hk2, _⟩
      have : k ≤ k * k := Nat.le_mul_self k
      omega
  | succ fuel ih =>
    simp only [hasDivisorIn]
    by_cases hgt : d * d > n
    · simp only [hgt, ↓reduceIte]
      constructor
      · intro h; contradiction
      · rintro ⟨k, hdk, hk2, _⟩
        have : d * d ≤ k * k := Nat.mul_le_mul hdk hdk
        omega
    · simp only [hgt, ↓reduceIte]
      by_cases hdvd : (n % d == 0) = true
      · simp only [hdvd, ↓reduceIte, true_iff]
        exact ⟨d, Nat.le_refl d, Nat.le_of_not_lt hgt, Nat.dvd_of_mod_eq_zero (beq_iff_eq.mp hdvd)⟩
      · simp only [hdvd, Bool.false_eq_true, ↓reduceIte]
        rw [ih (d + 1) (by omega) (by omega)]
        constructor
        · rintro ⟨k, hk1, hk2, hk3⟩
          exact ⟨k, by omega, hk2, hk3⟩
        · rintro ⟨k, hdk, hk2, hk3⟩
          by_cases hkeq : k = d
          · subst hkeq
            have hmod : (n % k == 0) = true := beq_iff_eq.mpr (Nat.mod_eq_zero_of_dvd hk3)
            exact absurd hmod hdvd
          · exact ⟨k, by omega, hk2, hk3⟩

theorem isPrimeBool_iff (n : Nat) : isPrimeBool n = true ↔ IsPrime n := by
  unfold isPrimeBool IsPrime
  by_cases h2 : n < 2
  · simp [h2]; omega
  · simp only [h2, ↓reduceIte, Bool.not_eq_true']
    have hiff := hasDivisorIn_true_iff n 2 n (Nat.le_refl 2) (by omega)
    constructor
    · intro hfalse
      refine ⟨by omega, fun d hdvd => ?_⟩
      by_cases hd1 : d = 1
      · exact Or.inl hd1
      · by_cases hdn : d = n
        · exact Or.inr hdn
        · exfalso
          rcases hdvd with ⟨q, hq⟩
          have hd2 : 2 ≤ d := by
            by_cases h0 : d = 0
            · subst h0; simp at hq; omega
            · omega
          have hq2 : 2 ≤ q := by
            by_cases h0 : q = 0
            · subst h0; simp at hq; omega
            · by_cases hq1 : q = 1
              · subst hq1; simp at hq; omega
              · omega
          have hex : ∃ k, 2 ≤ k ∧ k * k ≤ n ∧ k ∣ n := by
            by_cases hdq : d ≤ q
            · exact ⟨d, hd2, by rw [hq]; exact Nat.mul_le_mul_left d hdq, ⟨q, hq⟩⟩
            · exact ⟨q, hq2, by rw [hq]; exact Nat.mul_le_mul_right q (by omega),
                     ⟨d, by rw [hq, Nat.mul_comm]⟩⟩
          have ht := hiff.mpr hex
          rw [hfalse] at ht
          contradiction
    · rintro ⟨_, hprime⟩
      cases hval : hasDivisorIn n 2 n with
      | false => rfl
      | true =>
        exfalso
        rcases hiff.mp hval with ⟨k, hk2, hk2n, hkdvd⟩
        rcases hprime k hkdvd with rfl | rfl
        · omega
        · have : 2 * k ≤ k * k := Nat.mul_le_mul_right k hk2
          omega

theorem bezout (a b : Nat) : ∃ u v : Int, (Nat.gcd a b : Int) = u * a + v * b := by
  induction b using strongInd generalizing a with
  | _ b ih =>
    by_cases hb : b = 0
    · subst hb
      exact ⟨1, 0, by simp⟩
    · have hmod_lt : a % b < b := Nat.mod_lt a (Nat.pos_of_ne_zero hb)
      rcases ih (a % b) hmod_lt b with ⟨u, v, huv⟩
      have hgcd : Nat.gcd a b = Nat.gcd b (a % b) := by
        rw [Nat.gcd_comm, Nat.gcd_rec, Nat.gcd_comm]
      have hdiv : ((a % b : Nat) : Int) = (a : Int) - ((a / b : Nat) : Int) * (b : Int) := by
        have hnat := Nat.div_add_mod a b
        have hint : (b : Int) * ((a / b : Nat) : Int) + ((a % b : Nat) : Int) = (a : Int) := by
          have := congrArg Int.ofNat hnat
          simpa [Int.natCast_add, Int.natCast_mul] using this
        rw [Int.mul_comm] at hint
        omega
      refine ⟨v, u - v * ((a / b : Nat) : Int), ?_⟩
      rw [hgcd, huv, hdiv, Int.mul_sub, Int.sub_mul]
      have : v * (((a / b : Nat) : Int) * (b : Int)) = v * ((a / b : Nat) : Int) * (b : Int) :=
        (Int.mul_assoc _ _ _).symm
      rw [this]
      omega

theorem gcd_eq_one_of_prime_not_dvd {p a : Nat} (hp : IsPrime p) (hnd : ¬(p ∣ a)) :
    Nat.gcd p a = 1 := by
  rcases hp.2 (Nat.gcd p a) (Nat.gcd_dvd_left p a) with h1 | hp'
  · exact h1
  · exfalso
    apply hnd
    rw [← hp']
    exact Nat.gcd_dvd_right p a

theorem prime_dvd_mul {p a b : Nat} (hp : IsPrime p) (h : p ∣ a * b) : p ∣ a ∨ p ∣ b := by
  by_cases hpa : p ∣ a
  · exact Or.inl hpa
  · right
    have hg : Nat.gcd p a = 1 := gcd_eq_one_of_prime_not_dvd hp hpa
    rcases bezout p a with ⟨u, v, huv⟩
    rw [hg] at huv
    change (1 : Int) = u * (p : Int) + v * (a : Int) at huv
    rcases h with ⟨k, hk⟩
    have hab : (a : Int) * (b : Int) = (p : Int) * (k : Int) := by
      have := congrArg Int.ofNat hk
      simpa [Int.natCast_mul] using this
    have hbi : (b : Int) = (p : Int) * (u * (b : Int) + v * (k : Int)) := by
      calc (b : Int) = (1 : Int) * (b : Int) := (Int.one_mul _).symm
        _ = (u * (p : Int) + v * (a : Int)) * (b : Int) := by rw [huv]
        _ = u * (p : Int) * (b : Int) + v * ((a : Int) * (b : Int)) := by
            rw [Int.add_mul, Int.mul_assoc v]
        _ = u * (p : Int) * (b : Int) + v * ((p : Int) * (k : Int)) := by rw [hab]
        _ = (p : Int) * (u * (b : Int)) + (p : Int) * (v * (k : Int)) := by
            rw [Int.mul_comm u (p : Int), Int.mul_assoc (p : Int), Int.mul_left_comm v (p : Int)]
        _ = (p : Int) * (u * (b : Int) + v * (k : Int)) := (Int.mul_add _ _ _).symm
    exact Int.ofNat_dvd.mp ⟨u * (b : Int) + v * (k : Int), hbi⟩

theorem prime_dvd_fact {p n : Nat} (hp : IsPrime p) (h : p ≤ n) : p ∣ fact n := by
  induction n with
  | zero => have := hp.1; omega
  | succ n ih =>
    simp only [fact]
    by_cases heq : p = n + 1
    · subst heq; exact Nat.dvd_mul_right _ _
    · exact dvd_mul_left_of_dvd (ih (by omega)) _

theorem prime_not_dvd_fact {p n : Nat} (hp : IsPrime p) (h : n < p) : ¬(p ∣ fact n) := by
  induction n with
  | zero =>
    intro hdvd
    have := Nat.le_of_dvd Nat.zero_lt_one hdvd
    have := hp.1
    omega
  | succ n ih =>
    intro hdvd
    simp only [fact] at hdvd
    rcases prime_dvd_mul hp hdvd with h1 | h2
    · have := Nat.le_of_dvd (Nat.succ_pos n) h1
      omega
    · exact ih (by omega) h2

theorem coprime_mul_dvd {a b n : Nat} (hg : Nat.gcd a b = 1) (ha : a ∣ n) (hb : b ∣ n) :
    a * b ∣ n := by
  rcases bezout a b with ⟨u, v, huv⟩
  rw [hg] at huv
  change (1 : Int) = u * (a : Int) + v * (b : Int) at huv
  rcases ha with ⟨ka, hka⟩
  rcases hb with ⟨kb, hkb⟩
  have hna : (n : Int) = (a : Int) * (ka : Int) := by
    have := congrArg Int.ofNat hka; simpa [Int.natCast_mul] using this
  have hnb : (n : Int) = (b : Int) * (kb : Int) := by
    have := congrArg Int.ofNat hkb; simpa [Int.natCast_mul] using this
  have hni : (n : Int) = ((a * b : Nat) : Int) * (u * (kb : Int) + v * (ka : Int)) := by
    have t1 : u * (a : Int) * (n : Int) = ((a * b : Nat) : Int) * (u * (kb : Int)) := by
      rw [hnb, Int.natCast_mul]; ac_rfl
    have t2 : v * (b : Int) * (n : Int) = ((a * b : Nat) : Int) * (v * (ka : Int)) := by
      rw [hna, Int.natCast_mul]; ac_rfl
    calc (n : Int) = (1 : Int) * (n : Int) := (Int.one_mul _).symm
      _ = (u * (a : Int) + v * (b : Int)) * (n : Int) := by rw [huv]
      _ = u * (a : Int) * (n : Int) + v * (b : Int) * (n : Int) := Int.add_mul _ _ _
      _ = ((a * b : Nat) : Int) * (u * (kb : Int)) + ((a * b : Nat) : Int) * (v * (ka : Int)) := by
          rw [t1, t2]
      _ = ((a * b : Nat) : Int) * (u * (kb : Int) + v * (ka : Int)) := (Int.mul_add _ _ _).symm
  exact Int.ofNat_dvd.mp ⟨u * (kb : Int) + v * (ka : Int), hni⟩

theorem gcd_prodRange_eq_one {p : Nat} (hp : IsPrime p) {f : Nat → Nat} {n : Nat}
    (h : ∀ k, k < n → ¬(p ∣ f k)) : Nat.gcd p (prodRange f n) = 1 := by
  induction n with
  | zero => simp [prodRange]
  | succ n ih =>
    simp only [prodRange]
    have h1 := ih (fun k hk => h k (Nat.lt_succ_of_lt hk))
    have h2 := h n (Nat.lt_succ_self n)
    apply gcd_eq_one_of_prime_not_dvd hp
    intro hdvd
    rcases prime_dvd_mul hp hdvd with hleft | hright
    · have hd := Nat.dvd_gcd (Nat.dvd_refl p) hleft
      rw [h1] at hd
      have := Nat.le_of_dvd Nat.zero_lt_one hd
      have := hp.1
      omega
    · exact h2 hright

/-! ## Section 3: Theorem A — Central Binomial Bounds & Erdős's Primorial Theorem -/

theorem central_binom_lower_bound (m : Nat) :
    4 ^ m ≤ (2 * m + 1) * binom (2 * m) m := by
  have hpow : 4 ^ m = 2 ^ (2 * m) := by
    calc 4 ^ m = (2 ^ 2) ^ m := rfl
      _ = 2 ^ (2 * m) := (Nat.pow_mul 2 2 m).symm
  rw [hpow, ← sum_binom_eq_pow2 (2 * m)]
  calc sumRange (binom (2 * m)) (2 * m + 1)
      ≤ sumRange (fun _ => binom (2 * m) m) (2 * m + 1) :=
        sumRange_le_sumRange (fun k _ => binom_le_central m k)
    _ = (2 * m + 1) * binom (2 * m) m := sumRange_const _ _

theorem central_binom_odd_upper_bound (m : Nat) (hm : 1 ≤ m) :
    2 * binom (2 * m + 1) m < 2 ^ (2 * m + 1) := by
  have h3 := sumRange_three_terms (f := binom (2 * m + 1)) (n := 2 * m + 2)
    (i := 0) (j := m) (k := m + 1) (by omega) (by omega) (by omega)
  rw [sum_binom_eq_pow2 (2 * m + 1)] at h3
  have h0 : binom (2 * m + 1) 0 = 1 := rfl
  have hsym : binom (2 * m + 1) (m + 1) = binom (2 * m + 1) m := by
    have heq : 2 * m + 1 - m = m + 1 := by omega
    rw [← heq]
    exact binom_symm (2 * m + 1) m (by omega)
  rw [h0, hsym] at h3
  omega

theorem binom_odd_lt_pow4 (m : Nat) (hm : 1 ≤ m) :
    binom (2 * m + 1) m < 4 ^ m := by
  have h := central_binom_odd_upper_bound m hm
  have hpow : 2 ^ (2 * m + 1) = 2 * 4 ^ m := by
    calc 2 ^ (2 * m + 1) = 2 ^ (2 * m) * 2 := Nat.pow_succ _ _
      _ = 2 * (2 ^ 2) ^ m := by rw [Nat.mul_comm, Nat.pow_mul]
      _ = 2 * 4 ^ m := rfl
  omega

/-- Theorem A1: Combined two-sided central binomial bounds for all `m ≥ 1`. -/
theorem central_binom_bounds (m : Nat) (hm : 1 ≤ m) :
    4 ^ m ≤ (2 * m + 1) * binom (2 * m) m ∧ 2 * binom (2 * m + 1) m < 2 ^ (2 * m + 1) :=
  ⟨central_binom_lower_bound m, central_binom_odd_upper_bound m hm⟩

/-- Theorem A2: Every prime `p` with `m + 1 < p ≤ 2m + 1` divides `binom (2m + 1) m`. -/
theorem binom_middle_div_by_prime (m p : Nat) (hp : IsPrime p) (hlo : m + 1 < p)
    (hhi : p ≤ 2 * m + 1) : p ∣ binom (2 * m + 1) m := by
  have hmul := binom_mul_fact (2 * m + 1) m (by omega)
  have hsub : 2 * m + 1 - m = m + 1 := by omega
  rw [hsub] at hmul
  have hdvd : p ∣ binom (2 * m + 1) m * (fact m * fact (m + 1)) := by
    rw [hmul]
    exact prime_dvd_fact hp hhi
  rcases prime_dvd_mul hp hdvd with hleft | hright
  · exact hleft
  · exfalso
    rcases prime_dvd_mul hp hright with hf1 | hf2
    · exact prime_not_dvd_fact hp (by omega) hf1
    · exact prime_not_dvd_fact hp hlo hf2

/-- Every prime `p` with `m < p ≤ 2m` divides `binom (2m) m`. -/
theorem central_binom_div_by_prime (m p : Nat) (hp : IsPrime p) (hlo : m < p)
    (hhi : p ≤ 2 * m) : p ∣ binom (2 * m) m := by
  have hmul := binom_mul_fact (2 * m) m (by omega)
  have hsub : 2 * m - m = m := by omega
  rw [hsub] at hmul
  have hdvd : p ∣ binom (2 * m) m * (fact m * fact m) := by
    rw [hmul]
    exact prime_dvd_fact hp hhi
  rcases prime_dvd_mul hp hdvd with hleft | hright
  · exact hleft
  · exfalso
    rcases prime_dvd_mul hp hright with hf1 | hf2
    · exact prime_not_dvd_fact hp hlo hf1
    · exact prime_not_dvd_fact hp hlo hf2

def primorial (n : Nat) : Nat :=
  prod1To (fun k => if isPrimeBool k then k else 1) n

def prodPrimesInRange (lo hi : Nat) : Nat :=
  prodRange (fun k => if isPrimeBool (lo + k + 1) then lo + k + 1 else 1) (hi - lo)

theorem primorial_pos (n : Nat) : 0 < primorial n := by
  unfold primorial prod1To
  apply prodRange_pos
  intro k _
  dsimp only
  split
  · rename_i hp
    have := ((isPrimeBool_iff _).mp hp).1
    omega
  · exact Nat.zero_lt_one

theorem primorial_split (lo hi : Nat) (h : lo ≤ hi) :
    primorial hi = primorial lo * prodPrimesInRange lo hi := by
  unfold primorial prodPrimesInRange
  exact prod1To_split_le (fun k => if isPrimeBool k then k else 1) h

theorem prod_primes_range_dvd_binom_odd (m : Nat) :
    prodPrimesInRange (m + 1) (2 * m + 1) ∣ binom (2 * m + 1) m := by
  have hgen : ∀ t, t ≤ m →
      prodRange (fun k => if isPrimeBool (m + 1 + k + 1) then m + 1 + k + 1 else 1) t ∣
      binom (2 * m + 1) m := by
    intro t ht
    induction t with
    | zero => exact Nat.one_dvd _
    | succ t ih =>
      simp only [prodRange]
      have ih' := ih (by omega)
      split
      · rename_i hp_bool
        have hp : IsPrime (m + 1 + t + 1) := (isPrimeBool_iff _).mp hp_bool
        have hpdvd : (m + 1 + t + 1) ∣ binom (2 * m + 1) m :=
          binom_middle_div_by_prime m (m + 1 + t + 1) hp (by omega) (by omega)
        have hcop : Nat.gcd (m + 1 + t + 1)
            (prodRange (fun k => if isPrimeBool (m + 1 + k + 1) then m + 1 + k + 1 else 1) t) = 1 := by
          apply gcd_prodRange_eq_one hp
          intro k hk
          split
          · intro hdvd
            have := Nat.le_of_dvd (by omega) hdvd
            omega
          · intro hdvd
            have := Nat.le_of_dvd Nat.zero_lt_one hdvd
            have := hp.1; omega
        rw [Nat.mul_comm]
        exact coprime_mul_dvd hcop hpdvd ih'
      · rw [Nat.mul_one]; exact ih'
  unfold prodPrimesInRange
  have hsub : 2 * m + 1 - (m + 1) = m := by omega
  rw [hsub]
  exact hgen m (Nat.le_refl m)

theorem binom_odd_pos (m : Nat) : 0 < binom (2 * m + 1) m := by
  have h := binom_mul_fact (2 * m + 1) m (by omega)
  have hpos := fact_pos (2 * m + 1)
  by_cases h0 : binom (2 * m + 1) m = 0
  · rw [h0, Nat.zero_mul] at h; omega
  · omega

theorem prodPrimesInRange_odd_lt_pow4 (m : Nat) (hm : 1 ≤ m) :
    prodPrimesInRange (m + 1) (2 * m + 1) < 4 ^ m := by
  have hdvd := prod_primes_range_dvd_binom_odd m
  have hle := Nat.le_of_dvd (binom_odd_pos m) hdvd
  exact Nat.lt_of_le_of_lt hle (binom_odd_lt_pow4 m hm)

/-- Theorem A3 (Erdős 1932): For every integer `n ≥ 1`, the primorial satisfies `n# < 4^n`. -/
theorem erdos_primorial_lt_pow4 (n : Nat) (hn : 1 ≤ n) : primorial n < 4 ^ n := by
  induction n using strongInd with
  | _ n ih =>
    match n with
    | 0 => omega
    | 1 => decide
    | 2 => decide
    | n + 3 =>
      by_cases heven : (n + 3) % 2 = 0
      · have hnotp : isPrimeBool (n + 3) = false := by
          cases hval : isPrimeBool (n + 3) with
          | false => rfl
          | true =>
            exfalso
            have hp := (isPrimeBool_iff _).mp hval
            have h2dvd : 2 ∣ (n + 3) := Nat.dvd_of_mod_eq_zero heven
            rcases hp.2 2 h2dvd with h1 | h2 <;> omega
        have hprim : primorial (n + 3) = primorial (n + 2) := by
          unfold primorial prod1To
          simp only [prodRange, hnotp, Bool.false_eq_true, ↓reduceIte, Nat.mul_one]
        rw [hprim]
        have hprev := ih (n + 2) (by omega) (by omega)
        have hpow : 4 ^ (n + 2) ≤ 4 ^ (n + 3) :=
          Nat.pow_le_pow_right (by omega) (by omega)
        exact Nat.lt_of_lt_of_le hprev hpow
      · let m := (n + 2) / 2
        have hm1 : 1 ≤ m := by omega
        have hodd : n + 3 = 2 * m + 1 := by omega
        rw [hodd, primorial_split (m + 1) (2 * m + 1) (by omega)]
        have hih := ih (m + 1) (by omega) (by omega)
        have hseg := prodPrimesInRange_odd_lt_pow4 m hm1
        have hpow : 4 ^ (m + 1) * 4 ^ m = 4 ^ (2 * m + 1) := by
          rw [← Nat.pow_add]
          congr 1; omega
        rw [← hpow]
        have hpos : 0 < prodPrimesInRange (m + 1) (2 * m + 1) := by
          have := primorial_pos (2 * m + 1)
          rw [primorial_split (m + 1) (2 * m + 1) (by omega)] at this
          exact Nat.pos_of_mul_pos_left this
        have hle1 : primorial (m + 1) * prodPrimesInRange (m + 1) (2 * m + 1) <
            4 ^ (m + 1) * prodPrimesInRange (m + 1) (2 * m + 1) :=
          Nat.mul_lt_mul_of_pos_right hih hpos
        have hle2 : 4 ^ (m + 1) * prodPrimesInRange (m + 1) (2 * m + 1) ≤
            4 ^ (m + 1) * 4 ^ m :=
          Nat.mul_le_mul_left _ (Nat.le_of_lt hseg)
        exact Nat.lt_of_lt_of_le hle1 hle2

theorem two_mul_add_one_lt_pow2 (m : Nat) (hm : 3 ≤ m) : 2 * m + 1 < 2 ^ m := by
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases hm3 : m = 2
    · subst hm3; decide
    · have hih := ih (by omega)
      rw [Nat.pow_succ]
      omega

theorem chebyshev_binom_lower_pow2 (m : Nat) (hm : 3 ≤ m) :
    2 ^ m < binom (2 * m) m := by
  have h1 := central_binom_lower_bound m
  have h2 := two_mul_add_one_lt_pow2 m hm
  have h4 : 4 ^ m = 2 ^ m * 2 ^ m := by
    calc 4 ^ m = (2 * 2) ^ m := rfl
      _ = 2 ^ m * 2 ^ m := Nat.mul_pow 2 2 m
  rw [h4] at h1
  have hlt : (2 * m + 1) * 2 ^ m < (2 * m + 1) * binom (2 * m) m := by
    have hpos : 0 < 2 ^ m := Nat.pow_pos (by omega)
    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right h2 hpos) h1
  exact Nat.lt_of_mul_lt_mul_left hlt

/-! ## Section 4: Theorem B — Legendre's Exact p-adic Factorial Valuation -/

def padicValNat (p : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 =>
    if h : 2 ≤ p ∧ p ∣ (n + 1) then
      have : (n + 1) / p < n + 1 := Nat.div_lt_self (Nat.succ_pos n) h.1
      1 + padicValNat p ((n + 1) / p)
    else 0

theorem padicValNat_zero (p : Nat) : padicValNat p 0 = 0 := by
  simp [padicValNat]

theorem padicValNat_of_not_dvd {p n : Nat} (hnd : ¬(p ∣ n)) : padicValNat p n = 0 := by
  cases n with
  | zero => exact padicValNat_zero p
  | succ n =>
    conv => lhs; unfold padicValNat
    split
    · rename_i h; exact absurd h.2 hnd
    · rfl

theorem padicValNat_mul_prime {p n : Nat} (hp : 2 ≤ p) (hn : n ≠ 0) :
    padicValNat p (p * n) = 1 + padicValNat p n := by
  have hpos : 0 < p * n := Nat.mul_pos (by omega) (Nat.pos_of_ne_zero hn)
  cases hpn : p * n with
  | zero => omega
  | succ k =>
    conv => lhs; unfold padicValNat
    have hcond : 2 ≤ p ∧ p ∣ (k + 1) := ⟨hp, ⟨n, hpn.symm⟩⟩
    have hdiv : (k + 1) / p = n := by
      rw [← hpn]
      exact Nat.mul_div_right n (by omega)
    simp only [hcond.1, hcond.2, and_self, ↓reduceDIte, hdiv]

theorem padicValNat_mul {p a b : Nat} (hp : IsPrime p) (ha : a ≠ 0) (hb : b ≠ 0) :
    padicValNat p (a * b) = padicValNat p a + padicValNat p b := by
  induction a using strongInd with
  | _ a ih =>
    by_cases hpa : p ∣ a
    · rcases hpa with ⟨a', rfl⟩
      have ha' : a' ≠ 0 := by intro h0; subst h0; simp at ha
      have hlt : a' < p * a' := by
        have := hp.1
        have := Nat.mul_lt_mul_of_pos_right (show 1 < p by omega) (Nat.pos_of_ne_zero ha')
        simpa using this
      rw [Nat.mul_assoc, padicValNat_mul_prime hp.1 (Nat.mul_ne_zero ha' hb),
          padicValNat_mul_prime hp.1 ha', ih a' hlt ha']
      omega
    · rw [padicValNat_of_not_dvd hpa, Nat.zero_add]
      clear ih
      induction b using strongInd with
      | _ b ihb =>
        by_cases hpb : p ∣ b
        · rcases hpb with ⟨b', rfl⟩
          have hb' : b' ≠ 0 := by intro h0; subst h0; simp at hb
          have hlt : b' < p * b' := by
            have := hp.1
            have := Nat.mul_lt_mul_of_pos_right (show 1 < p by omega) (Nat.pos_of_ne_zero hb')
            simpa using this
          rw [Nat.mul_left_comm a p b', padicValNat_mul_prime hp.1 (Nat.mul_ne_zero ha hb'),
              padicValNat_mul_prime hp.1 hb', ihb b' hlt hb']
        · have hnd : ¬(p ∣ a * b) := by
            intro hdvd
            rcases prime_dvd_mul hp hdvd with h1 | h2
            · exact hpa h1
            · exact hpb h2
          rw [padicValNat_of_not_dvd hpb, padicValNat_of_not_dvd hnd]

def legendreRec (p : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 =>
    if h : 2 ≤ p then
      have : (n + 1) / p < n + 1 := Nat.div_lt_self (Nat.succ_pos n) h
      (n + 1) / p + legendreRec p ((n + 1) / p)
    else 0

theorem legendreRec_zero (p : Nat) : legendreRec p 0 = 0 := by
  simp [legendreRec]

theorem nat_succ_div (n p : Nat) (hp : 0 < p) :
    (n + 1) / p = n / p + if p ∣ (n + 1) then 1 else 0 := by
  have h1 := Nat.div_add_mod n p
  have h2 := Nat.div_add_mod (n + 1) p
  have hr1 : n % p < p := Nat.mod_lt n hp
  have hr2 : (n + 1) % p < p := Nat.mod_lt (n + 1) hp
  by_cases hdvd : p ∣ (n + 1)
  · simp only [hdvd, ↓reduceIte]
    have hmod0 : (n + 1) % p = 0 := Nat.mod_eq_zero_of_dvd hdvd
    rw [hmod0, Nat.add_zero] at h2
    have hdiv_ge : n / p < (n + 1) / p := by
      by_cases hlt : n / p < (n + 1) / p
      · exact hlt
      · have : p * ((n + 1) / p) ≤ p * (n / p) := Nat.mul_le_mul_left p (by omega)
        omega
    have hdiv_le : (n + 1) / p ≤ n / p + 1 := by
      by_cases hle : (n + 1) / p ≤ n / p + 1
      · exact hle
      · have : p * (n / p + 2) ≤ p * ((n + 1) / p) := Nat.mul_le_mul_left p (by omega)
        rw [Nat.mul_add] at this
        omega
    omega
  · simp only [hdvd, ↓reduceIte, Nat.add_zero]
    have hmod_ne : (n + 1) % p ≠ 0 := fun h0 => hdvd (Nat.dvd_of_mod_eq_zero h0)
    have hge : n / p ≤ (n + 1) / p := Nat.div_le_div_right (Nat.le_succ n)
    have hle : (n + 1) / p ≤ n / p := by
      by_cases hle' : (n + 1) / p ≤ n / p
      · exact hle'
      · have : p * (n / p + 1) ≤ p * ((n + 1) / p) := Nat.mul_le_mul_left p (by omega)
        rw [Nat.mul_add, Nat.mul_one] at this
        omega
    omega

theorem legendreRec_succ (p n : Nat) (hp : 2 ≤ p) :
    legendreRec p (n + 1) = legendreRec p n + padicValNat p (n + 1) := by
  induction n using strongInd with
  | _ n ih =>
    have hdiv := nat_succ_div n p (by omega)
    have hleg_lhs : legendreRec p (n + 1) = (n + 1) / p + legendreRec p ((n + 1) / p) := by
      conv => lhs; unfold legendreRec
      simp only [hp, ↓reduceDIte]
    have hleg_rhs : legendreRec p n = n / p + legendreRec p (n / p) := by
      cases n with
      | zero => simp [legendreRec_zero]
      | succ m =>
        conv => lhs; unfold legendreRec
        simp only [hp, ↓reduceDIte]
    by_cases hdvd : p ∣ (n + 1)
    · simp only [hdvd, ↓reduceIte] at hdiv
      have hpadic : padicValNat p (n + 1) = 1 + padicValNat p ((n + 1) / p) := by
        conv => lhs; unfold padicValNat
        simp only [hp, hdvd, and_self, ↓reduceDIte]
      rw [hleg_lhs, hleg_rhs, hpadic, hdiv]
      have hlt : n / p < n := by
        cases n with
        | zero =>
          have := Nat.le_of_dvd Nat.zero_lt_one hdvd
          omega
        | succ m => exact Nat.div_lt_self (Nat.succ_pos m) hp
      rw [ih (n / p) hlt]
      omega
    · simp only [hdvd, ↓reduceIte, Nat.add_zero] at hdiv
      rw [hleg_lhs, hleg_rhs, hdiv, padicValNat_of_not_dvd hdvd, Nat.add_zero]

theorem padicValNat_fact_eq_legendreRec (p n : Nat) (hp : IsPrime p) :
    padicValNat p (fact n) = legendreRec p n := by
  induction n with
  | zero =>
    have hnd : ¬(p ∣ 1) := by
      intro hd; have := Nat.le_of_dvd Nat.zero_lt_one hd; have := hp.1; omega
    simp [fact, legendreRec_zero, padicValNat_of_not_dvd hnd]
  | succ n ih =>
    simp only [fact]
    rw [padicValNat_mul hp (Nat.succ_ne_zero n) (Nat.ne_of_gt (fact_pos n)),
        ih, legendreRec_succ p n hp.1, Nat.add_comm]

theorem pow_gt_of_ge_two (p k : Nat) (hp : 2 ≤ p) : k < p ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ]
    have h1 : p ^ k * 2 ≤ p ^ k * p := Nat.mul_le_mul_left (p ^ k) hp
    omega

theorem legendreRec_eq_sum1To (p n : Nat) (hp : 2 ≤ p) :
    legendreRec p n = sum1To (fun k => n / p ^ k) n := by
  have hgen : ∀ B n, n ≤ B → legendreRec p n = sum1To (fun k => n / p ^ k) B := by
    intro B
    induction B with
    | zero =>
      intro n hn
      have hn0 : n = 0 := by omega
      subst hn0
      simp [legendreRec_zero, sum1To, sumRange]
    | succ B ih =>
      intro n hn
      cases n with
      | zero =>
        rw [legendreRec_zero]
        unfold sum1To
        have hzero : sumRange (fun k => 0 / p ^ (k + 1)) (B + 1) = sumRange (fun _ => 0) (B + 1) := by
          apply sumRange_congr; intro k _; exact Nat.zero_div _
        rw [hzero, sumRange_zero]
      | succ m =>
        have hleg : legendreRec p (m + 1) = (m + 1) / p + legendreRec p ((m + 1) / p) := by
          conv => lhs; unfold legendreRec
          simp only [hp, ↓reduceDIte]
        rw [hleg]
        have hdiv_lt : (m + 1) / p < m + 1 := Nat.div_lt_self (Nat.succ_pos m) hp
        have hdiv_le : (m + 1) / p ≤ B := by omega
        rw [ih ((m + 1) / p) hdiv_le]
        have hshift : ∀ t, (m + 1) / p + sum1To (fun k => ((m + 1) / p) / p ^ k) t =
            sum1To (fun k => (m + 1) / p ^ k) (t + 1) := by
          intro t
          induction t with
          | zero => simp [sum1To, sumRange]
          | succ t iht =>
            unfold sum1To at iht ⊢
            simp only [sumRange]
            rw [← Nat.add_assoc, iht]
            congr 1
            rw [Nat.div_div_eq_div_mul, Nat.mul_comm p (p ^ (t + 1)), ← Nat.pow_succ]
        exact hshift B
  exact hgen n n (Nat.le_refl n)

/-- Theorem B1 (Legendre's Exact Valuation Formula): For any prime `p` and any `n : Nat`,
    `ν_p(n!) = ∑_{k=1}^{n} ⌊n / p^k⌋`. -/
theorem legendre_valuation (p n : Nat) (hp : IsPrime p) :
    padicValNat p (fact n) = sum1To (fun k => n / p ^ k) n := by
  rw [padicValNat_fact_eq_legendreRec p n hp, legendreRec_eq_sum1To p n hp.1]

def digitSum (p : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 =>
    if h : 2 ≤ p then
      have : (n + 1) / p < n + 1 := Nat.div_lt_self (Nat.succ_pos n) h
      (n + 1) % p + digitSum p ((n + 1) / p)
    else n + 1

theorem digitSum_zero (p : Nat) : digitSum p 0 = 0 := by
  simp [digitSum]

theorem legendreRec_digit_sum (p n : Nat) (hp : 2 ≤ p) :
    (p - 1) * legendreRec p n + digitSum p n = n := by
  induction n using strongInd with
  | _ n ih =>
    cases n with
    | zero => simp [legendreRec_zero, digitSum_zero]
    | succ m =>
      have hlt : (m + 1) / p < m + 1 := Nat.div_lt_self (Nat.succ_pos m) hp
      have hleg : legendreRec p (m + 1) = (m + 1) / p + legendreRec p ((m + 1) / p) := by
        conv => lhs; unfold legendreRec
        simp only [hp, ↓reduceDIte]
      have hdig : digitSum p (m + 1) = (m + 1) % p + digitSum p ((m + 1) / p) := by
        conv => lhs; unfold digitSum
        simp only [hp, ↓reduceDIte]
      rw [hleg, hdig, Nat.mul_add]
      have hih := ih ((m + 1) / p) hlt
      have hdm := Nat.div_add_mod (m + 1) p
      have hmul : (p - 1) * ((m + 1) / p) + (m + 1) / p = p * ((m + 1) / p) := by
        have : (p - 1 + 1) * ((m + 1) / p) = p * ((m + 1) / p) := by congr 1; omega
        rw [Nat.add_mul, Nat.one_mul] at this
        exact this
      omega

/-- Theorem B2 (Legendre Base-`p` Digit Sum Identity): For every prime `p` and `n : Nat`,
    `(p - 1) * ν_p(n!) + s_p(n) = n`. -/
theorem legendre_digit_sum (p n : Nat) (hp : IsPrime p) :
    (p - 1) * padicValNat p (fact n) + digitSum p n = n := by
  rw [padicValNat_fact_eq_legendreRec p n hp]
  exact legendreRec_digit_sum p n hp.1

theorem binom_central_pos (n : Nat) : 0 < binom (2 * n) n := by
  have h := binom_mul_fact (2 * n) n (by omega)
  have hpos := fact_pos (2 * n)
  by_cases h0 : binom (2 * n) n = 0
  · rw [h0, Nat.zero_mul] at h; omega
  · omega

theorem div_two_mul_sub_two_div_le_one (n d : Nat) (hd : 0 < d) :
    (2 * n) / d - 2 * (n / d) ≤ 1 ∧ 2 * (n / d) ≤ (2 * n) / d := by
  have h1 := Nat.div_add_mod n d
  have h2 := Nat.div_add_mod (2 * n) d
  have hr1 : n % d < d := Nat.mod_lt n hd
  have hr2 : (2 * n) % d < d := Nat.mod_lt (2 * n) hd
  have hlo : 2 * (n / d) ≤ (2 * n) / d := by
    by_cases h : 2 * (n / d) ≤ (2 * n) / d
    · exact h
    · have : d * ((2 * n) / d + 1) ≤ d * (2 * (n / d)) := Nat.mul_le_mul_left d (by omega)
      rw [Nat.mul_add, Nat.mul_one] at this
      have : d * (2 * (n / d)) = 2 * (d * (n / d)) := by ac_rfl
      omega
  have hhi : (2 * n) / d ≤ 2 * (n / d) + 1 := by
    by_cases h : (2 * n) / d ≤ 2 * (n / d) + 1
    · exact h
    · have : d * (2 * (n / d) + 2) ≤ d * ((2 * n) / d) := Nat.mul_le_mul_left d (by omega)
      rw [Nat.mul_add] at this
      have : d * (2 * (n / d)) = 2 * (d * (n / d)) := by ac_rfl
      omega
  omega

/-- Theorem B3 (Central-Binomial Prime-Power Ceiling): For every prime `p` and `n ≥ 1`,
    `p ^ ν_p(binom (2n) n) ≤ 2n`. -/
theorem central_binom_padicVal_bound (p n : Nat) (hp : IsPrime p) (hn : 1 ≤ n) :
    p ^ padicValNat p (binom (2 * n) n) ≤ 2 * n := by
  have hmul := binom_mul_fact (2 * n) n (by omega)
  have hsub : 2 * n - n = n := by omega
  rw [hsub] at hmul
  have hv_eq : padicValNat p (binom (2 * n) n) + 2 * padicValNat p (fact n) =
      padicValNat p (fact (2 * n)) := by
    have h1 := padicValNat_mul hp (Nat.ne_of_gt (binom_central_pos n))
      (Nat.mul_ne_zero (Nat.ne_of_gt (fact_pos n)) (Nat.ne_of_gt (fact_pos n)))
    have h2 := padicValNat_mul hp (Nat.ne_of_gt (fact_pos n)) (Nat.ne_of_gt (fact_pos n))
    rw [hmul] at h1
    omega
  have hleg2n := legendre_valuation p (2 * n) hp
  have hlegn := legendre_valuation p n hp
  have hlegn_ext : sum1To (fun k => n / p ^ k) n = sum1To (fun k => n / p ^ k) (2 * n) := by
    symm
    rw [sum1To_split_le (fun k => n / p ^ k) (by omega : n ≤ 2 * n)]
    have hz : sumRange (fun k => n / p ^ (n + k + 1)) (2 * n - n) = sumRange (fun _ => 0) (2 * n - n) := by
      apply sumRange_congr
      intro k _
      have hlt := pow_gt_of_ge_two p (n + k + 1) hp.1
      exact Nat.div_eq_of_lt (by omega)
    rw [hz, sumRange_zero, Nat.add_zero]
  have hv_sum : padicValNat p (binom (2 * n) n) =
      sum1To (fun k => (2 * n) / p ^ k - 2 * (n / p ^ k)) (2 * n) := by
    have hadd : sum1To (fun k => (2 * n) / p ^ k - 2 * (n / p ^ k)) (2 * n) +
        2 * sum1To (fun k => n / p ^ k) (2 * n) =
        sum1To (fun k => (2 * n) / p ^ k) (2 * n) := by
      have h2s : 2 * sum1To (fun k => n / p ^ k) (2 * n) =
          sum1To (fun k => 2 * (n / p ^ k)) (2 * n) := by
        unfold sum1To
        induction (2 * n) with
        | zero => simp [sumRange]
        | succ t iht => simp only [sumRange, Nat.mul_add, iht]
      rw [h2s, ← sum1To_add]
      apply sum1To_congr
      intro k _ _
      have hd := div_two_mul_sub_two_div_le_one n (p ^ k) (Nat.pow_pos (by have := hp.1; omega))
      omega
    omega
  have hle_count : padicValNat p (binom (2 * n) n) ≤
      sum1To (fun k => if p ^ k ≤ 2 * n then 1 else 0) (2 * n) := by
    rw [hv_sum]
    apply sumRange_le_sumRange
    intro k _
    by_cases hpk : p ^ (k + 1) ≤ 2 * n
    · simp only [hpk, ↓reduceIte]
      exact (div_two_mul_sub_two_div_le_one n (p ^ (k + 1)) (Nat.pow_pos (by have := hp.1; omega))).1
    · simp only [hpk, ↓reduceIte]
      have h0 : (2 * n) / p ^ (k + 1) = 0 := Nat.div_eq_of_lt (by omega)
      omega
  have hpow_count : ∀ B M, 1 ≤ M → p ^ sum1To (fun k => if p ^ k ≤ M then 1 else 0) B ≤ M := by
    intro B M hM
    induction B with
    | zero => simpa [sum1To, sumRange] using hM
    | succ B ih =>
      unfold sum1To at ih ⊢
      simp only [sumRange]
      by_cases hpk : p ^ (B + 1) ≤ M
      · simp only [hpk, ↓reduceIte]
        have hcnt_le : sumRange (fun k => if p ^ (k + 1) ≤ M then 1 else 0) B ≤ B := by
          calc sumRange (fun k => if p ^ (k + 1) ≤ M then 1 else 0) B
              ≤ sumRange (fun _ => 1) B := sumRange_le_sumRange (fun k _ => by split <;> omega)
            _ = B := by rw [sumRange_const, Nat.mul_one]
        calc p ^ (sumRange (fun k => if p ^ (k + 1) ≤ M then 1 else 0) B + 1)
            ≤ p ^ (B + 1) := Nat.pow_le_pow_right (by have := hp.1; omega) (by omega)
          _ ≤ M := hpk
      · simp only [hpk, ↓reduceIte, Nat.add_zero]
        exact ih
  exact Nat.le_trans (Nat.pow_le_pow_right (by have := hp.1; omega) hle_count)
    (hpow_count (2 * n) (2 * n) (by omega))

def primeCount (n : Nat) : Nat :=
  sum1To (fun k => if isPrimeBool k then 1 else 0) n

theorem exists_prime_dvd {n : Nat} (hn : 2 ≤ n) : ∃ p, IsPrime p ∧ p ∣ n := by
  induction n using strongInd with
  | _ n ih =>
    by_cases hp : isPrimeBool n = true
    · exact ⟨n, (isPrimeBool_iff n).mp hp, Nat.dvd_refl n⟩
    · have hnot : hasDivisorIn n 2 n = true := by
        unfold isPrimeBool at hp
        have h2 : ¬(n < 2) := by omega
        simp only [h2, ↓reduceIte] at hp
        cases hval : hasDivisorIn n 2 n with
        | true => rfl
        | false => rw [hval] at hp; contradiction
      rcases (hasDivisorIn_true_iff n 2 n (Nat.le_refl 2) (by omega)).mp hnot with
        ⟨d, hd2, hd2n, hddvd⟩
      have hd_lt : d < n := by
        have : 2 * d ≤ d * d := Nat.mul_le_mul_right d hd2
        omega
      rcases ih d hd_lt hd2 with ⟨p, hpp, hpd⟩
      exact ⟨p, hpp, Nat.dvd_trans hpd hddvd⟩

theorem prod_prime_pow_padicVal (N n : Nat) (hn1 : 1 ≤ n) (hnN : n ≤ N) :
    prod1To (fun p => if isPrimeBool p then p ^ padicValNat p n else 1) N = n := by
  induction n using strongInd with
  | _ n ih =>
    by_cases h1 : n = 1
    · subst h1
      have hones : ∀ m, prod1To (fun p => if isPrimeBool p then p ^ padicValNat p 1 else 1) m = 1 := by
        intro m
        induction m with
        | zero => rfl
        | succ m ihm =>
          unfold prod1To at ihm ⊢
          simp only [prodRange, ihm, Nat.one_mul]
          split
          · rename_i hp
            have hp' := (isPrimeBool_iff _).mp hp
            have hnd : ¬((m + 1) ∣ 1) := by
              intro hd; have := Nat.le_of_dvd Nat.zero_lt_one hd; have := hp'.1; omega
            rw [padicValNat_of_not_dvd hnd, Nat.pow_zero]
          · rfl
      exact hones N
    · rcases exists_prime_dvd (show 2 ≤ n by omega) with ⟨q, hqp, hqdvd⟩
      rcases hqdvd with ⟨m, rfl⟩
      have hm1 : 1 ≤ m := by
        by_cases h0 : m = 0
        · subst h0; simp at hn1
        · omega
      have hq_le : q ≤ N := by
        have := Nat.le_mul_of_pos_right q (by omega : 0 < m)
        omega
      have hm_lt : m < q * m := by
        have := hqp.1
        have := Nat.mul_lt_mul_of_pos_right (show 1 < q by omega) (by omega : 0 < m)
        simpa using this
      have hih := ih m hm_lt hm1 (by omega)
      have hfactor : ∀ B,
          prod1To (fun p => if isPrimeBool p then p ^ padicValNat p (q * m) else 1) B =
          (if q ≤ B then q else 1) *
          prod1To (fun p => if isPrimeBool p then p ^ padicValNat p m else 1) B := by
        intro B
        induction B with
        | zero =>
          have := hqp.1
          have hnot : ¬(q ≤ 0) := by omega
          simp [prod1To, prodRange, hnot]
        | succ B ihB =>
          unfold prod1To at ihB ⊢
          simp only [prodRange, ihB]
          by_cases hqB : q = B + 1
          · subst hqB
            have hnot : ¬(B + 1 ≤ B) := by omega
            have hle : B + 1 ≤ B + 1 := Nat.le_refl _
            have hqbool : isPrimeBool (B + 1) = true := (isPrimeBool_iff (B + 1)).mpr hqp
            simp only [hnot, hle, hqbool, ↓reduceIte, Nat.one_mul]
            rw [padicValNat_mul_prime hqp.1 (by omega), Nat.add_comm 1, Nat.pow_succ,
                Nat.mul_comm _ (B + 1), ← Nat.mul_assoc, Nat.mul_comm _ (B + 1), Nat.mul_assoc]
          · by_cases hpB : isPrimeBool (B + 1) = true
            · have hp' := (isPrimeBool_iff _).mp hpB
              have hndq : ¬((B + 1) ∣ q) := by
                intro hd
                rcases hqp.2 (B + 1) hd with h1' | h2'
                · have := hp'.1; omega
                · exact hqB h2'.symm
              have hv : padicValNat (B + 1) (q * m) = padicValNat (B + 1) m := by
                rw [padicValNat_mul hp' (by have := hqp.1; omega) (by omega),
                    padicValNat_of_not_dvd hndq, Nat.zero_add]
              simp only [hpB, ↓reduceIte, hv]
              by_cases hle : q ≤ B
              · have hle' : q ≤ B + 1 := by omega
                simp only [hle, hle', ↓reduceIte, Nat.mul_assoc]
              · have hle' : ¬(q ≤ B + 1) := by omega
                simp only [hle, hle', ↓reduceIte, Nat.one_mul]
            · simp only [hpB, Bool.false_eq_true, ↓reduceIte, Nat.mul_one]
              by_cases hle : q ≤ B
              · have hle' : q ≤ B + 1 := by omega
                simp only [hle, hle', ↓reduceIte]
              · have hle' : ¬(q ≤ B + 1) := by omega
                simp only [hle, hle', ↓reduceIte]
      rw [hfactor N]
      simp only [hq_le, ↓reduceIte]
      rw [hih]

theorem prod1To_prime_pow_le_const (f : Nat → Nat) (C B : Nat)
    (h : ∀ p, 1 ≤ p → p ≤ B → IsPrime p → f p ≤ C) :
    prod1To (fun p => if isPrimeBool p then f p else 1) B ≤
    C ^ primeCount B := by
  unfold primeCount prod1To sum1To
  induction B with
  | zero => simp [prodRange, sumRange]
  | succ B ih =>
    simp only [prodRange, sumRange]
    have hih := ih (fun p h1 h2 hp => h p h1 (Nat.le_succ_of_le h2) hp)
    by_cases hpB : isPrimeBool (B + 1) = true
    · simp only [hpB, ↓reduceIte, Nat.pow_succ]
      exact Nat.mul_le_mul hih (h (B + 1) (by omega) (Nat.le_refl _) ((isPrimeBool_iff _).mp hpB))
    · simp only [hpB, Bool.false_eq_true, ↓reduceIte, Nat.mul_one, Nat.add_zero]
      exact hih

/-- Theorem A4 (Exact Integer Chebyshev Lower Bound): For every `m ≥ 1`,
    `4^m ≤ (2m + 1) * (2m)^{π(2m)}`. -/
theorem chebyshev_prime_count_lower_exp (m : Nat) (hm : 1 ≤ m) :
    4 ^ m ≤ (2 * m + 1) * (2 * m) ^ primeCount (2 * m) := by
  have h1 := central_binom_lower_bound m
  have hbd : binom (2 * m) m ≤ (2 * m) ^ primeCount (2 * m) := by
    have hB : 2 * m ≤ max (2 * m) (binom (2 * m) m) := Nat.le_max_left _ _
    have hB2 : binom (2 * m) m ≤ max (2 * m) (binom (2 * m) m) := Nat.le_max_right _ _
    have hprod := prod_prime_pow_padicVal (max (2 * m) (binom (2 * m) m)) (binom (2 * m) m)
      (binom_central_pos m) hB2
    have htrim : prod1To (fun p => if isPrimeBool p then p ^ padicValNat p (binom (2 * m) m) else 1)
        (max (2 * m) (binom (2 * m) m)) =
        prod1To (fun p => if isPrimeBool p then p ^ padicValNat p (binom (2 * m) m) else 1) (2 * m) := by
      rw [prod1To_split_le (fun p => if isPrimeBool p then p ^ padicValNat p (binom (2 * m) m) else 1) hB]
      have htail : prodRange (fun k =>
          if isPrimeBool (2 * m + k + 1) then (2 * m + k + 1) ^ padicValNat (2 * m + k + 1) (binom (2 * m) m) else 1)
          (max (2 * m) (binom (2 * m) m) - 2 * m) = 1 := by
        induction (max (2 * m) (binom (2 * m) m) - 2 * m) with
        | zero => rfl
        | succ t iht =>
          simp only [prodRange, iht, Nat.one_mul]
          split
          · rename_i hp
            have hp' := (isPrimeBool_iff _).mp hp
            have hnd : ¬((2 * m + t + 1) ∣ binom (2 * m) m) := by
              intro hd
              have hm_eq := binom_mul_fact (2 * m) m (by omega)
              have hd2 : (2 * m + t + 1) ∣ fact (2 * m) := by
                rw [← hm_eq]; exact dvd_mul_right_of_dvd hd _
              exact prime_not_dvd_fact hp' (by omega) hd2
            rw [padicValNat_of_not_dvd hnd, Nat.pow_zero]
          · rfl
      rw [htail, Nat.mul_one]
    rw [← hprod, htrim]
    exact prod1To_prime_pow_le_const (fun p => p ^ padicValNat p (binom (2 * m) m)) (2 * m) (2 * m)
      (fun p _ _ hp => central_binom_padicVal_bound p m hp hm)
  exact Nat.le_trans h1 (Nat.mul_le_mul_left (2 * m + 1) hbd)

/-! ## Section 5: Theorem C — Exact Non-Asymptotic Dirichlet Hyperbola Identity -/

def divisorCount (n : Nat) : Nat :=
  sum1To (fun d => if d ∣ n then 1 else 0) n

def divisorSummatory (n : Nat) : Nat :=
  sum1To divisorCount n

theorem divisorSummatory_eq_sum_floor (n : Nat) :
    divisorSummatory n = sum1To (fun k => n / k) n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    unfold divisorSummatory sum1To at ih ⊢
    simp only [sumRange]
    rw [ih, Nat.div_self (Nat.succ_pos n)]
    have hstep : sumRange (fun k => (n + 1) / (k + 1)) n =
        sumRange (fun k => n / (k + 1)) n +
        sumRange (fun k => if (k + 1) ∣ (n + 1) then 1 else 0) n := by
      rw [← sumRange_add]
      apply sumRange_congr
      intro k _
      exact nat_succ_div n (k + 1) (Nat.succ_pos k)
    rw [hstep]
    unfold divisorCount sum1To
    simp only [sumRange, Nat.dvd_refl, ↓reduceIte]
    omega

theorem sum1To_indicator_le_div (n a : Nat) (ha : 1 ≤ a) :
    sum1To (fun b => if a * b ≤ n then 1 else 0) n = n / a := by
  have hdiv_le : n / a ≤ n := Nat.div_le_self n a
  rw [sum1To_split_le (fun b => if a * b ≤ n then 1 else 0) hdiv_le]
  have h1 : sum1To (fun b => if a * b ≤ n then 1 else 0) (n / a) = n / a := by
    have hcongr : sum1To (fun b => if a * b ≤ n then 1 else 0) (n / a) =
        sum1To (fun _ => 1) (n / a) := by
      apply sum1To_congr
      intro b _ hb
      have hmul : a * b ≤ n := by
        calc a * b ≤ a * (n / a) := Nat.mul_le_mul_left a hb
          _ ≤ n := Nat.mul_div_le n a
      simp [hmul]
    rw [hcongr, sum1To_const, Nat.mul_one]
  have h2 : sumRange (fun k => if a * (n / a + k + 1) ≤ n then 1 else 0) (n - n / a) = 0 := by
    have hcongr : sumRange (fun k => if a * (n / a + k + 1) ≤ n then 1 else 0) (n - n / a) =
        sumRange (fun _ => 0) (n - n / a) := by
      apply sumRange_congr
      intro k _
      have hgt : ¬(a * (n / a + k + 1) ≤ n) := by
        have hdm := Nat.div_add_mod n a
        have hmod := Nat.mod_lt n (by omega : 0 < a)
        have hle : a * (n / a + 1) ≤ a * (n / a + k + 1) := Nat.mul_le_mul_left a (by omega)
        rw [Nat.mul_add, Nat.mul_one] at hle
        omega
      simp [hgt]
    rw [hcongr, sumRange_zero]
  rw [h1, h2, Nat.add_zero]

/-- Theorem C1 (Dirichlet Hyperbola Identity — Additive Form): For every `n : Nat`,
    `D(n) + ⌊√n⌋² = 2 ∑_{k=1}^{⌊√n⌋} ⌊n / k⌋`. -/
theorem dirichlet_hyperbola_additive (n : Nat) :
    divisorSummatory n + Nat.sqrt n * Nat.sqrt n =
    2 * sum1To (fun k => n / k) (Nat.sqrt n) := by
  rw [divisorSummatory_eq_sum_floor]
  let u := Nat.sqrt n
  have hu2 : u * u ≤ n := Nat.sqrt_le n
  have hu_lt : n < (u + 1) * (u + 1) := Nat.lt_succ_sqrt n
  have hu_le_n : u ≤ n := by
    cases hu : u with
    | zero => exact Nat.zero_le n
    | succ u' =>
      have h1 : (u' + 1) * (u' + 1) ≤ n := hu ▸ hu2
      have h2 : u' + 1 ≤ (u' + 1) * (u' + 1) := Nat.le_mul_self (u' + 1)
      omega
  rw [sum1To_split_le (fun k => n / k) hu_le_n]
  have htail : sumRange (fun k => n / (u + k + 1)) (n - u) + u * u =
      sum1To (fun k => n / k) u := by
    have hstep1 : sumRange (fun k => n / (u + k + 1)) (n - u) =
        sumRange (fun k => sum1To (fun b => if (u + k + 1) * b ≤ n then 1 else 0) u) (n - u) := by
      apply sumRange_congr
      intro k _
      rw [← sum1To_indicator_le_div n (u + k + 1) (by omega)]
      rw [sum1To_split_le (fun b => if (u + k + 1) * b ≤ n then 1 else 0) hu_le_n]
      have hzero : sumRange (fun j => if (u + k + 1) * (u + j + 1) ≤ n then 1 else 0) (n - u) = 0 := by
        have hcongr : sumRange (fun j => if (u + k + 1) * (u + j + 1) ≤ n then 1 else 0) (n - u) =
            sumRange (fun _ => 0) (n - u) := by
          apply sumRange_congr
          intro j _
          have hgt : ¬((u + k + 1) * (u + j + 1) ≤ n) := by
            have : (u + 1) * (u + 1) ≤ (u + k + 1) * (u + j + 1) :=
              Nat.mul_le_mul (by omega) (by omega)
            omega
          simp [hgt]
        rw [hcongr, sumRange_zero]
      rw [hzero, Nat.add_zero]
    rw [hstep1]
    unfold sum1To
    rw [sumRange_swap]
    have hcomb : sumRange (fun j => sumRange (fun k => if (u + k + 1) * (j + 1) ≤ n then 1 else 0) (n - u)) u +
        u * u =
        sumRange (fun j => sumRange (fun k => if (u + k + 1) * (j + 1) ≤ n then 1 else 0) (n - u) + u) u := by
      rw [sumRange_add, sumRange_const]
    rw [hcomb]
    apply sumRange_congr
    intro j hj
    dsimp only
    rw [← sum1To_indicator_le_div n (j + 1) (by omega)]
    rw [sum1To_split_le (fun a => if (j + 1) * a ≤ n then 1 else 0) hu_le_n]
    have hlow : sum1To (fun a => if (j + 1) * a ≤ n then 1 else 0) u = u := by
      have hcongr : sum1To (fun a => if (j + 1) * a ≤ n then 1 else 0) u = sum1To (fun _ => 1) u := by
        apply sum1To_congr
        intro a _ ha
        have hle : (j + 1) * a ≤ n := by
          calc (j + 1) * a ≤ u * u := Nat.mul_le_mul (by omega) ha
            _ ≤ n := hu2
        simp [hle]
      rw [hcongr, sum1To_const, Nat.mul_one]
    rw [hlow, Nat.add_comm]
    congr 1
    apply sumRange_congr
    intro k _
    rw [Nat.mul_comm]
  change sum1To (fun k => n / k) u + sumRange (fun k => n / (u + k + 1)) (n - u) + u * u =
         2 * sum1To (fun k => n / k) u
  omega

/-- Theorem C2 (Dirichlet Hyperbola Identity — Standard Subtraction Form): For every `n : Nat`,
    `D(n) = 2 ∑_{k=1}^{⌊√n⌋} ⌊n / k⌋ - ⌊√n⌋²`. -/
theorem dirichlet_hyperbola_exact (n : Nat) :
    divisorSummatory n =
    2 * sum1To (fun k => n / k) (Nat.sqrt n) - Nat.sqrt n * Nat.sqrt n := by
  have h := dirichlet_hyperbola_additive n
  omega

/-! ## Section 6: Theorem D — Exact Rationals, Telescoping, Möbius-Squarefree, and Gauss Circle -/

/-- Exact rational numbers `num / den` with positive denominator `den > 0`. -/
structure RatQ where
  num : Int
  den : Nat
  den_pos : 0 < den

namespace RatQ

def ofNat (n : Nat) : RatQ := ⟨n, 1, Nat.zero_lt_one⟩
def ofInt (z : Int) : RatQ := ⟨z, 1, Nat.zero_lt_one⟩

def add (x y : RatQ) : RatQ :=
  ⟨x.num * y.den + y.num * x.den, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def neg (x : RatQ) : RatQ :=
  ⟨-x.num, x.den, x.den_pos⟩

def sub (x y : RatQ) : RatQ := add x (neg y)

def mul (x y : RatQ) : RatQ :=
  ⟨x.num * y.num, x.den * y.den, Nat.mul_pos x.den_pos y.den_pos⟩

def eqv (x y : RatQ) : Prop := x.num * y.den = y.num * x.den
def le (x y : RatQ) : Prop := x.num * y.den ≤ y.num * x.den
def lt (x y : RatQ) : Prop := x.num * y.den < y.num * x.den

instance : Add RatQ := ⟨add⟩
instance : Sub RatQ := ⟨sub⟩
instance : Neg RatQ := ⟨neg⟩
instance : Mul RatQ := ⟨mul⟩
instance : LE RatQ := ⟨le⟩
instance : LT RatQ := ⟨lt⟩

theorem lt_of_le_of_lt {x y z : RatQ} (hxy : x ≤ y) (hyz : y < z) : x < z := by
  show x.num * z.den < z.num * x.den
  have h1 : x.num * y.den ≤ y.num * x.den := hxy
  have h2 : y.num * z.den < z.num * y.den := hyz
  have hy_pos : (0 : Int) < y.den := Int.natCast_pos.mpr y.den_pos
  have hz_pos : (0 : Int) < z.den := Int.natCast_pos.mpr z.den_pos
  have hx_pos : (0 : Int) < x.den := Int.natCast_pos.mpr x.den_pos
  have h1' : (x.num * y.den) * z.den ≤ (y.num * x.den) * z.den :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt hz_pos)
  have h2' : (y.num * z.den) * x.den < (z.num * y.den) * x.den :=
    Int.mul_lt_mul_of_pos_right h2 hx_pos
  have hmid : (y.num * x.den) * z.den = (y.num * z.den) * x.den := by ac_rfl
  have hcomb : (x.num * y.den) * z.den < (z.num * y.den) * x.den :=
    Int.lt_of_le_of_lt (hmid ▸ h1') h2'
  have hl : (x.num * y.den) * z.den = (x.num * z.den) * y.den := by ac_rfl
  have hr : (z.num * y.den) * x.den = (z.num * x.den) * y.den := by ac_rfl
  rw [hl, hr] at hcomb
  exact Int.lt_of_mul_lt_mul_right hcomb (Int.le_of_lt hy_pos)

theorem add_le_add {a b c d : RatQ} (h1 : a ≤ b) (h2 : c ≤ d) : a + c ≤ b + d := by
  show (a.num * c.den + c.num * a.den) * (b.den * d.den : Nat) ≤
       (b.num * d.den + d.num * b.den) * (a.den * c.den : Nat)
  have ha : (0 : Int) < a.den := Int.natCast_pos.mpr a.den_pos
  have hb : (0 : Int) < b.den := Int.natCast_pos.mpr b.den_pos
  have hc : (0 : Int) < c.den := Int.natCast_pos.mpr c.den_pos
  have hd : (0 : Int) < d.den := Int.natCast_pos.mpr d.den_pos
  have h1' : (a.num * b.den) * ((c.den : Int) * d.den) ≤ (b.num * a.den) * ((c.den : Int) * d.den) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt (Int.mul_pos hc hd))
  have h2' : (c.num * d.den) * ((a.den : Int) * b.den) ≤ (d.num * c.den) * ((a.den : Int) * b.den) :=
    Int.mul_le_mul_of_nonneg_right h2 (Int.le_of_lt (Int.mul_pos ha hb))
  simp only [Int.natCast_mul]
  have e1 : (a.num * c.den) * ((b.den : Int) * d.den) = (a.num * b.den) * ((c.den : Int) * d.den) := by ac_rfl
  have e2 : (c.num * a.den) * ((b.den : Int) * d.den) = (c.num * d.den) * ((a.den : Int) * b.den) := by ac_rfl
  have e3 : (b.num * d.den) * ((a.den : Int) * c.den) = (b.num * a.den) * ((c.den : Int) * d.den) := by ac_rfl
  have e4 : (d.num * b.den) * ((a.den : Int) * c.den) = (d.num * c.den) * ((a.den : Int) * b.den) := by ac_rfl
  rw [Int.add_mul, Int.add_mul, e1, e2, e3, e4]
  exact Int.add_le_add h1' h2'

def sumRangeRat (f : Nat → RatQ) : Nat → RatQ
  | 0 => ofNat 0
  | n + 1 => sumRangeRat f n + f n

theorem sumRangeRat_le {f g : Nat → RatQ} {n : Nat} (h : ∀ k, k < n → f k ≤ g k) :
    sumRangeRat f n ≤ sumRangeRat g n := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ n ih =>
    exact add_le_add (ih (fun k hk => h k (Nat.lt_succ_of_lt hk))) (h n (Nat.lt_succ_self n))

theorem eqv_le_of_eqv {x y : RatQ} (h : eqv x y) : x ≤ y := Int.le_of_eq h

theorem telescope_eqv (a : Nat → RatQ) (n : Nat) :
    eqv (sumRangeRat (fun k => a k - a (k + 1)) n) (a 0 - a n) := by
  induction n with
  | zero =>
    unfold eqv sumRangeRat ofNat
    change (0 : Int) * (((a 0).den * (a 0).den : Nat) : Int) =
           ((a 0).num * ((a 0).den : Int) + -(a 0).num * ((a 0).den : Int)) * (1 : Int)
    simp only [Int.zero_mul, Int.mul_one, Int.neg_mul]
    omega
  | succ n ih =>
    let S := sumRangeRat (fun k => a k - a (k + 1)) n
    have hih : S.num * ((a 0).den * (a n).den : Nat) =
        ((a 0).num * (a n).den + -(a n).num * (a 0).den) * S.den := ih
    show (S.num * ((a n).den * (a (n + 1)).den : Nat) +
          ((a n).num * (a (n + 1)).den + -(a (n + 1)).num * (a n).den) * S.den) *
          ((a 0).den * (a (n + 1)).den : Nat) =
         ((a 0).num * (a (n + 1)).den + -(a (n + 1)).num * (a 0).den) *
          (S.den * ((a n).den * (a (n + 1)).den) : Nat)
    simp only [Int.natCast_mul] at hih ⊢
    have hmul := congrArg (fun z => z * ((a (n + 1)).den : Int) * ((a (n + 1)).den : Int)) hih
    let sN := S.num; let sD := (S.den : Int)
    let a0N := (a 0).num; let a0D := ((a 0).den : Int)
    let anN := (a n).num; let anD := ((a n).den : Int)
    let a1N := (a (n + 1)).num; let a1D := ((a (n + 1)).den : Int)
    have h1 : sN * (anD * a1D) * (a0D * a1D) = sN * (a0D * anD) * a1D * a1D := by ac_rfl
    rw [Int.add_mul, h1, hmul]
    rw [Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul]
    simp only [Int.neg_mul]
    have t1 : a0N * anD * sD * a1D * a1D = a0N * a1D * (sD * (anD * a1D)) := by ac_rfl
    have t2 : anN * a0D * sD * a1D * a1D = anN * a1D * sD * (a0D * a1D) := by ac_rfl
    have t4 : a1N * anD * sD * (a0D * a1D) = a1N * a0D * (sD * (anD * a1D)) := by ac_rfl
    dsimp only [sN, sD, a0N, a0D, anN, anD, a1N, a1D] at t1 t2 t4
    rw [t1, t2, t4]
    omega

end RatQ

/-- Half-integer inverse square step: for every `d ≥ 1`, `1/d^2 < 1/(d - 1/2) - 1/(d + 1/2)`. -/
theorem half_int_inv_sq_step (d : Nat) (hd : 1 ≤ d) :
    RatQ.mk 1 (d * d) (Nat.mul_pos hd hd) <
    RatQ.mk 2 (2 * d - 1) (by omega) - RatQ.mk 2 (2 * d + 1) (by omega) := by
  show (1 : Int) * ((2 * d - 1) * (2 * d + 1) : Nat) <
       (2 * ((2 * d + 1 : Nat) : Int) + -(2 : Int) * ((2 * d - 1 : Nat) : Int)) * ((d * d : Nat) : Int)
  have h1 : ((2 * d - 1 : Nat) : Int) = 2 * (d : Int) - 1 := by omega
  have h2 : ((2 * d + 1 : Nat) : Int) = 2 * (d : Int) + 1 := by omega
  simp only [Int.natCast_mul, h1, h2, Int.one_mul]
  have hl : (2 * (d : Int) - 1) * (2 * (d : Int) + 1) = 4 * ((d : Int) * (d : Int)) - 1 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
    have : 2 * (d : Int) * (2 * (d : Int)) = 4 * ((d : Int) * (d : Int)) := by
      calc 2 * (d : Int) * (2 * (d : Int)) = (2 * 2) * ((d : Int) * (d : Int)) := by ac_rfl
        _ = 4 * ((d : Int) * (d : Int)) := rfl
    rw [this]; omega
  have hr : (2 * (2 * (d : Int) + 1) + -(2 : Int) * (2 * (d : Int) - 1)) = 4 := by omega
  rw [hl, hr]
  omega

/-- Theorem D1 (Telescoping Half-Integer Inverse-Square Tail): For all `D ≥ 1` and all `M : Nat`,
    `∑_{k=0}^{M-1} 1/(D + 1 + k)^2 < 1/(D + 1/2) = 2/(2D + 1)`. -/
theorem half_int_inv_sq_telescope (D M : Nat) (hD : 1 ≤ D) :
    RatQ.sumRangeRat (fun k => RatQ.mk 1 ((D + 1 + k) * (D + 1 + k)) (Nat.mul_pos (by omega) (by omega))) M <
    RatQ.mk 2 (2 * D + 1) (by omega) := by
  let a : Nat → RatQ := fun k => RatQ.mk 2 (2 * (D + k) + 1) (by omega)
  have hle : RatQ.sumRangeRat (fun k => RatQ.mk 1 ((D + 1 + k) * (D + 1 + k)) (Nat.mul_pos (by omega) (by omega))) M ≤
      RatQ.sumRangeRat (fun k => a k - a (k + 1)) M := by
    apply RatQ.sumRangeRat_le
    intro k _
    have hs := half_int_inv_sq_step (D + 1 + k) (by omega)
    have heq1 : 2 * (D + 1 + k) - 1 = 2 * (D + k) + 1 := by omega
    have heq2 : 2 * (D + 1 + k) + 1 = 2 * (D + (k + 1)) + 1 := by omega
    have hlt : RatQ.mk 1 ((D + 1 + k) * (D + 1 + k)) (Nat.mul_pos (by omega) (by omega)) <
        a k - a (k + 1) := by
      show (1 : Int) * ((2 * (D + k) + 1) * (2 * (D + (k + 1)) + 1) : Nat) <
           (2 * ((2 * (D + (k + 1)) + 1 : Nat) : Int) + -(2 : Int) * ((2 * (D + k) + 1 : Nat) : Int)) *
           (((D + 1 + k) * (D + 1 + k) : Nat) : Int)
      rw [← heq1, ← heq2]
      exact hs
    exact Int.le_of_lt hlt
  have htel := RatQ.eqv_le_of_eqv (RatQ.telescope_eqv a M)
  have hlt_end : a 0 - a M < RatQ.mk 2 (2 * D + 1) (by omega) := by
    show ((2 : Int) * ((2 * (D + M) + 1 : Nat) : Int) + -(2 : Int) * ((2 * (D + 0) + 1 : Nat) : Int)) *
         ((2 * D + 1 : Nat) : Int) <
         (2 : Int) * (((2 * (D + 0) + 1) * (2 * (D + M) + 1) : Nat) : Int)
    simp only [Nat.add_zero, Int.natCast_mul]
    have hpos : (0 : Int) < ((2 * D + 1 : Nat) : Int) := by omega
    have h1 : (2 : Int) * ((2 * (D + M) + 1 : Nat) : Int) * ((2 * D + 1 : Nat) : Int) =
        (2 : Int) * (((2 * D + 1 : Nat) : Int) * ((2 * (D + M) + 1 : Nat) : Int)) := by ac_rfl
    have hneg : -(2 : Int) * ((2 * D + 1 : Nat) : Int) * ((2 * D + 1 : Nat) : Int) < 0 := by
      have hp : (0 : Int) < ((2 * D + 1 : Nat) : Int) * ((2 * D + 1 : Nat) : Int) :=
        Int.mul_pos hpos hpos
      have : -(2 : Int) * ((2 * D + 1 : Nat) : Int) * ((2 * D + 1 : Nat) : Int) =
          -(2 * (((2 * D + 1 : Nat) : Int) * ((2 * D + 1 : Nat) : Int))) := by
        simp only [Int.neg_mul]; congr 1; ac_rfl
      omega
    rw [Int.add_mul, h1]
    omega
  exact RatQ.lt_of_le_of_lt hle (RatQ.lt_of_le_of_lt htel hlt_end)

/-- Theorem D2 (Algebraic Quadratic-Endpoint Inequality): For every integer `D ≥ 1` and every
    rational `u ∈ [D, D + 1]`, `2 u^2 + D(2D + 1) < 2u(2D + 1)` (equivalently `u^2/(D+1/2) + D < 2u`),
    proved directly from the exact identity `2u(2D + 1) - (2u^2 + D(2D + 1)) = 2(u - D)(D + 1 - u) + D`. -/
theorem convex_quadratic_endpoint_bound (D : Nat) (hD : 1 ≤ D) (u : RatQ)
    (hlo : RatQ.ofNat D ≤ u) (hhi : u ≤ RatQ.ofNat (D + 1)) :
    RatQ.ofNat 2 * (u * u) + RatQ.ofNat (D * (2 * D + 1)) <
    RatQ.ofNat (2 * (2 * D + 1)) * u := by
  have h1 : (D : Int) * (u.den : Int) ≤ u.num := by
    have hlo' : (D : Int) * (u.den : Int) ≤ u.num * (1 : Int) := hlo
    omega
  have h2 : u.num ≤ ((D + 1 : Nat) : Int) * (u.den : Int) := by
    have hhi' : u.num * (1 : Int) ≤ ((D + 1 : Nat) : Int) * (u.den : Int) := hhi
    omega
  have hprod : 0 ≤ (u.num - (D : Int) * (u.den : Int)) *
      (((D + 1 : Nat) : Int) * (u.den : Int) - u.num) :=
    Int.mul_nonneg (by omega) (by omega)
  have hden_pos : (0 : Int) < (u.den : Int) * (u.den : Int) :=
    Int.mul_pos (Int.natCast_pos.mpr u.den_pos) (Int.natCast_pos.mpr u.den_pos)
  have hD_pos : (0 : Int) < (D : Int) * ((u.den : Int) * (u.den : Int)) :=
    Int.mul_pos (by omega) hden_pos
  show ((2 : Int) * (u.num * u.num) * 1 + ((D * (2 * D + 1) : Nat) : Int) * (1 * (u.den * u.den) : Nat)) *
       (1 * u.den : Nat) <
       (((2 * (2 * D + 1) : Nat) : Int) * u.num) * (1 * (u.den * u.den) * 1 : Nat)
  let x := u.num
  let q := (u.den : Int)
  let d := (D : Int)
  have hident : 2 * (2 * d + 1) * x * q - (2 * (x * x) + d * (2 * d + 1) * (q * q)) =
      2 * ((x - d * q) * ((d + 1) * q - x)) + d * (q * q) := by
    have e1 : (x - d * q) * ((d + 1) * q - x) =
        x * (d * q) + x * q - x * x - d * d * (q * q) - d * (q * q) + d * q * x := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add]
      have p1 : d * q * (d * q) = d * d * (q * q) := by ac_rfl
      have p2 : d * q * q = d * (q * q) := by ac_rfl
      rw [p1, p2]
      omega
    rw [e1]
    have p3 : 2 * (2 * d + 1) * x * q = 4 * (x * (d * q)) + 2 * (x * q) := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul]
      have q1 : 2 * (2 * d) * x * q = 4 * (x * (d * q)) := by
        calc 2 * (2 * d) * x * q = (2 * 2) * (x * (d * q)) := by ac_rfl
          _ = 4 * (x * (d * q)) := rfl
      have q2 : 2 * 1 * x * q = 2 * (x * q) := by ac_rfl
      rw [q1, q2]
    have p4 : d * (2 * d + 1) * (q * q) = 2 * (d * d * (q * q)) + d * (q * q) := by
      rw [Int.mul_add, Int.add_mul, Int.mul_one]
      have : d * (2 * d) * (q * q) = 2 * (d * d * (q * q)) := by ac_rfl
      rw [this]
    have p5 : d * q * x = x * (d * q) := by ac_rfl
    rw [p3, p4, p5]
    omega
  have hcast : ((D + 1 : Nat) : Int) = d + 1 := by omega
  rw [hcast] at hprod
  dsimp only [x, q, d] at hident hprod ⊢
  have hstrict : 2 * (u.num * u.num) + (D : Int) * (2 * (D : Int) + 1) * ((u.den : Int) * (u.den : Int)) <
      2 * (2 * (D : Int) + 1) * u.num * (u.den : Int) := by omega
  have hmulq := Int.mul_lt_mul_of_pos_right hstrict (Int.natCast_pos.mpr u.den_pos)
  simp only [Nat.one_mul, Nat.mul_one, Int.mul_one, Int.natCast_mul, Int.natCast_add]
  have hR : (2 : Int) * (2 * (D : Int) + 1) * u.num * (u.den : Int) * (u.den : Int) =
      ((2 : Nat) : Int) * (((2 : Nat) : Int) * (D : Int) + ((1 : Nat) : Int)) * u.num * ((u.den : Int) * (u.den : Int)) := by
    have c1 : ((2 : Nat) : Int) = 2 := rfl
    have c2 : ((1 : Nat) : Int) = 1 := rfl
    rw [c1, c2]; ac_rfl
  have hL : (2 * (u.num * u.num) + (D : Int) * (2 * (D : Int) + 1) * ((u.den : Int) * (u.den : Int))) * (u.den : Int) =
      (2 * (u.num * u.num) + (D : Int) * (((2 : Nat) : Int) * (D : Int) + ((1 : Nat) : Int)) * ((u.den : Int) * (u.den : Int))) * (u.den : Int) := rfl
  rw [← hR, ← hL]
  exact hmulq

/-- Theorem D3 (Euler–Mascheroni Positive Telescoping Bound): For all `m ≥ 1` and all `M : Nat`,
    `∑_{k=0}^{M-1} (1/(m+k) - 1/(m+k+1)) = 1/m - 1/(m+M) < 1/m` (and in particular `< 1` at `m = 1`). -/
theorem euler_mascheroni_telescoping_bound (m M : Nat) (hm : 1 ≤ m) :
    RatQ.sumRangeRat (fun k => RatQ.mk 1 (m + k) (by omega) - RatQ.mk 1 (m + k + 1) (by omega)) M <
    RatQ.mk 1 m hm := by
  let a : Nat → RatQ := fun k => RatQ.mk 1 (m + k) (by omega)
  have htel := RatQ.eqv_le_of_eqv (RatQ.telescope_eqv a M)
  have hlt : a 0 - a M < RatQ.mk 1 m hm := by
    show ((1 : Int) * ((m + M : Nat) : Int) + -(1 : Int) * ((m + 0 : Nat) : Int)) * (m : Int) <
         (1 : Int) * (((m + 0) * (m + M) : Nat) : Int)
    simp only [Nat.add_zero, Int.natCast_mul, Int.one_mul, Int.neg_mul]
    have hmp : (0 : Int) < (m : Int) * (m : Int) := Int.mul_pos (by omega) (by omega)
    have hcomm : ((m + M : Nat) : Int) * (m : Int) = (m : Int) * ((m + M : Nat) : Int) := Int.mul_comm _ _
    have hneg : -((m : Int)) * (m : Int) = -((m : Int) * (m : Int)) := Int.neg_mul _ _
    rw [Int.add_mul, hcomm, hneg]
    omega
  exact RatQ.lt_of_le_of_lt htel hlt

/-- Theorem D4 (Exact Rational Bounds for `ln 2`, `ln 3`, Mertens `C_pp`, and Dirichlet `[1,4)`):
    Verifies every rational inequality used in the paper's analytic corollaries without unproved decimals. -/
theorem rational_log_mertens_dirichlet_bounds :
    (11 * 81 < 56 * 16) ∧
    (1123 * 10 < 7 * 1620) ∧
    (240 < 263) ∧
    (923 * 10 < 11 * 840) ∧
    (7 * 3 + 11 + 5 * 24 * 60 / 160 = 77) ∧ (77 * 10 < 13 * 60) ∧
    (10 - 7 = 3) ∧ (3 * 8 - 11 = 13) ∧
    (53 < 6 * 20) ∧ (207 - 120 < 6 * 40) ∧ (81 - 50 < 6 * 10) := by
  decide

/-! ### Exact Möbius Function and Squarefree Counting Identity -/

def minPrimeFactorLoop (n : Nat) : Nat → Nat → Nat
  | _, 0 => n
  | d, fuel + 1 =>
    if d * d > n then n
    else if n % d == 0 then d
    else minPrimeFactorLoop n (d + 1) fuel

def minPrimeFactor (n : Nat) : Nat :=
  if n < 2 then 0 else minPrimeFactorLoop n 2 n

def mobius : Nat → Int
  | 0 => 0
  | 1 => 1
  | n + 2 =>
    let p := minPrimeFactor (n + 2)
    if h : 2 ≤ p ∧ p ∣ (n + 2) then
      let q := (n + 2) / p
      if p ∣ q then 0
      else
        have : q < n + 2 := Nat.div_lt_self (Nat.succ_pos _) h.1
        Int.neg (mobius q)
    else 0

theorem mobius_one : mobius 1 = 1 := by simp [mobius]

def isSquarefreeBool (n : Nat) : Bool :=
  if n == 0 then false else mobius n != 0

def squarefreeCount (N : Nat) : Nat :=
  sum1To (fun n => if isSquarefreeBool n then 1 else 0) N

theorem minPrimeFactorLoop_spec (n d fuel : Nat) (hd : 2 ≤ d) (hn : d ≤ n) (hfuel : n < d + fuel)
    (hno : ∀ k, 2 ≤ k → k < d → ¬(k ∣ n)) :
    let p := minPrimeFactorLoop n d fuel
    IsPrime p ∧ p ∣ n ∧ ∀ k, 2 ≤ k → k < p → ¬(k ∣ n) := by
  induction fuel generalizing d with
  | zero => omega
  | succ fuel ih =>
    simp only [minPrimeFactorLoop]
    by_cases hgt : d * d > n
    · simp only [hgt, ↓reduceIte]
      have hpn : IsPrime n := by
        refine ⟨by omega, fun k hk => ?_⟩
        by_cases hk1 : k = 1
        · exact Or.inl hk1
        · by_cases hkn : k = n
          · exact Or.inr hkn
          · exfalso
            rcases hk with ⟨q, hq⟩
            have hk2 : 2 ≤ k := by
              by_cases h0 : k = 0
              · subst h0; simp at hq; omega
              · omega
            have hq2 : 2 ≤ q := by
              by_cases h0 : q = 0
              · subst h0; simp at hq; omega
              · by_cases h1 : q = 1
                · subst h1; simp at hq; omega
                · omega
            by_cases hkq : k ≤ q
            · have hk_lt : k < d := by
                by_cases hlt : k < d
                · exact hlt
                · have h1 : d * d ≤ k * k := Nat.mul_le_mul (by omega) (by omega)
                  have h2 : k * k ≤ k * q := Nat.mul_le_mul_left k hkq
                  omega
              exact hno k hk2 hk_lt ⟨q, hq⟩
            · have hq_lt : q < d := by
                by_cases hlt : q < d
                · exact hlt
                · have h1 : d * d ≤ q * q := Nat.mul_le_mul (by omega) (by omega)
                  have h2 : q * q ≤ k * q := Nat.mul_le_mul_right q (by omega)
                  omega
              exact hno q hq2 hq_lt ⟨k, by rw [hq, Nat.mul_comm]⟩
      refine ⟨hpn, Nat.dvd_refl n, fun k hk2 hkn hdvd => ?_⟩
      rcases hpn.2 k hdvd with h1 | h2 <;> omega
    · simp only [hgt, ↓reduceIte]
      by_cases hdvd : (n % d == 0) = true
      · simp only [hdvd, ↓reduceIte]
        have hddvd : d ∣ n := Nat.dvd_of_mod_eq_zero (beq_iff_eq.mp hdvd)
        have hpd : IsPrime d := by
          refine ⟨hd, fun k hk => ?_⟩
          by_cases hk1 : k = 1
          · exact Or.inl hk1
          · by_cases hkd : k = d
            · exact Or.inr hkd
            · exfalso
              have hk_pos : 0 < k := by
                rcases hk with ⟨q, hq⟩
                by_cases h0 : k = 0
                · subst h0; simp at hq; omega
                · omega
              have hk_lt : k < d := by
                have := Nat.le_of_dvd (by omega) hk
                omega
              exact hno k (by omega) hk_lt (Nat.dvd_trans hk hddvd)
        exact ⟨hpd, hddvd, hno⟩
      · simp only [hdvd, Bool.false_eq_true, ↓reduceIte]
        have hnd : ¬(d ∣ n) := fun h => hdvd (beq_iff_eq.mpr (Nat.mod_eq_zero_of_dvd h))
        have hd1_le : d + 1 ≤ n := by
          by_cases hdn : d = n
          · subst hdn; exact absurd (Nat.dvd_refl d) hnd
          · omega
        exact ih (d + 1) (by omega) hd1_le (by omega) (fun k hk2 hkd => by
          by_cases hkd' : k = d
          · subst hkd'; exact hnd
          · exact hno k hk2 (by omega))

theorem minPrimeFactor_spec (n : Nat) (hn : 2 ≤ n) :
    IsPrime (minPrimeFactor n) ∧ minPrimeFactor n ∣ n ∧
    ∀ k, 2 ≤ k → k < minPrimeFactor n → ¬(k ∣ n) := by
  unfold minPrimeFactor
  have hnot : ¬(n < 2) := by omega
  simp only [hnot, ↓reduceIte]
  exact minPrimeFactorLoop_spec n 2 n (Nat.le_refl 2) hn (by omega) (fun _ hk2 hlt => by omega)

theorem mobius_mul_prime_of_not_dvd {p m : Nat} (hp : IsPrime p) (hm : 1 ≤ m) (hnd : ¬(p ∣ m)) :
    mobius (p * m) = -(mobius m) := by
  induction m using strongInd generalizing p with
  | _ m ih =>
    have hpm2 : 2 ≤ p * m := by
      have := hp.1
      have := Nat.mul_le_mul_left p hm
      omega
    cases hpm : p * m with
    | zero => omega
    | succ r =>
      cases r with
      | zero => omega
      | succ s =>
        have hspec := minPrimeFactor_spec (s + 2) (by omega)
        let q := minPrimeFactor (s + 2)
        have hq_unfold : mobius (s + 2) =
            if q ∣ ((s + 2) / q) then 0 else -(mobius ((s + 2) / q)) := by
          conv => lhs; unfold mobius
          simp only [hspec.1.1, hspec.2.1, and_self, ↓reduceDIte]
          rfl
        rw [hq_unfold]
        by_cases hqp : q = p
        · have hdiv : (s + 2) / q = m := by
            rw [hqp, ← hpm]; exact Nat.mul_div_right m (by have := hp.1; omega)
          rw [hdiv, hqp]
          simp only [hnd, ↓reduceIte]
        · have hqm : q ∣ m := by
            have hqpm : q ∣ p * m := hpm ▸ hspec.2.1
            rcases prime_dvd_mul hspec.1 hqpm with hqp' | hqm
            · rcases hp.2 q hqp' with h1 | h2
              · have := hspec.1.1; omega
              · exact absurd h2 hqp
            · exact hqm
          rcases hqm with ⟨m', rfl⟩
          have hm'1 : 1 ≤ m' := by
            by_cases h0 : m' = 0
            · subst h0; simp at hm
            · omega
          have hdiv : (s + 2) / q = p * m' := by
            have : s + 2 = q * (p * m') := by rw [← hpm, Nat.mul_left_comm]
            rw [this]
            exact Nat.mul_div_right (p * m') (by have := hspec.1.1; omega)
          have hnd_p_m' : ¬(p ∣ m') := fun hd => hnd (dvd_mul_left_of_dvd hd q)
          have hnd_q_p : ¬(q ∣ p) := by
            intro hd
            rcases hp.2 q hd with h1 | h2
            · have := hspec.1.1; omega
            · exact hqp h2
          have hq_min_m : minPrimeFactor (q * m') = q := by
            have hs2 := minPrimeFactor_spec (q * m') (by
              have := hspec.1.1; have := Nat.mul_le_mul_left q hm'1; omega)
            let q2 := minPrimeFactor (q * m')
            have hle1 : q2 ≤ q := by
              by_cases h : q2 ≤ q
              · exact h
              · exfalso; exact hs2.2.2 q hspec.1.1 (by omega) (Nat.dvd_mul_right q m')
            have hle2 : q ≤ q2 := by
              by_cases h : q ≤ q2
              · exact h
              · exfalso
                have hq2_pm : q2 ∣ s + 2 := by
                  rw [← hpm]; exact dvd_mul_left_of_dvd hs2.2.1 p
                exact hspec.2.2 q2 hs2.1.1 (by omega) hq2_pm
            omega
          have hmob_m : mobius (q * m') = if q ∣ m' then 0 else -(mobius m') := by
            have hqm2 : 2 ≤ q * m' := by
              have := hspec.1.1; have := Nat.mul_le_mul_left q hm'1; omega
            cases hqm_eq : q * m' with
            | zero => omega
            | succ a =>
              cases a with
              | zero => omega
              | succ b =>
                conv => lhs; unfold mobius
                have hmin : minPrimeFactor (b + 2) = q := hqm_eq ▸ hq_min_m
                have hq2 : 2 ≤ q := hspec.1.1
                have hqdvd : q ∣ (b + 2) := hqm_eq ▸ Nat.dvd_mul_right q m'
                have hdiv2 : (b + 2) / q = m' := by
                  rw [← hqm_eq]; exact Nat.mul_div_right m' (by have := hspec.1.1; omega)
                simp only [hmin, hq2, hqdvd, and_self, ↓reduceDIte, hdiv2]
                rfl
          rw [hdiv, hmob_m]
          by_cases hqm' : q ∣ m'
          · have hqpm' : q ∣ p * m' := dvd_mul_left_of_dvd hqm' p
            simp [hqpm', hqm']
          · have hnqpm' : ¬(q ∣ p * m') := by
              intro hd
              rcases prime_dvd_mul hspec.1 hd with h1 | h2
              · exact hnd_q_p h1
              · exact hqm' h2
            simp only [hnqpm', hqm', ↓reduceIte]
            have hlt : m' < q * m' := by
              have := hspec.1.1
              have := Nat.mul_lt_mul_of_pos_right (show 1 < q by omega) (by omega : 0 < m')
              simpa using this
            rw [ih m' hlt hp hm'1 hnd_p_m']

theorem mobius_mul_prime_sq {p m : Nat} (hp : IsPrime p) :
    mobius (p * (p * m)) = 0 := by
  by_cases hm : m = 0
  · subst hm; simp [mobius]
  · induction m using strongInd generalizing p with
    | _ m ih =>
      have hppm2 : 2 ≤ p * (p * m) := by
        have := hp.1
        have h1 : 1 ≤ m := by omega
        have h2 : p ≤ p * m := by simpa using Nat.mul_le_mul_left p h1
        have h3 : 1 ≤ p * m := by omega
        have h4 : p ≤ p * (p * m) := by simpa using Nat.mul_le_mul_left p h3
        omega
      cases heq : p * (p * m) with
      | zero => omega
      | succ r =>
        cases r with
        | zero => omega
        | succ s =>
          have hspec := minPrimeFactor_spec (s + 2) (by omega)
          let q := minPrimeFactor (s + 2)
          have hq_unfold : mobius (s + 2) =
              if q ∣ ((s + 2) / q) then 0 else -(mobius ((s + 2) / q)) := by
            conv => lhs; unfold mobius
            simp only [hspec.1.1, hspec.2.1, and_self, ↓reduceDIte]
            rfl
          rw [hq_unfold]
          by_cases hqp : q = p
          · have hdiv : (s + 2) / q = q * m := by
              rw [hqp, ← heq]; exact Nat.mul_div_right (p * m) (by have := hp.1; omega)
            rw [hdiv]
            simp only [Nat.dvd_mul_right q m, ↓reduceIte]
          · have hqm : q ∣ m := by
              have hq1 : q ∣ p * (p * m) := heq ▸ hspec.2.1
              rcases prime_dvd_mul hspec.1 hq1 with h1 | h2
              · rcases hp.2 q h1 with h1' | h2'
                · have := hspec.1.1; omega
                · exact absurd h2' hqp
              · rcases prime_dvd_mul hspec.1 h2 with h1' | h2'
                · rcases hp.2 q h1' with h1'' | h2''
                  · have := hspec.1.1; omega
                  · exact absurd h2'' hqp
                · exact h2'
            rcases hqm with ⟨m', rfl⟩
            have hm'0 : m' ≠ 0 := by intro h0; subst h0; simp at hm
            have hdiv : (s + 2) / q = p * (p * m') := by
              have : s + 2 = q * (p * (p * m')) := by
                rw [← heq]; ac_rfl
              rw [this]
              exact Nat.mul_div_right _ (by have := hspec.1.1; omega)
            rw [hdiv]
            split
            · rfl
            · have hlt : m' < q * m' := by
                have := hspec.1.1
                have := Nat.mul_lt_mul_of_pos_right (show 1 < q by omega) (Nat.pos_of_ne_zero hm'0)
                simpa using this
              rw [ih m' hlt hp hm'0]
              rfl

theorem sum1ToInt_neg (f : Nat → Int) (n : Nat) :
    sum1ToInt (fun k => -(f k)) n = -(sum1ToInt f n) := by
  unfold sum1ToInt
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumRangeInt, ih]
    omega

theorem sum1ToInt_split (f : Nat → Int) (a b : Nat) :
    sum1ToInt f (a + b) = sum1ToInt f a + sumRangeInt (fun k => f (a + k + 1)) b := by
  unfold sum1ToInt
  induction b with
  | zero => simp [sumRangeInt]
  | succ b ih =>
    rw [← Nat.add_assoc, sumRangeInt, ih, sumRangeInt]
    have : a + b + 1 = a + (b + 1) := by omega
    rw [this]
    omega

theorem sum1ToInt_extend_zero {f : Nat → Int} {a b : Nat} (hab : a ≤ b)
    (hzero : ∀ k, a < k → k ≤ b → f k = 0) :
    sum1ToInt f b = sum1ToInt f a := by
  have heq : a + (b - a) = b := by omega
  have hsp := sum1ToInt_split f a (b - a)
  rw [heq] at hsp
  rw [hsp]
  have hz : sumRangeInt (fun k => f (a + k + 1)) (b - a) = 0 := by
    have hcongr : sumRangeInt (fun k => f (a + k + 1)) (b - a) = sumRangeInt (fun _ => 0) (b - a) := by
      apply sumRangeInt_congr
      intro k hk
      exact hzero (a + k + 1) (by omega) (by omega)
    rw [hcongr, sumRangeInt_zero]
  rw [hz, Int.add_zero]

theorem sum1ToInt_mul_filter (p : Nat) (hp : 1 ≤ p) (f : Nat → Int) (M : Nat) :
    sum1ToInt (fun d => if p ∣ d then f d else 0) (p * M) =
    sum1ToInt (fun k => f (p * k)) M := by
  induction M with
  | zero => simp [sum1ToInt, sumRangeInt]
  | succ M ih =>
    have heq : p * (M + 1) = p * M + p := Nat.mul_succ p M
    rw [heq, sum1ToInt_split, ih]
    unfold sum1ToInt at ih ⊢
    simp only [sumRangeInt]
    have hblock : sumRangeInt (fun k => if p ∣ (p * M + k + 1) then f (p * M + k + 1) else 0) p =
        f (p * (M + 1)) := by
      have hp1 : (p - 1) + 1 = p := by omega
      have hsr : sumRangeInt (fun k => if p ∣ (p * M + k + 1) then f (p * M + k + 1) else 0) p =
          sumRangeInt (fun k => if p ∣ (p * M + k + 1) then f (p * M + k + 1) else 0) (p - 1) +
          (if p ∣ (p * M + (p - 1) + 1) then f (p * M + (p - 1) + 1) else 0) := by
        conv => lhs; arg 2; rw [← hp1]
        rfl
      rw [hsr]
      have hlast : p * M + (p - 1) + 1 = p * (M + 1) := by rw [Nat.mul_succ]; omega
      rw [hlast]
      simp only [Nat.dvd_mul_right p (M + 1), ↓reduceIte]
      have hpre : sumRangeInt (fun k => if p ∣ (p * M + k + 1) then f (p * M + k + 1) else 0) (p - 1) = 0 := by
        have hcongr : sumRangeInt (fun k => if p ∣ (p * M + k + 1) then f (p * M + k + 1) else 0) (p - 1) =
            sumRangeInt (fun _ => 0) (p - 1) := by
          apply sumRangeInt_congr
          intro k hk
          have hnd : ¬(p ∣ (p * M + k + 1)) := by
            intro hd
            have hadd : p * M + k + 1 = p * M + (k + 1) := by omega
            rw [hadd] at hd
            have h1 : p ∣ (k + 1) := (Nat.dvd_add_right (Nat.dvd_mul_right p M)).mp hd
            have := Nat.le_of_dvd (Nat.succ_pos k) h1
            omega
          simp [hnd]
        rw [hcongr, sumRangeInt_zero]
      rw [hpre, Int.zero_add]
    rw [hblock]

theorem dvd_of_dvd_prime_pow_mul {p e m d : Nat} (hp : IsPrime p) (hnd : ¬(p ∣ d))
    (hdvd : d ∣ p ^ e * m) : d ∣ m := by
  induction e with
  | zero => simpa using hdvd
  | succ e ih =>
    apply ih
    rw [Nat.pow_succ, Nat.mul_comm (p ^ e) p, Nat.mul_assoc] at hdvd
    have hg : Nat.gcd p d = 1 := gcd_eq_one_of_prime_not_dvd hp hnd
    rcases bezout p d with ⟨u, v, huv⟩
    rw [hg] at huv
    change (1 : Int) = u * (p : Int) + v * (d : Int) at huv
    rcases hdvd with ⟨q, hq⟩
    have hpm : (p : Int) * ((p ^ e * m : Nat) : Int) = (d : Int) * (q : Int) := by
      have := congrArg Int.ofNat hq; simpa [Int.natCast_mul] using this
    have hzi : ((p ^ e * m : Nat) : Int) = (d : Int) * (u * (q : Int) + v * ((p ^ e * m : Nat) : Int)) := by
      calc ((p ^ e * m : Nat) : Int) = (1 : Int) * ((p ^ e * m : Nat) : Int) := (Int.one_mul _).symm
        _ = (u * (p : Int) + v * (d : Int)) * ((p ^ e * m : Nat) : Int) := by rw [huv]
        _ = u * ((p : Int) * ((p ^ e * m : Nat) : Int)) + v * (d : Int) * ((p ^ e * m : Nat) : Int) := by
            rw [Int.add_mul, Int.mul_assoc u]
        _ = u * ((d : Int) * (q : Int)) + v * (d : Int) * ((p ^ e * m : Nat) : Int) := by rw [hpm]
        _ = (d : Int) * (u * (q : Int)) + (d : Int) * (v * ((p ^ e * m : Nat) : Int)) := by
            rw [Int.mul_left_comm u (d : Int), Int.mul_comm v (d : Int), Int.mul_assoc (d : Int)]
        _ = (d : Int) * (u * (q : Int) + v * ((p ^ e * m : Nat) : Int)) := (Int.mul_add _ _ _).symm
    exact Int.ofNat_dvd.mp ⟨u * (q : Int) + v * ((p ^ e * m : Nat) : Int), hzi⟩

theorem strip_prime_factor {p k : Nat} (hp : IsPrime p) (hk : 1 ≤ k) (hpk : p ∣ k) :
    ∃ e m, 1 ≤ e ∧ 1 ≤ m ∧ ¬(p ∣ m) ∧ k = p ^ e * m := by
  induction k using strongInd with
  | _ k ih =>
    rcases hpk with ⟨k', rfl⟩
    have hk'1 : 1 ≤ k' := by
      by_cases h0 : k' = 0
      · subst h0; simp at hk
      · omega
    by_cases hpk' : p ∣ k'
    · have hlt : k' < p * k' := by
        have := hp.1
        have := Nat.mul_lt_mul_of_pos_right (show 1 < p by omega) (by omega : 0 < k')
        simpa using this
      rcases ih k' hlt hk'1 hpk' with ⟨e, m, he, hm, hnd, heq⟩
      refine ⟨e + 1, m, by omega, hm, hnd, ?_⟩
      rw [heq, Nat.pow_succ, Nat.mul_comm (p ^ e) p, Nat.mul_assoc]
    · exact ⟨1, k', Nat.le_refl 1, hk'1, hpk', by simp⟩

/-- Theorem D5 (Exact Möbius Divisor Cancellation): For every `n ≥ 1`,
    `∑_{d ∣ n} μ(d) = 1` if `n = 1` and `0` if `n > 1`. -/
theorem sum_divisors_mobius (n : Nat) (hn : 1 ≤ n) :
    sum1ToInt (fun d => if d ∣ n then mobius d else 0) n = if n = 1 then 1 else 0 := by
  by_cases h1 : n = 1
  · subst h1
    simp [sum1ToInt, sumRangeInt, mobius_one]
  · simp only [h1, ↓reduceIte]
    rcases exists_prime_dvd (show 2 ≤ n by omega) with ⟨p, hp, hpn⟩
    rcases strip_prime_factor hp hn hpn with ⟨e, m, he, hm, hnd_m, hn_eq⟩
    have hsplit : sum1ToInt (fun d => if d ∣ n then mobius d else 0) n =
        sum1ToInt (fun d => if ¬(p ∣ d) then (if d ∣ n then mobius d else 0) else 0) n +
        sum1ToInt (fun d => if p ∣ d then (if d ∣ n then mobius d else 0) else 0) n := by
      rw [← sum1ToInt_add]
      apply sum1ToInt_congr
      intro d _ _
      by_cases hpd : p ∣ d <;> simp [hpd]
    rw [hsplit]
    have hm_le_n : m ≤ n := by
      rw [hn_eq]
      have hpe : 1 ≤ p ^ e := Nat.pow_pos (by have := hp.1; omega)
      calc m = 1 * m := (Nat.one_mul m).symm
        _ ≤ p ^ e * m := Nat.mul_le_mul_right m hpe
    have hpart1 : sum1ToInt (fun d => if ¬(p ∣ d) then (if d ∣ n then mobius d else 0) else 0) n =
        sum1ToInt (fun d => if d ∣ m then mobius d else 0) m := by
      have hcongr : sum1ToInt (fun d => if ¬(p ∣ d) then (if d ∣ n then mobius d else 0) else 0) n =
          sum1ToInt (fun d => if d ∣ m then mobius d else 0) n := by
        apply sum1ToInt_congr
        intro d _ _
        by_cases hpd : p ∣ d
        · have hndm : ¬(d ∣ m) := fun hdm => hnd_m (Nat.dvd_trans hpd hdm)
          simp [hpd, hndm]
        · have hiff : (d ∣ n) ↔ (d ∣ m) := by
            constructor
            · intro hdn; exact dvd_of_dvd_prime_pow_mul hp hpd (hn_eq ▸ hdn)
            · intro hdm; rw [hn_eq]; exact dvd_mul_left_of_dvd hdm _
          simp [hpd, hiff]
      rw [hcongr]
      exact sum1ToInt_extend_zero hm_le_n (fun k hk _ => by
        have hnd : ¬(k ∣ m) := fun hd => by have := Nat.le_of_dvd (by omega) hd; omega
        simp [hnd])
    have hpart2 : sum1ToInt (fun d => if p ∣ d then (if d ∣ n then mobius d else 0) else 0) n =
        -(sum1ToInt (fun d => if d ∣ m then mobius d else 0) m) := by
      have hn_mul : n = p * (p ^ (e - 1) * m) := by
        rw [hn_eq]
        have he1 : e = (e - 1) + 1 := by omega
        have hpe : p ^ e = p * p ^ (e - 1) := by
          conv => lhs; rw [he1]
          rw [Nat.pow_succ, Nat.mul_comm]
        rw [hpe, Nat.mul_assoc]
      rw [hn_mul, sum1ToInt_mul_filter p (by have := hp.1; omega)]
      have hcongr : sum1ToInt (fun k => if p * k ∣ p * (p ^ (e - 1) * m) then mobius (p * k) else 0)
          (p ^ (e - 1) * m) =
          sum1ToInt (fun k => if k ∣ m then -(mobius k) else 0) (p ^ (e - 1) * m) := by
        apply sum1ToInt_congr
        intro k hk1 _
        by_cases hpk : p ∣ k
        · rcases hpk with ⟨k', rfl⟩
          have hndm : ¬(p * k' ∣ m) := fun hd => hnd_m (Nat.dvd_trans (Nat.dvd_mul_right p k') hd)
          simp [mobius_mul_prime_sq hp, hndm]
        · have hiff : (p * k ∣ p * (p ^ (e - 1) * m)) ↔ (k ∣ m) := by
            constructor
            · intro hd
              have hd2 : k ∣ p ^ (e - 1) * m := (Nat.mul_dvd_mul_iff_left (by have := hp.1; omega)).mp hd
              exact dvd_of_dvd_prime_pow_mul hp hpk hd2
            · intro hkm
              exact Nat.mul_dvd_mul_left p (dvd_mul_left_of_dvd hkm _)
          simp only [hiff]
          split
          · exact mobius_mul_prime_of_not_dvd hp hk1 hpk
          · rfl
      rw [hcongr]
      have hm_le2 : m ≤ p ^ (e - 1) * m := by
        have hpe : 1 ≤ p ^ (e - 1) := Nat.pow_pos (by have := hp.1; omega)
        calc m = 1 * m := (Nat.one_mul m).symm
          _ ≤ p ^ (e - 1) * m := Nat.mul_le_mul_right m hpe
      rw [sum1ToInt_extend_zero hm_le2 (fun k hk _ => by
        have hnd : ¬(k ∣ m) := fun hd => by have := Nat.le_of_dvd (by omega) hd; omega
        simp [hnd])]
      rw [← sum1ToInt_neg]
      apply sum1ToInt_congr
      intro k _ _
      split <;> simp
    rw [hpart1, hpart2]
    omega

/-- Square-root of the largest square dividing `n` (for `n ≥ 1`). -/
def sqPart : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 =>
    let p := minPrimeFactor (n + 2)
    if h : 2 ≤ p ∧ p ∣ (n + 2) then
      let q := (n + 2) / p
      if p ∣ q then
        have : q / p < n + 2 := by
          have h1 : q < n + 2 := Nat.div_lt_self (Nat.succ_pos _) h.1
          have h2 : q / p ≤ q := Nat.div_le_self q p
          omega
        p * sqPart (q / p)
      else
        have : q < n + 2 := Nat.div_lt_self (Nat.succ_pos _) h.1
        sqPart q
    else 1

theorem sqPart_one : sqPart 1 = 1 := by simp [sqPart]

theorem sqPart_pos (n : Nat) (hn : 1 ≤ n) : 1 ≤ sqPart n := by
  induction n using strongInd with
  | _ n ih =>
    match n with
    | 0 => omega
    | 1 => rw [sqPart_one]; exact Nat.le_refl 1
    | m + 2 =>
      conv => rhs; unfold sqPart
      have hspec := minPrimeFactor_spec (m + 2) (by omega)
      let p := minPrimeFactor (m + 2)
      simp only [hspec.1.1, hspec.2.1, and_self, ↓reduceDIte]
      let q := (m + 2) / p
      have hq_pos : 1 ≤ q := by
        rcases hspec.2.1 with ⟨k, hk⟩
        have hqeq : q = k := by
          show (m + 2) / p = k
          rw [hk]; exact Nat.mul_div_right k (by have := hspec.1.1; omega)
        by_cases hk0 : k = 0
        · subst hk0; simp at hk
        · omega
      have hq_lt : q < m + 2 := Nat.div_lt_self (Nat.succ_pos _) hspec.1.1
      change 1 ≤ if p ∣ q then p * sqPart (q / p) else sqPart q
      split
      · rename_i hpq
        rcases hpq with ⟨r, hr⟩
        have hr_eq : q / p = r := by rw [hr]; exact Nat.mul_div_right r (by have := hspec.1.1; omega)
        have hr_pos : 1 ≤ q / p := by
          by_cases hr0 : r = 0
          · subst hr0; simp at hr; omega
          · omega
        have hqp_lt : q / p < m + 2 := Nat.lt_of_le_of_lt (Nat.div_le_self q p) hq_lt
        have hih := ih (q / p) hqp_lt hr_pos
        have := Nat.mul_le_mul (show 1 ≤ p by have := hspec.1.1; omega) hih
        simpa using this
      · exact ih q hq_lt hq_pos

theorem sqPart_dvd_iff (n : Nat) (hn : 1 ≤ n) :
    ∀ d, d * d ∣ n ↔ d ∣ sqPart n := by
  induction n using strongInd with
  | _ n ih =>
    intro d
    match n with
    | 0 => omega
    | 1 =>
      rw [sqPart_one]
      constructor
      · intro h
        have hd : d * d = 1 := Nat.eq_one_of_dvd_one h
        have hd1 : d = 1 := by
          cases d with
          | zero => simp at hd
          | succ d' =>
            cases d' with
            | zero => rfl
            | succ d'' =>
              have h4 : 2 * 2 ≤ (d'' + 2) * (d'' + 2) := Nat.mul_le_mul (by omega) (by omega)
              have h1 : (d'' + 2) * (d'' + 2) = 1 := hd
              omega
        subst hd1; exact Nat.dvd_refl 1
      · intro h
        have hd1 : d = 1 := Nat.eq_one_of_dvd_one h
        subst hd1; exact Nat.dvd_refl 1
    | m + 2 =>
      have hspec := minPrimeFactor_spec (m + 2) (by omega)
      let p := minPrimeFactor (m + 2)
      have hp : IsPrime p := hspec.1
      let q := (m + 2) / p
      have hm_eq : m + 2 = p * q := (Nat.mul_div_cancel' hspec.2.1).symm
      have hq_pos : 1 ≤ q := by
        have hne : q ≠ 0 := by intro hq0; rw [hq0, Nat.mul_zero] at hm_eq; omega
        exact Nat.pos_of_ne_zero hne
      have hq_lt : q < m + 2 := Nat.div_lt_self (Nat.succ_pos _) hp.1
      have hunf : sqPart (m + 2) = if p ∣ q then p * sqPart (q / p) else sqPart q := by
        conv => lhs; unfold sqPart
        simp only [hspec.1.1, hspec.2.1, and_self, ↓reduceDIte]
        rfl
      rw [hunf]
      by_cases hpq : p ∣ q
      · simp only [hpq, ↓reduceIte]
        let r := q / p
        have hq_eq : q = p * r := (Nat.mul_div_cancel' hpq).symm
        have hr_pos : 1 ≤ r := by
          have hne : r ≠ 0 := by intro hr0; rw [hr0, Nat.mul_zero] at hq_eq; omega
          exact Nat.pos_of_ne_zero hne
        have hr_lt : r < m + 2 := Nat.lt_of_le_of_lt (Nat.div_le_self q p) hq_lt
        have hih := ih r hr_lt hr_pos
        have hm2_eq : m + 2 = (p * p) * r := by rw [hm_eq, hq_eq, Nat.mul_assoc]
        constructor
        · intro hdd
          by_cases hpd : p ∣ d
          · rcases hpd with ⟨d', rfl⟩
            have hdd' : d' * d' ∣ r := by
              rw [hm2_eq] at hdd
              have hrearr : (p * d') * (p * d') = (p * p) * (d' * d') := by ac_rfl
              rw [hrearr] at hdd
              exact (Nat.mul_dvd_mul_iff_left (Nat.mul_pos (by have := hp.1; omega) (by have := hp.1; omega))).mp hdd
            exact Nat.mul_dvd_mul_left p ((hih d').mp hdd')
          · have hnd_dd : ¬(p ∣ d * d) := by
              intro h; rcases prime_dvd_mul hp h with h1 | h2 <;> exact hpd ‹_›
            have hdd_r : d * d ∣ r := by
              rw [hm2_eq] at hdd
              have heq2 : p * p = p ^ 2 := by simp [Nat.pow_succ]
              rw [heq2] at hdd
              exact dvd_of_dvd_prime_pow_mul hp hnd_dd hdd
            exact dvd_mul_left_of_dvd ((hih d).mp hdd_r) p
        · intro hd
          by_cases hpd : p ∣ d
          · rcases hpd with ⟨d', rfl⟩
            have hd' : d' ∣ sqPart r := (Nat.mul_dvd_mul_iff_left (by have := hp.1; omega)).mp hd
            have hdd' : d' * d' ∣ r := (hih d').mpr hd'
            rw [hm2_eq]
            have hrearr : (p * d') * (p * d') = (p * p) * (d' * d') := by ac_rfl
            rw [hrearr]
            exact Nat.mul_dvd_mul_left (p * p) hdd'
          · have hd_sr : d ∣ sqPart r := by
              have h1 : d ∣ p ^ 1 * sqPart r := by simpa using hd
              exact dvd_of_dvd_prime_pow_mul hp hpd h1
            have hdd_r : d * d ∣ r := (hih d).mpr hd_sr
            rw [hm2_eq]
            exact dvd_mul_left_of_dvd hdd_r (p * p)
      · simp only [hpq, ↓reduceIte]
        have hih := ih q hq_lt hq_pos
        constructor
        · intro hdd
          have hnd : ¬(p ∣ d) := by
            intro hpd
            rcases hpd with ⟨d', rfl⟩
            rw [hm_eq] at hdd
            have hrearr : (p * d') * (p * d') = p * (p * (d' * d')) := by ac_rfl
            rw [hrearr] at hdd
            have h1 : p * (d' * d') ∣ q := (Nat.mul_dvd_mul_iff_left (by have := hp.1; omega)).mp hdd
            exact hpq (Nat.dvd_trans (Nat.dvd_mul_right p (d' * d')) h1)
          have hnd_dd : ¬(p ∣ d * d) := by
            intro h; rcases prime_dvd_mul hp h with h1 | h2 <;> exact hnd ‹_›
          have hdd_q : d * d ∣ q := by
            rw [hm_eq] at hdd
            have h1 : d * d ∣ p ^ 1 * q := by simpa using hdd
            exact dvd_of_dvd_prime_pow_mul hp hnd_dd h1
          exact (hih d).mp hdd_q
        · intro hd
          have hdd_q : d * d ∣ q := (hih d).mpr hd
          rw [hm_eq]
          exact dvd_mul_left_of_dvd hdd_q p

theorem sqPart_eq_one_iff_isSquarefree (n : Nat) (hn : 1 ≤ n) :
    sqPart n = 1 ↔ isSquarefreeBool n = true := by
  induction n using strongInd with
  | _ n ih =>
    match n with
    | 0 => omega
    | 1 => simp [sqPart_one, isSquarefreeBool, mobius_one]
    | m + 2 =>
      have hspec := minPrimeFactor_spec (m + 2) (by omega)
      let p := minPrimeFactor (m + 2)
      have hp : IsPrime p := hspec.1
      let q := (m + 2) / p
      have hm_eq : m + 2 = p * q := (Nat.mul_div_cancel' hspec.2.1).symm
      have hq_pos : 1 ≤ q := by
        have hne : q ≠ 0 := by intro hq0; rw [hq0, Nat.mul_zero] at hm_eq; omega
        exact Nat.pos_of_ne_zero hne
      have hq_lt : q < m + 2 := Nat.div_lt_self (Nat.succ_pos _) hp.1
      have hsq_unf : sqPart (m + 2) = if p ∣ q then p * sqPart (q / p) else sqPart q := by
        conv => lhs; unfold sqPart
        simp only [hspec.1.1, hspec.2.1, and_self, ↓reduceDIte]
        rfl
      have hmob_unf : mobius (m + 2) = if p ∣ q then 0 else -(mobius q) := by
        conv => lhs; unfold mobius
        simp only [hspec.1.1, hspec.2.1, and_self, ↓reduceDIte]
        rfl
      unfold isSquarefreeBool
      simp only [Nat.succ_ne_zero, beq_iff_eq, ↓reduceIte, bne_iff_ne, ne_eq, hsq_unf, hmob_unf]
      by_cases hpq : p ∣ q
      · simp only [hpq, ↓reduceIte]
        have hr_pos : 1 ≤ q / p := by
          rcases hpq with ⟨r, hr⟩
          have hr_eq : q / p = r := by rw [hr]; exact Nat.mul_div_right r (by have := hp.1; omega)
          by_cases hr0 : r = 0
          · subst hr0; simp at hr; omega
          · omega
        have hsp_pos := sqPart_pos (q / p) hr_pos
        have hgt1 : 2 ≤ p * sqPart (q / p) := by
          have := hp.1
          have := Nat.mul_le_mul_left p hsp_pos
          omega
        constructor
        · intro h; omega
        · intro h; exact False.elim (h trivial)
      · simp only [hpq, ↓reduceIte]
        have hih := ih q hq_lt hq_pos
        unfold isSquarefreeBool at hih
        have hq_ne0 : q ≠ 0 := by omega
        simp only [hq_ne0, beq_iff_eq, ↓reduceIte, bne_iff_ne, ne_eq] at hih
        rw [hih]
        constructor
        · intro h hneg; exact h (by omega)
        · intro h h0; exact h (by rw [h0]; rfl)

/-- Theorem D6 (Möbius Squarefree Indicator Identity): For every `n ≥ 1`,
    `∑_{d : d^2 ∣ n} μ(d) = 1` if `n` is squarefree and `0` otherwise. -/
theorem mobius_sq_indicator (n : Nat) (hn : 1 ≤ n) :
    sum1ToInt (fun d => if d * d ∣ n then mobius d else 0) n =
    if isSquarefreeBool n then 1 else 0 := by
  have hcongr : sum1ToInt (fun d => if d * d ∣ n then mobius d else 0) n =
      sum1ToInt (fun d => if d ∣ sqPart n then mobius d else 0) n := by
    apply sum1ToInt_congr
    intro d _ _
    simp only [sqPart_dvd_iff n hn d]
  rw [hcongr]
  have hs_pos := sqPart_pos n hn
  have hs_le : sqPart n ≤ n := by
    have hdvd : sqPart n * sqPart n ∣ n := (sqPart_dvd_iff n hn (sqPart n)).mpr (Nat.dvd_refl _)
    have hle1 : sqPart n * sqPart n ≤ n := Nat.le_of_dvd (by omega) hdvd
    have hle2 : sqPart n ≤ sqPart n * sqPart n := Nat.le_mul_self (sqPart n)
    omega
  rw [sum1ToInt_extend_zero hs_le (fun k hk _ => by
    have hnd : ¬(k ∣ sqPart n) := fun hd => by have := Nat.le_of_dvd (by omega) hd; omega
    simp [hnd])]
  rw [sum_divisors_mobius (sqPart n) hs_pos]
  by_cases hsf : isSquarefreeBool n = true
  · have h1 := (sqPart_eq_one_iff_isSquarefree n hn).mpr hsf
    simp [hsf, h1]
  · have hne : sqPart n ≠ 1 := fun h1 => hsf ((sqPart_eq_one_iff_isSquarefree n hn).mp h1)
    simp [hsf, hne]

/-- Theorem D7 (Exact Squarefree Counting Identity): For every `N : Nat`,
    `Q(N) = ∑_{d=1}^{⌊√N⌋} μ(d) * ⌊N / d^2⌋`. -/
theorem squarefree_count_mobius_exact (N : Nat) :
    (squarefreeCount N : Int) =
    sum1ToInt (fun d => mobius d * ((N / (d * d) : Nat) : Int)) (Nat.sqrt N) := by
  have hcast : (squarefreeCount N : Int) =
      sum1ToInt (fun n => if isSquarefreeBool n then (1 : Int) else 0) N := by
    unfold squarefreeCount sum1To sum1ToInt
    induction N with
    | zero => rfl
    | succ N ih =>
      simp only [sumRange, sumRangeInt, Int.natCast_add, ih]
      split <;> simp
  rw [hcast]
  have hsub : sum1ToInt (fun n => if isSquarefreeBool n then (1 : Int) else 0) N =
      sum1ToInt (fun n => sum1ToInt (fun d => if d * d ∣ n then mobius d else 0) N) N := by
    apply sum1ToInt_congr
    intro n hn1 hnN
    rw [← mobius_sq_indicator n hn1]
    symm
    exact sum1ToInt_extend_zero hnN (fun k hk _ => by
      have hnd : ¬(k * k ∣ n) := fun hd => by
        have h1 : k * k ≤ n := Nat.le_of_dvd (by omega) hd
        have h2 : k ≤ k * k := Nat.le_mul_self k
        omega
      simp [hnd])
  rw [hsub, sum1ToInt_swap]
  have hinner : ∀ d, 1 ≤ d → d ≤ N →
      sum1ToInt (fun n => if d * d ∣ n then mobius d else 0) N =
      mobius d * ((N / (d * d) : Nat) : Int) := by
    intro d hd _
    have hdd_pos : 0 < d * d := Nat.mul_pos (by omega) (by omega)
    have hcount : ∀ M, sum1ToInt (fun n => if d * d ∣ n then mobius d else 0) M =
        mobius d * ((M / (d * d) : Nat) : Int) := by
      intro M
      induction M with
      | zero => simp [sum1ToInt, sumRangeInt]
      | succ M ihM =>
        unfold sum1ToInt at ihM ⊢
        simp only [sumRangeInt, ihM]
        rw [nat_succ_div M (d * d) hdd_pos]
        split
        · simp only [Int.natCast_add, Int.natCast_one, Int.mul_add, Int.mul_one]
        · simp
    exact hcount N
  have hcongr : sum1ToInt (fun d => sum1ToInt (fun n => if d * d ∣ n then mobius d else 0) N) N =
      sum1ToInt (fun d => mobius d * ((N / (d * d) : Nat) : Int)) N := by
    apply sum1ToInt_congr
    intro d hd1 hdN
    exact hinner d hd1 hdN
  rw [hcongr]
  have hu_le : Nat.sqrt N ≤ N := by
    cases hu : Nat.sqrt N with
    | zero => exact Nat.zero_le N
    | succ u' =>
      have h1 : (u' + 1) * (u' + 1) ≤ N := hu ▸ Nat.sqrt_le N
      have h2 : u' + 1 ≤ (u' + 1) * (u' + 1) := Nat.le_mul_self (u' + 1)
      omega
  exact sum1ToInt_extend_zero hu_le (fun k hk _ => by
    have hlt : N < k * k := by
      have h1 : N < (Nat.sqrt N + 1) * (Nat.sqrt N + 1) := Nat.lt_succ_sqrt N
      have h2 : (Nat.sqrt N + 1) * (Nat.sqrt N + 1) ≤ k * k := Nat.mul_le_mul (by omega) (by omega)
      exact Nat.lt_of_lt_of_le h1 h2
    rw [Nat.div_eq_of_lt hlt]
    simp)

/-! ### Exact Gauss Circle Lattice Unit-Tile Enclosures (Squared Rational Form) -/

theorem cauchy_schwarz_2d (a b c d : Int) :
    (a * c + b * d) * (a * c + b * d) ≤ (a * a + b * b) * (c * c + d * d) := by
  have hsq : 0 ≤ (a * d - b * c) * (a * d - b * c) := int_sq_nonneg (a * d - b * c)
  have hid : (a * a + b * b) * (c * c + d * d) - (a * c + b * d) * (a * c + b * d) =
      (a * d - b * c) * (a * d - b * c) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have e1 : a * a * (c * c) = a * c * (a * c) := by ac_rfl
    have e2 : b * b * (d * d) = b * d * (b * d) := by ac_rfl
    have e3 : a * a * (d * d) = a * d * (a * d) := by ac_rfl
    have e4 : b * b * (c * c) = b * c * (b * c) := by ac_rfl
    have e5 : a * c * (b * d) = a * d * (b * c) := by ac_rfl
    have e6 : b * d * (a * c) = a * d * (b * c) := by ac_rfl
    have e7 : b * c * (a * d) = a * d * (b * c) := by ac_rfl
    rw [e1, e2, e3, e4, e5, e6, e7]
    omega
  omega

/-- Theorem D8 (Gauss Circle Outer Unit-Tile Enclosure, Exact Scaled-Integer Form):
    If lattice center `(a, b) ∈ Z^2` satisfies `a^2 + b^2 ≤ R2` and `(x/q, y/q)` lies in
    the unit square `[a - 1/2, a + 1/2] × [b - 1/2, b + 1/2]` (`|2x - 2aq| ≤ q`, `|2y - 2bq| ≤ q`,
    `q > 0`), then writing `D := 2(x^2 + y^2) - (2 R2 + 1) q^2`, either `D ≤ 0` or
    `D^2 ≤ 8 R2 q^4` — the exact square-free algebraic equivalent of `‖(x/q, y/q)‖_2 ≤ √R2 + 1/√2`. -/
theorem lattice_tile_outer_sq (a b x y q R2 : Int) (hq : 0 < q) (hR : 0 ≤ R2)
    (hin : a * a + b * b ≤ R2)
    (hx : -(q) ≤ 2 * x - 2 * a * q ∧ 2 * x - 2 * a * q ≤ q)
    (hy : -(q) ≤ 2 * y - 2 * b * q ∧ 2 * y - 2 * b * q ≤ q) :
    let D := 2 * (x * x + y * y) - (2 * R2 + 1) * (q * q)
    D ≤ 0 ∨ D * D ≤ 8 * R2 * (q * q) * (q * q) := by
  let dx := 2 * x - 2 * a * q
  let dy := 2 * y - 2 * b * q
  have hdx2 : dx * dx ≤ q * q := by
    have h1 : 0 ≤ (q - dx) * (q + dx) := Int.mul_nonneg (by omega) (by omega)
    have hid : (q - dx) * (q + dx) = q * q - dx * dx := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm q dx]; omega
    omega
  have hdy2 : dy * dy ≤ q * q := by
    have h1 : 0 ≤ (q - dy) * (q + dy) := Int.mul_nonneg (by omega) (by omega)
    have hid : (q - dy) * (q + dy) = q * q - dy * dy := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm q dy]; omega
    omega
  have hexp : 4 * (x * x + y * y) =
      4 * (a * a + b * b) * (q * q) + 4 * q * (a * dx + b * dy) + (dx * dx + dy * dy) := by
    have hx' : 2 * x = 2 * a * q + dx := by omega
    have hy' : 2 * y = 2 * b * q + dy := by omega
    have h1 : (2 * x) * (2 * x) = 4 * (x * x) := by
      calc (2 * x) * (2 * x) = (2 * 2) * (x * x) := by ac_rfl
        _ = 4 * (x * x) := rfl
    have h2 : (2 * y) * (2 * y) = 4 * (y * y) := by
      calc (2 * y) * (2 * y) = (2 * 2) * (y * y) := by ac_rfl
        _ = 4 * (y * y) := rfl
    have h3 : (2 * a * q + dx) * (2 * a * q + dx) =
        4 * (a * a) * (q * q) + 4 * q * (a * dx) + dx * dx := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have p1 : 2 * a * q * (2 * a * q) = 4 * (a * a) * (q * q) := by
        calc 2 * a * q * (2 * a * q) = (2 * 2) * (a * a) * (q * q) := by ac_rfl
          _ = 4 * (a * a) * (q * q) := rfl
      have p2 : 2 * a * q * dx = 2 * (q * (a * dx)) := by ac_rfl
      have p3 : dx * (2 * a * q) = 2 * (q * (a * dx)) := by ac_rfl
      have p4 : 4 * q * (a * dx) = 4 * (q * (a * dx)) := by ac_rfl
      rw [p1, p2, p3, p4]; omega
    have h4 : (2 * b * q + dy) * (2 * b * q + dy) =
        4 * (b * b) * (q * q) + 4 * q * (b * dy) + dy * dy := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have p1 : 2 * b * q * (2 * b * q) = 4 * (b * b) * (q * q) := by
        calc 2 * b * q * (2 * b * q) = (2 * 2) * (b * b) * (q * q) := by ac_rfl
          _ = 4 * (b * b) * (q * q) := rfl
      have p2 : 2 * b * q * dy = 2 * (q * (b * dy)) := by ac_rfl
      have p3 : dy * (2 * b * q) = 2 * (q * (b * dy)) := by ac_rfl
      have p4 : 4 * q * (b * dy) = 4 * (q * (b * dy)) := by ac_rfl
      rw [p1, p2, p3, p4]; omega
    rw [Int.mul_add, ← h1, ← h2, hx', hy', h3, h4]
    rw [Int.mul_add, Int.add_mul, Int.mul_add (4 * q)]
    omega
  dsimp only
  let D := 2 * (x * x + y * y) - (2 * R2 + 1) * (q * q)
  by_cases hD : D ≤ 0
  · exact Or.inl hD
  · right
    have hD_pos : 0 < D := by omega
    have hq2 : 0 ≤ q * q := Int.mul_nonneg (Int.le_of_lt hq) (Int.le_of_lt hq)
    have hle_ab : 4 * (a * a + b * b) * (q * q) ≤ 4 * R2 * (q * q) := by
      have := Int.mul_le_mul_of_nonneg_left hin (show (0 : Int) ≤ 4 by omega)
      exact Int.mul_le_mul_of_nonneg_right this hq2
    have h2D : 2 * D ≤ 4 * q * (a * dx + b * dy) := by
      have h1 : 2 * D = 4 * (x * x + y * y) - 4 * R2 * (q * q) - 2 * (q * q) := by
        change 2 * (2 * (x * x + y * y) - (2 * R2 + 1) * (q * q)) = _
        have p1 : 2 * (2 * (x * x + y * y)) = 4 * (x * x + y * y) := by
          calc 2 * (2 * (x * x + y * y)) = (2 * 2) * (x * x + y * y) := by ac_rfl
            _ = 4 * (x * x + y * y) := rfl
        have p2 : 2 * ((2 * R2 + 1) * (q * q)) = 4 * R2 * (q * q) + 2 * (q * q) := by
          rw [Int.add_mul, Int.one_mul, Int.mul_add]
          have : 2 * (2 * R2 * (q * q)) = 4 * R2 * (q * q) := by
            calc 2 * (2 * R2 * (q * q)) = (2 * 2) * R2 * (q * q) := by ac_rfl
              _ = 4 * R2 * (q * q) := rfl
          rw [this]
        rw [Int.mul_sub, p1, p2]
        omega
      omega
    have hD_le : D ≤ 2 * q * (a * dx + b * dy) := by
      have h42 : 4 * q * (a * dx + b * dy) = 2 * (2 * q * (a * dx + b * dy)) := by
        calc 4 * q * (a * dx + b * dy) = (2 * 2) * q * (a * dx + b * dy) := rfl
          _ = 2 * (2 * q * (a * dx + b * dy)) := by ac_rfl
      omega
    have hD2 : D * D ≤ (2 * q * (a * dx + b * dy)) * (2 * q * (a * dx + b * dy)) :=
      Int.mul_le_mul hD_le hD_le (Int.le_of_lt hD_pos) (Int.le_trans (Int.le_of_lt hD_pos) hD_le)
    have hcs := cauchy_schwarz_2d a b dx dy
    have hcs2 : (a * dx + b * dy) * (a * dx + b * dy) ≤ R2 * (2 * (q * q)) := by
      have h1 : (a * a + b * b) * (dx * dx + dy * dy) ≤ R2 * (2 * (q * q)) :=
        Int.mul_le_mul hin (by omega) (Int.add_nonneg (int_sq_nonneg dx) (int_sq_nonneg dy)) hR
      exact Int.le_trans hcs h1
    have hrhs : (2 * q * (a * dx + b * dy)) * (2 * q * (a * dx + b * dy)) =
        4 * (q * q) * ((a * dx + b * dy) * (a * dx + b * dy)) := by
      calc (2 * q * (a * dx + b * dy)) * (2 * q * (a * dx + b * dy))
          = (2 * 2) * (q * q) * ((a * dx + b * dy) * (a * dx + b * dy)) := by ac_rfl
        _ = 4 * (q * q) * ((a * dx + b * dy) * (a * dx + b * dy)) := rfl
    have hfinal : 4 * (q * q) * ((a * dx + b * dy) * (a * dx + b * dy)) ≤
        8 * R2 * (q * q) * (q * q) := by
      have h4q : 0 ≤ 4 * (q * q) := Int.mul_nonneg (by omega) hq2
      have hmul := Int.mul_le_mul_of_nonneg_left hcs2 h4q
      have heq : 4 * (q * q) * (R2 * (2 * (q * q))) = 8 * R2 * (q * q) * (q * q) := by
        calc 4 * (q * q) * (R2 * (2 * (q * q))) = (4 * 2) * R2 * (q * q) * (q * q) := by ac_rfl
          _ = 8 * R2 * (q * q) * (q * q) := rfl
      rw [heq] at hmul
      exact hmul
    rw [hrhs] at hD2
    exact Int.le_trans hD2 hfinal

/-- Theorem D9 (Gauss Circle Inner Unit-Tile Enclosure, Exact Scaled-Integer Form):
    If `(x/q, y/q)` lies inside the inner disk `x^2 + y^2 ≤ R2_in * q^2` where
    `0 ≤ 2 R2 - 2 R2_in - 1` and `8 R2_in ≤ (2 R2 - 2 R2_in - 1)^2`
    (equivalently `√R2_in ≤ √R2 - 1/√2`), and `(a, b) ∈ Z^2` is its nearest lattice center
    (`|2aq - 2x| ≤ q`, `|2bq - 2y| ≤ q`), then `a^2 + b^2 ≤ R2`. -/
theorem lattice_tile_inner_sq (a b x y q R2 R2_in : Int) (hq : 0 < q) (hR_in : 0 ≤ R2_in)
    (hin : x * x + y * y ≤ R2_in * (q * q))
    (hgap : 0 ≤ 2 * R2 - 2 * R2_in - 1)
    (hsq : 8 * R2_in ≤ (2 * R2 - 2 * R2_in - 1) * (2 * R2 - 2 * R2_in - 1))
    (hx : -(q) ≤ 2 * a * q - 2 * x ∧ 2 * a * q - 2 * x ≤ q)
    (hy : -(q) ≤ 2 * b * q - 2 * y ∧ 2 * b * q - 2 * y ≤ q) :
    a * a + b * b ≤ R2 := by
  let dx := 2 * a * q - 2 * x
  let dy := 2 * b * q - 2 * y
  have hdx2 : dx * dx ≤ q * q := by
    have h1 : 0 ≤ (q - dx) * (q + dx) := Int.mul_nonneg (by omega) (by omega)
    have hid : (q - dx) * (q + dx) = q * q - dx * dx := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm q dx]; omega
    omega
  have hdy2 : dy * dy ≤ q * q := by
    have h1 : 0 ≤ (q - dy) * (q + dy) := Int.mul_nonneg (by omega) (by omega)
    have hid : (q - dy) * (q + dy) = q * q - dy * dy := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm q dy]; omega
    omega
  have hexp : 4 * (a * a + b * b) * (q * q) =
      4 * (x * x + y * y) + 4 * (x * dx + y * dy) + (dx * dx + dy * dy) := by
    have ha' : 2 * a * q = 2 * x + dx := by omega
    have hb' : 2 * b * q = 2 * y + dy := by omega
    have h1 : (2 * a * q) * (2 * a * q) = 4 * (a * a) * (q * q) := by
      calc (2 * a * q) * (2 * a * q) = (2 * 2) * (a * a) * (q * q) := by ac_rfl
        _ = 4 * (a * a) * (q * q) := rfl
    have h2 : (2 * b * q) * (2 * b * q) = 4 * (b * b) * (q * q) := by
      calc (2 * b * q) * (2 * b * q) = (2 * 2) * (b * b) * (q * q) := by ac_rfl
        _ = 4 * (b * b) * (q * q) := rfl
    have h3 : (2 * x + dx) * (2 * x + dx) = 4 * (x * x) + 4 * (x * dx) + dx * dx := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have p1 : 2 * x * (2 * x) = 4 * (x * x) := by
        calc 2 * x * (2 * x) = (2 * 2) * (x * x) := by ac_rfl
          _ = 4 * (x * x) := rfl
      have p2 : 2 * x * dx = 2 * (x * dx) := by ac_rfl
      have p3 : dx * (2 * x) = 2 * (x * dx) := by ac_rfl
      rw [p1, p2, p3]; omega
    have h4 : (2 * y + dy) * (2 * y + dy) = 4 * (y * y) + 4 * (y * dy) + dy * dy := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have p1 : 2 * y * (2 * y) = 4 * (y * y) := by
        calc 2 * y * (2 * y) = (2 * 2) * (y * y) := by ac_rfl
          _ = 4 * (y * y) := rfl
      have p2 : 2 * y * dy = 2 * (y * dy) := by ac_rfl
      have p3 : dy * (2 * y) = 2 * (y * dy) := by ac_rfl
      rw [p1, p2, p3]; omega
    rw [Int.mul_add, Int.add_mul, ← h1, ← h2, ha', hb', h3, h4, Int.mul_add 4 (x * x), Int.mul_add 4 (x * dx)]
    omega
  have hq2_pos : 0 < q * q := Int.mul_pos hq hq
  have hcs := cauchy_schwarz_2d x y dx dy
  have hcs2 : (x * dx + y * dy) * (x * dx + y * dy) ≤ (R2_in * (q * q)) * (2 * (q * q)) := by
    have h1 : (x * x + y * y) * (dx * dx + dy * dy) ≤ (R2_in * (q * q)) * (2 * (q * q)) :=
      Int.mul_le_mul hin (by omega) (Int.add_nonneg (int_sq_nonneg dx) (int_sq_nonneg dy))
        (Int.mul_nonneg hR_in (Int.le_of_lt hq2_pos))
    exact Int.le_trans hcs h1
  let G := (2 * R2 - 2 * R2_in - 1) * (q * q)
  have hG_nonneg : 0 ≤ G := Int.mul_nonneg hgap (Int.le_of_lt hq2_pos)
  have h4xy_le : 2 * (x * dx + y * dy) ≤ G := by
    by_cases hle : 2 * (x * dx + y * dy) ≤ G
    · exact hle
    · exfalso
      have hlt : G < 2 * (x * dx + y * dy) := by omega
      have hpos : 0 < 2 * (x * dx + y * dy) := by omega
      have hsq_le : (2 * (x * dx + y * dy)) * (2 * (x * dx + y * dy)) ≤ G * G := by
        have h1 : (2 * (x * dx + y * dy)) * (2 * (x * dx + y * dy)) =
            4 * ((x * dx + y * dy) * (x * dx + y * dy)) := by
          calc (2 * (x * dx + y * dy)) * (2 * (x * dx + y * dy))
              = (2 * 2) * ((x * dx + y * dy) * (x * dx + y * dy)) := by ac_rfl
            _ = 4 * ((x * dx + y * dy) * (x * dx + y * dy)) := rfl
        have h2 : 4 * ((R2_in * (q * q)) * (2 * (q * q))) =
            (8 * R2_in) * ((q * q) * (q * q)) := by
          calc 4 * ((R2_in * (q * q)) * (2 * (q * q)))
              = (4 * 2 * R2_in) * ((q * q) * (q * q)) := by ac_rfl
            _ = (8 * R2_in) * ((q * q) * (q * q)) := rfl
        have h3 : G * G =
            ((2 * R2 - 2 * R2_in - 1) * (2 * R2 - 2 * R2_in - 1)) * ((q * q) * (q * q)) := by
          change ((2 * R2 - 2 * R2_in - 1) * (q * q)) * ((2 * R2 - 2 * R2_in - 1) * (q * q)) = _
          ac_rfl
        have hstepA : 4 * ((x * dx + y * dy) * (x * dx + y * dy)) ≤
            (8 * R2_in) * ((q * q) * (q * q)) := by
          rw [← h2]
          exact Int.mul_le_mul_of_nonneg_left hcs2 (by omega)
        have hstepB : (8 * R2_in) * ((q * q) * (q * q)) ≤
            ((2 * R2 - 2 * R2_in - 1) * (2 * R2 - 2 * R2_in - 1)) * ((q * q) * (q * q)) :=
          Int.mul_le_mul_of_nonneg_right hsq
            (Int.mul_nonneg (Int.le_of_lt hq2_pos) (Int.le_of_lt hq2_pos))
        rw [h1, h3]
        exact Int.le_trans hstepA hstepB
      have hsq_gt : G * G < (2 * (x * dx + y * dy)) * (2 * (x * dx + y * dy)) := by
        have h1 := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hlt) hG_nonneg
        have h2 := Int.mul_lt_mul_of_pos_right hlt hpos
        exact Int.lt_of_le_of_lt h1 h2
      omega
  have hbound : 4 * (a * a + b * b) * (q * q) ≤ 4 * R2 * (q * q) := by
    have h4in : 4 * (x * x + y * y) ≤ 4 * R2_in * (q * q) := by
      have := Int.mul_le_mul_of_nonneg_left hin (show (0 : Int) ≤ 4 by omega)
      have heq : 4 * (R2_in * (q * q)) = 4 * R2_in * (q * q) := by ac_rfl
      rw [heq] at this; exact this
    have h2G : 2 * G = 4 * R2 * (q * q) - 4 * R2_in * (q * q) - 2 * (q * q) := by
      change 2 * ((2 * R2 - 2 * R2_in - 1) * (q * q)) = _
      rw [Int.sub_mul, Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_sub]
      have p1 : 2 * (2 * R2 * (q * q)) = 4 * R2 * (q * q) := by ac_rfl
      have p2 : 2 * (2 * R2_in * (q * q)) = 4 * R2_in * (q * q) := by ac_rfl
      rw [p1, p2]
    omega
  have h4q_pos : 0 < 4 * (q * q) := Int.mul_pos (by omega) hq2_pos
  have h1 : (a * a + b * b) * (4 * (q * q)) ≤ R2 * (4 * (q * q)) := by
    have hl : (a * a + b * b) * (4 * (q * q)) = 4 * (a * a + b * b) * (q * q) := by ac_rfl
    have hr : R2 * (4 * (q * q)) = 4 * R2 * (q * q) := by ac_rfl
    rw [hl, hr]; exact hbound
  exact Int.le_of_mul_le_mul_right h1 h4q_pos

end ElementaryNumberTheoryCore
