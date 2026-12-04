/-
  FairDivisionMMSV2.lean
  Standalone zero-dependency Lean 4.36.0 formalization
  (0 sorry, 0 native_decide, 0 custom axioms, 0 warnings)
  for ARR-2026-41TR9NBJVV9QKVP1 v2:
  End-to-End Additive Fair Division, Valid Reduction, Ordered-Instance MMS
  Reduction, Constructive 1/2-MMS Bag-Filling, Discrete Abel/Slot/Markov
  Potential Laws, and Branch-and-Bound Exact-MMS Certificate Soundness.
-/

namespace FairDivisionMMSV2

/-! ============================================================================
    SECTION 0: EXACT LIST ARITHMETIC & BASIC COMBINATORICS (ZERO MATHLIB)
    ============================================================================ -/

def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

def listSumInt : List Int → Int
  | [] => 0
  | x :: xs => x + listSumInt xs

def listMin : List Nat → Nat
  | [] => 0
  | [x] => x
  | x :: y :: rest => Nat.min x (listMin (y :: rest))

def listMax : List Nat → Nat
  | [] => 0
  | x :: xs => Nat.max x (listMax xs)

def bundleVal (v : Nat → Nat) (b : List Nat) : Nat :=
  listSum (b.map v)

def countItem (e : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if x = e then 1 else 0) + countItem e xs

def removeFirst (e : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if x = e then xs else x :: removeFirst e xs

theorem listSum_append (xs ys : List Nat) :
    listSum (xs ++ ys) = listSum xs + listSum ys := by
  induction xs with
  | nil => simp [listSum]
  | cons x xs ih => simp [listSum, ih, Nat.add_assoc]

theorem bundleVal_append (v : Nat → Nat) (b₁ b₂ : List Nat) :
    bundleVal v (b₁ ++ b₂) = bundleVal v b₁ + bundleVal v b₂ := by
  unfold bundleVal
  rw [List.map_append, listSum_append]

theorem bundleVal_cons (v : Nat → Nat) (e : Nat) (b : List Nat) :
    bundleVal v (e :: b) = v e + bundleVal v b := rfl

theorem listMin_le_of_mem {xs : List Nat} {x : Nat} (hmem : x ∈ xs) :
    listMin xs ≤ x := by
  induction xs with
  | nil => cases hmem
  | cons a rest ih =>
      cases rest with
      | nil =>
          simp only [List.mem_singleton] at hmem
          subst hmem
          simp [listMin]
      | cons b bs =>
          simp only [listMin]
          rcases List.mem_cons.mp hmem with rfl | hrest
          · exact Nat.min_le_left _ _
          · exact Nat.le_trans (Nat.min_le_right _ _) (ih hrest)

theorem le_listMin_of_forall {xs : List Nat} {t : Nat} (hne : xs ≠ [])
    (hall : ∀ x ∈ xs, t ≤ x) : t ≤ listMin xs := by
  induction xs with
  | nil => contradiction
  | cons a rest ih =>
      cases rest with
      | nil =>
          simp only [listMin]
          exact hall a (List.mem_cons_self ..)
      | cons b bs =>
          simp only [listMin]
          have ha : t ≤ a := hall a (List.mem_cons_self ..)
          have hr : t ≤ listMin (b :: bs) := ih (List.cons_ne_nil _ _)
            (fun x hx => hall x (List.mem_cons_of_mem a hx))
          exact Nat.le_min.mpr ⟨ha, hr⟩

theorem listMax_ge_of_mem {xs : List Nat} {x : Nat} (hmem : x ∈ xs) :
    x ≤ listMax xs := by
  induction xs with
  | nil => cases hmem
  | cons a rest ih =>
      simp only [listMax]
      rcases List.mem_cons.mp hmem with rfl | hrest
      · exact Nat.le_max_left _ _
      · exact Nat.le_trans (ih hrest) (Nat.le_max_right _ _)

theorem listMax_le_of_forall {xs : List Nat} {t : Nat}
    (hall : ∀ x ∈ xs, x ≤ t) : listMax xs ≤ t := by
  induction xs with
  | nil => simp [listMax]
  | cons a rest ih =>
      simp only [listMax]
      have ha : a ≤ t := hall a (List.mem_cons_self ..)
      have hr : listMax rest ≤ t := ih (fun x hx => hall x (List.mem_cons_of_mem a hx))
      exact Nat.max_le.mpr ⟨ha, hr⟩

theorem mul_listMin_le_listSum (xs : List Nat) :
    xs.length * listMin xs ≤ listSum xs := by
  induction xs with
  | nil => simp [listSum, listMin]
  | cons a rest ih =>
      cases rest with
      | nil => simp [listSum, listMin]
      | cons b bs =>
          have hle1 : listMin (a :: b :: bs) ≤ a := Nat.min_le_left _ _
          have hle2 : listMin (a :: b :: bs) ≤ listMin (b :: bs) := Nat.min_le_right _ _
          have hmul : (b :: bs).length * listMin (a :: b :: bs) ≤ (b :: bs).length * listMin (b :: bs) :=
            Nat.mul_le_mul_left _ hle2
          have hstep : (a :: b :: bs).length * listMin (a :: b :: bs) =
              (b :: bs).length * listMin (a :: b :: bs) + listMin (a :: b :: bs) := by
            simp only [List.length_cons, Nat.succ_mul]
          have hsum_step : listSum (a :: b :: bs) = a + listSum (b :: bs) := rfl
          omega

theorem listSum_le_mul_listMax (xs : List Nat) :
    listSum xs ≤ xs.length * listMax xs := by
  induction xs with
  | nil => simp [listSum, listMax]
  | cons a rest ih =>
      have hle1 : a ≤ listMax (a :: rest) := Nat.le_max_left _ _
      have hle2 : listMax rest ≤ listMax (a :: rest) := Nat.le_max_right _ _
      have hmul : rest.length * listMax rest ≤ rest.length * listMax (a :: rest) :=
        Nat.mul_le_mul_left _ hle2
      have hstep : (a :: rest).length * listMax (a :: rest) =
          rest.length * listMax (a :: rest) + listMax (a :: rest) := by
        simp only [List.length_cons, Nat.succ_mul]
      simp only [listSum]
      omega

theorem countItem_append (e : Nat) (xs ys : List Nat) :
    countItem e (xs ++ ys) = countItem e xs + countItem e ys := by
  induction xs with
  | nil => simp [countItem]
  | cons x xs ih => simp [countItem, ih, Nat.add_assoc]

theorem countItem_pos_iff_mem (e : Nat) (xs : List Nat) :
    0 < countItem e xs ↔ e ∈ xs := by
  induction xs with
  | nil => simp [countItem]
  | cons x xs ih =>
      simp only [countItem, List.mem_cons]
      by_cases h : x = e
      · subst h; simp only [ite_true, true_or, iff_true]; omega
      · simp [h, ih, Ne.symm h]

theorem bundleVal_removeFirst_of_mem (v : Nat → Nat) (e : Nat) (xs : List Nat) (hmem : e ∈ xs) :
    bundleVal v (removeFirst e xs) + v e = bundleVal v xs := by
  induction xs with
  | nil => cases hmem
  | cons x rest ih =>
      simp only [removeFirst]
      by_cases h : x = e
      · subst h; simp [bundleVal, listSum, Nat.add_comm]
      · rcases List.mem_cons.mp hmem with rfl | hrest
        · exact absurd rfl h
        · simp only [h, ite_false, bundleVal_cons]
          have := ih hrest
          omega

theorem countItem_removeFirst_self (e : Nat) (xs : List Nat) (hmem : e ∈ xs) :
    countItem e (removeFirst e xs) + 1 = countItem e xs := by
  induction xs with
  | nil => cases hmem
  | cons x rest ih =>
      simp only [removeFirst, countItem]
      by_cases h : x = e
      · subst h; simp [Nat.add_comm]
      · rcases List.mem_cons.mp hmem with rfl | hrest
        · exact absurd rfl h
        · simp only [h, ite_false, countItem]
          have := ih hrest
          omega

theorem countItem_removeFirst_other (e y : Nat) (xs : List Nat) (hne : y ≠ e) :
    countItem y (removeFirst e xs) = countItem y xs := by
  induction xs with
  | nil => rfl
  | cons x rest ih =>
      simp only [removeFirst]
      by_cases h : x = e
      · subst h
        have hne' : x ≠ y := Ne.symm hne
        simp [countItem, hne']
      · simp only [h, ite_false, countItem, ih]

theorem mem_removeFirst_imp {e y : Nat} {xs : List Nat} (h : y ∈ removeFirst e xs) :
    y ∈ xs := by
  induction xs with
  | nil => simp [removeFirst] at h
  | cons x rest ih =>
      simp only [removeFirst] at h
      by_cases hx : x = e
      · simp only [hx, ite_true] at h
        exact List.mem_cons_of_mem x h
      · simp only [hx, ite_false, List.mem_cons] at h
        rcases h with rfl | hr
        · exact List.mem_cons_self ..
        · exact List.mem_cons_of_mem x (ih hr)

theorem bundleVal_le_of_count_le (v : Nat → Nat) (xs ys : List Nat)
    (hcnt : ∀ e, countItem e xs ≤ countItem e ys) :
    bundleVal v xs ≤ bundleVal v ys := by
  induction xs generalizing ys with
  | nil => simp [bundleVal, listSum]
  | cons x rest ih =>
      have hx_pos : 0 < countItem x (x :: rest) := by
        simp only [countItem, ite_true]; omega
      have hx_ys : 0 < countItem x ys := Nat.lt_of_lt_of_le hx_pos (hcnt x)
      have hx_mem : x ∈ ys := (countItem_pos_iff_mem x ys).mp hx_ys
      have hcnt' : ∀ e, countItem e rest ≤ countItem e (removeFirst x ys) := by
        intro e
        by_cases he : e = x
        · subst he
          have h1 := countItem_removeFirst_self e ys hx_mem
          have h2 := hcnt e
          simp only [countItem, ite_true] at h2
          omega
        · rw [countItem_removeFirst_other x e ys he]
          have h2 := hcnt e
          have hne : x ≠ e := Ne.symm he
          simp only [countItem, hne, ite_false, Nat.zero_add] at h2
          exact h2
      have hrec := ih (removeFirst x ys) hcnt'
      have hrem := bundleVal_removeFirst_of_mem v x ys hx_mem
      simp only [bundleVal_cons]
      omega

theorem bundleVal_eq_of_count_eq (v : Nat → Nat) (xs ys : List Nat)
    (hcnt : ∀ e, countItem e xs = countItem e ys) :
    bundleVal v xs = bundleVal v ys := by
  have h1 := bundleVal_le_of_count_le v xs ys (fun e => Nat.le_of_eq (hcnt e))
  have h2 := bundleVal_le_of_count_le v ys xs (fun e => Nat.le_of_eq (hcnt e).symm)
  omega

/-! ============================================================================
    PILLAR 1: ADDITIVE FAIR DIVISION, PARTITIONS, MMS BOUNDS & NON-TIGHTNESS
    ============================================================================ -/

/-- Exact flatten of a list of bundles. -/
def flattenBundles : List (List Nat) → List Nat
  | [] => []
  | b :: bs => b ++ flattenBundles bs

/-- An exact n-partition P of item multiset `items`:
    P has exactly n bundles and every item occurs in flattenBundles P
    with the exact same multiplicity as in `items`. -/
def ValidPartition (n : Nat) (items : List Nat) (P : List (List Nat)) : Prop :=
  P.length = n ∧ ∀ e : Nat, countItem e (flattenBundles P) = countItem e items

/-- A partial disjoint allocation of subsets of `items` into n bundles
    (each item appears at most as many times as in `items`). -/
def ValidSubAllocation (n : Nat) (items : List Nat) (A : List (List Nat)) : Prop :=
  A.length = n ∧ ∀ e : Nat, countItem e (flattenBundles A) ≤ countItem e items

def minBundleVal (v : Nat → Nat) (P : List (List Nat)) : Nat :=
  listMin (P.map (bundleVal v))

def maxBundleVal (c : Nat → Nat) (P : List (List Nat)) : Nat :=
  listMax (P.map (bundleVal c))

def maxItemVal (c : Nat → Nat) (items : List Nat) : Nat :=
  listMax (items.map c)

theorem listSum_map_bundleVal_eq_flatten (v : Nat → Nat) (P : List (List Nat)) :
    listSum (P.map (bundleVal v)) = bundleVal v (flattenBundles P) := by
  induction P with
  | nil => simp [flattenBundles, bundleVal, listSum]
  | cons b bs ih =>
      simp only [List.map_cons, listSum, flattenBundles, bundleVal_append, ih]

theorem validPartition_sum_eq {n : Nat} {items : List Nat} {P : List (List Nat)}
    (hP : ValidPartition n items P) (v : Nat → Nat) :
    listSum (P.map (bundleVal v)) = bundleVal v items := by
  rw [listSum_map_bundleVal_eq_flatten]
  exact bundleVal_eq_of_count_eq v (flattenBundles P) items hP.2

/-- Theorem 1.1 (Universal Goods MMS Upper Bound):
    For any n >= 1, any additive valuation v, and any exact n-partition P of `items`,
    n * minBundleVal v P <= bundleVal v items (hence minBundleVal v P <= total / n). -/
theorem goods_partition_min_le_avg {n : Nat} {items : List Nat} {P : List (List Nat)}
    (hP : ValidPartition n items P) (v : Nat → Nat) :
    n * minBundleVal v P ≤ bundleVal v items := by
  have h1 := mul_listMin_le_listSum (P.map (bundleVal v))
  rw [List.length_map, hP.1, validPartition_sum_eq hP v] at h1
  exact h1

theorem goods_partition_min_le_div {n : Nat} {items : List Nat} {P : List (List Nat)}
    (hn : 0 < n) (hP : ValidPartition n items P) (v : Nat → Nat) :
    minBundleVal v P ≤ bundleVal v items / n := by
  have h := goods_partition_min_le_avg hP v
  exact (Nat.le_div_iff_mul_le hn).mpr (by rw [Nat.mul_comm]; exact h)

/-- Theorem 1.2 (Universal Chores MMS Lower Bounds — Average & Max-Item):
    For any additive cost c >= 0 and any exact n-partition P of `items`:
    (a) bundleVal c items <= n * maxBundleVal c P, and
    (b) for every e in `items`, c e <= maxBundleVal c P. -/
theorem chores_partition_max_ge_avg {n : Nat} {items : List Nat} {P : List (List Nat)}
    (hP : ValidPartition n items P) (c : Nat → Nat) :
    bundleVal c items ≤ n * maxBundleVal c P := by
  have h1 := listSum_le_mul_listMax (P.map (bundleVal c))
  rw [List.length_map, hP.1, validPartition_sum_eq hP c] at h1
  exact h1

theorem mem_flattenBundles_iff {e : Nat} {P : List (List Nat)} :
    e ∈ flattenBundles P ↔ ∃ b ∈ P, e ∈ b := by
  induction P with
  | nil => simp [flattenBundles]
  | cons b bs ih =>
      simp only [flattenBundles, List.mem_append, List.mem_cons, ih]
      constructor
      · intro h
        rcases h with hb | ⟨b', hb', he⟩
        · exact ⟨b, Or.inl rfl, hb⟩
        · exact ⟨b', Or.inr hb', he⟩
      · rintro ⟨b', rfl | hb', he⟩
        · exact Or.inl he
        · exact Or.inr ⟨b', hb', he⟩

theorem item_le_bundleVal_of_mem {v : Nat → Nat} {e : Nat} {b : List Nat} (hmem : e ∈ b) :
    v e ≤ bundleVal v b := by
  induction b with
  | nil => cases hmem
  | cons x rest ih =>
      rcases List.mem_cons.mp hmem with rfl | hrest
      · simp only [bundleVal_cons]; omega
      · simp only [bundleVal_cons]; have := ih hrest; omega

theorem chores_partition_max_ge_maxItem {n : Nat} {items : List Nat} {P : List (List Nat)}
    (hP : ValidPartition n items P) (c : Nat → Nat) :
    maxItemVal c items ≤ maxBundleVal c P := by
  unfold maxItemVal
  apply listMax_le_of_forall
  intro val hmem
  rcases List.mem_map.mp hmem with ⟨e, he_items, rfl⟩
  have hpos : 0 < countItem e (flattenBundles P) := by
    rw [hP.2 e]
    exact (countItem_pos_iff_mem e items).mpr he_items
  have he_flat : e ∈ flattenBundles P := (countItem_pos_iff_mem e (flattenBundles P)).mp hpos
  rcases mem_flattenBundles_iff.mp he_flat with ⟨b, hbP, heb⟩
  have hle1 : c e ≤ bundleVal c b := item_le_bundleVal_of_mem heb
  have hle2 : bundleVal c b ≤ maxBundleVal c P :=
    listMax_ge_of_mem (List.mem_map.mpr ⟨b, hbP, rfl⟩)
  exact Nat.le_trans hle1 hle2

/-- Theorem 1.3 (Exact Optimality Characterization of Tight Goods & Chores Witnesses):
    If W attains floor(total/n) for goods (or max(ceil(total/n), maxItem) for chores),
    then W is globally MMS-optimal over ALL exact n-partitions P. -/
theorem goods_tight_witness_optimal {n : Nat} {items : List Nat} {W : List (List Nat)}
    (hn : 0 < n) (v : Nat → Nat)
    (htight : minBundleVal v W = bundleVal v items / n) :
    ∀ P : List (List Nat), ValidPartition n items P → minBundleVal v P ≤ minBundleVal v W := by
  intro P hP
  rw [htight]
  exact goods_partition_min_le_div hn hP v

theorem chores_tight_witness_optimal {n : Nat} {items : List Nat} {W : List (List Nat)}
    (hn : 0 < n) (c : Nat → Nat)
    (htight : maxBundleVal c W ≤ Nat.max ((bundleVal c items + n - 1) / n) (maxItemVal c items)) :
    ∀ P : List (List Nat), ValidPartition n items P → maxBundleVal c W ≤ maxBundleVal c P := by
  intro P hP
  have havg := chores_partition_max_ge_avg hP c
  have hceil : (bundleVal c items + n - 1) / n ≤ maxBundleVal c P := by
    have hmul : bundleVal c items + n - 1 < (maxBundleVal c P + 1) * n := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (maxBundleVal c P) n]
      omega
    have hlt : (bundleVal c items + n - 1) / n < maxBundleVal c P + 1 :=
      Nat.div_lt_of_lt_mul (by rwa [Nat.mul_comm])
    omega
  have hmax := chores_partition_max_ge_maxItem hP c
  have hle := Nat.max_le.mpr ⟨hceil, hmax⟩
  exact Nat.le_trans htight hle

/-- Theorem 1.4 (Explicit Non-Tight Goods Instance — Strict Sub-Proportionality):
    On n = 2 with 3 identical items of value 2 (total = 6, floor(total/2) = 3),
    EVERY exact 2-partition has minBundleVal <= 2 < 3 = floor(total/2).
    This formally proves why tight-witness certification alone is incomplete. -/
theorem goods_strictly_sub_proportional_exists :
    let items := [0, 1, 2]
    let v : Nat → Nat := fun _ => 2
    bundleVal v items / 2 = 3 ∧
    ∀ P : List (List Nat), ValidPartition 2 items P → minBundleVal v P ≤ 2 := by
  refine ⟨by decide, ?_⟩
  intro P hP
  have hlen : P.length = 2 := hP.1
  match P with
  | [b₁, b₂] =>
      have htot : bundleVal (fun _ => 2) b₁ + bundleVal (fun _ => 2) b₂ = 6 := by
        have hs := validPartition_sum_eq hP (fun _ => 2)
        simpa [listSum, bundleVal] using hs
      have heven : ∀ b : List Nat, bundleVal (fun _ => 2) b = 2 * b.length := by
        intro b
        induction b with
        | nil => rfl
        | cons _ rest ih => simp only [bundleVal_cons, List.length_cons, ih]; omega
      rw [heven b₁, heven b₂] at htot
      have hmin : minBundleVal (fun _ => 2) [b₁, b₂] =
          Nat.min (bundleVal (fun _ => 2) b₁) (bundleVal (fun _ => 2) b₂) := rfl
      rw [hmin, heven b₁, heven b₂]
      have hmin_le : Nat.min (2 * b₁.length) (2 * b₂.length) ≤ 2 := by
        by_cases h1 : b₁.length ≤ 1
        · exact Nat.le_trans (Nat.min_le_left _ _) (by omega)
        · exact Nat.le_trans (Nat.min_le_right _ _) (by omega)
      exact hmin_le
  | [] => simp at hlen
  | [_] => simp at hlen
  | _ :: _ :: _ :: _ => simp at hlen

/-! ============================================================================
    PILLAR 2: VALID REDUCTION, ORDERED-INSTANCE REDUCTION & 1/2-MMS BAG-FILLING
    ============================================================================ -/

/-- Helper: merge a bundle `extra` into the first bundle of a non-empty partition. -/
def mergeIntoHead (extra : List Nat) : List (List Nat) → List (List Nat)
  | [] => []
  | b :: bs => (extra ++ b) :: bs

/-- Remove one bundle containing item `e` from P, returning (removedBundle \ {e}, remainingBundles). -/
def extractBundleWith (e : Nat) : List (List Nat) → List Nat × List (List Nat)
  | [] => ([], [])
  | b :: bs =>
      if countItem e b > 0 then
        (removeFirst e b, bs)
      else
        let (extra, rest) := extractBundleWith e bs
        (extra, b :: rest)

theorem extractBundleWith_spec (e : Nat) (P : List (List Nat))
    (hpos : 0 < countItem e (flattenBundles P)) :
    let (extra, rest) := extractBundleWith e P
    rest.length + 1 = P.length ∧
    (∀ b ∈ rest, b ∈ P) ∧
    (∀ x, countItem x (extra ++ flattenBundles rest) =
          countItem x (removeFirst e (flattenBundles P))) := by
  induction P with
  | nil => simp [flattenBundles, countItem] at hpos
  | cons b bs ih =>
      simp only [extractBundleWith]
      by_cases hb : countItem e b > 0
      · simp only [hb, ite_true]
        refine ⟨by simp, fun b' hb' => List.mem_cons_of_mem b hb', ?_⟩
        intro x
        have he_b : e ∈ b := (countItem_pos_iff_mem e b).mp hb
        have he_flat : e ∈ b ++ flattenBundles bs := List.mem_append_left _ he_b
        simp only [flattenBundles, countItem_append]
        by_cases hx : x = e
        · subst hx
          have c1 := countItem_removeFirst_self x b he_b
          have c2 := countItem_removeFirst_self x (b ++ flattenBundles bs) he_flat
          rw [countItem_append] at c2
          omega
        · rw [countItem_removeFirst_other e x b hx,
              countItem_removeFirst_other e x (b ++ flattenBundles bs) hx,
              countItem_append]
      · simp only [hb, ite_false]
        have hpos_bs : 0 < countItem e (flattenBundles bs) := by
          simp only [flattenBundles, countItem_append] at hpos
          omega
        have hrec := ih hpos_bs
        generalize extractBundleWith e bs = res at hrec ⊢
        rcases res with ⟨extra, rest⟩
        simp only at hrec ⊢
        refine ⟨by simp [hrec.1], ?_, ?_⟩
        · intro b' hb'
          rcases List.mem_cons.mp hb' with rfl | hrest
          · exact List.mem_cons_self ..
          · exact List.mem_cons_of_mem b (hrec.2.1 b' hrest)
        · intro x
          have hmem_bs : e ∈ flattenBundles bs := (countItem_pos_iff_mem e _).mp hpos_bs
          have hmem_all : e ∈ b ++ flattenBundles bs := List.mem_append_right _ hmem_bs
          have hcnt_eq := hrec.2.2 x
          simp only [flattenBundles, countItem_append] at hcnt_eq ⊢
          by_cases hx : x = e
          · subst hx
            have c1 := countItem_removeFirst_self x (flattenBundles bs) hmem_bs
            have c2 := countItem_removeFirst_self x (b ++ flattenBundles bs) hmem_all
            rw [countItem_append] at c2
            omega
          · rw [countItem_removeFirst_other e x (flattenBundles bs) hx] at hcnt_eq
            rw [countItem_removeFirst_other e x (b ++ flattenBundles bs) hx, countItem_append]
            omega

/-- Theorem 2.1 (Universal Valid Reduction Lemma for Additive Goods — Single Item):
    For ANY n >= 1, ANY item e in `items`, ANY additive valuation v, and ANY
    exact (n+1)-partition P of `items`, there exists an exact n-partition P' of
    `removeFirst e items` with minBundleVal v P' >= minBundleVal v P. -/
theorem goods_valid_reduction_single_item {n : Nat} {items : List Nat} {e : Nat}
    (hn : 1 ≤ n) (he : e ∈ items) (v : Nat → Nat)
    {P : List (List Nat)} (hP : ValidPartition (n + 1) items P) :
    ∃ P' : List (List Nat),
      ValidPartition n (removeFirst e items) P' ∧
      minBundleVal v P ≤ minBundleVal v P' := by
  have hpos : 0 < countItem e (flattenBundles P) := by
    rw [hP.2 e]
    exact (countItem_pos_iff_mem e items).mpr he
  have hex := extractBundleWith_spec e P hpos
  generalize extractBundleWith e P = res at hex
  rcases res with ⟨extra, rest⟩
  simp only at hex
  have hPlen : P.length = n + 1 := hP.1
  have hrest_len : rest.length = n := by omega
  match rest with
  | [] => simp at hrest_len; omega
  | r₀ :: rs =>
      refine ⟨(extra ++ r₀) :: rs, ?_, ?_⟩
      · constructor
        · simpa using hrest_len
        · intro x
          have h1 := hex.2.2 x
          simp only [flattenBundles, countItem_append] at h1 ⊢
          have he_flat : e ∈ flattenBundles P := (countItem_pos_iff_mem e _).mp hpos
          by_cases hx : x = e
          · subst hx
            have c1 := countItem_removeFirst_self x (flattenBundles P) he_flat
            have c2 := countItem_removeFirst_self x items he
            have c3 := hP.2 x
            omega
          · rw [countItem_removeFirst_other e x (flattenBundles P) hx] at h1
            rw [countItem_removeFirst_other e x items hx, ← hP.2 x]
            omega
      · unfold minBundleVal
        apply le_listMin_of_forall (List.cons_ne_nil _ _)
        intro val hmem
        simp only [List.mem_cons] at hmem
        rcases hmem with rfl | hbs
        · have hr0 : r₀ ∈ P := hex.2.1 r₀ (List.mem_cons_self ..)
          have hle : listMin (P.map (bundleVal v)) ≤ bundleVal v r₀ :=
            listMin_le_of_mem (List.mem_map.mpr ⟨r₀, hr0, rfl⟩)
          rw [bundleVal_append]
          omega
        · rcases List.mem_map.mp hbs with ⟨b, hb_rs, rfl⟩
          have hbP : b ∈ P := hex.2.1 b (List.mem_cons_of_mem r₀ hb_rs)
          exact listMin_le_of_mem (List.mem_map.mpr ⟨b, hbP, rfl⟩)

/-! Theorem 2.2 (Barman-Krishnamurthy / Bouveret-Lemaitre Ordered-Instance Reduction):
    Given n agents with arbitrary additive valuations v_i and each agent's items sorted
    in non-increasing order (rank 0 is best, rank m-1 is worst), ANY abstract rank
    allocation lifts via greedy best-available picking along ranks 0, 1, ..., m-1 to
    a real disjoint allocation where EVERY agent gets >= their ordered-instance value! -/

/-- Check that `ranking` is a non-increasing permutation of `items` under valuation `v`. -/
def IsSortedDesc (v : Nat → Nat) : List Nat → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => v b ≤ v a ∧ IsSortedDesc v (b :: rest)

theorem sortedDesc_head_ge_all {v : Nat → Nat} {a : Nat} {rest : List Nat}
    (hs : IsSortedDesc v (a :: rest)) : ∀ x ∈ rest, v x ≤ v a := by
  induction rest generalizing a with
  | nil => intro x hx; cases hx
  | cons b bs ih =>
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hbs
      · exact hs.1
      · exact Nat.le_trans (ih hs.2 x hbs) hs.1

/-- Greedy best-available item picked from `avail` according to agent valuation `v`:
    returns the first item in `avail` maximizing `v`. -/
def pickBest (v : Nat → Nat) : List Nat → Nat
  | [] => 0
  | [x] => x
  | x :: y :: rest =>
      let bestRest := pickBest v (y :: rest)
      if v x ≥ v bestRest then x else bestRest

theorem pickBest_mem {v : Nat → Nat} {avail : List Nat} (hne : avail ≠ []) :
    pickBest v avail ∈ avail := by
  induction avail with
  | nil => contradiction
  | cons x rest ih =>
      cases rest with
      | nil => simp [pickBest]
      | cons y ys =>
          simp only [pickBest]
          by_cases h : v x ≥ v (pickBest v (y :: ys))
          · simp [h]
          · simp only [h, ite_false]
            exact List.mem_cons_of_mem x (ih (List.cons_ne_nil _ _))

theorem pickBest_ge_all {v : Nat → Nat} {avail : List Nat} {x : Nat} (hmem : x ∈ avail) :
    v x ≤ v (pickBest v avail) := by
  induction avail with
  | nil => cases hmem
  | cons a rest ih =>
      cases rest with
      | nil =>
          simp only [List.mem_singleton] at hmem
          subst hmem; simp [pickBest]
      | cons b bs =>
          simp only [pickBest]
          rcases List.mem_cons.mp hmem with rfl | hrest
          · by_cases h : v x ≥ v (pickBest v (b :: bs))
            · simp only [h, ite_true]; exact Nat.le_refl _
            · simp only [h, ite_false]; omega
          · have hrec := ih hrest
            by_cases h : v a ≥ v (pickBest v (b :: bs))
            · simp only [h, ite_true]; omega
            · simp only [h, ite_false]; exact hrec

/-- Key Pigeonhole Lemma for Ordered-Instance Reduction:
    If `ranking` is sorted non-increasing for `v` with length > k, and `avail` is a
    sub-multiset of `ranking` whose size satisfies `avail.length + k ≥ ranking.length`
    (i.e. at most k items have been taken so far), then `avail` contains some item `x`
    with `v x ≥ v (ranking[k])`! -/
theorem exists_ge_kth_in_avail (v : Nat → Nat) (ranking avail : List Nat) (k : Nat)
    (hs : IsSortedDesc v ranking)
    (hsub : ∀ e, countItem e avail ≤ countItem e ranking)
    (hk : k < ranking.length)
    (hlen : ranking.length ≤ avail.length + k) :
    ∃ x ∈ avail, v (ranking.get ⟨k, hk⟩) ≤ v x := by
  induction ranking generalizing avail k with
  | nil => simp at hk
  | cons a rest ih =>
      by_cases ha_in : a ∈ avail
      · refine ⟨a, ha_in, ?_⟩
        cases k with
        | zero => exact Nat.le_refl _
        | succ k' =>
            have hk' : k' < rest.length := by simpa using hk
            have hmem : rest.get ⟨k', hk'⟩ ∈ rest := List.get_mem rest ⟨k', hk'⟩
            exact sortedDesc_head_ge_all hs _ hmem
      · -- a is NOT in avail, so avail is a sub-multiset of rest, and k must be >= 1
        have hcnt_a : countItem a avail = 0 := by
          match h : countItem a avail with
          | 0 => rfl
          | m + 1 =>
              have : a ∈ avail := (countItem_pos_iff_mem a avail).mp (by omega)
              exact absurd this ha_in
        have hsub_rest : ∀ e, countItem e avail ≤ countItem e rest := by
          intro e
          by_cases he : e = a
          · subst he; omega
          · have h1 := hsub e
            have hne : a ≠ e := Ne.symm he
            simp only [countItem, hne, ite_false, Nat.zero_add] at h1
            exact h1
        have hlen_le : avail.length ≤ rest.length := by
          have hsum_eq : ∀ xs : List Nat, xs.length = bundleVal (fun _ => 1) xs := by
            intro xs
            induction xs with
            | nil => rfl
            | cons _ r ihr => simp only [List.length_cons, bundleVal_cons, ihr]; omega
          rw [hsum_eq avail, hsum_eq rest]
          exact bundleVal_le_of_count_le (fun _ => 1) avail rest hsub_rest
        cases k with
        | zero =>
            simp only [List.length_cons, Nat.add_zero] at hlen
            omega
        | succ k' =>
            have hk' : k' < rest.length := by simpa using hk
            have hs' : IsSortedDesc v rest := by
              cases rest with
              | nil => trivial
              | cons _ _ => exact hs.2
            have hlen' : rest.length ≤ avail.length + k' := by
              simp only [List.length_cons] at hlen
              omega
            exact ih avail k' hs' hsub_rest hk' hlen'

/-- Lift a sequence of abstract picking turns `turns : List Nat` (where turn k in 0..m-1
    designates agent `turns[k]` to pick the k-th best remaining item) into an actual
    disjoint sequence of picked items, returning the total value gained by a target
    agent `target` whose valuation is `v`. -/
def liftOrderedVal (target : Nat) (v : Nat → Nat) (vals : Nat → (Nat → Nat))
    : List Nat → List Nat → Nat
  | [], _ => 0
  | ag :: restTurns, avail =>
      match avail with
      | [] => 0
      | _ :: _ =>
          let chosen := pickBest (vals ag) avail
          let gain := if ag = target then v chosen else 0
          gain + liftOrderedVal target v vals restTurns (removeFirst chosen avail)

/-- Value that `target` receives in the ordered instance from the exact same turn sequence,
    starting at rank offset `k`. -/
def orderedTurnVal (target : Nat) (v : Nat → Nat) (ranking : List Nat) (k : Nat)
    : List Nat → Nat
  | [] => 0
  | ag :: restTurns =>
      let gain :=
        if ag = target then
          if h : k < ranking.length then v (ranking.get ⟨k, h⟩) else 0
        else 0
      gain + orderedTurnVal target v ranking (k + 1) restTurns

theorem length_removeFirst_of_mem {e : Nat} {xs : List Nat} (hmem : e ∈ xs) :
    (removeFirst e xs).length + 1 = xs.length := by
  induction xs with
  | nil => cases hmem
  | cons x rest ih =>
      simp only [removeFirst]
      by_cases hx : x = e
      · subst hx; simp
      · rcases List.mem_cons.mp hmem with rfl | hr
        · exact absurd rfl hx
        · simp only [hx, ite_false, List.length_cons]
          have := ih hr
          omega

/-- Theorem 2.2 (End-to-End Ordered-Instance Reduction Lift — Barman-Krishnamurthy / Bouveret-Lemaitre):
    For EVERY agent `target` with valuation `v = vals target` and non-increasing item ordering
    `ranking`, and EVERY turn sequence `turns` of length <= `ranking.length`, the actual
    picked allocation value `liftOrderedVal` is ALWAYS >= the ordered-instance value `orderedTurnVal`! -/
theorem ordered_reduction_lift (target : Nat) (vals : Nat → (Nat → Nat))
    (ranking : List Nat) (hs : IsSortedDesc (vals target) ranking)
    (turns : List Nat) (k : Nat) (avail : List Nat)
    (hsub : ∀ e, countItem e avail ≤ countItem e ranking)
    (hlen : ranking.length ≤ avail.length + k)
    (hturns : k + turns.length ≤ ranking.length) :
    orderedTurnVal target (vals target) ranking k turns ≤
    liftOrderedVal target (vals target) vals turns avail := by
  induction turns generalizing k avail with
  | nil => simp [orderedTurnVal, liftOrderedVal]
  | cons ag restTurns ih =>
      have hk_lt : k < ranking.length := by
        simp only [List.length_cons] at hturns; omega
      have havail_ne : avail ≠ [] := by
        intro hnil; subst hnil; simp at hlen; omega
      match avail with
      | [] => exact absurd rfl havail_ne
      | a :: as =>
          simp only [orderedTurnVal, liftOrderedVal]
          have hchosen_mem : pickBest (vals ag) (a :: as) ∈ a :: as :=
            pickBest_mem (List.cons_ne_nil _ _)
          have hsub' : ∀ e, countItem e (removeFirst (pickBest (vals ag) (a :: as)) (a :: as)) ≤
              countItem e ranking := by
            intro e
            by_cases he : e = pickBest (vals ag) (a :: as)
            · subst he
              have c1 := countItem_removeFirst_self (pickBest (vals ag) (a :: as)) (a :: as) hchosen_mem
              have c2 := hsub (pickBest (vals ag) (a :: as))
              omega
            · rw [countItem_removeFirst_other (pickBest (vals ag) (a :: as)) e (a :: as) he]
              exact hsub e
          have hlen_rem := length_removeFirst_of_mem hchosen_mem
          have hlen' : ranking.length ≤
              (removeFirst (pickBest (vals ag) (a :: as)) (a :: as)).length + (k + 1) := by
            omega
          have hturns' : (k + 1) + restTurns.length ≤ ranking.length := by
            simp only [List.length_cons] at hturns; omega
          have hrec := ih (k + 1) (removeFirst (pickBest (vals ag) (a :: as)) (a :: as)) hsub' hlen' hturns'
          by_cases hag : ag = target
          · subst hag
            simp only [ite_true, hk_lt, dite_true]
            rcases exists_ge_kth_in_avail (vals ag) ranking (a :: as) k hs hsub hk_lt hlen
              with ⟨x, hx_mem, hx_ge⟩
            have hbest : vals ag x ≤ vals ag (pickBest (vals ag) (a :: as)) := pickBest_ge_all hx_mem
            omega
          · simp only [hag, ite_false, Nat.zero_add]
            exact hrec

/-! Theorem 2.3 (End-to-End Constructive 1/2-MMS Goods Bag-Filling Algorithm):
    Executable algorithm `bagFillGoods` over REAL additive agent lists and item lists,
    proved end-to-end: whenever every agent i has threshold T_i satisfying
    n * T_i <= bundleVal v_i items AND every item e has 2 * v_i e <= T_i (small-item phase
    after valid single-item reductions), greedy bag-filling outputs a valid disjoint
    n-allocation giving EVERY agent i a bundle B_i with 2 * bundleVal v_i B_i >= T_i! -/

/-- Agent specification: additive valuation `val` paired with target threshold `thresh`. -/
structure GoodsAgent where
  val : Nat → Nat
  thresh : Nat

/-- Find the first agent in `agents` satisfied by `bag` (i.e., `2 * val bag >= thresh`).
    Returns `some (matchedAgent, remainingAgents)` or `none`. -/
def findSatisfiedAgent (bag : List Nat) : List GoodsAgent → Option (GoodsAgent × List GoodsAgent)
  | [] => none
  | a :: rest =>
      if a.thresh ≤ 2 * bundleVal a.val bag then
        some (a, rest)
      else
        match findSatisfiedAgent bag rest with
        | none => none
        | some (found, rem) => some (found, a :: rem)

theorem findSatisfiedAgent_some {bag : List Nat} {agents : List GoodsAgent}
    {found : GoodsAgent} {rem : List GoodsAgent}
    (h : findSatisfiedAgent bag agents = some (found, rem)) :
    found.thresh ≤ 2 * bundleVal found.val bag ∧
    rem.length + 1 = agents.length ∧
    (∀ a ∈ rem, a ∈ agents) ∧
    (∀ a ∈ agents, a = found ∨ a ∈ rem) := by
  induction agents generalizing found rem with
  | nil => simp [findSatisfiedAgent] at h
  | cons x xs ih =>
      simp only [findSatisfiedAgent] at h
      by_cases hx : x.thresh ≤ 2 * bundleVal x.val bag
      · simp only [hx, ite_true, Option.some.injEq, Prod.mk.injEq] at h
        rcases h with ⟨rfl, rfl⟩
        refine ⟨hx, by simp, fun a ha => List.mem_cons_of_mem x ha, ?_⟩
        intro a ha
        rcases List.mem_cons.mp ha with rfl | hxs
        · exact Or.inl rfl
        · exact Or.inr hxs
      · simp only [hx, ite_false] at h
        match hrec : findSatisfiedAgent bag xs with
        | none => simp [hrec] at h
        | some (f, r) =>
            simp only [hrec, Option.some.injEq, Prod.mk.injEq] at h
            rcases h with ⟨rfl, rfl⟩
            have hih := ih hrec
            refine ⟨hih.1, by simp [hih.2.1], ?_, ?_⟩
            · intro a ha
              rcases List.mem_cons.mp ha with rfl | hr
              · exact List.mem_cons_self ..
              · exact List.mem_cons_of_mem x (hih.2.2.1 a hr)
            · intro a ha
              rcases List.mem_cons.mp ha with rfl | hxs
              · exact Or.inr (List.mem_cons_self ..)
              · rcases hih.2.2.2 a hxs with rfl | hr
                · exact Or.inl rfl
                · exact Or.inr (List.mem_cons_of_mem x hr)

theorem findSatisfiedAgent_none {bag : List Nat} {agents : List GoodsAgent}
    (h : findSatisfiedAgent bag agents = none) :
    ∀ a ∈ agents, 2 * bundleVal a.val bag < a.thresh := by
  induction agents with
  | nil => intro a ha; cases ha
  | cons x xs ih =>
      simp only [findSatisfiedAgent] at h
      by_cases hx : x.thresh ≤ 2 * bundleVal x.val bag
      · simp [hx] at h
      · simp only [hx, ite_false] at h
        match hrec : findSatisfiedAgent bag xs with
        | none =>
            intro a ha
            rcases List.mem_cons.mp ha with rfl | hxs
            · omega
            · exact ih hrec a hxs
        | some (_, _) => simp [hrec] at h

/-- Fill a single bag from `items` until some agent in `agents` is satisfied (`2*v(bag) >= T`).
    Returns `(bag, remainingItems, satisfiedAgent, remainingAgents)` if found. -/
def fillOneBag (agents : List GoodsAgent) (acc : List Nat) :
    List Nat → Option (List Nat × List Nat × GoodsAgent × List GoodsAgent)
  | [] => none
  | e :: rest =>
      let bag' := e :: acc
      match findSatisfiedAgent bag' agents with
      | some (ag, remAgents) => some (bag', rest, ag, remAgents)
      | none => fillOneBag agents bag' rest

theorem fillOneBag_spec (agents : List GoodsAgent) (acc items : List Nat)
    (hacc_unsat : ∀ a ∈ agents, 2 * bundleVal a.val acc < a.thresh)
    (hsmall : ∀ a ∈ agents, ∀ e ∈ items, 2 * a.val e ≤ a.thresh)
    (hreach : ∃ a ∈ agents, a.thresh ≤ 2 * bundleVal a.val (acc ++ items)) :
    ∃ bag remItems ag remAgents,
      fillOneBag agents acc items = some (bag, remItems, ag, remAgents) ∧
      ag.thresh ≤ 2 * bundleVal ag.val bag ∧
      remAgents.length + 1 = agents.length ∧
      (∀ a ∈ remAgents, a ∈ agents) ∧
      (∀ a ∈ remAgents, bundleVal a.val bag ≤ a.thresh) ∧
      (∀ x, countItem x (bag ++ remItems) = countItem x (acc ++ items)) := by
  induction items generalizing acc with
  | nil =>
      rcases hreach with ⟨a, ha, hge⟩
      simp only [List.append_nil] at hge
      have hlt := hacc_unsat a ha
      omega
  | cons e rest ih =>
      simp only [fillOneBag]
      match hfind : findSatisfiedAgent (e :: acc) agents with
      | some (ag, remAgents) =>
          have hf := findSatisfiedAgent_some hfind
          refine ⟨e :: acc, rest, ag, remAgents, rfl, hf.1, hf.2.1, hf.2.2.1, ?_, ?_⟩
          · intro a ha
            have ha_mem : a ∈ agents := hf.2.2.1 a ha
            have h1 : 2 * bundleVal a.val acc < a.thresh := hacc_unsat a ha_mem
            have h2 : 2 * a.val e ≤ a.thresh := hsmall a ha_mem e (List.mem_cons_self ..)
            simp only [bundleVal_cons]
            omega
          · intro x
            simp only [countItem_append, countItem]
            omega
      | none =>
          have hunsat' := findSatisfiedAgent_none hfind
          have hsmall' : ∀ a ∈ agents, ∀ y ∈ rest, 2 * a.val y ≤ a.thresh :=
            fun a ha y hy => hsmall a ha y (List.mem_cons_of_mem e hy)
          have hreach' : ∃ a ∈ agents, a.thresh ≤ 2 * bundleVal a.val ((e :: acc) ++ rest) := by
            rcases hreach with ⟨a, ha, hge⟩
            refine ⟨a, ha, ?_⟩
            have heq : bundleVal a.val ((e :: acc) ++ rest) = bundleVal a.val (acc ++ (e :: rest)) := by
              rw [bundleVal_append, bundleVal_append, bundleVal_cons, bundleVal_cons]
              omega
            rw [heq]; exact hge
          rcases ih (e :: acc) hunsat' hsmall' hreach'
            with ⟨bag, remItems, ag, remAgents, hcall, hsat, hlen, hmem, hbound, hcnt⟩
          refine ⟨bag, remItems, ag, remAgents, hcall, hsat, hlen, hmem, hbound, ?_⟩
          intro x
          have hx := hcnt x
          simp only [countItem_append, countItem] at hx ⊢
          omega

theorem fillOneBag_remAgents_lt {agents : List GoodsAgent} {acc items : List Nat}
    {bag remItems : List Nat} {ag : GoodsAgent} {remAgents : List GoodsAgent}
    (h : fillOneBag agents acc items = some (bag, remItems, ag, remAgents)) :
    remAgents.length < agents.length := by
  induction items generalizing acc with
  | nil => simp [fillOneBag] at h
  | cons e rest ih =>
      simp only [fillOneBag] at h
      match hfind : findSatisfiedAgent (e :: acc) agents with
      | some (f, r) =>
          simp only [hfind, Option.some.injEq, Prod.mk.injEq] at h
          rcases h with ⟨_, _, _, rfl⟩
          have hf := findSatisfiedAgent_some hfind
          omega
      | none =>
          simp only [hfind] at h
          exact ih h

/-- Complete well-founded greedy bag-filling allocator returning `(agent, bundle)` pairs. -/
def bagFillGoods (agents : List GoodsAgent) (items : List Nat) : List (GoodsAgent × List Nat) :=
  match hcall : fillOneBag agents [] items with
  | none => let _ := hcall; []
  | some (bag, remItems, ag, remAgents) =>
      (ag, bag) :: bagFillGoods remAgents remItems
termination_by agents.length
decreasing_by exact fillOneBag_remAgents_lt hcall

theorem bagFillGoods_eq_none {agents : List GoodsAgent} {items : List Nat}
    (h : fillOneBag agents [] items = none) :
    bagFillGoods agents items = [] := by
  rw [bagFillGoods]; split <;> simp_all

theorem bagFillGoods_eq_some {agents : List GoodsAgent} {items : List Nat}
    {bag remItems : List Nat} {ag : GoodsAgent} {remAgents : List GoodsAgent}
    (h : fillOneBag agents [] items = some (bag, remItems, ag, remAgents)) :
    bagFillGoods agents items = (ag, bag) :: bagFillGoods remAgents remItems := by
  rw [bagFillGoods]; split <;> simp_all

theorem fillOneBag_nil_agents (acc items : List Nat) :
    fillOneBag [] acc items = none := by
  induction items generalizing acc with
  | nil => rfl
  | cons e rest ih => simp [fillOneBag, findSatisfiedAgent, ih]

/-- Theorem 2.3 (End-to-End Constructive 1/2-MMS Goods Bag-Filling Soundness):
    For EVERY list of agents (arbitrary n >= 1) and EVERY item multiset `items`:
    if every agent a has threshold a.thresh > 0 satisfying
      (a) agents.length * a.thresh <= bundleVal a.val items   (e.g. a.thresh = MMS_a)
      (b) forall e in items, 2 * a.val e <= a.thresh          (small-item phase after valid reductions)
    then `bagFillGoods agents items` returns an exact disjoint allocation `alloc` with:
      (1) alloc.length = agents.length,
      (2) EVERY returned pair (ag, bag) satisfies 2 * bundleVal ag.val bag >= ag.thresh, AND
      (3) ValidSubAllocation agents.length items (alloc.map Prod.snd) (no item double-allocated)! -/
theorem bagFillGoods_half_mms_sound (agents : List GoodsAgent) (items : List Nat)
    (hpos : ∀ a ∈ agents, 0 < a.thresh)
    (havg : ∀ a ∈ agents, agents.length * a.thresh ≤ bundleVal a.val items)
    (hsmall : ∀ a ∈ agents, ∀ e ∈ items, 2 * a.val e ≤ a.thresh) :
    let alloc := bagFillGoods agents items
    alloc.length = agents.length ∧
    (∀ p ∈ alloc, p.1.thresh ≤ 2 * bundleVal p.1.val p.2) ∧
    (∀ x, countItem x (flattenBundles (alloc.map Prod.snd)) ≤ countItem x items) := by
  cases agents with
  | nil =>
      dsimp only
      rw [bagFillGoods_eq_none (fillOneBag_nil_agents [] items)]
      refine ⟨rfl, ?_, ?_⟩
      · intro _ h; cases h
      · intro x; simp [flattenBundles, countItem]
  | cons a₀ rest =>
      have hacc_unsat : ∀ a ∈ a₀ :: rest, 2 * bundleVal a.val [] < a.thresh := by
        intro a ha
        have hp := hpos a ha
        simp only [bundleVal, List.map_nil, listSum]
        omega
      have hreach : ∃ a ∈ a₀ :: rest, a.thresh ≤ 2 * bundleVal a.val ([] ++ items) := by
        refine ⟨a₀, List.mem_cons_self .., ?_⟩
        have ha := havg a₀ (List.mem_cons_self ..)
        simp only [List.length_cons, List.nil_append] at ha ⊢
        have h1 : 1 * a₀.thresh ≤ (rest.length + 1) * a₀.thresh :=
          Nat.mul_le_mul_right a₀.thresh (by omega)
        omega
      rcases fillOneBag_spec (a₀ :: rest) [] items hacc_unsat hsmall hreach
        with ⟨bag, remItems, ag, remAgents, hcall, hsat, hlen, hsubAg, hbagBound, hcnt⟩
      have hlt : remAgents.length < (a₀ :: rest).length := by omega
      have hpos' : ∀ a ∈ remAgents, 0 < a.thresh := fun a ha => hpos a (hsubAg a ha)
      have havg' : ∀ a ∈ remAgents, remAgents.length * a.thresh ≤ bundleVal a.val remItems := by
        intro a ha
        have ha_mem := hsubAg a ha
        have htot := havg a ha_mem
        have hsplit : bundleVal a.val (bag ++ remItems) = bundleVal a.val items :=
          bundleVal_eq_of_count_eq a.val (bag ++ remItems) items (by simpa using hcnt)
        rw [bundleVal_append] at hsplit
        have hb := hbagBound a ha
        have hmul : (a₀ :: rest).length * a.thresh = remAgents.length * a.thresh + a.thresh := by
          rw [← hlen, Nat.succ_mul]
        omega
      have hsmall' : ∀ a ∈ remAgents, ∀ e ∈ remItems, 2 * a.val e ≤ a.thresh := by
        intro a ha e he
        have hpos_e : 0 < countItem e items := by
          have hc := hcnt e
          simp only [List.nil_append, countItem_append] at hc
          have he_pos : 0 < countItem e remItems := (countItem_pos_iff_mem e remItems).mpr he
          omega
        have he_items : e ∈ items := (countItem_pos_iff_mem e items).mp hpos_e
        exact hsmall a (hsubAg a ha) e he_items
      have hrec := bagFillGoods_half_mms_sound remAgents remItems hpos' havg' hsmall'
      dsimp only
      rw [bagFillGoods_eq_some hcall]
      refine ⟨by simp [hrec.1, hlen], ?_, ?_⟩
      · intro p hp
        rcases List.mem_cons.mp hp with rfl | hrest
        · exact hsat
        · exact hrec.2.1 p hrest
      · intro x
        simp only [List.map_cons, flattenBundles, countItem_append]
        have hx1 := hrec.2.2 x
        have hx2 := hcnt x
        simp only [List.nil_append, countItem_append] at hx2
        omega
termination_by agents.length

/-! ============================================================================
    PILLAR 3: ARBITRARY-LENGTH ABEL SUMMATION, DEADLINE-SLOT PREFIX RESERVE,
              DUAL-PRICE DOUBLE-SUM & DISCRETE MARKOV TAIL BOUND ON LISTS
    ============================================================================ -/

/-- Prefix sum of an integer list: prefixSums [a0, a1, ...] = [a0, a0+a1, ...]. -/
def partialSumsAux (acc : Int) : List Int → List Int
  | [] => []
  | a :: rest => (acc + a) :: partialSumsAux (acc + a) rest

def dotInt : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | a :: as, b :: bs => a * b + dotInt as bs

/-- Discrete forward difference against a terminal boundary value `bTail`:
    diffWithTail bTail [b0, b1, ..., b_{m-1}] = [b0 - b1, b1 - b2, ..., b_{m-1} - bTail]. -/
def diffWithTail (bTail : Int) : List Int → List Int
  | [] => []
  | [b] => [b - bTail]
  | b₁ :: b₂ :: rest => (b₁ - b₂) :: diffWithTail bTail (b₂ :: rest)

/-- Theorem 3.1 (Arbitrary-Length Discrete Abel Summation / Summation by Parts):
    For ALL integer lists `as`, `bs` of equal length, ANY initial prefix offset `acc`,
    and ANY terminal boundary `bTail`:
      dotInt as bs = acc * (bs.headD bTail - bTail) +
                     (listSumInt as + acc) * bTail - acc * (bs.headD bTail) ...
    Clean telescoping identity (zero boundary ambiguity):
      dotInt as bs + acc * (bs.headD bTail) =
        dotInt (partialSumsAux acc as) (diffWithTail bTail bs) + (acc + listSumInt as) * bTail. -/
theorem abel_summation_general (acc bTail : Int) (as bs : List Int) (hlen : as.length = bs.length) :
    dotInt as bs + acc * bs.headD bTail =
    dotInt (partialSumsAux acc as) (diffWithTail bTail bs) + (acc + listSumInt as) * bTail := by
  induction as generalizing acc bs with
  | nil =>
      cases bs with
      | nil => simp [dotInt, partialSumsAux, diffWithTail, listSumInt]
      | cons _ _ => simp at hlen
  | cons a restA ih =>
      cases bs with
      | nil => simp at hlen
      | cons b restB =>
          have hlen' : restA.length = restB.length := by simpa using hlen
          have hih := ih (acc + a) restB hlen'
          cases restB with
          | nil =>
              cases restA with
              | nil =>
                  simp only [dotInt, partialSumsAux, diffWithTail, listSumInt, List.headD, Int.add_zero]
                  rw [Int.mul_sub, Int.add_mul]
                  omega
              | cons _ _ => simp at hlen'
          | cons b₂ restB' =>
              simp only [dotInt, partialSumsAux, diffWithTail, listSumInt, List.headD] at hih ⊢
              rw [Int.mul_sub, Int.add_mul, ← Int.add_assoc acc a (listSumInt restA)] at *
              have hmul2 : (acc + a) * b₂ = acc * b₂ + a * b₂ := Int.add_mul acc a b₂
              omega

/-- Corollary 3.1(b) (Standard Zero-Offset Discrete Abel Summation — Eq. 3.1):
    For any equal-length `as, bs : List Int` and `bTail = 0`:
      sum_j a_j b_j = sum_j A_j (b_j - b_{j+1})  (with b_m = 0). -/
theorem abel_summation_list (as bs : List Int) (hlen : as.length = bs.length) :
    dotInt as bs = dotInt (partialSumsAux 0 as) (diffWithTail 0 bs) := by
  have h := abel_summation_general 0 0 as bs hlen
  simp only [Int.zero_mul, Int.add_zero, Int.mul_zero] at h
  exact h

/-- Theorem 3.2 (Step 2 Deadline-Slot Strict Monotonicity & Prefix Reserve):
    For rational rate lambda = num / den with 0 < num <= den, define slot(k) = ceil(k * den / num)
    for k >= 1. Then:
    (a) Strict monotonicity: slot(k) < slot(k + 1) for all k >= 0.
    (b) Exact cleared-integer prefix reserve: for any prefix size j >= 1, if c slots are
        chosen with slot(c) <= j (so c * den <= j * num), then the remaining unselected
        count u = j - c satisfies  den * u >= (den - num) * j. -/
def deadlineSlot (num den k : Nat) : Nat :=
  (k * den + num - 1) / num

theorem deadlineSlot_strict_mono (num den k : Nat) (hpos : 0 < num) (hle : num ≤ den) :
    deadlineSlot num den k < deadlineSlot num den (k + 1) := by
  unfold deadlineSlot
  have hstep : (k + 1) * den + num - 1 = (k * den + num - 1) + den := by
    rw [Nat.add_mul, Nat.one_mul]; omega
  rw [hstep]
  have hge : (k * den + num - 1) + num ≤ (k * den + num - 1) + den := Nat.add_le_add_left hle _
  have hdiv : ((k * den + num - 1) + num) / num = (k * den + num - 1) / num + 1 :=
    Nat.add_div_right _ hpos
  have hmono : ((k * den + num - 1) + num) / num ≤ ((k * den + num - 1) + den) / num :=
    Nat.div_le_div_right hge
  omega

theorem deadlineSlot_prefix_reserve (num den j c : Nat) (hden : 0 < den) (hle : num ≤ den)
    (hchosen : c * den ≤ j * num) :
    c ≤ j ∧ (den - num) * j ≤ den * (j - c) := by
  have hcj : c ≤ j := by
    match Nat.lt_or_ge j c with
    | Or.inr h => exact h
    | Or.inl hlt =>
        have h1 : j * den < c * den := Nat.mul_lt_mul_of_pos_right hlt hden
        have h2 : j * num ≤ j * den := Nat.mul_le_mul_left j hle
        omega
  constructor
  · exact hcj
  · have hsub1 : (den - num) * j = den * j - num * j := Nat.sub_mul den num j
    have hsub2 : den * (j - c) = den * j - den * c := Nat.mul_sub_left_distrib den j c
    have hcomm1 : num * j = j * num := Nat.mul_comm num j
    have hcomm2 : den * c = c * den := Nat.mul_comm den c
    have hle1 : num * j ≤ den * j := Nat.mul_le_mul_right j hle
    have hle2 : den * c ≤ den * j := Nat.mul_le_mul_left den hcj
    omega

/-- Dual-price double summation over arbitrary weight list `alphas : List Nat`:
    weightedPriceSum k [a_0, a_1, ...] = k * a_0 + (k+1) * a_1 + ...
    tailPriceSum [a_0, a_1, ...] = listSum [a_0, a_1, ...] + tailPriceSum [a_1, ...]. -/
def weightedPriceSum (startIdx : Nat) : List Nat → Nat
  | [] => 0
  | a :: rest => startIdx * a + weightedPriceSum (startIdx + 1) rest

def tailPriceSum : List Nat → Nat
  | [] => 0
  | a :: rest => listSum (a :: rest) + tailPriceSum rest

theorem weightedPriceSum_shift (k : Nat) (alphas : List Nat) :
    weightedPriceSum (k + 1) alphas = weightedPriceSum k alphas + listSum alphas := by
  induction alphas generalizing k with
  | nil => simp [weightedPriceSum, listSum]
  | cons a rest ih =>
      simp only [weightedPriceSum, listSum, ih (k + 1), Nat.succ_mul]
      omega

/-- Theorem 3.3 (Dual-Price Double-Summation Conservation on Arbitrary Lists):
    For ALL alpha lists `alphas : List Nat`,
      sum_{j >= 0} (j + 1) * alpha_j = sum_{k >= 0} sum_{j >= k} alpha_j. -/
theorem dual_price_double_sum_list (alphas : List Nat) :
    weightedPriceSum 1 alphas = tailPriceSum alphas := by
  induction alphas with
  | nil => rfl
  | cons a rest ih =>
      simp only [weightedPriceSum, tailPriceSum, listSum]
      rw [weightedPriceSum_shift 1 rest, ih]
      omega

/-- Theorem 3.4 (Discrete Markov Tail Bound over Actual Agent Lists):
    For ANY finite list of agents `agents : List α`, ANY non-negative cost function
    `cost : α → Nat`, and ANY threshold `tau : Nat`:
      tau * (agents.filter (fun i => decide (tau ≤ cost i))).length <= listSum (agents.map cost). -/
theorem markov_tail_bound_list {α : Type} (agents : List α) (cost : α → Nat) (tau : Nat) :
    tau * (agents.filter (fun i => decide (tau ≤ cost i))).length ≤
    listSum (agents.map cost) := by
  induction agents with
  | nil => simp [listSum]
  | cons a rest ih =>
      simp only [List.filter_cons, List.map_cons, listSum]
      by_cases h : tau ≤ cost a
      · simp only [decide_eq_true h, ite_true, List.length_cons, Nat.mul_succ]
        omega
      · simp only [decide_eq_false h, Bool.false_eq_true, ite_false]
        omega

/-- Theorem 3.5 (Exact Goods/Chores Complement & Multiplicative Composition with Explicit Preconditions):
    (a) For 0 < eps_n < eps_d, (eps_d - eps_n) * (eps_d + eps_n) < eps_d^2.
    (b) For 0 < alpha_n <= alpha_d and 0 < beta_n <= beta_d,
        if alpha_d * v >= alpha_n * mu and beta_d * mu >= beta_n * T, then
        (alpha_d * beta_d) * v >= (alpha_n * beta_n) * T. -/
theorem goods_chores_complement_strict (eps_n eps_d : Nat) (hpos : 0 < eps_n) (hlt : eps_n < eps_d) :
    (eps_d - eps_n) * (eps_d + eps_n) < eps_d * eps_d := by
  have hsq : (eps_d - eps_n) * (eps_d + eps_n) + eps_n * eps_n = eps_d * eps_d := by
    rw [Nat.sub_mul, Nat.mul_add, Nat.mul_add]
    have h1 : eps_n * eps_d = eps_d * eps_n := Nat.mul_comm eps_n eps_d
    have h2 : eps_n * eps_n ≤ eps_n * eps_d := Nat.mul_le_mul_left eps_n (Nat.le_of_lt hlt)
    have h3 : eps_n * eps_d ≤ eps_d * eps_d := Nat.mul_le_mul_right eps_d (Nat.le_of_lt hlt)
    omega
  have hnn : 0 < eps_n * eps_n := Nat.mul_pos hpos hpos
  omega

theorem approx_ratio_compose (aN aD bN bD v mu T : Nat)
    (h1 : aN * mu ≤ aD * v) (h2 : bN * T ≤ bD * mu) :
    (aN * bN) * T ≤ (aD * bD) * v := by
  have m1 : aN * (bN * T) ≤ aN * (bD * mu) := Nat.mul_le_mul_left aN h2
  have m2 : bD * (aN * mu) ≤ bD * (aD * v) := Nat.mul_le_mul_left bD h1
  have e1 : (aN * bN) * T = aN * (bN * T) := Nat.mul_assoc aN bN T
  have e2 : aN * (bD * mu) = bD * (aN * mu) := by
    rw [← Nat.mul_assoc, Nat.mul_comm aN bD, Nat.mul_assoc]
  have e3 : bD * (aD * v) = (aD * bD) * v := by
    rw [← Nat.mul_assoc, Nat.mul_comm bD aD]
  omega

/-! ============================================================================
    PILLAR 4: GENERAL NON-TIGHT EXACT-MMS BRANCH-AND-BOUND CERTIFICATE SOUNDNESS
    ============================================================================ -/

/-- A completion of partial bin loads `partialP` using remaining items `remItems` is an
    exact n-partition `P` of `flattenBundles partialP ++ remItems` where each bin `k` of `P`
    extends the corresponding bin `k` of `partialP` (`bundleVal v (partialP[k]) <= bundleVal v (P[k])`). -/
def ExtendsPartial (v : Nat → Nat) : List (List Nat) → List (List Nat) → Prop
  | [], [] => True
  | p :: ps, q :: qs => bundleVal v p ≤ bundleVal v q ∧ ExtendsPartial v ps qs
  | _, _ => False

theorem extendsPartial_length {v : Nat → Nat} {P₀ P : List (List Nat)}
    (hext : ExtendsPartial v P₀ P) : P₀.length = P.length := by
  induction P₀ generalizing P with
  | nil => cases P with | nil => rfl | cons _ _ => exact False.elim hext
  | cons p ps ih =>
      cases P with
      | nil => exact False.elim hext
      | cons q qs => simp only [List.length_cons, ih hext.2]

theorem extendsPartial_sum_le {v : Nat → Nat} {P₀ P : List (List Nat)}
    (hext : ExtendsPartial v P₀ P) :
    listSum (P₀.map (bundleVal v)) ≤ listSum (P.map (bundleVal v)) := by
  induction P₀ generalizing P with
  | nil => cases P with | nil => exact Nat.le_refl 0 | cons _ _ => exact False.elim hext
  | cons p ps ih =>
      cases P with
      | nil => exact False.elim hext
      | cons q qs =>
          simp only [List.map_cons, listSum]
          have h1 := hext.1
          have h2 := ih hext.2
          omega

theorem extendsPartial_exists_le_add_rem {v : Nat → Nat} {P₀ P : List (List Nat)}
    (hext : ExtendsPartial v P₀ P)
    (hsum : listSum (P.map (bundleVal v)) = listSum (P₀.map (bundleVal v)) + R) :
    ∀ b₀ ∈ P₀, ∃ b ∈ P, bundleVal v b ≤ bundleVal v b₀ + R := by
  induction P₀ generalizing P R with
  | nil => intro b₀ hb₀; cases hb₀
  | cons p ps ih =>
      cases P with
      | nil => exact False.elim hext
      | cons q qs =>
          intro b₀ hb₀
          simp only [List.map_cons, listSum] at hsum
          have hps_le := extendsPartial_sum_le hext.2
          rcases List.mem_cons.mp hb₀ with rfl | hps
          · refine ⟨q, List.mem_cons_self .., ?_⟩
            omega
          · let R' := listSum (qs.map (bundleVal v)) - listSum (ps.map (bundleVal v))
            have hsum' : listSum (qs.map (bundleVal v)) = listSum (ps.map (bundleVal v)) + R' := by
              omega
            have hR'_le : R' ≤ R := by
              have := hext.1
              omega
            rcases ih hext.2 hsum' b₀ hps with ⟨b, hb, hle⟩
            exact ⟨b, List.mem_cons_of_mem q hb, by omega⟩

/-- Theorem 4.1 (Soundness of Branch-and-Bound Average-Bound Pruning for General Goods MMS):
    If partial bins `P₀` (length n) plus remaining items `rem` satisfy
      sum(P₀) + bundleVal v rem < n * target,
    then NO valid completion P can achieve minBundleVal v P >= target! -/
theorem bnb_goods_avg_prune_sound {n target : Nat} {P₀ P : List (List Nat)} {rem : List Nat}
    (v : Nat → Nat)
    (hP : ValidPartition n (flattenBundles P₀ ++ rem) P)
    (hprune : listSum (P₀.map (bundleVal v)) + bundleVal v rem < n * target) :
    minBundleVal v P < target := by
  have havg := goods_partition_min_le_avg hP v
  rw [bundleVal_append, ← listSum_map_bundleVal_eq_flatten] at havg
  match Nat.lt_or_ge (minBundleVal v P) target with
  | Or.inl hlt => exact hlt
  | Or.inr hge =>
      have hmul : n * target ≤ n * minBundleVal v P := Nat.mul_le_mul_left n hge
      omega

/-- Theorem 4.2 (Soundness of Branch-and-Bound Single-Bin Deficit Pruning for General Goods MMS):
    If ANY single partial bin b₀ in P₀ has `bundleVal v b₀ + bundleVal v rem < target`,
    then NO extending completion P of `(P₀, rem)` can achieve `minBundleVal v P >= target`! -/
theorem bnb_goods_single_bin_prune_sound {n target : Nat} {P₀ P : List (List Nat)} {rem : List Nat}
    (v : Nat → Nat)
    (hP : ValidPartition n (flattenBundles P₀ ++ rem) P)
    (hext : ExtendsPartial v P₀ P)
    (hbin : ∃ b₀ ∈ P₀, bundleVal v b₀ + bundleVal v rem < target) :
    minBundleVal v P < target := by
  have hsum : listSum (P.map (bundleVal v)) =
      listSum (P₀.map (bundleVal v)) + bundleVal v rem := by
    rw [validPartition_sum_eq hP v, bundleVal_append, listSum_map_bundleVal_eq_flatten]
  rcases hbin with ⟨b₀, hb₀, hlt⟩
  rcases extendsPartial_exists_le_add_rem hext hsum b₀ hb₀ with ⟨b, hbP, hble⟩
  have hmin : minBundleVal v P ≤ bundleVal v b :=
    listMin_le_of_mem (List.mem_map.mpr ⟨b, hbP, rfl⟩)
  omega

/-- Theorem 4.3 (Soundness of Branch-and-Bound Pruning for General Chores MMS):
    If ANY partial bin b₀ in P₀ already exceeds `target` (`target < bundleVal c b₀`),
    OR if total cost exceeds `n * target`, then NO extending completion P can achieve
    `maxBundleVal c P <= target`! -/
theorem bnb_chores_bin_overflow_prune_sound {P₀ P : List (List Nat)} (c : Nat → Nat) (target : Nat)
    (hext : ExtendsPartial c P₀ P)
    (hover : ∃ b₀ ∈ P₀, target < bundleVal c b₀) :
    target < maxBundleVal c P := by
  induction P₀ generalizing P with
  | nil => rcases hover with ⟨_, h, _⟩; cases h
  | cons p ps ih =>
      cases P with
      | nil => exact False.elim hext
      | cons q qs =>
          rcases hover with ⟨b₀, hb₀, hgt⟩
          rcases List.mem_cons.mp hb₀ with rfl | hps
          · have hq : bundleVal c b₀ ≤ bundleVal c q := hext.1
            have hm : bundleVal c q ≤ maxBundleVal c (q :: qs) :=
              listMax_ge_of_mem (List.mem_map.mpr ⟨q, List.mem_cons_self .., rfl⟩)
            omega
          · have hrec := ih hext.2 ⟨b₀, hps, hgt⟩
            unfold maxBundleVal at hrec ⊢
            simp only [List.map_cons, listMax]
            exact Nat.lt_of_lt_of_le hrec (Nat.le_max_right _ _)

theorem bnb_chores_avg_prune_sound {n target : Nat} {P₀ P : List (List Nat)} {rem : List Nat}
    (c : Nat → Nat)
    (hP : ValidPartition n (flattenBundles P₀ ++ rem) P)
    (hprune : n * target < listSum (P₀.map (bundleVal c)) + bundleVal c rem) :
    target < maxBundleVal c P := by
  have havg := chores_partition_max_ge_avg hP c
  rw [bundleVal_append, ← listSum_map_bundleVal_eq_flatten] at havg
  match Nat.lt_or_ge target (maxBundleVal c P) with
  | Or.inl hlt => exact hlt
  | Or.inr hle =>
      have hmul : n * maxBundleVal c P ≤ n * target := Nat.mul_le_mul_left n hle
      omega

end FairDivisionMMSV2

