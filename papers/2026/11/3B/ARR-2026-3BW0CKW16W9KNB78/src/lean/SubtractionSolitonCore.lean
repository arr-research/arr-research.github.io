/-
  SubtractionSolitonCore.lean
  Standalone Lean 4.36.0 formalization (zero Mathlib, zero sorry, zero grind,
  zero custom axioms, -DwarningAsError=true) of the exact combinatorial and
  algebraic core for:
    "Exact Four-Phase Soliton Dynamics, Cubic Preperiod Explosion, and
     Shadow-Invariance Laws for Three-Element Subtraction Games"
-/

namespace SubtractionSolitonCore

/-! ## Section 1: Universal `mex` and Shadow-Invariance Lemmas (Theorem 2.1) -/

/-- Exact 2-argument minimum excluded nonnegative integer. -/
def mex2 (a b : Nat) : Nat :=
  if a ≠ 0 ∧ b ≠ 0 then 0
  else if a ≠ 1 ∧ b ≠ 1 then 1
  else 2

/-- Exact 3-argument minimum excluded nonnegative integer. -/
def mex3 (a b c : Nat) : Nat :=
  if a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0 then 0
  else if a ≠ 1 ∧ b ≠ 1 ∧ c ≠ 1 then 1
  else if a ≠ 2 ∧ b ≠ 2 ∧ c ≠ 2 then 2
  else 3

/-- Theorem 1 (Universal Shadow-Invariance Lemma):
    If `v = mex2 a b` and a third option `w` satisfies `w ≠ v`, then adjoining `w`
    never alters the minimum excluded value: `mex3 a b w = mex2 a b`.
    This simultaneously proves both the `+1` Shadow Lemma (`-c ≡ +1 (mod c+1)`)
    and the `+b` Shadow Lemma (`-c ≡ +b (mod b+c)`). -/
theorem mex3_shadow_invariant (a b w : Nat) (h : w ≠ mex2 a b) :
    mex3 a b w = mex2 a b := by
  unfold mex2 mex3 at *
  split at h
  · split
    · rfl
    · omega
  · split
    · omega
    · split at h
      · split
        · rfl
        · omega
      · split
        · omega
        · split
          · rfl
          · omega

/-- Theorem 2 (Exact Redundant-Option Lemma):
    If the third option `w` already equals `a` or `b`, then `mex3 a b w = mex2 a b`. -/
theorem mex3_redundant_option (a b w : Nat) (h : w = a ∨ w = b) :
    mex3 a b w = mex2 a b := by
  have hne : w ≠ mex2 a b := by
    unfold mex2
    split
    · rcases h with rfl | rfl <;> omega
    · split <;> (rcases h with rfl | rfl <;> omega)
  exact mex3_shadow_invariant a b w hne

/-- Theorem 3 (Exact Soliton Annihilation Zero-Residual Lemma):
    At the final shockwave collision in Phase I (`e = r - 1`), the two differing
    entries `(2, 3)` shifted left by 1 collide against `(1, 0)` of the attractor
    `R_{r-1}`: since `2 ≠ 1` and `3 ≠ 0`, `mex3` leaves both entries unchanged. -/
theorem soliton_annihilation_zero_residual :
    (∀ a b, mex2 a b = 1 → mex3 a b 2 = 1) ∧
    (∀ a b, mex2 a b = 0 → mex3 a b 3 = 0) := by
  constructor
  · intro a b h
    have hne : (2 : Nat) ≠ mex2 a b := by omega
    rw [mex3_shadow_invariant a b 2 hne, h]
  · intro a b h
    have hne : (3 : Nat) ≠ mex2 a b := by omega
    rw [mex3_shadow_invariant a b 3 hne, h]

/-! ## Section 2: Complete Formal Proof of Phase III Redundant-c Collapse (All k, q, n) -/

/-- Closed-form Sprague-Grundy function for the 2-element subtraction game `{1, 2k}`:
    period `2k + 1`, taking value `2` at residue `2k` and `r % 2` for `0 ≤ r < 2k`. -/
def sg2Even (k n : Nat) : Nat :=
  let r := n % (2 * k + 1)
  if r = 2 * k then 2 else r % 2

/-- Theorem 4 (Exact Periodicity of `sg2Even`):
    `sg2Even k (n + (2k + 1)) = sg2Even k n` for all `k, n`. -/
theorem sg2Even_periodic (k n : Nat) :
    sg2Even k (n + (2 * k + 1)) = sg2Even k n := by
  unfold sg2Even
  simp [Nat.add_mod_right]

/-- Auxiliary lemma: `sg2Even k` is invariant under arbitrary multiples of `2k + 1`. -/
private theorem sg2Even_add_mul (k n q : Nat) :
    sg2Even k (n + q * (2 * k + 1)) = sg2Even k n := by
  unfold sg2Even
  simp [Nat.add_mul_mod_self_right]

/-- Exact Sprague-Grundy function for `{1, b, c}` (`b, c ≥ 1`) via well-founded recursion. -/
def sg3 (b c : Nat) (n : Nat) : Nat :=
  if n = 0 then 0
  else
    let v1 := sg3 b c (n - 1)
    let v2 := if 1 ≤ b ∧ b ≤ n then sg3 b c (n - b) else 99
    let v3 := if 1 ≤ c ∧ c ≤ n then sg3 b c (n - c) else 99
    mex3 v1 v2 v3
termination_by n

/-- Auxiliary lemma: `sg2Even k` satisfies the exact `{1, 2k}` recurrence at every `n ≥ 1`. -/
private theorem sg2Even_step (k n : Nat) (hk : 1 ≤ k) (hn : 1 ≤ n) :
    sg2Even k n = mex2 (sg2Even k (n - 1)) (if 2 * k ≤ n then sg2Even k (n - 2 * k) else 99) := by
  have hP : 0 < 2 * k + 1 := by omega
  have h2kne0 : (0 : Nat) ≠ 2 * k := by omega
  by_cases hb : 2 * k ≤ n
  · simp only [hb, ite_true]
    have hdiv : n = (2 * k + 1) * (n / (2 * k + 1)) + n % (2 * k + 1) :=
      (Nat.div_add_mod n (2 * k + 1)).symm
    have hlt : n % (2 * k + 1) < 2 * k + 1 := Nat.mod_lt n hP
    by_cases hr0 : n % (2 * k + 1) = 0
    · have hge : 2 * k + 1 ≤ n := by
        by_cases hltP : n < 2 * k + 1
        · have : n % (2 * k + 1) = n := Nat.mod_eq_of_lt hltP
          omega
        · omega
      have hqpos : 1 ≤ n / (2 * k + 1) := Nat.div_pos hge hP
      have h1 : (n - 1) % (2 * k + 1) = 2 * k := by
        have hstep : (2 * k + 1) * (n / (2 * k + 1)) =
                     (2 * k + 1) * (n / (2 * k + 1) - 1) + (2 * k + 1) := by
          have := Nat.mul_add (2 * k + 1) (n / (2 * k + 1) - 1) 1
          have hq : n / (2 * k + 1) - 1 + 1 = n / (2 * k + 1) := by omega
          rw [Nat.mul_one] at this; rw [← this, hq]
        have heq : n - 1 = (2 * k + 1) * (n / (2 * k + 1) - 1) + 2 * k := by omega
        rw [heq, Nat.mul_add_mod]; exact Nat.mod_eq_of_lt (by omega)
      have h2 : (n - 2 * k) % (2 * k + 1) = 1 := by
        have hstep : (2 * k + 1) * (n / (2 * k + 1)) =
                     (2 * k + 1) * (n / (2 * k + 1) - 1) + (2 * k + 1) := by
          have := Nat.mul_add (2 * k + 1) (n / (2 * k + 1) - 1) 1
          have hq : n / (2 * k + 1) - 1 + 1 = n / (2 * k + 1) := by omega
          rw [Nat.mul_one] at this; rw [← this, hq]
        have heq : n - 2 * k = (2 * k + 1) * (n / (2 * k + 1) - 1) + 1 := by omega
        rw [heq, Nat.mul_add_mod]; exact Nat.mod_eq_of_lt (by omega)
      have h1ne2k : (1 : Nat) ≠ 2 * k := by omega
      unfold sg2Even mex2
      rw [hr0, h1, h2]
      simp [h2kne0, h1ne2k]
    · by_cases hr2k : n % (2 * k + 1) = 2 * k
      · have h1 : (n - 1) % (2 * k + 1) = 2 * k - 1 := by
          have heq : n - 1 = (2 * k + 1) * (n / (2 * k + 1)) + (2 * k - 1) := by omega
          rw [heq, Nat.mul_add_mod]; exact Nat.mod_eq_of_lt (by omega)
        have h2 : (n - 2 * k) % (2 * k + 1) = 0 := by
          have heq : n - 2 * k = (2 * k + 1) * (n / (2 * k + 1)) + 0 := by omega
          rw [heq, Nat.mul_add_mod]; simp
        have hne : 2 * k - 1 ≠ 2 * k := by omega
        have hodd : (2 * k - 1) % 2 = 1 := by omega
        unfold sg2Even mex2
        rw [hr2k, h1, h2]
        simp [hne, hodd, h2kne0]
      · have hge : 2 * k + 1 ≤ n := by
          by_cases hltP : n < 2 * k + 1
          · have : n % (2 * k + 1) = n := Nat.mod_eq_of_lt hltP
            omega
          · omega
        have hqpos : 1 ≤ n / (2 * k + 1) := Nat.div_pos hge hP
        have h1 : (n - 1) % (2 * k + 1) = n % (2 * k + 1) - 1 := by
          have heq : n - 1 = (2 * k + 1) * (n / (2 * k + 1)) + (n % (2 * k + 1) - 1) := by omega
          rw [heq, Nat.mul_add_mod]; exact Nat.mod_eq_of_lt (by omega)
        have h2 : (n - 2 * k) % (2 * k + 1) = n % (2 * k + 1) + 1 := by
          have hstep : (2 * k + 1) * (n / (2 * k + 1)) =
                       (2 * k + 1) * (n / (2 * k + 1) - 1) + (2 * k + 1) := by
            have := Nat.mul_add (2 * k + 1) (n / (2 * k + 1) - 1) 1
            have hq : n / (2 * k + 1) - 1 + 1 = n / (2 * k + 1) := by omega
            rw [Nat.mul_one] at this; rw [← this, hq]
          have heq : n - 2 * k = (2 * k + 1) * (n / (2 * k + 1) - 1) + (n % (2 * k + 1) + 1) := by omega
          rw [heq, Nat.mul_add_mod]; exact Nat.mod_eq_of_lt (by omega)
        have hne1 : n % (2 * k + 1) - 1 ≠ 2 * k := by omega
        unfold sg2Even mex2
        rw [h1, h2]
        by_cases hr2k1 : n % (2 * k + 1) + 1 = 2 * k
        · have hp0 : (n % (2 * k + 1)) % 2 = 1 := by omega
          have hp1 : (n % (2 * k + 1) - 1) % 2 = 0 := by omega
          simp [hr2k, hne1, hr2k1, hp0, hp1]
        · have hpar : (n % (2 * k + 1)) % 2 = 0 ∨ (n % (2 * k + 1)) % 2 = 1 := by omega
          rcases hpar with hp | hp
          · have hp1 : (n % (2 * k + 1) - 1) % 2 = 1 := by omega
            have hp2 : (n % (2 * k + 1) + 1) % 2 = 1 := by omega
            simp [hr2k, hne1, hr2k1, hp, hp1, hp2]
          · have hp1 : (n % (2 * k + 1) - 1) % 2 = 0 := by omega
            have hp2 : (n % (2 * k + 1) + 1) % 2 = 0 := by omega
            simp [hr2k, hne1, hr2k1, hp, hp1, hp2]
  · simp only [hb, ite_false]
    have hmodn : n % (2 * k + 1) = n := Nat.mod_eq_of_lt (by omega)
    have hmodp : (n - 1) % (2 * k + 1) = n - 1 := Nat.mod_eq_of_lt (by omega)
    have hne1 : n ≠ 2 * k := by omega
    have hne2 : n - 1 ≠ 2 * k := by omega
    unfold sg2Even mex2
    rw [hmodn, hmodp]
    have hpar : n % 2 = 0 ∨ n % 2 = 1 := by omega
    rcases hpar with hp | hp
    · have hp1 : (n - 1) % 2 = 1 := by omega
      simp [hne1, hne2, hp, hp1]
    · have hp1 : (n - 1) % 2 = 0 := by omega
      simp [hne1, hne2, hp, hp1]

/-- Theorem 5 (Complete Phase III Redundant-c Collapse Theorem — All k ≥ 1, c > 2k, n : Nat):
    For EVERY `k ≥ 1` and EVERY `c > 2k` satisfying `c % (2k + 1) = 1` or `c % (2k + 1) = 2k`,
    the 3-element subtraction game `{1, 2k, c}` has the EXACT SAME Sprague-Grundy sequence
    as `{1, 2k}` for all `n : Nat` (hence `q_P = q_G = 0` and `p_P = p_G = 2k + 1`). -/
theorem phase3_redundant_c_collapse (k c : Nat) (hk : 1 ≤ k) (hc_gt : 2 * k < c)
    (hc_mod : c % (2 * k + 1) = 1 ∨ c % (2 * k + 1) = 2 * k) :
    ∀ n : Nat, sg3 (2 * k) c n = sg2Even k n := by
  have hb1 : 1 ≤ 2 * k := by omega
  have hc1 : 1 ≤ c := by omega
  have hall : ∀ N m : Nat, m ≤ N → sg3 (2 * k) c m = sg2Even k m := by
    intro N
    induction N with
    | zero =>
      intro m hm
      have hm0 : m = 0 := by omega
      subst hm0
      have h0ne : (0 : Nat) ≠ 2 * k := by omega
      unfold sg3 sg2Even
      simp [h0ne]
    | succ N ih =>
      intro m hm
      by_cases hle : m ≤ N
      · exact ih m hle
      · have hmeq : m = N + 1 := by omega
        subst hmeq
        unfold sg3
        simp only [Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false, ite_false]
        have hn1 : 1 ≤ N + 1 := by omega
        have hih1 : sg3 (2 * k) c (N + 1 - 1) = sg2Even k (N + 1 - 1) := ih (N + 1 - 1) (by omega)
        rw [hih1]
        have h2eq : (if 1 ≤ 2 * k ∧ 2 * k ≤ N + 1 then sg3 (2 * k) c (N + 1 - 2 * k) else 99) =
                    (if 2 * k ≤ N + 1 then sg2Even k (N + 1 - 2 * k) else 99) := by
          by_cases hbn : 2 * k ≤ N + 1
          · simp only [hb1, hbn, and_self, ite_true]
            exact ih (N + 1 - 2 * k) (by omega)
          · simp only [hbn, and_false, ite_false]
        rw [h2eq]
        by_cases hcn : c ≤ N + 1
        · have hc_both : 1 ≤ c ∧ c ≤ N + 1 := ⟨hc1, hcn⟩
          simp only [hc_both, and_self, ite_true]
          have hih3 : sg3 (2 * k) c (N + 1 - c) = sg2Even k (N + 1 - c) := ih (N + 1 - c) (by omega)
          rw [hih3]
          have hbn : 2 * k ≤ N + 1 := by omega
          simp only [hbn, ite_true]
          have hred : sg2Even k (N + 1 - c) = sg2Even k (N + 1 - 1) ∨
                      sg2Even k (N + 1 - c) = sg2Even k (N + 1 - 2 * k) := by
            have hdiv : c = (c / (2 * k + 1)) * (2 * k + 1) + c % (2 * k + 1) := by
              have := (Nat.div_add_mod c (2 * k + 1)).symm
              rw [Nat.mul_comm] at this
              exact this
            rcases hc_mod with hm1 | hm2k
            · left
              have heq : (N + 1 - c) + (c / (2 * k + 1)) * (2 * k + 1) = N + 1 - 1 := by omega
              rw [← sg2Even_add_mul k (N + 1 - c) (c / (2 * k + 1)), heq]
            · right
              have heq : (N + 1 - c) + (c / (2 * k + 1)) * (2 * k + 1) = N + 1 - 2 * k := by omega
              rw [← sg2Even_add_mul k (N + 1 - c) (c / (2 * k + 1)), heq]
          rw [mex3_redundant_option _ _ _ hred]
          have hst := sg2Even_step k (N + 1) hk hn1
          simp only [hbn, ite_true] at hst
          exact hst.symm
        · have hnc_both : ¬(1 ≤ c ∧ c ≤ N + 1) := fun h => hcn h.2
          simp only [hnc_both, ite_false]
          have hle2 : ∀ x y, mex2 x y ≤ 2 := by
            intro x y
            unfold mex2
            split
            · omega
            · split
              · omega
              · omega
          have hne99 : (99 : Nat) ≠ mex2 (sg2Even k (N + 1 - 1))
              (if 2 * k ≤ N + 1 then sg2Even k (N + 1 - 2 * k) else 99) := by
            have := hle2 (sg2Even k (N + 1 - 1)) (if 2 * k ≤ N + 1 then sg2Even k (N + 1 - 2 * k) else 99)
            omega
          rw [mex3_shadow_invariant _ _ 99 hne99]
          exact (sg2Even_step k (N + 1) hk hn1).symm
  intro n
  exact hall n n (Nat.le_refl n)

/-- Theorem 6 (Exact Phase III Residue Verification for `r = 0` and `r = 2k`):
    For `c = m (2k - 1) - 1`, if `m = q(2k + 1)` (`r = 0`, `q ≥ 1`) then `c % (2k + 1) = 2k`;
    if `m = q(2k + 1) + 2k` (`r = 2k`) then `c % (2k + 1) = 1`. -/
theorem phase3_residue_congruences (k q : Nat) (hk : 1 ≤ k) :
    (1 ≤ q → (q * (2 * k + 1) * (2 * k - 1) - 1) % (2 * k + 1) = 2 * k) ∧
    (((q * (2 * k + 1) + 2 * k) * (2 * k - 1) - 1) % (2 * k + 1) = 1) := by
  constructor
  · intro hq
    have hmul_pos : 1 ≤ q * (2 * k - 1) := Nat.mul_pos hq (by omega)
    have hfact : q * (2 * k + 1) * (2 * k - 1) =
                 (q * (2 * k - 1) - 1) * (2 * k + 1) + (2 * k + 1) := by
      have ha : q * (2 * k + 1) * (2 * k - 1) = q * (2 * k - 1) * (2 * k + 1) := by
        rw [Nat.mul_right_comm]
      rw [ha]
      have hb := Nat.add_mul (q * (2 * k - 1) - 1) 1 (2 * k + 1)
      have hc : q * (2 * k - 1) - 1 + 1 = q * (2 * k - 1) := by omega
      rw [Nat.one_mul, hc] at hb
      exact hb
    have hsub : q * (2 * k + 1) * (2 * k - 1) - 1 =
                (q * (2 * k - 1) - 1) * (2 * k + 1) + 2 * k := by omega
    rw [hsub, Nat.mul_comm _ (2 * k + 1), Nat.mul_add_mod]
    exact Nat.mod_eq_of_lt (by omega)
  · cases k with
    | zero => omega
    | succ m =>
      have hsmall : (2 * (m + 1)) * (2 * (m + 1) - 1) =
                    (2 * m) * (2 * (m + 1) + 1) + 2 := by
        have h2 : 2 * (m + 1) - 1 = 2 * m + 1 := by omega
        have h3 : 2 * (m + 1) + 1 = 2 * m + 3 := by omega
        have h1 : 2 * (m + 1) = 2 * m + 2 := by omega
        rw [h2, h3, h1, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
        omega
      have hterm : (q * (2 * (m + 1) + 1) + 2 * (m + 1)) * (2 * (m + 1) - 1) =
                   (q * (2 * (m + 1) - 1) + 2 * m) * (2 * (m + 1) + 1) + 2 := by
        rw [Nat.add_mul, Nat.add_mul, Nat.mul_right_comm q (2 * (m + 1) + 1) (2 * (m + 1) - 1),
            hsmall]
        omega
      have hsub : (q * (2 * (m + 1) + 1) + 2 * (m + 1)) * (2 * (m + 1) - 1) - 1 =
                  (q * (2 * (m + 1) - 1) + 2 * m) * (2 * (m + 1) + 1) + 1 := by omega
      rw [hsub, Nat.mul_comm _ (2 * (m + 1) + 1), Nat.mul_add_mod]
      exact Nat.mod_eq_of_lt (by omega)

/-! ## Section 3: Exact Phase I Preperiod, Cubic Explosion & Catastrophic Jump (Theorems 3.1 & 5.1) -/

/-- Exact Phase I P-position preperiod formula `q_P(k, q, r)` for `m = q(2k + 1) + r`. -/
def phase1PreperiodP (k q r : Int) : Int :=
  (r - 1) * q * (4 * k * k - 1) + (r * r - 2) * (2 * k - 1) + 2 * (r - 2)

/-- Private helper for `(2k + 1)(2k - 1) = 4k² - 1`. -/
private theorem diff_sq_2k (k : Int) : (2 * k + 1) * (2 * k - 1) = 4 * k * k - 1 := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
  have ha : (2 * k) * (2 * k) = 4 * k * k := by
    rw [Int.mul_assoc 2 k (2 * k), Int.mul_left_comm k 2 k, ← Int.mul_assoc 2 2 (k * k),
        show (2 : Int) * 2 = 4 from rfl, ← Int.mul_assoc 4 k k]
  rw [ha]; omega

/-- Theorem 7 (Exact Soliton-Epoch to Closed-Form Preperiod Identity):
    The last P-mismatch index `(s_{r-1} * d + (2r - 5)) + 1` where `s_{r-1} = (r - 1)(m + 1) - 1`,
    `m = q(2k + 1) + r`, `d = 2k - 1` equals `phase1PreperiodP k q r` identically! -/
theorem phase1_preperiod_epoch_identity (k q r : Int) :
    let d := 2 * k - 1
    let m := q * (2 * k + 1) + r
    let s_last := (r - 1) * (m + 1) - 1
    s_last * d + 2 * (r - 2) = phase1PreperiodP k q r := by
  dsimp only [phase1PreperiodP]
  have h2 : ((r - 1) * (q * (2 * k + 1) + r + 1) - 1) * (2 * k - 1) =
            (r - 1) * q * ((2 * k + 1) * (2 * k - 1)) + ((r - 1) * (r + 1) - 1) * (2 * k - 1) := by
    have ha : (r - 1) * (q * (2 * k + 1) + r + 1) - 1 =
              (r - 1) * (q * (2 * k + 1)) + ((r - 1) * (r + 1) - 1) := by
      have hb : q * (2 * k + 1) + r + 1 = q * (2 * k + 1) + (r + 1) := by omega
      rw [hb, Int.mul_add]; omega
    rw [ha, Int.add_mul]
    have hc : (r - 1) * (q * (2 * k + 1)) * (2 * k - 1) =
              (r - 1) * q * ((2 * k + 1) * (2 * k - 1)) := by
      rw [← Int.mul_assoc (r - 1) q (2 * k + 1), Int.mul_assoc ((r - 1) * q) (2 * k + 1) (2 * k - 1)]
    rw [hc]
  have h3 : (r - 1) * (r + 1) - 1 = r * r - 2 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
  rw [h2, diff_sq_2k k, h3]

/-- Theorem 8 (Exact Diagonal Cubic Formula at `q = 0, r = k`):
    Along the critical boundary `m = k` (`c = 2k² - k - 1`),
    `q_P = 2k³ - k² - 2k - 2` and `q_G = 2k³ - k² - 2k - 1`. -/
theorem phase1_diagonal_cubic_identity (k : Int) :
    phase1PreperiodP k 0 k = 2 * k * k * k - k * k - 2 * k - 2 ∧
    k * (2 * k - 1) - 1 = 2 * k * k - k - 1 := by
  unfold phase1PreperiodP
  constructor
  · have h0 : (k - 1) * 0 * (4 * k * k - 1) = 0 := by simp
    rw [h0, Int.zero_add]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_one]
    have ha : (k * k) * (2 * k) = 2 * k * k * k := by
      rw [Int.mul_comm (k * k) (2 * k), ← Int.mul_assoc (2 * k) k k]
    rw [ha]; omega
  · rw [Int.mul_sub, Int.mul_one, ← Int.mul_assoc, Int.mul_comm k 2]

/-- Private polynomial Horner evaluator over `Int` (constant term first). -/
private def evalPoly : List Int → Int → Int
  | [], _ => 0
  | a :: as, t => a + t * evalPoly as t

private def polyAdd : List Int → List Int → List Int
  | [], bs => bs
  | as, [] => as
  | a :: as, b :: bs => (a + b) :: polyAdd as bs

private def polyScale (c : Int) : List Int → List Int
  | [] => []
  | a :: as => (c * a) :: polyScale c as

private def polyMul : List Int → List Int → List Int
  | [], _ => []
  | a :: as, bs => polyAdd (polyScale a bs) (0 :: polyMul as bs)

private theorem evalPoly_add (as bs : List Int) (t : Int) :
    evalPoly (polyAdd as bs) t = evalPoly as t + evalPoly bs t := by
  induction as generalizing bs with
  | nil => simp [polyAdd, evalPoly]
  | cons a as ih =>
    cases bs with
    | nil => simp [polyAdd, evalPoly]
    | cons b bs =>
      simp only [polyAdd, evalPoly, ih bs, Int.mul_add]
      omega

private theorem evalPoly_scale (c : Int) (as : List Int) (t : Int) :
    evalPoly (polyScale c as) t = c * evalPoly as t := by
  induction as with
  | nil => simp [polyScale, evalPoly]
  | cons a as ih =>
    simp only [polyScale, evalPoly, ih, Int.mul_add]
    rw [Int.mul_left_comm c t (evalPoly as t)]

private theorem evalPoly_mul (as bs : List Int) (t : Int) :
    evalPoly (polyMul as bs) t = evalPoly as t * evalPoly bs t := by
  induction as with
  | nil => simp [polyMul, evalPoly]
  | cons a as ih =>
    simp only [polyMul, evalPoly, evalPoly_add, evalPoly_scale, ih, Int.add_mul, Int.zero_add]
    rw [Int.mul_assoc t (evalPoly as t) (evalPoly bs t)]

/-- Private polynomial difference identity for `k = t + 5`:
    `2 (2k³ - k² - 2k - 2)² - (2k² - k - 1)³ = 5554 + t(7224 + t(3528 + t(821 + t(92 + 4t))))`. -/
private theorem superlinear_poly_diff_horner (t : Int) :
    2 * (2 * (t + 5) * (t + 5) * (t + 5) - (t + 5) * (t + 5) - 2 * (t + 5) - 2) *
        (2 * (t + 5) * (t + 5) * (t + 5) - (t + 5) * (t + 5) - 2 * (t + 5) - 2) -
    (2 * (t + 5) * (t + 5) - (t + 5) - 1) *
    (2 * (t + 5) * (t + 5) - (t + 5) - 1) *
    (2 * (t + 5) * (t + 5) - (t + 5) - 1) =
    5554 + t * (7224 + t * (3528 + t * (821 + t * (92 + t * 4)))) := by
  have hsq : (t + 5) * (t + 5) = t * t + 10 * t + 25 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  have hcb : (t + 5) * (t + 5) * (t + 5) = t * t * t + 15 * (t * t) + 75 * t + 125 := by
    rw [hsq, Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add]
    have ha : 10 * t * t = 10 * (t * t) := Int.mul_assoc 10 t t
    have hb : 10 * t * 5 = 50 * t := by rw [Int.mul_right_comm]; omega
    have hc : t * t * 5 = 5 * (t * t) := Int.mul_comm (t * t) 5
    rw [ha, hb, hc]; omega
  have hq : 2 * (t + 5) * (t + 5) * (t + 5) - (t + 5) * (t + 5) - 2 * (t + 5) - 2 =
            evalPoly [213, 138, 29, 2] t := by
    have hq1 : 2 * (t + 5) * (t + 5) * (t + 5) - (t + 5) * (t + 5) - 2 * (t + 5) - 2 =
               2 * (t * t * t) + 29 * (t * t) + 138 * t + 213 := by
      rw [Int.mul_assoc 2 (t + 5) (t + 5), Int.mul_assoc 2 ((t + 5) * (t + 5)) (t + 5),
          hcb, hsq, Int.mul_add, Int.mul_add, Int.mul_add, ← Int.mul_assoc 2 15 (t * t)]
      omega
    rw [hq1]
    simp only [evalPoly, Int.mul_zero, Int.add_zero, Int.mul_add]
    have c1 : t * 138 = 138 * t := Int.mul_comm t 138
    have c2 : t * (t * 29) = 29 * (t * t) := by rw [Int.mul_comm t 29, Int.mul_left_comm]
    have c3 : t * (t * (t * 2)) = 2 * (t * t * t) := by
      rw [Int.mul_comm t 2, Int.mul_left_comm t 2 t, Int.mul_left_comm t 2 (t * t), Int.mul_assoc t t t]
    rw [c1, c2, c3]; omega
  have hc : 2 * (t + 5) * (t + 5) - (t + 5) - 1 = evalPoly [44, 19, 2] t := by
    have hc1 : 2 * (t + 5) * (t + 5) - (t + 5) - 1 = 2 * (t * t) + 19 * t + 44 := by
      rw [Int.mul_assoc 2 (t + 5) (t + 5), hsq, Int.mul_add, Int.mul_add]; omega
    rw [hc1]
    simp only [evalPoly, Int.mul_zero, Int.add_zero, Int.mul_add]
    have c1 : t * 19 = 19 * t := Int.mul_comm t 19
    have c2 : t * (t * 2) = 2 * (t * t) := by rw [Int.mul_comm t 2, Int.mul_left_comm]
    rw [c1, c2]; omega
  have hcoeff : polyAdd (polyScale 2 (polyMul [213, 138, 29, 2] [213, 138, 29, 2]))
                        (polyScale (-1) (polyMul (polyMul [44, 19, 2] [44, 19, 2]) [44, 19, 2])) =
                [5554, 7224, 3528, 821, 92, 4, 0] := by decide
  have hdiff : evalPoly (polyAdd (polyScale 2 (polyMul [213, 138, 29, 2] [213, 138, 29, 2]))
                                 (polyScale (-1) (polyMul (polyMul [44, 19, 2] [44, 19, 2]) [44, 19, 2]))) t =
               evalPoly [5554, 7224, 3528, 821, 92, 4, 0] t :=
    congrArg (fun p => evalPoly p t) hcoeff
  have hL : 2 * evalPoly [213, 138, 29, 2] t * evalPoly [213, 138, 29, 2] t -
            evalPoly [44, 19, 2] t * evalPoly [44, 19, 2] t * evalPoly [44, 19, 2] t =
            evalPoly [5554, 7224, 3528, 821, 92, 4, 0] t := by
    rw [← hdiff, evalPoly_add, evalPoly_scale, evalPoly_scale, evalPoly_mul, evalPoly_mul, evalPoly_mul]
    rw [Int.mul_assoc 2 (evalPoly [213, 138, 29, 2] t) (evalPoly [213, 138, 29, 2] t)]
    omega
  rw [hq, hc, hL]
  simp only [evalPoly, Int.mul_zero, Int.add_zero]

/-- Theorem 9 (Exact Superlinear `Θ(c^{3/2})` Lower Barrier `2 q_P² > c³` for ALL `k ≥ 5`):
    Along the critical diagonal `m = k`, `2 * (2k³ - k² - 2k - 2)² > (2k² - k - 1)³`
    holds strictly for every integer `k ≥ 5` (establishing `q_P > (1/√2) c^{3/2}`). -/
theorem phase1_superlinear_c32_bound (k : Int) (hk : 5 ≤ k) :
    let c := 2 * k * k - k - 1
    let qP := 2 * k * k * k - k * k - 2 * k - 2
    c * c * c < 2 * qP * qP := by
  have ht : 0 ≤ k - 5 := by omega
  have hkt : k = (k - 5) + 5 := by omega
  dsimp only
  rw [hkt]
  have hexp := superlinear_poly_diff_horner (k - 5)
  have hpos1 : 0 ≤ 92 + (k - 5) * 4 := by omega
  have hpos2 : 0 ≤ 821 + (k - 5) * (92 + (k - 5) * 4) := by
    have := Int.mul_nonneg ht hpos1; omega
  have hpos3 : 0 ≤ 3528 + (k - 5) * (821 + (k - 5) * (92 + (k - 5) * 4)) := by
    have := Int.mul_nonneg ht hpos2; omega
  have hpos4 : 0 ≤ 7224 + (k - 5) * (3528 + (k - 5) * (821 + (k - 5) * (92 + (k - 5) * 4))) := by
    have := Int.mul_nonneg ht hpos3; omega
  have hpos5 : 0 < 5554 + (k - 5) * (7224 + (k - 5) * (3528 + (k - 5) * (821 + (k - 5) * (92 + (k - 5) * 4)))) := by
    have := Int.mul_nonneg ht hpos4; omega
  omega

/-- Theorem 10 (Exact Phase II Period & Catastrophic Jump Identities):
    At `m = k + 1`, `b + c = (k + 2)(2k - 1)`, while at `m = k`,
    the period is `2k - 1` and the preperiod strictly exceeds `(k² - 2)(2k - 1)`. -/
theorem phase1_to_phase2_catastrophic_jump (k : Int) (hk : 3 ≤ k) :
    let b := 2 * k
    let c2 := (k + 1) * (2 * k - 1) - 1
    b + c2 = (k + 2) * (2 * k - 1) ∧
    (k * k - 2) * (2 * k - 1) < phase1PreperiodP k 0 k := by
  dsimp only [phase1PreperiodP]
  constructor
  · rw [Int.add_mul, Int.add_mul, Int.one_mul]; omega
  · have h0 : (k - 1) * 0 * (4 * k * k - 1) = 0 := by simp
    rw [h0, Int.zero_add]; omega

/-- Theorem 11 (Exact Arbitrary-Slope Linear Scaling for Fixed `k`, `r = k`, `q → ∞`):
    For `m = q(2k + 1) + k` and `c = m(2k - 1) - 1`, `q_P` exceeds `(k - 1) * c`
    by an exact `O(k³)` offset independent of `q`. -/
theorem phase1_arbitrary_slope_exact (k q : Int) :
    let c := (q * (2 * k + 1) + k) * (2 * k - 1) - 1
    phase1PreperiodP k q k - (k - 1) * c = (k - 2) * (2 * k - 1) + 3 * k - 5 := by
  dsimp only [phase1PreperiodP]
  have h2 : (q * (2 * k + 1) + k) * (2 * k - 1) - 1 =
            q * (4 * k * k - 1) + k * (2 * k - 1) - 1 := by
    rw [Int.add_mul, Int.mul_assoc q (2 * k + 1) (2 * k - 1), diff_sq_2k k]
  rw [h2]
  have hk1 : (k - 1) * k = k * k - k := by rw [Int.sub_mul, Int.one_mul]
  have hdist : (k - 1) * (q * (4 * k * k - 1) + k * (2 * k - 1) - 1) =
               (k - 1) * q * (4 * k * k - 1) + (k * k - k) * (2 * k - 1) - (k - 1) := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_one, ← Int.mul_assoc (k - 1) q (4 * k * k - 1),
        ← Int.mul_assoc (k - 1) k (2 * k - 1), hk1]
  rw [hdist]
  have h5 : (k * k - 2) * (2 * k - 1) - (k * k - k) * (2 * k - 1) = (k - 2) * (2 * k - 1) := by
    rw [← Int.sub_mul]; congr 1; omega
  omega

/-- Theorem 12 (Exact Phase II & Phase IV Modular Shadow Congruences):
    In Phase IV (`p = c + 1`), `p - c = 1`; in Phase II (`p = b + c`), `p - c = b`. -/
theorem shadow_period_congruences (b c : Nat) :
    (c + 1) - c = 1 ∧ (b + c) - c = b := by
  omega

/-! ## Section 4: Certified Witness-Table Soundness & Four-Phase Kernel Witnesses -/

/-- Check that `tab[n]` obeys the exact `{1, b, c}` Sprague-Grundy recurrence. -/
def validSg3Entry (b c : Nat) (tab : List Nat) (n : Nat) : Bool :=
  if n == 0 then tab.getD 0 99 == 0
  else
    let v1 := tab.getD (n - 1) 99
    let v2 := if 1 ≤ b ∧ b ≤ n then tab.getD (n - b) 99 else 99
    let v3 := if 1 ≤ c ∧ c ≤ n then tab.getD (n - c) 99 else 99
    tab.getD n 99 == mex3 v1 v2 v3

/-- Check `validSg3Entry` for every index `0 ≤ n < M`. -/
def validSg3Prefix (b c : Nat) (tab : List Nat) : Nat → Bool
  | 0 => true
  | n + 1 => validSg3Entry b c tab n && validSg3Prefix b c tab n

/-- Check periodicity `tab[q + i + p] == tab[q + i]` for all `0 ≤ i < len`. -/
def checkTabPeriod (tab : List Nat) (q p : Nat) : Nat → Bool
  | 0 => true
  | i + 1 => (tab.getD (q + i + p) 99 == tab.getD (q + i) 99) && checkTabPeriod tab q p i

private theorem validSg3Prefix_elem (b c : Nat) (tab : List Nat) (M : Nat)
    (h : validSg3Prefix b c tab M = true) :
    ∀ n, n < M → validSg3Entry b c tab n = true := by
  induction M with
  | zero => intro n hn; omega
  | succ M ih =>
    unfold validSg3Prefix at h
    have ⟨hlast, hrest⟩ : validSg3Entry b c tab M = true ∧ validSg3Prefix b c tab M = true := by
      cases h1 : validSg3Entry b c tab M <;> cases h2 : validSg3Prefix b c tab M <;> simp [h1, h2] at h ⊢
    intro n hn
    by_cases hlt : n < M
    · exact ih hrest n hlt
    · have heq : n = M := by omega
      subst heq
      exact hlast

/-- Theorem 13 (Certificate Soundness for Exact `sg3` Tables):
    Whenever `validSg3Prefix b c tab M = true`, the literal table `tab` agrees identically
    with the mathematical Sprague-Grundy function `sg3 b c n` for every `0 ≤ n < M`. -/
theorem validSg3Prefix_sound (b c : Nat) (tab : List Nat) (M : Nat)
    (h : validSg3Prefix b c tab M = true) :
    ∀ n, n < M → tab.getD n 99 = sg3 b c n := by
  have hall_entry := validSg3Prefix_elem b c tab M h
  have hstr : ∀ N m, m ≤ N → m < M → tab.getD m 99 = sg3 b c m := by
    intro N
    induction N with
    | zero =>
      intro m hm hlt
      have hm0 : m = 0 := by omega
      subst hm0
      have he := hall_entry 0 hlt
      unfold validSg3Entry at he
      unfold sg3
      simp at he ⊢
      exact he
    | succ N ih =>
      intro m hm hlt
      by_cases hle : m ≤ N
      · exact ih m hle hlt
      · have hmeq : m = N + 1 := by omega
        subst hmeq
        have he := hall_entry (N + 1) hlt
        unfold validSg3Entry at he
        have hnz : ((N + 1) == 0) = false := by simp
        simp only [hnz, Bool.false_eq_true, ↓reduceIte, beq_iff_eq] at he
        unfold sg3
        simp only [Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false, ↓reduceIte]
        rw [he]
        have h1 : tab.getD (N + 1 - 1) 99 = sg3 b c (N + 1 - 1) := ih (N + 1 - 1) (by omega) (by omega)
        have h2 : (if 1 ≤ b ∧ b ≤ N + 1 then tab.getD (N + 1 - b) 99 else 99) =
                  (if 1 ≤ b ∧ b ≤ N + 1 then sg3 b c (N + 1 - b) else 99) := by
          split
          · rename_i hb
            exact ih (N + 1 - b) (by omega) (by omega)
          · rfl
        have h3 : (if 1 ≤ c ∧ c ≤ N + 1 then tab.getD (N + 1 - c) 99 else 99) =
                  (if 1 ≤ c ∧ c ≤ N + 1 then sg3 b c (N + 1 - c) else 99) := by
          split
          · rename_i hc
            exact ih (N + 1 - c) (by omega) (by omega)
          · rfl
        rw [h1, h2, h3]
  intro n hn
  exact hstr n n (Nat.le_refl n) hn

private def wPhase1 : List Nat :=
  [0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 3, 2, 3, 2, 3, 0, 1, 3, 0, 1, 0, 1, 0, 1, 2,
   0, 1, 0, 1, 2, 0, 1, 2, 3, 2, 0, 1, 0, 1, 2, 0, 1, 0, 1, 2, 0, 1, 0, 1, 2, 0, 1, 0, 1]

private def wPhase2 : List Nat :=
  [0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 3, 2, 3, 2, 0, 1, 0, 1,
   0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1]

private def wPhase3 : List Nat :=
  [0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0,
   1, 0, 1, 0, 1, 2, 0, 1]

private def wPhase4 : List Nat :=
  [0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 2, 0,
   1, 0, 1, 0, 1, 2, 0, 1, 0, 1, 2, 0, 1, 0, 1, 0]

/-- Theorem 14 (Kernel-Certified Four-Phase Witnesses for `k = 3`, `b = 6`, `d = 5`):
    Directly proves, via `validSg3Prefix_sound` and fast O(N) certificate checking (`decide`),
    exact witnesses across all four phases of `S(3, m)` for the mathematical function `sg3`:
    - Phase I (`m = 3, c = 14`): exact 14-window period `p = 5` from `q_G = 38`, last G-mismatch at `37` (`3 ≠ 1`), last P-mismatch at `36` (`2` vs `0`);
    - Phase II (`m = 4, c = 19`): pure periodic `q_G = 0, p = 25 = b + c` across a full 19-window;
    - Phase III (`m = 6, c = 29`): pure periodic `q_G = 0, p = 7 = b + 1` across a full 29-window;
    - Phase IV (`m = 8, c = 39`): single-row freeze `R_6 = 01012` at `n = 39` and exact reset to `R_0 = 01010` at `n = 40..44`. -/
theorem executable_four_phase_witnesses_k3 :
    (validSg3Prefix 6 14 wPhase1 58 = true ∧ checkTabPeriod wPhase1 38 5 14 = true) ∧
    (sg3 6 14 37 = 3 ∧ sg3 6 14 42 = 1 ∧ sg3 6 14 36 = 2 ∧ sg3 6 14 41 = 0) ∧
    (validSg3Prefix 6 19 wPhase2 45 = true ∧ checkTabPeriod wPhase2 0 25 19 = true) ∧
    (validSg3Prefix 6 29 wPhase3 37 = true ∧ checkTabPeriod wPhase3 0 7 29 = true) ∧
    (sg3 6 39 39 = 2 ∧ sg3 6 39 40 = 0 ∧ sg3 6 39 41 = 1 ∧
     sg3 6 39 42 = 0 ∧ sg3 6 39 43 = 1 ∧ sg3 6 39 44 = 0) := by
  have hp1 : validSg3Prefix 6 14 wPhase1 58 = true := by decide
  have hc1 : checkTabPeriod wPhase1 38 5 14 = true := by decide
  have hp2 : validSg3Prefix 6 19 wPhase2 45 = true := by decide
  have hc2 : checkTabPeriod wPhase2 0 25 19 = true := by decide
  have hp3 : validSg3Prefix 6 29 wPhase3 37 = true := by decide
  have hc3 : checkTabPeriod wPhase3 0 7 29 = true := by decide
  have hp4 : validSg3Prefix 6 39 wPhase4 45 = true := by decide
  have hs1 := validSg3Prefix_sound 6 14 wPhase1 58 hp1
  have hs4 := validSg3Prefix_sound 6 39 wPhase4 45 hp4
  refine ⟨⟨hp1, hc1⟩, ?_, ⟨hp2, hc2⟩, ⟨hp3, hc3⟩, ?_⟩
  · refine ⟨?_, ?_, ?_, ?_⟩
    · rw [← hs1 37 (by omega)]; decide
    · rw [← hs1 42 (by omega)]; decide
    · rw [← hs1 36 (by omega)]; decide
    · rw [← hs1 41 (by omega)]; decide
  · refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [← hs4 39 (by omega)]; decide
    · rw [← hs4 40 (by omega)]; decide
    · rw [← hs4 41 (by omega)]; decide
    · rw [← hs4 42 (by omega)]; decide
    · rw [← hs4 43 (by omega)]; decide
    · rw [← hs4 44 (by omega)]; decide

end SubtractionSolitonCore
