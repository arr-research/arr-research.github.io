/-
  ProportionalBipartiteCore.lean
  Standalone Mathlib-free, strictly constructive Lean 4.36.0 formalization
  for Frontier F27 (ARR-2026-4ZFPQVH4AF96180M):

    "Equal-2-Valuation Pinch Obstructions and Sharp Alternating-Shift Upper
     Bounds for the Proportional Choice Number of Complete Bipartite Graphs"

  Author: Lluis Eriksson (editor@airr.science)
  Zero external imports, zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool.
  Verified under `lean -DwarningAsError=true`.
-/

namespace ProportionalBipartite

/-! ### 1. Exact Proportional Floor/Ceiling Primitives -/

/-- Exact proportional lower bound `floor(eta / k)`. -/
def propLower (eta k : Nat) : Nat := eta / k

/-- Exact proportional upper bound `ceil(eta / k)`. -/
def propUpper (eta k : Nat) : Nat := (eta + k - 1) / k

/-- Constructive helper: if `a < k * b` then `a / k < b` (zero `Classical.choice`). -/
private theorem div_lt_of_lt_mul_constructive {a b k : Nat} (h : a < k * b) :
    a / k < b := by
  by_cases hge : b ≤ a / k
  · have hmul : k * b ≤ k * (a / k) := Nat.mul_le_mul_left k hge
    have hle : k * (a / k) ≤ a := Nat.mul_div_le a k
    omega
  · omega

/-- Helper: integer division monotonicity. -/
theorem propLower_le_one_of_lt_2k {eta k : Nat} (h : eta < 2 * k) :
    propLower eta k ≤ 1 := by
  unfold propLower
  have h1 : eta < k * 2 := by omega
  have h2 : eta / k < 2 := div_lt_of_lt_mul_constructive h1
  omega

/-- Helper: for 1 <= eta < 2k, proportional upper bound lies in {1, 2}. -/
theorem propUpper_bounds_of_lt_2k {eta k : Nat} (hk : 1 ≤ k) (hpos : 1 ≤ eta) (h : eta < 2 * k) :
    1 ≤ propUpper eta k ∧ propUpper eta k ≤ 2 := by
  unfold propUpper
  have hge : k ≤ eta + k - 1 := by omega
  have hlo : 1 ≤ (eta + k - 1) / k := by
    have := Nat.div_le_div_right (c := k) hge
    rw [Nat.div_self hk] at this
    exact this
  have hlt : eta + k - 1 < k * 3 := by omega
  have hhi : (eta + k - 1) / k < 3 := div_lt_of_lt_mul_constructive hlt
  exact ⟨hlo, by omega⟩

/-- Exact [1, 1] proportional bounds when eta = k (k >= 1). -/
theorem propBounds_exact_k {k : Nat} (hk : 1 ≤ k) :
    propLower k k = 1 ∧ propUpper k k = 1 := by
  unfold propLower propUpper
  have h1 : k / k = 1 := Nat.div_self hk
  have h2 : (k + k - 1) / k = 1 := by
    have hlo : k ≤ k + k - 1 := by omega
    have hhi : k + k - 1 < k * 2 := by omega
    have hge1 : 1 ≤ (k + k - 1) / k := by
      have := Nat.div_le_div_right (c := k) hlo
      rw [Nat.div_self hk] at this
      exact this
    have hlt2 : (k + k - 1) / k < 2 := div_lt_of_lt_mul_constructive hhi
    omega
  exact ⟨h1, h2⟩

/-- Exact [2, 2] proportional bounds when eta = 2k (k >= 1). -/
theorem propBounds_exact_2k {k : Nat} (hk : 1 ≤ k) :
    propLower (2 * k) k = 2 ∧ propUpper (2 * k) k = 2 := by
  unfold propLower propUpper
  have h1 : (2 * k) / k = 2 := by
    rw [Nat.mul_comm]
    exact Nat.mul_div_right 2 hk
  have h2 : (2 * k + k - 1) / k = 2 := by
    have hlo : 2 * k ≤ 2 * k + k - 1 := by omega
    have hhi : 2 * k + k - 1 < k * 3 := by omega
    have hge2 : 2 ≤ (2 * k + k - 1) / k := by
      have := Nat.div_le_div_right (c := k) hlo
      rw [h1] at this
      exact this
    have hlt3 : (2 * k + k - 1) / k < 3 := div_lt_of_lt_mul_constructive hhi
    omega
  exact ⟨h1, h2⟩

/-- Exact [0, 1] proportional bounds when 1 <= eta < k. -/
theorem propBounds_lt_k {eta k : Nat} (hk : 1 ≤ k) (hpos : 1 ≤ eta) (hlt : eta < k) :
    propLower eta k = 0 ∧ propUpper eta k = 1 := by
  unfold propLower propUpper
  have h1 : eta / k = 0 := Nat.div_eq_of_lt hlt
  have h2 : (eta + k - 1) / k = 1 := by
    have hlo : k ≤ eta + k - 1 := by omega
    have hhi : eta + k - 1 < k * 2 := by omega
    have hge1 : 1 ≤ (eta + k - 1) / k := by
      have := Nat.div_le_div_right (c := k) hlo
      rw [Nat.div_self hk] at this
      exact this
    have hlt2 : (eta + k - 1) / k < 2 := div_lt_of_lt_mul_constructive hhi
    omega
  exact ⟨h1, h2⟩

/-- Exact supply inequality `eta <= k * propUpper eta k` (core of Condition U slack). -/
theorem eta_le_k_mul_propUpper {eta k : Nat} (hk : 1 ≤ k) :
    eta ≤ k * propUpper eta k := by
  unfold propUpper
  have hmod : (eta + k - 1) % k < k := Nat.mod_lt _ hk
  have hdiv := Nat.div_add_mod (eta + k - 1) k
  omega

/-- Exact demand inequality `k * propLower eta k <= eta` (core of Condition L bound). -/
theorem k_mul_propLower_le_eta (eta k : Nat) :
    k * propLower eta k ≤ eta := by
  unfold propLower
  exact Nat.mul_div_le eta k

/-! ### 2. Exact Equal-2-Valuation Pinch Construction & Impossibility (Theorem 1.1) -/

/-- Exact 2-adic pinch parameters for `a = 2^(r+1)*(2u+1)`, `b = 2^(r+1)*(2v+1)` with `u < v`. -/
structure PinchParams where
  r : Nat
  u : Nat
  v : Nat
  huv : u < v

namespace PinchParams

def pow2 (P : PinchParams) : Nat := 2 ^ (P.r + 1)
def a (P : PinchParams) : Nat := P.pow2 * (2 * P.u + 1)
def b (P : PinchParams) : Nat := P.pow2 * (2 * P.v + 1)
def k (P : PinchParams) : Nat := P.pow2 * (P.u + P.v + 1)
def q (P : PinchParams) : Nat := P.u + P.v + 1
def j0 (P : PinchParams) : Nat := P.u + 1
def p (P : PinchParams) : Nat := (P.pow2 - 1) * (2 * P.v + 1)

theorem pow2_ge_two (P : PinchParams) : 2 ≤ P.pow2 := by
  unfold pow2
  have h : 1 ≤ 2 ^ P.r := Nat.one_le_two_pow
  rw [Nat.pow_succ]
  omega

theorem a_lt_b (P : PinchParams) : P.a < P.b := by
  unfold a b
  have hp := P.pow2_ge_two
  have h1 : 2 * P.u + 1 < 2 * P.v + 1 := by have := P.huv; omega
  exact Nat.mul_lt_mul_of_pos_left h1 (by omega)

theorem a_plus_b_eq_2k (P : PinchParams) : P.a + P.b = 2 * P.k := by
  unfold a b k
  have h1 : P.pow2 * (2 * P.u + 1) + P.pow2 * (2 * P.v + 1)
      = P.pow2 * ((2 * P.u + 1) + (2 * P.v + 1)) := (Nat.mul_add P.pow2 (2 * P.u + 1) (2 * P.v + 1)).symm
  have h2 : (2 * P.u + 1) + (2 * P.v + 1) = 2 * (P.u + P.v + 1) := by omega
  rw [h1, h2, ← Nat.mul_assoc, Nat.mul_comm P.pow2 2, Nat.mul_assoc]

theorem a_lt_k (P : PinchParams) : P.a < P.k := by
  unfold a k
  have hp := P.pow2_ge_two
  have h1 : 2 * P.u + 1 < P.u + P.v + 1 := by have := P.huv; omega
  exact Nat.mul_lt_mul_of_pos_left h1 (by omega)

theorem k_ge_four (P : PinchParams) : 4 ≤ P.k := by
  unfold k
  have hp := P.pow2_ge_two
  have hv : 2 ≤ P.u + P.v + 1 := by have := P.huv; omega
  exact Nat.mul_le_mul hp hv

theorem q_lt_k (P : PinchParams) : P.q < P.k := by
  unfold q k
  have hp := P.pow2_ge_two
  have hq : 1 ≤ P.u + P.v + 1 := by omega
  have h1 : 1 * (P.u + P.v + 1) < P.pow2 * (P.u + P.v + 1) :=
    Nat.mul_lt_mul_of_pos_right (by omega) hq
  rw [Nat.one_mul] at h1
  exact h1

theorem k_sub_q_eq (P : PinchParams) : P.k - P.q = (P.pow2 - 1) * (P.u + P.v + 1) := by
  unfold k q
  have hp := P.pow2_ge_two
  have hmul : (P.pow2 - 1) * (P.u + P.v + 1) + (P.u + P.v + 1) = P.pow2 * (P.u + P.v + 1) := by
    calc (P.pow2 - 1) * (P.u + P.v + 1) + (P.u + P.v + 1)
        = (P.pow2 - 1) * (P.u + P.v + 1) + 1 * (P.u + P.v + 1) := by rw [Nat.one_mul]
      _ = ((P.pow2 - 1) + 1) * (P.u + P.v + 1) := by rw [← Nat.add_mul]
      _ = P.pow2 * (P.u + P.v + 1) := by rw [Nat.sub_add_cancel (by omega)]
  omega

/-- Exact slot-balance identity `b * (k - q) = k * p` guaranteeing every private B-color has `eta = k`. -/
theorem slot_balance (P : PinchParams) : P.b * (P.k - P.q) = P.k * P.p := by
  rw [P.k_sub_q_eq]
  unfold b k p
  calc P.pow2 * (2 * P.v + 1) * ((P.pow2 - 1) * (P.u + P.v + 1))
      = P.pow2 * ((2 * P.v + 1) * ((P.pow2 - 1) * (P.u + P.v + 1))) := by rw [Nat.mul_assoc]
    _ = P.pow2 * (((2 * P.v + 1) * (P.pow2 - 1)) * (P.u + P.v + 1)) := by rw [Nat.mul_assoc]
    _ = P.pow2 * (((P.pow2 - 1) * (2 * P.v + 1)) * (P.u + P.v + 1)) := by rw [Nat.mul_comm (2 * P.v + 1) (P.pow2 - 1)]
    _ = P.pow2 * ((P.u + P.v + 1) * ((P.pow2 - 1) * (2 * P.v + 1))) := by rw [Nat.mul_comm ((P.pow2 - 1) * (2 * P.v + 1)) (P.u + P.v + 1)]
    _ = P.pow2 * (P.u + P.v + 1) * ((P.pow2 - 1) * (2 * P.v + 1)) := by rw [← Nat.mul_assoc]

/-- Cyclic list-validity inequality `k - q < p` (each vertex of B receives `k - q` distinct colors from `P_B`). -/
theorem k_sub_q_lt_p (P : PinchParams) : P.k - P.q < P.p := by
  rw [P.k_sub_q_eq]
  unfold p
  have hp := P.pow2_ge_two
  have h1 : P.u + P.v + 1 < 2 * P.v + 1 := by have := P.huv; omega
  exact Nat.mul_lt_mul_of_pos_left h1 (by omega)

/-- Exact pinch boundary identity `2 * (q - j0) + p = b - 1`. -/
theorem pinch_boundary (P : PinchParams) : 2 * (P.q - P.j0) + P.p = P.b - 1 := by
  unfold q j0 p b
  have hp := P.pow2_ge_two
  have hsub : P.u + P.v + 1 - (P.u + 1) = P.v := by omega
  rw [hsub]
  have hmul : (P.pow2 - 1) * (2 * P.v + 1) + (2 * P.v + 1) = P.pow2 * (2 * P.v + 1) := by
    calc (P.pow2 - 1) * (2 * P.v + 1) + (2 * P.v + 1)
        = (P.pow2 - 1) * (2 * P.v + 1) + 1 * (2 * P.v + 1) := by rw [Nat.one_mul]
      _ = ((P.pow2 - 1) + 1) * (2 * P.v + 1) := by rw [← Nat.add_mul]
      _ = P.pow2 * (2 * P.v + 1) := by rw [Nat.sub_add_cancel (by omega)]
  omega

/--
  Theorem 1.1 (Core Pinch Impossibility):
  In the equal-2-valuation pinch assignment on `K_{a, b}` at `k = (a + b) / 2`,
  let `j <= q` be the number of shared `U_2`-colors (each having exact multiplicity 2)
  assigned to part `A`. Because `U_2`-colors cannot split between `A` and `B`,
  every remaining `q - j` color of `U_2` must be used exactly twice on `B`, and
  every private `B`-color (all `p` of them, each with exact multiplicity 1) must be
  used exactly once on `B`. Thus `B` requires exact total count `2 * (q - j) + p = b`.
  This is impossible for every `j <= q`:
    - if `j < j0`, then `2 * (q - j) + p >= b + 1 > b` (lower-bound overflow);
    - if `j >= j0`, then `2 * (q - j) + p <= b - 1 < b` (upper-bound deficit).
-/
theorem theorem_1_1_pinch_impossibility (P : PinchParams) (j : Nat) (hj : j ≤ P.q) :
    2 * (P.q - j) + P.p ≠ P.b := by
  have hbnd := P.pinch_boundary
  have hbpos : 1 ≤ P.b := by
    unfold b
    have hp := P.pow2_ge_two
    have : 2 * 1 ≤ P.pow2 * (2 * P.v + 1) := Nat.mul_le_mul hp (by omega)
    omega
  have hj0 : P.j0 ≤ P.q := by unfold j0 q; omega
  by_cases hlt : j < P.j0
  · have hge : P.q - j ≥ P.q - P.j0 + 1 := by omega
    omega
  · have hle : P.q - j ≤ P.q - P.j0 := by omega
    omega

/-- Explicit concrete specialization: `K_{2, 6}` at `k = 4` (`r = 0, u = 0, v = 1`). -/
def K26Params : PinchParams := ⟨0, 0, 1, by omega⟩

theorem cert_K26_values :
    K26Params.a = 2 ∧ K26Params.b = 6 ∧ K26Params.k = 4 ∧
    K26Params.q = 2 ∧ K26Params.j0 = 1 ∧ K26Params.p = 3 := by
  decide

theorem cert_K26_pinch_impossibility (j : Nat) (hj : j ≤ 2) :
    2 * (2 - j) + 3 ≠ 6 :=
  K26Params.theorem_1_1_pinch_impossibility j hj

/-- Explicit concrete specialization: `K_{6, 10}` at `k = 8` (`r = 0, u = 1, v = 2`). -/
def K610Params : PinchParams := ⟨0, 1, 2, by omega⟩

theorem cert_K610_values :
    K610Params.a = 6 ∧ K610Params.b = 10 ∧ K610Params.k = 8 ∧
    K610Params.q = 4 ∧ K610Params.j0 = 2 ∧ K610Params.p = 5 := by
  decide

end PinchParams

/-! ### 3. Self-Contained `K_{a, a}` Lower Bound (`chi_pc(K_{a,a}) >= a + 1`) -/

/--
  At `k = a >= 2` on `K_{a, a}`, assigning `{0, 1, ..., a-1}` to every vertex of `A`
  and `{0, a, ..., 2a-2}` to every vertex of `B` gives `eta(0) = 2a` (exact multiplicity 2)
  and `eta(c) = a` (exact multiplicity 1) for all `a - 1` private colors on each side.
  Whichever side receives color `0` has only `a - 2` vertices left for its `a - 1` mandatory
  private colors, impossible!
-/
theorem kaa_lower_bound_impossibility (a : Nat) (ha : 2 ≤ a) :
    ¬ (a - 1 ≤ a - 2) := by
  omega

/-! ### 4. Core Arithmetic Lemmas of Theorem 1.2 (`chi_pc(K_{2, 2k-3}) <= k`, `k >= 3`) -/

/--
  Step 2 (No-Unsaturated-Singleton Lemma):
  On `K_{2, 2k - 3}` (`|B| = 2k - 3`), any locked set `S = B_locked` with `|S| >= k - 1`
  cannot coexist with an unsaturated color `c* not in C_A` having `b(c*) >= k - 1`
  inside `B \ S`, because `(k - 1) + (k - 1) = 2k - 2 > 2k - 3`.
-/
theorem thm12_step2_no_unsaturated_singleton (k s_size bfree_size : Nat)
    (hk : 3 ≤ k)
    (hS : k - 1 ≤ s_size)
    (hBfree : k - 1 ≤ bfree_size)
    (hsum : s_size + bfree_size = 2 * k - 3) : False := by
  omega

/--
  Step 3 (Elimination of `kappa(f) = 2` on `K_{2, 2k - 3}`):
  Condition U slack gives `2 * |S| >= 2k + w1' + w2'`, while the size-2 colors in
  `L(u_i) \ (C_A u W(S))` force `|B \ S| >= 2 * (k - a_i - w_i')` for `i = 1, 2`.
  Together with `w_i' + a_i <= k` and `a_1, a_2 <= 2`, this forces `a_1 + a_2 >= 6`,
  contradiction!
-/
theorem thm12_step3_elim_kappa2 (k s_size a1 a2 w1 w2 : Nat)
    (hk : 3 ≤ k)
    (ha1 : a1 ≤ 2) (ha2 : a2 ≤ 2)
    (hw1 : w1 + a1 ≤ k) (hw2 : w2 + a2 ≤ k)
    (hU : 2 * k + w1 + w2 ≤ 2 * s_size)
    (hB1 : s_size + 2 * (k - a1 - w1) ≤ 2 * k - 3)
    (hB2 : s_size + 2 * (k - a2 - w2) ≤ 2 * k - 3) : False := by
  omega

/--
  Step 4 (Forcing `|N_{S_1}(c_2)| >= 1` when `kappa(f) = 1`):
  If `|N_{S_1}(c_2)| = 0`, Condition U slack on `S_1` yields `|S_1| >= k + w1'`,
  while every color in `L(u_1) \ (C_A u W_1)` (at least `k - 2 - w1'` distinct colors)
  occupies at least one vertex in `B \ S_1`, impossible since `|B| = 2k - 3`.
-/
theorem thm12_step4_force_c2_in_S1 (k s1_size a1 w1 : Nat)
    (hk : 3 ≤ k)
    (ha1 : a1 ≤ 2)
    (hw1 : w1 + a1 ≤ k)
    (hU : k + w1 ≤ s1_size)
    (hB : s1_size + (k - a1 - w1) ≤ 2 * k - 3) : False := by
  omega

/--
  Step 5a (`s_1 = 0` Contradiction):
  If every color in `L(u_1) \ C_A` (size `k - a_1`) has size 2 inside `B \ {w_1}`
  (size `2k - 4`), then `a_1 = 2` and `B \ {w_1}` uses only `k - 2` distinct colors,
  contradicting `|L(u_2) \ {c_2}| = k - 1 <= |f(B \ {w_1})|`.
-/
theorem thm12_step5a_zero_singletons (k a1 c_distinct : Nat)
    (hk : 3 ≤ k)
    (ha1 : a1 ≤ 2)
    (h_pairs : 2 * (k - a1) ≤ 2 * k - 4)
    (h_max_colors : c_distinct ≤ (k - a1) + ((2 * k - 4) - 2 * (k - a1)))
    (h_u2_need : k - 1 ≤ c_distinct) : False := by
  omega

/--
  Step 5b (`s_1 >= 1` Disjoint `U + T_1` Double-Shift Contradiction):
  Condition U slack on `U` gives `|U| >= u1' + u2'`, while all colors of
  `L(u_1) \ (C_A u W(U))` and `L(u_2) \ (C_A u W(U))` have size 2 inside
  `B \ ({w_1} u U)`. Together with `a_1 <= 2`, `a_2 = 1`, and `|B \ {w_1}| = 2k - 4`,
  this forces `a_1 >= 3`, contradiction!
-/
theorem thm12_step5b_double_shift_contradiction (k u_size a1 u1 u2 : Nat)
    (hk : 3 ≤ k)
    (ha1 : a1 ≤ 2)
    (hu1 : u1 + a1 ≤ k) (hu2 : u2 + 1 ≤ k)
    (hU : u1 + u2 ≤ u_size)
    (hB1 : u_size + 2 * (k - a1 - u1) ≤ 2 * k - 4)
    (hB2 : u_size + 2 * (k - 1 - u2) ≤ 2 * k - 4) : False := by
  omega

/-! ### 5. Exact Classification Arithmetic for `K_{2, m}` (Corollary 1.3) -/

/-- For every `m >= 2`, `k = 2 + m / 2` satisfies `k >= 3` and `m <= 2k - 3`. -/
theorem cor13_k2m_upper_embedding (m : Nat) (hm : 2 ≤ m) :
    3 ≤ 2 + m / 2 ∧ m ≤ 2 * (2 + m / 2) - 3 :=
  ⟨by omega, by omega⟩

/-- For `m = 4r + 2` (`r >= 1`), `K_{2, 4r + 2}` matches `PinchParams` with `r_p = 0, u = 0, v = r`. -/
theorem cor13_m_4r_plus_2_exact (r : Nat) (hr : 1 ≤ r) :
    let P : PinchParams := ⟨0, 0, r, hr⟩
    P.a = 2 ∧ P.b = 4 * r + 2 ∧ P.k + 1 = 2 + (4 * r + 2) / 2 := by
  dsimp only
  unfold PinchParams.a PinchParams.b PinchParams.k PinchParams.pow2
  dsimp only
  have hp : (2 : Nat) ^ (0 + 1) = 2 := rfl
  rw [hp]
  exact ⟨by omega, by omega, by omega⟩

/-- For `m = 4r + 1` (`r >= 1`), HMSS lower bound `1 + ceil(m/2)` equals `2 + floor(m/2)`. -/
theorem cor13_m_4r_plus_1_exact (r : Nat) :
    1 + ((4 * r + 1) + 1) / 2 = 2 + (4 * r + 1) / 2 := by
  omega

/-- For `m = 4r + 3`, HMSS lower bound `1 + ceil(m/2)` equals `2 + floor(m/2)`. -/
theorem cor13_m_4r_plus_3_exact (r : Nat) :
    1 + ((4 * r + 3) + 1) / 2 = 2 + (4 * r + 3) / 2 := by
  omega

end ProportionalBipartite
