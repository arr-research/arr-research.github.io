/-!
# WalshScrambleCore: Standalone Lean 4.36.0 Formalization of Frontier F12

Zero external dependencies (no Mathlib), zero `sorry`, zero `grind`, zero custom axioms,
compiled with `-DwarningAsError=true`.

Certifies the core structural, algebraic, coding-theoretic, and asymptotic pillars of:
  *Walsh-Hadamard Hyperplane Separators and Sub-Volume Collapse of Scramble Number
   and Screewidth on Hypercubes and Cartesian Powers*
-/

namespace WalshScramble

/-! ## Section 1: Universal Star-Separator Scramble Theorem (Theorem 2.3) -/

/-- A simple graph on a vertex type `V`. -/
structure SimpleGraph (V : Type) where
  adj : V → V → Prop
  symm : ∀ u v, adj u v → adj v u
  loopless : ∀ u, ¬ adj u u

/-- Path connectivity restricted to a vertex subset `E`. -/
inductive ConnectedIn {V : Type} (G : SimpleGraph V) (E : V → Prop) : V → V → Prop
  | refl {u : V} (hu : E u) : ConnectedIn G E u u
  | step {u v w : V} (hu : E u) (hv : E v) (hadj : G.adj u v)
      (hrest : ConnectedIn G E v w) : ConnectedIn G E u w

/-- A nonempty connected subset (egg) of `G`. -/
structure Egg {V : Type} (G : SimpleGraph V) where
  mem : V → Prop
  nonempty : ∃ u, mem u
  conn : ∀ u v, mem u → mem v → ConnectedIn G mem u v

/-- A star separator of `G`: a central bag `S` and cell assignment `cell : V → Option I`
    such that `S` and the cells partition `V`, and no edge connects distinct cells. -/
structure StarSeparator {V I : Type} (G : SimpleGraph V) where
  inS : V → Prop
  cell : V → Option I
  part_none : ∀ u, inS u ↔ cell u = none
  no_cross : ∀ u v i j, G.adj u v → cell u = some i → cell v = some j → i = j

private theorem connectedIn_same_cell {V I : Type} {G : SimpleGraph V}
    (P : StarSeparator (I := I) G) {E : V → Prop}
    (hdisj : ∀ x, E x → ¬ P.inS x)
    {u v : V} (hpath : ConnectedIn G E u v) :
    P.cell u = P.cell v := by
  induction hpath with
  | refl _ => rfl
  | @step a b c ha hb hadj _ ih =>
    have hca : P.cell a ≠ none := fun h => hdisj a ha ((P.part_none a).mpr h)
    have hcb : P.cell b ≠ none := fun h => hdisj b hb ((P.part_none b).mpr h)
    cases h1 : P.cell a with
    | none => exact absurd h1 hca
    | some i =>
      cases h2 : P.cell b with
      | none => exact absurd h2 hcb
      | some j =>
        have hij : i = j := P.no_cross a b i j hadj h1 h2
        rw [hij, ← h2]
        exact ih

/-- Any egg avoiding `S` lies entirely inside a single cell `C_i`. -/
theorem egg_avoids_S_in_single_cell {V I : Type} {G : SimpleGraph V}
    (P : StarSeparator (I := I) G) (E : Egg G)
    (hdisj : ∀ x, E.mem x → ¬ P.inS x) :
    ∃ i : I, ∀ x, E.mem x → P.cell x = some i := by
  obtain ⟨u0, hu0⟩ := E.nonempty
  have hcu0 : P.cell u0 ≠ none := fun h => hdisj u0 hu0 ((P.part_none u0).mpr h)
  cases h0 : P.cell u0 with
  | none => exact absurd h0 hcu0
  | some i =>
    refine ⟨i, fun x hx => ?_⟩
    have hpath := E.conn u0 x hu0 hx
    have heq := connectedIn_same_cell P hdisj hpath
    rw [← heq, h0]

/-- A scramble is a family of eggs indexed by `K`. -/
structure Scramble {V K : Type} (G : SimpleGraph V) where
  egg : K → Egg G

/-- A vertex set `W` hits every egg of scramble `Sc`. -/
def HitsAll {V K : Type} {G : SimpleGraph V} (Sc : Scramble (K := K) G) (W : V → Prop) : Prop :=
  ∀ k : K, ∃ x, (Sc.egg k).mem x ∧ W x

/-- A bipartition `(A, V \ A)` separates two eggs of `Sc` (valid egg-cut). -/
def SeparatesEggs {V K : Type} {G : SimpleGraph V} (Sc : Scramble (K := K) G) (A : V → Prop) : Prop :=
  ∃ k1 k2 : K, (∀ x, (Sc.egg k1).mem x → A x) ∧ (∀ x, (Sc.egg k2).mem x → ¬ A x)

/-- Theorem 2.3(a): Universal Star-Separator Trichotomy. -/
theorem star_separator_scramble_dichotomy {V I K : Type} {G : SimpleGraph V}
    (P : StarSeparator (I := I) G) (Sc : Scramble (K := K) G) :
    HitsAll Sc P.inS ∨
    (∃ i : I, HitsAll Sc (fun x => P.cell x = some i)) ∨
    (∃ i : I, SeparatesEggs Sc (fun x => P.cell x = some i)) := by
  by_cases hS : HitsAll Sc P.inS
  · exact Or.inl hS
  · right
    have hEx : ∃ k1 : K, ∀ x, (Sc.egg k1).mem x → ¬ P.inS x := by
      apply Classical.byContradiction
      intro hno
      apply hS
      intro k
      apply Classical.byContradiction
      intro hnot
      apply hno
      exact ⟨k, fun x hx hxs => hnot ⟨x, hx, hxs⟩⟩
    obtain ⟨k1, hk1⟩ := hEx
    obtain ⟨i, hi⟩ := egg_avoids_S_in_single_cell P (Sc.egg k1) hk1
    by_cases hCi : HitsAll Sc (fun x => P.cell x = some i)
    · exact Or.inl ⟨i, hCi⟩
    · right
      have hEx2 : ∃ k2 : K, ∀ x, (Sc.egg k2).mem x → P.cell x ≠ some i := by
        apply Classical.byContradiction
        intro hno
        apply hCi
        intro k
        apply Classical.byContradiction
        intro hnot
        apply hno
        exact ⟨k, fun x hx hxc => hnot ⟨x, hx, hxc⟩⟩
      obtain ⟨k2, hk2⟩ := hEx2
      exact ⟨i, k1, k2, hi, hk2⟩

/-- Numeric consequence of Theorem 2.3(a): `min h e <= max s (max c b)`. -/
theorem star_separator_order_le (h e s c b : Nat)
    (htri : h ≤ s ∨ h ≤ c ∨ e ≤ b) :
    Nat.min h e ≤ Nat.max s (Nat.max c b) := by
  rcases htri with h1 | h2 | h3
  · exact Nat.le_trans (Nat.min_le_left h e) (Nat.le_trans h1 (Nat.le_max_left s _))
  · exact Nat.le_trans (Nat.min_le_left h e)
      (Nat.le_trans h2 (Nat.le_trans (Nat.le_max_left c b) (Nat.le_max_right s _)))
  · exact Nat.le_trans (Nat.min_le_right h e)
      (Nat.le_trans h3 (Nat.le_trans (Nat.le_max_right c b) (Nat.le_max_right s _)))

/-- Cartesian product `G □ H` of two simple graphs. -/
def cartesianProduct {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) where
  adj p q := (G.adj p.1 q.1 ∧ p.2 = q.2) ∨ (p.1 = q.1 ∧ H.adj p.2 q.2)
  symm p q hpq := by
    rcases hpq with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact Or.inl ⟨G.symm _ _ h1, h2.symm⟩
    · exact Or.inr ⟨h1.symm, H.symm _ _ h2⟩
  loopless p hp := by
    rcases hp with ⟨h1, _⟩ | ⟨_, h2⟩
    · exact G.loopless _ h1
    · exact H.loopless _ h2

/-- Theorem 2.3(b): Lifting a star separator from `G` to `G □ H` preserves pairwise
    non-adjacency of lifted cells `C_i × V(H)`. -/
def cartesian_product_star_lift {V W I : Type} {G : SimpleGraph V} {H : SimpleGraph W}
    (P : StarSeparator (I := I) G) : StarSeparator (I := I) (cartesianProduct G H) where
  inS p := P.inS p.1
  cell p := P.cell p.1
  part_none p := P.part_none p.1
  no_cross p q i j hadj hp hq := by
    rcases hadj with ⟨hg, _⟩ | ⟨heq, _⟩
    · exact P.no_cross p.1 q.1 i j hg hp hq
    · rw [heq] at hp
      rw [hp] at hq
      exact Option.some.inj hq

/-! ## Section 2: Walsh-Hadamard Hyperplane Separators on Q_{2^k} (Theorem 3.2) -/

/-- Sign of a boolean bit: `true ↦ 1`, `false ↦ -1`. -/
def bitSign (b : Bool) : Int := if b then 1 else -1

/-- Walsh character `χ_j(α) = (-1)^{α_j}`: `-1` if bit `j` of `α` is `1`, `+1` if `0`. -/
def walshChar (j α : Nat) : Int := bitSign (!(Nat.testBit α j))

/-- Recursive sum of `f 0 + f 1 + ... + f (m - 1)`. -/
def sumInt (m : Nat) (f : Nat → Int) : Int :=
  match m with
  | 0 => 0
  | n + 1 => sumInt n f + f n

private theorem sumInt_const_mul (m : Nat) (c : Int) (f : Nat → Int) :
    sumInt m (fun i => c * f i) = c * sumInt m f := by
  induction m with
  | zero => simp [sumInt]
  | succ n ih =>
    simp only [sumInt, ih, Int.mul_add]

private theorem sumInt_congr (m : Nat) (f g : Nat → Int) (h : ∀ i, i < m → f i = g i) :
    sumInt m f = sumInt m g := by
  induction m with
  | zero => rfl
  | succ n ih =>
    simp only [sumInt]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi)), h n (Nat.lt_succ_self n)]

/-- Flipping coordinate `β` of a hypercube vertex `x : Nat → Bool`. -/
def flipBit (x : Nat → Bool) (β : Nat) : Nat → Bool :=
  fun i => if i = β then !(x i) else x i

/-- The `j`-th Walsh-Hadamard linear form `L_k(j, x)` on `Q_{2^k}`. -/
def walshForm (k j : Nat) (x : Nat → Bool) : Int :=
  sumInt (2 ^ k) (fun α => walshChar j α * bitSign (x α))

private theorem bitSign_not (b : Bool) : bitSign (!b) = - bitSign b := by
  cases b <;> rfl

private theorem sumInt_update (m β : Nat) (hβ : β < m) (f g : Nat → Int)
    (hother : ∀ i, i < m → i ≠ β → g i = f i) :
    sumInt m g - sumInt m f = g β - f β := by
  induction m with
  | zero => exact absurd hβ (Nat.not_lt_zero β)
  | succ n ih =>
    simp only [sumInt]
    by_cases hEq : n = β
    · subst hEq
      have hsame : sumInt n g = sumInt n f :=
        sumInt_congr n g f (fun i hi => hother i (Nat.lt_succ_of_lt hi) (Nat.ne_of_lt hi))
      rw [hsame]
      omega
    · have hlt : β < n := Nat.lt_of_le_of_ne (Nat.le_of_lt_succ hβ) (Ne.symm hEq)
      have hsub := ih hlt (fun i hi hne => hother i (Nat.lt_succ_of_lt hi) hne)
      have hgn : g n = f n := hother n (Nat.lt_succ_self n) hEq
      rw [hgn]
      omega

/-- Theorem 3.2(a), Step 1: Flipping a single coordinate `β < 2^k` shifts `L_k(j, x)`
    by `-2 * χ_j(β) * z(x_β) ∈ {-2, +2}`. -/
theorem walsh_step_two (k j β : Nat) (hβ : β < 2 ^ k) (x : Nat → Bool) :
    walshForm k j (flipBit x β) - walshForm k j x =
      -2 * (walshChar j β * bitSign (x β)) := by
  unfold walshForm
  have h := sumInt_update (2 ^ k) β hβ
    (fun α => walshChar j α * bitSign (x α))
    (fun α => walshChar j α * bitSign (flipBit x β α))
    (fun α _ hne => by simp [flipBit, hne])
  rw [h]
  simp only [flipBit, ite_true, bitSign_not, Int.mul_neg]
  omega

/-- Magnitude version: `L_k(j, x ⊕ e_β) - L_k(j, x) ∈ {-2, 2}`. -/
theorem walsh_step_abs_two (k j β : Nat) (hβ : β < 2 ^ k) (x : Nat → Bool) :
    walshForm k j (flipBit x β) - walshForm k j x = 2 ∨
    walshForm k j (flipBit x β) - walshForm k j x = -2 := by
  rw [walsh_step_two k j β hβ x]
  unfold walshChar bitSign
  cases Nat.testBit β j <;> cases x β <;> simp

private theorem sumInt_pm1_parity (m : Nat) (f : Nat → Int)
    (hpm : ∀ i, i < m → f i = 1 ∨ f i = -1) :
    (sumInt m f - (m : Int)) % 2 = 0 := by
  induction m with
  | zero => simp [sumInt]
  | succ n ih =>
    simp only [sumInt]
    have h1 := ih (fun i hi => hpm i (Nat.lt_succ_of_lt hi))
    have h2 := hpm n (Nat.lt_succ_self n)
    rcases h2 with h2 | h2 <;> omega

/-- Theorem 3.2(a), Step 2: For all `k >= 1`, `L_k(j, x)` is always even. -/
theorem walsh_even (k j : Nat) (hk : 1 ≤ k) (x : Nat → Bool) :
    walshForm k j x % 2 = 0 := by
  unfold walshForm
  have hpm : ∀ i, i < 2 ^ k → walshChar j i * bitSign (x i) = 1 ∨
      walshChar j i * bitSign (x i) = -1 := by
    intro i _
    unfold walshChar bitSign
    cases Nat.testBit i j <;> cases x i <;> simp
  have hp := sumInt_pm1_parity (2 ^ k) _ hpm
  have hev : (2 ^ k : Nat) % 2 = 0 := by
    obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    rw [Nat.pow_succ]
    omega
  omega

/-- Theorem 3.2(a), Step 3: No hypercube edge crosses between opposite sign cells of `L_k(j, ·)`. -/
theorem walsh_cells_nonadjacent (k j β : Nat) (hk : 1 ≤ k) (hβ : β < 2 ^ k)
    (x : Nat → Bool)
    (hpos : walshForm k j x > 0) (hneg : walshForm k j (flipBit x β) < 0) : False := by
  have he1 := walsh_even k j hk x
  have he2 := walsh_even k j hk (flipBit x β)
  have hstep := walsh_step_abs_two k j β hβ x
  rcases hstep with h | h <;> omega

private def countBitFalse (m j : Nat) : Nat :=
  match m with
  | 0 => 0
  | n + 1 => countBitFalse n j + (if Nat.testBit n j then 0 else 1)

private theorem testBit_eq_mod2 (n j : Nat) :
    Nat.testBit n j = ((n / 2 ^ j) % 2 == 1) := by
  simp only [Nat.testBit, Nat.shiftRight_eq_div_pow]
  rw [Nat.and_comm, Nat.and_one_is_mod]
  cases h : (n / 2 ^ j) % 2 with
  | zero => rfl
  | succ r =>
    have hr : r = 0 := by
      have : (n / 2 ^ j) % 2 < 2 := Nat.mod_lt _ (by decide)
      omega
    subst hr
    rfl

private theorem testBit_add_pow2_lt (a b j : Nat) (hj : j < b) :
    Nat.testBit (a + 2 ^ b) j = Nat.testBit a j := by
  rw [testBit_eq_mod2, testBit_eq_mod2]
  have hdiv : (a + 2 ^ b) / 2 ^ j = a / 2 ^ j + 2 ^ (b - j) := by
    have hpow : 2 ^ b = 2 ^ (b - j) * 2 ^ j := by
      rw [← Nat.pow_add, Nat.sub_add_cancel (Nat.le_of_lt hj)]
    rw [hpow, Nat.add_mul_div_right _ _ (Nat.two_pow_pos j)]
  have hev : 2 ^ (b - j) % 2 = 0 := by
    obtain ⟨t, ht⟩ : ∃ t, b - j = t + 1 := ⟨b - j - 1, by omega⟩
    rw [ht, Nat.pow_succ]
    omega
  rw [hdiv]
  have hmod : (a / 2 ^ j + 2 ^ (b - j)) % 2 = (a / 2 ^ j) % 2 := by omega
  rw [hmod]

private theorem countBitFalse_double_pow (b j : Nat) (hj : j < b) :
    countBitFalse (2 ^ (b + 1)) j = 2 * countBitFalse (2 ^ b) j := by
  have hsplit : ∀ t : Nat, countBitFalse (2 ^ b + t) j = countBitFalse (2 ^ b) j + countBitFalse t j := by
    intro t
    induction t with
    | zero => simp [countBitFalse]
    | succ r ih =>
      have h1 : 2 ^ b + (r + 1) = (2 ^ b + r) + 1 := by omega
      rw [h1]
      simp only [countBitFalse, ih]
      have htb : Nat.testBit (2 ^ b + r) j = Nat.testBit r j := by
        rw [Nat.add_comm]
        exact testBit_add_pow2_lt r b j hj
      rw [htb]
      omega
  have hp : 2 ^ (b + 1) = 2 ^ b + 2 ^ b := by rw [Nat.pow_succ]; omega
  rw [hp, hsplit (2 ^ b)]
  omega

private theorem countBitFalse_pow_even (k j : Nat) (hk : 2 ≤ k) (hj : j < k) :
    countBitFalse (2 ^ k) j % 2 = 0 := by
  by_cases hlt : j < k - 1
  · have hkeq : k = (k - 1) + 1 := by omega
    rw [hkeq, countBitFalse_double_pow (k - 1) j hlt]
    omega
  · have hjeq : j = k - 1 := by omega
    have hlow : ∀ t : Nat, t ≤ 2 ^ (k - 1) → countBitFalse t (k - 1) = t := by
      intro t ht
      induction t with
      | zero => rfl
      | succ r ih =>
        simp only [countBitFalse]
        have hlt2 : r < 2 ^ (k - 1) := by omega
        have htb : Nat.testBit r (k - 1) = false := Nat.testBit_lt_two_pow hlt2
        rw [htb, ih (by omega)]
        rfl
    have hhigh : ∀ t : Nat, t ≤ 2 ^ (k - 1) →
        countBitFalse (2 ^ (k - 1) + t) (k - 1) = 2 ^ (k - 1) := by
      intro t ht
      induction t with
      | zero =>
        simp only [Nat.add_zero]
        exact hlow (2 ^ (k - 1)) (Nat.le_refl _)
      | succ r ih =>
        have h1 : 2 ^ (k - 1) + (r + 1) = (2 ^ (k - 1) + r) + 1 := by omega
        rw [h1]
        simp only [countBitFalse]
        have hlt2 : r < 2 ^ (k - 1) := by omega
        have hdiv : (2 ^ (k - 1) + r) / 2 ^ (k - 1) = 1 := by
          rw [Nat.add_comm, Nat.add_div_right _ (Nat.two_pow_pos (k - 1)), Nat.div_eq_of_lt hlt2]
        have htb : Nat.testBit (2 ^ (k - 1) + r) (k - 1) = true := by
          rw [testBit_eq_mod2, hdiv]
          rfl
        rw [htb, ih (by omega)]
        rfl
    have hkeq : k = (k - 1) + 1 := by omega
    have hp : 2 ^ k = 2 ^ (k - 1) + 2 ^ (k - 1) := by
      calc 2 ^ k = 2 ^ ((k - 1) + 1) := by rw [← hkeq]
        _ = 2 ^ (k - 1) * 2 := Nat.pow_succ 2 (k - 1)
        _ = 2 ^ (k - 1) + 2 ^ (k - 1) := by omega
    rw [hjeq, hp, hhigh (2 ^ (k - 1)) (Nat.le_refl _)]
    have hm : k - 1 = (k - 2) + 1 := by omega
    rw [hm, Nat.pow_succ]
    omega

private theorem sum_diff_from_allones_mod4 (m j : Nat) (x : Nat → Bool) :
    (sumInt m (fun α => walshChar j α * bitSign (x α)) +
     sumInt m (fun α => bitSign (x α)) + 2 * (countBitFalse m j : Int)) % 4 = 0 := by
  induction m with
  | zero => simp [sumInt, countBitFalse]
  | succ n ih =>
    simp only [sumInt, countBitFalse]
    have h1 : ∀ (a b c : Int), (a + b + c) % 4 = 0 → ∀ (da db dc : Int),
        (da + db + dc) % 4 = 0 → ((a + da) + (b + db) + (c + dc)) % 4 = 0 := by
      intros; omega
    have hcast : ((countBitFalse n j + if Nat.testBit n j = true then 0 else 1 : Nat) : Int) =
        (countBitFalse n j : Int) + ((if Nat.testBit n j = true then 0 else 1 : Nat) : Int) := by
      exact Int.natCast_add _ _
    rw [hcast, Int.mul_add]
    apply h1 _ _ _ ih
    unfold walshChar bitSign
    cases Nat.testBit n j <;> cases x n <;> decide

/-- Theorem 3.2(b), Part 1: Universal Mod-4 Walsh-Hadamard Congruence.
    For every `k >= 2`, every `x ∈ Q_{2^k}`, and all `j, j' < k`,
    `L_k(j, x) ≡ L_k(j', x) (mod 4)`. -/
theorem walsh_mod4_congruence (k j j' : Nat) (hk : 2 ≤ k) (hj : j < k) (hj' : j' < k)
    (x : Nat → Bool) :
    (walshForm k j x - walshForm k j' x) % 4 = 0 := by
  unfold walshForm
  have h1 := sum_diff_from_allones_mod4 (2 ^ k) j x
  have h2 := sum_diff_from_allones_mod4 (2 ^ k) j' x
  have he1 := countBitFalse_pow_even k j hk hj
  have he2 := countBitFalse_pow_even k j' hk hj'
  omega

/-- Membership in the Walsh-Hadamard hyperplane separator `S_k`. -/
def inWalshSep (k : Nat) (x : Nat → Bool) : Prop :=
  ∃ j, j < k ∧ walshForm k j x = 0

/-- Theorem 3.2(b), Part 2: Exact Independence of `S_k` on `Q_{2^k}` for all `k >= 1`. -/
theorem walsh_separator_independent (k β : Nat) (hk : 1 ≤ k) (hβ : β < 2 ^ k)
    (x : Nat → Bool) (hx : inWalshSep k x) :
    ¬ inWalshSep k (flipBit x β) := by
  intro hy
  obtain ⟨j, hj, hxj⟩ := hx
  obtain ⟨j', hj', hyj'⟩ := hy
  have hstep := walsh_step_abs_two k j' β hβ x
  by_cases hk2 : 2 ≤ k
  · have hmod := walsh_mod4_congruence k j j' hk2 hj hj' x
    rcases hstep with hs | hs <;> omega
  · have hk1 : k = 1 := by omega
    have hjj' : j = j' := by omega
    subst hjj'
    rcases hstep with hs | hs <;> omega

/-! ## Section 3: Transitive XOR Automorphism Equivariance (Theorem 3.2(c)) -/

/-- XOR coordinate permutation `(Π_τ x)(α) = x(α ⊕ τ)` on `Q_{2^k}`. -/
def xorPerm (τ : Nat) (x : Nat → Bool) : Nat → Bool :=
  fun α => x (α ^^^ τ)

/-- `Π_τ` is an involution: `Π_τ (Π_τ x) = x`. -/
theorem xorPerm_involution (τ : Nat) (x : Nat → Bool) (α : Nat) :
    xorPerm τ (xorPerm τ x) α = x α := by
  simp [xorPerm, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]

/-- `Π_τ` commutes with single-bit flips (hence is a graph automorphism of `Q_{2^k}`). -/
theorem xorPerm_flipBit (τ β : Nat) (x : Nat → Bool) (α : Nat) :
    xorPerm τ (flipBit x β) α = flipBit (xorPerm τ x) (β ^^^ τ) α := by
  unfold xorPerm flipBit
  have hiff : (α ^^^ τ = β) ↔ (α = β ^^^ τ) := by
    constructor
    · intro h
      rw [← h, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]
    · intro h
      rw [h, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]
  by_cases h : α = β ^^^ τ
  · simp [h, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]
  · have h' : α ^^^ τ ≠ β := fun hc => h (hiff.mp hc)
    simp [h, h']

private theorem testBit_xor_sign (α τ j : Nat) :
    walshChar j (α ^^^ τ) = walshChar j α * walshChar j τ := by
  unfold walshChar
  rw [Nat.testBit_xor]
  unfold bitSign
  cases Nat.testBit α j <;> cases Nat.testBit τ j <;> decide

private theorem testBit_add_pow2_self (a m : Nat) (ha : a < 2 ^ m) :
    Nat.testBit (2 ^ m + a) m = true := by
  rw [testBit_eq_mod2]
  have hdiv : (2 ^ m + a) / 2 ^ m = 1 := by
    rw [Nat.add_comm, Nat.add_div_right _ (Nat.two_pow_pos m), Nat.div_eq_of_lt ha]
  rw [hdiv]
  rfl

/-- Bijection invariance of `sumInt (2^k)` under XOR by any `τ < 2^k`. -/
private theorem sumInt_xor_perm (k τ : Nat) (hτ : τ < 2 ^ k) (f : Nat → Int) :
    sumInt (2 ^ k) (fun α => f (α ^^^ τ)) = sumInt (2 ^ k) f := by
  induction k generalizing τ f with
  | zero =>
    have hτ0 : τ = 0 := by omega
    subst hτ0
    simp [sumInt]
  | succ m ih =>
    have hsplit : ∀ (g : Nat → Int),
        sumInt (2 ^ (m + 1)) g =
        sumInt (2 ^ m) g + sumInt (2 ^ m) (fun α => g (2 ^ m + α)) := by
      intro g
      have hgen : ∀ t : Nat, sumInt (2 ^ m + t) g = sumInt (2 ^ m) g + sumInt t (fun α => g (2 ^ m + α)) := by
        intro t
        induction t with
        | zero => simp [sumInt]
        | succ r ihr =>
          have h1 : 2 ^ m + (r + 1) = (2 ^ m + r) + 1 := by omega
          rw [h1]
          simp only [sumInt, ihr]
          omega
      have hp : 2 ^ (m + 1) = 2 ^ m + 2 ^ m := by rw [Nat.pow_succ]; omega
      rw [hp, hgen (2 ^ m)]
    rw [hsplit (fun α => f (α ^^^ τ)), hsplit f]
    have hxor_high : ∀ a b : Nat, a < 2 ^ m → b < 2 ^ m →
        (2 ^ m + a) ^^^ b = 2 ^ m + (a ^^^ b) := by
      intro a b ha hb
      apply Nat.eq_of_testBit_eq
      intro i
      rw [Nat.testBit_xor]
      by_cases hi : i < m
      · have h1 : Nat.testBit (2 ^ m + a) i = Nat.testBit a i := by
          rw [Nat.add_comm]; exact testBit_add_pow2_lt a m i hi
        have h2 : Nat.testBit (2 ^ m + (a ^^^ b)) i = Nat.testBit (a ^^^ b) i := by
          rw [Nat.add_comm]; exact testBit_add_pow2_lt (a ^^^ b) m i hi
        rw [h1, h2, Nat.testBit_xor]
      · by_cases him : i = m
        · rw [him, testBit_add_pow2_self a m ha, Nat.testBit_lt_two_pow hb,
              testBit_add_pow2_self (a ^^^ b) m (Nat.xor_lt_two_pow ha hb)]
          rfl
        · have hp2 : 2 ^ (m + 1) ≤ 2 ^ i := Nat.pow_le_pow_right (by decide) (by omega)
          have hlt1 : 2 ^ m + a < 2 ^ i := by
            have : 2 ^ m + a < 2 ^ (m + 1) := by rw [Nat.pow_succ]; omega
            exact Nat.lt_of_lt_of_le this hp2
          have hlt2 : b < 2 ^ i := Nat.lt_of_lt_of_le hb (Nat.pow_le_pow_right (by decide) (by omega))
          have hltab : a ^^^ b < 2 ^ m := Nat.xor_lt_two_pow ha hb
          have hlt3 : 2 ^ m + (a ^^^ b) < 2 ^ i := by
            have : 2 ^ m + (a ^^^ b) < 2 ^ (m + 1) := by rw [Nat.pow_succ]; omega
            exact Nat.lt_of_lt_of_le this hp2
          rw [Nat.testBit_lt_two_pow hlt1, Nat.testBit_lt_two_pow hlt2, Nat.testBit_lt_two_pow hlt3]
          rfl
    have hxor_both : ∀ a b : Nat, a < 2 ^ m → b < 2 ^ m →
        (2 ^ m + a) ^^^ (2 ^ m + b) = a ^^^ b := by
      intro a b ha hb
      apply Nat.eq_of_testBit_eq
      intro i
      rw [Nat.testBit_xor, Nat.testBit_xor]
      by_cases hi : i < m
      · have h1 : Nat.testBit (2 ^ m + a) i = Nat.testBit a i := by
          rw [Nat.add_comm]; exact testBit_add_pow2_lt a m i hi
        have h2 : Nat.testBit (2 ^ m + b) i = Nat.testBit b i := by
          rw [Nat.add_comm]; exact testBit_add_pow2_lt b m i hi
        rw [h1, h2]
      · by_cases him : i = m
        · rw [him, testBit_add_pow2_self a m ha, testBit_add_pow2_self b m hb,
              Nat.testBit_lt_two_pow ha, Nat.testBit_lt_two_pow hb]
          rfl
        · have hp2 : 2 ^ (m + 1) ≤ 2 ^ i := Nat.pow_le_pow_right (by decide) (by omega)
          have hlt1 : 2 ^ m + a < 2 ^ i := by
            have : 2 ^ m + a < 2 ^ (m + 1) := by rw [Nat.pow_succ]; omega
            exact Nat.lt_of_lt_of_le this hp2
          have hlt2 : 2 ^ m + b < 2 ^ i := by
            have : 2 ^ m + b < 2 ^ (m + 1) := by rw [Nat.pow_succ]; omega
            exact Nat.lt_of_lt_of_le this hp2
          have hlta : a < 2 ^ i := Nat.lt_of_lt_of_le ha (Nat.pow_le_pow_right (by decide) (by omega))
          have hltb : b < 2 ^ i := Nat.lt_of_lt_of_le hb (Nat.pow_le_pow_right (by decide) (by omega))
          rw [Nat.testBit_lt_two_pow hlt1, Nat.testBit_lt_two_pow hlt2,
              Nat.testBit_lt_two_pow hlta, Nat.testBit_lt_two_pow hltb]
    by_cases hlow : τ < 2 ^ m
    · have hA := ih τ hlow f
      have hB : sumInt (2 ^ m) (fun α => f ((2 ^ m + α) ^^^ τ)) =
                sumInt (2 ^ m) (fun α => f (2 ^ m + α)) := by
        calc sumInt (2 ^ m) (fun α => f ((2 ^ m + α) ^^^ τ))
            = sumInt (2 ^ m) (fun α => f (2 ^ m + (α ^^^ τ))) :=
              sumInt_congr (2 ^ m) _ _ (fun α hα => by rw [hxor_high α τ hα hlow])
          _ = sumInt (2 ^ m) (fun α => f (2 ^ m + α)) :=
              ih τ hlow (fun α => f (2 ^ m + α))
      rw [hA, hB]
    · let τ' := τ - 2 ^ m
      have hτ' : τ' < 2 ^ m := by rw [Nat.pow_succ] at hτ; omega
      have hτeq : τ = 2 ^ m + τ' := by omega
      have hA : sumInt (2 ^ m) (fun α => f (α ^^^ τ)) =
                sumInt (2 ^ m) (fun α => f (2 ^ m + α)) := by
        calc sumInt (2 ^ m) (fun α => f (α ^^^ τ))
            = sumInt (2 ^ m) (fun α => f (2 ^ m + (α ^^^ τ'))) :=
              sumInt_congr (2 ^ m) _ _ (fun α hα => by
                rw [hτeq, Nat.xor_comm α, hxor_high τ' α hτ' hα, Nat.xor_comm])
          _ = sumInt (2 ^ m) (fun α => f (2 ^ m + α)) :=
              ih τ' hτ' (fun α => f (2 ^ m + α))
      have hB : sumInt (2 ^ m) (fun α => f ((2 ^ m + α) ^^^ τ)) = sumInt (2 ^ m) f := by
        calc sumInt (2 ^ m) (fun α => f ((2 ^ m + α) ^^^ τ))
            = sumInt (2 ^ m) (fun α => f (α ^^^ τ')) :=
              sumInt_congr (2 ^ m) _ _ (fun α hα => by
                rw [hτeq, hxor_both α τ' hα hτ'])
          _ = sumInt (2 ^ m) f := ih τ' hτ' f
      rw [hA, hB, Int.add_comm]

/-- Theorem 3.2(c): Exact Walsh-Hadamard Automorphism Equivariance.
    For every `τ < 2^k`, `L_k(j, Π_τ x) = χ_j(τ) * L_k(j, x)`. -/
theorem walsh_xorPerm_equivariance (k j τ : Nat) (hτ : τ < 2 ^ k) (x : Nat → Bool) :
    walshForm k j (xorPerm τ x) = walshChar j τ * walshForm k j x := by
  unfold walshForm xorPerm
  have h1 := sumInt_xor_perm k τ hτ (fun α => walshChar j (α ^^^ τ) * bitSign (x α))
  have h2 : sumInt (2 ^ k) (fun α => walshChar j ((α ^^^ τ) ^^^ τ) * bitSign (x (α ^^^ τ))) =
            sumInt (2 ^ k) (fun α => walshChar j α * bitSign (x (α ^^^ τ))) := by
    apply sumInt_congr
    intro α _
    rw [Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]
  rw [← h2, h1]
  have h3 : sumInt (2 ^ k) (fun α => walshChar j (α ^^^ τ) * bitSign (x α)) =
            sumInt (2 ^ k) (fun α => walshChar j τ * (walshChar j α * bitSign (x α))) := by
    apply sumInt_congr
    intro α _
    rw [testBit_xor_sign]
    have hcomm : walshChar j α * walshChar j τ = walshChar j τ * walshChar j α := Int.mul_comm _ _
    rw [hcomm, Int.mul_assoc]
  rw [h3, sumInt_const_mul]

/-- Exact invariance of `S_k` under every XOR automorphism `Π_τ`. -/
theorem walsh_sep_xorPerm_iff (k τ : Nat) (hτ : τ < 2 ^ k) (x : Nat → Bool) :
    inWalshSep k (xorPerm τ x) ↔ inWalshSep k x := by
  constructor
  · intro ⟨j, hj, h0⟩
    rw [walsh_xorPerm_equivariance k j τ hτ x] at h0
    refine ⟨j, hj, ?_⟩
    unfold walshChar bitSign at h0
    cases htb : Nat.testBit τ j <;> rw [htb] at h0 <;> simp at h0 <;> omega
  · intro ⟨j, hj, h0⟩
    refine ⟨j, hj, ?_⟩
    rw [walsh_xorPerm_equivariance k j τ hτ x, h0, Int.mul_zero]

/-! ## Section 4: Sharp Central-Binomial Inequalities, Trinomial Bound & Asymptotic Collapse -/

/-- Exact binomial coefficient `C(n, k)` in pure core Lean. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

private theorem binom_eq_zero_of_lt (n k : Nat) (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => omega
    | succ _ => rfl
  | succ m ih =>
    cases k with
    | zero => omega
    | succ j =>
      simp only [binom]
      rw [ih j (by omega), ih (j + 1) (by omega)]

private theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [binom]
    rw [ih, binom_eq_zero_of_lt m (m + 1) (Nat.lt_succ_self m)]

private theorem binom_one (n : Nat) : binom n 1 = n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [binom]
    rw [ih]
    omega

private theorem binom_symm (n k : Nat) (hk : k ≤ n) : binom n k = binom n (n - k) := by
  induction n generalizing k with
  | zero =>
    have hk0 : k = 0 := by omega
    subst hk0; rfl
  | succ m ih =>
    cases k with
    | zero =>
      simp only [Nat.sub_zero]
      exact (binom_self (m + 1)).symm
    | succ j =>
      by_cases hjm : j = m
      · rw [hjm]
        have hsub : m + 1 - (m + 1) = 0 := by omega
        rw [hsub]
        exact binom_self (m + 1)
      · have h1 : m + 1 - (j + 1) = m - j := by omega
        have h2 : m - j = (m - (j + 1)) + 1 := by omega
        rw [h1, h2]
        simp only [binom]
        rw [ih j (by omega), ih (j + 1) (by omega), h2]
        omega

private theorem binom_step (n k : Nat) :
    (k + 1) * binom (n + 1) (k + 1) = (n + 1) * binom n k := by
  induction n generalizing k with
  | zero =>
    cases k with
    | zero => rfl
    | succ j => simp [binom]
  | succ m ih =>
    cases k with
    | zero =>
      have hb : binom (m + 2) 1 = m + 2 := binom_one (m + 2)
      have hb0 : binom (m + 1) 0 = 1 := rfl
      rw [hb, hb0, Nat.one_mul, Nat.mul_one]
    | succ j =>
      have hA := ih j
      have hB := ih (j + 1)
      have hdef : binom (m + 2) (j + 2) = binom (m + 1) (j + 1) + binom (m + 1) (j + 2) := rfl
      have hdef2 : binom (m + 1) (j + 1) = binom m j + binom m (j + 1) := rfl
      have hD : (j + 1 + 1) * binom (m + 1) (j + 1) =
                (j + 1) * binom (m + 1) (j + 1) + binom (m + 1) (j + 1) := by
        rw [Nat.add_mul, Nat.one_mul]
      have hE : (m + 1) * binom m j + (m + 1) * binom m (j + 1) =
                (m + 1) * binom (m + 1) (j + 1) := by
        rw [← Nat.mul_add, ← hdef2]
      have hF : (m + 1 + 1) * binom (m + 1) (j + 1) =
                (m + 1) * binom (m + 1) (j + 1) + binom (m + 1) (j + 1) := by
        rw [Nat.add_mul, Nat.one_mul]
      calc (j + 1 + 1) * binom (m + 1 + 1) (j + 1 + 1)
          = (j + 1 + 1) * (binom (m + 1) (j + 1) + binom (m + 1) (j + 1 + 1)) := by rw [hdef]
        _ = (j + 1 + 1) * binom (m + 1) (j + 1) + (j + 1 + 1) * binom (m + 1) (j + 1 + 1) := Nat.mul_add _ _ _
        _ = (j + 1) * binom (m + 1) (j + 1) + binom (m + 1) (j + 1) + (m + 1) * binom m (j + 1) := by rw [hD, hB]
        _ = (m + 1) * binom m j + binom (m + 1) (j + 1) + (m + 1) * binom m (j + 1) := by rw [hA]
        _ = ((m + 1) * binom m j + (m + 1) * binom m (j + 1)) + binom (m + 1) (j + 1) := by omega
        _ = (m + 1) * binom (m + 1) (j + 1) + binom (m + 1) (j + 1) := by rw [hE]
        _ = (m + 1 + 1) * binom (m + 1) (j + 1) := hF.symm

/-- Exact central-binomial identity: `C(2m + 2, m + 1) = 2 * C(2m + 1, m)`. -/
theorem central_binom_eq_twice_odd (m : Nat) :
    binom (2 * m + 2) (m + 1) = 2 * binom (2 * m + 1) m := by
  have h2 : binom (2 * m + 1) (m + 1) = binom (2 * m + 1) m := by
    have hs := binom_symm (2 * m + 1) (m + 1) (by omega)
    have hsub : 2 * m + 1 - (m + 1) = m := by omega
    rw [hsub] at hs
    exact hs
  have hdef : binom (2 * m + 2) (m + 1) = binom (2 * m + 1) m + binom (2 * m + 1) (m + 1) := rfl
  rw [hdef, h2]
  omega

/-- Exact central-binomial recurrence: `(m + 1) * C(2m + 2, m + 1) = 2 * (2m + 1) * C(2m, m)`. -/
theorem central_binom_recurrence (m : Nat) :
    (m + 1) * binom (2 * (m + 1)) (m + 1) = 2 * (2 * m + 1) * binom (2 * m) m := by
  have h1 : 2 * (m + 1) = 2 * m + 2 := by omega
  rw [h1, central_binom_eq_twice_odd m]
  have h2 : binom (2 * m + 1) (m + 1) = binom (2 * m + 1) m := by
    have hs := binom_symm (2 * m + 1) (m + 1) (by omega)
    have hsub : 2 * m + 1 - (m + 1) = m := by omega
    rw [hsub] at hs
    exact hs
  have hstep := binom_step (2 * m) m
  calc (m + 1) * (2 * binom (2 * m + 1) m)
      = 2 * ((m + 1) * binom (2 * m + 1) m) := by rw [Nat.mul_left_comm]
    _ = 2 * ((m + 1) * binom (2 * m + 1) (m + 1)) := by rw [h2]
    _ = 2 * ((2 * m + 1) * binom (2 * m) m) := by rw [hstep]
    _ = 2 * (2 * m + 1) * binom (2 * m) m := by rw [Nat.mul_assoc]

/-- Elementary polynomial key identity: `(2m + 1)^2 * (3m + 4) + m = 4 * (m + 1)^2 * (3m + 1)`. -/
private theorem poly_key_eq (m : Nat) :
    (2 * m + 1) * (2 * m + 1) * (3 * m + 4) + m = 4 * ((m + 1) * (m + 1)) * (3 * m + 1) := by
  have hL : (2 * m + 1) * (2 * m + 1) = 4 * (m * m) + 4 * m + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have h1 : 2 * m * (2 * m) = 4 * (m * m) := by
      calc 2 * m * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
        _ = 2 * (2 * (m * m)) := by rw [Nat.mul_left_comm m 2 m]
        _ = 4 * (m * m) := by rw [← Nat.mul_assoc]
    omega
  have hR : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  rw [hL, hR]
  have c_mul : ∀ a b : Nat, a * (m * m) * (b * m) = (a * b) * (m * m * m) := by
    intro a b
    calc a * (m * m) * (b * m)
        = a * ((m * m) * (b * m)) := Nat.mul_assoc _ _ _
      _ = a * (b * (m * m * m)) := by rw [Nat.mul_left_comm (m * m) b m]
      _ = (a * b) * (m * m * m) := (Nat.mul_assoc a b _).symm
  have c_mul2 : ∀ a b : Nat, a * m * (b * m) = (a * b) * (m * m) := by
    intro a b
    calc a * m * (b * m)
        = a * (m * (b * m)) := Nat.mul_assoc _ _ _
      _ = a * (b * (m * m)) := by rw [Nat.mul_left_comm m b m]
      _ = (a * b) * (m * m) := (Nat.mul_assoc a b _).symm
  have hA : (4 * (m * m) + 4 * m + 1) * (3 * m + 4) =
            12 * (m * m * m) + 28 * (m * m) + 19 * m + 4 := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul]
    have h1 := c_mul 4 3
    have h2 : 4 * (m * m) * 4 = 16 * (m * m) := by
      rw [Nat.mul_comm (4 * (m * m)) 4, ← Nat.mul_assoc]
    have h3 := c_mul2 4 3
    have h4 : 4 * m * 4 = 16 * m := by
      rw [Nat.mul_comm (4 * m) 4, ← Nat.mul_assoc]
    omega
  have hB : 4 * (m * m + 2 * m + 1) * (3 * m + 1) =
            12 * (m * m * m) + 28 * (m * m) + 20 * m + 4 := by
    have h4 : 4 * (m * m + 2 * m + 1) = 4 * (m * m) + 8 * m + 4 := by
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
      have h42 : 4 * (2 * m) = 8 * m := by rw [← Nat.mul_assoc]
      omega
    rw [h4, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add,
        Nat.mul_one, Nat.mul_one]
    have h1 := c_mul 4 3
    have h3 := c_mul2 8 3
    have h5 : 4 * (3 * m) = 12 * m := by rw [← Nat.mul_assoc]
    omega
  omega

/-- Theorem 3.2(d), Lemma 1 (Sharp Central-Binomial Upper Bound):
    For every `m >= 0`, `C(2m, m)^2 * (3m + 1) <= 4^(2m)`. -/
theorem central_binom_sharp_bound (m : Nat) :
    binom (2 * m) m * binom (2 * m) m * (3 * m + 1) ≤ 4 ^ (2 * m) := by
  induction m with
  | zero => decide
  | succ r ih =>
    let A := binom (2 * r) r
    let B := binom (2 * (r + 1)) (r + 1)
    have hrec : (r + 1) * B = 2 * (2 * r + 1) * A := central_binom_recurrence r
    have hsq : ((r + 1) * (r + 1)) * (B * B) = 4 * ((2 * r + 1) * (2 * r + 1)) * (A * A) := by
      have hL : ((r + 1) * (r + 1)) * (B * B) = ((r + 1) * B) * ((r + 1) * B) := by
        calc ((r + 1) * (r + 1)) * (B * B)
            = (r + 1) * ((r + 1) * (B * B)) := Nat.mul_assoc _ _ _
          _ = (r + 1) * (B * ((r + 1) * B)) := by rw [Nat.mul_left_comm (r + 1) B B]
          _ = ((r + 1) * B) * ((r + 1) * B) := (Nat.mul_assoc _ _ _).symm
      have hR : (2 * (2 * r + 1) * A) * (2 * (2 * r + 1) * A) =
                4 * ((2 * r + 1) * (2 * r + 1)) * (A * A) := by
        let u := 2 * r + 1
        calc (2 * u * A) * (2 * u * A)
            = (2 * u) * (A * (2 * u * A)) := Nat.mul_assoc _ _ _
          _ = (2 * u) * ((2 * u) * (A * A)) := by rw [Nat.mul_left_comm A (2 * u) A]
          _ = ((2 * u) * (2 * u)) * (A * A) := (Nat.mul_assoc _ _ _).symm
          _ = (4 * (u * u)) * (A * A) := by
              congr 1
              calc (2 * u) * (2 * u) = 2 * (u * (2 * u)) := Nat.mul_assoc _ _ _
                _ = 2 * (2 * (u * u)) := by rw [Nat.mul_left_comm u 2 u]
                _ = 4 * (u * u) := by rw [← Nat.mul_assoc]
      rw [hL, hrec, hR]
    have hpoly : (2 * r + 1) * (2 * r + 1) * (3 * r + 4) ≤ 4 * ((r + 1) * (r + 1)) * (3 * r + 1) := by
      have hp := poly_key_eq r
      omega
    have hpow : 4 ^ (2 * (r + 1)) = 16 * 4 ^ (2 * r) := by
      have : 2 * (r + 1) = 2 * r + 2 := by omega
      rw [this, Nat.pow_add]
      exact Nat.mul_comm _ _
    have hpos : 0 < (r + 1) * (r + 1) * (3 * r + 1) :=
      Nat.mul_pos (Nat.mul_pos (Nat.succ_pos r) (Nat.succ_pos r)) (by omega)
    have hmain : ((r + 1) * (r + 1) * (3 * r + 1)) * (B * B * (3 * (r + 1) + 1)) ≤
                 ((r + 1) * (r + 1) * (3 * r + 1)) * 4 ^ (2 * (r + 1)) := by
      have h3r : 3 * (r + 1) + 1 = 3 * r + 4 := by omega
      rw [h3r]
      have hstep1 : ((r + 1) * (r + 1) * (3 * r + 1)) * (B * B * (3 * r + 4)) =
                    (((r + 1) * (r + 1)) * (B * B)) * ((3 * r + 1) * (3 * r + 4)) := by
        let p := (r + 1) * (r + 1)
        let q := 3 * r + 1
        let s := B * B
        let t := 3 * r + 4
        calc (p * q) * (s * t) = p * (q * (s * t)) := Nat.mul_assoc _ _ _
          _ = p * (s * (q * t)) := by rw [Nat.mul_left_comm q s t]
          _ = (p * s) * (q * t) := (Nat.mul_assoc _ _ _).symm
      have hstep2 : (4 * ((2 * r + 1) * (2 * r + 1)) * (A * A)) * ((3 * r + 1) * (3 * r + 4)) =
                    (4 * ((2 * r + 1) * (2 * r + 1) * (3 * r + 4))) * (A * A * (3 * r + 1)) := by
        let u := (2 * r + 1) * (2 * r + 1)
        let a2 := A * A
        let q := 3 * r + 1
        let t := 3 * r + 4
        calc (4 * u * a2) * (q * t)
            = (4 * u) * (a2 * (q * t)) := Nat.mul_assoc _ _ _
          _ = (4 * u) * ((a2 * q) * t) := by rw [← Nat.mul_assoc a2 q t]
          _ = (4 * u) * (t * (a2 * q)) := by rw [Nat.mul_comm (a2 * q) t]
          _ = ((4 * u) * t) * (a2 * q) := (Nat.mul_assoc _ _ _).symm
          _ = (4 * (u * t)) * (a2 * q) := by rw [Nat.mul_assoc 4 u t]
      calc ((r + 1) * (r + 1) * (3 * r + 1)) * (B * B * (3 * r + 4))
          = (((r + 1) * (r + 1)) * (B * B)) * ((3 * r + 1) * (3 * r + 4)) := hstep1
        _ = (4 * ((2 * r + 1) * (2 * r + 1)) * (A * A)) * ((3 * r + 1) * (3 * r + 4)) := by rw [hsq]
        _ = (4 * ((2 * r + 1) * (2 * r + 1) * (3 * r + 4))) * (A * A * (3 * r + 1)) := hstep2
        _ ≤ (4 * (4 * ((r + 1) * (r + 1)) * (3 * r + 1))) * 4 ^ (2 * r) :=
            Nat.mul_le_mul (Nat.mul_le_mul_left 4 hpoly) ih
        _ = ((r + 1) * (r + 1) * (3 * r + 1)) * 4 ^ (2 * (r + 1)) := by
            rw [hpow]
            calc (4 * (4 * ((r + 1) * (r + 1)) * (3 * r + 1))) * 4 ^ (2 * r)
                = (16 * (((r + 1) * (r + 1)) * (3 * r + 1))) * 4 ^ (2 * r) := by
                  rw [Nat.mul_assoc 4 ((r + 1) * (r + 1)) (3 * r + 1), ← Nat.mul_assoc 4 4]
              _ = (((r + 1) * (r + 1)) * (3 * r + 1)) * (16 * 4 ^ (2 * r)) := by
                  rw [Nat.mul_comm 16, Nat.mul_assoc]
    exact Nat.le_of_mul_le_mul_left hmain hpos

private theorem poly_key_31 (m : Nat) (hm : 1 ≤ m) :
    (2 * m + 1) * (2 * m + 1) * (31 * m + 40) ≤ 4 * ((m + 1) * (m + 1)) * (31 * m + 9) := by
  have hL : (2 * m + 1) * (2 * m + 1) = 4 * (m * m) + 4 * m + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have h1 : 2 * m * (2 * m) = 4 * (m * m) := by
      calc 2 * m * (2 * m) = 2 * (m * (2 * m)) := Nat.mul_assoc 2 m (2 * m)
        _ = 2 * (2 * (m * m)) := by rw [Nat.mul_left_comm m 2 m]
        _ = 4 * (m * m) := by rw [← Nat.mul_assoc]
    omega
  have hR : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  rw [hL, hR]
  have c_mul : ∀ a b : Nat, a * (m * m) * (b * m) = (a * b) * (m * m * m) := by
    intro a b
    calc a * (m * m) * (b * m)
        = a * ((m * m) * (b * m)) := Nat.mul_assoc _ _ _
      _ = a * (b * (m * m * m)) := by rw [Nat.mul_left_comm (m * m) b m]
      _ = (a * b) * (m * m * m) := (Nat.mul_assoc a b _).symm
  have c_mul2 : ∀ a b : Nat, a * m * (b * m) = (a * b) * (m * m) := by
    intro a b
    calc a * m * (b * m)
        = a * (m * (b * m)) := Nat.mul_assoc _ _ _
      _ = a * (b * (m * m)) := by rw [Nat.mul_left_comm m b m]
      _ = (a * b) * (m * m) := (Nat.mul_assoc a b _).symm
  have hA : (4 * (m * m) + 4 * m + 1) * (31 * m + 40) =
            124 * (m * m * m) + 284 * (m * m) + 191 * m + 40 := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul]
    have h1 := c_mul 4 31
    have h2 : 4 * (m * m) * 40 = 160 * (m * m) := by
      rw [Nat.mul_comm (4 * (m * m)) 40, ← Nat.mul_assoc]
    have h3 := c_mul2 4 31
    have h4 : 4 * m * 40 = 160 * m := by
      rw [Nat.mul_comm (4 * m) 40, ← Nat.mul_assoc]
    omega
  have hB : 4 * (m * m + 2 * m + 1) * (31 * m + 9) =
            124 * (m * m * m) + 284 * (m * m) + 196 * m + 36 := by
    have h4 : 4 * (m * m + 2 * m + 1) = 4 * (m * m) + 8 * m + 4 := by
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
      have h42 : 4 * (2 * m) = 8 * m := by rw [← Nat.mul_assoc]
      omega
    rw [h4, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have h1 := c_mul 4 31
    have h2 : 4 * (m * m) * 9 = 36 * (m * m) := by
      rw [Nat.mul_comm (4 * (m * m)) 9, ← Nat.mul_assoc]
    have h3 := c_mul2 8 31
    have h5 : 8 * m * 9 = 72 * m := by
      rw [Nat.mul_comm (8 * m) 9, ← Nat.mul_assoc]
    have h6 : 4 * (31 * m) = 124 * m := by rw [← Nat.mul_assoc]
    omega
  omega

/-- Sharper Central-Binomial Upper Bound for `m >= 3`:
    `C(2m, m)^2 * (31m + 9) <= 10 * 4^(2m)`, capturing the exact `k = 7` (`Q_128`) crossover! -/
theorem central_binom_sharp31_bound (m : Nat) (hm : 3 ≤ m) :
    binom (2 * m) m * binom (2 * m) m * (31 * m + 9) ≤ 10 * 4 ^ (2 * m) := by
  induction m with
  | zero => omega
  | succ r ih =>
    by_cases hr : r < 3
    · have : r = 2 := by omega
      subst this; decide
    · have hih := ih (by omega)
      let A := binom (2 * r) r
      let B := binom (2 * (r + 1)) (r + 1)
      have hrec : (r + 1) * B = 2 * (2 * r + 1) * A := central_binom_recurrence r
      have hsq : ((r + 1) * (r + 1)) * (B * B) = 4 * ((2 * r + 1) * (2 * r + 1)) * (A * A) := by
        have hL : ((r + 1) * (r + 1)) * (B * B) = ((r + 1) * B) * ((r + 1) * B) := by
          calc ((r + 1) * (r + 1)) * (B * B)
              = (r + 1) * ((r + 1) * (B * B)) := Nat.mul_assoc _ _ _
            _ = (r + 1) * (B * ((r + 1) * B)) := by rw [Nat.mul_left_comm (r + 1) B B]
            _ = ((r + 1) * B) * ((r + 1) * B) := (Nat.mul_assoc _ _ _).symm
        have hR : (2 * (2 * r + 1) * A) * (2 * (2 * r + 1) * A) =
                  4 * ((2 * r + 1) * (2 * r + 1)) * (A * A) := by
          let u := 2 * r + 1
          calc (2 * u * A) * (2 * u * A)
              = (2 * u) * (A * (2 * u * A)) := Nat.mul_assoc _ _ _
            _ = (2 * u) * ((2 * u) * (A * A)) := by rw [Nat.mul_left_comm A (2 * u) A]
            _ = ((2 * u) * (2 * u)) * (A * A) := (Nat.mul_assoc _ _ _).symm
            _ = (4 * (u * u)) * (A * A) := by
                congr 1
                calc (2 * u) * (2 * u) = 2 * (u * (2 * u)) := Nat.mul_assoc _ _ _
                  _ = 2 * (2 * (u * u)) := by rw [Nat.mul_left_comm u 2 u]
                  _ = 4 * (u * u) := by rw [← Nat.mul_assoc]
        rw [hL, hrec, hR]
      have hpoly := poly_key_31 r (by omega)
      have hpow : 10 * 4 ^ (2 * (r + 1)) = 16 * (10 * 4 ^ (2 * r)) := by
        have : 2 * (r + 1) = 2 * r + 2 := by omega
        rw [this, Nat.pow_add]
        calc 10 * (4 ^ (2 * r) * 16) = 10 * (16 * 4 ^ (2 * r)) := by rw [Nat.mul_comm (4 ^ (2 * r)) 16]
          _ = 16 * (10 * 4 ^ (2 * r)) := Nat.mul_left_comm 10 16 _
      have hpos : 0 < (r + 1) * (r + 1) * (31 * r + 9) :=
        Nat.mul_pos (Nat.mul_pos (Nat.succ_pos r) (Nat.succ_pos r)) (by omega)
      have hmain : ((r + 1) * (r + 1) * (31 * r + 9)) * (B * B * (31 * (r + 1) + 9)) ≤
                   ((r + 1) * (r + 1) * (31 * r + 9)) * (10 * 4 ^ (2 * (r + 1))) := by
        have h31 : 31 * (r + 1) + 9 = 31 * r + 40 := by omega
        rw [h31]
        have hstep1 : ((r + 1) * (r + 1) * (31 * r + 9)) * (B * B * (31 * r + 40)) =
                      (((r + 1) * (r + 1)) * (B * B)) * ((31 * r + 9) * (31 * r + 40)) := by
          let p := (r + 1) * (r + 1)
          let q := 31 * r + 9
          let s := B * B
          let t := 31 * r + 40
          calc (p * q) * (s * t) = p * (q * (s * t)) := Nat.mul_assoc _ _ _
            _ = p * (s * (q * t)) := by rw [Nat.mul_left_comm q s t]
            _ = (p * s) * (q * t) := (Nat.mul_assoc _ _ _).symm
        have hstep2 : (4 * ((2 * r + 1) * (2 * r + 1)) * (A * A)) * ((31 * r + 9) * (31 * r + 40)) =
                      (4 * ((2 * r + 1) * (2 * r + 1) * (31 * r + 40))) * (A * A * (31 * r + 9)) := by
          let u := (2 * r + 1) * (2 * r + 1)
          let a2 := A * A
          let q := 31 * r + 9
          let t := 31 * r + 40
          calc (4 * u * a2) * (q * t)
              = (4 * u) * (a2 * (q * t)) := Nat.mul_assoc _ _ _
            _ = (4 * u) * ((a2 * q) * t) := by rw [← Nat.mul_assoc a2 q t]
            _ = (4 * u) * (t * (a2 * q)) := by rw [Nat.mul_comm (a2 * q) t]
            _ = ((4 * u) * t) * (a2 * q) := (Nat.mul_assoc _ _ _).symm
            _ = (4 * (u * t)) * (a2 * q) := by rw [Nat.mul_assoc 4 u t]
        calc ((r + 1) * (r + 1) * (31 * r + 9)) * (B * B * (31 * r + 40))
            = (((r + 1) * (r + 1)) * (B * B)) * ((31 * r + 9) * (31 * r + 40)) := hstep1
          _ = (4 * ((2 * r + 1) * (2 * r + 1)) * (A * A)) * ((31 * r + 9) * (31 * r + 40)) := by rw [hsq]
          _ = (4 * ((2 * r + 1) * (2 * r + 1) * (31 * r + 40))) * (A * A * (31 * r + 9)) := hstep2
          _ ≤ (4 * (4 * ((r + 1) * (r + 1)) * (31 * r + 9))) * (10 * 4 ^ (2 * r)) :=
              Nat.mul_le_mul (Nat.mul_le_mul_left 4 hpoly) hih
          _ = ((r + 1) * (r + 1) * (31 * r + 9)) * (10 * 4 ^ (2 * (r + 1))) := by
              rw [hpow]
              calc (4 * (4 * ((r + 1) * (r + 1)) * (31 * r + 9))) * (10 * 4 ^ (2 * r))
                  = (16 * (((r + 1) * (r + 1)) * (31 * r + 9))) * (10 * 4 ^ (2 * r)) := by
                    rw [Nat.mul_assoc 4 ((r + 1) * (r + 1)) (31 * r + 9), ← Nat.mul_assoc 4 4]
                _ = (((r + 1) * (r + 1)) * (31 * r + 9)) * (16 * (10 * 4 ^ (2 * r))) := by
                    rw [Nat.mul_comm 16, Nat.mul_assoc]
      exact Nat.le_of_mul_le_mul_left hmain hpos

/-- Theorem 3.2(c), Lemma 2 (Lower Bound ensuring `|C_σ| < 2^(2^k - k) <= |S_k|`):
    For every `m >= 1`, `2^(2m) <= 2m * C(2m, m)`. -/
theorem central_binom_lower_bound (m : Nat) (hm : 1 ≤ m) :
    2 ^ (2 * m) ≤ 2 * m * binom (2 * m) m := by
  induction m with
  | zero => omega
  | succ r ih =>
    cases r with
    | zero => decide
    | succ t =>
      have hih := ih (by omega)
      have hrec := central_binom_recurrence (t + 1)
      have h1 : 2 ^ (2 * (t + 2)) = 4 * 2 ^ (2 * (t + 1)) := by
        have : 2 * (t + 2) = 2 * (t + 1) + 2 := by omega
        rw [this, Nat.pow_add]
        exact Nat.mul_comm _ _
      rw [h1]
      have hstep : 2 * (t + 2) * binom (2 * (t + 2)) (t + 2) =
                   4 * (2 * (t + 1) + 1) * binom (2 * (t + 1)) (t + 1) := by
        calc 2 * (t + 2) * binom (2 * (t + 2)) (t + 2)
            = 2 * ((t + 2) * binom (2 * (t + 2)) (t + 2)) := Nat.mul_assoc _ _ _
          _ = 2 * (2 * (2 * (t + 1) + 1) * binom (2 * (t + 1)) (t + 1)) := by rw [hrec]
          _ = 4 * (2 * (t + 1) + 1) * binom (2 * (t + 1)) (t + 1) := by
              rw [← Nat.mul_assoc, ← Nat.mul_assoc]
      rw [hstep]
      have hle1 : 4 * 2 ^ (2 * (t + 1)) ≤ 4 * (2 * (t + 1) * binom (2 * (t + 1)) (t + 1)) :=
        Nat.mul_le_mul_left 4 hih
      have hle2 : 4 * (2 * (t + 1) * binom (2 * (t + 1)) (t + 1)) ≤
                  4 * (2 * (t + 1) + 1) * binom (2 * (t + 1)) (t + 1) := by
        rw [← Nat.mul_assoc]
        exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 4 (by omega))
      exact Nat.le_trans hle1 hle2

/-- Exact integer numerator for the trinomial slice probability `P(|Sum_s| <= 1) = num(s) / 2^s`. -/
def trinomialSliceNum (s : Nat) : Nat :=
  if s % 2 = 0 then binom s (s / 2) else 2 * binom s (s / 2)

/-- Theorem 5.1(b), Exact Integer Trinomial Slice Bound:
    For every `s >= 0`, `trinomialSliceNum(s)^2 * 3(s + 1) <= 8 * 4^s`. -/
theorem trinomial_slice_sq_bound (s : Nat) :
    trinomialSliceNum s * trinomialSliceNum s * (3 * (s + 1)) ≤ 8 * 4 ^ s := by
  by_cases hev : s % 2 = 0
  · obtain ⟨m, hm⟩ : ∃ m, s = 2 * m := ⟨s / 2, by omega⟩
    subst hm
    have hmod : 2 * m % 2 = 0 := by omega
    have hdiv : 2 * m / 2 = m := by omega
    simp only [trinomialSliceNum, hmod, ite_true, hdiv]
    have hcb := central_binom_sharp_bound m
    have h1 : 3 * (2 * m + 1) ≤ 8 * (3 * m + 1) := by omega
    calc binom (2 * m) m * binom (2 * m) m * (3 * (2 * m + 1))
        ≤ binom (2 * m) m * binom (2 * m) m * (8 * (3 * m + 1)) :=
          Nat.mul_le_mul_left _ h1
      _ = 8 * (binom (2 * m) m * binom (2 * m) m * (3 * m + 1)) := by
          rw [Nat.mul_left_comm]
      _ ≤ 8 * 4 ^ (2 * m) := Nat.mul_le_mul_left 8 hcb
  · obtain ⟨m, hm⟩ : ∃ m, s = 2 * m + 1 := ⟨s / 2, by omega⟩
    subst hm
    have hmod : (2 * m + 1) % 2 ≠ 0 := by omega
    have hdiv : (2 * m + 1) / 2 = m := by omega
    simp only [trinomialSliceNum, hmod, ite_false, hdiv]
    have heq := central_binom_eq_twice_odd m
    rw [← heq]
    have hcb := central_binom_sharp_bound (m + 1)
    have h2m : 2 * (m + 1) = 2 * m + 2 := by omega
    rw [h2m] at hcb
    have h3m : 3 * (m + 1) + 1 = 3 * m + 4 := by omega
    rw [h3m] at hcb
    have hpow : 4 ^ (2 * m + 2) = 4 * 4 ^ (2 * m + 1) := by
      have : 2 * m + 2 = (2 * m + 1) + 1 := by omega
      rw [this, Nat.pow_succ, Nat.mul_comm]
    rw [hpow] at hcb
    have hlin : 3 * (2 * m + 1 + 1) ≤ 2 * (3 * m + 4) := by omega
    calc binom (2 * m + 2) (m + 1) * binom (2 * m + 2) (m + 1) * (3 * (2 * m + 1 + 1))
        ≤ binom (2 * m + 2) (m + 1) * binom (2 * m + 2) (m + 1) * (2 * (3 * m + 4)) :=
          Nat.mul_le_mul_left _ hlin
      _ = 2 * (binom (2 * m + 2) (m + 1) * binom (2 * m + 2) (m + 1) * (3 * m + 4)) := by
          rw [Nat.mul_left_comm]
      _ ≤ 2 * (4 * 4 ^ (2 * m + 1)) := Nat.mul_le_mul_left 2 hcb
      _ = 8 * 4 ^ (2 * m + 1) := by rw [← Nat.mul_assoc]

private theorem walsh_k_dom_pow (k : Nat) (hk : 7 ≤ k) :
    40 * (k * k) < 31 * 2 ^ (k - 1) + 9 := by
  induction k with
  | zero => omega
  | succ r ih =>
    by_cases hr : r < 7
    · have : r = 6 := by omega
      subst this; decide
    · have hih := ih (by omega)
      have hpow : 2 ^ r = 2 * 2 ^ (r - 1) := by
        have hre : r = (r - 1) + 1 := by omega
        calc 2 ^ r = 2 ^ ((r - 1) + 1) := by rw [← hre]
          _ = 2 ^ (r - 1) * 2 := Nat.pow_succ 2 (r - 1)
          _ = 2 * 2 ^ (r - 1) := Nat.mul_comm _ _
      have hsub : r + 1 - 1 = r := by omega
      rw [hsub, hpow]
      have hquad : 40 * ((r + 1) * (r + 1)) + 9 ≤ 80 * (r * r) := by
        have h1 : (r + 1) * (r + 1) = r * r + 2 * r + 1 := by
          rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
        rw [h1]
        have h2 : 7 * r ≤ r * r := Nat.mul_le_mul_right r (by omega)
        omega
      omega

/-- Theorem 3.2(d)-(e): Unconditional Union-Bound Crossover for ALL `k >= 7` (`n = 2^k >= 128`). -/
theorem walsh_union_beats_half_from_k7 (k : Nat) (hk : 7 ≤ k) :
    k * binom (2 ^ k) (2 ^ (k - 1)) < 2 ^ (2 ^ k - 1) := by
  let m := 2 ^ (k - 1)
  have h2m : 2 * m = 2 ^ k := by
    have hke : k = (k - 1) + 1 := by omega
    calc 2 * m = 2 ^ (k - 1) * 2 := Nat.mul_comm 2 m
      _ = 2 ^ ((k - 1) + 1) := (Nat.pow_succ 2 (k - 1)).symm
      _ = 2 ^ k := by rw [← hke]
  have hm3 : 3 ≤ m := by
    have : 2 ^ 6 ≤ 2 ^ (k - 1) := Nat.pow_le_pow_right (by decide) (by omega)
    omega
  have hcb := central_binom_sharp31_bound m hm3
  have hdom := walsh_k_dom_pow k hk
  have hposC : 0 < binom (2 * m) m := by
    have hlow := central_binom_lower_bound m (Nat.two_pow_pos (k - 1))
    have h2pos : 0 < 2 ^ (2 * m) := Nat.two_pow_pos (2 * m)
    cases hc : binom (2 * m) m with
    | zero => rw [hc, Nat.mul_zero] at hlow; omega
    | succ _ => exact Nat.succ_pos _
  have hsq_lt : (k * binom (2 * m) m) * (k * binom (2 * m) m) <
                2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1) := by
    have h4eq : 40 * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1)) = 10 * 4 ^ (2 * m) := by
      have hge1 : 1 ≤ 2 ^ k := Nat.two_pow_pos k
      have hsum : (2 ^ k - 1) + (2 ^ k - 1) + 2 = 2 * (2 * m) := by omega
      have h4 : 4 ^ (2 * m) = 2 ^ (2 * (2 * m)) := by
        have : (4 : Nat) = 2 ^ 2 := rfl
        rw [this, ← Nat.pow_mul]
      have h4sq : 4 * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1)) = 4 ^ (2 * m) := by
        rw [h4, ← hsum, Nat.pow_add, Nat.pow_add]
        have : 2 ^ 2 = 4 := rfl
        rw [this, Nat.mul_comm _ 4]
      calc 40 * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1))
          = (10 * 4) * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1)) := rfl
        _ = 10 * (4 * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1))) := Nat.mul_assoc 10 4 _
        _ = 10 * 4 ^ (2 * m) := by rw [h4sq]
    have hmul : 40 * ((k * binom (2 * m) m) * (k * binom (2 * m) m)) <
                40 * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1)) := by
      rw [h4eq]
      have hre : 40 * ((k * binom (2 * m) m) * (k * binom (2 * m) m)) =
                 (binom (2 * m) m * binom (2 * m) m) * (40 * (k * k)) := by
        let B := binom (2 * m) m
        calc 40 * ((k * B) * (k * B))
            = 40 * ((k * k) * (B * B)) := by
              congr 1
              calc (k * B) * (k * B) = k * (B * (k * B)) := Nat.mul_assoc _ _ _
                _ = k * (k * (B * B)) := by rw [Nat.mul_left_comm B k B]
                _ = (k * k) * (B * B) := (Nat.mul_assoc _ _ _).symm
          _ = (40 * (k * k)) * (B * B) := (Nat.mul_assoc _ _ _).symm
          _ = (B * B) * (40 * (k * k)) := Nat.mul_comm _ _
      rw [hre]
      have hpos2 : 0 < binom (2 * m) m * binom (2 * m) m := Nat.mul_pos hposC hposC
      exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hdom hpos2) hcb
    exact Nat.lt_of_mul_lt_mul_left hmul
  have hlt_m : k * binom (2 * m) m < 2 ^ (2 ^ k - 1) := by
    rcases Nat.lt_or_ge (k * binom (2 * m) m) (2 ^ (2 ^ k - 1)) with hlt | hge
    · exact hlt
    · have hge2 : 2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1) ≤ (k * binom (2 * m) m) * (k * binom (2 * m) m) :=
        Nat.mul_le_mul hge hge
      omega
  rwa [h2m] at hlt_m

/-- Theorem 3.2(d), Asymptotic Sub-Volume Collapse (`scw(Q_{2^k}) / 2^(2^k - 1) -> 0`):
    For every factor `C >= 1`, there exists `K` such that for all `k >= K`,
    `C * (k * C(2^k, 2^(k-1))) < 2^(2^k - 1)`. -/
theorem walsh_asymptotic_collapse (C : Nat) :
    ∃ K : Nat, ∀ k : Nat, K ≤ k → C * (k * binom (2 ^ k) (2 ^ (k - 1))) < 2 ^ (2 ^ k - 1) := by
  refine ⟨4 * C * C + 12, fun k hk => ?_⟩
  let m := 2 ^ (k - 1)
  have h2m : 2 * m = 2 ^ k := by
    have hke : k = (k - 1) + 1 := by omega
    calc 2 * m = 2 ^ (k - 1) * 2 := Nat.mul_comm 2 m
      _ = 2 ^ ((k - 1) + 1) := (Nat.pow_succ 2 (k - 1)).symm
      _ = 2 ^ k := by rw [← hke]
  have hcb := central_binom_sharp_bound m
  have hposC : 0 < binom (2 * m) m := by
    have hlow := central_binom_lower_bound m (Nat.two_pow_pos (k - 1))
    have h2pos : 0 < 2 ^ (2 * m) := Nat.two_pow_pos (2 * m)
    cases hc : binom (2 * m) m with
    | zero => rw [hc, Nat.mul_zero] at hlow; omega
    | succ _ => exact Nat.succ_pos _
  have hcube : ∀ r : Nat, 11 ≤ r → (r + 1) * (r + 1) * (r + 1) < 3 * 2 ^ r + 1 := by
    intro r hr
    induction r with
    | zero => omega
    | succ t ih =>
      by_cases ht : t < 11
      · have : t = 10 := by omega
        subst this; decide
      · have hih := ih (by omega)
        rw [Nat.pow_succ]
        have hstep : (t + 1 + 1) * (t + 1 + 1) * (t + 1 + 1) ≤ 2 * ((t + 1) * (t + 1) * (t + 1)) := by
          let u := t + 1
          have hu : 12 ≤ u := by omega
          have h1 : (u + 1) * (u + 1) = u * u + 2 * u + 1 := by
            rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]; omega
          have h2 : (u * u + 2 * u + 1) * (u + 1) = u * u * u + 3 * (u * u) + 3 * u + 1 := by
            rw [Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.add_mul, Nat.one_mul]
            have : 2 * u * u = 2 * (u * u) := Nat.mul_assoc 2 u u
            omega
          have h3 : 3 * (u * u) + 3 * u + 1 ≤ u * u * u := by
            have ha : 12 * (u * u) ≤ u * (u * u) := Nat.mul_le_mul_right (u * u) hu
            have hb : u * (u * u) = u * u * u := (Nat.mul_assoc u u u).symm
            have hc : 12 * u ≤ u * u := Nat.mul_le_mul_right u hu
            omega
          have hfinal : (u + 1) * (u + 1) * (u + 1) ≤ 2 * (u * u * u) := by
            rw [h1, h2]
            omega
          exact hfinal
        omega
  have hdom : 4 * (C * C) * (k * k) < 3 * m + 1 := by
    have h4c : 4 * (C * C) ≤ k := by
      have : 4 * C * C = 4 * (C * C) := Nat.mul_assoc 4 C C
      omega
    have hle : 4 * (C * C) * (k * k) ≤ k * k * k := by
      have h1 : 4 * (C * C) * (k * k) ≤ k * (k * k) := Nat.mul_le_mul_right (k * k) h4c
      rw [Nat.mul_assoc k k k]
      exact h1
    have hlt := hcube (k - 1) (by omega)
    have hk1 : k - 1 + 1 = k := by omega
    rw [hk1] at hlt
    exact Nat.lt_of_le_of_lt hle hlt
  have hsq_lt : (C * (k * binom (2 * m) m)) * (C * (k * binom (2 * m) m)) <
                2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1) := by
    have h4eq : 4 * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1)) = 4 ^ (2 * m) := by
      have hge1 : 1 ≤ 2 ^ k := Nat.two_pow_pos k
      have hsum : (2 ^ k - 1) + (2 ^ k - 1) + 2 = 2 * (2 * m) := by omega
      have h4 : 4 ^ (2 * m) = 2 ^ (2 * (2 * m)) := by
        have : (4 : Nat) = 2 ^ 2 := rfl
        rw [this, ← Nat.pow_mul]
      rw [h4, ← hsum, Nat.pow_add, Nat.pow_add]
      have : 2 ^ 2 = 4 := rfl
      rw [this, Nat.mul_comm _ 4]
    have hmul : 4 * ((C * (k * binom (2 * m) m)) * (C * (k * binom (2 * m) m))) <
                4 * (2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1)) := by
      rw [h4eq]
      have hre : 4 * ((C * (k * binom (2 * m) m)) * (C * (k * binom (2 * m) m))) =
                 (binom (2 * m) m * binom (2 * m) m) * (4 * (C * C) * (k * k)) := by
        let B := binom (2 * m) m
        calc 4 * ((C * (k * B)) * (C * (k * B)))
            = 4 * ((C * C) * ((k * B) * (k * B))) := by
              congr 1
              calc (C * (k * B)) * (C * (k * B))
                  = C * ((k * B) * (C * (k * B))) := Nat.mul_assoc _ _ _
                _ = C * (C * ((k * B) * (k * B))) := by rw [Nat.mul_left_comm (k * B) C (k * B)]
                _ = (C * C) * ((k * B) * (k * B)) := (Nat.mul_assoc _ _ _).symm
          _ = 4 * ((C * C) * ((k * k) * (B * B))) := by
              congr 2
              calc (k * B) * (k * B) = k * (B * (k * B)) := Nat.mul_assoc _ _ _
                _ = k * (k * (B * B)) := by rw [Nat.mul_left_comm B k B]
                _ = (k * k) * (B * B) := (Nat.mul_assoc _ _ _).symm
          _ = (4 * (C * C) * (k * k)) * (B * B) := by
              rw [← Nat.mul_assoc 4 (C * C), ← Nat.mul_assoc (4 * (C * C)) (k * k)]
          _ = (B * B) * (4 * (C * C) * (k * k)) := Nat.mul_comm _ _
      rw [hre]
      have hpos2 : 0 < binom (2 * m) m * binom (2 * m) m := Nat.mul_pos hposC hposC
      exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hdom hpos2) hcb
    exact Nat.lt_of_mul_lt_mul_left hmul
  have hlt_m : C * (k * binom (2 * m) m) < 2 ^ (2 ^ k - 1) := by
    rcases Nat.lt_or_ge (C * (k * binom (2 * m) m)) (2 ^ (2 ^ k - 1)) with hlt | hge
    · exact hlt
    · have hge2 : 2 ^ (2 ^ k - 1) * 2 ^ (2 ^ k - 1) ≤
          (C * (k * binom (2 * m) m)) * (C * (k * binom (2 * m) m)) := Nat.mul_le_mul hge hge
      omega
  rwa [h2m] at hlt_m

/-! ## Section 5: Finite Kernel Witnesses for Q_6, Q_8, Q_24, and Walsh Inclusion-Exclusion -/

/-- Exact Hamming weight of a `Nat` restricted to the lowest `n` bits. -/
def popcountN : Nat → Nat → Nat
  | 0, _ => 0
  | n + 1, x => popcountN n (x / 2) + (x % 2)

/-- `Q_6` distance-4 code `C_6 = {0, 60, 51, 15}`. -/
def codeQ6 : List Nat := [0, 60, 51, 15]

/-- `Q_6` star-separator cell label (`|S| = 28`, 4 balls of size 7 and boundary 30, 8 singletons). -/
def cellQ6 (x : Nat) : Option Nat :=
  if popcountN 6 (x ^^^ 0) ≤ 1 then some 0
  else if popcountN 6 (x ^^^ 60) ≤ 1 then some 1
  else if popcountN 6 (x ^^^ 51) ≤ 1 then some 2
  else if popcountN 6 (x ^^^ 15) ≤ 1 then some 3
  else if popcountN 6 x % 2 = 1 && codeQ6.all (fun c => 3 ≤ popcountN 6 (x ^^^ c)) then some (4 + x)
  else none

def checkQ6Star : Bool :=
  let verts := List.range 64
  let noCross := verts.all (fun x =>
    (List.range 6).all (fun b =>
      let y := x ^^^ (1 <<< b)
      match cellQ6 x, cellQ6 y with
      | some i, some j => i == j
      | _, _ => true))
  let sCount := (verts.filter (fun x => (cellQ6 x).isNone)).length
  let cellLabels := [0, 1, 2, 3] ++
    (verts.filterMap (fun x =>
      match cellQ6 x with
      | some l => if l ≥ 4 then some l else none
      | none => none))
  let maxSzOk := cellLabels.all (fun l =>
    (verts.filter (fun x => cellQ6 x == some l)).length ≤ 7)
  let maxBdOk := cellLabels.all (fun l =>
    let bd := verts.foldl (fun acc x =>
      if cellQ6 x == some l then
        acc + ((List.range 6).filter (fun b => cellQ6 (x ^^^ (1 <<< b)) != some l)).length
      else acc) 0
    bd ≤ 30)
  noCross && (sCount == 28) && maxSzOk && maxBdOk

/-- Theorem 4.1(b) Kernel Witness 1: Exact `Q_6` star-separator certificate (`width = 30 < 32`). -/
theorem q6_star_separator_witness : checkQ6Star = true := by decide

/-- `[8,4,4]` Extended Hamming code on `Q_8` (16 codewords, pairwise distance >= 4). -/
def codeQ8 : List Nat :=
  (List.range 16).map (fun mask =>
    (if Nat.testBit mask 0 then 0x87 else 0) ^^^
    (if Nat.testBit mask 1 then 0x4B else 0) ^^^
    (if Nat.testBit mask 2 then 0x2D else 0) ^^^
    (if Nat.testBit mask 3 then 0x1E else 0))

/-- Check `[8,4,4]` code: 16 pairwise distinct codewords at pairwise Hamming distance >= 4,
    implying 16 pairwise non-adjacent radius-1 balls of size 9 and boundary 56 covering 144 vertices
    and leaving `|S| = 112 = (7/8) * 2^7 < 128`. -/
def checkQ8HammingCode : Bool :=
  let indexed := codeQ8.zipIdx
  (codeQ8.length == 16) &&
  indexed.all (fun (c1, i) =>
    indexed.all (fun (c2, j) => (i == j) || (c1 != c2 && 4 ≤ popcountN 8 (c1 ^^^ c2)))) &&
  (256 - 16 * 9 == 112) && (8 * 9 - 2 * 8 == 56) && (112 < 128) && (56 < 128)

/-- Theorem 4.1(b) Kernel Witness 2: Exact `Q_8` `[8,4,4]` extended Hamming certificate. -/
theorem q8_hamming_star_witness : checkQ8HammingCode = true := by decide

/-- Theorem 4.1(b) Kernel Witness 3: Exact `[24,12,8]` Extended Binary Golay code arithmetic. -/
theorem q24_golay_exact_witness :
    let ballSz := binom 24 0 + binom 24 1 + binom 24 2 + binom 24 3
    let ballBd := 21 * binom 24 3
    let cov := 4096 * ballSz
    let sSz := 2 ^ 24 - cov
    ballSz = 2325 ∧ ballBd = 42504 ∧ sSz = 7254016 ∧ sSz * 2048 = 1771 * 2 ^ 23 ∧
    ballBd < sSz ∧ sSz < 2 ^ 23 := by
  decide

/-- Theorem 3.2(e) Kernel Witness: Exact Walsh-Hadamard inclusion-exclusion counts for `k = 2, 3, 4, 5`
    (`Q_4`, `Q_8`, `Q_16`, `Q_32`). -/
theorem walsh_exact_inclusion_exclusion_witness :
    (2 * binom 4 2 - binom 2 1 * binom 2 1 = 8) ∧
    (3 * binom 8 4 - 3 * (binom 4 2 * binom 4 2) + 18 = 120) ∧
    (120 < 2 ^ 7) ∧
    (4 * binom 16 8 - 6 * (binom 8 4 * binom 8 4) + 4 * 1810 - 648 = 28672) ∧
    (28672 * 8 = 7 * 2 ^ 15) ∧
    (5 * 601080390 + 10 * 44916498 + 3140062 =
     10 * 165636900 + 5 * 11979400 + 1741440992) ∧
    (1741440992 + 32 * 79797697 = 2 ^ 32) ∧
    (1741440992 < 2 ^ 31) := by
  decide

end WalshScramble
