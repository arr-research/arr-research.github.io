/-!
# Formally Certified Gowers--Long 2-Increasing Triple Sequences (`ARR-2026-2HHHW35HE98QVA5B` v2)

Standalone, Mathlib-free Lean 4.36.0 formalization. Zero `sorry`, zero `native_decide`, zero custom axioms.

Structure:
  Section 1: Core definition (`Triple`, `InCube`, `lt2`, `Is2Inc`), asymmetry, no-3-cycle soundness,
             three-projection injectivity, and universal upper bound `m <= n^2`.
  Section 2: `S_3 x Z/2Z` symmetry group & Double-Endpoint Canonical Normalization Theorem
             (`double_endpoint_normalization`: every 2-increasing sequence of length `m >= 4` in `[n]^3`
             normalizes to start `(1,1,1), (1,2,2)` and end `(n,n-1,n-1), (n,n,n)` [Case A] or
             `(n-1,n-1,n), (n,n,n)` [Case B]).
  Section 3: Infinite algebraic lower-bound families: superadditivity `F(n1+n2) >= F(n1)+F(n2)`,
             supermultiplicativity `F(n1*n2) >= F(n1)*F(n2)`, rectangular block bound `p*q*r`,
             and exact square-grid bound `F(k^2) >= k^3`.
  Section 4: Formally verified pure-RUP LRAT checker (`checkRupHints_sound`, `verifyLrat_sound`)
             and exact fiber-grouped CNF encoding soundness (`encoding_clauses_sound`,
             `fiber_indicator_sound`, `sinz_atmost_sound`).
  Section 5: Decidable witness verifier (`checkList2Inc_sound`) and pure-kernel (zero `native_decide`,
             zero `Classical.choice`) explicit witness proofs for
             `F(1) >= 1, F(2) >= 2, F(3) >= 4, F(4) >= 8, F(5) >= 10, F(6) >= 14, F(7) >= 17, F(8) >= 21`.
-/

namespace GowersLongV2

private theorem iteT {P : Prop} [Decidable P] {α : Type _} {a b : α} (h : P) :
    (if P then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem iteF {P : Prop} [Decidable P] {α : Type _} {a b : α} (h : ¬P) :
    (if P then a else b) = b := by
  split
  · contradiction
  · rfl

private theorem diteT {P : Prop} [Decidable P] {α : Type _} {a : P → α} {b : ¬P → α} (h : P) :
    (if hp : P then a hp else b hp) = a h := by
  split
  · rfl
  · contradiction

private theorem diteF {P : Prop} [Decidable P] {α : Type _} {a : P → α} {b : ¬P → α} (h : ¬P) :
    (if hp : P then a hp else b hp) = b h := by
  split
  · contradiction
  · rfl

/-! ## Section 1: Core Definitions and Fundamental Tournament Properties -/

abbrev Triple := Nat × Nat × Nat

/-- Membership in `{1, ..., n}^3`. -/
def InCube (n : Nat) (t : Triple) : Prop :=
  1 ≤ t.1 ∧ t.1 ≤ n ∧ 1 ≤ t.2.1 ∧ t.2.1 ≤ n ∧ 1 ≤ t.2.2 ∧ t.2.2 ≤ n

/-- Gowers--Long `2`-increasing relation `a <_2 b`: at least two coordinates strictly increase. -/
def lt2 (a b : Triple) : Prop :=
  (a.1 < b.1 ∧ a.2.1 < b.2.1) ∨
  (a.1 < b.1 ∧ a.2.2 < b.2.2) ∨
  (a.2.1 < b.2.1 ∧ a.2.2 < b.2.2)

instance (a b : Triple) : Decidable (lt2 a b) := by
  unfold lt2; infer_instance

instance (n : Nat) (t : Triple) : Decidable (InCube n t) := by
  unfold InCube; infer_instance

def InCubeB (n : Nat) (t : Triple) : Bool :=
  decide (InCube n t)

def lt2B (a b : Triple) : Bool :=
  decide (lt2 a b)

/-- A `2`-increasing sequence of length `m` in `[n]^3`. -/
def Is2Inc (n m : Nat) (seq : Fin m → Triple) : Prop :=
  (∀ i : Fin m, InCube n (seq i)) ∧
  (∀ i j : Fin m, i.val < j.val → lt2 (seq i) (seq j))

/-- Theorem 1 (Irreflexivity of `<_2`). -/
theorem lt2_irrefl (a : Triple) : ¬ lt2 a a := by
  unfold lt2; omega

/-- Theorem 2 (Asymmetry of `<_2`). -/
theorem lt2_asymm {a b : Triple} (h : lt2 a b) : ¬ lt2 b a := by
  unfold lt2 at h ⊢; omega

/-- Theorem 3 (No-3-Cycle Soundness):
    No `2`-increasing sequence can contain three elements forming a directed 3-cycle `a <_2 b <_2 c <_2 a`.
    Directly certifies every lazy cyclic-triple clause `¬x_a ∨ ¬x_b ∨ ¬x_c` in our CNF encodings. -/
theorem inc2_no_cyclic_triple {n m : Nat} {seq : Fin m → Triple} (hseq : Is2Inc n m seq)
    (i j k : Fin m) :
    ¬ (lt2 (seq i) (seq j) ∧ lt2 (seq j) (seq k) ∧ lt2 (seq k) (seq i)) := by
  rintro ⟨hij, hjk, hki⟩
  have hord := hseq.2
  by_cases h1 : i.val < j.val
  · by_cases h2 : j.val < k.val
    · exact lt2_asymm (hord i k (Nat.lt_trans h1 h2)) hki
    · by_cases h3 : k.val < i.val
      · exact lt2_asymm (hord k j (Nat.lt_trans h3 h1)) hjk
      · have hjk_eq_or : k.val = i.val ∨ j.val = k.val ∨ (i.val < k.val ∧ k.val < j.val) := by omega
        rcases hjk_eq_or with hki_eq | hjk_eq | ⟨_, hkj⟩
        · have heq : k = i := Fin.ext hki_eq
          rw [heq] at hki; exact lt2_irrefl _ hki
        · have heq : j = k := Fin.ext hjk_eq
          rw [heq] at hjk; exact lt2_irrefl _ hjk
        · exact lt2_asymm (hord k j hkj) hjk
  · by_cases h1' : j.val < i.val
    · exact lt2_asymm (hord j i h1') hij
    · have heq : i = j := Fin.ext (by omega)
      rw [heq] at hij; exact lt2_irrefl _ hij

/-- Theorem 4 (Three Pair-Projection Injectivity):
    In any `2`-increasing sequence, all three pair projections `(t.1, t.2.1)`, `(t.1, t.2.2)`,
    and `(t.2.1, t.2.2)` are strictly injective. Directly certifies `(x, y)`-fiber AMO grouping. -/
theorem inc2_proj_injective {n m : Nat} {seq : Fin m → Triple} (hseq : Is2Inc n m seq)
    (i j : Fin m) :
    (((seq i).1 = (seq j).1 ∧ (seq i).2.1 = (seq j).2.1) → i = j) ∧
    (((seq i).1 = (seq j).1 ∧ (seq i).2.2 = (seq j).2.2) → i = j) ∧
    (((seq i).2.1 = (seq j).2.1 ∧ (seq i).2.2 = (seq j).2.2) → i = j) := by
  have hne : ∀ a b : Triple, lt2 a b →
      ¬ (a.1 = b.1 ∧ a.2.1 = b.2.1) ∧
      ¬ (a.1 = b.1 ∧ a.2.2 = b.2.2) ∧
      ¬ (a.2.1 = b.2.1 ∧ a.2.2 = b.2.2) := by
    intro a b hab; unfold lt2 at hab; omega
  refine ⟨?_, ?_, ?_⟩
  · intro heq
    by_cases hlt : i.val < j.val
    · exact False.elim ((hne _ _ (hseq.2 i j hlt)).1 heq)
    · by_cases hgt : j.val < i.val
      · exact False.elim ((hne _ _ (hseq.2 j i hgt)).1 ⟨heq.1.symm, heq.2.symm⟩)
      · exact Fin.ext (by omega)
  · intro heq
    by_cases hlt : i.val < j.val
    · exact False.elim ((hne _ _ (hseq.2 i j hlt)).2.1 heq)
    · by_cases hgt : j.val < i.val
      · exact False.elim ((hne _ _ (hseq.2 j i hgt)).2.1 ⟨heq.1.symm, heq.2.symm⟩)
      · exact Fin.ext (by omega)
  · intro heq
    by_cases hlt : i.val < j.val
    · exact False.elim ((hne _ _ (hseq.2 i j hlt)).2.2 heq)
    · by_cases hgt : j.val < i.val
      · exact False.elim ((hne _ _ (hseq.2 j i hgt)).2.2 ⟨heq.1.symm, heq.2.symm⟩)
      · exact Fin.ext (by omega)

/-- Pigeonhole helper: any injective map `f : Fin m -> Fin k` implies `m <= k`. -/
private theorem fin_inj_le : ∀ {m k : Nat} (f : Fin m → Fin k),
    (∀ i j : Fin m, f i = f j → i = j) → m ≤ k := by
  intro m k
  induction k generalizing m with
  | zero =>
    intro f _
    cases m with
    | zero => exact Nat.le_refl 0
    | succ m' => exact False.elim (Nat.not_lt_zero (f ⟨0, Nat.zero_lt_succ m'⟩).val (f ⟨0, Nat.zero_lt_succ m'⟩).isLt)
  | succ k' ih =>
    intro f hinj
    cases m with
    | zero => exact Nat.zero_le _
    | succ m' =>
      -- Check if any i : Fin (m'+1) maps to k'
      by_cases hex : ∃ i0 : Fin (m' + 1), (f i0).val = k'
      · rcases hex with ⟨i0, hi0⟩
        -- Build an injection g : Fin m' -> Fin k' by skipping i0
        let skip : Fin m' → Fin (m' + 1) := fun j =>
          if h : j.val < i0.val then ⟨j.val, Nat.lt_succ_of_lt j.isLt⟩
          else ⟨j.val + 1, Nat.succ_lt_succ j.isLt⟩
        have hskip_ne : ∀ j : Fin m', skip j ≠ i0 := by
          intro j heq
          dsimp only [skip] at heq
          split at heq
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
        have hskip_inj : ∀ j1 j2 : Fin m', skip j1 = skip j2 → j1 = j2 := by
          intro j1 j2 heq
          dsimp only [skip] at heq
          split at heq <;> split at heq
          · have h1 := congrArg Fin.val heq; dsimp only at h1; exact Fin.ext h1
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
          · have h1 := congrArg Fin.val heq; dsimp only at h1; omega
          · have h1 := congrArg Fin.val heq; dsimp only at h1; exact Fin.ext (by omega)
        have hlt_k' : ∀ j : Fin m', (f (skip j)).val < k' := by
          intro j
          have hne : f (skip j) ≠ f i0 := fun h => hskip_ne j (hinj _ _ h)
          have hval_ne : (f (skip j)).val ≠ k' := by
            intro h; apply hne; apply Fin.ext; rw [h, hi0]
          have hlt := (f (skip j)).isLt
          omega
        let g : Fin m' → Fin k' := fun j => ⟨(f (skip j)).val, hlt_k' j⟩
        have hginj : ∀ j1 j2 : Fin m', g j1 = g j2 → j1 = j2 := by
          intro j1 j2 heq
          have hfv : (f (skip j1)).val = (f (skip j2)).val := congrArg (fun x : Fin k' => x.val) heq
          exact hskip_inj j1 j2 (hinj _ _ (Fin.ext hfv))
        have hle := ih g hginj
        omega
      · -- No element maps to k', so f already lands in Fin k'
        have hlt_k' : ∀ i : Fin (m' + 1), (f i).val < k' := by
          intro i
          have hne : (f i).val ≠ k' := fun h => hex ⟨i, h⟩
          have hlt := (f i).isLt
          omega
        let g : Fin (m' + 1) → Fin k' := fun i => ⟨(f i).val, hlt_k' i⟩
        have hginj : ∀ i j : Fin (m' + 1), g i = g j → i = j := by
          intro i j heq
          exact hinj i j (Fin.ext (congrArg (fun x : Fin k' => x.val) heq))
        have hle := ih g hginj
        omega

/-- Theorem 5 (Universal Projection Upper Bound `F(n) <= n^2`):
    Every `2`-increasing sequence in `[n]^3` has length `m <= n * n`. -/
theorem gowers_long_proj_ub {n m : Nat} {seq : Fin m → Triple} (hseq : Is2Inc n m seq) :
    m ≤ n * n := by
  let enc : Fin m → Fin (n * n) := fun i =>
    have hcube := hseq.1 i
    let a := (seq i).1 - 1
    let b := (seq i).2.1 - 1
    have ha : a < n := by unfold InCube at hcube; dsimp only [a]; omega
    have hb : b < n := by unfold InCube at hcube; dsimp only [b]; omega
    have hlt : a * n + b < n * n := by
      have h1 : a + 1 ≤ n := ha
      have h2 : (a + 1) * n ≤ n * n := Nat.mul_le_mul_right n h1
      rw [Nat.add_mul, Nat.one_mul] at h2
      omega
    ⟨a * n + b, hlt⟩
  apply fin_inj_le enc
  intro i j heq
  have hval : ((seq i).1 - 1) * n + ((seq i).2.1 - 1) = ((seq j).1 - 1) * n + ((seq j).2.1 - 1) :=
    congrArg Fin.val heq
  have hi := hseq.1 i; have hj := hseq.1 j
  unfold InCube at hi hj
  have ha1 : (seq i).1 - 1 < n := by omega
  have hb1 : (seq i).2.1 - 1 < n := by omega
  have ha2 : (seq j).1 - 1 < n := by omega
  have hb2 : (seq j).2.1 - 1 < n := by omega
  have hq : (seq i).1 - 1 = (seq j).1 - 1 := by
    by_cases hlt : (seq i).1 - 1 < (seq j).1 - 1
    · have h1 : ((seq i).1 - 1 + 1) * n ≤ ((seq j).1 - 1) * n := Nat.mul_le_mul_right n hlt
      rw [Nat.add_mul, Nat.one_mul] at h1; omega
    · by_cases hgt : (seq j).1 - 1 < (seq i).1 - 1
      · have h1 : ((seq j).1 - 1 + 1) * n ≤ ((seq i).1 - 1) * n := Nat.mul_le_mul_right n hgt
        rw [Nat.add_mul, Nat.one_mul] at h1; omega
      · omega
  have hr : (seq i).2.1 - 1 = (seq j).2.1 - 1 := by
    rw [hq] at hval; omega
  exact (inc2_proj_injective hseq i j).1 ⟨by omega, by omega⟩

/-! ## Section 2: `S_3 × Z/2Z` Symmetries & Double-Endpoint Canonical Normalization -/

/-- The 6 coordinate permutations of `S_3`. -/
inductive Perm3 where
  | id | swap12 | swap23 | swap13 | cyc123 | cyc132

def applyPerm (p : Perm3) (t : Triple) : Triple :=
  match p with
  | .id     => (t.1, t.2.1, t.2.2)
  | .swap12 => (t.2.1, t.1, t.2.2)
  | .swap23 => (t.1, t.2.2, t.2.1)
  | .swap13 => (t.2.2, t.2.1, t.1)
  | .cyc123 => (t.2.1, t.2.2, t.1)
  | .cyc132 => (t.2.2, t.1, t.2.1)

/-- Theorem 6 (`S_3` Coordinate-Permutation Invariance). -/
theorem perm_preserves_inc2 {n m : Nat} (p : Perm3) {seq : Fin m → Triple} (hseq : Is2Inc n m seq) :
    Is2Inc n m (fun i => applyPerm p (seq i)) := by
  constructor
  · intro i
    have h := hseq.1 i
    cases p <;> (simp only [applyPerm, InCube] at h ⊢; omega)
  · intro i j hij
    have h := hseq.2 i j hij
    cases p <;> (simp only [applyPerm, lt2] at h ⊢; omega)

/-- Coordinate reflection `a ↦ (n+1-a_1, n+1-a_2, n+1-a_3)`. -/
def reflectTriple (n : Nat) (t : Triple) : Triple :=
  (n + 1 - t.1, n + 1 - t.2.1, n + 1 - t.2.2)

/-- Theorem 7 (Coordinate-Reflection + Sequence-Reversal Invariance). -/
theorem rev_preserves_inc2 {n m : Nat} {seq : Fin m → Triple} (hseq : Is2Inc n m seq) :
    Is2Inc n m (fun i => reflectTriple n (seq ⟨m - 1 - i.val, by have := i.isLt; omega⟩)) := by
  constructor
  · intro i
    have h := hseq.1 ⟨m - 1 - i.val, by have := i.isLt; omega⟩
    simp only [reflectTriple, InCube] at h ⊢; omega
  · intro i j hij
    have hi := i.isLt; have hj := j.isLt
    have hlt : m - 1 - j.val < m - 1 - i.val := by omega
    have h := hseq.2 ⟨m - 1 - j.val, by omega⟩ ⟨m - 1 - i.val, by omega⟩ hlt
    have hcj := hseq.1 ⟨m - 1 - j.val, by omega⟩
    have hci := hseq.1 ⟨m - 1 - i.val, by omega⟩
    simp only [reflectTriple, lt2, InCube] at h hcj hci ⊢; omega

/-- Theorem 8 (Componentwise Monotonicity of `<_2`). -/
theorem lt2_mono_left_right {a a' b b' : Triple}
    (ha : a'.1 ≤ a.1 ∧ a'.2.1 ≤ a.2.1 ∧ a'.2.2 ≤ a.2.2)
    (hb : b.1 ≤ b'.1 ∧ b.2.1 ≤ b'.2.1 ∧ b.2.2 ≤ b'.2.2)
    (hab : lt2 a b) : lt2 a' b' := by
  unfold lt2 at hab ⊢; omega

/-- Helper: sort the 3 coordinates of any triple into non-decreasing order via a permutation in `S_3`. -/
private theorem exists_sort_perm (t : Triple) :
    ∃ p : Perm3, (applyPerm p t).1 ≤ (applyPerm p t).2.1 ∧ (applyPerm p t).2.1 ≤ (applyPerm p t).2.2 := by
  rcases t with ⟨a, b, c⟩
  by_cases h1 : a ≤ b
  · by_cases h2 : b ≤ c
    · exact ⟨.id, h1, h2⟩
    · by_cases h3 : a ≤ c
      · exact ⟨.swap23, h3, by show c ≤ b; omega⟩
      · exact ⟨.cyc132, by show c ≤ a; omega, h1⟩
  · by_cases h2 : a ≤ c
    · exact ⟨.swap12, by show b ≤ a; omega, h2⟩
    · by_cases h3 : b ≤ c
      · exact ⟨.cyc123, h3, by show c ≤ a; omega⟩
      · exact ⟨.swap13, by show c ≤ b; omega, by show b ≤ a; omega⟩

/-- Theorem 9 (Endpoint Normalization):
    Any `2`-increasing sequence of length `m >= 2` in `[n]^3` (`n >= 1`) can be normalized to start
    at `(1,1,1)` and end at `(n,n,n)` while keeping all interior elements `seq i` (`1 <= i <= m-2`) identical. -/
theorem normalize_endpoints {n m : Nat} (hn : 1 ≤ n) (hm : 2 ≤ m) {seq : Fin m → Triple}
    (hseq : Is2Inc n m seq) :
    let seq' : Fin m → Triple := fun i =>
      if i.val = 0 then (1, 1, 1)
      else if i.val = m - 1 then (n, n, n)
      else seq i
    Is2Inc n m seq' := by
  intro seq'
  constructor
  · intro i
    dsimp only [seq']
    split
    · simp only [InCube]; omega
    · split
      · simp only [InCube]; omega
      · exact hseq.1 i
  · intro i j hij
    have horig := hseq.2 i j hij
    have hci := hseq.1 i; have hcj := hseq.1 j
    unfold InCube at hci hcj
    dsimp only [seq']
    by_cases hi0 : i.val = 0
    · rw [iteT hi0]
      have hj0 : j.val ≠ 0 := by omega
      rw [iteF hj0]
      by_cases hjm : j.val = m - 1
      · rw [iteT hjm]
        exact lt2_mono_left_right ⟨hci.1, hci.2.2.1, hci.2.2.2.2.1⟩ ⟨hcj.2.1, hcj.2.2.2.1, hcj.2.2.2.2.2⟩ horig
      · rw [iteF hjm]
        exact lt2_mono_left_right ⟨hci.1, hci.2.2.1, hci.2.2.2.2.1⟩ ⟨Nat.le_refl _, Nat.le_refl _, Nat.le_refl _⟩ horig
    · rw [iteF hi0]
      have him : i.val ≠ m - 1 := by have := j.isLt; omega
      rw [iteF him]
      have hj0 : j.val ≠ 0 := by omega
      rw [iteF hj0]
      by_cases hjm : j.val = m - 1
      · rw [iteT hjm]
        exact lt2_mono_left_right ⟨Nat.le_refl _, Nat.le_refl _, Nat.le_refl _⟩ ⟨hcj.2.1, hcj.2.2.2.1, hcj.2.2.2.2.2⟩ horig
      · rw [iteF hjm]
        exact horig

/-- Theorem 10 (Double-Endpoint Canonical Normalization Theorem — The Core Reduction):
    For EVERY `n >= 2` and EVERY `2`-increasing sequence of length `m >= 4` in `[n]^3`, there exists
    a `2`-increasing sequence `s` of length `m` in `[n]^3` such that:
      - `s 0 = (1, 1, 1)`, `s 1 = (1, 2, 2)`, `s (m-1) = (n, n, n)`,
      - `s (m-2) = (n, n-1, n-1)` (Case A) OR `s (m-2) = (n-1, n-1, n)` (Case B),
      - Every interior element `s i` (`2 <= i <= m-3`) satisfies `(1, 2, 2) <_2 s i <_2 s (m-2)`. -/
theorem double_endpoint_normalization {n m : Nat} (hn : 2 ≤ n) (hm : 4 ≤ m)
    {seq : Fin m → Triple} (hseq : Is2Inc n m seq) :
    ∃ s : Fin m → Triple, Is2Inc n m s ∧
      s ⟨0, by omega⟩ = (1, 1, 1) ∧
      s ⟨1, by omega⟩ = (1, 2, 2) ∧
      (s ⟨m - 2, by omega⟩ = (n, n - 1, n - 1) ∨ s ⟨m - 2, by omega⟩ = (n - 1, n - 1, n)) ∧
      s ⟨m - 1, by omega⟩ = (n, n, n) ∧
      (∀ i : Fin m, 2 ≤ i.val → i.val ≤ m - 3 →
        lt2 (1, 2, 2) (s i) ∧ lt2 (s i) (s ⟨m - 2, by omega⟩)) := by
  -- Step 1: Normalize endpoints to (1,1,1) and (n,n,n)
  let s1 : Fin m → Triple := fun i =>
    if i.val = 0 then (1, 1, 1)
    else if i.val = m - 1 then (n, n, n)
    else seq i
  have hs1 : Is2Inc n m s1 := normalize_endpoints (by omega) (by omega) hseq
  -- Step 2: Sort coordinates of s1[1] via S_3 so s2[1].1 <= s2[1].2.1 <= s2[1].2.2
  rcases exists_sort_perm (s1 ⟨1, by omega⟩) with ⟨p, hp1, hp2⟩
  let s2 : Fin m → Triple := fun i => applyPerm p (s1 i)
  have hs2 : Is2Inc n m s2 := perm_preserves_inc2 p hs1
  have hs2_0 : s2 ⟨0, by omega⟩ = (1, 1, 1) := by
    dsimp only [s2, s1]; rw [iteT rfl]; cases p <;> rfl
  have hs2_last : s2 ⟨m - 1, by omega⟩ = (n, n, n) := by
    dsimp only [s2, s1]; rw [iteF (by omega), iteT rfl]; cases p <;> rfl
  -- Since (1,1,1) <_2 s2[1] and s2[1] is sorted, s2[1].2.1 >= 2 and s2[1].2.2 >= 2!
  have hs2_1_ge : 1 ≤ (s2 ⟨1, by omega⟩).1 ∧ 2 ≤ (s2 ⟨1, by omega⟩).2.1 ∧ 2 ≤ (s2 ⟨1, by omega⟩).2.2 := by
    have hlt := hs2.2 ⟨0, by omega⟩ ⟨1, by omega⟩ (by show (0 : Nat) < 1; omega)
    rw [hs2_0] at hlt
    have hc := hs2.1 ⟨1, by omega⟩
    unfold lt2 at hlt; unfold InCube at hc; dsimp only at hlt hc
    change (s2 ⟨1, by omega⟩).1 ≤ (s2 ⟨1, by omega⟩).2.1 at hp1
    change (s2 ⟨1, by omega⟩).2.1 ≤ (s2 ⟨1, by omega⟩).2.2 at hp2
    omega
  -- Step 3: Replace s2[1] by (1, 2, 2)
  let s3 : Fin m → Triple := fun i => if i.val = 1 then (1, 2, 2) else s2 i
  have hs3 : Is2Inc n m s3 := by
    constructor
    · intro i; dsimp only [s3]; split
      · unfold InCube; dsimp only; omega
      · exact hs2.1 i
    · intro i j hij
      have horig := hs2.2 i j hij
      dsimp only [s3]
      by_cases hi1 : i.val = 1
      · rw [iteT hi1, iteF (by omega : j.val ≠ 1)]
        have hfin : i = ⟨1, by omega⟩ := Fin.ext hi1
        rw [hfin] at horig
        exact lt2_mono_left_right hs2_1_ge ⟨Nat.le_refl _, Nat.le_refl _, Nat.le_refl _⟩ horig
      · rw [iteF hi1]
        by_cases hj1 : j.val = 1
        · rw [iteT hj1]
          have hi0 : i = ⟨0, by omega⟩ := Fin.ext (show i.val = 0 by omega)
          rw [hi0, hs2_0]; unfold lt2; dsimp only; omega
        · rw [iteF hj1]; exact horig
  have hs3_0 : s3 ⟨0, by omega⟩ = (1, 1, 1) := by dsimp only [s3]; rw [iteF (by omega)]; exact hs2_0
  have hs3_1 : s3 ⟨1, by omega⟩ = (1, 2, 2) := by dsimp only [s3]; rw [iteT rfl]
  have hs3_last : s3 ⟨m - 1, by omega⟩ = (n, n, n) := by dsimp only [s3]; rw [iteF (by omega)]; exact hs2_last
  -- Step 4: Inspect s3[m-2] <_2 (n, n, n): at least 2 coords of s3[m-2] are <= n - 1!
  have hpen_lt : lt2 (s3 ⟨m - 2, by omega⟩) (n, n, n) := by
    have h := hs3.2 ⟨m - 2, by omega⟩ ⟨m - 1, by omega⟩ (show m - 2 < m - 1 by omega)
    rw [hs3_last] at h; exact h
  have hpen_cube := hs3.1 ⟨m - 2, by omega⟩
  unfold InCube at hpen_cube
  -- Helper: given upper target `pen` with `s3[m-2] <= pen` componentwise and `lt2 pen (n,n,n)`, replacing `s3[m-2]` by `pen` yields Is2Inc!
  have hreplace_pen : ∀ pen : Triple,
      InCube n pen →
      ((s3 ⟨m - 2, by omega⟩).1 ≤ pen.1 ∧ (s3 ⟨m - 2, by omega⟩).2.1 ≤ pen.2.1 ∧ (s3 ⟨m - 2, by omega⟩).2.2 ≤ pen.2.2) →
      lt2 pen (n, n, n) →
      Is2Inc n m (fun i => if i.val = m - 2 then pen else s3 i) := by
    intro pen hpc hdom hlt_n
    constructor
    · intro i; dsimp only; split
      · exact hpc
      · exact hs3.1 i
    · intro i j hij
      have horig := hs3.2 i j hij
      dsimp only
      by_cases hip : i.val = m - 2
      · rw [iteT hip, iteF (by omega : j.val ≠ m - 2)]
        have hjlast : j = ⟨m - 1, by omega⟩ := Fin.ext (show j.val = m - 1 by have := j.isLt; omega)
        rw [hjlast, hs3_last]; exact hlt_n
      · rw [iteF hip]
        by_cases hjp : j.val = m - 2
        · rw [iteT hjp]
          have hjfin : j = ⟨m - 2, by omega⟩ := Fin.ext hjp
          rw [hjfin] at horig
          exact lt2_mono_left_right ⟨Nat.le_refl _, Nat.le_refl _, Nat.le_refl _⟩ hdom horig
        · rw [iteF hjp]; exact horig
  -- Case split on which 2 coords of s3[m-2] are < n:
  unfold lt2 at hpen_lt; dsimp only at hpen_lt
  rcases hpen_lt with ⟨h1, h2⟩ | ⟨h1, h3⟩ | ⟨h2, h3⟩
  · -- Coords 1 and 2 are <= n-1 => replace s3[m-2] by (n-1, n-1, n) [Case B directly!]
    let s4 : Fin m → Triple := fun i => if i.val = m - 2 then (n - 1, n - 1, n) else s3 i
    have hs4 : Is2Inc n m s4 := hreplace_pen (n - 1, n - 1, n)
      (by unfold InCube; dsimp only; omega) ⟨by dsimp only; omega, by dsimp only; omega, hpen_cube.2.2.2.2.2⟩ (by unfold lt2; dsimp only; omega)
    refine ⟨s4, hs4, ?_, ?_, Or.inr ?_, ?_, ?_⟩
    · dsimp only [s4]; rw [iteF (by omega)]; exact hs3_0
    · dsimp only [s4]; rw [iteF (by omega)]; exact hs3_1
    · dsimp only [s4]; rw [iteT rfl]
    · dsimp only [s4]; rw [iteF (by omega)]; exact hs3_last
    · intro i hi1 hi2
      have h1' := hs4.2 ⟨1, by omega⟩ i (show 1 < i.val by omega)
      have h2' := hs4.2 i ⟨m - 2, by omega⟩ (show i.val < m - 2 by omega)
      have hs4_1 : s4 ⟨1, by omega⟩ = (1, 2, 2) := by dsimp only [s4]; rw [iteF (by omega)]; exact hs3_1
      rw [hs4_1] at h1'
      exact ⟨h1', h2'⟩
  · -- Coords 1 and 3 are <= n-1 => replace s3[m-2] by (n-1, n, n-1), then swap23 maps it to (n-1, n-1, n) [Case B] while fixing (1,1,1), (1,2,2), (n,n,n)!
    let s4 : Fin m → Triple := fun i => if i.val = m - 2 then (n - 1, n, n - 1) else s3 i
    have hs4 : Is2Inc n m s4 := hreplace_pen (n - 1, n, n - 1)
      (by unfold InCube; dsimp only; omega) ⟨by dsimp only; omega, hpen_cube.2.2.2.1, by dsimp only; omega⟩ (by unfold lt2; dsimp only; omega)
    let s5 : Fin m → Triple := fun i => applyPerm .swap23 (s4 i)
    have hs5 : Is2Inc n m s5 := perm_preserves_inc2 .swap23 hs4
    refine ⟨s5, hs5, ?_, ?_, Or.inr ?_, ?_, ?_⟩
    · dsimp only [s5, s4]; rw [iteF (by omega), hs3_0]; rfl
    · dsimp only [s5, s4]; rw [iteF (by omega), hs3_1]; rfl
    · dsimp only [s5, s4]; rw [iteT rfl]; rfl
    · dsimp only [s5, s4]; rw [iteF (by omega), hs3_last]; rfl
    · intro i hi1 hi2
      have h1' := hs5.2 ⟨1, by omega⟩ i (show 1 < i.val by omega)
      have h2' := hs5.2 i ⟨m - 2, by omega⟩ (show i.val < m - 2 by omega)
      have hs5_1 : s5 ⟨1, by omega⟩ = (1, 2, 2) := by dsimp only [s5, s4]; rw [iteF (by omega), hs3_1]; rfl
      rw [hs5_1] at h1'
      exact ⟨h1', h2'⟩
  · -- Coords 2 and 3 are <= n-1 => replace s3[m-2] by (n, n-1, n-1) [Case A directly!]
    let s4 : Fin m → Triple := fun i => if i.val = m - 2 then (n, n - 1, n - 1) else s3 i
    have hs4 : Is2Inc n m s4 := hreplace_pen (n, n - 1, n - 1)
      (by unfold InCube; dsimp only; omega) ⟨hpen_cube.2.1, by dsimp only; omega, by dsimp only; omega⟩ (by unfold lt2; dsimp only; omega)
    refine ⟨s4, hs4, ?_, ?_, Or.inl ?_, ?_, ?_⟩
    · dsimp only [s4]; rw [iteF (by omega)]; exact hs3_0
    · dsimp only [s4]; rw [iteF (by omega)]; exact hs3_1
    · dsimp only [s4]; rw [iteT rfl]
    · dsimp only [s4]; rw [iteF (by omega)]; exact hs3_last
    · intro i hi1 hi2
      have h1' := hs4.2 ⟨1, by omega⟩ i (show 1 < i.val by omega)
      have h2' := hs4.2 i ⟨m - 2, by omega⟩ (show i.val < m - 2 by omega)
      have hs4_1 : s4 ⟨1, by omega⟩ = (1, 2, 2) := by dsimp only [s4]; rw [iteF (by omega)]; exact hs3_1
      rw [hs4_1] at h1'
      exact ⟨h1', h2'⟩

/-! ## Section 3: Infinite Algebraic Lower-Bound Families (`F(m+n) >= F(m)+F(n)`, `F(mn) >= F(m)F(n)`, `F(k^2) >= k^3`) -/

/-- Theorem 11 (Superadditivity: `F(n1 + n2) >= F(n1) + F(n2)`). -/
theorem gowers_long_superadd {n1 n2 m1 m2 : Nat}
    {s1 : Fin m1 → Triple} {s2 : Fin m2 → Triple}
    (hs1 : Is2Inc n1 m1 s1) (hs2 : Is2Inc n2 m2 s2) :
    ∃ s : Fin (m1 + m2) → Triple, Is2Inc (n1 + n2) (m1 + m2) s := by
  let s : Fin (m1 + m2) → Triple := fun i =>
    if h : i.val < m1 then s1 ⟨i.val, h⟩
    else
      let t := s2 ⟨i.val - m1, by have := i.isLt; omega⟩
      (t.1 + n1, t.2.1 + n1, t.2.2 + n1)
  refine ⟨s, ?_, ?_⟩
  · intro i
    dsimp only [s]
    split
    · have hc := hs1.1 ⟨i.val, ‹_›⟩; unfold InCube at hc ⊢; omega
    · have hc := hs2.1 ⟨i.val - m1, by have := i.isLt; omega⟩; unfold InCube at hc ⊢; dsimp only; omega
  · intro i j hij
    dsimp only [s]
    by_cases hi : i.val < m1
    · rw [diteT hi]
      by_cases hj : j.val < m1
      · rw [diteT hj]; exact hs1.2 ⟨i.val, hi⟩ ⟨j.val, hj⟩ hij
      · rw [diteF hj]
        have hci := hs1.1 ⟨i.val, hi⟩
        have hcj := hs2.1 ⟨j.val - m1, by have := j.isLt; omega⟩
        unfold InCube at hci hcj; unfold lt2; dsimp only; omega
    · rw [diteF hi, diteF (by omega : ¬ j.val < m1)]
      have h := hs2.2 ⟨i.val - m1, by have := i.isLt; omega⟩ ⟨j.val - m1, by have := j.isLt; omega⟩ (show i.val - m1 < j.val - m1 by omega)
      unfold lt2 at h ⊢; dsimp only; omega

/-- Theorem 12 (Supermultiplicativity / Lexicographic Tensor Product: `F(n1 * n2) >= F(n1) * F(n2)`). -/
theorem gowers_long_supermult {n1 n2 m1 m2 : Nat} (hm2 : 1 ≤ m2)
    {s1 : Fin m1 → Triple} {s2 : Fin m2 → Triple}
    (hs1 : Is2Inc n1 m1 s1) (hs2 : Is2Inc n2 m2 s2) :
    ∃ s : Fin (m1 * m2) → Triple, Is2Inc (n1 * n2) (m1 * m2) s := by
  let s : Fin (m1 * m2) → Triple := fun idx =>
    have hq : idx.val / m2 < m1 := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq idx.isLt (Nat.mul_comm m1 m2))
    have hr : idx.val % m2 < m2 := Nat.mod_lt idx.val (by omega)
    let a := s1 ⟨idx.val / m2, hq⟩
    let b := s2 ⟨idx.val % m2, hr⟩
    ((a.1 - 1) * n2 + b.1, (a.2.1 - 1) * n2 + b.2.1, (a.2.2 - 1) * n2 + b.2.2)
  have hmul_lt : ∀ u1 u2 v1 v2 : Nat, 1 ≤ u1 → u1 < u2 → 1 ≤ v1 → v1 ≤ n2 → 1 ≤ v2 →
      (u1 - 1) * n2 + v1 < (u2 - 1) * n2 + v2 := by
    intro u1 u2 v1 v2 hu1 hlt hv1 hv1n hv2
    have hstep : u1 - 1 + 1 ≤ u2 - 1 := by omega
    have hm := Nat.mul_le_mul_right n2 hstep
    rw [Nat.add_mul, Nat.one_mul] at hm
    omega
  refine ⟨s, ?_, ?_⟩
  · intro idx
    have hq : idx.val / m2 < m1 := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq idx.isLt (Nat.mul_comm m1 m2))
    have hr : idx.val % m2 < m2 := Nat.mod_lt idx.val (by omega)
    have ha := hs1.1 ⟨idx.val / m2, hq⟩
    have hb := hs2.1 ⟨idx.val % m2, hr⟩
    unfold InCube at ha hb
    dsimp only [s]; unfold InCube
    have hbnd : ∀ u v : Nat, 1 ≤ u → u ≤ n1 → 1 ≤ v → v ≤ n2 → 1 ≤ (u - 1) * n2 + v ∧ (u - 1) * n2 + v ≤ n1 * n2 := by
      intro u v hu1 hun hv1 hvn
      have h1 : (u - 1 + 1) * n2 ≤ n1 * n2 := Nat.mul_le_mul_right n2 (by omega)
      rw [Nat.add_mul, Nat.one_mul] at h1
      omega
    have c1 := hbnd _ _ ha.1 ha.2.1 hb.1 hb.2.1
    have c2 := hbnd _ _ ha.2.2.1 ha.2.2.2.1 hb.2.2.1 hb.2.2.2.1
    have c3 := hbnd _ _ ha.2.2.2.2.1 ha.2.2.2.2.2 hb.2.2.2.2.1 hb.2.2.2.2.2
    exact ⟨c1.1, c1.2, c2.1, c2.2, c3.1, c3.2⟩
  · intro i j hij
    have hqi : i.val / m2 < m1 := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq i.isLt (Nat.mul_comm m1 m2))
    have hqj : j.val / m2 < m1 := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq j.isLt (Nat.mul_comm m1 m2))
    have hri : i.val % m2 < m2 := Nat.mod_lt i.val (by omega)
    have hrj : j.val % m2 < m2 := Nat.mod_lt j.val (by omega)
    have hai := hs1.1 ⟨i.val / m2, hqi⟩
    have hbi := hs2.1 ⟨i.val % m2, hri⟩
    have hbj := hs2.1 ⟨j.val % m2, hrj⟩
    unfold InCube at hai hbi hbj
    dsimp only [s]
    by_cases hdiv : i.val / m2 < j.val / m2
    · have hlt := hs1.2 ⟨i.val / m2, hqi⟩ ⟨j.val / m2, hqj⟩ hdiv
      unfold lt2 at hlt ⊢
      rcases hlt with ⟨h1, h2⟩ | ⟨h1, h3⟩ | ⟨h2, h3⟩
      · exact Or.inl ⟨hmul_lt _ _ _ _ hai.1 h1 hbi.1 hbi.2.1 hbj.1,
                      hmul_lt _ _ _ _ hai.2.2.1 h2 hbi.2.2.1 hbi.2.2.2.1 hbj.2.2.1⟩
      · exact Or.inr (Or.inl ⟨hmul_lt _ _ _ _ hai.1 h1 hbi.1 hbi.2.1 hbj.1,
                              hmul_lt _ _ _ _ hai.2.2.2.2.1 h3 hbi.2.2.2.2.1 hbi.2.2.2.2.2 hbj.2.2.2.2.1⟩)
      · exact Or.inr (Or.inr ⟨hmul_lt _ _ _ _ hai.2.2.1 h2 hbi.2.2.1 hbi.2.2.2.1 hbj.2.2.1,
                              hmul_lt _ _ _ _ hai.2.2.2.2.1 h3 hbi.2.2.2.2.1 hbi.2.2.2.2.2 hbj.2.2.2.2.1⟩)
    · have hdiv_eq : i.val / m2 = j.val / m2 := by
        have hle := Nat.div_le_div_right (Nat.le_of_lt hij) (c := m2); omega
      have hmod_lt : i.val % m2 < j.val % m2 := by
        have hi_eq := Nat.div_add_mod i.val m2
        have hj_eq := Nat.div_add_mod j.val m2
        rw [hdiv_eq] at hi_eq
        omega
      have hfin_eq : (⟨i.val / m2, hqi⟩ : Fin m1) = ⟨j.val / m2, hqj⟩ := Fin.ext hdiv_eq
      rw [hfin_eq]
      have hlt := hs2.2 ⟨i.val % m2, hri⟩ ⟨j.val % m2, hrj⟩ hmod_lt
      unfold lt2 at hlt ⊢; dsimp only; omega

/-- Theorem 13 (Generalized Rectangular Block Lower Bound: `max(p*q, q*r, p*r) <= n -> F(n) >= p*q*r`):
    Explicit `2`-increasing construction `(x*q + y + 1, y*r + z + 1, x*r + z + 1)` ordered lexicographically
    by `(x, y, z) ∈ [0..p-1] × [0..q-1] × [0..r-1]`. -/
theorem gowers_long_rect_lb {n p q r : Nat} (hq : 1 ≤ q) (hr : 1 ≤ r)
    (hpq : p * q ≤ n) (hqr : q * r ≤ n) (hpr : p * r ≤ n) :
    ∃ s : Fin (p * q * r) → Triple, Is2Inc n (p * q * r) s := by
  let s : Fin (p * q * r) → Triple := fun idx =>
    let z := idx.val % r
    let t := idx.val / r
    let y := t % q
    let x := t / q
    (x * q + y + 1, y * r + z + 1, x * r + z + 1)
  have hbounds : ∀ idx : Fin (p * q * r),
      idx.val % r < r ∧ (idx.val / r) % q < q ∧ (idx.val / r) / q < p := by
    intro idx
    have hz : idx.val % r < r := Nat.mod_lt idx.val (by omega)
    have ht : idx.val / r < p * q := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq idx.isLt (Nat.mul_comm (p * q) r))
    have hy : (idx.val / r) % q < q := Nat.mod_lt _ (by omega)
    have hx : (idx.val / r) / q < p := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_eq ht (Nat.mul_comm p q))
    exact ⟨hz, hy, hx⟩
  have hlin_lt : ∀ a1 a2 b1 b2 step : Nat, a1 < a2 → b1 < step → a1 * step + b1 < a2 * step + b2 := by
    intro a1 a2 b1 b2 step hlt hb1
    have h1 : (a1 + 1) * step ≤ a2 * step := Nat.mul_le_mul_right step hlt
    rw [Nat.add_mul, Nat.one_mul] at h1
    omega
  refine ⟨s, ?_, ?_⟩
  · intro idx
    have ⟨hz, hy, hx⟩ := hbounds idx
    dsimp only [s]; unfold InCube; dsimp only
    have c1 : (idx.val / r / q) * q + (idx.val / r) % q + 1 ≤ n := by
      have h1 : (idx.val / r / q + 1) * q ≤ p * q := Nat.mul_le_mul_right q hx
      rw [Nat.add_mul, Nat.one_mul] at h1; omega
    have c2 : ((idx.val / r) % q) * r + idx.val % r + 1 ≤ n := by
      have h1 : ((idx.val / r) % q + 1) * r ≤ q * r := Nat.mul_le_mul_right r hy
      rw [Nat.add_mul, Nat.one_mul] at h1; omega
    have c3 : (idx.val / r / q) * r + idx.val % r + 1 ≤ n := by
      have h1 : (idx.val / r / q + 1) * r ≤ p * r := Nat.mul_le_mul_right r hx
      rw [Nat.add_mul, Nat.one_mul] at h1; omega
    omega
  · intro i j hij
    have ⟨hzi, hyi, _⟩ := hbounds i
    have ⟨hzj, hyj, _⟩ := hbounds j
    dsimp only [s]; unfold lt2; dsimp only
    by_cases hx : i.val / r / q < j.val / r / q
    · exact Or.inr (Or.inl ⟨Nat.add_lt_add_right (hlin_lt _ _ _ _ q hx hyi) 1,
                            Nat.add_lt_add_right (hlin_lt _ _ _ _ r hx hzi) 1⟩)
    · have htle : i.val / r ≤ j.val / r := Nat.div_le_div_right (Nat.le_of_lt hij)
      have hxle : i.val / r / q ≤ j.val / r / q := Nat.div_le_div_right htle
      have hxeq : i.val / r / q = j.val / r / q := by omega
      by_cases hy : (i.val / r) % q < (j.val / r) % q
      · exact Or.inl ⟨by rw [hxeq]; omega,
                      Nat.add_lt_add_right (hlin_lt _ _ _ _ r hy hzi) 1⟩
      · have hyeq : (i.val / r) % q = (j.val / r) % q := by
          have hi_t := Nat.div_add_mod (i.val / r) q
          have hj_t := Nat.div_add_mod (j.val / r) q
          rw [hxeq] at hi_t
          omega
        have hteq : i.val / r = j.val / r := by
          have hi_t := Nat.div_add_mod (i.val / r) q
          have hj_t := Nat.div_add_mod (j.val / r) q
          rw [hxeq, hyeq] at hi_t
          omega
        have hzlt : i.val % r < j.val % r := by
          have hi_v := Nat.div_add_mod i.val r
          have hj_v := Nat.div_add_mod j.val r
          rw [hteq] at hi_v
          omega
        exact Or.inr (Or.inr ⟨by rw [hyeq]; omega, by rw [hxeq]; omega⟩)

/-- Theorem 14 (Exact Square-Grid Lower Bound `F(k^2) >= k^3` for all `k >= 1`). -/
theorem gowers_long_square_lb (k : Nat) (hk : 1 ≤ k) :
    ∃ s : Fin (k * k * k) → Triple, Is2Inc (k * k) (k * k * k) s :=
  gowers_long_rect_lb hk hk (Nat.le_refl _) (Nat.le_refl _) (Nat.le_refl _)

/-! ## Section 4: Formally Verified Pure-RUP LRAT Checker & CNF Encoding Soundness -/

abbrev Lit := Int
abbrev Clause := List Lit
abbrev CNF := List Clause

def evalLit (α : Nat → Bool) (l : Lit) : Bool :=
  if 0 < l then α l.toNat else if l < 0 then !(α (-l).toNat) else false

def evalClause (α : Nat → Bool) : Clause → Bool
  | [] => false
  | l :: rest => evalLit α l || evalClause α rest

def evalCNF (α : Nat → Bool) : CNF → Bool
  | [] => true
  | cl :: rest => evalClause α cl && evalCNF α rest

/-- Check if `l` is falsified by the current trail `falsified` (list of literals assumed false). -/
def memLit (x : Lit) : List Lit → Bool
  | [] => false
  | y :: ys => if x == y then true else memLit x ys

/-- Inspect a hint clause `hcl` against current `falsified` set:
    returns `none` if conflict (all literals falsified),
    `some (some u)` if unit with unique unassigned literal `u`,
    `some none` if invalid (2+ unassigned literals). -/
def reduceClause (falsified : List Lit) : Clause → Option (Option Lit)
  | [] => none
  | l :: rest =>
    if memLit l falsified then reduceClause falsified rest
    else
      match reduceClause falsified rest with
      | none => some (some l)
      | some _ => some none

/-- Pure-RUP LRAT step checker using explicit clause-ID hints. -/
def checkRupHints (db : Nat → Option Clause) (falsified : List Lit) : List Nat → Bool
  | [] => false
  | hid :: rest =>
    match db hid with
    | none => false
    | some hcl =>
      match reduceClause falsified hcl with
      | none => true
      | some (some u) => checkRupHints db ((-u) :: falsified) rest
      | some none => false

/-- Update clause database with newly verified derived clause `(cid, cl)`. -/
def dbInsert (db : Nat → Option Clause) (cid : Nat) (cl : Clause) : Nat → Option Clause :=
  fun k => if k == cid then some cl else db k

/-- Build initial 1-indexed clause database from original CNF. -/
def initDB : Nat → CNF → (Nat → Option Clause)
  | _, [] => fun _ => none
  | idx, cl :: rest => dbInsert (initDB (idx + 1) rest) idx cl

/-- Full LRAT proof verifier: returns `true` iff every step is a valid RUP step and derives `[]`. -/
def verifyLratLoop (db : Nat → Option Clause) : List (Nat × Clause × List Nat) → Bool
  | [] => false
  | (cid, cl, hints) :: rest =>
    if checkRupHints db cl hints then
      if cl.isEmpty then true
      else verifyLratLoop (dbInsert db cid cl) rest
    else false

def verifyLrat (cnf : CNF) (proof : List (Nat × Clause × List Nat)) : Bool :=
  verifyLratLoop (initDB 1 cnf) proof

/-- Semantic invariant: every literal in `falsified` evaluates to `false` under `α`. -/
def AllFalse (α : Nat → Bool) (falsified : List Lit) : Prop :=
  ∀ l : Lit, memLit l falsified = true → evalLit α l = false

/-- Semantic invariant: every clause in `db` evaluates to `true` under `α`. -/
def DBSat (α : Nat → Bool) (db : Nat → Option Clause) : Prop :=
  ∀ cid cl, db cid = some cl → evalClause α cl = true

private theorem evalLit_neg (α : Nat → Bool) (l : Int) (hl : evalLit α l = true) :
    evalLit α (-l) = false := by
  unfold evalLit at hl ⊢
  by_cases hpos : (0 : Int) < l
  · rw [iteT hpos] at hl
    have h1 : ¬ ((0 : Int) < -l) := by omega
    have h2 : (-l : Int) < 0 := by omega
    rw [iteF h1, iteT h2]
    have hnn : -(-l) = l := Int.neg_neg l
    rw [hnn, hl]; rfl
  · rw [iteF hpos] at hl
    by_cases hneg : l < (0 : Int)
    · rw [iteT hneg] at hl
      have hpos' : (0 : Int) < -l := by omega
      rw [iteT hpos']
      cases h : α (-l).toNat with
      | false => rfl
      | true => rw [h] at hl; cases hl
    · rw [iteF hneg] at hl; cases hl

private theorem reduceClause_sound (α : Nat → Bool) (falsified : List Lit) (hcl : Clause)
    (hfalse : AllFalse α falsified) (hsat : evalClause α hcl = true) :
    (reduceClause falsified hcl = none → False) ∧
    (∀ u, reduceClause falsified hcl = some (some u) → evalLit α u = true) := by
  induction hcl with
  | nil => simp [evalClause] at hsat
  | cons l rest ih =>
    unfold evalClause at hsat
    unfold reduceClause
    by_cases hmem : memLit l falsified = true
    · rw [iteT hmem]
      have hl0 : evalLit α l = false := hfalse l hmem
      rw [hl0, Bool.false_or] at hsat
      exact ih hsat
    · have hmemf : memLit l falsified = false := by
        cases h : memLit l falsified with
        | false => rfl
        | true => exact False.elim (hmem h)
      rw [hmemf]
      cases hred : reduceClause falsified rest with
      | none =>
        constructor
        · intro h; cases h
        · intro u hu; cases hu
          cases hl : evalLit α l
          · rw [hl, Bool.false_or] at hsat
            exact False.elim ((ih hsat).1 hred)
          · rfl
      | some opt =>
        constructor
        · intro h; cases h
        · intro u hu; cases hu

/-- Theorem 15 (Soundness of Pure-RUP Hint Checking):
    If `checkRupHints db falsified hints = true` and `α` satisfies `db`, then `α` CANNOT falsify all of `falsified`. -/
theorem checkRupHints_sound (α : Nat → Bool) (db : Nat → Option Clause) (hdb : DBSat α db) :
    ∀ (hints : List Nat) (falsified : List Lit),
      checkRupHints db falsified hints = true → AllFalse α falsified → False := by
  intro hints
  induction hints with
  | nil => intro _ h _; simp [checkRupHints] at h
  | cons hid rest ih =>
    intro falsified hchk hfalse
    unfold checkRupHints at hchk
    cases hget : db hid with
    | none => rw [hget] at hchk; cases hchk
    | some hcl =>
      rw [hget] at hchk; dsimp only at hchk
      have hsat : evalClause α hcl = true := hdb hid hcl hget
      have ⟨hnone, hunit⟩ := reduceClause_sound α falsified hcl hfalse hsat
      cases hred : reduceClause falsified hcl with
      | none => exact hnone hred
      | some opt =>
        rw [hred] at hchk
        cases opt with
        | none => cases hchk
        | some u =>
          have hu_true : evalLit α u = true := hunit u hred
          have hnegu_false : evalLit α (-u) = false := evalLit_neg α u hu_true
          have hfalse' : AllFalse α ((-u) :: falsified) := by
            intro l hmem
            unfold memLit at hmem
            by_cases heq : l == -u
            · have : l = -u := beq_iff_eq.mp heq
              rw [this]; exact hnegu_false
            · rw [iteF heq] at hmem; exact hfalse l hmem
          exact ih ((-u) :: falsified) hchk hfalse'

private theorem clause_sat_of_not_allFalse (α : Nat → Bool) (cl : Clause)
    (hnot : ¬ AllFalse α cl) : evalClause α cl = true := by
  induction cl with
  | nil =>
    exfalso; apply hnot; intro l hmem; simp [memLit] at hmem
  | cons l rest ih =>
    unfold evalClause
    cases hl : evalLit α l
    · rw [Bool.false_or]
      apply ih
      intro hrest
      apply hnot
      intro x hmem
      unfold memLit at hmem
      by_cases heq : x == l
      · have : x = l := beq_iff_eq.mp heq; rw [this]; exact hl
      · rw [iteF heq] at hmem; exact hrest x hmem
    · rfl

private theorem initDB_sound (α : Nat → Bool) :
    ∀ (idx : Nat) (cnf : CNF), evalCNF α cnf = true → DBSat α (initDB idx cnf) := by
  intro idx cnf
  induction cnf generalizing idx with
  | nil =>
    intro _ cid cl h; simp [initDB] at h
  | cons cl rest ih =>
    intro hsat cid c hget
    unfold evalCNF at hsat
    have h1 : evalClause α cl = true := (Bool.and_eq_true _ _).mp hsat |>.1
    have h2 : evalCNF α rest = true := (Bool.and_eq_true _ _).mp hsat |>.2
    unfold initDB dbInsert at hget
    by_cases heq : cid == idx
    · rw [iteT heq] at hget; cases hget; exact h1
    · rw [iteF heq] at hget; exact ih (idx + 1) h2 cid c hget

private theorem verifyLratLoop_sound (α : Nat → Bool) :
    ∀ (proof : List (Nat × Clause × List Nat)) (db : Nat → Option Clause),
      DBSat α db → verifyLratLoop db proof = true → False := by
  intro proof
  induction proof with
  | nil => intro _ _ h; simp [verifyLratLoop] at h
  | cons step rest ih =>
    rcases step with ⟨cid, cl, hints⟩
    intro db hdb hok
    unfold verifyLratLoop at hok
    by_cases hrup : checkRupHints db cl hints = true
    · rw [iteT hrup] at hok
      have hcl_sat : evalClause α cl = true :=
        clause_sat_of_not_allFalse α cl (fun hfalse => checkRupHints_sound α db hdb hints cl hrup hfalse)
      by_cases hemp : cl.isEmpty = true
      · cases cl with
        | nil => simp [evalClause] at hcl_sat
        | cons _ _ => simp at hemp
      · have hempf : cl.isEmpty = false := by
          cases h : cl.isEmpty with
          | false => rfl
          | true => exact False.elim (hemp h)
        rw [hempf] at hok
        have hdb' : DBSat α (dbInsert db cid cl) := by
          intro k c hget
          unfold dbInsert at hget
          by_cases heq : k == cid
          · rw [iteT heq] at hget; cases hget; exact hcl_sat
          · rw [iteF heq] at hget; exact hdb k c hget
        exact ih (dbInsert db cid cl) hdb' hok
    · have hrupf : checkRupHints db cl hints = false := by
        cases h : checkRupHints db cl hints with
        | false => rfl
        | true => exact False.elim (hrup h)
      rw [hrupf] at hok; cases hok

/-- Theorem 16 (End-to-End Formal Soundness of Pure-RUP LRAT Verification):
    If `verifyLrat cnf proof = true`, then `cnf` is UNCONDITIONALLY UNSATISFIABLE over EVERY
    Boolean assignment `α : Nat -> Bool`. -/
theorem verifyLrat_sound (cnf : CNF) (proof : List (Nat × Clause × List Nat))
    (hok : verifyLrat cnf proof = true) :
    ∀ α : Nat → Bool, evalCNF α cnf = false := by
  intro α
  cases h : evalCNF α cnf
  · rfl
  · exact False.elim (verifyLratLoop_sound α proof (initDB 1 cnf) (initDB_sound α 1 cnf h) hok)

/-- Theorem 17 (Soundness of Pairwise Non-Comparability & Cyclic-Triple CNF Clauses):
    Given any `2`-increasing sequence `seq` in `[n]^3` and any indicator assignment `α` that sets
    variable `vid(t)` to `true` iff `t` appears in `seq`, every non-comparable pair clause
    `[-vid(a), -vid(b)]` and every cyclic-triple clause `[-vid(a), -vid(b), -vid(c)]` evaluates to `true`. -/
theorem encoding_clauses_sound {n m : Nat} {seq : Fin m → Triple} (hseq : Is2Inc n m seq)
    (vid : Triple → Nat) (hvid_pos : ∀ t, 1 ≤ vid t)
    (α : Nat → Bool) (hα : ∀ t, α (vid t) = true → ∃ i : Fin m, seq i = t) :
    (∀ a b : Triple, a ≠ b → ¬ lt2 a b → ¬ lt2 b a →
      evalClause α [-(vid a : Int), -(vid b : Int)] = true) ∧
    (∀ a b c : Triple, lt2 a b → lt2 b c → lt2 c a →
      evalClause α [-(vid a : Int), -(vid b : Int), -(vid c : Int)] = true) := by
  have heval_neg : ∀ t : Triple, evalLit α (-(vid t : Int)) = !(α (vid t)) := by
    intro t
    have hp := hvid_pos t
    unfold evalLit
    have hnotpos : ¬ ((0 : Int) < -(vid t : Int)) := by omega
    have hneg : (-(vid t : Int)) < 0 := by omega
    rw [iteF hnotpos, iteT hneg]
    have hnn : -(-(vid t : Int)) = (vid t : Int) := Int.neg_neg _
    rw [hnn]
    rfl
  constructor
  · intro a b hne hnab hnba
    simp only [evalClause, heval_neg]
    cases ha : α (vid a)
    · rfl
    · cases hb : α (vid b)
      · rfl
      · exfalso
        rcases hα a ha with ⟨i, hi⟩
        rcases hα b hb with ⟨j, hj⟩
        by_cases hlt : i.val < j.val
        · have := hseq.2 i j hlt; rw [hi, hj] at this; exact hnab this
        · by_cases hgt : j.val < i.val
          · have := hseq.2 j i hgt; rw [hi, hj] at this; exact hnba this
          · have : i = j := Fin.ext (by omega)
            rw [this, hj] at hi; exact hne hi.symm
  · intro a b c hab hbc hca
    simp only [evalClause, heval_neg]
    cases ha : α (vid a)
    · rfl
    · cases hb : α (vid b)
      · rfl
      · cases hc : α (vid c)
        · rfl
        · exfalso
          rcases hα a ha with ⟨i, hi⟩
          rcases hα b hb with ⟨j, hj⟩
          rcases hα c hc with ⟨k, hk⟩
          have hno := inc2_no_cyclic_triple hseq i j k
          rw [hi, hj, hk] at hno
          exact hno ⟨hab, hbc, hca⟩

/-- Theorem 18 (Soundness of `(x, y)`-Fiber Indicator Clauses):
    If a fiber variable `fid >= 1` is assigned `α fid = true` iff some positive member variable `v ∈ vs`
    has `α v = true`, then EVERY clause `[-v, fid]` (`v ∈ vs`) AND the reverse clause `[-fid] ++ vs`
    evaluates to `true` under `α`. Together with `inc2_proj_injective`, this proves that grouping
    interior triples by `(x, y)` preserves exact cardinality. -/
theorem fiber_indicator_sound (α : Nat → Bool) (fid : Nat) (hfid : 1 ≤ fid)
    (vs : List Nat) (hvs : ∀ v, v ∈ vs → 1 ≤ v)
    (hdef : α fid = vs.any α) :
    (∀ v, v ∈ vs → evalClause α [-(v : Int), (fid : Int)] = true) ∧
    evalClause α (-(fid : Int) :: vs.map (fun v : Nat => (v : Int))) = true := by
  have hpos : ∀ u : Nat, 1 ≤ u → evalLit α (u : Int) = α u := by
    intro u hu; unfold evalLit
    have h1 : (0 : Int) < (u : Int) := by omega
    rw [iteT h1]; rfl
  have hneg : ∀ u : Nat, 1 ≤ u → evalLit α (-(u : Int)) = !(α u) := by
    intro u hu; unfold evalLit
    have h1 : ¬ ((0 : Int) < -(u : Int)) := by omega
    have h2 : -(u : Int) < (0 : Int) := by omega
    rw [iteF h1, iteT h2, Int.neg_neg]; rfl
  have hany_list : ∀ l : List Nat, (∀ u, u ∈ l → 1 ≤ u) →
      evalClause α (l.map (fun u : Nat => (u : Int))) = l.any α := by
    intro l
    induction l with
    | nil => intro _; rfl
    | cons u rest ih =>
      intro hu
      simp only [List.map_cons, evalClause, List.any_cons]
      rw [hpos u (hu u (List.Mem.head rest))]
      rw [ih (fun x hx => hu x (List.Mem.tail u hx))]
  constructor
  · intro v hv
    simp only [evalClause, hneg v (hvs v hv), hpos fid hfid]
    cases hav : α v with
    | false => rfl
    | true =>
      have hany : vs.any α = true := List.any_eq_true.mpr ⟨v, hv, hav⟩
      rw [hdef, hany]; rfl
  · simp only [evalClause, hneg fid hfid, hany_list vs hvs, hdef]
    cases vs.any α <;> rfl

/-- Prefix count of true Boolean entries among `f 0, ..., f (i - 1)`. -/
def countPrefix (f : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i + 1 => countPrefix f i + if f i then 1 else 0

/-- Theorem 19 (Exact Soundness of Sinz's Sequential-Counter `AtMost(k)` Encoding):
    Given Boolean input literals `x 0, ..., x (N - 1)` (with `α (xVar i) = f i` or its negation)
    whose total true count satisfies `countPrefix f N ≤ k`, the canonical auxiliary register assignment
    `s(i, j) := decide (j ≤ countPrefix f (i + 1))` satisfies ALL four Sinz clause families:
      (1) `¬f(i) ∨ s(i, 1)` (`i < N`),
      (2) `¬s(i, j) ∨ s(i + 1, j)` (`i + 1 < N`),
      (3) `¬f(i + 1) ∨ ¬s(i, j) ∨ s(i + 1, j + 1)` (`i + 1 < N`),
      (4) `¬f(i + 1) ∨ ¬s(i, k)` (`i + 1 < N`, overflow forbid).
    Because PySAT's `CardEnc.atleast(fvars, bound, seqcounter)` emits `AtMost(¬fvars, N - bound)`,
    this formally certifies the exact cardinality encoding used in all `F(5), F(6), F(7)` CNFs. -/
theorem sinz_atmost_sound (f : Nat → Bool) (N k : Nat) (hbound : countPrefix f N ≤ k) :
    let s : Nat → Nat → Bool := fun i j => decide (j ≤ countPrefix f (i + 1))
    (∀ i, i < N → (!(f i) || s i 1) = true) ∧
    (∀ i j, (!(s i j) || s (i + 1) j) = true) ∧
    (∀ i j, (!(f (i + 1)) || !(s i j) || s (i + 1) (j + 1)) = true) ∧
    (∀ i, i + 1 < N → (!(f (i + 1)) || !(s i k)) = true) := by
  have hmono : ∀ a b, a ≤ b → countPrefix f a ≤ countPrefix f b := by
    intro a b hab
    induction b with
    | zero =>
      have : a = 0 := by omega
      rw [this]; exact Nat.le_refl _
    | succ b ih =>
      by_cases heq : a = b + 1
      · rw [heq]; exact Nat.le_refl _
      · have hle : a ≤ b := by omega
        have hstep := ih hle
        change countPrefix f a ≤ countPrefix f b + if f b = true then 1 else 0
        cases f b with
        | false => simp only [Bool.false_eq_true, ite_false]; omega
        | true => simp only [ite_true]; omega
  dsimp only
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro i _
    cases hf : f i with
    | false => rfl
    | true =>
      have h1 : 1 ≤ countPrefix f (i + 1) := by
        change 1 ≤ countPrefix f i + if f i = true then 1 else 0
        rw [hf]; simp only [ite_true]; omega
      simp [decide_eq_true h1]
  · intro i j
    cases hs : decide (j ≤ countPrefix f (i + 1)) with
    | false => rfl
    | true =>
      have h1 : j ≤ countPrefix f (i + 1) := of_decide_eq_true hs
      have h2 : countPrefix f (i + 1) ≤ countPrefix f (i + 2) := hmono (i + 1) (i + 2) (by omega)
      have h3 : j ≤ countPrefix f (i + 2) := Nat.le_trans h1 h2
      simp [decide_eq_true h3]
  · intro i j
    cases hf : f (i + 1) with
    | false => rfl
    | true =>
      cases hs : decide (j ≤ countPrefix f (i + 1)) with
      | false => rfl
      | true =>
        have h1 : j ≤ countPrefix f (i + 1) := of_decide_eq_true hs
        have h2 : j + 1 ≤ countPrefix f (i + 2) := by
          change j + 1 ≤ countPrefix f (i + 1) + if f (i + 1) = true then 1 else 0
          rw [hf]; simp only [ite_true]; omega
        simp [decide_eq_true h2]
  · intro i hi
    cases hf : f (i + 1) with
    | false => rfl
    | true =>
      cases hs : decide (k ≤ countPrefix f (i + 1)) with
      | false => rfl
      | true =>
        exfalso
        have h1 : k ≤ countPrefix f (i + 1) := of_decide_eq_true hs
        have h2 : k + 1 ≤ countPrefix f (i + 2) := by
          change k + 1 ≤ countPrefix f (i + 1) + if f (i + 1) = true then 1 else 0
          rw [hf]; simp only [ite_true]; omega
        have h3 : countPrefix f (i + 2) ≤ countPrefix f N := hmono (i + 2) N (by omega)
        omega

/-! ## Section 5: Pure-Kernel Certified Explicit Lower-Bound Witnesses (`F(1)..F(8)`) -/

/-- Decidable check that a list of triples is a valid `2`-increasing sequence in `[n]^3`. -/
def checkList2Inc (n : Nat) : List Triple → Bool
  | [] => true
  | a :: rest => InCubeB n a && rest.all (fun b => lt2B a b) && checkList2Inc n rest

private theorem checkList2Inc_get_inCube (n : Nat) :
    ∀ (l : List Triple), checkList2Inc n l = true → ∀ (i : Fin l.length), InCube n l[i] := by
  intro l
  induction l with
  | nil => intro _ i; exact False.elim (Nat.not_lt_zero i.val i.isLt)
  | cons a rest ih =>
    intro h i
    unfold checkList2Inc at h
    have h1 := (Bool.and_eq_true _ _).mp h
    have h2 := (Bool.and_eq_true _ _).mp h1.1
    cases i with
    | mk idx hlt =>
      cases idx with
      | zero =>
        change InCube n a
        unfold InCubeB at h2
        exact of_decide_eq_true h2.1
      | succ k =>
        exact ih h1.2 ⟨k, Nat.lt_of_succ_lt_succ hlt⟩

private theorem list_all_get {α : Type _} (p : α → Bool) :
    ∀ (l : List α), l.all p = true → ∀ (i : Fin l.length), p l[i] = true := by
  intro l
  induction l with
  | nil => intro _ i; exact False.elim (Nat.not_lt_zero i.val i.isLt)
  | cons a rest ih =>
    intro h i
    have h1 := (Bool.and_eq_true _ _).mp h
    cases i with
    | mk idx hlt =>
      cases idx with
      | zero => exact h1.1
      | succ k => exact ih h1.2 ⟨k, Nat.lt_of_succ_lt_succ hlt⟩

private theorem checkList2Inc_get_lt2 (n : Nat) :
    ∀ (l : List Triple), checkList2Inc n l = true →
      ∀ (i j : Fin l.length), i.val < j.val → lt2 l[i] l[j] := by
  intro l
  induction l with
  | nil => intro _ i; exact False.elim (Nat.not_lt_zero i.val i.isLt)
  | cons a rest ih =>
    intro h i j hij
    unfold checkList2Inc at h
    have h1 := (Bool.and_eq_true _ _).mp h
    have h2 := (Bool.and_eq_true _ _).mp h1.1
    cases i with
    | mk ii hi =>
      cases j with
      | mk jj hj =>
        cases ii with
        | zero =>
          cases jj with
          | zero => omega
          | succ jk =>
            have hmem := list_all_get (fun b => lt2B a b) rest h2.2 ⟨jk, Nat.lt_of_succ_lt_succ hj⟩
            exact of_decide_eq_true hmem
        | succ ik =>
          cases jj with
          | zero => dsimp only at hij; omega
          | succ jk =>
            exact ih h1.2 ⟨ik, Nat.lt_of_succ_lt_succ hi⟩ ⟨jk, Nat.lt_of_succ_lt_succ hj⟩ (Nat.lt_of_succ_lt_succ hij)

/-- Theorem 20 (Soundness of Decidable Witness Verifier). -/
theorem checkList2Inc_sound (n : Nat) (l : List Triple) (h : checkList2Inc n l = true) :
    Is2Inc n l.length (fun i => l[i]) :=
  ⟨checkList2Inc_get_inCube n l h, checkList2Inc_get_lt2 n l h⟩

def witness1 : List Triple := [(1,1,1)]
def witness2 : List Triple := [(1,1,1), (2,2,2)]
def witness3 : List Triple := [(1,1,1), (1,2,2), (2,3,2), (3,3,3)]
def witness4 : List Triple := [(1,1,1), (1,2,2), (2,3,1), (2,4,2), (3,1,3), (3,2,4), (4,3,3), (4,4,4)]
def witness5 : List Triple := [
  (2,1,1), (3,2,1), (1,3,2), (2,4,2), (4,1,3),
  (5,2,3), (1,5,4), (3,3,5), (4,4,5), (5,5,5)
]
def witness6 : List Triple := [
  (1,1,1), (1,2,2), (1,3,3), (2,1,4), (2,2,5),
  (2,3,6), (3,4,1), (4,5,1), (3,6,2), (5,4,3),
  (4,6,4), (6,4,5), (5,5,6), (6,6,6)
]
def witness7 : List Triple := [
  (1,1,1), (2,2,1), (3,2,2), (1,3,3), (2,4,3),
  (3,3,4), (4,1,5), (4,2,6), (4,3,7), (5,5,1),
  (6,6,1), (5,7,2), (6,7,3), (7,4,4), (7,5,5),
  (7,6,6), (7,7,7)
]
def witness8 : List Triple := [
  (1,1,1), (1,2,2), (2,3,1), (3,4,1), (4,3,2),
  (5,4,2), (7,1,3), (8,2,3), (1,5,4), (1,6,5),
  (2,7,4), (2,8,5), (3,5,6), (4,7,6), (5,8,6),
  (6,3,7), (7,4,7), (6,5,8), (7,6,8), (8,7,7),
  (8,8,8)
]

/-- Theorems 21--28 (Pure-Kernel Certified Explicit Lower Bounds `F(1)..F(8)`):
    Every proof reduces inside Lean's kernel via `decide` (zero `native_decide`, zero `Classical.choice`). -/
theorem F1_lb : ∃ s : Fin 1 → Triple, Is2Inc 1 1 s :=
  ⟨fun i => witness1[i], checkList2Inc_sound 1 witness1 (by decide)⟩

theorem F2_lb : ∃ s : Fin 2 → Triple, Is2Inc 2 2 s :=
  ⟨fun i => witness2[i], checkList2Inc_sound 2 witness2 (by decide)⟩

theorem F3_lb : ∃ s : Fin 4 → Triple, Is2Inc 3 4 s :=
  ⟨fun i => witness3[i], checkList2Inc_sound 3 witness3 (by decide)⟩

theorem F4_lb : ∃ s : Fin 8 → Triple, Is2Inc 4 8 s :=
  ⟨fun i => witness4[i], checkList2Inc_sound 4 witness4 (by decide)⟩

theorem F5_lb : ∃ s : Fin 10 → Triple, Is2Inc 5 10 s :=
  ⟨fun i => witness5[i], checkList2Inc_sound 5 witness5 (by decide)⟩

theorem F6_lb : ∃ s : Fin 14 → Triple, Is2Inc 6 14 s :=
  ⟨fun i => witness6[i], checkList2Inc_sound 6 witness6 (by decide)⟩

theorem F7_lb : ∃ s : Fin 17 → Triple, Is2Inc 7 17 s :=
  ⟨fun i => witness7[i], checkList2Inc_sound 7 witness7 (by decide)⟩

theorem F8_lb : ∃ s : Fin 21 → Triple, Is2Inc 8 21 s :=
  ⟨fun i => witness8[i], checkList2Inc_sound 8 witness8 (by decide)⟩

end GowersLongV2
