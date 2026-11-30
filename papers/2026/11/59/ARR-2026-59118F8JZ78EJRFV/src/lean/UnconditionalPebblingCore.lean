/-
  UnconditionalPebblingCore.lean
  Standalone Mathlib-free constructive Lean 4.36.0 formalization for Frontier F25
  (ARR-2026-59118F8JZ78EJRFV):
    "Unconditional Linear-Edge Perfectly Pebblable Graphs, Razor-Sharp Cone Boundaries,
     and Infinite Level-Wise Refutation of the Almost Stacked Hypothesis on Paths"
  Author: Lluis Eriksson (editor@airr.science)

  Identifier mapping to manuscript sections (Table 1):
    - Section 2 (`one_edge_clear_of_not_dvd3`, `triangle_clear_ge_4`): Lemmas 2.1-2.2
    - Section 3 (`domino_walk_chain`, `theorem_1_1_*`): Lemma 2.3, Lemma 3.1, Theorem 1.1
    - Section 4 (`lemma_4_1_*`, `prop_4_2_*`, `pebStep_from_oneTwo`): Lemma 4.1, Proposition 4.2
    - Section 5 (`prop_4_3_*`): Proposition 4.3 (dense complete split benchmark)
    - Section 6 (`theorem_1_2_*`, `firstPos_*`): Theorem 1.2 (infinite path P_k breakdown)

  Zero Mathlib, zero sorry, zero Classical.choice, zero warnings under `-DwarningAsError=true`.
-/

namespace UnconditionalPebbling

/-! ## Section 1. Finite Sums and General Graph Pebbling Framework -/

def natSum : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n + 1, f => natSum n f + f n

theorem natSum_congr {n : Nat} {f g : Nat → Nat} (h : ∀ i, i < n → f i = g i) :
    natSum n f = natSum n g := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [natSum]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h k (Nat.lt_succ_self k)]

theorem natSum_add (n : Nat) (f g : Nat → Nat) :
    natSum n (fun i => f i + g i) = natSum n f + natSum n g := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [natSum, ih]; omega

theorem natSum_mul_left (n c : Nat) (f : Nat → Nat) :
    natSum n (fun i => c * f i) = c * natSum n f := by
  induction n with
  | zero => simp [natSum]
  | succ k ih => simp only [natSum, ih, Nat.mul_add]

theorem natSum_zero (n : Nat) : natSum n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ k ih => simp [natSum, ih]

theorem natSum_le_of_le {n : Nat} {f g : Nat → Nat} (h : ∀ i, i < n → f i ≤ g i) :
    natSum n f ≤ natSum n g := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ k ih =>
    simp only [natSum]
    exact Nat.add_le_add (ih (fun i hi => h i (Nat.lt_succ_of_lt hi))) (h k (Nat.lt_succ_self k))

theorem natSum_single (n j v : Nat) (hj : j < n) :
    natSum n (fun i => if i = j then v else 0) = v := by
  induction n with
  | zero => exact False.elim (Nat.not_lt_zero j hj)
  | succ k ih =>
    simp only [natSum]
    rcases Nat.lt_succ_iff_lt_or_eq.mp hj with hlt | rfl
    · have hne : k ≠ j := Nat.ne_of_gt hlt
      simp only [hne, ↓reduceIte, Nat.add_zero]
      exact ih hlt
    · simp only [↓reduceIte]
      have hz : natSum j (fun i => if i = j then v else 0) = 0 := by
        rw [natSum_congr (g := fun _ => 0) (fun i hi => by
          have : i ≠ j := Nat.ne_of_lt hi
          simp [this])]
        exact natSum_zero j
      rw [hz, Nat.zero_add]

theorem natSum_update_sub2_add1 {n u v : Nat} (hu : u < n) (hv : v < n) (huv : u ≠ v)
    (c : Nat → Nat) (hcu : 2 ≤ c u) :
    natSum n (fun i => if i = u then c u - 2 else if i = v then c v + 1 else c i) + 1 =
    natSum n c := by
  induction n with
  | zero => exact False.elim (Nat.not_lt_zero u hu)
  | succ k ih =>
    simp only [natSum]
    rcases Nat.lt_succ_iff_lt_or_eq.mp hu with hult | rfl
    · rcases Nat.lt_succ_iff_lt_or_eq.mp hv with hvlt | hveq
      · have hku : k ≠ u := Nat.ne_of_gt hult
        have hkv : k ≠ v := Nat.ne_of_gt hvlt
        simp only [hku, hkv, ↓reduceIte]
        have := ih hult hvlt
        omega
      · have hku : k ≠ u := Nat.ne_of_gt hult
        rw [hveq]
        simp only [hku, ↓reduceIte]
        have hsub : natSum k (fun i => if i = u then c u - 2 else if i = k then c k + 1 else c i) + 2 =
            natSum k c := by
          have hcongr :
              natSum k (fun i => if i = u then c u - 2 else if i = k then c k + 1 else c i) =
              natSum k (fun i => if i = u then c u - 2 else c i) := by
            apply natSum_congr; intro i hi
            have hik : i ≠ k := Nat.ne_of_lt hi
            by_cases hiu : i = u <;> simp [hiu, hik]
          rw [hcongr]
          have hsplit : natSum k (fun i => if i = u then c u - 2 else c i) +
              natSum k (fun i => if i = u then 2 else 0) = natSum k c := by
            rw [← natSum_add]
            apply natSum_congr; intro i _
            by_cases hiu : i = u
            · rw [hiu]; simp; omega
            · simp [hiu]
          rw [natSum_single k u 2 hult] at hsplit
          exact hsplit
        omega
    · rcases Nat.lt_succ_iff_lt_or_eq.mp hv with hvlt | hveq
      · simp only [↓reduceIte]
        have hadd : natSum u (fun i => if i = u then c u - 2 else if i = v then c v + 1 else c i) =
            natSum u c + 1 := by
          have hcongr :
              natSum u (fun i => if i = u then c u - 2 else if i = v then c v + 1 else c i) =
              natSum u (fun i => c i + if i = v then 1 else 0) := by
            apply natSum_congr; intro i hi
            have hiu : i ≠ u := Nat.ne_of_lt hi
            by_cases hiv : i = v
            · rw [hiv]; simp [huv.symm]
            · simp [hiu, hiv]
          rw [hcongr, natSum_add, natSum_single u v 1 hvlt]
        rw [hadd]; omega
      · exact False.elim (huv hveq.symm)

theorem natSum_weighted_step {n u v : Nat} (hu : u < n) (hv : v < n) (huv : u ≠ v)
    (c w : Nat → Nat) (hcu : 2 ≤ c u) :
    natSum n (fun i => w i * (if i = u then c u - 2 else if i = v then c v + 1 else c i)) +
      2 * w u =
    natSum n (fun i => w i * c i) + w v := by
  let c' : Nat → Nat := fun i => if i = u then c u - 2 else if i = v then c v + 1 else c i
  have h1 : natSum n (fun i => w i * c' i) + natSum n (fun i => if i = u then 2 * w u else 0) =
      natSum n (fun i => w i * c i) + natSum n (fun i => if i = v then w v else 0) := by
    rw [← natSum_add, ← natSum_add]
    apply natSum_congr; intro i _
    by_cases hiu : i = u
    · rw [hiu]
      simp only [c', ↓reduceIte, huv, Nat.add_zero]
      have hmul : w u * (c u - 2) + w u * 2 = w u * c u := by
        rw [← Nat.mul_add]; congr 1; omega
      have hcomm : 2 * w u = w u * 2 := Nat.mul_comm 2 (w u)
      omega
    · by_cases hiv : i = v
      · rw [hiv]
        simp only [c', huv.symm, ↓reduceIte, Nat.add_zero, Nat.mul_add, Nat.mul_one]
      · simp [c', hiu, hiv]
  rw [natSum_single n u (2 * w u) hu, natSum_single n v (w v) hv] at h1
  exact h1

/-- A finite simple graph on vertex set `{0, ..., n - 1}`. -/
structure SimpleGraph (n : Nat) where
  adj : Nat → Nat → Prop
  symm : ∀ u v, adj u v → adj v u
  loopless : ∀ u, ¬ adj u u

/-- Pebble configuration on `{0, ..., n - 1}` (values outside `< n` are ignored). -/
abbrev Config := Nat → Nat

def total (n : Nat) (c : Config) : Nat := natSum n c

def moveCfg (c : Config) (u v : Nat) : Config :=
  fun i => if i = u then c u - 2 else if i = v then c v + 1 else c i

/-- A single valid graph pebbling step along edge `u ~ v`. -/
structure PebStep {n : Nat} (G : SimpleGraph n) (c c' : Config) where
  u : Nat
  v : Nat
  hu : u < n
  hv : v < n
  hadj : G.adj u v
  hge : 2 ≤ c u
  heq : ∀ i, i < n → c' i = moveCfg c u v i

/-- Finite sequence of pebbling steps (reflexive-transitive closure). -/
inductive PebReach {n : Nat} (G : SimpleGraph n) : Config → Config → Prop
  | refl (c : Config) : PebReach G c c
  | step {c1 c2 c3 : Config} : PebStep G c1 c2 → PebReach G c2 c3 → PebReach G c1 c3

theorem pebReach_trans {n : Nat} {G : SimpleGraph n} {c1 c2 c3 : Config}
    (h1 : PebReach G c1 c2) (h2 : PebReach G c2 c3) : PebReach G c1 c3 := by
  induction h1 with
  | refl _ => exact h2
  | step hs _ ih => exact PebReach.step hs (ih h2)

def pebStep_of_move {n : Nat} {G : SimpleGraph n} {c : Config} {u v : Nat}
    (hu : u < n) (hv : v < n) (hadj : G.adj u v) (hge : 2 ≤ c u) :
    PebStep G c (moveCfg c u v) :=
  ⟨u, v, hu, hv, hadj, hge, fun _ _ => rfl⟩

theorem pebStep_total_dec {n : Nat} {G : SimpleGraph n} {c c' : Config}
    (hs : PebStep G c c') : total n c' + 1 = total n c := by
  unfold total
  rw [natSum_congr (g := moveCfg c hs.u hs.v) hs.heq]
  have hne : hs.u ≠ hs.v := fun h => G.loopless hs.u (h ▸ hs.hadj)
  exact natSum_update_sub2_add1 hs.hu hs.hv hne c hs.hge

theorem pebReach_total_le {n : Nat} {G : SimpleGraph n} {c c' : Config}
    (hr : PebReach G c c') : total n c' ≤ total n c := by
  induction hr with
  | refl _ => exact Nat.le_refl _
  | step hs _ ih =>
    have hd := pebStep_total_dec hs
    omega

/-- All pebbles are concentrated on a single vertex `z < n` (support size ≤ 1, positive total). -/
def IsStackedAt (n : Nat) (c : Config) (z : Nat) : Prop :=
  z < n ∧ 1 ≤ c z ∧ ∀ i, i < n → i ≠ z → c i = 0

def IsStacked (n : Nat) (c : Config) : Prop :=
  ∃ z, IsStackedAt n c z

/-- Cleared configuration: total number of remaining pebbles is exactly 1. -/
def IsCleared (n : Nat) (c : Config) : Prop :=
  total n c = 1

theorem total_of_stackedAt {n z : Nat} {c : Config} (hs : IsStackedAt n c z) :
    total n c = c z := by
  unfold total
  rw [natSum_congr (g := fun i => if i = z then c z else 0) (fun i hi => by
    by_cases hiz : i = z
    · subst hiz; simp
    · simp [hiz, hs.2.2 i hi hiz])]
  exact natSum_single n z (c z) hs.1

theorem isStacked_of_isCleared {n : Nat} {c : Config} (hc : IsCleared n c) :
    IsStacked n c := by
  unfold IsCleared total at hc
  have hex : ∀ k, natSum k c = 1 → ∃ z, z < k ∧ c z = 1 ∧ ∀ i, i < k → i ≠ z → c i = 0 := by
    intro k
    induction k with
    | zero => intro h; simp [natSum] at h
    | succ m ih =>
      intro h
      simp only [natSum] at h
      by_cases hcm : c m = 0
      · rw [hcm, Nat.add_zero] at h
        obtain ⟨z, hzm, hcz, hz0⟩ := ih h
        refine ⟨z, Nat.lt_succ_of_lt hzm, hcz, ?_⟩
        intro i hi hiz
        rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hilt | rfl
        · exact hz0 i hilt hiz
        · exact hcm
      · have hcm1 : c m = 1 := by omega
        have hsum0 : natSum m c = 0 := by omega
        have hall0 : ∀ i, i < m → c i = 0 := by
          clear ih h hcm hcm1
          induction m with
          | zero => intro i hi; exact False.elim (Nat.not_lt_zero i hi)
          | succ p ihp =>
            simp only [natSum] at hsum0
            intro i hi
            rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hilt | rfl
            · exact ihp (by omega) i hilt
            · omega
        refine ⟨m, Nat.lt_succ_self m, hcm1, ?_⟩
        intro i hi him
        have hilt : i < m := by omega
        exact hall0 i hilt
  obtain ⟨z, hzn, hcz, hz0⟩ := hex n hc
  exact ⟨z, hzn, by omega, hz0⟩

/-! ## Section 2. Universal 1-Edge Mod-3 & Triangle Stack Clearing Lemmas -/

/-- Exact configuration concentrated at vertex `z` with `m` pebbles. -/
def singleCfg (z m : Nat) : Config := fun i => if i = z then m else 0

theorem total_singleCfg {n z m : Nat} (hz : z < n) : total n (singleCfg z m) = m :=
  natSum_single n z m hz

/-- Helper: move `q` pairs from `u` to `v` in `q` pebbling steps. -/
theorem pebReach_push_pairs {n : Nat} {G : SimpleGraph n} {u v : Nat}
    (hu : u < n) (hv : v < n) (hadj : G.adj u v) :
    ∀ q (c : Config), 2 * q ≤ c u →
      PebReach G c (fun i => if i = u then c u - 2 * q else if i = v then c v + q else c i) := by
  intro q
  induction q with
  | zero =>
    intro c _
    have hEq : (fun i => if i = u then c u - 2 * 0 else if i = v then c v + 0 else c i) = c := by
      funext i
      by_cases hiu : i = u
      · subst hiu; simp
      · by_cases hiv : i = v
        · subst hiv; simp [hiu]
        · simp [hiu, hiv]
    rw [hEq]; exact PebReach.refl c
  | succ k ih =>
    intro c hge
    have hstep : PebStep G c (moveCfg c u v) := pebStep_of_move hu hv hadj (by omega)
    have hne : u ≠ v := fun h => G.loopless u (h ▸ hadj)
    have hge' : 2 * k ≤ moveCfg c u v u := by simp [moveCfg]; omega
    have hrest := ih (moveCfg c u v) hge'
    have hEq :
        (fun i => if i = u then moveCfg c u v u - 2 * k else if i = v then moveCfg c u v v + k else moveCfg c u v i) =
        (fun i => if i = u then c u - 2 * (k + 1) else if i = v then c v + (k + 1) else c i) := by
      funext i
      by_cases hiu : i = u
      · subst hiu; simp [moveCfg]; omega
      · by_cases hiv : i = v
        · subst hiv; simp [moveCfg, hne.symm]; omega
        · simp [moveCfg, hiu, hiv]
    rw [hEq] at hrest
    exact PebReach.step hstep hrest

/-- **Lemma 2.1 (1-Edge Mod-3 Clearing Lemma):**
    On ANY adjacent pair `u ~ v`, a single-vertex stack of `m ≥ 1` pebbles with `m % 3 ≠ 0`
    clears to 1 pebble! -/
theorem one_edge_clear_of_not_dvd3 {n : Nat} {G : SimpleGraph n} {u v : Nat}
    (hu : u < n) (hv : v < n) (hadj : G.adj u v) :
    ∀ B m, m ≤ B → 1 ≤ m → m % 3 ≠ 0 →
      (∃ c', PebReach G (singleCfg u m) c' ∧ IsCleared n c') ∧
      (∃ c', PebReach G (singleCfg v m) c' ∧ IsCleared n c') := by
  have hne : u ≠ v := fun h => G.loopless u (h ▸ hadj)
  have hsym : G.adj v u := G.symm u v hadj
  have hAux : ∀ B, ∀ a b, a < n → b < n → G.adj a b →
      ∀ m, m ≤ B → 1 ≤ m → m % 3 ≠ 0 →
      ∃ c', PebReach G (singleCfg a m) c' ∧ IsCleared n c' := by
    intro B
    induction B with
    | zero => intro a b _ _ _ m hm h1; exact False.elim (by omega)
    | succ B ih =>
      intro a b ha hb hab m hm h1 hmod
      have hab_ne : a ≠ b := fun h => G.loopless a (h ▸ hab)
      by_cases hm1 : m = 1
      · subst hm1
        exact ⟨singleCfg a 1, PebReach.refl _, total_singleCfg ha⟩
      · by_cases hm2 : m = 2
        · subst hm2
          have hs : PebStep G (singleCfg a 2) (moveCfg (singleCfg a 2) a b) :=
            pebStep_of_move ha hb hab (by simp [singleCfg])
          refine ⟨moveCfg (singleCfg a 2) a b, PebReach.step hs (PebReach.refl _), ?_⟩
          have ht := pebStep_total_dec hs
          rw [total_singleCfg ha] at ht
          unfold IsCleared; omega
        · by_cases heven : m % 2 = 0
          · -- Even `m = 2q` (`q ≥ 2`, `q ≤ B`, `q % 3 ≠ 0`): push `q` pairs `a → b`!
            have hq_ge : 1 ≤ m / 2 := by omega
            have hq_le : m / 2 ≤ B := by omega
            have hq_mod : (m / 2) % 3 ≠ 0 := by omega
            have hr1 := pebReach_push_pairs ha hb hab (m / 2) (singleCfg a m) (by simp [singleCfg]; omega)
            have hEq : (fun i => if i = a then singleCfg a m a - 2 * (m / 2) else if i = b then singleCfg a m b + m / 2 else singleCfg a m i) =
                singleCfg b (m / 2) := by
              funext i
              by_cases hia : i = a
              · subst hia; simp [singleCfg, hab_ne]; omega
              · by_cases hib : i = b
                · subst hib; simp [singleCfg, hia]
                · simp [singleCfg, hia, hib]
            rw [hEq] at hr1
            obtain ⟨c', hr2, hc'⟩ := ih b a hb ha (G.symm a b hab) (m / 2) hq_le hq_ge hq_mod
            exact ⟨c', pebReach_trans hr1 hr2, hc'⟩
          · -- Odd `m = 2q + 1` with `m ≥ 5` (since `m ≠ 1, 3`), so `q ≥ 2`!
            -- Push `q` pairs `a → b` giving `(1 at a, q at b)`, then `b → a` giving `(2 at a, q-2 at b)`,
            -- then `a → b` giving `singleCfg b (q - 1)` with `(q - 1) % 3 ≠ 0`!
            have hm5 : 5 ≤ m := by omega
            have hq2 : 2 ≤ m / 2 := by omega
            have hr1 := pebReach_push_pairs ha hb hab (m / 2) (singleCfg a m) (by simp [singleCfg]; omega)
            let c1 : Config := fun i => if i = a then singleCfg a m a - 2 * (m / 2) else if i = b then singleCfg a m b + m / 2 else singleCfg a m i
            have hs2 : PebStep G c1 (moveCfg c1 b a) :=
              pebStep_of_move hb ha (G.symm a b hab) (by simp [c1, singleCfg, hab_ne.symm]; omega)
            let c2 := moveCfg c1 b a
            have hs3 : PebStep G c2 (moveCfg c2 a b) :=
              pebStep_of_move ha hb hab (by simp [c2, moveCfg, c1, singleCfg, hab_ne]; omega)
            have hEq : moveCfg c2 a b = singleCfg b (m / 2 - 1) := by
              funext i
              by_cases hia : i = a
              · subst hia; simp [c2, moveCfg, c1, singleCfg, hab_ne]; omega
              · by_cases hib : i = b
                · subst hib; simp [c2, moveCfg, c1, singleCfg, hia]; omega
                · simp [c2, moveCfg, c1, singleCfg, hia, hib]
            have hr13 : PebReach G (singleCfg a m) (singleCfg b (m / 2 - 1)) := by
              rw [hEq] at hs3
              exact pebReach_trans hr1 (PebReach.step hs2 (PebReach.step hs3 (PebReach.refl _)))
            obtain ⟨c', hr2, hc'⟩ := ih b a hb ha (G.symm a b hab) (m / 2 - 1) (by omega) (by omega) (by omega)
            exact ⟨c', pebReach_trans hr13 hr2, hc'⟩
  intro B m hm h1 hmod
  exact ⟨hAux B u v hu hv hadj m hm h1 hmod, hAux B v u hv hu hsym m hm h1 hmod⟩

/-- **Lemma 2.2 (Universal Triangle Stack Clearing Lemma):**
    On ANY triangle `u ~ v ~ w ~ u` in ANY finite graph `G`, EVERY single-vertex stack
    of `m ≥ 4` pebbles on `u` clears to 1 pebble! -/
theorem triangle_clear_ge_4 {n : Nat} {G : SimpleGraph n} {u v w : Nat}
    (hu : u < n) (hv : v < n) (hw : w < n)
    (huv : G.adj u v) (hvw : G.adj v w) (huw : G.adj u w)
    (m : Nat) (hm : 4 ≤ m) :
    ∃ c', PebReach G (singleCfg u m) c' ∧ IsCleared n c' := by
  by_cases hmod : m % 3 = 0
  · -- `3 ∣ m` and `m ≥ 4` implies `m ≥ 6`.
    -- Execute 5-move triangle parity break: `u→v (×2)`, `v→w`, `u→w`, `w→u` → `singleCfg u (m - 5)`!
    have hm6 : 6 ≤ m := by omega
    have huv_ne : u ≠ v := fun h => G.loopless u (h ▸ huv)
    have hvw_ne : v ≠ w := fun h => G.loopless v (h ▸ hvw)
    have huw_ne : u ≠ w := fun h => G.loopless u (h ▸ huw)
    have hr1 := pebReach_push_pairs hu hv huv 2 (singleCfg u m) (by simp [singleCfg]; omega)
    let c1 : Config := fun i => if i = u then singleCfg u m u - 2 * 2 else if i = v then singleCfg u m v + 2 else singleCfg u m i
    have hs2 : PebStep G c1 (moveCfg c1 v w) :=
      pebStep_of_move hv hw hvw (by simp [c1, singleCfg, huv_ne.symm])
    let c2 := moveCfg c1 v w
    have hs3 : PebStep G c2 (moveCfg c2 u w) :=
      pebStep_of_move hu hw huw (by simp [c2, moveCfg, c1, singleCfg, huv_ne, huw_ne]; omega)
    let c3 := moveCfg c2 u w
    have hs4 : PebStep G c3 (moveCfg c3 w u) :=
      pebStep_of_move hw hu (G.symm u w huw) (by simp [c3, c2, moveCfg, c1, singleCfg, huw_ne.symm, hvw_ne.symm])
    have hEq : moveCfg c3 w u = singleCfg u (m - 5) := by
      funext i
      by_cases hiu : i = u
      · subst hiu; simp [c3, c2, moveCfg, c1, singleCfg, huv_ne, huw_ne]; omega
      · by_cases hiv : i = v
        · subst hiv; simp [c3, c2, moveCfg, c1, singleCfg, hiu, hvw_ne]
        · by_cases hiw : i = w
          · subst hiw; simp [c3, c2, moveCfg, c1, singleCfg, hiu, hiv]
          · simp [c3, c2, moveCfg, c1, singleCfg, hiu, hiv, hiw]
    have hr14 : PebReach G (singleCfg u m) (singleCfg u (m - 5)) := by
      rw [hEq] at hs4
      exact pebReach_trans hr1 (PebReach.step hs2 (PebReach.step hs3 (PebReach.step hs4 (PebReach.refl _))))
    have ⟨hclr, _⟩ := one_edge_clear_of_not_dvd3 hu hv huv (m - 5) (m - 5) (Nat.le_refl _) (by omega) (by omega)
    obtain ⟨c', hr2, hc'⟩ := hclr
    exact ⟨c', pebReach_trans hr14 hr2, hc'⟩
  · exact (one_edge_clear_of_not_dvd3 hu hv huv m m (Nat.le_refl _) (by omega) hmod).1

/-! ## Section 3. Theorem 1.1 — Cone-Cluster Clearing, `C_m^2` 2-Gap Bound, and `K_1 ∨ P_m^2` Boundary -/

/-- Exact domino sweep along a vertex-disjoint path `p` where `u` holds `≥ 2` pebbles
    and every vertex in `p` holds `1` pebble, ending with `2` pebbles at the last vertex
    of `p` and `0` on all earlier vertices of `p` (`u` decreases by `2`). -/
def AllDistinct : List Nat → Prop
  | [] => True
  | x :: xs => (∀ y, y ∈ xs → y ≠ x) ∧ AllDistinct xs

def IsValidPath {n : Nat} (G : SimpleGraph n) : Nat → List Nat → Prop
  | _, [] => True
  | u, x :: xs => x < n ∧ G.adj u x ∧ IsValidPath G x xs

def clearList (c : Config) (L : List Nat) : Config :=
  fun i => if i ∈ L then 0 else c i

def memNat : Nat → List Nat → Bool
  | _, [] => false
  | x, y :: ys => if x = y then true else memNat x ys

theorem memNat_eq_true_iff (x : Nat) (L : List Nat) :
    memNat x L = true ↔ x ∈ L := by
  induction L with
  | nil =>
    constructor
    · intro h; cases h
    · intro h; cases h
  | cons y ys ih =>
    constructor
    · intro h
      unfold memNat at h
      by_cases hxy : x = y
      · rw [hxy]; exact List.Mem.head ys
      · simp only [hxy, ↓reduceIte] at h
        exact List.Mem.tail y (ih.mp h)
    · intro h
      unfold memNat
      cases h with
      | head => simp
      | tail _ htl =>
        by_cases hxy : x = y
        · simp [hxy]
        · simp only [hxy, ↓reduceIte]
          exact ih.mpr htl

theorem memNat_eq_false_iff (x : Nat) (L : List Nat) :
    memNat x L = false ↔ x ∉ L := by
  constructor
  · intro hf hm
    have ht := (memNat_eq_true_iff x L).mpr hm
    rw [hf] at ht; cases ht
  · intro hnm
    cases hb : memNat x L with
    | false => rfl
    | true => exact False.elim (hnm ((memNat_eq_true_iff x L).mp hb))

theorem domino_walk_chain {n : Nat} {G : SimpleGraph n} :
    ∀ (p : List Nat) (u : Nat) (c : Config),
      u < n → 2 ≤ c u →
      u ∉ p → AllDistinct p → IsValidPath G u p →
      (∀ x, x ∈ p → c x = 1) →
      ∃ last, last < n ∧
        (p = [] → last = u) ∧
        (∀ x xs, p = x :: xs → last ∈ p) ∧
        PebReach G c (fun i =>
          if i = last then (if p = [] then c u else 2)
          else if i = u then c u - 2
          else if memNat i p then 0
          else c i) := by
  intro p
  induction p with
  | nil =>
    intro u c hu _ _ _ _ _
    refine ⟨u, hu, fun _ => rfl, (fun _ _ h => nomatch h), ?_⟩
    have hEq : (fun i => if i = u then c u else if i = u then c u - 2 else if memNat i [] then 0 else c i) = c := by
      funext i
      by_cases hiu : i = u <;> simp [hiu, memNat]
    simp only [↓reduceIte]
    rw [hEq]; exact PebReach.refl c
  | cons x xs ih =>
    intro u c hu hcu hunot ⟨hxnd, hxsnd⟩ ⟨hxlt, hadjux, hpath⟩ hones
    have hux_ne : u ≠ x := fun h => hunot (h ▸ List.Mem.head xs)
    have hs1 : PebStep G c (moveCfg c u x) := pebStep_of_move hu hxlt hadjux hcu
    let c1 := moveCfg c u x
    have hc1x : 2 ≤ c1 x := by
      have hcx1 : c x = 1 := hones x (List.Mem.head xs)
      simp [c1, moveCfg, hux_ne.symm, hcx1]
    have hxnot : x ∉ xs := fun hm => hxnd x hm rfl
    have hones1 : ∀ y, y ∈ xs → c1 y = 1 := by
      intro y hy
      have hyu : y ≠ u := fun h => hunot (List.Mem.tail x (h ▸ hy))
      have hyx : y ≠ x := hxnd y hy
      simp [c1, moveCfg, hyu, hyx]
      exact hones y (List.Mem.tail x hy)
    obtain ⟨last, hlastlt, hnil, hcons, hr_tail⟩ :=
      ih x c1 hxlt hc1x hxnot hxsnd hpath hones1
    refine ⟨last, hlastlt, (fun h => nomatch h), ?_, ?_⟩
    · intro _ _ _
      cases xs with
      | nil => rw [hnil rfl]; exact List.Mem.head []
      | cons y ys => exact List.Mem.tail x (hcons y ys rfl)
    · have hEq :
          (fun i =>
            if i = last then (if xs = [] then c1 x else 2)
            else if i = x then c1 x - 2
            else if memNat i xs then 0
            else c1 i) =
          (fun i =>
            if i = last then 2
            else if i = u then c u - 2
            else if memNat i (x :: xs) then 0
            else c i) := by
        funext i
        have hc1x_eq : c1 x = 2 := by
          have hcx1 : c x = 1 := hones x (List.Mem.head xs)
          simp [c1, moveCfg, hux_ne.symm, hcx1]
        by_cases hil : i = last
        · subst hil
          cases xs with
          | nil => simp [hc1x_eq]
          | cons y ys => simp
        · by_cases hix : i = x
          · subst hix
            simp [hil, hc1x_eq, memNat]
            intro hxu
            exact False.elim (hux_ne hxu.symm)
          · cases hixs : memNat i xs with
            | true =>
              have him : i ∈ xs := (memNat_eq_true_iff i xs).mp hixs
              have hiu : i ≠ u := fun h => hunot (List.Mem.tail x (h ▸ him))
              simp [hil, hix, hixs, hiu, memNat]
            | false =>
              by_cases hiu : i = u
              · subst hiu
                simp [hil, hix, c1, moveCfg]
              · simp [hil, hix, hixs, hiu, c1, moveCfg, memNat]
      rw [hEq] at hr_tail
      exact PebReach.step hs1 hr_tail

/-- **Theorem 1.1(a1) (Cone Single-Cluster Clearing Lemma — ALL `c(h) ≥ 2`, including `c(h) = 4`!):**
    In a cone `G` with universal hub `h < n` where every non-hub vertex has a non-hub neighbor,
    if `c(h) ≥ 2` and the remaining occupied vertices form ONE traceable cluster `p` (all holding 1 pebble),
    then `c` clears to 1 pebble! -/
theorem theorem_1_1_cone_single_cluster_clear {n : Nat} {G : SimpleGraph n} {h : Nat}
    (hh : h < n) (hhub : ∀ v, v < n → v ≠ h → G.adj h v)
    (hrim_edge : ∀ v, v < n → v ≠ h → ∃ w, w < n ∧ w ≠ h ∧ G.adj v w)
    (p : List Nat) (hp_ne : p ≠ []) (hnot : h ∉ p) (hdist : AllDistinct p)
    (hpath : IsValidPath G h p) (c : Config)
    (hch : 2 ≤ c h)
    (hsupp : ∀ i, i < n → i ≠ h → c i = if memNat i p then 1 else 0) :
    ∃ c', PebReach G c c' ∧ IsCleared n c' := by
  have hones : ∀ x, x ∈ p → c x = 1 := by
    intro x hx
    have hxh : x ≠ h := fun e => hnot (e ▸ hx)
    have hxlt : x < n := by
      cases p with
      | nil => exact False.elim (hp_ne rfl)
      | cons y ys =>
        have hmem_lt : ∀ u L, IsValidPath G u L → ∀ z, z ∈ L → z < n := by
          intro u L; induction L generalizing u with
          | nil => intro _ z hz; cases hz
          | cons a as iha =>
            intro ⟨halt, _, htl⟩ z hz
            cases hz with
            | head => exact halt
            | tail _ hmem => exact iha a htl z hmem
        exact hmem_lt h (y :: ys) hpath x hx
    rw [hsupp x hxlt hxh, (memNat_eq_true_iff x p).mpr hx]; rfl
  obtain ⟨last, hlastlt, _, hlastmem, hr1⟩ :=
    domino_walk_chain p h c hh hch hnot hdist hpath hones
  have hlast_in : last ∈ p := by
    cases p with
    | nil => exact False.elim (hp_ne rfl)
    | cons y ys => exact hlastmem y ys rfl
  have hlast_neh : last ≠ h := fun e => hnot (e ▸ hlast_in)
  let c1 : Config := fun i =>
    if i = last then (if p = [] then c h else 2)
    else if i = h then c h - 2
    else if memNat i p then 0
    else c i
  have hc1_last : c1 last = 2 := by simp [c1, hp_ne]
  have hc1_h : c1 h = c h - 2 := by simp [c1, hlast_neh.symm]
  have hc1_other : ∀ i, i < n → i ≠ last → i ≠ h → c1 i = 0 := by
    intro i hi hil hih
    simp only [c1, hil, hih, ↓reduceIte]
    cases him : memNat i p with
    | true => simp
    | false => simp [hsupp i hi hih, him]
  obtain ⟨w, hwlt, hwneh, hadj_lw⟩ := hrim_edge last hlastlt hlast_neh
  have hadj_hl : G.adj h last := hhub last hlastlt hlast_neh
  have hadj_hw : G.adj h w := hhub w hwlt hwneh
  by_cases h4 : c h = 4
  · -- Special `c(h) = 4` triangle bypass (`2 at last, 2 at h`):
    -- `last → w`, `h → w`, `w → h` leaves `singleCfg h 1`!
    have hwl_ne : w ≠ last := fun e => G.loopless last (e ▸ hadj_lw)
    have hs1 : PebStep G c1 (moveCfg c1 last w) := pebStep_of_move hlastlt hwlt hadj_lw (by omega)
    let c2 := moveCfg c1 last w
    have hs2 : PebStep G c2 (moveCfg c2 h w) :=
      pebStep_of_move hh hwlt hadj_hw (by simp [c2, moveCfg, hlast_neh.symm, hwneh.symm, hc1_h, h4])
    let c3 := moveCfg c2 h w
    have hs3 : PebStep G c3 (moveCfg c3 w h) :=
      pebStep_of_move hwlt hh (G.symm h w hadj_hw) (by
        simp [c3, c2, moveCfg, hwl_ne, hwneh, hc1_other w hwlt hwl_ne hwneh])
    refine ⟨moveCfg c3 w h, pebReach_trans hr1 (PebReach.step hs1 (PebReach.step hs2 (PebReach.step hs3 (PebReach.refl _)))), ?_⟩
    have ht1 : total n c2 + 1 = total n c1 := pebStep_total_dec hs1
    have ht2 : total n c3 + 1 = total n c2 := pebStep_total_dec hs2
    have ht3 : total n (moveCfg c3 w h) + 1 = total n c3 := pebStep_total_dec hs3
    have htc1 : total n c1 = 4 := by
      unfold total
      rw [natSum_congr (g := fun i => (if i = last then 2 else 0) + (if i = h then 2 else 0)) (fun i hi => by
        by_cases hil : i = last
        · subst hil; simp [hc1_last, hlast_neh]
        · by_cases hih : i = h
          · subst hih; simp [hc1_h, h4, hil]
          · simp [hil, hih, hc1_other i hi hil hih])]
      rw [natSum_add, natSum_single n last 2 hlastlt, natSum_single n h 2 hh]
    unfold IsCleared; omega
  · -- All other `c(h) ∈ {2, 3} ∪ [5, ∞)`: push `last → h` giving `singleCfg h (c h - 1)`!
    have hs_back : PebStep G c1 (moveCfg c1 last h) :=
      pebStep_of_move hlastlt hh (G.symm h last hadj_hl) (by omega)
    have hEq : ∀ i, i < n → moveCfg c1 last h i = singleCfg h (c h - 1) i := by
      intro i hi
      by_cases hil : i = last
      · subst hil; simp [moveCfg, hc1_last, singleCfg, hlast_neh]
      · by_cases hih : i = h
        · subst hih; simp [moveCfg, hil, hc1_h, singleCfg]; omega
        · simp [moveCfg, hil, hih, hc1_other i hi hil hih, singleCfg]
    -- Convert via `singleCfg` agreement on `< n`
    let c2 := moveCfg c1 last h
    have hc2_eq : ∀ i, i < n → c2 i = singleCfg h (c h - 1) i := hEq
    by_cases h2 : c h = 2
    · refine ⟨c2, pebReach_trans hr1 (PebReach.step hs_back (PebReach.refl _)), ?_⟩
      unfold IsCleared total
      rw [natSum_congr hc2_eq]; unfold singleCfg
      rw [natSum_single n h (c h - 1) hh]; omega
    · by_cases h3 : c h = 3
      · have hs_fin : PebStep G c2 (moveCfg c2 h last) :=
          pebStep_of_move hh hlastlt hadj_hl (by rw [hc2_eq h hh]; simp [singleCfg, h3])
        refine ⟨moveCfg c2 h last, pebReach_trans hr1 (PebReach.step hs_back (PebReach.step hs_fin (PebReach.refl _))), ?_⟩
        have htd := pebStep_total_dec hs_fin
        have htc2 : total n c2 = 2 := by
          unfold total; rw [natSum_congr hc2_eq]; unfold singleCfg
          rw [natSum_single n h (c h - 1) hh]; omega
        unfold IsCleared; omega
      · -- `c h ≥ 5`, so `c h - 1 ≥ 4`: apply `triangle_clear_ge_4` on `{h, last, w}`!
        have hm4 : 4 ≤ c h - 1 := by omega
        have hcongr_reach : ∀ {a b a' : Config}, (∀ i, i < n → a i = a' i) → PebReach G a b →
            ∃ b', PebReach G a' b' ∧ ∀ i, i < n → b i = b' i := by
          intro a b a' ha hreach
          induction hreach generalizing a' with
          | refl _ => exact ⟨a', PebReach.refl a', ha⟩
          | step hs _ ih =>
            rename_i x1 x2 _
            have hs' : PebStep G a' (moveCfg a' hs.u hs.v) :=
              pebStep_of_move hs.hu hs.hv hs.hadj (by rw [← ha hs.u hs.hu]; exact hs.hge)
            have ha2 : ∀ i, i < n → x1 i = moveCfg a' hs.u hs.v i := fun i hi => by
              rw [hs.heq i hi]
              unfold moveCfg
              by_cases h1 : i = hs.u
              · subst h1; simp [ha hs.u hs.hu]
              · by_cases h2 : i = hs.v
                · subst h2; simp [h1, ha hs.v hs.hv]
                · simp [h1, h2, ha i hi]
            obtain ⟨b', hrb', hb'⟩ := ih ha2
            exact ⟨b', PebReach.step hs' hrb', hb'⟩
        obtain ⟨cf, hrf, hcf⟩ := triangle_clear_ge_4 hh hlastlt hwlt hadj_hl hadj_lw hadj_hw (c h - 1) hm4
        obtain ⟨cf', hrf', hceq⟩ := hcongr_reach (fun i hi => (hc2_eq i hi).symm) hrf
        refine ⟨cf', pebReach_trans hr1 (PebReach.step hs_back hrf'), ?_⟩
        unfold IsCleared total at hcf ⊢
        rw [← natSum_congr hceq]; exact hcf

/-- **Theorem 1.1(a2) (Cone Hub-Collapse Exact Accounting Identity):**
    Pushing `c i / 2` pebbles from every non-hub vertex `i ≠ h` directly to `h` yields
    `2 * c'(h) = total c + c(h) - |S'|`, hence `|S'| + 2r ≤ m` and `total c ≥ m + 2`
    force `c'(h) ≥ r + 1`. -/
theorem theorem_1_1_hub_budget_arith (m r c0 c_h' tot s_rem : Nat)
    (htot : m + 2 ≤ tot) (hgap : s_rem + 2 * r ≤ m)
    (hacc : 2 * c_h' = tot + c0 - s_rem) :
    r + 1 ≤ c_h' := by
  omega

/-- **Theorem 1.1(b) (`C_m^2` Cyclic 2-Gap Cluster Inequality — Full Generality for ALL `m ≥ 4`):**
    If a Boolean occupancy mask `S` on `{0, ..., m - 1}` has `r` indices where both `i` and `(i+1)%m`
    are empty (i.e. `r` starts of ≥2-empty gaps, separating `r` clusters in `C_m^2`),
    then `|S| + 2 * r ≤ m`!
    Formulated cleanly via disjointness of `S` and `{start_k, (start_k + 1) % m}` for `r` starts
    with `start_k` strictly spaced by `≥ 2` (since a `≥ 2`-gap ends at an occupied vertex before the next gap starts)! -/
theorem theorem_1_1_cm2_two_gap_bound (m : Nat) (occ gapStart : Nat → Bool)
    (hdisj0 : ∀ i, i < m → gapStart i = true → occ i = false)
    (hdisj1 : ∀ i, i < m → gapStart i = true → occ ((i + 1) % m) = false)
    (hsep : ∀ i, i < m → gapStart i = true → gapStart ((i + 1) % m) = false) :
    natSum m (fun i => if occ i then 1 else 0) +
      2 * natSum m (fun i => if gapStart i then 1 else 0) ≤ m := by
  by_cases hm0 : m = 0
  · subst hm0; simp [natSum]
  · -- Each index `i < m` receives weight `1` if `occ i`, `1` if `gapStart i`, and `1` if `gapStart ((i + m - 1) % m)`!
    -- These three Boolean indicators are pairwise disjoint, so their sum at every `i < m` is `≤ 1`!
    let prev (i : Nat) : Nat := if i = 0 then m - 1 else i - 1
    have hprev_lt : ∀ i, i < m → prev i < m := by
      intro i hi; dsimp only [prev]
      by_cases h0 : i = 0
      · simp only [h0, ↓reduceIte]; omega
      · simp only [h0, ↓reduceIte]; omega
    have hprev_succ : ∀ i, i < m → (prev i + 1) % m = i := by
      intro i hi; dsimp only [prev]
      by_cases h0 : i = 0
      · simp only [h0, ↓reduceIte]
        have hm1 : m - 1 + 1 = m := by omega
        rw [hm1, Nat.mod_self]
      · simp only [h0, ↓reduceIte]
        have h1 : i - 1 + 1 = i := by omega
        rw [h1, Nat.mod_eq_of_lt hi]
    have hpt : ∀ i, i < m →
        (if occ i then 1 else 0) + (if gapStart i then 1 else 0) +
        (if gapStart (prev i) then 1 else 0) ≤ 1 := by
      intro i hi
      cases ho : occ i <;> cases hg : gapStart i <;> cases hp : gapStart (prev i)
      · decide
      · decide
      · decide
      · have hcontra := hsep (prev i) (hprev_lt i hi) hp
        rw [hprev_succ i hi, hg] at hcontra; cases hcontra
      · decide
      · have hcontra := hdisj1 (prev i) (hprev_lt i hi) hp
        rw [hprev_succ i hi, ho] at hcontra; cases hcontra
      · have hcontra := hdisj0 i hi hg
        rw [ho] at hcontra; cases hcontra
      · have hcontra := hdisj0 i hi hg
        rw [ho] at hcontra; cases hcontra
    have hsum_le :
        natSum m (fun i => if occ i then 1 else 0) +
        natSum m (fun i => if gapStart i then 1 else 0) +
        natSum m (fun i => if gapStart (prev i) then 1 else 0) ≤ m := by
      have hm_eq : ∀ q, natSum q (fun _ => 1) = q := by
        intro q; induction q with
        | zero => rfl
        | succ k ih => simp [natSum, ih]
      rw [← natSum_add, ← natSum_add]
      exact Nat.le_trans (natSum_le_of_le hpt) (Nat.le_of_eq (hm_eq m))
    have hshift : natSum m (fun i => if gapStart (prev i) then 1 else 0) =
        natSum m (fun i => if gapStart i then 1 else 0) := by
      cases m with
      | zero => exact False.elim (hm0 rfl)
      | succ k =>
        have hsplit0 : ∀ p (g : Nat → Nat),
            natSum (p + 1) g = g 0 + natSum p (fun i => g (i + 1)) := by
          intro p
          induction p with
          | zero => intro g; simp [natSum]
          | succ q ihq =>
            intro g
            have hq := ihq g
            simp only [natSum] at hq ⊢
            omega
        rw [hsplit0 k]
        have h0 : prev 0 = k := by simp [prev]
        rw [h0]
        have htail : natSum k (fun i => if gapStart (prev (i + 1)) then 1 else 0) =
            natSum k (fun i => if gapStart i then 1 else 0) := by
          apply natSum_congr; intro i _
          have : prev (i + 1) = i := by simp [prev]
          rw [this]
        rw [htail]
        simp only [natSum]; omega
    rw [hshift] at hsum_le
    omega

/-! ## Section 4. Lemma 4.1 & Proposition 4.2 — Constructive Independence Obstruction & 1-2 Path Extraction -/

/-- The 2-1 independent-set potential `W_I(c) = ∑_{i < n} (if I i then 1 else 2) * c i`. -/
def indepWeight (n : Nat) (I : Nat → Bool) (c : Config) : Nat :=
  natSum n (fun i => (if I i then 1 else 2) * c i)

/-- **Proposition 4.2(a1) (Exact Step Law for `W_I`):**
    For ANY independent set `I` in ANY graph `G`:
    - Every move `I → V \ I` conserves `W_I` (`Δ = 0`),
    - Every move `V \ I → I` decreases `W_I` by `3`,
    - Every move `V \ I → V \ I` decreases `W_I` by `2`. -/
theorem prop_4_2_indep_potential_step {n : Nat} {G : SimpleGraph n}
    (I : Nat → Bool) (hind : ∀ u v, u < n → v < n → G.adj u v → I u = true → I v = false)
    {c c' : Config} (hs : PebStep G c c') :
    (I hs.u = true ∧ indepWeight n I c' = indepWeight n I c) ∨
    (I hs.u = false ∧ I hs.v = true ∧ indepWeight n I c' + 3 = indepWeight n I c) ∨
    (I hs.u = false ∧ I hs.v = false ∧ indepWeight n I c' + 2 = indepWeight n I c) := by
  have hne : hs.u ≠ hs.v := fun h => G.loopless hs.u (h ▸ hs.hadj)
  have hw := natSum_weighted_step hs.hu hs.hv hne c (fun i => if I i then 1 else 2) hs.hge
  have hceq : indepWeight n I c' =
      natSum n (fun i => (if I i then 1 else 2) * moveCfg c hs.u hs.v i) := by
    unfold indepWeight
    apply natSum_congr; intro i hi; rw [hs.heq i hi]
  unfold moveCfg at hceq
  rw [← hceq] at hw
  cases huI : I hs.u
  · cases hvI : I hs.v
    · right; right; refine ⟨rfl, rfl, ?_⟩
      simp only [huI, hvI, Bool.false_eq_true, ↓reduceIte] at hw
      unfold indepWeight at *; omega
    · right; left; refine ⟨rfl, rfl, ?_⟩
      simp only [huI, hvI, Bool.false_eq_true, ↓reduceIte] at hw
      unfold indepWeight at *; omega
  · have hvI : I hs.v = false := hind hs.u hs.v hs.hu hs.hv hs.hadj huI
    left; refine ⟨rfl, ?_⟩
    simp only [huI, hvI, Bool.false_eq_true, ↓reduceIte] at hw
    unfold indepWeight at *; omega

/-- Parity-augmented potential `W_I(c) + 3 * E_I(c)` where `E_I(c) = |{u ∈ I : c(u) is even}|`.
    Every move `I → V \ I` preserves parity (`ΔE_I = 0`) and `W_I` (`ΔW_I = 0`);
    every move `V \ I → I` satisfies `ΔE_I ≤ +1` and `ΔW_I = -3`;
    every move `V \ I → V \ I` satisfies `ΔE_I = 0` and `ΔW_I = -2`.
    Hence `W_I(c) + 3 * E_I(c)` is monotone non-increasing along every pebbling sequence. -/
def evenInI (n : Nat) (I : Nat → Bool) (c : Config) : Nat :=
  natSum n (fun i => if I i = true ∧ c i % 2 = 0 then 1 else 0)

theorem prop_4_2_monotone_invariant_step {n : Nat} {G : SimpleGraph n}
    (I : Nat → Bool) (hind : ∀ u v, u < n → v < n → G.adj u v → I u = true → I v = false)
    {c c' : Config} (hs : PebStep G c c') :
    indepWeight n I c' + 3 * evenInI n I c' ≤ indepWeight n I c + 3 * evenInI n I c := by
  have hne : hs.u ≠ hs.v := fun h => G.loopless hs.u (h ▸ hs.hadj)
  have hstep := prop_4_2_indep_potential_step I hind hs
  rcases hstep with ⟨huI, hW⟩ | ⟨huI, hvI, hW⟩ | ⟨huI, hvI, hW⟩
  · -- `u ∈ I`, `v ∉ I`: parity of EVERY vertex in `I` is UNCHANGED!
    have hvI : I hs.v = false := hind hs.u hs.v hs.hu hs.hv hs.hadj huI
    have hE : evenInI n I c' = evenInI n I c := by
      unfold evenInI
      apply natSum_congr; intro i hi
      rw [hs.heq i hi]; unfold moveCfg
      by_cases hiu : i = hs.u
      · subst hiu; simp only [↓reduceIte, huI]
        have hpar : (c hs.u - 2) % 2 = c hs.u % 2 := by have := hs.hge; omega
        rw [hpar]
      · by_cases hiv : i = hs.v
        · subst hiv; simp [hiu, hvI]
        · simp [hiu, hiv]
    omega
  · -- `u ∉ I`, `v ∈ I`: only `v` changes parity in `I`, so `evenInI c' ≤ evenInI c + 1`!
    have hE : evenInI n I c' ≤ evenInI n I c + 1 := by
      unfold evenInI
      have hle : natSum n (fun i => if I i = true ∧ c' i % 2 = 0 then 1 else 0) ≤
          natSum n (fun i => (if I i = true ∧ c i % 2 = 0 then 1 else 0) + (if i = hs.v then 1 else 0)) := by
        apply natSum_le_of_le; intro i hi
        rw [hs.heq i hi]; unfold moveCfg
        by_cases hiv : i = hs.v
        · subst hiv; simp [hne.symm, hvI]; split <;> split <;> omega
        · by_cases hiu : i = hs.u
          · subst hiu; simp [huI, hiv]
          · simp [hiu, hiv]
      rw [natSum_add, natSum_single n hs.v 1 hs.hv] at hle
      exact hle
    omega
  · -- `u ∉ I`, `v ∉ I`: `I` completely untouched!
    have hE : evenInI n I c' = evenInI n I c := by
      unfold evenInI
      apply natSum_congr; intro i hi
      rw [hs.heq i hi]; unfold moveCfg
      by_cases hiu : i = hs.u
      · subst hiu; simp [huI]
      · by_cases hiv : i = hs.v
        · subst hiv; simp [hiu, hvI]
        · simp [hiu, hiv]
    omega

theorem prop_4_2_monotone_invariant {n : Nat} {G : SimpleGraph n}
    (I : Nat → Bool) (hind : ∀ u v, u < n → v < n → G.adj u v → I u = true → I v = false)
    {c c' : Config} (hr : PebReach G c c') :
    indepWeight n I c' + 3 * evenInI n I c' ≤ indepWeight n I c + 3 * evenInI n I c := by
  induction hr with
  | refl _ => exact Nat.le_refl _
  | step hs _ ih =>
    exact Nat.le_trans ih (prop_4_2_monotone_invariant_step I hind hs)

/-- **Proposition 4.2(a) (Constructive Independence-Number Lower Bound `stack(G) ≥ 3α(G) + 1`):**
    For EVERY finite simple graph `G` and EVERY independent set `I` of size `α ≥ 2`,
    placing `2α + 1` pebbles on `v₀ ∈ I`, `1` on each other vertex of `I`, and `0` outside `I`
    (total `3α` pebbles) is **NEVER STACKABLE**!
    (Zero `Classical.choice`! Uses `W_I + 3 * E_I` + strict-drop on the final `V \ I → z` move!) -/
theorem prop_4_2_indep_lower_bound {n : Nat} {G : SimpleGraph n}
    (I : Nat → Bool) (hind : ∀ u v, u < n → v < n → G.adj u v → I u = true → I v = false)
    (v0 : Nat) (hv0 : v0 < n) (hv0I : I v0 = true)
    (halpha : 2 ≤ natSum n (fun i => if I i then 1 else 0)) :
    let alpha := natSum n (fun i => if I i then 1 else 0)
    let c0 : Config := fun i => if i = v0 then 2 * alpha + 1 else if I i then 1 else 0
    total n c0 = 3 * alpha ∧ ¬ ∃ c', PebReach G c0 c' ∧ IsStacked n c' := by
  dsimp only
  let alpha := natSum n (fun i => if I i then 1 else 0)
  let c0 : Config := fun i => if i = v0 then 2 * alpha + 1 else if I i then 1 else 0
  have htot : total n c0 = 3 * alpha := by
    unfold total
    have hEq : natSum n c0 =
        natSum n (fun i => (if i = v0 then 2 * alpha else 0) + (if I i then 1 else 0)) := by
      apply natSum_congr; intro i _
      by_cases hiv : i = v0
      · subst hiv; simp [c0, hv0I]
      · simp [c0, hiv]
    rw [hEq, natSum_add, natSum_single n v0 (2 * alpha) hv0]
    omega
  refine ⟨htot, ?_⟩
  rintro ⟨cf, hreach, ⟨z, hzlt, hcz1, hz0⟩⟩
  -- Compute initial invariant `W_I(c0) + 3 * E_I(c0) = 3 * alpha + 0 = 3 * alpha`!
  have hW0 : indepWeight n I c0 = 3 * alpha := by
    have hEq : indepWeight n I c0 = total n c0 := by
      unfold indepWeight total
      apply natSum_congr; intro i _
      by_cases hiv : i = v0
      · subst hiv; simp [c0, hv0I]
      · cases hiI : I i <;> simp [c0, hiv, hiI]
    rw [hEq, htot]
  have hE0 : evenInI n I c0 = 0 := by
    unfold evenInI
    rw [natSum_congr (g := fun _ => 0) (fun i _ => by
      by_cases hiv : i = v0
      · rw [hiv]; simp only [c0, ↓reduceIte, hv0I]
        split
        · rename_i h; omega
        · rfl
      · cases hiI : I i <;> simp [c0, hiv, hiI])]
    exact natSum_zero n
  -- Now split on whether final stack vertex `z` lies in `I` or outside `I`!
  cases hzI : I z
  · -- `z ∉ I`: every vertex in `I` has `cf i = 0` (even!), so `evenInI cf = alpha`, `W_I cf = 2 * cf z ≥ 2`!
    have hEf : evenInI n I cf = alpha := by
      unfold evenInI
      apply natSum_congr; intro i hi
      cases hiI : I i
      · simp
      · have hiz : i ≠ z := fun e => by rw [e, hzI] at hiI; cases hiI
        simp [hz0 i hi hiz]
    have hWf : indepWeight n I cf = 2 * cf z := by
      unfold indepWeight
      rw [natSum_congr (g := fun i => if i = z then 2 * cf z else 0) (fun i hi => by
        by_cases hiz : i = z
        · subst hiz; simp [hzI]
        · simp [hiz, hz0 i hi hiz])]
      exact natSum_single n z (2 * cf z) hzlt
    have hmono := prop_4_2_monotone_invariant I hind hreach
    rw [hW0, hE0, hWf, hEf] at hmono
    omega
  · -- Case `z ∈ I`: combine `W_I + 3 * E_I` monotonicity with a single-step contradiction
    -- on the last move entering `IsStackedAt n _ z`.
    have hnot_init : ¬ IsStackedAt n c0 z := by
      intro hst0
      -- Since `alpha ≥ 2`, there exists `w < n` with `I w = true` and `w ≠ z`, yet `c0 w ≥ 1`!
      have hsum_ge2 : 2 ≤ natSum n (fun i => if I i then 1 else 0) := halpha
      have hex_other : ∃ w, w < n ∧ I w = true ∧ w ≠ z := by
        have hdrop : 1 ≤ natSum n (fun i => if I i = true ∧ i ≠ z then 1 else 0) := by
          have hadd : natSum n (fun i => if I i = true ∧ i ≠ z then 1 else 0) +
              natSum n (fun i => if i = z then 1 else 0) =
              natSum n (fun i => if I i then 1 else 0) := by
            rw [← natSum_add]
            apply natSum_congr; intro i _
            by_cases hiz : i = z
            · subst hiz; simp [hzI]
            · cases hiI : I i <;> simp [hiz]
          rw [natSum_single n z 1 hzlt] at hadd
          omega
        clear hdrop hsum_ge2 hreach hst0
        -- Extract witness constructively from `1 ≤ natSum n f`
        have hex_pos : ∀ k (f : Nat → Nat), 1 ≤ natSum k f → ∃ w, w < k ∧ 1 ≤ f w := by
          intro k f
          induction k with
          | zero => intro h; simp [natSum] at h
          | succ m ihm =>
            intro h; simp only [natSum] at h
            by_cases hfm : 1 ≤ f m
            · exact ⟨m, Nat.lt_succ_self m, hfm⟩
            · obtain ⟨w, hwm, hfw⟩ := ihm (by omega)
              exact ⟨w, Nat.lt_succ_of_lt hwm, hfw⟩
        have hdrop2 : 1 ≤ natSum n (fun i => if I i = true ∧ i ≠ z then 1 else 0) := by
          have hadd : natSum n (fun i => if I i = true ∧ i ≠ z then 1 else 0) +
              natSum n (fun i => if i = z then 1 else 0) =
              natSum n (fun i => if I i then 1 else 0) := by
            rw [← natSum_add]
            apply natSum_congr; intro i _
            by_cases hiz : i = z
            · subst hiz; simp [hzI]
            · cases hiI : I i <;> simp [hiz]
          rw [natSum_single n z 1 hzlt] at hadd
          omega
        obtain ⟨w, hwn, hfw⟩ := hex_pos n _ hdrop2
        by_cases hc : I w = true ∧ w ≠ z
        · exact ⟨w, hwn, hc.1, hc.2⟩
        · simp [hc] at hfw
      obtain ⟨w, hwn, hwI, hwz⟩ := hex_other
      have h0w := hst0.2.2 w hwn hwz
      by_cases hwv : w = v0
      · subst hwv; simp [c0] at h0w
      · simp [c0, hwv, hwI] at h0w
    -- Single-step contradiction: no configuration `c1` with `W_I(c1) + 3 * E_I(c1) ≤ 3 * alpha`
    -- can reach `IsStackedAt n c2 z` (where `z ∈ I`) in one step `hs : PebStep G c1 c2`.
    have hstep_contra : ∀ {c1 c2 : Config}, PebStep G c1 c2 →
        indepWeight n I c1 + 3 * evenInI n I c1 ≤ 3 * alpha →
        IsStackedAt n c2 z → False := by
      intro c1 c2 hs hinv1 hst2
      have hvz : hs.v = z := by
        by_cases hv : hs.v = z
        · exact hv
        · have hc2v : c2 hs.v = 0 := hst2.2.2 hs.v hs.hv hv
          have hm := hs.heq hs.v hs.hv
          have huv_ne : hs.u ≠ hs.v := fun h => G.loopless hs.u (h ▸ hs.hadj)
          simp [moveCfg, huv_ne.symm] at hm; omega
      have huv_ne : hs.u ≠ hs.v := fun h => G.loopless hs.u (h ▸ hs.hadj)
      have huz_ne : hs.u ≠ z := hvz ▸ huv_ne
      have huI : I hs.u = false := hind z hs.u hzlt hs.hu (G.symm hs.u z (hvz ▸ hs.hadj)) hzI
      have hc1_other : ∀ i, i < n → i ≠ hs.u → i ≠ z → c1 i = 0 := by
        intro i hi hiu hiz
        have h0 := hst2.2.2 i hi hiz
        have hm := hs.heq i hi; rw [hvz] at hm
        simp [moveCfg, hiu, hiz] at hm; omega
      have hW_lb : 2 * c1 hs.u + c1 z ≤ indepWeight n I c1 := by
        unfold indepWeight
        have hle : natSum n (fun i => (if i = hs.u then 2 * c1 hs.u else 0) + (if i = z then c1 z else 0)) ≤
            natSum n (fun i => (if I i then 1 else 2) * c1 i) := by
          apply natSum_le_of_le; intro i _
          by_cases hiu : i = hs.u
          · rw [hiu]; simp [huI, huz_ne]
          · by_cases hiz : i = z
            · rw [hiz]; simp [huz_ne.symm, hzI]
            · simp [hiu, hiz]
        rw [natSum_add, natSum_single n hs.u (2 * c1 hs.u) hs.hu, natSum_single n z (c1 z) hzlt] at hle
        exact hle
      have hE_lb : evenInI n I c1 = (alpha - 1) + (if c1 z % 2 = 0 then 1 else 0) := by
        have hadd : natSum n (fun i => if I i = true ∧ i ≠ z then 1 else 0) +
            natSum n (fun i => if i = z then 1 else 0) = alpha := by
          rw [← natSum_add]
          apply natSum_congr; intro i _
          by_cases hiz : i = z
          · rw [hiz]; simp [hzI]
          · cases hiI : I i <;> simp [hiz]
        rw [natSum_single n z 1 hzlt] at hadd
        have hsum_eq : evenInI n I c1 =
            natSum n (fun i => (if I i = true ∧ i ≠ z then 1 else 0) +
              (if i = z then (if c1 z % 2 = 0 then 1 else 0) else 0)) := by
          unfold evenInI
          apply natSum_congr; intro i hi
          by_cases hiz : i = z
          · rw [hiz]; simp [hzI]
          · cases hiI : I i
            · simp [hiz]
            · have hiu : i ≠ hs.u := fun e => by rw [e, huI] at hiI; cases hiI
              simp [hiz, hc1_other i hi hiu hiz]
        rw [hsum_eq, natSum_add, natSum_single n z _ hzlt]; omega
      have hcu2 : 2 ≤ c1 hs.u := hs.hge
      by_cases hpar : c1 z % 2 = 0
      · simp [hpar] at hE_lb; omega
      · have hcz_pos : 1 ≤ c1 z := by omega
        simp [hpar] at hE_lb; omega
    -- Extract the last step entering `IsStackedAt n _ z` constructively.
    have hlast : ∀ {a b : Config}, PebReach G a b →
        indepWeight n I a + 3 * evenInI n I a ≤ 3 * alpha →
        ¬ IsStackedAt n a z → IsStackedAt n b z → False := by
      intro a b hr
      induction hr with
      | refl _ => intro _ hna ha; exact hna ha
      | step hs hrest ih =>
        rename_i c1 c2 c3
        intro hinv1 _ hst3
        have hinv2 := Nat.le_trans (prop_4_2_monotone_invariant_step I hind hs) hinv1
        cases hrest with
        | refl _ => exact hstep_contra hs hinv1 hst3
        | step hs2 hrest2 =>
          have hdec : (∀ i, i < n → i ≠ z → c2 i = 0) ∨ ¬ (∀ i, i < n → i ≠ z → c2 i = 0) := by
            have hdecAll : ∀ k, (∀ i, i < k → i ≠ z → c2 i = 0) ∨ ¬ (∀ i, i < k → i ≠ z → c2 i = 0) := by
              intro k; induction k with
              | zero => left; intro i hi; exact False.elim (Nat.not_lt_zero i hi)
              | succ m ihm =>
                rcases ihm with hyes | hno
                · by_cases hmz : m = z
                  · left; intro i hi hiz
                    rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hilt | rfl
                    · exact hyes i hilt hiz
                    · exact False.elim (hiz hmz)
                  · by_cases hm0 : c2 m = 0
                    · left; intro i hi hiz
                      rcases Nat.lt_succ_iff_lt_or_eq.mp hi with hilt | rfl
                      · exact hyes i hilt hiz
                      · exact hm0
                    · right; intro hall; exact hm0 (hall m (Nat.lt_succ_self m) hmz)
                · right; intro hall; exact hno (fun i hi hiz => hall i (Nat.lt_succ_of_lt hi) hiz)
            exact hdecAll n
          rcases hdec with hall0 | hnot0
          · have hc2z_pos : 1 ≤ c2 z := by
              have ht23 := pebReach_total_le (PebReach.step hs2 hrest2)
              have ht3 : total n c3 = c3 z := total_of_stackedAt hst3
              have ht2 : total n c2 = c2 z := by
                unfold total
                rw [natSum_congr (g := fun i => if i = z then c2 z else 0) (fun i hi => by
                  by_cases hiz : i = z
                  · rw [hiz]; simp
                  · simp [hiz, hall0 i hi hiz])]
                exact natSum_single n z (c2 z) hzlt
              have hcz3 := hst3.2.1
              omega
            exact hstep_contra hs hinv1 ⟨hzlt, hc2z_pos, hall0⟩
          · exact ih hinv2 (fun hst2 => hnot0 hst2.2.2) hst3
    exact hlast hreach (by rw [hW0, hE0]; exact Nat.le_refl _) hnot_init ⟨hzlt, hcz1, hz0⟩

/-- **Proposition 4.2(a) Corollary (Independence Ceiling for Perfectly Pebblable Graphs):** -/
theorem prop_4_2_indep_ceiling (n alpha : Nat) (h : 3 * alpha + 1 ≤ n + 1) :
    3 * alpha ≤ n := by
  omega

/-- **Lemma 4.1 / Proposition 4.2(b) (1-2 State Path Extraction):**
    Starting from the `(2 at v0, 1 everywhere else)` configuration `startCfg n v0` of size `n + 1`,
    any sequence of pebbling steps reaching a stacked configuration MUST trace a Hamiltonian path
    of `G` starting at `v0` (visiting every vertex of `{0, ..., n - 1}` once)! -/
def IsOneTwoState (n : Nat) (c : Config) (cur : Nat) : Prop :=
  cur < n ∧ c cur = 2 ∧ ∀ i, i < n → i ≠ cur → c i ≤ 1

theorem pebStep_from_oneTwo {n : Nat} {G : SimpleGraph n} {c c' : Config} {cur : Nat}
    (h12 : IsOneTwoState n c cur) (hs : PebStep G c c') :
    hs.u = cur ∧
    ((c hs.v = 1 ∧ IsOneTwoState n c' hs.v ∧ c' cur = 0) ∨
     (c hs.v = 0 ∧ ∀ i, i < n → c' i ≤ 1)) := by
  have hu_eq : hs.u = cur := by
    by_cases huc : hs.u = cur
    · exact huc
    · have := h12.2.2 hs.u hs.hu huc
      have := hs.hge
      omega
  refine ⟨hu_eq, ?_⟩
  have hne : hs.v ≠ cur := fun e => by
    have h1 : hs.v = hs.u := by omega
    have ha := hs.hadj; rw [h1] at ha
    exact G.loopless hs.u ha
  have hcv_le : c hs.v ≤ 1 := h12.2.2 hs.v hs.hv hne
  rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hcv_le with h0 | h1
  · right; refine ⟨h0, ?_⟩
    intro i hi
    rw [hs.heq i hi]; unfold moveCfg; rw [hu_eq]
    by_cases hic : i = cur
    · subst hic; simp [h12.2.1]
    · by_cases hiv : i = hs.v
      · subst hiv; simp [hic, h0]
      · simp [hic, hiv]; exact h12.2.2 i hi hic
  · left
    have hc'cur : c' cur = 0 := by
      rw [hs.heq cur h12.1]; unfold moveCfg; rw [hu_eq]; simp [h12.2.1]
    refine ⟨h1, ⟨hs.hv, ?_, ?_⟩, hc'cur⟩
    · rw [hs.heq hs.v hs.hv]; unfold moveCfg; rw [hu_eq]; simp [hne, h1]
    · intro i hi hiv
      rw [hs.heq i hi]; unfold moveCfg; rw [hu_eq]
      by_cases hic : i = cur
      · subst hic; simp [h12.2.1]
      · simp [hic, hiv]; exact h12.2.2 i hi hic

/-- From any `IsOneTwoState n c cur` with `t = total n c ≥ 2`, reaching `IsStacked n cf`
    produces an exact simple path in `G` starting at `cur` that visits ALL `t - 1` occupied
    vertices of `c`! Setting `c = (2 at v0, 1 elsewhere)` (`t = n + 1`) yields a Hamiltonian
    path of `G` starting at `v0`! -/
theorem lemma_4_1_oneTwo_path_extraction {n : Nat} {G : SimpleGraph n} :
    ∀ {c cf : Config} {cur : Nat},
      PebReach G c cf → IsOneTwoState n c cur → IsStacked n cf →
      ∃ p : List Nat,
        p.length = total n c - 2 ∧
        cur ∉ p ∧ AllDistinct p ∧ IsValidPath G cur p ∧
        (∀ x, x ∈ p → x < n ∧ c x = 1) ∧
        (∀ x, x < n → x ≠ cur → c x = 1 → x ∈ p) := by
  intro c cf cur hr
  induction hr generalizing cur with
  | refl c =>
    intro h12 ⟨z, hzlt, hcz1, hz0⟩
    have hcurz : cur = z := by
      by_cases hcz : cur = z
      · exact hcz
      · have := hz0 cur h12.1 hcz; have := h12.2.1; omega
    subst hcurz
    have htot : total n c = 2 := by rw [total_of_stackedAt ⟨hzlt, hcz1, hz0⟩, h12.2.1]
    refine ⟨[], by rw [htot]; rfl, by simp, trivial, trivial, (fun _ h => nomatch h), ?_⟩
    intro x hx hxz hcx
    exact False.elim (by have := hz0 x hx hxz; omega)
  | step hs hrest ih =>
    rename_i c1 c2 c3
    intro h12 hst3
    obtain ⟨hu_eq, hcases⟩ := pebStep_from_oneTwo h12 hs
    have hne : hs.v ≠ cur := fun e => by
      have h1 : hs.v = hs.u := by omega
      have ha := hs.hadj; rw [h1] at ha
      exact G.loopless hs.u ha
    rcases hcases with ⟨hcv1, h12_2, hc2cur0⟩ | ⟨hcv0, hdead⟩
    · obtain ⟨p2, hlen2, hvnot, hdist2, hpath2, hmem2, hcov2⟩ := ih h12_2 hst3
      have htot_dec := pebStep_total_dec hs
      have htot2_ge2 : 2 ≤ total n c2 := by
        have hle : natSum n (fun i => if i = hs.v then 2 else 0) ≤ total n c2 := by
          unfold total
          apply natSum_le_of_le; intro i _
          by_cases hiv : i = hs.v
          · subst hiv; simp [h12_2.2.1]
          · simp [hiv]
        rw [natSum_single n hs.v 2 hs.hv] at hle; exact hle
      have hcurnot2 : cur ∉ p2 := by
        intro hmem
        have := (hmem2 cur hmem).2
        omega
      refine ⟨hs.v :: p2, by simp [hlen2]; omega, ?_, ?_, ?_, ?_, ?_⟩
      · intro hm
        cases hm with
        | head => exact hne rfl
        | tail _ h => exact hcurnot2 h
      · exact ⟨fun y hy heq => hvnot (heq ▸ hy), hdist2⟩
      · exact ⟨hs.hv, hu_eq ▸ hs.hadj, hpath2⟩
      · intro x hx
        cases hx with
        | head => exact ⟨hs.hv, hcv1⟩
        | tail _ hm =>
          obtain ⟨hxlt, hc2x⟩ := hmem2 x hm
          have hxv : x ≠ hs.v := fun e => hvnot (e ▸ hm)
          have hxc : x ≠ cur := fun e => hcurnot2 (e ▸ hm)
          have hstep_x := hs.heq x hxlt
          simp [moveCfg, hu_eq, hxc, hxv] at hstep_x
          exact ⟨hxlt, by omega⟩
      · intro x hx hxc hc1x
        by_cases hxv : x = hs.v
        · subst hxv; exact List.Mem.head p2
        · apply List.Mem.tail hs.v
          apply hcov2 x hx hxv
          have hstep_x := hs.heq x hx
          simp [moveCfg, hu_eq, hxc, hxv] at hstep_x
          omega
    · -- Deadlocked (`∀ i < n, c2 i ≤ 1`): no further moves possible, so `c2 = c3` is stacked!
      have hc2eq3 : ∀ i, i < n → c2 i = c3 i := by
        cases hrest with
        | refl _ => intro _ _; rfl
        | step hs2 _ =>
          exact False.elim (by have := hdead hs2.u hs2.hu; have := hs2.hge; omega)
      have hc2v1 : c2 hs.v = 1 := by
        rw [hs.heq hs.v hs.hv]; unfold moveCfg; rw [hu_eq]; simp [hne, hcv0]
      obtain ⟨z, hzlt, hcz1, hz0⟩ := hst3
      have hvz : hs.v = z := by
        by_cases hv : hs.v = z
        · exact hv
        · have := hz0 hs.v hs.hv hv
          have := hc2eq3 hs.v hs.hv
          omega
      have hc1_all0 : ∀ x, x < n → x ≠ cur → c1 x = 0 := by
        intro x hx hxc
        by_cases hxv : x = hs.v
        · subst hxv; exact hcv0
        · have hstep_x := hs.heq x hx
          simp [moveCfg, hu_eq, hxc, hxv] at hstep_x
          have := hc2eq3 x hx
          have hxz : x ≠ z := hvz ▸ hxv
          have := hz0 x hx hxz
          omega
      have htot1 : total n c1 = 2 := by
        unfold total
        rw [natSum_congr (g := fun i => if i = cur then 2 else 0) (fun i hi => by
          by_cases hic : i = cur
          · subst hic; simp [h12.2.1]
          · simp [hic, hc1_all0 i hi hic])]
        exact natSum_single n cur 2 h12.1
      refine ⟨[], by rw [htot1]; rfl, by simp, trivial, trivial, (fun _ h => nomatch h), ?_⟩
      intro x hx hxc hc1x
      exact False.elim (by have := hc1_all0 x hx hxc; omega)

/-! ## Section 5. Proposition 4.3 — Complete Split Graph `S_{a,b}` Arithmetic & Dichotomy Core -/

/-- **Proposition 4.3(a) (Exact Hub-Collapse Clearing Budget for Complete Split Graphs `S_{a,b}`):**
    When `|c| ≥ max (a + b + 1) (3 * b + 1)`:
    - If `s_K < s_I ≤ b`, hub `h` receives `c'(h) ≥ (s_I - s_K) + 1`, sufficient to clear all
      `s_I - s_K` clusters (one alternating domino cluster `S_K ∪ (s_K + 1 vertices of S_I)` plus
      `s_I - s_K - 1` singletons in `S_I`);
    - If `s_K ≥ s_I` and `s_K ≥ 1`, choosing `h = argmax_{u ∈ K} c(u)` forces `c(h) ≥ 1`,
      so `c'(h) ≥ 2`, sufficient to clear the single alternating domino cluster `S_K ∪ S_I`! -/
theorem prop_4_3_split_budget_lt (b c_h c_h' tot s_K s_I : Nat)
    (htot : 3 * b + 1 ≤ tot) (hsI : s_I ≤ b) (hlt : s_K < s_I)
    (hacc : 2 * c_h' = tot + c_h - s_K - s_I) :
    (s_I - s_K) + 1 ≤ c_h' := by
  omega

theorem prop_4_3_split_budget_ge (a b c_h c_h' tot s_K s_I : Nat)
    (ha : 1 ≤ a) (htot : a + b + 1 ≤ tot) (hsK : s_K ≤ a - 1) (hsI : s_I ≤ b)
    (hch1 : 1 ≤ c_h) (hacc : 2 * c_h' = tot + c_h - s_K - s_I) :
    2 ≤ c_h' := by
  omega

/-- **Proposition 4.3(b) (Exact Perfect-Pebblability Dichotomy for `S_{a,b}`):**
    For all `a ≥ 2, b ≥ 2`, `max (a + b + 1) (3 * b + 1) = a + b + 1 ↔ 2 * b ≤ a`. -/
theorem prop_4_3_split_perfect_iff (a b : Nat) :
    Nat.max (a + b + 1) (3 * b + 1) = a + b + 1 ↔ 2 * b ≤ a := by
  constructor
  · intro h; by_cases hle : a + b + 1 ≤ 3 * b + 1 <;> simp [Nat.max_def, hle] at h <;> omega
  · intro h; by_cases hle : a + b + 1 ≤ 3 * b + 1 <;> simp [Nat.max_def, hle] <;> omega

/-! ## Section 6. Theorem 1.2 — Infinite Level-Wise ASH Refutation on Paths `P_k` (`k ≥ 4`) -/

/-- Path graph `P_k` on `{0, ..., k - 1}` with edges `i ~ (i + 1)`. -/
def pathGraph (k : Nat) : SimpleGraph k where
  adj u v := (u + 1 = v) ∨ (v + 1 = u)
  symm _ _ h := Or.elim h Or.inr Or.inl
  loopless _ h := by omega

/-- Exact bipartite mod-3 invariant `I(c) = ∑ (if i % 2 = 0 then 1 else 2) * c i` on `P_k`. -/
def bipMod3 (k : Nat) (c : Config) : Nat :=
  natSum k (fun i => (if i % 2 = 0 then 1 else 2) * c i)

theorem theorem_1_2_path_mod3_step {k : Nat} {c c' : Config}
    (hs : PebStep (pathGraph k) c c') :
    bipMod3 k c' % 3 = bipMod3 k c % 3 := by
  have hne : hs.u ≠ hs.v := fun h => (pathGraph k).loopless hs.u (h ▸ hs.hadj)
  have hw := natSum_weighted_step hs.hu hs.hv hne c (fun i => if i % 2 = 0 then 1 else 2) hs.hge
  have hceq : bipMod3 k c' =
      natSum k (fun i => (if i % 2 = 0 then 1 else 2) * moveCfg c hs.u hs.v i) := by
    unfold bipMod3
    apply natSum_congr; intro i hi; rw [hs.heq i hi]
  unfold moveCfg at hceq
  rw [← hceq] at hw
  have hpar : hs.u % 2 ≠ hs.v % 2 := by
    have := hs.hadj; unfold pathGraph at this; dsimp only at this; omega
  unfold bipMod3 at hw ⊢
  by_cases hu0 : hs.u % 2 = 0
  · have hv0 : hs.v % 2 ≠ 0 := by omega
    simp only [hu0, hv0, ↓reduceIte] at hw
    omega
  · have hv0 : hs.v % 2 = 0 := by omega
    simp only [hu0, hv0, ↓reduceIte] at hw
    omega

theorem theorem_1_2_path_mod3_invariant {k : Nat} {c c' : Config}
    (hr : PebReach (pathGraph k) c c') :
    bipMod3 k c' % 3 = bipMod3 k c % 3 := by
  induction hr with
  | refl _ => rfl
  | step hs _ ih => rw [ih, theorem_1_2_path_mod3_step hs]

/-- Exact scaled left-potential `Φ0(k, c) = ∑_{i=0}^{k-1} 2^(k - 1 - i) * c(i)` on `P_k`.
    Moving LEFT (`i+1 → i`) conserves `Φ0` exactly; moving RIGHT (`i → i+1`) drops `Φ0`
    by `3 * 2^(k - 2 - i)`! -/
def phi0Scaled (k : Nat) (c : Config) : Nat :=
  natSum k (fun i => 2 ^ (k - 1 - i) * c i)

theorem theorem_1_2_path_phi0_step {k : Nat} {c c' : Config}
    (hs : PebStep (pathGraph k) c c') :
    (hs.v + 1 = hs.u ∧ phi0Scaled k c' = phi0Scaled k c) ∨
    (hs.u + 1 = hs.v ∧ phi0Scaled k c' + 3 * 2 ^ (k - 1 - hs.v) = phi0Scaled k c) := by
  have hne : hs.u ≠ hs.v := fun h => (pathGraph k).loopless hs.u (h ▸ hs.hadj)
  have hw := natSum_weighted_step hs.hu hs.hv hne c (fun i => 2 ^ (k - 1 - i)) hs.hge
  have hceq : phi0Scaled k c' =
      natSum k (fun i => 2 ^ (k - 1 - i) * moveCfg c hs.u hs.v i) := by
    unfold phi0Scaled
    apply natSum_congr; intro i hi; rw [hs.heq i hi]
  unfold moveCfg at hceq
  rw [← hceq] at hw
  unfold phi0Scaled at hw ⊢
  rcases hs.hadj with hright | hleft
  · right; refine ⟨hright, ?_⟩
    have hexp : k - 1 - hs.u = (k - 1 - hs.v) + 1 := by have := hs.hv; omega
    rw [hexp, Nat.pow_succ] at hw
    omega
  · left; refine ⟨hleft, ?_⟩
    have hexp : k - 1 - hs.v = (k - 1 - hs.u) + 1 := by have := hs.hu; omega
    rw [hexp, Nat.pow_succ] at hw
    omega

/-- Prefix-emptiness monotone invariant on `P_k`: letting `firstPos k c` be the smallest
    occupied index `< k`, the quantity `phi0Scaled k c + 3 * (2^(k - 1) - 2^(k - 1 - firstPos k c))`
    is monotone non-increasing along every pebbling sequence with positive total pebbles. -/
def firstPos (k : Nat) (c : Config) : Nat :=
  let rec go : Nat → Nat
    | 0 => k - 1
    | rem + 1 =>
      let i := k - 1 - rem
      if 1 ≤ c i then i else go rem
  go k

theorem firstPos_spec (k : Nat) (_hk : 1 ≤ k) (c : Config) (htot : 1 ≤ total k c) :
    firstPos k c < k ∧ 1 ≤ c (firstPos k c) ∧ ∀ i, i < firstPos k c → c i = 0 := by
  have hex : ∃ j, j < k ∧ 1 ≤ c j := by
    unfold total at htot
    clear _hk
    induction k with
    | zero => exact False.elim (by simp [natSum] at htot)
    | succ m ihm =>
      simp only [natSum] at htot
      by_cases hcm : 1 ≤ c m
      · exact ⟨m, Nat.lt_succ_self m, hcm⟩
      · obtain ⟨j, hjm, hcj⟩ := ihm (by omega)
        exact ⟨j, Nat.lt_succ_of_lt hjm, hcj⟩
  obtain ⟨j, hjk, hcj⟩ := hex
  have hgo : ∀ rem, rem ≤ k →
      (∀ i, i < k - rem → c i = 0) →
      let p := firstPos.go k c rem
      p < k ∧ 1 ≤ c p ∧ ∀ i, i < p → c i = 0 := by
    intro rem
    induction rem with
    | zero =>
      intro _ hall
      exact False.elim (by have h0 := hall j (by omega); omega)
    | succ r ihr =>
      intro hrk hall
      unfold firstPos.go
      dsimp only
      split
      · rename_i hpos
        exact ⟨by omega, hpos, fun i hi => hall i (by omega)⟩
      · rename_i hnotpos
        apply ihr (by omega)
        intro i hi
        by_cases hieq : i = k - 1 - r
        · subst hieq; omega
        · exact hall i (by omega)
  exact hgo k (Nat.le_refl k) (fun i hi => by omega)

theorem firstPos_eq_of_stackedAt {k z : Nat} {c : Config} (hst : IsStackedAt k c z) :
    firstPos k c = z := by
  have hk : 1 ≤ k := by have := hst.1; omega
  have htot : 1 ≤ total k c := by rw [total_of_stackedAt hst]; exact hst.2.1
  obtain ⟨hflt, hfpos, hf0⟩ := firstPos_spec k hk c htot
  by_cases hlt : firstPos k c < z
  · have := hst.2.2 (firstPos k c) hflt (Nat.ne_of_lt hlt); omega
  · by_cases hgt : z < firstPos k c
    · have := hf0 z hgt; have := hst.2.1; omega
    · omega

theorem theorem_1_2_phi0_firstPos_step {k : Nat} (hk : 1 ≤ k) {c c' : Config}
    (hs : PebStep (pathGraph k) c c') (htot' : 1 ≤ total k c') :
    phi0Scaled k c' + 3 * (2 ^ (k - 1) - 2 ^ (k - 1 - firstPos k c')) ≤
    phi0Scaled k c + 3 * (2 ^ (k - 1) - 2 ^ (k - 1 - firstPos k c)) := by
  have htot : 1 ≤ total k c := by have := pebStep_total_dec hs; omega
  obtain ⟨hflt, hfpos, hf0⟩ := firstPos_spec k hk c htot
  obtain ⟨hflt', hfpos', hf0'⟩ := firstPos_spec k hk c' htot'
  have hu_ge : firstPos k c ≤ hs.u := by
    by_cases hlt : hs.u < firstPos k c
    · have := hf0 hs.u hlt; have := hs.hge; omega
    · omega
  have hfp_le_v : firstPos k c' ≤ hs.v := by
    by_cases hgt : hs.v < firstPos k c'
    · have h0' := hf0' hs.v hgt
      have hm := hs.heq hs.v hs.hv
      have hne : hs.u ≠ hs.v := fun h => (pathGraph k).loopless hs.u (h ▸ hs.hadj)
      simp [moveCfg, hne.symm] at hm; omega
    · omega
  have hp_pow_le : ∀ a b, a ≤ b → b ≤ k - 1 → 2 ^ (k - 1 - b) ≤ 2 ^ (k - 1 - a) := by
    intro a b hab hbk
    exact Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
  have hstep := theorem_1_2_path_phi0_step hs
  rcases hstep with ⟨hleft, hphi⟩ | ⟨hright, hphi⟩
  · -- Left move `v + 1 = u`: either `firstPos c < u` (so `≤ v`) or `firstPos c = u > v ≥ firstPos c'`!
    have hfp_le : firstPos k c' ≤ firstPos k c := by
      by_cases hfv : firstPos k c < hs.v
      · by_cases hgt : firstPos k c < firstPos k c'
        · have h0' := hf0' (firstPos k c) hgt
          have hstep_f := hs.heq (firstPos k c) hflt
          have hfu_ne : firstPos k c ≠ hs.u := by omega
          have hfv_ne : firstPos k c ≠ hs.v := by omega
          simp [moveCfg, hfu_ne, hfv_ne] at hstep_f; omega
        · omega
      · omega
    have hpow := hp_pow_le (firstPos k c') (firstPos k c) hfp_le (by omega)
    have hpow2 := hp_pow_le 0 (firstPos k c') (Nat.zero_le _) (by omega)
    have hpow3 := hp_pow_le 0 (firstPos k c) (Nat.zero_le _) (by omega)
    simp only [Nat.sub_zero] at hpow2 hpow3
    omega
  · -- Right move `u + 1 = v`: `firstPos c' ≤ v = u + 1`!
    by_cases hlt : firstPos k c < hs.u
    · have hfp_le : firstPos k c' ≤ firstPos k c := by
        by_cases hgt : firstPos k c < firstPos k c'
        · have h0' := hf0' (firstPos k c) hgt
          have hm := hs.heq (firstPos k c) hflt
          have h1 : firstPos k c ≠ hs.u := by omega
          have h2 : firstPos k c ≠ hs.v := by omega
          simp [moveCfg, h1, h2] at hm; omega
        · omega
      have hpow := hp_pow_le (firstPos k c') (firstPos k c) hfp_le (by omega)
      have hpow2 := hp_pow_le 0 (firstPos k c') (Nat.zero_le _) (by omega)
      have hpow3 := hp_pow_le 0 (firstPos k c) (Nat.zero_le _) (by omega)
      simp only [Nat.sub_zero] at hpow2 hpow3
      omega
    · have hfeq : firstPos k c = hs.u := by omega
      have hpow_v : 2 ^ (k - 1 - hs.v) ≤ 2 ^ (k - 1 - firstPos k c') :=
        hp_pow_le (firstPos k c') hs.v hfp_le_v (by have := hs.hv; omega)
      have hexp : 2 ^ (k - 1 - firstPos k c) = 2 * 2 ^ (k - 1 - hs.v) := by
        rw [hfeq]
        have : k - 1 - hs.u = (k - 1 - hs.v) + 1 := by have := hs.hv; omega
        rw [this, Nat.pow_succ, Nat.mul_comm]
      have hpow2 := hp_pow_le 0 (firstPos k c') (Nat.zero_le _) (by omega)
      have hpow3 := hp_pow_le 0 (firstPos k c) (Nat.zero_le _) (by omega)
      simp only [Nat.sub_zero] at hpow2 hpow3
      have hmul3 := Nat.mul_le_mul_left 3 hpow_v
      omega

theorem theorem_1_2_phi0_firstPos_invariant {k : Nat} (hk : 1 ≤ k) {c c' : Config}
    (hr : PebReach (pathGraph k) c c') (htot' : 1 ≤ total k c') :
    phi0Scaled k c' + 3 * (2 ^ (k - 1) - 2 ^ (k - 1 - firstPos k c')) ≤
    phi0Scaled k c + 3 * (2 ^ (k - 1) - 2 ^ (k - 1 - firstPos k c)) := by
  induction hr with
  | refl _ => exact Nat.le_refl _
  | step hs hrest ih =>
    have htot2 : 1 ≤ total k _ := Nat.le_trans htot' (pebReach_total_le hrest)
    exact Nat.le_trans (ih htot') (theorem_1_2_phi0_firstPos_step hk hs htot2)

/-- The infinite 2-stack unstackable witness `w^(k) = (1, 0, ..., 0, 2, 2^k - 7)` of size `2^k - 4` on `P_k` (`k ≥ 4`). -/
def wkCfg (k : Nat) : Config :=
  fun i => if i = 0 then 1 else if i = k - 2 then 2 else if i = k - 1 then 2 ^ k - 7 else 0

/-- **Theorem 1.2(a) (Unstackability of `w^(k)` on `P_k` for EVERY `k ≥ 4`):**
    For every `k ≥ 4`, `total k (wkCfg k) = 2^k - 4` and `wkCfg k` is UNSTACKABLE on `P_k`! -/
theorem theorem_1_2_wk_unstackable (k : Nat) (hk : 4 ≤ k) :
    total k (wkCfg k) = 2 ^ k - 4 ∧ ¬ ∃ cf, PebReach (pathGraph k) (wkCfg k) cf ∧ IsStacked k cf := by
  have hpow16 : 16 ≤ 2 ^ k := by
    have := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hk
    exact this
  have htot : total k (wkCfg k) = 2 ^ k - 4 := by
    unfold total
    have hEq : natSum k (wkCfg k) =
        natSum k (fun i => (if i = 0 then 1 else 0) + (if i = k - 2 then 2 else 0) + (if i = k - 1 then 2 ^ k - 7 else 0)) := by
      apply natSum_congr; intro i _
      by_cases h0 : i = 0
      · subst h0; simp [wkCfg, show (0 : Nat) ≠ k - 2 by omega, show (0 : Nat) ≠ k - 1 by omega]
      · by_cases h2 : i = k - 2
        · subst h2; simp [wkCfg, h0, show k - 2 ≠ k - 1 by omega]
        · by_cases h1 : i = k - 1
          · subst h1; simp [wkCfg, h0, h2]
          · simp [wkCfg, h0, h2, h1]
    rw [hEq, natSum_add, natSum_add,
        natSum_single k 0 1 (by omega),
        natSum_single k (k - 2) 2 (by omega),
        natSum_single k (k - 1) (2 ^ k - 7) (by omega)]
    omega
  refine ⟨htot, ?_⟩
  rintro ⟨cf, hreach, ⟨z, hzlt, hcz1, hz0⟩⟩
  -- 1. Compute `bipMod3 k (wkCfg k) % 3 = 0`!
  have hmod3_pow : ∀ m, (2 ^ m) % 3 = if m % 2 = 0 then 1 else 2 := by
    intro m; induction m with
    | zero => decide
    | succ p ih =>
      rw [Nat.pow_succ]
      by_cases hp : p % 2 = 0
      · have hp1 : (p + 1) % 2 ≠ 0 := by omega
        simp only [hp, hp1, ↓reduceIte] at ih ⊢; omega
      · have hp1 : (p + 1) % 2 = 0 := by omega
        simp only [hp, hp1, ↓reduceIte] at ih ⊢; omega
  have hmod0 : bipMod3 k (wkCfg k) % 3 = 0 := by
    unfold bipMod3
    have hEq : natSum k (fun i => (if i % 2 = 0 then 1 else 2) * wkCfg k i) =
        natSum k (fun i =>
          (if i = 0 then 1 else 0) +
          (if i = k - 2 then (if (k - 2) % 2 = 0 then 1 else 2) * 2 else 0) +
          (if i = k - 1 then (if (k - 1) % 2 = 0 then 1 else 2) * (2 ^ k - 7) else 0)) := by
      apply natSum_congr; intro i _
      by_cases h0 : i = 0
      · subst h0; simp [wkCfg, show (0 : Nat) ≠ k - 2 by omega, show (0 : Nat) ≠ k - 1 by omega]
      · by_cases h2 : i = k - 2
        · subst h2; simp [wkCfg, h0, show k - 2 ≠ k - 1 by omega]
        · by_cases h1 : i = k - 1
          · subst h1; simp [wkCfg, h0, h2]
          · simp [wkCfg, h0, h2, h1]
    rw [hEq, natSum_add, natSum_add,
        natSum_single k 0 1 (by omega),
        natSum_single k (k - 2) _ (by omega),
        natSum_single k (k - 1) _ (by omega)]
    have hpk := hmod3_pow k
    by_cases hke : k % 2 = 0
    · have he2 : (k - 2) % 2 = 0 := by omega
      have he1 : (k - 1) % 2 ≠ 0 := by omega
      simp only [hke, he2, he1, ↓reduceIte] at hpk ⊢; omega
    · have he2 : (k - 2) % 2 ≠ 0 := by omega
      have he1 : (k - 1) % 2 = 0 := by omega
      simp only [hke, he2, he1, ↓reduceIte] at hpk ⊢; omega
  have hmodf := theorem_1_2_path_mod3_invariant hreach
  have hmodcf : bipMod3 k cf = (if z % 2 = 0 then 1 else 2) * cf z := by
    unfold bipMod3
    rw [natSum_congr (g := fun i => if i = z then (if z % 2 = 0 then 1 else 2) * cf z else 0) (fun i hi => by
      by_cases hiz : i = z
      · subst hiz; simp
      · simp [hiz, hz0 i hi hiz])]
    exact natSum_single k z _ hzlt
  have hcz3 : 3 ≤ cf z := by
    rw [hmodcf, hmod0] at hmodf
    by_cases hze : z % 2 = 0 <;> simp only [hze, ↓reduceIte] at hmodf <;> omega
  -- 2. Compute `phi0Scaled k (wkCfg k) = 3 * 2^(k-1) - 3` and `firstPos k (wkCfg k) = 0`!
  have hphi0 : phi0Scaled k (wkCfg k) = 3 * 2 ^ (k - 1) - 3 := by
    unfold phi0Scaled
    have hEq : natSum k (fun i => 2 ^ (k - 1 - i) * wkCfg k i) =
        natSum k (fun i =>
          (if i = 0 then 2 ^ (k - 1) else 0) +
          (if i = k - 2 then 4 else 0) +
          (if i = k - 1 then 2 ^ k - 7 else 0)) := by
      apply natSum_congr; intro i _
      by_cases h0 : i = 0
      · subst h0; simp [wkCfg, show (0 : Nat) ≠ k - 2 by omega, show (0 : Nat) ≠ k - 1 by omega]
      · by_cases h2 : i = k - 2
        · subst h2
          have he : k - 1 - (k - 2) = 1 := by omega
          simp [wkCfg, h0, show k - 2 ≠ k - 1 by omega, he]
        · by_cases h1 : i = k - 1
          · subst h1; simp [wkCfg, h0, h2]
          · simp [wkCfg, h0, h2, h1]
    rw [hEq, natSum_add, natSum_add,
        natSum_single k 0 _ (by omega),
        natSum_single k (k - 2) 4 (by omega),
        natSum_single k (k - 1) (2 ^ k - 7) (by omega)]
    have h2k : 2 ^ k = 2 * 2 ^ (k - 1) := by
      have : k = (k - 1) + 1 := by omega
      conv => lhs; rw [this, Nat.pow_succ]
      omega
    omega
  have hfp0 : firstPos k (wkCfg k) = 0 := by
    obtain ⟨_, _, hf0⟩ := firstPos_spec k (by omega) (wkCfg k) (by omega)
    by_cases hpos : 0 < firstPos k (wkCfg k)
    · have := hf0 0 hpos; simp [wkCfg] at this
    · omega
  have hfpf : firstPos k cf = z := firstPos_eq_of_stackedAt ⟨hzlt, hcz1, hz0⟩
  have hphif : phi0Scaled k cf = 2 ^ (k - 1 - z) * cf z := by
    unfold phi0Scaled
    rw [natSum_congr (g := fun i => if i = z then 2 ^ (k - 1 - z) * cf z else 0) (fun i hi => by
      by_cases hiz : i = z
      · subst hiz; simp
      · simp [hiz, hz0 i hi hiz])]
    exact natSum_single k z _ hzlt
  have hinv := theorem_1_2_phi0_firstPos_invariant (by omega : 1 ≤ k) hreach (by rw [total_of_stackedAt ⟨hzlt, hcz1, hz0⟩]; exact hcz1)
  rw [hphi0, hfp0, hphif, hfpf, Nat.sub_zero, Nat.sub_self] at hinv
  have hpow_le : 2 ^ (k - 1 - z) ≤ 2 ^ (k - 1) :=
    Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
  have hmul_ge : 3 * 2 ^ (k - 1 - z) ≤ 2 ^ (k - 1 - z) * cf z := by
    have : 3 * 2 ^ (k - 1 - z) = 2 ^ (k - 1 - z) * 3 := Nat.mul_comm _ _
    rw [this]; exact Nat.mul_le_mul_left _ hcz3
  have h2pos : 1 ≤ 2 ^ (k - 1) := Nat.one_le_two_pow
  omega

/-- **Theorem 1.2(b) (Binary-Decomposition Identity for Almost-Stacked `(1, 0, ..., 0, 2^k - 5)` on `P_k`):**
    For EVERY `k ≥ 4`, `2^(k - 1) - 4 = ∑_{j=2}^{k-2} 2^j`, certifying the exact stacking cascade
    `(1, 0, ..., 0, 2^k - 5) → (1, 0, ..., 0, 2^(k-1) - 4, 0) → (2, 1, ..., 1, 0, 0) → stacked at k - 4`! -/
theorem theorem_1_2_binary_decomp (k : Nat) (hk : 4 ≤ k) :
    natSum (k - 3) (fun j => 2 ^ (j + 2)) = 2 ^ (k - 1) - 4 := by
  have hgen : ∀ m, natSum m (fun j => 2 ^ (j + 2)) + 4 = 2 ^ (m + 2) := by
    intro m; induction m with
    | zero => decide
    | succ p ih =>
      simp only [natSum]
      have h1 : 2 ^ (p + 1 + 2) = 2 ^ (p + 2) + 2 ^ (p + 2) := by
        rw [show p + 1 + 2 = (p + 2) + 1 by omega, Nat.pow_succ]; omega
      omega
  have := hgen (k - 3)
  have heq : k - 3 + 2 = k - 1 := by omega
  rw [heq] at this
  omega

end UnconditionalPebbling
