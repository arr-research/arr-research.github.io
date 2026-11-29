/-
  MatroidHStarCore.lean
  Standalone Mathlib-free Lean 4.36.0 formalization of the algebraic,
  combinatorial, Bernstein-positivity, affine sign-preservation, and
  ultra-log-concavity transfer cores for Frontier F16:

    "Unconditional Real-Rootedness of Ehrhart h*-Polynomials for Higher
     Hypersimplices Delta_{3,n}, Delta_{4,n}, Delta_{5,n} and Sparse Paving Matroids"

  Zero sorry, zero grind, zero custom axioms; compiles cleanly under
  `lake build` with `-DwarningAsError=true`.
-/

namespace MatroidHStarCore

/-! ## Helper Lemmas over `Int` -/

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have hneg : 0 ≤ -x := by omega
    have heq : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← heq]
    exact Int.mul_nonneg hneg hneg

theorem int_pow_nonneg (x : Int) (hx : 0 ≤ x) (n : Nat) : 0 ≤ x ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Int.pow_succ]
    exact Int.mul_nonneg ih hx

/-! ## Section 1. Exact Degree, Interior-Point Feasibility, and Johnson Bound -/

/-- Ceiling division `ceil(n / k)` for natural numbers. -/
def ceilDiv (n k : Nat) : Nat := (n + k - 1) / k

/-- Exact degree `d(k, n) = n - ceil(n / k)` of `h*(Delta_{k,n}; z)` for `2 <= k <= n/2`. -/
def hstarDeg (k n : Nat) : Nat := n - ceilDiv n k

/-- Exact binomial coefficient `C(n, k)` via Pascal's recurrence. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem binom_eq_zero_of_lt : ∀ (m j : Nat), m < j → binom m j = 0
  | 0, 0, h => by omega
  | 0, _ + 1, _ => rfl
  | m + 1, 0, h => by omega
  | m + 1, j + 1, h => by
    simp [binom, binom_eq_zero_of_lt m j (by omega), binom_eq_zero_of_lt m (j + 1) (by omega)]

theorem binom_self : ∀ (m : Nat), binom m m = 1
  | 0 => rfl
  | m + 1 => by simp [binom, binom_self m, binom_eq_zero_of_lt m (m + 1) (by omega)]

theorem binom_one : ∀ (m : Nat), binom m 1 = m
  | 0 => rfl
  | m + 1 => by simp [binom, binom_one m]; omega

/-- Elementary upper bound `ceilDiv n k * k < n + k` for `k >= 1`. -/
theorem ceilDiv_mul_lt (n k : Nat) (hk : 1 ≤ k) : ceilDiv n k * k < n + k := by
  unfold ceilDiv
  have h1 : (n + k - 1) / k * k ≤ n + k - 1 := Nat.div_mul_le_self (n + k - 1) k
  omega

/-- Elementary lower bound `n <= ceilDiv n k * k` for `k >= 1`. -/
theorem le_ceilDiv_mul (n k : Nat) (hk : 1 ≤ k) : n ≤ ceilDiv n k * k := by
  unfold ceilDiv
  have hmod : (n + k - 1) % k < k := Nat.mod_lt (n + k - 1) (by omega)
  have hdiv : k * ((n + k - 1) / k) + (n + k - 1) % k = n + k - 1 := Nat.div_add_mod (n + k - 1) k
  rw [Nat.mul_comm] at hdiv
  omega

/-- For `k >= 2` and `n >= 2*k`, `ceilDiv n k >= 2`. -/
theorem ceilDiv_ge_two (k n : Nat) (hk : 2 ≤ k) (hn : 2 * k ≤ n) : 2 ≤ ceilDiv n k := by
  have h := le_ceilDiv_mul n k (by omega)
  by_cases hc : ceilDiv n k ≤ 1
  · have : ceilDiv n k * k ≤ 1 * k := Nat.mul_le_mul_right k hc
    omega
  · omega

/-- Upper bound `ceilDiv n k <= n - (2*k - 2)` for `k >= 2` and `n >= 2*k`. -/
theorem ceilDiv_le_sub (k n : Nat) (hk : 2 ≤ k) (hn : 2 * k ≤ n) :
    ceilDiv n k ≤ n - (2 * k - 2) := by
  have hlt := ceilDiv_mul_lt n k (by omega)
  by_cases h : ceilDiv n k ≤ n - (2 * k - 2)
  · exact h
  · exfalso
    have hge : n - (2 * k - 2) + 1 ≤ ceilDiv n k := by omega
    have hmul : (n - (2 * k - 2) + 1) * k ≤ ceilDiv n k * k := Nat.mul_le_mul_right k hge
    have hge2 : n + k ≤ (n - (2 * k - 2) + 1) * k := by
      have hsub : n - (2 * k - 2) + 1 = (n - 2 * k) + 3 := by omega
      rw [hsub, Nat.add_mul]
      have h1 : (n - 2 * k) * 2 ≤ (n - 2 * k) * k := Nat.mul_le_mul_left (n - 2 * k) hk
      omega
    omega

/-- Exact degree lower bound `hstarDeg k n >= 2*k - 2` for all `k >= 2, n >= 2*k`. -/
theorem hstarDeg_ge_two_k_sub_two (k n : Nat) (hk : 2 ≤ k) (hn : 2 * k ≤ n) :
    2 * k - 2 ≤ hstarDeg k n := by
  unfold hstarDeg
  have hc := ceilDiv_le_sub k n hk hn
  omega

/-- Non-interference theorem: for all `k >= 3` and `n >= 2*k`,
    `deg(Delta h*_{k,n}) = k < hstarDeg k n = deg(h*(Delta_{k,n}))`,
    so circuit-hyperplane subtraction NEVER alters the leading coefficient of `h*(Delta_{k,n})`. -/
theorem hstarDeg_gt_k (k n : Nat) (hk : 3 ≤ k) (hn : 2 * k ≤ n) :
    k < hstarDeg k n := by
  have h := hstarDeg_ge_two_k_sub_two k n (by omega) hn
  omega

/-- Interior-point feasibility for `t = ceil(n / k)` when `2 <= k` and `2*k < n`:
    both `n <= t * k` and `t * k <= (t - 1) * n`, guaranteeing
    `|(t * Delta_{k,n})^\circ \cap Z^n| >= 1`, hence positive leading `h*`-coefficient. -/
theorem interior_point_feasibility_gt (k n : Nat) (hk : 2 ≤ k) (hn : 2 * k < n) :
    n ≤ ceilDiv n k * k ∧ ceilDiv n k * k ≤ (ceilDiv n k - 1) * n := by
  constructor
  · exact le_ceilDiv_mul n k (by omega)
  · have hlt := ceilDiv_mul_lt n k (by omega)
    have ht : 3 ≤ ceilDiv n k := by
      have hlo := le_ceilDiv_mul n k (by omega)
      by_cases hc : ceilDiv n k ≤ 2
      · have : ceilDiv n k * k ≤ 2 * k := Nat.mul_le_mul_right k hc
        omega
      · omega
    have h2n : 2 * n ≤ (ceilDiv n k - 1) * n := Nat.mul_le_mul_right n (by omega)
    omega

/-- At the exact boundary `n = 2*k`, `ceilDiv (2*k) k = 2` and `t*k = n`
    (unique interior point `(1, 1, ..., 1)` in `2 * Delta_{k, 2k}`). -/
theorem interior_point_feasibility_eq (k : Nat) (hk : 2 ≤ k) :
    ceilDiv (2 * k) k = 2 ∧ ceilDiv (2 * k) k * k = 2 * k := by
  have hc : ceilDiv (2 * k) k = 2 := by
    have hlo := le_ceilDiv_mul (2 * k) k (by omega)
    have hhi := ceilDiv_mul_lt (2 * k) k (by omega)
    by_cases h1 : ceilDiv (2 * k) k < 2
    · have : ceilDiv (2 * k) k * k ≤ 1 * k := Nat.mul_le_mul_right k (by omega)
      omega
    · by_cases h2 : ceilDiv (2 * k) k > 2
      · have : 3 * k ≤ ceilDiv (2 * k) k * k := Nat.mul_le_mul_right k (by omega)
        omega
      · omega
  exact ⟨hc, by rw [hc]⟩

/-- Absorption identity `(k + 1) * binom n (k + 1) = (n - k) * binom n k` for `k <= n`. -/
theorem mul_binom_succ (n k : Nat) (hk : k ≤ n) :
    (k + 1) * binom n (k + 1) = (n - k) * binom n k := by
  induction n generalizing k with
  | zero =>
    have : k = 0 := by omega
    subst this
    simp [binom]
  | succ n ih =>
    cases k with
    | zero =>
      simp [binom, binom_one]
      omega
    | succ k =>
      simp only [binom]
      by_cases hkn : k + 1 ≤ n
      · have ih1 := ih k (by omega)
        have ih2 := ih (k + 1) hkn
        have hsub1 : n + 1 - (k + 1) = n - k := by omega
        have hsub2 : n - k = (n - (k + 1)) + 1 := by omega
        rw [hsub1, Nat.mul_add, Nat.mul_add]
        have hstep1 : (k + 1 + 1) * binom n (k + 1) =
            (k + 1) * binom n (k + 1) + binom n (k + 1) := by
          rw [Nat.add_mul, Nat.one_mul]
        have hstep3 : (n - k) * binom n (k + 1) =
            (n - (k + 1)) * binom n (k + 1) + binom n (k + 1) := by
          rw [hsub2, Nat.add_mul, Nat.one_mul]
        rw [hstep1, ih1, ih2, hstep3]
        omega
      · have heq : k = n := by omega
        subst heq
        rw [binom_eq_zero_of_lt k (k + 1) (by omega),
            binom_eq_zero_of_lt k (k + 2) (by omega),
            binom_self k]
        simp

/-- Johnson bound equivalence: if `lam * k <= binom n (k - 1)`, then
    `lam * (n - k + 1) <= binom n k` for `1 <= k <= n`. -/
theorem johnson_bound_equiv (n k lam : Nat) (hk1 : 1 ≤ k) (hkn : k ≤ n)
    (hlam : lam * k ≤ binom n (k - 1)) :
    lam * (n - k + 1) ≤ binom n k := by
  cases k with
  | zero => omega
  | succ k' =>
    have habs := mul_binom_succ n k' (by omega)
    have hsub : n - (k' + 1) + 1 = n - k' := by omega
    rw [hsub]
    have hmul : lam * (k' + 1) * (n - k') ≤ binom n k' * (n - k') :=
      Nat.mul_le_mul_right (n - k') hlam
    have h1 : lam * (n - k') * (k' + 1) ≤ binom n (k' + 1) * (k' + 1) := by
      have hl : lam * (n - k') * (k' + 1) = lam * (k' + 1) * (n - k') :=
        Nat.mul_right_comm lam (n - k') (k' + 1)
      have hr : binom n (k' + 1) * (k' + 1) = binom n k' * (n - k') := by
        rw [Nat.mul_comm, habs, Nat.mul_comm]
      omega
    exact Nat.le_of_mul_le_mul_right h1 (by omega)

/-! ## Section 2. Exact Cyclotomic Factorizations (k = 3, 4, 5) & Constant Enclosures -/

/-- Exact cyclotomic factorization for `k = 3`: `(1 + u)(1 - u + u^2) = 1 + u^3`. -/
theorem cyclotomic_k3 (u : Int) :
    (1 + u) * (1 - u + u ^ 2) = 1 + u ^ 3 := by
  have h2 : u ^ 2 = u * u := by simp [Int.pow_succ]
  have h3 : u ^ 3 = u * u * u := by simp [Int.pow_succ]
  rw [h2, h3, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_sub, Int.mul_one]
  have ha : u * (u * u) = u * u * u := (Int.mul_assoc u u u).symm
  rw [ha]
  omega

/-- Exact modulus gap identity for `k = 3`:
    `(1 + u)(1 + u^3) - (1 - u + u^2)^2 = 3 * u * (1 - u + u^2)`. -/
theorem k3_modulus_gap (u : Int) :
    (1 + u) * (1 + u ^ 3) - (1 - u + u ^ 2) ^ 2 = 3 * u * (1 - u + u ^ 2) := by
  have hfac := cyclotomic_k3 u
  have hsq : (1 - u + u ^ 2) ^ 2 = (1 - u + u ^ 2) * (1 - u + u ^ 2) := by simp [Int.pow_succ]
  rw [← hfac, hsq]
  have h1 : (1 + u) * ((1 + u) * (1 - u + u ^ 2)) - (1 - u + u ^ 2) * (1 - u + u ^ 2) =
      ((1 + u) * (1 + u) - (1 - u + u ^ 2)) * (1 - u + u ^ 2) := by
    rw [Int.sub_mul, Int.mul_assoc]
  rw [h1]
  have h2 : (1 + u) * (1 + u) - (1 - u + u ^ 2) = 3 * u := by
    have hp : u ^ 2 = u * u := by simp [Int.pow_succ]
    rw [hp]
    have hexp : (1 + u) * (1 + u) = 1 + 2 * u + u * u := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one]
      omega
    omega
  rw [h2]

/-- Strict positivity of `1 - u + u^2` over integers: `4*(1 - u + u^2) = (2u - 1)^2 + 3 >= 3`. -/
theorem k3_quad_pos (u : Int) : 3 ≤ 4 * (1 - u + u ^ 2) := by
  have hp : u ^ 2 = u * u := by simp [Int.pow_succ]
  rw [hp]
  have hsq : 0 ≤ (2 * u - 1) * (2 * u - 1) := int_sq_nonneg (2 * u - 1)
  have hid : (2 * u - 1) * (2 * u - 1) + 3 = 4 * (1 - u + u * u) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]
    have h22 : (2 * u) * (2 * u) = 4 * (u * u) := by
      calc (2 * u) * (2 * u) = 2 * (u * (2 * u)) := Int.mul_assoc 2 u (2 * u)
      _ = 2 * ((2 * u) * u) := by rw [Int.mul_comm u (2 * u)]
      _ = 2 * (2 * (u * u)) := by rw [Int.mul_assoc 2 u u]
      _ = (2 * 2) * (u * u) := (Int.mul_assoc 2 2 (u * u)).symm
      _ = 4 * (u * u) := rfl
    omega
  omega

/-- Unconditional exact polynomial ring identity for `k = 4` over all `s u : Int`:
    `(1 - s*u + u^2)*(1 + s*u + u^2) = 1 + (2 - s^2)*u^2 + u^4`.
    Specializes to `1 + u^4` in `Z[sqrt(2)]` upon setting `s^2 = 2`. -/
theorem cyclotomic_k4_ring (s u : Int) :
    (1 - s * u + u ^ 2) * (1 + s * u + u ^ 2) = 1 + (2 - s * s) * u ^ 2 + u ^ 4 := by
  have h2 : u ^ 2 = u * u := by simp [Int.pow_succ]
  have h4 : u ^ 4 = (u * u) * (u * u) := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    rw [Int.mul_assoc]
  rw [h2, h4]
  have hdiff : (1 - s * u + u * u) * (1 + s * u + u * u) =
      (1 + u * u) * (1 + u * u) - (s * u) * (s * u) := by
    have hgen : ∀ (A B : Int), (A - B) * (A + B) = A * A - B * B := by
      intro A B
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm B A]
      omega
    have ha : 1 - s * u + u * u = (1 + u * u) - s * u := by omega
    have hb : 1 + s * u + u * u = (1 + u * u) + s * u := by omega
    rw [ha, hb]
    exact hgen (1 + u * u) (s * u)
  rw [hdiff]
  have hsu : (s * u) * (s * u) = (s * s) * (u * u) := by ac_rfl
  have hsq : (1 + u * u) * (1 + u * u) = 1 + 2 * (u * u) + (u * u) * (u * u) := by
    rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one]
    omega
  rw [hsu, hsq, Int.sub_mul]
  omega

/-- Unconditional exact polynomial ring identity for `k = 5` over all `p q u : Int`:
    `(1 + u)*(1 - p*u + u^2)*(1 + q*u + u^2) = 1 + u^5 + (1 - (p - q))*(u + u^2 + u^3 + u^4) + (1 - p*q)*(u^2 + u^3)`.
    Specializes to `1 + u^5` in `Z[phi]` upon setting `p = phi`, `q = phi^{-1}` (`p - q = 1, p*q = 1`). -/
theorem cyclotomic_k5_ring (p q u : Int) :
    (1 + u) * ((1 - p * u + u ^ 2) * (1 + q * u + u ^ 2)) =
    1 + u ^ 5 + (1 - (p - q)) * (u + u ^ 2 + u ^ 3 + u ^ 4) + (1 - p * q) * (u ^ 2 + u ^ 3) := by
  have h2 : u ^ 2 = u * u := by simp [Int.pow_succ]
  have h3 : u ^ 3 = u * u * u := by simp [Int.pow_succ]
  have h4 : u ^ 4 = u * u * u * u := by simp [Int.pow_succ]
  have h5 : u ^ 5 = u * u * u * u * u := by simp [Int.pow_succ]
  rw [h2, h3, h4, h5]
  have hmid : (1 - p * u + u * u) * (1 + q * u + u * u) =
      1 + (q - p) * u + (2 - p * q) * (u * u) + (q - p) * (u * u * u) + u * u * u * u := by
    have hgen : ∀ (a b c d : Int), (a + b) * (c + d) = a * c + a * d + b * c + b * d := by
      intro a b c d; rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have h1 : 1 - p * u + u * u = (1 + u * u) + (-(p * u)) := by omega
    have h2' : 1 + q * u + u * u = (1 + u * u) + (q * u) := by omega
    rw [h1, h2', hgen]
    have tA : (1 + u * u) * (1 + u * u) = 1 + 2 * (u * u) + u * u * u * u := by
      rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one]
      have : (u * u) * (u * u) = u * u * u * u := by ac_rfl
      rw [this]; omega
    have tB : (1 + u * u) * (q * u) = q * u + q * (u * u * u) := by
      rw [Int.add_mul, Int.one_mul]
      have : u * u * (q * u) = q * (u * u * u) := by ac_rfl
      rw [this]
    have tC : (-(p * u)) * (1 + u * u) = -(p * u) - p * (u * u * u) := by
      rw [Int.neg_mul, Int.mul_add, Int.mul_one]
      have : p * u * (u * u) = p * (u * u * u) := by ac_rfl
      rw [this]; omega
    have tD : (-(p * u)) * (q * u) = -(p * q * (u * u)) := by
      rw [Int.neg_mul]
      have : p * u * (q * u) = p * q * (u * u) := by ac_rfl
      rw [this]
    rw [tA, tB, tC, tD, Int.sub_mul, Int.sub_mul, Int.sub_mul]
    omega
  rw [hmid]
  rw [Int.add_mul, Int.one_mul]
  rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_one]
  have m1 : u * ((q - p) * u) = (q - p) * (u * u) := by ac_rfl
  have m2 : u * ((2 - p * q) * (u * u)) = (2 - p * q) * (u * u * u) := by ac_rfl
  have m3 : u * ((q - p) * (u * u * u)) = (q - p) * (u * u * u * u) := by ac_rfl
  have m4 : u * (u * u * u * u) = u * u * u * u * u := by ac_rfl
  rw [m1, m2, m3, m4]
  rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
  have expand_sub : ∀ (a b c : Int), (1 - (a - b)) * c = c - a * c + b * c := by
    intro a b c; rw [Int.sub_mul, Int.sub_mul, Int.one_mul]; omega
  have expand_pq : ∀ (a b c : Int), (1 - a * b) * c = c - a * b * c := by
    intro a b c; rw [Int.sub_mul, Int.one_mul]
  rw [expand_sub p q u, expand_sub p q (u * u), expand_sub p q (u * u * u), expand_sub p q (u * u * u * u),
      expand_pq p q (u * u), expand_pq p q (u * u * u)]
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.sub_mul]
  omega

/-- Exact rational constant enclosures used throughout Theorem 3.1, Lemma 4.1, and Theorem 4.2. -/
theorem sqrt2_lo_cert : (707 : Nat) * 707 < 2 * 500 * 500 := by decide
theorem sqrt2_hi_cert : 2 * 200 * 200 < (283 : Nat) * 283 := by decide
theorem sqrt3_lo_cert : (1732 : Nat) * 1732 < 3 * 1000 * 1000 := by decide
theorem sqrt3_hi_cert : 3 * 1000 * 1000 < (1733 : Nat) * 1733 := by decide
theorem phi_lo_cert : (2 * (809 : Nat) - 500) ^ 2 < 5 * 500 * 500 := by decide
theorem phi_hi_cert : 5 * 1000 * 1000 < (2 * (1619 : Nat) - 1000) ^ 2 := by decide
theorem phi_inv_gt_three_fifths : 3 * 500 < 5 * ((809 : Nat) - 500) := by decide

/-! ## Section 3. Palindromic Quartic Base Case (k = 3, n = 6, lambda <= 4) -/

/-- Exact discriminant identity for the reduced quadratic of `h*(M(3, 6, lam); z)`:
    `(14 - lam)^2 - 4*(34 - 4*lam) = (lam - 6)^2 + 24 >= 24 > 0`. -/
theorem k3_n6_disc_identity (lam : Int) :
    (14 - lam) ^ 2 - 4 * (34 - 4 * lam) = (lam - 6) ^ 2 + 24 := by
  have h1 : (14 - lam) ^ 2 = (14 - lam) * (14 - lam) := by simp [Int.pow_succ]
  have h2 : (lam - 6) ^ 2 = (lam - 6) * (lam - 6) := by simp [Int.pow_succ]
  rw [h1, h2, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  omega

theorem k3_n6_disc_pos (lam : Int) : 24 ≤ (14 - lam) ^ 2 - 4 * (34 - 4 * lam) := by
  rw [k3_n6_disc_identity]
  have hsq : 0 ≤ (lam - 6) ^ 2 := by
    have : (lam - 6) ^ 2 = (lam - 6) * (lam - 6) := by simp [Int.pow_succ]
    rw [this]; exact int_sq_nonneg (lam - 6)
  omega

/-- Strict positivity of the reduced quadratic `t^2 + (14 - lam)t + (34 - 4*lam)` at `t = -2`
    for all realizable `lam <= 4 = A(6, 4, 3)`, ensuring both roots lie strictly in `(-inf, -2)`. -/
theorem k3_n6_eval_minus2_pos (lam : Int) (hlam : lam ≤ 4) :
    2 ≤ (-2 : Int) ^ 2 + (14 - lam) * (-2) + (34 - 4 * lam) := by
  omega

theorem k3_n6_midpoint_lt_minus2 (lam : Int) (hlam : lam ≤ 4) :
    -(14 - lam) < -4 := by
  omega

/-! ## Section 4. Affine Linearity Sign-Preservation Theorem -/

/-- Exact integer affine-linearity sign preservation: if `sgn * f(0) > 0` and
    `sgn * f(lamMax) > 0` for `f(lam) = a - lam * b`, then `sgn * f(lam) > 0`
    for every `0 <= lam <= lamMax`. -/
theorem affine_signed_preservation (sgn a b : Int) (lam lamMax : Nat)
    (hle : lam ≤ lamMax)
    (h0 : 0 < sgn * a)
    (hmax : 0 < sgn * (a - (lamMax : Int) * b)) :
    0 < sgn * (a - (lam : Int) * b) := by
  by_cases hlm0 : lamMax = 0
  · have hl0 : lam = 0 := by omega
    subst hl0
    simpa using h0
  · by_cases hl0 : lam = 0
    · subst hl0
      simpa using h0
    · have hdiff : sgn * (a - (lam : Int) * b) * (lamMax : Int) =
          ((lamMax : Int) - (lam : Int)) * (sgn * a) +
          (lam : Int) * (sgn * (a - (lamMax : Int) * b)) := by
        rw [Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.sub_mul, Int.mul_sub]
        have h1 : (lamMax : Int) * (sgn * a) = sgn * a * (lamMax : Int) := Int.mul_comm _ _
        have h3 : sgn * ((lam : Int) * b) * (lamMax : Int) =
            (lam : Int) * (sgn * ((lamMax : Int) * b)) := by ac_rfl
        rw [h1, h3]
        omega
      have hrem_nn : (0 : Int) ≤ (lamMax : Int) - (lam : Int) := by omega
      have hlam_pos : (0 : Int) < (lam : Int) := by omega
      have t1 : 0 ≤ ((lamMax : Int) - (lam : Int)) * (sgn * a) :=
        Int.mul_nonneg hrem_nn (by omega)
      have t2 : 0 < (lam : Int) * (sgn * (a - (lamMax : Int) * b)) :=
        Int.mul_pos hlam_pos hmax
      have hpos : 0 < sgn * (a - (lam : Int) * b) * (lamMax : Int) := by
        rw [hdiff]; omega
      by_cases hres : 0 < sgn * (a - (lam : Int) * b)
      · exact hres
      · exfalso
        have hle0 : sgn * (a - (lam : Int) * b) ≤ 0 := by omega
        have hmul_le0 : sgn * (a - (lam : Int) * b) * (lamMax : Int) ≤ 0 :=
          Int.mul_nonpos_of_nonpos_of_nonneg hle0 (by omega)
        omega

/-! ## Section 5. Universal Bernstein-Basis Nonnegativity & All 8 Certificates (k = 4, 5) -/

/-- Homogeneous polynomial evaluation `sum_{i=0}^{D} p[i] * x^i * s^{D - i}`. -/
def evalHomog (D : Nat) (p : List Int) (x s : Int) : Int :=
  (List.range (D + 1)).foldl
    (fun acc i => acc + p.getD i 0 * x ^ i * s ^ (D - i)) 0

/-- Bernstein-weighted homogeneous evaluation `sum_{j=0}^{D} B[j] * x^j * y^{D - j}`. -/
def evalBernstein (D : Nat) (B : List Int) (x y : Int) : Int :=
  (List.range (D + 1)).foldl
    (fun acc j => acc + B.getD j 0 * x ^ j * y ^ (D - j)) 0

/-- Exact integer Bernstein weights `B_j = sum_{i=0}^{j} p_i * binom(D - i, j - i)`. -/
def bernsteinWeights (D : Nat) (p : List Int) : List Int :=
  (List.range (D + 1)).map fun j =>
    (List.range (j + 1)).foldl
      (fun acc i => acc + p.getD i 0 * (binom (D - i) (j - i) : Int)) 0

/-- Recursive sum over `0 .. n-1` (helper for clean inductive proofs). -/
def sumRange : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumRange n f + f n

theorem foldl_range_eq_sumRange (n : Nat) (f : Nat → Int) :
    (List.range n).foldl (fun acc i => acc + f i) 0 = sumRange n f := by
  have hgen : ∀ (m : Nat) (init : Int),
      (List.range m).foldl (fun acc i => acc + f i) init = init + sumRange m f := by
    intro m
    induction m with
    | zero => intro init; simp [sumRange]
    | succ m ih =>
      intro init
      rw [List.range_succ, List.foldl_append, List.foldl_cons, List.foldl_nil, ih]
      simp [sumRange, Int.add_assoc]
  rw [hgen n 0, Int.zero_add]

theorem sumRange_nonneg (n : Nat) (f : Nat → Int) (hf : ∀ i < n, 0 ≤ f i) :
    0 ≤ sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih =>
    simp only [sumRange]
    have h1 := ih (fun i hi => hf i (by omega))
    have h2 := hf n (by omega)
    omega

theorem sumRange_add (n : Nat) (f g : Nat → Int) :
    sumRange n (fun i => f i + g i) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih => simp [sumRange, ih]; omega

theorem sumRange_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    sumRange n (fun i => c * f i) = c * sumRange n f := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih => simp [sumRange, ih, Int.mul_add]

theorem sumRange_mul_right (n : Nat) (c : Int) (f : Nat → Int) :
    sumRange n (fun i => f i * c) = sumRange n f * c := by
  induction n with
  | zero => simp [sumRange]
  | succ n ih => simp [sumRange, ih, Int.add_mul]

theorem sumRange_congr (n : Nat) (f g : Nat → Int) (h : ∀ i < n, f i = g i) :
    sumRange n f = sumRange n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumRange]
    rw [ih (fun i hi => h i (by omega)), h n (by omega)]

/-- Helper: `getD` at an in-bounds index equals `getElem`. -/
theorem list_getD_eq_getElem (l : List Int) (i : Nat) (hi : i < l.length) :
    l.getD i 0 = l[i] := by
  unfold List.getD
  rw [List.getElem?_eq_getElem hi]
  rfl

/-- Binomial theorem over `Int`: `(x + y)^m = sum_{r=0}^m binom(m, r) * x^r * y^(m - r)`. -/
theorem int_binomial_theorem (m : Nat) (x y : Int) :
    (x + y) ^ m = sumRange (m + 1) (fun r => (binom m r : Int) * x ^ r * y ^ (m - r)) := by
  induction m with
  | zero => simp [sumRange, binom]
  | succ m ih =>
    rw [Int.pow_succ, ih, Int.mul_add, ← sumRange_mul_right, ← sumRange_mul_right]
    have hsplit : ∀ k, k ≤ m + 1 →
        sumRange (k + 1) (fun r => (binom (m + 1) r : Int) * x ^ r * y ^ (m + 1 - r)) =
        sumRange k (fun r => (binom m r : Int) * x ^ r * y ^ (m - r) * x) +
        sumRange (k + 1) (fun r => if r ≤ m then (binom m r : Int) * x ^ r * y ^ (m - r) * y else 0) := by
      intro k hk
      induction k with
      | zero =>
        simp [sumRange, binom, Int.pow_succ]
      | succ k ihk =>
        have ihk' := ihk (by omega)
        -- Unfold ONLY the outermost sumRange step on both sides!
        change sumRange (k + 1) (fun r => (binom (m + 1) r : Int) * x ^ r * y ^ (m + 1 - r)) +
            (binom (m + 1) (k + 1) : Int) * x ^ (k + 1) * y ^ (m + 1 - (k + 1)) =
          (sumRange k (fun r => (binom m r : Int) * x ^ r * y ^ (m - r) * x) +
            (binom m k : Int) * x ^ k * y ^ (m - k) * x) +
          (sumRange (k + 1) (fun r => if r ≤ m then (binom m r : Int) * x ^ r * y ^ (m - r) * y else 0) +
            if k + 1 ≤ m then (binom m (k + 1) : Int) * x ^ (k + 1) * y ^ (m - (k + 1)) * y else 0)
        rw [ihk']
        have hstep : (binom (m + 1) (k + 1) : Int) * x ^ (k + 1) * y ^ (m + 1 - (k + 1)) =
            (binom m k : Int) * x ^ k * y ^ (m - k) * x +
            (if k + 1 ≤ m then (binom m (k + 1) : Int) * x ^ (k + 1) * y ^ (m - (k + 1)) * y else 0) := by
          simp only [binom, Int.natCast_add, Int.add_mul]
          have hterm1 : (binom m k : Int) * x ^ (k + 1) * y ^ (m + 1 - (k + 1)) =
              (binom m k : Int) * x ^ k * y ^ (m - k) * x := by
            have hsub : m + 1 - (k + 1) = m - k := by omega
            rw [hsub, Int.pow_succ]
            ac_rfl
          rw [hterm1]
          by_cases hkm : k + 1 ≤ m
          · simp only [hkm, ↓reduceIte]
            have hsub2 : m + 1 - (k + 1) = (m - (k + 1)) + 1 := by omega
            have hterm2 : (binom m (k + 1) : Int) * x ^ (k + 1) * y ^ (m + 1 - (k + 1)) =
                (binom m (k + 1) : Int) * x ^ (k + 1) * y ^ (m - (k + 1)) * y := by
              rw [hsub2, Int.pow_succ y (m - (k + 1))]; ac_rfl
            rw [hterm2]
          · simp only [hkm, ↓reduceIte, binom_eq_zero_of_lt m (k + 1) (by omega), Int.natCast_zero, Int.zero_mul, Int.add_zero]
        rw [hstep]
        omega
    rw [hsplit (m + 1) (Nat.le_refl _)]
    have htail : sumRange (m + 2) (fun r => if r ≤ m then (binom m r : Int) * x ^ r * y ^ (m - r) * y else 0) =
        sumRange (m + 1) (fun r => (binom m r : Int) * x ^ r * y ^ (m - r) * y) := by
      change sumRange (m + 1) (fun r => if r ≤ m then (binom m r : Int) * x ^ r * y ^ (m - r) * y else 0) +
          (if m + 1 ≤ m then (binom m (m + 1) : Int) * x ^ (m + 1) * y ^ (m - (m + 1)) * y else 0) =
        sumRange (m + 1) (fun r => (binom m r : Int) * x ^ r * y ^ (m - r) * y)
      have hnot : ¬(m + 1 ≤ m) := by omega
      simp only [hnot, ↓reduceIte, Int.add_zero]
      apply sumRange_congr
      intro i hi
      have hle : i ≤ m := by omega
      simp only [hle, ↓reduceIte]
    rw [htail]

/-- Double-sum index swap on a triangle `0 <= i <= j <= D`. -/
theorem sumRange_triangle_swap (D : Nat) (F : Nat → Nat → Int) :
    sumRange (D + 1) (fun i => sumRange (D + 1 - i) (fun r => F i (i + r))) =
    sumRange (D + 1) (fun j => sumRange (j + 1) (fun i => F i j)) := by
  induction D with
  | zero => simp [sumRange]
  | succ D ih =>
    have hlhs : sumRange (D + 2) (fun i => sumRange (D + 2 - i) (fun r => F i (i + r))) =
        sumRange (D + 1) (fun i => sumRange (D + 1 - i) (fun r => F i (i + r))) +
        sumRange (D + 2) (fun i => F i (D + 1)) := by
      have h1 : sumRange (D + 2) (fun i => sumRange (D + 2 - i) (fun r => F i (i + r))) =
          sumRange (D + 1) (fun i => sumRange (D + 2 - i) (fun r => F i (i + r))) +
          F (D + 1) (D + 1) := by
        simp [sumRange]
      rw [h1]
      have h2 : sumRange (D + 1) (fun i => sumRange (D + 2 - i) (fun r => F i (i + r))) =
          sumRange (D + 1) (fun i => sumRange (D + 1 - i) (fun r => F i (i + r)) + F i (D + 1)) := by
        apply sumRange_congr
        intro i hi
        have hsub : D + 2 - i = (D + 1 - i) + 1 := by omega
        rw [hsub]
        simp only [sumRange]
        have hadd : i + (D + 1 - i) = D + 1 := by omega
        rw [hadd]
      rw [h2, sumRange_add]
      simp [sumRange]
      omega
    rw [hlhs, ih]
    simp [sumRange]

/-- Exact universal Bernstein-basis expansion theorem:
    `evalHomog D p x (x + y) = evalBernstein D (bernsteinWeights D p) x y`. -/
theorem evalHomog_eq_evalBernstein (D : Nat) (p : List Int) (x y : Int) :
    evalHomog D p x (x + y) = evalBernstein D (bernsteinWeights D p) x y := by
  unfold evalHomog evalBernstein
  rw [foldl_range_eq_sumRange, foldl_range_eq_sumRange]
  have hlhs : sumRange (D + 1) (fun i => p.getD i 0 * x ^ i * (x + y) ^ (D - i)) =
      sumRange (D + 1) (fun i => sumRange (D + 1 - i) (fun r =>
        p.getD i 0 * (binom (D - i) r : Int) * x ^ (i + r) * y ^ (D - (i + r)))) := by
    apply sumRange_congr
    intro i hi
    rw [int_binomial_theorem (D - i) x y, ← sumRange_mul_left]
    have hsub : D - i + 1 = D + 1 - i := by omega
    rw [hsub]
    apply sumRange_congr
    intro r hr
    have hpow : x ^ (i + r) = x ^ i * x ^ r := Int.pow_add x i r
    have hsub2 : D - i - r = D - (i + r) := by omega
    rw [hpow, hsub2]
    ac_rfl
  rw [hlhs]
  have hswap := sumRange_triangle_swap D (fun i j =>
    p.getD i 0 * (binom (D - i) (j - i) : Int) * x ^ j * y ^ (D - j))
  have hlhs2 : sumRange (D + 1) (fun i => sumRange (D + 1 - i) (fun r =>
      p.getD i 0 * (binom (D - i) r : Int) * x ^ (i + r) * y ^ (D - (i + r)))) =
      sumRange (D + 1) (fun i => sumRange (D + 1 - i) (fun r =>
        p.getD i 0 * (binom (D - i) ((i + r) - i) : Int) * x ^ (i + r) * y ^ (D - (i + r)))) := by
    apply sumRange_congr; intro i _; apply sumRange_congr; intro r _
    simp
  rw [hlhs2, hswap]
  apply sumRange_congr
  intro j hj
  have hget : (bernsteinWeights D p).getD j 0 =
      sumRange (j + 1) (fun i => p.getD i 0 * (binom (D - i) (j - i) : Int)) := by
    unfold bernsteinWeights
    have hjlt : j < ((List.range (D + 1)).map (fun j =>
        (List.range (j + 1)).foldl (fun acc i => acc + p.getD i 0 * (binom (D - i) (j - i) : Int)) 0)).length := by
      simp; omega
    rw [list_getD_eq_getElem _ _ hjlt, List.getElem_map, List.getElem_range]
    exact foldl_range_eq_sumRange (j + 1) _
  rw [hget, ← sumRange_mul_right, ← sumRange_mul_right]

/-- Universal Bernstein nonnegativity theorem: if every Bernstein weight of `p`
    is nonnegative, then `evalHomog D p x (x + y) >= 0` for ALL `x >= 0, y >= 0`
    (equivalently, `P(w) >= 0` for every rational/real `w = x / (x + y) in [0, 1]`). -/
theorem bernstein_nonneg_of_all_nonneg (D : Nat) (p : List Int)
    (hall : (bernsteinWeights D p).all (fun v => decide (0 ≤ v)) = true)
    (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog D p x (x + y) := by
  rw [evalHomog_eq_evalBernstein]
  unfold evalBernstein
  rw [foldl_range_eq_sumRange]
  apply sumRange_nonneg
  intro j hj
  have hlen : j < (bernsteinWeights D p).length := by unfold bernsteinWeights; simp; omega
  have hbj : 0 ≤ (bernsteinWeights D p).getD j 0 := by
    rw [list_getD_eq_getElem _ _ hlen]
    have hmem : (bernsteinWeights D p)[j] ∈ bernsteinWeights D p := List.getElem_mem hlen
    have hall' := List.all_eq_true.mp hall _ hmem
    exact of_decide_eq_true hall'
  exact Int.mul_nonneg (Int.mul_nonneg hbj (int_pow_nonneg x hx j)) (int_pow_nonneg y hy (D - j))

/-! ### Explicit Scaled Integer Polynomials & Machine-Verified Bernstein Certificates (All 8 Cases) -/

def poly_k4_s3_u_le_1 : List Int :=
  [0, 0, 0, 94164, -126000, 0, -7224, 0, 126000, -84000]

def poly_k4_s3_u_le_1_8 : List Int :=
  [0, 0, 0, 9354240, -10080000, 0, 865116, 0, 630000, -299250]

def poly_k4_s3_u_ge_1 : List Int :=
  [28000, 0, -84000, 79184, -84000, 118776, -56000, 0, 0]

def poly_k5_s4_u_le_1 : List Int :=
  [0, 0, 0, 0, 4427280, -5603400, 0, 0, -756360, 0, 3960000, 0, -1980000]

def poly_k5_s4_u_le_1_16 : List Int :=
  [0, 0, 0, 0, 243302400, -224136000, 0, 0, 7430940, 0, 4950000, 0, -1051875]

def poly_k5_s4_u_ge_1 : List Int :=
  [630000, 0, -1260000, 0, 1019340, -1782900, 2038680, 0, -630000, 0, 0]

def poly_k5_s3_u_le_1 : List Int :=
  [0, 0, 0, 1373400, 0, -6300000, 7970760, 0, 0, -8820000, 6300000]

def poly_k5_s3_u_ge_1 : List Int :=
  [0, 0, 0, 2038680, -1260000, -1260000, -1260000, 2038680, 0, 0, 0]

theorem cert_bernstein_k4_s3_u_le_1 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 9 poly_k4_s3_u_le_1 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 9 poly_k4_s3_u_le_1 (by decide) x y hx hy

theorem cert_bernstein_k4_s3_u_le_1_8 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 9 poly_k4_s3_u_le_1_8 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 9 poly_k4_s3_u_le_1_8 (by decide) x y hx hy

theorem cert_bernstein_k4_s3_u_ge_1 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 8 poly_k4_s3_u_ge_1 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 8 poly_k4_s3_u_ge_1 (by decide) x y hx hy

theorem cert_bernstein_k5_s4_u_le_1 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 12 poly_k5_s4_u_le_1 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 12 poly_k5_s4_u_le_1 (by decide) x y hx hy

theorem cert_bernstein_k5_s4_u_le_1_16 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 12 poly_k5_s4_u_le_1_16 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 12 poly_k5_s4_u_le_1_16 (by decide) x y hx hy

theorem cert_bernstein_k5_s4_u_ge_1 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 10 poly_k5_s4_u_ge_1 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 10 poly_k5_s4_u_ge_1 (by decide) x y hx hy

theorem cert_bernstein_k5_s3_u_le_1 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 10 poly_k5_s3_u_le_1 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 10 poly_k5_s3_u_le_1 (by decide) x y hx hy

theorem cert_bernstein_k5_s3_u_ge_1 (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ evalHomog 10 poly_k5_s3_u_ge_1 x (x + y) :=
  bernstein_nonneg_of_all_nonneg 10 poly_k5_s3_u_ge_1 (by decide) x y hx hy

/-! ## Section 6. Monotone Decay Exponent Gaps (a > r for All Lower & CH Terms) -/

/-- Exact exponent excess for every lower inclusion-exclusion term (`1 <= r < k`):
    `r * k - r * (k - r) = r * r > 0`, ensuring `(rk/s) - r = r^2/s > 0`. -/
theorem lower_term_exponent_excess (k r : Nat) (hr : 1 ≤ r) (hrk : r < k) :
    r * (k - r) + r * r = r * k ∧ r * (k - r) < r * k := by
  have h1 : r * (k - r) + r * r = r * k := by
    rw [← Nat.mul_add]
    have : k - r + r = k := by omega
    rw [this]
  have hr2 : 0 < r * r := Nat.mul_pos (by omega) (by omega)
  exact ⟨h1, by omega⟩

/-- Exact exponent excess for every circuit-hyperplane term (`k >= 2, j >= 0`):
    `k * (j + 1) = ((k - 1) + j) + (k - 1) * j + 1 > (k - 1) + j`. -/
theorem ch_term_exponent_excess (k j : Nat) (hk : 2 ≤ k) :
    k * (j + 1) = (k - 1 + j) + (k - 1) * j + 1 ∧ (k - 1 + j) < k * (j + 1) := by
  have h1 : k * (j + 1) = (k - 1 + j) + (k - 1) * j + 1 := by
    have hk' : k = (k - 1) + 1 := by omega
    calc k * (j + 1) = ((k - 1) + 1) * (j + 1) := by rw [← hk']
    _ = (k - 1) * (j + 1) + (j + 1) := by rw [Nat.add_mul, Nat.one_mul]
    _ = (k - 1) * j + (k - 1) + (j + 1) := by rw [Nat.mul_add, Nat.mul_one]
    _ = (k - 1 + j) + (k - 1) * j + 1 := by omega
  exact ⟨h1, by omega⟩

/-! ## Section 6b. Exact I_3 Exponential Step-Ratio Monotonicity Core (k = 4, 5) -/

/-- Exact integer certification that on `I_3 = [1, inf)` for `k = 4, n >= 59`,
    every lower-term binomial ratio squared is strictly below `1 + d_hi`:
    `3*(n+1)^2 < 5*(n)^2` (`r=1, d=2/3`) and `(n+1)^2 < 2*(n-2)^2` (`r <= 3, d=1`). -/
theorem i3_step_k4_lower (n : Nat) (hn : 59 ≤ n) :
    3 * (n + 1) ^ 2 < 5 * n ^ 2 ∧ (n + 1) ^ 2 < 2 * (n - 2) ^ 2 := by
  have h1 : (n + 1) ^ 2 = (n + 1) * (n + 1) := by simp [Nat.pow_succ]
  have h2 : n ^ 2 = n * n := by simp [Nat.pow_succ]
  have h3 : (n - 2) ^ 2 = (n - 2) * (n - 2) := by simp [Nat.pow_succ]
  rw [h1, h2, h3]
  constructor
  · have hm : 59 * n ≤ n * n := Nat.mul_le_mul_right n hn
    have he : (n + 1) * (n + 1) = n * n + 2 * n + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
    rw [he]; omega
  · have hsub : n = (n - 2) + 2 := by omega
    have hge : 57 ≤ n - 2 := by omega
    have hm : 57 * (n - 2) ≤ (n - 2) * (n - 2) := Nat.mul_le_mul_right (n - 2) hge
    have he : (n + 1) * (n + 1) = (n - 2) * (n - 2) + 6 * (n - 2) + 9 := by
      have : n + 1 = (n - 2) + 3 := by omega
      rw [this, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    rw [he]; omega

/-- Exact integer certification that on `I_3 = [1, inf)` for `k = 4, n >= 59`,
    every circuit-hyperplane step ratio squared (`j <= 3, d = 1`) is `< 2`:
    `(n + 1)^2 * (n - 4)^2 < 2 * (n - 2)^2 * (n - 7)^2`. -/
theorem i3_step_k4_ch (n : Nat) (hn : 59 ≤ n) :
    (n + 1) * (n - 4) * ((n + 1) * (n - 4)) < 2 * ((n - 2) * (n - 7) * ((n - 2) * (n - 7))) := by
  -- Stronger: (n+1)*(n-4) * 5 < 7 * (n-2)*(n-7) since 49 < 50 = 2*25!
  have hlin : 5 * ((n + 1) * (n - 4)) < 7 * ((n - 2) * (n - 7)) := by
    let m := n - 7
    have hm : 52 ≤ m := by omega
    have hsq : 52 * m ≤ m * m := Nat.mul_le_mul_right m hm
    have hL : (n + 1) * (n - 4) = m * m + 11 * m + 24 := by
      have e1 : n + 1 = m + 8 := by omega
      have e2 : n - 4 = m + 3 := by omega
      rw [e1, e2, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    have hR : (n - 2) * (n - 7) = m * m + 5 * m := by
      have e1 : n - 2 = m + 5 := by omega
      have e2 : n - 7 = m := by omega
      rw [e1, e2, Nat.add_mul]
    rw [hL, hR]; omega
  have hsq2 := Nat.mul_lt_mul_of_lt_of_lt hlin hlin
  have hL2 : 5 * ((n + 1) * (n - 4)) * (5 * ((n + 1) * (n - 4))) =
      25 * ((n + 1) * (n - 4) * ((n + 1) * (n - 4))) := by
    have : (25 : Nat) = 5 * 5 := rfl
    rw [this]; ac_rfl
  have hR2 : 7 * ((n - 2) * (n - 7)) * (7 * ((n - 2) * (n - 7))) =
      49 * ((n - 2) * (n - 7) * ((n - 2) * (n - 7))) := by
    have : (49 : Nat) = 7 * 7 := rfl
    rw [this]; ac_rfl
  rw [hL2, hR2] at hsq2
  omega

/-- Exact integer certification that on `I_3 = [1, inf)` for `k = 5, n >= 412`,
    all lower-term (`d >= 1/2`) and CH-term (`j <= 4, d = 1`) step ratios squared are `< 1 + d`. -/
theorem i3_step_k5_all (n : Nat) (hn : 412 ≤ n) :
    2 * (n + 1) ^ 2 < 3 * n ^ 2 ∧
    (n + 1) ^ 2 < 2 * (n - 3) ^ 2 ∧
    (n + 1) * (n - 5) * ((n + 1) * (n - 5)) < 2 * ((n - 3) * (n - 9) * ((n - 3) * (n - 9))) := by
  have h1 : (n + 1) ^ 2 = (n + 1) * (n + 1) := by simp [Nat.pow_succ]
  have h2 : n ^ 2 = n * n := by simp [Nat.pow_succ]
  have h3 : (n - 3) ^ 2 = (n - 3) * (n - 3) := by simp [Nat.pow_succ]
  refine ⟨?_, ?_, ?_⟩
  · rw [h1, h2]
    have hm : 412 * n ≤ n * n := Nat.mul_le_mul_right n hn
    have he : (n + 1) * (n + 1) = n * n + 2 * n + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
    rw [he]; omega
  · rw [h1, h3]
    have hge : 409 ≤ n - 3 := by omega
    have hm : 409 * (n - 3) ≤ (n - 3) * (n - 3) := Nat.mul_le_mul_right (n - 3) hge
    have he : (n + 1) * (n + 1) = (n - 3) * (n - 3) + 8 * (n - 3) + 16 := by
      have : n + 1 = (n - 3) + 4 := by omega
      rw [this, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    rw [he]; omega
  · have hlin : 5 * ((n + 1) * (n - 5)) < 7 * ((n - 3) * (n - 9)) := by
      let m := n - 9
      have hm : 403 ≤ m := by omega
      have hsq : 403 * m ≤ m * m := Nat.mul_le_mul_right m hm
      have hL : (n + 1) * (n - 5) = m * m + 14 * m + 40 := by
        have e1 : n + 1 = m + 10 := by omega
        have e2 : n - 5 = m + 4 := by omega
        rw [e1, e2, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
      have hR : (n - 3) * (n - 9) = m * m + 6 * m := by
        have e1 : n - 3 = m + 6 := by omega
        have e2 : n - 9 = m := by omega
        rw [e1, e2, Nat.add_mul]
      rw [hL, hR]; omega
    have hsq2 := Nat.mul_lt_mul_of_lt_of_lt hlin hlin
    have hL2 : 5 * ((n + 1) * (n - 5)) * (5 * ((n + 1) * (n - 5))) =
        25 * ((n + 1) * (n - 5) * ((n + 1) * (n - 5))) := by
      have : (25 : Nat) = 5 * 5 := rfl
      rw [this]; ac_rfl
    have hR2 : 7 * ((n - 3) * (n - 9)) * (7 * ((n - 3) * (n - 9))) =
        49 * ((n - 3) * (n - 9) * ((n - 3) * (n - 9))) := by
      have : (49 : Nat) = 7 * 7 := rfl
      rw [this]; ac_rfl
    rw [hL2, hR2] at hsq2
    omega

/-! ## Section 7. Universal h*-Ultra-Log-Concavity Transfer Theorem (Theorem 5.1(b)) -/

/-- Exact algebraic ULC transfer core: if `2 * B_curr * A_prev <= B_prev * A_curr`
    and `A_prev - lam * B_prev >= 0` (with all parameters nonnegative), then
    `(A_curr - lam * B_curr)^2 * (A_prev * A_next) >= A_curr^2 * (A_prev - lam * B_prev) * (A_next - lam * B_next)`. -/
theorem ulc_transfer_ratio_ineq
    (Ap Ac An Bp Bc Bn lam : Int)
    (hAp : 0 ≤ Ap) (hAc : 0 ≤ Ac) (hAn : 0 ≤ An)
    (hBn : 0 ≤ Bn) (hlam : 0 ≤ lam)
    (hAp_rem : 0 ≤ Ap - lam * Bp)
    (hratio : 2 * Bc * Ap ≤ Bp * Ac) :
    Ac * Ac * ((Ap - lam * Bp) * (An - lam * Bn)) ≤
    (Ac - lam * Bc) * (Ac - lam * Bc) * (Ap * An) := by
  have hid :
      (Ac - lam * Bc) * (Ac - lam * Bc) * (Ap * An) -
      Ac * Ac * ((Ap - lam * Bp) * (An - lam * Bn)) =
      An * Ac * lam * (Bp * Ac - 2 * Bc * Ap) +
      An * Ap * ((lam * Bc) * (lam * Bc)) +
      (Ac * Ac) * (lam * Bn) * (Ap - lam * Bp) := by
    have hL1 : (Ac - lam * Bc) * (Ac - lam * Bc) =
        Ac * Ac - 2 * (Ac * (lam * Bc)) + (lam * Bc) * (lam * Bc) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hc : (lam * Bc) * Ac = Ac * (lam * Bc) := Int.mul_comm _ _
      rw [hc]
      omega
    have hL2 : (Ap - lam * Bp) * (An - lam * Bn) =
        Ap * An - (lam * Bp) * An - (Ap - lam * Bp) * (lam * Bn) := by
      rw [Int.mul_sub, Int.sub_mul]
    rw [hL1, hL2, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have t1 : (lam * Bc) * (lam * Bc) * (Ap * An) = An * Ap * ((lam * Bc) * (lam * Bc)) := by ac_rfl
    have t2 : Ac * Ac * ((Ap - lam * Bp) * (lam * Bn)) = (Ac * Ac) * (lam * Bn) * (Ap - lam * Bp) := by ac_rfl
    have ha : Ac * Ac * ((lam * Bp) * An) = An * Ac * lam * (Bp * Ac) := by ac_rfl
    have hb : 2 * (Ac * (lam * Bc)) * (Ap * An) = An * Ac * lam * (2 * Bc * Ap) := by ac_rfl
    have t3 : An * Ac * lam * (Bp * Ac - 2 * Bc * Ap) =
        An * Ac * lam * (Bp * Ac) - An * Ac * lam * (2 * Bc * Ap) := Int.mul_sub _ _ _
    rw [t1, t2, ha, hb, t3]
    omega
  have h1 : 0 ≤ An * Ac * lam * (Bp * Ac - 2 * Bc * Ap) :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hAn hAc) hlam) (by omega)
  have h2 : 0 ≤ An * Ap * ((lam * Bc) * (lam * Bc)) :=
    Int.mul_nonneg (Int.mul_nonneg hAn hAp) (int_sq_nonneg (lam * Bc))
  have h3 : 0 ≤ (Ac * Ac) * (lam * Bn) * (Ap - lam * Bp) :=
    Int.mul_nonneg (Int.mul_nonneg (int_sq_nonneg Ac) (Int.mul_nonneg hlam hBn)) hAp_rem
  omega

/-- Weighted ULC propagation: combining `ulc_transfer_ratio_ineq` with the ULC
    inequality `Ac^2 * Wl >= Ap * An * Wr` yields `(Ac - lam*Bc)^2 * Wl >= (Ap - lam*Bp)*(An - lam*Bn) * Wr`. -/
theorem ulc_transfer_weighted
    (Ap Ac An Bp Bc Bn lam Wl Wr : Int)
    (hAp : 0 < Ap) (hAc : 0 < Ac) (hAn : 0 < An)
    (hBn : 0 ≤ Bn) (hlam : 0 ≤ lam) (hWl : 0 ≤ Wl)
    (hAp_rem : 0 ≤ Ap - lam * Bp)
    (hAn_rem : 0 ≤ An - lam * Bn)
    (hratio : 2 * Bc * Ap ≤ Bp * Ac)
    (hulc : Ap * An * Wr ≤ Ac * Ac * Wl) :
    (Ap - lam * Bp) * (An - lam * Bn) * Wr ≤ (Ac - lam * Bc) * (Ac - lam * Bc) * Wl := by
  have hbase := ulc_transfer_ratio_ineq Ap Ac An Bp Bc Bn lam
    (by omega) (by omega) (by omega) hBn hlam hAp_rem hratio
  have hpos : 0 < Ac * Ac * (Ap * An) :=
    Int.mul_pos (Int.mul_pos hAc hAc) (Int.mul_pos hAp hAn)
  by_cases hWr : 0 ≤ Wr
  · have hstep1 : (Ac * Ac * ((Ap - lam * Bp) * (An - lam * Bn))) * (Ap * An * Wr) ≤
        ((Ac - lam * Bc) * (Ac - lam * Bc) * (Ap * An)) * (Ac * Ac * Wl) := by
      have hm1 : (Ac * Ac * ((Ap - lam * Bp) * (An - lam * Bn))) * (Ap * An * Wr) ≤
          (Ac * Ac * ((Ap - lam * Bp) * (An - lam * Bn))) * (Ac * Ac * Wl) := by
        apply Int.mul_le_mul_of_nonneg_left hulc
        exact Int.mul_nonneg (int_sq_nonneg Ac) (Int.mul_nonneg hAp_rem hAn_rem)
      have hm2 : (Ac * Ac * ((Ap - lam * Bp) * (An - lam * Bn))) * (Ac * Ac * Wl) ≤
          ((Ac - lam * Bc) * (Ac - lam * Bc) * (Ap * An)) * (Ac * Ac * Wl) := by
        apply Int.mul_le_mul_of_nonneg_right hbase
        exact Int.mul_nonneg (int_sq_nonneg Ac) hWl
      exact Int.le_trans hm1 hm2
    have hL : (Ac * Ac * ((Ap - lam * Bp) * (An - lam * Bn))) * (Ap * An * Wr) =
        ((Ap - lam * Bp) * (An - lam * Bn) * Wr) * (Ac * Ac * (Ap * An)) := by ac_rfl
    have hR : ((Ac - lam * Bc) * (Ac - lam * Bc) * (Ap * An)) * (Ac * Ac * Wl) =
        ((Ac - lam * Bc) * (Ac - lam * Bc) * Wl) * (Ac * Ac * (Ap * An)) := by ac_rfl
    rw [hL, hR] at hstep1
    by_cases hres : (Ap - lam * Bp) * (An - lam * Bn) * Wr ≤ (Ac - lam * Bc) * (Ac - lam * Bc) * Wl
    · exact hres
    · exfalso
      have hgt : (Ac - lam * Bc) * (Ac - lam * Bc) * Wl < (Ap - lam * Bp) * (An - lam * Bn) * Wr := by omega
      have hmul := Int.mul_lt_mul_of_pos_right hgt hpos
      omega
  · have hL0 : (Ap - lam * Bp) * (An - lam * Bn) * Wr ≤ 0 :=
      Int.mul_nonpos_of_nonneg_of_nonpos (Int.mul_nonneg hAp_rem hAn_rem) (by omega)
    have hR0 : 0 ≤ (Ac - lam * Bc) * (Ac - lam * Bc) * Wl :=
      Int.mul_nonneg (int_sq_nonneg (Ac - lam * Bc)) hWl
    omega

/-- Free boundary ULC propagation at `j = k + 1` (where `B_{k+1} = B_{k+2} = 0` and `B_k >= 0`). -/
theorem ulc_transfer_boundary_k_plus_1
    (Ap Ac An Bp lam Wl Wr : Int)
    (hAn : 0 ≤ An) (hBp : 0 ≤ Bp) (hlam : 0 ≤ lam) (hWr : 0 ≤ Wr)
    (hulc : Ap * An * Wr ≤ Ac * Ac * Wl) :
    (Ap - lam * Bp) * An * Wr ≤ Ac * Ac * Wl := by
  have h1 : Ap - lam * Bp ≤ Ap := by
    have : 0 ≤ lam * Bp := Int.mul_nonneg hlam hBp
    omega
  have h2 : (Ap - lam * Bp) * (An * Wr) ≤ Ap * (An * Wr) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.mul_nonneg hAn hWr)
  have h3 : Ap * (An * Wr) ≤ Ac * Ac * Wl := by
    rw [← Int.mul_assoc Ap An Wr]
    exact hulc
  rw [Int.mul_assoc]
  exact Int.le_trans h2 h3

end MatroidHStarCore

#print axioms MatroidHStarCore.hstarDeg_gt_k
#print axioms MatroidHStarCore.interior_point_feasibility_gt
#print axioms MatroidHStarCore.johnson_bound_equiv
#print axioms MatroidHStarCore.cyclotomic_k3
#print axioms MatroidHStarCore.cyclotomic_k4_ring
#print axioms MatroidHStarCore.cyclotomic_k5_ring
#print axioms MatroidHStarCore.k3_n6_disc_pos
#print axioms MatroidHStarCore.affine_signed_preservation
#print axioms MatroidHStarCore.evalHomog_eq_evalBernstein
#print axioms MatroidHStarCore.cert_bernstein_k4_s3_u_le_1
#print axioms MatroidHStarCore.cert_bernstein_k5_s4_u_le_1_16
#print axioms MatroidHStarCore.i3_step_k4_lower
#print axioms MatroidHStarCore.i3_step_k4_ch
#print axioms MatroidHStarCore.i3_step_k5_all
#print axioms MatroidHStarCore.ulc_transfer_weighted
