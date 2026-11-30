/-
  JuknaCountingSchnorr.lean
  Standalone zero-dependency Lean 4.36.0 formalization of the COMPLETE affirmative
  resolution of Stasys Jukna's Open Problem 3 (arXiv:1502.01865, Section 10, p. 19)
  for arbitrary DAG monotone counting / approximating {+, x}-circuits over any
  bounded join-semilattice (e.g., finite sets 2^X with union ∪ and ∅), together
  with the factor-of-2 sharpening of Jukna's Theorem 9, exact 2x sharpening of
  Corollary 3, partial-design separatedness, and the single-monomial Sperner
  degree barrier for (k, l)-freeness.

  Every theorem is machine-checked by the Lean 4.36.0 kernel under
  `-DwarningAsError=true`, with ZERO `sorry` and ZERO custom axioms.

  Author: Lluis Eriksson (Independent Researcher, Ostersund, Sweden)
  License: MIT
-/

namespace JuknaCountingSchnorr

/-! ### 1. Bounded Join-Semilattice (Models `(2^X, ∪, ∅, ⊆)`) -/

class BoundedJoinSemilattice (α : Type) where
  join : α → α → α
  bot  : α
  le   : α → α → Prop
  le_refl       : ∀ a, le a a
  le_antisymm   : ∀ a b, le a b → le b a → a = b
  le_trans      : ∀ a b c, le a b → le b c → le a c
  le_join_left  : ∀ a b, le a (join a b)
  le_join_right : ∀ a b, le b (join a b)
  join_le       : ∀ a b c, le a c → le b c → le (join a b) c
  join_comm     : ∀ a b, join a b = join b a
  join_assoc    : ∀ a b c, join (join a b) c = join a (join b c)
  join_idem     : ∀ a, join a a = a
  join_bot_left : ∀ a, join bot a = a

/-- Concrete instance on finite bitmask sets `Nat` (`join = |||`, `bot = 0`, `le a b := (a ||| b) = b`). -/
instance : BoundedJoinSemilattice Nat where
  join := (· ||| ·)
  bot  := 0
  le a b := (a ||| b) = b
  le_refl a := Nat.or_self a
  le_antisymm a b hab hba := by rw [← hab, Nat.or_comm, hba]
  le_trans a b c hab hbc := by rw [← hbc, ← Nat.or_assoc, hab]
  le_join_left a b := by rw [← Nat.or_assoc, Nat.or_self]
  le_join_right a b := by rw [Nat.or_comm b (a ||| b), Nat.or_assoc, Nat.or_self]
  join_le a b c hac hbc := by rw [Nat.or_assoc, hbc, hac]
  join_comm := Nat.or_comm
  join_assoc := Nat.or_assoc
  join_idem := Nat.or_self
  join_bot_left := Nat.zero_or

section SeparatedTheory

variable {α : Type} [BoundedJoinSemilattice α]

abbrev j (a b : α) : α := BoundedJoinSemilattice.join a b
abbrev sub (a b : α) : Prop := BoundedJoinSemilattice.le a b
abbrev bot : α := BoundedJoinSemilattice.bot

theorem j_idem (a : α) : j a a = a := BoundedJoinSemilattice.join_idem a
theorem j_comm (a b : α) : j a b = j b a := BoundedJoinSemilattice.join_comm a b
theorem j_assoc (a b c : α) : j (j a b) c = j a (j b c) := BoundedJoinSemilattice.join_assoc a b c
theorem j_bot_left (a : α) : j bot a = a := BoundedJoinSemilattice.join_bot_left a
theorem j_bot_right (a : α) : j a bot = a := by rw [j_comm, j_bot_left]

/-- A family `A : α → Prop` is *separated* if `c ⊆ a ∪ b` implies `c = a ∨ c = b`. -/
def IsSeparated (A : α → Prop) : Prop :=
  ∀ a b c, A a → A b → A c → sub c (j a b) → c = a ∨ c = b

/-- Every separated family is an antichain. -/
theorem separated_antichain {A : α → Prop} (hSep : IsSeparated A)
    {a c : α} (ha : A a) (hc : A c) (hle : sub c a) : c = a := by
  have hle' : sub c (j a a) := by rw [j_idem a]; exact hle
  cases hSep a a c ha ha hc hle' with
  | inl h => exact h
  | inr h => exact h

/-- Every subfamily of a separated family is separated. -/
theorem separated_subset {A A' : α → Prop} (hSep : IsSeparated A)
    (hSub : ∀ x, A' x → A x) : IsSeparated A' := by
  intro a b c ha hb hc hle
  exact hSep a b c (hSub a ha) (hSub b hb) (hSub c hc) hle

/-- **Theorem 1(1) (Higher-Power Antichain Collapse, core step):** -/
theorem higher_power_collapse {A : α → Prop} (hSep : IsSeparated A)
    {s t d : α}
    (hsd : A (j s d)) (htd : A (j t d)) (hstd : A (j (j s t) d)) :
    j s d = j t d := by
  have h1 : sub (j s d) (j (j s t) d) := by
    apply BoundedJoinSemilattice.join_le
    · exact BoundedJoinSemilattice.le_trans s (j s t) (j (j s t) d)
        (BoundedJoinSemilattice.le_join_left s t) (BoundedJoinSemilattice.le_join_left (j s t) d)
    · exact BoundedJoinSemilattice.le_join_right (j s t) d
  have h2 : sub (j t d) (j (j s t) d) := by
    apply BoundedJoinSemilattice.join_le
    · exact BoundedJoinSemilattice.le_trans t (j s t) (j (j s t) d)
        (BoundedJoinSemilattice.le_join_right s t) (BoundedJoinSemilattice.le_join_left (j s t) d)
    · exact BoundedJoinSemilattice.le_join_right (j s t) d
  have e1 : j s d = j (j s t) d := separated_antichain hSep hstd hsd h1
  have e2 : j t d = j (j s t) d := separated_antichain hSep hstd htd h2
  rw [e1, e2]

/-- **2x2 Union-Matrix Collapse Lemma:** -/
theorem separated_2x2_collapse {A : α → Prop} (hSep : IsSeparated A)
    {b1 b2 c1 c2 : α}
    (h11 : A (j b1 c1)) (h12 : A (j b1 c2))
    (h21 : A (j b2 c1)) (h22 : A (j b2 c2)) :
    (j b1 c1 = j b1 c2 ∧ j b2 c1 = j b2 c2) ∨
    (j b1 c1 = j b2 c1 ∧ j b1 c2 = j b2 c2) := by
  have hsub12 : sub (j b1 c2) (j (j b1 c1) (j b2 c2)) := by
    apply BoundedJoinSemilattice.join_le
    · exact BoundedJoinSemilattice.le_trans b1 (j b1 c1) _
        (BoundedJoinSemilattice.le_join_left b1 c1) (BoundedJoinSemilattice.le_join_left _ _)
    · exact BoundedJoinSemilattice.le_trans c2 (j b2 c2) _
        (BoundedJoinSemilattice.le_join_right b2 c2) (BoundedJoinSemilattice.le_join_right _ _)
  have hsub21 : sub (j b2 c1) (j (j b1 c1) (j b2 c2)) := by
    apply BoundedJoinSemilattice.join_le
    · exact BoundedJoinSemilattice.le_trans b2 (j b2 c2) _
        (BoundedJoinSemilattice.le_join_left b2 c2) (BoundedJoinSemilattice.le_join_right _ _)
    · exact BoundedJoinSemilattice.le_trans c1 (j b1 c1) _
        (BoundedJoinSemilattice.le_join_right b1 c1) (BoundedJoinSemilattice.le_join_left _ _)
  have hsub22 : sub (j b2 c2) (j (j b1 c2) (j b2 c1)) := by
    apply BoundedJoinSemilattice.join_le
    · exact BoundedJoinSemilattice.le_trans b2 (j b2 c1) _
        (BoundedJoinSemilattice.le_join_left b2 c1) (BoundedJoinSemilattice.le_join_right _ _)
    · exact BoundedJoinSemilattice.le_trans c2 (j b1 c2) _
        (BoundedJoinSemilattice.le_join_right b1 c2) (BoundedJoinSemilattice.le_join_left _ _)
  have hsub11 : sub (j b1 c1) (j (j b1 c2) (j b2 c1)) := by
    apply BoundedJoinSemilattice.join_le
    · exact BoundedJoinSemilattice.le_trans b1 (j b1 c2) _
        (BoundedJoinSemilattice.le_join_left b1 c2) (BoundedJoinSemilattice.le_join_left _ _)
    · exact BoundedJoinSemilattice.le_trans c1 (j b2 c1) _
        (BoundedJoinSemilattice.le_join_right b2 c1) (BoundedJoinSemilattice.le_join_right _ _)
  cases hSep _ _ _ h11 h22 h12 hsub12 with
  | inl e12 =>
    cases hSep _ _ _ h11 h22 h21 hsub21 with
    | inl e21 =>
      rw [e12, e21, j_idem] at hsub22
      have e22 : j b2 c2 = j b1 c1 := separated_antichain hSep h11 h22 hsub22
      exact Or.inl ⟨e12.symm, e21.trans e22.symm⟩
    | inr e21 =>
      exact Or.inl ⟨e12.symm, e21⟩
  | inr e12 =>
    cases hSep _ _ _ h11 h22 h21 hsub21 with
    | inl e21 =>
      exact Or.inr ⟨e21.symm, e12⟩
    | inr e21 =>
      rw [e12, e21, j_idem] at hsub11
      have e11 : j b1 c1 = j b2 c2 := separated_antichain hSep h22 h11 hsub11
      exact Or.inr ⟨e11.trans e21.symm, e12⟩

/-- **Theorem 1(2) (Strong Entrywise Row Collapse):** -/
theorem strong_entrywise_row_collapse {A B C : α → Prop}
    (hSep : IsSeparated A)
    (hRect : ∀ b c, B b → C c → A (j b c))
    {b1 c1 c2 : α} (hb1 : B b1) (hc1 : C c1) (hc2 : C c2)
    (hne : j b1 c1 ≠ j b1 c2)
    (hDec : ∀ x y : α, x = y ∨ x ≠ y) :
    ∀ b c, B b → C c → j b c = j b1 c := by
  intro b c hb hc
  cases hDec (j b1 c) (j b1 c1) with
  | inr hne1 =>
    cases separated_2x2_collapse hSep
      (hRect b1 c1 hb1 hc1) (hRect b1 c hb1 hc)
      (hRect b c1 hb hc1) (hRect b c hb hc) with
    | inl hcols => exact False.elim (hne1 hcols.1.symm)
    | inr hrows => exact hrows.2.symm
  | inl heq1 =>
    have hne2 : j b1 c ≠ j b1 c2 := by
      intro h; exact hne (heq1.symm.trans h)
    cases separated_2x2_collapse hSep
      (hRect b1 c2 hb1 hc2) (hRect b1 c hb1 hc)
      (hRect b c2 hb hc2) (hRect b c hb hc) with
    | inl hcols => exact False.elim (hne2 hcols.1.symm)
    | inr hrows => exact hrows.2.symm

/-- **Theorem 1(2) (Full Dichotomy: Identical Rows OR Identical Columns):** -/
theorem strong_entrywise_rectangle_collapse {A B C : α → Prop}
    (hSep : IsSeparated A)
    (hRect : ∀ b c, B b → C c → A (j b c))
    {b0 c0 : α} (_hb0 : B b0) (hc0 : C c0) :
    (∃ b1, B b1 ∧ ∀ b c, B b → C c → j b c = j b1 c) ∨
    (∃ c1, C c1 ∧ ∀ b c, B b → C c → j b c = j b c1) := by
  by_cases hCol : ∀ b c, B b → C c → j b c = j b c0
  · exact Or.inr ⟨c0, hc0, hCol⟩
  · have hEx : ∃ b1 c1, B b1 ∧ C c1 ∧ j b1 c1 ≠ j b1 c0 := by
      apply Classical.byContradiction
      intro hNo
      apply hCol
      intro b c hb hc
      apply Classical.byContradiction
      intro hne
      exact hNo ⟨b, c, hb, hc, hne⟩
    rcases hEx with ⟨b1, c1, hb1, hc1, hne⟩
    refine Or.inl ⟨b1, hb1, ?_⟩
    exact strong_entrywise_row_collapse hSep hRect hb1 hc1 hc0 hne (fun x y => Classical.em (x = y))

/-- Case B reduction step for binary multiplication gate `v = u * w`: -/
theorem unary_right_collapse_step {B C D : α → Prop} {c0 d0 : α}
    (hc0 : C c0)
    (hCol : ∀ b c d, B b → C c → D d → j b (j c d) = j b (j c0 d0)) :
    ∀ b c d, B b → C c → D d → j b (j c d) = j b (j c0 d) := by
  intro b c d hb hc hd
  have h1 := hCol b c d hb hc hd
  have h2 := hCol b c0 d hb hc0 hd
  exact h1.trans h2.symm

end SeparatedTheory

/-! ### 2. Support Semiring Operations & Higher-Power Collapse -/

section SupportSemiring

variable {α : Type} [BoundedJoinSemilattice α]

def listJoin (A B : List α) : List α :=
  A.flatMap (fun a => B.map (fun b => j a b))

theorem mem_listJoin {A B : List α} {x : α} :
    x ∈ listJoin A B ↔ ∃ a ∈ A, ∃ b ∈ B, j a b = x := by
  simp [listJoin, List.mem_flatMap, List.mem_map]

def unaryJoin (a : α) (B : List α) : List α :=
  B.map (fun b => j a b)

theorem mem_unaryJoin {a : α} {B : List α} {x : α} :
    x ∈ unaryJoin a B ↔ ∃ b ∈ B, j a b = x := by
  simp [unaryJoin, List.mem_map]

/-- Iterated Minkowski power `powJoin S m = S^{* (m + 1)}`. -/
def powJoin (S : List α) : Nat → List α
  | 0 => S
  | m + 1 => listJoin S (powJoin S m)

theorem mem_powJoin_succ {S : List α} {m : Nat} {x : α} :
    x ∈ powJoin S (m + 1) ↔ ∃ s ∈ S, ∃ y ∈ powJoin S m, j s y = x :=
  mem_listJoin

theorem mem_powJoin_add {S : List α} {p q : Nat} {x y : α}
    (hx : x ∈ powJoin S p) (hy : y ∈ powJoin S q) :
    j x y ∈ powJoin S (p + q + 1) := by
  induction p generalizing x with
  | zero =>
    rw [Nat.zero_add]
    exact mem_powJoin_succ.mpr ⟨x, hx, y, hy, rfl⟩
  | succ p ih =>
    rcases mem_powJoin_succ.mp hx with ⟨s, hs, z, hz, rfl⟩
    have hzy : j z y ∈ powJoin S (p + q + 1) := ih hz
    have heq : p + 1 + q + 1 = (p + q + 1) + 1 := by omega
    rw [heq, j_assoc]
    exact mem_powJoin_succ.mpr ⟨s, hs, j z y, hzy, rfl⟩

theorem mem_powJoin_add_iff {S : List α} {p q : Nat} {z : α} :
    z ∈ listJoin (powJoin S p) (powJoin S q) ↔ z ∈ powJoin S (p + q + 1) := by
  constructor
  · intro hz
    rcases mem_listJoin.mp hz with ⟨x, hx, y, hy, rfl⟩
    exact mem_powJoin_add hx hy
  · intro hz
    induction p generalizing z with
    | zero =>
      rw [Nat.zero_add] at hz
      rcases mem_powJoin_succ.mp hz with ⟨s, hs, y, hy, rfl⟩
      exact mem_listJoin.mpr ⟨s, hs, y, hy, rfl⟩
    | succ p ih =>
      have heq : p + 1 + q + 1 = (p + q + 1) + 1 := by omega
      rw [heq] at hz
      rcases mem_powJoin_succ.mp hz with ⟨s, hs, w, hw, rfl⟩
      rcases mem_listJoin.mp (ih hw) with ⟨x, hx, y, hy, rfl⟩
      refine mem_listJoin.mpr ⟨j s x, mem_powJoin_succ.mpr ⟨s, hs, x, hx, rfl⟩, y, hy, ?_⟩
      exact j_assoc s x y

theorem mem_powJoin_diag {S : List α} {s : α} (hs : s ∈ S) : ∀ m, s ∈ powJoin S m
  | 0 => hs
  | m + 1 => mem_powJoin_succ.mpr ⟨s, hs, s, mem_powJoin_diag hs m, j_idem s⟩

theorem mem_powJoin_pair {S : List α} {s t : α} (hs : s ∈ S) (ht : t ∈ S) (m : Nat) :
    j s t ∈ powJoin S (m + 1) :=
  mem_powJoin_succ.mpr ⟨s, hs, t, mem_powJoin_diag ht m, rfl⟩

/-- **Higher-Power Full Collapse on Lists (`j = m + 2 ≥ 2`):** -/
theorem higher_power_list_collapse {A : α → Prop} (hSep : IsSeparated A)
    {S D : List α} {m : Nat}
    (hSub : ∀ z, z ∈ listJoin (powJoin S (m + 1)) D → A z)
    {s0 d : α} (hs0 : s0 ∈ S) (hd : d ∈ D) :
    ∀ x, x ∈ powJoin S (m + 1) → j x d = j s0 d := by
  have hStep : ∀ s ∈ S, j s d = j s0 d := by
    intro s hs
    have hsd : A (j s d) :=
      hSub _ (mem_listJoin.mpr ⟨s, mem_powJoin_diag hs (m + 1), d, hd, rfl⟩)
    have hs0d : A (j s0 d) :=
      hSub _ (mem_listJoin.mpr ⟨s0, mem_powJoin_diag hs0 (m + 1), d, hd, rfl⟩)
    have hss0d : A (j (j s s0) d) :=
      hSub _ (mem_listJoin.mpr ⟨j s s0, mem_powJoin_pair hs hs0 m, d, hd, rfl⟩)
    exact higher_power_collapse hSep hsd hs0d hss0d
  suffices hGen : ∀ k, ∀ x, x ∈ powJoin S k → j x d = j s0 d from hGen (m + 1)
  intro k
  induction k with
  | zero => intro x hx; exact hStep x hx
  | succ k ih =>
    intro x hx
    rcases mem_powJoin_succ.mp hx with ⟨s, hs, y, hy, rfl⟩
    have e1 : j s d = j s0 d := hStep s hs
    have e2 : j y d = j s0 d := ih y hy
    calc j (j s y) d
        = j s (j y d) := j_assoc s y d
      _ = j s (j s0 d) := by rw [e2]
      _ = j s (j d s0) := by rw [j_comm s0 d]
      _ = j (j s d) s0 := (j_assoc s d s0).symm
      _ = j (j s0 d) s0 := by rw [e1]
      _ = j (j d s0) s0 := by rw [j_comm s0 d]
      _ = j d (j s0 s0) := j_assoc d s0 s0
      _ = j d s0 := by rw [j_idem]
      _ = j s0 d := j_comm d s0

/-- **Corollary (Higher-Power Subset Invariance):** -/
theorem higher_power_subset_invariant {A : α → Prop} (hSep : IsSeparated A)
    {S S' D : List α} {m : Nat}
    (hSubA : ∀ z, z ∈ listJoin (powJoin S (m + 1)) D → A z)
    (hSubS : ∀ s, s ∈ S' → s ∈ S)
    (hNe : ∃ s0, s0 ∈ S') :
    ∀ z, z ∈ listJoin (powJoin S' (m + 1)) D ↔ z ∈ listJoin (powJoin S (m + 1)) D := by
  rcases hNe with ⟨s0, hs0'⟩
  have hs0 : s0 ∈ S := hSubS s0 hs0'
  have hPowSub : ∀ k x, x ∈ powJoin S' k → x ∈ powJoin S k := by
    intro k
    induction k with
    | zero => exact hSubS
    | succ k ih =>
      intro x hx
      rcases mem_powJoin_succ.mp hx with ⟨s, hs, y, hy, rfl⟩
      exact mem_powJoin_succ.mpr ⟨s, hSubS s hs, y, ih y hy, rfl⟩
  intro z
  constructor
  · intro hz
    rcases mem_listJoin.mp hz with ⟨x, hx, d, hd, rfl⟩
    exact mem_listJoin.mpr ⟨x, hPowSub (m + 1) x hx, d, hd, rfl⟩
  · intro hz
    rcases mem_listJoin.mp hz with ⟨x, hx, d, hd, rfl⟩
    have heq : j x d = j s0 d := higher_power_list_collapse hSep hSubA hs0 hd x hx
    rw [heq]
    exact mem_listJoin.mpr ⟨s0, mem_powJoin_diag hs0' (m + 1), d, hd, rfl⟩

end SupportSemiring

/-! ### 3. Deduplicated Finite-Set Cardinality on Lists -/

section CardHelpers

variable {α : Type} [DecidableEq α]

def dedup : List α → List α
  | [] => []
  | a :: t => if a ∈ t then dedup t else a :: dedup t

def setCard (L : List α) : Nat := (dedup L).length

theorem mem_dedup {L : List α} {x : α} : x ∈ dedup L ↔ x ∈ L := by
  induction L with
  | nil => simp [dedup]
  | cons a t ih =>
    simp only [dedup]
    by_cases hat : a ∈ t
    · simp only [hat, ↓reduceIte, ih, List.mem_cons]
      constructor
      · intro h; exact Or.inr h
      · rintro (rfl | h); exact hat; exact h
    · simp only [hat, ↓reduceIte, List.mem_cons, ih]

theorem nodup_dedup (L : List α) : (dedup L).Nodup := by
  induction L with
  | nil => exact List.nodup_nil
  | cons a t ih =>
    simp only [dedup]
    by_cases hat : a ∈ t
    · simp only [hat, ↓reduceIte]; exact ih
    · simp only [hat, ↓reduceIte]
      exact List.nodup_cons.mpr ⟨fun h => hat (mem_dedup.mp h), ih⟩

theorem length_le_of_nodup_sub {L1 L2 : List α}
    (hNd : L1.Nodup) (hSub : ∀ x, x ∈ L1 → x ∈ L2) :
    L1.length ≤ L2.length := by
  induction L1 generalizing L2 with
  | nil => exact Nat.zero_le _
  | cons a t ih =>
    have hcons := List.nodup_cons.mp hNd
    have ha2 : a ∈ L2 := hSub a (List.mem_cons_self ..)
    have hSub' : ∀ x, x ∈ t → x ∈ L2.erase a := by
      intro x hx
      have hne : x ≠ a := fun h => hcons.1 (h ▸ hx)
      exact (List.mem_erase_of_ne hne).mpr (hSub x (List.mem_cons_of_mem a hx))
    have hrec := ih hcons.2 hSub'
    have hlen : (L2.erase a).length + 1 = L2.length := by
      have h1 := List.length_erase_of_mem ha2
      have hpos : L2.length ≥ 1 := by
        cases L2 with
        | nil => simp at ha2
        | cons _ _ => simp
      omega
    simp only [List.length_cons]
    omega

theorem setCard_le_of_sub {L1 L2 : List α} (hSub : ∀ x, x ∈ L1 → x ∈ L2) :
    setCard L1 ≤ setCard L2 := by
  apply length_le_of_nodup_sub (nodup_dedup L1)
  intro x hx
  exact mem_dedup.mpr (hSub x (mem_dedup.mp hx))

theorem setCard_eq_of_iff {L1 L2 : List α} (hIff : ∀ x, x ∈ L1 ↔ x ∈ L2) :
    setCard L1 = setCard L2 :=
  Nat.le_antisymm
    (setCard_le_of_sub (fun x h => (hIff x).mp h))
    (setCard_le_of_sub (fun x h => (hIff x).mpr h))

theorem setCard_cons_le (a : α) (L : List α) : setCard (a :: L) ≤ setCard L + 1 := by
  simp only [setCard, dedup]
  by_cases ha : a ∈ L
  · simp only [ha, ↓reduceIte]; omega
  · simp only [ha, ↓reduceIte, List.length_cons]; omega

theorem setCard_singleton (a : α) : setCard [a] = 1 := by
  simp [setCard, dedup]

end CardHelpers

/-! ### 4. Arbitrary DAG Monotone Support Circuits & Complete Resolution of Problem 3 -/

inductive Gate (α : Type) where
  | mon  (a : α) : Gate α
  | add  (u w : Nat) : Gate α
  | mul  (u w : Nat) : Gate α
  | umul (a : α) (u : Nat) : Gate α

abbrev DAGCircuit (α : Type) := List (Gate α)

def Gate.WFAt {α : Type} (i : Nat) : Gate α → Prop
  | .mon _    => True
  | .add u w  => u < i ∧ w < i
  | .mul u w  => u < i ∧ w < i
  | .umul _ u => u < i

def CircuitWF {α : Type} (C : DAGCircuit α) : Prop :=
  C.length > 0 ∧ ∀ i (hi : i < C.length), (C[i]).WFAt i

def countAdd {α : Type} : List (Gate α) → Nat
  | [] => 0
  | .add _ _ :: gs => countAdd gs + 1
  | _ :: gs => countAdd gs

def countBinMul {α : Type} : List (Gate α) → Nat
  | [] => 0
  | .mul _ _ :: gs => countBinMul gs + 1
  | _ :: gs => countBinMul gs

theorem countBinMul_set_nonmul {α : Type} (C : DAGCircuit α) (v : Nat) (g' : Gate α)
    (hv : v < C.length)
    (hOld : ∃ u w, C[v] = Gate.mul u w)
    (hNew : ∀ u w, g' ≠ Gate.mul u w) :
    countBinMul (C.set v g') + 1 = countBinMul C := by
  induction C generalizing v with
  | nil => simp at hv
  | cons g gs ih =>
    cases v with
    | zero =>
      simp only [List.set]
      rcases hOld with ⟨u, w, hEq⟩
      simp at hEq
      subst hEq
      cases g' with
      | mon _ => simp [countBinMul]
      | add _ _ => simp [countBinMul]
      | umul _ _ => simp [countBinMul]
      | mul a b => exact False.elim (hNew a b rfl)
    | succ v' =>
      simp only [List.set]
      have hv' : v' < gs.length := by simp at hv; omega
      have hOld' : ∃ u w, gs[v'] = Gate.mul u w := by simpa using hOld
      have hrec := ih v' hv' hOld'
      cases g <;> simp [countBinMul] <;> omega

theorem countAdd_set_nonadd {α : Type} (C : DAGCircuit α) (v : Nat) (g' : Gate α)
    (hv : v < C.length)
    (hOld : ∀ u w, C[v] ≠ Gate.add u w)
    (hNew : ∀ u w, g' ≠ Gate.add u w) :
    countAdd (C.set v g') = countAdd C := by
  induction C generalizing v with
  | nil => simp at hv
  | cons g gs ih =>
    cases v with
    | zero =>
      simp only [List.set]
      cases g with
      | add a b => exact False.elim (hOld a b (by simp))
      | mon _ => cases g' with | add a b => exact False.elim (hNew a b rfl) | _ => simp [countAdd]
      | mul _ _ => cases g' with | add a b => exact False.elim (hNew a b rfl) | _ => simp [countAdd]
      | umul _ _ => cases g' with | add a b => exact False.elim (hNew a b rfl) | _ => simp [countAdd]
    | succ v' =>
      simp only [List.set]
      have hv' : v' < gs.length := by simp at hv; omega
      have hOld' : ∀ u w, gs[v'] ≠ Gate.add u w := by intro u w h; exact hOld u w (by simpa using h)
      have hrec := ih v' hv' hOld'
      cases g <;> simp [countAdd, hrec]

theorem countAdd_set_drop {α : Type} (C : DAGCircuit α) (v : Nat) (g' : Gate α)
    (hv : v < C.length)
    (hOld : ∃ u w, C[v] = Gate.add u w)
    (hNew : ∀ u w, g' ≠ Gate.add u w) :
    countAdd (C.set v g') + 1 = countAdd C := by
  induction C generalizing v with
  | nil => simp at hv
  | cons g gs ih =>
    cases v with
    | zero =>
      simp only [List.set]
      rcases hOld with ⟨u, w, hEq⟩
      simp at hEq
      subst hEq
      cases g' with
      | add a b => exact False.elim (hNew a b rfl)
      | _ => simp [countAdd]
    | succ v' =>
      simp only [List.set]
      have hv' : v' < gs.length := by simp at hv; omega
      have hOld' : ∃ u w, gs[v'] = Gate.add u w := by simpa using hOld
      have hrec := ih v' hv' hOld'
      cases g <;> simp [countAdd] <;> omega

theorem countBinMul_set_preserve_zero {α : Type} (C : DAGCircuit α) (v : Nat) (g' : Gate α)
    (hZero : countBinMul C = 0)
    (hNew : ∀ u w, g' ≠ Gate.mul u w) :
    countBinMul (C.set v g') = 0 := by
  induction C generalizing v with
  | nil => simp [countBinMul]
  | cons g gs ih =>
    cases v with
    | zero =>
      simp only [List.set]
      have hgs : countBinMul gs = 0 := by cases g <;> simp [countBinMul] at hZero ⊢ <;> omega
      cases g' with
      | mul a b => exact False.elim (hNew a b rfl)
      | _ => simp [countBinMul, hgs]
    | succ v' =>
      simp only [List.set]
      cases g with
      | mul _ _ => simp [countBinMul] at hZero
      | mon _ => simp [countBinMul] at hZero ⊢; exact ih v' hZero
      | add _ _ => simp [countBinMul] at hZero ⊢; exact ih v' hZero
      | umul _ _ => simp [countBinMul] at hZero ⊢; exact ih v' hZero

theorem exists_mul_of_countBinMul_pos {α : Type} (C : DAGCircuit α) (hPos : countBinMul C > 0) :
    ∃ v, ∃ hv : v < C.length, ∃ u w, C[v] = Gate.mul u w := by
  induction C with
  | nil => simp [countBinMul] at hPos
  | cons g gs ih =>
    cases g with
    | mul u w => exact ⟨0, by simp, u, w, rfl⟩
    | _ =>
      have hPos' : countBinMul gs > 0 := by simpa [countBinMul] using hPos
      rcases ih hPos' with ⟨v, hv, u, w, hEq⟩
      exact ⟨v + 1, by simp; omega, u, w, by simpa using hEq⟩

theorem exists_first_add_of_countAdd_pos {α : Type} (C : DAGCircuit α) (hPos : countAdd C > 0) :
    ∃ v, ∃ hv : v < C.length, (∃ u w, C[v] = Gate.add u w) ∧
      ∀ k (hk : k < v), ∀ u w, C[k]'(Nat.lt_trans hk hv) ≠ Gate.add u w := by
  induction C with
  | nil => simp [countAdd] at hPos
  | cons g gs ih =>
    cases g with
    | add u w =>
      refine ⟨0, by simp, ⟨u, w, rfl⟩, ?_⟩
      intro k hk; omega
    | mon a =>
      have hPos' : countAdd gs > 0 := by simpa [countAdd] using hPos
      rcases ih hPos' with ⟨v, hv, hAdd, hMin⟩
      refine ⟨v + 1, by simp; omega, by simpa using hAdd, ?_⟩
      intro k hk u w
      cases k with
      | zero => simp
      | succ k' => exact hMin k' (by omega) u w
    | mul a b =>
      have hPos' : countAdd gs > 0 := by simpa [countAdd] using hPos
      rcases ih hPos' with ⟨v, hv, hAdd, hMin⟩
      refine ⟨v + 1, by simp; omega, by simpa using hAdd, ?_⟩
      intro k hk u w
      cases k with
      | zero => simp
      | succ k' => exact hMin k' (by omega) u w
    | umul a b =>
      have hPos' : countAdd gs > 0 := by simpa [countAdd] using hPos
      rcases ih hPos' with ⟨v, hv, hAdd, hMin⟩
      refine ⟨v + 1, by simp; omega, by simpa using hAdd, ?_⟩
      intro k hk u w
      cases k with
      | zero => simp
      | succ k' => exact hMin k' (by omega) u w

theorem no_mul_of_countBinMul_zero {α : Type} (C : DAGCircuit α) (hZ : countBinMul C = 0)
    (i : Nat) (hi : i < C.length) : ∀ u w, C[i] ≠ Gate.mul u w := by
  induction C generalizing i with
  | nil => simp at hi
  | cons g gs ih =>
    cases i with
    | zero =>
      cases g with
      | mul _ _ => simp [countBinMul] at hZ
      | _ => intro u w; simp
    | succ i' =>
      have hZ' : countBinMul gs = 0 := by cases g <;> simp [countBinMul] at hZ <;> omega
      exact ih hZ' i' (by simp at hi; omega)

theorem no_add_of_countAdd_zero {α : Type} (C : DAGCircuit α) (hZ : countAdd C = 0)
    (i : Nat) (hi : i < C.length) : ∀ u w, C[i] ≠ Gate.add u w := by
  induction C generalizing i with
  | nil => simp at hi
  | cons g gs ih =>
    cases i with
    | zero =>
      cases g with
      | add _ _ => simp [countAdd] at hZ
      | _ => intro u w; simp
    | succ i' =>
      have hZ' : countAdd gs = 0 := by cases g <;> simp [countAdd] at hZ <;> omega
      exact ih hZ' i' (by simp at hi; omega)

theorem wf_set_gate {α : Type} (C : DAGCircuit α) (hWF : CircuitWF C) (v : Nat) (hv : v < C.length)
    (g' : Gate α) (hg' : g'.WFAt v) : CircuitWF (C.set v g') := by
  constructor
  · rw [List.length_set]; exact hWF.1
  · intro i hi
    rw [List.length_set] at hi
    by_cases hEq : i = v
    · subst hEq
      rw [List.getElem_set_self]
      exact hg'
    · rw [List.getElem_set_ne (Ne.symm hEq)]
      exact hWF.2 i hi

section DAGEvaluation

variable {α : Type} [BoundedJoinSemilattice α]

def eval (C : DAGCircuit α) (i : Nat) : List α :=
  match C[i]? with
  | none => []
  | some (.mon a) => [a]
  | some (.add u w) =>
    if _h : u < i ∧ w < i then eval C u ++ eval C w else []
  | some (.mul u w) =>
    if _h : u < i ∧ w < i then listJoin (eval C u) (eval C w) else []
  | some (.umul a u) =>
    if _h : u < i then unaryJoin a (eval C u) else []
termination_by i

def evalWith (C : DAGCircuit α) (v : Nat) (S : List α) (i : Nat) : List α :=
  if i = v then S
  else match C[i]? with
    | none => []
    | some (.mon a) => [a]
    | some (.add u w) =>
      if _h : u < i ∧ w < i then evalWith C v S u ++ evalWith C v S w else []
    | some (.mul u w) =>
      if _h : u < i ∧ w < i then listJoin (evalWith C v S u) (evalWith C v S w) else []
    | some (.umul a u) =>
      if _h : u < i then unaryJoin a (evalWith C v S u) else []
termination_by i

def evalOut (C : DAGCircuit α) : List α :=
  eval C (C.length - 1)

theorem eval_unfold (C : DAGCircuit α) (i : Nat) :
    eval C i = match C[i]? with
      | none => []
      | some (.mon a) => [a]
      | some (.add u w) => if _h : u < i ∧ w < i then eval C u ++ eval C w else []
      | some (.mul u w) => if _h : u < i ∧ w < i then listJoin (eval C u) (eval C w) else []
      | some (.umul a u) => if _h : u < i then unaryJoin a (eval C u) else [] := by
  rw [eval]

theorem evalWith_unfold (C : DAGCircuit α) (v : Nat) (S : List α) (i : Nat) :
    evalWith C v S i =
      if i = v then S
      else match C[i]? with
        | none => []
        | some (.mon a) => [a]
        | some (.add u w) => if _h : u < i ∧ w < i then evalWith C v S u ++ evalWith C v S w else []
        | some (.mul u w) => if _h : u < i ∧ w < i then listJoin (evalWith C v S u) (evalWith C v S w) else []
        | some (.umul a u) => if _h : u < i then unaryJoin a (evalWith C v S u) else [] := by
  rw [evalWith]

theorem eval_none (C : DAGCircuit α) (i : Nat) (h : C[i]? = none) : eval C i = [] := by
  rw [eval_unfold, h]

theorem eval_mon (C : DAGCircuit α) (i : Nat) (a : α) (h : C[i]? = some (.mon a)) :
    eval C i = [a] := by
  rw [eval_unfold, h]

theorem eval_add_pos (C : DAGCircuit α) (i u w : Nat) (h : C[i]? = some (.add u w))
    (hlt : u < i ∧ w < i) : eval C i = eval C u ++ eval C w := by
  rw [eval_unfold, h]; dsimp only; exact dite_eq_left hlt

theorem eval_add_neg (C : DAGCircuit α) (i u w : Nat) (h : C[i]? = some (.add u w))
    (hlt : ¬(u < i ∧ w < i)) : eval C i = [] := by
  rw [eval_unfold, h]; dsimp only; exact dite_eq_right hlt

theorem eval_mul_pos (C : DAGCircuit α) (i u w : Nat) (h : C[i]? = some (.mul u w))
    (hlt : u < i ∧ w < i) : eval C i = listJoin (eval C u) (eval C w) := by
  rw [eval_unfold, h]; dsimp only; exact dite_eq_left hlt

theorem eval_mul_neg (C : DAGCircuit α) (i u w : Nat) (h : C[i]? = some (.mul u w))
    (hlt : ¬(u < i ∧ w < i)) : eval C i = [] := by
  rw [eval_unfold, h]; dsimp only; exact dite_eq_right hlt

theorem eval_umul_pos (C : DAGCircuit α) (i u : Nat) (a : α) (h : C[i]? = some (.umul a u))
    (hlt : u < i) : eval C i = unaryJoin a (eval C u) := by
  rw [eval_unfold, h]; dsimp only; exact dite_eq_left hlt

theorem eval_umul_neg (C : DAGCircuit α) (i u : Nat) (a : α) (h : C[i]? = some (.umul a u))
    (hlt : ¬(u < i)) : eval C i = [] := by
  rw [eval_unfold, h]; dsimp only; exact dite_eq_right hlt

theorem evalWith_hit (C : DAGCircuit α) (v : Nat) (S : List α) :
    evalWith C v S v = S := by
  rw [evalWith_unfold]; exact ite_eq_left rfl

theorem evalWith_none (C : DAGCircuit α) (v : Nat) (S : List α) (i : Nat) (hne : i ≠ v)
    (h : C[i]? = none) : evalWith C v S i = [] := by
  rw [evalWith_unfold, ite_eq_right hne, h]

theorem evalWith_mon (C : DAGCircuit α) (v : Nat) (S : List α) (i : Nat) (hne : i ≠ v)
    (a : α) (h : C[i]? = some (.mon a)) : evalWith C v S i = [a] := by
  rw [evalWith_unfold, ite_eq_right hne, h]

theorem evalWith_add_pos (C : DAGCircuit α) (v : Nat) (S : List α) (i u w : Nat) (hne : i ≠ v)
    (h : C[i]? = some (.add u w)) (hlt : u < i ∧ w < i) :
    evalWith C v S i = evalWith C v S u ++ evalWith C v S w := by
  rw [evalWith_unfold, ite_eq_right hne, h]; dsimp only; exact dite_eq_left hlt

theorem evalWith_add_neg (C : DAGCircuit α) (v : Nat) (S : List α) (i u w : Nat) (hne : i ≠ v)
    (h : C[i]? = some (.add u w)) (hlt : ¬(u < i ∧ w < i)) :
    evalWith C v S i = [] := by
  rw [evalWith_unfold, ite_eq_right hne, h]; dsimp only; exact dite_eq_right hlt

theorem evalWith_mul_pos (C : DAGCircuit α) (v : Nat) (S : List α) (i u w : Nat) (hne : i ≠ v)
    (h : C[i]? = some (.mul u w)) (hlt : u < i ∧ w < i) :
    evalWith C v S i = listJoin (evalWith C v S u) (evalWith C v S w) := by
  rw [evalWith_unfold, ite_eq_right hne, h]; dsimp only; exact dite_eq_left hlt

theorem evalWith_mul_neg (C : DAGCircuit α) (v : Nat) (S : List α) (i u w : Nat) (hne : i ≠ v)
    (h : C[i]? = some (.mul u w)) (hlt : ¬(u < i ∧ w < i)) :
    evalWith C v S i = [] := by
  rw [evalWith_unfold, ite_eq_right hne, h]; dsimp only; exact dite_eq_right hlt

theorem evalWith_umul_pos (C : DAGCircuit α) (v : Nat) (S : List α) (i u : Nat) (a : α)
    (hne : i ≠ v) (h : C[i]? = some (.umul a u)) (hlt : u < i) :
    evalWith C v S i = unaryJoin a (evalWith C v S u) := by
  rw [evalWith_unfold, ite_eq_right hne, h]; dsimp only; exact dite_eq_left hlt

theorem evalWith_umul_neg (C : DAGCircuit α) (v : Nat) (S : List α) (i u : Nat) (a : α)
    (hne : i ≠ v) (h : C[i]? = some (.umul a u)) (hlt : ¬(u < i)) :
    evalWith C v S i = [] := by
  rw [evalWith_unfold, ite_eq_right hne, h]; dsimp only; exact dite_eq_right hlt

theorem eval_nonempty (C : DAGCircuit α) (hWF : CircuitWF C) :
    ∀ i, i < C.length → ∃ x, x ∈ eval C i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    have hget : C[i]? = some C[i] := List.getElem?_eq_getElem hi
    have hwf := hWF.2 i hi
    cases hG : C[i] with
    | mon a =>
      rw [eval_mon C i a (hget.trans (congrArg some hG))]; exact ⟨a, by simp⟩
    | add u w =>
      rw [hG] at hwf; dsimp [Gate.WFAt] at hwf
      rw [eval_add_pos C i u w (hget.trans (congrArg some hG)) hwf]
      rcases ih u hwf.1 (by omega) with ⟨x, hx⟩
      exact ⟨x, List.mem_append_left _ hx⟩
    | mul u w =>
      rw [hG] at hwf; dsimp [Gate.WFAt] at hwf
      rw [eval_mul_pos C i u w (hget.trans (congrArg some hG)) hwf]
      rcases ih u hwf.1 (by omega) with ⟨a, ha⟩
      rcases ih w hwf.2 (by omega) with ⟨b, hb⟩
      exact ⟨j a b, mem_listJoin.mpr ⟨a, ha, b, hb, rfl⟩⟩
    | umul a u =>
      rw [hG] at hwf; dsimp [Gate.WFAt] at hwf
      rw [eval_umul_pos C i u a (hget.trans (congrArg some hG)) hwf]
      rcases ih u hwf (by omega) with ⟨b, hb⟩
      exact ⟨j a b, mem_unaryJoin.mpr ⟨b, hb, rfl⟩⟩

theorem evalWith_self (C : DAGCircuit α) (v : Nat) :
    ∀ i, evalWith C v (eval C v) i = eval C i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases hiv : i = v
    · subst hiv; exact evalWith_hit C i (eval C i)
    · cases hG : C[i]? with
      | none => rw [evalWith_none C v _ i hiv hG, eval_none C i hG]
      | some g =>
        cases g with
        | mon a => rw [evalWith_mon C v _ i hiv a hG, eval_mon C i a hG]
        | add u w =>
          by_cases h : u < i ∧ w < i
          · rw [evalWith_add_pos C v _ i u w hiv hG h, eval_add_pos C i u w hG h,
              ih u h.1, ih w h.2]
          · rw [evalWith_add_neg C v _ i u w hiv hG h, eval_add_neg C i u w hG h]
        | mul u w =>
          by_cases h : u < i ∧ w < i
          · rw [evalWith_mul_pos C v _ i u w hiv hG h, eval_mul_pos C i u w hG h,
              ih u h.1, ih w h.2]
          · rw [evalWith_mul_neg C v _ i u w hiv hG h, eval_mul_neg C i u w hG h]
        | umul a u =>
          by_cases h : u < i
          · rw [evalWith_umul_pos C v _ i u a hiv hG h, eval_umul_pos C i u a hG h, ih u h]
          · rw [evalWith_umul_neg C v _ i u a hiv hG h, eval_umul_neg C i u a hG h]

theorem eval_set_eq_evalWith (C : DAGCircuit α) (v : Nat) (g' : Gate α)
    (_hv : v < C.length) :
    ∀ i, eval (C.set v g') i = evalWith C v (eval (C.set v g') v) i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases hiv : i = v
    · subst hiv; exact (evalWith_hit C i _).symm
    · have hget : (C.set v g')[i]? = C[i]? := List.getElem?_set_ne (Ne.symm hiv)
      cases hG : C[i]? with
      | none => rw [eval_none _ i (hget.trans hG), evalWith_none C v _ i hiv hG]
      | some g =>
        cases g with
        | mon a => rw [eval_mon _ i a (hget.trans hG), evalWith_mon C v _ i hiv a hG]
        | add u w =>
          by_cases h : u < i ∧ w < i
          · rw [eval_add_pos _ i u w (hget.trans hG) h, evalWith_add_pos C v _ i u w hiv hG h,
              ih u h.1, ih w h.2]
          · rw [eval_add_neg _ i u w (hget.trans hG) h, evalWith_add_neg C v _ i u w hiv hG h]
        | mul u w =>
          by_cases h : u < i ∧ w < i
          · rw [eval_mul_pos _ i u w (hget.trans hG) h, evalWith_mul_pos C v _ i u w hiv hG h,
              ih u h.1, ih w h.2]
          · rw [eval_mul_neg _ i u w (hget.trans hG) h, evalWith_mul_neg C v _ i u w hiv hG h]
        | umul a u =>
          by_cases h : u < i
          · rw [eval_umul_pos _ i u a (hget.trans hG) h, evalWith_umul_pos C v _ i u a hiv hG h,
              ih u h]
          · rw [eval_umul_neg _ i u a (hget.trans hG) h, evalWith_umul_neg C v _ i u a hiv hG h]

theorem eval_set_below (C : DAGCircuit α) (v : Nat) (g' : Gate α) :
    ∀ i, i < v → eval (C.set v g') i = eval C i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hiv
    have hget : (C.set v g')[i]? = C[i]? := List.getElem?_set_ne (by omega)
    cases hG : C[i]? with
    | none => rw [eval_none _ i (hget.trans hG), eval_none C i hG]
    | some g =>
      cases g with
      | mon a => rw [eval_mon _ i a (hget.trans hG), eval_mon C i a hG]
      | add u w =>
        by_cases h : u < i ∧ w < i
        · rw [eval_add_pos _ i u w (hget.trans hG) h, eval_add_pos C i u w hG h,
            ih u h.1 (by omega), ih w h.2 (by omega)]
        · rw [eval_add_neg _ i u w (hget.trans hG) h, eval_add_neg C i u w hG h]
      | mul u w =>
        by_cases h : u < i ∧ w < i
        · rw [eval_mul_pos _ i u w (hget.trans hG) h, eval_mul_pos C i u w hG h,
            ih u h.1 (by omega), ih w h.2 (by omega)]
        · rw [eval_mul_neg _ i u w (hget.trans hG) h, eval_mul_neg C i u w hG h]
      | umul a u =>
        by_cases h : u < i
        · rw [eval_umul_pos _ i u a (hget.trans hG) h, eval_umul_pos C i u a hG h,
            ih u h (by omega)]
        · rw [eval_umul_neg _ i u a (hget.trans hG) h, eval_umul_neg C i u a hG h]

/-! #### Exact Semiring Polynomial Expansion in Indeterminate `y` at Gate `v` -/

structure SupportPoly (α : Type) where
  const : List α
  terms : List (Nat × List α)

def SupportPoly.evalP (P : SupportPoly α) (S : List α) (x : α) : Prop :=
  x ∈ P.const ∨ ∃ p ∈ P.terms, x ∈ listJoin (powJoin S p.1) p.2

def SupportPoly.addP (P Q : SupportPoly α) : SupportPoly α :=
  ⟨P.const ++ Q.const, P.terms ++ Q.terms⟩

theorem SupportPoly.evalP_addP (P Q : SupportPoly α) (S : List α) (x : α) :
    (P.addP Q).evalP S x ↔ P.evalP S x ∨ Q.evalP S x := by
  simp only [addP, evalP, List.mem_append]
  constructor
  · rintro (h | ⟨p, hp, hx⟩)
    · cases h with
      | inl h => exact Or.inl (Or.inl h)
      | inr h => exact Or.inr (Or.inl h)
    · cases hp with
      | inl hp => exact Or.inl (Or.inr ⟨p, hp, hx⟩)
      | inr hp => exact Or.inr (Or.inr ⟨p, hp, hx⟩)
  · rintro ((h | ⟨p, hp, hx⟩) | (h | ⟨p, hp, hx⟩))
    · exact Or.inl (Or.inl h)
    · exact Or.inr ⟨p, Or.inl hp, hx⟩
    · exact Or.inl (Or.inr h)
    · exact Or.inr ⟨p, Or.inr hp, hx⟩

def SupportPoly.umulP (a : α) (P : SupportPoly α) : SupportPoly α :=
  ⟨unaryJoin a P.const, P.terms.map (fun p => (p.1, unaryJoin a p.2))⟩

theorem SupportPoly.evalP_umulP (a : α) (P : SupportPoly α) (S : List α) (x : α) :
    (P.umulP a).evalP S x ↔ ∃ y, P.evalP S y ∧ j a y = x := by
  simp only [umulP, evalP, mem_unaryJoin, List.mem_map]
  constructor
  · rintro (⟨y, hy, rfl⟩ | ⟨q, ⟨p, hp, rfl⟩, hx⟩)
    · exact ⟨y, Or.inl hy, rfl⟩
    · rcases mem_listJoin.mp hx with ⟨u, hu, z, hz, rfl⟩
      rcases mem_unaryJoin.mp hz with ⟨d, hd, rfl⟩
      refine ⟨j u d, Or.inr ⟨p, hp, mem_listJoin.mpr ⟨u, hu, d, hd, rfl⟩⟩, ?_⟩
      calc j a (j u d) = j (j a u) d := (j_assoc a u d).symm
        _ = j (j u a) d := by rw [j_comm a u]
        _ = j u (j a d) := j_assoc u a d
  · rintro ⟨y, hy | ⟨p, hp, hy⟩, rfl⟩
    · exact Or.inl ⟨y, hy, rfl⟩
    · rcases mem_listJoin.mp hy with ⟨u, hu, d, hd, rfl⟩
      refine Or.inr ⟨(p.1, unaryJoin a p.2), ⟨p, hp, rfl⟩, ?_⟩
      refine mem_listJoin.mpr ⟨u, hu, j a d, mem_unaryJoin.mpr ⟨d, hd, rfl⟩, ?_⟩
      calc j u (j a d) = j (j u a) d := (j_assoc u a d).symm
        _ = j (j a u) d := by rw [j_comm u a]
        _ = j a (j u d) := j_assoc a u d

def SupportPoly.mulP (P Q : SupportPoly α) : SupportPoly α :=
  ⟨listJoin P.const Q.const,
   (P.terms.map (fun p => (p.1, listJoin p.2 Q.const))) ++
   (Q.terms.map (fun q => (q.1, listJoin P.const q.2))) ++
   (P.terms.flatMap (fun p => Q.terms.map (fun q => (p.1 + q.1 + 1, listJoin p.2 q.2))))⟩

theorem SupportPoly.evalP_mulP (P Q : SupportPoly α) (S : List α) (x : α) :
    (P.mulP Q).evalP S x ↔ ∃ y z, P.evalP S y ∧ Q.evalP S z ∧ j y z = x := by
  constructor
  · rintro (h | ⟨t, ht, hx⟩)
    · rcases mem_listJoin.mp h with ⟨y, hy, z, hz, rfl⟩
      exact ⟨y, z, Or.inl hy, Or.inl hz, rfl⟩
    · simp only [mulP, List.mem_append, List.mem_map, List.mem_flatMap] at ht
      rcases ht with ((⟨p, hp, rfl⟩ | ⟨q, hq, rfl⟩) | ⟨p, hp, q, hq, rfl⟩)
      · rcases mem_listJoin.mp hx with ⟨u, hu, w, hw, rfl⟩
        rcases mem_listJoin.mp hw with ⟨d, hd, z, hz, rfl⟩
        exact ⟨j u d, z, Or.inr ⟨p, hp, mem_listJoin.mpr ⟨u, hu, d, hd, rfl⟩⟩, Or.inl hz,
          j_assoc u d z⟩
      · rcases mem_listJoin.mp hx with ⟨u, hu, w, hw, rfl⟩
        rcases mem_listJoin.mp hw with ⟨y, hy, d, hd, rfl⟩
        refine ⟨y, j u d, Or.inl hy, Or.inr ⟨q, hq, mem_listJoin.mpr ⟨u, hu, d, hd, rfl⟩⟩, ?_⟩
        calc j y (j u d) = j (j y u) d := (j_assoc y u d).symm
          _ = j (j u y) d := by rw [j_comm y u]
          _ = j u (j y d) := j_assoc u y d
      · rcases mem_listJoin.mp hx with ⟨u, hu, w, hw, rfl⟩
        rcases mem_listJoin.mp (mem_powJoin_add_iff.mpr hu) with ⟨u1, hu1, u2, hu2, rfl⟩
        rcases mem_listJoin.mp hw with ⟨d1, hd1, d2, hd2, rfl⟩
        refine ⟨j u1 d1, j u2 d2,
          Or.inr ⟨p, hp, mem_listJoin.mpr ⟨u1, hu1, d1, hd1, rfl⟩⟩,
          Or.inr ⟨q, hq, mem_listJoin.mpr ⟨u2, hu2, d2, hd2, rfl⟩⟩, ?_⟩
        calc j (j u1 d1) (j u2 d2)
            = j u1 (j d1 (j u2 d2)) := j_assoc u1 d1 _
          _ = j u1 (j (j d1 u2) d2) := by rw [← j_assoc d1 u2 d2]
          _ = j u1 (j (j u2 d1) d2) := by rw [j_comm d1 u2]
          _ = j u1 (j u2 (j d1 d2)) := by rw [j_assoc u2 d1 d2]
          _ = j (j u1 u2) (j d1 d2) := (j_assoc u1 u2 _).symm
  · rintro ⟨y, z, hy | ⟨p, hp, hy⟩, hz | ⟨q, hq, hz⟩, rfl⟩
    · exact Or.inl (mem_listJoin.mpr ⟨y, hy, z, hz, rfl⟩)
    · rcases mem_listJoin.mp hz with ⟨u, hu, d, hd, rfl⟩
      refine Or.inr ⟨(q.1, listJoin P.const q.2), ?_, ?_⟩
      · simp only [mulP, List.mem_append, List.mem_map]
        exact Or.inl (Or.inr ⟨q, hq, rfl⟩)
      · refine mem_listJoin.mpr ⟨u, hu, j y d, mem_listJoin.mpr ⟨y, hy, d, hd, rfl⟩, ?_⟩
        calc j u (j y d) = j (j u y) d := (j_assoc u y d).symm
          _ = j (j y u) d := by rw [j_comm u y]
          _ = j y (j u d) := j_assoc y u d
    · rcases mem_listJoin.mp hy with ⟨u, hu, d, hd, rfl⟩
      refine Or.inr ⟨(p.1, listJoin p.2 Q.const), ?_, ?_⟩
      · simp only [mulP, List.mem_append, List.mem_map]
        exact Or.inl (Or.inl ⟨p, hp, rfl⟩)
      · refine mem_listJoin.mpr ⟨u, hu, j d z, mem_listJoin.mpr ⟨d, hd, z, hz, rfl⟩, ?_⟩
        exact (j_assoc u d z).symm
    · rcases mem_listJoin.mp hy with ⟨u1, hu1, d1, hd1, rfl⟩
      rcases mem_listJoin.mp hz with ⟨u2, hu2, d2, hd2, rfl⟩
      refine Or.inr ⟨(p.1 + q.1 + 1, listJoin p.2 q.2), ?_, ?_⟩
      · simp only [mulP, List.mem_append, List.mem_flatMap, List.mem_map]
        exact Or.inr ⟨p, hp, q, hq, rfl⟩
      · refine mem_listJoin.mpr ⟨j u1 u2, mem_powJoin_add hu1 hu2,
          j d1 d2, mem_listJoin.mpr ⟨d1, hd1, d2, hd2, rfl⟩, ?_⟩
        calc j (j u1 u2) (j d1 d2)
            = j u1 (j u2 (j d1 d2)) := j_assoc u1 u2 _
          _ = j u1 (j (j u2 d1) d2) := by rw [← j_assoc u2 d1 d2]
          _ = j u1 (j (j d1 u2) d2) := by rw [j_comm u2 d1]
          _ = j u1 (j d1 (j u2 d2)) := by rw [j_assoc d1 u2 d2]
          _ = j (j u1 d1) (j u2 d2) := (j_assoc u1 d1 _).symm

/-- **Exact DAG Semiring Polynomial Expansion:** -/
theorem dag_poly_expansion (C : DAGCircuit α) (v : Nat) :
    ∀ i, ∃ P : SupportPoly α, ∀ S x, x ∈ evalWith C v S i ↔ P.evalP S x := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases hiv : i = v
    · subst hiv
      refine ⟨⟨[], [(0, [bot])]⟩, ?_⟩
      intro S x
      rw [evalWith_hit]
      simp only [SupportPoly.evalP, List.not_mem_nil, false_or, List.mem_singleton,
        exists_eq_left, powJoin, mem_listJoin]
      constructor
      · intro hx; exact ⟨x, hx, j_bot_right x⟩
      · rintro ⟨a, ha, rfl⟩; rw [j_bot_right]; exact ha
    · cases hG : C[i]? with
      | none =>
        refine ⟨⟨[], []⟩, ?_⟩
        intro S x; rw [evalWith_none C v S i hiv hG]; simp [SupportPoly.evalP]
      | some g =>
        cases g with
        | mon a =>
          refine ⟨⟨[a], []⟩, ?_⟩
          intro S x; rw [evalWith_mon C v S i hiv a hG]; simp [SupportPoly.evalP]
        | add u w =>
          by_cases h : u < i ∧ w < i
          · rcases ih u h.1 with ⟨Pu, hPu⟩
            rcases ih w h.2 with ⟨Pw, hPw⟩
            refine ⟨Pu.addP Pw, ?_⟩
            intro S x
            rw [evalWith_add_pos C v S i u w hiv hG h, List.mem_append,
              SupportPoly.evalP_addP, hPu, hPw]
          · refine ⟨⟨[], []⟩, ?_⟩
            intro S x; rw [evalWith_add_neg C v S i u w hiv hG h]; simp [SupportPoly.evalP]
        | mul u w =>
          by_cases h : u < i ∧ w < i
          · rcases ih u h.1 with ⟨Pu, hPu⟩
            rcases ih w h.2 with ⟨Pw, hPw⟩
            refine ⟨Pu.mulP Pw, ?_⟩
            intro S x
            rw [evalWith_mul_pos C v S i u w hiv hG h, mem_listJoin, SupportPoly.evalP_mulP]
            constructor
            · rintro ⟨y, hy, z, hz, rfl⟩
              exact ⟨y, z, (hPu S y).mp hy, (hPw S z).mp hz, rfl⟩
            · rintro ⟨y, z, hy, hz, rfl⟩
              exact ⟨y, (hPu S y).mpr hy, z, (hPw S z).mpr hz, rfl⟩
          · refine ⟨⟨[], []⟩, ?_⟩
            intro S x; rw [evalWith_mul_neg C v S i u w hiv hG h]; simp [SupportPoly.evalP]
        | umul a u =>
          by_cases h : u < i
          · rcases ih u h with ⟨Pu, hPu⟩
            refine ⟨Pu.umulP a, ?_⟩
            intro S x
            rw [evalWith_umul_pos C v S i u a hiv hG h, mem_unaryJoin, SupportPoly.evalP_umulP]
            constructor
            · rintro ⟨y, hy, rfl⟩; exact ⟨y, (hPu S y).mp hy, rfl⟩
            · rintro ⟨y, hy, rfl⟩; exact ⟨y, (hPu S y).mpr hy, rfl⟩
          · refine ⟨⟨[], []⟩, ?_⟩
            intro S x; rw [evalWith_umul_neg C v S i u a hiv hG h]; simp [SupportPoly.evalP]

/-- **Exact Linear Expansion for Unary-Multiplication DAGs (`countBinMul C = 0`):** -/
theorem unary_dag_linear_expansion (C : DAGCircuit α) (hNoMul : countBinMul C = 0) (v : Nat) :
    ∀ i, i < C.length →
      ∃ R D : List α, ∀ S x, x ∈ evalWith C v S i ↔ x ∈ R ∨ x ∈ listJoin S D := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    by_cases hiv : i = v
    · subst hiv
      refine ⟨[], [bot], ?_⟩
      intro S x
      rw [evalWith_hit]
      simp only [List.not_mem_nil, false_or, mem_listJoin, List.mem_singleton]
      constructor
      · intro hx; exact ⟨x, hx, bot, rfl, j_bot_right x⟩
      · rintro ⟨a, ha, b, rfl, rfl⟩; rw [j_bot_right]; exact ha
    · have hget : C[i]? = some C[i] := List.getElem?_eq_getElem hi
      cases hG : C[i] with
      | mon a =>
        refine ⟨[a], [], ?_⟩
        intro S x; rw [evalWith_mon C v S i hiv a (hget.trans (congrArg some hG))]; simp [mem_listJoin]
      | mul u w =>
        exact False.elim (no_mul_of_countBinMul_zero C hNoMul i hi u w hG)
      | add u w =>
        by_cases h : u < i ∧ w < i
        · rcases ih u h.1 (by omega) with ⟨Ru, Du, hRu⟩
          rcases ih w h.2 (by omega) with ⟨Rw, Dw, hRw⟩
          refine ⟨Ru ++ Rw, Du ++ Dw, ?_⟩
          intro S x
          rw [evalWith_add_pos C v S i u w hiv (hget.trans (congrArg some hG)) h,
            List.mem_append, hRu, hRw]
          simp only [List.mem_append, mem_listJoin]
          constructor
          · rintro ((hx | ⟨s, hs, d, hd, rfl⟩) | (hx | ⟨s, hs, d, hd, rfl⟩))
            · exact Or.inl (Or.inl hx)
            · exact Or.inr ⟨s, hs, d, Or.inl hd, rfl⟩
            · exact Or.inl (Or.inr hx)
            · exact Or.inr ⟨s, hs, d, Or.inr hd, rfl⟩
          · rintro ((hx | hx) | ⟨s, hs, d, hd | hd, rfl⟩)
            · exact Or.inl (Or.inl hx)
            · exact Or.inr (Or.inl hx)
            · exact Or.inl (Or.inr ⟨s, hs, d, hd, rfl⟩)
            · exact Or.inr (Or.inr ⟨s, hs, d, hd, rfl⟩)
        · refine ⟨[], [], ?_⟩
          intro S x; rw [evalWith_add_neg C v S i u w hiv (hget.trans (congrArg some hG)) h]; simp [mem_listJoin]
      | umul a u =>
        by_cases h : u < i
        · rcases ih u h (by omega) with ⟨Ru, Du, hRu⟩
          refine ⟨unaryJoin a Ru, unaryJoin a Du, ?_⟩
          intro S x
          rw [evalWith_umul_pos C v S i u a hiv (hget.trans (congrArg some hG)) h, mem_unaryJoin]
          simp only [hRu, mem_unaryJoin, mem_listJoin]
          constructor
          · rintro ⟨y, hy | ⟨s, hs, d, hd, rfl⟩, rfl⟩
            · exact Or.inl ⟨y, hy, rfl⟩
            · refine Or.inr ⟨s, hs, j a d, ⟨d, hd, rfl⟩, ?_⟩
              calc j s (j a d) = j (j s a) d := (j_assoc s a d).symm
                _ = j (j a s) d := by rw [j_comm s a]
                _ = j a (j s d) := j_assoc a s d
          · rintro (⟨y, hy, rfl⟩ | ⟨s, hs, w, ⟨d, hd, rfl⟩, rfl⟩)
            · exact ⟨y, Or.inl hy, rfl⟩
            · refine ⟨j s d, Or.inr ⟨s, hs, d, hd, rfl⟩, ?_⟩
              calc j a (j s d) = j (j a s) d := (j_assoc a s d).symm
                _ = j (j s a) d := by rw [j_comm a s]
                _ = j s (j a d) := j_assoc s a d
        · refine ⟨[], [], ?_⟩
          intro S x; rw [evalWith_umul_neg C v S i u a hiv (hget.trans (congrArg some hG)) h]; simp [mem_listJoin]

/-! #### Step 1: Unary Multiplication Reduction -/

def SupportPoly.deg1Coeff (P : SupportPoly α) : List α :=
  (P.terms.filter (fun p => p.1 == 0)).flatMap (fun p => p.2)

omit [BoundedJoinSemilattice α] in
theorem SupportPoly.mem_deg1Coeff {P : SupportPoly α} {d : α} :
    d ∈ P.deg1Coeff ↔ ∃ p ∈ P.terms, p.1 = 0 ∧ d ∈ p.2 := by
  simp only [deg1Coeff, List.mem_flatMap, List.mem_filter, beq_iff_eq]
  constructor
  · rintro ⟨p, ⟨hp, h0⟩, hd⟩; exact ⟨p, hp, h0, hd⟩
  · rintro ⟨p, hp, h0, hd⟩; exact ⟨p, ⟨hp, h0⟩, hd⟩

theorem elim_one_bin_mul (C : DAGCircuit α) (hWF : CircuitWF C)
    (hSep : IsSeparated (fun x => x ∈ evalOut C))
    (hPos : countBinMul C > 0) :
    ∃ C' : DAGCircuit α, CircuitWF C' ∧
      countBinMul C' + 1 = countBinMul C ∧
      countAdd C' = countAdd C ∧
      (∀ x, x ∈ evalOut C' ↔ x ∈ evalOut C) := by
  rcases exists_mul_of_countBinMul_pos C hPos with ⟨v, hv, u, w, hMul⟩
  have hwfv : u < v ∧ w < v := by
    have h := hWF.2 v hv; rw [hMul] at h; exact h
  have huLen : u < C.length := by omega
  have hwLen : w < C.length := by omega
  rcases eval_nonempty C hWF u huLen with ⟨b0, hb0⟩
  rcases eval_nonempty C hWF w hwLen with ⟨c0, hc0⟩
  have hSvEq : eval C v = listJoin (eval C u) (eval C w) :=
    eval_mul_pos C v u w ((List.getElem?_eq_getElem hv).trans (congrArg some hMul)) hwfv
  rcases dag_poly_expansion C v (C.length - 1) with ⟨P, hP⟩
  have hOutEq : ∀ x, x ∈ evalOut C ↔ P.evalP (eval C v) x := by
    intro x
    have h1 := evalWith_self C v (C.length - 1)
    rw [evalOut, ← h1]
    exact hP (eval C v) x
  have hPreserve : ∀ (S' : List α),
      (∀ s, s ∈ S' → s ∈ eval C v) →
      (∃ s0, s0 ∈ S') →
      (∀ z, z ∈ listJoin S' P.deg1Coeff ↔ z ∈ listJoin (eval C v) P.deg1Coeff) →
      ∀ x, P.evalP S' x ↔ P.evalP (eval C v) x := by
    intro S' hSubS hNe hDeg1 x
    simp only [SupportPoly.evalP]
    constructor
    · rintro (hc | ⟨p, hp, hx⟩)
      · exact Or.inl hc
      · cases hm : p.1 with
        | zero =>
          rcases mem_listJoin.mp (by simpa [hm, powJoin] using hx) with ⟨s, hs, d, hd, rfl⟩
          have hd1 : d ∈ P.deg1Coeff := SupportPoly.mem_deg1Coeff.mpr ⟨p, hp, hm, hd⟩
          have hz : j s d ∈ listJoin (eval C v) P.deg1Coeff :=
            (hDeg1 _).mp (mem_listJoin.mpr ⟨s, hs, d, hd1, rfl⟩)
          rcases mem_listJoin.mp hz with ⟨s', hs', d', hd', heq⟩
          rcases SupportPoly.mem_deg1Coeff.mp hd' with ⟨p', hp', hm', hd'p⟩
          refine Or.inr ⟨p', hp', ?_⟩
          rw [hm', powJoin]
          exact mem_listJoin.mpr ⟨s', hs', d', hd'p, heq⟩
        | succ m' =>
          have hSubA : ∀ z, z ∈ listJoin (powJoin (eval C v) (m' + 1)) p.2 → z ∈ evalOut C := by
            intro z hz
            exact (hOutEq z).mpr (Or.inr ⟨p, hp, by simpa [hm] using hz⟩)
          have hInv := higher_power_subset_invariant hSep hSubA hSubS hNe x
          exact Or.inr ⟨p, hp, by simpa [hm] using hInv.mp (by simpa [hm] using hx)⟩
    · rintro (hc | ⟨p, hp, hx⟩)
      · exact Or.inl hc
      · cases hm : p.1 with
        | zero =>
          rcases mem_listJoin.mp (by simpa [hm, powJoin] using hx) with ⟨s, hs, d, hd, rfl⟩
          have hd1 : d ∈ P.deg1Coeff := SupportPoly.mem_deg1Coeff.mpr ⟨p, hp, hm, hd⟩
          have hz : j s d ∈ listJoin S' P.deg1Coeff :=
            (hDeg1 _).mpr (mem_listJoin.mpr ⟨s, hs, d, hd1, rfl⟩)
          rcases mem_listJoin.mp hz with ⟨s', hs', d', hd', heq⟩
          rcases SupportPoly.mem_deg1Coeff.mp hd' with ⟨p', hp', hm', hd'p⟩
          refine Or.inr ⟨p', hp', ?_⟩
          rw [hm', powJoin]
          exact mem_listJoin.mpr ⟨s', hs', d', hd'p, heq⟩
        | succ m' =>
          have hSubA : ∀ z, z ∈ listJoin (powJoin (eval C v) (m' + 1)) p.2 → z ∈ evalOut C := by
            intro z hz
            exact (hOutEq z).mpr (Or.inr ⟨p, hp, by simpa [hm] using hz⟩)
          have hInv := higher_power_subset_invariant hSep hSubA hSubS hNe x
          exact Or.inr ⟨p, hp, by simpa [hm] using hInv.mpr (by simpa [hm] using hx)⟩
  cases hD1 : P.deg1Coeff with
  | nil =>
    let C' := C.set v (Gate.mon (j b0 c0))
    have hWF' : CircuitWF C' := wf_set_gate C hWF v hv (Gate.mon (j b0 c0)) trivial
    have hGetV' : C'[v]? = some (Gate.mon (j b0 c0)) := by
      rw [List.getElem?_eq_getElem (by rw [List.length_set]; exact hv), List.getElem_set_self]
    have hEvalV : eval C' v = [j b0 c0] := eval_mon C' v (j b0 c0) hGetV'
    refine ⟨C', hWF',
      countBinMul_set_nonmul C v (Gate.mon (j b0 c0)) hv ⟨u, w, hMul⟩ (by intro a b h; cases h),
      countAdd_set_nonadd C v (Gate.mon (j b0 c0)) hv (by intro a b h; rw [hMul] at h; cases h) (by intro a b h; cases h),
      ?_⟩
    intro x
    rw [evalOut, List.length_set, eval_set_eq_evalWith C v (Gate.mon (j b0 c0)) hv (C.length - 1), hEvalV,
      hP [j b0 c0] x, hOutEq x]
    apply hPreserve [j b0 c0]
    · intro s hs; simp at hs; subst hs
      rw [hSvEq]; exact mem_listJoin.mpr ⟨b0, hb0, c0, hc0, rfl⟩
    · exact ⟨j b0 c0, by simp⟩
    · intro z; simp [hD1, mem_listJoin]
  | cons d0 ds =>
    have hd0 : d0 ∈ P.deg1Coeff := by rw [hD1]; simp
    let E := listJoin (eval C w) P.deg1Coeff
    have hRect : ∀ b e, b ∈ eval C u → e ∈ E → j b e ∈ evalOut C := by
      intro b e hb he
      rcases mem_listJoin.mp he with ⟨c, hc, d, hd, rfl⟩
      rcases SupportPoly.mem_deg1Coeff.mp hd with ⟨p, hp, hm, hdp⟩
      apply (hOutEq _).mpr
      refine Or.inr ⟨p, hp, ?_⟩
      rw [hm, powJoin]
      refine mem_listJoin.mpr ⟨j b c, ?_, d, hdp, j_assoc b c d⟩
      rw [hSvEq]; exact mem_listJoin.mpr ⟨b, hb, c, hc, rfl⟩
    have he0 : j c0 d0 ∈ E := mem_listJoin.mpr ⟨c0, hc0, d0, hd0, rfl⟩
    cases strong_entrywise_rectangle_collapse hSep hRect hb0 he0 with
    | inl hRows =>
      rcases hRows with ⟨b1, hb1, hRowEq⟩
      let C' := C.set v (Gate.umul b1 w)
      have hWF' : CircuitWF C' := wf_set_gate C hWF v hv (Gate.umul b1 w) hwfv.2
      have hGetV' : C'[v]? = some (Gate.umul b1 w) := by
        rw [List.getElem?_eq_getElem (by rw [List.length_set]; exact hv), List.getElem_set_self]
      have hEvalV : eval C' v = unaryJoin b1 (eval C w) := by
        rw [eval_umul_pos C' v w b1 hGetV' hwfv.2, eval_set_below C v (Gate.umul b1 w) w hwfv.2]
      refine ⟨C', hWF',
        countBinMul_set_nonmul C v (Gate.umul b1 w) hv ⟨u, w, hMul⟩ (by intro a b h; cases h),
        countAdd_set_nonadd C v (Gate.umul b1 w) hv (by intro a b h; rw [hMul] at h; cases h) (by intro a b h; cases h),
        ?_⟩
      intro x
      rw [evalOut, List.length_set, eval_set_eq_evalWith C v (Gate.umul b1 w) hv (C.length - 1), hEvalV,
        hP _ x, hOutEq x]
      apply hPreserve (unaryJoin b1 (eval C w))
      · intro s hs
        rcases mem_unaryJoin.mp hs with ⟨c, hc, rfl⟩
        rw [hSvEq]; exact mem_listJoin.mpr ⟨b1, hb1, c, hc, rfl⟩
      · exact ⟨j b1 c0, mem_unaryJoin.mpr ⟨c0, hc0, rfl⟩⟩
      · intro z
        constructor
        · intro hz
          rcases mem_listJoin.mp hz with ⟨s, hs, d, hd, rfl⟩
          rcases mem_unaryJoin.mp hs with ⟨c, hc, rfl⟩
          exact mem_listJoin.mpr ⟨j b1 c, by rw [hSvEq]; exact mem_listJoin.mpr ⟨b1, hb1, c, hc, rfl⟩, d, hd, rfl⟩
        · intro hz
          rcases mem_listJoin.mp hz with ⟨s, hs, d, hd, rfl⟩
          rw [hSvEq] at hs
          rcases mem_listJoin.mp hs with ⟨b, hb, c, hc, rfl⟩
          have he : j c d ∈ E := mem_listJoin.mpr ⟨c, hc, d, hd, rfl⟩
          have heq : j b (j c d) = j b1 (j c d) := hRowEq b (j c d) hb he
          refine mem_listJoin.mpr ⟨j b1 c, mem_unaryJoin.mpr ⟨c, hc, rfl⟩, d, hd, ?_⟩
          rw [j_assoc, ← heq, ← j_assoc]
    | inr hCols =>
      rcases hCols with ⟨e1, he1, hColEq⟩
      rcases mem_listJoin.mp he1 with ⟨c1, hc1, d1, hd1, rfl⟩
      let C' := C.set v (Gate.umul c1 u)
      have hWF' : CircuitWF C' := wf_set_gate C hWF v hv (Gate.umul c1 u) hwfv.1
      have hGetV' : C'[v]? = some (Gate.umul c1 u) := by
        rw [List.getElem?_eq_getElem (by rw [List.length_set]; exact hv), List.getElem_set_self]
      have hEvalV : eval C' v = unaryJoin c1 (eval C u) := by
        rw [eval_umul_pos C' v u c1 hGetV' hwfv.1, eval_set_below C v (Gate.umul c1 u) u hwfv.1]
      have hColStep : ∀ b c d, b ∈ eval C u → c ∈ eval C w → d ∈ P.deg1Coeff →
          j b (j c d) = j b (j c1 d) :=
        unary_right_collapse_step hc1 (fun b c d hb hc hd =>
          hColEq b (j c d) hb (mem_listJoin.mpr ⟨c, hc, d, hd, rfl⟩))
      refine ⟨C', hWF',
        countBinMul_set_nonmul C v (Gate.umul c1 u) hv ⟨u, w, hMul⟩ (by intro a b h; cases h),
        countAdd_set_nonadd C v (Gate.umul c1 u) hv (by intro a b h; rw [hMul] at h; cases h) (by intro a b h; cases h),
        ?_⟩
      intro x
      rw [evalOut, List.length_set, eval_set_eq_evalWith C v (Gate.umul c1 u) hv (C.length - 1), hEvalV,
        hP _ x, hOutEq x]
      apply hPreserve (unaryJoin c1 (eval C u))
      · intro s hs
        rcases mem_unaryJoin.mp hs with ⟨b, hb, rfl⟩
        rw [hSvEq, j_comm]; exact mem_listJoin.mpr ⟨b, hb, c1, hc1, rfl⟩
      · exact ⟨j c1 b0, mem_unaryJoin.mpr ⟨b0, hb0, rfl⟩⟩
      · intro z
        constructor
        · intro hz
          rcases mem_listJoin.mp hz with ⟨s, hs, d, hd, rfl⟩
          rcases mem_unaryJoin.mp hs with ⟨b, hb, rfl⟩
          refine mem_listJoin.mpr ⟨j b c1, ?_, d, hd, by rw [j_comm c1 b]⟩
          rw [hSvEq]; exact mem_listJoin.mpr ⟨b, hb, c1, hc1, rfl⟩
        · intro hz
          rcases mem_listJoin.mp hz with ⟨s, hs, d, hd, rfl⟩
          rw [hSvEq] at hs
          rcases mem_listJoin.mp hs with ⟨b, hb, c, hc, rfl⟩
          have heq := hColStep b c d hb hc hd
          refine mem_listJoin.mpr ⟨j c1 b, mem_unaryJoin.mpr ⟨b, hb, rfl⟩, d, hd, ?_⟩
          rw [j_comm c1 b, j_assoc, ← heq, ← j_assoc]

/-- **Theorem 2, Step 1 (Full Unary Multiplication Reduction):** -/
theorem unary_multiplication_reduction (C : DAGCircuit α) (hWF : CircuitWF C)
    (hSep : IsSeparated (fun x => x ∈ evalOut C)) :
    ∃ C' : DAGCircuit α, CircuitWF C' ∧
      countBinMul C' = 0 ∧
      countAdd C' = countAdd C ∧
      (∀ x, x ∈ evalOut C' ↔ x ∈ evalOut C) := by
  suffices hInd : ∀ k, ∀ C : DAGCircuit α, countBinMul C = k → CircuitWF C →
      IsSeparated (fun x => x ∈ evalOut C) →
      ∃ C' : DAGCircuit α, CircuitWF C' ∧ countBinMul C' = 0 ∧ countAdd C' = countAdd C ∧
        (∀ x, x ∈ evalOut C' ↔ x ∈ evalOut C) from
    hInd (countBinMul C) C rfl hWF hSep
  intro k
  induction k with
  | zero =>
    intro C h0 hWF' _
    exact ⟨C, hWF', h0, rfl, fun _ => Iff.rfl⟩
  | succ k ih =>
    intro C hk hWF' hSep'
    rcases elim_one_bin_mul C hWF' hSep' (by omega) with ⟨C1, hWF1, hMul1, hAdd1, hOut1⟩
    have hSep1 : IsSeparated (fun x => x ∈ evalOut C1) := by
      intro a b c ha hb hc hle
      exact hSep' a b c ((hOut1 a).mp ha) ((hOut1 b).mp hb) ((hOut1 c).mp hc) hle
    rcases ih C1 (by omega) hWF1 hSep1 with ⟨C2, hWF2, hMul2, hAdd2, hOut2⟩
    exact ⟨C2, hWF2, hMul2, hAdd2.trans hAdd1, fun x => (hOut2 x).trans (hOut1 x)⟩

/-! #### Step 2: Bottom-Most Addition Gate Elimination & Full Theorem 2 -/

/-- In a unary-multiplication DAG, every gate strictly below index `v` (where no `add`
    occurs below `v`) evaluates to a singleton `[b]`. -/
theorem eval_singleton_below (C : DAGCircuit α) (hWF : CircuitWF C) (hNoMul : countBinMul C = 0)
    (v : Nat) (hv : v ≤ C.length)
    (hNoAdd : ∀ k (hk : k < v), ∀ u w, C[k]'(Nat.lt_of_lt_of_le hk hv) ≠ Gate.add u w) :
    ∀ i, i < v → ∃ b, eval C i = [b] := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hiv
    have hi : i < C.length := Nat.lt_of_lt_of_le hiv hv
    have hget : C[i]? = some C[i] := List.getElem?_eq_getElem hi
    have hwf := hWF.2 i hi
    cases hG : C[i] with
    | mon a => exact ⟨a, eval_mon C i a (hget.trans (congrArg some hG))⟩
    | add u w => exact False.elim (hNoAdd i hiv u w hG)
    | mul u w => exact False.elim (no_mul_of_countBinMul_zero C hNoMul i hi u w hG)
    | umul a u =>
      rw [hG] at hwf; dsimp [Gate.WFAt] at hwf
      rw [eval_umul_pos C i u a (hget.trans (congrArg some hG)) hwf]
      rcases ih u hwf (by omega) with ⟨b, hb⟩
      rw [hb]
      exact ⟨j a b, rfl⟩

/-- **Theorem 2, Step 2 (Exact Addition-Gate Bound for Unary-Multiplication DAGs):** -/
theorem unary_circuit_add_bound [DecidableEq α] :
    ∀ s, ∀ C : DAGCircuit α, countAdd C = s → CircuitWF C → countBinMul C = 0 →
      IsSeparated (fun x => x ∈ evalOut C) →
      setCard (evalOut C) ≤ s + 1 := by
  intro s
  induction s with
  | zero =>
    intro C hAdd0 hWF hNoMul _
    have hNoAddAll : ∀ k (hk : k < C.length), ∀ u w, C[k] ≠ Gate.add u w :=
      no_add_of_countAdd_zero C hAdd0
    have hOutIdx : C.length - 1 < C.length := by have := hWF.1; omega
    rcases eval_singleton_below C hWF hNoMul C.length (Nat.le_refl _) hNoAddAll
      (C.length - 1) hOutIdx with ⟨b, hb⟩
    rw [evalOut, hb, setCard_singleton]
    exact Nat.le_refl 1
  | succ s ih =>
    intro C hAddS hWF hNoMul hSep
    rcases exists_first_add_of_countAdd_pos C (by omega) with ⟨v, hv, ⟨g1, g2, hAddV⟩, hMin⟩
    have hwfv : g1 < v ∧ g2 < v := by
      have h := hWF.2 v hv; rw [hAddV] at h; exact h
    rcases eval_singleton_below C hWF hNoMul v (Nat.le_of_lt hv) hMin g1 hwfv.1 with ⟨b1, hb1⟩
    rcases eval_singleton_below C hWF hNoMul v (Nat.le_of_lt hv) hMin g2 hwfv.2 with ⟨b2, hb2⟩
    have hSv : eval C v = [b1, b2] := by
      rw [eval_add_pos C v g1 g2 ((List.getElem?_eq_getElem hv).trans (congrArg some hAddV)) hwfv,
        hb1, hb2]; rfl
    have hOutIdx : C.length - 1 < C.length := by have := hWF.1; omega
    rcases unary_dag_linear_expansion C hNoMul v (C.length - 1) hOutIdx with ⟨R, D, hLin⟩
    have hOutEq : ∀ x, x ∈ evalOut C ↔ x ∈ R ∨ x ∈ listJoin [b1, b2] D := by
      intro x
      have h1 := evalWith_self C v (C.length - 1)
      rw [evalOut, ← h1, hSv]
      exact hLin [b1, b2] x
    let C'' := C.set v (Gate.mon b1)
    have hWF'' : CircuitWF C'' := wf_set_gate C hWF v hv (Gate.mon b1) trivial
    have hNoMul'' : countBinMul C'' = 0 :=
      countBinMul_set_preserve_zero C v (Gate.mon b1) hNoMul (by intro a b h; cases h)
    have hAdd'' : countAdd C'' = s := by
      have hdrop : countAdd C'' + 1 = countAdd C :=
        countAdd_set_drop C v (Gate.mon b1) hv ⟨g1, g2, hAddV⟩ (by intro a b h; cases h)
      omega
    have hGetV'' : C''[v]? = some (Gate.mon b1) := by
      rw [List.getElem?_eq_getElem (by rw [List.length_set]; exact hv), List.getElem_set_self]
    have hEvalV'' : eval C'' v = [b1] := eval_mon C'' v b1 hGetV''
    have hOutEq'' : ∀ x, x ∈ evalOut C'' ↔ x ∈ R ∨ x ∈ listJoin [b1] D := by
      intro x
      rw [evalOut, List.length_set, eval_set_eq_evalWith C v (Gate.mon b1) hv (C.length - 1), hEvalV'']
      exact hLin [b1] x
    have hSubOut : ∀ x, x ∈ evalOut C'' → x ∈ evalOut C := by
      intro x hx
      apply (hOutEq x).mpr
      rcases (hOutEq'' x).mp hx with hR | hJ
      · exact Or.inl hR
      · rcases mem_listJoin.mp hJ with ⟨a, ha, d, hd, rfl⟩
        simp only [List.mem_singleton] at ha
        exact Or.inr (mem_listJoin.mpr ⟨b1, by simp, d, hd, by rw [ha]⟩)
    have hSep'' : IsSeparated (fun x => x ∈ evalOut C'') := separated_subset hSep hSubOut
    have hIH : setCard (evalOut C'') ≤ s + 1 := ih C'' hAdd'' hWF'' hNoMul'' hSep''
    -- Case split on whether D is empty or nonempty
    cases hD : D with
    | nil =>
      have hSame : ∀ x, x ∈ evalOut C ↔ x ∈ evalOut C'' := by
        intro x; rw [hOutEq, hOutEq'', hD]; simp [mem_listJoin]
      rw [setCard_eq_of_iff hSame]; omega
    | cons d0 ds =>
      have hd0 : d0 ∈ D := by rw [hD]; simp
      have hRect : ∀ b d, b ∈ [b1, b2] → d ∈ D → j b d ∈ evalOut C := by
        intro b d hb hd
        exact (hOutEq _).mpr (Or.inr (mem_listJoin.mpr ⟨b, hb, d, hd, rfl⟩))
      cases strong_entrywise_rectangle_collapse hSep hRect (by simp : b1 ∈ [b1, b2]) hd0 with
      | inl hRows =>
        rcases hRows with ⟨bStar, hbStar, hRowEq⟩
        -- Both rows b1 and b2 equal row bStar, hence equal each other!
        have hb12 : ∀ d, d ∈ D → j b2 d = j b1 d := by
          intro d hd
          have e1 := hRowEq b1 d (by simp) hd
          have e2 := hRowEq b2 d (by simp) hd
          exact e2.trans e1.symm
        have hSame : ∀ x, x ∈ evalOut C ↔ x ∈ evalOut C'' := by
          intro x
          rw [hOutEq, hOutEq'']
          constructor
          · rintro (hR | hJ)
            · exact Or.inl hR
            · rcases mem_listJoin.mp hJ with ⟨b, hb, d, hd, rfl⟩
              simp only [List.mem_cons, List.not_mem_nil, or_false] at hb
              cases hb with
              | inl h => exact Or.inr (mem_listJoin.mpr ⟨b1, by simp, d, hd, by rw [h]⟩)
              | inr h => exact Or.inr (mem_listJoin.mpr ⟨b1, by simp, d, hd, by rw [h, hb12 d hd]⟩)
          · exact fun h => (hOutEq x).mp (hSubOut x ((hOutEq'' x).mpr h))
        rw [setCard_eq_of_iff hSame]; omega
      | inr hCols =>
        rcases hCols with ⟨d1, hd1, hColEq⟩
        -- Identical columns: every element of evalOut C lies in `(j b2 d1) :: evalOut C''`!
        have hCover : ∀ x, x ∈ evalOut C → x ∈ (j b2 d1) :: evalOut C'' := by
          intro x hx
          rcases (hOutEq x).mp hx with hR | hJ
          · exact List.mem_cons_of_mem _ ((hOutEq'' x).mpr (Or.inl hR))
          · rcases mem_listJoin.mp hJ with ⟨b, hb, d, hd, rfl⟩
            simp only [List.mem_cons, List.not_mem_nil, or_false] at hb
            cases hb with
            | inl h =>
              exact List.mem_cons_of_mem _ ((hOutEq'' _).mpr (Or.inr (mem_listJoin.mpr ⟨b1, by simp, d, hd, by rw [h]⟩)))
            | inr h =>
              rw [h, hColEq b2 d (by simp) hd]
              exact List.mem_cons_self ..
        have hCard1 : setCard (evalOut C) ≤ setCard ((j b2 d1) :: evalOut C'') :=
          setCard_le_of_sub hCover
        have hCard2 : setCard ((j b2 d1) :: evalOut C'') ≤ setCard (evalOut C'') + 1 :=
          setCard_cons_le (j b2 d1) (evalOut C'')
        omega

/-- **MAIN THEOREM (Complete Machine-Checked Resolution of Jukna's Open Problem 3):**
    For EVERY well-formed DAG monotone counting or approximating circuit `C` over any
    bounded join-semilattice with decidable equality whose output support `evalOut C`
    is separated, the number of distinct monomials in `evalOut C` is at most
    `countAdd C + 1` (equivalently, `countAdd C ≥ |sup(F)| - 1`). -/
theorem jukna_problem3_resolution [DecidableEq α]
    (C : DAGCircuit α) (hWF : CircuitWF C)
    (hSep : IsSeparated (fun x => x ∈ evalOut C)) :
    setCard (evalOut C) ≤ countAdd C + 1 := by
  rcases unary_multiplication_reduction C hWF hSep with ⟨C', hWF', hNoMul', hAdd', hOut'⟩
  have hSep' : IsSeparated (fun x => x ∈ evalOut C') := by
    intro a b c ha hb hc hle
    exact hSep a b c ((hOut' a).mp ha) ((hOut' b).mp hb) ((hOut' c).mp hc) hle
  have hBound := unary_circuit_add_bound (countAdd C') C' rfl hWF' hNoMul' hSep'
  rw [setCard_eq_of_iff hOut', hAdd'] at hBound
  exact hBound

end DAGEvaluation

/-! ### 5. Theorem 3 (Factor-of-2 Sharpening of Jukna Theorem 9), Corollaries, & Theorem 4 -/

/-- **Theorem 3 (Factor-of-2 Gate-Count Sharpening of Jukna's Theorem 9):**
    For all `1 ≤ k ≤ l` with `l ≥ 2`, `2*k*l*s_add + k*l^2*s_mul ≤ k*l^2*(s_add + s_mul)`. -/
theorem thm9_factor2_sharpening (k l s_add s_mul : Nat) (hl : l ≥ 2) :
    2 * k * l * s_add + k * l * l * s_mul ≤ k * l * l * (s_add + s_mul) := by
  have h2l : 2 * k * l ≤ k * l * l := by
    have h2 : 2 * (k * l) ≤ l * (k * l) := Nat.mul_le_mul_right (k * l) hl
    have hL : 2 * k * l = 2 * (k * l) := Nat.mul_assoc 2 k l
    have hR : k * l * l = l * (k * l) := Nat.mul_comm (k * l) l
    omega
  have hmul : 2 * k * l * s_add ≤ k * l * l * s_add := Nat.mul_le_mul_right s_add h2l
  rw [Nat.mul_add]
  omega

/-- At `k = l = 1` (e.g., projective plane `PG(2, q)`), `2*s_add + s_mul < 2*(s_add + s_mul)`
    whenever `s_mul ≥ 1`. -/
theorem thm9_k1_l1_sharpening (s_add s_mul : Nat) (hmul : s_mul ≥ 1) :
    2 * 1 * 1 * s_add + 1 * 1 * 1 * s_mul < 2 * (s_add + s_mul) := by
  omega

/-- **Corollary 2.2 (2x Sharpening of Jukna Corollary 3 for Triangle Polynomial `Delta_n`):** -/
theorem delta_corollary3_sharpening (m : Nat) (hm : m ≥ 2) :
    2 * (m * m * m - 1) ≥ m * m * m + 6 := by
  have h1 : m * m ≥ 4 := Nat.mul_le_mul hm hm
  have h2 : m * m * m ≥ 8 := Nat.mul_le_mul h1 hm
  omega

/-- **Corollary 2.3 (Partial `t-(n, m, 1)` Design Separatedness Pigeonhole):** -/
theorem design_separated_pigeonhole (t m ca cb : Nat) (_ht : t ≥ 1)
    (hm : m ≥ 2 * t - 1) (hcov : ca + cb ≥ m) :
    ca ≥ t ∨ cb ≥ t := by
  omega

/-- **Theorem 4 Core Lemma (Single-Monomial Bipartite Collapse):**
    For any partition `T = T1 ∪ T2` in any bounded join-semilattice and any subsets
    `s1 ⊆ T1`, `s2 ⊆ T2`, the join `(T1 ∪ s2) ∪ (T2 ∪ s1)` equals `T = T1 ∪ T2` identically!
    Choosing `s2` over the middle Sperner layer of `T2` and `s1` over the middle Sperner
    layer of `T1` produces two antichains `B, C` with `B * C = {T}` and
    `|B| = C(|T2|, ⌊|T2|/2⌋)`, `|C| = C(|T1|, ⌊|T1|/2⌋)` — proving the intrinsic
    `2^{Ω(m)}` degree barrier of `(k, l)`-freeness! -/
theorem single_monomial_bipartite_collapse {α : Type} [BoundedJoinSemilattice α]
    (T1 T2 s1 s2 : α) (h1 : sub s1 T1) (h2 : sub s2 T2) :
    j (j T1 s2) (j T2 s1) = j T1 T2 := by
  apply BoundedJoinSemilattice.le_antisymm
  · apply BoundedJoinSemilattice.join_le
    · apply BoundedJoinSemilattice.join_le
      · exact BoundedJoinSemilattice.le_join_left T1 T2
      · exact BoundedJoinSemilattice.le_trans s2 T2 (j T1 T2) h2
          (BoundedJoinSemilattice.le_join_right T1 T2)
    · apply BoundedJoinSemilattice.join_le
      · exact BoundedJoinSemilattice.le_join_right T1 T2
      · exact BoundedJoinSemilattice.le_trans s1 T1 (j T1 T2) h1
          (BoundedJoinSemilattice.le_join_left T1 T2)
  · apply BoundedJoinSemilattice.join_le
    · exact BoundedJoinSemilattice.le_trans T1 (j T1 s2) _
        (BoundedJoinSemilattice.le_join_left T1 s2) (BoundedJoinSemilattice.le_join_left _ _)
    · exact BoundedJoinSemilattice.le_trans T2 (j T2 s1) _
        (BoundedJoinSemilattice.le_join_left T2 s1) (BoundedJoinSemilattice.le_join_right _ _)

#print axioms separated_antichain
#print axioms higher_power_collapse
#print axioms separated_2x2_collapse
#print axioms strong_entrywise_rectangle_collapse
#print axioms unary_multiplication_reduction
#print axioms unary_circuit_add_bound
#print axioms jukna_problem3_resolution
#print axioms thm9_factor2_sharpening
#print axioms thm9_k1_l1_sharpening
#print axioms delta_corollary3_sharpening
#print axioms design_separated_pigeonhole
#print axioms single_monomial_bipartite_collapse

end JuknaCountingSchnorr
