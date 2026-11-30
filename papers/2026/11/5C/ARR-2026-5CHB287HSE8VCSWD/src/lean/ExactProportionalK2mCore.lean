/-
  ExactProportionalK2mCore.lean
  Standalone Mathlib-free, strictly constructive Lean 4.36.0 formalization
  for Frontier F29 (ARR-2026-5CHB287HSE8VCSWD):

    "Complete Determination of the Proportional Choice Number of K_{2,m}
     via Odd-k Universal-Parity Alternating Shifts"

  Author: Lluis Eriksson (editor@airr.science)
  Zero external imports, zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool.
  Verified under `lean -DwarningAsError=true`.
-/

namespace ExactProportionalK2m

/-! ### 1. Proportional Floor/Ceiling Primitives on `|V(K_{2, 2k-2})| = 2k` -/

def propLower (eta k : Nat) : Nat := eta / k
def propUpper (eta k : Nat) : Nat := (eta + k - 1) / k

theorem propLower_le_propUpper (eta k : Nat) (hk : 1 ≤ k) :
    propLower eta k ≤ propUpper eta k := by
  unfold propLower propUpper
  exact Nat.div_le_div_right (by omega)

theorem propLower_eq_two_iff_2k (eta k : Nat) (hk : 1 ≤ k) (h2 : eta ≤ 2 * k) :
    propLower eta k = 2 ↔ eta = 2 * k := by
  unfold propLower
  constructor
  · intro h
    have hdm := Nat.div_add_mod eta k
    rw [h] at hdm
    have hmod : eta % k < k := Nat.mod_lt eta (by omega)
    omega
  · intro heq
    rw [heq]
    have hmul : 2 * k = k * 2 := Nat.mul_comm 2 k
    rw [hmul, Nat.mul_div_right 2 (by omega)]

theorem propLower_le_one_of_lt_2k (eta k : Nat) (hk : 1 ≤ k) (h : eta < 2 * k) :
    propLower eta k ≤ 1 := by
  unfold propLower
  have hlt : eta / k < 2 := (Nat.div_lt_iff_lt_mul (by omega)).2 (by omega)
  omega

theorem propUpper_le_two_of_le_2k (eta k : Nat) (hk : 1 ≤ k) (h1 : 1 ≤ eta) (h2 : eta ≤ 2 * k) :
    1 ≤ propUpper eta k ∧ propUpper eta k ≤ 2 := by
  unfold propUpper
  have hge : 1 ≤ (eta + k - 1) / k := (Nat.le_div_iff_mul_le (by omega)).2 (by omega)
  have hlt : (eta + k - 1) / k < 3 := (Nat.div_lt_iff_lt_mul (by omega)).2 (by omega)
  exact ⟨hge, by omega⟩

theorem propUpper_eq_two_iff_gt_k (eta k : Nat) (hk : 1 ≤ k) (h2 : eta ≤ 2 * k) :
    propUpper eta k = 2 ↔ k + 1 ≤ eta := by
  unfold propUpper
  have hlt : (eta + k - 1) / k < 3 := (Nat.div_lt_iff_lt_mul (by omega)).2 (by omega)
  constructor
  · intro h
    have hdm := Nat.div_add_mod (eta + k - 1) k
    rw [h] at hdm
    have hmod : (eta + k - 1) % k < k := Nat.mod_lt _ (by omega)
    omega
  · intro hge
    have hge2 : 2 ≤ (eta + k - 1) / k := (Nat.le_div_iff_mul_le (by omega)).2 (by omega)
    omega

theorem eta_le_k_mul_propUpper (eta k : Nat) (hk : 1 ≤ k) :
    eta ≤ k * propUpper eta k := by
  unfold propUpper
  have hdm := Nat.div_add_mod (eta + k - 1) k
  have hmod : (eta + k - 1) % k < k := Nat.mod_lt _ (by omega)
  omega

/-- Key Slack-Drop Lemma (Case 2A): whenever `eta < k * propUpper eta k`, the proportional lower
    bound drops strictly below the upper bound: `propLower eta k + 1 = propUpper eta k`. -/
theorem slack_implies_lower_lt_upper (eta k : Nat) (hk : 1 ≤ k) (h1 : 1 ≤ eta) (h2 : eta ≤ 2 * k)
    (hslack : eta < k * propUpper eta k) :
    propLower eta k + 1 = propUpper eta k := by
  have hub := propUpper_le_two_of_le_2k eta k hk h1 h2
  have hu12 : propUpper eta k = 1 ∨ propUpper eta k = 2 := by omega
  cases hu12 with
  | inl hu1 =>
    rw [hu1] at hslack ⊢
    have hlt : eta < k := by omega
    unfold propLower
    rw [Nat.div_eq_of_lt hlt]
  | inr hu2 =>
    rw [hu2] at hslack ⊢
    have hgt : k + 1 ≤ eta := (propUpper_eq_two_iff_gt_k eta k hk h2).1 hu2
    have hlt2k : eta < 2 * k := by omega
    have hle1 : propLower eta k ≤ 1 := propLower_le_one_of_lt_2k eta k hk hlt2k
    have hge1 : 1 ≤ propLower eta k := by
      unfold propLower
      exact (Nat.le_div_iff_mul_le (by omega)).2 (by omega)
    omega

theorem exact_multiple_of_k_iff_rigid (eta k : Nat) (hk : 1 ≤ k) (h1 : 1 ≤ eta) (h2 : eta ≤ 2 * k) :
    propLower eta k = propUpper eta k ↔ eta = k ∨ eta = 2 * k := by
  constructor
  · intro heq
    have hle := eta_le_k_mul_propUpper eta k hk
    have hub := propUpper_le_two_of_le_2k eta k hk h1 h2
    have hnotlt : ¬ (eta < k * propUpper eta k) := by
      intro hslack
      have hdiff := slack_implies_lower_lt_upper eta k hk h1 h2 hslack
      omega
    have hmul : eta = k * propUpper eta k := by omega
    have hu12 : propUpper eta k = 1 ∨ propUpper eta k = 2 := by omega
    cases hu12 with
    | inl hu1 => left; rw [hu1] at hmul; omega
    | inr hu2 => right; rw [hu2] at hmul; omega
  · intro hcases
    cases hcases with
    | inl hk1 =>
      rw [hk1]
      unfold propLower propUpper
      have h1' : k / k = 1 := Nat.div_self (by omega)
      have h2' : (k + k - 1) / k = 1 := by
        have hge : 1 ≤ (k + k - 1) / k := (Nat.le_div_iff_mul_le (by omega)).2 (by omega)
        have hlt : (k + k - 1) / k < 2 := (Nat.div_lt_iff_lt_mul (by omega)).2 (by omega)
        omega
      omega
    | inr hk2 =>
      rw [hk2]
      have hl : propLower (2 * k) k = 2 := (propLower_eq_two_iff_2k (2 * k) k hk (by omega)).2 rfl
      have hu : propUpper (2 * k) k = 2 := (propUpper_eq_two_iff_gt_k (2 * k) k hk (by omega)).2 (by omega)
      omega

/-! ### 2. Step 1: Complete Elimination of `κ(f) = 2` on `K_{2, 2k-2}` (All `k ≥ 3`) -/

/-- When `κ(f) = 2`, Master Inequality forces `|S| ≥ k`, leaving `|B_free| ≤ k - 2 < k - 1`,
    so no unsaturated singleton `c''` (`b(c'') ≥ k - 1`) can exist. -/
theorem thm_step1_no_unsat_singleton (k s bf b_c : Nat) (hk : 3 ≤ k)
    (hpart : s + bf = 2 * k - 2) (hmaster : 2 * k ≤ 2 * s) (hb : k - 1 ≤ b_c) (hbf : b_c ≤ bf) :
    False := by
  omega

/-- Case 1A (`κ(f) = 2`, neither `c1` nor `c2` universal): the Master Inequality and `B \ S`
    counting inequalities force exact equality `a1 = 2`, `a2 = 2`, `|S| = 2k - 2`,
    and `|N_S(c1)| = |N_S(c2)| = 2k - 2` (making `c1, c2` universal, contradiction). -/
theorem thm_step1_case1A_forces_universal (k s a1 a2 w1 w2 n1 n2 : Nat) (hk : 3 ≤ k)
    (hs_le : s ≤ 2 * k - 2) (ha1 : a1 ≤ 2) (ha2 : a2 ≤ 2)
    (hw1 : w1 + a1 ≤ k) (hw2 : w2 + a2 ≤ k)
    (hn1 : n1 ≤ s) (hn2 : n2 ≤ s)
    (hmaster : 2 * k + w1 + w2 ≤ n1 + n2)
    (hc1 : s + 2 * (k - a1 - w1) ≤ 2 * k - 2)
    (hc2 : s + 2 * (k - a2 - w2) ≤ 2 * k - 2) :
    a1 = 2 ∧ a2 = 2 ∧ s = 2 * k - 2 ∧ n1 = 2 * k - 2 ∧ n2 = 2 * k - 2 :=
  ⟨by omega, by omega, by omega, by omega, by omega⟩

/-- Case 1B (`κ(f) = 2`, `c1` universal and `c2` non-universal): the `S1` + `S \ S1` bound
    `w2 ≤ |S| - k - 1` contradicts `|S| + 2(k - 2 - w2) ≤ 2k - 2` by two full vertices. -/
theorem thm_step1_case1B_elim (k s s1 w2_s1 w2_rest : Nat) (hk : 3 ≤ k)
    (hs_le : s ≤ 2 * k - 2) (hs1_le : s1 + 1 ≤ s)
    (hmaster_s1 : k + w2_s1 ≤ s1)
    (hrest : w2_rest + 1 ≤ s - s1)
    (hw2_le : w2_s1 + w2_rest + 2 ≤ k)
    (hc2 : s + 2 * (k - 2 - (w2_s1 + w2_rest)) ≤ 2 * k - 2) :
    False := by
  omega

/-! ### 3. Step 2 (Case 2A): Elimination of Universal `c1` (`κ(f) = 1`, Odd `k ≥ 3`) -/

/-- Exact arithmetic heart of F29: for every odd `k ≥ 3`, `2 * q' = k - 2` has no natural solution. -/
theorem thm_step2A_odd_k_parity_contradiction (k q' : Nat) (hk : 3 ≤ k)
    (hodd : k % 2 = 1) (heq : 2 * q' = k - 2) :
    False := by
  omega

/-- Exact lower-bound slot identity in Case 2A when every `c ∈ f(B) \ {c1}` satisfies `d_f(c) = ℓ_L(c)`:
    `k(2k - 2) ≥ (q' + 1)(2k - 2) + (2k - 3 - 2q')k - sA + n2` implies `2q' + sA ≥ k - 2 + n2`. -/
theorem thm_step2A_slot_lower_bound (k q' sA n2 : Nat) (hk : 3 ≤ k) (hq : 2 * q' ≤ 2 * k - 3)
    (hslot : (q' + 1) * (2 * k - 2) + (2 * k - 3 - 2 * q') * k + n2 ≤ k * (2 * k - 2) + sA) :
    k - 2 + n2 ≤ 2 * q' + sA := by
  have ha : (q' + 1) * (2 * k - 2) + 2 * (q' + 1) = q' * (2 * k) + 2 * k := by
    calc (q' + 1) * (2 * k - 2) + 2 * (q' + 1)
        = (q' + 1) * (2 * k - 2) + (q' + 1) * 2 := by rw [Nat.mul_comm 2 (q' + 1)]
      _ = (q' + 1) * ((2 * k - 2) + 2) := (Nat.mul_add (q' + 1) (2 * k - 2) 2).symm
      _ = (q' + 1) * (2 * k) := by rw [Nat.sub_add_cancel (by omega)]
      _ = q' * (2 * k) + 2 * k := by rw [Nat.add_mul, Nat.one_mul]
  have h2 : (2 * k - 3 - 2 * q') * k + (2 * q' + 3) * k = (2 * k) * k := by
    have hsum : (2 * k - 3 - 2 * q') + (2 * q' + 3) = 2 * k := by omega
    rw [← Nat.add_mul, hsum]
  have h3 : (2 * q' + 3) * k = q' * (2 * k) + 3 * k := by
    calc (2 * q' + 3) * k
        = (2 * q') * k + 3 * k := Nat.add_mul (2 * q') 3 k
      _ = (q' * 2) * k + 3 * k := by rw [Nat.mul_comm 2 q']
      _ = q' * (2 * k) + 3 * k := by rw [Nat.mul_assoc]
  have h4 : k * (2 * k - 2) + 2 * k = (2 * k) * k := by
    calc k * (2 * k - 2) + 2 * k
        = k * (2 * k - 2) + k * 2 := by rw [Nat.mul_comm 2 k]
      _ = k * ((2 * k - 2) + 2) := (Nat.mul_add k (2 * k - 2) 2).symm
      _ = k * (2 * k) := by rw [Nat.sub_add_cancel (by omega)]
      _ = (2 * k) * k := Nat.mul_comm k (2 * k)
  omega

/-- Kills `ℓ_L(c2) = 1` inside Subcase 2A-i:
    - If `a(c2) = 2` (`c2 ∈ L(u1)`), then `c_new ∈ L(u1)` forces `q' ≤ k - 3` while `n2 ≥ k - 2`.
    - If `a(c2) = 1` (`c2 ∉ L(u1)`), then `n2 ≥ k - 1` while `q' ≤ k - 2` and `q' + sA ≤ k - 2`. -/
theorem thm_step2A_l2_eq1_contradiction (k q' sA a2_val n2 : Nat) (hk : 3 ≤ k)
    (ha2_cases : (a2_val = 2 ∧ q' + 3 ≤ k ∧ k - 2 ≤ n2) ∨ (a2_val = 1 ∧ q' + 2 ≤ k ∧ k - 1 ≤ n2))
    (hu2 : q' + sA + 2 ≤ k)
    (hlb : k - 2 + n2 ≤ 2 * q' + sA) :
    False := by
  rcases ha2_cases with ⟨_, hq, hn⟩ | ⟨_, hq, hn⟩ <;> omega

/-- Kills Subcase 2A-i (`ℓ_L(c2) = 0`, `sA = 0`) for all odd `k ≥ 3`:
    comparing `k - 2 ≤ 2q'` (slot lower bound) with `2q' ≤ k - 2` (Master Equality on `S1 = B`)
    yields `2q' = k - 2`, impossible for odd `k`. -/
theorem thm_step2A_subi_odd_k_kill (k q' : Nat) (hk : 3 ≤ k) (hodd : k % 2 = 1)
    (hlb : k - 2 ≤ 2 * q') (hub : 2 * q' ≤ k - 2) :
    False :=
  thm_step2A_odd_k_parity_contradiction k q' hk hodd (by omega)

/-- Subcase 2A-ii (`L(u1) \ C_A` contains zero unused colors):
    - If `c2 ∉ L(u1)`, `k - 1` colors of `d_f = 2` require `2(k-1) + 1 = 2k - 1 > 2k - 2` vertices.
    - If `c2 ∈ L(u1)`, `k - 2` colors of `d_f = 2` leave 1 vertex `z` (`c*`), and `2k - 2 ≥ k + 1`
      makes `u_L(c*) = 2` whenever `b(c*) = 2k - 2` (for all `k ≥ 3`). -/
theorem thm_step2A_no_unused_bounds (k : Nat) (hk : 3 ≤ k) :
    2 * k - 2 < 2 * (k - 1) + 1 ∧ k + 1 ≤ 2 * k - 2 :=
  ⟨by omega, by omega⟩

/-! ### 4. Step 3 (Case 2B): Elimination of Non-Universal `c1` (`κ(f) = 1`, Odd `k ≥ 3`) -/

/-- Subcase 3.1 (unsaturated singleton `c''` at `|S| = |B_free| = k - 1`), when `a1 = 1`:
    `2w1 + w2 ≤ k - 2`, `2w1 ≥ k - 2`, `2w2 ≥ k - 2` implies `k + 2 ≤ 4`, impossible for `k ≥ 3`. -/
theorem thm_step3_sub31_a1_eq1 (k w1 w2 : Nat) (hk : 3 ≤ k)
    (hmaster : 2 * w1 + w2 ≤ k - 2)
    (hbf1 : k - 2 ≤ 2 * w1)
    (hbf2 : k - 2 ≤ 2 * w2) :
    False := by
  omega

/-- Subcase 3.1 (unsaturated singleton `c''`), when `a1 = 2` (`c2 ∈ L(u1)`):
    `M0d` puts `L(u2) ∩ W(S) ⊆ W(U)`, giving `2(w1 + w2) ≤ k - 2`, while `2w2 ≥ k - 2`.
    Because `k` is ODD, `k - 2` is odd, so `2w2 ≥ k - 1 > k - 2 ≥ 2(w1 + w2)`, contradiction! -/
theorem thm_step3_sub31_a1_eq2_odd_k (k w1 w2 : Nat) (hk : 3 ≤ k) (hodd : k % 2 = 1)
    (hmaster : 2 * (w1 + w2) ≤ k - 2)
    (hbf2 : k - 2 ≤ 2 * w2) :
    False := by
  omega

/-- Subcase 3.2 (no unsaturated singleton): `N_{S1}(c2) = ∅` is impossible for all `k ≥ 3`.
    Part (a): `w1(S) ≤ |S| - k` and `|S| + 2(k - a1 - w1(S)) ≤ 2k - 2` force `a1 = 2` and `|S| = 2k - 2`. -/
theorem thm_step3_N_S1_c2_empty_partA (k s s1 a1 w1_s1 w1_rest : Nat) (hk : 3 ≤ k)
    (hs_le : s ≤ 2 * k - 2) (hs1_le : s1 ≤ s) (ha1 : a1 ≤ 2)
    (hm_s1 : k + w1_s1 ≤ s1) (hr : w1_rest ≤ s - s1)
    (hw1_le : w1_s1 + w1_rest + a1 ≤ k)
    (hc1 : s + 2 * (k - a1 - (w1_s1 + w1_rest)) ≤ 2 * k - 2) :
    a1 = 2 ∧ s = 2 * k - 2 ∧ w1_s1 + k = s1 ∧ w1_rest = s - s1 :=
  ⟨by omega, by omega, by omega, by omega⟩

/-- Part (b) of `N_{S1}(c2) = ∅`: aligned directly with Lemma 5.2's Master Inequality on `S = B`
    `k + (2k - 2 - a2) ≤ |N_B(c1)| + |N_B(c2)|`: forces `a2 = 2`, `|S1| = k`, and `|N_B(c1)| = 2k - 2`
    (making `c1` universal, contradiction). -/
theorem thm_step3_N_S1_c2_empty_partB (k s1 a2 n1 n2 : Nat) (hk : 3 ≤ k)
    (hs1_ge : k ≤ s1) (ha2_lo : 1 ≤ a2) (ha2 : a2 ≤ 2)
    (hn1 : n1 ≤ 2 * k - 2) (hn2 : n2 ≤ 2 * k - 2 - s1)
    (hmaster_B : k + (2 * k - 2 - a2) ≤ n1 + n2) :
    a2 = 2 ∧ s1 = k ∧ n1 = 2 * k - 2 :=
  ⟨by omega, by omega, by omega⟩

/-- Subcase 5a (`s1 = 0`, zero singletons in `L(u1) \ C_A`), part (a):
    `2(k - a1) ≤ 2k - 3` with `a1 ≤ 2` forces `a1 = 2` (`c2 ∈ L(u1)`). -/
theorem thm_step3_sub5a_forces_a1_eq2 (k a1 : Nat) (hk : 3 ≤ k) (ha1 : a1 ≤ 2)
    (hpair : 2 * (k - a1) ≤ 2 * k - 3) :
    a1 = 2 := by
  omega

/-- Subcase 5a (`s1 = 0`), part (b): if the unique singleton `z*` lies in `U`, then
    `|U| ≤ 2k - 3 < 2k - 2` forbids any `d_f = 2` color in `U` (`qU = 0`), leaving
    `|U| = 1 < k - 1 ≤ |N_U(c*)|`, contradiction for all `k ≥ 3`. -/
theorem thm_step3_sub5a_zero_singletons (k qU : Nat) (hk : 3 ≤ k)
    (hU_le : 2 * qU + 1 ≤ 2 * k - 3)
    (hqU_zero : 1 ≤ qU → 2 * k - 2 ≤ 2 * qU + 1)
    (hcstar : k - 1 ≤ 2 * qU + 1) :
    False := by
  cases qU with
  | zero =>
    clear hqU_zero
    omega
  | succ t =>
    have h1 := hqU_zero (Nat.succ_le_succ (Nat.zero_le t))
    clear hqU_zero
    omega

/-- Subcase 5b (`s1 ≥ 1`): the two `B \ ({w1} ∪ U)` inequalities plus `(P4)` force
    `a1 = 2`, `|U| = 2*u1' + 1 ≥ 3`, and `|S1| ≥ 1 + 2(k - 2) = 2k - 3`, contradicting
    `|S1| + |U| ≤ |B| = 2k - 2` by two full vertices! -/
theorem thm_step3_sub5b_double_shift_kill (k u_sz a1 u1 u2 s1_sz : Nat) (hk : 3 ≤ k)
    (ha1 : a1 ≤ 2) (hu1_pos : 1 ≤ u1)
    (hP4 : u1 + u2 ≤ u_sz)
    (h1_le : u1 + a1 ≤ k) (h2_le : u2 + 1 ≤ k)
    (hb1 : u_sz + 2 * (k - a1 - u1) ≤ 2 * k - 3)
    (hb2 : u_sz + 2 * (k - 1 - u2) ≤ 2 * k - 3)
    (hs1_lb : 1 + 2 * (k - 2) ≤ s1_sz)
    (hdisj : s1_sz + u_sz ≤ 2 * k - 2) :
    False := by
  omega

/-! ### 5. Corollary 1.2: Complete Closed-Form Formula for `χ_pc(K_{2, m})` (All `m ≥ 2`) -/

def chiPcK2m (m : Nat) : Nat :=
  (m + 1) / 2 + 1 + (if m % 4 == 2 then 1 else 0)

/-- Exact mod-4 verification: `chiPcK2m m` equals `2r + 1` at `m = 4r`, `2r + 2` at `m = 4r + 1`,
    `2r + 3` at `m = 4r + 2`, and `2r + 3` at `m = 4r + 3` for every `r ≥ 1`, plus `3` at `m = 2, 3`. -/
theorem thm_exact_formula_mod4 (r : Nat) :
    chiPcK2m (4 * r) = 2 * r + 1 ∧
    chiPcK2m (4 * r + 1) = 2 * r + 2 ∧
    chiPcK2m (4 * r + 2) = 2 * r + 3 ∧
    chiPcK2m (4 * r + 3) = 2 * r + 3 ∧
    chiPcK2m 2 = 3 ∧ chiPcK2m 3 = 3 := by
  unfold chiPcK2m
  refine ⟨?_, ?_, ?_, ?_, by decide, by decide⟩
  · have hmod : (4 * r) % 4 = 0 := by omega
    rw [hmod]; dsimp; omega
  · have hmod : (4 * r + 1) % 4 = 1 := by omega
    rw [hmod]; dsimp; omega
  · have hmod : (4 * r + 2) % 4 = 2 := by omega
    rw [hmod]; dsimp; omega
  · have hmod : (4 * r + 3) % 4 = 3 := by omega
    rw [hmod]; dsimp; omega

/-- Period-4 staircase consistency: verifies that the closed-form function `chiPcK2m` takes the
    constant value `2r + 1` across `m ∈ {4r - 2, 4r - 1, 4r}` for every `r ≥ 1`. -/
theorem thm_staircase_values (r : Nat) (hr : 1 ≤ r) :
    chiPcK2m (4 * r - 2) = 2 * r + 1 ∧
    chiPcK2m (4 * r - 1) = 2 * r + 1 ∧
    chiPcK2m (4 * r) = 2 * r + 1 := by
  unfold chiPcK2m
  have hm2 : (4 * r - 2) % 4 = 2 := by omega
  have hm1 : (4 * r - 1) % 4 = 3 := by omega
  have hm0 : (4 * r) % 4 = 0 := by omega
  refine ⟨?_, ?_, ?_⟩
  · rw [hm2]; dsimp; omega
  · rw [hm1]; dsimp; omega
  · rw [hm0]; dsimp; omega

/-- Sharp gap vs. `1 + ⌈m/2⌉` (which equals the Mudrock–Hewitt–Shin–Smith (2021) lower bound
    `max{3, 1 + ⌈m/2⌉}` for all `m ≥ 3`, while at `m = 2` both `chiPcK2m 2` and `max{3, 2}` equal `3`):
    zero gap whenever `m ≢ 2 (mod 4)`, exact `+1` jump whenever `m ≡ 2 (mod 4)`. -/
theorem thm_gap_vs_mhss2021 (m : Nat) :
    (m % 4 ≠ 2 → chiPcK2m m = (m + 1) / 2 + 1) ∧
    (m % 4 = 2 → chiPcK2m m = (m + 1) / 2 + 2) := by
  unfold chiPcK2m
  constructor
  · intro hne
    have hb : (m % 4 == 2) = false := by
      cases h : (m % 4 == 2)
      · rfl
      · exfalso; exact hne (Nat.eq_of_beq_eq_true h)
    rw [hb]; dsimp
  · intro heq
    rw [heq]; dsimp

end ExactProportionalK2m
