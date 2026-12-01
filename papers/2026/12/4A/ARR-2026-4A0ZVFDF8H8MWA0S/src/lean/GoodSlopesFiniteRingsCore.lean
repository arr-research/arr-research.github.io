/-
GoodSlopesFiniteRingsCore.lean
Standalone, Mathlib-free, strictly constructive Lean 4.36.0 formalization for Frontier F33
(ARR-2026-4A0ZVFDF8H8MWA0S):
"Good Slopes of Permutations over Finite Commutative Rings: Universal Local Rigidity,
Unit-Difference Clique Breakout, and Super-Totient Product Thresholds"

Scope:
  1. Pure-integer combinatorial lemmas for Theorem 1.1 (Universal Local Ring Rigidity):
     - Affine-plane Radon equidistribution (q + 1) M = q n + q M => q n = M,
     - Impossibility of all-coset coverage on fields (M = 1, q >= 2),
     - Composition-series nested pigeonhole step (preserving > (1 - 1/q) density and all-coset hits),
     - Averaging invariance step (q = q * b + C with b in {0, 1} forces constancy of b),
     - Sharp coset-rigidity dichotomy implying |G_R(f)| <= (q - 1) * M = |R^*|.
  2. Flag-shift clique-partition arithmetic for Theorem 1.2 (Unit-Difference Clique Breakout):
     - Exact (q - 1) q^{e - 2} disjoint q-clique count matching |R^*| = (q - 1) q^{e - 1},
     - Strict clique breakout q > q - 1 over Bhunia's p_0 - 1 ceiling.
  3. Super-totient breakout inequalities & coprime product bound for Theorem 1.3:
     - Equal-factor cyclic-shift breakout q^k - (q - 1)^{k - 1} > (q - 1)^k for all q >= 2, k >= 2,
     - Boolean ring universal ceiling 2^k - 1 vs |R^*| = 1,
     - Universal F_q-algebra cross-projection identity & strict breakout > |R^*|,
     - Coprime-characteristic product bound.
  4. Constructive decidable finite-ring certificates (no Classical.choice, no sorry):
     - F_2[eps]/(eps^2) swap: |G| = 2, cosets (1, 1), 2-clique of unit-difference good slopes,
     - F_3[eps]/(eps^2) swap: |G| = 6, cosets (2, 2, 2), two disjoint 3-cliques,
     - F_2[eps]/(eps^3) flag shift: |G| = 4, cosets (2, 2), verified 2-clique [0, 5],
     - F_2[x,y]/(x,y)^2 non-chain flag shift: |G| = 4, cosets (2, 2), two disjoint 2-cliques,
     - F_4 x F_2 cross-projection: |G| = 5 > |R^*| = 3,
     - F_3 x F_3 swap: |G| = 7 > |R^*| = 4.
-/

namespace GoodSlopesFiniteRingsCore

-- ============================================================================
-- Section 1: Pure-Integer Combinatorial Core of Theorem 1.1
-- ============================================================================

/-- Theorem 1.1 (Step 1: Affine-plane Radon equidistribution):
In F_q^2, summing all q + 1 line sums through (a_0, b_0) yields
(q + 1) * M = q * n + q * M, forcing q * n = M. -/
theorem thm_radon_plane_equidistribution (q M n : Nat)
    (hsum : (q + 1) * M = q * n + q * M) : q * n = M := by
  have h1 : (q + 1) * M = q * M + M := by
    rw [Nat.add_mul, Nat.one_mul]
  rw [h1, Nat.add_comm (q * n) (q * M)] at hsum
  exact (Nat.add_left_cancel hsum).symm

/-- Corollary: On a finite field (m = 0, M = 1) with q >= 2, all-coset coverage is impossible
because q * n = 1 has no natural-number solution. -/
theorem thm_field_radon_impossible (q n : Nat) (hq : 2 ≤ q) (h : q * n = 1) : False := by
  match n with
  | 0 =>
    simp at h
  | k + 1 =>
    have hge : 2 ≤ q * (k + 1) := by
      have h1 : q * 1 ≤ q * (k + 1) := Nat.mul_le_mul_left q (Nat.succ_le_succ (Nat.zero_le k))
      rw [Nat.mul_one] at h1
      exact Nat.le_trans hq h1
    rw [h] at hge
    exact Nat.not_succ_le_self 1 hge

/-- Helper: Sum of a list of natural numbers. -/
def sumList : List Nat → Nat
  | [] => 0
  | x :: xs => x + sumList xs

/-- Helper: Maximum of a list of natural numbers. -/
def maxList : List Nat → Nat
  | [] => 0
  | x :: xs => Nat.max x (maxList xs)

private theorem sumList_le_len_mul_bound (xs : List Nat) (B : Nat)
    (hle : ∀ x ∈ xs, x ≤ B) : sumList xs ≤ xs.length * B := by
  induction xs with
  | nil => simp [sumList]
  | cons a t ih =>
    simp only [sumList, List.length_cons]
    have ha : a ≤ B := hle a (List.mem_cons_self ..)
    have ht : sumList t ≤ t.length * B :=
      ih (fun x hx => hle x (List.mem_cons_of_mem a hx))
    have hmul : (t.length + 1) * B = B + t.length * B := by
      rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]
    rw [hmul]
    exact Nat.add_le_add ha ht

private theorem sumList_le_len_mul_max (xs : List Nat) :
    sumList xs ≤ xs.length * maxList xs := by
  apply sumList_le_len_mul_bound
  intro x hx
  induction xs with
  | nil => cases hx
  | cons a t ih =>
    simp only [maxList]
    cases hx with
    | head => exact Nat.le_max_left x (maxList t)
    | tail _ hmem => exact Nat.le_trans (ih hmem) (Nat.le_max_right a (maxList t))

private theorem sumList_le_pred_if_zero_mem (xs : List Nat) (B : Nat)
    (hle : ∀ x ∈ xs, x ≤ B) (hzero : 0 ∈ xs) :
    sumList xs ≤ (xs.length - 1) * B := by
  induction xs with
  | nil => cases hzero
  | cons a t ih =>
    simp only [sumList, List.length_cons, Nat.add_sub_cancel]
    cases hzero with
    | head =>
      simp only [Nat.zero_add]
      exact sumList_le_len_mul_bound t B (fun x hx => hle x (List.mem_cons_of_mem 0 hx))
    | tail _ hmem =>
      have ht_pos : 1 ≤ t.length := by
        cases t with
        | nil => cases hmem
        | cons _ _ => exact Nat.succ_le_succ (Nat.zero_le _)
      have ha : a ≤ B := hle a (List.mem_cons_self ..)
      have ht : sumList t ≤ (t.length - 1) * B :=
        ih (fun x hx => hle x (List.mem_cons_of_mem a hx)) hmem
      have hsum : a + sumList t ≤ B + (t.length - 1) * B := Nat.add_le_add ha ht
      have hmul : B + (t.length - 1) * B = t.length * B := by
        have h1 : B + (t.length - 1) * B = (1 + (t.length - 1)) * B := by
          rw [Nat.add_mul, Nat.one_mul]
        rw [h1, Nat.add_comm 1 (t.length - 1), Nat.sub_add_cancel ht_pos]
      rw [← hmul]
      exact hsum

/-- Theorem 1.1 (Step 2: Composition-series nested pigeonhole step):
If a coset C_i of J_i is partitioned into q cosets of J_{i-1} of size M each,
with intersection sizes xs (xs.length = q, every x <= M), and the total intersection
satisfies sumList xs > (q - 1) * M, then:
  (a) EVERY sub-coset is hit (every x >= 1), AND
  (b) the densest sub-coset satisfies q * maxList xs > (q - 1) * M, preserving
      strict density > 1 - 1/q down to the singleton C_0 = {m_0}. -/
theorem thm_nested_pigeonhole_step (q M : Nat) (xs : List Nat)
    (hlen : xs.length = q)
    (hle : ∀ x ∈ xs, x ≤ M)
    (hgt : (q - 1) * M < sumList xs) :
    (∀ x ∈ xs, 1 ≤ x) ∧ (q - 1) * M < q * maxList xs := by
  constructor
  · intro x hx
    match x with
    | 0 =>
      have hbad := sumList_le_pred_if_zero_mem xs M hle hx
      rw [hlen] at hbad
      exact False.elim (Nat.not_lt.mpr hbad hgt)
    | k + 1 => exact Nat.succ_le_succ (Nat.zero_le k)
  · have hmax := sumList_le_len_mul_max xs
    rw [hlen] at hmax
    exact Nat.lt_of_lt_of_le hgt hmax

/-- Theorem 1.1 (Step 3: Averaging invariance step):
For any two elements y1, y2 in the same coset z + J_i/J_{i-1}, if
q = q * b1 + C and q = q * b2 + C with q >= 1, then b1 = b2. -/
theorem thm_averaging_invariance_step (q b1 b2 C : Nat) (hq : 1 ≤ q)
    (h1 : q = q * b1 + C) (h2 : q = q * b2 + C) : b1 = b2 := by
  have heq : q * b1 + C = q * b2 + C := h1.symm.trans h2
  have hmul : q * b1 = q * b2 := Nat.add_right_cancel heq
  exact Nat.eq_of_mul_eq_mul_left hq hmul

/-- Theorem 1.1 (Consequence: Universal Local Ring Totient Bound):
If a good-slope set has coset intersection sizes xs across the q cosets of m
(each <= M), and either misses a coset (0 in xs) or satisfies q * x <= (q - 1) * M
for every coset x in xs, then sumList xs <= (q - 1) * M = |R^*|. -/
theorem thm_coset_rigidity_dichotomy_bound (q M : Nat) (hq : 1 ≤ q) (xs : List Nat)
    (hlen : xs.length = q)
    (hle : ∀ x ∈ xs, x ≤ M)
    (hdich : (0 ∈ xs) ∨ (∀ x ∈ xs, q * x ≤ (q - 1) * M)) :
    sumList xs ≤ (q - 1) * M := by
  cases hdich with
  | inl hzero =>
    have h := sumList_le_pred_if_zero_mem xs M hle hzero
    rw [hlen] at h
    exact h
  | inr hcap =>
    have hqsum : q * sumList xs ≤ xs.length * ((q - 1) * M) := by
      clear hlen hle
      induction xs with
      | nil => simp [sumList]
      | cons a t ih =>
        simp only [sumList, List.length_cons]
        rw [Nat.mul_add]
        have ha : q * a ≤ (q - 1) * M := hcap a (List.mem_cons_self ..)
        have ht : q * sumList t ≤ t.length * ((q - 1) * M) :=
          ih (fun x hx => hcap x (List.mem_cons_of_mem a hx))
        have hrhs : (t.length + 1) * ((q - 1) * M) = (q - 1) * M + t.length * ((q - 1) * M) := by
          rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]
        rw [hrhs]
        exact Nat.add_le_add ha ht
    rw [hlen] at hqsum
    exact Nat.le_of_mul_le_mul_left hqsum hq

-- ============================================================================
-- Section 2: Flag-Shift Clique-Breakout Arithmetic (Theorem 1.2)
-- ============================================================================

/-- Theorem 1.2: Exact clique-partition count for any equicharacteristic local ring
of F_q-dimension e >= 2: q cosets * ((q - 1) * q^{e - 2}) = (q - 1) * q^{e - 1} = |R^*|,
and the unit-difference clique number q strictly exceeds Bhunia's Z_n bound q - 1. -/
theorem thm_flag_shift_clique_partition (q e : Nat) (hq : 2 ≤ q) (he : 2 ≤ e) :
    q * ((q - 1) * q ^ (e - 2)) = (q - 1) * q ^ (e - 1) ∧ q - 1 < q := by
  constructor
  · have hexp : e - 1 = (e - 2) + 1 := by omega
    rw [hexp, Nat.pow_succ, Nat.mul_left_comm, Nat.mul_comm q (q ^ (e - 2))]
  · omega

-- ============================================================================
-- Section 3: Super-Totient Product Breakout & Coprime Rigidity (Theorem 1.3)
-- ============================================================================

private theorem pow_strict_mono_base (a b n : Nat) (hab : a < b) (hn : 1 ≤ n) :
    a ^ n < b ^ n := by
  induction n with
  | zero => omega
  | succ m ih =>
    match m with
    | 0 =>
      rw [Nat.zero_add, Nat.pow_one, Nat.pow_one]
      exact hab
    | j + 1 =>
      have hprev : a ^ (j + 1) < b ^ (j + 1) := ih (Nat.succ_le_succ (Nat.zero_le j))
      rw [Nat.pow_succ, Nat.pow_succ]
      have hb_pos : 0 < b := Nat.lt_of_le_of_lt (Nat.zero_le a) hab
      have h1 : a ^ (j + 1) * a ≤ a ^ (j + 1) * b :=
        Nat.mul_le_mul_left _ (Nat.le_of_lt hab)
      have h2 : a ^ (j + 1) * b < b ^ (j + 1) * b :=
        Nat.mul_lt_mul_of_pos_right hprev hb_pos
      exact Nat.lt_of_le_of_lt h1 h2

/-- Theorem 1.3(b): For every residue field size q >= 2 and every exponent k >= 2,
the cyclic-shift good-slope factor q^k - (q - 1)^{k - 1} strictly exceeds the unit
factor (q - 1)^k. -/
theorem thm_cyclic_shift_super_totient_strict (q k : Nat) (hq : 2 ≤ q) (hk : 2 ≤ k) :
    (q - 1) ^ k + (q - 1) ^ (k - 1) < q ^ k := by
  generalize hm : k - 1 = m
  have hk1 : k = m + 1 := by omega
  have hm1 : 1 ≤ m := by omega
  rw [hk1, Nat.pow_succ, Nat.pow_succ]
  have hfac : (q - 1) ^ m * (q - 1) + (q - 1) ^ m = q * (q - 1) ^ m := by
    have h1 : (q - 1) ^ m * (q - 1) + (q - 1) ^ m = (q - 1) ^ m * ((q - 1) + 1) := by
      rw [Nat.mul_add, Nat.mul_one]
    rw [h1, Nat.sub_add_cancel (by omega : 1 ≤ q), Nat.mul_comm]
  rw [hfac, Nat.mul_comm (q ^ m) q]
  have hlt : (q - 1) ^ m < q ^ m :=
    pow_strict_mono_base (q - 1) q m (by omega) hm1
  exact Nat.mul_lt_mul_of_pos_left hlt (by omega)

/-- Corollary: On any finite local ring R_0 with |R_0| = q * M (M >= 1),
the cyclic shift on R_0^k (k >= 2) achieves strictly more good slopes than |(R_0^k)^*|. -/
theorem thm_local_power_super_totient (q M k : Nat) (hq : 2 ≤ q) (hM : 1 ≤ M) (hk : 2 ≤ k) :
    M ^ k * (q - 1) ^ k < M ^ k * (q ^ k - (q - 1) ^ (k - 1)) := by
  have hstrict := thm_cyclic_shift_super_totient_strict q k hq hk
  have hsub : (q - 1) ^ k < q ^ k - (q - 1) ^ (k - 1) := by omega
  have hMk : 0 < M ^ k := Nat.pow_pos hM
  exact Nat.mul_lt_mul_of_pos_left hsub hMk

/-- Theorem 1.3(b) Boolean specialization: on F_2^k (k >= 2), the cyclic shift attains
the universal ceiling 2^k - 1 against unit group size 1. -/
theorem thm_boolean_ring_universal_ceiling (k : Nat) :
    2 ^ k - (2 - 1) ^ (k - 1) = 2 ^ k - 1 ∧ (2 - 1) ^ k = 1 := by
  simp

/-- Theorem 1.3(c): Exact integer algebraic identity for the universal F_q-algebra
cross-projection on R_1 x F_q: if U = |R_1^*|, N_0 = |{z in R_1^* : l(z) = 0}|,
and (q - 1) * N_1 = U - N_0 with N_1 >= 1 and q >= 2, then
(U - N_0) + U + (q - 2) * (U - N_1) = U * (q - 1) + N_1 > U * (q - 1). -/
theorem thm_fq_algebra_super_totient_identity (q U N0 N1 : Nat)
    (hq : 2 ≤ q) (hN1le : N1 ≤ U) (hN1pos : 1 ≤ N1)
    (hbal : (q - 1) * N1 = U - N0) :
    (U - N0) + U + (q - 2) * (U - N1) = U * (q - 1) + N1 ∧
    U * (q - 1) < U * (q - 1) + N1 := by
  constructor
  · have hq2 : q - 1 = (q - 2) + 1 := by omega
    have hsplit : (q - 2) * N1 + N1 = U - N0 := by
      have h1 : (q - 2) * N1 + N1 = ((q - 2) + 1) * N1 := by
        rw [Nat.add_mul, Nat.one_mul]
      rw [h1, ← hq2, hbal]
    have hmul_sub : (q - 2) * (U - N1) + (q - 2) * N1 = (q - 2) * U := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hN1le]
    have hU : U * (q - 1) = (q - 2) * U + U := by
      rw [hq2, Nat.mul_add, Nat.mul_one, Nat.mul_comm U (q - 2)]
    omega
  · omega

/-- Theorem 1.3(a) helper: Pairwise inequality on two lists of natural numbers. -/
inductive PairwiseLe : List Nat → List Nat → Prop
  | nil : PairwiseLe [] []
  | cons {a b : Nat} {xs ys : List Nat} : a ≤ b → PairwiseLe xs ys → PairwiseLe (a :: xs) (b :: ys)

/-- Product of a list of natural numbers. -/
def prodList : List Nat → Nat
  | [] => 1
  | x :: xs => x * prodList xs

/-- Theorem 1.3(a): Product of per-factor bounds yields the coprime-characteristic totient bound. -/
theorem thm_coprime_product_bound (ss us : List Nat) (h : PairwiseLe ss us) :
    prodList ss ≤ prodList us := by
  induction h with
  | nil => exact Nat.le_refl 1
  | cons hab _ ih =>
    simp only [prodList]
    exact Nat.mul_le_mul hab ih

-- ============================================================================
-- Section 4: Constructive Decidable Finite-Ring Certificates
-- ============================================================================

/-- Check whether a function g : Nat -> Nat on {0, ..., n - 1} is a bijection. -/
def isBijection (n : Nat) (g : Nat → Nat) : Bool :=
  (List.range n).all fun y => (List.range n).any fun x => g x == y

/-- List all good slopes of f : Nat -> Nat over a finite ring given by add/mul tables. -/
def goodSlopeList (n : Nat) (add mul : Nat → Nat → Nat) (f : Nat → Nat) : List Nat :=
  (List.range n).filter fun m => isBijection n (fun x => add (f x) (mul m x))

/-- Check that a list of natural numbers has no duplicate elements. -/
def listNodup : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && listNodup xs

/-- Verify that `clique` is a duplicate-free subset of `gs` of size `k` whose pairwise distinct
differences all satisfy `isUnitDiff a b = true`. -/
def verifyUnitClique (gs clique : List Nat) (isUnitDiff : Nat → Nat → Bool) (k : Nat) : Bool :=
  listNodup clique &&
  clique.length == k &&
  clique.all (fun m => gs.contains m) &&
  clique.all (fun a => clique.all (fun b => a == b || isUnitDiff a b))

-- Certificate 1: F_2[eps]/(eps^2), elements encoded as 2*a + b (a, b in {0, 1})
def f2DualAdd (x y : Nat) : Nat :=
  let a1 := x / 2; let b1 := x % 2
  let a2 := y / 2; let b2 := y % 2
  2 * ((a1 + a2) % 2) + ((b1 + b2) % 2)

def f2DualMul (x y : Nat) : Nat :=
  let a1 := x / 2; let b1 := x % 2
  let a2 := y / 2; let b2 := y % 2
  2 * ((a1 * a2) % 2) + ((a1 * b2 + b1 * a2) % 2)

def f2DualSwap (x : Nat) : Nat :=
  2 * (x % 2) + (x / 2)

def f2DualUnitDiff (x y : Nat) : Bool :=
  (x / 2) != (y / 2)

theorem cert_F2_dual_swap_clique2 :
    let gs := goodSlopeList 4 f2DualAdd f2DualMul f2DualSwap
    gs.length == 2 &&
    verifyUnitClique gs [0, 3] f2DualUnitDiff 2 = true := by
  decide

-- Certificate 2: F_3[eps]/(eps^2), elements encoded as 3*a + b (a, b in {0, 1, 2})
def f3DualAdd (x y : Nat) : Nat :=
  let a1 := x / 3; let b1 := x % 3
  let a2 := y / 3; let b2 := y % 3
  3 * ((a1 + a2) % 3) + ((b1 + b2) % 3)

def f3DualMul (x y : Nat) : Nat :=
  let a1 := x / 3; let b1 := x % 3
  let a2 := y / 3; let b2 := y % 3
  3 * ((a1 * a2) % 3) + ((a1 * b2 + b1 * a2) % 3)

def f3DualSwap (x : Nat) : Nat :=
  3 * (x % 3) + (x / 3)

def f3DualUnitDiff (x y : Nat) : Bool :=
  (x / 3) != (y / 3)

theorem cert_F3_dual_swap_clique3 :
    let gs := goodSlopeList 9 f3DualAdd f3DualMul f3DualSwap
    gs.length == 6 &&
    verifyUnitClique gs [0, 4, 7] f3DualUnitDiff 3 &&
    verifyUnitClique gs [1, 5, 8] f3DualUnitDiff 3 = true := by
  decide

-- Certificate 3: F_2[eps]/(eps^3), elements encoded as 4*a0 + 2*a1 + a2
def f2Eps3Add (x y : Nat) : Nat :=
  let a0 := x / 4; let a1 := (x / 2) % 2; let a2 := x % 2
  let b0 := y / 4; let b1 := (y / 2) % 2; let b2 := y % 2
  4 * ((a0 + b0) % 2) + 2 * ((a1 + b1) % 2) + ((a2 + b2) % 2)

def f2Eps3Mul (x y : Nat) : Nat :=
  let a0 := x / 4; let a1 := (x / 2) % 2; let a2 := x % 2
  let b0 := y / 4; let b1 := (y / 2) % 2; let b2 := y % 2
  4 * ((a0 * b0) % 2) + 2 * ((a0 * b1 + a1 * b0) % 2) + ((a0 * b2 + a1 * b1 + a2 * b0) % 2)

def f2Eps3Shift (x : Nat) : Nat :=
  let a0 := x / 4; let a1 := (x / 2) % 2; let a2 := x % 2
  4 * a1 + 2 * a2 + a0

def f2Bit3UnitDiff (x y : Nat) : Bool :=
  (x / 4) != (y / 4)

theorem cert_F2_eps3_shift_clique2 :
    let gs := goodSlopeList 8 f2Eps3Add f2Eps3Mul f2Eps3Shift
    gs.length == 4 &&
    (gs.filter (fun m => m / 4 == 0)).length == 2 &&
    (gs.filter (fun m => m / 4 == 1)).length == 2 &&
    verifyUnitClique gs [0, 5] f2Bit3UnitDiff 2 = true := by
  decide

-- Certificate 4: Non-chain local ring F_2[x,y]/(x,y)^2, elements encoded as 4*a0 + 2*a1 + a2
def f2XYMul (x y : Nat) : Nat :=
  let a0 := x / 4; let a1 := (x / 2) % 2; let a2 := x % 2
  let b0 := y / 4; let b1 := (y / 2) % 2; let b2 := y % 2
  4 * ((a0 * b0) % 2) + 2 * ((a0 * b1 + a1 * b0) % 2) + ((a0 * b2 + a2 * b0) % 2)

theorem cert_F2_xy_nonchain_shift_clique2 :
    let gs := goodSlopeList 8 f2Eps3Add f2XYMul f2Eps3Shift
    gs.length == 4 &&
    (gs.filter (fun m => m / 4 == 0)).length == 2 &&
    (gs.filter (fun m => m / 4 == 1)).length == 2 &&
    verifyUnitClique gs [0, 5] f2Bit3UnitDiff 2 &&
    verifyUnitClique gs [2, 6] f2Bit3UnitDiff 2 = true := by
  decide

-- Certificate 5: F_4 x F_2 cross-projection achieving |G| = 5 > |R^*| = 3
-- Elements encoded as 4*x0 + 2*x1 + y (x = x0 + x1*t in F_4, t^2 = 1 + t; y in F_2)
def f4xF2Mul (u v : Nat) : Nat :=
  let x0 := u / 4; let x1 := (u / 2) % 2; let y := u % 2
  let a0 := v / 4; let a1 := (v / 2) % 2; let b := v % 2
  let c0 := (x0 * a0 + x1 * a1) % 2
  let c1 := (x0 * a1 + x1 * a0 + x1 * a1) % 2
  4 * c0 + 2 * c1 + ((y * b) % 2)

def f4xF2CrossProj (u : Nat) : Nat :=
  let x0 := u / 4; let x1 := (u / 2) % 2; let y := u % 2
  4 * y + 2 * x1 + x0

theorem cert_F4_x_F2_super_totient_5 :
    (goodSlopeList 8 f2Eps3Add f4xF2Mul f4xF2CrossProj).length = 5 := by
  decide

-- Certificate 6: F_3 x F_3 swap achieving |G| = 7 > |R^*| = 4
def f3xF3Mul (u v : Nat) : Nat :=
  3 * (((u / 3) * (v / 3)) % 3) + (((u % 3) * (v % 3)) % 3)

theorem cert_F3_x_F3_super_totient_7 :
    (goodSlopeList 9 f3DualAdd f3xF3Mul f3DualSwap).length = 7 := by
  decide

end GoodSlopesFiniteRingsCore
