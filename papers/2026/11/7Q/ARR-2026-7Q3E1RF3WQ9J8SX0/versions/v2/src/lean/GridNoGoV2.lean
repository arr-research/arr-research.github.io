/-
  GridNoGoV2.lean
  Standalone zero-dependency Lean 4.36.0 formalization for ARR-2026-7Q3E1RF3WQ9J8SX0 v2:
    "Normal and Misère Graph NoGo in Standalone Lean 4: Liberty Mechanics,
     Infinite-Family Mirror-Pairing, Repaired Checkerboard Reserve Bounds,
     Linear Coins-are-Lava Margin, and Exact Small-Graph Certificates"

  Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
  License: MIT
  Dependencies: Lean 4.36.0 core ONLY (zero Mathlib imports, zero unproved goals,
                zero native_decide, zero partial functions, zero custom axioms).
-/

namespace GridNoGoV2

/-! ==========================================================================
    CORE LIST HELPERS (ZERO MATHLIB)
    ========================================================================== -/

private theorem list_any_ext {α : Type} (l : List α) (f g : α → Bool)
    (h : ∀ x ∈ l, f x = g x) : l.any f = l.any g := by
  induction l with
  | nil => rfl
  | cons a tl ih =>
    simp only [List.any_cons, h a (List.mem_cons_self ..),
               ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

private theorem list_all_ext {α : Type} (l : List α) (f g : α → Bool)
    (h : ∀ x ∈ l, f x = g x) : l.all f = l.all g := by
  induction l with
  | nil => rfl
  | cons a tl ih =>
    simp only [List.all_cons, h a (List.mem_cons_self ..),
               ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

private theorem list_countP_ext {α : Type} (l : List α) (f g : α → Bool)
    (h : ∀ x ∈ l, f x = g x) : l.countP f = l.countP g := by
  induction l with
  | nil => rfl
  | cons a tl ih =>
    simp only [List.countP_cons, h a (List.mem_cons_self ..),
               ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

/-! ==========================================================================
    PILLAR 1: SIMPLE GRAPHS, LIBERTIES, NOGO LEGALITY, AND SYMMETRIES
    ========================================================================== -/

/-- Finite simple undirected loopless graph on vertex set `Fin n`. -/
structure SimpleGraph (n : Nat) where
  adj : Fin n → Fin n → Bool
  symm : ∀ u v : Fin n, adj u v = adj v u
  loopless : ∀ u : Fin n, adj u u = false

/-- Stone state on each vertex of a NoGo board. -/
inductive Color : Type where
  | empty : Color
  | black : Color
  | white : Color
  deriving DecidableEq, Repr

/-- Swap Black and White while fixing empty vertices. -/
def flipColor : Color → Color
  | .empty => .empty
  | .black => .white
  | .white => .black

theorem flipColor_invol (c : Color) : flipColor (flipColor c) = c := by
  cases c <;> rfl

theorem flipColor_eq_empty_iff (c : Color) : (flipColor c == .empty) = (c == .empty) := by
  cases c <;> rfl

/-- Board configuration assigning a color to each vertex `Fin n`. -/
abbrev Board (n : Nat) := Fin n → Color

def emptyBoard (n : Nat) : Board n := fun _ => .empty

def place {n : Nat} (b : Board n) (v : Fin n) (c : Color) : Board n :=
  fun u => if u = v then c else b u

def flipBoard {n : Nat} (b : Board n) : Board n :=
  fun u => flipColor (b u)

theorem flipBoard_invol {n : Nat} (b : Board n) : flipBoard (flipBoard b) = b := by
  funext u; exact flipColor_invol (b u)

theorem flipBoard_place {n : Nat} (b : Board n) (v : Fin n) (c : Color) :
    flipBoard (place b v c) = place (flipBoard b) v (flipColor c) := by
  funext u
  simp only [flipBoard, place]
  split <;> rfl

/-- Exact number of empty vertices on a board. -/
def emptyCount {n : Nat} (b : Board n) : Nat :=
  (List.finRange n).countP (fun u => b u == .empty)

/-- Bounded same-color reachability in at most `k` edges. -/
def sameColorReach {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) :
    Nat → Fin n → Fin n → Bool
  | 0, u, v => u == v
  | k + 1, u, v =>
    (u == v) || (List.finRange n).any (fun w =>
      G.adj u w && (b w == c) && sameColorReach G b c k w v)

/-- Vertex `u` has a liberty on board `b`: empty vertices trivially have a liberty;
    an occupied vertex `u` has a liberty iff some vertex `w` in its same-color
    connected component (reachable in `≤ n` steps) is adjacent to an empty vertex `e`. -/
def hasLiberty {n : Nat} (G : SimpleGraph n) (b : Board n) (u : Fin n) : Bool :=
  if b u == .empty then
    true
  else
    (List.finRange n).any (fun w =>
      sameColorReach G b (b u) n u w &&
      (List.finRange n).any (fun e => G.adj w e && (b e == .empty)))

/-- A NoGo board position is legal iff EVERY occupied stone has at least one liberty. -/
def isLegalBoard {n : Nat} (G : SimpleGraph n) (b : Board n) : Bool :=
  (List.finRange n).all (fun u => hasLiberty G b u)

/-- A NoGo move `(c, v)` is legal iff `c` is non-empty, vertex `v` is currently empty,
    and placing `c` at `v` keeps EVERY stone on the board alive (no-suicide AND no-capture). -/
def isLegalMove {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) (v : Fin n) : Bool :=
  (c != .empty) && (b v == .empty) && isLegalBoard G (place b v c)

/-- Theorem 1: The empty board is legal on every finite simple graph `G`. -/
theorem emptyBoard_isLegal {n : Nat} (G : SimpleGraph n) :
    isLegalBoard G (emptyBoard n) = true := by
  simp only [isLegalBoard, List.all_eq_true]
  intro u _
  simp [hasLiberty, emptyBoard]

/-- Theorem 2 (No Full Board in Graph NoGo):
    On any nonempty graph (`n ≥ 1`), a completely filled board is NEVER legal;
    every legal position retains at least one empty vertex. -/
theorem fullBoard_never_legal {n : Nat} (hn : 1 ≤ n) (G : SimpleGraph n) (b : Board n)
    (hfull : ∀ u : Fin n, b u ≠ .empty) :
    isLegalBoard G b = false := by
  have h0 : (⟨0, by omega⟩ : Fin n) ∈ List.finRange n := List.mem_finRange _
  have hlib : hasLiberty G b ⟨0, by omega⟩ = false := by
    have hne : (b ⟨0, by omega⟩ == .empty) = false := by
      cases hc : b ⟨0, by omega⟩ with
      | empty => exact absurd hc (hfull ⟨0, by omega⟩)
      | black => rfl
      | white => rfl
    simp only [hasLiberty, hne, Bool.false_eq_true, ↓reduceIte, List.any_eq_false]
    intro w _
    simp only [Bool.and_eq_true, not_and]
    intro _
    simp only [List.any_eq_true, not_exists, not_and, Bool.and_eq_true]
    intro e _ _ he
    exact hfull e (beq_iff_eq.mp he)
  cases h : isLegalBoard G b with
  | false => rfl
  | true =>
    simp only [isLegalBoard, List.all_eq_true] at h
    have := h ⟨0, by omega⟩ h0
    rw [hlib] at this
    cases this

private theorem countP_place_empty {n : Nat} (l : List (Fin n)) (b : Board n) (v : Fin n) (c : Color)
    (hc : c ≠ .empty) (hv : b v = .empty) (hnd : l.Nodup) (hmem : v ∈ l) :
    l.countP (fun u => place b v c u == .empty) + 1 = l.countP (fun u => b u == .empty) := by
  induction l with
  | nil => cases hmem
  | cons a tl ih =>
    simp only [List.nodup_cons] at hnd
    rcases hnd with ⟨hnotmem, hnd_tl⟩
    simp only [List.countP_cons]
    by_cases hav : a = v
    · subst hav
      have hpc : (place b a c a == .empty) = false := by
        simp only [place, ↓reduceIte]
        cases c with
        | empty => exact absurd rfl hc
        | black => rfl
        | white => rfl
      have hba : (b a == .empty) = true := beq_iff_eq.mpr hv
      have htl_eq : tl.countP (fun u => place b a c u == .empty) =
          tl.countP (fun u => b u == .empty) := by
        apply list_countP_ext
        intro x hx
        have hxa : x ≠ a := fun h => hnotmem (h ▸ hx)
        simp [place, hxa]
      rw [hpc, hba, htl_eq]
      simp
    · have hmem_tl : v ∈ tl := by
        cases hmem with
        | head => exact absurd rfl hav
        | tail _ h => exact h
      have hpa : (place b v c a == .empty) = (b a == .empty) := by
        simp [place, hav]
      rw [hpa]
      have hrec := ih hnd_tl hmem_tl
      cases (b a == .empty) <;> simp <;> omega

/-- Theorem 3: Every legal NoGo move strictly decreases the empty-vertex count by 1. -/
theorem legalMove_decreases_emptyCount {n : Nat} (G : SimpleGraph n) (b : Board n)
    (c : Color) (v : Fin n) (h : isLegalMove G b c v = true) :
    emptyCount (place b v c) + 1 = emptyCount b := by
  simp only [isLegalMove, Bool.and_eq_true, bne_iff_ne, beq_iff_eq] at h
  rcases h with ⟨⟨hc, hv⟩, _⟩
  exact countP_place_empty (List.finRange n) b v c hc hv (List.nodup_finRange n) (List.mem_finRange v)

private theorem sameColorReach_flip {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (k : Nat) (u v : Fin n) :
    sameColorReach G (flipBoard b) (flipColor c) k u v = sameColorReach G b c k u v := by
  induction k generalizing u with
  | zero => rfl
  | succ k ih =>
    simp only [sameColorReach]
    congr 1
    apply list_any_ext
    intro w _
    have hbw : (flipBoard b w == flipColor c) = (b w == c) := by
      simp only [flipBoard]
      cases b w <;> cases c <;> rfl
    rw [hbw, ih w]

private theorem isLegalBoard_flip {n : Nat} (G : SimpleGraph n) (b : Board n) :
    isLegalBoard G (flipBoard b) = isLegalBoard G b := by
  simp only [isLegalBoard]
  apply list_all_ext
  intro u _
  simp only [hasLiberty, flipBoard, flipColor_eq_empty_iff]
  split
  · rfl
  · apply list_any_ext
    intro w _
    rw [sameColorReach_flip]

/-- Theorem 4 (Exact Black/White Color Symmetry):
    Swapping Black and White leaves board legality, move legality, and empty count invariant. -/
theorem legalMove_color_symmetry {n : Nat} (G : SimpleGraph n) (b : Board n)
    (c : Color) (v : Fin n) :
    isLegalBoard G (flipBoard b) = isLegalBoard G b ∧
    isLegalMove G (flipBoard b) (flipColor c) v = isLegalMove G b c v ∧
    emptyCount (flipBoard b) = emptyCount b := by
  refine ⟨isLegalBoard_flip G b, ?_, ?_⟩
  · simp only [isLegalMove, ← flipBoard_place, isLegalBoard_flip]
    have h1 : (flipColor c != .empty) = (c != .empty) := by cases c <;> rfl
    have h2 : (flipBoard b v == .empty) = (b v == .empty) := flipColor_eq_empty_iff (b v)
    rw [h1, h2]
  · simp only [emptyCount]
    apply list_countP_ext
    intro u _
    exact flipColor_eq_empty_iff (b u)

/-- Explicit graph isomorphism between `SimpleGraph n` and `SimpleGraph m`. -/
structure GraphIso {n m : Nat} (G : SimpleGraph n) (H : SimpleGraph m) where
  toFun : Fin n → Fin m
  invFun : Fin m → Fin n
  left_inv : ∀ u, invFun (toFun u) = u
  right_inv : ∀ v, toFun (invFun v) = v
  map_adj : ∀ u v, H.adj (toFun u) (toFun v) = G.adj u v

def transportBoard {n m : Nat} {G : SimpleGraph n} {H : SimpleGraph m}
    (π : GraphIso G H) (b : Board n) : Board m :=
  fun y => b (π.invFun y)

private theorem any_finRange_iso {n m : Nat} {G : SimpleGraph n} {H : SimpleGraph m}
    (π : GraphIso G H) (p : Fin m → Bool) :
    (List.finRange m).any p = (List.finRange n).any (fun x => p (π.toFun x)) := by
  apply Bool.eq_iff_iff.mpr
  simp only [List.any_eq_true]
  constructor
  · rintro ⟨y, _, hy⟩
    refine ⟨π.invFun y, List.mem_finRange _, ?_⟩
    rw [π.right_inv y]; exact hy
  · rintro ⟨x, _, hx⟩
    exact ⟨π.toFun x, List.mem_finRange _, hx⟩

private theorem all_finRange_iso {n m : Nat} {G : SimpleGraph n} {H : SimpleGraph m}
    (π : GraphIso G H) (p : Fin m → Bool) :
    (List.finRange m).all p = (List.finRange n).all (fun x => p (π.toFun x)) := by
  apply Bool.eq_iff_iff.mpr
  simp only [List.all_eq_true]
  constructor
  · intro h x _
    exact h (π.toFun x) (List.mem_finRange _)
  · intro h y _
    have := h (π.invFun y) (List.mem_finRange _)
    rw [π.right_inv y] at this
    exact this

private theorem sameColorReach_iso {n : Nat} {G H : SimpleGraph n} (π : GraphIso G H)
    (b : Board n) (c : Color) (k : Nat) (u v : Fin n) :
    sameColorReach H (transportBoard π b) c k (π.toFun u) (π.toFun v) =
    sameColorReach G b c k u v := by
  induction k generalizing u with
  | zero =>
    simp only [sameColorReach]
    apply Bool.eq_iff_iff.mpr
    simp only [beq_iff_eq]
    constructor
    · intro h; have := congrArg π.invFun h; rw [π.left_inv, π.left_inv] at this; exact this
    · intro h; rw [h]
  | succ k ih =>
    simp only [sameColorReach]
    have hbeq : (π.toFun u == π.toFun v) = (u == v) := by
      apply Bool.eq_iff_iff.mpr
      simp only [beq_iff_eq]
      constructor
      · intro h; have := congrArg π.invFun h; rw [π.left_inv, π.left_inv] at this; exact this
      · intro h; rw [h]
    rw [hbeq]
    congr 1
    rw [any_finRange_iso π]
    apply list_any_ext
    intro w _
    simp only [transportBoard, π.map_adj, π.left_inv, ih w]

/-- Theorem 5 (Isomorphism Equivariance of Board and Move Legality):
    Every graph isomorphism `π : GraphIso G H` preserves `isLegalBoard` and `isLegalMove`. -/
theorem legalMove_iso_equivariance {n : Nat} {G H : SimpleGraph n} (π : GraphIso G H)
    (b : Board n) (c : Color) (v : Fin n) :
    isLegalBoard H (transportBoard π b) = isLegalBoard G b ∧
    isLegalMove H (transportBoard π b) c (π.toFun v) = isLegalMove G b c v := by
  have hboard : ∀ (b' : Board n), isLegalBoard H (transportBoard π b') = isLegalBoard G b' := by
    intro b'
    simp only [isLegalBoard]
    rw [all_finRange_iso π]
    apply list_all_ext
    intro u _
    simp only [hasLiberty, transportBoard, π.left_inv]
    split
    · rfl
    · rw [any_finRange_iso π]
      apply list_any_ext
      intro w _
      rw [sameColorReach_iso π]
      congr 1
      rw [any_finRange_iso π]
      apply list_any_ext
      intro e _
      simp only [π.map_adj, π.left_inv]
  refine ⟨hboard b, ?_⟩
  have hplace : place (transportBoard π b) (π.toFun v) c = transportBoard π (place b v c) := by
    funext y
    simp only [place, transportBoard]
    by_cases hy : y = π.toFun v
    · subst hy; rw [π.left_inv]; simp
    · have hinv : π.invFun y ≠ v := by
        intro h; apply hy; rw [← h, π.right_inv]
      simp [hy, hinv]
  simp only [isLegalMove, hplace, hboard, transportBoard, π.left_inv]

/-! --- Graph Walk Cycle-Removal Lemma & Disjoint-Union Legality Factorization --- -/

private theorem sameColorReach_mono {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (k : Nat) (u v : Fin n) (h : sameColorReach G b c k u v = true) :
    sameColorReach G b c (k + 1) u v = true := by
  induction k generalizing u with
  | zero =>
    simp only [sameColorReach, beq_iff_eq] at h
    simp [sameColorReach, h]
  | succ k ih =>
    unfold sameColorReach at h ⊢
    simp only [Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true] at h ⊢
    rcases h with hEq | ⟨w, hw, ⟨hadj, hbw⟩, hreach⟩
    · exact Or.inl hEq
    · exact Or.inr ⟨w, hw, ⟨hadj, hbw⟩, ih w hreach⟩

private theorem sameColorReach_le_mono {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    {k1 k2 : Nat} (hle : k1 ≤ k2) (u v : Fin n) (h : sameColorReach G b c k1 u v = true) :
    sameColorReach G b c k2 u v = true := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hle
  clear hle
  induction d with
  | zero => exact h
  | succ d ih => exact sameColorReach_mono G b c (k1 + d) u v ih

/-- Explicit list-indexed same-color walk from `u` to `v` traversing vertices in `p`. -/
def HasWalk {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) :
    Fin n → Fin n → List (Fin n) → Prop
  | u, v, [] => u = v
  | u, v, w :: rest => G.adj u w = true ∧ b w = c ∧ HasWalk G b c w v rest

private theorem reach_to_walk {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (k : Nat) (u v : Fin n) (h : sameColorReach G b c k u v = true) :
    ∃ p : List (Fin n), HasWalk G b c u v p := by
  induction k generalizing u with
  | zero =>
    simp only [sameColorReach, beq_iff_eq] at h
    exact ⟨[], h⟩
  | succ k ih =>
    unfold sameColorReach at h
    simp only [Bool.or_eq_true, beq_iff_eq, List.any_eq_true, Bool.and_eq_true] at h
    rcases h with hEq | ⟨w, _, ⟨hadj, hbw⟩, hreach⟩
    · exact ⟨[], hEq⟩
    · obtain ⟨p, hp⟩ := ih w hreach
      exact ⟨w :: p, hadj, hbw, hp⟩

private theorem walk_to_reach {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (p : List (Fin n)) (u v : Fin n) (h : HasWalk G b c u v p) :
    sameColorReach G b c p.length u v = true := by
  induction p generalizing u with
  | nil =>
    simp only [HasWalk] at h
    simp [sameColorReach, h]
  | cons w rest ih =>
    rcases h with ⟨hadj, hbw, hrest⟩
    simp only [List.length_cons, sameColorReach, Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true]
    exact Or.inr ⟨w, List.mem_finRange w, ⟨hadj, beq_iff_eq.mpr hbw⟩, ih w hrest⟩

private theorem walk_drop_prefix_nodup {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (p : List (Fin n)) (u v x : Fin n) (hnd : p.Nodup)
    (hw : HasWalk G b c u v p) (hx : x ∈ p) :
    ∃ q : List (Fin n), q.Nodup ∧ x ∉ q ∧ HasWalk G b c x v q := by
  induction p generalizing u with
  | nil => cases hx
  | cons w rest ih =>
    simp only [List.nodup_cons] at hnd
    rcases hnd with ⟨hwnot, hnd_rest⟩
    rcases hw with ⟨_, _, hrest⟩
    cases hx with
    | head => exact ⟨rest, hnd_rest, hwnot, hrest⟩
    | tail _ hmem => exact ih w hnd_rest hrest hmem

private theorem walk_to_nodup {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (p : List (Fin n)) (u v : Fin n) (hw : HasWalk G b c u v p) :
    ∃ q : List (Fin n), q.Nodup ∧ HasWalk G b c u v q := by
  induction p generalizing u with
  | nil => exact ⟨[], List.nodup_nil, hw⟩
  | cons w rest ih =>
    rcases hw with ⟨hadj, hbw, hrest⟩
    obtain ⟨q, hqnd, hqw⟩ := ih w hrest
    by_cases hmem : w ∈ q
    · obtain ⟨q', hq'nd, hwnot, hq'w⟩ := walk_drop_prefix_nodup G b c q w v w hqnd hqw hmem
      exact ⟨w :: q', List.nodup_cons.mpr ⟨hwnot, hq'nd⟩, hadj, hbw, hq'w⟩
    · exact ⟨w :: q, List.nodup_cons.mpr ⟨hmem, hqnd⟩, hadj, hbw, hqw⟩

private theorem nodup_length_le_subset {α : Type} [DecidableEq α] :
    ∀ (l1 l2 : List α), l1.Nodup → (∀ x ∈ l1, x ∈ l2) → l1.length ≤ l2.length
  | [], _, _, _ => Nat.zero_le _
  | a :: tl, l2, hnd, hsub => by
    simp only [List.nodup_cons] at hnd
    rcases hnd with ⟨hanot, hnd_tl⟩
    have ha : a ∈ l2 := hsub a (List.mem_cons_self ..)
    have hsub' : ∀ x ∈ tl, x ∈ l2.erase a := by
      intro x hx
      have hxa : x ≠ a := fun h => hanot (h ▸ hx)
      exact (List.mem_erase_of_ne hxa).mpr (hsub x (List.mem_cons_of_mem a hx))
    have ih := nodup_length_le_subset tl (l2.erase a) hnd_tl hsub'
    have herase : (l2.erase a).length + 1 = l2.length := by
      have h1 := List.length_erase_of_mem ha
      have hpos : 1 ≤ l2.length := by
        cases l2 with
        | nil => cases ha
        | cons _ _ => simp
      omega
    simp only [List.length_cons]
    omega

private theorem sameColorReach_le_n {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (k : Nat) (u v : Fin n) (h : sameColorReach G b c k u v = true) :
    sameColorReach G b c n u v = true := by
  obtain ⟨p, hp⟩ := reach_to_walk G b c k u v h
  obtain ⟨q, hqnd, hqw⟩ := walk_to_nodup G b c p u v hp
  have hlen : q.length ≤ n := by
    have h1 := nodup_length_le_subset q (List.finRange n) hqnd (fun x _ => List.mem_finRange x)
    simpa [List.length_finRange] using h1
  exact sameColorReach_le_mono G b c hlen u v (walk_to_reach G b c q u v hqw)

/-- Disjoint union of `G₁` on `Fin n₁` and `G₂` on `Fin n₂` over vertex set `Fin (n₁ + n₂)`. -/
def disjointUnion {n1 n2 : Nat} (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) :
    SimpleGraph (n1 + n2) where
  adj u v :=
    if hu : u.val < n1 then
      if hv : v.val < n1 then G1.adj ⟨u.val, hu⟩ ⟨v.val, hv⟩ else false
    else
      if hv : v.val < n1 then false else G2.adj ⟨u.val - n1, by omega⟩ ⟨v.val - n1, by omega⟩
  symm u v := by
    by_cases hu : u.val < n1 <;> by_cases hv : v.val < n1
    · simp only [hu, hv, ↓reduceDIte]; exact G1.symm _ _
    · simp [hu, hv]
    · simp [hu, hv]
    · simp only [hu, hv, ↓reduceDIte]; exact G2.symm _ _
  loopless u := by
    by_cases hu : u.val < n1
    · simp only [hu, ↓reduceDIte]; exact G1.loopless _
    · simp only [hu, ↓reduceDIte]; exact G2.loopless _

def inlFin {n1 n2 : Nat} (u : Fin n1) : Fin (n1 + n2) := ⟨u.val, by omega⟩
def inrFin {n1 n2 : Nat} (v : Fin n2) : Fin (n1 + n2) := ⟨n1 + v.val, by omega⟩

def leftBoard {n1 n2 : Nat} (b : Board (n1 + n2)) : Board n1 := fun u => b (inlFin u)
def rightBoard {n1 n2 : Nat} (b : Board (n1 + n2)) : Board n2 := fun v => b (inrFin v)

private theorem sameColorReach_disjoint_stay_left {n1 n2 : Nat}
    (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) (b : Board (n1 + n2)) (c : Color)
    (k : Nat) (u : Fin n1) (w : Fin (n1 + n2))
    (h : sameColorReach (disjointUnion G1 G2) b c k (inlFin u) w = true) :
    w.val < n1 := by
  induction k generalizing u with
  | zero =>
    simp only [sameColorReach, beq_iff_eq] at h
    rw [← h]; exact u.isLt
  | succ k ih =>
    unfold sameColorReach at h
    simp only [Bool.or_eq_true, beq_iff_eq, List.any_eq_true, Bool.and_eq_true] at h
    rcases h with hEq | ⟨z, _, ⟨hadj, _⟩, hreach⟩
    · rw [← hEq]; exact u.isLt
    · simp only [disjointUnion, inlFin, u.isLt, ↓reduceDIte] at hadj
      by_cases hz : z.val < n1
      · have hz_eq : z = inlFin ⟨z.val, hz⟩ := Fin.ext rfl
        rw [hz_eq] at hreach
        exact ih ⟨z.val, hz⟩ hreach
      · simp [hz] at hadj

private theorem sameColorReach_disjoint_stay_right {n1 n2 : Nat}
    (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) (b : Board (n1 + n2)) (c : Color)
    (k : Nat) (u : Fin n2) (w : Fin (n1 + n2))
    (h : sameColorReach (disjointUnion G1 G2) b c k (inrFin u) w = true) :
    ¬ (w.val < n1) := by
  induction k generalizing u with
  | zero =>
    simp only [sameColorReach, beq_iff_eq] at h
    rw [← h]; simp [inrFin]
  | succ k ih =>
    unfold sameColorReach at h
    simp only [Bool.or_eq_true, beq_iff_eq, List.any_eq_true, Bool.and_eq_true] at h
    rcases h with hEq | ⟨z, _, ⟨hadj, _⟩, hreach⟩
    · rw [← hEq]; simp [inrFin]
    · have hnot : ¬ ((inrFin (n1 := n1) u).val < n1) := by simp [inrFin]
      simp only [disjointUnion, hnot, ↓reduceDIte] at hadj
      by_cases hz : z.val < n1
      · simp [hz] at hadj
      · have hz_eq : z = inrFin ⟨z.val - n1, by omega⟩ := by apply Fin.ext; simp [inrFin]; omega
        rw [hz_eq] at hreach
        exact ih ⟨z.val - n1, by omega⟩ hreach

private theorem sameColorReach_disjoint_left_eq {n1 n2 : Nat}
    (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) (b : Board (n1 + n2)) (c : Color)
    (k : Nat) (u v : Fin n1) :
    sameColorReach (disjointUnion G1 G2) b c k (inlFin u) (inlFin v) =
    sameColorReach G1 (leftBoard b) c k u v := by
  induction k generalizing u with
  | zero =>
    simp only [sameColorReach]
    apply Bool.eq_iff_iff.mpr
    simp only [beq_iff_eq, inlFin, Fin.mk.injEq]
    constructor
    · intro h; exact Fin.ext h
    · intro h; exact congrArg Fin.val h
  | succ k ih =>
    simp only [sameColorReach]
    have hbeq : (inlFin (n2 := n2) u == inlFin v) = (u == v) := by
      apply Bool.eq_iff_iff.mpr
      simp only [beq_iff_eq, inlFin, Fin.mk.injEq]
      constructor
      · intro h; exact Fin.ext h
      · intro h; exact congrArg Fin.val h
    rw [hbeq]
    congr 1
    apply Bool.eq_iff_iff.mpr
    simp only [List.any_eq_true, Bool.and_eq_true]
    constructor
    · rintro ⟨w, _, ⟨hadj, hbw⟩, hreach⟩
      simp only [disjointUnion, inlFin, u.isLt, ↓reduceDIte] at hadj
      by_cases hw : w.val < n1
      · simp only [hw, ↓reduceDIte] at hadj
        have hw_eq : w = inlFin ⟨w.val, hw⟩ := Fin.ext rfl
        rw [hw_eq] at hbw hreach
        rw [ih ⟨w.val, hw⟩] at hreach
        exact ⟨⟨w.val, hw⟩, List.mem_finRange _, ⟨hadj, hbw⟩, hreach⟩
      · simp [hw] at hadj
    · rintro ⟨w, _, ⟨hadj, hbw⟩, hreach⟩
      refine ⟨inlFin w, List.mem_finRange _, ⟨?_, hbw⟩, ?_⟩
      · simp only [disjointUnion, inlFin, u.isLt, w.isLt, ↓reduceDIte]; exact hadj
      · rw [ih w]; exact hreach

private theorem sameColorReach_disjoint_right_eq {n1 n2 : Nat}
    (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) (b : Board (n1 + n2)) (c : Color)
    (k : Nat) (u v : Fin n2) :
    sameColorReach (disjointUnion G1 G2) b c k (inrFin u) (inrFin v) =
    sameColorReach G2 (rightBoard b) c k u v := by
  induction k generalizing u with
  | zero =>
    simp only [sameColorReach]
    apply Bool.eq_iff_iff.mpr
    simp only [beq_iff_eq, inrFin, Fin.mk.injEq]
    constructor
    · intro h; apply Fin.ext; omega
    · intro h; rw [h]
  | succ k ih =>
    simp only [sameColorReach]
    have hbeq : (inrFin (n1 := n1) u == inrFin v) = (u == v) := by
      apply Bool.eq_iff_iff.mpr
      simp only [beq_iff_eq, inrFin, Fin.mk.injEq]
      constructor
      · intro h; apply Fin.ext; omega
      · intro h; rw [h]
    rw [hbeq]
    congr 1
    apply Bool.eq_iff_iff.mpr
    simp only [List.any_eq_true, Bool.and_eq_true]
    constructor
    · rintro ⟨w, _, ⟨hadj, hbw⟩, hreach⟩
      have hu : ¬ ((inrFin (n1 := n1) u).val < n1) := by simp [inrFin]
      simp only [disjointUnion, hu, ↓reduceDIte] at hadj
      by_cases hw : w.val < n1
      · simp [hw] at hadj
      · simp only [hw, ↓reduceDIte] at hadj
        have hw_eq : w = inrFin ⟨w.val - n1, by omega⟩ := by apply Fin.ext; simp [inrFin]; omega
        have hu_sub : (⟨(inrFin (n1 := n1) u).val - n1, by simp [inrFin]⟩ : Fin n2) = u := by
          apply Fin.ext; simp [inrFin]
        rw [hu_sub] at hadj
        rw [hw_eq] at hbw hreach
        rw [ih ⟨w.val - n1, by omega⟩] at hreach
        exact ⟨⟨w.val - n1, by omega⟩, List.mem_finRange _, ⟨hadj, hbw⟩, hreach⟩
    · rintro ⟨w, _, ⟨hadj, hbw⟩, hreach⟩
      refine ⟨inrFin w, List.mem_finRange _, ⟨?_, hbw⟩, ?_⟩
      · have hu : ¬ ((inrFin (n1 := n1) u).val < n1) := by simp [inrFin]
        have hw : ¬ ((inrFin (n1 := n1) w).val < n1) := by simp [inrFin]
        simp only [disjointUnion, hu, hw, ↓reduceDIte]
        have hu_sub : (⟨(inrFin (n1 := n1) u).val - n1, by simp [inrFin]⟩ : Fin n2) = u := by
          apply Fin.ext; simp [inrFin]
        have hw_sub : (⟨(inrFin (n1 := n1) w).val - n1, by simp [inrFin]⟩ : Fin n2) = w := by
          apply Fin.ext; simp [inrFin]
        rw [hu_sub, hw_sub]; exact hadj
      · rw [ih w]; exact hreach

private theorem hasLiberty_disjoint_left {n1 n2 : Nat}
    (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) (b : Board (n1 + n2)) (u : Fin n1) :
    hasLiberty (disjointUnion G1 G2) b (inlFin u) = hasLiberty G1 (leftBoard b) u := by
  unfold hasLiberty
  split
  · rename_i h1
    split
    · rfl
    · rename_i h2; exact absurd h1 h2
  · rename_i h1
    split
    · rename_i h2; exact absurd h2 h1
    · apply Bool.eq_iff_iff.mpr
      simp only [List.any_eq_true, Bool.and_eq_true]
      constructor
      · rintro ⟨w, _, hreach, e, _, hadj, he⟩
        have hw := sameColorReach_disjoint_stay_left G1 G2 b (b (inlFin u)) (n1 + n2) u w hreach
        have hw_eq : w = inlFin ⟨w.val, hw⟩ := Fin.ext rfl
        rw [hw_eq] at hreach hadj
        rw [sameColorReach_disjoint_left_eq] at hreach
        have hreach1 := sameColorReach_le_n G1 (leftBoard b) (b (inlFin u)) (n1 + n2) u ⟨w.val, hw⟩ hreach
        simp only [disjointUnion, inlFin, hw, ↓reduceDIte] at hadj
        by_cases hev : e.val < n1
        · simp only [hev, ↓reduceDIte] at hadj
          have he_eq : e = inlFin ⟨e.val, hev⟩ := Fin.ext rfl
          rw [he_eq] at he
          exact ⟨⟨w.val, hw⟩, List.mem_finRange _, hreach1, ⟨e.val, hev⟩, List.mem_finRange _, hadj, he⟩
        · simp [hev] at hadj
      · rintro ⟨w, _, hreach, e, _, hadj, he⟩
        refine ⟨inlFin w, List.mem_finRange _, ?_, inlFin e, List.mem_finRange _, ?_, he⟩
        · rw [sameColorReach_disjoint_left_eq]
          exact sameColorReach_le_mono G1 (leftBoard b) (b (inlFin u)) (Nat.le_add_right n1 n2) u w hreach
        · simp only [disjointUnion, inlFin, w.isLt, e.isLt, ↓reduceDIte]; exact hadj

private theorem hasLiberty_disjoint_right {n1 n2 : Nat}
    (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) (b : Board (n1 + n2)) (u : Fin n2) :
    hasLiberty (disjointUnion G1 G2) b (inrFin u) = hasLiberty G2 (rightBoard b) u := by
  unfold hasLiberty
  split
  · rename_i h1
    split
    · rfl
    · rename_i h2; exact absurd h1 h2
  · rename_i h1
    split
    · rename_i h2; exact absurd h2 h1
    · apply Bool.eq_iff_iff.mpr
      simp only [List.any_eq_true, Bool.and_eq_true]
      constructor
      · rintro ⟨w, _, hreach, e, _, hadj, he⟩
        have hw := sameColorReach_disjoint_stay_right G1 G2 b (b (inrFin u)) (n1 + n2) u w hreach
        have hw_eq : w = inrFin ⟨w.val - n1, by omega⟩ := by apply Fin.ext; simp [inrFin]; omega
        rw [hw_eq] at hreach hadj
        rw [sameColorReach_disjoint_right_eq] at hreach
        have hreach2 := sameColorReach_le_n G2 (rightBoard b) (b (inrFin u)) (n1 + n2) u ⟨w.val - n1, by omega⟩ hreach
        have hw_not : ¬ ((inrFin (n1 := n1) (⟨w.val - n1, by omega⟩ : Fin n2)).val < n1) := by simp [inrFin]
        simp only [disjointUnion, hw_not, ↓reduceDIte] at hadj
        by_cases hev : e.val < n1
        · simp [hev] at hadj
        · simp only [hev, ↓reduceDIte] at hadj
          have he_eq : e = inrFin ⟨e.val - n1, by omega⟩ := by apply Fin.ext; simp [inrFin]; omega
          rw [he_eq] at he
          let w2 : Fin n2 := ⟨w.val - n1, by omega⟩
          let e2 : Fin n2 := ⟨e.val - n1, by omega⟩
          have hw_sub : (⟨(inrFin (n1 := n1) w2).val - n1, by simp [inrFin]⟩ : Fin n2) = w2 := by
            apply Fin.ext; simp [inrFin]
          rw [hw_sub] at hadj
          exact ⟨w2, List.mem_finRange _, hreach2, e2, List.mem_finRange _, hadj, he⟩
      · rintro ⟨w, _, hreach, e, _, hadj, he⟩
        refine ⟨inrFin w, List.mem_finRange _, ?_, inrFin e, List.mem_finRange _, ?_, he⟩
        · rw [sameColorReach_disjoint_right_eq]
          exact sameColorReach_le_mono G2 (rightBoard b) (b (inrFin u)) (Nat.le_add_left n2 n1) u w hreach
        · have hw : ¬ ((inrFin (n1 := n1) w).val < n1) := by simp [inrFin]
          have hev : ¬ ((inrFin (n1 := n1) e).val < n1) := by simp [inrFin]
          simp only [disjointUnion, hw, hev, ↓reduceDIte]
          have hw_sub : (⟨(inrFin (n1 := n1) w).val - n1, by simp [inrFin]⟩ : Fin n2) = w := by
            apply Fin.ext; simp [inrFin]
          have he_sub : (⟨(inrFin (n1 := n1) e).val - n1, by simp [inrFin]⟩ : Fin n2) = e := by
            apply Fin.ext; simp [inrFin]
          rw [hw_sub, he_sub]; exact hadj

/-- Theorem 6 (Exact Disjoint-Union Legality Factorization):
    A board on `disjointUnion G₁ G₂` is legal iff its left restriction is legal on `G₁`
    AND its right restriction is legal on `G₂`. -/
theorem disjointUnion_legality_factorization {n1 n2 : Nat}
    (G1 : SimpleGraph n1) (G2 : SimpleGraph n2) (b : Board (n1 + n2)) :
    isLegalBoard (disjointUnion G1 G2) b =
      (isLegalBoard G1 (leftBoard b) && isLegalBoard G2 (rightBoard b)) := by
  apply Bool.eq_iff_iff.mpr
  simp only [isLegalBoard, Bool.and_eq_true, List.all_eq_true]
  constructor
  · intro h
    constructor
    · intro u _
      have := h (inlFin u) (List.mem_finRange _)
      rw [hasLiberty_disjoint_left] at this; exact this
    · intro v _
      have := h (inrFin v) (List.mem_finRange _)
      rw [hasLiberty_disjoint_right] at this; exact this
  · rintro ⟨h1, h2⟩ x _
    by_cases hx : x.val < n1
    · have hx_eq : x = inlFin ⟨x.val, hx⟩ := Fin.ext rfl
      rw [hx_eq, hasLiberty_disjoint_left]
      exact h1 ⟨x.val, hx⟩ (List.mem_finRange _)
    · have hx_eq : x = inrFin ⟨x.val - n1, by omega⟩ := by apply Fin.ext; simp [inrFin]; omega
      rw [hx_eq, hasLiberty_disjoint_right]
      exact h2 ⟨x.val - n1, by omega⟩ (List.mem_finRange _)

/-! ==========================================================================
    PILLAR 2: EXACT NORMAL & MISÈRE OUTCOME SEMANTICS AND INFINITE-FAMILY
              MIRROR-PAIRING THEOREM (SECOND PLAYER WINS ON `G ⊔ G`)
    ========================================================================== -/

/-- Whether player `c` has at least one legal NoGo move from board `b`. -/
def hasAnyLegalMove {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) : Bool :=
  (List.finRange n).any (fun v => isLegalMove G b c v)

/-- Normal-play outcome evaluator (last player to make a legal move wins). -/
def normalWinsAux {n : Nat} (G : SimpleGraph n) : Nat → Board n → Color → Bool
  | 0, _, _ => false
  | fuel + 1, b, c =>
    (List.finRange n).any (fun v =>
      isLegalMove G b c v && !normalWinsAux G fuel (place b v c) (flipColor c))

/-- Misère-play outcome evaluator (player with no legal moves wins immediately). -/
def misereWinsAux {n : Nat} (G : SimpleGraph n) : Nat → Board n → Color → Bool
  | 0, b, c => !hasAnyLegalMove G b c
  | fuel + 1, b, c =>
    if !hasAnyLegalMove G b c then
      true
    else
      (List.finRange n).any (fun v =>
        isLegalMove G b c v && !misereWinsAux G fuel (place b v c) (flipColor c))

def normalWins {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) : Bool :=
  normalWinsAux G (emptyCount b) b c

def misereWins {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) : Bool :=
  misereWinsAux G (emptyCount b) b c

private theorem emptyCount_zero_no_legal_move {n : Nat} (G : SimpleGraph n) (b : Board n)
    (c : Color) (h0 : emptyCount b = 0) (v : Fin n) :
    isLegalMove G b c v = false := by
  cases hm : isLegalMove G b c v with
  | false => rfl
  | true =>
    have hdec := legalMove_decreases_emptyCount G b c v hm
    omega

private theorem normalWinsAux_fuel_eq {n : Nat} (G : SimpleGraph n) :
    ∀ (f1 f2 : Nat) (b : Board n) (c : Color),
      emptyCount b ≤ f1 → emptyCount b ≤ f2 →
      normalWinsAux G f1 b c = normalWinsAux G f2 b c
  | 0, 0, _, _, _, _ => rfl
  | 0, f2 + 1, b, c, h1, _ => by
    have h0 : emptyCount b = 0 := by omega
    simp only [normalWinsAux]
    symm
    simp only [List.any_eq_false]
    intro v _
    simp [emptyCount_zero_no_legal_move G b c h0 v]
  | f1 + 1, 0, b, c, _, h2 => by
    have h0 : emptyCount b = 0 := by omega
    simp only [normalWinsAux, List.any_eq_false]
    intro v _
    simp [emptyCount_zero_no_legal_move G b c h0 v]
  | f1 + 1, f2 + 1, b, c, h1, h2 => by
    simp only [normalWinsAux]
    apply list_any_ext
    intro v _
    cases hm : isLegalMove G b c v with
    | false => rfl
    | true =>
      have hdec := legalMove_decreases_emptyCount G b c v hm
      simp only [Bool.true_and]
      congr 1
      exact normalWinsAux_fuel_eq G f1 f2 (place b v c) (flipColor c) (by omega) (by omega)

private theorem misereWinsAux_fuel_eq {n : Nat} (G : SimpleGraph n) :
    ∀ (f1 f2 : Nat) (b : Board n) (c : Color),
      emptyCount b ≤ f1 → emptyCount b ≤ f2 →
      misereWinsAux G f1 b c = misereWinsAux G f2 b c
  | 0, 0, _, _, _, _ => rfl
  | 0, f2 + 1, b, c, h1, _ => by
    have h0 : emptyCount b = 0 := by omega
    have hnone : hasAnyLegalMove G b c = false := by
      simp only [hasAnyLegalMove, List.any_eq_false]
      intro v _; simp [emptyCount_zero_no_legal_move G b c h0 v]
    simp [misereWinsAux, hnone]
  | f1 + 1, 0, b, c, _, h2 => by
    have h0 : emptyCount b = 0 := by omega
    have hnone : hasAnyLegalMove G b c = false := by
      simp only [hasAnyLegalMove, List.any_eq_false]
      intro v _; simp [emptyCount_zero_no_legal_move G b c h0 v]
    simp [misereWinsAux, hnone]
  | f1 + 1, f2 + 1, b, c, h1, h2 => by
    simp only [misereWinsAux]
    split
    · rfl
    · apply list_any_ext
      intro v _
      cases hm : isLegalMove G b c v with
      | false => rfl
      | true =>
        have hdec := legalMove_decreases_emptyCount G b c v hm
        simp only [Bool.true_and]
        congr 1
        exact misereWinsAux_fuel_eq G f1 f2 (place b v c) (flipColor c) (by omega) (by omega)

/-- Theorem 7 (Exact Fuel-Invariance of Normal & Misère Game-Tree Evaluation):
    For every fuel `f ≥ emptyCount b`, both `normalWinsAux` and `misereWinsAux` equal
    their canonical `emptyCount b`-fuel evaluations `normalWins` and `misereWins`. -/
theorem outcome_fuel_invariance {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color)
    (f : Nat) (hf : emptyCount b ≤ f) :
    normalWinsAux G f b c = normalWins G b c ∧
    misereWinsAux G f b c = misereWins G b c :=
  ⟨normalWinsAux_fuel_eq G f (emptyCount b) b c hf (Nat.le_refl _),
   misereWinsAux_fuel_eq G f (emptyCount b) b c hf (Nat.le_refl _)⟩

/-- Theorem 8 (Exact Normal vs. Misère Terminal Semantics):
    Whenever player `c` has no legal move (`hasAnyLegalMove G b c = false`),
    `c` loses under Normal Play (`normalWins = false`) and wins under Misère Play (`misereWins = true`). -/
theorem normal_terminal_loses_and_misere_terminal_wins {n : Nat} (G : SimpleGraph n)
    (b : Board n) (c : Color) (hnone : hasAnyLegalMove G b c = false) :
    normalWins G b c = false ∧ misereWins G b c = true := by
  have h1 : normalWins G b c = normalWinsAux G (emptyCount b + 1) b c :=
    (outcome_fuel_invariance G b c (emptyCount b + 1) (Nat.le_succ _)).1.symm
  have h2 : misereWins G b c = misereWinsAux G (emptyCount b + 1) b c :=
    (outcome_fuel_invariance G b c (emptyCount b + 1) (Nat.le_succ _)).2.symm
  constructor
  · rw [h1]
    simp only [normalWinsAux, List.any_eq_false]
    intro v _
    simp only [hasAnyLegalMove, List.any_eq_false] at hnone
    have hv := hnone v (List.mem_finRange v)
    cases hm : isLegalMove G b c v with
    | false => simp
    | true => exact absurd hm hv
  · rw [h2]; simp [misereWinsAux, hnone]

private theorem hasAnyLegalMove_flip {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) :
    hasAnyLegalMove G (flipBoard b) (flipColor c) = hasAnyLegalMove G b c := by
  simp only [hasAnyLegalMove]
  apply list_any_ext
  intro v _
  exact (legalMove_color_symmetry G b c v).2.1

private theorem normalWinsAux_flip {n : Nat} (G : SimpleGraph n) :
    ∀ (f : Nat) (b : Board n) (c : Color),
      normalWinsAux G f (flipBoard b) (flipColor c) = normalWinsAux G f b c
  | 0, _, _ => rfl
  | f + 1, b, c => by
    simp only [normalWinsAux]
    apply list_any_ext
    intro v _
    rw [(legalMove_color_symmetry G b c v).2.1, ← flipBoard_place, normalWinsAux_flip G f]

private theorem misereWinsAux_flip {n : Nat} (G : SimpleGraph n) :
    ∀ (f : Nat) (b : Board n) (c : Color),
      misereWinsAux G f (flipBoard b) (flipColor c) = misereWinsAux G f b c
  | 0, b, c => by simp [misereWinsAux, hasAnyLegalMove_flip]
  | f + 1, b, c => by
    simp only [misereWinsAux, hasAnyLegalMove_flip]
    split
    · rfl
    · apply list_any_ext
      intro v _
      rw [(legalMove_color_symmetry G b c v).2.1, ← flipBoard_place, misereWinsAux_flip G f]

/-- Theorem 9 (Exact Black/White Outcome Symmetry):
    Flipping stone colors preserves both Normal-Play and Misère-Play winners identically. -/
theorem outcome_color_symmetry {n : Nat} (G : SimpleGraph n) (b : Board n) (c : Color) :
    normalWins G (flipBoard b) (flipColor c) = normalWins G b c ∧
    misereWins G (flipBoard b) (flipColor c) = misereWins G b c := by
  have hec : emptyCount (flipBoard b) = emptyCount b := by
    simp only [emptyCount]
    apply list_countP_ext
    intro u _
    exact flipColor_eq_empty_iff (b u)
  simp only [normalWins, misereWins, hec]
  exact ⟨normalWinsAux_flip G (emptyCount b) b c, misereWinsAux_flip G (emptyCount b) b c⟩

/-- Mirror-antisymmetric board predicate on `G ⊔ G`. -/
def IsMirrorAntiSymm {n : Nat} (b : Board (n + n)) : Prop :=
  ∀ u : Fin n, b (inrFin u) = flipColor (b (inlFin u))

/-- Involution swapping the left and right copies of `G ⊔ G`. -/
def mirrorFin {n : Nat} (x : Fin (n + n)) : Fin (n + n) :=
  if hx : x.val < n then
    inrFin ⟨x.val, hx⟩
  else
    inlFin ⟨x.val - n, by omega⟩

private theorem mirrorFin_ne {n : Nat} (x : Fin (n + n)) : mirrorFin x ≠ x := by
  intro h
  simp only [mirrorFin] at h
  by_cases hx : x.val < n
  · simp only [hx, ↓reduceDIte, inrFin] at h
    have hv := congrArg Fin.val h
    simp at hv; omega
  · simp only [hx, ↓reduceDIte, inlFin] at h
    have hv := congrArg Fin.val h
    simp at hv; omega

private theorem inl_ne_inr {n : Nat} (a b : Fin n) :
    inlFin (n2 := n) a ≠ inrFin b := by
  intro h
  have hv := congrArg Fin.val h
  simp only [inlFin, inrFin] at hv
  omega

private theorem mirror_place_restores_antisymm {n : Nat} (b : Board (n + n))
    (hsym : IsMirrorAntiSymm b) (v : Fin (n + n)) (c : Color) :
    IsMirrorAntiSymm (place (place b v c) (mirrorFin v) (flipColor c)) := by
  intro u
  by_cases hv : v.val < n
  · let v0 : Fin n := ⟨v.val, hv⟩
    have hv_eq : v = inlFin v0 := Fin.ext rfl
    have hmir : mirrorFin v = inrFin v0 := by simp [mirrorFin, hv, v0]
    rw [hmir, hv_eq]
    simp only [place]
    by_cases huv : u = v0
    · subst huv
      have hne : inlFin (n2 := n) v0 ≠ inrFin v0 := inl_ne_inr v0 v0
      simp only [↓reduceIte, hne]
    · have hne_rr : inrFin (n1 := n) u ≠ inrFin v0 := by
        intro h; apply huv; apply Fin.ext; have hv' := congrArg Fin.val h; simp only [inrFin] at hv'; omega
      have hne_ll : inlFin (n2 := n) u ≠ inlFin v0 := by
        intro h; apply huv; apply Fin.ext; have hv' := congrArg Fin.val h; simp only [inlFin] at hv'; omega
      have hne_lr : inlFin (n2 := n) u ≠ inrFin v0 := inl_ne_inr u v0
      have hne_rl : inrFin (n1 := n) u ≠ inlFin v0 := (inl_ne_inr v0 u).symm
      simp only [hne_rr, hne_ll, hne_lr, hne_rl, ↓reduceIte, hsym u]
  · let v0 : Fin n := ⟨v.val - n, by omega⟩
    have hv_eq : v = inrFin v0 := by apply Fin.ext; simp only [inrFin, v0]; omega
    have hmir : mirrorFin v = inlFin v0 := by simp [mirrorFin, hv, v0]
    rw [hmir, hv_eq]
    simp only [place]
    by_cases huv : u = v0
    · subst huv
      have hne : inrFin (n1 := n) v0 ≠ inlFin v0 := (inl_ne_inr v0 v0).symm
      simp only [↓reduceIte, hne, flipColor_invol]
    · have hne_rr : inrFin (n1 := n) u ≠ inrFin v0 := by
        intro h; apply huv; apply Fin.ext; have hv' := congrArg Fin.val h; simp only [inrFin] at hv'; omega
      have hne_ll : inlFin (n2 := n) u ≠ inlFin v0 := by
        intro h; apply huv; apply Fin.ext; have hv' := congrArg Fin.val h; simp only [inlFin] at hv'; omega
      have hne_lr : inlFin (n2 := n) u ≠ inrFin v0 := inl_ne_inr u v0
      have hne_rl : inrFin (n1 := n) u ≠ inlFin v0 := (inl_ne_inr v0 u).symm
      simp only [hne_rr, hne_ll, hne_lr, hne_rl, ↓reduceIte, hsym u]

private theorem mirror_reply_isLegalMove {n : Nat} (G : SimpleGraph n) (b : Board (n + n))
    (hsym : IsMirrorAntiSymm b) (v : Fin (n + n)) (c : Color)
    (hm : isLegalMove (disjointUnion G G) b c v = true) :
    isLegalMove (disjointUnion G G) (place b v c) (flipColor c) (mirrorFin v) = true := by
  simp only [isLegalMove, Bool.and_eq_true, bne_iff_ne, beq_iff_eq] at hm ⊢
  rcases hm with ⟨⟨hc, hbv⟩, hleg1⟩
  have hfc : flipColor c ≠ .empty := by
    cases c with
    | empty => exact absurd rfl hc
    | black => decide
    | white => decide
  have hbmir : b (mirrorFin v) = .empty := by
    simp only [mirrorFin]
    by_cases hv : v.val < n
    · simp only [hv, ↓reduceDIte]
      rw [hsym ⟨v.val, hv⟩]
      have : inlFin (n2 := n) ⟨v.val, hv⟩ = v := Fin.ext rfl
      rw [this, hbv]; rfl
    · simp only [hv, ↓reduceDIte]
      have h1 := hsym ⟨v.val - n, by omega⟩
      have : inrFin (n1 := n) ⟨v.val - n, by omega⟩ = v := by apply Fin.ext; simp [inrFin]; omega
      rw [this, hbv] at h1
      cases hval : b (inlFin ⟨v.val - n, by omega⟩) <;> simp [hval, flipColor] at h1 ⊢
  have hpmir : place b v c (mirrorFin v) = .empty := by
    simp [place, mirrorFin_ne v, hbmir]
  refine ⟨⟨hfc, hpmir⟩, ?_⟩
  have hsym2 := mirror_place_restores_antisymm b hsym v c
  have hrb : rightBoard (place (place b v c) (mirrorFin v) (flipColor c)) =
      flipBoard (leftBoard (place (place b v c) (mirrorFin v) (flipColor c))) := by
    funext u; exact hsym2 u
  rw [disjointUnion_legality_factorization] at hleg1 ⊢
  simp only [Bool.and_eq_true] at hleg1 ⊢
  by_cases hv : v.val < n
  · have hmir_r : mirrorFin v = inrFin ⟨v.val, hv⟩ := by simp [mirrorFin, hv]
    have hleft_eq : leftBoard (place (place b v c) (mirrorFin v) (flipColor c)) =
        leftBoard (place b v c) := by
      funext u
      simp only [leftBoard, place, hmir_r]
      have hne : inlFin (n2 := n) u ≠ inrFin ⟨v.val, hv⟩ := by
        intro h; have := congrArg Fin.val h; simp [inlFin, inrFin] at this; omega
      simp [hne]
    rw [hrb, hleft_eq, isLegalBoard_flip]
    exact ⟨hleg1.1, hleg1.1⟩
  · have hmir_l : mirrorFin v = inlFin ⟨v.val - n, by omega⟩ := by simp [mirrorFin, hv]
    have hright_eq : rightBoard (place (place b v c) (mirrorFin v) (flipColor c)) =
        rightBoard (place b v c) := by
      funext u
      simp only [rightBoard, place, hmir_l]
      have hne : inrFin (n1 := n) u ≠ inlFin ⟨v.val - n, by omega⟩ := by
        intro h; have := congrArg Fin.val h; simp [inlFin, inrFin] at this; omega
      simp [hne]
    have hleft_eq : leftBoard (place (place b v c) (mirrorFin v) (flipColor c)) =
        flipBoard (rightBoard (place b v c)) := by
      rw [← hright_eq, hrb, flipBoard_invol]
    rw [hright_eq, hleft_eq, isLegalBoard_flip]
    exact ⟨hleg1.2, hleg1.2⟩

private theorem mirror_pairing_aux {n : Nat} (G : SimpleGraph n) :
    ∀ (f : Nat) (b : Board (n + n)) (c : Color),
      IsMirrorAntiSymm b → emptyCount b ≤ f →
      normalWinsAux (disjointUnion G G) f b c = false
  | 0, _, _, _, _ => rfl
  | f + 1, b, c, hsym, hf => by
    simp only [normalWinsAux, List.any_eq_false]
    intro v _
    cases hm : isLegalMove (disjointUnion G G) b c v with
    | false => simp
    | true =>
      have hdec1 := legalMove_decreases_emptyCount (disjointUnion G G) b c v hm
      have hmir_leg := mirror_reply_isLegalMove G b hsym v c hm
      have hdec2 := legalMove_decreases_emptyCount (disjointUnion G G) (place b v c) (flipColor c) (mirrorFin v) hmir_leg
      have hsym2 := mirror_place_restores_antisymm b hsym v c
      cases f with
      | zero => omega
      | succ f' =>
        have hwin : normalWinsAux (disjointUnion G G) (f' + 1) (place b v c) (flipColor c) = true := by
          unfold normalWinsAux
          rw [List.any_eq_true]
          refine ⟨mirrorFin v, List.mem_finRange _, ?_⟩
          rw [hmir_leg, Bool.true_and, flipColor_invol]
          rw [mirror_pairing_aux G f' (place (place b v c) (mirrorFin v) (flipColor c)) c hsym2 (by omega)]
          rfl
        simp [hwin]

/-- Theorem 10 (Infinite-Family Tweedledum-Tweedledee Mirror-Pairing Theorem for Normal-Play Graph NoGo):
    For EVERY finite simple graph `G` of ANY order `n`, and EVERY mirror-antisymmetric board `b`
    on `G ⊔ G` (in particular, the empty board), the Second Player wins Normal-Play Graph NoGo. -/
theorem mirror_pairing_second_player_wins_normal {n : Nat} (G : SimpleGraph n) :
    (∀ (b : Board (n + n)) (c : Color), IsMirrorAntiSymm b →
      normalWins (disjointUnion G G) b c = false) ∧
    normalWins (disjointUnion G G) (emptyBoard (n + n)) .black = false := by
  have hgen : ∀ (b : Board (n + n)) (c : Color), IsMirrorAntiSymm b →
      normalWins (disjointUnion G G) b c = false :=
    fun b c hsym => mirror_pairing_aux G (emptyCount b) b c hsym (Nat.le_refl _)
  exact ⟨hgen, hgen (emptyBoard (n + n)) .black (fun _ => rfl)⟩

/-- Canonical 2-vertex path `P₂ = K₂`. -/
def p2Graph : SimpleGraph 2 where
  adj u v := u != v
  symm u v := by apply Bool.eq_iff_iff.mpr; simp [bne_iff_ne, ne_comm]
  loopless u := by simp

/-- Theorem 11 (Exact Normal vs. Misère Separation on `P₂` and Mirror-Pairing on `P₂ ⊔ P₂`):
    On `P₂ = K₂`, Black wins Normal Play (`true`) and loses Misère Play (`false`);
    on `P₂ ⊔ P₂`, White wins Normal Play (`false`) by Theorem 10. -/
theorem normal_vs_misere_exact_separation_p2 :
    normalWins p2Graph (emptyBoard 2) .black = true ∧
    misereWins p2Graph (emptyBoard 2) .black = false ∧
    normalWins (disjointUnion p2Graph p2Graph) (emptyBoard 4) .black = false :=
  ⟨by decide, by decide, (mirror_pairing_second_player_wins_normal p2Graph).2⟩

/-! ==========================================================================
    PILLAR 3: REPAIRED CHECKERBOARD WHITE RESERVE THEOREM (WITH NECESSITY
              COUNTEREXAMPLE), LINEAR COINS-ARE-LAVA MARGIN, AND B2CL INFLOW
    ========================================================================== -/

/-- A board `b'` fills all vertices in hole list `H` with non-empty stones. -/
def AllFilled {n : Nat} (b' : Board n) (H : List (Fin n)) : Prop :=
  ∀ e ∈ H, b' e ≠ .empty

/-- Repaired Checkerboard White Reserve Hypothesis (resolves v1 Defect #2):
    A nonempty White stone `r` whose same-color component on `b'` has NO exterior liberties outside `H`. -/
def NoExteriorLiberties {n : Nat} (G : SimpleGraph n) (b' : Board n) (r : Fin n) (H : List (Fin n)) : Prop :=
  b' r = .white ∧
  ∀ w e : Fin n, sameColorReach G b' .white n r w = true →
    G.adj w e = true → b' e = .empty → e ∈ H

/-- Theorem 12 (Repaired Checkerboard White Reserve Waiting-Move Cap):
    If a White reserve containing `r` has NO exterior liberties outside its `h` interior holes `H`,
    then any configuration `b'` filling all `h` holes is ILLEGAL (`isLegalBoard G b' = false`).
    Hence from `h = x + 1 - a` holes, at most `h - 1 = x - a` waiting moves can be legally played in `H`. -/
theorem checkerboard_reserve_no_exterior_liberty_cap {n : Nat} (G : SimpleGraph n) (b' : Board n)
    (r : Fin n) (H : List (Fin n))
    (hnoext : NoExteriorLiberties G b' r H)
    (hfilled : AllFilled b' H) :
    isLegalBoard G b' = false := by
  rcases hnoext with ⟨hrw, hsub⟩
  have hlib : hasLiberty G b' r = false := by
    simp only [hasLiberty, hrw]
    change (List.finRange n).any (fun w =>
      sameColorReach G b' .white n r w &&
      (List.finRange n).any (fun e => G.adj w e && (b' e == .empty))) = false
    simp only [List.any_eq_false]
    intro w _
    simp only [Bool.and_eq_true, not_and]
    intro hreach
    simp only [List.any_eq_true, not_exists, not_and, Bool.and_eq_true]
    intro e _ hadj he
    have he_emp : b' e = .empty := beq_iff_eq.mp he
    exact hfilled e (hsub w e hreach hadj he_emp) he_emp
  cases h : isLegalBoard G b' with
  | false => rfl
  | true =>
    simp only [isLegalBoard, List.all_eq_true] at h
    have := h r (List.mem_finRange r)
    rw [hlib] at this
    cases this

/-- 5-vertex path `P₅`: `0 -- 1 -- 2 -- 3 -- 4`. -/
def p5Graph : SimpleGraph 5 where
  adj u v := (u.val + 1 == v.val) || (v.val + 1 == u.val)
  symm u v := Bool.or_comm _ _
  loopless u := by
    apply Bool.eq_false_iff.mpr
    intro h
    simp only [Bool.or_eq_true, beq_iff_eq] at h
    omega

/-- Witness board on `P₅`: White reserve at `{2}`, interior hole `{1}` (`h = 1`) with
    private Black liberty `{0}`, and an exterior White liberty at `{3}`. -/
def p5ExteriorBoard : Board 5
  | ⟨2, _⟩ => .white
  | _ => .empty

/-- Theorem 13 (Necessity Counterexample for the `NoExteriorLiberties` Hypothesis):
    On `P₅` with White reserve at vertex `2` and single hole `H = [1]` (`h = 1`), omitting
    `NoExteriorLiberties` allows vertex `3` to serve as an exterior liberty while vertex `0`
    keeps Black alive, so Black CAN legally fill ALL `h = 1` holes (`isLegalMove = true`),
    refuting v1's unhypothesized `h - 1 = 0` waiting-move claim. -/
theorem checkerboard_reserve_exterior_liberty_counterexample :
    isLegalBoard p5Graph p5ExteriorBoard = true ∧
    isLegalMove p5Graph p5ExteriorBoard .black ⟨1, by omega⟩ = true ∧
    AllFilled (place p5ExteriorBoard ⟨1, by omega⟩ .black) [⟨1, by omega⟩] := by
  refine ⟨by decide, by decide, ?_⟩
  intro e he
  simp only [List.mem_singleton] at he
  subst he
  decide

/-- Repaired Coins-are-Lava safety margin function for grid side `N = 2t + 3`. -/
def coinsGridSide (t : Nat) : Nat := 2 * t + 3

def coinsLavaMargin (t : Nat) : Nat :=
  let N := coinsGridSide t
  N * N - (2 * t * N + 1)

/-- Theorem 14 (Exact Linear Coins-are-Lava Safety Margin — Corrects v1's "Quadratic" Error):
    For `N = 2t + 3`, `N^2 - (2tN + 1) = 3N - 1 = 6t + 8 ≥ 8` for every `t : Nat`. -/
theorem coins_lava_exact_linear_margin (t : Nat) :
    coinsLavaMargin t = 3 * coinsGridSide t - 1 ∧
    coinsLavaMargin t = 6 * t + 8 ∧
    8 ≤ coinsLavaMargin t := by
  have h1 : 2 * t * (2 * t) = 4 * t * t := by
    have ha : 2 * t * (2 * t) = (2 * t) * 2 * t := (Nat.mul_assoc (2 * t) 2 t).symm
    have hb : (2 * t) * 2 = 4 * t := by omega
    rw [ha, hb]
  have hsq : (2 * t + 3) * (2 * t + 3) = 4 * t * t + 12 * t + 9 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, h1]
    omega
  have hsub : 2 * t * (2 * t + 3) + 1 = 4 * t * t + 6 * t + 1 := by
    rw [Nat.mul_add, h1]
    omega
  simp only [coinsLavaMargin, coinsGridSide, hsq, hsub]
  omega

/-- Theorem 15 (Strict Constant First Difference & Zero Second Difference):
    The Coins-are-Lava margin increases by exactly `6` per step and has zero second difference,
    formally proving it is strictly linear in `t` (and `N`), NOT quadratic. -/
theorem coins_lava_strict_linearity (t : Nat) :
    coinsLavaMargin (t + 1) - coinsLavaMargin t = 6 ∧
    coinsLavaMargin (t + 2) + coinsLavaMargin t = 2 * coinsLavaMargin (t + 1) := by
  have h0 := (coins_lava_exact_linear_margin t).2.1
  have h1 := (coins_lava_exact_linear_margin (t + 1)).2.1
  have h2 := (coins_lava_exact_linear_margin (t + 2)).2.1
  omega

/-- Bounded Two-Player Constraint Logic (B2CL) gate inflow predicates. -/
def b2clAndLegal (inA inB inOut : Bool) : Bool :=
  (if inA then 1 else 0) + (if inB then 1 else 0) + (if inOut then 2 else 0) >= 2

def b2clOrLegal (inA inB inOut : Bool) : Bool :=
  (if inA then 2 else 0) + (if inB then 2 else 0) + (if inOut then 2 else 0) >= 2

/-- Theorem 16 (B2CL AND/OR Gate Exact Activation & Reversibility Characterization):
    An output edge can point outward legally at an AND gate iff BOTH inputs point inward,
    and at an OR gate iff AT LEAST ONE input points inward; when `inOut = true`, every
    input configuration is legal. -/
theorem b2cl_and_or_gate_characterization (inA inB : Bool) :
    (b2clAndLegal inA inB false = (inA && inB)) ∧
    (b2clAndLegal inA inB true = true) ∧
    (b2clOrLegal inA inB false = (inA || inB)) ∧
    (b2clOrLegal inA inB true = true) := by
  cases inA <;> cases inB <;> exact ⟨rfl, rfl, rfl, rfl⟩

/-! ==========================================================================
    PILLAR 4: KERNEL-CERTIFIED EXACT NORMAL & MISÈRE GRAPH NOGO OUTCOMES
              COVERING ALL FOUR `(Normal, Misère)` POLARITIES (`P₃`, `K₃`, `P₄`, `C₄`)
    ========================================================================== -/

/-- 3-vertex path `P₃`: `0 -- 1 -- 2`. -/
def p3Graph : SimpleGraph 3 where
  adj u v := (u.val + 1 == v.val) || (v.val + 1 == u.val)
  symm u v := Bool.or_comm _ _
  loopless u := by apply Bool.eq_false_iff.mpr; intro h; simp only [Bool.or_eq_true, beq_iff_eq] at h; omega

/-- Complete graph `K₃` (triangle). -/
def k3Graph : SimpleGraph 3 where
  adj u v := u != v
  symm u v := by apply Bool.eq_iff_iff.mpr; simp [bne_iff_ne, ne_comm]
  loopless u := by simp

/-- 4-vertex path `P₄`: `0 -- 1 -- 2 -- 3`. -/
def p4Graph : SimpleGraph 4 where
  adj u v := (u.val + 1 == v.val) || (v.val + 1 == u.val)
  symm u v := Bool.or_comm _ _
  loopless u := by apply Bool.eq_false_iff.mpr; intro h; simp only [Bool.or_eq_true, beq_iff_eq] at h; omega

/-- 4-cycle `C₄` (2x2 square grid): `0 -- 1 -- 2 -- 3 -- 0`. -/
def c4Graph : SimpleGraph 4 where
  adj u v := ((u.val + 1) % 4 == v.val) || ((v.val + 1) % 4 == u.val)
  symm u v := Bool.or_comm _ _
  loopless u := by apply Bool.eq_false_iff.mpr; intro h; simp only [Bool.or_eq_true, beq_iff_eq] at h; omega

/-- Theorem 17 (Polarity `(Black, Black)` — `P₃`):
    On `P₃`, Black wins under BOTH Normal Play (`true`) and Misère Play (`true`). -/
theorem p3_normal_and_misere_exact :
    normalWins p3Graph (emptyBoard 3) .black = true ∧
    misereWins p3Graph (emptyBoard 3) .black = true :=
  ⟨by decide, by decide⟩

/-- Theorem 18 (Polarity `(White, Black)` — `K₃`):
    On `K₃`, White wins Normal Play (`false`) while Black wins Misère Play (`true`). -/
theorem k3_normal_and_misere_exact :
    normalWins k3Graph (emptyBoard 3) .black = false ∧
    misereWins k3Graph (emptyBoard 3) .black = true :=
  ⟨by decide, by decide⟩

/-- Theorem 19 (Polarity `(White, White)` — `P₄`):
    On `P₄`, White wins under BOTH Normal Play (`false`) and Misère Play (`false`). -/
theorem p4_normal_and_misere_exact :
    normalWins p4Graph (emptyBoard 4) .black = false ∧
    misereWins p4Graph (emptyBoard 4) .black = false :=
  ⟨by decide, by decide⟩

/-- Theorem 20 (Polarity `(Black, White)` — `C₄ = Grid(2,2)`):
    On the `2 × 2` square grid `C₄`, Black wins Normal Play (`true`) and White wins Misère Play (`false`). -/
theorem c4_normal_and_misere_exact :
    normalWins c4Graph (emptyBoard 4) .black = true ∧
    misereWins c4Graph (emptyBoard 4) .black = false :=
  ⟨by decide, by decide⟩

end GridNoGoV2
