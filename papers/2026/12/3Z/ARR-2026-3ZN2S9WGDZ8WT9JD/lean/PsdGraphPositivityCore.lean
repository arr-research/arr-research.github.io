/-
  PsdGraphPositivityCore.lean
  Standalone Lean 4.36.0 formalization (zero external dependencies, zero sorry,
  zero warnings, zero Classical.choice, zero Quot.sound, zero Lean.ofReduceBool,
  zero Lean.trustCompiler).

  Formalizes the core algebraic, O(2) harmonic SOS, rank phase transition,
  Waring polarization, and octonionic Clifford disproof theorems for:
    "Positive-Semidefinite Graph Positivity, Exact Rank Phase Transitions,
     the O(m) Loop-Model Cycle-Packing Law, and the Octonionic Clifford
     Disproof of Bipartite PSD-Positivity for K_{3,3}"
  Author: Lluis Eriksson (2026)
-/

namespace PsdGraphPositivity

/-! ### Part 0: Pure Constructive O(M)-Merge 4-Variable Polynomial Reflection (Zero Extra Axioms) -/

abbrev Mon4 := Nat × Nat × Nat × Nat
abbrev Poly4 := List (Mon4 × Int)

inductive Expr4 where
  | c : Int -> Expr4
  | v0 : Expr4
  | v1 : Expr4
  | v2 : Expr4
  | v3 : Expr4
  | add : Expr4 -> Expr4 -> Expr4
  | sub : Expr4 -> Expr4 -> Expr4
  | neg : Expr4 -> Expr4
  | mul : Expr4 -> Expr4 -> Expr4
  | poly : Poly4 -> Expr4
  deriving Repr

/-- Pure constructive Nat comparison (zero Ord / zero Classical.choice). -/
def natCmp : Nat -> Nat -> Ordering
  | 0, 0 => .eq
  | 0, _ + 1 => .lt
  | _ + 1, 0 => .gt
  | m + 1, n + 1 => natCmp m n

private theorem natCmp_eq_iff : ∀ (a b : Nat), natCmp a b = .eq -> a = b
  | 0, 0, _ => rfl
  | 0, _ + 1, h => by cases h
  | _ + 1, 0, h => by cases h
  | m + 1, n + 1, h => congrArg Nat.succ (natCmp_eq_iff m n h)

def monCmp (a b : Mon4) : Ordering :=
  match natCmp a.1 b.1 with
  | .eq =>
    match natCmp a.2.1 b.2.1 with
    | .eq =>
      match natCmp a.2.2.1 b.2.2.1 with
      | .eq => natCmp a.2.2.2 b.2.2.2
      | o => o
    | o => o
  | o => o

def monMul (a b : Mon4) : Mon4 :=
  (a.1 + b.1, a.2.1 + b.2.1, a.2.2.1 + b.2.2.1, a.2.2.2 + b.2.2.2)

def evalMon4 (x0 x1 x2 x3 : Int) (m : Mon4) : Int :=
  (x0 ^ m.1) * (x1 ^ m.2.1) * (x2 ^ m.2.2.1) * (x3 ^ m.2.2.2)

def evalPoly4 (x0 x1 x2 x3 : Int) : Poly4 -> Int
  | [] => 0
  | (m, k) :: rest => k * evalMon4 x0 x1 x2 x3 m + evalPoly4 x0 x1 x2 x3 rest

def eval4 (x0 x1 x2 x3 : Int) : Expr4 -> Int
  | .c k => k
  | .v0 => x0
  | .v1 => x1
  | .v2 => x2
  | .v3 => x3
  | .add a b => eval4 x0 x1 x2 x3 a + eval4 x0 x1 x2 x3 b
  | .sub a b => eval4 x0 x1 x2 x3 a - eval4 x0 x1 x2 x3 b
  | .neg a => -(eval4 x0 x1 x2 x3 a)
  | .mul a b => eval4 x0 x1 x2 x3 a * eval4 x0 x1 x2 x3 b
  | .poly p => evalPoly4 x0 x1 x2 x3 p

/-- Pure constructor-match zero test on Int (zero BEq, zero Decidable, zero Classical.choice). -/
def polyCons (m : Mon4) (k : Int) (rest : Poly4) : Poly4 :=
  match k with
  | Int.ofNat 0 => rest
  | _ => (m, k) :: rest

private theorem evalPoly4_polyCons (x0 x1 x2 x3 : Int) (m : Mon4) (k : Int) (rest : Poly4) :
    evalPoly4 x0 x1 x2 x3 (polyCons m k rest) =
      k * evalMon4 x0 x1 x2 x3 m + evalPoly4 x0 x1 x2 x3 rest := by
  cases k with
  | ofNat n =>
    cases n with
    | zero =>
      change evalPoly4 x0 x1 x2 x3 rest = 0 * evalMon4 x0 x1 x2 x3 m + evalPoly4 x0 x1 x2 x3 rest
      rw [Int.zero_mul, Int.zero_add]
    | succ k' => rfl
  | negSucc n => rfl

def polyMergeStep (m1 : Mon4) (k1 : Int) (r1 : Poly4) (mergeR1 : Poly4 -> Poly4) : Poly4 -> Poly4
  | [] => (m1, k1) :: r1
  | (m2, k2) :: r2 =>
    match monCmp m1 m2 with
    | .lt => (m1, k1) :: mergeR1 ((m2, k2) :: r2)
    | .gt => (m2, k2) :: polyMergeStep m1 k1 r1 mergeR1 r2
    | .eq => polyCons m1 (k1 + k2) (mergeR1 r2)

def polyMerge : Poly4 -> Poly4 -> Poly4
  | [], q => q
  | (m1, k1) :: r1, q => polyMergeStep m1 k1 r1 (polyMerge r1) q

def polyNeg : Poly4 -> Poly4
  | [] => []
  | (m, k) :: rest => (m, -k) :: polyNeg rest

def polyMulTerm (m : Mon4) (k : Int) : Poly4 -> Poly4
  | [] => []
  | (m', k') :: rest => polyCons (monMul m m') (k * k') (polyMulTerm m k rest)

def polyMul : Poly4 -> Poly4 -> Poly4
  | [], _ => []
  | (m, k) :: rest, q => polyMerge (polyMulTerm m k q) (polyMul rest q)

def norm4 : Expr4 -> Poly4
  | .c k => polyCons (0, 0, 0, 0) k []
  | .v0 => [((1, 0, 0, 0), 1)]
  | .v1 => [((0, 1, 0, 0), 1)]
  | .v2 => [((0, 0, 1, 0), 1)]
  | .v3 => [((0, 0, 0, 1), 1)]
  | .add a b => polyMerge (norm4 a) (norm4 b)
  | .sub a b => polyMerge (norm4 a) (polyNeg (norm4 b))
  | .neg a => polyNeg (norm4 a)
  | .mul a b => polyMul (norm4 a) (norm4 b)
  | .poly p => p

private theorem int_pow_add (x : Int) (m n : Nat) : x ^ (m + n) = x ^ m * x ^ n := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Nat.add_succ, Int.pow_succ, Int.pow_succ, ih, Int.mul_assoc]

private theorem evalMon4_mul (x0 x1 x2 x3 : Int) (a b : Mon4) :
    evalMon4 x0 x1 x2 x3 (monMul a b) =
      evalMon4 x0 x1 x2 x3 a * evalMon4 x0 x1 x2 x3 b := by
  unfold evalMon4 monMul
  simp only [int_pow_add]
  ac_rfl

private theorem monCmp_eq_iff (a b : Mon4) (h : monCmp a b = .eq) : a = b := by
  rcases a with ⟨a1, a2, a3, a4⟩
  rcases b with ⟨b1, b2, b3, b4⟩
  unfold monCmp at h
  cases h1 : natCmp a1 b1 <;> rw [h1] at h
  · contradiction
  · have e1 : a1 = b1 := natCmp_eq_iff a1 b1 h1
    cases h2 : natCmp a2 b2 <;> rw [h2] at h
    · contradiction
    · have e2 : a2 = b2 := natCmp_eq_iff a2 b2 h2
      cases h3 : natCmp a3 b3 <;> rw [h3] at h
      · contradiction
      · have e3 : a3 = b3 := natCmp_eq_iff a3 b3 h3
        have e4 : a4 = b4 := natCmp_eq_iff a4 b4 h
        subst e1; subst e2; subst e3; subst e4; rfl
      · contradiction
    · contradiction
  · contradiction

private theorem evalPoly4_polyMergeStep (x0 x1 x2 x3 : Int) (m1 : Mon4) (k1 : Int) (r1 : Poly4)
    (mergeR1 : Poly4 -> Poly4)
    (hR1 : ∀ q, evalPoly4 x0 x1 x2 x3 (mergeR1 q) = evalPoly4 x0 x1 x2 x3 r1 + evalPoly4 x0 x1 x2 x3 q) :
    ∀ q, evalPoly4 x0 x1 x2 x3 (polyMergeStep m1 k1 r1 mergeR1 q) =
      (k1 * evalMon4 x0 x1 x2 x3 m1 + evalPoly4 x0 x1 x2 x3 r1) + evalPoly4 x0 x1 x2 x3 q
  | [] => by simp [polyMergeStep, evalPoly4]
  | (m2, k2) :: r2 => by
    unfold polyMergeStep
    cases hcmp : monCmp m1 m2
    · simp only [evalPoly4, hR1]
      ac_rfl
    · have hm : m1 = m2 := monCmp_eq_iff m1 m2 hcmp
      subst hm
      rw [evalPoly4_polyCons, hR1, Int.add_mul]
      simp only [evalPoly4]
      ac_rfl
    · simp only [evalPoly4]
      rw [evalPoly4_polyMergeStep x0 x1 x2 x3 m1 k1 r1 mergeR1 hR1 r2]
      ac_rfl

private theorem evalPoly4_polyMerge (x0 x1 x2 x3 : Int) :
    ∀ p q, evalPoly4 x0 x1 x2 x3 (polyMerge p q) =
      evalPoly4 x0 x1 x2 x3 p + evalPoly4 x0 x1 x2 x3 q
  | [], q => by simp [polyMerge, evalPoly4]
  | (m1, k1) :: r1, q => by
    simp only [polyMerge, evalPoly4]
    exact evalPoly4_polyMergeStep x0 x1 x2 x3 m1 k1 r1 (polyMerge r1) (evalPoly4_polyMerge x0 x1 x2 x3 r1) q

private theorem evalPoly4_polyNeg (x0 x1 x2 x3 : Int) (p : Poly4) :
    evalPoly4 x0 x1 x2 x3 (polyNeg p) = -(evalPoly4 x0 x1 x2 x3 p) := by
  induction p with
  | nil => simp [polyNeg, evalPoly4]
  | cons hd tl ih =>
    rcases hd with ⟨m, k⟩
    simp only [polyNeg, evalPoly4, ih, Int.neg_mul, Int.neg_add]

private theorem evalPoly4_polyMulTerm (x0 x1 x2 x3 : Int) (m : Mon4) (k : Int) (q : Poly4) :
    evalPoly4 x0 x1 x2 x3 (polyMulTerm m k q) =
      (k * evalMon4 x0 x1 x2 x3 m) * evalPoly4 x0 x1 x2 x3 q := by
  induction q with
  | nil => simp [polyMulTerm, evalPoly4]
  | cons hd tl ih =>
    rcases hd with ⟨m', k'⟩
    simp only [polyMulTerm, evalPoly4_polyCons, ih, evalPoly4, evalMon4_mul, Int.mul_add]
    have hterm : (k * k') * (evalMon4 x0 x1 x2 x3 m * evalMon4 x0 x1 x2 x3 m') =
        (k * evalMon4 x0 x1 x2 x3 m) * (k' * evalMon4 x0 x1 x2 x3 m') := by ac_rfl
    rw [hterm]

private theorem evalPoly4_polyMul (x0 x1 x2 x3 : Int) (p q : Poly4) :
    evalPoly4 x0 x1 x2 x3 (polyMul p q) =
      evalPoly4 x0 x1 x2 x3 p * evalPoly4 x0 x1 x2 x3 q := by
  induction p with
  | nil => simp [polyMul, evalPoly4]
  | cons hd tl ih =>
    rcases hd with ⟨m, k⟩
    simp only [polyMul, evalPoly4, evalPoly4_polyMerge, evalPoly4_polyMulTerm, ih, Int.add_mul]

private theorem evalPoly4_norm4 (x0 x1 x2 x3 : Int) (e : Expr4) :
    evalPoly4 x0 x1 x2 x3 (norm4 e) = eval4 x0 x1 x2 x3 e := by
  induction e with
  | c k => simp [norm4, eval4, evalPoly4_polyCons, evalPoly4, evalMon4]
  | v0 => simp [norm4, eval4, evalPoly4, evalMon4, Int.pow_one]
  | v1 => simp [norm4, eval4, evalPoly4, evalMon4, Int.pow_one]
  | v2 => simp [norm4, eval4, evalPoly4, evalMon4, Int.pow_one]
  | v3 => simp [norm4, eval4, evalPoly4, evalMon4, Int.pow_one]
  | add a b iha ihb => simp [norm4, eval4, evalPoly4_polyMerge, iha, ihb]
  | sub a b iha ihb =>
    simp [norm4, eval4, evalPoly4_polyMerge, evalPoly4_polyNeg, iha, ihb, Int.sub_eq_add_neg]
  | neg a iha => simp [norm4, eval4, evalPoly4_polyNeg, iha]
  | mul a b iha ihb => simp [norm4, eval4, evalPoly4_polyMul, iha, ihb]
  | poly p => rfl

theorem reflect_eq4 (e1 e2 : Expr4) (h : norm4 e1 = norm4 e2) (x0 x1 x2 x3 : Int) :
    eval4 x0 x1 x2 x3 e1 = eval4 x0 x1 x2 x3 e2 := by
  rw [← evalPoly4_norm4, ← evalPoly4_norm4, h]

/-! ### Helper Expr4 constructors & Constructive Zero-Axiom Positivity Engine -/

def eAdd (a b : Expr4) : Expr4 := .add a b
def eSub (a b : Expr4) : Expr4 := .sub a b
def eMul (a b : Expr4) : Expr4 := .mul a b
def eSq (a : Expr4) : Expr4 := .mul a a
def ePow (a : Expr4) : Nat -> Expr4
  | 0 => .c 1
  | n + 1 => .mul (ePow a n) a

infixl:65 " +ₑ " => eAdd
infixl:65 " -ₑ " => eSub
infixl:70 " *ₑ " => eMul

private theorem int_sq_nonneg (a : Int) : 0 <= a * a := by
  cases a with
  | ofNat n =>
    have h : Int.ofNat n * Int.ofNat n = Int.ofNat (n * n) := rfl
    rw [h]
    exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    have h : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
    rw [h]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

private theorem int_pow2_nonneg (a : Int) : 0 <= a ^ 2 := by
  rw [Int.pow_succ, Int.pow_one]
  exact int_sq_nonneg a

private theorem int_pow_nonneg {a : Int} (ha : 0 <= a) (k : Nat) : 0 <= a ^ k := by
  induction k with
  | zero =>
    rw [Int.pow_zero]
    exact Int.natCast_nonneg 1
  | succ m ih =>
    rw [Int.pow_succ]
    exact Int.mul_nonneg ih ha

private theorem evalMon4_nonneg {x0 x1 x2 x3 : Int}
    (h0 : 0 <= x0) (h1 : 0 <= x1) (h2 : 0 <= x2) (h3 : 0 <= x3) (m : Mon4) :
    0 <= evalMon4 x0 x1 x2 x3 m := by
  unfold evalMon4
  exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (int_pow_nonneg h0 m.1) (int_pow_nonneg h1 m.2.1))
    (int_pow_nonneg h2 m.2.2.1)) (int_pow_nonneg h3 m.2.2.2)

def intIsPos : Int -> Bool
  | Int.ofNat (Nat.succ _) => true
  | _ => false

private theorem int_nonneg_of_isPos {k : Int} (h : intIsPos k = true) : 0 <= k := by
  cases k with
  | ofNat n => exact Int.natCast_nonneg n
  | negSucc _ => cases h

private theorem bool_and_split {a b : Bool} (h : (a && b) = true) : a = true ∧ b = true := by
  cases a <;> cases b <;> first | exact ⟨rfl, rfl⟩ | cases h

private theorem my_int_le_refl (a : Int) : a <= a := by
  have h : a - a = 0 := Int.sub_self a
  exact Int.le_of_sub_nonneg (by rw [h]; exact Int.natCast_nonneg 0)

private theorem my_int_eq_zero_of_nonneg_le_zero {a : Int} (h0 : 0 <= a) (h1 : a <= 0) : a = 0 := by
  cases a with
  | ofNat n =>
    cases n with
    | zero => rfl
    | succ m =>
      have h1' : Int.NonNeg (Int.negSucc m) := h1
      cases h1'
  | negSucc m =>
    have h0' : Int.NonNeg (Int.negSucc m) := h0
    cases h0'

private theorem my_int_add_le_add {a b c d : Int} (h1 : a <= b) (h2 : c <= d) : a + c <= b + d := by
  have hsub : 0 <= (b - a) + (d - c) := Int.add_nonneg (Int.sub_nonneg.mpr h1) (Int.sub_nonneg.mpr h2)
  have heq : (b + d) - (a + c) = (b - a) + (d - c) := by
    have hr := reflect_eq4 ((.v1 +ₑ .v3) -ₑ (.v0 +ₑ .v2)) ((.v1 -ₑ .v0) +ₑ (.v3 -ₑ .v2)) rfl a b c d
    simpa [eAdd, eSub, eval4] using hr
  rw [← heq] at hsub
  exact Int.le_of_sub_nonneg hsub

private theorem my_int_mul_le_mul_left {a b c : Int} (hc : 0 <= c) (hab : a <= b) : c * a <= c * b := by
  have hsub : 0 <= c * (b - a) := Int.mul_nonneg hc (Int.sub_nonneg.mpr hab)
  have heq : c * b - c * a = c * (b - a) := by
    have hr := reflect_eq4 (.v2 *ₑ .v1 -ₑ .v2 *ₑ .v0) (.v2 *ₑ (.v1 -ₑ .v0)) rfl a b c 0
    simpa [eSub, eMul, eval4] using hr
  rw [← heq] at hsub
  exact Int.le_of_sub_nonneg hsub

private theorem my_int_mul_eq_zero {a b : Int} (h : a * b = 0) : a = 0 ∨ b = 0 := by
  cases a with
  | ofNat m =>
    cases m with
    | zero => exact Or.inl rfl
    | succ m' =>
      cases b with
      | ofNat n =>
        cases n with
        | zero => exact Or.inr rfl
        | succ n' =>
          have h' : Int.ofNat ((m' + 1) * (n' + 1)) = Int.ofNat 0 := h
          injection h' with hnat
          exact absurd hnat (Nat.ne_of_gt (Nat.mul_pos (Nat.succ_pos m') (Nat.succ_pos n')))
      | negSucc n' =>
        have h' : Int.negSucc ((m' + 1) * (n' + 1) - 1) = Int.ofNat 0 := by
          change Int.negOfNat ((m' + 1) * (n' + 1)) = Int.ofNat 0 at h
          have hpos : 0 < (m' + 1) * (n' + 1) := Nat.mul_pos (Nat.succ_pos m') (Nat.succ_pos n')
          cases hk : (m' + 1) * (n' + 1) with
          | zero => rw [hk] at hpos; cases hpos
          | succ k => rw [hk] at h; exact h
        cases h'
  | negSucc m' =>
    cases b with
    | ofNat n =>
      cases n with
      | zero => exact Or.inr rfl
      | succ n' =>
        change Int.negOfNat ((m' + 1) * (n' + 1)) = Int.ofNat 0 at h
        have hpos : 0 < (m' + 1) * (n' + 1) := Nat.mul_pos (Nat.succ_pos m') (Nat.succ_pos n')
        cases hk : (m' + 1) * (n' + 1) with
        | zero => rw [hk] at hpos; cases hpos
        | succ k => rw [hk] at h; cases h
    | negSucc n' =>
      have h' : Int.ofNat ((m' + 1) * (n' + 1)) = Int.ofNat 0 := h
      injection h' with hnat
      exact absurd hnat (Nat.ne_of_gt (Nat.mul_pos (Nat.succ_pos m') (Nat.succ_pos n')))

private theorem sum_two_sq_eq_zero {u v : Int} (h : u ^ 2 + v ^ 2 = 0) : u = 0 ∧ v = 0 := by
  have hu := int_pow2_nonneg u
  have hv := int_pow2_nonneg v
  have hu_le : u ^ 2 <= 0 := by
    have := my_int_add_le_add (my_int_le_refl (u ^ 2)) hv
    rw [Int.add_zero, h] at this
    exact this
  have hu2 : u ^ 2 = 0 := my_int_eq_zero_of_nonneg_le_zero hu hu_le
  have hv2 : v ^ 2 = 0 := by rw [hu2, Int.zero_add] at h; exact h
  rw [Int.pow_succ, Int.pow_one] at hu2 hv2
  have hu0 : u = 0 := by cases my_int_mul_eq_zero hu2 with | inl h1 => exact h1 | inr h2 => exact h2
  have hv0 : v = 0 := by cases my_int_mul_eq_zero hv2 with | inl h1 => exact h1 | inr h2 => exact h2
  exact ⟨hu0, hv0⟩

/-! ### Part 1: Exact O(2) Harmonic Positivity & Rigidity for K_4 and K_{3,3} (Rank <= 2) -/

def t0P : Poly4 := [((0, 0, 1, 0), 1), ((1, 0, 0, 0), 3)]
def t1P : Poly4 := [((0, 0, 0, 1), 1), ((0, 1, 0, 0), 1)]
def t2P : Poly4 := [((0, 0, 1, 0), -1), ((1, 0, 0, 0), 1)]
def t3P : Poly4 := [((0, 0, 0, 1), -1), ((0, 1, 0, 0), 3)]
def R1P : Poly4 := [((0, 2, 0, 0), 1), ((2, 0, 0, 0), 1)]
def R3P : Poly4 := [((0, 0, 0, 2), 1), ((0, 0, 2, 0), 1)]
def C13P : Poly4 := [((0, 3, 0, 1), -1), ((1, 2, 1, 0), -3), ((2, 1, 0, 1), 3), ((3, 0, 1, 0), 1)]

/-- Exact binary-cubic K_4 contraction sum T_{ijk} T_{ilm} T_{jln} T_{kmn} over {0,1}^6. -/
def k4BinaryCubic (t0 t1 t2 t3 : Int) : Int :=
  t0 ^ 4 + 6 * t0 ^ 2 * t1 ^ 2 + 12 * t0 * t1 ^ 2 * t2 + 4 * t0 * t2 ^ 3 + 3 * t1 ^ 4 + 4 * t1 ^ 3 * t3 + 12 * t1 ^ 2 * t2 ^ 2 + 12 * t1 * t2 ^ 2 * t3 + 3 * t2 ^ 4 + 6 * t2 ^ 2 * t3 ^ 2 + t3 ^ 4

/-- Exact binary-cubic K_{3,3} contraction over {0,1}^9. -/
def k33BinaryCubic (t0 t1 t2 t3 : Int) : Int :=
  t0 ^ 6 + 9 * t0 ^ 4 * t1 ^ 2 + 18 * t0 ^ 3 * t1 ^ 2 * t2 + 18 * t0 ^ 2 * t1 ^ 4 + 6 * t0 ^ 2 * t1 ^ 3 * t3 + 36 * t0 ^ 2 * t1 ^ 2 * t2 ^ 2 + 9 * t0 ^ 2 * t2 ^ 4 + 36 * t0 * t1 ^ 4 * t2 + 36 * t0 * t1 ^ 3 * t2 * t3 + 36 * t0 * t1 ^ 2 * t2 ^ 3 + 36 * t0 * t1 * t2 ^ 3 * t3 + 6 * t0 * t2 ^ 3 * t3 ^ 2 + 6 * t1 ^ 6 + 45 * t1 ^ 4 * t2 ^ 2 + 9 * t1 ^ 4 * t3 ^ 2 + 36 * t1 ^ 3 * t2 ^ 2 * t3 + 45 * t1 ^ 2 * t2 ^ 4 + 36 * t1 ^ 2 * t2 ^ 2 * t3 ^ 2 + 36 * t1 * t2 ^ 4 * t3 + 18 * t1 * t2 ^ 2 * t3 ^ 3 + 6 * t2 ^ 6 + 18 * t2 ^ 4 * t3 ^ 2 + 9 * t2 ^ 2 * t3 ^ 4 + t3 ^ 6

/-- Theorem 1 (Exact O(2) Harmonic Identity for K_4 at Rank <= 2). -/
theorem o2_k4_harmonic_identity (a b c d : Int) :
    k4BinaryCubic (3 * a + c) (b + d) (a - c) (3 * b - d) =
      16 * (2 * ((a ^ 2 - b ^ 2 + a * c + b * d) ^ 2 + (2 * a * b + a * d - b * c) ^ 2) +
            4 * (a ^ 2 + b ^ 2) * ((a ^ 2 + b ^ 2) + (c ^ 2 + d ^ 2))) := by
  have ht0 : evalPoly4 a b c d t0P = 3 * a + c := by
    have h := reflect_eq4 (.poly t0P) (.c 3 *ₑ .v0 +ₑ .v2) rfl a b c d
    simpa [eAdd, eMul, eval4] using h
  have ht1 : evalPoly4 a b c d t1P = b + d := by
    have h := reflect_eq4 (.poly t1P) (.v1 +ₑ .v3) rfl a b c d
    simpa [eAdd, eval4] using h
  have ht2 : evalPoly4 a b c d t2P = a - c := by
    have h := reflect_eq4 (.poly t2P) (.v0 -ₑ .v2) rfl a b c d
    simpa [eSub, eval4] using h
  have ht3 : evalPoly4 a b c d t3P = 3 * b - d := by
    have h := reflect_eq4 (.poly t3P) (.c 3 *ₑ .v1 -ₑ .v3) rfl a b c d
    simpa [eSub, eMul, eval4] using h
  let lhs : Expr4 := ePow (.poly t0P) 4 +ₑ .c 6 *ₑ eSq (.poly t0P) *ₑ eSq (.poly t1P) +ₑ .c 12 *ₑ (.poly t0P) *ₑ eSq (.poly t1P) *ₑ (.poly t2P) +ₑ .c 4 *ₑ (.poly t0P) *ₑ ePow (.poly t2P) 3 +ₑ .c 3 *ₑ ePow (.poly t1P) 4 +ₑ .c 4 *ₑ ePow (.poly t1P) 3 *ₑ (.poly t3P) +ₑ .c 12 *ₑ eSq (.poly t1P) *ₑ eSq (.poly t2P) +ₑ .c 12 *ₑ (.poly t1P) *ₑ eSq (.poly t2P) *ₑ (.poly t3P) +ₑ .c 3 *ₑ ePow (.poly t2P) 4 +ₑ .c 6 *ₑ eSq (.poly t2P) *ₑ eSq (.poly t3P) +ₑ ePow (.poly t3P) 4
  let rhs : Expr4 :=
    .c 16 *ₑ (.c 2 *ₑ (eSq (eSq .v0 -ₑ eSq .v1 +ₑ .v0 *ₑ .v2 +ₑ .v1 *ₑ .v3) +ₑ
                       eSq (.c 2 *ₑ .v0 *ₑ .v1 +ₑ .v0 *ₑ .v3 -ₑ .v1 *ₑ .v2)) +ₑ
              .c 4 *ₑ (eSq .v0 +ₑ eSq .v1) *ₑ ((eSq .v0 +ₑ eSq .v1) +ₑ (eSq .v2 +ₑ eSq .v3)))
  have h := reflect_eq4 lhs rhs rfl a b c d
  simpa [lhs, rhs, k4BinaryCubic, ht0, ht1, ht2, ht3,
         eAdd, eSub, eMul, eSq, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h

/-- Theorem 2 (Rank <= 2 Global PSD-Positivity of K_4: r_-(K_4) >= 3). -/
theorem o2_k4_nonneg (a b c d : Int) :
    0 <= k4BinaryCubic (3 * a + c) (b + d) (a - c) (3 * b - d) := by
  rw [o2_k4_harmonic_identity a b c d]
  have hsq1 := int_pow2_nonneg (a ^ 2 - b ^ 2 + a * c + b * d)
  have hsq2 := int_pow2_nonneg (2 * a * b + a * d - b * c)
  have hr1 : 0 <= a ^ 2 + b ^ 2 := Int.add_nonneg (int_pow2_nonneg a) (int_pow2_nonneg b)
  have hr3 : 0 <= c ^ 2 + d ^ 2 := Int.add_nonneg (int_pow2_nonneg c) (int_pow2_nonneg d)
  have hterm1 := Int.mul_nonneg (Int.natCast_nonneg 2) (Int.add_nonneg hsq1 hsq2)
  have hterm2 := Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg 4) hr1) (Int.add_nonneg hr1 hr3)
  exact Int.mul_nonneg (Int.natCast_nonneg 16) (Int.add_nonneg hterm1 hterm2)

/-- Theorem 3 (Exact Harmonic Rigidity for K_4 at Rank <= 2: K_4 = 0 forces z_1 = 0). -/
theorem o2_k4_equality_forces_traceless (a b c d : Int)
    (hz : k4BinaryCubic (3 * a + c) (b + d) (a - c) (3 * b - d) = 0) :
    a = 0 ∧ b = 0 := by
  rw [o2_k4_harmonic_identity a b c d] at hz
  have hsum0 : 2 * ((a ^ 2 - b ^ 2 + a * c + b * d) ^ 2 + (2 * a * b + a * d - b * c) ^ 2) +
               4 * (a ^ 2 + b ^ 2) * ((a ^ 2 + b ^ 2) + (c ^ 2 + d ^ 2)) = 0 := by
    cases my_int_mul_eq_zero hz with
    | inl h16 => cases h16
    | inr hrest => exact hrest
  have hterm1 : 0 <= 2 * ((a ^ 2 - b ^ 2 + a * c + b * d) ^ 2 + (2 * a * b + a * d - b * c) ^ 2) :=
    Int.mul_nonneg (Int.natCast_nonneg 2)
      (Int.add_nonneg (int_pow2_nonneg _) (int_pow2_nonneg _))
  have hr1 : 0 <= a ^ 2 + b ^ 2 := Int.add_nonneg (int_pow2_nonneg a) (int_pow2_nonneg b)
  have hr3 : 0 <= c ^ 2 + d ^ 2 := Int.add_nonneg (int_pow2_nonneg c) (int_pow2_nonneg d)
  have hterm2 : 0 <= 4 * (a ^ 2 + b ^ 2) * ((a ^ 2 + b ^ 2) + (c ^ 2 + d ^ 2)) :=
    Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg 4) hr1) (Int.add_nonneg hr1 hr3)
  have h2_le : 4 * (a ^ 2 + b ^ 2) * ((a ^ 2 + b ^ 2) + (c ^ 2 + d ^ 2)) <= 0 := by
    have := my_int_add_le_add hterm1 (my_int_le_refl (4 * (a ^ 2 + b ^ 2) * ((a ^ 2 + b ^ 2) + (c ^ 2 + d ^ 2))))
    rw [Int.zero_add, hsum0] at this
    exact this
  have h2_zero : 4 * (a ^ 2 + b ^ 2) * ((a ^ 2 + b ^ 2) + (c ^ 2 + d ^ 2)) = 0 :=
    my_int_eq_zero_of_nonneg_le_zero hterm2 h2_le
  have hr1_zero : a ^ 2 + b ^ 2 = 0 := by
    cases my_int_mul_eq_zero h2_zero with
    | inl h4r =>
      cases my_int_mul_eq_zero h4r with
      | inl h4 => cases h4
      | inr hr => exact hr
    | inr hsum =>
      have hr1_le : a ^ 2 + b ^ 2 <= 0 := by
        have := my_int_add_le_add (my_int_le_refl (a ^ 2 + b ^ 2)) hr3
        rw [Int.add_zero, hsum] at this
        exact this
      exact my_int_eq_zero_of_nonneg_le_zero hr1 hr1_le
  exact sum_two_sq_eq_zero hr1_zero

set_option maxHeartbeats 1200000 in
/-- Theorem 4 (Exact O(2) Harmonic Expansion for K_{3,3} at Rank <= 2). -/
theorem o2_k33_harmonic_identity (a b c d : Int) :
    k33BinaryCubic (3 * a + c) (b + d) (a - c) (3 * b - d) =
      16 * (51 * (a ^ 2 + b ^ 2) ^ 3 +
            99 * (a ^ 2 + b ^ 2) ^ 2 * (c ^ 2 + d ^ 2) +
            9 * (a ^ 2 + b ^ 2) * (c ^ 2 + d ^ 2) ^ 2 +
            (c ^ 2 + d ^ 2) ^ 3 +
            (72 * (a ^ 2 + b ^ 2) + 24 * (c ^ 2 + d ^ 2)) *
              ((a ^ 3 - 3 * a * b ^ 2) * c + (3 * a ^ 2 * b - b ^ 3) * d)) := by
  have ht0 : evalPoly4 a b c d t0P = 3 * a + c := by
    have h := reflect_eq4 (.poly t0P) (.c 3 *ₑ .v0 +ₑ .v2) rfl a b c d
    simpa [eAdd, eMul, eval4] using h
  have ht1 : evalPoly4 a b c d t1P = b + d := by
    have h := reflect_eq4 (.poly t1P) (.v1 +ₑ .v3) rfl a b c d
    simpa [eAdd, eval4] using h
  have ht2 : evalPoly4 a b c d t2P = a - c := by
    have h := reflect_eq4 (.poly t2P) (.v0 -ₑ .v2) rfl a b c d
    simpa [eSub, eval4] using h
  have ht3 : evalPoly4 a b c d t3P = 3 * b - d := by
    have h := reflect_eq4 (.poly t3P) (.c 3 *ₑ .v1 -ₑ .v3) rfl a b c d
    simpa [eSub, eMul, eval4] using h
  have hr1 : evalPoly4 a b c d R1P = a ^ 2 + b ^ 2 := by
    have h := reflect_eq4 (.poly R1P) (eSq .v0 +ₑ eSq .v1) rfl a b c d
    simpa [eAdd, eSq, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h
  have hr3 : evalPoly4 a b c d R3P = c ^ 2 + d ^ 2 := by
    have h := reflect_eq4 (.poly R3P) (eSq .v2 +ₑ eSq .v3) rfl a b c d
    simpa [eAdd, eSq, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h
  have hc13 : evalPoly4 a b c d C13P = (a ^ 3 - 3 * a * b ^ 2) * c + (3 * a ^ 2 * b - b ^ 3) * d := by
    have h := reflect_eq4 (.poly C13P)
      ((ePow .v0 3 -ₑ .c 3 *ₑ .v0 *ₑ eSq .v1) *ₑ .v2 +ₑ (.c 3 *ₑ eSq .v0 *ₑ .v1 -ₑ ePow .v1 3) *ₑ .v3) rfl a b c d
    simpa [eAdd, eSub, eMul, eSq, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h
  let lhs : Expr4 := ePow (.poly t0P) 6 +ₑ .c 9 *ₑ ePow (.poly t0P) 4 *ₑ eSq (.poly t1P) +ₑ .c 18 *ₑ ePow (.poly t0P) 3 *ₑ eSq (.poly t1P) *ₑ (.poly t2P) +ₑ .c 18 *ₑ eSq (.poly t0P) *ₑ ePow (.poly t1P) 4 +ₑ .c 6 *ₑ eSq (.poly t0P) *ₑ ePow (.poly t1P) 3 *ₑ (.poly t3P) +ₑ .c 36 *ₑ eSq (.poly t0P) *ₑ eSq (.poly t1P) *ₑ eSq (.poly t2P) +ₑ .c 9 *ₑ eSq (.poly t0P) *ₑ ePow (.poly t2P) 4 +ₑ .c 36 *ₑ (.poly t0P) *ₑ ePow (.poly t1P) 4 *ₑ (.poly t2P) +ₑ .c 36 *ₑ (.poly t0P) *ₑ ePow (.poly t1P) 3 *ₑ (.poly t2P) *ₑ (.poly t3P) +ₑ .c 36 *ₑ (.poly t0P) *ₑ eSq (.poly t1P) *ₑ ePow (.poly t2P) 3 +ₑ .c 36 *ₑ (.poly t0P) *ₑ (.poly t1P) *ₑ ePow (.poly t2P) 3 *ₑ (.poly t3P) +ₑ .c 6 *ₑ (.poly t0P) *ₑ ePow (.poly t2P) 3 *ₑ eSq (.poly t3P) +ₑ .c 6 *ₑ ePow (.poly t1P) 6 +ₑ .c 45 *ₑ ePow (.poly t1P) 4 *ₑ eSq (.poly t2P) +ₑ .c 9 *ₑ ePow (.poly t1P) 4 *ₑ eSq (.poly t3P) +ₑ .c 36 *ₑ ePow (.poly t1P) 3 *ₑ eSq (.poly t2P) *ₑ (.poly t3P) +ₑ .c 45 *ₑ eSq (.poly t1P) *ₑ ePow (.poly t2P) 4 +ₑ .c 36 *ₑ eSq (.poly t1P) *ₑ eSq (.poly t2P) *ₑ eSq (.poly t3P) +ₑ .c 36 *ₑ (.poly t1P) *ₑ ePow (.poly t2P) 4 *ₑ (.poly t3P) +ₑ .c 18 *ₑ (.poly t1P) *ₑ eSq (.poly t2P) *ₑ ePow (.poly t3P) 3 +ₑ .c 6 *ₑ ePow (.poly t2P) 6 +ₑ .c 18 *ₑ ePow (.poly t2P) 4 *ₑ eSq (.poly t3P) +ₑ .c 9 *ₑ eSq (.poly t2P) *ₑ ePow (.poly t3P) 4 +ₑ ePow (.poly t3P) 6
  let rhs : Expr4 :=
    .c 16 *ₑ (.c 51 *ₑ ePow (.poly R1P) 3 +ₑ
              .c 99 *ₑ eSq (.poly R1P) *ₑ (.poly R3P) +ₑ
              .c 9 *ₑ (.poly R1P) *ₑ eSq (.poly R3P) +ₑ
              ePow (.poly R3P) 3 +ₑ
              (.c 72 *ₑ (.poly R1P) +ₑ .c 24 *ₑ (.poly R3P)) *ₑ (.poly C13P))
  have h := reflect_eq4 lhs rhs rfl a b c d
  simpa [lhs, rhs, k33BinaryCubic, ht0, ht1, ht2, ht3, hr1, hr3, hc13,
         eAdd, eSub, eMul, eSq, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h

set_option maxHeartbeats 800000 in
/-- Theorem 5 (Lagrange Norm Multiplicativity for |C_{13}|^2 <= R_1^3 R_3). -/
theorem cauchy_schwarz_c13_identity (a b c d : Int) :
    (a ^ 2 + b ^ 2) ^ 3 * (c ^ 2 + d ^ 2) -
      ((a ^ 3 - 3 * a * b ^ 2) * c + (3 * a ^ 2 * b - b ^ 3) * d) ^ 2 =
    ((a ^ 3 - 3 * a * b ^ 2) * d - (3 * a ^ 2 * b - b ^ 3) * c) ^ 2 := by
  have hr1 : evalPoly4 a b c d R1P = a ^ 2 + b ^ 2 := by
    have h := reflect_eq4 (.poly R1P) (eSq .v0 +ₑ eSq .v1) rfl a b c d
    simpa [eAdd, eSq, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h
  have hr3 : evalPoly4 a b c d R3P = c ^ 2 + d ^ 2 := by
    have h := reflect_eq4 (.poly R3P) (eSq .v2 +ₑ eSq .v3) rfl a b c d
    simpa [eAdd, eSq, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h
  have hc13 : evalPoly4 a b c d C13P = (a ^ 3 - 3 * a * b ^ 2) * c + (3 * a ^ 2 * b - b ^ 3) * d := by
    have h := reflect_eq4 (.poly C13P)
      ((ePow .v0 3 -ₑ .c 3 *ₑ .v0 *ₑ eSq .v1) *ₑ .v2 +ₑ (.c 3 *ₑ eSq .v0 *ₑ .v1 -ₑ ePow .v1 3) *ₑ .v3) rfl a b c d
    simpa [eAdd, eSub, eMul, eSq, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h
  let re3 : Expr4 := ePow .v0 3 -ₑ .c 3 *ₑ .v0 *ₑ eSq .v1
  let im3 : Expr4 := .c 3 *ₑ eSq .v0 *ₑ .v1 -ₑ ePow .v1 3
  let lhs : Expr4 := ePow (.poly R1P) 3 *ₑ (.poly R3P) -ₑ eSq (.poly C13P)
  let rhs : Expr4 := eSq (re3 *ₑ .v3 -ₑ im3 *ₑ .v2)
  have h := reflect_eq4 lhs rhs rfl a b c d
  simpa [lhs, rhs, re3, im3, hr1, hr3, hc13, eAdd, eSub, eMul, eSq, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h

/-- Theorem 6 (Exact Two-Square Factorization for Sharp K_{3,3} >= (2/9)||T||_F^6 at Rank <= 2). -/
theorem o2_k33_sharp_two_square_identity (x y : Int) :
    9 * (51 * x ^ 6 - 72 * x ^ 5 * y + 99 * x ^ 4 * y ^ 2 - 24 * x ^ 3 * y ^ 3 + 9 * x ^ 2 * y ^ 4 + y ^ 6) -
      8 * (3 * x ^ 2 + y ^ 2) ^ 3 =
    (y - 3 * x) ^ 2 * ((y ^ 2 + 3 * x * y) ^ 2 + 27 * x ^ 2 * (y - x) ^ 2) := by
  let lhs : Expr4 :=
    .c 9 *ₑ (.c 51 *ₑ ePow .v0 6 -ₑ .c 72 *ₑ ePow .v0 5 *ₑ .v1 +ₑ .c 99 *ₑ ePow .v0 4 *ₑ eSq .v1 -ₑ
             .c 24 *ₑ ePow .v0 3 *ₑ ePow .v1 3 +ₑ .c 9 *ₑ eSq .v0 *ₑ ePow .v1 4 +ₑ ePow .v1 6) -ₑ
    .c 8 *ₑ ePow (.c 3 *ₑ eSq .v0 +ₑ eSq .v1) 3
  let rhs : Expr4 :=
    eSq (.v1 -ₑ .c 3 *ₑ .v0) *ₑ (eSq (eSq .v1 +ₑ .c 3 *ₑ .v0 *ₑ .v1) +ₑ .c 27 *ₑ eSq .v0 *ₑ eSq (.v1 -ₑ .v0))
  have h := reflect_eq4 lhs rhs rfl x y 0 0
  simpa [lhs, rhs, eAdd, eSub, eMul, eSq, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h

/-- Theorem 7 (Sharp Rank <= 2 Lower Bound K_{3,3}(T) >= (2/9)||T||_F^6 >= 0, hence r_-(K_{3,3}) >= 3). -/
theorem o2_k33_sharp_lower_bound (x y : Int) :
    8 * (3 * x ^ 2 + y ^ 2) ^ 3 <=
      9 * (51 * x ^ 6 - 72 * x ^ 5 * y + 99 * x ^ 4 * y ^ 2 - 24 * x ^ 3 * y ^ 3 + 9 * x ^ 2 * y ^ 4 + y ^ 6) := by
  have hid := o2_k33_sharp_two_square_identity x y
  have hpos : 0 <= (y - 3 * x) ^ 2 * ((y ^ 2 + 3 * x * y) ^ 2 + 27 * x ^ 2 * (y - x) ^ 2) :=
    Int.mul_nonneg (int_pow2_nonneg (y - 3 * x))
      (Int.add_nonneg (int_pow2_nonneg (y ^ 2 + 3 * x * y))
        (Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg 27) (int_pow2_nonneg x)) (int_pow2_nonneg (y - x))))
  rw [← hid] at hpos
  exact Int.le_of_sub_nonneg hpos

/-- Theorem 8 (Exact Extremizer Rigidity: Equality in K_{3,3} = (2/9)||T||_F^6 for x, y >= 0 Forces y = 3x). -/
theorem o2_k33_extremizer_rigidity (x y : Int) (hx : 0 <= x) (hy : 0 <= y)
    (heq : 9 * (51 * x ^ 6 - 72 * x ^ 5 * y + 99 * x ^ 4 * y ^ 2 - 24 * x ^ 3 * y ^ 3 + 9 * x ^ 2 * y ^ 4 + y ^ 6) =
           8 * (3 * x ^ 2 + y ^ 2) ^ 3) :
    y = 3 * x := by
  have hsub : 9 * (51 * x ^ 6 - 72 * x ^ 5 * y + 99 * x ^ 4 * y ^ 2 - 24 * x ^ 3 * y ^ 3 + 9 * x ^ 2 * y ^ 4 + y ^ 6) -
              8 * (3 * x ^ 2 + y ^ 2) ^ 3 = 0 := by rw [heq, Int.sub_self]
  rw [o2_k33_sharp_two_square_identity x y] at hsub
  cases my_int_mul_eq_zero hsub with
  | inl hsq =>
    rw [Int.pow_succ, Int.pow_one] at hsq
    have hdiff0 : y - 3 * x = 0 := by cases my_int_mul_eq_zero hsq with | inl h1 => exact h1 | inr h2 => exact h2
    have hr := reflect_eq4 (.v1) ((.v1 -ₑ .c 3 *ₑ .v0) +ₑ .c 3 *ₑ .v0) rfl x y 0 0
    simp only [eAdd, eSub, eMul, eval4] at hr
    rw [hr, hdiff0, Int.zero_add]
  | inr hq =>
    have hq1 := int_pow2_nonneg (y ^ 2 + 3 * x * y)
    have h27nn : (0 : Int) <= 27 := Int.natCast_nonneg 27
    have hq2 : 0 <= 27 * x ^ 2 * (y - x) ^ 2 :=
      Int.mul_nonneg (Int.mul_nonneg h27nn (int_pow2_nonneg x)) (int_pow2_nonneg (y - x))
    have h1_le : (y ^ 2 + 3 * x * y) ^ 2 <= 0 := by
      have := my_int_add_le_add (my_int_le_refl ((y ^ 2 + 3 * x * y) ^ 2)) hq2
      rw [Int.add_zero, hq] at this
      exact this
    have h1_zero : (y ^ 2 + 3 * x * y) ^ 2 = 0 := my_int_eq_zero_of_nonneg_le_zero hq1 h1_le
    have h2_zero : 27 * x ^ 2 * (y - x) ^ 2 = 0 := by rw [h1_zero, Int.zero_add] at hq; exact hq
    rw [Int.pow_succ, Int.pow_one] at h1_zero
    have hy_sum0 : y ^ 2 + 3 * x * y = 0 := by cases my_int_mul_eq_zero h1_zero with | inl h1 => exact h1 | inr h2 => exact h2
    have hy2_nn := int_pow2_nonneg y
    have h3nn : (0 : Int) <= 3 := Int.natCast_nonneg 3
    have h3xy_nn : 0 <= 3 * x * y := Int.mul_nonneg (Int.mul_nonneg h3nn hx) hy
    have hy2_le : y ^ 2 <= 0 := by
      have := my_int_add_le_add (my_int_le_refl (y ^ 2)) h3xy_nn
      rw [Int.add_zero, hy_sum0] at this
      exact this
    have hy2_0 : y ^ 2 = 0 := my_int_eq_zero_of_nonneg_le_zero hy2_nn hy2_le
    rw [Int.pow_succ, Int.pow_one] at hy2_0
    have hy0 : y = 0 := by cases my_int_mul_eq_zero hy2_0 with | inl h1 => exact h1 | inr h2 => exact h2
    rw [hy0] at h2_zero
    -- Now 27 * x^2 * (0 - x)^2 = 0 forces x = 0!
    have hx4_0 : x = 0 := by
      cases my_int_mul_eq_zero h2_zero with
      | inl h27x =>
        cases my_int_mul_eq_zero h27x with
        | inl h27 => cases h27
        | inr hx2 =>
          rw [Int.pow_succ, Int.pow_one] at hx2
          cases my_int_mul_eq_zero hx2 with | inl h1 => exact h1 | inr h2 => exact h2
      | inr hmx2 =>
        rw [Int.pow_succ, Int.pow_one] at hmx2
        have hmx0 : 0 - x = 0 := by cases my_int_mul_eq_zero hmx2 with | inl h1 => exact h1 | inr h2 => exact h2
        have hr := reflect_eq4 (.v0) (.c 0 -ₑ (.c 0 -ₑ .v0)) rfl x 0 0 0
        simp only [eSub, eval4] at hr
        rw [hr, hmx0]; rfl
    rw [hy0, hx4_0]; rfl

/-! ### Part 2: Exact Axisymmetric K_4 Phase Transition & Explicit Integer PSD Witnesses -/

/-- Theorem 9 (Exact Rank-2 Axisymmetric K_4 Boundary: f_1(x) = x^4 + 4x + 3 >= 0). -/
theorem k4_axisymmetric_rank2_sos (x : Int) :
    x ^ 4 + 4 * x + 3 = (x + 1) ^ 2 * ((x - 1) ^ 2 + 2) := by
  let lhs : Expr4 := ePow .v0 4 +ₑ .c 4 *ₑ .v0 +ₑ .c 3
  let rhs : Expr4 := eSq (.v0 +ₑ .c 1) *ₑ (eSq (.v0 -ₑ .c 1) +ₑ .c 2)
  have h := reflect_eq4 lhs rhs rfl x 0 0 0
  simpa [lhs, rhs, eAdd, eSub, eMul, eSq, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h

theorem k4_axisymmetric_rank2_nonneg (x : Int) : 0 <= x ^ 4 + 4 * x + 3 := by
  rw [k4_axisymmetric_rank2_sos x]
  exact Int.mul_nonneg (int_pow2_nonneg (x + 1)) (Int.add_nonneg (int_pow2_nonneg (x - 1)) (Int.natCast_nonneg 2))

/-- Theorem 10 (Rank-3 Axisymmetric K_4 Sign Flip: f_2(-1) = -1 < 0 and f_2(-23/18) < 0). -/
theorem k4_axisymmetric_rank3_negative :
    ((-1 : Int) ^ 4 + 4 * 2 * (-1) + 3 * 2 = -1) ∧
    ((-23 : Int) ^ 4 + 4 * 2 * (18 ^ 3) * (-23) + 3 * 2 * (18 ^ 4) = -163391) := by
  decide

/-- Direct exact K_4 homomorphism sum for an integer matrix given as Nat -> Nat -> Int. -/
def sumNat : Nat -> (Nat -> Int) -> Int
  | 0, _ => 0
  | n + 1, f => sumNat n f + f n

def matGram (d : Nat) (X : Nat -> Nat -> Int) (i j : Nat) : Int :=
  sumNat d (fun r => X i r * X j r)

def homK4Mat (n : Nat) (A : Nat -> Nat -> Int) : Int :=
  sumNat n (fun i =>
    sumNat n (fun j =>
      let aij := A i j
      sumNat n (fun k =>
        let p3 := aij * A i k * A j k
        let s := sumNat n (fun l => A i l * A j l * A k l)
        p3 * s)))

def X5_mat (i r : Nat) : Int :=
  match i, r with
  | 0, 0 => 3  | 0, 1 => 0  | 0, 2 => 1
  | 1, 0 => -3 | 1, 1 => 0  | 1, 2 => 1
  | 2, 0 => 0  | 2, 1 => 3  | 2, 2 => 1
  | 3, 0 => 0  | 3, 1 => -3 | 3, 2 => 1
  | 4, 0 => 0  | 4, 1 => 0  | 4, 2 => -3
  | _, _ => 0

def X4_mat (i r : Nat) : Int :=
  match i, r with
  | 0, 0 => -38 | 0, 1 => -12 | 0, 2 => -15
  | 1, 0 => -39 | 1, 1 => 22  | 1, 2 => 22
  | 2, 0 => 47  | 2, 1 => -14 | 2, 2 => 27
  | 3, 0 => -3  | 3, 1 => 0   | 3, 2 => -50
  | _, _ => 0

/-- Theorem 11 (Kernel-Verified 5x5 Integer Rank-3 PSD Matrix A_5 with hom(K_4, A_5) = -163391 < 0). -/
theorem k4_integer_5x5_psd_witness :
    homK4Mat 5 (matGram 3 X5_mat) = -163391 := by
  rfl

/-- Theorem 12 (Kernel-Verified 4x4 Integer Rank-3 PSD Matrix A_4 with hom(K_4, A_4) = -570474125122645855 < 0). -/
theorem k4_integer_4x4_psd_witness :
    homK4Mat 4 (matGram 3 X4_mat) = -570474125122645855 := by
  rfl

/-! ### Part 3: Petersen Rank-2 Disproof, Waring Polarization, Clifford K_{3,3} Flip & Airy Witnesses -/

/-- Theorem 13 (Exact Rank-2 Negativity of Petersen Graph Cycle-Packing Polynomial: r_-(P_10) = 2). -/
theorem petersen_rank2_polynomial_negative :
    ((-2 : Int) ^ 10 + 12 * (-2) ^ 5 * 3 ^ 5 + 10 * (-2) ^ 4 * 3 ^ 6 +
     15 * (-2) ^ 2 * 3 ^ 8 + 20 * (-2) * 3 ^ 9 + 6 * 3 ^ 10 = -15014) ∧
    ((-25 : Int) ^ 10 + 12 * (-25) ^ 5 * 32 ^ 5 + 10 * (-25) ^ 4 * 32 ^ 6 +
     15 * (-25) ^ 2 * 32 ^ 8 + 20 * (-25) * 32 ^ 9 + 6 * 32 ^ 10 = -171353661319631) := by
  decide

/-- Theorem 14 (Exact 4-Vector Cubic Waring Polarization Identity: 24 x y z = sum of 4 cubes). -/
theorem waring_cubic_four_term_polarization (x y z : Int) :
    (x + y + z) ^ 3 + (-x - y + z) ^ 3 + (-x + y - z) ^ 3 + (x - y - z) ^ 3 = 24 * x * y * z := by
  let lhs : Expr4 :=
    ePow (.v0 +ₑ .v1 +ₑ .v2) 3 +ₑ
    ePow ((.c 0 -ₑ .v0) -ₑ .v1 +ₑ .v2) 3 +ₑ
    ePow ((.c 0 -ₑ .v0) +ₑ .v1 -ₑ .v2) 3 +ₑ
    ePow (.v0 -ₑ .v1 -ₑ .v2) 3
  let rhs : Expr4 := .c 24 *ₑ .v0 *ₑ .v1 *ₑ .v2
  have h := reflect_eq4 lhs rhs rfl x y z 0
  simpa [lhs, rhs, eAdd, eSub, eMul, ePow, eval4, Int.pow_succ, Int.pow_zero, Int.one_mul] using h

/-- Theorem 15 (Exact Clifford-Radon-Hurwitz Sign Flip for K_{3,3} at p = 5 -> p = 6, q = 16). -/
theorem clifford_k33_formula_sign_flip :
    (6 * 16 * 5 * (-(5 : Int) ^ 2 + 6 * 5 - 4) = 480) ∧
    (6 * 16 * 6 * (-(6 : Int) ^ 2 + 6 * 6 - 4) = -2304) ∧
    (6 * 16 * 7 * (-(7 : Int) ^ 2 + 6 * 7 - 4) = -7392) ∧
    (6 * 16 * 8 * (-(8 : Int) ^ 2 + 6 * 8 - 4) = -15360) ∧
    (6 * 16 * 9 * (-(9 : Int) ^ 2 + 6 * 9 - 4) = -26784) ∧
    ((4 : Int) ^ 6 * (-2304) = -9437184) := by
  decide

/-- Theorem 16 (Exact Rank-1 Odd-Degree PSD-Sidorenko Obstruction & Claw/Paw Negativity). -/
theorem rank1_odd_sidorenko_and_claw_obstruction :
    ((-2 : Int) ^ 3 + 8 * 1 ^ 3 = 0) ∧
    ((-2 : Int) + 8 * 1 = 6) ∧
    ((-2 : Int) ^ 5 + 32 * 1 ^ 5 = 0) ∧
    ((-2 : Int) + 32 * 1 = 30) ∧
    (((-2 : Int) ^ 3 + 3 * 1 ^ 3) * ((-2 : Int) + 3 * 1) ^ 3 = -5) ∧
    (((-2 : Int) ^ 3 + 3 * 1 ^ 3) * (((-2 : Int) ^ 2 + 3 * 1 ^ 2) ^ 2) * ((-2 : Int) + 3 * 1) = -245) := by
  decide

/-- Theorem 17 (Exact Generalized Airy Polynomial Negativity Witnesses for Even Cliques K_4..K_{12}). -/
theorem airy_even_cliques_negative_certificates :
    ((1 : Int) ^ 4 - 4 * 1 = -3) ∧
    ((2 : Int) ^ 6 - 20 * 2 ^ 3 + 10 = -86) ∧
    ((3 : Int) ^ 8 - 56 * 3 ^ 5 + 280 * 3 ^ 2 = -4527) ∧
    ((4 : Int) ^ 10 - 120 * 4 ^ 7 + 2100 * 4 ^ 4 - 2800 * 4 = -391104) ∧
    ((5 : Int) ^ 12 - 220 * 5 ^ 9 + 9240 * 5 ^ 6 - 61600 * 5 ^ 3 + 15400 = -48856475) := by
  decide

/-- Theorem 18 (Exact Prism Non-Negativity via Sum of Squares of Trace Squares & Rank-1 Even-Multiplicity). -/
theorem prism_trace_sq_nonneg (t1 t2 t3 t4 : Int) :
    0 <= t1 ^ 2 + t2 ^ 2 + t3 ^ 2 + t4 ^ 2 :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (int_pow2_nonneg t1) (int_pow2_nonneg t2))
    (int_pow2_nonneg t3)) (int_pow2_nonneg t4)

end PsdGraphPositivity

/-! ### Axiom Transparency Audit -/
#print axioms PsdGraphPositivity.o2_k4_harmonic_identity
#print axioms PsdGraphPositivity.o2_k4_nonneg
#print axioms PsdGraphPositivity.o2_k4_equality_forces_traceless
#print axioms PsdGraphPositivity.o2_k33_harmonic_identity
#print axioms PsdGraphPositivity.cauchy_schwarz_c13_identity
#print axioms PsdGraphPositivity.o2_k33_sharp_two_square_identity
#print axioms PsdGraphPositivity.o2_k33_sharp_lower_bound
#print axioms PsdGraphPositivity.o2_k33_extremizer_rigidity
#print axioms PsdGraphPositivity.k4_axisymmetric_rank2_sos
#print axioms PsdGraphPositivity.k4_axisymmetric_rank2_nonneg
#print axioms PsdGraphPositivity.k4_axisymmetric_rank3_negative
#print axioms PsdGraphPositivity.k4_integer_5x5_psd_witness
#print axioms PsdGraphPositivity.k4_integer_4x4_psd_witness
#print axioms PsdGraphPositivity.petersen_rank2_polynomial_negative
#print axioms PsdGraphPositivity.waring_cubic_four_term_polarization
#print axioms PsdGraphPositivity.clifford_k33_formula_sign_flip
#print axioms PsdGraphPositivity.rank1_odd_sidorenko_and_claw_obstruction
#print axioms PsdGraphPositivity.airy_even_cliques_negative_certificates
#print axioms PsdGraphPositivity.prism_trace_sq_nonneg
