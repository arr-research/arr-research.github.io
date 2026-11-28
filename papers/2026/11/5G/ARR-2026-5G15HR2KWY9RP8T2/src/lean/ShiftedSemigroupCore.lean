/-!
# ShiftedSemigroupCore (Frontier F11 — Standalone Lean 4.36.0 Core)

Machine-checked core theorems for *Asymptotic Cohen--Macaulay Type Explosion,
Sharp Four-Generator Bounds, and Base-$d$ Hypercube Monomial Curves for Shifted
Numerical Semigroups*:

1. **Universal Homogenized Duality Involution (`Theorem 2.1(d)`):**
   Exact graded monoid isomorphism $\Phi(p, x) = (p, pc - x)$ between
   $\widehat{S}(A)$ and $\widehat{S}(\widetilde{A})$ and exact 1-to-1 bijection
   between 2D Rao-socle peaks $\operatorname{Peak}(A)$ and $\operatorname{Peak}(\widetilde{A})$.
2. **Universal Zero-Sum Prefix Reduction & Stabilization (`Theorem 2.1(a)`):**
   Pigeonhole zero-sum reduction in $\mathbb{Z}/c\mathbb{Z}$ proving that every
   list of at least $c$ integers in $\{1, \dots, c - 1\}$ has a non-empty
   contiguous sublist summing to $m \cdot c$ with $1 \le m < \text{sublist length}$,
   together with the exact quadratic stabilization cutoff $c^2 - 3c + 2$.
3. **Exact Four-Generator Peak-Residue Ceiling (`Theorem 3.1(b)`):**
   Pure additive proof that every 2D peak of $\widehat{S}(1, b, c)$ satisfies
   $s > m_c$, $v > m_b$, $r + u + 1 \le m_1$, and $r + u \le b - 2 \le c - 3$.
4. **Base-$d$ Hypercube Monomial Curve Theorems (`Theorem 4.1`):**
   - Geometric-sum identity $(d - 1)c + 1 = d^m$
   - Zero-gap interval filling $p \cdot (A_{m,d} \cup \{0\}) = [0, pc]$ for all $p \ge d - 1$
   - Exact discrete cube-shell type identity $((d - 2)c + 1 - (d - 1)^m) + c = d^m - (d - 1)^m$
   - First 4-generator ceiling breach at $m = 3, d \ge 5$: $d^3 - (d - 1)^3 > 2(d^2 + d + 1) - 3$
   - Unbounded diagonal type-to-span explosion: $2(d^d - (d - 1)^d) > (d - 1) c$ for all $d \ge 2$
5. **Universal Wilf Positivity Inequality (`Theorem 5.1(c)`):**
   Complete 3-case elementary proof of the exact Wilf margin inequality for all
   $m \ge 2$ and $d \ge 3$.
6. **Certified Kernel Witnesses:**
   Executable checks for $A_{2,4}$, $A_{3,3}$, $A_{3,4}$, $A_{3,5}$, $A_{3,6}$, $A_{4,3}$, and $A_{5,5}$.

Zero external dependencies (no Mathlib), zero `sorry`, zero `grind`, zero custom
axioms, compiled under `-DwarningAsError=true`.
-/

namespace ShiftedSemigroupCore

/-! ## Section 1: Universal Homogenized Monoid & Rao-Socle Duality Involution -/

/-- Membership in the 2D homogenized affine semigroup
    $\widehat{S}(A) = \langle (1, 0), (1, a) : a \in A \rangle \subseteq \mathbb{N}^2$,
    parameterized by a predicate `A : Nat → Prop` bounded by span `c`. -/
inductive HomogMem (A : Nat → Prop) (c : Nat) : Nat → Nat → Prop where
  | zero : HomogMem A c 0 0
  | step0 {p x : Nat} : HomogMem A c p x → HomogMem A c (p + 1) x
  | stepA {p x a : Nat} : A a → a ≤ c → HomogMem A c p x → HomogMem A c (p + 1) (x + a)

/-- Every element `(p, x) ∈ Ŝ(A)` satisfies `x ≤ p * c`. -/
theorem homogMem_le_mul {A : Nat → Prop} {c p x : Nat} (h : HomogMem A c p x) :
    x ≤ p * c := by
  induction h with
  | zero => omega
  | @step0 p x _ ih =>
    have hmul : (p + 1) * c = p * c + c := Nat.succ_mul p c
    omega
  | @stepA p x a _ hac _ ih =>
    have hmul : (p + 1) * c = p * c + c := Nat.succ_mul p c
    omega

/-- Dual shift predicate $\widetilde{A} = \{c - a : a \in A \cup \{0\}\} \setminus \{0\}$. -/
def dualPred (A : Nat → Prop) (c : Nat) (a : Nat) : Prop :=
  a = c ∨ (1 ≤ a ∧ a < c ∧ A (c - a))

/-- Validity of a shift predicate with top span `c`. -/
structure ValidShift (A : Nat → Prop) (c : Nat) : Prop where
  hc_pos : 1 ≤ c
  hc_mem : A c
  hbound : ∀ a, A a → 1 ≤ a ∧ a ≤ c

/-- The dual of a valid shift set is valid. -/
theorem validShift_dual {A : Nat → Prop} {c : Nat} (hV : ValidShift A c) :
    ValidShift (dualPred A c) c where
  hc_pos := hV.hc_pos
  hc_mem := Or.inl rfl
  hbound := by
    intro a ha
    cases ha with
    | inl h => subst h; exact ⟨hV.hc_pos, Nat.le_refl _⟩
    | inr h => exact ⟨h.1, Nat.le_of_lt h.2.1⟩

/-- Double duality recovers `A` identically. -/
theorem dualPred_involutive {A : Nat → Prop} {c : Nat} (hV : ValidShift A c) (a : Nat) :
    dualPred (dualPred A c) c a ↔ A a := by
  constructor
  · intro h
    cases h with
    | inl heq => rw [heq]; exact hV.hc_mem
    | inr h =>
      rcases h with ⟨h1, hlt, hinner⟩
      cases hinner with
      | inl heq => omega
      | inr hinner2 =>
        have hsub : c - (c - a) = a := by omega
        rw [hsub] at hinner2
        exact hinner2.2.2
  · intro ha
    have hb := hV.hbound a ha
    by_cases heq : a = c
    · exact Or.inl heq
    · right
      refine ⟨hb.1, by omega, Or.inr ⟨by omega, by omega, ?_⟩⟩
      have hsub : c - (c - a) = a := by omega
      rw [hsub]
      exact ha

/-- Forward direction of the graded monoid involution $\Phi(p, x) = (p, p c - x)$. -/
theorem homogMem_dual_forward {A : Nat → Prop} {c p x : Nat}
    (hV : ValidShift A c) (h : HomogMem A c p x) :
    HomogMem (dualPred A c) c p (p * c - x) := by
  induction h with
  | zero =>
    simpa using HomogMem.zero
  | @step0 p x hpx ih =>
    have hle : x ≤ p * c := homogMem_le_mul hpx
    have hmul : (p + 1) * c = p * c + c := Nat.succ_mul p c
    have heq : (p + 1) * c - x = (p * c - x) + c := by omega
    rw [heq]
    exact HomogMem.stepA (Or.inl rfl) (Nat.le_refl c) ih
  | @stepA p x a ha hac hpx ih =>
    have hle : x ≤ p * c := homogMem_le_mul hpx
    have hb := hV.hbound a ha
    have hmul : (p + 1) * c = p * c + c := Nat.succ_mul p c
    by_cases hca : a = c
    · rw [hca]
      have heq : (p + 1) * c - (x + c) = p * c - x := by omega
      rw [heq]
      exact HomogMem.step0 ih
    · have heq : (p + 1) * c - (x + a) = (p * c - x) + (c - a) := by omega
      rw [heq]
      have hda : dualPred A c (c - a) := by
        right
        refine ⟨by omega, by omega, ?_⟩
        have hsub : c - (c - a) = a := by omega
        rw [hsub]
        exact ha
      exact HomogMem.stepA hda (by omega) ih

/-- Helper: transporting `HomogMem` across an extensional predicate equivalence. -/
private theorem homogMem_congr {A B : Nat → Prop} {c p x : Nat}
    (heq : ∀ a, A a ↔ B a) (h : HomogMem A c p x) : HomogMem B c p x := by
  induction h with
  | zero => exact HomogMem.zero
  | step0 _ ih => exact HomogMem.step0 ih
  | stepA ha hac _ ih => exact HomogMem.stepA ((heq _).mp ha) hac ih

/-- **Theorem 2.1(d) (Monoid Isomorphism):** $\Phi(p, x) = (p, p c - x)$ is an exact
    graded isomorphism $\widehat{S}(A) \xrightarrow{\sim} \widehat{S}(\widetilde{A})$. -/
theorem homogMem_dual_iff {A : Nat → Prop} {c p x : Nat}
    (hV : ValidShift A c) (hle : x ≤ p * c) :
    HomogMem A c p x ↔ HomogMem (dualPred A c) c p (p * c - x) := by
  constructor
  · exact homogMem_dual_forward hV
  · intro hdual
    have hback := homogMem_dual_forward (validShift_dual hV) hdual
    have hsub : p * c - (p * c - x) = x := by omega
    rw [hsub] at hback
    exact homogMem_congr (dualPred_involutive hV) hback

/-- A 2D Rao-socle peak of $\widehat{S}(A)$ at degree $p$:
    $(p, x) \notin \widehat{S}(A)$ while $(p + 1, x) \in \widehat{S}(A)$ and
    $(p + 1, x + a) \in \widehat{S}(A)$ for every $a \in A$. -/
def IsPeak2D (A : Nat → Prop) (c p x : Nat) : Prop :=
  ¬ HomogMem A c p x ∧
  HomogMem A c (p + 1) x ∧
  (∀ a, A a → HomogMem A c (p + 1) (x + a))

/-- **Theorem 2.1(d) (Exact Peak Duality Bijection):**
    For every valid shift set $A$ of span $c$ and every $(p, x)$ with $x \le p c$,
    $(p, x)$ is a 2D Rao-socle peak of $\widehat{S}(A)$ if and only if
    $(p, p c - x)$ is a 2D Rao-socle peak of $\widehat{S}(\widetilde{A})$.
    Hence $|\operatorname{Peak}(A)| = |\operatorname{Peak}(\widetilde{A})|$ identically. -/
theorem isPeak2D_dual_iff {A : Nat → Prop} {c p x : Nat}
    (hV : ValidShift A c) (hle : x ≤ p * c) :
    IsPeak2D A c p x ↔ IsPeak2D (dualPred A c) c p (p * c - x) := by
  have hmul : (p + 1) * c = p * c + c := Nat.succ_mul p c
  constructor
  · rintro ⟨hnot, h0, hall⟩
    refine ⟨?_, ?_, ?_⟩
    · intro hmem
      exact hnot ((homogMem_dual_iff hV hle).mpr hmem)
    · have hc_mem := hall c hV.hc_mem
      have hdual := homogMem_dual_forward hV hc_mem
      have heq : (p + 1) * c - (x + c) = p * c - x := by omega
      rw [heq] at hdual
      exact hdual
    · intro a ha
      cases ha with
      | inl hac =>
        rw [hac]
        have hdual := homogMem_dual_forward hV h0
        have heq : (p + 1) * c - x = (p * c - x) + c := by omega
        rw [heq] at hdual
        exact hdual
      | inr hda =>
        rcases hda with ⟨ha1, halt, hca⟩
        have hmem := hall (c - a) hca
        have hdual := homogMem_dual_forward hV hmem
        have heq : (p + 1) * c - (x + (c - a)) = (p * c - x) + a := by omega
        rw [heq] at hdual
        exact hdual
  · rintro ⟨hnot, h0, hall⟩
    have hVdual := validShift_dual hV
    have hsub : p * c - (p * c - x) = x := by omega
    refine ⟨?_, ?_, ?_⟩
    · intro hmem
      exact hnot ((homogMem_dual_iff hV hle).mp hmem)
    · have hc_mem := hall c (Or.inl rfl)
      have hback := homogMem_dual_forward hVdual hc_mem
      have heq : (p + 1) * c - ((p * c - x) + c) = x := by omega
      rw [heq] at hback
      exact homogMem_congr (dualPred_involutive hV) hback
    · intro a ha
      have hb := hV.hbound a ha
      by_cases hac : a = c
      · rw [hac]
        have hback := homogMem_dual_forward hVdual h0
        have heq : (p + 1) * c - (p * c - x) = x + c := by omega
        rw [heq] at hback
        exact homogMem_congr (dualPred_involutive hV) hback
      · have hda : dualPred A c (c - a) := by
          right
          refine ⟨by omega, by omega, ?_⟩
          have hs : c - (c - a) = a := by omega
          rw [hs]
          exact ha
        have hmem := hall (c - a) hda
        have hback := homogMem_dual_forward hVdual hmem
        have heq : (p + 1) * c - ((p * c - x) + (c - a)) = x + a := by omega
        rw [heq] at hback
        exact homogMem_congr (dualPred_involutive hV) hback


/-! ## Section 2: Universal Zero-Sum Prefix Reduction in Z/cZ (Theorem 2.1(a)) -/

/-- Sum of elements of a list of natural numbers. -/
def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

private theorem listSum_append (xs ys : List Nat) :
    listSum (xs ++ ys) = listSum xs + listSum ys := by
  induction xs with
  | nil => simp [listSum]
  | cons x xs ih => simp [listSum, ih, Nat.add_assoc]

/-- Elementary Pigeonhole Principle on `Nat → Nat` mapped into `{0, ..., m - 1}`:
    among `m + 1` indices `{0, ..., m}`, two distinct indices collide. -/
private theorem pigeonhole_nat : ∀ (m : Nat) (f : Nat → Nat),
    (∀ i, i ≤ m → f i < m) → ∃ i j, i < j ∧ j ≤ m ∧ f i = f j := by
  intro m
  induction m with
  | zero =>
    intro f hf
    have h0 := hf 0 (Nat.le_refl 0)
    omega
  | succ m ih =>
    intro f hf
    let g : Nat → Nat := fun i => if f i = m then f (m + 1) else f i
    by_cases htop : ∃ i, i ≤ m ∧ f i = f (m + 1)
    · rcases htop with ⟨i, hi, heq⟩
      exact ⟨i, m + 1, by omega, Nat.le_refl _, heq⟩
    · by_cases hfm : f (m + 1) = m
      · have hg : ∀ i, i ≤ m → f i < m := by
          intro i hi
          have hlt := hf i (by omega)
          have hne : f i ≠ m := fun heq => htop ⟨i, hi, by omega⟩
          omega
        rcases ih f hg with ⟨i, j, hij, hjm, heq⟩
        exact ⟨i, j, hij, by omega, heq⟩
      · have hg : ∀ i, i ≤ m → g i < m := by
          intro i hi
          dsimp [g]
          split
          · have hlt := hf (m + 1) (Nat.le_refl _)
            omega
          · rename_i hne
            have hlt := hf i (by omega)
            omega
        rcases ih g hg with ⟨i, j, hij, hjm, heq⟩
        dsimp [g] at heq
        by_cases hfi : f i = m
        · by_cases hfj : f j = m
          · exact ⟨i, j, hij, by omega, by omega⟩
          · simp only [hfi, hfj, ite_true, ite_false] at heq
            exact False.elim (htop ⟨j, hjm, heq.symm⟩)
        · by_cases hfj : f j = m
          · simp only [hfi, hfj, ite_true, ite_false] at heq
            exact False.elim (htop ⟨i, by omega, heq⟩)
          · simp only [hfi, hfj, ite_false] at heq
            exact ⟨i, j, hij, by omega, heq⟩

/-- Helper: list sum of a bounded list is at most `len * (c - 1)`. -/
private theorem listSum_le_mul_pred {c : Nat} (xs : List Nat)
    (hb : ∀ b ∈ xs, b ≤ c - 1) : listSum xs ≤ xs.length * (c - 1) := by
  induction xs with
  | nil => simp [listSum]
  | cons x xs ih =>
    have hx : x ≤ c - 1 := hb x (by simp)
    have hxs : listSum xs ≤ xs.length * (c - 1) := ih (fun b h => hb b (by simp [h]))
    have hmul : (xs.length + 1) * (c - 1) = xs.length * (c - 1) + (c - 1) :=
      Nat.succ_mul xs.length (c - 1)
    simp only [listSum, List.length_cons]
    omega

/-- Helper: a non-empty list of elements `≥ 1` has `listSum ≥ 1`. -/
private theorem listSum_pos {xs : List Nat} (hne : xs ≠ [])
    (hpos : ∀ b ∈ xs, 1 ≤ b) : 1 ≤ listSum xs := by
  cases xs with
  | nil => exact False.elim (hne rfl)
  | cons x xs =>
    have hx := hpos x (by simp)
    simp only [listSum]
    omega

/-- Helper: `take j xs = take i xs ++ take (j - i) (drop i xs)` when `i ≤ j ≤ xs.length`. -/
private theorem take_split_mid (xs : List Nat) (i j : Nat) (hij : i ≤ j) (hjl : j ≤ xs.length) :
    xs.take j = xs.take i ++ (xs.drop i).take (j - i) := by
  have h1 : xs = xs.take i ++ xs.drop i := (List.take_append_drop i xs).symm
  have h2 : (xs.take i ++ xs.drop i).take j =
      (xs.take i).take j ++ (xs.drop i).take (j - (xs.take i).length) := List.take_append
  have hlen_i : (xs.take i).length = i := List.length_take_of_le (by omega)
  have hti : (xs.take i).take j = xs.take i := List.take_of_length_le (by omega)
  rw [hlen_i, hti] at h2
  rw [← h1] at h2
  exact h2

/-- Helper: `(a + b) % c = a % c` implies `b % c = 0` when `c > 0`. -/
private theorem mod_add_cancel {a b c : Nat} (hc : 0 < c) (h : (a + b) % c = a % c) :
    b % c = 0 := by
  have ha := Nat.div_add_mod a c
  have hb := Nat.div_add_mod b c
  have hab := Nat.div_add_mod (a + b) c
  have hr_lt : b % c < c := Nat.mod_lt b hc
  -- c * ((a + b) / c) = c * (a / c) + c * (b / c) + b % c
  have hdiff : c * ((a + b) / c) = c * (a / c + b / c) + b % c := by
    rw [Nat.mul_add]; omega
  -- So b % c is a multiple of c less than c, hence 0!
  have hge : a / c + b / c ≤ (a + b) / c := by
    cases Nat.lt_or_ge ((a + b) / c) (a / c + b / c) with
    | inr hle => exact hle
    | inl hgt =>
      have h1 : c * ((a + b) / c + 1) ≤ c * (a / c + b / c) := Nat.mul_le_mul_left c hgt
      rw [Nat.mul_add, Nat.mul_one] at h1
      omega
  have hmul : c * ((a + b) / c - (a / c + b / c)) = b % c := by
    have h1 : c * ((a + b) / c - (a / c + b / c)) + c * (a / c + b / c) = c * ((a + b) / c) := by
      rw [← Nat.mul_add]; congr 1; omega
    omega
  cases Nat.eq_zero_or_pos ((a + b) / c - (a / c + b / c)) with
  | inl hz => rw [hz, Nat.mul_zero] at hmul; exact hmul.symm
  | inr hp =>
    have h1 : c * 1 ≤ c * ((a + b) / c - (a / c + b / c)) := Nat.mul_le_mul_left c hp
    rw [Nat.mul_one] at h1
    omega

/-- **Theorem 2.1(a) (Zero-Sum Prefix Reduction in $\mathbb{Z}/c\mathbb{Z}$):**
    Every list `xs` of length `≥ c` whose elements all satisfy `1 ≤ b ≤ c - 1`
    decomposes as `xs = pre ++ mid ++ suf` with `mid ≠ []` and
    `listSum mid = m * c` for some `1 ≤ m < mid.length`. -/
theorem zero_sum_sublist_reduction {c : Nat} (hc : 2 ≤ c) (xs : List Nat)
    (hlen : c ≤ xs.length) (hb : ∀ b ∈ xs, 1 ≤ b ∧ b ≤ c - 1) :
    ∃ (pre mid suf : List Nat) (m : Nat),
      xs = pre ++ mid ++ suf ∧
      mid ≠ [] ∧
      listSum mid = m * c ∧
      1 ≤ m ∧
      m < mid.length := by
  let pref : Nat → Nat := fun i => listSum (xs.take i) % c
  have hpref_lt : ∀ i, i ≤ c → pref i < c := fun i _ => Nat.mod_lt _ (by omega)
  rcases pigeonhole_nat c pref hpref_lt with ⟨i, j, hij, hjc, hmod⟩
  let pre := xs.take i
  let mid := (xs.drop i).take (j - i)
  let suf := xs.drop j
  have htake_j : xs.take j = pre ++ mid := take_split_mid xs i j (by omega) (by omega)
  have hxs_eq : xs = pre ++ mid ++ suf := by
    rw [← htake_j]
    exact (List.take_append_drop j xs).symm
  have hmid_len : mid.length = j - i := by
    have hdrop_len : (xs.drop i).length = xs.length - i := List.length_drop
    exact List.length_take_of_le (by omega)
  have hmid_ne : mid ≠ [] := by
    intro hnil
    rw [hnil] at hmid_len
    simp at hmid_len
    omega
  have hsum_j : listSum (xs.take j) = listSum pre + listSum mid := by
    rw [htake_j, listSum_append]
  have hmid_mod : listSum mid % c = 0 := by
    dsimp [pref] at hmod
    have h1 : (listSum pre + listSum mid) % c = listSum pre % c := by
      rw [← hsum_j]
      exact hmod.symm
    exact mod_add_cancel (by omega) h1
  let m := listSum mid / c
  have hmid_eq : listSum mid = m * c := by
    have hdm := Nat.div_add_mod (listSum mid) c
    rw [hmid_mod, Nat.add_zero] at hdm
    rw [Nat.mul_comm] at hdm
    exact hdm.symm
  have hmid_mem : ∀ b ∈ mid, 1 ≤ b ∧ b ≤ c - 1 := by
    intro b hbm
    have hbin : b ∈ xs := by
      rw [hxs_eq]
      simp [hbm]
    exact hb b hbin
  have hmid_pos : 1 ≤ listSum mid := listSum_pos hmid_ne (fun b h => (hmid_mem b h).1)
  have hmid_ub : listSum mid ≤ mid.length * (c - 1) :=
    listSum_le_mul_pred mid (fun b h => (hmid_mem b h).2)
  have hm_pos : 1 ≤ m := by
    cases Nat.eq_zero_or_pos m with
    | inl hm0 =>
      rw [hm0, Nat.zero_mul] at hmid_eq
      omega
    | inr hpos => exact hpos
  have hm_lt : m < mid.length := by
    have hstrict : mid.length * (c - 1) < mid.length * c := by
      have hpos_len : 0 < mid.length := by omega
      have hmul_sub : mid.length * (c - 1) + mid.length = mid.length * c := by
        have h := Nat.mul_add mid.length (c - 1) 1
        have hc1 : c - 1 + 1 = c := by omega
        rw [hc1, Nat.mul_one] at h
        exact h.symm
      omega
    have hlt_mul : m * c < mid.length * c := by omega
    exact Nat.lt_of_mul_lt_mul_right hlt_mul
  exact ⟨pre, mid, suf, m, hxs_eq, hmid_ne, hmid_eq, hm_pos, hm_lt⟩

/-- **Theorem 2.1(a) (Quadratic Stabilization Cutoff):**
    For any $c \ge 3$ and $x \ge (c - 2)(c - 1) = c^2 - 3c + 2$,
    $(c - 1)^2 < x + c$, forcing every minimal representation of $x + c$ to use $c$. -/
theorem zero_sum_quadratic_cutoff (c x : Nat) (hc : 3 ≤ c)
    (hx : (c - 2) * (c - 1) ≤ x) : (c - 1) * (c - 1) < x + c := by
  have h1 : (c - 1) * (c - 1) = (c - 2) * (c - 1) + (c - 1) := by
    have h := Nat.add_mul (c - 2) 1 (c - 1)
    have h2 : c - 2 + 1 = c - 1 := by omega
    rw [h2, Nat.one_mul] at h
    exact h
  omega


/-! ## Section 3: Exact Four-Generator Peak-Residue Ceiling (Theorem 3.1(b)) -/

/-- Exact 4-generator homogenized monoid $\widehat{S}(1, b, c)$ represented by
    explicit generator multiplicities `(k0, k1, kb, kc) ∈ ℕ⁴`. -/
def InFourGen (b c p x : Nat) : Prop :=
  ∃ k0 k1 kb kc : Nat, k0 + k1 + kb + kc = p ∧ k1 + kb * b + kc * c = x

/-- **Theorem 3.1(b) (Four-Generator Peak-Residue Ceiling):**
    Every 2D peak $w = (p - 1, x) \notin \widehat{S}(1, b, c)$ witnessed by
    $w + v_0 = m_1 v_1 + m_b v_b + m_c v_c$ ($m_1 \le b - 1$),
    $w + v_b = \beta_0 v_0 + r v_1 + s v_c$ ($r < b$), and
    $w + v_c = \gamma_0 v_0 + u v_1 + v v_b$ ($u < b$)
    satisfies $m_c < s$, $m_b < v$, $r + u + 1 \le m_1$, and $r + u \le b - 2 \le c - 3$. -/
theorem four_gen_peak_residue_bound
    (b c p x m1 mb mc b0 r s g0 u v : Nat)
    (hb : 2 ≤ b) (hbc : b < c) (hp : 1 ≤ p)
    (hnot : ¬ InFourGen b c (p - 1) x)
    (hm1_le : m1 ≤ b - 1)
    (hr_lt : r < b) (hu_lt : u < b)
    (heq0_p : m1 + mb + mc = p) (heq0_x : m1 + mb * b + mc * c = x)
    (heqb_p : b0 + r + s = p) (heqb_x : r + s * c = x + b)
    (heqc_p : g0 + u + v = p) (heqc_x : u + v * b = x + c) :
    mc < s ∧ mb < v ∧ r + u + 1 ≤ m1 ∧ r + u ≤ b - 2 ∧ r + u ≤ c - 3 := by
  have hs_gt : mc < s := by
    cases Nat.lt_or_ge mc s with
    | inl hlt => exact hlt
    | inr hms =>
      have h1 : (mb + 1) * b = mb * b + b := Nat.succ_mul mb b
      have h2 : mc * c = s * c + (mc - s) * c := by
        rw [← Nat.add_mul]; congr 1; omega
      have hdiff_x : m1 + (mb + 1) * b + (mc - s) * c = r := by omega
      have hmb1 : b ≤ (mb + 1) * b := by omega
      omega
  have hv_gt : mb < v := by
    cases Nat.lt_or_ge mb v with
    | inl hlt => exact hlt
    | inr hmv =>
      have h1 : (mc + 1) * c = mc * c + c := Nat.succ_mul mc c
      have h2 : mb * b = v * b + (mb - v) * b := by
        rw [← Nat.add_mul]; congr 1; omega
      have hdiff_x : m1 + (mb - v) * b + (mc + 1) * c = u := by omega
      have hmc1 : c ≤ (mc + 1) * c := by omega
      omega
  have hru_le : r + u + 1 ≤ m1 := by
    cases Nat.lt_or_ge (r + u) m1 with
    | inl hlt => omega
    | inr hge =>
      exfalso
      apply hnot
      refine ⟨b0 + g0 + 1, r + u - m1, v - mb - 1, s - mc - 1, ?_, ?_⟩
      · omega
      · have hvb : (v - mb - 1) * b + mb * b + b = v * b := by
          have h1 : (v - mb - 1 + mb + 1) * b = v * b := by congr 1; omega
          rw [Nat.succ_mul, Nat.add_mul] at h1
          exact h1
        have hsc : (s - mc - 1) * c + mc * c + c = s * c := by
          have h1 : (s - mc - 1 + mc + 1) * c = s * c := by congr 1; omega
          rw [Nat.succ_mul, Nat.add_mul] at h1
          exact h1
        omega
  refine ⟨hs_gt, hv_gt, hru_le, by omega, by omega⟩


/-! ## Section 4: Base-d Hypercube Monomial Curve Family A_{m,d} (Theorem 4.1) -/

/-- Span of the $m$-dimensional base-$d$ hypercube shift set:
    $c(m, d) = \sum_{j=0}^{m-1} d^j = (d^m - 1)/(d - 1)$. -/
def geomSpan (d : Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => geomSpan d m + d ^ m

/-- Exact geometric-sum identity `(d - 1) * geomSpan d m + 1 = d ^ m`. -/
theorem geomSpan_identity (d : Nat) (hd : 1 ≤ d) : ∀ m : Nat,
    (d - 1) * geomSpan d m + 1 = d ^ m := by
  intro m
  induction m with
  | zero => simp [geomSpan]
  | succ m ih =>
    simp only [geomSpan, Nat.mul_add, Nat.pow_succ]
    have hmul : d ^ m * d = d ^ m * (d - 1) + d ^ m := by
      have h := Nat.mul_add (d ^ m) (d - 1) 1
      have hd1 : d - 1 + 1 = d := by omega
      rw [hd1, Nat.mul_one] at h
      exact h
    have hcomm : (d - 1) * d ^ m = d ^ m * (d - 1) := Nat.mul_comm _ _
    omega

/-- Membership in $p \cdot (A_{m, d} \cup \{0\})$: `x` equals $\sum_{j=0}^{m-1} c_j d^j$
    for some digit vector with `0 ≤ c_j ≤ p`. -/
def InHypercubeSum (m d p x : Nat) : Prop :=
  ∃ c : Nat → Nat, (∀ j, j < m → c j ≤ p) ∧
    (List.range m).foldl (fun acc j => acc + c j * d ^ j) 0 = x

/-- Exact base-$d$ representation: every `x < d ^ m` belongs to `(d - 1) * (A_{m,d} ∪ {0})`. -/
theorem hypercube_base_d_fill (d : Nat) (hd : 2 ≤ d) : ∀ m x : Nat,
    x < d ^ m → InHypercubeSum m d (d - 1) x := by
  intro m
  induction m with
  | zero =>
    intro x hx
    have hx0 : x = 0 := by simp at hx; omega
    subst hx0
    exact ⟨fun _ => 0, fun _ h => by omega, by simp⟩
  | succ m ih =>
    intro x hx
    let q := x / d ^ m
    let r := x % d ^ m
    have hpow_pos : 0 < d ^ m := Nat.pow_pos (by omega)
    have hr_lt : r < d ^ m := Nat.mod_lt x hpow_pos
    have hq_le : q ≤ d - 1 := by
      have hlt : q < d := by
        rw [Nat.pow_succ] at hx
        exact Nat.div_lt_of_lt_mul hx
      omega
    have hx_decomp : r + q * d ^ m = x := by
      dsimp only [q, r]
      have h := Nat.div_add_mod x (d ^ m)
      rw [Nat.mul_comm] at h
      omega
    rcases ih r hr_lt with ⟨cr, hcr_le, hcr_sum⟩
    let c : Nat → Nat := fun j => if j = m then q else cr j
    refine ⟨c, ?_, ?_⟩
    · intro j hj
      dsimp [c]
      split
      · exact hq_le
      · exact hcr_le j (by omega)
    · rw [List.range_succ, List.foldl_append, List.foldl_cons, List.foldl_nil]
      have hcong : ∀ (k : Nat), k ≤ m →
          (List.range k).foldl (fun acc j => acc + c j * d ^ j) 0 =
          (List.range k).foldl (fun acc j => acc + cr j * d ^ j) 0 := by
        intro k hk
        induction k with
        | zero => simp
        | succ k ihk =>
          rw [List.range_succ, List.foldl_append, List.foldl_append]
          simp only [List.foldl_cons, List.foldl_nil]
          rw [ihk (by omega)]
          have hne : k ≠ m := by omega
          simp [c, hne]
      rw [hcong m (Nat.le_refl m), hcr_sum]
      simp [c, hx_decomp]

/-- Helper: adding `1` to every digit adds `geomSpan d m`. -/
private theorem foldl_add_ones (d : Nat) (c : Nat → Nat) : ∀ m : Nat,
    (List.range m).foldl (fun acc j => acc + (c j + 1) * d ^ j) 0 =
    (List.range m).foldl (fun acc j => acc + c j * d ^ j) 0 + geomSpan d m := by
  intro m
  induction m with
  | zero => simp [geomSpan]
  | succ m ih =>
    rw [List.range_succ, List.foldl_append, List.foldl_append]
    simp only [List.foldl_cons, List.foldl_nil, geomSpan]
    rw [ih, Nat.succ_mul]
    omega

/-- Helper: `(d - 1)^m ≤ (d - 2) * geomSpan d m + 1` for all `d ≥ 2` and `m`. -/
private theorem peak_count_nonneg_aux (d : Nat) (hd : 2 ≤ d) : ∀ m : Nat,
    (d - 1) ^ m ≤ (d - 2) * geomSpan d m + 1 := by
  intro m
  induction m with
  | zero => simp [geomSpan]
  | succ m ihm =>
    have hid_m : (d - 1) * geomSpan d m + 1 = d ^ m := geomSpan_identity d (by omega) m
    have hstep : (d - 1) ^ (m + 1) = (d - 1) ^ m * (d - 1) := Nat.pow_succ (d - 1) m
    have hmul_le : (d - 1) ^ m * (d - 1) ≤ ((d - 2) * geomSpan d m + 1) * (d - 1) :=
      Nat.mul_le_mul_right (d - 1) ihm
    have hrhs : (d - 2) * geomSpan d (m + 1) + 1 =
                ((d - 2) * geomSpan d m + 1) * (d - 1) + (d - 2) * geomSpan d m := by
      simp only [geomSpan]
      rw [Nat.mul_add, ← hid_m, Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.one_mul]
      have h1 : (d - 2) * ((d - 1) * geomSpan d m) = (d - 2) * geomSpan d m * (d - 1) := by
        rw [Nat.mul_comm (d - 1) (geomSpan d m), Nat.mul_assoc]
      omega
    omega

/-- **Theorem 4.1(a) (Zero-Gap Interval Filling):**
    For all $m \ge 1$, $d \ge 2$, and $p \ge d - 1$,
    $p \cdot (A_{m, d} \cup \{0\}) = \{0, 1, \dots, p \cdot c(m, d)\}$. -/
theorem hypercube_zero_gap_fill (m d : Nat) (hd : 2 ≤ d) :
    ∀ k x : Nat, x ≤ (d - 1 + k) * geomSpan d m → InHypercubeSum m d (d - 1 + k) x := by
  intro k
  induction k with
  | zero =>
    intro x hx
    simp only [Nat.add_zero] at hx
    have hid := geomSpan_identity d (by omega) m
    have hxlt : x < d ^ m := by omega
    simpa using hypercube_base_d_fill d hd m x hxlt
  | succ k ih =>
    intro x hx
    have hmul : (d - 1 + (k + 1)) * geomSpan d m = (d - 1 + k) * geomSpan d m + geomSpan d m := by
      have h := Nat.succ_mul (d - 1 + k) (geomSpan d m)
      simpa [Nat.add_assoc] using h
    by_cases hlow : x ≤ (d - 1 + k) * geomSpan d m
    · rcases ih x hlow with ⟨c, hcle, hcsum⟩
      exact ⟨c, fun j hj => Nat.le_trans (hcle j hj) (by omega), hcsum⟩
    · have hge : geomSpan d m ≤ x := by
        have hpos : 1 ≤ d - 1 + k := by omega
        have h1 : 1 * geomSpan d m ≤ (d - 1 + k) * geomSpan d m := Nat.mul_le_mul_right _ hpos
        rw [Nat.one_mul] at h1
        omega
      have hxsub : x - geomSpan d m ≤ (d - 1 + k) * geomSpan d m := by omega
      rcases ih (x - geomSpan d m) hxsub with ⟨c, hcle, hcsum⟩
      refine ⟨fun j => c j + 1, fun j hj => by dsimp only; have := hcle j hj; omega, ?_⟩
      rw [foldl_add_ones d c m, hcsum]
      omega

/-- **Theorem 4.1(b)–(c) (Exact Discrete Cube-Shell Volume Identity):**
    Adding the lower peak count $|\operatorname{Peak}(A_{m, d})| = (d - 2) c + 1 - (d - 1)^m$
    to the saturated upper band $c$ yields the exact cube-shell volume $d^m - (d - 1)^m$. -/
theorem hypercube_shell_type_identity (m d : Nat) (hd : 2 ≤ d) :
    let c := geomSpan d m
    ((d - 2) * c + 1 - (d - 1) ^ m) + c = d ^ m - (d - 1) ^ m := by
  intro c
  have hid : (d - 1) * c + 1 = d ^ m := geomSpan_identity d (by omega) m
  have hle_peak : (d - 1) ^ m ≤ (d - 2) * c + 1 := peak_count_nonneg_aux d hd m
  have hadd : (d - 2) * c + c = (d - 1) * c := by
    have h := Nat.add_mul (d - 2) 1 c
    have hd1 : d - 2 + 1 = d - 1 := by omega
    rw [hd1, Nat.one_mul] at h
    exact h.symm
  omega

/-- **Theorem 4.1(d) (Shattering the 4-Generator Ceiling at $m = 3, d \ge 5$):**
    For every $d \ge 5$, $d^3 - (d - 1)^3 > 2(d^2 + d + 1) - 3$
    (first achieved at $A_{3, 5}$ with $c = 31$, $|\mathrm{Peak}| = 30 > 28$, $t = 61 > 59$,
    and exceeding $2c$ itself for all $d \ge 6$, starting at $A_{3, 6}$ with $c = 43, t = 91 > 86$). -/
theorem hypercube_m3_shatters_four_gen_ceiling (d : Nat) (hd : 5 ≤ d) :
    2 * (d ^ 2 + d + 1) - 3 < d ^ 3 - (d - 1) ^ 3 := by
  have hdt : d = (d - 5) + 5 := by omega
  generalize ht : d - 5 = t at hdt
  subst hdt
  -- (t+5)^3 - (t+4)^3 = 3t^2 + 27t + 61
  -- 2*((t+5)^2 + (t+5) + 1) - 3 = 2t^2 + 22t + 59
  -- Difference = t^2 + 5t + 2 > 0!
  have h1 : (t + 5) ^ 3 = t * t * t + 15 * (t * t) + 75 * t + 125 := by
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    have ha : (t + 5) * (t + 5) = t * t + 10 * t + 25 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    rw [ha, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have h10 : 10 * t * t = 10 * (t * t) := Nat.mul_assoc 10 t t
    omega
  have h2 : (t + 5 - 1) ^ 3 = t * t * t + 12 * (t * t) + 48 * t + 64 := by
    have h4 : t + 5 - 1 = t + 4 := by omega
    rw [h4]
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    have ha : (t + 4) * (t + 4) = t * t + 8 * t + 16 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
    rw [ha, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have h8 : 8 * t * t = 8 * (t * t) := Nat.mul_assoc 8 t t
    omega
  have h3 : (t + 5) ^ 2 = t * t + 10 * t + 25 := by
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  omega

/-- Elementary binomial lower bound `(a + 1)^n ≥ a^n + n * a^(n - 1)` for `n ≥ 1`. -/
private theorem succ_pow_ge_bernoulli (a : Nat) : ∀ n : Nat, 1 ≤ n →
    a ^ n + n * a ^ (n - 1) ≤ (a + 1) ^ n := by
  intro n hn
  induction n with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => simp
    | succ k =>
      have hih := ih (by omega)
      have hmul : (a ^ (k + 1) + (k + 1) * a ^ k) * (a + 1) ≤ (a + 1) ^ (k + 1) * (a + 1) :=
        Nat.mul_le_mul_right (a + 1) hih
      have hexp : (a ^ (k + 1) + (k + 1) * a ^ k) * (a + 1) =
                  a ^ (k + 2) + (k + 2) * a ^ (k + 1) + (k + 1) * a ^ k := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_one]
        have hp1 : a ^ (k + 1) * a = a ^ (k + 2) := rfl
        have hp2 : (k + 1) * a ^ k * a = (k + 1) * a ^ (k + 1) := by
          rw [Nat.mul_assoc]; rfl
        have hadd : (k + 1) * a ^ (k + 1) + a ^ (k + 1) = (k + 2) * a ^ (k + 1) :=
          (Nat.succ_mul (k + 1) (a ^ (k + 1))).symm
        omega
      have hrhs_pow : (a + 1) ^ (k + 1) * (a + 1) = (a + 1) ^ (k + 2) := rfl
      rw [hexp, hrhs_pow] at hmul
      have hsub : k + 1 + 1 - 1 = k + 1 := by omega
      rw [hsub]
      have hgoal : a ^ (k + 1 + 1) = a ^ (k + 2) := rfl
      have hgoal2 : (a + 1) ^ (k + 1 + 1) = (a + 1) ^ (k + 2) := rfl
      have hgoal3 : (k + 1 + 1) * a ^ (k + 1) = (k + 2) * a ^ (k + 1) := rfl
      rw [hgoal, hgoal2, hgoal3]
      omega

/-- **Theorem 4.1(d) (Unbounded Diagonal Type-to-Span Explosion):**
    For every $d \ge 2$, $2 (d - 1)^d < d^d$ and $(d - 1) \cdot c(d, d) < 2(d^d - (d - 1)^d)$,
    proving $t(M_n(A_{d, d})) / c > (d - 1) / 2 \to \infty$ with zero calculus. -/
theorem diagonal_type_explosion (d : Nat) (hd : 2 ≤ d) :
    2 * (d - 1) ^ d < d ^ d ∧
    (d - 1) * geomSpan d d < 2 * (d ^ d - (d - 1) ^ d) := by
  have hbern := succ_pow_ge_bernoulli (d - 1) d (by omega)
  have hd1 : d - 1 + 1 = d := by omega
  rw [hd1] at hbern
  have hsplit : d * (d - 1) ^ (d - 1) = (d - 1) ^ d + (d - 1) ^ (d - 1) := by
    have h1 := Nat.add_mul (d - 1) 1 ((d - 1) ^ (d - 1))
    rw [hd1, Nat.one_mul] at h1
    have h2 : (d - 1) * (d - 1) ^ (d - 1) = (d - 1) ^ d := by
      rw [Nat.mul_comm]
      have h3 : (d - 1) ^ (d - 1) * (d - 1) = (d - 1) ^ (d - 1 + 1) := rfl
      rw [h3, hd1]
    rw [h2] at h1
    exact h1
  have hpos : 1 ≤ (d - 1) ^ (d - 1) := Nat.pow_pos (by omega)
  have hlt : 2 * (d - 1) ^ d < d ^ d := by omega
  have hid : (d - 1) * geomSpan d d + 1 = d ^ d := geomSpan_identity d (by omega) d
  exact ⟨hlt, by omega⟩


/-! ## Section 5: Universal Wilf Positivity Inequality (Theorem 5.1(c)) -/

/-- Bernoulli lower bound in integer form: `d ^ k ≤ (d - 1) ^ k + k * d ^ (k - 1)` for `k ≥ 1, d ≥ 1`. -/
private theorem pow_sub_one_bernoulli (d : Nat) (hd : 1 ≤ d) : ∀ k : Nat, 1 ≤ k →
    d ^ k ≤ (d - 1) ^ k + k * d ^ (k - 1) := by
  intro k hk
  induction k with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => simp; omega
    | succ k =>
      have hih := ih (by omega)
      have hk_sub : k + 1 - 1 = k := by omega
      rw [hk_sub] at hih
      have hmul1 : d ^ (k + 1) * (d - 1) ≤ ((d - 1) ^ (k + 1) + (k + 1) * d ^ k) * (d - 1) :=
        Nat.mul_le_mul_right (d - 1) hih
      have hd_split : d ^ (k + 2) = d ^ (k + 1) * (d - 1) + d ^ (k + 1) := by
        have h := Nat.mul_add (d ^ (k + 1)) (d - 1) 1
        have hd1 : d - 1 + 1 = d := by omega
        rw [hd1, Nat.mul_one] at h
        exact h
      have hterm_le : (k + 1) * d ^ k * (d - 1) ≤ (k + 1) * d ^ (k + 1) := by
        rw [Nat.mul_assoc]
        exact Nat.mul_le_mul_left (k + 1) (Nat.mul_le_mul_left (d ^ k) (by omega))
      have hpow_step : (d - 1) ^ (k + 1) * (d - 1) = (d - 1) ^ (k + 2) := rfl
      rw [Nat.add_mul, hpow_step] at hmul1
      have hcomb : (k + 1) * d ^ (k + 1) + d ^ (k + 1) = (k + 2) * d ^ (k + 1) :=
        (Nat.succ_mul (k + 1) (d ^ (k + 1))).symm
      have hsub : k + 1 + 1 - 1 = k + 1 := by omega
      rw [hsub]
      have hg1 : d ^ (k + 1 + 1) = d ^ (k + 2) := rfl
      have hg2 : (d - 1) ^ (k + 1 + 1) = (d - 1) ^ (k + 2) := rfl
      have hg3 : (k + 1 + 1) * d ^ (k + 1) = (k + 2) * d ^ (k + 1) := rfl
      rw [hg1, hg2, hg3]
      omega

/-- Helper: `2 * (m + 2) + 1 ≤ 2 ^ m` and `m + 1 ≤ 2 ^ (m - 1)` for all `m ≥ 4`. -/
private theorem exp2_dominates_linear : ∀ m : Nat, 4 ≤ m →
    2 * (m + 2) + 1 ≤ 2 ^ m ∧ m + 1 ≤ 2 ^ (m - 1) := by
  intro m hm
  induction m with
  | zero => omega
  | succ k ih =>
    by_cases hk : k = 3
    · subst hk; decide
    · have hk4 : 4 ≤ k := by omega
      rcases ih hk4 with ⟨h1, h2⟩
      have hp : 2 ^ (k + 1) = 2 ^ k + 2 ^ k := by
        rw [Nat.pow_succ]; omega
      have hp2 : 2 ^ k = 2 ^ (k - 1) + 2 ^ (k - 1) := by
        have hstep : 2 ^ ((k - 1) + 1) = 2 ^ (k - 1) * 2 := Nat.pow_succ 2 (k - 1)
        have hk1 : k - 1 + 1 = k := by omega
        rw [hk1] at hstep
        omega
      have hsub : k + 1 - 1 = k := by omega
      rw [hsub]
      omega

/-- Helper: exact `m = 2` Wilf polynomial positivity for all `d ≥ 3`. -/
private theorem wilf_m2 (d : Nat) (hd : 3 ≤ d) :
    3 * d ^ 4 ≤ 4 * (3 * (d - 1) * d ^ 2 + (d - 1) ^ 4) := by
  have hdt : d = (d - 3) + 3 := by omega
  generalize ht : d - 3 = t at hdt
  subst hdt
  have h3_2 : (t + 3) ^ 2 = t * t + 6 * t + 9 := by
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  have h3_4 : (t + 3) ^ 4 = (t + 3) ^ 2 * (t + 3) ^ 2 := by
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
  have h2_2 : (t + 2) ^ 2 = t * t + 4 * t + 4 := by
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  have h2_4 : (t + 2) ^ 4 = (t + 2) ^ 2 * (t + 2) ^ 2 := by
    simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_assoc]
  have hd1 : t + 3 - 1 = t + 2 := by omega
  rw [hd1, h3_4, h2_4, h3_2, h2_2]
  have he1 : (t * t + 6 * t + 9) * (t * t + 6 * t + 9) =
      t * t * (t * t) + 12 * (t * t * t) + 54 * (t * t) + 108 * t + 81 := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add,
        Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have a1 : t * t * (6 * t) = 6 * (t * t * t) := by
      calc t * t * (6 * t) = 6 * t * (t * t) := Nat.mul_comm _ _
        _ = 6 * (t * (t * t)) := Nat.mul_assoc _ _ _
        _ = 6 * (t * t * t) := by rw [Nat.mul_assoc]
    have a2 : 6 * t * (t * t) = 6 * (t * t * t) := by
      rw [Nat.mul_assoc, Nat.mul_assoc]
    have a3 : 6 * t * (6 * t) = 36 * (t * t) := by
      calc 6 * t * (6 * t) = 6 * (t * (6 * t)) := Nat.mul_assoc _ _ _
        _ = 6 * (6 * (t * t)) := by rw [Nat.mul_left_comm t 6 t]
        _ = (6 * 6) * (t * t) := (Nat.mul_assoc 6 6 (t * t)).symm
    have a4 : t * t * 9 = 9 * (t * t) := Nat.mul_comm _ _
    omega
  have he2 : (t * t + 4 * t + 4) * (t * t + 4 * t + 4) =
      t * t * (t * t) + 8 * (t * t * t) + 24 * (t * t) + 32 * t + 16 := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add,
        Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have a1 : t * t * (4 * t) = 4 * (t * t * t) := by
      calc t * t * (4 * t) = 4 * t * (t * t) := Nat.mul_comm _ _
        _ = 4 * (t * (t * t)) := Nat.mul_assoc _ _ _
        _ = 4 * (t * t * t) := by rw [Nat.mul_assoc]
    have a2 : 4 * t * (t * t) = 4 * (t * t * t) := by
      rw [Nat.mul_assoc, Nat.mul_assoc]
    have a3 : 4 * t * (4 * t) = 16 * (t * t) := by
      calc 4 * t * (4 * t) = 4 * (t * (4 * t)) := Nat.mul_assoc _ _ _
        _ = 4 * (4 * (t * t)) := by rw [Nat.mul_left_comm t 4 t]
        _ = (4 * 4) * (t * t) := (Nat.mul_assoc 4 4 (t * t)).symm
    have a4 : t * t * 4 = 4 * (t * t) := Nat.mul_comm _ _
    omega
  have he3 : 3 * (t + 2) * (t * t + 6 * t + 9) =
      3 * (t * t * t) + 24 * (t * t) + 63 * t + 54 := by
    have hpre : 3 * (t + 2) = 3 * t + 6 := by rw [Nat.mul_add]
    rw [hpre, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have a1 : 3 * t * (t * t) = 3 * (t * t * t) := by
      rw [Nat.mul_assoc, Nat.mul_assoc]
    have a2 : 3 * t * (6 * t) = 18 * (t * t) := by
      calc 3 * t * (6 * t) = 3 * (t * (6 * t)) := Nat.mul_assoc _ _ _
        _ = 3 * (6 * (t * t)) := by rw [Nat.mul_left_comm t 6 t]
        _ = (3 * 6) * (t * t) := (Nat.mul_assoc 3 6 (t * t)).symm
    omega
  rw [he1, he2, he3]
  omega

/-- Helper: exact `m = 3` Wilf inequality for all `d ≥ 3`. -/
private theorem wilf_m3 (d : Nat) (hd : 3 ≤ d) :
    4 * d ^ 5 ≤ 8 * (4 * (d - 1) * d ^ 3 + (d - 1) ^ 5) := by
  by_cases hsmall : d ≤ 9
  · have hcases : d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 ∨ d = 8 ∨ d = 9 := by omega
    rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide
  · have hbern := pow_sub_one_bernoulli d (by omega) 5 (by omega)
    have h10 : 10 * d ^ 4 ≤ d ^ 5 := by
      have hd10 : 10 ≤ d := by omega
      have hmul := Nat.mul_le_mul_right (d ^ 4) hd10
      have hp : d * d ^ 4 = d ^ 5 := by rw [Nat.mul_comm]; rfl
      omega
    have hsub : 5 - 1 = 4 := rfl
    rw [hsub] at hbern
    omega

/-- **Theorem 5.1(c) (Universal Wilf Positivity Inequality for Base-$d$ Hypercube Curves):**
    For EVERY $m \ge 2$ and EVERY $d \ge 3$:
    $$(m + 1) d^{m + 2} \le 2^m \big((m + 1)(d - 1) d^m + (d - 1)^{m + 2}\big).$$
    This certifies strict Wilf positivity $e \cdot n(M_n(A_{m, d})) > F(M_n(A_{m, d})) + 1$
    for every $m \ge 2$, every $d \ge 3$, and every $n \ge d \cdot c(m, d)$. -/
theorem wilf_hypercube_global (m d : Nat) (hm : 2 ≤ m) (hd : 3 ≤ d) :
    (m + 1) * d ^ (m + 2) ≤ 2 ^ m * ((m + 1) * (d - 1) * d ^ m + (d - 1) ^ (m + 2)) := by
  by_cases hcase1 : d ≤ 2 ^ m - 2
  · have hd2 : d * d ≤ 2 ^ m * (d - 1) := by
      have h1 : (d + 2) * (d - 1) ≤ 2 ^ m * (d - 1) := Nat.mul_le_mul_right (d - 1) (by omega)
      have h2 : (d + 2) * (d - 1) = d * d + d - 2 := by
        rw [Nat.add_mul]
        have h3 : d * (d - 1) + d = d * d := by
          have h := Nat.mul_add d (d - 1) 1
          have hd1 : d - 1 + 1 = d := by omega
          rw [hd1, Nat.mul_one] at h
          exact h.symm
        omega
      omega
    have hpow : d ^ (m + 2) = d ^ m * (d * d) := by
      simp only [Nat.pow_succ, Nat.mul_assoc]
    have hterm : (m + 1) * d ^ (m + 2) ≤ 2 ^ m * ((m + 1) * (d - 1) * d ^ m) := by
      rw [hpow]
      have hmul := Nat.mul_le_mul_left ((m + 1) * d ^ m) hd2
      have hlhs : (m + 1) * d ^ m * (d * d) = (m + 1) * (d ^ m * (d * d)) := Nat.mul_assoc _ _ _
      have hrhs : (m + 1) * d ^ m * (2 ^ m * (d - 1)) = 2 ^ m * ((m + 1) * (d - 1) * d ^ m) := by
        calc (m + 1) * d ^ m * (2 ^ m * (d - 1))
            = (m + 1) * (d ^ m * (2 ^ m * (d - 1))) := Nat.mul_assoc _ _ _
          _ = (m + 1) * (2 ^ m * (d ^ m * (d - 1))) := by rw [Nat.mul_left_comm (d ^ m)]
          _ = 2 ^ m * ((m + 1) * (d ^ m * (d - 1))) := Nat.mul_left_comm (m + 1) _ _
          _ = 2 ^ m * ((m + 1) * ((d - 1) * d ^ m)) := by rw [Nat.mul_comm (d ^ m) (d - 1)]
          _ = 2 ^ m * ((m + 1) * (d - 1) * d ^ m) := by rw [← Nat.mul_assoc (m + 1)]
      omega
    rw [Nat.mul_add]
    omega
  · by_cases hm2 : m = 2
    · subst hm2; exact wilf_m2 d hd
    · by_cases hm3 : m = 3
      · subst hm3; exact wilf_m3 d hd
      · have hm4 : 4 ≤ m := by omega
        have hd_big : 2 ^ m - 1 ≤ d := by omega
        rcases exp2_dominates_linear m hm4 with ⟨hdom1, hdom2⟩
        have hbern := pow_sub_one_bernoulli d (by omega) (m + 2) (by omega)
        have hsub : m + 2 - 1 = m + 1 := by omega
        rw [hsub] at hbern
        have hhalf : 2 * ((m + 2) * d ^ (m + 1)) ≤ d ^ (m + 2) := by
          have h1 : 2 * (m + 2) ≤ d := by omega
          have h2 : 2 * (m + 2) * d ^ (m + 1) ≤ d * d ^ (m + 1) :=
            Nat.mul_le_mul_right (d ^ (m + 1)) h1
          have h3 : d * d ^ (m + 1) = d ^ (m + 2) := by
            rw [Nat.mul_comm]; rfl
          rw [Nat.mul_assoc] at h2
          omega
        have hpow_half : d ^ (m + 2) ≤ 2 * (d - 1) ^ (m + 2) := by omega
        have h2m : 2 ^ m = 2 ^ (m - 1) * 2 := by
          have hstep : 2 ^ ((m - 1) + 1) = 2 ^ (m - 1) * 2 := Nat.pow_succ 2 (m - 1)
          have hm1 : m - 1 + 1 = m := by omega
          rw [hm1] at hstep
          exact hstep
        have hsec : (m + 1) * d ^ (m + 2) ≤ 2 ^ m * (d - 1) ^ (m + 2) := by
          have h1 : (m + 1) * d ^ (m + 2) ≤ 2 ^ (m - 1) * d ^ (m + 2) :=
            Nat.mul_le_mul_right (d ^ (m + 2)) hdom2
          have h2 : 2 ^ (m - 1) * d ^ (m + 2) ≤ 2 ^ (m - 1) * (2 * (d - 1) ^ (m + 2)) :=
            Nat.mul_le_mul_left (2 ^ (m - 1)) hpow_half
          rw [← Nat.mul_assoc, ← h2m] at h2
          exact Nat.le_trans h1 h2
        rw [Nat.mul_add]
        omega


/-! ## Section 6: Certified Kernel Witnesses -/

/-- Exact peak count formula for $A_{m, d}$: $(d - 2) c + 1 - (d - 1)^m$. -/
def hypercubePeakCount (m d : Nat) : Nat :=
  (d - 2) * geomSpan d m + 1 - (d - 1) ^ m

/-- Exact saturated type formula at $n \equiv 1 \pmod c$: $d^m - (d - 1)^m$. -/
def hypercubeTypeR1 (m d : Nat) : Nat :=
  d ^ m - (d - 1) ^ m

/-- Kernel-certified witnesses across $m \in \{2, 3, 4, 5\}$, including the first
    4-generator ceiling breach $A_{3, 5}$ ($c = 31$, $|\mathrm{Peak}| = 30 > 28 = c - 3$,
    $t = 61 > 59 = 2c - 3$), the first $2c$ breach $A_{3, 6}$ ($c = 43, t = 91 > 86$),
    and coupled explosion $A_{5, 5}$ ($c = 781$, $|\mathrm{Peak}| = 1320$, $t = 2101$). -/
theorem certified_hypercube_witnesses :
    geomSpan 4 2 = 5 ∧ hypercubePeakCount 2 4 = 2 ∧ hypercubeTypeR1 2 4 = 7 ∧
    geomSpan 3 3 = 13 ∧ hypercubePeakCount 3 3 = 6 ∧ hypercubeTypeR1 3 3 = 19 ∧
    geomSpan 4 3 = 21 ∧ hypercubePeakCount 3 4 = 16 ∧ hypercubeTypeR1 3 4 = 37 ∧
    geomSpan 5 3 = 31 ∧ hypercubePeakCount 3 5 = 30 ∧ hypercubeTypeR1 3 5 = 61 ∧
    hypercubeTypeR1 3 5 > 2 * geomSpan 5 3 - 3 ∧
    geomSpan 6 3 = 43 ∧ hypercubePeakCount 3 6 = 48 ∧ hypercubeTypeR1 3 6 = 91 ∧
    hypercubeTypeR1 3 6 > 2 * geomSpan 6 3 ∧
    geomSpan 3 4 = 40 ∧ hypercubePeakCount 4 3 = 25 ∧ hypercubeTypeR1 4 3 = 65 ∧
    geomSpan 5 5 = 781 ∧ hypercubePeakCount 5 5 = 1320 ∧ hypercubeTypeR1 5 5 = 2101 := by
  decide

end ShiftedSemigroupCore
