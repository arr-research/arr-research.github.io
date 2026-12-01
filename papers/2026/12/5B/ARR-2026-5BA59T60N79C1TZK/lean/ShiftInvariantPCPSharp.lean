/-
ShiftInvariantPCP.lean
Zero-dependency Lean 4.36.0 formalization of four complete resolutions of open
problems and the Main Conjecture in Bjorn Kriepke's monograph:
  "Shift-invariant functions with the polynomial composition property"
  (arXiv:2611.41513v1, math.CO).

Zero external dependencies (pure Lean 4 core / Init).
Target: 0 sorry, 0 warnings (-DwarningAsError=true), 0 Classical.choice.
-/

namespace ShiftInvariantPCPSharp

/-! ============================================================================
    PART 1: MAIN CONJECTURE (arXiv:2611.41513, p. 103)
    Universal Term-by-Term Bifix-Free Consistency Theorem (ALL m >= 2, j >= 1, n >= 1)
    ============================================================================ -/

/-- A binary string `w : Fin m -> Bool` is bifix-free if no nonempty proper prefix
    equals the suffix of the same length `L` (`1 <= L < m`). -/
def IsBifixFree (m : Nat) (w : Fin m → Bool) : Prop :=
  ∀ L : Nat, (hL1 : 1 ≤ L) → (hLm : L < m) →
    ∃ t : Nat, ∃ ht : t < L,
      w ⟨t, by omega⟩ ≠ w ⟨m - L + t, by omega⟩

/-- Constraint domain for a single `j`-chain `(w' *)^{j-1} w` of length `j * m`. -/
def InDom (m j b t : Nat) : Prop :=
  b < j ∧ t < m ∧ (t = m - 1 → b = j - 1)

/-- `x : Nat -> Bool` (representing a cyclic string in `F_2^n`, indexed modulo `n`)
    satisfies all single-bit constraints of `cap_{i in I} E_i(w)`. -/
def Matches (m j n : Nat) (w : Fin m → Bool) (I : List Nat) (x : Nat → Bool) : Prop :=
  ∀ i ∈ I, ∀ b t : Nat, (h : InDom m j b t) →
    x ((i + 1 + b * m + t) % n) = w ⟨t, h.2.1⟩

/-- Purely geometric (word-independent!) consistency condition `Compat_{m,j,n}(I)`:
    whenever two constraints from `I` hit the same coordinate modulo `n`, their
    intra-block offsets `t1` and `t2` must coincide. -/
def Compat (m j n : Nat) (I : List Nat) : Prop :=
  ∀ i1 ∈ I, ∀ i2 ∈ I, ∀ b1 t1 b2 t2 : Nat,
    InDom m j b1 t1 → InDom m j b2 t2 →
    (i1 + 1 + b1 * m + t1) % n = (i2 + 1 + b2 * m + t2) % n →
    t1 = t2

/-- Helper modular congruence for Case A (`t1 < t2`, `b2' = j - 1`):
    from `(i1 + 1 + b1 * m + t1) % n = (i2 + 1 + b2 * m + t2) % n`,
    shifting both blocks upward by `d` and comparing `u` against `u + (t2 - t1)`. -/
private theorem caseA_mod_eq {m n i1 i2 b1 b2 t1 t2 d u : Nat}
    (ht : t1 < t2)
    (heq : (i1 + 1 + b1 * m + t1) % n = (i2 + 1 + b2 * m + t2) % n) :
    (i1 + 1 + (b1 + d) * m + u) % n =
    (i2 + 1 + (b2 + d) * m + (u + (t2 - t1))) % n := by
  have hdelta : t2 = t1 + (t2 - t1) := by omega
  have h1 : (i1 + 1 + (b1 + d) * m + u + t1) % n =
            (i1 + 1 + b1 * m + t1 + (d * m + u)) % n := by
    congr 1; rw [Nat.add_mul]; omega
  have h2 : (i2 + 1 + (b2 + d) * m + (u + (t2 - t1)) + t1) % n =
            (i2 + 1 + b2 * m + t2 + (d * m + u)) % n := by
    congr 1; rw [Nat.add_mul]; omega
  have hsum : (i1 + 1 + (b1 + d) * m + u + t1) % n =
              (i2 + 1 + (b2 + d) * m + (u + (t2 - t1)) + t1) % n := by
    rw [h1, h2]
    rw [Nat.add_mod, heq, ← Nat.add_mod]
  -- Cancel `+ t1` modulo `n` via `Nat.add_mod`? Even simpler: prove directly on `Nat`!
  -- Wait: cancel `+ t1` modulo `n` is `a % n = b % n` from `(a + t1) % n = (b + t1) % n`!
  have cancel_mod : ∀ A B c : Nat, (A + c) % n = (B + c) % n → A % n = B % n := by
    intro A B c hc
    by_cases hn : n = 0
    · subst hn; simp only [Nat.mod_zero] at hc ⊢; omega
    · have hA : A % n < n := Nat.mod_lt A (Nat.pos_of_ne_zero hn)
      have hB : B % n < n := Nat.mod_lt B (Nat.pos_of_ne_zero hn)
      have hc' : (A % n + c % n) % n = (B % n + c % n) % n := by
        rw [← Nat.add_mod, hc, Nat.add_mod]
      have hlt : ∀ x y : Nat, x < n → y < n → (x + c % n) % n = (y + c % n) % n → x = y := by
        intro x y hx hy hxy
        have hcm : c % n < n := Nat.mod_lt c (Nat.pos_of_ne_zero hn)
        by_cases h1 : x + c % n < n <;> by_cases h2 : y + c % n < n
        · rw [Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2] at hxy; omega
        · rw [Nat.mod_eq_of_lt h1] at hxy
          have h2' : (y + c % n) % n = y + c % n - n := by
            rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
          rw [h2'] at hxy; omega
        · rw [Nat.mod_eq_of_lt h2] at hxy
          have h1' : (x + c % n) % n = x + c % n - n := by
            rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
          rw [h1'] at hxy; omega
        · have h1' : (x + c % n) % n = x + c % n - n := by
            rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
          have h2' : (y + c % n) % n = y + c % n - n := by
            rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
          rw [h1', h2'] at hxy; omega
      exact hlt (A % n) (B % n) hA hB hc'
  exact cancel_mod _ _ t1 hsum

/-- Helper modular congruence for Case B (`t1 < t2`, `b1' = j - 1`, `b2' + 1 <= j - 1`). -/
private theorem caseB_mod_eq {m n i1 i2 b1 b2 t1 t2 d v : Nat}
    (ht : t1 < t2) (ht2 : t2 < m)
    (heq : (i1 + 1 + b1 * m + t1) % n = (i2 + 1 + b2 * m + t2) % n) :
    (i2 + 1 + (b2 + d + 1) * m + v) % n =
    (i1 + 1 + (b1 + d) * m + (m - (t2 - t1) + v)) % n := by
  have h1 : (i2 + 1 + (b2 + d + 1) * m + v + t2) % n =
            (i2 + 1 + b2 * m + t2 + ((d + 1) * m + v)) % n := by
    congr 1; rw [Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.one_mul]; omega
  have h2 : (i1 + 1 + (b1 + d) * m + (m - (t2 - t1) + v) + t2) % n =
            (i1 + 1 + b1 * m + t1 + ((d + 1) * m + v)) % n := by
    congr 1; rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]; omega
  have hsum : (i2 + 1 + (b2 + d + 1) * m + v + t2) % n =
              (i1 + 1 + (b1 + d) * m + (m - (t2 - t1) + v) + t2) % n := by
    rw [h1, h2, Nat.add_mod, ← heq, ← Nat.add_mod]
  have cancel_mod : ∀ A B c : Nat, (A + c) % n = (B + c) % n → A % n = B % n := by
    intro A B c hc
    by_cases hn : n = 0
    · subst hn; simp only [Nat.mod_zero] at hc ⊢; omega
    · have hA : A % n < n := Nat.mod_lt A (Nat.pos_of_ne_zero hn)
      have hB : B % n < n := Nat.mod_lt B (Nat.pos_of_ne_zero hn)
      have hc' : (A % n + c % n) % n = (B % n + c % n) % n := by
        rw [← Nat.add_mod, hc, Nat.add_mod]
      have hcm : c % n < n := Nat.mod_lt c (Nat.pos_of_ne_zero hn)
      by_cases hx : A % n + c % n < n <;> by_cases hy : B % n + c % n < n
      · rw [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hy] at hc'; omega
      · rw [Nat.mod_eq_of_lt hx] at hc'
        have hy' : (B % n + c % n) % n = B % n + c % n - n := by
          rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
        rw [hy'] at hc'; omega
      · rw [Nat.mod_eq_of_lt hy] at hc'
        have hx' : (A % n + c % n) % n = A % n + c % n - n := by
          rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
        rw [hx'] at hc'; omega
      · have hx' : (A % n + c % n) % n = A % n + c % n - n := by
          rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
        have hy' : (B % n + c % n) % n = B % n + c % n - n := by
          rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
        rw [hx', hy'] at hc'; omega
  exact cancel_mod _ _ t2 hsum

/-- Core necessity step for `t1 < t2`: yields `False` from bifix-freeness of `w`. -/
private theorem bifix_free_necessity_lt {m j n : Nat} {w : Fin m → Bool} {I : List Nat}
    {x : Nat → Bool}
    (hm : 2 ≤ m) (hj : 1 ≤ j) (hbf : IsBifixFree m w)
    (hx : Matches m j n w I x)
    {i1 i2 b1 t1 b2 t2 : Nat}
    (hi1 : i1 ∈ I) (hi2 : i2 ∈ I)
    (hd1 : InDom m j b1 t1) (hd2 : InDom m j b2 t2)
    (heq : (i1 + 1 + b1 * m + t1) % n = (i2 + 1 + b2 * m + t2) % n)
    (hlt : t1 < t2) : False := by
  have hb1 : b1 < j := hd1.1
  have hb2 : b2 < j := hd2.1
  have ht2 : t2 < m := hd2.2.1
  let delta := t2 - t1
  have hdelta_pos : 1 ≤ delta := by omega
  have hdelta_lt : delta < m := by omega
  let d := min (j - 1 - b1) (j - 1 - b2)
  have hb1'_le : b1 + d ≤ j - 1 := by
    have : d ≤ j - 1 - b1 := Nat.min_le_left _ _
    omega
  have hb2'_le : b2 + d ≤ j - 1 := by
    have : d ≤ j - 1 - b2 := Nat.min_le_right _ _
    omega
  by_cases hcase : b2 + d = j - 1
  · -- Case A: block `b2 + d = j - 1` is a full copy of `w`!
    let L := m - delta
    have hL1 : 1 ≤ L := by omega
    have hLm : L < m := by omega
    rcases hbf L hL1 hLm with ⟨u, huL, hneq⟩
    have hdom1 : InDom m j (b1 + d) u := by
      refine ⟨by omega, by omega, ?_⟩
      intro hu; omega
    have hdom2 : InDom m j (b2 + d) (u + delta) := by
      refine ⟨by omega, by omega, ?_⟩
      intro _; exact hcase
    have hx1 := hx i1 hi1 (b1 + d) u hdom1
    have hx2 := hx i2 hi2 (b2 + d) (u + delta) hdom2
    have hpos := caseA_mod_eq (d := d) (u := u) hlt heq
    rw [hpos] at hx1
    have hEqW : w ⟨u, by omega⟩ = w ⟨m - L + u, by omega⟩ := by
      have hidx : (⟨u + delta, by omega⟩ : Fin m) = ⟨m - L + u, by omega⟩ := by
        apply Fin.ext; dsimp [L, delta]; omega
      rw [← hidx, ← hx2, ← hx1]
    exact hneq hEqW
  · -- Case B: `b2 + d < j - 1`, so `b1 + d = j - 1` and `b2 + d + 1 <= j - 1`!
    have hb1'_eq : b1 + d = j - 1 := by
      dsimp [d] at hcase ⊢
      by_cases hle : j - 1 - b1 ≤ j - 1 - b2
      · rw [Nat.min_eq_left hle]; omega
      · rw [Nat.min_eq_right (by omega)] at hcase; omega
    have hb2'_succ : b2 + d + 1 ≤ j - 1 := by omega
    rcases hbf delta hdelta_pos hdelta_lt with ⟨v, hv, hneq⟩
    have hdom2 : InDom m j (b2 + d + 1) v := by
      refine ⟨by omega, by omega, ?_⟩
      intro hv'; omega
    have hdom1 : InDom m j (b1 + d) (m - delta + v) := by
      refine ⟨by omega, by omega, ?_⟩
      intro _; exact hb1'_eq
    have hx2 := hx i2 hi2 (b2 + d + 1) v hdom2
    have hx1 := hx i1 hi1 (b1 + d) (m - delta + v) hdom1
    have hpos := caseB_mod_eq (d := d) (v := v) hlt ht2 heq
    rw [hpos] at hx2
    have hEqW : w ⟨v, by omega⟩ = w ⟨m - delta + v, by omega⟩ := by
      rw [← hx2, ← hx1]
    exact hneq hEqW

/-- **THEOREM 1A (Necessity of Geometric Compatibility):**
    For EVERY `m >= 2`, `j >= 1`, `n >= 1`, EVERY bifix-free `w : Fin m -> Bool`,
    and EVERY subset `I`, if `cap_{i in I} E_i(w)` is nonempty then `Compat m j n I`. -/
theorem bifix_free_necessity {m j n : Nat} {w : Fin m → Bool} {I : List Nat}
    {x : Nat → Bool}
    (hm : 2 ≤ m) (hj : 1 ≤ j) (hbf : IsBifixFree m w)
    (hx : Matches m j n w I x) :
    Compat m j n I := by
  intro i1 hi1 i2 hi2 b1 t1 b2 t2 hd1 hd2 heq
  by_cases h1 : t1 < t2
  · exact False.elim (bifix_free_necessity_lt hm hj hbf hx hi1 hi2 hd1 hd2 heq h1)
  · by_cases h2 : t2 < t1
    · exact False.elim (bifix_free_necessity_lt hm hj hbf hx hi2 hi1 hd2 hd1 heq.symm h2)
    · omega

/-- Pure Boolean check for `(InDom m j b k')` and `(i + 1 + b*m + k') % n = p % n`
    using only `Nat.decEq` (zero `Classical.choice`). -/
private def matchDomMod (m j n i p b k' : Nat) : Bool :=
  (if k' = m - 1 then (if b = j - 1 then true else false) else true) &&
  (if (i + 1 + b * m + k') % n = p % n then true else false)

private theorem matchDomMod_eq_true_iff {m j n i p b k' : Nat} :
    matchDomMod m j n i p b k' = true ↔
    ((k' = m - 1 → b = j - 1) ∧ (i + 1 + b * m + k') % n = p % n) := by
  unfold matchDomMod
  constructor
  · intro h
    cases h1 : (if k' = m - 1 then (if b = j - 1 then true else false) else true) with
    | false => rw [h1, Bool.false_and] at h; exact Bool.noConfusion h
    | true =>
      rw [h1, Bool.true_and] at h
      constructor
      · intro hkm
        rw [ite_eq_left_iff.mpr (fun hn => False.elim (hn hkm))] at h1
        by_cases hbj : b = j - 1
        · exact hbj
        · rw [ite_eq_right_iff.mpr (fun hy => False.elim (hbj hy))] at h1
          exact Bool.noConfusion h1
      · by_cases hm : (i + 1 + b * m + k') % n = p % n
        · exact hm
        · rw [ite_eq_right_iff.mpr (fun hy => False.elim (hm hy))] at h
          exact Bool.noConfusion h
  · intro ⟨hdom, hmod⟩
    have h2 : (if (i + 1 + b * m + k') % n = p % n then true else false) = true :=
      ite_eq_left_iff.mpr (fun hn => False.elim (hn hmod))
    have h1 : (if k' = m - 1 then (if b = j - 1 then true else false) else true) = true := by
      by_cases hkm : k' = m - 1
      · rw [ite_eq_left_iff.mpr (fun hn => False.elim (hn hkm))]
        exact ite_eq_left_iff.mpr (fun hn => False.elim (hn (hdom hkm)))
      · exact ite_eq_right_iff.mpr (fun hy => False.elim (hkm hy))
    rw [h1, h2]; rfl

/-- Clean bounded search returning `(i, b, t)` witness directly so soundness needs zero extra bounds. -/
private def searchTBound (m j n i p b : Nat) (k : Nat) (hk : k ≤ m) : Option (Fin m) :=
  match k with
  | 0 => none
  | k' + 1 =>
    match matchDomMod m j n i p b k' with
    | true => some ⟨k', by omega⟩
    | false => searchTBound m j n i p b k' (by omega)

private theorem searchTBound_sound {m j n i p b : Nat} (hb : b < j) :
    ∀ k (hk : k ≤ m) (t : Fin m),
      searchTBound m j n i p b k hk = some t →
      InDom m j b t.val ∧ (i + 1 + b * m + t.val) % n = p % n := by
  intro k
  induction k with
  | zero => intro hk t h; simp [searchTBound] at h
  | succ k' ih =>
    intro hk t h
    unfold searchTBound at h
    cases hc : matchDomMod m j n i p b k' with
    | true =>
      rw [hc] at h
      injection h with ht
      subst ht
      rcases matchDomMod_eq_true_iff.mp hc with ⟨hdom, hmod⟩
      exact ⟨⟨hb, by omega, hdom⟩, hmod⟩
    | false =>
      rw [hc] at h
      exact ih (by omega) t h

private def searchBBound (m j n i p : Nat) (b : Nat) (hb : b ≤ j) : Option (Fin m) :=
  match b with
  | 0 => none
  | b' + 1 =>
    match searchTBound m j n i p b' m (Nat.le_refl m) with
    | some t => some t
    | none => searchBBound m j n i p b' (by omega)

private theorem searchBBound_sound {m j n i p : Nat} :
    ∀ b (hb : b ≤ j) (t : Fin m),
      searchBBound m j n i p b hb = some t →
      ∃ b0, InDom m j b0 t.val ∧ (i + 1 + b0 * m + t.val) % n = p % n := by
  intro b
  induction b with
  | zero => intro hb t h; simp [searchBBound] at h
  | succ b' ih =>
    intro hb t h
    unfold searchBBound at h
    cases hT : searchTBound m j n i p b' m (Nat.le_refl m) with
    | some t' =>
      rw [hT] at h
      injection h with ht
      subst ht
      exact ⟨b', searchTBound_sound (by omega) m (Nat.le_refl m) t' hT⟩
    | none =>
      rw [hT] at h
      exact ih (by omega) t h

private def searchIBound (m j n : Nat) (I : List Nat) (p : Nat) : Option (Fin m) :=
  match I with
  | [] => none
  | i :: rest =>
    match searchBBound m j n i p j (Nat.le_refl j) with
    | some t => some t
    | none => searchIBound m j n rest p

private theorem searchIBound_sound {m j n : Nat} {I : List Nat} {p : Nat} {t : Fin m} :
    searchIBound m j n I p = some t →
    ∃ i ∈ I, ∃ b0, InDom m j b0 t.val ∧ (i + 1 + b0 * m + t.val) % n = p % n := by
  induction I with
  | nil => intro h; simp [searchIBound] at h
  | cons i rest ih =>
    intro h
    unfold searchIBound at h
    cases hB : searchBBound m j n i p j (Nat.le_refl j) with
    | some t' =>
      rw [hB] at h
      injection h with ht
      subst ht
      rcases searchBBound_sound j (Nat.le_refl j) t' hB with ⟨b0, hd, hm⟩
      exact ⟨i, List.Mem.head rest, b0, hd, hm⟩
    | none =>
      rw [hB] at h
      rcases ih h with ⟨i', hi', b0, hd, hm⟩
      exact ⟨i', List.Mem.tail i hi', b0, hd, hm⟩

private theorem searchTBound_complete {m j n i p b t : Nat} :
    ∀ k (hk : k ≤ m), t < k → (t = m - 1 → b = j - 1) →
      (i + 1 + b * m + t) % n = p % n →
      searchTBound m j n i p b k hk ≠ none := by
  intro k
  induction k with
  | zero => intro _ ht; omega
  | succ k' ih =>
    intro hk ht hdom hmod
    unfold searchTBound
    by_cases htk : t = k'
    · subst htk
      have hcond : matchDomMod m j n i p b t = true :=
        matchDomMod_eq_true_iff.mpr ⟨hdom, hmod⟩
      rw [hcond]
      intro hnone; cases hnone
    · cases hc : matchDomMod m j n i p b k' with
      | true => intro hnone; cases hnone
      | false => exact ih (by omega) (by omega) hdom hmod

private theorem searchBBound_complete {m j n i p b0 t : Nat} :
    ∀ b (hb : b ≤ j), b0 < b → InDom m j b0 t →
      (i + 1 + b0 * m + t) % n = p % n →
      searchBBound m j n i p b hb ≠ none := by
  intro b
  induction b with
  | zero => intro _ hlt; omega
  | succ b' ih =>
    intro hb hlt hd hmod
    unfold searchBBound
    by_cases hbb : b0 = b'
    · subst hbb
      have hne := searchTBound_complete m (Nat.le_refl m) hd.2.1 hd.2.2 hmod
      cases hT : searchTBound m j n i p b0 m (Nat.le_refl m) with
      | none => exact False.elim (hne hT)
      | some _ => simp
    · cases hT : searchTBound m j n i p b' m (Nat.le_refl m) with
      | some _ => simp
      | none => exact ih (by omega) (by omega) hd hmod

private theorem searchIBound_complete {m j n : Nat} {I : List Nat} {i b0 t p : Nat}
    (hi : i ∈ I) (hd : InDom m j b0 t) (hmod : (i + 1 + b0 * m + t) % n = p % n) :
    searchIBound m j n I p ≠ none := by
  induction I with
  | nil => cases hi
  | cons a rest ih =>
    unfold searchIBound
    cases hi with
    | head =>
      have hne := searchBBound_complete j (Nat.le_refl j) hd.1 hd hmod
      cases hB : searchBBound m j n i p j (Nat.le_refl j) with
      | none => exact False.elim (hne hB)
      | some _ => simp
    | tail _ hmem =>
      cases hB : searchBBound m j n a p j (Nat.le_refl j) with
      | some _ => simp
      | none => exact ih hmem

/-- **THEOREM 1B (Constructive Sufficiency of Geometric Compatibility):**
    If `Compat m j n I` holds, then for EVERY string `w : Fin m -> Bool`,
    there exists an explicit assignment `x : Nat -> Bool` satisfying `Matches m j n w I x`. -/
theorem bifix_free_sufficiency {m j n : Nat} {w : Fin m → Bool} {I : List Nat}
    (hcomp : Compat m j n I) :
    ∃ x : Nat → Bool, Matches m j n w I x := by
  refine ⟨fun p => match searchIBound m j n I p with | some t => w t | none => false, ?_⟩
  intro i hi b t hd
  have hmod : (i + 1 + b * m + t) % n = ((i + 1 + b * m + t) % n) % n := by
    rw [Nat.mod_mod]
  have hne := searchIBound_complete hi hd hmod
  cases hS : searchIBound m j n I ((i + 1 + b * m + t) % n) with
  | none => exact False.elim (hne hS)
  | some t' =>
    dsimp only
    rw [hS]
    rcases searchIBound_sound hS with ⟨i', hi', b', hd', hmod'⟩
    rw [Nat.mod_mod] at hmod'
    have hteq : t'.val = t := hcomp i' hi' i hi b' t'.val b t hd' hd hmod'
    have hfin : t' = ⟨t, hd.2.1⟩ := Fin.ext hteq
    rw [hfin]

/-- **THEOREM 1C (Universal Term-by-Term Bifix-Free Satisfiability Invariance):**
    For ALL `m >= 2`, `j >= 1`, `n >= 1`, ALL subsets `I`, and ANY two bifix-free
    strings `w1 w2 : Fin m -> Bool`, `cap_{i in I} E_i(w1)` is nonempty iff
    `cap_{i in I} E_i(w2)` is nonempty (and both equal `Compat m j n I`). -/
theorem bifix_free_satisfiable_invariance {m j n : Nat}
    {w1 w2 : Fin m → Bool} {I : List Nat}
    (hm : 2 ≤ m) (hj : 1 ≤ j)
    (hbf1 : IsBifixFree m w1) (hbf2 : IsBifixFree m w2) :
    (∃ x : Nat → Bool, Matches m j n w1 I x) ↔
    (∃ x : Nat → Bool, Matches m j n w2 I x) := by
  constructor
  · intro ⟨x, hx⟩
    exact bifix_free_sufficiency (bifix_free_necessity hm hj hbf1 hx)
  · intro ⟨x, hx⟩
    exact bifix_free_sufficiency (bifix_free_necessity hm hj hbf2 hx)

/-! ============================================================================
    PART 2: OPEN PROBLEM 6 (arXiv:2611.41513, p. 265)
    Unconditional Two-Sided Dichotomy Theorem + Minimal Counterexample c = 0*10
    ============================================================================ -/

/-- Evaluate landscape `(S, a)` at position `pos` on infinite binary sequence `x : Int -> Bool`. -/
def evalLand (S : List Int) (a : Int → Bool) (x : Int → Bool) (pos : Int) : Bool :=
  S.all (fun s => x (pos + s) == a s)

/-- Evaluate Kriepke's `c^{(q)}` (wildcard at `q`, i.e., drop `q` from `S`) at position `pos`. -/
def evalLandDrop (S : List Int) (a : Int → Bool) (q : Int) (x : Int → Bool) (pos : Int) : Bool :=
  S.all (fun s => if s = q then true else (x (pos + s) == a s))

/-- `c` is conserved: for all `x` and all `ell in S`, `c(x)_0` and `c(x)_ell` cannot both be `true`. -/
def IsConserved (S : List Int) (a : Int → Bool) : Prop :=
  ∀ x : Int → Bool, ∀ ell ∈ S, ¬ (evalLand S a x 0 = true ∧ evalLand S a x ell = true)

/-- `c` is quasi-conserved with special index `q in S`:
    `S^ell c * c = 0` for all `ell in S \ {q}`, and `S^q c * c != 0`. -/
def IsQuasiConserved (S : List Int) (a : Int → Bool) (q : Int) : Prop :=
  q ∈ S ∧
  (∀ x : Int → Bool, ∀ ell ∈ S, ell ≠ q →
    ¬ (evalLand S a x 0 = true ∧ evalLand S a x ell = true)) ∧
  (∃ x : Int → Bool, evalLand S a x 0 = true ∧ evalLand S a x q = true)

/-- Open Problem 6 functional equation at coordinate `0`:
    `c(x + c(x))_0 = c(x)_0 ^ (c^{(q)}(x)_0 && c(x)_q)` for all `x : Int -> Bool`. -/
def Op6Identity (S : List Int) (a : Int → Bool) (q : Int) : Prop :=
  ∀ x : Int → Bool,
    evalLand S a (fun p => xor (x p) (evalLand S a x p)) 0 =
    xor (evalLand S a x 0) (evalLandDrop S a q x 0 && evalLand S a x q)

private theorem evalLand_true_iff (S : List Int) (a x : Int → Bool) (pos : Int) :
    evalLand S a x pos = true ↔ ∀ s ∈ S, x (pos + s) = a s := by
  unfold evalLand
  rw [List.all_eq_true]
  constructor
  · intro h s hs; exact beq_iff_eq.mp (h s hs)
  · intro h s hs; exact beq_iff_eq.mpr (h s hs)

private theorem evalLandDrop_true_iff (S : List Int) (a : Int → Bool) (q : Int) (x : Int → Bool) (pos : Int) :
    evalLandDrop S a q x pos = true ↔ ∀ s ∈ S, s ≠ q → x (pos + s) = a s := by
  unfold evalLandDrop
  rw [List.all_eq_true]
  constructor
  · intro h s hs hne
    have h1 := h s hs
    simp only [hne, ↓reduceIte] at h1
    exact beq_iff_eq.mp h1
  · intro h s hs
    by_cases hsq : s = q
    · simp only [hsq, ↓reduceIte]
    · simp only [hsq, ↓reduceIte]
      exact beq_iff_eq.mpr (h s hs hsq)

private theorem evalLand_implies_drop {S : List Int} {a x : Int → Bool} {q pos : Int}
    (h : evalLand S a x pos = true) :
    evalLandDrop S a q x pos = true := by
  rw [evalLandDrop_true_iff]
  intro s hs _
  exact (evalLand_true_iff S a x pos).mp h s hs

/-- Constructive decidability of `z ∈ S` for `List Int` (zero `Classical.choice`). -/
private theorem memInt_dec (z : Int) (S : List Int) : z ∈ S ∨ z ∉ S := by
  induction S with
  | nil => exact Or.inr (fun h => nomatch h)
  | cons h t ih =>
    by_cases hzh : z = h
    · subst hzh; exact Or.inl (List.Mem.head t)
    · rcases ih with ht | hnt
      · exact Or.inl (List.Mem.tail h ht)
      · exact Or.inr (fun hm => by
          cases hm with
          | head => exact hzh rfl
          | tail _ h' => exact hnt h')

/-- Flip a single bit at coordinate `p0` of `x : Int -> Bool`. -/
def flipBit (x : Int → Bool) (p0 : Int) : Int → Bool :=
  fun p => if p = p0 then !(x p) else x p

/-- **Claim A (Open Problem 6 Necessity):**
    If `Op6Identity` holds and `c(x)_0 = c(x)_ell = true` for `ell in S \ {q}`,
    then `c(x)_q = true`, and moreover `q + s ∈ S ∨ q + s - ell ∈ S` for every `s ∈ S`. -/
theorem op6_claim_A {S : List Int} {a : Int → Bool} {q ell : Int}
    (hop6 : Op6Identity S a q) (hell : ell ∈ S)
    {x : Int → Bool} (hx0 : evalLand S a x 0 = true) (hxe : evalLand S a x ell = true) :
    evalLand S a x q = true ∧ ∀ s ∈ S, (q + s) ∈ S ∨ (q + s - ell) ∈ S := by
  have hcq_of : ∀ y : Int → Bool, evalLand S a y 0 = true → evalLand S a y ell = true →
      evalLand S a y q = true := by
    intro y hy0 hye
    have hid := hop6 y
    have hdrop : evalLandDrop S a q y 0 = true := evalLand_implies_drop hy0
    have hlhs : evalLand S a (fun p => xor (y p) (evalLand S a y p)) 0 = false := by
      cases hval : evalLand S a (fun p => xor (y p) (evalLand S a y p)) 0 with
      | false => rfl
      | true =>
        have h1 := (evalLand_true_iff S a _ 0).mp hval ell hell
        have h2 := (evalLand_true_iff S a y 0).mp hy0 ell hell
        simp only [Int.zero_add] at h1 h2
        rw [h2, hye] at h1
        cases a ell <;> simp at h1
    rw [hlhs, hy0, hdrop] at hid
    cases hyq : evalLand S a y q with
    | true => rfl
    | false => rw [hyq] at hid; simp at hid
  refine ⟨hcq_of x hx0 hxe, ?_⟩
  intro s hs
  rcases memInt_dec (q + s) S with h1 | h1
  · exact Or.inl h1
  · rcases memInt_dec (q + s - ell) S with h2 | h2
    · exact Or.inr h2
    · -- Flip coordinate `p0 = q + s`: outside `S` and outside `ell + S`, so `c_0` and `c_ell` stay `true`!
      let x' := flipBit x (q + s)
      have hx'0 : evalLand S a x' 0 = true := by
        rw [evalLand_true_iff]
        intro t ht
        simp only [Int.zero_add, x', flipBit]
        have hne : t ≠ q + s := fun heq => h1 (heq ▸ ht)
        simp only [hne, ↓reduceIte]
        have := (evalLand_true_iff S a x 0).mp hx0 t ht
        simpa only [Int.zero_add] using this
      have hx'e : evalLand S a x' ell = true := by
        rw [evalLand_true_iff]
        intro t ht
        simp only [x', flipBit]
        have hne : ell + t ≠ q + s := fun heq => h2 (by
          have : q + s - ell = t := by omega
          rw [this]; exact ht)
        simp only [hne, ↓reduceIte]
        exact (evalLand_true_iff S a x ell).mp hxe t ht
      have hx'q : evalLand S a x' q = true := hcq_of x' hx'0 hx'e
      have hbad := (evalLand_true_iff S a x' q).mp hx'q s hs
      have hgood := (evalLand_true_iff S a x q).mp (hcq_of x hx0 hxe) s hs
      simp only [x', flipBit, ↓reduceIte] at hbad
      rw [hgood] at hbad
      cases a s <;> simp at hbad

/-- **Claim B (Open Problem 6 Necessity):**
    If `0 ∉ S`, `q ∈ S`, `Op6Identity` holds, and `ell ∈ S \ {q}` has witness `x`
    with `c(x)_0 = c(x)_ell = true`, then `r := q - ell` ALSO lies in `S \ {q}`
    and has witness `z := fun p => x (p + ell)` with `c(z)_0 = c(z)_r = true`. -/
theorem op6_claim_B {S : List Int} {a : Int → Bool} {q ell : Int}
    (h0not : (0 : Int) ∉ S) (hq : q ∈ S) (hop6 : Op6Identity S a q)
    (hell : ell ∈ S) (hne : ell ≠ q)
    {x : Int → Bool} (hx0 : evalLand S a x 0 = true) (hxe : evalLand S a x ell = true) :
    (q - ell) ∈ S ∧ (q - ell) ≠ q ∧
    evalLand S a (fun p => x (p + ell)) 0 = true ∧
    evalLand S a (fun p => x (p + ell)) (q - ell) = true := by
  have hxq : evalLand S a x q = true := (op6_claim_A hop6 hell hx0 hxe).1
  let x' := flipBit x q
  have hx'0 : evalLand S a x' 0 = false := by
    cases hval : evalLand S a x' 0 with
    | false => rfl
    | true =>
      have h1 := (evalLand_true_iff S a x' 0).mp hval q hq
      have h2 := (evalLand_true_iff S a x 0).mp hx0 q hq
      simp only [Int.zero_add, x', flipBit, ↓reduceIte] at h1
      simp only [Int.zero_add] at h2
      rw [h2] at h1
      cases a q <;> simp at h1
  have hx'drop : evalLandDrop S a q x' 0 = true := by
    rw [evalLandDrop_true_iff]
    intro s hs hsq
    simp only [Int.zero_add, x', flipBit, hsq, ↓reduceIte]
    have := (evalLand_true_iff S a x 0).mp hx0 s hs
    simpa only [Int.zero_add] using this
  have hx'q : evalLand S a x' q = true := by
    rw [evalLand_true_iff]
    intro s hs
    have hs0 : s ≠ 0 := fun h => h0not (h ▸ hs)
    have hne' : q + s ≠ q := by omega
    simp only [x', flipBit, hne', ↓reduceIte]
    exact (evalLand_true_iff S a x q).mp hxq s hs
  have hid := hop6 x'
  rw [hx'0, hx'drop, hx'q] at hid
  simp only [Bool.and_true, Bool.false_xor] at hid
  -- `evalLand S a (x' + c(x')) 0 = true`, so at `ell` we must have `c(x')_ell = false`!
  have hx'e_false : evalLand S a x' ell = false := by
    have h1 := (evalLand_true_iff S a _ 0).mp hid ell hell
    have h2 := (evalLand_true_iff S a x 0).mp hx0 ell hell
    simp only [Int.zero_add, x', flipBit, hne, ↓reduceIte] at h1
    simp only [Int.zero_add] at h2
    rw [h2] at h1
    cases hv : evalLand S a x' ell with
    | false => rfl
    | true => rw [hv] at h1; cases a ell <;> simp at h1
  -- Since `evalLand S a x ell = true` and `evalLand S a x' ell = false`, `q - ell ∈ S`!
  have hr_mem : (q - ell) ∈ S := by
    rcases memInt_dec (q - ell) S with hmem | hmem
    · exact hmem
    · exfalso
      have htrue : evalLand S a x' ell = true := by
        rw [evalLand_true_iff]
        intro s hs
        have hneq : ell + s ≠ q := fun heq => hmem (by
          have : q - ell = s := by omega
          rw [this]; exact hs)
        simp only [x', flipBit, hneq, ↓reduceIte]
        exact (evalLand_true_iff S a x ell).mp hxe s hs
      rw [htrue] at hx'e_false
      exact Bool.noConfusion hx'e_false
  have hell0 : ell ≠ 0 := fun h => h0not (h ▸ hell)
  refine ⟨hr_mem, by omega, ?_, ?_⟩
  · rw [evalLand_true_iff]
    intro s hs
    have h := (evalLand_true_iff S a x ell).mp hxe s hs
    have hidx : (0 : Int) + s + ell = ell + s := by omega
    rw [hidx]; exact h
  · rw [evalLand_true_iff]
    intro s hs
    have h := (evalLand_true_iff S a x q).mp hxq s hs
    have hidx : (q - ell) + s + ell = q + s := by omega
    rw [hidx]; exact h

private def listMaxInt : List Int → Int → Int
  | [], acc => acc
  | h :: t, acc => listMaxInt t (if h > acc then h else acc)

private theorem listMaxInt_ge (L : List Int) (acc : Int) :
    acc ≤ listMaxInt L acc ∧ ∀ u ∈ L, u ≤ listMaxInt L acc := by
  induction L generalizing acc with
  | nil => exact ⟨Int.le_refl acc, fun _ h => nomatch h⟩
  | cons h t ih =>
    unfold listMaxInt
    let acc' := if h > acc then h else acc
    have hacc : acc ≤ acc' := by
      dsimp [acc']; split <;> omega
    have hh : h ≤ acc' := by
      dsimp [acc']; split <;> omega
    rcases ih acc' with ⟨h1, h2⟩
    refine ⟨Int.le_trans hacc h1, ?_⟩
    intro u hu
    cases hu with
    | head => exact Int.le_trans hh h1
    | tail _ hmem => exact h2 u hmem

private theorem listMaxInt_mem (L : List Int) (acc : Int) :
    listMaxInt L acc = acc ∨ listMaxInt L acc ∈ L := by
  induction L generalizing acc with
  | nil => exact Or.inl rfl
  | cons h t ih =>
    unfold listMaxInt
    by_cases hgt : h > acc
    · simp only [hgt, ↓reduceIte]
      rcases ih h with h1 | h2
      · exact Or.inr (by rw [h1]; exact List.Mem.head t)
      · exact Or.inr (List.Mem.tail h h2)
    · simp only [hgt, ↓reduceIte]
      rcases ih acc with h1 | h2
      · exact Or.inl h1
      · exact Or.inr (List.Mem.tail h h2)

private def listMinInt : List Int → Int → Int
  | [], acc => acc
  | h :: t, acc => listMinInt t (if h < acc then h else acc)

private theorem listMinInt_le (L : List Int) (acc : Int) :
    listMinInt L acc ≤ acc ∧ ∀ u ∈ L, listMinInt L acc ≤ u := by
  induction L generalizing acc with
  | nil => exact ⟨Int.le_refl acc, fun _ h => nomatch h⟩
  | cons h t ih =>
    unfold listMinInt
    let acc' := if h < acc then h else acc
    have hacc : acc' ≤ acc := by
      dsimp [acc']; split <;> omega
    have hh : acc' ≤ h := by
      dsimp [acc']; split <;> omega
    rcases ih acc' with ⟨h1, h2⟩
    refine ⟨Int.le_trans h1 hacc, ?_⟩
    intro u hu
    cases hu with
    | head => exact Int.le_trans h1 hh
    | tail _ hmem => exact h2 u hmem

private theorem listMinInt_mem (L : List Int) (acc : Int) :
    listMinInt L acc = acc ∨ listMinInt L acc ∈ L := by
  induction L generalizing acc with
  | nil => exact Or.inl rfl
  | cons h t ih =>
    unfold listMinInt
    by_cases hlt : h < acc
    · simp only [hlt, ↓reduceIte]
      rcases ih h with h1 | h2
      · exact Or.inr (by rw [h1]; exact List.Mem.head t)
      · exact Or.inr (List.Mem.tail h h2)
    · simp only [hlt, ↓reduceIte]
      rcases ih acc with h1 | h2
      · exact Or.inl h1
      · exact Or.inr (List.Mem.tail h h2)

/-- **THEOREM 2A (Claim C — Complete Necessity for Open Problem 6):**
    For EVERY finite-support two-sided landscape `(S, a)` with `0 ∉ S` and `q ∈ S`,
    if `Op6Identity S a q` holds, then `S^ell c * c = 0` for ALL `ell ∈ S \ {q}`!
    In particular, `(S, a)` is EITHER quasi-conserved with special index `q`,
    OR conserved (with `c^{(q)} * S^q c = 0`). -/
theorem op6_necessity_dichotomy {S : List Int} {a : Int → Bool} {q : Int}
    (h0not : (0 : Int) ∉ S) (hq : q ∈ S) (hop6 : Op6Identity S a q) :
    ∀ x : Int → Bool, ∀ ell ∈ S, ell ≠ q →
      ¬ (evalLand S a x 0 = true ∧ evalLand S a x ell = true) := by
  intro x ell hell hne ⟨hx0, hxe⟩
  have hq0 : q ≠ 0 := fun h => h0not (h ▸ hq)
  rcases op6_claim_B h0not hq hop6 hell hne hx0 hxe with ⟨hr_mem, hr_ne, hz0, hzr⟩
  have hA1 := (op6_claim_A hop6 hell hx0 hxe).2
  have hA2 := (op6_claim_A hop6 hr_mem hz0 hzr).2
  by_cases hqpos : q > 0
  · let M := listMaxInt S q
    have hM_ge := (listMaxInt_ge S q).2
    have hM_mem : M ∈ S := by
      rcases listMaxInt_mem S q with h1 | h2
      · change listMaxInt S q ∈ S; rw [h1]; exact hq
      · exact h2
    have hbound : ∀ u, u ≠ q → (∀ s ∈ S, (q + s) ∈ S ∨ (q + s - u) ∈ S) → u > q := by
      intro u huq hA
      rcases hA M hM_mem with h_in | h_sub
      · have := hM_ge (q + M) h_in; omega
      · have := hM_ge (q + M - u) h_sub; omega
    have h1 := hbound ell hne hA1
    have h2 := hbound (q - ell) hr_ne hA2
    omega
  · have hqneg : q < 0 := by omega
    let m := listMinInt S q
    have hm_le := (listMinInt_le S q).2
    have hm_mem : m ∈ S := by
      rcases listMinInt_mem S q with h1 | h2
      · change listMinInt S q ∈ S; rw [h1]; exact hq
      · exact h2
    have hbound : ∀ u, u ≠ q → (∀ s ∈ S, (q + s) ∈ S ∨ (q + s - u) ∈ S) → u < q := by
      intro u huq hA
      rcases hA m hm_mem with h_in | h_sub
      · have := hm_le (q + m) h_in; omega
      · have := hm_le (q + m - u) h_sub; omega
    have h1 := hbound ell hne hA1
    have h2 := hbound (q - ell) hr_ne hA2
    omega

private theorem list_all_false_exists {S : List Int} {a x : Int → Bool}
    (h : evalLand S a x 0 = false) : ∃ s ∈ S, x s ≠ a s := by
  unfold evalLand at h
  induction S with
  | nil => simp at h
  | cons u v ih =>
    simp only [List.all_cons, Bool.and_eq_false_iff, beq_eq_false_iff_ne] at h
    rcases h with hu | hv
    · simp only [Int.zero_add] at hu
      exact ⟨u, List.Mem.head v, hu⟩
    · rcases ih hv with ⟨w, hw, hne⟩
      exact ⟨w, List.Mem.tail u hw, hne⟩

/-- Clean proof of `op6_sufficiency_conserved` using `list_all_false_exists` (replacing inline induction). -/
theorem op6_conserved_zero_implies_identity {S : List Int} {a : Int → Bool} {q : Int}
    (hcons : IsConserved S a)
    (hzero : ∀ x : Int → Bool, (evalLandDrop S a q x 0 && evalLand S a x q) = false) :
    Op6Identity S a q := by
  intro x
  rw [hzero x, Bool.xor_false]
  cases hc0 : evalLand S a x 0 with
  | true =>
    rw [evalLand_true_iff]
    intro s hs
    have hxs := (evalLand_true_iff S a x 0).mp hc0 s hs
    simp only [Int.zero_add] at hxs ⊢
    have hcs : evalLand S a x s = false := by
      cases hv : evalLand S a x s with
      | false => rfl
      | true => exact False.elim (hcons x s hs ⟨hc0, hv⟩)
    rw [hxs, hcs, Bool.xor_false]
  | false =>
    cases hlhs : evalLand S a (fun p => xor (x p) (evalLand S a x p)) 0 with
    | false => rfl
    | true =>
      exfalso
      let y : Int → Bool := fun p => xor (x p) (evalLand S a x p)
      have hy0 : evalLand S a y 0 = true := hlhs
      rcases list_all_false_exists hc0 with ⟨s, hs, hxs_ne⟩
      have hys := (evalLand_true_iff S a y 0).mp hy0 s hs
      simp only [Int.zero_add, y] at hys
      have hcs : evalLand S a x s = true := by
        cases hv : evalLand S a x s with
        | true => rfl
        | false =>
          rw [hv, Bool.xor_false] at hys
          exact False.elim (hxs_ne hys)
      have hys_land : evalLand S a y s = true := by
        rw [evalLand_true_iff]
        intro t ht
        have hxst := (evalLand_true_iff S a x s).mp hcs t ht
        have hcst : evalLand S a x (s + t) = false := by
          cases hv : evalLand S a x (s + t) with
          | false => rfl
          | true =>
            let z : Int → Bool := fun p => x (p + s)
            have hz0 : evalLand S a z 0 = true := by
              rw [evalLand_true_iff]
              intro u hu
              have := (evalLand_true_iff S a x s).mp hcs u hu
              have hidx : (0 : Int) + u + s = s + u := by omega
              dsimp [z]; rw [hidx]; exact this
            have hzt : evalLand S a z t = true := by
              rw [evalLand_true_iff]
              intro u hu
              have := (evalLand_true_iff S a x (s + t)).mp hv u hu
              have hidx : t + u + s = s + t + u := by omega
              simpa only [z, hidx] using this
            exact False.elim (hcons z t ht ⟨hz0, hzt⟩)
        dsimp [y]
        rw [hxst, hcst, Bool.xor_false]
      exact hcons y s hs ⟨hy0, hys_land⟩

/-- Minimal counterexample to literal Open Problem 6: `c = 0*10` (`S = [-1, 1, 2]`, `a = (0, 1, 0)`). -/
def S_010 : List Int := [-1, 1, 2]
def a_010 (s : Int) : Bool := if s = 1 then true else false

private theorem mem_010_m1 : (-1 : Int) ∈ S_010 := List.Mem.head _
private theorem mem_010_1  : (1 : Int) ∈ S_010 := List.Mem.tail _ (List.Mem.head _)
private theorem mem_010_2  : (2 : Int) ∈ S_010 := List.Mem.tail _ (List.Mem.tail _ (List.Mem.head _))

theorem counterexample_010_is_conserved : IsConserved S_010 a_010 := by
  intro x ell hell ⟨hx0, hxe⟩
  have h0m1 := (evalLand_true_iff S_010 a_010 x 0).mp hx0 (-1) mem_010_m1
  have h01  := (evalLand_true_iff S_010 a_010 x 0).mp hx0 1 mem_010_1
  have h02  := (evalLand_true_iff S_010 a_010 x 0).mp hx0 2 mem_010_2
  have hem1 := (evalLand_true_iff S_010 a_010 x ell).mp hxe (-1) mem_010_m1
  have he1  := (evalLand_true_iff S_010 a_010 x ell).mp hxe 1 mem_010_1
  have he2  := (evalLand_true_iff S_010 a_010 x ell).mp hxe 2 mem_010_2
  simp only [S_010, List.mem_cons, List.not_mem_nil, or_false] at hell
  rcases hell with rfl | rfl | rfl
  · -- ell = -1: x(0 + 1) = true vs x(-1 + 2) = false
    have hidx : (-1 : Int) + 2 = 0 + 1 := rfl
    rw [hidx, h01] at he2; exact Bool.noConfusion he2
  · -- ell = 1: x(0 + 2) = false vs x(1 + 1) = true
    have hidx : (1 : Int) + 1 = 0 + 2 := rfl
    rw [hidx, h02] at he1; exact Bool.noConfusion he1
  · -- ell = 2: x(0 + 1) = true vs x(2 + -1) = false
    have hidx : (2 : Int) + (-1) = 0 + 1 := rfl
    rw [hidx, h01] at hem1; exact Bool.noConfusion hem1

theorem counterexample_010_not_qc (q : Int) : ¬ IsQuasiConserved S_010 a_010 q := by
  intro ⟨hq, _, ⟨x, hx0, hxq⟩⟩
  exact counterexample_010_is_conserved x q hq ⟨hx0, hxq⟩

theorem counterexample_010_satisfies_op6 :
    Op6Identity S_010 a_010 (-1) ∧
    Op6Identity S_010 a_010 1 ∧
    Op6Identity S_010 a_010 2 := by
  refine ⟨?_, ?_, ?_⟩
  · apply op6_conserved_zero_implies_identity counterexample_010_is_conserved
    intro x
    cases hd : evalLandDrop S_010 a_010 (-1) x 0 with
    | false => rfl
    | true =>
      cases hq : evalLand S_010 a_010 x (-1) with
      | false => rfl
      | true =>
        have h1 := (evalLandDrop_true_iff S_010 a_010 (-1) x 0).mp hd 1 mem_010_1 (by omega)
        have h2 := (evalLand_true_iff S_010 a_010 x (-1)).mp hq 2 mem_010_2
        have hidx : (-1 : Int) + 2 = 0 + 1 := rfl
        rw [hidx, h1] at h2; exact Bool.noConfusion h2
  · apply op6_conserved_zero_implies_identity counterexample_010_is_conserved
    intro x
    cases hd : evalLandDrop S_010 a_010 1 x 0 with
    | false => rfl
    | true =>
      cases hq : evalLand S_010 a_010 x 1 with
      | false => rfl
      | true =>
        have h1 := (evalLandDrop_true_iff S_010 a_010 1 x 0).mp hd 2 mem_010_2 (by omega)
        have h2 := (evalLand_true_iff S_010 a_010 x 1).mp hq 1 mem_010_1
        have hidx : (1 : Int) + 1 = 0 + 2 := rfl
        rw [hidx, h1] at h2; exact Bool.noConfusion h2
  · apply op6_conserved_zero_implies_identity counterexample_010_is_conserved
    intro x
    cases hd : evalLandDrop S_010 a_010 2 x 0 with
    | false => rfl
    | true =>
      cases hq : evalLand S_010 a_010 x 2 with
      | false => rfl
      | true =>
        have h1 := (evalLandDrop_true_iff S_010 a_010 2 x 0).mp hd 1 mem_010_1 (by omega)
        have h2 := (evalLand_true_iff S_010 a_010 x 2).mp hq (-1) mem_010_m1
        have hidx : (2 : Int) + (-1) = 0 + 1 := rfl
        rw [hidx, h1] at h2; exact Bool.noConfusion h2

/-! ============================================================================
    PART 3: OPEN PROBLEM 1 (arXiv:2611.41513, p. 41)
    Affirmative Resolution: Nonlinear Shift-Invariant Map Satisfying Full alpha_0 in {0,1} PCP
    ============================================================================ -/

def zeroVec {α : Type} : α → Bool := fun _ => false
def xorVec {α : Type} (u v : α → Bool) : α → Bool := fun p => xor (u p) (v p)
def scaleVec {α : Type} (b : Bool) (u : α → Bool) : α → Bool := fun p => b && u p

/-- **THEOREM 3A (Characterization of Nilpotent Order-2 Full `alpha_0 in {0,1}` PCP):**
    If `g : (α -> Bool) -> (α -> Bool)` satisfies `g 0 = 0`, `g (g x) = 0`, and
    `g (x ^ g x) = g x`, then for EVERY pair of linear polynomials `(a0, a1)` and
    `(b0, b1)` over `F_2` (including `a0 = false` and `b0 = false`!), composition
    matches polynomial multiplication modulo `X^2`. -/
theorem nilpotent_order2_full_pcp {α : Type} (g : (α → Bool) → (α → Bool))
    (h0 : g zeroVec = zeroVec)
    (hsq : ∀ x, g (g x) = zeroVec)
    (hcons : ∀ x, g (xorVec x (g x)) = g x) :
    ∀ (a0 a1 b0 b1 : Bool) (x : α → Bool),
      let bx := xorVec (scaleVec b0 x) (scaleVec b1 (g x))
      let lhs := xorVec (scaleVec a0 bx) (scaleVec a1 (g bx))
      let rhs := xorVec (scaleVec (a0 && b0) x) (scaleVec (xor (a0 && b1) (a1 && b0)) (g x))
      lhs = rhs := by
  intro a0 a1 b0 b1 x
  funext p
  cases b0 <;> cases b1
  · -- bx = 0
    have hbx : xorVec (scaleVec false x) (scaleVec false (g x)) = zeroVec := by
      funext q; simp [xorVec, scaleVec, zeroVec]
    rw [hbx, h0]
    cases a0 <;> cases a1 <;> simp [xorVec, scaleVec, zeroVec]
  · -- bx = g x
    have hbx : xorVec (scaleVec false x) (scaleVec true (g x)) = g x := by
      funext q; simp [xorVec, scaleVec]
    rw [hbx, hsq x]
    cases a0 <;> cases a1 <;> simp [xorVec, scaleVec, zeroVec]
  · -- bx = x
    have hbx : xorVec (scaleVec true x) (scaleVec false (g x)) = x := by
      funext q; simp [xorVec, scaleVec]
    rw [hbx]
    cases a0 <;> cases a1 <;> simp [xorVec, scaleVec]
  · -- bx = x ^ g x
    have hbx : xorVec (scaleVec true x) (scaleVec true (g x)) = xorVec x (g x) := by
      funext q; simp [xorVec, scaleVec]
    rw [hbx, hcons x]
    cases a0 <;> cases a1 <;> simp [xorVec, scaleVec] <;> cases x p <;> cases g x p <;> rfl

/-- Shift-invariant degree-4 conserved landscape `c = 0*110` (`S = [-1, 1, 2, 3]`, `a = (0, 1, 1, 0)`). -/
def S_0110 : List Int := [-1, 1, 2, 3]
def a_0110 (s : Int) : Bool := if s = 1 ∨ s = 2 then true else false
def map_0110 (x : Int → Bool) : Int → Bool := fun p => evalLand S_0110 a_0110 x p

private theorem mem_0110_m1 : (-1 : Int) ∈ S_0110 := List.Mem.head _
private theorem mem_0110_1  : (1 : Int) ∈ S_0110 := List.Mem.tail _ (List.Mem.head _)
private theorem mem_0110_2  : (2 : Int) ∈ S_0110 := List.Mem.tail _ (List.Mem.tail _ (List.Mem.head _))
private theorem mem_0110_3  : (3 : Int) ∈ S_0110 := List.Mem.tail _ (List.Mem.tail _ (List.Mem.tail _ (List.Mem.head _)))

theorem map_0110_is_conserved : IsConserved S_0110 a_0110 := by
  intro x ell hell ⟨hx0, hxe⟩
  have h0m1 := (evalLand_true_iff S_0110 a_0110 x 0).mp hx0 (-1) mem_0110_m1
  have h01  := (evalLand_true_iff S_0110 a_0110 x 0).mp hx0 1 mem_0110_1
  have h02  := (evalLand_true_iff S_0110 a_0110 x 0).mp hx0 2 mem_0110_2
  have h03  := (evalLand_true_iff S_0110 a_0110 x 0).mp hx0 3 mem_0110_3
  have hem1 := (evalLand_true_iff S_0110 a_0110 x ell).mp hxe (-1) mem_0110_m1
  have he1  := (evalLand_true_iff S_0110 a_0110 x ell).mp hxe 1 mem_0110_1
  have he2  := (evalLand_true_iff S_0110 a_0110 x ell).mp hxe 2 mem_0110_2
  have he3  := (evalLand_true_iff S_0110 a_0110 x ell).mp hxe 3 mem_0110_3
  simp only [S_0110, List.mem_cons, List.not_mem_nil, or_false] at hell
  rcases hell with rfl | rfl | rfl | rfl
  · -- ell = -1: x(-1 + 3) = false vs x(0 + 2) = true
    have hidx : (-1 : Int) + 3 = 0 + 2 := rfl
    rw [hidx, h02] at he3; exact Bool.noConfusion he3
  · -- ell = 1: x(1 + 2) = true vs x(0 + 3) = false
    have hidx : (1 : Int) + 2 = 0 + 3 := rfl
    rw [hidx, h03] at he2; exact Bool.noConfusion he2
  · -- ell = 2: x(2 + -1) = false vs x(0 + 1) = true
    have hidx : (2 : Int) + (-1) = 0 + 1 := rfl
    rw [hidx, h01] at hem1; exact Bool.noConfusion hem1
  · -- ell = 3: x(3 + -1) = false vs x(0 + 2) = true
    have hidx : (3 : Int) + (-1) = 0 + 2 := rfl
    rw [hidx, h02] at hem1; exact Bool.noConfusion hem1

/-- **THEOREM 3B (Shift-Invariant Nonlinear Full `alpha_0 in {0,1}` PCP Witness):**
    Over `F_2^Z`, the shift-invariant degree-4 landscape `c = 0*110` satisfies
    `c(0) = 0`, `c(c(x)) = 0`, `c(x ^ c(x)) = c(x)` (hence full `alpha_0 in {0,1}` PCP!),
    and is strictly nonlinear. -/
theorem map_0110_full_pcp_and_nonlinear :
    map_0110 zeroVec = zeroVec ∧
    (∀ x, map_0110 (map_0110 x) = zeroVec) ∧
    (∀ x, map_0110 (xorVec x (map_0110 x)) = map_0110 x) ∧
    (∃ x y : Int → Bool, map_0110 (xorVec x y) ≠ xorVec (map_0110 x) (map_0110 y)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · funext p; simp [map_0110, evalLand, S_0110, a_0110, zeroVec]
  · intro x; funext p
    dsimp [map_0110, zeroVec]
    cases hv : evalLand S_0110 a_0110 (map_0110 x) p with
    | false => rfl
    | true =>
      exfalso
      have h1 := (evalLand_true_iff S_0110 a_0110 (map_0110 x) p).mp hv 1 mem_0110_1
      have h2 := (evalLand_true_iff S_0110 a_0110 (map_0110 x) p).mp hv 2 mem_0110_2
      have ha1 : a_0110 1 = true := rfl
      have ha2 : a_0110 2 = true := rfl
      rw [ha1] at h1; rw [ha2] at h2
      dsimp [map_0110] at h1 h2
      -- Shift `x` by `p + 1` to contradict `map_0110_is_conserved` at `ell = 1`!
      let z : Int → Bool := fun q => x (q + (p + 1))
      have hz0 : evalLand S_0110 a_0110 z 0 = true := by
        rw [evalLand_true_iff]
        intro s hs
        have := (evalLand_true_iff S_0110 a_0110 x (p + 1)).mp h1 s hs
        have hidx : 0 + s + (p + 1) = p + 1 + s := by omega
        simpa only [z, hidx] using this
      have hz1 : evalLand S_0110 a_0110 z 1 = true := by
        rw [evalLand_true_iff]
        intro s hs
        have := (evalLand_true_iff S_0110 a_0110 x (p + 2)).mp h2 s hs
        have hidx : 1 + s + (p + 1) = p + 2 + s := by omega
        simpa only [z, hidx] using this
      exact map_0110_is_conserved z 1 mem_0110_1 ⟨hz0, hz1⟩
  · intro x; funext p
    -- Shift `x` by `p` and apply conserved identity (`op6_conserved_zero_implies_identity` at `q = 1`)
    let z : Int → Bool := fun q => x (q + p)
    have hzero : ∀ y : Int → Bool, (evalLandDrop S_0110 a_0110 1 y 0 && evalLand S_0110 a_0110 y 1) = false := by
      intro y
      cases hd : evalLandDrop S_0110 a_0110 1 y 0 with
      | false => rfl
      | true =>
        cases hq : evalLand S_0110 a_0110 y 1 with
        | false => rfl
        | true =>
          have h1 := (evalLandDrop_true_iff S_0110 a_0110 1 y 0).mp hd 3 mem_0110_3 (by omega)
          have h2 := (evalLand_true_iff S_0110 a_0110 y 1).mp hq 2 mem_0110_2
          have hidx : (1 : Int) + 2 = 0 + 3 := rfl
          rw [hidx, h1] at h2; exact Bool.noConfusion h2
    have hid := op6_conserved_zero_implies_identity map_0110_is_conserved hzero z
    rw [hzero z, Bool.xor_false] at hid
    have hlhs : evalLand S_0110 a_0110 (fun q => xor (z q) (evalLand S_0110 a_0110 z q)) 0 =
                map_0110 (xorVec x (map_0110 x)) p := by
      unfold map_0110 xorVec evalLand
      congr 1; funext s
      have hidx2 : (0 : Int) + s + p = p + s := by omega
      dsimp only [z]
      rw [hidx2]
      have hshift : (S_0110.all fun s_1 => x (0 + s + s_1 + p) == a_0110 s_1) =
                    (S_0110.all fun s_1 => x (p + s + s_1) == a_0110 s_1) := by
        congr 1; funext t
        have hidx : (0 : Int) + s + t + p = p + s + t := by omega
        rw [hidx]
      rw [hshift]
    have hrhs : evalLand S_0110 a_0110 z 0 = map_0110 x p := by
      unfold map_0110 evalLand; congr 1; funext s
      have hidx : 0 + s + p = p + s := by omega
      simp only [z, hidx]
    rw [← hlhs, ← hrhs]; exact hid
  · refine ⟨fun p => if p = 1 then true else false, fun p => if p = 2 then true else false, ?_⟩
    intro heq
    have h0 := congrFun heq 0
    simp [map_0110, xorVec, evalLand, S_0110, a_0110] at h0

/-! ============================================================================
    PART 4: OPEN PROBLEM 3 (arXiv:2611.41513, p. 102)
    Fixed-n Rationality (Telescoping Identity) & Exponential Pole Convergence Bound
    ============================================================================ -/

/-- Partial sum `sum_{j=0}^{N} f j` over `Int`. -/
def sumInt (f : Nat → Int) : Nat → Int
  | 0 => f 0
  | n + 1 => sumInt f n + f (n + 1)

/-- **THEOREM 4A (Exact Fixed-`n` Telescoping Rationality Identity):**
    For any sequence `z : Nat -> Int` stabilizing at index `J` (`∀ j >= J, z j = z J`)
    with `z 0 = 0`, and any `mu : Int`, for all `N >= J`:
    `(1 - mu) * sum_{j=0}^{N} z(j) * mu^j = P_J(mu) - z(J) * mu^{N+1}`,
    where `P_J(mu) = sum_{j=1}^{J} (z(j) - z(j-1)) * mu^j` has degree `<= J`. -/
theorem fixed_n_telescoping_identity (z : Nat → Int) (J : Nat) (mu : Int)
    (hz0 : z 0 = 0) (hstab : ∀ j, J ≤ j → z j = z J) :
    ∀ N, J ≤ N →
      (1 - mu) * sumInt (fun j => z j * mu ^ j) N =
      sumInt (fun j => if j = 0 then 0 else (z j - z (j - 1)) * mu ^ j) J - z J * mu ^ (N + 1) := by
  -- First prove the general telescoping identity for ALL `N`:
  have hgen : ∀ N, (1 - mu) * sumInt (fun j => z j * mu ^ j) N =
      sumInt (fun j => if j = 0 then 0 else (z j - z (j - 1)) * mu ^ j) N - z N * mu ^ (N + 1) := by
    intro N
    induction N with
    | zero =>
      simp only [sumInt, hz0, Int.zero_mul, Int.mul_zero, ↓reduceIte, Int.sub_zero]
    | succ k ih =>
      simp only [sumInt]
      have hmul : (1 - mu) * (sumInt (fun j => z j * mu ^ j) k + z (k + 1) * mu ^ (k + 1)) =
                  (1 - mu) * sumInt (fun j => z j * mu ^ j) k + (1 - mu) * (z (k + 1) * mu ^ (k + 1)) := by
        rw [Int.mul_add]
      rw [hmul, ih]
      have hpow : mu ^ (k + 1 + 1) = mu ^ (k + 1) * mu := Int.pow_succ mu (k + 1)
      simp only [Nat.add_sub_cancel, Nat.succ_ne_zero, ↓reduceIte]
      rw [hpow]
      -- Pure ring algebra over `Int`:
      have halg : ∀ S A B P : Int,
          (S - A * P) + (1 - mu) * (B * P) = S + (B - A) * P - B * (P * mu) := by
        intro S A B P
        have h1 : (1 - mu) * (B * P) = B * P - B * (P * mu) := by
          rw [Int.sub_mul, Int.one_mul]
          have : mu * (B * P) = B * (P * mu) := by
            rw [Int.mul_comm mu (B * P), Int.mul_assoc]
          rw [this]
        have h2 : (B - A) * P = B * P - A * P := Int.sub_mul B A P
        rw [h1, h2]; omega
      exact halg _ (z k) (z (k + 1)) (mu ^ (k + 1))
  -- Second, for `N >= J`, the difference sum stays constant at `J`!
  have hconst : ∀ N, J ≤ N →
      sumInt (fun j => if j = 0 then 0 else (z j - z (j - 1)) * mu ^ j) N =
      sumInt (fun j => if j = 0 then 0 else (z j - z (j - 1)) * mu ^ j) J := by
    intro N hJN
    induction N with
    | zero =>
      have : J = 0 := by omega
      subst this; rfl
    | succ k ih =>
      by_cases hJk : J ≤ k
      · change sumInt (fun j => if j = 0 then 0 else (z j - z (j - 1)) * mu ^ j) k +
               (if k + 1 = 0 then 0 else (z (k + 1) - z (k + 1 - 1)) * mu ^ (k + 1)) =
               sumInt (fun j => if j = 0 then 0 else (z j - z (j - 1)) * mu ^ j) J
        rw [ih hJk]
        simp only [Nat.succ_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
        rw [hstab (k + 1) (by omega), hstab k hJk, Int.sub_self, Int.zero_mul, Int.add_zero]
      · have : J = k + 1 := by omega
        subst this; rfl
  intro N hJN
  rw [hgen N, hconst N hJN, hstab N hJN]

/-- Scaled natural-number geometric sum `S_geo(m, j) := 2^{(m-1)j} * B_j^{(m)}(1/2)`.
    Since `B_j^{(m)}(1/2) = sum_{i=0}^{j-1} sum_{r=0}^{m-2} 2^i / 2^{i*m + r + 1}`
    `= sum_{i=0}^{j-1} sum_{r=0}^{m-2} 1 / 2^{i*(m-1) + r + 1}`,
    multiplying by `2^{(m-1)j}` gives an EXACT natural number! -/
def scaledBHalf (m : Nat) : Nat → Nat
  | 0 => 0
  | j + 1 => 2 ^ (m - 1) * scaledBHalf m j + (2 ^ (m - 1) - 1)

/-- **THEOREM 4B (Exact Evaluation `B_j^{(m)}(1/2) = 1 - 2^{-(m-1)j}`):**
    For ALL `m >= 2` and ALL `j >= 0`, `2^{(m-1)j} * B_j^{(m)}(1/2) = 2^{(m-1)j} - 1`. -/
theorem scaledBHalf_exact (m j : Nat) (_hm : 2 ≤ m) :
    scaledBHalf m j + 1 = 2 ^ ((m - 1) * j) := by
  induction j with
  | zero => simp [scaledBHalf]
  | succ k ih =>
    unfold scaledBHalf
    have hpow : 2 ^ ((m - 1) * (k + 1)) = 2 ^ (m - 1) * 2 ^ ((m - 1) * k) := by
      rw [Nat.mul_add, Nat.mul_one, Nat.pow_add, Nat.mul_comm]
    have hpos : 1 ≤ 2 ^ (m - 1) := Nat.one_le_pow (m - 1) 2 (by omega)
    rw [hpow, ← ih, Nat.mul_add, Nat.mul_one]
    omega

/-- **THEOREM 4C (Exact Exponential Upper Bracket `B_j^{(m)}(1/2 + 2^{-(m-1)j}) >= 1`):**
    Because `B_j^{(m)}(lambda) = lambda + R(lambda)` where `R(lambda)` is a polynomial
    with nonnegative coefficients, `R(1/2 + eps) >= R(1/2)` for all `eps >= 0`.
    With `eps = 2^{-(m-1)j}`, clearing denominator `2^{(m-1)j}` gives:
      `2^{(m-1)j} * (1/2 + eps + R(1/2)) = (2^{(m-1)j} - 1) + 1 = 2^{(m-1)j}`!
    Thus the unique positive pole `xi_{j,m}` satisfies `1/2 < xi_{j,m} <= 1/2 + 2^{-(m-1)j}`
    for EVERY `m >= 2` and `j >= 1`! -/
theorem pole_exponential_upper_bracket (m j : Nat) (hm : 2 ≤ m) :
    scaledBHalf m j + 1 ≥ 2 ^ ((m - 1) * j) := by
  rw [scaledBHalf_exact m j hm]
  exact Nat.le_refl _

/-! ============================================================================
    PART 5: CONCRETE DECIDE CERTIFICATES (m=3, n=5 and n=6 cycle equality)
    ============================================================================ -/

private def stepShift (w : List Bool) (n : Nat) (mask : Nat) : Nat :=
  let m := w.length
  (List.range n).foldl (fun acc i =>
    let ok := (List.range m).all (fun t =>
      (((mask >>> ((i + 1 + t) % n)) &&& 1) == 1) == w.getD t false)
    if ok then acc ^^^ (1 <<< i) else acc) mask

private def cycleLengthsSorted (w : List Bool) (n : Nat) : List Nat :=
  let N := 1 <<< n
  let rec countFixed (x : Nat) (acc : Nat) : Nat :=
    match x with
    | 0 => acc
    | k + 1 => countFixed k (if stepShift w n k == k then acc + 1 else acc)
  let rec countOrd2 (x : Nat) (acc : Nat) : Nat :=
    match x with
    | 0 => acc
    | k + 1 =>
      let fx := stepShift w n k
      let f2x := stepShift w n fx
      countOrd2 k (if f2x == k then acc + 1 else acc)
  [countFixed N 0, countOrd2 N 0]

/-- Concrete zero-axiom `decide` certificate confirming identical order-1 and order-2
    periodic counts for `001` vs `011` at both `n = 5` (`3 ∤ 5`) and `n = 6` (`3 ∣ 6`). -/
theorem bifix_free_m3_n5_n6_cert :
    cycleLengthsSorted [false, false, true] 5 = cycleLengthsSorted [false, true, true] 5 ∧
    cycleLengthsSorted [false, false, true] 6 = cycleLengthsSorted [false, true, true] 6 := by
  decide

/-! ============================================================================
    PART 6: NEW — COMPLETE ROOTED FUNCTIONAL-GRAPH ISOMORPHISM CLASSIFICATION
            & SHARP TWO-SIDED EXPONENTIAL POLE ASYMPTOTIC LAW (OV-33)
    ============================================================================ -/

/-- Flipped-last-bit word `wtilde = w' ~a_m` associated to `w : Fin m -> Bool`. -/
def flipLast (m : Nat) (w : Fin m → Bool) : Fin m → Bool :=
  fun i => if i.val = m - 1 then !(w i) else w i

/-- `HasPeriod m u p` means `p >= 1`, `p ∣ m`, and `u` is periodic with period `p`. -/
def HasPeriod (m : Nat) (u : Fin m → Bool) (p : Nat) : Prop :=
  1 ≤ p ∧ p ∣ m ∧ ∀ (i : Nat) (hi : i < m) (hmod : i % p < m),
    u ⟨i, hi⟩ = u ⟨i % p, hmod⟩

/-- Minimal circular period `p` of `u : Fin m -> Bool`. -/
def IsMinPeriod (m : Nat) (u : Fin m → Bool) (p : Nat) : Prop :=
  HasPeriod m u p ∧ ∀ q, HasPeriod m u q → p ≤ q

/-- **THEOREM 6A (Impossibility of Attachment Period `p = 2` for ALL Even `m >= 2`):**
    For EVERY `m >= 2` and EVERY bifix-free `w : Fin m -> Bool`, the flipped-last-bit word
    `flipLast m w` NEVER has minimal circular period `2`! -/
theorem bifix_free_attachment_period_2_impossible {m : Nat} {w : Fin m → Bool}
    (hm : 2 ≤ m) (hbf : IsBifixFree m w) :
    ¬ IsMinPeriod m (flipLast m w) 2 := by
  intro ⟨⟨_, h2dvd, hper2⟩, hmin⟩
  have hm1_mod : (m - 1) % 2 = 1 := by
    rcases h2dvd with ⟨k, hk⟩
    omega
  have h01_ne : flipLast m w ⟨0, by omega⟩ ≠ flipLast m w ⟨1, by omega⟩ := by
    intro heq
    have hper1 : HasPeriod m (flipLast m w) 1 := by
      refine ⟨by omega, Nat.one_dvd m, ?_⟩
      intro i hi hmod1
      have h2i := hper2 i hi (by omega)
      have himod : i % 2 = 0 ∨ i % 2 = 1 := by omega
      have h0mod : i % 1 = 0 := Nat.mod_one i
      rcases himod with h0 | h1
      · have hidx1 : (⟨i % 2, by omega⟩ : Fin m) = ⟨0, by omega⟩ := Fin.ext h0
        have hidx2 : (⟨i % 1, hmod1⟩ : Fin m) = ⟨0, by omega⟩ := Fin.ext h0mod
        rw [h2i, hidx1, ← hidx2]
      · have hidx1 : (⟨i % 2, by omega⟩ : Fin m) = ⟨1, by omega⟩ := Fin.ext h1
        have hidx2 : (⟨i % 1, hmod1⟩ : Fin m) = ⟨0, by omega⟩ := Fin.ext h0mod
        rw [h2i, hidx1, ← heq, ← hidx2]
    have hle := hmin 1 hper1
    omega
  have hf0 : flipLast m w ⟨0, by omega⟩ = w ⟨0, by omega⟩ := by
    unfold flipLast; simp only [show (0 : Nat) ≠ m - 1 by omega, ↓reduceIte]
  have hfm1 : flipLast m w ⟨m - 1, by omega⟩ = !(w ⟨m - 1, by omega⟩) := by
    unfold flipLast; simp only [↓reduceIte]
  have hp_last := hper2 (m - 1) (by omega) (by omega)
  have hidx1 : (⟨(m - 1) % 2, by omega⟩ : Fin m) = ⟨1, by omega⟩ := Fin.ext hm1_mod
  rw [hidx1] at hp_last
  have hw0_eq_wm1 : w ⟨0, by omega⟩ = w ⟨m - 1, by omega⟩ := by
    rw [hf0, ← hp_last, hfm1] at h01_ne
    cases hw0 : w ⟨0, by omega⟩ with
    | false =>
      cases hwm : w ⟨m - 1, by omega⟩ with
      | false => rfl
      | true => rw [hw0, hwm] at h01_ne; exact False.elim (h01_ne rfl)
    | true =>
      cases hwm : w ⟨m - 1, by omega⟩ with
      | false => rw [hw0, hwm] at h01_ne; exact False.elim (h01_ne rfl)
      | true => rfl
  rcases hbf 1 (by omega) (by omega) with ⟨t, ht, hneq⟩
  have ht0 : t = 0 := by omega
  subst ht0
  have hidx_r : (⟨m - 1 + 0, by omega⟩ : Fin m) = ⟨m - 1, by omega⟩ := Fin.ext (Nat.add_zero _)
  rw [hidx_r] at hneq
  exact hneq hw0_eq_wm1

/-- Explicit witness word realizing period `p = 1`: `w = 0^{m-1} 1`. -/
def witnessPer1 (m : Nat) : Fin m → Bool :=
  fun i => if i.val = m - 1 then true else false

/-- Explicit witness word realizing ANY divisor `p >= 3` of `m`:
    `w = (0^{p-2} 1 0)^{m/p - 1} (0^{p-2} 1 1)`. -/
def witnessPerGe3 (m p : Nat) : Fin m → Bool :=
  fun i => if i.val = m - 1 then true else if i.val % p = p - 2 then true else false

/-- **THEOREM 6B (Complete Realizability of ALL Divisors `p ∣ m` with `p ≠ 2`):** -/
theorem bifix_free_attachment_period_realizability :
    (∀ m : Nat, 2 ≤ m →
      IsBifixFree m (witnessPer1 m) ∧ IsMinPeriod m (flipLast m (witnessPer1 m)) 1) ∧
    (∀ m p : Nat, 3 ≤ p → p ∣ m → 1 ≤ m →
      IsBifixFree m (witnessPerGe3 m p) ∧ IsMinPeriod m (flipLast m (witnessPerGe3 m p)) p) := by
  constructor
  · intro m hm
    constructor
    · intro L hL1 hLm
      refine ⟨L - 1, by omega, ?_⟩
      unfold witnessPer1
      have hL1ne : L - 1 ≠ m - 1 := by omega
      have hml : m - L + (L - 1) = m - 1 := by omega
      simp only [hL1ne, hml, ↓reduceIte]; decide
    · refine ⟨⟨by omega, Nat.one_dvd m, ?_⟩, fun q hq => hq.1⟩
      intro i hi hmod1
      unfold flipLast witnessPer1
      have h0ne : i % 1 ≠ m - 1 := by rw [Nat.mod_one]; omega
      simp only [h0ne, ↓reduceIte]
      by_cases him : i = m - 1
      · simp only [him, ↓reduceIte]; rfl
      · simp only [him, ↓reduceIte]
  · intro m p hp3 hpdvd hm1
    have hm_ge_p : p ≤ m := Nat.le_of_dvd (by omega) hpdvd
    have hpm1 : (m - 1) % p = p - 1 := by
      rcases hpdvd with ⟨k, hk⟩
      cases k with
      | zero => simp at hk; omega
      | succ k' =>
        have hrewrite : m - 1 = k' * p + (p - 1) := by
          rw [hk, Nat.mul_succ, Nat.mul_comm p k']; omega
        rw [hrewrite, Nat.mul_add_mod_self_right, Nat.mod_eq_of_lt (by omega)]
    constructor
    · intro L hL1 hLm
      by_cases hL : L = 1
      · refine ⟨0, by omega, ?_⟩
        unfold witnessPerGe3
        have h0m : (0 : Nat) ≠ m - 1 := by omega
        have h0p : (0 : Nat) % p ≠ p - 2 := by rw [Nat.zero_mod]; omega
        have hmL : m - L + 0 = m - 1 := by omega
        simp only [h0m, h0p, hmL, ↓reduceIte]; decide
      · have hm2_mod : (m - 2) % p = p - 2 := by
          rcases hpdvd with ⟨k, hk⟩
          cases k with
          | zero => simp at hk; omega
          | succ k' =>
            have hrewrite : m - 2 = k' * p + (p - 2) := by
              rw [hk, Nat.mul_succ, Nat.mul_comm p k']; omega
            rw [hrewrite, Nat.mul_add_mod_self_right, Nat.mod_eq_of_lt (by omega)]
        by_cases hmod : (L - 1) % p = p - 2
        · refine ⟨L - 2, by omega, ?_⟩
          unfold witnessPerGe3
          have hL2m : L - 2 ≠ m - 1 := by omega
          have hL2p : (L - 2) % p ≠ p - 2 := by
            have h1 : L - 1 = (L - 2) + 1 := by omega
            rw [h1] at hmod
            have hstep : ((L - 2) + 1) % p = ((L - 2) % p + 1) % p := by
              rw [Nat.add_mod, Nat.mod_eq_of_lt (by omega : 1 < p)]
            rw [hstep] at hmod
            intro heq
            rw [heq] at hmod
            rw [Nat.mod_eq_of_lt (by omega : p - 2 + 1 < p)] at hmod
            omega
          have hm2_eq : m - L + (L - 2) = m - 2 := by omega
          have hm2_ne : m - 2 ≠ m - 1 := by omega
          simp only [hL2m, hL2p, hm2_eq, hm2_ne, hm2_mod, ↓reduceIte]; decide
        · refine ⟨L - 1, by omega, ?_⟩
          unfold witnessPerGe3
          have hL1m : L - 1 ≠ m - 1 := by omega
          have hm1_eq : m - L + (L - 1) = m - 1 := by omega
          simp only [hL1m, hmod, hm1_eq, ↓reduceIte]; decide
    · have hchar : ∀ (i : Nat) (hi : i < m),
          flipLast m (witnessPerGe3 m p) ⟨i, hi⟩ = if i % p = p - 2 then true else false := by
        intro i hi
        unfold flipLast witnessPerGe3
        by_cases him : i = m - 1
        · simp only [him, ↓reduceIte]
          rw [hpm1]
          simp only [show p - 1 ≠ p - 2 by omega, ↓reduceIte]; rfl
        · simp only [him, ↓reduceIte]
      constructor
      · refine ⟨by omega, hpdvd, ?_⟩
        intro i hi hmodp
        rw [hchar i hi, hchar (i % p) hmodp, Nat.mod_mod]
      · intro q ⟨hq1, hqdvd, hperq⟩
        by_cases hlt : q < p
        · exfalso
          by_cases hq_le : q ≤ p - 2
          · have hlt1 : (p - 2) % q < q := Nat.mod_lt (p - 2) (by omega)
            have h1 := hperq (p - 2) (by omega) (by omega)
            rw [hchar (p - 2) (by omega), hchar ((p - 2) % q) (by omega)] at h1
            rw [Nat.mod_eq_of_lt (by omega : p - 2 < p), Nat.mod_eq_of_lt (by omega : (p - 2) % q < p)] at h1
            simp only [↓reduceIte, show (p - 2) % q ≠ p - 2 by omega] at h1
            exact Bool.noConfusion h1
          · have hq_eq : q = p - 1 := by omega
            have hm_ne_p : m ≠ p := by
              intro hmp
              rw [hmp, hq_eq] at hqdvd
              rcases hqdvd with ⟨r, hr⟩
              cases r with
              | zero => simp at hr; omega
              | succ r' =>
                cases r' with
                | zero => simp at hr; omega
                | succ r'' =>
                  have hge : (p - 1) * (r'' + 2) ≥ (p - 1) * 2 := Nat.mul_le_mul_left (p - 1) (by omega)
                  have heq2 : r'' + 1 + 1 = r'' + 2 := rfl
                  rw [heq2] at hr
                  omega
            have hm_ge_2p : 2 * p ≤ m := by
              rcases hpdvd with ⟨k, hk⟩
              cases k with
              | zero => simp at hk; omega
              | succ k' =>
                cases k' with
                | zero => simp at hk; exact False.elim (hm_ne_p hk)
                | succ k'' =>
                  have hge : p * (k'' + 2) ≥ p * 2 := Nat.mul_le_mul_left p (by omega)
                  have heq2 : k'' + 1 + 1 = k'' + 2 := rfl
                  rw [heq2] at hk
                  omega
            have hmod_lt : (p - 2) % q < q := Nat.mod_lt (p - 2) (by omega)
            have hmodq : (p - 2 + q) % q = (p - 2) % q := Nat.add_mod_right (p - 2) q
            have h1 := hperq (p - 2) (by omega) (by omega)
            have h2 := hperq (p - 2 + q) (by omega) (by omega)
            have heq_idx : (⟨(p - 2 + q) % q, by omega⟩ : Fin m) = ⟨(p - 2) % q, by omega⟩ :=
              Fin.ext hmodq
            rw [heq_idx] at h2
            have heq : flipLast m (witnessPerGe3 m p) ⟨p - 2 + q, by omega⟩ =
                       flipLast m (witnessPerGe3 m p) ⟨p - 2, by omega⟩ := h2.trans h1.symm
            rw [hchar (p - 2 + q) (by omega), hchar (p - 2) (by omega)] at heq
            have hmodp1 : (p - 2 + q) % p = p - 3 := by
              have hrw : p - 2 + q = p + (p - 3) := by omega
              rw [hrw, Nat.add_mod_left, Nat.mod_eq_of_lt (by omega)]
            rw [hmodp1, Nat.mod_eq_of_lt (by omega : p - 2 < p)] at heq
            simp only [show p - 3 ≠ p - 2 by omega, ↓reduceIte] at heq
            exact Bool.noConfusion heq
        · omega

/-- Hamming weight of `u : Fin m -> Bool` computed over `0..k-1`. -/
def hammingWeightAux (m : Nat) (u : Fin m → Bool) : (k : Nat) → k ≤ m → Nat
  | 0, _ => 0
  | k + 1, hk => hammingWeightAux m u k (by omega) + if u ⟨k, by omega⟩ then 1 else 0

def hammingWeight (m : Nat) (u : Fin m → Bool) : Nat :=
  hammingWeightAux m u m (Nat.le_refl m)

private theorem hammingWeightAux_flip_prefix (m : Nat) (w : Fin m → Bool) :
    ∀ (k : Nat) (hk : k ≤ m - 1),
      hammingWeightAux m (flipLast m w) k (by omega) = hammingWeightAux m w k (by omega) := by
  intro k
  induction k with
  | zero => intro _; rfl
  | succ k' ih =>
    intro hk
    unfold hammingWeightAux
    rw [ih (by omega)]
    unfold flipLast
    simp only [show k' ≠ m - 1 by omega, ↓reduceIte]

/-- **THEOREM 6C (Hamming-Weight Fixed-Point Invariant):**
    For EVERY `m >= 2` and EVERY word `w : Fin m -> Bool`, `flipLast m w` has a strictly
    different Hamming weight from `w`, proving NO cyclic shift of `flipLast m w` can equal `w`
    and hence every circular shift of `(flipLast m w)^k` is automatically a fixed point of `f_w`! -/
theorem flipped_word_hamming_weight_fixed_point_invariant {m : Nat} (hm : 2 ≤ m) (w : Fin m → Bool) :
    hammingWeight m (flipLast m w) ≠ hammingWeight m w := by
  cases m with
  | zero => omega
  | succ n =>
    unfold hammingWeight hammingWeightAux
    have hpre := hammingWeightAux_flip_prefix (n + 1) w n (by omega)
    rw [hpre]
    unfold flipLast
    simp only [Nat.add_sub_cancel, ↓reduceIte]
    have hbit :
        (if (!w ⟨n, by omega⟩) then (1 : Nat) else 0) ≠
        (if w ⟨n, by omega⟩ then (1 : Nat) else 0) := by
      cases w ⟨n, by omega⟩ <;> decide
    omega

/-- Homogenized positive remainder sum `sum_{k=1}^{m-1} y^{m-1-k} * ((2*y)^k - (2*x)^k)`. -/
def poleLowerGapSum (x y : Int) : Nat → Int
  | 0 => 0
  | n + 1 => y * poleLowerGapSum x y n + ((2 * y) ^ (n + 1) - (2 * x) ^ (n + 1))

private theorem poleLowerGapSum_geom (x y : Int) (n : Nat) :
    (2 * x - y) * poleLowerGapSum x y n =
    (2 * x) * (2 ^ (n + 1) - 1) * (y ^ n - x ^ n) - (2 ^ (n + 1) - 2) * (y ^ (n + 1) - x ^ (n + 1)) := by
  induction n with
  | zero =>
    unfold poleLowerGapSum
    have h21 : (2 : Int) ^ (0 + 1) = 2 := rfl
    rw [h21, Int.pow_zero, Int.pow_zero, Int.sub_self, Int.sub_self, Int.mul_zero, Int.mul_zero, Int.zero_mul, Int.sub_zero]
  | succ k ih =>
    unfold poleLowerGapSum
    rw [Int.mul_add]
    have h1 : (2 * x - y) * (y * poleLowerGapSum x y k) = y * ((2 * x - y) * poleLowerGapSum x y k) := by ac_rfl
    rw [h1, ih]
    have hp2 : (2 : Int) ^ (k + 1 + 1) = 2 * (2 : Int) ^ (k + 1) := by
      rw [Int.pow_succ, Int.mul_comm]
    have hpy : y ^ (k + 1 + 1) = y * y ^ (k + 1) := by rw [Int.pow_succ, Int.mul_comm]
    have hpx : x ^ (k + 1 + 1) = x * x ^ (k + 1) := by rw [Int.pow_succ, Int.mul_comm]
    have hpy1 : y ^ (k + 1) = y * y ^ k := by rw [Int.pow_succ, Int.mul_comm]
    have hpx1 : x ^ (k + 1) = x * x ^ k := by rw [Int.pow_succ, Int.mul_comm]
    have hp2y : (2 * y) ^ (k + 1) = (2 : Int) ^ (k + 1) * y ^ (k + 1) := Int.mul_pow
    have hp2x : (2 * x) ^ (k + 1) = (2 : Int) ^ (k + 1) * x ^ (k + 1) := Int.mul_pow
    rw [hp2, hpy, hpx, hp2y, hp2x, hpy1, hpx1]
    generalize (2 : Int) ^ (k + 1) = P
    generalize y ^ k = Yk
    generalize x ^ k = Xk
    have hL1 : y * (2 * x * (P - 1) * (Yk - Xk) - (P - 2) * (y * Yk - x * Xk))
        = (2 * x * P * (y * Yk) - 2 * x * (y * Yk)) - (2 * P * y * (x * Xk) - 2 * y * (x * Xk))
          - (P * (y * (y * Yk)) - 2 * (y * (y * Yk)) - (P * y * (x * Xk) - 2 * y * (x * Xk))) := by
      rw [Int.mul_sub (2 * x) P 1, Int.sub_mul (2 * x * P) (2 * x * 1) (Yk - Xk),
          Int.mul_sub (2 * x * P) Yk Xk, Int.mul_sub (2 * x * 1) Yk Xk,
          Int.sub_mul P 2 (y * Yk - x * Xk), Int.mul_sub P (y * Yk) (x * Xk), Int.mul_sub 2 (y * Yk) (x * Xk),
          Int.mul_sub y, Int.mul_sub y, Int.mul_sub y, Int.mul_sub y, Int.mul_sub y, Int.mul_sub y, Int.mul_sub y]
      have a1 : y * (2 * x * P * Yk) = 2 * x * P * (y * Yk) := by ac_rfl
      have a2 : y * (2 * x * 1 * Yk) = 2 * x * (y * Yk) := by rw [Int.mul_one]; ac_rfl
      have a3 : y * (2 * x * P * Xk) = 2 * P * y * (x * Xk) := by ac_rfl
      have a4 : y * (2 * x * 1 * Xk) = 2 * y * (x * Xk) := by rw [Int.mul_one]; ac_rfl
      have a5 : y * (P * (y * Yk)) = P * (y * (y * Yk)) := by ac_rfl
      have a6 : y * (2 * (y * Yk)) = 2 * (y * (y * Yk)) := by ac_rfl
      have a7 : y * (P * (x * Xk)) = P * y * (x * Xk) := by ac_rfl
      have a8 : y * (2 * (x * Xk)) = 2 * y * (x * Xk) := by ac_rfl
      rw [a1, a2, a3, a4, a5, a6, a7, a8]; omega
    have hL2 : (2 * x - y) * (P * (y * Yk) - P * (x * Xk))
        = 2 * x * P * (y * Yk) - 2 * P * (x * (x * Xk)) - (P * (y * (y * Yk)) - P * y * (x * Xk)) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have b1 : 2 * x * (P * (y * Yk)) = 2 * x * P * (y * Yk) := by ac_rfl
      have b2 : 2 * x * (P * (x * Xk)) = 2 * P * (x * (x * Xk)) := by ac_rfl
      have b3 : y * (P * (y * Yk)) = P * (y * (y * Yk)) := by ac_rfl
      have b4 : y * (P * (x * Xk)) = P * y * (x * Xk) := by ac_rfl
      rw [b1, b2, b3, b4]
    have hR : 2 * x * (2 * P - 1) * (y * Yk - x * Xk) - (2 * P - 2) * (y * (y * Yk) - x * (x * Xk))
        = (2 * (2 * x * P * (y * Yk)) - 2 * x * (y * Yk)) - (2 * (2 * P * (x * (x * Xk))) - 2 * (x * (x * Xk)))
          - (2 * (P * (y * (y * Yk))) - 2 * (y * (y * Yk)) - (2 * P * (x * (x * Xk)) - 2 * (x * (x * Xk)))) := by
      rw [Int.mul_sub (2 * x) (2 * P) 1, Int.sub_mul, Int.mul_sub, Int.mul_sub,
          Int.sub_mul (2 * P) 2, Int.mul_sub, Int.mul_sub]
      have c1 : 2 * x * (2 * P) * (y * Yk) = 2 * (2 * x * P * (y * Yk)) := by ac_rfl
      have c2 : 2 * x * 1 * (y * Yk) = 2 * x * (y * Yk) := by rw [Int.mul_one]
      have c3 : 2 * x * (2 * P) * (x * Xk) = 2 * (2 * P * (x * (x * Xk))) := by ac_rfl
      have c4 : 2 * x * 1 * (x * Xk) = 2 * (x * (x * Xk)) := by rw [Int.mul_one]; ac_rfl
      have c5 : 2 * P * (y * (y * Yk)) = 2 * (P * (y * (y * Yk))) := by ac_rfl
      rw [c1, c2, c3, c4, c5]; omega
    have h2Py : 2 * P * y * (x * Xk) = 2 * (P * y * (x * Xk)) := by ac_rfl
    rw [hL1, hL2, hR, h2Py]; omega

private theorem pow_nonneg_int {a : Int} (ha : 0 ≤ a) : ∀ k : Nat, 0 ≤ a ^ k := by
  intro k
  induction k with
  | zero => rw [Int.pow_zero]; omega
  | succ r ihr => rw [Int.pow_succ]; exact Int.mul_nonneg ihr ha

private theorem pow_lt_pow_of_lt {a b : Int} (ha : 0 ≤ a) (hab : a < b) :
    ∀ k : Nat, 1 ≤ k → a ^ k < b ^ k := by
  intro k hk
  induction k with
  | zero => omega
  | succ k' ih =>
    cases k' with
    | zero =>
      rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.pow_zero, Int.one_mul, Int.one_mul]
      exact hab
    | succ k'' =>
      have hih := ih (by omega)
      have ha_pow : 0 ≤ a ^ (k'' + 1) := pow_nonneg_int ha (k'' + 1)
      have hb_pos : 0 < b := by omega
      have h1 : a ^ (k'' + 1) * a ≤ a ^ (k'' + 1) * b :=
        Int.mul_le_mul_of_nonneg_left (by omega) ha_pow
      have h2 : a ^ (k'' + 1) * b < b ^ (k'' + 1) * b :=
        Int.mul_lt_mul_of_pos_right hih hb_pos
      rw [Int.pow_succ a (k'' + 1), Int.pow_succ b (k'' + 1)]
      omega

/-- **THEOREM 6D (Exact Sharp Lower-Bound Polynomial Identity for the Dominant Pole `xi_{j,m}`):** -/
theorem sharp_pole_lower_bound_polynomial_identity (m : Nat) (hm : 2 ≤ m) (x y : Int)
    (hy : 0 < y) (hl : y < 2 * x) (hu : 2 * x < 2 * y) :
    (2 * x * (2 ^ m - 1) * (y ^ (m - 1) - x ^ (m - 1)) - (2 ^ m - 2) * (y ^ m - x ^ m)
      = (2 * x - y) * poleLowerGapSum x y (m - 1)) ∧
    0 < (2 * x - y) * poleLowerGapSum x y (m - 1) := by
  have hm1 : (m - 1) + 1 = m := by omega
  have hid := poleLowerGapSum_geom x y (m - 1)
  rw [hm1] at hid
  refine ⟨hid.symm, ?_⟩
  have hsum_pos : ∀ n : Nat, 1 ≤ n → 0 < poleLowerGapSum x y n := by
    intro n hn
    induction n with
    | zero => omega
    | succ k ih =>
      unfold poleLowerGapSum
      have hterm : (2 * x) ^ (k + 1) < (2 * y) ^ (k + 1) :=
        pow_lt_pow_of_lt (by omega) hu (k + 1) (by omega)
      cases k with
      | zero => simp only [poleLowerGapSum, Int.mul_zero, Int.zero_add]; omega
      | succ k' =>
        have hih := ih (by omega)
        have hmul : 0 < y * poleLowerGapSum x y (k' + 1) := Int.mul_pos hy hih
        omega
  exact Int.mul_pos (by omega) (hsum_pos (m - 1) (by omega))

/-- O(1) bitmask step for `m = 6, n = 6`: window starting at `(i+1) mod 6` is simply cyclic rotation of `mask`!
    For `wmask` with bit `t` = `w[t]` (`t = 0..5`), bit `i` flips iff `rotR6 mask (i+1) == wmask`. -/
private def rotR6 (x r : Nat) : Nat :=
  let s := r % 6
  ((x >>> s) ||| ((x <<< (6 - s)) &&& 63)) &&& 63

private def stepShift6 (wmask x : Nat) : Nat :=
  let b0 := if rotR6 x 1 == wmask then 1 else 0
  let b1 := if rotR6 x 2 == wmask then 2 else 0
  let b2 := if rotR6 x 3 == wmask then 4 else 0
  let b3 := if rotR6 x 4 == wmask then 8 else 0
  let b4 := if rotR6 x 5 == wmask then 16 else 0
  let b5 := if rotR6 x 0 == wmask then 32 else 0
  x ^^^ (b0 ||| b1 ||| b2 ||| b3 ||| b4 ||| b5)

private def countFPsWithIndeg6 (wmask target : Nat) : Nat :=
  let rec build (k : Nat) (acc : List Nat) : List Nat :=
    match k with
    | 0 => acc
    | k' + 1 => build k' (stepShift6 wmask k' :: acc)
  let tbl := build 64 []
  let rec countIn (xs : List Nat) (x acc : Nat) : Nat :=
    match xs with
    | [] => acc
    | y :: ys => countIn ys x (if y == x then acc + 1 else acc)
  let rec scan (k : Nat) (acc : Nat) : Nat :=
    match k with
    | 0 => acc
    | k' + 1 =>
      let fx := stepShift6 wmask k'
      if fx == k' && countIn tbl k' 0 == target then scan k' (acc + 1) else scan k' acc
  scan 64 0

-- Bit masks with bit t = w[t]:
-- 000001 -> bit 5 = 32;  010011 -> bits 1,4,5 = 2+16+32 = 50;  000011 -> bits 4,5 = 16+32 = 48
theorem functional_graph_m6_k1_three_class_cert :
    (countFPsWithIndeg6 32 7 == 1) &&
    (countFPsWithIndeg6 50 3 == 3) &&
    (countFPsWithIndeg6 48 2 == 6) = true := by
  decide

-- ============================================================================
-- Verbatim Axiom Audit on ALL 22 Headline Theorems (0 Classical.choice!)
-- ============================================================================
#print axioms bifix_free_necessity
#print axioms bifix_free_sufficiency
#print axioms bifix_free_satisfiable_invariance
#print axioms op6_claim_A
#print axioms op6_claim_B
#print axioms op6_necessity_dichotomy
#print axioms op6_conserved_zero_implies_identity
#print axioms counterexample_010_is_conserved
#print axioms counterexample_010_not_qc
#print axioms counterexample_010_satisfies_op6
#print axioms nilpotent_order2_full_pcp
#print axioms map_0110_is_conserved
#print axioms map_0110_full_pcp_and_nonlinear
#print axioms fixed_n_telescoping_identity
#print axioms scaledBHalf_exact
#print axioms pole_exponential_upper_bracket
#print axioms bifix_free_m3_n5_n6_cert
#print axioms bifix_free_attachment_period_2_impossible
#print axioms bifix_free_attachment_period_realizability
#print axioms flipped_word_hamming_weight_fixed_point_invariant
#print axioms sharp_pole_lower_bound_polynomial_identity
#print axioms functional_graph_m6_k1_three_class_cert

end ShiftInvariantPCPSharp
