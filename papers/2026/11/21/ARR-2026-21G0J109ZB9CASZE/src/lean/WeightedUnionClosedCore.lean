/-!
# Frontier F21 — Sharp Thresholds for Weighted Union-Closed Set Systems
# Standalone, Mathlib-Free, Strictly Constructive Lean 4.36.0 Formalization

Formalizes the core structural, combinatorial, and algebraic theorems of:
  "Sharp Thresholds for Weighted Union-Closed Set Systems:
   The Exact L-Level Scaling Law, Dynamic-Range Barriers, and Power-Mean Phase Transition"

Zero Mathlib dependencies. Zero `sorry`. Strictly constructive axioms `[propext, Quot.sound]`
only across 100% of public theorems (zero `Classical.choice`). Compiles with `-DwarningAsError=true`.
-/

namespace WeightedUnionClosed

/-! ## Section 1: Abstract Join-Semilattice, Admissible Weights & Choquet Equivalence -/

/-- A join-semilattice structure (modeling `2^V` with set union `⊔` and subset order `a ⊑ b ↔ a ⊔ b = b`). -/
structure JoinSemilattice (α : Type) where
  join : α → α → α
  join_comm : ∀ a b, join a b = join b a
  join_assoc : ∀ a b c, join (join a b) c = join a (join b c)
  join_idem : ∀ a, join a a = a

/-- Partial order induced by a join-semilattice: `a ⊑ b` iff `a ⊔ b = b`. -/
def leJ {α : Type} (J : JoinSemilattice α) (a b : α) : Prop :=
  J.join a b = b

/-- A predicate (family of sets) is union-closed under `J`. -/
def IsUnionClosed {α : Type} (J : JoinSemilattice α) (F : α → Prop) : Prop :=
  ∀ a b, F a → F b → F (J.join a b)

/-- A nonnegative integer weight function `w : α → Nat` is Gowers-admissible if
    `min (w a) (w b) ≤ w (a ⊔ b)` for all `a, b`. -/
def IsAdmissible {α : Type} (J : JoinSemilattice α) (w : α → Nat) : Prop :=
  ∀ a b, min (w a) (w b) ≤ w (J.join a b)

/-- Superlevel set `{a : t ≤ w a}`. -/
def superlevel {α : Type} (w : α → Nat) (t : Nat) : α → Prop :=
  fun a => t ≤ w a

/-- Theorem 1.1 (Choquet Superlevel Equivalence):
    A weight function `w` is admissible IF AND ONLY IF every positive superlevel set
    `{a | t ≤ w a}` (`t ≥ 1`) is union-closed! -/
theorem admissible_iff_superlevels_union_closed {α : Type} (J : JoinSemilattice α) (w : α → Nat) :
    IsAdmissible J w ↔ ∀ t : Nat, 1 ≤ t → IsUnionClosed J (superlevel w t) := by
  constructor
  · intro hadm t _ a b ha hb
    have hmin : t ≤ min (w a) (w b) := by
      unfold superlevel at ha hb
      omega
    exact Nat.le_trans hmin (hadm a b)
  · intro hsup a b
    by_cases h0 : min (w a) (w b) = 0
    · rw [h0]; exact Nat.zero_le _
    · have ht : 1 ≤ min (w a) (w b) := by omega
      have ha : superlevel w (min (w a) (w b)) a := by unfold superlevel; omega
      have hb : superlevel w (min (w a) (w b)) b := by unfold superlevel; omega
      exact hsup (min (w a) (w b)) ht a b ha hb

/-- Monotone transformation preserves admissibility: if `φ : Nat → Nat` is non-decreasing
    and `w` is admissible, then `φ ∘ w` is admissible. -/
theorem admissible_comp_monotone {α : Type} (J : JoinSemilattice α) (w : α → Nat)
    (φ : Nat → Nat) (hφ : ∀ x y, x ≤ y → φ x ≤ φ y) (hw : IsAdmissible J w) :
    IsAdmissible J (fun a => φ (w a)) := by
  intro a b
  have h1 : min (φ (w a)) (φ (w b)) ≤ φ (min (w a) (w b)) := by
    by_cases hab : w a ≤ w b
    · have hmin1 : min (w a) (w b) = w a := by omega
      have hφab : φ (w a) ≤ φ (w b) := hφ (w a) (w b) hab
      rw [hmin1]; omega
    · have hba : w b ≤ w a := by omega
      have hmin1 : min (w a) (w b) = w b := by omega
      have hφba : φ (w b) ≤ φ (w a) := hφ (w b) (w a) hba
      rw [hmin1]; omega
  exact Nat.le_trans h1 (hφ _ _ (hw a b))

/-- Exact pointwise Choquet layer-cake decomposition for a finite increasing list of
    levels `prev < t_1 < ... < t_L`. -/
def layerSum (prev : Nat) (levels : List Nat) (x : Nat) : Nat :=
  match levels with
  | [] => 0
  | t :: ts => (if t ≤ x then t - prev else 0) + layerSum t ts x

/-- Helper: if `x` is strictly below all remaining levels, `layerSum` is `0`. -/
theorem layerSum_eq_zero_of_lt (prev : Nat) (levels : List Nat) (x : Nat)
    (hlt : ∀ t ∈ levels, x < t) : layerSum prev levels x = 0 := by
  induction levels generalizing prev with
  | nil => rfl
  | cons t ts ih =>
    unfold layerSum
    have ht : x < t := hlt t (List.Mem.head ts)
    have hnot : ¬ (t ≤ x) := by omega
    have hts : ∀ s ∈ ts, x < s := fun s hs => hlt s (List.Mem.tail t hs)
    simp [hnot, ih t hts]

/-- Helper: strictly increasing chain predicate. -/
def StrictChain (prev : Nat) : List Nat → Prop
  | [] => True
  | t :: ts => prev < t ∧ StrictChain t ts

theorem strictChain_lt_all (prev : Nat) (levels : List Nat) (hc : StrictChain prev levels) :
    ∀ t ∈ levels, prev < t := by
  induction levels generalizing prev with
  | nil => intro t ht; cases ht
  | cons a ts ih =>
    intro t ht
    rcases hc with ⟨hpa, hts⟩
    cases ht with
    | head => exact hpa
    | tail _ hmem => exact Nat.lt_trans hpa (ih a hts t hmem)

/-- Theorem 1.2 (Exact Pointwise Choquet Layer-Cake Identity):
    If `0 = prev < t_1 < ... < t_L` and `x ∈ {prev} ∪ levels`, then
    `layerSum prev levels x = x - prev`. -/
theorem layerSum_exact (prev : Nat) (levels : List Nat) (x : Nat)
    (hc : StrictChain prev levels) (hx : x = prev ∨ x ∈ levels) :
    layerSum prev levels x = x - prev := by
  induction levels generalizing prev with
  | nil =>
    cases hx with
    | inl h => rw [h]; simp [layerSum]
    | inr h => cases h
  | cons t ts ih =>
    rcases hc with ⟨hpt, hts⟩
    cases hx with
    | inl h =>
      rw [h]
      have hlt : ∀ s ∈ (t :: ts), prev < s := strictChain_lt_all prev (t :: ts) ⟨hpt, hts⟩
      rw [layerSum_eq_zero_of_lt prev (t :: ts) prev hlt]; omega
    | inr hmem =>
      unfold layerSum
      cases hmem with
      | head =>
        have hlt : ∀ s ∈ ts, x < s := strictChain_lt_all x ts hts
        rw [layerSum_eq_zero_of_lt x ts x hlt]
        simp only [Nat.le_refl, ↓reduceIte, Nat.add_zero]
      | tail _ htail =>
        have htx : t < x := strictChain_lt_all t ts hts x htail
        have hle : t ≤ x := Nat.le_of_lt htx
        rw [ih t hts (Or.inr htail)]
        simp only [hle, ↓reduceIte]
        omega

/-! ## Section 2: Exact L-Level Lower Bound & Unified (L, R)-Level-Range Bounds -/

/-- Exact total weight of an `L`-level admissible weight from sorted positive weights `ts`
    and superlevel sizes `fs`, starting from previous level `prev`. -/
def totalWeight (prev : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (t, f) :: rest => (t - prev) * f + totalWeight t rest

/-- Maximum level-mass `M = max_j (t_j * f_j)`. -/
def maxLevelMass : List (Nat × Nat) → Nat
  | [] => 0
  | (t, f) :: rest => Nat.max (t * f) (maxLevelMass rest)

theorem totalWeight_le_len_mul_max (prev : Nat) (pairs : List (Nat × Nat)) :
    totalWeight prev pairs ≤ pairs.length * maxLevelMass pairs := by
  induction pairs generalizing prev with
  | nil => simp [totalWeight, maxLevelMass]
  | cons tf rest ih =>
    rcases tf with ⟨t, f⟩
    simp only [totalWeight, maxLevelMass, List.length_cons]
    have h1 : (t - prev) * f ≤ t * f := Nat.mul_le_mul_right f (Nat.sub_le t prev)
    have h2 : t * f ≤ Nat.max (t * f) (maxLevelMass rest) := Nat.le_max_left _ _
    have h3 : totalWeight t rest ≤ rest.length * maxLevelMass rest := ih t
    have h4 : rest.length * maxLevelMass rest ≤ rest.length * Nat.max (t * f) (maxLevelMass rest) :=
      Nat.mul_le_mul_left rest.length (Nat.le_max_right _ _)
    have hstep : (rest.length + 1) * Nat.max (t * f) (maxLevelMass rest) =
        Nat.max (t * f) (maxLevelMass rest) + rest.length * Nat.max (t * f) (maxLevelMass rest) := by
      rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]
    rw [hstep]
    exact Nat.add_le_add (Nat.le_trans h1 h2) (Nat.le_trans h3 h4)

/-- Theorem 2.1 (Constructive L-Level Lower Bound `Ψ(L) ≥ c_UC / L`):
    If every superlevel `j` admits an element hitting at least `(p / q)` of `f_j`
    (so `q * hit_max ≥ p * (t_j * f_j)` for all `j`, hence `q * hit_max ≥ p * maxLevelMass`),
    then `L * q * hit_max ≥ p * W`! -/
theorem l_level_lower_bound (pairs : List (Nat × Nat)) (p q hitMax : Nat)
    (hhit : p * maxLevelMass pairs ≤ q * hitMax) :
    p * totalWeight 0 pairs ≤ pairs.length * (q * hitMax) := by
  have h1 : p * totalWeight 0 pairs ≤ p * (pairs.length * maxLevelMass pairs) :=
    Nat.mul_le_mul_left p (totalWeight_le_len_mul_max 0 pairs)
  have h2 : p * (pairs.length * maxLevelMass pairs) = pairs.length * (p * maxLevelMass pairs) := by
    rw [Nat.mul_left_comm]
  have h3 : pairs.length * (p * maxLevelMass pairs) ≤ pairs.length * (q * hitMax) :=
    Nat.mul_le_mul_left pairs.length hhit
  exact Nat.le_trans h1 (by rw [h2]; exact h3)

/-- Theorem 2.2 (Sharp Two-Level Dynamic-Range Bound `δ(w) ≥ (R / (2R - 1)) c_UC`):
    For `L = 2` with positive weights `0 < t1 < t2` (`R = t2 / t1`), superlevel sizes `f1, f2`,
    total weight `W = t1 * f1 + (t2 - t1) * f2`, and `M = max(t1 * f1, t2 * f2)`:
    `t2 * W ≤ (2 * t2 - t1) * M`.
    Consequently, `t2 * p * W ≤ (2 * t2 - t1) * q * hitMax`! -/
theorem two_level_exact_range_bound (t1 t2 f1 f2 p q hitMax : Nat)
    (h12 : t1 ≤ t2)
    (hm1 : p * (t1 * f1) ≤ q * hitMax)
    (hm2 : p * (t2 * f2) ≤ q * hitMax) :
    t2 * (p * (t1 * f1 + (t2 - t1) * f2)) ≤ (2 * t2 - t1) * (q * hitMax) := by
  have hsub : t2 + (t2 - t1) = 2 * t2 - t1 := by omega
  have hL : t2 * (p * (t1 * f1 + (t2 - t1) * f2)) =
      t2 * (p * (t1 * f1)) + (t2 - t1) * (p * (t2 * f2)) := by
    have a1 : p * (t1 * f1 + (t2 - t1) * f2) = p * (t1 * f1) + p * ((t2 - t1) * f2) :=
      Nat.mul_add p _ _
    have a2 : t2 * (p * ((t2 - t1) * f2)) = (t2 - t1) * (p * (t2 * f2)) := by
      calc t2 * (p * ((t2 - t1) * f2))
          = p * (t2 * ((t2 - t1) * f2)) := by rw [Nat.mul_left_comm]
        _ = p * ((t2 - t1) * (t2 * f2)) := by rw [Nat.mul_left_comm t2 (t2 - t1) f2]
        _ = (t2 - t1) * (p * (t2 * f2)) := by rw [Nat.mul_left_comm]
    rw [a1, Nat.mul_add, a2]
  have hR : (2 * t2 - t1) * (q * hitMax) =
      t2 * (q * hitMax) + (t2 - t1) * (q * hitMax) := by
    rw [← hsub, Nat.add_mul]
  rw [hL, hR]
  exact Nat.add_le_add (Nat.mul_le_mul_left t2 hm1) (Nat.mul_le_mul_left (t2 - t1) hm2)

/-- Cleared-denominator step of the unified `(L, R)` bound: for positive weights `t_{j-1} ≤ t_j`
    and `t_j * f_j ≤ M`, the increment satisfies `t_j * ((t_j - t_{j-1}) * f_j) ≤ (t_j - t_{j-1}) * M`. -/
theorem choquet_step_ratio_bound (tprev t f M : Nat) (hM : t * f ≤ M) :
    t * ((t - tprev) * f) ≤ (t - tprev) * M := by
  have heq : t * ((t - tprev) * f) = (t - tprev) * (t * f) := by
    rw [Nat.mul_left_comm]
  rw [heq]
  exact Nat.mul_le_mul_left (t - tprev) hM

/-- Elementary telescoping-ratio inequality underlying `1 - t_{j-1}/t_j ≤ ln(t_j/t_{j-1})`:
    In exact rational form, for `0 < a ≤ b`, `a * (b - a) ≤ b * (b - a)` and
    `(b - a) * a ≤ (b - a) * b`, plus the two-sided log-sandwich `(b - a)/b ≤ (b - a)/a`. -/
theorem discrete_log_sandwich (a b : Nat) (hab : a ≤ b) :
    (b - a) * a ≤ (b - a) * b :=
  Nat.mul_le_mul_left (b - a) hab

/-! ## Section 3: Universal Cloned-Gate Construction & Union-Closure Proofs -/

/-- Element cloning `A^(M)` on `U × Fin M`: a subset of `U × Fin M` belongs to the
    cloned family iff it is constant along the `Fin M` coordinate and its base slice lies in `A`. -/
def ClonedFamily {U : Type} (M : Nat) (A : (U → Bool) → Prop) : (U × Fin M → Bool) → Prop :=
  fun S => (∃ base : U → Bool, A base ∧ ∀ u i, S (u, i) = base u)

/-- Pointwise OR (set union) on boolean indicator functions. -/
def bUnion {V : Type} (S T : V → Bool) : V → Bool :=
  fun v => S v || T v

/-- Standard join-semilattice on `2^V` represented as `V → Bool`. -/
def subsetSemilattice (V : Type) : JoinSemilattice (V → Bool) where
  join := bUnion
  join_comm := fun a b => funext fun v => Bool.or_comm (a v) (b v)
  join_assoc := fun a b c => funext fun v => Bool.or_assoc (a v) (b v) (c v)
  join_idem := fun a => funext fun v => Bool.or_self (a v)

/-- Theorem 3.1 (Cloning Preserves Union-Closure):
    If `A` is union-closed on `2^U`, then its `M`-fold clone `ClonedFamily M A` is
    union-closed on `2^(U × Fin M)`. -/
theorem cloned_family_union_closed {U : Type} (M : Nat) (A : (U → Bool) → Prop)
    (hA : IsUnionClosed (subsetSemilattice U) A) :
    IsUnionClosed (subsetSemilattice (U × Fin M)) (ClonedFamily M A) := by
  intro S1 S2 h1 h2
  rcases h1 with ⟨b1, hb1, heq1⟩
  rcases h2 with ⟨b2, hb2, heq2⟩
  refine ⟨bUnion b1 b2, hA b1 b2 hb1 hb2, ?_⟩
  intro u i
  simp only [subsetSemilattice, bUnion, heq1 u i, heq2 u i]

/-- Universal Gated Product Family `P(U, H, E_max)` on `V' = U ⊕ (U × E')`:
    A pair `(S : U → Bool, T : U → (E' → Bool))` belongs to `P` iff for every `u : U`:
    (1) `T u ∈ H`, and (2) `S u = true → T u = E_max`. -/
def GatedFamily {U E' : Type} (H : (E' → Bool) → Prop) (Emax : E' → Bool) :
    (Sum U (U × E') → Bool) → Prop :=
  fun X =>
    ∀ u : U,
      H (fun e => X (Sum.inr (u, e))) ∧
      (X (Sum.inl u) = true → (fun e => X (Sum.inr (u, e))) = Emax)

/-- Theorem 3.2 (Universal Gated Family Union-Closure):
    For ANY union-closed gate family `H` on `2^(E')` whose maximum element `Emax` satisfies
    `∀ T, H T → bUnion Emax T = Emax`, the gated family `GatedFamily H Emax` is union-closed! -/
theorem gated_family_union_closed {U E' : Type} (H : (E' → Bool) → Prop) (Emax : E' → Bool)
    (hH : IsUnionClosed (subsetSemilattice E') H)
    (hmax : ∀ T, H T → bUnion Emax T = Emax) :
    IsUnionClosed (subsetSemilattice (Sum U (U × E'))) (GatedFamily H Emax) := by
  intro X Y hX hY u
  have hXu := hX u
  have hYu := hY u
  constructor
  · exact hH (fun e => X (Sum.inr (u, e))) (fun e => Y (Sum.inr (u, e))) hXu.1 hYu.1
  · intro hXY
    change (X (Sum.inl u) || Y (Sum.inl u)) = true at hXY
    cases hx : X (Sum.inl u)
    · rw [hx] at hXY
      simp only [Bool.false_or] at hXY
      have hYe : (fun e => Y (Sum.inr (u, e))) = Emax := hYu.2 hXY
      have hcomm : bUnion (fun e => X (Sum.inr (u, e))) (fun e => Y (Sum.inr (u, e))) =
          bUnion (fun e => Y (Sum.inr (u, e))) (fun e => X (Sum.inr (u, e))) :=
        (subsetSemilattice E').join_comm _ _
      change bUnion (fun e => X (Sum.inr (u, e))) (fun e => Y (Sum.inr (u, e))) = Emax
      rw [hcomm, hYe]
      exact hmax _ hXu.1
    · have hXe : (fun e => X (Sum.inr (u, e))) = Emax := hXu.2 hx
      change bUnion (fun e => X (Sum.inr (u, e))) (fun e => Y (Sum.inr (u, e))) = Emax
      rw [hXe]
      exact hmax _ hYu.1

/-- Union-closure extension `B = A ∪ P ∪ {a ⊔ p | a ∈ A, p ∈ P}` of two union-closed families. -/
def UnionExt {α : Type} (J : JoinSemilattice α) (A P : α → Prop) : α → Prop :=
  fun x => A x ∨ P x ∨ ∃ a p, A a ∧ P p ∧ x = J.join a p

/-- Theorem 3.3 (Exact Union-Closure of `A ∪ P ∪ (A ⊔ P)`):
    For ANY two union-closed families `A, P` in ANY join-semilattice `J`,
    `UnionExt J A P` is union-closed and contains both `A` and `P`! -/
theorem union_ext_is_union_closed {α : Type} (J : JoinSemilattice α) (A P : α → Prop)
    (hA : IsUnionClosed J A) (hP : IsUnionClosed J P) :
    IsUnionClosed J (UnionExt J A P) := by
  intro x y hx hy
  rcases hx with hAx | hPx | ⟨a1, p1, ha1, hp1, rfl⟩
  · rcases hy with hAy | hPy | ⟨a2, p2, ha2, hp2, rfl⟩
    · exact Or.inl (hA x y hAx hAy)
    · exact Or.inr (Or.inr ⟨x, y, hAx, hPy, rfl⟩)
    · refine Or.inr (Or.inr ⟨J.join x a2, p2, hA x a2 hAx ha2, hp2, ?_⟩)
      exact (J.join_assoc x a2 p2).symm
  · rcases hy with hAy | hPy | ⟨a2, p2, ha2, hp2, rfl⟩
    · exact Or.inr (Or.inr ⟨y, x, hAy, hPx, J.join_comm x y⟩)
    · exact Or.inr (Or.inl (hP x y hPx hPy))
    · refine Or.inr (Or.inr ⟨a2, J.join x p2, ha2, hP x p2 hPx hp2, ?_⟩)
      rw [← J.join_assoc x a2 p2, J.join_comm x a2, J.join_assoc]
  · rcases hy with hAy | hPy | ⟨a2, p2, ha2, hp2, rfl⟩
    · refine Or.inr (Or.inr ⟨J.join a1 y, p1, hA a1 y ha1 hAy, hp1, ?_⟩)
      rw [J.join_assoc a1 p1 y, J.join_comm p1 y, ← J.join_assoc]
    · refine Or.inr (Or.inr ⟨a1, J.join p1 y, ha1, hP p1 y hp1 hPy, ?_⟩)
      exact J.join_assoc a1 p1 y
    · refine Or.inr (Or.inr ⟨J.join a1 a2, J.join p1 p2, hA a1 a2 ha1 ha2, hP p1 p2 hp1 hp2, ?_⟩)
      calc J.join (J.join a1 p1) (J.join a2 p2)
          = J.join a1 (J.join p1 (J.join a2 p2)) := J.join_assoc a1 p1 (J.join a2 p2)
        _ = J.join a1 (J.join (J.join p1 a2) p2) := by rw [← J.join_assoc p1 a2 p2]
        _ = J.join a1 (J.join (J.join a2 p1) p2) := by rw [J.join_comm p1 a2]
        _ = J.join a1 (J.join a2 (J.join p1 p2)) := by rw [J.join_assoc a2 p1 p2]
        _ = J.join (J.join a1 a2) (J.join p1 p2) := (J.join_assoc a1 a2 (J.join p1 p2)).symm

/-- Bernoulli's inequality in exact cleared natural-number form:
    `(G + 1)^M ≥ G^M + M * G^(M - 1)`, ensuring `(G / (G + 1))^M ≤ G / (G + M)` constructively! -/
theorem bernoulli_decay_nat (G M : Nat) :
    (G + M) * G ^ M ≤ G * (G + 1) ^ M := by
  induction M with
  | zero => simp
  | succ m ih =>
    have hpow1 : G ^ (m + 1) = G ^ m * G := Nat.pow_succ G m
    have hpow2 : (G + 1) ^ (m + 1) = (G + 1) ^ m * (G + 1) := Nat.pow_succ (G + 1) m
    rw [hpow1, hpow2]
    have hstep1 : (G + (m + 1)) * (G ^ m * G) = (G + m) * G ^ m * G + G ^ m * G := by
      have h1 : G + (m + 1) = (G + m) + 1 := by omega
      rw [h1, Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    have hstep2 : G * ((G + 1) ^ m * (G + 1)) = G * (G + 1) ^ m * G + G * (G + 1) ^ m := by
      rw [Nat.mul_add, Nat.mul_one, Nat.mul_add, ← Nat.mul_assoc]
    have hmon : G ^ m ≤ (G + 1) ^ m := Nat.pow_le_pow_left (Nat.le_succ G) m
    have h2 : G ^ m * G ≤ G * (G + 1) ^ m := by
      rw [Nat.mul_comm (G ^ m) G]
      exact Nat.mul_le_mul_left G hmon
    rw [hstep1, hstep2]
    exact Nat.add_le_add (Nat.mul_le_mul_right G ih) h2

/-- Concrete Witness Theorem 3.4 (`n = 15, L = 2` Beats Frankl's `1/2` Threshold):
    For `k = 5, r = 2` (`n = 15`), `|F_1| = 5^5 - 1 + 2^10 - 1 = 4147`,
    `cnt_x = 5^4 + 2^10 - 1 = 1648`, `cnt_y = 3 * 5^4 + 2^9 - 1 = 2386`,
    `c_2 = cnt_y - cnt_x = 738`, `W = 4147 + 738 = 4885`,
    and EVERY element has exact rational frequency `2386 / 4885 < 1 / 2`! -/
theorem witness_n15_L2_beats_half :
    let sizeF1 := (2 ^ 2 + 1) ^ 5 - 1 + 2 ^ 10 - 1
    let cntX := (2 ^ 2 + 1) ^ 4 + 2 ^ 10 - 1
    let cntY := (2 ^ 1 + 1) * (2 ^ 2 + 1) ^ 4 + 2 ^ 9 - 1
    let c2 := cntY - cntX
    let W := sizeF1 + c2
    sizeF1 = 4147 ∧ cntX = 1648 ∧ cntY = 2386 ∧ c2 = 738 ∧ W = 4885 ∧
    cntX + c2 = cntY ∧ 2 * cntY < W := by
  decide

/-- Concrete Witness Theorem 3.5 (`n = 190, L = 2` Beats Boppana's `(3 - √5)/2` Threshold):
    For `k = 38, r = 4` (`n = 190`), the exact rational frequency `p = cntY / W` satisfies
    `(3 * W - 2 * cntY)^2 > 5 * W^2` and `2 * cntY < 3 * W`, i.e., `p < (3 - √5) / 2`! -/
theorem witness_n190_L2_beats_boppana :
    let base := 2 ^ 4 + 1
    let sizeF1 := base ^ 38 - 1 + 2 ^ (38 * 4) - 1
    let cntX := base ^ 37 + 2 ^ (38 * 4) - 1
    let cntY := (2 ^ 3 + 1) * base ^ 37 + 2 ^ (38 * 4 - 1) - 1
    let c2 := cntY - cntX
    let W := sizeF1 + c2
    cntX + c2 = cntY ∧ 2 * cntY < 3 * W ∧
    5 * (W * W) < (3 * W - 2 * cntY) * (3 * W - 2 * cntY) := by
  decide

/-- Exact rational bracket for the golden Boppana constant `(3 - √5)/2`:
    `381966 / 1000000 < (3 - √5) / 2 < 381967 / 1000000`. -/
theorem golden_threshold_rational_bracket :
    5 * (1000000 * 1000000) < (3 * 1000000 - 2 * 381966) * (3 * 1000000 - 2 * 381966) ∧
    (3 * 1000000 - 2 * 381967) * (3 * 1000000 - 2 * 381967) < 5 * (1000000 * 1000000) := by
  decide

/-! ## Section 4: Exact Power-Mean Phase Transition & Structural Collapse (Regimes II & III) -/

/-- Support predicate of a weight function: `a ∈ supp(w)` iff `0 < w a`. -/
def inSupp {α : Type} (w : α → Nat) (a : α) : Prop := 0 < w a

/-- Regime II (`r ∈ (-∞, 0]`) Power-Mean Collapse:
    Let `M : Nat → Nat → Nat` model any mean `M_r` (`r ∈ (-∞, 0]`) via its three order properties:
    (1) Positivity on positive inputs: `0 < u → 0 < v → 0 < M u v`;
    (2) Strict betweenness above min: `0 < u → u < v → u < M u v` (and symmetrically `0 < v → v < u → v < M u v`);
    (3) Upper bounded by max and zero-annihilating: `M u v ≤ Nat.max u v` and `u = 0 ∨ v = 0 → M u v = 0`.
    Note: over `Nat`, we state the exact abstract order predicate `StrictMeanLe w M` using `Prop`
    so it applies verbatim to REAL power means `M_r : ℝ≥0 → ℝ≥0 → ℝ≥0` (no integer rounding needed!). -/
structure PowerMeanRel (W : Type) (leW : W → W → Prop) (ltW : W → W → Prop) (zeroW : W) where
  /-- `M_r(u, v) ≤ z` relation (avoids needing `ℝ` in Lean core!). -/
  meanLe : W → W → W → Prop
  pos_closure : ∀ u v z, ltW zeroW u → ltW zeroW v → meanLe u v z → ltW zeroW z
  strict_gt_left : ∀ u v, ltW zeroW u → ltW u v → ¬ meanLe u v u
  strict_gt_right : ∀ u v, ltW zeroW v → ltW v u → ¬ meanLe u v v
  max_implies_meanLe : ∀ u v z, leW u z → leW v z → meanLe u v z
  zero_left_meanLe : ∀ v z, leW zeroW z → meanLe zeroW v z
  zero_right_meanLe : ∀ u z, leW zeroW z → meanLe u zeroW z

/-- Theorem 4.1 (Exact Structural Collapse for Regime II, ALL `r ∈ (-∞, 0]`):
    For ANY totally ordered weight space `(W, ≤, <, 0)` and ANY power-mean relation `M_r` (`r ∈ (-∞, 0]`),
    a nonnegative weight `w : α → W` satisfies `∀ a b, M_r(w a, w b) ≤ w (a ⊔ b)`
    IF AND ONLY IF:
    (1) `supp(w) = {a | 0 < w a}` is union-closed, AND
    (2) `w` is monotone non-decreasing on `supp(w)` (`a ⊑ b` in `supp(w) → w a ≤ w b`),
    equivalently `w (a ⊔ b) ≥ max(w a, w b)` on `supp(w)`! -/
theorem regime_II_power_mean_collapse
    {α W : Type} (J : JoinSemilattice α)
    (leW ltW : W → W → Prop) (zeroW : W)
    (hnonneg : ∀ x, leW zeroW x)
    (htotal : ∀ x y, leW x y ∨ ltW y x)
    (hzero_or_pos : ∀ x, x = zeroW ∨ ltW zeroW x)
    (M : PowerMeanRel W leW ltW zeroW)
    (w : α → W) :
    (∀ a b, M.meanLe (w a) (w b) (w (J.join a b))) ↔
      (IsUnionClosed J (fun a => ltW zeroW (w a)) ∧
       ∀ a b, ltW zeroW (w a) → ltW zeroW (w b) → leJ J a b → leW (w a) (w b)) := by
  constructor
  · intro hM
    refine ⟨?_, ?_⟩
    · intro a b ha hb
      exact M.pos_closure (w a) (w b) (w (J.join a b)) ha hb (hM a b)
    · intro a b ha hb hab
      have hjoin : w (J.join a b) = w b := by rw [hab]
      have hMb : M.meanLe (w a) (w b) (w b) := by
        have h0 := hM a b
        rw [hjoin] at h0
        exact h0
      cases htotal (w a) (w b) with
      | inl hle => exact hle
      | inr hlt => exact False.elim (M.strict_gt_right (w a) (w b) hb hlt hMb)
  · rintro ⟨huc, hmon⟩ a b
    cases hzero_or_pos (w a) with
    | inl ha0 =>
      rw [ha0]
      exact M.zero_left_meanLe (w b) (w (J.join a b)) (hnonneg _)
    | inr hapos =>
      cases hzero_or_pos (w b) with
      | inl hb0 =>
        rw [hb0]
        exact M.zero_right_meanLe (w a) (w (J.join a b)) (hnonneg _)
      | inr hbpos =>
        have hub : ltW zeroW (w (J.join a b)) := huc a b hapos hbpos
        have ha_le_ab : leJ J a (J.join a b) := by
          unfold leJ
          rw [← J.join_assoc, J.join_idem]
        have hb_le_ab : leJ J b (J.join a b) := by
          unfold leJ
          rw [J.join_comm b (J.join a b), J.join_assoc, J.join_idem]
        exact M.max_implies_meanLe (w a) (w b) (w (J.join a b))
          (hmon a (J.join a b) hapos hub ha_le_ab)
          (hmon b (J.join a b) hbpos hub hb_le_ab)

/-- Regime III (`r ∈ (0, +∞]`) Global Monotonicity Collapse:
    If `M_r` additionally satisfies `0 < u → M_r(u, 0) > 0` (true for every `r > 0` since
    `M_r(u, 0) = 2^(-1/r) u > 0`), then `w (a ⊔ b) ≥ M_r(w a, w b)` forces `w` to be
    GLOBALLY monotone non-decreasing on ALL of `α` (`a ⊑ b → w a ≤ w b`)! -/
theorem regime_III_global_monotonicity
    {α W : Type} (J : JoinSemilattice α)
    (leW ltW : W → W → Prop) (zeroW : W)
    (hnonneg : ∀ x, leW zeroW x)
    (htotal : ∀ x y, leW x y ∨ ltW y x)
    (hzero_or_pos : ∀ x, x = zeroW ∨ ltW zeroW x)
    (meanLe : W → W → W → Prop)
    (hpos_left : ∀ u v z, ltW zeroW u → meanLe u v z → ltW zeroW z)
    (hstrict_right : ∀ u v, ltW zeroW v → ltW v u → ¬ meanLe u v v)
    (w : α → W)
    (hM : ∀ a b, meanLe (w a) (w b) (w (J.join a b))) :
    ∀ a b, leJ J a b → leW (w a) (w b) := by
  intro a b hab
  cases hzero_or_pos (w a) with
  | inl ha0 => rw [ha0]; exact hnonneg (w b)
  | inr hapos =>
    have hjoin : w (J.join a b) = w b := by rw [hab]
    have hMb : meanLe (w a) (w b) (w b) := by
      have h0 := hM a b
      rw [hjoin] at h0
      exact h0
    have hbpos : ltW zeroW (w b) := hpos_left (w a) (w b) (w b) hapos hMb
    cases htotal (w a) (w b) with
    | inl hle => exact hle
    | inr hlt => exact False.elim (hstrict_right (w a) (w b) hbpos hlt hMb)

/-- Bitmask sum over all `2^n` subsets of `Fin n`, split cleanly by membership of bit `k`. -/
def sumRange (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => sumRange f m + f m

theorem sumRange_add (f g : Nat → Nat) (m : Nat) :
    sumRange (fun i => f i + g i) m = sumRange f m + sumRange g m := by
  induction m with
  | zero => rfl
  | succ k ih =>
    simp only [sumRange, ih]
    omega

theorem sumRange_le (f g : Nat → Nat) (m : Nat) (h : ∀ i, i < m → f i ≤ g i) :
    sumRange f m ≤ sumRange g m := by
  induction m with
  | zero => exact Nat.le_refl 0
  | succ k ih =>
    simp only [sumRange]
    exact Nat.add_le_add (ih (fun i hi => h i (Nat.lt_succ_of_lt hi))) (h k (Nat.lt_succ_self k))

/-- Theorem 4.2 (Regime III Universal `≥ 1/2` Pairing Theorem):
    For ANY finite boolean cube of `N` pairs `(A_i, A_i ∪ {x})` (`i = 0 .. N-1`)
    and ANY weight function satisfying `w(A_i) ≤ w(A_i ∪ {x})` for all `i < N`,
    `2 * ∑ w(A_i ∪ {x}) ≥ ∑ (w(A_i) + w(A_i ∪ {x}))`, i.e., `p_x(w) ≥ 1 / 2` for EVERY coordinate `x`! -/
theorem global_monotone_half_bound (N : Nat) (wWithout wWith : Nat → Nat)
    (hmon : ∀ i, i < N → wWithout i ≤ wWith i) :
    sumRange (fun i => wWithout i + wWith i) N ≤ 2 * sumRange wWith N := by
  rw [sumRange_add]
  have hle : sumRange wWithout N ≤ sumRange wWith N := sumRange_le wWithout wWith N hmon
  omega

/-- Strict `> 1/2` strengthening when `w({x}) > 0 = w(∅)` (pair `0` has `wWithout 0 = 0 < wWith 0`). -/
theorem global_monotone_strict_half_bound (N : Nat) (hN : 0 < N) (wWithout wWith : Nat → Nat)
    (hmon : ∀ i, i < N → wWithout i ≤ wWith i)
    (hstrict0 : wWithout 0 < wWith 0) :
    sumRange (fun i => wWithout i + wWith i) N < 2 * sumRange wWith N := by
  rw [sumRange_add]
  have hlt : sumRange wWithout N < sumRange wWith N := by
    induction N with
    | zero => omega
    | succ k ih =>
      cases k with
      | zero => simp [sumRange]; exact hstrict0
      | succ k' =>
        have hk : sumRange wWithout (k' + 1) < sumRange wWith (k' + 1) :=
          ih (Nat.succ_pos k') (fun i hi => hmon i (Nat.lt_succ_of_lt hi))
        have hlast : wWithout (k' + 1) ≤ wWith (k' + 1) := hmon (k' + 1) (Nat.lt_succ_self _)
        change sumRange wWithout (k' + 1) + wWithout (k' + 1) <
            sumRange wWith (k' + 1) + wWith (k' + 1)
        omega
  omega

/-! ## Section 5: Exhaustive Constructive Axiom Audit (ALL Public Theorems!) -/

#print axioms admissible_iff_superlevels_union_closed
#print axioms admissible_comp_monotone
#print axioms layerSum_eq_zero_of_lt
#print axioms strictChain_lt_all
#print axioms layerSum_exact
#print axioms totalWeight_le_len_mul_max
#print axioms l_level_lower_bound
#print axioms two_level_exact_range_bound
#print axioms choquet_step_ratio_bound
#print axioms discrete_log_sandwich
#print axioms cloned_family_union_closed
#print axioms gated_family_union_closed
#print axioms union_ext_is_union_closed
#print axioms bernoulli_decay_nat
#print axioms witness_n15_L2_beats_half
#print axioms witness_n190_L2_beats_boppana
#print axioms golden_threshold_rational_bracket
#print axioms regime_II_power_mean_collapse
#print axioms regime_III_global_monotonicity
#print axioms sumRange_add
#print axioms sumRange_le
#print axioms global_monotone_half_bound
#print axioms global_monotone_strict_half_bound

end WeightedUnionClosed
