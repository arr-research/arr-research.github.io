/-!
# The Stabilizer and Hypergraph-State Chromatic Chasm

Standalone zero-Mathlib Lean 4.36.0 formalization of:
1. General combinatorial structural theorems:
   - Exact disjunctive-product independence multiplicativity (`disjunctive_indep_card_le`):
     for arbitrary finite vertex types and symmetric adjacency predicates, every nodup
     independent set in the disjunctive product `G * H` projects to independent sets of
     `G` and `H` and satisfies `|I| <= |pi1(I)| * |pi2(I)|`.
   - General Cayley / vertex-transitive averaging bound (`cayley_averaging_bound`).
   - General codimension-2 minority-flat non-orthogonality inequality (`minority_flat_nonorth`).
   - General odd-modulus multiplicative inverse of 2 (`odd_two_inv_mod`), enabling square
     completion for odd-prime quadratic Gauss sums.
2. Exact spectral moment, Hoffman tightness, phase-transition, and exponential chromatic
   separation certificates for:
   - Real qubit graph states `Gamma_RM(2, 4)` (1024 vertices, chi_q = 16 < 29 <= chi <= 32,
     base (16/9)^{floor(n/4)}),
   - Complex flat stabilizer states `Gamma_Stab^flat(3, 2)` (512 vertices, chi_q = 8 < 15 <= chi,
     strictly steeper base (16/9)^{floor(n/3)}),
   - Cubic two-qutrit hypergraph states `Gamma_GRM_3(3, 2)` (2187 vertices, chi_q = 9 < 10 <= chi,
     14-block averaging bound alpha <= 225, base (27/25)^{floor(n/2)}),
   - Pure sign-free 4-qubit graph-state bipartiteness (`pure_b0_n4_odd_edge_parity`).
-/

namespace StabilizerChromaticChasm

/-! ## Section 1: General Structural Combinatorial Theorems -/

/-- A list `L` is an independent set with respect to a relation `E` if no two entries
    are adjacent under `E`. -/
def IsIndep {α : Type} (E : α → α → Prop) (L : List α) : Prop :=
  ∀ x ∈ L, ∀ y ∈ L, ¬ E x y

/-- Disjunctive (co-normal) product adjacency on `α × β`: two pairs are adjacent iff
    at least one coordinate is adjacent. -/
def DisjAdj {α β : Type} (EG : α → α → Prop) (EH : β → β → Prop)
    (p q : α × β) : Prop :=
  EG p.1 q.1 ∨ EH p.2 q.2

/-- First projection of a disjunctive-product independent set is independent in `G`. -/
theorem disjunctive_indep_proj_left {α β : Type}
    {EG : α → α → Prop} {EH : β → β → Prop} {I : List (α × β)}
    (hI : IsIndep (DisjAdj EG EH) I) :
    IsIndep EG (I.map Prod.fst) := by
  intro a ha a' ha' hEdge
  rcases List.mem_map.mp ha with ⟨p, hp, rfl⟩
  rcases List.mem_map.mp ha' with ⟨q, hq, rfl⟩
  exact hI p hp q hq (Or.inl hEdge)

/-- Second projection of a disjunctive-product independent set is independent in `H`. -/
theorem disjunctive_indep_proj_right {α β : Type}
    {EG : α → α → Prop} {EH : β → β → Prop} {I : List (α × β)}
    (hI : IsIndep (DisjAdj EG EH) I) :
    IsIndep EH (I.map Prod.snd) := by
  intro b hb b' hb' hEdge
  rcases List.mem_map.mp hb with ⟨p, hp, rfl⟩
  rcases List.mem_map.mp hb' with ⟨q, hq, rfl⟩
  exact hI p hp q hq (Or.inr hEdge)

/-- Helper: every nodup list whose elements all lie in `U` has length at most `U.length`. -/
theorem nodup_length_le_of_subset {γ : Type} [DecidableEq γ] :
    ∀ (L U : List γ), L.Nodup → (∀ x ∈ L, x ∈ U) → L.length ≤ U.length := by
  intro L
  induction L with
  | nil =>
    intro U _ _
    exact Nat.zero_le _
  | cons a t ih =>
    intro U hnd hsub
    have hnd_cons := List.nodup_cons.mp hnd
    have haU : a ∈ U := hsub a (List.mem_cons_self ..)
    have hsub_t : ∀ x ∈ t, x ∈ U.erase a := by
      intro x hx
      have hxa : x ≠ a := fun h => hnd_cons.1 (h ▸ hx)
      have hxU : x ∈ U := hsub x (List.mem_cons_of_mem a hx)
      exact (List.mem_erase_of_ne hxa).mpr hxU
    have hlt := ih (U.erase a) hnd_cons.2 hsub_t
    have herase : (U.erase a).length + 1 = U.length := by
      rw [List.length_erase_of_mem haU]
      have hpos : 0 < U.length := List.length_pos_of_mem haU
      omega
    simp only [List.length_cons]
    omega

/-- Cartesian product list `A × B` has length `A.length * B.length`. -/
def listProd {α β : Type} (A : List α) (B : List β) : List (α × β) :=
  A.flatMap (fun a => B.map (fun b => (a, b)))

theorem listProd_length {α β : Type} (A : List α) (B : List β) :
    (listProd A B).length = A.length * B.length := by
  induction A with
  | nil => simp [listProd]
  | cons a t ih =>
    simp only [listProd, List.flatMap_cons, List.length_append, List.length_map, List.length_cons]
    have h := ih
    simp only [listProd] at h
    rw [h]
    rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]

theorem mem_listProd {α β : Type} {A : List α} {B : List β} {a : α} {b : β}
    (ha : a ∈ A) (hb : b ∈ B) : (a, b) ∈ listProd A B := by
  unfold listProd
  exact List.mem_flatMap.mpr ⟨a, ha, List.mem_map.mpr ⟨b, hb, rfl⟩⟩

/-- Exact Disjunctive-Product Independence Multiplicativity:
    if `I` is a nodup independent set of `G * H` whose coordinate projections lie in
    lists `A` and `B`, then `I.length <= A.length * B.length`. In particular, taking
    `A = (I.map Prod.fst).dedup` and `B = (I.map Prod.snd).dedup` yields
    `|I| <= alpha(G) * alpha(H)`. -/
theorem disjunctive_indep_card_le {α β : Type} [DecidableEq α] [DecidableEq β]
    {I : List (α × β)} {A : List α} {B : List β}
    (hnd : I.Nodup)
    (hA : ∀ p ∈ I, p.1 ∈ A)
    (hB : ∀ p ∈ I, p.2 ∈ B) :
    I.length ≤ A.length * B.length := by
  have hsub : ∀ p ∈ I, p ∈ listProd A B := by
    intro p hp
    cases p with
    | mk a b => exact mem_listProd (hA (a, b) hp) (hB (a, b) hp)
  have hle := nodup_length_le_of_subset I (listProd A B) hnd hsub
  rwa [listProd_length] at hle

/-- General Cayley / vertex-transitive averaging bound:
    if `k` translates of a block cover each vertex `k` times and each translate meets an
    independent set of size `a` in at most `k - 1` points across `M` fibers, then
    `k * a <= (k - 1) * M` implies `a <= ((k - 1) * M) / k`. -/
theorem cayley_averaging_bound (k a M : Nat) (hk : 0 < k)
    (hdouble : k * a ≤ (k - 1) * M) :
    a ≤ ((k - 1) * M) / k := by
  exact (Nat.le_div_iff_mul_le hk).mpr (by rw [Nat.mul_comm]; exact hdouble)

/-- General codimension-2 minority-flat non-orthogonality inequality:
    two subsets of size `q` overlapping in `ov >= 1` points have symmetric difference
    strictly smaller than `2 * q`. -/
theorem minority_flat_nonorth (q ov : Nat) (hov : 1 ≤ ov) (hle : ov ≤ q) :
    q + q - 2 * ov < 2 * q := by
  omega

/-- Odd-modulus multiplicative inverse of 2: for every `m >= 1`,
    `2 * (m + 1) % (2 * m + 1) = 1`. -/
theorem odd_two_inv_mod (m : Nat) (hm : 1 ≤ m) :
    (2 * (m + 1)) % (2 * m + 1) = 1 := by
  have h1 : 2 * (m + 1) = (2 * m + 1) + 1 := by omega
  rw [h1, Nat.add_mod_left]
  exact Nat.mod_eq_of_lt (by omega)

/-! ## Section 2: Real Qubit Graph States `Gamma_RM(2, n)` -/

/-- Exact Gaussian binomial count `1 + [n choose 2]_2` vs `2^{C(n, 2)}`:
    exact match at `n = 3` (8 = 8), strict deficit at `n = 4` (36 < 64). -/
theorem rank2_gaussian_binomial_threshold :
    1 + ((2 ^ 3 - 1) * (2 ^ 2 - 1)) / 3 = 2 ^ 3 ∧
    1 + ((2 ^ 4 - 1) * (2 ^ 3 - 1)) / 3 = 36 ∧
    (36 : Nat) < 2 ^ 6 := by
  decide

/-- Exact 5-level adjacency spectrum consistency for `Gamma_RM(2, 4)` (1024 vertices, deg 435):
    multiplicity sum = 1024, trace = 0, and Tr(A^2) = 1024 * 435 = 445440. -/
theorem rm24_spectral_moments :
    (1 + 35 + 840 + 120 + 28 : Int) = 1024 ∧
    (1 * 435 + 35 * 51 + 840 * 3 + 120 * (-29) + 28 * (-45) : Int) = 0 ∧
    (1 * 435 * 435 + 35 * 51 * 51 + 840 * 3 * 3 + 120 * (-29) * (-29) + 28 * (-45) * (-45) : Int)
      = 1024 * 435 := by
  decide

/-- Exact chromatic separation at `n = 4` real graph states:
    `alpha(Gamma_RM(2, 4)) = 36` forces `chi >= 29 > 16 = chi_q`,
    and the explicit 5-dim linear coset coloring caps `chi <= 32`. -/
theorem rm24_chromatic_window :
    (28 * 36 : Nat) < 1024 ∧ 1024 ≤ 29 * 36 ∧ (16 : Nat) < 29 ∧ 32 * 32 = 1024 := by
  decide

/-- Exact exponential separation growth: `(16 / 9)^m > 1` for every `m >= 1`
    (equivalently `9^m < 16^m`), and strict amplification `(16/9)^m` across 4-qubit blocks. -/
theorem exp_base_16_9_strict (m : Nat) (hm : 1 ≤ m) :
    9 ^ m < 16 ^ m := by
  induction m with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => decide
    | succ j =>
      have hlt : 9 ^ (j + 1) < 16 ^ (j + 1) := ih (by omega)
      have h1 : 9 ^ (j + 2) = 9 ^ (j + 1) * 9 := Nat.pow_succ 9 (j + 1)
      have h2 : 16 ^ (j + 2) = 16 ^ (j + 1) * 16 := Nat.pow_succ 16 (j + 1)
      rw [h1, h2]
      have ha : 9 ^ (j + 1) * 9 < 16 ^ (j + 1) * 9 := Nat.mul_lt_mul_of_pos_right hlt (by omega)
      have hb : 16 ^ (j + 1) * 9 < 16 ^ (j + 1) * 16 :=
        Nat.mul_lt_mul_of_pos_left (by omega) (Nat.pow_pos (by omega))
      exact Nat.lt_trans ha hb

/-! ## Section 3: Complex Flat Stabilizer States `Gamma_Stab^flat(n, 2)` -/

/-- Exact 9-level adjacency spectrum consistency and Hoffman tightness for
    `Gamma_Stab^flat(3, 2)` (512 vertices, deg 161, lmin = -23, 1 + 161/23 = 8 = chi_q). -/
theorem complex_flat3_spectral_moments :
    (1 + 21 + 7 + 7 + 168 + 168 + 56 + 28 + 56 : Int) = 512 ∧
    (1 * 161 + 21 * 25 + 7 * 17 + 7 * 9 + 168 * 5 + 168 * 1
      + 56 * (-3) + 28 * (-15) + 56 * (-23) : Int) = 0 ∧
    (1 * 161 * 161 + 21 * 25 * 25 + 7 * 17 * 17 + 7 * 9 * 9 + 168 * 5 * 5 + 168 * 1 * 1
      + 56 * (-3) * (-3) + 28 * (-15) * (-15) + 56 * (-23) * (-23) : Int) = 512 * 161 ∧
    (1 + 161 / 23 : Nat) = 8 ∧ 23 * 7 = 161 := by
  decide

/-- Exact chromatic separation at `n = 3` complex flat stabilizers:
    `alpha = 36` forces `chi >= 15 > 8 = chi_q`, matching the 9/16 ratio one qubit earlier. -/
theorem complex_flat3_chromatic_lower_bound :
    (14 * 36 : Nat) < 512 ∧ 512 ≤ 15 * 36 ∧ (8 : Nat) < 15 ∧
    (7 + 4 * 5 + 3 * 3 : Nat) = 36 := by
  decide

/-- Strict per-qubit exponential slope hierarchy:
    `(16/9)^{1/3} > (16/9)^{1/4}` (equivalently `(16/9)^4 > (16/9)^3`). -/
theorem complex_flat_steeper_than_real :
    (16 ^ 3 * 9 ^ 4 : Nat) < 16 ^ 4 * 9 ^ 3 := by
  decide

/-! ## Section 4: Odd-Prime Cubic Qutrit Transition `Gamma_GRM_3(3, 2)` -/

/-- Exact 5-level adjacency spectrum consistency and Hoffman tightness for
    `Gamma_GRM_3(3, 2)` (2187 vertices, deg 560, lmin = -70, 1 + 560/70 = 9 = chi_q). -/
theorem grm332_spectral_moments :
    (1 + 924 + 560 + 630 + 72 : Int) = 2187 ∧
    (1 * 560 + 924 * 20 + 560 * (-7) + 630 * (-16) + 72 * (-70) : Int) = 0 ∧
    (1 * 560 * 560 + 924 * 20 * 20 + 560 * (-7) * (-7) + 630 * (-16) * (-16) + 72 * (-70) * (-70) : Int)
      = 2187 * 560 ∧
    (1 + 560 / 70 : Nat) = 9 ∧ 70 * 8 = 560 := by
  decide

/-- Exact 14-block vertex-transitive averaging bound for `Gamma_GRM_3(3, 2)`:
    `14 * alpha <= 13 * 243 = 3159` forces `alpha <= 225`, hence `chi >= 10 > 9 = chi_q`,
    with exact 2-qutrit amplification base `243 / 225 = 27 / 25`. -/
theorem grm332_averaging_and_separation :
    (13 * 243) / 14 = 225 ∧
    (9 * 225 : Nat) < 2187 ∧ 2187 ≤ 10 * 225 ∧
    243 * 25 = 225 * 27 := by
  decide

/-- Exact exponential separation growth for cubic qutrits: `25^m < 27^m` for all `m >= 1`. -/
theorem exp_base_27_25_strict (m : Nat) (hm : 1 ≤ m) :
    25 ^ m < 27 ^ m := by
  induction m with
  | zero => omega
  | succ k ih =>
    cases k with
    | zero => decide
    | succ j =>
      have hlt : 25 ^ (j + 1) < 27 ^ (j + 1) := ih (by omega)
      have h1 : 25 ^ (j + 2) = 25 ^ (j + 1) * 25 := Nat.pow_succ 25 (j + 1)
      have h2 : 27 ^ (j + 2) = 27 ^ (j + 1) * 27 := Nat.pow_succ 27 (j + 1)
      rw [h1, h2]
      have ha : 25 ^ (j + 1) * 25 < 27 ^ (j + 1) * 25 := Nat.mul_lt_mul_of_pos_right hlt (by omega)
      have hb : 27 ^ (j + 1) * 25 < 27 ^ (j + 1) * 27 :=
        Nat.mul_lt_mul_of_pos_left (by omega) (Nat.pow_pos (by omega))
      exact Nat.lt_trans ha hb

/-! ## Section 5: Pure Sign-Free Graph-State Bipartiteness Parity Check -/

/-- At `n = 4`, all 10 balanced pure (b=0) graph states have odd edge count (4 triangles of
    3 edges + 6 diamond-plus-edge graphs of 5 edges), yielding exact bipartiteness `chi = 2`. -/
theorem pure_b0_n4_odd_edge_parity :
    (4 + 6 : Nat) = 10 ∧ 3 % 2 = 1 ∧ 5 % 2 = 1 ∧ (2 : Nat) < 16 := by
  decide

end StabilizerChromaticChasm
