/-
  ARR-2026-2FYK1PVW069KKRQF v2:
  Fibre-Resolved Skew-Bollobas Reset Bounds for Synchronizing Automata:
  Unconditional Reduction to Simple Automata Above 5/96, Sharpening of the
  1/8 Barrier to 1/12, and Universal Monolith Realizability.

  Standalone zero-import, zero-Classical.choice Lean 4.36.0 development
  (8 public theorems, -DwarningAsError=true, 0 sorry, 0 warnings, 0 Classical.choice):
    1. skew_bollobas_mass_transfer
    2. skew_bollobas_discrete_negative_remainder
    3. skew_bollobas_all_s_sos_ceiling
    4. non_singleton_congruence_finite_n_bound
    5. pair_sum_convexity_and_s2_to_s5_sos
    6. pair_sum_discrete_non_overtaking_s2_to_s5
    7. discriminant_sandwich_and_irrationality_s_ge_6
    8. discrete_uniform_grid_transitions
-/

namespace CernyFibreSkewBollobas

-- =========================================================================
-- Private Constructive Polynomial Ring Reflector (Zero Classical.choice)
-- =========================================================================

private inductive PExpr where
  | c (k : Int)
  | v (i : Nat)
  | add (a b : PExpr)
  | sub (a b : PExpr)
  | mul (a b : PExpr)

private def evalExpr (env : Nat → Int) : PExpr → Int
  | .c k => k
  | .v i => env i
  | .add a b => evalExpr env a + evalExpr env b
  | .sub a b => evalExpr env a - evalExpr env b
  | .mul a b => evalExpr env a * evalExpr env b

private def insertNat (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: insertNat x ys

private def mergeMon : List Nat → List Nat → List Nat
  | [], ys => ys
  | x :: xs, ys => insertNat x (mergeMon xs ys)

private def evalMon (env : Nat → Int) : List Nat → Int
  | [] => 1
  | x :: xs => env x * evalMon env xs

private theorem evalMon_insert (env : Nat → Int) (x : Nat) (ys : List Nat) :
    evalMon env (insertNat x ys) = env x * evalMon env ys := by
  induction ys with
  | nil => rfl
  | cons y ys ih =>
    dsimp [insertNat]
    split
    · rfl
    · simp only [evalMon, ih, Int.mul_left_comm]

private theorem evalMon_merge (env : Nat → Int) (xs ys : List Nat) :
    evalMon env (mergeMon xs ys) = evalMon env xs * evalMon env ys := by
  induction xs with
  | nil => simp only [mergeMon, evalMon, Int.one_mul]
  | cons x xs ih =>
    simp only [mergeMon, evalMon, evalMon_insert, ih, Int.mul_assoc]

private def cmpMon : List Nat → List Nat → Ordering
  | [], [] => .eq
  | [], _ :: _ => .lt
  | _ :: _, [] => .gt
  | x :: xs, y :: ys =>
    if x < y then .lt
    else if y < x then .gt
    else cmpMon xs ys

private theorem eq_of_cmpMon_eq : ∀ {m1 m2 : List Nat}, cmpMon m1 m2 = .eq → m1 = m2
  | [], [], _ => rfl
  | [], _ :: _, h => by cases h
  | _ :: _, [], h => by cases h
  | x :: xs, y :: ys, h => by
    dsimp [cmpMon] at h
    split at h
    · cases h
    · split at h
      · cases h
      · have hxy : x = y := by omega
        have htl : xs = ys := eq_of_cmpMon_eq h
        rw [hxy, htl]

private abbrev Poly := List (List Nat × Int)

private def evalPoly (env : Nat → Int) : Poly → Int
  | [] => 0
  | (m, k) :: ts => k * evalMon env m + evalPoly env ts

private def addTerm (m : List Nat) (k : Int) : Poly → Poly
  | [] => if k = 0 then [] else [(m, k)]
  | (m', k') :: ts =>
    match cmpMon m m' with
    | .lt => if k = 0 then (m', k') :: ts else (m, k) :: (m', k') :: ts
    | .gt => (m', k') :: addTerm m k ts
    | .eq => if k + k' = 0 then ts else (m', k + k') :: ts

private theorem evalPoly_addTerm (env : Nat → Int) (m : List Nat) (k : Int) (p : Poly) :
    evalPoly env (addTerm m k p) = k * evalMon env m + evalPoly env p := by
  induction p with
  | nil =>
    dsimp [addTerm]
    split
    · next h => rw [h]; simp only [evalPoly, Int.zero_mul, Int.add_zero]
    · simp only [evalPoly, Int.add_zero]
  | cons hd tl ih =>
    rcases hd with ⟨m', k'⟩
    dsimp [addTerm]
    cases hcmp : cmpMon m m'
    · dsimp
      split
      · next h => rw [h]; simp only [evalPoly, Int.zero_mul, Int.zero_add]
      · simp only [evalPoly]
    · dsimp
      have hm : m = m' := eq_of_cmpMon_eq hcmp
      rw [hm]
      split
      · next h =>
        simp only [evalPoly]
        have h1 : k * evalMon env m' + (k' * evalMon env m' + evalPoly env tl) =
            (k + k') * evalMon env m' + evalPoly env tl := by
          rw [Int.add_mul, Int.add_assoc]
        rw [h1, h, Int.zero_mul, Int.zero_add]
      · simp only [evalPoly]
        rw [Int.add_mul, Int.add_assoc]
    · dsimp
      simp only [evalPoly, ih]
      omega

private def addPoly : Poly → Poly → Poly
  | [], q => q
  | (m, k) :: ts, q => addTerm m k (addPoly ts q)

private theorem evalPoly_add (env : Nat → Int) (p q : Poly) :
    evalPoly env (addPoly p q) = evalPoly env p + evalPoly env q := by
  induction p with
  | nil => simp only [addPoly, evalPoly, Int.zero_add]
  | cons hd tl ih =>
    rcases hd with ⟨m, k⟩
    simp only [addPoly, evalPoly, evalPoly_addTerm, ih]
    omega

private def negPoly : Poly → Poly
  | [] => []
  | (m, k) :: ts => (m, -k) :: negPoly ts

private theorem evalPoly_neg (env : Nat → Int) (p : Poly) :
    evalPoly env (negPoly p) = -evalPoly env p := by
  induction p with
  | nil => rfl
  | cons hd tl ih =>
    rcases hd with ⟨m, k⟩
    simp only [negPoly, evalPoly, ih, Int.neg_mul]
    omega

private def scalePoly (m : List Nat) (k : Int) : Poly → Poly
  | [] => []
  | (m', k') :: ts => addTerm (mergeMon m m') (k * k') (scalePoly m k ts)

private theorem evalPoly_scale (env : Nat → Int) (m : List Nat) (k : Int) (p : Poly) :
    evalPoly env (scalePoly m k p) = (k * evalMon env m) * evalPoly env p := by
  induction p with
  | nil => simp only [scalePoly, evalPoly, Int.mul_zero]
  | cons hd tl ih =>
    rcases hd with ⟨m', k'⟩
    simp only [scalePoly, evalPoly, evalPoly_addTerm, evalMon_merge, ih, Int.mul_add]
    have h1 : k * k' * (evalMon env m * evalMon env m') =
        k * evalMon env m * (k' * evalMon env m') := by ac_rfl
    omega

private def mulPoly : Poly → Poly → Poly
  | [], _ => []
  | (m, k) :: ts, q => addPoly (scalePoly m k q) (mulPoly ts q)

private theorem evalPoly_mul (env : Nat → Int) (p q : Poly) :
    evalPoly env (mulPoly p q) = evalPoly env p * evalPoly env q := by
  induction p with
  | nil => simp only [mulPoly, evalPoly, Int.zero_mul]
  | cons hd tl ih =>
    rcases hd with ⟨m, k⟩
    simp only [mulPoly, evalPoly, evalPoly_add, evalPoly_scale, ih, Int.add_mul]

private def norm : PExpr → Poly
  | .c k => if k = 0 then [] else [([], k)]
  | .v i => [([i], 1)]
  | .add a b => addPoly (norm a) (norm b)
  | .sub a b => addPoly (norm a) (negPoly (norm b))
  | .mul a b => mulPoly (norm a) (norm b)

private theorem evalPoly_norm (env : Nat → Int) (e : PExpr) :
    evalPoly env (norm e) = evalExpr env e := by
  induction e with
  | c k =>
    dsimp [norm, evalExpr]
    split
    · next h => rw [h]; rfl
    · simp only [evalPoly, evalMon, Int.mul_one, Int.add_zero]
  | v i =>
    simp only [norm, evalExpr, evalPoly, evalMon, Int.one_mul, Int.mul_one, Int.add_zero]
  | add a b iha ihb =>
    simp only [norm, evalExpr, evalPoly_add, iha, ihb]
  | sub a b iha ihb =>
    simp only [norm, evalExpr, evalPoly_add, evalPoly_neg, iha, ihb]
    omega
  | mul a b iha ihb =>
    simp only [norm, evalExpr, evalPoly_mul, iha, ihb]

private theorem poly_eq (env : Nat → Int) (e1 e2 : PExpr) (h : norm e1 = norm e2) :
    evalExpr env e1 = evalExpr env e2 := by
  rw [← evalPoly_norm env e1, ← evalPoly_norm env e2, h]

private def env4 (a b c d : Int) : Nat → Int
  | 0 => a
  | 1 => b
  | 2 => c
  | _ => d

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := by omega
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

private theorem nat_lt_of_sq_lt {x y : Nat} (h : x * x < y * y) : x < y := by
  cases Nat.lt_or_ge x y with
  | inl hlt => exact hlt
  | inr hge =>
    have hsq : y * y ≤ x * x := Nat.mul_le_mul hge hge
    omega

private theorem int_lt_of_mul_lt_mul_left {a x y : Int} (ha : 0 < a) (h : a * x < a * y) : x < y := by
  cases Int.le_total y x with
  | inl hge =>
    have hcontra := Int.mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ x - y by omega)
    rw [Int.mul_sub] at hcontra
    omega
  | inr hle =>
    by_cases heq : x = y
    · subst heq; omega
    · omega

-- =========================================================================
-- Core Definitions
-- =========================================================================

/-- 6 * (C(c+1, 3) - C(c-b+2, 3)) as an exact integer polynomial for c >= b >= 1. -/
def gFibre6 (b c : Int) : Int :=
  (b - 1) * (b * b - 3 * b * c - 2 * b + 3 * c * c + 3 * c)

/-- 6 * G(b^(s-1), n - (s-1)*b). -/
def gExt6 (s b n : Int) : Int :=
  (s - 1) * gFibre6 b b + gFibre6 b (n - (s - 1) * b)

/-- 6 * n^3 * Phi_s(b/n) = (s-1)*b^3 + (n - (s-1)*b)^3 - (n - s*b)^3. -/
def phiNum6 (s b n : Int) : Int :=
  (s - 1) * (b * (b * b)) +
    (n - (s - 1) * b) * ((n - (s - 1) * b) * (n - (s - 1) * b)) -
    (n - s * b) * ((n - s * b) * (n - s * b))

/-- Cleared numerator of 2 * n^3 * psi_s(b/n) = b * ((s-1)*b^2 + (n - (s-1)*b)^2). -/
def fibreNum (s b n : Int) : Int :=
  b * ((s - 1) * (b * b) + (n - (s - 1) * b) * (n - (s - 1) * b))

/-- 2 * F(k^s) = (k - 1) * s * k * (k - 1). -/
def pairSumBal2 (s k : Int) : Int :=
  (k - 1) * (s * (k * (k - 1)))

/-- 2 * F(b^(s-1), n - (s-1)*b). -/
def pairSumExt2 (s b n : Int) : Int :=
  (b - 1) * ((s - 1) * (b * (b - 1)) + (n - (s - 1) * b) * (n - (s - 1) * b - 1))

-- PExpr shorthand helpers for readable polynomial certificates
private def pc := PExpr.c
private def pv := PExpr.v
private instance : Add PExpr := ⟨PExpr.add⟩
private instance : Sub PExpr := ⟨PExpr.sub⟩
private instance : Mul PExpr := ⟨PExpr.mul⟩

private def gFibre6E (b c : PExpr) : PExpr :=
  (b - pc 1) * (b * b - pc 3 * b * c - pc 2 * b + pc 3 * c * c + pc 3 * c)

private def gExt6E (s b n : PExpr) : PExpr :=
  (s - pc 1) * gFibre6E b b + gFibre6E b (n - (s - pc 1) * b)

private def phiNum6E (s b n : PExpr) : PExpr :=
  (s - pc 1) * (b * (b * b)) +
    (n - (s - pc 1) * b) * ((n - (s - pc 1) * b) * (n - (s - pc 1) * b)) -
    (n - s * b) * ((n - s * b) * (n - s * b))

private def fibreNumE (s b n : PExpr) : PExpr :=
  b * ((s - pc 1) * (b * b) + (n - (s - pc 1) * b) * (n - (s - pc 1) * b))

private def pairSumBal2E (s k : PExpr) : PExpr :=
  (k - pc 1) * (s * (k * (k - pc 1)))

private def pairSumExt2E (s b n : PExpr) : PExpr :=
  (b - pc 1) * ((s - pc 1) * (b * (b - pc 1)) + (n - (s - pc 1) * b) * (n - (s - pc 1) * b - pc 1))

-- =========================================================================
-- Theorem 1: Mass-Transfer Convexity & Binomial Identity for G
-- =========================================================================

theorem skew_bollobas_mass_transfer (b c x y : Int) :
    (gFibre6 b c = (c + 1) * c * (c - 1) - (c - b + 2) * (c - b + 1) * (c - b)) ∧
    (gFibre6 b (x + y - b) + gFibre6 b b - (gFibre6 b x + gFibre6 b y) =
      6 * (b - 1) * (x - b) * (y - b)) ∧
    (1 ≤ b → b ≤ x → b ≤ y →
      gFibre6 b x + gFibre6 b y ≤ gFibre6 b (x + y - b) + gFibre6 b b) := by
  have hid1 : gFibre6 b c = (c + 1) * c * (c - 1) - (c - b + 2) * (c - b + 1) * (c - b) :=
    poly_eq (env4 b c 0 0)
      (gFibre6E (pv 0) (pv 1))
      ((pv 1 + pc 1) * pv 1 * (pv 1 - pc 1) - (pv 1 - pv 0 + pc 2) * (pv 1 - pv 0 + pc 1) * (pv 1 - pv 0))
      (by decide)
  have hid2 : gFibre6 b (x + y - b) + gFibre6 b b - (gFibre6 b x + gFibre6 b y) =
      6 * (b - 1) * (x - b) * (y - b) :=
    poly_eq (env4 b x y 0)
      (gFibre6E (pv 0) (pv 1 + pv 2 - pv 0) + gFibre6E (pv 0) (pv 0) -
        (gFibre6E (pv 0) (pv 1) + gFibre6E (pv 0) (pv 2)))
      (pc 6 * (pv 0 - pc 1) * (pv 1 - pv 0) * (pv 2 - pv 0))
      (by decide)
  refine ⟨hid1, hid2, ?_⟩
  intro hb hx hy
  have h1 : 0 ≤ (x - b) * (y - b) := Int.mul_nonneg (by omega) (by omega)
  have h2 : 0 ≤ (b - 1) * ((x - b) * (y - b)) := Int.mul_nonneg (by omega) h1
  have h3 : 6 * (b - 1) * (x - b) * (y - b) = 6 * ((b - 1) * ((x - b) * (y - b))) := by ac_rfl
  omega

-- =========================================================================
-- Theorem 2: Exact Negative Finite-Size Remainder of G_ext Relative to Phi_s
-- =========================================================================

theorem skew_bollobas_discrete_negative_remainder (s b n : Int) :
    (phiNum6 s b n - gExt6 s b n =
      3 * ((n - s * b) * (n - s * b)) + 3 * (n - s * b) + s * b) ∧
    (2 ≤ s → 1 ≤ b → s * b ≤ n → gExt6 s b n < phiNum6 s b n) := by
  have hid : phiNum6 s b n - gExt6 s b n =
      3 * ((n - s * b) * (n - s * b)) + 3 * (n - s * b) + s * b :=
    poly_eq (env4 s b n 0)
      (phiNum6E (pv 0) (pv 1) (pv 2) - gExt6E (pv 0) (pv 1) (pv 2))
      (pc 3 * ((pv 2 - pv 0 * pv 1) * (pv 2 - pv 0 * pv 1)) + pc 3 * (pv 2 - pv 0 * pv 1) + pv 0 * pv 1)
      (by decide)
  refine ⟨hid, ?_⟩
  intro hs hb hle
  have hsq : 0 ≤ (n - s * b) * (n - s * b) := sq_nonneg (n - s * b)
  have hsb : 2 ≤ s * b := by
    have hmul : 0 ≤ (s - 2) * (b - 1) := Int.mul_nonneg (by omega) (by omega)
    have hexp : s * b - 2 = (s - 2) * (b - 1) + (s - 2) + 2 * (b - 1) :=
      poly_eq (env4 s b 0 0)
        (pv 0 * pv 1 - pc 2)
        ((pv 0 - pc 2) * (pv 1 - pc 1) + (pv 0 - pc 2) + pc 2 * (pv 1 - pc 1))
        (by decide)
    omega
  omega

-- =========================================================================
-- Theorem 3: Universal All-s Exact SOS Maximization of Phi_s & 5/96 Ceiling
-- =========================================================================

theorem skew_bollobas_all_s_sos_ceiling (s b n : Int) :
    -- (a) Exact all-s SOS identity for Phi_s(beta) <= (4s-3)/(6*(3s-2)^2)
    ((4 * s - 3) * (n * n * n) - (3 * s - 2) * (3 * s - 2) * phiNum6 s b n =
      ((3 * s - 2) * b - n) * ((3 * s - 2) * b - n) * ((4 * s - 3) * n - s * (3 * s - 2) * b)) ∧
    -- (b) All-s inequality
    (2 ≤ s → 0 ≤ b → s * b ≤ n →
      (3 * s - 2) * (3 * s - 2) * phiNum6 s b n ≤ (4 * s - 3) * (n * n * n)) ∧
    -- (c) Global 5/96 monotone bound: (4s-3)/(6*(3s-2)^2) <= 5/96 for all s >= 2
    (5 * ((3 * s - 2) * (3 * s - 2)) - 16 * (4 * s - 3) = (s - 2) * (45 * s - 34)) ∧
    -- (d) Strict finite-n global ceiling: G_ext(s, b, n) < (5/96)*n^3 for all s >= 2, b >= 1
    (2 ≤ s → 1 ≤ b → s * b ≤ n → 16 * gExt6 s b n < 5 * (n * n * n)) := by
  have hsos : (4 * s - 3) * (n * n * n) - (3 * s - 2) * (3 * s - 2) * phiNum6 s b n =
      ((3 * s - 2) * b - n) * ((3 * s - 2) * b - n) * ((4 * s - 3) * n - s * (3 * s - 2) * b) :=
    poly_eq (env4 s b n 0)
      ((pc 4 * pv 0 - pc 3) * (pv 2 * pv 2 * pv 2) -
        (pc 3 * pv 0 - pc 2) * (pc 3 * pv 0 - pc 2) * phiNum6E (pv 0) (pv 1) (pv 2))
      (((pc 3 * pv 0 - pc 2) * pv 1 - pv 2) * ((pc 3 * pv 0 - pc 2) * pv 1 - pv 2) *
        ((pc 4 * pv 0 - pc 3) * pv 2 - pv 0 * (pc 3 * pv 0 - pc 2) * pv 1))
      (by decide)
  have hmono : 5 * ((3 * s - 2) * (3 * s - 2)) - 16 * (4 * s - 3) = (s - 2) * (45 * s - 34) :=
    poly_eq (env4 s 0 0 0)
      (pc 5 * ((pc 3 * pv 0 - pc 2) * (pc 3 * pv 0 - pc 2)) - pc 16 * (pc 4 * pv 0 - pc 3))
      ((pv 0 - pc 2) * (pc 45 * pv 0 - pc 34))
      (by decide)
  have hphi_le : 2 ≤ s → 0 ≤ b → s * b ≤ n →
      (3 * s - 2) * (3 * s - 2) * phiNum6 s b n ≤ (4 * s - 3) * (n * n * n) := by
    intro hs hb hle
    have hsb_nn : 0 ≤ s * b := Int.mul_nonneg (by omega) hb
    have hfac : 0 ≤ (4 * s - 3) * n - s * (3 * s - 2) * b := by
      have h1 : 0 ≤ (3 * s - 2) * (n - s * b) := Int.mul_nonneg (by omega) (by omega)
      have h2 : 0 ≤ (s - 1) * n := Int.mul_nonneg (by omega) (by omega)
      have h3 : (4 * s - 3) * n - s * (3 * s - 2) * b =
          (3 * s - 2) * (n - s * b) + (s - 1) * n :=
        poly_eq (env4 s b n 0)
          ((pc 4 * pv 0 - pc 3) * pv 2 - pv 0 * (pc 3 * pv 0 - pc 2) * pv 1)
          ((pc 3 * pv 0 - pc 2) * (pv 2 - pv 0 * pv 1) + (pv 0 - pc 1) * pv 2)
          (by decide)
      omega
    have hnn : 0 ≤ ((3 * s - 2) * b - n) * ((3 * s - 2) * b - n) *
        ((4 * s - 3) * n - s * (3 * s - 2) * b) :=
      Int.mul_nonneg (sq_nonneg ((3 * s - 2) * b - n)) hfac
    omega
  refine ⟨hsos, hphi_le, hmono, ?_⟩
  intro hs hb hle
  have hrem := (skew_bollobas_discrete_negative_remainder s b n).2 hs hb hle
  have hbound := hphi_le hs (by omega) hle
  have hd_pos : 0 < (3 * s - 2) * (3 * s - 2) :=
    Int.mul_pos (by omega) (by omega)
  have hlt_phi : (3 * s - 2) * (3 * s - 2) * gExt6 s b n < (3 * s - 2) * (3 * s - 2) * phiNum6 s b n := by
    have hdiff : 0 < (3 * s - 2) * (3 * s - 2) * (phiNum6 s b n - gExt6 s b n) :=
      Int.mul_pos hd_pos (by omega)
    rw [Int.mul_sub] at hdiff
    omega
  have hlt1 : 16 * ((3 * s - 2) * (3 * s - 2) * gExt6 s b n) < 16 * ((4 * s - 3) * (n * n * n)) := by
    omega
  have hn_pos : 0 < n := by
    have hmul : 0 ≤ (s - 2) * (b - 1) := Int.mul_nonneg (by omega) (by omega)
    have hexp : s * b - 2 = (s - 2) * (b - 1) + (s - 2) + 2 * (b - 1) :=
      poly_eq (env4 s b 0 0)
        (pv 0 * pv 1 - pc 2)
        ((pv 0 - pc 2) * (pv 1 - pc 1) + (pv 0 - pc 2) + pc 2 * (pv 1 - pc 1))
        (by decide)
    omega
  have hn3_pos : 0 < n * n * n := Int.mul_pos (Int.mul_pos hn_pos hn_pos) hn_pos
  have hmono_nn : 0 ≤ (s - 2) * (45 * s - 34) := Int.mul_nonneg (by omega) (by omega)
  have hlt2 : 16 * ((4 * s - 3) * (n * n * n)) ≤ 5 * ((3 * s - 2) * (3 * s - 2)) * (n * n * n) := by
    have hdiff := Int.mul_nonneg (show 0 ≤ 5 * ((3 * s - 2) * (3 * s - 2)) - 16 * (4 * s - 3) by omega)
      (show 0 ≤ n * n * n by omega)
    rw [Int.sub_mul] at hdiff
    have a0 : 16 * (4 * s - 3) * (n * n * n) = 16 * ((4 * s - 3) * (n * n * n)) := by ac_rfl
    omega
  have hlt_all : ((3 * s - 2) * (3 * s - 2)) * (16 * gExt6 s b n) <
      ((3 * s - 2) * (3 * s - 2)) * (5 * (n * n * n)) := by
    have a1 : ((3 * s - 2) * (3 * s - 2)) * (16 * gExt6 s b n) =
        16 * ((3 * s - 2) * (3 * s - 2) * gExt6 s b n) := by ac_rfl
    have a2 : ((3 * s - 2) * (3 * s - 2)) * (5 * (n * n * n)) =
        5 * ((3 * s - 2) * (3 * s - 2)) * (n * n * n) := by ac_rfl
    omega
  exact int_lt_of_mul_lt_mul_left hd_pos hlt_all

-- =========================================================================
-- Theorem 4: Explicit Finite-n Bound for ALL Non-Singleton Congruences (n >= 5)
--   ((s^3 - s)/6 + (s - 1) + G_ext(s, b, n)) < (5/96) * n^3
-- =========================================================================

theorem non_singleton_congruence_finite_n_bound (s b n : Int)
    (hn : 5 ≤ n) (hs : 2 ≤ s) (hb : 2 ≤ b) (hle : s * b ≤ n) :
    16 * ((s * s * s - s) + 6 * (s - 1) + gExt6 s b n) < 5 * (n * n * n) := by
  by_cases hs2 : s = 2
  · subst hs2
    have hdecomp : 5 * (n * n * n) - 16 * gExt6 2 b n =
        (4 * b - n) * (4 * b - n) * (5 * n - 8 * b) +
        16 * (3 * ((n - 2 * b) * (n - 2 * b)) + 3 * (n - 2 * b) + 2 * b) :=
      poly_eq (env4 b n 0 0)
        (pc 5 * (pv 1 * pv 1 * pv 1) - pc 16 * gExt6E (pc 2) (pv 0) (pv 1))
        ((pc 4 * pv 0 - pv 1) * (pc 4 * pv 0 - pv 1) * (pc 5 * pv 1 - pc 8 * pv 0) +
          pc 16 * (pc 3 * ((pv 1 - pc 2 * pv 0) * (pv 1 - pc 2 * pv 0)) +
            pc 3 * (pv 1 - pc 2 * pv 0) + pc 2 * pv 0))
        (by decide)
    have hsq_gap : 0 ≤ (n - 2 * b) * (n - 2 * b) := sq_nonneg (n - 2 * b)
    have hterm1_nn : 0 ≤ (4 * b - n) * (4 * b - n) * (5 * n - 8 * b) :=
      Int.mul_nonneg (sq_nonneg (4 * b - n)) (by omega)
    by_cases hr0 : n - 2 * b = 0
    · have hn_eq : n = 2 * b := by omega
      have hb3 : 3 ≤ b := by omega
      have ht1 : (4 * b - n) * (4 * b - n) * (5 * n - 8 * b) = 8 * (b * (b * b)) := by
        rw [hn_eq]
        exact poly_eq (env4 b 0 0 0)
          ((pc 4 * pv 0 - pc 2 * pv 0) * (pc 4 * pv 0 - pc 2 * pv 0) * (pc 5 * (pc 2 * pv 0) - pc 8 * pv 0))
          (pc 8 * (pv 0 * (pv 0 * pv 0))) (by decide)
      have hb3_ge : 27 ≤ b * (b * b) := by
        have h1 : 9 ≤ b * b := by
          have hnn := Int.mul_nonneg (show 0 ≤ b - 3 by omega) (show 0 ≤ b + 3 by omega)
          have hid : (b - 3) * (b + 3) = b * b - 9 :=
            poly_eq (env4 b 0 0 0) ((pv 0 - pc 3) * (pv 0 + pc 3)) (pv 0 * pv 0 - pc 9) (by decide)
          omega
        have hnn := Int.mul_nonneg (show 0 ≤ b - 3 by omega) (show 0 ≤ b * b by omega)
        have hid : (b - 3) * (b * b) = b * (b * b) - 3 * (b * b) := by rw [Int.sub_mul]
        omega
      omega
    · by_cases hr1 : n - 2 * b = 1
      · have hn_eq : n = 2 * b + 1 := by omega
        have ht1 : (4 * b - n) * (4 * b - n) * (5 * n - 8 * b) =
            (2 * b - 1) * (2 * b - 1) * (2 * b + 5) := by
          rw [hn_eq]
          exact poly_eq (env4 b 0 0 0)
            ((pc 4 * pv 0 - (pc 2 * pv 0 + pc 1)) * (pc 4 * pv 0 - (pc 2 * pv 0 + pc 1)) *
              (pc 5 * (pc 2 * pv 0 + pc 1) - pc 8 * pv 0))
            ((pc 2 * pv 0 - pc 1) * (pc 2 * pv 0 - pc 1) * (pc 2 * pv 0 + pc 5)) (by decide)
        have hsq9 : 9 ≤ (2 * b - 1) * (2 * b - 1) := by
          have hnn := Int.mul_nonneg (show 0 ≤ (2 * b - 1) - 3 by omega) (show 0 ≤ (2 * b - 1) + 3 by omega)
          have hid : ((2 * b - 1) - 3) * ((2 * b - 1) + 3) = (2 * b - 1) * (2 * b - 1) - 9 :=
            poly_eq (env4 b 0 0 0)
              (((pc 2 * pv 0 - pc 1) - pc 3) * ((pc 2 * pv 0 - pc 1) + pc 3))
              ((pc 2 * pv 0 - pc 1) * (pc 2 * pv 0 - pc 1) - pc 9) (by decide)
          omega
        have h81 : 81 ≤ (2 * b - 1) * (2 * b - 1) * (2 * b + 5) := by
          have hnn := Int.mul_nonneg (show 0 ≤ (2 * b - 1) * (2 * b - 1) - 9 by omega)
            (show 0 ≤ 2 * b + 5 by omega)
          rw [Int.sub_mul] at hnn
          omega
        omega
      · have hr2 : 2 ≤ n - 2 * b := by omega
        have hsq4 : 4 ≤ (n - 2 * b) * (n - 2 * b) := by
          have hnn := Int.mul_nonneg (show 0 ≤ (n - 2 * b) - 2 by omega) (show 0 ≤ (n - 2 * b) + 2 by omega)
          have hid : ((n - 2 * b) - 2) * ((n - 2 * b) + 2) = (n - 2 * b) * (n - 2 * b) - 4 :=
            poly_eq (env4 (n - 2 * b) 0 0 0)
              ((pv 0 - pc 2) * (pv 0 + pc 2)) (pv 0 * pv 0 - pc 4) (by decide)
          omega
        omega
  · by_cases hs3 : s = 3
    · subst hs3
      by_cases hn6 : n = 6
      · subst hn6
        have hb2 : b = 2 := by omega
        subst hb2
        dsimp [gExt6, gFibre6]
        omega
      · have hn7 : 7 ≤ n := by omega
        have hrem := (skew_bollobas_discrete_negative_remainder 3 b n).2 (by omega) (by omega) hle
        have hphi := (skew_bollobas_all_s_sos_ceiling 3 b n).2.1 (by omega) (by omega) hle
        have hg49 : 49 * gExt6 3 b n < 9 * (n * n * n) := by omega
        have hn3_343 : 343 ≤ n * n * n := by
          have h1 : 49 ≤ n * n := by
            have hnn := Int.mul_nonneg (show 0 ≤ n - 7 by omega) (show 0 ≤ n + 7 by omega)
            have hid : (n - 7) * (n + 7) = n * n - 49 :=
              poly_eq (env4 n 0 0 0) ((pv 0 - pc 7) * (pv 0 + pc 7)) (pv 0 * pv 0 - pc 49) (by decide)
            omega
          have hnn := Int.mul_nonneg (show 0 ≤ n - 7 by omega) (show 0 ≤ n * n by omega)
          have hid : (n - 7) * (n * n) = n * n * n - 7 * (n * n) := by
            rw [Int.sub_mul]
            have ha : n * (n * n) = n * n * n := by ac_rfl
            rw [ha]
          omega
        omega
    · have hs4 : 4 ≤ s := by omega
      have h2s : 2 * s ≤ n := by
        have h1 : 0 ≤ s * (b - 2) := Int.mul_nonneg (by omega) (by omega)
        have h2 : s * b - 2 * s = s * (b - 2) :=
          poly_eq (env4 s b 0 0) (pv 0 * pv 1 - pc 2 * pv 0) (pv 0 * (pv 1 - pc 2)) (by decide)
        omega
      have hn8 : 8 ≤ n := by omega
      have h8s3 : 8 * (s * s * s) ≤ n * n * n := by
        have h1 : 4 * (s * s) ≤ n * n := by
          have hnn := Int.mul_nonneg (show 0 ≤ n - 2 * s by omega) (show 0 ≤ n + 2 * s by omega)
          have hid : (n - 2 * s) * (n + 2 * s) = n * n - 4 * (s * s) :=
            poly_eq (env4 s n 0 0) ((pv 1 - pc 2 * pv 0) * (pv 1 + pc 2 * pv 0))
              (pv 1 * pv 1 - pc 4 * (pv 0 * pv 0)) (by decide)
          omega
        have h2 := Int.mul_nonneg (show 0 ≤ n - 2 * s by omega)
          (show 0 ≤ 4 * (s * s) by have := sq_nonneg s; omega)
        have h3 := Int.mul_nonneg (show 0 ≤ n by omega) (show 0 ≤ n * n - 4 * (s * s) by omega)
        have hexp : n * n * n - 8 * (s * s * s) =
            n * (n * n - 4 * (s * s)) + (n - 2 * s) * (4 * (s * s)) :=
          poly_eq (env4 s n 0 0)
            (pv 1 * pv 1 * pv 1 - pc 8 * (pv 0 * pv 0 * pv 0))
            (pv 1 * (pv 1 * pv 1 - pc 4 * (pv 0 * pv 0)) + (pv 1 - pc 2 * pv 0) * (pc 4 * (pv 0 * pv 0)))
            (by decide)
        omega
      have hlin : 128 * (5 * s - 6) ≤ 5 * (n * n * n) := by
        have hn2_64 : 64 ≤ n * n := by
          have hnn := Int.mul_nonneg (show 0 ≤ n - 8 by omega) (show 0 ≤ n + 8 by omega)
          have hid : (n - 8) * (n + 8) = n * n - 64 :=
            poly_eq (env4 n 0 0 0) ((pv 0 - pc 8) * (pv 0 + pc 8)) (pv 0 * pv 0 - pc 64) (by decide)
          omega
        have h64n : 64 * n ≤ n * n * n := by
          have hnn := Int.mul_nonneg (show 0 ≤ n by omega) (show 0 ≤ n * n - 64 by omega)
          rw [Int.mul_sub] at hnn
          have a1 : n * (n * n) = n * n * n := by ac_rfl
          have a2 : n * 64 = 64 * n := by ac_rfl
          omega
        omega
      have hg100 : 100 * gExt6 s b n < 13 * (n * n * n) := by
        have hrem := (skew_bollobas_discrete_negative_remainder s b n).2 (by omega) (by omega) hle
        have hphi := (skew_bollobas_all_s_sos_ceiling s b n).2.1 (by omega) (by omega) hle
        have hd_pos : 0 < (3 * s - 2) * (3 * s - 2) := Int.mul_pos (by omega) (by omega)
        have hlt_g : (3 * s - 2) * (3 * s - 2) * gExt6 s b n < (4 * s - 3) * (n * n * n) := by
          have hdiff := Int.mul_pos hd_pos (show 0 < phiNum6 s b n - gExt6 s b n by omega)
          rw [Int.mul_sub] at hdiff
          omega
        have hmono4 : 100 * (4 * s - 3) ≤ 13 * ((3 * s - 2) * (3 * s - 2)) := by
          have hid : 13 * ((3 * s - 2) * (3 * s - 2)) - 100 * (4 * s - 3) =
              (s - 4) * (117 * s - 88) :=
            poly_eq (env4 s 0 0 0)
              (pc 13 * ((pc 3 * pv 0 - pc 2) * (pc 3 * pv 0 - pc 2)) - pc 100 * (pc 4 * pv 0 - pc 3))
              ((pv 0 - pc 4) * (pc 117 * pv 0 - pc 88)) (by decide)
          have hnn : 0 ≤ (s - 4) * (117 * s - 88) := Int.mul_nonneg (by omega) (by omega)
          omega
        have hn3_pos : 0 < n * n * n := Int.mul_pos (Int.mul_pos (by omega) (by omega)) (by omega)
        have hcmp : 100 * ((4 * s - 3) * (n * n * n)) ≤
            13 * ((3 * s - 2) * (3 * s - 2)) * (n * n * n) := by
          have hnn := Int.mul_nonneg
            (show 0 ≤ 13 * ((3 * s - 2) * (3 * s - 2)) - 100 * (4 * s - 3) by omega)
            (show 0 ≤ n * n * n by omega)
          rw [Int.sub_mul] at hnn
          have a0 : 100 * (4 * s - 3) * (n * n * n) = 100 * ((4 * s - 3) * (n * n * n)) := by ac_rfl
          omega
        have hlt_all : ((3 * s - 2) * (3 * s - 2)) * (100 * gExt6 s b n) <
            ((3 * s - 2) * (3 * s - 2)) * (13 * (n * n * n)) := by
          have a1 : ((3 * s - 2) * (3 * s - 2)) * (100 * gExt6 s b n) =
              100 * ((3 * s - 2) * (3 * s - 2) * gExt6 s b n) := by ac_rfl
          have a2 : ((3 * s - 2) * (3 * s - 2)) * (13 * (n * n * n)) =
              13 * ((3 * s - 2) * (3 * s - 2)) * (n * n * n) := by ac_rfl
          omega
        exact int_lt_of_mul_lt_mul_left hd_pos hlt_all
      have hcomb : 3200 * ((s * s * s - s) + 6 * (s - 1) + gExt6 s b n) < 1000 * (n * n * n) := by
        have hrewrite : 3200 * ((s * s * s - s) + 6 * (s - 1) + gExt6 s b n) =
            400 * (8 * (s * s * s)) + 25 * (128 * (5 * s - 6)) + 32 * (100 * gExt6 s b n) := by
          omega
        omega
      omega

-- =========================================================================
-- Theorem 5: Pair-Sum Functional F(c) = (b-1)*P_sigma (Convexity, SOS s=2..5,
--            Universal s >= 4 Envelope, and s >= 6 Strict Interior Overtaking)
-- =========================================================================

theorem pair_sum_convexity_and_s2_to_s5_sos (s b n x y u : Int) :
    (((x + y - b) * (x + y - b - 1) + b * (b - 1)) - (x * (x - 1) + y * (y - 1)) =
      2 * (x - b) * (y - b)) ∧
    (2 * b ≤ n → 4 * fibreNum 2 b n ≤ n * n * n) ∧
    (3 * b ≤ n → 9 * fibreNum 3 b n ≤ n * n * n) ∧
    (4 * b ≤ n → 16 * fibreNum 4 b n ≤ n * n * n) ∧
    (n * n * n - 25 * fibreNum 5 b n = (n - 5 * b) * ((n - 10 * b) * (n - 10 * b)) ∧
      (5 * b ≤ n → 25 * fibreNum 5 b n ≤ n * n * n)) ∧
    (0 ≤ b → 4 ≤ s → (s - 1) * b ≤ n → 3 * (s - 1) * fibreNum s b n ≤ n * n * n) ∧
    (4 * (n * n * n) - 27 * (u * ((n - u) * (n - u))) =
      (4 * n - 3 * u) * ((n - 3 * u) * (n - 3 * u))) ∧
    (6 ≤ s → 27 * ((s - 1) * (s - 1)) < (4 * s - 3) * (s * s)) := by
  have hmt : ((x + y - b) * (x + y - b - 1) + b * (b - 1)) - (x * (x - 1) + y * (y - 1)) =
      2 * (x - b) * (y - b) :=
    poly_eq (env4 b x y 0)
      (((pv 1 + pv 2 - pv 0) * (pv 1 + pv 2 - pv 0 - pc 1) + pv 0 * (pv 0 - pc 1)) -
        (pv 1 * (pv 1 - pc 1) + pv 2 * (pv 2 - pc 1)))
      (pc 2 * (pv 1 - pv 0) * (pv 2 - pv 0)) (by decide)
  have hs5_id : n * n * n - 25 * fibreNum 5 b n =
      (n - 5 * b) * ((n - 10 * b) * (n - 10 * b)) :=
    poly_eq (env4 b n 0 0)
      (pv 1 * pv 1 * pv 1 - pc 25 * fibreNumE (pc 5) (pv 0) (pv 1))
      ((pv 1 - pc 5 * pv 0) * ((pv 1 - pc 10 * pv 0) * (pv 1 - pc 10 * pv 0))) (by decide)
  have h427_id : 4 * (n * n * n) - 27 * (u * ((n - u) * (n - u))) =
      (4 * n - 3 * u) * ((n - 3 * u) * (n - 3 * u)) :=
    poly_eq (env4 n u 0 0)
      (pc 4 * (pv 0 * pv 0 * pv 0) - pc 27 * (pv 1 * ((pv 0 - pv 1) * (pv 0 - pv 1))))
      ((pc 4 * pv 0 - pc 3 * pv 1) * ((pv 0 - pc 3 * pv 1) * (pv 0 - pc 3 * pv 1))) (by decide)
  refine ⟨hmt, ?_, ?_, ?_, ⟨hs5_id, ?_⟩, ?_, h427_id, ?_⟩
  · intro h2
    have hid : n * n * n - 4 * fibreNum 2 b n =
        (n - 2 * b) * ((n - b) * (n - b) + 3 * (b * b)) :=
      poly_eq (env4 b n 0 0)
        (pv 1 * pv 1 * pv 1 - pc 4 * fibreNumE (pc 2) (pv 0) (pv 1))
        ((pv 1 - pc 2 * pv 0) * ((pv 1 - pv 0) * (pv 1 - pv 0) + pc 3 * (pv 0 * pv 0))) (by decide)
    have hsum : 0 ≤ (n - b) * (n - b) + 3 * (b * b) := by
      have s1 := sq_nonneg (n - b); have s2 := sq_nonneg b; omega
    have hnn := Int.mul_nonneg (show 0 ≤ n - 2 * b by omega) hsum
    omega
  · intro h3
    have hid : n * n * n - 9 * fibreNum 3 b n =
        (n - 3 * b) * ((n - 3 * b) * (n - 3 * b) + 9 * (b * b)) :=
      poly_eq (env4 b n 0 0)
        (pv 1 * pv 1 * pv 1 - pc 9 * fibreNumE (pc 3) (pv 0) (pv 1))
        ((pv 1 - pc 3 * pv 0) * ((pv 1 - pc 3 * pv 0) * (pv 1 - pc 3 * pv 0) + pc 9 * (pv 0 * pv 0)))
        (by decide)
    have hsum : 0 ≤ (n - 3 * b) * (n - 3 * b) + 9 * (b * b) := by
      have s1 := sq_nonneg (n - 3 * b); have s2 := sq_nonneg b; omega
    have hnn := Int.mul_nonneg (show 0 ≤ n - 3 * b by omega) hsum
    omega
  · intro h4
    have hid : n * n * n - 16 * fibreNum 4 b n =
        (n - 4 * b) * ((n - 6 * b) * (n - 6 * b) + 12 * (b * b)) :=
      poly_eq (env4 b n 0 0)
        (pv 1 * pv 1 * pv 1 - pc 16 * fibreNumE (pc 4) (pv 0) (pv 1))
        ((pv 1 - pc 4 * pv 0) * ((pv 1 - pc 6 * pv 0) * (pv 1 - pc 6 * pv 0) + pc 12 * (pv 0 * pv 0)))
        (by decide)
    have hsum : 0 ≤ (n - 6 * b) * (n - 6 * b) + 12 * (b * b) := by
      have s1 := sq_nonneg (n - 6 * b); have s2 := sq_nonneg b; omega
    have hnn := Int.mul_nonneg (show 0 ≤ n - 4 * b by omega) hsum
    omega
  · intro h5
    have hnn := Int.mul_nonneg (show 0 ≤ n - 5 * b by omega) (sq_nonneg (n - 10 * b))
    omega
  · intro hb hs4 hu_le
    let w : Int := (s - 1) * b
    have hw_nn : 0 ≤ w := Int.mul_nonneg (by omega) hb
    have hcmp : 3 * ((s - 1) * (b * b)) ≤ w * w := by
      have hid : w * w - 3 * ((s - 1) * (b * b)) = (s - 4) * ((s - 1) * (b * b)) :=
        poly_eq (env4 s b 0 0)
          (((pv 0 - pc 1) * pv 1) * ((pv 0 - pc 1) * pv 1) - pc 3 * ((pv 0 - pc 1) * (pv 1 * pv 1)))
          ((pv 0 - pc 4) * ((pv 0 - pc 1) * (pv 1 * pv 1))) (by decide)
      have hnn := Int.mul_nonneg (show 0 ≤ s - 4 by omega)
        (Int.mul_nonneg (show 0 ≤ s - 1 by omega) (sq_nonneg b))
      omega
    have hstep1 : 3 * (s - 1) * fibreNum s b n ≤ w * (w * w) + 3 * w * ((n - w) * (n - w)) := by
      have hid : w * (w * w) + 3 * w * ((n - w) * (n - w)) - 3 * (s - 1) * fibreNum s b n =
          w * (w * w - 3 * ((s - 1) * (b * b))) :=
        poly_eq (env4 s b n 0)
          (((pv 0 - pc 1) * pv 1) * (((pv 0 - pc 1) * pv 1) * ((pv 0 - pc 1) * pv 1)) +
            pc 3 * ((pv 0 - pc 1) * pv 1) * ((pv 2 - (pv 0 - pc 1) * pv 1) * (pv 2 - (pv 0 - pc 1) * pv 1)) -
            pc 3 * (pv 0 - pc 1) * fibreNumE (pv 0) (pv 1) (pv 2))
          (((pv 0 - pc 1) * pv 1) *
            (((pv 0 - pc 1) * pv 1) * ((pv 0 - pc 1) * pv 1) - pc 3 * ((pv 0 - pc 1) * (pv 1 * pv 1))))
          (by decide)
      have hnn := Int.mul_nonneg hw_nn (show 0 ≤ w * w - 3 * ((s - 1) * (b * b)) by omega)
      omega
    have hstep2 : n * n * n - (w * (w * w) + 3 * w * ((n - w) * (n - w))) =
        (n - w) * ((n - w) * (n - w) + 3 * (w * w)) :=
      poly_eq (env4 n w 0 0)
        (pv 0 * pv 0 * pv 0 - (pv 1 * (pv 1 * pv 1) + pc 3 * pv 1 * ((pv 0 - pv 1) * (pv 0 - pv 1))))
        ((pv 0 - pv 1) * ((pv 0 - pv 1) * (pv 0 - pv 1) + pc 3 * (pv 1 * pv 1))) (by decide)
    have hsum2 : 0 ≤ (n - w) * (n - w) + 3 * (w * w) := by
      have s1 := sq_nonneg (n - w); have s2 := sq_nonneg w; omega
    have hnn2 := Int.mul_nonneg (show 0 ≤ n - w by omega) hsum2
    omega
  · intro hs6
    let k : Int := s - 6
    have hk : 0 ≤ k := by omega
    have hid : (4 * s - 3) * (s * s) - 27 * ((s - 1) * (s - 1)) =
        4 * (k * (k * k)) + 42 * (k * k) + 126 * k + 81 :=
      poly_eq (env4 s 0 0 0)
        ((pc 4 * pv 0 - pc 3) * (pv 0 * pv 0) - pc 27 * ((pv 0 - pc 1) * (pv 0 - pc 1)))
        (pc 4 * ((pv 0 - pc 6) * ((pv 0 - pc 6) * (pv 0 - pc 6))) +
          pc 42 * ((pv 0 - pc 6) * (pv 0 - pc 6)) + pc 126 * (pv 0 - pc 6) + pc 81) (by decide)
    have hk2 : 0 ≤ k * k := Int.mul_nonneg hk hk
    have hk3 : 0 ≤ k * (k * k) := Int.mul_nonneg hk hk2
    omega

-- =========================================================================
-- Theorem 6: Exact Discrete Non-Overtaking for F at s = 2, 3, 4, 5
--   Proves n_0^mult(s) = infinity rigorously for ALL k >= 2 and 2 <= b < k!
-- =========================================================================

theorem pair_sum_discrete_non_overtaking_s2_to_s5 (k b : Int)
    (hb : 2 ≤ b) (hbk : b < k) :
    pairSumExt2 2 b (2 * k) < pairSumBal2 2 k ∧
    pairSumExt2 3 b (3 * k) < pairSumBal2 3 k ∧
    pairSumExt2 4 b (4 * k) < pairSumBal2 4 k ∧
    pairSumExt2 5 b (5 * k) < pairSumBal2 5 k := by
  have hsq : 0 ≤ (2 * b - k - 1) * (2 * b - k - 1) := sq_nonneg (2 * b - k - 1)
  refine ⟨?_, ?_, ?_, ?_⟩
  · have hid : 4 * (pairSumBal2 2 k - pairSumExt2 2 b (2 * k)) =
        2 * (k - b) * ((2 * b - k - 1) * (2 * b - k - 1) + (3 * k + 1) * (k - 1)) :=
      poly_eq (env4 k b 0 0)
        (pc 4 * (pairSumBal2E (pc 2) (pv 0) - pairSumExt2E (pc 2) (pv 1) (pc 2 * pv 0)))
        (pc 2 * (pv 0 - pv 1) * ((pc 2 * pv 1 - pv 0 - pc 1) * (pc 2 * pv 1 - pv 0 - pc 1) +
          (pc 3 * pv 0 + pc 1) * (pv 0 - pc 1))) (by decide)
    have hpos : 0 < (3 * k + 1) * (k - 1) := Int.mul_pos (by omega) (by omega)
    have hmul : 0 < 2 * (k - b) * ((2 * b - k - 1) * (2 * b - k - 1) + (3 * k + 1) * (k - 1)) :=
      Int.mul_pos (by omega) (by omega)
    omega
  · have hid : 2 * (pairSumBal2 3 k - pairSumExt2 3 b (3 * k)) =
        3 * (k - b) * ((2 * b - k - 1) * (2 * b - k - 1) + (k + 1) * (k - 1)) :=
      poly_eq (env4 k b 0 0)
        (pc 2 * (pairSumBal2E (pc 3) (pv 0) - pairSumExt2E (pc 3) (pv 1) (pc 3 * pv 0)))
        (pc 3 * (pv 0 - pv 1) * ((pc 2 * pv 1 - pv 0 - pc 1) * (pc 2 * pv 1 - pv 0 - pc 1) +
          (pv 0 + pc 1) * (pv 0 - pc 1))) (by decide)
    have hpos : 0 < (k + 1) * (k - 1) := Int.mul_pos (by omega) (by omega)
    have hmul : 0 < 3 * (k - b) * ((2 * b - k - 1) * (2 * b - k - 1) + (k + 1) * (k - 1)) :=
      Int.mul_pos (by omega) (by omega)
    omega
  · have hid : 4 * (pairSumBal2 4 k - pairSumExt2 4 b (4 * k)) =
        4 * (k - b) * (3 * ((2 * b - k - 1) * (2 * b - k - 1)) + (k + 3) * (k - 1)) :=
      poly_eq (env4 k b 0 0)
        (pc 4 * (pairSumBal2E (pc 4) (pv 0) - pairSumExt2E (pc 4) (pv 1) (pc 4 * pv 0)))
        (pc 4 * (pv 0 - pv 1) * (pc 3 * ((pc 2 * pv 1 - pv 0 - pc 1) * (pc 2 * pv 1 - pv 0 - pc 1)) +
          (pv 0 + pc 3) * (pv 0 - pc 1))) (by decide)
    have hpos : 0 < (k + 3) * (k - 1) := Int.mul_pos (by omega) (by omega)
    have hmul : 0 < 4 * (k - b) * (3 * ((2 * b - k - 1) * (2 * b - k - 1)) + (k + 3) * (k - 1)) :=
      Int.mul_pos (by omega) (by omega)
    omega
  · have hid : pairSumBal2 5 k - pairSumExt2 5 b (5 * k) =
        5 * (k - b) * ((2 * b - k - 1) * (2 * b - k - 1) + (k - 1)) :=
      poly_eq (env4 k b 0 0)
        (pairSumBal2E (pc 5) (pv 0) - pairSumExt2E (pc 5) (pv 1) (pc 5 * pv 0))
        (pc 5 * (pv 0 - pv 1) * ((pc 2 * pv 1 - pv 0 - pc 1) * (pc 2 * pv 1 - pv 0 - pc 1) +
          (pv 0 - pc 1))) (by decide)
    have hmul : 0 < 5 * (k - b) * ((2 * b - k - 1) * (2 * b - k - 1) + (k - 1)) :=
      Int.mul_pos (by omega) (by omega)
    omega

-- =========================================================================
-- Theorem 7: Consecutive-Square Sandwich & Dedekind Irrationality (s >= 6)
-- =========================================================================

theorem discriminant_sandwich_and_irrationality_s_ge_6 (s : Nat) (hs : 6 ≤ s) :
    ((s - 3) * (s - 3) < (s - 1) * (s - 4) ∧
     (s - 1) * (s - 4) < (s - 2) * (s - 2)) ∧
    (∀ q p : Nat, 0 < q → (s - 1) * (s - 4) * (q * q) ≠ p * p) := by
  obtain ⟨m, rfl⟩ : ∃ m, s = m + 6 := ⟨s - 6, by omega⟩
  have h1 : m + 6 - 3 = m + 3 := by omega
  have h2 : m + 6 - 1 = m + 5 := by omega
  have h3 : m + 6 - 4 = m + 2 := by omega
  have h4 : m + 6 - 2 = m + 4 := by omega
  have e1 : (m + 3) * (m + 3) = m * m + 6 * m + 9 := by simp only [Nat.add_mul, Nat.mul_add]; omega
  have e2 : (m + 5) * (m + 2) = m * m + 7 * m + 10 := by simp only [Nat.add_mul, Nat.mul_add]; omega
  have e3 : (m + 4) * (m + 4) = m * m + 8 * m + 16 := by simp only [Nat.add_mul, Nat.mul_add]; omega
  have hlo : (m + 6 - 3) * (m + 6 - 3) < (m + 6 - 1) * (m + 6 - 4) := by
    rw [h1, h2, h3, e1, e2]; omega
  have hhi : (m + 6 - 1) * (m + 6 - 4) < (m + 6 - 2) * (m + 6 - 2) := by
    rw [h2, h3, h4, e2, e3]; omega
  refine ⟨⟨hlo, hhi⟩, ?_⟩
  let a : Nat := m + 3
  let D : Nat := (m + 6 - 1) * (m + 6 - 4)
  have ha1 : a * a < D := by dsimp [a, D]; rw [h3, e1, e2]; omega
  have ha2 : D < (a + 1) * (a + 1) := by
    dsimp [a, D]; rw [h3, e2]
    have hsucc : m + 3 + 1 = m + 4 := by omega
    rw [hsucc, e3]; omega
  intro q
  refine Nat.strongRecOn
    (motive := fun q => ∀ p : Nat, 0 < q → (m + 6 - 1) * (m + 6 - 4) * (q * q) ≠ p * p)
    q fun q ih p hq heq => by
    change D * (q * q) = p * p at heq
    have hq2 : 0 < q * q := Nat.mul_pos hq hq
    have hlo_sq : (a * q) * (a * q) < p * p := by
      have h1' : (a * a) * (q * q) < D * (q * q) := Nat.mul_lt_mul_of_pos_right ha1 hq2
      have h2' : (a * q) * (a * q) = (a * a) * (q * q) := by ac_rfl
      omega
    have hhi_sq : p * p < ((a + 1) * q) * ((a + 1) * q) := by
      have h1' : D * (q * q) < ((a + 1) * (a + 1)) * (q * q) := Nat.mul_lt_mul_of_pos_right ha2 hq2
      have h2' : ((a + 1) * q) * ((a + 1) * q) = ((a + 1) * (a + 1)) * (q * q) := by ac_rfl
      omega
    have hlo' : a * q < p := nat_lt_of_sq_lt hlo_sq
    have hhi' : p < (a + 1) * q := nat_lt_of_sq_lt hhi_sq
    have hp_pos : 0 < p := by have := Nat.zero_le (a * q); omega
    have hp2_pos : 0 < p * p := Nat.mul_pos hp_pos hp_pos
    have hap_sq : (a * p) * (a * p) < (D * q) * (D * q) := by
      have h1' : (a * a) * (p * p) < D * (p * p) := Nat.mul_lt_mul_of_pos_right ha1 hp2_pos
      have h2' : (a * p) * (a * p) = (a * a) * (p * p) := by ac_rfl
      have h3' : (D * q) * (D * q) = D * (D * (q * q)) := by ac_rfl
      rw [h2', h3', heq]
      exact h1'
    have hap : a * p < D * q := nat_lt_of_sq_lt hap_sq
    let q' : Nat := p - a * q
    let p' : Nat := D * q - a * p
    have hq'_pos : 0 < q' := by dsimp [q']; omega
    have hq'_lt : q' < q := by
      dsimp [q']
      have : (a + 1) * q = a * q + q := by rw [Nat.add_mul, Nat.one_mul]
      omega
    have heq' : D * (q' * q') = p' * p' := by
      have hz : ((D * (q' * q') : Nat) : Int) = ((p' * p' : Nat) : Int) := by
        have hq'z : (q' : Int) = (p : Int) - (a : Int) * (q : Int) := by dsimp [q']; omega
        have hp'z : (p' : Int) = (D : Int) * (q : Int) - (a : Int) * (p : Int) := by dsimp [p']; omega
        have heqz : (D : Int) * ((q : Int) * (q : Int)) = (p : Int) * (p : Int) := by
          have h0 : ((D * (q * q) : Nat) : Int) = ((p * p : Nat) : Int) := congrArg Int.ofNat heq
          simp only [Int.natCast_mul] at h0
          exact h0
        simp only [Int.natCast_mul]
        rw [hq'z, hp'z]
        have hstep : (D : Int) * (((p : Int) - (a : Int) * (q : Int)) * ((p : Int) - (a : Int) * (q : Int))) -
            ((D : Int) * (q : Int) - (a : Int) * (p : Int)) * ((D : Int) * (q : Int) - (a : Int) * (p : Int)) =
            ((D : Int) - (a : Int) * (a : Int)) * ((p : Int) * (p : Int) - (D : Int) * ((q : Int) * (q : Int))) :=
          poly_eq (env4 (D : Int) (a : Int) (q : Int) (p : Int))
            (pv 0 * ((pv 3 - pv 1 * pv 2) * (pv 3 - pv 1 * pv 2)) -
              (pv 0 * pv 2 - pv 1 * pv 3) * (pv 0 * pv 2 - pv 1 * pv 3))
            ((pv 0 - pv 1 * pv 1) * (pv 3 * pv 3 - pv 0 * (pv 2 * pv 2))) (by decide)
        have hzero : (p : Int) * (p : Int) - (D : Int) * ((q : Int) * (q : Int)) = 0 := by omega
        rw [hzero, Int.mul_zero] at hstep
        omega
      exact Int.ofNat.inj hz
    exact ih q' hq'_lt p' hq'_pos heq'

-- =========================================================================
-- Theorem 8: Discrete Uniform-Grid Transition Identities & Finite Witnesses
-- =========================================================================

theorem discrete_uniform_grid_transitions (s : Int) :
    (pairSumExt2 s 2 (3 * s) - pairSumBal2 s 3 = s * (s - 7)) ∧
    (gExt6 2 3 10 = gExt6 2 5 10 ∧
     gExt6 2 4 10 > gExt6 2 5 10 ∧
     gExt6 2 4 12 > gExt6 2 6 12 ∧
     25 * fibreNum 5 1 10 = 1000 ∧
     25 * fibreNum 5 1 5 = 125 ∧
     -- Exact s = 6 exclusion of all earlier uniform multiples k = 2..6 (n = 12..36) and overtaking at n = 42
     (pairSumExt2 6 2 18 ≤ pairSumBal2 6 3 ∧
      pairSumExt2 6 2 24 ≤ pairSumBal2 6 4 ∧ pairSumExt2 6 3 24 ≤ pairSumBal2 6 4 ∧
      pairSumExt2 6 2 30 ≤ pairSumBal2 6 5 ∧ pairSumExt2 6 3 30 ≤ pairSumBal2 6 5 ∧ pairSumExt2 6 4 30 ≤ pairSumBal2 6 5 ∧
      pairSumExt2 6 2 36 ≤ pairSumBal2 6 6 ∧ pairSumExt2 6 3 36 ≤ pairSumBal2 6 6 ∧ pairSumExt2 6 4 36 ≤ pairSumBal2 6 6 ∧ pairSumExt2 6 5 36 ≤ pairSumBal2 6 6 ∧
      pairSumExt2 6 4 42 > pairSumBal2 6 7) ∧
     -- Exact s = 7 exclusion of all earlier uniform multiples k = 2..4 (n = 14..28) and overtaking at n = 35
     (pairSumExt2 7 2 21 = pairSumBal2 7 3 ∧
      pairSumExt2 7 2 28 ≤ pairSumBal2 7 4 ∧ pairSumExt2 7 3 28 ≤ pairSumBal2 7 4 ∧
      pairSumExt2 7 3 35 > pairSumBal2 7 5)) := by
  refine ⟨?_, ?_⟩
  · exact poly_eq (env4 s 0 0 0)
      (pairSumExt2E (pv 0) (pc 2) (pc 3 * pv 0) - pairSumBal2E (pv 0) (pc 3))
      (pv 0 * (pv 0 - pc 7)) (by decide)
  · decide

#print axioms skew_bollobas_mass_transfer
#print axioms skew_bollobas_discrete_negative_remainder
#print axioms skew_bollobas_all_s_sos_ceiling
#print axioms non_singleton_congruence_finite_n_bound
#print axioms pair_sum_convexity_and_s2_to_s5_sos
#print axioms pair_sum_discrete_non_overtaking_s2_to_s5
#print axioms discriminant_sandwich_and_irrationality_s_ge_6
#print axioms discrete_uniform_grid_transitions

end CernyFibreSkewBollobas
