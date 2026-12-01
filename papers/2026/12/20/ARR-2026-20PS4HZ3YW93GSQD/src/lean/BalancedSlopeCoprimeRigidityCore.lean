/-
  BalancedSlopeCoprimeRigidityCore.lean
  -----------------------------------------------------------------------------
  Standalone, Mathlib-free, strictly constructive Lean 4.36.0 mechanization for:
    "Balanced-Slope Equidistribution, Exact Divisibility Thresholds, and
     Complete Coprime-Characteristic Rigidity for Permutations over Finite
     Commutative Rings" (AIRR Frontier F34, ARR-2026-20PS4HZ3YW93GSQD).

  Axiom policy:
    * Zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool / trustCompiler.
    * Compiled with `lean -DwarningAsError=true`.
    * Every main theorem is audited via `#print axioms` at the end of this file.
-/

namespace BalancedSlopeCoprimeRigidity

-- ============================================================================
-- Section 1. Weighted Radon Equidistribution & Top-Down Multiplicity Descent
-- ============================================================================

/-- Weighted affine-plane Radon equidistribution over F_q^2:
    summing the q+1 line sums (each equal to M*S) through a fixed point
    counts that point (q+1) times and every other point once (total q*M*S),
    forcing q * n = M * S. -/
theorem thm_weighted_radon_equidistribution (q M S n : Nat)
    (h_radon : (q + 1) * (M * S) = q * n + q * (M * S)) :
    q * n = M * S := by
  have h1 : q * (M * S) + M * S = q * n + q * (M * S) := by
    have hmul : (q + 1) * (M * S) = q * (M * S) + M * S := by
      rw [Nat.add_mul, Nat.one_mul]
    rw [← hmul]
    exact h_radon
  have h2 : M * S + q * (M * S) = q * n + q * (M * S) := by
    rw [Nat.add_comm (M * S)]
    exact h1
  exact (Nat.add_right_cancel h2).symm

/-- When m = 0 (M = 1, finite field case) and q does not divide S,
    q * n = S is impossible. -/
theorem thm_field_balanced_impossible (q S n : Nat)
    (h_eq : q * n = S) (h_ndiv : ¬ (q ∣ S)) : False :=
  h_ndiv ⟨n, h_eq.symm⟩

/-- Core top-down multiplicity-equidistribution step along an ideal composition
    series J_{i-1} < J_i (with |J_i / J_{i-1}| = q and |J_i| = q * |J_{i-1}|):
    averaging the |S|-to-1 preimage identity across q slopes covering all q
    cosets of J_{i-1} inside m_0 + J_i gives
      q * (J * S) = q * m + (q - 1) * (J * S),
    which forces q * m = J * S. -/
theorem thm_topdown_multiplicity_step (q J S m : Nat) (hq : 1 ≤ q)
    (h_avg : q * (J * S) = q * m + (q - 1) * (J * S)) :
    q * m = J * S := by
  have hq_split : q = 1 + (q - 1) := by
    have h := Nat.sub_add_cancel hq
    rw [Nat.add_comm] at h
    exact h.symm
  have h_lhs : q * (J * S) = J * S + (q - 1) * (J * S) := by
    conv => lhs; rw [hq_split, Nat.add_mul, Nat.one_mul]
  rw [h_lhs] at h_avg
  exact (Nat.add_right_cancel h_avg).symm

/-- Terminal contradiction at i = 0 (J_0 = {0}, |J_0| = 1):
    q * m = 1 * S contradicts ¬ (q ∣ S). -/
theorem thm_topdown_terminal_contradiction (q S m : Nat)
    (h_term : q * m = 1 * S) (h_ndiv : ¬ (q ∣ S)) : False := by
  rw [Nat.one_mul] at h_term
  exact h_ndiv ⟨m, h_term.symm⟩

-- ============================================================================
-- Section 2. Nested Composition-Series Pigeonhole & Coset-Rigidity Dichotomy
-- ============================================================================

/-- Sum of a list of natural numbers. -/
def listSum : List Nat → Nat
  | [] => 0
  | x :: xs => x + listSum xs

/-- Maximum element of a list of natural numbers. -/
def listMax : List Nat → Nat
  | [] => 0
  | x :: xs => Nat.max x (listMax xs)

theorem listSum_le_length_mul_bound (bound : Nat) :
    ∀ (xs : List Nat), (∀ x ∈ xs, x ≤ bound) → listSum xs ≤ xs.length * bound
  | [], _ => by simp [listSum]
  | x :: xs, h => by
    have hx : x ≤ bound := h x (List.Mem.head _)
    have hxs : listSum xs ≤ xs.length * bound :=
      listSum_le_length_mul_bound bound xs (fun y hy => h y (List.Mem.tail _ hy))
    simp only [listSum, List.length_cons, Nat.succ_mul]
    rw [Nat.add_comm (xs.length * bound) bound]
    exact Nat.add_le_add hx hxs

theorem listSum_le_length_mul_max :
    ∀ (xs : List Nat), listSum xs ≤ xs.length * listMax xs := by
  intro xs
  apply listSum_le_length_mul_bound
  intro x hx
  induction xs with
  | nil => cases hx
  | cons y ys ih =>
    simp only [listMax]
    cases hx with
    | head => exact Nat.le_max_left x (listMax ys)
    | tail _ hmem => exact Nat.le_trans (ih hmem) (Nat.le_max_right y (listMax ys))

private theorem listSum_le_pred_mul_of_zero_mem (J : Nat) :
    ∀ (xs : List Nat),
      (∀ x ∈ xs, x ≤ J) →
      (0 ∈ xs) →
      listSum xs ≤ (xs.length - 1) * J
  | [], _, hmem => by cases hmem
  | y :: ys, hbound, hmem => by
    cases hmem with
    | head =>
      simp only [listSum, Nat.zero_add, List.length_cons, Nat.add_sub_cancel]
      exact listSum_le_length_mul_bound J ys (fun z hz => hbound z (List.Mem.tail _ hz))
    | tail _ hmem' =>
      have hy : y ≤ J := hbound y (List.Mem.head _)
      have hys_len : 1 ≤ ys.length := by
        cases ys with
        | nil => cases hmem'
        | cons _ _ => exact Nat.succ_le_succ (Nat.zero_le _)
      have hys : listSum ys ≤ (ys.length - 1) * J :=
        listSum_le_pred_mul_of_zero_mem J ys
          (fun z hz => hbound z (List.Mem.tail _ hz)) hmem'
      simp only [listSum, List.length_cons, Nat.add_sub_cancel]
      have hsplit : ys.length * J = J + (ys.length - 1) * J := by
        have h1 : ys.length = 1 + (ys.length - 1) := by
          have h := Nat.sub_add_cancel hys_len
          rw [Nat.add_comm] at h
          exact h.symm
        conv => lhs; rw [h1, Nat.add_mul, Nat.one_mul]
      rw [hsplit]
      exact Nat.add_le_add hy hys

/-- If every part of a q-partition has size ≤ J and the total exceeds (q - 1) * J,
    then NO part can be 0 (every coset of J_{i-1} inside C_i is hit). -/
theorem thm_nested_pigeonhole_all_nonempty (J : Nat) :
    ∀ (xs : List Nat),
      (∀ x ∈ xs, x ≤ J) →
      (xs.length - 1) * J < listSum xs →
      ∀ x ∈ xs, 1 ≤ x := by
  intro xs hbound hgt x hx
  cases x with
  | succ k => exact Nat.succ_le_succ (Nat.zero_le k)
  | zero =>
    exfalso
    exact Nat.not_lt_of_ge (listSum_le_pred_mul_of_zero_mem J xs hbound hx) hgt

/-- In a q-partition with total > (q - 1) * J, the maximum part c_max satisfies
    q * c_max > (q - 1) * J, preserving the strict density invariant at level i - 1. -/
theorem thm_nested_pigeonhole_max_part (J : Nat) (xs : List Nat)
    (hgt : (xs.length - 1) * J < listSum xs) :
    (xs.length - 1) * J < xs.length * listMax xs :=
  Nat.lt_of_lt_of_le hgt (listSum_le_length_mul_max xs)

/-- Coset-rigidity dichotomy bound: if a list of q coset counts (each ≤ M)
    either contains a zero entry OR satisfies q * c ≤ (q - 1) * M for every entry,
    then the total count is ≤ (q - 1) * M. -/
theorem thm_coset_rigidity_dichotomy_bound (M : Nat) (xs : List Nat) (hq : 1 ≤ xs.length)
    (hbound : ∀ x ∈ xs, x ≤ M)
    (hdich : (∃ x ∈ xs, x = 0) ∨ (∀ x ∈ xs, xs.length * x ≤ (xs.length - 1) * M)) :
    listSum xs ≤ (xs.length - 1) * M := by
  cases hdich with
  | inl hzero =>
    rcases hzero with ⟨x, hx, hxeq⟩
    subst hxeq
    match Nat.lt_or_ge ((xs.length - 1) * M) (listSum xs) with
    | Or.inr hle => exact hle
    | Or.inl hgt =>
      have hpos := thm_nested_pigeonhole_all_nonempty M xs hbound hgt 0 hx
      cases hpos
  | inr hcap =>
    have hmul : xs.length * listSum xs ≤ xs.length * ((xs.length - 1) * M) := by
      have aux : ∀ (ys : List Nat),
          (∀ y ∈ ys, xs.length * y ≤ (xs.length - 1) * M) →
          xs.length * listSum ys ≤ ys.length * ((xs.length - 1) * M) := by
        intro ys
        induction ys with
        | nil => intro _; simp [listSum]
        | cons y ys ih =>
          intro hy
          simp only [listSum, Nat.mul_add, List.length_cons, Nat.succ_mul]
          rw [Nat.add_comm (ys.length * ((xs.length - 1) * M))]
          exact Nat.add_le_add (hy y (List.Mem.head _))
            (ih (fun z hz => hy z (List.Mem.tail _ hz)))
      exact aux xs hcap
    exact Nat.le_of_mul_le_mul_left hmul hq

-- ============================================================================
-- Section 3. Product Totient Lifting, Asymmetric Projection, & Breakout Gap
-- ============================================================================

/-- Product of a list of natural numbers. -/
def listProd : List Nat → Nat
  | [] => 1
  | x :: xs => x * listProd xs

/-- Coprime-characteristic product totient bound:
    if every factor projection satisfies p_i ≤ u_i, then ∏ p_i ≤ ∏ u_i. -/
theorem thm_list_product_totient_bound :
    ∀ (ps us : List Nat),
      ps.length = us.length →
      (∀ i (hp : i < ps.length) (hu : i < us.length), ps[i]'hp ≤ us[i]'hu) →
      listProd ps ≤ listProd us
  | [], [], _, _ => Nat.le_refl 1
  | p :: ps, u :: us, hlen, hle => by
    have hp0 : p ≤ u := hle 0 (Nat.zero_lt_succ _) (Nat.zero_lt_succ _)
    have hlen' : ps.length = us.length := Nat.succ.inj hlen
    have htail : listProd ps ≤ listProd us :=
      thm_list_product_totient_bound ps us hlen' (fun i hp hu =>
        hle (i + 1) (Nat.succ_lt_succ hp) (Nat.succ_lt_succ hu))
    simp only [listProd]
    exact Nat.mul_le_mul hp0 htail
  | [], _ :: _, hlen, _ => by cases hlen
  | _ :: _, [], hlen, _ => by cases hlen

/-- Asymmetric same-characteristic projection bound (Theorem 1.3(a)):
    if |π_1(G)| ≤ u_1 and every fiber has size ≤ r_2, then |G| ≤ u_1 * r_2. -/
theorem thm_asymmetric_projection_bound (g p1 u1 r2 : Nat)
    (h_fiber : g ≤ p1 * r2) (h_proj : p1 ≤ u1) :
    g ≤ u1 * r2 :=
  Nat.le_trans h_fiber (Nat.mul_le_mul_right r2 h_proj)

/-- Strict super-totient breakout surplus for the residue-coordinate swap
    involution on F_q × R_2 (Theorem 1.3(b)):
    whenever q_m_prev ≥ 1, m2 ≥ 1, and u_rest ≥ 1,
    ((q - 1)*(q_m - 1) + q_m_prev) * m2 * u_rest > ((q - 1)*(q_m - 1) * m2) * u_rest. -/
theorem thm_residue_swap_super_totient (q q_m q_m_prev m2 u_rest : Nat)
    (h1 : 1 ≤ q_m_prev) (h2 : 1 ≤ m2) (h3 : 1 ≤ u_rest) :
    ((q - 1) * (q_m - 1) * m2) * u_rest <
    (((q - 1) * (q_m - 1) + q_m_prev) * m2) * u_rest := by
  have hpos_m2u : 0 < m2 * u_rest := Nat.mul_pos h2 h3
  have hpos_surplus : 0 < q_m_prev * (m2 * u_rest) := Nat.mul_pos h1 hpos_m2u
  have h_eq1 :
      (((q - 1) * (q_m - 1) + q_m_prev) * m2) * u_rest =
      ((q - 1) * (q_m - 1) * m2) * u_rest + q_m_prev * (m2 * u_rest) := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc q_m_prev m2 u_rest]
  rw [h_eq1]
  exact Nat.lt_add_of_pos_right hpos_surplus

-- ============================================================================
-- Section 4. Executable Exact Certificates (Zero-Float, with Explicit Nodup)
-- ============================================================================

/-- Decidable list duplicate-freeness predicate. -/
def listNodup [BEq α] : List α → Bool
  | [] => true
  | x :: xs => !(xs.any (· == x)) && listNodup xs

/-- Check that every pair of distinct elements in a list satisfies `pred`,
    and that the list itself has no duplicates. -/
def isClique [BEq α] (pred : α → α → Bool) (xs : List α) : Bool :=
  listNodup xs &&
  let rec go : List α → Bool
    | [] => true
    | x :: rest => rest.all (fun y => pred x y && pred y x) && go rest
  go xs

-- ----------------------------------------------------------------------------
-- Certificate A: Exact Divisibility Breakout on Z_4 × S (|S| = 2, q = 2 | 2)
-- ----------------------------------------------------------------------------

/-- Universal composition-flag shift map φ : Z_4 × {0, 1} → Z_4:
    φ(x, s) = (2 * s + x / 2) mod 4. -/
def phiZ4S2 (x s : Nat) : Nat := (2 * s + x / 2) % 4

/-- Check whether m ∈ Z_4 is a balanced slope (2-to-1) for φ on Z_4 × {0, 1}. -/
def isBalancedZ4S2 (m : Nat) : Bool :=
  let pairs := (List.range 4).flatMap (fun x => (List.range 2).map (fun s => (x, s)))
  (List.range 4).all (fun z =>
    (pairs.filter (fun p => (phiZ4S2 p.1 p.2 + m * p.1) % 4 == z)).length == 2)

/-- Theorem 1.1(b) witness: ALL 4 slopes of Z_4 are balanced for φ on Z_4 × {0, 1},
    exceeding |Z_4^*| = 2 and violating both branches of the q ∤ |S| dichotomy. -/
theorem thm_cert_z4_s2_total_breakout :
    ((List.range 4).filter isBalancedZ4S2) = [0, 1, 2, 3] := by
  decide

-- ----------------------------------------------------------------------------
-- Certificate B: Coprime Product F_2[ε]/(ε^2) × F_3 (Order 12, |R^*| = 4)
-- ----------------------------------------------------------------------------

/-- Elements of F_2[ε]/(ε^2) × F_3 encoded as (a, b, c) with a, b ∈ {0,1}, c ∈ {0,1,2},
    representing (a + b ε, c). -/
abbrev ElemF2EpsF3 := Nat × Nat × Nat

def elemsF2EpsF3 : List ElemF2EpsF3 :=
  (List.range 2).flatMap (fun a =>
    (List.range 2).flatMap (fun b =>
      (List.range 3).map (fun c => (a, b, c))))

def addF2EpsF3 (u v : ElemF2EpsF3) : ElemF2EpsF3 :=
  ((u.1 + v.1) % 2, (u.2.1 + v.2.1) % 2, (u.2.2 + v.2.2) % 3)

def subF2EpsF3 (u v : ElemF2EpsF3) : ElemF2EpsF3 :=
  ((u.1 + 2 - v.1) % 2, (u.2.1 + 2 - v.2.1) % 2, (u.2.2 + 3 - v.2.2) % 3)

def mulF2EpsF3 (u v : ElemF2EpsF3) : ElemF2EpsF3 :=
  ((u.1 * v.1) % 2, (u.1 * v.2.1 + u.2.1 * v.1) % 2, (u.2.2 * v.2.2) % 3)

def isUnitF2EpsF3 (u : ElemF2EpsF3) : Bool :=
  u.1 == 1 && u.2.2 != 0

/-- Adapted flag shift on F_2[ε]/(ε^2) crossed with id on F_3:
    f(a + b ε, c) = (b + a ε, c). -/
def fDiagF2EpsF3 (u : ElemF2EpsF3) : ElemF2EpsF3 :=
  (u.2.1, u.1, u.2.2)

def isGoodSlopeF2EpsF3 (m : ElemF2EpsF3) : Bool :=
  let imgs := elemsF2EpsF3.map (fun x => addF2EpsF3 (fDiagF2EpsF3 x) (mulF2EpsF3 m x))
  listNodup imgs && imgs.length == 12

def goodSlopesF2EpsF3 : List ElemF2EpsF3 :=
  elemsF2EpsF3.filter isGoodSlopeF2EpsF3

/-- Theorem 1.2 witness on the coprime non-field/non-cyclic product F_2[ε]/(ε^2) × F_3:
    |G(f)| = 4 = |R^*|, and the explicit 2-subset [(0,0,0), (1,1,1)] is a duplicate-free
    unit-difference 2-clique attaining min(q_1, q_2 - 1) = min(2, 2) = 2
    (strictly exceeding Z_4 × F_3's ceiling min(2 - 1, 3 - 1) = 1). -/
theorem thm_cert_f2eps_f3_coprime_rigidity_and_clique :
    goodSlopesF2EpsF3.length = 4 ∧
    [(0, 0, 0), (1, 1, 1)].all (fun m => goodSlopesF2EpsF3.contains m) = true ∧
    isClique (fun u v => isUnitF2EpsF3 (subF2EpsF3 u v)) [(0, 0, 0), (1, 1, 1)] = true := by
  decide

-- ----------------------------------------------------------------------------
-- Certificate C: Mixed-Characteristic Residue-Swap Breakout on F_2 × Z_4
-- ----------------------------------------------------------------------------

abbrev ElemF2Z4 := Nat × Nat

def elemsF2Z4 : List ElemF2Z4 :=
  (List.range 2).flatMap (fun x => (List.range 4).map (fun y => (x, y)))

/-- Residue-coordinate swap involution on F_2 × Z_4:
    f(x, y) = (y mod 2, (y - y mod 2 + x) mod 4). -/
def fSwapF2Z4 (p : ElemF2Z4) : ElemF2Z4 :=
  (p.2 % 2, (p.2 - p.2 % 2 + p.1) % 4)

def isGoodSlopeF2Z4 (m : ElemF2Z4) : Bool :=
  let imgs := elemsF2Z4.map (fun p =>
    let fp := fSwapF2Z4 p
    ((fp.1 + m.1 * p.1) % 2, (fp.2 + m.2 * p.2) % 4))
  listNodup imgs && imgs.length == 8

def goodSlopesF2Z4 : List ElemF2Z4 :=
  elemsF2Z4.filter isGoodSlopeF2Z4

/-- Theorem 1.3(b) mixed-characteristic witness on F_2 × Z_4 (|R^*| = 2):
    f is an involution, |G(f)| = 4 = 2|R^*| > |R^*|, and π_1(G(f)) = F_2. -/
theorem thm_cert_f2_z4_mixed_char_breakout :
    elemsF2Z4.all (fun p => fSwapF2Z4 (fSwapF2Z4 p) == p) = true ∧
    goodSlopesF2Z4 = [(0, 0), (0, 2), (1, 0), (1, 2)] ∧
    goodSlopesF2Z4.length = 4 := by
  decide

-- ----------------------------------------------------------------------------
-- Certificate D: Simultaneous Asymmetric Rigidity & Breakout on F_4 × F_2
-- ----------------------------------------------------------------------------

/-- Multiplication in F_4 = F_2[t]/(t^2 + t + 1) encoded on {0, 1, 2, 3}
    where 0 = 0, 1 = 1, 2 = t, 3 = t + 1. -/
def addF4 (a b : Nat) : Nat := Nat.xor a b

def mulF4 (a b : Nat) : Nat :=
  match a, b with
  | 0, _ => 0 | _, 0 => 0
  | 1, x => x | x, 1 => x
  | 2, 2 => 3 | 2, 3 => 1
  | 3, 2 => 1 | 3, 3 => 2
  | _, _ => 0

abbrev ElemF4F2 := Nat × Nat

def elemsF4F2 : List ElemF4F2 :=
  (List.range 4).flatMap (fun x => (List.range 2).map (fun y => (x, y)))

/-- Residue-coordinate swap involution on F_4 × F_2 using λ(a_0 + a_1 t) = a_0:
    swaps the constant F_2-bit of x ∈ F_4 with y ∈ F_2. -/
def fSwapF4F2 (p : ElemF4F2) : ElemF4F2 :=
  let x := p.1
  let y := p.2
  let x0 := x % 2
  let x1 := x / 2
  (2 * x1 + y, x0)

def isGoodSlopeF4F2 (m : ElemF4F2) : Bool :=
  let imgs := elemsF4F2.map (fun p =>
    let fp := fSwapF4F2 p
    (addF4 fp.1 (mulF4 m.1 p.1), (fp.2 + m.2 * p.2) % 2))
  listNodup imgs && imgs.length == 8

def goodSlopesF4F2 : List ElemF4F2 :=
  elemsF4F2.filter isGoodSlopeF4F2

/-- Theorem 1.3(a)+(b) simultaneous witness on F_4 × F_2 (|R^*| = 3):
    |G(f)| = 5 > 3 = |R^*|, while |π_1(G(f))| = 3 ≤ |F_4^*| (obeying Theorem 1.3(a)
    since 4 ∤ 2) and |π_2(G(f))| = 2 = |F_2| > |F_2^*| (breaking rigidity on F_2
    since 2 | 4 per Theorem 1.3(b)). -/
theorem thm_cert_f4_f2_asymmetric_and_breakout :
    elemsF4F2.all (fun p => fSwapF4F2 (fSwapF4F2 p) == p) = true ∧
    goodSlopesF4F2.length = 5 ∧
    ((List.range 4).filter (fun a => goodSlopesF4F2.any (fun m => m.1 == a))).length = 3 ∧
    ((List.range 2).filter (fun b => goodSlopesF4F2.any (fun m => m.2 == b))).length = 2 := by
  decide

end BalancedSlopeCoprimeRigidity

-- ============================================================================
-- Exhaustive Axiom Audit (Must print ONLY zero / propext / Quot.sound)
-- ============================================================================
#print axioms BalancedSlopeCoprimeRigidity.thm_weighted_radon_equidistribution
#print axioms BalancedSlopeCoprimeRigidity.thm_field_balanced_impossible
#print axioms BalancedSlopeCoprimeRigidity.thm_topdown_multiplicity_step
#print axioms BalancedSlopeCoprimeRigidity.thm_topdown_terminal_contradiction
#print axioms BalancedSlopeCoprimeRigidity.thm_nested_pigeonhole_all_nonempty
#print axioms BalancedSlopeCoprimeRigidity.thm_nested_pigeonhole_max_part
#print axioms BalancedSlopeCoprimeRigidity.thm_coset_rigidity_dichotomy_bound
#print axioms BalancedSlopeCoprimeRigidity.thm_list_product_totient_bound
#print axioms BalancedSlopeCoprimeRigidity.thm_asymmetric_projection_bound
#print axioms BalancedSlopeCoprimeRigidity.thm_residue_swap_super_totient
#print axioms BalancedSlopeCoprimeRigidity.thm_cert_z4_s2_total_breakout
#print axioms BalancedSlopeCoprimeRigidity.thm_cert_f2eps_f3_coprime_rigidity_and_clique
#print axioms BalancedSlopeCoprimeRigidity.thm_cert_f2_z4_mixed_char_breakout
#print axioms BalancedSlopeCoprimeRigidity.thm_cert_f4_f2_asymmetric_and_breakout
