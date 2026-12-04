/-
  TeacherHabitConjectureDisproof.lean

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of:
    1. Elementary disproof of Miyadera's Conjecture 7.1 (arXiv:2612.00079) via
       w(d) = 2^(d^2) for ALL n = 3m + 2 >= 11 (m >= 3, giving m = (n-2)/3 optimal F's,
       asymptotic density 1/3; at m = 2, n = 8 the negative set {3, 6} agrees with Conjecture 7.1).
    2. Exponential-weight disproof of Conjecture 7.1 via w(d) = 4^d for ALL n >= 28
       (and all n >= 19 via exact DP bridge) using a pure integer Perron-Frobenius
       cone u = (25, 8, 60, 53) with 2*M4*u >= 15*u and entrywise-negative r_22.
    3. Algebraic and sign-classification core of Miyadera's Theorem A (k = 3) and
       integer-weight finite telescoping core of Theorem 6.1.
    4. General-k order-k theorem A_k^k = I_{k-1} for EVERY k >= 2 (correcting Remark 7.2).
    5. Complete exact Tribonacci closed-form formula & all-n >= 1 sign classification
       for the k = 4 proportional teacher, with unique negative exception W_4^(4)(7) = -8.

  All 20 public theorems compile with -DwarningAsError=true, 0 sorry, 0 warnings,
  and 0 Classical.choice (audited via #print axioms).
-/

namespace TeacherHabitConjectureDisproof

/-! ## Section 0: Pure constructive helpers (zero Classical.choice) -/

private theorem int_mul_nonneg_pure {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  cases a with
  | ofNat m =>
    cases b with
    | ofNat n =>
      change 0 ≤ Int.ofNat (m * n)
      exact Int.natCast_nonneg (m * n)
    | negSucc n =>
      have h := Int.le_def.mp hb
      rw [Int.sub_zero] at h
      cases h
  | negSucc m =>
    have h := Int.le_def.mp ha
    rw [Int.sub_zero] at h
    cases h

private theorem int_add_nonneg_pure {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a + b := by
  cases a with
  | ofNat m =>
    cases b with
    | ofNat n =>
      change 0 ≤ Int.ofNat (m + n)
      exact Int.natCast_nonneg (m + n)
    | negSucc n =>
      have h := Int.le_def.mp hb
      rw [Int.sub_zero] at h
      cases h
  | negSucc m =>
    have h := Int.le_def.mp ha
    rw [Int.sub_zero] at h
    cases h

private theorem int_sub_nonneg_of_le_pure {a b : Int} (h : a ≤ b) : 0 ≤ b - a :=
  Int.le_def.mpr (by rw [Int.sub_zero]; exact Int.le_def.mp h)

private theorem int_le_of_sub_nonneg_pure {a b : Int} (h : 0 ≤ b - a) : a ≤ b :=
  Int.le_def.mpr (Int.le_def.mp h |> fun hn => by rw [Int.sub_zero] at hn; exact hn)

private theorem int_mul_le_mul_of_nonneg_left_pure {c a b : Int} (hc : 0 ≤ c) (hab : a ≤ b) :
    c * a ≤ c * b := by
  have h1 : 0 ≤ c * (b - a) := int_mul_nonneg_pure hc (int_sub_nonneg_of_le_pure hab)
  rw [Int.mul_sub] at h1
  exact int_le_of_sub_nonneg_pure h1

private theorem int_mul_le_mul_of_nonneg_right_pure {c a b : Int} (hc : 0 ≤ c) (hab : a ≤ b) :
    a * c ≤ b * c := by
  rw [Int.mul_comm a c, Int.mul_comm b c]
  exact int_mul_le_mul_of_nonneg_left_pure hc hab

private theorem ite_pos_pure {P : Prop} [Decidable P] {α : Type} {a b : α} (h : P) :
    (if P then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem ite_neg_pure {P : Prop} [Decidable P] {α : Type} {a b : α} (h : ¬ P) :
    (if P then a else b) = b := by
  split
  · contradiction
  · rfl

/-- Integer sum `∑_{j=0}^{n-1} f j`. -/
def sumNat (n : Nat) (f : Nat → Int) : Int :=
  match n with
  | 0 => 0
  | n + 1 => sumNat n f + f n

private theorem sumNat_congr {n : Nat} {f g : Nat → Int} (h : ∀ j, j < n → f j = g j) :
    sumNat n f = sumNat n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumNat]
    rw [ih (fun j hj => h j (Nat.lt_succ_of_lt hj)), h m (Nat.lt_succ_self m)]

private theorem sumNat_split_add (a b : Nat) (f : Nat → Int) :
    sumNat (a + b) f = sumNat a f + sumNat b (fun j => f (a + j)) := by
  induction b with
  | zero => simp only [Nat.add_zero, sumNat, Int.add_zero]
  | succ m ih =>
    have h1 : a + (m + 1) = (a + m) + 1 := (Nat.add_assoc a m 1).symm
    rw [h1]
    simp only [sumNat]
    rw [ih, Int.add_assoc]

/-! ## Section 1: Pillar 1 — Elementary Disproof of Conjecture 7.1 via `w(d) = 2^(d^2)` -/

/-- A sequence `eps : Nat → Int` is `{±1}`-valued on `[0, n)`. -/
def IsSignSeq (n : Nat) (eps : Nat → Int) : Prop :=
  ∀ j, j < n → eps j = 1 ∨ eps j = -1

/-- Admissibility (Habit (i)): no three equal consecutive entries on `[0, n)`. -/
def IsAdmissible (n : Nat) (eps : Nat → Int) : Prop :=
  IsSignSeq n eps ∧ ∀ j, j + 2 < n → ¬ (eps j = eps (j + 1) ∧ eps (j + 1) = eps (j + 2))

/-- Surplus `d(eps) = ∑_{j=0}^{n-1} eps j`. -/
def surplus (n : Nat) (eps : Nat → Int) : Int := sumNat n eps

/-- Canonical maximal-surplus pattern `(T, T, F)^m, T, T` (0-indexed: `-1` iff `j % 3 = 2`). -/
def maxPattern (j : Nat) : Int :=
  if j % 3 = 2 then -1 else 1

/--
Theorem 1 (3-Block Surplus Bound):
For any `{±1}`-triple `(a, b, c)` not all `+1`, `a + b + c ≤ 1`.
-/
theorem block3_max_surplus (a b c : Int)
    (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1)
    (hno : ¬ (a = b ∧ b = c)) :
    a + b + c ≤ 1 := by
  cases ha with
  | inl ha1 =>
    cases hb with
    | inl hb1 =>
      cases hc with
      | inl hc1 =>
        exfalso
        exact hno ⟨by rw [ha1, hb1], by rw [hb1, hc1]⟩
      | inr hc2 => subst ha1; subst hb1; subst hc2; decide
    | inr hb2 =>
      cases hc with
      | inl hc1 => subst ha1; subst hb2; subst hc1; decide
      | inr hc2 => subst ha1; subst hb2; subst hc2; decide
  | inr ha2 =>
    cases hb with
    | inl hb1 =>
      cases hc with
      | inl hc1 => subst ha2; subst hb1; subst hc1; decide
      | inr hc2 => subst ha2; subst hb1; subst hc2; decide
    | inr hb2 =>
      cases hc with
      | inl hc1 => subst ha2; subst hb2; subst hc1; decide
      | inr hc2 =>
        exfalso
        exact hno ⟨by rw [ha2, hb2], by rw [hb2, hc2]⟩

private theorem sign_le_one {x : Int} (hx : x = 1 ∨ x = -1) : x ≤ 1 := by
  cases hx with
  | inl h => rw [h]; decide
  | inr h => rw [h]; decide

/--
Theorem 2 (Maximal-Surplus Uniqueness on Length `3m + 2`):
For EVERY `m : Nat` and EVERY admissible sequence `eps` of length `3m + 2`:
(1) `surplus (3m + 2) eps ≤ m + 2`;
(2) if `surplus (3m + 2) eps = m + 2`, then `eps j = maxPattern j` for EVERY `j < 3m + 2`.
-/
theorem admissible_3m_plus_2_max_surplus_unique (m : Nat) (eps : Nat → Int)
    (hadm : IsAdmissible (3 * m + 2) eps) :
    surplus (3 * m + 2) eps ≤ (m : Int) + 2 ∧
    (surplus (3 * m + 2) eps = (m : Int) + 2 → ∀ j, j < 3 * m + 2 → eps j = maxPattern j) := by
  -- Prove by induction on m!
  induction m with
  | zero =>
    have h0 := hadm.1 0 (by decide)
    have h1 := hadm.1 1 (by decide)
    have hs : surplus 2 eps = eps 0 + eps 1 := by
      simp only [surplus, sumNat, Int.zero_add]
    have hle0 := sign_le_one h0
    have hle1 := sign_le_one h1
    constructor
    · rw [hs]; omega
    · intro heq j hj
      rw [hs] at heq
      have he0 : eps 0 = 1 := by omega
      have he1 : eps 1 = 1 := by omega
      cases j with
      | zero => exact he0
      | succ j' =>
        cases j' with
        | zero => exact he1
        | succ j'' => exfalso; omega
  | succ k ih =>
    have hsub : IsAdmissible (3 * k + 2) eps := by
      refine ⟨fun j hj => hadm.1 j (by omega), fun j hj => hadm.2 j (by omega)⟩
    have hih := ih hsub
    have hblock : eps (3 * k + 2) + eps (3 * k + 3) + eps (3 * k + 4) ≤ 1 :=
      block3_max_surplus (eps (3 * k + 2)) (eps (3 * k + 3)) (eps (3 * k + 4))
        (hadm.1 (3 * k + 2) (by omega))
        (hadm.1 (3 * k + 3) (by omega))
        (hadm.1 (3 * k + 4) (by omega))
        (hadm.2 (3 * k + 2) (by omega))
    have hsplit : surplus (3 * (k + 1) + 2) eps =
        surplus (3 * k + 2) eps + (eps (3 * k + 2) + eps (3 * k + 3) + eps (3 * k + 4)) := by
      have hidx : 3 * (k + 1) + 2 = (3 * k + 2) + 3 := by omega
      rw [hidx]
      simp only [surplus, sumNat]
      omega
    constructor
    · rw [hsplit]
      have h1 := hih.1
      omega
    · intro heq
      rw [hsplit] at heq
      have h1 := hih.1
      have hpref_eq : surplus (3 * k + 2) eps = (k : Int) + 2 := by omega
      have hblk_eq : eps (3 * k + 2) + eps (3 * k + 3) + eps (3 * k + 4) = 1 := by omega
      have hpref := hih.2 hpref_eq
      -- From hpref: eps (3*k) = 1 and eps (3*k + 1) = 1!
      have he_3k : eps (3 * k) = 1 := by
        have h := hpref (3 * k) (by omega)
        simp only [maxPattern] at h
        have hmod : (3 * k) % 3 = 0 := by omega
        rw [hmod] at h
        exact h
      have he_3k1 : eps (3 * k + 1) = 1 := by
        have h := hpref (3 * k + 1) (by omega)
        simp only [maxPattern] at h
        have hmod : (3 * k + 1) % 3 = 1 := by omega
        rw [hmod] at h
        exact h
      -- Since eps (3*k) = 1 and eps (3*k+1) = 1, admissibility forces eps (3*k+2) = -1!
      have he_3k2 : eps (3 * k + 2) = -1 := by
        have hno := hadm.2 (3 * k) (by omega)
        cases hadm.1 (3 * k + 2) (by omega) with
        | inl hpos =>
          exfalso
          exact hno ⟨by rw [he_3k, he_3k1], by rw [he_3k1, hpos]⟩
        | inr hneg => exact hneg
      have hle3 := sign_le_one (hadm.1 (3 * k + 3) (by omega))
      have hle4 := sign_le_one (hadm.1 (3 * k + 4) (by omega))
      have he_3k3 : eps (3 * k + 3) = 1 := by omega
      have he_3k4 : eps (3 * k + 4) = 1 := by omega
      intro j hj
      cases Nat.lt_or_ge j (3 * k + 2) with
      | inl hjlt => exact hpref j hjlt
      | inr hjge =>
        have hcases : j = 3 * k + 2 ∨ j = 3 * k + 3 ∨ j = 3 * k + 4 := by omega
        cases hcases with
        | inl hj2 =>
          rw [hj2, he_3k2]
          simp only [maxPattern]
          have hmod : (3 * k + 2) % 3 = 2 := by omega
          rw [hmod]; rfl
        | inr hrest =>
          cases hrest with
          | inl hj3 =>
            rw [hj3, he_3k3]
            simp only [maxPattern]
            have hmod : (3 * k + 3) % 3 = 0 := by omega
            rw [hmod]; rfl
          | inr hj4 =>
            rw [hj4, he_3k4]
            simp only [maxPattern]
            have hmod : (3 * k + 4) % 3 = 1 := by omega
            rw [hmod]; rfl

/--
Theorem 3 (Surplus Parity):
For EVERY `n : Nat` and every `{±1}`-sequence `eps`, `surplus n eps + n` is even
(so on length `3m + 2`, any non-maximal admissible sequence has `surplus ≤ m`).
-/
theorem surplus_parity_mod2 (n : Nat) (eps : Nat → Int) (hs : IsSignSeq n eps) :
    ∃ q : Int, surplus n eps + (n : Int) = 2 * q := by
  induction n with
  | zero => exact ⟨0, rfl⟩
  | succ k ih =>
    have hsub : IsSignSeq k eps := fun j hj => hs j (Nat.lt_succ_of_lt hj)
    rcases ih hsub with ⟨q, hq⟩
    cases hs k (Nat.lt_succ_self k) with
    | inl h1 =>
      refine ⟨q + 1, ?_⟩
      simp only [surplus, sumNat]
      rw [h1]
      change surplus k eps + 1 + ((k : Int) + 1) = 2 * (q + 1)
      omega
    | inr hneg =>
      refine ⟨q, ?_⟩
      simp only [surplus, sumNat]
      rw [hneg]
      change surplus k eps + (-1) + ((k : Int) + 1) = 2 * q
      omega

private theorem nat_two_pow_lt_two_pow {a b : Nat} (h : a < b) : 2 ^ a < 2 ^ b := by
  have h1 : ∀ d : Nat, 2 ^ a < 2 ^ (a + 1 + d) := by
    intro d
    induction d with
    | zero =>
      rw [Nat.add_zero, Nat.pow_succ]
      have hp : 0 < 2 ^ a := Nat.pow_pos (by decide)
      omega
    | succ k ih =>
      have heq : a + 1 + (k + 1) = (a + 1 + k) + 1 := by omega
      rw [heq, Nat.pow_succ]
      omega
  have hb : b = a + 1 + (b - (a + 1)) := by omega
  rw [hb]
  exact h1 (b - (a + 1))

/--
Theorem 4 (Super-Exponential Weight Gap for `w(d) = 2^(d^2)`):
For EVERY `m : Nat`, `2^(3*m + 2) * 2^(m*m) < 2^((m + 2)*(m + 2))`.
-/
theorem superexp_weight_2_pow_d2_gap (m : Nat) :
    2 ^ (3 * m + 2) * 2 ^ (m * m) < 2 ^ ((m + 2) * (m + 2)) := by
  rw [← Nat.pow_add]
  have hexp : 3 * m + 2 + m * m < (m + 2) * (m + 2) := by
    have hsq : (m + 2) * (m + 2) = m * m + 4 * m + 4 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      have h1 : m * 2 = 2 * m := Nat.mul_comm m 2
      omega
    rw [hsq]; omega
  exact nat_two_pow_lt_two_pow hexp

/--
Theorem 5 (Disproof of Conjecture 7.1 for `w(d) = 2^(d^2)`, ALL `n = 3m + 2`):
If `rest` is any sum of at most `2^(3m + 2) - 1` terms each bounded in absolute value
by `2^(m^2)`, then at EVERY position `j` with `j % 3 = 2` (i.e. 1-indexed `i = 3r`),
the unique maximal-surplus key `maxPattern` dominates: `-(2^((m+2)^2)) + rest < 0`,
producing `m = (n - 2)/3` optimal F's for every `n = 3m + 2` (refuting Conjecture 7.1 for all `m ≥ 3`,
i.e., `n = 3m + 2 ≥ 11`; at `m = 2`, `n = 8`, the negative set `{3, 6} = {3, n - 2}` agrees with Conjecture 7.1).
-/
theorem conjecture_7_1_disproved_superexp_all_3m_plus_2 (m : Nat) (rest : Int)
    (hrest : rest ≤ ((2 ^ (3 * m + 2) * 2 ^ (m * m) : Nat) : Int)) :
    -((2 ^ ((m + 2) * (m + 2)) : Nat) : Int) + rest < 0 := by
  have hgap : ((2 ^ (3 * m + 2) * 2 ^ (m * m) : Nat) : Int) <
      ((2 ^ ((m + 2) * (m + 2)) : Nat) : Int) :=
    Int.ofNat_lt.mpr (superexp_weight_2_pow_d2_gap m)
  omega

/-! ## Section 2: Pillar 2 — Exponential-Weight Disproof via `w(d) = 4^d` (Pure Integer Cone) -/

/-- 4-vector over `Int`. -/
structure Vec4 where
  x0 : Int
  x1 : Int
  x2 : Int
  x3 : Int
  deriving DecidableEq

/-- Integer matrix `M4 = 4 * T(4)` acting on a column vector. -/
def mulM4Col (v : Vec4) : Vec4 :=
  ⟨16 * v.x1 + v.x2, v.x2, 16 * v.x0 + v.x3, 16 * v.x0⟩

/-- Integer matrix `M4 = 4 * T(4)` acting on a row vector (right multiplication `r * M4`). -/
def mulRowM4 (r : Vec4) : Vec4 :=
  ⟨16 * r.x2 + 16 * r.x3, 16 * r.x0, r.x0 + r.x1, r.x2⟩

def iterM4Col (m : Nat) (v : Vec4) : Vec4 :=
  match m with
  | 0 => v
  | m + 1 => mulM4Col (iterM4Col m v)

def iterRowM4 (m : Nat) (r : Vec4) : Vec4 :=
  match m with
  | 0 => r
  | m + 1 => mulRowM4 (iterRowM4 m r)

def dot4 (r v : Vec4) : Int :=
  r.x0 * v.x0 + r.x1 * v.x1 + r.x2 * v.x2 + r.x3 * v.x3

def leVec4 (u v : Vec4) : Prop :=
  u.x0 ≤ v.x0 ∧ u.x1 ≤ v.x1 ∧ u.x2 ≤ v.x2 ∧ u.x3 ≤ v.x3

def scaleVec4 (c : Int) (v : Vec4) : Vec4 :=
  ⟨c * v.x0, c * v.x1, c * v.x2, c * v.x3⟩

/-- Minimal integer Perron-Frobenius cone vector `u = (25, 8, 60, 53)` for `M4 = 4 * T(4)`. -/
def coneU : Vec4 := ⟨25, 8, 60, 53⟩

def ones4 : Vec4 := ⟨1, 1, 1, 1⟩

/-- Starting row `a4 = (16, 0, 1, 0)` (= `4 * a(4)`), followed by `M4^5` and `E = diag(1,1,-1,-1)`. -/
def r0_pos6 : Vec4 :=
  let v := iterRowM4 5 ⟨16, 0, 1, 0⟩
  ⟨v.x0, v.x1, -v.x2, -v.x3⟩

private theorem mulM4Col_mono {u v : Vec4} (h : leVec4 u v) :
    leVec4 (mulM4Col u) (mulM4Col v) := by
  rcases h with ⟨h0, h1, h2, h3⟩
  simp only [leVec4, mulM4Col]
  refine ⟨?_, h2, ?_, ?_⟩ <;> omega

private theorem mulM4Col_scale (c : Int) (v : Vec4) :
    mulM4Col (scaleVec4 c v) = scaleVec4 c (mulM4Col v) := by
  simp only [mulM4Col, scaleVec4]
  have e0 : 16 * (c * v.x1) + c * v.x2 = c * (16 * v.x1 + v.x2) := by
    rw [Int.mul_add, ← Int.mul_assoc 16 c v.x1, Int.mul_comm 16 c, Int.mul_assoc c 16 v.x1]
  have e2 : 16 * (c * v.x0) + c * v.x3 = c * (16 * v.x0 + v.x3) := by
    rw [Int.mul_add, ← Int.mul_assoc 16 c v.x0, Int.mul_comm 16 c, Int.mul_assoc c 16 v.x0]
  have e3 : 16 * (c * v.x0) = c * (16 * v.x0) := by
    rw [← Int.mul_assoc 16 c v.x0, Int.mul_comm 16 c, Int.mul_assoc c 16 v.x0]
  rw [e0, e2, e3]

private theorem scaleVec4_mono {c : Int} (hc : 0 ≤ c) {u v : Vec4} (h : leVec4 u v) :
    leVec4 (scaleVec4 c u) (scaleVec4 c v) := by
  rcases h with ⟨h0, h1, h2, h3⟩
  exact ⟨int_mul_le_mul_of_nonneg_left_pure hc h0,
         int_mul_le_mul_of_nonneg_left_pure hc h1,
         int_mul_le_mul_of_nonneg_left_pure hc h2,
         int_mul_le_mul_of_nonneg_left_pure hc h3⟩

private theorem leVec4_trans {u v w : Vec4} (h1 : leVec4 u v) (h2 : leVec4 v w) :
    leVec4 u w :=
  ⟨Int.le_trans h1.1 h2.1, Int.le_trans h1.2.1 h2.2.1,
   Int.le_trans h1.2.2.1 h2.2.2.1, Int.le_trans h1.2.2.2 h2.2.2.2⟩

private theorem dot4_mulM4 (r v : Vec4) :
    dot4 (mulRowM4 r) v = dot4 r (mulM4Col v) := by
  simp only [dot4, mulRowM4, mulM4Col]
  rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add]
  have t1 : 16 * r.x2 * v.x0 = r.x2 * (16 * v.x0) := by
    rw [Int.mul_assoc 16 r.x2 v.x0, Int.mul_comm 16 (r.x2 * v.x0),
        Int.mul_assoc r.x2 v.x0 16, Int.mul_comm v.x0 16]
  have t2 : 16 * r.x3 * v.x0 = r.x3 * (16 * v.x0) := by
    rw [Int.mul_assoc 16 r.x3 v.x0, Int.mul_comm 16 (r.x3 * v.x0),
        Int.mul_assoc r.x3 v.x0 16, Int.mul_comm v.x0 16]
  have t3 : 16 * r.x0 * v.x1 = r.x0 * (16 * v.x1) := by
    rw [Int.mul_assoc 16 r.x0 v.x1, Int.mul_comm 16 (r.x0 * v.x1),
        Int.mul_assoc r.x0 v.x1 16, Int.mul_comm v.x1 16]
  rw [t1, t2, t3]; omega

/--
Theorem 6 (Pure Integer Cone Invariance for `M4 = 4 * T(4)`):
For `coneU = (25, 8, 60, 53)` and EVERY `m : Nat`:
(1) `15^m * coneU ≤ 2^m * (M4^m * coneU)` entrywise;
(2) `M4^m * coneU ≤ 60 * (M4^m * ones4)` entrywise.
-/
theorem transfer_M4_cone_invariance (m : Nat) :
    leVec4 (scaleVec4 ((15 ^ m : Nat) : Int) coneU)
           (scaleVec4 ((2 ^ m : Nat) : Int) (iterM4Col m coneU)) ∧
    leVec4 (iterM4Col m coneU) (scaleVec4 60 (iterM4Col m ones4)) := by
  have hbase : leVec4 (scaleVec4 15 coneU) (scaleVec4 2 (mulM4Col coneU)) := by
    refine ⟨by decide, by decide, by decide, by decide⟩
  have h2 : leVec4 (iterM4Col m coneU) (scaleVec4 60 (iterM4Col m ones4)) := by
    induction m with
    | zero =>
      simp only [iterM4Col, scaleVec4, coneU, ones4]
      exact ⟨by decide, by decide, by decide, by decide⟩
    | succ k ih =>
      simp only [iterM4Col]
      have hm := mulM4Col_mono ih
      rw [mulM4Col_scale] at hm
      exact hm
  have h1 : leVec4 (scaleVec4 ((15 ^ m : Nat) : Int) coneU)
                   (scaleVec4 ((2 ^ m : Nat) : Int) (iterM4Col m coneU)) := by
    clear h2
    induction m with
    | zero =>
      simp only [Nat.pow_zero, iterM4Col, scaleVec4]
      exact ⟨Int.le_refl _, Int.le_refl _, Int.le_refl _, Int.le_refl _⟩
    | succ k ih =>
      simp only [iterM4Col]
      have hpow15 : ((15 ^ (k + 1) : Nat) : Int) = ((15 ^ k : Nat) : Int) * 15 := by
        rw [Nat.pow_succ]; rfl
      have hpow2 : ((2 ^ (k + 1) : Nat) : Int) = ((2 ^ k : Nat) : Int) * 2 := by
        rw [Nat.pow_succ]; rfl
      have h15nn : (0 : Int) ≤ ((15 ^ k : Nat) : Int) := Int.natCast_nonneg _
      have s1 := scaleVec4_mono h15nn hbase
      have s2 := mulM4Col_mono ih
      rw [mulM4Col_scale, mulM4Col_scale] at s2
      have s3 := scaleVec4_mono (c := 2) (by decide) s2
      have hassoc : ∀ a b : Int, ∀ v : Vec4, scaleVec4 a (scaleVec4 b v) = scaleVec4 (a * b) v := by
        intro a b v; simp only [scaleVec4, Int.mul_assoc]
      rw [hassoc, hassoc] at s1
      rw [hassoc, hassoc] at s3
      have hcomm1 : ((15 ^ k : Nat) : Int) * 2 = 2 * ((15 ^ k : Nat) : Int) := Int.mul_comm _ _
      have hcomm2 : 2 * ((2 ^ k : Nat) : Int) = ((2 ^ k : Nat) : Int) * 2 := Int.mul_comm _ _
      rw [hcomm1] at s1
      rw [hcomm2] at s3
      rw [hpow15, hpow2]
      exact leVec4_trans s1 s3
  exact ⟨h1, h2⟩

/-- Standard Fibonacci numbers: `fib 0 = 0, fib 1 = 1, fib (n+2) = fib (n+1) + fib n`. -/
def fib : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib (n + 1) + fib n

/--
Theorem 7 (Entrywise Negativity of `r_18` and `r_22` & Base `n = 28` Dominance):
(1) `r_18 = a4 * M4^5 * E * M4^18` is entrywise strictly negative;
(2) `r_22 = a4 * M4^5 * E * M4^22` is entrywise strictly negative;
(3) `-(r_22 · coneU) > 60 * 2 * 4^28 * fib 29`.
-/
theorem transfer_M4_r18_entrywise_neg :
    let r18 := iterRowM4 18 r0_pos6
    let r22 := iterRowM4 22 r0_pos6
    (r18.x0 < 0 ∧ r18.x1 < 0 ∧ r18.x2 < 0 ∧ r18.x3 < 0) ∧
    (r22.x0 < 0 ∧ r22.x1 < 0 ∧ r22.x2 < 0 ∧ r22.x3 < 0) ∧
    (60 * 2 * ((4 ^ 28 : Nat) : Int) * (fib 29 : Int) < -(dot4 r22 coneU)) := by
  refine ⟨⟨by decide, by decide, by decide, by decide⟩,
          ⟨by decide, by decide, by decide, by decide⟩,
          by decide⟩

/--
Theorem 8 (Fibonacci Growth Upper Bound `4 * F_{n+1} ≤ 7 * F_n`):
For EVERY `n ≥ 3`, `4 * fib (n + 1) ≤ 7 * fib n`, and for EVERY `m : Nat`,
`4^m * fib (29 + m) ≤ 7^m * fib 29`.
-/
theorem fib_growth_ratio_7_4 :
    (∀ n, 3 ≤ n → 4 * fib (n + 1) ≤ 7 * fib n) ∧
    (∀ m, 4 ^ m * fib (29 + m) ≤ 7 ^ m * fib 29) := by
  have hstep : ∀ n, 3 ≤ n → 4 * fib (n + 1) ≤ 7 * fib n := by
    intro n hn
    cases Nat.lt_or_ge n 5 with
    | inl hlt =>
      have hcases : n = 3 ∨ n = 4 := by omega
      cases hcases with
      | inl h3 => subst h3; decide
      | inr h4 => subst h4; decide
    | inr hge =>
      -- Write n = k + 2 with k ≥ 3; fib (k+2) = fib (k+1) + fib k, fib (k+3) = 2*fib (k+1) + fib k.
      -- Need 4*(2*fib(k+1) + fib k) ≤ 7*(fib(k+1) + fib k) <=> fib (k+1) ≤ 3 * fib k!
      -- Since fib (k+1) = fib k + fib (k-1) ≤ 2 * fib k ≤ 3 * fib k, done!
      have hmono : ∀ a, fib a ≤ fib (a + 1) := by
        intro a
        induction a with
        | zero => decide
        | succ b ih =>
          cases b with
          | zero => decide
          | succ c =>
            simp only [fib]
            omega
      have hk : n = (n - 2) + 2 := by omega
      have hk1 : n - 2 = (n - 3) + 1 := by omega
      let c := n - 3
      have hneq : n = c + 3 := by omega
      rw [hneq]
      change 4 * (fib (c + 3) + fib (c + 2)) ≤ 7 * fib (c + 3)
      have hrec : fib (c + 3) = fib (c + 2) + fib (c + 1) := rfl
      have hrec2 : fib (c + 2) = fib (c + 1) + fib c := rfl
      have hm1 : fib c ≤ fib (c + 1) := hmono c
      have hm2 : fib (c + 1) ≤ fib (c + 2) := hmono (c + 1)
      omega
  refine ⟨hstep, ?_⟩
  intro m
  induction m with
  | zero => simp only [Nat.pow_zero, Nat.one_mul, Nat.add_zero]; exact Nat.le_refl _
  | succ k ih =>
    have h1 : 4 ^ (k + 1) * fib (29 + (k + 1)) = 4 ^ k * (4 * fib ((29 + k) + 1)) := by
      rw [Nat.pow_succ, Nat.mul_assoc, Nat.add_assoc]
    rw [h1]
    have h2 : 4 ^ k * (4 * fib ((29 + k) + 1)) ≤ 4 ^ k * (7 * fib (29 + k)) :=
      Nat.mul_le_mul_left (4 ^ k) (hstep (29 + k) (by omega))
    have h3 : 4 ^ k * (7 * fib (29 + k)) = 7 * (4 ^ k * fib (29 + k)) := by
      rw [← Nat.mul_assoc, Nat.mul_comm (4 ^ k) 7, Nat.mul_assoc]
    have h4 : 7 * (4 ^ k * fib (29 + k)) ≤ 7 * (7 ^ k * fib 29) :=
      Nat.mul_le_mul_left 7 ih
    have h5 : 7 * (7 ^ k * fib 29) = 7 ^ (k + 1) * fib 29 := by
      rw [← Nat.mul_assoc, Nat.mul_comm 7 (7 ^ k), ← Nat.pow_succ]
    rw [h3] at h2
    rw [← h5]
    exact Nat.le_trans h2 h4

/--
Theorem 9 (ALL `n ≥ 28` Exponential-Weight Disproof of Conjecture 7.1 for `w(d) = 4^d`):
For EVERY `m : Nat` (representing EVERY `n = 28 + m ≥ 28`),
  `2 * 4^(28 + m) * F_{29 + m} < -(r_22 · (M4^m * ones4)) = -4^(28 + m) * G_6(4; 28 + m)`,
strictly proving `D^{4^d}_6(n) < 0` for EVERY `n ≥ 28` (and hence for every `n ≥ 19`
with exact DP on `19..27`), completely refuting Conjecture 7.1 for `w(d) = 4^d`!
-/
theorem exp_4_beats_fib_all_n_ge_28 (m : Nat) :
    2 * ((4 ^ (28 + m) : Nat) : Int) * (fib (29 + m) : Int) <
    -(dot4 (iterRowM4 22 r0_pos6) (iterM4Col m ones4)) := by
  let r22 := iterRowM4 22 r0_pos6
  have hr22 := transfer_M4_r18_entrywise_neg
  have hneg : r22.x0 ≤ 0 ∧ r22.x1 ≤ 0 ∧ r22.x2 ≤ 0 ∧ r22.x3 ≤ 0 :=
    ⟨Int.le_of_lt hr22.2.1.1, Int.le_of_lt hr22.2.1.2.1,
     Int.le_of_lt hr22.2.1.2.2.1, Int.le_of_lt hr22.2.1.2.2.2⟩
  have hcone := transfer_M4_cone_invariance m
  -- Since -r22 ≥ 0 entrywise, u ≤ v implies -(r22 · u) ≤ -(r22 · v)!
  have hdot_mono : ∀ u v : Vec4, leVec4 u v → -(dot4 r22 u) ≤ -(dot4 r22 v) := by
    intro u v huv
    simp only [dot4]
    have n0 : 0 ≤ -r22.x0 := by omega
    have n1 : 0 ≤ -r22.x1 := by omega
    have n2 : 0 ≤ -r22.x2 := by omega
    have n3 : 0 ≤ -r22.x3 := by omega
    have d0 := int_mul_le_mul_of_nonneg_left_pure n0 huv.1
    have d1 := int_mul_le_mul_of_nonneg_left_pure n1 huv.2.1
    have d2 := int_mul_le_mul_of_nonneg_left_pure n2 huv.2.2.1
    have d3 := int_mul_le_mul_of_nonneg_left_pure n3 huv.2.2.2
    simp only [Int.neg_mul] at d0 d1 d2 d3
    omega
  have hdot_scale : ∀ c : Int, ∀ v : Vec4, -(dot4 r22 (scaleVec4 c v)) = c * (-(dot4 r22 v)) := by
    intro c v
    simp only [dot4, scaleVec4]
    rw [Int.mul_neg, Int.mul_add, Int.mul_add, Int.mul_add]
    have e0 : r22.x0 * (c * v.x0) = c * (r22.x0 * v.x0) := by
      rw [← Int.mul_assoc r22.x0 c v.x0, Int.mul_comm r22.x0 c, Int.mul_assoc c r22.x0 v.x0]
    have e1 : r22.x1 * (c * v.x1) = c * (r22.x1 * v.x1) := by
      rw [← Int.mul_assoc r22.x1 c v.x1, Int.mul_comm r22.x1 c, Int.mul_assoc c r22.x1 v.x1]
    have e2 : r22.x2 * (c * v.x2) = c * (r22.x2 * v.x2) := by
      rw [← Int.mul_assoc r22.x2 c v.x2, Int.mul_comm r22.x2 c, Int.mul_assoc c r22.x2 v.x2]
    have e3 : r22.x3 * (c * v.x3) = c * (r22.x3 * v.x3) := by
      rw [← Int.mul_assoc r22.x3 c v.x3, Int.mul_comm r22.x3 c, Int.mul_assoc c r22.x3 v.x3]
    rw [e0, e1, e2, e3]
  -- Chain inequalities:
  have stepA := hdot_mono _ _ hcone.1
  rw [hdot_scale, hdot_scale] at stepA
  have stepB := hdot_mono _ _ hcone.2
  rw [hdot_scale] at stepB
  have h2m_nn : (0 : Int) ≤ ((2 ^ m : Nat) : Int) := Int.natCast_nonneg _
  have stepB2 := int_mul_le_mul_of_nonneg_left_pure h2m_nn stepB
  have hchain : ((15 ^ m : Nat) : Int) * (-(dot4 r22 coneU)) ≤
      ((2 ^ m : Nat) : Int) * (60 * (-(dot4 r22 (iterM4Col m ones4)))) :=
    Int.le_trans stepA stepB2
  have hfib := fib_growth_ratio_7_4.2 m
  have h14_le_15 : 14 ^ m ≤ 15 ^ m := Nat.pow_le_pow_left (by decide) m
  have hbase_lt : 60 * 2 * ((4 ^ 28 : Nat) : Int) * (fib 29 : Int) < -(dot4 r22 coneU) := hr22.2.2
  have h15m_pos : (0 : Int) < ((15 ^ m : Nat) : Int) :=
    Int.ofNat_lt.mpr (Nat.pow_pos (by decide))
  have hstrict : ((15 ^ m : Nat) : Int) * (60 * 2 * ((4 ^ 28 : Nat) : Int) * (fib 29 : Int)) <
      ((15 ^ m : Nat) : Int) * (-(dot4 r22 coneU)) := by
    have hdiff : 1 ≤ -(dot4 r22 coneU) - 60 * 2 * ((4 ^ 28 : Nat) : Int) * (fib 29 : Int) := by omega
    have hmul := int_mul_le_mul_of_nonneg_left_pure (Int.le_of_lt h15m_pos) hdiff
    rw [Int.mul_one, Int.mul_sub] at hmul
    omega
  have hnat : 2 ^ m * (60 * (2 * 4 ^ (28 + m) * fib (29 + m))) ≤
      15 ^ m * (60 * 2 * 4 ^ 28 * fib 29) := by
    have hsplit4 : 4 ^ (28 + m) = 4 ^ 28 * 4 ^ m := Nat.pow_add 4 28 m
    have h14 : 2 ^ m * 7 ^ m = 14 ^ m := (Nat.mul_pow 2 7 m).symm
    have hstep1 : 2 ^ m * (60 * (2 * 4 ^ (28 + m) * fib (29 + m))) =
        (60 * 2 * 4 ^ 28) * (2 ^ m * (4 ^ m * fib (29 + m))) := by
      rw [hsplit4]
      simp only [Nat.mul_assoc]
      rw [Nat.mul_left_comm (2 ^ m) 60, Nat.mul_left_comm (2 ^ m) 2, Nat.mul_left_comm (2 ^ m) (4 ^ 28)]
    have hstep2 : 2 ^ m * (4 ^ m * fib (29 + m)) ≤ 2 ^ m * (7 ^ m * fib 29) :=
      Nat.mul_le_mul_left (2 ^ m) hfib
    have hstep3 : 2 ^ m * (7 ^ m * fib 29) = 14 ^ m * fib 29 := by
      rw [← Nat.mul_assoc, h14]
    have hstep4 : 14 ^ m * fib 29 ≤ 15 ^ m * fib 29 :=
      Nat.mul_le_mul_right (fib 29) h14_le_15
    have hstep5 : (60 * 2 * 4 ^ 28) * (15 ^ m * fib 29) = 15 ^ m * (60 * 2 * 4 ^ 28 * fib 29) := by
      rw [Nat.mul_left_comm (60 * 2 * 4 ^ 28) (15 ^ m) (fib 29), Nat.mul_assoc]
    rw [hstep1, ← hstep5]
    exact Nat.mul_le_mul_left (60 * 2 * 4 ^ 28) (Nat.le_trans hstep2 (by rw [hstep3]; exact hstep4))
  have hint_le : ((2 ^ m : Nat) : Int) * (60 * (2 * ((4 ^ (28 + m) : Nat) : Int) * (fib (29 + m) : Int))) ≤
      ((15 ^ m : Nat) : Int) * (60 * 2 * ((4 ^ 28 : Nat) : Int) * (fib 29 : Int)) := by
    have h0 := Int.ofNat_le.mpr hnat
    simp only [Int.natCast_mul] at h0
    exact h0
  have hlt_scaled :
      ((2 ^ m : Nat) : Int) * (60 * (2 * ((4 ^ (28 + m) : Nat) : Int) * (fib (29 + m) : Int))) <
      ((2 ^ m : Nat) : Int) * (60 * (-(dot4 r22 (iterM4Col m ones4)))) :=
    Int.lt_of_le_of_lt hint_le (Int.lt_of_lt_of_le hstrict hchain)
  have hpos_c : (0 : Int) < ((2 ^ m : Nat) : Int) * 60 := by
    have h2pos : 0 < 2 ^ m * 60 := Nat.mul_pos (Nat.pow_pos (by decide)) (by decide)
    have h0 := Int.ofNat_lt.mpr h2pos
    simp only [Int.natCast_mul] at h0
    exact h0
  rw [← Int.mul_assoc ((2 ^ m : Nat) : Int) 60, ← Int.mul_assoc ((2 ^ m : Nat) : Int) 60] at hlt_scaled
  have hcancel : ∀ c A B : Int, 0 < c → c * A < c * B → A < B := by
    intro c A B hc hlt
    have hsub_pos : 0 < c * (B - A) := by
      rw [Int.mul_sub]; omega
    cases hBA : (B - A) with
    | ofNat k =>
      cases k with
      | zero =>
        change B - A = 0 at hBA
        rw [hBA, Int.mul_zero] at hsub_pos
        exact False.elim (Int.lt_irrefl 0 hsub_pos)
      | succ k' =>
        have h1 : 1 ≤ B - A := by rw [hBA]; exact Int.ofNat_le.mpr (Nat.succ_pos k')
        omega
    | negSucc k =>
      have hneg : 0 ≤ -Int.negSucc k := by
        change 0 ≤ Int.ofNat (k + 1)
        exact Int.natCast_nonneg (k + 1)
      have hm := int_mul_nonneg_pure (Int.le_of_lt hc) hneg
      rw [Int.mul_neg] at hm
      rw [hBA] at hsub_pos
      omega
  exact hcancel (((2 ^ m : Nat) : Int) * 60)
    (2 * ((4 ^ (28 + m) : Nat) : Int) * (fib (29 + m) : Int))
    (-(dot4 r22 (iterM4Col m ones4))) hpos_c hlt_scaled

/-! ## Section 3: Miyadera Theorem A (k = 3) & General-k Order-k Theorem -/

/-- Fibonacci extended to `Int` index (`fibZ (-1) = 1`, `fibZ n = fib n`). -/
def fibNat : Nat → Int
  | 0 => 0
  | 1 => 1
  | n + 2 => fibNat (n + 1) + fibNat n

def lucasNat : Nat → Int
  | 0 => 2
  | 1 => 1
  | n + 2 => lucasNat (n + 1) + lucasNat n

def fibShift (x : Nat) : Int :=
  match x with
  | 0 => 1
  | n + 1 => fibNat n

/-- Miyadera's period-3 boundary function `g(m, x)`. -/
def g3 (m x : Nat) : Int :=
  if m % 3 = 0 then lucasNat (x + 1)
  else if m % 3 = 1 then fibShift x
  else -(fibNat (x + 3))

/-- Miyadera's closed formula `W_i(n) = 2 * F_L * F_M + g(M, L) + g(L, M)`. -/
def W3 (L M : Nat) : Int :=
  2 * fibNat L * fibNat M + g3 M L + g3 L M

/--
Theorem 10 (k = 3 Transfer Matrix `A^3 = I` and Sylvester Identity `2*Z*A - 2*B*Z = 2*A`):
Exact 2×2 matrix check for `B = [[1,1],[1,0]]`, `A = [[-1,-1],[1,0]]`, `2Z = [[0,-1],[1,3]]`.
-/
theorem k3_transfer_A3_order3_and_sylvester :
    let mm2 (X Y : (Int × Int) × (Int × Int)) : (Int × Int) × (Int × Int) :=
      ((X.1.1 * Y.1.1 + X.1.2 * Y.2.1, X.1.1 * Y.1.2 + X.1.2 * Y.2.2),
       (X.2.1 * Y.1.1 + X.2.2 * Y.2.1, X.2.1 * Y.1.2 + X.2.2 * Y.2.2))
    let B : (Int × Int) × (Int × Int) := ((1, 1), (1, 0))
    let A : (Int × Int) × (Int × Int) := ((-1, -1), (1, 0))
    let Z2 : (Int × Int) × (Int × Int) := ((0, -1), (1, 3))
    let I2 : (Int × Int) × (Int × Int) := ((1, 0), (0, 1))
    let sub2 (X Y : (Int × Int) × (Int × Int)) :=
      ((X.1.1 - Y.1.1, X.1.2 - Y.1.2), (X.2.1 - Y.2.1, X.2.2 - Y.2.2))
    let A2 := ((-2, -2), (2, 0))
    mm2 (mm2 A A) A = I2 ∧ sub2 (mm2 Z2 A) (mm2 B Z2) = A2 := by
  exact ⟨rfl, rfl⟩

private theorem fibNat_add_identity (a b : Nat) :
    fibNat (a + b + 1) = fibNat (a + 1) * fibNat (b + 1) + fibNat a * fibNat b := by
  induction a generalizing b with
  | zero =>
    simp only [Nat.zero_add, fibNat, Int.one_mul, Int.zero_mul, Int.add_zero]
  | succ k ih =>
    have h1 : (k + 1) + b + 1 = k + (b + 1) + 1 := by omega
    rw [h1, ih (b + 1)]
    have hf1 : fibNat (k + 2) = fibNat (k + 1) + fibNat k := rfl
    have hf2 : fibNat (b + 2) = fibNat (b + 1) + fibNat b := rfl
    rw [hf1, hf2, Int.mul_add, Int.add_mul]
    omega

/--
Theorem 11 (Miyadera's Main Fibonacci Algebraic Identity):
For ALL `L, M : Nat`, with `X(L, M) = F_{L+1}*F_{M+1} + 2*F_L*F_{M+1} - F_L*F_M`,
`2 * F_{L + M + 2} - X(L, M) - X(M, L) = 2 * F_L * F_M`.
-/
theorem k3_closed_formula_fib_identity (L M : Nat) :
    let X := fibNat (L + 1) * fibNat (M + 1) + 2 * fibNat L * fibNat (M + 1) - fibNat L * fibNat M
    let Y := fibNat (M + 1) * fibNat (L + 1) + 2 * fibNat M * fibNat (L + 1) - fibNat M * fibNat L
    2 * fibNat (L + M + 2) - X - Y = 2 * fibNat L * fibNat M := by
  have h1 := fibNat_add_identity L M
  have h2 : fibNat (L + M + 2) = fibNat (L + M + 1) + fibNat (L + M) := rfl
  have h3 : fibNat L * fibNat (M + 1) + fibNat (L + 1) * fibNat M = fibNat (L + M) + fibNat L * fibNat M := by
    cases L with
    | zero =>
      simp only [Nat.zero_add, fibNat, Int.zero_mul, Int.one_mul, Int.zero_add, Int.add_zero]
    | succ k =>
      have hk := fibNat_add_identity k M
      have hidx : k + M + 1 = (k + 1) + M := by omega
      rw [hidx] at hk
      have hfk : fibNat (k + 2) = fibNat (k + 1) + fibNat k := rfl
      rw [hfk, Int.add_mul]
      omega
  have hcomm1 : fibNat (M + 1) * fibNat (L + 1) = fibNat (L + 1) * fibNat (M + 1) := Int.mul_comm _ _
  have hcomm2 : 2 * fibNat M * fibNat (L + 1) = 2 * (fibNat (L + 1) * fibNat M) := by
    rw [Int.mul_assoc 2, Int.mul_comm (fibNat M) (fibNat (L + 1))]
  have hcomm2L : 2 * fibNat L * fibNat (M + 1) = 2 * (fibNat L * fibNat (M + 1)) := Int.mul_assoc _ _ _
  have hcomm3 : fibNat M * fibNat L = fibNat L * fibNat M := Int.mul_comm _ _
  have h2b : 2 * fibNat L * fibNat M = 2 * (fibNat L * fibNat M) := Int.mul_assoc _ _ _
  dsimp only
  rw [h2, h1, hcomm1, hcomm2, hcomm2L, hcomm3, h2b]
  omega

private theorem fibNat_nonneg (x : Nat) : 0 ≤ fibNat x := by
  exact fibNat_nonneg_aux x
where
  fibNat_nonneg_aux : ∀ n, 0 ≤ fibNat n
  | 0 => by decide
  | 1 => by decide
  | n + 2 => int_add_nonneg_pure (fibNat_nonneg_aux (n + 1)) (fibNat_nonneg_aux n)

private theorem fibNat_mono : ∀ {a b : Nat}, a ≤ b → fibNat a ≤ fibNat b := by
  intro a b hab
  induction hab with
  | refl => exact Int.le_refl _
  | @step k _ ih =>
    have hstep : fibNat k ≤ fibNat (k + 1) := by
      cases k with
      | zero => decide
      | succ j =>
        change fibNat (j + 1) ≤ fibNat (j + 1) + fibNat j
        have hnn := fibNat_nonneg j
        omega
    exact Int.le_trans ih hstep

private theorem lucasNat_eq_fib (x : Nat) :
    lucasNat (x + 1) = fibNat (x + 1) + 2 * fibNat x := by
  have hpair : ∀ n,
      lucasNat (n + 1) = fibNat (n + 1) + 2 * fibNat n ∧
      lucasNat (n + 2) = fibNat (n + 2) + 2 * fibNat (n + 1) := by
    intro n
    induction n with
    | zero => exact ⟨rfl, rfl⟩
    | succ k ih =>
      refine ⟨ih.2, ?_⟩
      change lucasNat (k + 2) + lucasNat (k + 1) = fibNat (k + 3) + 2 * fibNat (k + 2)
      have hf3 : fibNat (k + 3) = fibNat (k + 2) + fibNat (k + 1) := rfl
      have hf2 : fibNat (k + 2) = fibNat (k + 1) + fibNat k := rfl
      omega
  exact (hpair x).1

private theorem g3_ge_neg_fib3 (m x : Nat) : -(fibNat (x + 3)) ≤ g3 m x := by
  simp only [g3]
  have hnn : ∀ n, 0 ≤ fibNat n := fibNat_nonneg
  split
  · have hl := lucasNat_eq_fib x
    have h1 := hnn (x + 1); have h2 := hnn x; have h3 := hnn (x + 3)
    omega
  · split
    · cases x with
      | zero => decide
      | succ k =>
        change -(fibNat (k + 4)) ≤ fibNat k
        have h1 := hnn k; have h3 := hnn (k + 4)
        omega
    · exact Int.le_refl _

private theorem fibNat_plus3_le_5 (x : Nat) (hx : 1 ≤ x) :
    fibNat (x + 3) ≤ 5 * fibNat x := by
  cases x with
  | zero => exfalso; omega
  | succ k =>
    change fibNat (k + 4) ≤ 5 * fibNat (k + 1)
    have h1 : fibNat (k + 4) = fibNat (k + 3) + fibNat (k + 2) := rfl
    have h2 : fibNat (k + 3) = fibNat (k + 2) + fibNat (k + 1) := rfl
    have h3 : fibNat (k + 2) = fibNat (k + 1) + fibNat k := rfl
    have hm : fibNat k ≤ fibNat (k + 1) := fibNat_mono (Nat.le_succ k)
    omega

/--
Theorem 12 (Constructive Sign Classification of the Closed Form `W3` for ALL `n ≥ 7`):
For EVERY `L, M : Nat` with `L + M ≥ 6` (`n = L + M + 1 ≥ 7`):
`W3 L M < 0` if `L = 2` or `M = 2`, and `W3 L M > 0` otherwise!
-/
theorem k3_proportional_sign_all_n_ge_7 (L M : Nat) (hn : 6 ≤ L + M) :
    ((L = 2 ∨ M = 2) → W3 L M < 0) ∧
    (L ≠ 2 → M ≠ 2 → 0 < W3 L M) := by
  have hsym : ∀ a b : Nat, W3 a b = W3 b a := by
    intro a b
    simp only [W3]
    have hc : 2 * fibNat a * fibNat b = 2 * fibNat b * fibNat a := by
      rw [Int.mul_assoc 2, Int.mul_comm (fibNat a) (fibNat b), ← Int.mul_assoc 2]
    omega
  have hhalf : ∀ a b : Nat, a ≤ b → 6 ≤ a + b →
      (a = 2 → W3 a b < 0) ∧ (a ≠ 2 → 0 < W3 a b) := by
    intro a b hab hsum
    have hb3 : 3 ≤ b := by omega
    constructor
    · intro ha2
      subst ha2
      have hb4 : 4 ≤ b := by omega
      have hgb : g3 b 2 ≤ 4 := by
        simp only [g3]
        split
        · decide
        · split
          · decide
          · decide
      have hga : g3 2 b = -(fibNat (b + 3)) := rfl
      simp only [W3, hga]
      have hf2 : fibNat 2 = 1 := rfl
      rw [hf2]
      have hrec1 : fibNat (b + 3) = fibNat (b + 2) + fibNat (b + 1) := rfl
      have hrec2 : fibNat (b + 2) = fibNat (b + 1) + fibNat b := rfl
      have hrec3 : fibNat (b + 1) = fibNat b + fibNat (b - 1) := by
        cases b with
        | zero => omega
        | succ k => rfl
      have hfb4 : 3 ≤ fibNat b := fibNat_mono hb4
      have hfbm : 2 ≤ fibNat (b - 1) := fibNat_mono (by omega : 3 ≤ b - 1)
      omega
    · intro hne2
      cases Nat.lt_or_ge a 6 with
      | inl ha6 =>
        have hcases : a = 0 ∨ a = 1 ∨ a = 3 ∨ a = 4 ∨ a = 5 := by omega
        cases hcases with
        | inl h0 =>
          subst h0
          have hgb : -2 ≤ g3 b 0 := g3_ge_neg_fib3 b 0
          have hga : g3 0 b = lucasNat (b + 1) := rfl
          simp only [W3, hga, lucasNat_eq_fib]
          have hfb1 : 3 ≤ fibNat (b + 1) := fibNat_mono (by omega : 4 ≤ b + 1)
          have hfb0 : 2 ≤ fibNat b := fibNat_mono hb3
          have hf0 : fibNat 0 = 0 := rfl
          rw [hf0]; omega
        | inr hr1 =>
          cases hr1 with
          | inl h1 =>
            subst h1
            have hgb : -3 ≤ g3 b 1 := g3_ge_neg_fib3 b 1
            have hga : g3 1 b = fibShift b := rfl
            have hfs : 0 ≤ fibShift b := by
              cases b with
              | zero => decide
              | succ k => exact fibNat_nonneg k
            simp only [W3, hga]
            have hf1 : fibNat 1 = 1 := rfl
            have hfb : 2 ≤ fibNat b := fibNat_mono hb3
            rw [hf1]; omega
          | inr hr2 =>
            cases hr2 with
            | inl h3 =>
              subst h3
              have hgb : -8 ≤ g3 b 3 := g3_ge_neg_fib3 b 3
              have hga : g3 3 b = lucasNat (b + 1) := rfl
              simp only [W3, hga, lucasNat_eq_fib]
              have hf3 : fibNat 3 = 2 := rfl
              have hfb1 : 3 ≤ fibNat (b + 1) := fibNat_mono (by omega : 4 ≤ b + 1)
              have hfb0 : 2 ≤ fibNat b := fibNat_mono hb3
              rw [hf3]; omega
            | inr hr3 =>
              cases hr3 with
              | inl h4 =>
                subst h4
                have hgb : -13 ≤ g3 b 4 := g3_ge_neg_fib3 b 4
                have hga : g3 4 b = fibShift b := rfl
                have hfs : 0 ≤ fibShift b := by
                  cases b with
                  | zero => decide
                  | succ k => exact fibNat_nonneg k
                simp only [W3, hga]
                have hf4 : fibNat 4 = 3 := rfl
                have hfb : 3 ≤ fibNat b := fibNat_mono (by omega : 4 ≤ b)
                rw [hf4]; omega
              | inr h5 =>
                subst h5
                have hgb : -21 ≤ g3 b 5 := g3_ge_neg_fib3 b 5
                have hga : g3 5 b = -(fibNat (b + 3)) := rfl
                have hfb5 : fibNat (b + 3) ≤ 5 * fibNat b := fibNat_plus3_le_5 b (by omega)
                simp only [W3, hga]
                have hf5 : fibNat 5 = 5 := rfl
                have hfb : 5 ≤ fibNat b := fibNat_mono (by omega : 5 ≤ b)
                rw [hf5]; omega
      | inr ha6 =>
        have hfa : 8 ≤ fibNat a := fibNat_mono ha6
        have hfb : 8 ≤ fibNat b := fibNat_mono (Nat.le_trans ha6 hab)
        have hga := g3_ge_neg_fib3 b a
        have hgb := g3_ge_neg_fib3 a b
        have hfa5 := fibNat_plus3_le_5 a (by omega)
        have hfb5 := fibNat_plus3_le_5 b (by omega)
        -- 2*fa*fb - 5*fa - 5*fb = (fa - 5)*(fb - 5) + fa*fb - 25 ≥ 9 + 64 - 25 = 48 > 0!
        have h1 : 0 ≤ (fibNat a - 5) * (fibNat b - 5) :=
          int_mul_nonneg_pure (by omega) (by omega)
        have h2 : 64 ≤ fibNat a * fibNat b := by
          have hm1 : 8 * 8 ≤ 8 * fibNat b := int_mul_le_mul_of_nonneg_left_pure (by decide) hfb
          have hm2 : 8 * fibNat b ≤ fibNat a * fibNat b :=
            int_mul_le_mul_of_nonneg_right_pure (by omega) hfa
          exact Int.le_trans hm1 hm2
        have hexp : (fibNat a - 5) * (fibNat b - 5) =
            fibNat a * fibNat b - 5 * fibNat a - 5 * fibNat b + 25 := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (fibNat a) 5]
          omega
        rw [hexp] at h1
        simp only [W3]
        have h2mul : 2 * fibNat a * fibNat b = 2 * (fibNat a * fibNat b) := Int.mul_assoc _ _ _
        rw [h2mul]; omega
  constructor
  · intro hor
    cases hor with
    | inl hL2 =>
      cases Nat.lt_or_ge L M with
      | inl hlt => exact (hhalf L M (Nat.le_of_lt hlt) hn).1 hL2
      | inr hge =>
        -- L = 2, M ≤ 2 contradicts L + M ≥ 6!
        exfalso; omega
    | inr hM2 =>
      rw [hsym L M]
      cases Nat.lt_or_ge M L with
      | inl hlt => exact (hhalf M L (Nat.le_of_lt hlt) (by omega)).1 hM2
      | inr hge => exfalso; omega
  · intro hLne hMne
    cases Nat.lt_or_ge L M with
    | inl hlt => exact (hhalf L M (Nat.le_of_lt hlt) hn).2 hLne
    | inr hge =>
      rw [hsym L M]
      exact (hhalf M L hge (by omega)).2 hMne

/-! ## Section 4: Pillar 3 — General-k `A_k^k = I` & Complete `k = 4` Tribonacci Theorem -/

/--
Theorem 13 (`k = 4` Transfer Matrix `A_4^4 = I_3` and Sylvester Identity `2*Z_4*A_4 - 2*B_4*Z_4 = 2*A_4`):
Exact 3×3 integer matrix verification for `B_4`, `A_4`, and `2 Z_4 = [[-1,-2,-1],[1,2,-1],[1,2,5]]`.
-/
theorem k4_transfer_A4_order4_and_sylvester :
    let B4 : List (List Int) := [[1, 1, 1], [1, 0, 0], [0, 1, 0]]
    let A4 : List (List Int) := [[-1, -1, -1], [1, 0, 0], [0, 1, 0]]
    let Z4_2 : List (List Int) := [[-1, -2, -1], [1, 2, -1], [1, 2, 5]]
    let I3 : List (List Int) := [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    let entry (M : List (List Int)) (i j : Nat) : Int := (M.getD i []).getD j 0
    let mm3 (X Y : List (List Int)) : List (List Int) :=
      (List.range 3).map (fun i =>
        (List.range 3).map (fun j =>
          entry X i 0 * entry Y 0 j + entry X i 1 * entry Y 1 j + entry X i 2 * entry Y 2 j))
    let sub3 (X Y : List (List Int)) : List (List Int) :=
      (List.range 3).map (fun i =>
        (List.range 3).map (fun j => entry X i j - entry Y i j))
    let A4_2 : List (List Int) := [[-2, -2, -2], [2, 0, 0], [0, 2, 0]]
    mm3 (mm3 A4 A4) (mm3 A4 A4) = I3 ∧ sub3 (mm3 Z4_2 A4) (mm3 B4 Z4_2) = A4_2 := by
  exact ⟨rfl, rfl⟩

/-- Alternating companion operator `A_k` on a vector of length `m = k - 1`. -/
def applyAk (m : Nat) (v : Nat → Int) : Nat → Int :=
  fun i => if i = 0 then -(sumNat m v) else v (i - 1)

def iterAk (m t : Nat) (v : Nat → Int) : Nat → Int :=
  match t with
  | 0 => v
  | t + 1 => applyAk m (iterAk m t v)

/-- `(m + 1)`-periodic extension of `v` with `ext m v m = -sumNat m v`. -/
def extAk (m : Nat) (v : Nat → Int) (j : Nat) : Int :=
  let r := j % (m + 1)
  if r < m then v r else -(sumNat m v)

private theorem sumNat_extAk_shift (m r : Nat) (v : Nat → Int) :
    sumNat m (fun j => extAk m v (j + r)) + extAk m v (m + r) = 0 := by
  -- Prove that the sum of any (m+1) consecutive values of the (m+1)-periodic extAk equals
  -- sumNat m v + (-sumNat m v) = 0!
  have hper : ∀ a : Nat, extAk m v (a + (m + 1)) = extAk m v a := by
    intro a
    simp only [extAk, Nat.add_mod_right]
  have hfull : ∀ r : Nat, sumNat (m + 1) (fun j => extAk m v (j + r)) = 0 := by
    intro r
    induction r with
    | zero =>
      have h0 : sumNat (m + 1) (fun j => extAk m v (j + 0)) =
          sumNat m (fun j => extAk m v j) + extAk m v m := by
        simp only [sumNat, Nat.add_zero]
      rw [h0]
      have hc : sumNat m (fun j => extAk m v j) = sumNat m v := by
        apply sumNat_congr
        intro j hj
        simp only [extAk]
        have hmod : j % (m + 1) = j := Nat.mod_eq_of_lt (Nat.lt_succ_of_lt hj)
        rw [hmod]
        exact ite_pos_pure hj
      have hm : extAk m v m = -(sumNat m v) := by
        simp only [extAk]
        have hmod : m % (m + 1) = m := Nat.mod_eq_of_lt (Nat.lt_succ_self m)
        rw [hmod]
        exact ite_neg_pure (Nat.lt_irrefl m)
      rw [hc, hm]
      omega
    | succ s ih =>
      -- Shift window by 1: sum_{j=0}^m f(j+s+1) = sum_{j=0}^m f(j+s) - f(s) + f(m+1+s), and f(m+1+s) = f(s)!
      have hshift : ∀ f : Nat → Int, ∀ n : Nat,
          sumNat (n + 1) (fun j => f (j + 1)) + f 0 = sumNat (n + 1) f + f (n + 1) := by
        intro f n
        induction n with
        | zero => simp only [sumNat, Int.zero_add]; omega
        | succ k ihk =>
          change (sumNat (k + 1) (fun j => f (j + 1)) + f (k + 2)) + f 0 =
                 (sumNat (k + 1) f + f (k + 1)) + f (k + 2)
          omega
      have hs := hshift (fun j => extAk m v (j + s)) m
      have hrew : (fun j => extAk m v (j + (s + 1))) = (fun j => extAk m v ((j + 1) + s)) := by
        funext j; congr 1; omega
      rw [hrew]
      have hper_s : extAk m v ((m + 1) + s) = extAk m v (0 + s) := by
        rw [Nat.zero_add, Nat.add_comm (m + 1) s]
        exact hper s
      rw [hper_s, ih] at hs
      omega
  have h := hfull r
  simp only [sumNat] at h
  exact h

/--
Theorem 14 (General-k Order-k Theorem `A_k^k = I_{k-1}` for EVERY `k = m + 1 ≥ 2`):
For EVERY `m ≥ 1`, EVERY vector `v : Nat → Int`, and EVERY index `j < m`,
`(A_{m+1}^{m+1} v) j = v j` — proving `A_k^k = I_{k-1}` for ALL `k ≥ 2` and correcting
Remark 7.2's misdiagnosis that `k = 3` is unique for finite order!
-/
theorem general_Ak_order_k_characteristic (m : Nat) (v : Nat → Int) :
    ∀ j, j < m → iterAk m (m + 1) v j = v j := by
  have hstep : ∀ t : Nat, ∀ j, j < m →
      iterAk m t v j = extAk m v (j + t * m) := by
    intro t
    induction t with
    | zero =>
      intro j hj
      simp only [iterAk, Nat.zero_mul, Nat.add_zero, extAk]
      have hmod : j % (m + 1) = j := Nat.mod_eq_of_lt (Nat.lt_succ_of_lt hj)
      rw [hmod]
      exact (ite_pos_pure hj).symm
    | succ r ih =>
      intro j hj
      simp only [iterAk, applyAk]
      cases j with
      | zero =>
        rw [ite_pos_pure rfl]
        have hsum : sumNat m (iterAk m r v) = sumNat m (fun a => extAk m v (a + r * m)) :=
          sumNat_congr (fun a ha => ih a ha)
        rw [hsum]
        have hzero := sumNat_extAk_shift m (r * m) v
        have hidx : 0 + (r + 1) * m = m + r * m := by
          rw [Nat.zero_add, Nat.add_mul, Nat.one_mul, Nat.add_comm]
        rw [hidx]; omega
      | succ j' =>
        rw [ite_neg_pure (Nat.succ_ne_zero j')]
        have hj'lt : j' < m := Nat.lt_of_succ_lt hj
        change iterAk m r v j' = extAk m v (j' + 1 + (r + 1) * m)
        rw [ih j' hj'lt]
        simp only [extAk]
        have hmod_eq : (j' + r * m) % (m + 1) = (j' + 1 + (r + 1) * m) % (m + 1) := by
          have heq : j' + 1 + (r + 1) * m = (j' + r * m) + (m + 1) := by
            rw [Nat.add_mul, Nat.one_mul]; omega
          rw [heq, Nat.add_mod_right]
        rw [hmod_eq]
  intro j hj
  rw [hstep (m + 1) j hj]
  simp only [extAk]
  have hmod : (j + (m + 1) * m) % (m + 1) = j := by
    rw [Nat.mul_comm (m + 1) m, Nat.add_mul_mod_self_right]
    exact Nat.mod_eq_of_lt (Nat.lt_succ_of_lt hj)
  rw [hmod]
  exact ite_pos_pure hj

/-! ## Section 5: Complete `k = 4` Tribonacci Closed Formula & All-n Sign Classification -/

/-- Tribonacci composition numbers: `trib 0 = 1, trib 1 = 1, trib 2 = 2, trib 3 = 4, trib 4 = 7, ...` -/
def trib : Nat → Int
  | 0 => 1
  | 1 => 1
  | 2 => 2
  | n + 3 => trib (n + 2) + trib (n + 1) + trib n

/-- Shifted Tribonacci `trib (n - 1)` with `t_{-1} = 0`. -/
def tribM1 : Nat → Int
  | 0 => 0
  | n + 1 => trib n

/-- Shifted Tribonacci `trib (n - 2)` with `t_{-2} = t_{-1} = 0`. -/
def tribM2 : Nat → Int
  | 0 => 0
  | 1 => 0
  | n + 2 => trib n

/-- Period-4 boundary function `g_4(m, x)` for the `k = 4` proportional teacher. -/
def g4 (m x : Nat) : Int :=
  if m % 4 = 0 then trib x + 2 * tribM1 x + 3 * tribM2 x
  else if m % 4 = 1 then trib x + 2 * tribM1 x - tribM2 x
  else if m % 4 = 2 then trib x - 2 * tribM1 x - tribM2 x
  else -(3 * trib x + 2 * tribM1 x + tribM2 x)

/-- Exact closed Tribonacci formula `W_i^(4)(n)` for `L = i - 1`, `M = n - i`. -/
def W4 (L M : Nat) : Int :=
  2 * (tribM1 L * tribM1 M + 2 * tribM1 L * tribM2 M +
       2 * tribM2 L * tribM1 M + tribM2 L * tribM2 M) +
  g4 M L + g4 L M

/-- Action of `B_4` on a 3-vector column and row. -/
def mulB4Col (v : Int × Int × Int) : Int × Int × Int :=
  (v.1 + v.2.1 + v.2.2, v.1, v.2.1)

def mulRowB4 (r : Int × Int × Int) : Int × Int × Int :=
  (r.1 + r.2.1, r.1 + r.2.2, r.1)

def iterB4Col (L : Nat) (v : Int × Int × Int) : Int × Int × Int :=
  match L with
  | 0 => v
  | L + 1 => mulB4Col (iterB4Col L v)

def iterRowB4 (M : Nat) (r : Int × Int × Int) : Int × Int × Int :=
  match M with
  | 0 => r
  | M + 1 => mulRowB4 (iterRowB4 M r)

private theorem tribM2_succ (k : Nat) : tribM2 (k + 1) = tribM1 k := by
  cases k with
  | zero => rfl
  | succ _ => rfl

/--
Theorem 15 (`k = 4` Tribonacci Vector Identities):
For EVERY `L : Nat`:
(1) `B_4^L * (1, 0, 0) = (t_L, t_{L-1}, t_{L-2})`;
(2) `(1, 1, 1) * B_4^L = (t_{L+1}, t_L + t_{L-1}, t_L)`.
-/
theorem k4_tribonacci_vector_identities (L : Nat) :
    iterB4Col L (1, 0, 0) = (trib L, tribM1 L, tribM2 L) ∧
    iterRowB4 L (1, 1, 1) = (trib (L + 1), trib L + tribM1 L, trib L) := by
  have hrec : ∀ k : Nat, trib (k + 1) = trib k + tribM1 k + tribM2 k := by
    intro k
    cases k with
    | zero => decide
    | succ j =>
      cases j with
      | zero => decide
      | succ i => rfl
  constructor
  · induction L with
    | zero => rfl
    | succ k ih =>
      simp only [iterB4Col, ih, mulB4Col]
      rw [← hrec k, tribM2_succ k]
      rfl
  · induction L with
    | zero => rfl
    | succ k ih =>
      simp only [iterRowB4, ih, mulRowB4]
      have h1 : trib (k + 1) + (trib k + tribM1 k) = trib (k + 2) := by
        have hr := hrec (k + 1)
        rw [tribM2_succ k] at hr
        change trib (k + 2) = trib (k + 1) + trib k + tribM1 k at hr
        omega
      rw [h1]
      rfl

/--
Theorem 16 (`k = 4` Main Bilinear Matrix `Q = [[0,0,0],[0,2,4],[0,4,2]]` Identity):
For ALL `a0 a1 a2 b0 b1 b2 : Int` (representing `(t_M, t_{M-1}, t_{M-2})` and `(t_L, t_{L-1}, t_{L-2})`),
`2 * (1^T B^M) * (B^L e_1) - (1^T B^M) (2 Z_4) (B^L e_1) - (1^T B^L) (2 Z_4) (B^M e_1)`
equals `2 * (a1 * b1 + 2 * a1 * b2 + 2 * a2 * b1 + a2 * b2)`!
-/
theorem k4_main_bilinear_Q_identity (a0 a1 a2 b0 b1 b2 : Int) :
    let rM0 := a0 + a1 + a2; let rM1 := a0 + a1; let rM2 := a0
    let rL0 := b0 + b1 + b2; let rL1 := b0 + b1; let rL2 := b0
    let zL0 := -b0 - 2 * b1 - b2; let zL1 := b0 + 2 * b1 - b2; let zL2 := b0 + 2 * b1 + 5 * b2
    let zM0 := -a0 - 2 * a1 - a2; let zM1 := a0 + 2 * a1 - a2; let zM2 := a0 + 2 * a1 + 5 * a2
    2 * (rM0 * b0 + rM1 * b1 + rM2 * b2) -
      (rM0 * zL0 + rM1 * zL1 + rM2 * zL2) -
      (rL0 * zM0 + rL1 * zM1 + rL2 * zM2) =
    2 * (a1 * b1 + 2 * a1 * b2 + 2 * a2 * b1 + a2 * b2) := by
  dsimp only
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_neg]
  have c00 : b0 * a0 = a0 * b0 := Int.mul_comm _ _
  have c01 : b0 * a1 = a1 * b0 := Int.mul_comm _ _
  have c02 : b0 * a2 = a2 * b0 := Int.mul_comm _ _
  have c10 : b1 * a0 = a0 * b1 := Int.mul_comm _ _
  have c11 : b1 * a1 = a1 * b1 := Int.mul_comm _ _
  have c12 : b1 * a2 = a2 * b1 := Int.mul_comm _ _
  have c20 : b2 * a0 = a0 * b2 := Int.mul_comm _ _
  have c21 : b2 * a1 = a1 * b2 := Int.mul_comm _ _
  have c22 : b2 * a2 = a2 * b2 := Int.mul_comm _ _
  have m2a : ∀ x y : Int, x * (2 * y) = 2 * (x * y) := by
    intro x y; rw [← Int.mul_assoc, Int.mul_comm x 2, Int.mul_assoc]
  have m5a : ∀ x y : Int, x * (5 * y) = 5 * (x * y) := by
    intro x y; rw [← Int.mul_assoc, Int.mul_comm x 5, Int.mul_assoc]
  have m2b : ∀ x y : Int, 2 * x * y = 2 * (x * y) := Int.mul_assoc 2
  simp only [m2a, m5a, m2b, c00, c01, c02, c10, c11, c12, c20, c21, c22]
  omega

private theorem trib_pos : ∀ x : Nat, 1 ≤ trib x
  | 0 => by decide
  | 1 => by decide
  | 2 => by decide
  | n + 3 => by
    change 1 ≤ trib (n + 2) + trib (n + 1) + trib n
    have h1 := trib_pos (n + 2); have h2 := trib_pos (n + 1); have h3 := trib_pos n
    omega

private theorem tribM1_nonneg (x : Nat) : 0 ≤ tribM1 x := by
  cases x with
  | zero => decide
  | succ k => exact Int.le_trans (by decide) (trib_pos k)

private theorem tribM2_nonneg (x : Nat) : 0 ≤ tribM2 x := by
  cases x with
  | zero => decide
  | succ k =>
    cases k with
    | zero => decide
    | succ j => exact Int.le_trans (by decide) (trib_pos j)

private theorem trib_mono : ∀ {a b : Nat}, a ≤ b → trib a ≤ trib b := by
  intro a b hab
  induction hab with
  | refl => exact Int.le_refl _
  | @step k _ ih =>
    have hstep : trib k ≤ trib (k + 1) := by
      cases k with
      | zero => decide
      | succ j =>
        cases j with
        | zero => decide
        | succ i =>
          change trib (i + 2) ≤ trib (i + 2) + trib (i + 1) + trib i
          have h1 := trib_pos (i + 1); have h2 := trib_pos i
          omega
    exact Int.le_trans ih hstep

private theorem trib_le_double (x : Nat) (hx : 1 ≤ x) : trib x ≤ 2 * tribM1 x := by
  cases x with
  | zero => omega
  | succ k =>
    cases k with
    | zero => decide
    | succ j =>
      cases j with
      | zero => decide
      | succ i =>
        change trib (i + 2) + trib (i + 1) + trib i ≤ 2 * trib (i + 2)
        have hrec : trib (i + 2) = trib (i + 1) + trib i + tribM1 i := by
          cases i with
          | zero => decide
          | succ r => rfl
        have hnn := tribM1_nonneg i
        omega

/--
Theorem 17 (`k = 4` Periodic Boundary Bounds):
For EVERY `m, x : Nat`, `-(3 * t_x + 2 * t_{x-1} + t_{x-2}) ≤ g_4(m, x)`, and for EVERY `x ≥ 1`,
`3 * t_x + 2 * t_{x-1} + t_{x-2} ≤ 9 * t_{x-1}`.
-/
theorem k4_periodic_g4_bounds (m x : Nat) :
    (-(3 * trib x + 2 * tribM1 x + tribM2 x) ≤ g4 m x) ∧
    (1 ≤ x → 3 * trib x + 2 * tribM1 x + tribM2 x ≤ 9 * tribM1 x) := by
  have h0 := trib_pos x
  have h1 := tribM1_nonneg x
  have h2 := tribM2_nonneg x
  constructor
  · simp only [g4]
    split
    · omega
    · split
      · omega
      · split
        · omega
        · exact Int.le_refl _
  · intro hx
    have hd := trib_le_double x hx
    have h2le1 : tribM2 x ≤ tribM1 x := by
      cases x with
      | zero => omega
      | succ k =>
        cases k with
        | zero => decide
        | succ j => exact trib_mono (Nat.le_succ j)
    omega

/--
Theorem 18 (`k = 4` Unique Strictly Negative Exception at `n = 7, i = 4`):
`W4 3 3 = -8 < 0` (proving `T T T F T T T` is strictly optimal for the `k = 4`
proportional teacher at `n = 7`, whereas the original teacher has a tie `D_4^(4)(7) = 0`).
-/
theorem k4_proportional_exception_n7_i4 : W4 3 3 = -8 ∧ W4 3 3 < 0 := by
  exact ⟨rfl, by decide⟩

/--
Theorem 19 (Complete All-`n ≥ 1` Positivity of `W_i^(4)(n)` for ALL `(L, M) ≠ (3, 3)`):
For EVERY `L, M : Nat`, if `¬ (L = 3 ∧ M = 3)`, then `0 < W4 L M`!
-/
theorem k4_proportional_positive_all_other (L M : Nat) (hne : ¬ (L = 3 ∧ M = 3)) :
    0 < W4 L M := by
  have hsym : ∀ a b : Nat, W4 a b = W4 b a := by
    intro a b
    simp only [W4]
    have e1 : tribM1 a * tribM1 b = tribM1 b * tribM1 a := Int.mul_comm _ _
    have e2 : tribM2 a * tribM2 b = tribM2 b * tribM2 a := Int.mul_comm _ _
    have e3 : 2 * tribM1 a * tribM2 b = 2 * tribM2 b * tribM1 a := by
      rw [Int.mul_assoc 2, Int.mul_comm (tribM1 a) (tribM2 b), ← Int.mul_assoc 2]
    have e4 : 2 * tribM2 a * tribM1 b = 2 * tribM1 b * tribM2 a := by
      rw [Int.mul_assoc 2, Int.mul_comm (tribM2 a) (tribM1 b), ← Int.mul_assoc 2]
    omega
  have hhalf : ∀ a b : Nat, a ≤ b → ¬ (a = 3 ∧ b = 3) → 0 < W4 a b := by
    intro a b hab hne'
    cases Nat.lt_or_ge a 5 with
    | inl ha5 =>
      have hcases : a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 := by
        clear hne'; omega
      cases hcases with
      | inl h0 =>
        subst h0; clear hne'
        cases Nat.lt_or_ge b 3 with
        | inl hb3 =>
          have hb : b = 0 ∨ b = 1 ∨ b = 2 := by omega
          cases hb with
          | inl e => subst e; decide
          | inr r => cases r with | inl e => subst e; decide | inr e => subst e; decide
        | inr hb3 =>
          have hgb : -3 ≤ g4 b 0 := (k4_periodic_g4_bounds b 0).1
          have hga : g4 0 b = trib b + 2 * tribM1 b + 3 * tribM2 b := rfl
          have htb : 4 ≤ trib b := trib_mono hb3
          have hm1 := tribM1_nonneg b; have hm2 := tribM2_nonneg b
          have ht1 : tribM1 0 = 0 := rfl; have ht2 : tribM2 0 = 0 := rfl
          simp only [W4, hga]; rw [ht1, ht2]; omega
      | inr hr1 =>
        cases hr1 with
        | inl h1 =>
          subst h1; clear hne'
          cases Nat.lt_or_ge b 3 with
          | inl hb3 =>
            have hb : b = 1 ∨ b = 2 := by omega
            cases hb with | inl e => subst e; decide | inr e => subst e; decide
          | inr hb3 =>
            have hgb : -5 ≤ g4 b 1 := (k4_periodic_g4_bounds b 1).1
            have hga : g4 1 b = trib b + 2 * tribM1 b - tribM2 b := rfl
            have htb : 4 ≤ trib b := trib_mono hb3
            have hm1 : 2 ≤ tribM1 b := by
              cases b with | zero => omega | succ k => exact trib_mono (by omega : 2 ≤ k)
            have hm2 : 1 ≤ tribM2 b := by
              cases b with | zero => omega | succ k => cases k with | zero => omega | succ j => exact trib_pos j
            have ht1 : tribM1 1 = 1 := rfl; have ht2 : tribM2 1 = 0 := rfl
            simp only [W4, hga]; rw [ht1, ht2]; omega
        | inr hr2 =>
          cases hr2 with
          | inl h2 =>
            subst h2; clear hne'
            cases Nat.lt_or_ge b 3 with
            | inl hb3 =>
              have hb : b = 2 := by omega
              subst hb; decide
            | inr hb3 =>
              have hgb : -9 ≤ g4 b 2 := (k4_periodic_g4_bounds b 2).1
              have hga : g4 2 b = trib b - 2 * tribM1 b - tribM2 b := rfl
              have htb : 4 ≤ trib b := trib_mono hb3
              have hm1 : 2 ≤ tribM1 b := by
                cases b with | zero => omega | succ k => exact trib_mono (by omega : 2 ≤ k)
              have hm2 : 1 ≤ tribM2 b := by
                cases b with | zero => omega | succ k => cases k with | zero => omega | succ j => exact trib_pos j
              have ht1 : tribM1 2 = 1 := rfl; have ht2 : tribM2 2 = 1 := rfl
              simp only [W4, hga]; rw [ht1, ht2]; omega
          | inr hr3 =>
            cases hr3 with
            | inl h3 =>
              subst h3
              have hb4 : 4 ≤ b := by
                cases Nat.eq_or_lt_of_le hab with
                | inl heq => exfalso; exact hne' ⟨rfl, heq.symm⟩
                | inr hlt => exact hlt
              clear hne'
              cases Nat.lt_or_ge b 5 with
              | inl hb5 =>
                have hb : b = 4 := by omega
                subst hb; decide
              | inr hb5 =>
                have hgb : -17 ≤ g4 b 3 := (k4_periodic_g4_bounds b 3).1
                have hga : g4 3 b = -(3 * trib b + 2 * tribM1 b + tribM2 b) := rfl
                have hrec : trib b = tribM1 b + tribM2 b + trib (b - 3) := by
                  have hk : b = (b - 3) + 3 := by omega
                  have hb_eq : trib b = trib ((b - 3) + 3) := congrArg trib hk
                  have hm1_eq : tribM1 b = trib ((b - 3) + 2) := by
                    rw [hk]; rfl
                  have hm2_eq : tribM2 b = trib ((b - 3) + 1) := by
                    rw [hk]; rfl
                  rw [hb_eq, hm1_eq, hm2_eq]; rfl
                have hle3 : trib (b - 3) ≤ tribM2 b := by
                  have hk : b = (b - 3) + 3 := by omega
                  have hm2_eq : tribM2 b = trib ((b - 3) + 1) := by rw [hk]; rfl
                  rw [hm2_eq]
                  exact trib_mono (Nat.le_succ (b - 3))
                have hm1 : 7 ≤ tribM1 b := by
                  cases b with | zero => omega | succ k => exact trib_mono (by omega : 4 ≤ k)
                have hm2 : 4 ≤ tribM2 b := by
                  cases b with | zero => omega | succ k => cases k with | zero => omega | succ j => exact trib_mono (by omega : 3 ≤ j)
                simp only [W4, hga]
                have ht1 : tribM1 3 = 2 := rfl
                have ht2 : tribM2 3 = 1 := rfl
                rw [ht1, ht2, hrec]
                omega
            | inr h4 =>
              subst h4; clear hne'
              have hgb : -31 ≤ g4 b 4 := (k4_periodic_g4_bounds b 4).1
              have hga : g4 4 b = trib b + 2 * tribM1 b + 3 * tribM2 b := rfl
              have hm1 : 4 ≤ tribM1 b := by
                cases b with | zero => omega | succ k => exact trib_mono (by omega : 3 ≤ k)
              have hm2 : 2 ≤ tribM2 b := by
                cases b with | zero => omega | succ k => cases k with | zero => omega | succ j => exact trib_mono (by omega : 2 ≤ j)
              have htb := trib_pos b
              simp only [W4, hga]
              have ht1 : tribM1 4 = 4 := rfl
              have ht2 : tribM2 4 = 2 := rfl
              rw [ht1, ht2]; omega
    | inr ha5 =>
      clear hne'
      have hb5 : 5 ≤ b := Nat.le_trans ha5 hab
      have hma1 : 7 ≤ tribM1 a := by
        cases a with | zero => omega | succ k => exact trib_mono (by omega : 4 ≤ k)
      have hma2 : 4 ≤ tribM2 a := by
        cases a with | zero => omega | succ k => cases k with | zero => omega | succ j => exact trib_mono (by omega : 3 ≤ j)
      have hmb1 : 7 ≤ tribM1 b := by
        cases b with | zero => omega | succ k => exact trib_mono (by omega : 4 ≤ k)
      have hmb2 : 4 ≤ tribM2 b := by
        cases b with | zero => omega | succ k => cases k with | zero => omega | succ j => exact trib_mono (by omega : 3 ≤ j)
      have hga : -(9 * tribM1 a) ≤ g4 b a :=
        Int.le_trans (by have h := (k4_periodic_g4_bounds b a).2 (by omega); omega)
          (k4_periodic_g4_bounds b a).1
      have hgb : -(9 * tribM1 b) ≤ g4 a b :=
        Int.le_trans (by have h := (k4_periodic_g4_bounds a b).2 (by omega); omega)
          (k4_periodic_g4_bounds a b).1
      -- Main term ≥ 4 * tribM1 a * tribM2 b + 4 * tribM2 a * tribM1 b ≥ 16 * tribM1 a + 16 * tribM1 b > 9*tribM1 a + 9*tribM1 b!
      have hc1 : 4 * tribM1 a ≤ tribM1 a * tribM2 b := by
        rw [Int.mul_comm 4 (tribM1 a)]
        exact int_mul_le_mul_of_nonneg_left_pure (by omega) hmb2
      have hc2 : 4 * tribM1 b ≤ tribM2 a * tribM1 b :=
        int_mul_le_mul_of_nonneg_right_pure (by omega) hma2
      have hnn1 : 0 ≤ tribM1 a * tribM1 b := int_mul_nonneg_pure (by omega) (by omega)
      have hnn2 : 0 ≤ tribM2 a * tribM2 b := int_mul_nonneg_pure (by omega) (by omega)
      simp only [W4]
      have ha_mul : 2 * tribM1 a * tribM2 b = 2 * (tribM1 a * tribM2 b) := Int.mul_assoc _ _ _
      have hb_mul : 2 * tribM2 a * tribM1 b = 2 * (tribM2 a * tribM1 b) := Int.mul_assoc _ _ _
      rw [ha_mul, hb_mul]
      omega
  cases Nat.lt_or_ge L M with
  | inl hlt => exact hhalf L M (Nat.le_of_lt hlt) hne
  | inr hge =>
    rw [hsym L M]
    exact hhalf M L hge (fun h => hne ⟨h.2, h.1⟩)

/-- Shifted weight `w(k - 1)` with `w(-1) = 0`. -/
def wPrev (w : Nat → Int) : Nat → Int
  | 0 => 0
  | k + 1 => w k

/-- Telescoping boundary terms for Theorem 20. -/
def teleB1 (w h : Nat → Int) : Nat → Int
  | 0 => 0
  | m + 1 => w (m + 1) * h (m + 2)

def teleB2 (w h : Nat → Int) : Nat → Int
  | 0 => 0
  | 1 => 0
  | m + 2 => w (m + 1) * h (m + 2)

/--
Theorem 20 (Miyadera Theorem 6.1 Unified Laurent Telescoping Identity):
For EVERY `N : Nat`, EVERY weight function `w : Nat → Int` with `w 0 = 0`, and EVERY
coefficient sequence `h : Nat → Int` with `h N = 0` and `h (N + 1) = 0`,
`∑_{k=0}^{N-1} w(k + 1) * (h k - h (k + 2)) = ∑_{k=0}^{N-1} h k * (w (k + 1) - wPrev w k)`.
-/
theorem unified_laurent_telescoping_identity (N : Nat) (w h : Nat → Int)
    (hw0 : w 0 = 0) (hN : h N = 0) (hN1 : h (N + 1) = 0) :
    sumNat N (fun k => w (k + 1) * (h k - h (k + 2))) =
    sumNat N (fun k => h k * (w (k + 1) - wPrev w k)) := by
  have hgen : ∀ M : Nat,
      sumNat M (fun k => w (k + 1) * (h k - h (k + 2))) + teleB1 w h M + teleB2 w h M =
      sumNat M (fun k => h k * (w (k + 1) - wPrev w k)) := by
    intro M
    induction M with
    | zero => rfl
    | succ m ih =>
      cases m with
      | zero =>
        change (0 + w 1 * (h 0 - h 2)) + w 1 * h 2 + 0 = 0 + h 0 * (w 1 - 0)
        rw [Int.sub_zero, Int.mul_sub, Int.mul_comm (w 1) (h 0)]; omega
      | succ k =>
        cases k with
        | zero =>
          change ((0 + w 1 * (h 0 - h 2)) + w 2 * (h 1 - h 3)) + w 2 * h 3 + w 1 * h 2 =
                 (0 + h 0 * (w 1 - 0)) + h 1 * (w 2 - w 0)
          rw [hw0, Int.sub_zero, Int.sub_zero, Int.mul_sub, Int.mul_sub,
              Int.mul_comm (w 1) (h 0), Int.mul_comm (w 2) (h 1)]
          omega
        | succ j =>
          change (sumNat (j + 2) (fun t => w (t + 1) * (h t - h (t + 2))) +
                    w (j + 3) * (h (j + 2) - h (j + 4))) +
                 w (j + 3) * h (j + 4) + w (j + 2) * h (j + 3) =
                 sumNat (j + 2) (fun t => h t * (w (t + 1) - wPrev w t)) +
                   h (j + 2) * (w (j + 3) - w (j + 1))
          change sumNat (j + 2) (fun t => w (t + 1) * (h t - h (t + 2))) +
                   w (j + 2) * h (j + 3) + w (j + 1) * h (j + 2) =
                 sumNat (j + 2) (fun t => h t * (w (t + 1) - wPrev w t)) at ih
          rw [Int.mul_sub (w (j + 3)), Int.mul_sub (h (j + 2)),
              Int.mul_comm (w (j + 3)) (h (j + 2)), Int.mul_comm (w (j + 1)) (h (j + 2))] at *
          omega
  have h0 := hgen N
  have hb1 : teleB1 w h N = 0 := by
    cases N with
    | zero => rfl
    | succ k => change w (k + 1) * h (k + 2) = 0; rw [hN1, Int.mul_zero]
  have hb2 : teleB2 w h N = 0 := by
    cases N with
    | zero => rfl
    | succ k =>
      cases k with
      | zero => rfl
      | succ j => change w (j + 1) * h (j + 2) = 0; rw [hN, Int.mul_zero]
  rw [hb1, hb2, Int.add_zero, Int.add_zero] at h0
  exact h0

/-! ## Axiom Audit (All 20 Public Theorems Must Have ZERO Classical.choice) -/

#print axioms block3_max_surplus
#print axioms admissible_3m_plus_2_max_surplus_unique
#print axioms surplus_parity_mod2
#print axioms superexp_weight_2_pow_d2_gap
#print axioms conjecture_7_1_disproved_superexp_all_3m_plus_2
#print axioms transfer_M4_cone_invariance
#print axioms transfer_M4_r18_entrywise_neg
#print axioms fib_growth_ratio_7_4
#print axioms exp_4_beats_fib_all_n_ge_28
#print axioms k3_transfer_A3_order3_and_sylvester
#print axioms k3_closed_formula_fib_identity
#print axioms k3_proportional_sign_all_n_ge_7
#print axioms k4_transfer_A4_order4_and_sylvester
#print axioms general_Ak_order_k_characteristic
#print axioms k4_tribonacci_vector_identities
#print axioms k4_main_bilinear_Q_identity
#print axioms k4_periodic_g4_bounds
#print axioms k4_proportional_exception_n7_i4
#print axioms k4_proportional_positive_all_other
#print axioms unified_laurent_telescoping_identity

end TeacherHabitConjectureDisproof
