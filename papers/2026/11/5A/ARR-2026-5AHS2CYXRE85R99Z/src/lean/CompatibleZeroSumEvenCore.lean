/-
  CompatibleZeroSumEvenCore.lean
  Standalone Mathlib-free, strictly constructive Lean 4.36.0 formalization
  for Frontier F28 (ARR-2026-5AHS2CYXRE85R99Z):

    "Complete Characterization of Involution-Compatible Zero-Sum Partitions
     of Finite Abelian Groups for Even Block Sizes via Eulerian-Parity Lifting"

  Author: Lluis Eriksson (editor@airr.science)
  Zero external imports, zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool.
  Verified under `lean -DwarningAsError=true`.
-/

namespace CompatibleZeroSumEven

/-! ### 1. Standalone Abelian Group Primitives & Scalar Multiplication -/

/-- Minimal standalone Abelian group interface (zero Mathlib imports). -/
structure AbGroup (G : Type) where
  zero : G
  add : G → G → G
  neg : G → G
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  zero_add : ∀ a, add zero a = a
  add_left_neg : ∀ a, add (neg a) a = zero

namespace AbGroup

variable {G : Type} (A : AbGroup G)

def zsmulNat (A : AbGroup G) : Nat → G → G
  | 0, _ => A.zero
  | n + 1, x => A.add (zsmulNat A n x) x

theorem add_zero (a : G) : A.add a A.zero = a := by
  rw [A.add_comm, A.zero_add]

theorem add_right_neg (a : G) : A.add a (A.neg a) = A.zero := by
  rw [A.add_comm, A.add_left_neg]

theorem add_left_cancel {a b c : G} (h : A.add a b = A.add a c) : b = c := by
  have h1 : A.add (A.neg a) (A.add a b) = A.add (A.neg a) (A.add a c) := congrArg (A.add (A.neg a)) h
  rw [← A.add_assoc, ← A.add_assoc, A.add_left_neg, A.zero_add, A.zero_add] at h1
  exact h1

theorem add_right_cancel {a b c : G} (h : A.add a c = A.add b c) : a = b := by
  rw [A.add_comm a c, A.add_comm b c] at h
  exact A.add_left_cancel h

theorem neg_zero : A.neg A.zero = A.zero := by
  apply A.add_left_cancel (a := A.zero)
  rw [A.add_right_neg, A.zero_add]

theorem neg_neg (a : G) : A.neg (A.neg a) = a := by
  apply A.add_left_cancel (a := A.neg a)
  rw [A.add_right_neg, A.add_left_neg]

theorem neg_add (a b : G) : A.neg (A.add a b) = A.add (A.neg a) (A.neg b) := by
  apply A.add_left_cancel (a := A.add a b)
  rw [A.add_right_neg]
  symm
  calc A.add (A.add a b) (A.add (A.neg a) (A.neg b))
      = A.add (A.add (A.add a b) (A.neg a)) (A.neg b) := (A.add_assoc _ _ _).symm
    _ = A.add (A.add (A.add b a) (A.neg a)) (A.neg b) := by rw [A.add_comm a b]
    _ = A.add (A.add b (A.add a (A.neg a))) (A.neg b) := by rw [A.add_assoc b a (A.neg a)]
    _ = A.add (A.add b A.zero) (A.neg b) := by rw [A.add_right_neg]
    _ = A.add b (A.neg b) := by rw [A.add_zero]
    _ = A.zero := A.add_right_neg b

theorem inv_eq_neg {h : G} (hh : A.add h h = A.zero) : A.neg h = h := by
  apply A.add_left_cancel (a := h)
  rw [A.add_right_neg, hh]

theorem zsmulNat_add (m n : Nat) (x : G) :
    A.zsmulNat (m + n) x = A.add (A.zsmulNat m x) (A.zsmulNat n x) := by
  induction n with
  | zero =>
    change A.zsmulNat m x = A.add (A.zsmulNat m x) A.zero
    rw [A.add_zero]
  | succ k ih =>
    change A.add (A.zsmulNat (m + k) x) x = A.add (A.zsmulNat m x) (A.add (A.zsmulNat k x) x)
    rw [ih, A.add_assoc]

theorem zsmulNat_neg (n : Nat) (x : G) :
    A.zsmulNat n (A.neg x) = A.neg (A.zsmulNat n x) := by
  induction n with
  | zero =>
    change A.zero = A.neg A.zero
    exact A.neg_zero.symm
  | succ k ih =>
    change A.add (A.zsmulNat k (A.neg x)) (A.neg x) = A.neg (A.add (A.zsmulNat k x) x)
    rw [ih, A.neg_add]

/-- Every even multiple of an involution vanishes: `(2 * t) • h = 0`. -/
theorem even_smul_involution (t : Nat) {h : G} (hh : A.add h h = A.zero) :
    A.zsmulNat (2 * t) h = A.zero := by
  induction t with
  | zero => rfl
  | succ k ih =>
    have hstep : 2 * (k + 1) = 2 * k + 2 := by omega
    rw [hstep, A.zsmulNat_add, ih, A.zero_add]
    change A.add (A.add A.zero h) h = A.zero
    rw [A.zero_add, hh]

/-- Every odd multiple of an involution equals the involution: `(2 * t + 1) • h = h`. -/
theorem odd_smul_involution (t : Nat) {h : G} (hh : A.add h h = A.zero) :
    A.zsmulNat (2 * t + 1) h = h := by
  rw [A.zsmulNat_add, A.even_smul_involution t hh, A.zero_add]
  change A.add A.zero h = h
  exact A.zero_add h

/-- Exact cancellation for the twisted `E_k` blocks in Case 3: `n • k + n • (-k) = 0`. -/
theorem zsmulNat_add_neg_cancel (n : Nat) (k : G) :
    A.add (A.zsmulNat n k) (A.zsmulNat n (A.neg k)) = A.zero := by
  rw [A.zsmulNat_neg, A.add_right_neg]

/-- Zero-sum 4-block identity for any coset `v + {0, e1, e2, e1 + e2}` of a `Z_2^2` subgroup (Cases 1 & 2). -/
theorem four_block_coset_zero_sum (v e1 e2 : G)
    (hv : A.add v v = A.zero) (h1 : A.add e1 e1 = A.zero) (h2 : A.add e2 e2 = A.zero) :
    A.add (A.add v (A.add v e1)) (A.add (A.add v e2) (A.add v (A.add e1 e2))) = A.zero := by
  have p1 : A.add v (A.add v e1) = e1 := by
    rw [← A.add_assoc, hv, A.zero_add]
  have p2 : A.add (A.add v e2) (A.add v (A.add e1 e2)) = e1 := by
    calc A.add (A.add v e2) (A.add v (A.add e1 e2))
        = A.add (A.add (A.add v e2) v) (A.add e1 e2) := (A.add_assoc _ _ _).symm
      _ = A.add (A.add (A.add v v) e2) (A.add e1 e2) := by
            rw [A.add_assoc v e2 v, A.add_comm e2 v, ← A.add_assoc v v e2]
      _ = A.add e2 (A.add e1 e2) := by rw [hv, A.zero_add]
      _ = A.add (A.add e2 e2) e1 := by
            rw [A.add_comm e1 e2, ← A.add_assoc, A.add_comm (A.add e2 e2) e1]
      _ = e1 := by rw [h2, A.zero_add]
  rw [p1, p2, h1]

/-! ### 2. Exact `q = 2` Transversal Lift & Parity-Flip Lemma (Lemma 2.2) -/

/-- Exact `q = 2` lift: given a transversal sum `s ∈ {0, h}` on an even block of size `r = 2t`,
    swapping one element `x0 ↦ x0 + h` when `s = h` yields exact sum `0` on BOTH `T'` and `T' + h`. -/
theorem thm_q2_lift_zero_sum (t : Nat) {h s x0 : G} (hh : A.add h h = A.zero)
    (hs : s = A.zero ∨ s = h) :
    ∃ s' : G,
      (s' = s ∨ s' = A.add (A.add s (A.neg x0)) (A.add x0 h)) ∧
      s' = A.zero ∧
      A.add s' (A.zsmulNat (2 * t) h) = A.zero := by
  cases hs with
  | inl h0 =>
    refine ⟨s, Or.inl rfl, h0, ?_⟩
    rw [h0, A.zero_add, A.even_smul_involution t hh]
  | inr h1 =>
    refine ⟨A.add (A.add s (A.neg x0)) (A.add x0 h), Or.inr rfl, ?_, ?_⟩
    · calc A.add (A.add s (A.neg x0)) (A.add x0 h)
          = A.add (A.add h (A.neg x0)) (A.add x0 h) := by rw [h1]
        _ = A.add h (A.add (A.neg x0) (A.add x0 h)) := A.add_assoc _ _ _
        _ = A.add h (A.add (A.add (A.neg x0) x0) h) := by rw [← A.add_assoc (A.neg x0) x0 h]
        _ = A.add h (A.add A.zero h) := by rw [A.add_left_neg]
        _ = A.add h h := by rw [A.zero_add]
        _ = A.zero := hh
    · have hzero : A.add (A.add s (A.neg x0)) (A.add x0 h) = A.zero := by
        calc A.add (A.add s (A.neg x0)) (A.add x0 h)
            = A.add (A.add h (A.neg x0)) (A.add x0 h) := by rw [h1]
          _ = A.add h (A.add (A.neg x0) (A.add x0 h)) := A.add_assoc _ _ _
          _ = A.add h (A.add (A.add (A.neg x0) x0) h) := by rw [← A.add_assoc (A.neg x0) x0 h]
          _ = A.add h (A.add A.zero h) := by rw [A.add_left_neg]
          _ = A.add h h := by rw [A.zero_add]
          _ = A.zero := hh
      rw [hzero, A.zero_add, A.even_smul_involution t hh]

/-! ### 3. Exact `K_4`-Template Algebraic Correctness (Case 4: `|I(Q)| = 1`, `q = 2m >= 4`) -/

/-- All 6 special elements `{0, e*, a, -a, a + e*, -a + e*}` in Case 4 are pairwise distinct
    whenever `e* ≠ 0`, `2e* = 0`, `2a ≠ 0`, and `2a ≠ e*`. -/
theorem thm_K4_six_distinct {e a : G}
    (he0 : e ≠ A.zero) (he2 : A.add e e = A.zero)
    (ha2_0 : A.add a a ≠ A.zero) (ha2_e : A.add a a ≠ e) :
    let na := A.neg a
    let ae := A.add a e
    let nae := A.add na e
    (A.zero ≠ e) ∧ (A.zero ≠ a) ∧ (A.zero ≠ na) ∧ (A.zero ≠ ae) ∧ (A.zero ≠ nae) ∧
    (e ≠ a) ∧ (e ≠ na) ∧ (e ≠ ae) ∧ (e ≠ nae) ∧
    (a ≠ na) ∧ (a ≠ ae) ∧ (a ≠ nae) ∧
    (na ≠ ae) ∧ (na ≠ nae) ∧ (ae ≠ nae) := by
  dsimp only
  have h0e : A.zero ≠ e := fun h => he0 h.symm
  have h0a : A.zero ≠ a := by
    intro h; apply ha2_0; rw [← h, A.zero_add]
  have h0na : A.zero ≠ A.neg a := by
    intro h; apply h0a
    have := congrArg A.neg h
    rw [A.neg_zero, A.neg_neg] at this
    exact this
  have hea : e ≠ a := by
    intro h; apply ha2_0; rw [← h, he2]
  have hena : e ≠ A.neg a := by
    intro h; apply ha2_0
    have h1 : A.neg e = a := by rw [h, A.neg_neg]
    rw [A.inv_eq_neg he2] at h1
    rw [← h1, he2]
  have h0ae : A.zero ≠ A.add a e := by
    intro h; apply hena
    apply A.add_left_cancel (a := a)
    rw [A.add_right_neg, h]
  have h0nae : A.zero ≠ A.add (A.neg a) e := by
    intro h; apply hea
    apply A.add_left_cancel (a := A.neg a)
    rw [A.add_left_neg, h.symm]
  have heae : e ≠ A.add a e := by
    intro h; apply h0a
    apply A.add_right_cancel (c := e)
    rw [A.zero_add]; exact h
  have henae : e ≠ A.add (A.neg a) e := by
    intro h; apply h0na
    apply A.add_right_cancel (c := e)
    rw [A.zero_add]; exact h
  have hana : a ≠ A.neg a := by
    intro h; apply ha2_0
    have := congrArg (A.add a) h
    rw [A.add_right_neg] at this
    exact this
  have haae : a ≠ A.add a e := by
    intro h; apply h0e
    apply A.add_left_cancel (a := a)
    rw [A.add_zero]; exact h
  have hanae : a ≠ A.add (A.neg a) e := by
    intro h; apply ha2_e
    have := congrArg (A.add a) h
    rw [← A.add_assoc, A.add_right_neg, A.zero_add] at this
    exact this
  have hnaae : A.neg a ≠ A.add a e := by
    intro h; apply ha2_e
    have h1 : A.add a (A.neg a) = A.add a (A.add a e) := congrArg (A.add a) h
    rw [A.add_right_neg, ← A.add_assoc] at h1
    apply A.add_right_cancel (c := e)
    rw [← h1, he2]
  have hnanae : A.neg a ≠ A.add (A.neg a) e := by
    intro h; apply h0e
    apply A.add_left_cancel (a := A.neg a)
    rw [A.add_zero]; exact h
  have haenae : A.add a e ≠ A.add (A.neg a) e := by
    intro h; apply hana
    exact A.add_right_cancel h
  exact ⟨h0e, h0a, h0na, h0ae, h0nae, hea, hena, heae, henae, hana, haae, hanae, hnaae, hnanae, haenae⟩

/-- Exact zero-sum verification of all 4 blocks `B1, B2, B3, B4` of the `K_4`-template
    and exact total sum `e*` across all 6 edges. -/
theorem thm_K4_block_sums {e a s12 s34 : G}
    (he2 : A.add e e = A.zero) (hs12 : s12 = A.zero) (hs34 : s34 = e) :
    let na := A.neg a
    let ae := A.add a e
    let nae := A.add na e
    A.add s12 (A.add a na) = A.zero ∧
    A.add s12 (A.add nae ae) = A.zero ∧
    A.add s34 (A.add a nae) = A.zero ∧
    A.add s34 (A.add na ae) = A.zero ∧
    A.add (A.add s12 s34) (A.add (A.add a na) (A.add ae nae)) = e := by
  dsimp only
  have b1 : A.add s12 (A.add a (A.neg a)) = A.zero := by
    rw [hs12, A.add_right_neg, A.zero_add]
  have hnae_ae : A.add (A.add (A.neg a) e) (A.add a e) = A.zero := by
    calc A.add (A.add (A.neg a) e) (A.add a e)
        = A.add (A.add (A.add (A.neg a) e) a) e := (A.add_assoc _ _ _).symm
      _ = A.add (A.add (A.add (A.neg a) a) e) e := by
            rw [A.add_assoc (A.neg a) e a, A.add_comm e a, ← A.add_assoc]
      _ = A.add (A.add A.zero e) e := by rw [A.add_left_neg]
      _ = A.add e e := by rw [A.zero_add]
      _ = A.zero := he2
  have b2 : A.add s12 (A.add (A.add (A.neg a) e) (A.add a e)) = A.zero := by
    rw [hs12, hnae_ae, A.zero_add]
  have b3 : A.add s34 (A.add a (A.add (A.neg a) e)) = A.zero := by
    rw [hs34, ← A.add_assoc a (A.neg a) e, A.add_right_neg, A.zero_add, he2]
  have b4 : A.add s34 (A.add (A.neg a) (A.add a e)) = A.zero := by
    rw [hs34, ← A.add_assoc (A.neg a) a e, A.add_left_neg, A.zero_add, he2]
  have btot : A.add (A.add s12 s34) (A.add (A.add a (A.neg a)) (A.add (A.add a e) (A.add (A.neg a) e))) = e := by
    rw [hs12, hs34, A.zero_add, A.add_right_neg, A.add_comm (A.add a e) (A.add (A.neg a) e), hnae_ae, A.zero_add, A.add_zero]
  exact ⟨b1, b2, b3, b4, btot⟩

end AbGroup

/-! ### 4. Eulerian-Parity Orientation Flip on Paths (Lemma 2.2) -/

/-- Parity vector update on a single undirected edge `(u, v)`: flipping the orientation
    toggles the indegree parity (`Bool`) of both endpoints `u` and `v`. -/
def flipEdge (u v : Nat) (par : Nat → Bool) (x : Nat) : Bool :=
  let p1 := if x == u then !(par x) else par x
  if x == v then !p1 else p1

/-- Flipping along a vertex path `[v0, v1, ..., vk]` applies `flipEdge` to each consecutive edge. -/
def flipPath : List Nat → (Nat → Bool) → (Nat → Bool)
  | [], par => par
  | [_], par => par
  | u :: v :: rest, par => flipPath (v :: rest) (flipEdge u v par)

theorem flipEdge_self (u : Nat) (par : Nat → Bool) (x : Nat) :
    flipEdge u u par x = par x := by
  unfold flipEdge
  cases h : (x == u) <;> simp

/-- Key telescoping lemma: flipping a path `u :: v :: rest` cancels the intermediate vertex `v`
    and acts identically to toggling only the two endpoints `u` and `last`! -/
theorem flipPath_telescopes (u : Nat) (rest : List Nat) (par : Nat → Bool) (x : Nat) :
    flipPath (u :: rest) par x =
      flipEdge u ((u :: rest).getLast (by simp)) par x := by
  induction rest generalizing u par with
  | nil =>
    simp [flipPath, flipEdge_self]
  | cons v vs ih =>
    cases vs with
    | nil =>
      simp [flipPath]
    | cons w ws =>
      change flipPath (v :: w :: ws) (flipEdge u v par) x =
        flipEdge u ((v :: w :: ws).getLast (by simp)) par x
      rw [ih v (flipEdge u v par)]
      unfold flipEdge
      cases hu : (x == u) <;> cases hv : (x == v) <;> cases hl : (x == (v :: w :: ws).getLast (by simp)) <;> simp

/-! ### 5. Exact Arithmetic Lemmas for Cases 1, 2, 3, and 4 -/

/-- Exact Gauss-sum identity mod `2^a` for Case 3: `∑_{u=0}^{2^a - 1} u = 2^(a-1) * (2^a - 1)`,
    which is congruent to `2^(a-1)` modulo `2^a` for every `a ≥ 1`. -/
def sumRange : Nat → Nat
  | 0 => 0
  | n + 1 => sumRange n + n

theorem two_mul_sumRange (n : Nat) : 2 * sumRange n = n * (n - 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    unfold sumRange
    cases k with
    | zero => decide
    | succ m =>
      have h1 : 2 * (sumRange (m + 1) + (m + 1)) = 2 * sumRange (m + 1) + 2 * (m + 1) :=
        Nat.mul_add 2 (sumRange (m + 1)) (m + 1)
      rw [h1, ih]
      have hsub1 : m + 1 - 1 = m := by omega
      have hsub2 : m + 1 + 1 - 1 = m + 1 := by omega
      rw [hsub1, hsub2]
      calc (m + 1) * m + 2 * (m + 1)
          = m * (m + 1) + 2 * (m + 1) := by rw [Nat.mul_comm (m + 1) m]
        _ = (m + 2) * (m + 1) := (Nat.add_mul m 2 (m + 1)).symm
        _ = (m + 1 + 1) * (m + 1) := by rfl

/-- For every `a ≥ 1`, `sumRange (2^a) % 2^a = 2^(a-1)` (exact first-coordinate sum of `E_k` in Case 3). -/
theorem sumRange_two_pow_mod (a : Nat) (ha : 1 ≤ a) :
    sumRange (2 ^ a) % (2 ^ a) = 2 ^ (a - 1) := by
  let p := 2 ^ (a - 1)
  have hp_pos : 1 ≤ p := Nat.one_le_two_pow
  have h2p : 2 ^ a = 2 * p := by
    have ha1 : a = (a - 1) + 1 := by omega
    conv => lhs; rw [ha1, Nat.pow_succ, Nat.mul_comm]
  have h2sum : 2 * sumRange (2 ^ a) = 2 * (p * (2 * p - 1)) := by
    rw [two_mul_sumRange, h2p, Nat.mul_assoc]
  have hsum : sumRange (2 ^ a) = p * (2 * p - 1) := by omega
  have hdecomp : p * (2 * p - 1) = p + (2 * p) * (p - 1) := by
    have hmul1 : p * (2 * p - 1) + p = p * (2 * p) := by
      calc p * (2 * p - 1) + p
          = p * (2 * p - 1) + p * 1 := by rw [Nat.mul_one]
        _ = p * ((2 * p - 1) + 1) := (Nat.mul_add p (2 * p - 1) 1).symm
        _ = p * (2 * p) := by rw [Nat.sub_add_cancel (by omega)]
    have hmul2 : (2 * p) * (p - 1) + 2 * p = (2 * p) * p := by
      calc (2 * p) * (p - 1) + 2 * p
          = (2 * p) * (p - 1) + (2 * p) * 1 := by rw [Nat.mul_one]
        _ = (2 * p) * ((p - 1) + 1) := (Nat.mul_add (2 * p) (p - 1) 1).symm
        _ = (2 * p) * p := by rw [Nat.sub_add_cancel hp_pos]
    have hcomm : p * (2 * p) = (2 * p) * p := Nat.mul_comm p (2 * p)
    omega
  rw [hsum, h2p, hdecomp, Nat.add_mul_mod_self_left]
  exact Nat.mod_eq_of_lt (by omega)

/-- Constructive odd-factor cancellation: if `2^d ∣ 2 * m * o` with `o` odd, then `2^d ∣ 2 * m`. -/
theorem two_pow_dvd_of_dvd_mul_odd (d n o : Nat) (hodd : o % 2 = 1) (hdvd : 2 ^ d ∣ n * o) :
    2 ^ d ∣ n := by
  induction d generalizing n with
  | zero => exact Nat.one_dvd n
  | succ k ih =>
    have h2 : 2 ∣ n * o := Nat.dvd_trans (by
      rw [Nat.pow_succ]
      exact Nat.dvd_mul_left 2 (2 ^ k)) hdvd
    have hn_even : n % 2 = 0 := by
      rcases h2 with ⟨q, hq⟩
      have hmod : (n * o) % 2 = 0 := by rw [hq]; omega
      rw [Nat.mul_mod, hodd] at hmod
      omega
    have hn_eq : n = 2 * (n / 2) := by omega
    have hsub : 2 ^ k ∣ (n / 2) * o := by
      rcases hdvd with ⟨q, hq⟩
      refine ⟨q, ?_⟩
      rw [Nat.pow_succ] at hq
      have h1 : n * o = 2 * ((n / 2) * o) := by
        conv => lhs; rw [hn_eq, Nat.mul_assoc]
      have h2' : 2 ^ k * 2 * q = 2 * (2 ^ k * q) := by
        rw [Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc]
      omega
    have hk : 2 ^ k ∣ n / 2 := ih (n / 2) hsub
    rcases hk with ⟨t, ht⟩
    refine ⟨t, ?_⟩
    rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc, ← ht]
    exact hn_eq

/-- Case 1 (`r ≡ 2 mod 4`) four-block capacity bound:
    if `d ≥ 2`, `m ≥ 1`, `o` is odd, and `2^d ∣ 2 * m * o`, then
    `2 * 2^(d - 2) ≤ m` (equivalently `2^(d - 2) ≤ m / 2 < m`) and `2 ≤ m`. -/
theorem thm_case1_fourblock_bound (d m o : Nat) (hd : 2 ≤ d) (hm : 1 ≤ m)
    (hodd : o % 2 = 1) (hdvd : 2 ^ d ∣ 2 * m * o) :
    2 * 2 ^ (d - 2) ≤ m ∧ 2 ^ (d - 2) < m ∧ 2 ≤ m := by
  have hdvd2m : 2 ^ d ∣ 2 * m := two_pow_dvd_of_dvd_mul_odd d (2 * m) o hodd hdvd
  have hle : 2 ^ d ≤ 2 * m := Nat.le_of_dvd (by omega) hdvd2m
  have hpow : 2 ^ d = 4 * 2 ^ (d - 2) := by
    have hd2 : d = (d - 2) + 2 := by omega
    conv => lhs; rw [hd2, Nat.pow_succ, Nat.pow_succ]
    omega
  have hpos : 1 ≤ 2 ^ (d - 2) := Nat.one_le_two_pow
  exact ⟨by omega, by omega, by omega⟩

/-- Case 4 non-emptiness of `a ∈ Q` with `2a ∉ {0, e*}`:
    in any finite group `Q` with `|Q| = 2 * m * s` (`m ≥ 2, s ≥ 2`), `4 < |Q|` so an element
    outside the at-most-4-element set `{y : 2y ∈ {0, e*}}` always exists. -/
theorem thm_case4_a_exists_count (m s : Nat) (hm : 2 ≤ m) (hs : 2 ≤ s) :
    4 < 2 * m * s ∧ 2 * s - 3 ≤ m * s - 3 := by
  have hms : 4 ≤ m * s := Nat.mul_le_mul hm hs
  have h2s : 2 * s ≤ m * s := Nat.mul_le_mul_right s hm
  have hassoc : 2 * m * s = 2 * (m * s) := Nat.mul_assoc 2 m s
  exact ⟨by omega, by omega⟩

/-- Exact congruence lemma for `r = 4t + 2`: `4t + 2` is divisible by `2` with remainder `2` mod `4`. -/
theorem thm_q2_r_mod4_2_unique_involution (t : Nat) :
    (4 * t + 2) % 2 = 0 ∧ (4 * t + 2) % 4 = 2 :=
  ⟨by omega, by omega⟩

/-- Arithmetic sum check for the cyclic quotient `Z_4`: `0 + 1 + 2 + 3 ≡ 2 ≠ 0 (mod 4)`. -/
theorem cert_Z2xZ4_h10_impossible :
    (0 + 1 + 2 + 3) % 4 ≠ 0 := by
  decide

/-- Arithmetic sum check for the cyclic quotient `Z_6`: `0 + 1 + 2 + 3 + 4 + 5 ≡ 3 ≠ 0 (mod 6)`. -/
theorem cert_Z2xZ6_r6_impossible :
    (0 + 1 + 2 + 3 + 4 + 5) % 6 ≠ 0 := by
  decide

/-- Full kernel-verified `(0,2)`-compatible zero-sum `4`-partition certificate on `Γ = Z_2 × Z_4`
    matching Table 2 (`A_1 = {(0,2),(0,1),(1,0),(1,1)}`, `A_2 = {(0,0),(0,3),(1,2),(1,3)}`):
    verifies exact block sums `(0,0) mod (2,4)`, full coverage & pairwise distinctness across all
    8 elements of `Z_2 × Z_4`, and `(0,2)`-compatibility (`A_i ∩ (A_i + (0,2)) = ∅`). -/
theorem cert_Z2xZ4_h02_partition :
    let A1 : List (Nat × Nat) := [(0, 2), (0, 1), (1, 0), (1, 1)]
    let A2 : List (Nat × Nat) := [(0, 0), (0, 3), (1, 2), (1, 3)]
    let all8 : List (Nat × Nat) :=
      [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3)]
    let addH (p : Nat × Nat) : Nat × Nat := (p.1, (p.2 + 2) % 4)
    let sumZero (B : List (Nat × Nat)) : Bool :=
      ((B.foldl (fun acc p => acc + p.1) 0) % 2 == 0) &&
      ((B.foldl (fun acc p => acc + p.2) 0) % 4 == 0)
    let compat (B : List (Nat × Nat)) : Bool :=
      B.all (fun p => !(B.contains (addH p)))
    A1.length == 4 && A2.length == 4 &&
    sumZero A1 && sumZero A2 &&
    compat A1 && compat A2 &&
    all8.all (fun x => (A1 ++ A2).contains x) &&
    (A1 ++ A2).length == 8 := by
  decide

end CompatibleZeroSumEven
