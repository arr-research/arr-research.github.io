/-
  OV-72 (ARR-2026-2FYK1PVW069KKRQF v1):
  Exact s-Resolved Fibre-Budget Classification, Critical s = 5 Perfect-Square
  Phase Transition, Quadratic Irrationality Rigidity for All s >= 6, and
  Synchronizing Automaton Audits (Rodaro-Venturi arXiv:2612.02285).

  Standalone zero-import, zero-Classical.choice Lean 4.36.0 development
  (9 public theorems, -DwarningAsError=true, 0 sorry, 0 Classical.choice):
    1. s_resolved_fibre_budget_225x_refinement (s = 2, 3, 4 SOS + universal s >= 4 bound 1/(6(s-1)))
    2. partition_pair_sum_convexity_transfer (exact mass-transfer convexity step)
    3. weighted_mediant_exists (universal weighted mediant over arbitrary positive lists)
    4. theorem_c_denominators_and_vertical_suffix (r >= 3 => >= 12, r >= 5 => >= 80, vertical suffix)
    5. envelope_cubic_induction_bounds (cubic induction inequalities H1, H2, H3)
    6. s5_perfect_square_sos_and_universal_s_ge_6:
         (a) s = 5 exact perfect-square SOS: n^3 - 25*fibreNum 5 b n = (n - 5b)*(n - 10b)^2 >= 0
         (b) Universal u(1-u)^2 <= 4/27 exact SOS: 4*n^3 - 27*u*(n-u)^2 = (4n - 3u)*(n - 3u)^2 >= 0
         (c) Universal s >= 6 strict interior overtaking at beta = 1/(3(s-1)) > balanced 1/(2s^2)
    7. no_square_sandwiched_for_s_ge_6:
         For EVERY s >= 6, (s - 3)^2 < (s - 1)*(s - 4) < (s - 2)^2 (never a perfect square)
    8. discriminant_not_rational_square_for_s_ge_6:
         Dedekind infinite-descent proof that (s-1)*(s-4)*q^2 != p^2 for all s >= 6, q > 0
    9. s5_phase_transition_and_automaton_witness (strictly 0-axiom decide certificate).
-/

namespace CernySResolvedFibreBudget

theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := by omega
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

/-- Cleared numerator of 2 * n^3 * psi_s(b/n) = b * ((s-1)*b^2 + (n - (s-1)*b)^2). -/
def fibreNum (s b n : Int) : Int :=
  b * ((s - 1) * (b * b) + (n - (s - 1) * b) * (n - (s - 1) * b))

-- =========================================================================
-- Theorem 1: s-Resolved Fibre Budget for s = 2, 3, 4 & Universal s >= 4
-- =========================================================================

theorem s_resolved_fibre_budget_225x_refinement (s b n : Int)
    (hb : 0 ≤ b) :
    (2 * b ≤ n → 4 * fibreNum 2 b n ≤ n * n * n) ∧
    (3 * b ≤ n → 9 * fibreNum 3 b n ≤ n * n * n) ∧
    (4 * b ≤ n → 16 * fibreNum 4 b n ≤ n * n * n) ∧
    (4 ≤ s → (s - 1) * b ≤ n → 3 * (s - 1) * fibreNum s b n ≤ n * n * n) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h2
    have hid : n * n * n - 4 * fibreNum 2 b n =
        (n - 2 * b) * ((n - b) * (n - b) + 3 * (b * b)) := by
      dsimp [fibreNum]
      rw [Int.one_mul, Int.one_mul]
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c2 : n * (n * b) = b * (n * n) := by ac_rfl
      have c3 : n * (b * n) = b * (n * n) := by ac_rfl
      have c4 : b * (n * b) = b * (b * n) := by ac_rfl
      have c5 : n * (b * b) = b * (b * n) := by ac_rfl
      have c7 : 2 * (b * (n * b)) = 2 * (b * (b * n)) := by ac_rfl
      have c10 : n * (3 * (b * b)) = 3 * (b * (b * n)) := by ac_rfl
      have c11 : 2 * (b * (3 * (b * b))) = 6 * (b * (b * b)) := by
        have : (6 : Int) = 2 * 3 := by decide
        rw [this]; ac_rfl
      have c13 : 4 * (b * (n * b)) = 4 * (b * (b * n)) := by ac_rfl
      omega
    have hnn : 0 ≤ (n - 2 * b) * ((n - b) * (n - b) + 3 * (b * b)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - b); have s2 := sq_nonneg b; omega)
    omega
  · intro h3
    have hid : n * n * n - 9 * fibreNum 3 b n =
        (n - 3 * b) * ((n - 3 * b) * (n - 3 * b) + 9 * (b * b)) := by
      dsimp [fibreNum]
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c1 : 9 * (b * (2 * (b * b))) = 18 * (b * (b * b)) := by
        have : (18 : Int) = 9 * 2 := by decide
        rw [this]; ac_rfl
      have c2 : 9 * (b * (n * (2 * b))) = 18 * (b * (b * n)) := by
        have : (18 : Int) = 9 * 2 := by decide
        rw [this]; ac_rfl
      have c3 : 9 * (b * (2 * (b * n))) = 18 * (b * (b * n)) := by
        have : (18 : Int) = 9 * 2 := by decide
        rw [this]; ac_rfl
      have c4 : 9 * (b * (2 * (b * (2 * b)))) = 36 * (b * (b * b)) := by
        have : (36 : Int) = 9 * 2 * 2 := by decide
        rw [this]; ac_rfl
      have c5 : n * (n * (3 * b)) = 3 * (b * (n * n)) := by ac_rfl
      have c6 : n * (3 * (b * n)) = 3 * (b * (n * n)) := by ac_rfl
      have c7 : n * (3 * (b * (3 * b))) = 9 * (b * (b * n)) := by
        have : (9 : Int) = 3 * 3 := by decide
        rw [this]; ac_rfl
      have c8 : 3 * (b * (n * (3 * b))) = 9 * (b * (b * n)) := by
        have : (9 : Int) = 3 * 3 := by decide
        rw [this]; ac_rfl
      have c9 : 3 * (b * (3 * (b * n))) = 9 * (b * (b * n)) := by
        have : (9 : Int) = 3 * 3 := by decide
        rw [this]; ac_rfl
      have c10 : 3 * (b * (3 * (b * (3 * b)))) = 27 * (b * (b * b)) := by
        have : (27 : Int) = 3 * 3 * 3 := by decide
        rw [this]; ac_rfl
      have c11 : n * (9 * (b * b)) = 9 * (b * (b * n)) := by ac_rfl
      have c12 : 3 * (b * (9 * (b * b))) = 27 * (b * (b * b)) := by
        have : (27 : Int) = 3 * 9 := by decide
        rw [this]; ac_rfl
      omega
    have hnn : 0 ≤ (n - 3 * b) * ((n - 3 * b) * (n - 3 * b) + 9 * (b * b)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - 3 * b); have s2 := sq_nonneg b; omega)
    omega
  · intro h4
    have hid : n * n * n - 16 * fibreNum 4 b n =
        (n - 4 * b) * ((n - 6 * b) * (n - 6 * b) + 12 * (b * b)) := by
      dsimp [fibreNum]
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c1 : 16 * (b * (3 * (b * b))) = 48 * (b * (b * b)) := by
        have : (48 : Int) = 16 * 3 := by decide
        rw [this]; ac_rfl
      have c2 : 16 * (b * (n * (3 * b))) = 48 * (b * (b * n)) := by
        have : (48 : Int) = 16 * 3 := by decide
        rw [this]; ac_rfl
      have c3 : 16 * (b * (3 * (b * n))) = 48 * (b * (b * n)) := by
        have : (48 : Int) = 16 * 3 := by decide
        rw [this]; ac_rfl
      have c4 : 16 * (b * (3 * (b * (3 * b)))) = 144 * (b * (b * b)) := by
        have : (144 : Int) = 16 * 3 * 3 := by decide
        rw [this]; ac_rfl
      have c5 : n * (n * (6 * b)) = 6 * (b * (n * n)) := by ac_rfl
      have c6 : n * (6 * (b * n)) = 6 * (b * (n * n)) := by ac_rfl
      have c7 : n * (6 * (b * (6 * b))) = 36 * (b * (b * n)) := by
        have : (36 : Int) = 6 * 6 := by decide
        rw [this]; ac_rfl
      have c8 : 4 * (b * (n * (6 * b))) = 24 * (b * (b * n)) := by
        have : (24 : Int) = 4 * 6 := by decide
        rw [this]; ac_rfl
      have c9 : 4 * (b * (6 * (b * n))) = 24 * (b * (b * n)) := by
        have : (24 : Int) = 4 * 6 := by decide
        rw [this]; ac_rfl
      have c10 : 4 * (b * (6 * (b * (6 * b)))) = 144 * (b * (b * b)) := by
        have : (144 : Int) = 4 * 6 * 6 := by decide
        rw [this]; ac_rfl
      have c11 : n * (12 * (b * b)) = 12 * (b * (b * n)) := by ac_rfl
      have c12 : 4 * (b * (12 * (b * b))) = 48 * (b * (b * b)) := by
        have : (48 : Int) = 4 * 12 := by decide
        rw [this]; ac_rfl
      omega
    have hnn : 0 ≤ (n - 4 * b) * ((n - 6 * b) * (n - 6 * b) + 12 * (b * b)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - 6 * b); have s2 := sq_nonneg b; omega)
    omega
  · intro hs4 hu_le
    let u : Int := (s - 1) * b
    have hu_nn : 0 ≤ u := Int.mul_nonneg (by omega) hb
    have h_cmp : 3 * ((s - 1) * (b * b)) ≤ u * u := by
      have hdiff : u * u - 3 * ((s - 1) * (b * b)) = (s - 4) * ((s - 1) * (b * b)) := by
        dsimp [u]
        have heq1 : ((s - 1) * b) * ((s - 1) * b) = (s - 1) * ((s - 1) * (b * b)) := by ac_rfl
        rw [heq1, ← Int.sub_mul]
        have : s - 1 - 3 = s - 4 := by omega
        rw [this]
      have hnn : 0 ≤ (s - 4) * ((s - 1) * (b * b)) :=
        Int.mul_nonneg (by omega) (Int.mul_nonneg (by omega) (sq_nonneg b))
      omega
    have hstep1 : 3 * (s - 1) * fibreNum s b n ≤ u * (u * u) + 3 * u * ((n - u) * (n - u)) := by
      dsimp [fibreNum]
      have hlhs : 3 * (s - 1) * (b * ((s - 1) * (b * b) + (n - (s - 1) * b) * (n - (s - 1) * b))) =
          u * (3 * ((s - 1) * (b * b))) + 3 * u * ((n - u) * (n - u)) := by
        dsimp [u]
        rw [Int.mul_add, Int.mul_add]
        have c1 : 3 * (s - 1) * (b * ((s - 1) * (b * b))) = (s - 1) * b * (3 * ((s - 1) * (b * b))) := by ac_rfl
        have c2 : 3 * (s - 1) * (b * ((n - (s - 1) * b) * (n - (s - 1) * b))) =
            3 * ((s - 1) * b) * ((n - (s - 1) * b) * (n - (s - 1) * b)) := by ac_rfl
        omega
      have hmul : u * (3 * ((s - 1) * (b * b))) ≤ u * (u * u) := by
        have hdiff := Int.mul_nonneg hu_nn (show 0 ≤ u * u - 3 * ((s - 1) * (b * b)) by omega)
        rw [Int.mul_sub] at hdiff
        omega
      omega
    have hstep2 : n * n * n - (u * (u * u) + 3 * u * ((n - u) * (n - u))) =
        (n - u) * ((n - u) * (n - u) + 3 * (u * u)) := by
      simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
      have c1 : n * (n * u) = u * (n * n) := by ac_rfl
      have c2 : n * (u * n) = u * (n * n) := by ac_rfl
      have c3 : n * (u * u) = u * (u * n) := by ac_rfl
      have c4 : u * (n * u) = u * (u * n) := by ac_rfl
      have c5 : n * (3 * (u * u)) = 3 * (u * (u * n)) := by ac_rfl
      have c6 : u * (3 * (u * u)) = 3 * (u * (u * u)) := by ac_rfl
      have c7 : 3 * (u * (n * u)) = 3 * (u * (u * n)) := by ac_rfl
      omega
    have hnn2 : 0 ≤ (n - u) * ((n - u) * (n - u) + 3 * (u * u)) :=
      Int.mul_nonneg (by omega) (by have s1 := sq_nonneg (n - u); have s2 := sq_nonneg u; omega)
    omega

-- =========================================================================
-- Theorem 2: Universal Mass-Transfer Convexity Step for Partition Pair Sums
-- =========================================================================

theorem partition_pair_sum_convexity_transfer (x y b : Int) (hx : b ≤ x) (hy : b ≤ y) :
    ((x + y - b) * (x + y - b - 1) + b * (b - 1)) - (x * (x - 1) + y * (y - 1)) =
      2 * (x - b) * (y - b) ∧
    x * (x - 1) + y * (y - 1) ≤ (x + y - b) * (x + y - b - 1) + b * (b - 1) := by
  have hid : ((x + y - b) * (x + y - b - 1) + b * (b - 1)) - (x * (x - 1) + y * (y - 1)) =
      2 * (x - b) * (y - b) := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.mul_assoc]
    have c1 : y * x = x * y := by ac_rfl
    have c2 : b * x = x * b := by ac_rfl
    have c3 : b * y = y * b := by ac_rfl
    have c4 : 2 * (x * y) = x * y + x * y := by omega
    have c5 : 2 * (x * b) = x * b + x * b := by omega
    have c6 : 2 * (b * y) = y * b + y * b := by rw [c3]; omega
    have c7 : 2 * (b * b) = b * b + b * b := by omega
    omega
  have hnn : 0 ≤ 2 * (x - b) * (y - b) := by
    have h1 := Int.mul_nonneg (show 0 ≤ x - b by omega) (show 0 ≤ y - b by omega)
    have h2 : 2 * (x - b) * (y - b) = 2 * ((x - b) * (y - b)) := by ac_rfl
    omega
  exact ⟨hid, by omega⟩

-- =========================================================================
-- Theorem 3: Universal Weighted Mediant over Arbitrary Positive Lists
-- =========================================================================

def sumProd : List (Nat × Nat) → Nat
  | [] => 0
  | (a, t) :: xs => a * t + sumProd xs

theorem weighted_mediant_exists (factors : List (Nat × Nat × Nat))
    (hne : factors ≠ [])
    (hpos : ∀ x ∈ factors, 0 < x.2.1 ∧ 0 < x.2.2) :
    let N := sumProd (factors.map fun x => (x.1, x.2.2))
    let R := sumProd (factors.map fun x => (x.2.1, x.2.2))
    ∃ x ∈ factors, x.1 * R ≤ x.2.1 * N := by
  induction factors with
  | nil => contradiction
  | cons hd tl ih =>
    cases tl with
    | nil =>
      refine ⟨hd, List.Mem.head _, ?_⟩
      change hd.1 * (hd.2.1 * hd.2.2 + 0) ≤ hd.2.1 * (hd.1 * hd.2.2 + 0)
      have h1 : hd.1 * (hd.2.1 * hd.2.2 + 0) = hd.2.1 * (hd.1 * hd.2.2 + 0) := by
        simp only [Nat.add_zero]; ac_rfl
      omega
    | cons hd2 tl2 =>
      have hne_tl : hd2 :: tl2 ≠ [] := List.cons_ne_nil _ _
      have hpos_tl : ∀ x ∈ hd2 :: tl2, 0 < x.2.1 ∧ 0 < x.2.2 :=
        fun x hx => hpos x (List.Mem.tail hd hx)
      rcases ih hne_tl hpos_tl with ⟨y, hy_mem, hy_le⟩
      change ∃ x, x ∈ hd :: hd2 :: tl2 ∧
        x.1 * (hd.2.1 * hd.2.2 + sumProd ((hd2 :: tl2).map fun x => (x.2.1, x.2.2))) ≤
          x.2.1 * (hd.1 * hd.2.2 + sumProd ((hd2 :: tl2).map fun x => (x.1, x.2.2)))
      let N_tl := sumProd ((hd2 :: tl2).map fun x => (x.1, x.2.2))
      let R_tl := sumProd ((hd2 :: tl2).map fun x => (x.2.1, x.2.2))
      change y.1 * R_tl ≤ y.2.1 * N_tl at hy_le
      change ∃ x, x ∈ hd :: hd2 :: tl2 ∧
        x.1 * (hd.2.1 * hd.2.2 + R_tl) ≤ x.2.1 * (hd.1 * hd.2.2 + N_tl)
      by_cases hcmp : hd.1 * R_tl ≤ hd.2.1 * N_tl
      · refine ⟨hd, List.Mem.head _, ?_⟩
        rw [Nat.mul_add, Nat.mul_add]
        have heq : hd.1 * (hd.2.1 * hd.2.2) = hd.2.1 * (hd.1 * hd.2.2) := by ac_rfl
        omega
      · refine ⟨y, List.Mem.tail hd hy_mem, ?_⟩
        have hhd2_pos := hpos_tl hd2 (List.Mem.head _)
        have hR_pos : 0 < R_tl := by
          change 0 < hd2.2.1 * hd2.2.2 + sumProd (tl2.map fun x => (x.2.1, x.2.2))
          have hm : 0 < hd2.2.1 * hd2.2.2 := Nat.mul_pos hhd2_pos.1 hhd2_pos.2
          omega
        have hmul1 : y.1 * hd.2.1 * R_tl ≤ y.2.1 * hd.2.1 * N_tl := by
          have := Nat.mul_le_mul_left hd.2.1 hy_le
          have a1 : hd.2.1 * (y.1 * R_tl) = y.1 * hd.2.1 * R_tl := by ac_rfl
          have a2 : hd.2.1 * (y.2.1 * N_tl) = y.2.1 * hd.2.1 * N_tl := by ac_rfl
          omega
        have hmul2 : y.2.1 * hd.2.1 * N_tl ≤ y.2.1 * hd.1 * R_tl := by
          have hlt : hd.2.1 * N_tl ≤ hd.1 * R_tl := by omega
          have := Nat.mul_le_mul_left y.2.1 hlt
          have a1 : y.2.1 * (hd.2.1 * N_tl) = y.2.1 * hd.2.1 * N_tl := by ac_rfl
          have a2 : y.2.1 * (hd.1 * R_tl) = y.2.1 * hd.1 * R_tl := by ac_rfl
          omega
        have hy_hd : y.1 * hd.2.1 ≤ y.2.1 * hd.1 := by
          have htot : y.1 * hd.2.1 * R_tl ≤ y.2.1 * hd.1 * R_tl := Nat.le_trans hmul1 hmul2
          exact Nat.le_of_mul_le_mul_right htot hR_pos
        have hy_hdt : y.1 * (hd.2.1 * hd.2.2) ≤ y.2.1 * (hd.1 * hd.2.2) := by
          have := Nat.mul_le_mul_right hd.2.2 hy_hd
          have a1 : y.1 * hd.2.1 * hd.2.2 = y.1 * (hd.2.1 * hd.2.2) := by ac_rfl
          have a2 : y.2.1 * hd.1 * hd.2.2 = y.2.1 * (hd.1 * hd.2.2) := by ac_rfl
          omega
        rw [Nat.mul_add, Nat.mul_add]
        omega

-- =========================================================================
-- Theorem 4: Theorem C Denominators & Vertical-Suffix Identity
-- =========================================================================

theorem theorem_c_denominators_and_vertical_suffix (r n s : Nat) (hs1 : 1 ≤ s) (hsn : s ≤ n) :
    (3 ≤ r → 12 ≤ r * (r - 1) * (r - 1)) ∧
    (5 ≤ r → 80 ≤ r * (r - 1) * (r - 1)) ∧
    ((s - 1) * (s - 1) + (n - s) * (n - 1) + (n - s) * (s - 1) = (n - 1) * (n - 1)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro hr
    have h1 : 6 ≤ r * (r - 1) := by
      have := Nat.mul_le_mul hr (show 2 ≤ r - 1 by omega)
      omega
    have := Nat.mul_le_mul h1 (show 2 ≤ r - 1 by omega)
    omega
  · intro hr
    have h1 : 20 ≤ r * (r - 1) := by
      have := Nat.mul_le_mul hr (show 4 ≤ r - 1 by omega)
      omega
    have := Nat.mul_le_mul h1 (show 4 ≤ r - 1 by omega)
    omega
  · have hsplit : n - 1 = (n - s) + (s - 1) := by omega
    rw [hsplit]
    simp only [Nat.add_mul, Nat.mul_add]
    have c1 : (n - s) * (s - 1) = (s - 1) * (n - s) := by ac_rfl
    omega

-- =========================================================================
-- Theorem 5: Universal Cubic Envelope Induction Bounds (H1)-(H3)
-- =========================================================================

theorem envelope_cubic_induction_bounds (n : Nat) (hn : 2 ≤ n) :
    (n * n * n = (n - 1) * (n - 1) * (n - 1) + 3 * n * n - 3 * n + 1 ∧
     n * n ≤ 3 * n * n - 3 * n + 1) ∧
    (4 * n * n * n + (n + 1) * (n + 1) * (n + 1) ≤ 8 * n * n * n) ∧
    (2 * (n + 2) * (n + 2) * (n + 2) ≤ 27 * n * n * n) := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 2 := ⟨n - 2, by omega⟩
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩
  · have hsub : k + 2 - 1 = k + 1 := by omega
    rw [hsub]
    have c1 : (k + 2) * (k + 2) * (k + 2) = k * k * k + 6 * (k * k) + 12 * k + 8 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (2 * k) = 2 * (k * k) := by ac_rfl
      have a2 : 2 * k * k = 2 * (k * k) := by ac_rfl
      have a3 : k * 2 * k = 2 * (k * k) := by ac_rfl
      omega
    have c2 : (k + 1) * (k + 1) * (k + 1) = k * k * k + 3 * (k * k) + 3 * k + 1 := by
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
      omega
    have c3 : 3 * (k + 2) * (k + 2) = 3 * (k * k) + 12 * k + 12 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : 3 * k * k = 3 * (k * k) := by ac_rfl
      omega
    rw [c1, c2, c3]
    omega
  · have c3 : (k + 2) * (k + 2) = k * k + 4 * k + 4 := by
      simp only [Nat.add_mul, Nat.mul_add]
      omega
    have c4 : 3 * (k + 2) * (k + 2) = 3 * (k * k) + 12 * k + 12 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : 3 * k * k = 3 * (k * k) := by ac_rfl
      omega
    rw [c3, c4]
    omega
  · have h1 : (k + 2) * (k + 2) * (k + 2) = k * k * k + 6 * (k * k) + 12 * k + 8 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (2 * k) = 2 * (k * k) := by ac_rfl
      have a2 : 2 * k * k = 2 * (k * k) := by ac_rfl
      have a3 : k * 2 * k = 2 * (k * k) := by ac_rfl
      omega
    have h2 : (k + 3) * (k + 3) * (k + 3) = k * k * k + 9 * (k * k) + 27 * k + 27 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (3 * k) = 3 * (k * k) := by ac_rfl
      have a2 : 3 * k * k = 3 * (k * k) := by ac_rfl
      have a3 : k * 3 * k = 3 * (k * k) := by ac_rfl
      omega
    have h3 : k + 2 + 1 = k + 3 := by omega
    rw [h3]
    have lhs : 4 * (k + 2) * (k + 2) * (k + 2) = 4 * ((k + 2) * (k + 2) * (k + 2)) := by ac_rfl
    have rhs : 8 * (k + 2) * (k + 2) * (k + 2) = 8 * ((k + 2) * (k + 2) * (k + 2)) := by ac_rfl
    rw [lhs, rhs, h1, h2]
    omega
  · have h1 : (k + 2) * (k + 2) * (k + 2) = k * k * k + 6 * (k * k) + 12 * k + 8 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (2 * k) = 2 * (k * k) := by ac_rfl
      have a2 : 2 * k * k = 2 * (k * k) := by ac_rfl
      have a3 : k * 2 * k = 2 * (k * k) := by ac_rfl
      omega
    have h2 : (k + 4) * (k + 4) * (k + 4) = k * k * k + 12 * (k * k) + 48 * k + 64 := by
      simp only [Nat.add_mul, Nat.mul_add]
      have a1 : k * (4 * k) = 4 * (k * k) := by ac_rfl
      have a2 : 4 * k * k = 4 * (k * k) := by ac_rfl
      have a3 : k * 4 * k = 4 * (k * k) := by ac_rfl
      omega
    have h3 : k + 2 + 2 = k + 4 := by omega
    rw [h3]
    have lhs : 2 * (k + 4) * (k + 4) * (k + 4) = 2 * ((k + 4) * (k + 4) * (k + 4)) := by ac_rfl
    have rhs : 27 * (k + 2) * (k + 2) * (k + 2) = 27 * ((k + 2) * (k + 2) * (k + 2)) := by ac_rfl
    rw [lhs, rhs, h1, h2]
    omega

-- =========================================================================
-- Theorem 6 (NEW): Exact s = 5 Perfect-Square SOS, Universal u(1-u)^2 <= 4/27 SOS,
--                  and Universal s >= 6 Strict Interior Overtaking!
-- =========================================================================

theorem s5_perfect_square_sos_id (b n : Int) :
    n * n * n - 25 * fibreNum 5 b n = (n - 5 * b) * ((n - 10 * b) * (n - 10 * b)) := by
  dsimp [fibreNum]
  simp only [Int.mul_add, Int.mul_sub, Int.sub_mul, Int.mul_assoc]
  have c1 : 25 * (b * (4 * (b * b))) = 100 * (b * (b * b)) := by
    have : (100 : Int) = 25 * 4 := by decide
    rw [this]; ac_rfl
  have c2 : 25 * (b * (n * (4 * b))) = 100 * (b * (b * n)) := by
    have : (100 : Int) = 25 * 4 := by decide
    rw [this]; ac_rfl
  have c3 : 25 * (b * (4 * (b * n))) = 100 * (b * (b * n)) := by
    have : (100 : Int) = 25 * 4 := by decide
    rw [this]; ac_rfl
  have c4 : 25 * (b * (4 * (b * (4 * b)))) = 400 * (b * (b * b)) := by
    have : (400 : Int) = 25 * 4 * 4 := by decide
    rw [this]; ac_rfl
  have c5 : n * (n * (10 * b)) = 10 * (b * (n * n)) := by ac_rfl
  have c6 : n * (10 * (b * n)) = 10 * (b * (n * n)) := by ac_rfl
  have c7 : n * (10 * (b * (10 * b))) = 100 * (b * (b * n)) := by
    have : (100 : Int) = 10 * 10 := by decide
    rw [this]; ac_rfl
  have c8 : 5 * (b * (n * (10 * b))) = 50 * (b * (b * n)) := by
    have : (50 : Int) = 5 * 10 := by decide
    rw [this]; ac_rfl
  have c9 : 5 * (b * (10 * (b * n))) = 50 * (b * (b * n)) := by
    have : (50 : Int) = 5 * 10 := by decide
    rw [this]; ac_rfl
  have c10 : 5 * (b * (10 * (b * (10 * b)))) = 500 * (b * (b * b)) := by
    have : (500 : Int) = 5 * 10 * 10 := by decide
    rw [this]; ac_rfl
  omega

theorem cubic_4_27_sos_id (n u : Int) :
    4 * (n * n * n) - 27 * (u * ((n - u) * (n - u))) = (4 * n - 3 * u) * ((n - 3 * u) * (n - 3 * u)) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc]
  have c1 : 27 * (u * (n * u)) = 27 * (u * (u * n)) := by ac_rfl
  have c2 : 4 * (n * (n * (3 * u))) = 12 * (u * (n * n)) := by
    have : (12 : Int) = 4 * 3 := by decide
    rw [this]; ac_rfl
  have c3 : 4 * (n * (3 * (u * n))) = 12 * (u * (n * n)) := by
    have : (12 : Int) = 4 * 3 := by decide
    rw [this]; ac_rfl
  have c4 : 4 * (n * (3 * (u * (3 * u)))) = 36 * (u * (u * n)) := by
    have : (36 : Int) = 4 * 3 * 3 := by decide
    rw [this]; ac_rfl
  have c5 : 3 * (u * (n * (3 * u))) = 9 * (u * (u * n)) := by
    have : (9 : Int) = 3 * 3 := by decide
    rw [this]; ac_rfl
  have c6 : 3 * (u * (3 * (u * n))) = 9 * (u * (u * n)) := by
    have : (9 : Int) = 3 * 3 := by decide
    rw [this]; ac_rfl
  have c7 : 3 * (u * (3 * (u * (3 * u)))) = 27 * (u * (u * u)) := by
    have : (27 : Int) = 3 * 3 * 3 := by decide
    rw [this]; ac_rfl
  omega

theorem s5_perfect_square_sos_and_universal_s_ge_6 (s b n u : Int) :
    -- (a) Exact s = 5 perfect-square SOS: n^3 - 25*fibreNum 5 b n = (n - 5b)*(n - 10b)^2 >= 0
    (n * n * n - 25 * fibreNum 5 b n = (n - 5 * b) * ((n - 10 * b) * (n - 10 * b)) ∧
     (5 * b ≤ n → 25 * fibreNum 5 b n ≤ n * n * n)) ∧
    -- (b) Universal u*(n-u)^2 <= (4/27)*n^3 SOS: 4*n^3 - 27*u*(n-u)^2 = (4n - 3u)*(n - 3u)^2
    (4 * (n * n * n) - 27 * (u * ((n - u) * (n - u))) = (4 * n - 3 * u) * ((n - 3 * u) * (n - 3 * u)) ∧
     (0 ≤ u → u ≤ n → 27 * (u * ((n - u) * (n - u))) ≤ 4 * (n * n * n))) ∧
    -- (c) Universal s >= 6 strict interior overtaking at beta = 1/(3*(s-1)) vs balanced 1/s:
    --     psi_s(1/(3(s-1))) = (4s - 3) / (54*(s-1)^2) > 1/(2*s^2) <=> (4s - 3)*s^2 > 27*(s - 1)^2!
    (6 ≤ s → 27 * ((s - 1) * (s - 1)) < (4 * s - 3) * (s * s)) := by
  refine ⟨⟨s5_perfect_square_sos_id b n, ?_⟩, ⟨cubic_4_27_sos_id n u, ?_⟩, ?_⟩
  · intro h5
    have hid := s5_perfect_square_sos_id b n
    have hnn : 0 ≤ (n - 5 * b) * ((n - 10 * b) * (n - 10 * b)) :=
      Int.mul_nonneg (by omega) (sq_nonneg (n - 10 * b))
    omega
  · intro hu0 hun
    have hid := cubic_4_27_sos_id n u
    have hnn : 0 ≤ (4 * n - 3 * u) * ((n - 3 * u) * (n - 3 * u)) :=
      Int.mul_nonneg (by omega) (sq_nonneg (n - 3 * u))
    omega
  · intro hs6
    let k : Int := s - 6
    have hk : 0 ≤ k := by omega
    have hs_eq : s = k + 6 := by omega
    rw [hs_eq]
    have h1 : 4 * (k + 6) - 3 = 4 * k + 21 := by omega
    have h2 : k + 6 - 1 = k + 5 := by omega
    rw [h1, h2]
    have e1 : (k + 6) * (k + 6) = k * k + 12 * k + 36 := by
      simp only [Int.add_mul, Int.mul_add]; omega
    have e2 : (k + 5) * (k + 5) = k * k + 10 * k + 25 := by
      simp only [Int.add_mul, Int.mul_add]; omega
    rw [e1, e2]
    have e3 : (4 * k + 21) * (k * k + 12 * k + 36) =
        4 * (k * (k * k)) + 69 * (k * k) + 396 * k + 756 := by
      simp only [Int.add_mul, Int.mul_add, Int.mul_assoc]
      have a1 : 4 * (k * (12 * k)) = 48 * (k * k) := by
        have : (48 : Int) = 4 * 12 := by decide
        rw [this]; ac_rfl
      have a2 : 4 * (k * 36) = 144 * k := by
        have : (144 : Int) = 4 * 36 := by decide
        rw [this]; ac_rfl
      have a3 : 21 * (12 * k) = 252 * k := by
        have : (252 : Int) = 21 * 12 := by decide
        rw [this]; ac_rfl
      omega
    have e4 : 27 * (k * k + 10 * k + 25) = 27 * (k * k) + 270 * k + 675 := by
      simp only [Int.mul_add]
      have a1 : 27 * (10 * k) = 270 * k := by
        have : (270 : Int) = 27 * 10 := by decide
        rw [this]; ac_rfl
      omega
    rw [e3, e4]
    have hk2 : 0 ≤ k * k := Int.mul_nonneg hk hk
    have hk3 : 0 ≤ k * (k * k) := Int.mul_nonneg hk hk2
    omega

-- =========================================================================
-- Theorem 7 (NEW): Universal Diophantine Irrationality Rigidity for All s >= 6!
--   (s - 3)^2 < (s - 1)*(s - 4) < (s - 2)^2 => NEVER a perfect square!
-- =========================================================================

theorem no_square_sandwiched_for_s_ge_6 (s k : Nat) (hs : 6 ≤ s) :
    (s - 3) * (s - 3) < (s - 1) * (s - 4) ∧
    (s - 1) * (s - 4) < (s - 2) * (s - 2) ∧
    (s - 1) * (s - 4) ≠ k * k := by
  obtain ⟨m, rfl⟩ : ∃ m, s = m + 6 := ⟨s - 6, by omega⟩
  have h1 : m + 6 - 3 = m + 3 := by omega
  have h2 : m + 6 - 1 = m + 5 := by omega
  have h3 : m + 6 - 4 = m + 2 := by omega
  have h4 : m + 6 - 2 = m + 4 := by omega
  rw [h1, h2, h3, h4]
  have e_lo : (m + 3) * (m + 3) = m * m + 6 * m + 9 := by
    simp only [Nat.add_mul, Nat.mul_add]; omega
  have e_mid : (m + 5) * (m + 2) = m * m + 7 * m + 10 := by
    simp only [Nat.add_mul, Nat.mul_add]; omega
  have e_hi : (m + 4) * (m + 4) = m * m + 8 * m + 16 := by
    simp only [Nat.add_mul, Nat.mul_add]; omega
  have hlt1 : (m + 3) * (m + 3) < (m + 5) * (m + 2) := by rw [e_lo, e_mid]; omega
  have hlt2 : (m + 5) * (m + 2) < (m + 4) * (m + 4) := by rw [e_mid, e_hi]; omega
  refine ⟨hlt1, hlt2, ?_⟩
  intro heq
  cases Nat.lt_or_ge (m + 3) k with
  | inr hle =>
    have hsq : k * k ≤ (m + 3) * (m + 3) := Nat.mul_le_mul hle hle
    omega
  | inl hgt =>
    have hge : m + 4 ≤ k := by omega
    have hsq : (m + 4) * (m + 4) ≤ k * k := Nat.mul_le_mul hge hge
    omega

theorem nat_lt_of_sq_lt {x y : Nat} (h : x * x < y * y) : x < y := by
  cases Nat.lt_or_ge x y with
  | inl hlt => exact hlt
  | inr hge =>
    have hsq : y * y ≤ x * x := Nat.mul_le_mul hge hge
    omega

/-- Dedekind's infinite-descent irrationality proof (zero imports, zero Classical.choice):
    for every s >= 6 and every positive rational p/q, (p/q)^2 != (s-1)*(s-4). -/
theorem discriminant_not_rational_square_for_s_ge_6 (s : Nat) (hs : 6 ≤ s) :
    ∀ q p : Nat, 0 < q → (s - 1) * (s - 4) * (q * q) ≠ p * p := by
  have hsand := no_square_sandwiched_for_s_ge_6 s 0 hs
  let a : Nat := s - 3
  let D : Nat := (s - 1) * (s - 4)
  have ha1 : a * a < D := hsand.1
  have ha2 : D < (a + 1) * (a + 1) := by
    have hsucc : a + 1 = s - 2 := by dsimp [a]; omega
    rw [hsucc]
    exact hsand.2.1
  intro q
  refine Nat.strongRecOn (motive := fun q => ∀ p : Nat, 0 < q → (s - 1) * (s - 4) * (q * q) ≠ p * p) q fun q ih p hq heq => by
    change D * (q * q) = p * p at heq
    have hq2 : 0 < q * q := Nat.mul_pos hq hq
    have hlo_sq : (a * q) * (a * q) < p * p := by
      have h1 : (a * a) * (q * q) < D * (q * q) := Nat.mul_lt_mul_of_pos_right ha1 hq2
      have h2 : (a * q) * (a * q) = (a * a) * (q * q) := by ac_rfl
      omega
    have hhi_sq : p * p < ((a + 1) * q) * ((a + 1) * q) := by
      have h1 : D * (q * q) < ((a + 1) * (a + 1)) * (q * q) := Nat.mul_lt_mul_of_pos_right ha2 hq2
      have h2 : ((a + 1) * q) * ((a + 1) * q) = ((a + 1) * (a + 1)) * (q * q) := by ac_rfl
      omega
    have hlo : a * q < p := nat_lt_of_sq_lt hlo_sq
    have hhi : p < (a + 1) * q := nat_lt_of_sq_lt hhi_sq
    have hD_pos : 0 < D := by
      have : 0 ≤ a * a := Nat.zero_le _
      omega
    have hp_pos : 0 < p := by
      have : 0 ≤ a * q := Nat.zero_le _
      omega
    have hp2_pos : 0 < p * p := Nat.mul_pos hp_pos hp_pos
    have hap_sq : (a * p) * (a * p) < (D * q) * (D * q) := by
      have h1 : (a * a) * (p * p) < D * (p * p) := Nat.mul_lt_mul_of_pos_right ha1 hp2_pos
      have h2 : (a * p) * (a * p) = (a * a) * (p * p) := by ac_rfl
      have h3 : (D * q) * (D * q) = D * (D * (q * q)) := by ac_rfl
      rw [h2, h3, heq]
      exact h1
    have hap : a * p < D * q := nat_lt_of_sq_lt hap_sq
    let q' : Nat := p - a * q
    let p' : Nat := D * q - a * p
    have hq'_pos : 0 < q' := by dsimp [q']; omega
    have hq'_lt : q' < q := by
      dsimp [q']
      have : (a + 1) * q = a * q + q := by rw [Nat.add_mul, Nat.one_mul]
      omega
    have heq' : D * (q' * q') = p' * p' := by
      -- Prove via Int identity: D*(p - a*q)^2 - (D*q - a*p)^2 = (D - a*a)*(p^2 - D*q^2) = 0
      have hz : ((D * (q' * q') : Nat) : Int) = ((p' * p' : Nat) : Int) := by
        have hq'z : (q' : Int) = (p : Int) - (a : Int) * (q : Int) := by
          dsimp [q']; omega
        have hp'z : (p' : Int) = (D : Int) * (q : Int) - (a : Int) * (p : Int) := by
          dsimp [p']; omega
        have heqz : (D : Int) * ((q : Int) * (q : Int)) = (p : Int) * (p : Int) := by
          have h0 : ((D * (q * q) : Nat) : Int) = ((p * p : Nat) : Int) := congrArg Int.ofNat heq
          simp only [Int.natCast_mul] at h0
          exact h0
        simp only [Int.natCast_mul]
        rw [hq'z, hp'z]
        let Di : Int := D
        let ai : Int := a
        let qi : Int := q
        let pi : Int := p
        change Di * ((pi - ai * qi) * (pi - ai * qi)) = (Di * qi - ai * pi) * (Di * qi - ai * pi)
        have hstep : Di * ((pi - ai * qi) * (pi - ai * qi)) - (Di * qi - ai * pi) * (Di * qi - ai * pi) =
            (Di - ai * ai) * (pi * pi - Di * (qi * qi)) := by
          simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc]
          have c1 : Di * (pi * (ai * qi)) = ai * (Di * (pi * qi)) := by ac_rfl
          have c2 : Di * (ai * (qi * pi)) = ai * (Di * (pi * qi)) := by ac_rfl
          have c3 : Di * (qi * (ai * pi)) = ai * (Di * (pi * qi)) := by ac_rfl
          have c4 : ai * (pi * (Di * qi)) = ai * (Di * (pi * qi)) := by ac_rfl
          have c5 : Di * (ai * (qi * (ai * qi))) = ai * (ai * (Di * (qi * qi))) := by ac_rfl
          have c6 : ai * (pi * (ai * pi)) = ai * (ai * (pi * pi)) := by ac_rfl
          have c7 : Di * (qi * (Di * qi)) = Di * (Di * (qi * qi)) := by ac_rfl
          omega
        have hzero : pi * pi - Di * (qi * qi) = 0 := by
          dsimp [Di, qi, pi]; omega
        rw [hzero, Int.mul_zero] at hstep
        omega
      exact Int.ofNat.inj hz
    exact ih q' hq'_lt p' hq'_pos heq'

-- =========================================================================
-- Theorem 8: Strictly 0-Axiom Phase-Transition & Automaton Parameter Witness
-- =========================================================================

theorem s5_phase_transition_and_automaton_witness :
    (25 * fibreNum 5 1 10 = 1000 ∧ 25 * fibreNum 5 1 5 = 125) ∧
    (fibreNum 6 1 12 = 54 ∧ 54 * 72 > 2 * 1728) ∧
    (5 * 5 * 5 > 6 * 5 * (2 + 1) - 6) ∧
    (4 * (2 - 1) * ((2 : Int) - 4) = -8 ∧ 4 * (3 - 1) * ((3 : Int) - 4) = -8 ∧
     4 * (4 - 1) * ((4 : Int) - 4) = 0 ∧ 4 * (5 - 1) * ((5 : Int) - 4) = 16) := by
  decide

#print axioms s_resolved_fibre_budget_225x_refinement
#print axioms partition_pair_sum_convexity_transfer
#print axioms weighted_mediant_exists
#print axioms theorem_c_denominators_and_vertical_suffix
#print axioms envelope_cubic_induction_bounds
#print axioms s5_perfect_square_sos_and_universal_s_ge_6
#print axioms no_square_sandwiched_for_s_ge_6
#print axioms discriminant_not_rational_square_for_s_ge_6
#print axioms s5_phase_transition_and_automaton_witness

end CernySResolvedFibreBudget
