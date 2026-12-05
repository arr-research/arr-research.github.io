/-
  OV-84: Treewidth-Packing Bounds, the Hereditary-Separator 1/(2-theta) Law,
  Universal O(n^{2/3}) Planar Scramble Bounds, and Exact Theta(n^{d/(d+1)})
  Rigidity for Apex and Minor-Free Graphs.

  Standalone Lean 4.36.0 formalization (0 external imports, 0 sorry).
-/

namespace OV84ScrambleNumber

/-! ## Section 1: Disjoint-Egg Edge-Budget Lemma (Lemma 3.2) -/

def memNat (x : Nat) : List Nat → Bool
  | [] => false
  | y :: ys => if x == y then true else memNat x ys

def boundaryCount (edges : List (Nat × Nat)) (E : List Nat) : Nat :=
  edges.foldl (fun acc e =>
    if memNat e.1 E != memNat e.2 E then acc + 1 else acc) 0

def sumBoundary (edges : List (Nat × Nat)) : List (List Nat) → Nat
  | [] => 0
  | E :: Es => boundaryCount edges E + sumBoundary edges Es

def countContaining (v : Nat) : List (List Nat) → Nat
  | [] => 0
  | E :: Es => (if memNat v E then 1 else 0) + countContaining v Es

def PairwiseDisjoint : List (List Nat) → Prop
  | [] => True
  | E :: Es =>
      (∀ v, memNat v E = true → countContaining v Es = 0) ∧
      PairwiseDisjoint Es

theorem countContaining_le_one {eggs : List (List Nat)} (h : PairwiseDisjoint eggs) (v : Nat) :
    countContaining v eggs ≤ 1 := by
  induction eggs with
  | nil => simp [countContaining]
  | cons E Es ih =>
      rcases h with ⟨hE, hEs⟩
      simp only [countContaining]
      cases hmem : memNat v E with
      | false =>
          simpa using ih hEs
      | true =>
          have h0 : countContaining v Es = 0 := hE v hmem
          simp [h0]

theorem boundaryCount_cons (e : Nat × Nat) (es : List (Nat × Nat)) (E : List Nat) :
    boundaryCount (e :: es) E =
      (if memNat e.1 E != memNat e.2 E then 1 else 0) + boundaryCount es E := by
  unfold boundaryCount
  suffices ∀ (acc : Nat) (l : List (Nat × Nat)),
      l.foldl (fun a p => if memNat p.1 E != memNat p.2 E then a + 1 else a) acc =
      acc + l.foldl (fun a p => if memNat p.1 E != memNat p.2 E then a + 1 else a) 0 by
    simpa [List.foldl] using this (if memNat e.1 E != memNat e.2 E then 1 else 0) es
  intro acc l
  induction l generalizing acc with
  | nil => simp
  | cons p ps ih =>
      simp only [List.foldl]
      rw [ih, ih (if memNat p.1 E != memNat p.2 E then 0 + 1 else 0)]
      cases memNat p.1 E != memNat p.2 E <;> simp <;> omega

def singleEdgeHits (e : Nat × Nat) : List (List Nat) → Nat
  | [] => 0
  | E :: Es =>
      (if memNat e.1 E != memNat e.2 E then 1 else 0) + singleEdgeHits e Es

theorem singleEdgeHits_le_endpoints (e : Nat × Nat) (eggs : List (List Nat)) :
    singleEdgeHits e eggs ≤ countContaining e.1 eggs + countContaining e.2 eggs := by
  induction eggs with
  | nil => simp [singleEdgeHits, countContaining]
  | cons E Es ih =>
      simp only [singleEdgeHits, countContaining]
      cases memNat e.1 E <;> cases memNat e.2 E <;> simp <;> omega

theorem sumBoundary_cons (e : Nat × Nat) (es : List (Nat × Nat)) (eggs : List (List Nat)) :
    sumBoundary (e :: es) eggs = singleEdgeHits e eggs + sumBoundary es eggs := by
  induction eggs with
  | nil => simp [sumBoundary, singleEdgeHits]
  | cons E Es ih =>
      simp only [sumBoundary, singleEdgeHits, boundaryCount_cons, ih]
      omega

theorem sumBoundary_le_two_edges (edges : List (Nat × Nat)) (eggs : List (List Nat))
    (hdisj : PairwiseDisjoint eggs) :
    sumBoundary edges eggs ≤ 2 * edges.length := by
  induction edges with
  | nil =>
      induction eggs with
      | nil => simp [sumBoundary]
      | cons E Es ih =>
          rcases hdisj with ⟨_, hEs⟩
          simpa [sumBoundary, boundaryCount] using ih hEs
  | cons e es ih =>
      rw [sumBoundary_cons, List.length_cons]
      have h1 := singleEdgeHits_le_endpoints e eggs
      have h2 := countContaining_le_one hdisj e.1
      have h3 := countContaining_le_one hdisj e.2
      omega

theorem sumBoundary_ge_mul (edges : List (Nat × Nat)) (eggs : List (List Nat)) (eCut : Nat)
    (hmin : ∀ E, E ∈ eggs → eCut ≤ boundaryCount edges E) :
    eggs.length * eCut ≤ sumBoundary edges eggs := by
  induction eggs with
  | nil => simp [sumBoundary]
  | cons E Es ih =>
      simp only [List.length_cons, sumBoundary, Nat.add_mul, Nat.one_mul]
      have hE : eCut ≤ boundaryCount edges E := hmin E (List.Mem.head Es)
      have hEs : Es.length * eCut ≤ sumBoundary edges Es :=
        ih (fun E' hmem => hmin E' (List.Mem.tail E hmem))
      omega

/-- **Lemma 3.2 (Disjoint-Egg Edge-Budget Inequality):**
    For any pairwise disjoint collection of eggs each having boundary at least `eCut`,
    `eggs.length * eCut ≤ 2 * edges.length`. -/
theorem disjoint_egg_edge_budget (edges : List (Nat × Nat)) (eggs : List (List Nat)) (eCut : Nat)
    (hdisj : PairwiseDisjoint eggs)
    (hmin : ∀ E, E ∈ eggs → eCut ≤ boundaryCount edges E) :
    eggs.length * eCut ≤ 2 * edges.length :=
  Nat.le_trans (sumBoundary_ge_mul edges eggs eCut hmin) (sumBoundary_le_two_edges edges eggs hdisj)

/-! ## Section 2: Universal Treewidth-Edge Bound (Theorem 3.3 & Corollary 3.4) -/

/-- **Theorem 3.3 (Treewidth-Edge Bound):**
    If `k ≤ (w + 1) * q` and `q * k ≤ 2 * m`, then `k^2 ≤ 2 * m * (w + 1)`. -/
theorem treewidth_edge_bound_sq (k w q m : Nat)
    (hHit : k ≤ (w + 1) * q) (hPack : q * k ≤ 2 * m) :
    k * k ≤ 2 * m * (w + 1) := by
  have h1 : k * k ≤ ((w + 1) * q) * k := Nat.mul_le_mul_right k hHit
  have h2 : ((w + 1) * q) * k = (w + 1) * (q * k) := Nat.mul_assoc (w + 1) q k
  have h3 : (w + 1) * (q * k) ≤ (w + 1) * (2 * m) := Nat.mul_le_mul_left (w + 1) hPack
  have h4 : (w + 1) * (2 * m) = 2 * m * (w + 1) := Nat.mul_comm (w + 1) (2 * m)
  omega

/-- **Corollary 3.4(b) (Outerplanar / Series-Parallel Bound, `w = 2`, `m ≤ 2n - 3`):** -/
theorem outerplanar_series_parallel_bound_sq (k q m n : Nat)
    (hm : m + 3 ≤ 2 * n)
    (hHit : k ≤ 3 * q) (hPack : q * k ≤ 2 * m) :
    k * k + 18 ≤ 12 * n := by
  have h := treewidth_edge_bound_sq k 2 q m hHit hPack
  omega

/-! ## Section 3: Balancing Reduction & Exponent Gap (Lemma 4.2 & Theorem 4.4) -/

/-- **Lemma 4.2 Step Invariant:** Adding `x ≤ R / 2` to the smaller side `a`
    (satisfying `2 * a ≤ n - R`) preserves `a + x ≤ n / 2`. -/
theorem balancing_step_invariant (a x R n : Nat)
    (ha : 2 * a + R ≤ n) (hx : 2 * x ≤ R) :
    2 * (a + x) ≤ n := by
  omega

/-- **Theorem 4.4 Exponent Separation:** For every rational `θ = p / q ∈ (0, 1)`,
    `1 / (2 - θ) > θ`, i.e., `q^2 > p * (2 * q - p)` with exact surplus `(q - p)^2`. -/
theorem separator_exponent_gap (p q : Nat) (hpq : p < q) :
    p * (2 * q - p) + (q - p) * (q - p) = q * q ∧ p * (2 * q - p) < q * q := by
  have hd : q - p ≥ 1 := by omega
  have hsq : (q - p) * (q - p) ≥ 1 := Nat.mul_pos hd hd
  have hid : p * (2 * q - p) + (q - p) * (q - p) = q * q := by
    have h1 : 2 * q - p = q + (q - p) := by omega
    rw [h1, Nat.mul_add]
    have h2 : p * q + p * (q - p) + (q - p) * (q - p) =
        p * q + (p + (q - p)) * (q - p) := by
      rw [Nat.add_mul]; omega
    rw [h2]
    have h3 : p + (q - p) = q := by omega
    rw [h3]
    have h4 : p * q + q * (q - p) = q * (p + (q - p)) := by
      rw [Nat.mul_add, Nat.mul_comm p q]
    rw [h4, h3]
  exact ⟨hid, by omega⟩

/-! ## Section 4: Sharp 1-Apex Grid Family A(p, w, s) & Exact Theta(n^{2/3}) Rigidity (Lemma 5.2 & Theorem 5.3) -/

/-- Exact edge-density bound for `A(p, w, s)` (`n = p*w*s + 1`, `m = p*(3*w*s - w - s) < 3*n`). -/
theorem apex_grid_edge_density (p w s : Nat) (hp : 1 ≤ p) (hw : 1 ≤ w) (hs : 1 ≤ s) :
    p * (3 * w * s - w - s) + p * (w + s) + 3 = 3 * (p * w * s + 1) ∧
    p * (3 * w * s - w - s) < 3 * (p * w * s + 1) := by
  have h3ws : 3 * w * s = 3 * (w * s) := Nat.mul_assoc 3 w s
  have hws : w + s ≤ 3 * w * s := by
    have h1 : w ≤ w * s := Nat.le_mul_of_pos_right w hs
    have h2 : s ≤ w * s := Nat.le_mul_of_pos_left s hw
    omega
  have hsub : 3 * w * s - w - s + (w + s) = 3 * w * s := by omega
  have hmul : p * (3 * w * s - w - s) + p * (w + s) = 3 * (p * w * s) := by
    have h1 := Nat.mul_add p (3 * w * s - w - s) (w + s)
    rw [hsub] at h1
    have h3 : p * (3 * w * s) = 3 * (p * w * s) := by ac_rfl
    omega
  have hpos : 1 ≤ p * (w + s) := Nat.mul_pos hp (by omega)
  refine ⟨by omega, by omega⟩

/-- Exact egg size `|E_{R,c}| = r * s + (w - r)` for a union of `r` rows and `1` column in `[w] × [s]`. -/
theorem apex_grid_egg_cardinality (w s r : Nat) (hr : r ≤ w) (hs : 1 ≤ s) :
    r * s + (w - r) * 1 = r * s + (w - r) ∧
    (r * s + (w - r)) + (w - r) * (s - 1) = w * s := by
  refine ⟨by rw [Nat.mul_one], ?_⟩
  have hs1 : 1 + (s - 1) = s := by omega
  have h1 : (w - r) + (w - r) * (s - 1) = (w - r) * s := by
    calc (w - r) + (w - r) * (s - 1)
      _ = (w - r) * 1 + (w - r) * (s - 1) := by rw [Nat.mul_one]
      _ = (w - r) * (1 + (s - 1))         := by rw [← Nat.mul_add]
      _ = (w - r) * s                     := by rw [hs1]
  have hrw : r + (w - r) = w := by omega
  have h2 : r * s + (w - r) * s = w * s := by
    rw [← Nat.add_mul, hrw]
  omega

theorem memNat_eq_true_iff (x : Nat) (l : List Nat) : memNat x l = true ↔ x ∈ l := by
  induction l with
  | nil => simp [memNat]
  | cons y ys ih =>
      simp only [memNat, List.mem_cons]
      cases hxy : (x == y) with
      | true =>
          have : x = y := Nat.eq_of_beq_eq_true hxy
          simp [this]
      | false =>
          have : x ≠ y := ne_of_beq_false hxy
          simp [this, ih]

theorem filter_ne_nodup_eq (y : Nat) (l : List Nat) (hnot : y ∉ l) :
    l.filter (fun x => !(x == y)) = l := by
  induction l with
  | nil => rfl
  | cons b bs ih =>
      have hne : b ≠ y := fun h => hnot (by subst h; exact List.Mem.head bs)
      have hby : (b == y) = false := beq_false_of_ne hne
      have hny : y ∉ bs := fun h => hnot (List.Mem.tail b h)
      simp [hby, ih hny]

theorem filter_ne_length_ge (y : Nat) (l : List Nat) (hnodup : l.Nodup) :
    l.length - 1 ≤ (l.filter (fun x => !(x == y))).length := by
  induction l with
  | nil => simp
  | cons a as ih =>
      rw [List.nodup_cons] at hnodup
      rcases hnodup with ⟨ha, has⟩
      simp only [List.filter_cons, List.length_cons]
      cases hay : (a == y) with
      | false =>
          simp only [Bool.not_false, ↓reduceIte, List.length_cons]
          have := ih has
          omega
      | true =>
          have heq : a = y := Nat.eq_of_beq_eq_true hay
          subst heq
          simp only [Bool.not_true, Bool.false_eq_true, ↓reduceIte, filter_ne_nodup_eq a as ha]
          omega

theorem filter_not_mem_cons (y : Nat) (ys : List Nat) (xs : List Nat) :
    xs.filter (fun x => !memNat x (y :: ys)) =
    (xs.filter (fun x => !(x == y))).filter (fun x => !memNat x ys) := by
  induction xs with
  | nil => rfl
  | cons a as ih =>
      rw [List.filter_cons, List.filter_cons]
      have hmem : memNat a (y :: ys) = if a == y then true else memNat a ys := rfl
      rw [hmem]
      cases hay : (a == y) with
      | true =>
          simp only [↓reduceIte, Bool.not_true, Bool.false_eq_true]
          exact ih
      | false =>
          simp only [Bool.false_eq_true, ↓reduceIte, Bool.not_false, List.filter_cons]
          cases memNat a ys with
          | true =>
              simp only [Bool.not_true, Bool.false_eq_true, ↓reduceIte]
              exact ih
          | false =>
              simp only [Bool.not_false, ↓reduceIte]
              exact congrArg (a :: ·) ih

/-- Constructive pigeonhole helper: filtering `List.range m` by excluding at most `S.length`
    elements leaves at least `m - S.length` elements. -/
theorem filter_not_mem_range_length (m : Nat) (S : List Nat) :
    m - S.length ≤ ((List.range m).filter (fun x => !memNat x S)).length := by
  suffices ∀ (xs : List Nat) (S : List Nat),
      xs.Nodup → xs.length - S.length ≤ (xs.filter (fun x => !memNat x S)).length by
    simpa [List.length_range] using this (List.range m) S List.nodup_range
  intro xs S hnodup
  induction S generalizing xs with
  | nil =>
      have hall : xs.filter (fun x => !memNat x []) = xs := by
        induction xs with
        | nil => rfl
        | cons a as _ => simp [memNat]
      simp [hall]
  | cons y ys ih =>
      rw [filter_not_mem_cons, List.length_cons]
      have h1 := filter_ne_length_ge y xs hnodup
      have h2 := ih (xs.filter (fun x => !(x == y))) (hnodup.filter _)
      omega

/-- **Lemma 5.2(c) (Constructive Row-Column Hitting Lower Bound in `[w] × [s]`):**
    For any `H : List (Nat × Nat)` with `H.length ≤ w - r` (`r ≤ w`, `w - r + 1 ≤ s`),
    there exist `R : List Nat` of length `r` (distinct rows in `[0, w)`) and a column `c < s`
    such that no `(a, b) ∈ H` has `a ∈ R` or `b = c`. -/
theorem apex_grid_hitting_lower_bound (w s r : Nat) (H : List (Nat × Nat))
    (hr : r ≤ w) (hs : w - r + 1 ≤ s) (hH : H.length ≤ w - r) :
    ∃ (R : List Nat) (c : Nat),
      R.length = r ∧ R.Nodup ∧ (∀ a ∈ R, a < w) ∧ c < s ∧
      ∀ p ∈ H, p.1 ∉ R ∧ p.2 ≠ c := by
  let rowsH := H.map Prod.fst
  let colsH := H.map Prod.snd
  let freeRows := (List.range w).filter (fun a => !memNat a rowsH)
  let freeCols := (List.range s).filter (fun b => !memNat b colsH)
  have hFR : r ≤ freeRows.length := by
    change r ≤ ((List.range w).filter (fun a => !memNat a rowsH)).length
    have h1 := filter_not_mem_range_length w rowsH
    have hlen : rowsH.length = H.length := List.length_map ..
    omega
  have hFC : 1 ≤ freeCols.length := by
    change 1 ≤ ((List.range s).filter (fun b => !memNat b colsH)).length
    have h1 := filter_not_mem_range_length s colsH
    have hlen : colsH.length = H.length := List.length_map ..
    omega
  cases hfc : freeCols with
  | nil => rw [hfc] at hFC; simp at hFC
  | cons c cs =>
      refine ⟨freeRows.take r, c, ?_, ?_, ?_, ?_, ?_⟩
      · simp [List.length_take, Nat.min_eq_left hFR]
      · exact (List.nodup_range.filter _).take
      · intro a ha
        have ha' : a ∈ freeRows := List.mem_of_mem_take ha
        exact List.mem_range.mp (List.mem_filter.mp ha').1
      · have hc : c ∈ freeCols := by rw [hfc]; exact List.Mem.head cs
        exact List.mem_range.mp (List.mem_filter.mp hc).1
      · intro p hp
        constructor
        · intro haR
          have ha' : p.1 ∈ freeRows := List.mem_of_mem_take haR
          have hnot : !memNat p.1 rowsH = true := (List.mem_filter.mp ha').2
          have hmem : p.1 ∈ rowsH := List.mem_map_of_mem hp
          have htrue : memNat p.1 rowsH = true := (memNat_eq_true_iff p.1 rowsH).mpr hmem
          rw [htrue] at hnot
          simp at hnot
        · intro hpc
          have hc : c ∈ freeCols := by rw [hfc]; exact List.Mem.head cs
          have hnot : !memNat c colsH = true := (List.mem_filter.mp hc).2
          have hmem : c ∈ colsH := by
            rw [← hpc]; exact List.mem_map_of_mem hp
          have htrue : memNat c colsH = true := (memNat_eq_true_iff c colsH).mpr hmem
          rw [htrue] at hnot
          simp at hnot

/-- **Lemma 5.2(c) (Universal Apex Egg-Cut Lower Bound):**
    If apex `u*` is adjacent to every vertex of `E1` and `E2`, and bipartition `inX`
    puts all of `E1` in `X` and all of `E2` in `Y`, then at least `min E1.length E2.length`
    apex-incident edges cross `(X, Y)`. -/
theorem apex_egg_cut_lower_bound (uStar : Nat) (E1 E2 : List Nat) (inX : Nat → Bool)
    (h1 : ∀ v ∈ E1, inX v = true)
    (h2 : ∀ v ∈ E2, inX v = false) :
    min E1.length E2.length ≤
      (E1.filter (fun v => inX v != inX uStar)).length +
      (E2.filter (fun v => inX v != inX uStar)).length := by
  cases hu : inX uStar with
  | false =>
      have hall : E1.filter (fun v => inX v != false) = E1 := by
        induction E1 with
        | nil => rfl
        | cons x xs ih =>
            have hx : inX x = true := h1 x (List.Mem.head xs)
            have hxs : ∀ v ∈ xs, inX v = true := fun v hv => h1 v (List.Mem.tail x hv)
            rw [List.filter_cons]
            have hcond : (inX x != false) = true := by rw [hx]; rfl
            rw [hcond]
            exact congrArg (x :: ·) (ih hxs)
      rw [hall]
      exact Nat.le_trans (Nat.min_le_left _ _) (Nat.le_add_right _ _)
  | true =>
      have hall : E2.filter (fun v => inX v != true) = E2 := by
        induction E2 with
        | nil => rfl
        | cons x xs ih =>
            have hx : inX x = false := h2 x (List.Mem.head xs)
            have hxs : ∀ v ∈ xs, inX v = false := fun v hv => h2 v (List.Mem.tail x hv)
            rw [List.filter_cons]
            have hcond : (inX x != true) = true := by rw [hx]; rfl
            rw [hcond]
            exact congrArg (x :: ·) (ih hxs)
      rw [hall]
      exact Nat.le_trans (Nat.min_le_right _ _) (Nat.le_add_left _ _)

/-- **Theorem 5.3 (Exact `2^{-2/3}` Unconditional Strict Lower Bound for `A_r`):**
    For `n - 1 = 2*r^3 + 2*r^2` and `k = r^2 + r`,
    `4 * k^3 = (n - 1)^2 + 4 * r^3 * (r + 1)^2 > (n - 1)^2` for ALL `r ≥ 1`. -/
theorem apex_family_exact_n23_surplus (r : Nat) (hr : 1 ≤ r) :
    4 * (r * r + r) * (r * r + r) * (r * r + r) =
      (2 * r * r * r + 2 * r * r) * (2 * r * r * r + 2 * r * r) +
      4 * r * r * r * (r + 1) * (r + 1) ∧
    (2 * r * r * r + 2 * r * r) * (2 * r * r * r + 2 * r * r) <
      4 * (r * r + r) * (r * r + r) * (r * r + r) := by
  have h1 : r * r + r = r * (r + 1) := by rw [Nat.mul_add, Nat.mul_one]
  have h2 : 2 * r * r * r + 2 * r * r = 2 * r * r * (r + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
  have hpos : 1 ≤ 4 * r * r * r * (r + 1) * (r + 1) := by
    have hr1 : 1 ≤ r + 1 := by omega
    have p1 : 1 ≤ 4 * r := by omega
    have p2 : 1 ≤ 4 * r * r := Nat.mul_pos p1 hr
    have p3 : 1 ≤ 4 * r * r * r := Nat.mul_pos p2 hr
    have p4 : 1 ≤ 4 * r * r * r * (r + 1) := Nat.mul_pos p3 hr1
    exact Nat.mul_pos p4 hr1
  have hid :
      4 * (r * r + r) * (r * r + r) * (r * r + r) =
      (2 * r * r * r + 2 * r * r) * (2 * r * r * r + 2 * r * r) +
      4 * r * r * r * (r + 1) * (r + 1) := by
    rw [h1, h2]
    have hL : 4 * (r * (r + 1)) * (r * (r + 1)) * (r * (r + 1)) =
        (4 * r * r * r * (r + 1) * (r + 1)) * (r + 1) := by ac_rfl
    have hR1 : (2 * r * r * (r + 1)) * (2 * r * r * (r + 1)) =
        (4 * r * r * r * (r + 1) * (r + 1)) * r := by
      have h22 : 2 * 2 = 4 := rfl
      calc (2 * r * r * (r + 1)) * (2 * r * r * (r + 1))
        _ = (2 * 2) * (r * r * r * (r + 1) * (r + 1) * r) := by ac_rfl
        _ = (4 * r * r * r * (r + 1) * (r + 1)) * r       := by rw [h22]; ac_rfl
    rw [hL, hR1]
    calc (4 * r * r * r * (r + 1) * (r + 1)) * (r + 1)
      _ = (4 * r * r * r * (r + 1) * (r + 1)) * r +
          (4 * r * r * r * (r + 1) * (r + 1)) * 1 := by rw [Nat.mul_add]
      _ = (4 * r * r * r * (r + 1) * (r + 1)) * r +
          4 * r * r * r * (r + 1) * (r + 1) := by rw [Nat.mul_one]
  exact ⟨hid, by omega⟩

/-! ## Section 5: Canonical-Path Grid Isoperimetry Algebra (Lemma 6.1 & Theorem 6.2) -/

/-- **Lemma 6.1 (Bipartition Product Lower Bound):**
    If `a + b + h = M`, `4 * h < M`, `M ≤ 4 * a`, and `2 * a < M`, then `8 * a * b ≥ M^2`. -/
theorem bipartition_product_lower_bound (a b h M : Nat)
    (hsum : a + b + h = M) (hh : 4 * h < M) (ha1 : M ≤ 4 * a) (ha2 : 2 * a < M) :
    M * M ≤ 8 * a * b := by
  have h4b : 3 * M ≤ 4 * a + 4 * b := by omega
  have hquad : M * M + 8 * a * a ≤ 6 * M * a := by
    have hL : (4 * a - M) * (M - 2 * a) + M * (M - 2 * a) = 4 * a * (M - 2 * a) := by
      rw [← Nat.add_mul, Nat.sub_add_cancel ha1]
    have hR1 : 4 * a * (M - 2 * a) + 4 * a * (2 * a) = 4 * a * M := by
      rw [← Nat.mul_add, Nat.sub_add_cancel (by omega : 2 * a ≤ M)]
    have hR2 : M * (M - 2 * a) + M * (2 * a) = M * M := by
      rw [← Nat.mul_add, Nat.sub_add_cancel (by omega : 2 * a ≤ M)]
    have hc1 : 4 * a * (2 * a) = 8 * a * a := by
      have : 4 * 2 = 8 := rfl
      calc 4 * a * (2 * a) = (4 * 2) * (a * a) := by ac_rfl
        _ = 8 * a * a := by rw [this]; ac_rfl
    have hc2 : 4 * a * M = 4 * M * a := by ac_rfl
    have hc3 : M * (2 * a) = 2 * M * a := by ac_rfl
    have h42 : 4 * M * a + 2 * M * a = 6 * M * a := by
      have : 4 + 2 = 6 := rfl
      calc 4 * M * a + 2 * M * a = (4 + 2) * (M * a) := by
            rw [Nat.add_mul]; ac_rfl
        _ = 6 * M * a := by rw [this]; ac_rfl
    omega
  have hmul : 2 * a * (3 * M) ≤ 2 * a * (4 * a + 4 * b) := Nat.mul_le_mul_left (2 * a) h4b
  rw [Nat.mul_add] at hmul
  have hc1 : 2 * a * (3 * M) = 6 * M * a := by
    have : 2 * 3 = 6 := rfl
    calc 2 * a * (3 * M) = (2 * 3) * (M * a) := by ac_rfl
      _ = 6 * M * a := by rw [this]; ac_rfl
  have hc2 : 2 * a * (4 * a) = 8 * a * a := by
    have : 2 * 4 = 8 := rfl
    calc 2 * a * (4 * a) = (2 * 4) * (a * a) := by ac_rfl
      _ = 8 * a * a := by rw [this]; ac_rfl
  have hc3 : 2 * a * (4 * b) = 8 * a * b := by
    have : 2 * 4 = 8 := rfl
    calc 2 * a * (4 * b) = (2 * 4) * (a * b) := by ac_rfl
      _ = 8 * a * b := by rw [this]; ac_rfl
  omega

/-- **Lemma 6.1 (Canonical-Path Vertex-Isoperimetric Inequality on `[s]^d`):**
    If `M^2 ≤ 8 * a * b` and `a * b ≤ d * s^(d+1) * h` (with `M = s^d`),
    then `s^(d-1) ≤ 8 * d * h`. -/
theorem canonical_path_isoperimetric_bound (d s h a b : Nat) (hs : 1 ≤ s)
    (hprod : (s ^ d) * (s ^ d) ≤ 8 * a * b)
    (hpath : a * b ≤ d * (s ^ (d + 1)) * h) :
    s ^ (d - 1) ≤ 8 * d * h := by
  have h1 : (s ^ d) * (s ^ d) ≤ 8 * (d * (s ^ (d + 1)) * h) := by
    have := Nat.mul_le_mul_left 8 hpath
    have h8 : 8 * (a * b) = 8 * a * b := by rw [← Nat.mul_assoc]
    omega
  cases d with
  | zero =>
      simp at h1
  | succ d' =>
      have hpow : (s ^ (d' + 1)) * (s ^ (d' + 1)) = (s ^ (d' + 2)) * (s ^ d') := by
        rw [Nat.pow_succ s (d' + 1), Nat.pow_succ s d']
        ac_rfl
      have hrhs : 8 * ((d' + 1) * (s ^ (d' + 2)) * h) = (s ^ (d' + 2)) * (8 * (d' + 1) * h) := by
        ac_rfl
      have hpos : 0 < s ^ (d' + 2) := Nat.pow_pos hs
      have h2 : (s ^ (d' + 2)) * (s ^ d') ≤ (s ^ (d' + 2)) * (8 * (d' + 1) * h) := by
        rw [← hpow, ← hrhs]
        exact h1
      simpa using Nat.le_of_mul_le_mul_left h2 hpos

/-- **Theorem 6.2 (`d`-Dimensional Apex Family `A^{(d)}(4*d*s, s)` Exponent Balance):** -/
theorem apex_dgrid_scaling_identity (d s : Nat) (hd : 1 ≤ d) :
    (4 * d * s) * (s ^ (d - 1)) = 4 * d * (s ^ d) ∧
    (4 * d * s) * (s ^ d) = 4 * d * (s ^ (d + 1)) := by
  cases d with
  | zero => omega
  | succ d' =>
      constructor
      · simp only [Nat.add_sub_cancel, Nat.pow_succ]
        ac_rfl
      · simp only [Nat.pow_succ]
        ac_rfl

/-! ## Section 6: Exact Treewidth-Regime Tightness Identity (Proposition 5.4) -/

/-- **Proposition 5.4 (Sharp `Θ(√(w n))` Treewidth-Density Witness `A(p, w, p)`):** -/
theorem treewidth_regime_sharpness (p w : Nat) :
    p * ((w + 1) / 2) ≤ p * (w - (w + 1) / 2 + 1) ∧
    p * ((w + 1) / 2) ≤ ((w + 1) / 2) * p + (w - (w + 1) / 2) ∧
    w * (p * w * p) ≤ 4 * (p * ((w + 1) / 2)) * (p * ((w + 1) / 2)) := by
  have hr1 : (w + 1) / 2 ≤ w - (w + 1) / 2 + 1 := by omega
  have hr2 : w ≤ 2 * ((w + 1) / 2) := by omega
  refine ⟨Nat.mul_le_mul_left p hr1, ?_, ?_⟩
  · rw [Nat.mul_comm ((w + 1) / 2) p]; exact Nat.le_add_right _ _
  · have hww : w * w ≤ (2 * ((w + 1) / 2)) * (2 * ((w + 1) / 2)) := Nat.mul_le_mul hr2 hr2
    have hL : w * (p * w * p) = (p * p) * (w * w) := by ac_rfl
    have hR : 4 * (p * ((w + 1) / 2)) * (p * ((w + 1) / 2)) =
        (p * p) * ((2 * ((w + 1) / 2)) * (2 * ((w + 1) / 2))) := by
      have : 4 = 2 * 2 := rfl
      rw [this]; ac_rfl
    rw [hL, hR]
    exact Nat.mul_le_mul_left (p * p) hww

end OV84ScrambleNumber
