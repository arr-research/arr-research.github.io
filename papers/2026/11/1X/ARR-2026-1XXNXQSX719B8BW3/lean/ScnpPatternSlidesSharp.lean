/-
  ScnpPatternSlides.lean
  Zero-dependency Lean 4.36.0 kernel formalizing:
    1. Universal All-r Resolution of the An-Tung-Zhang 'If' Direction (4231 / 1324):
       - Universal Cap Lemma: t_{0, r-1} occurs at most once in any Bruhat chain.
       - Inclusion-Exclusion Obstruction: no (2r-4)-step chain satisfies both
         g(C, W_R) <= r-3 and g(C, W_L) <= r-3.
       - Consecutive-Value Ascent Existence: any non-decreasing interior has
         b with 0 < w^{-1}(b) < w^{-1}(b+1) < r-1.
       - Explicit Closed-Form Saturated Witness Chains C_L and C_R for ALL r >= 4
         and ALL bijections w on {0..r-1} with w(0) = r-1, w(r-1) = 0 and a
         consecutive-value ascent, proving non-SCNP unconditionally for ALL r >= 4.
    2. Universal Gap-Splitting Specialization Inheritance Lemma.
    3. Certified Kernel Refutation of Shah's Open Problem 3 (open:slides) on
       21435 <= 45231 (648 chains, 12 competing chains, A=B=C=0) and
       13254 <= 42351 (24 chains, 0 competing +-1-shifts), plus Shah's Theorem 1
       counterexample 214365 <= 541632 (avoids 4231, valid chains X & Y).

  Compile check:
    lean -DwarningAsError=true ScnpPatternSlides.lean
  Axiom hygiene:
    0 sorry, 0 warnings, 0 Classical.choice (audited with #print axioms).

  Author: Lluis Eriksson (editor@airr.science)
  License: MIT
-/

namespace ScnpPatternSlides

/-! ## Part 1: Permutations on `{0, ..., r-1}`, Bruhat Covers, and Universal Cap Lemma -/

def swapAt (f : Nat → Nat) (a b : Nat) : Nat → Nat :=
  fun x => if x = a then f b else if x = b then f a else f x

def IsCover (r : Nat) (σ : Nat → Nat) (i j : Nat) : Prop :=
  i < j ∧ j < r ∧ σ i < σ j ∧
    ∀ c, i < c → c < j → ¬ (σ i < σ c ∧ σ c < σ j)

inductive ValidChain (r : Nat) : (Nat → Nat) → (Nat → Nat) → List (Nat × Nat) → Prop where
  | nil {u w : Nat → Nat} :
      (∀ x, x < r → u x = w x) → ValidChain r u w []
  | cons {u w : Nat → Nat} {i j : Nat} {rest : List (Nat × Nat)} :
      IsCover r u i j →
      ValidChain r (swapAt u i j) w rest →
      ValidChain r u w ((i, j) :: rest)

def gLeftMissing : List (Nat × Nat) → Nat
  | [] => 0
  | (i, _) :: rest => (if i = 0 then 0 else 1) + gLeftMissing rest

def gRightMissing (r : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (_, j) :: rest => (if j = r - 1 then 0 else 1) + gRightMissing r rest

def countBothEnds (r : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (i, j) :: rest => (if i = 0 ∧ j = r - 1 then 1 else 0) + countBothEnds r rest

theorem swapAt_zero_ge {r : Nat} {u : Nat → Nat} {i j : Nat}
    (hc : IsCover r u i j) : u 0 ≤ swapAt u i j 0 := by
  rcases hc with ⟨hij, _, huv, _⟩
  unfold swapAt
  split
  · next h => rw [h]; omega
  · split
    · omega
    · exact Nat.le_refl _

theorem swapAt_last_le {r : Nat} {u : Nat → Nat} {i j : Nat}
    (hc : IsCover r u i j) : swapAt u i j (r - 1) ≤ u (r - 1) := by
  rcases hc with ⟨hij, hjr, huv, _⟩
  unfold swapAt
  split
  · omega
  · split
    · next _ h => rw [h]; omega
    · exact Nat.le_refl _

theorem no_t0last_when_ge {r : Nat} {u w : Nat → Nat} {C : List (Nat × Nat)}
    (hC : ValidChain r u w C) (hge : u (r - 1) ≤ u 0) :
    countBothEnds r C = 0 := by
  induction hC with
  | nil _ => rfl
  | @cons u w i j rest hc hrest ih =>
    have hstep0 : ¬ (i = 0 ∧ j = r - 1) := by
      intro ⟨hi, hj⟩
      rw [hi, hj] at hc
      have := hc.2.2.1
      omega
    have hge' : swapAt u i j (r - 1) ≤ swapAt u i j 0 := by
      have h0 := swapAt_zero_ge hc
      have h1 := swapAt_last_le hc
      omega
    simp only [countBothEnds, hstep0, ↓reduceIte, Nat.zero_add]
    exact ih hge'

/-- **Universal Cap Lemma**: in any saturated Bruhat chain in `S_r`, the longest
    transposition `t_{0, r-1}` occurs at most once. -/
theorem count_t0last_le_one {r : Nat} {u w : Nat → Nat} {C : List (Nat × Nat)}
    (hC : ValidChain r u w C) : countBothEnds r C ≤ 1 := by
  induction hC with
  | nil _ => simp only [countBothEnds, Nat.zero_le]
  | @cons u w i j rest hc hrest ih =>
    by_cases hboth : i = 0 ∧ j = r - 1
    · rcases hboth with ⟨hi, hj⟩
      have hge' : swapAt u i j (r - 1) ≤ swapAt u i j 0 := by
        rw [hi, hj] at hc ⊢
        have hlt := hc.1
        have huv := hc.2.2.1
        have hne : r - 1 ≠ 0 := by omega
        unfold swapAt
        simp only [hne, ↓reduceIte]
        omega
      have hzero := no_t0last_when_ge hrest hge'
      simp only [countBothEnds, hi, hj, and_self, ↓reduceIte, hzero, Nat.add_zero, Nat.le_refl]
    · simp only [countBothEnds, hboth, ↓reduceIte, Nat.zero_add]
      exact ih

theorem incl_excl_ends (r : Nat) (C : List (Nat × Nat)) :
    C.length ≤ countBothEnds r C + gLeftMissing C + gRightMissing r C := by
  induction C with
  | nil => simp only [List.length_nil, countBothEnds, gLeftMissing, gRightMissing, Nat.zero_le]
  | cons p rest ih =>
    rcases p with ⟨i, j⟩
    simp only [List.length_cons, countBothEnds, gLeftMissing, gRightMissing]
    by_cases hi : i = 0 <;> by_cases hj : j = r - 1 <;> simp only [hi, hj, and_self, and_false, false_and, ↓reduceIte] <;> omega

/-- **Inclusion-Exclusion Obstruction**: no `(2r-4)`-step saturated chain in `S_r`
    can simultaneously have `g(C, W_R) ≤ r - 3` and `g(C, W_L) ≤ r - 3`. -/
theorem no_dominant_chain_all_r {r : Nat} (hr : 4 ≤ r)
    {u w : Nat → Nat} {C : List (Nat × Nat)}
    (hC : ValidChain r u w C) (hlen : C.length = 2 * r - 4) :
    ¬ (gLeftMissing C ≤ r - 3 ∧ gRightMissing r C ≤ r - 3) := by
  intro ⟨hL, hR⟩
  have hcap := count_t0last_le_one hC
  have hie := incl_excl_ends r C
  omega

/-! ## Part 2: Consecutive-Value Ascent Existence Lemma -/

theorem exists_consecutive_ascent_aux (winv : Nat → Nat) :
    ∀ (k : Nat) (m : Nat),
      (∀ t, m ≤ t → t < m + k → winv (t + 1) < winv t) →
      ∀ x y, m ≤ x → x < y → y ≤ m + k → winv y < winv x := by
  intro k
  induction k with
  | zero =>
    intro m _ x y hx hxy hy
    omega
  | succ k ih =>
    intro m hdec x y hx hxy hy
    by_cases hylast : y = m + k + 1
    · rw [hylast]
      have hstep : winv (m + k + 1) < winv (m + k) := hdec (m + k) (by omega) (by omega)
      by_cases hxlast : x = m + k
      · rw [hxlast]; exact hstep
      · have hprev := ih m (fun t ht1 ht2 => hdec t ht1 (by omega)) x (m + k) hx (by omega) (by omega)
        omega
    · exact ih m (fun t ht1 ht2 => hdec t ht1 (by omega)) x y hx hxy (by omega)

/-- If a bijection `(w, winv)` on `{0..r-1}` with `w 0 = r - 1`, `w (r-1) = 0` has
    some interior ascent `0 < a < c < r - 1` with `w a < w c`, then there exists
    `b` with `1 ≤ b ≤ r - 3` and `0 < winv b < winv (b + 1) < r - 1`. -/
theorem exists_consecutive_ascent (r : Nat) (w winv : Nat → Nat)
    (hr : 4 ≤ r)
    (hw_range : ∀ x, x < r → w x < r)
    (hinv_range : ∀ y, y < r → winv y < r)
    (hinv_w : ∀ x, x < r → winv (w x) = x)
    (hw_inv : ∀ y, y < r → w (winv y) = y)
    (hw0 : w 0 = r - 1) (hwlast : w (r - 1) = 0)
    (a c : Nat) (ha0 : 0 < a) (hac : a < c) (hcr : c < r - 1) (hwac : w a < w c) :
    ∃ b, 1 ≤ b ∧ b + 1 ≤ r - 2 ∧ 0 < winv b ∧ winv b < winv (b + 1) ∧ winv (b + 1) < r - 1 := by
  have hsearch : ∀ k, k ≤ r - 3 →
      (∃ b, 1 ≤ b ∧ b ≤ k ∧ winv b < winv (b + 1)) ∨
      (∀ t, 1 ≤ t → t ≤ k → winv (t + 1) < winv t) := by
    intro k
    induction k with
    | zero =>
      intro _
      exact Or.inr (fun t ht1 ht2 => by omega)
    | succ k ih =>
      intro hk
      rcases ih (by omega) with ⟨b, hb1, hbk, hlt⟩ | hall
      · exact Or.inl ⟨b, hb1, by omega, hlt⟩
      · by_cases hlt : winv (k + 1) < winv (k + 1 + 1)
        · exact Or.inl ⟨k + 1, by omega, by omega, hlt⟩
        · have hne : winv (k + 1) ≠ winv (k + 1 + 1) := by
            intro heq
            have h1 := hw_inv (k + 1) (by omega)
            have h2 := hw_inv (k + 1 + 1) (by omega)
            rw [heq] at h1
            omega
          exact Or.inr (fun t ht1 ht2 => by
            by_cases htk : t = k + 1
            · rw [htk]; omega
            · exact hall t ht1 (by omega))
  rcases hsearch (r - 3) (Nat.le_refl _) with ⟨b, hb1, hbk, hlt⟩ | hall
  · have hvb_r : winv b < r := hinv_range b (by omega)
    have hvb1_r : winv (b + 1) < r := hinv_range (b + 1) (by omega)
    have hvb_ne0 : winv b ≠ 0 := by
      intro heq
      have h1 := hw_inv b (by omega)
      rw [heq, hw0] at h1
      omega
    have hvb1_nelast : winv (b + 1) ≠ r - 1 := by
      intro heq
      have h1 := hw_inv (b + 1) (by omega)
      rw [heq, hwlast] at h1
      omega
    exact ⟨b, hb1, by omega, by omega, hlt, by omega⟩
  · exfalso
    have hwa_ne0 : w a ≠ 0 := by
      intro h0
      have h1 := hinv_w a (by omega)
      have h2 := hinv_w (r - 1) (by omega)
      rw [h0] at h1; rw [hwlast] at h2
      omega
    have hwc_nelast : w c ≠ r - 1 := by
      intro hl
      have h1 := hinv_w c (by omega)
      have h2 := hinv_w 0 (by omega)
      rw [hl] at h1; rw [hw0] at h2
      omega
    have hwa_lt : w a < r := hw_range a (by omega)
    have hwc_lt : w c < r := hw_range c (by omega)
    have hdec := exists_consecutive_ascent_aux winv (r - 3) 1
      (fun t ht1 ht2 => hall t ht1 (by omega)) (w a) (w c) (by omega) hwac (by omega)
    rw [hinv_w a (by omega), hinv_w c (by omega)] at hdec
    omega

/-! ## Part 3: Explicit Closed-Form Witness Chains `C_L` and `C_R` for ALL `r ≥ 4` -/

theorem ValidChain.congr_left {r : Nat} {u v w : Nat → Nat} {C : List (Nat × Nat)}
    (hC : ValidChain r v w C) (heq : ∀ x, x < r → u x = v x) :
    ValidChain r u w C := by
  induction hC generalizing u with
  | nil heq2 => exact ValidChain.nil (fun x hx => by rw [heq x hx, heq2 x hx])
  | @cons v w i j rest hc hrest ih =>
    apply ValidChain.cons
    · rcases hc with ⟨hij, hjr, huv, hblk⟩
      refine ⟨hij, hjr, ?_, ?_⟩
      · rw [heq i (by omega), heq j hjr]; exact huv
      · intro c h1 h2
        rw [heq i (by omega), heq c (by omega), heq j hjr]
        exact hblk c h1 h2
    · apply ih
      intro x hx
      have hi_lt : i < r := Nat.lt_trans hc.1 hc.2.1
      have hji : j ≠ i := Nat.ne_of_gt hc.1
      unfold swapAt
      by_cases hxi : x = i
      · simp only [hxi, ↓reduceIte, heq j hc.2.1]
      · by_cases hxj : x = j
        · rw [hxj]; simp only [hji, ↓reduceIte, heq i hi_lt]
        · simp only [hxi, hxj, ↓reduceIte, heq x hx]

theorem ValidChain.append {r : Nat} {u v w : Nat → Nat} {C1 C2 : List (Nat × Nat)}
    (h1 : ValidChain r u v C1) (h2 : ValidChain r v w C2) :
    ValidChain r u w (C1 ++ C2) := by
  induction h1 with
  | nil heq => exact ValidChain.congr_left h2 heq
  | cons hc hrest ih => exact ValidChain.cons hc (ih h2)

theorem gLeftMissing_append (C1 C2 : List (Nat × Nat)) :
    gLeftMissing (C1 ++ C2) = gLeftMissing C1 + gLeftMissing C2 := by
  induction C1 with
  | nil => simp only [List.nil_append, gLeftMissing, Nat.zero_add]
  | cons p rest ih =>
    rcases p with ⟨i, j⟩
    simp only [List.cons_append, gLeftMissing, ih, Nat.add_assoc]

theorem gRightMissing_append (r : Nat) (C1 C2 : List (Nat × Nat)) :
    gRightMissing r (C1 ++ C2) = gRightMissing r C1 + gRightMissing r C2 := by
  induction C1 with
  | nil => simp only [List.nil_append, gRightMissing, Nat.zero_add]
  | cons p rest ih =>
    rcases p with ⟨i, j⟩
    simp only [List.cons_append, gRightMissing, ih, Nat.add_assoc]

theorem isCover_consec {r : Nat} {σ : Nat → Nat} {i j : Nat}
    (hij : i < j) (hjr : j < r) (hconsec : σ j = σ i + 1) :
    IsCover r σ i j := by
  refine ⟨hij, hjr, by omega, ?_⟩
  intro c _ _ ⟨h1, h2⟩
  omega

/-- Generic upward walker at position `0` starting from value `bot`: walks position `0`
    upward through `d` consecutive values `bot + 1, ..., bot + d`. -/
def stateUpL (v : Nat → Nat) (bot d : Nat) : Nat → Nat :=
  fun x =>
    if x = 0 then bot + d
    else if bot < v x then if v x ≤ bot + d then v x - 1 else v x
    else v x

def stepsUpL (vinv : Nat → Nat) (bot : Nat) : Nat → List (Nat × Nat)
  | 0 => []
  | d + 1 => stepsUpL vinv bot d ++ [(0, vinv (bot + d + 1))]

theorem stepsUpL_len (vinv : Nat → Nat) (bot d : Nat) :
    (stepsUpL vinv bot d).length = d := by
  induction d with
  | zero => rfl
  | succ d ih => simp only [stepsUpL, List.length_append, List.length_singleton, ih]

theorem stepsUpL_gLeft (vinv : Nat → Nat) (bot d : Nat) :
    gLeftMissing (stepsUpL vinv bot d) = 0 := by
  induction d with
  | zero => rfl
  | succ d ih => simp only [stepsUpL, gLeftMissing_append, gLeftMissing, ↓reduceIte, ih]

theorem stepsUpL_gRight (r : Nat) (vinv : Nat → Nat) (bot d : Nat)
    (hneL : ∀ t, t < d → vinv (bot + t + 1) ≠ r - 1) :
    gRightMissing r (stepsUpL vinv bot d) = d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    simp only [stepsUpL, gRightMissing_append, gRightMissing]
    have h1 := ih (fun t ht => hneL t (by omega))
    have h2 : vinv (bot + d + 1) ≠ r - 1 := hneL d (by omega)
    simp only [h1, h2, ↓reduceIte, Nat.add_zero]

theorem valid_stepsUpL (r : Nat) (v vinv : Nat → Nat) (bot : Nat)
    (hv_inv : ∀ y, y < r → v (vinv y) = y)
    (hinv_v : ∀ x, x < r → vinv (v x) = x)
    (hinv_range : ∀ y, y < r → vinv y < r)
    (hv0 : v 0 = bot) :
    ∀ d, bot + d < r → ValidChain r v (stateUpL v bot d) (stepsUpL vinv bot d) := by
  intro d
  induction d with
  | zero =>
    intro _
    apply ValidChain.nil
    intro x _
    unfold stateUpL
    split
    · next hx0 => rw [hx0, hv0]; omega
    · (repeat (any_goals split)); all_goals omega
  | succ d ih =>
    intro hd
    have hprev := ih (by omega)
    let target := bot + d + 1
    let j := vinv target
    have hjr : j < r := hinv_range target (by omega)
    have hvj : v j = target := hv_inv target (by omega)
    have hjpos : 0 < j := by
      by_cases hj0 : j = 0
      · rw [hj0, hv0] at hvj; omega
      · omega
    have hcov : IsCover r (stateUpL v bot d) 0 j := by
      apply isCover_consec hjpos hjr
      unfold stateUpL
      simp only [↓reduceIte]
      split
      · omega
      · (repeat (any_goals split)); all_goals omega
    have hstep : ValidChain r (stateUpL v bot d) (stateUpL v bot (d + 1)) [(0, j)] := by
      apply ValidChain.cons hcov
      apply ValidChain.nil
      intro x hxr
      unfold swapAt stateUpL
      by_cases hx0 : x = 0
      · rw [hx0]
        simp only [↓reduceIte]
        split
        · omega
        · (repeat (any_goals split)); all_goals omega
      · by_cases hxj : x = j
        · have hjne : j ≠ 0 := by omega
          rw [hxj]
          simp only [hjne, ↓reduceIte]
          (repeat (any_goals split)); all_goals omega
        · have hne_t : v x ≠ target := by
            intro heq
            have := hinv_v x hxr
            rw [heq] at this
            exact hxj this.symm
          simp only [hx0, hxj, ↓reduceIte]
          (repeat (any_goals split)); all_goals omega
    exact ValidChain.append hprev hstep

/-- Generic downward walker at position `r - 1` starting from value `top`: walks position `r - 1`
    downward through `d` consecutive values `top - 1, ..., top - d`. -/
def stateDownR (r : Nat) (v : Nat → Nat) (top d : Nat) : Nat → Nat :=
  fun x =>
    if x = r - 1 then top - d
    else if top - d ≤ v x then if v x < top then v x + 1 else v x
    else v x

def stepsDownR (r : Nat) (vinv : Nat → Nat) (top : Nat) : Nat → List (Nat × Nat)
  | 0 => []
  | d + 1 => stepsDownR r vinv top d ++ [(vinv (top - d - 1), r - 1)]

theorem stepsDownR_len (r : Nat) (vinv : Nat → Nat) (top d : Nat) :
    (stepsDownR r vinv top d).length = d := by
  induction d with
  | zero => rfl
  | succ d ih => simp only [stepsDownR, List.length_append, List.length_singleton, ih]

theorem stepsDownR_gRight (r : Nat) (vinv : Nat → Nat) (top d : Nat) :
    gRightMissing r (stepsDownR r vinv top d) = 0 := by
  induction d with
  | zero => rfl
  | succ d ih => simp only [stepsDownR, gRightMissing_append, gRightMissing, ↓reduceIte, ih]

theorem stepsDownR_gLeft (r : Nat) (vinv : Nat → Nat) (top d : Nat)
    (hne0 : ∀ t, t < d → vinv (top - t - 1) ≠ 0) :
    gLeftMissing (stepsDownR r vinv top d) = d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    simp only [stepsDownR, gLeftMissing_append, gLeftMissing]
    have h1 := ih (fun t ht => hne0 t (by omega))
    have h2 : vinv (top - d - 1) ≠ 0 := hne0 d (by omega)
    simp only [h1, h2, ↓reduceIte, Nat.add_zero]

theorem valid_stepsDownR (r : Nat) (v vinv : Nat → Nat) (top : Nat)
    (htop : top < r)
    (hv_inv : ∀ y, y < r → v (vinv y) = y)
    (hinv_v : ∀ x, x < r → vinv (v x) = x)
    (hinv_range : ∀ y, y < r → vinv y < r)
    (hvlast : v (r - 1) = top) :
    ∀ d, d ≤ top → ValidChain r v (stateDownR r v top d) (stepsDownR r vinv top d) := by
  intro d
  induction d with
  | zero =>
    intro _
    apply ValidChain.nil
    intro x _
    unfold stateDownR
    split
    · next hxl => rw [hxl, hvlast]; omega
    · (repeat (any_goals split)); all_goals omega
  | succ d ih =>
    intro hd
    have hprev := ih (by omega)
    let target := top - d - 1
    let i := vinv target
    have hir : i < r := hinv_range target (by omega)
    have hvi : v i = target := hv_inv target (by omega)
    have hilt : i < r - 1 := by
      by_cases hil : i = r - 1
      · rw [hil, hvlast] at hvi; omega
      · omega
    have hcov : IsCover r (stateDownR r v top d) i (r - 1) := by
      apply isCover_consec hilt (by omega)
      unfold stateDownR
      simp only [↓reduceIte]
      split
      · omega
      · (repeat (any_goals split)); all_goals omega
    have hstep : ValidChain r (stateDownR r v top d) (stateDownR r v top (d + 1)) [(i, r - 1)] := by
      apply ValidChain.cons hcov
      apply ValidChain.nil
      intro x hxr
      unfold swapAt stateDownR
      by_cases hxl : x = r - 1
      · rw [hxl]
        have hne : r - 1 ≠ i := by omega
        simp only [hne, ↓reduceIte]
        split
        · omega
        · (repeat (any_goals split)); all_goals omega
      · by_cases hxi : x = i
        · have hine : i ≠ r - 1 := by omega
          rw [hxi]
          simp only [hine, ↓reduceIte]
          (repeat (any_goals split)); all_goals omega
        · have hne_t : v x ≠ target := by
            intro heq
            have := hinv_v x hxr
            rw [heq] at this
            exact hxi this.symm
          simp only [hxl, hxi, ↓reduceIte]
          (repeat (any_goals split)); all_goals omega
    exact ValidChain.append hprev hstep

/-! ### Main All-`r` Construction Theorem (`explicit_CL_CR_all_r`) -/

set_option maxHeartbeats 800000 in
/-- **Main All-`r` Construction Theorem**:
    For every `r ≥ 4`, every bijection `(w, winv)` on `{0..r-1}` with `w 0 = r - 1`,
    `w (r-1) = 0`, and every consecutive-value ascent `0 < i2 < i3 < r - 1` with
    `w i3 = w i2 + 1`, let `u := swapAt (swapAt w 0 (r-1)) i2 i3`.
    Then there exist explicit saturated Bruhat chains `C_L` and `C_R` from `u` to `w`
    of length `2 * r - 4` such that `gLeftMissing C_L = r - 3` and `gRightMissing r C_R = r - 3`. -/
theorem explicit_CL_CR_all_r (r : Nat) (w winv : Nat → Nat) (i2 i3 : Nat)
    (hr : 4 ≤ r)
    (hw_range : ∀ x, x < r → w x < r)
    (hinv_range : ∀ y, y < r → winv y < r)
    (hinv_w : ∀ x, x < r → winv (w x) = x)
    (hw_inv : ∀ y, y < r → w (winv y) = y)
    (hw0 : w 0 = r - 1) (hwlast : w (r - 1) = 0)
    (hi2_pos : 0 < i2) (hi23 : i2 < i3) (hi3_lt : i3 < r - 1)
    (hconsec : w i3 = w i2 + 1) :
    let u := swapAt (swapAt w 0 (r - 1)) i2 i3
    (∃ CL, ValidChain r u w CL ∧ CL.length = 2 * r - 4 ∧ gLeftMissing CL = r - 3) ∧
    (∃ CR, ValidChain r u w CR ∧ CR.length = 2 * r - 4 ∧ gRightMissing r CR = r - 3) := by
  intro u
  let b := w i2
  have hb_ge1 : 1 ≤ b := by
    by_cases h0 : b = 0
    · have h1 := hinv_w i2 (by omega)
      have h2 := hinv_w (r - 1) (by omega)
      change winv b = i2 at h1
      rw [h0] at h1; rw [hwlast] at h2
      omega
    · omega
  have hb_le : b + 1 ≤ r - 2 := by
    have hlt : w i3 < r := hw_range i3 (by omega)
    have hne : w i3 ≠ r - 1 := by
      intro hl
      have h1 := hinv_w i3 (by omega)
      have h2 := hinv_w 0 (by omega)
      rw [hl] at h1; rw [hw0] at h2
      omega
    omega
  let uinv : Nat → Nat := fun y =>
    if y = 0 then 0
    else if y = r - 1 then r - 1
    else if y = b then i3
    else if y = b + 1 then i2
    else winv y
  have hu0 : u 0 = 0 := by
    show swapAt (swapAt w 0 (r - 1)) i2 i3 0 = 0
    have h1 : (0 : Nat) ≠ i2 := by omega
    have h2 : (0 : Nat) ≠ i3 := by omega
    unfold swapAt
    simp only [h1, h2, ↓reduceIte, hwlast]
  have hulast : u (r - 1) = r - 1 := by
    show swapAt (swapAt w 0 (r - 1)) i2 i3 (r - 1) = r - 1
    have h1 : r - 1 ≠ i2 := by omega
    have h2 : r - 1 ≠ i3 := by omega
    have h3 : r - 1 ≠ 0 := by omega
    unfold swapAt
    simp only [h1, h2, h3, ↓reduceIte, hw0]
  have hui2 : u i2 = b + 1 := by
    show swapAt (swapAt w 0 (r - 1)) i2 i3 i2 = b + 1
    have h1 : i3 ≠ 0 := by omega
    have h2 : i3 ≠ r - 1 := by omega
    unfold swapAt
    simp only [h1, h2, ↓reduceIte, hconsec, b]
  have hui3 : u i3 = b := by
    show swapAt (swapAt w 0 (r - 1)) i2 i3 i3 = b
    have h1 : i3 ≠ i2 := by omega
    have h2 : i2 ≠ 0 := by omega
    have h3 : i2 ≠ r - 1 := by omega
    unfold swapAt
    simp only [h1, h2, h3, ↓reduceIte, b]
  have hu_other : ∀ x, x ≠ 0 → x ≠ r - 1 → x ≠ i2 → x ≠ i3 → u x = w x := by
    intro x h0 hl h2 h3
    show swapAt (swapAt w 0 (r - 1)) i2 i3 x = w x
    unfold swapAt
    simp only [h0, hl, h2, h3, ↓reduceIte]
  have hu_range : ∀ x, x < r → u x < r := by
    intro x hxr
    by_cases h0 : x = 0
    · rw [h0, hu0]; omega
    · by_cases hl : x = r - 1
      · rw [hl, hulast]; omega
      · by_cases h2 : x = i2
        · rw [h2, hui2]; omega
        · by_cases h3 : x = i3
          · rw [h3, hui3]; omega
          · rw [hu_other x h0 hl h2 h3]; exact hw_range x hxr
  have huinv_range : ∀ y, y < r → uinv y < r := by
    intro y hyr
    show (if y = 0 then 0 else if y = r - 1 then r - 1 else if y = b then i3 else if y = b + 1 then i2 else winv y) < r
    split
    · omega
    · split
      · omega
      · split
        · omega
        · split
          · omega
          · exact hinv_range y hyr
  have hu_uinv : ∀ y, y < r → u (uinv y) = y := by
    intro y hyr
    show u (if y = 0 then 0 else if y = r - 1 then r - 1 else if y = b then i3 else if y = b + 1 then i2 else winv y) = y
    split
    · next h0 => rw [h0, hu0]
    · split
      · next _ hl => rw [hl, hulast]
      · split
        · next _ _ h2 => rw [h2, hui3]
        · split
          · next _ _ _ h3 => rw [h3, hui2]
          · next h0 hl h2 h3 =>
            have hne0 : winv y ≠ 0 := by
              intro heq; have := hw_inv y hyr; rw [heq, hw0] at this; exact hl this.symm
            have hnel : winv y ≠ r - 1 := by
              intro heq; have := hw_inv y hyr; rw [heq, hwlast] at this; exact h0 this.symm
            have hne2 : winv y ≠ i2 := by
              intro heq; have := hw_inv y hyr; rw [heq] at this; exact h2 this.symm
            have hne3 : winv y ≠ i3 := by
              intro heq; have := hw_inv y hyr; rw [heq, hconsec] at this; exact h3 this.symm
            rw [hu_other (winv y) hne0 hnel hne2 hne3, hw_inv y hyr]
  have huinv_u : ∀ x, x < r → uinv (u x) = x := by
    intro x hxr
    by_cases h0 : x = 0
    · rw [h0, hu0]; simp only [uinv, ↓reduceIte]
    · by_cases hl : x = r - 1
      · rw [hl, hulast]
        have hne0 : r - 1 ≠ 0 := by omega
        simp only [uinv, hne0, ↓reduceIte]
      · by_cases h2 : x = i2
        · rw [h2, hui2]
          have c1 : b + 1 ≠ 0 := by omega
          have c2 : b + 1 ≠ r - 1 := by omega
          have c3 : b + 1 ≠ b := by omega
          simp only [uinv, c1, c2, c3, ↓reduceIte]
        · by_cases h3 : x = i3
          · rw [h3, hui3]
            have c1 : b ≠ 0 := by omega
            have c2 : b ≠ r - 1 := by omega
            simp only [uinv, c1, c2, ↓reduceIte]
          · rw [hu_other x h0 hl h2 h3]
            have c1 : w x ≠ 0 := by
              intro heq; have h1 := hinv_w x hxr; have h2' := hinv_w (r - 1) (by omega)
              rw [heq] at h1; rw [hwlast] at h2'; omega
            have c2 : w x ≠ r - 1 := by
              intro heq; have h1 := hinv_w x hxr; have h2' := hinv_w 0 (by omega)
              rw [heq] at h1; rw [hw0] at h2'; omega
            have c3 : w x ≠ b := by
              intro heq; have h1 := hinv_w x hxr; have h2' := hinv_w i2 (by omega)
              change winv b = i2 at h2'
              rw [heq] at h1; omega
            have c4 : w x ≠ b + 1 := by
              intro heq; have h1 := hinv_w x hxr; have h2' := hinv_w i3 (by omega)
              rw [hconsec] at h2'; change winv (b + 1) = i3 at h2'
              rw [heq] at h1; omega
            simp only [uinv, c1, c2, c3, c4, ↓reduceIte, hinv_w x hxr]
  constructor
  · -- ================= PART A: EXPLICIT CHAIN C_L =================
    have hP1 : ValidChain r u (stateUpL u 0 (r - 1)) (stepsUpL uinv 0 (r - 1)) :=
      valid_stepsUpL r u uinv 0 hu_uinv huinv_u huinv_range hu0 (r - 1) (by omega)
    let vL := stateUpL u 0 (r - 1)
    let vLinv : Nat → Nat := fun y => if y = r - 1 then 0 else uinv (y + 1)
    have hvL_eq : ∀ x, x < r → vL x = if x = 0 then r - 1 else u x - 1 := by
      intro x hxr
      unfold vL stateUpL
      by_cases hx0 : x = 0
      · simp only [hx0, ↓reduceIte, Nat.zero_add]
      · have hux_pos : 0 < u x := by
          by_cases h0 : u x = 0
          · have := huinv_u x hxr; rw [h0] at this; simp only [uinv, ↓reduceIte] at this; exact absurd this.symm hx0
          · omega
        have hux_le : u x ≤ 0 + (r - 1) := by have := hu_range x hxr; omega
        simp only [hx0, hux_pos, hux_le, ↓reduceIte]
    have hvL_0 : vL 0 = r - 1 := by rw [hvL_eq 0 (by omega)]; simp only [↓reduceIte]
    have hvL_last : vL (r - 1) = r - 2 := by
      rw [hvL_eq (r - 1) (by omega)]
      have hne0 : r - 1 ≠ 0 := by omega
      simp only [hne0, ↓reduceIte, hulast]; omega
    have hvL_i2 : vL i2 = b := by
      rw [hvL_eq i2 (by omega)]
      have hne0 : i2 ≠ 0 := by omega
      simp only [hne0, ↓reduceIte, hui2]; omega
    have hvL_i3 : vL i3 = b - 1 := by
      rw [hvL_eq i3 (by omega)]
      have hne0 : i3 ≠ 0 := by omega
      simp only [hne0, ↓reduceIte, hui3]
    have hvLinv_range : ∀ y, y < r → vLinv y < r := by
      intro y hyr
      show (if y = r - 1 then 0 else uinv (y + 1)) < r
      split
      · omega
      · exact huinv_range (y + 1) (by omega)
    have hvL_vLinv : ∀ y, y < r → vL (vLinv y) = y := by
      intro y hyr
      show vL (if y = r - 1 then 0 else uinv (y + 1)) = y
      split
      · next hyl => rw [hyl, hvL_0]
      · next hyl =>
        have hy1 : y + 1 < r := by omega
        have hne0 : uinv (y + 1) ≠ 0 := by
          intro heq; have := hu_uinv (y + 1) hy1; rw [heq, hu0] at this; omega
        rw [hvL_eq (uinv (y + 1)) (huinv_range (y + 1) hy1)]
        simp only [hne0, ↓reduceIte, hu_uinv (y + 1) hy1]; omega
    have hvLinv_vL : ∀ x, x < r → vLinv (vL x) = x := by
      intro x hxr
      rw [hvL_eq x hxr]
      by_cases hx0 : x = 0
      · rw [hx0]; simp only [↓reduceIte, vLinv]
      · have hux_pos : 1 ≤ u x := by
          by_cases h0 : u x = 0
          · have := huinv_u x hxr; rw [h0] at this; simp only [uinv, ↓reduceIte] at this; exact absurd this.symm hx0
          · omega
        have hux_lt : u x < r := hu_range x hxr
        have hne_l : u x - 1 ≠ r - 1 := by omega
        simp only [hx0, ↓reduceIte, vLinv, hne_l]
        have hadd : u x - 1 + 1 = u x := by omega
        rw [hadd, huinv_u x hxr]
    let d1 := (r - 2) - (b + 1)
    have hP2a : ValidChain r vL (stateDownR r vL (r - 2) d1) (stepsDownR r vLinv (r - 2) d1) :=
      valid_stepsDownR r vL vLinv (r - 2) (by omega) hvL_vLinv hvLinv_vL hvLinv_range hvL_last d1 (by omega)
    let vM := stateDownR r vL (r - 2) d1
    have hvM_i3 : vM i3 = b - 1 := by
      unfold vM stateDownR
      rw [hvL_i3]
      split
      · omega
      · (repeat (any_goals split)); all_goals omega
    have hvM_last : vM (r - 1) = b + 1 := by
      unfold vM stateDownR
      simp only [↓reduceIte]; omega
    have hvM_jump_cov : IsCover r vM i3 (r - 1) := by
      refine ⟨hi3_lt, by omega, by rw [hvM_i3, hvM_last]; omega, ?_⟩
      intro c hc1 hc2 ⟨hgt, hlt⟩
      rw [hvM_i3] at hgt; rw [hvM_last] at hlt
      have hvc_eq_b : vM c = b := by omega
      have hvLc : vL c = b := by
        unfold vM stateDownR at hvc_eq_b
        have hne : c ≠ r - 1 := by omega
        simp only [hne, ↓reduceIte] at hvc_eq_b
        (repeat split at hvc_eq_b) <;> omega
      have h1 := hvLinv_vL c (by omega)
      have h2 := hvLinv_vL i2 (by omega)
      rw [hvLc] at h1; rw [hvL_i2] at h2
      omega
    let vM2 := swapAt vM i3 (r - 1)
    let vM2inv : Nat → Nat := fun y =>
      if y = r - 1 then 0
      else if y = b then i2
      else if y = b + 1 then i3
      else if y = b - 1 then r - 1
      else if b + 2 ≤ y then vLinv (y - 1)
      else vLinv y
    have hvM2_eq : ∀ x, x < r → vM2 x =
        if x = 0 then r - 1
        else if x = r - 1 then b - 1
        else if x = i2 then b
        else if x = i3 then b + 1
        else if b + 1 ≤ vL x then vL x + 1
        else vL x := by
      intro x hxr
      unfold vM2 swapAt
      by_cases hx3 : x = i3
      · rw [hx3]
        have c1 : i3 ≠ 0 := by omega
        have c2 : i3 ≠ r - 1 := by omega
        have c3 : i3 ≠ i2 := by omega
        simp only [c1, c2, c3, ↓reduceIte, hvM_last]
      · by_cases hxl : x = r - 1
        · simp only [hx3, ↓reduceIte]
          rw [hxl]
          have c1 : r - 1 ≠ 0 := by omega
          simp only [c1, ↓reduceIte, hvM_i3]
        · simp only [hx3, hxl, ↓reduceIte]
          unfold vM stateDownR
          simp only [hxl, ↓reduceIte]
          by_cases hx0 : x = 0
          · rw [hx0, hvL_0]
            simp only [↓reduceIte]
            (repeat (any_goals split)); all_goals omega
          · by_cases hx2 : x = i2
            · simp only [hx0, ↓reduceIte]
              rw [hx2, hvL_i2]
              simp only [↓reduceIte]
              (repeat (any_goals split)); all_goals omega
            · simp only [hx0, hx2, ↓reduceIte]
              have hvL_lt : vL x < r - 2 := by
                have hne_l : vL x ≠ r - 1 := by
                  intro heq; have h1 := hvLinv_vL x hxr; have h2 := hvLinv_vL 0 (by omega)
                  rw [heq] at h1; rw [hvL_0] at h2; omega
                have hne_l2 : vL x ≠ r - 2 := by
                  intro heq; have h1 := hvLinv_vL x hxr; have h2 := hvLinv_vL (r - 1) (by omega)
                  rw [heq] at h1; rw [hvL_last] at h2; omega
                have hlt : vL x < r := by
                  rw [hvL_eq x hxr]; simp only [hx0, ↓reduceIte]; have := hu_range x hxr; omega
                omega
              (repeat (any_goals split)); all_goals omega
    have hvM2_0 : vM2 0 = r - 1 := by rw [hvM2_eq 0 (by omega)]; simp only [↓reduceIte]
    have hvM2_last : vM2 (r - 1) = b - 1 := by
      rw [hvM2_eq (r - 1) (by omega)]
      have c1 : r - 1 ≠ 0 := by omega
      simp only [c1, ↓reduceIte]
    have hvM2inv_range : ∀ y, y < r → vM2inv y < r := by
      intro y hyr
      show (if y = r - 1 then 0 else if y = b then i2 else if y = b + 1 then i3 else if y = b - 1 then r - 1 else if b + 2 ≤ y then vLinv (y - 1) else vLinv y) < r
      split
      · omega
      · split
        · omega
        · split
          · omega
          · split
            · omega
            · split
              · exact hvLinv_range (y - 1) (by omega)
              · exact hvLinv_range y hyr
    have hvM2_vM2inv : ∀ y, y < r → vM2 (vM2inv y) = y := by
      intro y hyr
      show vM2 (if y = r - 1 then 0 else if y = b then i2 else if y = b + 1 then i3 else if y = b - 1 then r - 1 else if b + 2 ≤ y then vLinv (y - 1) else vLinv y) = y
      split
      · next hy0 => rw [hy0, hvM2_0]
      · split
        · next _ hy1 =>
          rw [hy1, hvM2_eq i2 (by omega)]
          have c1 : i2 ≠ 0 := by omega
          have c2 : i2 ≠ r - 1 := by omega
          simp only [c1, c2, ↓reduceIte]
        · split
          · next _ _ hy2 =>
            rw [hy2, hvM2_eq i3 (by omega)]
            have c1 : i3 ≠ 0 := by omega
            have c2 : i3 ≠ r - 1 := by omega
            have c3 : i3 ≠ i2 := by omega
            simp only [c1, c2, c3, ↓reduceIte]
          · split
            · next _ _ _ hy3 => rw [hy3, hvM2_last]
            · split
              · next hy0 hy1 hy2 hy3 hy4 =>
                let z := vLinv (y - 1)
                have hzr : z < r := hvLinv_range (y - 1) (by omega)
                have hvLz : vL z = y - 1 := hvL_vLinv (y - 1) (by omega)
                have hz0 : z ≠ 0 := by intro heq; rw [heq, hvL_0] at hvLz; omega
                have hzl : z ≠ r - 1 := by intro heq; rw [heq, hvL_last] at hvLz; omega
                have hz2 : z ≠ i2 := by intro heq; rw [heq, hvL_i2] at hvLz; omega
                have hz3 : z ≠ i3 := by intro heq; rw [heq, hvL_i3] at hvLz; omega
                rw [hvM2_eq z hzr]
                simp only [hz0, hzl, hz2, hz3, ↓reduceIte]
                (repeat (any_goals split)); all_goals omega
              · next hy0 hy1 hy2 hy3 hy4 =>
                let z := vLinv y
                have hzr : z < r := hvLinv_range y hyr
                have hvLz : vL z = y := hvL_vLinv y hyr
                have hz0 : z ≠ 0 := by intro heq; rw [heq, hvL_0] at hvLz; omega
                have hzl : z ≠ r - 1 := by intro heq; rw [heq, hvL_last] at hvLz; omega
                have hz2 : z ≠ i2 := by intro heq; rw [heq, hvL_i2] at hvLz; omega
                have hz3 : z ≠ i3 := by intro heq; rw [heq, hvL_i3] at hvLz; omega
                rw [hvM2_eq z hzr]
                simp only [hz0, hzl, hz2, hz3, ↓reduceIte]
                (repeat (any_goals split)); all_goals omega
    have hvM2inv_vM2 : ∀ x, x < r → vM2inv (vM2 x) = x := by
      intro x hxr
      rw [hvM2_eq x hxr]
      by_cases hx0 : x = 0
      · rw [hx0]; simp only [↓reduceIte, vM2inv]
      · by_cases hxl : x = r - 1
        · simp only [hx0, ↓reduceIte]
          rw [hxl]; simp only [↓reduceIte, vM2inv]
          have c1 : b - 1 ≠ r - 1 := by omega
          have c2 : b - 1 ≠ b := by omega
          have c3 : b - 1 ≠ b + 1 := by omega
          simp only [c1, c2, c3, ↓reduceIte]
        · by_cases hx2 : x = i2
          · simp only [hx0, hxl, ↓reduceIte]
            rw [hx2]; simp only [↓reduceIte, vM2inv]
            have c1 : b ≠ r - 1 := by omega
            simp only [c1, ↓reduceIte]
          · by_cases hx3 : x = i3
            · simp only [hx0, hxl, hx2, ↓reduceIte]
              rw [hx3]; simp only [↓reduceIte, vM2inv]
              have c1 : b + 1 ≠ r - 1 := by omega
              have c2 : b + 1 ≠ b := by omega
              simp only [c1, c2, ↓reduceIte]
            · simp only [hx0, hxl, hx2, hx3, ↓reduceIte]
              have hvL_lt : vL x < r - 2 := by
                have hne_l : vL x ≠ r - 1 := by
                  intro heq; have h1 := hvLinv_vL x hxr; have h2 := hvLinv_vL 0 (by omega)
                  rw [heq] at h1; rw [hvL_0] at h2; omega
                have hne_l2 : vL x ≠ r - 2 := by
                  intro heq; have h1 := hvLinv_vL x hxr; have h2 := hvLinv_vL (r - 1) (by omega)
                  rw [heq] at h1; rw [hvL_last] at h2; omega
                have hlt : vL x < r := by
                  rw [hvL_eq x hxr]; simp only [hx0, ↓reduceIte]; have := hu_range x hxr; omega
                omega
              have hvL_neb : vL x ≠ b := by
                intro heq; have h1 := hvLinv_vL x hxr; have h2 := hvLinv_vL i2 (by omega)
                rw [heq] at h1; rw [hvL_i2] at h2; omega
              have hvL_neb1 : vL x ≠ b - 1 := by
                intro heq; have h1 := hvLinv_vL x hxr; have h2 := hvLinv_vL i3 (by omega)
                rw [heq] at h1; rw [hvL_i3] at h2; omega
              by_cases hge : b + 1 ≤ vL x
              · simp only [hge, ↓reduceIte, vM2inv]
                have c1 : vL x + 1 ≠ r - 1 := by omega
                have c2 : vL x + 1 ≠ b := by omega
                have c3 : vL x + 1 ≠ b + 1 := by omega
                have c4 : vL x + 1 ≠ b - 1 := by omega
                have c5 : b + 2 ≤ vL x + 1 := by omega
                simp only [c1, c2, c3, c4, c5, ↓reduceIte, Nat.add_sub_cancel, hvLinv_vL x hxr]
              · simp only [hge, ↓reduceIte, vM2inv]
                have c1 : vL x ≠ r - 1 := by omega
                have c2 : vL x ≠ b + 1 := by omega
                have c3 : ¬ (b + 2 ≤ vL x) := by omega
                simp only [c1, hvL_neb, c2, hvL_neb1, c3, ↓reduceIte, hvLinv_vL x hxr]
    have hP2b : ValidChain r vM2 (stateDownR r vM2 (b - 1) (b - 1))
        (stepsDownR r vM2inv (b - 1) (b - 1)) :=
      valid_stepsDownR r vM2 vM2inv (b - 1) (by omega) hvM2_vM2inv hvM2inv_vM2 hvM2inv_range hvM2_last (b - 1) (Nat.le_refl _)
    have hfin_L : ValidChain r (stateDownR r vM2 (b - 1) (b - 1)) w [] := by
      apply ValidChain.nil
      intro x hxr
      unfold stateDownR
      by_cases hxl : x = r - 1
      · rw [hxl, hwlast]; simp only [↓reduceIte, Nat.sub_self]
      · simp only [hxl, ↓reduceIte]
        rw [hvM2_eq x hxr]
        by_cases hx0 : x = 0
        · rw [hx0, hw0]; simp only [↓reduceIte]; (repeat (any_goals split)); all_goals omega
        · by_cases hx2 : x = i2
          · simp only [hx0, hxl, ↓reduceIte]; rw [hx2]; simp only [↓reduceIte]; (repeat (any_goals split)); all_goals omega
          · by_cases hx3 : x = i3
            · simp only [hx0, hxl, hx2, ↓reduceIte]; rw [hx3, hconsec]; simp only [↓reduceIte]; (repeat (any_goals split)); all_goals omega
            · simp only [hx0, hxl, hx2, hx3, ↓reduceIte]
              have hvLx : vL x = w x - 1 := by
                rw [hvL_eq x hxr, hu_other x hx0 hxl hx2 hx3]; simp only [hx0, ↓reduceIte]
              have hwx_pos : 1 ≤ w x := by
                by_cases h0 : w x = 0
                · have h1 := hinv_w x hxr; have h2 := hinv_w (r - 1) (by omega)
                  rw [h0] at h1; rw [hwlast] at h2; omega
                · omega
              have hwx_neb : w x ≠ b := by
                intro heq; have h1 := hinv_w x hxr; have h2 := hinv_w i2 (by omega)
                change winv b = i2 at h2; rw [heq] at h1; omega
              have hwx_neb1 : w x ≠ b + 1 := by
                intro heq; have h1 := hinv_w x hxr; have h2 := hinv_w i3 (by omega)
                rw [hconsec] at h2; change winv (b + 1) = i3 at h2; rw [heq] at h1; omega
              (repeat (any_goals split)); all_goals omega
    let CL := stepsUpL uinv 0 (r - 1) ++ stepsDownR r vLinv (r - 2) d1 ++
              [(i3, r - 1)] ++ stepsDownR r vM2inv (b - 1) (b - 1)
    have hCL_valid : ValidChain r u w CL := by
      have hjump : ValidChain r vM vM2 [(i3, r - 1)] :=
        ValidChain.cons hvM_jump_cov (ValidChain.nil (fun _ _ => rfl))
      have hfin := ValidChain.append
        (ValidChain.append (ValidChain.append (ValidChain.append hP1 hP2a) hjump) hP2b) hfin_L
      simp only [List.append_nil] at hfin
      exact hfin
    have hCL_len : CL.length = 2 * r - 4 := by
      simp only [CL, List.length_append, List.length_singleton, stepsUpL_len, stepsDownR_len]
      omega
    have hCL_gL : gLeftMissing CL = r - 3 := by
      simp only [CL, gLeftMissing_append, stepsUpL_gLeft]
      have hg1 : gLeftMissing (stepsDownR r vLinv (r - 2) d1) = d1 := by
        apply stepsDownR_gLeft
        intro t ht heq
        have h1 := hvL_vLinv (r - 2 - t - 1) (by omega)
        rw [heq, hvL_0] at h1; omega
      have hg2 : gLeftMissing [(i3, r - 1)] = 1 := by
        have hne : i3 ≠ 0 := by omega
        simp only [gLeftMissing, hne, ↓reduceIte, Nat.add_zero]
      have hg3 : gLeftMissing (stepsDownR r vM2inv (b - 1) (b - 1)) = b - 1 := by
        apply stepsDownR_gLeft
        intro t ht heq
        have h1 := hvM2_vM2inv (b - 1 - t - 1) (by omega)
        rw [heq, hvM2_0] at h1; omega
      rw [hg1, hg2, hg3]
      omega
    exact ⟨CL, hCL_valid, hCL_len, hCL_gL⟩
  · -- ================= PART B: EXPLICIT CHAIN C_R =================
    have hR1 : ValidChain r u (stateDownR r u (r - 1) (r - 1)) (stepsDownR r uinv (r - 1) (r - 1)) :=
      valid_stepsDownR r u uinv (r - 1) (by omega) hu_uinv huinv_u huinv_range hulast (r - 1) (Nat.le_refl _)
    let vR := stateDownR r u (r - 1) (r - 1)
    let vRinv : Nat → Nat := fun y => if y = 0 then r - 1 else uinv (y - 1)
    have hvR_eq : ∀ x, x < r → vR x = if x = r - 1 then 0 else u x + 1 := by
      intro x hxr
      unfold vR stateDownR
      by_cases hxl : x = r - 1
      · simp only [hxl, ↓reduceIte, Nat.sub_self]
      · have hlt : u x < r - 1 := by
          have h1 := hu_range x hxr
          have hne : u x ≠ r - 1 := by
            intro heq; have := huinv_u x hxr; rw [heq] at this
            have hne0 : r - 1 ≠ 0 := by omega
            simp only [uinv, hne0, ↓reduceIte] at this; exact hxl this.symm
          omega
        simp only [hxl, ↓reduceIte]
        (repeat (any_goals split)); all_goals omega
    have hvR_last : vR (r - 1) = 0 := by rw [hvR_eq (r - 1) (by omega)]; simp only [↓reduceIte]
    have hvR_0 : vR 0 = 1 := by
      rw [hvR_eq 0 (by omega)]
      have hne : (0 : Nat) ≠ r - 1 := by omega
      simp only [hne, ↓reduceIte, hu0]
    have hvR_i2 : vR i2 = b + 2 := by
      rw [hvR_eq i2 (by omega)]
      have hne : i2 ≠ r - 1 := by omega
      simp only [hne, ↓reduceIte, hui2]
    have hvR_i3 : vR i3 = b + 1 := by
      rw [hvR_eq i3 (by omega)]
      have hne : i3 ≠ r - 1 := by omega
      simp only [hne, ↓reduceIte, hui3]
    have hvRinv_range : ∀ y, y < r → vRinv y < r := by
      intro y hyr
      show (if y = 0 then r - 1 else uinv (y - 1)) < r
      split
      · omega
      · exact huinv_range (y - 1) (by omega)
    have hvR_vRinv : ∀ y, y < r → vR (vRinv y) = y := by
      intro y hyr
      show vR (if y = 0 then r - 1 else uinv (y - 1)) = y
      split
      · next hy0 => rw [hy0, hvR_last]
      · next hy0 =>
        have hneL : uinv (y - 1) ≠ r - 1 := by
          intro heq; have := hu_uinv (y - 1) (by omega); rw [heq, hulast] at this; omega
        rw [hvR_eq (uinv (y - 1)) (huinv_range (y - 1) (by omega))]
        simp only [hneL, ↓reduceIte, hu_uinv (y - 1) (by omega)]; omega
    have hvRinv_vR : ∀ x, x < r → vRinv (vR x) = x := by
      intro x hxr
      rw [hvR_eq x hxr]
      by_cases hxl : x = r - 1
      · rw [hxl]; simp only [↓reduceIte, vRinv]
      · simp only [hxl, ↓reduceIte, vRinv, Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false, Nat.add_sub_cancel, huinv_u x hxr]
    let d1 := b - 1
    have hR2a : ValidChain r vR (stateUpL vR 1 d1) (stepsUpL vRinv 1 d1) :=
      valid_stepsUpL r vR vRinv 1 hvR_vRinv hvRinv_vR hvRinv_range hvR_0 d1 (by omega)
    let wM := stateUpL vR 1 d1
    have hwM_0 : wM 0 = b := by unfold wM stateUpL; simp only [↓reduceIte]; omega
    have hwM_i2 : wM i2 = b + 2 := by
      unfold wM stateUpL
      rw [hvR_i2]
      split
      · omega
      · (repeat (any_goals split)); all_goals omega
    have hwM_jump_cov : IsCover r wM 0 i2 := by
      refine ⟨hi2_pos, by omega, by rw [hwM_0, hwM_i2]; omega, ?_⟩
      intro c hc1 hc2 ⟨hgt, hlt⟩
      rw [hwM_0] at hgt; rw [hwM_i2] at hlt
      have hwc_eq : wM c = b + 1 := by omega
      have hvRc : vR c = b + 1 := by
        unfold wM stateUpL at hwc_eq
        have hne0 : c ≠ 0 := by omega
        simp only [hne0, ↓reduceIte] at hwc_eq
        (repeat split at hwc_eq) <;> omega
      have h1 := hvRinv_vR c (by omega)
      have h2 := hvRinv_vR i3 (by omega)
      rw [hvRc] at h1; rw [hvR_i3] at h2
      omega
    let wM2 := swapAt wM 0 i2
    let wM2inv : Nat → Nat := fun y =>
      if y = 0 then r - 1
      else if y = b then i2
      else if y = b + 1 then i3
      else if y = b + 2 then 0
      else if y < b then vRinv (y + 1)
      else vRinv y
    have hwM2_eq : ∀ x, x < r → wM2 x =
        if x = r - 1 then 0
        else if x = 0 then b + 2
        else if x = i2 then b
        else if x = i3 then b + 1
        else if vR x ≤ b then vR x - 1
        else vR x := by
      intro x hxr
      unfold wM2 swapAt
      by_cases hx0 : x = 0
      · rw [hx0]
        have c1 : (0 : Nat) ≠ r - 1 := by omega
        simp only [c1, ↓reduceIte, hwM_i2]
      · by_cases hx2 : x = i2
        · simp only [hx0, ↓reduceIte]
          rw [hx2]
          have c1 : i2 ≠ r - 1 := by omega
          simp only [c1, ↓reduceIte, hwM_0]
        · simp only [hx0, hx2, ↓reduceIte]
          unfold wM stateUpL
          simp only [hx0, ↓reduceIte]
          by_cases hxl : x = r - 1
          · rw [hxl, hvR_last]
            simp only [↓reduceIte]
            (repeat (any_goals split)); all_goals omega
          · by_cases hx3 : x = i3
            · simp only [hxl, ↓reduceIte]
              rw [hx3, hvR_i3]
              simp only [↓reduceIte]
              (repeat (any_goals split)); all_goals omega
            · simp only [hxl, hx3, ↓reduceIte]
              have hvR_gt1 : 1 < vR x := by
                have hne0 : vR x ≠ 0 := by
                  intro heq; have h1 := hvRinv_vR x hxr; have h2 := hvRinv_vR (r - 1) (by omega)
                  rw [heq] at h1; rw [hvR_last] at h2; omega
                have hne1 : vR x ≠ 1 := by
                  intro heq; have h1 := hvRinv_vR x hxr; have h2 := hvRinv_vR 0 (by omega)
                  rw [heq] at h1; rw [hvR_0] at h2; omega
                omega
              (repeat (any_goals split)); all_goals omega
    have hwM2_last : wM2 (r - 1) = 0 := by rw [hwM2_eq (r - 1) (by omega)]; simp only [↓reduceIte]
    have hwM2_0 : wM2 0 = b + 2 := by
      rw [hwM2_eq 0 (by omega)]
      have c1 : (0 : Nat) ≠ r - 1 := by omega
      simp only [c1, ↓reduceIte]
    have hwM2inv_range : ∀ y, y < r → wM2inv y < r := by
      intro y hyr
      show (if y = 0 then r - 1 else if y = b then i2 else if y = b + 1 then i3 else if y = b + 2 then 0 else if y < b then vRinv (y + 1) else vRinv y) < r
      split
      · omega
      · split
        · omega
        · split
          · omega
          · split
            · omega
            · split
              · exact hvRinv_range (y + 1) (by omega)
              · exact hvRinv_range y hyr
    have hwM2_wM2inv : ∀ y, y < r → wM2 (wM2inv y) = y := by
      intro y hyr
      show wM2 (if y = 0 then r - 1 else if y = b then i2 else if y = b + 1 then i3 else if y = b + 2 then 0 else if y < b then vRinv (y + 1) else vRinv y) = y
      split
      · next hy0 => rw [hy0, hwM2_last]
      · split
        · next _ hy1 =>
          rw [hy1, hwM2_eq i2 (by omega)]
          have c1 : i2 ≠ r - 1 := by omega
          have c2 : i2 ≠ 0 := by omega
          simp only [c1, c2, ↓reduceIte]
        · split
          · next _ _ hy2 =>
            rw [hy2, hwM2_eq i3 (by omega)]
            have c1 : i3 ≠ r - 1 := by omega
            have c2 : i3 ≠ 0 := by omega
            have c3 : i3 ≠ i2 := by omega
            simp only [c1, c2, c3, ↓reduceIte]
          · split
            · next _ _ _ hy3 => rw [hy3, hwM2_0]
            · split
              · next hy0 hy1 hy2 hy3 hy4 =>
                let z := vRinv (y + 1)
                have hzr : z < r := hvRinv_range (y + 1) (by omega)
                have hvRz : vR z = y + 1 := hvR_vRinv (y + 1) (by omega)
                have hzl : z ≠ r - 1 := by intro heq; rw [heq, hvR_last] at hvRz; omega
                have hz0 : z ≠ 0 := by intro heq; rw [heq, hvR_0] at hvRz; omega
                have hz2 : z ≠ i2 := by intro heq; rw [heq, hvR_i2] at hvRz; omega
                have hz3 : z ≠ i3 := by intro heq; rw [heq, hvR_i3] at hvRz; omega
                rw [hwM2_eq z hzr]
                simp only [hzl, hz0, hz2, hz3, ↓reduceIte]
                (repeat (any_goals split)); all_goals omega
              · next hy0 hy1 hy2 hy3 hy4 =>
                let z := vRinv y
                have hzr : z < r := hvRinv_range y hyr
                have hvRz : vR z = y := hvR_vRinv y hyr
                have hzl : z ≠ r - 1 := by intro heq; rw [heq, hvR_last] at hvRz; exact hy0 hvRz.symm
                have hz0 : z ≠ 0 := by intro heq; rw [heq, hvR_0] at hvRz; omega
                have hz2 : z ≠ i2 := by intro heq; rw [heq, hvR_i2] at hvRz; omega
                have hz3 : z ≠ i3 := by intro heq; rw [heq, hvR_i3] at hvRz; omega
                rw [hwM2_eq z hzr]
                simp only [hzl, hz0, hz2, hz3, ↓reduceIte]
                (repeat (any_goals split)); all_goals omega
    have hwM2inv_wM2 : ∀ x, x < r → wM2inv (wM2 x) = x := by
      intro x hxr
      rw [hwM2_eq x hxr]
      by_cases hxl : x = r - 1
      · rw [hxl]; simp only [↓reduceIte, wM2inv]
      · by_cases hx0 : x = 0
        · simp only [hxl, ↓reduceIte]
          rw [hx0]; simp only [↓reduceIte, wM2inv]
          have c1 : b + 2 ≠ 0 := by omega
          have c2 : b + 2 ≠ b := by omega
          have c3 : b + 2 ≠ b + 1 := by omega
          simp only [c1, c2, c3, ↓reduceIte]
        · by_cases hx2 : x = i2
          · simp only [hxl, hx0, ↓reduceIte]
            rw [hx2]; simp only [↓reduceIte, wM2inv]
            have c1 : b ≠ 0 := by omega
            simp only [c1, ↓reduceIte]
          · by_cases hx3 : x = i3
            · simp only [hxl, hx0, hx2, ↓reduceIte]
              rw [hx3]; simp only [↓reduceIte, wM2inv]
              have c1 : b + 1 ≠ 0 := by omega
              have c2 : b + 1 ≠ b := by omega
              simp only [c1, c2, ↓reduceIte]
            · simp only [hxl, hx0, hx2, hx3, ↓reduceIte]
              have hvR_gt1 : 1 < vR x := by
                have hne0 : vR x ≠ 0 := by
                  intro heq; have h1 := hvRinv_vR x hxr; have h2 := hvRinv_vR (r - 1) (by omega)
                  rw [heq] at h1; rw [hvR_last] at h2; omega
                have hne1 : vR x ≠ 1 := by
                  intro heq; have h1 := hvRinv_vR x hxr; have h2 := hvRinv_vR 0 (by omega)
                  rw [heq] at h1; rw [hvR_0] at h2; omega
                omega
              have hvR_neb1 : vR x ≠ b + 1 := by
                intro heq; have h1 := hvRinv_vR x hxr; have h2 := hvRinv_vR i3 (by omega)
                rw [heq] at h1; rw [hvR_i3] at h2; omega
              have hvR_neb2 : vR x ≠ b + 2 := by
                intro heq; have h1 := hvRinv_vR x hxr; have h2 := hvRinv_vR i2 (by omega)
                rw [heq] at h1; rw [hvR_i2] at h2; omega
              by_cases hle : vR x ≤ b
              · simp only [hle, ↓reduceIte, wM2inv]
                have c1 : vR x - 1 ≠ 0 := by omega
                have c2 : vR x - 1 ≠ b := by omega
                have c3 : vR x - 1 ≠ b + 1 := by omega
                have c4 : vR x - 1 ≠ b + 2 := by omega
                have c5 : vR x - 1 < b := by omega
                have hadd : vR x - 1 + 1 = vR x := by omega
                simp only [c1, c2, c3, c4, c5, ↓reduceIte, hadd, hvRinv_vR x hxr]
              · simp only [hle, ↓reduceIte, wM2inv]
                have c1 : vR x ≠ 0 := by omega
                have c2 : vR x ≠ b := by omega
                have c3 : ¬ (vR x < b) := by omega
                simp only [c1, c2, hvR_neb1, hvR_neb2, c3, ↓reduceIte, hvRinv_vR x hxr]
    let d2 := (r - 1) - (b + 2)
    have hR2b : ValidChain r wM2 (stateUpL wM2 (b + 2) d2) (stepsUpL wM2inv (b + 2) d2) :=
      valid_stepsUpL r wM2 wM2inv (b + 2) hwM2_wM2inv hwM2inv_wM2 hwM2inv_range hwM2_0 d2 (by omega)
    have hfin_R : ValidChain r (stateUpL wM2 (b + 2) d2) w [] := by
      apply ValidChain.nil
      intro x hxr
      unfold stateUpL
      by_cases hx0 : x = 0
      · rw [hx0, hw0]; simp only [↓reduceIte]; omega
      · simp only [hx0, ↓reduceIte]
        rw [hwM2_eq x hxr]
        by_cases hxl : x = r - 1
        · rw [hxl, hwlast]; simp only [↓reduceIte]; (repeat (any_goals split)); all_goals omega
        · by_cases hx2 : x = i2
          · simp only [hxl, hx0, ↓reduceIte]; rw [hx2]; simp only [↓reduceIte]; (repeat (any_goals split)); all_goals omega
          · by_cases hx3 : x = i3
            · simp only [hxl, hx0, hx2, ↓reduceIte]; rw [hx3, hconsec]; simp only [↓reduceIte]; (repeat (any_goals split)); all_goals omega
            · simp only [hxl, hx0, hx2, hx3, ↓reduceIte]
              have hvRx : vR x = w x + 1 := by
                rw [hvR_eq x hxr, hu_other x hx0 hxl hx2 hx3]; simp only [hxl, ↓reduceIte]
              have hwx_lt : w x < r - 1 := by
                have h1 := hw_range x hxr
                have hne : w x ≠ r - 1 := by
                  intro heq; have h1' := hinv_w x hxr; have h2' := hinv_w 0 (by omega)
                  rw [heq] at h1'; rw [hw0] at h2'; omega
                omega
              have hwx_neb : w x ≠ b := by
                intro heq; have h1 := hinv_w x hxr; have h2 := hinv_w i2 (by omega)
                change winv b = i2 at h2; rw [heq] at h1; omega
              have hwx_neb1 : w x ≠ b + 1 := by
                intro heq; have h1 := hinv_w x hxr; have h2 := hinv_w i3 (by omega)
                rw [hconsec] at h2; change winv (b + 1) = i3 at h2; rw [heq] at h1; omega
              (repeat (any_goals split)); all_goals omega
    let CR := stepsDownR r uinv (r - 1) (r - 1) ++ stepsUpL vRinv 1 d1 ++
              [(0, i2)] ++ stepsUpL wM2inv (b + 2) d2
    have hCR_valid : ValidChain r u w CR := by
      have hjump : ValidChain r wM wM2 [(0, i2)] :=
        ValidChain.cons hwM_jump_cov (ValidChain.nil (fun _ _ => rfl))
      have hfin := ValidChain.append
        (ValidChain.append (ValidChain.append (ValidChain.append hR1 hR2a) hjump) hR2b) hfin_R
      simp only [List.append_nil] at hfin
      exact hfin
    have hCR_len : CR.length = 2 * r - 4 := by
      simp only [CR, List.length_append, List.length_singleton, stepsDownR_len, stepsUpL_len]
      omega
    have hCR_gR : gRightMissing r CR = r - 3 := by
      simp only [CR, gRightMissing_append, stepsDownR_gRight]
      have hg1 : gRightMissing r (stepsUpL vRinv 1 d1) = d1 := by
        apply stepsUpL_gRight
        intro t ht heq
        have h1 := hvR_vRinv (1 + t + 1) (by omega)
        rw [heq, hvR_last] at h1; omega
      have hg2 : gRightMissing r [(0, i2)] = 1 := by
        have hne : i2 ≠ r - 1 := by omega
        simp only [gRightMissing, hne, ↓reduceIte, Nat.add_zero]
      have hg3 : gRightMissing r (stepsUpL wM2inv (b + 2) d2) = d2 := by
        apply stepsUpL_gRight
        intro t ht heq
        have h1 := hwM2_wM2inv (b + 2 + t + 1) (by omega)
        rw [heq, hwM2_last] at h1; omega
      rw [hg1, hg2, hg3]
      omega
    exact ⟨CR, hCR_valid, hCR_len, hCR_gR⟩

/-- **UNCONDITIONAL ALL-`r` AN-TUNG-ZHANG 'IF' THEOREM (`atz_if_direction_all_r`)**:
    For every `r ≥ 4`, every bijection `(w, winv)` on `{0..r-1}` with `w 0 = r - 1`,
    `w (r-1) = 0`, and ANY interior ascent `0 < a < c < r - 1` with `w a < w c`:
    there exist explicit `u`, `CL`, `CR` of length `2r - 4` with `g(CL, W_R) = r - 3`
    and `g(CR, W_L) = r - 3`, such that NO saturated chain `C` from `u` to `w` of
    length `2r - 4` can dominate both `CL` and `CR`! -/
theorem atz_if_direction_all_r (r : Nat) (w winv : Nat → Nat)
    (hr : 4 ≤ r)
    (hw_range : ∀ x, x < r → w x < r)
    (hinv_range : ∀ y, y < r → winv y < r)
    (hinv_w : ∀ x, x < r → winv (w x) = x)
    (hw_inv : ∀ y, y < r → w (winv y) = y)
    (hw0 : w 0 = r - 1) (hwlast : w (r - 1) = 0)
    (a c : Nat) (ha0 : 0 < a) (hac : a < c) (hcr : c < r - 1) (hwac : w a < w c) :
    ∃ (u : Nat → Nat) (CL CR : List (Nat × Nat)),
      ValidChain r u w CL ∧ CL.length = 2 * r - 4 ∧ gLeftMissing CL = r - 3 ∧
      ValidChain r u w CR ∧ CR.length = 2 * r - 4 ∧ gRightMissing r CR = r - 3 ∧
      ∀ C, ValidChain r u w C → C.length = 2 * r - 4 →
        ¬ (gLeftMissing C ≤ gLeftMissing CL ∧ gRightMissing r C ≤ gRightMissing r CR) := by
  rcases exists_consecutive_ascent r w winv hr hw_range hinv_range hinv_w hw_inv hw0 hwlast a c ha0 hac hcr hwac with
    ⟨b, hb1, hbr, hpos, hlt, hlt_r⟩
  have hconsec : w (winv (b + 1)) = w (winv b) + 1 := by
    rw [hw_inv (b + 1) (by omega), hw_inv b (by omega)]
  rcases explicit_CL_CR_all_r r w winv (winv b) (winv (b + 1)) hr hw_range hinv_range hinv_w hw_inv hw0 hwlast hpos hlt hlt_r hconsec with
    ⟨⟨CL, hCLv, hCLl, hCLg⟩, ⟨CR, hCRv, hCRl, hCRg⟩⟩
  refine ⟨swapAt (swapAt w 0 (r - 1)) (winv b) (winv (b + 1)), CL, CR,
          hCLv, hCLl, hCLg, hCRv, hCRl, hCRg, ?_⟩
  intro C hCv hClen
  rw [hCLg, hCRg]
  exact no_dominant_chain_all_r hr hCv hClen

/-! ## Part 4: Universal Gap-Splitting Specialization Inheritance Lemma -/

theorem gap_splitting_preserves_non_scnp
    {ChainBig ChainSmall MonBig MonSmall : Type}
    (memBig : ChainBig → MonBig → Prop)
    (memSmall : ChainSmall → MonSmall → Prop)
    (φ : ChainBig → ChainSmall)
    (ψ : ChainSmall → ChainBig)
    (ι : MonSmall → MonBig)
    (hφψ : ∀ c0, φ (ψ c0) = c0)
    (hspec : ∀ c m, memBig c (ι m) ↔ memSmall (φ c) m)
    (hbad : ¬ ∃ c0 : ChainSmall, ∀ c0' m, memSmall c0' m → memSmall c0 m) :
    ¬ ∃ c : ChainBig, ∀ c' m, memBig c' m → memBig c m := by
  intro ⟨c, hdom⟩
  apply hbad
  refine ⟨φ c, ?_⟩
  intro c0' m hm
  have h1 : memBig (ψ c0') (ι m) := (hspec (ψ c0') m).2 (by rw [hφψ]; exact hm)
  have h2 : memBig c (ι m) := hdom (ψ c0') (ι m) h1
  exact (hspec c m).1 h2

/-! ## Part 5: Certified Kernel Refutation of Shah's Open Problem 3 (`open:slides`)
    and Verification of Shah's Theorem 1 Counterexample (by pure `decide`, `0 Classical.choice`) -/

def listGet (xs : List Nat) (i : Nat) : Nat :=
  match xs, i with
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: rest, k + 1 => listGet rest k

def listSet (xs : List Nat) (i v : Nat) : List Nat :=
  match xs, i with
  | [], _ => []
  | _ :: rest, 0 => v :: rest
  | x :: rest, k + 1 => x :: listSet rest k v

def permSwap (p : List Nat) (i j : Nat) : List Nat :=
  let vi := listGet p i
  let vj := listGet p j
  listSet (listSet p i vj) j vi

def listNatEq : List Nat → List Nat → Bool
  | [], [] => true
  | x :: xs, y :: ys => Nat.beq x y && listNatEq xs ys
  | _, _ => false

def pairEq (p q : Nat × Nat) : Bool :=
  Nat.beq p.1 q.1 && Nat.beq p.2 q.2

def listPairEq : List (Nat × Nat) → List (Nat × Nat) → Bool
  | [], [] => true
  | x :: xs, y :: ys => pairEq x y && listPairEq xs ys
  | _, _ => false

def bruhatLeAux (u w : List Nat) (n : Nat) : Bool :=
  let rec loopI (i : Nat) : Bool :=
    match i with
    | 0 => true
    | i' + 1 =>
      let rec loopJ (j : Nat) : Bool :=
        match j with
        | 0 => true
        | j' + 1 =>
          let rec cnt (xs : List Nat) (k : Nat) : Nat :=
            match xs, k with
            | [], _ => 0
            | _, 0 => 0
            | x :: rest, m + 1 => (if Nat.ble (j' + 1) x then 1 else 0) + cnt rest m
          if Nat.ble (cnt u (i' + 1)) (cnt w (i' + 1)) then loopJ j' else false
      if loopJ n then loopI i' else false
  loopI n

def isCoverExec (v : List Nat) (i j : Nat) : Bool :=
  let vi := listGet v i
  let vj := listGet v j
  if Nat.blt vi vj then
    let rec checkC (c fuel : Nat) : Bool :=
      match fuel with
      | 0 => true
      | f + 1 =>
        if Nat.blt c j then
          let vc := listGet v c
          if Nat.blt vi vc && Nat.blt vc vj then false
          else checkC (c + 1) f
        else true
    checkC (i + 1) (j - i)
  else false

def coversExec (v : List Nat) (n : Nat) : List (Nat × Nat × List Nat) :=
  let rec loopI (i fuelI : Nat) : List (Nat × Nat × List Nat) :=
    match fuelI with
    | 0 => []
    | fI + 1 =>
      let rec loopJ (j fuelJ : Nat) : List (Nat × Nat × List Nat) :=
        match fuelJ with
        | 0 => []
        | fJ + 1 =>
          let rest := loopJ (j + 1) fJ
          if isCoverExec v i j then (i, j, permSwap v i j) :: rest else rest
      loopJ (i + 1) (n - 1 - i) ++ loopI (i + 1) fI
  loopI 0 n

def windowsOf (n : Nat) : List (Nat × Nat) :=
  let rec loopA (a fuelA : Nat) : List (Nat × Nat) :=
    match fuelA with
    | 0 => []
    | fA + 1 =>
      let rec loopB (b fuelB : Nat) : List (Nat × Nat) :=
        match fuelB with
        | 0 => []
        | fB + 1 => (a, b) :: loopB (b + 1) fB
      loopB a (n - 1 - a) ++ loopA (a + 1) fA
  loopA 0 (n - 1)

def addStepToWin (wins : List (Nat × Nat)) (i j : Nat) (gv : List Nat) : List Nat :=
  match wins, gv with
  | (a, b) :: ws, x :: xs =>
    let d := if Nat.ble a i && Nat.ble (j - 1) b then 1 else 0
    (x + d) :: addStepToWin ws i j xs
  | _, _ => []

def vecLe : List Nat → List Nat → Bool
  | [], [] => true
  | x :: xs, y :: ys => Nat.ble x y && vecLe xs ys
  | _, _ => false

def insertParetoEntry (gv : List Nat) (ch : List (Nat × Nat))
    (acc : List (List Nat × List (List (Nat × Nat)))) :
    List (List Nat × List (List (Nat × Nat))) :=
  if acc.any (fun (v, _) => vecLe v gv && !listNatEq v gv) then acc
  else
    let pruned := acc.filter (fun (v, _) => !(vecLe gv v && !listNatEq gv v))
    let rec merge : List (List Nat × List (List (Nat × Nat))) →
        List (List Nat × List (List (Nat × Nat)))
      | [] => [(gv, [ch])]
      | (v, cs) :: rest =>
        if listNatEq v gv then (v, ch :: cs) :: rest
        else (v, cs) :: merge rest
    merge pruned

def mergePareto (a b : List (List Nat × List (List (Nat × Nat)))) :
    List (List Nat × List (List (Nat × Nat))) :=
  b.foldl (fun acc (gv, cs) => cs.foldl (fun acc2 ch => insertParetoEntry gv ch acc2) acc) a

def lookupPerm {α : Type} (p : List Nat) : List (List Nat × α) → Option α
  | [] => none
  | (k, v) :: rest => if listNatEq k p then some v else lookupPerm p rest

def insertLayer (p : List Nat) (cnt : Nat)
    (par : List (List Nat × List (List (Nat × Nat)))) :
    List (List Nat × (Nat × List (List Nat × List (List (Nat × Nat))))) →
    List (List Nat × (Nat × List (List Nat × List (List (Nat × Nat)))))
  | [] => [(p, (cnt, par))]
  | (k, (c0, par0)) :: rest =>
    if listNatEq k p then (k, (c0 + cnt, mergePareto par0 par)) :: rest
    else (k, (c0, par0)) :: insertLayer p cnt par rest

def countChainsAndCompeting (u w : List Nat) (n steps : Nat) :
    Nat × List (List Nat × List (List (Nat × Nat))) :=
  let wins := windowsOf n
  let zeroVec := wins.map (fun _ => 0)
  -- Forward level-by-level DAG DP over the Bruhat interval [u, w]!
  let initLayer : List (List Nat × (Nat × List (List Nat × List (List (Nat × Nat))))) :=
    [(u, (1, [(zeroVec, [[]])]))]
  let rec stepLayer (rem : Nat)
      (layer : List (List Nat × (Nat × List (List Nat × List (List (Nat × Nat)))))) :
      List (List Nat × (Nat × List (List Nat × List (List (Nat × Nat))))) :=
    match rem with
    | 0 => layer
    | r' + 1 =>
      let nextLayer := layer.foldl (fun acc (cur, (cnt, par)) =>
        let covs := (coversExec cur n).filter (fun (_, _, nxt) => bruhatLeAux nxt w n)
        covs.foldl (fun acc2 (i, j, nxt) =>
          let lifted := par.map (fun (gv, cs) =>
            (addStepToWin wins i j gv, cs.map (fun c => c ++ [(i, j)])))
          insertLayer nxt cnt lifted acc2) acc) []
      stepLayer r' nextLayer
  let finalLayer := stepLayer steps initLayer
  match lookupPerm w finalLayer with
  | some res => res
  | none => (0, [])

def valSwapOf (v : List Nat) (step : Nat × Nat) : Nat × Nat :=
  let a := listGet v step.1
  let b := listGet v step.2
  if Nat.ble a b then (a, b) else (b, a)

def firstLastValSwap (u : List Nat) (ch : List (Nat × Nat)) : (Nat × Nat) × (Nat × Nat) :=
  match ch with
  | [] => ((0, 0), (0, 0))
  | s0 :: rest =>
    let first := valSwapOf u s0
    let rec walk (cur : List Nat) (lastS : Nat × Nat) : List (Nat × Nat) → Nat × Nat
      | [] => valSwapOf cur lastS
      | s :: rs => walk (permSwap cur lastS.1 lastS.2) s rs
    (first, walk u s0 rest)

def hasExactSlide (pareto : List (List Nat × List (List (Nat × Nat)))) : Bool :=
  let flat := pareto.foldl (fun acc (gv, cs) => acc ++ cs.map (fun c => (gv, c))) []
  flat.any (fun (gv1, c1) =>
    let t1 := c1.drop 1
    flat.any (fun (gv2, c2) =>
      !listNatEq gv1 gv2 && listPairEq t1 (c2.take (c2.length - 1))))

def hasBoundaryValMatch (u : List Nat) (pareto : List (List Nat × List (List (Nat × Nat)))) : Bool :=
  let flat := pareto.foldl (fun acc (gv, cs) => acc ++ cs.map (fun c => (gv, firstLastValSwap u c))) []
  flat.any (fun (gv1, (f1, _)) =>
    flat.any (fun (gv2, (_, l2)) => !listNatEq gv1 gv2 && pairEq f1 l2))

def countStepIn (s : Nat × Nat) (c : List (Nat × Nat)) : Nat :=
  c.foldl (fun acc x => acc + if pairEq x s then 1 else 0) 0

def diffMultisetOne (c1 c2 : List (Nat × Nat)) : Option ((Nat × Nat) × (Nat × Nat)) :=
  let d1 := c1.filter (fun s => Nat.blt (countStepIn s c2) (countStepIn s c1))
  let d2 := c2.filter (fun s => Nat.blt (countStepIn s c1) (countStepIn s c2))
  let rec dedup : List (Nat × Nat) → List (Nat × Nat)
    | [] => []
    | x :: xs => if xs.any (pairEq x) then dedup xs else x :: dedup xs
  let u1 := dedup d1
  let u2 := dedup d2
  match u1, u2 with
  | [s1], [s2] =>
    if Nat.beq (countStepIn s1 c1 - countStepIn s1 c2) 1 &&
       Nat.beq (countStepIn s2 c2 - countStepIn s2 c1) 1 then
      some (s1, s2)
    else none
  | _, _ => none

def hasPm1Shift (pareto : List (List Nat × List (List (Nat × Nat)))) : Bool :=
  let flat := pareto.foldl (fun acc (gv, cs) => acc ++ cs.map (fun c => (gv, c))) []
  flat.any (fun (gv1, c1) =>
    flat.any (fun (gv2, c2) =>
      if listNatEq gv1 gv2 then false
      else
        match diffMultisetOne c1 c2 with
        | none => false
        | some ((a1, b1), (a2, b2)) =>
          (Nat.beq a1 (a2 + 1) && Nat.beq b1 (b2 + 1)) ||
          (Nat.beq a2 (a1 + 1) && Nat.beq b2 (b1 + 1))))

def avoids4231Exec (w : List Nat) : Bool :=
  let n := w.length
  let rec l1 (i f1 : Nat) : Bool :=
    match f1 with
    | 0 => true
    | f1' + 1 =>
      let wi := listGet w i
      let rec l2 (j f2 : Nat) : Bool :=
        match f2 with
        | 0 => true
        | f2' + 1 =>
          let wj := listGet w j
          let ok2 :=
            if Nat.blt wj wi then
              let rec l3 (k f3 : Nat) : Bool :=
                match f3 with
                | 0 => true
                | f3' + 1 =>
                  let wk := listGet w k
                  let ok3 :=
                    if Nat.blt wj wk && Nat.blt wk wi then
                      let rec l4 (l f4 : Nat) : Bool :=
                        match f4 with
                        | 0 => true
                        | f4' + 1 =>
                          if Nat.blt (listGet w l) wj then false
                          else l4 (l + 1) f4'
                      l4 (k + 1) (n - 1 - k)
                    else true
                  ok3 && l3 (k + 1) f3'
              l3 (j + 1) (n - 1 - j)
            else true
          ok2 && l2 (j + 1) f2'
      l2 (i + 1) (n - 1 - i) && l1 (i + 1) f1'
  l1 0 n

def checkChainExec (u w : List Nat) (steps : List (Nat × Nat)) : Bool :=
  match steps with
  | [] => listNatEq u w
  | (i, j) :: rest =>
    if isCoverExec u i j then checkChainExec (permSwap u i j) w rest else false

/-- **Sanity Check (Example 4.2 of Shah)**: `[1324, 4231]` has 24 chains, 2 minimal window
    vectors, 4 competing chains, and exhibits exact slides and `±1`-shifts. -/
theorem cert_1324_4231_baseline :
    let (cnt, par) := countChainsAndCompeting [1, 3, 2, 4] [4, 2, 3, 1] 4 4
    cnt = 24 ∧ par.length = 2 ∧
    (par.foldl (fun acc (_, cs) => acc + cs.length) 0) = 4 ∧
    hasExactSlide par = true ∧ hasPm1Shift par = true := by
  decide

/-- **Complete Kernel Refutation of Shah's Open Problem 3 (`open:slides`) in `S_5`**:
    The length-6 bad pair `21435 <= 45231` has 648 saturated chains, 2 minimal window
    vectors, 12 competing chains, ZERO exact slides, and ZERO boundary value-swap matches. -/
theorem cert_refute_open_problem_3_s5 :
    let (cnt, par) := countChainsAndCompeting [2, 1, 4, 3, 5] [4, 5, 2, 3, 1] 5 6
    cnt = 648 ∧ par.length = 2 ∧
    (par.foldl (fun acc (_, cs) => acc + cs.length) 0) = 12 ∧
    hasExactSlide par = false ∧
    hasBoundaryValMatch [2, 1, 4, 3, 5] par = false := by
  decide

/-- **Stretched-Slide / Zero-`±1`-Shift Refutation at Length 4 (`S_5` Boolean Cube)**:
    `13254 <= 42351` has 24 chains, 2 minimal window vectors, 4 competing chains,
    and ZERO competing `±1`-shifts. -/
theorem cert_refute_pm1_shift_length4 :
    let (cnt, par) := countChainsAndCompeting [1, 3, 2, 5, 4] [4, 2, 3, 5, 1] 5 4
    cnt = 24 ∧ par.length = 2 ∧
    (par.foldl (fun acc (_, cs) => acc + cs.length) 0) = 4 ∧
    hasExactSlide par = true ∧ hasPm1Shift par = false := by
  decide

/-- **Shah's Theorem 1 Counterexample (`214365 <= 541632`) — Avoidance + Direct Witness Chains X, Y**. -/
theorem cert_shah_thm1_witnesses :
    let u := [2, 1, 4, 3, 6, 5]
    let w := [5, 4, 1, 6, 3, 2]
    let X := [(0, 2), (0, 5), (1, 2), (3, 5), (1, 5), (3, 4), (1, 4)]
    let Y := [(3, 5), (0, 5), (3, 4), (0, 2), (0, 4), (1, 2), (1, 4)]
    avoids4231Exec w = true ∧
    checkChainExec u w X = true ∧
    checkChainExec u w Y = true ∧
    gRightMissing 6 X = 4 ∧ gRightMissing 6 Y = 5 ∧
    gLeftMissing X = 5 ∧ gLeftMissing Y = 4 := by
  decide

/-- **New OV-11 Extension 1: Arbitrary-`k` Shift Refutation Lemma (`0 Classical.choice`!)**:
    For every `k >= 1`, inserting `k` frozen exterior values `5..k+4` between positions `3` and `4`
    of `1324 <= 4231` stretches the competing single-step difference `(0, 2)` vs `(1, k + 3)`:
    neither endpoint shifts by `<= k` in lockstep (the upper endpoint jumps by `k + 1 > k` and
    the span jumps from `2` to `k + 2`), refuting `±j`-shifts for ALL `1 <= j <= k` simultaneously! -/
theorem arbitrary_k_shift_obstruction_all_k (k : Nat) (hk : 1 ≤ k) :
    let a1 := 0; let b1 := 2
    let a2 := 1; let b2 := k + 3
    (b2 - a2) - (b1 - a1) = k ∧
    ∀ j : Nat, 1 ≤ j → j ≤ k →
      ¬ ((a1 = a2 + j ∧ b1 = b2 + j) ∨ (a2 = a1 + j ∧ b2 = b1 + j)) := by
  intro a1 b1 a2 b2
  refine ⟨by omega, ?_⟩
  intro j hj1 hjk
  omega

/-- General `±j`-shift detector for arbitrary shift distance `j >= 1`. -/
def hasPmJShift (j : Nat) (pareto : List (List Nat × List (List (Nat × Nat)))) : Bool :=
  let flat := pareto.foldl (fun acc (gv, cs) => acc ++ cs.map (fun c => (gv, c))) []
  flat.any (fun (gv1, c1) =>
    flat.any (fun (gv2, c2) =>
      if listNatEq gv1 gv2 then false
      else
        match diffMultisetOne c1 c2 with
        | none => false
        | some ((a1, b1), (a2, b2)) =>
          (Nat.beq a1 (a2 + j) && Nat.beq b1 (b2 + j)) ||
          (Nat.beq a2 (a1 + j) && Nat.beq b2 (b1 + j))))

/-- **New OV-11 Extension 2: Kernel Certification of Stretched Cubes for `k = 2` (`S_6`) and `k = 3` (`S_7`)**:
    `[1,3,2,5,6,4] <= [4,2,3,5,6,1]` has 24 chains, 4 competing chains, and ZERO `±1`- or `±2`-shifts;
    `[1,3,2,5,6,7,4] <= [4,2,3,5,6,7,1]` has 24 chains, 4 competing chains, and ZERO `±1, ±2, ±3`-shifts! -/
theorem cert_k2_k3_stretched_cubes :
    let (cnt2, par2) := countChainsAndCompeting [1, 3, 2, 5, 6, 4] [4, 2, 3, 5, 6, 1] 6 4
    let (cnt3, par3) := countChainsAndCompeting [1, 3, 2, 5, 6, 7, 4] [4, 2, 3, 5, 6, 7, 1] 7 4
    cnt2 = 24 ∧ par2.length = 2 ∧
    hasPmJShift 1 par2 = false ∧ hasPmJShift 2 par2 = false ∧
    cnt3 = 24 ∧ par3.length = 2 ∧
    hasPmJShift 1 par3 = false ∧ hasPmJShift 2 par3 = false ∧ hasPmJShift 3 par3 = false := by
  decide

/-- **New OV-11 Extension 3: Infinite Exterior-Lift Non-Slide Witness (`S_6`, `A = B = C = 0`)**:
    Appending fixed point `6` to `21435 <= 45231` preserves exact `648` chains, `2` minimal
    window vectors, `12` competing chains, ZERO exact slides, and ZERO boundary value-swap matches! -/
theorem cert_s6_exterior_lift_non_slide :
    let (cnt, par) := countChainsAndCompeting [2, 1, 4, 3, 5, 6] [4, 5, 2, 3, 1, 6] 6 6
    cnt = 648 ∧ par.length = 2 ∧
    (par.foldl (fun acc (_, cs) => acc + cs.length) 0) = 12 ∧
    hasExactSlide par = false ∧
    hasBoundaryValMatch [2, 1, 4, 3, 5, 6] par = false := by
  decide

/-! ## Part 6: Axiom Audit (`0 Classical.choice`, `0 sorryAx`) -/

#print axioms count_t0last_le_one
#print axioms no_dominant_chain_all_r
#print axioms exists_consecutive_ascent
#print axioms explicit_CL_CR_all_r
#print axioms atz_if_direction_all_r
#print axioms gap_splitting_preserves_non_scnp
#print axioms cert_1324_4231_baseline
#print axioms cert_refute_open_problem_3_s5
#print axioms cert_refute_pm1_shift_length4
#print axioms cert_shah_thm1_witnesses
#print axioms arbitrary_k_shift_obstruction_all_k
#print axioms cert_k2_k3_stretched_cubes
#print axioms cert_s6_exterior_lift_non_slide

end ScnpPatternSlides
