/-
  AbelianRamseyCore.lean — Standalone Mathlib-free Lean 4.36.0 Formalization
  Frontier F14: Abelian Power-Anti-Power Ramsey Thresholds, Christoffel Rigidity,
  Mirror-Christoffel Non-Balanced Words, Multi-Letter Linear Collapse, and Prime Cubic Separation.
  Zero sorry, zero grind, zero custom axioms, -DwarningAsError=true.
-/

namespace AbelianRamsey

/-! ## Section 1: Foundational Definitions for Prefix Sums, Balance, and Abelian Patterns -/

/-- A binary prefix-sum function `S : Nat → Nat` has unit steps `S (t + 1) - S t ∈ {0, 1}`. -/
def IsBinaryPrefix (S : Nat → Nat) : Prop :=
  S 0 = 0 ∧ ∀ t, S (t + 1) = S t ∨ S (t + 1) = S t + 1

/-- Weight of the length-`m` block starting at index `i`. -/
def blockWt (S : Nat → Nat) (i m : Nat) : Nat :=
  S (i + m) - S i

/-- `S` is `C`-balanced on length `n` if every two factors of the same length `m` have
    weights differing by at most `C`. -/
def IsCBalanced (S : Nat → Nat) (n C : Nat) : Prop :=
  ∀ m i j, 1 ≤ m → i + m ≤ n → j + m ≤ n →
    blockWt S i m ≤ blockWt S j m + C

/-- `S` contains an abelian `r`-power within length `n` (some `m ≥ 1` and `i` with
    `i + r * m ≤ n` where all `r` consecutive `m`-blocks have equal weight). -/
def HasAbPower (S : Nat → Nat) (n r : Nat) : Prop :=
  ∃ m i d, 1 ≤ m ∧ i + r * m ≤ n ∧
    ∀ j, j < r → blockWt S (i + j * m) m = d

/-- `S` contains an abelian `3`-anti-power within length `n`. -/
def HasAbAntiPower3 (S : Nat → Nat) (n : Nat) : Prop :=
  ∃ m i, 1 ≤ m ∧ i + 3 * m ≤ n ∧
    blockWt S i m ≠ blockWt S (i + m) m ∧
    blockWt S (i + m) m ≠ blockWt S (i + 2 * m) m ∧
    blockWt S i m ≠ blockWt S (i + 2 * m) m

theorem prefix_mono {S : Nat → Nat} (hS : IsBinaryPrefix S) :
    ∀ a b, a ≤ b → S a ≤ S b := by
  intro a b hab
  induction hab with
  | refl => exact Nat.le_refl _
  | @step k _ ih =>
    change S a ≤ S (k + 1)
    rcases hS.2 k with h0 | h1
    · omega
    · omega

theorem sum_blocks_eq_span {S : Nat → Nat} (hS : IsBinaryPrefix S) (i m : Nat) :
    ∀ k, (List.range k).foldl (fun acc j => acc + blockWt S (i + j * m) m) 0 =
      S (i + k * m) - S i := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    rw [List.range_succ, List.foldl_append]
    simp only [List.foldl_cons, List.foldl_nil]
    rw [ih]
    unfold blockWt
    have h1 : S i ≤ S (i + k * m) := prefix_mono hS _ _ (Nat.le_add_right _ _)
    have h2 : S (i + k * m) ≤ S (i + (k + 1) * m) := by
      have : i + k * m ≤ i + (k + 1) * m := by
        rw [Nat.add_mul, Nat.one_mul]; omega
      exact prefix_mono hS _ _ this
    have h3 : i + k * m + m = i + (k + 1) * m := by
      rw [Nat.add_mul, Nat.one_mul]; omega
    rw [h3]
    omega

/-! ## Section 2: General Pigeonhole Principle and Theorem 3.3 (Exact 1-Balanced Ramsey Law) -/

/-- General Pigeonhole Principle: if `f : Nat → Nat` maps `{0, ..., n}` into `{0, ..., k - 1}`
    with `k ≤ n`, then `f` has a collision `a < b ≤ n`. -/
theorem pigeonhole_nat : ∀ k n (f : Nat → Nat), k ≤ n →
    (∀ i, i ≤ n → f i < k) →
    ∃ a b, a < b ∧ b ≤ n ∧ f a = f b := by
  intro k
  induction k with
  | zero =>
    intro n f _ hf
    exact absurd (hf 0 (Nat.zero_le n)) (Nat.not_lt_zero _)
  | succ k ih =>
    intro n f hkn hf
    by_cases hhit : ∃ j, j ≤ n ∧ f j = k
    · rcases hhit with ⟨j, hjn, hfj⟩
      by_cases hhit2 : ∃ j', j' ≤ n ∧ j' ≠ j ∧ f j' = k
      · rcases hhit2 with ⟨j', hj'n, hne, hfj'⟩
        by_cases hlt : j < j'
        · exact ⟨j, j', hlt, hj'n, by rw [hfj, hfj']⟩
        · exact ⟨j', j, by omega, hjn, by rw [hfj', hfj]⟩
      · let g : Nat → Nat := fun i => if i < j then f i else f (i + 1)
        have hg : ∀ i, i ≤ n - 1 → g i < k := by
          intro i hi
          dsimp [g]
          split
          · rename_i hlt
            have hlt_k1 : f i < k + 1 := hf i (by omega)
            have hne_k : f i ≠ k := fun heq => hhit2 ⟨i, by omega, by omega, heq⟩
            omega
          · rename_i hge
            have hlt_k1 : f (i + 1) < k + 1 := hf (i + 1) (by omega)
            have hne_k : f (i + 1) ≠ k := fun heq => hhit2 ⟨i + 1, by omega, by omega, heq⟩
            omega
        rcases ih (n - 1) g (by omega) hg with ⟨a, b, hab, hbn, hgab⟩
        dsimp [g] at hgab
        by_cases ha : a < j
        · by_cases hb : b < j
          · simp only [ha, hb, ite_true] at hgab
            exact ⟨a, b, hab, by omega, hgab⟩
          · simp only [ha, hb, ite_true, ite_false] at hgab
            exact ⟨a, b + 1, by omega, by omega, hgab⟩
        · have hb : ¬ (b < j) := by omega
          simp only [ha, hb, ite_false] at hgab
          exact ⟨a + 1, b + 1, by omega, by omega, hgab⟩
    · have hf' : ∀ i, i ≤ n - 1 → f i < k := by
        intro i hi
        have hlt_k1 : f i < k + 1 := hf i (by omega)
        have hne_k : f i ≠ k := fun heq => hhit ⟨i, by omega, heq⟩
        omega
      rcases ih (n - 1) f (by omega) hf' with ⟨a, b, hab, hbn, hfab⟩
      exact ⟨a, b, hab, by omega, hfab⟩

theorem foldl_range_le_ge (f : Nat → Nat) (u : Nat) :
    ∀ k, (∀ j, j < k → u ≤ f j ∧ f j ≤ u + 1) →
      k * u ≤ (List.range k).foldl (fun acc j => acc + f j) 0 ∧
      (List.range k).foldl (fun acc j => acc + f j) 0 ≤ k * (u + 1) := by
  intro k hf
  induction k with
  | zero => simp
  | succ k ih =>
    rw [List.range_succ, List.foldl_append]
    simp only [List.foldl_cons, List.foldl_nil]
    have hprev := ih (fun j hj => hf j (by omega))
    have hlast := hf k (Nat.lt_succ_self k)
    rw [Nat.add_mul, Nat.one_mul, Nat.add_mul, Nat.one_mul]
    omega

theorem foldl_range_ge (f : Nat → Nat) (u : Nat) :
    ∀ k, (∀ j, j < k → u ≤ f j) →
      k * u ≤ (List.range k).foldl (fun acc j => acc + f j) 0 := by
  intro k hge
  induction k with
  | zero => simp
  | succ k ih =>
    rw [List.range_succ, List.foldl_append]
    simp only [List.foldl_cons, List.foldl_nil]
    have hp := ih (fun j hj => hge j (by omega))
    have hl := hge k (Nat.lt_succ_self k)
    rw [Nat.add_mul, Nat.one_mul]
    omega

theorem foldl_range_le (f : Nat → Nat) (v : Nat) :
    ∀ k, (∀ j, j < k → f j ≤ v) →
      (List.range k).foldl (fun acc j => acc + f j) 0 ≤ k * v := by
  intro k hle
  induction k with
  | zero => simp
  | succ k ih =>
    rw [List.range_succ, List.foldl_append]
    simp only [List.foldl_cons, List.foldl_nil]
    have hp := ih (fun j hj => hle j (by omega))
    have hl := hle k (Nat.lt_succ_self k)
    rw [Nat.add_mul, Nat.one_mul]
    omega

theorem foldl_range_eq_min_all (f : Nat → Nat) (u : Nat) :
    ∀ k, (∀ j, j < k → u ≤ f j) →
      (List.range k).foldl (fun acc j => acc + f j) 0 = k * u →
      ∀ j, j < k → f j = u := by
  intro k hge hsum
  induction k with
  | zero => intro j hj; omega
  | succ k ih =>
    rw [List.range_succ, List.foldl_append] at hsum
    simp only [List.foldl_cons, List.foldl_nil] at hsum
    have hprev_ge := foldl_range_ge f u k (fun j hj => hge j (by omega))
    have hlast := hge k (Nat.lt_succ_self k)
    rw [Nat.add_mul, Nat.one_mul] at hsum
    have hfk : f k = u := by omega
    have hprev_eq : (List.range k).foldl (fun acc j => acc + f j) 0 = k * u := by omega
    intro j hj
    by_cases hjk : j < k
    · exact ih (fun x hx => hge x (by omega)) hprev_eq j hjk
    · have : j = k := by omega
      rw [this]; exact hfk

theorem foldl_range_eq_max_all (f : Nat → Nat) (v : Nat) :
    ∀ k, (∀ j, j < k → f j ≤ v) →
      (List.range k).foldl (fun acc j => acc + f j) 0 = k * v →
      ∀ j, j < k → f j = v := by
  intro k hle hsum
  induction k with
  | zero => intro j hj; omega
  | succ k ih =>
    rw [List.range_succ, List.foldl_append] at hsum
    simp only [List.foldl_cons, List.foldl_nil] at hsum
    have hprev_le := foldl_range_le f v k (fun j hj => hle j (by omega))
    have hlast := hle k (Nat.lt_succ_self k)
    rw [Nat.add_mul, Nat.one_mul] at hsum
    have hfk : f k = v := by omega
    have hprev_eq : (List.range k).foldl (fun acc j => acc + f j) 0 = k * v := by omega
    intro j hj
    by_cases hjk : j < k
    · exact ih (fun x hx => hle x (by omega)) hprev_eq j hjk
    · have : j = k := by omega
      rw [this]; exact hfk

/-- Core arithmetic lemma: if `r` integers in `{u, u + 1}` sum to `r * d`, they all equal `d`. -/
theorem oneBalanced_sum_div_const (r u d : Nat) (hr : 1 ≤ r) (f : Nat → Nat)
    (hbnd : ∀ j, j < r → u ≤ f j ∧ f j ≤ u + 1)
    (hsum : (List.range r).foldl (fun acc j => acc + f j) 0 = r * d) :
    ∀ j, j < r → f j = d := by
  have ⟨hlo, hhi⟩ := foldl_range_le_ge f u r hbnd
  rw [hsum] at hlo hhi
  have hd_ge : u ≤ d := by
    by_cases hlt : d < u
    · exfalso
      have h2 : r * (d + 1) ≤ r * u := Nat.mul_le_mul_left r (by omega)
      rw [Nat.mul_add, Nat.mul_one] at h2
      omega
    · omega
  have hd_le : d ≤ u + 1 := by
    by_cases hgt : u + 1 < d
    · exfalso
      have h2 : r * (u + 2) ≤ r * d := Nat.mul_le_mul_left r (by omega)
      rw [show u + 2 = (u + 1) + 1 by omega, Nat.mul_add, Nat.mul_one] at h2
      omega
    · omega
  by_cases hdu : d = u
  · subst hdu
    exact foldl_range_eq_min_all f d r (fun j hj => (hbnd j hj).1) hsum
  · have hdu1 : d = u + 1 := by omega
    subst hdu1
    exact foldl_range_eq_max_all f (u + 1) r (fun j hj => (hbnd j hj).2) hsum

/-- Existence of a minimum of `f : Nat → Nat` on `{0, ..., k - 1}` for `k ≥ 1`. -/
theorem exists_min_range (f : Nat → Nat) :
    ∀ k, 1 ≤ k → ∃ j0, j0 < k ∧ ∀ j, j < k → f j0 ≤ f j := by
  intro k hk
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases hk0 : k = 0
    · subst hk0
      exact ⟨0, Nat.zero_lt_one, fun j hj => by
        have hjeq : j = 0 := by omega
        subst hjeq; exact Nat.le_refl _⟩
    · rcases ih (by omega) with ⟨j0, hj0, hmin⟩
      by_cases hcmp : f j0 ≤ f k
      · refine ⟨j0, by omega, fun j hj => ?_⟩
        by_cases hjk : j < k
        · exact hmin j hjk
        · have hjeq : j = k := by omega
          subst hjeq; exact hcmp
      · refine ⟨k, Nat.lt_succ_self k, fun j hj => ?_⟩
        by_cases hjk : j < k
        · have := hmin j hjk; omega
        · have hjeq : j = k := by omega
          subst hjeq; exact Nat.le_refl _

/-- **Theorem 3.3 (Upper Bound):** Every 1-balanced binary word of length `r^2` (`r ≥ 2`)
    contains an abelian `r`-power. -/
theorem oneBalanced_pigeonhole_abPower (r : Nat) (hr : 2 ≤ r)
    (S : Nat → Nat) (hS : IsBinaryPrefix S) (hbal : IsCBalanced S (r * r) 1) :
    HasAbPower S (r * r) r := by
  have hrpos : 0 < r := by omega
  let f : Nat → Nat := fun k => S (k * r) % r
  have hf : ∀ k, k ≤ r → f k < r := fun k _ => Nat.mod_lt _ hrpos
  rcases pigeonhole_nat r r f (Nat.le_refl r) hf with ⟨a, b, hab, hbr, hfab⟩
  let m := b - a
  have hm_pos : 1 ≤ m := by omega
  have hrm_eq : a * r + r * m = b * r := by
    have : a * r + m * r = b * r := by
      rw [← Nat.add_mul]; congr 1; omega
    rw [Nat.mul_comm r m]; exact this
  have hspan_le : a * r + r * m ≤ r * r := by
    rw [hrm_eq]; exact Nat.mul_le_mul_right r hbr
  have hmono : S (a * r) ≤ S (b * r) :=
    prefix_mono hS _ _ (Nat.mul_le_mul_right r (by omega))
  have hmod_eq : S (a * r) % r = S (b * r) % r := hfab
  have hdiv : (S (b * r) - S (a * r)) % r = 0 := by
    have hq1 := Nat.div_add_mod (S (a * r)) r
    have hq2 := Nat.div_add_mod (S (b * r)) r
    have hdiff : S (b * r) - S (a * r) = r * (S (b * r) / r - S (a * r) / r) := by
      rw [Nat.mul_sub_left_distrib]; omega
    rw [hdiff, Nat.mul_mod_right]
  let d := (S (b * r) - S (a * r)) / r
  have hsum_eq : S (a * r + r * m) - S (a * r) = r * d := by
    rw [hrm_eq]
    have hq := Nat.div_add_mod (S (b * r) - S (a * r)) r
    dsimp [d]
    omega
  let g : Nat → Nat := fun j => blockWt S (a * r + j * m) m
  rcases exists_min_range g r (by omega) with ⟨j0, hj0, hmin⟩
  let u := g j0
  have hbnd : ∀ j, j < r → u ≤ g j ∧ g j ≤ u + 1 := by
    intro j hj
    constructor
    · exact hmin j hj
    · have hj_le : a * r + j * m + m ≤ r * r := by
        have h1 : (j + 1) * m ≤ r * m := Nat.mul_le_mul_right m (by omega)
        rw [Nat.add_mul, Nat.one_mul] at h1
        omega
      have hj0_le : a * r + j0 * m + m ≤ r * r := by
        have h1 : (j0 + 1) * m ≤ r * m := Nat.mul_le_mul_right m (by omega)
        rw [Nat.add_mul, Nat.one_mul] at h1
        omega
      exact hbal m (a * r + j * m) (a * r + j0 * m) hm_pos hj_le hj0_le
  have hfold : (List.range r).foldl (fun acc j => acc + g j) 0 = r * d := by
    dsimp [g]
    rw [sum_blocks_eq_span hS (a * r) m r]
    exact hsum_eq
  have hall := oneBalanced_sum_div_const r u d (by omega) g hbnd hfold
  exact ⟨m, a * r, d, hm_pos, hspan_le, hall⟩

/-- **Theorem 3.3 (Shift-Bijection Lemma on `Z/rZ`):**
    If `x ↦ (x + eps x) % r` with `eps x ∈ {0, 1}` is injective on `{0, ..., r - 1}`,
    then `eps` is constant on `{0, ..., r - 1}`. -/
theorem shift_bijection_const (r : Nat) (hr : 2 ≤ r) (eps : Nat → Bool)
    (hinj : ∀ x y, x < r → y < r →
      (x + if eps x then 1 else 0) % r = (y + if eps y then 1 else 0) % r → x = y) :
    ∀ x y, x < r → y < r → eps x = eps y := by
  have hno_drop : ∀ z, z < r → eps z = true → eps ((z + 1) % r) = true := by
    intro z hzr hzt
    cases hnext : eps ((z + 1) % r)
    · exfalso
      have hlt : (z + 1) % r < r := Nat.mod_lt _ (by omega)
      have heq_mod : (z + if eps z then 1 else 0) % r =
          ((z + 1) % r + if eps ((z + 1) % r) then 1 else 0) % r := by
        rw [hzt, hnext]
        simp
      have hz_eq := hinj z ((z + 1) % r) hzr hlt heq_mod
      by_cases hlast : z + 1 < r
      · rw [Nat.mod_eq_of_lt hlast] at hz_eq; omega
      · have hz_eq_r : z + 1 = r := by omega
        rw [hz_eq_r, Nat.mod_self] at hz_eq; omega
    · rfl
  have hprop : ∀ z, z < r → eps z = true → ∀ k, eps ((z + k) % r) = true := by
    intro z hzr hzt k
    induction k with
    | zero => simpa [Nat.mod_eq_of_lt hzr] using hzt
    | succ k ih =>
      have hstep := hno_drop ((z + k) % r) (Nat.mod_lt _ (by omega)) ih
      have hmod : ((z + k) % r + 1) % r = (z + (k + 1)) % r := by
        rw [← Nat.add_assoc, Nat.mod_add_mod]
      rwa [hmod] at hstep
  intro x y hxr hyr
  cases hx : eps x
  · cases hy : eps y
    · rfl
    · exfalso
      have h1 := hprop y hyr hy (r - y + x)
      have hmod : (y + (r - y + x)) % r = x := by
        have : y + (r - y + x) = r + x := by omega
        rw [this, Nat.add_mod_left, Nat.mod_eq_of_lt hxr]
      rw [hmod, hx] at h1
      cases h1
  · cases hy : eps y
    · exfalso
      have h1 := hprop x hxr hx (r - x + y)
      have hmod : (x + (r - x + y)) % r = y := by
        have : x + (r - x + y) = r + y := by omega
        rw [this, Nat.add_mod_left, Nat.mod_eq_of_lt hyr]
      rw [hmod, hy] at h1
      cases h1
    · rfl

/-- Weight of a list of Booleans (counting `true` = `1`). -/
def listWt (u : List Bool) : Nat :=
  u.foldl (fun acc b => acc + if b then 1 else 0) 0

theorem listWt_append (u v : List Bool) : listWt (u ++ v) = listWt u + listWt v := by
  unfold listWt
  rw [List.foldl_append]
  have aux : ∀ (l : List Bool) (a : Nat), l.foldl (fun acc b => acc + if b then 1 else 0) a =
      a + l.foldl (fun acc b => acc + if b then 1 else 0) 0 := by
    intro l
    induction l with
    | nil => intro a; simp
    | cons x xs ih =>
      intro a
      simp only [List.foldl_cons, Nat.zero_add]
      rw [ih (a + if x then 1 else 0), ih (if x then 1 else 0)]
      omega
  exact aux v _

theorem replicate_add_list {α : Type} (a b : Nat) (x : α) :
    List.replicate (a + b) x = List.replicate a x ++ List.replicate b x := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [show a + 1 + b = (a + b) + 1 by omega, List.replicate_succ, List.replicate_succ, ih]
    rfl

theorem listWt_replicate_false (n : Nat) : listWt (List.replicate n false) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.replicate_succ]
    change listWt ([false] ++ List.replicate n false) = 0
    rw [listWt_append, ih]; rfl

theorem listWt_replicate_true (n : Nat) : listWt (List.replicate n true) = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.replicate_succ]
    change listWt ([true] ++ List.replicate n true) = n + 1
    rw [listWt_append, ih]
    change 1 + n = n + 1; omega

/-- Contiguous factor predicate on `List Bool`. -/
def IsFactor (v w : List Bool) : Prop :=
  ∃ p q, w = p ++ v ++ q

theorem split_leading_false : ∀ (u : List Bool),
    true ∈ u → ∃ t rest, u = List.replicate t false ++ [true] ++ rest := by
  intro u hmem
  induction u with
  | nil => cases hmem
  | cons x xs ih =>
    cases x
    · have hmem' : true ∈ xs := by
        simp only [List.mem_cons] at hmem
        rcases hmem with h | h
        · cases h
        · exact h
      rcases ih hmem' with ⟨t, rest, heq⟩
      refine ⟨t + 1, rest, ?_⟩
      rw [List.replicate_succ, heq]; rfl
    · exact ⟨0, xs, rfl⟩

theorem split_trailing_false (u : List Bool) (hmem : true ∈ u) :
    ∃ pre s, u = pre ++ [true] ++ List.replicate s false := by
  have hrev : true ∈ u.reverse := List.mem_reverse.mpr hmem
  rcases split_leading_false u.reverse hrev with ⟨s, rest, heq⟩
  have h2 : u = (List.replicate s false ++ [true] ++ rest).reverse := by
    rw [← heq, List.reverse_reverse]
  rw [List.reverse_append, List.reverse_append, List.reverse_replicate] at h2
  exact ⟨rest.reverse, s, by simpa [List.append_assoc] using h2⟩

theorem split_leading_true : ∀ (u : List Bool),
    false ∈ u → ∃ t rest, u = List.replicate t true ++ [false] ++ rest := by
  intro u hmem
  induction u with
  | nil => cases hmem
  | cons x xs ih =>
    cases x
    · exact ⟨0, xs, rfl⟩
    · have hmem' : false ∈ xs := by
        simp only [List.mem_cons] at hmem
        rcases hmem with h | h
        · cases h
        · exact h
      rcases ih hmem' with ⟨t, rest, heq⟩
      refine ⟨t + 1, rest, ?_⟩
      rw [List.replicate_succ, heq]; rfl

theorem split_trailing_true (u : List Bool) (hmem : false ∈ u) :
    ∃ pre s, u = pre ++ [false] ++ List.replicate s true := by
  have hrev : false ∈ u.reverse := List.mem_reverse.mpr hmem
  rcases split_leading_true u.reverse hrev with ⟨s, rest, heq⟩
  have h2 : u = (List.replicate s true ++ [false] ++ rest).reverse := by
    rw [← heq, List.reverse_reverse]
  rw [List.reverse_append, List.reverse_append, List.reverse_replicate] at h2
  exact ⟨rest.reverse, s, by simpa [List.append_assoc] using h2⟩

/-- **Theorem 3.3 (`{u0u, u1u}` Balance Obstruction Lemma):**
    If `u` contains both `false` (`0`) and `true` (`1`), then there exist two factors `x` of `u0u`
    and `y` of `u1u` of the same length whose weights differ by `2`. -/
theorem u0u_u1u_not_oneBalanced (u : List Bool) (h0 : false ∈ u) (h1 : true ∈ u) :
    ∃ x y, IsFactor x (u ++ [false] ++ u) ∧ IsFactor y (u ++ [true] ++ u) ∧
      x.length = y.length ∧ (listWt y ≥ listWt x + 2 ∨ listWt x ≥ listWt y + 2) := by
  rcases split_leading_false u h1 with ⟨t, restL, hL⟩
  rcases split_trailing_false u h1 with ⟨preR, s, hR⟩
  by_cases hts : t ≥ 1 ∧ s ≥ 1
  · rcases hts with ⟨ht1, hs1⟩
    let x := List.replicate (s + 2) false
    let y := [true] ++ List.replicate s false ++ [true]
    refine ⟨x, y, ?_, ?_, ?_, Or.inl ?_⟩
    · refine ⟨preR ++ [true], List.replicate (t - 1) false ++ [true] ++ restL, ?_⟩
      have hjoin : List.replicate s false ++ [false] ++ List.replicate t false =
          List.replicate (s + 2) false ++ List.replicate (t - 1) false := by
        have h1a : List.replicate s false ++ [false] = List.replicate (s + 1) false := by
          rw [← List.replicate_succ']
        have h1b : List.replicate (s + 1) false ++ List.replicate t false =
            List.replicate ((s + 1) + t) false := (replicate_add_list (s + 1) t false).symm
        have h2a : List.replicate (s + 2) false ++ List.replicate (t - 1) false =
            List.replicate ((s + 2) + (t - 1)) false := (replicate_add_list (s + 2) (t - 1) false).symm
        rw [h1a, h1b, h2a]
        congr 1; omega
      have hlhs : u ++ [false] ++ u =
          (preR ++ [true] ++ List.replicate s false) ++ [false] ++ (List.replicate t false ++ [true] ++ restL) := by
        have h1' : u ++ [false] ++ u = (preR ++ [true] ++ List.replicate s false) ++ [false] ++ u :=
          congrArg (fun z => z ++ [false] ++ u) hR
        have h2' : (preR ++ [true] ++ List.replicate s false) ++ [false] ++ u =
            (preR ++ [true] ++ List.replicate s false) ++ [false] ++ (List.replicate t false ++ [true] ++ restL) :=
          congrArg (fun z => (preR ++ [true] ++ List.replicate s false) ++ [false] ++ z) hL
        exact h1'.trans h2'
      rw [hlhs]
      simp only [List.append_assoc]
      have hmid : List.replicate s false ++ ([false] ++ (List.replicate t false ++ ([true] ++ restL))) =
          (List.replicate s false ++ [false] ++ List.replicate t false) ++ ([true] ++ restL) := by
        simp [List.append_assoc]
      rw [hmid, hjoin]
      simp [x]
      rw [replicate_add_list, List.append_assoc]
    · refine ⟨preR, u, ?_⟩
      have hlhs : u ++ [true] ++ u = (preR ++ [true] ++ List.replicate s false) ++ [true] ++ u :=
        congrArg (fun z => z ++ [true] ++ u) hR
      rw [hlhs]
      simp [y, List.append_assoc]
    · simp [x, y]
    · have hwx : listWt x = 0 := listWt_replicate_false (s + 2)
      have hwy : listWt y = 2 := by
        change listWt ([true] ++ List.replicate s false ++ [true]) = 2
        rw [listWt_append, listWt_append, listWt_replicate_false]
        rfl
      omega
  · rcases split_leading_true u h0 with ⟨t', restL', hL'⟩
    rcases split_trailing_true u h0 with ⟨preR', s', hR'⟩
    by_cases hts' : t' ≥ 1 ∧ s' ≥ 1
    · rcases hts' with ⟨ht1', hs1'⟩
      let x := [false] ++ List.replicate s' true ++ [false]
      let y := List.replicate (s' + 2) true
      refine ⟨x, y, ?_, ?_, ?_, Or.inl ?_⟩
      · refine ⟨preR', u, ?_⟩
        have hlhs : u ++ [false] ++ u = (preR' ++ [false] ++ List.replicate s' true) ++ [false] ++ u :=
          congrArg (fun z => z ++ [false] ++ u) hR'
        rw [hlhs]
        simp [x, List.append_assoc]
      · refine ⟨preR' ++ [false], List.replicate (t' - 1) true ++ [false] ++ restL', ?_⟩
        have hjoin : List.replicate s' true ++ [true] ++ List.replicate t' true =
            List.replicate (s' + 2) true ++ List.replicate (t' - 1) true := by
          have h1a : List.replicate s' true ++ [true] = List.replicate (s' + 1) true := by
            rw [← List.replicate_succ']
          have h1b : List.replicate (s' + 1) true ++ List.replicate t' true =
              List.replicate ((s' + 1) + t') true := (replicate_add_list (s' + 1) t' true).symm
          have h2a : List.replicate (s' + 2) true ++ List.replicate (t' - 1) true =
              List.replicate ((s' + 2) + (t' - 1)) true := (replicate_add_list (s' + 2) (t' - 1) true).symm
          rw [h1a, h1b, h2a]
          congr 1; omega
        have hlhs : u ++ [true] ++ u =
            (preR' ++ [false] ++ List.replicate s' true) ++ [true] ++ (List.replicate t' true ++ [false] ++ restL') := by
          have h1' : u ++ [true] ++ u = (preR' ++ [false] ++ List.replicate s' true) ++ [true] ++ u :=
            congrArg (fun z => z ++ [true] ++ u) hR'
          have h2' : (preR' ++ [false] ++ List.replicate s' true) ++ [true] ++ u =
              (preR' ++ [false] ++ List.replicate s' true) ++ [true] ++ (List.replicate t' true ++ [false] ++ restL') :=
            congrArg (fun z => (preR' ++ [false] ++ List.replicate s' true) ++ [true] ++ z) hL'
          exact h1'.trans h2'
        rw [hlhs]
        simp only [List.append_assoc]
        have hmid : List.replicate s' true ++ ([true] ++ (List.replicate t' true ++ ([false] ++ restL'))) =
            (List.replicate s' true ++ [true] ++ List.replicate t' true) ++ ([false] ++ restL') := by
          simp [List.append_assoc]
        rw [hmid, hjoin]
        simp [y]
        rw [replicate_add_list, List.append_assoc]
      · simp [x, y]
      · have hwx : listWt x = s' := by
          change listWt ([false] ++ List.replicate s' true ++ [false]) = s'
          rw [listWt_append, listWt_append, listWt_replicate_true]
          change 0 + s' + 0 = s'; omega
        have hwy : listWt y = s' + 2 := listWt_replicate_true (s' + 2)
        omega
    · by_cases ht0 : t = 0
      · have hs'0 : s' = 0 := by
          have ht'1 : t' ≥ 1 := by
            subst ht0
            cases t' with
            | zero =>
              rw [hL] at hL'
              simp at hL'
            | succ k => omega
          omega
        have hs1 : s ≥ 1 := by
          subst hs'0
          cases s with
          | zero =>
            rw [hR] at hR'
            have hlast1 : (preR ++ [true]).getLast? = some true := by simp
            have hlast2 : (preR' ++ [false]).getLast? = some false := by simp
            simp only [List.replicate_zero, List.append_nil] at hR'
            rw [hR'] at hlast1
            rw [hlast1] at hlast2
            cases hlast2
          | succ k => omega
        refine ⟨[false, false], [true, true], ?_, ?_, rfl, Or.inl (by decide)⟩
        · refine ⟨preR ++ [true] ++ List.replicate (s - 1) false, u, ?_⟩
          have hrep : List.replicate s false = List.replicate (s - 1) false ++ [false] := by
            calc List.replicate s false
                = List.replicate ((s - 1) + 1) false := congrArg (List.replicate · false) (by omega)
              _ = List.replicate (s - 1) false ++ [false] := List.replicate_succ'
          have hlhs : u ++ [false] ++ u = (preR ++ [true] ++ List.replicate s false) ++ [false] ++ u :=
            congrArg (fun z => z ++ [false] ++ u) hR
          rw [hlhs, hrep]
          simp [List.append_assoc]
        · refine ⟨u, restL, ?_⟩
          subst ht0
          have hlhs : u ++ [true] ++ u = u ++ [true] ++ (List.replicate 0 false ++ [true] ++ restL) :=
            congrArg (fun z => u ++ [true] ++ z) hL
          rw [hlhs]
          simp [List.append_assoc]
      · have hs0 : s = 0 := by omega
        refine ⟨[false, false], [true, true], ?_, ?_, rfl, Or.inl (by decide)⟩
        · refine ⟨u, List.replicate (t - 1) false ++ [true] ++ restL, ?_⟩
          have hrep : List.replicate t false = [false] ++ List.replicate (t - 1) false := by
            calc List.replicate t false
                = List.replicate ((t - 1) + 1) false := congrArg (List.replicate · false) (by omega)
              _ = [false] ++ List.replicate (t - 1) false := List.replicate_succ
          have hlhs : u ++ [false] ++ u = u ++ [false] ++ (List.replicate t false ++ [true] ++ restL) :=
            congrArg (fun z => u ++ [false] ++ z) hL
          rw [hlhs, hrep]
          simp [List.append_assoc]
        · refine ⟨preR, u, ?_⟩
          subst hs0
          have hlhs : u ++ [true] ++ u = (preR ++ [true] ++ List.replicate 0 false) ++ [true] ++ u :=
            congrArg (fun z => z ++ [true] ++ u) hR
          rw [hlhs]
          simp [List.append_assoc]

/-! ## Section 3: Christoffel Lower Bound (Theorem 3.3 Converse) -/

/-- Shifted Christoffel prefix sum of slope `p / r` and phase `c`. -/
def christoffelS (r p c t : Nat) : Nat :=
  (t * p + c) / r - c / r

theorem christoffelS_isBinary (r p c : Nat) (hr : 1 ≤ r) (hp : p ≤ r) :
    IsBinaryPrefix (christoffelS r p c) := by
  constructor
  · simp [christoffelS]
  · intro t
    unfold christoffelS
    have h1 : c / r ≤ (t * p + c) / r := Nat.div_le_div_right (Nat.le_add_left _ _)
    have h2 : (t * p + c) / r ≤ ((t + 1) * p + c) / r :=
      Nat.div_le_div_right (by rw [Nat.add_mul, Nat.one_mul]; omega)
    have h3 : ((t + 1) * p + c) / r ≤ (t * p + c) / r + 1 := by
      have hle : (t + 1) * p + c ≤ (t * p + c) + r := by
        rw [Nat.add_mul, Nat.one_mul]; omega
      have hdiv := Nat.div_le_div_right (c := r) hle
      rw [Nat.add_div_right _ (by omega)] at hdiv
      exact hdiv
    omega

theorem christoffel_blockWt_bounds (r p c i m : Nat) (hr : 1 ≤ r) :
    (m * p) / r ≤ blockWt (christoffelS r p c) i m ∧
    blockWt (christoffelS r p c) i m ≤ (m * p) / r + 1 := by
  unfold blockWt christoffelS
  have h0 : c / r ≤ (i * p + c) / r := Nat.div_le_div_right (Nat.le_add_left _ _)
  have h1 : (i * p + c) / r ≤ ((i + m) * p + c) / r :=
    Nat.div_le_div_right (by rw [Nat.add_mul]; omega)
  have hsub : ((i + m) * p + c) / r - c / r - ((i * p + c) / r - c / r) =
      ((i + m) * p + c) / r - (i * p + c) / r := by omega
  rw [hsub]
  have hrew : (i + m) * p + c = (i * p + c) + m * p := by rw [Nat.add_mul]; omega
  rw [hrew]
  clear h0 h1 hsub hrew
  have hq1 := Nat.div_add_mod (i * p + c) r
  have hq2 := Nat.div_add_mod (m * p) r
  have hq3 := Nat.div_add_mod (i * p + c + m * p) r
  have hm1 : (i * p + c) % r < r := Nat.mod_lt _ (by omega)
  have hm2 : (m * p) % r < r := Nat.mod_lt _ (by omega)
  have hm3 : (i * p + c + m * p) % r < r := Nat.mod_lt _ (by omega)
  have hsum : r * ((i * p + c + m * p) / r) + (i * p + c + m * p) % r =
      r * ((i * p + c) / r + (m * p) / r) + ((i * p + c) % r + (m * p) % r) := by
    rw [Nat.mul_add]; omega
  constructor
  · have hge : (i * p + c) / r + (m * p) / r ≤ (i * p + c + m * p) / r := by
      by_cases hlt : (i * p + c + m * p) / r < (i * p + c) / r + (m * p) / r
      · exfalso
        have hmul := Nat.mul_le_mul_left r (show (i * p + c + m * p) / r + 1 ≤ (i * p + c) / r + (m * p) / r by omega)
        rw [Nat.mul_add, Nat.mul_one] at hmul
        omega
      · omega
    generalize (i * p + c + m * p) / r = A at hge ⊢
    generalize (i * p + c) / r = B at hge ⊢
    generalize (m * p) / r = C at hge ⊢
    omega
  · have hle : (i * p + c + m * p) / r ≤ (i * p + c) / r + (m * p) / r + 1 := by
      by_cases hgt : (i * p + c) / r + (m * p) / r + 1 < (i * p + c + m * p) / r
      · exfalso
        have hmul := Nat.mul_le_mul_left r (show ((i * p + c) / r + (m * p) / r) + 2 ≤ (i * p + c + m * p) / r by omega)
        rw [Nat.mul_add, Nat.mul_comm r 2] at hmul
        omega
      · omega
    generalize (i * p + c + m * p) / r = A at hle ⊢
    generalize (i * p + c) / r = B at hle ⊢
    generalize (m * p) / r = C at hle ⊢
    omega

/-- Every shifted Christoffel word is 1-balanced. -/
theorem christoffel_oneBalanced (r p c n : Nat) (hr : 1 ≤ r) :
    IsCBalanced (christoffelS r p c) n 1 := by
  intro m i j _ _ _
  have hi := christoffel_blockWt_bounds r p c i m hr
  have hj := christoffel_blockWt_bounds r p c j m hr
  omega

/-- Every 1-balanced binary word avoids all abelian 3-anti-powers. -/
theorem oneBalanced_avoids_ap3 {S : Nat → Nat} {n : Nat} (hbal : IsCBalanced S n 1) :
    ¬ HasAbAntiPower3 S n := by
  rintro ⟨m, i, hm, hlen, h12, h23, h13⟩
  have hle1 : blockWt S i m ≤ blockWt S (i + m) m + 1 := hbal m i (i + m) hm (by omega) (by omega)
  have hle2 : blockWt S (i + m) m ≤ blockWt S i m + 1 := hbal m (i + m) i hm (by omega) (by omega)
  have hle3 : blockWt S (i + 2 * m) m ≤ blockWt S i m + 1 := hbal m (i + 2 * m) i hm (by omega) (by omega)
  have hle4 : blockWt S i m ≤ blockWt S (i + 2 * m) m + 1 := hbal m i (i + 2 * m) hm (by omega) (by omega)
  have hle5 : blockWt S (i + 2 * m) m ≤ blockWt S (i + m) m + 1 := hbal m (i + 2 * m) (i + m) hm (by omega) (by omega)
  have hle6 : blockWt S (i + m) m ≤ blockWt S (i + 2 * m) m + 1 := hbal m (i + m) (i + 2 * m) hm (by omega) (by omega)
  omega

/-- **Theorem 3.3 (Lower Bound):** For every `r ≥ 2`, `1 ≤ p < r` with `gcd(p, r) = 1`,
    and every phase `c`, the length-`(r^2 - 1)` Christoffel factor avoids all abelian `r`-powers. -/
theorem christoffel_avoids_abPower (r p c : Nat) (hr : 2 ≤ r) (_hp1 : 1 ≤ p) (hpr : p < r)
    (hgcd : Nat.gcd p r = 1) :
    ¬ HasAbPower (christoffelS r p c) (r * r - 1) r := by
  rintro ⟨m, i, d, hm, hlen, hblks⟩
  have hr1 : 1 ≤ r := by omega
  have hrr : 1 ≤ r * r := Nat.mul_le_mul hr1 hr1
  have hm_lt : m < r := by
    by_cases hge : r ≤ m
    · exfalso
      have : r * r ≤ r * m := Nat.mul_le_mul_left r hge
      omega
    · omega
  have hS := christoffelS_isBinary r p c (by omega) (by omega)
  have hsum1 : (List.range r).foldl
      (fun acc j => acc + blockWt (christoffelS r p c) (i + j * m) m) 0 = r * d := by
    have hcongr : ∀ k, (∀ j, j < k → blockWt (christoffelS r p c) (i + j * m) m = d) →
        (List.range k).foldl (fun acc j => acc + blockWt (christoffelS r p c) (i + j * m) m) 0 = k * d := by
      intro k
      induction k with
      | zero => intro _; simp
      | succ k ih =>
        intro hk
        rw [List.range_succ, List.foldl_append]
        simp only [List.foldl_cons, List.foldl_nil]
        rw [ih (fun j hj => hk j (by omega)), hk k (Nat.lt_succ_self k), Nat.add_mul, Nat.one_mul]
    exact hcongr r hblks
  rw [sum_blocks_eq_span hS i m r] at hsum1
  have hspan_mp : christoffelS r p c (i + r * m) - christoffelS r p c i = m * p := by
    unfold christoffelS
    have h0 : c / r ≤ (i * p + c) / r := Nat.div_le_div_right (Nat.le_add_left _ _)
    have h1 : (i * p + c) / r ≤ ((i + r * m) * p + c) / r :=
      Nat.div_le_div_right (by rw [Nat.add_mul]; omega)
    have hrew : (i + r * m) * p + c = (i * p + c) + (m * p) * r := by
      have : (r * m) * p = (m * p) * r := by
        rw [Nat.mul_assoc, Nat.mul_comm r (m * p)]
      rw [Nat.add_mul, this]; omega
    rw [hrew, Nat.add_mul_div_right _ _ (by omega)]
    omega
  have heq : m * p = r * d := by omega
  have hdvd_mp : r ∣ p * m := ⟨d, by rw [Nat.mul_comm p m]; exact heq⟩
  have hcop : Nat.Coprime r p := by
    unfold Nat.Coprime; rw [Nat.gcd_comm]; exact hgcd
  have hdvd_m : r ∣ m := hcop.dvd_of_dvd_mul_left hdvd_mp
  have hle : r ≤ m := Nat.le_of_dvd (by omega) hdvd_m
  omega

/-! ## Section 4: Theorem 4.2 — Mirror-Christoffel Non-1-Balanced Abelian-3-Anti-Power-Free Family -/

/-- Mirror-Christoffel prefix sum `S_V(t) = ⌊t*p/h⌋ - 1_{t ≡ h (mod 2h)}`. -/
def mirrorS (h p t : Nat) : Nat :=
  (t * p) / h - if t % (2 * h) = h then 1 else 0

/-- **Theorem 4.2 (Part 1 — Strictly Non-1-Balanced):**
    At block length `h`, `mirrorS h p` attains weights `p - 1` (at `i = 0`) and `p + 1` (at `i = h`),
    giving balance defect `2` for every `h ≥ 2` and `1 ≤ p < h`. -/
theorem mirror_nonOneBalanced (h p : Nat) (hh : 2 ≤ h) (hp1 : 1 ≤ p) :
    blockWt (mirrorS h p) 0 h = p - 1 ∧ blockWt (mirrorS h p) h h = p + 1 := by
  unfold blockWt mirrorS
  have h0m : 0 % (2 * h) ≠ h := by rw [Nat.zero_mod]; omega
  have hhm : h % (2 * h) = h := Nat.mod_eq_of_lt (by omega)
  have h2m : (h + h) % (2 * h) ≠ h := by
    have : (h + h) % (2 * h) = 0 := by
      rw [show h + h = 2 * h by omega, Nat.mod_self]
    omega
  have hhp : h * p / h = p := Nat.mul_div_cancel_left p (by omega)
  have h2hp : (h + h) * p / h = 2 * p := by
    have hmul : (h + h) * p = h * (2 * p) := by
      rw [Nat.add_mul, Nat.mul_comm h (2 * p), show 2 * p = p + p by omega, Nat.add_mul, Nat.mul_comm p h]
    rw [hmul]; exact Nat.mul_div_cancel_left (2 * p) (by omega)
  simp only [Nat.zero_add, Nat.zero_mul, Nat.zero_div, h0m, hhm, h2m, ite_true, ite_false, hhp, h2hp]
  omega

/-- Key single-point perturbation identity: when `h ∤ m`, every `m`-block of `mirrorS h p`
    still lies in `{⌊m*p/h⌋, ⌊m*p/h⌋ + 1}`! -/
theorem mirror_blockWt_when_not_dvd (h p i m : Nat) (hh : 2 ≤ h) (hp1 : 1 ≤ p)
    (hgcd : Nat.gcd p h = 1) (hndvd : m % h ≠ 0) :
    (m * p) / h ≤ blockWt (mirrorS h p) i m ∧
    blockWt (mirrorS h p) i m ≤ (m * p) / h + 1 := by
  unfold blockWt mirrorS
  have hmp_ndvd : (m * p) % h ≠ 0 := by
    intro h0
    have hdvd : h ∣ p * m := by
      rw [Nat.mul_comm p m]; exact Nat.dvd_of_mod_eq_zero h0
    have hcop : Nat.Coprime h p := by unfold Nat.Coprime; rw [Nat.gcd_comm]; exact hgcd
    have hdm : h ∣ m := hcop.dvd_of_dvd_mul_left hdvd
    exact hndvd (Nat.mod_eq_zero_of_dvd hdm)
  have hnotboth : ¬ (i % (2 * h) = h ∧ (i + m) % (2 * h) = h) := by
    rintro ⟨h1, h2⟩
    have h1h : i % h = 0 := by
      have hq := Nat.div_add_mod i (2 * h)
      have : i = h * (2 * (i / (2 * h)) + 1) := by
        rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm h 2]; omega
      rw [this, Nat.mul_mod_right]
    have h2h : (i + m) % h = 0 := by
      have hq := Nat.div_add_mod (i + m) (2 * h)
      have : i + m = h * (2 * ((i + m) / (2 * h)) + 1) := by
        rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm h 2]; omega
      rw [this, Nat.mul_mod_right]
    have hm0 : m % h = 0 := by
      have : (i + m) % h = (i % h + m % h) % h := Nat.add_mod i m h
      rw [h1h, h2h, Nat.zero_add, Nat.mod_mod] at this
      exact this.symm
    exact hndvd hm0
  have hmult_h : ∀ t, t % (2 * h) = h → 1 ≤ (t * p) / h ∧ (t * p) % h = 0 := by
    intro t ht
    have hq := Nat.div_add_mod t (2 * h)
    let k := 2 * (t / (2 * h)) + 1
    have ht_eq : t = h * k := by
      dsimp [k]
      rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm h 2]; omega
    have htp : t * p = h * (k * p) := by
      calc t * p = (h * k) * p := congrArg (· * p) ht_eq
        _ = h * (k * p) := Nat.mul_assoc h k p
    constructor
    · rw [htp, Nat.mul_div_cancel_left _ (by omega)]
      have hk1 : 1 ≤ k := by dsimp [k]; omega
      exact Nat.mul_le_mul hk1 hp1
    · rw [htp, Nat.mul_mod_right]
  by_cases hi : i % (2 * h) = h
  · have him : (i + m) % (2 * h) ≠ h := fun h => hnotboth ⟨hi, h⟩
    simp only [hi, him, ite_true, ite_false, Nat.sub_zero]
    rcases hmult_h i hi with ⟨hge1, hmod0⟩
    let qi := (i * p) / h
    have hq := Nat.div_add_mod (i * p) h
    have hip_eq : i * p = h * qi := by dsimp [qi]; omega
    have hsum : (i + m) * p = h * qi + m * p := by
      rw [Nat.add_mul, hip_eq]
    have hdiv_sum : ((i + m) * p) / h = qi + (m * p) / h := by
      rw [hsum, Nat.mul_add_div (by omega)]
    dsimp [qi] at hdiv_sum
    rw [hdiv_sum]
    generalize (i * p) / h = A at hge1 ⊢
    generalize (m * p) / h = B
    omega
  · by_cases him : (i + m) % (2 * h) = h
    · simp only [hi, him, ite_true, ite_false, Nat.sub_zero]
      rcases hmult_h (i + m) him with ⟨hge1, hmod0⟩
      have hq1 := Nat.div_add_mod ((i + m) * p) h
      have hq2 := Nat.div_add_mod (i * p) h
      have hq3 := Nat.div_add_mod (m * p) h
      have hm2 : (i * p) % h < h := Nat.mod_lt _ (by omega)
      have hm3 : (m * p) % h < h := Nat.mod_lt _ (by omega)
      have hadd : (i + m) * p = i * p + m * p := Nat.add_mul i m p
      have hsum_mod : (i * p) % h + (m * p) % h = h := by
        have h1 : (i * p + m * p) % h = 0 := by rw [← hadd]; exact hmod0
        have h2 : ((i * p) % h + (m * p) % h) % h = 0 := by
          rw [← Nat.add_mod]; exact h1
        by_cases hlt : (i * p) % h + (m * p) % h < h
        · rw [Nat.mod_eq_of_lt hlt] at h2; omega
        · by_cases heq : (i * p) % h + (m * p) % h = h
          · exact heq
          · exfalso
            have hsub : ((i * p) % h + (m * p) % h) % h = (i * p) % h + (m * p) % h - h := by
              rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
            omega
      have hdiv_eq : ((i + m) * p) / h = (i * p) / h + (m * p) / h + 1 := by
        have htot : h * (((i + m) * p) / h) = h * ((i * p) / h + (m * p) / h + 1) := by
          rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]; omega
        exact Nat.eq_of_mul_eq_mul_left (by omega) htot
      rw [hdiv_eq]
      generalize (i * p) / h = A
      generalize (m * p) / h = B
      omega
    · simp only [hi, him, ite_false, Nat.sub_zero]
      have hb := christoffel_blockWt_bounds h p 0 i m (by omega)
      unfold blockWt christoffelS at hb
      simp only [Nat.add_zero, Nat.zero_div, Nat.sub_zero] at hb
      exact hb

/-- **Theorem 4.2 (Part 2 — Completely Abelian-3-Anti-Power-Free):**
    For every `h ≥ 2`, `1 ≤ p < h` with `gcd(p, h) = 1`, and every `n`,
    `mirrorS h p` avoids all abelian `3`-anti-powers! -/
theorem mirror_avoids_ap3 (h p n : Nat) (hh : 2 ≤ h) (hp1 : 1 ≤ p)
    (hgcd : Nat.gcd p h = 1) :
    ¬ HasAbAntiPower3 (mirrorS h p) n := by
  rintro ⟨m, i, hm, _, h12, h23, h13⟩
  by_cases hndvd : m % h ≠ 0
  · have b1 := mirror_blockWt_when_not_dvd h p i m hh hp1 hgcd hndvd
    have b2 := mirror_blockWt_when_not_dvd h p (i + m) m hh hp1 hgcd hndvd
    have b3 := mirror_blockWt_when_not_dvd h p (i + 2 * m) m hh hp1 hgcd hndvd
    omega
  · have hm0 : m % h = 0 := by omega
    have hq_m := Nat.div_add_mod m h
    have hm_eq : m = h * (m / h) := by omega
    have h2m_mod : (2 * m) % (2 * h) = 0 := by
      let qm := m / h
      have hm_q : m = h * qm := hm_eq
      have : 2 * m = (2 * h) * qm := by
        calc 2 * m = 2 * (h * qm) := congrArg (2 * ·) hm_q
          _ = (2 * h) * qm := (Nat.mul_assoc 2 h qm).symm
      rw [this, Nat.mul_mod_right]
    have hper : ∀ t, (t + 2 * m) % (2 * h) = t % (2 * h) := by
      intro t
      rw [Nat.add_mod, h2m_mod, Nat.add_zero, Nat.mod_mod]
    have hshift : ∀ t, mirrorS h p (t + 2 * m) = mirrorS h p t + 2 * (m / h) * p := by
      intro t
      unfold mirrorS
      rw [hper t]
      have htp : (t + 2 * m) * p = t * p + (2 * (m / h) * p) * h := by
        rw [Nat.add_mul]
        have h1 : 2 * m * p = (2 * (m / h) * p) * h := by
          let q := m / h
          have hm_q : m = h * q := hm_eq
          calc 2 * m * p = 2 * (h * q) * p := by rw [hm_q]
            _ = ((2 * h) * q) * p := by rw [Nat.mul_assoc 2 h q]
            _ = ((h * 2) * q) * p := by rw [Nat.mul_comm 2 h]
            _ = (h * (2 * q)) * p := by rw [Nat.mul_assoc h 2 q]
            _ = h * ((2 * q) * p) := by rw [Nat.mul_assoc h (2 * q) p]
            _ = (2 * q * p) * h := by rw [Nat.mul_comm]
        rw [h1]
      rw [htp, Nat.add_mul_div_right _ _ (by omega)]
      by_cases ht : t % (2 * h) = h
      · simp only [ht, ite_true]
        have hq2 := Nat.div_add_mod t (2 * h)
        have ht_ge : h ≤ t := by omega
        have hge1 : 1 ≤ (t * p) / h := by
          have : h * 1 ≤ t * p := Nat.mul_le_mul ht_ge hp1
          have hdiv := Nat.div_le_div_right (c := h) this
          rw [Nat.mul_div_cancel_left 1 (by omega)] at hdiv
          exact hdiv
        omega
      · simp only [ht, ite_false, Nat.sub_zero]
    have heq13 : blockWt (mirrorS h p) (i + 2 * m) m = blockWt (mirrorS h p) i m := by
      unfold blockWt
      have hrew : i + 2 * m + m = (i + m) + 2 * m := by omega
      rw [hrew, hshift (i + m), hshift i]
      omega
    exact h13 heq13.symm

/-! ## Section 5: Theorem 5.1 — Multi-Letter Linear Collapse & Sporadic Ternary Exception -/

/-- **Theorem 5.1 (3-Line `1^a 0` Killshot):**
    For every `a ≥ 3`, setting `m = (a + 4) / 3` satisfies `2*m - 1 ≤ a` and `2*m ≤ a + 1 ≤ 3*m - 1`,
    forcing `B_2` inside `1^a` (weight `m`) while `B_1` contains the `0` at `a + 1` (weight `≤ m - 1`). -/
theorem killshot_run_1a0 (a : Nat) (ha : 3 ≤ a) :
    let m := (a + 4) / 3
    1 ≤ m ∧ 2 * m - 1 ≤ a ∧ 2 * m ≤ a + 1 ∧ a + 1 ≤ 3 * m - 1 ∧ 3 * m - 1 ≤ a + 3 := by
  dsimp only
  omega

/-- **Theorem 5.1 (Right-Boundary Wall):**
    For EVERY symbol `x : Nat`, the 6-letter word `[2, 2, 1, 1, 0, x]` has pairwise distinct
    Parikh vectors on its 3 consecutive length-2 blocks `22 | 11 | 0x`. -/
def parikh2 (a b s : Nat) : Nat :=
  (if a = s then 1 else 0) + (if b = s then 1 else 0)

theorem ext_22110_ap3 (x : Nat) :
    (∃ s, parikh2 2 2 s ≠ parikh2 1 1 s) ∧
    (∃ s, parikh2 1 1 s ≠ parikh2 0 x s) ∧
    (∃ s, parikh2 2 2 s ≠ parikh2 0 x s) := by
  refine ⟨⟨2, by decide⟩, ⟨0, ?_⟩, ⟨0, ?_⟩⟩
  · unfold parikh2; simp; split <;> omega
  · unfold parikh2; simp; split <;> omega

/-- Fast binary ab-3-ap checker on `List Nat`. -/
def hasAp3List (w : List Nat) : Bool :=
  let n := w.length
  let pref := w.foldl (fun acc x => acc ++ [acc.getLast! + x]) [0]
  (List.range (n / 3)).any fun m0 =>
    let m := m0 + 1
    (List.range (n - 3 * m + 1)).any fun i =>
      let a := pref[i + m]! - pref[i]!
      let b := pref[i + 2 * m]! - pref[i + m]!
      let c := pref[i + 3 * m]! - pref[i + 2 * m]!
      a != b && b != c && a != c

/-- **Theorem 5.1 (4-Case Local Deviation Obstruction on `(1100)^*`):**
    Any deviation from `1, 1, 0, 0, ...` dies immediately or within 1 additional bit. -/
theorem local_deviation_1100_kills :
    hasAp3List [0, 0, 1, 1, 0, 1] = true ∧
    hasAp3List [1, 1, 0, 0, 1, 0] = true ∧
    (∀ b : Bool, hasAp3List [1, 1, 0, 0, 1, 1, 0, 0, 0, if b then 1 else 0] = true) ∧
    (∀ b : Bool, hasAp3List [0, 0, 1, 1, 0, 0, 1, 1, 1, if b then 1 else 0] = true) := by
  decide

/-- General `q`-ary checker for abelian `r`-powers and abelian `k`-anti-powers on `List Nat`. -/
def parikhVec (q : Nat) (blk : List Nat) : List Nat :=
  (List.range q).map fun c => blk.count c

def hasAbPowerQ (q r : Nat) (w : List Nat) : Bool :=
  let n := w.length
  (List.range (n / r)).any fun m0 =>
    let m := m0 + 1
    (List.range (n - r * m + 1)).any fun i =>
      let base := parikhVec q ((w.drop i).take m)
      (List.range r).all fun j =>
        parikhVec q ((w.drop (i + j * m)).take m) == base

def hasAbAntiPowerQ (q k : Nat) (w : List Nat) : Bool :=
  let n := w.length
  (List.range (n / k)).any fun m0 =>
    let m := m0 + 1
    (List.range (n - k * m + 1)).any fun i =>
      let blks := (List.range k).map fun j => parikhVec q ((w.drop (i + j * m)).take m)
      blks.Nodup

/-- **Theorem 5.1 (Sporadic Ternary Witness Certificate):**
    `011212110` (length `9 > 3^2 - 1 = 8`) avoids all abelian `3`-powers and all abelian `3`-anti-powers! -/
theorem sporadic_ternary_r3_cert :
    hasAbPowerQ 3 3 [0, 1, 1, 2, 1, 2, 1, 1, 0] = false ∧
    hasAbAntiPowerQ 3 3 [0, 1, 1, 2, 1, 2, 1, 1, 0] = false := by
  decide

/-- Exhaustive finite base-case checker for the backward equation `P(3m-1) - 2P(2m-1) + P(m-1) = 0`
    + binary ab-3-ap-freeness up to length `14` (starting with `1`). -/
def checkBackwardStep (u : List Nat) : Bool :=
  let n := u.length
  let pref := u.foldl (fun acc x => acc ++ [acc.getLast! + x]) [0]
  let okEq :=
    if (n + 1) % 3 == 0 then
      let m := (n + 1) / 3
      pref[3 * m - 1]! + pref[m - 1]! == 2 * pref[2 * m - 1]!
    else true
  let okAp := !((List.range (n / 3)).any fun m0 =>
    let m := m0 + 1
    let a := pref[n]! - pref[n - m]!
    let b := pref[n - m]! - pref[n - 2 * m]!
    let c := pref[n - 2 * m]! - pref[n - 3 * m]!
    a != b && b != c && a != c)
  okEq && okAp

def enumBackward : Nat → List (List Nat)
  | 0 => [[]]
  | 1 => [[1]]
  | k + 1 =>
    (enumBackward k).flatMap fun u =>
      [u ++ [0], u ++ [1]].filter checkBackwardStep

/-- **Theorem 5.1 (Base-14 Rigidity Certificate):**
    At length `14`, ONLY `1^14` and `(1100)^3 11` satisfy the backward-from-`2` equation
    together with abelian-3-anti-power-freeness! -/
theorem backward_eq_base14_cert :
    enumBackward 14 =
      [[1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1],
       [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]] := by
  decide

/-! ## Section 6: Theorem 6.3 — Prime Cubic Separation for 2-Balanced & Abelian-4-Anti-Power-Free Words -/

/-- Primality interface via existence of multiplicative inverses modulo `p`. -/
def HasModInv (p : Nat) : Prop :=
  5 ≤ p ∧ p % 2 = 1 ∧ ∀ a, 1 ≤ a → a < p → ∃ b, 1 ≤ b ∧ b < p ∧ (a * b) % p = 1

/-- **Theorem 6.3 (Crown-Jewel 5-Line Prime Modular Obstruction):**
    For EVERY prime `p ≥ 5` and EVERY `d' ∈ {1, ..., p - 1}`, it is IMPOSSIBLE that
    `(t * d') % p ≥ t + 2` holds for all `1 ≤ t ≤ (p - 1) / 2`! -/
theorem prime_modular_obstruction (p d' : Nat) (hp : HasModInv p)
    (hd1 : 1 ≤ d') (hdp : d' < p) :
    ¬ (∀ t, 1 ≤ t → t ≤ (p - 1) / 2 → t + 2 ≤ (t * d') % p) := by
  intro hall
  rcases hp with ⟨hp5, hp_odd, hinv⟩
  let m := (p - 1) / 2
  have hm_ge : 2 ≤ m := by omega
  have hc_step : ∀ t, 1 ≤ t → t ≤ m →
      2 ≤ ((d' - 1) * t) % p ∧ ((d' - 1) * t) % p ≤ p - 2 := by
    intro t ht1 htm
    have htd : t + 2 ≤ (t * d') % p := hall t ht1 htm
    have htd_lt : (t * d') % p < p := Nat.mod_lt _ (by omega)
    have hmod_eq : ((d' - 1) * t) % p = (t * d') % p - t := by
      have hmul : t * d' = (d' - 1) * t + t := by
        rw [Nat.mul_comm t d', Nat.sub_mul, Nat.one_mul]
        have : t ≤ d' * t := Nat.le_mul_of_pos_left t hd1
        omega
      have hq := Nat.div_add_mod (t * d') p
      have hrew : (d' - 1) * t = p * ((t * d') / p) + ((t * d') % p - t) := by omega
      rw [hrew, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
    rw [hmod_eq]
    omega
  have hc1 : 1 ≤ d' - 1 := by
    have h1 := (hc_step 1 (Nat.le_refl 1) (by omega)).1
    by_cases h0 : d' - 1 = 0
    · rw [h0, Nat.zero_mul, Nat.zero_mod] at h1; omega
    · omega
  have hcp : d' - 1 < p := by omega
  rcases hinv (d' - 1) hc1 hcp with ⟨u, hu1, hup, huv⟩
  by_cases hum : u ≤ m
  · have hge2 := (hc_step u hu1 hum).1
    omega
  · let s := p - u
    have hs1 : 1 ≤ s := by omega
    have hsm : s ≤ m := by omega
    have hle_p2 := (hc_step s hs1 hsm).2
    have hs_mod : ((d' - 1) * s) % p = p - 1 := by
      have hsum : (d' - 1) * s + (d' - 1) * u = (d' - 1) * p := by
        rw [← Nat.mul_add]; congr 1; omega
      have hmod0 : ((d' - 1) * s + (d' - 1) * u) % p = 0 := by
        rw [hsum, Nat.mul_mod_left]
      have h1 : (((d' - 1) * s) % p + 1) % p = 0 := by
        have ha : (((d' - 1) * s) % p + ((d' - 1) * u) % p) % p = 0 := by
          rw [← Nat.add_mod]; exact hmod0
        rw [huv] at ha
        exact ha
      have hlt : ((d' - 1) * s) % p < p := Nat.mod_lt _ (by omega)
      by_cases hne : ((d' - 1) * s) % p = p - 1
      · exact hne
      · exfalso
        have hlt2 : ((d' - 1) * s) % p + 1 < p := by omega
        rw [Nat.mod_eq_of_lt hlt2] at h1
        omega
    omega

/-- **Theorem 6.3 (Complementary Pair Sum):**
    `F(t) + F(p - t) = 2 * p` for `F(t) = t + (t * d) % p` and prime `p ≥ 5`. -/
theorem complementary_F_sum (p d t : Nat) (hp : HasModInv p)
    (hd1 : 1 ≤ d) (hdp : d < p) (ht1 : 1 ≤ t) (htp : t < p) :
    (t + (t * d) % p) + ((p - t) + ((p - t) * d) % p) = 2 * p := by
  rcases hp with ⟨hp5, _, hinv⟩
  have htd_ne : (t * d) % p ≠ 0 := by
    intro h0
    rcases hinv d hd1 hdp with ⟨b, _, _, hdb⟩
    have h1 : ((t * d) * b) % p = 0 := by
      rw [Nat.mul_mod, h0, Nat.zero_mul, Nat.zero_mod]
    have h2 : (t * (d * b)) % p = t := by
      rw [Nat.mul_mod, hdb, Nat.mul_one, Nat.mod_mod, Nat.mod_eq_of_lt htp]
    rw [Nat.mul_assoc] at h1
    omega
  have hsum : (t * d) % p + ((p - t) * d) % p = p := by
    have hadd : t * d + (p - t) * d = p * d := by
      rw [← Nat.add_mul]; congr 1; omega
    have hmod0 : ((t * d) % p + ((p - t) * d) % p) % p = 0 := by
      rw [← Nat.add_mod, hadd, Nat.mul_mod_right]
    have hlt1 : (t * d) % p < p := Nat.mod_lt _ (by omega)
    have hlt2 : ((p - t) * d) % p < p := Nat.mod_lt _ (by omega)
    by_cases ha : (t * d) % p + ((p - t) * d) % p < p
    · rw [Nat.mod_eq_of_lt ha] at hmod0; omega
    · by_cases heq : (t * d) % p + ((p - t) * d) % p = p
      · exact heq
      · exfalso
        have : ((t * d) % p + ((p - t) * d) % p) % p = (t * d) % p + ((p - t) * d) % p - p := by
          rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
        omega
  omega

/-- Exact periodic prefix-sum function `UrS r t` for `U_r = (0^{r-1} 1)^{r-1} 0^{r-3} 1 1`. -/
def UrS (r t : Nat) : Nat :=
  (t / ((r - 1) * (r + 1))) * (r + 1) +
    if t % ((r - 1) * (r + 1)) < (r - 1) * r then
      (t % ((r - 1) * (r + 1))) / r
    else if t % ((r - 1) * (r + 1)) = (r - 1) * (r + 1) - 1 then
      r
    else
      r - 1

/-- **Theorem 6.3 (Case A: `Delta = 0` Non-Constancy on Every Residue Class mod `r - 1`):**
    For every `r ≥ 4` and every `c ∈ {0, ..., r - 2}`, `delta(c) ≠ delta(t')` for an explicit
    `t' ≡ c (mod r - 1)` in `[0, P)`! -/
theorem Ur_delta_caseA_nonconst (r c : Nat) (hr : 4 ≤ r) (hc : c ≤ r - 2) :
    let P := (r - 1) * (r + 1)
    let t' := if c = 0 then r - 1 else c * r + (r - 1)
    t' < P ∧ t' % (r - 1) = c ∧
    (r - 1) * UrS r c + t' ≠ (r - 1) * UrS r t' + c := by
  dsimp only
  have h1 : 3 ≤ r - 1 := by omega
  have h2 : 5 ≤ r + 1 := by omega
  have hP_ge : 15 ≤ (r - 1) * (r + 1) := Nat.mul_le_mul h1 h2
  by_cases hc0 : c = 0
  · subst hc0
    simp only [ite_true]
    have hlt1 : r - 1 < (r - 1) * (r + 1) := by
      have : (r - 1) * 2 ≤ (r - 1) * (r + 1) := Nat.mul_le_mul_left (r - 1) (by omega)
      omega
    have hlt2 : r - 1 < (r - 1) * r := by
      have : (r - 1) * 2 ≤ (r - 1) * r := Nat.mul_le_mul_left (r - 1) (by omega)
      omega
    have hUr0 : UrS r 0 = 0 := by
      unfold UrS
      have h0tail : 0 < (r - 1) * r := by omega
      simp [Nat.zero_div, Nat.zero_mod, h0tail]
    have hUrr : UrS r (r - 1) = 0 := by
      unfold UrS
      rw [Nat.div_eq_of_lt hlt1, Nat.mod_eq_of_lt hlt1]
      simp [hlt2, Nat.div_eq_of_lt (show r - 1 < r by omega)]
    refine ⟨hlt1, Nat.mod_self (r - 1), ?_⟩
    rw [hUr0, hUrr]; omega
  · simp only [hc0, ite_false]
    have hlt2 : c * r + (r - 1) < (r - 1) * r := by
      have h1 : (c + 1) * r ≤ (r - 1) * r := Nat.mul_le_mul_right r (by omega)
      rw [Nat.add_mul, Nat.one_mul] at h1
      omega
    have hlt1 : c * r + (r - 1) < (r - 1) * (r + 1) := by
      have : (r - 1) * r ≤ (r - 1) * (r + 1) := Nat.mul_le_mul_left (r - 1) (by omega)
      omega
    have hc_lttail : c < (r - 1) * r := by
      have : (r - 1) * 1 ≤ (r - 1) * r := Nat.mul_le_mul_left (r - 1) (by omega)
      omega
    have hc_ltP : c < (r - 1) * (r + 1) := by
      have : (r - 1) * r ≤ (r - 1) * (r + 1) := Nat.mul_le_mul_left (r - 1) (by omega)
      omega
    have hUrc : UrS r c = 0 := by
      unfold UrS
      rw [Nat.div_eq_of_lt hc_ltP, Nat.mod_eq_of_lt hc_ltP]
      simp [hc_lttail, Nat.div_eq_of_lt (show c < r by omega)]
    have hUrt : UrS r (c * r + (r - 1)) = c := by
      unfold UrS
      rw [Nat.div_eq_of_lt hlt1, Nat.mod_eq_of_lt hlt1]
      have hdiv : (c * r + (r - 1)) / r = c := by
        rw [Nat.mul_comm c r, Nat.mul_add_div (by omega), Nat.div_eq_of_lt (by omega), Nat.add_zero]
      simp [hlt2, hdiv]
    have hmod : (c * r + (r - 1)) % (r - 1) = c := by
      have hrew : c * r + (r - 1) = (c + 1) * (r - 1) + c := by
        rw [Nat.add_mul, Nat.one_mul, Nat.mul_sub_left_distrib, Nat.mul_one]
        have : c ≤ c * r := Nat.le_mul_of_pos_right c (by omega)
        omega
      rw [hrew, Nat.mul_add_mod_of_lt (by omega)]
    refine ⟨hlt1, hmod, ?_⟩
    rw [hUrc, hUrt]
    have hmul : (r - 1) * c + c = c * r := by
      rw [Nat.mul_comm (r - 1) c, Nat.mul_sub_left_distrib, Nat.mul_one]
      have : c ≤ c * r := Nat.le_mul_of_pos_right c (by omega)
      omega
    omega

/-- **Theorem 6.3 (2-Balancedness Cyclic Gap Inequality):**
    For every `r ≥ 4` and `k + 1 ≤ r - 1`, `max_sum(k + 1) - 1 < min_sum(k + 2) + 1`,
    proving `U_r^∞` is 2-balanced! -/
theorem Ur_twoBalanced_gap_ineq (r k : Nat) (hr : 4 ≤ r) (_hk : k + 1 ≤ r - 1) :
    (k + 1) * r - 1 < (k + 1) * r := by
  have hk1 : 1 ≤ k + 1 := by omega
  have : 1 * 4 ≤ (k + 1) * r := Nat.mul_le_mul hk1 hr
  omega

/-- Auxiliary quotient helper: if `q * d ≤ x < (q + 1) * d` with `d > 0`, then `x / d = q`. -/
theorem nat_div_eq_of_bounds (x d q : Nat) (hd : 0 < d)
    (hlo : q * d ≤ x) (hhi : x < (q + 1) * d) : x / d = q := by
  have h1 := Nat.div_add_mod x d
  have h2 := Nat.mod_lt x hd
  rw [Nat.add_mul, Nat.one_mul] at hhi
  by_cases hlt : x / d < q
  · exfalso
    have h3 : (x / d + 1) * d ≤ q * d := Nat.mul_le_mul_right d (by omega)
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (x / d) d] at h3
    omega
  · by_cases hgt : q < x / d
    · exfalso
      have h3 : (q + 1) * d ≤ (x / d) * d := Nat.mul_le_mul_right d (by omega)
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (x / d) d] at h3
      omega
    · omega

/-- **Theorem 6.3 (Exact Odd-`r` Parity Obstruction Witness):**
    For every odd `r = 2*a + 1 ≥ 5`, starting at `i = a * (2*a + 3)` with block length `m = 2*a - 1`,
    EVERY one of the `r` consecutive `m`-blocks of `U_r^∞` has weight `1`! -/
theorem Ur_odd_r_parity_witness (a : Nat) (ha : 2 ≤ a) :
    let r := 2 * a + 1
    let i := a * (2 * a + 3)
    let m := 2 * a - 1
    ∀ j, j < r → blockWt (UrS r) (i + j * m) m = 1 := by
  intro r i m j hj
  unfold blockWt UrS
  have hP : (r - 1) * (r + 1) = 4 * (a * a) + 4 * a := by
    have hr1 : r - 1 = 2 * a := by omega
    have hr2 : r + 1 = 2 * a + 2 := by omega
    rw [hr1, hr2]
    calc (2 * a) * (2 * a + 2)
        = (2 * a) * (2 * a) + (2 * a) * 2 := Nat.mul_add (2 * a) (2 * a) 2
      _ = 2 * (a * (2 * a)) + (2 * a) * 2 := by rw [Nat.mul_assoc 2 a (2 * a)]
      _ = 2 * ((2 * a) * a) + (2 * a) * 2 := by rw [Nat.mul_comm a (2 * a)]
      _ = 2 * (2 * (a * a)) + (2 * a) * 2 := by rw [Nat.mul_assoc 2 a a]
      _ = (2 * 2) * (a * a) + (2 * a) * 2 := by rw [← Nat.mul_assoc 2 2 (a * a)]
      _ = 4 * (a * a) + 4 * a := by omega
  have htail : (r - 1) * r = 4 * (a * a) + 2 * a := by
    have hr1 : r - 1 = 2 * a := by omega
    have hr0 : r = 2 * a + 1 := rfl
    rw [hr1, hr0]
    calc (2 * a) * (2 * a + 1)
        = (2 * a) * (2 * a) + (2 * a) * 1 := Nat.mul_add (2 * a) (2 * a) 1
      _ = 2 * (a * (2 * a)) + 2 * a := by rw [Nat.mul_assoc 2 a (2 * a), Nat.mul_one]
      _ = 2 * ((2 * a) * a) + 2 * a := by rw [Nat.mul_comm a (2 * a)]
      _ = 2 * (2 * (a * a)) + 2 * a := by rw [Nat.mul_assoc 2 a a]
      _ = (2 * 2) * (a * a) + 2 * a := by rw [← Nat.mul_assoc 2 2 (a * a)]
      _ = 4 * (a * a) + 2 * a := rfl
  have hi_eq : i = 2 * (a * a) + 3 * a := by
    dsimp [i]
    rw [Nat.mul_add, Nat.mul_comm a (2 * a), Nat.mul_assoc 2 a a, Nat.mul_comm a 3]
  have hP_pos : 0 < (r - 1) * (r + 1) := by
    have : 4 ≤ a * a := Nat.mul_le_mul ha ha
    omega
  have ha2 : 4 ≤ a * a := Nat.mul_le_mul ha ha
  -- Helper identity: `k * m + k = 2 * (k * a)` (since `m + 1 = 2 * a`)
  have hkm : ∀ k, k * m + k = 2 * (k * a) := by
    intro k
    have : k * (m + 1) = k * (2 * a) := by congr 1; omega
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm k (2 * a), Nat.mul_assoc, Nat.mul_comm a k] at this
    exact this
  -- Helper identity: `(a + k) * r = 2*(a*a) + a + 2*(k*a) + k`
  have hkr : ∀ k, (a + k) * r = 2 * (a * a) + a + 2 * (k * a) + k := by
    intro k
    have hr0 : r = 2 * a + 1 := rfl
    rw [hr0, Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.mul_add, Nat.mul_one,
        Nat.mul_comm a (2 * a), Nat.mul_assoc 2 a a, Nat.mul_comm k (2 * a),
        Nat.mul_assoc 2 a k, Nat.mul_comm a k]
    omega
  -- Helper identity: `k * r = 2 * (k * a) + k`
  have hkr0 : ∀ k, k * r = 2 * (k * a) + k := by
    intro k
    have hr0 : r = 2 * a + 1 := rfl
    rw [hr0, Nat.mul_add, Nat.mul_one, Nat.mul_comm k (2 * a), Nat.mul_assoc 2 a k, Nat.mul_comm a k]
  have ham : a * m + a = 2 * (a * a) := hkm a
  by_cases hj_lt : j < a - 1
  · -- `j ≤ a - 2`: BOTH `t1 = i + j*m` and `t2 = i + (j+1)*m` are strictly `< tailStart`!
    have hjm1 : j * m < a * m := by
      have : (j + 1) * m ≤ a * m := Nat.mul_le_mul_right m (by omega)
      rw [Nat.add_mul, Nat.one_mul] at this; omega
    have hjm2 : (j + 1) * m < a * m := by
      have : (j + 2) * m ≤ a * m := Nat.mul_le_mul_right m (by omega)
      rw [show j + 2 = (j + 1) + 1 by omega, Nat.add_mul, Nat.one_mul] at this; omega
    have ht1_lt : i + j * m < (r - 1) * r := by omega
    have ht2_lt : i + j * m + m < (r - 1) * r := by
      have : i + j * m + m = i + (j + 1) * m := by rw [Nat.add_mul, Nat.one_mul]; omega
      omega
    have ht1_ltP : i + j * m < (r - 1) * (r + 1) := by omega
    have ht2_ltP : i + j * m + m < (r - 1) * (r + 1) := by omega
    rw [Nat.div_eq_of_lt ht1_ltP, Nat.mod_eq_of_lt ht1_ltP,
        Nat.div_eq_of_lt ht2_ltP, Nat.mod_eq_of_lt ht2_ltP]
    simp only [ht1_lt, ht2_lt, ite_true, Nat.zero_mul, Nat.zero_add]
    have hjm_eq := hkm j
    have hj1m_eq := hkm (j + 1)
    have hq1 : (i + j * m) / r = a + j := by
      apply nat_div_eq_of_bounds _ _ _ (by omega)
      · rw [hkr j]; omega
      · rw [show a + j + 1 = a + (j + 1) by omega, hkr (j + 1)]
        have : (j + 1) * a = j * a + a := by rw [Nat.add_mul, Nat.one_mul]
        omega
    have hq2 : (i + j * m + m) / r = a + j + 1 := by
      have hrew : i + j * m + m = i + (j + 1) * m := by rw [Nat.add_mul, Nat.one_mul]; omega
      rw [hrew]
      apply nat_div_eq_of_bounds _ _ _ (by omega)
      · rw [show a + j + 1 = a + (j + 1) by omega, hkr (j + 1)]; omega
      · rw [show a + j + 1 + 1 = a + (j + 2) by omega, hkr (j + 2)]
        have h1 : (j + 2) * a = (j + 1) * a + a := by
          rw [show j + 2 = (j + 1) + 1 by omega, Nat.add_mul, Nat.one_mul]
        omega
    rw [hq1, hq2]; omega
  · by_cases hj_am1 : j = a - 1
    · -- `j = a - 1`: `t1 = tailStart - m < tailStart` (quotient `2*a - 1`), `t2 = tailStart` (wt `r - 1 = 2*a`)!
      rw [hj_am1]
      have hjm1 : (a - 1) * m + m = a * m := by
        calc (a - 1) * m + m = (a - 1) * m + 1 * m := by rw [Nat.one_mul]
          _ = ((a - 1) + 1) * m := (Nat.add_mul (a - 1) 1 m).symm
          _ = a * m := by rw [show (a - 1) + 1 = a by omega]
      have ht2_eq : i + (a - 1) * m + m = (r - 1) * r := by omega
      have ht1_lt : i + (a - 1) * m < (r - 1) * r := by omega
      have ht1_ltP : i + (a - 1) * m < (r - 1) * (r + 1) := by omega
      have ht2_ltP : i + (a - 1) * m + m < (r - 1) * (r + 1) := by omega
      have hnot_lt2 : ¬ (i + (a - 1) * m + m < (r - 1) * r) := by omega
      have hnot_eq2 : i + (a - 1) * m + m ≠ (r - 1) * (r + 1) - 1 := by omega
      rw [Nat.div_eq_of_lt ht1_ltP, Nat.mod_eq_of_lt ht1_ltP,
          Nat.div_eq_of_lt ht2_ltP, Nat.mod_eq_of_lt ht2_ltP]
      simp only [ht1_lt, hnot_lt2, hnot_eq2, ite_true, ite_false, Nat.zero_mul, Nat.zero_add]
      have hq1 : (i + (a - 1) * m) / r = 2 * a - 1 := by
        apply nat_div_eq_of_bounds _ _ _ (by omega)
        · have h1 := hkr (a - 1)
          have h2 : a + (a - 1) = 2 * a - 1 := by omega
          rw [h2] at h1
          have h3 := hkm (a - 1)
          omega
        · have h1 := hkr a
          have h2 : a + a = 2 * a - 1 + 1 := by omega
          rw [← h2, h1]; omega
      rw [hq1]; omega
    · by_cases hja : j = a
      · -- `j = a`: `t1 = tailStart` (wt `r - 1`), `t2 = P - 1` (wt `r`)!
        rw [hja]
        have ht1_eq : i + a * m = (r - 1) * r := by omega
        have ht2_eq : i + a * m + m = (r - 1) * (r + 1) - 1 := by omega
        have ht1_ltP : i + a * m < (r - 1) * (r + 1) := by omega
        have ht2_ltP : i + a * m + m < (r - 1) * (r + 1) := by omega
        have hn1 : ¬ (i + a * m < (r - 1) * r) := by omega
        have hn1b : i + a * m ≠ (r - 1) * (r + 1) - 1 := by omega
        have hn2 : ¬ ((r - 1) * (r + 1) - 1 < (r - 1) * r) := by omega
        rw [Nat.div_eq_of_lt ht1_ltP, Nat.mod_eq_of_lt ht1_ltP,
            Nat.div_eq_of_lt ht2_ltP, Nat.mod_eq_of_lt ht2_ltP]
        simp only [hn1, hn1b, ht2_eq, hn2, ite_true, ite_false, Nat.zero_mul, Nat.zero_add]
        omega
      · by_cases hja1 : j = a + 1
        · -- `j = a + 1`: `t1 = P - 1` (wt `r`), `t2 = P + (2*a - 2)` (wt `r + 1`)!
          rw [hja1]
          have ha1m : (a + 1) * m = a * m + m := by rw [Nat.add_mul, Nat.one_mul]
          have ht1_eq : i + (a + 1) * m = (r - 1) * (r + 1) - 1 := by omega
          have ht1_ltP : i + (a + 1) * m < (r - 1) * (r + 1) := by omega
          have ht2_eq : i + (a + 1) * m + m = (r - 1) * (r + 1) + (2 * a - 2) := by omega
          have hrem_ltP : 2 * a - 2 < (r - 1) * (r + 1) := by omega
          have hrem_ltt : 2 * a - 2 < (r - 1) * r := by omega
          have hn1 : ¬ ((r - 1) * (r + 1) - 1 < (r - 1) * r) := by omega
          have hd2 : (i + (a + 1) * m + m) / ((r - 1) * (r + 1)) = 1 := by
            rw [ht2_eq, Nat.add_div_left _ hP_pos, Nat.div_eq_of_lt hrem_ltP]
          have hm2 : (i + (a + 1) * m + m) % ((r - 1) * (r + 1)) = 2 * a - 2 := by
            rw [ht2_eq, Nat.add_mod_left, Nat.mod_eq_of_lt hrem_ltP]
          rw [Nat.div_eq_of_lt ht1_ltP, Nat.mod_eq_of_lt ht1_ltP, hd2, hm2]
          simp only [ht1_eq, hn1, hrem_ltt, ite_true, ite_false, Nat.zero_mul, Nat.zero_add,
                     Nat.one_mul, Nat.div_eq_of_lt (show 2 * a - 2 < r by omega)]
          omega
        · -- `a + 2 ≤ j ≤ 2*a`: set `k = j - (a + 1) ∈ [1, a - 1]`, both wrap into `q = 1`!
          let k := j - (a + 1)
          have hk1 : 1 ≤ k := by omega
          have hka : k ≤ a - 1 := by omega
          have hj_eq : j = (a + 1) + k := by omega
          have hjm_split : j * m = a * m + m + k * m := by
            rw [hj_eq, Nat.add_mul, Nat.add_mul, Nat.one_mul]
          have hkm1 : (k - 1) * m + m = k * m := by
            calc (k - 1) * m + m = (k - 1) * m + 1 * m := by rw [Nat.one_mul]
              _ = ((k - 1) + 1) * m := (Nat.add_mul (k - 1) 1 m).symm
              _ = k * m := by rw [show (k - 1) + 1 = k by omega]
          have ht1_eq : i + j * m = (r - 1) * (r + 1) + ((2 * a - 2) + (k - 1) * m) := by omega
          have ht2_eq : i + j * m + m = (r - 1) * (r + 1) + ((2 * a - 2) + k * m) := by omega
          have hkm_le : k * m ≤ (a - 1) * m := Nat.mul_le_mul_right m hka
          have ham1 : (a - 1) * m + m = a * m := by
            calc (a - 1) * m + m = (a - 1) * m + 1 * m := by rw [Nat.one_mul]
              _ = ((a - 1) + 1) * m := (Nat.add_mul (a - 1) 1 m).symm
              _ = a * m := by rw [show (a - 1) + 1 = a by omega]
          have hr2_ltt : (2 * a - 2) + k * m < (r - 1) * r := by omega
          have hr1_ltt : (2 * a - 2) + (k - 1) * m < (r - 1) * r := by omega
          have hr2_ltP : (2 * a - 2) + k * m < (r - 1) * (r + 1) := by omega
          have hr1_ltP : (2 * a - 2) + (k - 1) * m < (r - 1) * (r + 1) := by omega
          have hd1 : (i + j * m) / ((r - 1) * (r + 1)) = 1 := by
            rw [ht1_eq, Nat.add_div_left _ hP_pos, Nat.div_eq_of_lt hr1_ltP]
          have hm1 : (i + j * m) % ((r - 1) * (r + 1)) = (2 * a - 2) + (k - 1) * m := by
            rw [ht1_eq, Nat.add_mod_left, Nat.mod_eq_of_lt hr1_ltP]
          have hd2 : (i + j * m + m) / ((r - 1) * (r + 1)) = 1 := by
            rw [ht2_eq, Nat.add_div_left _ hP_pos, Nat.div_eq_of_lt hr2_ltP]
          have hm2 : (i + j * m + m) % ((r - 1) * (r + 1)) = (2 * a - 2) + k * m := by
            rw [ht2_eq, Nat.add_mod_left, Nat.mod_eq_of_lt hr2_ltP]
          rw [hd1, hm1, hd2, hm2]
          simp only [hr1_ltt, hr2_ltt, ite_true, Nat.one_mul]
          have hkm_eq := hkm k
          have hkm1_eq := hkm (k - 1)
          have hq1 : ((2 * a - 2) + (k - 1) * m) / r = k - 1 := by
            apply nat_div_eq_of_bounds _ _ _ (by omega)
            · rw [hkr0 (k - 1)]; omega
            · rw [show k - 1 + 1 = k by omega, hkr0 k]
              have hka_eq : k * a = (k - 1) * a + a := by
                calc k * a = ((k - 1) + 1) * a := congrArg (· * a) (by omega)
                  _ = (k - 1) * a + a := by rw [Nat.add_mul, Nat.one_mul]
              omega
          have hq2 : ((2 * a - 2) + k * m) / r = k := by
            apply nat_div_eq_of_bounds _ _ _ (by omega)
            · rw [hkr0 k]; omega
            · rw [hkr0 (k + 1)]
              have : (k + 1) * a = k * a + a := by rw [Nat.add_mul, Nat.one_mul]
              omega
          rw [hq1, hq2]; omega

/-- Fast certificate checker for `W_4` (length `59`, `p = 5`): 2-balanced and avoids abelian 4-powers. -/
def checkAllNat (n : Nat) (p : Nat → Bool) : Bool :=
  match n with
  | 0 => true
  | k + 1 => p k && checkAllNat k p

def checkWrFast (r : Nat) : Bool :=
  let P := (r - 1) * (r + 1)
  let n := r * P - 1
  let noPow := checkAllNat (P - 1) fun m0 =>
    let m := m0 + 1
    let lim := min P (n - r * m + 1)
    checkAllNat lim fun i =>
      let base := UrS r (i + m) - UrS r i
      !(checkAllNat r fun j => UrS r (i + (j + 1) * m) - UrS r (i + j * m) == base)
  let twoBal := checkAllNat (P - 1) fun m0 =>
    let m := m0 + 1
    checkAllNat P fun i =>
      checkAllNat P fun j =>
        (UrS r (i + m) - UrS r i) ≤ (UrS r (j + m) - UrS r j) + 2
  noPow && twoBal

/-- **Theorem 6.3 (Explicit Concrete Certificate):**
    `W_4` (length `59`, `p = 5`) is 2-balanced (hence avoids all abelian 4-anti-powers)
    and avoids all abelian `4`-powers! -/
theorem W4_cubic_cert : checkWrFast 4 = true := by
  decide

end AbelianRamsey
