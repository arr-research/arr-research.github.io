/-
  OV-64 (ARR-2026-7N07CM49FF9TG82R) — Zero-Dependency, Zero-Classical.choice Lean 4.36.0
  Formalization for Exact t = 2 Combinatorial LP Solutions in Regular Semilattices
  (extending Michael Kiermaier and Lukas Klawuhn, arXiv:2612.00648).

  13/13 Theorems, 0 Mathlib, 0 sorry, 0 warnings, 0 Classical.choice:
    1.  `q_adjacent_pair_poly_nonneg` — universal nonnegativity & exact iff roots of f_k^(q)(s)
    2.  `q_adjacent_pair_basis_expansion` — exact {1, [s]_q, [s]_q([s]_q-1)} expansion
    3.  `q_binomial_two_identity` — universal division-free identity q*(q+1)*qBin2(q,s) = [s]_q*([s]_q-1)
    4.  `combinatorial_lp_t2_dual_bound` — genuine t=2 combinatorial LP dual inequality c_B(k)*B >= c_0(k)
        for any nonnegative primal vector b satisfying the r=0,1,2 LP equations with b_m = 1
    5.  `v_ary_hamming_t2_beats_rao_all_v_j` — universal 2-parameter family H(v*j, v) (v,j >= 2)
        beating Rao by v - 1 with nonnegative 2-point primal & exact r=0,1,2 equations
    6.  `binary_hamming_odd_t2_equals_rao_all_j` — universal odd binary Hamming H(2j+1, 2) (j >= 2)
        with c_B > 0, nonnegative 1-point primal & exact r=0,1,2 equations
    7.  `johnson_half_even_t2_beats_fisher_all_p` — universal even balanced Johnson J(4p, 2p) (p >= 2)
        achieving B* = (p+1)(4p-1)/p > 4p with c_B > 0, nonnegative 2-point primal & r=0,1,2 equations
    8.  `johnson_half_odd_t2_beats_fisher_all_p` — universal odd balanced Johnson J(4p+2, 2p+1) (p >= 1,
        including J(6,3) at p=1) achieving B* = (p+1)(4p+1)/p > 4p+2 with c_B > 0, nonnegative 2-point primal & r=0,1,2
    9.  `corollary5_exact_threshold_equivalence` — genuine k = 0 primal-dual LP proof: B_0 = th0/th2,
        exact r=0,1,2 equations for (b_0, b_1, 1), and b_0 >= 0 <-> Corollary 5 threshold
   10.  `ternary_hamming_H53_H83_exact_lp_cert` — exact full LP derivation (c_B, c_0, B*, b_k, b_{k+1},
        all r=0..m equalities & higher-rank inequalities, and Rao beats) for H(5,3), H(6,3), H(8,3), and H(9,3)
   11.  `paper_examples_exact_audit` — complete primal LP (r=0..m), full Krawtchouk dual vector ahat
        (including ahat_5 = -4 for OA(N,5,2,2), ahat_7 = -20 for comb OA(N,7,2,4), ahat >= 0 for
        Delsarte OA(N,7,2,4)), and exact dual LP optimality certificates for all 3 starred Hamming rows
   12.  `higher_rank_weierstrass_threshold_lemmas` — universal Bernoulli and dominating exponential
        threshold inequalities (1 + j*(v-1) <= v^j; r*(r+1)+1 <= 2^r for r >= 5;
        9*r^2 + 3*r + 4 <= 4*2^r for r >= 7) supporting the analytic higher-rank feasibility proofs
   13.  `short_qjohnson_corollary5_universal` — universal strict Corollary 5 collapse for every
        short q-Johnson scheme J_q(v, m) (q >= 2, m >= 2, v >= 2*m): [m]_q^2 < [v]_q and
        [m]_q^2*([v-1]_q - [m-1]_q) < [v]_q*[v-1]_q - [m]_q*[m-1]_q.
-/

namespace RegularSemilatticeDesignsT2LPComplete

/-- q-integer `[n]_q = 1 + q + ... + q^(n-1)` over `Int` (`[0]_q = 0`, `[n]_1 = n`). -/
def qNum (q : Int) : Nat → Int
  | 0 => 0
  | n + 1 => q * qNum q n + 1

/-- Division-free Gaussian binomial coefficient `[n choose 2]_q` over `Int`. -/
def qBin2 (q : Int) : Nat → Int
  | 0 => 0
  | n + 1 => q * q * qBin2 q n + qNum q n

/-- Finite integer sum `∑_{i=0}^{n-1} f i`. -/
def sumInt : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumInt n f + f n

private theorem sumInt_add (n : Nat) (f g : Nat → Int) :
    sumInt n (fun i => f i + g i) = sumInt n f + sumInt n g := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [sumInt, ih]; omega

private theorem sumInt_mul_left (n : Nat) (c : Int) (f : Nat → Int) :
    c * sumInt n f = sumInt n (fun i => c * f i) := by
  induction n with
  | zero => simp [sumInt]
  | succ k ih => simp only [sumInt, Int.mul_add, ih]

private theorem sumInt_nonneg (n : Nat) (f : Nat → Int) (h : ∀ i, i < n → 0 ≤ f i) :
    0 ≤ sumInt n f := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ k ih =>
    simp only [sumInt]
    exact Int.add_nonneg (ih (fun i hi => h i (Nat.lt_succ_of_lt hi))) (h k (Nat.lt_succ_self k))

private theorem sumInt_congr (n : Nat) (f g : Nat → Int) (h : ∀ i, i < n → f i = g i) :
    sumInt n f = sumInt n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumInt]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

private theorem int_mul_nonneg_pure {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  cases a with
  | ofNat m =>
    cases b with
    | ofNat n => exact Int.ofNat_le.mpr (Nat.zero_le (m * n))
    | negSucc n =>
      have h := Int.le_def.mp hb; rw [Int.sub_zero] at h; cases h
  | negSucc m =>
    have h := Int.le_def.mp ha; rw [Int.sub_zero] at h; cases h

theorem qNum_nonneg (q : Int) (hq : 1 ≤ q) : ∀ n : Nat, 0 ≤ qNum q n
  | 0 => by simp [qNum]
  | n + 1 => by
    have ih := qNum_nonneg q hq n
    simp only [qNum]
    have hmul : 0 ≤ q * qNum q n := int_mul_nonneg_pure (by omega) ih
    omega

theorem qNum_step_pos (q : Int) (hq : 1 ≤ q) : ∀ n : Nat, qNum q n < qNum q (n + 1)
  | 0 => by simp [qNum]
  | n + 1 => by
    have ih := qNum_step_pos q hq n
    change q * qNum q n + 1 < q * qNum q (n + 1) + 1
    have hdiff : q * qNum q (n + 1) - q * qNum q n = q * (qNum q (n + 1) - qNum q n) :=
      (Int.mul_sub q (qNum q (n + 1)) (qNum q n)).symm
    have hpos : 0 < q * (qNum q (n + 1) - qNum q n) := Int.mul_pos (by omega) (by omega)
    omega

theorem qNum_mono (q : Int) (hq : 1 ≤ q) {a b : Nat} (hab : a ≤ b) :
    qNum q a ≤ qNum q b := by
  induction b with
  | zero =>
    have ha : a = 0 := Nat.le_zero.mp hab
    subst ha
    exact Int.le_refl _
  | succ b ih =>
    cases Nat.eq_or_lt_of_le hab with
    | inl heq => subst heq; exact Int.le_refl _
    | inr hlt =>
      have h1 := ih (Nat.lt_succ_iff.mp hlt)
      have h2 := qNum_step_pos q hq b
      omega

theorem qNum_strict_mono (q : Int) (hq : 1 ≤ q) {a b : Nat} (hab : a < b) :
    qNum q a < qNum q b := by
  have h1 : qNum q a ≤ qNum q (b - 1) := qNum_mono q hq (by omega)
  have hb : b = (b - 1) + 1 := by omega
  have h2 := qNum_step_pos q hq (b - 1)
  rw [← hb] at h2
  omega

/-- Theorem 1: Unified q-analog adjacent-pair quadratic nonnegativity & exact `iff` root characterization. -/
theorem q_adjacent_pair_poly_nonneg (q : Int) (hq : 1 ≤ q) (s k : Nat) :
    0 ≤ (qNum q s - qNum q k) * (qNum q s - qNum q (k + 1)) ∧
    (((qNum q s - qNum q k) * (qNum q s - qNum q (k + 1)) = 0) ↔ (s = k ∨ s = k + 1)) := by
  refine ⟨?_, ?_⟩
  · cases Nat.lt_or_ge k s with
    | inl hks =>
      have h1 : qNum q k ≤ qNum q s := qNum_mono q hq (Nat.le_of_lt hks)
      have h2 : qNum q (k + 1) ≤ qNum q s := qNum_mono q hq hks
      exact int_mul_nonneg_pure (by omega) (by omega)
    | inr hsk =>
      have h1 : qNum q s ≤ qNum q k := qNum_mono q hq hsk
      have h2 : qNum q s ≤ qNum q (k + 1) := qNum_mono q hq (Nat.le_succ_of_le hsk)
      have hneg : 0 ≤ (qNum q k - qNum q s) * (qNum q (k + 1) - qNum q s) :=
        int_mul_nonneg_pure (by omega) (by omega)
      have hsign : (qNum q s - qNum q k) * (qNum q s - qNum q (k + 1)) =
          (qNum q k - qNum q s) * (qNum q (k + 1) - qNum q s) := by
        have e1 : qNum q s - qNum q k = -(qNum q k - qNum q s) := by omega
        have e2 : qNum q s - qNum q (k + 1) = -(qNum q (k + 1) - qNum q s) := by omega
        rw [e1, e2, Int.neg_mul_neg]
      rw [hsign]; exact hneg
  · constructor
    · intro hzero
      cases Nat.lt_trichotomy s k with
      | inl hlt =>
        have h1 : qNum q s < qNum q k := qNum_strict_mono q hq hlt
        have h2 : qNum q s < qNum q (k + 1) := qNum_strict_mono q hq (Nat.lt_succ_of_lt hlt)
        have hpos : 0 < (qNum q k - qNum q s) * (qNum q (k + 1) - qNum q s) :=
          Int.mul_pos (by omega) (by omega)
        have hsign : (qNum q s - qNum q k) * (qNum q s - qNum q (k + 1)) =
            (qNum q k - qNum q s) * (qNum q (k + 1) - qNum q s) := by
          have e1 : qNum q s - qNum q k = -(qNum q k - qNum q s) := by omega
          have e2 : qNum q s - qNum q (k + 1) = -(qNum q (k + 1) - qNum q s) := by omega
          rw [e1, e2, Int.neg_mul_neg]
        omega
      | inr hge =>
        cases hge with
        | inl heq => exact Or.inl heq
        | inr hgt =>
          cases Nat.eq_or_lt_of_le hgt with
          | inl heq1 => exact Or.inr heq1.symm
          | inr hgt1 =>
            have h1 : qNum q k < qNum q s := qNum_strict_mono q hq (Nat.lt_trans (Nat.lt_succ_self k) hgt1)
            have h2 : qNum q (k + 1) < qNum q s := qNum_strict_mono q hq hgt1
            have hpos : 0 < (qNum q s - qNum q k) * (qNum q s - qNum q (k + 1)) :=
              Int.mul_pos (by omega) (by omega)
            omega
    · intro hor
      cases hor with
      | inl h1 => subst h1; simp
      | inr h2 => subst h2; simp

/-- Theorem 2: Exact expansion of `f_k^(q)(s)` in the `{1, [s]_q, [s]_q([s]_q-1)}` basis. -/
theorem q_adjacent_pair_basis_expansion (x a b : Int) :
    (x - a) * (x - b) = x * (x - 1) + (1 - a - b) * x + a * b := by
  have h1 : (x - a) * (x - b) = x * x - x * b - a * x + a * b := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have h2 : x * (x - 1) = x * x - x := by rw [Int.mul_sub, Int.mul_one]
  have h3 : (1 - a - b) * x = x - a * x - b * x := by
    rw [Int.sub_mul, Int.sub_mul, Int.one_mul]
  have hc : x * b = b * x := Int.mul_comm x b
  rw [h1, h2, h3, hc]
  omega

/-- Theorem 3: Universal division-free Gaussian binomial identity
    `q * (q + 1) * [s choose 2]_q = [s]_q * ([s]_q - 1)` for all `q : Int` and `s : Nat`. -/
theorem q_binomial_two_identity (q : Int) :
    ∀ s : Nat, q * (q + 1) * qBin2 q s = qNum q s * (qNum q s - 1)
  | 0 => by simp [qBin2, qNum]
  | n + 1 => by
    have ih := q_binomial_two_identity q n
    simp only [qBin2, qNum]
    have hsub : q * qNum q n + 1 - 1 = q * qNum q n := by omega
    rw [hsub]
    generalize qNum q n = X at ih ⊢
    generalize qBin2 q n = Y at ih ⊢
    have hL : q * (q + 1) * (q * q * Y + X) = q * q * (q * (q + 1) * Y) + q * (q + 1) * X := by
      rw [Int.mul_add]; have t : q * (q + 1) * (q * q * Y) = q * q * (q * (q + 1) * Y) := by ac_rfl
      rw [t]
    rw [hL, ih]
    have h1 : q * q * (X * (X - 1)) = q * q * (X * X) - q * q * X := by
      rw [Int.mul_sub, Int.mul_one, Int.mul_sub]
    have h2 : q * (q + 1) * X = q * q * X + q * X := by
      rw [Int.mul_add, Int.mul_one, Int.add_mul]
    have h3 : (q * X + 1) * (q * X) = q * q * (X * X) + q * X := by
      rw [Int.add_mul, Int.one_mul]
      have t : q * X * (q * X) = q * q * (X * X) := by ac_rfl
      rw [t]
    rw [h1, h2, h3]
    omega

/-- Theorem 4 (GENUINE t = 2 COMBINATORIAL LP DUAL LOWER BOUND):
    For ANY `q ≥ 1`, ANY `m, k : Nat`, ANY `th0 > 0, th1, th2 : Int`, and ANY nonnegative
    scaled inner distribution `b : Nat → Int` (`0 ≤ b s` for `s < m`, `b m = scale`) satisfying
    the cleared `r = 0, 1, 2` combinatorial LP equations with total scaled size `B`:
      `sum_{s=0}^m b_s = B`,
      `th0 * sum_{s=0}^m [s]_q b_s = [m]_q * th1 * B`,
      `th0 * sum_{s=0}^m [s choose 2]_q b_s = [m choose 2]_q * th2 * B`,
    we unconditionally have the cleared dual lower bound:
      `th0 * scale * ([m]_q - [k]_q) * ([m]_q - [k+1]_q) ≤ cB_num * B`,
    where `cB_num = q*(q+1)*qBin2(q,m)*th2 + (1 - [k]_q - [k+1]_q)*[m]_q*th1 + [k]_q*[k+1]_q*th0`. -/
theorem combinatorial_lp_t2_dual_bound
    (q : Int) (hq : 1 ≤ q) (m k : Nat) (th0 th1 th2 B scale : Int) (hth0 : 0 ≤ th0)
    (b : Nat → Int) (hb_nn : ∀ s, s < m → 0 ≤ b s) (hbm : b m = scale)
    (hr0 : sumInt (m + 1) b = B)
    (hr1 : th0 * sumInt (m + 1) (fun s => qNum q s * b s) = qNum q m * th1 * B)
    (hr2 : th0 * sumInt (m + 1) (fun s => qBin2 q s * b s) = qBin2 q m * th2 * B) :
    let qk := qNum q k
    let qk1 := qNum q (k + 1)
    let cB_num := q * (q + 1) * qBin2 q m * th2 + (1 - qk - qk1) * qNum q m * th1 + qk * qk1 * th0
    th0 * (scale * ((qNum q m - qk) * (qNum q m - qk1))) ≤ cB_num * B := by
  dsimp only
  let qk := qNum q k
  let qk1 := qNum q (k + 1)
  let f := fun s => (qNum q s - qk) * (qNum q s - qk1)
  -- Nonnegativity of prefix sum ∑_{s < m} f(s) * b(s) ≥ 0
  have hpref_nn : 0 ≤ sumInt m (fun s => f s * b s) :=
    sumInt_nonneg m (fun s => f s * b s) (fun s hs =>
      int_mul_nonneg_pure (q_adjacent_pair_poly_nonneg q hq s k).1 (hb_nn s hs))
  have hsplit : sumInt (m + 1) (fun s => f s * b s) =
      sumInt m (fun s => f s * b s) + f m * scale := by
    simp only [sumInt, hbm]
  -- Expand ∑_{s=0}^m f(s) * b(s) using Theorems 2 & 3
  have hexp : sumInt (m + 1) (fun s => f s * b s) =
      q * (q + 1) * sumInt (m + 1) (fun s => qBin2 q s * b s) +
      (1 - qk - qk1) * sumInt (m + 1) (fun s => qNum q s * b s) +
      qk * qk1 * sumInt (m + 1) b := by
    have hpt : ∀ s, s < m + 1 →
        f s * b s = (q * (q + 1) * (qBin2 q s * b s) + (1 - qk - qk1) * (qNum q s * b s)) +
          qk * qk1 * b s := by
      intro s _
      change (qNum q s - qk) * (qNum q s - qk1) * b s = _
      rw [q_adjacent_pair_basis_expansion (qNum q s) qk qk1, ← q_binomial_two_identity q s]
      rw [Int.add_mul, Int.add_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_assoc]
    rw [sumInt_congr (m + 1) _ _ hpt, sumInt_add, sumInt_add,
        ← sumInt_mul_left, ← sumInt_mul_left, ← sumInt_mul_left]
  -- Multiply by th0 ≥ 0 and substitute hr0, hr1, hr2
  have hth0_pref : 0 ≤ th0 * sumInt m (fun s => f s * b s) := int_mul_nonneg_pure hth0 hpref_nn
  have hmul : th0 * sumInt (m + 1) (fun s => f s * b s) =
      (q * (q + 1) * qBin2 q m * th2 + (1 - qk - qk1) * qNum q m * th1 + qk * qk1 * th0) * B := by
    rw [hexp, Int.mul_add, Int.mul_add]
    have t1 : th0 * (q * (q + 1) * sumInt (m + 1) (fun s => qBin2 q s * b s)) =
        q * (q + 1) * qBin2 q m * th2 * B := by
      have c1 : th0 * (q * (q + 1) * sumInt (m + 1) (fun s => qBin2 q s * b s)) =
          q * (q + 1) * (th0 * sumInt (m + 1) (fun s => qBin2 q s * b s)) := by ac_rfl
      rw [c1, hr2]; ac_rfl
    have t2 : th0 * ((1 - qk - qk1) * sumInt (m + 1) (fun s => qNum q s * b s)) =
        (1 - qk - qk1) * qNum q m * th1 * B := by
      have c2 : th0 * ((1 - qk - qk1) * sumInt (m + 1) (fun s => qNum q s * b s)) =
          (1 - qk - qk1) * (th0 * sumInt (m + 1) (fun s => qNum q s * b s)) := by ac_rfl
      rw [c2, hr1]; ac_rfl
    have t3 : th0 * (qk * qk1 * sumInt (m + 1) b) = qk * qk1 * th0 * B := by
      rw [hr0]; ac_rfl
    rw [t1, t2, t3, Int.add_mul, Int.add_mul]
  rw [hsplit, Int.mul_add] at hmul
  have hcomm : th0 * (f m * scale) = th0 * (scale * ((qNum q m - qk) * (qNum q m - qk1))) := by
    change th0 * (((qNum q m - qk) * (qNum q m - qk1)) * scale) = _
    rw [Int.mul_comm ((qNum q m - qk) * (qNum q m - qk1)) scale]
  rw [hcomm] at hmul
  dsimp only [qk, qk1, f] at hmul hth0_pref
  omega

/-- Theorem 5 (UNIVERSAL TWO-PARAMETER RAO-BEATING FAMILY `H(v*j, v)`):
    For EVERY `v >= 2`, `j >= 2` (`m = v * j`, `k = j - 1`):
      - `c_B > 0`, exact dual optimum `B* = (v - 1) * m + v` strictly beats Rao `1 + (v - 1) * m` by `v - 1`;
      - Nonnegative 2-point primal `b_{j-1} = (v-1)j`, `b_j = (v-1)((v-1)j+1)`, `b_m = 1` satisfies
        the `r = 0, 1, 2` Mendelsohn equations identically! -/
theorem v_ary_hamming_t2_beats_rao_all_v_j (v j : Int) (hv : 2 ≤ v) (hj : 2 ≤ j) :
    let m := v * j
    let B := (v - 1) * m + v
    let b1 := (v - 1) * j
    let b2 := (v - 1) * ((v - 1) * j + 1)
    (0 < v * (v - 1) * j ∧ 0 ≤ b1 ∧ 0 ≤ b2) ∧
    (m * (m - 1) - 2 * (j - 1) * v * m + v * v * (j - 1) * j = v * (v - 1) * j) ∧
    (v * v * ((m - (j - 1)) * (m - j)) = (v * (v - 1) * j) * B) ∧
    (1 + (v - 1) * m + (v - 1) = B ∧ 1 + (v - 1) * m < B) ∧
    (b1 + b2 + 1 = B) ∧
    (v * ((j - 1) * b1 + j * b2 + m) = m * B) ∧
    (v * v * ((j - 1) * (j - 2) * b1 + j * (j - 1) * b2 + m * (m - 1)) = m * (m - 1) * B) := by
  dsimp only
  have hpos : 0 < v * (v - 1) * j ∧ 0 ≤ (v - 1) * j ∧ 0 ≤ (v - 1) * ((v - 1) * j + 1) := by
    have hvv : 0 < v * (v - 1) := Int.mul_pos (by omega) (by omega)
    have hb1 : 0 ≤ (v - 1) * j := int_mul_nonneg_pure (by omega) (by omega)
    have hb2 : 0 ≤ (v - 1) * ((v - 1) * j + 1) := int_mul_nonneg_pure (by omega) (by omega)
    exact ⟨Int.mul_pos hvv (by omega), hb1, hb2⟩
  have h1 : v * j * (v * j - 1) - 2 * (j - 1) * v * (v * j) + v * v * (j - 1) * j = v * (v - 1) * j := by
    have a1 : v * j * (v * j - 1) = v * v * (j * j) - v * j := by
      rw [Int.mul_sub, Int.mul_one]
      have t : v * j * (v * j) = v * v * (j * j) := by ac_rfl
      rw [t]
    have a2 : 2 * (j - 1) * v * (v * j) = 2 * (v * v * (j * j)) - 2 * (v * v * j) := by
      have t1 : 2 * (j - 1) * v * (v * j) = 2 * (v * v) * ((j - 1) * j) := by ac_rfl
      have t2 : (j - 1) * j = j * j - j := by rw [Int.sub_mul, Int.one_mul]
      rw [t1, t2, Int.mul_sub]
      have s1 : 2 * (v * v) * (j * j) = 2 * (v * v * (j * j)) := by ac_rfl
      have s2 : 2 * (v * v) * j = 2 * (v * v * j) := by ac_rfl
      rw [s1, s2]
    have a3 : v * v * (j - 1) * j = v * v * (j * j) - v * v * j := by
      have t1 : v * v * (j - 1) * j = (v * v) * ((j - 1) * j) := by ac_rfl
      have t2 : (j - 1) * j = j * j - j := by rw [Int.sub_mul, Int.one_mul]
      rw [t1, t2, Int.mul_sub]
    have a4 : v * (v - 1) * j = v * v * j - v * j := by
      rw [Int.mul_sub, Int.mul_one, Int.sub_mul]
    rw [a1, a2, a3, a4]; omega
  have h2 : v * v * ((v * j - (j - 1)) * (v * j - j)) = v * (v - 1) * j * ((v - 1) * (v * j) + v) := by
    have p1 : v * j - j = (v - 1) * j := by rw [Int.sub_mul, Int.one_mul]
    have p2 : v * j - (j - 1) = (v - 1) * j + 1 := by rw [Int.sub_mul, Int.one_mul]; omega
    have p3 : (v - 1) * (v * j) + v = v * ((v - 1) * j + 1) := by
      rw [Int.mul_add, Int.mul_one]; have t : (v - 1) * (v * j) = v * ((v - 1) * j) := by ac_rfl
      rw [t]
    rw [p1, p2, p3]; ac_rfl
  have h3a : 1 + (v - 1) * (v * j) + (v - 1) = (v - 1) * (v * j) + v := by omega
  have h4 : (v - 1) * j + (v - 1) * ((v - 1) * j + 1) + 1 = (v - 1) * (v * j) + v := by
    rw [Int.mul_add, Int.mul_one]
    have t : (v - 1) * j + (v - 1) * ((v - 1) * j) = (v - 1) * (v * j) := by
      have s : (v - 1) * ((v - 1) * j) = (v - 1) * (v * j - j) := by
        congr 1; rw [Int.sub_mul, Int.one_mul]
      rw [s, Int.mul_sub]; omega
    omega
  have h5 : v * ((j - 1) * ((v - 1) * j) + j * ((v - 1) * ((v - 1) * j + 1)) + v * j) =
      v * j * ((v - 1) * (v * j) + v) := by
    have hinner : (j - 1) * ((v - 1) * j) + j * ((v - 1) * ((v - 1) * j + 1)) + v * j =
        j * ((v - 1) * (v * j) + v) := by
      have a1 : (j - 1) * ((v - 1) * j) = j * ((v - 1) * j) - (v - 1) * j := by
        rw [Int.sub_mul, Int.one_mul]
      have a2 : j * ((v - 1) * ((v - 1) * j + 1)) = j * ((v - 1) * ((v - 1) * j)) + j * (v - 1) := by
        rw [Int.mul_add, Int.mul_one, Int.mul_add]
      have a3 : j * (v - 1) = (v - 1) * j := Int.mul_comm _ _
      have a4 : j * ((v - 1) * j) + j * ((v - 1) * ((v - 1) * j)) = j * ((v - 1) * (v * j)) := by
        rw [← Int.mul_add]
        congr 1
        have s : (v - 1) * ((v - 1) * j) = (v - 1) * (v * j - j) := by
          congr 1; rw [Int.sub_mul, Int.one_mul]
        rw [s, Int.mul_sub]; omega
      have a5 : j * ((v - 1) * (v * j) + v) = j * ((v - 1) * (v * j)) + v * j := by
        rw [Int.mul_add, Int.mul_comm j v]
      rw [a1, a2, a3, a5]; omega
    rw [hinner]; ac_rfl
  have h6 : v * v * ((j - 1) * (j - 2) * ((v - 1) * j) +
      j * (j - 1) * ((v - 1) * ((v - 1) * j + 1)) + v * j * (v * j - 1)) =
      v * j * (v * j - 1) * ((v - 1) * (v * j) + v) := by
    have hsub1 : (j - 1) * (j - 2) * ((v - 1) * j) + j * (j - 1) * ((v - 1) * ((v - 1) * j + 1)) =
        j * (j - 1) * (v - 1) * (v * j - 1) := by
      have a1 : (j - 1) * (j - 2) * ((v - 1) * j) = j * (j - 1) * (v - 1) * (j - 2) := by ac_rfl
      have a2 : j * (j - 1) * ((v - 1) * ((v - 1) * j + 1)) =
          j * (j - 1) * (v - 1) * ((v - 1) * j + 1) := by ac_rfl
      rw [a1, a2, ← Int.mul_add]
      congr 1
      have t : (v - 1) * j = v * j - j := by rw [Int.sub_mul, Int.one_mul]
      omega
    rw [hsub1]
    have hfac : v * v * (j * (j - 1) * (v - 1) * (v * j - 1) + v * j * (v * j - 1)) =
        v * j * (v * j - 1) * (v * ((j - 1) * (v - 1) + v)) := by
      have s1 : j * (j - 1) * (v - 1) * (v * j - 1) = j * (v * j - 1) * ((j - 1) * (v - 1)) := by ac_rfl
      have s2 : v * j * (v * j - 1) = j * (v * j - 1) * v := by ac_rfl
      rw [s1, s2, ← Int.mul_add]; ac_rfl
    rw [hfac]
    congr 1
    have hlast : v * ((j - 1) * (v - 1) + v) = (v - 1) * (v * j) + v := by
      have t1 : (j - 1) * (v - 1) + v = (v - 1) * j + 1 := by
        rw [Int.sub_mul, Int.one_mul, Int.mul_comm j (v - 1)]; omega
      rw [t1, Int.mul_add, Int.mul_one]
      have t2 : v * ((v - 1) * j) = (v - 1) * (v * j) := by ac_rfl
      rw [t2]
    exact hlast
  exact ⟨hpos, h1, h2, ⟨h3a, by omega⟩, h4, h5, h6⟩

/-- Theorem 6 (UNIVERSAL ODD BINARY HAMMING PARITY OSCILLATION `H(2j+1, 2)`):
    For EVERY `j >= 2` (`m = 2j + 1`, `k = j`), `c_B > 0`, `B* = 2j + 2 = m + 1 = Rao`,
    and the nonnegative 1-point primal `b_j = 2j + 1`, `b_{2j+1} = 1` satisfies `r = 0, 1, 2`! -/
theorem binary_hamming_odd_t2_equals_rao_all_j (j : Int) (hj : 2 ≤ j) :
    let m := 2 * j + 1
    let B := 2 * j + 2
    (0 < 2 * j ∧ 0 < 2 * j + 1) ∧
    (m * (m - 1) - 4 * j * m + 4 * j * (j + 1) = 2 * j) ∧
    (4 * ((m - j) * (m - (j + 1))) = (2 * j + 2) * (2 * j) ∧
     (2 * j + 1) + 1 = B ∧
     2 * (j * (2 * j + 1) + m) = m * B ∧
     4 * (j * (j - 1) * (2 * j + 1) + m * (m - 1)) = m * (m - 1) * B) := by
  dsimp only
  have h1 : (2 * j + 1) * (2 * j + 1 - 1) - 4 * j * (2 * j + 1) + 4 * j * (j + 1) = 2 * j := by
    have a1 : (2 * j + 1) * (2 * j + 1 - 1) = 4 * (j * j) + 2 * j := by
      have s : 2 * j + 1 - 1 = 2 * j := by omega
      rw [s, Int.add_mul, Int.one_mul]
      have t : 2 * j * (2 * j) = 4 * (j * j) := by
        have h4 : (4 : Int) = 2 * 2 := rfl; rw [h4]; ac_rfl
      rw [t]
    have a2 : 4 * j * (2 * j + 1) = 8 * (j * j) + 4 * j := by
      rw [Int.mul_add, Int.mul_one]
      have t : 4 * j * (2 * j) = 8 * (j * j) := by
        have h8 : (8 : Int) = 4 * 2 := rfl; rw [h8]; ac_rfl
      rw [t]
    have a3 : 4 * j * (j + 1) = 4 * (j * j) + 4 * j := by
      rw [Int.mul_add, Int.mul_one, Int.mul_assoc]
    rw [a1, a2, a3]; omega
  have h2 : 4 * ((2 * j + 1 - j) * (2 * j + 1 - (j + 1))) = (2 * j + 2) * (2 * j) := by
    have s1 : 2 * j + 1 - j = j + 1 := by omega
    have s2 : 2 * j + 1 - (j + 1) = j := by omega
    rw [s1, s2]
    have t1 : 2 * j + 2 = 2 * (j + 1) := by rw [Int.mul_add, Int.mul_one]
    rw [t1]
    have h4 : (4 : Int) = 2 * 2 := rfl; rw [h4]; ac_rfl
  have h4 : 2 * (j * (2 * j + 1) + (2 * j + 1)) = (2 * j + 1) * (2 * j + 2) := by
    have t1 : j * (2 * j + 1) + (2 * j + 1) = (j + 1) * (2 * j + 1) := by
      rw [Int.add_mul, Int.one_mul]
    have t2 : 2 * j + 2 = 2 * (j + 1) := by rw [Int.mul_add, Int.mul_one]
    rw [t1, t2]; ac_rfl
  have h5 : 4 * (j * (j - 1) * (2 * j + 1) + (2 * j + 1) * (2 * j + 1 - 1)) =
      (2 * j + 1) * (2 * j + 1 - 1) * (2 * j + 2) := by
    have s : 2 * j + 1 - 1 = 2 * j := by omega
    rw [s]
    have a1 : j * (j - 1) * (2 * j + 1) + (2 * j + 1) * (2 * j) = j * (2 * j + 1) * (j + 1) := by
      have p1 : j * (j - 1) * (2 * j + 1) = j * (2 * j + 1) * (j - 1) := by ac_rfl
      have p2 : (2 * j + 1) * (2 * j) = j * (2 * j + 1) * 2 := by ac_rfl
      rw [p1, p2, ← Int.mul_add]
      congr 1; omega
    have t2 : 2 * j + 2 = 2 * (j + 1) := by rw [Int.mul_add, Int.mul_one]
    rw [a1, t2]
    have h4 : (4 : Int) = 2 * 2 := rfl; rw [h4]; ac_rfl
  exact ⟨⟨by omega, by omega⟩, h1, h2, by omega, h4, h5⟩

/-- Theorem 7 (UNIVERSAL BALANCED JOHNSON EVEN FAMILY `J(4p, 2p)`, `p >= 2`):
    Exact closed form `B* = (p + 1)(4p - 1) / p = 2m + 3 - 2/m > 2m` (beating Fisher's bound `4p`
    by `3 - 1/p`), with `c_B > 0` and exact nonnegative 2-point primal `b_{p-1} = p`,
    `b_p = (p+1)(3p-1)/p`, `b_{2p} = 1` satisfying all `r = 0, 1, 2` Mendelsohn equations identically! -/
theorem johnson_half_even_t2_beats_fisher_all_p (p : Int) (hp : 2 ≤ p) :
    let m := 2 * p
    let cB_num := 2 * p * p
    let B_num := (p + 1) * (4 * p - 1)
    let bk_num := p * p
    let bk1_num := (p + 1) * (3 * p - 1)
    (0 < cB_num ∧ 0 ≤ bk_num ∧ 0 ≤ bk1_num) ∧
    (m * (m - 1) * (m - 1) - 2 * (p - 1) * m * (2 * m - 1) + 2 * (p - 1) * p * (2 * m - 1) = cB_num) ∧
    (2 * (2 * m - 1) * ((m - (p - 1)) * (m - p)) * p = cB_num * B_num) ∧
    (4 * p * p + (3 * p - 1) = B_num ∧ 4 * p * p < B_num) ∧
    (bk_num + bk1_num + p = B_num) ∧
    (2 * ((p - 1) * bk_num + p * bk1_num + m * p) = m * B_num) ∧
    (2 * (2 * m - 1) * ((p - 1) * (p - 2) * bk_num + p * (p - 1) * bk1_num + m * (m - 1) * p) =
      m * (m - 1) * (m - 1) * B_num) := by
  dsimp only
  have h1 : 2 * p * (2 * p - 1) * (2 * p - 1) - 2 * (p - 1) * (2 * p) * (2 * (2 * p) - 1) +
      2 * (p - 1) * p * (2 * (2 * p) - 1) = 2 * p * p := by
    have s4 : 2 * (2 * p) - 1 = 4 * p - 1 := by omega
    rw [s4]
    have hcomb : -(2 * (p - 1) * (2 * p) * (4 * p - 1)) + 2 * (p - 1) * p * (4 * p - 1) =
        -(2 * (p - 1) * p * (4 * p - 1)) := by
      have t : 2 * (p - 1) * (2 * p) * (4 * p - 1) = 2 * (2 * (p - 1) * p * (4 * p - 1)) := by ac_rfl
      rw [t]; omega
    have a1 : 2 * p * (2 * p - 1) * (2 * p - 1) = 2 * p * (4 * (p * p) - 4 * p + 1) := by
      rw [Int.mul_assoc]; congr 1
      rw [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
      have t : 2 * p * (2 * p) = 4 * (p * p) := by
        have h4 : (4 : Int) = 2 * 2 := rfl; rw [h4]; ac_rfl
      rw [t]; omega
    have a2 : 2 * (p - 1) * p * (4 * p - 1) = 2 * p * (4 * (p * p) - 5 * p + 1) := by
      have t : 2 * (p - 1) * p * (4 * p - 1) = 2 * p * ((p - 1) * (4 * p - 1)) := by ac_rfl
      rw [t]; congr 1
      rw [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
      have u : p * (4 * p) = 4 * (p * p) := by ac_rfl
      rw [u]; omega
    have hd : 2 * p * (4 * (p * p) - 4 * p + 1) - 2 * p * (4 * (p * p) - 5 * p + 1) = 2 * p * p := by
      rw [← Int.mul_sub]
      have u : 4 * (p * p) - 4 * p + 1 - (4 * (p * p) - 5 * p + 1) = p := by omega
      rw [u]
    have hre : 2 * p * (2 * p - 1) * (2 * p - 1) - 2 * (p - 1) * (2 * p) * (4 * p - 1) +
        2 * (p - 1) * p * (4 * p - 1) =
        2 * p * (2 * p - 1) * (2 * p - 1) - 2 * (p - 1) * p * (4 * p - 1) := by omega
    rw [hre, a1, a2, hd]
  have h2 : 2 * (2 * (2 * p) - 1) * ((2 * p - (p - 1)) * (2 * p - p)) * p =
      2 * p * p * ((p + 1) * (4 * p - 1)) := by
    have s1 : 2 * (2 * p) - 1 = 4 * p - 1 := by omega
    have s2 : 2 * p - (p - 1) = p + 1 := by omega
    have s3 : 2 * p - p = p := by omega
    rw [s1, s2, s3]; ac_rfl
  have h3a : 4 * p * p + (3 * p - 1) = (p + 1) * (4 * p - 1) := by
    rw [Int.add_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
    have u : p * (4 * p) = 4 * (p * p) := by ac_rfl
    rw [u, Int.mul_assoc]; omega
  have h4 : p * p + (p + 1) * (3 * p - 1) + p = (p + 1) * (4 * p - 1) := by
    rw [Int.add_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
    have u : p * (3 * p) = 3 * (p * p) := by ac_rfl
    rw [u, ← h3a, Int.mul_assoc]; omega
  have h5 : 2 * ((p - 1) * (p * p) + p * ((p + 1) * (3 * p - 1)) + 2 * p * p) =
      2 * p * ((p + 1) * (4 * p - 1)) := by
    have t1 : (p - 1) * (p * p) + p * ((p + 1) * (3 * p - 1)) + 2 * p * p =
        p * ((p - 1) * p + (p + 1) * (3 * p - 1) + 2 * p) := by
      rw [Int.mul_add, Int.mul_add]
      have a1 : (p - 1) * (p * p) = p * ((p - 1) * p) := by ac_rfl
      have a2 : 2 * p * p = p * (2 * p) := by ac_rfl
      rw [a1, a2]
    have t2 : (p - 1) * p + (p + 1) * (3 * p - 1) + 2 * p = (p + 1) * (4 * p - 1) := by
      have a1 : (p - 1) * p = p * p - p := by rw [Int.sub_mul, Int.one_mul]
      rw [a1, ← h4]; omega
    rw [t1, t2]; ac_rfl
  have h6 : 2 * (2 * (2 * p) - 1) * ((p - 1) * (p - 2) * (p * p) +
      p * (p - 1) * ((p + 1) * (3 * p - 1)) + 2 * p * (2 * p - 1) * p) =
      2 * p * (2 * p - 1) * (2 * p - 1) * ((p + 1) * (4 * p - 1)) := by
    have s4 : 2 * (2 * p) - 1 = 4 * p - 1 := by omega
    rw [s4]
    have t1 : (p - 1) * (p - 2) * (p * p) + p * (p - 1) * ((p + 1) * (3 * p - 1)) + 2 * p * (2 * p - 1) * p =
        p * (p * ((p - 1) * (p - 2) + 2 * (2 * p - 1)) + (p - 1) * ((p + 1) * (3 * p - 1))) := by
      have a1 : (p - 1) * (p - 2) * (p * p) = p * (p * ((p - 1) * (p - 2))) := by ac_rfl
      have a2 : 2 * p * (2 * p - 1) * p = p * (p * (2 * (2 * p - 1))) := by ac_rfl
      have a3 : p * (p - 1) * ((p + 1) * (3 * p - 1)) = p * ((p - 1) * ((p + 1) * (3 * p - 1))) := by ac_rfl
      rw [a1, a2, a3, ← Int.mul_add p, ← Int.mul_add p]
      congr 1
      rw [Int.add_right_comm, ← Int.mul_add p]
    have t2 : p * ((p - 1) * (p - 2) + 2 * (2 * p - 1)) + (p - 1) * ((p + 1) * (3 * p - 1)) =
        (2 * p - 1) * (2 * p - 1) * (p + 1) := by
      have b1 : (p - 1) * (p - 2) + 2 * (2 * p - 1) = p * p + p := by
        rw [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_sub, Int.mul_one]
        have u : p * 2 = 2 * p := Int.mul_comm _ _
        rw [u]; omega
      have b2 : p * (p * p + p) = p * p * (p + 1) := by
        rw [Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_assoc]
      have b3 : (p - 1) * ((p + 1) * (3 * p - 1)) = ((p - 1) * (3 * p - 1)) * (p + 1) := by ac_rfl
      have b4 : p * p + (p - 1) * (3 * p - 1) = (2 * p - 1) * (2 * p - 1) := by
        rw [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one, Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
        have u1 : p * (3 * p) = 3 * (p * p) := by ac_rfl
        have u2 : 2 * p * (2 * p) = 4 * (p * p) := by
          have h4 : (4 : Int) = 2 * 2 := rfl; rw [h4]; ac_rfl
        rw [u1, u2]; omega
      rw [b1, b2, b3, ← Int.add_mul, b4]
    rw [t1, t2]; ac_rfl
  have hpos : 0 < 2 * p * p ∧ 0 ≤ p * p ∧ 0 ≤ (p + 1) * (3 * p - 1) :=
    ⟨Int.mul_pos (by omega) (by omega), Int.mul_nonneg (by omega) (by omega),
     Int.mul_nonneg (by omega) (by omega)⟩
  exact ⟨hpos, h1, h2, ⟨h3a, by omega⟩, h4, h5, h6⟩

/-- Theorem 8 (UNIVERSAL BALANCED JOHNSON ODD FAMILY `J(4p+2, 2p+1)`, `p >= 1`, including `J(6, 3)`):
    Exact closed form `B* = (p + 1)(4p + 1) / p = 2m + 3 + 2/(m-1) > 2m` (beating Fisher's bound `4p + 2`
    by `3 + 1/p`), with `c_B > 0` and exact nonnegative 2-point primal `b_p = (2p+1)(3p+1)/(2p)`,
    `b_{p+1} = (2p+1)(p+1)/(2p)`, `b_{2p+1} = 1` satisfying `r = 0, 1, 2` identically! -/
theorem johnson_half_odd_t2_beats_fisher_all_p (p : Int) (hp : 1 ≤ p) :
    let m := 2 * p + 1
    let cB_num := 2 * p * p
    let B_num := (p + 1) * (4 * p + 1)
    let bk_num := (2 * p + 1) * (3 * p + 1)
    let bk1_num := (2 * p + 1) * (p + 1)
    (0 < cB_num ∧ 0 ≤ bk_num ∧ 0 ≤ bk1_num) ∧
    (m * (m - 1) * (m - 1) - 2 * p * m * (2 * m - 1) + 2 * p * (p + 1) * (2 * m - 1) = cB_num) ∧
    (2 * (2 * m - 1) * ((m - p) * (m - (p + 1))) * p = cB_num * B_num) ∧
    ((4 * p + 2) * p + (3 * p + 1) = B_num ∧ (4 * p + 2) * p < B_num) ∧
    (bk_num + bk1_num + 2 * p = 2 * B_num) ∧
    (2 * (p * bk_num + (p + 1) * bk1_num + 2 * p * m) = 2 * m * B_num) ∧
    (2 * (2 * m - 1) * (p * (p - 1) * bk_num + (p + 1) * p * bk1_num + 2 * p * m * (m - 1)) =
      2 * m * (m - 1) * (m - 1) * B_num) := by
  dsimp only
  have h1 : (2 * p + 1) * (2 * p + 1 - 1) * (2 * p + 1 - 1) -
      2 * p * (2 * p + 1) * (2 * (2 * p + 1) - 1) +
      2 * p * (p + 1) * (2 * (2 * p + 1) - 1) = 2 * p * p := by
    have s1 : 2 * p + 1 - 1 = 2 * p := by omega
    have s2 : 2 * (2 * p + 1) - 1 = 4 * p + 1 := by omega
    rw [s1, s2]
    have hcomb : -(2 * p * (2 * p + 1) * (4 * p + 1)) + 2 * p * (p + 1) * (4 * p + 1) =
        -(2 * p * p * (4 * p + 1)) := by
      have a1 : 2 * p * (2 * p + 1) * (4 * p + 1) = 2 * p * (4 * p + 1) * (2 * p + 1) := by ac_rfl
      have a2 : 2 * p * (p + 1) * (4 * p + 1) = 2 * p * (4 * p + 1) * (p + 1) := by ac_rfl
      have a3 : 2 * p * p * (4 * p + 1) = 2 * p * (4 * p + 1) * p := by ac_rfl
      rw [a1, a2, a3]
      have hd : 2 * p * (4 * p + 1) * (2 * p + 1) - 2 * p * (4 * p + 1) * (p + 1) =
          2 * p * (4 * p + 1) * p := by
        rw [← Int.mul_sub]; congr 1; omega
      omega
    have hre : (2 * p + 1) * (2 * p) * (2 * p) - 2 * p * (2 * p + 1) * (4 * p + 1) +
        2 * p * (p + 1) * (4 * p + 1) =
        (2 * p + 1) * (2 * p) * (2 * p) - 2 * p * p * (4 * p + 1) := by omega
    rw [hre]
    have a1 : (2 * p + 1) * (2 * p) * (2 * p) = 2 * p * (4 * (p * p) + 2 * p) := by
      have t : (2 * p + 1) * (2 * p) * (2 * p) = 2 * p * ((2 * p + 1) * (2 * p)) := by ac_rfl
      rw [t]; congr 1
      rw [Int.add_mul, Int.one_mul]
      have u : 2 * p * (2 * p) = 4 * (p * p) := by
        have h4 : (4 : Int) = 2 * 2 := rfl; rw [h4]; ac_rfl
      rw [u]
    have a2 : 2 * p * p * (4 * p + 1) = 2 * p * (4 * (p * p) + p) := by
      rw [Int.mul_assoc]; congr 1
      rw [Int.mul_add, Int.mul_one]
      have u : p * (4 * p) = 4 * (p * p) := by ac_rfl
      rw [u]
    rw [a1, a2, ← Int.mul_sub]
    have u : 4 * (p * p) + 2 * p - (4 * (p * p) + p) = p := by omega
    rw [u]
  have h2 : 2 * (2 * (2 * p + 1) - 1) * ((2 * p + 1 - p) * (2 * p + 1 - (p + 1))) * p =
      2 * p * p * ((p + 1) * (4 * p + 1)) := by
    have s1 : 2 * (2 * p + 1) - 1 = 4 * p + 1 := by omega
    have s2 : 2 * p + 1 - p = p + 1 := by omega
    have s3 : 2 * p + 1 - (p + 1) = p := by omega
    rw [s1, s2, s3]; ac_rfl
  have h3a : (4 * p + 2) * p + (3 * p + 1) = (p + 1) * (4 * p + 1) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    have u : p * (4 * p) = 4 * p * p := by ac_rfl
    rw [u]; omega
  have h4 : (2 * p + 1) * (3 * p + 1) + (2 * p + 1) * (p + 1) + 2 * p = 2 * ((p + 1) * (4 * p + 1)) := by
    rw [← Int.mul_add]
    have a1 : (2 * p + 1) * (3 * p + 1 + (p + 1)) = (2 * p + 1) * (4 * p + 2) := by congr 1; omega
    rw [a1, Int.add_mul, Int.mul_add, Int.one_mul]
    have u1 : 2 * p * (4 * p) = 8 * (p * p) := by
      have h8 : (8 : Int) = 2 * 4 := rfl; rw [h8]; ac_rfl
    have u2 : 2 * p * 2 = 4 * p := by omega
    have hr : 2 * ((p + 1) * (4 * p + 1)) = 8 * (p * p) + 10 * p + 2 := by
      have hp1 : (p + 1) * (4 * p + 1) = 4 * (p * p) + 5 * p + 1 := by
        rw [Int.add_mul, Int.mul_add p (4 * p) 1, Int.one_mul, Int.mul_one]
        have v : p * (4 * p) = 4 * (p * p) := by ac_rfl
        rw [v]; omega
      rw [hp1, Int.mul_add, Int.mul_add]; omega
    rw [u1, u2, hr]; omega
  have h5 : 2 * (p * ((2 * p + 1) * (3 * p + 1)) + (p + 1) * ((2 * p + 1) * (p + 1)) +
      2 * p * (2 * p + 1)) = 2 * (2 * p + 1) * ((p + 1) * (4 * p + 1)) := by
    have t1 : p * ((2 * p + 1) * (3 * p + 1)) + (p + 1) * ((2 * p + 1) * (p + 1)) + 2 * p * (2 * p + 1) =
        (2 * p + 1) * (p * (3 * p + 1) + (p + 1) * (p + 1) + 2 * p) := by
      have a1 : p * ((2 * p + 1) * (3 * p + 1)) = (2 * p + 1) * (p * (3 * p + 1)) := by ac_rfl
      have a2 : (p + 1) * ((2 * p + 1) * (p + 1)) = (2 * p + 1) * ((p + 1) * (p + 1)) := by ac_rfl
      have a3 : 2 * p * (2 * p + 1) = (2 * p + 1) * (2 * p) := Int.mul_comm _ _
      rw [a1, a2, a3, ← Int.mul_add, ← Int.mul_add]
    have t2 : p * (3 * p + 1) + (p + 1) * (p + 1) + 2 * p = (p + 1) * (4 * p + 1) := by
      rw [Int.mul_add, Int.mul_one, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
      have u1 : p * (3 * p) = 3 * (p * p) := by ac_rfl
      have hr : (p + 1) * (4 * p + 1) = 4 * (p * p) + 5 * p + 1 := by
        rw [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
        have v : p * (4 * p) = 4 * (p * p) := by ac_rfl
        rw [v]; omega
      rw [u1, hr]; omega
    rw [t1, t2]; ac_rfl
  have h6 : 2 * (2 * (2 * p + 1) - 1) * (p * (p - 1) * ((2 * p + 1) * (3 * p + 1)) +
      (p + 1) * p * ((2 * p + 1) * (p + 1)) + 2 * p * (2 * p + 1) * (2 * p + 1 - 1)) =
      2 * (2 * p + 1) * (2 * p + 1 - 1) * (2 * p + 1 - 1) * ((p + 1) * (4 * p + 1)) := by
    have s1 : 2 * p + 1 - 1 = 2 * p := by omega
    have s2 : 2 * (2 * p + 1) - 1 = 4 * p + 1 := by omega
    rw [s1, s2]
    have t1 : p * (p - 1) * ((2 * p + 1) * (3 * p + 1)) +
        (p + 1) * p * ((2 * p + 1) * (p + 1)) + 2 * p * (2 * p + 1) * (2 * p) =
        p * (2 * p + 1) * ((p - 1) * (3 * p + 1) + (p + 1) * (p + 1) + 4 * p) := by
      have a1 : p * (p - 1) * ((2 * p + 1) * (3 * p + 1)) =
          p * (2 * p + 1) * ((p - 1) * (3 * p + 1)) := by ac_rfl
      have a2 : (p + 1) * p * ((2 * p + 1) * (p + 1)) =
          p * (2 * p + 1) * ((p + 1) * (p + 1)) := by ac_rfl
      have a3 : 2 * p * (2 * p + 1) * (2 * p) = p * (2 * p + 1) * (4 * p) := by
        have h4' : (4 : Int) = 2 * 2 := rfl; rw [h4']; ac_rfl
      rw [a1, a2, a3, ← Int.mul_add, ← Int.mul_add]
    have t2 : (p - 1) * (3 * p + 1) + (p + 1) * (p + 1) + 4 * p = 4 * p * (p + 1) := by
      have a1 : (p - 1) * (3 * p + 1) = 3 * (p * p) - 2 * p - 1 := by
        rw [Int.sub_mul, Int.mul_add, Int.one_mul, Int.mul_one]
        have u : p * (3 * p) = 3 * (p * p) := by ac_rfl
        rw [u]; omega
      have a2 : (p + 1) * (p + 1) = p * p + 2 * p + 1 := by
        rw [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]; omega
      have a3 : 4 * p * (p + 1) = 4 * (p * p) + 4 * p := by
        rw [Int.mul_add, Int.mul_one, Int.mul_assoc]
      rw [a1, a2, a3]; omega
    rw [t1, t2]
    have h4' : (4 : Int) = 2 * 2 := rfl
    rw [h4']; ac_rfl
  have hpos : 0 < 2 * p * p ∧ 0 ≤ (2 * p + 1) * (3 * p + 1) ∧ 0 ≤ (2 * p + 1) * (p + 1) :=
    ⟨Int.mul_pos (by omega) (by omega), Int.mul_nonneg (by omega) (by omega),
     Int.mul_nonneg (by omega) (by omega)⟩
  exact ⟨hpos, h1, h2, ⟨h3a, by omega⟩, h4, h5, h6⟩

/-- Theorem 9 (GENUINE k = 0 PRIMAL-DUAL EQUIVALENCE WITH KIERMAIER-KLAWUHN COROLLARY 5):
    At `k = 0`, `[0]_q = 0` and `[1]_q = 1`:
    (1) `cB_num(0) = q*(q+1)*qBin2(q,m)*th2` and `c0_num(0) = th0 * [m]_q * ([m]_q - 1) = q*(q+1)*qBin2(q,m)*th0`,
        so `B_0* = th0 / th2` unconditionally;
    (2) The cleared 2-point primal `(b0_sc, b1_sc, bm_sc) = (th0 - th2 - [m]_q*(th1 - th2), [m]_q*(th1 - th2), th2)`
        (with total size `B_sc = th0`, representing `b_s = b_s_sc / th2`, `B = th0 / th2`) satisfies ALL THREE
        cleared `r = 0, 1, 2` combinatorial LP equations identically;
    (3) `0 ≤ b0_sc ↔ [m]_q * (th1 - th2) ≤ th0 - th2` (Kiermaier-Klawuhn Corollary 5)! -/
theorem corollary5_exact_threshold_equivalence (q th0 th1 th2 : Int) (m : Nat) :
    let nu1m := qNum q m
    let nu2m := qBin2 q m
    let cB0 := q * (q + 1) * nu2m * th2
    let c00 := th0 * (nu1m * (nu1m - 1))
    let b1_sc := nu1m * (th1 - th2)
    let b0_sc := th0 - th2 - b1_sc
    (c00 * th2 = cB0 * th0) ∧
    (b0_sc + b1_sc + th2 = th0) ∧
    (th0 * (0 * b0_sc + 1 * b1_sc + nu1m * th2) = nu1m * th1 * th0) ∧
    (th0 * (0 * b0_sc + 0 * b1_sc + nu2m * th2) = nu2m * th2 * th0) ∧
    ((0 ≤ b0_sc) ↔ (nu1m * (th1 - th2) ≤ th0 - th2)) := by
  dsimp only
  refine ⟨?_, by omega, ?_, ?_, ?_⟩
  · rw [← q_binomial_two_identity q m]; ac_rfl
  · rw [Int.zero_mul, Int.one_mul, Int.zero_add, Int.mul_sub]
    have hcan : qNum q m * th1 - qNum q m * th2 + qNum q m * th2 = qNum q m * th1 := by omega
    rw [hcan]; ac_rfl
  · rw [Int.zero_mul, Int.zero_mul, Int.zero_add, Int.zero_add]; ac_rfl
  · constructor
    · intro h; omega
    · intro h; omega

/-- Executable binomial coefficient over `Nat`. -/
def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

private def powNat (b : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => b * powNat b n

/-- Exact cleared verification of `t = 2` Hamming `H(m, v)` at adjacent pair `(k, k+1)`:
    computes `cB_num`, `c0_num`, verifies `B_num / B_den = c0 / cB > Rao`, computes exact
    cleared `b_k, b_{k+1} ≥ 0`, and checks ALL `r = 0..m` LP equalities (`r ≤ 2`) and
    higher-rank inequalities (`3 ≤ r ≤ m`)! -/
private def checkHammingT2Full (m v k B_num B_den bk_num bk1_num : Nat) : Bool :=
  -- cB = (m*(m-1) - 2*k*v*m + v*v*k*(k+1)) / v^2; c0 = (m - k)*(m - k - 1)
  if B_den == 0 || m < k + 1 then false
  else
    let pos1 := m * (m - 1) + v * v * k * (k + 1)
    let neg1 := 2 * k * v * m
    if pos1 ≤ neg1 then false
    else
      let cB_num := pos1 - neg1
      let c0_num := v * v * (m - k) * (m - (k + 1))
      let optEq := c0_num * B_den == cB_num * B_num
      let beatsRao := (1 + (v - 1) * m) * B_den < B_num
      let r0Ok := bk_num + bk1_num + B_den == B_num
      let allRanksOk := (List.range (m + 1)).all (fun r =>
        let vr := powNat v r
        let lhs := vr * (binomNat k r * bk_num + binomNat (k + 1) r * bk1_num + binomNat m r * B_den)
        let rhs := binomNat m r * B_num
        if r ≤ 2 then lhs == rhs else rhs ≤ lhs)
      optEq && beatsRao && r0Ok && allRanksOk

/-- Theorem 10 (FULL KERNEL LP DERIVATION FOR TERNARY NON-MULTIPLES `H(5,3)` & `H(8,3)`):
    Computes `c_B(k), c_0(k), B_k*, b_k, b_{k+1}` from first principles and certifies
    exact `r = 0,1,2` equalities, ALL higher-rank `3 ≤ r ≤ m` inequalities, and strict
    Rao beats for `H(5,3)` (`k=1, B*=27/2 > 11`), `H(6,3)` (`k=1, B*=15 > 13`),
    `H(8,3)` (`k=2, B*=135/7 > 17`), and `H(9,3)` (`k=2, B*=21 > 19`). -/
theorem ternary_hamming_H53_H83_exact_lp_cert :
    checkHammingT2Full 5 3 1 27 2 15 10 = true ∧
    checkHammingT2Full 6 3 1 15 1 4 10 = true ∧
    checkHammingT2Full 8 3 2 135 7 80 48 = true ∧
    checkHammingT2Full 9 3 2 21 1 6 14 = true := by
  decide

private def intLeBool (a b : Int) : Bool :=
  match b - a with
  | Int.ofNat _ => true
  | Int.negSucc _ => false

private def intEqBool (a b : Int) : Bool :=
  match a, b with
  | Int.ofNat m, Int.ofNat n => m == n
  | Int.negSucc m, Int.negSucc n => m == n
  | _, _ => false

private def listGetD {α : Type} (xs : List α) (i : Nat) (d : α) : α :=
  match xs, i with
  | [], _ => d
  | x :: _, 0 => x
  | _ :: rest, k + 1 => listGetD rest k d

private def krawtchoukBinary (m k i : Nat) : Int :=
  (List.range (k + 1)).foldl (fun acc j =>
    let term : Int := ((binomNat i j * binomNat (m - i) (k - j) : Nat) : Int)
    if j % 2 == 0 then acc + term else acc - term) 0

private def checkHammingExampleFull
    (m t scale : Nat) (aScaled : List Nat) (wScaled : List Nat)
    (ahatScaled : List Int) (yNum : List Int) (yDen : Int) (isDelsarte : Bool) : Bool :=
  let dimsOk := (0 < scale) && intLeBool 1 yDen &&
    (aScaled.length == m + 1) && (wScaled.length == m + 1) &&
    (ahatScaled.length == m + 1) && (yNum.length == m + 1)
  let a0Ok := listGetD aScaled 0 0 == scale
  let tot := aScaled.foldl (· + ·) 0
  let wAndLpOk := (List.range (m + 1)).all (fun r =>
    let wr := (List.range (m + 1)).foldl (fun acc i => acc + binomNat (m - i) r * listGetD aScaled i 0) 0
    let wMatch := wr == listGetD wScaled r 0
    let lhs := powNat 2 r * wr
    let rhs := binomNat m r * tot
    let lpOk := if r ≤ t then lhs == rhs else rhs ≤ lhs
    wMatch && lpOk)
  let ahatOk := (List.range (m + 1)).all (fun k =>
    let ak := (List.range (m + 1)).foldl (fun acc i =>
      acc + krawtchoukBinary m k i * ((listGetD aScaled i 0 : Nat) : Int)) 0
    intEqBool ak (listGetD ahatScaled k 0))
  let dualOk :=
    if isDelsarte then
      let delPrimal := (List.range (m + 1)).all (fun k =>
        if k == 0 then true
        else if k ≤ t then intEqBool (listGetD ahatScaled k 0) 0
        else intLeBool 0 (listGetD ahatScaled k 0))
      let ySign := (List.range (m + 1)).all (fun k =>
        if t < k then intLeBool 0 (listGetD yNum k 0) else true)
      let yFeas := (List.range m).all (fun idx =>
        let i := idx + 1
        let lhs := (List.range m).foldl (fun acc kidx =>
          let k := kidx + 1
          acc + listGetD yNum k 0 * krawtchoukBinary m k i) 0
        intLeBool lhs yDen)
      let dualObjNum := yDen - (List.range m).foldl (fun acc kidx =>
        let k := kidx + 1
        acc + listGetD yNum k 0 * krawtchoukBinary m k 0) 0
      delPrimal && ySign && yFeas && intEqBool (dualObjNum * (scale : Int)) ((tot : Int) * yDen)
    else
      let ySign := (List.range (m + 1)).all (fun r =>
        if t < r then intLeBool 0 (listGetD yNum r 0) else true)
      let pow2m : Int := (powNat 2 m : Int)
      let yFeas := (List.range m).all (fun idx =>
        let i := idx + 1
        let lhs := (List.range m).foldl (fun acc ridx =>
          let r := ridx + 1
          let scaleR : Int := (powNat 2 (m - r) : Int)
          let coeff : Int := ((powNat 2 r * binomNat (m - i) r : Nat) : Int) - ((binomNat m r : Nat) : Int)
          acc + listGetD yNum r 0 * (scaleR * coeff)) 0
        intLeBool lhs (yDen * pow2m))
      let dualObjNum := yDen * pow2m - (List.range m).foldl (fun acc ridx =>
        let r := ridx + 1
        let scaleR : Int := (powNat 2 (m - r) : Int)
        let coeff : Int := ((powNat 2 r * binomNat m r : Nat) : Int) - ((binomNat m r : Nat) : Int)
        acc + listGetD yNum r 0 * (scaleR * coeff)) 0
      ySign && yFeas && intEqBool (dualObjNum * (scale : Int)) ((tot : Int) * (yDen * pow2m))
  dimsOk && a0Ok && wAndLpOk && ahatOk && dualOk

/-- Theorem 11 (COMPLETE PRIMAL + KRAWTCHOUK + DUAL OPTIMALITY KERNEL AUDIT FOR ALL 3 STARRED HAMMING ROWS):
    Audits `OA(N,7,2,4)` comb (`B* = 36`, `ahat_7 = -20 < 0`), `OA(N,7,2,4)` Delsarte (`B* = 128/3`, `ahat >= 0`),
    and `OA(N,5,2,2)` comb (`B* = 6`, `ahat_5 = -4 < 0`) checking `a_0 = 1`, `a_i >= 0`, exact `w`,
    ALL `r = 0..m` LP constraints, ALL `k = 0..m` Krawtchouk dual entries, and exact rational dual LP
    optimality certificates proving `dual_obj == primal_obj`! -/
theorem paper_examples_exact_audit :
    checkHammingExampleFull 7 4 4
      [4, 0, 21, 70, 0, 42, 7, 0]
      [144, 504, 756, 630, 315, 105, 28, 4]
      [144, 0, 0, 0, 0, 336, 112, -80]
      [0, 40, -40, 36, -24, 0, 0, 0] 5 false = true ∧
    checkHammingExampleFull 7 4 3
      [3, 0, 27, 40, 25, 24, 9, 0]
      [128, 448, 672, 560, 280, 90, 21, 3]
      [128, 0, 0, 0, 0, 192, 64, 0]
      [0, -2, -2, -1, -1, 0, 0, 1] 3 true = true ∧
    checkHammingExampleFull 5 2 1
      [1, 0, 0, 5, 0, 0]
      [6, 15, 15, 10, 5, 1]
      [6, 0, 0, 20, 10, -4]
      [0, 4, -2, 0, 0, 0] 1 false = true := by
  decide

private theorem bernoulli_nat (v : Nat) (hv : 1 ≤ v) : ∀ j : Nat, 1 + j * (v - 1) ≤ powNat v j
  | 0 => by simp [powNat]
  | j + 1 => by
    have ih := bernoulli_nat v hv j
    change 1 + (j + 1) * (v - 1) ≤ v * powNat v j
    have hmul : v * (1 + j * (v - 1)) ≤ v * powNat v j := Nat.mul_le_mul_left v ih
    have hexp : v * (1 + j * (v - 1)) = v + v * (j * (v - 1)) := by rw [Nat.mul_add, Nat.mul_one]
    have h1 : (j + 1) * (v - 1) = j * (v - 1) + (v - 1) := by rw [Nat.add_mul, Nat.one_mul]
    have h2 : j * (v - 1) ≤ v * (j * (v - 1)) := by
      have := Nat.mul_le_mul_right (j * (v - 1)) hv
      rwa [Nat.one_mul] at this
    omega

/-- Theorem 12 (UNIVERSAL HIGHER-RANK EXPONENTIAL & BERNOULLI THRESHOLDS):
    Proves all exponential threshold inequalities used in the analytic Weierstrass higher-rank
    feasibility proofs for `H(vj, v)`, `H(2j+1, 2)`, and `J(2m, m)`:
    (1) Bernoulli: `1 + j*(v-1) ≤ v^j` for all `v ≥ 1, j ≥ 0`;
    (2) `r*(r+1) ≤ 2^r - 1` for all `r ≥ 5` (covering `H(2j,2)` & `H(2j+1,2)` for `r ≥ 5`);
    (3) `9*r*r + 3*r ≤ 4*(2^r - 1)` for all `r ≥ 7` (covering `J(2m,m)` both parities for `r ≥ 7`). -/
theorem higher_rank_weierstrass_threshold_lemmas (v j r : Nat) (hv : 1 ≤ v) :
    (1 + j * (v - 1) ≤ powNat v j) ∧
    (5 ≤ r → r * (r + 1) + 1 ≤ powNat 2 r) ∧
    (7 ≤ r → 9 * r * r + 3 * r + 4 ≤ 4 * powNat 2 r) := by
  refine ⟨bernoulli_nat v hv j, ?_, ?_⟩
  · intro hr
    have haux : ∀ t : Nat, (t + 5) * (t + 6) + 1 ≤ powNat 2 (t + 5) := by
      intro t
      induction t with
      | zero => decide
      | succ k ih =>
        have hpow : powNat 2 (k + 1 + 5) = 2 * powNat 2 (k + 5) := rfl
        rw [hpow]
        have hstep : (k + 1 + 5) * (k + 1 + 6) + 1 ≤ 2 * ((k + 5) * (k + 6) + 1) := by
          have e1 : (k + 1 + 5) * (k + 1 + 6) = (k + 5) * (k + 6) + (2 * k + 12) := by
            have a : k + 1 + 5 = (k + 5) + 1 := by omega
            have b : k + 1 + 6 = (k + 6) + 1 := by omega
            rw [a, b, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
            have hc : k + 6 = k + 5 + 1 := by omega
            rw [hc]; omega
          have e2 : 2 * k + 12 ≤ (k + 5) * (k + 6) := by
            have := Nat.mul_le_mul (show k + 5 ≥ k + 5 by omega) (show k + 6 ≥ 6 by omega)
            rw [Nat.add_mul] at this; omega
          omega
        omega
    have h := haux (r - 5)
    have heq : r - 5 + 5 = r := by omega
    have heq1 : r - 5 + 6 = r + 1 := by omega
    rw [heq, heq1] at h
    exact h
  · intro hr
    have haux : ∀ t : Nat, 9 * (t + 7) * (t + 7) + 3 * (t + 7) + 4 ≤ 4 * powNat 2 (t + 7) := by
      intro t
      induction t with
      | zero => decide
      | succ k ih =>
        have hpow : powNat 2 (k + 1 + 7) = 2 * powNat 2 (k + 7) := rfl
        rw [hpow]
        have hstep : 9 * (k + 1 + 7) * (k + 1 + 7) + 3 * (k + 1 + 7) + 4 ≤
            2 * (9 * (k + 7) * (k + 7) + 3 * (k + 7) + 4) := by
          have e1 : (k + 1 + 7) * (k + 1 + 7) = (k + 7) * (k + 7) + 2 * (k + 7) + 1 := by
            have a : k + 1 + 7 = (k + 7) + 1 := by omega
            rw [a, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
          have e2 : 9 * (k + 1 + 7) * (k + 1 + 7) = 9 * ((k + 1 + 7) * (k + 1 + 7)) := Nat.mul_assoc _ _ _
          have e3 : 9 * (k + 7) * (k + 7) = 9 * ((k + 7) * (k + 7)) := Nat.mul_assoc _ _ _
          have e4 : 2 * (k + 7) + 2 ≤ (k + 7) * (k + 7) := by
            have := Nat.mul_le_mul (show k + 7 ≥ k + 7 by omega) (show k + 7 ≥ 7 by omega)
            rw [Nat.add_mul] at this; omega
          rw [e2, e1, e3, Nat.mul_add, Nat.mul_add]; omega
        omega
    have h := haux (r - 7)
    have heq : r - 7 + 7 = r := by omega
    rw [heq] at h
    exact h

private def powInt (q : Int) : Nat → Int
  | 0 => 1
  | n + 1 => q * powInt q n

private theorem qNum_geom (q : Int) : ∀ n : Nat, (q - 1) * qNum q n + 1 = powInt q n
  | 0 => by simp [qNum, powInt]
  | n + 1 => by
    have ih := qNum_geom q n
    simp only [qNum, powInt]
    have h1 : (q - 1) * (q * qNum q n + 1) + 1 = q * ((q - 1) * qNum q n + 1) := by
      rw [Int.mul_add, Int.mul_one, Int.mul_add, Int.mul_one]
      have hcomm : (q - 1) * (q * qNum q n) = q * ((q - 1) * qNum q n) := by ac_rfl
      rw [hcomm]; omega
    rw [h1, ih]

private theorem qNum_add (q : Int) (a : Nat) :
    ∀ b : Nat, qNum q (a + b) = powInt q b * qNum q a + qNum q b
  | 0 => by simp [qNum, powInt]
  | b + 1 => by
    have ih := qNum_add q a b
    have hstep : a + (b + 1) = (a + b) + 1 := Nat.add_assoc a b 1
    rw [hstep]
    simp only [qNum, powInt]
    rw [ih, Int.mul_add]
    have hassoc : q * (powInt q b * qNum q a) = q * powInt q b * qNum q a := by ac_rfl
    rw [hassoc]; omega

private theorem int_le_mul_of_one_le (a x : Int) (ha : 1 ≤ a) (hx : 0 ≤ x) : x ≤ a * x := by
  have h : 0 ≤ (a - 1) * x := Int.mul_nonneg (by omega) hx
  rw [Int.sub_mul, Int.one_mul] at h
  omega

private theorem qNum_pos_of_pos (q : Int) (hq : 1 ≤ q) : ∀ n : Nat, 1 ≤ n → 1 ≤ qNum q n
  | 0, h => by omega
  | 1, _ => by change 1 ≤ q * 0 + 1; rw [Int.mul_zero]; omega
  | n + 2, _ => by
    have ih := qNum_pos_of_pos q hq (n + 1) (by omega)
    change 1 ≤ q * qNum q (n + 1) + 1
    have hm : qNum q (n + 1) ≤ q * qNum q (n + 1) := int_le_mul_of_one_le q _ hq (by omega)
    omega

private theorem qNum_ge_two (q : Int) (hq : 1 ≤ q) (n : Nat) (hn : 2 ≤ n) : 2 ≤ qNum q n := by
  cases n with
  | zero => omega
  | succ k =>
    have hk : 1 ≤ k := by omega
    have h1 := qNum_pos_of_pos q hq k hk
    change 2 ≤ q * qNum q k + 1
    have hm : qNum q k ≤ q * qNum q k := int_le_mul_of_one_le q _ hq (by omega)
    omega

/-- Theorem 13 (UNIVERSAL COROLLARY 5 COLLAPSE OF ALL SHORT `q`-JOHNSON SCHEMES, `q >= 2, v >= 2m`):
    For EVERY integer `q >= 2`, `m >= 2`, and `v >= 2*m`:
    (1) `[m]_q^2 < [v]_q`;
    (2) `[m]_q^2 * ([v-1]_q - [m-1]_q) < [v]_q * [v-1]_q - [m]_q * [m-1]_q` (which after
        multiplying by `[v-2 choose m-2]_q / ([m]_q * [m-1]_q) > 0` is the strict Kiermaier-Klawuhn
        Corollary 5 inequality `nu(1,m) * (theta(1) - theta(2)) < theta(0) - theta(2)`).
    Consequently, EVERY genuinely short `q`-Johnson scheme (`q >= 2, v >= 2m`) collapses strictly
    to the trivial index bound `B* = theta(0) / theta(2)` (`lambda >= 1`) at `t = 2`! -/
theorem short_qjohnson_corollary5_universal (q : Int) (v m : Nat)
    (hq : 2 ≤ q) (hm : 2 ≤ m) (hshort : 2 * m ≤ v) :
    (qNum q m * qNum q m < qNum q v) ∧
    (qNum q m * qNum q m * (qNum q (v - 1) - qNum q (m - 1)) <
      qNum q v * qNum q (v - 1) - qNum q m * qNum q (m - 1)) := by
  have hq1 : 1 ≤ q := by omega
  have hqm2 : 2 ≤ qNum q m := qNum_ge_two q hq1 m hm
  have hqm_pos : 0 < qNum q m := by omega
  have hqm1_pos : 1 ≤ qNum q (m - 1) := qNum_pos_of_pos q hq1 (m - 1) (by omega)
  have hqv1_pos : 1 ≤ qNum q (v - 1) := qNum_pos_of_pos q hq1 (v - 1) (by omega)
  have h2m : qNum q (m + m) = (powInt q m + 1) * qNum q m := by
    rw [qNum_add q m m, Int.add_mul, Int.one_mul]
  have hgeom := qNum_geom q m
  have hqm_le_pow : qNum q m ≤ (q - 1) * qNum q m :=
    int_le_mul_of_one_le (q - 1) (qNum q m) (by omega) (by omega)
  have hqm_lt : qNum q m < powInt q m + 1 := by omega
  have hsq_lt_2m : qNum q m * qNum q m < qNum q (m + m) := by
    rw [h2m]
    have hdiff : 0 < (powInt q m + 1 - qNum q m) * qNum q m :=
      Int.mul_pos (by omega) hqm_pos
    rw [Int.sub_mul] at hdiff
    omega
  have h2m_le_v : qNum q (m + m) ≤ qNum q v := qNum_mono q hq1 (by omega)
  have hpart1 : qNum q m * qNum q m < qNum q v := by omega
  have hpart2 : qNum q m * qNum q m * (qNum q (v - 1) - qNum q (m - 1)) <
      qNum q v * qNum q (v - 1) - qNum q m * qNum q (m - 1) := by
    have hident :
        (qNum q v * qNum q (v - 1) - qNum q m * qNum q (m - 1)) -
          qNum q m * qNum q m * (qNum q (v - 1) - qNum q (m - 1)) =
        (qNum q v - qNum q m * qNum q m) * qNum q (v - 1) +
          qNum q m * (qNum q m - 1) * qNum q (m - 1) := by
      rw [Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_one, Int.sub_mul]
      omega
    have ht1 : 0 < (qNum q v - qNum q m * qNum q m) * qNum q (v - 1) :=
      Int.mul_pos (by omega) (by omega)
    have ht2 : 0 ≤ qNum q m * (qNum q m - 1) * qNum q (m - 1) :=
      Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
    omega
  exact ⟨hpart1, hpart2⟩

end RegularSemilatticeDesignsT2LPComplete

-- Axiom audit across ALL 13 theorems (must show ZERO sorryAx and ZERO Classical.choice!)
#print axioms RegularSemilatticeDesignsT2LPComplete.q_adjacent_pair_poly_nonneg
#print axioms RegularSemilatticeDesignsT2LPComplete.q_adjacent_pair_basis_expansion
#print axioms RegularSemilatticeDesignsT2LPComplete.q_binomial_two_identity
#print axioms RegularSemilatticeDesignsT2LPComplete.combinatorial_lp_t2_dual_bound
#print axioms RegularSemilatticeDesignsT2LPComplete.v_ary_hamming_t2_beats_rao_all_v_j
#print axioms RegularSemilatticeDesignsT2LPComplete.binary_hamming_odd_t2_equals_rao_all_j
#print axioms RegularSemilatticeDesignsT2LPComplete.johnson_half_even_t2_beats_fisher_all_p
#print axioms RegularSemilatticeDesignsT2LPComplete.johnson_half_odd_t2_beats_fisher_all_p
#print axioms RegularSemilatticeDesignsT2LPComplete.corollary5_exact_threshold_equivalence
#print axioms RegularSemilatticeDesignsT2LPComplete.ternary_hamming_H53_H83_exact_lp_cert
#print axioms RegularSemilatticeDesignsT2LPComplete.paper_examples_exact_audit
#print axioms RegularSemilatticeDesignsT2LPComplete.higher_rank_weierstrass_threshold_lemmas
#print axioms RegularSemilatticeDesignsT2LPComplete.short_qjohnson_corollary5_universal

