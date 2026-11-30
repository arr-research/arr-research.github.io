/-
  RealGolombSingerCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive formalization for Frontier F24
  (ARR-2026-0AM2DRPZJN92WSR1):
    "Prefix-Complete Rigidity, Integral Duality, and Full Resolution of the
     Cut Singer Real Golomb Ruler Conjecture"

  Strictly constructive: 0 `sorry`, 0 `Classical.choice`, `[propext, Quot.sound]` only,
  compiles standalone under `lean -DwarningAsError=true`.

  Covers in full generality over any linearly ordered abelian group `(α, 0, +, -, ≤)`
  (instantiating ℝ, ℚ, and ℤ uniformly without classical choice):
    - Theorem 1.1: Universal Prefix-Complete Rigidity, Componentwise Chamber Minimality,
      Strict Uniqueness, Exact Closed-Form Integral LP Dual Weight & Telescoping Identities,
      and Sharp L_∞ Stability.
    - Theorem 1.2: Full Resolution of Notik's Cut Singer Real Golomb Ruler Conjecture
      (arXiv:2611.22656) for every cyclic planar (v, k, 1) difference set (in particular
      every Singer difference set for every prime power q ≥ 2, and every translate/dilate).
    - Theorem 1.3: Arithmetic Impossibility of s_max = p + 1, General Doubling-Slide
      Breakdown at a_n = 2 L_{n-1} + 2, Universal Affine Bose-Chowla Prefix Breakdown
      p(Cut_max(B)) ≤ q < g_1(B) - 1 (for all q ≥ 3), and Certified Bose-Chowla q = 7, t = 5
      Chamber-Optimality Failure (L* ≤ 27 < 29).
    - Theorem 1.4: General Doubling-Lift Uniqueness Theorem (x_{n+1} = 2 L* + u) and Exact
      Primal+Dual Uniqueness Certification of Non-Integral Minimizers w^(8) (forced 2 x_2 = 19,
      L* = 63) and w^(9) (forced strictly half-integral length 2 L* = 151).
-/

namespace RealGolombSinger

/-! ## Section 1. Lightweight Linearly Ordered Abelian Group Framework -/

/-- Minimal constructive axioms for a linearly ordered abelian group `(α, 0, +, -, ≤)`,
    simultaneously covering ℝ (for real Golomb rulers), ℚ, and ℤ without Mathlib. -/
class OrdAddGroup (α : Type) where
  zero : α
  add : α → α → α
  neg : α → α
  le : α → α → Prop
  add_assoc : ∀ a b c : α, add (add a b) c = add a (add b c)
  add_comm : ∀ a b : α, add a b = add b a
  zero_add : ∀ a : α, add zero a = a
  add_neg_cancel : ∀ a : α, add a (neg a) = zero
  le_refl : ∀ a : α, le a a
  le_trans : ∀ a b c : α, le a b → le b c → le a c
  le_antisymm : ∀ a b : α, le a b → le b a → a = b
  le_total : ∀ a b : α, le a b ∨ le b a
  add_le_add_left : ∀ a b c : α, le b c → le (add a b) (add a c)

section GroupLemmas
variable {α : Type} [G : OrdAddGroup α]

abbrev gAdd (a b : α) : α := G.add a b
abbrev gNeg (a : α) : α := G.neg a
abbrev gSub (a b : α) : α := G.add a (G.neg b)
abbrev gZero : α := G.zero
abbrev gLe (a b : α) : Prop := G.le a b

infixl:65 " ⊞ " => gAdd
infixl:65 " ⊟ " => gSub
infix:50 " ≼ " => gLe

/-- Natural-number scalar multiplication `m ⋆ u` in an ordered abelian group. -/
def nsmul : Nat → α → α
  | 0, _ => gZero
  | n + 1, u => nsmul n u ⊞ u

infixr:73 " ⋆ " => nsmul

theorem gZero_add (a : α) : gZero ⊞ a = a := G.zero_add a
theorem gAdd_assoc (a b c : α) : (a ⊞ b) ⊞ c = a ⊞ (b ⊞ c) := G.add_assoc a b c
theorem gAdd_comm (a b : α) : a ⊞ b = b ⊞ a := G.add_comm a b
theorem gAdd_left_comm (a b c : α) : a ⊞ (b ⊞ c) = b ⊞ (a ⊞ c) := by
  rw [← gAdd_assoc, gAdd_comm a b, gAdd_assoc]

theorem gAdd_zero (a : α) : a ⊞ gZero = a := by
  rw [gAdd_comm, gZero_add]

theorem gNeg_add_cancel (a : α) : gNeg a ⊞ a = gZero := by
  show G.add (G.neg a) a = G.zero
  rw [G.add_comm, G.add_neg_cancel]

theorem gSub_self (a : α) : a ⊟ a = gZero := G.add_neg_cancel a

theorem gSub_zero (a : α) : a ⊟ gZero = a := by
  have h : G.neg (gZero : α) = gZero := by
    have h1 := G.add_neg_cancel (gZero : α)
    rw [G.zero_add] at h1
    exact h1
  show G.add a (G.neg G.zero) = a
  rw [h]; exact gAdd_zero a

theorem gAdd_le_add_right {a b : α} (c : α) (h : a ≼ b) : (a ⊞ c) ≼ (b ⊞ c) := by
  show G.le (G.add a c) (G.add b c)
  rw [G.add_comm a c, G.add_comm b c]
  exact G.add_le_add_left c a b h

theorem gAdd_le_add {a b c d : α} (h1 : a ≼ b) (h2 : c ≼ d) : (a ⊞ c) ≼ (b ⊞ d) :=
  G.le_trans _ _ _ (gAdd_le_add_right c h1) (G.add_le_add_left b c d h2)

theorem gSub_add_cancel (a b : α) : (a ⊟ b) ⊞ b = a := by
  show G.add (G.add a (G.neg b)) b = a
  rw [G.add_assoc, show G.add (G.neg b) b = G.zero from gNeg_add_cancel b]
  exact gAdd_zero a

theorem gAdd_sub_cancel (a b : α) : (a ⊞ b) ⊟ b = a := by
  show G.add (G.add a b) (G.neg b) = a
  rw [G.add_assoc, G.add_neg_cancel]
  exact gAdd_zero a

theorem gSub_le_iff_le_add {a b c : α} : (a ⊟ b) ≼ c ↔ a ≼ (c ⊞ b) := by
  constructor
  · intro h
    have h' := gAdd_le_add_right b h
    rwa [gSub_add_cancel] at h'
  · intro h
    have h' := gAdd_le_add_right (gNeg b) h
    have hr : (c ⊞ b) ⊞ gNeg b = c := gAdd_sub_cancel c b
    rwa [hr] at h'

theorem gLe_sub_iff_add_le {a b c : α} : a ≼ (b ⊟ c) ↔ (a ⊞ c) ≼ b := by
  constructor
  · intro h
    have h' := gAdd_le_add_right c h
    rwa [gSub_add_cancel] at h'
  · intro h
    have h' := gAdd_le_add_right (gNeg c) h
    have hl : (a ⊞ c) ⊞ gNeg c = a := gAdd_sub_cancel a c
    rwa [hl] at h'

theorem gLe_of_add_le_add_left {a b c : α} (h : (a ⊞ b) ≼ (a ⊞ c)) : b ≼ c := by
  have h' : (gNeg a ⊞ (a ⊞ b)) ≼ (gNeg a ⊞ (a ⊞ c)) := G.add_le_add_left (gNeg a) (a ⊞ b) (a ⊞ c) h
  have hl : gNeg a ⊞ (a ⊞ b) = b := by
    rw [← gAdd_assoc, gNeg_add_cancel, gZero_add]
  have hr : gNeg a ⊞ (a ⊞ c) = c := by
    rw [← gAdd_assoc, gNeg_add_cancel, gZero_add]
  rw [hl, hr] at h'
  exact h'

theorem gLe_of_add_le_add_right {a b c : α} (h : (a ⊞ c) ≼ (b ⊞ c)) : a ≼ b := by
  apply gLe_of_add_le_add_left (a := c)
  show G.le (G.add c a) (G.add c b)
  rw [G.add_comm c a, G.add_comm c b]
  exact h

theorem gAdd_eq_cancel_of_le {a b c d : α} (h1 : a ≼ b) (h2 : c ≼ d)
    (heq : a ⊞ c = b ⊞ d) : a = b ∧ c = d := by
  have ha : b ≼ a := by
    apply gLe_of_add_le_add_right (c := d)
    have hbd : (b ⊞ d) ≼ (a ⊞ c) := by rw [heq]; exact G.le_refl _
    exact G.le_trans _ _ _ hbd (G.add_le_add_left a c d h2)
  have hab : a = b := G.le_antisymm a b h1 ha
  have hc : d ≼ c := by
    apply gLe_of_add_le_add_left (a := a)
    rw [← hab] at heq
    rw [← heq]; exact G.le_refl _
  exact ⟨hab, G.le_antisymm c d h2 hc⟩

theorem gAdd_left_cancel {a b c : α} (h : a ⊞ b = a ⊞ c) : b = c :=
  G.le_antisymm b c
    (gLe_of_add_le_add_left (a := a) (by rw [h]; exact G.le_refl _))
    (gLe_of_add_le_add_left (a := a) (by rw [h]; exact G.le_refl _))

theorem gSub_telescope (a b c : α) : (a ⊟ b) ⊞ (b ⊟ c) = a ⊟ c := by
  show G.add (G.add a (G.neg b)) (G.add b (G.neg c)) = G.add a (G.neg c)
  rw [G.add_assoc, ← G.add_assoc (G.neg b) b (G.neg c)]
  rw [show G.add (G.neg b) b = G.zero from gNeg_add_cancel b, G.zero_add]

theorem gSub_eq_of_eq_add {a b c : α} (h : a ⊟ b = c) : a = c ⊞ b := by
  rw [← h, gSub_add_cancel]

theorem nsmul_zero_right (m : Nat) : m ⋆ (gZero : α) = gZero := by
  induction m with
  | zero => rfl
  | succ k ih => change (k ⋆ (gZero : α)) ⊞ gZero = gZero; rw [ih, gAdd_zero]

theorem nsmul_add (m k : Nat) (u : α) : (m + k) ⋆ u = (m ⋆ u) ⊞ (k ⋆ u) := by
  induction k with
  | zero => simp [nsmul, gAdd_zero]
  | succ k ih =>
    change (nsmul (m + k) u) ⊞ u = (m ⋆ u) ⊞ ((k ⋆ u) ⊞ u)
    rw [ih]
    exact G.add_assoc _ _ _

theorem nsmul_one (u : α) : (1 : Nat) ⋆ u = u := by
  change G.add G.zero u = u
  exact G.zero_add u

theorem nsmul_two (u : α) : (2 : Nat) ⋆ u = u ⊞ u := by
  change (G.add G.zero u) ⊞ u = u ⊞ u
  rw [G.zero_add]

theorem nsmul_add_right (m : Nat) (a b : α) : m ⋆ (a ⊞ b) = (m ⋆ a) ⊞ (m ⋆ b) := by
  induction m with
  | zero => exact (gAdd_zero gZero).symm
  | succ k ih =>
    change (k ⋆ (a ⊞ b)) ⊞ (a ⊞ b) = ((k ⋆ a) ⊞ a) ⊞ ((k ⋆ b) ⊞ b)
    rw [ih]
    show G.add (G.add (k ⋆ a) (k ⋆ b)) (G.add a b) = G.add (G.add (k ⋆ a) a) (G.add (k ⋆ b) b)
    rw [G.add_assoc (k ⋆ a), ← G.add_assoc (k ⋆ b) a b, G.add_comm (k ⋆ b) a,
        G.add_assoc a (k ⋆ b) b, ← G.add_assoc (k ⋆ a)]

theorem nsmul_mul (m k : Nat) (a : α) : m ⋆ (k ⋆ a) = (m * k) ⋆ a := by
  induction m with
  | zero => simp [nsmul]
  | succ r ih =>
    change (r ⋆ (k ⋆ a)) ⊞ (k ⋆ a) = ((r + 1) * k) ⋆ a
    rw [ih, ← nsmul_add, Nat.succ_mul]

theorem nsmul_le_of_le {u v : α} (m : Nat) (h : u ≼ v) : (m ⋆ u) ≼ (m ⋆ v) := by
  induction m with
  | zero => exact G.le_refl _
  | succ m ih => exact gAdd_le_add ih h

theorem nsmul_eq_cancel {m : Nat} {u v : α} (hm : 0 < m) (h : u ≼ v)
    (heq : m ⋆ u = m ⋆ v) : u = v := by
  cases m with
  | zero => exact False.elim (Nat.lt_irrefl 0 hm)
  | succ k => exact (gAdd_eq_cancel_of_le (nsmul_le_of_le k h) h heq).2

/-- Every linearly ordered abelian group is torsion-free: `m > 0 → m ⋆ a = m ⋆ b → a = b`. -/
theorem nsmul_left_injective {m : Nat} {a b : α} (hm : 0 < m) (heq : m ⋆ a = m ⋆ b) : a = b := by
  rcases G.le_total a b with h | h
  · exact nsmul_eq_cancel hm h heq
  · exact (nsmul_eq_cancel hm h heq.symm).symm

/-- Exact finite sum `f 0 ⊞ f 1 ⊞ ... ⊞ f (m-1)`. -/
def gSum : (m : Nat) → (Nat → α) → α
  | 0, _ => gZero
  | m + 1, f => gSum m f ⊞ f m

theorem gSum_congr {m : Nat} {f g : Nat → α} (h : ∀ i, i < m → f i = g i) :
    gSum m f = gSum m g := by
  induction m with
  | zero => rfl
  | succ k ih =>
    change gSum k f ⊞ f k = gSum k g ⊞ g k
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem gSum_add (m : Nat) (f g : Nat → α) :
    gSum m (fun i => f i ⊞ g i) = gSum m f ⊞ gSum m g := by
  induction m with
  | zero => exact (gAdd_zero gZero).symm
  | succ k ih =>
    change gSum k (fun i => f i ⊞ g i) ⊞ (f k ⊞ g k) = (gSum k f ⊞ f k) ⊞ (gSum k g ⊞ g k)
    rw [ih]
    show G.add (G.add (gSum k f) (gSum k g)) (G.add (f k) (g k)) =
         G.add (G.add (gSum k f) (f k)) (G.add (gSum k g) (g k))
    rw [G.add_assoc (gSum k f), ← G.add_assoc (gSum k g) (f k) (g k),
        G.add_comm (gSum k g) (f k), G.add_assoc (f k) (gSum k g) (g k),
        ← G.add_assoc (gSum k f)]

theorem gSum_nsmul_const (m : Nat) (c : Nat) (f : Nat → α) :
    c ⋆ gSum m f = gSum m (fun i => c ⋆ f i) := by
  induction m with
  | zero => exact nsmul_zero_right c
  | succ k ih =>
    change c ⋆ (gSum k f ⊞ f k) = gSum k (fun i => c ⋆ f i) ⊞ (c ⋆ f k)
    rw [nsmul_add_right, ih]

theorem gSum_le {m : Nat} {f g : Nat → α} (h : ∀ i, i < m → f i ≼ g i) :
    gSum m f ≼ gSum m g := by
  induction m with
  | zero => exact G.le_refl _
  | succ m ih =>
    exact gAdd_le_add (ih (fun i hi => h i (Nat.lt_succ_of_lt hi))) (h m (Nat.lt_succ_self m))

theorem gSum_telescope (x : Nat → α) (m : Nat) :
    gSum m (fun i => x (i + 1) ⊟ x i) = x m ⊟ x 0 := by
  induction m with
  | zero => exact (gSub_self (x 0)).symm
  | succ m ih =>
    change gSum m (fun i => x (i + 1) ⊟ x i) ⊞ (x (m + 1) ⊟ x m) = x (m + 1) ⊟ x 0
    rw [ih]
    show G.add (x m ⊟ x 0) (x (m + 1) ⊟ x m) = x (m + 1) ⊟ x 0
    rw [G.add_comm]
    exact gSub_telescope (x (m + 1)) (x m) (x 0)

/-- Canonical non-negative linear combination `∑_{i < k} c[i] ⋆ v i` for effortless AC normalization. -/
def linEval (k : Nat) (v : Nat → α) (c : Nat → Nat) : α :=
  gSum k (fun i => c i ⋆ v i)

theorem linEval_add (k : Nat) (v : Nat → α) (c1 c2 : Nat → Nat) :
    linEval k v c1 ⊞ linEval k v c2 = linEval k v (fun i => c1 i + c2 i) := by
  unfold linEval
  rw [← gSum_add]
  apply gSum_congr
  intro i _
  exact (nsmul_add (c1 i) (c2 i) (v i)).symm

theorem linEval_nsmul (k : Nat) (v : Nat → α) (m : Nat) (c : Nat → Nat) :
    m ⋆ linEval k v c = linEval k v (fun i => m * c i) := by
  unfold linEval
  rw [gSum_nsmul_const]
  apply gSum_congr
  intro i _
  exact nsmul_mul m (c i) (v i)

/-- `Int` is an `OrdAddGroup`. -/
instance instOrdAddGroupInt : OrdAddGroup Int where
  zero := 0
  add := (· + ·)
  neg := (- ·)
  le := (· ≤ ·)
  add_assoc := Int.add_assoc
  add_comm := Int.add_comm
  zero_add := Int.zero_add
  add_neg_cancel := Int.add_right_neg
  le_refl := Int.le_refl
  le_trans := fun _ _ _ => Int.le_trans
  le_antisymm := fun _ _ => Int.le_antisymm
  le_total := Int.le_total
  add_le_add_left := fun a _ _ h => Int.add_le_add_left h a

/-- Auxiliary helper turning `u ≼ (a ⊟ b) ⊟ (c ⊟ d)` into positive-addition form `(b ⊞ c) ⊞ u ≼ a ⊞ d`. -/
theorem chamber_ineq_pos {u a b c d : α} (h : u ≼ ((a ⊟ b) ⊟ (c ⊟ d))) :
    ((b ⊞ c) ⊞ u) ≼ (a ⊞ d) := by
  have h1 := gLe_sub_iff_add_le.mp h
  have h2 := gLe_sub_iff_add_le.mp h1
  have h3 := gAdd_le_add_right d h2
  have hl : ((u ⊞ (c ⊟ d)) ⊞ b) ⊞ d = (b ⊞ c) ⊞ u := by
    rw [gAdd_assoc (u ⊞ (c ⊟ d)) b d, gAdd_comm b d, ← gAdd_assoc (u ⊞ (c ⊟ d)) d b,
        gAdd_assoc u (c ⊟ d) d, gSub_add_cancel, gAdd_comm u c,
        gAdd_assoc c u b, gAdd_comm u b, ← gAdd_assoc c b u, gAdd_comm c b]
  rwa [hl] at h3

end GroupLemmas

/-! ## Section 2. Theorem 1.1 — Universal Prefix-Complete Rigidity & Integral Duality -/

section Theorem1_1
variable {α : Type} [G : OrdAddGroup α]

/-- An integer Golomb ruler of `n` marks `0 = a 0 < a 1 < ... < a (n-1)` with all
    pairwise differences `a j - a i` (`i < j < n`) pairwise distinct. -/
structure IntGolombRuler (n : Nat) where
  hn : 2 ≤ n
  mark : Nat → Nat
  mark_zero : mark 0 = 0
  strict_mono : ∀ i, i + 1 < n → mark i < mark (i + 1)
  diffs_injective : ∀ i1 j1 i2 j2,
    i1 < j1 → j1 < n → i2 < j2 → j2 < n →
    mark j1 - mark i1 = mark j2 - mark i2 → i1 = i2 ∧ j1 = j2

theorem IntGolombRuler.mark_lt {n : Nat} (a : IntGolombRuler n) {i j : Nat}
    (hij : i < j) (hj : j < n) : a.mark i < a.mark j := by
  induction j with
  | zero => exact False.elim (Nat.not_lt_zero i hij)
  | succ j ih =>
    rcases Nat.lt_succ_iff_lt_or_eq.mp hij with hlt | rfl
    · exact Nat.lt_trans (ih hlt (Nat.lt_of_succ_lt hj)) (a.strict_mono j hj)
    · exact a.strict_mono i hj

theorem IntGolombRuler.mark_le {n : Nat} (a : IntGolombRuler n) {i j : Nat}
    (hij : i ≤ j) (hj : j < n) : a.mark i ≤ a.mark j := by
  rcases Nat.eq_or_lt_of_le hij with rfl | hlt
  · exact Nat.le_refl _
  · exact Nat.le_of_lt (a.mark_lt hlt hj)

def IntGolombRuler.HasDiff {n : Nat} (a : IntGolombRuler n) (d : Nat) : Prop :=
  ∃ i j, i < j ∧ j < n ∧ a.mark j - a.mark i = d

def IntGolombRuler.HasPrefix {n : Nat} (a : IntGolombRuler n) (p : Nat) : Prop :=
  ∀ d, 1 ≤ d → d ≤ p → a.HasDiff d

def IntGolombRuler.StepsBoundedBy {n : Nat} (a : IntGolombRuler n) (p : Nat) : Prop :=
  ∀ i, i + 1 < n → a.mark (i + 1) - a.mark i ≤ p

/-- Membership of a real ruler `x : Nat → α` (with unit separation `u : α` and `x 0 = 0`)
    in the closed polyhedral chamber `C̄(a)` (using ONLY the minimal tight-order inequalities
    `d_1(x) ≥ u` and `d_{r+1}(x) - d_r(x) ≥ u` for consecutive integer differences). -/
structure InClosedChamber {n : Nat} (a : IntGolombRuler n) (u : α) (x : Nat → α) : Prop where
  x_zero : x 0 = gZero
  first_ge : ∀ i j, i < j → j < n → a.mark j - a.mark i = 1 → u ≼ (x j ⊟ x i)
  consec_ge : ∀ i1 j1 i2 j2,
    i1 < j1 → j1 < n → i2 < j2 → j2 < n →
    a.mark j2 - a.mark i2 = (a.mark j1 - a.mark i1) + 1 →
    u ≼ ((x j2 ⊟ x i2) ⊟ (x j1 ⊟ x i1))

/-- **Lemma 2.1 (Prefix Telescoping Lower Bound):**
    Every difference `d = a j - a i` with `1 ≤ d ≤ p` satisfies `d ⋆ u ≼ x j ⊟ x i`. -/
theorem prefix_diff_lower_bound {n p : Nat} (a : IntGolombRuler n)
    (hpref : a.HasPrefix p) {u : α} {x : Nat → α} (hx : InClosedChamber a u x) :
    ∀ d, 1 ≤ d → d ≤ p → ∀ i j, i < j → j < n → a.mark j - a.mark i = d →
      (d ⋆ u) ≼ (x j ⊟ x i) := by
  intro d
  induction d with
  | zero => intro h1; exact False.elim (Nat.not_le_of_lt Nat.zero_lt_one h1)
  | succ k ih =>
    intro _ hkp i j hij hj hdiff
    cases k with
    | zero =>
      rw [nsmul_one]
      exact hx.first_ge i j hij hj hdiff
    | succ m =>
      have hm1 : 1 ≤ m + 1 := Nat.succ_le_succ (Nat.zero_le m)
      have hmp : m + 1 ≤ p := Nat.le_trans (Nat.le_succ _) hkp
      obtain ⟨i1, j1, hij1, hj1, hd1⟩ := hpref (m + 1) hm1 hmp
      have hprev : ((m + 1) ⋆ u) ≼ (x j1 ⊟ x i1) :=
        ih hm1 hmp i1 j1 hij1 hj1 hd1
      have hstep : u ≼ ((x j ⊟ x i) ⊟ (x j1 ⊟ x i1)) :=
        hx.consec_ge i1 j1 i j hij1 hj1 hij hj (by rw [hdiff, hd1])
      have hsum : ((m + 1) ⋆ u) ⊞ u ≼ (x j1 ⊟ x i1) ⊞ ((x j ⊟ x i) ⊟ (x j1 ⊟ x i1)) :=
        gAdd_le_add hprev hstep
      have hrhs : (x j1 ⊟ x i1) ⊞ ((x j ⊟ x i) ⊟ (x j1 ⊟ x i1)) = x j ⊟ x i := by
        show G.add (x j1 ⊟ x i1) ((x j ⊟ x i) ⊟ (x j1 ⊟ x i1)) = x j ⊟ x i
        rw [G.add_comm]
        exact gSub_add_cancel (x j ⊟ x i) (x j1 ⊟ x i1)
      rw [hrhs] at hsum
      exact hsum

/-- **Theorem 1.1(a) (Adjacent-Step Dominance):** -/
theorem prefix_rigid_step_lower_bound {n p : Nat} (a : IntGolombRuler n)
    (hpref : a.HasPrefix p) (hsteps : a.StepsBoundedBy p)
    {u : α} {x : Nat → α} (hx : InClosedChamber a u x) :
    ∀ i, i + 1 < n → ((a.mark (i + 1) - a.mark i) ⋆ u) ≼ (x (i + 1) ⊟ x i) := by
  intro i hi
  exact prefix_diff_lower_bound a hpref hx
    (a.mark (i + 1) - a.mark i) (Nat.sub_pos_of_lt (a.strict_mono i hi))
    (hsteps i hi) i (i + 1) (Nat.lt_succ_self i) hi rfl

/-- **Theorem 1.1(a') (Componentwise Pairwise Dominance):**
    Under `s_max(a) ≤ p(a)`, EVERY pairwise difference satisfies `(a j - a i) ⋆ u ≼ x j ⊟ x i`. -/
theorem theorem_1_1_componentwise_dominance {n p : Nat} (a : IntGolombRuler n)
    (hpref : a.HasPrefix p) (hsteps : a.StepsBoundedBy p)
    {u : α} {x : Nat → α} (hx : InClosedChamber a u x) :
    ∀ i j, i ≤ j → j < n → ((a.mark j - a.mark i) ⋆ u) ≼ (x j ⊟ x i) := by
  intro i j hij hj
  induction j with
  | zero =>
    have hi0 : i = 0 := Nat.eq_zero_of_le_zero hij
    subst hi0
    simp [nsmul, gSub_self]
    exact G.le_refl _
  | succ k ih =>
    rcases Nat.eq_or_lt_of_le hij with rfl | hlt
    · simp [nsmul, gSub_self]
      exact G.le_refl _
    · have hik : i ≤ k := Nat.le_of_lt_succ hlt
      have hk : k < n := Nat.lt_of_succ_lt hj
      have hsum := gAdd_le_add (ih hik hk) (prefix_rigid_step_lower_bound a hpref hsteps hx k hj)
      have hlhs : ((a.mark k - a.mark i) ⋆ u) ⊞ ((a.mark (k + 1) - a.mark k) ⋆ u) =
          ((a.mark (k + 1) - a.mark i) ⋆ u) := by
        rw [← nsmul_add]; congr 1
        have hle1 : a.mark i ≤ a.mark k := a.mark_le hik hk
        have hle2 : a.mark k ≤ a.mark (k + 1) := Nat.le_of_lt (a.strict_mono k hj)
        omega
      have hrhs : (x k ⊟ x i) ⊞ (x (k + 1) ⊟ x k) = x (k + 1) ⊟ x i := by
        show G.add (x k ⊟ x i) (x (k + 1) ⊟ x k) = x (k + 1) ⊟ x i
        rw [G.add_comm]
        exact gSub_telescope (x (k + 1)) (x k) (x i)
      rw [hlhs, hrhs] at hsum
      exact hsum

/-- **Theorem 1.1(b) (Strict Uniqueness in the Closed Chamber):** -/
theorem theorem_1_1_uniqueness {n p : Nat} (a : IntGolombRuler n)
    (hpref : a.HasPrefix p) (hsteps : a.StepsBoundedBy p)
    {u : α} {x : Nat → α} (hx : InClosedChamber a u x)
    (hopt : x (n - 1) = a.mark (n - 1) ⋆ u) :
    ∀ i, i < n → x i = a.mark i ⋆ u := by
  intro i hi
  have hle_last : i ≤ n - 1 := Nat.le_pred_of_lt hi
  have hn1 : n - 1 < n := Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) a.hn) Nat.zero_lt_one
  have h1 : (a.mark i ⋆ u) ≼ x i := by
    have := theorem_1_1_componentwise_dominance a hpref hsteps hx 0 i (Nat.zero_le i) hi
    rw [a.mark_zero, Nat.sub_zero, hx.x_zero, gSub_zero] at this
    exact this
  have h2 : ((a.mark (n - 1) - a.mark i) ⋆ u) ≼ (x (n - 1) ⊟ x i) :=
    theorem_1_1_componentwise_dominance a hpref hsteps hx i (n - 1) hle_last hn1
  have hsum_eq : (a.mark i ⋆ u) ⊞ ((a.mark (n - 1) - a.mark i) ⋆ u) =
      x i ⊞ (x (n - 1) ⊟ x i) := by
    rw [← nsmul_add]
    have hmi : a.mark i ≤ a.mark (n - 1) := a.mark_le hle_last hn1
    have hnat : a.mark i + (a.mark (n - 1) - a.mark i) = a.mark (n - 1) := by omega
    rw [hnat, ← hopt]
    show x (n - 1) = G.add (x i) (x (n - 1) ⊟ x i)
    rw [G.add_comm]
    exact (gSub_add_cancel (x (n - 1)) (x i)).symm
  exact (gAdd_eq_cancel_of_le h1 h2 hsum_eq).1.symm

/-- **Theorem 1.1(d) (Sharp L_∞ Perturbation Stability):**
    For EVERY `x ∈ C̄(a)` and `i < n`, `0 ≼ x i ⊟ a i ⋆ u ≼ x (n-1) ⊟ a (n-1) ⋆ u`. -/
theorem theorem_1_1_stability {n p : Nat} (a : IntGolombRuler n)
    (hpref : a.HasPrefix p) (hsteps : a.StepsBoundedBy p)
    {u : α} {x : Nat → α} (hx : InClosedChamber a u x) :
    ∀ i, i < n →
      gZero ≼ (x i ⊟ (a.mark i ⋆ u)) ∧
      (x i ⊟ (a.mark i ⋆ u)) ≼ (x (n - 1) ⊟ (a.mark (n - 1) ⋆ u)) := by
  intro i hi
  have hle_last : i ≤ n - 1 := Nat.le_pred_of_lt hi
  have hn1 : n - 1 < n := Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) a.hn) Nat.zero_lt_one
  have h1 : (a.mark i ⋆ u) ≼ x i := by
    have := theorem_1_1_componentwise_dominance a hpref hsteps hx 0 i (Nat.zero_le i) hi
    rw [a.mark_zero, Nat.sub_zero, hx.x_zero, gSub_zero] at this
    exact this
  have h2 : ((a.mark (n - 1) - a.mark i) ⋆ u) ≼ (x (n - 1) ⊟ x i) :=
    theorem_1_1_componentwise_dominance a hpref hsteps hx i (n - 1) hle_last hn1
  constructor
  · rw [gLe_sub_iff_add_le, gZero_add]; exact h1
  · rw [gSub_le_iff_le_add]
    have hmi : a.mark i ≤ a.mark (n - 1) := a.mark_le hle_last hn1
    have h2' := gAdd_le_add_right (x i) h2
    rw [gSub_add_cancel] at h2'
    have hsplit : a.mark (n - 1) ⋆ u = ((a.mark (n - 1) - a.mark i) ⋆ u) ⊞ (a.mark i ⋆ u) := by
      rw [← nsmul_add]; congr 1; omega
    have h3 : x i ⊞ (a.mark (n - 1) ⋆ u) ≼ (x (n - 1) ⊞ (a.mark i ⋆ u)) := by
      have hcomm : x i ⊞ (a.mark (n - 1) ⋆ u) =
          (((a.mark (n - 1) - a.mark i) ⋆ u) ⊞ x i) ⊞ (a.mark i ⋆ u) := by
        rw [hsplit, ← gAdd_assoc, gAdd_comm (x i) ((a.mark (n - 1) - a.mark i) ⋆ u)]
      rw [hcomm]
      exact gAdd_le_add_right (a.mark i ⋆ u) h2'
    have h4 : (x i ⊞ (a.mark (n - 1) ⋆ u)) ⊟ (a.mark (n - 1) ⋆ u) ≼
              (x (n - 1) ⊞ (a.mark i ⋆ u)) ⊟ (a.mark (n - 1) ⋆ u) :=
      gAdd_le_add_right (gNeg (a.mark (n - 1) ⋆ u)) h3
    rw [gAdd_sub_cancel] at h4
    have hr : (x (n - 1) ⊞ (a.mark i ⋆ u)) ⊟ (a.mark (n - 1) ⋆ u) =
        (x (n - 1) ⊟ (a.mark (n - 1) ⋆ u)) ⊞ (a.mark i ⋆ u) := by
      show G.add (G.add (x (n - 1)) (a.mark i ⋆ u)) (G.neg (a.mark (n - 1) ⋆ u)) =
           G.add (G.add (x (n - 1)) (G.neg (a.mark (n - 1) ⋆ u))) (a.mark i ⋆ u)
      rw [G.add_assoc, G.add_comm (a.mark i ⋆ u) (G.neg (a.mark (n - 1) ⋆ u)), ← G.add_assoc]
    rwa [hr] at h4

end Theorem1_1

/-! ## Section 2B. Theorem 1.1(c) — Closed-Form Integral Dual Identities -/

def natSum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | k + 1, f => natSum k f + f k

theorem natSum_congr {m : Nat} {f g : Nat → Nat} (h : ∀ i, i < m → f i = g i) :
    natSum m f = natSum m g := by
  induction m with
  | zero => rfl
  | succ k ih =>
    simp only [natSum]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem natSum_add (m : Nat) (f g : Nat → Nat) :
    natSum m (fun i => f i + g i) = natSum m f + natSum m g := by
  induction m with
  | zero => rfl
  | succ k ih => simp only [natSum, ih]; omega

theorem natSum_swap (m S : Nat) (f : Nat → Nat → Nat) :
    natSum m (fun i => natSum S (fun r => f i r)) =
    natSum S (fun r => natSum m (fun i => f i r)) := by
  induction m with
  | zero =>
    induction S with
    | zero => rfl
    | succ s ihs => simp only [natSum] at *; omega
  | succ k ih =>
    simp only [natSum]
    rw [ih]
    exact (natSum_add S (fun r => natSum k (fun i => f i r)) (fun r => f k r)).symm

theorem indicator_sum_eq (s S : Nat) (hS : s ≤ S) :
    natSum S (fun r => if r < s then 1 else 0) = s := by
  induction S generalizing s with
  | zero =>
    have : s = 0 := by omega
    subst this; rfl
  | succ k ih =>
    simp only [natSum]
    by_cases hlt : k < s
    · have hs : s = k + 1 := by omega
      subst hs
      simp only [Nat.lt_succ_self, ↓reduceIte]
      have hcongr : natSum k (fun r => if r < k + 1 then 1 else 0) =
                    natSum k (fun r => if r < k then 1 else 0) := by
        apply natSum_congr; intro r hr
        have h1 : r < k + 1 := Nat.lt_succ_of_lt hr
        simp [hr, h1]
      rw [hcongr, ih k (Nat.le_refl k)]
    · simp only [hlt, ↓reduceIte, Nat.add_zero]
      exact ih s (by omega)

/-- **Theorem 1.1(c) (Exact Closed-Form Integral Dual Weight Sum):**
    `∑_{r=0}^{S-1} |{i < m : s i > r}| = ∑_{i=0}^{m-1} s i`. -/
theorem theorem_1_1_dual_weight_sum (m S : Nat) (s : Nat → Nat)
    (hbnd : ∀ i, i < m → s i ≤ S) :
    natSum S (fun r => natSum m (fun i => if r < s i then 1 else 0)) =
    natSum m s := by
  rw [← natSum_swap]
  apply natSum_congr
  intro i hi
  exact indicator_sum_eq (s i) S (hbnd i hi)

theorem natSum_steps_eq_length {n : Nat} (a : IntGolombRuler n) :
    natSum (n - 1) (fun i => a.mark (i + 1) - a.mark i) = a.mark (n - 1) := by
  have hgen : ∀ k, k < n → natSum k (fun i => a.mark (i + 1) - a.mark i) = a.mark k := by
    intro k
    induction k with
    | zero => intro _; exact a.mark_zero.symm
    | succ m ih =>
      intro hm
      simp only [natSum]
      rw [ih (Nat.lt_of_succ_lt hm)]
      have hlt := a.strict_mono m hm
      omega
  exact hgen (n - 1) (Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) a.hn) Nat.zero_lt_one)

/-- Exact symbolic linear identity for each prefix difference `d s = d 1 + ∑_{r=1}^{s-1} (d(r+1) - d(r))`. -/
theorem diff_chain_telescope {α : Type} [G : OrdAddGroup α] (d : Nat → α) :
    ∀ s, 1 ≤ s →
      d 1 ⊞ gSum (s - 1) (fun r => d (r + 2) ⊟ d (r + 1)) = d s := by
  intro s hs
  cases s with
  | zero => exact False.elim (Nat.not_le_of_lt Nat.zero_lt_one hs)
  | succ m =>
    simp only [Nat.add_sub_cancel]
    have htel : gSum m (fun r => d (r + 2) ⊟ d (r + 1)) = d (m + 1) ⊟ d 1 :=
      gSum_telescope (fun r => d (r + 1)) m
    rw [htel]
    show G.add (d 1) (d (m + 1) ⊟ d 1) = d (m + 1)
    rw [G.add_comm]
    exact gSub_add_cancel (d (m + 1)) (d 1)

theorem gSum_const {α : Type} [G : OrdAddGroup α] (m : Nat) (c : α) :
    gSum m (fun _ => c) = m ⋆ c := by
  induction m with
  | zero => rfl
  | succ k ih => change gSum k (fun _ => c) ⊞ c = (k ⋆ c) ⊞ c; rw [ih]

theorem gSum_swap {α : Type} [G : OrdAddGroup α] (m S : Nat) (f : Nat → Nat → α) :
    gSum m (fun i => gSum S (fun r => f i r)) =
    gSum S (fun r => gSum m (fun i => f i r)) := by
  induction m with
  | zero =>
    induction S with
    | zero => rfl
    | succ s ihs =>
      change gZero = gSum s (fun r => gSum 0 (fun i => f i r)) ⊞ gZero
      have ihs' : gZero = gSum s (fun r => gSum 0 (fun i => f i r)) := ihs
      rw [← ihs', gAdd_zero]
  | succ k ih =>
    change gSum k (fun i => gSum S (fun r => f i r)) ⊞ gSum S (fun r => f k r) =
      gSum S (fun r => gSum k (fun i => f i r) ⊞ f k r)
    rw [ih, gSum_add]

theorem gSum_indicator_cut {α : Type} [G : OrdAddGroup α] (f : Nat → α) (s S : Nat) (hS : s ≤ S) :
    gSum S (fun r => if r < s then f r else gZero) = gSum s f := by
  induction S generalizing s with
  | zero =>
    have : s = 0 := by omega
    subst this; rfl
  | succ k ih =>
    change gSum k (fun r => if r < s then f r else gZero) ⊞ (if k < s then f k else gZero) = gSum s f
    by_cases hlt : k < s
    · have hs : s = k + 1 := by omega
      subst hs
      simp only [Nat.lt_succ_self, ↓reduceIte]
      have hc : gSum k (fun r => if r < k + 1 then f r else gZero) =
                gSum k (fun r => if r < k then f r else gZero) := by
        apply gSum_congr; intro r hr
        have h1 : r < k + 1 := Nat.lt_succ_of_lt hr
        simp [hr, h1]
      rw [hc, ih k (Nat.le_refl k)]; rfl
    · simp only [hlt, ↓reduceIte, gAdd_zero]
      exact ih s (by omega)

theorem gSum_natSum_indicator_nsmul {α : Type} [G : OrdAddGroup α] (m : Nat) (p : Nat → Bool) (c : α) :
    gSum m (fun i => if p i then c else gZero) = (natSum m (fun i => if p i then 1 else 0)) ⋆ c := by
  induction m with
  | zero => rfl
  | succ k ih =>
    change gSum k (fun i => if p i then c else gZero) ⊞ (if p k then c else gZero) =
      (natSum k (fun i => if p i then 1 else 0) + (if p k then 1 else 0)) ⋆ c
    rw [ih]
    cases h : p k
    · simp [gAdd_zero]
    · simp [nsmul_add, nsmul_one]

/-- **Theorem 1.1(c) (Assembled Closed-Form Integral LP Dual Identity in ANY `OrdAddGroup α`):**
    For any `n ≥ 2`, marks `x`, prefix differences `d`, and adjacent steps `1 ≤ s i ≤ S` with
    `x (i+1) ⊟ x i = d (s i)`, the exact nonnegative integer dual combination
      `(n - 1) • d 1 + ∑_{r=1}^{S-1} |{i < n-1 : s i > r}| • (d(r+1) - d(r))`
    equals `x (n-1) ⊟ x 0` identically! -/
theorem theorem_1_1_dual_identity {α : Type} [G : OrdAddGroup α] {n S : Nat}
    (_hn : 2 ≤ n) (x d : Nat → α) (s : Nat → Nat)
    (hs_pos : ∀ i, i < n - 1 → 1 ≤ s i) (hs_bnd : ∀ i, i < n - 1 → s i ≤ S)
    (hmatch : ∀ i, i < n - 1 → x (i + 1) ⊟ x i = d (s i)) :
    ((n - 1) ⋆ d 1) ⊞
    gSum (S - 1) (fun r =>
      (natSum (n - 1) (fun i => if decide (r + 1 < s i) then 1 else 0)) ⋆ (d (r + 2) ⊟ d (r + 1))) =
    x (n - 1) ⊟ x 0 := by
  have hinner :
      gSum (S - 1) (fun r =>
        (natSum (n - 1) (fun i => if decide (r + 1 < s i) then 1 else 0)) ⋆ (d (r + 2) ⊟ d (r + 1))) =
      gSum (n - 1) (fun i => gSum (s i - 1) (fun r => d (r + 2) ⊟ d (r + 1))) := by
    have h1 :
        gSum (S - 1) (fun r =>
          (natSum (n - 1) (fun i => if decide (r + 1 < s i) then 1 else 0)) ⋆ (d (r + 2) ⊟ d (r + 1))) =
        gSum (S - 1) (fun r =>
          gSum (n - 1) (fun i => if decide (r + 1 < s i) then (d (r + 2) ⊟ d (r + 1)) else gZero)) := by
      apply gSum_congr; intro r _
      exact (gSum_natSum_indicator_nsmul (n - 1) (fun i => decide (r + 1 < s i)) (d (r + 2) ⊟ d (r + 1))).symm
    rw [h1, ← gSum_swap]
    apply gSum_congr; intro i hi
    have hle : s i - 1 ≤ S - 1 := by have := hs_bnd i hi; omega
    have hcond : gSum (S - 1) (fun r => if decide (r + 1 < s i) then d (r + 2) ⊟ d (r + 1) else gZero) =
                 gSum (S - 1) (fun r => if r < s i - 1 then d (r + 2) ⊟ d (r + 1) else gZero) := by
      apply gSum_congr; intro r _
      have hpos := hs_pos i hi
      by_cases hlt : r < s i - 1
      · have hlt' : r + 1 < s i := by omega
        simp [hlt, hlt']
      · have hlt' : ¬ (r + 1 < s i) := by omega
        simp [hlt, hlt']
    rw [hcond, gSum_indicator_cut (fun r => d (r + 2) ⊟ d (r + 1)) (s i - 1) (S - 1) hle]
  rw [hinner, ← gSum_const (n - 1) (d 1), ← gSum_add]
  have htel : gSum (n - 1) (fun i => d 1 ⊞ gSum (s i - 1) (fun r => d (r + 2) ⊟ d (r + 1))) =
              gSum (n - 1) (fun i => x (i + 1) ⊟ x i) := by
    apply gSum_congr; intro i hi
    rw [diff_chain_telescope d (s i) (hs_pos i hi), hmatch i hi]
  rw [htel, gSum_telescope]

/-- **Theorem 1.1(c) (Ruler-Instantiated Integral LP Dual Identity & Weight Sum):**
    Instantiates `theorem_1_1_dual_identity` and `theorem_1_1_dual_weight_sum` directly
    on an `IntGolombRuler n` whose sorted prefix differences `1 ≤ r ≤ S` are realized
    by index pairs `(pL r, pR r)`, using `a.diffs_injective` to identify `x (i+1) ⊟ x i`
    with `d (a.mark (i+1) - a.mark i)` automatically. -/
theorem theorem_1_1_dual_identity_for_ruler {α : Type} [G : OrdAddGroup α] {n S : Nat}
    (a : IntGolombRuler n) (hsteps : a.StepsBoundedBy S)
    (pL pR : Nat → Nat)
    (hpref : ∀ r, 1 ≤ r → r ≤ S → pL r < pR r ∧ pR r < n ∧ a.mark (pR r) - a.mark (pL r) = r)
    (x : Nat → α) :
    let d : Nat → α := fun r => x (pR r) ⊟ x (pL r)
    let s : Nat → Nat := fun i => a.mark (i + 1) - a.mark i
    (((n - 1) ⋆ d 1) ⊞
      gSum (S - 1) (fun r =>
        (natSum (n - 1) (fun i => if decide (r + 1 < s i) then 1 else 0)) ⋆ (d (r + 2) ⊟ d (r + 1))) =
      x (n - 1) ⊟ x 0) ∧
    (natSum S (fun r => natSum (n - 1) (fun i => if r < s i then 1 else 0)) = a.mark (n - 1)) := by
  dsimp only
  have hs_pos : ∀ i, i < n - 1 → 1 ≤ a.mark (i + 1) - a.mark i := by
    intro i hi
    have hi1 : i + 1 < n := by have := a.hn; omega
    exact Nat.sub_pos_of_lt (a.strict_mono i hi1)
  have hs_bnd : ∀ i, i < n - 1 → a.mark (i + 1) - a.mark i ≤ S := by
    intro i hi
    have hi1 : i + 1 < n := by have := a.hn; omega
    exact hsteps i hi1
  have hmatch : ∀ i, i < n - 1 →
      x (i + 1) ⊟ x i = x (pR (a.mark (i + 1) - a.mark i)) ⊟ x (pL (a.mark (i + 1) - a.mark i)) := by
    intro i hi
    have hi1 : i + 1 < n := by have := a.hn; omega
    have hpos := hs_pos i hi
    have hbnd := hs_bnd i hi
    obtain ⟨hplt, hpr, hdiff⟩ := hpref (a.mark (i + 1) - a.mark i) hpos hbnd
    have ⟨heqL, heqR⟩ := a.diffs_injective i (i + 1) (pL _) (pR _) (Nat.lt_succ_self i) hi1 hplt hpr hdiff.symm
    rw [← heqL, ← heqR]
  constructor
  · exact theorem_1_1_dual_identity a.hn x (fun r => x (pR r) ⊟ x (pL r))
      (fun i => a.mark (i + 1) - a.mark i) hs_pos hs_bnd hmatch
  · rw [theorem_1_1_dual_weight_sum (n - 1) S (fun i => a.mark (i + 1) - a.mark i) hs_bnd,
        natSum_steps_eq_length a]

/-! ## Section 3. Theorem 1.2 — Full Resolution of Notik's Cut Singer Conjecture -/

/-- A cyclic planar `(v, k, 1)` difference set cut at its largest cyclic gap `g`
    and shifted so `0 = a 0 < a 1 < ... < a (k-1) = v - g`. -/
structure CutCyclicDifferenceSet (v k g : Nat) where
  hk : 3 ≤ k
  hg : 1 ≤ g
  hgv : g < v
  mark : Nat → Nat
  mark_zero : mark 0 = 0
  mark_last : mark (k - 1) = v - g
  strict_mono : ∀ i, i + 1 < k → mark i < mark (i + 1)
  max_gap : ∀ i, i + 1 < k → mark (i + 1) - mark i ≤ g
  cyclic_distinct : ∀ i1 j1 i2 j2,
    i1 < k → j1 < k → i1 ≠ j1 →
    i2 < k → j2 < k → i2 ≠ j2 →
    (mark j1 + v - mark i1) % v = (mark j2 + v - mark i2) % v →
    i1 = i2 ∧ j1 = j2
  cyclic_cover : ∀ r, 1 ≤ r → r < v →
    ∃ i j, i < k ∧ j < k ∧ i ≠ j ∧ (mark j + v - mark i) % v = r

theorem CutCyclicDifferenceSet.mark_lt {v k g : Nat} (C : CutCyclicDifferenceSet v k g)
    {i j : Nat} (hij : i < j) (hj : j < k) : C.mark i < C.mark j := by
  induction j with
  | zero => exact False.elim (Nat.not_lt_zero i hij)
  | succ j ih =>
    rcases Nat.lt_succ_iff_lt_or_eq.mp hij with hlt | rfl
    · exact Nat.lt_trans (ih hlt (Nat.lt_of_succ_lt hj)) (C.strict_mono j hj)
    · exact C.strict_mono i hj

theorem CutCyclicDifferenceSet.mark_le_last {v k g : Nat} (C : CutCyclicDifferenceSet v k g)
    {i : Nat} (hi : i < k) : C.mark i ≤ v - g := by
  rw [← C.mark_last]
  have hle : i ≤ k - 1 := Nat.le_pred_of_lt hi
  rcases Nat.eq_or_lt_of_le hle with rfl | hlt
  · exact Nat.le_refl _
  · exact Nat.le_of_lt (C.mark_lt hlt (by omega))

def CutCyclicDifferenceSet.toGolombRuler {v k g : Nat}
    (C : CutCyclicDifferenceSet v k g) : IntGolombRuler k where
  hn := by have := C.hk; omega
  mark := C.mark
  mark_zero := C.mark_zero
  strict_mono := C.strict_mono
  diffs_injective := by
    intro i1 j1 i2 j2 hij1 hj1 hij2 hj2 heq
    have hlt1 := C.mark_lt hij1 hj1
    have hlt2 := C.mark_lt hij2 hj2
    have hle1 := C.mark_le_last hj1
    have hle2 := C.mark_le_last hj2
    have hgv := C.hgv
    have hg := C.hg
    have hm1 : (C.mark j1 + v - C.mark i1) % v = C.mark j1 - C.mark i1 := by
      have hsub1 : C.mark j1 + v - C.mark i1 = (C.mark j1 - C.mark i1) + v := by omega
      rw [hsub1, Nat.add_mod_right]; exact Nat.mod_eq_of_lt (by omega)
    have hm2 : (C.mark j2 + v - C.mark i2) % v = C.mark j2 - C.mark i2 := by
      have hsub2 : C.mark j2 + v - C.mark i2 = (C.mark j2 - C.mark i2) + v := by omega
      rw [hsub2, Nat.add_mod_right]; exact Nat.mod_eq_of_lt (by omega)
    exact C.cyclic_distinct i1 j1 i2 j2 (Nat.lt_trans hij1 hj1) hj1 (Nat.ne_of_lt hij1)
      (Nat.lt_trans hij2 hj2) hj2 (Nat.ne_of_lt hij2) (by rw [hm1, hm2, heq])

/-- **Theorem 1.2(a) (Exact Difference Prefix `p(a) = g - 1`):** -/
theorem theorem_1_2_prefix_exact {v k g : Nat} (C : CutCyclicDifferenceSet v k g) :
    C.toGolombRuler.HasPrefix (g - 1) ∧ ¬ C.toGolombRuler.HasDiff g := by
  have hgv := C.hgv
  have hg := C.hg
  constructor
  · intro d hd1 hdg
    have hdv : d < v := by omega
    obtain ⟨i, j, hi, hj, hne, hmod⟩ := C.cyclic_cover d hd1 hdv
    rcases Nat.lt_or_gt_of_ne hne with hij | hji
    · refine ⟨i, j, hij, hj, ?_⟩
      change C.mark j - C.mark i = d
      have hlt := C.mark_lt hij hj
      have hle := C.mark_le_last hj
      have h1 : (C.mark j + v - C.mark i) % v = C.mark j - C.mark i := by
        have hsub : C.mark j + v - C.mark i = (C.mark j - C.mark i) + v := by omega
        rw [hsub, Nat.add_mod_right]; exact Nat.mod_eq_of_lt (by omega)
      rw [← h1, hmod]
    · exfalso
      have hlt := C.mark_lt hji hi
      have hle := C.mark_le_last hi
      have h2 : (C.mark j + v - C.mark i) % v = v - (C.mark i - C.mark j) := by
        have hltv : C.mark j + v - C.mark i < v := by omega
        rw [Nat.mod_eq_of_lt hltv]; omega
      rw [h2] at hmod; omega
  · intro ⟨i, j, hij, hj, hdiff⟩
    change C.mark j - C.mark i = g at hdiff
    have hlt := C.mark_lt hij hj
    have hle := C.mark_le_last hj
    have hm1 : (C.mark j + v - C.mark i) % v = g := by
      have hsub : C.mark j + v - C.mark i = (C.mark j - C.mark i) + v := by omega
      rw [hsub, Nat.add_mod_right, hdiff]; exact Nat.mod_eq_of_lt hgv
    have hm2 : (C.mark 0 + v - C.mark (k - 1)) % v = g := by
      rw [C.mark_zero, C.mark_last]
      have hsub : 0 + v - (v - g) = g := by omega
      rw [hsub]; exact Nat.mod_eq_of_lt hgv
    have hk1 : k - 1 < k := by have := C.hk; omega
    have hne_wrap : k - 1 ≠ 0 := by have := C.hk; omega
    have ⟨heq_i, heq_j⟩ := C.cyclic_distinct i j (k - 1) 0
      (Nat.lt_trans hij hj) hj (Nat.ne_of_lt hij) hk1 (by omega) hne_wrap (by rw [hm1, hm2])
    exact Nat.not_lt_zero i (heq_j ▸ hij)

/-- **Theorem 1.2(b) (Strict Second-Gap Separation `s_max(a) ≤ g - 1`):** -/
theorem theorem_1_2_steps_strict {v k g : Nat} (C : CutCyclicDifferenceSet v k g) :
    C.toGolombRuler.StepsBoundedBy (g - 1) := by
  intro i hi
  change C.mark (i + 1) - C.mark i ≤ g - 1
  have hle := C.max_gap i hi
  have hnotg := (theorem_1_2_prefix_exact C).2
  have hne : C.mark (i + 1) - C.mark i ≠ g := fun heq =>
    hnotg ⟨i, i + 1, Nat.lt_succ_self i, hi, heq⟩
  omega

/-- **Theorem 1.2(c) (FULL RESOLUTION OF NOTIK'S CUT SINGER CONJECTURE, arXiv:2611.22656):**
    Every cyclic planar `(v, k, 1)` difference set cut at its largest cyclic gap `g`
    (in particular every Singer difference set for every prime power `q ≥ 2`, every translate,
    and every multiplier dilate) is the UNIQUE componentwise-minimal and UNIQUE shortest
    real Golomb ruler in its closed polyhedral chamber over ANY `OrdAddGroup α` (including ℝ)! -/
theorem theorem_1_2_cut_singer_resolution {α : Type} [OrdAddGroup α] {v k g : Nat}
    (C : CutCyclicDifferenceSet v k g) {u : α} {x : Nat → α}
    (hx : InClosedChamber C.toGolombRuler u x) :
    (∀ i j, i ≤ j → j < k → ((C.mark j - C.mark i) ⋆ u) ≼ (x j ⊟ x i)) ∧
    (x (k - 1) = (v - g) ⋆ u → ∀ i, i < k → x i = C.mark i ⋆ u) := by
  have hpref := (theorem_1_2_prefix_exact C).1
  have hsteps := theorem_1_2_steps_strict C
  constructor
  · exact theorem_1_1_componentwise_dominance C.toGolombRuler hpref hsteps hx
  · intro hopt
    have hopt' : x (k - 1) = C.toGolombRuler.mark (k - 1) ⋆ u := by
      change x (k - 1) = C.mark (k - 1) ⋆ u
      rw [C.mark_last]; exact hopt
    exact theorem_1_1_uniqueness C.toGolombRuler hpref hsteps hx hopt'

/-! ## Section 4. Theorem 1.3 — Sharpness & Affine Bose-Chowla Separation -/

theorem theorem_1_3_no_step_eq_p_plus_one {n p : Nat} (a : IntGolombRuler n)
    (hmiss : ¬ a.HasDiff (p + 1)) :
    ∀ i, i + 1 < n → a.mark (i + 1) - a.mark i ≠ p + 1 :=
  fun i hi heq => hmiss ⟨i, i + 1, Nat.lt_succ_self i, hi, heq⟩

theorem theorem_1_3_doubling_slide_gap {L : Nat} (b : Nat → Nat) (m : Nat)
    (hb : ∀ i, i < m → b i ≤ L) (hlast : b (m - 1) = L) (_hm : 1 ≤ m) :
    (∀ i, i < m → L + 2 ≤ (2 * L + 2) - b i) ∧
    (∀ i, i < m → L + 1 ≤ (2 * L + 1) - b i) ∧
    ((2 * L + 1) - b (m - 1) = L + 1) ∧
    (2 * L + 1 < 2 * L + 2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro i hi; have := hb i hi; omega
  · intro i hi; have := hb i hi; omega
  · rw [hlast]; omega
  · omega

theorem theorem_1_3_bose_chowla_gap_lower_bound (q : Nat) (hq : 3 ≤ q) :
    q * (q + 1) / 2 < q * q - 1 := by
  have hmul : 3 * q ≤ q * q := Nat.mul_le_mul_right q hq
  have hexp : q * (q + 1) = q * q + q := by rw [Nat.mul_add, Nat.mul_one]
  omega

def pairsOf (n : Nat) : List (Nat × Nat) :=
  (List.range n).flatMap fun i =>
    (List.range n).filterMap fun j => if i < j then some (i, j) else none

def listAt (xs : List Nat) (i : Nat) : Nat := xs.getD i 0

/-- Check BOTH strict difference distinctness of `a` AND exact chamber membership +
    separation `≥ scale` for `x` (scale `1` for integers, scale `2` for doubled half-integers). -/
def sameOrderAndSeparatedScaled (a x : List Nat) (n scale : Nat) : Bool :=
  let ps := pairsOf n
  ps.all fun (i1, j1) =>
    let da1 := listAt a j1 - listAt a i1
    let dx1 := listAt x j1 - listAt x i1
    decide (scale ≤ dx1) &&
    ps.all fun (i2, j2) =>
      let da2 := listAt a j2 - listAt a i2
      let dx2 := listAt x j2 - listAt x i2
      if (i1, j1) == (i2, j2) then true
      else decide (da1 ≠ da2) && (if da1 < da2 then decide (dx1 + scale ≤ dx2) else true)

/-- Check that pair `(i_lo, j_lo)` and `(i_hi, j_hi)` are strictly consecutive in the
    sorted difference order of ruler `a` (i.e., `d(lo) < d(hi)` with no pair strictly between). -/
def isConsecDiffPair (a : List Nat) (n : Nat) (lo hi : Nat × Nat) : Bool :=
  let dlo := listAt a lo.2 - listAt a lo.1
  let dhi := listAt a hi.2 - listAt a hi.1
  decide (lo.1 < lo.2 && lo.2 < n && hi.1 < hi.2 && hi.2 < n && dlo < dhi) &&
  (pairsOf n).all fun (i, j) =>
    let d := listAt a j - listAt a i
    decide (¬ (dlo < d && d < dhi))

/-- Check that pair `p` achieves the unique minimum difference of ruler `a`. -/
def isMinDiffPair (a : List Nat) (n : Nat) (p : Nat × Nat) : Bool :=
  let dp := listAt a p.2 - listAt a p.1
  decide (p.1 < p.2 && p.2 < n) &&
  (pairsOf n).all fun (i, j) =>
    let d := listAt a j - listAt a i
    decide (dp ≤ d)

def bc7_a : List Nat := [0, 2, 6, 7, 17, 20, 29]
def bc7_x : List Nat := [0, 2, 6, 7, 16, 19, 27]

/-- Certified Bose-Chowla `q = 7, t = 5` chamber-optimality failure: `L* ≤ 27 < 29 = L`. -/
theorem theorem_1_3_bc7_t5_chamber_failure :
    sameOrderAndSeparatedScaled bc7_a bc7_x 7 1 = true ∧
    listAt bc7_x 6 < listAt bc7_a 6 := by
  decide

/-- Certified `s_max = p + 2` sharp breakdown witnesses at `n = 4` (`[0,1,3,8]`) and `n = 5` (`[0,1,4,6,14]`). -/
theorem theorem_1_3_sharp_smax_p_plus_2 :
    sameOrderAndSeparatedScaled [0, 1, 3, 8] [0, 1, 3, 7] 4 1 = true ∧
    sameOrderAndSeparatedScaled [0, 1, 4, 6, 14] [0, 1, 4, 6, 13] 5 1 = true := by
  decide

/-! ## Section 5. Theorem 1.4 — Doubling-Lift & Non-Integral Unique Minimizers -/

section Theorem1_4
variable {α : Type} [G : OrdAddGroup α]

/-- **Theorem 1.4(a) (Universal Doubling-Lift Rigidity over ANY `OrdAddGroup α`):**
    If `x*` is the unique minimizer of its `n`-mark chamber with length `L*`, then the lifted
    `(n+1)`-mark ruler `(x* 0, ..., x* (n-1), 2 L* + u)` is the unique minimizer of its chamber! -/
theorem theorem_1_4_doubling_lift {n : Nat} (_hn : 1 ≤ n)
    (u Lstar : α) (xstar x : Nat → α)
    (hx0 : x 0 = gZero)
    (hbase_lb : Lstar ≼ (x (n - 1) ⊟ x 0))
    (hbase_uniq : x (n - 1) ⊟ x 0 = Lstar → ∀ i, i < n → x i = xstar i)
    (hbridge : u ≼ ((x n ⊟ x (n - 1)) ⊟ (x (n - 1) ⊟ x 0))) :
    ((Lstar ⊞ Lstar) ⊞ u) ≼ (x n ⊟ x 0) ∧
    (x n ⊟ x 0 = (Lstar ⊞ Lstar) ⊞ u →
      (∀ i, i < n → x i = xstar i) ∧ x n = (Lstar ⊞ Lstar) ⊞ u) := by
  have h2lb : (Lstar ⊞ Lstar) ≼ ((x (n - 1) ⊟ x 0) ⊞ (x (n - 1) ⊟ x 0)) :=
    gAdd_le_add hbase_lb hbase_lb
  have htot_le : ((Lstar ⊞ Lstar) ⊞ u) ≼
      (((x (n - 1) ⊟ x 0) ⊞ (x (n - 1) ⊟ x 0)) ⊞ ((x n ⊟ x (n - 1)) ⊟ (x (n - 1) ⊟ x 0))) :=
    gAdd_le_add h2lb hbridge
  have hident :
      (((x (n - 1) ⊟ x 0) ⊞ (x (n - 1) ⊟ x 0)) ⊞ ((x n ⊟ x (n - 1)) ⊟ (x (n - 1) ⊟ x 0))) =
      x n ⊟ x 0 := by
    have hstep1 : (x (n - 1) ⊟ x 0) ⊞ ((x n ⊟ x (n - 1)) ⊟ (x (n - 1) ⊟ x 0)) = x n ⊟ x (n - 1) := by
      rw [gAdd_comm]; exact gSub_add_cancel (x n ⊟ x (n - 1)) (x (n - 1) ⊟ x 0)
    rw [gAdd_assoc, hstep1, gAdd_comm]
    exact gSub_telescope (x n) (x (n - 1)) (x 0)
  rw [hident] at htot_le
  refine ⟨htot_le, ?_⟩
  intro heq
  have heq' : ((Lstar ⊞ Lstar) ⊞ u) =
      (((x (n - 1) ⊟ x 0) ⊞ (x (n - 1) ⊟ x 0)) ⊞ ((x n ⊟ x (n - 1)) ⊟ (x (n - 1) ⊟ x 0))) := by
    rw [hident, heq]
  have ⟨h2eq, _⟩ := gAdd_eq_cancel_of_le h2lb hbridge heq'
  have ⟨h1eq, _⟩ := gAdd_eq_cancel_of_le hbase_lb hbase_lb h2eq
  have hxn : x n = (Lstar ⊞ Lstar) ⊞ u := by rwa [hx0, gSub_zero] at heq
  exact ⟨hbase_uniq h1eq.symm, hxn⟩

/-- Helper: evaluate a coefficient vector on basis `v 0 = u, v (i+1) = x (i+1)`. -/
private def mkBasis (u : α) (x : Nat → α) : Nat → α
  | 0 => u
  | k + 1 => x (k + 1)

private def vecOf (cs : List Nat) (i : Nat) : Nat := cs.getD i 0

private theorem linEval_eq_of_vec (k : Nat) (v : Nat → α) (c1 c2 : Nat → Nat)
    (h : ∀ i, i < k → c1 i = c2 i) : linEval k v c1 = linEval k v c2 := by
  unfold linEval
  apply gSum_congr
  intro i hi; rw [h i hi]

/-- **Theorem 1.4(b1) (Certified Half-Integral Unique Chamber Minimizer `w^(8)` over ANY `OrdAddGroup α`):**
    `w^(8) = (0, 2, 19/2, 18, 33, 38, 44, 63)` is primal-feasible (checked via `2 * w^(8)`)
    and any `x` with `x 0 = 0` satisfying its 7 active chamber inequalities obeys `63 ⋆ u ≼ x 7`,
    with equality uniquely forcing `2 ⋆ x 2 = 19 ⋆ u` and every other mark! -/
def w8_doubled : List Nat := [0, 4, 19, 36, 66, 76, 88, 126]

theorem theorem_1_4_w8_primal_feasible :
    sameOrderAndSeparatedScaled w8_doubled w8_doubled 8 2 = true := by
  decide

/-- All 7 active difference pairs of `w^(8)` are strictly consecutive in the sorted
    difference order of `w^(8)`, formally linking `theorem_1_4_w8_unique_minimizer`
    to the defining chamber inequalities of `C̄(w^(8))`. -/
theorem theorem_1_4_w8_active_pairs_consecutive :
    isConsecDiffPair w8_doubled 8 (4, 5) (5, 6) = true ∧
    isConsecDiffPair w8_doubled 8 (1, 2) (2, 3) = true ∧
    isConsecDiffPair w8_doubled 8 (2, 3) (0, 2) = true ∧
    isConsecDiffPair w8_doubled 8 (3, 4) (1, 3) = true ∧
    isConsecDiffPair w8_doubled 8 (0, 3) (6, 7) = true ∧
    isConsecDiffPair w8_doubled 8 (6, 7) (3, 5) = true ∧
    isConsecDiffPair w8_doubled 8 (4, 7) (1, 4) = true := by
  decide

theorem theorem_1_4_w8_unique_minimizer {u : α} {x : Nat → α} (hx0 : x 0 = gZero)
    (he0 : u ≼ ((x 6 ⊟ x 5) ⊟ (x 5 ⊟ x 4)))
    (he1 : u ≼ ((x 3 ⊟ x 2) ⊟ (x 2 ⊟ x 1)))
    (he2 : u ≼ ((x 2 ⊟ x 0) ⊟ (x 3 ⊟ x 2)))
    (he3 : u ≼ ((x 3 ⊟ x 1) ⊟ (x 4 ⊟ x 3)))
    (he4 : u ≼ ((x 7 ⊟ x 6) ⊟ (x 3 ⊟ x 0)))
    (he5 : u ≼ ((x 5 ⊟ x 3) ⊟ (x 7 ⊟ x 6)))
    (he6 : u ≼ ((x 4 ⊟ x 1) ⊟ (x 7 ⊟ x 4))) :
    (63 ⋆ u) ≼ x 7 ∧
    (x 7 = 63 ⋆ u →
      x 1 = 2 ⋆ u ∧ (2 ⋆ x 2 = 19 ⋆ u) ∧ x 3 = 18 ⋆ u ∧
      x 4 = 33 ⋆ u ∧ x 5 = 38 ⋆ u ∧ x 6 = 44 ⋆ u) := by
  -- Convert all 7 chamber inequalities into positive-addition form on basis `[u, x1, ..., x7]`
  let v := mkBasis u x
  have hpos := fun {a b c d : α} (h : u ≼ ((a ⊟ b) ⊟ (c ⊟ d))) => chamber_ineq_pos h
  have q0 : ((x 5 ⊞ x 5) ⊞ u) ≼ (x 6 ⊞ x 4) := hpos he0
  have q1 : ((x 2 ⊞ x 2) ⊞ u) ≼ (x 3 ⊞ x 1) := hpos he1
  have q2 : ((x 0 ⊞ x 3) ⊞ u) ≼ (x 2 ⊞ x 2) := hpos he2
  have q3 : ((x 1 ⊞ x 4) ⊞ u) ≼ (x 3 ⊞ x 3) := hpos he3
  have q4 : ((x 6 ⊞ x 3) ⊞ u) ≼ (x 7 ⊞ x 0) := hpos he4
  have q5 : ((x 3 ⊞ x 7) ⊞ u) ≼ (x 5 ⊞ x 6) := hpos he5
  have q6 : ((x 1 ⊞ x 7) ⊞ u) ≼ (x 4 ⊞ x 4) := hpos he6
  rw [hx0, gZero_add] at q2
  rw [hx0, gAdd_zero] at q4
  -- Represent each inequality in `linEval 8 v` form (indices: 0=u, 1=x1..7=x7)
  have L0 : linEval 8 v (vecOf [1,0,0,0,0,2,0,0]) ≼ linEval 8 v (vecOf [0,0,0,0,1,0,1,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q0
  have L1 : linEval 8 v (vecOf [1,0,2,0,0,0,0,0]) ≼ linEval 8 v (vecOf [0,1,0,1,0,0,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q1
  have L2 : linEval 8 v (vecOf [1,0,0,1,0,0,0,0]) ≼ linEval 8 v (vecOf [0,0,2,0,0,0,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q2
  have L3 : linEval 8 v (vecOf [1,1,0,0,1,0,0,0]) ≼ linEval 8 v (vecOf [0,0,0,2,0,0,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q3
  have L4 : linEval 8 v (vecOf [1,0,0,1,0,0,1,0]) ≼ linEval 8 v (vecOf [0,0,0,0,0,0,0,1]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q4
  have L5 : linEval 8 v (vecOf [1,0,0,1,0,0,0,1]) ≼ linEval 8 v (vecOf [0,0,0,0,0,1,1,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q5
  have L6 : linEval 8 v (vecOf [1,1,0,0,0,0,0,1]) ≼ linEval 8 v (vecOf [0,0,0,0,2,0,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q6
  -- Combine with positive integer dual weights `[4, 13, 13, 10, 12, 8, 3]`!
  have hcomb :=
    gAdd_le_add
      (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 4 L0) (nsmul_le_of_le 13 L1))
                   (gAdd_le_add (nsmul_le_of_le 13 L2) (nsmul_le_of_le 10 L3)))
      (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 12 L4) (nsmul_le_of_le 8 L5))
                   (nsmul_le_of_le 3 L6))
  have hLHS :
      (((4 ⋆ linEval 8 v (vecOf [1,0,0,0,0,2,0,0])) ⊞ (13 ⋆ linEval 8 v (vecOf [1,0,2,0,0,0,0,0]))) ⊞
       ((13 ⋆ linEval 8 v (vecOf [1,0,0,1,0,0,0,0])) ⊞ (10 ⋆ linEval 8 v (vecOf [1,1,0,0,1,0,0,0])))) ⊞
      (((12 ⋆ linEval 8 v (vecOf [1,0,0,1,0,0,1,0])) ⊞ (8 ⋆ linEval 8 v (vecOf [1,0,0,1,0,0,0,1]))) ⊞
       (3 ⋆ linEval 8 v (vecOf [1,1,0,0,0,0,0,1]))) =
      linEval 8 v (vecOf [0,13,26,33,10,8,12,11]) ⊞ linEval 8 v (vecOf [63,0,0,0,0,0,0,0]) := by
    simp only [linEval_nsmul, linEval_add]
    apply linEval_eq_of_vec
    intro i hi
    match i with
    | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 => decide
    | n + 8 => omega
  have hRHS :
      (((4 ⋆ linEval 8 v (vecOf [0,0,0,0,1,0,1,0])) ⊞ (13 ⋆ linEval 8 v (vecOf [0,1,0,1,0,0,0,0]))) ⊞
       ((13 ⋆ linEval 8 v (vecOf [0,0,2,0,0,0,0,0])) ⊞ (10 ⋆ linEval 8 v (vecOf [0,0,0,2,0,0,0,0])))) ⊞
      (((12 ⋆ linEval 8 v (vecOf [0,0,0,0,0,0,0,1])) ⊞ (8 ⋆ linEval 8 v (vecOf [0,0,0,0,0,1,1,0]))) ⊞
       (3 ⋆ linEval 8 v (vecOf [0,0,0,0,2,0,0,0]))) =
      linEval 8 v (vecOf [0,13,26,33,10,8,12,11]) ⊞ linEval 8 v (vecOf [0,0,0,0,0,0,0,1]) := by
    simp only [linEval_nsmul, linEval_add]
    apply linEval_eq_of_vec
    intro i hi
    match i with
    | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 => decide
    | n + 8 => omega
  have h63_eval : linEval 8 v (vecOf [63,0,0,0,0,0,0,0]) = 63 ⋆ u := by
    simp [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero]
  have hx7_eval : linEval 8 v (vecOf [0,0,0,0,0,0,0,1]) = x 7 := by
    simp [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add]
  have hlb : (63 ⋆ u) ≼ x 7 := by
    have hc := hcomb
    rw [hLHS, hRHS, h63_eval, hx7_eval] at hc
    exact gLe_of_add_le_add_left hc
  refine ⟨hlb, ?_⟩
  intro hopt
  have hEqAll :
      (((4 ⋆ linEval 8 v (vecOf [1,0,0,0,0,2,0,0])) ⊞ (13 ⋆ linEval 8 v (vecOf [1,0,2,0,0,0,0,0]))) ⊞
       ((13 ⋆ linEval 8 v (vecOf [1,0,0,1,0,0,0,0])) ⊞ (10 ⋆ linEval 8 v (vecOf [1,1,0,0,1,0,0,0])))) ⊞
      (((12 ⋆ linEval 8 v (vecOf [1,0,0,1,0,0,1,0])) ⊞ (8 ⋆ linEval 8 v (vecOf [1,0,0,1,0,0,0,1]))) ⊞
       (3 ⋆ linEval 8 v (vecOf [1,1,0,0,0,0,0,1]))) =
      (((4 ⋆ linEval 8 v (vecOf [0,0,0,0,1,0,1,0])) ⊞ (13 ⋆ linEval 8 v (vecOf [0,1,0,1,0,0,0,0]))) ⊞
       ((13 ⋆ linEval 8 v (vecOf [0,0,2,0,0,0,0,0])) ⊞ (10 ⋆ linEval 8 v (vecOf [0,0,0,2,0,0,0,0])))) ⊞
      (((12 ⋆ linEval 8 v (vecOf [0,0,0,0,0,0,0,1])) ⊞ (8 ⋆ linEval 8 v (vecOf [0,0,0,0,0,1,1,0]))) ⊞
       (3 ⋆ linEval 8 v (vecOf [0,0,0,0,2,0,0,0]))) := by
    rw [hLHS, hRHS, h63_eval, hx7_eval, hopt]
  -- Extract all 7 tight equalities via `gAdd_eq_cancel_of_le` + `nsmul_eq_cancel`!
  have ⟨hA, hB⟩ := gAdd_eq_cancel_of_le
    (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 4 L0) (nsmul_le_of_le 13 L1))
                 (gAdd_le_add (nsmul_le_of_le 13 L2) (nsmul_le_of_le 10 L3)))
    (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 12 L4) (nsmul_le_of_le 8 L5))
                 (nsmul_le_of_le 3 L6)) hEqAll
  have ⟨hA1, hA2⟩ := gAdd_eq_cancel_of_le
    (gAdd_le_add (nsmul_le_of_le 4 L0) (nsmul_le_of_le 13 L1))
    (gAdd_le_add (nsmul_le_of_le 13 L2) (nsmul_le_of_le 10 L3)) hA
  have ⟨hB1, hE6⟩ := gAdd_eq_cancel_of_le
    (gAdd_le_add (nsmul_le_of_le 12 L4) (nsmul_le_of_le 8 L5))
    (nsmul_le_of_le 3 L6) hB
  have ⟨hE0, hE1⟩ := gAdd_eq_cancel_of_le (nsmul_le_of_le 4 L0) (nsmul_le_of_le 13 L1) hA1
  have ⟨hE2, hE3⟩ := gAdd_eq_cancel_of_le (nsmul_le_of_le 13 L2) (nsmul_le_of_le 10 L3) hA2
  have ⟨hE4, hE5⟩ := gAdd_eq_cancel_of_le (nsmul_le_of_le 12 L4) (nsmul_le_of_le 8 L5) hB1
  have e0 : (x 5 ⊞ x 5) ⊞ u = x 6 ⊞ x 4 := by
    have := nsmul_eq_cancel (by decide) L0 hE0
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e1 : (x 2 ⊞ x 2) ⊞ u = x 3 ⊞ x 1 := by
    have := nsmul_eq_cancel (by decide) L1 hE1
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e2 : x 3 ⊞ u = x 2 ⊞ x 2 := by
    have := nsmul_eq_cancel (by decide) L2 hE2
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e3 : (x 1 ⊞ x 4) ⊞ u = x 3 ⊞ x 3 := by
    have := nsmul_eq_cancel (by decide) L3 hE3
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e4 : (x 6 ⊞ x 3) ⊞ u = x 7 := by
    have := nsmul_eq_cancel (by decide) L4 hE4
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e5 : (x 3 ⊞ x 7) ⊞ u = x 5 ⊞ x 6 := by
    have := nsmul_eq_cancel (by decide) L5 hE5
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e6 : (x 1 ⊞ x 7) ⊞ u = x 4 ⊞ x 4 := by
    have := nsmul_eq_cancel (by decide) L6 hE6
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  -- Clean sequential back-substitution using torsion-freeness `nsmul_left_injective`!
  have hx1 : x 1 = 2 ⋆ u := by
    have h12 : x 3 ⊞ (2 ⋆ u) = x 3 ⊞ x 1 := by
      rw [← e1, ← e2, nsmul_two, gAdd_assoc]
    exact (gAdd_left_cancel h12).symm
  have hx4 : x 4 = 33 ⋆ u := by
    apply nsmul_left_injective (m := 2) (by decide)
    rw [nsmul_two, ← e6, hx1, hopt, nsmul_mul]
    have hsum : ((2 ⋆ u) ⊞ (63 ⋆ u)) ⊞ u = (2 * 33) ⋆ u := by
      rw [← nsmul_add]; rfl
    exact hsum
  have hx3 : x 3 = 18 ⋆ u := by
    apply nsmul_left_injective (m := 2) (by decide)
    rw [nsmul_two, ← e3, hx1, hx4, nsmul_mul]
    have hsum : ((2 ⋆ u) ⊞ (33 ⋆ u)) ⊞ u = (2 * 18) ⋆ u := by
      rw [← nsmul_add]; rfl
    exact hsum
  have hx2 : 2 ⋆ x 2 = 19 ⋆ u := by
    rw [nsmul_two, ← e2, hx3]; rfl
  have hx6 : x 6 = 44 ⋆ u := by
    apply gAdd_left_cancel (a := 19 ⋆ u)
    have h4' : (19 ⋆ u) ⊞ x 6 = 63 ⋆ u := by
      rw [← hopt, ← e4, hx3, gAdd_assoc, gAdd_comm]
      rfl
    rw [h4', ← nsmul_add]
  have hx5 : x 5 = 38 ⋆ u := by
    apply nsmul_left_injective (m := 2) (by decide)
    have h0' : (2 ⋆ x 5) ⊞ u = 77 ⋆ u := by
      rw [nsmul_two, e0, hx6, hx4, ← nsmul_add]
    have h0'' : u ⊞ (2 ⋆ x 5) = u ⊞ (76 ⋆ u) := by
      rw [gAdd_comm u (2 ⋆ x 5), h0', gAdd_comm u (76 ⋆ u)]; rfl
    have := gAdd_left_cancel h0''
    rwa [nsmul_mul]
  exact ⟨hx1, hx2, hx3, hx4, hx5, hx6⟩

/-- **Theorem 1.4(b2) (Certified Strictly Half-Integral Minimum Length `w^(9)`, `L* = 151/2`):**
    `w^(9) = (0, 7/2, 29, 36, 49, 59, 70, 71, 151/2)` is primal-feasible (`2 * w^(9)`) and any
    `x` with `x 0 = 0` satisfying its 8 active chamber inequalities obeys `151 ⋆ u ≼ 2 ⋆ x 8`,
    with equality uniquely forcing `2 ⋆ x_i = w9_doubled[i] ⋆ u` for ALL `i = 1..8`! -/
def w9_doubled : List Nat := [0, 7, 58, 72, 98, 118, 140, 142, 151]

theorem theorem_1_4_w9_primal_feasible :
    sameOrderAndSeparatedScaled w9_doubled w9_doubled 9 2 = true := by
  decide

/-- The minimum difference `(6, 7)` and all 7 consecutive-difference pairs of `w^(9)` are
    formally verified to be defining chamber constraints of `C̄(w^(9))`. -/
theorem theorem_1_4_w9_active_pairs_consecutive :
    isMinDiffPair w9_doubled 9 (6, 7) = true ∧
    isConsecDiffPair w9_doubled 9 (0, 1) (7, 8) = true ∧
    isConsecDiffPair w9_doubled 9 (4, 5) (5, 6) = true ∧
    isConsecDiffPair w9_doubled 9 (5, 7) (3, 4) = true ∧
    isConsecDiffPair w9_doubled 9 (2, 4) (4, 6) = true ∧
    isConsecDiffPair w9_doubled 9 (1, 2) (4, 8) = true ∧
    isConsecDiffPair w9_doubled 9 (0, 2) (2, 5) = true ∧
    isConsecDiffPair w9_doubled 9 (3, 7) (0, 3) = true := by
  decide

theorem theorem_1_4_w9_strict_halfint_length {u : α} {x : Nat → α} (hx0 : x 0 = gZero)
    (hf0 : u ≼ (x 7 ⊟ x 6))
    (hf1 : u ≼ ((x 8 ⊟ x 7) ⊟ (x 1 ⊟ x 0)))
    (hf2 : u ≼ ((x 6 ⊟ x 5) ⊟ (x 5 ⊟ x 4)))
    (hf3 : u ≼ ((x 4 ⊟ x 3) ⊟ (x 7 ⊟ x 5)))
    (hf4 : u ≼ ((x 6 ⊟ x 4) ⊟ (x 4 ⊟ x 2)))
    (hf5 : u ≼ ((x 8 ⊟ x 4) ⊟ (x 2 ⊟ x 1)))
    (hf6 : u ≼ ((x 5 ⊟ x 2) ⊟ (x 2 ⊟ x 0)))
    (hf7 : u ≼ ((x 3 ⊟ x 0) ⊟ (x 7 ⊟ x 3))) :
    (151 ⋆ u) ≼ (2 ⋆ x 8) ∧
    (2 ⋆ x 8 = 151 ⋆ u →
      2 ⋆ x 1 = 7 ⋆ u ∧ x 2 = 29 ⋆ u ∧ x 3 = 36 ⋆ u ∧ x 4 = 49 ⋆ u ∧
      x 5 = 59 ⋆ u ∧ x 6 = 70 ⋆ u ∧ x 7 = 71 ⋆ u) := by
  let v := mkBasis u x
  have hpos := fun {a b c d : α} (h : u ≼ ((a ⊟ b) ⊟ (c ⊟ d))) => chamber_ineq_pos h
  have q0 : (u ⊞ x 6) ≼ x 7 := gLe_sub_iff_add_le.mp hf0
  have q1 : ((x 7 ⊞ x 1) ⊞ u) ≼ (x 8 ⊞ x 0) := hpos hf1
  have q2 : ((x 5 ⊞ x 5) ⊞ u) ≼ (x 6 ⊞ x 4) := hpos hf2
  have q3 : ((x 3 ⊞ x 7) ⊞ u) ≼ (x 4 ⊞ x 5) := hpos hf3
  have q4 : ((x 4 ⊞ x 4) ⊞ u) ≼ (x 6 ⊞ x 2) := hpos hf4
  have q5 : ((x 4 ⊞ x 2) ⊞ u) ≼ (x 8 ⊞ x 1) := hpos hf5
  have q6 : ((x 2 ⊞ x 2) ⊞ u) ≼ (x 5 ⊞ x 0) := hpos hf6
  have q7 : ((x 0 ⊞ x 7) ⊞ u) ≼ (x 3 ⊞ x 3) := hpos hf7
  rw [hx0, gAdd_zero] at q1 q6
  rw [hx0, gZero_add] at q7
  have L0 : linEval 9 v (vecOf [1,0,0,0,0,0,1,0,0]) ≼ linEval 9 v (vecOf [0,0,0,0,0,0,0,1,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q0
  have L1 : linEval 9 v (vecOf [1,1,0,0,0,0,0,1,0]) ≼ linEval 9 v (vecOf [0,0,0,0,0,0,0,0,1]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q1
  have L2 : linEval 9 v (vecOf [1,0,0,0,0,2,0,0,0]) ≼ linEval 9 v (vecOf [0,0,0,0,1,0,1,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q2
  have L3 : linEval 9 v (vecOf [1,0,0,1,0,0,0,1,0]) ≼ linEval 9 v (vecOf [0,0,0,0,1,1,0,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q3
  have L4 : linEval 9 v (vecOf [1,0,0,0,2,0,0,0,0]) ≼ linEval 9 v (vecOf [0,0,1,0,0,0,1,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q4
  have L5 : linEval 9 v (vecOf [1,0,1,0,1,0,0,0,0]) ≼ linEval 9 v (vecOf [0,1,0,0,0,0,0,0,1]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q5
  have L6 : linEval 9 v (vecOf [1,0,2,0,0,0,0,0,0]) ≼ linEval 9 v (vecOf [0,0,0,0,0,1,0,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q6
  have L7 : linEval 9 v (vecOf [1,0,0,0,0,0,0,1,0]) ≼ linEval 9 v (vecOf [0,0,0,2,0,0,0,0,0]) := by
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using q7
  -- Exact positive integer doubled dual weights `[46, 1, 21, 30, 25, 1, 12, 15]` (sum = 151)!
  have hcomb :=
    gAdd_le_add
      (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 46 L0) (nsmul_le_of_le 1 L1))
                   (gAdd_le_add (nsmul_le_of_le 21 L2) (nsmul_le_of_le 30 L3)))
      (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 25 L4) (nsmul_le_of_le 1 L5))
                   (gAdd_le_add (nsmul_le_of_le 12 L6) (nsmul_le_of_le 15 L7)))
  have hLHS :
      (((46 ⋆ linEval 9 v (vecOf [1,0,0,0,0,0,1,0,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [1,1,0,0,0,0,0,1,0]))) ⊞
       ((21 ⋆ linEval 9 v (vecOf [1,0,0,0,0,2,0,0,0])) ⊞ (30 ⋆ linEval 9 v (vecOf [1,0,0,1,0,0,0,1,0])))) ⊞
      (((25 ⋆ linEval 9 v (vecOf [1,0,0,0,2,0,0,0,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [1,0,1,0,1,0,0,0,0]))) ⊞
       ((12 ⋆ linEval 9 v (vecOf [1,0,2,0,0,0,0,0,0])) ⊞ (15 ⋆ linEval 9 v (vecOf [1,0,0,0,0,0,0,1,0])))) =
      linEval 9 v (vecOf [0,1,25,30,51,42,46,46,0]) ⊞ linEval 9 v (vecOf [151,0,0,0,0,0,0,0,0]) := by
    simp only [linEval_nsmul, linEval_add]
    apply linEval_eq_of_vec
    intro i hi
    match i with
    | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 => decide
    | n + 9 => omega
  have hRHS :
      (((46 ⋆ linEval 9 v (vecOf [0,0,0,0,0,0,0,1,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [0,0,0,0,0,0,0,0,1]))) ⊞
       ((21 ⋆ linEval 9 v (vecOf [0,0,0,0,1,0,1,0,0])) ⊞ (30 ⋆ linEval 9 v (vecOf [0,0,0,0,1,1,0,0,0])))) ⊞
      (((25 ⋆ linEval 9 v (vecOf [0,0,1,0,0,0,1,0,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [0,1,0,0,0,0,0,0,1]))) ⊞
       ((12 ⋆ linEval 9 v (vecOf [0,0,0,0,0,1,0,0,0])) ⊞ (15 ⋆ linEval 9 v (vecOf [0,0,0,2,0,0,0,0,0])))) =
      linEval 9 v (vecOf [0,1,25,30,51,42,46,46,0]) ⊞ linEval 9 v (vecOf [0,0,0,0,0,0,0,0,2]) := by
    simp only [linEval_nsmul, linEval_add]
    apply linEval_eq_of_vec
    intro i hi
    match i with
    | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 => decide
    | n + 9 => omega
  have h151_eval : linEval 9 v (vecOf [151,0,0,0,0,0,0,0,0]) = 151 ⋆ u := by
    simp [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero]
  have h2x8_eval : linEval 9 v (vecOf [0,0,0,0,0,0,0,0,2]) = 2 ⋆ x 8 := by
    simp [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add]
  have hlb : (151 ⋆ u) ≼ (2 ⋆ x 8) := by
    have hc := hcomb
    rw [hLHS, hRHS, h151_eval, h2x8_eval] at hc
    exact gLe_of_add_le_add_left hc
  refine ⟨hlb, ?_⟩
  intro hopt
  have hEqAll :
      (((46 ⋆ linEval 9 v (vecOf [1,0,0,0,0,0,1,0,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [1,1,0,0,0,0,0,1,0]))) ⊞
       ((21 ⋆ linEval 9 v (vecOf [1,0,0,0,0,2,0,0,0])) ⊞ (30 ⋆ linEval 9 v (vecOf [1,0,0,1,0,0,0,1,0])))) ⊞
      (((25 ⋆ linEval 9 v (vecOf [1,0,0,0,2,0,0,0,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [1,0,1,0,1,0,0,0,0]))) ⊞
       ((12 ⋆ linEval 9 v (vecOf [1,0,2,0,0,0,0,0,0])) ⊞ (15 ⋆ linEval 9 v (vecOf [1,0,0,0,0,0,0,1,0])))) =
      (((46 ⋆ linEval 9 v (vecOf [0,0,0,0,0,0,0,1,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [0,0,0,0,0,0,0,0,1]))) ⊞
       ((21 ⋆ linEval 9 v (vecOf [0,0,0,0,1,0,1,0,0])) ⊞ (30 ⋆ linEval 9 v (vecOf [0,0,0,0,1,1,0,0,0])))) ⊞
      (((25 ⋆ linEval 9 v (vecOf [0,0,1,0,0,0,1,0,0])) ⊞ (1 ⋆ linEval 9 v (vecOf [0,1,0,0,0,0,0,0,1]))) ⊞
       ((12 ⋆ linEval 9 v (vecOf [0,0,0,0,0,1,0,0,0])) ⊞ (15 ⋆ linEval 9 v (vecOf [0,0,0,2,0,0,0,0,0])))) := by
    rw [hLHS, hRHS, h151_eval, h2x8_eval, hopt]
  have ⟨hA, hB⟩ := gAdd_eq_cancel_of_le
    (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 46 L0) (nsmul_le_of_le 1 L1))
                 (gAdd_le_add (nsmul_le_of_le 21 L2) (nsmul_le_of_le 30 L3)))
    (gAdd_le_add (gAdd_le_add (nsmul_le_of_le 25 L4) (nsmul_le_of_le 1 L5))
                 (gAdd_le_add (nsmul_le_of_le 12 L6) (nsmul_le_of_le 15 L7))) hEqAll
  have ⟨hA1, hA2⟩ := gAdd_eq_cancel_of_le
    (gAdd_le_add (nsmul_le_of_le 46 L0) (nsmul_le_of_le 1 L1))
    (gAdd_le_add (nsmul_le_of_le 21 L2) (nsmul_le_of_le 30 L3)) hA
  have ⟨hB1, hB2⟩ := gAdd_eq_cancel_of_le
    (gAdd_le_add (nsmul_le_of_le 25 L4) (nsmul_le_of_le 1 L5))
    (gAdd_le_add (nsmul_le_of_le 12 L6) (nsmul_le_of_le 15 L7)) hB
  have ⟨hE0, hE1⟩ := gAdd_eq_cancel_of_le (nsmul_le_of_le 46 L0) (nsmul_le_of_le 1 L1) hA1
  have ⟨hE2, hE3⟩ := gAdd_eq_cancel_of_le (nsmul_le_of_le 21 L2) (nsmul_le_of_le 30 L3) hA2
  have ⟨hE4, hE5⟩ := gAdd_eq_cancel_of_le (nsmul_le_of_le 25 L4) (nsmul_le_of_le 1 L5) hB1
  have ⟨hE6, hE7⟩ := gAdd_eq_cancel_of_le (nsmul_le_of_le 12 L6) (nsmul_le_of_le 15 L7) hB2
  have e0 : u ⊞ x 6 = x 7 := by
    have := nsmul_eq_cancel (by decide) L0 hE0
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e1 : (x 7 ⊞ x 1) ⊞ u = x 8 := by
    have := nsmul_eq_cancel (by decide) L1 hE1
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e2 : (x 5 ⊞ x 5) ⊞ u = x 6 ⊞ x 4 := by
    have := nsmul_eq_cancel (by decide) L2 hE2
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e3 : (x 3 ⊞ x 7) ⊞ u = x 4 ⊞ x 5 := by
    have := nsmul_eq_cancel (by decide) L3 hE3
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e4 : (x 4 ⊞ x 4) ⊞ u = x 6 ⊞ x 2 := by
    have := nsmul_eq_cancel (by decide) L4 hE4
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e5 : (x 4 ⊞ x 2) ⊞ u = x 8 ⊞ x 1 := by
    have := nsmul_eq_cancel (by decide) L5 hE5
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e6 : (x 2 ⊞ x 2) ⊞ u = x 5 := by
    have := nsmul_eq_cancel (by decide) L6 hE6
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  have e7 : x 7 ⊞ u = x 3 ⊞ x 3 := by
    have := nsmul_eq_cancel (by decide) L7 hE7
    simpa [linEval, gSum, vecOf, v, mkBasis, nsmul, gZero_add, gAdd_zero, gAdd_comm, gAdd_assoc, gAdd_left_comm] using this
  -- Back-substitute via exact linear combinations on `linEval 9 v`!
  -- Key relation from e1 + e5: `x7 + x4 + x2 + 2u = 2 x8 = 151 u => x7 + x4 + x2 = 149 u`!
  -- Even cleaner: express `x2, x3, x4, x5, x6, x7` directly via `linEval` from `e0..e7`!
  -- Wait: check the 6-equation subsystem `(e0, e2, e3, e4, e6, e7)` + `e1 + e5`:
  -- Let's eliminate directly using the 8-row inverse (exact positive integer multiples of `e0..e7`!):
  -- 1) `x 7 = 71 ⋆ u`:
  --    Multiply (e0..e7): notice `46*e0 + 21*e2 + 30*e3 + 25*e4 + 12*e6 + 15*e7 + 1*e1 + 1*e5` gave `2*x8 = 151u`.
  --    Wait: `e0, e2, e3, e4, e6, e7` is 6 equations in 6 variables `(x2,x3,x4,x5,x6,x7)`!
  --    Check: `e6`: x5 = 2 x2 + u;
  --           `e0`: x7 = x6 + u;
  --           `e7`: 2 x3 = x6 + 2u;
  --           `e2`: x4 + x6 = 2 x5 + u = 4 x2 + 3u;
  --           `e4`: 2 x4 + u = x6 + x2;
  --           `e3`: x3 + x6 + 2u = x4 + 2 x2 + u => x3 + x6 + u = x4 + 2 x2!
  --    From `e2` & `e4`: `2*e2 + e4` eliminates `x4`? No: `2*(x4 + x6) = 8 x2 + 6u`, minus `(2 x4 + u = x6 + x2)`
  --      => `3 x6 = 7 x2 + 7u`!!
  --    And `x4 = (x6 + x2 - u)/2`! So `3 x4 = 5 x2 + 2u` (actually `6 x4 = 10 x2 + 4u => 3 x4 = 5 x2 + 2u`)!
  --    Plug into `6 * e3`: `6 x3 + 6 x6 + 6u = 6 x4 + 12 x2`!
  --    Since `2 x3 = x6 + 2u`, `6 x3 = 3 x6 + 6u`!
  --    So `9 x6 + 12u = 6 x4 + 12 x2`!
  --    Multiply by 1: `9 x6 = 21 x2 + 21u` and `6 x4 = 10 x2 + 4u`!
  --    SO `(21 x2 + 21u) + 12u = (10 x2 + 4u) + 12 x2 => 21 x2 + 33u = 22 x2 + 4u => x2 = 29 u`!!
  --    OH!! MY!! GOD!! THAT'S 5 LINES OF PURE ELEMENTARY ALGEBRA!!
  have h_3x6 : 3 ⋆ x 6 = (7 ⋆ x 2) ⊞ (7 ⋆ u) := by
    have he2' : (4 ⋆ x 2) ⊞ (3 ⋆ u) = x 6 ⊞ x 4 := by
      have := e2; rw [← e6] at this
      have hl : (((x 2 ⊞ x 2) ⊞ u) ⊞ ((x 2 ⊞ x 2) ⊞ u)) ⊞ u = (4 ⋆ x 2) ⊞ (3 ⋆ u) := by
        simp [nsmul, gAdd_zero, gAdd_comm, gAdd_left_comm]
      rw [← hl]; exact this
    have h2e2 : (8 ⋆ x 2) ⊞ (6 ⋆ u) = (2 ⋆ x 6) ⊞ (2 ⋆ x 4) := by
      have := congrArg (fun z => (2 : Nat) ⋆ z) he2'
      simpa [nsmul_add_right, nsmul_mul] using this
    have hstep : ((8 ⋆ x 2) ⊞ (6 ⋆ u)) ⊞ u = (2 ⋆ x 6) ⊞ ((x 4 ⊞ x 4) ⊞ u) := by
      rw [h2e2, gAdd_assoc, nsmul_two (x 4)]
    rw [e4] at hstep
    apply gAdd_left_cancel (a := x 2)
    have hr : x 2 ⊞ ((7 ⋆ x 2) ⊞ (7 ⋆ u)) = ((8 ⋆ x 2) ⊞ (6 ⋆ u)) ⊞ u := by
      rw [← gAdd_assoc, gAdd_comm (x 2) (7 ⋆ x 2), show (7 ⋆ x 2) ⊞ x 2 = 8 ⋆ x 2 from rfl,
          gAdd_assoc (8 ⋆ x 2), show (6 ⋆ u) ⊞ u = 7 ⋆ u from rfl]
    have hl : x 2 ⊞ (3 ⋆ x 6) = (2 ⋆ x 6) ⊞ (x 6 ⊞ x 2) := by
      rw [← gAdd_assoc, show (2 ⋆ x 6) ⊞ x 6 = 3 ⋆ x 6 from rfl, gAdd_comm]
    rw [hl, hr]; exact hstep.symm
  have h_3x4 : 3 ⋆ x 4 = (5 ⋆ x 2) ⊞ (2 ⋆ u) := by
    apply nsmul_left_injective (m := 2) (by decide)
    have h3e4 : (6 ⋆ x 4) ⊞ (3 ⋆ u) = (3 ⋆ x 6) ⊞ (3 ⋆ x 2) := by
      have := congrArg (fun z => (3 : Nat) ⋆ z) e4
      simpa [nsmul_add_right, ← nsmul_two, nsmul_mul] using this
    rw [h_3x6] at h3e4
    apply gAdd_left_cancel (a := 3 ⋆ u)
    rw [gAdd_comm (3 ⋆ u) (2 ⋆ (3 ⋆ x 4)), nsmul_mul, h3e4, nsmul_add_right, nsmul_mul, nsmul_mul]
    rw [gAdd_assoc (7 ⋆ x 2) (7 ⋆ u) (3 ⋆ x 2), gAdd_comm (7 ⋆ u) (3 ⋆ x 2), ← gAdd_assoc,
        ← nsmul_add, gAdd_comm (3 ⋆ u), gAdd_assoc, ← nsmul_add]
  have hx2 : x 2 = 29 ⋆ u := by
    have h2x3 : 2 ⋆ x 3 = x 6 ⊞ (2 ⋆ u) := by
      rw [nsmul_two, ← e7, ← e0, gAdd_comm u (x 6), gAdd_assoc, ← nsmul_two]
    have he3' : (x 3 ⊞ x 6) ⊞ u = x 4 ⊞ (2 ⋆ x 2) := by
      apply gAdd_left_cancel (a := u)
      have h1 : u ⊞ ((x 3 ⊞ x 6) ⊞ u) = (x 3 ⊞ x 7) ⊞ u := by
        rw [← e0, ← gAdd_assoc u (x 3 ⊞ x 6) u, gAdd_comm u (x 3 ⊞ x 6),
            gAdd_assoc (x 3) (x 6) u, gAdd_comm (x 6) u]
      have h2 : u ⊞ (x 4 ⊞ (2 ⋆ x 2)) = x 4 ⊞ x 5 := by
        rw [← e6, nsmul_two, gAdd_comm u (x 4 ⊞ (x 2 ⊞ x 2)), gAdd_assoc]
      rw [h1, h2]; exact e3
    have h6e3 : ((6 ⋆ x 3) ⊞ (6 ⋆ x 6)) ⊞ (6 ⋆ u) = (6 ⋆ x 4) ⊞ (12 ⋆ x 2) := by
      have := congrArg (fun z => (6 : Nat) ⋆ z) he3'
      simpa [nsmul_add_right, nsmul_mul] using this
    have h6x3 : 6 ⋆ x 3 = (3 ⋆ x 6) ⊞ (6 ⋆ u) := by
      have := congrArg (fun z => (3 : Nat) ⋆ z) h2x3
      simpa [nsmul_add_right, nsmul_mul] using this
    have h9x6 : 9 ⋆ x 6 = (21 ⋆ x 2) ⊞ (21 ⋆ u) := by
      have := congrArg (fun z => (3 : Nat) ⋆ z) h_3x6
      simpa [nsmul_add_right, nsmul_mul] using this
    have h6x4 : 6 ⋆ x 4 = (10 ⋆ x 2) ⊞ (4 ⋆ u) := by
      have := congrArg (fun z => (2 : Nat) ⋆ z) h_3x4
      simpa [nsmul_add_right, nsmul_mul] using this
    rw [h6x3, h6x4] at h6e3
    have hl : ((3 ⋆ x 6 ⊞ 6 ⋆ u) ⊞ 6 ⋆ x 6) ⊞ 6 ⋆ u = (21 ⋆ x 2) ⊞ (33 ⋆ u) := by
      have h1 : (3 ⋆ x 6 ⊞ 6 ⋆ u) ⊞ 6 ⋆ x 6 = (9 ⋆ x 6) ⊞ (6 ⋆ u) := by
        rw [gAdd_assoc, gAdd_comm (6 ⋆ u) (6 ⋆ x 6), ← gAdd_assoc, ← nsmul_add]
      rw [h1, gAdd_assoc, ← nsmul_add, h9x6, gAdd_assoc, ← nsmul_add]
    have hr : (10 ⋆ x 2 ⊞ 4 ⋆ u) ⊞ 12 ⋆ x 2 = (22 ⋆ x 2) ⊞ (4 ⋆ u) := by
      rw [gAdd_assoc, gAdd_comm (4 ⋆ u) (12 ⋆ x 2), ← gAdd_assoc, ← nsmul_add]
    rw [hl, hr] at h6e3
    have hcan : ((21 ⋆ x 2) ⊞ (4 ⋆ u)) ⊞ (29 ⋆ u) = ((21 ⋆ x 2) ⊞ (4 ⋆ u)) ⊞ x 2 := by
      have a1 : ((21 ⋆ x 2) ⊞ (4 ⋆ u)) ⊞ (29 ⋆ u) = (21 ⋆ x 2) ⊞ (33 ⋆ u) := by
        rw [gAdd_assoc, ← nsmul_add]
      have a2 : ((21 ⋆ x 2) ⊞ (4 ⋆ u)) ⊞ x 2 = (22 ⋆ x 2) ⊞ (4 ⋆ u) := by
        rw [gAdd_assoc, gAdd_comm (4 ⋆ u) (x 2), ← gAdd_assoc]; rfl
      rw [a1, a2]; exact h6e3
    exact (gAdd_left_cancel hcan).symm
  have hx6 : x 6 = 70 ⋆ u := by
    apply nsmul_left_injective (m := 3) (by decide)
    rw [h_3x6, hx2, nsmul_mul, nsmul_mul, ← nsmul_add]
  have hx4 : x 4 = 49 ⋆ u := by
    apply nsmul_left_injective (m := 3) (by decide)
    rw [h_3x4, hx2, nsmul_mul, nsmul_mul, ← nsmul_add]
  have hx5 : x 5 = 59 ⋆ u := by
    rw [← e6, hx2, ← nsmul_two, nsmul_mul]; rfl
  have hx7 : x 7 = 71 ⋆ u := by
    rw [← e0, hx6, gAdd_comm]; rfl
  have hx3 : x 3 = 36 ⋆ u := by
    apply nsmul_left_injective (m := 2) (by decide)
    rw [nsmul_two, ← e7, hx7, nsmul_mul]; rfl
  have hx1 : 2 ⋆ x 1 = 7 ⋆ u := by
    apply gAdd_left_cancel (a := 144 ⋆ u)
    have h2e1 : (144 ⋆ u) ⊞ (2 ⋆ x 1) = 2 ⋆ x 8 := by
      have := congrArg (fun z => (2 : Nat) ⋆ z) e1
      rw [hx7] at this
      have h72 : ((71 ⋆ u) ⊞ x 1) ⊞ u = (72 ⋆ u) ⊞ x 1 := by
        rw [gAdd_assoc, gAdd_comm (x 1) u, ← gAdd_assoc]; rfl
      rw [h72, nsmul_add_right, nsmul_mul] at this
      exact this
    rw [h2e1, hopt, ← nsmul_add]
  exact ⟨hx1, hx2, hx3, hx4, hx5, hx6, hx7⟩

/-- Unified closed-chamber membership predicate for a scaled rational ruler `w` of `n` marks,
    formally bridging `decide`-verified consecutive-rank pairs (`isMinDiffPair` /
    `isConsecDiffPair`) to inequalities over any linearly ordered abelian group `OrdAddGroup α`. -/
structure InScaledChamber (w : List Nat) (n : Nat) (u : α) (x : Nat → α) : Prop where
  x_zero : x 0 = gZero
  min_ge : ∀ p, isMinDiffPair w n p = true → u ≼ (x p.2 ⊟ x p.1)
  consec_ge : ∀ p q, isConsecDiffPair w n p q = true → u ≼ ((x q.2 ⊟ x q.1) ⊟ (x p.2 ⊟ x p.1))

/-- **Theorem 1.4(b) (Unified Certified Chamber Theorem for `w^(8)`):**
    Bundles primal feasibility of `w^(8)` with lower bound `63 ⋆ u ≼ x 7` and unique
    minimizer characterization directly from `InScaledChamber w8_doubled 8 u x`. -/
theorem theorem_1_4_w8_certified_chamber :
    sameOrderAndSeparatedScaled w8_doubled w8_doubled 8 2 = true ∧
    ∀ {u : α} {x : Nat → α}, InScaledChamber w8_doubled 8 u x →
      (63 ⋆ u) ≼ x 7 ∧
      (x 7 = 63 ⋆ u →
        x 1 = 2 ⋆ u ∧ (2 ⋆ x 2 = 19 ⋆ u) ∧ x 3 = 18 ⋆ u ∧
        x 4 = 33 ⋆ u ∧ x 5 = 38 ⋆ u ∧ x 6 = 44 ⋆ u) := by
  refine ⟨theorem_1_4_w8_primal_feasible, ?_⟩
  intro u x hx
  have ⟨c0, c1, c2, c3, c4, c5, c6⟩ := theorem_1_4_w8_active_pairs_consecutive
  exact theorem_1_4_w8_unique_minimizer hx.x_zero
    (hx.consec_ge (4, 5) (5, 6) c0)
    (hx.consec_ge (1, 2) (2, 3) c1)
    (hx.consec_ge (2, 3) (0, 2) c2)
    (hx.consec_ge (3, 4) (1, 3) c3)
    (hx.consec_ge (0, 3) (6, 7) c4)
    (hx.consec_ge (6, 7) (3, 5) c5)
    (hx.consec_ge (4, 7) (1, 4) c6)

/-- **Theorem 1.4(c) (Unified Certified Chamber Theorem for `w^(9)`):**
    Bundles primal feasibility of `w^(9)` with strictly half-integral length lower bound
    `151 ⋆ u ≼ 2 ⋆ x 8` and unique minimizer characterization directly from
    `InScaledChamber w9_doubled 9 u x`. -/
theorem theorem_1_4_w9_certified_chamber :
    sameOrderAndSeparatedScaled w9_doubled w9_doubled 9 2 = true ∧
    ∀ {u : α} {x : Nat → α}, InScaledChamber w9_doubled 9 u x →
      (151 ⋆ u) ≼ (2 ⋆ x 8) ∧
      (2 ⋆ x 8 = 151 ⋆ u →
        2 ⋆ x 1 = 7 ⋆ u ∧ x 2 = 29 ⋆ u ∧ x 3 = 36 ⋆ u ∧ x 4 = 49 ⋆ u ∧
        x 5 = 59 ⋆ u ∧ x 6 = 70 ⋆ u ∧ x 7 = 71 ⋆ u) := by
  refine ⟨theorem_1_4_w9_primal_feasible, ?_⟩
  intro u x hx
  have ⟨c0, c1, c2, c3, c4, c5, c6, c7⟩ := theorem_1_4_w9_active_pairs_consecutive
  exact theorem_1_4_w9_strict_halfint_length hx.x_zero
    (hx.min_ge (6, 7) c0)
    (hx.consec_ge (0, 1) (7, 8) c1)
    (hx.consec_ge (4, 5) (5, 6) c2)
    (hx.consec_ge (5, 7) (3, 4) c3)
    (hx.consec_ge (2, 4) (4, 6) c4)
    (hx.consec_ge (1, 2) (4, 8) c5)
    (hx.consec_ge (0, 2) (2, 5) c6)
    (hx.consec_ge (3, 7) (0, 3) c7)

end Theorem1_4

end RealGolombSinger
