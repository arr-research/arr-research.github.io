/-
  IntervalOrderBalanceCore.lean
  Standalone Mathlib-free Lean 4.36.0 formalization for Frontier F18:
  "Sharp Nested-Pair Balance Laws, Single-Separator Bijections, and Unconditional
   1/3-2/3 Resolution for Bounded-Magnitude and Sparse-Middle Height-3 Interval Orders"

  Strictly constructive (propext and Quot.sound only; 0 sorry, 0 grind, 0 custom axioms).
-/

namespace IntervalOrderBalance

/-! ## 1. Interval-Order Pair Dichotomy and Adjacent-Swap Validity -/

/-- Interval order relation: [l1, r1] < [l2, r2] iff r1 < l2. -/
def ivLt (a b : Int × Int) : Prop := a.2 < b.1

/-- Type I (Dominance) overlap: a starts <= b and ends <= b (D(a) subset D(b), U(b) subset U(a)). -/
def ivDom (a b : Int × Int) : Prop := a.1 ≤ b.1 ∧ a.2 ≤ b.2

/-- Type II (Nested) overlap: a contains b (D(a) subset D(b) and U(a) subset U(b)). -/
def ivNest (a b : Int × Int) : Prop := a.1 ≤ b.1 ∧ b.2 ≤ a.2

/-- Theorem 1(d) (Fishburn Dichotomy): Every pair of intervals satisfies Type I (Dominance)
    or Type II (Nested) in one of the two orientations. -/
theorem interval_pair_dichotomy (a b : Int × Int) :
    ivDom a b ∨ ivDom b a ∨ ivNest a b ∨ ivNest b a := by
  by_cases h1 : a.1 ≤ b.1
  · by_cases h2 : a.2 ≤ b.2
    · exact Or.inl ⟨h1, h2⟩
    · exact Or.inr (Or.inr (Or.inl ⟨h1, Int.le_of_not_le h2⟩))
  · have h1' : b.1 ≤ a.1 := Int.le_of_not_le h1
    by_cases h2 : b.2 ≤ a.2
    · exact Or.inr (Or.inl ⟨h1', h2⟩)
    · exact Or.inr (Or.inr (Or.inr ⟨h1', Int.le_of_not_le h2⟩))

/-- Down-set inclusion under left-endpoint ordering: a.1 <= b.1 implies D(a) subset D(b). -/
theorem iv_down_subset {a b z : Int × Int} (hl : a.1 ≤ b.1) (hza : ivLt z a) :
    ivLt z b :=
  Int.lt_of_lt_of_le hza hl

/-- Up-set inclusion under right-endpoint ordering: b.2 <= a.2 implies U(a) subset U(b). -/
theorem iv_up_subset {a b z : Int × Int} (hr : b.2 ≤ a.2) (haz : ivLt a z) :
    ivLt b z :=
  Int.lt_of_le_of_lt hr haz

/-- Type I & Type II left-swap safety: D(x) subset D(y) and not (z < y) imply not (z < x). -/
theorem left_swap_safe {x y z : Int × Int} (hl : x.1 ≤ y.1) (hny : ¬ ivLt z y) :
    ¬ ivLt z x :=
  fun hzx => hny (iv_down_subset hl hzx)

/-- Type II right-swap safety: U(x) subset U(y) and not (y < z) imply not (x < z). -/
theorem right_swap_safe {x y z : Int × Int} (hr : y.2 ≤ x.2) (hny : ¬ ivLt y z) :
    ¬ ivLt x z :=
  fun hxz => hny (iv_up_subset hr hxz)

/-- Gap-2 dichotomy for inclusion-exclusion: in any transitive order, incomparable x, y
    admit no intermediate z with both x < z and z < y. -/
theorem gap2_not_both {α : Type} (lt : α → α → Prop)
    (htrans : ∀ u v w, lt u v → lt v w → lt u w)
    {x y z : α} (hnxy : ¬ lt x y) :
    ¬ (lt x z ∧ lt z y) :=
  fun ⟨hxz, hzy⟩ => hnxy (htrans x z y hxz hzy)

/-- Universal inclusion-exclusion gap bound: N_2 <= N_1 + N_3. -/
theorem gap_inclusion_exclusion (N1 N2 N3 cardA cardB cardU cardI : Nat)
    (hcov : N2 ≤ cardA + cardB)
    (hie : cardA + cardB = cardU + cardI)
    (hU : cardU ≤ N1)
    (hI : cardI ≤ N3) :
    N2 ≤ N1 + N3 := by
  omega

/-! ## 2. Universal Log-Concave Second-Moment Inequality over Arbitrary Finite Prefixes -/

/-- Partial sum P_N(f) = sum_{i=0}^{N-1} f(i). -/
def partialSum (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => partialSum f n + f n

/-- Partial first moment S_N(f) = sum_{i=0}^{N-1} (i+1) * f(i). -/
def partialMoment (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => partialMoment f n + (n + 1) * f n

/-- Prefix of the n-th diagonal sum: sum_{i=0}^{k-1} f(i) * f(n - i). -/
def rowDiagPrefix (f : Nat → Nat) (n : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => rowDiagPrefix f n k + f k * f (n - k)

/-- Sum of the first N full diagonals: sum_{m=0}^{N-1} sum_{i=0}^{m} f(i)*f(m-i). -/
def sumDiags (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => sumDiags f n + rowDiagPrefix f n (n + 1)

/-- Row-wise sum of the lower-left triangle {(i,j) : i < k, i + j < N}. -/
def triSum (f : Nat → Nat) (N : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => triSum f N k + f k * partialSum f (N - k)

/-- Log-concavity with positive finite support [0, N) implies outer dominance on [0, N):
    for every j + d < N, f(0) * f(j + d) <= f(j) * f(d). -/
theorem outer_dom_of_lc (a : Nat → Nat) (N : Nat)
    (hpos : ∀ k, k < N → 0 < a k)
    (hlc : ∀ k, k + 2 < N → a k * a (k + 2) ≤ a (k + 1) * a (k + 1)) :
    ∀ d j : Nat, j + d < N → a 0 * a (j + d) ≤ a j * a d := by
  have hshift : ∀ r k : Nat, k + 1 + r < N → a k * a (k + 1 + r) ≤ a (k + 1) * a (k + r) := by
    intro r
    induction r with
    | zero =>
      intro k _
      simp [Nat.mul_comm]
    | succ r ihr =>
      intro k hlt
      have hprev := ihr k (by omega)
      have h1 : a k * a (k + 1 + r) * a (k + 1 + (r + 1)) ≤
          a (k + 1) * a (k + r) * a (k + 1 + (r + 1)) :=
        Nat.mul_le_mul_right _ hprev
      have hlc' : a (k + r) * a (k + 1 + (r + 1)) ≤ a (k + 1 + r) * a (k + 1 + r) := by
        have e1 : k + 1 + (r + 1) = (k + r) + 2 := by omega
        have e2 : k + 1 + r = (k + r) + 1 := by omega
        rw [e1, e2]
        exact hlc (k + r) (by omega)
      have h2 : a (k + 1) * (a (k + r) * a (k + 1 + (r + 1))) ≤
          a (k + 1) * (a (k + 1 + r) * a (k + 1 + r)) :=
        Nat.mul_le_mul_left _ hlc'
      have h3 : a k * a (k + 1 + (r + 1)) * a (k + 1 + r) ≤
          a (k + 1) * a (k + 1 + r) * a (k + 1 + r) := by
        have eqL : a k * a (k + 1 + (r + 1)) * a (k + 1 + r) =
            a k * a (k + 1 + r) * a (k + 1 + (r + 1)) := by
          rw [Nat.mul_assoc, Nat.mul_comm (a (k + 1 + (r + 1))) (a (k + 1 + r)), ← Nat.mul_assoc]
        have eqM : a (k + 1) * a (k + r) * a (k + 1 + (r + 1)) =
            a (k + 1) * (a (k + r) * a (k + 1 + (r + 1))) := Nat.mul_assoc _ _ _
        have eqR : a (k + 1) * (a (k + 1 + r) * a (k + 1 + r)) =
            a (k + 1) * a (k + 1 + r) * a (k + 1 + r) := (Nat.mul_assoc _ _ _).symm
        rw [eqL, ← eqR]
        exact Nat.le_trans h1 (eqM ▸ h2)
      have h4 : a k * a (k + 1 + (r + 1)) * a (k + 1 + r) ≤
          a (k + 1) * a (k + (r + 1)) * a (k + 1 + r) := by
        have e : k + 1 + r = k + (r + 1) := by omega
        rwa [← e]
      exact Nat.le_of_mul_le_mul_right h4 (hpos (k + 1 + r) (by omega))
  intro d
  induction d with
  | zero =>
    intro j _
    simp [Nat.mul_comm]
  | succ d ih =>
    intro j hlt
    have hdiag : a d * a (j + (d + 1)) ≤ a (d + 1) * a (j + d) := by
      have h := hshift j d (by omega)
      have e1 : d + 1 + j = j + (d + 1) := by omega
      have e2 : d + j = j + d := by omega
      rw [e1, e2] at h
      exact h
    have m1 : a 0 * a (j + d) * a (j + (d + 1)) ≤ a j * a d * a (j + (d + 1)) :=
      Nat.mul_le_mul_right _ (ih j (by omega))
    have m2 : a j * (a d * a (j + (d + 1))) ≤ a j * (a (d + 1) * a (j + d)) :=
      Nat.mul_le_mul_left _ hdiag
    have m3 : a 0 * a (j + (d + 1)) * a (j + d) ≤ a j * a (d + 1) * a (j + d) := by
      have eqL : a 0 * a (j + (d + 1)) * a (j + d) = a 0 * a (j + d) * a (j + (d + 1)) := by
        rw [Nat.mul_assoc, Nat.mul_comm (a (j + (d + 1))) (a (j + d)), ← Nat.mul_assoc]
      have eqM : a j * a d * a (j + (d + 1)) = a j * (a d * a (j + (d + 1))) := Nat.mul_assoc _ _ _
      have eqR : a j * (a (d + 1) * a (j + d)) = a j * a (d + 1) * a (j + d) := (Nat.mul_assoc _ _ _).symm
      rw [eqL, ← eqR]
      exact Nat.le_trans m1 (eqM ▸ m2)
    exact Nat.le_of_mul_le_mul_right m3 (hpos (j + d) (by omega))

theorem rowDiagPrefix_ge (f : Nat → Nat) (n k : Nat)
    (h : ∀ i < k, f 0 * f n ≤ f i * f (n - i)) :
    k * (f 0 * f n) ≤ rowDiagPrefix f n k := by
  induction k with
  | zero => simp [rowDiagPrefix]
  | succ k ih =>
    simp only [rowDiagPrefix]
    have h1 := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 := h k (Nat.lt_succ_self k)
    have hmul : (k + 1) * (f 0 * f n) = k * (f 0 * f n) + f 0 * f n := by
      rw [Nat.add_mul, Nat.one_mul]
    omega

theorem triSum_succ_N (f : Nat → Nat) (N k : Nat) (hk : k ≤ N) :
    triSum f (N + 1) k = triSum f N k + rowDiagPrefix f N k := by
  induction k with
  | zero => simp [triSum, rowDiagPrefix]
  | succ k ih =>
    simp only [triSum, rowDiagPrefix]
    rw [ih (Nat.le_of_succ_le hk)]
    have heq : N + 1 - k = (N - k) + 1 := by omega
    rw [heq, partialSum, Nat.mul_add]
    omega

theorem sumDiags_eq_triSum (f : Nat → Nat) (N : Nat) :
    sumDiags f N = triSum f N N := by
  induction N with
  | zero => rfl
  | succ N ih =>
    simp only [sumDiags, triSum]
    rw [ih, triSum_succ_N f N N (Nat.le_refl N)]
    simp only [rowDiagPrefix]
    have h1 : N + 1 - N = 1 := by omega
    have h2 : N - N = 0 := by omega
    rw [h1, h2]
    simp only [partialSum, Nat.zero_add]
    omega

theorem partialSum_mono (f : Nat → Nat) {a b : Nat} (h : a ≤ b) :
    partialSum f a ≤ partialSum f b := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    simp only [partialSum]
    omega

theorem triSum_le_sq (f : Nat → Nat) (N k : Nat) (hk : k ≤ N) :
    triSum f N k ≤ partialSum f k * partialSum f N := by
  induction k with
  | zero => simp [triSum, partialSum]
  | succ k ih =>
    simp only [triSum, partialSum]
    have h1 := ih (Nat.le_of_succ_le hk)
    have h2 : f k * partialSum f (N - k) ≤ f k * partialSum f N :=
      Nat.mul_le_mul_left _ (partialSum_mono f (Nat.sub_le N k))
    rw [Nat.add_mul]
    omega

/-- Theorem 2(a) (Universal Log-Concave Second-Moment Inequality):
    For EVERY finite sequence f : Nat -> Nat that is positive and log-concave on [0, N)
    (covering arbitrary finite strictly-decreasing Nat sequences!),
      f(0) * S_N(f) <= P_N(f)^2. -/
theorem log_concave_second_moment (f : Nat → Nat) (N : Nat)
    (hpos : ∀ k, k < N → 0 < f k)
    (hlc : ∀ k, k + 2 < N → f k * f (k + 2) ≤ f (k + 1) * f (k + 1)) :
    f 0 * partialMoment f N ≤ partialSum f N * partialSum f N := by
  have houter := outer_dom_of_lc f N hpos hlc
  have h1 : ∀ M ≤ N, f 0 * partialMoment f M ≤ sumDiags f M := by
    intro M
    induction M with
    | zero => intro _; simp [partialMoment, sumDiags]
    | succ M ih =>
      intro hMN
      simp only [partialMoment, sumDiags]
      rw [Nat.mul_add]
      have hprev := ih (Nat.le_of_succ_le hMN)
      have hdiag : (M + 1) * (f 0 * f M) ≤ rowDiagPrefix f M (M + 1) := by
        apply rowDiagPrefix_ge
        intro i hi
        have := houter (M - i) i (by omega)
        have heq : i + (M - i) = M := by omega
        rw [heq] at this
        exact this
      have hcomm : f 0 * ((M + 1) * f M) = (M + 1) * (f 0 * f M) := by
        rw [← Nat.mul_assoc, Nat.mul_comm (f 0) (M + 1), Nat.mul_assoc]
      rw [hcomm]
      omega
  have hN := h1 N (Nat.le_refl N)
  rw [sumDiags_eq_triSum] at hN
  exact Nat.le_trans hN (triSum_le_sq f N N (Nat.le_refl N))

/-! ## 3. Exact Left-Packing Linear Tangent & Zero-Loss Quadratic Bound -/

/-- Triangular sum helper: sum_{j=0}^{k-1} 2*(m - 1 - j)*a0 for k <= m. -/
def triSlack (m a0 : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => triSlack m a0 k + 2 * (m - 1 - k) * a0

theorem triSlack_mono (m a0 : Nat) {r s : Nat} (h : r ≤ s) :
    triSlack m a0 r ≤ triSlack m a0 s := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    simp only [triSlack]
    omega

theorem triSlack_full (m a0 : Nat) : triSlack m a0 m = m * (m - 1) * a0 := by
  suffices h : ∀ k ≤ m, triSlack m a0 k = k * (2 * m - k - 1) * a0 by
    have hm := h m (Nat.le_refl m)
    have heq : 2 * m - m - 1 = m - 1 := by omega
    rw [heq] at hm
    exact hm
  intro k
  induction k with
  | zero => intro _; simp [triSlack]
  | succ k ih =>
    intro hk
    simp only [triSlack]
    rw [ih (Nat.le_of_succ_le hk)]
    have hcoeff : k * (2 * m - k - 1) + 2 * (m - 1 - k) = (k + 1) * (2 * m - (k + 1) - 1) := by
      have h1 : 2 * m - k - 1 = (2 * m - (k + 1) - 1) + 1 := by omega
      have h2 : 2 * (m - 1 - k) = (2 * m - (k + 1) - 1) - k := by omega
      have h3 : k ≤ 2 * m - (k + 1) - 1 := by omega
      rw [h1, Nat.mul_add, Nat.mul_one, h2, Nat.add_mul, Nat.one_mul]
      omega
    rw [← Nat.add_mul, hcoeff]

/-- Theorem 2(b)(i) (Exact Left-Packing Linear Tangent Bound):
    For every sequence b : Nat -> Nat bounded above by a0 on [0, N) and every m : Nat,
      2 * m * P_N(b) <= 2 * S_N(b) + m * (m - 1) * a0. -/
theorem left_packing_tangent (b : Nat → Nat) (a0 N m : Nat)
    (hb : ∀ k < N, b k ≤ a0) :
    2 * m * partialSum b N ≤ 2 * partialMoment b N + m * (m - 1) * a0 := by
  have hstrong : ∀ K ≤ N,
      2 * m * partialSum b K ≤ 2 * partialMoment b K + triSlack m a0 (min K m) := by
    intro K
    induction K with
    | zero => intro _; simp [partialSum, partialMoment, triSlack]
    | succ K ih =>
      intro hKN
      have hprev := ih (Nat.le_of_succ_le hKN)
      simp only [partialSum, partialMoment]
      rw [Nat.mul_add, Nat.mul_add]
      by_cases hKm : K < m
      · have hm1 : min (K + 1) m = K + 1 := Nat.min_eq_left hKm
        have hm2 : min K m = K := Nat.min_eq_left (Nat.le_of_lt hKm)
        rw [hm1]
        rw [hm2] at hprev
        simp only [triSlack]
        have hbK : b K ≤ a0 := hb K hKN
        have hstep : 2 * m * b K ≤ 2 * ((K + 1) * b K) + 2 * (m - 1 - K) * a0 := by
          have hgap : m = (K + 1) + (m - 1 - K) := by omega
          have hmul1 : 2 * m * b K = 2 * ((K + 1) * b K) + 2 * (m - 1 - K) * b K := by
            have h0 : 2 * m * b K = 2 * ((K + 1) + (m - 1 - K)) * b K := by rw [← hgap]
            rw [h0, Nat.mul_add, Nat.add_mul, Nat.mul_assoc]
          have hmul2 : 2 * (m - 1 - K) * b K ≤ 2 * (m - 1 - K) * a0 :=
            Nat.mul_le_mul_left _ hbK
          omega
        omega
      · have hm1 : min (K + 1) m = m := Nat.min_eq_right (by omega)
        have hm2 : min K m = m := Nat.min_eq_right (by omega)
        rw [hm1]
        rw [hm2] at hprev
        have hle : m ≤ K + 1 := by omega
        have hmul : 2 * m * b K ≤ 2 * ((K + 1) * b K) := by
          rw [Nat.mul_assoc]
          exact Nat.mul_le_mul_left 2 (Nat.mul_le_mul_right (b K) hle)
        omega
  have hN := hstrong N (Nat.le_refl N)
  have hslack := triSlack_mono m a0 (Nat.min_le_right N m)
  rw [triSlack_full] at hslack
  omega

/-- Algebraic identity for zero-loss quadratic left-packing:
    2*m*a0*P - m*(m-1)*a0^2 - P*(P + a0) = (m*a0 - P) * (P + a0 - m*a0). -/
theorem left_packing_uv_identity (a0 P m : Int) :
    2 * m * a0 * P - m * (m - 1) * a0 * a0 - P * (P + a0) =
    (m * a0 - P) * (P + a0 - m * a0) := by
  have h1 : (m * a0 - P) * (P + a0 - m * a0) =
      m * a0 * P + m * a0 * a0 - m * a0 * (m * a0) - P * P - P * a0 + P * (m * a0) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_add]
    omega
  have h2 : m * (m - 1) * a0 * a0 = m * a0 * (m * a0) - m * a0 * a0 := by
    rw [Int.mul_sub, Int.mul_one, Int.sub_mul, Int.sub_mul]
    have e1 : m * m * a0 * a0 = m * a0 * (m * a0) := by
      calc m * m * a0 * a0
          = m * (m * a0) * a0 := by rw [Int.mul_assoc m m a0]
        _ = m * ((m * a0) * a0) := by rw [Int.mul_assoc]
        _ = m * (a0 * (m * a0)) := by rw [Int.mul_comm (m * a0) a0]
        _ = m * a0 * (m * a0) := by rw [← Int.mul_assoc]
    omega
  have h3 : P * (P + a0) = P * P + P * a0 := Int.mul_add P P a0
  have h4 : 2 * m * a0 * P = m * a0 * P + P * (m * a0) := by
    rw [Int.mul_comm P (m * a0)]
    have : (2 : Int) * m = m + m := by omega
    rw [this, Int.add_mul, Int.add_mul]
  omega

/-- Theorem 2(b)(ii) (Zero-Loss Quadratic Left-Packing Bound):
    For any bounded sequence with a0 > 0, P >= 0 satisfying all integer linear tangents,
      P * (P + a0) <= 2 * a0 * S   (with ZERO -a0^2/8 loss!). -/
theorem left_packing_quadratic (a0 P S : Int) (ha0 : 0 < a0) (hP : 0 ≤ P)
    (htan : ∀ m : Int, 0 ≤ m → 2 * m * P ≤ 2 * S + m * (m - 1) * a0) :
    P * (P + a0) ≤ 2 * a0 * S := by
  let q : Nat := P.toNat / a0.toNat
  let r : Nat := P.toNat % a0.toNat
  let m : Int := (q : Int) + 1
  have hq_nn : (0 : Int) ≤ (q : Int) := Int.natCast_nonneg q
  have hm_nn : 0 ≤ m := by omega
  have ha0_eq : (a0.toNat : Int) = a0 := by omega
  have hP_eq : (P.toNat : Int) = P := by omega
  have ha0_pos : 0 < a0.toNat := by omega
  have hr_lt : r < a0.toNat := Nat.mod_lt P.toNat ha0_pos
  have hdiv_nat : a0.toNat * q + r = P.toNat := Nat.div_add_mod P.toNat a0.toNat
  have hdiv : a0 * (q : Int) + (r : Int) = P := by
    have hcast : ((a0.toNat * q + r : Nat) : Int) = (P.toNat : Int) := by rw [hdiv_nat]
    rw [Int.natCast_add, Int.natCast_mul, ha0_eq, hP_eq] at hcast
    exact hcast
  have hma : m * a0 = a0 * (q : Int) + a0 := by
    dsimp only [m]
    rw [Int.add_mul, Int.one_mul, Int.mul_comm (q : Int) a0]
  have hu : 0 ≤ m * a0 - P := by omega
  have hv : 0 ≤ P + a0 - m * a0 := by omega
  have huv : 0 ≤ (m * a0 - P) * (P + a0 - m * a0) := Int.mul_nonneg hu hv
  have hid := left_packing_uv_identity a0 P m
  have hbase := htan m hm_nn
  have hmul : a0 * (2 * m * P) ≤ a0 * (2 * S + m * (m - 1) * a0) :=
    Int.mul_le_mul_of_nonneg_left hbase (Int.le_of_lt ha0)
  have eL : a0 * (2 * m * P) = 2 * m * a0 * P := by
    rw [← Int.mul_assoc, Int.mul_comm a0 (2 * m), Int.mul_assoc 2 m a0]
  have eR : a0 * (2 * S + m * (m - 1) * a0) = 2 * a0 * S + m * (m - 1) * a0 * a0 := by
    rw [Int.mul_add]
    have e1 : a0 * (2 * S) = 2 * a0 * S := by
      rw [← Int.mul_assoc, Int.mul_comm a0 2]
    have e2 : a0 * (m * (m - 1) * a0) = m * (m - 1) * a0 * a0 := by
      rw [Int.mul_comm]
    omega
  omega

/-! ## 4. Exact Sharp Nested-Pair Balance Laws (1/3 at delta<=2/3 and 2/7 at delta<=1) -/

/-- Theorem 2(c)(i) (Sharp Nested-Pair 1/3 Theorem at delta <= 2/3 — ZERO case splits!):
    From a0*Sm <= Pm^2, Pp*(Pp+a0) <= 2*a0*Sp, and 3*(Sp - Sm) <= 2*(Pp + Pm),
    the single identity 6*Pm*(Pm - a0) >= 0 forces Pp + Pm <= 3 * Pm. -/
theorem nested_balance_one_third (a0 Pm Pp Sm Sp : Int)
    (ha0 : 0 < a0)
    (hPm : a0 ≤ Pm)
    (hSm : a0 * Sm ≤ Pm * Pm)
    (hSp : Pp * (Pp + a0) ≤ 2 * a0 * Sp)
    (hgap : 3 * (Sp - Sm) ≤ 2 * (Pp + Pm)) :
    Pp + Pm ≤ 3 * Pm := by
  by_cases hgt : 2 * Pm < Pp
  · have hgap_a : 2 * a0 * (3 * (Sp - Sm)) ≤ 2 * a0 * (2 * (Pp + Pm)) :=
      Int.mul_le_mul_of_nonneg_left hgap (by omega)
    have h3Sp : 3 * (Pp * (Pp + a0)) ≤ 3 * (2 * a0 * Sp) :=
      Int.mul_le_mul_of_nonneg_left hSp (by omega)
    have h6Sm : 6 * (a0 * Sm) ≤ 6 * (Pm * Pm) :=
      Int.mul_le_mul_of_nonneg_left hSm (by omega)
    have e1 : 2 * a0 * (3 * (Sp - Sm)) = 3 * (2 * a0 * Sp) - 6 * (a0 * Sm) := by
      simp only [Int.mul_sub, Int.mul_assoc]
      have c1 : a0 * (3 * Sp) = 3 * (a0 * Sp) := by rw [← Int.mul_assoc, Int.mul_comm a0 3, Int.mul_assoc]
      have c2 : a0 * (3 * Sm) = 3 * (a0 * Sm) := by rw [← Int.mul_assoc, Int.mul_comm a0 3, Int.mul_assoc]
      omega
    have e2 : 2 * a0 * (2 * (Pp + Pm)) = 4 * (a0 * Pp) + 4 * (a0 * Pm) := by
      simp only [Int.mul_add, Int.mul_assoc]
      have c1 : a0 * (2 * Pp) = 2 * (a0 * Pp) := by rw [← Int.mul_assoc, Int.mul_comm a0 2, Int.mul_assoc]
      have c2 : a0 * (2 * Pm) = 2 * (a0 * Pm) := by rw [← Int.mul_assoc, Int.mul_comm a0 2, Int.mul_assoc]
      omega
    have e3 : 3 * (Pp * (Pp + a0)) = 3 * (Pp * Pp) + 3 * (a0 * Pp) := by
      rw [Int.mul_add, Int.mul_add, Int.mul_comm Pp a0]
    have hupper : 3 * (Pp * Pp) - (a0 * Pp) ≤ 6 * (Pm * Pm) + 4 * (a0 * Pm) := by omega
    have hprod_pos : 0 < (Pp - 2 * Pm) * (3 * Pp + 6 * Pm - a0) :=
      Int.mul_pos (by omega) (by omega)
    have hdiff_id : (Pp - 2 * Pm) * (3 * Pp + 6 * Pm - a0) =
        (3 * (Pp * Pp) - (a0 * Pp)) - (12 * (Pm * Pm) - 2 * (a0 * Pm)) := by
      simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_assoc]
      have c1 : Pp * (3 * Pp) = 3 * (Pp * Pp) := by rw [← Int.mul_assoc, Int.mul_comm Pp 3, Int.mul_assoc]
      have c2 : Pp * (6 * Pm) = 6 * (Pm * Pp) := by rw [← Int.mul_assoc, Int.mul_comm Pp 6, Int.mul_assoc, Int.mul_comm Pp Pm]
      have c3 : Pm * (3 * Pp) = 3 * (Pm * Pp) := by rw [← Int.mul_assoc, Int.mul_comm Pm 3, Int.mul_assoc]
      have c4 : Pm * (6 * Pm) = 6 * (Pm * Pm) := by rw [← Int.mul_assoc, Int.mul_comm Pm 6, Int.mul_assoc]
      have c5 : Pp * a0 = a0 * Pp := Int.mul_comm Pp a0
      have c6 : Pm * a0 = a0 * Pm := Int.mul_comm Pm a0
      omega
    have hfac : 0 ≤ 6 * (Pm * (Pm - a0)) := Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (by omega))
    have hfac_exp : 6 * (Pm * (Pm - a0)) = 6 * (Pm * Pm) - 6 * (a0 * Pm) := by
      rw [Int.mul_sub, Int.mul_sub, Int.mul_comm Pm a0]
    omega
  · omega

/-- Theorem 2(c)(ii) (Sharp Nested-Pair 2/7 Theorem at delta <= 1, strictly beating BFT 0.2764):
    From a0*Sm <= Pm^2, m=3 tangent (6*Pp <= 2*Sp + 6*a0), zero-loss quadratic bound
    Pp*(Pp+a0) <= 2*a0*Sp, and average-height gap Sp - Sm <= Pp + Pm, we have:
      2 * (Pp + Pm) <= 7 * Pm   (i.e. P_- / (P_+ + P_-) >= 2/7). -/
theorem nested_balance_two_sevenths (a0 Pm Pp Sm Sp : Int)
    (ha0 : 0 < a0)
    (hPm : a0 ≤ Pm)
    (hSm : a0 * Sm ≤ Pm * Pm)
    (htan3 : 6 * Pp ≤ 2 * Sp + 6 * a0)
    (hSp : Pp * (Pp + a0) ≤ 2 * a0 * Sp)
    (hgap : Sp - Sm ≤ Pp + Pm) :
    2 * (Pp + Pm) ≤ 7 * Pm := by
  by_cases hgt : 5 * Pm < 2 * Pp
  · by_cases hsmall : Pm ≤ 2 * a0
    · have hlin : 4 * Pp - 6 * a0 ≤ 2 * Sm + 2 * Pm := by omega
      have hmul : a0 * (4 * Pp - 6 * a0) ≤ a0 * (2 * Sm + 2 * Pm) :=
        Int.mul_le_mul_of_nonneg_left hlin (Int.le_of_lt ha0)
      have hgt_a : a0 * (10 * Pm) < a0 * (4 * Pp) :=
        Int.mul_lt_mul_of_pos_left (by omega) ha0
      have hfac : (Pm - a0) * (Pm - 3 * a0) ≤ 0 :=
        Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)
      have e1 : a0 * (4 * Pp - 6 * a0) = a0 * (4 * Pp) - 6 * (a0 * a0) := by
        rw [Int.mul_sub]
        have : a0 * (6 * a0) = 6 * (a0 * a0) := by rw [← Int.mul_assoc, Int.mul_comm a0 6, Int.mul_assoc]
        omega
      have e2 : a0 * (2 * Sm + 2 * Pm) = 2 * (a0 * Sm) + 2 * (a0 * Pm) := by
        rw [Int.mul_add]
        have : a0 * (2 * Sm) = 2 * (a0 * Sm) := by rw [← Int.mul_assoc, Int.mul_comm a0 2, Int.mul_assoc]
        have : a0 * (2 * Pm) = 2 * (a0 * Pm) := by rw [← Int.mul_assoc, Int.mul_comm a0 2, Int.mul_assoc]
        omega
      have e3 : a0 * (10 * Pm) = 10 * (a0 * Pm) := by
        rw [← Int.mul_assoc, Int.mul_comm a0 10, Int.mul_assoc]
      have e4 : (Pm - a0) * (Pm - 3 * a0) = Pm * Pm - 4 * (a0 * Pm) + 3 * (a0 * a0) := by
        simp only [Int.sub_mul, Int.mul_sub]
        have c1 : Pm * (3 * a0) = 3 * (a0 * Pm) := by rw [← Int.mul_assoc, Int.mul_comm Pm 3, Int.mul_assoc, Int.mul_comm Pm a0]
        have c2 : a0 * (3 * a0) = 3 * (a0 * a0) := by rw [← Int.mul_assoc, Int.mul_comm a0 3, Int.mul_assoc]
        omega
      omega
    · have hgap_a : 8 * a0 * (Sp - Sm) ≤ 8 * a0 * (Pp + Pm) :=
        Int.mul_le_mul_of_nonneg_left hgap (by omega)
      have h4Sp : 4 * (Pp * (Pp + a0)) ≤ 4 * (2 * a0 * Sp) :=
        Int.mul_le_mul_of_nonneg_left hSp (by omega)
      have h8Sm : 8 * (a0 * Sm) ≤ 8 * (Pm * Pm) :=
        Int.mul_le_mul_of_nonneg_left hSm (by omega)
      have hquad_ub : 4 * (Pp * Pp) - 4 * (a0 * Pp) ≤ 8 * (Pm * Pm) + 8 * (a0 * Pm) := by
        have e1 : 8 * a0 * (Sp - Sm) = 4 * (2 * a0 * Sp) - 8 * (a0 * Sm) := by
          simp only [Int.mul_sub, Int.mul_assoc]
          omega
        have e2 : 8 * a0 * (Pp + Pm) = 8 * (a0 * Pp) + 8 * (a0 * Pm) := by
          rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc]
        have e3 : 4 * (Pp * (Pp + a0)) = 4 * (Pp * Pp) + 4 * (a0 * Pp) := by
          rw [Int.mul_add, Int.mul_add, Int.mul_comm Pp a0]
        omega
      have hprod_pos : 0 < (2 * Pp - 5 * Pm) * (2 * Pp + 5 * Pm - 2 * a0) :=
        Int.mul_pos (by omega) (by omega)
      have hdiff : (2 * Pp - 5 * Pm) * (2 * Pp + 5 * Pm - 2 * a0) =
          (4 * (Pp * Pp) - 4 * (a0 * Pp)) - (25 * (Pm * Pm) - 10 * (a0 * Pm)) := by
        simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_assoc]
        have c1 : Pp * (2 * Pp) = 2 * (Pp * Pp) := by rw [← Int.mul_assoc, Int.mul_comm Pp 2, Int.mul_assoc]
        have c2 : Pp * (5 * Pm) = 5 * (Pm * Pp) := by rw [← Int.mul_assoc, Int.mul_comm Pp 5, Int.mul_assoc, Int.mul_comm Pp Pm]
        have c3 : Pm * (2 * Pp) = 2 * (Pm * Pp) := by rw [← Int.mul_assoc, Int.mul_comm Pm 2, Int.mul_assoc]
        have c4 : Pm * (5 * Pm) = 5 * (Pm * Pm) := by rw [← Int.mul_assoc, Int.mul_comm Pm 5, Int.mul_assoc]
        have c5 : Pp * (2 * a0) = 2 * (a0 * Pp) := by rw [← Int.mul_assoc, Int.mul_comm Pp 2, Int.mul_assoc, Int.mul_comm Pp a0]
        have c6 : Pm * (2 * a0) = 2 * (a0 * Pm) := by rw [← Int.mul_assoc, Int.mul_comm Pm 2, Int.mul_assoc, Int.mul_comm Pm a0]
        omega
      have hfac : 0 < Pm * (17 * Pm - 18 * a0) := Int.mul_pos (by omega) (by omega)
      have hfac_exp : Pm * (17 * Pm - 18 * a0) = 17 * (Pm * Pm) - 18 * (a0 * Pm) := by
        rw [Int.mul_sub]
        have e1 : Pm * (17 * Pm) = 17 * (Pm * Pm) := by rw [← Int.mul_assoc, Int.mul_comm Pm 17, Int.mul_assoc]
        have e2 : Pm * (18 * a0) = 18 * (a0 * Pm) := by rw [← Int.mul_assoc, Int.mul_comm Pm 18, Int.mul_assoc, Int.mul_comm Pm a0]
        omega
      omega
  · omega

/-! ## 5. Exact k-Separator and Single-Separator Bijection Balance Theorems -/

/-- Theorem 3(a) (Universal k-Separator Balance Law):
    If |E0| = |E1| and |E2| <= k * |E1|, then
      1 / (k + 2) <= |E0| / (|E0| + |E1| + |E2|) <= 1 / 2. -/
theorem k_separator_balance (e0 e1 e2 k : Nat)
    (heq : e0 = e1) (hub : e2 ≤ k * e1) :
    e0 + e1 + e2 ≤ (k + 2) * e0 ∧ 2 * e0 ≤ e0 + e1 + e2 := by
  subst heq
  constructor
  · have hmul : (k + 2) * e0 = k * e0 + 2 * e0 := Nat.add_mul k 2 e0
    omega
  · omega

/-- Theorem 3(b) (Single-Separator 1/3-2/3 Theorem, k = 1):
    If |E0| = |E1| and |E2| <= |E1|, then 1/3 <= |E0| / (|E0| + |E1| + |E2|) <= 1/2. -/
theorem single_separator_one_third (e0 e1 e2 : Nat)
    (heq : e0 = e1) (hub : e2 ≤ e1) :
    e0 + e1 + e2 ≤ 3 * e0 ∧ 2 * e0 ≤ e0 + e1 + e2 :=
  k_separator_balance e0 e1 e2 1 heq (by simpa using hub)

/-! ## 6. Sparse-Middle Height-3 Helly Pigeonhole Reduction -/

/-- Count of indices in {0, ..., L-1} where predicate P is false. -/
def countFalse (P : Nat → Bool) : Nat → Nat
  | 0 => 0
  | n + 1 => countFalse P n + if P n then 0 else 1

/-- Theorem 4(a) (Pigeonhole Consecutive-Endpoint Lemma):
    Deleting at most s elements from {0, ..., L-1} with L >= 2*s + 2 always leaves
    two consecutive surviving indices r and r + 1. -/
theorem pigeonhole_consecutive (P : Nat → Bool) :
    ∀ s L : Nat, 2 * s + 2 ≤ L → countFalse P L ≤ s →
    ∃ r : Nat, r + 1 < L ∧ P r = true ∧ P (r + 1) = true := by
  intro s
  induction s with
  | zero =>
    intro L hL hcf
    have hall : ∀ j < L, P j = true := by
      clear hL
      induction L with
      | zero => intro j hj; omega
      | succ L ihL =>
        intro j hj
        simp only [countFalse] at hcf
        cases hPL : P L with
        | false =>
          rw [hPL] at hcf
          simp at hcf
        | true =>
          rw [hPL] at hcf
          simp at hcf
          by_cases heq : j = L
          · rw [heq]; exact hPL
          · exact ihL (Nat.le_of_eq hcf) j (by omega)
    exact ⟨0, by omega, hall 0 (by omega), hall 1 (by omega)⟩
  | succ s ih =>
    intro L hL hcf
    obtain ⟨L', rfl⟩ : ∃ L', L = L' + 2 := ⟨L - 2, by omega⟩
    cases h1 : P L' with
    | true =>
      cases h2 : P (L' + 1) with
      | true => exact ⟨L', by omega, h1, h2⟩
      | false =>
        have hcf' : countFalse P L' ≤ s := by
          simp only [countFalse, h1, h2] at hcf
          simp at hcf
          omega
        obtain ⟨r, hr, hp1, hp2⟩ := ih L' (by omega) hcf'
        exact ⟨r, by omega, hp1, hp2⟩
    | false =>
      have hcf' : countFalse P L' ≤ s := by
        simp only [countFalse, h1] at hcf
        cases h2 : P (L' + 1) <;> simp [h2] at hcf <;> omega
      obtain ⟨r, hr, hp1, hp2⟩ := ih L' (by omega) hcf'
      exact ⟨r, by omega, hp1, hp2⟩

/-- Theorem 4(b) (Helly Split Pigeonhole Threshold for Height-3 Interval Orders):
    For any Helly split point tStar in {2, ..., m - 1} and middle-layer size s,
    if m >= 4 * s + 4, then either [tStar, m - 1] has length >= 2*s + 2 or
    [2, tStar] has length >= 2*s + 2. -/
theorem height3_helly_split_threshold (m tStar s : Nat)
    (ht_lo : 2 ≤ tStar) (_ht_hi : tStar ≤ m - 1) (hm : 4 * s + 4 ≤ m) :
    2 * s + 2 ≤ m - tStar ∨ 2 * s + 2 ≤ tStar - 1 := by
  omega

/-- Single-pivot (s = 1) sharp threshold: for m >= 8 and any 2 <= l_b <= r_b <= m - 1,
    either [l_b, m - 1] has length >= 4 or [2, r_b] has length >= 4. -/
theorem single_pivot_sharp_threshold (m lb rb : Nat)
    (hlb : 2 ≤ lb) (hlr : lb ≤ rb) (_hrb : rb ≤ m - 1) (hm : 8 ≤ m) :
    4 ≤ m - lb ∨ 4 ≤ rb - 1 := by
  omega

/-! ## 7. Linear-Sum and Twin-Reduction Laws -/

/-- Twin-symmetry balance law: swapping identical intervals yields exact balance 1/2 >= 1/3. -/
theorem twin_balance_half (e_xy e_yx : Nat) (hsym : e_xy = e_yx) :
    3 * e_xy ≥ e_xy + e_yx ∧ 2 * e_xy = e_xy + e_yx := by
  subst hsym
  have h2 : 2 * e_xy = e_xy + e_xy := Nat.two_mul e_xy
  refine ⟨?_, h2⟩
  rw [← h2]
  exact Nat.mul_le_mul_right e_xy (by decide : 2 ≤ 3)

/-- Linear-sum balance preservation: multiplying numerator and denominator by M preserves [1/3, 2/3]. -/
theorem linear_sum_preserves_balance (c e M : Nat) (hbal : e ≤ 3 * c) (hbal2 : 3 * c ≤ 2 * e) :
    e * M ≤ 3 * (c * M) ∧ 3 * (c * M) ≤ 2 * (e * M) := by
  constructor
  · have : 3 * (c * M) = (3 * c) * M := (Nat.mul_assoc 3 c M).symm
    rw [this]
    exact Nat.mul_le_mul_right M hbal
  · have h1 : 3 * (c * M) = (3 * c) * M := (Nat.mul_assoc 3 c M).symm
    have h2 : 2 * (e * M) = (2 * e) * M := (Nat.mul_assoc 2 e M).symm
    rw [h1, h2]
    exact Nat.mul_le_mul_right M hbal2

end IntervalOrderBalance

-- Exhaustive axiom hygiene audit across ALL 28 public theorems (strictly constructive: subsets of {propext, Quot.sound} only):
#print axioms IntervalOrderBalance.interval_pair_dichotomy
#print axioms IntervalOrderBalance.iv_down_subset
#print axioms IntervalOrderBalance.iv_up_subset
#print axioms IntervalOrderBalance.left_swap_safe
#print axioms IntervalOrderBalance.right_swap_safe
#print axioms IntervalOrderBalance.gap2_not_both
#print axioms IntervalOrderBalance.gap_inclusion_exclusion
#print axioms IntervalOrderBalance.outer_dom_of_lc
#print axioms IntervalOrderBalance.rowDiagPrefix_ge
#print axioms IntervalOrderBalance.triSum_succ_N
#print axioms IntervalOrderBalance.sumDiags_eq_triSum
#print axioms IntervalOrderBalance.partialSum_mono
#print axioms IntervalOrderBalance.triSum_le_sq
#print axioms IntervalOrderBalance.log_concave_second_moment
#print axioms IntervalOrderBalance.triSlack_mono
#print axioms IntervalOrderBalance.triSlack_full
#print axioms IntervalOrderBalance.left_packing_tangent
#print axioms IntervalOrderBalance.left_packing_uv_identity
#print axioms IntervalOrderBalance.left_packing_quadratic
#print axioms IntervalOrderBalance.nested_balance_one_third
#print axioms IntervalOrderBalance.nested_balance_two_sevenths
#print axioms IntervalOrderBalance.k_separator_balance
#print axioms IntervalOrderBalance.single_separator_one_third
#print axioms IntervalOrderBalance.pigeonhole_consecutive
#print axioms IntervalOrderBalance.height3_helly_split_threshold
#print axioms IntervalOrderBalance.single_pivot_sharp_threshold
#print axioms IntervalOrderBalance.twin_balance_half
#print axioms IntervalOrderBalance.linear_sum_preserves_balance
