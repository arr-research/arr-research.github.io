/-!
# End-to-End Lean 4 Mechanization of Kelly's Edge Lemma, Lovász's 1972 Edge
# Reconstruction Theorem (2|E(G)| > C(n, 2) → G ≅ H), Exact Prime Legendre
# p-adic Valuation, and Graph-Level Degree-Excess / Scaled Closure Bounds

Major Revision (v2) of ARR-2026-01PYB3Q92196PV85.
Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden — editor@airr.science)
License: MIT

Standalone zero-Mathlib Lean 4.36.0, compiled with `-DwarningAsError=true`,
zero `sorry`, zero `native_decide`, zero custom axioms.
-/

namespace EdgeReconV2

/-! ============================================================================
    PILLAR 1: Finite Simple Graphs, Edge Lists, Complements, Permutations S_n,
              Graph Isomorphisms, and Subgraph Embeddings
    ============================================================================ -/

/-- Undirected finite simple graph on vertex set `Fin n`. -/
structure SimpleGraph (n : Nat) where
  adj : Fin n → Fin n → Bool
  symm : ∀ u v, adj u v = adj v u
  loopless : ∀ u, adj u u = false

/-- All canonical ordered vertex pairs `(u, v)` with `u < v` in `Fin n`. -/
def allPairs (n : Nat) : List (Fin n × Fin n) :=
  (List.finRange n).flatMap (fun u =>
    (List.finRange n).filterMap (fun v =>
      if u.val < v.val then some (u, v) else none))

/-- Canonical duplicate-free edge list of `G : SimpleGraph n`. -/
def graphEdgeList {n : Nat} (G : SimpleGraph n) : List (Fin n × Fin n) :=
  (allPairs n).filter (fun e => G.adj e.1 e.2)

/-- Exact edge count `|E(G)|`. -/
def graphEdgeCount {n : Nat} (G : SimpleGraph n) : Nat :=
  (graphEdgeList G).length

/-- Complement graph `Ḡ` (`u ~ v` iff `u ≠ v ∧ ¬ G.adj u v`). -/
def complGraph {n : Nat} (G : SimpleGraph n) : SimpleGraph n where
  adj := fun u v => decide (u ≠ v) && !(G.adj u v)
  symm := fun u v => by
    rw [G.symm u v]
    by_cases h : u = v
    · subst h; simp
    · have h' : v ≠ u := Ne.symm h
      simp [h, h']
  loopless := fun u => by simp

/-- Edge-deleted graph `G - {a, b}`. -/
def delEdge {n : Nat} (G : SimpleGraph n) (a b : Fin n) : SimpleGraph n where
  adj := fun u v =>
    if (u = a ∧ v = b) ∨ (u = b ∧ v = a) then false else G.adj u v
  symm := fun u v => by
    by_cases h : (u = a ∧ v = b) ∨ (u = b ∧ v = a)
    · have h' : (v = a ∧ u = b) ∨ (v = b ∧ u = a) := by
        rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · exact Or.inr ⟨h2, h1⟩
        · exact Or.inl ⟨h2, h1⟩
      simp [h, h']
    · have h' : ¬ ((v = a ∧ u = b) ∨ (v = b ∧ u = a)) := by
        intro hc
        apply h
        rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · exact Or.inr ⟨h2, h1⟩
        · exact Or.inl ⟨h2, h1⟩
      simp [h, h', G.symm u v]
  loopless := fun u => by
    split
    · rfl
    · exact G.loopless u

/-- Subgraph obtained by keeping only edges present in undirected edge list `es`. -/
def edgeListContains {n : Nat} (es : List (Fin n × Fin n)) (u v : Fin n) : Bool :=
  es.any (fun e => (e.1 == u && e.2 == v) || (e.1 == v && e.2 == u))

def graphOfEdges {n : Nat} (es : List (Fin n × Fin n)) : SimpleGraph n where
  adj := fun u v => decide (u ≠ v) && edgeListContains es u v
  symm := fun u v => by
    have hany : edgeListContains es u v = edgeListContains es v u := by
      unfold edgeListContains
      induction es with
      | nil => rfl
      | cons e rest ih =>
        simp only [List.any_cons, ih]
        cases (e.1 == u) <;> cases (e.2 == v) <;> cases (e.1 == v) <;> cases (e.2 == u) <;> rfl
    rw [hany]
    by_cases h : u = v
    · subst h; simp
    · have h' : v ≠ u := Ne.symm h
      simp [h, h']
  loopless := fun u => by simp

/-- Membership characterization for `allPairs n`. -/
theorem mem_allPairs {n : Nat} (e : Fin n × Fin n) :
    e ∈ allPairs n ↔ e.1.val < e.2.val := by
  unfold allPairs
  simp only [List.mem_flatMap, List.mem_filterMap, List.mem_finRange, true_and]
  constructor
  · rintro ⟨u, v, h⟩
    by_cases hlt : u.val < v.val
    · simp only [hlt, ↓reduceIte, Option.some.injEq] at h
      subst h; exact hlt
    · simp [hlt] at h
  · intro hlt
    refine ⟨e.1, e.2, ?_⟩
    simp [hlt]

/-- Helper: `flatMap` of a `Nodup` list into pairwise-disjoint `Nodup` lists is `Nodup`. -/
theorem nodup_flatMap_of_disjoint {α β : Type} (L : List α) (f : α → List β)
    (hL : L.Nodup) (hf : ∀ a ∈ L, (f a).Nodup)
    (hdisj : ∀ a1 ∈ L, ∀ a2 ∈ L, a1 ≠ a2 → ∀ b, b ∈ f a1 → b ∉ f a2) :
    (L.flatMap f).Nodup := by
  induction L with
  | nil => exact List.nodup_nil
  | cons a as ih =>
    have ⟨ha_not, has_nd⟩ := List.nodup_cons.mp hL
    simp only [List.flatMap_cons]
    rw [List.nodup_append]
    refine ⟨hf a (List.mem_cons_self ..),
      ih has_nd (fun x hx => hf x (List.mem_cons_of_mem _ hx))
        (fun x hx y hy hne => hdisj x (List.mem_cons_of_mem _ hx) y (List.mem_cons_of_mem _ hy) hne), ?_⟩
    intro b1 hb1 b2 hb2 heq
    subst heq
    rw [List.mem_flatMap] at hb2
    rcases hb2 with ⟨a2, ha2, hb2'⟩
    have hne : a ≠ a2 := fun h => ha_not (h ▸ ha2)
    exact hdisj a (List.mem_cons_self ..) a2 (List.mem_cons_of_mem _ ha2) hne b1 hb1 hb2'

/-- Helper: mapping an injective function over a `Nodup` list preserves `Nodup`. -/
theorem nodup_map_of_inj {α β : Type} {f : α → β} (hinj : ∀ x y, f x = f y → x = y)
    {L : List α} (hL : L.Nodup) : (L.map f).Nodup := by
  induction L with
  | nil => exact List.nodup_nil
  | cons x xs ih =>
    have ⟨hx, hxs⟩ := List.nodup_cons.mp hL
    rw [List.map_cons, List.nodup_cons]
    refine ⟨?_, ih hxs⟩
    intro hm
    rw [List.mem_map] at hm
    rcases hm with ⟨y, hy, heq⟩
    exact hx (hinj y x heq ▸ hy)

/-- Helper: `(List.finRange n).map Fin.val = List.range n`. -/
theorem map_val_finRange (n : Nat) : (List.finRange n).map Fin.val = List.range n := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2; simp

/-- Helper: `(List.finRange L.length).map L.get = L`. -/
theorem map_get_finRange {α : Type} (L : List α) :
    (List.finRange L.length).map (fun i => L.get i) = L := by
  apply List.ext_getElem
  · simp
  · intro i h1 h2; simp

theorem nodup_allPairs (n : Nat) : (allPairs n).Nodup := by
  unfold allPairs
  apply nodup_flatMap_of_disjoint (List.finRange n) _ (List.nodup_finRange n)
  · intro u _
    have haux : ∀ (L : List (Fin n)), L.Nodup →
        (L.filterMap (fun v => if u.val < v.val then some (u, v) else none)).Nodup := by
      intro L hL
      induction L with
      | nil => exact List.nodup_nil
      | cons x xs ih =>
        have ⟨hx, hxs⟩ := List.nodup_cons.mp hL
        simp only [List.filterMap_cons]
        by_cases hlt : u.val < x.val
        · simp only [hlt, ↓reduceIte]
          rw [List.nodup_cons]
          refine ⟨?_, ih hxs⟩
          intro hmem
          rw [List.mem_filterMap] at hmem
          rcases hmem with ⟨y, hy, heq⟩
          by_cases hlt' : u.val < y.val
          · simp only [hlt', ↓reduceIte, Option.some.injEq, Prod.mk.injEq] at heq
            exact hx (heq.2 ▸ hy)
          · simp [hlt'] at heq
        · simp only [hlt, ↓reduceIte]; exact ih hxs
    exact haux (List.finRange n) (List.nodup_finRange n)
  · intro u1 _ u2 _ hne e he1 he2
    rw [List.mem_filterMap] at he1 he2
    rcases he1 with ⟨v1, _, h1⟩
    rcases he2 with ⟨v2, _, h2⟩
    by_cases hlt1 : u1.val < v1.val <;> by_cases hlt2 : u2.val < v2.val
    · simp only [hlt1, ↓reduceIte, Option.some.injEq] at h1
      simp only [hlt2, ↓reduceIte, Option.some.injEq] at h2
      exact hne (congrArg Prod.fst (h1.trans h2.symm))
    · simp [hlt2] at h2
    · simp [hlt1] at h1
    · simp [hlt1] at h1

theorem mem_graphEdgeList {n : Nat} (G : SimpleGraph n) (e : Fin n × Fin n) :
    e ∈ graphEdgeList G ↔ e.1.val < e.2.val ∧ G.adj e.1 e.2 = true := by
  unfold graphEdgeList
  rw [List.mem_filter, mem_allPairs]

theorem nodup_graphEdgeList {n : Nat} (G : SimpleGraph n) : (graphEdgeList G).Nodup :=
  (nodup_allPairs n).filter _

/-- Exact count of `allPairs n`: `2 * (allPairs n).length = n * (n - 1)` (i.e. `C(n, 2)`). -/
theorem length_allPairs (n : Nat) : 2 * (allPairs n).length = n * (n - 1) := by
  unfold allPairs
  rw [List.length_flatMap]
  -- Count filterMap length for each u : Fin n = n - 1 - u.val
  have hrow : ∀ (u : Fin n),
      ((List.finRange n).filterMap (fun v => if u.val < v.val then some (u, v) else none)).length =
      n - 1 - u.val := by
    intro u
    have hpmap : ∀ (m : Nat) (uval : Nat),
        ((List.range m).filter (fun v => decide (uval < v))).length =
        if uval < m then m - 1 - uval else 0 := by
      intro m uval
      induction m with
      | zero => simp
      | succ m ih =>
        rw [List.range_succ, List.filter_append, List.length_append, ih]
        simp only [List.filter_cons, List.filter_nil]
        by_cases h1 : uval < m
        · have h2 : uval < m + 1 := by omega
          simp only [h1, h2, decide_true, List.length_cons, List.length_nil, ↓reduceIte]
          omega
        · by_cases h2 : uval = m
          · subst h2
            have hlt : uval < uval + 1 := by omega
            have hnot : ¬ (uval < uval) := by omega
            simp only [hnot, hlt, decide_false, Bool.false_eq_true, ↓reduceIte, List.length_nil]
            omega
          · have hnot1 : ¬ (uval < m) := h1
            have hnot2 : ¬ (uval < m + 1) := by omega
            simp [hnot1, hnot2]
    have hlen_eq : ((List.finRange n).filterMap (fun v => if u.val < v.val then some (u, v) else none)).length =
        ((List.range n).filter (fun v => decide (u.val < v))).length := by
      rw [← map_val_finRange n, List.filter_map]
      clear hpmap
      induction (List.finRange n) with
      | nil => rfl
      | cons x xs ih =>
        simp only [List.filterMap_cons, List.filter_cons, Function.comp_apply]
        by_cases h : u.val < x.val
        · simp only [h, decide_true, ↓reduceIte, List.length_cons, List.map_cons, ih]
        · simp only [h, decide_false, Bool.false_eq_true, ↓reduceIte, ih]
    rw [hlen_eq, hpmap n u.val]
    simp only [u.isLt, ↓reduceIte]
  have hsum_eq : ((List.finRange n).map (fun u =>
      ((List.finRange n).filterMap (fun v => if u.val < v.val then some (u, v) else none)).length)).sum =
      ((List.range n).map (fun u => n - 1 - u)).sum := by
    rw [← map_val_finRange n, List.map_map]
    congr 1
    apply List.map_congr_left
    intro u _
    exact hrow u
  rw [hsum_eq]
  -- Prove 2 * ∑_{u=0}^{n-1} (n - 1 - u) = n * (n - 1) by induction on n!
  have htri : ∀ m, 2 * ((List.range m).map (fun u => m - 1 - u)).sum = m * (m - 1) := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [List.range_succ, List.map_append, List.sum_append]
      simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Nat.add_zero]
      have hinc : ((List.range m).map (fun u => m - u)).sum =
          ((List.range m).map (fun u => m - 1 - u)).sum + m := by
        have haux : ∀ k, k ≤ m →
            ((List.range k).map (fun u => m - u)).sum =
            ((List.range k).map (fun u => m - 1 - u)).sum + k := by
          intro k hk
          induction k with
          | zero => simp
          | succ k ihk =>
            rw [List.range_succ, List.map_append, List.sum_append,
                List.map_append, List.sum_append, ihk (by omega)]
            simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Nat.add_zero]
            omega
        exact haux m (Nat.le_refl m)
      have hsub : m + 1 - 1 = m := by omega
      rw [hsub, Nat.sub_self, Nat.add_zero, hinc, Nat.mul_add, ih]
      cases m with
      | zero => simp
      | succ m' =>
        have : (m' + 1) * m' + 2 * (m' + 1) = (m' + 2) * (m' + 1) := by
          rw [Nat.mul_comm 2 (m' + 1), ← Nat.mul_add, Nat.mul_comm (m' + 1)]
        exact this
  exact htri n

/-- Theorem 1 (Pillar 1): Exact complement edge-count identity `|E(G)| + |E(Ḡ)| = C(n, 2)`. -/
theorem edgeCount_add_compl {n : Nat} (G : SimpleGraph n) :
    2 * (graphEdgeCount G + graphEdgeCount (complGraph G)) = n * (n - 1) := by
  have hpart : ∀ (L : List (Fin n × Fin n)),
      (∀ e ∈ L, e.1.val < e.2.val) →
      (L.filter (fun e => G.adj e.1 e.2)).length +
      (L.filter (fun e => (complGraph G).adj e.1 e.2)).length = L.length := by
    intro L hL
    induction L with
    | nil => rfl
    | cons e es ih =>
      have he : e.1.val < e.2.val := hL e (List.mem_cons_self ..)
      have hne : e.1 ≠ e.2 := fun h => by rw [h] at he; omega
      have ih' := ih (fun x hx => hL x (List.mem_cons_of_mem _ hx))
      have hcompl_e : (complGraph G).adj e.1 e.2 = !(G.adj e.1 e.2) := by
        simp [complGraph, hne]
      simp only [List.filter_cons, hcompl_e]
      cases G.adj e.1 e.2 <;> simp only [Bool.not_false, Bool.not_true, Bool.false_eq_true, ↓reduceIte, List.length_cons] <;> omega
  have hsum := hpart (allPairs n) (fun e he => (mem_allPairs e).mp he)
  unfold graphEdgeCount graphEdgeList
  rw [hsum]
  exact length_allPairs n

/-- Theorem 2 (Pillar 1): Deleting an existing edge reduces `|E(G)|` by exactly 1. -/
theorem edgeCount_delEdge {n : Nat} (G : SimpleGraph n) (a b : Fin n) (hab : G.adj a b = true) :
    graphEdgeCount (delEdge G a b) + 1 = graphEdgeCount G := by
  have hne : a ≠ b := fun h => by subst h; rw [G.loopless] at hab; cases hab
  let target : Fin n × Fin n := if a.val < b.val then (a, b) else (b, a)
  have ht_lt : target.1.val < target.2.val := by
    dsimp [target]
    by_cases h : a.val < b.val
    · simp [h]
    · simp only [h, ↓reduceIte]
      have : a.val ≠ b.val := fun hv => hne (Fin.ext hv)
      omega
  have ht_adj : G.adj target.1 target.2 = true := by
    dsimp [target]
    by_cases h : a.val < b.val
    · simp [h, hab]
    · simp only [h, ↓reduceIte]; rw [G.symm]; exact hab
  have hmem : target ∈ graphEdgeList G := (mem_graphEdgeList G target).mpr ⟨ht_lt, ht_adj⟩
  have hfilt : graphEdgeList (delEdge G a b) = (graphEdgeList G).filter (fun e => decide (e ≠ target)) := by
    unfold graphEdgeList
    rw [List.filter_filter]
    apply List.filter_congr
    intro e he
    have helt : e.1.val < e.2.val := (mem_allPairs e).mp he
    simp only [delEdge]
    by_cases het : e = target
    · subst het
      have hcond : (target.1 = a ∧ target.2 = b) ∨ (target.1 = b ∧ target.2 = a) := by
        dsimp [target]
        by_cases h : a.val < b.val
        · simp [h]
        · simp [h]
      simp [hcond]
    · have hnot : ¬ ((e.1 = a ∧ e.2 = b) ∨ (e.1 = b ∧ e.2 = a)) := by
        intro hc
        apply het
        dsimp [target]
        rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · have hlt : a.val < b.val := by rw [← h1, ← h2]; exact helt
          simp [hlt]; exact Prod.ext h1 h2
        · have hlt : ¬ (a.val < b.val) := by rw [← h1, ← h2]; omega
          simp [hlt]; exact Prod.ext h1 h2
      simp [hnot, het]
  -- For any Nodup list L with t ∈ L, (L.filter (· ≠ t)).length + 1 = L.length
  have hrem : ∀ (L : List (Fin n × Fin n)), L.Nodup → target ∈ L →
      (L.filter (fun e => decide (e ≠ target))).length + 1 = L.length := by
    intro L hnd hm
    induction L with
    | nil => cases hm
    | cons x xs ih =>
      have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd
      simp only [List.filter_cons, List.length_cons]
      by_cases hxt : x = target
      · have hall : xs.filter (fun e => decide (e ≠ target)) = xs := by
          apply List.filter_eq_self.mpr
          intro e he
          have : e ≠ target := fun h => hx_not (hxt ▸ (h ▸ he))
          simp [this]
        have hf : decide (x ≠ target) = false := decide_eq_false (fun h => h hxt)
        rw [hf]; simp only [Bool.false_eq_true, ↓reduceIte, hall]
      · have ht : decide (x ≠ target) = true := decide_eq_true hxt
        rw [ht]; simp only [↓reduceIte, List.length_cons]
        have hm' : target ∈ xs := by
          cases hm with
          | head => exact False.elim (hxt rfl)
          | tail _ h => exact h
        have := ih hxs_nd hm'
        omega
  unfold graphEdgeCount
  rw [hfilt]
  exact hrem (graphEdgeList G) (nodup_graphEdgeList G) hmem

/-- Exact bijective permutation on `Fin n` (element of symmetric group `S_n`). -/
structure Perm (n : Nat) where
  fwd : Fin n → Fin n
  inv : Fin n → Fin n
  left_inv : ∀ i, inv (fwd i) = i
  right_inv : ∀ i, fwd (inv i) = i

theorem Perm.ext {n : Nat} {π1 π2 : Perm n} (h : ∀ i, π1.fwd i = π2.fwd i) : π1 = π2 := by
  cases π1 with
  | mk f1 g1 l1 r1 =>
    cases π2 with
    | mk f2 g2 l2 r2 =>
      have hf : f1 = f2 := funext h
      subst hf
      have hg : g1 = g2 := by
        funext i
        have : f1 (g1 i) = f1 (g2 i) := (r1 i).trans (r2 i).symm
        calc g1 i = g1 (f1 (g1 i)) := (l1 (g1 i)).symm
          _ = g1 (f1 (g2 i)) := congrArg g1 this
          _ = g2 i := l1 (g2 i)
      subst hg
      rfl

theorem Perm.fwd_inj {n : Nat} (π : Perm n) {i j : Fin n} (h : π.fwd i = π.fwd j) : i = j := by
  have := congrArg π.inv h
  rw [π.left_inv, π.left_inv] at this
  exact this

def Perm.id (n : Nat) : Perm n where
  fwd := fun i => i
  inv := fun i => i
  left_inv := fun _ => rfl
  right_inv := fun _ => rfl

def Perm.comp {n : Nat} (τ π : Perm n) : Perm n where
  fwd := fun i => τ.fwd (π.fwd i)
  inv := fun i => π.inv (τ.inv i)
  left_inv := fun i => by rw [τ.left_inv, π.left_inv]
  right_inv := fun i => by rw [π.right_inv, τ.right_inv]

def Perm.symm {n : Nat} (π : Perm n) : Perm n where
  fwd := π.inv
  inv := π.fwd
  left_inv := π.right_inv
  right_inv := π.left_inv

/-- Order-preserving injection `Fin n → Fin (n + 1)` skipping `k : Fin (n + 1)`. -/
def skipFin {n : Nat} (k : Fin (n + 1)) (i : Fin n) : Fin (n + 1) :=
  if i.val < k.val then ⟨i.val, by omega⟩ else ⟨i.val + 1, by omega⟩

theorem skipFin_ne {n : Nat} (k : Fin (n + 1)) (i : Fin n) : skipFin k i ≠ k := by
  unfold skipFin
  intro heq
  have hv := congrArg Fin.val heq
  by_cases h : i.val < k.val <;> simp [h] at hv <;> omega

theorem skipFin_inj {n : Nat} (k : Fin (n + 1)) {i j : Fin n} (h : skipFin k i = skipFin k j) : i = j := by
  have hv := congrArg Fin.val h
  unfold skipFin at hv
  apply Fin.ext
  by_cases hi : i.val < k.val <;> by_cases hj : j.val < k.val <;> simp [hi, hj] at hv <;> omega

/-- Partial inverse of `skipFin k` on `y ≠ k`. -/
def unskipFin {n : Nat} (k y : Fin (n + 1)) (hy : y ≠ k) : Fin n :=
  if h : y.val < k.val then ⟨y.val, by omega⟩
  else ⟨y.val - 1, by
    have hne : y.val ≠ k.val := fun hv => hy (Fin.ext hv)
    omega⟩

theorem unskipFin_skipFin {n : Nat} (k : Fin (n + 1)) (i : Fin n) :
    unskipFin k (skipFin k i) (skipFin_ne k i) = i := by
  apply Fin.ext
  unfold unskipFin skipFin
  by_cases h : i.val < k.val
  · simp [h]
  · have hnot : ¬ (i.val + 1 < k.val) := by omega
    simp [h, hnot]

theorem skipFin_unskipFin {n : Nat} (k y : Fin (n + 1)) (hy : y ≠ k) :
    skipFin k (unskipFin k y hy) = y := by
  apply Fin.ext
  unfold skipFin unskipFin
  by_cases h : y.val < k.val
  · simp [h]
  · have hne : y.val ≠ k.val := fun hv => hy (Fin.ext hv)
    have hnot : ¬ (y.val - 1 < k.val) := by omega
    simp [h, hnot]; omega

/-- Extend `(k : Fin (n + 1), σ : Perm n)` to `Perm (n + 1)` mapping `n ↦ k`. -/
def extendPerm {n : Nat} (k : Fin (n + 1)) (σ : Perm n) : Perm (n + 1) where
  fwd := fun i =>
    if hi : i.val < n then skipFin k (σ.fwd ⟨i.val, hi⟩) else k
  inv := fun y =>
    if hy : y = k then ⟨n, by omega⟩
    else let j := σ.inv (unskipFin k y hy); ⟨j.val, by omega⟩
  left_inv := fun i => by
    apply Fin.ext
    by_cases hi : i.val < n
    · simp only [hi, ↓reduceDIte]
      have hne : skipFin k (σ.fwd ⟨i.val, hi⟩) ≠ k := skipFin_ne k _
      simp only [hne, ↓reduceDIte, unskipFin_skipFin, σ.left_inv]
    · simp only [hi, ↓reduceDIte]
      omega
  right_inv := fun y => by
    by_cases hy : y = k
    · subst hy
      have hnot : ¬ (n < n) := by omega
      simp [hnot]
    · simp only [hy, ↓reduceDIte]
      have hlt : (σ.inv (unskipFin k y hy)).val < n := (σ.inv _).isLt
      simp only [hlt, ↓reduceDIte, Fin.eta, σ.right_inv, skipFin_unskipFin]

/-- Restrict any `π : Perm (n + 1)` to `Perm n` by deleting `n ↦ π.fwd ⟨n, _⟩`. -/
def restrictPerm {n : Nat} (π : Perm (n + 1)) : Perm n :=
  let k := π.fwd ⟨n, by omega⟩
  { fwd := fun i =>
      unskipFin k (π.fwd ⟨i.val, by omega⟩) (fun h => by
        have := π.fwd_inj h
        have hv := congrArg Fin.val this
        have := i.isLt
        dsimp at hv; omega)
    inv := fun j =>
      let x := π.inv (skipFin k j)
      have hx : x.val < n := by
        have hne : x ≠ ⟨n, by omega⟩ := by
          intro hx_eq
          have h1 : π.fwd x = k := by rw [hx_eq]
          rw [π.right_inv] at h1
          exact skipFin_ne k j h1
        have hlt := x.isLt
        have hval_ne : x.val ≠ n := fun hv => hne (Fin.ext hv)
        omega
      ⟨x.val, hx⟩
    left_inv := fun i => by
      apply Fin.ext
      dsimp only
      rw [skipFin_unskipFin, π.left_inv]
    right_inv := fun j => by
      dsimp only
      have hx : (π.inv (skipFin k j)).val < n := by
        have hne : π.inv (skipFin k j) ≠ ⟨n, by omega⟩ := by
          intro hx_eq
          have h1 : π.fwd (π.inv (skipFin k j)) = k := by rw [hx_eq]
          rw [π.right_inv] at h1
          exact skipFin_ne k j h1
        have hlt := (π.inv (skipFin k j)).isLt
        have hval_ne : (π.inv (skipFin k j)).val ≠ n := fun hv => hne (Fin.ext hv)
        omega
      have h1 : π.fwd ⟨(π.inv (skipFin k j)).val, by omega⟩ = skipFin k j := by
        have heta : (⟨(π.inv (skipFin k j)).val, by omega⟩ : Fin (n + 1)) = π.inv (skipFin k j) :=
          Fin.ext rfl
        rw [heta, π.right_inv]
      have hcongr : ∀ (y1 y2 : Fin (n + 1)) (h1' : y1 ≠ k) (h2' : y2 ≠ k),
          y1 = y2 → unskipFin k y1 h1' = unskipFin k y2 h2' := by
        intro y1 y2 _ _ heq; subst heq; rfl
      exact (hcongr _ (skipFin k j) _ (skipFin_ne k j) h1).trans (unskipFin_skipFin k j) }

theorem extendPerm_restrictPerm {n : Nat} (π : Perm (n + 1)) :
    extendPerm (π.fwd ⟨n, by omega⟩) (restrictPerm π) = π := by
  apply Perm.ext
  intro i
  simp only [extendPerm, restrictPerm]
  by_cases hi : i.val < n
  · simp only [hi, ↓reduceDIte, skipFin_unskipFin]
  · simp only [hi, ↓reduceDIte]
    have hlt := i.isLt
    have hval : i.val = n := by omega
    have hi_eq : i = ⟨n, by omega⟩ := Fin.ext hval
    rw [hi_eq]

theorem extendPerm_inj {n : Nat} {k1 k2 : Fin (n + 1)} {σ1 σ2 : Perm n}
    (h : extendPerm k1 σ1 = extendPerm k2 σ2) : k1 = k2 ∧ σ1 = σ2 := by
  have hk : k1 = k2 := by
    have hlast := congrArg (fun p : Perm (n + 1) => p.fwd ⟨n, by omega⟩) h
    have hnot : ¬ (n < n) := by omega
    simp only [extendPerm, hnot, ↓reduceDIte] at hlast
    exact hlast
  subst hk
  refine ⟨rfl, Perm.ext fun i => ?_⟩
  have hi := congrArg (fun p : Perm (n + 1) => p.fwd ⟨i.val, by omega⟩) h
  simp only [extendPerm, i.isLt, ↓reduceDIte] at hi
  exact skipFin_inj k1 hi

/-- Explicit duplicate-free enumeration of ALL `n!` permutations in `S_n`. -/
def allPerms : (n : Nat) → List (Perm n)
  | 0 => [Perm.id 0]
  | n + 1 => (List.finRange (n + 1)).flatMap (fun k => (allPerms n).map (extendPerm k))

theorem mem_allPerms : ∀ {n : Nat} (π : Perm n), π ∈ allPerms n
  | 0, π => by
    have h0 : π = Perm.id 0 := Perm.ext (fun i => Fin.elim0 i)
    subst h0; exact List.mem_cons_self ..
  | n + 1, π => by
    simp only [allPerms, List.mem_flatMap, List.mem_map, List.mem_finRange, true_and]
    exact ⟨π.fwd ⟨n, by omega⟩, restrictPerm π, mem_allPerms (restrictPerm π), extendPerm_restrictPerm π⟩

theorem nodup_allPerms : ∀ (n : Nat), (allPerms n).Nodup
  | 0 => by simp [allPerms]
  | n + 1 => by
    simp only [allPerms]
    apply nodup_flatMap_of_disjoint (List.finRange (n + 1)) _ (List.nodup_finRange (n + 1))
    · intro k _
      exact nodup_map_of_inj (fun _ _ h => (extendPerm_inj h).2) (nodup_allPerms n)
    · intro k1 _ k2 _ hne π h1 h2
      rw [List.mem_map] at h1 h2
      rcases h1 with ⟨σ1, _, e1⟩
      rcases h2 with ⟨σ2, _, e2⟩
      exact hne (extendPerm_inj (e1.trans e2.symm)).1

/-- Decidable subgraph embedding predicate: `π` maps every edge of `F` to an edge of `G`. -/
def IsSubgraphEmb {n : Nat} (F G : SimpleGraph n) (π : Perm n) : Bool :=
  (graphEdgeList F).all (fun e => G.adj (π.fwd e.1) (π.fwd e.2))

theorem isSubgraphEmb_iff {n : Nat} (F G : SimpleGraph n) (π : Perm n) :
    IsSubgraphEmb F G π = true ↔
    ∀ u v : Fin n, F.adj u v = true → G.adj (π.fwd u) (π.fwd v) = true := by
  unfold IsSubgraphEmb
  rw [List.all_eq_true]
  constructor
  · intro h u v huv
    have hne : u ≠ v := fun heq => by subst heq; rw [F.loopless] at huv; cases huv
    by_cases hlt : u.val < v.val
    · exact h (u, v) ((mem_graphEdgeList F (u, v)).mpr ⟨hlt, huv⟩)
    · have hgt : v.val < u.val := by
        have : u.val ≠ v.val := fun hv => hne (Fin.ext hv); omega
      have hvu := h (v, u) ((mem_graphEdgeList F (v, u)).mpr ⟨hgt, by rw [F.symm]; exact huv⟩)
      rw [G.symm]; exact hvu
  · intro h e he
    exact h e.1 e.2 ((mem_graphEdgeList F e).mp he).2

/-- Decidable graph isomorphism predicate: `π` is an adjacency-preserving bijection `G ≅ H`. -/
def IsGraphIso {n : Nat} (G H : SimpleGraph n) (π : Perm n) : Bool :=
  IsSubgraphEmb G H π && IsSubgraphEmb H G π.symm

theorem isGraphIso_iff {n : Nat} (G H : SimpleGraph n) (π : Perm n) :
    IsGraphIso G H π = true ↔ ∀ u v : Fin n, G.adj u v = H.adj (π.fwd u) (π.fwd v) := by
  unfold IsGraphIso
  rw [Bool.and_eq_true, isSubgraphEmb_iff, isSubgraphEmb_iff]
  constructor
  · rintro ⟨h1, h2⟩ u v
    cases hG : G.adj u v with
    | true => exact (h1 u v hG).symm
    | false =>
      cases hH : H.adj (π.fwd u) (π.fwd v) with
      | false => rfl
      | true =>
        have hback := h2 (π.fwd u) (π.fwd v) hH
        simp only [Perm.symm, π.left_inv] at hback
        rw [hG] at hback; cases hback
  · intro h
    refine ⟨fun u v huv => by rw [← h u v]; exact huv, fun u v huv => ?_⟩
    simp only [Perm.symm]
    rw [h (π.inv u) (π.inv v), π.right_inv, π.right_inv]
    exact huv

/-- Number of labeled embeddings of `F` into `G`: `embCount F G = |{π ∈ S_n : π(F) ⊆ G}|`. -/
def embCount {n : Nat} (F G : SimpleGraph n) : Nat :=
  ((allPerms n).filter (fun π => IsSubgraphEmb F G π)).length

/-- Map an unordered edge `(u, v)` under permutation `π` to its canonical ordered pair. -/
def mapCanonEdge {n : Nat} (π : Perm n) (e : Fin n × Fin n) : Fin n × Fin n :=
  let a := π.fwd e.1
  let b := π.fwd e.2
  if a.val < b.val then (a, b) else (b, a)

theorem mapCanonEdge_inj {n : Nat} (π : Perm n) {e1 e2 : Fin n × Fin n}
    (h1 : e1.1.val < e1.2.val) (h2 : e2.1.val < e2.2.val)
    (heq : mapCanonEdge π e1 = mapCanonEdge π e2) : e1 = e2 := by
  unfold mapCanonEdge at heq
  by_cases ha : (π.fwd e1.1).val < (π.fwd e1.2).val <;>
  by_cases hb : (π.fwd e2.1).val < (π.fwd e2.2).val <;>
  simp only [ha, hb, ↓reduceIte, Prod.mk.injEq] at heq
  · exact Prod.ext (π.fwd_inj heq.1) (π.fwd_inj heq.2)
  · have h12 := π.fwd_inj heq.1
    have h21 := π.fwd_inj heq.2
    rw [h12, h21] at h1; omega
  · have h12 := π.fwd_inj heq.1
    have h21 := π.fwd_inj heq.2
    rw [h12, h21] at h1; omega
  · exact Prod.ext (π.fwd_inj heq.2) (π.fwd_inj heq.1)

/-- Helper: Nodup list `L1` whose elements all lie in `L2` has `L1.length ≤ L2.length`. -/
theorem nodup_subset_length_le {α : Type} [DecidableEq α] :
    ∀ (L1 L2 : List α), L1.Nodup → (∀ x ∈ L1, x ∈ L2) → L1.length ≤ L2.length
  | [], _, _, _ => Nat.zero_le _
  | x :: xs, L2, hnd, hsub => by
    have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd
    have hx_mem : x ∈ L2 := hsub x (List.mem_cons_self ..)
    let L2' := L2.filter (fun y => decide (y ≠ x))
    have hsub' : ∀ y ∈ xs, y ∈ L2' := by
      intro y hy
      rw [List.mem_filter]
      refine ⟨hsub y (List.mem_cons_of_mem _ hy), ?_⟩
      have hne : y ≠ x := fun h => hx_not (h ▸ hy)
      simp [hne]
    have hlt : L2'.length < L2.length := by
      -- Since x ∈ L2 is filtered out, L2'.length < L2.length
      have haux : ∀ (M : List α), x ∈ M → (M.filter (fun y => decide (y ≠ x))).length < M.length := by
        intro M hm
        induction M with
        | nil => cases hm
        | cons z zs ih =>
          simp only [List.filter_cons, List.length_cons]
          by_cases hzx : z = x
          · subst hzx
            have hf : decide (z ≠ z) = false := decide_eq_false (fun h => h rfl)
            rw [hf]; simp only [Bool.false_eq_true, ↓reduceIte]
            have hle := List.length_filter_le (fun y => decide (y ≠ z)) zs
            omega
          · have ht : decide (z ≠ x) = true := decide_eq_true hzx
            rw [ht]; simp only [↓reduceIte, List.length_cons]
            cases hm with
            | head => exact False.elim (hzx rfl)
            | tail _ h => have := ih h; omega
      exact haux L2 hx_mem
    have ih := nodup_subset_length_le xs L2' hxs_nd hsub'
    simp only [List.length_cons]
    omega

/-- Helper: If `L1.Nodup`, `L1 ⊆ L2`, `L2.Nodup`, and `L1.length = L2.length`, then `L2 ⊆ L1`. -/
theorem nodup_subset_eq_length_mem {α : Type} [DecidableEq α] (L1 L2 : List α)
    (h1 : L1.Nodup) (_h2 : L2.Nodup) (hsub : ∀ x ∈ L1, x ∈ L2) (hlen : L1.length = L2.length) :
    ∀ y ∈ L2, y ∈ L1 := by
  intro y hy
  by_cases hym : y ∈ L1
  · exact hym
  · -- Contradiction: (y :: L1) is Nodup and subset of L2, so L1.length + 1 ≤ L2.length!
    have hnd' : (y :: L1).Nodup := List.nodup_cons.mpr ⟨hym, h1⟩
    have hsub' : ∀ z ∈ y :: L1, z ∈ L2 := by
      intro z hz
      cases hz with
      | head => exact hy
      | tail _ h => exact hsub z h
    have hle := nodup_subset_length_le (y :: L1) L2 hnd' hsub'
    simp only [List.length_cons] at hle
    omega

/-- Theorem 3 (Pillar 1): A subgraph embedding between graphs of equal edge count is an isomorphism. -/
theorem subgraphEmb_eq_edgeCount_implies_iso {n : Nat} (G H : SimpleGraph n) (π : Perm n)
    (hemb : IsSubgraphEmb G H π = true) (heq : graphEdgeCount G = graphEdgeCount H) :
    IsGraphIso G H π = true := by
  let img := (graphEdgeList G).map (mapCanonEdge π)
  have himg_nd : img.Nodup := by
    have hnd := nodup_graphEdgeList G
    have haux : ∀ (L : List (Fin n × Fin n)), L.Nodup → (∀ e ∈ L, e.1.val < e.2.val) →
        (L.map (mapCanonEdge π)).Nodup := by
      intro L hL hlt
      induction L with
      | nil => exact List.nodup_nil
      | cons x xs ih =>
        have ⟨hx, hxs⟩ := List.nodup_cons.mp hL
        rw [List.map_cons, List.nodup_cons]
        refine ⟨?_, ih hxs (fun e he => hlt e (List.mem_cons_of_mem _ he))⟩
        intro hmem
        rw [List.mem_map] at hmem
        rcases hmem with ⟨y, hy, hyeq⟩
        have hxy := mapCanonEdge_inj π (hlt y (List.mem_cons_of_mem _ hy))
          (hlt x (List.mem_cons_self ..)) hyeq
        exact hx (hxy ▸ hy)
    exact haux (graphEdgeList G) hnd (fun e he => ((mem_graphEdgeList G e).mp he).1)
  have himg_sub : ∀ e ∈ img, e ∈ graphEdgeList H := by
    intro e he
    rw [List.mem_map] at he
    rcases he with ⟨e0, he0, rfl⟩
    have ⟨hlt0, hadj0⟩ := (mem_graphEdgeList G e0).mp he0
    have hne0 : e0.1 ≠ e0.2 := fun h => by rw [h] at hlt0; omega
    have hne_img : π.fwd e0.1 ≠ π.fwd e0.2 := fun h => hne0 (π.fwd_inj h)
    have hadj_img : H.adj (π.fwd e0.1) (π.fwd e0.2) = true :=
      (isSubgraphEmb_iff G H π).mp hemb e0.1 e0.2 hadj0
    rw [mem_graphEdgeList]
    unfold mapCanonEdge
    by_cases hlt : (π.fwd e0.1).val < (π.fwd e0.2).val
    · simp [hlt, hadj_img]
    · have hgt : (π.fwd e0.2).val < (π.fwd e0.1).val := by
        have : (π.fwd e0.1).val ≠ (π.fwd e0.2).val := fun hv => hne_img (Fin.ext hv); omega
      simp only [hlt, ↓reduceIte]
      exact ⟨hgt, by rw [H.symm]; exact hadj_img⟩
  have hlen : img.length = (graphEdgeList H).length := by
    simp only [img, List.length_map]; exact heq
  have hsurj := nodup_subset_eq_length_mem img (graphEdgeList H) himg_nd (nodup_graphEdgeList H) himg_sub hlen
  unfold IsGraphIso
  rw [Bool.and_eq_true]
  refine ⟨hemb, (isSubgraphEmb_iff H G π.symm).mpr fun u v huv => ?_⟩
  have hne : u ≠ v := fun h => by subst h; rw [H.loopless] at huv; cases huv
  let ce : Fin n × Fin n := if u.val < v.val then (u, v) else (v, u)
  have hce_mem : ce ∈ graphEdgeList H := by
    rw [mem_graphEdgeList]
    dsimp [ce]
    by_cases hlt : u.val < v.val
    · simp [hlt, huv]
    · have hgt : v.val < u.val := by
        have : u.val ≠ v.val := fun hv => hne (Fin.ext hv); omega
      simp only [hlt, ↓reduceIte]; exact ⟨hgt, by rw [H.symm]; exact huv⟩
  have hce_img : ce ∈ img := hsurj ce hce_mem
  rw [List.mem_map] at hce_img
  rcases hce_img with ⟨e0, he0, heq_ce⟩
  have hadj0 : G.adj e0.1 e0.2 = true := ((mem_graphEdgeList G e0).mp he0).2
  -- Extract `{π.fwd e0.1, π.fwd e0.2} = {u, v}`, hence `{e0.1, e0.2} = {π.inv u, π.inv v}`!
  have hpair : (π.fwd e0.1 = u ∧ π.fwd e0.2 = v) ∨ (π.fwd e0.1 = v ∧ π.fwd e0.2 = u) := by
    unfold mapCanonEdge at heq_ce
    dsimp [ce] at heq_ce
    by_cases h1 : (π.fwd e0.1).val < (π.fwd e0.2).val <;>
    by_cases h2 : u.val < v.val <;>
    simp only [h1, h2, ↓reduceIte, Prod.mk.injEq] at heq_ce
    · exact Or.inl heq_ce
    · exact Or.inr heq_ce
    · exact Or.inr ⟨heq_ce.2, heq_ce.1⟩
    · exact Or.inl ⟨heq_ce.2, heq_ce.1⟩
  simp only [Perm.symm]
  rcases hpair with ⟨ha, hb⟩ | ⟨ha, hb⟩
  · have h1 : π.inv u = e0.1 := by rw [← ha, π.left_inv]
    have h2 : π.inv v = e0.2 := by rw [← hb, π.left_inv]
    rw [h1, h2]; exact hadj0
  · have h1 : π.inv u = e0.2 := by rw [← hb, π.left_inv]
    have h2 : π.inv v = e0.1 := by rw [← ha, π.left_inv]
    rw [h1, h2, G.symm]; exact hadj0

/-- Theorem 4 (Pillar 1): Self-embedding lower bound `1 ≤ embCount G G` and
    vanishing `embCount F G = 0` whenever `|E(G)| < |E(F)|`. -/
theorem embCount_pos_self_and_zero_of_more_edges {n : Nat} (F G : SimpleGraph n) :
    (1 ≤ embCount G G) ∧ (graphEdgeCount G < graphEdgeCount F → embCount F G = 0) := by
  constructor
  · unfold embCount
    have hmem : Perm.id n ∈ (allPerms n).filter (fun π => IsSubgraphEmb G G π) := by
      rw [List.mem_filter]
      exact ⟨mem_allPerms (Perm.id n), (isSubgraphEmb_iff G G (Perm.id n)).mpr (fun _ _ h => h)⟩
    cases hf : (allPerms n).filter (fun π => IsSubgraphEmb G G π) with
    | nil => rw [hf] at hmem; cases hmem
    | cons _ _ => simp
  · intro hlt
    unfold embCount
    have hnil : (allPerms n).filter (fun π => IsSubgraphEmb F G π) = [] := by
      apply List.filter_eq_nil_iff.mpr
      intro π _ htrue
      -- Every embedding injects graphEdgeList F into graphEdgeList G, so |E(F)| ≤ |E(G)|!
      let img := (graphEdgeList F).map (mapCanonEdge π)
      have himg_nd : img.Nodup := by
        have haux : ∀ (L : List (Fin n × Fin n)), L.Nodup → (∀ e ∈ L, e.1.val < e.2.val) →
            (L.map (mapCanonEdge π)).Nodup := by
          intro L hL hltL
          induction L with
          | nil => exact List.nodup_nil
          | cons x xs ih =>
            have ⟨hx, hxs⟩ := List.nodup_cons.mp hL
            rw [List.map_cons, List.nodup_cons]
            refine ⟨?_, ih hxs (fun e he => hltL e (List.mem_cons_of_mem _ he))⟩
            intro hmem
            rw [List.mem_map] at hmem
            rcases hmem with ⟨y, hy, hyeq⟩
            have hxy := mapCanonEdge_inj π (hltL y (List.mem_cons_of_mem _ hy))
              (hltL x (List.mem_cons_self ..)) hyeq
            exact hx (hxy ▸ hy)
        exact haux (graphEdgeList F) (nodup_graphEdgeList F) (fun e he => ((mem_graphEdgeList F e).mp he).1)
      have himg_sub : ∀ e ∈ img, e ∈ graphEdgeList G := by
        intro e he
        rw [List.mem_map] at he
        rcases he with ⟨e0, he0, rfl⟩
        have ⟨hlt0, hadj0⟩ := (mem_graphEdgeList F e0).mp he0
        have hne0 : e0.1 ≠ e0.2 := fun h => by rw [h] at hlt0; omega
        have hne_img : π.fwd e0.1 ≠ π.fwd e0.2 := fun h => hne0 (π.fwd_inj h)
        have hadj_img : G.adj (π.fwd e0.1) (π.fwd e0.2) = true :=
          (isSubgraphEmb_iff F G π).mp htrue e0.1 e0.2 hadj0
        rw [mem_graphEdgeList]
        unfold mapCanonEdge
        by_cases hlt1 : (π.fwd e0.1).val < (π.fwd e0.2).val
        · simp [hlt1, hadj_img]
        · have hgt : (π.fwd e0.2).val < (π.fwd e0.1).val := by
            have : (π.fwd e0.1).val ≠ (π.fwd e0.2).val := fun hv => hne_img (Fin.ext hv); omega
          simp only [hlt1, ↓reduceIte]
          exact ⟨hgt, by rw [G.symm]; exact hadj_img⟩
      have hle := nodup_subset_length_le img (graphEdgeList G) himg_nd himg_sub
      simp only [img, List.length_map] at hle
      unfold graphEdgeCount at hlt
      omega
    rw [hnil]; rfl

/-! ============================================================================
    PILLAR 2: Edge-Deck Isomorphism & Kelly's Edge-Reconstruction Lemma
    ============================================================================ -/

/-- Exact edge-deck isomorphism between `G` and `H`: same edge count and a bijection
    between their edge lists pairing isomorphic edge-deleted cards `G - e ≅ H - φ(e)`. -/
def EdgeDeckIso {n : Nat} (G H : SimpleGraph n) : Prop :=
  ∃ (_hlen : (graphEdgeList G).length = (graphEdgeList H).length)
    (bij : Fin (graphEdgeList G).length → Fin (graphEdgeList H).length)
    (bijInv : Fin (graphEdgeList H).length → Fin (graphEdgeList G).length),
    (∀ i, bijInv (bij i) = i) ∧
    (∀ j, bij (bijInv j) = j) ∧
    (∀ i : Fin (graphEdgeList G).length,
      let eG := (graphEdgeList G).get i
      let eH := (graphEdgeList H).get (bij i)
      ∃ π : Perm n, IsGraphIso (delEdge G eG.1 eG.2) (delEdge H eH.1 eH.2) π = true)

/-- Helper: Any bijection on a finite Nodup list preserves `filter` length. -/
theorem filter_length_bij {α β : Type} [DecidableEq α] [DecidableEq β]
    (L1 : List α) (L2 : List β) (f : α → β) (g : β → α)
    (p1 : α → Bool) (p2 : β → Bool)
    (hnd1 : L1.Nodup) (hnd2 : L2.Nodup)
    (hmem1 : ∀ x ∈ L1, f x ∈ L2) (hmem2 : ∀ y ∈ L2, g y ∈ L1)
    (hleft : ∀ x ∈ L1, g (f x) = x) (hright : ∀ y ∈ L2, f (g y) = y)
    (hpred : ∀ x ∈ L1, p1 x = p2 (f x)) :
    (L1.filter p1).length = (L2.filter p2).length := by
  let A := L1.filter p1
  let B := L2.filter p2
  have hA_nd : A.Nodup := hnd1.filter p1
  have hB_nd : B.Nodup := hnd2.filter p2
  have hAB : (A.map f).Nodup ∧ ∀ y ∈ A.map f, y ∈ B := by
    constructor
    · have haux : ∀ (M : List α), M.Nodup → (∀ x ∈ M, x ∈ L1) → (M.map f).Nodup := by
        intro M hM hsub
        induction M with
        | nil => exact List.nodup_nil
        | cons x xs ih =>
          have ⟨hx, hxs⟩ := List.nodup_cons.mp hM
          rw [List.map_cons, List.nodup_cons]
          refine ⟨?_, ih hxs (fun z hz => hsub z (List.mem_cons_of_mem _ hz))⟩
          intro hm
          rw [List.mem_map] at hm
          rcases hm with ⟨z, hz, hzf⟩
          have hzx : z = x := by
            have := congrArg g hzf
            rw [hleft z (hsub z (List.mem_cons_of_mem _ hz)),
                hleft x (hsub x (List.mem_cons_self ..))] at this
            exact this
          exact hx (hzx ▸ hz)
      exact haux A hA_nd (fun x hx => (List.mem_filter.mp hx).1)
    · intro y hy
      rw [List.mem_map] at hy
      rcases hy with ⟨x, hx, rfl⟩
      have ⟨hx1, hpx⟩ := List.mem_filter.mp hx
      rw [List.mem_filter]
      exact ⟨hmem1 x hx1, by rw [← hpred x hx1]; exact hpx⟩
  have hBA : (B.map g).Nodup ∧ ∀ x ∈ B.map g, x ∈ A := by
    constructor
    · have haux : ∀ (M : List β), M.Nodup → (∀ y ∈ M, y ∈ L2) → (M.map g).Nodup := by
        intro M hM hsub
        induction M with
        | nil => exact List.nodup_nil
        | cons y ys ih =>
          have ⟨hy, hys⟩ := List.nodup_cons.mp hM
          rw [List.map_cons, List.nodup_cons]
          refine ⟨?_, ih hys (fun z hz => hsub z (List.mem_cons_of_mem _ hz))⟩
          intro hm
          rw [List.mem_map] at hm
          rcases hm with ⟨z, hz, hzg⟩
          have hzy : z = y := by
            have := congrArg f hzg
            rw [hright z (hsub z (List.mem_cons_of_mem _ hz)),
                hright y (hsub y (List.mem_cons_self ..))] at this
            exact this
          exact hy (hzy ▸ hz)
      exact haux B hB_nd (fun y hy => (List.mem_filter.mp hy).1)
    · intro x hx
      rw [List.mem_map] at hx
      rcases hx with ⟨y, hy, rfl⟩
      have ⟨hy2, hpy⟩ := List.mem_filter.mp hy
      rw [List.mem_filter]
      refine ⟨hmem2 y hy2, ?_⟩
      rw [hpred (g y) (hmem2 y hy2), hright y hy2]
      exact hpy
  have hle1 := nodup_subset_length_le (A.map f) B hAB.1 hAB.2
  have hle2 := nodup_subset_length_le (B.map g) A hBA.1 hBA.2
  simp only [List.length_map] at hle1 hle2
  exact Nat.le_antisymm hle1 hle2

/-- Theorem 5 (Pillar 2): Embedding counts are invariant under graph isomorphism. -/
theorem embCount_iso_invariant {n : Nat} (F G1 G2 : SimpleGraph n) (τ : Perm n)
    (hiso : IsGraphIso G1 G2 τ = true) :
    embCount F G1 = embCount F G2 := by
  classical
  have hiso' := (isGraphIso_iff G1 G2 τ).mp hiso
  unfold embCount
  exact filter_length_bij (allPerms n) (allPerms n)
    (fun π => Perm.comp τ π) (fun π => Perm.comp τ.symm π)
    (fun π => IsSubgraphEmb F G1 π) (fun π => IsSubgraphEmb F G2 π)
    (nodup_allPerms n) (nodup_allPerms n)
    (fun π _ => mem_allPerms _) (fun π _ => mem_allPerms _)
    (fun π _ => Perm.ext fun i => by simp [Perm.comp, Perm.symm, τ.left_inv])
    (fun π _ => Perm.ext fun i => by simp [Perm.comp, Perm.symm, τ.right_inv])
    (fun π _ => by
      cases h1 : IsSubgraphEmb F G1 π with
      | true =>
        symm
        rw [isSubgraphEmb_iff]
        intro u v huv
        have hG1 := (isSubgraphEmb_iff F G1 π).mp h1 u v huv
        simp only [Perm.comp]
        rw [← hiso' (π.fwd u) (π.fwd v)]; exact hG1
      | false =>
        cases h2 : IsSubgraphEmb F G2 (Perm.comp τ π) with
        | false => rfl
        | true =>
          have h1' : IsSubgraphEmb F G1 π = true := by
            rw [isSubgraphEmb_iff]
            intro u v huv
            have hG2 := (isSubgraphEmb_iff F G2 (Perm.comp τ π)).mp h2 u v huv
            simp only [Perm.comp] at hG2
            rw [hiso' (π.fwd u) (π.fwd v)]; exact hG2
          rw [h1] at h1'; cases h1')

/-- Helper: double-sum swap over two lists. -/
theorem sum_map_double {α β : Type} (L1 : List α) (L2 : List β) (f : α → β → Nat) :
    (L1.map (fun a => (L2.map (fun b => f a b)).sum)).sum =
    (L2.map (fun b => (L1.map (fun a => f a b)).sum)).sum := by
  induction L1 with
  | nil =>
    simp only [List.map_nil, List.sum_nil]
    induction L2 with
    | nil => rfl
    | cons b bs ih => simp only [List.map_cons, List.sum_cons, Nat.zero_add]; exact ih
  | cons a as ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    clear ih
    induction L2 with
    | nil => simp
    | cons b bs ih2 =>
      simp only [List.map_cons, List.sum_cons]
      omega

/-- Helper: `(L.filter p).length = (L.map (fun x => if p x then 1 else 0)).sum`. -/
theorem filter_length_eq_sum_indicator {α : Type} (L : List α) (p : α → Bool) :
    (L.filter p).length = (L.map (fun x => if p x then 1 else 0)).sum := by
  induction L with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.filter_cons, List.map_cons, List.sum_cons]
    cases p x <;> simp [ih] <;> omega

/-- Theorem 6 (Pillar 2): Kelly's Edge-Reconstruction Lemma!
    For EVERY pair of graphs `F, G : SimpleGraph n` with `|E(F)| ≤ |E(G)|`:
    `(|E(G)| - |E(F)|) * embCount F G = ∑_{e ∈ E(G)} embCount F (G - e)`. -/
theorem kelly_edge_lemma {n : Nat} (F G : SimpleGraph n) (hle : graphEdgeCount F ≤ graphEdgeCount G) :
    (graphEdgeCount G - graphEdgeCount F) * embCount F G =
    ((graphEdgeList G).map (fun e => embCount F (delEdge G e.1 e.2))).sum := by
  -- Rewrite RHS as double sum over e ∈ E(G) and π ∈ allPerms n, then swap!
  have hRHS : ((graphEdgeList G).map (fun e => embCount F (delEdge G e.1 e.2))).sum =
      ((allPerms n).map (fun π =>
        ((graphEdgeList G).map (fun e =>
          if IsSubgraphEmb F (delEdge G e.1 e.2) π then 1 else 0)).sum)).sum := by
    have h1 : ((graphEdgeList G).map (fun e => embCount F (delEdge G e.1 e.2))).sum =
        ((graphEdgeList G).map (fun e =>
          ((allPerms n).map (fun π =>
            if IsSubgraphEmb F (delEdge G e.1 e.2) π then 1 else 0)).sum)).sum := by
      congr 1
      apply List.map_congr_left
      intro e _
      exact filter_length_eq_sum_indicator (allPerms n) (fun π => IsSubgraphEmb F (delEdge G e.1 e.2) π)
    rw [h1, sum_map_double]
  rw [hRHS]
  -- Evaluate inner sum for each fixed π ∈ allPerms n!
  have hinner : ∀ π : Perm n,
      ((graphEdgeList G).map (fun e => if IsSubgraphEmb F (delEdge G e.1 e.2) π then 1 else 0)).sum =
      if IsSubgraphEmb F G π then graphEdgeCount G - graphEdgeCount F else 0 := by
    intro π
    rw [← filter_length_eq_sum_indicator]
    cases hemb : IsSubgraphEmb F G π with
    | false =>
      simp only [Bool.false_eq_true, ↓reduceIte]
      have hnil : (graphEdgeList G).filter (fun e => IsSubgraphEmb F (delEdge G e.1 e.2) π) = [] := by
        apply List.filter_eq_nil_iff.mpr
        intro e _ hsub_del
        have hsub_G : IsSubgraphEmb F G π = true := by
          rw [isSubgraphEmb_iff]
          intro u v huv
          have hd := (isSubgraphEmb_iff F (delEdge G e.1 e.2) π).mp hsub_del u v huv
          simp only [delEdge] at hd
          split at hd
          · cases hd
          · exact hd
        rw [hemb] at hsub_G; cases hsub_G
      rw [hnil]; rfl
    | true =>
      simp only [↓reduceIte]
      -- When π embeds F into G, an edge e ∈ E(G) satisfies `IsSubgraphEmb F (G - e) π = true`
      -- iff `e ∉ img := (graphEdgeList F).map (mapCanonEdge π)`!
      let img := (graphEdgeList F).map (mapCanonEdge π)
      have hpred : ∀ e ∈ graphEdgeList G,
          IsSubgraphEmb F (delEdge G e.1 e.2) π = !(e ∈ img) := by
        intro e he
        have helt : e.1.val < e.2.val := ((mem_graphEdgeList G e).mp he).1
        by_cases hm : e ∈ img
        · simp only [hm, decide_true, Bool.not_true]
          cases hdel : IsSubgraphEmb F (delEdge G e.1 e.2) π with
          | false => rfl
          | true =>
            rw [List.mem_map] at hm
            rcases hm with ⟨e0, he0, heq⟩
            have hadj0 : F.adj e0.1 e0.2 = true := ((mem_graphEdgeList F e0).mp he0).2
            have hd := (isSubgraphEmb_iff F (delEdge G e.1 e.2) π).mp hdel e0.1 e0.2 hadj0
            simp only [delEdge] at hd
            have hcond : (π.fwd e0.1 = e.1 ∧ π.fwd e0.2 = e.2) ∨ (π.fwd e0.1 = e.2 ∧ π.fwd e0.2 = e.1) := by
              unfold mapCanonEdge at heq
              by_cases hlt : (π.fwd e0.1).val < (π.fwd e0.2).val <;>
              simp only [hlt, ↓reduceIte] at heq
              · exact Or.inl (Prod.mk.inj heq)
              · have hp := Prod.mk.inj heq
                exact Or.inr ⟨hp.2, hp.1⟩
            simp [hcond] at hd
        · simp only [hm, decide_false, Bool.not_false]
          rw [isSubgraphEmb_iff]
          intro u v huv
          have hG := (isSubgraphEmb_iff F G π).mp hemb u v huv
          simp only [delEdge]
          have hnot : ¬ ((π.fwd u = e.1 ∧ π.fwd v = e.2) ∨ (π.fwd u = e.2 ∧ π.fwd v = e.1)) := by
            intro hc
            apply hm
            have hne : u ≠ v := fun h => by subst h; rw [F.loopless] at huv; cases huv
            let e0 : Fin n × Fin n := if u.val < v.val then (u, v) else (v, u)
            have he0_mem : e0 ∈ graphEdgeList F := by
              rw [mem_graphEdgeList]; dsimp [e0]
              by_cases hlt : u.val < v.val
              · simp [hlt, huv]
              · have hgt : v.val < u.val := by
                  have : u.val ≠ v.val := fun hv => hne (Fin.ext hv); omega
                simp only [hlt, ↓reduceIte]; exact ⟨hgt, by rw [F.symm]; exact huv⟩
            rw [List.mem_map]
            refine ⟨e0, he0_mem, ?_⟩
            unfold mapCanonEdge; dsimp [e0]
            rcases hc with ⟨h1, h2⟩ | ⟨h1, h2⟩
            · by_cases hlt : u.val < v.val
              · simp only [hlt, ↓reduceIte, h1, h2, helt]
              · simp only [hlt, ↓reduceIte, h1, h2]
                have hnotlt : ¬ (e.2.val < e.1.val) := by omega
                simp [hnotlt]
            · by_cases hlt : u.val < v.val
              · simp only [hlt, ↓reduceIte, h1, h2]
                have hnotlt : ¬ (e.2.val < e.1.val) := by omega
                simp [hnotlt]
              · simp only [hlt, ↓reduceIte, h1, h2, helt]
          simp [hnot, hG]
      have hfilt_eq : (graphEdgeList G).filter (fun e => IsSubgraphEmb F (delEdge G e.1 e.2) π) =
          (graphEdgeList G).filter (fun e => !(decide (e ∈ img))) :=
        List.filter_congr (fun e he => hpred e he)
      rw [hfilt_eq]
      -- Count `|E(G) \ img| = |E(G)| - |img| = |E(G)| - |E(F)|` using img.Nodup and img ⊆ E(G)!
      have himg_nd : img.Nodup := by
        have haux : ∀ (L : List (Fin n × Fin n)), L.Nodup → (∀ e ∈ L, e.1.val < e.2.val) →
            (L.map (mapCanonEdge π)).Nodup := by
          intro L hL hltL
          induction L with
          | nil => exact List.nodup_nil
          | cons x xs ih =>
            have ⟨hx, hxs⟩ := List.nodup_cons.mp hL
            rw [List.map_cons, List.nodup_cons]
            refine ⟨?_, ih hxs (fun e he => hltL e (List.mem_cons_of_mem _ he))⟩
            intro hmem
            rw [List.mem_map] at hmem
            rcases hmem with ⟨y, hy, hyeq⟩
            have hxy := mapCanonEdge_inj π (hltL y (List.mem_cons_of_mem _ hy))
              (hltL x (List.mem_cons_self ..)) hyeq
            exact hx (hxy ▸ hy)
        exact haux (graphEdgeList F) (nodup_graphEdgeList F) (fun e he => ((mem_graphEdgeList F e).mp he).1)
      have himg_sub : ∀ e ∈ img, e ∈ graphEdgeList G := by
        intro e he
        rw [List.mem_map] at he
        rcases he with ⟨e0, he0, rfl⟩
        have ⟨hlt0, hadj0⟩ := (mem_graphEdgeList F e0).mp he0
        have hne0 : e0.1 ≠ e0.2 := fun h => by rw [h] at hlt0; omega
        have hne_img : π.fwd e0.1 ≠ π.fwd e0.2 := fun h => hne0 (π.fwd_inj h)
        have hadj_img : G.adj (π.fwd e0.1) (π.fwd e0.2) = true :=
          (isSubgraphEmb_iff F G π).mp hemb e0.1 e0.2 hadj0
        rw [mem_graphEdgeList]; unfold mapCanonEdge
        by_cases hlt1 : (π.fwd e0.1).val < (π.fwd e0.2).val
        · simp [hlt1, hadj_img]
        · have hgt : (π.fwd e0.2).val < (π.fwd e0.1).val := by
            have : (π.fwd e0.1).val ≠ (π.fwd e0.2).val := fun hv => hne_img (Fin.ext hv); omega
          simp only [hlt1, ↓reduceIte]; exact ⟨hgt, by rw [G.symm]; exact hadj_img⟩
      -- Split E(G) into (e ∈ img) and (e ∉ img)
      have hsplit : ((graphEdgeList G).filter (fun e => decide (e ∈ img))).length +
          ((graphEdgeList G).filter (fun e => !(decide (e ∈ img)))).length = (graphEdgeList G).length := by
        clear himg_nd himg_sub hfilt_eq hpred
        induction (graphEdgeList G) with
        | nil => rfl
        | cons x xs ih =>
          simp only [List.filter_cons]
          cases decide (x ∈ img) <;> simp only [Bool.not_false, Bool.not_true, Bool.false_eq_true, ↓reduceIte, List.length_cons] <;> omega
      -- And `|(E(G).filter (· ∈ img))| = |img|` since both are Nodup with identical membership!
      have heq_in : ((graphEdgeList G).filter (fun e => decide (e ∈ img))).length = img.length := by
        have hle1 := nodup_subset_length_le ((graphEdgeList G).filter (fun e => decide (e ∈ img))) img
          ((nodup_graphEdgeList G).filter _) (fun x hx => of_decide_eq_true (List.mem_filter.mp hx).2)
        have hle2 := nodup_subset_length_le img ((graphEdgeList G).filter (fun e => decide (e ∈ img)))
          himg_nd (fun x hx => List.mem_filter.mpr ⟨himg_sub x hx, decide_eq_true hx⟩)
        exact Nat.le_antisymm hle1 hle2
      have himg_len : img.length = graphEdgeCount F := by simp [img, graphEdgeCount]
      unfold graphEdgeCount at *
      omega
  have hsum_inner : ((allPerms n).map (fun π =>
        ((graphEdgeList G).map (fun e => if IsSubgraphEmb F (delEdge G e.1 e.2) π then 1 else 0)).sum)).sum =
      ((allPerms n).map (fun π => if IsSubgraphEmb F G π then graphEdgeCount G - graphEdgeCount F else 0)).sum := by
    congr 1; apply List.map_congr_left; intro π _; exact hinner π
  rw [hsum_inner]
  -- Pull constant `(graphEdgeCount G - graphEdgeCount F)` out of the sum!
  have hconst : ∀ (c : Nat) (L : List (Perm n)) (p : Perm n → Bool),
      (L.map (fun π => if p π then c else 0)).sum = c * (L.filter p).length := by
    intro c L p
    induction L with
    | nil => simp
    | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, List.filter_cons, ih]
      cases p x <;> simp [Nat.mul_succ]; omega
  rw [hconst]
  rfl

/-- Theorem 7 (Pillar 2): Kelly's Edge-Deck Determination Corollary:
    if `EdgeDeckIso G H` and `|E(F)| < |E(G)|`, then `embCount F G = embCount F H`. -/
theorem kelly_edge_deck_determines_proper_subgraphs {n : Nat} (F G H : SimpleGraph n)
    (hdeck : EdgeDeckIso G H) (hlt : graphEdgeCount F < graphEdgeCount G) :
    embCount F G = embCount F H := by
  rcases hdeck with ⟨hlen, bij, bijInv, hleft, hright, hiso⟩
  have hEG_EH : graphEdgeCount G = graphEdgeCount H := hlen
  have hKG := kelly_edge_lemma F G (by omega)
  have hKH := kelly_edge_lemma F H (by omega)
  -- Show the two deck sums are equal by reindexing via bij!
  have hsum_eq :
      ((graphEdgeList G).map (fun e => embCount F (delEdge G e.1 e.2))).sum =
      ((graphEdgeList H).map (fun e => embCount F (delEdge H e.1 e.2))).sum := by
    -- Express both as sums over `List.finRange`!
    have hsum_fin : ∀ {α : Type} (L : List α) (f : α → Nat),
        (L.map f).sum = ((List.finRange L.length).map (fun i => f (L.get i))).sum := by
      intro α L f
      have hget : (List.finRange L.length).map (fun i => L.get i) = L := map_get_finRange L
      conv => lhs; rw [← hget]
      rw [List.map_map]; rfl
    rw [hsum_fin (graphEdgeList G), hsum_fin (graphEdgeList H)]
    -- Reindex sum over `Fin m` via bijection `bij`!
    have hbij_sum : ∀ {m1 m2 : Nat} (f1 : Fin m1 → Nat) (f2 : Fin m2 → Nat)
        (b : Fin m1 → Fin m2) (bi : Fin m2 → Fin m1),
        (∀ i, bi (b i) = i) → (∀ j, b (bi j) = j) → (∀ i, f1 i = f2 (b i)) →
        ((List.finRange m1).map f1).sum = ((List.finRange m2).map f2).sum := by
      intro m1 m2 f1 f2 b bi hl hr hfeq
      have hnd1 : ((List.finRange m1).map b).Nodup :=
        nodup_map_of_inj (fun x y h => by have := congrArg bi h; rw [hl, hl] at this; exact this)
          (List.nodup_finRange m1)
      have hnd2 : (List.finRange m2).Nodup := List.nodup_finRange m2
      have hmem : ∀ y, y ∈ (List.finRange m1).map b ↔ y ∈ List.finRange m2 := by
        intro y
        simp only [List.mem_map, List.mem_finRange, iff_true]
        exact ⟨bi y, trivial, hr y⟩
      -- Any two Nodup lists with identical elements have identical `.map f2` sums!
      have hnodup_sum : ∀ (A B : List (Fin m2)), A.Nodup → B.Nodup → (∀ y, y ∈ A ↔ y ∈ B) →
          (A.map f2).sum = (B.map f2).sum := by
        intro A
        induction A with
        | nil =>
          intro B _ _ hiff
          cases B with
          | nil => rfl
          | cons b0 _ => exact False.elim (by have := (hiff b0).mpr (List.mem_cons_self ..); cases this)
        | cons a as ih =>
          intro B hA hB hiff
          have ⟨ha_not, has_nd⟩ := List.nodup_cons.mp hA
          have ha_B : a ∈ B := (hiff a).mp (List.mem_cons_self ..)
          let B' := B.filter (fun y => decide (y ≠ a))
          have hB'_nd : B'.Nodup := hB.filter _
          have hiff' : ∀ y, y ∈ as ↔ y ∈ B' := by
            intro y
            simp only [B', List.mem_filter, decide_eq_true_eq]
            constructor
            · intro hy
              have hyne : y ≠ a := fun h => ha_not (h ▸ hy)
              exact ⟨(hiff y).mp (List.mem_cons_of_mem _ hy), hyne⟩
            · rintro ⟨hyB, hyne⟩
              cases (hiff y).mpr hyB with
              | head => exact False.elim (hyne rfl)
              | tail _ h => exact h
          have hsplitB : ∀ (M : List (Fin m2)), M.Nodup → a ∈ M →
              (M.map f2).sum = f2 a + ((M.filter (fun y => decide (y ≠ a))).map f2).sum := by
            intro M hM haM
            induction M with
            | nil => cases haM
            | cons z zs ihB =>
              have ⟨hz_not, hzs_nd⟩ := List.nodup_cons.mp hM
              simp only [List.map_cons, List.sum_cons, List.filter_cons]
              by_cases hza : z = a
              · subst hza
                have hf : decide (z ≠ z) = false := decide_eq_false (fun h => h rfl)
                rw [hf]; simp only [Bool.false_eq_true, ↓reduceIte]
                have hall : zs.filter (fun y => decide (y ≠ z)) = zs := by
                  apply List.filter_eq_self.mpr
                  intro y hy
                  have : y ≠ z := fun h => hz_not (h ▸ hy)
                  simp [this]
                rw [hall]
              · have ht : decide (z ≠ a) = true := decide_eq_true hza
                rw [ht]; simp only [↓reduceIte, List.map_cons, List.sum_cons]
                cases haM with
                | head => exact False.elim (hza rfl)
                | tail _ hm => rw [ihB hzs_nd hm]; omega
          rw [hsplitB B hB ha_B, List.map_cons, List.sum_cons, ih B' has_nd hB'_nd hiff']
      have h1 : ((List.finRange m1).map f1).sum = (((List.finRange m1).map b).map f2).sum := by
        rw [List.map_map]
        congr 1
        apply List.map_congr_left
        intro i _; exact hfeq i
      rw [h1]
      exact hnodup_sum ((List.finRange m1).map b) (List.finRange m2) hnd1 hnd2 hmem
    exact hbij_sum
      (fun i => embCount F (delEdge G ((graphEdgeList G).get i).1 ((graphEdgeList G).get i).2))
      (fun j => embCount F (delEdge H ((graphEdgeList H).get j).1 ((graphEdgeList H).get j).2))
      bij bijInv hleft hright
      (fun i => by
        rcases hiso i with ⟨π, hπ⟩
        exact embCount_iso_invariant F _ _ π hπ)
  have hmul : (graphEdgeCount G - graphEdgeCount F) * embCount F G =
              (graphEdgeCount G - graphEdgeCount F) * embCount F H := by
    rw [hKG, hsum_eq, ← hKH, hEG_EH]
  exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < graphEdgeCount G - graphEdgeCount F) hmul

/-! ============================================================================
    PILLAR 3: Lovász's 1972 Edge Reconstruction Theorem
              (2 * |E(G)| > C(n, 2) ∧ EdgeDeckIso G H → G ≅ H)
    ============================================================================ -/

/-- All subsets (sublists) of a list `L`, preserving order. -/
def allSubsets {α : Type} : List α → List (List α)
  | [] => [[]]
  | x :: xs =>
    let rest := allSubsets xs
    rest ++ rest.map (fun s => x :: s)

/-- Alternating sign `(-1)^k : Int`. -/
def altSign (k : Nat) : Int :=
  if k % 2 = 0 then 1 else -1

theorem altSign_succ (k : Nat) : altSign (k + 1) = - altSign k := by
  unfold altSign
  by_cases h : k % 2 = 0
  · have h1 : (k + 1) % 2 ≠ 0 := by omega
    simp [h, h1]
  · have h1 : (k + 1) % 2 = 0 := by omega
    simp [h, h1]

theorem altSign_mul_self (k : Nat) : altSign k * altSign k = 1 := by
  unfold altSign
  by_cases h : k % 2 = 0 <;> simp [h]

/-- Exact integer sum of a list of `Int`. -/
def sumIntList : List Int → Int
  | [] => 0
  | x :: xs => x + sumIntList xs

theorem sumIntList_append (L1 L2 : List Int) :
    sumIntList (L1 ++ L2) = sumIntList L1 + sumIntList L2 := by
  induction L1 with
  | nil => simp [sumIntList]
  | cons x xs ih => simp only [List.cons_append, sumIntList, ih]; omega

theorem sumIntList_map_add {α : Type} (L : List α) (f g : α → Int) :
    sumIntList (L.map (fun x => f x + g x)) = sumIntList (L.map f) + sumIntList (L.map g) := by
  induction L with
  | nil => simp [sumIntList]
  | cons x xs ih => simp only [List.map_cons, sumIntList, ih]; omega

theorem sumIntList_map_sub {α : Type} (L : List α) (f g : α → Int) :
    sumIntList (L.map (fun x => f x - g x)) = sumIntList (L.map f) - sumIntList (L.map g) := by
  induction L with
  | nil => simp [sumIntList]
  | cons x xs ih => simp only [List.map_cons, sumIntList, ih]; omega

theorem sumIntList_map_neg {α : Type} (L : List α) (f : α → Int) :
    sumIntList (L.map (fun x => - f x)) = - sumIntList (L.map f) := by
  induction L with
  | nil => simp [sumIntList]
  | cons x xs ih => simp only [List.map_cons, sumIntList, ih]; omega

theorem sumIntList_map_const_mul {α : Type} (c : Int) (L : List α) (f : α → Int) :
    sumIntList (L.map (fun x => c * f x)) = c * sumIntList (L.map f) := by
  induction L with
  | nil => simp [sumIntList]
  | cons x xs ih => simp only [List.map_cons, sumIntList, ih, Int.mul_add]

theorem sumIntList_swap {α β : Type} (L1 : List α) (L2 : List β) (f : α → β → Int) :
    sumIntList (L1.map (fun a => sumIntList (L2.map (fun b => f a b)))) =
    sumIntList (L2.map (fun b => sumIntList (L1.map (fun a => f a b)))) := by
  induction L1 with
  | nil =>
    simp only [List.map_nil, sumIntList]
    induction L2 with
    | nil => rfl
    | cons b bs ih =>
      simp only [List.map_cons, sumIntList]
      rw [← ih]; rfl
  | cons a as ih =>
    simp only [List.map_cons, sumIntList, ih]
    clear ih
    induction L2 with
    | nil => simp [sumIntList]
    | cons b bs ih2 =>
      simp only [List.map_cons, sumIntList]
      omega

/-- Helper: `IsSubgraphEmb (graphOfEdges es) G π = true ↔ es.all (fun e => G.adj (π.fwd e.1) (π.fwd e.2))`
    when every pair in `es` is non-diagonal (`e.1 ≠ e.2`). -/
theorem isSubgraphEmb_graphOfEdges {n : Nat} (es : List (Fin n × Fin n)) (G : SimpleGraph n) (π : Perm n)
    (hnd : ∀ e ∈ es, e.1 ≠ e.2) :
    IsSubgraphEmb (graphOfEdges es) G π = es.all (fun e => G.adj (π.fwd e.1) (π.fwd e.2)) := by
  cases h : es.all (fun e => G.adj (π.fwd e.1) (π.fwd e.2)) with
  | true =>
    rw [isSubgraphEmb_iff]
    intro u v huv
    simp only [graphOfEdges, Bool.and_eq_true, decide_eq_true_eq, edgeListContains, List.any_eq_true] at huv
    rcases huv.2 with ⟨e, he, hmatch⟩
    have hge := (List.all_eq_true.mp h) e he
    simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hmatch
    rcases hmatch with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact hge
    · rw [G.symm]; exact hge
  | false =>
    cases h1 : IsSubgraphEmb (graphOfEdges es) G π with
    | false => rfl
    | true =>
      have hall : es.all (fun e => G.adj (π.fwd e.1) (π.fwd e.2)) = true := by
        rw [List.all_eq_true]
        intro e he
        have hadj : (graphOfEdges es).adj e.1 e.2 = true := by
          simp only [graphOfEdges, Bool.and_eq_true, decide_eq_true_eq, edgeListContains, List.any_eq_true]
          exact ⟨hnd e he, ⟨e, he, by simp⟩⟩
        exact (isSubgraphEmb_iff (graphOfEdges es) G π).mp h1 e.1 e.2 hadj
      rw [h] at hall; cases hall

/-- Theorem 8 (Pillar 3): Pointwise Lovász inclusion–exclusion over all subsets of `E(X)`!
    For ANY edge list `es` of distinct non-diagonal edges, ANY graph `G`, and ANY `π ∈ S_n`:
    `[es ⊆ π⁻¹(Ḡ)] = ∑_{S ⊆ es} (-1)^{|S|} · [S ⊆ π⁻¹(G)]`. -/
theorem lovasz_inclusion_exclusion_perm {n : Nat} (G : SimpleGraph n) (π : Perm n) :
    ∀ (es : List (Fin n × Fin n)),
      (∀ e ∈ es, e.1 ≠ e.2) →
      ((if es.all (fun e => (complGraph G).adj (π.fwd e.1) (π.fwd e.2)) then (1 : Int) else 0)) =
      sumIntList ((allSubsets es).map (fun S =>
        altSign S.length * (if S.all (fun e => G.adj (π.fwd e.1) (π.fwd e.2)) then (1 : Int) else 0)))
  | [], _ => by simp [allSubsets, sumIntList, altSign]
  | e :: es, hnd => by
    have he_ne : e.1 ≠ e.2 := hnd e (List.mem_cons_self ..)
    have hπ_ne : π.fwd e.1 ≠ π.fwd e.2 := fun h => he_ne (π.fwd_inj h)
    have ih := lovasz_inclusion_exclusion_perm G π es (fun x hx => hnd x (List.mem_cons_of_mem _ hx))
    simp only [allSubsets, List.map_append, sumIntList_append, List.map_map]
    -- The second sum maps `S ↦ altSign (S.length + 1) * [e ∈ π⁻¹(G) ∧ S ⊆ π⁻¹(G)]`
    have hsecond : sumIntList ((allSubsets es).map (fun S =>
        altSign (S.length + 1) * (if (e :: S).all (fun x => G.adj (π.fwd x.1) (π.fwd x.2)) then (1 : Int) else 0))) =
      -(if G.adj (π.fwd e.1) (π.fwd e.2) then (1 : Int) else 0) *
        sumIntList ((allSubsets es).map (fun S =>
          altSign S.length * (if S.all (fun x => G.adj (π.fwd x.1) (π.fwd x.2)) then (1 : Int) else 0))) := by
      rw [← sumIntList_map_const_mul]
      congr 1
      apply List.map_congr_left
      intro S _
      simp only [List.all_cons, altSign_succ]
      by_cases hge : G.adj (π.fwd e.1) (π.fwd e.2) = true <;>
      by_cases hS : S.all (fun x => G.adj (π.fwd x.1) (π.fwd x.2)) = true <;>
        simp [hge, hS]
    change _ = sumIntList ((allSubsets es).map (fun S =>
        altSign S.length * (if S.all (fun x => G.adj (π.fwd x.1) (π.fwd x.2)) then (1 : Int) else 0))) +
      sumIntList ((allSubsets es).map (fun S =>
        altSign (S.length + 1) * (if (e :: S).all (fun x => G.adj (π.fwd x.1) (π.fwd x.2)) then (1 : Int) else 0)))
    rw [hsecond, ← ih]
    have hce : (complGraph G).adj (π.fwd e.1) (π.fwd e.2) = !(G.adj (π.fwd e.1) (π.fwd e.2)) := by
      simp [complGraph, hπ_ne]
    simp only [List.all_cons, hce]
    cases hge : G.adj (π.fwd e.1) (π.fwd e.2) <;> cases hes : es.all (fun x => (complGraph G).adj (π.fwd x.1) (π.fwd x.2)) <;>
      simp

/-- Theorem 9 (Pillar 3): Global Lovász Complement-Embedding Alternating Identity!
    `(embCount X Ḡ : Int) = ∑_{S ⊆ E(X)} (-1)^{|S|} · (embCount (graphOfEdges S) G : Int)`. -/
theorem lovasz_inclusion_exclusion_global {n : Nat} (X G : SimpleGraph n) :
    (embCount X (complGraph G) : Int) =
    sumIntList ((allSubsets (graphEdgeList X)).map (fun S =>
      altSign S.length * (embCount (graphOfEdges S) G : Int))) := by
  have hX_nd : ∀ e ∈ graphEdgeList X, e.1 ≠ e.2 := by
    intro e he
    have hlt := ((mem_graphEdgeList X e).mp he).1
    intro h; rw [h] at hlt; omega
  have hS_nd : ∀ S ∈ allSubsets (graphEdgeList X), ∀ e ∈ S, e.1 ≠ e.2 := by
    have hsub : ∀ {α : Type} (L : List α) (S : List α), S ∈ allSubsets L → ∀ x ∈ S, x ∈ L := by
      intro α L
      induction L with
      | nil => intro S hS; simp [allSubsets] at hS; subst hS; intro _ hx; cases hx
      | cons a as ih =>
        intro S hS
        simp only [allSubsets, List.mem_append, List.mem_map] at hS
        rcases hS with h1 | ⟨S', hS', rfl⟩
        · intro x hx; exact List.mem_cons_of_mem _ (ih S h1 x hx)
        · intro x hx
          cases hx with
          | head => exact List.mem_cons_self ..
          | tail _ h => exact List.mem_cons_of_mem _ (ih S' hS' x h)
    intro S hS e he
    exact hX_nd e (hsub (graphEdgeList X) S hS e he)
  -- Express embCount as sumIntList over allPerms n!
  have hemb_int : ∀ (F T : SimpleGraph n),
      (embCount F T : Int) = sumIntList ((allPerms n).map (fun π => if IsSubgraphEmb F T π then (1 : Int) else 0)) := by
    intro F T
    unfold embCount
    rw [filter_length_eq_sum_indicator]
    induction (allPerms n) with
    | nil => rfl
    | cons π rest ih =>
      simp only [List.map_cons, List.sum_cons, sumIntList, Int.natCast_add, ih]
      cases IsSubgraphEmb F T π <;> simp
  rw [hemb_int X (complGraph G)]
  have hLHS_eq : sumIntList ((allPerms n).map (fun π => if IsSubgraphEmb X (complGraph G) π then (1 : Int) else 0)) =
      sumIntList ((allPerms n).map (fun π =>
        sumIntList ((allSubsets (graphEdgeList X)).map (fun S =>
          altSign S.length * (if S.all (fun e => G.adj (π.fwd e.1) (π.fwd e.2)) then (1 : Int) else 0))))) := by
    congr 1
    apply List.map_congr_left
    intro π _
    unfold IsSubgraphEmb
    exact lovasz_inclusion_exclusion_perm G π (graphEdgeList X) hX_nd
  rw [hLHS_eq, sumIntList_swap]
  congr 1
  apply List.map_congr_left
  intro S hS
  rw [sumIntList_map_const_mul, hemb_int (graphOfEdges S) G]
  congr 1
  congr 1
  apply List.map_congr_left
  intro π _
  rw [isSubgraphEmb_graphOfEdges S G π (hS_nd S hS)]

/-- Helper: For any `S ∈ allSubsets L`, `S.length ≤ L.length`, and `S.length = L.length ↔ S = L`. -/
theorem allSubsets_length_le_and_unique_full {α : Type} :
    ∀ (L : List α),
      (∀ S ∈ allSubsets L, S.length ≤ L.length) ∧
      (∀ S ∈ allSubsets L, S.length = L.length ↔ S = L) ∧
      (L ∈ allSubsets L) ∧
      (L.Nodup → (allSubsets L).Nodup)
  | [] => by simp [allSubsets]
  | x :: xs => by
    have ⟨hle, huniq, hmem, hnd⟩ := allSubsets_length_le_and_unique_full xs
    refine ⟨?_, ?_, ?_, ?_⟩
    · intro S hS
      simp only [allSubsets, List.mem_append, List.mem_map] at hS
      rcases hS with h1 | ⟨S', hS', rfl⟩
      · have := hle S h1; simp; omega
      · have := hle S' hS'; simp; omega
    · intro S hS
      simp only [allSubsets, List.mem_append, List.mem_map] at hS
      rcases hS with h1 | ⟨S', hS', rfl⟩
      · have hlt : S.length ≤ xs.length := hle S h1
        constructor
        · intro heq; simp at heq; omega
        · intro heq; rw [heq] at hlt; simp at hlt; omega
      · simp only [List.length_cons, Nat.succ.injEq, List.cons.injEq, true_and]
        exact huniq S' hS'
    · simp only [allSubsets, List.mem_append, List.mem_map]
      exact Or.inr ⟨xs, hmem, rfl⟩
    · intro hLnd
      have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hLnd
      have hrest_nd := hnd hxs_nd
      simp only [allSubsets]
      rw [List.nodup_append]
      refine ⟨hrest_nd, nodup_map_of_inj (fun _ _ h => (List.cons.inj h).2) hrest_nd, ?_⟩
      intro S hS S2 hS2 heq
      subst heq
      rw [List.mem_map] at hS2
      rcases hS2 with ⟨S', _, hEq⟩
      -- x ∈ x :: S' = S ∈ allSubsets xs implies x ∈ xs, contradicting hx_not!
      have hsub : ∀ (M : List α) (T : List α), T ∈ allSubsets M → ∀ z ∈ T, z ∈ M := by
        intro M
        induction M with
        | nil => intro T hT; simp [allSubsets] at hT; subst hT; intro _ hz; cases hz
        | cons a as ih =>
          intro T hT
          simp only [allSubsets, List.mem_append, List.mem_map] at hT
          rcases hT with h1 | ⟨T', hT', rfl⟩
          · intro z hz; exact List.mem_cons_of_mem _ (ih T h1 z hz)
          · intro z hz
            cases hz with
            | head => exact List.mem_cons_self ..
            | tail _ h => exact List.mem_cons_of_mem _ (ih T' hT' z h)
      have hx_in_S : x ∈ S := by rw [← hEq]; exact List.mem_cons_self ..
      exact hx_not (hsub xs S hS x hx_in_S)

/-- Helper: `graphEdgeCount (graphOfEdges S) ≤ S.length` for any edge list `S`. -/
theorem edgeCount_graphOfEdges_le {n : Nat} (S : List (Fin n × Fin n))
    (hS : ∀ e ∈ S, e.1.val < e.2.val) :
    graphEdgeCount (graphOfEdges S) ≤ S.length := by
  -- Every edge `e ∈ graphEdgeList (graphOfEdges S)` must belong to `S`!
  have hsub : ∀ e ∈ graphEdgeList (graphOfEdges S), e ∈ S := by
    intro e he
    have ⟨hlt, hadj⟩ := (mem_graphEdgeList (graphOfEdges S) e).mp he
    simp only [graphOfEdges, Bool.and_eq_true, edgeListContains, List.any_eq_true] at hadj
    rcases hadj.2 with ⟨e0, he0, hmatch⟩
    simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hmatch
    rcases hmatch with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · have : e = e0 := Prod.ext h1.symm h2.symm
      rw [this]; exact he0
    · have hlt0 := hS e0 he0
      rw [h1, h2] at hlt0; omega
  exact nodup_subset_length_le (graphEdgeList (graphOfEdges S)) S (nodup_graphEdgeList _) hsub

/-- Helper: `graphOfEdges (graphEdgeList X)` is identical to `X` in `embCount`. -/
theorem embCount_graphOfEdges_self {n : Nat} (X G : SimpleGraph n) :
    embCount (graphOfEdges (graphEdgeList X)) G = embCount X G := by
  have hX_nd : ∀ e ∈ graphEdgeList X, e.1 ≠ e.2 := by
    intro e he; have hlt := ((mem_graphEdgeList X e).mp he).1; intro h; rw [h] at hlt; omega
  unfold embCount
  congr 1
  apply List.filter_congr
  intro π _
  rw [isSubgraphEmb_graphOfEdges (graphEdgeList X) G π hX_nd]
  rfl

/-- Theorem 10 (Pillar 3): Lovász Edge-Deck Difference Cancellation Identity!
    If `EdgeDeckIso G H` and `|E(X)| = |E(G)|`, then all proper subsets cancel via Kelly's Lemma:
    `(embCount X Ḡ : Int) - (embCount X H̄ : Int) = (-1)^{|E(X)|} · ((embCount X G : Int) - (embCount X H : Int))`. -/
theorem lovasz_edge_deck_difference_identity {n : Nat} (X G H : SimpleGraph n)
    (hdeck : EdgeDeckIso G H) (heq : graphEdgeCount X = graphEdgeCount G) :
    (embCount X (complGraph G) : Int) - (embCount X (complGraph H) : Int) =
    altSign (graphEdgeCount X) * ((embCount X G : Int) - (embCount X H : Int)) := by
  rw [lovasz_inclusion_exclusion_global X G, lovasz_inclusion_exclusion_global X H, ← sumIntList_map_sub]
  -- Every subset S ≠ graphEdgeList X has |S| < |E(X)| = |E(G)|, so its difference term is 0!
  let L := graphEdgeList X
  have ⟨hle, huniq, hmemL, hnd_sub⟩ := allSubsets_length_le_and_unique_full L
  have hL_nd : L.Nodup := nodup_graphEdgeList X
  have hsub_nd : (allSubsets L).Nodup := hnd_sub hL_nd
  have hS_lt_ord : ∀ S ∈ allSubsets L, ∀ e ∈ S, e.1.val < e.2.val := by
    have hsub : ∀ (M : List (Fin n × Fin n)) (T : List (Fin n × Fin n)), T ∈ allSubsets M → ∀ e ∈ T, e ∈ M := by
      intro M
      induction M with
      | nil => intro T hT; simp [allSubsets] at hT; subst hT; intro _ he; cases he
      | cons a as ih =>
        intro T hT
        simp only [allSubsets, List.mem_append, List.mem_map] at hT
        rcases hT with h1 | ⟨T', hT', rfl⟩
        · intro e he; exact List.mem_cons_of_mem _ (ih T h1 e he)
        · intro e he
          cases he with
          | head => exact List.mem_cons_self ..
          | tail _ h => exact List.mem_cons_of_mem _ (ih T' hT' e h)
    intro S hS e he
    exact ((mem_graphEdgeList X e).mp (hsub L S hS e he)).1
  have hzero : ∀ S ∈ allSubsets L, S ≠ L →
      altSign S.length * (embCount (graphOfEdges S) G : Int) -
      altSign S.length * (embCount (graphOfEdges S) H : Int) = 0 := by
    intro S hS hne
    have hS_le := hle S hS
    have hS_ne_len : S.length ≠ L.length := fun h => hne ((huniq S hS).mp h)
    have hS_lt : S.length < L.length := by omega
    have hF_lt : graphEdgeCount (graphOfEdges S) < graphEdgeCount G := by
      have h1 := edgeCount_graphOfEdges_le S (hS_lt_ord S hS)
      have hLlen : L.length = graphEdgeCount X := rfl
      omega
    have hkelly := kelly_edge_deck_determines_proper_subgraphs (graphOfEdges S) G H hdeck hF_lt
    rw [hkelly]; omega
  -- Helper: sumIntList over a Nodup list where only one element `a ∈ M` is nonzero equals `f a`!
  have hsingle : ∀ {α : Type} (M : List α) (a : α) (f : α → Int),
      M.Nodup → a ∈ M → (∀ x ∈ M, x ≠ a → f x = 0) → sumIntList (M.map f) = f a := by
    intro α M a f hM ha hz
    induction M with
    | nil => cases ha
    | cons x xs ih =>
      have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hM
      simp only [List.map_cons, sumIntList]
      by_cases hxa : x = a
      · subst hxa
        have hrest : sumIntList (xs.map f) = 0 := by
          have haux : ∀ (N : List α), (∀ y ∈ N, f y = 0) → sumIntList (N.map f) = 0 := by
            intro N hN
            induction N with
            | nil => rfl
            | cons y ys ihy =>
              simp only [List.map_cons, sumIntList, hN y (List.mem_cons_self ..),
                         ihy (fun z hz' => hN z (List.mem_cons_of_mem _ hz'))]
              omega
          exact haux xs (fun y hy => hz y (List.mem_cons_of_mem _ hy) (fun h => hx_not (h ▸ hy)))
        rw [hrest]; omega
      · have hfx : f x = 0 := hz x (List.mem_cons_self ..) hxa
        have ha' : a ∈ xs := by
          cases ha with
          | head => exact False.elim (hxa rfl)
          | tail _ h => exact h
        rw [hfx, ih hxs_nd ha' (fun z hz' => hz z (List.mem_cons_of_mem _ hz'))]; omega
  rw [hsingle (allSubsets L) L _ hsub_nd hmemL hzero]
  rw [embCount_graphOfEdges_self X G, embCount_graphOfEdges_self X H, ← Int.mul_sub]
  rfl

/-- Theorem 11 (Pillar 3 — CROWN JEWEL): Lovász's 1972 Edge Reconstruction Theorem!
    For EVERY `n : Nat` and EVERY pair of finite simple graphs `G, H : SimpleGraph n`:
    if `G` and `H` have isomorphic edge-decks and `2 * |E(G)| > n * (n - 1) / 2`
    (equivalently `4 * |E(G)| > n * (n - 1)`), then `G ≅ H`! -/
theorem lovasz_edge_reconstruction_theorem {n : Nat} (G H : SimpleGraph n)
    (hdeck : EdgeDeckIso G H)
    (hdense : n * (n - 1) < 4 * graphEdgeCount G) :
    ∃ π : Perm n, IsGraphIso G H π = true := by
  have hEG_EH : graphEdgeCount G = graphEdgeCount H := by
    rcases hdeck with ⟨hlen, _⟩; exact hlen
  have hcomplG := edgeCount_add_compl G
  have hcomplH := edgeCount_add_compl H
  have hltG : graphEdgeCount (complGraph G) < graphEdgeCount G := by omega
  have hltH : graphEdgeCount (complGraph H) < graphEdgeCount G := by omega
  have hzeroG : embCount G (complGraph G) = 0 :=
    (embCount_pos_self_and_zero_of_more_edges G (complGraph G)).2 hltG
  have hzeroH : embCount G (complGraph H) = 0 :=
    (embCount_pos_self_and_zero_of_more_edges G (complGraph H)).2 hltH
  have hdiff := lovasz_edge_deck_difference_identity G G H hdeck rfl
  rw [hzeroG, hzeroH] at hdiff
  have hmul0 : altSign (graphEdgeCount G) * ((embCount G G : Int) - (embCount G H : Int)) = 0 := by
    omega
  have heq_emb : (embCount G G : Int) - (embCount G H : Int) = 0 := by
    have h1 := congrArg (fun x => altSign (graphEdgeCount G) * x) hmul0
    rw [← Int.mul_assoc, altSign_mul_self, Int.one_mul, Int.mul_zero] at h1
    exact h1
  have hpos_self : 1 ≤ embCount G G := (embCount_pos_self_and_zero_of_more_edges G G).1
  have hpos_H : 1 ≤ embCount G H := by omega
  unfold embCount at hpos_H
  cases hf : (allPerms n).filter (fun π => IsSubgraphEmb G H π) with
  | nil => rw [hf] at hpos_H; simp at hpos_H
  | cons π rest =>
    have hmem : π ∈ (allPerms n).filter (fun π => IsSubgraphEmb G H π) := by
      rw [hf]; exact List.mem_cons_self ..
    have hemb : IsSubgraphEmb G H π = true := (List.mem_filter.mp hmem).2
    exact ⟨π, subgraphEmb_eq_edgeCount_implies_iso G H π hemb hEG_EH⟩

/-! ============================================================================
    PILLAR 4: Exact Legendre p-adic Factorial Valuation (Repaired Proposition 1),
              Graph-Level Handshaking & High-Degree Excess (Repaired C14),
              and Scaled Density-Closure Inequalities (Repaired Table 1 #18)
    ============================================================================ -/

/-- Prime predicate via Euclid's lemma (`p ≥ 2`). -/
def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ a b : Nat, p ∣ a * b → p ∣ a ∨ p ∣ b

/-- Truncated Legendre sum `L(p, s, R) = ∑_{j=1}^s ⌊R / p^j⌋`. -/
def legendreSum (p : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | s + 1, R => legendreSum p s R + R / (p ^ (s + 1))

/-- Factorial `R!`. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Theorem 12 (Pillar 4): Universal truncated Legendre upper bound for ALL integers `p ≥ 2`, `s, R : Nat`:
    `(p - 1) * ∑_{j=1}^s ⌊R / p^j⌋ ≤ R`. -/
theorem legendre_truncated_upper_bound (p s R : Nat) (hp : 2 ≤ p) :
    (p - 1) * legendreSum p s R ≤ R := by
  -- Stronger invariant: `(p - 1) * legendreSum p s R + R / p^s ≤ R`!
  have hstr : ∀ k, (p - 1) * legendreSum p k R + R / (p ^ k) ≤ R := by
    intro k
    induction k with
    | zero => simp [legendreSum]
    | succ k ih =>
      simp only [legendreSum, Nat.mul_add]
      have hdiv : p * (R / (p ^ (k + 1))) ≤ R / (p ^ k) := by
        rw [Nat.pow_succ, ← Nat.div_div_eq_div_mul, Nat.mul_comm]
        exact Nat.div_mul_le_self (R / (p ^ k)) p
      have hpm : (p - 1) * (R / (p ^ (k + 1))) + R / (p ^ (k + 1)) = p * (R / (p ^ (k + 1))) := by
        have h1 := Nat.add_mul (p - 1) 1 (R / (p ^ (k + 1)))
        rw [Nat.one_mul, show p - 1 + 1 = p by omega] at h1
        exact h1.symm
      omega
  exact Nat.le_trans (Nat.le_add_right _ _) (hstr s)

/-- Exact p-adic valuation of a positive integer `m` (by well-founded recursion on `m`). -/
def padicVal (p : Nat) (hp : 2 ≤ p) (m : Nat) : Nat :=
  if h0 : m = 0 then 0
  else if hd : m % p = 0 then
    have _hlt : m / p < m := Nat.div_lt_self (by omega) (by omega)
    1 + padicVal p hp (m / p)
  else 0
termination_by m

theorem padicVal_dvd (p : Nat) (hp : 2 ≤ p) :
    ∀ (bound m : Nat), m ≤ bound → 0 < m →
      p ^ (padicVal p hp m) ∣ m ∧ ¬ (p ^ (padicVal p hp m + 1) ∣ m)
  | 0, m, hle, hm => by omega
  | bound + 1, m, hle, hm => by
    unfold padicVal
    have hm0 : m ≠ 0 := by omega
    simp only [hm0, ↓reduceDIte]
    by_cases hd : m % p = 0
    · simp only [hd, ↓reduceDIte]
      have hlt : m / p < m := Nat.div_lt_self hm (by omega)
      have hdiv_pos : 0 < m / p := by
        have hdm := Nat.div_add_mod m p
        cases hq : m / p with
        | zero => rw [hq, Nat.mul_zero, hd, Nat.add_zero] at hdm; omega
        | succ _ => exact Nat.succ_pos _
      have ⟨hd1, hd2⟩ := padicVal_dvd p hp bound (m / p) (by omega) hdiv_pos
      have hm_eq : m = p * (m / p) := by
        have hdm := Nat.div_add_mod m p; omega
      let v := padicVal p hp (m / p)
      constructor
      · rcases hd1 with ⟨q, hq⟩
        refine ⟨q, ?_⟩
        calc m = p * (m / p) := hm_eq
          _ = p * (p ^ v * q) := by rw [hq]
          _ = p ^ v * p * q := by rw [← Nat.mul_assoc, Nat.mul_comm p (p ^ v)]
          _ = p ^ (1 + v) * q := by rw [Nat.add_comm 1 v, Nat.pow_succ]
      · intro ⟨q, hq⟩
        apply hd2
        refine ⟨q, ?_⟩
        have h1 : p * (m / p) = p * (p ^ (v + 1) * q) := by
          calc p * (m / p) = m := hm_eq.symm
            _ = p ^ (1 + v + 1) * q := hq
            _ = p ^ (v + 1) * p * q := by rw [Nat.add_comm 1 v, Nat.pow_succ]
            _ = p * (p ^ (v + 1) * q) := by rw [Nat.mul_comm (p ^ (v + 1)) p, Nat.mul_assoc]
        exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < p) h1
    · simp only [hd, ↓reduceDIte, Nat.pow_zero, Nat.zero_add, Nat.pow_one]
      refine ⟨Nat.one_dvd m, fun h => hd (Nat.mod_eq_zero_of_dvd h)⟩

theorem padicVal_dvd_self (p : Nat) (hp : 2 ≤ p) (m : Nat) (hm : 0 < m) :
    p ^ (padicVal p hp m) ∣ m ∧ ¬ (p ^ (padicVal p hp m + 1) ∣ m) :=
  padicVal_dvd p hp m m (Nat.le_refl m) hm

theorem padicVal_mul {p : Nat} (hp : IsPrime p) (a b : Nat) (ha : 0 < a) (hb : 0 < b) :
    padicVal p hp.1 (a * b) = padicVal p hp.1 a + padicVal p hp.1 b := by
  have ⟨ha1, ha2⟩ := padicVal_dvd_self p hp.1 a ha
  have ⟨hb1, hb2⟩ := padicVal_dvd_self p hp.1 b hb
  have ⟨hab1, hab2⟩ := padicVal_dvd_self p hp.1 (a * b) (Nat.mul_pos ha hb)
  -- First, p^(va + vb) ∣ a * b
  have hge : padicVal p hp.1 a + padicVal p hp.1 b ≤ padicVal p hp.1 (a * b) := by
    rcases ha1 with ⟨qa, hqa⟩
    rcases hb1 with ⟨qb, hqb⟩
    have hdvd : p ^ (padicVal p hp.1 a + padicVal p hp.1 b) ∣ a * b := by
      refine ⟨qa * qb, ?_⟩
      rw [Nat.pow_add]
      calc a * b = (p ^ padicVal p hp.1 a * qa) * (p ^ padicVal p hp.1 b * qb) := by rw [← hqa, ← hqb]
        _ = p ^ padicVal p hp.1 a * (qa * (p ^ padicVal p hp.1 b * qb)) := Nat.mul_assoc _ _ _
        _ = p ^ padicVal p hp.1 a * (p ^ padicVal p hp.1 b * (qa * qb)) := by
            congr 1; rw [← Nat.mul_assoc, Nat.mul_comm qa (p ^ _), Nat.mul_assoc]
        _ = p ^ padicVal p hp.1 a * p ^ padicVal p hp.1 b * (qa * qb) := (Nat.mul_assoc _ _ _).symm
    by_cases h : padicVal p hp.1 a + padicVal p hp.1 b ≤ padicVal p hp.1 (a * b)
    · exact h
    · have hgt : padicVal p hp.1 (a * b) + 1 ≤ padicVal p hp.1 a + padicVal p hp.1 b := by omega
      have hpow_dvd : p ^ (padicVal p hp.1 (a * b) + 1) ∣ p ^ (padicVal p hp.1 a + padicVal p hp.1 b) :=
        ⟨p ^ (padicVal p hp.1 a + padicVal p hp.1 b - (padicVal p hp.1 (a * b) + 1)), by
          rw [← Nat.pow_add]; congr 1; omega⟩
      exact False.elim (hab2 (Nat.dvd_trans hpow_dvd hdvd))
  -- Second, ¬ (p^(va + vb + 1) ∣ a * b) by Euclid's lemma on qa * qb!
  have hle : padicVal p hp.1 (a * b) ≤ padicVal p hp.1 a + padicVal p hp.1 b := by
    by_cases h : padicVal p hp.1 (a * b) ≤ padicVal p hp.1 a + padicVal p hp.1 b
    · exact h
    · have hgt : padicVal p hp.1 a + padicVal p hp.1 b + 1 ≤ padicVal p hp.1 (a * b) := by omega
      have hpow_dvd : p ^ (padicVal p hp.1 a + padicVal p hp.1 b + 1) ∣ p ^ padicVal p hp.1 (a * b) :=
        ⟨p ^ (padicVal p hp.1 (a * b) - (padicVal p hp.1 a + padicVal p hp.1 b + 1)), by
          rw [← Nat.pow_add]; congr 1; omega⟩
      have hdvd_ab := Nat.dvd_trans hpow_dvd hab1
      rcases ha1 with ⟨qa, hqa⟩
      rcases hb1 with ⟨qb, hqb⟩
      rcases hdvd_ab with ⟨q, hq⟩
      have hp_pos : 0 < p ^ (padicVal p hp.1 a + padicVal p hp.1 b) := Nat.pow_pos (by have := hp.1; omega)
      have hq_eq : p ^ (padicVal p hp.1 a + padicVal p hp.1 b) * (qa * qb) =
                   p ^ (padicVal p hp.1 a + padicVal p hp.1 b) * (p * q) := by
        have hL : p ^ (padicVal p hp.1 a + padicVal p hp.1 b) * (qa * qb) = a * b := by
          rw [Nat.pow_add]
          calc p ^ padicVal p hp.1 a * p ^ padicVal p hp.1 b * (qa * qb)
              = p ^ padicVal p hp.1 a * (p ^ padicVal p hp.1 b * (qa * qb)) := Nat.mul_assoc _ _ _
            _ = p ^ padicVal p hp.1 a * (qa * (p ^ padicVal p hp.1 b * qb)) := by
                congr 1; rw [← Nat.mul_assoc, Nat.mul_comm (p ^ _) qa, Nat.mul_assoc]
            _ = (p ^ padicVal p hp.1 a * qa) * (p ^ padicVal p hp.1 b * qb) := (Nat.mul_assoc _ _ _).symm
            _ = a * b := by rw [← hqa, ← hqb]
        rw [hL, hq, Nat.pow_succ, Nat.mul_assoc]
      have hqaqb : p ∣ qa * qb := ⟨q, Nat.eq_of_mul_eq_mul_left hp_pos hq_eq⟩
      cases hp.2 qa qb hqaqb with
      | inl hpa =>
        rcases hpa with ⟨r, hr⟩
        exact False.elim (ha2 ⟨r, by
          calc a = p ^ padicVal p hp.1 a * qa := hqa
            _ = p ^ padicVal p hp.1 a * (p * r) := by rw [hr]
            _ = p ^ (padicVal p hp.1 a + 1) * r := by rw [Nat.pow_succ, Nat.mul_assoc]⟩)
      | inr hpb =>
        rcases hpb with ⟨r, hr⟩
        exact False.elim (hb2 ⟨r, by
          calc b = p ^ padicVal p hp.1 b * qb := hqb
            _ = p ^ padicVal p hp.1 b * (p * r) := by rw [hr]
            _ = p ^ (padicVal p hp.1 b + 1) * r := by rw [Nat.pow_succ, Nat.mul_assoc]⟩)
  exact Nat.le_antisymm hle hge

theorem fact_pos (R : Nat) : 0 < fact R := by
  induction R with
  | zero => exact Nat.zero_lt_one
  | succ R ih => exact Nat.mul_pos (Nat.succ_pos R) ih

/-- Helper: `padicVal p hp (n + 1)` equals the count of `j ∈ {1..s}` with `p^j ∣ (n + 1)` when `n + 1 < p^s`. -/
theorem legendreSum_step {p : Nat} (hp : IsPrime p) :
    ∀ (s n : Nat), n + 1 < p ^ s →
      legendreSum p s (n + 1) = legendreSum p s n + padicVal p hp.1 (n + 1) := by
  -- Prove for EVERY j ≥ 1: `(n + 1) / p^j = n / p^j + (if p^j ∣ (n + 1) then 1 else 0)`!
  have hdiv_step : ∀ (d n : Nat), 0 < d →
      (n + 1) / d = n / d + (if d ∣ (n + 1) then 1 else 0) := by
    intro d n hd
    by_cases hdvd : d ∣ (n + 1)
    · simp only [hdvd, ↓reduceIte]
      rcases hdvd with ⟨q, hq⟩
      have hq_pos : 0 < q := by
        cases q with
        | zero => simp at hq
        | succ _ => exact Nat.succ_pos _
      have h1 : (n + 1) / d = q := by rw [hq, Nat.mul_div_cancel_left q hd]
      have h2 : n / d = q - 1 := by
        have hn : n = d * (q - 1) + (d - 1) := by
          have : d * q = d * (q - 1) + d := by
            have hq1 : q = (q - 1) + 1 := by omega
            conv => lhs; rw [hq1]
            rw [Nat.mul_add, Nat.mul_one]
          omega
        rw [hn, Nat.mul_add_div hd, Nat.div_eq_of_lt (by omega : d - 1 < d), Nat.add_zero]
      omega
    · simp only [hdvd, ↓reduceIte, Nat.add_zero]
      have hmod : (n + 1) % d ≠ 0 := fun hm => hdvd (Nat.dvd_of_mod_eq_zero hm)
      have hdm := Nat.div_add_mod (n + 1) d
      have hlt := Nat.mod_lt (n + 1) hd
      have hn : n = d * ((n + 1) / d) + ((n + 1) % d - 1) := by omega
      conv => rhs; rw [hn, Nat.mul_add_div hd, Nat.div_eq_of_lt (by omega : (n + 1) % d - 1 < d), Nat.add_zero]
  -- Now sum `if p^j ∣ (n + 1) then 1 else 0` over `j = 1 .. s` = `min s (padicVal p hp.1 (n + 1))`!
  have hcount : ∀ (s n : Nat),
      legendreSum p s (n + 1) = legendreSum p s n + min s (padicVal p hp.1 (n + 1)) := by
    intro s n
    have ⟨hd1, hd2⟩ := padicVal_dvd_self p hp.1 (n + 1) (Nat.succ_pos n)
    induction s with
    | zero => simp [legendreSum]
    | succ s ih =>
      simp only [legendreSum, ih]
      have hpow_pos : 0 < p ^ (s + 1) := Nat.pow_pos (by have := hp.1; omega)
      rw [hdiv_step (p ^ (s + 1)) n hpow_pos]
      by_cases hle : s + 1 ≤ padicVal p hp.1 (n + 1)
      · have hdvd : p ^ (s + 1) ∣ (n + 1) :=
          Nat.dvd_trans ⟨p ^ (padicVal p hp.1 (n + 1) - (s + 1)), by rw [← Nat.pow_add]; congr 1; omega⟩ hd1
        simp only [hdvd, ↓reduceIte]; omega
      · have hnot : ¬ (p ^ (s + 1) ∣ (n + 1)) := by
          intro h
          have hge : padicVal p hp.1 (n + 1) + 1 ≤ s + 1 := by omega
          have hpow_dvd : p ^ (padicVal p hp.1 (n + 1) + 1) ∣ p ^ (s + 1) :=
            ⟨p ^ (s + 1 - (padicVal p hp.1 (n + 1) + 1)), by rw [← Nat.pow_add]; congr 1; omega⟩
          exact hd2 (Nat.dvd_trans hpow_dvd h)
        simp only [hnot, ↓reduceIte]; omega
  intro s n hlt
  rw [hcount s n]
  have ⟨hd1, _⟩ := padicVal_dvd_self p hp.1 (n + 1) (Nat.succ_pos n)
  have hle_pow : p ^ padicVal p hp.1 (n + 1) ≤ n + 1 := Nat.le_of_dvd (Nat.succ_pos n) hd1
  have hv_lt : padicVal p hp.1 (n + 1) < s := by
    by_cases h : padicVal p hp.1 (n + 1) < s
    · exact h
    · have hge : s ≤ padicVal p hp.1 (n + 1) := by omega
      have hpow_le : p ^ s ≤ p ^ padicVal p hp.1 (n + 1) := Nat.pow_le_pow_right (by have := hp.1; omega) hge
      omega
  have hmin : min s (padicVal p hp.1 (n + 1)) = padicVal p hp.1 (n + 1) := by omega
  rw [hmin]

/-- Theorem 13 (Pillar 4 — Repaired Proposition 1): Exact Prime Legendre p-adic Valuation!
    For EVERY prime `p`, EVERY `R : Nat`, and EVERY depth `s : Nat` with `R < p^s`:
    `padicVal p (fact R) = legendreSum p s R`, i.e., `p^(legendreSum p s R) ∣ R!` and
    `¬ (p^(legendreSum p s R + 1) ∣ R!)`. -/
theorem legendre_prime_factorial_exact {p : Nat} (hp : IsPrime p) (s R : Nat) (hs : R < p ^ s) :
    padicVal p hp.1 (fact R) = legendreSum p s R ∧
    p ^ (legendreSum p s R) ∣ fact R ∧
    ¬ (p ^ (legendreSum p s R + 1) ∣ fact R) := by
  have heq : padicVal p hp.1 (fact R) = legendreSum p s R := by
    induction R with
    | zero =>
      have h0 : ∀ k, legendreSum p k 0 = 0 := by
        intro k
        induction k with
        | zero => rfl
        | succ k ihk => simp [legendreSum, ihk]
      have hv1 : padicVal p hp.1 1 = 0 := by
        unfold padicVal
        have hne : (1 : Nat) ≠ 0 := by omega
        have hmod : 1 % p ≠ 0 := by have := hp.1; rw [Nat.mod_eq_of_lt (by omega)]; omega
        simp [hne, hmod]
      rw [h0 s]; exact hv1
    | succ R ih =>
      simp only [fact]
      rw [padicVal_mul hp (R + 1) (fact R) (Nat.succ_pos R) (fact_pos R),
          ih (by omega), legendreSum_step hp s R hs, Nat.add_comm]
  have ⟨hd1, hd2⟩ := padicVal_dvd_self p hp.1 (fact R) (fact_pos R)
  rw [heq] at hd1 hd2
  exact ⟨heq, hd1, hd2⟩

/-- Vertex degree in `SimpleGraph n`. -/
def vertexDeg {n : Nat} (G : SimpleGraph n) (u : Fin n) : Nat :=
  ((List.finRange n).filter (fun v => G.adj u v)).length

/-- Theorem 14 (Pillar 4 — Repaired C14 on real `SimpleGraph n`):
    Exact Handshaking Lemma `∑_v deg_G(v) = 2 * |E(G)|` and high-degree excess bound
    over `H_{≥ Δ} = {v : deg_G(v) ≥ Δ}`: `∑_{v ∈ H_{≥ Δ}} deg_G(v) + (Δ - 1) * n ≥ 2 * |E(G)|`! -/
theorem handshaking_and_high_degree_excess {n : Nat} (G : SimpleGraph n) (Δ : Nat) (hΔ : 1 ≤ Δ) :
    ((List.finRange n).map (vertexDeg G)).sum = 2 * graphEdgeCount G ∧
    2 * graphEdgeCount G ≤
      (((List.finRange n).filter (fun u => decide (Δ ≤ vertexDeg G u))).map (vertexDeg G)).sum +
      (Δ - 1) * n := by
  have hhand : ((List.finRange n).map (vertexDeg G)).sum = 2 * graphEdgeCount G := by
    -- Split each vertex's neighbors into `v > u` and `v < u`!
    have hsplit_u : ∀ u : Fin n,
        vertexDeg G u =
        ((List.finRange n).filter (fun v => decide (u.val < v.val) && G.adj u v)).length +
        ((List.finRange n).filter (fun v => decide (v.val < u.val) && G.adj u v)).length := by
      intro u
      unfold vertexDeg
      have haux : ∀ (L : List (Fin n)),
          (L.filter (fun v => G.adj u v)).length =
          (L.filter (fun v => decide (u.val < v.val) && G.adj u v)).length +
          (L.filter (fun v => decide (v.val < u.val) && G.adj u v)).length := by
        intro L
        induction L with
        | nil => rfl
        | cons v vs ih =>
          simp only [List.filter_cons]
          cases hadj : G.adj u v with
          | false => simp [ih]
          | true =>
            have hne : u ≠ v := fun h => by subst h; rw [G.loopless] at hadj; cases hadj
            by_cases hlt : u.val < v.val
            · have hnot : ¬ (v.val < u.val) := by omega
              simp [hlt, hnot, ih]; omega
            · have hgt : v.val < u.val := by
                have : u.val ≠ v.val := fun hv => hne (Fin.ext hv); omega
              simp [hlt, hgt, ih]; omega
      exact haux (List.finRange n)
    -- Sum of `u < v` counts = graphEdgeCount G; sum of `v < u` counts = graphEdgeCount G by swap + symm!
    have hsum_add : ∀ {α : Type} (L : List α) (f g : α → Nat),
        (L.map (fun x => f x + g x)).sum = (L.map f).sum + (L.map g).sum := by
      intro α L f g
      induction L with
      | nil => simp
      | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega
    have h1 : ((List.finRange n).map (vertexDeg G)).sum =
        ((List.finRange n).map (fun u => ((List.finRange n).filter (fun v => decide (u.val < v.val) && G.adj u v)).length)).sum +
        ((List.finRange n).map (fun u => ((List.finRange n).filter (fun v => decide (v.val < u.val) && G.adj u v)).length)).sum := by
      rw [← hsum_add]
      congr 1; apply List.map_congr_left; intro u _; exact hsplit_u u
    have hupper : ((List.finRange n).map (fun u => ((List.finRange n).filter (fun v => decide (u.val < v.val) && G.adj u v)).length)).sum =
        graphEdgeCount G := by
      unfold graphEdgeCount graphEdgeList allPairs
      rw [List.filter_flatMap, List.length_flatMap]
      congr 1; apply List.map_congr_left; intro u _
      clear h1 hsplit_u
      induction (List.finRange n) with
      | nil => rfl
      | cons v vs ih =>
        simp only [List.filterMap_cons, List.filter_cons]
        by_cases hlt : u.val < v.val
        · simp only [hlt, decide_true, Bool.true_and, ↓reduceIte, List.filter_cons]
          cases G.adj u v <;> simp [ih]
        · simp only [hlt, decide_false, Bool.false_and, Bool.false_eq_true, ↓reduceIte]; exact ih
    have hlower : ((List.finRange n).map (fun u => ((List.finRange n).filter (fun v => decide (v.val < u.val) && G.adj u v)).length)).sum =
        graphEdgeCount G := by
      rw [← hupper]
      -- Swap double sum and use G.symm!
      have hswap1 : ((List.finRange n).map (fun u => ((List.finRange n).filter (fun v => decide (v.val < u.val) && G.adj u v)).length)).sum =
          ((List.finRange n).map (fun u => ((List.finRange n).map (fun v => if decide (v.val < u.val) && G.adj u v then 1 else 0)).sum)).sum := by
        congr 1; apply List.map_congr_left; intro u _; exact filter_length_eq_sum_indicator _ _
      have hswap2 : ((List.finRange n).map (fun u => ((List.finRange n).filter (fun v => decide (u.val < v.val) && G.adj u v)).length)).sum =
          ((List.finRange n).map (fun u => ((List.finRange n).map (fun v => if decide (u.val < v.val) && G.adj u v then 1 else 0)).sum)).sum := by
        congr 1; apply List.map_congr_left; intro u _; exact filter_length_eq_sum_indicator _ _
      rw [hswap1, hswap2, sum_map_double]
      congr 1; apply List.map_congr_left; intro v _
      congr 1; apply List.map_congr_left; intro u _
      rw [G.symm u v]
    rw [h1, hupper, hlower]; omega
  refine ⟨hhand, ?_⟩
  rw [← hhand]
  -- Split vertex sum into deg ≥ Δ and deg < Δ (each vertex with deg < Δ contributes ≤ Δ - 1)!
  have haux : ∀ (L : List (Fin n)),
      (L.map (vertexDeg G)).sum ≤
      ((L.filter (fun u => decide (Δ ≤ vertexDeg G u))).map (vertexDeg G)).sum +
      (Δ - 1) * L.length := by
    intro L
    induction L with
    | nil => simp
    | cons u us ih =>
      simp only [List.map_cons, List.sum_cons, List.filter_cons, List.length_cons]
      by_cases h : Δ ≤ vertexDeg G u
      · simp only [h, decide_true, ↓reduceIte, List.map_cons, List.sum_cons]
        rw [Nat.mul_succ]; omega
      · simp only [h, decide_false, Bool.false_eq_true, ↓reduceIte]
        rw [Nat.mul_succ]; omega
  have hfin := haux (List.finRange n)
  rw [List.length_finRange] at hfin
  exact hfin

/-- Theorem 15 (Pillar 4 — Repaired Table 1 #18): Exact Scaled-Integer Density Closure!
    Avoids v1's vacuous Nat floor division `m / 10^34 = 0` by using exact cross-multiplied
    integer budgets `B * S1 < m`, `B * E3 < m`, `B * W < m`: for ANY scale `B ≥ 3`
    (including both `B = 10^34` and `B = 10^59`) and ANY `m ≥ 1`, `B * (S1 + E3 + W) < 3 * m ≤ B * m`,
    hence `S1 + E3 + W < m` strictly! -/
theorem scaled_density_contradiction_closure (B m S1 E3 W : Nat)
    (hB : 3 ≤ B) (_hm : 1 ≤ m)
    (h1 : B * S1 < m) (h2 : B * E3 < m) (h3 : B * W < m) :
    B * (S1 + E3 + W) < 3 * m ∧ S1 + E3 + W < m := by
  have hsum : B * (S1 + E3 + W) < 3 * m := by
    rw [Nat.mul_add, Nat.mul_add]; omega
  have hBm : 3 * m ≤ B * m := Nat.mul_le_mul_right m hB
  have hlt : B * (S1 + E3 + W) < B * m := by omega
  have hstrict : S1 + E3 + W < m := by
    by_cases hc : S1 + E3 + W < m
    · exact hc
    · have hge : B * m ≤ B * (S1 + E3 + W) := Nat.mul_le_mul_left B (by omega)
      omega
  exact ⟨hsum, hstrict⟩

/-- Concrete `K_{1,3}` star graph on `Fin 4` (edges `{0,1}, {0,2}, {0,3}`). -/
def graphK13 : SimpleGraph 4 where
  adj := fun u v => (u.val == 0 && v.val != 0) || (v.val == 0 && u.val != 0)
  symm := fun u v => by
    cases (u.val == 0) <;> cases (v.val == 0) <;> cases (u.val != 0) <;> cases (v.val != 0) <;> rfl
  loopless := fun u => by
    cases hu : u.val with
    | zero => rfl
    | succ _ => rfl

/-- Concrete `K_3 ⊔ K_1` triangle + isolated vertex `3` on `Fin 4` (edges `{0,1}, {0,2}, {1,2}`). -/
def graphK3Iso : SimpleGraph 4 where
  adj := fun u v => decide (u ≠ v) && decide (u.val < 3) && decide (v.val < 3)
  symm := fun u v => by
    by_cases h : u = v
    · subst h; rfl
    · have h1 : decide (u ≠ v) = true := decide_eq_true h
      have h2 : decide (v ≠ u) = true := decide_eq_true (Ne.symm h)
      rw [h1, h2, Bool.true_and, Bool.true_and]
      exact Bool.and_comm _ _
  loopless := fun u => by simp

/-- Helper: transposition permutation on `Fin 4`. -/
def swapPerm4 (a b : Fin 4) : Perm 4 where
  fwd := fun i => if i = a then b else if i = b then a else i
  inv := fun i => if i = a then b else if i = b then a else i
  left_inv := fun i => by
    by_cases ha : i = a
    · subst ha
      by_cases hab : i = b
      · subst hab; simp
      · have hba : b ≠ i := Ne.symm hab
        simp [hba]
    · by_cases hb : i = b
      · subst hb; simp [ha]
      · simp [ha, hb]
  right_inv := fun i => by
    by_cases ha : i = a
    · subst ha
      by_cases hab : i = b
      · subst hab; simp
      · have hba : b ≠ i := Ne.symm hab
        simp [hba]
    · by_cases hb : i = b
      · subst hb; simp [ha]
      · simp [ha, hb]

/-- Theorem 20 (Sharpness of Lovász's Threshold at `n = 4, m = 3`):
    `K_{1,3}` and `K_3 ⊔ K_1` satisfy `4 * |E(G)| = n * (n - 1)` (`12 = 12`) and have
    isomorphic edge-decks (`EdgeDeckIso graphK13 graphK3Iso`), yet are NOT isomorphic
    (`∀ π : Perm 4, IsGraphIso graphK13 graphK3Iso π = false`)! -/
theorem lovasz_threshold_sharp_n4_m3 :
    4 * graphEdgeCount graphK13 = 4 * (4 - 1) ∧
    EdgeDeckIso graphK13 graphK3Iso ∧
    (∀ π : Perm 4, IsGraphIso graphK13 graphK3Iso π = false) := by
  have heK13 : graphEdgeList graphK13 = [(⟨0, by omega⟩, ⟨1, by omega⟩),
      (⟨0, by omega⟩, ⟨2, by omega⟩), (⟨0, by omega⟩, ⟨3, by omega⟩)] := rfl
  have heK3 : graphEdgeList graphK3Iso = [(⟨0, by omega⟩, ⟨1, by omega⟩),
      (⟨0, by omega⟩, ⟨2, by omega⟩), (⟨1, by omega⟩, ⟨2, by omega⟩)] := rfl
  have hl1 : (graphEdgeList graphK13).length = 3 := by rw [heK13]; rfl
  have hl2 : (graphEdgeList graphK3Iso).length = 3 := by rw [heK3]; rfl
  refine ⟨by unfold graphEdgeCount; rw [hl1], ?_, ?_⟩
  · -- Construct explicit EdgeDeckIso with identity bijection `bij = id` on `Fin 3`!
    have hlen : (graphEdgeList graphK13).length = (graphEdgeList graphK3Iso).length := by omega
    refine ⟨hlen, fun i => ⟨i.val, by have := i.isLt; omega⟩, fun j => ⟨j.val, by have := j.isLt; omega⟩,
      fun i => Fin.ext rfl, fun j => Fin.ext rfl, ?_⟩
    intro i
    have hi : i.val < 3 := by have := i.isLt; omega
    have h0 : i.val = 0 ∨ i.val = 1 ∨ i.val = 2 := by omega
    rcases h0 with hv | hv | hv
    · refine ⟨Perm.comp (swapPerm4 ⟨0, by omega⟩ ⟨2, by omega⟩) (swapPerm4 ⟨1, by omega⟩ ⟨3, by omega⟩), ?_⟩
      have heG : (graphEdgeList graphK13).get i = (⟨0, by omega⟩, ⟨1, by omega⟩) := by
        simp only [List.get_eq_getElem, heK13, hv]; rfl
      have heH : (graphEdgeList graphK3Iso).get ⟨i.val, by have := i.isLt; omega⟩ = (⟨0, by omega⟩, ⟨1, by omega⟩) := by
        simp only [List.get_eq_getElem, heK3, hv]; rfl
      rw [heG, heH]; rfl
    · refine ⟨Perm.comp (swapPerm4 ⟨0, by omega⟩ ⟨1, by omega⟩) (swapPerm4 ⟨2, by omega⟩ ⟨3, by omega⟩), ?_⟩
      have heG : (graphEdgeList graphK13).get i = (⟨0, by omega⟩, ⟨2, by omega⟩) := by
        simp only [List.get_eq_getElem, heK13, hv]; rfl
      have heH : (graphEdgeList graphK3Iso).get ⟨i.val, by have := i.isLt; omega⟩ = (⟨0, by omega⟩, ⟨2, by omega⟩) := by
        simp only [List.get_eq_getElem, heK3, hv]; rfl
      rw [heG, heH]; rfl
    · refine ⟨Perm.id 4, ?_⟩
      have heG : (graphEdgeList graphK13).get i = (⟨0, by omega⟩, ⟨3, by omega⟩) := by
        simp only [List.get_eq_getElem, heK13, hv]; rfl
      have heH : (graphEdgeList graphK3Iso).get ⟨i.val, by have := i.isLt; omega⟩ = (⟨1, by omega⟩, ⟨2, by omega⟩) := by
        simp only [List.get_eq_getElem, heK3, hv]; rfl
      rw [heG, heH]; rfl
  · -- No permutation π : Perm 4 can map vertex 0 (adjacent to 1, 2, 3 in K_{1,3}) into K_3 ⊔ K_1!
    intro π
    cases h : IsGraphIso graphK13 graphK3Iso π with
    | false => rfl
    | true =>
      have hiso := (isGraphIso_iff graphK13 graphK3Iso π).mp h
      have ha1 : graphK3Iso.adj (π.fwd ⟨0, by omega⟩) (π.fwd ⟨1, by omega⟩) = true := by
        rw [← hiso ⟨0, by omega⟩ ⟨1, by omega⟩]; rfl
      have ha2 : graphK3Iso.adj (π.fwd ⟨0, by omega⟩) (π.fwd ⟨2, by omega⟩) = true := by
        rw [← hiso ⟨0, by omega⟩ ⟨2, by omega⟩]; rfl
      have ha3 : graphK3Iso.adj (π.fwd ⟨0, by omega⟩) (π.fwd ⟨3, by omega⟩) = true := by
        rw [← hiso ⟨0, by omega⟩ ⟨3, by omega⟩]; rfl
      simp only [graphK3Iso, Bool.and_eq_true, decide_eq_true_eq] at ha1 ha2 ha3
      have h0_lt : (π.fwd ⟨0, by omega⟩).val < 3 := ha1.1.2
      have h1_lt : (π.fwd ⟨1, by omega⟩).val < 3 := ha1.2
      have h2_lt : (π.fwd ⟨2, by omega⟩).val < 3 := ha2.2
      have h3_lt : (π.fwd ⟨3, by omega⟩).val < 3 := ha3.2
      let x : Fin 4 := π.inv ⟨3, by omega⟩
      have hx : (π.fwd x).val = 3 := by
        have : π.fwd x = ⟨3, by omega⟩ := π.right_inv ⟨3, by omega⟩
        rw [this]
      have hx_cases : x = ⟨0, by omega⟩ ∨ x = ⟨1, by omega⟩ ∨ x = ⟨2, by omega⟩ ∨ x = ⟨3, by omega⟩ := by
        have := x.isLt
        have : x.val = 0 ∨ x.val = 1 ∨ x.val = 2 ∨ x.val = 3 := by omega
        rcases this with hv | hv | hv | hv
        · exact Or.inl (Fin.ext hv)
        · exact Or.inr (Or.inl (Fin.ext hv))
        · exact Or.inr (Or.inr (Or.inl (Fin.ext hv)))
        · exact Or.inr (Or.inr (Or.inr (Fin.ext hv)))
      rcases hx_cases with hx0 | hx1 | hx2 | hx3
      · rw [hx0] at hx; omega
      · rw [hx1] at hx; omega
      · rw [hx2] at hx; omega
      · rw [hx3] at hx; omega

end EdgeReconV2
