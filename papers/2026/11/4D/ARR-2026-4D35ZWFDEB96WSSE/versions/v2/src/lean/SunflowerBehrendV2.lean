/-
  SunflowerBehrendV2.lean
  Standalone zero-dependency Lean 4.36.0 formalization
  (0 sorry, 0 native_decide, 0 custom axioms, 0 warnings)
  for ARR-2026-4D35ZWFDEB96WSSE v2:
  Arbitrary-Dimension Z^m Behrend Sphere Rigidity & Shell Pigeonhole,
  Abbott-Hanson Sunflower-Free Supermultiplicativity over Real Set Families,
  F_2^b XOR-Matching & Two-Head Inclusion-Exclusion Cancellation, and
  Planar Semiperimeter Surplus Certificates.
-/

namespace SunflowerBehrendV2

/-! ============================================================================
    PILLAR 1: ARBITRARY-DIMENSION Z^m BEHREND SPHERE RIGIDITY & 3-AP-FREENESS
    ============================================================================ -/

/-- Exact m-dimensional integer vector Z^m (zero Mathlib). -/
inductive IntVec : Nat → Type
  | nil : IntVec 0
  | cons {m : Nat} : Int → IntVec m → IntVec (m + 1)

namespace IntVec

def vzero : (m : Nat) → IntVec m
  | 0 => nil
  | m + 1 => cons 0 (vzero m)

def vadd : {m : Nat} → IntVec m → IntVec m → IntVec m
  | 0, nil, nil => nil
  | _ + 1, cons a x, cons b y => cons (a + b) (vadd x y)

def vsub : {m : Nat} → IntVec m → IntVec m → IntVec m
  | 0, nil, nil => nil
  | _ + 1, cons a x, cons b y => cons (a - b) (vsub x y)

def vscale (c : Int) : {m : Nat} → IntVec m → IntVec m
  | 0, nil => nil
  | _ + 1, cons a x => cons (c * a) (vscale c x)

def dot : {m : Nat} → IntVec m → IntVec m → Int
  | 0, nil, nil => 0
  | _ + 1, cons a x, cons b y => a * b + dot x y

def sqNorm {m : Nat} (x : IntVec m) : Int :=
  dot x x

def vsum (m : Nat) : List (IntVec m) → IntVec m
  | [] => vzero m
  | g :: gs => vadd g (vsum m gs)

theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  cases a with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
      have : Int.negSucc n * Int.negSucc n = ((n + 1) * (n + 1) : Nat) := by
        simp [Int.negSucc_mul_negSucc]
      rw [this]
      exact Int.natCast_nonneg _

theorem int_sq_eq_zero_iff (a : Int) : a * a = 0 ↔ a = 0 := by
  constructor
  · intro h
    cases a with
    | ofNat n =>
        cases n with
        | zero => rfl
        | succ k =>
            have : 0 < (k + 1) * (k + 1) := Nat.mul_pos (Nat.succ_pos k) (Nat.succ_pos k)
            have h0 : ((k + 1) * (k + 1) : Nat) = 0 := Int.ofNat.inj (by simpa [Int.natCast_mul] using h)
            omega
    | negSucc n =>
        have hpos : 0 < (n + 1) * (n + 1) := Nat.mul_pos (Nat.succ_pos n) (Nat.succ_pos n)
        have h1 : Int.negSucc n * Int.negSucc n = (((n + 1) * (n + 1) : Nat) : Int) := by
          simp [Int.negSucc_mul_negSucc]
        rw [h1] at h
        have h0 : (n + 1) * (n + 1) = 0 := Int.ofNat.inj h
        omega
  · intro h; subst h; rfl

theorem sqNorm_nonneg {m : Nat} (x : IntVec m) : 0 ≤ sqNorm x := by
  induction x with
  | nil => exact Int.le_refl 0
  | cons a rest ih =>
      simp only [sqNorm, dot] at ih ⊢
      have ha := int_sq_nonneg a
      omega

theorem sqNorm_eq_zero_iff {m : Nat} (x : IntVec m) : sqNorm x = 0 ↔ x = vzero m := by
  induction x with
  | nil => simp [sqNorm, dot, vzero]
  | cons a rest ih =>
      simp only [sqNorm, dot, vzero] at ih ⊢
      have ha := int_sq_nonneg a
      have hr : 0 ≤ dot rest rest := sqNorm_nonneg rest
      constructor
      · intro h
        have ha0 : a * a = 0 := by omega
        have hr0 : dot rest rest = 0 := by omega
        have ha' : a = 0 := (int_sq_eq_zero_iff a).mp ha0
        have hr' : rest = vzero _ := ih.mp hr0
        subst ha'; subst hr'; rfl
      · intro h
        injection h with _ h1 h2
        have hr0 : dot rest rest = 0 := ih.mpr h2
        subst h1
        omega

theorem vsub_eq_zero_iff {m : Nat} (x y : IntVec m) : vsub x y = vzero m ↔ x = y := by
  induction x with
  | nil => cases y; simp [vsub, vzero]
  | cons a rest ih =>
      cases y with | cons b rest' =>
      simp only [vsub, vzero]
      constructor
      · intro h
        injection h with _ h1 h2
        have hab : a = b := by omega
        have hrr : rest = rest' := (ih rest').mp h2
        subst hab; subst hrr; rfl
      · intro h
        injection h with _ h1 h2
        subst h1; subst h2
        have hrr : vsub rest rest = vzero _ := (ih rest).mpr rfl
        simp [hrr]

theorem sqNorm_vsub_eq_zero_iff {m : Nat} (x y : IntVec m) : sqNorm (vsub x y) = 0 ↔ x = y := by
  rw [sqNorm_eq_zero_iff, vsub_eq_zero_iff]

theorem dot_comm {m : Nat} (x y : IntVec m) : dot x y = dot y x := by
  induction x with
  | nil => cases y; rfl
  | cons a rest ih =>
      cases y with | cons b rest' =>
      simp only [dot, Int.mul_comm a b, ih rest']

theorem dot_vadd_left {m : Nat} (x y z : IntVec m) : dot (vadd x y) z = dot x z + dot y z := by
  induction x with
  | nil => cases y; cases z; rfl
  | cons a rest ih =>
      cases y with | cons b rest' =>
      cases z with | cons c rest'' =>
      simp only [vadd, dot, Int.add_mul, ih rest' rest'']
      omega

theorem dot_vscale_left (c : Int) {m : Nat} (x y : IntVec m) :
    dot (vscale c x) y = c * dot x y := by
  induction x with
  | nil => cases y; simp [vscale, dot]
  | cons a rest ih =>
      cases y with | cons b rest' =>
      simp only [vscale, dot, ih rest', Int.mul_add, Int.mul_assoc]

theorem dot_vzero_left {m : Nat} (y : IntVec m) : dot (vzero m) y = 0 := by
  induction y with
  | nil => rfl
  | cons b rest ih => simp [vzero, dot, ih]

theorem sqNorm_vscale (c : Int) {m : Nat} (x : IntVec m) :
    sqNorm (vscale c x) = c * c * sqNorm x := by
  induction x with
  | nil => simp [sqNorm, vscale, dot]
  | cons a rest ih =>
      unfold sqNorm at ih ⊢
      simp only [vscale, dot]
      rw [ih, Int.mul_add]
      have h1 : (c * a) * (c * a) = (c * c) * (a * a) := by
        calc (c * a) * (c * a)
            = c * (a * (c * a)) := Int.mul_assoc _ _ _
          _ = c * ((a * c) * a) := by rw [← Int.mul_assoc a]
          _ = c * ((c * a) * a) := by rw [Int.mul_comm a c]
          _ = c * (c * (a * a)) := by rw [Int.mul_assoc c]
          _ = (c * c) * (a * a) := (Int.mul_assoc _ _ _).symm
      rw [h1]

theorem sqNorm_vsub_expand {m : Nat} (x y : IntVec m) :
    sqNorm (vsub x y) = sqNorm x - 2 * dot x y + sqNorm y := by
  induction x with
  | nil => cases y; rfl
  | cons a rest ih =>
      cases y with | cons b rest' =>
      unfold sqNorm at ih ⊢
      simp only [vsub, dot]
      have h1 : (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
        omega
      have ih' := ih rest'
      omega

/-- Theorem 1.1 (Exact m-Dimensional Parallelogram Law in Z^m):
    ||x + y||^2 + ||x - y||^2 = 2 * (||x||^2 + ||y||^2) for ALL m in N. -/
theorem parallelogram_law {m : Nat} (x y : IntVec m) :
    sqNorm (vadd x y) + sqNorm (vsub x y) = 2 * (sqNorm x + sqNorm y) := by
  induction x with
  | nil => cases y; rfl
  | cons a rest ih =>
      cases y with | cons b rest' =>
      unfold sqNorm at ih ⊢
      simp only [vadd, vsub, dot]
      have h1 : (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a + b * b) := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
        omega
      have ih' := ih rest'
      omega

theorem vadd_self_eq_scale2 {m : Nat} (x : IntVec m) : vadd x x = vscale 2 x := by
  induction x with
  | nil => rfl
  | cons a rest ih =>
      simp only [vadd, vscale, ih]
      congr 1; omega

theorem vscale_two_inj {m : Nat} {x y : IntVec m} (h : vscale 2 x = vscale 2 y) : x = y := by
  induction x with
  | nil => cases y; rfl
  | cons a rest ih =>
      cases y with | cons b rest' =>
      simp only [vscale] at h
      injection h with _ h1 h2
      have hab : a = b := by omega
      have hrr : rest = rest' := ih h2
      subst hab; subst hrr; rfl

/-- Theorem 1.2 (Exact m-Dimensional Behrend Sphere 3-AP-Free Theorem):
    For ALL m in N, ANY radius R in Z, and ANY x, y, z in Z^m on the sphere
    ||x||^2 = ||y||^2 = ||z||^2 = R, if x + z = 2 * y then x = y ∧ y = z! -/
theorem behrend_sphere_3ap_free {m : Nat} (R : Int) (x y z : IntVec m)
    (hx : sqNorm x = R) (hy : sqNorm y = R) (hz : sqNorm z = R)
    (hap : vadd x z = vscale 2 y) :
    x = y ∧ y = z := by
  have hpara := parallelogram_law x z
  rw [hap, sqNorm_vscale 2 y, hx, hy, hz] at hpara
  have hsub0 : sqNorm (vsub x z) = 0 := by omega
  have hxz : x = z := (sqNorm_vsub_eq_zero_iff x z).mp hsub0
  subst hxz
  rw [vadd_self_eq_scale2 x] at hap
  have hxy : x = y := vscale_two_inj hap
  exact ⟨hxy, hxy.symm⟩

/-- Sum of squared distances sum_{g in gs} ||g - u||^2 in Z^m. -/
def sumSqDist {m : Nat} (u : IntVec m) : List (IntVec m) → Int
  | [] => 0
  | g :: gs => sqNorm (vsub g u) + sumSqDist u gs

theorem sumSqDist_nonneg {m : Nat} (u : IntVec m) (gs : List (IntVec m)) :
    0 ≤ sumSqDist u gs := by
  induction gs with
  | nil => exact Int.le_refl 0
  | cons g rest ih =>
      simp only [sumSqDist]
      have h1 := sqNorm_nonneg (vsub g u)
      omega

theorem sumSqDist_eq_zero_imp {m : Nat} (u : IntVec m) (gs : List (IntVec m))
    (h0 : sumSqDist u gs = 0) : ∀ g ∈ gs, g = u := by
  induction gs with
  | nil => intro g hg; cases hg
  | cons g rest ih =>
      simp only [sumSqDist] at h0
      have h1 := sqNorm_nonneg (vsub g u)
      have h2 := sumSqDist_nonneg u rest
      have hg0 : sqNorm (vsub g u) = 0 := by omega
      have hr0 : sumSqDist u rest = 0 := by omega
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hrest
      · exact (sqNorm_vsub_eq_zero_iff x u).mp hg0
      · exact ih hr0 x hrest

theorem sumSqDist_expand {m : Nat} (R : Int) (u : IntVec m) (gs : List (IntVec m))
    (hall : ∀ g ∈ gs, sqNorm g = R) (hu : sqNorm u = R) :
    sumSqDist u gs = 2 * (gs.length : Int) * R - 2 * dot (vsum m gs) u := by
  induction gs with
  | nil => simp [sumSqDist, vsum, dot_vzero_left]
  | cons g rest ih =>
      have hgR : sqNorm g = R := hall g (List.mem_cons_self ..)
      have hrest := ih (fun x hx => hall x (List.mem_cons_of_mem g hx))
      simp only [sumSqDist, vsum, dot_vadd_left, List.length_cons, Int.natCast_add, Int.natCast_one]
      rw [sqNorm_vsub_expand g u, hgR, hu, hrest]
      rw [Int.mul_add, Int.add_mul, Int.mul_one, Int.mul_add 2 (dot g u)]
      omega

/-- Theorem 1.3 (Exact m-Dimensional General-a Behrend Sphere Average Rigidity — WITH u on Sphere):
    For ALL dimensions m in N, ANY radius R in Z, ANY finite list gs of vectors in Z^m
    with ||g||^2 = R for all g in gs, AND ANY center u in Z^m ALSO satisfying ||u||^2 = R:
    if sum(gs) = |gs| * u, then g = u for EVERY g in gs! -/
theorem behrend_average_sphere_rigidity {m : Nat} (R : Int) (u : IntVec m) (gs : List (IntVec m))
    (hall : ∀ g ∈ gs, sqNorm g = R) (hu : sqNorm u = R)
    (havg : vsum m gs = vscale (gs.length : Int) u) :
    ∀ g ∈ gs, g = u := by
  have hexp := sumSqDist_expand R u gs hall hu
  rw [havg, dot_vscale_left, (by rfl : dot u u = sqNorm u), hu] at hexp
  have hzero : sumSqDist u gs = 0 := by
    have hcomm : 2 * ((gs.length : Int) * R) = 2 * (gs.length : Int) * R := (Int.mul_assoc _ _ _).symm
    omega
  exact sumSqDist_eq_zero_imp u gs hzero

/-- Theorem 1.4 (Formal 2D Counterexample Proving Necessity of ||u||^2 = R — Resolving v1 Objection):
    In Z^2, u = (1, 1) with g1 = (2, 0) and g2 = (0, 2) satisfies ||g1||^2 = ||g2||^2 = 4 and
    g1 + g2 = 2 * u, YET g1 != u because ||u||^2 = 2 != 4. -/
theorem v1_omitted_sphere_hypothesis_counterexample :
    let u  : IntVec 2 := cons 1 (cons 1 nil)
    let g1 : IntVec 2 := cons 2 (cons 0 nil)
    let g2 : IntVec 2 := cons 0 (cons 2 nil)
    sqNorm g1 = 4 ∧ sqNorm g2 = 4 ∧ sqNorm u = 2 ∧
    vsum 2 [g1, g2] = vscale 2 u ∧ g1 ≠ u := by
  refine ⟨rfl, rfl, rfl, rfl, ?_⟩
  intro h
  injection h with h1 _
  omega

/-- Theorem 1.5 (Exact m-Dimensional Cauchy-Schwarz Inequality in Z^m):
    (dot x y)^2 <= ||x||^2 * ||y||^2 for ALL m in N. -/
theorem cauchy_schwarz {m : Nat} (x y : IntVec m) :
    dot x y * dot x y ≤ sqNorm x * sqNorm y := by
  induction x with
  | nil => cases y; exact Int.le_refl 0
  | cons a rest ih =>
      cases y with | cons b rest' =>
      have hih := ih rest'
      unfold sqNorm at hih ⊢
      simp only [dot]
      have hcross : 2 * (a * b) * dot rest rest' ≤
          (a * a) * dot rest' rest' + (b * b) * dot rest rest := by
        have hlag : 0 ≤ sqNorm (vsub (vscale a rest') (vscale b rest)) := sqNorm_nonneg _
        rw [sqNorm_vsub_expand, sqNorm_vscale, sqNorm_vscale, dot_vscale_left,
            dot_comm rest' (vscale b rest), dot_vscale_left] at hlag
        unfold sqNorm at hlag
        have hcomm : 2 * (a * (b * dot rest rest')) = 2 * (a * b) * dot rest rest' := by
          rw [← Int.mul_assoc a b, ← Int.mul_assoc 2]
        omega
      have hexpL : (a * b + dot rest rest') * (a * b + dot rest rest') =
          (a * a) * (b * b) + 2 * (a * b) * dot rest rest' + dot rest rest' * dot rest rest' := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add]
        have ha : (a * b) * (a * b) = (a * a) * (b * b) := by
          calc (a * b) * (a * b) = a * (b * (a * b)) := Int.mul_assoc _ _ _
            _ = a * ((b * a) * b) := by rw [← Int.mul_assoc b]
            _ = a * ((a * b) * b) := by rw [Int.mul_comm b a]
            _ = a * (a * (b * b)) := by rw [Int.mul_assoc a]
            _ = (a * a) * (b * b) := (Int.mul_assoc _ _ _).symm
        have hc : dot rest rest' * (a * b) = (a * b) * dot rest rest' := Int.mul_comm _ _
        have h2 : 2 * (a * b) * dot rest rest' = (a * b) * dot rest rest' + (a * b) * dot rest rest' := by
          rw [Int.mul_assoc, Int.two_mul]
        omega
      have hexpR : (a * a + dot rest rest) * (b * b + dot rest' rest') =
          (a * a) * (b * b) + (a * a) * dot rest' rest' + (b * b) * dot rest rest +
          dot rest rest * dot rest' rest' := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add]
        have hc : dot rest rest * (b * b) = (b * b) * dot rest rest := Int.mul_comm _ _
        omega
      omega

end IntVec

/-! ============================================================================
    PILLAR 2: REAL FINITE SET SYSTEMS, SUNFLOWERS & ABBOTT-HANSON
              SUPERMULTIPLICATIVITY M_r(k + l) >= M_r(k) * M_r(l)
    ============================================================================ -/

/-- Represent a finite subset of N by a predicate `S : Nat → Bool` with a finite
    explicit witness list (or finite canonical element list without duplicates).
    Using `NodupList` (a list of Nat with pairwise distinct elements) gives exact
    cardinality `S.length`, exact membership `x ∈ S`, and zero Mathlib! -/
def NoDup : List Nat → Prop
  | [] => True
  | x :: xs => x ∉ xs ∧ NoDup xs

def setEq (A B : List Nat) : Prop := ∀ x : Nat, x ∈ A ↔ x ∈ B

def setInter (A B : List Nat) : List Nat :=
  A.filter (fun x => decide (x ∈ B))

theorem mem_setInter {x : Nat} {A B : List Nat} :
    x ∈ setInter A B ↔ x ∈ A ∧ x ∈ B := by
  unfold setInter
  simp [List.mem_filter]

/-- A list of r sets `P` forms an r-sunflower if:
    1. P.length = r,
    2. All sets in P are pairwise distinct (under setEq),
    3. There exists a core C such that for EVERY pair of distinct positions i != j,
       setInter P[i] P[j] has exact membership C! -/
def IsSunflower (r : Nat) (P : List (List Nat)) : Prop :=
  P.length = r ∧
  (∀ i j (hi : i < P.length) (hj : j < P.length), i ≠ j → ¬ setEq (P.get ⟨i, hi⟩) (P.get ⟨j, hj⟩)) ∧
  ∃ C : Nat → Prop, ∀ i j (hi : i < P.length) (hj : j < P.length), i ≠ j →
    ∀ x : Nat, (x ∈ P.get ⟨i, hi⟩ ∧ x ∈ P.get ⟨j, hj⟩) ↔ C x

/-- A family F of k-uniform sets on ground universe U (all elements < B) is r-sunflower-free
    if no list P of r members of F forms an r-sunflower. -/
def SunflowerFree (r : Nat) (F : List (List Nat)) : Prop :=
  ∀ P : List (List Nat), (∀ S ∈ P, S ∈ F) → ¬ IsSunflower r P

def AllUniform (k : Nat) (F : List (List Nat)) : Prop :=
  ∀ S ∈ F, NoDup S ∧ S.length = k

def PairwiseDistinctSets : List (List Nat) → Prop
  | [] => True
  | A :: rest => (∀ B ∈ rest, ¬ setEq A B) ∧ PairwiseDistinctSets rest

/-- Shift every element of set B by +offset so ground sets [0..offset-1] and [offset..] are disjoint! -/
def shiftSet (offset : Nat) (B : List Nat) : List Nat :=
  B.map (fun x => x + offset)

theorem mem_shiftSet {offset x : Nat} {B : List Nat} :
    x ∈ shiftSet offset B ↔ ∃ y ∈ B, y + offset = x := by
  unfold shiftSet
  exact List.mem_map

theorem nodup_shiftSet (offset : Nat) {B : List Nat} (h : NoDup B) : NoDup (shiftSet offset B) := by
  induction B with
  | nil => trivial
  | cons a rest ih =>
      simp only [shiftSet, List.map_cons, NoDup]
      refine ⟨?_, ih h.2⟩
      intro hmem
      rcases List.mem_map.mp hmem with ⟨y, hy, heq⟩
      have : y = a := by omega
      subst this
      exact h.1 hy

theorem nodup_append_disjoint {A B : List Nat} (hA : NoDup A) (hB : NoDup B)
    (hdisj : ∀ x ∈ A, x ∉ B) : NoDup (A ++ B) := by
  induction A with
  | nil => simpa using hB
  | cons a rest ih =>
      simp only [List.cons_append, NoDup]
      refine ⟨?_, ih hA.2 (fun x hx => hdisj x (List.mem_cons_of_mem a hx))⟩
      intro hmem
      rcases List.mem_append.mp hmem with h1 | h2
      · exact hA.1 h1
      · exact hdisj a (List.mem_cons_self ..) h2

/-- Key Uniformity Lemma: if A, B are NoDup sets of the SAME cardinality k and A ⊆ B,
    then setEq A B (every element of B is in A)! -/
theorem nodup_subset_length_le {A B : List Nat} (hA : NoDup A) (hsub : ∀ x ∈ A, x ∈ B) :
    A.length ≤ B.length := by
  induction A generalizing B with
  | nil => simp
  | cons a rest ih =>
      have ha_B : a ∈ B := hsub a (List.mem_cons_self ..)
      -- Remove a from B via filter (x != a)
      let B' := B.filter (fun x => decide (x ≠ a))
      have hsub' : ∀ x ∈ rest, x ∈ B' := by
        intro x hx
        have hxa : x ≠ a := fun heq => hA.1 (heq ▸ hx)
        exact List.mem_filter.mpr ⟨hsub x (List.mem_cons_of_mem a hx), decide_eq_true hxa⟩
      have hrec := ih hA.2 hsub'
      have hB'_lt : B'.length < B.length := by
        have hlen_lt : ∀ (L : List Nat), a ∈ L → (L.filter (fun x => decide (x ≠ a))).length < L.length := by
          intro L hmem
          induction L with
          | nil => cases hmem
          | cons y ys ihy =>
              simp only [List.filter_cons, List.length_cons]
              rcases List.mem_cons.mp hmem with rfl | hys
              · have hne_self : ¬ (a ≠ a) := fun h => h rfl
                simp only [decide_eq_false hne_self, Bool.false_eq_true, ite_false]
                have hle := List.length_filter_le (fun x => decide (x ≠ a)) ys
                omega
              · have hlt := ihy hys
                by_cases hy : y ≠ a
                · simp only [decide_eq_true hy, ite_true, List.length_cons]; omega
                · simp only [decide_eq_false hy, Bool.false_eq_true, ite_false]; omega
        exact hlen_lt B ha_B
      simp only [List.length_cons]
      omega

theorem nodup_same_length_subset_eq {A B : List Nat} (hA : NoDup A) (_hB : NoDup B)
    (hlen : A.length = B.length) (hsub : ∀ x ∈ A, x ∈ B) : setEq A B := by
  intro x
  constructor
  · exact hsub x
  · intro hxB
    by_cases hxA : x ∈ A
    · exact hxA
    · have hA' : NoDup (x :: A) := ⟨hxA, hA⟩
      have hsub' : ∀ y ∈ x :: A, y ∈ B := by
        intro y hy
        rcases List.mem_cons.mp hy with rfl | hA_mem
        · exact hxB
        · exact hsub y hA_mem
      have hle := nodup_subset_length_le hA' hsub'
      simp only [List.length_cons] at hle
      omega

/-- Disjoint-union Cartesian product of two set families F (on [0..U-1]) and G (shifted by +U):
    F ⊠_U G = { A ++ shiftSet U B | A ∈ F, B ∈ G }. -/
def familyProduct (U : Nat) (F G : List (List Nat)) : List (List Nat) :=
  F.flatMap (fun A => G.map (fun B => A ++ shiftSet U B))

theorem length_familyProduct (U : Nat) (F G : List (List Nat)) :
    (familyProduct U F G).length = F.length * G.length := by
  induction F with
  | nil => simp [familyProduct]
  | cons A rest ih =>
      simp only [familyProduct, List.flatMap_cons, List.length_append, List.length_map,
                 List.length_cons, Nat.succ_mul] at ih ⊢
      rw [ih, Nat.add_comm]

theorem mem_familyProduct {U : Nat} {F G : List (List Nat)} {S : List Nat} :
    S ∈ familyProduct U F G ↔ ∃ A ∈ F, ∃ B ∈ G, S = A ++ shiftSet U B := by
  unfold familyProduct
  simp [List.mem_flatMap, List.mem_map, eq_comm]

/-- Left/right projection of a set S ∈ F ⊠_U G back into U and shifted-by-U. -/
def projLeft (U : Nat) (S : List Nat) : List Nat :=
  S.filter (fun x => decide (x < U))

def projRight (U : Nat) (S : List Nat) : List Nat :=
  (S.filter (fun x => decide (U ≤ x))).map (fun x => x - U)

theorem projLeft_prod {U : Nat} {A B : List Nat} (hA : ∀ x ∈ A, x < U) :
    projLeft U (A ++ shiftSet U B) = A := by
  unfold projLeft
  rw [List.filter_append]
  have h1 : A.filter (fun x => decide (x < U)) = A := by
    induction A with
    | nil => rfl
    | cons a rest ih =>
        have ha : a < U := hA a (List.mem_cons_self ..)
        simp only [List.filter_cons, decide_eq_true ha, ite_true]
        rw [ih (fun x hx => hA x (List.mem_cons_of_mem a hx))]
  have h2 : (shiftSet U B).filter (fun x => decide (x < U)) = [] := by
    induction B with
    | nil => rfl
    | cons b rest ih =>
        have hlt : ¬ (b + U < U) := by omega
        simp only [shiftSet, List.map_cons, List.filter_cons, decide_eq_false hlt, Bool.false_eq_true, ite_false]
        exact ih
  rw [h1, h2, List.append_nil]

theorem projRight_prod {U : Nat} {A B : List Nat} (hA : ∀ x ∈ A, x < U) :
    projRight U (A ++ shiftSet U B) = B := by
  unfold projRight
  rw [List.filter_append]
  have h1 : A.filter (fun x => decide (U ≤ x)) = [] := by
    induction A with
    | nil => rfl
    | cons a rest ih =>
        have hle : ¬ (U ≤ a) := by have := hA a (List.mem_cons_self ..); omega
        simp only [List.filter_cons, decide_eq_false hle, Bool.false_eq_true, ite_false]
        exact ih (fun x hx => hA x (List.mem_cons_of_mem a hx))
  have h2 : (shiftSet U B).filter (fun x => decide (U ≤ x)) = shiftSet U B := by
    induction B with
    | nil => rfl
    | cons b rest ih =>
        have hle : U ≤ b + U := by omega
        simp only [shiftSet, List.map_cons, List.filter_cons, decide_eq_true hle, ite_true] at ih ⊢
        rw [ih]
  rw [h1, h2, List.nil_append]
  clear h1 h2
  induction B with
  | nil => rfl
  | cons b rest ih =>
      simp only [shiftSet, List.map_cons, Nat.add_sub_cancel] at ih ⊢
      rw [ih]

/-- Theorem 2.1 (Uniformity & Pairwise Distinctness of Abbott-Hanson Product Family):
    If F is k-uniform (elements < U) and G is l-uniform, then F ⊠_U G is (k+l)-uniform
    of exact cardinality |F| * |G| with all members pairwise distinct! -/
theorem familyProduct_uniform_and_distinct {U k l : Nat} {F G : List (List Nat)}
    (hFU : ∀ A ∈ F, ∀ x ∈ A, x < U)
    (hFk : AllUniform k F) (hGl : AllUniform l G)
    (hFdist : PairwiseDistinctSets F) (hGdist : PairwiseDistinctSets G) :
    (familyProduct U F G).length = F.length * G.length ∧
    AllUniform (k + l) (familyProduct U F G) ∧
    PairwiseDistinctSets (familyProduct U F G) := by
  refine ⟨length_familyProduct U F G, ?_, ?_⟩
  · intro S hS
    rcases mem_familyProduct.mp hS with ⟨A, hAF, B, hBG, rfl⟩
    have hA := hFk A hAF
    have hB := hGl B hBG
    refine ⟨nodup_append_disjoint hA.1 (nodup_shiftSet U hB.1) ?_, ?_⟩
    · intro x hxA hxB
      have h1 := hFU A hAF x hxA
      rcases mem_shiftSet.mp hxB with ⟨y, _, heq⟩
      omega
    · simp only [List.length_append, shiftSet, List.length_map, hA.2, hB.2]
  · -- PairwiseDistinctSets by induction on F
    have hdisj_eq : ∀ {A₁ A₂ B₁ B₂ : List Nat},
        (∀ x ∈ A₁, x < U) → (∀ x ∈ A₂, x < U) →
        setEq (A₁ ++ shiftSet U B₁) (A₂ ++ shiftSet U B₂) →
        setEq A₁ A₂ ∧ setEq B₁ B₂ := by
      intro A₁ A₂ B₁ B₂ h1 h2 heq
      constructor
      · intro x
        constructor
        · intro hx
          have hlt := h1 x hx
          have hmem := (heq x).mp (List.mem_append_left _ hx)
          rcases List.mem_append.mp hmem with hA₂ | hB₂
          · exact hA₂
          · rcases mem_shiftSet.mp hB₂ with ⟨y, _, hy⟩; omega
        · intro hx
          have hlt := h2 x hx
          have hmem := (heq x).mpr (List.mem_append_left _ hx)
          rcases List.mem_append.mp hmem with hA₁ | hB₁
          · exact hA₁
          · rcases mem_shiftSet.mp hB₁ with ⟨y, _, hy⟩; omega
      · intro y
        constructor
        · intro hy
          have hmem := (heq (y + U)).mp (List.mem_append_right _ (mem_shiftSet.mpr ⟨y, hy, rfl⟩))
          rcases List.mem_append.mp hmem with hA₂ | hB₂
          · have := h2 (y + U) hA₂; omega
          · rcases mem_shiftSet.mp hB₂ with ⟨z, hz, hzy⟩
            have : z = y := by omega
            subst this; exact hz
        · intro hy
          have hmem := (heq (y + U)).mpr (List.mem_append_right _ (mem_shiftSet.mpr ⟨y, hy, rfl⟩))
          rcases List.mem_append.mp hmem with hA₁ | hB₁
          · have := h1 (y + U) hA₁; omega
          · rcases mem_shiftSet.mp hB₁ with ⟨z, hz, hzy⟩
            have : z = y := by omega
            subst this; exact hz
    have hpd_append : ∀ {L₁ L₂ : List (List Nat)},
        PairwiseDistinctSets L₁ → PairwiseDistinctSets L₂ →
        (∀ X ∈ L₁, ∀ Y ∈ L₂, ¬ setEq X Y) → PairwiseDistinctSets (L₁ ++ L₂) := by
      intro L₁ L₂ h1 h2 hcross
      induction L₁ with
      | nil => simpa using h2
      | cons X rest ih =>
          simp only [List.cons_append, PairwiseDistinctSets]
          refine ⟨?_, ih h1.2 (fun A hA B hB => hcross A (List.mem_cons_of_mem X hA) B hB)⟩
          intro Y hY
          rcases List.mem_append.mp hY with hY1 | hY2
          · exact h1.1 Y hY1
          · exact hcross X (List.mem_cons_self ..) Y hY2
    induction F with
    | nil => trivial
    | cons A rest ih =>
        simp only [familyProduct, List.flatMap_cons]
        have hA_U : ∀ x ∈ A, x < U := hFU A (List.mem_cons_self ..)
        have hrest_U : ∀ A' ∈ rest, ∀ x ∈ A', x < U := fun A' hA' => hFU A' (List.mem_cons_of_mem A hA')
        have hrow : PairwiseDistinctSets (G.map (fun B => A ++ shiftSet U B)) := by
          clear ih hFk hGl hFdist hrest_U
          induction G with
          | nil => trivial
          | cons B bs ihG =>
              simp only [List.map_cons, PairwiseDistinctSets]
              refine ⟨?_, ihG hGdist.2⟩
              intro S hS heq
              rcases List.mem_map.mp hS with ⟨B', hB', rfl⟩
              exact hGdist.1 B' hB' (hdisj_eq hA_U hA_U heq).2
        have htail := ih hrest_U (fun X hX => hFk X (List.mem_cons_of_mem A hX)) hFdist.2
        apply hpd_append hrow htail
        intro X hX Y hY heq
        rcases List.mem_map.mp hX with ⟨B₁, _, rfl⟩
        rcases mem_familyProduct.mp hY with ⟨A₂, hA₂, B₂, _, rfl⟩
        exact hFdist.1 A₂ hA₂ (hdisj_eq hA_U (hrest_U A₂ hA₂) heq).1

/-- Theorem 2.2 (Abbott-Hanson Supermultiplicativity Theorem — Real Set Families, Arbitrary r, k, l):
    If F is an r-sunflower-free k-uniform family on [0..U-1] and G is an r-sunflower-free
    l-uniform family, then their Cartesian product F ⊠_U G is an r-sunflower-free
    (k+l)-uniform family of exact size |F| * |G|!
    (Proves M_r(k + l) >= M_r(k) * M_r(l) unconditionally over actual set families.) -/
theorem abbott_hanson_supermultiplicativity {r U k l : Nat} {F G : List (List Nat)}
    (hFU : ∀ A ∈ F, ∀ x ∈ A, x < U)
    (hFk : AllUniform k F) (_hGl : AllUniform l G)
    (hFfree : SunflowerFree r F) (hGfree : SunflowerFree r G) :
    SunflowerFree r (familyProduct U F G) := by
  intro P hP_in hSF
  rcases hSF with ⟨hPlen, hPdist, ⟨C, hC⟩⟩
  let PA := P.map (projLeft U)
  let PB := P.map (projRight U)
  have hPA_in : ∀ A ∈ PA, A ∈ F := by
    intro A hA
    rcases List.mem_map.mp hA with ⟨S, hSP, rfl⟩
    rcases mem_familyProduct.mp (hP_in S hSP) with ⟨A₀, hA₀, B₀, _, rfl⟩
    rw [projLeft_prod (hFU A₀ hA₀)]
    exact hA₀
  have hPB_in : ∀ B ∈ PB, B ∈ G := by
    intro B hB
    rcases List.mem_map.mp hB with ⟨S, hSP, rfl⟩
    rcases mem_familyProduct.mp (hP_in S hSP) with ⟨A₀, hA₀, B₀, hB₀, rfl⟩
    rw [projRight_prod (hFU A₀ hA₀)]
    exact hB₀
  have hmem_split : ∀ (i : Nat) (hi : i < P.length),
      (∀ x, x ∈ PA.get ⟨i, by simp [PA, hi]⟩ ↔ x ∈ P.get ⟨i, hi⟩ ∧ x < U) ∧
      (∀ y, y ∈ PB.get ⟨i, by simp [PB, hi]⟩ ↔ (y + U) ∈ P.get ⟨i, hi⟩) := by
    intro i hi
    have hSi := hP_in (P.get ⟨i, hi⟩) (List.get_mem P ⟨i, hi⟩)
    rcases mem_familyProduct.mp hSi with ⟨A₀, hA₀, B₀, _, hSeq⟩
    have hA₀U := hFU A₀ hA₀
    have hgetA : PA.get ⟨i, by simp [PA, hi]⟩ = A₀ := by
      simp only [PA, List.get_eq_getElem, List.getElem_map]
      have : P[i]'hi = A₀ ++ shiftSet U B₀ := by simpa [List.get_eq_getElem] using hSeq
      rw [this, projLeft_prod hA₀U]
    have hgetB : PB.get ⟨i, by simp [PB, hi]⟩ = B₀ := by
      simp only [PB, List.get_eq_getElem, List.getElem_map]
      have : P[i]'hi = A₀ ++ shiftSet U B₀ := by simpa [List.get_eq_getElem] using hSeq
      rw [this, projRight_prod hA₀U]
    rw [hgetA, hgetB, hSeq]
    constructor
    · intro x
      constructor
      · intro hx; exact ⟨List.mem_append_left _ hx, hA₀U x hx⟩
      · rintro ⟨hmem, hlt⟩
        rcases List.mem_append.mp hmem with h1 | h2
        · exact h1
        · rcases mem_shiftSet.mp h2 with ⟨y, _, hy⟩; omega
    · intro y
      constructor
      · intro hy; exact List.mem_append_right _ (mem_shiftSet.mpr ⟨y, hy, rfl⟩)
      · intro hmem
        rcases List.mem_append.mp hmem with h1 | h2
        · have := hA₀U (y + U) h1; omega
        · rcases mem_shiftSet.mp h2 with ⟨z, hz, hzy⟩
          have : z = y := by omega
          subst this; exact hz
  -- Case split: are all PA[i] pairwise distinct, or do some two indices i0 != j0 have setEq PA[i0] PA[j0]?
  by_cases hAllDistA :
      ∀ i j (hi : i < PA.length) (hj : j < PA.length), i ≠ j →
        ¬ setEq (PA.get ⟨i, hi⟩) (PA.get ⟨j, hj⟩)
  · -- PA is an r-sunflower in F! Contradiction with hFfree!
    apply hFfree PA hPA_in
    refine ⟨by simp [PA, hPlen], hAllDistA, ⟨fun x => C x ∧ x < U, ?_⟩⟩
    intro i j hi hj hne x
    have hiP : i < P.length := by simpa [PA] using hi
    have hjP : j < P.length := by simpa [PA] using hj
    have hsi := (hmem_split i hiP).1 x
    have hsj := (hmem_split j hjP).1 x
    have hCij := hC i j hiP hjP hne x
    constructor
    · rintro ⟨h1, h2⟩
      have h1' := hsi.mp h1
      have h2' := hsj.mp h2
      exact ⟨hCij.mp ⟨h1'.1, h2'.1⟩, h1'.2⟩
    · rintro ⟨hCx, hlt⟩
      rcases hCij.mpr hCx with ⟨h1, h2⟩
      exact ⟨hsi.mpr ⟨h1, hlt⟩, hsj.mpr ⟨h2, hlt⟩⟩
  · -- Some i0 != j0 have setEq PA[i0] PA[j0]; because every PA[t] is k-uniform and
    -- every pairwise intersection equals C ∩ [0..U-1], ALL PA[t] must equal PA[i0],
    -- hence all PB[t] must be pairwise distinct and form an r-sunflower in G!
    have hExistsEq : ∃ i0 : Nat, ∃ j0 : Nat, ∃ hi0 : i0 < P.length, ∃ hj0 : j0 < P.length,
        i0 ≠ j0 ∧ setEq (PA.get ⟨i0, by simp [PA, hi0]⟩) (PA.get ⟨j0, by simp [PA, hj0]⟩) := by
      by_cases h : ∃ i0 : Nat, ∃ j0 : Nat, ∃ hi0 : i0 < P.length, ∃ hj0 : j0 < P.length,
          i0 ≠ j0 ∧ setEq (PA.get ⟨i0, by simp [PA, hi0]⟩) (PA.get ⟨j0, by simp [PA, hj0]⟩)
      · exact h
      · exfalso
        apply hAllDistA
        intro i j hi hj hne heq
        have hiP : i < P.length := by simpa [PA] using hi
        have hjP : j < P.length := by simpa [PA] using hj
        exact h ⟨i, j, hiP, hjP, hne, heq⟩
    rcases hExistsEq with ⟨i0, j0, hi0, hj0, hne0, heq0⟩
    -- Prove every PA[t] has setEq (PA[t]) (PA[i0])!
    have hAllEqA : ∀ (t : Nat) (ht : t < P.length),
        setEq (PA.get ⟨t, by simp [PA, ht]⟩) (PA.get ⟨i0, by simp [PA, hi0]⟩) := by
      intro t ht
      by_cases ht0 : t = i0
      · subst ht0; intro x; exact Iff.rfl
      · -- PA[i0] = PA[i0] ∩ PA[j0] = C ∩ [0..U-1] = PA[i0] ∩ PA[t] ⊆ PA[t]
        have hsub : ∀ x ∈ PA.get ⟨i0, by simp [PA, hi0]⟩, x ∈ PA.get ⟨t, by simp [PA, ht]⟩ := by
          intro x hx
          have hx_j0 : x ∈ PA.get ⟨j0, by simp [PA, hj0]⟩ := (heq0 x).mp hx
          have h1 := ((hmem_split i0 hi0).1 x).mp hx
          have h2 := ((hmem_split j0 hj0).1 x).mp hx_j0
          have hCx : C x := (hC i0 j0 hi0 hj0 hne0 x).mp ⟨h1.1, h2.1⟩
          have h3 := (hC t i0 ht hi0 ht0 x).mpr hCx
          exact ((hmem_split t ht).1 x).mpr ⟨h3.1, h1.2⟩
        have hAi0_u := hFk _ (hPA_in _ (List.get_mem PA ⟨i0, by simp [PA, hi0]⟩))
        have hAt_u := hFk _ (hPA_in _ (List.get_mem PA ⟨t, by simp [PA, ht]⟩))
        have heq_i0_t := nodup_same_length_subset_eq hAi0_u.1 hAt_u.1 (by omega) hsub
        intro x; exact (heq_i0_t x).symm
    -- Now PB must be pairwise distinct and form an r-sunflower in G!
    apply hGfree PB hPB_in
    refine ⟨by simp [PB, hPlen], ?_, ⟨fun y => C (y + U), ?_⟩⟩
    · intro i j hi hj hne heqB
      have hiP : i < P.length := by simpa [PB] using hi
      have hjP : j < P.length := by simpa [PB] using hj
      apply hPdist i j hiP hjP hne
      intro x
      by_cases hlt : x < U
      · have hAeq : setEq (PA.get ⟨i, by simp [PA, hiP]⟩) (PA.get ⟨j, by simp [PA, hjP]⟩) := by
          intro z
          exact Iff.trans (hAllEqA i hiP z) (hAllEqA j hjP z).symm
        have hi1 := (hmem_split i hiP).1 x
        have hj1 := (hmem_split j hjP).1 x
        constructor
        · intro hx; exact (hj1.mp ((hAeq x).mp (hi1.mpr ⟨hx, hlt⟩))).1
        · intro hx; exact (hi1.mp ((hAeq x).mpr (hj1.mpr ⟨hx, hlt⟩))).1
      · have hge : U ≤ x := by omega
        have hx_eq : (x - U) + U = x := Nat.sub_add_cancel hge
        have hi2 := (hmem_split i hiP).2 (x - U)
        have hj2 := (hmem_split j hjP).2 (x - U)
        rw [hx_eq] at hi2 hj2
        constructor
        · intro hx; exact hj2.mp ((heqB (x - U)).mp (hi2.mpr hx))
        · intro hx; exact hi2.mp ((heqB (x - U)).mpr (hj2.mpr hx))
    · intro i j hi hj hne y
      have hiP : i < P.length := by simpa [PB] using hi
      have hjP : j < P.length := by simpa [PB] using hj
      have hi2 := (hmem_split i hiP).2 y
      have hj2 := (hmem_split j hjP).2 y
      have hCij := hC i j hiP hjP hne (y + U)
      constructor
      · rintro ⟨h1, h2⟩; exact hCij.mp ⟨hi2.mp h1, hj2.mp h2⟩
      · intro hCy
        rcases hCij.mpr hCy with ⟨h1, h2⟩
        exact ⟨hi2.mpr h1, hj2.mpr h2⟩

/-- Theorem 2.3 (Iterated Exponential Sunflower-Free Lower Bound):
    For any r >= 2, any r-sunflower-free k0-uniform family F0 of size B on [0..U-1] lifts by
    t-fold iterated Abbott-Hanson product to an r-sunflower-free (t*k0)-uniform family of exact size B^t! -/
theorem abbott_hanson_exponential_power {r U k0 : Nat} {F0 : List (List Nat)}
    (hr : 2 ≤ r)
    (hFU : ∀ A ∈ F0, ∀ x ∈ A, x < U)
    (hFk : AllUniform k0 F0) (hFdist : PairwiseDistinctSets F0)
    (hFfree : SunflowerFree r F0) (t : Nat) :
    ∃ (Ut : Nat) (Ft : List (List Nat)),
      Ft.length = F0.length ^ t ∧
      AllUniform (t * k0) Ft ∧
      PairwiseDistinctSets Ft ∧
      SunflowerFree r Ft ∧
      (∀ A ∈ Ft, ∀ x ∈ A, x < Ut) := by
  induction t with
  | zero =>
      refine ⟨0, [[]], by simp, ?_, ?_, ?_, ?_⟩
      · intro S hS
        simp only [List.mem_singleton] at hS
        subst hS
        exact ⟨trivial, by simp⟩
      · simp [PairwiseDistinctSets]
      · intro P hP hSF
        rcases hSF with ⟨hPlen, hPdist, _⟩
        have h0 : 0 < P.length := by omega
        have h1 : 1 < P.length := by omega
        have hS0 : P.get ⟨0, h0⟩ = [] := by
          have := hP _ (List.get_mem P ⟨0, h0⟩)
          simpa using this
        have hS1 : P.get ⟨1, h1⟩ = [] := by
          have := hP _ (List.get_mem P ⟨1, h1⟩)
          simpa using this
        apply hPdist 0 1 h0 h1 (by omega)
        rw [hS0, hS1]
        intro x; exact Iff.rfl
      · intro A hA x hx
        simp only [List.mem_singleton] at hA
        subst hA; cases hx
  | succ t' ih =>
      rcases ih with ⟨Ut, Ft, hlen, hunif, hdist, hfree, hbound⟩
      refine ⟨Ut + U, familyProduct Ut Ft F0, ?_, ?_, ?_, ?_, ?_⟩
      · rw [length_familyProduct, hlen, Nat.pow_succ]
      · have hprod := familyProduct_uniform_and_distinct hbound hunif hFk hdist hFdist
        have hk_eq : (t' + 1) * k0 = t' * k0 + k0 := Nat.succ_mul t' k0
        rw [hk_eq]
        exact hprod.2.1
      · exact (familyProduct_uniform_and_distinct hbound hunif hFk hdist hFdist).2.2
      · exact abbott_hanson_supermultiplicativity hbound hunif hFk hfree hFfree
      · intro S hS x hx
        rcases mem_familyProduct.mp hS with ⟨A, hA, B, hB, rfl⟩
        rcases List.mem_append.mp hx with hxA | hxB
        · have := hbound A hA x hxA; omega
        · rcases mem_shiftSet.mp hxB with ⟨y, hyB, rfl⟩
          have := hFU B hB y hyB; omega

/-- Theorem 2.4 (Concrete 3-Sunflower-Free Base Triangle Witness & 3^t Exponential Family):
    F_tri = [[0,1], [1,2], [0,2]] is a 2-uniform 3-sunflower-free family of size 3 on [0..2],
    hence for EVERY t in N there exists a 3-sunflower-free (2t)-uniform family of exact size 3^t! -/
theorem triangle_base_3sunflower_free :
    let F_tri : List (List Nat) := [[0, 1], [1, 2], [0, 2]]
    F_tri.length = 3 ∧
    AllUniform 2 F_tri ∧
    PairwiseDistinctSets F_tri ∧
    SunflowerFree 3 F_tri ∧
    (∀ A ∈ F_tri, ∀ x ∈ A, x < 3) := by
  refine ⟨rfl, ?_, ?_, ?_, ?_⟩
  · intro S hS
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hS
    rcases hS with rfl | rfl | rfl <;> refine ⟨?_, rfl⟩ <;> simp [NoDup]
  · simp only [PairwiseDistinctSets, List.mem_cons, List.not_mem_nil, or_false]
    refine ⟨?_, ?_, ?_, trivial⟩
    · intro B hB heq
      rcases hB with rfl | rfl
      · have := (heq 0).mp (by simp); simp at this
      · have := (heq 1).mp (by simp); simp at this
    · intro B hB heq
      subst hB
      have := (heq 1).mp (by simp); simp at this
    · intro B hB; cases hB
  · intro P hP hSF
    rcases hSF with ⟨hPlen, hPdist, ⟨C, hC⟩⟩
    match P with
    | [S0, S1, S2] =>
        have h0in : S0 ∈ ([[0, 1], [1, 2], [0, 2]] : List (List Nat)) := hP S0 (by simp)
        have h1in : S1 ∈ ([[0, 1], [1, 2], [0, 2]] : List (List Nat)) := hP S1 (by simp)
        have h2in : S2 ∈ ([[0, 1], [1, 2], [0, 2]] : List (List Nat)) := hP S2 (by simp)
        have h01 : ¬ setEq S0 S1 := hPdist 0 1 (by simp) (by simp) (by decide)
        have h02 : ¬ setEq S0 S2 := hPdist 0 2 (by simp) (by simp) (by decide)
        have h12 : ¬ setEq S1 S2 := hPdist 1 2 (by simp) (by simp) (by decide)
        have hC01 : ∀ x, (x ∈ S0 ∧ x ∈ S1) ↔ C x := hC 0 1 (by simp) (by simp) (by decide)
        have hC02 : ∀ x, (x ∈ S0 ∧ x ∈ S2) ↔ C x := hC 0 2 (by simp) (by simp) (by decide)
        simp only [List.mem_cons, List.not_mem_nil, or_false] at h0in h1in h2in
        rcases h0in with rfl | rfl | rfl <;>
        rcases h1in with rfl | rfl | rfl <;>
        rcases h2in with rfl | rfl | rfl
        all_goals first
          | exact absurd (fun _ => Iff.rfl) h01
          | exact absurd (fun _ => Iff.rfl) h02
          | exact absurd (fun _ => Iff.rfl) h12
          | (have h_mem := (hC01 0).mp ⟨by decide, by decide⟩; have h_bad := (hC02 0).mpr h_mem; exfalso; revert h_bad; decide)
          | (have h_mem := (hC01 1).mp ⟨by decide, by decide⟩; have h_bad := (hC02 1).mpr h_mem; exfalso; revert h_bad; decide)
          | (have h_mem := (hC01 2).mp ⟨by decide, by decide⟩; have h_bad := (hC02 2).mpr h_mem; exfalso; revert h_bad; decide)
    | [] => simp at hPlen
    | [_] => simp at hPlen
    | [_, _] => simp at hPlen
    | _ :: _ :: _ :: _ :: _ => simp at hPlen
  · intro A hA x hx
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hA
    rcases hA with rfl | rfl | rfl <;> (simp at hx; omega)

theorem exponential_3sunflower_free_family (t : Nat) :
    ∃ (Ut : Nat) (Ft : List (List Nat)),
      Ft.length = 3 ^ t ∧
      AllUniform (2 * t) Ft ∧
      PairwiseDistinctSets Ft ∧
      SunflowerFree 3 Ft ∧
      (∀ A ∈ Ft, ∀ x ∈ A, x < Ut) := by
  have htri := triangle_base_3sunflower_free
  have hpow := abbott_hanson_exponential_power (by decide : 2 ≤ 3) htri.2.2.2.2 htri.2.1 htri.2.2.1 htri.2.2.2.1 t
  rcases hpow with ⟨Ut, Ft, hlen, hunif, hdist, hfree, hbound⟩
  refine ⟨Ut, Ft, ?_, ?_, hdist, hfree, hbound⟩
  · rw [htri.1] at hlen; exact hlen
  · rw [Nat.mul_comm] at hunif; exact hunif

/-! ============================================================================
    PILLAR 3: ARBITRARY-WIDTH F_2^b XOR-MATCHING FILTER & TWO-HEAD
              INCLUSION-EXCLUSION FALSE-TIE CANCELLATION ON REAL LISTS
    ============================================================================ -/

/-- Exact b-bit vector over F_2^b (zero Mathlib). -/
inductive BitVecF2 : Nat → Type
  | nil : BitVecF2 0
  | cons {b : Nat} : Bool → BitVecF2 b → BitVecF2 (b + 1)

namespace BitVecF2

def zero : (b : Nat) → BitVecF2 b
  | 0 => nil
  | b + 1 => cons false (zero b)

def bxor : {b : Nat} → BitVecF2 b → BitVecF2 b → BitVecF2 b
  | 0, nil, nil => nil
  | _ + 1, cons x u, cons y v => cons (xor x y) (bxor u v)

/-- Theorem 3.1(a): Exact F_2^b XOR-matching equality filter: u XOR v = 0 <-> u = v. -/
theorem bxor_eq_zero_iff {b : Nat} (u v : BitVecF2 b) :
    bxor u v = zero b ↔ u = v := by
  induction u with
  | nil => cases v; simp [bxor, zero]
  | cons x rest ih =>
      cases v with | cons y rest' =>
      simp only [bxor, zero]
      constructor
      · intro h
        injection h with _ h1 h2
        have hxy : x = y := by cases x <;> cases y <;> simp at h1 <;> rfl
        have hrr : rest = rest' := (ih rest').mp h2
        subst hxy; subst hrr; rfl
      · intro h
        injection h with _ h1 h2
        subst h1; subst h2
        have hrr : bxor rest rest = zero _ := (ih rest).mpr rfl
        cases x <;> simp [hrr]

/-- Theorem 3.1(b): Exact F_2^b XOR involution & cancellation: (u XOR v) XOR v = u. -/
theorem bxor_cancel_right {b : Nat} (u v : BitVecF2 b) :
    bxor (bxor u v) v = u := by
  induction u with
  | nil => cases v; rfl
  | cons x rest ih =>
      cases v with | cons y rest' =>
      simp only [bxor, ih rest']
      cases x <;> cases y <;> rfl

/-- Theorem 3.1(c): Exact head-tail split matching on (1 + b')-bit vectors:
    splitting into a 1-bit head and b'-bit tail, the full XOR vanishes iff BOTH
    head XOR vanishes AND tail XOR vanishes. -/
theorem head_tail_xor_split {b' : Nat} (h1 h2 : Bool) (t1 t2 : BitVecF2 b') :
    bxor (cons h1 t1) (cons h2 t2) = zero (b' + 1) ↔ (h1 = h2 ∧ t1 = t2) := by
  rw [bxor_eq_zero_iff]
  constructor
  · intro h; injection h with _ hh ht; exact ⟨hh, ht⟩
  · rintro ⟨rfl, rfl⟩; rfl

end BitVecF2

/-- Theorem 3.2 (Exact Two-Head Inclusion-Exclusion False-Tie Cancellation on Real Candidate Lists):
    Given two finite candidate lists `I0 : List α`, `I1 : List β` with decidable true-tie predicates
    `isTrue0 : α → Bool`, `isTrue1 : β → Bool`, define:
      T0 = I0.filter isTrue0,   F0 = I0.filter (fun x => !isTrue0 x),
      T1 = I1.filter isTrue1,   F1 = I1.filter (fun y => !isTrue1 y).
    Then:
      (a) Exact partition: |T0| + |F0| = |I0| and |T1| + |F1| = |I1|.
      (b) Exact false-tie product cancellation:
          |I0| * |I1| - |F0| * |F1| = |T0| * |I1| + |F0| * |T1|
                                    = |T0| * |I1| + |I0| * |T1| - |T0| * |T1|.
      In particular, EVERY false-tie pair in F0 × F1 cancels identically, leaving ONLY
      pairs where at least one head is a true tie! -/
theorem filter_partition_length {α : Type} (p : α → Bool) (xs : List α) :
    (xs.filter p).length + (xs.filter (fun x => !p x)).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x rest ih =>
      simp only [List.filter_cons, List.length_cons]
      cases hp : p x
      · simp [List.length_cons]; omega
      · simp [List.length_cons]; omega

theorem two_head_ie_false_tie_cancellation {α β : Type}
    (I0 : List α) (I1 : List β) (isTrue0 : α → Bool) (isTrue1 : β → Bool) :
    let n0 := I0.length
    let n1 := I1.length
    let t0 := (I0.filter isTrue0).length
    let f0 := (I0.filter (fun x => !isTrue0 x)).length
    let t1 := (I1.filter isTrue1).length
    let f1 := (I1.filter (fun y => !isTrue1 y)).length
    t0 + f0 = n0 ∧ t1 + f1 = n1 ∧
    n0 * n1 = f0 * f1 + t0 * n1 + f0 * t1 ∧
    n0 * n1 - f0 * f1 = t0 * n1 + f0 * t1 ∧
    (n0 * n1 - f0 * f1) + t0 * t1 = t0 * n1 + n0 * t1 := by
  have hp0 := filter_partition_length isTrue0 I0
  have hp1 := filter_partition_length isTrue1 I1
  generalize (I0.filter isTrue0).length = t0 at hp0 ⊢
  generalize (I0.filter (fun x => !isTrue0 x)).length = f0 at hp0 ⊢
  generalize (I1.filter isTrue1).length = t1 at hp1 ⊢
  generalize (I1.filter (fun y => !isTrue1 y)).length = f1 at hp1 ⊢
  have hexp1 : I0.length * I1.length = f0 * f1 + t0 * I1.length + f0 * t1 := by
    calc I0.length * I1.length
        = (t0 + f0) * I1.length := by rw [← hp0]
      _ = t0 * I1.length + f0 * I1.length := Nat.add_mul _ _ _
      _ = t0 * I1.length + f0 * (t1 + f1) := by rw [← hp1]
      _ = t0 * I1.length + (f0 * t1 + f0 * f1) := by rw [Nat.mul_add]
      _ = f0 * f1 + t0 * I1.length + f0 * t1 := by omega
  have hexp2 : t0 * t1 + f0 * t1 = I0.length * t1 := by
    rw [← Nat.add_mul, hp0]
  refine ⟨hp0, hp1, hexp1, by omega, by omega⟩

/-! ============================================================================
    PILLAR 4: BEHREND BALL SHELL PIGEONHOLE & PLANAR SEMIPERIMETER SURPLUS
    ============================================================================ -/

/-- Count elements of `xs` that map to shell radius `r` under `shell : α → Nat`. -/
def shellCount {α : Type} (shell : α → Nat) (xs : List α) (r : Nat) : Nat :=
  (xs.filter (fun x => decide (shell x = r))).length

def sumShellCounts {α : Type} (shell : α → Nat) (xs : List α) : Nat → Nat
  | 0 => shellCount shell xs 0
  | K + 1 => sumShellCounts shell xs K + shellCount shell xs (K + 1)

theorem sumShellCounts_eq_length {α : Type} (shell : α → Nat) (xs : List α) (K : Nat)
    (hbound : ∀ x ∈ xs, shell x ≤ K) :
    sumShellCounts shell xs K = xs.length := by
  induction xs with
  | nil =>
      induction K with
      | zero => rfl
      | succ k ihk => simp [sumShellCounts, shellCount, ihk]
  | cons a rest ih =>
      have ha : shell a ≤ K := hbound a (List.mem_cons_self ..)
      have hrest := ih (fun x hx => hbound x (List.mem_cons_of_mem a hx))
      have hstep : ∀ M : Nat, sumShellCounts shell (a :: rest) M =
          sumShellCounts shell rest M + (if shell a ≤ M then 1 else 0) := by
        intro M
        induction M with
        | zero =>
            simp only [sumShellCounts, shellCount, List.filter_cons]
            by_cases h0 : shell a = 0
            · simp [h0]
            · have hle0 : ¬ (shell a ≤ 0) := by omega
              simp [h0, hle0]
        | succ m ihm =>
            simp only [sumShellCounts, ihm, shellCount, List.filter_cons]
            by_cases hm : shell a = m + 1
            · have h1 : ¬ (shell a ≤ m) := by omega
              have h2 : shell a ≤ m + 1 := by omega
              simp only [decide_eq_true hm, ite_true, h1, ite_false, h2, List.length_cons]
              omega
            · by_cases hle : shell a ≤ m
              · have h2 : shell a ≤ m + 1 := by omega
                simp only [decide_eq_false hm, Bool.false_eq_true, ite_false, hle, ite_true, h2]
                omega
              · have h2 : ¬ (shell a ≤ m + 1) := by omega
                simp only [decide_eq_false hm, Bool.false_eq_true, ite_false, hle, h2]
                omega
      rw [hstep K, hrest]
      simp [ha, List.length_cons]

/-- Theorem 4.1 (Exact Behrend Sphere-Shell Pigeonhole Principle):
    For ANY finite set `S : List α` mapped to integer squared-norm shells `0 <= shell x <= K`
    (e.g., `S = {0, ..., d-1}^m` with `K = m * (d - 1)^2`), there exists a shell radius
    `R <= K` whose sphere slice satisfies `(K + 1) * |S_R| >= |S|`! -/
theorem behrend_shell_pigeonhole {α : Type} (shell : α → Nat) (S : List α) (K : Nat)
    (hbound : ∀ x ∈ S, shell x ≤ K) :
    ∃ R : Nat, R ≤ K ∧ S.length ≤ (K + 1) * shellCount shell S R := by
  have haux : ∀ M : Nat, ∃ R : Nat, R ≤ M ∧
      sumShellCounts shell S M ≤ (M + 1) * shellCount shell S R := by
    intro M
    induction M with
    | zero =>
        exact ⟨0, Nat.le_refl 0, by simp [sumShellCounts]⟩
    | succ m ihm =>
        rcases ihm with ⟨R₀, hR₀, hle0⟩
        by_cases hcmp : shellCount shell S R₀ ≤ shellCount shell S (m + 1)
        · refine ⟨m + 1, Nat.le_refl _, ?_⟩
          simp only [sumShellCounts]
          have hmul : (m + 1) * shellCount shell S R₀ ≤ (m + 1) * shellCount shell S (m + 1) :=
            Nat.mul_le_mul_left (m + 1) hcmp
          have hstep : (m + 1 + 1) * shellCount shell S (m + 1) =
              (m + 1) * shellCount shell S (m + 1) + shellCount shell S (m + 1) := Nat.succ_mul _ _
          omega
        · refine ⟨R₀, by omega, ?_⟩
          simp only [sumShellCounts]
          have hstep : (m + 1 + 1) * shellCount shell S R₀ =
              (m + 1) * shellCount shell S R₀ + shellCount shell S R₀ := Nat.succ_mul _ _
          omega
  rcases haux K with ⟨R, hRK, hle⟩
  rw [sumShellCounts_eq_length shell S K hbound] at hle
  exact ⟨R, hRK, hle⟩

/-- Theorem 4.2 (Exact Planar Semiperimeter Surplus & Strict Triangle Deficit Law):
    For any strictly non-degenerate integer triple (a, b, c) satisfying the triangle
    inequality a + b > c, b + c > a, c + a > b, let 2s = a + b + c. Then:
      (a) Each semiperimeter excess (2s - 2a), (2s - 2b), (2s - 2c) is strictly positive,
      (b) Exact Heron-form product identity:
          (a + b + c) * (b + c - a) * (c + a - b) * (a + b - c) > 0, and
      (c) Strict surplus under subdividing edge c into c1 + c2 with extra path e1 + e2 > c:
          (a + b + e1 + e2) - (a + b + c) = (e1 + e2) - c > 0. -/
theorem planar_semiperimeter_strict_pos (a b c : Nat)
    (hab : c < a + b) (hbc : a < b + c) (hca : b < c + a) :
    0 < (a + b + c) * (b + c - a) * (c + a - b) * (a + b - c) := by
  have h1 : 0 < a + b + c := by omega
  have h2 : 0 < b + c - a := by omega
  have h3 : 0 < c + a - b := by omega
  have h4 : 0 < a + b - c := by omega
  exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos h1 h2) h3) h4

theorem planar_subdivision_semiperimeter_gain (a b c e1 e2 : Nat)
    (hgain : c < e1 + e2) :
    a + b + c < a + b + (e1 + e2) ∧
    (a + b + (e1 + e2)) - (a + b + c) = (e1 + e2) - c := by
  omega

end SunflowerBehrendV2

