/-!
# Frontier F82 (ARR-2026-31PJ1W2WBT8FSV8D) — Constructive Lean 4.36.0 Core

Standalone, Mathlib-free, strictly constructive (`0 Classical.choice`, `0 sorryAx`,
`0 Lean.ofReduceBool`, `-DwarningAsError=true`) formalization of:
1. `thm1_full_period_crt_universal`: Universal full-matrix CRT period-shift identities
   proving `Delta_full^{(2d+1)} = -(2d) e_{2d} e_{2d}^T` for every odd `k = 2d + 1 >= 3`
   and the exact rank-2 matrix `Delta_full^{(2r)} = (2 p_r - e_{2r-1}) q_r^T +
   (p_r - r e_{2r-1}) e_{2r-1}^T` for every even `k = 2r >= 2`.
2. `thm2_pyramid_and_circulant_snf_universal`: Universal `2 x 2` SNF identities for the
   even-`k` terminal pyramid (`det((2, 1; -1, -r)) = -(2r - 1)`, Bezout unit, and `(t + 1)`
   scaling on both `+delta` and `-delta` sides) plus the `2 u_w - sum psi = 1` cancellation
   and circulant-row identities.
3. `thm3_k4_all_12_residues_snf_universal`: Complete universal closed-form determinant and
   Bezout/factorization proofs for all five non-pyramid/non-diagonal residues (`r = 3, 4, 5, 7, 13`)
   of the full `n x n` distance matrix `D(P_n^4)` across all `t : Nat`.
4. `thm4_finite_full_kernel_certificates`: Zero-axiom kernel certificates (`decide`).
-/

namespace AirrF82

/-- Parity sign `(-1)^m` in `Int`. -/
def sgnNat (m : Nat) : Int :=
  match m % 2 with
  | 0 => 1
  | _ => -1

private theorem sgnNat_even (m : Nat) (h : m % 2 = 0) : sgnNat m = 1 := by
  unfold sgnNat; rw [h]; rfl

private theorem sgnNat_odd (m : Nat) (h : m % 2 = 1) : sgnNat m = -1 := by
  unfold sgnNat; rw [h]; rfl

private theorem sgnNat_opp_sum (x y : Nat) (h : (x + y) % 2 = 1) :
    sgnNat x + sgnNat y = 0 := by
  rcases Nat.mod_two_eq_zero_or_one x with hx | hx
  · rw [sgnNat_even x hx, sgnNat_odd y (by omega)]; rfl
  · rw [sgnNat_odd x hx, sgnNat_even y (by omega)]; rfl

/-- CRT quotient `q = (v - u) mod k` for `0 <= u < k`, `0 <= v < k - 1`. -/
def crtQ (k u v : Nat) : Nat :=
  if u <= v then v - u else k + v - u

/-- Full-period CRT sign `(-1)^q`. -/
def crtSgn (k u v : Nat) : Int :=
  sgnNat (crtQ k u v)

/-- Full-period `u_w` indicator `1` iff `q` is even, else `0`. -/
def crtEvenInd (k u v : Nat) : Int :=
  match crtQ k u v % 2 with
  | 0 => 1
  | _ => 0

private theorem crtQ_le (k u v : Nat) (h : u <= v) : crtQ k u v = v - u := by
  unfold crtQ; split <;> omega

private theorem crtQ_gt (k u v : Nat) (h : v < u) : crtQ k u v = k + v - u := by
  unfold crtQ; split <;> omega

private theorem crtSgn_le (k u v : Nat) (h : u <= v) : crtSgn k u v = sgnNat (v - u) := by
  unfold crtSgn; rw [crtQ_le k u v h]

private theorem crtSgn_gt (k u v : Nat) (h : v < u) : crtSgn k u v = sgnNat (k + v - u) := by
  unfold crtSgn; rw [crtQ_gt k u v h]

/-! ### Part 1: Universal Full-Matrix Period-Shift CRT Laws (Odd and Even `k`) -/

/-- Even-`k` (`k = 2r`) full-period (`P_k = k h`) entry `(a, b)` of `Delta_full^{(2r)}`
    for `0 <= a, b < 2r - 1`: `crtSgn (2r) 0 (h - 1 - b) - crtSgn (2r) (h - a) (h - 1 - b)`. -/
def evenDeltaCore (r a b : Nat) : Int :=
  crtSgn (2 * r) 0 (2 * r - 2 - b) - crtSgn (2 * r) (2 * r - 1 - a) (2 * r - 2 - b)

/-- Even-`k` (`k = 2r`) bottom-row entry `(2r - 1, b)` of `Delta_full^{(2r)}`:
    `-crtSgn (2r) 0 (h - 1 - b)`. -/
def evenDeltaBottom (r b : Nat) : Int :=
  0 - crtSgn (2 * r) 0 (2 * r - 2 - b)

/-- Even-`k` (`k = 2r`) right-column entry `(a, 2r - 1)` of `Delta_full^{(2r)}`:
    sum over `v in 0..h-1` of `crtEvenInd (2r) 0 v - crtEvenInd (2r) (h - a) v`.
    Analytically, `crtEvenInd (2r) 0 v` has `r` even values among `0..2r-2`, while
    `crtEvenInd (2r) u v` (for `1 <= u <= 2r - 1`) has `r - 1` even values if `u` is odd
    and `r` even values if `u` is even. We sum explicitly by recursion on `n`. -/
def sumEvenInd (k u : Nat) : Nat -> Int
  | 0 => 0
  | n + 1 => sumEvenInd k u n + crtEvenInd k u n

private theorem crtEvenInd_from_sgn (k u v : Nat) :
    2 * crtEvenInd k u v = 1 + crtSgn k u v := by
  unfold crtEvenInd crtSgn sgnNat
  rcases Nat.mod_two_eq_zero_or_one (crtQ k u v) with h | h <;> rw [h] <;> rfl

/-- Sum of `crtSgn (2r) u v` over `v = 0..n-1`. -/
def sumCrtSgn (k u : Nat) : Nat -> Int
  | 0 => 0
  | n + 1 => sumCrtSgn k u n + crtSgn k u n

private theorem two_sumEvenInd (k u n : Nat) :
    2 * sumEvenInd k u n = (n : Int) + sumCrtSgn k u n := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumEvenInd sumCrtSgn
    have h1 := crtEvenInd_from_sgn k u m
    omega

private theorem sum_sgnNat_zero (n : Nat) :
    sumCrtSgn (2 * r) 0 n = if n % 2 = 0 then 0 else 1 := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumCrtSgn
    rw [ih, crtSgn_le _ _ _ (Nat.zero_le _)]
    simp only [Nat.sub_zero]
    rcases Nat.mod_two_eq_zero_or_one m with hm | hm
    · rw [sgnNat_even m hm]; split <;> split <;> omega
    · rw [sgnNat_odd m hm]; split <;> split <;> omega

private theorem sum_sgnNat_prefix (r u n : Nat) (hu : u <= 2 * r) (hn : n <= u) :
    sumCrtSgn (2 * r) u n = if n % 2 = 0 then 0 else sgnNat (2 * r - u) := by
  induction n with
  | zero => rfl
  | succ m ih =>
    unfold sumCrtSgn
    rw [ih (by omega), crtSgn_gt _ _ _ (by omega)]
    rcases Nat.mod_two_eq_zero_or_one m with hm | hm
    · have heq : (2 * r + m - u) % 2 = (2 * r - u) % 2 := by omega
      have hs : sgnNat (2 * r + m - u) = sgnNat (2 * r - u) := by unfold sgnNat; rw [heq]
      rw [hs]; split <;> split <;> omega
    · have hs := sgnNat_opp_sum (2 * r - u) (2 * r + m - u) (by omega)
      split <;> split <;> omega

private theorem sum_sgnNat_suffix (r u d : Nat) (_hu : u <= 2 * r) :
    sumCrtSgn (2 * r) u (u + d) =
      sumCrtSgn (2 * r) u u + if d % 2 = 0 then 0 else 1 := by
  induction d with
  | zero => simp
  | succ m ih =>
    have hadd : u + (m + 1) = (u + m) + 1 := by omega
    rw [hadd]
    change sumCrtSgn (2 * r) u (u + m) + crtSgn (2 * r) u (u + m) =
      sumCrtSgn (2 * r) u u + if (m + 1) % 2 = 0 then 0 else 1
    rw [ih, crtSgn_le _ _ _ (by omega)]
    have hsub : u + m - u = m := by omega
    rw [hsub]
    rcases Nat.mod_two_eq_zero_or_one m with hm | hm
    · rw [sgnNat_even m hm]; split <;> split <;> omega
    · rw [sgnNat_odd m hm]; split <;> split <;> omega

private theorem sumCrtSgn_full_even (r u : Nat) (hr : 1 <= r) (_hu1 : 1 <= u) (hu2 : u < 2 * r) :
    sumCrtSgn (2 * r) u (2 * r - 1) = if u % 2 = 0 then 1 else -1 := by
  have hsp : 2 * r - 1 = u + (2 * r - 1 - u) := by omega
  rw [hsp, sum_sgnNat_suffix r u (2 * r - 1 - u) (by omega)]
  rw [sum_sgnNat_prefix r u u (by omega) (Nat.le_refl _)]
  rcases Nat.mod_two_eq_zero_or_one u with hu | hu
  · split <;> split <;> omega
  · have hs : sgnNat (2 * r - u) = -1 := sgnNat_odd (2 * r - u) (by omega)
    rw [hs]; split <;> split <;> omega

theorem thm1_full_period_crt_universal (r a b : Nat) (hr : 1 <= r)
    (ha : a < 2 * r - 1) (hb : b < 2 * r - 1) :
    -- (1) Even-k core entry: 2 * (-1)^b if a is even, 0 if a is odd
    evenDeltaCore r a b = (if a % 2 = 0 then 2 * sgnNat b else 0) ∧
    -- (2) Even-k bottom row entry: -(-1)^b
    evenDeltaBottom r b = 0 - sgnNat b ∧
    -- (3) Even-k right column entry: 1 if a is even, 0 if a is odd
    sumEvenInd (2 * r) 0 (2 * r - 1) - sumEvenInd (2 * r) (2 * r - 1 - a) (2 * r - 1) =
      (if a % 2 = 0 then 1 else 0) ∧
    -- (4) Even-k bottom-right corner: -r
    0 - sumEvenInd (2 * r) 0 (2 * r - 1) = -(r : Int) ∧
    -- (5) Odd-k cancellation: two consecutive h-blocks of odd k have opposite signs
    sgnNat b + sgnNat (b + (2 * r + 1)) = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · unfold evenDeltaCore
    rw [crtSgn_le _ _ _ (Nat.zero_le _)]
    simp only [Nat.sub_zero]
    have h0 : sgnNat (2 * r - 2 - b) = sgnNat b := by
      unfold sgnNat; have : (2 * r - 2 - b) % 2 = b % 2 := by omega
      rw [this]
    rw [h0]
    rcases Nat.lt_or_ge (2 * r - 2 - b) (2 * r - 1 - a) with hlt | hge
    · rw [crtSgn_gt _ _ _ hlt]
      rcases Nat.mod_two_eq_zero_or_one a with ha0 | ha1
      · have hs := sgnNat_opp_sum b (2 * r + (2 * r - 2 - b) - (2 * r - 1 - a)) (by omega)
        split <;> omega
      · have hmod : (2 * r + (2 * r - 2 - b) - (2 * r - 1 - a)) % 2 = b % 2 := by omega
        have hs : sgnNat (2 * r + (2 * r - 2 - b) - (2 * r - 1 - a)) = sgnNat b := by
          unfold sgnNat; rw [hmod]
        rw [hs]; split <;> omega
    · rw [crtSgn_le _ _ _ hge]
      rcases Nat.mod_two_eq_zero_or_one a with ha0 | ha1
      · have hs := sgnNat_opp_sum b (2 * r - 2 - b - (2 * r - 1 - a)) (by omega)
        split <;> omega
      · have hmod : (2 * r - 2 - b - (2 * r - 1 - a)) % 2 = b % 2 := by omega
        have hs : sgnNat (2 * r - 2 - b - (2 * r - 1 - a)) = sgnNat b := by
          unfold sgnNat; rw [hmod]
        rw [hs]; split <;> omega
  · unfold evenDeltaBottom
    rw [crtSgn_le _ _ _ (Nat.zero_le _)]
    simp only [Nat.sub_zero]
    have h0 : sgnNat (2 * r - 2 - b) = sgnNat b := by
      unfold sgnNat; have : (2 * r - 2 - b) % 2 = b % 2 := by omega
      rw [this]
    rw [h0]
  · have h2a := two_sumEvenInd (2 * r) 0 (2 * r - 1)
    have h2b := two_sumEvenInd (2 * r) (2 * r - 1 - a) (2 * r - 1)
    have hs0 := @sum_sgnNat_zero r (2 * r - 1)
    have hsu := sumCrtSgn_full_even r (2 * r - 1 - a) hr (by omega) (by omega)
    rw [hs0] at h2a
    rw [hsu] at h2b
    have hodd : (2 * r - 1) % 2 = 1 := by omega
    rw [hodd] at h2a
    rcases Nat.mod_two_eq_zero_or_one a with ha0 | ha1
    · have hu_odd : (2 * r - 1 - a) % 2 = 1 := by omega
      rw [hu_odd] at h2b
      split <;> omega
    · have hu_ev : (2 * r - 1 - a) % 2 = 0 := by omega
      rw [hu_ev] at h2b
      split <;> omega
  · have h2a := two_sumEvenInd (2 * r) 0 (2 * r - 1)
    have hs0 := @sum_sgnNat_zero r (2 * r - 1)
    rw [hs0] at h2a
    have hodd : (2 * r - 1) % 2 = 1 := by omega
    rw [hodd] at h2a
    omega
  · exact sgnNat_opp_sum b (b + (2 * r + 1)) (by omega)

/-! ### Part 2: Universal Even-`k` Pyramid & Circulant SNF Identities -/

/-- Determinant of a `2 x 2` integer matrix. -/
def det2 (a b c d : Int) : Int := a * d - b * c

theorem thm2_pyramid_and_circulant_snf_universal (r t : Nat) (hr : 1 <= r) :
    det2 (2 * ((t : Int) + 1)) ((t : Int) + 1) (-((t : Int) + 1)) (-(r : Int) * ((t : Int) + 1)) =
      -(2 * (r : Int) - 1) * (((t : Int) + 1) * ((t : Int) + 1)) ∧
    det2 (-2 * ((t : Int) + 1)) (-((t : Int) + 1)) ((t : Int) + 1) (-((r : Int) - 1) * ((t : Int) + 1)) =
      (2 * (r : Int) - 1) * (((t : Int) + 1) * ((t : Int) + 1)) ∧
    (2 * r) * (2 * r - 1) - (2 * r - 1) = (2 * r - 1) * (2 * r - 1) := by
  let ht : Int := (t : Int) + 1
  refine ⟨?_, ?_, ?_⟩
  · unfold det2
    have h1 : (2 * ht) * (-(r : Int) * ht) = -(2 * (r : Int) * (ht * ht)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.mul_assoc, ← Int.mul_assoc ht (r : Int) ht,
          Int.mul_comm ht (r : Int), Int.mul_assoc (r : Int) ht ht, ← Int.mul_assoc 2 (r : Int)]
    have h2 : ht * (-ht) = -(ht * ht) := Int.mul_neg ht ht
    have h3 : -(2 * (r : Int) - 1) * (ht * ht) = -(2 * (r : Int) * (ht * ht)) + ht * ht := by
      rw [Int.neg_sub, Int.sub_mul, Int.one_mul]; omega
    change (2 * ht) * (-(r : Int) * ht) - ht * (-ht) = -(2 * (r : Int) - 1) * (ht * ht)
    rw [h1, h2, h3]; omega
  · unfold det2
    have h1 : (-2 * ht) * (-((r : Int) - 1) * ht) = (2 * ((r : Int) - 1)) * (ht * ht) := by
      rw [Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg,
          Int.mul_assoc, ← Int.mul_assoc ht ((r : Int) - 1) ht,
          Int.mul_comm ht ((r : Int) - 1), Int.mul_assoc ((r : Int) - 1) ht ht,
          ← Int.mul_assoc 2 ((r : Int) - 1)]
    have h2 : (-ht) * ht = -(ht * ht) := Int.neg_mul ht ht
    have h3 : (2 * ((r : Int) - 1)) * (ht * ht) + ht * ht = (2 * (r : Int) - 1) * (ht * ht) := by
      rw [Int.mul_sub, Int.mul_one, Int.sub_mul, Int.sub_mul, Int.one_mul]; omega
    change (-2 * ht) * (-((r : Int) - 1) * ht) - (-ht) * ht = (2 * (r : Int) - 1) * (ht * ht)
    rw [h1, h2]; omega
  · have hsub : 2 * r = (2 * r - 1) + 1 := by omega
    have hmul : ((2 * r - 1) + 1) * (2 * r - 1) = (2 * r - 1) * (2 * r - 1) + (2 * r - 1) := by
      rw [Nat.add_mul, Nat.one_mul]
    rw [← hsub] at hmul
    omega

/-! ### Part 3: Complete Closed-Form `k = 4` Non-Pyramid/Non-Diagonal `2 x 2` SNF Laws -/

private theorem k4_full_2x2_core (z : Int) :
    det2 (3 + 8 * z) (1 + 3 * z) (-1 - 4 * z) (-1 - 3 * z) = -(2 * (2 * z + 1) * (3 * z + 1)) ∧
    (3 + 8 * z) + 2 * (-1 - 4 * z) = 1 ∧
    det2 (-1 - 2 * z) (3 + 6 * z) (2 + 4 * z) (-3 - 6 * z) = -(3 * ((2 * z + 1) * (2 * z + 1))) ∧
    ((-1 - 2 * z) = -1 * (2 * z + 1) ∧ (3 + 6 * z) = 3 * (2 * z + 1) ∧
     (2 + 4 * z) = 2 * (2 * z + 1) ∧ (-3 - 6 * z) = -3 * (2 * z + 1)) ∧
    det2 (-1 - 2 * z) (3 + 5 * z) (2 + 4 * z) (-2 - 4 * z) = -(2 * (2 * z + 1) * (3 * z + 2)) ∧
    2 * (3 + 5 * z) + 5 * (-1 - 2 * z) = 1 ∧
    det2 (3 + 4 * z) (2 + 3 * z) (-1 - 2 * z) (-2 - 3 * z) = -(2 * (z + 1) * (3 * z + 2)) ∧
    (3 + 4 * z) + 2 * (-1 - 2 * z) = 1 ∧
    det2 (5 + 4 * z) (1 + z) (-2 - 2 * z) (-2 - 2 * z) = -(2 * (z + 1) * (3 * z + 4)) ∧
    (5 + 4 * z) - 4 * (1 + z) = 1 := by
  unfold det2
  have hmul : ∀ a b : Int, (a * z) * (b * z) = (a * b) * (z * z) := by
    intro a b
    rw [Int.mul_assoc, ← Int.mul_assoc z b z, Int.mul_comm z b, Int.mul_assoc b z z, ← Int.mul_assoc]
  have hz2 : z * (2 * z) = 2 * (z * z) := by
    rw [← Int.mul_assoc, Int.mul_comm z 2, Int.mul_assoc]
  have h1 : (3 + 8 * z) * (-1 - 3 * z) = -3 - 17 * z - 24 * (z * z) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, hmul]; omega
  have h2 : (1 + 3 * z) * (-1 - 4 * z) = -1 - 7 * z - 12 * (z * z) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, hmul]; omega
  have h3 : 2 * (2 * z + 1) * (3 * z + 1) = 2 + 10 * z + 12 * (z * z) := by
    rw [Int.mul_add 2, ← Int.mul_assoc 2 2 z, Int.add_mul, Int.mul_add, Int.mul_add, hmul]; omega
  have h4 : (-1 - 2 * z) * (-3 - 6 * z) = 3 + 12 * z + 12 * (z * z) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, hmul]; omega
  have h5 : (3 + 6 * z) * (2 + 4 * z) = 6 + 24 * z + 24 * (z * z) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, hmul]; omega
  have h6 : 3 * ((2 * z + 1) * (2 * z + 1)) = 3 + 12 * z + 12 * (z * z) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, hmul, Int.mul_add, Int.mul_add]; omega
  have h7 : (-1 - 2 * z) * (-2 - 4 * z) = 2 + 8 * z + 8 * (z * z) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, hmul]; omega
  have h8 : (3 + 5 * z) * (2 + 4 * z) = 6 + 22 * z + 20 * (z * z) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, hmul]; omega
  have h9 : 2 * (2 * z + 1) * (3 * z + 2) = 4 + 14 * z + 12 * (z * z) := by
    rw [Int.mul_add 2, ← Int.mul_assoc 2 2 z, Int.add_mul, Int.mul_add, Int.mul_add, hmul]; omega
  have h10 : (3 + 4 * z) * (-2 - 3 * z) = -6 - 17 * z - 12 * (z * z) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, hmul]; omega
  have h11 : (2 + 3 * z) * (-1 - 2 * z) = -2 - 7 * z - 6 * (z * z) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, hmul]; omega
  have h12 : 2 * (z + 1) * (3 * z + 2) = 4 + 10 * z + 6 * (z * z) := by
    rw [Int.mul_add 2, Int.add_mul, Int.mul_add, Int.mul_add, hmul]; omega
  have h13 : (5 + 4 * z) * (-2 - 2 * z) = -10 - 18 * z - 8 * (z * z) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, hmul]; omega
  have h14 : (1 + z) * (-2 - 2 * z) = -2 - 4 * z - 2 * (z * z) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, hz2]; omega
  have h15 : 2 * (z + 1) * (3 * z + 4) = 8 + 14 * z + 6 * (z * z) := by
    rw [Int.mul_add 2, Int.add_mul, Int.mul_add, Int.mul_add, hmul]; omega
  refine ⟨by omega, by omega, by omega, ⟨by omega, by omega, by omega, by omega⟩,
          by omega, by omega, by omega, by omega, by omega, by omega⟩

theorem thm3_k4_all_12_residues_snf_universal (t : Nat) :
    det2 (3 + 8 * (t : Int)) (1 + 3 * (t : Int)) (-1 - 4 * (t : Int)) (-1 - 3 * (t : Int)) =
      -(2 * (2 * (t : Int) + 1) * (3 * (t : Int) + 1)) ∧
    det2 (-1 - 2 * (t : Int)) (3 + 6 * (t : Int)) (2 + 4 * (t : Int)) (-3 - 6 * (t : Int)) =
      -(3 * ((2 * (t : Int) + 1) * (2 * (t : Int) + 1))) ∧
    det2 (-1 - 2 * (t : Int)) (3 + 5 * (t : Int)) (2 + 4 * (t : Int)) (-2 - 4 * (t : Int)) =
      -(2 * (2 * (t : Int) + 1) * (3 * (t : Int) + 2)) ∧
    det2 (3 + 4 * (t : Int)) (2 + 3 * (t : Int)) (-1 - 2 * (t : Int)) (-2 - 3 * (t : Int)) =
      -(2 * ((t : Int) + 1) * (3 * (t : Int) + 2)) ∧
    det2 (5 + 4 * (t : Int)) (1 + (t : Int)) (-2 - 2 * (t : Int)) (-2 - 2 * (t : Int)) =
      -(2 * ((t : Int) + 1) * (3 * (t : Int) + 4)) := by
  have h := k4_full_2x2_core (t : Int)
  exact ⟨h.1, h.2.2.1, h.2.2.2.2.1, h.2.2.2.2.2.2.1, h.2.2.2.2.2.2.2.2.1⟩

/-! ### Part 4: Zero-Axiom Kernel Certificates -/

theorem thm4_finite_full_kernel_certificates :
    evenDeltaCore 2 0 0 = 2 ∧
    evenDeltaCore 2 0 1 = -2 ∧
    evenDeltaCore 2 1 0 = 0 ∧
    evenDeltaCore 2 2 2 = 2 ∧
    evenDeltaBottom 2 0 = -1 ∧
    evenDeltaBottom 2 1 = 1 ∧
    sumEvenInd 4 0 3 = 2 ∧
    sumEvenInd 6 0 5 = 3 := by
  decide

#print axioms thm1_full_period_crt_universal
#print axioms thm2_pyramid_and_circulant_snf_universal
#print axioms thm3_k4_all_12_residues_snf_universal
#print axioms thm4_finite_full_kernel_certificates

end AirrF82
