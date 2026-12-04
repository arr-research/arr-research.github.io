/-!
# End-to-End Lean 4.36.0 Mechanization of Optimal CNOT Synthesis Hardness on Linear Oracles
## Major Revision (v2) of ARR-2026-01XK18W7DJ8AJAWH

Standalone, zero-dependency Lean 4.36.0 formalization (zero Mathlib imports,
`-DwarningAsError=true`, zero `sorry`, zero `native_decide`, zero custom axioms).

Formalizes all four pillars of Pavlogiannis's NP-completeness reduction for optimal
CNOT synthesis on involutive linear oracles `B_G ∈ GL(n + 1 + m, 2)` and Boyar–Matthews–Peralta's
exact XOR gate-elimination lower bound:
1. Real finite simple graphs, vertex covers, and Lemma 2 reduction `H ↦ G(H) = H₁ ⊔ H₂ ⊔ K_{2n}`
   (exact `τ(G(H)) = 2 τ(H) + 2n` even via clique-cover dominance, plus explicit Hamiltonian path
   in `G(H)[S]` with `t = 2|C|` explicitly defined).
2. Real `𝔽₂^d` state vectors, CNOT/SWAP/clean-ancilla circuits, universal `B_G^2 = I_{n+1+m}`,
   zero-cost free-SWAP elimination via wire-relabeling permutations, and constructive
   free-SWAP + clean-ancilla translation into irreversible XOR circuits (`D_XOR ≤ D_CNOT^{SWAP,anc}`).
3. Exact gate-deletion/rewiring kernel and universal `B_G → F_G` XOR lower-bound lift
   (`D_XOR(B_G) ≥ m + D_XOR(F_G)`).
4. Complete Boyar–Matthews–Peralta / Lemma 3 localized gate-elimination theorem
   (`D_XOR(F_G) = m + τ(G)` for every simple graph `G` and every XOR circuit `C`),
   executable Lemma 4 Hamiltonian-path CNOT synthesis (`D_CNOT(B_G) ≤ 2m + k + 1` with exact
   wire-by-wire semantic proof), and end-to-end Theorem 5 parity-rounding reduction equivalence.
-/

namespace CnotHardnessV2

/-! ============================================================================
    SECTION 0: Auxiliary Finite Counting & List Utilities
    ============================================================================ -/

/-- Count elements in `0, ..., k - 1` satisfying predicate `p`. -/
def countNat (p : Nat → Bool) : Nat → Nat
  | 0 => 0
  | k + 1 => countNat p k + if p k then 1 else 0

theorem countNat_le (p : Nat → Bool) : ∀ k, countNat p k ≤ k
  | 0 => Nat.le_refl 0
  | k + 1 => by
    simp only [countNat]
    have ih := countNat_le p k
    cases p k <;> simp <;> omega

theorem countNat_congr {p q : Nat → Bool} :
    ∀ k, (∀ i, i < k → p i = q i) → countNat p k = countNat q k
  | 0, _ => rfl
  | k + 1, h => by
    simp only [countNat]
    have h1 : countNat p k = countNat q k :=
      countNat_congr k (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 : p k = q k := h k (Nat.lt_succ_self k)
    rw [h1, h2]

theorem countNat_add (p : Nat → Bool) (a : Nat) :
    ∀ b, countNat p (a + b) = countNat p a + countNat (fun i => p (a + i)) b
  | 0 => by simp [countNat]
  | b + 1 => by
    have heq : a + (b + 1) = (a + b) + 1 := by omega
    rw [heq]
    simp only [countNat]
    rw [countNat_add p a b]
    omega

theorem countNat_const_true : ∀ k, countNat (fun _ => true) k = k
  | 0 => rfl
  | k + 1 => by
    simp only [countNat, ite_true]
    have ih := countNat_const_true k
    omega

theorem countNat_all_except_one (p : Nat → Bool) (u0 : Nat) :
    ∀ k, (∀ i, i < k → i ≠ u0 → p i = true) → k - 1 ≤ countNat p k
  | 0, _ => by simp [countNat]
  | k + 1, h => by
    simp only [countNat]
    by_cases hku : k = u0
    · subst hku
      have hall : ∀ i, i < k → p i = true := fun i hi =>
        h i (Nat.lt_succ_of_lt hi) (Nat.ne_of_lt hi)
      have hcnt : countNat p k = k := by
        rw [countNat_congr k (q := fun _ => true) hall, countNat_const_true]
      cases p k <;> simp <;> omega
    · have hpk : p k = true := h k (Nat.lt_succ_self k) hku
      have ih := countNat_all_except_one p u0 k (fun i hi hne =>
        h i (Nat.lt_succ_of_lt hi) hne)
      rw [hpk]
      simp only [ite_true]
      by_cases hk0 : k = 0
      · subst hk0; simp [countNat]
      · omega

theorem countNat_mono {p q : Nat → Bool} :
    ∀ k, (∀ i, i < k → p i = true → q i = true) → countNat p k ≤ countNat q k
  | 0, _ => Nat.le_refl 0
  | k + 1, h => by
    simp only [countNat]
    have ih := countNat_mono k (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have hk := h k (Nat.lt_succ_self k)
    cases hp : p k <;> cases hq : q k <;> simp_all <;> omega

/-- Cardinality of a Boolean subset of `Fin n`. -/
def cardFin {n : Nat} (S : Fin n → Bool) : Nat :=
  countNat (fun i => if h : i < n then S ⟨i, h⟩ else false) n

theorem cardFin_le {n : Nat} (S : Fin n → Bool) : cardFin S ≤ n :=
  countNat_le _ n

theorem cardFin_all_except_one {n : Nat} (S : Fin n → Bool) (u0 : Fin n)
    (hall : ∀ v : Fin n, v ≠ u0 → S v = true) :
    n - 1 ≤ cardFin S := by
  unfold cardFin
  apply countNat_all_except_one _ u0.val n
  intro i hi hne
  simp only [hi, ↓reduceDIte]
  apply hall ⟨i, hi⟩
  intro heq
  apply hne
  exact congrArg Fin.val heq

/-- Construct the list of indices in `0..k-1` where `p` is true. -/
def filterNat (p : Nat → Bool) : Nat → List Nat
  | 0 => []
  | k + 1 => filterNat p k ++ if p k then [k] else []

theorem length_filterNat (p : Nat → Bool) :
    ∀ k, (filterNat p k).length = countNat p k
  | 0 => rfl
  | k + 1 => by
    simp only [filterNat, countNat, List.length_append]
    rw [length_filterNat p k]
    cases p k <;> simp

theorem mem_filterNat (p : Nat → Bool) :
    ∀ k x, x ∈ filterNat p k ↔ x < k ∧ p x = true
  | 0, x => by simp [filterNat]
  | k + 1, x => by
    simp only [filterNat, List.mem_append]
    rw [mem_filterNat p k x]
    cases hpk : p k
    · simp only [Bool.false_eq_true, ↓reduceIte, List.not_mem_nil, or_false]
      constructor
      · intro ⟨hx, hpx⟩; exact ⟨Nat.lt_succ_of_lt hx, hpx⟩
      · intro ⟨hx, hpx⟩
        have hne : x ≠ k := by intro heq; subst heq; rw [hpk] at hpx; cases hpx
        exact ⟨by omega, hpx⟩
    · simp only [↓reduceIte, List.mem_singleton]
      constructor
      · intro h
        cases h with
        | inl h1 => exact ⟨Nat.lt_succ_of_lt h1.1, h1.2⟩
        | inr h2 => subst h2; exact ⟨Nat.lt_succ_self x, hpk⟩
      · intro ⟨hx, hpx⟩
        by_cases heq : x = k
        · exact Or.inr heq
        · exact Or.inl ⟨by omega, hpx⟩

theorem nodup_filterNat (p : Nat → Bool) :
    ∀ k, (filterNat p k).Nodup
  | 0 => List.nodup_nil
  | k + 1 => by
    simp only [filterNat]
    have ih := nodup_filterNat p k
    cases hpk : p k
    · simp only [Bool.false_eq_true, ↓reduceIte, List.append_nil]; exact ih
    · simp only [↓reduceIte]
      rw [List.nodup_append]
      refine ⟨ih, List.nodup_cons.mpr ⟨List.not_mem_nil, List.nodup_nil⟩, ?_⟩
      intro a ha b hb heq
      simp only [List.mem_singleton] at hb
      subst hb; subst heq
      have hlt := ((mem_filterNat p a a).mp ha).1
      omega

/-- Interleave two lists: `[a₀, b₀, a₁, b₁, ...]` followed by remaining tail of `bs`. -/
def interleave {α : Type} : List α → List α → List α
  | [], bs => bs
  | a :: as, b :: bs => a :: b :: interleave as bs
  | a :: as, [] => a :: as

theorem interleave_length {α : Type} :
    ∀ (as bs : List α), (interleave as bs).length = as.length + bs.length
  | [], bs => by simp [interleave]
  | a :: as, [] => by simp [interleave]
  | a :: as, b :: bs => by
    simp only [interleave, List.length_cons]
    rw [interleave_length as bs]
    omega

theorem mem_interleave {α : Type} :
    ∀ (as bs : List α) (x : α), x ∈ interleave as bs ↔ x ∈ as ∨ x ∈ bs
  | [], bs, x => by simp [interleave]
  | a :: as, [], x => by simp [interleave]
  | a :: as, b :: bs, x => by
    simp only [interleave, List.mem_cons]
    rw [mem_interleave as bs x]
    constructor
    · intro h
      rcases h with rfl | rfl | ha | hb
      · exact Or.inl (Or.inl rfl)
      · exact Or.inr (Or.inl rfl)
      · exact Or.inl (Or.inr ha)
      · exact Or.inr (Or.inr hb)
    · intro h
      rcases h with (rfl | ha) | (rfl | hb)
      · exact Or.inl rfl
      · exact Or.inr (Or.inr (Or.inl ha))
      · exact Or.inr (Or.inl rfl)
      · exact Or.inr (Or.inr (Or.inr hb))

theorem nodup_interleave {α : Type} :
    ∀ (as bs : List α), as.Nodup → bs.Nodup →
      (∀ x, x ∈ as → x ∉ bs) → (interleave as bs).Nodup
  | [], bs, _, hbs, _ => hbs
  | a :: as, [], has, _, _ => has
  | a :: as, b :: bs, has, hbs, hdisj => by
    simp only [interleave]
    have ⟨ha_not, has'⟩ := List.nodup_cons.mp has
    have ⟨hb_not, hbs'⟩ := List.nodup_cons.mp hbs
    have hne : a ≠ b := fun heq => hdisj a (List.mem_cons_self ..) (by rw [heq]; exact List.mem_cons_self ..)
    have ih := nodup_interleave as bs has' hbs' (fun x hx hxb =>
      hdisj x (List.mem_cons_of_mem a hx) (List.mem_cons_of_mem b hxb))
    rw [List.nodup_cons]
    refine ⟨?_, ?_⟩
    · intro hmem
      simp only [List.mem_cons] at hmem
      cases hmem with
      | inl h => exact hne h
      | inr h =>
        rw [mem_interleave] at h
        cases h with
        | inl h1 => exact ha_not h1
        | inr h2 => exact hdisj a (List.mem_cons_self ..) (List.mem_cons_of_mem b h2)
    · rw [List.nodup_cons]
      refine ⟨?_, ih⟩
      intro hmem
      rw [mem_interleave] at hmem
      cases hmem with
      | inl h1 => exact hdisj b (List.mem_cons_of_mem a h1) (List.mem_cons_self ..)
      | inr h2 => exact hb_not h2

/-! ============================================================================
    SECTION 1: Real Finite Simple Graphs, Vertex Covers, and Lemma 2 Reduction
    ============================================================================ -/

/-- A finite simple undirected graph on vertex set `Fin n`. -/
structure SimpleGraph (n : Nat) where
  adj : Fin n → Fin n → Bool
  symm : ∀ u v : Fin n, adj u v = adj v u
  loopless : ∀ u : Fin n, adj u u = false

/-- `S` is a vertex cover of `G`: every edge has at least one endpoint in `S`. -/
def IsVertexCover {n : Nat} (G : SimpleGraph n) (S : Fin n → Bool) : Prop :=
  ∀ u v : Fin n, G.adj u v = true → S u = true ∨ S v = true

/-- `S` is a minimum vertex cover of `G` of cardinality `k`. -/
def IsMinVertexCover {n : Nat} (G : SimpleGraph n) (S : Fin n → Bool) (k : Nat) : Prop :=
  IsVertexCover G S ∧ cardFin S = k ∧ ∀ T : Fin n → Bool, IsVertexCover G T → k ≤ cardFin T

/-- Theorem 1.1: Every simple graph on `n ≥ 1` vertices has a vertex cover of size `≤ n - 1`. -/
theorem min_vertex_cover_le_pred {n : Nat} (H : SimpleGraph n) (hn : 1 ≤ n) :
    ∃ S : Fin n → Bool, IsVertexCover H S ∧ cardFin S = n - 1 := by
  let S : Fin n → Bool := fun u => decide (u.val ≠ 0)
  refine ⟨S, ?_, ?_⟩
  · intro u v huv
    by_cases hu : u.val = 0
    · by_cases hv : v.val = 0
      · have heq : u = v := Fin.ext (by omega)
        rw [heq, H.loopless] at huv
        cases huv
      · exact Or.inr (by simp [S, hv])
    · exact Or.inl (by simp [S, hu])
  · unfold cardFin
    have hsplit : countNat (fun i => if h : i < n then S ⟨i, h⟩ else false) n =
        countNat (fun i => if h : i < n then S ⟨i, h⟩ else false) (1 + (n - 1)) := by
      congr 1; omega
    rw [hsplit, countNat_add]
    have h0 : countNat (fun i => if h : i < n then S ⟨i, h⟩ else false) 1 = 0 := by
      simp [countNat, S]
    have h1 : countNat (fun i => if h : 1 + i < n then S ⟨1 + i, h⟩ else false) (n - 1) = n - 1 := by
      have hcongr : ∀ i, i < n - 1 →
          (if h : 1 + i < n then S ⟨1 + i, h⟩ else false) = true := by
        intro i hi
        have hlt : 1 + i < n := by omega
        simp [S, hlt]
      rw [countNat_congr (n - 1) hcongr, countNat_const_true]
    omega

/-- Lemma 2 graph construction `G(H) = H₁ ⊔ H₂ ⊔ K_{2n}` on `4n` vertices:
    - `[0, n)`: first copy `H₁` of `H`,
    - `[n, 2n)`: second copy `H₂` of `H`,
    - `[2n, 4n)`: clique `K_{2n}` fully connected to every vertex in `H₁ ∪ H₂`. -/
def lemma2Adj {n : Nat} (H : SimpleGraph n) (u v : Fin (4 * n)) : Bool :=
  if hu1 : u.val < n then
    if hv1 : v.val < n then H.adj ⟨u.val, hu1⟩ ⟨v.val, hv1⟩
    else if v.val < 2 * n then false
    else true
  else if hu2 : u.val < 2 * n then
    if v.val < n then false
    else if hv2 : v.val < 2 * n then
      H.adj ⟨u.val - n, by omega⟩ ⟨v.val - n, by omega⟩
    else true
  else
    if v.val < 2 * n then true
    else decide (u.val ≠ v.val)

def lemma2Graph {n : Nat} (H : SimpleGraph n) : SimpleGraph (4 * n) where
  adj := lemma2Adj H
  symm := by
    intro u v
    unfold lemma2Adj
    by_cases hu1 : u.val < n <;> by_cases hv1 : v.val < n
    · simp only [hu1, hv1, ↓reduceDIte]; exact H.symm _ _
    · have hu2 : u.val < 2 * n := by omega
      by_cases hv2 : v.val < 2 * n <;> simp [hu1, hu2, hv1, hv2]
    · have hv2 : v.val < 2 * n := by omega
      by_cases hu2 : u.val < 2 * n <;> simp [hu1, hu2, hv1, hv2]
    · by_cases hu2 : u.val < 2 * n <;> by_cases hv2 : v.val < 2 * n
      · simp only [hu1, hv1, hu2, hv2, ↓reduceDIte, ↓reduceIte]; exact H.symm _ _
      · simp [hu1, hv1, hu2, hv2]
      · simp [hu1, hv1, hu2, hv2]
      · simp only [hu1, hv1, hu2, hv2, ↓reduceDIte, ↓reduceIte]
        by_cases h : u.val = v.val <;> simp [h, Ne.symm]
  loopless := by
    intro u
    unfold lemma2Adj
    by_cases hu1 : u.val < n
    · simp only [hu1, ↓reduceDIte]; exact H.loopless _
    · by_cases hu2 : u.val < 2 * n
      · simp only [hu1, hu2, ↓reduceDIte, ↓reduceIte]; exact H.loopless _
      · simp [hu1, hu2]

/-- Lifted cover `liftCover C` on `G(H)`: `C` on `H₁`, `C` on `H₂`, all of `K_{2n}`. -/
def liftCover {n : Nat} (C : Fin n → Bool) (u : Fin (4 * n)) : Bool :=
  if hu1 : u.val < n then C ⟨u.val, hu1⟩
  else if hu2 : u.val < 2 * n then C ⟨u.val - n, by omega⟩
  else true

theorem cardFin_split_4n {n : Nat} (T : Fin (4 * n) → Bool) :
    cardFin T =
      cardFin (fun u : Fin n => T ⟨u.val, by omega⟩) +
      cardFin (fun u : Fin n => T ⟨n + u.val, by omega⟩) +
      countNat (fun i => if h : 2 * n + i < 4 * n then T ⟨2 * n + i, h⟩ else false) (2 * n) := by
  unfold cardFin
  have h4 : countNat (fun i => if h : i < 4 * n then T ⟨i, h⟩ else false) (4 * n) =
      countNat (fun i => if h : i < 4 * n then T ⟨i, h⟩ else false) ((n + n) + 2 * n) := by
    congr 1; omega
  rw [h4, countNat_add, countNat_add]
  have hc1 : countNat (fun i => if h : i < 4 * n then T ⟨i, h⟩ else false) n =
      countNat (fun i => if h : i < n then T ⟨i, by omega⟩ else false) n := by
    apply countNat_congr
    intro i hi
    have h4i : i < 4 * n := by omega
    simp [hi, h4i]
  have hc2 : countNat (fun i => if h : n + i < 4 * n then T ⟨n + i, h⟩ else false) n =
      countNat (fun i => if h : i < n then T ⟨n + i, by omega⟩ else false) n := by
    apply countNat_congr
    intro i hi
    have h4i : n + i < 4 * n := by omega
    simp [hi, h4i]
  have hc3 : countNat (fun i => if h : n + n + i < 4 * n then T ⟨n + n + i, h⟩ else false) (2 * n) =
      countNat (fun i => if h : 2 * n + i < 4 * n then T ⟨2 * n + i, h⟩ else false) (2 * n) := by
    apply countNat_congr
    intro i hi
    have h1 : n + n + i = 2 * n + i := by omega
    simp only [h1]
  rw [hc1, hc2, hc3]

/-- Theorem 1.2: `liftCover C` is a valid vertex cover of `G(H)` of exact even size `2|C| + 2n`. -/
theorem lemma2_cover_lift_valid_and_even {n : Nat} (H : SimpleGraph n)
    (C : Fin n → Bool) (hC : IsVertexCover H C) :
    IsVertexCover (lemma2Graph H) (liftCover C) ∧
    cardFin (liftCover C) = 2 * cardFin C + 2 * n := by
  constructor
  · intro u v huv
    change lemma2Adj H u v = true at huv
    unfold lemma2Adj at huv
    unfold liftCover
    by_cases hu1 : u.val < n
    · by_cases hv1 : v.val < n
      · simp only [hu1, hv1, ↓reduceDIte] at huv ⊢
        exact hC ⟨u.val, hu1⟩ ⟨v.val, hv1⟩ huv
      · by_cases hv2 : v.val < 2 * n
        · simp [hu1, hv1, hv2] at huv
        · right; simp [hv1, hv2]
    · by_cases hu2 : u.val < 2 * n
      · by_cases hv1 : v.val < n
        · simp [hu1, hu2, hv1] at huv
        · by_cases hv2 : v.val < 2 * n
          · simp only [hu1, hu2, hv1, hv2, ↓reduceDIte, ↓reduceIte] at huv ⊢
            exact hC ⟨u.val - n, by omega⟩ ⟨v.val - n, by omega⟩ huv
          · right; simp [hv1, hv2]
      · left; simp [hu1, hu2]
  · rw [cardFin_split_4n]
    have h1 : cardFin (fun u : Fin n => liftCover C ⟨u.val, by omega⟩) = cardFin C := by
      unfold cardFin
      apply countNat_congr
      intro i hi
      simp [liftCover, hi]
    have h2 : cardFin (fun u : Fin n => liftCover C ⟨n + u.val, by omega⟩) = cardFin C := by
      unfold cardFin
      apply countNat_congr
      intro i hi
      have hnot : ¬ (n + i < n) := by omega
      have hlt2 : n + i < 2 * n := by omega
      have hsub : n + i - n = i := by omega
      simp [liftCover, hi, hnot, hlt2, hsub]
    have h3 : countNat (fun i => if h : 2 * n + i < 4 * n then liftCover C ⟨2 * n + i, h⟩ else false) (2 * n) = 2 * n := by
      have hcongr : ∀ i, i < 2 * n →
          (if h : 2 * n + i < 4 * n then liftCover C ⟨2 * n + i, h⟩ else false) = true := by
        intro i hi
        have hlt4 : 2 * n + i < 4 * n := by omega
        have hn1 : ¬ (2 * n + i < n) := by omega
        have hn2 : ¬ (2 * n + i < 2 * n) := by omega
        simp [liftCover, hlt4, hn1, hn2]
      rw [countNat_congr (2 * n) hcongr, countNat_const_true]
    rw [h1, h2, h3]
    omega

/-- Theorem 1.3 (Lemma 2 Clique-Cover Dominance & Exact `τ(G(H)) = 2 τ(H) + 2n`):
    For EVERY simple graph `H` on `n ≥ 1` vertices and any minimum vertex cover `(C, τH)` of `H`,
    `liftCover C` is a minimum vertex cover of `G(H)` of exact even cardinality `2 τH + 2n`. -/
theorem lemma2_clique_dominance_exact_tau {n : Nat} (H : SimpleGraph n) (hn : 1 ≤ n)
    (C : Fin n → Bool) (τH : Nat) (hmin : IsMinVertexCover H C τH) :
    IsMinVertexCover (lemma2Graph H) (liftCover C) (2 * τH + 2 * n) := by
  have ⟨hC_cov, hC_card, hC_min⟩ := hmin
  have ⟨hL_cov, hL_card⟩ := lemma2_cover_lift_valid_and_even H C hC_cov
  refine ⟨hL_cov, by rw [hL_card, hC_card], ?_⟩
  intro T hT
  by_cases hAllK : ∀ i : Nat, (hi : i < 2 * n) → T ⟨2 * n + i, by omega⟩ = true
  · -- Case A: T contains all of K_{2n}; restrict T to H₁ and H₂.
    let T1 : Fin n → Bool := fun u => T ⟨u.val, by omega⟩
    let T2 : Fin n → Bool := fun u => T ⟨n + u.val, by omega⟩
    have hT1 : IsVertexCover H T1 := by
      intro u v huv
      have hadj : (lemma2Graph H).adj ⟨u.val, by omega⟩ ⟨v.val, by omega⟩ = true := by
        change lemma2Adj H ⟨u.val, by omega⟩ ⟨v.val, by omega⟩ = true
        unfold lemma2Adj
        simp [u.isLt, v.isLt, huv]
      exact hT ⟨u.val, by omega⟩ ⟨v.val, by omega⟩ hadj
    have hT2 : IsVertexCover H T2 := by
      intro u v huv
      have hadj : (lemma2Graph H).adj ⟨n + u.val, by omega⟩ ⟨n + v.val, by omega⟩ = true := by
        change lemma2Adj H ⟨n + u.val, by omega⟩ ⟨n + v.val, by omega⟩ = true
        unfold lemma2Adj
        have hn1 : ¬ (n + u.val < n) := by omega
        have hn2 : n + u.val < 2 * n := by omega
        have hv1 : ¬ (n + v.val < n) := by omega
        have hv2 : n + v.val < 2 * n := by omega
        have hsu : n + u.val - n = u.val := by omega
        have hsv : n + v.val - n = v.val := by omega
        simp [hn1, hn2, hv1, hv2, hsu, hsv, huv]
      exact hT ⟨n + u.val, by omega⟩ ⟨n + v.val, by omega⟩ hadj
    have hb1 : τH ≤ cardFin T1 := hC_min T1 hT1
    have hb2 : τH ≤ cardFin T2 := hC_min T2 hT2
    have hb3 : countNat (fun i => if h : 2 * n + i < 4 * n then T ⟨2 * n + i, h⟩ else false) (2 * n) = 2 * n := by
      have hcongr : ∀ i, i < 2 * n →
          (if h : 2 * n + i < 4 * n then T ⟨2 * n + i, h⟩ else false) = true := by
        intro i hi
        have hlt4 : 2 * n + i < 4 * n := by omega
        simp [hlt4, hAllK i hi]
      rw [countNat_congr (2 * n) hcongr, countNat_const_true]
    rw [cardFin_split_4n]
    change 2 * τH + 2 * n ≤ cardFin T1 + cardFin T2 + _
    omega
  · -- Case B: Some u0 ∈ K_{2n} is missing from T; u0 is adjacent to ALL other 4n - 1 vertices!
    have hex : ∃ i, ∃ hi : i < 2 * n, T ⟨2 * n + i, by omega⟩ = false := by
      apply Classical.byContradiction
      intro hno
      apply hAllK
      intro i hi
      cases hval : T ⟨2 * n + i, by omega⟩
      · exact False.elim (hno ⟨i, hi, hval⟩)
      · rfl
    rcases hex with ⟨i0, hi0, hTf⟩
    let u0 : Fin (4 * n) := ⟨2 * n + i0, by omega⟩
    have hall : ∀ v : Fin (4 * n), v ≠ u0 → T v = true := by
      intro v hne
      have hadj : (lemma2Graph H).adj u0 v = true := by
        change lemma2Adj H u0 v = true
        unfold lemma2Adj
        have hu1 : ¬ (u0.val < n) := by dsimp [u0]; omega
        have hu2 : ¬ (u0.val < 2 * n) := by dsimp [u0]; omega
        simp only [hu1, hu2, ↓reduceDIte]
        by_cases hv : v.val < 2 * n
        · simp [hv]
        · simp only [hv, ↓reduceIte, decide_eq_true_eq]
          intro heq
          exact hne (Fin.ext heq.symm)
      cases hT u0 v hadj with
      | inl h => rw [hTf] at h; cases h
      | inr h => exact h
    have hcardT : 4 * n - 1 ≤ cardFin T := cardFin_all_except_one T u0 hall
    have ⟨S0, hS0_cov, hS0_card⟩ := min_vertex_cover_le_pred H hn
    have hτ_le : τH ≤ n - 1 := by
      have := hC_min S0 hS0_cov
      omega
    omega

/-- Consecutive-edge path predicate in a simple graph `G`. -/
def IsGraphPath {n : Nat} (G : SimpleGraph n) : List (Fin n) → Prop
  | [] => True
  | [_] => True
  | u :: v :: rest => G.adj u v = true ∧ IsGraphPath G (v :: rest)

/-- Explicit alternating Hamiltonian path in `G(H)[liftCover C]`:
    `s₀, u₀, s₁, u₁, ..., s_{t-1}, u_{t-1}, u_t, ..., u_{2n-1}` where `t = 2|C|`. -/
def hamPathLemma2 {n : Nat} (C : Fin n → Bool) : List (Fin (4 * n)) :=
  let s1 : List (Fin (4 * n)) :=
    (filterNat (fun i => if h : i < n then C ⟨i, h⟩ else false) n).pmap
      (fun i hi => ⟨i, by omega⟩)
      (fun i hi => ((mem_filterNat _ n i).mp hi).1)
  let s2 : List (Fin (4 * n)) :=
    (filterNat (fun i => if h : i < n then C ⟨i, h⟩ else false) n).pmap
      (fun i hi => ⟨n + i, by omega⟩)
      (fun i hi => ((mem_filterNat _ n i).mp hi).1)
  let k2n : List (Fin (4 * n)) :=
    (List.range (2 * n)).pmap
      (fun i hi => ⟨2 * n + i, by omega⟩)
      (fun i hi => List.mem_range.mp hi)
  interleave (s1 ++ s2) k2n

theorem isGraphPath_interleave_bip_clique {n : Nat} (H : SimpleGraph n) :
    ∀ (as bs : List (Fin (4 * n))),
      as.length ≤ bs.length →
      (∀ a ∈ as, a.val < 2 * n) →
      (∀ b ∈ bs, 2 * n ≤ b.val) →
      bs.Nodup →
      IsGraphPath (lemma2Graph H) (interleave as bs)
  | [], [], _, _, _, _ => trivial
  | [], [_], _, _, _, _ => trivial
  | [], b1 :: b2 :: bs, _, _, hb, hnd => by
    simp only [interleave, IsGraphPath]
    have ⟨hb1_not, hbs_nd⟩ := List.nodup_cons.mp hnd
    have hne : b1 ≠ b2 := fun heq => hb1_not (by rw [heq]; exact List.mem_cons_self ..)
    have hge1 : 2 * n ≤ b1.val := hb b1 (List.mem_cons_self ..)
    have hge2 : 2 * n ≤ b2.val := hb b2 (List.mem_cons_of_mem _ (List.mem_cons_self ..))
    have hadj : (lemma2Graph H).adj b1 b2 = true := by
      change lemma2Adj H b1 b2 = true
      unfold lemma2Adj
      have h1 : ¬ (b1.val < n) := by omega
      have h2 : ¬ (b1.val < 2 * n) := by omega
      have h3 : ¬ (b2.val < 2 * n) := by omega
      simp only [h1, h2, h3, ↓reduceDIte, ↓reduceIte, decide_eq_true_eq]
      intro heq; exact hne (Fin.ext heq)
    exact ⟨hadj, isGraphPath_interleave_bip_clique H [] (b2 :: bs) (by simp) (by simp)
      (fun b hbm => hb b (List.mem_cons_of_mem _ hbm)) hbs_nd⟩
  | _ :: _, [], hlen, _, _, _ => by simp at hlen
  | a :: as, b :: bs, hlen, ha, hb, hnd => by
    simp only [interleave, IsGraphPath]
    have ha_lt : a.val < 2 * n := ha a (List.mem_cons_self ..)
    have hb_ge : 2 * n ≤ b.val := hb b (List.mem_cons_self ..)
    have hadj_ab : (lemma2Graph H).adj a b = true := by
      change lemma2Adj H a b = true
      unfold lemma2Adj
      by_cases ha1 : a.val < n
      · have hb1 : ¬ (b.val < n) := by omega
        have hb2 : ¬ (b.val < 2 * n) := by omega
        simp [ha1, hb1, hb2]
      · have hb1 : ¬ (b.val < n) := by omega
        have hb2 : ¬ (b.val < 2 * n) := by omega
        simp [ha1, ha_lt, hb1, hb2]
    have ⟨hb_not, hbs_nd⟩ := List.nodup_cons.mp hnd
    have hrest := isGraphPath_interleave_bip_clique H as bs (by simp at hlen; omega)
      (fun x hx => ha x (List.mem_cons_of_mem _ hx))
      (fun y hy => hb y (List.mem_cons_of_mem _ hy))
      hbs_nd
    refine ⟨hadj_ab, ?_⟩
    cases h_inter : interleave as bs with
    | nil => trivial
    | cons c cs =>
      have hc_mem : c ∈ as ∨ c ∈ bs := (mem_interleave as bs c).mp (by rw [h_inter]; exact List.mem_cons_self ..)
      have hadj_bc : (lemma2Graph H).adj b c = true := by
        change lemma2Adj H b c = true
        unfold lemma2Adj
        have h1 : ¬ (b.val < n) := by omega
        have h2 : ¬ (b.val < 2 * n) := by omega
        simp only [h1, h2, ↓reduceDIte]
        cases hc_mem with
        | inl hca =>
          have hclt : c.val < 2 * n := ha c (List.mem_cons_of_mem _ hca)
          simp [hclt]
        | inr hcb =>
          have hcge : 2 * n ≤ c.val := hb c (List.mem_cons_of_mem _ hcb)
          have hclt : ¬ (c.val < 2 * n) := by omega
          have hne : b ≠ c := fun heq => hb_not (by rw [heq]; exact hcb)
          simp only [hclt, ↓reduceIte, decide_eq_true_eq]
          intro heq; exact hne (Fin.ext heq)
      rw [h_inter] at hrest
      exact ⟨hadj_bc, hrest⟩

theorem nodup_pmap {α β : Type} {p : α → Prop} (f : ∀ a, p a → β)
    (hinj : ∀ a ha b hb, f a ha = f b hb → a = b) :
    ∀ (l : List α) (H : ∀ a ∈ l, p a), l.Nodup → (l.pmap f H).Nodup
  | [], _, _ => List.nodup_nil
  | a :: as, H, hnd => by
    have ⟨ha_not, has_nd⟩ := List.nodup_cons.mp hnd
    rw [List.pmap, List.nodup_cons]
    refine ⟨?_, nodup_pmap f hinj as (fun x hx => H x (List.mem_cons_of_mem _ hx)) has_nd⟩
    intro hmem
    rw [List.mem_pmap] at hmem
    rcases hmem with ⟨b, hb, heq⟩
    have hba : b = a := hinj b _ a _ heq
    subst hba
    exact ha_not hb

/-- Theorem 1.4 (Lemma 2 Hamiltonian Path in `G(H)[liftCover C]` with explicit `t = 2|C|`):
    `hamPathLemma2 C` is duplicate-free, has exact length `2|C| + 2n`, visits EVERY vertex of
    `liftCover C` (and no others), and every consecutive pair is an edge in `G(H)`. -/
theorem lemma2_hamiltonian_path_in_cover {n : Nat} (H : SimpleGraph n) (C : Fin n → Bool) :
    (hamPathLemma2 C).Nodup ∧
    (hamPathLemma2 C).length = 2 * cardFin C + 2 * n ∧
    (∀ v : Fin (4 * n), v ∈ hamPathLemma2 C ↔ liftCover C v = true) ∧
    IsGraphPath (lemma2Graph H) (hamPathLemma2 C) := by
  unfold hamPathLemma2
  let p := fun i => if h : i < n then C ⟨i, h⟩ else false
  let fl := filterNat p n
  let s1 : List (Fin (4 * n)) := fl.pmap (fun i hi => ⟨i, by omega⟩) (fun i hi => ((mem_filterNat p n i).mp hi).1)
  let s2 : List (Fin (4 * n)) := fl.pmap (fun i hi => ⟨n + i, by omega⟩) (fun i hi => ((mem_filterNat p n i).mp hi).1)
  let k2n : List (Fin (4 * n)) := (List.range (2 * n)).pmap (fun i hi => ⟨2 * n + i, by omega⟩) (fun i hi => List.mem_range.mp hi)
  have hfl_len : fl.length = cardFin C := length_filterNat p n
  have hfl_nd : fl.Nodup := nodup_filterNat p n
  have hs1_len : s1.length = cardFin C := by simp [s1, hfl_len]
  have hs2_len : s2.length = cardFin C := by simp [s2, hfl_len]
  have hk2n_len : k2n.length = 2 * n := by simp [k2n]
  have hs1_mem : ∀ v : Fin (4 * n), v ∈ s1 ↔ ∃ h : v.val < n, C ⟨v.val, h⟩ = true := by
    intro v
    simp only [s1, List.mem_pmap]
    constructor
    · rintro ⟨i, hi, heq⟩
      have ⟨hilt, hpi⟩ := (mem_filterNat p n i).mp hi
      have hval : v.val = i := congrArg Fin.val heq.symm
      refine ⟨by omega, ?_⟩
      simp only [p, hilt, ↓reduceDIte] at hpi
      have : (⟨v.val, by omega⟩ : Fin n) = ⟨i, hilt⟩ := Fin.ext (by dsimp; omega)
      rw [this]; exact hpi
    · rintro ⟨hv, hCv⟩
      refine ⟨v.val, (mem_filterNat p n v.val).mpr ⟨hv, by simp [p, hv, hCv]⟩, Fin.ext rfl⟩
  have hs2_mem : ∀ v : Fin (4 * n), v ∈ s2 ↔ n ≤ v.val ∧ ∃ h : v.val < 2 * n, C ⟨v.val - n, by omega⟩ = true := by
    intro v
    simp only [s2, List.mem_pmap]
    constructor
    · rintro ⟨i, hi, heq⟩
      have ⟨hilt, hpi⟩ := (mem_filterNat p n i).mp hi
      have hval : v.val = n + i := congrArg Fin.val heq.symm
      refine ⟨by omega, by omega, ?_⟩
      simp only [p, hilt, ↓reduceDIte] at hpi
      have : (⟨v.val - n, by omega⟩ : Fin n) = ⟨i, hilt⟩ := Fin.ext (by dsimp; omega)
      rw [this]; exact hpi
    · rintro ⟨hge, hlt, hCv⟩
      have hsub : v.val - n < n := by omega
      refine ⟨v.val - n, (mem_filterNat p n (v.val - n)).mpr ⟨hsub, by simp [p, hsub, hCv]⟩, Fin.ext (by dsimp; omega)⟩
  have hk2n_mem : ∀ v : Fin (4 * n), v ∈ k2n ↔ 2 * n ≤ v.val := by
    intro v
    simp only [k2n, List.mem_pmap, List.mem_range]
    constructor
    · rintro ⟨i, _, heq⟩
      have hval : v.val = 2 * n + i := congrArg Fin.val heq.symm
      omega
    · intro hge
      refine ⟨v.val - 2 * n, by omega, Fin.ext (by dsimp; omega)⟩
  have hs1_nd : s1.Nodup :=
    nodup_pmap _ (fun a _ b _ h => congrArg Fin.val h) fl _ hfl_nd
  have hs2_nd : s2.Nodup :=
    nodup_pmap _ (fun a _ b _ h => by have := congrArg Fin.val h; dsimp at this; omega) fl _ hfl_nd
  have hk2n_nd : k2n.Nodup :=
    nodup_pmap _ (fun a _ b _ h => by have := congrArg Fin.val h; dsimp at this; omega) (List.range (2 * n)) _ List.nodup_range
  have hs12_nd : (s1 ++ s2).Nodup := by
    rw [List.nodup_append]
    refine ⟨hs1_nd, hs2_nd, ?_⟩
    intro a ha b hb heq
    subst heq
    have h1 := ((hs1_mem a).mp ha).1
    have h2 := ((hs2_mem a).mp hb).1
    omega
  have hs12_lt : ∀ a ∈ s1 ++ s2, a.val < 2 * n := by
    intro a ha
    rw [List.mem_append] at ha
    cases ha with
    | inl h => have := ((hs1_mem a).mp h).1; omega
    | inr h => exact ((hs2_mem a).mp h).2.1
  have hk2n_ge : ∀ b ∈ k2n, 2 * n ≤ b.val := fun b hb => (hk2n_mem b).mp hb
  have hdisj : ∀ x, x ∈ s1 ++ s2 → x ∉ k2n := by
    intro x hx hxk
    have h1 := hs12_lt x hx
    have h2 := hk2n_ge x hxk
    omega
  refine ⟨nodup_interleave _ _ hs12_nd hk2n_nd hdisj, ?_, ?_, ?_⟩
  · rw [interleave_length, List.length_append, hs1_len, hs2_len, hk2n_len]; omega
  · intro v
    rw [mem_interleave, List.mem_append, hs1_mem, hs2_mem, hk2n_mem]
    by_cases hv1 : v.val < n
    · have hl : liftCover C v = C ⟨v.val, hv1⟩ := by unfold liftCover; simp [hv1]
      rw [hl]
      constructor
      · intro h
        rcases h with (⟨_, hC⟩ | ⟨hge, _⟩) | hge2
        · exact hC
        · omega
        · omega
      · intro hC; exact Or.inl (Or.inl ⟨hv1, hC⟩)
    · by_cases hv2 : v.val < 2 * n
      · have hl : liftCover C v = C ⟨v.val - n, by omega⟩ := by unfold liftCover; simp [hv1, hv2]
        rw [hl]
        constructor
        · intro h
          rcases h with (⟨h1, _⟩ | ⟨_, _, hC⟩) | hge2
          · exact absurd h1 hv1
          · exact hC
          · omega
        · intro hC; exact Or.inl (Or.inr ⟨by omega, hv2, hC⟩)
      · have hl : liftCover C v = true := by unfold liftCover; simp [hv1, hv2]
        rw [hl]
        constructor
        · intro _; rfl
        · intro _; exact Or.inr (by omega)
  · apply isGraphPath_interleave_bip_clique H (s1 ++ s2) k2n
    · rw [List.length_append, hs1_len, hs2_len, hk2n_len]
      have := cardFin_le C
      omega
    · exact hs12_lt
    · exact hk2n_ge
    · exact hk2n_nd

/-! ============================================================================
    SECTION 2: Real F₂^d Linear Algebra, CNOT/SWAP/Ancilla Circuits, and B_G
    ============================================================================ -/

/-- State vector in `𝔽₂^d`. -/
abbrev State (d : Nat) := Fin d → Bool

/-- Reversible in-place CNOT gate `x_tgt ← x_tgt ⊕ x_ctrl` with `ctrl ≠ tgt`. -/
structure CNOTGate (d : Nat) where
  ctrl : Fin d
  tgt : Fin d
  hne : ctrl ≠ tgt

def applyCNOT {d : Nat} (g : CNOTGate d) (s : State d) : State d :=
  fun i => if i = g.tgt then xor (s g.tgt) (s g.ctrl) else s i

def evalCNOTCircuit {d : Nat} : List (CNOTGate d) → State d → State d
  | [], s => s
  | g :: rest, s => evalCNOTCircuit rest (applyCNOT g s)

theorem evalCNOTCircuit_append {d : Nat} (C1 C2 : List (CNOTGate d)) (s : State d) :
    evalCNOTCircuit (C1 ++ C2) s = evalCNOTCircuit C2 (evalCNOTCircuit C1 s) := by
  induction C1 generalizing s with
  | nil => rfl
  | cons g rest ih => exact ih (applyCNOT g s)

theorem applyCNOT_involutive {d : Nat} (g : CNOTGate d) (s : State d) :
    applyCNOT g (applyCNOT g s) = s := by
  funext i
  unfold applyCNOT
  by_cases hi : i = g.tgt
  · subst hi
    have hne : g.ctrl ≠ g.tgt := g.hne
    simp only [↓reduceIte, hne]
    cases s g.tgt <;> cases s g.ctrl <;> rfl
  · simp [hi]

/-- Theorem 2.1: Every CNOT circuit over `𝔽₂^d` is invertible in `GL(d, 2)`,
    with exact inverse `C.reverse`. -/
theorem evalCNOTCircuit_reverse_inverse {d : Nat} (C : List (CNOTGate d)) (s : State d) :
    evalCNOTCircuit C.reverse (evalCNOTCircuit C s) = s := by
  induction C generalizing s with
  | nil => rfl
  | cons g rest ih =>
    simp only [List.reverse_cons, evalCNOTCircuit, evalCNOTCircuit_append]
    rw [ih (applyCNOT g s), applyCNOT_involutive]

/-- Involutive linear oracle `B_G ∈ GL(n + 1 + m, 2)` on wire layout:
    - wire `0`: `z`
    - wires `1 .. n`: `x₀ .. x_{n-1}`
    - wires `n + 1 .. n + m`: `y₀ .. y_{m-1}`, mapped to `y_e ⊕ z ⊕ x_{u_e} ⊕ x_{v_e}`. -/
def evalBG (n : Nat) (edges : List (Fin n × Fin n)) (s : State (n + 1 + edges.length)) :
    State (n + 1 + edges.length) :=
  fun i =>
    if h : i.val < n + 1 then
      s i
    else
      let eIdx : Nat := i.val - (n + 1)
      have he : eIdx < edges.length := by omega
      let (u, v) := edges.get ⟨eIdx, he⟩
      let z := s ⟨0, by omega⟩
      let xu := s ⟨1 + u.val, by omega⟩
      let xv := s ⟨1 + v.val, by omega⟩
      xor (s i) (xor z (xor xu xv))

/-- Theorem 2.2: Universal matrix involution `B_G² = I_{n+1+m}` in `GL(n + 1 + m, 2)`
    for ALL `n`, ALL edge lists `edges`, and ALL input states `s ∈ 𝔽₂^{n+1+m}`. -/
theorem evalBG_involutive (n : Nat) (edges : List (Fin n × Fin n))
    (s : State (n + 1 + edges.length)) :
    evalBG n edges (evalBG n edges s) = s := by
  funext i
  have hlt : ∀ (t : State (n + 1 + edges.length)) (j : Fin (n + 1 + edges.length)),
      j.val < n + 1 → evalBG n edges t j = t j := by
    intro t j hj; unfold evalBG; simp [hj]
  by_cases hi : i.val < n + 1
  · rw [hlt (evalBG n edges s) i hi, hlt s i hi]
  · have hstep : ∀ t : State (n + 1 + edges.length),
        evalBG n edges t i =
        xor (t i) (xor (t ⟨0, by omega⟩)
          (xor (t ⟨1 + (edges.get ⟨i.val - (n + 1), by omega⟩).1.val, by omega⟩)
               (t ⟨1 + (edges.get ⟨i.val - (n + 1), by omega⟩).2.val, by omega⟩))) := by
      intro t; unfold evalBG; simp only [hi, ↓reduceDIte]
    rw [hstep (evalBG n edges s), hstep s]
    rw [hlt s ⟨0, by omega⟩ (by dsimp; omega)]
    rw [hlt s ⟨1 + (edges.get ⟨i.val - (n + 1), by omega⟩).1.val, by omega⟩ (by dsimp; omega)]
    rw [hlt s ⟨1 + (edges.get ⟨i.val - (n + 1), by omega⟩).2.val, by omega⟩ (by dsimp; omega)]
    cases s i <;> cases s ⟨0, by omega⟩ <;>
      cases s ⟨1 + (edges.get ⟨i.val - (n + 1), by omega⟩).1.val, by omega⟩ <;>
      cases s ⟨1 + (edges.get ⟨i.val - (n + 1), by omega⟩).2.val, by omega⟩ <;> rfl

/-- Extended reversible gate set: CNOT gates plus free SWAP gates. -/
inductive ExtGate (d : Nat) where
  | cnot (g : CNOTGate d) : ExtGate d
  | swap (a b : Fin d) : ExtGate d

def applyExtGate {d : Nat} : ExtGate d → State d → State d
  | .cnot g, s => applyCNOT g s
  | .swap a b, s => fun i => if i = a then s b else if i = b then s a else s i

def evalExtCircuit {d : Nat} : List (ExtGate d) → State d → State d
  | [], s => s
  | g :: rest, s => evalExtCircuit rest (applyExtGate g s)

def countCNOTs {d : Nat} : List (ExtGate d) → Nat
  | [] => 0
  | .cnot _ :: rest => 1 + countCNOTs rest
  | .swap _ _ :: rest => countCNOTs rest

/-- Explicit bijection (wire-relabeling permutation) on `Fin d`. -/
structure WirePerm (d : Nat) where
  fwd : Fin d → Fin d
  inv : Fin d → Fin d
  fwd_inv : ∀ i, fwd (inv i) = i
  inv_fwd : ∀ i, inv (fwd i) = i

def WirePerm.id (d : Nat) : WirePerm d where
  fwd := fun i => i
  inv := fun i => i
  fwd_inv := fun _ => rfl
  inv_fwd := fun _ => rfl

def swapFun {d : Nat} (a b : Fin d) (i : Fin d) : Fin d :=
  if i = a then b else if i = b then a else i

theorem swapFun_involutive {d : Nat} (a b i : Fin d) :
    swapFun a b (swapFun a b i) = i := by
  unfold swapFun
  by_cases h1 : i = a
  · rw [h1]; by_cases h2 : b = a <;> simp [h2]
  · by_cases h2 : i = b
    · rw [h2]; simp
    · simp [h1, h2]

def WirePerm.composeSwap {d : Nat} (π : WirePerm d) (a b : Fin d) : WirePerm d where
  fwd := fun i => π.fwd (swapFun a b i)
  inv := fun j => swapFun a b (π.inv j)
  fwd_inv := fun j => by rw [swapFun_involutive, π.fwd_inv]
  inv_fwd := fun i => by rw [π.inv_fwd, swapFun_involutive]

/-- Constructive zero-cost free-SWAP elimination: propagates SWAPs into a wire-relabeling
    permutation `π` and emits a pure-CNOT circuit of identical CNOT count. -/
def elimSwapsAux {d : Nat} (π : WirePerm d) : List (ExtGate d) → WirePerm d × List (CNOTGate d)
  | [] => (π, [])
  | .swap a b :: rest => elimSwapsAux (π.composeSwap a b) rest
  | .cnot g :: rest =>
    let g' : CNOTGate d := {
      ctrl := π.fwd g.ctrl
      tgt := π.fwd g.tgt
      hne := fun heq => g.hne (by
        have := congrArg π.inv heq
        rw [π.inv_fwd, π.inv_fwd] at this
        exact this)
    }
    let (πFinal, cRest) := elimSwapsAux π rest
    (πFinal, g' :: cRest)

def elimSwaps {d : Nat} (C : List (ExtGate d)) : WirePerm d × List (CNOTGate d) :=
  elimSwapsAux (WirePerm.id d) C

theorem elimSwapsAux_sound {d : Nat} (C : List (ExtGate d)) :
    ∀ (π : WirePerm d) (s t : State d),
      (∀ i, s i = t (π.fwd i)) →
      let (πFinal, C') := elimSwapsAux π C
      (∀ i, evalExtCircuit C s i = evalCNOTCircuit C' t (πFinal.fwd i)) ∧
      C'.length = countCNOTs C := by
  induction C with
  | nil =>
    intro π s t hst
    exact ⟨hst, rfl⟩
  | cons g rest ih =>
    intro π s t hst
    cases g with
    | swap a b =>
      simp only [elimSwapsAux, evalExtCircuit, countCNOTs]
      apply ih (π.composeSwap a b) (applyExtGate (.swap a b) s) t
      intro i
      simp only [applyExtGate, WirePerm.composeSwap, swapFun]
      by_cases h1 : i = a
      · subst h1; simp [hst]
      · by_cases h2 : i = b
        · subst h2; simp [h1, hst]
        · simp [h1, h2, hst]
    | cnot cg =>
      simp only [elimSwapsAux, evalExtCircuit, countCNOTs]
      let g' : CNOTGate d := {
        ctrl := π.fwd cg.ctrl
        tgt := π.fwd cg.tgt
        hne := fun heq => cg.hne (by
          have := congrArg π.inv heq
          rw [π.inv_fwd, π.inv_fwd] at this
          exact this)
      }
      have hstep : ∀ i, applyCNOT cg s i = applyCNOT g' t (π.fwd i) := by
        intro i
        unfold applyCNOT
        by_cases hi : i = cg.tgt
        · subst hi
          simp [g', hst]
        · have hne' : π.fwd i ≠ g'.tgt := fun heq => hi (by
            have := congrArg π.inv heq
            rw [π.inv_fwd, π.inv_fwd] at this
            exact this)
          simp [hi, hne', hst]
      have ⟨hsem, hlen⟩ := ih π (applyCNOT cg s) (applyCNOT g' t) hstep
      exact ⟨hsem, by simp [hlen]; omega⟩

/-- Theorem 2.3 (Zero-Cost Free-SWAP Elimination via Wire Relabeling):
    Every CNOT+SWAP circuit `C` over `𝔽₂^d` is compiled into a wire bijection `π` and a
    pure-CNOT circuit `C'` with `C'.length = countCNOTs C` (0 CNOT overhead for SWAPs)
    satisfying `evalExtCircuit C s i = evalCNOTCircuit C' s (π.fwd i)` for all `s, i`. -/
theorem free_swap_zero_cost_elimination {d : Nat} (C : List (ExtGate d)) :
    let (π, C') := elimSwaps C
    (∀ (s : State d) (i : Fin d), evalExtCircuit C s i = evalCNOTCircuit C' s (π.fwd i)) ∧
    C'.length = countCNOTs C := by
  unfold elimSwaps
  constructor
  · intro s i
    exact (elimSwapsAux_sound C (WirePerm.id d) s s (fun _ => rfl)).1 i
  · exact (elimSwapsAux_sound C (WirePerm.id d) (fun _ => false) (fun _ => false) (fun _ => rfl)).2

/-! ============================================================================
    SECTION 2B: Irreversible Straight-Line XOR Circuits & Clean-Ancilla Translation
    ============================================================================ -/

/-- Wire reference in an irreversible straight-line XOR circuit over `d` inputs. -/
inductive WireRef (d : Nat) where
  | zero : WireRef d
  | inp (i : Fin d) : WireRef d
  | gate (idx : Nat) : WireRef d
  deriving DecidableEq

/-- An irreversible straight-line XOR circuit: each gate `k` XORs two wire references.
    (Forward/out-of-range gate references safely evaluate to `false` by recursion on `k`.) -/
abbrev XORCircuit (d : Nat) := List (WireRef d × WireRef d)

/-- Evaluate wire reference `r` on input state `s : State d` with fuel `fuel`. -/
def evalWireRefFuel {d : Nat} (C : XORCircuit d) (s : State d) (fuel : Nat) : WireRef d → Bool
  | .zero => false
  | .inp i => s i
  | .gate k =>
    match fuel with
    | 0 => false
    | fuel' + 1 =>
      match C[k]? with
      | none => false
      | some (a, b) =>
        if k ≤ fuel' then
          xor (evalWireRefFuel C s k a) (evalWireRefFuel C s k b)
        else
          false

/-- Canonical evaluation of a wire reference in `C` on input `s`.
    A gate `k` can only read inputs, `zero`, or strictly earlier gates `< k`. -/
def evalWireRef {d : Nat} (C : XORCircuit d) (s : State d) : WireRef d → Bool
  | .zero => false
  | .inp i => s i
  | .gate k => evalWireRefFuel C s (k + 1) (.gate k)

/-- Strict well-formedness (DAG order): gate `k` only references gates `< k`. -/
def WireRef.wf {d : Nat} (bound : Nat) : WireRef d → Prop
  | .zero => True
  | .inp _ => True
  | .gate j => j < bound

def XORCircuit.wf {d : Nat} (C : XORCircuit d) : Prop :=
  ∀ k a b, C[k]? = some (a, b) → WireRef.wf k a ∧ WireRef.wf k b

theorem evalWireRefFuel_eq {d : Nat} (C : XORCircuit d) (s : State d) :
    ∀ (f1 f2 : Nat) (r : WireRef d), WireRef.wf f1 r → WireRef.wf f2 r →
      evalWireRefFuel C s f1 r = evalWireRefFuel C s f2 r
  | _, _, .zero, _, _ => by simp [evalWireRefFuel]
  | _, _, .inp _, _, _ => by simp [evalWireRefFuel]
  | 0, _, .gate k, h1, _ => absurd h1 (Nat.not_lt_zero k)
  | _, 0, .gate k, _, h2 => absurd h2 (Nat.not_lt_zero k)
  | f1 + 1, f2 + 1, .gate k, h1, h2 => by
    simp only [WireRef.wf] at h1 h2
    have hle1 : k ≤ f1 := Nat.lt_succ_iff.mp h1
    have hle2 : k ≤ f2 := Nat.lt_succ_iff.mp h2
    simp only [evalWireRefFuel]
    cases C[k]? with
    | none => rfl
    | some ab => simp [hle1, hle2]

theorem evalWireRef_gate {d : Nat} (C : XORCircuit d) (s : State d) (k : Nat)
    (a b : WireRef d) (hk : C[k]? = some (a, b)) (ha : WireRef.wf k a) (hb : WireRef.wf k b) :
    evalWireRef C s (.gate k) = xor (evalWireRef C s a) (evalWireRef C s b) := by
  have hlhs : evalWireRef C s (.gate k) = xor (evalWireRefFuel C s k a) (evalWireRefFuel C s k b) := by
    change evalWireRefFuel C s (k + 1) (.gate k) = _
    simp [evalWireRefFuel, hk]
  rw [hlhs]
  have ea : evalWireRefFuel C s k a = evalWireRef C s a := by
    cases a with
    | zero => simp [evalWireRefFuel, evalWireRef]
    | inp _ => simp [evalWireRefFuel, evalWireRef]
    | gate j =>
      simp only [evalWireRef]
      exact evalWireRefFuel_eq C s k (j + 1) (.gate j) ha (Nat.lt_succ_self j)
  have eb : evalWireRefFuel C s k b = evalWireRef C s b := by
    cases b with
    | zero => simp [evalWireRefFuel, evalWireRef]
    | inp _ => simp [evalWireRefFuel, evalWireRef]
    | gate j =>
      simp only [evalWireRef]
      exact evalWireRefFuel_eq C s k (j + 1) (.gate j) hb (Nat.lt_succ_self j)
  rw [ea, eb]

theorem evalWireRef_append_left {d : Nat} (C1 C2 : XORCircuit d) (s : State d) :
    ∀ (r : WireRef d), WireRef.wf C1.length r →
      evalWireRef (C1 ++ C2) s r = evalWireRef C1 s r := by
  intro r
  cases r with
  | zero => intro _; rfl
  | inp _ => intro _; rfl
  | gate k =>
    intro hk
    simp only [WireRef.wf] at hk
    suffices ∀ m, ∀ k' < m, k' < C1.length →
        evalWireRefFuel (C1 ++ C2) s (k' + 1) (.gate k') =
        evalWireRefFuel C1 s (k' + 1) (.gate k') by
      exact this (k + 1) k (Nat.lt_succ_self k) hk
    intro m
    induction m with
    | zero => intro k' hk'; omega
    | succ m ih =>
      intro k' hk'm hk'c
      have hget : (C1 ++ C2)[k']? = C1[k']? := List.getElem?_append_left hk'c
      simp only [evalWireRefFuel, hget]
      cases hval : C1[k']? with
      | none => rfl
      | some ab =>
        rcases ab with ⟨a, b⟩
        simp only [Nat.le_refl, ↓reduceIte]
        have ha : evalWireRefFuel (C1 ++ C2) s k' a = evalWireRefFuel C1 s k' a := by
          cases a with
          | zero => simp [evalWireRefFuel]
          | inp _ => simp [evalWireRefFuel]
          | gate j =>
            by_cases hj : j < k'
            · have h1 := evalWireRefFuel_eq (C1 ++ C2) s k' (j + 1) (.gate j) hj (Nat.lt_succ_self j)
              have h2 := evalWireRefFuel_eq C1 s k' (j + 1) (.gate j) hj (Nat.lt_succ_self j)
              rw [h1, h2]
              exact ih j (by omega) (by omega)
            · cases k' with
              | zero => simp [evalWireRefFuel]
              | succ k0 =>
                have hnot : ¬ (j ≤ k0) := by omega
                cases h1 : (C1 ++ C2)[j]? <;> cases h2 : C1[j]? <;> simp [evalWireRefFuel, hnot, h1, h2]
        have hb : evalWireRefFuel (C1 ++ C2) s k' b = evalWireRefFuel C1 s k' b := by
          cases b with
          | zero => simp [evalWireRefFuel]
          | inp _ => simp [evalWireRefFuel]
          | gate j =>
            by_cases hj : j < k'
            · have h1 := evalWireRefFuel_eq (C1 ++ C2) s k' (j + 1) (.gate j) hj (Nat.lt_succ_self j)
              have h2 := evalWireRefFuel_eq C1 s k' (j + 1) (.gate j) hj (Nat.lt_succ_self j)
              rw [h1, h2]
              exact ih j (by omega) (by omega)
            · cases k' with
              | zero => simp [evalWireRefFuel]
              | succ k0 =>
                have hnot : ¬ (j ≤ k0) := by omega
                cases h1 : (C1 ++ C2)[j]? <;> cases h2 : C1[j]? <;> simp [evalWireRefFuel, hnot, h1, h2]
        rw [ha, hb]

/-- Pad a primary input `s : State d` with `a` clean (`false`) ancillas. -/
def padZero (d a : Nat) (s : State d) : State (d + a) :=
  fun i => if h : i.val < d then s ⟨i.val, h⟩ else false

/-- Initial wire map for `d` primary inputs + `a` clean ancillas. -/
def initAncillaMap (d a : Nat) : Fin (d + a) → WireRef d :=
  fun i => if h : i.val < d then .inp ⟨i.val, h⟩ else .zero

/-- Constructive translation of a CNOT+SWAP circuit with `a` clean ancillas into a
    well-formed irreversible XOR circuit with at most `countCNOTs C` gates:
    - SWAP: relabels wire map (0 XOR gates),
    - CNOT with zero control: no-op (0 XOR gates),
    - CNOT with zero target: wire copy (0 XOR gates),
    - general CNOT: appends 1 XOR gate. -/
def translateStep {d a : Nat} (st : (Fin (d + a) → WireRef d) × XORCircuit d)
    (g : ExtGate (d + a)) : (Fin (d + a) → WireRef d) × XORCircuit d :=
  let (wmap, Cxor) := st
  match g with
  | .swap p q =>
    (fun i => if i = p then wmap q else if i = q then wmap p else wmap i, Cxor)
  | .cnot cg =>
    match wmap cg.ctrl, wmap cg.tgt with
    | .zero, _ => (wmap, Cxor)
    | rc, .zero => (fun i => if i = cg.tgt then rc else wmap i, Cxor)
    | rc, rt =>
      let idx := Cxor.length
      (fun i => if i = cg.tgt then .gate idx else wmap i, Cxor ++ [(rt, rc)])

def translateExtAncillaToXOR (d a : Nat) (C : List (ExtGate (d + a))) :
    (Fin (d + a) → WireRef d) × XORCircuit d :=
  C.foldl translateStep (initAncillaMap d a, [])

theorem translateStep_sound {d a : Nat}
    (wmap : Fin (d + a) → WireRef d) (Cxor : XORCircuit d)
    (hwfC : Cxor.wf) (hwfm : ∀ i, WireRef.wf Cxor.length (wmap i))
    (g : ExtGate (d + a)) :
    let (wmap', Cxor') := translateStep (wmap, Cxor) g
    Cxor'.wf ∧
    (∀ i, WireRef.wf Cxor'.length (wmap' i)) ∧
    (∀ (s : State d) (revState : State (d + a)),
      (∀ i, evalWireRef Cxor s (wmap i) = revState i) →
      ∀ i, evalWireRef Cxor' s (wmap' i) = applyExtGate g revState i) ∧
    Cxor'.length ≤ Cxor.length + countCNOTs [g] := by
  have hwf_append_one : ∀ (rt rc : WireRef d), WireRef.wf Cxor.length rt → WireRef.wf Cxor.length rc →
      (Cxor ++ [(rt, rc)]).wf := by
    intro rt rc hrt hrc k x y hk
    by_cases hkl : k < Cxor.length
    · rw [List.getElem?_append_left hkl] at hk; exact hwfC k x y hk
    · have hkeq : k = Cxor.length := by
        have hlt : k < (Cxor ++ [(rt, rc)]).length := by
          cases Decidable.em (k < (Cxor ++ [(rt, rc)]).length) with
          | inl h => exact h
          | inr hge =>
            rw [List.getElem?_eq_none (Nat.le_of_not_lt hge)] at hk
            cases hk
        simp at hlt; omega
      subst hkeq
      rw [List.getElem?_append_right (Nat.le_refl _)] at hk
      simp at hk; rcases hk with ⟨rfl, rfl⟩
      exact ⟨hrt, hrc⟩
  have hwfm_append_one : ∀ (tgt : Fin (d + a)) (rt rc : WireRef d),
      ∀ i, WireRef.wf (Cxor ++ [(rt, rc)]).length (if i = tgt then .gate Cxor.length else wmap i) := by
    intro tgt rt rc i
    by_cases hi : i = tgt
    · simp [hi, WireRef.wf]
    · simp only [hi, ↓reduceIte]
      have h := hwfm i
      cases hw : wmap i with
      | zero => trivial
      | inp _ => trivial
      | gate j => rw [hw] at h; simp only [WireRef.wf] at h ⊢; simp; omega
  cases g with
  | swap p q =>
    simp only [translateStep, countCNOTs, Nat.add_zero]
    refine ⟨hwfC, ?_, ?_, Nat.le_refl _⟩
    · intro i
      by_cases h1 : i = p
      · simp only [h1, ↓reduceIte]; exact hwfm q
      · by_cases h2 : i = q
        · simp only [h1, ↓reduceIte]; simp only [h2, ↓reduceIte]; exact hwfm p
        · simp only [h1, h2, ↓reduceIte]; exact hwfm i
    · intro s rev hsem i
      simp only [applyExtGate]
      by_cases h1 : i = p
      · subst h1; simp [hsem]
      · by_cases h2 : i = q
        · subst h2; simp [h1, hsem]
        · simp [h1, h2, hsem]
  | cnot cg =>
    simp only [translateStep, countCNOTs, Nat.add_zero]
    have hwf_c := hwfm cg.ctrl
    have hwf_t := hwfm cg.tgt
    cases hrc : wmap cg.ctrl with
    | zero =>
      dsimp only
      refine ⟨hwfC, hwfm, ?_, by omega⟩
      intro s rev hsem i
      simp only [applyExtGate, applyCNOT]
      by_cases hi : i = cg.tgt
      · subst hi
        have hcz : rev cg.ctrl = false := by
          have := hsem cg.ctrl; rw [hrc] at this; exact this.symm
        simp [hcz, hsem]
      · simp [hi, hsem]
    | inp ic =>
      rw [hrc] at hwf_c
      cases hrt : wmap cg.tgt with
      | zero =>
        dsimp only
        refine ⟨hwfC, ?_, ?_, by omega⟩
        · intro i; by_cases hi : i = cg.tgt
          · simp [hi, WireRef.wf]
          · simp [hi, hwfm]
        · intro s rev hsem i
          simp only [applyExtGate, applyCNOT]
          by_cases hi : i = cg.tgt
          · subst hi
            have htz : rev cg.tgt = false := by
              have := hsem cg.tgt; rw [hrt] at this; exact this.symm
            have hcv : s ic = rev cg.ctrl := by
              have := hsem cg.ctrl; rw [hrc] at this; exact this
            simp [htz, hcv, evalWireRef]
          · simp [hi, hsem]
      | inp it =>
        dsimp only
        refine ⟨hwf_append_one (.inp it) (.inp ic) trivial trivial,
                hwfm_append_one cg.tgt (.inp it) (.inp ic), ?_, by simp⟩
        intro s rev hsem i
        simp only [applyExtGate, applyCNOT]
        by_cases hi : i = cg.tgt
        · subst hi
          simp only [↓reduceIte]
          have hk : (Cxor ++ [(.inp it, .inp ic)])[Cxor.length]? = some (.inp it, .inp ic) := by
            rw [List.getElem?_append_right (Nat.le_refl _)]; simp
          rw [evalWireRef_gate _ s Cxor.length (.inp it) (.inp ic) hk trivial trivial]
          have ht : evalWireRef (Cxor ++ [(.inp it, .inp ic)]) s (.inp it) = rev cg.tgt := by
            have := hsem cg.tgt; rw [hrt] at this; exact this
          have hc : evalWireRef (Cxor ++ [(.inp it, .inp ic)]) s (.inp ic) = rev cg.ctrl := by
            have := hsem cg.ctrl; rw [hrc] at this; exact this
          rw [ht, hc]
        · simp only [hi, ↓reduceIte]
          rw [evalWireRef_append_left Cxor _ s (wmap i) (hwfm i), hsem i]
      | gate jt =>
        rw [hrt] at hwf_t
        dsimp only
        refine ⟨hwf_append_one (.gate jt) (.inp ic) hwf_t trivial,
                hwfm_append_one cg.tgt (.gate jt) (.inp ic), ?_, by simp⟩
        intro s rev hsem i
        simp only [applyExtGate, applyCNOT]
        by_cases hi : i = cg.tgt
        · subst hi
          simp only [↓reduceIte]
          have hk : (Cxor ++ [(.gate jt, .inp ic)])[Cxor.length]? = some (.gate jt, .inp ic) := by
            rw [List.getElem?_append_right (Nat.le_refl _)]; simp
          rw [evalWireRef_gate _ s Cxor.length (.gate jt) (.inp ic) hk hwf_t trivial]
          rw [evalWireRef_append_left Cxor _ s (.gate jt) hwf_t]
          have ht : evalWireRef Cxor s (.gate jt) = rev cg.tgt := by
            have := hsem cg.tgt; rw [hrt] at this; exact this
          have hc : evalWireRef (Cxor ++ [(.gate jt, .inp ic)]) s (.inp ic) = rev cg.ctrl := by
            have := hsem cg.ctrl; rw [hrc] at this; exact this
          rw [ht, hc]
        · simp only [hi, ↓reduceIte]
          rw [evalWireRef_append_left Cxor _ s (wmap i) (hwfm i), hsem i]
    | gate jc =>
      rw [hrc] at hwf_c
      cases hrt : wmap cg.tgt with
      | zero =>
        dsimp only
        refine ⟨hwfC, ?_, ?_, by omega⟩
        · intro i; by_cases hi : i = cg.tgt
          · simp only [hi, ↓reduceIte]; exact hwf_c
          · simp [hi, hwfm]
        · intro s rev hsem i
          simp only [applyExtGate, applyCNOT]
          by_cases hi : i = cg.tgt
          · subst hi
            have htz : rev cg.tgt = false := by
              have := hsem cg.tgt; rw [hrt] at this; exact this.symm
            have hcv : evalWireRef Cxor s (.gate jc) = rev cg.ctrl := by
              have := hsem cg.ctrl; rw [hrc] at this; exact this
            simp [htz, hcv]
          · simp [hi, hsem]
      | inp it =>
        dsimp only
        refine ⟨hwf_append_one (.inp it) (.gate jc) trivial hwf_c,
                hwfm_append_one cg.tgt (.inp it) (.gate jc), ?_, by simp⟩
        intro s rev hsem i
        simp only [applyExtGate, applyCNOT]
        by_cases hi : i = cg.tgt
        · subst hi
          simp only [↓reduceIte]
          have hk : (Cxor ++ [(.inp it, .gate jc)])[Cxor.length]? = some (.inp it, .gate jc) := by
            rw [List.getElem?_append_right (Nat.le_refl _)]; simp
          rw [evalWireRef_gate _ s Cxor.length (.inp it) (.gate jc) hk trivial hwf_c]
          rw [evalWireRef_append_left Cxor _ s (.gate jc) hwf_c]
          have ht : evalWireRef (Cxor ++ [(.inp it, .gate jc)]) s (.inp it) = rev cg.tgt := by
            have := hsem cg.tgt; rw [hrt] at this; exact this
          have hc : evalWireRef Cxor s (.gate jc) = rev cg.ctrl := by
            have := hsem cg.ctrl; rw [hrc] at this; exact this
          rw [ht, hc]
        · simp only [hi, ↓reduceIte]
          rw [evalWireRef_append_left Cxor _ s (wmap i) (hwfm i), hsem i]
      | gate jt =>
        rw [hrt] at hwf_t
        dsimp only
        refine ⟨hwf_append_one (.gate jt) (.gate jc) hwf_t hwf_c,
                hwfm_append_one cg.tgt (.gate jt) (.gate jc), ?_, by simp⟩
        intro s rev hsem i
        simp only [applyExtGate, applyCNOT]
        by_cases hi : i = cg.tgt
        · subst hi
          simp only [↓reduceIte]
          have hk : (Cxor ++ [(.gate jt, .gate jc)])[Cxor.length]? = some (.gate jt, .gate jc) := by
            rw [List.getElem?_append_right (Nat.le_refl _)]; simp
          rw [evalWireRef_gate _ s Cxor.length (.gate jt) (.gate jc) hk hwf_t hwf_c]
          rw [evalWireRef_append_left Cxor _ s (.gate jt) hwf_t]
          rw [evalWireRef_append_left Cxor _ s (.gate jc) hwf_c]
          have ht : evalWireRef Cxor s (.gate jt) = rev cg.tgt := by
            have := hsem cg.tgt; rw [hrt] at this; exact this
          have hc : evalWireRef Cxor s (.gate jc) = rev cg.ctrl := by
            have := hsem cg.ctrl; rw [hrc] at this; exact this
          rw [ht, hc]
        · simp only [hi, ↓reduceIte]
          rw [evalWireRef_append_left Cxor _ s (wmap i) (hwfm i), hsem i]

/-- Theorem 2.4 (Universal Free-SWAP + Clean-Ancilla to XOR Translation, `D_XOR ≤ D_CNOT^{SWAP,anc}`):
    Any CNOT+SWAP circuit `C` on `d` primary wires plus `a` clean (`false`) ancillas translates
    constructively into a well-formed irreversible XOR circuit `Cxor` of size `≤ countCNOTs C`
    that agrees wire-by-wire with `evalExtCircuit C (padZero d a s)` on ALL inputs `s : 𝔽₂^d`. -/
theorem free_swap_clean_ancilla_to_xor_circuit (d a : Nat) (C : List (ExtGate (d + a))) :
    let (wmap, Cxor) := translateExtAncillaToXOR d a C
    Cxor.wf ∧
    (∀ i, WireRef.wf Cxor.length (wmap i)) ∧
    (∀ (s : State d) (i : Fin (d + a)),
      evalWireRef Cxor s (wmap i) = evalExtCircuit C (padZero d a s) i) ∧
    Cxor.length ≤ countCNOTs C := by
  unfold translateExtAncillaToXOR
  have hgen : ∀ (st : (Fin (d + a) → WireRef d) × XORCircuit d),
      st.2.wf →
      (∀ i, WireRef.wf st.2.length (st.1 i)) →
      let res := C.foldl translateStep st
      res.2.wf ∧
      (∀ i, WireRef.wf res.2.length (res.1 i)) ∧
      (∀ (s : State d) (rev0 : State (d + a)),
        (∀ i, evalWireRef st.2 s (st.1 i) = rev0 i) →
        ∀ i, evalWireRef res.2 s (res.1 i) = evalExtCircuit C rev0 i) ∧
      res.2.length ≤ st.2.length + countCNOTs C := by
    induction C with
    | nil =>
      intro st hwf hwfm
      exact ⟨hwf, hwfm, fun _ _ hsem => hsem, by simp [countCNOTs]⟩
    | cons g rest ih =>
      intro st hwf hwfm
      rcases st with ⟨wmap, Cxor⟩
      have hstep := translateStep_sound wmap Cxor hwf hwfm g
      have hrest := ih (translateStep (wmap, Cxor) g) hstep.1 hstep.2.1
      simp only [List.foldl_cons]
      refine ⟨hrest.1, hrest.2.1, ?_, ?_⟩
      · intro s rev0 hsem i
        exact hrest.2.2.1 s (applyExtGate g rev0) (hstep.2.2.1 s rev0 hsem) i
      · have hcnt : countCNOTs (g :: rest) = countCNOTs [g] + countCNOTs rest := by
          cases g <;> simp [countCNOTs]
        have h1 := hstep.2.2.2
        have h2 := hrest.2.2.2
        omega
  have h0 := hgen (initAncillaMap d a, []) (by intro k _ _ hk; simp at hk)
    (by intro i; unfold initAncillaMap; by_cases h : i.val < d <;> simp [h, WireRef.wf])
  refine ⟨h0.1, h0.2.1, ?_, by simpa using h0.2.2.2⟩
  intro s i
  apply h0.2.2.1 s (padZero d a s)
  intro j
  unfold initAncillaMap padZero
  by_cases h : j.val < d <;> simp [h, evalWireRef]

/-! ============================================================================
    SECTION 3: Exact Gate Deletion, Multi-Gate Deletion, Input Substitution,
               and Universal `B_G → F_G` XOR Lower-Bound Lift
    ============================================================================ -/

/-- Remap a wire reference after deleting gate `k` and replacing it with `repl`. -/
def remapRef {d : Nat} (k : Nat) (repl : WireRef d) : WireRef d → WireRef d
  | .zero => .zero
  | .inp i => .inp i
  | .gate j =>
    if j < k then .gate j
    else if j = k then repl
    else .gate (j - 1)

theorem remapRef_of_lt {d : Nat} (k : Nat) (repl r : WireRef d) (hr : WireRef.wf k r) :
    remapRef k repl r = r := by
  cases r with
  | zero => rfl
  | inp _ => rfl
  | gate j =>
    simp only [WireRef.wf] at hr
    simp [remapRef, hr]

theorem remapRef_wf {d : Nat} (k b : Nat) (repl r : WireRef d)
    (hrepl : WireRef.wf k repl) (hr : WireRef.wf b r) (hkb : k < b) :
    WireRef.wf (b - 1) (remapRef k repl r) := by
  cases r with
  | zero => trivial
  | inp _ => trivial
  | gate j =>
    simp only [WireRef.wf] at hr
    unfold remapRef
    by_cases hlt : j < k
    · simp only [hlt, ↓reduceIte, WireRef.wf]; omega
    · by_cases heq : j = k
      · simp only [hlt, ↓reduceIte]; simp only [heq, ↓reduceIte]
        cases repl with
        | zero => trivial
        | inp _ => trivial
        | gate j0 => simp only [WireRef.wf] at hrepl ⊢; omega
      · simp only [hlt, heq, ↓reduceIte, WireRef.wf]; omega

/-- Delete gate `k` from `C`, rewiring every later reference to `gate k` into `repl`. -/
def deleteGate {d : Nat} (C : XORCircuit d) (k : Nat) (repl : WireRef d) : XORCircuit d :=
  C.take k ++ (C.drop (k + 1)).map (fun p => (remapRef k repl p.1, remapRef k repl p.2))

theorem deleteGate_length {d : Nat} (C : XORCircuit d) (k : Nat) (repl : WireRef d)
    (hk : k < C.length) :
    (deleteGate C k repl).length = C.length - 1 := by
  unfold deleteGate
  simp only [List.length_append, List.length_take, List.length_map, List.length_drop]
  omega

theorem deleteGate_getElem?_lt {d : Nat} (C : XORCircuit d) (k j : Nat) (repl : WireRef d)
    (hjk : j < k) (hk : k < C.length) :
    (deleteGate C k repl)[j]? = C[j]? := by
  unfold deleteGate
  have htake : (C.take k).length = k := by simp; omega
  rw [List.getElem?_append_left (by omega)]
  rw [List.getElem?_take_of_lt hjk]

theorem deleteGate_getElem?_ge {d : Nat} (C : XORCircuit d) (k j : Nat) (repl : WireRef d)
    (hkj : k ≤ j) (hk : k < C.length) :
    (deleteGate C k repl)[j]? =
      (C[j + 1]?).map (fun p => (remapRef k repl p.1, remapRef k repl p.2)) := by
  unfold deleteGate
  have htake : (C.take k).length = k := by simp; omega
  rw [List.getElem?_append_right (by omega)]
  rw [htake, List.getElem?_map, List.getElem?_drop]
  have hidx : k + 1 + (j - k) = j + 1 := by omega
  rw [hidx]

/-- Theorem 3.1 (Exact Redundant Gate Deletion Soundness):
    If gate `k < C.length` evaluates identically to an earlier reference `repl` (`WireRef.wf k repl`),
    then `deleteGate C k repl` has length `C.length - 1`, preserves `wf`, and preserves the exact
    semantics of every wire reference `r` (under `remapRef k repl`). -/
theorem deleteGate_sound {d : Nat} (C : XORCircuit d) (hwf : C.wf)
    (k : Nat) (hk : k < C.length) (repl : WireRef d) (hrepl : WireRef.wf k repl)
    (heq : ∀ s, evalWireRef C s (.gate k) = evalWireRef C s repl) :
    let C' := deleteGate C k repl
    C'.length = C.length - 1 ∧
    C'.wf ∧
    (∀ r, WireRef.wf C.length r → WireRef.wf C'.length (remapRef k repl r)) ∧
    (∀ s r, WireRef.wf C.length r → evalWireRef C' s (remapRef k repl r) = evalWireRef C s r) := by
  let C' := deleteGate C k repl
  have hlen : C'.length = C.length - 1 := deleteGate_length C k repl hk
  have hwf' : C'.wf := by
    intro j a b hj
    by_cases hjk : j < k
    · rw [deleteGate_getElem?_lt C k j repl hjk hk] at hj
      exact hwf j a b hj
    · rw [deleteGate_getElem?_ge C k j repl (Nat.le_of_not_lt hjk) hk] at hj
      cases hget : C[j + 1]? with
      | none => rw [hget] at hj; cases hj
      | some ab =>
        rcases ab with ⟨a0, b0⟩
        rw [hget] at hj
        simp only [Option.map_some, Option.some.injEq, Prod.mk.injEq] at hj
        rcases hj with ⟨rfl, rfl⟩
        have ⟨ha0, hb0⟩ := hwf (j + 1) a0 b0 hget
        have h1 := remapRef_wf k (j + 1) repl a0 hrepl ha0 (by omega)
        have h2 := remapRef_wf k (j + 1) repl b0 hrepl hb0 (by omega)
        have hsub : j + 1 - 1 = j := by omega
        rw [hsub] at h1 h2
        exact ⟨h1, h2⟩
  have hsem : ∀ s, ∀ m, ∀ j < m, j < C.length →
      evalWireRef C' s (remapRef k repl (.gate j)) = evalWireRef C s (.gate j) := by
    intro s m
    induction m with
    | zero => intro j hj; omega
    | succ m ih =>
      intro j hjm hjc
      have eval_wf : ∀ r, WireRef.wf j r →
          evalWireRef C' s (remapRef k repl r) = evalWireRef C s r := by
        intro r hr
        cases r with
        | zero => rfl
        | inp _ => rfl
        | gate j0 =>
          simp only [WireRef.wf] at hr
          exact ih j0 (by omega) (by omega)
      by_cases hjk : j < k
      · simp only [remapRef, hjk, ↓reduceIte]
        have hgetC : ∃ ab, C[j]? = some ab := by
          cases h : C[j]? with
          | none =>
            have := List.getElem?_eq_none_iff.mp h
            omega
          | some ab => exact ⟨ab, rfl⟩
        rcases hgetC with ⟨⟨a, b⟩, hget⟩
        have ⟨ha, hb⟩ := hwf j a b hget
        have hget' : C'[j]? = some (a, b) := by
          rw [deleteGate_getElem?_lt C k j repl hjk hk, hget]
        rw [evalWireRef_gate C' s j a b hget' ha hb]
        rw [evalWireRef_gate C s j a b hget ha hb]
        have ea : evalWireRef C' s a = evalWireRef C s a := by
          have := eval_wf a ha
          have hrem : remapRef k repl a = a := remapRef_of_lt k repl a (by
            cases a with
            | zero => trivial
            | inp _ => trivial
            | gate j0 => simp only [WireRef.wf] at ha ⊢; omega)
          rw [hrem] at this; exact this
        have eb : evalWireRef C' s b = evalWireRef C s b := by
          have := eval_wf b hb
          have hrem : remapRef k repl b = b := remapRef_of_lt k repl b (by
            cases b with
            | zero => trivial
            | inp _ => trivial
            | gate j0 => simp only [WireRef.wf] at hb ⊢; omega)
          rw [hrem] at this; exact this
        rw [ea, eb]
      · by_cases hjeq : j = k
        · subst hjeq
          simp only [remapRef, Nat.lt_irrefl, ↓reduceIte]
          rw [heq s]
          have hrem := eval_wf repl hrepl
          rw [remapRef_of_lt j repl repl hrepl] at hrem
          exact hrem
        · have hgt : k < j := by omega
          simp only [remapRef, hjk, hjeq, ↓reduceIte]
          have hgetC : ∃ ab, C[j]? = some ab := by
            cases h : C[j]? with
            | none =>
              have := List.getElem?_eq_none_iff.mp h
              omega
            | some ab => exact ⟨ab, rfl⟩
          rcases hgetC with ⟨⟨a, b⟩, hget⟩
          have ⟨ha, hb⟩ := hwf j a b hget
          have hget' : C'[j - 1]? = some (remapRef k repl a, remapRef k repl b) := by
            rw [deleteGate_getElem?_ge C k (j - 1) repl (by omega) hk]
            have hadd : j - 1 + 1 = j := by omega
            rw [hadd, hget]; rfl
          have ha' : WireRef.wf (j - 1) (remapRef k repl a) := remapRef_wf k j repl a hrepl ha hgt
          have hb' : WireRef.wf (j - 1) (remapRef k repl b) := remapRef_wf k j repl b hrepl hb hgt
          rw [evalWireRef_gate C' s (j - 1) (remapRef k repl a) (remapRef k repl b) hget' ha' hb']
          rw [evalWireRef_gate C s j a b hget ha hb]
          rw [eval_wf a ha, eval_wf b hb]
  refine ⟨hlen, hwf', ?_, ?_⟩
  · intro r hr
    rw [hlen]
    exact remapRef_wf k C.length repl r hrepl hr hk
  · intro s r hr
    cases r with
    | zero => rfl
    | inp _ => rfl
    | gate j =>
      simp only [WireRef.wf] at hr
      exact hsem s (j + 1) j (Nat.lt_succ_self j) hr

/-- Maximum element of a nonempty `List Nat`. -/
def listMaxNat : List Nat → Nat
  | [] => 0
  | x :: xs => max x (listMaxNat xs)

theorem le_listMaxNat : ∀ (xs : List Nat) (a : Nat), a ∈ xs → a ≤ listMaxNat xs
  | [], _, h => by cases h
  | x :: xs, a, h => by
    simp only [listMaxNat]
    cases List.mem_cons.mp h with
    | inl heq => subst heq; exact Nat.le_max_left ..
    | inr hmem => exact Nat.le_trans (le_listMaxNat xs a hmem) (Nat.le_max_right ..)

theorem listMaxNat_mem : ∀ (xs : List Nat), xs ≠ [] → listMaxNat xs ∈ xs
  | [], h => absurd rfl h
  | [x], _ => by simp [listMaxNat]
  | x :: y :: xs, _ => by
    simp only [listMaxNat]
    have hrest := listMaxNat_mem (y :: xs) (by simp)
    by_cases hle : x ≤ max y (listMaxNat xs)
    · rw [Nat.max_eq_right hle]
      exact List.mem_cons_of_mem x hrest
    · rw [Nat.max_eq_left (Nat.le_of_not_le hle)]
      exact List.mem_cons_self ..

theorem filter_ne_length_of_nodup_mem (k : Nat) :
    ∀ (xs : List Nat), xs.Nodup → k ∈ xs → (xs.filter (fun x => decide (x ≠ k))).length + 1 = xs.length
  | [], _, h => by cases h
  | x :: xs, hnd, hmem => by
    have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd
    simp only [List.filter_cons, List.length_cons]
    by_cases hxk : x = k
    · subst hxk
      simp only [ne_eq, not_true_eq_false, decide_false, Bool.false_eq_true, ↓reduceIte]
      have hall : xs.filter (fun y => decide (y ≠ x)) = xs := by
        apply List.filter_eq_self.mpr
        intro y hy
        simp only [decide_eq_true_eq]
        intro heq; subst heq; exact hx_not hy
      rw [hall]
    · have hdec : decide (x ≠ k) = true := decide_eq_true hxk
      rw [hdec]
      simp only [↓reduceIte, List.length_cons]
      have hmem' : k ∈ xs := by
        cases List.mem_cons.mp hmem with
        | inl h => exact absurd h.symm hxk
        | inr h => exact h
      have ih := filter_ne_length_of_nodup_mem k xs hxs_nd hmem'
      omega

theorem nodup_filter_of_nodup {α : Type} (p : α → Bool) :
    ∀ (xs : List α), xs.Nodup → (xs.filter p).Nodup
  | [], _ => List.nodup_nil
  | x :: xs, hnd => by
    have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd
    simp only [List.filter_cons]
    cases p x
    · simp only [Bool.false_eq_true, ↓reduceIte]
      exact nodup_filter_of_nodup p xs hxs_nd
    · simp only [↓reduceIte, List.nodup_cons]
      refine ⟨?_, nodup_filter_of_nodup p xs hxs_nd⟩
      intro hmem
      exact hx_not (List.mem_filter.mp hmem).1

/-- Theorem 3.2 (Simultaneous Multi-Gate Descending Deletion):
    Given any duplicate-free list `ks` of redundant gates in a well-formed XOR circuit `C`
    (each `k ∈ ks` has an earlier equivalent wire reference `repl_k` with `WireRef.wf k repl_k`),
    deleting the gates in descending order produces a well-formed circuit `C'` of exact size
    `C.length - ks.length` and a wire map `φ` preserving semantics of EVERY wire of `C`. -/
theorem deleteManyGates {d : Nat} :
    ∀ (m : Nat) (ks : List Nat) (C : XORCircuit d),
      ks.length = m →
      C.wf →
      ks.Nodup →
      (∀ k ∈ ks, k < C.length) →
      (∀ k ∈ ks, ∃ repl : WireRef d, WireRef.wf k repl ∧ ∀ s, evalWireRef C s (.gate k) = evalWireRef C s repl) →
      ∃ (C' : XORCircuit d) (φ : WireRef d → WireRef d),
        C'.wf ∧
        C'.length + ks.length = C.length ∧
        (∀ r, WireRef.wf C.length r → WireRef.wf C'.length (φ r)) ∧
        (∀ s r, WireRef.wf C.length r → evalWireRef C' s (φ r) = evalWireRef C s r)
  | 0, ks, C, hlen, hwf, _, _, _ => by
    cases ks with
    | nil =>
      exact ⟨C, id, hwf, by simp, fun _ hr => hr, fun _ _ _ => rfl⟩
    | cons _ _ => simp at hlen
  | m + 1, ks, C, hlen, hwf, hnd, hlt, hred => by
    have hne : ks ≠ [] := by intro h; subst h; simp at hlen
    let kmax := listMaxNat ks
    have hkmax_mem : kmax ∈ ks := listMaxNat_mem ks hne
    have hkmax_lt : kmax < C.length := hlt kmax hkmax_mem
    have ⟨replMax, hreplMax_wf, hreplMax_eq⟩ := hred kmax hkmax_mem
    have hdel := deleteGate_sound C hwf kmax hkmax_lt replMax hreplMax_wf hreplMax_eq
    let C1 := deleteGate C kmax replMax
    let ks' := ks.filter (fun x => decide (x ≠ kmax))
    have hks'_len : ks'.length = m := by
      have h1 := filter_ne_length_of_nodup_mem kmax ks hnd hkmax_mem
      change ks'.length + 1 = ks.length at h1
      omega
    have hks'_nd : ks'.Nodup := nodup_filter_of_nodup _ ks hnd
    have hks'_lt_kmax : ∀ k ∈ ks', k < kmax := by
      intro k hk
      have ⟨hk_mem, hk_ne⟩ := List.mem_filter.mp hk
      have hle : k ≤ kmax := le_listMaxNat ks k hk_mem
      have hne' : k ≠ kmax := of_decide_eq_true hk_ne
      omega
    have hks'_lt_C1 : ∀ k ∈ ks', k < C1.length := by
      intro k hk
      have h1 := hks'_lt_kmax k hk
      have hlen1 : C1.length = C.length - 1 := hdel.1
      omega
    have hks'_red : ∀ k ∈ ks', ∃ repl : WireRef d, WireRef.wf k repl ∧
        ∀ s, evalWireRef C1 s (.gate k) = evalWireRef C1 s repl := by
      intro k hk
      have hk_mem : k ∈ ks := (List.mem_filter.mp hk).1
      have hk_lt_max : k < kmax := hks'_lt_kmax k hk
      have ⟨repl, hrepl_wf, hrepl_eq⟩ := hred k hk_mem
      refine ⟨repl, hrepl_wf, ?_⟩
      intro s
      have h1 : evalWireRef C1 s (.gate k) = evalWireRef C s (.gate k) := by
        have := hdel.2.2.2 s (.gate k) (hlt k hk_mem)
        have hrem : remapRef kmax replMax (.gate k) = .gate k := by
          simp [remapRef, hk_lt_max]
        rw [hrem] at this; exact this
      have hrepl_lt_max : WireRef.wf kmax repl := by
        cases repl with
        | zero => trivial
        | inp _ => trivial
        | gate j => simp only [WireRef.wf] at hrepl_wf ⊢; omega
      have hrepl_lt_C : WireRef.wf C.length repl := by
        cases repl with
        | zero => trivial
        | inp _ => trivial
        | gate j => simp only [WireRef.wf] at hrepl_wf ⊢; omega
      have h2 : evalWireRef C1 s repl = evalWireRef C s repl := by
        have := hdel.2.2.2 s repl hrepl_lt_C
        rw [remapRef_of_lt kmax replMax repl hrepl_lt_max] at this
        exact this
      rw [h1, h2, hrepl_eq s]
    have ⟨C2, φ2, hC2_wf, hC2_len, hC2_φwf, hC2_sem⟩ :=
      deleteManyGates m ks' C1 hks'_len hdel.2.1 hks'_nd hks'_lt_C1 hks'_red
    refine ⟨C2, fun r => φ2 (remapRef kmax replMax r), hC2_wf, ?_, ?_, ?_⟩
    · have h1 : C1.length = C.length - 1 := hdel.1
      omega
    · intro r hr
      exact hC2_φwf _ (hdel.2.2.1 r hr)
    · intro s r hr
      rw [hC2_sem s _ (hdel.2.2.1 r hr), hdel.2.2.2 s r hr]

/-- Substitute input wire `j` with a zero-gate wire reference `repl` (`.zero` or `.inp p`). -/
def substRef {d : Nat} (j : Fin d) (repl : WireRef d) : WireRef d → WireRef d
  | .zero => .zero
  | .inp i => if i = j then repl else .inp i
  | .gate k => .gate k

def substCircuit {d : Nat} (C : XORCircuit d) (j : Fin d) (repl : WireRef d) : XORCircuit d :=
  C.map (fun p => (substRef j repl p.1, substRef j repl p.2))

theorem substRef_wf {d : Nat} (j : Fin d) (repl : WireRef d) (hrepl : WireRef.wf 0 repl)
    (b : Nat) (r : WireRef d) (hr : WireRef.wf b r) :
    WireRef.wf b (substRef j repl r) := by
  cases r with
  | zero => trivial
  | inp i =>
    unfold substRef
    by_cases h : i = j
    · simp only [h, ↓reduceIte]
      cases repl with
      | zero => trivial
      | inp _ => trivial
      | gate g => simp only [WireRef.wf] at hrepl; omega
    · simp [h, WireRef.wf]
  | gate k => exact hr

/-- Theorem 3.3 (Input Projection / Substitution Soundness):
    Substituting input `j ↦ repl` (where `repl` is `.zero` or `.inp p`) preserves circuit length
    and well-formedness, and evaluates identically to `C` on the projected state
    `s[j ↦ evalWireRef C s repl]`. -/
theorem substCircuit_sound {d : Nat} (C : XORCircuit d) (hwf : C.wf)
    (j : Fin d) (repl : WireRef d) (hrepl : WireRef.wf 0 repl) :
    let C' := substCircuit C j repl
    C'.length = C.length ∧
    C'.wf ∧
    (∀ r, WireRef.wf C.length r → WireRef.wf C'.length (substRef j repl r)) ∧
    (∀ s r, WireRef.wf C.length r →
      evalWireRef C' s (substRef j repl r) =
      evalWireRef C (fun i => if i = j then evalWireRef C s repl else s i) r) := by
  let C' := substCircuit C j repl
  have hlen : C'.length = C.length := by simp [C', substCircuit]
  have hwf' : C'.wf := by
    intro k a b hk
    simp only [C', substCircuit, List.getElem?_map] at hk
    cases hget : C[k]? with
    | none => rw [hget] at hk; cases hk
    | some ab =>
      rcases ab with ⟨a0, b0⟩
      rw [hget] at hk
      simp only [Option.map_some, Option.some.injEq, Prod.mk.injEq] at hk
      rcases hk with ⟨rfl, rfl⟩
      have ⟨ha0, hb0⟩ := hwf k a0 b0 hget
      exact ⟨substRef_wf j repl hrepl k a0 ha0, substRef_wf j repl hrepl k b0 hb0⟩
  have hrepl_eval : ∀ s, evalWireRef C' s repl = evalWireRef C s repl := by
    intro s
    cases repl with
    | zero => rfl
    | inp _ => rfl
    | gate g => simp only [WireRef.wf] at hrepl; omega
  have hsem : ∀ s, ∀ m, ∀ k < m, k < C.length →
      evalWireRef C' s (.gate k) =
      evalWireRef C (fun i => if i = j then evalWireRef C s repl else s i) (.gate k) := by
    intro s m
    induction m with
    | zero => intro k hk; omega
    | succ m ih =>
      intro k hkm hkc
      have hgetC : ∃ ab, C[k]? = some ab := by
        cases h : C[k]? with
        | none => have := List.getElem?_eq_none_iff.mp h; omega
        | some ab => exact ⟨ab, rfl⟩
      rcases hgetC with ⟨⟨a, b⟩, hget⟩
      have ⟨ha, hb⟩ := hwf k a b hget
      have hget' : C'[k]? = some (substRef j repl a, substRef j repl b) := by
        simp [C', substCircuit, List.getElem?_map, hget]
      have ha' := substRef_wf j repl hrepl k a ha
      have hb' := substRef_wf j repl hrepl k b hb
      rw [evalWireRef_gate C' s k _ _ hget' ha' hb']
      rw [evalWireRef_gate C _ k a b hget ha hb]
      have ea : evalWireRef C' s (substRef j repl a) =
          evalWireRef C (fun i => if i = j then evalWireRef C s repl else s i) a := by
        cases a with
        | zero => rfl
        | inp i =>
          unfold substRef
          by_cases hi : i = j
          · subst hi; simp only [↓reduceIte, evalWireRef]; exact hrepl_eval s
          · simp [hi, evalWireRef]
        | gate g =>
          simp only [WireRef.wf] at ha
          exact ih g (by omega) (by omega)
      have eb : evalWireRef C' s (substRef j repl b) =
          evalWireRef C (fun i => if i = j then evalWireRef C s repl else s i) b := by
        cases b with
        | zero => rfl
        | inp i =>
          unfold substRef
          by_cases hi : i = j
          · subst hi; simp only [↓reduceIte, evalWireRef]; exact hrepl_eval s
          · simp [hi, evalWireRef]
        | gate g =>
          simp only [WireRef.wf] at hb
          exact ih g (by omega) (by omega)
      rw [ea, eb]
  refine ⟨hlen, hwf', ?_, ?_⟩
  · intro r hr; rw [hlen]; exact substRef_wf j repl hrepl C.length r hr
  · intro s r hr
    cases r with
    | zero => rfl
    | inp i =>
      unfold substRef
      by_cases hi : i = j
      · subst hi; simp only [↓reduceIte, evalWireRef]; exact hrepl_eval s
      · simp [hi, evalWireRef]
    | gate k =>
      simp only [WireRef.wf] at hr
      exact hsem s (k + 1) k (Nat.lt_succ_self k) hr

/-- If no gate in `C` directly reads input `j`, then NO gate output depends on `s j`. -/
theorem evalWireRef_gate_indep_of_no_use {d : Nat} (C : XORCircuit d) (hwf : C.wf) (j : Fin d)
    (hno : ∀ (k : Nat) (a b : WireRef d), C[k]? = some (a, b) → a ≠ WireRef.inp j ∧ b ≠ WireRef.inp j)
    (s1 s2 : State d) (hagree : ∀ i, i ≠ j → s1 i = s2 i) :
    ∀ (m k : Nat), k < m → k < C.length →
      evalWireRef C s1 (.gate k) = evalWireRef C s2 (.gate k)
  | 0, k, hk, _ => by omega
  | m + 1, k, hkm, hkc => by
    have hgetC : ∃ ab, C[k]? = some ab := by
      cases h : C[k]? with
      | none => have := List.getElem?_eq_none_iff.mp h; omega
      | some ab => exact ⟨ab, rfl⟩
    rcases hgetC with ⟨⟨a, b⟩, hget⟩
    have ⟨ha, hb⟩ := hwf k a b hget
    have ⟨hneA, hneB⟩ := hno k a b hget
    rw [evalWireRef_gate C s1 k a b hget ha hb, evalWireRef_gate C s2 k a b hget ha hb]
    have ea : evalWireRef C s1 a = evalWireRef C s2 a := by
      cases a with
      | zero => rfl
      | inp i =>
        have hne : i ≠ j := fun heq => hneA (by rw [heq])
        exact hagree i hne
      | gate g =>
        simp only [WireRef.wf] at ha
        exact evalWireRef_gate_indep_of_no_use C hwf j hno s1 s2 hagree m g (by omega) (by omega)
    have eb : evalWireRef C s1 b = evalWireRef C s2 b := by
      cases b with
      | zero => rfl
      | inp i =>
        have hne : i ≠ j := fun heq => hneB (by rw [heq])
        exact hagree i hne
      | gate g =>
        simp only [WireRef.wf] at hb
        exact evalWireRef_gate_indep_of_no_use C hwf j hno s1 s2 hagree m g (by omega) (by omega)
    rw [ea, eb]

/-- Restrict a wire reference on `Fin (p + m)` to `Fin p` by mapping inputs `≥ p` to `.zero`. -/
def restrictRef (p m : Nat) : WireRef (p + m) → WireRef p
  | .zero => .zero
  | .inp i => if h : i.val < p then .inp ⟨i.val, h⟩ else .zero
  | .gate k => .gate k

def restrictCircuit (p m : Nat) (C : XORCircuit (p + m)) : XORCircuit p :=
  C.map (fun q => (restrictRef p m q.1, restrictRef p m q.2))

theorem restrictRef_wf (p m b : Nat) (r : WireRef (p + m)) (hr : WireRef.wf b r) :
    WireRef.wf b (restrictRef p m r) := by
  cases r with
  | zero => trivial
  | inp i => unfold restrictRef; by_cases h : i.val < p <;> simp [h, WireRef.wf]
  | gate k => exact hr

theorem restrictCircuit_sound (p m : Nat) (C : XORCircuit (p + m)) (hwf : C.wf) :
    let C' := restrictCircuit p m C
    C'.length = C.length ∧
    C'.wf ∧
    (∀ r, WireRef.wf C.length r → WireRef.wf C'.length (restrictRef p m r)) ∧
    (∀ (s : State p) r, WireRef.wf C.length r →
      evalWireRef C' s (restrictRef p m r) = evalWireRef C (padZero p m s) r) := by
  let C' := restrictCircuit p m C
  have hlen : C'.length = C.length := by simp [C', restrictCircuit]
  have hwf' : C'.wf := by
    intro k a b hk
    simp only [C', restrictCircuit, List.getElem?_map] at hk
    cases hget : C[k]? with
    | none => rw [hget] at hk; cases hk
    | some ab =>
      rcases ab with ⟨a0, b0⟩
      rw [hget] at hk
      simp only [Option.map_some, Option.some.injEq, Prod.mk.injEq] at hk
      rcases hk with ⟨rfl, rfl⟩
      have ⟨ha0, hb0⟩ := hwf k a0 b0 hget
      exact ⟨restrictRef_wf p m k a0 ha0, restrictRef_wf p m k b0 hb0⟩
  have hsem : ∀ (s : State p), ∀ bound k, k < bound → k < C.length →
      evalWireRef C' s (.gate k) = evalWireRef C (padZero p m s) (.gate k) := by
    intro s bound
    induction bound with
    | zero => intro k hk; omega
    | succ bound ih =>
      intro k hkb hkc
      have hgetC : ∃ ab, C[k]? = some ab := by
        cases h : C[k]? with
        | none => have := List.getElem?_eq_none_iff.mp h; omega
        | some ab => exact ⟨ab, rfl⟩
      rcases hgetC with ⟨⟨a, b⟩, hget⟩
      have ⟨ha, hb⟩ := hwf k a b hget
      have hget' : C'[k]? = some (restrictRef p m a, restrictRef p m b) := by
        simp [C', restrictCircuit, List.getElem?_map, hget]
      rw [evalWireRef_gate C' s k _ _ hget' (restrictRef_wf p m k a ha) (restrictRef_wf p m k b hb)]
      rw [evalWireRef_gate C _ k a b hget ha hb]
      have ea : evalWireRef C' s (restrictRef p m a) = evalWireRef C (padZero p m s) a := by
        cases a with
        | zero => rfl
        | inp i => unfold restrictRef padZero; by_cases h : i.val < p <;> simp [h, evalWireRef]
        | gate g => simp only [WireRef.wf] at ha; exact ih g (by omega) (by omega)
      have eb : evalWireRef C' s (restrictRef p m b) = evalWireRef C (padZero p m s) b := by
        cases b with
        | zero => rfl
        | inp i => unfold restrictRef padZero; by_cases h : i.val < p <;> simp [h, evalWireRef]
        | gate g => simp only [WireRef.wf] at hb; exact ih g (by omega) (by omega)
      rw [ea, eb]
  refine ⟨hlen, hwf', ?_, ?_⟩
  · intro r hr; rw [hlen]; exact restrictRef_wf p m C.length r hr
  · intro s r hr
    cases r with
    | zero => rfl
    | inp i => unfold restrictRef padZero; by_cases h : i.val < p <;> simp [h, evalWireRef]
    | gate k => simp only [WireRef.wf] at hr; exact hsem s (k + 1) k (Nat.lt_succ_self k) hr

/-- Theorem 3.4 (Universal `B_G → F_G` XOR Lower-Bound Lift: `D_XOR(B_G) ≥ m + D_XOR(F_G)`):
    If a well-formed XOR circuit `C` over `(z, x₀..x_{n-1}, y₀..y_{m-1})` computes `m` outputs
    `y_e ⊕ f_e(z, x)` where each `f_e : State (n + 1) → Bool` is non-constant on `(z, x)`,
    then there exists a well-formed XOR circuit `C_fg : XORCircuit (n + 1)` computing all
    `f_0, ..., f_{m-1}` with `C_fg.length + m ≤ C.length`. -/
theorem bg_to_fg_xor_lower_bound (n m : Nat)
    (f : Fin m → State (n + 1) → Bool)
    (hf_nonconst : ∀ e : Fin m, ∃ s0 s1 : State (n + 1), f e s0 ≠ f e s1)
    (C : XORCircuit (n + 1 + m)) (hwf : C.wf)
    (out : Fin m → WireRef (n + 1 + m)) (hout_wf : ∀ e, WireRef.wf C.length (out e))
    (hcomp : ∀ (s : State (n + 1 + m)) (e : Fin m),
      evalWireRef C s (out e) = xor (s ⟨n + 1 + e.val, by omega⟩) (f e (fun i => s ⟨i.val, by omega⟩))) :
    ∃ (C_fg : XORCircuit (n + 1)) (out_fg : Fin m → WireRef (n + 1)),
      C_fg.wf ∧
      C_fg.length + m ≤ C.length ∧
      (∀ e, WireRef.wf C_fg.length (out_fg e)) ∧
      (∀ (s : State (n + 1)) (e : Fin m), evalWireRef C_fg s (out_fg e) = f e s) := by
  have hstep : ∀ k, k ≤ m →
      ∃ (Ck : XORCircuit (n + 1 + m)) (outk : Fin m → WireRef (n + 1 + m)),
        Ck.wf ∧
        Ck.length + k ≤ C.length ∧
        (∀ e, WireRef.wf Ck.length (outk e)) ∧
        (∀ (s : State (n + 1 + m)) (e : Fin m),
          evalWireRef Ck s (outk e) =
            if e.val < k then f e (fun i => s ⟨i.val, by omega⟩)
            else xor (s ⟨n + 1 + e.val, by omega⟩) (f e (fun i => s ⟨i.val, by omega⟩))) := by
    intro k
    induction k with
    | zero =>
      intro _
      refine ⟨C, out, hwf, by omega, hout_wf, ?_⟩
      intro s e
      simp [hcomp s e]
    | succ k ih =>
      intro hk_le
      have ⟨Ck, outk, hCkwf, hCklen, houtkwf, hCkcomp⟩ := ih (by omega)
      let ek : Fin m := ⟨k, by omega⟩
      let yk : Fin (n + 1 + m) := ⟨n + 1 + k, by omega⟩
      -- Show `outk ek` must be a gate (cannot be `.zero` or `.inp i`)
      have hout_is_gate : ∃ g0, outk ek = .gate g0 := by
        cases hok : outk ek with
        | zero =>
          let sA : State (n + 1 + m) := fun _ => false
          let sB : State (n + 1 + m) := fun i => decide (i = yk)
          have hA := hCkcomp sA ek
          have hB := hCkcomp sB ek
          rw [hok] at hA hB
          simp only [ek, Nat.lt_irrefl, ↓reduceIte, evalWireRef] at hA hB
          have hsame : (fun i : Fin (n + 1) => sA ⟨i.val, by omega⟩) =
              (fun i : Fin (n + 1) => sB ⟨i.val, by omega⟩) := by
            funext i
            have hne : (⟨i.val, by omega⟩ : Fin (n + 1 + m)) ≠ yk := by
              intro heq; have := congrArg Fin.val heq; dsimp [yk] at this; omega
            simp [sA, sB, hne]
          rw [← hsame] at hB
          have hyA : sA ⟨n + 1 + k, by omega⟩ = false := rfl
          have hyB : sB ⟨n + 1 + k, by omega⟩ = true := by simp [sB, yk]
          rw [hyA] at hA; rw [hyB] at hB
          have heq := hA.symm.trans hB
          cases hf : f ek (fun i => sA ⟨i.val, by omega⟩) <;> rw [hf] at heq <;> cases heq
        | inp idx =>
          by_cases hidx : idx = yk
          · subst hidx
            rcases hf_nonconst ek with ⟨s0, s1, hne⟩
            have h0 := hCkcomp (padZero (n + 1) m s0) ek
            have h1 := hCkcomp (padZero (n + 1) m s1) ek
            rw [hok] at h0 h1
            simp only [ek, yk, Nat.lt_irrefl, ↓reduceIte, evalWireRef] at h0 h1
            have hy0 : padZero (n + 1) m s0 ⟨n + 1 + k, by omega⟩ = false := by
              unfold padZero; dsimp
              have hge : ¬ (n + 1 + k < n + 1) := by omega
              simp [hge]
            have hy1 : padZero (n + 1) m s1 ⟨n + 1 + k, by omega⟩ = false := by
              unfold padZero; dsimp
              have hge : ¬ (n + 1 + k < n + 1) := by omega
              simp [hge]
            have hr0 : (fun i : Fin (n + 1) => padZero (n + 1) m s0 ⟨i.val, by omega⟩) = s0 := by
              funext i; unfold padZero; simp [i.isLt]
            have hr1 : (fun i : Fin (n + 1) => padZero (n + 1) m s1 ⟨i.val, by omega⟩) = s1 := by
              funext i; unfold padZero; simp [i.isLt]
            rw [hy0, hr0] at h0
            rw [hy1, hr1] at h1
            simp only [Bool.false_xor] at h0 h1
            exact False.elim (hne (h0.symm.trans h1))
          · let sA : State (n + 1 + m) := fun _ => false
            let sB : State (n + 1 + m) := fun i => decide (i = yk)
            have hA := hCkcomp sA ek
            have hB := hCkcomp sB ek
            rw [hok] at hA hB
            simp only [ek, Nat.lt_irrefl, ↓reduceIte, evalWireRef] at hA hB
            have hsame : (fun i : Fin (n + 1) => sA ⟨i.val, by omega⟩) =
                (fun i : Fin (n + 1) => sB ⟨i.val, by omega⟩) := by
              funext i
              have hne : (⟨i.val, by omega⟩ : Fin (n + 1 + m)) ≠ yk := by
                intro heq; have := congrArg Fin.val heq; dsimp [yk] at this; omega
              simp [sA, sB, hne]
            rw [← hsame] at hB
            have hidx_b : sB idx = false := by simp [sB, hidx]
            have hyB : sB ⟨n + 1 + k, by omega⟩ = true := by simp [sB, yk]
            rw [hidx_b, hyB] at hB
            have heq := hA.symm.trans hB
            cases hf : f ek (fun i => sA ⟨i.val, by omega⟩) <;> rw [hf] at heq <;> cases heq
        | gate g0 => exact ⟨g0, rfl⟩
      rcases hout_is_gate with ⟨g0, hg0⟩
      -- There MUST exist some gate `j0 < Ck.length` directly reading `.inp yk`
      have hex_use : ∃ (j0 : Nat) (a b : WireRef (n + 1 + m)),
          Ck[j0]? = some (a, b) ∧ (a = WireRef.inp yk ∨ b = WireRef.inp yk) := by
        apply Classical.byContradiction
        intro hno
        have hno' : ∀ (j : Nat) (a b : WireRef (n + 1 + m)),
            Ck[j]? = some (a, b) → a ≠ WireRef.inp yk ∧ b ≠ WireRef.inp yk := by
          intro j a b hj
          exact ⟨fun ha => hno ⟨j, a, b, hj, Or.inl ha⟩, fun hb => hno ⟨j, a, b, hj, Or.inr hb⟩⟩
        let sA : State (n + 1 + m) := fun _ => false
        let sB : State (n + 1 + m) := fun i => decide (i = yk)
        have hg0_lt : g0 < Ck.length := by have := houtkwf ek; rw [hg0] at this; exact this
        have hindep := evalWireRef_gate_indep_of_no_use Ck hCkwf yk hno' sA sB
          (fun i hi => by simp [sA, sB, hi]) (g0 + 1) g0 (Nat.lt_succ_self g0) hg0_lt
        have hA := hCkcomp sA ek
        have hB := hCkcomp sB ek
        rw [hg0] at hA hB
        simp only [ek, Nat.lt_irrefl, ↓reduceIte] at hA hB
        have hsame : (fun i : Fin (n + 1) => sA ⟨i.val, by omega⟩) =
            (fun i : Fin (n + 1) => sB ⟨i.val, by omega⟩) := by
          funext i
          have hne : (⟨i.val, by omega⟩ : Fin (n + 1 + m)) ≠ yk := by
            intro heq; have := congrArg Fin.val heq; dsimp [yk] at this; omega
          simp [sA, sB, hne]
        rw [← hsame] at hB
        rw [hindep] at hA
        have hyA : sA ⟨n + 1 + k, by omega⟩ = false := rfl
        have hyB : sB ⟨n + 1 + k, by omega⟩ = true := by simp [sB, yk]
        rw [hyA] at hA; rw [hyB] at hB
        have heq := hA.symm.trans hB
        cases hf : f ek (fun i => sA ⟨i.val, by omega⟩) <;> rw [hf] at heq <;> cases heq
      rcases hex_use with ⟨j0, a0, b0, hj0, huse⟩
      have hj0_lt : j0 < Ck.length := by
        cases Decidable.em (j0 < Ck.length) with
        | inl h => exact h
        | inr hge => rw [List.getElem?_eq_none (Nat.le_of_not_lt hge)] at hj0; cases hj0
      -- Step 1: substitute `yk := .zero`
      have hsub := substCircuit_sound Ck hCkwf yk .zero trivial
      let Csub := substCircuit Ck yk .zero
      -- In `Csub`, gate `j0` has one operand `.zero`!
      have hj0_sub : Csub[j0]? = some (substRef yk .zero a0, substRef yk .zero b0) := by
        simp [Csub, substCircuit, List.getElem?_map, hj0]
      have ⟨ha0_wf, hb0_wf⟩ := hCkwf j0 a0 b0 hj0
      have ha0'_wf := substRef_wf yk .zero trivial j0 a0 ha0_wf
      have hb0'_wf := substRef_wf yk .zero trivial j0 b0 hb0_wf
      have hred_j0 : ∃ repl, WireRef.wf j0 repl ∧
          ∀ s, evalWireRef Csub s (.gate j0) = evalWireRef Csub s repl := by
        cases huse with
        | inl ha =>
          refine ⟨substRef yk .zero b0, hb0'_wf, ?_⟩
          intro s
          rw [evalWireRef_gate Csub s j0 _ _ hj0_sub ha0'_wf hb0'_wf]
          rw [ha]; simp [substRef, evalWireRef]
        | inr hb =>
          refine ⟨substRef yk .zero a0, ha0'_wf, ?_⟩
          intro s
          rw [evalWireRef_gate Csub s j0 _ _ hj0_sub ha0'_wf hb0'_wf]
          rw [hb]; simp [substRef, evalWireRef]
      rcases hred_j0 with ⟨repl0, hrepl0_wf, hrepl0_eq⟩
      -- Step 2: delete redundant gate `j0` from `Csub`
      have hj0_sub_lt : j0 < Csub.length := by rw [hsub.1]; exact hj0_lt
      have hdel := deleteGate_sound Csub hsub.2.1 j0 hj0_sub_lt repl0 hrepl0_wf hrepl0_eq
      let Cnext := deleteGate Csub j0 repl0
      let outNext : Fin m → WireRef (n + 1 + m) := fun e => remapRef j0 repl0 (substRef yk .zero (outk e))
      refine ⟨Cnext, outNext, hdel.2.1, ?_, ?_, ?_⟩
      · have h1 : Cnext.length = Csub.length - 1 := hdel.1
        have h2 : Csub.length = Ck.length := hsub.1
        omega
      · intro e
        exact hdel.2.2.1 _ (hsub.2.2.1 (outk e) (houtkwf e))
      · intro s e
        dsimp only [outNext]
        rw [hdel.2.2.2 s _ (hsub.2.2.1 (outk e) (houtkwf e))]
        rw [hsub.2.2.2 s (outk e) (houtkwf e)]
        rw [hCkcomp _ e]
        have hprefix : (fun i : Fin (n + 1) =>
            (fun idx : Fin (n + 1 + m) => if idx = yk then evalWireRef Ck s .zero else s idx) ⟨i.val, by omega⟩) =
            (fun i : Fin (n + 1) => s ⟨i.val, by omega⟩) := by
          funext i
          have hne : (⟨i.val, by omega⟩ : Fin (n + 1 + m)) ≠ yk := by
            intro heq; have := congrArg Fin.val heq; dsimp [yk] at this; omega
          simp [hne]
        rw [hprefix]
        by_cases he_lt : e.val < k
        · have he_lt' : e.val < k + 1 := by omega
          simp [he_lt, he_lt']
        · by_cases he_eq : e.val = k
          · have he_lt' : e.val < k + 1 := by omega
            have hyeq : (⟨n + 1 + e.val, by omega⟩ : Fin (n + 1 + m)) = yk := Fin.ext (by dsimp [yk]; omega)
            simp [he_lt, he_lt', hyeq, evalWireRef]
          · have he_nlt' : ¬ (e.val < k + 1) := by omega
            have hyne : (⟨n + 1 + e.val, by omega⟩ : Fin (n + 1 + m)) ≠ yk := by
              intro heq; have := congrArg Fin.val heq; dsimp [yk] at this; omega
            simp [he_lt, he_nlt', hyne]
  have ⟨Cm, outm, hCmwf, hCmlen, houtmwf, hCmcomp⟩ := hstep m (Nat.le_refl m)
  have hres := restrictCircuit_sound (n + 1) m Cm hCmwf
  refine ⟨restrictCircuit (n + 1) m Cm, fun e => restrictRef (n + 1) m (outm e),
          hres.2.1, by rw [hres.1]; exact hCmlen,
          fun e => hres.2.2.1 (outm e) (houtmwf e), ?_⟩
  intro s e
  rw [hres.2.2.2 s (outm e) (houtmwf e), hCmcomp (padZero (n + 1) m s) e]
  simp only [e.isLt, ↓reduceIte]
  have hpad : (fun i : Fin (n + 1) => padZero (n + 1) m s ⟨i.val, by omega⟩) = s := by
    funext i; unfold padZero; simp [i.isLt]
  rw [hpad]

/-! ============================================================================
    SECTION 4: Complete Boyar–Matthews–Peralta / Pavlogiannis Lemma 3
               Localized Gate Elimination (`D_XOR(F_G) = m + τ(G)`)
    ============================================================================ -/

/-- Edge linear form `z ⊕ x_u ⊕ x_v` over `(z, x₀, ..., x_{n-1})`. -/
def edgeForm (n : Nat) (u v : Fin n) (s : State (n + 1)) : Bool :=
  xor (s ⟨0, by omega⟩) (xor (s ⟨1 + u.val, by omega⟩) (s ⟨1 + v.val, by omega⟩))

/-- Basis vector `e_idx ∈ 𝔽₂^d` with `1` only at coordinate `idx`. -/
def basisState {d : Nat} (idx : Fin d) : State d :=
  fun i => decide (i = idx)

theorem edgeForm_basis_z (n : Nat) (u v : Fin n) :
    edgeForm n u v (basisState ⟨0, by omega⟩) = true := by
  unfold edgeForm basisState
  have hu : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) ≠ ⟨0, by omega⟩ := by
    intro h; have := congrArg Fin.val h; dsimp at this; omega
  have hv : (⟨1 + v.val, by omega⟩ : Fin (n + 1)) ≠ ⟨0, by omega⟩ := by
    intro h; have := congrArg Fin.val h; dsimp at this; omega
  simp only [hu, hv, decide_true, decide_false, Bool.xor_false]

theorem edgeForm_basis_x (n : Nat) (u v x : Fin n) (huv : u ≠ v) :
    edgeForm n u v (basisState ⟨1 + x.val, by omega⟩) = decide (x = u ∨ x = v) := by
  unfold edgeForm basisState
  have hz : (⟨0, by omega⟩ : Fin (n + 1)) ≠ ⟨1 + x.val, by omega⟩ := by
    intro h; have := congrArg Fin.val h; dsimp at this; omega
  have hu_iff : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) = ⟨1 + x.val, by omega⟩ ↔ x = u := by
    constructor
    · intro h; apply Fin.ext; have := congrArg Fin.val h; dsimp at this; omega
    · intro h; subst h; rfl
  have hv_iff : (⟨1 + v.val, by omega⟩ : Fin (n + 1)) = ⟨1 + x.val, by omega⟩ ↔ x = v := by
    constructor
    · intro h; apply Fin.ext; have := congrArg Fin.val h; dsimp at this; omega
    · intro h; subst h; rfl
  simp only [hz, decide_false, Bool.false_xor]
  by_cases hxu : x = u
  · subst hxu
    have hxv : ¬ (x = v) := huv
    have h1 : (⟨1 + x.val, by omega⟩ : Fin (n + 1)) = ⟨1 + x.val, by omega⟩ := rfl
    have h2 : (⟨1 + v.val, by omega⟩ : Fin (n + 1)) ≠ ⟨1 + x.val, by omega⟩ := fun h => hxv (hv_iff.mp h)
    simp [h1, h2]
  · by_cases hxv : x = v
    · subst hxv
      have h1 : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) ≠ ⟨1 + x.val, by omega⟩ := fun h => hxu (hu_iff.mp h)
      have h2 : (⟨1 + x.val, by omega⟩ : Fin (n + 1)) = ⟨1 + x.val, by omega⟩ := rfl
      simp [h1, h2]
    · have h1 : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) ≠ ⟨1 + x.val, by omega⟩ := fun h => hxu (hu_iff.mp h)
      have h2 : (⟨1 + v.val, by omega⟩ : Fin (n + 1)) ≠ ⟨1 + x.val, by omega⟩ := fun h => hxv (hv_iff.mp h)
      simp [h1, h2, hxu, hxv]

theorem edgeForm_ne_const_false (n : Nat) (u v : Fin n) :
    ¬ (∀ s, false = edgeForm n u v s) := by
  intro h
  have h1 := h (basisState ⟨0, by omega⟩)
  rw [edgeForm_basis_z] at h1
  cases h1

theorem edgeForm_ne_inp (n : Nat) (u v : Fin n) (huv : u ≠ v) (idx : Fin (n + 1)) :
    ¬ (∀ s, s idx = edgeForm n u v s) := by
  intro h
  have h0 := h (basisState ⟨0, by omega⟩)
  rw [edgeForm_basis_z] at h0
  have hidx0 : idx = ⟨0, by omega⟩ := by
    unfold basisState at h0
    exact of_decide_eq_true h0
  subst hidx0
  have hu := h (basisState ⟨1 + u.val, by omega⟩)
  rw [edgeForm_basis_x n u v u huv] at hu
  have hne : (⟨0, by omega⟩ : Fin (n + 1)) ≠ ⟨1 + u.val, by omega⟩ := by
    intro heq; have := congrArg Fin.val heq; dsimp at this; omega
  simp only [basisState, hne, decide_false, true_or, decide_true] at hu
  cases hu

/-- A single gate at index 0 (only reading inputs or `zero`) has support size `≤ 2`
    and therefore can NEVER equal a weight-3 edge form `z ⊕ x_u ⊕ x_v` (`u ≠ v`). -/
theorem edgeForm_ne_gate0 (n : Nat) (u v : Fin n) (huv : u ≠ v)
    (C : XORCircuit (n + 1)) (hwf : C.wf) :
    ¬ (∀ s, evalWireRef C s (.gate 0) = edgeForm n u v s) := by
  intro h
  cases h0 : C[0]? with
  | none =>
    have hf : ∀ s, evalWireRef C s (.gate 0) = false := fun s => by
      simp [evalWireRef, evalWireRefFuel, h0]
    exact edgeForm_ne_const_false n u v (fun s => (hf s).symm.trans (h s))
  | some ab =>
    rcases ab with ⟨a, b⟩
    have ⟨ha, hb⟩ := hwf 0 a b h0
    have hgate : ∀ s, xor (evalWireRef C s a) (evalWireRef C s b) = edgeForm n u v s := fun s => by
      rw [← evalWireRef_gate C s 0 a b h0 ha hb]; exact h s
    cases a with
    | gate ga => simp only [WireRef.wf] at ha; omega
    | zero =>
      cases b with
      | gate gb => simp only [WireRef.wf] at hb; omega
      | zero => exact edgeForm_ne_const_false n u v (fun s => by simpa [evalWireRef] using hgate s)
      | inp ib => exact edgeForm_ne_inp n u v huv ib (fun s => by simpa [evalWireRef] using hgate s)
    | inp ia =>
      cases b with
      | gate gb => simp only [WireRef.wf] at hb; omega
      | zero => exact edgeForm_ne_inp n u v huv ia (fun s => by simpa [evalWireRef] using hgate s)
      | inp ib =>
        -- Three distinct basis vectors `p0 = 0`, `pu = 1+u`, `pv = 1+v` all evaluate to `true`;
        -- by pigeonhole, at least one of `{p0, pu, pv}` differs from both `ia` and `ib`!
        let p0 : Fin (n + 1) := ⟨0, by omega⟩
        let pu : Fin (n + 1) := ⟨1 + u.val, by omega⟩
        let pv : Fin (n + 1) := ⟨1 + v.val, by omega⟩
        have hp0u : p0 ≠ pu := by intro heq; have := congrArg Fin.val heq; dsimp [p0, pu] at this; omega
        have hp0v : p0 ≠ pv := by intro heq; have := congrArg Fin.val heq; dsimp [p0, pv] at this; omega
        have hpuv : pu ≠ pv := by
          intro heq; apply huv; apply Fin.ext; have := congrArg Fin.val heq; dsimp [pu, pv] at this; omega
        have h_eval_false : ∀ p : Fin (n + 1), ia ≠ p → ib ≠ p → edgeForm n u v (basisState p) = false := by
          intro p h1 h2
          have := hgate (basisState p)
          simp only [evalWireRef, basisState, h1, h2, decide_false, Bool.xor_false] at this
          exact this.symm
        by_cases h1 : ia = p0 ∨ ib = p0
        · by_cases h2 : ia = pu ∨ ib = pu
          · have h3a : ia ≠ pv := by
              rcases h1 with rfl | rfl <;> rcases h2 with h2' | h2'
              · exact hp0v
              · exact hp0v
              · exact h2' ▸ hpuv
              · exact absurd h2' hp0u
            have h3b : ib ≠ pv := by
              rcases h1 with h1' | rfl <;> rcases h2 with h2' | h2'
              · exact absurd (h1'.symm.trans h2') hp0u
              · exact h2' ▸ hpuv
              · exact hp0v
              · exact hp0v
            have hf := h_eval_false pv h3a h3b
            rw [edgeForm_basis_x n u v v huv] at hf
            simp at hf
          · have h2a : ia ≠ pu := fun heq => h2 (Or.inl heq)
            have h2b : ib ≠ pu := fun heq => h2 (Or.inr heq)
            have hf := h_eval_false pu h2a h2b
            rw [edgeForm_basis_x n u v u huv] at hf
            simp at hf
        · have h1a : ia ≠ p0 := fun heq => h1 (Or.inl heq)
          have h1b : ib ≠ p0 := fun heq => h1 (Or.inr heq)
          have hf := h_eval_false p0 h1a h1b
          rw [edgeForm_basis_z] at hf
          cases hf

/-- Distinct unordered edges `(u₁, v₁)` and `(u₂, v₂)` (`u₁ < v₁`, `u₂ < v₂`) produce
    distinct edge linear forms. -/
theorem edgeForm_inj (n : Nat) (u1 v1 u2 v2 : Fin n)
    (h1 : u1.val < v1.val) (h2 : u2.val < v2.val)
    (heq : ∀ s, edgeForm n u1 v1 s = edgeForm n u2 v2 s) :
    u1 = u2 ∧ v1 = v2 := by
  have hne1 : u1 ≠ v1 := fun h => by subst h; omega
  have hne2 : u2 ≠ v2 := fun h => by subst h; omega
  have hu1 := heq (basisState ⟨1 + u1.val, by omega⟩)
  rw [edgeForm_basis_x n u1 v1 u1 hne1, edgeForm_basis_x n u2 v2 u1 hne2] at hu1
  have hv1 := heq (basisState ⟨1 + v1.val, by omega⟩)
  rw [edgeForm_basis_x n u1 v1 v1 hne1, edgeForm_basis_x n u2 v2 v1 hne2] at hv1
  simp only [true_or, decide_true] at hu1
  simp only [or_true, decide_true] at hv1
  have hu1_in : u1 = u2 ∨ u1 = v2 := of_decide_eq_true hu1.symm
  have hv1_in : v1 = u2 ∨ v1 = v2 := of_decide_eq_true hv1.symm
  rcases hu1_in with rfl | rfl <;> rcases hv1_in with hvv | rfl
  · subst hvv; omega
  · exact ⟨rfl, rfl⟩
  · subst hvv; omega
  · omega

def sumNat (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => sumNat f k + f k

theorem sumNat_congr {f g : Nat → Nat} :
    ∀ k, (∀ i, i < k → f i = g i) → sumNat f k = sumNat g k
  | 0, _ => rfl
  | k + 1, h => by
    simp only [sumNat]
    rw [sumNat_congr k (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem sumNat_add (f g : Nat → Nat) :
    ∀ k, sumNat (fun i => f i + g i) k = sumNat f k + sumNat g k
  | 0 => rfl
  | k + 1 => by
    simp only [sumNat]
    rw [sumNat_add f g k]
    omega

theorem sumNat_zero : ∀ k, sumNat (fun _ => 0) k = 0
  | 0 => rfl
  | k + 1 => by simp [sumNat, sumNat_zero k]

theorem sumNat_eq_zero_iff (f : Nat → Nat) :
    ∀ k, sumNat f k = 0 ↔ ∀ i, i < k → f i = 0
  | 0 => by simp [sumNat]
  | k + 1 => by
    simp only [sumNat]
    rw [Nat.add_eq_zero_iff, sumNat_eq_zero_iff f k]
    constructor
    · intro ⟨h1, h2⟩ i hi
      by_cases heq : i = k
      · subst heq; exact h2
      · exact h1 i (by omega)
    · intro h
      exact ⟨fun i hi => h i (Nat.lt_succ_of_lt hi), h k (Nat.lt_succ_self k)⟩

theorem countNat_eq_zero_iff (p : Nat → Bool) :
    ∀ k, countNat p k = 0 ↔ ∀ i, i < k → p i = false
  | 0 => by simp [countNat]
  | k + 1 => by
    simp only [countNat]
    constructor
    · intro h i hi
      have ⟨h1, h2⟩ : countNat p k = 0 ∧ (if p k = true then 1 else 0) = 0 :=
        Nat.add_eq_zero_iff.mp h
      by_cases heq : i = k
      · subst heq; cases hp : p i
        · rfl
        · rw [hp] at h2; simp at h2
      · exact (countNat_eq_zero_iff p k).mp h1 i (by omega)
    · intro h
      have h1 : countNat p k = 0 := (countNat_eq_zero_iff p k).mpr (fun i hi => h i (Nat.lt_succ_of_lt hi))
      have h2 : p k = false := h k (Nat.lt_succ_self k)
      rw [h1, h2]; rfl

/-- Exact undirected edge count `|E(G)| = ∑_{0 ≤ u < v < n} [G.adj u v]`. -/
def graphEdgeCount {n : Nat} (G : SimpleGraph n) : Nat :=
  sumNat (fun u =>
    if hu : u < n then
      countNat (fun v =>
        if hv : v < n then decide (u < v) && G.adj ⟨u, hu⟩ ⟨v, hv⟩ else false) n
    else 0) n

/-- Degree of vertex `u` in `G`. -/
def vertexDeg {n : Nat} (G : SimpleGraph n) (u : Fin n) : Nat :=
  countNat (fun v => if hv : v < n then G.adj u ⟨v, hv⟩ else false) n

/-- Common-neighbor count `|N_G(u) ∩ N_G(v)|`. -/
def commonDeg {n : Nat} (G : SimpleGraph n) (u v : Fin n) : Nat :=
  countNat (fun w => if hw : w < n then G.adj u ⟨w, hw⟩ && G.adj v ⟨w, hw⟩ else false) n

/-- Delete all edges incident to vertex `u`. -/
def delVertex {n : Nat} (G : SimpleGraph n) (u : Fin n) : SimpleGraph n where
  adj a b := if a = u ∨ b = u then false else G.adj a b
  symm a b := by
    by_cases ha : a = u <;> by_cases hb : b = u <;> simp [ha, hb, G.symm]
  loopless a := by
    by_cases ha : a = u <;> simp [ha, G.loopless]

/-- Merge vertex `u` into `v` (`u ≠ v`): delete `u` and redirect all neighbors `w ≠ v` of `u` to `v`. -/
def mergeVertex {n : Nat} (G : SimpleGraph n) (u v : Fin n) : SimpleGraph n where
  adj a b :=
    if a = u ∨ b = u then false
    else if a = b then false
    else if a = v then G.adj v b || G.adj u b
    else if b = v then G.adj a v || G.adj a u
    else G.adj a b
  symm a b := by
    by_cases hau : a = u <;> by_cases hbu : b = u
    · simp [hau, hbu]
    · simp [hau, hbu]
    · simp [hau, hbu]
    · by_cases hab : a = b
      · subst hab; simp [hau]
      · have hba : b ≠ a := Ne.symm hab
        by_cases hav : a = v <;> by_cases hbv : b = v
        · subst hav; subst hbv; exact absurd rfl hab
        · subst hav; simp [hau, hbu, hab, hba, G.symm]
        · subst hbv; simp [hau, hbu, hab, hba, G.symm]
        · simp [hau, hbu, hab, hba, hav, hbv, G.symm]
  loopless a := by
    by_cases hau : a = u <;> simp [hau]

/-- Insert vertex `u` into vertex-cover indicator `S`. -/
def insertVertex {n : Nat} (u : Fin n) (S : Fin n → Bool) : Fin n → Bool :=
  fun x => if x = u then true else S x

theorem cardFin_insertVertex_le {n : Nat} (u : Fin n) (S : Fin n → Bool) :
    cardFin (insertVertex u S) ≤ cardFin S + 1 := by
  unfold cardFin
  suffices ∀ k, countNat (fun i => if h : i < n then insertVertex u S ⟨i, h⟩ else false) k ≤
      countNat (fun i => if h : i < n then S ⟨i, h⟩ else false) k + if u.val < k then 1 else 0 by
    have h := this n
    simp only [u.isLt, ↓reduceIte] at h
    exact h
  intro k
  induction k with
  | zero => simp [countNat]
  | succ k ih =>
    simp only [countNat]
    by_cases hku : k = u.val
    · subst hku
      have hnot : ¬ (u.val < u.val) := Nat.lt_irrefl _
      have hlt : u.val < u.val + 1 := Nat.lt_succ_self _
      have huf : (⟨u.val, u.isLt⟩ : Fin n) = u := Fin.ext rfl
      simp only [hnot, hlt, u.isLt, ↓reduceIte, ↓reduceDIte, huf, Nat.add_zero] at ih ⊢
      have hins : insertVertex u S u = true := by simp [insertVertex]
      rw [hins]
      cases S u <;> simp only [↓reduceIte, Bool.false_eq_true] <;> omega
    · have hsame : (if h : k < n then insertVertex u S ⟨k, h⟩ else false) =
          (if h : k < n then S ⟨k, h⟩ else false) := by
        by_cases hk : k < n
        · have hne : (⟨k, hk⟩ : Fin n) ≠ u := fun heq => hku (congrArg Fin.val heq)
          simp [hk, insertVertex, hne]
        · simp [hk]
      have hite : (if (if h : k < n then insertVertex u S ⟨k, h⟩ else false) = true then 1 else 0) =
          (if (if h : k < n then S ⟨k, h⟩ else false) = true then 1 else 0) := by
        by_cases hb : (if h : k < n then S ⟨k, h⟩ else false) = true
        · have ha : (if h : k < n then insertVertex u S ⟨k, h⟩ else false) = true := hsame.trans hb
          simp [ha, hb]
        · have ha : ¬ ((if h : k < n then insertVertex u S ⟨k, h⟩ else false) = true) := fun h => hb (hsame.symm.trans h)
          simp [ha, hb]
      rw [hite]
      by_cases hult : u.val < k
      · have hult' : u.val < k + 1 := by omega
        simp only [hult, hult', ↓reduceIte] at ih ⊢
        omega
      · have hult' : ¬ (u.val < k + 1) := by omega
        simp only [hult, hult', ↓reduceIte] at ih ⊢
        omega

theorem cover_lift_delVertex {n : Nat} (G : SimpleGraph n) (u : Fin n) (S' : Fin n → Bool)
    (hS' : IsVertexCover (delVertex G u) S') :
    IsVertexCover G (insertVertex u S') := by
  intro a b hab
  by_cases ha : a = u
  · left; simp [insertVertex, ha]
  · by_cases hb : b = u
    · right; simp [insertVertex, hb]
    · have hab' : (delVertex G u).adj a b = true := by simp [delVertex, ha, hb, hab]
      cases hS' a b hab' with
      | inl h => left; simp [insertVertex, ha, h]
      | inr h => right; simp [insertVertex, hb, h]

theorem cover_lift_mergeVertex {n : Nat} (G : SimpleGraph n) (u v : Fin n) (S' : Fin n → Bool)
    (hS' : IsVertexCover (mergeVertex G u v) S') :
    IsVertexCover G (insertVertex u S') := by
  intro a b hab
  by_cases ha : a = u
  · left; simp [insertVertex, ha]
  · by_cases hb : b = u
    · right; simp [insertVertex, hb]
    · have hne : a ≠ b := by intro h; subst h; rw [G.loopless] at hab; cases hab
      have hab' : (mergeVertex G u v).adj a b = true := by
        unfold mergeVertex; dsimp
        simp only [ha, hb, or_self, ↓reduceIte, hne]
        by_cases hav : a = v
        · subst hav; simp [hab]
        · by_cases hbv : b = v
          · subst hbv; simp [hav, hab]
          · simp [hav, hbv, hab]
      cases hS' a b hab' with
      | inl h => left; simp [insertVertex, ha, h]
      | inr h => right; simp [insertVertex, hb, h]

/-- Exact sum decomposition helper: `countNat p n = countNat (p ∧ q) n + countNat (p ∧ ¬q) n`. -/
theorem countNat_partition (p q : Nat → Bool) :
    ∀ k, countNat p k =
      countNat (fun i => p i && q i) k + countNat (fun i => p i && !(q i)) k
  | 0 => rfl
  | k + 1 => by
    simp only [countNat]
    rw [countNat_partition p q k]
    by_cases hp : p k = true <;> by_cases hq : q k = true <;> simp [hp, hq] <;> omega

/-- Exact double-sum swap over a single vertex `u`:
    `∑_{a < n} [a < u ∧ G.adj a u] + ∑_{b < n} [u < b ∧ G.adj u b] = vertexDeg G u`. -/
theorem sumNat_lt_gt_eq_deg {n : Nat} (G : SimpleGraph n) (u : Fin n) :
    sumNat (fun a => if ha : a < n then
      if a < u.val && G.adj ⟨a, ha⟩ u then 1 else 0 else 0) n +
    countNat (fun b => if hb : b < n then decide (u.val < b) && G.adj u ⟨b, hb⟩ else false) n =
    vertexDeg G u := by
  have h1 : sumNat (fun a => if ha : a < n then
      if a < u.val && G.adj ⟨a, ha⟩ u then 1 else 0 else 0) n =
      countNat (fun a => if ha : a < n then decide (a < u.val) && G.adj u ⟨a, ha⟩ else false) n := by
    suffices ∀ k, sumNat (fun a => if ha : a < n then
        if a < u.val && G.adj ⟨a, ha⟩ u then 1 else 0 else 0) k =
        countNat (fun a => if ha : a < n then decide (a < u.val) && G.adj u ⟨a, ha⟩ else false) k by
      exact this n
    intro k
    induction k with
    | zero => rfl
    | succ k ih =>
      simp only [sumNat, countNat, ih]
      by_cases hk : k < n
      · simp only [hk, ↓reduceDIte]
        rw [G.symm ⟨k, hk⟩ u]
      · simp [hk]
  rw [h1]
  unfold vertexDeg
  have hpart := countNat_partition (fun v => if hv : v < n then G.adj u ⟨v, hv⟩ else false) (fun i => decide (i < u.val)) n
  have hp1 : countNat (fun a => if ha : a < n then decide (a < u.val) && G.adj u ⟨a, ha⟩ else false) n =
      countNat (fun i => (if hv : i < n then G.adj u ⟨i, hv⟩ else false) && decide (i < u.val)) n := by
    apply countNat_congr
    intro i hi
    simp only [hi, ↓reduceDIte]
    cases decide (i < u.val) <;> cases G.adj u ⟨i, hi⟩ <;> rfl
  have hp2 : countNat (fun b => if hb : b < n then decide (u.val < b) && G.adj u ⟨b, hb⟩ else false) n =
      countNat (fun i => (if hv : i < n then G.adj u ⟨i, hv⟩ else false) && !decide (i < u.val)) n := by
    apply countNat_congr
    intro i hi
    simp only [hi, ↓reduceDIte]
    by_cases heq : i = u.val
    · subst heq
      have hfin : (⟨u.val, hi⟩ : Fin n) = u := Fin.ext rfl
      rw [hfin, G.loopless]
      simp
    · by_cases hlt : i < u.val
      · have hngt : ¬ (u.val < i) := by omega
        simp [hlt, hngt]
      · have hgt : u.val < i := by omega
        simp [hlt, hgt]
  rw [hp1, hp2, ← hpart]

/-- Exact edge-count identity for vertex deletion: `|E(G)| = |E(G - u)| + deg_G(u)`. -/
theorem graphEdgeCount_delVertex {n : Nat} (G : SimpleGraph n) (u : Fin n) :
    graphEdgeCount G = graphEdgeCount (delVertex G u) + vertexDeg G u := by
  rw [← sumNat_lt_gt_eq_deg G u]
  unfold graphEdgeCount
  have hdiff : ∀ a, a < n →
      (if ha : a < n then countNat (fun b => if hb : b < n then decide (a < b) && G.adj ⟨a, ha⟩ ⟨b, hb⟩ else false) n else 0) =
      (if ha : a < n then countNat (fun b => if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) n else 0) +
      ((if ha : a < n then if a < u.val && G.adj ⟨a, ha⟩ u then 1 else 0 else 0) +
       if a = u.val then countNat (fun b => if hb : b < n then decide (u.val < b) && G.adj u ⟨b, hb⟩ else false) n else 0) := by
    intro a ha
    simp only [ha, ↓reduceDIte]
    by_cases hau : a = u.val
    · subst hau
      have hfin : (⟨u.val, ha⟩ : Fin n) = u := Fin.ext rfl
      have hzero : countNat (fun b => if hb : b < n then decide (u.val < b) && (delVertex G u).adj ⟨u.val, ha⟩ ⟨b, hb⟩ else false) n = 0 := by
        apply (countNat_eq_zero_iff _ n).mpr
        intro b hb
        simp [hb, hfin, delVertex]
      have hltf : ¬ (u.val < u.val) := Nat.lt_irrefl _
      rw [hzero, hfin]
      simp [hltf]
    · have hne : (⟨a, ha⟩ : Fin n) ≠ u := fun h => hau (congrArg Fin.val h)
      simp only [hau, ↓reduceIte, Nat.add_zero]
      -- Split `countNat` over `b` into `b = u.val` and `b ≠ u.val`
      rw [countNat_partition _ (fun b => decide (b ≠ u.val)) n]
      have hpart1 : countNat (fun b => (if hb : b < n then decide (a < b) && G.adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && decide (b ≠ u.val)) n =
          countNat (fun b => if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) n := by
        apply countNat_congr
        intro b hb
        simp only [hb, ↓reduceDIte]
        by_cases hbu : b = u.val
        · subst hbu
          have hbf : (⟨u.val, hb⟩ : Fin n) = u := Fin.ext rfl
          simp [hbf, delVertex]
        · have hbf : (⟨b, hb⟩ : Fin n) ≠ u := fun h => hbu (congrArg Fin.val h)
          simp [hbu, hne, hbf, delVertex]
      have hpart2 : countNat (fun b => (if hb : b < n then decide (a < b) && G.adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && !decide (b ≠ u.val)) n =
          if a < u.val && G.adj ⟨a, ha⟩ u then 1 else 0 := by
        suffices ∀ k, countNat (fun b => (if hb : b < n then decide (a < b) && G.adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && !decide (b ≠ u.val)) k =
            if u.val < k then (if a < u.val && G.adj ⟨a, ha⟩ u then 1 else 0) else 0 by
          have := this n; simp only [u.isLt, ↓reduceIte] at this; exact this
        intro k
        induction k with
        | zero => simp [countNat]
        | succ k ih =>
          simp only [countNat, ih]
          by_cases hku : k = u.val
          · subst hku
            have hnot : ¬ (u.val < u.val) := Nat.lt_irrefl _
            have hlt : u.val < u.val + 1 := Nat.lt_succ_self _
            have huf : (⟨u.val, u.isLt⟩ : Fin n) = u := Fin.ext rfl
            simp only [hnot, hlt, u.isLt, ↓reduceIte, ↓reduceDIte, huf, ne_eq, not_true_eq_false,
              decide_false, Bool.not_false, Bool.and_true, Nat.zero_add]
          · have hneq : decide (k ≠ u.val) = true := decide_eq_true hku
            have hlt_iff : u.val < k + 1 ↔ u.val < k := by omega
            simp only [hneq, Bool.not_true, Bool.and_false, Bool.false_eq_true, ↓reduceIte, Nat.add_zero]
            by_cases h1 : u.val < k
            · have h2 : u.val < k + 1 := hlt_iff.mpr h1; simp [h1, h2]
            · have h2 : ¬ (u.val < k + 1) := fun h => h1 (hlt_iff.mp h); simp [h1, h2]
      rw [hpart1, hpart2]
  have hsum_single : ∀ (val : Nat),
      sumNat (fun a => if a = u.val then val else 0) n = val := by
    intro val
    suffices ∀ k, sumNat (fun a => if a = u.val then val else 0) k = if u.val < k then val else 0 by
      have := this n; simp only [u.isLt, ↓reduceIte] at this; exact this
    intro k
    induction k with
    | zero => simp [sumNat]
    | succ k ih =>
      simp only [sumNat, ih]
      by_cases hku : k = u.val
      · subst hku; simp
      · have hiff : u.val < k + 1 ↔ u.val < k := by omega
        by_cases h1 : u.val < k
        · have h2 : u.val < k + 1 := hiff.mpr h1; simp [hku, h1, h2]
        · have h2 : ¬ (u.val < k + 1) := fun h => h1 (hiff.mp h); simp [hku, h1, h2]
  rw [sumNat_congr n hdiff, sumNat_add, sumNat_add, hsum_single]

/-- Exact edge-count identity for vertex merge (`u ≠ v`):
    `|E(G)| = |E(mergeVertex G u v)| + [G.adj u v] + |N_G(u) ∩ N_G(v)|`. -/
theorem graphEdgeCount_mergeVertex {n : Nat} (G : SimpleGraph n) (u v : Fin n) (huv : u ≠ v) :
    graphEdgeCount G =
      graphEdgeCount (mergeVertex G u v) + (if G.adj u v then 1 else 0) + commonDeg G u v := by
  -- Notice: `mergeVertex G u v` equals `delVertex G u` PLUS new edges `{v, w}` for every
  -- `w ≠ v` with `G.adj u w = true` and `G.adj v w = false`!
  -- Therefore: `|E(mergeVertex G u v)| = |E(delVertex G u)| + (deg G u - [G.adj u v] - commonDeg G u v)`.
  -- Combined with `|E(G)| = |E(delVertex G u)| + deg G u`, we get the exact identity!
  have hdel := graphEdgeCount_delVertex G u
  -- Count strictly-new edges added to `delVertex G u` to form `mergeVertex G u v`:
  -- these are vertices `w` (`w ≠ u`, `w ≠ v`) with `G.adj u w = true ∧ G.adj v w = false`.
  let newDeg : Nat :=
    countNat (fun w => if hw : w < n then
      decide (⟨w, hw⟩ ≠ v) && G.adj u ⟨w, hw⟩ && !(G.adj v ⟨w, hw⟩) else false) n
  have hdeg_split : vertexDeg G u = (if G.adj u v then 1 else 0) + commonDeg G u v + newDeg := by
    unfold vertexDeg commonDeg
    have hpart1 := countNat_partition (fun w => if hw : w < n then G.adj u ⟨w, hw⟩ else false) (fun w => decide (w = v.val)) n
    have h_eq_v : countNat (fun w => (if hw : w < n then G.adj u ⟨w, hw⟩ else false) && decide (w = v.val)) n =
        if G.adj u v then 1 else 0 := by
      suffices ∀ k, countNat (fun w => (if hw : w < n then G.adj u ⟨w, hw⟩ else false) && decide (w = v.val)) k =
          if v.val < k then (if G.adj u v then 1 else 0) else 0 by
        have := this n; simp only [v.isLt, ↓reduceIte] at this; exact this
      intro k
      induction k with
      | zero => simp [countNat]
      | succ k ih =>
        simp only [countNat, ih]
        by_cases hkv : k = v.val
        · subst hkv
          have hvf : (⟨v.val, v.isLt⟩ : Fin n) = v := Fin.ext rfl
          simp [v.isLt, hvf]
        · have hiff : v.val < k + 1 ↔ v.val < k := by omega
          by_cases h1 : v.val < k
          · have h2 : v.val < k + 1 := hiff.mpr h1; simp [hkv, h1, h2]
          · have h2 : ¬ (v.val < k + 1) := fun h => h1 (hiff.mp h); simp [hkv, h1, h2]
    have hpart2 := countNat_partition (fun w => (if hw : w < n then G.adj u ⟨w, hw⟩ else false) && !decide (w = v.val))
        (fun w => if hw : w < n then G.adj v ⟨w, hw⟩ else false) n
    have h_common : countNat (fun w =>
        ((if hw : w < n then G.adj u ⟨w, hw⟩ else false) && !decide (w = v.val)) &&
          (if hw : w < n then G.adj v ⟨w, hw⟩ else false)) n =
        countNat (fun w => if hw : w < n then G.adj u ⟨w, hw⟩ && G.adj v ⟨w, hw⟩ else false) n := by
      apply countNat_congr
      intro w hw
      simp only [hw, ↓reduceDIte]
      by_cases hwv : w = v.val
      · subst hwv
        have hvf : (⟨v.val, hw⟩ : Fin n) = v := Fin.ext rfl
        rw [hvf, G.loopless]; simp
      · simp [hwv]
    have h_new : countNat (fun w =>
        ((if hw : w < n then G.adj u ⟨w, hw⟩ else false) && !decide (w = v.val)) &&
          !(if hw : w < n then G.adj v ⟨w, hw⟩ else false)) n = newDeg := by
      unfold newDeg
      apply countNat_congr
      intro w hw
      simp only [hw, ↓reduceDIte]
      have hne_iff : (⟨w, hw⟩ : Fin n) ≠ v ↔ w ≠ v.val := by
        constructor
        · intro h heq; exact h (Fin.ext heq)
        · intro h heq; exact h (congrArg Fin.val heq)
      by_cases hwv : w = v.val
      · simp [hwv]
      · have h1 : (⟨w, hw⟩ : Fin n) ≠ v := hne_iff.mpr hwv
        simp [hwv, h1]
    rw [hpart1, h_eq_v, hpart2, h_common, h_new]
    omega
  -- Now prove `graphEdgeCount (mergeVertex G u v) = graphEdgeCount (delVertex G u) + newDeg`!
  have hmerge_del : graphEdgeCount (mergeVertex G u v) = graphEdgeCount (delVertex G u) + newDeg := by
    have hsplit_new :
        sumNat (fun a => if ha : a < n then
          if a < v.val && (G.adj u ⟨a, ha⟩ && !(G.adj v ⟨a, ha⟩)) then 1 else 0 else 0) n +
        countNat (fun b => if hb : b < n then
          decide (v.val < b) && (G.adj u ⟨b, hb⟩ && !(G.adj v ⟨b, hb⟩)) else false) n = newDeg := by
      have h1 : sumNat (fun a => if ha : a < n then
          if a < v.val && (G.adj u ⟨a, ha⟩ && !(G.adj v ⟨a, ha⟩)) then 1 else 0 else 0) n =
          countNat (fun a => if ha : a < n then
            decide (a < v.val) && (G.adj u ⟨a, ha⟩ && !(G.adj v ⟨a, ha⟩)) else false) n := by
        suffices ∀ k, sumNat (fun a => if ha : a < n then
            if a < v.val && (G.adj u ⟨a, ha⟩ && !(G.adj v ⟨a, ha⟩)) then 1 else 0 else 0) k =
            countNat (fun a => if ha : a < n then
              decide (a < v.val) && (G.adj u ⟨a, ha⟩ && !(G.adj v ⟨a, ha⟩)) else false) k by
          exact this n
        intro k
        induction k with
        | zero => rfl
        | succ k ih =>
          simp only [sumNat, countNat, ih]
          by_cases hk : k < n
          · simp only [hk, ↓reduceDIte]
          · simp [hk]
      rw [h1]
      unfold newDeg
      have hpart := countNat_partition (fun w => if hw : w < n then
            decide (⟨w, hw⟩ ≠ v) && G.adj u ⟨w, hw⟩ && !G.adj v ⟨w, hw⟩ else false) (fun i => decide (i < v.val)) n
      have hp1 : countNat (fun a => if ha : a < n then
          decide (a < v.val) && (G.adj u ⟨a, ha⟩ && !(G.adj v ⟨a, ha⟩)) else false) n =
          countNat (fun i => (if hw : i < n then
            decide (⟨i, hw⟩ ≠ v) && G.adj u ⟨i, hw⟩ && !G.adj v ⟨i, hw⟩ else false) && decide (i < v.val)) n := by
        apply countNat_congr
        intro i hi
        simp only [hi, ↓reduceDIte]
        by_cases hlt : i < v.val
        · have hne : (⟨i, hi⟩ : Fin n) ≠ v := fun h => by have := congrArg Fin.val h; dsimp at this; omega
          simp [hlt, hne]
        · simp [hlt]
      have hp2 : countNat (fun b => if hb : b < n then
          decide (v.val < b) && (G.adj u ⟨b, hb⟩ && !(G.adj v ⟨b, hb⟩)) else false) n =
          countNat (fun i => (if hw : i < n then
            decide (⟨i, hw⟩ ≠ v) && G.adj u ⟨i, hw⟩ && !G.adj v ⟨i, hw⟩ else false) && !decide (i < v.val)) n := by
        apply countNat_congr
        intro i hi
        simp only [hi, ↓reduceDIte]
        by_cases heq : i = v.val
        · subst heq
          have hvf : (⟨v.val, hi⟩ : Fin n) = v := Fin.ext rfl
          simp [hvf]
        · by_cases hlt : i < v.val
          · have hngt : ¬ (v.val < i) := by omega
            simp [hlt, hngt]
          · have hgt : v.val < i := by omega
            have hne : (⟨i, hi⟩ : Fin n) ≠ v := fun h => heq (congrArg Fin.val h)
            simp [hlt, hgt, hne]
      rw [hp1, hp2, ← hpart]
    rw [← hsplit_new]
    unfold graphEdgeCount
    have hdiff : ∀ a, a < n →
        (if ha : a < n then countNat (fun b => if hb : b < n then decide (a < b) && (mergeVertex G u v).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) n else 0) =
        (if ha : a < n then countNat (fun b => if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) n else 0) +
        ((if ha : a < n then if a < v.val && (G.adj u ⟨a, ha⟩ && !(G.adj v ⟨a, ha⟩)) then 1 else 0 else 0) +
         if a = v.val then countNat (fun b => if hb : b < n then decide (v.val < b) && (G.adj u ⟨b, hb⟩ && !(G.adj v ⟨b, hb⟩)) else false) n else 0) := by
      intro a ha
      simp only [ha, ↓reduceDIte]
      by_cases hau : a = u.val
      · subst hau
        have huf : (⟨u.val, ha⟩ : Fin n) = u := Fin.ext rfl
        have hne_uv : u.val ≠ v.val := fun h => huv (Fin.ext h)
        have hm0 : countNat (fun b => if hb : b < n then decide (u.val < b) && (mergeVertex G u v).adj ⟨u.val, ha⟩ ⟨b, hb⟩ else false) n = 0 := by
          apply (countNat_eq_zero_iff _ n).mpr; intro b hb; simp [hb, huf, mergeVertex]
        have hd0 : countNat (fun b => if hb : b < n then decide (u.val < b) && (delVertex G u).adj ⟨u.val, ha⟩ ⟨b, hb⟩ else false) n = 0 := by
          apply (countNat_eq_zero_iff _ n).mpr; intro b hb; simp [hb, huf, delVertex]
        rw [hm0, hd0, huf, G.loopless]
        simp [hne_uv]
      · have hauf : (⟨a, ha⟩ : Fin n) ≠ u := fun h => hau (congrArg Fin.val h)
        by_cases hav : a = v.val
        · subst hav
          have hvf : (⟨v.val, ha⟩ : Fin n) = v := Fin.ext rfl
          have hltf : ¬ (v.val < v.val) := Nat.lt_irrefl _
          simp only [hltf, decide_false, Bool.false_and, Bool.false_eq_true, ↓reduceIte, Nat.zero_add]
          rw [countNat_partition _ (fun b => if hb : b < n then G.adj v ⟨b, hb⟩ else false) n]
          have hp1 : countNat (fun b =>
              (if hb : b < n then decide (v.val < b) && (mergeVertex G u v).adj ⟨v.val, ha⟩ ⟨b, hb⟩ else false) &&
              (if hb : b < n then G.adj v ⟨b, hb⟩ else false)) n =
              countNat (fun b => if hb : b < n then decide (v.val < b) && (delVertex G u).adj ⟨v.val, ha⟩ ⟨b, hb⟩ else false) n := by
            apply countNat_congr
            intro b hb
            simp only [hb, ↓reduceDIte, hvf]
            by_cases hbu : (⟨b, hb⟩ : Fin n) = u
            · rw [hbu]; simp [mergeVertex, delVertex]
            · by_cases hbv : v = ⟨b, hb⟩
              · rw [← hbv]; simp [mergeVertex, delVertex, G.loopless]
              · simp [mergeVertex, delVertex, huv.symm, hbu, hbv]
                cases decide (v.val < b) <;> cases G.adj v ⟨b, hb⟩ <;> cases G.adj u ⟨b, hb⟩ <;> rfl
          have hp2 : countNat (fun b =>
              (if hb : b < n then decide (v.val < b) && (mergeVertex G u v).adj ⟨v.val, ha⟩ ⟨b, hb⟩ else false) &&
              !(if hb : b < n then G.adj v ⟨b, hb⟩ else false)) n =
              countNat (fun b => if hb : b < n then decide (v.val < b) && (G.adj u ⟨b, hb⟩ && !G.adj v ⟨b, hb⟩) else false) n := by
            apply countNat_congr
            intro b hb
            simp only [hb, ↓reduceDIte, hvf]
            by_cases hbu : (⟨b, hb⟩ : Fin n) = u
            · rw [hbu, G.loopless]; simp [mergeVertex]
            · by_cases hbv : v = ⟨b, hb⟩
              · have hnot : ¬ (v.val < b) := by have := congrArg Fin.val hbv; dsimp at this; omega
                simp [hnot]
              · simp [mergeVertex, huv.symm, hbu, hbv]
                cases decide (v.val < b) <;> cases G.adj v ⟨b, hb⟩ <;> cases G.adj u ⟨b, hb⟩ <;> rfl
          rw [hp1, hp2]
        · have havf : (⟨a, ha⟩ : Fin n) ≠ v := fun h => hav (congrArg Fin.val h)
          simp only [hav, ↓reduceIte, Nat.add_zero]
          -- Split `b` into `b ≠ v.val` (identical to `delVertex`) and `b = v.val`
          rw [countNat_partition _ (fun b => decide (b ≠ v.val)) n]
          have hdel_split :
              countNat (fun b => if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) n =
              countNat (fun b => (if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && decide (b ≠ v.val)) n +
              countNat (fun b => (if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && !decide (b ≠ v.val)) n :=
            countNat_partition _ (fun b => decide (b ≠ v.val)) n
          rw [hdel_split]
          have hneq_v :
              countNat (fun b => (if hb : b < n then decide (a < b) && (mergeVertex G u v).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && decide (b ≠ v.val)) n =
              countNat (fun b => (if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && decide (b ≠ v.val)) n := by
            apply countNat_congr
            intro b hb
            simp only [hb, ↓reduceDIte]
            by_cases hbv : b = v.val
            · simp [hbv]
            · have hbvf : (⟨b, hb⟩ : Fin n) ≠ v := fun h => hbv (congrArg Fin.val h)
              by_cases hbu : (⟨b, hb⟩ : Fin n) = u
              · subst hbu; simp [mergeVertex, delVertex]
              · by_cases hab : (⟨a, ha⟩ : Fin n) = ⟨b, hb⟩
                · rw [hab]; simp [mergeVertex, delVertex, G.loopless]
                · simp [mergeVertex, delVertex, hauf, hbu, hab, havf, hbvf]
          have heq_v_m :
              countNat (fun b => (if hb : b < n then decide (a < b) && (mergeVertex G u v).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && !decide (b ≠ v.val)) n =
              if a < v.val && (G.adj ⟨a, ha⟩ v || G.adj ⟨a, ha⟩ u) then 1 else 0 := by
            suffices ∀ k, countNat (fun b => (if hb : b < n then decide (a < b) && (mergeVertex G u v).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && !decide (b ≠ v.val)) k =
                if v.val < k then (if a < v.val && (G.adj ⟨a, ha⟩ v || G.adj ⟨a, ha⟩ u) then 1 else 0) else 0 by
              have := this n; simp only [v.isLt, ↓reduceIte] at this; exact this
            intro k
            induction k with
            | zero => simp [countNat]
            | succ k ih =>
              simp only [countNat, ih]
              by_cases hkv : k = v.val
              · subst hkv
                have hvf : (⟨v.val, v.isLt⟩ : Fin n) = v := Fin.ext rfl
                simp only [v.isLt, ↓reduceDIte, hvf, Nat.lt_irrefl, Nat.lt_succ_self, ↓reduceIte,
                  ne_eq, not_true_eq_false, decide_false, Bool.not_false, Bool.and_true, Nat.zero_add]
                have hm : (mergeVertex G u v).adj ⟨a, ha⟩ v = (G.adj ⟨a, ha⟩ v || G.adj ⟨a, ha⟩ u) := by
                  simp [mergeVertex, hauf, huv.symm, havf]
                rw [hm]
              · have hiff : v.val < k + 1 ↔ v.val < k := by omega
                have hdec : decide (k ≠ v.val) = true := decide_eq_true hkv
                simp only [hdec, Bool.not_true, Bool.and_false, Bool.false_eq_true, ↓reduceIte, Nat.add_zero]
                by_cases h1 : v.val < k
                · have h2 : v.val < k + 1 := hiff.mpr h1; simp [h1, h2]
                · have h2 : ¬ (v.val < k + 1) := fun h => h1 (hiff.mp h); simp [h1, h2]
          have heq_v_d :
              countNat (fun b => (if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && !decide (b ≠ v.val)) n =
              if a < v.val && G.adj ⟨a, ha⟩ v then 1 else 0 := by
            suffices ∀ k, countNat (fun b => (if hb : b < n then decide (a < b) && (delVertex G u).adj ⟨a, ha⟩ ⟨b, hb⟩ else false) && !decide (b ≠ v.val)) k =
                if v.val < k then (if a < v.val && G.adj ⟨a, ha⟩ v then 1 else 0) else 0 by
              have := this n; simp only [v.isLt, ↓reduceIte] at this; exact this
            intro k
            induction k with
            | zero => simp [countNat]
            | succ k ih =>
              simp only [countNat, ih]
              by_cases hkv : k = v.val
              · subst hkv
                have hvf : (⟨v.val, v.isLt⟩ : Fin n) = v := Fin.ext rfl
                simp only [v.isLt, ↓reduceDIte, hvf, Nat.lt_irrefl, Nat.lt_succ_self, ↓reduceIte,
                  ne_eq, not_true_eq_false, decide_false, Bool.not_false, Bool.and_true, Nat.zero_add]
                have hd : (delVertex G u).adj ⟨a, ha⟩ v = G.adj ⟨a, ha⟩ v := by
                  simp [delVertex, hauf, huv.symm]
                rw [hd]
              · have hiff : v.val < k + 1 ↔ v.val < k := by omega
                have hdec : decide (k ≠ v.val) = true := decide_eq_true hkv
                simp only [hdec, Bool.not_true, Bool.and_false, Bool.false_eq_true, ↓reduceIte, Nat.add_zero]
                by_cases h1 : v.val < k
                · have h2 : v.val < k + 1 := hiff.mpr h1; simp [h1, h2]
                · have h2 : ¬ (v.val < k + 1) := fun h => h1 (hiff.mp h); simp [h1, h2]
          rw [hneq_v, heq_v_m, heq_v_d, G.symm u ⟨a, ha⟩, G.symm v ⟨a, ha⟩]
          by_cases hlt : a < v.val <;> cases G.adj ⟨a, ha⟩ v <;> cases G.adj ⟨a, ha⟩ u <;> simp [hlt] <;> omega
    have hsum_single : ∀ (val : Nat),
        sumNat (fun a => if a = v.val then val else 0) n = val := by
      intro val
      suffices ∀ k, sumNat (fun a => if a = v.val then val else 0) k = if v.val < k then val else 0 by
        have := this n; simp only [v.isLt, ↓reduceIte] at this; exact this
      intro k
      induction k with
      | zero => simp [sumNat]
      | succ k ih =>
        simp only [sumNat, ih]
        by_cases hkv : k = v.val
        · subst hkv; simp
        · have hiff : v.val < k + 1 ↔ v.val < k := by omega
          by_cases h1 : v.val < k
          · have h2 : v.val < k + 1 := hiff.mpr h1; simp [hkv, h1, h2]
          · have h2 : ¬ (v.val < k + 1) := fun h => h1 (hiff.mp h); simp [hkv, h1, h2]
    rw [sumNat_congr n hdiff, sumNat_add, sumNat_add, hsum_single]
  omega

/-- Well-formed XOR circuit `C` computes the edge-form system `F_G = {z ⊕ x_u ⊕ x_v : {u, v} ∈ E(G)}`. -/
def ComputesFG {n : Nat} (G : SimpleGraph n) (C : XORCircuit (n + 1)) : Prop :=
  C.wf ∧ ∀ (u v : Fin n), u.val < v.val → G.adj u v = true →
    ∃ r : WireRef (n + 1), WireRef.wf C.length r ∧ ∀ s, evalWireRef C s r = edgeForm n u v s

/-- Helper: extract a gate index `g` (`0 < g < C.length`) for any edge `{u, v}` of `G`
    (works for unordered pairs `u ≠ v` with `G.adj u v = true`). -/
theorem exists_gate_for_edge {n : Nat} (G : SimpleGraph n) (C : XORCircuit (n + 1))
    (hcomp : ComputesFG G C) (u v : Fin n) (huv : G.adj u v = true) :
    ∃ g : Nat, 0 < g ∧ g < C.length ∧ ∀ s, evalWireRef C s (.gate g) = edgeForm n u v s := by
  have hne : u ≠ v := fun h => by subst h; rw [G.loopless] at huv; cases huv
  have hex : ∃ r : WireRef (n + 1), WireRef.wf C.length r ∧ ∀ s, evalWireRef C s r = edgeForm n u v s := by
    by_cases hlt : u.val < v.val
    · exact hcomp.2 u v hlt huv
    · have hgt : v.val < u.val := by
        have hvalne : u.val ≠ v.val := fun h => hne (Fin.ext h)
        omega
      have ⟨r, hr, hev⟩ := hcomp.2 v u hgt (by rw [G.symm]; exact huv)
      refine ⟨r, hr, fun s => ?_⟩
      rw [hev s]
      unfold edgeForm
      cases s ⟨0, by omega⟩ <;> cases s ⟨1 + u.val, by omega⟩ <;> cases s ⟨1 + v.val, by omega⟩ <;> rfl
  rcases hex with ⟨r, hr, hev⟩
  cases r with
  | zero => exact False.elim (edgeForm_ne_const_false n u v hev)
  | inp idx => exact False.elim (edgeForm_ne_inp n u v hne idx hev)
  | gate g =>
    simp only [WireRef.wf] at hr
    have hpos : 0 < g := by
      by_cases hg0 : g = 0
      · subst hg0; exact False.elim (edgeForm_ne_gate0 n u v hne C hcomp.1 hev)
      · omega
    exact ⟨g, hpos, hr, hev⟩

theorem map_nodup_of_inj {α β : Type} (f : α → β) :
    ∀ (l : List α), (∀ a b, a ∈ l → b ∈ l → f a = f b → a = b) → l.Nodup → (l.map f).Nodup
  | [], _, _ => List.nodup_nil
  | x :: xs, hi, hnd => by
    have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd
    rw [List.map_cons, List.nodup_cons]
    refine ⟨?_, map_nodup_of_inj f xs
      (fun a b ha hb => hi a b (List.mem_cons_of_mem _ ha) (List.mem_cons_of_mem _ hb)) hxs_nd⟩
    intro hmem
    rw [List.mem_map] at hmem
    rcases hmem with ⟨y, hy, hfy⟩
    have heq : y = x := hi y x (List.mem_cons_of_mem _ hy) (List.mem_cons_self ..) hfy
    subst heq
    exact hx_not hy

/-- Theorem 4.1 (Boyar–Matthews–Peralta / Pavlogiannis Lemma 3 Lower Bound — Constructive Cover Extraction):
    For EVERY finite simple graph `G : SimpleGraph n` and EVERY well-formed XOR circuit `C`
    computing `F_G = {z ⊕ x_u ⊕ x_v : {u, v} ∈ E(G)}`, there exists a vertex cover `S` of `G`
    satisfying `|E(G)| + |S| ≤ |C|`. -/
theorem lemma3_boyar_matthews_peralta_lower_bound {n : Nat} :
    ∀ (L : Nat) (G : SimpleGraph n) (C : XORCircuit (n + 1)),
      C.length ≤ L →
      ComputesFG G C →
      ∃ S : Fin n → Bool, IsVertexCover G S ∧ graphEdgeCount G + cardFin S ≤ C.length
  | 0, G, C, hlen, hcomp => by
    have hC0 : C.length = 0 := by omega
    refine ⟨fun _ => false, ?_, ?_⟩
    · intro u v huv
      have ⟨g, _, hglt, _⟩ := exists_gate_for_edge G C hcomp u v huv
      omega
    · have hempty : graphEdgeCount G = 0 := by
        unfold graphEdgeCount
        apply (sumNat_eq_zero_iff _ n).mpr
        intro u hu
        simp only [hu, ↓reduceDIte]
        apply (countNat_eq_zero_iff _ n).mpr
        intro v hv
        simp only [hv, ↓reduceDIte]
        cases hadj : G.adj ⟨u, hu⟩ ⟨v, hv⟩
        · simp
        · have ⟨g, _, hglt, _⟩ := exists_gate_for_edge G C hcomp ⟨u, hu⟩ ⟨v, hv⟩ hadj
          omega
      have hc0 : cardFin (fun _ : Fin n => false) = 0 := by
        unfold cardFin
        apply (countNat_eq_zero_iff _ n).mpr
        intro i hi; simp [hi]
      omega
  | L + 1, G, C, hlen, hcomp => by
    by_cases hE0 : graphEdgeCount G = 0
    · refine ⟨fun _ => false, ?_, ?_⟩
      · intro u v huv
        have hne : u ≠ v := fun h => by subst h; rw [G.loopless] at huv; cases huv
        have h1 := (sumNat_eq_zero_iff _ n).mp hE0
        by_cases hlt : u.val < v.val
        · have hu0 := h1 u.val u.isLt
          simp only [u.isLt, ↓reduceDIte] at hu0
          have hv0 := (countNat_eq_zero_iff _ n).mp hu0 v.val v.isLt
          simp only [v.isLt, ↓reduceDIte, hlt, decide_true, Bool.true_and, huv] at hv0
          cases hv0
        · have hgt : v.val < u.val := by
            have hvalne : u.val ≠ v.val := fun h => hne (Fin.ext h)
            omega
          have hv0 := h1 v.val v.isLt
          simp only [v.isLt, ↓reduceDIte] at hv0
          have hu0 := (countNat_eq_zero_iff _ n).mp hv0 u.val u.isLt
          have hsym : G.adj v u = true := by rw [G.symm]; exact huv
          simp only [u.isLt, ↓reduceDIte, hgt, decide_true, Bool.true_and, hsym] at hu0
          cases hu0
      · have hc0 : cardFin (fun _ : Fin n => false) = 0 := by
          unfold cardFin; apply (countNat_eq_zero_iff _ n).mpr; intro i hi; simp [hi]
        omega
    · -- `graphEdgeCount G > 0`, so `C.length ≥ 1` and gate `0` exists!
      have hCpos : 0 < C.length := by
        cases h0 : C with
        | nil =>
          exfalso; apply hE0
          unfold graphEdgeCount
          apply (sumNat_eq_zero_iff _ n).mpr; intro u hu; simp only [hu, ↓reduceDIte]
          apply (countNat_eq_zero_iff _ n).mpr; intro v hv; simp only [hv, ↓reduceDIte]
          cases hadj : G.adj ⟨u, hu⟩ ⟨v, hv⟩
          · simp
          · have ⟨g, _, hglt, _⟩ := exists_gate_for_edge G C hcomp ⟨u, hu⟩ ⟨v, hv⟩ hadj
            rw [h0] at hglt; simp at hglt
        | cons _ _ => simp
      have hget0 : ∃ a b, C[0]? = some (a, b) := by
        cases C with
        | nil => simp at hCpos
        | cons ab _ => exact ⟨ab.1, ab.2, rfl⟩
      rcases hget0 with ⟨a0, b0, h0⟩
      have ⟨ha0, hb0⟩ := hcomp.1 0 a0 b0 h0
      -- Helper to delete redundant gate 0 and recurse immediately on `G` with `C.length - 1 ≤ L`
      have hdel0_step : (∃ repl : WireRef (n + 1), WireRef.wf 0 repl ∧
          ∀ s, evalWireRef C s (.gate 0) = evalWireRef C s repl) →
          ∃ S : Fin n → Bool, IsVertexCover G S ∧ graphEdgeCount G + cardFin S ≤ C.length := by
        rintro ⟨repl, hrepl_wf, hrepl_eq⟩
        have hdel := deleteGate_sound C hcomp.1 0 hCpos repl hrepl_wf hrepl_eq
        let C1 := deleteGate C 0 repl
        have hC1_comp : ComputesFG G C1 := by
          refine ⟨hdel.2.1, ?_⟩
          intro u v hlt huv
          have ⟨r, hr, hev⟩ := hcomp.2 u v hlt huv
          refine ⟨remapRef 0 repl r, hdel.2.2.1 r hr, fun s => ?_⟩
          rw [hdel.2.2.2 s r hr, hev s]
        have hC1len : C1.length = C.length - 1 := hdel.1
        have ⟨S, hScov, hSbd⟩ := lemma3_boyar_matthews_peralta_lower_bound L G C1 (by omega) hC1_comp
        exact ⟨S, hScov, by omega⟩
      cases a0 with
      | gate ga => simp only [WireRef.wf] at ha0; omega
      | zero =>
        exact hdel0_step ⟨b0, hb0, fun s => by rw [evalWireRef_gate C s 0 .zero b0 h0 trivial hb0]; simp [evalWireRef]⟩
      | inp ia =>
        cases b0 with
        | gate gb => simp only [WireRef.wf] at hb0; omega
        | zero =>
          exact hdel0_step ⟨.inp ia, trivial, fun s => by rw [evalWireRef_gate C s 0 (.inp ia) .zero h0 trivial trivial]; simp [evalWireRef]⟩
        | inp ib =>
          by_cases hab_eq : ia = ib
          · subst hab_eq
            exact hdel0_step ⟨.zero, trivial, fun s => by
              rw [evalWireRef_gate C s 0 (.inp ia) (.inp ia) h0 trivial trivial]
              simp [evalWireRef]⟩
          · -- Genuine two-distinct-input gate `0`: `(inp ia, inp ib)` with `ia ≠ ib`!
            by_cases hcaseA : ia.val = 0 ∨ ib.val = 0
            · -- CASE (a): One input is `z` (index `0`), the other is `x_u` (index `1 + u`)!
              have ⟨u, hu_eq⟩ : ∃ u : Fin n, (ia = ⟨0, by omega⟩ ∧ ib = ⟨1 + u.val, by omega⟩) ∨
                  (ib = ⟨0, by omega⟩ ∧ ia = ⟨1 + u.val, by omega⟩) := by
                rcases hcaseA with hia0 | hib0
                · have hib_pos : 0 < ib.val := by
                    by_cases h : ib.val = 0
                    · exact absurd (Fin.ext (by omega)) hab_eq
                    · omega
                  refine ⟨⟨ib.val - 1, by omega⟩, Or.inl ⟨Fin.ext hia0, Fin.ext (by dsimp; omega)⟩⟩
                · have hia_pos : 0 < ia.val := by
                    by_cases h : ia.val = 0
                    · exact absurd (Fin.ext (by omega)) hab_eq
                    · omega
                  refine ⟨⟨ia.val - 1, by omega⟩, Or.inr ⟨Fin.ext hib0, Fin.ext (by dsimp; omega)⟩⟩
              -- Substitute `x_u ↦ z` throughout `C`
              let xuIdx : Fin (n + 1) := ⟨1 + u.val, by omega⟩
              let zIdx : Fin (n + 1) := ⟨0, by omega⟩
              have hsub := substCircuit_sound C hcomp.1 xuIdx (.inp zIdx) trivial
              let Csub := substCircuit C xuIdx (.inp zIdx)
              -- Gate 0 becomes `z ⊕ z = false`
              have hg0_zero : ∀ s, evalWireRef Csub s (.gate 0) = evalWireRef Csub s .zero := by
                intro s
                have hget' : Csub[0]? = some (substRef xuIdx (.inp zIdx) (.inp ia), substRef xuIdx (.inp zIdx) (.inp ib)) := by
                  simp [Csub, substCircuit, List.getElem?_map, h0]
                rw [evalWireRef_gate Csub s 0 _ _ hget' (substRef_wf xuIdx (.inp zIdx) trivial 0 _ trivial)
                    (substRef_wf xuIdx (.inp zIdx) trivial 0 _ trivial)]
                rcases hu_eq with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
                · simp [substRef, xuIdx, zIdx, evalWireRef]
                · simp [substRef, xuIdx, zIdx, evalWireRef]
              -- Build list of `deg G u` distinct gates `{g_{u, w} : w ∈ N_G(u)}`
              let nbrs : List Nat := filterNat (fun w => if hw : w < n then G.adj u ⟨w, hw⟩ else false) n
              have hnbrs_len : nbrs.length = vertexDeg G u := length_filterNat _ n
              have hnbrs_nd : nbrs.Nodup := nodup_filterNat _ n
              -- Choice map: for every neighbor `w`, pick its gate index `g_w` in `C`
              let pickGate : Nat → Nat := fun w =>
                if h : ∃ hw : w < n, G.adj u ⟨w, hw⟩ = true then
                  (exists_gate_for_edge G C hcomp u ⟨w, h.1⟩ h.2).choose
                else 0
              have hpick_spec : ∀ w ∈ nbrs,
                  ∃ (hw : w < n), G.adj u ⟨w, hw⟩ = true ∧
                    0 < pickGate w ∧ pickGate w < C.length ∧
                    ∀ s, evalWireRef C s (.gate (pickGate w)) = edgeForm n u ⟨w, hw⟩ s := by
                intro w hw_mem
                have ⟨hw_lt, hadj⟩ := (mem_filterNat _ n w).mp hw_mem
                simp only [hw_lt, ↓reduceDIte] at hadj
                have hex : ∃ hw : w < n, G.adj u ⟨w, hw⟩ = true := ⟨hw_lt, hadj⟩
                have hspec := (exists_gate_for_edge G C hcomp u ⟨w, hw_lt⟩ hadj).choose_spec
                refine ⟨hw_lt, hadj, ?_⟩
                simp only [pickGate, hex, ↓reduceDIte]
                exact hspec
              let ks : List Nat := 0 :: nbrs.map pickGate
              have hks_len : ks.length = 1 + vertexDeg G u := by simp [ks, hnbrs_len]; omega
              have hks_nd : ks.Nodup := by
                rw [List.nodup_cons]
                refine ⟨?_, ?_⟩
                · intro hmem
                  rw [List.mem_map] at hmem
                  rcases hmem with ⟨w, hw, hpw⟩
                  have ⟨_, _, hpos, _, _⟩ := hpick_spec w hw
                  omega
                · apply map_nodup_of_inj pickGate nbrs _ hnbrs_nd
                  intro w1 w2 hw1 hw2 heq_g
                  have ⟨h1lt, h1adj, _, _, h1ev⟩ := hpick_spec w1 hw1
                  have ⟨h2lt, h2adj, _, _, h2ev⟩ := hpick_spec w2 hw2
                  have heq_f : ∀ s, edgeForm n u ⟨w1, h1lt⟩ s = edgeForm n u ⟨w2, h2lt⟩ s := by
                    intro s; rw [← h1ev s, ← h2ev s, heq_g]
                  have hu_ne1 : u ≠ ⟨w1, h1lt⟩ := fun h => by rw [← h, G.loopless] at h1adj; cases h1adj
                  have hu_ne2 : u ≠ ⟨w2, h2lt⟩ := fun h => by rw [← h, G.loopless] at h2adj; cases h2adj
                  have hbx := heq_f (basisState ⟨1 + w1, by omega⟩)
                  rw [edgeForm_basis_x n u ⟨w1, h1lt⟩ ⟨w1, h1lt⟩ hu_ne1,
                      edgeForm_basis_x n u ⟨w2, h2lt⟩ ⟨w1, h1lt⟩ hu_ne2] at hbx
                  simp only [or_true, decide_true] at hbx
                  rcases of_decide_eq_true hbx.symm with hwu | hww
                  · exact absurd hwu.symm hu_ne1
                  · exact congrArg Fin.val hww
              have hks_lt : ∀ k ∈ ks, k < Csub.length := by
                intro k hk
                rw [hsub.1]
                cases List.mem_cons.mp hk with
                | inl heq => subst heq; exact hCpos
                | inr hmem =>
                  rw [List.mem_map] at hmem
                  rcases hmem with ⟨w, hw, rfl⟩
                  exact (hpick_spec w hw).2.2.2.1
              have hks_red : ∀ k ∈ ks, ∃ repl : WireRef (n + 1), WireRef.wf k repl ∧
                  ∀ s, evalWireRef Csub s (.gate k) = evalWireRef Csub s repl := by
                intro k hk
                cases List.mem_cons.mp hk with
                | inl heq => subst heq; exact ⟨.zero, trivial, hg0_zero⟩
                | inr hmem =>
                  rw [List.mem_map] at hmem
                  rcases hmem with ⟨w, hw, rfl⟩
                  have ⟨hw_lt, _, _, hglt, hgev⟩ := hpick_spec w hw
                  refine ⟨.inp ⟨1 + w, by omega⟩, trivial, ?_⟩
                  intro s
                  have hsem := hsub.2.2.2 s (.gate (pickGate w)) hglt
                  simp only [substRef] at hsem
                  rw [hsem, hgev]
                  unfold edgeForm
                  have hne_z : (⟨0, by omega⟩ : Fin (n + 1)) ≠ xuIdx := by
                    intro h; have := congrArg Fin.val h; dsimp [xuIdx] at this; omega
                  have hne_w : (⟨1 + w, by omega⟩ : Fin (n + 1)) ≠ xuIdx := by
                    intro h
                    have heqw : u = ⟨w, hw_lt⟩ := Fin.ext (by have h' := congrArg Fin.val h; dsimp [xuIdx] at h' ⊢; omega)
                    have hbad := (hpick_spec w hw).2.1
                    rw [← heqw, G.loopless] at hbad; cases hbad
                  have hxu_eq : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) = xuIdx := rfl
                  simp only [hne_z, hne_w, hxu_eq, ↓reduceIte, evalWireRef, zIdx]
                  cases s ⟨0, by omega⟩ <;> cases s ⟨1 + w, by omega⟩ <;> rfl
              -- Delete all `1 + deg G u` redundant gates simultaneously!
              have ⟨C2, φ, hC2_wf, hC2_len, hC2_φwf, hC2_sem⟩ :=
                deleteManyGates ks.length ks Csub rfl hsub.2.1 hks_nd hks_lt hks_red
              -- Show `C2` computes `F_{delVertex G u}`!
              have hC2_comp : ComputesFG (delVertex G u) C2 := by
                refine ⟨hC2_wf, ?_⟩
                intro a b hab_lt hab_adj
                have hau : a ≠ u := fun h => by subst h; simp [delVertex] at hab_adj
                have hbu : b ≠ u := fun h => by subst h; simp [delVertex] at hab_adj
                have hGadj : G.adj a b = true := by simp [delVertex, hau, hbu] at hab_adj; exact hab_adj
                have ⟨r, hr, hrev⟩ := hcomp.2 a b hab_lt hGadj
                let r1 := substRef xuIdx (.inp zIdx) r
                have hr1 : WireRef.wf Csub.length r1 := hsub.2.2.1 r hr
                refine ⟨φ r1, hC2_φwf r1 hr1, ?_⟩
                intro s
                rw [hC2_sem s r1 hr1, hsub.2.2.2 s r hr, hrev]
                unfold edgeForm
                have hne_z : (⟨0, by omega⟩ : Fin (n + 1)) ≠ xuIdx := by
                  intro h; have := congrArg Fin.val h; dsimp [xuIdx] at this; omega
                have hne_a : (⟨1 + a.val, by omega⟩ : Fin (n + 1)) ≠ xuIdx := fun h =>
                  hau (Fin.ext (by have := congrArg Fin.val h; dsimp [xuIdx] at this; omega))
                have hne_b : (⟨1 + b.val, by omega⟩ : Fin (n + 1)) ≠ xuIdx := fun h =>
                  hbu (Fin.ext (by have := congrArg Fin.val h; dsimp [xuIdx] at this; omega))
                simp only [hne_z, hne_a, hne_b, ↓reduceIte]
              have hsubl : Csub.length = C.length := hsub.1
              have hC2_le : C2.length ≤ L := by omega
              have ⟨S', hS'_cov, hS'_bd⟩ := lemma3_boyar_matthews_peralta_lower_bound L (delVertex G u) C2 hC2_le hC2_comp
              refine ⟨insertVertex u S', cover_lift_delVertex G u S' hS'_cov, ?_⟩
              have hedge := graphEdgeCount_delVertex G u
              have hcard := cardFin_insertVertex_le u S'
              omega
            · -- CASE (b): Neither input of gate 0 is `z`, so `ia = 1 + u`, `ib = 1 + v` with `u ≠ v`!
              have hia_pos : 0 < ia.val := by
                by_cases h : ia.val = 0
                · exact absurd (Or.inl h) hcaseA
                · omega
              have hib_pos : 0 < ib.val := by
                by_cases h : ib.val = 0
                · exact absurd (Or.inr h) hcaseA
                · omega
              let u : Fin n := ⟨ia.val - 1, by omega⟩
              let v : Fin n := ⟨ib.val - 1, by omega⟩
              have huv : u ≠ v := fun heq => hab_eq (Fin.ext (by have := congrArg Fin.val heq; dsimp [u, v] at this; omega))
              have hia_eq : ia = ⟨1 + u.val, by omega⟩ := Fin.ext (by dsimp [u]; omega)
              have hib_eq : ib = ⟨1 + v.val, by omega⟩ := Fin.ext (by dsimp [v]; omega)
              let xuIdx : Fin (n + 1) := ⟨1 + u.val, by omega⟩
              let xvIdx : Fin (n + 1) := ⟨1 + v.val, by omega⟩
              have hsub := substCircuit_sound C hcomp.1 xuIdx (.inp xvIdx) trivial
              let Csub := substCircuit C xuIdx (.inp xvIdx)
              -- Gate 0 becomes `x_v ⊕ x_v = false`
              have hg0_zero : ∀ s, evalWireRef Csub s (.gate 0) = evalWireRef Csub s .zero := by
                intro s
                have hget' : Csub[0]? = some (substRef xuIdx (.inp xvIdx) (.inp ia), substRef xuIdx (.inp xvIdx) (.inp ib)) := by
                  simp [Csub, substCircuit, List.getElem?_map, h0]
                rw [evalWireRef_gate Csub s 0 _ _ hget' (substRef_wf xuIdx (.inp xvIdx) trivial 0 _ trivial)
                    (substRef_wf xuIdx (.inp xvIdx) trivial 0 _ trivial)]
                have hne_vu : xvIdx ≠ xuIdx := fun h => huv (Fin.ext (by have := congrArg Fin.val h; dsimp [xuIdx, xvIdx] at this; omega)).symm
                rw [hia_eq, hib_eq]
                change xor (evalWireRef Csub s (substRef xuIdx (.inp xvIdx) (.inp xuIdx)))
                           (evalWireRef Csub s (substRef xuIdx (.inp xvIdx) (.inp xvIdx))) = false
                simp [substRef, hne_vu, evalWireRef]
              -- Common neighbors `w ∈ N_G(u) ∩ N_G(v)`
              let cnbrs : List Nat := filterNat (fun w => if hw : w < n then G.adj u ⟨w, hw⟩ && G.adj v ⟨w, hw⟩ else false) n
              have hcnbrs_len : cnbrs.length = commonDeg G u v := length_filterNat _ n
              have hcnbrs_nd : cnbrs.Nodup := nodup_filterNat _ n
              let pickUW : Nat → Nat := fun w =>
                if h : ∃ hw : w < n, G.adj u ⟨w, hw⟩ = true then
                  (exists_gate_for_edge G C hcomp u ⟨w, h.1⟩ h.2).choose
                else 0
              let pickVW : Nat → Nat := fun w =>
                if h : ∃ hw : w < n, G.adj v ⟨w, hw⟩ = true then
                  (exists_gate_for_edge G C hcomp v ⟨w, h.1⟩ h.2).choose
                else 0
              let pickMaxW : Nat → Nat := fun w => max (pickUW w) (pickVW w)
              have hcnbr_spec : ∀ w ∈ cnbrs,
                  ∃ (hw : w < n), G.adj u ⟨w, hw⟩ = true ∧ G.adj v ⟨w, hw⟩ = true ∧
                    0 < pickUW w ∧ pickUW w < C.length ∧
                    0 < pickVW w ∧ pickVW w < C.length ∧
                    pickUW w ≠ pickVW w ∧
                    (∀ s, evalWireRef C s (.gate (pickUW w)) = edgeForm n u ⟨w, hw⟩ s) ∧
                    (∀ s, evalWireRef C s (.gate (pickVW w)) = edgeForm n v ⟨w, hw⟩ s) := by
                intro w hw_mem
                have ⟨hw_lt, hadj⟩ := (mem_filterNat _ n w).mp hw_mem
                simp only [hw_lt, ↓reduceDIte, Bool.and_eq_true] at hadj
                have ⟨hau_w, hav_w⟩ := hadj
                have hexu : ∃ hw : w < n, G.adj u ⟨w, hw⟩ = true := ⟨hw_lt, hau_w⟩
                have hexv : ∃ hw : w < n, G.adj v ⟨w, hw⟩ = true := ⟨hw_lt, hav_w⟩
                have hsu := (exists_gate_for_edge G C hcomp u ⟨w, hw_lt⟩ hau_w).choose_spec
                have hsv := (exists_gate_for_edge G C hcomp v ⟨w, hw_lt⟩ hav_w).choose_spec
                have hgu_eq : pickUW w = (exists_gate_for_edge G C hcomp u ⟨w, hw_lt⟩ hau_w).choose := by
                  simp [pickUW, hexu]
                have hgv_eq : pickVW w = (exists_gate_for_edge G C hcomp v ⟨w, hw_lt⟩ hav_w).choose := by
                  simp [pickVW, hexv]
                have hne_g : pickUW w ≠ pickVW w := by
                  intro heq
                  have huw : u ≠ ⟨w, hw_lt⟩ := fun h => by rw [← h, G.loopless] at hau_w; cases hau_w
                  have hvw : v ≠ ⟨w, hw_lt⟩ := fun h => by rw [← h, G.loopless] at hav_w; cases hav_w
                  have hf : ∀ s, edgeForm n u ⟨w, hw_lt⟩ s = edgeForm n v ⟨w, hw_lt⟩ s := by
                    intro s
                    have h1 := hsu.2.2 s; have h2 := hsv.2.2 s
                    rw [← hgu_eq] at h1; rw [← hgv_eq] at h2
                    rw [← h1, ← h2, heq]
                  have hbu := hf (basisState ⟨1 + u.val, by omega⟩)
                  rw [edgeForm_basis_x n u ⟨w, hw_lt⟩ u huw, edgeForm_basis_x n v ⟨w, hw_lt⟩ u hvw] at hbu
                  simp only [true_or, decide_true] at hbu
                  rcases of_decide_eq_true hbu.symm with huv' | huw'
                  · exact huv huv'
                  · exact huw huw'
                refine ⟨hw_lt, hau_w, hav_w, hgu_eq ▸ hsu.1, hgu_eq ▸ hsu.2.1,
                        hgv_eq ▸ hsv.1, hgv_eq ▸ hsv.2.1, hne_g,
                        fun s => hgu_eq ▸ hsu.2.2 s, fun s => hgv_eq ▸ hsv.2.2 s⟩
              -- For distinct common neighbors `w1 ≠ w2`, `pickMaxW w1 ≠ pickMaxW w2` because each
              -- `pickMaxW w` equals either `g_{u,w}` or `g_{v,w}`, whose edge form determines `w` uniquely!
              have hmax_inj : ∀ w1 w2, w1 ∈ cnbrs → w2 ∈ cnbrs → pickMaxW w1 = pickMaxW w2 → w1 = w2 := by
                intro w1 w2 hw1 hw2 heqm
                have s1 := hcnbr_spec w1 hw1
                have s2 := hcnbr_spec w2 hw2
                rcases s1 with ⟨h1lt, h1au, h1av, _, _, _, _, _, h1eu, h1ev⟩
                rcases s2 with ⟨h2lt, h2au, h2av, _, _, _, _, _, h2eu, h2ev⟩
                have h1ne_u : u ≠ ⟨w1, h1lt⟩ := fun h => by rw [← h, G.loopless] at h1au; cases h1au
                have h1ne_v : v ≠ ⟨w1, h1lt⟩ := fun h => by rw [← h, G.loopless] at h1av; cases h1av
                have h2ne_u : u ≠ ⟨w2, h2lt⟩ := fun h => by rw [← h, G.loopless] at h2au; cases h2au
                have h2ne_v : v ≠ ⟨w2, h2lt⟩ := fun h => by rw [← h, G.loopless] at h2av; cases h2av
                have hpair : ∀ (x y : Fin n), (x = u ∨ x = v) → (y = u ∨ y = v) →
                    x ≠ ⟨w1, h1lt⟩ → y ≠ ⟨w2, h2lt⟩ →
                    (∀ s, edgeForm n x ⟨w1, h1lt⟩ s = edgeForm n y ⟨w2, h2lt⟩ s) → w1 = w2 := by
                  intro x y hx hy hxw1 hyw2 hf
                  have hb := hf (basisState ⟨1 + w1, by omega⟩)
                  rw [edgeForm_basis_x n x ⟨w1, h1lt⟩ ⟨w1, h1lt⟩ hxw1,
                      edgeForm_basis_x n y ⟨w2, h2lt⟩ ⟨w1, h1lt⟩ hyw2] at hb
                  simp only [or_true, decide_true] at hb
                  rcases of_decide_eq_true hb.symm with hwy | hww
                  · rcases hy with rfl | rfl
                    · exact absurd hwy.symm h1ne_u
                    · exact absurd hwy.symm h1ne_v
                  · exact congrArg Fin.val hww
                unfold pickMaxW at heqm
                by_cases c1 : pickUW w1 ≤ pickVW w1 <;> by_cases c2 : pickUW w2 ≤ pickVW w2
                · rw [Nat.max_eq_right c1, Nat.max_eq_right c2] at heqm
                  exact hpair v v (Or.inr rfl) (Or.inr rfl) h1ne_v h2ne_v (fun s => by rw [← h1ev s, ← h2ev s, heqm])
                · rw [Nat.max_eq_right c1, Nat.max_eq_left (Nat.le_of_not_le c2)] at heqm
                  exact hpair v u (Or.inr rfl) (Or.inl rfl) h1ne_v h2ne_u (fun s => by rw [← h1ev s, ← h2eu s, heqm])
                · rw [Nat.max_eq_left (Nat.le_of_not_le c1), Nat.max_eq_right c2] at heqm
                  exact hpair u v (Or.inl rfl) (Or.inr rfl) h1ne_u h2ne_v (fun s => by rw [← h1eu s, ← h2ev s, heqm])
                · rw [Nat.max_eq_left (Nat.le_of_not_le c1), Nat.max_eq_left (Nat.le_of_not_le c2)] at heqm
                  exact hpair u u (Or.inl rfl) (Or.inl rfl) h1ne_u h2ne_u (fun s => by rw [← h1eu s, ← h2eu s, heqm])
              -- Assemble `ks`: gate 0 + (optional edge `{u, v}` gate) + common-neighbor duplicate gates
              let uvPart : List Nat :=
                if h : G.adj u v = true then [(exists_gate_for_edge G C hcomp u v h).choose] else []
              let ks : List Nat := 0 :: (uvPart ++ cnbrs.map pickMaxW)
              have hks_len : ks.length = 1 + (if G.adj u v then 1 else 0) + commonDeg G u v := by
                simp only [ks, List.length_cons, List.length_append, List.length_map, hcnbrs_len]
                by_cases h : G.adj u v = true
                · simp [uvPart, h]; omega
                · simp [uvPart, h]; omega
              have hks_nd : ks.Nodup := by
                have hcn_nd : (cnbrs.map pickMaxW).Nodup :=
                  map_nodup_of_inj pickMaxW cnbrs hmax_inj hcnbrs_nd
                have h0_not_cn : 0 ∉ cnbrs.map pickMaxW := by
                  intro hmem
                  rw [List.mem_map] at hmem
                  rcases hmem with ⟨w, hw, hpw⟩
                  have ⟨_, _, _, hpu, _, hpv, _, _, _, _⟩ := hcnbr_spec w hw
                  unfold pickMaxW at hpw
                  have : pickUW w ≤ max (pickUW w) (pickVW w) := Nat.le_max_left ..
                  omega
                rw [List.nodup_cons]
                refine ⟨?_, ?_⟩
                · intro hmem
                  rw [List.mem_append] at hmem
                  cases hmem with
                  | inl huv_m =>
                    unfold uvPart at huv_m
                    by_cases h : G.adj u v = true
                    · simp only [h, ↓reduceDIte, List.mem_singleton] at huv_m
                      have hpos := (exists_gate_for_edge G C hcomp u v h).choose_spec.1
                      omega
                    · simp [h] at huv_m
                  | inr hcn_m => exact h0_not_cn hcn_m
                · rw [List.nodup_append]
                  refine ⟨?_, hcn_nd, ?_⟩
                  · unfold uvPart
                    by_cases h : G.adj u v = true
                    · simp only [h, ↓reduceDIte]; exact List.nodup_cons.mpr ⟨List.not_mem_nil, List.nodup_nil⟩
                    · simp [h]
                  · intro g1 hg1 g2 hg2 heqg
                    subst heqg
                    unfold uvPart at hg1
                    by_cases h : G.adj u v = true
                    · simp only [h, ↓reduceDIte, List.mem_singleton] at hg1
                      rw [List.mem_map] at hg2
                      rcases hg2 with ⟨w, hw, hpw⟩
                      have ⟨hw_lt, hau_w, hav_w, _, _, _, _, _, heu, hev⟩ := hcnbr_spec w hw
                      have huv_ev := (exists_gate_for_edge G C hcomp u v h).choose_spec.2.2
                      have hne_uw : u ≠ ⟨w, hw_lt⟩ := fun heq => by rw [← heq, G.loopless] at hau_w; cases hau_w
                      have hne_vw : v ≠ ⟨w, hw_lt⟩ := fun heq => by rw [← heq, G.loopless] at hav_w; cases hav_w
                      have hcheck : ∀ x : Fin n, (x = u ∨ x = v) → x ≠ ⟨w, hw_lt⟩ →
                          (∀ s, edgeForm n u v s = edgeForm n x ⟨w, hw_lt⟩ s) → False := by
                        intro x _ hxw hf
                        have hb := hf (basisState ⟨1 + w, by omega⟩)
                        rw [edgeForm_basis_x n u v ⟨w, hw_lt⟩ huv, edgeForm_basis_x n x ⟨w, hw_lt⟩ ⟨w, hw_lt⟩ hxw] at hb
                        simp only [or_true, decide_true] at hb
                        rcases of_decide_eq_true hb with hwu | hwv
                        · exact hne_uw hwu.symm
                        · exact hne_vw hwv.symm
                      unfold pickMaxW at hpw
                      by_cases c : pickUW w ≤ pickVW w
                      · rw [Nat.max_eq_right c] at hpw
                        exact hcheck v (Or.inr rfl) hne_vw (fun s => by rw [← huv_ev s, ← hg1, ← hpw, hev s])
                      · rw [Nat.max_eq_left (Nat.le_of_not_le c)] at hpw
                        exact hcheck u (Or.inl rfl) hne_uw (fun s => by rw [← huv_ev s, ← hg1, ← hpw, heu s])
                    · simp [h] at hg1
              have hks_lt : ∀ k ∈ ks, k < Csub.length := by
                intro k hk
                rw [hsub.1]
                cases List.mem_cons.mp hk with
                | inl heq => subst heq; exact hCpos
                | inr hmem =>
                  rw [List.mem_append] at hmem
                  cases hmem with
                  | inl huv_m =>
                    unfold uvPart at huv_m
                    by_cases h : G.adj u v = true
                    · simp only [h, ↓reduceDIte, List.mem_singleton] at huv_m
                      subst huv_m
                      exact (exists_gate_for_edge G C hcomp u v h).choose_spec.2.1
                    · simp [h] at huv_m
                  | inr hcn_m =>
                    rw [List.mem_map] at hcn_m
                    rcases hcn_m with ⟨w, hw, rfl⟩
                    have ⟨_, _, _, _, hlu, _, hlv, _, _, _⟩ := hcnbr_spec w hw
                    unfold pickMaxW
                    by_cases c : pickUW w ≤ pickVW w
                    · rw [Nat.max_eq_right c]; exact hlv
                    · rw [Nat.max_eq_left (Nat.le_of_not_le c)]; exact hlu
              have hks_red : ∀ k ∈ ks, ∃ repl : WireRef (n + 1), WireRef.wf k repl ∧
                  ∀ s, evalWireRef Csub s (.gate k) = evalWireRef Csub s repl := by
                intro k hk
                cases List.mem_cons.mp hk with
                | inl heq => subst heq; exact ⟨.zero, trivial, hg0_zero⟩
                | inr hmem =>
                  rw [List.mem_append] at hmem
                  cases hmem with
                  | inl huv_m =>
                    unfold uvPart at huv_m
                    by_cases h : G.adj u v = true
                    · simp only [h, ↓reduceDIte, List.mem_singleton] at huv_m
                      subst huv_m
                      have hsp := (exists_gate_for_edge G C hcomp u v h).choose_spec
                      refine ⟨.inp ⟨0, by omega⟩, trivial, ?_⟩
                      intro s
                      have hsem := hsub.2.2.2 s (.gate _) hsp.2.1
                      simp only [substRef] at hsem
                      rw [hsem, hsp.2.2]
                      unfold edgeForm
                      have hne_z : (⟨0, by omega⟩ : Fin (n + 1)) ≠ xuIdx := by
                        intro heq; have := congrArg Fin.val heq; dsimp [xuIdx] at this; omega
                      have hne_vu : xvIdx ≠ xuIdx := fun heq =>
                        huv (Fin.ext (by have := congrArg Fin.val heq; dsimp [xuIdx, xvIdx] at this; omega)).symm
                      have hxu_eq : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) = xuIdx := rfl
                      have hxv_eq : (⟨1 + v.val, by omega⟩ : Fin (n + 1)) = xvIdx := rfl
                      simp only [hne_z, hxu_eq, hxv_eq, hne_vu, ↓reduceIte, evalWireRef]
                      cases s ⟨0, by omega⟩ <;> cases s xvIdx <;> rfl
                    · simp [h] at huv_m
                  | inr hcn_m =>
                    rw [List.mem_map] at hcn_m
                    rcases hcn_m with ⟨w, hw, rfl⟩
                    have ⟨hw_lt, hau_w, hav_w, _, hlu, _, hlv, hne_g, heu, hev⟩ := hcnbr_spec w hw
                    let gmin := min (pickUW w) (pickVW w)
                    have hmin_lt_max : gmin < pickMaxW w := by
                      unfold gmin pickMaxW
                      omega
                    refine ⟨.gate gmin, hmin_lt_max, ?_⟩
                    intro s
                    have heval_both : evalWireRef Csub s (.gate (pickUW w)) = evalWireRef Csub s (.gate (pickVW w)) := by
                      have h1 := hsub.2.2.2 s (.gate (pickUW w)) hlu
                      have h2 := hsub.2.2.2 s (.gate (pickVW w)) hlv
                      simp only [substRef] at h1 h2
                      rw [h1, h2, heu, hev]
                      unfold edgeForm
                      have hne_z : (⟨0, by omega⟩ : Fin (n + 1)) ≠ xuIdx := by
                        intro heq; have := congrArg Fin.val heq; dsimp [xuIdx] at this; omega
                      have hne_vu : xvIdx ≠ xuIdx := fun heq =>
                        huv (Fin.ext (by have := congrArg Fin.val heq; dsimp [xuIdx, xvIdx] at this; omega)).symm
                      have hne_wu : (⟨1 + w, by omega⟩ : Fin (n + 1)) ≠ xuIdx := by
                        intro heq
                        have : u = ⟨w, hw_lt⟩ := Fin.ext (by have h' := congrArg Fin.val heq; dsimp [xuIdx] at h' ⊢; omega)
                        rw [← this, G.loopless] at hau_w; cases hau_w
                      have hxu_eq : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) = xuIdx := rfl
                      have hxv_eq : (⟨1 + v.val, by omega⟩ : Fin (n + 1)) = xvIdx := rfl
                      simp only [hne_z, hxu_eq, hxv_eq, hne_vu, hne_wu, ↓reduceIte, evalWireRef]
                    unfold gmin pickMaxW
                    by_cases c : pickUW w ≤ pickVW w
                    · rw [Nat.max_eq_right c, Nat.min_eq_left c]; exact heval_both.symm
                    · rw [Nat.max_eq_left (Nat.le_of_not_le c), Nat.min_eq_right (Nat.le_of_not_le c)]; exact heval_both
              -- Delete all `1 + [G.adj u v] + commonDeg G u v` redundant gates simultaneously!
              have ⟨C2, φ, hC2_wf, hC2_len, hC2_φwf, hC2_sem⟩ :=
                deleteManyGates ks.length ks Csub rfl hsub.2.1 hks_nd hks_lt hks_red
              -- Show `C2` computes `F_{mergeVertex G u v}`!
              have hC2_comp : ComputesFG (mergeVertex G u v) C2 := by
                refine ⟨hC2_wf, ?_⟩
                intro a b hab_lt hab_adj
                have hau : a ≠ u := fun h => by subst h; simp [mergeVertex] at hab_adj
                have hbu : b ≠ u := fun h => by subst h; simp [mergeVertex] at hab_adj
                have hab_ne : a ≠ b := fun h => by subst h; omega
                -- Every edge `{a, b}` in `mergeVertex G u v` comes either from `{a, b}` in `G`,
                -- or (if `a = v`) from `{u, b}` in `G`, or (if `b = v`) from `{a, u}` in `G`!
                have hsrc : G.adj a b = true ∨ (a = v ∧ G.adj u b = true) ∨ (b = v ∧ G.adj a u = true) := by
                  unfold mergeVertex at hab_adj; dsimp at hab_adj
                  simp only [hau, hbu, or_self, ↓reduceIte, hab_ne] at hab_adj
                  by_cases hav : a = v
                  · subst hav; simp only [↓reduceIte, Bool.or_eq_true] at hab_adj
                    rcases hab_adj with h1 | h2
                    · exact Or.inl h1
                    · exact Or.inr (Or.inl ⟨rfl, h2⟩)
                  · by_cases hbv : b = v
                    · subst hbv; simp only [hav, ↓reduceIte, Bool.or_eq_true] at hab_adj
                      rcases hab_adj with h1 | h2
                      · exact Or.inl h1
                      · exact Or.inr (Or.inr ⟨rfl, h2⟩)
                    · simp only [hav, hbv, ↓reduceIte] at hab_adj
                      exact Or.inl hab_adj
                have hne_z : (⟨0, by omega⟩ : Fin (n + 1)) ≠ xuIdx := by
                  intro heq; have := congrArg Fin.val heq; dsimp [xuIdx] at this; omega
                have hne_a : (⟨1 + a.val, by omega⟩ : Fin (n + 1)) ≠ xuIdx := fun heq =>
                  hau (Fin.ext (by have := congrArg Fin.val heq; dsimp [xuIdx] at this; omega))
                have hne_b : (⟨1 + b.val, by omega⟩ : Fin (n + 1)) ≠ xuIdx := fun heq =>
                  hbu (Fin.ext (by have := congrArg Fin.val heq; dsimp [xuIdx] at this; omega))
                rcases hsrc with hG_ab | ⟨rfl, hG_ub⟩ | ⟨rfl, hG_au⟩
                · have ⟨r, hr, hrev⟩ := hcomp.2 a b hab_lt hG_ab
                  let r1 := substRef xuIdx (.inp xvIdx) r
                  have hr1 : WireRef.wf Csub.length r1 := hsub.2.2.1 r hr
                  refine ⟨φ r1, hC2_φwf r1 hr1, ?_⟩
                  intro s
                  rw [hC2_sem s r1 hr1, hsub.2.2.2 s r hr, hrev]
                  unfold edgeForm; simp only [hne_z, hne_a, hne_b, ↓reduceIte]
                · have ⟨g, _, hglt, hgev⟩ := exists_gate_for_edge G C hcomp u b hG_ub
                  have hr1 : WireRef.wf Csub.length (@WireRef.gate (n + 1) g) := by rw [hsub.1]; exact hglt
                  refine ⟨φ (@WireRef.gate (n + 1) g), hC2_φwf (@WireRef.gate (n + 1) g) hr1, ?_⟩
                  intro s
                  have h1 := hsub.2.2.2 s (@WireRef.gate (n + 1) g) hglt
                  simp only [substRef] at h1
                  rw [hC2_sem s (@WireRef.gate (n + 1) g) hr1, h1, hgev]
                  unfold edgeForm
                  have hxu_eq : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) = xuIdx := rfl
                  simp only [hne_z, hxu_eq, hne_b, ↓reduceIte, evalWireRef, xvIdx]
                · have ⟨g, _, hglt, hgev⟩ := exists_gate_for_edge G C hcomp a u hG_au
                  have hr1 : WireRef.wf Csub.length (@WireRef.gate (n + 1) g) := by rw [hsub.1]; exact hglt
                  refine ⟨φ (@WireRef.gate (n + 1) g), hC2_φwf (@WireRef.gate (n + 1) g) hr1, ?_⟩
                  intro s
                  have h1 := hsub.2.2.2 s (@WireRef.gate (n + 1) g) hglt
                  simp only [substRef] at h1
                  rw [hC2_sem s (@WireRef.gate (n + 1) g) hr1, h1, hgev]
                  unfold edgeForm
                  have hxu_eq : (⟨1 + u.val, by omega⟩ : Fin (n + 1)) = xuIdx := rfl
                  simp only [hne_z, hne_a, hxu_eq, ↓reduceIte, evalWireRef, xvIdx]
              have hsubl : Csub.length = C.length := hsub.1
              have hC2_le : C2.length ≤ L := by omega
              have ⟨S', hS'_cov, hS'_bd⟩ := lemma3_boyar_matthews_peralta_lower_bound L (mergeVertex G u v) C2 hC2_le hC2_comp
              refine ⟨insertVertex u S', cover_lift_mergeVertex G u v S' hS'_cov, ?_⟩
              have hedge := graphEdgeCount_mergeVertex G u v huv
              have hcard := cardFin_insertVertex_le u S'
              omega

/-- Canonical duplicate-free undirected edge list `graphEdgeList G = [(u, v) | u < v ∧ G.adj u v]`. -/
def rowEdges {n : Nat} (G : SimpleGraph n) (u : Fin n) : List (Fin n × Fin n) :=
  (filterNat (fun v => if hv : v < n then decide (u.val < v) && G.adj u ⟨v, hv⟩ else false) n).pmap
    (fun v hv => (u, ⟨v, hv⟩))
    (fun v hv => ((mem_filterNat _ n v).mp hv).1)

def graphEdgeListAux {n : Nat} (G : SimpleGraph n) : Nat → List (Fin n × Fin n)
  | 0 => []
  | k + 1 =>
    graphEdgeListAux G k ++
      if hk : k < n then rowEdges G ⟨k, hk⟩ else []

def graphEdgeList {n : Nat} (G : SimpleGraph n) : List (Fin n × Fin n) :=
  graphEdgeListAux G n

theorem graphEdgeList_length {n : Nat} (G : SimpleGraph n) :
    (graphEdgeList G).length = graphEdgeCount G := by
  unfold graphEdgeList graphEdgeCount
  suffices ∀ k, (graphEdgeListAux G k).length =
      sumNat (fun u => if hu : u < n then
        countNat (fun v => if hv : v < n then decide (u < v) && G.adj ⟨u, hu⟩ ⟨v, hv⟩ else false) n
      else 0) k by
    exact this n
  intro k
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [graphEdgeListAux, sumNat, List.length_append, ih]
    by_cases hk : k < n
    · simp only [hk, ↓reduceDIte, rowEdges, List.length_pmap, length_filterNat]
    · simp [hk]

theorem mem_rowEdges {n : Nat} (G : SimpleGraph n) (u : Fin n) (e : Fin n × Fin n) :
    e ∈ rowEdges G u ↔ e.1 = u ∧ u.val < e.2.val ∧ G.adj u e.2 = true := by
  unfold rowEdges
  simp only [List.mem_pmap]
  constructor
  · rintro ⟨v, hv_mem, heq⟩
    have ⟨hv_lt, hp⟩ := (mem_filterNat _ n v).mp hv_mem
    simp only [hv_lt, ↓reduceDIte, Bool.and_eq_true, decide_eq_true_eq] at hp
    have h1 : e.1 = u := congrArg Prod.fst heq.symm
    have h2 : e.2 = ⟨v, hv_lt⟩ := congrArg Prod.snd heq.symm
    rw [h2]
    exact ⟨h1, hp.1, hp.2⟩
  · rintro ⟨h1, hlt, hadj⟩
    refine ⟨e.2.val, (mem_filterNat _ n e.2.val).mpr ⟨e.2.isLt, ?_⟩, ?_⟩
    · simp only [e.2.isLt, ↓reduceDIte, Bool.and_eq_true, decide_eq_true_eq]
      exact ⟨hlt, hadj⟩
    · exact Prod.ext h1.symm (Fin.ext rfl)

theorem mem_graphEdgeListAux {n : Nat} (G : SimpleGraph n) :
    ∀ (k : Nat) (e : Fin n × Fin n),
      e ∈ graphEdgeListAux G k ↔ e.1.val < k ∧ e.1.val < e.2.val ∧ G.adj e.1 e.2 = true
  | 0, e => by simp [graphEdgeListAux]
  | k + 1, e => by
    simp only [graphEdgeListAux, List.mem_append, mem_graphEdgeListAux G k e]
    by_cases hk : k < n
    · simp only [hk, ↓reduceDIte, mem_rowEdges]
      constructor
      · intro h
        rcases h with ⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩
        · exact ⟨by omega, h2, h3⟩
        · rw [h1]; exact ⟨Nat.lt_succ_self k, h2, h3⟩
      · intro ⟨h1, h2, h3⟩
        by_cases heq : e.1.val = k
        · right
          have hf : e.1 = ⟨k, hk⟩ := Fin.ext heq
          refine ⟨hf, ?_, ?_⟩
          · omega
          · rw [← hf]; exact h3
        · left; exact ⟨by omega, h2, h3⟩
    · simp only [hk, ↓reduceDIte, List.not_mem_nil, or_false]
      constructor
      · intro ⟨h1, h2, h3⟩; exact ⟨by omega, h2, h3⟩
      · intro ⟨h1, h2, h3⟩; have := e.1.isLt; exact ⟨by omega, h2, h3⟩

theorem mem_graphEdgeList {n : Nat} (G : SimpleGraph n) (e : Fin n × Fin n) :
    e ∈ graphEdgeList G ↔ e.1.val < e.2.val ∧ G.adj e.1 e.2 = true := by
  unfold graphEdgeList
  rw [mem_graphEdgeListAux]
  exact ⟨fun ⟨_, h1, h2⟩ => ⟨h1, h2⟩, fun ⟨h1, h2⟩ => ⟨e.1.isLt, h1, h2⟩⟩

theorem nodup_rowEdges {n : Nat} (G : SimpleGraph n) (u : Fin n) :
    (rowEdges G u).Nodup := by
  unfold rowEdges
  apply nodup_pmap
  · intro a _ b _ heq
    exact congrArg (fun p => p.2.val) heq
  · exact nodup_filterNat _ n

theorem nodup_graphEdgeList {n : Nat} (G : SimpleGraph n) :
    (graphEdgeList G).Nodup := by
  unfold graphEdgeList
  suffices ∀ k, (graphEdgeListAux G k).Nodup from this n
  intro k
  induction k with
  | zero => exact List.nodup_nil
  | succ k ih =>
    simp only [graphEdgeListAux]
    by_cases hk : k < n
    · simp only [hk, ↓reduceDIte]
      rw [List.nodup_append]
      refine ⟨ih, nodup_rowEdges G ⟨k, hk⟩, ?_⟩
      intro a ha b hb heq
      subst heq
      have h1 := ((mem_graphEdgeListAux G k a).mp ha).1
      have h2 := ((mem_rowEdges G ⟨k, hk⟩ a).mp hb).1
      have hval : a.1.val = k := congrArg Fin.val h2
      omega
    · simp only [hk, ↓reduceDIte, List.append_nil]; exact ih

/-- Helper: find position of an element in a list if present. -/
def findIdxOpt {α : Type} [DecidableEq α] (x : α) : List α → Option Nat
  | [] => none
  | y :: ys =>
    if y = x then some 0
    else (findIdxOpt x ys).map (· + 1)

theorem findIdxOpt_spec {α : Type} [DecidableEq α] (x : α) :
    ∀ (l : List α) (i : Nat), findIdxOpt x l = some i → i < l.length ∧ l[i]? = some x
  | [], _, h => by simp [findIdxOpt] at h
  | y :: ys, i, h => by
    simp only [findIdxOpt] at h
    by_cases hyx : y = x
    · subst hyx; simp only [↓reduceIte, Option.some.injEq] at h; subst h; simp
    · simp only [hyx, ↓reduceIte] at h
      cases hsub : findIdxOpt x ys with
      | none => rw [hsub] at h; cases h
      | some j =>
        rw [hsub] at h
        simp only [Option.map_some, Option.some.injEq] at h
        subst h
        have ⟨hjlt, hjget⟩ := findIdxOpt_spec x ys j hsub
        exact ⟨Nat.succ_lt_succ hjlt, hjget⟩

theorem findIdxOpt_mem {α : Type} [DecidableEq α] (x : α) :
    ∀ (l : List α), x ∈ l → ∃ i, findIdxOpt x l = some i
  | [], h => by cases h
  | y :: ys, h => by
    simp only [findIdxOpt]
    by_cases hyx : y = x
    · exact ⟨0, by simp [hyx]⟩
    · simp only [hyx, ↓reduceIte]
      cases List.mem_cons.mp h with
      | inl h1 => exact absurd h1.symm hyx
      | inr h2 =>
        have ⟨j, hj⟩ := findIdxOpt_mem x ys h2
        exact ⟨j + 1, by simp [hj]⟩

theorem findIdxOpt_eq_none {α : Type} [DecidableEq α] (x : α) :
    ∀ (l : List α), findIdxOpt x l = none → x ∉ l
  | [], _, hmem => by cases hmem
  | y :: ys, h, hmem => by
    simp only [findIdxOpt] at h
    by_cases hyx : y = x
    · simp [hyx] at h
    · simp only [hyx, ↓reduceIte] at h
      cases hsub : findIdxOpt x ys with
      | none =>
        cases List.mem_cons.mp hmem with
        | inl h1 => exact hyx h1.symm
        | inr h2 => exact findIdxOpt_eq_none x ys hsub h2
      | some j => rw [hsub] at h; cases h

/-- Constructive upper-bound XOR circuit for Lemma 3 (`|E(G)| + |S|` gates). -/
def buildFGUpperCircuit {n : Nat} (G : SimpleGraph n) (S : Fin n → Bool) : XORCircuit (n + 1) :=
  let coverList : List Nat := filterNat (fun u => if hu : u < n then S ⟨u, hu⟩ else false) n
  let prefixGates : XORCircuit (n + 1) :=
    coverList.pmap (fun u hu => (.inp ⟨0, by omega⟩, .inp ⟨1 + u, by omega⟩))
      (fun u hu => ((mem_filterNat _ n u).mp hu).1)
  let edgeGates : XORCircuit (n + 1) :=
    (graphEdgeList G).map (fun e =>
      match findIdxOpt e.1.val coverList with
      | some idx => (.gate idx, .inp ⟨1 + e.2.val, by omega⟩)
      | none =>
        match findIdxOpt e.2.val coverList with
        | some idx => (.gate idx, .inp ⟨1 + e.1.val, by omega⟩)
        | none => (.zero, .zero))
  prefixGates ++ edgeGates

/-- Theorem 4.2 (Lemma 3 Constructive Upper Bound `D_XOR(F_G) ≤ |E(G)| + |S|`):
    For EVERY simple graph `G` and EVERY vertex cover `S` of `G`, `buildFGUpperCircuit G S`
    is well-formed, computes `F_G`, and has exact gate count `|E(G)| + |S|`. -/
theorem lemma3_fg_xor_upper_bound {n : Nat} (G : SimpleGraph n)
    (S : Fin n → Bool) (hS : IsVertexCover G S) :
    let C := buildFGUpperCircuit G S
    ComputesFG G C ∧ C.length = graphEdgeCount G + cardFin S := by
  unfold buildFGUpperCircuit
  let coverList : List Nat := filterNat (fun u => if hu : u < n then S ⟨u, hu⟩ else false) n
  let prefixGates : XORCircuit (n + 1) :=
    coverList.pmap (fun u hu => (.inp ⟨0, by omega⟩, .inp ⟨1 + u, by omega⟩))
      (fun u hu => ((mem_filterNat _ n u).mp hu).1)
  let edgeGates : XORCircuit (n + 1) :=
    (graphEdgeList G).map (fun e =>
      match findIdxOpt e.1.val coverList with
      | some idx => (.gate idx, .inp ⟨1 + e.2.val, by omega⟩)
      | none =>
        match findIdxOpt e.2.val coverList with
        | some idx => (.gate idx, .inp ⟨1 + e.1.val, by omega⟩)
        | none => (.zero, .zero))
  have hcov_len : coverList.length = cardFin S := length_filterNat _ n
  have hpre_len : prefixGates.length = cardFin S := by simp [prefixGates, hcov_len]
  have hedge_len : edgeGates.length = graphEdgeCount G := by simp [edgeGates, graphEdgeList_length]
  have hlen : (prefixGates ++ edgeGates).length = graphEdgeCount G + cardFin S := by
    rw [List.length_append, hpre_len, hedge_len]; omega
  have hpre_get : ∀ (idx : Nat) (u : Nat) (hu : u < n),
      idx < coverList.length → coverList[idx]? = some u →
      prefixGates[idx]? = some (.inp ⟨0, by omega⟩, .inp ⟨1 + u, by omega⟩) := by
    intro idx u hu hidx hget
    -- Prove via induction on `pmap`
    suffices ∀ (l : List Nat) (H : ∀ x ∈ l, x < n) (j : Nat),
        l[j]? = some u →
        (l.pmap (fun (x : Nat) (hx : x < n) =>
          (@WireRef.inp (n + 1) ⟨0, by omega⟩, @WireRef.inp (n + 1) ⟨1 + x, by omega⟩)) H)[j]? =
          some (@WireRef.inp (n + 1) ⟨0, by omega⟩, @WireRef.inp (n + 1) ⟨1 + u, by omega⟩) by
      exact this coverList _ idx hget
    intro l
    induction l with
    | nil => intro _ j hj; simp at hj
    | cons x xs ih =>
      intro H j hj
      cases j with
      | zero =>
        simp only [List.getElem?_cons_zero, Option.some.injEq] at hj
        subst hj; rfl
      | succ j' =>
        simp only [List.getElem?_cons_succ] at hj
        simp only [List.pmap, List.getElem?_cons_succ]
        exact ih (fun y hy => H y (List.mem_cons_of_mem _ hy)) j' hj
  have hwf : (prefixGates ++ edgeGates).wf := by
    intro k a b hk
    by_cases hkpre : k < prefixGates.length
    · rw [List.getElem?_append_left hkpre] at hk
      have hidx : k < coverList.length := by omega
      cases hc : coverList[k]? with
      | none => have := List.getElem?_eq_none_iff.mp hc; omega
      | some u =>
        have hu_mem : u ∈ coverList := List.mem_of_getElem? hc
        have hu_lt : u < n := ((mem_filterNat _ n u).mp hu_mem).1
        have hp := hpre_get k u hu_lt hidx hc
        rw [hp] at hk
        simp only [Option.some.injEq, Prod.mk.injEq] at hk
        rcases hk with ⟨rfl, rfl⟩
        exact ⟨trivial, trivial⟩
    · rw [List.getElem?_append_right (Nat.le_of_not_lt hkpre)] at hk
      simp only [edgeGates, List.getElem?_map] at hk
      cases he : (graphEdgeList G)[k - prefixGates.length]? with
      | none => rw [he] at hk; cases hk
      | some e =>
        rw [he] at hk
        simp only [Option.map_some, Option.some.injEq] at hk
        cases hf1 : findIdxOpt e.1.val coverList with
        | some idx =>
          rw [hf1] at hk
          simp only [Prod.mk.injEq] at hk
          rcases hk with ⟨rfl, rfl⟩
          have hlt := (findIdxOpt_spec e.1.val coverList idx hf1).1
          exact ⟨by simp only [WireRef.wf]; omega, trivial⟩
        | none =>
          rw [hf1] at hk
          cases hf2 : findIdxOpt e.2.val coverList with
          | some idx =>
            rw [hf2] at hk
            simp only [Prod.mk.injEq] at hk
            rcases hk with ⟨rfl, rfl⟩
            have hlt := (findIdxOpt_spec e.2.val coverList idx hf2).1
            exact ⟨by simp only [WireRef.wf]; omega, trivial⟩
          | none =>
            rw [hf2] at hk
            simp only [Prod.mk.injEq] at hk
            rcases hk with ⟨rfl, rfl⟩
            exact ⟨trivial, trivial⟩
  refine ⟨⟨hwf, ?_⟩, hlen⟩
  intro u v huv_lt huv_adj
  have he_mem : (u, v) ∈ graphEdgeList G := (mem_graphEdgeList G (u, v)).mpr ⟨huv_lt, huv_adj⟩
  have ⟨eIdx, heIdx⟩ := findIdxOpt_mem (u, v) (graphEdgeList G) he_mem
  have ⟨heIdx_lt, heIdx_get⟩ := findIdxOpt_spec (u, v) (graphEdgeList G) eIdx heIdx
  let gIdx := prefixGates.length + eIdx
  have hgIdx_lt : gIdx < (prefixGates ++ edgeGates).length := by
    rw [List.length_append]; simp [edgeGates]; omega
  refine ⟨.gate gIdx, hgIdx_lt, ?_⟩
  intro s
  have hg_get : (prefixGates ++ edgeGates)[gIdx]? =
      some (match findIdxOpt u.val coverList with
            | some idx => (.gate idx, .inp ⟨1 + v.val, by omega⟩)
            | none =>
              match findIdxOpt v.val coverList with
              | some idx => (.gate idx, .inp ⟨1 + u.val, by omega⟩)
              | none => (.zero, .zero)) := by
    rw [List.getElem?_append_right (Nat.le_add_right _ _)]
    have hsub : gIdx - prefixGates.length = eIdx := by omega
    rw [hsub]
    simp [edgeGates, List.getElem?_map, heIdx_get]
  have heval_pre : ∀ (w : Fin n) (idx : Nat), findIdxOpt w.val coverList = some idx →
      idx < prefixGates.length ∧
      evalWireRef (prefixGates ++ edgeGates) s (.gate idx) =
        xor (s ⟨0, by omega⟩) (s ⟨1 + w.val, by omega⟩) := by
    intro w idx hf
    have ⟨hilt, hget⟩ := findIdxOpt_spec w.val coverList idx hf
    have hp_lt : idx < prefixGates.length := by rw [hpre_len, hcov_len] at *; omega
    have hpg : (prefixGates ++ edgeGates)[idx]? = some (.inp ⟨0, by omega⟩, .inp ⟨1 + w.val, by omega⟩) := by
      rw [List.getElem?_append_left hp_lt]
      exact hpre_get idx w.val w.isLt hilt hget
    refine ⟨hp_lt, ?_⟩
    rw [evalWireRef_gate _ s idx _ _ hpg trivial trivial]
    rfl
  cases hf1 : findIdxOpt u.val coverList with
  | some idx =>
    rw [hf1] at hg_get
    have ⟨hp_lt, hp_ev⟩ := heval_pre u idx hf1
    rw [evalWireRef_gate _ s gIdx _ _ hg_get (by simp only [WireRef.wf]; omega) trivial]
    rw [hp_ev]
    dsimp only [edgeForm, evalWireRef]
    cases s ⟨0, by omega⟩ <;> cases s ⟨1 + u.val, by omega⟩ <;> cases s ⟨1 + v.val, by omega⟩ <;> rfl
  | none =>
    have hu_not : S u = false := by
      cases hSu : S u
      · rfl
      · exfalso
        have hum : u.val ∈ coverList := (mem_filterNat _ n u.val).mpr ⟨u.isLt, by simp [u.isLt, hSu]⟩
        exact findIdxOpt_eq_none u.val coverList hf1 hum
    have hv_true : S v = true := by
      cases hS u v huv_adj with
      | inl h => rw [hu_not] at h; cases h
      | inr h => exact h
    have hv_mem : v.val ∈ coverList := (mem_filterNat _ n v.val).mpr ⟨v.isLt, by simp [v.isLt, hv_true]⟩
    have ⟨idx, hf2⟩ := findIdxOpt_mem v.val coverList hv_mem
    rw [hf1, hf2] at hg_get
    have ⟨hp_lt, hp_ev⟩ := heval_pre v idx hf2
    rw [evalWireRef_gate _ s gIdx _ _ hg_get (by simp only [WireRef.wf]; omega) trivial]
    rw [hp_ev]
    dsimp only [edgeForm, evalWireRef]
    cases s ⟨0, by omega⟩ <;> cases s ⟨1 + u.val, by omega⟩ <;> cases s ⟨1 + v.val, by omega⟩ <;> rfl

/-- Theorem 4.3 (Exact `D_XOR(F_G) = |E(G)| + τ(G)`):
    Combines Theorems 4.1 and 4.2 for any minimum vertex cover `(S, τ)` of `G`. -/
theorem lemma3_exact_dxor_fg {n : Nat} (G : SimpleGraph n) (S : Fin n → Bool) (τ : Nat)
    (hmin : IsMinVertexCover G S τ) :
    (∃ C : XORCircuit (n + 1), ComputesFG G C ∧ C.length = graphEdgeCount G + τ) ∧
    (∀ C : XORCircuit (n + 1), ComputesFG G C → graphEdgeCount G + τ ≤ C.length) := by
  constructor
  · have ⟨hcomp, hlen⟩ := lemma3_fg_xor_upper_bound G S hmin.1
    exact ⟨buildFGUpperCircuit G S, hcomp, by rw [hlen, hmin.2.1]⟩
  · intro C hcomp
    have ⟨T, hTcov, hTbd⟩ := lemma3_boyar_matthews_peralta_lower_bound C.length G C (Nat.le_refl _) hcomp
    have hτ := hmin.2.2 T hTcov
    omega

/-! ============================================================================
    SECTION 5: Executable Lemma 4 Hamiltonian-Path CNOT Synthesis (`synthBG`)
               and End-to-End Theorem 5 Parity-Rounding Reduction
    ============================================================================ -/

/-- Wire index constructors on `Fin (n + 1 + m)`: `z = 0`, `x_u = 1 + u`, `y_e = n + 1 + e`. -/
def zWire (n m : Nat) : Fin (n + 1 + m) := ⟨0, by omega⟩
def xWire {n m : Nat} (u : Fin n) : Fin (n + 1 + m) := ⟨1 + u.val, by omega⟩
def yWire {n m : Nat} (e : Fin m) : Fin (n + 1 + m) := ⟨n + 1 + e.val, by omega⟩

/-- Gadget 1 (`1` CNOT gate): `CNOT(x_u, z)` toggles `z ← z ⊕ x_u`. -/
def toggleZGate {n m : Nat} (u : Fin n) : CNOTGate (n + 1 + m) where
  ctrl := xWire u
  tgt := zWire n m
  hne := by intro h; have := congrArg Fin.val h; dsimp [xWire, zWire] at this; omega

/-- Gadget 2 (`2` CNOT gates): for non-path edge `e = {u, w}` while `z` holds `z₀ ⊕ x_u`:
    `[CNOT(z, y_e), CNOT(x_w, y_e)]` maps `y_e ← y_e ⊕ z₀ ⊕ x_u ⊕ x_w`, preserving `z` and `x`. -/
def nonPathEdgeGadget {n m : Nat} (w : Fin n) (e : Fin m) : List (CNOTGate (n + 1 + m)) :=
  [ { ctrl := zWire n m, tgt := yWire e,
      hne := by intro h; have := congrArg Fin.val h; dsimp [zWire, yWire] at this; omega },
    { ctrl := xWire w, tgt := yWire e,
      hne := by intro h; have := congrArg Fin.val h; dsimp [xWire, yWire] at this; omega } ]

/-- Gadget 3 (`3` CNOT gates): for Hamiltonian-path edge `e = {u, v}` while `z` holds `z₀ ⊕ x_u`:
    `[CNOT(x_v, z), CNOT(z, y_e), CNOT(x_u, z)]` simultaneously maps `y_e ← y_e ⊕ z₀ ⊕ x_u ⊕ x_v`
    AND advances `z` from `z₀ ⊕ x_u` to `z₀ ⊕ x_v`! -/
def pathStepGadget {n m : Nat} (u v : Fin n) (e : Fin m) : List (CNOTGate (n + 1 + m)) :=
  [ { ctrl := xWire v, tgt := zWire n m,
      hne := by intro h; have := congrArg Fin.val h; dsimp [xWire, zWire] at this; omega },
    { ctrl := zWire n m, tgt := yWire e,
      hne := by intro h; have := congrArg Fin.val h; dsimp [zWire, yWire] at this; omega },
    { ctrl := xWire u, tgt := zWire n m,
      hne := by intro h; have := congrArg Fin.val h; dsimp [xWire, zWire] at this; omega } ]

/-- Helper: check if an undirected edge `e = (a, b)` matches unordered pair `{u, v}`. -/
def sameUndirEdge {n : Nat} (e : Fin n × Fin n) (u v : Fin n) : Bool :=
  (decide (e.1 = u) && decide (e.2 = v)) || (decide (e.1 = v) && decide (e.2 = u))

/-- Canonical edge list index `e : Fin edges.length` matching `{u, v}` (returns `Option (Fin m)`). -/
def findEdgeIdx {n : Nat} (edges : List (Fin n × Fin n)) (u v : Fin n) : Option (Fin edges.length) :=
  let rec go : (l : List (Fin n × Fin n)) → Nat → Option Nat
    | [], _ => none
    | e :: rest, idx => if sameUndirEdge e u v then some idx else go rest (idx + 1)
  match go edges 0 with
  | none => none
  | some idx => if hlt : idx < edges.length then some ⟨idx, hlt⟩ else none

/-- Whether edge index `e` is one of the `k - 1` consecutive edges of `path`. -/
def isPathEdge {n : Nat} (e : Fin n × Fin n) : List (Fin n) → Bool
  | [] => false
  | [_] => false
  | u :: v :: rest => sameUndirEdge e u v || isPathEdge e (v :: rest)

/-- For a non-path edge `(a, b)`, its owner index along `path` is the FIRST position `i` where
    `path[i] = a` or `path[i] = b`, together with the opposite endpoint. -/
def edgeOwner {n : Nat} (e : Fin n × Fin n) : List (Fin n) → Option (Nat × Fin n)
  | [] => none
  | p :: rest =>
    if e.1 = p then some (0, e.2)
    else if e.2 = p then some (0, e.1)
    else (edgeOwner e rest).map (fun q => (q.1 + 1, q.2))

/-- Collect all non-path edges `(eIdx, otherEndpoint)` assigned to path step `step`. -/
def nonPathEdgesAtStep {n : Nat} (edges : List (Fin n × Fin n)) (path : List (Fin n)) (step : Nat) :
    List (Fin edges.length × Fin n) :=
  (List.finRange edges.length).filterMap (fun eIdx =>
    let e := edges.get eIdx
    if isPathEdge e path then none
    else match edgeOwner e path with
      | some (ownerStep, other) => if ownerStep = step then some (eIdx, other) else none
      | none => none)

/-- Emit the walk of CNOT gates along `path` starting at index `step`, given the remaining suffix. -/
def synthWalk {n : Nat} (edges : List (Fin n × Fin n)) (path : List (Fin n)) :
    Nat → List (Fin n) → List (CNOTGate (n + 1 + edges.length))
  | _, [] => []
  | step, [u] =>
    let localGates := (nonPathEdgesAtStep edges path step).flatMap (fun p => nonPathEdgeGadget p.2 p.1)
    localGates ++ [toggleZGate u]
  | step, u :: v :: rest =>
    let localGates := (nonPathEdgesAtStep edges path step).flatMap (fun p => nonPathEdgeGadget p.2 p.1)
    let stepGates :=
      match findEdgeIdx edges u v with
      | some eIdx => pathStepGadget u v eIdx
      | none => []
    localGates ++ stepGates ++ synthWalk edges path (step + 1) (v :: rest)

/-- Complete executable Lemma 4 Hamiltonian-path CNOT synthesis for `B_G`:
    - `path = []`: empty circuit (`0` gates, valid when `m = 0`),
    - `path = p₀ :: rest`: `[toggleZGate p₀] ++ synthWalk edges path 0 (p₀ :: rest)` (`2m + k + 1` gates!). -/
def synthBG {n : Nat} (edges : List (Fin n × Fin n)) (path : List (Fin n)) :
    List (CNOTGate (n + 1 + edges.length)) :=
  match path with
  | [] => []
  | p0 :: _ => [toggleZGate p0] ++ synthWalk edges path 0 path

/-- Helper state predicate: `s` agrees with `s0` on all `x`-wires, has `z = s0 z ⊕ s0 x_cur`,
    and for every edge `e : Fin m`, `s (yWire e)` equals `s0 (yWire e) ⊕ [e ∈ done] · F_G(s0)_e`. -/
def SynthInv {n : Nat} (edges : List (Fin n × Fin n)) (s0 s : State (n + 1 + edges.length))
    (curZ : Option (Fin n)) (done : Fin edges.length → Bool) : Prop :=
  (s (zWire n edges.length) =
    match curZ with
    | none => s0 (zWire n edges.length)
    | some u => xor (s0 (zWire n edges.length)) (s0 (xWire u))) ∧
  (∀ u : Fin n, s (xWire u) = s0 (xWire u)) ∧
  (∀ e : Fin edges.length,
    let (a, b) := edges.get e
    s (yWire e) =
      if done e then
        xor (s0 (yWire e)) (xor (s0 (zWire n edges.length)) (xor (s0 (xWire a)) (s0 (xWire b))))
      else s0 (yWire e))

theorem nonPathEdgeGadget_preserves_inv {n : Nat} (edges : List (Fin n × Fin n))
    (s0 s : State (n + 1 + edges.length)) (u w : Fin n) (e : Fin edges.length)
    (done : Fin edges.length → Bool)
    (hinv : SynthInv edges s0 s (some u) done)
    (hnotdone : done e = false)
    (he : sameUndirEdge (edges.get e) u w = true) :
    SynthInv edges s0 (evalCNOTCircuit (nonPathEdgeGadget w e) s) (some u)
      (fun j => if j = e then true else done j) := by
  have ⟨hz, hx, hy⟩ := hinv
  have hzy : zWire n edges.length ≠ yWire e := by
    intro h; have := congrArg Fin.val h; dsimp [zWire, yWire] at this; omega
  have hxy : ∀ v : Fin n, xWire v ≠ yWire e := by
    intro v h; have := congrArg Fin.val h; dsimp [xWire, yWire] at this; omega
  refine ⟨?_, ?_, ?_⟩
  · simp [nonPathEdgeGadget, evalCNOTCircuit, applyCNOT, hzy, hz]
  · intro v; simp [nonPathEdgeGadget, evalCNOTCircuit, applyCNOT, hxy v, hx v]
  · intro j
    by_cases hje : j = e
    · subst hje
      have hye : s (yWire j) = s0 (yWire j) := by
        have := hy j; rw [hnotdone] at this; exact this
      simp only [nonPathEdgeGadget, evalCNOTCircuit, applyCNOT, ↓reduceIte, hxy w, hz, hx w, hye]
      have hpair : (edges.get j).1 = u ∧ (edges.get j).2 = w ∨
          (edges.get j).1 = w ∧ (edges.get j).2 = u := by
        unfold sameUndirEdge at he
        simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at he
        exact he
      rcases hpair with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · rw [h1, h2]
        cases s0 (yWire j) <;> cases s0 (zWire n edges.length) <;> cases s0 (xWire u) <;> cases s0 (xWire w) <;> rfl
      · rw [h1, h2]
        cases s0 (yWire j) <;> cases s0 (zWire n edges.length) <;> cases s0 (xWire u) <;> cases s0 (xWire w) <;> rfl
    · have hyne : (@yWire n edges.length j) ≠ (@yWire n edges.length e) :=
        fun h => hje (Fin.ext (by have := congrArg Fin.val h; dsimp [yWire] at this; omega))
      simp only [nonPathEdgeGadget, evalCNOTCircuit, applyCNOT, hje, hyne, ↓reduceIte]
      exact hy j

theorem pathStepGadget_preserves_inv {n : Nat} (edges : List (Fin n × Fin n))
    (s0 s : State (n + 1 + edges.length)) (u v : Fin n) (e : Fin edges.length)
    (done : Fin edges.length → Bool)
    (hinv : SynthInv edges s0 s (some u) done)
    (hnotdone : done e = false)
    (he : sameUndirEdge (edges.get e) u v = true) :
    SynthInv edges s0 (evalCNOTCircuit (pathStepGadget u v e) s) (some v)
      (fun j => if j = e then true else done j) := by
  have ⟨hz, hx, hy⟩ := hinv
  have hzy : zWire n edges.length ≠ yWire e := by
    intro h; have := congrArg Fin.val h; dsimp [zWire, yWire] at this; omega
  have hxz : ∀ w : Fin n, xWire w ≠ zWire n edges.length := by
    intro w h; have := congrArg Fin.val h; dsimp [xWire, zWire] at this; omega
  have hxy : ∀ w : Fin n, xWire w ≠ yWire e := by
    intro w h; have := congrArg Fin.val h; dsimp [xWire, yWire] at this; omega
  refine ⟨?_, ?_, ?_⟩
  · simp only [pathStepGadget, evalCNOTCircuit, applyCNOT, ↓reduceIte, hzy, hxz u, hxy u, hz, hx u, hx v]
    cases s0 (zWire n edges.length) <;> cases s0 (xWire u) <;> cases s0 (xWire v) <;> rfl
  · intro w; simp [pathStepGadget, evalCNOTCircuit, applyCNOT, hxz w, hxy w, hx w]
  · intro j
    by_cases hje : j = e
    · subst hje
      have hye : s (yWire j) = s0 (yWire j) := by
        have := hy j; rw [hnotdone] at this; exact this
      simp only [pathStepGadget, evalCNOTCircuit, applyCNOT, ↓reduceIte, hzy.symm, hz, hx v, hye]
      have hpair : (edges.get j).1 = u ∧ (edges.get j).2 = v ∨
          (edges.get j).1 = v ∧ (edges.get j).2 = u := by
        unfold sameUndirEdge at he
        simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at he
        exact he
      rcases hpair with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · rw [h1, h2]
        cases s0 (yWire j) <;> cases s0 (zWire n edges.length) <;> cases s0 (xWire u) <;> cases s0 (xWire v) <;> rfl
      · rw [h1, h2]
        cases s0 (yWire j) <;> cases s0 (zWire n edges.length) <;> cases s0 (xWire u) <;> cases s0 (xWire v) <;> rfl
    · have hyne : (@yWire n edges.length j) ≠ (@yWire n edges.length e) :=
        fun h => hje (Fin.ext (by have := congrArg Fin.val h; dsimp [yWire] at this; omega))
      have hynz : (@yWire n edges.length j) ≠ zWire n edges.length := by
        intro h; have := congrArg Fin.val h; dsimp [yWire, zWire] at this; omega
      simp only [pathStepGadget, evalCNOTCircuit, applyCNOT, hje, hyne, hynz, ↓reduceIte]
      exact hy j

theorem toggleZGate_init {n : Nat} (edges : List (Fin n × Fin n))
    (s0 : State (n + 1 + edges.length)) (p0 : Fin n) :
    SynthInv edges s0 (applyCNOT (toggleZGate p0) s0) (some p0) (fun _ => false) := by
  unfold SynthInv toggleZGate applyCNOT
  have hxz : ∀ w : Fin n, xWire w ≠ zWire n edges.length := by
    intro w h; have := congrArg Fin.val h; dsimp [xWire, zWire] at this; omega
  have hyz : ∀ e : Fin edges.length, yWire e ≠ zWire n edges.length := by
    intro e h; have := congrArg Fin.val h; dsimp [yWire, zWire] at this; omega
  refine ⟨by simp, fun w => by simp [hxz w], fun e => by simp [hyz e]⟩

theorem toggleZGate_finish {n : Nat} (edges : List (Fin n × Fin n))
    (s0 s : State (n + 1 + edges.length)) (u : Fin n)
    (hinv : SynthInv edges s0 s (some u) (fun _ => true)) :
    applyCNOT (toggleZGate u) s = evalBG n edges s0 := by
  have ⟨hz, hx, hy⟩ := hinv
  funext i
  unfold toggleZGate applyCNOT evalBG
  by_cases hi0 : i.val = 0
  · have hiz : i = zWire n edges.length := Fin.ext hi0
    have hilt : i.val < n + 1 := by omega
    rw [hiz]
    have h0lt : (zWire n edges.length).val < n + 1 := by dsimp [zWire]; omega
    simp only [↓reduceIte, h0lt, ↓reduceDIte, hz, hx u]
    cases s0 (zWire n edges.length) <;> cases s0 (xWire u) <;> rfl
  · by_cases hilt : i.val < n + 1
    · let w : Fin n := ⟨i.val - 1, by omega⟩
      have hiw : i = xWire w := Fin.ext (by dsimp [xWire, w]; omega)
      have hne : i ≠ zWire n edges.length := fun h => hi0 (congrArg Fin.val h)
      simp only [hne, ↓reduceIte, hilt, ↓reduceDIte]
      rw [hiw, hx w]
    · let e : Fin edges.length := ⟨i.val - (n + 1), by omega⟩
      have hie : i = yWire e := Fin.ext (by dsimp [yWire, e]; omega)
      have hne : i ≠ zWire n edges.length := fun h => hi0 (congrArg Fin.val h)
      simp only [hne, ↓reduceIte, hilt, ↓reduceDIte]
      have hye := hy e
      simp only [↓reduceIte] at hye
      have hsi : s i = s (yWire e) := congrArg s hie
      have hs0i : s0 i = s0 (yWire e) := congrArg s0 hie
      rw [hsi, hye, ← hs0i]
      rfl

/-! Helper lemmas connecting `findEdgeIdx`, `isPathEdge`, `edgeOwner`, `nonPathEdgesAtStep`,
    and `synthWalk` for any duplicate-free Hamiltonian-path vertex cover of `G`. -/

theorem findEdgeIdx_sound {n : Nat} (edges : List (Fin n × Fin n)) (u v : Fin n)
    (eIdx : Fin edges.length) (h : findEdgeIdx edges u v = some eIdx) :
    sameUndirEdge (edges.get eIdx) u v = true := by
  unfold findEdgeIdx at h
  suffices ∀ (l : List (Fin n × Fin n)) (base idx : Nat),
      findEdgeIdx.go u v l base = some idx →
      base ≤ idx ∧ idx < base + l.length ∧
      ∀ (hlt : idx - base < l.length), sameUndirEdge (l.get ⟨idx - base, hlt⟩) u v = true by
    cases hgo : findEdgeIdx.go u v edges 0 with
    | none => rw [hgo] at h; cases h
    | some idx =>
      rw [hgo] at h
      have ⟨_, hlt, hsame⟩ := this edges 0 idx hgo
      simp only [Nat.zero_add] at hlt
      simp only [hlt, ↓reduceDIte, Option.some.injEq] at h
      subst h
      exact hsame hlt
  intro l
  induction l with
  | nil => intro base idx hgo; simp [findEdgeIdx.go] at hgo
  | cons e rest ih =>
    intro base idx hgo
    simp only [findEdgeIdx.go] at hgo
    by_cases hs : sameUndirEdge e u v = true
    · simp only [hs, ↓reduceIte, Option.some.injEq] at hgo
      subst hgo
      refine ⟨Nat.le_refl _, by simp, ?_⟩
      intro hlt; simp [hs]
    · simp only [hs] at hgo
      have ⟨hle, hlt, hsame⟩ := ih (base + 1) idx hgo
      refine ⟨by omega, by simp; omega, ?_⟩
      intro hsub
      have hget : (e :: rest).get ⟨idx - base, hsub⟩ = rest.get ⟨idx - (base + 1), by simp at hsub; omega⟩ := by
        have hidx_eq : idx - base = (idx - (base + 1)) + 1 := by omega
        have hf : (⟨idx - base, hsub⟩ : Fin (e :: rest).length) =
            (⟨(idx - (base + 1)) + 1, by simp at hsub ⊢; omega⟩ : Fin (e :: rest).length) :=
          Fin.ext hidx_eq
        rw [hf]; rfl
      rw [hget]
      exact hsame (by simp at hsub; omega)

theorem findEdgeIdx_some_of_mem {n : Nat} (edges : List (Fin n × Fin n)) (u v : Fin n)
    (e0 : Fin n × Fin n) (he0 : e0 ∈ edges) (hsame : sameUndirEdge e0 u v = true) :
    ∃ eIdx : Fin edges.length, findEdgeIdx edges u v = some eIdx := by
  unfold findEdgeIdx
  suffices ∀ (l : List (Fin n × Fin n)) (base : Nat),
      (∃ e ∈ l, sameUndirEdge e u v = true) →
      ∃ idx, findEdgeIdx.go u v l base = some idx ∧ base ≤ idx ∧ idx < base + l.length by
    have ⟨idx, hgo, _, hlt⟩ := this edges 0 ⟨e0, he0, hsame⟩
    simp only [Nat.zero_add] at hlt
    refine ⟨⟨idx, hlt⟩, ?_⟩
    rw [hgo]; simp [hlt]
  intro l
  induction l with
  | nil => intro _ ⟨_, hm, _⟩; cases hm
  | cons e rest ih =>
    intro base ⟨e1, hm, hs1⟩
    simp only [findEdgeIdx.go]
    by_cases hs : sameUndirEdge e u v = true
    · exact ⟨base, by simp [hs], Nat.le_refl _, by simp⟩
    · simp only [hs]
      have hne : e1 ≠ e := fun heq => hs (heq ▸ hs1)
      have hm' : e1 ∈ rest := by
        cases List.mem_cons.mp hm with
        | inl h => exact absurd h hne
        | inr h => exact h
      have ⟨idx, hgo, hle, hlt⟩ := ih (base + 1) ⟨e1, hm', hs1⟩
      exact ⟨idx, hgo, by omega, by simp; omega⟩

theorem sameUndirEdge_unique_in_graphEdgeList {n : Nat} (G : SimpleGraph n)
    (e1 e2 : Fin n × Fin n) (h1 : e1 ∈ graphEdgeList G) (h2 : e2 ∈ graphEdgeList G)
    (u v : Fin n) (hs1 : sameUndirEdge e1 u v = true) (hs2 : sameUndirEdge e2 u v = true) :
    e1 = e2 := by
  have ⟨hlt1, _⟩ := (mem_graphEdgeList G e1).mp h1
  have ⟨hlt2, _⟩ := (mem_graphEdgeList G e2).mp h2
  unfold sameUndirEdge at hs1 hs2
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at hs1 hs2
  rcases hs1 with ⟨h1a, h1b⟩ | ⟨h1a, h1b⟩ <;> rcases hs2 with ⟨h2a, h2b⟩ | ⟨h2a, h2b⟩
  · exact Prod.ext (h1a.trans h2a.symm) (h1b.trans h2b.symm)
  · rw [h1a, h1b] at hlt1; rw [h2a, h2b] at hlt2; omega
  · rw [h1a, h1b] at hlt1; rw [h2a, h2b] at hlt2; omega
  · exact Prod.ext (h1a.trans h2a.symm) (h1b.trans h2b.symm)

theorem edgeOwner_spec {n : Nat} (e : Fin n × Fin n) :
    ∀ (path : List (Fin n)) (step : Nat) (other : Fin n),
      edgeOwner e path = some (step, other) →
      ∃ hlt : step < path.length, sameUndirEdge e (path.get ⟨step, hlt⟩) other = true
  | [], _, _, h => by simp [edgeOwner] at h
  | p :: rest, step, other, h => by
    simp only [edgeOwner] at h
    by_cases h1 : e.1 = p
    · simp only [h1, ↓reduceIte, Option.some.injEq, Prod.mk.injEq] at h
      rcases h with ⟨rfl, rfl⟩
      refine ⟨Nat.zero_lt_succ _, ?_⟩
      simp [sameUndirEdge, h1]
    · by_cases h2 : e.2 = p
      · simp only [h1, h2, ↓reduceIte, Option.some.injEq, Prod.mk.injEq] at h
        rcases h with ⟨rfl, rfl⟩
        refine ⟨Nat.zero_lt_succ _, ?_⟩
        simp [sameUndirEdge, h2]
      · simp only [h1, h2, ↓reduceIte] at h
        cases hsub : edgeOwner e rest with
        | none => rw [hsub] at h; cases h
        | some q =>
          rw [hsub] at h
          simp only [Option.map_some, Option.some.injEq, Prod.mk.injEq] at h
          rcases h with ⟨rfl, rfl⟩
          have ⟨hlt, hsame⟩ := edgeOwner_spec e rest q.1 q.2 hsub
          exact ⟨Nat.succ_lt_succ hlt, hsame⟩

theorem edgeOwner_some_of_cover {n : Nat} (e : Fin n × Fin n) :
    ∀ (path : List (Fin n)), (e.1 ∈ path ∨ e.2 ∈ path) → ∃ p, edgeOwner e path = some p
  | [], h => by cases h with | inl h => cases h | inr h => cases h
  | p :: rest, h => by
    simp only [edgeOwner]
    by_cases h1 : e.1 = p
    · exact ⟨(0, e.2), by simp [h1]⟩
    · by_cases h2 : e.2 = p
      · exact ⟨(0, e.1), by simp [h1, h2]⟩
      · simp only [h1, h2, ↓reduceIte]
        have h' : e.1 ∈ rest ∨ e.2 ∈ rest := by
          cases h with
          | inl hm => cases List.mem_cons.mp hm with | inl eq => exact absurd eq h1 | inr m => exact Or.inl m
          | inr hm => cases List.mem_cons.mp hm with | inl eq => exact absurd eq h2 | inr m => exact Or.inr m
        have ⟨q, hq⟩ := edgeOwner_some_of_cover e rest h'
        exact ⟨(q.1 + 1, q.2), by simp [hq]⟩

/-- Helper: running `nonPathEdgeGadget` sequentially over a duplicate-free list of edges
    marks exactly those edges as done and adds `2 * l.length` CNOT gates. -/
theorem eval_nonPath_list {n : Nat} (edges : List (Fin n × Fin n))
    (s0 : State (n + 1 + edges.length)) (u : Fin n) :
    ∀ (l : List (Fin edges.length × Fin n)) (s : State (n + 1 + edges.length))
      (done : Fin edges.length → Bool),
      SynthInv edges s0 s (some u) done →
      (l.map Prod.fst).Nodup →
      (∀ p ∈ l, done p.1 = false ∧ sameUndirEdge (edges.get p.1) u p.2 = true) →
      SynthInv edges s0 (evalCNOTCircuit (l.flatMap (fun p => nonPathEdgeGadget p.2 p.1)) s) (some u)
        (fun j => if j ∈ l.map Prod.fst then true else done j) ∧
      (l.flatMap (fun p => nonPathEdgeGadget p.2 p.1)).length = 2 * l.length
  | [], s, done, hinv, _, _ =>
    ⟨by
      have hfn : (fun j : Fin edges.length => if j ∈ ([] : List (Fin edges.length × Fin n)).map Prod.fst then true else done j) = done := by
        funext j; simp
      rw [hfn]; exact hinv, rfl⟩
  | (e, w) :: rest, s, done, hinv, hnd, hall => by
    simp only [List.flatMap_cons, List.map_cons, List.length_append]
    rw [evalCNOTCircuit_append]
    have ⟨he_not, hrest_nd⟩ := List.nodup_cons.mp hnd
    have ⟨hnotdone, hsame⟩ := hall (e, w) (List.mem_cons_self ..)
    have hstep := nonPathEdgeGadget_preserves_inv edges s0 s u w e done hinv hnotdone hsame
    have hrest := eval_nonPath_list edges s0 u rest
      (evalCNOTCircuit (nonPathEdgeGadget w e) s)
      (fun j => if j = e then true else done j)
      hstep hrest_nd
      (fun p hp => by
        have ⟨hnd_p, hs_p⟩ := hall p (List.mem_cons_of_mem _ hp)
        have hne : p.1 ≠ e := fun heq => he_not (by rw [← heq]; exact List.mem_map.mpr ⟨p, hp, rfl⟩)
        exact ⟨by simp [hne, hnd_p], hs_p⟩)
    refine ⟨?_, ?_⟩
    · have hfn : (fun j : Fin edges.length =>
          if j ∈ rest.map Prod.fst then true else if j = e then true else done j) =
          (fun j : Fin edges.length => if j ∈ e :: rest.map Prod.fst then true else done j) := by
        funext j
        by_cases h1 : j = e <;> by_cases h2 : j ∈ rest.map Prod.fst <;> simp [h1, h2]
      rw [← hfn]; exact hrest.1
    · have h2 : (nonPathEdgeGadget w e).length = 2 := rfl
      have h3 := hrest.2
      simp only [List.length_cons]
      omega

/-- Exact membership in `nonPathEdgesAtStep`. -/
theorem mem_nonPathEdgesAtStep {n : Nat} (edges : List (Fin n × Fin n)) (path : List (Fin n)) (step : Nat)
    (eIdx : Fin edges.length) (other : Fin n) :
    (eIdx, other) ∈ nonPathEdgesAtStep edges path step ↔
      isPathEdge (edges.get eIdx) path = false ∧ edgeOwner (edges.get eIdx) path = some (step, other) := by
  unfold nonPathEdgesAtStep
  rw [List.mem_filterMap]
  constructor
  · rintro ⟨j, _, hj⟩
    dsimp only at hj
    by_cases hp : isPathEdge (edges.get j) path = true
    · simp only [hp, ↓reduceIte] at hj; cases hj
    · have hpf : isPathEdge (edges.get j) path = false := by cases h : isPathEdge (edges.get j) path <;> simp_all
      simp only [hpf, Bool.false_eq_true, ↓reduceIte] at hj
      cases ho : edgeOwner (edges.get j) path with
      | none => rw [ho] at hj; cases hj
      | some q =>
        rw [ho] at hj
        by_cases hst : q.1 = step
        · simp only [hst, ↓reduceIte, Option.some.injEq, Prod.mk.injEq] at hj
          rcases hj with ⟨rfl, rfl⟩
          exact ⟨hpf, by rw [← hst]; exact ho⟩
        · simp only [hst, ↓reduceIte] at hj; cases hj
  · rintro ⟨hpf, ho⟩
    refine ⟨eIdx, List.mem_finRange eIdx, ?_⟩
    dsimp only
    rw [hpf, ho]
    simp

theorem nodup_fst_nonPathEdgesAtStep {n : Nat} (edges : List (Fin n × Fin n)) (path : List (Fin n)) (step : Nat) :
    ((nonPathEdgesAtStep edges path step).map Prod.fst).Nodup := by
  unfold nonPathEdgesAtStep
  suffices ∀ (l : List (Fin edges.length)), l.Nodup →
      ((l.filterMap (fun eIdx =>
        let e := edges.get eIdx
        if isPathEdge e path then none
        else match edgeOwner e path with
          | some (ownerStep, other) => if ownerStep = step then some (eIdx, other) else none
          | none => none)).map Prod.fst).Nodup by
    exact this (List.finRange edges.length) (List.nodup_finRange edges.length)
  intro l
  induction l with
  | nil => intro _; exact List.nodup_nil
  | cons x xs ih =>
    intro hnd
    have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd
    simp only [List.filterMap_cons]
    cases hf : (if isPathEdge (edges.get x) path = true then none
      else match edgeOwner (edges.get x) path with
        | some (ownerStep, other) => if ownerStep = step then some (x, other) else none
        | none => none) with
    | none => exact ih hxs_nd
    | some p =>
      have hp1 : p.1 = x := by
        by_cases hpe : isPathEdge (edges.get x) path = true
        · simp only [hpe, ↓reduceIte] at hf; cases hf
        · simp only [hpe, Bool.false_eq_true, ↓reduceIte] at hf
          cases ho : edgeOwner (edges.get x) path with
          | none => rw [ho] at hf; cases hf
          | some q =>
            rcases q with ⟨qs, qo⟩
            rw [ho] at hf
            by_cases hst : qs = step
            · simp only [hst, ↓reduceIte, Option.some.injEq] at hf
              exact (congrArg Prod.fst hf).symm
            · simp only [hst, ↓reduceIte] at hf; cases hf
      simp only [List.map_cons, hp1, List.nodup_cons]
      refine ⟨?_, ih hxs_nd⟩
      intro hmem
      rw [List.mem_map] at hmem
      rcases hmem with ⟨q, hq, hq1⟩
      rw [List.mem_filterMap] at hq
      rcases hq with ⟨y, hy, hfy⟩
      have hqy : q.1 = y := by
        by_cases hpe : isPathEdge (edges.get y) path = true
        · simp only [hpe, ↓reduceIte] at hfy; cases hfy
        · simp only [hpe, Bool.false_eq_true, ↓reduceIte] at hfy
          cases ho : edgeOwner (edges.get y) path with
          | none => rw [ho] at hfy; cases hfy
          | some q0 =>
            rcases q0 with ⟨qs0, qo0⟩
            rw [ho] at hfy
            by_cases hst : qs0 = step
            · simp only [hst, ↓reduceIte, Option.some.injEq] at hfy
              exact (congrArg Prod.fst hfy).symm
            · simp only [hst, ↓reduceIte] at hfy; cases hfy
      rw [hqy] at hq1
      subst hq1
      exact hx_not hy

/-- Helper: `isPathEdge e path = true` iff `e` matches some consecutive pair `(path[i], path[i+1])`. -/
theorem isPathEdge_iff_exists_step {n : Nat} (e : Fin n × Fin n) :
    ∀ (path : List (Fin n)),
      isPathEdge e path = true ↔
      ∃ (i : Nat) (hi : i + 1 < path.length),
        sameUndirEdge e (path.get ⟨i, by omega⟩) (path.get ⟨i + 1, hi⟩) = true
  | [] => by simp [isPathEdge]
  | [_] => by simp [isPathEdge]
  | u :: v :: rest => by
    simp only [isPathEdge, Bool.or_eq_true]
    rw [isPathEdge_iff_exists_step e (v :: rest)]
    constructor
    · intro h
      rcases h with h0 | ⟨j, hj, hsame⟩
      · exact ⟨0, by simp, h0⟩
      · exact ⟨j + 1, by simp at hj ⊢; omega, hsame⟩
    · rintro ⟨i, hi, hsame⟩
      cases i with
      | zero => exact Or.inl hsame
      | succ j => exact Or.inr ⟨j, by simp at hi ⊢; omega, hsame⟩

/-- Helper: `Nodup` implies injectivity of `List.get`. -/
theorem nodup_get_inj {α : Type} :
    ∀ (l : List α), l.Nodup → ∀ (i j : Fin l.length), l.get i = l.get j → i = j
  | [], _, i, _, _ => Fin.elim0 i
  | x :: xs, hnd, i, j, heq => by
    have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd
    cases i using Fin.cases with
    | zero =>
      cases j using Fin.cases with
      | zero => rfl
      | succ j' =>
        exfalso; apply hx_not
        have hmem : xs.get j' ∈ xs := List.get_mem ..
        change x = xs.get j' at heq
        rw [heq]; exact hmem
    | succ i' =>
      cases j using Fin.cases with
      | zero =>
        exfalso; apply hx_not
        have hmem : xs.get i' ∈ xs := List.get_mem ..
        change xs.get i' = x at heq
        rw [← heq]; exact hmem
      | succ j' =>
        exact congrArg Fin.succ (nodup_get_inj xs hxs_nd i' j' heq)

/-- Helper: along a duplicate-free path, distinct consecutive steps `i ≠ j` produce distinct edges! -/
theorem path_edges_distinct_of_nodup {n : Nat} (path : List (Fin n)) (hnd : path.Nodup)
    (i j : Nat) (hi : i + 1 < path.length) (hj : j + 1 < path.length) (hne : i ≠ j)
    (e : Fin n × Fin n)
    (h1 : sameUndirEdge e (path.get ⟨i, by omega⟩) (path.get ⟨i + 1, hi⟩) = true)
    (h2 : sameUndirEdge e (path.get ⟨j, by omega⟩) (path.get ⟨j + 1, hj⟩) = true) :
    False := by
  have hinj : ∀ a b (ha : a < path.length) (hb : b < path.length),
      path.get ⟨a, ha⟩ = path.get ⟨b, hb⟩ → a = b := by
    intro a b ha hb heq
    exact congrArg Fin.val (nodup_get_inj path hnd ⟨a, ha⟩ ⟨b, hb⟩ heq)
  unfold sameUndirEdge at h1 h2
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at h1 h2
  rcases h1 with ⟨ha1, hb1⟩ | ⟨ha1, hb1⟩ <;> rcases h2 with ⟨ha2, hb2⟩ | ⟨ha2, hb2⟩
  · exact hne (hinj i j (by omega) (by omega) (ha1.symm.trans ha2))
  · have hA := hinj i (j + 1) (by omega) hj (ha1.symm.trans ha2)
    have hB := hinj (i + 1) j hi (by omega) (hb1.symm.trans hb2)
    omega
  · have hA := hinj (i + 1) j hi (by omega) (ha1.symm.trans ha2)
    have hB := hinj i (j + 1) (by omega) hj (hb1.symm.trans hb2)
    omega
  · exact hne (hinj i j (by omega) (by omega) (hb1.symm.trans hb2))

/-- Prefix-done indicator before step `step` of `synthWalk`:
    edge `e` is done iff either it is a path edge at index `< step`, OR it is a non-path edge
    whose `edgeOwner` step is `< step`. -/
def doneBefore {n : Nat} (edges : List (Fin n × Fin n)) (path : List (Fin n))
    (step : Nat) (eIdx : Fin edges.length) : Bool :=
  let e := edges.get eIdx
  if isPathEdge e path then
    (List.range step).any (fun i =>
      if hi : i + 1 < path.length then
        sameUndirEdge e (path.get ⟨i, by omega⟩) (path.get ⟨i + 1, hi⟩)
      else false)
  else
    match edgeOwner e path with
    | some (st, _) => decide (st < step)
    | none => false

/-- Count of edges with `doneBefore = true` at step `step` (exact accounting for `2m + k + 1`!). -/
def countDoneBefore {n : Nat} (edges : List (Fin n × Fin n)) (path : List (Fin n)) (step : Nat) : Nat :=
  countNat (fun i => if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false) edges.length

/-- Theorem 5.1 (Executable Lemma 4 Hamiltonian-Path CNOT Synthesis — Exact Semantics & Gate Count `2m + k + 1`):
    For EVERY simple graph `G : SimpleGraph n` with canonical edge list `edges = graphEdgeList G`
    (`m = graphEdgeCount G`) and EVERY nonempty duplicate-free Hamiltonian-path vertex cover
    `path` of `G` (`k = path.length ≥ 1`):
    1. `∀ s : State (n + 1 + m), evalCNOTCircuit (synthBG edges path) s = evalBG n edges s`,
    2. `(synthBG edges path).length = 2 * graphEdgeCount G + path.length + 1`. -/
theorem lemma4_ham_path_cnot_synth {n : Nat} (G : SimpleGraph n)
    (path : List (Fin n)) (hne : path ≠ [])
    (hnd : path.Nodup) (hpath : IsGraphPath G path)
    (hcov : ∀ u v : Fin n, G.adj u v = true → u ∈ path ∨ v ∈ path) :
    let edges := graphEdgeList G
    (∀ s : State (n + 1 + edges.length),
      evalCNOTCircuit (synthBG edges path) s = evalBG n edges s) ∧
    (synthBG edges path).length = 2 * graphEdgeCount G + path.length + 1 := by
  let edges := graphEdgeList G
  have hed_len : edges.length = graphEdgeCount G := graphEdgeList_length G
  have hed_nd : edges.Nodup := nodup_graphEdgeList G
  have hdone_zero : ∀ eIdx : Fin edges.length, doneBefore edges path 0 eIdx = false := by
    intro eIdx
    unfold doneBefore
    dsimp only
    by_cases hp : isPathEdge (edges.get eIdx) path = true
    · simp only [hp, ↓reduceIte]; rfl
    · simp only [hp]
      cases edgeOwner (edges.get eIdx) path <;> simp
  have hdone_all : ∀ eIdx : Fin edges.length, doneBefore edges path path.length eIdx = true := by
    intro eIdx
    unfold doneBefore
    dsimp only
    have he_mem : edges.get eIdx ∈ graphEdgeList G := List.get_mem ..
    have ⟨_, hadj⟩ := (mem_graphEdgeList G (edges.get eIdx)).mp he_mem
    by_cases hp : isPathEdge (edges.get eIdx) path = true
    · simp only [hp, ↓reduceIte]
      have ⟨i, hi, hsame⟩ := (isPathEdge_iff_exists_step (edges.get eIdx) path).mp hp
      rw [List.any_eq_true]
      exact ⟨i, List.mem_range.mpr (by omega), by simp only [hi, ↓reduceDIte]; exact hsame⟩
    · simp only [hp]
      have ⟨⟨st, other⟩, ho⟩ := edgeOwner_some_of_cover (edges.get eIdx) path (hcov _ _ hadj)
      rw [ho]
      have ⟨hst_lt, _⟩ := edgeOwner_spec (edges.get eIdx) path st other ho
      simp [hst_lt]
  -- Core inductive invariant for `synthWalk edges path step suffix` where `suffix = path.drop step`
  have hwalk : ∀ (suffix : List (Fin n)) (step : Nat) (u : Fin n),
      suffix ≠ [] →
      path.drop step = suffix →
      (hstep : step < path.length) →
      path.get ⟨step, hstep⟩ = u →
      ∀ (s0 s : State (n + 1 + edges.length)),
        SynthInv edges s0 s (some u) (doneBefore edges path step) →
        evalCNOTCircuit (synthWalk edges path step suffix) s = evalBG n edges s0 ∧
        (synthWalk edges path step suffix).length =
          2 * (edges.length - countDoneBefore edges path step) + suffix.length := by
    intro suffix
    induction suffix with
    | nil => intro _ _ h; exact absurd rfl h
    | cons u0 rest ih =>
      intro step u _ hdrop hstep hu s0 s hinv
      have hu0_eq : u0 = u := by
        have hget : (path.drop step)[0]? = some u := by
          rw [List.getElem?_drop, Nat.add_zero]
          have : path[step]? = some (path.get ⟨step, hstep⟩) := List.getElem?_eq_getElem hstep
          rw [this, hu]
        rw [hdrop] at hget
        simp at hget
        exact hget
      subst u0
      cases rest with
      | nil =>
        -- Last vertex of `path`: `step + 1 = path.length`!
        have hstep_last : step + 1 = path.length := by
          have hlen := congrArg List.length hdrop
          simp at hlen; omega
        simp only [synthWalk, evalCNOTCircuit_append, List.length_append]
        let loc := nonPathEdgesAtStep edges path step
        have hloc_nd : (loc.map Prod.fst).Nodup := nodup_fst_nonPathEdgesAtStep edges path step
        have hloc_all : ∀ p ∈ loc,
            doneBefore edges path step p.1 = false ∧ sameUndirEdge (edges.get p.1) u p.2 = true := by
          intro p hp
          have ⟨hpf, ho⟩ := (mem_nonPathEdgesAtStep edges path step p.1 p.2).mp hp
          have ⟨hst_lt, hsame⟩ := edgeOwner_spec (edges.get p.1) path step p.2 ho
          have hgetu : path.get ⟨step, hst_lt⟩ = u := hu
          rw [hgetu] at hsame
          refine ⟨?_, hsame⟩
          unfold doneBefore; dsimp only
          rw [hpf, ho]; simp
        have ⟨hinv1, hlen1⟩ := eval_nonPath_list edges s0 u loc s (doneBefore edges path step) hinv hloc_nd hloc_all
        -- After processing `loc`, EVERY edge is now done (`fun _ => true`)!
        have hall_true : (fun j : Fin edges.length =>
            if j ∈ loc.map Prod.fst then true else doneBefore edges path step j) = (fun _ => true) := by
          funext j
          have hd_all := hdone_all j
          unfold doneBefore at hd_all ⊢
          dsimp only at hd_all ⊢
          by_cases hp : isPathEdge (edges.get j) path = true
          · simp only [hp, ↓reduceIte] at hd_all ⊢
            have ⟨i, hi, hsame⟩ := (isPathEdge_iff_exists_step (edges.get j) path).mp hp
            have hilt : i < step := by omega
            have hany : (List.range step).any (fun k =>
                if hk : k + 1 < path.length then
                  sameUndirEdge (edges.get j) (path.get ⟨k, by omega⟩) (path.get ⟨k + 1, hk⟩)
                else false) = true := by
              rw [List.any_eq_true]
              exact ⟨i, List.mem_range.mpr hilt, by simp only [hi, ↓reduceDIte]; exact hsame⟩
            by_cases hm : j ∈ loc.map Prod.fst
            · simp [hm]
            · simp only [hm, ↓reduceIte]; exact hany
          · simp only [hp] at hd_all ⊢
            have he_mem : edges.get j ∈ graphEdgeList G := List.get_mem ..
            have ⟨_, hadj⟩ := (mem_graphEdgeList G (edges.get j)).mp he_mem
            have ⟨⟨st, other⟩, ho⟩ := edgeOwner_some_of_cover (edges.get j) path (hcov _ _ hadj)
            rw [ho]
            have ⟨hst_lt, _⟩ := edgeOwner_spec (edges.get j) path st other ho
            by_cases hst : st < step
            · by_cases hm : j ∈ loc.map Prod.fst <;> simp [hm, hst]
            · have hsteq : st = step := by omega
              subst hsteq
              have hpf : isPathEdge (edges.get j) path = false := by
                cases h : isPathEdge (edges.get j) path <;> simp_all
              have hmem : j ∈ loc.map Prod.fst :=
                List.mem_map.mpr ⟨(j, other), (mem_nonPathEdgesAtStep edges path st j other).mpr ⟨hpf, ho⟩, rfl⟩
              simp [hmem]
        rw [hall_true] at hinv1
        -- Also count `loc.length = edges.length - countDoneBefore edges path step`!
        have hloc_cnt : countDoneBefore edges path step + loc.length = edges.length := by
          -- Every edge `j` has `doneBefore step j = true` XOR `j ∈ loc.map Prod.fst`!
          have hloc_len : loc.length = countNat (fun i =>
              if h : i < edges.length then decide (⟨i, h⟩ ∈ loc.map Prod.fst) else false) edges.length := by
            -- Prove `countNat` of membership in a `Nodup` list of `Fin m` equals `l.length`
            have hcnt_nodup : ∀ (l : List (Fin edges.length)), l.Nodup →
                countNat (fun i => if h : i < edges.length then decide (⟨i, h⟩ ∈ l) else false) edges.length = l.length := by
              intro l
              induction l with
              | nil =>
                intro _
                apply (countNat_eq_zero_iff _ _).mpr; intro i hi; simp [hi]
              | cons x xs ih =>
                intro hnd'
                have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd'
                have hpart := countNat_partition
                  (fun i => if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false)
                  (fun i => decide (i = x.val)) edges.length
                have h1 : countNat (fun i => (if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false) &&
                    decide (i = x.val)) edges.length = 1 := by
                  suffices ∀ k, countNat (fun i => (if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false) &&
                      decide (i = x.val)) k = if x.val < k then 1 else 0 by
                    have := this edges.length; simp only [x.isLt, ↓reduceIte] at this; exact this
                  intro k
                  induction k with
                  | zero => simp [countNat]
                  | succ k ihk =>
                    simp only [countNat, ihk]
                    by_cases hkx : k = x.val
                    · subst hkx
                      have hxf : (⟨x.val, x.isLt⟩ : Fin edges.length) = x := Fin.ext rfl
                      simp [x.isLt, hxf]
                    · have hiff : x.val < k + 1 ↔ x.val < k := by omega
                      by_cases h1 : x.val < k
                      · have h2 : x.val < k + 1 := hiff.mpr h1; simp [hkx, h1, h2]
                      · have h2 : ¬ (x.val < k + 1) := fun h => h1 (hiff.mp h); simp [hkx, h1, h2]
                have h2 : countNat (fun i => (if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false) &&
                    !decide (i = x.val)) edges.length =
                    countNat (fun i => if h : i < edges.length then decide (⟨i, h⟩ ∈ xs) else false) edges.length := by
                  apply countNat_congr
                  intro i hi
                  simp only [hi, ↓reduceDIte]
                  by_cases hix : i = x.val
                  · subst hix
                    have hxf : (⟨x.val, hi⟩ : Fin edges.length) = x := Fin.ext rfl
                    simp [hxf, hx_not]
                  · have hne : (⟨i, hi⟩ : Fin edges.length) ≠ x := fun h => hix (congrArg Fin.val h)
                    simp [hix, hne]
                rw [hpart, h1, h2, ih hxs_nd]
                simp; omega
            rw [← List.length_map (f := Prod.fst), ← hcnt_nodup (loc.map Prod.fst) hloc_nd]
          rw [hloc_len]
          unfold countDoneBefore
          have hpart := countNat_partition (fun _ => true)
            (fun i => if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false) edges.length
          rw [countNat_const_true] at hpart
          have ha : countNat (fun i => true && (if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false)) edges.length =
              countNat (fun i => if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false) edges.length := by
            apply countNat_congr; intro i _; simp
          have hb : countNat (fun i => true && !(if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false)) edges.length =
              countNat (fun i => if h : i < edges.length then decide (⟨i, h⟩ ∈ loc.map Prod.fst) else false) edges.length := by
            apply countNat_congr
            intro i hi
            simp only [hi, ↓reduceDIte, Bool.true_and]
            have hdisj : doneBefore edges path step ⟨i, hi⟩ = true → ⟨i, hi⟩ ∉ loc.map Prod.fst := by
              intro hd hmem
              rw [List.mem_map] at hmem
              rcases hmem with ⟨p, hp, hp1⟩
              have ⟨hpf, _⟩ := hloc_all p hp
              rw [hp1] at hpf; rw [hd] at hpf; cases hpf
            have hcov_i : doneBefore edges path step ⟨i, hi⟩ = true ∨ ⟨i, hi⟩ ∈ loc.map Prod.fst := by
              have htrue := congrFun hall_true ⟨i, hi⟩
              by_cases hm : ⟨i, hi⟩ ∈ loc.map Prod.fst
              · exact Or.inr hm
              · simp only [hm, ↓reduceIte] at htrue; exact Or.inl htrue
            cases hd : doneBefore edges path step ⟨i, hi⟩
            · rcases hcov_i with h1 | h2
              · rw [hd] at h1; cases h1
              · simp [h2]
            · simp [hdisj hd]
          rw [← ha, ← hb, ← hpart]
        refine ⟨?_, ?_⟩
        · simp only [evalCNOTCircuit]
          exact toggleZGate_finish edges s0 _ u hinv1
        · rw [hlen1]
          simp only [List.length_singleton]
          omega
      | cons v rest' =>
        -- Step from `u = path[step]` to `v = path[step + 1]`!
        have hstep1 : step + 1 < path.length := by
          have hlen := congrArg List.length hdrop
          simp at hlen; omega
        have hv_eq : path.get ⟨step + 1, hstep1⟩ = v := by
          have hget : (path.drop step)[1]? = some v := by rw [hdrop]; rfl
          rw [List.getElem?_drop] at hget
          have : path[step + 1]? = some (path.get ⟨step + 1, hstep1⟩) := List.getElem?_eq_getElem hstep1
          rw [this] at hget
          simp at hget; exact hget
        -- Because `IsGraphPath G path`, `(u, v)` is an edge of `G`, so `findEdgeIdx edges u v = some ePath`!
        have hadj_uv : G.adj u v = true := by
          suffices ∀ (l : List (Fin n)) (k : Nat), IsGraphPath G l →
              ∀ (hk : k + 1 < l.length), G.adj (l.get ⟨k, by omega⟩) (l.get ⟨k + 1, hk⟩) = true by
            have := this path step hpath hstep1
            rw [hu, hv_eq] at this; exact this
          intro l
          induction l with
          | nil => intro _ _ hk; simp at hk
          | cons a bs ihl =>
            cases bs with
            | nil => intro _ _ hk; simp at hk
            | cons b cs =>
              intro k hp hk
              cases k with
              | zero => exact hp.1
              | succ k' => exact ihl k' hp.2 (by simp at hk ⊢; omega)
        have hne_uv : u ≠ v := fun h => by subst h; rw [G.loopless] at hadj_uv; cases hadj_uv
        have hex_edge : ∃ e0 ∈ edges, sameUndirEdge e0 u v = true := by
          by_cases hlt : u.val < v.val
          · exact ⟨(u, v), (mem_graphEdgeList G (u, v)).mpr ⟨hlt, hadj_uv⟩, by simp [sameUndirEdge]⟩
          · have hgt : v.val < u.val := by have : u.val ≠ v.val := fun h => hne_uv (Fin.ext h); omega
            exact ⟨(v, u), (mem_graphEdgeList G (v, u)).mpr ⟨hgt, by rw [G.symm]; exact hadj_uv⟩, by simp [sameUndirEdge]⟩
        rcases hex_edge with ⟨e0, he0_mem, he0_same⟩
        have ⟨ePath, hePath⟩ := findEdgeIdx_some_of_mem edges u v e0 he0_mem he0_same
        have hePath_same : sameUndirEdge (edges.get ePath) u v = true := findEdgeIdx_sound edges u v ePath hePath
        -- Unfold `synthWalk`
        simp only [synthWalk, hePath, evalCNOTCircuit_append, List.length_append]
        let loc := nonPathEdgesAtStep edges path step
        have hloc_nd : (loc.map Prod.fst).Nodup := nodup_fst_nonPathEdgesAtStep edges path step
        have hloc_all : ∀ p ∈ loc,
            doneBefore edges path step p.1 = false ∧ sameUndirEdge (edges.get p.1) u p.2 = true := by
          intro p hp
          have ⟨hpf, ho⟩ := (mem_nonPathEdgesAtStep edges path step p.1 p.2).mp hp
          have ⟨hst_lt, hsame⟩ := edgeOwner_spec (edges.get p.1) path step p.2 ho
          have hgetu : path.get ⟨step, hst_lt⟩ = u := hu
          rw [hgetu] at hsame
          exact ⟨by unfold doneBefore; dsimp only; rw [hpf, ho]; simp, hsame⟩
        have ⟨hinv1, hlen1⟩ := eval_nonPath_list edges s0 u loc s (doneBefore edges path step) hinv hloc_nd hloc_all
        -- `ePath` is a path edge, so `ePath ∉ loc.map Prod.fst` AND `doneBefore edges path step ePath = false`!
        have hePath_isPath : isPathEdge (edges.get ePath) path = true :=
          (isPathEdge_iff_exists_step (edges.get ePath) path).mpr ⟨step, hstep1, by rw [hu, hv_eq]; exact hePath_same⟩
        have hePath_not_loc : ePath ∉ loc.map Prod.fst := by
          intro hm
          rw [List.mem_map] at hm
          rcases hm with ⟨p, hp, hp1⟩
          have ⟨hpf, _⟩ := (mem_nonPathEdgesAtStep edges path step p.1 p.2).mp hp
          rw [hp1] at hpf; rw [hePath_isPath] at hpf; cases hpf
        have hePath_not_done : doneBefore edges path step ePath = false := by
          unfold doneBefore
          simp only [hePath_isPath, ↓reduceIte]
          cases ha : (List.range step).any (fun i =>
              if hi : i + 1 < path.length then
                sameUndirEdge (edges.get ePath) (path.get ⟨i, by omega⟩) (path.get ⟨i + 1, hi⟩)
              else false)
          · rfl
          · exfalso
            rw [List.any_eq_true] at ha
            rcases ha with ⟨i, hi_mem, hi_sat⟩
            have hi_lt : i < step := List.mem_range.mp hi_mem
            have hi1 : i + 1 < path.length := by omega
            simp only [hi1, ↓reduceDIte] at hi_sat
            exact path_edges_distinct_of_nodup path hnd i step hi1 hstep1 (by omega) (edges.get ePath)
              hi_sat (by rw [hu, hv_eq]; exact hePath_same)
        have hinv2 := pathStepGadget_preserves_inv edges s0 _ u v ePath _ hinv1
          (by simp [hePath_not_loc, hePath_not_done]) hePath_same
        -- Show updated done indicator equals `doneBefore edges path (step + 1)`!
        have hdone_next : (fun j : Fin edges.length =>
            if j = ePath then true else if j ∈ loc.map Prod.fst then true else doneBefore edges path step j) =
            doneBefore edges path (step + 1) := by
          funext j
          unfold doneBefore; dsimp only
          by_cases hje : j = ePath
          · subst hje
            simp only [↓reduceIte, hePath_isPath]
            symm; rw [List.any_eq_true]
            exact ⟨step, List.mem_range.mpr (Nat.lt_succ_self step),
              by simp only [hstep1, ↓reduceDIte]; rw [hu, hv_eq]; exact hePath_same⟩
          · simp only [hje, ↓reduceIte]
            by_cases hp : isPathEdge (edges.get j) path = true
            · have hj_not_loc : j ∉ loc.map Prod.fst := by
                intro hm; rw [List.mem_map] at hm; rcases hm with ⟨p, hp', hp1⟩
                have ⟨hpf, _⟩ := (mem_nonPathEdgesAtStep edges path step p.1 p.2).mp hp'
                rw [hp1] at hpf; rw [hp] at hpf; cases hpf
              simp only [hj_not_loc, hp, ↓reduceIte]
              have hnot_step : sameUndirEdge (edges.get j) (path.get ⟨step, hstep⟩) (path.get ⟨step + 1, hstep1⟩) = false := by
                cases hs : sameUndirEdge (edges.get j) (path.get ⟨step, hstep⟩) (path.get ⟨step + 1, hstep1⟩)
                · rfl
                · exfalso
                  rw [hu, hv_eq] at hs
                  have heq_e := sameUndirEdge_unique_in_graphEdgeList G (edges.get j) (edges.get ePath)
                    (List.get_mem ..) (List.get_mem ..) u v hs hePath_same
                  exact hje (nodup_get_inj edges hed_nd j ePath heq_e)
              rw [List.range_succ, List.any_append]
              simp only [List.any_cons, List.any_nil, Bool.or_false, hstep1, ↓reduceDIte, hnot_step]
            · simp only [hp]
              have hpf : isPathEdge (edges.get j) path = false := by cases h : isPathEdge (edges.get j) path <;> simp_all
              cases ho : edgeOwner (edges.get j) path with
              | none =>
                have hj_not_loc : j ∉ loc.map Prod.fst := by
                  intro hm; rw [List.mem_map] at hm; rcases hm with ⟨p, hp', hp1⟩
                  have ⟨_, ho'⟩ := (mem_nonPathEdgesAtStep edges path step p.1 p.2).mp hp'
                  rw [hp1, ho] at ho'; cases ho'
                simp [hj_not_loc]
              | some q =>
                by_cases hst : q.1 = step
                · have hm : j ∈ loc.map Prod.fst :=
                    List.mem_map.mpr ⟨(j, q.2), (mem_nonPathEdgesAtStep edges path step j q.2).mpr ⟨hpf, by rw [← hst]; exact ho⟩, rfl⟩
                  simp [hm, hst]
                · have hj_not_loc : j ∉ loc.map Prod.fst := by
                    intro hm; rw [List.mem_map] at hm; rcases hm with ⟨p, hp', hp1⟩
                    have ⟨_, ho'⟩ := (mem_nonPathEdgesAtStep edges path step p.1 p.2).mp hp'
                    rw [hp1, ho] at ho'
                    simp only [Option.some.injEq] at ho'
                    exact hst (congrArg Prod.fst ho')
                  have hiff : q.1 < step + 1 ↔ q.1 < step := by omega
                  simp [hj_not_loc, hiff]
        rw [hdone_next] at hinv2
        -- Count exact increase in `countDoneBefore`: `countDoneBefore (step + 1) = countDoneBefore step + loc.length + 1`!
        have hcnt_step : countDoneBefore edges path (step + 1) = countDoneBefore edges path step + loc.length + 1 := by
          let added : List (Fin edges.length) := ePath :: loc.map Prod.fst
          have hadded_nd : added.Nodup := List.nodup_cons.mpr ⟨hePath_not_loc, hloc_nd⟩
          have hcnt_nodup : ∀ (l : List (Fin edges.length)), l.Nodup →
              countNat (fun i => if h : i < edges.length then decide (⟨i, h⟩ ∈ l) else false) edges.length = l.length := by
            intro l
            induction l with
            | nil => intro _; apply (countNat_eq_zero_iff _ _).mpr; intro i hi; simp [hi]
            | cons x xs ihl =>
              intro hnd'
              have ⟨hx_not, hxs_nd⟩ := List.nodup_cons.mp hnd'
              have hpart := countNat_partition
                (fun i => if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false)
                (fun i => decide (i = x.val)) edges.length
              have h1 : countNat (fun i => (if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false) &&
                  decide (i = x.val)) edges.length = 1 := by
                suffices ∀ k, countNat (fun i => (if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false) &&
                    decide (i = x.val)) k = if x.val < k then 1 else 0 by
                  have := this edges.length; simp only [x.isLt, ↓reduceIte] at this; exact this
                intro k
                induction k with
                | zero => simp [countNat]
                | succ k ihk =>
                  simp only [countNat, ihk]
                  by_cases hkx : k = x.val
                  · subst hkx
                    have hxf : (⟨x.val, x.isLt⟩ : Fin edges.length) = x := Fin.ext rfl
                    simp [x.isLt, hxf]
                  · have hiff : x.val < k + 1 ↔ x.val < k := by omega
                    by_cases h1 : x.val < k
                    · have h2 : x.val < k + 1 := hiff.mpr h1; simp [hkx, h1, h2]
                    · have h2 : ¬ (x.val < k + 1) := fun h => h1 (hiff.mp h); simp [hkx, h1, h2]
              have h2 : countNat (fun i => (if h : i < edges.length then decide (⟨i, h⟩ ∈ x :: xs) else false) &&
                  !decide (i = x.val)) edges.length =
                  countNat (fun i => if h : i < edges.length then decide (⟨i, h⟩ ∈ xs) else false) edges.length := by
                apply countNat_congr
                intro i hi
                simp only [hi, ↓reduceDIte]
                by_cases hix : i = x.val
                · subst hix
                  have hxf : (⟨x.val, hi⟩ : Fin edges.length) = x := Fin.ext rfl
                  simp [hxf, hx_not]
                · have hne : (⟨i, hi⟩ : Fin edges.length) ≠ x := fun h => hix (congrArg Fin.val h)
                  simp [hix, hne]
              rw [hpart, h1, h2, ihl hxs_nd]; simp; omega
          have hpart := countNat_partition
            (fun i => if h : i < edges.length then doneBefore edges path (step + 1) ⟨i, h⟩ else false)
            (fun i => if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false) edges.length
          have hp1 : countNat (fun i =>
              (if h : i < edges.length then doneBefore edges path (step + 1) ⟨i, h⟩ else false) &&
              (if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false)) edges.length =
              countDoneBefore edges path step := by
            unfold countDoneBefore
            apply countNat_congr
            intro i hi
            simp only [hi, ↓reduceDIte]
            have hdn := congrFun hdone_next ⟨i, hi⟩
            rw [← hdn]
            cases doneBefore edges path step ⟨i, hi⟩ <;> simp
          have hp2 : countNat (fun i =>
              (if h : i < edges.length then doneBefore edges path (step + 1) ⟨i, h⟩ else false) &&
              !(if h : i < edges.length then doneBefore edges path step ⟨i, h⟩ else false)) edges.length =
              added.length := by
            rw [← hcnt_nodup added hadded_nd]
            apply countNat_congr
            intro i hi
            simp only [hi, ↓reduceDIte]
            have hdn := congrFun hdone_next ⟨i, hi⟩
            rw [← hdn]
            by_cases hje : (⟨i, hi⟩ : Fin edges.length) = ePath
            · subst hje; simp [added, hePath_not_done]
            · by_cases hloc_m : (⟨i, hi⟩ : Fin edges.length) ∈ loc.map Prod.fst
              · have hnd_i : doneBefore edges path step ⟨i, hi⟩ = false := by
                  rw [List.mem_map] at hloc_m
                  rcases hloc_m with ⟨p, hp, hp1⟩
                  have ⟨hpf, _⟩ := hloc_all p hp
                  rw [hp1] at hpf; exact hpf
                simp [added, hje, hloc_m, hnd_i]
              · simp [added, hje, hloc_m]
          unfold countDoneBefore at hpart hp1 ⊢
          rw [hpart, hp1, hp2]
          simp only [added, List.length_cons, List.length_map]
          omega
        -- Recurse on `v :: rest'` at `step + 1`!
        have hdrop' : path.drop (step + 1) = v :: rest' := by
          rw [List.drop_add_one_eq_tail_drop, hdrop]; rfl
        have ⟨hsem_rest, hlen_rest⟩ := ih (step + 1) v (by simp) hdrop' hstep1 hv_eq s0 _ hinv2
        refine ⟨hsem_rest, ?_⟩
        have h3 : (pathStepGadget u v ePath).length = 3 := rfl
        have hcnt_le : countDoneBefore edges path (step + 1) ≤ edges.length := countNat_le _ _
        rw [hlen1, h3, hlen_rest]
        simp only [List.length_cons]
        omega
  -- Kick off `synthBG` from `p0 = path[0]`!
  cases hpath_eq : path with
  | nil => exact absurd hpath_eq hne
  | cons p0 rest =>
    have h0lt : 0 < path.length := by rw [hpath_eq]; simp
    have hget0 : path.get ⟨0, h0lt⟩ = p0 := by
      have : (p0 :: rest).get ⟨0, by simp⟩ = p0 := rfl
      subst hpath_eq; exact this
    have hcnt0 : countDoneBefore edges path 0 = 0 := by
      unfold countDoneBefore
      apply (countNat_eq_zero_iff _ _).mpr
      intro i hi; simp [hi, hdone_zero ⟨i, hi⟩]
    constructor
    · intro s0
      have hsynth : synthBG edges path = [toggleZGate p0] ++ synthWalk edges path 0 path := by
        unfold synthBG; simp [hpath_eq]
      rw [← hpath_eq, hsynth, evalCNOTCircuit_append]
      simp only [evalCNOTCircuit]
      have hinit := toggleZGate_init edges s0 p0
      have hfn : (fun _ : Fin edges.length => false) = doneBefore edges path 0 := by
        funext e; exact (hdone_zero e).symm
      rw [hfn] at hinit
      exact (hwalk path 0 p0 hne (by simp) h0lt hget0 s0 _ hinit).1
    · have hsynth : synthBG edges path = [toggleZGate p0] ++ synthWalk edges path 0 path := by
        unfold synthBG; simp [hpath_eq]
      rw [← hpath_eq, hsynth, List.length_append]
      have hwl := (hwalk path 0 p0 hne (by simp) h0lt hget0 (fun _ => false)
        (applyCNOT (toggleZGate p0) (fun _ => false))
        (by
          have hinit := toggleZGate_init edges (fun _ => false) p0
          have hfn : (fun _ : Fin edges.length => false) = doneBefore edges path 0 := by
            funext e; exact (hdone_zero e).symm
          rw [hfn] at hinit; exact hinit)).2
      rw [hwl, hcnt0, hed_len]
      simp only [List.length_singleton, Nat.sub_zero]
      omega

/-- Theorem 5.2 (Universal Free-SWAP + Clean-Ancilla Lower Bound on `B_G`:
    `2|E(G)| + τ(G) ≤ D_CNOT^{SWAP,anc}(B_G)`):
    ANY CNOT+SWAP circuit `C` on `(n + 1 + m)` primary wires plus ANY number `a` of clean
    (`false`) ancillas that computes `B_G` on the `m` output wires `y₀..y_{m-1}` MUST contain
    at least `2|E(G)| + τ(G)` CNOT gates! -/
theorem lemma4_free_swap_ancilla_lower_bound {n : Nat} (G : SimpleGraph n)
    (S : Fin n → Bool) (τ : Nat) (hmin : IsMinVertexCover G S τ)
    (a : Nat) (C : List (ExtGate (n + 1 + (graphEdgeList G).length + a)))
    (himpl : ∀ (s : State (n + 1 + (graphEdgeList G).length)) (e : Fin (graphEdgeList G).length),
      evalExtCircuit C (padZero (n + 1 + (graphEdgeList G).length) a s)
        ⟨n + 1 + e.val, by omega⟩ =
      evalBG n (graphEdgeList G) s ⟨n + 1 + e.val, by omega⟩) :
    2 * graphEdgeCount G + τ ≤ countCNOTs C := by
  let edges := graphEdgeList G
  let d := n + 1 + edges.length
  have htr := free_swap_clean_ancilla_to_xor_circuit d a C
  let wmap := (translateExtAncillaToXOR d a C).1
  let Cxor := (translateExtAncillaToXOR d a C).2
  have hCxor_wf : Cxor.wf := htr.1
  have hwmap_wf : ∀ i, WireRef.wf Cxor.length (wmap i) := htr.2.1
  have hsem : ∀ s i, evalWireRef Cxor s (wmap i) = evalExtCircuit C (padZero d a s) i := htr.2.2.1
  have hlen_xor : Cxor.length ≤ countCNOTs C := htr.2.2.2
  -- Extract edge-form functions `f e` for `bg_to_fg_xor_lower_bound`
  let f : Fin edges.length → State (n + 1) → Bool := fun e s =>
    edgeForm n (edges.get e).1 (edges.get e).2 s
  have hf_nc : ∀ e : Fin edges.length, ∃ s0 s1 : State (n + 1), f e s0 ≠ f e s1 := by
    intro e
    refine ⟨fun _ => false, basisState ⟨0, by omega⟩, ?_⟩
    dsimp only [f]
    rw [edgeForm_basis_z]
    simp [edgeForm]
  let out : Fin edges.length → WireRef (n + 1 + edges.length) :=
    fun e => wmap ⟨n + 1 + e.val, by omega⟩
  have hout_wf : ∀ e, WireRef.wf Cxor.length (out e) := fun e => hwmap_wf _
  have hcomp_bg : ∀ (s : State (n + 1 + edges.length)) (e : Fin edges.length),
      evalWireRef Cxor s (out e) =
      xor (s ⟨n + 1 + e.val, by omega⟩) (f e (fun i => s ⟨i.val, by omega⟩)) := by
    intro s e
    dsimp only [out, f]
    rw [hsem s ⟨n + 1 + e.val, by omega⟩, himpl s e]
    unfold evalBG edgeForm
    have hge : ¬ (n + 1 + e.val < n + 1) := by omega
    have hsub : n + 1 + e.val - (n + 1) = e.val := by omega
    simp only [hge, ↓reduceDIte]
    have heq_fin : (⟨n + 1 + e.val - (n + 1), by omega⟩ : Fin edges.length) = e := Fin.ext hsub
    have heget : edges.get ⟨n + 1 + e.val - (n + 1), by omega⟩ = edges.get e := congrArg edges.get heq_fin
    rw [heget]
  have ⟨Cfg, outfg, hCfg_wf, hCfg_len, houtfg_wf, hCfg_comp⟩ :=
    bg_to_fg_xor_lower_bound n edges.length f hf_nc Cxor hCxor_wf out hout_wf hcomp_bg
  have hComputesFG : ComputesFG G Cfg := by
    refine ⟨hCfg_wf, ?_⟩
    intro u v huv_lt huv_adj
    have he_mem : (u, v) ∈ edges := (mem_graphEdgeList G (u, v)).mpr ⟨huv_lt, huv_adj⟩
    have ⟨eIdx, heIdx⟩ := findIdxOpt_mem (u, v) edges he_mem
    have ⟨hlt, hget⟩ := findIdxOpt_spec (u, v) edges eIdx heIdx
    have hget_eq : edges.get ⟨eIdx, hlt⟩ = (u, v) := by
      have : edges[eIdx]? = some (edges.get ⟨eIdx, hlt⟩) := List.getElem?_eq_getElem hlt
      rw [this] at hget; simp at hget; exact hget
    refine ⟨outfg ⟨eIdx, hlt⟩, houtfg_wf ⟨eIdx, hlt⟩, fun s => ?_⟩
    rw [hCfg_comp s ⟨eIdx, hlt⟩]
    change edgeForm n (edges.get ⟨eIdx, hlt⟩).1 (edges.get ⟨eIdx, hlt⟩).2 s = edgeForm n u v s
    rw [hget_eq]
  have hlb_fg := (lemma3_exact_dxor_fg G S τ hmin).2 Cfg hComputesFG
  have hed_len : edges.length = graphEdgeCount G := graphEdgeList_length G
  omega

/-- Theorem 5.3 (End-to-End Theorem 5 NP-Completeness Reduction & Parity-Rounding Equivalence):
    For EVERY finite simple graph `H : SimpleGraph n` with `n ≥ 1`, any minimum vertex cover
    `(C_H, τH)` of `H`, the Lemma 2 graph `G = lemma2Graph H` (`m = graphEdgeCount G`), and
    ANY decision budget `K : Nat` with even parity-rounding `K' := 2 * (K / 2)`:
    1. `τ(G) = 2 τH + 2n` (even) and `hamPathLemma2 C_H` is a Hamiltonian path in `G[liftCover C_H]`.
    2. Exact decision equivalence (pure CNOT circuits):
       `τ(G) ≤ K ↔ ∃ C : List (CNOTGate (4*n + 1 + m)), (∀ s, evalCNOTCircuit C s = evalBG (4*n) (graphEdgeList G) s) ∧ C.length ≤ 2 * m + K' + 1`.
    3. Exact decision equivalence (free SWAPs + arbitrary `a` clean ancillas):
       `τ(G) ≤ K ↔ ∃ (a : Nat) (C : List (ExtGate (4*n + 1 + m + a))), (∀ s e, evalExtCircuit C (padZero _ a s) ⟨4*n+1+e.val, _⟩ = evalBG (4*n) (graphEdgeList G) s ⟨4*n+1+e.val, _⟩) ∧ countCNOTs C ≤ 2 * m + K' + 1`.
    Note: `K' := 2 * (K / 2)` is the even parity-rounded budget; since `τ(G) = 2 * τH + 2 * n`
    is even, `τ(G) ≤ K ↔ τ(G) ≤ K'`, bridging the 1-gate gap `[2m + τ(G), 2m + τ(G) + 1]`. -/
theorem theorem5_end_to_end_cnot_hardness {n : Nat} (H : SimpleGraph n) (hn : 1 ≤ n)
    (CH : Fin n → Bool) (τH : Nat) (hminH : IsMinVertexCover H CH τH) (K : Nat) :
    let G := lemma2Graph H
    let edges := graphEdgeList G
    let m := graphEdgeCount G
    let τG := 2 * τH + 2 * n
    let K' := 2 * (K / 2)
    (τG ≤ K ↔
      ∃ C : List (CNOTGate (4 * n + 1 + edges.length)),
        (∀ s, evalCNOTCircuit C s = evalBG (4 * n) edges s) ∧
        C.length ≤ 2 * m + K' + 1) ∧
    (τG ≤ K ↔
      ∃ (a : Nat) (C : List (ExtGate (4 * n + 1 + edges.length + a))),
        (∀ (s : State (4 * n + 1 + edges.length)) (e : Fin edges.length),
          evalExtCircuit C (padZero (4 * n + 1 + edges.length) a s) ⟨4 * n + 1 + e.val, by omega⟩ =
          evalBG (4 * n) edges s ⟨4 * n + 1 + e.val, by omega⟩) ∧
        countCNOTs C ≤ 2 * m + K' + 1) := by
  let G := lemma2Graph H
  let edges := graphEdgeList G
  let m := graphEdgeCount G
  let τG := 2 * τH + 2 * n
  let K' := 2 * (K / 2)
  have hminG : IsMinVertexCover G (liftCover CH) τG :=
    lemma2_clique_dominance_exact_tau H hn CH τH hminH
  have hham := lemma2_hamiltonian_path_in_cover H CH
  let path := hamPathLemma2 CH
  have hpath_len : path.length = τG := by
    have := hham.2.1; rw [hminH.2.1] at this; exact this
  have hpath_ne : path ≠ [] := by
    intro h; rw [h] at hpath_len; simp [τG] at hpath_len; omega
  have hpath_cov : ∀ u v : Fin (4 * n), G.adj u v = true → u ∈ path ∨ v ∈ path := by
    intro u v huv
    cases hminG.1 u v huv with
    | inl hu => exact Or.inl ((hham.2.2.1 u).mpr hu)
    | inr hv => exact Or.inr ((hham.2.2.1 v).mpr hv)
  have hsynth := lemma4_ham_path_cnot_synth G path hpath_ne hham.1 hham.2.2.2 hpath_cov
  -- Pure CNOT circuit embeds into `ExtGate` with `a = 0` clean ancillas and identical count!
  have embed_cnot : ∀ (C : List (CNOTGate (4 * n + 1 + edges.length))),
      let Ce : List (ExtGate (4 * n + 1 + edges.length + 0)) := C.map ExtGate.cnot
      countCNOTs Ce = C.length ∧
      ∀ s, evalExtCircuit Ce s = evalCNOTCircuit C s := by
    intro C
    induction C with
    | nil => exact ⟨rfl, fun _ => rfl⟩
    | cons g rest ih =>
      exact ⟨by simp [countCNOTs, ih.1]; omega, fun s => ih.2 (applyCNOT g s)⟩
  -- Key parity-rounding arithmetic for even `τG = 2 * (τH + n)`:
  have hpar_le : τG ≤ K → τG ≤ K' := by intro h; dsimp [τG, K'] at *; omega
  have hpar_ge : τG ≤ K' + 1 → τG ≤ K := by intro h; dsimp [τG, K'] at *; omega
  constructor
  · constructor
    · intro hle
      refine ⟨synthBG edges path, hsynth.1, ?_⟩
      have hlen : (synthBG edges path).length = 2 * graphEdgeCount G + path.length + 1 := hsynth.2
      have hk' := hpar_le hle
      change (synthBG edges path).length ≤ 2 * graphEdgeCount G + K' + 1
      omega
    · rintro ⟨C, hsem, hlen⟩
      have hemb := embed_cnot C
      have hlb := lemma4_free_swap_ancilla_lower_bound G (liftCover CH) τG hminG 0 (C.map ExtGate.cnot)
        (fun s e => by
          have hpad0 : padZero (4 * n + 1 + edges.length) 0 s = s := by
            funext i; unfold padZero; simp
          rw [hpad0, hemb.2 s, hsem s])
      have hcnt : countCNOTs (C.map ExtGate.cnot) = C.length := hemb.1
      change C.length ≤ 2 * graphEdgeCount G + K' + 1 at hlen
      exact hpar_ge (by omega)
  · constructor
    · intro hle
      let C := synthBG edges path
      have hemb := embed_cnot C
      refine ⟨0, C.map ExtGate.cnot, ?_, ?_⟩
      · intro s e
        have hpad0 : padZero (4 * n + 1 + edges.length) 0 s = s := by
          funext i; unfold padZero; simp
        rw [hpad0, hemb.2 s, hsynth.1 s]
      · have hlen : C.length = 2 * graphEdgeCount G + path.length + 1 := hsynth.2
        have hcnt : countCNOTs (C.map ExtGate.cnot) = C.length := hemb.1
        have hk' := hpar_le hle
        change countCNOTs (C.map ExtGate.cnot) ≤ 2 * graphEdgeCount G + K' + 1
        omega
    · rintro ⟨a, C, himpl, hlen⟩
      have hlb := lemma4_free_swap_ancilla_lower_bound G (liftCover CH) τG hminG a C himpl
      change countCNOTs C ≤ 2 * graphEdgeCount G + K' + 1 at hlen
      exact hpar_ge (by omega)

end CnotHardnessV2
