/-
  CriticalSparseQ2Core.lean — Standalone Mathlib-free Constructive Lean 4.36.0 Core
  Frontier F26 (ARR-2026-35FG77E8VH8PXTTR):
  "Complete Characterization of Two Distinct Eigenvalues at the Critical
   Sparse-Complement Boundary e(Gbar) = n - 2 via Faithful Chord Lifts
   and Closed-Form Spectral Drops"

  Strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
  compiles with `lean -DwarningAsError=true`.
-/

namespace CriticalSparseQ2

-- ============================================================================
-- Section 1: Constructive Finite Integer Summation Primitives
-- ============================================================================

def intSum : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | m + 1, f => intSum m f + f m

theorem intSum_congr : ∀ (m : Nat) (f g : Nat → Int),
    (∀ k, k < m → f k = g k) → intSum m f = intSum m g
  | 0, _, _, _ => rfl
  | m + 1, f, g, h => by
      simp only [intSum]
      have h1 : intSum m f = intSum m g :=
        intSum_congr m f g (fun k hk => h k (Nat.lt_succ_of_lt hk))
      have h2 : f m = g m := h m (Nat.lt_succ_self m)
      rw [h1, h2]

theorem intSum_zero : ∀ (m : Nat) (f : Nat → Int),
    (∀ k, k < m → f k = 0) → intSum m f = 0
  | 0, _, _ => rfl
  | m + 1, f, h => by
      simp only [intSum]
      rw [intSum_zero m f (fun k hk => h k (Nat.lt_succ_of_lt hk)), h m (Nat.lt_succ_self m)]
      rfl

theorem intSum_add : ∀ (m : Nat) (f g : Nat → Int),
    intSum m (fun k => f k + g k) = intSum m f + intSum m g
  | 0, _, _ => rfl
  | m + 1, f, g => by
      simp only [intSum]
      rw [intSum_add m f g]
      omega

theorem intSum_sub : ∀ (m : Nat) (f g : Nat → Int),
    intSum m (fun k => f k - g k) = intSum m f - intSum m g
  | 0, _, _ => rfl
  | m + 1, f, g => by
      simp only [intSum]
      rw [intSum_sub m f g]
      omega

theorem intSum_mul_left : ∀ (m : Nat) (c : Int) (f : Nat → Int),
    intSum m (fun k => c * f k) = c * intSum m f
  | 0, _, _ => by simp [intSum]
  | m + 1, c, f => by
      simp only [intSum]
      rw [intSum_mul_left m c f, Int.mul_add]

theorem intSum_mul_right : ∀ (m : Nat) (f : Nat → Int) (c : Int),
    intSum m (fun k => f k * c) = intSum m f * c
  | 0, _, _ => by simp [intSum]
  | m + 1, f, c => by
      simp only [intSum]
      rw [intSum_mul_right m f c, Int.add_mul]

theorem intSum_single : ∀ (m w : Nat) (f : Nat → Int),
    w < m → (∀ k, k < m → k ≠ w → f k = 0) → intSum m f = f w
  | 0, _, _, hw, _ => False.elim (Nat.not_lt_zero _ hw)
  | m + 1, w, f, hw, hzero => by
      simp only [intSum]
      by_cases hwm : w = m
      · subst hwm
        rw [intSum_zero w f (fun k hk => hzero k (Nat.lt_succ_of_lt hk) (Nat.ne_of_lt hk))]
        omega
      · have hw' : w < m := by omega
        rw [intSum_single m w f hw' (fun k hk hne => hzero k (Nat.lt_succ_of_lt hk) hne)]
        rw [hzero m (Nat.lt_succ_self m) (Ne.symm hwm)]
        omega

theorem intSum_swap : ∀ (m p : Nat) (F : Nat → Nat → Int),
    intSum m (fun i => intSum p (fun j => F i j)) =
    intSum p (fun j => intSum m (fun i => F i j))
  | 0, p, F => by
      simp only [intSum]
      exact (intSum_zero p (fun _ => 0) (fun _ _ => rfl)).symm
  | m + 1, p, F => by
      simp only [intSum]
      rw [intSum_swap m p F, ← intSum_add p]

def delta (i j : Nat) : Int := if i = j then 1 else 0

private theorem int_mul4_swap (a b c d : Int) : a * b * (c * d) = a * d * (b * c) := by
  calc a * b * (c * d)
      = a * (b * (c * d)) := Int.mul_assoc a b (c * d)
    _ = a * ((b * c) * d) := by rw [← Int.mul_assoc b c d]
    _ = a * (d * (b * c)) := by rw [Int.mul_comm (b * c) d]
    _ = a * d * (b * c) := (Int.mul_assoc a d (b * c)).symm

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hle : a ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle

-- ============================================================================
-- Section 2: Lemma 2.1 — Exact Scaled Parseval-Involution Identity (General n, d)
-- ============================================================================

def rowDot (d : Nat) (U : Nat → Nat → Int) (i j : Nat) : Int :=
  intSum d (fun k => U i k * U j k)

def colDot (n : Nat) (U : Nat → Nat → Int) (a b : Nat) : Int :=
  intSum n (fun t => U t a * U t b)

def scaledInv (d : Nat) (S : Int) (U : Nat → Nat → Int) (i j : Nat) : Int :=
  2 * rowDot d U i j - S * delta i j

/-- **Lemma 2.1(a):** Symmetry of the scaled involution `Q = 2 U U^T - S I_n`. -/
theorem lemma_2_1_scaledInv_symm (d : Nat) (S : Int) (U : Nat → Nat → Int) (i j : Nat) :
    scaledInv d S U i j = scaledInv d S U j i := by
  unfold scaledInv rowDot delta
  have h1 : intSum d (fun k => U i k * U j k) = intSum d (fun k => U j k * U i k) :=
    intSum_congr d _ _ (fun k _ => Int.mul_comm _ _)
  rw [h1]
  by_cases h : i = j
  · subst h; simp
  · have h' : j ≠ i := Ne.symm h
    simp [h, h']

/-- **Lemma 2.1(b) (Universal Parseval-to-Involution Identity):**
    For arbitrary `n, d : Nat`, `S : Int`, and `U : Nat → Nat → Int`,
    if `U^T U = S · I_d`, then `Q = 2 U U^T - S I_n` satisfies `Q^2 = S^2 · I_n`
    for all `i, j < n`. -/
theorem lemma_2_1_parseval_to_involution (n d : Nat) (S : Int) (U : Nat → Nat → Int)
    (hParseval : ∀ a b, a < d → b < d → colDot n U a b = S * delta a b)
    (i j : Nat) (hi : i < n) (hj : j < n) :
    intSum n (fun t => scaledInv d S U i t * scaledInv d S U t j) = S * S * delta i j := by
  -- First compute ∑_t rowDot(i, t) * rowDot(t, j) = S * rowDot(i, j)
  have hP2 : intSum n (fun t => rowDot d U i t * rowDot d U t j) = S * rowDot d U i j := by
    have h1 : intSum n (fun t => rowDot d U i t * rowDot d U t j) =
              intSum n (fun t => intSum d (fun a => intSum d (fun b => (U i a * U j b) * (U t a * U t b)))) := by
      apply intSum_congr n
      intro t _
      unfold rowDot
      rw [← intSum_mul_right d]
      apply intSum_congr d
      intro a _
      rw [← intSum_mul_left d]
      apply intSum_congr d
      intro b _
      rw [int_mul4_swap (U i a) (U t a) (U t b) (U j b), Int.mul_comm (U t a) (U t b)]
    rw [h1, intSum_swap n d]
    have h2 : intSum d (fun a => intSum n (fun t => intSum d (fun b => (U i a * U j b) * (U t a * U t b)))) =
              intSum d (fun a => S * (U i a * U j a)) := by
      apply intSum_congr d
      intro a ha
      rw [intSum_swap n d]
      have h3 : intSum d (fun b => intSum n (fun t => (U i a * U j b) * (U t a * U t b))) =
                intSum d (fun b => (U i a * U j b) * (S * delta a b)) := by
        apply intSum_congr d
        intro b hb
        rw [intSum_mul_left n]
        exact congrArg (fun z => (U i a * U j b) * z) (hParseval a b ha hb)
      rw [h3]
      have h4 := intSum_single d a (fun b => (U i a * U j b) * (S * delta a b)) ha (fun b _ hne => by
        have hne' : a ≠ b := Ne.symm hne
        simp [delta, hne'])
      rw [h4]
      simp [delta]
      exact Int.mul_comm _ _
    rw [h2, intSum_mul_left d]
    rfl
  -- Expand Q_{it} Q_{tj} = 4 P_{it} P_{tj} - 2 S delta_{it} P_{tj} - 2 S P_{it} delta_{tj} + S^2 delta_{it} delta_{tj}
  have hexp : intSum n (fun t => scaledInv d S U i t * scaledInv d S U t j) =
      intSum n (fun t => 4 * (rowDot d U i t * rowDot d U t j)
        - 2 * S * (delta i t * rowDot d U t j)
        - 2 * S * (rowDot d U i t * delta t j)
        + S * S * (delta i t * delta t j)) := by
    apply intSum_congr n
    intro t _
    unfold scaledInv
    have hmul : (2 * rowDot d U i t - S * delta i t) * (2 * rowDot d U t j - S * delta t j) =
        4 * (rowDot d U i t * rowDot d U t j)
        - 2 * S * (delta i t * rowDot d U t j)
        - 2 * S * (rowDot d U i t * delta t j)
        + S * S * (delta i t * delta t j) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have e1 : 2 * rowDot d U i t * (2 * rowDot d U t j) = 4 * (rowDot d U i t * rowDot d U t j) := by
        have : 2 * rowDot d U i t * (2 * rowDot d U t j) = (2 * 2) * (rowDot d U i t * rowDot d U t j) := by
          rw [Int.mul_assoc 2, ← Int.mul_assoc (rowDot d U i t), Int.mul_comm (rowDot d U i t) 2,
              Int.mul_assoc 2, ← Int.mul_assoc 2]
        exact this
      have e2 : 2 * rowDot d U i t * (S * delta t j) = 2 * S * (rowDot d U i t * delta t j) := by
        rw [Int.mul_assoc 2, ← Int.mul_assoc (rowDot d U i t), Int.mul_comm (rowDot d U i t) S,
            Int.mul_assoc S, ← Int.mul_assoc 2]
      have e3 : S * delta i t * (2 * rowDot d U t j) = 2 * S * (delta i t * rowDot d U t j) := by
        rw [Int.mul_assoc S, ← Int.mul_assoc (delta i t), Int.mul_comm (delta i t) 2,
            Int.mul_assoc 2, ← Int.mul_assoc S, Int.mul_comm S 2]
      have e4 : S * delta i t * (S * delta t j) = S * S * (delta i t * delta t j) := by
        rw [Int.mul_assoc S, ← Int.mul_assoc (delta i t), Int.mul_comm (delta i t) S,
            Int.mul_assoc S, ← Int.mul_assoc S]
      rw [e1, e2, e3, e4]
      omega
    exact hmul
  rw [hexp, intSum_add, intSum_sub, intSum_sub]
  rw [intSum_mul_left n 4, intSum_mul_left n (2 * S), intSum_mul_left n (2 * S), intSum_mul_left n (S * S)]
  have hD1 : intSum n (fun t => delta i t * rowDot d U t j) = rowDot d U i j := by
    rw [intSum_single n i _ hi (fun t _ hne => by simp [delta, Ne.symm hne])]
    simp [delta]
  have hD2 : intSum n (fun t => rowDot d U i t * delta t j) = rowDot d U i j := by
    rw [intSum_single n j _ hj (fun t _ hne => by simp [delta, hne])]
    simp [delta]
  have hD3 : intSum n (fun t => delta i t * delta t j) = delta i j := by
    rw [intSum_single n i _ hi (fun t _ hne => by simp [delta, Ne.symm hne])]
    simp [delta]
  rw [hP2, hD1, hD2, hD3]
  have hc1 : 4 * (S * rowDot d U i j) = 2 * S * rowDot d U i j + 2 * S * rowDot d U i j := by
    rw [Int.mul_assoc 2 S (rowDot d U i j)]
    omega
  omega

-- ============================================================================
-- Section 3: Lemma 2.2 — Exact Obstructions at e(Gbar) = n - 2
-- ============================================================================

/-- **Lemma 2.2(a) (Unique Common Neighbor Obstruction):**
    If `Q` satisfies `(Q^2)_{uv} = 0` and there is a unique index `w < n` with
    `Q u w * Q w v ≠ 0`, contradiction! Hence no real symmetric orthogonal
    involution can realize a graph with a non-edge having a unique common neighbor. -/
theorem lemma_2_2_ucn_obstruction (n u v w : Nat) (Q : Nat → Nat → Int)
    (hw : w < n)
    (hQ2_zero : intSum n (fun t => Q u t * Q t v) = 0)
    (huniq : ∀ t, t < n → t ≠ w → Q u t * Q t v = 0)
    (hprod_ne : Q u w * Q w v ≠ 0) : False := by
  have hsum := intSum_single n w (fun t => Q u t * Q t v) hw huniq
  rw [hsum] at hQ2_zero
  exact hprod_ne hQ2_zero

/-- **Lemma 2.2(a) Arithmetic (Double-Star Edge Saturation):**
    If a graph `H` on `n` vertices has `e = n - 2` edges, and edge `uv` has
    `c_union ≥ n - 3` other vertices in `N_H(u) ∪ N_H(v) \ {u, v}` with `c_both`
    common neighbors in `H` and `e_out` edges not incident to `{u, v}`,
    then `c_both = 0` and `e_out = 0` (so `H = S(a, b) ⊔ K_1`). -/
theorem lemma_2_2_double_star_arith (n c_union c_both e_out : Nat)
    (hn : 4 ≤ n)
    (hunion : n - 3 ≤ c_union)
    (hcount : 1 + c_union + c_both + e_out ≤ n - 2) :
    c_union = n - 3 ∧ c_both = 0 ∧ e_out = 0 :=
  ⟨by omega, by omega, by omega⟩

/-- **Lemma 2.2(b) (No Three Pairwise Orthogonal Nonzero Vectors in Z^2):**
    Core rank-2 obstruction ruling out `K_3 ⊆ Gbar` at `n = 5` (`⌊5/2⌋ = 2`). -/
theorem lemma_2_2_no_three_orthog_Z2 (x1 y1 x2 y2 x3 y3 : Int)
    (h1 : x1 ≠ 0 ∨ y1 ≠ 0)
    (h2 : x2 ≠ 0 ∨ y2 ≠ 0)
    (h3 : x3 ≠ 0 ∨ y3 ≠ 0)
    (h12 : x1 * x2 + y1 * y2 = 0)
    (h13 : x1 * x3 + y1 * y3 = 0)
    (h23 : x2 * x3 + y2 * y3 = 0) : False := by
  -- From h12 and h13, (x1*x2 + y1*y2)*y3 - (x1*x3 + y1*y3)*y2 = x1*(x2*y3 - x3*y2) = 0
  -- and similarly y1*(x2*y3 - x3*y2) = 0, so det = x2*y3 - x3*y2 = 0!
  have hdet_x1 : x1 * (x2 * y3 - x3 * y2) = 0 := by
    have e : x1 * (x2 * y3 - x3 * y2) = (x1 * x2 + y1 * y2) * y3 - (x1 * x3 + y1 * y3) * y2 := by
      rw [Int.mul_sub, Int.add_mul, Int.add_mul]
      have a1 : x1 * (x2 * y3) = x1 * x2 * y3 := (Int.mul_assoc _ _ _).symm
      have a2 : x1 * (x3 * y2) = x1 * x3 * y2 := (Int.mul_assoc _ _ _).symm
      have a3 : y1 * y2 * y3 = y1 * y3 * y2 := by
        rw [Int.mul_assoc, Int.mul_comm y2 y3, ← Int.mul_assoc]
      rw [a1, a2, a3]; omega
    rw [e, h12, h13]; simp
  have hdet_y1 : y1 * (x2 * y3 - x3 * y2) = 0 := by
    have e : y1 * (x2 * y3 - x3 * y2) = (x1 * x3 + y1 * y3) * x2 - (x1 * x2 + y1 * y2) * x3 := by
      rw [Int.mul_sub, Int.add_mul, Int.add_mul]
      have a1 : y1 * (x2 * y3) = y1 * y3 * x2 := by
        rw [Int.mul_comm x2 y3, ← Int.mul_assoc]
      have a2 : y1 * (x3 * y2) = y1 * y2 * x3 := by
        rw [Int.mul_comm x3 y2, ← Int.mul_assoc]
      have a3 : x1 * x3 * x2 = x1 * x2 * x3 := by
        rw [Int.mul_assoc, Int.mul_comm x3 x2, ← Int.mul_assoc]
      rw [a1, a2, a3]; omega
    rw [e, h12, h13]; simp
  have hdet : x2 * y3 - x3 * y2 = 0 := by
    rcases h1 with hx1 | hy1
    · rcases Int.mul_eq_zero.mp hdet_x1 with h | h
      · exact False.elim (hx1 h)
      · exact h
    · rcases Int.mul_eq_zero.mp hdet_y1 with h | h
      · exact False.elim (hy1 h)
      · exact h
  -- Now (x2*x3 + y2*y3)^2 + (x2*y3 - x3*y2)^2 = (x2^2 + y2^2) * (x3^2 + y3^2) = 0!
  have hsq : (x2 * x2 + y2 * y2) * (x3 * x3 + y3 * y3) =
      (x2 * x3 + y2 * y3) * (x2 * x3 + y2 * y3) + (x2 * y3 - x3 * y2) * (x2 * y3 - x3 * y2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have t1 : x2 * x2 * (x3 * x3) = x2 * x3 * (x2 * x3) := by
      rw [int_mul4_swap x2 x2 x3 x3]
    have t2 : y2 * y2 * (y3 * y3) = y2 * y3 * (y2 * y3) := by
      rw [int_mul4_swap y2 y2 y3 y3]
    have t3 : x2 * x2 * (y3 * y3) = x2 * y3 * (x2 * y3) := by
      rw [int_mul4_swap x2 x2 y3 y3]
    have t4 : y2 * y2 * (x3 * x3) = x3 * y2 * (x3 * y2) := by
      rw [Int.mul_comm (y2 * y2) (x3 * x3), int_mul4_swap x3 x3 y2 y2]
    have c1 : x2 * x3 * (y2 * y3) = x2 * y3 * (x3 * y2) := by
      rw [int_mul4_swap x2 x3 y2 y3]
    have c2 : y2 * y3 * (x2 * x3) = x3 * y2 * (x2 * y3) := by
      rw [Int.mul_comm (y2 * y3) (x2 * x3), Int.mul_comm (x3 * y2) (x2 * y3)]
      exact c1
    rw [t1, t2, t3, t4, c1, c2]
    omega
  rw [h23, hdet] at hsq
  simp only [Int.mul_zero, Int.add_zero] at hsq
  have hpos : ∀ a b : Int, (a ≠ 0 ∨ b ≠ 0) → 0 < a * a + b * b := by
    intro a b hab
    have ha : 0 ≤ a * a := int_sq_nonneg a
    have hb : 0 ≤ b * b := int_sq_nonneg b
    rcases hab with ha0 | hb0
    · have : a * a ≠ 0 := fun hz => ha0 (by rcases Int.mul_eq_zero.mp hz with h | h <;> exact h)
      omega
    · have : b * b ≠ 0 := fun hz => hb0 (by rcases Int.mul_eq_zero.mp hz with h | h <;> exact h)
      omega
  have hp2 := hpos x2 y2 h2
  have hp3 := hpos x3 y3 h3
  have hprod : 0 < (x2 * x2 + y2 * y2) * (x3 * x3 + y3 * y3) := Int.mul_pos hp2 hp3
  omega

/-- **Lemma 2.2(b) Arithmetic (Exact Clique-Rank Threshold at `n ≥ 6`):**
    At `e(H) = n - 2`, a clique `K_s ⊆ H` satisfies `s*(s-1) ≤ 2*(n-2)`,
    which forces `2*s ≤ n` (i.e., `s ≤ ⌊n/2⌋`) for EVERY `n ≥ 6`! -/
theorem lemma_2_2_clique_threshold_ge6 (n s : Nat) (hn : 6 ≤ n)
    (hedge : s * (s - 1) ≤ 2 * (n - 2)) : 2 * s ≤ n := by
  by_cases hs : s ≤ 3
  · omega
  · have hs4 : 4 ≤ s := by omega
    -- For s ≥ 4, s * (s - 1) ≥ 4 * s - 4 = 2 * (2 * s - 2)!
    have hmul : 4 * (s - 1) ≤ s * (s - 1) := Nat.mul_le_mul_right (s - 1) hs4
    omega

theorem lemma_2_2_clique_exception_n5 : 3 * (3 - 1) ≤ 2 * (5 - 2) ∧ 5 < 2 * 3 :=
  ⟨by decide, by decide⟩

-- ============================================================================
-- Section 4: Lemma 2.3 — 1-Chord-1-Dimension Faithful Lift (General d)
-- ============================================================================

def chordLift (d a b : Nat) (U : Nat → Nat → Int) (i k : Nat) : Int :=
  if k < d then U i k
  else if k = d then
    if i = a then 1
    else if i = b then -rowDot d U a b
    else 0
  else 0

/-- **Lemma 2.3(a):** Adding chord `ab` in coordinate `d` annihilates `⟨ũ_a, ũ_b⟩`. -/
theorem lemma_2_3_chord_lift_zero (d a b : Nat) (hab : a ≠ b) (U : Nat → Nat → Int) :
    rowDot (d + 1) (chordLift d a b U) a b = 0 := by
  unfold rowDot
  simp only [intSum]
  have hprev : intSum d (fun k => chordLift d a b U a k * chordLift d a b U b k) = rowDot d U a b :=
    intSum_congr d _ _ (fun k hk => by simp [chordLift, hk])
  rw [hprev]
  have hba : b ≠ a := Ne.symm hab
  simp [chordLift, hba]
  omega

/-- **Lemma 2.3(b):** Adding chord `ab` preserves EVERY other pairwise inner product `⟨ũ_i, ũ_j⟩`. -/
theorem lemma_2_3_chord_lift_preserve (d a b i j : Nat) (U : Nat → Nat → Int)
    (hne : ¬ ((i = a ∧ j = b) ∨ (i = b ∧ j = a))) (hij : i ≠ j) :
    rowDot (d + 1) (chordLift d a b U) i j = rowDot d U i j := by
  unfold rowDot
  simp only [intSum]
  have hprev : intSum d (fun k => chordLift d a b U i k * chordLift d a b U j k) = rowDot d U i j :=
    intSum_congr d _ _ (fun k hk => by simp [chordLift, hk])
  rw [hprev]
  have hlast : chordLift d a b U i d * chordLift d a b U j d = 0 := by
    by_cases hia : i = a
    · by_cases hjb : j = b
      · exact False.elim (hne (Or.inl ⟨hia, hjb⟩))
      · have hja : j ≠ a := fun h => hij (hia.trans h.symm)
        simp [chordLift, hia, hja, hjb]
    · by_cases hib : i = b
      · by_cases hja : j = a
        · exact False.elim (hne (Or.inr ⟨hib, hja⟩))
        · have hjb : j ≠ b := fun h => hij (hib.trans h.symm)
          simp [chordLift, hib, hja, hjb]
      · simp [chordLift, hia, hib]
  rw [hlast]
  unfold rowDot
  omega

-- ============================================================================
-- Section 5: Lemma 2.4 & Step 1 — Spectral-Drop & Degeneracy-Excess Bounds
-- ============================================================================

/-- The 3×3 Gram matrix `G_0` with diagonal `(g1, g2, g3)` and off-diagonal `-w_i w_j`. -/
def g0Mat (g1 g2 g3 w1 w2 w3 : Int) (i j : Fin 3) : Int :=
  match i.val, j.val with
  | 0, 0 => g1
  | 1, 1 => g2
  | 2, 2 => g3
  | 0, 1 => -(w1 * w2)
  | 1, 0 => -(w2 * w1)
  | 0, 2 => -(w1 * w3)
  | 2, 0 => -(w3 * w1)
  | 1, 2 => -(w2 * w3)
  | _, _ => -(w3 * w2)

/-- Cleared-denominator diagonal entries `(r1*r2*r3) * (1/r_i)` for `D_a`. -/
def dScaled (r1 r2 r3 : Int) (i : Fin 3) : Int :=
  match i.val with
  | 0 => r2 * r3
  | 1 => r1 * r3
  | _ => r1 * r2

/-- Cleared-denominator entries `(r1*r2*r3) * (w_i/r_i)` for `u`. -/
def uScaled (w1 w2 w3 r1 r2 r3 : Int) (i : Fin 3) : Int :=
  match i.val with
  | 0 => w1 * (r2 * r3)
  | 1 => w2 * (r1 * r3)
  | _ => w3 * (r1 * r2)

/-- **Lemma 2.4 (Closed-Form Rank-2 Spectral-Drop 3×3 Matrix Congruence):**
    For `G_0` with diagonal `g_ii = r_i^2 - w_i^2` (`g_i + w_i^2 = r_i^2`) and off-diagonal `-w_i w_j`,
    clearing denominators by `P = r1 * r2 * r3` proves `(D_scaled G_0 D_scaled)_{ij} = P^2 δ_{ij} - u_i u_j`
    identically across all 9 entries `i, j : Fin 3`! -/
theorem lemma_2_4_rank2_drop_identity (g1 g2 g3 w1 w2 w3 r1 r2 r3 : Int)
    (h1 : g1 + w1 * w1 = r1 * r1)
    (h2 : g2 + w2 * w2 = r2 * r2)
    (h3 : g3 + w3 * w3 = r3 * r3) :
    ∀ i j : Fin 3,
      dScaled r1 r2 r3 i * g0Mat g1 g2 g3 w1 w2 w3 i j * dScaled r1 r2 r3 j =
        (if i = j then (r1 * r2 * r3) * (r1 * r2 * r3) else 0) -
        uScaled w1 w2 w3 r1 r2 r3 i * uScaled w1 w2 w3 r1 r2 r3 j := by
  have hg1 : g1 = r1 * r1 - w1 * w1 := by omega
  have hg2 : g2 = r2 * r2 - w2 * w2 := by omega
  have hg3 : g3 = r3 * r3 - w3 * w3 := by omega
  intro i j
  match i, j with
  | ⟨0, _⟩, ⟨0, _⟩ =>
    simp only [dScaled, g0Mat, uScaled, ↓reduceIte]
    rw [hg1]
    have e1 : r2 * r3 * (r1 * r1 - w1 * w1) * (r2 * r3) =
        r2 * r3 * (r1 * r1) * (r2 * r3) - r2 * r3 * (w1 * w1) * (r2 * r3) := by
      rw [Int.mul_sub, Int.sub_mul]
    rw [e1]
    have t1 : r2 * r3 * (r1 * r1) * (r2 * r3) = r1 * r2 * r3 * (r1 * r2 * r3) := by ac_rfl
    have t2 : r2 * r3 * (w1 * w1) * (r2 * r3) = w1 * (r2 * r3) * (w1 * (r2 * r3)) := by ac_rfl
    rw [t1, t2]
  | ⟨0, _⟩, ⟨1, _⟩ =>
    simp only [dScaled, g0Mat, uScaled]
    have hne : (⟨0, by omega⟩ : Fin 3) ≠ ⟨1, by omega⟩ := by intro h; cases h
    simp only [hne, ↓reduceIte]
    have t : r2 * r3 * -(w1 * w2) * (r1 * r3) = -(w1 * (r2 * r3) * (w2 * (r1 * r3))) := by
      rw [Int.mul_neg, Int.neg_mul]; congr 1; ac_rfl
    rw [t, Int.zero_sub]
  | ⟨0, _⟩, ⟨2, _⟩ =>
    simp only [dScaled, g0Mat, uScaled]
    have hne : (⟨0, by omega⟩ : Fin 3) ≠ ⟨2, by omega⟩ := by intro h; cases h
    simp only [hne, ↓reduceIte]
    have t : r2 * r3 * -(w1 * w3) * (r1 * r2) = -(w1 * (r2 * r3) * (w3 * (r1 * r2))) := by
      rw [Int.mul_neg, Int.neg_mul]; congr 1; ac_rfl
    rw [t, Int.zero_sub]
  | ⟨1, _⟩, ⟨0, _⟩ =>
    simp only [dScaled, g0Mat, uScaled]
    have hne : (⟨1, by omega⟩ : Fin 3) ≠ ⟨0, by omega⟩ := by intro h; cases h
    simp only [hne, ↓reduceIte]
    have t : r1 * r3 * -(w2 * w1) * (r2 * r3) = -(w2 * (r1 * r3) * (w1 * (r2 * r3))) := by
      rw [Int.mul_neg, Int.neg_mul]; congr 1; ac_rfl
    rw [t, Int.zero_sub]
  | ⟨1, _⟩, ⟨1, _⟩ =>
    simp only [dScaled, g0Mat, uScaled, ↓reduceIte]
    rw [hg2]
    have e2 : r1 * r3 * (r2 * r2 - w2 * w2) * (r1 * r3) =
        r1 * r3 * (r2 * r2) * (r1 * r3) - r1 * r3 * (w2 * w2) * (r1 * r3) := by
      rw [Int.mul_sub, Int.sub_mul]
    rw [e2]
    have t1 : r1 * r3 * (r2 * r2) * (r1 * r3) = r1 * r2 * r3 * (r1 * r2 * r3) := by ac_rfl
    have t2 : r1 * r3 * (w2 * w2) * (r1 * r3) = w2 * (r1 * r3) * (w2 * (r1 * r3)) := by ac_rfl
    rw [t1, t2]
  | ⟨1, _⟩, ⟨2, _⟩ =>
    simp only [dScaled, g0Mat, uScaled]
    have hne : (⟨1, by omega⟩ : Fin 3) ≠ ⟨2, by omega⟩ := by intro h; cases h
    simp only [hne, ↓reduceIte]
    have t : r1 * r3 * -(w2 * w3) * (r1 * r2) = -(w2 * (r1 * r3) * (w3 * (r1 * r2))) := by
      rw [Int.mul_neg, Int.neg_mul]; congr 1; ac_rfl
    rw [t, Int.zero_sub]
  | ⟨2, _⟩, ⟨0, _⟩ =>
    simp only [dScaled, g0Mat, uScaled]
    have hne : (⟨2, by omega⟩ : Fin 3) ≠ ⟨0, by omega⟩ := by intro h; cases h
    simp only [hne, ↓reduceIte]
    have t : r1 * r2 * -(w3 * w1) * (r2 * r3) = -(w3 * (r1 * r2) * (w1 * (r2 * r3))) := by
      rw [Int.mul_neg, Int.neg_mul]; congr 1; ac_rfl
    rw [t, Int.zero_sub]
  | ⟨2, _⟩, ⟨1, _⟩ =>
    simp only [dScaled, g0Mat, uScaled]
    have hne : (⟨2, by omega⟩ : Fin 3) ≠ ⟨1, by omega⟩ := by intro h; cases h
    simp only [hne, ↓reduceIte]
    have t : r1 * r2 * -(w3 * w2) * (r1 * r3) = -(w3 * (r1 * r2) * (w2 * (r1 * r3))) := by
      rw [Int.mul_neg, Int.neg_mul]; congr 1; ac_rfl
    rw [t, Int.zero_sub]
  | ⟨2, _⟩, ⟨2, _⟩ =>
    simp only [dScaled, g0Mat, uScaled, ↓reduceIte]
    rw [hg3]
    have e3 : r1 * r2 * (r3 * r3 - w3 * w3) * (r1 * r2) =
        r1 * r2 * (r3 * r3) * (r1 * r2) - r1 * r2 * (w3 * w3) * (r1 * r2) := by
      rw [Int.mul_sub, Int.sub_mul]
    rw [e3]
    have t1 : r1 * r2 * (r3 * r3) * (r1 * r2) = r1 * r2 * r3 * (r1 * r2 * r3) := by ac_rfl
    have t2 : r1 * r2 * (w3 * w3) * (r1 * r2) = w3 * (r1 * r2) * (w3 * (r1 * r2)) := by ac_rfl
    rw [t1, t2]

/-- **Lemma 2.4 (2D Kernel Identity for `M_0(R)`):**
    Whenever `w1 * γ1 + w2 * γ2 + w3 * γ3 = 0`, the product `(G_0 γ)_i = r_i^2 γ_i` for `i = 1, 2, 3`,
    directly certifying `M_0(R) z = 0` for `z = B^{-1}(∑ γ_j v_j)` in Eq. (2). -/
theorem lemma_2_4_rank2_kernel (g1 g2 g3 w1 w2 w3 r1 r2 r3 γ1 γ2 γ3 : Int)
    (h1 : g1 + w1 * w1 = r1 * r1)
    (h2 : g2 + w2 * w2 = r2 * r2)
    (h3 : g3 + w3 * w3 = r3 * r3)
    (hker : w1 * γ1 + w2 * γ2 + w3 * γ3 = 0) :
    g1 * γ1 + (-(w1 * w2)) * γ2 + (-(w1 * w3)) * γ3 = r1 * r1 * γ1 ∧
    (-(w2 * w1)) * γ1 + g2 * γ2 + (-(w2 * w3)) * γ3 = r2 * r2 * γ2 ∧
    (-(w3 * w1)) * γ1 + (-(w3 * w2)) * γ2 + g3 * γ3 = r3 * r3 * γ3 := by
  have hg1 : g1 = r1 * r1 - w1 * w1 := by omega
  have hg2 : g2 = r2 * r2 - w2 * w2 := by omega
  have hg3 : g3 = r3 * r3 - w3 * w3 := by omega
  have eq1 : g1 * γ1 + (-(w1 * w2)) * γ2 + (-(w1 * w3)) * γ3 = r1 * r1 * γ1 := by
    have hmul : w1 * (w1 * γ1 + w2 * γ2 + w3 * γ3) = 0 := by rw [hker, Int.mul_zero]
    rw [hg1, Int.sub_mul, Int.neg_mul, Int.neg_mul]
    have a1 : w1 * w1 * γ1 + w1 * w2 * γ2 + w1 * w3 * γ3 = 0 := by
      have expand : w1 * (w1 * γ1 + w2 * γ2 + w3 * γ3) =
          w1 * (w1 * γ1) + w1 * (w2 * γ2) + w1 * (w3 * γ3) := by
        rw [Int.mul_add, Int.mul_add]
      rw [expand, ← Int.mul_assoc, ← Int.mul_assoc, ← Int.mul_assoc] at hmul
      exact hmul
    omega
  have eq2 : (-(w2 * w1)) * γ1 + g2 * γ2 + (-(w2 * w3)) * γ3 = r2 * r2 * γ2 := by
    have hmul : w2 * (w1 * γ1 + w2 * γ2 + w3 * γ3) = 0 := by rw [hker, Int.mul_zero]
    rw [hg2, Int.sub_mul, Int.neg_mul, Int.neg_mul]
    have a2 : w2 * w1 * γ1 + w2 * w2 * γ2 + w2 * w3 * γ3 = 0 := by
      have expand : w2 * (w1 * γ1 + w2 * γ2 + w3 * γ3) =
          w2 * (w1 * γ1) + w2 * (w2 * γ2) + w2 * (w3 * γ3) := by
        rw [Int.mul_add, Int.mul_add]
      rw [expand, ← Int.mul_assoc, ← Int.mul_assoc, ← Int.mul_assoc] at hmul
      exact hmul
    omega
  have eq3 : (-(w3 * w1)) * γ1 + (-(w3 * w2)) * γ2 + g3 * γ3 = r3 * r3 * γ3 := by
    have hmul : w3 * (w1 * γ1 + w2 * γ2 + w3 * γ3) = 0 := by rw [hker, Int.mul_zero]
    rw [hg3, Int.sub_mul, Int.neg_mul, Int.neg_mul]
    have a3 : w3 * w1 * γ1 + w3 * w2 * γ2 + w3 * w3 * γ3 = 0 := by
      have expand : w3 * (w1 * γ1 + w2 * γ2 + w3 * γ3) =
          w3 * (w1 * γ1) + w3 * (w2 * γ2) + w3 * (w3 * γ3) := by
        rw [Int.mul_add, Int.mul_add]
      rw [expand, ← Int.mul_assoc, ← Int.mul_assoc, ← Int.mul_assoc] at hmul
      exact hmul
    omega
  exact ⟨eq1, eq2, eq3⟩

/-- **Step 1 (Degeneracy-Excess Tree-Component Bound for `δ ≥ 3`):**
    If a subgraph `H^*` has minimum degree `δ ≥ 3`, then `2 * (e(H^*) - |V(H^*)|) ≥ (δ - 2)(δ + 1)`,
    which forces `t ≥ δ + 1 = d` tree components at `e(H) = n - 2`! -/
theorem step1_degeneracy_excess_ge3 (delta t : Nat) (hd : 3 ≤ delta)
    (heuler : (delta - 2) * (delta + 1) + 4 ≤ 2 * t) :
    delta + 1 ≤ t := by
  have hquad : 2 * (delta + 1) ≤ (delta - 2) * (delta + 1) + 4 := by
    by_cases h3 : delta = 3
    · subst h3; decide
    · have h4 : 2 ≤ delta - 2 := by omega
      have hmul : 2 * (delta + 1) ≤ (delta - 2) * (delta + 1) := Nat.mul_le_mul_right (delta + 1) h4
      omega
  omega

/-- **Step 1 (Euler Component-Tree Identity):**
    For any `n`-vertex graph with `e = n - 2` edges, total non-tree excess `k`, and `t` tree components,
    `t = k + 2 ≥ 2`. -/
theorem step1_euler_tree_count (k t : Nat) (h : t = k + 2) : 2 ≤ t := by
  omega

-- ============================================================================
-- Section 6: Machine-Verified Concrete Certificates (K3 ⊔ 2K2 and K_2 ∨ K̄_3)
-- ============================================================================

def U_k3_2k2 (i k : Nat) : Int :=
  match i, k with
  | 0, 0 => 22 | 0, 1 => 0  | 0, 2 => 0
  | 1, 0 => 0  | 1, 1 => 18 | 1, 2 => 0
  | 2, 0 => 0  | 2, 1 => 0  | 2, 2 => 20
  | 3, 0 => 1  | 3, 1 => 9  | 3, 2 => 4
  | 4, 0 => 3  | 4, 1 => -3 | 4, 2 => 6
  | 5, 0 => 1  | 5, 1 => 9  | 5, 2 => -4
  | 6, 0 => 3  | 6, 1 => -3 | 6, 2 => -6
  | _, _ => 0

def isEdge_k3_2k2 (i j : Nat) : Bool :=
  (i == 0 && j == 1) || (i == 1 && j == 0) ||
  (i == 0 && j == 2) || (i == 2 && j == 0) ||
  (i == 1 && j == 2) || (i == 2 && j == 1) ||
  (i == 3 && j == 4) || (i == 4 && j == 3) ||
  (i == 5 && j == 6) || (i == 6 && j == 5)

/-- **Certificate 1 (n=7, H = K_3 ⊔ 2K_2, zero isolated vertices):**
    `U_k3_2k2^T U_k3_2k2 = 504 · I_3` verified by kernel reduction. -/
theorem cert_k3_2k2_parseval :
    ∀ a b, a < 3 → b < 3 → colDot 7 U_k3_2k2 a b = 504 * delta a b := by
  intro a b ha hb
  match a, b with
  | 0, 0 | 0, 1 | 0, 2 | 1, 0 | 1, 1 | 1, 2 | 2, 0 | 2, 1 | 2, 2 => decide
  | _ + 3, _ => exact False.elim (by omega)
  | _, _ + 3 => exact False.elim (by omega)

/-- **Certificate 2 (n=7, H = K_3 ⊔ 2K_2):**
    Exact scaled involution `Q = 2 U U^T - 504 I_7` satisfies `Q^2 = 504^2 I_7`. -/
theorem cert_k3_2k2_involution (i j : Nat) (hi : i < 7) (hj : j < 7) :
    intSum 7 (fun t => scaledInv 3 504 U_k3_2k2 i t * scaledInv 3 504 U_k3_2k2 t j) =
    504 * 504 * delta i j :=
  lemma_2_1_parseval_to_involution 7 3 504 U_k3_2k2 cert_k3_2k2_parseval i j hi hj

/-- **Certificate 3 (n=7, H = K_3 ⊔ 2K_2):**
    Exact off-diagonal zero pattern: for all `i ≠ j < 7`, `Q_{ij} = 0 ↔ ij ∈ E(K_3 ⊔ 2K_2)`. -/
theorem cert_k3_2k2_pattern :
    ∀ i j, i < 7 → j < 7 → i ≠ j →
      (if isEdge_k3_2k2 i j then scaledInv 3 504 U_k3_2k2 i j = 0
       else scaledInv 3 504 U_k3_2k2 i j ≠ 0) := by
  intro i j hi hj hne
  match i, j with
  | 0, 0 | 1, 1 | 2, 2 | 3, 3 | 4, 4 | 5, 5 | 6, 6 => exact False.elim (hne rfl)
  | 0, 1 | 0, 2 | 0, 3 | 0, 4 | 0, 5 | 0, 6
  | 1, 0 | 1, 2 | 1, 3 | 1, 4 | 1, 5 | 1, 6
  | 2, 0 | 2, 1 | 2, 3 | 2, 4 | 2, 5 | 2, 6
  | 3, 0 | 3, 1 | 3, 2 | 3, 4 | 3, 5 | 3, 6
  | 4, 0 | 4, 1 | 4, 2 | 4, 3 | 4, 5 | 4, 6
  | 5, 0 | 5, 1 | 5, 2 | 5, 3 | 5, 4 | 5, 6
  | 6, 0 | 6, 1 | 6, 2 | 6, 3 | 6, 4 | 6, 5 => decide
  | _ + 7, _ => exact False.elim (by omega)
  | _, _ + 7 => exact False.elim (by omega)

def A_exc (i j : Nat) : Int :=
  match i, j with
  | 0, 0 => 0  | 0, 1 => 1  | 0, 2 => 1  | 0, 3 => 1  | 0, 4 => 1
  | 1, 0 => 1  | 1, 1 => 0  | 1, 2 => 1  | 1, 3 => 1  | 1, 4 => 1
  | 2, 0 => 1  | 2, 1 => 1  | 2, 2 => -1 | 2, 3 => 0  | 2, 4 => 0
  | 3, 0 => 1  | 3, 1 => 1  | 3, 2 => 0  | 3, 3 => -1 | 3, 4 => 0
  | 4, 0 => 1  | 4, 1 => 1  | 4, 2 => 0  | 4, 3 => 0  | 4, 4 => -1
  | _, _ => 0

def A_exc_plus_I (i j : Nat) : Int := A_exc i j + delta i j
def A_exc_quad (i j : Nat) : Int := intSum 5 (fun t => A_exc i t * A_exc t j) - 7 * delta i j

/-- **Certificate 4 (n=5, Unique Non-Bipartite Exception `G = K_2 ∨ K̄_3`):**
    `(A_exc + I_5)(A_exc^2 - 7 I_5) = 0`, proving `q(K_2 ∨ K̄_3) ≤ 3` (hence `= 3` with Lemma 2.2(b)). -/
theorem cert_k3_2k1_minpoly :
    ∀ i j, i < 5 → j < 5 → intSum 5 (fun t => A_exc_plus_I i t * A_exc_quad t j) = 0 := by
  intro i j hi hj
  match i, j with
  | 0, 0 | 0, 1 | 0, 2 | 0, 3 | 0, 4
  | 1, 0 | 1, 1 | 1, 2 | 1, 3 | 1, 4
  | 2, 0 | 2, 1 | 2, 2 | 2, 3 | 2, 4
  | 3, 0 | 3, 1 | 3, 2 | 3, 3 | 3, 4
  | 4, 0 | 4, 1 | 4, 2 | 4, 3 | 4, 4 => decide
  | _ + 5, _ => exact False.elim (by omega)
  | _, _ + 5 => exact False.elim (by omega)

end CriticalSparseQ2
