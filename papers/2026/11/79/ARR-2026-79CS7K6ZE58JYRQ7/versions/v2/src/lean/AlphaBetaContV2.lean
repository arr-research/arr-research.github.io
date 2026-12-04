/-
  AlphaBetaContV2.lean
  Standalone zero-dependency Lean 4.36.0 formalization for ARR-2026-79CS7K6ZE58JYRQ7 v2:
    "Type-Safe Monadic-Continuation Alpha-Beta Pruning: Exact CPS Equivalence,
     Knuth-Moore Fail-Soft Soundness, Ply-by-Ply Subgame Optimality, and
     Critical-Tree Leaf Complexity in Standalone Lean 4"

  Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
  License: MIT
  Dependencies: Lean 4.36.0 core ONLY (zero Mathlib imports, zero sorry,
                zero native_decide, zero custom axioms, zero Classical.choice).
-/

namespace AlphaBetaContV2

/-! ==========================================================================
    PILLAR 1: TYPE-SAFE NON-EMPTY GAME TREES, MINIMAX, DUALITY, AND BOUNDS
    ========================================================================== -/

/-- Type-safe finite alternating two-player game tree.
    Every internal node carries a mandatory head child `c` plus tail `cs`,
    making empty internal nodes unrepresentable by construction. -/
inductive GameTree : Type where
  | leaf (v : Int) : GameTree
  | maxNode (c : GameTree) (cs : List GameTree) : GameTree
  | minNode (c : GameTree) (cs : List GameTree) : GameTree
  deriving Repr

-- Exact minimax evaluation of a non-empty game tree.
mutual
  /-- Exact minimax evaluation of a non-empty game tree. -/
  def minimax : GameTree → Int
    | .leaf v => v
    | .maxNode c cs => minimaxMaxList (minimax c) cs
    | .minNode c cs => minimaxMinList (minimax c) cs

  /-- Tail accumulator for MAX-node minimax evaluation. -/
  def minimaxMaxList (acc : Int) : List GameTree → Int
    | [] => acc
    | c :: cs => minimaxMaxList (max acc (minimax c)) cs

  /-- Tail accumulator for MIN-node minimax evaluation. -/
  def minimaxMinList (acc : Int) : List GameTree → Int
    | [] => acc
    | c :: cs => minimaxMinList (min acc (minimax c)) cs
end

-- Exact total leaf count of a game tree.
mutual
  /-- Exact total leaf count of a game tree. -/
  def leafCount : GameTree → Nat
    | .leaf _ => 1
    | .maxNode c cs => leafCount c + leafCountList cs
    | .minNode c cs => leafCount c + leafCountList cs

  /-- Sum of leaf counts over a list of subtrees. -/
  def leafCountList : List GameTree → Nat
    | [] => 0
    | c :: cs => leafCount c + leafCountList cs
end

-- Minimum and maximum leaf payoffs occurring in a game tree.
mutual
  /-- Minimum leaf payoff in a game tree. -/
  def minLeaf : GameTree → Int
    | .leaf v => v
    | .maxNode c cs => minLeafList (minLeaf c) cs
    | .minNode c cs => minLeafList (minLeaf c) cs

  /-- Minimum leaf payoff accumulator over a list of subtrees. -/
  def minLeafList (acc : Int) : List GameTree → Int
    | [] => acc
    | c :: cs => minLeafList (min acc (minLeaf c)) cs
end

mutual
  /-- Maximum leaf payoff in a game tree. -/
  def maxLeaf : GameTree → Int
    | .leaf v => v
    | .maxNode c cs => maxLeafList (maxLeaf c) cs
    | .minNode c cs => maxLeafList (maxLeaf c) cs

  /-- Maximum leaf payoff accumulator over a list of subtrees. -/
  def maxLeafList (acc : Int) : List GameTree → Int
    | [] => acc
    | c :: cs => maxLeafList (max acc (maxLeaf c)) cs
end

-- Dual (negamax) game tree obtained by negating all leaves and swapping MAX/MIN.
mutual
  /-- Negamax dual game tree. -/
  def dualTree : GameTree → GameTree
    | .leaf v => .leaf (-v)
    | .maxNode c cs => .minNode (dualTree c) (dualTreeList cs)
    | .minNode c cs => .maxNode (dualTree c) (dualTreeList cs)

  /-- Dual transformation mapped over a child list. -/
  def dualTreeList : List GameTree → List GameTree
    | [] => []
    | c :: cs => dualTree c :: dualTreeList cs
end

/-- Theorem 1: Every non-empty game tree contains at least one leaf. -/
theorem leafCount_pos (t : GameTree) : 1 ≤ leafCount t := by
  cases t with
  | leaf _ => simp [leafCount]
  | maxNode c cs =>
    have h := leafCount_pos c
    simp only [leafCount]
    omega
  | minNode c cs =>
    have h := leafCount_pos c
    simp only [leafCount]
    omega

mutual
  private theorem minimax_bounds_tree : ∀ t : GameTree,
      minLeaf t ≤ minimax t ∧ minimax t ≤ maxLeaf t
    | .leaf v => by simp [minimax, minLeaf, maxLeaf]
    | .maxNode c cs => by
      have hc := minimax_bounds_tree c
      have hcs := minimax_bounds_list cs (minLeaf c) (minimax c) (maxLeaf c) hc.1 hc.2
      exact ⟨hcs.1, hcs.2.1⟩
    | .minNode c cs => by
      have hc := minimax_bounds_tree c
      have hcs := minimax_bounds_list cs (minLeaf c) (minimax c) (maxLeaf c) hc.1 hc.2
      exact ⟨hcs.2.2.1, hcs.2.2.2⟩

  private theorem minimax_bounds_list : ∀ (cs : List GameTree) (lo a hi : Int),
      lo ≤ a → a ≤ hi →
      minLeafList lo cs ≤ minimaxMaxList a cs ∧
      minimaxMaxList a cs ≤ maxLeafList hi cs ∧
      minLeafList lo cs ≤ minimaxMinList a cs ∧
      minimaxMinList a cs ≤ maxLeafList hi cs
    | [], lo, a, hi, h1, h2 => by
      simp [minLeafList, maxLeafList, minimaxMaxList, minimaxMinList, h1, h2]
    | c :: cs, lo, a, hi, h1, h2 => by
      have hc := minimax_bounds_tree c
      have hmax := minimax_bounds_list cs (min lo (minLeaf c)) (max a (minimax c)) (max hi (maxLeaf c))
        (by omega) (by omega)
      have hmin := minimax_bounds_list cs (min lo (minLeaf c)) (min a (minimax c)) (max hi (maxLeaf c))
        (by omega) (by omega)
      exact ⟨hmax.1, hmax.2.1, hmin.2.2.1, hmin.2.2.2⟩
end

/-- Theorem 2: Exact minimax always lies between the minimum and maximum leaf payoffs. -/
theorem minimax_bounds (t : GameTree) :
    minLeaf t ≤ minimax t ∧ minimax t ≤ maxLeaf t :=
  minimax_bounds_tree t

private theorem neg_max_eq_min_neg (a b : Int) : -(max a b) = min (-a) (-b) := by omega
private theorem neg_min_eq_max_neg (a b : Int) : -(min a b) = max (-a) (-b) := by omega

mutual
  private theorem minimax_dual_tree : ∀ t : GameTree, minimax (dualTree t) = -minimax t
    | .leaf v => by simp [dualTree, minimax]
    | .maxNode c cs => by
      have hc := minimax_dual_tree c
      have hcs := (minimax_dual_list cs (minimax c)).1
      simp only [dualTree, minimax, hc]
      exact hcs
    | .minNode c cs => by
      have hc := minimax_dual_tree c
      have hcs := (minimax_dual_list cs (minimax c)).2
      simp only [dualTree, minimax, hc]
      exact hcs

  private theorem minimax_dual_list : ∀ (cs : List GameTree) (a : Int),
      minimaxMinList (-a) (dualTreeList cs) = -minimaxMaxList a cs ∧
      minimaxMaxList (-a) (dualTreeList cs) = -minimaxMinList a cs
    | [], a => by simp [dualTreeList, minimaxMaxList, minimaxMinList]
    | c :: cs, a => by
      have hc := minimax_dual_tree c
      have h1 := (minimax_dual_list cs (max a (minimax c))).1
      have h2 := (minimax_dual_list cs (min a (minimax c))).2
      constructor
      · simp only [dualTreeList, minimaxMinList, minimaxMaxList, hc]
        rw [← neg_max_eq_min_neg]
        exact h1
      · simp only [dualTreeList, minimaxMaxList, minimaxMinList, hc]
        rw [← neg_min_eq_max_neg]
        exact h2
end

/-- Theorem 3: Exact negamax duality (`minimax (dualTree t) = -minimax t`). -/
theorem minimax_neg_duality (t : GameTree) : minimax (dualTree t) = -minimax t :=
  minimax_dual_tree t

/-- Theorem 4: Swapping the first two children preserves exact minimax value at both MAX and MIN nodes. -/
theorem minimax_swap_first_two (c1 c2 : GameTree) (cs : List GameTree) :
    minimax (.maxNode c1 (c2 :: cs)) = minimax (.maxNode c2 (c1 :: cs)) ∧
    minimax (.minNode c1 (c2 :: cs)) = minimax (.minNode c2 (c1 :: cs)) := by
  constructor
  · simp only [minimax, minimaxMaxList]
    have h : max (minimax c1) (minimax c2) = max (minimax c2) (minimax c1) := by omega
    rw [h]
  · simp only [minimax, minimaxMinList]
    have h : min (minimax c1) (minimax c2) = min (minimax c2) (minimax c1) := by omega
    rw [h]

/-! ==========================================================================
    PILLAR 2: KNUTH-MOORE 1975 FAIL-SOFT & FAIL-HARD ALPHA-BETA SOUNDNESS
    ========================================================================== -/

-- Direct-style Knuth-Moore fail-soft alpha-beta evaluator with immediate β/α cutoffs.
mutual
  /-- Fail-soft alpha-beta evaluator on window `(α, β)`. -/
  def abVal (α β : Int) : GameTree → Int
    | .leaf v => v
    | .maxNode c cs =>
      let v := abVal α β c
      abMaxList α β v cs
    | .minNode c cs =>
      let v := abVal α β c
      abMinList α β v cs

  /-- Tail loop for MAX nodes with immediate β-cutoff (`β ≤ best`). -/
  def abMaxList (α β best : Int) : List GameTree → Int
    | [] => best
    | c :: cs =>
      if β ≤ best then
        best
      else
        let v := abVal (max α best) β c
        abMaxList α β (max best v) cs

  /-- Tail loop for MIN nodes with immediate α-cutoff (`best ≤ α`). -/
  def abMinList (α β best : Int) : List GameTree → Int
    | [] => best
    | c :: cs =>
      if best ≤ α then
        best
      else
        let v := abVal α (min β best) c
        abMinList α β (min best v) cs
end

/-- Fail-soft 3-case Knuth-Moore soundness invariant for value `v` vs true minimax `m` on `(α, β)`. -/
def FailSoftRel (α β v m : Int) : Prop :=
  (v ≤ α → m ≤ v) ∧
  (α < v ∧ v < β → v = m) ∧
  (β ≤ v → v ≤ m)

private theorem minimaxMaxList_ge_acc (acc : Int) (cs : List GameTree) :
    acc ≤ minimaxMaxList acc cs := by
  induction cs generalizing acc with
  | nil => exact Int.le_refl acc
  | cons c cs ih =>
    simp only [minimaxMaxList]
    have h := ih (max acc (minimax c))
    omega

private theorem minimaxMinList_le_acc (acc : Int) (cs : List GameTree) :
    minimaxMinList acc cs ≤ acc := by
  induction cs generalizing acc with
  | nil => exact Int.le_refl acc
  | cons c cs ih =>
    simp only [minimaxMinList]
    have h := ih (min acc (minimax c))
    omega

private theorem failSoft_max_step
    {α β best M v m : Int}
    (_hαβ : α < β)
    (_hbest_lt : ¬ (β ≤ best))
    (hprev : FailSoftRel α β best M)
    (hcur : FailSoftRel (max α best) β v m) :
    FailSoftRel α β (max best v) (max M m) := by
  rcases hprev with ⟨hp1, hp2, hp3⟩
  rcases hcur with ⟨hc1, hc2, hc3⟩
  refine ⟨?_, ?_, ?_⟩
  · intro hle
    have hb_le : best ≤ α := by omega
    have hv_le : v ≤ max α best := by omega
    have hM : M ≤ best := hp1 hb_le
    have hm : m ≤ v := hc1 hv_le
    omega
  · intro ⟨hlt1, hlt2⟩
    by_cases hvb : v ≤ best
    · have hb_gt : α < best := by omega
      have hb_lt : best < β := by omega
      have hM : best = M := hp2 ⟨hb_gt, hb_lt⟩
      have hv_le : v ≤ max α best := by omega
      have hm : m ≤ v := hc1 hv_le
      omega
    · have hv_gt : max α best < v := by omega
      have hv_lt : v < β := by omega
      have hm : v = m := hc2 ⟨hv_gt, hv_lt⟩
      have hM_le : M ≤ best := by
        by_cases hb_le : best ≤ α
        · exact hp1 hb_le
        · have hM_eq := hp2 ⟨by omega, by omega⟩
          omega
      omega
  · intro hge
    have hv_ge : β ≤ v := by omega
    have hm : v ≤ m := hc3 hv_ge
    omega

private theorem failSoft_min_step
    {α β best M v m : Int}
    (_hαβ : α < β)
    (_hbest_gt : ¬ (best ≤ α))
    (hprev : FailSoftRel α β best M)
    (hcur : FailSoftRel α (min β best) v m) :
    FailSoftRel α β (min best v) (min M m) := by
  rcases hprev with ⟨hp1, hp2, hp3⟩
  rcases hcur with ⟨hc1, hc2, hc3⟩
  refine ⟨?_, ?_, ?_⟩
  · intro hle
    have hv_le : v ≤ α := by omega
    have hm : m ≤ v := hc1 hv_le
    omega
  · intro ⟨hlt1, hlt2⟩
    by_cases hbv : best ≤ v
    · have hb_gt : α < best := by omega
      have hb_lt : best < β := by omega
      have hM : best = M := hp2 ⟨hb_gt, hb_lt⟩
      have hv_ge : min β best ≤ v := by omega
      have hm : v ≤ m := hc3 hv_ge
      omega
    · have hv_gt : α < v := by omega
      have hv_lt : v < min β best := by omega
      have hm : v = m := hc2 ⟨hv_gt, hv_lt⟩
      have hM_ge : best ≤ M := by
        by_cases hb_ge : β ≤ best
        · exact hp3 hb_ge
        · have hM_eq := hp2 ⟨by omega, by omega⟩
          omega
      omega
  · intro hge
    have hb_ge : β ≤ best := by omega
    have hv_ge : min β best ≤ v := by omega
    have hM : best ≤ M := hp3 hb_ge
    have hm : v ≤ m := hc3 hv_ge
    omega

mutual
  private theorem knuth_moore_tree : ∀ (t : GameTree) (α β : Int), α < β →
      FailSoftRel α β (abVal α β t) (minimax t)
    | .leaf v, α, β, _ => by
      unfold abVal minimax FailSoftRel
      exact ⟨fun _ => Int.le_refl v, fun _ => rfl, fun _ => Int.le_refl v⟩
    | .maxNode c cs, α, β, hαβ => by
      have hc := knuth_moore_tree c α β hαβ
      exact (knuth_moore_list cs α β (abVal α β c) (minimax c) hαβ hc).1
    | .minNode c cs, α, β, hαβ => by
      have hc := knuth_moore_tree c α β hαβ
      exact (knuth_moore_list cs α β (abVal α β c) (minimax c) hαβ hc).2

  private theorem knuth_moore_list : ∀ (cs : List GameTree) (α β best M : Int),
      α < β → FailSoftRel α β best M →
      FailSoftRel α β (abMaxList α β best cs) (minimaxMaxList M cs) ∧
      FailSoftRel α β (abMinList α β best cs) (minimaxMinList M cs)
    | [], _, _, _, _, _, hrel => ⟨hrel, hrel⟩
    | c :: cs, α, β, best, M, hαβ, hrel => by
      constructor
      · simp only [abMaxList, minimaxMaxList]
        by_cases hcut : β ≤ best
        · simp only [hcut, ↓reduceIte]
          have hge := minimaxMaxList_ge_acc (max M (minimax c)) cs
          have hM : best ≤ M := hrel.2.2 hcut
          refine ⟨fun h => by omega, fun h => by omega, fun _ => by omega⟩
        · simp only [hcut, ↓reduceIte]
          have hα'_lt : max α best < β := by omega
          have hc := knuth_moore_tree c (max α best) β hα'_lt
          have hstep := failSoft_max_step hαβ hcut hrel hc
          exact (knuth_moore_list cs α β (max best (abVal (max α best) β c))
            (max M (minimax c)) hαβ hstep).1
      · simp only [abMinList, minimaxMinList]
        by_cases hcut : best ≤ α
        · simp only [hcut, ↓reduceIte]
          have hle := minimaxMinList_le_acc (min M (minimax c)) cs
          have hM : M ≤ best := hrel.1 hcut
          refine ⟨fun _ => by omega, fun h => by omega, fun h => by omega⟩
        · simp only [hcut, ↓reduceIte]
          have hβ'_gt : α < min β best := by omega
          have hc := knuth_moore_tree c α (min β best) hβ'_gt
          have hstep := failSoft_min_step hαβ hcut hrel hc
          exact (knuth_moore_list cs α β (min best (abVal α (min β best) c))
            (min M (minimax c)) hαβ hstep).2
end

/-- Theorem 5 (Knuth-Moore 1975 Full 3-Case Fail-Soft Soundness):
    For every non-empty game tree `t` and every window `α < β`,
    fail-soft alpha-beta satisfies all three Knuth-Moore inequalities. -/
theorem knuth_moore_fail_soft_soundness (t : GameTree) (α β : Int) (hαβ : α < β) :
    FailSoftRel α β (abVal α β t) (minimax t) :=
  knuth_moore_tree t α β hαβ

/-- Window clamping operator `clamp α β x = max α (min β x)`. -/
def clamp (α β x : Int) : Int := max α (min β x)

/-- Theorem 6 (Knuth-Moore Fail-Hard Clamping Identity):
    Clamping the alpha-beta value to `[α, β]` equals clamping exact minimax to `[α, β]`. -/
theorem knuth_moore_fail_hard_clamp (t : GameTree) (α β : Int) (hαβ : α < β) :
    clamp α β (abVal α β t) = clamp α β (minimax t) := by
  rcases knuth_moore_fail_soft_soundness t α β hαβ with ⟨h1, h2, h3⟩
  simp only [clamp]
  by_cases hle : abVal α β t ≤ α
  · have hm := h1 hle; omega
  · by_cases hge : β ≤ abVal α β t
    · have hm := h3 hge; omega
    · have hm := h2 ⟨by omega, by omega⟩; omega

/-- Theorem 7 (Full-Window Exactness):
    Whenever `α < minLeaf t` and `maxLeaf t < β`, alpha-beta returns exact `minimax t`. -/
theorem abVal_full_window_exact (t : GameTree) (α β : Int)
    (hlo : α < minLeaf t) (hhi : maxLeaf t < β) :
    abVal α β t = minimax t := by
  have hb := minimax_bounds t
  have hαβ : α < β := by omega
  rcases knuth_moore_fail_soft_soundness t α β hαβ with ⟨h1, h2, h3⟩
  by_cases hle : abVal α β t ≤ α
  · have hm := h1 hle; omega
  · by_cases hge : β ≤ abVal α β t
    · have hm := h3 hge; omega
    · exact h2 ⟨by omega, by omega⟩

/-- Aspiration-window search with automatic fail-low / fail-high re-search fallback. -/
def aspirationSearch (t : GameTree) (lo hi g Δ : Int) : Int :=
  let v := abVal (g - Δ) (g + Δ) t
  if v ≤ g - Δ then
    abVal lo (v + 1) t
  else if g + Δ ≤ v then
    abVal (v - 1) hi t
  else
    v

/-- Theorem 8 (Aspiration-Window Re-Search Soundness):
    For any guess `g`, radius `Δ > 0`, and enclosing bounds `lo < minLeaf t`, `maxLeaf t < hi`,
    aspiration search with single narrowed re-search always returns exact `minimax t`. -/
theorem aspiration_search_exact (t : GameTree) (lo hi g Δ : Int)
    (hΔ : 0 < Δ) (hlo : lo < minLeaf t) (hhi : maxLeaf t < hi) :
    aspirationSearch t lo hi g Δ = minimax t := by
  have hb := minimax_bounds t
  have hwin : g - Δ < g + Δ := by omega
  rcases knuth_moore_fail_soft_soundness t (g - Δ) (g + Δ) hwin with ⟨h1, h2, h3⟩
  simp only [aspirationSearch]
  by_cases hlow : abVal (g - Δ) (g + Δ) t ≤ g - Δ
  · simp only [hlow, ↓reduceIte]
    have hm_le : minimax t ≤ abVal (g - Δ) (g + Δ) t := h1 hlow
    have hwin2 : lo < abVal (g - Δ) (g + Δ) t + 1 := by omega
    rcases knuth_moore_fail_soft_soundness t lo (abVal (g - Δ) (g + Δ) t + 1) hwin2 with ⟨r1, r2, r3⟩
    by_cases hle : abVal lo (abVal (g - Δ) (g + Δ) t + 1) t ≤ lo
    · have := r1 hle; omega
    · by_cases hge : abVal (g - Δ) (g + Δ) t + 1 ≤ abVal lo (abVal (g - Δ) (g + Δ) t + 1) t
      · have := r3 hge; omega
      · exact r2 ⟨by omega, by omega⟩
  · simp only [hlow, ↓reduceIte]
    by_cases hhigh : g + Δ ≤ abVal (g - Δ) (g + Δ) t
    · simp only [hhigh, ↓reduceIte]
      have hm_ge : abVal (g - Δ) (g + Δ) t ≤ minimax t := h3 hhigh
      have hwin2 : abVal (g - Δ) (g + Δ) t - 1 < hi := by omega
      rcases knuth_moore_fail_soft_soundness t (abVal (g - Δ) (g + Δ) t - 1) hi hwin2 with ⟨r1, r2, r3⟩
      by_cases hle : abVal (abVal (g - Δ) (g + Δ) t - 1) hi t ≤ abVal (g - Δ) (g + Δ) t - 1
      · have := r1 hle; omega
      · by_cases hge : hi ≤ abVal (abVal (g - Δ) (g + Δ) t - 1) hi t
        · have := r3 hge; omega
        · exact r2 ⟨by omega, by omega⟩
    · simp only [hhigh, ↓reduceIte]
      exact h2 ⟨by omega, by omega⟩

/-! ==========================================================================
    PILLAR 3: GENUINE HIGHER-ORDER MONADIC CONTINUATIONS (ReaderCont + callCC)
              AND EXACT PARAMETRIC CPS-TO-DIRECT EQUIVALENCE
    ========================================================================== -/

/-- Continuation monad `Cont r α = (α → r) → r`. -/
def Cont (r α : Type) : Type := (α → r) → r

def Cont.pure {r α : Type} (x : α) : Cont r α := fun k => k x

def Cont.bind {r α β : Type} (m : Cont r α) (f : α → Cont r β) : Cont r β :=
  fun k => m (fun a => f a k)

/-- Delimited / escape continuation combinator `callCC`. -/
def Cont.callCC {r α β : Type} (f : (α → Cont r β) → Cont r α) : Cont r α :=
  fun k => f (fun a _ => k a) k

/-- Reader-over-Continuation monad `ReaderCont ρ r α = ρ → Cont r α`. -/
def ReaderCont (ρ r α : Type) : Type := ρ → Cont r α

def ReaderCont.pure {ρ r α : Type} (x : α) : ReaderCont ρ r α :=
  fun _ => Cont.pure x

def ReaderCont.bind {ρ r α β : Type} (m : ReaderCont ρ r α) (f : α → ReaderCont ρ r β) :
    ReaderCont ρ r β :=
  fun env => Cont.bind (m env) (fun a => f a env)

def ReaderCont.ask {ρ r : Type} : ReaderCont ρ r ρ :=
  fun env => Cont.pure env

def ReaderCont.localEnv {ρ r α : Type} (g : ρ → ρ) (m : ReaderCont ρ r α) : ReaderCont ρ r α :=
  fun env => m (g env)

def ReaderCont.callCC {ρ r α β : Type} (f : (α → ReaderCont ρ r β) → ReaderCont ρ r α) :
    ReaderCont ρ r α :=
  fun env k => f (fun a _ _ => k a) env k

/-- Theorem 9: Exact Monad laws for both `Cont` and `ReaderCont`. -/
theorem cont_and_readerCont_monad_laws {ρ r α β γ : Type}
    (x : α) (m : Cont r α) (f : α → Cont r β) (g : β → Cont r γ)
    (rm : ReaderCont ρ r α) (rf : α → ReaderCont ρ r β) (rg : β → ReaderCont ρ r γ) :
    (Cont.bind (Cont.pure x) f = f x) ∧
    (Cont.bind m Cont.pure = m) ∧
    (Cont.bind (Cont.bind m f) g = Cont.bind m (fun a => Cont.bind (f a) g)) ∧
    (ReaderCont.bind (ReaderCont.pure x) rf = rf x) ∧
    (ReaderCont.bind rm ReaderCont.pure = rm) ∧
    (ReaderCont.bind (ReaderCont.bind rm rf) rg =
      ReaderCont.bind rm (fun a => ReaderCont.bind (rf a) rg)) :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- Theorem 10 (`callCC` Immediate Short-Circuit Abort Law):
    Invoking the escape continuation `exit x` immediately abandons any subsequent
    monadic continuation `f` and yields `pure x`. -/
theorem callCC_abort_law {ρ r α β : Type} (x : α) (f : β → ReaderCont ρ r α) :
    ReaderCont.callCC (fun exit => ReaderCont.bind (exit x) f) = ReaderCont.pure x :=
  rfl

-- Genuine higher-order monadic-continuation alpha-beta evaluator using ReaderCont + callCC.
mutual
  /-- Higher-order `ReaderCont (Int × Int) r Int` alpha-beta evaluator with `callCC` cutoffs. -/
  def abCPS {r : Type} : GameTree → ReaderCont (Int × Int) r Int
    | .leaf v => ReaderCont.pure v
    | .maxNode c cs =>
      ReaderCont.callCC (fun exit =>
        ReaderCont.bind (abCPS c) (fun v => abMaxCPS exit v cs))
    | .minNode c cs =>
      ReaderCont.callCC (fun exit =>
        ReaderCont.bind (abCPS c) (fun v => abMinCPS exit v cs))

  /-- CPS sibling loop for MAX nodes with immediate `exit best` β-cutoff. -/
  def abMaxCPS {r : Type} (exit : Int → ReaderCont (Int × Int) r Int) (best : Int) :
      List GameTree → ReaderCont (Int × Int) r Int
    | [] => ReaderCont.pure best
    | c :: cs =>
      ReaderCont.bind ReaderCont.ask (fun (α, β) =>
        if β ≤ best then
          exit best
        else
          ReaderCont.bind
            (ReaderCont.localEnv (fun _ => (max α best, β)) (abCPS c))
            (fun v => abMaxCPS exit (max best v) cs))

  /-- CPS sibling loop for MIN nodes with immediate `exit best` α-cutoff. -/
  def abMinCPS {r : Type} (exit : Int → ReaderCont (Int × Int) r Int) (best : Int) :
      List GameTree → ReaderCont (Int × Int) r Int
    | [] => ReaderCont.pure best
    | c :: cs =>
      ReaderCont.bind ReaderCont.ask (fun (α, β) =>
        if best ≤ α then
          exit best
        else
          ReaderCont.bind
            (ReaderCont.localEnv (fun _ => (α, min β best)) (abCPS c))
            (fun v => abMinCPS exit (min best v) cs))
end

mutual
  private theorem abCPS_eq_abVal_tree {r : Type} :
      ∀ (t : GameTree) (α β : Int) (k : Int → r), abCPS t (α, β) k = k (abVal α β t)
    | .leaf _, _, _, _ => rfl
    | .maxNode c cs, α, β, k => by
      simp only [abCPS, ReaderCont.callCC, ReaderCont.bind, Cont.bind, abVal]
      rw [abCPS_eq_abVal_tree c α β]
      exact (abCPS_eq_abVal_list cs α β (abVal α β c) k).1
    | .minNode c cs, α, β, k => by
      simp only [abCPS, ReaderCont.callCC, ReaderCont.bind, Cont.bind, abVal]
      rw [abCPS_eq_abVal_tree c α β]
      exact (abCPS_eq_abVal_list cs α β (abVal α β c) k).2

  private theorem abCPS_eq_abVal_list {r : Type} :
      ∀ (cs : List GameTree) (α β best : Int) (k : Int → r),
        abMaxCPS (fun a _ _ => k a) best cs (α, β) k = k (abMaxList α β best cs) ∧
        abMinCPS (fun a _ _ => k a) best cs (α, β) k = k (abMinList α β best cs)
    | [], _, _, _, _ => ⟨rfl, rfl⟩
    | c :: cs, α, β, best, k => by
      constructor
      · simp only [abMaxCPS, ReaderCont.bind, ReaderCont.ask, Cont.bind, Cont.pure, abMaxList]
        by_cases hcut : β ≤ best
        · simp only [hcut, ↓reduceIte]
        · simp only [hcut, ↓reduceIte, ReaderCont.bind, ReaderCont.localEnv, Cont.bind]
          rw [abCPS_eq_abVal_tree c (max α best) β]
          exact (abCPS_eq_abVal_list cs α β (max best (abVal (max α best) β c)) k).1
      · simp only [abMinCPS, ReaderCont.bind, ReaderCont.ask, Cont.bind, Cont.pure, abMinList]
        by_cases hcut : best ≤ α
        · simp only [hcut, ↓reduceIte]
        · simp only [hcut, ↓reduceIte, ReaderCont.bind, ReaderCont.localEnv, Cont.bind]
          rw [abCPS_eq_abVal_tree c α (min β best)]
          exact (abCPS_eq_abVal_list cs α β (min best (abVal α (min β best) c)) k).2
end

/-- Theorem 11 (Exact Parametric CPS-to-Direct Alpha-Beta Equivalence):
    For EVERY answer type `r`, EVERY window `(α, β)`, EVERY game tree `t`,
    and EVERY continuation `k : Int → r`, the higher-order `ReaderCont + callCC`
    alpha-beta evaluator equals `k (abVal α β t)`. -/
theorem abCPS_eq_abVal {r : Type} (t : GameTree) (α β : Int) (k : Int → r) :
    abCPS t (α, β) k = k (abVal α β t) :=
  abCPS_eq_abVal_tree t α β k

/-- Theorem 12 (Higher-Order CPS Alpha-Beta Soundness and Full-Window Exactness):
    Running `abCPS` with the identity continuation satisfies full Knuth-Moore 3-case
    soundness and equals exact `minimax t` on every strictly enclosing window. -/
theorem abCPS_soundness_and_full_window (t : GameTree) (α β : Int) (hαβ : α < β) :
    FailSoftRel α β (abCPS t (α, β) id) (minimax t) ∧
    (α < minLeaf t → maxLeaf t < β → abCPS t (α, β) id = minimax t) := by
  rw [abCPS_eq_abVal]
  exact ⟨knuth_moore_fail_soft_soundness t α β hαβ,
         fun hlo hhi => abVal_full_window_exact t α β hlo hhi⟩

/-! ==========================================================================
    PILLAR 4: GENUINE PLY-BY-PLY SUBGAME OPTIMALITY (`IsOptimalPlay`),
              OPTIMAL-PLAY EXTRACTION, AND v1 WEAK-COROLLARY-2 COUNTEREXAMPLE
    ========================================================================== -/

/-- Index into the non-empty child list `c :: cs`. -/
def childAt (c : GameTree) (cs : List GameTree) : Nat → Option GameTree
  | 0 => some c
  | i + 1 => cs[i]?

/-- Walk a sequence of child indices down a game tree, returning the reached leaf payoff. -/
def followPath : GameTree → List Nat → Option Int
  | .leaf v, [] => some v
  | .leaf _, _ :: _ => none
  | .maxNode c cs, i :: rest =>
    match childAt c cs i with
    | some child => followPath child rest
    | none => none
  | .maxNode _ _, [] => none
  | .minNode c cs, i :: rest =>
    match childAt c cs i with
    | some child => followPath child rest
    | none => none
  | .minNode _ _, [] => none

/-- Genuine ply-by-ply Definition-2 subgame optimality predicate:
    at EVERY internal node along the path, the selected child index exists AND achieves
    the exact minimax value of that subgame, and the remainder of the path is optimal
    for that child subgame. -/
def IsOptimalPlay : GameTree → List Nat → Prop
  | .leaf _, p => p = []
  | .maxNode _ _, [] => False
  | .maxNode c cs, i :: rest =>
    match childAt c cs i with
    | some child => minimax child = minimax (.maxNode c cs) ∧ IsOptimalPlay child rest
    | none => False
  | .minNode _ _, [] => False
  | .minNode c cs, i :: rest =>
    match childAt c cs i with
    | some child => minimax child = minimax (.minNode c cs) ∧ IsOptimalPlay child rest
    | none => False

/-- Theorem 13: Every ply-by-ply optimal play reaches a genuine leaf whose exact payoff
    equals `minimax t`. -/
theorem isOptimalPlay_implies_followPath (t : GameTree) (p : List Nat)
    (h : IsOptimalPlay t p) : followPath t p = some (minimax t) := by
  induction p generalizing t with
  | nil =>
    cases t with
    | leaf _ => rfl
    | maxNode _ _ => cases h
    | minNode _ _ => cases h
  | cons i rest ih =>
    cases t with
    | leaf _ => cases h
    | maxNode c cs =>
      simp only [IsOptimalPlay] at h
      simp only [followPath]
      cases hchild : childAt c cs i with
      | none => rw [hchild] at h; cases h
      | some child =>
        rw [hchild] at h
        rcases h with ⟨hval, hopt⟩
        dsimp only
        rw [ih child hopt, hval]
    | minNode c cs =>
      simp only [IsOptimalPlay] at h
      simp only [followPath]
      cases hchild : childAt c cs i with
      | none => rw [hchild] at h; cases h
      | some child =>
        rw [hchild] at h
        rcases h with ⟨hval, hopt⟩
        dsimp only
        rw [ih child hopt, hval]

-- Alpha-beta evaluator augmented with exact principal-variation play extraction.
mutual
  /-- Alpha-beta with exact principal-variation move-index sequence extraction. -/
  def abPlay (α β : Int) : GameTree → Int × List Nat
    | .leaf v => (v, [])
    | .maxNode c cs =>
      let (v, p) := abPlay α β c
      abPlayMaxList α β v (0 :: p) 1 cs
    | .minNode c cs =>
      let (v, p) := abPlay α β c
      abPlayMinList α β v (0 :: p) 1 cs

  /-- Tail loop for MAX-node principal-variation extraction. -/
  def abPlayMaxList (α β best : Int) (bestPath : List Nat) (idx : Nat) :
      List GameTree → Int × List Nat
    | [] => (best, bestPath)
    | c :: cs =>
      if β ≤ best then
        (best, bestPath)
      else
        let (v, p) := abPlay (max α best) β c
        if best < v then
          abPlayMaxList α β v (idx :: p) (idx + 1) cs
        else
          abPlayMaxList α β best bestPath (idx + 1) cs

  /-- Tail loop for MIN-node principal-variation extraction. -/
  def abPlayMinList (α β best : Int) (bestPath : List Nat) (idx : Nat) :
      List GameTree → Int × List Nat
    | [] => (best, bestPath)
    | c :: cs =>
      if best ≤ α then
        (best, bestPath)
      else
        let (v, p) := abPlay α (min β best) c
        if v < best then
          abPlayMinList α β v (idx :: p) (idx + 1) cs
        else
          abPlayMinList α β best bestPath (idx + 1) cs
end

mutual
  private theorem abPlay_fst_tree : ∀ (t : GameTree) (α β : Int), (abPlay α β t).1 = abVal α β t
    | .leaf _, _, _ => rfl
    | .maxNode c cs, α, β => by
      simp only [abPlay, abVal]
      have hc := abPlay_fst_tree c α β
      have hcs := (abPlay_fst_list cs α β (abPlay α β c).1 (0 :: (abPlay α β c).2) 1).1
      rw [hcs, hc]
    | .minNode c cs, α, β => by
      simp only [abPlay, abVal]
      have hc := abPlay_fst_tree c α β
      have hcs := (abPlay_fst_list cs α β (abPlay α β c).1 (0 :: (abPlay α β c).2) 1).2
      rw [hcs, hc]

  private theorem abPlay_fst_list :
      ∀ (cs : List GameTree) (α β best : Int) (bp : List Nat) (idx : Nat),
        (abPlayMaxList α β best bp idx cs).1 = abMaxList α β best cs ∧
        (abPlayMinList α β best bp idx cs).1 = abMinList α β best cs
    | [], _, _, _, _, _ => ⟨rfl, rfl⟩
    | c :: cs, α, β, best, bp, idx => by
      constructor
      · simp only [abPlayMaxList, abMaxList]
        by_cases hcut : β ≤ best
        · simp only [hcut, ↓reduceIte]
        · simp only [hcut, ↓reduceIte]
          have hc := abPlay_fst_tree c (max α best) β
          by_cases himp : best < (abPlay (max α best) β c).1
          · simp only [himp, ↓reduceIte]
            have hcs := (abPlay_fst_list cs α β (abPlay (max α best) β c).1
              (idx :: (abPlay (max α best) β c).2) (idx + 1)).1
            rw [hcs, hc]
            have hmax : max best (abVal (max α best) β c) = abVal (max α best) β c := by omega
            rw [hmax]
          · simp only [himp, ↓reduceIte]
            have hcs := (abPlay_fst_list cs α β best bp (idx + 1)).1
            rw [hcs]
            have hmax : max best (abVal (max α best) β c) = best := by omega
            rw [hmax]
      · simp only [abPlayMinList, abMinList]
        by_cases hcut : best ≤ α
        · simp only [hcut, ↓reduceIte]
        · simp only [hcut, ↓reduceIte]
          have hc := abPlay_fst_tree c α (min β best)
          by_cases himp : (abPlay α (min β best) c).1 < best
          · simp only [himp, ↓reduceIte]
            have hcs := (abPlay_fst_list cs α β (abPlay α (min β best) c).1
              (idx :: (abPlay α (min β best) c).2) (idx + 1)).2
            rw [hcs, hc]
            have hmin : min best (abVal α (min β best) c) = abVal α (min β best) c := by omega
            rw [hmin]
          · simp only [himp, ↓reduceIte]
            have hcs := (abPlay_fst_list cs α β best bp (idx + 1)).2
            rw [hcs]
            have hmin : min best (abVal α (min β best) c) = best := by omega
            rw [hmin]
end

/-- Witness invariant for prefix of a MAX/MIN child list at offset `idx`:
    when `α < best < β`, `bestPath` selects a valid child `i :: rest` from the parent's
    child list `c0 :: cs0` with `minimax child = best` and `IsOptimalPlay child rest`. -/
def ValidChildWitness (c0 : GameTree) (cs0 : List GameTree) (val : Int) (p : List Nat) : Prop :=
  ∃ i rest child, p = i :: rest ∧ childAt c0 cs0 i = some child ∧
    minimax child = val ∧ IsOptimalPlay child rest

mutual
  private theorem abPlay_opt_tree : ∀ (t : GameTree) (α β : Int), α < β →
      α < (abPlay α β t).1 → (abPlay α β t).1 < β →
      IsOptimalPlay t (abPlay α β t).2
    | .leaf _, _, _, _, _, _ => rfl
    | .maxNode c cs, α, β, hαβ, hlt1, hlt2 => by
      simp only [abPlay] at hlt1 hlt2 ⊢
      have hfst := abPlay_fst_tree c α β
      have hfs : FailSoftRel α β (abPlay α β c).1 (minimax c) := by
        rw [hfst]; exact knuth_moore_fail_soft_soundness c α β hαβ
      have hbase : α < (abPlay α β c).1 ∧ (abPlay α β c).1 < β →
          ValidChildWitness c cs (abPlay α β c).1 (0 :: (abPlay α β c).2) := by
        intro ⟨ha, hb⟩
        have hopt := abPlay_opt_tree c α β hαβ ha hb
        have heq := hfs.2.1 ⟨ha, hb⟩
        exact ⟨0, (abPlay α β c).2, c, rfl, rfl, heq.symm, hopt⟩
      have hidx : ∀ (j : Nat) (x : GameTree), cs[j]? = some x → childAt c cs (1 + j) = some x := by
        intro j x hx
        have h1j : 1 + j = j + 1 := by omega
        rw [h1j]; exact hx
      have hw := (abPlay_opt_list cs c cs α β (abPlay α β c).1 (minimax c)
        (0 :: (abPlay α β c).2) 1 hαβ hidx hfs hbase).1 ⟨hlt1, hlt2⟩
      rcases hw with ⟨i, rest, child, hp, hch, hval, hopt⟩
      rw [hp]
      simp only [IsOptimalPlay, hch, minimax]
      exact ⟨hval, hopt⟩
    | .minNode c cs, α, β, hαβ, hlt1, hlt2 => by
      simp only [abPlay] at hlt1 hlt2 ⊢
      have hfst := abPlay_fst_tree c α β
      have hfs : FailSoftRel α β (abPlay α β c).1 (minimax c) := by
        rw [hfst]; exact knuth_moore_fail_soft_soundness c α β hαβ
      have hbase : α < (abPlay α β c).1 ∧ (abPlay α β c).1 < β →
          ValidChildWitness c cs (abPlay α β c).1 (0 :: (abPlay α β c).2) := by
        intro ⟨ha, hb⟩
        have hopt := abPlay_opt_tree c α β hαβ ha hb
        have heq := hfs.2.1 ⟨ha, hb⟩
        exact ⟨0, (abPlay α β c).2, c, rfl, rfl, heq.symm, hopt⟩
      have hidx : ∀ (j : Nat) (x : GameTree), cs[j]? = some x → childAt c cs (1 + j) = some x := by
        intro j x hx
        have h1j : 1 + j = j + 1 := by omega
        rw [h1j]; exact hx
      have hw := (abPlay_opt_list cs c cs α β (abPlay α β c).1 (minimax c)
        (0 :: (abPlay α β c).2) 1 hαβ hidx hfs hbase).2 ⟨hlt1, hlt2⟩
      rcases hw with ⟨i, rest, child, hp, hch, hval, hopt⟩
      rw [hp]
      simp only [IsOptimalPlay, hch, minimax]
      exact ⟨hval, hopt⟩

  private theorem abPlay_opt_list :
      ∀ (cs : List GameTree) (c0 : GameTree) (cs0 : List GameTree)
        (α β best M : Int) (bp : List Nat) (idx : Nat),
        α < β →
        (∀ (j : Nat) (x : GameTree), cs[j]? = some x → childAt c0 cs0 (idx + j) = some x) →
        FailSoftRel α β best M →
        (α < best ∧ best < β → ValidChildWitness c0 cs0 best bp) →
        (α < (abPlayMaxList α β best bp idx cs).1 ∧ (abPlayMaxList α β best bp idx cs).1 < β →
          ValidChildWitness c0 cs0 (minimaxMaxList M cs) (abPlayMaxList α β best bp idx cs).2) ∧
        (α < (abPlayMinList α β best bp idx cs).1 ∧ (abPlayMinList α β best bp idx cs).1 < β →
          ValidChildWitness c0 cs0 (minimaxMinList M cs) (abPlayMinList α β best bp idx cs).2)
    | [], c0, cs0, α, β, best, M, bp, idx, _, _, hfs, hw => by
      constructor
      · intro hwin
        have heq := hfs.2.1 hwin
        rcases hw hwin with ⟨i, rest, child, hp, hch, hval, hopt⟩
        exact ⟨i, rest, child, hp, hch, by simp [minimaxMaxList]; omega, hopt⟩
      · intro hwin
        have heq := hfs.2.1 hwin
        rcases hw hwin with ⟨i, rest, child, hp, hch, hval, hopt⟩
        exact ⟨i, rest, child, hp, hch, by simp [minimaxMinList]; omega, hopt⟩
    | c :: cs, c0, cs0, α, β, best, M, bp, idx, hαβ, hidx, hfs, hw => by
      have hidx_tail : ∀ (j : Nat) (x : GameTree), cs[j]? = some x →
          childAt c0 cs0 (idx + 1 + j) = some x := by
        intro j x hx
        have h := hidx (j + 1) x (by simpa using hx)
        have hadd : idx + (j + 1) = idx + 1 + j := by omega
        rw [hadd] at h
        exact h
      have hidx_head : childAt c0 cs0 idx = some c := by
        have h := hidx 0 c rfl
        simpa using h
      constructor
      · intro hwin
        simp only [abPlayMaxList] at hwin ⊢
        by_cases hcut : β ≤ best
        · simp only [hcut, ↓reduceIte] at hwin
          omega
        · simp only [hcut, ↓reduceIte] at hwin ⊢
          have hα'_lt : max α best < β := by omega
          have hcfst := abPlay_fst_tree c (max α best) β
          have hcfs : FailSoftRel (max α best) β (abPlay (max α best) β c).1 (minimax c) := by
            rw [hcfst]; exact knuth_moore_fail_soft_soundness c (max α best) β hα'_lt
          have hstep := failSoft_max_step hαβ hcut hfs hcfs
          by_cases himp : best < (abPlay (max α best) β c).1
          · simp only [himp, ↓reduceIte] at hwin ⊢
            have hmax_eq : max best (abPlay (max α best) β c).1 = (abPlay (max α best) β c).1 := by omega
            rw [hmax_eq] at hstep
            have hw' : α < (abPlay (max α best) β c).1 ∧ (abPlay (max α best) β c).1 < β →
                ValidChildWitness c0 cs0 (abPlay (max α best) β c).1 (idx :: (abPlay (max α best) β c).2) := by
              intro ⟨ha, hb⟩
              have hha : max α best < (abPlay (max α best) β c).1 := by omega
              have hopt := abPlay_opt_tree c (max α best) β hα'_lt hha hb
              have heq := hcfs.2.1 ⟨hha, hb⟩
              exact ⟨idx, (abPlay (max α best) β c).2, c, rfl, hidx_head, heq.symm, hopt⟩
            exact (abPlay_opt_list cs c0 cs0 α β (abPlay (max α best) β c).1 (max M (minimax c))
              (idx :: (abPlay (max α best) β c).2) (idx + 1) hαβ hidx_tail hstep hw').1 hwin
          · simp only [himp, ↓reduceIte] at hwin ⊢
            have hmax_eq : max best (abPlay (max α best) β c).1 = best := by omega
            rw [hmax_eq] at hstep
            exact (abPlay_opt_list cs c0 cs0 α β best (max M (minimax c))
              bp (idx + 1) hαβ hidx_tail hstep hw).1 hwin
      · intro hwin
        simp only [abPlayMinList] at hwin ⊢
        by_cases hcut : best ≤ α
        · simp only [hcut, ↓reduceIte] at hwin
          omega
        · simp only [hcut, ↓reduceIte] at hwin ⊢
          have hβ'_gt : α < min β best := by omega
          have hcfst := abPlay_fst_tree c α (min β best)
          have hcfs : FailSoftRel α (min β best) (abPlay α (min β best) c).1 (minimax c) := by
            rw [hcfst]; exact knuth_moore_fail_soft_soundness c α (min β best) hβ'_gt
          have hstep := failSoft_min_step hαβ hcut hfs hcfs
          by_cases himp : (abPlay α (min β best) c).1 < best
          · simp only [himp, ↓reduceIte] at hwin ⊢
            have hmin_eq : min best (abPlay α (min β best) c).1 = (abPlay α (min β best) c).1 := by omega
            rw [hmin_eq] at hstep
            have hw' : α < (abPlay α (min β best) c).1 ∧ (abPlay α (min β best) c).1 < β →
                ValidChildWitness c0 cs0 (abPlay α (min β best) c).1 (idx :: (abPlay α (min β best) c).2) := by
              intro ⟨ha, hb⟩
              have hhb : (abPlay α (min β best) c).1 < min β best := by omega
              have hopt := abPlay_opt_tree c α (min β best) hβ'_gt ha hhb
              have heq := hcfs.2.1 ⟨ha, hhb⟩
              exact ⟨idx, (abPlay α (min β best) c).2, c, rfl, hidx_head, heq.symm, hopt⟩
            exact (abPlay_opt_list cs c0 cs0 α β (abPlay α (min β best) c).1 (min M (minimax c))
              (idx :: (abPlay α (min β best) c).2) (idx + 1) hαβ hidx_tail hstep hw').2 hwin
          · simp only [himp, ↓reduceIte] at hwin ⊢
            have hmin_eq : min best (abPlay α (min β best) c).1 = best := by omega
            rw [hmin_eq] at hstep
            exact (abPlay_opt_list cs c0 cs0 α β best (min M (minimax c))
              bp (idx + 1) hαβ hidx_tail hstep hw).2 hwin
end

/-- Theorem 14 (Exact In-Window & Full-Window Ply-by-Ply Optimal Play Extraction):
    `(abPlay α β t).1 = abVal α β t`, and whenever the result lies strictly inside `(α, β)`
    (in particular for any strictly enclosing window), the extracted path satisfies full
    ply-by-ply `IsOptimalPlay t p` and reaches a leaf with value `minimax t`. -/
theorem abPlay_sound_and_optimal (t : GameTree) (α β : Int) (hαβ : α < β) :
    (abPlay α β t).1 = abVal α β t ∧
    (α < abVal α β t → abVal α β t < β →
      IsOptimalPlay t (abPlay α β t).2 ∧
      followPath t (abPlay α β t).2 = some (minimax t)) := by
  have hfst := abPlay_fst_tree t α β
  refine ⟨hfst, ?_⟩
  intro h1 h2
  have hopt := abPlay_opt_tree t α β hαβ (by rw [hfst]; exact h1) (by rw [hfst]; exact h2)
  exact ⟨hopt, isOptimalPlay_implies_followPath t (abPlay α β t).2 hopt⟩

/-- Explicit v1 counterexample tree `max(min(5, 1), 5)`. -/
def v1CexTree : GameTree :=
  .maxNode (.minNode (.leaf 5) [.leaf 1]) [.leaf 5]

/-- Theorem 15 (Formal Refutation of v1's Weak Corollary 2 Criterion):
    On `max(min(5, 1), 5)`, path `[0, 0]` reaches a genuine leaf whose value equals `minimax = 5`,
    yet `[0, 0]` is NOT a ply-by-ply optimal play (since child 0 has minimax value `1 ≠ 5`).
    Meanwhile `abPlay (-10) 10 v1CexTree` returns `(5, [1])`, which IS ply-by-ply optimal. -/
theorem v1_weak_cor2_counterexample :
    minimax v1CexTree = 5 ∧
    followPath v1CexTree [0, 0] = some (minimax v1CexTree) ∧
    ¬ IsOptimalPlay v1CexTree [0, 0] ∧
    abPlay (-10) 10 v1CexTree = (5, [1]) ∧
    IsOptimalPlay v1CexTree [1] := by
  refine ⟨rfl, rfl, ?_, rfl, ?_⟩
  · intro h
    simp [v1CexTree, IsOptimalPlay, childAt, minimax, minimaxMaxList, minimaxMinList] at h
    omega
  · simp [v1CexTree, IsOptimalPlay, childAt, minimax, minimaxMaxList, minimaxMinList]
    omega

/-! ==========================================================================
    PILLAR 5: LEAF-COUNT INSTRUMENTATION, KERNEL-CERTIFIED WIKIPEDIA 36->18 TREE,
              AND KNUTH-MOORE 1975 CRITICAL-TREE COMPLEXITY (b^⌈d/2⌉ + b^⌊d/2⌋ - 1)
    ========================================================================== -/

-- Leaf-counting instrumented alpha-beta returning `(value, evaluatedLeafCount)`.
mutual
  /-- Leaf-counting instrumented alpha-beta evaluator. -/
  def abCount (α β : Int) : GameTree → Int × Nat
    | .leaf v => (v, 1)
    | .maxNode c cs =>
      let (v, n) := abCount α β c
      abCountMaxList α β v n cs
    | .minNode c cs =>
      let (v, n) := abCount α β c
      abCountMinList α β v n cs

  /-- Tail loop for MAX-node leaf-count accumulation. -/
  def abCountMaxList (α β best : Int) (accN : Nat) : List GameTree → Int × Nat
    | [] => (best, accN)
    | c :: cs =>
      if β ≤ best then
        (best, accN)
      else
        let (v, n) := abCount (max α best) β c
        abCountMaxList α β (max best v) (accN + n) cs

  /-- Tail loop for MIN-node leaf-count accumulation. -/
  def abCountMinList (α β best : Int) (accN : Nat) : List GameTree → Int × Nat
    | [] => (best, accN)
    | c :: cs =>
      if best ≤ α then
        (best, accN)
      else
        let (v, n) := abCount α (min β best) c
        abCountMinList α β (min best v) (accN + n) cs
end

mutual
  private theorem abCount_props_tree : ∀ (t : GameTree) (α β : Int),
      (abCount α β t).1 = abVal α β t ∧
      1 ≤ (abCount α β t).2 ∧
      (abCount α β t).2 ≤ leafCount t
    | .leaf v, α, β => by simp [abCount, abVal, leafCount]
    | .maxNode c cs, α, β => by
      simp only [abCount, abVal, leafCount]
      have hc := abCount_props_tree c α β
      have hcs := abCount_props_list cs α β (abCount α β c).1 (abCount α β c).2
      refine ⟨by rw [hcs.1, hc.1], by omega, by omega⟩
    | .minNode c cs, α, β => by
      simp only [abCount, abVal, leafCount]
      have hc := abCount_props_tree c α β
      have hcs := abCount_props_list cs α β (abCount α β c).1 (abCount α β c).2
      refine ⟨by rw [hcs.2.2.2.1, hc.1], by omega, by omega⟩

  private theorem abCount_props_list :
      ∀ (cs : List GameTree) (α β best : Int) (accN : Nat),
        (abCountMaxList α β best accN cs).1 = abMaxList α β best cs ∧
        accN ≤ (abCountMaxList α β best accN cs).2 ∧
        (abCountMaxList α β best accN cs).2 ≤ accN + leafCountList cs ∧
        (abCountMinList α β best accN cs).1 = abMinList α β best cs ∧
        accN ≤ (abCountMinList α β best accN cs).2 ∧
        (abCountMinList α β best accN cs).2 ≤ accN + leafCountList cs
    | [], α, β, best, accN => by
      simp [abCountMaxList, abCountMinList, abMaxList, abMinList, leafCountList]
    | c :: cs, α, β, best, accN => by
      refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
      · simp only [abCountMaxList, abMaxList]
        by_cases hcut : β ≤ best
        · simp [hcut]
        · simp only [hcut, ↓reduceIte]
          have hc := abCount_props_tree c (max α best) β
          have hcs := abCount_props_list cs α β (max best (abCount (max α best) β c).1)
            (accN + (abCount (max α best) β c).2)
          rw [hcs.1, hc.1]
      · simp only [abCountMaxList]
        by_cases hcut : β ≤ best
        · simp [hcut]
        · simp only [hcut, ↓reduceIte]
          have hcs := abCount_props_list cs α β (max best (abCount (max α best) β c).1)
            (accN + (abCount (max α best) β c).2)
          omega
      · simp only [abCountMaxList, leafCountList]
        by_cases hcut : β ≤ best
        · simp only [hcut, ↓reduceIte]; omega
        · simp only [hcut, ↓reduceIte]
          have hc := abCount_props_tree c (max α best) β
          have hcs := abCount_props_list cs α β (max best (abCount (max α best) β c).1)
            (accN + (abCount (max α best) β c).2)
          omega
      · simp only [abCountMinList, abMinList]
        by_cases hcut : best ≤ α
        · simp [hcut]
        · simp only [hcut, ↓reduceIte]
          have hc := abCount_props_tree c α (min β best)
          have hcs := abCount_props_list cs α β (min best (abCount α (min β best) c).1)
            (accN + (abCount α (min β best) c).2)
          rw [hcs.2.2.2.1, hc.1]
      · simp only [abCountMinList]
        by_cases hcut : best ≤ α
        · simp [hcut]
        · simp only [hcut, ↓reduceIte]
          have hcs := abCount_props_list cs α β (min best (abCount α (min β best) c).1)
            (accN + (abCount α (min β best) c).2)
          omega
      · simp only [abCountMinList, leafCountList]
        by_cases hcut : best ≤ α
        · simp only [hcut, ↓reduceIte]; omega
        · simp only [hcut, ↓reduceIte]
          have hc := abCount_props_tree c α (min β best)
          have hcs := abCount_props_list cs α β (min best (abCount α (min β best) c).1)
            (accN + (abCount α (min β best) c).2)
          omega
end

/-- Theorem 16 (Instrumentation Faithfulness & Universal Leaf-Evaluation Bound):
    `abCount` preserves the exact value of `abVal` and always evaluates between `1` and `leafCount t` leaves. -/
theorem abCount_val_and_bounds (t : GameTree) (α β : Int) :
    (abCount α β t).1 = abVal α β t ∧
    1 ≤ (abCount α β t).2 ∧
    (abCount α β t).2 ≤ leafCount t :=
  abCount_props_tree t α β

/-- Canonical 36-leaf Wikipedia alpha-beta example tree (Escardó & Oliva Fig. 1). -/
def wikiB00 : GameTree :=
  .maxNode (.minNode (.leaf 5) [.leaf 6, .leaf 6]) [.minNode (.leaf 7) [.leaf 4, .leaf 5]]
def wikiB01 : GameTree :=
  .maxNode (.minNode (.leaf 3) [.leaf 3, .leaf 3]) [.minNode (.leaf 3) [.leaf 3, .leaf 3]]
def wikiB10 : GameTree :=
  .maxNode (.minNode (.leaf 6) [.leaf 6, .leaf 6]) [.minNode (.leaf 6) [.leaf 9, .leaf 9]]
def wikiB11 : GameTree :=
  .maxNode (.minNode (.leaf 7) [.leaf 7, .leaf 7]) [.minNode (.leaf 7) [.leaf 7, .leaf 7]]
def wikiB20 : GameTree :=
  .maxNode (.minNode (.leaf 5) [.leaf 5, .leaf 5]) [.minNode (.leaf 5) [.leaf 5, .leaf 5]]
def wikiB21 : GameTree :=
  .maxNode (.minNode (.leaf 9) [.leaf 9, .leaf 9]) [.minNode (.leaf 9) [.leaf 9, .leaf 9]]

def wikiBr0 : GameTree := .minNode wikiB00 [wikiB01]
def wikiBr1 : GameTree := .minNode wikiB10 [wikiB11]
def wikiBr2 : GameTree := .minNode wikiB20 [wikiB21]

def wikiTree : GameTree :=
  .maxNode wikiBr0 [wikiBr1, wikiBr2]

/-- Theorem 17 (Kernel-Certified 36-Leaf Wikipedia Tree: Value, 18-Leaf Count, CPS, & Ply-by-Ply Optimality):
    Inside the Lean 4 kernel, `wikiTree` has 36 total leaves, exact minimax 6, exact alpha-beta
    pruned evaluation `(6, 18)` (2x reduction), exact CPS evaluation 6, and ply-by-ply optimal
    path `[1, 0, 0, 0]` verified against `IsOptimalPlay`. -/
theorem wikipedia_36_leaf_kernel_certificate :
    leafCount wikiTree = 36 ∧
    minimax wikiTree = 6 ∧
    abCount (-1000) 1000 wikiTree = (6, 18) ∧
    abCPS wikiTree (-1000, 1000) id = 6 ∧
    abPlay (-1000) 1000 wikiTree = (6, [1, 0, 0, 0]) ∧
    IsOptimalPlay wikiTree [1, 0, 0, 0] := by
  have hlc : leafCount wikiTree = 36 := by decide
  have hmm : minimax wikiTree = 6 := by decide
  have hc0 : abCount (-1000) 1000 wikiBr0 = (3, 9) := by decide
  have hc1 : abCount 3 1000 wikiBr1 = (6, 7) := by decide
  have hc2 : abCount 6 1000 wikiBr2 = (5, 2) := by decide
  have hcnt : abCount (-1000) 1000 wikiTree = (6, 18) := by
    change abCountMaxList (-1000) 1000 (abCount (-1000) 1000 wikiBr0).1
      (abCount (-1000) 1000 wikiBr0).2 [wikiBr1, wikiBr2] = (6, 18)
    rw [hc0]
    have hstep1 : max (-1000 : Int) 3 = 3 := by omega
    simp only [abCountMaxList, hstep1]
    have hnot1 : ¬ ((1000 : Int) ≤ 3) := by omega
    simp only [hnot1, ↓reduceIte, hc1]
    have hmax1 : max (3 : Int) 6 = 6 := by omega
    have hstep2 : max (-1000 : Int) 6 = 6 := by omega
    have hnot2 : ¬ ((1000 : Int) ≤ 6) := by omega
    simp only [hmax1, hnot2, ↓reduceIte, hstep2, hc2]
    decide
  have hab : abVal (-1000) 1000 wikiTree = 6 := by
    have h1 := (abCount_val_and_bounds wikiTree (-1000) 1000).1
    rw [hcnt] at h1
    exact h1.symm
  have hp0 : abPlay (-1000) 1000 wikiBr0 = (3, [1, 0, 0]) := by decide
  have hp1 : abPlay 3 1000 wikiBr1 = (6, [0, 0, 0]) := by decide
  have hp2 : abPlay 6 1000 wikiBr2 = (5, [0, 0, 0]) := by decide
  have hplay : abPlay (-1000) 1000 wikiTree = (6, [1, 0, 0, 0]) := by
    change abPlayMaxList (-1000) 1000 (abPlay (-1000) 1000 wikiBr0).1
      (0 :: (abPlay (-1000) 1000 wikiBr0).2) 1 [wikiBr1, wikiBr2] = (6, [1, 0, 0, 0])
    rw [hp0]
    have hstep1 : max (-1000 : Int) 3 = 3 := by omega
    have hnot1 : ¬ ((1000 : Int) ≤ 3) := by omega
    simp only [abPlayMaxList, hnot1, ↓reduceIte, hstep1, hp1]
    have himp1 : (3 : Int) < 6 := by omega
    have hnot2 : ¬ ((1000 : Int) ≤ 6) := by omega
    have hstep2 : max (-1000 : Int) 6 = 6 := by omega
    simp only [himp1, hnot2, ↓reduceIte, hstep2, hp2]
    decide
  have hcps : abCPS wikiTree (-1000, 1000) id = 6 :=
    Eq.trans (abCPS_eq_abVal wikiTree (-1000) 1000 id) (congrArg id hab)
  refine ⟨hlc, hmm, hcnt, hcps, hplay, ?_⟩
  have h := (abPlay_sound_and_optimal wikiTree (-1000) 1000 (by omega)).2
    (by rw [hab]; omega) (by rw [hab]; omega)
  have hp_snd : (abPlay (-1000) 1000 wikiTree).2 = [1, 0, 0, 0] := congrArg Prod.snd hplay
  rw [← hp_snd]
  exact h.1

/-! --- Knuth-Moore 1975 Best-Case Critical Game Tree Family (b = k + 1, depth d) --- -/

-- Uniform (k+1)-ary critical game tree family of Knuth & Moore (1975).
mutual
  /-- Type-1 (PV) critical tree with exact minimax 0. -/
  def pvTree (k : Nat) : Nat → Bool → GameTree
    | 0, _ => .leaf 0
    | d + 1, true => .maxNode (pvTree k d false) (List.replicate k (cutTree k d false))
    | d + 1, false => .minNode (pvTree k d true) (List.replicate k (cutTree k d true))

  /-- Type-2 (CUT) critical tree failing immediately on its first child. -/
  def cutTree (k : Nat) : Nat → Bool → GameTree
    | 0, true => .leaf 1
    | 0, false => .leaf (-1)
    | d + 1, true => .maxNode (allTree k d false) (List.replicate k (allTree k d false))
    | d + 1, false => .minNode (allTree k d true) (List.replicate k (allTree k d true))

  /-- Type-3 (ALL) critical tree visiting all `k + 1` children without cutoff. -/
  def allTree (k : Nat) : Nat → Bool → GameTree
    | 0, true => .leaf (-1)
    | 0, false => .leaf 1
    | d + 1, true => .maxNode (cutTree k d false) (List.replicate k (cutTree k d false))
    | d + 1, false => .minNode (cutTree k d true) (List.replicate k (cutTree k d true))
end

private theorem leafCountList_replicate (n : Nat) (t : GameTree) :
    leafCountList (List.replicate n t) = n * leafCount t := by
  induction n with
  | zero => simp [leafCountList]
  | succ n ih =>
    simp only [List.replicate_succ, leafCountList, ih]
    rw [Nat.succ_mul]
    omega

private theorem critical_leafCount_aux (k d : Nat) :
    (∀ b : Bool, leafCount (pvTree k d b) = (k + 1) ^ d) ∧
    (∀ b : Bool, leafCount (cutTree k d b) = (k + 1) ^ d) ∧
    (∀ b : Bool, leafCount (allTree k d b) = (k + 1) ^ d) := by
  induction d with
  | zero =>
    refine ⟨?_, ?_, ?_⟩ <;> (intro b; cases b <;> rfl)
  | succ d ih =>
    rcases ih with ⟨hpv, hcut, hall⟩
    refine ⟨?_, ?_, ?_⟩
    · intro b; cases b
      · simp only [pvTree, leafCount, leafCountList_replicate, hpv true, hcut true, Nat.pow_succ]
        rw [Nat.mul_comm ((k + 1) ^ d) (k + 1), Nat.succ_mul]; omega
      · simp only [pvTree, leafCount, leafCountList_replicate, hpv false, hcut false, Nat.pow_succ]
        rw [Nat.mul_comm ((k + 1) ^ d) (k + 1), Nat.succ_mul]; omega
    · intro b; cases b
      · simp only [cutTree, leafCount, leafCountList_replicate, hall true, Nat.pow_succ]
        rw [Nat.mul_comm ((k + 1) ^ d) (k + 1), Nat.succ_mul]; omega
      · simp only [cutTree, leafCount, leafCountList_replicate, hall false, Nat.pow_succ]
        rw [Nat.mul_comm ((k + 1) ^ d) (k + 1), Nat.succ_mul]; omega
    · intro b; cases b
      · simp only [allTree, leafCount, leafCountList_replicate, hcut true, Nat.pow_succ]
        rw [Nat.mul_comm ((k + 1) ^ d) (k + 1), Nat.succ_mul]; omega
      · simp only [allTree, leafCount, leafCountList_replicate, hcut false, Nat.pow_succ]
        rw [Nat.mul_comm ((k + 1) ^ d) (k + 1), Nat.succ_mul]; omega

private theorem abCountMaxList_replicate_const
    (n : Nat) (t : GameTree) (α β best v : Int) (accN cnt : Nat)
    (hbest_lt : best < β)
    (ht : abCount (max α best) β t = (v, cnt))
    (hv_le : v ≤ best) :
    abCountMaxList α β best accN (List.replicate n t) = (best, accN + n * cnt) := by
  induction n generalizing accN with
  | zero => simp [abCountMaxList]
  | succ n ih =>
    simp only [List.replicate_succ, abCountMaxList]
    have hnot : ¬ (β ≤ best) := by omega
    simp only [hnot, ↓reduceIte, ht]
    have hmax : max best v = best := by omega
    rw [hmax, ih (accN + cnt)]
    congr 1
    rw [Nat.succ_mul]
    omega

private theorem abCountMinList_replicate_const
    (n : Nat) (t : GameTree) (α β best v : Int) (accN cnt : Nat)
    (hbest_gt : α < best)
    (ht : abCount α (min β best) t = (v, cnt))
    (hv_ge : best ≤ v) :
    abCountMinList α β best accN (List.replicate n t) = (best, accN + n * cnt) := by
  induction n generalizing accN with
  | zero => simp [abCountMinList]
  | succ n ih =>
    simp only [List.replicate_succ, abCountMinList]
    have hnot : ¬ (best ≤ α) := by omega
    simp only [hnot, ↓reduceIte, ht]
    have hmin : min best v = best := by omega
    rw [hmin, ih (accN + cnt)]
    congr 1
    rw [Nat.succ_mul]
    omega

private theorem abCountMaxList_cutoff_immediate
    (n : Nat) (t : GameTree) (α β best : Int) (accN : Nat) (hcut : β ≤ best) :
    abCountMaxList α β best accN (List.replicate n t) = (best, accN) := by
  cases n with
  | zero => rfl
  | succ n => simp [List.replicate_succ, abCountMaxList, hcut]

private theorem abCountMinList_cutoff_immediate
    (n : Nat) (t : GameTree) (α β best : Int) (accN : Nat) (hcut : best ≤ α) :
    abCountMinList α β best accN (List.replicate n t) = (best, accN) := by
  cases n with
  | zero => rfl
  | succ n => simp [List.replicate_succ, abCountMinList, hcut]

private theorem critical_abCount_aux (k d : Nat) :
    (∀ (α β : Int), α < 0 → 0 < β →
      abCount α β (pvTree k d true) = (0, (k + 1) ^ ((d + 1) / 2) + (k + 1) ^ (d / 2) - 1) ∧
      abCount α β (pvTree k d false) = (0, (k + 1) ^ ((d + 1) / 2) + (k + 1) ^ (d / 2) - 1)) ∧
    (∀ (α β : Int), α < 0 → 0 ≤ β → β ≤ 1 →
      abCount α β (cutTree k d true) = (1, (k + 1) ^ (d / 2))) ∧
    (∀ (α β : Int), -1 ≤ α → α ≤ 0 → 0 < β →
      abCount α β (cutTree k d false) = (-1, (k + 1) ^ (d / 2))) ∧
    (∀ (α β : Int), -1 ≤ α → α ≤ 0 → 0 < β →
      abCount α β (allTree k d true) = (-1, (k + 1) ^ ((d + 1) / 2))) ∧
    (∀ (α β : Int), α < 0 → 0 ≤ β → β ≤ 1 →
      abCount α β (allTree k d false) = (1, (k + 1) ^ ((d + 1) / 2))) := by
  induction d with
  | zero =>
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro α β _ _; simp [pvTree, abCount]
    · intro α β _ _ _; simp [cutTree, abCount]
    · intro α β _ _ _; simp [cutTree, abCount]
    · intro α β _ _ _; simp [allTree, abCount]
    · intro α β _ _ _; simp [allTree, abCount]
  | succ d ih =>
    rcases ih with ⟨hpv, hcutT, hcutF, hallT, hallF⟩
    have hpow_pos : ∀ m : Nat, 1 ≤ (k + 1) ^ m := fun m => Nat.one_le_pow m (k + 1) (by omega)
    have hdiv_step : (d + 1 + 1) / 2 = d / 2 + 1 := by omega
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro α β hα hβ
      constructor
      · simp only [pvTree, abCount]
        rw [(hpv α β hα hβ).2]
        have hmx : max α 0 = 0 := by omega
        have hrep := abCountMaxList_replicate_const k (cutTree k d false) α β 0 (-1)
          ((k + 1) ^ ((d + 1) / 2) + (k + 1) ^ (d / 2) - 1) ((k + 1) ^ (d / 2))
          hβ (by rw [hmx]; exact hcutF 0 β (by omega) (by omega) hβ) (by omega)
        rw [hrep]
        congr 1
        rw [hdiv_step, Nat.pow_succ]
        have hp1 := hpow_pos ((d + 1) / 2)
        have hp2 := hpow_pos (d / 2)
        rw [Nat.mul_comm ((k + 1) ^ (d / 2)) (k + 1), Nat.succ_mul]
        omega
      · simp only [pvTree, abCount]
        rw [(hpv α β hα hβ).1]
        have hmn : min β 0 = 0 := by omega
        have hrep := abCountMinList_replicate_const k (cutTree k d true) α β 0 1
          ((k + 1) ^ ((d + 1) / 2) + (k + 1) ^ (d / 2) - 1) ((k + 1) ^ (d / 2))
          hα (by rw [hmn]; exact hcutT α 0 hα (by omega) (by omega)) (by omega)
        rw [hrep]
        congr 1
        rw [hdiv_step, Nat.pow_succ]
        have hp1 := hpow_pos ((d + 1) / 2)
        have hp2 := hpow_pos (d / 2)
        rw [Nat.mul_comm ((k + 1) ^ (d / 2)) (k + 1), Nat.succ_mul]
        omega
    · intro α β hα hβ0 hβ1
      simp only [cutTree, abCount]
      rw [hallF α β hα hβ0 hβ1]
      exact abCountMaxList_cutoff_immediate k (allTree k d false) α β 1
        ((k + 1) ^ ((d + 1) / 2)) hβ1
    · intro α β hα1 hα0 hβ
      simp only [cutTree, abCount]
      rw [hallT α β hα1 hα0 hβ]
      exact abCountMinList_cutoff_immediate k (allTree k d true) α β (-1)
        ((k + 1) ^ ((d + 1) / 2)) hα1
    · intro α β hα1 hα0 hβ
      simp only [allTree, abCount]
      rw [hcutF α β hα1 hα0 hβ]
      have hmx : max α (-1) = α := by omega
      have hrep := abCountMaxList_replicate_const k (cutTree k d false) α β (-1) (-1)
        ((k + 1) ^ (d / 2)) ((k + 1) ^ (d / 2))
        (by omega) (by rw [hmx]; exact hcutF α β hα1 hα0 hβ) (by omega)
      rw [hrep]
      congr 1
      rw [hdiv_step, Nat.pow_succ, Nat.mul_comm ((k + 1) ^ (d / 2)) (k + 1), Nat.succ_mul]
      omega
    · intro α β hα hβ0 hβ1
      simp only [allTree, abCount]
      rw [hcutT α β hα hβ0 hβ1]
      have hmn : min β 1 = β := by omega
      have hrep := abCountMinList_replicate_const k (cutTree k d true) α β 1 1
        ((k + 1) ^ (d / 2)) ((k + 1) ^ (d / 2))
        (by omega) (by rw [hmn]; exact hcutT α β hα hβ0 hβ1) (by omega)
      rw [hrep]
      congr 1
      rw [hdiv_step, Nat.pow_succ, Nat.mul_comm ((k + 1) ^ (d / 2)) (k + 1), Nat.succ_mul]
      omega

/-- Theorem 18 (Knuth-Moore 1975 Exact Best-Case Critical-Tree Complexity):
    For EVERY branching factor `b = k + 1 ≥ 1`, EVERY depth `d : Nat`, and EVERY window `α < 0 < β`,
    the uniform critical game tree `pvTree k d true` has `(k + 1)^d` total leaves, exact minimax `0`,
    and alpha-beta evaluates EXACTLY `(k + 1)^⌈d/2⌉ + (k + 1)^⌊d/2⌋ - 1` leaves. -/
theorem knuth_moore_critical_tree_exact_complexity (k d : Nat) (α β : Int)
    (hα : α < 0) (hβ : 0 < β) :
    leafCount (pvTree k d true) = (k + 1) ^ d ∧
    abCount α β (pvTree k d true) = (0, (k + 1) ^ ((d + 1) / 2) + (k + 1) ^ (d / 2) - 1) ∧
    minimax (pvTree k d true) = 0 := by
  have hlc := (critical_leafCount_aux k d).1 true
  have hab := ((critical_abCount_aux k d).1 α β hα hβ).1
  have hval : abVal α β (pvTree k d true) = 0 := by
    have h1 := (abCount_val_and_bounds (pvTree k d true) α β).1
    rw [hab] at h1
    exact h1.symm
  have hfs := knuth_moore_fail_soft_soundness (pvTree k d true) α β (by omega)
  have hmm : minimax (pvTree k d true) = 0 := by
    have heq := hfs.2.1 ⟨by omega, by omega⟩
    omega
  exact ⟨hlc, hab, hmm⟩

/-! --- Worst-Case Adversarially Ordered Uniform Tree Family (0 Pruned Leaves) --- -/

/-- Build `m` consecutive disjoint-interval subtrees using builder `mk : Int → GameTree`
    of block width `span`, either ascending (`asc = true`) or descending (`asc = false`). -/
def buildBlocks (mk : Int → GameTree) (span : Int) (asc : Bool) : Nat → Int → List GameTree
  | 0, _ => []
  | m + 1, lo =>
    if asc then
      mk lo :: buildBlocks mk span true m (lo + span)
    else
      mk (lo + (m : Int) * span) :: buildBlocks mk span false m lo

/-- Adversarially ordered uniform `(k+1)`-ary game tree of depth `d` with all leaf payoffs
    strictly in `[lo, lo + (k+1)^d)`. -/
def worstTree (k : Nat) : Nat → Bool → Int → GameTree
  | 0, _, lo => .leaf lo
  | d + 1, true, lo =>
    let span : Int := ((k + 1) ^ d : Nat)
    .maxNode (worstTree k d false lo) (buildBlocks (worstTree k d false) span true k (lo + span))
  | d + 1, false, lo =>
    let span : Int := ((k + 1) ^ d : Nat)
    .minNode (worstTree k d true (lo + (k : Int) * span)) (buildBlocks (worstTree k d true) span false k lo)

private theorem worstTree_exact_aux (k d : Nat) :
    ∀ (isMax : Bool) (lo : Int),
      leafCount (worstTree k d isMax lo) = (k + 1) ^ d ∧
      ∀ (α β : Int), α < lo → lo + ((k + 1) ^ d : Nat) ≤ β →
        (abCount α β (worstTree k d isMax lo)).2 = (k + 1) ^ d ∧
        lo ≤ (abCount α β (worstTree k d isMax lo)).1 ∧
        (abCount α β (worstTree k d isMax lo)).1 < lo + ((k + 1) ^ d : Nat) := by
  induction d with
  | zero =>
    intro isMax lo
    refine ⟨rfl, ?_⟩
    intro α β _ _
    simp only [worstTree, abCount, Nat.pow_zero, Int.natCast_one]
    exact ⟨trivial, Int.le_refl lo, by omega⟩
  | succ d ih =>
    have hspan_pos : (0 : Int) < (((k + 1) ^ d : Nat) : Int) := by
      have hp : 1 ≤ (k + 1) ^ d := Nat.one_le_pow d (k + 1) (by omega)
      omega
    have hblk_max : ∀ (m : Nat) (base : Int),
        leafCountList (buildBlocks (worstTree k d false) (((k + 1) ^ d : Nat) : Int) true m base) = m * (k + 1) ^ d ∧
        ∀ (α β best : Int) (accN : Nat),
          α < base → best < base → base + (m : Int) * (((k + 1) ^ d : Nat) : Int) ≤ β →
          (abCountMaxList α β best accN (buildBlocks (worstTree k d false) (((k + 1) ^ d : Nat) : Int) true m base)).2 =
            accN + m * (k + 1) ^ d ∧
          (m = 0 → (abCountMaxList α β best accN (buildBlocks (worstTree k d false) (((k + 1) ^ d : Nat) : Int) true m base)).1 = best) ∧
          (0 < m → base ≤ (abCountMaxList α β best accN (buildBlocks (worstTree k d false) (((k + 1) ^ d : Nat) : Int) true m base)).1) ∧
          (abCountMaxList α β best accN (buildBlocks (worstTree k d false) (((k + 1) ^ d : Nat) : Int) true m base)).1 <
            base + (m : Int) * (((k + 1) ^ d : Nat) : Int) := by
      intro m
      induction m with
      | zero =>
        intro base
        refine ⟨by simp [buildBlocks, leafCountList], ?_⟩
        intro α β best accN _ hbest _
        simp [buildBlocks, abCountMaxList]
        omega
      | succ m ihm =>
        intro base
        have hc := ih false base
        have htail := ihm (base + (((k + 1) ^ d : Nat) : Int))
        have hcast : ((m + 1 : Nat) : Int) * (((k + 1) ^ d : Nat) : Int) =
            (((k + 1) ^ d : Nat) : Int) + (m : Int) * (((k + 1) ^ d : Nat) : Int) := by
          have : ((m + 1 : Nat) : Int) = (m : Int) + 1 := by omega
          rw [this, Int.add_mul, Int.one_mul, Int.add_comm]
        have hmul_nn : (0 : Int) ≤ (m : Int) * (((k + 1) ^ d : Nat) : Int) :=
          Int.mul_nonneg (Int.natCast_nonneg m) (by omega)
        refine ⟨?_, ?_⟩
        · simp only [buildBlocks, ↓reduceIte, leafCountList]
          rw [hc.1, htail.1, Nat.succ_mul]; omega
        · intro α β best accN hα hbest hβ
          simp only [buildBlocks, ↓reduceIte, abCountMaxList]
          have hnot : ¬ (β ≤ best) := by omega
          simp only [hnot, ↓reduceIte]
          have hcab := hc.2 (max α best) β (by omega) (by omega)
          have htail_ab := htail.2 α β
            (max best (abCount (max α best) β (worstTree k d false base)).1)
            (accN + (abCount (max α best) β (worstTree k d false base)).2)
            (by omega) (by omega) (by omega)
          refine ⟨?_, fun h => by omega, ?_, ?_⟩
          · rw [htail_ab.1, hcab.1, Nat.succ_mul]; omega
          · intro _
            cases m with
            | zero =>
              have h0 := htail_ab.2.1 rfl
              rw [h0]; omega
            | succ m' =>
              have hpos := htail_ab.2.2.1 (by omega)
              omega
          · have hlt := htail_ab.2.2.2; omega
    have hblk_min : ∀ (m : Nat) (base : Int),
        leafCountList (buildBlocks (worstTree k d true) (((k + 1) ^ d : Nat) : Int) false m base) = m * (k + 1) ^ d ∧
        ∀ (α β best : Int) (accN : Nat),
          α < base → base + (m : Int) * (((k + 1) ^ d : Nat) : Int) ≤ best →
          base + (m : Int) * (((k + 1) ^ d : Nat) : Int) ≤ β →
          (abCountMinList α β best accN (buildBlocks (worstTree k d true) (((k + 1) ^ d : Nat) : Int) false m base)).2 =
            accN + m * (k + 1) ^ d ∧
          base ≤ (abCountMinList α β best accN (buildBlocks (worstTree k d true) (((k + 1) ^ d : Nat) : Int) false m base)).1 ∧
          (m = 0 → (abCountMinList α β best accN (buildBlocks (worstTree k d true) (((k + 1) ^ d : Nat) : Int) false m base)).1 = best) ∧
          (0 < m → (abCountMinList α β best accN (buildBlocks (worstTree k d true) (((k + 1) ^ d : Nat) : Int) false m base)).1 <
            base + (m : Int) * (((k + 1) ^ d : Nat) : Int)) := by
      intro m
      induction m with
      | zero =>
        intro base
        refine ⟨by simp [buildBlocks, leafCountList], ?_⟩
        intro α β best accN _ hbest _
        simp [buildBlocks, abCountMinList]
        omega
      | succ m ihm =>
        intro base
        have hcast : ((m + 1 : Nat) : Int) * (((k + 1) ^ d : Nat) : Int) =
            (m : Int) * (((k + 1) ^ d : Nat) : Int) + (((k + 1) ^ d : Nat) : Int) := by
          have : ((m + 1 : Nat) : Int) = (m : Int) + 1 := by omega
          rw [this, Int.add_mul, Int.one_mul]
        have hmul_nn : (0 : Int) ≤ (m : Int) * (((k + 1) ^ d : Nat) : Int) :=
          Int.mul_nonneg (Int.natCast_nonneg m) (by omega)
        have hc := ih true (base + (m : Int) * (((k + 1) ^ d : Nat) : Int))
        have htail := ihm base
        refine ⟨?_, ?_⟩
        · simp only [buildBlocks, Bool.false_eq_true, ↓reduceIte, leafCountList]
          rw [hc.1, htail.1, Nat.succ_mul]; omega
        · intro α β best accN hα hbest hβ
          simp only [buildBlocks, Bool.false_eq_true, ↓reduceIte, abCountMinList]
          have hnot : ¬ (best ≤ α) := by omega
          simp only [hnot, ↓reduceIte]
          have hcab := hc.2 α (min β best) (by omega) (by omega)
          have htail_ab := htail.2 α β
            (min best (abCount α (min β best) (worstTree k d true (base + (m : Int) * (((k + 1) ^ d : Nat) : Int)))).1)
            (accN + (abCount α (min β best) (worstTree k d true (base + (m : Int) * (((k + 1) ^ d : Nat) : Int)))).2)
            hα (by omega) (by omega)
          refine ⟨?_, htail_ab.2.1, fun h => by omega, ?_⟩
          · rw [htail_ab.1, hcab.1, Nat.succ_mul]; omega
          · intro _
            cases m with
            | zero =>
              have h0 := htail_ab.2.2.1 rfl
              rw [h0]; omega
            | succ m' =>
              have hlt := htail_ab.2.2.2 (by omega)
              omega
    have hpow_nat : (k + 1) ^ (d + 1) = (k + 1) * (k + 1) ^ d := by
      rw [Nat.pow_succ, Nat.mul_comm]
    have hpow_int : (((k + 1) ^ (d + 1) : Nat) : Int) =
        (((k + 1) ^ d : Nat) : Int) + (k : Int) * (((k + 1) ^ d : Nat) : Int) := by
      rw [hpow_nat]
      have hnat : ((k + 1) * (k + 1) ^ d : Nat) = (k + 1) ^ d + k * (k + 1) ^ d := by
        rw [Nat.succ_mul]; omega
      rw [hnat, Int.natCast_add, Int.natCast_mul]
    have hk_nn : (0 : Int) ≤ (k : Int) * (((k + 1) ^ d : Nat) : Int) :=
      Int.mul_nonneg (Int.natCast_nonneg k) (by omega)
    intro isMax lo
    cases isMax with
    | true =>
      have hc0 := ih false lo
      have hrest := hblk_max k (lo + (((k + 1) ^ d : Nat) : Int))
      refine ⟨?_, ?_⟩
      · simp only [worstTree, leafCount]
        rw [hc0.1, hrest.1, hpow_nat, Nat.succ_mul]; omega
      · intro α β hα hβ
        simp only [worstTree, abCount]
        have hc0ab := hc0.2 α β hα (by omega)
        have hrestab := hrest.2 α β (abCount α β (worstTree k d false lo)).1
          (abCount α β (worstTree k d false lo)).2 (by omega) (by omega) (by omega)
        refine ⟨?_, ?_, ?_⟩
        · rw [hrestab.1, hc0ab.1, hpow_nat, Nat.succ_mul]; omega
        · cases k with
          | zero =>
            have h0 := hrestab.2.1 rfl
            rw [h0]; omega
          | succ k' =>
            have hpos := hrestab.2.2.1 (by omega)
            omega
        · have hlt := hrestab.2.2.2; omega
    | false =>
      have hc0 := ih true (lo + (k : Int) * (((k + 1) ^ d : Nat) : Int))
      have hrest := hblk_min k lo
      refine ⟨?_, ?_⟩
      · simp only [worstTree, leafCount]
        rw [hc0.1, hrest.1, hpow_nat, Nat.succ_mul]; omega
      · intro α β hα hβ
        simp only [worstTree, abCount]
        have hc0ab := hc0.2 α β (by omega) (by omega)
        have hrestab := hrest.2 α β
          (abCount α β (worstTree k d true (lo + (k : Int) * (((k + 1) ^ d : Nat) : Int)))).1
          (abCount α β (worstTree k d true (lo + (k : Int) * (((k + 1) ^ d : Nat) : Int)))).2
          hα (by omega) (by omega)
        refine ⟨?_, hrestab.2.1, ?_⟩
        · rw [hrestab.1, hc0ab.1, hpow_nat, Nat.succ_mul]; omega
        · cases k with
          | zero =>
            have h0 := hrestab.2.2.1 rfl
            rw [h0]; omega
          | succ k' =>
            have hlt := hrestab.2.2.2 (by omega)
            omega

/-- Theorem 19 (Worst-Case Adversarial Optimality Witness — Zero Pruning Savings):
    For EVERY branching factor `b = k + 1 ≥ 1`, EVERY depth `d : Nat`, and EVERY enclosing
    window `α < lo` and `lo + (k+1)^d ≤ β`, alpha-beta visits ALL `(k + 1)^d` leaves of
    `worstTree k d isMax lo`. -/
theorem worst_case_adversarial_tree_exact_complexity (k d : Nat) (isMax : Bool) (lo α β : Int)
    (hα : α < lo) (hβ : lo + ((k + 1) ^ d : Nat) ≤ β) :
    leafCount (worstTree k d isMax lo) = (k + 1) ^ d ∧
    (abCount α β (worstTree k d isMax lo)).2 = (k + 1) ^ d := by
  have h := worstTree_exact_aux k d isMax lo
  exact ⟨h.1, (h.2 α β hα hβ).1⟩

/-- Theorem 20 (Quadratic Best-vs-Worst-Case Separation at Even Depth `2m`):
    For EVERY branching factor `b = k + 1 ≥ 2` and half-depth `m ≥ 1`, the best-ordered
    critical tree visits `2 b^m - 1` leaves while the adversarially ordered tree of identical
    shape visits `b^(2m) = (b^m)^2` leaves, proving strict exponential gap `(2 b^m - 1) < b^(2m)`. -/
theorem quadratic_best_vs_worst_separation (k m : Nat) (hk : 1 ≤ k) (hm : 1 ≤ m) :
    (abCount (-10) 10 (pvTree k (2 * m) true)).2 = 2 * (k + 1) ^ m - 1 ∧
    (abCount (-10) (((k + 1) ^ (2 * m) : Nat) + 10) (worstTree k (2 * m) true 0)).2 = (k + 1) ^ (2 * m) ∧
    (abCount (-10) 10 (pvTree k (2 * m) true)).2 <
      (abCount (-10) (((k + 1) ^ (2 * m) : Nat) + 10) (worstTree k (2 * m) true 0)).2 := by
  have hbest := (knuth_moore_critical_tree_exact_complexity k (2 * m) (-10) 10 (by omega) (by omega)).2.1
  have hworst := (worst_case_adversarial_tree_exact_complexity k (2 * m) true 0 (-10)
    (((k + 1) ^ (2 * m) : Nat) + 10) (by omega) (by omega)).2
  have hdiv1 : (2 * m + 1) / 2 = m := by omega
  have hdiv2 : (2 * m) / 2 = m := by omega
  have hb_eq : (abCount (-10) 10 (pvTree k (2 * m) true)).2 = 2 * (k + 1) ^ m - 1 := by
    rw [hbest, hdiv1, hdiv2]; omega
  refine ⟨hb_eq, hworst, ?_⟩
  rw [hb_eq, hworst]
  have hpow2 : (k + 1) ^ (2 * m) = (k + 1) ^ m * (k + 1) ^ m := by
    rw [← Nat.pow_add]
    congr 1; omega
  have hge2 : 2 ≤ (k + 1) ^ m := by
    have h1 : 2 ≤ k + 1 := by omega
    have h2 : (k + 1) ^ 1 ≤ (k + 1) ^ m := Nat.pow_le_pow_right (by omega) hm
    simp only [Nat.pow_one] at h2
    omega
  rw [hpow2]
  have hsq : 2 * (k + 1) ^ m ≤ (k + 1) ^ m * (k + 1) ^ m := Nat.mul_le_mul_right ((k + 1) ^ m) hge2
  omega

end AlphaBetaContV2
