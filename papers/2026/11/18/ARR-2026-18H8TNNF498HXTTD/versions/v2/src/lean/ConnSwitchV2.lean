/-
  ConnSwitchV2.lean
  Standalone zero-dependency Lean 4.36.0 formalization for ARR-2026-18H8TNNF498HXTTD v2:
    "Switch-Indexed Multigraphs, Graphic and Partition Matroids, Edmonds Weak Duality,
     and Exact Shifted-Weight Global-Con Switching Equivalence in Standalone Lean 4"

  Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
  License: MIT
  Dependencies: Lean 4.36.0 core ONLY (zero Mathlib imports, zero unproved goals,
                zero native_decide, zero partial functions, zero custom axioms).
-/

namespace ConnSwitchV2

/-! ==========================================================================
    CORE LIST & FINITE-SET HELPERS (ZERO MATHLIB)
    ========================================================================== -/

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

private theorem exists_not_mem_of_nodup_lt {α : Type} [DecidableEq α]
    (l1 l2 : List α) (hnd2 : l2.Nodup) (hlt : l1.length < l2.length) :
    ∃ x ∈ l2, x ∉ l1 := by
  by_cases hall : ∀ x ∈ l2, x ∈ l1
  · have hle := nodup_length_le_subset l2 l1 hnd2 hall
    omega
  · -- Constructively find witness by induction on l2
    clear hnd2 hlt
    induction l2 with
    | nil => exact absurd (fun _ h => by cases h) hall
    | cons a tl ih =>
      by_cases ha : a ∈ l1
      · have htl : ¬ ∀ x ∈ tl, x ∈ l1 := by
          intro h
          apply hall
          intro x hx
          cases hx with
          | head => exact ha
          | tail _ hmem => exact h x hmem
        obtain ⟨x, hx, hnot⟩ := ih htl
        exact ⟨x, List.mem_cons_of_mem a hx, hnot⟩
      · exact ⟨a, List.mem_cons_self .., ha⟩

/-- Deduplicate a list preserving membership. -/
def dedup {α : Type} [DecidableEq α] : List α → List α
  | [] => []
  | a :: tl => if a ∈ tl then dedup tl else a :: dedup tl

private theorem mem_dedup {α : Type} [DecidableEq α] (l : List α) (x : α) :
    x ∈ dedup l ↔ x ∈ l := by
  induction l with
  | nil => simp [dedup]
  | cons a tl ih =>
    simp only [dedup]
    by_cases ha : a ∈ tl
    · simp only [ha, ↓reduceIte, ih, List.mem_cons]
      constructor
      · intro h; exact Or.inr h
      · rintro (rfl | h)
        · exact ha
        · exact h
    · simp only [ha, ↓reduceIte, List.mem_cons, ih]

private theorem nodup_dedup {α : Type} [DecidableEq α] (l : List α) : (dedup l).Nodup := by
  induction l with
  | nil => exact List.nodup_nil
  | cons a tl ih =>
    simp only [dedup]
    by_cases ha : a ∈ tl
    · simp only [ha, ↓reduceIte]; exact ih
    · simp only [ha, ↓reduceIte, List.nodup_cons]
      exact ⟨fun h => ha ((mem_dedup tl a).mp h), ih⟩

/-! ==========================================================================
    PILLAR 1: SWITCH-INDEXED MULTIGRAPHS & PARTITION MATROID M₂
    ========================================================================== -/

/-- Switch-indexed multigraph edge carrying explicit switch ownership `sw : Fin k`
    and non-negative integer weight `weight : Nat`.
    Parallel edges sharing endpoints `(u, v)` under distinct switches remain distinct. -/
structure SwitchEdge (n k : Nat) where
  eid : Nat
  u : Fin n
  v : Fin n
  sw : Fin k
  weight : Nat
  deriving DecidableEq, Repr

/-- Partition matroid `M₂` independence: at most one edge selected per switch `s : Fin k`. -/
def IsPartitionIndep {n k : Nat} (I : List (SwitchEdge n k)) : Prop :=
  (I.map (·.sw)).Nodup

/-- Exact partition matroid rank of an edge subset `S`: number of distinct switches in `S`. -/
def partitionRank {n k : Nat} (S : List (SwitchEdge n k)) : Nat :=
  (dedup (S.map (·.sw))).length

/-- Theorem 1 (Partition Matroid `M₂` Empty & Hereditary Axioms):
    The empty set is `M₂`-independent, and filtering or taking any sublist of an `M₂`-independent
    set preserves `M₂`-independence. -/
theorem partitionMatroid_empty_and_hereditary {n k : Nat} :
    IsPartitionIndep (n := n) (k := k) [] ∧
    ∀ (I : List (SwitchEdge n k)) (p : SwitchEdge n k → Bool),
      IsPartitionIndep I → IsPartitionIndep (I.filter p) := by
  refine ⟨List.nodup_nil, ?_⟩
  intro I p hI
  induction I with
  | nil => exact List.nodup_nil
  | cons e tl ih =>
    simp only [IsPartitionIndep, List.map_cons, List.nodup_cons] at hI
    rcases hI with ⟨hnot, htl⟩
    simp only [List.filter_cons]
    cases hp : p e with
    | false => exact ih htl
    | true =>
      simp only [↓reduceIte, IsPartitionIndep, List.map_cons, List.nodup_cons]
      refine ⟨?_, ih htl⟩
      intro hmem
      simp only [List.mem_map, List.mem_filter] at hmem
      rcases hmem with ⟨x, ⟨hx_tl, _⟩, hsw⟩
      apply hnot
      exact List.mem_map.mpr ⟨x, hx_tl, hsw⟩

/-- Theorem 2 (Partition Matroid `M₂` Exchange Axiom):
    For any two `M₂`-independent sets `I, J` with `I.length < J.length`, there exists an edge
    `e ∈ J` whose switch is unused in `I` (`e ∉ I`) such that `IsPartitionIndep (e :: I)`. -/
theorem partitionMatroid_exchange_axiom {n k : Nat}
    (I J : List (SwitchEdge n k))
    (hI : IsPartitionIndep I) (hJ : IsPartitionIndep J)
    (hlt : I.length < J.length) :
    ∃ e ∈ J, e ∉ I ∧ IsPartitionIndep (e :: I) := by
  have hlt_map : (I.map (fun e : SwitchEdge n k => e.sw)).length <
      (J.map (fun e : SwitchEdge n k => e.sw)).length := by
    simp [hlt]
  obtain ⟨s, hsJ, hsnotI⟩ := exists_not_mem_of_nodup_lt
    (I.map (fun e : SwitchEdge n k => e.sw)) (J.map (fun e : SwitchEdge n k => e.sw)) hJ hlt_map
  obtain ⟨e, heJ, hesw⟩ := List.mem_map.mp hsJ
  refine ⟨e, heJ, ?_, ?_⟩
  · intro heI
    apply hsnotI
    exact List.mem_map.mpr ⟨e, heI, hesw⟩
  · simp only [IsPartitionIndep, List.map_cons, List.nodup_cons]
    rw [hesw]
    exact ⟨hsnotI, hI⟩

/-- Theorem 3 (Partition Matroid `M₂` Exact Rank Upper Bound):
    Every `M₂`-independent set `I` contained in `S` satisfies `I.length ≤ partitionRank S`. -/
theorem partitionMatroid_rank_bound {n k : Nat}
    (I S : List (SwitchEdge n k))
    (hI : IsPartitionIndep I) (hsub : ∀ e ∈ I, e ∈ S) :
    I.length ≤ partitionRank S := by
  have hsub_sw : ∀ s ∈ I.map (fun e : SwitchEdge n k => e.sw),
      s ∈ dedup (S.map (fun e : SwitchEdge n k => e.sw)) := by
    intro s hs
    obtain ⟨e, heI, rfl⟩ := List.mem_map.mp hs
    exact (mem_dedup _ _).mpr (List.mem_map.mpr ⟨e, hsub e heI, rfl⟩)
  have hle := nodup_length_le_subset (I.map (fun e : SwitchEdge n k => e.sw))
    (dedup (S.map (fun e : SwitchEdge n k => e.sw))) hI hsub_sw
  simpa [partitionRank] using hle

/-- Shifted edge weight `w'(e) = e.weight - wMin e.sw` indexed unambiguously by `e.sw`. -/
def shiftedWeight {n k : Nat} (wMin : Fin k → Nat) (e : SwitchEdge n k) : Nat :=
  e.weight - wMin e.sw

/-- Theorem 4 (Well-Definedness of Shifted Weights on Parallel Edges Across Distinct Switches):
    Two parallel edges between vertices `0` and `1` owned by distinct switches `0` and `1`
    with identical raw weight `10` receive distinct, unambiguous shifted weights `7` and `2`,
    resolving v1's simple-graph ambiguity. -/
theorem parallel_edges_distinct_switches_well_defined :
    let e0 : SwitchEdge 2 2 := ⟨0, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨0, by omega⟩, 10⟩
    let e1 : SwitchEdge 2 2 := ⟨1, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨1, by omega⟩, 10⟩
    let wMin : Fin 2 → Nat := fun s => if s.val = 0 then 3 else 8
    e0.u = e1.u ∧ e0.v = e1.v ∧ e0.weight = e1.weight ∧
    e0.sw ≠ e1.sw ∧
    shiftedWeight wMin e0 = 7 ∧ shiftedWeight wMin e1 = 2 ∧
    IsPartitionIndep [e0, e1] := by
  refine ⟨rfl, rfl, rfl, by decide, rfl, rfl, ?_⟩
  simp [IsPartitionIndep]

/-- Edge list selected by a full switch configuration `cfg : Fin k → SwitchEdge n k`. -/
def configEdges {n k : Nat} (cfg : Fin k → SwitchEdge n k) : List (SwitchEdge n k) :=
  (List.finRange k).map cfg

/-- A switch configuration `cfg` is valid for switch-multigraph `E` iff for every switch `s`,
    `cfg s ∈ E` and `(cfg s).sw = s`. -/
def IsValidConfig {n k : Nat} (E : List (SwitchEdge n k)) (cfg : Fin k → SwitchEdge n k) : Prop :=
  ∀ s : Fin k, cfg s ∈ E ∧ (cfg s).sw = s

/-- Theorem 5: Every valid switch configuration yields an `M₂`-independent set of exact size `k`. -/
theorem validConfig_isPartitionIndep {n k : Nat}
    (E : List (SwitchEdge n k)) (cfg : Fin k → SwitchEdge n k) (hcfg : IsValidConfig E cfg) :
    IsPartitionIndep (configEdges cfg) ∧ (configEdges cfg).length = k := by
  have hmap : (configEdges cfg).map (·.sw) = List.finRange k := by
    simp only [configEdges, List.map_map]
    have hfn : ((fun e : SwitchEdge n k => e.sw) ∘ cfg) = id := by
      funext s; exact (hcfg s).2
    rw [hfn, List.map_id]
  exact ⟨by rw [IsPartitionIndep, hmap]; exact List.nodup_finRange k,
         by simp [configEdges]⟩

/-! ==========================================================================
    PILLAR 2: ACYCLIC FORESTS, GRAPHIC MATROID M₁, EULER COMPONENT IDENTITY,
              AND EDMONDS (1970) MATROID INTERSECTION WEAK DUALITY
    ========================================================================== -/

/-- Undirected adjacency induced by an edge list `E`. -/
def hasEdge {n k : Nat} (E : List (SwitchEdge n k)) (u v : Fin n) : Bool :=
  E.any (fun e => (e.u == u && e.v == v) || (e.u == v && e.v == u))

/-- Bounded `steps`-hop undirected reachability in `E`. -/
def reachSteps {n k : Nat} (E : List (SwitchEdge n k)) : Nat → Fin n → Fin n → Bool
  | 0, u, v => u == v
  | d + 1, u, v =>
    (u == v) || (List.finRange n).any (fun w => hasEdge E u w && reachSteps E d w v)

/-- Canonical decidable undirected connectivity in `E` (at horizon `n`). -/
def reachBool {n k : Nat} (E : List (SwitchEdge n k)) (u v : Fin n) : Bool :=
  reachSteps E n u v

/-- Inductive undirected reachability predicate (reflexive, symmetric, transitive closure of `E`). -/
inductive Reach {n k : Nat} (E : List (SwitchEdge n k)) : Fin n → Fin n → Prop where
  | refl (u : Fin n) : Reach E u u
  | step {u w v : Fin n} : (∃ e ∈ E, (e.u = u ∧ e.v = w) ∨ (e.u = w ∧ e.v = u)) →
      Reach E w v → Reach E u v

private theorem reach_trans {n k : Nat} {E : List (SwitchEdge n k)} {u w v : Fin n}
    (h1 : Reach E u w) (h2 : Reach E w v) : Reach E u v := by
  induction h1 with
  | refl _ => exact h2
  | step hedge _ ih => exact Reach.step hedge (ih h2)

private theorem reach_symm {n k : Nat} {E : List (SwitchEdge n k)} {u v : Fin n}
    (h : Reach E u v) : Reach E v u := by
  induction h with
  | refl _ => exact Reach.refl _
  | step hedge _ ih =>
    rcases hedge with ⟨e, he, hdir⟩
    have hrev : ∃ e ∈ E, (e.u = _ ∧ e.v = _) ∨ (e.u = _ ∧ e.v = _) :=
      ⟨e, he, hdir.symm⟩
    exact reach_trans ih (Reach.step hrev (Reach.refl _))

private theorem hasEdge_iff {n k : Nat} (E : List (SwitchEdge n k)) (u v : Fin n) :
    hasEdge E u v = true ↔ ∃ e ∈ E, (e.u = u ∧ e.v = v) ∨ (e.u = v ∧ e.v = u) := by
  simp only [hasEdge, List.any_eq_true, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq]

private theorem reachSteps_mono {n k : Nat} (E : List (SwitchEdge n k)) (d : Nat) (u v : Fin n)
    (h : reachSteps E d u v = true) : reachSteps E (d + 1) u v = true := by
  induction d generalizing u with
  | zero =>
    simp only [reachSteps, beq_iff_eq] at h
    simp [reachSteps, h]
  | succ d ih =>
    unfold reachSteps at h ⊢
    simp only [Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true] at h ⊢
    rcases h with hEq | ⟨w, hw, hedge, hrec⟩
    · exact Or.inl hEq
    · exact Or.inr ⟨w, hw, hedge, ih w hrec⟩

private theorem reachSteps_le_mono {n k : Nat} (E : List (SwitchEdge n k)) {d1 d2 : Nat}
    (hle : d1 ≤ d2) (u v : Fin n) (h : reachSteps E d1 u v = true) :
    reachSteps E d2 u v = true := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hle
  clear hle
  induction m with
  | zero => exact h
  | succ m ih => exact reachSteps_mono E (d1 + m) u v ih

/-- Explicit list walk witnessing `Reach E u v`. -/
def UWalk {n k : Nat} (E : List (SwitchEdge n k)) : Fin n → Fin n → List (Fin n) → Prop
  | u, v, [] => u = v
  | u, v, w :: rest => hasEdge E u w = true ∧ UWalk E w v rest

private theorem reach_to_uwalk {n k : Nat} {E : List (SwitchEdge n k)} {u v : Fin n}
    (h : Reach E u v) : ∃ p : List (Fin n), UWalk E u v p := by
  induction h with
  | refl _ => exact ⟨[], rfl⟩
  | step hedge _ ih =>
    obtain ⟨p, hp⟩ := ih
    exact ⟨_ :: p, (hasEdge_iff E _ _).mpr hedge, hp⟩

private theorem uwalk_drop_nodup {n k : Nat} (E : List (SwitchEdge n k))
    (p : List (Fin n)) (u v x : Fin n) (hnd : p.Nodup) (hw : UWalk E u v p) (hx : x ∈ p) :
    ∃ q : List (Fin n), q.Nodup ∧ x ∉ q ∧ UWalk E x v q := by
  induction p generalizing u with
  | nil => cases hx
  | cons w rest ih =>
    simp only [List.nodup_cons] at hnd
    rcases hnd with ⟨hwnot, hnd_rest⟩
    rcases hw with ⟨_, hrest⟩
    cases hx with
    | head => exact ⟨rest, hnd_rest, hwnot, hrest⟩
    | tail _ hmem => exact ih w hnd_rest hrest hmem

private theorem uwalk_to_nodup {n k : Nat} (E : List (SwitchEdge n k))
    (p : List (Fin n)) (u v : Fin n) (hw : UWalk E u v p) :
    ∃ q : List (Fin n), q.Nodup ∧ UWalk E u v q := by
  induction p generalizing u with
  | nil => exact ⟨[], List.nodup_nil, hw⟩
  | cons w rest ih =>
    rcases hw with ⟨hedge, hrest⟩
    obtain ⟨q, hqnd, hqw⟩ := ih w hrest
    by_cases hmem : w ∈ q
    · obtain ⟨q', hq'nd, hwnot, hq'w⟩ := uwalk_drop_nodup E q w v w hqnd hqw hmem
      exact ⟨w :: q', List.nodup_cons.mpr ⟨hwnot, hq'nd⟩, hedge, hq'w⟩
    · exact ⟨w :: q, List.nodup_cons.mpr ⟨hmem, hqnd⟩, hedge, hqw⟩

private theorem uwalk_to_reachSteps {n k : Nat} (E : List (SwitchEdge n k))
    (p : List (Fin n)) (u v : Fin n) (hw : UWalk E u v p) :
    reachSteps E p.length u v = true := by
  induction p generalizing u with
  | nil => simp only [UWalk] at hw; simp [reachSteps, hw]
  | cons w rest ih =>
    rcases hw with ⟨hedge, hrest⟩
    simp only [List.length_cons, reachSteps, Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true]
    exact Or.inr ⟨w, List.mem_finRange w, hedge, ih w hrest⟩

private theorem reachSteps_to_reach {n k : Nat} (E : List (SwitchEdge n k))
    (d : Nat) (u v : Fin n) (h : reachSteps E d u v = true) : Reach E u v := by
  induction d generalizing u with
  | zero =>
    simp only [reachSteps, beq_iff_eq] at h
    rw [h]; exact Reach.refl _
  | succ d ih =>
    unfold reachSteps at h
    simp only [Bool.or_eq_true, beq_iff_eq, List.any_eq_true, Bool.and_eq_true] at h
    rcases h with rfl | ⟨w, _, hedge, hrec⟩
    · exact Reach.refl _
    · exact Reach.step ((hasEdge_iff E u w).mp hedge) (ih w hrec)

private theorem reachBool_iff_reach {n k : Nat} (E : List (SwitchEdge n k)) (u v : Fin n) :
    reachBool E u v = true ↔ Reach E u v := by
  constructor
  · exact reachSteps_to_reach E n u v
  · intro h
    obtain ⟨p, hp⟩ := reach_to_uwalk h
    obtain ⟨q, hqnd, hqw⟩ := uwalk_to_nodup E p u v hp
    have hlen : q.length ≤ n := by
      have h1 := nodup_length_le_subset q (List.finRange n) hqnd (fun x _ => List.mem_finRange x)
      simpa [List.length_finRange] using h1
    exact reachSteps_le_mono E hlen u v (uwalk_to_reachSteps E q u v hqw)

private theorem reach_mono_sub {n k : Nat} {E1 E2 : List (SwitchEdge n k)}
    (hsub : ∀ e ∈ E1, e ∈ E2) {u v : Fin n} (h : Reach E1 u v) : Reach E2 u v := by
  induction h with
  | refl _ => exact Reach.refl _
  | step hedge _ ih =>
    rcases hedge with ⟨e, he, hdir⟩
    exact Reach.step ⟨e, hsub e he, hdir⟩ ih

/-- Vertex `u` is the canonical minimum-index representative of its connected component in `E`. -/
def isCompRep {n k : Nat} (E : List (SwitchEdge n k)) (u : Fin n) : Bool :=
  (List.finRange n).all (fun w => !(decide (w.val < u.val) && reachBool E w u))

/-- Exact connected-component count of `E` on `Fin n`: number of canonical minimum representatives. -/
def compCount {n k : Nat} (E : List (SwitchEdge n k)) : Nat :=
  (List.finRange n).countP (isCompRep E)

private theorem isCompRep_iff {n k : Nat} (E : List (SwitchEdge n k)) (u : Fin n) :
    isCompRep E u = true ↔ ∀ w : Fin n, w.val < u.val → ¬ Reach E w u := by
  simp only [isCompRep, List.all_eq_true]
  constructor
  · intro h w hlt hreach
    have hw := h w (List.mem_finRange w)
    have hr := (reachBool_iff_reach E w u).mpr hreach
    have hd : decide (w.val < u.val) = true := decide_eq_true hlt
    rw [hd, hr] at hw
    cases hw
  · intro h w _
    by_cases hlt : w.val < u.val
    · have hr : reachBool E w u = false := by
        cases hrb : reachBool E w u with
        | false => rfl
        | true => exact absurd ((reachBool_iff_reach E w u).mp hrb) (h w hlt)
      simp [hlt, hr]
    · simp [hlt]

/-- Every vertex `u` has a unique minimum-index reachable representative `r` in its component. -/
private theorem exists_compRep_aux {n k : Nat} (E : List (SwitchEdge n k)) :
    ∀ (m : Nat) (u : Fin n), u.val ≤ m →
      ∃ r : Fin n, Reach E r u ∧ isCompRep E r = true
  | 0, u, hu => by
    refine ⟨u, Reach.refl u, (isCompRep_iff E u).mpr ?_⟩
    intro w hlt; omega
  | m + 1, u, hu => by
    by_cases hrep : isCompRep E u = true
    · exact ⟨u, Reach.refl u, hrep⟩
    · -- Find a strictly smaller vertex `w` reaching `u` constructively over `List.finRange n`
      have hex : ∃ w : Fin n, w.val < u.val ∧ reachBool E w u = true := by
        have hfalse : isCompRep E u = false := by
          cases h : isCompRep E u with
          | false => rfl
          | true => exact absurd h hrep
        simp only [isCompRep, List.all_eq_false] at hfalse
        rcases hfalse with ⟨w, _, hw⟩
        by_cases hlt : w.val < u.val
        · cases hrb : reachBool E w u with
          | true => exact ⟨w, hlt, hrb⟩
          | false => simp [hlt, hrb] at hw
        · simp [hlt] at hw
      rcases hex with ⟨w, hwlt, hwr⟩
      obtain ⟨r, hru, hrrep⟩ := exists_compRep_aux E m w (by omega)
      exact ⟨r, reach_trans hru ((reachBool_iff_reach E w u).mp hwr), hrrep⟩

private theorem exists_compRep {n k : Nat} (E : List (SwitchEdge n k)) (u : Fin n) :
    ∃ r : Fin n, Reach E r u ∧ isCompRep E r = true :=
  exists_compRep_aux E n u (Nat.le_of_lt u.isLt)

private theorem compRep_unique {n k : Nat} (E : List (SwitchEdge n k)) {r1 r2 : Fin n}
    (h1 : isCompRep E r1 = true) (h2 : isCompRep E r2 = true) (hreach : Reach E r1 r2) :
    r1 = r2 := by
  by_cases hlt : r1.val < r2.val
  · exact absurd hreach ((isCompRep_iff E r2).mp h2 r1 hlt)
  · by_cases hgt : r2.val < r1.val
    · exact absurd (reach_symm hreach) ((isCompRep_iff E r1).mp h1 r2 hgt)
    · apply Fin.ext; omega

private theorem reach_cons_iff {n k : Nat} (E : List (SwitchEdge n k)) (e : SwitchEdge n k)
    (x y : Fin n) :
    Reach (e :: E) x y ↔
      Reach E x y ∨
      (Reach E x e.u ∧ Reach E e.v y) ∨
      (Reach E x e.v ∧ Reach E e.u y) := by
  constructor
  · intro h
    induction h with
    | refl _ => exact Or.inl (Reach.refl _)
    | step hedge _ ih =>
      rcases hedge with ⟨e', he', hdir⟩
      cases he' with
      | head =>
        rcases hdir with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
        · rcases ih with h1 | ⟨_, h2⟩ | ⟨_, h2⟩
          · exact Or.inr (Or.inl ⟨Reach.refl _, h1⟩)
          · exact Or.inr (Or.inl ⟨Reach.refl _, h2⟩)
          · exact Or.inl h2
        · rcases ih with h1 | ⟨_, h2⟩ | ⟨_, h2⟩
          · exact Or.inr (Or.inr ⟨Reach.refl _, h1⟩)
          · exact Or.inl h2
          · exact Or.inr (Or.inr ⟨Reach.refl _, h2⟩)
      | tail _ hmem =>
        have hstep : Reach E _ _ := Reach.step ⟨e', hmem, hdir⟩ (Reach.refl _)
        rcases ih with h1 | ⟨h1, h2⟩ | ⟨h1, h2⟩
        · exact Or.inl (reach_trans hstep h1)
        · exact Or.inr (Or.inl ⟨reach_trans hstep h1, h2⟩)
        · exact Or.inr (Or.inr ⟨reach_trans hstep h1, h2⟩)
  · rintro (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
    · exact reach_mono_sub (fun _ hx => List.mem_cons_of_mem e hx) h
    · have he1 : Reach (e :: E) e.u e.v :=
        Reach.step ⟨e, List.mem_cons_self .., Or.inl ⟨rfl, rfl⟩⟩ (Reach.refl _)
      exact reach_trans (reach_mono_sub (fun _ hx => List.mem_cons_of_mem e hx) h1)
        (reach_trans he1 (reach_mono_sub (fun _ hx => List.mem_cons_of_mem e hx) h2))
    · have he2 : Reach (e :: E) e.v e.u :=
        Reach.step ⟨e, List.mem_cons_self .., Or.inr ⟨rfl, rfl⟩⟩ (Reach.refl _)
      exact reach_trans (reach_mono_sub (fun _ hx => List.mem_cons_of_mem e hx) h1)
        (reach_trans he2 (reach_mono_sub (fun _ hx => List.mem_cons_of_mem e hx) h2))

/-- Theorem 6: The empty edge set on `Fin n` has exactly `n` connected components. -/
theorem empty_compCount_eq_n (n k : Nat) : compCount (n := n) (k := k) [] = n := by
  have hall : ∀ u ∈ List.finRange n, isCompRep (n := n) (k := k) [] u = true := by
    intro u _
    rw [isCompRep_iff]
    intro w hlt hreach
    cases hreach with
    | refl => omega
    | step hedge _ => rcases hedge with ⟨_, hmem, _⟩; cases hmem
  have h1 : (List.finRange n).countP (isCompRep (n := n) (k := k) []) = (List.finRange n).length := by
    exact List.countP_eq_length.mpr hall
  simpa [compCount, List.length_finRange] using h1

private theorem countP_single_drop {α : Type} [DecidableEq α]
    (l : List α) (p q : α → Bool) (x0 : α) (hnd : l.Nodup) (hmem : x0 ∈ l)
    (hp0 : p x0 = true) (hq0 : q x0 = false)
    (hother : ∀ x ∈ l, x ≠ x0 → q x = p x) :
    l.countP q + 1 = l.countP p := by
  induction l with
  | nil => cases hmem
  | cons a tl ih =>
    simp only [List.nodup_cons] at hnd
    rcases hnd with ⟨hnot, hnd_tl⟩
    simp only [List.countP_cons]
    by_cases ha : a = x0
    · subst ha
      have htl_eq : tl.countP q = tl.countP p := by
        have haux : ∀ m : List α, (∀ y ∈ m, q y = p y) → m.countP q = m.countP p := by
          intro m
          induction m with
          | nil => intro _; rfl
          | cons b bs ihb =>
            intro h
            simp only [List.countP_cons, h b (List.mem_cons_self ..),
                       ihb (fun y hy => h y (List.mem_cons_of_mem b hy))]
        exact haux tl (fun y hy => hother y (List.mem_cons_of_mem a hy) (fun h => hnot (h ▸ hy)))
      rw [hp0, hq0, htl_eq]; simp
    · have hmem_tl : x0 ∈ tl := by
        cases hmem with
        | head => exact absurd rfl ha
        | tail _ h => exact h
      have ha_eq : q a = p a := hother a (List.mem_cons_self ..) ha
      rw [ha_eq]
      have hrec := ih hnd_tl hmem_tl (fun y hy => hother y (List.mem_cons_of_mem a hy))
      cases p a <;> simp <;> omega

private theorem countP_le_of_imp {α : Type} (l : List α) (p q : α → Bool)
    (himp : ∀ x ∈ l, p x = true → q x = true) :
    l.countP p ≤ l.countP q := by
  induction l with
  | nil => exact Nat.zero_le _
  | cons a tl ih =>
    simp only [List.countP_cons]
    have htl := ih (fun x hx => himp x (List.mem_cons_of_mem a hx))
    cases hp : p a with
    | false => cases q a <;> simp <;> omega
    | true =>
      have hq : q a = true := himp a (List.mem_cons_self ..) hp
      rw [hq]; simp; omega

/-- Theorem 7 (Exact Bridge-Merge & Cycle-Invariance Component Identity):
    Adding a bridge edge `e` (`¬ Reach E e.u e.v`) decreases `compCount` by exactly `1`,
    while adding a cycle edge (`Reach E e.u e.v`) leaves `compCount` unchanged. -/
theorem add_edge_compCount_change {n k : Nat} (E : List (SwitchEdge n k)) (e : SwitchEdge n k) :
    (¬ Reach E e.u e.v → compCount (e :: E) + 1 = compCount E) ∧
    (Reach E e.u e.v → compCount (e :: E) = compCount E) := by
  constructor
  · intro hdisj
    obtain ⟨ru, hru_reach, hru_rep⟩ := exists_compRep E e.u
    obtain ⟨rv, hrv_reach, hrv_rep⟩ := exists_compRep E e.v
    have hne : ru ≠ rv := by
      intro h; subst h
      exact hdisj (reach_trans (reach_symm hru_reach) hrv_reach)
    -- Let `rMax` be the larger of `ru, rv` and `rMin` the smaller.
    let rMax : Fin n := if ru.val < rv.val then rv else ru
    let rMin : Fin n := if ru.val < rv.val then ru else rv
    have hr_lt : rMin.val < rMax.val := by
      simp only [rMin, rMax]
      by_cases h : ru.val < rv.val
      · simp [h]
      · have hne_val : ru.val ≠ rv.val := fun hv => hne (Fin.ext hv)
        simp [h]; omega
    have hrMax_rep : isCompRep E rMax = true := by
      simp only [rMax]; split <;> assumption
    have hrMin_to_rMax : Reach (e :: E) rMin rMax := by
      rw [reach_cons_iff]
      simp only [rMin, rMax]
      by_cases h : ru.val < rv.val
      · simp only [h, ↓reduceIte]
        exact Or.inr (Or.inl ⟨hru_reach, reach_symm hrv_reach⟩)
      · simp only [h, ↓reduceIte]
        exact Or.inr (Or.inr ⟨hrv_reach, reach_symm hru_reach⟩)
    have hrMax_not_rep : isCompRep (e :: E) rMax = false := by
      cases h : isCompRep (e :: E) rMax with
      | false => rfl
      | true =>
        exact absurd hrMin_to_rMax ((isCompRep_iff (e :: E) rMax).mp h rMin hr_lt)
    apply countP_single_drop (List.finRange n) (isCompRep E) (isCompRep (e :: E)) rMax
      (List.nodup_finRange n) (List.mem_finRange rMax) hrMax_rep hrMax_not_rep
    intro x _ hx_ne
    apply Bool.eq_iff_iff.mpr
    rw [isCompRep_iff, isCompRep_iff]
    constructor
    · intro h w hlt hr
      exact h w hlt (reach_mono_sub (fun _ hm => List.mem_cons_of_mem e hm) hr)
    · intro h w hlt hr
      rw [reach_cons_iff] at hr
      rcases hr with hrE | ⟨hwu, hvx⟩ | ⟨hwv, hux⟩
      · exact h w hlt hrE
      · -- `x` is in `e.v`'s component AND `w` is in `e.u`'s component, so `rv = x` (if x is rep)
        have hrx : rv = x := compRep_unique E hrv_rep ((isCompRep_iff E x).mpr h) (reach_trans hrv_reach hvx)
        -- Since `w` is in `e.u`'s component and `ru` is rep of `e.u`, `ru.val ≤ w.val < x.val = rv.val`
        have hru_le_w : ru.val ≤ w.val := by
          by_cases hwl : w.val < ru.val
          · exact absurd (reach_trans hwu (reach_symm hru_reach)) ((isCompRep_iff E ru).mp hru_rep w hwl)
          · omega
        have hruv : ru.val < rv.val := by omega
        have hrmax_eq : rMax = rv := by simp [rMax, hruv]
        exact hx_ne (by rw [hrmax_eq, hrx])
      · have hrx : ru = x := compRep_unique E hru_rep ((isCompRep_iff E x).mpr h) (reach_trans hru_reach hux)
        have hrv_le_w : rv.val ≤ w.val := by
          by_cases hwl : w.val < rv.val
          · exact absurd (reach_trans hwv (reach_symm hrv_reach)) ((isCompRep_iff E rv).mp hrv_rep w hwl)
          · omega
        have hnot_uv : ¬ (ru.val < rv.val) := by omega
        have hrmax_eq : rMax = ru := by simp [rMax, hnot_uv]
        exact hx_ne (by rw [hrmax_eq, hrx])
  · intro hconn
    have heq_reach : ∀ x y : Fin n, Reach (e :: E) x y ↔ Reach E x y := by
      intro x y
      rw [reach_cons_iff]
      constructor
      · rintro (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
        · exact h
        · exact reach_trans h1 (reach_trans hconn h2)
        · exact reach_trans h1 (reach_trans (reach_symm hconn) h2)
      · exact Or.inl
    simp only [compCount]
    have hrep_eq : ∀ u ∈ List.finRange n, isCompRep (e :: E) u = isCompRep E u := by
      intro u _
      apply Bool.eq_iff_iff.mpr
      rw [isCompRep_iff, isCompRep_iff]
      constructor
      · intro h w hlt hr; exact h w hlt ((heq_reach w u).mpr hr)
      · intro h w hlt hr; exact h w hlt ((heq_reach w u).mp hr)
    -- Prove countP equality cleanly by induction on list
    have haux : ∀ l : List (Fin n), (∀ u ∈ l, isCompRep (e :: E) u = isCompRep E u) →
        l.countP (isCompRep (e :: E)) = l.countP (isCompRep E) := by
      intro l
      induction l with
      | nil => intro _; rfl
      | cons a tl ih =>
        intro ha
        simp only [List.countP_cons, ha a (List.mem_cons_self ..),
                   ih (fun u hu => ha u (List.mem_cons_of_mem a hu))]
    exact haux (List.finRange n) hrep_eq

/-- Graphic matroid `M₁` independence (`IsForest`): every edge connects distinct components. -/
def IsForest {n k : Nat} : List (SwitchEdge n k) → Prop
  | [] => True
  | e :: F => IsForest F ∧ ¬ Reach F e.u e.v

private theorem isForest_hereditary_filter {n k : Nat} (F : List (SwitchEdge n k))
    (p : SwitchEdge n k → Bool) (hF : IsForest F) : IsForest (F.filter p) := by
  induction F with
  | nil => trivial
  | cons e tl ih =>
    rcases hF with ⟨htl, hdisj⟩
    simp only [List.filter_cons]
    cases p e with
    | false => exact ih htl
    | true =>
      refine ⟨ih htl, ?_⟩
      intro hreach
      exact hdisj (reach_mono_sub (fun x hx => (List.mem_filter.mp hx).1) hreach)

/-- Theorem 8 (Euler Connected-Component Forest Identity & Spanning-Tree Cardinality):
    Every acyclic forest `F` on `Fin n` obeys `compCount F + F.length = n`.
    For `n ≥ 1`, `F.length ≤ n - 1`, and `F` is a spanning tree (`compCount F = 1`) iff `F.length = n - 1`. -/
theorem forest_euler_component_identity {n k : Nat} (F : List (SwitchEdge n k)) (hF : IsForest F) :
    compCount F + F.length = n ∧
    (1 ≤ n → F.length ≤ n - 1 ∧ (compCount F = 1 ↔ F.length = n - 1)) := by
  have heuler : compCount F + F.length = n := by
    induction F with
    | nil => simp [empty_compCount_eq_n]
    | cons e tl ih =>
      rcases hF with ⟨htl, hdisj⟩
      have hdrop := (add_edge_compCount_change tl e).1 hdisj
      have hrec := ih htl
      simp only [List.length_cons]
      omega
  refine ⟨heuler, ?_⟩
  intro hn
  have hpos : 1 ≤ compCount F := by
    obtain ⟨r, _, hr⟩ := exists_compRep F ⟨0, by omega⟩
    have hge := List.countP_pos_iff.mpr ⟨r, List.mem_finRange r, hr⟩
    exact hge
  exact ⟨by omega, by omega⟩

/-- Theorem 9 (Graphic Matroid `M₁` Monotonicity & Exact Rank Upper Bound):
    If every edge of `I` lies in `S`, then `compCount S ≤ compCount I`; consequently every
    forest `I` inside `S` satisfies `I.length ≤ n - compCount S`. -/
theorem graphicMatroid_rank_bound {n k : Nat}
    (I S : List (SwitchEdge n k)) (hI : IsForest I) (hsub : ∀ e ∈ I, e ∈ S) :
    compCount S ≤ compCount I ∧ I.length ≤ n - compCount S := by
  have hle : compCount S ≤ compCount I := by
    apply countP_le_of_imp
    intro u _ hu
    rw [isCompRep_iff] at hu ⊢
    intro w hlt hr
    exact hu w hlt (reach_mono_sub hsub hr)
  have heuler := (forest_euler_component_identity I hI).1
  exact ⟨hle, by omega⟩

/-- Theorem 10 (Edmonds 1970 Matroid Intersection Weak Duality for Graphic `M₁` ∩ Partition `M₂`):
    For EVERY common independent set `I` (`IsForest I ∧ IsPartitionIndep I`) contained in `E`,
    and EVERY bipartition `E ⊆ S ∪ T`, we have:
      `I.length ≤ (n - compCount S) + partitionRank T`. -/
theorem edmonds_matroid_intersection_weak_duality {n k : Nat}
    (I S T : List (SwitchEdge n k))
    (hF : IsForest I) (hP : IsPartitionIndep I)
    (hcov : ∀ e ∈ I, e ∈ S ∨ e ∈ T) :
    I.length ≤ (n - compCount S) + partitionRank T := by
  let inS : SwitchEdge n k → Bool := fun e => decide (e ∈ S)
  let IS := I.filter inS
  let IT := I.filter (fun e => !inS e)
  have hlen_split : IS.length + IT.length = I.length := by
    have haux : ∀ l : List (SwitchEdge n k),
        (l.filter inS).length + (l.filter (fun e => !inS e)).length = l.length := by
      intro l
      induction l with
      | nil => rfl
      | cons a tl ih =>
        simp only [List.filter_cons]
        cases inS a <;> simp <;> omega
    exact haux I
  have hIS_forest : IsForest IS := isForest_hereditary_filter I inS hF
  have hIS_sub : ∀ e ∈ IS, e ∈ S := by
    intro e he
    have := (List.mem_filter.mp he).2
    exact of_decide_eq_true this
  have hIT_indep : IsPartitionIndep IT := (partitionMatroid_empty_and_hereditary.2 I (fun e => !inS e) hP)
  have hIT_sub : ∀ e ∈ IT, e ∈ T := by
    intro e he
    rcases List.mem_filter.mp he with ⟨heI, hnotS⟩
    have hns : e ∉ S := by
      simp only [inS, Bool.not_eq_true', decide_eq_false_iff_not] at hnotS
      exact hnotS
    rcases hcov e heI with hS | hT
    · exact absurd hS hns
    · exact hT
  have h1 := (graphicMatroid_rank_bound IS S hIS_forest hIS_sub).2
  have h2 := partitionMatroid_rank_bound IT T hIT_indep hIT_sub
  omega

/-! ==========================================================================
    PILLAR 3: EXACT SHIFTED-WEIGHT GLOBAL-CON SWITCHING EQUIVALENCE THEOREM
              (RESOLVES v1 EQ. (2) DEFECT END-TO-END)
    ========================================================================== -/

def sumWeights {n k : Nat} (L : List (SwitchEdge n k)) : Nat :=
  (L.map (·.weight)).sum

def sumShifted {n k : Nat} (wMin : Fin k → Nat) (L : List (SwitchEdge n k)) : Nat :=
  (L.map (shiftedWeight wMin)).sum

def sumMinWeights {k : Nat} (wMin : Fin k → Nat) : Nat :=
  ((List.finRange k).map wMin).sum

private theorem sum_map_add_of_le {α : Type} (l : List α) (f g : α → Nat)
    (hle : ∀ x ∈ l, g x ≤ f x) :
    (l.map (fun x => f x - g x)).sum + (l.map g).sum = (l.map f).sum := by
  induction l with
  | nil => rfl
  | cons a tl ih =>
    simp only [List.map_cons, List.sum_cons]
    have ha := hle a (List.mem_cons_self ..)
    have htl := ih (fun x hx => hle x (List.mem_cons_of_mem a hx))
    omega

private theorem sum_sublist_le_of_nodup {α : Type} [DecidableEq α]
    (l1 l2 : List α) (f : α → Nat) (hnd1 : l1.Nodup) (hsub : ∀ x ∈ l1, x ∈ l2) :
    (l1.map f).sum ≤ (l2.map f).sum := by
  induction l1 generalizing l2 with
  | nil => exact Nat.zero_le _
  | cons a tl ih =>
    simp only [List.nodup_cons] at hnd1
    rcases hnd1 with ⟨hanot, hnd_tl⟩
    have ha : a ∈ l2 := hsub a (List.mem_cons_self ..)
    have hsub' : ∀ x ∈ tl, x ∈ l2.erase a := by
      intro x hx
      have hxa : x ≠ a := fun h => hanot (h ▸ hx)
      exact (List.mem_erase_of_ne hxa).mpr (hsub x (List.mem_cons_of_mem a hx))
    have hrec := ih (l2.erase a) hnd_tl hsub'
    have herase_sum : f a + ((l2.erase a).map f).sum = (l2.map f).sum := by
      clear ih hrec hsub' hsub hnd_tl hanot
      induction l2 with
      | nil => cases ha
      | cons b bs ihb =>
        by_cases hab : b = a
        · subst hab; simp [List.erase_cons_head]
        · have hba : (b == a) = false := beq_false_of_ne hab
          have hmem_bs : a ∈ bs := by
            cases ha with
            | head => exact absurd rfl hab
            | tail _ h => exact h
          simp only [List.erase_cons, hba, Bool.false_eq_true, ↓reduceIte, List.map_cons, List.sum_cons]
          have := ihb hmem_bs
          omega
    simp only [List.map_cons, List.sum_cons]
    omega

/-- Theorem 11 (Unconditional Shifted-Weight Subset Lower Bound — Repaired Eq. (2) Part A):
    For EVERY valid configuration `cfg` with floor `wMin s ≤ (cfg s).weight` and EVERY
    `M₂`-independent subset `T` of `configEdges cfg`,
      `sumShifted wMin T + sumMinWeights wMin ≤ sumWeights (configEdges cfg)`. -/
theorem shifted_weight_subset_lower_bound {n k : Nat}
    (E : List (SwitchEdge n k)) (wMin : Fin k → Nat)
    (hfloor : ∀ e ∈ E, wMin e.sw ≤ e.weight)
    (cfg : Fin k → SwitchEdge n k) (hcfg : IsValidConfig E cfg)
    (T : List (SwitchEdge n k)) (hP : IsPartitionIndep T)
    (hsub : ∀ e ∈ T, e ∈ configEdges cfg) :
    sumShifted wMin T + sumMinWeights wMin ≤ sumWeights (configEdges cfg) := by
  have hcfg_floor : ∀ e ∈ configEdges cfg, wMin e.sw ≤ e.weight := by
    intro e he
    obtain ⟨s, _, rfl⟩ := List.mem_map.mp he
    exact hfloor (cfg s) (hcfg s).1
  have hdecomp : sumShifted wMin (configEdges cfg) + sumMinWeights wMin = sumWeights (configEdges cfg) := by
    have h1 := sum_map_add_of_le (configEdges cfg) (·.weight) (fun e => wMin e.sw) hcfg_floor
    have hmin_eq : ((configEdges cfg).map (fun e => wMin e.sw)).sum = sumMinWeights wMin := by
      simp only [configEdges, sumMinWeights, List.map_map]
      congr 1
      apply List.map_congr_left
      intro s _
      simp [(hcfg s).2]
    rw [hmin_eq] at h1
    exact h1
  have hT_nodup : T.Nodup := by
    have haux : ∀ l : List (SwitchEdge n k), (l.map (·.sw)).Nodup → l.Nodup := by
      intro l
      induction l with
      | nil => intro _; exact List.nodup_nil
      | cons a tl ih =>
        intro h
        simp only [List.map_cons, List.nodup_cons] at h
        exact List.nodup_cons.mpr ⟨fun hm => h.1 (List.mem_map.mpr ⟨a, hm, rfl⟩), ih h.2⟩
    exact haux T hP
  have hT_le : sumShifted wMin T ≤ sumShifted wMin (configEdges cfg) :=
    sum_sublist_le_of_nodup T (configEdges cfg) (shiftedWeight wMin) hT_nodup hsub
  omega

/-- Theorem 12 (Repaired Eq. (2) Budget Inequality — Explicit Hypothesis `w(c) ≤ λ`):
    Conditioned explicitly on `sumWeights (configEdges cfg) ≤ lam`, every `M₂`-independent
    spanning tree `T ⊆ configEdges cfg` obeys `sumShifted wMin T + sumMinWeights wMin ≤ lam`. -/
theorem repaired_eq2_budget_bound {n k : Nat}
    (E : List (SwitchEdge n k)) (wMin : Fin k → Nat)
    (hfloor : ∀ e ∈ E, wMin e.sw ≤ e.weight)
    (cfg : Fin k → SwitchEdge n k) (hcfg : IsValidConfig E cfg)
    (lam : Nat) (hbudget : sumWeights (configEdges cfg) ≤ lam)
    (T : List (SwitchEdge n k)) (hP : IsPartitionIndep T)
    (hsub : ∀ e ∈ T, e ∈ configEdges cfg) :
    sumShifted wMin T + sumMinWeights wMin ≤ lam := by
  have hlb := shifted_weight_subset_lower_bound E wMin hfloor cfg hcfg T hP hsub
  omega

/-- Complete a partial `M₂`-independent set `T` into a full configuration by selecting the
    minimum-weight edge `minEdge s` on every switch `s` not used by `T`. -/
def completeConfig {n k : Nat} (T : List (SwitchEdge n k)) (minEdge : Fin k → SwitchEdge n k)
    (s : Fin k) : SwitchEdge n k :=
  match T.find? (fun e => e.sw == s) with
  | some e => e
  | none => minEdge s

private theorem find_eq_some_of_mem_nodup_sw {n k : Nat}
    (T : List (SwitchEdge n k)) (hP : IsPartitionIndep T) (e : SwitchEdge n k) (he : e ∈ T) :
    T.find? (fun x => x.sw == e.sw) = some e := by
  induction T with
  | nil => cases he
  | cons a tl ih =>
    simp only [IsPartitionIndep, List.map_cons, List.nodup_cons] at hP
    rcases hP with ⟨hanot, htl⟩
    simp only [List.find?_cons]
    cases he with
    | head => simp
    | tail _ hmem =>
      have hne : (a.sw == e.sw) = false := by
        cases h : (a.sw == e.sw) with
        | false => rfl
        | true =>
          have heq : a.sw = e.sw := beq_iff_eq.mp h
          exact absurd (List.mem_map.mpr ⟨e, hmem, heq.symm⟩) hanot
      rw [hne]
      exact ih htl hmem

/-- Theorem 13 (Optimal Spanning-Tree Completion — Exact Converse):
    Extending any common independent spanning tree `T ∈ M₁ ∩ M₂` by choosing `minEdge s`
    (with `(minEdge s).weight = wMin s`) on every switch unused by `T` produces a valid
    connected configuration `completeConfig T minEdge` whose EXACT total weight equals
    `sumShifted wMin T + sumMinWeights wMin`. -/
theorem optimal_spanning_tree_completion {n k : Nat}
    (E : List (SwitchEdge n k)) (wMin : Fin k → Nat)
    (hfloor : ∀ e ∈ E, wMin e.sw ≤ e.weight)
    (minEdge : Fin k → SwitchEdge n k)
    (hmin_valid : IsValidConfig E minEdge)
    (hmin_wt : ∀ s : Fin k, (minEdge s).weight = wMin s)
    (T : List (SwitchEdge n k))
    (hP : IsPartitionIndep T) (hT_sub : ∀ e ∈ T, e ∈ E) :
    let cfg := completeConfig T minEdge
    IsValidConfig E cfg ∧
    (∀ e ∈ T, e ∈ configEdges cfg) ∧
    compCount (configEdges cfg) ≤ compCount T ∧
    sumWeights (configEdges cfg) = sumShifted wMin T + sumMinWeights wMin := by
  intro cfg
  have hvalid : IsValidConfig E cfg := by
    intro s
    simp only [cfg, completeConfig]
    cases hf : T.find? (fun e => e.sw == s) with
    | none => exact hmin_valid s
    | some e =>
      have hmem := List.mem_of_find?_eq_some hf
      have hsw := List.find?_some hf
      exact ⟨hT_sub e hmem, beq_iff_eq.mp hsw⟩
  have hT_in_cfg : ∀ e ∈ T, e ∈ configEdges cfg := by
    intro e he
    have hf := find_eq_some_of_mem_nodup_sw T hP e he
    have hcfg_e : cfg e.sw = e := by simp [cfg, completeConfig, hf]
    exact List.mem_map.mpr ⟨e.sw, List.mem_finRange e.sw, hcfg_e⟩
  have hcomp : compCount (configEdges cfg) ≤ compCount T := by
    apply countP_le_of_imp
    intro u _ hu
    rw [isCompRep_iff] at hu ⊢
    intro w hlt hr
    exact hu w hlt (reach_mono_sub hT_in_cfg hr)
  -- Exact weight identity: shiftedWeight of every unused switch is 0!
  have hcfg_floor : ∀ e ∈ configEdges cfg, wMin e.sw ≤ e.weight := by
    intro e he
    obtain ⟨s, _, rfl⟩ := List.mem_map.mp he
    exact hfloor (cfg s) (hvalid s).1
  have hdecomp : sumShifted wMin (configEdges cfg) + sumMinWeights wMin = sumWeights (configEdges cfg) := by
    have h1 := sum_map_add_of_le (configEdges cfg) (·.weight) (fun e => wMin e.sw) hcfg_floor
    have hmin_eq : ((configEdges cfg).map (fun e => wMin e.sw)).sum = sumMinWeights wMin := by
      simp only [configEdges, sumMinWeights, List.map_map]
      congr 1
      apply List.map_congr_left
      intro s _; simp [(hvalid s).2]
    rw [hmin_eq] at h1
    exact h1
  -- Show `sumShifted wMin (configEdges cfg) = sumShifted wMin T`
  have hshift_eq : sumShifted wMin (configEdges cfg) = sumShifted wMin T := by
    have hcfg_nodup : (configEdges cfg).Nodup := by
      have haux : ∀ l : List (SwitchEdge n k), (l.map (·.sw)).Nodup → l.Nodup := by
        intro l
        induction l with
        | nil => intro _; exact List.nodup_nil
        | cons a tl ih =>
          intro h; simp only [List.map_cons, List.nodup_cons] at h
          exact List.nodup_cons.mpr ⟨fun hm => h.1 (List.mem_map.mpr ⟨a, hm, rfl⟩), ih h.2⟩
      exact haux (configEdges cfg) (validConfig_isPartitionIndep E cfg hvalid).1
    have hT_nodup : T.Nodup := by
      have haux : ∀ l : List (SwitchEdge n k), (l.map (·.sw)).Nodup → l.Nodup := by
        intro l
        induction l with
        | nil => intro _; exact List.nodup_nil
        | cons a tl ih =>
          intro h; simp only [List.map_cons, List.nodup_cons] at h
          exact List.nodup_cons.mpr ⟨fun hm => h.1 (List.mem_map.mpr ⟨a, hm, rfl⟩), ih h.2⟩
      exact haux T hP
    have hle1 : sumShifted wMin T ≤ sumShifted wMin (configEdges cfg) :=
      sum_sublist_le_of_nodup T (configEdges cfg) (shiftedWeight wMin) hT_nodup hT_in_cfg
    -- Every edge in `configEdges cfg` NOT in `T` has shiftedWeight = 0!
    have hzero : ∀ e ∈ configEdges cfg, e ∉ T → shiftedWeight wMin e = 0 := by
      intro e he hnotT
      obtain ⟨s, _, rfl⟩ := List.mem_map.mp he
      simp only [cfg, completeConfig] at hnotT ⊢
      cases hf : T.find? (fun x => x.sw == s) with
      | some x =>
        have hxT := List.mem_of_find?_eq_some hf
        rw [hf] at hnotT
        exact absurd hxT hnotT
      | none =>
        simp only [shiftedWeight, (hmin_valid s).2, hmin_wt s]
        omega
    have hfilt_sum : sumShifted wMin (configEdges cfg) =
        sumShifted wMin ((configEdges cfg).filter (fun e => decide (e ∈ T))) := by
      have haux : ∀ l : List (SwitchEdge n k),
          (∀ e ∈ l, e ∉ T → shiftedWeight wMin e = 0) →
          (l.map (shiftedWeight wMin)).sum =
            ((l.filter (fun e => decide (e ∈ T))).map (shiftedWeight wMin)).sum := by
        intro l
        induction l with
        | nil => intro _; rfl
        | cons a tl ih =>
          intro hz
          simp only [List.filter_cons]
          by_cases ha : a ∈ T
          · simp only [ha, decide_true, ↓reduceIte, List.map_cons, List.sum_cons]
            have := ih (fun e he => hz e (List.mem_cons_of_mem a he))
            omega
          · simp only [ha, decide_false, Bool.false_eq_true, ↓reduceIte, List.map_cons, List.sum_cons]
            have hz0 := hz a (List.mem_cons_self ..) ha
            have := ih (fun e he => hz e (List.mem_cons_of_mem a he))
            omega
      exact haux (configEdges cfg) hzero
    have hfilt_nodup : ((configEdges cfg).filter (fun e => decide (e ∈ T))).Nodup :=
      hcfg_nodup.filter _
    have hle2 : sumShifted wMin ((configEdges cfg).filter (fun e => decide (e ∈ T))) ≤ sumShifted wMin T :=
      sum_sublist_le_of_nodup _ T (shiftedWeight wMin) hfilt_nodup
        (fun e he => of_decide_eq_true (List.mem_filter.mp he).2)
    omega
  exact ⟨hvalid, hT_in_cfg, hcomp, by omega⟩

-- Spanning-forest extraction from any connected edge list (greedy cycle elimination).
private def extractForest {n k : Nat} : List (SwitchEdge n k) → List (SwitchEdge n k)
  | [] => []
  | e :: tl =>
    let F := extractForest tl
    if reachBool F e.u e.v then F else e :: F

private theorem extractForest_props {n k : Nat} (L : List (SwitchEdge n k)) :
    IsForest (extractForest L) ∧
    (∀ e ∈ extractForest L, e ∈ L) ∧
    (∀ u v : Fin n, Reach (extractForest L) u v ↔ Reach L u v) ∧
    (IsPartitionIndep L → IsPartitionIndep (extractForest L)) := by
  induction L with
  | nil => exact ⟨trivial, fun _ h => h, fun _ _ => Iff.rfl, fun h => h⟩
  | cons e tl ih =>
    rcases ih with ⟨hF, hsub, hreach, hP⟩
    simp only [extractForest]
    cases hr : reachBool (extractForest tl) e.u e.v with
    | true =>
      have hre : Reach (extractForest tl) e.u e.v := (reachBool_iff_reach _ _ _).mp hr
      refine ⟨hF, fun x hx => List.mem_cons_of_mem e (hsub x hx), ?_, ?_⟩
      · intro u v
        rw [reach_cons_iff]
        constructor
        · intro h; exact Or.inl ((hreach u v).mp h)
        · rintro (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
          · exact (hreach u v).mpr h
          · exact reach_trans ((hreach u e.u).mpr h1) (reach_trans hre ((hreach e.v v).mpr h2))
          · exact reach_trans ((hreach u e.v).mpr h1) (reach_trans (reach_symm hre) ((hreach e.u v).mpr h2))
      · intro hPl
        simp only [IsPartitionIndep, List.map_cons, List.nodup_cons] at hPl
        exact hP hPl.2
    | false =>
      simp only [Bool.false_eq_true, ↓reduceIte]
      have hdisj : ¬ Reach (extractForest tl) e.u e.v := fun h => by
        rw [(reachBool_iff_reach _ _ _).mpr h] at hr; cases hr
      refine ⟨⟨hF, hdisj⟩, ?_, ?_, ?_⟩
      · intro x hx
        cases hx with
        | head => exact List.mem_cons_self ..
        | tail _ hm => exact List.mem_cons_of_mem e (hsub x hm)
      · intro u v
        rw [reach_cons_iff, reach_cons_iff]
        constructor
        · rintro (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
          · exact Or.inl ((hreach u v).mp h)
          · exact Or.inr (Or.inl ⟨(hreach u e.u).mp h1, (hreach e.v v).mp h2⟩)
          · exact Or.inr (Or.inr ⟨(hreach u e.v).mp h1, (hreach e.u v).mp h2⟩)
        · rintro (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
          · exact Or.inl ((hreach u v).mpr h)
          · exact Or.inr (Or.inl ⟨(hreach u e.u).mpr h1, (hreach e.v v).mpr h2⟩)
          · exact Or.inr (Or.inr ⟨(hreach u e.v).mpr h1, (hreach e.u v).mpr h2⟩)
      · intro hPl
        simp only [IsPartitionIndep, List.map_cons, List.nodup_cons] at hPl ⊢
        refine ⟨?_, hP hPl.2⟩
        intro hmem
        obtain ⟨x, hx, hsw⟩ := List.mem_map.mp hmem
        exact hPl.1 (List.mem_map.mpr ⟨x, hsub x hx, hsw⟩)

/-- Theorem 14 (Exact Global-Con Switching ↔ Shifted-Weight Matroid Intersection Equivalence):
    For every switch-multigraph `E` on `n ≥ 1` vertices and `k` switches with minimum-weight
    selectors `minEdge`, and every budget `lam : Nat`:
      `(∃ valid connected config cfg with weight ≤ lam)`
      `↔ (∃ common independent spanning tree T ∈ M₁ ∩ M₂ inside E with sumShifted T + sumMinWeights ≤ lam)`. -/
theorem global_con_switching_exact_min_equivalence {n k : Nat} (hn : 1 ≤ n)
    (E : List (SwitchEdge n k)) (wMin : Fin k → Nat)
    (hfloor : ∀ e ∈ E, wMin e.sw ≤ e.weight)
    (minEdge : Fin k → SwitchEdge n k)
    (hmin_valid : IsValidConfig E minEdge)
    (hmin_wt : ∀ s : Fin k, (minEdge s).weight = wMin s)
    (lam : Nat) :
    (∃ cfg : Fin k → SwitchEdge n k,
      IsValidConfig E cfg ∧ compCount (configEdges cfg) = 1 ∧ sumWeights (configEdges cfg) ≤ lam) ↔
    (∃ T : List (SwitchEdge n k),
      (∀ e ∈ T, e ∈ E) ∧ IsForest T ∧ compCount T = 1 ∧ IsPartitionIndep T ∧
      sumShifted wMin T + sumMinWeights wMin ≤ lam) := by
  constructor
  · rintro ⟨cfg, hcfg, hconn, hbudget⟩
    let T := extractForest (configEdges cfg)
    have hprops := extractForest_props (configEdges cfg)
    have hcfg_indep := (validConfig_isPartitionIndep E cfg hcfg).1
    have hT_P : IsPartitionIndep T := hprops.2.2.2 hcfg_indep
    have hT_sub_cfg : ∀ e ∈ T, e ∈ configEdges cfg := hprops.2.1
    have hT_sub_E : ∀ e ∈ T, e ∈ E := by
      intro e he
      obtain ⟨s, _, rfl⟩ := List.mem_map.mp (hT_sub_cfg e he)
      exact (hcfg s).1
    have hcomp_eq : compCount T = compCount (configEdges cfg) := by
      have h1 : compCount (configEdges cfg) ≤ compCount T := by
        apply countP_le_of_imp; intro u _ hu
        rw [isCompRep_iff] at hu ⊢; intro w hlt hr
        exact hu w hlt ((hprops.2.2.1 w u).mp hr)
      have h2 : compCount T ≤ compCount (configEdges cfg) := by
        apply countP_le_of_imp; intro u _ hu
        rw [isCompRep_iff] at hu ⊢; intro w hlt hr
        exact hu w hlt ((hprops.2.2.1 w u).mpr hr)
      omega
    have hbound := repaired_eq2_budget_bound E wMin hfloor cfg hcfg lam hbudget T hT_P hT_sub_cfg
    exact ⟨T, hT_sub_E, hprops.1, by omega, hT_P, hbound⟩
  · rintro ⟨T, hT_E, _, hT_conn, hT_P, hT_wt⟩
    have hcomp := optimal_spanning_tree_completion E wMin hfloor minEdge hmin_valid hmin_wt T hT_P hT_E
    have hpos : 1 ≤ compCount (configEdges (completeConfig T minEdge)) := by
      obtain ⟨r, _, hr⟩ := exists_compRep (configEdges (completeConfig T minEdge)) ⟨0, by omega⟩
      exact List.countP_pos_iff.mpr ⟨r, List.mem_finRange r, hr⟩
    exact ⟨completeConfig T minEdge, hcomp.1, by omega, by omega⟩

/-- Theorem 15 (Edmonds Dual Infeasibility Certificate for Connectivity Switching):
    If a switch-multigraph `E` on `n ≥ 1` vertices admits a bipartition `E ⊆ S ∪ T` with
    `(n - compCount S) + partitionRank T < n - 1`, then NO connected valid switch configuration
    exists at ANY budget. -/
theorem connectivity_switching_infeasibility_certificate {n k : Nat} (hn : 1 ≤ n)
    (E S T : List (SwitchEdge n k))
    (hcov : ∀ e ∈ E, e ∈ S ∨ e ∈ T)
    (hgap : (n - compCount S) + partitionRank T < n - 1) :
    ¬ ∃ cfg : Fin k → SwitchEdge n k, IsValidConfig E cfg ∧ compCount (configEdges cfg) = 1 := by
  rintro ⟨cfg, hcfg, hconn⟩
  let F := extractForest (configEdges cfg)
  have hprops := extractForest_props (configEdges cfg)
  have hF_P : IsPartitionIndep F := hprops.2.2.2 (validConfig_isPartitionIndep E cfg hcfg).1
  have hcomp_eq : compCount F = 1 := by
    have h1 : compCount (configEdges cfg) ≤ compCount F := by
      apply countP_le_of_imp; intro u _ hu
      rw [isCompRep_iff] at hu ⊢; intro w hlt hr
      exact hu w hlt ((hprops.2.2.1 w u).mp hr)
    have h2 : compCount F ≤ compCount (configEdges cfg) := by
      apply countP_le_of_imp; intro u _ hu
      rw [isCompRep_iff] at hu ⊢; intro w hlt hr
      exact hu w hlt ((hprops.2.2.1 w u).mpr hr)
    omega
  have hF_len : F.length = n - 1 := ((forest_euler_component_identity F hprops.1).2 hn).2.mp hcomp_eq
  have hF_cov : ∀ e ∈ F, e ∈ S ∨ e ∈ T := by
    intro e he
    obtain ⟨s, _, rfl⟩ := List.mem_map.mp (hprops.2.1 e he)
    exact hcov (cfg s) (hcfg s).1
  have hdual := edmonds_matroid_intersection_weak_duality F S T hprops.1 hF_P hF_cov
  omega

/-! ==========================================================================
    PILLAR 4: COMPLETE-MULTIPARTITE CHARACTERIZATION, EQ. (2) COUNTEREXAMPLE,
              AND KERNEL-CERTIFIED FEASIBLE & INFEASIBLE SWITCH MULTIGRAPHS
    ========================================================================== -/

/-- A simple symmetric loopless graph is complete multipartite iff non-adjacency is transitive
    (equivalently, it contains no induced `K₂ ⊔ K₁` co-path `P̄₃`). -/
def IsCompleteMultipartite {n : Nat} (adj : Fin n → Fin n → Bool) : Prop :=
  (∀ u, adj u u = false) ∧
  (∀ u v, adj u v = adj v u) ∧
  (∀ u v w, adj u v = false → adj v w = false → adj u w = false)

/-- Theorem 16 (Exact Equivalence-Relation Characterization of Complete Multipartite Graphs):
    `IsCompleteMultipartite adj` holds iff non-adjacency `fun u v => adj u v = false` is an
    equivalence relation (reflexive, symmetric, transitive) whose equivalence classes are the
    independent color parts. -/
theorem completeMultipartite_iff_nonadj_equiv {n : Nat} (adj : Fin n → Fin n → Bool) :
    IsCompleteMultipartite adj ↔
      (∀ u, adj u u = false) ∧
      (∀ u v, adj u v = false ↔ adj v u = false) ∧
      (∀ u v w, adj u v = false → adj v w = false → adj u w = false) := by
  constructor
  · rintro ⟨hlo, hsym, htr⟩
    exact ⟨hlo, fun u v => by rw [hsym u v], htr⟩
  · rintro ⟨hlo, hsym_f, htr⟩
    refine ⟨hlo, ?_, htr⟩
    intro u v
    cases h1 : adj u v <;> cases h2 : adj v u
    · rfl
    · have := (hsym_f u v).mp h1; rw [h2] at this; cases this
    · have := (hsym_f u v).mpr h2; rw [h1] at this; cases this
    · rfl

/-- Theorem 17 (Complete-Multipartite Structural Dichotomy Witnesses: `C₄, K_{1,3}` vs `P₄, 2K₂`):
    `C₄ = K_{2,2}` and `K_{1,3}` are complete multipartite, whereas `P₄` and `2K₂` fail
    `IsCompleteMultipartite` (exhibiting the `P̄₃` barrier of the `{1*}`-bounded dichotomy). -/
theorem complete_multipartite_dichotomy_witnesses :
    let adjC4 : Fin 4 → Fin 4 → Bool := fun u v => ((u.val + 1) % 4 == v.val) || ((v.val + 1) % 4 == u.val)
    let adjK13 : Fin 4 → Fin 4 → Bool := fun u v => (u.val == 0 && v.val != 0) || (v.val == 0 && u.val != 0)
    let adjP4 : Fin 4 → Fin 4 → Bool := fun u v => (u.val + 1 == v.val) || (v.val + 1 == u.val)
    let adj2K2 : Fin 4 → Fin 4 → Bool := fun u v => (u.val == 0 && v.val == 1) || (u.val == 1 && v.val == 0) ||
      (u.val == 2 && v.val == 3) || (u.val == 3 && v.val == 2)
    IsCompleteMultipartite adjC4 ∧
    IsCompleteMultipartite adjK13 ∧
    ¬ IsCompleteMultipartite adjP4 ∧
    ¬ IsCompleteMultipartite adj2K2 := by
  intro adjC4 adjK13 adjP4 adj2K2
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · intro u; apply Bool.eq_false_iff.mpr; intro h; simp [adjC4] at h; omega
  · intro u v; exact Bool.or_comm _ _
  · intro u v w h1 h2
    revert u v w h1 h2; decide
  · intro u; apply Bool.eq_false_iff.mpr; intro h; simp [adjK13] at h
  · intro u v; exact Bool.or_comm _ _
  · intro u v w h1 h2
    revert u v w h1 h2; decide
  · rintro ⟨_, _, htr⟩
    -- In P4 (0-1-2-3): 0 and 2 non-adj, 2 and 0... wait: 0-3 non-adj, 3-1 non-adj, yet 0-1 adj!
    have h03 : adjP4 ⟨0, by omega⟩ ⟨3, by omega⟩ = false := rfl
    have h31 : adjP4 ⟨3, by omega⟩ ⟨1, by omega⟩ = false := rfl
    have h01 := htr ⟨0, by omega⟩ ⟨3, by omega⟩ ⟨1, by omega⟩ h03 h31
    exact absurd h01 (by decide)
  · rintro ⟨_, _, htr⟩
    -- In 2K2 (0-1, 2-3): 0-2 non-adj, 2-1 non-adj, yet 0-1 adj!
    have h02 : adj2K2 ⟨0, by omega⟩ ⟨2, by omega⟩ = false := rfl
    have h21 : adj2K2 ⟨2, by omega⟩ ⟨1, by omega⟩ = false := rfl
    have h01 := htr ⟨0, by omega⟩ ⟨2, by omega⟩ ⟨1, by omega⟩ h02 h21
    exact absurd h01 (by decide)

/-- Theorem 18 (Explicit Counterexample to v1's Unconditioned Eq. (2)):
    Omitting the budget hypothesis `w(c) ≤ λ` invalidates v1's Eq. (2): on a 3-vertex, 2-switch
    path with total weight `w(c) = 10` and budget `λ = 5`, `sumShifted T + sumMinWeights = 10 > 5`. -/
theorem repaired_eq2_omitted_budget_counterexample :
    let e0 : SwitchEdge 3 2 := ⟨0, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨0, by omega⟩, 6⟩
    let e1 : SwitchEdge 3 2 := ⟨1, ⟨1, by omega⟩, ⟨2, by omega⟩, ⟨1, by omega⟩, 4⟩
    let wMin : Fin 2 → Nat := fun s => if s.val = 0 then 2 else 1
    let T : List (SwitchEdge 3 2) := [e0, e1]
    IsForest T ∧ IsPartitionIndep T ∧ compCount T = 1 ∧
    sumShifted wMin T + sumMinWeights wMin = 10 ∧
    ¬ (sumShifted wMin T + sumMinWeights wMin ≤ 5) := by
  refine ⟨?_, ?_, by decide, by decide, by decide⟩
  · refine ⟨⟨trivial, ?_⟩, ?_⟩
    · intro h; cases h with
      | step hedge _ => rcases hedge with ⟨_, hm, _⟩; cases hm
    · intro h
      have hb := (reachBool_iff_reach _ _ _).mpr h
      exact absurd hb (by decide)
  · simp [IsPartitionIndep]

/-- Concrete 4-vertex, 4-switch weighted multigraph with parallel edges across distinct switches. -/
def exFeasE : List (SwitchEdge 4 4) := [
  ⟨0, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨0, by omega⟩, 3⟩, -- sw 0 min (wMin=3)
  ⟨1, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨1, by omega⟩, 4⟩, -- sw 1 parallel edge (wMin=2)
  ⟨2, ⟨1, by omega⟩, ⟨2, by omega⟩, ⟨1, by omega⟩, 2⟩, -- sw 1 min (wMin=2)
  ⟨3, ⟨2, by omega⟩, ⟨3, by omega⟩, ⟨2, by omega⟩, 4⟩, -- sw 2 (wMin=2)
  ⟨4, ⟨0, by omega⟩, ⟨2, by omega⟩, ⟨2, by omega⟩, 2⟩, -- sw 2 min (wMin=2)
  ⟨5, ⟨0, by omega⟩, ⟨3, by omega⟩, ⟨3, by omega⟩, 5⟩, -- sw 3 (wMin=1)
  ⟨6, ⟨1, by omega⟩, ⟨3, by omega⟩, ⟨3, by omega⟩, 1⟩  -- sw 3 min (wMin=1)
]

def exFeasWMin : Fin 4 → Nat
  | ⟨0, _⟩ => 3
  | ⟨1, _⟩ => 2
  | ⟨2, _⟩ => 2
  | ⟨3, _⟩ => 1

def exFeasMinEdge : Fin 4 → SwitchEdge 4 4
  | ⟨0, _⟩ => ⟨0, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨0, by omega⟩, 3⟩
  | ⟨1, _⟩ => ⟨2, ⟨1, by omega⟩, ⟨2, by omega⟩, ⟨1, by omega⟩, 2⟩
  | ⟨2, _⟩ => ⟨4, ⟨0, by omega⟩, ⟨2, by omega⟩, ⟨2, by omega⟩, 2⟩
  | ⟨3, _⟩ => ⟨6, ⟨1, by omega⟩, ⟨3, by omega⟩, ⟨3, by omega⟩, 1⟩

def exFeasTree : List (SwitchEdge 4 4) := [
  ⟨0, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨0, by omega⟩, 3⟩,
  ⟨2, ⟨1, by omega⟩, ⟨2, by omega⟩, ⟨1, by omega⟩, 2⟩,
  ⟨6, ⟨1, by omega⟩, ⟨3, by omega⟩, ⟨3, by omega⟩, 1⟩
]

/-- Theorem 19 (Kernel-Certified Weighted Global-Con Switching Optimal Instance):
    On `exFeasE` (4 vertices, 4 switches, with parallel edges on `(0,1)` across switches `0` and `1`),
    `exFeasTree ∈ M₁ ∩ M₂` is a spanning tree of zero shifted weight (`sumShifted = 0`), whose
    Theorem-13 completion attains the exact global minimum configuration weight `8 = sumMinWeights`. -/
theorem kernel_certified_matroid_intersection_feasible_instance :
    IsForest exFeasTree ∧
    IsPartitionIndep exFeasTree ∧
    compCount exFeasTree = 1 ∧
    sumShifted exFeasWMin exFeasTree = 0 ∧
    sumMinWeights exFeasWMin = 8 ∧
    sumWeights (configEdges (completeConfig exFeasTree exFeasMinEdge)) = 8 := by
  refine ⟨?_, by simp [IsPartitionIndep, exFeasTree], by decide, by decide, by decide, by decide⟩
  refine ⟨⟨⟨trivial, ?_⟩, ?_⟩, ?_⟩
  · intro h; cases h with
    | step hedge _ => rcases hedge with ⟨_, hm, _⟩; cases hm
  · intro h; exact absurd ((reachBool_iff_reach _ _ _).mpr h) (by decide)
  · intro h; exact absurd ((reachBool_iff_reach _ _ _).mpr h) (by decide)

/-- Concrete 4-vertex, 3-switch infeasible multigraph:
    switches 0 and 1 stay inside `{0, 1}` (graphic rank `1`), and only switch 2 leaves `{0, 1}`
    (partition rank `1`), so Edmonds dual bound `(4 - 3) + 1 = 2 < 3 = n - 1` certifies infeasibility! -/
def exInfeasS : List (SwitchEdge 4 3) := [
  ⟨0, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨0, by omega⟩, 1⟩,
  ⟨1, ⟨0, by omega⟩, ⟨1, by omega⟩, ⟨1, by omega⟩, 2⟩
]
def exInfeasT : List (SwitchEdge 4 3) := [
  ⟨2, ⟨1, by omega⟩, ⟨2, by omega⟩, ⟨2, by omega⟩, 1⟩,
  ⟨3, ⟨2, by omega⟩, ⟨3, by omega⟩, ⟨2, by omega⟩, 1⟩
]
def exInfeasE : List (SwitchEdge 4 3) := exInfeasS ++ exInfeasT

/-- Theorem 20 (Kernel-Certified Edmonds Dual Infeasibility Witness):
    On `exInfeasE` (4 vertices, 3 switches), the bipartition `(exInfeasS, exInfeasT)` achieves
    `(4 - compCount exInfeasS) + partitionRank exInfeasT = 1 + 1 = 2 < 3 = n - 1`, certifying
    via Theorem 15 that NO connected valid switch configuration exists at any budget. -/
theorem kernel_certified_edmonds_infeasibility_witness :
    (4 - compCount exInfeasS) + partitionRank exInfeasT = 2 ∧
    ¬ ∃ cfg : Fin 3 → SwitchEdge 4 3, IsValidConfig exInfeasE cfg ∧ compCount (configEdges cfg) = 1 := by
  have hbound : (4 - compCount exInfeasS) + partitionRank exInfeasT = 2 := by decide
  refine ⟨hbound, ?_⟩
  apply connectivity_switching_infeasibility_certificate (by omega) exInfeasE exInfeasS exInfeasT
  · intro e he
    exact List.mem_append.mp he
  · omega

end ConnSwitchV2
