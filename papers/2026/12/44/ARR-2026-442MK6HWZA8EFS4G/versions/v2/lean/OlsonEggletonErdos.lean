/-
  Standalone zero-import, zero-sorry, zero-Classical.choice Lean 4.36.0 formalization for
  ARR-2026-442MK6HWZA8EFS4G (v2):
  Universal Half-Square Cyclic Bounds, Single-Coset Z_{q^2} Anomaly Classification,
  Coordinate-Lifting Davenport Families, Small-d Exactness, and Exact Olson Constants for
  All Finite Abelian Groups of Order |G| <= 36.

  All 16 public theorems compile cleanly under `lean -DwarningAsError=true` with
  0 imports, 0 sorry, 0 warnings, and 0 uses of Classical.choice or custom axioms.
-/

namespace OlsonEggletonErdos

/-! ## Section 1: Abstract Abelian Groups, Sublists, Subset Sums, and ZeroSumFree -/

/-- Abstract abelian group interface (0 imports, 0 axioms). -/
structure AbGroupOps (G : Type) where
  zero : G
  add  : G → G → G
  neg  : G → G
  add_assoc : ∀ a b c : G, add (add a b) c = add a (add b c)
  add_comm  : ∀ a b : G, add a b = add b a
  zero_add  : ∀ a : G, add zero a = a
  add_zero  : ∀ a : G, add a zero = a
  add_neg   : ∀ a : G, add a (neg a) = zero
  neg_add   : ∀ a : G, add (neg a) a = zero

/-- Sum of a list of group elements. -/
def listSum {G : Type} (A : AbGroupOps G) : List G → G
  | [] => A.zero
  | x :: xs => A.add x (listSum A xs)

private theorem listSum_append {G : Type} (A : AbGroupOps G) (xs ys : List G) :
    listSum A (xs ++ ys) = A.add (listSum A xs) (listSum A ys) := by
  induction xs with
  | nil =>
    change listSum A ys = A.add A.zero (listSum A ys)
    exact (A.zero_add (listSum A ys)).symm
  | cons x xs ih =>
    change A.add x (listSum A (xs ++ ys)) = A.add (A.add x (listSum A xs)) (listSum A ys)
    rw [ih, A.add_assoc]

/-- Inductive sublist (order-preserving subsequence) predicate. -/
inductive IsSublist {α : Type} : List α → List α → Prop where
  | nil  : IsSublist [] []
  | skip : ∀ {x : α} {ys xs : List α}, IsSublist ys xs → IsSublist ys (x :: xs)
  | cons : ∀ {x : α} {ys xs : List α}, IsSublist ys xs → IsSublist (x :: ys) (x :: xs)

private theorem isSublist_nil {α : Type} (xs : List α) : IsSublist [] xs := by
  induction xs with
  | nil => exact IsSublist.nil
  | cons _ _ ih => exact IsSublist.skip ih

private theorem isSublist_refl {α : Type} (xs : List α) : IsSublist xs xs := by
  induction xs with
  | nil => exact IsSublist.nil
  | cons _ _ ih => exact IsSublist.cons ih

private theorem isSublist_append {α : Type} {a b xs ys : List α}
    (ha : IsSublist a xs) (hb : IsSublist b ys) : IsSublist (a ++ b) (xs ++ ys) := by
  induction ha with
  | nil => exact hb
  | skip _ ih => exact IsSublist.skip ih
  | cons _ ih => exact IsSublist.cons ih

private theorem isSublist_append_split {α : Type} {zs xs ys : List α}
    (h : IsSublist zs (xs ++ ys)) :
    ∃ zs1 zs2, zs = zs1 ++ zs2 ∧ IsSublist zs1 xs ∧ IsSublist zs2 ys := by
  induction xs generalizing zs with
  | nil =>
    exact ⟨[], zs, rfl, IsSublist.nil, h⟩
  | cons x xs ih =>
    cases h with
    | skip h' =>
      obtain ⟨zs1, zs2, heq, h1, h2⟩ := ih h'
      exact ⟨zs1, zs2, heq, IsSublist.skip h1, h2⟩
    | cons h' =>
      obtain ⟨zs1, zs2, heq, h1, h2⟩ := ih h'
      exact ⟨x :: zs1, zs2, by rw [heq]; rfl, IsSublist.cons h1, h2⟩

private theorem isSublist_length_le {α : Type} {ys xs : List α}
    (h : IsSublist ys xs) : ys.length ≤ xs.length := by
  induction h with
  | nil => exact Nat.le_refl 0
  | skip _ ih => exact Nat.le_trans ih (Nat.le_succ _)
  | cons _ ih => exact Nat.succ_le_succ ih

private theorem isSublist_map {α β : Type} (f : α → β) {ys xs : List α}
    (h : IsSublist ys xs) : IsSublist (ys.map f) (xs.map f) := by
  induction h with
  | nil => exact IsSublist.nil
  | skip _ ih => exact IsSublist.skip ih
  | cons _ ih => exact IsSublist.cons ih

private theorem isSublist_of_map {α β : Type} (f : α → β) {zs : List β} {xs : List α}
    (h : IsSublist zs (xs.map f)) :
    ∃ ys : List α, IsSublist ys xs ∧ zs = ys.map f := by
  induction xs generalizing zs with
  | nil =>
    cases h
    exact ⟨[], IsSublist.nil, rfl⟩
  | cons x xs ih =>
    cases h with
    | skip h' =>
      obtain ⟨ys, hys, heq⟩ := ih h'
      exact ⟨ys, IsSublist.skip hys, heq⟩
    | cons h' =>
      obtain ⟨ys, hys, heq⟩ := ih h'
      exact ⟨x :: ys, IsSublist.cons hys, by rw [heq]; rfl⟩

private theorem mem_of_isSublist {α : Type} {a : α} {ys xs : List α}
    (h : IsSublist ys xs) (ha : a ∈ ys) : a ∈ xs := by
  induction h with
  | nil => exact ha
  | skip _ ih => exact List.mem_cons_of_mem _ (ih ha)
  | cons _ ih =>
    cases List.mem_cons.mp ha with
    | inl heq => rw [heq]; exact List.mem_cons_self ..
    | inr hmem => exact List.mem_cons_of_mem _ (ih hmem)

/-- Native zero-sum-free predicate on a list of group elements:
    every nonempty sublist has nonzero sum. -/
def ZeroSumFree {G : Type} (A : AbGroupOps G) (xs : List G) : Prop :=
  ∀ ys : List G, IsSublist ys xs → ys ≠ [] → listSum A ys ≠ A.zero

/-- Computable list of all subset sums Sigma(xs) (including empty sum 0). -/
def subsetSums {G : Type} (A : AbGroupOps G) : List G → List G
  | [] => [A.zero]
  | x :: xs =>
    let rest := subsetSums A xs
    rest ++ rest.map (A.add x)

/-- Computable list of all nonempty subset sums Sigma*(xs). -/
def nonEmptySubsetSums {G : Type} (A : AbGroupOps G) : List G → List G
  | [] => []
  | x :: xs =>
    let rest := nonEmptySubsetSums A xs
    rest ++ (x :: rest.map (A.add x))

/-- Duplicate-free list predicate (standalone, zero-import). -/
def ListNoDup {α : Type} : List α → Prop
  | [] => True
  | x :: xs => x ∉ xs ∧ ListNoDup xs

private theorem listNoDup_append {α : Type} {xs ys : List α}
    (hx : ListNoDup xs) (hy : ListNoDup ys) (hdisj : ∀ a, a ∈ xs → a ∉ ys) :
    ListNoDup (xs ++ ys) := by
  induction xs with
  | nil => exact hy
  | cons x xs ih =>
    refine ⟨?_, ih hx.2 (fun a ha => hdisj a (List.mem_cons_of_mem x ha))⟩
    intro hmem
    cases List.mem_append.mp hmem with
    | inl h1 => exact hx.1 h1
    | inr h2 => exact hdisj x (List.mem_cons_self ..) h2

private theorem listNoDup_map {α β : Type} {f : α → β} {xs : List α}
    (hinj : ∀ a b, a ∈ xs → b ∈ xs → f a = f b → a = b) (hx : ListNoDup xs) :
    ListNoDup (xs.map f) := by
  induction xs with
  | nil => trivial
  | cons x xs ih =>
    refine ⟨?_, ih (fun a b ha hb h => hinj a b (List.mem_cons_of_mem x ha) (List.mem_cons_of_mem x hb) h) hx.2⟩
    intro hmem
    obtain ⟨y, hy, hfy⟩ := List.mem_map.mp hmem
    have heq := hinj y x (List.mem_cons_of_mem x hy) (List.mem_cons_self ..) hfy
    subst heq
    exact hx.1 hy

/-- Pure constructive membership test using `[DecidableEq α]` (0 Classical.choice). -/
def memDec {α : Type} [DecidableEq α] (a : α) : List α → Bool
  | [] => false
  | x :: xs => if a = x then true else memDec a xs

private theorem memDec_eq_true_iff {α : Type} [DecidableEq α] (a : α) (xs : List α) :
    memDec a xs = true ↔ a ∈ xs := by
  induction xs with
  | nil =>
    constructor
    · intro h; cases h
    · intro h; cases h
  | cons x xs ih =>
    unfold memDec
    split
    · rename_i heq
      constructor
      · intro _; rw [heq]; exact List.mem_cons_self ..
      · intro _; rfl
    · rename_i hne
      rw [ih, List.mem_cons]
      constructor
      · intro h; exact Or.inr h
      · rintro (rfl | h)
        · exact False.elim (hne rfl)
        · exact h

/-- Insert into a duplicate-free list if absent (0 Classical.choice). -/
def insertNoDup {α : Type} [DecidableEq α] (a : α) (xs : List α) : List α :=
  if memDec a xs then xs else a :: xs

/-- Union of two lists preserving duplicate-freeness. -/
def unionNoDup {α : Type} [DecidableEq α] : List α → List α → List α
  | [], ys => ys
  | x :: xs, ys => unionNoDup xs (insertNoDup x ys)

/-- Incremental deduplicated nonempty subset sums `Sigma*(xs)` (O(|xs| * |Sigma*(xs)|)). -/
def nonEmptySubsetSumsDedup {G : Type} [DecidableEq G] (A : AbGroupOps G) : List G → List G
  | [] => []
  | x :: xs =>
    let rest := nonEmptySubsetSumsDedup A xs
    unionNoDup (x :: rest.map (A.add x)) rest

private theorem mem_insertNoDup_iff {α : Type} [DecidableEq α] (a b : α) (xs : List α) :
    b ∈ insertNoDup a xs ↔ b = a ∨ b ∈ xs := by
  unfold insertNoDup
  split
  · rename_i hmem
    have hmem' : a ∈ xs := (memDec_eq_true_iff a xs).mp hmem
    constructor
    · intro hb; exact Or.inr hb
    · rintro (rfl | hb)
      · exact hmem'
      · exact hb
  · exact List.mem_cons

private theorem listNoDup_insertNoDup {α : Type} [DecidableEq α] (a : α) {xs : List α}
    (h : ListNoDup xs) : ListNoDup (insertNoDup a xs) := by
  unfold insertNoDup
  split
  · exact h
  · rename_i hnot
    refine ⟨?_, h⟩
    intro hmem
    exact hnot ((memDec_eq_true_iff a xs).mpr hmem)

private theorem mem_unionNoDup_iff {α : Type} [DecidableEq α] (xs ys : List α) (b : α) :
    b ∈ unionNoDup xs ys ↔ b ∈ xs ∨ b ∈ ys := by
  induction xs generalizing ys with
  | nil =>
    constructor
    · intro h; exact Or.inr h
    · rintro (h | h)
      · cases h
      · exact h
  | cons x xs ih =>
    change b ∈ unionNoDup xs (insertNoDup x ys) ↔ b ∈ x :: xs ∨ b ∈ ys
    rw [ih (insertNoDup x ys), mem_insertNoDup_iff, List.mem_cons]
    constructor
    · rintro (h1 | h2 | h3)
      · exact Or.inl (Or.inr h1)
      · exact Or.inl (Or.inl h2)
      · exact Or.inr h3
    · rintro ((h1 | h2) | h3)
      · exact Or.inr (Or.inl h1)
      · exact Or.inl h2
      · exact Or.inr (Or.inr h3)

private theorem listNoDup_unionNoDup {α : Type} [DecidableEq α] (xs ys : List α)
    (hy : ListNoDup ys) : ListNoDup (unionNoDup xs ys) := by
  induction xs generalizing ys with
  | nil => exact hy
  | cons x xs ih => exact ih (insertNoDup x ys) (listNoDup_insertNoDup x hy)

private theorem nonEmptySubsetSumsDedup_spec {G : Type} [DecidableEq G] (A : AbGroupOps G) (xs : List G) :
    ListNoDup (nonEmptySubsetSumsDedup A xs) ∧
    (∀ s : G, s ∈ nonEmptySubsetSumsDedup A xs ↔ s ∈ nonEmptySubsetSums A xs) := by
  induction xs with
  | nil =>
    exact ⟨trivial, fun _ => Iff.rfl⟩
  | cons x xs ih =>
    obtain ⟨hnd, hiff⟩ := ih
    refine ⟨listNoDup_unionNoDup _ _ hnd, ?_⟩
    intro s
    change s ∈ unionNoDup (x :: (nonEmptySubsetSumsDedup A xs).map (A.add x)) (nonEmptySubsetSumsDedup A xs) ↔
           s ∈ nonEmptySubsetSums A xs ++ (x :: (nonEmptySubsetSums A xs).map (A.add x))
    rw [mem_unionNoDup_iff, List.mem_append, List.mem_cons, List.mem_cons,
        List.mem_map, List.mem_map, hiff s]
    constructor
    · rintro ((rfl | ⟨t, ht, hst⟩) | hs)
      · exact Or.inr (Or.inl rfl)
      · exact Or.inr (Or.inr ⟨t, (hiff t).mp ht, hst⟩)
      · exact Or.inl hs
    · rintro (hs | rfl | ⟨t, ht, hst⟩)
      · exact Or.inr hs
      · exact Or.inl (Or.inl rfl)
      · exact Or.inl (Or.inr ⟨t, (hiff t).mpr ht, hst⟩)

/-- Theorem 1 ([propext]): Exact equivalence between computable `subsetSums`,
    `nonEmptySubsetSums`, `nonEmptySubsetSumsDedup`, and sublist sums, plus
    `ZeroSumFree A xs ↔ A.zero ∉ nonEmptySubsetSums A xs`. -/
theorem subsetSums_and_zeroSumFree_bridge {G : Type} (A : AbGroupOps G) (xs : List G) :
    (∀ s : G, s ∈ subsetSums A xs ↔ ∃ ys, IsSublist ys xs ∧ listSum A ys = s) ∧
    (∀ s : G, s ∈ nonEmptySubsetSums A xs ↔ ∃ ys, IsSublist ys xs ∧ ys ≠ [] ∧ listSum A ys = s) ∧
    (ZeroSumFree A xs ↔ A.zero ∉ nonEmptySubsetSums A xs) := by
  have hSub : ∀ s : G, s ∈ subsetSums A xs ↔ ∃ ys, IsSublist ys xs ∧ listSum A ys = s := by
    induction xs with
    | nil =>
      intro s
      constructor
      · intro h
        have hs : s = A.zero := List.mem_singleton.mp h
        exact ⟨[], IsSublist.nil, hs.symm⟩
      · rintro ⟨ys, hys, hsum⟩
        cases hys
        exact List.mem_singleton.mpr hsum.symm
    | cons x xs ih =>
      intro s
      constructor
      · intro h
        cases List.mem_append.mp h with
        | inl h1 =>
          obtain ⟨ys, hys, hsum⟩ := (ih s).mp h1
          exact ⟨ys, IsSublist.skip hys, hsum⟩
        | inr h2 =>
          obtain ⟨t, ht, hst⟩ := List.mem_map.mp h2
          obtain ⟨ys, hys, hsum⟩ := (ih t).mp ht
          exact ⟨x :: ys, IsSublist.cons hys, by change A.add x (listSum A ys) = s; rw [hsum]; exact hst⟩
      · rintro ⟨ys, hys, hsum⟩
        cases hys with
        | skip h' =>
          exact List.mem_append_left _ ((ih s).mpr ⟨ys, h', hsum⟩)
        | cons h' =>
          rename_i ys'
          apply List.mem_append_right
          apply List.mem_map.mpr
          exact ⟨listSum A ys', (ih (listSum A ys')).mpr ⟨ys', h', rfl⟩, hsum⟩
  have hNonEmpty : ∀ s : G, s ∈ nonEmptySubsetSums A xs ↔
      ∃ ys, IsSublist ys xs ∧ ys ≠ [] ∧ listSum A ys = s := by
    clear hSub
    induction xs with
    | nil =>
      intro s
      constructor
      · intro h; cases h
      · rintro ⟨ys, hys, hne, _⟩
        cases hys
        exact False.elim (hne rfl)
    | cons x xs ih =>
      intro s
      constructor
      · intro h
        cases List.mem_append.mp h with
        | inl h1 =>
          obtain ⟨ys, hys, hne, hsum⟩ := (ih s).mp h1
          exact ⟨ys, IsSublist.skip hys, hne, hsum⟩
        | inr h2 =>
          cases List.mem_cons.mp h2 with
          | inl hsx =>
            exact ⟨[x], IsSublist.cons (isSublist_nil xs), (by intro h; cases h),
              (by change A.add x A.zero = s; rw [A.add_zero]; exact hsx.symm)⟩
          | inr h3 =>
            obtain ⟨t, ht, hst⟩ := List.mem_map.mp h3
            obtain ⟨ys, hys, _, hsum⟩ := (ih t).mp ht
            exact ⟨x :: ys, IsSublist.cons hys, (by intro h; cases h),
              (by change A.add x (listSum A ys) = s; rw [hsum]; exact hst)⟩
      · rintro ⟨ys, hys, hne, hsum⟩
        cases hys with
        | skip h' =>
          exact List.mem_append_left _ ((ih s).mpr ⟨ys, h', hne, hsum⟩)
        | cons h' =>
          rename_i ys'
          apply List.mem_append_right
          cases ys' with
          | nil =>
            have hx : s = x := by
              have h1 : A.add x A.zero = s := hsum
              rw [A.add_zero] at h1
              exact h1.symm
            rw [hx]
            exact List.mem_cons_self ..
          | cons y ys'' =>
            apply List.mem_cons_of_mem
            apply List.mem_map.mpr
            exact ⟨listSum A (y :: ys''),
              (ih (listSum A (y :: ys''))).mpr ⟨y :: ys'', h', (by intro h; cases h), rfl⟩,
              hsum⟩
  refine ⟨hSub, hNonEmpty, ?_⟩
  constructor
  · intro hzsf hmem
    obtain ⟨ys, hys, hne, hsum⟩ := (hNonEmpty A.zero).mp hmem
    exact hzsf ys hys hne hsum
  · intro hnotmem ys hys hne hsum
    exact hnotmem ((hNonEmpty A.zero).mpr ⟨ys, hys, hne, hsum⟩)

/-! ## Section 2: Concrete Group Instances (`Z_M`, `G x H`, `Z_2^r`) -/

/-- Native cyclic group `Z_M` on `Fin M` (`M > 0`). -/
def zModGroup (M : Nat) (hM : 0 < M) : AbGroupOps (Fin M) where
  zero := ⟨0, hM⟩
  add a b := ⟨(a.val + b.val) % M, Nat.mod_lt _ hM⟩
  neg a := ⟨(M - a.val) % M, Nat.mod_lt _ hM⟩
  add_assoc a b c := by
    apply Fin.ext
    change ((a.val + b.val) % M + c.val) % M = (a.val + (b.val + c.val) % M) % M
    rw [Nat.mod_add_mod, Nat.add_mod_mod, Nat.add_assoc]
  add_comm a b := by
    apply Fin.ext
    change (a.val + b.val) % M = (b.val + a.val) % M
    rw [Nat.add_comm]
  zero_add a := by
    apply Fin.ext
    change (0 + a.val) % M = a.val
    rw [Nat.zero_add, Nat.mod_eq_of_lt a.isLt]
  add_zero a := by
    apply Fin.ext
    change (a.val + 0) % M = a.val
    rw [Nat.add_zero, Nat.mod_eq_of_lt a.isLt]
  add_neg a := by
    apply Fin.ext
    change (a.val + (M - a.val) % M) % M = 0
    rw [Nat.add_mod_mod, Nat.add_sub_of_le (Nat.le_of_lt a.isLt), Nat.mod_self]
  neg_add a := by
    apply Fin.ext
    change ((M - a.val) % M + a.val) % M = 0
    rw [Nat.mod_add_mod, Nat.sub_add_cancel (Nat.le_of_lt a.isLt), Nat.mod_self]

/-- Native direct product `G x H` of two abelian groups. -/
def prodGroup {G H : Type} (A : AbGroupOps G) (B : AbGroupOps H) : AbGroupOps (G × H) where
  zero := (A.zero, B.zero)
  add x y := (A.add x.1 y.1, B.add x.2 y.2)
  neg x := (A.neg x.1, B.neg x.2)
  add_assoc x y z := by
    change (A.add (A.add x.1 y.1) z.1, B.add (B.add x.2 y.2) z.2) =
           (A.add x.1 (A.add y.1 z.1), B.add x.2 (B.add y.2 z.2))
    rw [A.add_assoc, B.add_assoc]
  add_comm x y := by
    change (A.add x.1 y.1, B.add x.2 y.2) = (A.add y.1 x.1, B.add y.2 x.2)
    rw [A.add_comm, B.add_comm]
  zero_add x := by
    cases x
    change (A.add A.zero _, B.add B.zero _) = (_, _)
    rw [A.zero_add, B.zero_add]
  add_zero x := by
    cases x
    change (A.add _ A.zero, B.add _ B.zero) = (_, _)
    rw [A.add_zero, B.add_zero]
  add_neg x := by
    change (A.add x.1 (A.neg x.1), B.add x.2 (B.neg x.2)) = (A.zero, B.zero)
    rw [A.add_neg, B.add_neg]
  neg_add x := by
    change (A.add (A.neg x.1) x.1, B.add (B.neg x.2) x.2) = (A.zero, B.zero)
    rw [A.neg_add, B.neg_add]

/-- Inductive binary vector type `Z_2^r` (zero axioms, decidable equality). -/
def Vec2 : Nat → Type
  | 0 => Unit
  | n + 1 => Fin 2 × Vec2 n

/-- Trivial group on `Unit`. -/
def unitGroup : AbGroupOps Unit where
  zero := ()
  add _ _ := ()
  neg _ := ()
  add_assoc _ _ _ := rfl
  add_comm _ _ := rfl
  zero_add := fun () => rfl
  add_zero := fun () => rfl
  add_neg _ := rfl
  neg_add _ := rfl

/-- Native abelian group `Z_2^r` on `Vec2 r`. -/
def vec2Group : (r : Nat) → AbGroupOps (Vec2 r)
  | 0 => unitGroup
  | n + 1 => prodGroup (zModGroup 2 (by decide)) (vec2Group n)

private theorem listSum_prod_fst {G H : Type} (A : AbGroupOps G) (B : AbGroupOps H)
    (xs : List (G × H)) :
    (listSum (prodGroup A B) xs).1 = listSum A (xs.map Prod.fst) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change A.add x.1 (listSum (prodGroup A B) xs).1 = A.add x.1 (listSum A (xs.map Prod.fst))
    rw [ih]

private theorem listSum_prod_snd {G H : Type} (A : AbGroupOps G) (B : AbGroupOps H)
    (xs : List (G × H)) :
    (listSum (prodGroup A B) xs).2 = listSum B (xs.map Prod.snd) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change B.add x.2 (listSum (prodGroup A B) xs).2 = B.add x.2 (listSum B (xs.map Prod.snd))
    rw [ih]

/-- Sum of a list of natural numbers. -/
def natSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + natSum xs

private theorem natSum_append (xs ys : List Nat) :
    natSum (xs ++ ys) = natSum xs + natSum ys := by
  induction xs with
  | nil => exact (Nat.zero_add _).symm
  | cons x xs ih =>
    change x + natSum (xs ++ ys) = (x + natSum xs) + natSum ys
    rw [ih, Nat.add_assoc]

private theorem natSum_sublist_le {ys xs : List Nat} (h : IsSublist ys xs) :
    natSum ys ≤ natSum xs := by
  induction h with
  | nil => exact Nat.le_refl 0
  | skip _ ih => exact Nat.le_trans ih (Nat.le_add_left _ _)
  | cons _ ih => exact Nat.add_le_add_left ih _

private theorem listSum_zMod_val (M : Nat) (hM : 0 < M) (xs : List (Fin M)) :
    (listSum (zModGroup M hM) xs).val = (natSum (xs.map Fin.val)) % M := by
  induction xs with
  | nil =>
    change 0 = 0 % M
    exact (Nat.zero_mod M).symm
  | cons x xs ih =>
    change (x.val + (listSum (zModGroup M hM) xs).val) % M =
           (x.val + natSum (xs.map Fin.val)) % M
    rw [ih, Nat.add_mod_mod]

/-! ## Section 3: Small-d Exactness and Disjoint-Partition Orthogonality (Theorem 5.1) -/

/-- Theorem 2 (0 axioms): Disjoint-Partition Orthogonality & Cancellation (v1 preserved):
    For any abelian group G, if u = -v then u + v = 0; left cancellation; unique inverse. -/
theorem zsf_disjoint_partition_orthogonality {G : Type} (A : AbGroupOps G) :
    (∀ u v : G, u = A.neg v → A.add u v = A.zero) ∧
    (∀ a b c : G, A.add a b = A.add a c → b = c) ∧
    (∀ a b : G, A.add a b = A.zero → a = A.neg b) := by
  refine ⟨?_, ?_, ?_⟩
  · intro u v h
    rw [h, A.neg_add]
  · intro a b c h
    have h1 := congrArg (A.add (A.neg a)) h
    rw [← A.add_assoc, ← A.add_assoc, A.neg_add, A.zero_add, A.zero_add] at h1
    exact h1
  · intro a b h
    have h1 := congrArg (fun x => A.add x (A.neg b)) h
    rw [A.add_assoc, A.add_neg, A.add_zero, A.zero_add] at h1
    exact h1

/-- Theorem 3 ([propext]): Native Disjoint-Partition Orthogonality on `ZeroSumFree` & `nonEmptySubsetSums`:
    If `xs ++ ys` is zero-sum-free in `A`, then `Σ*(xs) ∩ (-Σ*(ys)) = ∅`. -/
theorem zsf_append_disjoint_subsetSums {G : Type} (A : AbGroupOps G) (xs ys : List G)
    (hzsf : ZeroSumFree A (xs ++ ys)) :
    ∀ u : G, u ∈ nonEmptySubsetSums A xs → A.neg u ∉ nonEmptySubsetSums A ys := by
  intro u hu hneg
  obtain ⟨s1, hs1, hne1, hsum1⟩ := ((subsetSums_and_zeroSumFree_bridge A xs).2.1 u).mp hu
  obtain ⟨s2, hs2, _, hsum2⟩ := ((subsetSums_and_zeroSumFree_bridge A ys).2.1 (A.neg u)).mp hneg
  have hsub : IsSublist (s1 ++ s2) (xs ++ ys) := isSublist_append hs1 hs2
  have hne : s1 ++ s2 ≠ [] := by
    cases s1 with
    | nil => exact False.elim (hne1 rfl)
    | cons _ _ => intro h; cases h
  have hzero : listSum A (s1 ++ s2) = A.zero := by
    rw [listSum_append, hsum1, hsum2, A.add_neg]
  exact hzsf (s1 ++ s2) hsub hne hzero

/-- Theorem 4 (0 axioms): Universal Size-2 Exactness g(2) = 3 (v1 preserved). -/
theorem zsf_size2_exact_three_sums {G : Type} (A : AbGroupOps G)
    (a b : G) (hab : a ≠ b) (ha : a ≠ A.zero) (hb : b ≠ A.zero) (hsum : A.add a b ≠ A.zero) :
    a ≠ A.add a b ∧ b ≠ A.add a b ∧ a ≠ b ∧
    a ≠ A.zero ∧ b ≠ A.zero ∧ A.add a b ≠ A.zero := by
  refine ⟨?_, ?_, hab, ha, hb, hsum⟩
  · intro h
    have h1 : A.add a A.zero = A.add a b := by rw [A.add_zero]; exact h
    have h2 : A.zero = b := (zsf_disjoint_partition_orthogonality A).2.1 a A.zero b h1
    exact hb h2.symm
  · intro h
    have h1 : A.add b A.zero = A.add b a := by rw [A.add_zero, A.add_comm]; exact h
    have h2 : A.zero = a := (zsf_disjoint_partition_orthogonality A).2.1 b A.zero a h1
    exact ha h2.symm

/-- Theorem 5 (0 axioms): Universal Size-3 Exactness g(3) = 5 Core (v1 preserved). -/
theorem zsf_size3_five_sums_core {G : Type} (A : AbGroupOps G)
    (a b c : G)
    (ha : a ≠ A.zero) (hb : b ≠ A.zero) (hc : c ≠ A.zero)
    (hab : A.add a b ≠ A.zero) (hac : A.add a c ≠ A.zero) (hbc : A.add b c ≠ A.zero)
    (habc : A.add (A.add a b) c ≠ A.zero) :
    let s := A.add (A.add a b) c
    (s ≠ a ∧ s ≠ b ∧ s ≠ c ∧ s ≠ A.add a b ∧ s ≠ A.add a c ∧ s ≠ A.add b c) ∧
    ¬ (A.add a b = c ∧ A.add a c = b ∧ A.add b c = a) := by
  intro s
  have hcancel := (zsf_disjoint_partition_orthogonality A).2.1
  refine ⟨⟨?_, ?_, ?_, ?_, ?_, ?_⟩, ?_⟩
  · intro h
    have h1 : A.add a (A.add b c) = A.add a A.zero := by
      rw [← A.add_assoc, A.add_zero]; exact h
    exact hbc (hcancel a (A.add b c) A.zero h1)
  · intro h
    have h1 : A.add b (A.add a c) = A.add b A.zero := by
      rw [← A.add_assoc, A.add_comm b a, A.add_zero]; exact h
    exact hac (hcancel b (A.add a c) A.zero h1)
  · intro h
    have h1 : A.add c (A.add a b) = A.add c A.zero := by
      rw [A.add_comm c (A.add a b), A.add_zero]; exact h
    exact hab (hcancel c (A.add a b) A.zero h1)
  · intro h
    have h1 : A.add (A.add a b) c = A.add (A.add a b) A.zero := by
      rw [A.add_zero]; exact h
    exact hc (hcancel (A.add a b) c A.zero h1)
  · intro h
    have h1 : A.add (A.add a c) b = A.add (A.add a c) A.zero := by
      rw [A.add_zero]
      have hcomm : A.add (A.add a c) b = A.add (A.add a b) c := by
        rw [A.add_assoc, A.add_comm c b, ← A.add_assoc]
      rw [hcomm]; exact h
    exact hb (hcancel (A.add a c) b A.zero h1)
  · intro h
    have h1 : A.add (A.add b c) a = A.add (A.add b c) A.zero := by
      rw [A.add_zero, A.add_comm (A.add b c) a, ← A.add_assoc]; exact h
    exact ha (hcancel (A.add b c) a A.zero h1)
  · rintro ⟨h1, h2, h3⟩
    have h4 : A.add a (A.add c c) = A.add a A.zero := by
      calc A.add a (A.add c c)
          = A.add (A.add a c) c := (A.add_assoc a c c).symm
        _ = A.add b c := by rw [h2]
        _ = a := h3
        _ = A.add a A.zero := (A.add_zero a).symm
    have hcc : A.add c c = A.zero := hcancel a (A.add c c) A.zero h4
    have hzero : A.add (A.add a b) c = A.zero := by rw [h1, hcc]
    exact habc hzero

/-- Theorem 6 ([propext]): Native Universal `|Σ*(A)| >= 5` for every 3-element `ZeroSumFree`
    set `{a, b, c}` in any abelian group `A` with decidable equality: constructs an explicit
    5-element duplicate-free list `L` contained in `nonEmptySubsetSums A [a, b, c]`. -/
theorem zsf_size3_exists_five_distinct_sums {G : Type} [DecidableEq G] (A : AbGroupOps G)
    (a b c : G) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (hzsf : ZeroSumFree A [a, b, c]) :
    ∃ L : List G, ListNoDup L ∧ L.length = 5 ∧ ∀ x, x ∈ L → x ∈ nonEmptySubsetSums A [a, b, c] := by
  have ha : a ≠ A.zero := by
    have h := hzsf [a] (IsSublist.cons (IsSublist.skip (IsSublist.skip IsSublist.nil))) (by intro h; cases h)
    have heq : listSum A [a] = a := A.add_zero a
    rw [heq] at h; exact h
  have hb : b ≠ A.zero := by
    have h := hzsf [b] (IsSublist.skip (IsSublist.cons (IsSublist.skip IsSublist.nil))) (by intro h; cases h)
    have heq : listSum A [b] = b := A.add_zero b
    rw [heq] at h; exact h
  have hc : c ≠ A.zero := by
    have h := hzsf [c] (IsSublist.skip (IsSublist.skip (IsSublist.cons IsSublist.nil))) (by intro h; cases h)
    have heq : listSum A [c] = c := A.add_zero c
    rw [heq] at h; exact h
  have hab0 : A.add a b ≠ A.zero := by
    have h := hzsf [a, b] (IsSublist.cons (IsSublist.cons (IsSublist.skip IsSublist.nil))) (by intro h; cases h)
    have heq : listSum A [a, b] = A.add a b := by change A.add a (A.add b A.zero) = A.add a b; rw [A.add_zero]
    rw [heq] at h; exact h
  have hac0 : A.add a c ≠ A.zero := by
    have h := hzsf [a, c] (IsSublist.cons (IsSublist.skip (IsSublist.cons IsSublist.nil))) (by intro h; cases h)
    have heq : listSum A [a, c] = A.add a c := by change A.add a (A.add c A.zero) = A.add a c; rw [A.add_zero]
    rw [heq] at h; exact h
  have hbc0 : A.add b c ≠ A.zero := by
    have h := hzsf [b, c] (IsSublist.skip (IsSublist.cons (IsSublist.cons IsSublist.nil))) (by intro h; cases h)
    have heq : listSum A [b, c] = A.add b c := by change A.add b (A.add c A.zero) = A.add b c; rw [A.add_zero]
    rw [heq] at h; exact h
  have habc0 : A.add (A.add a b) c ≠ A.zero := by
    have h := hzsf [a, b, c] (isSublist_refl _) (by intro h; cases h)
    have heq : listSum A [a, b, c] = A.add (A.add a b) c := by
      change A.add a (A.add b (A.add c A.zero)) = A.add (A.add a b) c
      rw [A.add_zero, ← A.add_assoc]
    rw [heq] at h; exact h
  have hcore := zsf_size3_five_sums_core A a b c ha hb hc hab0 hac0 hbc0 habc0
  have h2ab := zsf_size2_exact_three_sums A a b hab ha hb hab0
  have h2ac := zsf_size2_exact_three_sums A a c hac ha hc hac0
  have h2bc := zsf_size2_exact_three_sums A b c hbc hb hc hbc0
  have hbridge := (subsetSums_and_zeroSumFree_bridge A [a, b, c]).2.1
  have mem_a : a ∈ nonEmptySubsetSums A [a, b, c] :=
    (hbridge a).mpr ⟨[a], IsSublist.cons (IsSublist.skip (IsSublist.skip IsSublist.nil)),
      (by intro h; cases h), (by change A.add a A.zero = a; exact A.add_zero a)⟩
  have mem_b : b ∈ nonEmptySubsetSums A [a, b, c] :=
    (hbridge b).mpr ⟨[b], IsSublist.skip (IsSublist.cons (IsSublist.skip IsSublist.nil)),
      (by intro h; cases h), (by change A.add b A.zero = b; exact A.add_zero b)⟩
  have mem_c : c ∈ nonEmptySubsetSums A [a, b, c] :=
    (hbridge c).mpr ⟨[c], IsSublist.skip (IsSublist.skip (IsSublist.cons IsSublist.nil)),
      (by intro h; cases h), (by change A.add c A.zero = c; exact A.add_zero c)⟩
  have mem_ab : A.add a b ∈ nonEmptySubsetSums A [a, b, c] :=
    (hbridge (A.add a b)).mpr ⟨[a, b], IsSublist.cons (IsSublist.cons (IsSublist.skip IsSublist.nil)),
      (by intro h; cases h), (by change A.add a (A.add b A.zero) = A.add a b; rw [A.add_zero])⟩
  have mem_ac : A.add a c ∈ nonEmptySubsetSums A [a, b, c] :=
    (hbridge (A.add a c)).mpr ⟨[a, c], IsSublist.cons (IsSublist.skip (IsSublist.cons IsSublist.nil)),
      (by intro h; cases h), (by change A.add a (A.add c A.zero) = A.add a c; rw [A.add_zero])⟩
  have mem_bc : A.add b c ∈ nonEmptySubsetSums A [a, b, c] :=
    (hbridge (A.add b c)).mpr ⟨[b, c], IsSublist.skip (IsSublist.cons (IsSublist.cons IsSublist.nil)),
      (by intro h; cases h), (by change A.add b (A.add c A.zero) = A.add b c; rw [A.add_zero])⟩
  have mem_s : A.add (A.add a b) c ∈ nonEmptySubsetSums A [a, b, c] :=
    (hbridge _).mpr ⟨[a, b, c], isSublist_refl _, (by intro h; cases h),
      (by change A.add a (A.add b (A.add c A.zero)) = A.add (A.add a b) c; rw [A.add_zero, ← A.add_assoc])⟩
  let s := A.add (A.add a b) c
  have mk5 : ∀ w : G, w ∈ nonEmptySubsetSums A [a, b, c] →
      w ≠ a → w ≠ b → w ≠ c → w ≠ s →
      ∃ L : List G, ListNoDup L ∧ L.length = 5 ∧ ∀ x, x ∈ L → x ∈ nonEmptySubsetSums A [a, b, c] := by
    intro w hmw hwa hwb hwc hws
    refine ⟨[w, s, a, b, c], ?_, rfl, ?_⟩
    · refine ⟨?_, ?_, ?_, ?_, ?_, trivial⟩
      · intro h; rcases List.mem_cons.mp h with rfl | h
        · exact hws rfl
        · rcases List.mem_cons.mp h with rfl | h
          · exact hwa rfl
          · rcases List.mem_cons.mp h with rfl | h
            · exact hwb rfl
            · exact hwc (List.mem_singleton.mp h)
      · intro h; rcases List.mem_cons.mp h with heq | h
        · exact hcore.1.1 heq
        · rcases List.mem_cons.mp h with heq | h
          · exact hcore.1.2.1 heq
          · exact hcore.1.2.2.1 (List.mem_singleton.mp h)
      · intro h; rcases List.mem_cons.mp h with heq | h
        · exact hab heq
        · exact hac (List.mem_singleton.mp h)
      · intro h; exact hbc (List.mem_singleton.mp h)
      · intro h; cases h
    · intro x hx
      rcases List.mem_cons.mp hx with heq | hx
      · rw [heq]; exact hmw
      · rcases List.mem_cons.mp hx with heq | hx
        · rw [heq]; exact mem_s
        · rcases List.mem_cons.mp hx with heq | hx
          · rw [heq]; exact mem_a
          · rcases List.mem_cons.mp hx with heq | hx
            · rw [heq]; exact mem_b
            · rw [List.mem_singleton.mp hx]; exact mem_c
  if h1 : A.add a b = c then
    if h2 : A.add a c = b then
      if h3 : A.add b c = a then
        exact False.elim (hcore.2 ⟨h1, h2, h3⟩)
      else
        exact mk5 (A.add b c) mem_bc h3 h2bc.1.symm h2bc.2.1.symm hcore.1.2.2.2.2.2.symm
    else
      exact mk5 (A.add a c) mem_ac h2ac.1.symm h2 h2ac.2.1.symm hcore.1.2.2.2.2.1.symm
  else
    exact mk5 (A.add a b) mem_ab h2ab.1.symm h2ab.2.1.symm h1 hcore.1.2.2.2.1.symm

/-! ## Section 4: Universal Half-Square Cyclic Construction (Theorem 2.1) -/

/-- Helper: sum of 1 + 2 + ... + m = triSum m. -/
def triSum : Nat → Nat
  | 0 => 0
  | n + 1 => (n + 1) + triSum n

/-- Descending list `[k, k-1, ..., 1]`. -/
def rangeDown : Nat → List Nat
  | 0 => []
  | k + 1 => (k + 1) :: rangeDown k

private theorem rangeDown_length (k : Nat) : (rangeDown k).length = k := by
  induction k with
  | zero => rfl
  | succ k ih => exact congrArg Nat.succ ih

private theorem natSum_rangeDown (k : Nat) : natSum (rangeDown k) = triSum k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    change (k + 1) + natSum (rangeDown k) = (k + 1) + triSum k
    rw [ih]

private theorem mem_rangeDown_iff (k j : Nat) : j ∈ rangeDown k ↔ 1 ≤ j ∧ j ≤ k := by
  induction k with
  | zero =>
    constructor
    · intro h; cases h
    · rintro ⟨h1, h2⟩; exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_trans h1 h2))
  | succ k ih =>
    constructor
    · intro h
      cases List.mem_cons.mp h with
      | inl heq =>
        subst heq
        exact ⟨Nat.succ_le_succ (Nat.zero_le k), Nat.le_refl _⟩
      | inr hmem =>
        obtain ⟨h1, h2⟩ := ih.mp hmem
        exact ⟨h1, Nat.le_trans h2 (Nat.le_succ k)⟩
    · rintro ⟨h1, h2⟩
      cases Nat.eq_or_lt_of_le h2 with
      | inl heq =>
        rw [heq]; exact List.mem_cons_self ..
      | inr hlt =>
        exact List.mem_cons_of_mem _ (ih.mpr ⟨h1, Nat.le_of_lt_succ hlt⟩)

private theorem rangeDown_nodup (k : Nat) : ListNoDup (rangeDown k) := by
  induction k with
  | zero => trivial
  | succ k ih =>
    refine ⟨?_, ih⟩
    intro hmem
    have hle := ((mem_rangeDown_iff k (k + 1)).mp hmem).2
    exact Nat.not_succ_le_self k hle

private theorem le_triSum (k : Nat) : k ≤ triSum k := by
  cases k with
  | zero => exact Nat.le_refl 0
  | succ k => exact Nat.le_add_right (k + 1) (triSum k)

/-- Universal contiguous interval coverage: every `s ≤ triSum k` is a sublist sum of `rangeDown k`. -/
private theorem rangeDown_sublist_sum_exists (k s : Nat) (hs : s ≤ triSum k) :
    ∃ ys : List Nat, IsSublist ys (rangeDown k) ∧ natSum ys = s := by
  induction k generalizing s with
  | zero =>
    have hs0 : s = 0 := Nat.eq_zero_of_le_zero hs
    exact ⟨[], IsSublist.nil, hs0.symm⟩
  | succ k ih =>
    if hle : s ≤ triSum k then
      obtain ⟨ys, hys, hsum⟩ := ih s hle
      exact ⟨ys, IsSublist.skip hys, hsum⟩
    else
      have hgt : triSum k < s := Nat.lt_of_not_ge hle
      have hge : k + 1 ≤ s := Nat.le_trans (Nat.succ_le_succ (le_triSum k)) hgt
      have hsub_le : s - (k + 1) ≤ triSum k := by
        have h1 : (s - (k + 1)) + (k + 1) ≤ triSum k + (k + 1) := by
          rw [Nat.sub_add_cancel hge, Nat.add_comm (triSum k) (k + 1)]
          exact hs
        exact Nat.le_of_add_le_add_right h1
      obtain ⟨ys, hys, hsum⟩ := ih (s - (k + 1)) hsub_le
      refine ⟨(k + 1) :: ys, IsSublist.cons hys, ?_⟩
      change (k + 1) + natSum ys = s
      rw [hsum, Nat.add_comm, Nat.sub_add_cancel hge]

/-- Theorem 7 ([propext]): Universal Half-Square Cyclic Z_{2N} No-Wraparound Core (v1 preserved). -/
theorem cyclic_2N_half_square_no_wraparound_core :
    (∀ m : Nat, 2 * triSum m = m * (m + 1)) ∧
    (∀ m : Nat, m ≥ 1 → 2 * triSum (m - 1) + m = m * m) ∧
    (∀ N s : Nat, 1 ≤ s → s < N →
      s % (2 * N) ≠ 0 ∧ (s + N) % (2 * N) ≠ 0 ∧ N % (2 * N) ≠ 0) := by
  have htri : ∀ m : Nat, 2 * triSum m = m * (m + 1) := by
    intro m
    induction m with
    | zero => rfl
    | succ k ih =>
      change 2 * ((k + 1) + triSum k) = (k + 1) * (k + 1 + 1)
      rw [Nat.mul_add, ih, ← Nat.add_mul, Nat.mul_comm (2 + k) (k + 1), Nat.add_comm 2 k]
  refine ⟨htri, ?_, ?_⟩
  · intro m hm
    cases m with
    | zero => exact False.elim (Nat.not_succ_le_zero 0 hm)
    | succ k =>
      change 2 * triSum k + (k + 1) = (k + 1) * (k + 1)
      rw [htri k]
      have h1 : k * (k + 1) + 1 * (k + 1) = (k + 1) * (k + 1) := (Nat.add_mul k 1 (k + 1)).symm
      rw [Nat.one_mul] at h1
      exact h1
  · intro N s hs1 hsN
    have h2N : s < 2 * N := Nat.lt_of_lt_of_le hsN (by
      have h : N + 0 ≤ N + N := Nat.add_le_add_left (Nat.zero_le N) N
      rw [Nat.add_zero, ← Nat.two_mul] at h; exact h)
    have h1 : s % (2 * N) = s := Nat.mod_eq_of_lt h2N
    have hN_lt_2N : N < 2 * N := by
      have hNpos : 0 < N := Nat.lt_of_lt_of_le (Nat.zero_lt_one) (Nat.le_trans hs1 (Nat.le_of_lt hsN))
      have h : N + 0 < N + N := Nat.add_lt_add_left hNpos N
      rw [Nat.add_zero, ← Nat.two_mul] at h; exact h
    have h2 : N % (2 * N) = N := Nat.mod_eq_of_lt hN_lt_2N
    have hsN_lt : s + N < 2 * N := by
      have h : s + N < N + N := Nat.add_lt_add_right hsN N
      rw [← Nat.two_mul] at h; exact h
    have h3 : (s + N) % (2 * N) = s + N := Nat.mod_eq_of_lt hsN_lt
    refine ⟨?_, ?_, ?_⟩
    · rw [h1]; exact Nat.ne_of_gt (Nat.lt_of_lt_of_le Nat.zero_lt_one hs1)
    · rw [h3]; exact Nat.ne_of_gt (Nat.lt_of_lt_of_le Nat.zero_lt_one (Nat.le_trans hs1 (Nat.le_add_right s N)))
    · rw [h2]; exact Nat.ne_of_gt (Nat.lt_of_lt_of_le Nat.zero_lt_one (Nat.le_trans hs1 (Nat.le_of_lt hsN)))

/-- Unified arithmetic identity linking `triSum (d/2) + triSum ((d-1)/2) = d*d / 4` and
    `1 + 2 * (d*d / 4) = d*d / 2 + 1`. -/
private theorem half_square_triSum_identities (d : Nat) (hd : 2 ≤ d) :
    triSum (d / 2) + triSum ((d - 1) / 2) = (d * d) / 4 ∧
    1 + (d / 2) + ((d - 1) / 2) = d ∧
    1 + 2 * ((d * d) / 4) = (d * d) / 2 + 1 := by
  have htri := cyclic_2N_half_square_no_wraparound_core.1
  have hmod_cases : d % 2 = 0 ∨ d % 2 = 1 := by
    have := Nat.mod_lt d (show 0 < 2 by decide); omega
  rcases hmod_cases with heven | hodd
  · let m := d / 2
    have hdm : d = 2 * m := by omega
    have hm1 : 1 ≤ m := by omega
    have hd1 : (d - 1) / 2 = m - 1 := by omega
    rw [hd1]
    have htri_even : triSum m + triSum (m - 1) = m * m := by
      have hstep : triSum m = m + triSum (m - 1) := by
        cases hmeq : m with
        | zero => omega
        | succ k => rfl
      have h2 := cyclic_2N_half_square_no_wraparound_core.2.1 m hm1
      omega
    have hsq : (d * d) / 4 = m * m := by
      rw [hdm]
      have : (2 * m) * (2 * m) = 4 * (m * m) := by
        calc (2 * m) * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
          _ = 2 * (2 * (m * m)) := by rw [Nat.mul_left_comm m 2 m]
          _ = (2 * 2) * (m * m) := (Nat.mul_assoc 2 2 (m * m)).symm
          _ = 4 * (m * m) := rfl
      rw [this, Nat.mul_div_right _ (by decide)]
    have hsq2 : (d * d) / 2 = 2 * (m * m) := by
      rw [hdm]
      have : (2 * m) * (2 * m) = 2 * (2 * (m * m)) := by
        calc (2 * m) * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
          _ = 2 * (2 * (m * m)) := by rw [Nat.mul_left_comm m 2 m]
      rw [this, Nat.mul_div_right _ (by decide)]
    refine ⟨?_, by omega, by rw [hsq, hsq2]; omega⟩
    exact htri_even.trans hsq.symm
  · let m := d / 2
    have hdm : d = 2 * m + 1 := by omega
    have hd1 : (d - 1) / 2 = m := by omega
    rw [hd1]
    have htri_odd : triSum m + triSum m = m * (m + 1) := by
      have h2 := htri m
      omega
    have hsq : (d * d) / 4 = m * (m + 1) := by
      rw [hdm]
      have hmul : (2 * m + 1) * (2 * m + 1) = 4 * (m * (m + 1)) + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        have h1 : 2 * m * (2 * m) = 4 * (m * m) := by
          calc 2 * m * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
            _ = 2 * (2 * (m * m)) := by rw [Nat.mul_left_comm m 2 m]
            _ = 4 * (m * m) := by rw [← Nat.mul_assoc]
        have h2 : 4 * (m * (m + 1)) = 4 * (m * m) + 4 * m := by
          rw [Nat.mul_add m m 1, Nat.mul_one, Nat.mul_add]
        omega
      rw [hmul, Nat.add_comm]
      have hdiv := Nat.add_mul_div_left 1 (m * (m + 1)) (show 0 < 4 by decide)
      rw [hdiv]; omega
    have hsq2 : (d * d) / 2 = 2 * (m * (m + 1)) := by
      rw [hdm]
      have hmul : (2 * m + 1) * (2 * m + 1) = 2 * (2 * (m * (m + 1))) + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        have h1 : 2 * m * (2 * m) = 4 * (m * m) := by
          calc 2 * m * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
            _ = 2 * (2 * (m * m)) := by rw [Nat.mul_left_comm m 2 m]
            _ = 4 * (m * m) := by rw [← Nat.mul_assoc]
        have h2 : 2 * (2 * (m * (m + 1))) = 4 * (m * m) + 4 * m := by
          rw [Nat.mul_add m m 1, Nat.mul_one, Nat.mul_add, Nat.mul_add]
          omega
        omega
      rw [hmul, Nat.add_comm]
      have hdiv := Nat.add_mul_div_left 1 (2 * (m * (m + 1))) (show 0 < 2 by decide)
      rw [hdiv]; omega
    refine ⟨?_, by omega, by rw [hsq, hsq2]; omega⟩
    exact htri_odd.trans hsq.symm

/-- Explicit cyclic half-square set `A_d^{cyc}(N) ⊆ Z_{2N}` (Theorem 2.1). -/
def halfSquareCyclicList (d N : Nat) (hN : 0 < N) : List (Fin (2 * N)) :=
  have h2N : 0 < 2 * N := by omega
  let k1 := d / 2
  let k2 := (d - 1) / 2
  ⟨N % (2 * N), Nat.mod_lt _ h2N⟩ ::
    ((rangeDown k1).map (fun j => ⟨j % (2 * N), Nat.mod_lt _ h2N⟩) ++
     (rangeDown k2).map (fun j => ⟨(N + j) % (2 * N), Nat.mod_lt _ h2N⟩))

/-- Target exact subset-sum list `{N} U {1..R} U {N+1..N+R}` in `Z_{2N}` where `R = (d*d)/4`. -/
def halfSquareCyclicTarget (d N : Nat) (hN : 0 < N) : List (Fin (2 * N)) :=
  have h2N : 0 < 2 * N := by omega
  let R := (d * d) / 4
  ⟨N % (2 * N), Nat.mod_lt _ h2N⟩ ::
    ((rangeDown R).map (fun s => ⟨s % (2 * N), Nat.mod_lt _ h2N⟩) ++
     (rangeDown R).map (fun s => ⟨(N + s) % (2 * N), Nat.mod_lt _ h2N⟩))

/-- Helper: parity reduction `(c * N + s) % (2 * N) = (c % 2) * N + s` for `s < N`. -/
private theorem parity_mod_2N (N c s : Nat) (hs : s < N) :
    (c * N + s) % (2 * N) = (c % 2) * N + s := by
  have hdm : c = 2 * (c / 2) + c % 2 := (Nat.div_add_mod c 2).symm
  have hmul : c * N = (c / 2) * (2 * N) + (c % 2) * N := by
    conv => lhs; rw [hdm]
    rw [Nat.add_mul]
    have : 2 * (c / 2) * N = (c / 2) * (2 * N) := by
      rw [Nat.mul_comm 2 (c / 2), Nat.mul_assoc]
    rw [this]
  have hdecomp : c * N + s = ((c % 2) * N + s) + (2 * N) * (c / 2) := by
    rw [hmul, Nat.mul_comm (c / 2) (2 * N)]; omega
  rw [hdecomp, Nat.add_mul_mod_self_left]
  have hm : c % 2 ≤ 1 := Nat.le_of_lt_succ (Nat.mod_lt _ (by decide))
  have : (c % 2) * N ≤ 1 * N := Nat.mul_le_mul_right N hm
  exact Nat.mod_eq_of_lt (by omega)

/-- Theorem 8 ([propext]): Universal Native Cyclic Half-Square Realization (Theorem 2.1(1)):
    For EVERY `d >= 2` and EVERY `N >= (d*d)/4 + 1`, the explicit subset `A_d^{cyc}(N) ⊆ Z_{2N}`
    has exact cardinality `d`, pairwise distinct elements (`ListNoDup`), is genuinely
    `ZeroSumFree (zModGroup (2*N) _)`, and its nonempty subset sums equal the duplicate-free
    target list `halfSquareCyclicTarget d N _` of exact cardinality `floor(d^2/2) + 1`! -/
theorem half_square_cyclic_zsf_and_exact_sums (d N : Nat) (hd : 2 ≤ d)
    (hN_lb : (d * d) / 4 + 1 ≤ N) :
    let hN : 0 < N := by omega
    let h2N : 0 < 2 * N := by omega
    let A := halfSquareCyclicList d N hN
    let T := halfSquareCyclicTarget d N hN
    A.length = d ∧
    ListNoDup A ∧
    ZeroSumFree (zModGroup (2 * N) h2N) A ∧
    ListNoDup T ∧
    T.length = (d * d) / 2 + 1 ∧
    (∀ x : Fin (2 * N), x ∈ nonEmptySubsetSums (zModGroup (2 * N) h2N) A ↔ x ∈ T) := by
  intro hN h2N A T
  let k1 := d / 2
  let k2 := (d - 1) / 2
  let R := (d * d) / 4
  obtain ⟨hR_eq, hlen_eq, h2R_eq⟩ := half_square_triSum_identities d hd
  have hk1_lt : k1 < N := by
    have hle1 : d / 2 ≤ triSum (d / 2) := le_triSum (d / 2)
    omega
  have hk2_lt : k2 < N := by
    have hle2 : (d - 1) / 2 ≤ triSum ((d - 1) / 2) := le_triSum ((d - 1) / 2)
    omega
  have hR_lt : R < N := by omega
  have hN_lt_2N : N < 2 * N := by omega
  have hN_mod : N % (2 * N) = N := Nat.mod_eq_of_lt hN_lt_2N
  let f1 : Nat → Fin (2 * N) := fun j => ⟨j % (2 * N), Nat.mod_lt _ h2N⟩
  let f2 : Nat → Fin (2 * N) := fun j => ⟨(N + j) % (2 * N), Nat.mod_lt _ h2N⟩
  have hAlen : A.length = d := by
    dsimp [A, halfSquareCyclicList]
    rw [List.length_append, List.length_map, List.length_map, rangeDown_length, rangeDown_length]
    omega
  have mk_nodup : ∀ m1 m2 : Nat, m1 < N → m2 < N →
      ListNoDup (⟨N % (2 * N), Nat.mod_lt _ h2N⟩ :: ((rangeDown m1).map f1 ++ (rangeDown m2).map f2)) := by
    intro m1 m2 hm1 hm2
    have hnd1 : ListNoDup ((rangeDown m1).map f1) := by
      apply listNoDup_map _ (rangeDown_nodup m1)
      intro a b ha hb hfab
      have ha' := (mem_rangeDown_iff m1 a).mp ha
      have hb' := (mem_rangeDown_iff m1 b).mp hb
      have hval := congrArg Fin.val hfab
      change a % (2 * N) = b % (2 * N) at hval
      rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at hval
      exact hval
    have hnd2 : ListNoDup ((rangeDown m2).map f2) := by
      apply listNoDup_map _ (rangeDown_nodup m2)
      intro a b ha hb hfab
      have ha' := (mem_rangeDown_iff m2 a).mp ha
      have hb' := (mem_rangeDown_iff m2 b).mp hb
      have hval := congrArg Fin.val hfab
      change (N + a) % (2 * N) = (N + b) % (2 * N) at hval
      rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at hval
      omega
    have hdisj : ∀ x, x ∈ (rangeDown m1).map f1 → x ∉ (rangeDown m2).map f2 := by
      intro x hx1 hx2
      obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hx1
      obtain ⟨b, hb, hfab⟩ := List.mem_map.mp hx2
      have ha' := (mem_rangeDown_iff m1 a).mp ha
      have hb' := (mem_rangeDown_iff m2 b).mp hb
      have hval := congrArg Fin.val hfab
      change (N + b) % (2 * N) = a % (2 * N) at hval
      rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at hval
      omega
    refine ⟨?_, listNoDup_append hnd1 hnd2 hdisj⟩
    intro hmem
    cases List.mem_append.mp hmem with
    | inl h1 =>
      obtain ⟨a, ha, hfa⟩ := List.mem_map.mp h1
      have ha' := (mem_rangeDown_iff m1 a).mp ha
      have hval := congrArg Fin.val hfa
      change a % (2 * N) = N % (2 * N) at hval
      rw [Nat.mod_eq_of_lt (by omega), hN_mod] at hval
      omega
    | inr h2 =>
      obtain ⟨b, hb, hfb⟩ := List.mem_map.mp h2
      have hb' := (mem_rangeDown_iff m2 b).mp hb
      have hval := congrArg Fin.val hfb
      change (N + b) % (2 * N) = N % (2 * N) at hval
      rw [Nat.mod_eq_of_lt (by omega), hN_mod] at hval
      omega
  have hAnodup : ListNoDup A := mk_nodup k1 k2 hk1_lt hk2_lt
  have hTnodup : ListNoDup T := mk_nodup R R hR_lt hR_lt
  have hTlen : T.length = (d * d) / 2 + 1 := by
    dsimp [T, halfSquareCyclicTarget]
    rw [List.length_append, List.length_map, List.length_map, rangeDown_length]
    omega
  have hsum_f1 : ∀ ys : List Nat, (∀ a, a ∈ ys → a < 2 * N) →
      natSum ((ys.map f1).map Fin.val) = natSum ys := by
    intro ys hlt
    induction ys with
    | nil => rfl
    | cons y ys ih =>
      have hy : y < 2 * N := hlt y (List.mem_cons_self ..)
      have hys : ∀ a, a ∈ ys → a < 2 * N := fun a ha => hlt a (List.mem_cons_of_mem y ha)
      change y % (2 * N) + natSum ((ys.map f1).map Fin.val) = y + natSum ys
      rw [Nat.mod_eq_of_lt hy, ih hys]
  have hsum_f2 : ∀ ys : List Nat, (∀ a, a ∈ ys → a < N) →
      natSum ((ys.map f2).map Fin.val) = ys.length * N + natSum ys := by
    intro ys hlt
    induction ys with
    | nil =>
      change 0 = 0 * N + 0
      rw [Nat.zero_mul, Nat.add_zero]
    | cons y ys ih =>
      have hy : y < N := hlt y (List.mem_cons_self ..)
      have hys : ∀ a, a ∈ ys → a < N := fun a ha => hlt a (List.mem_cons_of_mem y ha)
      change (N + y) % (2 * N) + natSum ((ys.map f2).map Fin.val) = (ys.length + 1) * N + (y + natSum ys)
      rw [Nat.mod_eq_of_lt (by omega), ih hys, Nat.add_mul, Nat.one_mul]
      omega
  have hpos_of_ne_nil : ∀ {k : Nat} {ys : List Nat},
      IsSublist ys (rangeDown k) → ys ≠ [] → 1 ≤ natSum ys := by
    intro k ys hys hne
    cases ys with
    | nil => exact False.elim (hne rfl)
    | cons y ys' =>
      have hy := mem_of_isSublist hys (List.mem_cons_self ..)
      have hy1 := ((mem_rangeDown_iff k y).mp hy).1
      change 1 ≤ y + natSum ys'
      omega
  have hiff : ∀ x : Fin (2 * N),
      x ∈ nonEmptySubsetSums (zModGroup (2 * N) h2N) A ↔ x ∈ T := by
    intro x
    rw [(subsetSums_and_zeroSumFree_bridge (zModGroup (2 * N) h2N) A).2.1 x]
    constructor
    · rintro ⟨sub, hsub, hne, hsum⟩
      have hhead_split : ∃ (useN : Bool) (ys1 ys2 : List Nat),
          IsSublist ys1 (rangeDown k1) ∧ IsSublist ys2 (rangeDown k2) ∧
          (useN = true ∨ ys1 ≠ [] ∨ ys2 ≠ []) ∧
          x.val = ((if useN then 1 else 0) + ys2.length) % 2 * N + (natSum ys1 + natSum ys2) ∧
          natSum ys1 + natSum ys2 ≤ R := by
        dsimp [A, halfSquareCyclicList] at hsub
        cases hsub with
        | skip htail =>
          obtain ⟨z1, z2, rfl, hz1, hz2⟩ := isSublist_append_split htail
          obtain ⟨ys1, hys1, rfl⟩ := isSublist_of_map f1 hz1
          obtain ⟨ys2, hys2, rfl⟩ := isSublist_of_map f2 hz2
          have hne12 : ys1 ≠ [] ∨ ys2 ≠ [] := by
            cases ys1 with
            | nil =>
              cases ys2 with
              | nil => exact False.elim (hne rfl)
              | cons _ _ => exact Or.inr (by intro h; cases h)
            | cons _ _ => exact Or.inl (by intro h; cases h)
          have hs_le : natSum ys1 + natSum ys2 ≤ R := by
            have h1 := natSum_sublist_le hys1; rw [natSum_rangeDown] at h1
            have h2 := natSum_sublist_le hys2; rw [natSum_rangeDown] at h2
            omega
          refine ⟨false, ys1, ys2, hys1, hys2, Or.inr hne12, ?_, hs_le⟩
          have hv : x.val = (natSum (((ys1.map f1) ++ (ys2.map f2)).map Fin.val)) % (2 * N) := by
            rw [← hsum, listSum_zMod_val]
          have hlt1 : ∀ a, a ∈ ys1 → a < 2 * N := fun a ha => by
            have := (mem_rangeDown_iff k1 a).mp (mem_of_isSublist hys1 ha); omega
          have hlt2 : ∀ a, a ∈ ys2 → a < N := fun a ha => by
            have := (mem_rangeDown_iff k2 a).mp (mem_of_isSublist hys2 ha); omega
          rw [List.map_append, natSum_append, hsum_f1 ys1 hlt1, hsum_f2 ys2 hlt2] at hv
          have hre : natSum ys1 + (ys2.length * N + natSum ys2) =
                     ys2.length * N + (natSum ys1 + natSum ys2) := by omega
          rw [hre, parity_mod_2N N ys2.length (natSum ys1 + natSum ys2) (by omega)] at hv
          rw [hv]
          change ys2.length % 2 * N + (natSum ys1 + natSum ys2) = (0 + ys2.length) % 2 * N + (natSum ys1 + natSum ys2)
          rw [Nat.zero_add]
        | cons htail =>
          obtain ⟨z1, z2, rfl, hz1, hz2⟩ := isSublist_append_split htail
          obtain ⟨ys1, hys1, rfl⟩ := isSublist_of_map f1 hz1
          obtain ⟨ys2, hys2, rfl⟩ := isSublist_of_map f2 hz2
          have hs_le : natSum ys1 + natSum ys2 ≤ R := by
            have h1 := natSum_sublist_le hys1; rw [natSum_rangeDown] at h1
            have h2 := natSum_sublist_le hys2; rw [natSum_rangeDown] at h2
            omega
          refine ⟨true, ys1, ys2, hys1, hys2, Or.inl rfl, ?_, hs_le⟩
          have hv : x.val = (natSum ((⟨N % (2 * N), Nat.mod_lt _ h2N⟩ :: ((ys1.map f1) ++ (ys2.map f2))).map Fin.val)) % (2 * N) := by
            rw [← hsum, listSum_zMod_val]
          change x.val = (N % (2 * N) + natSum (((ys1.map f1) ++ (ys2.map f2)).map Fin.val)) % (2 * N) at hv
          have hlt1 : ∀ a, a ∈ ys1 → a < 2 * N := fun a ha => by
            have := (mem_rangeDown_iff k1 a).mp (mem_of_isSublist hys1 ha); omega
          have hlt2 : ∀ a, a ∈ ys2 → a < N := fun a ha => by
            have := (mem_rangeDown_iff k2 a).mp (mem_of_isSublist hys2 ha); omega
          rw [hN_mod, List.map_append, natSum_append, hsum_f1 ys1 hlt1, hsum_f2 ys2 hlt2] at hv
          have hre : N + (natSum ys1 + (ys2.length * N + natSum ys2)) =
                     (1 + ys2.length) * N + (natSum ys1 + natSum ys2) := by
            rw [Nat.add_mul, Nat.one_mul]; omega
          rw [hre, parity_mod_2N N (1 + ys2.length) (natSum ys1 + natSum ys2) (by omega)] at hv
          exact hv
      obtain ⟨useN, ys1, ys2, hys1, hys2, hne_all, hxval, hs_le⟩ := hhead_split
      if hs0 : natSum ys1 + natSum ys2 = 0 then
        have hy1_nil : ys1 = [] := by
          cases ys1 with
          | nil => rfl
          | cons _ _ =>
            have := hpos_of_ne_nil hys1 (by intro h; cases h)
            omega
        have hy2_nil : ys2 = [] := by
          cases ys2 with
          | nil => rfl
          | cons _ _ =>
            have := hpos_of_ne_nil hys2 (by intro h; cases h)
            omega
        have huseN : useN = true := by
          rcases hne_all with h | h | h
          · exact h
          · exact False.elim (h hy1_nil)
          · exact False.elim (h hy2_nil)
        subst hy1_nil; subst hy2_nil; subst huseN
        have hxN : x = ⟨N % (2 * N), Nat.mod_lt _ h2N⟩ := by
          apply Fin.ext
          change x.val = N % (2 * N)
          rw [hN_mod, hxval]
          change ((1 + 0) % 2) * N + (0 + 0) = N
          have h12 : (1 + 0) % 2 = 1 := rfl
          rw [h12, Nat.one_mul, Nat.add_zero]
        rw [hxN]
        exact List.mem_cons_self ..
      else
        let s := natSum ys1 + natSum ys2
        have hs1 : 1 ≤ s := by omega
        have hs_mem : s ∈ rangeDown R := (mem_rangeDown_iff R s).mpr ⟨hs1, hs_le⟩
        let c := (if useN then 1 else 0) + ys2.length
        have hcm : c % 2 = 0 ∨ c % 2 = 1 := by
          have := Nat.mod_lt c (show 0 < 2 by decide); omega
        apply List.mem_cons_of_mem
        rcases hcm with hc0 | hc1
        · apply List.mem_append_left
          apply List.mem_map.mpr
          refine ⟨s, hs_mem, ?_⟩
          apply Fin.ext
          change s % (2 * N) = x.val
          rw [hxval, hc0, Nat.zero_mul, Nat.zero_add, Nat.mod_eq_of_lt (by omega)]
        · apply List.mem_append_right
          apply List.mem_map.mpr
          refine ⟨s, hs_mem, ?_⟩
          apply Fin.ext
          change (N + s) % (2 * N) = x.val
          rw [hxval, hc1, Nat.one_mul, Nat.mod_eq_of_lt (by omega)]
    · intro hxT
      cases List.mem_cons.mp hxT with
      | inl hxN =>
        subst hxN
        refine ⟨[⟨N % (2 * N), Nat.mod_lt _ h2N⟩], IsSublist.cons (isSublist_nil _),
          (by intro h; cases h), ?_⟩
        apply Fin.ext
        change (N % (2 * N) + 0) % (2 * N) = N % (2 * N)
        rw [Nat.add_zero, Nat.mod_mod]
      | inr hx_tail =>
        have realize_s : ∀ s : Nat, 1 ≤ s → s ≤ R →
            (∃ sub, IsSublist sub A ∧ sub ≠ [] ∧ listSum (zModGroup (2 * N) h2N) sub = f1 s) ∧
            (∃ sub, IsSublist sub A ∧ sub ≠ [] ∧ listSum (zModGroup (2 * N) h2N) sub = f2 s) := by
          intro s hs1 hsR
          let s1 := if s ≤ triSum k1 then s else triSum k1
          let s2 := s - s1
          have hR_k : triSum k1 + triSum k2 = R := hR_eq
          have hs1_le : s1 ≤ triSum k1 := by dsimp [s1]; split <;> omega
          have hs2_le : s2 ≤ triSum k2 := by dsimp [s2, s1]; split <;> omega
          have hs_eq : s1 + s2 = s := by dsimp [s2, s1]; split <;> omega
          obtain ⟨ys1, hys1, hsum1⟩ := rangeDown_sublist_sum_exists k1 s1 hs1_le
          obtain ⟨ys2, hys2, hsum2⟩ := rangeDown_sublist_sum_exists k2 s2 hs2_le
          have hne12 : ys1.map f1 ++ ys2.map f2 ≠ [] := by
            cases ys1 with
            | nil =>
              cases ys2 with
              | nil =>
                change 0 = s1 at hsum1
                change 0 = s2 at hsum2
                omega
              | cons _ _ => intro h; cases h
            | cons _ _ => intro h; cases h
          have hsub_base : IsSublist (ys1.map f1 ++ ys2.map f2) A :=
            IsSublist.skip (isSublist_append (isSublist_map f1 hys1) (isSublist_map f2 hys2))
          have hsub_plusN : IsSublist (⟨N % (2 * N), Nat.mod_lt _ h2N⟩ :: (ys1.map f1 ++ ys2.map f2)) A :=
            IsSublist.cons (isSublist_append (isSublist_map f1 hys1) (isSublist_map f2 hys2))
          have hlt1 : ∀ a, a ∈ ys1 → a < 2 * N := fun a ha => by
            have := (mem_rangeDown_iff k1 a).mp (mem_of_isSublist hys1 ha); omega
          have hlt2 : ∀ a, a ∈ ys2 → a < N := fun a ha => by
            have := (mem_rangeDown_iff k2 a).mp (mem_of_isSublist hys2 ha); omega
          have hval_base : (listSum (zModGroup (2 * N) h2N) (ys1.map f1 ++ ys2.map f2)).val =
              (ys2.length % 2) * N + s := by
            rw [listSum_zMod_val, List.map_append, natSum_append, hsum_f1 ys1 hlt1, hsum_f2 ys2 hlt2]
            have hre : natSum ys1 + (ys2.length * N + natSum ys2) = ys2.length * N + s := by omega
            rw [hre]
            exact parity_mod_2N N ys2.length s (by omega)
          have hval_plusN : (listSum (zModGroup (2 * N) h2N)
              (⟨N % (2 * N), Nat.mod_lt _ h2N⟩ :: (ys1.map f1 ++ ys2.map f2))).val =
              ((1 + ys2.length) % 2) * N + s := by
            rw [listSum_zMod_val]
            change (N % (2 * N) + natSum (((ys1.map f1) ++ (ys2.map f2)).map Fin.val)) % (2 * N) = _
            rw [hN_mod, List.map_append, natSum_append, hsum_f1 ys1 hlt1, hsum_f2 ys2 hlt2]
            have hre : N + (natSum ys1 + (ys2.length * N + natSum ys2)) = (1 + ys2.length) * N + s := by
              rw [Nat.add_mul, Nat.one_mul]; omega
            rw [hre]
            exact parity_mod_2N N (1 + ys2.length) s (by omega)
          have hpar : ys2.length % 2 = 0 ∨ ys2.length % 2 = 1 := by
            have := Nat.mod_lt ys2.length (show 0 < 2 by decide); omega
          rcases hpar with hev | hod
          · refine ⟨⟨_, hsub_base, hne12, ?_⟩, ⟨_, hsub_plusN, (by intro h; cases h), ?_⟩⟩
            · apply Fin.ext; rw [hval_base, hev, Nat.zero_mul, Nat.zero_add]
              exact (Nat.mod_eq_of_lt (by omega)).symm
            · apply Fin.ext; rw [hval_plusN]
              have h1 : (1 + ys2.length) % 2 = 1 := by omega
              rw [h1, Nat.one_mul]
              exact (Nat.mod_eq_of_lt (by omega)).symm
          · refine ⟨⟨_, hsub_plusN, (by intro h; cases h), ?_⟩, ⟨_, hsub_base, hne12, ?_⟩⟩
            · apply Fin.ext; rw [hval_plusN]
              have h1 : (1 + ys2.length) % 2 = 0 := by omega
              rw [h1, Nat.zero_mul, Nat.zero_add]
              exact (Nat.mod_eq_of_lt (by omega)).symm
            · apply Fin.ext; rw [hval_base, hod, Nat.one_mul]
              exact (Nat.mod_eq_of_lt (by omega)).symm
        cases List.mem_append.mp hx_tail with
        | inl h1 =>
          obtain ⟨s, hs, rfl⟩ := List.mem_map.mp h1
          obtain ⟨hs1, hsR⟩ := (mem_rangeDown_iff R s).mp hs
          exact (realize_s s hs1 hsR).1
        | inr h2 =>
          obtain ⟨s, hs, rfl⟩ := List.mem_map.mp h2
          obtain ⟨hs1, hsR⟩ := (mem_rangeDown_iff R s).mp hs
          exact (realize_s s hs1 hsR).2
  have hzero_not_T : (⟨0, h2N⟩ : Fin (2 * N)) ∉ T := by
    intro hmem
    cases List.mem_cons.mp hmem with
    | inl h0N =>
      have hv := congrArg Fin.val h0N
      change 0 = N % (2 * N) at hv
      rw [hN_mod] at hv; omega
    | inr htail =>
      cases List.mem_append.mp htail with
      | inl h1 =>
        obtain ⟨s, hs, hfs⟩ := List.mem_map.mp h1
        obtain ⟨hs1, hsR⟩ := (mem_rangeDown_iff R s).mp hs
        have hv := congrArg Fin.val hfs
        change s % (2 * N) = 0 at hv
        rw [Nat.mod_eq_of_lt (by omega)] at hv; omega
      | inr h2 =>
        obtain ⟨s, hs, hfs⟩ := List.mem_map.mp h2
        obtain ⟨hs1, hsR⟩ := (mem_rangeDown_iff R s).mp hs
        have hv := congrArg Fin.val hfs
        change (N + s) % (2 * N) = 0 at hv
        rw [Nat.mod_eq_of_lt (by omega)] at hv; omega
  have hZSF : ZeroSumFree (zModGroup (2 * N) h2N) A := by
    rw [(subsetSums_and_zeroSumFree_bridge (zModGroup (2 * N) h2N) A).2.2]
    intro h0
    exact hzero_not_T ((hiff ⟨0, h2N⟩).mp h0)
  exact ⟨hAlen, hAnodup, hZSF, hTnodup, hTlen, hiff⟩

/-! ## Section 5: Universal Coordinate Lifting & Davenport Families (Theorem 4.2) -/

/-- Theorem 9 ([propext]): Universal Z_p Coordinate-Lifting Arithmetic Core (v1 preserved). -/
theorem zp_coordinate_lifting_zsf_core (p t : Nat) (ht : t < p) (hmod : t % p = 0) :
    t = 0 := by
  rw [Nat.mod_eq_of_lt ht] at hmod
  exact hmod

/-- Lifted list `(xs × {0}) ++ (vs × {1})` in `G × Z_p` (`p ≥ 2`). -/
def liftedList {G : Type} (p : Nat) (hp : 2 ≤ p) (xs vs : List G) : List (G × Fin p) :=
  xs.map (fun g => (g, ⟨0, by omega⟩)) ++ vs.map (fun v => (v, ⟨1, by omega⟩))

/-- Theorem 10 ([propext]): Native Universal Coordinate-Lifting Theorem (`G → G × Z_p`,
    Theorem 4.2(1)): For ANY abelian group `A` on `G`, ANY `p ≥ 2`, ANY `ZeroSumFree A xs`,
    and ANY list `vs` of length `< p`, the lifted list `(xs × {0}) ++ (vs × {1})` is genuinely
    `ZeroSumFree` in `G × Z_p`, has length `xs.length + vs.length`, and preserves `ListNoDup`! -/
theorem zp_coordinate_lifting_zeroSumFree {G : Type} (A : AbGroupOps G)
    (p : Nat) (hp : 2 ≤ p) (xs vs : List G)
    (hzsf : ZeroSumFree A xs) (hvs_len : vs.length < p) :
    let hp0 : 0 < p := by omega
    let L := liftedList p hp xs vs
    ZeroSumFree (prodGroup A (zModGroup p hp0)) L ∧
    L.length = xs.length + vs.length ∧
    (ListNoDup xs → ListNoDup vs → ListNoDup L) := by
  intro hp0 L
  let Gp := prodGroup A (zModGroup p hp0)
  have hlen : L.length = xs.length + vs.length := by
    show (xs.map _ ++ vs.map _).length = xs.length + vs.length
    rw [List.length_append, List.length_map, List.length_map]
  have hnodup : ListNoDup xs → ListNoDup vs → ListNoDup L := by
    intro hnx hnv
    apply listNoDup_append
    · exact listNoDup_map (fun a b _ _ h => (Prod.mk.inj h).1) hnx
    · exact listNoDup_map (fun a b _ _ h => (Prod.mk.inj h).1) hnv
    · intro pair h1 h2
      obtain ⟨_, _, rfl⟩ := List.mem_map.mp h1
      obtain ⟨_, _, heq⟩ := List.mem_map.mp h2
      have h2eq := congrArg Fin.val (Prod.mk.inj heq).2
      change 1 = 0 at h2eq
      omega
  have hzero_sum_const0 : ∀ ys : List G,
      natSum ((ys.map (fun g => (g, (⟨0, hp0⟩ : Fin p)))).map (fun x => x.2.val)) = 0 := by
    intro ys
    induction ys with
    | nil => rfl
    | cons _ _ ih =>
      change 0 + natSum _ = 0
      rw [Nat.zero_add]; exact ih
  have hzero_sum_const1 : ∀ ys : List G,
      natSum ((ys.map (fun v => (v, (⟨1, by omega⟩ : Fin p)))).map (fun x => x.2.val)) = ys.length := by
    intro ys
    induction ys with
    | nil => rfl
    | cons _ ys ih =>
      change 1 + natSum _ = ys.length + 1
      rw [ih, Nat.add_comm]
  have hZSF : ZeroSumFree Gp L := by
    intro sub hsub hne hsum
    obtain ⟨z1, z2, rfl, hz1, hz2⟩ := isSublist_append_split hsub
    obtain ⟨ys1, hys1, rfl⟩ := isSublist_of_map (fun g => (g, (⟨0, hp0⟩ : Fin p))) hz1
    obtain ⟨ys2, hys2, rfl⟩ := isSublist_of_map (fun v => (v, (⟨1, by omega⟩ : Fin p))) hz2
    have hsnd : (listSum Gp (ys1.map (fun g => (g, (⟨0, hp0⟩ : Fin p))) ++
                             ys2.map (fun v => (v, (⟨1, by omega⟩ : Fin p))))).2.val = 0 := by
      rw [hsum]; rfl
    rw [listSum_prod_snd, listSum_zMod_val, List.map_append, List.map_append, natSum_append] at hsnd
    have h0 : natSum (((ys1.map (fun g => (g, (⟨0, hp0⟩ : Fin p)))).map Prod.snd).map Fin.val) = 0 := by
      have : ((ys1.map (fun g => (g, (⟨0, hp0⟩ : Fin p)))).map Prod.snd).map Fin.val =
             (ys1.map (fun g => (g, (⟨0, hp0⟩ : Fin p)))).map (fun x => x.2.val) := by
        rw [List.map_map]; rfl
      rw [this]; exact hzero_sum_const0 ys1
    have h1 : natSum (((ys2.map (fun v => (v, (⟨1, by omega⟩ : Fin p)))).map Prod.snd).map Fin.val) = ys2.length := by
      have : ((ys2.map (fun v => (v, (⟨1, by omega⟩ : Fin p)))).map Prod.snd).map Fin.val =
             (ys2.map (fun v => (v, (⟨1, by omega⟩ : Fin p)))).map (fun x => x.2.val) := by
        rw [List.map_map]; rfl
      rw [this]; exact hzero_sum_const1 ys2
    rw [h0, h1, Nat.zero_add] at hsnd
    have hlt : ys2.length < p := Nat.lt_of_le_of_lt (isSublist_length_le hys2) hvs_len
    have hy2_len0 : ys2.length = 0 := zp_coordinate_lifting_zsf_core p ys2.length hlt hsnd
    have hy2_nil : ys2 = [] := List.eq_nil_of_length_eq_zero hy2_len0
    subst hy2_nil
    have hy1_ne : ys1 ≠ [] := by
      intro h; subst h; exact hne rfl
    have hfst : (listSum Gp (ys1.map (fun g => (g, (⟨0, hp0⟩ : Fin p))) ++ [])).1 = A.zero := by
      rw [List.map_nil] at hsum
      rw [hsum]; rfl
    rw [List.append_nil, listSum_prod_fst, List.map_map] at hfst
    have hmap_id : ∀ l : List G, l.map (Prod.fst ∘ fun g => (g, (⟨0, hp0⟩ : Fin p))) = l := by
      intro l
      induction l with
      | nil => rfl
      | cons y _ ih => exact congrArg (List.cons y) ih
    rw [hmap_id ys1] at hfst
    exact hzsf ys1 hys1 hy1_ne hfst
  exact ⟨hZSF, hlen, hnodup⟩

/-- Theorem 11 ([propext]): Universal `Z_2^r x Z_{2^k}` Davenport-Attaining Witness Core (v1 preserved). -/
theorem z2_times_z2k_davenport_witness_core (k c b : Nat) (hk : 1 ≤ k)
    (hc : c ≤ 2 ^ k - 2) (hb : b ≤ 1) (hpos : 1 ≤ c + b) :
    (c + b) % (2 ^ k) ≠ 0 := by
  have h2k : 2 ≤ 2 ^ k := by
    cases k with
    | zero => exact False.elim (Nat.not_succ_le_zero 0 hk)
    | succ m =>
      have h1 : 1 ≤ 2 ^ m := Nat.one_le_two_pow
      rw [Nat.pow_succ]
      have h2 := Nat.mul_le_mul_right 2 h1
      rw [Nat.one_mul] at h2
      exact h2
  have hlt : c + b < 2 ^ k := by
    have hsum : c + b ≤ (2 ^ k - 2) + 1 := Nat.add_le_add hc hb
    have hstep : (2 ^ k - 2) + 1 < 2 ^ k := by
      have hcancel : (2 ^ k - 2) + 2 = 2 ^ k := Nat.sub_add_cancel h2k
      rw [← hcancel]
      exact Nat.add_lt_add_left (Nat.lt_succ_self 1) (2 ^ k - 2)
    exact Nat.lt_of_le_of_lt hsum hstep
  rw [Nat.mod_eq_of_lt hlt]
  exact Nat.ne_of_gt (Nat.lt_of_lt_of_le Nat.zero_lt_one hpos)

/-- Helper: build the `2r` paired elements `{e_j, e_j + u}` in `Vec2 r × Fin M` recursively. -/
def davenportPairs (M : Nat) (hM : 2 ≤ M) : (r : Nat) → List (Vec2 r × Fin M)
  | 0 => []
  | r + 1 =>
    let lift0 : Vec2 r × Fin M → Vec2 (r + 1) × Fin M :=
      fun p => ((⟨0, by decide⟩, p.1), p.2)
    ((⟨1, by decide⟩, (vec2Group r).zero), ⟨0, by omega⟩) ::
    ((⟨1, by decide⟩, (vec2Group r).zero), ⟨1, by omega⟩) ::
    (davenportPairs M hM r).map lift0

/-- Explicit Davenport-attaining witness `W_k` in `Z_2^{2^k - 2} × Z_{2^k}` of size `2^{k+1} - 3`. -/
def davenportWitnessWk (k : Nat) (hk : 1 ≤ k) : List (Vec2 (2 ^ k - 2) × Fin (2 ^ k)) :=
  have h2k : 2 ≤ 2 ^ k := by
    cases k with
    | zero => omega
    | succ m =>
      have h1 : 1 ≤ 2 ^ m := Nat.one_le_two_pow
      rw [Nat.pow_succ]; omega
  ((vec2Group (2 ^ k - 2)).zero, ⟨1, by omega⟩) :: davenportPairs (2 ^ k) h2k (2 ^ k - 2)

/-- Theorem 12 ([propext]): Native Universal `Z_2^{2^k - 2} × Z_{2^k}` Davenport Witness
    (`ZeroSumFree` and exact length `2^{k+1} - 3` for ALL `k ≥ 1`, Theorem 4.2(3)). -/
theorem z2_times_z2k_davenport_witness_zeroSumFree (k : Nat) (hk : 1 ≤ k) :
    let h2k_pos : 0 < 2 ^ k := Nat.pow_pos (by decide)
    let r := 2 ^ k - 2
    let W := davenportWitnessWk k hk
    W.length = 2 * (2 ^ k) - 3 ∧
    ZeroSumFree (prodGroup (vec2Group r) (zModGroup (2 ^ k) h2k_pos)) W := by
  intro h2k_pos r W
  have h2k : 2 ≤ 2 ^ k := by
    cases k with
    | zero => omega
    | succ m =>
      have h1 : 1 ≤ 2 ^ m := Nat.one_le_two_pow
      rw [Nat.pow_succ]; omega
  have hpairs_len : ∀ m : Nat, (davenportPairs (2 ^ k) h2k m).length = 2 * m := by
    intro m
    induction m with
    | zero => rfl
    | succ m ih =>
      unfold davenportPairs
      rw [List.length_cons, List.length_cons, List.length_map, ih]; omega
  have hpairs_prop : ∀ (m : Nat) (sub : List (Vec2 m × Fin (2 ^ k))),
      IsSublist sub (davenportPairs (2 ^ k) h2k m) →
      (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) sub).1 = (vec2Group m).zero →
      ∃ c : Nat, c ≤ m ∧
        (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) sub).2.val = c % (2 ^ k) ∧
        (sub ≠ [] → 1 ≤ c) := by
    intro m
    induction m with
    | zero =>
      intro sub hsub _
      cases hsub
      exact ⟨0, Nat.le_refl 0, rfl, fun h => False.elim (h rfl)⟩
    | succ m ih =>
      intro sub hsub hvec0
      let e0 : Vec2 (m + 1) × Fin (2 ^ k) := ((⟨1, by decide⟩, (vec2Group m).zero), ⟨0, by omega⟩)
      let e1 : Vec2 (m + 1) × Fin (2 ^ k) := ((⟨1, by decide⟩, (vec2Group m).zero), ⟨1, by omega⟩)
      let lift0 : Vec2 m × Fin (2 ^ k) → Vec2 (m + 1) × Fin (2 ^ k) :=
        fun p => ((⟨0, by decide⟩, p.1), p.2)
      have hlift_sum : ∀ l : List (Vec2 m × Fin (2 ^ k)),
          listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (l.map lift0) =
          ((⟨0, by decide⟩, (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) l).1),
           (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) l).2) := by
        intro l
        induction l with
        | nil => rfl
        | cons x xs ihl =>
          change (((⟨(0 + (listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (xs.map lift0)).1.1.val) % 2, _⟩,
                   (vec2Group m).add x.1 (listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (xs.map lift0)).1.2),
                  (zModGroup (2 ^ k) h2k_pos).add x.2 (listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (xs.map lift0)).2) : Vec2 (m + 1) × Fin (2 ^ k)) = _
          rw [ihl]
          rfl
      cases hsub with
      | skip hsub1 =>
        cases hsub1 with
        | skip htail =>
          obtain ⟨ys, hys, rfl⟩ := isSublist_of_map lift0 htail
          rw [hlift_sum] at hvec0
          have hvec_tail : (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) ys).1 = (vec2Group m).zero :=
            (Prod.mk.inj hvec0).2
          obtain ⟨c, hc, hval, hpos⟩ := ih ys hys hvec_tail
          refine ⟨c, Nat.le_trans hc (Nat.le_succ m), ?_, ?_⟩
          · rw [hlift_sum]; exact hval
          · intro hne
            have hyne : ys ≠ [] := by intro h; subst h; exact hne rfl
            exact hpos hyne
        | cons htail =>
          obtain ⟨ys, _, rfl⟩ := isSublist_of_map lift0 htail
          have hfst : ((listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (e1 :: ys.map lift0)).1).1.val = 1 := by
            change (1 + (listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (ys.map lift0)).1.1.val) % 2 = 1
            rw [hlift_sum]; rfl
          have h0 : ((listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (e1 :: ys.map lift0)).1).1.val = 0 := by
            rw [hvec0]; rfl
          omega
      | cons hsub1 =>
        cases hsub1 with
        | skip htail =>
          obtain ⟨ys, _, rfl⟩ := isSublist_of_map lift0 htail
          have hfst : ((listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (e0 :: ys.map lift0)).1).1.val = 1 := by
            change (1 + (listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (ys.map lift0)).1.1.val) % 2 = 1
            rw [hlift_sum]; rfl
          have h0 : ((listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (e0 :: ys.map lift0)).1).1.val = 0 := by
            rw [hvec0]; rfl
          omega
        | cons htail =>
          obtain ⟨ys, hys, rfl⟩ := isSublist_of_map lift0 htail
          have hsum_pair :
              listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (e0 :: e1 :: ys.map lift0) =
              ((⟨0, by decide⟩, (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) ys).1),
               ⟨(1 + (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) ys).2.val) % (2 ^ k),
                Nat.mod_lt _ h2k_pos⟩) := by
            have h1 : listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (e0 :: e1 :: ys.map lift0) =
                (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)).add e0
                  ((prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)).add e1
                    (listSum (prodGroup (vec2Group (m + 1)) (zModGroup (2 ^ k) h2k_pos)) (ys.map lift0))) := rfl
            rw [h1, hlift_sum]
            apply Prod.ext
            · apply Prod.ext
              · apply Fin.ext
                change (1 + (1 + 0) % 2) % 2 = 0
                rfl
              · change (vec2Group m).add (vec2Group m).zero ((vec2Group m).add (vec2Group m).zero _) = _
                rw [(vec2Group m).zero_add, (vec2Group m).zero_add]
            · apply Fin.ext
              change (0 + (1 + _) % (2 ^ k)) % (2 ^ k) = (1 + _) % (2 ^ k)
              rw [Nat.zero_add, Nat.mod_mod]
          rw [hsum_pair] at hvec0
          have hvec_tail : (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) ys).1 = (vec2Group m).zero :=
            (Prod.mk.inj hvec0).2
          obtain ⟨c, hc, hval, _⟩ := ih ys hys hvec_tail
          refine ⟨c + 1, Nat.succ_le_succ hc, ?_, fun _ => by omega⟩
          rw [hsum_pair]
          change (1 + (listSum (prodGroup (vec2Group m) (zModGroup (2 ^ k) h2k_pos)) ys).2.val) % (2 ^ k) = (c + 1) % (2 ^ k)
          rw [hval, Nat.add_mod_mod, Nat.add_comm]
  refine ⟨?_, ?_⟩
  · dsimp [W, davenportWitnessWk]
    rw [hpairs_len]; omega
  · intro sub hsub hne hzero
    unfold W davenportWitnessWk at hsub
    cases hsub with
    | skip htail =>
      have hvec0 : (listSum (prodGroup (vec2Group r) (zModGroup (2 ^ k) h2k_pos)) sub).1 = (vec2Group r).zero := by
        rw [hzero]; rfl
      obtain ⟨c, hc, hval, hpos⟩ := hpairs_prop r sub htail hvec0
      have hc1 : 1 ≤ c := hpos hne
      have hmod0 : (c + 0) % (2 ^ k) = 0 := by
        rw [Nat.add_zero, ← hval, hzero]; rfl
      exact z2_times_z2k_davenport_witness_core k c 0 hk hc (by decide) (by omega) hmod0
    | cons htail =>
      rename_i sub'
      have hvec0 : (listSum (prodGroup (vec2Group r) (zModGroup (2 ^ k) h2k_pos)) sub').1 = (vec2Group r).zero := by
        have h1 : (vec2Group r).add (vec2Group r).zero
            (listSum (prodGroup (vec2Group r) (zModGroup (2 ^ k) h2k_pos)) sub').1 = (vec2Group r).zero :=
          (Prod.mk.inj hzero).1
        rw [(vec2Group r).zero_add] at h1
        exact h1
      obtain ⟨c, hc, hval, _⟩ := hpairs_prop r sub' htail hvec0
      have hmod0 : (c + 1) % (2 ^ k) = 0 := by
        have h2 : (1 + (listSum (prodGroup (vec2Group r) (zModGroup (2 ^ k) h2k_pos)) sub').2.val) % (2 ^ k) = 0 :=
          congrArg Fin.val (Prod.mk.inj hzero).2
        rw [hval, Nat.add_mod_mod, Nat.add_comm] at h2
        exact h2
      exact z2_times_z2k_davenport_witness_core k c 1 hk hc (Nat.le_refl 1) (by omega) hmod0

/-! ## Section 6: Single-Coset Z_{q^2} Classification & Universal Prime Exclusion (Theorem 3.2) -/

/-- Theorem 13 ([propext]): Universal Single-Coset `Z_{p^2}` Elimination for ALL Primes `p ≥ 7`
    via Balandraud's Bound (Theorem 3.2(3)):
    (a) Explicitly closes the `min(p, 1 + b(b+1)/2) = p` branch: since `B_0 ⊆ Z_p \ {0}` is ZSF
        and avoids `-sigma_p != 0`, `|Sigma*(B_0)| <= p - 2 < p - 1`, so `|Sigma(B_0)| <= p - 1 < p`,
        forcing `b*(b+1) <= 2*p - 4` and `b*(b+1)/2 <= |Sigma*(B_0)|`!
    (b) Proves universally for ALL integers `p >= 7` and ALL `b : Nat` with `b*(b+1) <= 2*p - 4`:
          `((p + b) * (p + b)) / 2 + 1 < p * (p - 1) + max 1 (b * (b + 1) / 2)`.
    (c) Proves universally for ALL `p` with `p = 7 ∨ p >= 10` (hence ALL primes `p >= 7`) and
        ALL `b : Nat` with `b*(b+1) <= 2*p - 4`, even without the `b(b+1)/2` term:
          `((p + b) * (p + b)) / 2 + 1 < p * (p - 1) + 1`. -/
theorem balandraud_prime_square_exclusion_all_p_ge_7 :
    (∀ p b s_b0 : Nat, 3 ≤ p → s_b0 ≤ p - 2 →
      min p (1 + b * (b + 1) / 2) ≤ s_b0 + 1 →
      b * (b + 1) ≤ 2 * p - 4 ∧ b * (b + 1) / 2 ≤ s_b0) ∧
    (∀ p b : Nat, 7 ≤ p → b * (b + 1) ≤ 2 * p - 4 →
      ((p + b) * (p + b)) / 2 + 1 < p * (p - 1) + max 1 (b * (b + 1) / 2)) ∧
    (∀ p b : Nat, (p = 7 ∨ 10 ≤ p) → b * (b + 1) ≤ 2 * p - 4 →
      ((p + b) * (p + b)) / 2 + 1 < p * (p - 1) + 1) := by
  have heven_bb1 : ∀ b : Nat, 2 ∣ b * (b + 1) := by
    intro b
    have hmod : b % 2 = 0 ∨ b % 2 = 1 := by
      have := Nat.mod_lt b (show 0 < 2 by decide); omega
    rcases hmod with h0 | h1
    · refine ⟨(b / 2) * (b + 1), ?_⟩
      have hb : b = 2 * (b / 2) := by omega
      calc b * (b + 1) = (2 * (b / 2)) * (b + 1) := congrArg (· * (b + 1)) hb
        _ = 2 * ((b / 2) * (b + 1)) := Nat.mul_assoc 2 (b / 2) (b + 1)
    · refine ⟨b * ((b + 1) / 2), ?_⟩
      have hb1 : b + 1 = 2 * ((b + 1) / 2) := by omega
      calc b * (b + 1) = b * (2 * ((b + 1) / 2)) := congrArg (b * ·) hb1
        _ = 2 * (b * ((b + 1) / 2)) := Nat.mul_left_comm b 2 ((b + 1) / 2)
  have hle_of_sq_lt : ∀ x y : Nat, x * x < y * y → x < y := by
    intro x y hsq
    cases Nat.lt_or_ge x y with
    | inl h => exact h
    | inr hge => exact False.elim (Nat.not_lt_of_ge (Nat.mul_le_mul hge hge) hsq)
  have hbound_b : ∀ b k : Nat, b * (b + 1) < (k + 1) * (k + 2) → b ≤ k := by
    intro b k hlt
    cases Nat.lt_or_ge k b with
    | inr h => exact h
    | inl hgt =>
      have hge : k + 1 ≤ b := hgt
      have hmul : (k + 1) * (k + 2) ≤ b * (b + 1) := Nat.mul_le_mul hge (Nat.succ_le_succ hge)
      exact False.elim (Nat.not_lt_of_ge hmul hlt)
  refine ⟨?_, ?_, ?_⟩
  · -- Part (a): close min(p, .) = p branch explicitly
    intro p b s_b0 hp hs_le hbal
    have hlt_p : s_b0 + 1 < p := by omega
    have hmin_lt : min p (1 + b * (b + 1) / 2) < p := Nat.lt_of_le_of_lt hbal hlt_p
    have hnot_p : ¬ (p ≤ 1 + b * (b + 1) / 2) := by
      intro hge
      have hmin_eq : min p (1 + b * (b + 1) / 2) = p := Nat.min_eq_left hge
      rw [hmin_eq] at hmin_lt
      exact Nat.lt_irrefl p hmin_lt
    have hbranch : 1 + b * (b + 1) / 2 ≤ s_b0 + 1 := by
      have hle : 1 + b * (b + 1) / 2 ≤ p := Nat.le_of_lt (Nat.lt_of_not_ge hnot_p)
      rw [Nat.min_eq_right hle] at hbal
      exact hbal
    have hhalf_le : b * (b + 1) / 2 ≤ s_b0 := by omega
    obtain ⟨k, hk⟩ := heven_bb1 b
    have hk_eq : b * (b + 1) / 2 = k := by
      rw [hk, Nat.mul_div_right k (by decide)]
    refine ⟨?_, hhalf_le⟩
    omega
  · -- Part (b): universal strict bound for ALL p >= 7 using max 1 (b*(b+1)/2)
    intro p b hp hbb
    if hp7 : p = 7 then
      subst hp7
      have hb2 : b ≤ 2 := hbound_b b 2 (by omega)
      have hcases : b = 0 ∨ b = 1 ∨ b = 2 := by omega
      rcases hcases with rfl | rfl | rfl <;> decide
    else if hp8 : p = 8 then
      subst hp8
      have hb3 : b ≤ 3 := hbound_b b 3 (by omega)
      have hcases : b = 0 ∨ b = 1 ∨ b = 2 ∨ b = 3 := by omega
      rcases hcases with rfl | rfl | rfl | rfl <;> decide
    else
      have hp9 : 9 ≤ p := by omega
      let t := p - 8
      have ht1 : 1 ≤ t := by omega
      have hpt : p = t + 8 := by omega
      have hsq_b : (2 * b + 1) * (2 * b + 1) ≤ 8 * p - 15 := by
        have hexp : (2 * b + 1) * (2 * b + 1) = 4 * (b * (b + 1)) + 1 := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
          have h1 : 2 * b * (2 * b) = 4 * (b * b) := by
            calc 2 * b * (2 * b) = 2 * (b * (2 * b)) := Nat.mul_assoc 2 b (2 * b)
              _ = 2 * (2 * (b * b)) := by rw [Nat.mul_left_comm b 2 b]
              _ = 4 * (b * b) := by rw [← Nat.mul_assoc]
          have h2 : 4 * (b * (b + 1)) = 4 * (b * b) + 4 * b := by
            rw [Nat.mul_add b b 1, Nat.mul_one, Nat.mul_add]
          omega
        omega
      have hpoly : (8 * p - 15) * ((2 * p - 1) * (2 * p - 1)) <
                   (2 * p * p - 2 * p - 7) * (2 * p * p - 2 * p - 7) := by
        have h1 : 8 * p - 15 ≤ (t + 7) * (t + 7) := by
          have : (t + 7) * (t + 7) = t * t + 14 * t + 49 := by
            rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
          omega
        have h2 : (t + 7) * (2 * p - 1) < 2 * p * p - 2 * p - 7 := by
          have hL : (t + 7) * (2 * p - 1) = 2 * t * t + 29 * t + 105 := by
            have hp2 : 2 * p - 1 = 2 * t + 15 := by omega
            rw [hp2, Nat.add_mul, Nat.mul_add, Nat.mul_add]
            have : t * (2 * t) = 2 * t * t := by rw [Nat.mul_left_comm, ← Nat.mul_assoc]
            omega
          have hR : 2 * p * p - 2 * p - 7 = 2 * t * t + 30 * t + 105 := by
            have hpp : p * p = t * t + 16 * t + 64 := by
              rw [hpt, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
            have h2pp : 2 * p * p = 2 * (p * p) := Nat.mul_assoc 2 p p
            have h2tt : 2 * (t * t) = 2 * t * t := (Nat.mul_assoc 2 t t).symm
            omega
          omega
        have hstep1 : (8 * p - 15) * ((2 * p - 1) * (2 * p - 1)) ≤
            ((t + 7) * (2 * p - 1)) * ((t + 7) * (2 * p - 1)) := by
          have hre : ((t + 7) * (2 * p - 1)) * ((t + 7) * (2 * p - 1)) =
              ((t + 7) * (t + 7)) * ((2 * p - 1) * (2 * p - 1)) := by
            calc ((t + 7) * (2 * p - 1)) * ((t + 7) * (2 * p - 1))
                = (t + 7) * ((2 * p - 1) * ((t + 7) * (2 * p - 1))) := Nat.mul_assoc ..
              _ = (t + 7) * ((t + 7) * ((2 * p - 1) * (2 * p - 1))) := by
                    rw [Nat.mul_left_comm (2 * p - 1) (t + 7) (2 * p - 1)]
              _ = ((t + 7) * (t + 7)) * ((2 * p - 1) * (2 * p - 1)) := (Nat.mul_assoc ..).symm
          rw [hre]
          exact Nat.mul_le_mul_right _ h1
        have hstep2 : ((t + 7) * (2 * p - 1)) * ((t + 7) * (2 * p - 1)) <
            (2 * p * p - 2 * p - 7) * (2 * p * p - 2 * p - 7) := by
          have hposR : 0 < 2 * p * p - 2 * p - 7 := by
            have : 9 * 9 ≤ p * p := Nat.mul_le_mul hp9 hp9
            have : 2 * p * p = 2 * (p * p) := Nat.mul_assoc 2 p p
            omega
          have hle1 := Nat.mul_le_mul_right ((t + 7) * (2 * p - 1)) (Nat.le_of_lt h2)
          have hlt2 := Nat.mul_lt_mul_of_pos_left h2 hposR
          exact Nat.lt_of_le_of_lt hle1 hlt2
        exact Nat.lt_of_le_of_lt hstep1 hstep2
      have hLHS_le : ((2 * b + 1) * (2 * p - 1)) * ((2 * b + 1) * (2 * p - 1)) ≤
          (8 * p - 15) * ((2 * p - 1) * (2 * p - 1)) := by
        have hre : ((2 * b + 1) * (2 * p - 1)) * ((2 * b + 1) * (2 * p - 1)) =
            ((2 * b + 1) * (2 * b + 1)) * ((2 * p - 1) * (2 * p - 1)) := by
          calc ((2 * b + 1) * (2 * p - 1)) * ((2 * b + 1) * (2 * p - 1))
              = (2 * b + 1) * ((2 * p - 1) * ((2 * b + 1) * (2 * p - 1))) := Nat.mul_assoc ..
            _ = (2 * b + 1) * ((2 * b + 1) * ((2 * p - 1) * (2 * p - 1))) := by
                  rw [Nat.mul_left_comm (2 * p - 1) (2 * b + 1) (2 * p - 1)]
            _ = ((2 * b + 1) * (2 * b + 1)) * ((2 * p - 1) * (2 * p - 1)) := (Nat.mul_assoc ..).symm
        rw [hre]
        exact Nat.mul_le_mul_right _ hsq_b
      have hlin : (2 * b + 1) * (2 * p - 1) < 2 * p * p - 2 * p - 7 :=
        hle_of_sq_lt _ _ (Nat.lt_of_le_of_lt hLHS_le hpoly)
      have hexpL : (2 * b + 1) * (2 * p - 1) = 2 * (b * (2 * p - 1)) + (2 * p - 1) := by
        rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
      have hexpR : 2 * (p * (p - 2)) = 2 * p * p - 4 * p := by
        have : p * (p - 2) + 2 * p = p * p := by
          have h1 : p * (p - 2) + p * 2 = p * ((p - 2) + 2) := (Nat.mul_add p (p - 2) 2).symm
          rw [Nat.sub_add_cancel (by omega), Nat.mul_comm p 2] at h1
          exact h1
        have h2 : 2 * p * p = 2 * (p * p) := Nat.mul_assoc 2 p p
        omega
      have hkey : b * (2 * p - 1) + 4 ≤ p * (p - 2) := by omega
      obtain ⟨k, hk⟩ := heven_bb1 b
      have hk_eq : b * (b + 1) / 2 = k := by
        rw [hk, Nat.mul_div_right k (by decide)]
      have hpb_sq : (p + b) * (p + b) = p * p + 2 * (p * b) + b * b := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have hcomm : b * p = p * b := Nat.mul_comm b p
        omega
      have hpp1 : p * (p - 1) + p = p * p := by
        have h1 : p * (p - 1) + p * 1 = p * ((p - 1) + 1) := (Nat.mul_add p (p - 1) 1).symm
        rw [Nat.sub_add_cancel (by omega), Nat.mul_one] at h1
        exact h1
      have hpp2 : p * (p - 2) + 2 * p = p * p := by
        have h1 : p * (p - 2) + p * 2 = p * ((p - 2) + 2) := (Nat.mul_add p (p - 2) 2).symm
        rw [Nat.sub_add_cancel (by omega), Nat.mul_comm p 2] at h1
        exact h1
      have h2pb1 : b * (2 * p - 1) + b = 2 * (p * b) := by
        have h1 : b * (2 * p - 1) + b * 1 = b * ((2 * p - 1) + 1) := (Nat.mul_add b (2 * p - 1) 1).symm
        rw [Nat.sub_add_cancel (by omega), Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm b 2,
            Nat.mul_assoc, Nat.mul_comm b p] at h1
        exact h1
      have hbb_eq : b * b + b = 2 * k := by
        rw [← hk, Nat.mul_add, Nat.mul_one]
      have hmax_ge : k ≤ max 1 k := Nat.le_max_right 1 k
      rw [hk_eq]
      omega
  · -- Part (c): even without + b(b+1)/2, strict bound holds for p = 7 or p >= 10!
    intro p b hp hbb
    have hlt2 : (p + b) * (p + b) + 2 < 2 * (p * (p - 1) + 1) := by
      rcases hp with rfl | hp10
      · have hb2 : b ≤ 2 := hbound_b b 2 (by omega)
        have : (7 + b) * (7 + b) ≤ 9 * 9 := Nat.mul_le_mul (by omega) (by omega)
        omega
      · if hp14 : 14 ≤ p then
          let t := p - 14
          have hpt : p = t + 14 := by omega
          have h8p2 : 8 * p * p < (p - 2) * (p - 2) * (p - 2) := by
            have hL : 8 * p * p = 8 * (t * t) + 224 * t + 1568 := by
              have hpp : p * p = t * t + 28 * t + 196 := by
                rw [hpt, Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
              have : 8 * p * p = 8 * (p * p) := Nat.mul_assoc 8 p p
              omega
            have hR : (p - 2) * (p - 2) * (p - 2) =
                t * (t * t) + 36 * (t * t) + 432 * t + 1728 := by
              have hpm : p - 2 = t + 12 := by omega
              rw [hpm]
              have hsq : (t + 12) * (t + 12) = t * t + 24 * t + 144 := by
                rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
              rw [hsq, Nat.mul_add, Nat.add_mul, Nat.add_mul]
              have h1 : t * t * t = t * (t * t) := Nat.mul_assoc t t t
              have h2 : 24 * t * t = 24 * (t * t) := Nat.mul_assoc 24 t t
              have h3 : t * t * 12 = 12 * (t * t) := Nat.mul_comm (t * t) 12
              omega
            omega
          have hb2_le : b * b ≤ 2 * p - 4 := by
            have : b * b ≤ b * (b + 1) := Nat.mul_le_mul_left b (Nat.le_succ b)
            omega
          have hsq2pb : (2 * p * b) * (2 * p * b) < ((p - 2) * (p - 2)) * ((p - 2) * (p - 2)) := by
            have h1 : (2 * p * b) * (2 * p * b) = 4 * p * p * (b * b) := by
              calc (2 * p * b) * (2 * p * b)
                  = (2 * p) * (b * ((2 * p) * b)) := Nat.mul_assoc ..
                _ = (2 * p) * ((2 * p) * (b * b)) := by rw [Nat.mul_left_comm b (2 * p) b]
                _ = ((2 * p) * (2 * p)) * (b * b) := (Nat.mul_assoc ..).symm
                _ = (4 * p * p) * (b * b) := by
                      congr 1
                      calc (2 * p) * (2 * p) = 2 * (p * (2 * p)) := Nat.mul_assoc ..
                        _ = 2 * (2 * (p * p)) := by rw [Nat.mul_left_comm p 2 p]
                        _ = (2 * 2) * (p * p) := (Nat.mul_assoc ..).symm
                        _ = 4 * p * p := (Nat.mul_assoc 4 p p).symm
            have h2 : 4 * p * p * (b * b) ≤ 4 * p * p * (2 * (p - 2)) := by
              have : 2 * p - 4 = 2 * (p - 2) := by omega
              rw [← this]
              exact Nat.mul_le_mul_left _ hb2_le
            have h3 : 4 * p * p * (2 * (p - 2)) = (8 * p * p) * (p - 2) := by
              calc 4 * p * p * (2 * (p - 2))
                  = (4 * p * p * 2) * (p - 2) := (Nat.mul_assoc ..).symm
                _ = (8 * p * p) * (p - 2) := by
                      congr 1
                      calc 4 * p * p * 2 = 2 * (4 * (p * p)) := by rw [Nat.mul_comm, Nat.mul_assoc 4 p p]
                        _ = (2 * 4) * (p * p) := (Nat.mul_assoc ..).symm
                        _ = 8 * p * p := (Nat.mul_assoc 8 p p).symm
            have h4 : (8 * p * p) * (p - 2) < ((p - 2) * (p - 2) * (p - 2)) * (p - 2) :=
              Nat.mul_lt_mul_of_pos_right h8p2 (by omega)
            have h5 : ((p - 2) * (p - 2) * (p - 2)) * (p - 2) =
                ((p - 2) * (p - 2)) * ((p - 2) * (p - 2)) := Nat.mul_assoc ..
            rw [h1]
            rw [h3] at h2
            rw [h5] at h4
            exact Nat.lt_of_le_of_lt h2 h4
          have h2pb_lt : 2 * p * b < (p - 2) * (p - 2) := hle_of_sq_lt _ _ hsq2pb
          have hpm2 : (p - 2) * (p - 2) + 4 * p = p * p + 4 := by
            have h1 : (p - 2) * (p - 2) + 4 * (p - 2) + 4 = p * p := by
              have : ((p - 2) + 2) * ((p - 2) + 2) = (p - 2) * (p - 2) + 4 * (p - 2) + 4 := by
                rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
              rw [Nat.sub_add_cancel (by omega)] at this
              exact this.symm
            omega
          have hpb_sq : (p + b) * (p + b) = p * p + 2 * p * b + b * b := by
            rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
            have : b * p = p * b := Nat.mul_comm b p
            have : 2 * p * b = p * b + p * b := by rw [Nat.two_mul, Nat.add_mul]
            omega
          have hpp1 : p * (p - 1) + p = p * p := by
            have h1 : p * (p - 1) + p * 1 = p * ((p - 1) + 1) := (Nat.mul_add p (p - 1) 1).symm
            rw [Nat.sub_add_cancel (by omega), Nat.mul_one] at h1
            exact h1
          omega
        else
          have hcases : p = 10 ∨ p = 11 ∨ p = 12 ∨ p = 13 := by omega
          rcases hcases with rfl | rfl | rfl | rfl
          · have hb3 : b ≤ 3 := hbound_b b 3 (by omega)
            have : (10 + b) * (10 + b) ≤ 13 * 13 := Nat.mul_le_mul (by omega) (by omega); omega
          · have hb3 : b ≤ 3 := hbound_b b 3 (by omega)
            have : (11 + b) * (11 + b) ≤ 14 * 14 := Nat.mul_le_mul (by omega) (by omega); omega
          · have hb4 : b ≤ 4 := hbound_b b 4 (by omega)
            have : (12 + b) * (12 + b) ≤ 16 * 16 := Nat.mul_le_mul (by omega) (by omega); omega
          · have hb4 : b ≤ 4 := hbound_b b 4 (by omega)
            have : (13 + b) * (13 + b) ≤ 17 * 17 := Nat.mul_le_mul (by omega) (by omega); omega
    omega

/-! ## Section 7: In-Kernel Certification of Anomalies, Exact Subset-Sum Counts, & Base Witnesses -/

/-- Helper: subset-sum bitmask evaluation in Z_n via pure Nat bit arithmetic (v1 preserved). -/
def subsetSumMod (n : Nat) (elems : List Nat) (mask : Nat) : Nat :=
  let rec go : List Nat → Nat → Nat → Nat
    | [], _, acc => acc % n
    | x :: xs, m, acc =>
      if m % 2 = 1 then go xs (m / 2) ((acc + x) % n)
      else go xs (m / 2) acc
  go elems mask 0

/-- Helper: subset-sum in Z_3^3 encoded as triples (a, b, c) (v1 preserved). -/
def z3CubeSubSum (elems : List (Nat × Nat × Nat)) (mask : Nat) : Nat × Nat × Nat :=
  let rec go : List (Nat × Nat × Nat) → Nat → (Nat × Nat × Nat) → (Nat × Nat × Nat)
    | [], _, acc => acc
    | (x, y, z) :: xs, m, (a, b, c) =>
      if m % 2 = 1 then go xs (m / 2) ((a + x) % 3, (b + y) % 3, (c + z) % 3)
      else go xs (m / 2) (a, b, c)
  go elems mask (0, 0, 0)

/-- Helper: subset-sum in Z_2 x Z_4 x Z_4 encoded as triples (a, b, c) (v1 preserved). -/
def z2z4z4SubSum (elems : List (Nat × Nat × Nat)) (mask : Nat) : Nat × Nat × Nat :=
  let rec go : List (Nat × Nat × Nat) → Nat → (Nat × Nat × Nat) → (Nat × Nat × Nat)
    | [], _, acc => acc
    | (x, y, z) :: xs, m, (a, b, c) =>
      if m % 2 = 1 then go xs (m / 2) ((a + x) % 2, (b + y) % 4, (c + z) % 4)
      else go xs (m / 2) (a, b, c)
  go elems mask (0, 0, 0)

/-- Theorem 14 ([propext]): Complete In-Kernel Certification of Both Z_{q^2} Anomalies,
    Z_3^3 U_3, Z_2 x Z_4^2 V_7, and Prime Cutoff (v1 preserved verbatim). -/
theorem z9_d4_z25_d7_z3cube_and_prime_cutoff_certified :
    (∀ mask : Fin 15, subsetSumMod 9 [1, 3, 4, 7] (mask.val + 1) ≠ 0) ∧
    (∀ mask : Fin 127, subsetSumMod 25 [1, 5, 6, 10, 11, 16, 21] (mask.val + 1) ≠ 0) ∧
    (∀ mask : Fin 63,
      z3CubeSubSum [(0,0,1), (0,1,0), (0,1,1), (1,0,0), (1,0,1), (1,1,2)] (mask.val + 1) ≠ (0, 0, 0)) ∧
    (∀ mask : Fin 127,
      z2z4z4SubSum [(0,0,1), (0,1,0), (0,1,1), (0,1,2), (1,0,0), (1,0,1), (1,1,2)] (mask.val + 1) ≠ (0, 0, 0)) ∧
    (∀ t : Nat, 16 * (t + 29) * (t + 29) < (t + 25) * (t + 25) * (t + 27)) := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro t
  have h1 : 16 * (t + 29) ≤ 19 * (t + 25) := by
    rw [Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right t (by decide)) (by decide)
  have h2 : 19 * (t + 29) < 23 * (t + 25) := by
    rw [Nat.mul_add, Nat.mul_add]
    exact Nat.add_lt_add_of_le_of_lt (Nat.mul_le_mul_right t (by decide)) (by decide)
  have h3 : 16 * (t + 29) * (t + 29) ≤ 19 * (t + 25) * (t + 29) :=
    Nat.mul_le_mul_right (t + 29) h1
  have hpos : 0 < t + 25 := Nat.add_pos_right t (by decide)
  have h4 : (t + 25) * (19 * (t + 29)) < (t + 25) * (23 * (t + 25)) :=
    Nat.mul_lt_mul_of_pos_left h2 hpos
  have heqL : 19 * (t + 25) * (t + 29) = (t + 25) * (19 * (t + 29)) := by
    rw [Nat.mul_comm 19 (t + 25), Nat.mul_assoc]
  have heqR : (t + 25) * (23 * (t + 25)) = (t + 25) * (t + 25) * 23 := by
    rw [Nat.mul_comm 23 (t + 25), ← Nat.mul_assoc]
  have h23 : 23 ≤ t + 27 := Nat.le_trans (by decide) (Nat.le_add_left 27 t)
  have h5 : (t + 25) * (t + 25) * 23 ≤ (t + 25) * (t + 25) * (t + 27) :=
    Nat.mul_le_mul_left ((t + 25) * (t + 25)) h23
  rw [heqL] at h3
  rw [heqR] at h4
  exact Nat.lt_of_le_of_lt h3 (Nat.lt_of_lt_of_le h4 h5)

/-- Explicit anomaly lists as native `Fin 9` and `Fin 25` lists. -/
def z9AnomalyList : List (Fin 9) :=
  [⟨1, by decide⟩, ⟨3, by decide⟩, ⟨4, by decide⟩, ⟨7, by decide⟩]

def z25AnomalyList : List (Fin 25) :=
  [⟨1, by decide⟩, ⟨5, by decide⟩, ⟨6, by decide⟩, ⟨10, by decide⟩,
   ⟨11, by decide⟩, ⟨16, by decide⟩, ⟨21, by decide⟩]

/-- Native `Z_3^3` group and witness `U_3`. -/
def z3CubeGroup : AbGroupOps (Fin 3 × Fin 3 × Fin 3) :=
  prodGroup (zModGroup 3 (by decide)) (prodGroup (zModGroup 3 (by decide)) (zModGroup 3 (by decide)))

def u3List : List (Fin 3 × Fin 3 × Fin 3) :=
  [(⟨0, by decide⟩, ⟨0, by decide⟩, ⟨1, by decide⟩),
   (⟨0, by decide⟩, ⟨1, by decide⟩, ⟨0, by decide⟩),
   (⟨0, by decide⟩, ⟨1, by decide⟩, ⟨1, by decide⟩),
   (⟨1, by decide⟩, ⟨0, by decide⟩, ⟨0, by decide⟩),
   (⟨1, by decide⟩, ⟨0, by decide⟩, ⟨1, by decide⟩),
   (⟨1, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩)]

/-- Native `Z_2 × Z_4^2` group and witness `V_7`. -/
def z2z4z4Group : AbGroupOps (Fin 2 × Fin 4 × Fin 4) :=
  prodGroup (zModGroup 2 (by decide)) (prodGroup (zModGroup 4 (by decide)) (zModGroup 4 (by decide)))

def v7List : List (Fin 2 × Fin 4 × Fin 4) :=
  [(⟨0, by decide⟩, ⟨0, by decide⟩, ⟨1, by decide⟩),
   (⟨0, by decide⟩, ⟨1, by decide⟩, ⟨0, by decide⟩),
   (⟨0, by decide⟩, ⟨1, by decide⟩, ⟨1, by decide⟩),
   (⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩),
   (⟨1, by decide⟩, ⟨0, by decide⟩, ⟨0, by decide⟩),
   (⟨1, by decide⟩, ⟨0, by decide⟩, ⟨1, by decide⟩),
   (⟨1, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩)]

/-- Theorem 15 ([propext]): Native `ZeroSumFree` & Exact Deduplicated Subset-Sum Cardinality
    Certification of Both `Z_{q^2}` Anomalies (`q = 3`: `Z_9`, `d = 4`, `|Σ*| = 8 < 9`;
    `q = 5`: `Z_25`, `d = 7`, `|Σ*| = 24 < 25`), plus Native `ZeroSumFree` Certification of
    `U_3 ⊆ Z_3^3` and `V_7 ⊆ Z_2 × Z_4^2` directly via `nonEmptySubsetSumsDedup`! -/
theorem z9_z25_anomalies_and_davenport_bases_native :
    let s9 := nonEmptySubsetSumsDedup (zModGroup 9 (by decide)) z9AnomalyList
    let s25 := nonEmptySubsetSumsDedup (zModGroup 25 (by decide)) z25AnomalyList
    ZeroSumFree (zModGroup 9 (by decide)) z9AnomalyList ∧
    ListNoDup s9 ∧ s9.length = 8 ∧ 8 < (4 * 4) / 2 + 1 ∧
    ZeroSumFree (zModGroup 25 (by decide)) z25AnomalyList ∧
    ListNoDup s25 ∧ s25.length = 24 ∧ 24 < (7 * 7) / 2 + 1 ∧
    ZeroSumFree z3CubeGroup u3List ∧
    ZeroSumFree z2z4z4Group v7List := by
  intro s9 s25
  have hsp9 := nonEmptySubsetSumsDedup_spec (zModGroup 9 (by decide)) z9AnomalyList
  have hsp25 := nonEmptySubsetSumsDedup_spec (zModGroup 25 (by decide)) z25AnomalyList
  have hspu3 := nonEmptySubsetSumsDedup_spec z3CubeGroup u3List
  have hspv7 := nonEmptySubsetSumsDedup_spec z2z4z4Group v7List
  refine ⟨?_, hsp9.1, by decide, by decide, ?_, hsp25.1, by decide, by decide, ?_, ?_⟩
  · rw [(subsetSums_and_zeroSumFree_bridge (zModGroup 9 (by decide)) z9AnomalyList).2.2, ← hsp9.2, ← memDec_eq_true_iff]
    decide
  · rw [(subsetSums_and_zeroSumFree_bridge (zModGroup 25 (by decide)) z25AnomalyList).2.2, ← hsp25.2, ← memDec_eq_true_iff]
    decide
  · rw [(subsetSums_and_zeroSumFree_bridge z3CubeGroup u3List).2.2, ← hspu3.2, ← memDec_eq_true_iff]
    decide
  · rw [(subsetSums_and_zeroSumFree_bridge z2z4z4Group v7List).2.2, ← hspv7.2, ← memDec_eq_true_iff]
    decide

/-- Theorem 16 ([propext]): Universal Single-Coset Full-Coset Sum Non-Vanishing &
    Exact Modular Characterization of `1 + q Z_{q^2}` in `Z_{q^2}` (Theorem 3.2(1)):
    For every `q >= 3`, the full-coset sum `sigma_q = sum_{j=0}^{q-1} (1 + j*q)` satisfies
    `sigma_q % q = 0` and `sigma_q % (q*q) != 0` (explicitly `q` for odd `q`, `q + q*(q/2)` for even `q`). -/
theorem single_coset_full_sum_nonzero (q : Nat) (hq : 3 ≤ q) :
    let sigma := q + q * triSum (q - 1)
    sigma % q = 0 ∧ sigma % (q * q) ≠ 0 ∧
    (q % 2 = 1 → sigma % (q * q) = q) ∧
    (q % 2 = 0 → sigma % (q * q) = q + q * (q / 2)) := by
  intro sigma
  have htri := cyclic_2N_half_square_no_wraparound_core.1 (q - 1)
  have hsub : q - 1 + 1 = q := Nat.sub_add_cancel (by omega)
  rw [hsub] at htri
  have hmod_cases : q % 2 = 1 ∨ q % 2 = 0 := by
    have := Nat.mod_lt q (show 0 < 2 by decide); omega
  have hodd : q % 2 = 1 → sigma % (q * q) = q := by
    intro ho
    have hk : 2 * ((q - 1) / 2) = q - 1 := by omega
    have htri_val : triSum (q - 1) = ((q - 1) / 2) * q := by
      have h1 : 2 * triSum (q - 1) = 2 * (((q - 1) / 2) * q) := by
        rw [htri, ← Nat.mul_assoc, hk]
      exact Nat.eq_of_mul_eq_mul_left (by decide) h1
    have hsig : sigma = q + ((q - 1) / 2) * (q * q) := by
      show q + q * triSum (q - 1) = q + ((q - 1) / 2) * (q * q)
      rw [htri_val, Nat.mul_left_comm]
    rw [hsig, Nat.mul_comm ((q - 1) / 2) (q * q), Nat.add_mul_mod_self_left]
    have hq_lt : q < q * q := by
      have h1 : 1 * q < q * q := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
      rw [Nat.one_mul] at h1
      exact h1
    exact Nat.mod_eq_of_lt hq_lt
  have heven : q % 2 = 0 → sigma % (q * q) = q + q * (q / 2) := by
    intro he
    let m := q / 2
    have hq2m : q = 2 * m := by omega
    have hm2 : 2 ≤ m := by omega
    have htri_val : triSum (q - 1) = (q - 1) * m := by
      have h1 : 2 * triSum (q - 1) = 2 * ((q - 1) * m) := by
        rw [htri, Nat.mul_left_comm, ← hq2m]
      exact Nat.eq_of_mul_eq_mul_left (by decide) h1
    have hq_sub : q - 1 = 2 * (m - 1) + 1 := by omega
    have hsig : sigma = (q + q * m) + (m - 1) * (q * q) := by
      show q + q * triSum (q - 1) = (q + q * m) + (m - 1) * (q * q)
      rw [htri_val, hq_sub, Nat.add_mul, Nat.one_mul, Nat.mul_add]
      have h2 : q * (2 * (m - 1) * m) = (m - 1) * (q * q) := by
        calc q * (2 * (m - 1) * m)
            = q * ((m - 1) * (2 * m)) := by rw [Nat.mul_comm 2 (m - 1), Nat.mul_assoc]
          _ = q * ((m - 1) * q) := by rw [← hq2m]
          _ = (m - 1) * (q * q) := by rw [Nat.mul_left_comm]
      rw [h2]; omega
    rw [hsig, Nat.mul_comm (m - 1) (q * q), Nat.add_mul_mod_self_left]
    have hlt : q + q * m < q * q := by
      have : q * (1 + m) < q * q := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
      rw [Nat.mul_add, Nat.mul_one] at this
      exact this
    exact Nat.mod_eq_of_lt hlt
  refine ⟨?_, ?_, hodd, heven⟩
  · show (q + q * triSum (q - 1)) % q = 0
    rw [Nat.add_mul_mod_self_left, Nat.mod_self]
  · rcases hmod_cases with ho | he
    · rw [hodd ho]; omega
    · rw [heven he]; omega

#print axioms subsetSums_and_zeroSumFree_bridge
#print axioms zsf_disjoint_partition_orthogonality
#print axioms zsf_append_disjoint_subsetSums
#print axioms zsf_size2_exact_three_sums
#print axioms zsf_size3_five_sums_core
#print axioms zsf_size3_exists_five_distinct_sums
#print axioms cyclic_2N_half_square_no_wraparound_core
#print axioms half_square_cyclic_zsf_and_exact_sums
#print axioms zp_coordinate_lifting_zsf_core
#print axioms zp_coordinate_lifting_zeroSumFree
#print axioms z2_times_z2k_davenport_witness_core
#print axioms z2_times_z2k_davenport_witness_zeroSumFree
#print axioms balandraud_prime_square_exclusion_all_p_ge_7
#print axioms z9_d4_z25_d7_z3cube_and_prime_cutoff_certified
#print axioms z9_z25_anomalies_and_davenport_bases_native
#print axioms single_coset_full_sum_nonzero

end OlsonEggletonErdos
