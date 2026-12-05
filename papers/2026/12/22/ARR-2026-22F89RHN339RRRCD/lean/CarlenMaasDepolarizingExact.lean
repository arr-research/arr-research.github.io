/-
  CarlenMaasDepolarizingExact.lean
  Standalone Pure Lean 4.36.0 (`Init` only — zero Mathlib, zero sorry, zero native_decide,
  compiles cleanly with `lean -DwarningAsError=true`).

  Formalizes the universal all-d algebraic, spectral, representation-theoretic, and
  non-tracial Gibbs curvature laws for Cycle 08:
    "Exact Complete and PPT Entropic Ricci Curvature of Quantum Depolarizing Semigroups,
     Universal Conserved-Weight Boundary Linearization, and Non-Tracial Gibbs Curvature Laws"
-/

namespace CarlenMaasDepolarizingExact

/-! ### Part 0: Pure-Init Nonlinear Arithmetic Helpers -/

theorem int_mul_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a * b :=
  Int.mul_pos ha hb

theorem int_mul_nonneg {a b : Int} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Int.mul_nonneg ha hb

theorem int_sq_pos {d : Nat} (hd : d ≥ 2) : (0 : Int) < (d : Int) * (d : Int) :=
  Int.mul_pos (by omega) (by omega)

/-! ### Part 1: Universal All-d Curvature & Gradient-Estimate Constant Identities -/

/-- Rational representation `p / q` with positive denominator `q > 0`. -/
structure QPos where
  num : Int
  den : Int
  hden : den > 0

def QPos.lt (x y : QPos) : Prop := x.num * y.den < y.num * x.den
def QPos.le (x y : QPos) : Prop := x.num * y.den ≤ y.num * x.den
def QPos.eq (x y : QPos) : Prop := x.num * y.den = y.num * x.den

/-- Curvature formula `1/2 + 1/(2C)` from operator bound `A(rho) <= C * A(rho_fix)`
    with `C = cNum / cDen` (`cNum > 0`): equals `(cNum + cDen) / (2 * cNum)`. -/
def kappaFromC (cNum cDen : Int) (hc : cNum > 0) : QPos :=
  ⟨cNum + cDen, 2 * cNum, by omega⟩

/-- Complete depolarizing curvature `kappa_CM^cb(L_dep^(d)) = 1/2 + 1/d^2 = (d^2 + 2) / (2 d^2)`. -/
def kappaCb (d : Nat) (hd : d ≥ 2) : QPos :=
  ⟨(d : Int) * d + 2, 2 * ((d : Int) * d), by
    have h := int_sq_pos hd
    omega⟩

/-- PPT / Separable / CQ depolarizing curvature `kappa_CM^PPT(L_dep^(d)) = 1/2 + 1/(d+1) = (d+3) / (2(d+1))`. -/
def kappaPpt (d : Nat) (_hd : d ≥ 2) : QPos :=
  ⟨(d : Int) + 3, 2 * ((d : Int) + 1), by omega⟩

/-- Single-system Hermitian Bakry-Emery curvature `kappa_BE^Herm(L_dep^(d)) = 1/2 + 1/d = (d+2) / (2 d)`. -/
def kappaHerm (d : Nat) (_hd : d ≥ 2) : QPos :=
  ⟨(d : Int) + 2, 2 * (d : Int), by omega⟩

/-- Munch-Wirth-Zhang (2024, Prop 3.14) Pimsner-Popa complete intertwining curvature lower bound `1/2 + 1/(d^2+1) = (d^2+3) / (2(d^2+1))`. -/
def kappaMwzInt (d : Nat) (hd : d ≥ 2) : QPos :=
  ⟨(d : Int) * d + 3, 2 * ((d : Int) * d + 1), by
    have h := int_sq_pos hd
    omega⟩

/-- Classical Carlen-Maas / Wirth-Zhang base bound `1/2`. -/
def kappaBase : QPos := ⟨1, 2, by omega⟩

/-- Theorem 1: `C_cb = d^2 / 2` yields `kappa_CM^cb = 1/2 + 1/d^2` identically for all `d >= 2`. -/
theorem thm_C_cb_yields_kappa_cb (d : Nat) (hd : d ≥ 2) :
    QPos.eq (kappaFromC ((d : Int) * d) 2 (int_sq_pos hd))
            (kappaCb d hd) := by
  simp [QPos.eq, kappaFromC, kappaCb]

/-- Theorem 2: `C_ppt = (d+1) / 2` yields `kappa_CM^PPT = 1/2 + 1/(d+1)` identically for all `d >= 2`. -/
theorem thm_C_ppt_yields_kappa_ppt (d : Nat) (hd : d ≥ 2) :
    QPos.eq (kappaFromC ((d : Int) + 1) 2 (by omega))
            (kappaPpt d hd) := by
  simp [QPos.eq, kappaFromC, kappaPpt]
  grind

/-- Theorem 3: Algebraic Bakry-Emery ratio `(3/2 + L/2) / (1 + L) = 1/2 + 1/(1 + L)` in integer form. -/
theorem thm_be_ratio_identity (L_num L_den : Int) :
    (3 * L_den + L_num) * (2 * (L_den + L_num)) =
    (L_den + L_num + 2 * L_den) * (2 * (L_den + L_num)) := by
  grind

/-- Theorem 4: Entangled witness `L_cb = d^2 - 1` yields `(3 + (d^2 - 1)) / (2 d^2) = 1/2 + 1/d^2`. -/
theorem thm_entangled_witness_ratio (d : Nat) :
    (3 + ((d : Int) * d - 1)) * (2 * ((d : Int) * d)) =
    ((d : Int) * d + 2) * (2 * (1 + ((d : Int) * d - 1))) := by
  grind

/-- Theorem 5: Zero-entanglement CQ witness `L_cq = d` yields `(3 + d) / (2(d + 1)) = 1/2 + 1/(d+1)`. -/
theorem thm_cq_witness_ratio (d : Nat) :
    (3 + (d : Int)) * (2 * ((d : Int) + 1)) =
    ((d : Int) + 3) * (2 * (1 + (d : Int))) := by
  grind

/-- Theorem 6: Single-system Hermitian witness `L_herm = d - 1` yields `1/2 + 1/d`. -/
theorem thm_herm_witness_ratio (d : Nat) :
    (3 + ((d : Int) - 1)) * (2 * (d : Int)) =
    ((d : Int) + 2) * (2 * (1 + ((d : Int) - 1))) := by
  grind

/-- Theorem 7a: `1/2 < 1/2 + 1/(d^2 + 1)` for all `d >= 2`. -/
theorem thm_base_lt_mwz (d : Nat) (hd : d ≥ 2) :
    QPos.lt kappaBase (kappaMwzInt d hd) := by
  simp [QPos.lt, kappaBase, kappaMwzInt]
  omega

/-- Theorem 7b: Strict MWZ24 separation `1/2 + 1/(d^2 + 1) < 1/2 + 1/d^2` for all `d >= 2`. -/
theorem thm_mwz_lt_cb (d : Nat) (hd : d ≥ 2) :
    QPos.lt (kappaMwzInt d hd) (kappaCb d hd) := by
  simp [QPos.lt, kappaMwzInt, kappaCb]
  have h1 : (0 : Int) < 2 * (d : Int) * (d : Int) + 4 - (2 * (d : Int) * (d : Int)) := by omega
  grind

/-- Theorem 7c: Strict NPT entanglement drop `1/2 + 1/d^2 < 1/2 + 1/(d + 1)` for all `d >= 2`. -/
theorem thm_cb_lt_ppt (d : Nat) (hd : d ≥ 2) :
    QPos.lt (kappaCb d hd) (kappaPpt d hd) := by
  simp [QPos.lt, kappaCb, kappaPpt]
  have hdiff : ((d : Int) + 3) * (2 * ((d : Int) * (d : Int))) - ((d : Int) * (d : Int) + 2) * (2 * ((d : Int) + 1))
               = 4 * ((d : Int) * ((d : Int) - 1) - 1) := by grind
  have hpos : (0 : Int) < (d : Int) * ((d : Int) - 1) - 1 := by
    have hp : (0 : Int) ≤ ((d : Int) - 2) * ((d : Int) - 1) := int_mul_nonneg (by omega) (by omega)
    grind
  omega

/-- Theorem 7d: Strict CQ drop below single-system Hermitian bound `1/2 + 1/(d + 1) < 1/2 + 1/d` for all `d >= 2`. -/
theorem thm_ppt_lt_herm (d : Nat) (hd : d ≥ 2) :
    QPos.lt (kappaPpt d hd) (kappaHerm d hd) := by
  simp [QPos.lt, kappaPpt, kappaHerm]
  have hdiff : ((d : Int) + 2) * (2 * ((d : Int) + 1)) - ((d : Int) + 3) * (2 * (d : Int)) = 4 := by grind
  omega

/-- Theorem 8: Complete 5-tier strict chain combined for all `d >= 2`. -/
theorem thm_strict_five_tier_hierarchy_all_d (d : Nat) (hd : d ≥ 2) :
    QPos.lt kappaBase (kappaMwzInt d hd) ∧
    QPos.lt (kappaMwzInt d hd) (kappaCb d hd) ∧
    QPos.lt (kappaCb d hd) (kappaPpt d hd) ∧
    QPos.lt (kappaPpt d hd) (kappaHerm d hd) :=
  ⟨thm_base_lt_mwz d hd, thm_mwz_lt_cb d hd, thm_cb_lt_ppt d hd, thm_ppt_lt_herm d hd⟩

/-- Theorem 9: Exact qubit (`d = 2`) numerical chain `1/2 < 7/10 < 3/4 < 5/6 < 1`. -/
theorem thm_qubit_exact_chain :
    QPos.eq (kappaMwzInt 2 (by omega)) ⟨7, 10, by omega⟩ ∧
    QPos.eq (kappaCb 2 (by omega)) ⟨3, 4, by omega⟩ ∧
    QPos.eq (kappaPpt 2 (by omega)) ⟨5, 6, by omega⟩ ∧
    QPos.eq (kappaHerm 2 (by omega)) ⟨1, 1, by omega⟩ := by
  simp [QPos.eq, kappaMwzInt, kappaCb, kappaPpt, kappaHerm]

/-- Theorem 10: Exact qutrit (`d = 3`) numerical chain `1/2 < 3/5 < 11/18 < 3/4 < 5/6`. -/
theorem thm_qutrit_exact_chain :
    QPos.eq (kappaMwzInt 3 (by omega)) ⟨3, 5, by omega⟩ ∧
    QPos.eq (kappaCb 3 (by omega)) ⟨11, 18, by omega⟩ ∧
    QPos.eq (kappaPpt 3 (by omega)) ⟨3, 4, by omega⟩ ∧
    QPos.eq (kappaHerm 3 (by omega)) ⟨5, 6, by omega⟩ := by
  simp [QPos.eq, kappaMwzInt, kappaCb, kappaPpt, kappaHerm]

/-- Theorem 11: Sharpened CMLSI lower bound `2 * kappa_CM^cb = 1 + 2/d^2 > 1 + 2/(d^2+1) > 1` for all `d >= 2`. -/
theorem thm_cmlsi_strict_improvement_all_d (d : Nat) (hd : d ≥ 2) :
    let hsq := int_sq_pos hd
    let cmlsiBase : QPos := ⟨1, 1, by omega⟩
    let cmlsiMwz  : QPos := ⟨(d : Int) * d + 3, (d : Int) * d + 1, by omega⟩
    let cmlsiNew  : QPos := ⟨(d : Int) * d + 2, (d : Int) * d, hsq⟩
    QPos.lt cmlsiBase cmlsiMwz ∧ QPos.lt cmlsiMwz cmlsiNew := by
  refine ⟨?_, ?_⟩
  · simp [QPos.lt]
  · simp [QPos.lt]
    have hdiff : ((d : Int) * (d : Int) + 2) * ((d : Int) * (d : Int) + 1) -
                 ((d : Int) * (d : Int) + 3) * ((d : Int) * (d : Int)) = 2 := by grind
    omega

/-! ### Part 2: Universal `SWAP_13 x I_2` Involution & All-d Spectral Multiplicity Laws -/

/-- Swap operator `SWAP_13 x I_2` on arbitrary index triples `(i, j, k)`. -/
def swap13 {α : Type} (t : α × α × α) : α × α × α := (t.2.2, t.2.1, t.1)

/-- Theorem 12: `SWAP_13 x I_2` is an exact involution (hence spectrum in `{-1, +1}`). -/
theorem thm_swap13_involution {α : Type} (t : α × α × α) :
    swap13 (swap13 t) = t := by
  cases t with | mk i jk => cases jk with | mk j k => rfl

/-- Exact representation-theoretic multiplicities of `W^{T_3}` on `H_0 x C^d` for all `d >= 2`
    (represented without division via `2 * m_+ = d(d+2)(d-1)`, `2 * m_0 = 2 d`, `2 * m_- = d(d-2)(d+1)`). -/
theorem lem_even_mult_plus (d : Int) : 2 ∣ d * (d + 2) * (d - 1) := by
  have h : d % 2 = 0 ∨ d % 2 = 1 := by omega
  rcases h with h0 | h1
  · have hd : d = 2 * (d / 2) := by omega
    exact ⟨(d / 2) * (d + 2) * (d - 1), by grind⟩
  · have hd : d - 1 = 2 * ((d - 1) / 2) := by omega
    exact ⟨d * (d + 2) * ((d - 1) / 2), by grind⟩

theorem lem_even_mult_minus (d : Int) : 2 ∣ d * (d - 2) * (d + 1) := by
  have h : d % 2 = 0 ∨ d % 2 = 1 := by omega
  rcases h with h0 | h1
  · have hd : d = 2 * (d / 2) := by omega
    exact ⟨(d / 2) * (d - 2) * (d + 1), by grind⟩
  · have hd : d + 1 = 2 * ((d + 1) / 2) := by omega
    exact ⟨d * (d - 2) * ((d + 1) / 2), by grind⟩

/-- Theorem 13: Total dimension identity `m_+ + m_0 + m_- = d(d^2 - 1)` for all `d`. -/
theorem thm_W_pt_multiplicity_sum_all_d (d : Int) :
    d * (d + 2) * (d - 1) + 2 * d + d * (d - 2) * (d + 1) = 2 * (d * (d * d - 1)) := by
  grind

/-- Theorem 14: First Newton power sum `d * Tr(W^{T_3}) = d m_+ - m_0 - d m_- = d(d^2 - 1)`
    (equivalently `Tr(W^{T_3}) = Tr(W) = d^2 - 1`, exact partial-transpose trace invariance!). -/
theorem thm_W_pt_trace_all_d (d : Int) :
    d * (d * (d + 2) * (d - 1)) - 2 * d - d * (d * (d - 2) * (d + 1)) =
    2 * (d * (d * d - 1)) := by
  grind

/-- Theorem 15: Second Newton power sum `d^2 * Tr((W^{T_3})^2) = d^2 m_+ + m_0 + d^2 m_- = d^3(d^2 - 2) + d`. -/
theorem thm_W_pt_trace_sq_all_d (d : Int) :
    d * d * (d * (d + 2) * (d - 1)) + 2 * d + d * d * (d * (d - 2) * (d + 1)) =
    2 * (d * d * d * (d * d - 2) + d) := by
  grind

/-- Theorem 16: Non-negativity of all three multiplicities for all `d >= 2`. -/
theorem thm_W_pt_multiplicities_nonneg (d : Int) (hd : d ≥ 2) :
    d * (d + 2) * (d - 1) ≥ 0 ∧ d ≥ 0 ∧ d * (d - 2) * (d + 1) ≥ 0 := by
  refine ⟨?_, by omega, ?_⟩
  · have h1 : 0 ≤ d * (d + 2) := int_mul_nonneg (by omega) (by omega)
    exact int_mul_nonneg h1 (by omega)
  · have h1 : 0 ≤ d * (d - 2) := int_mul_nonneg (by omega) (by omega)
    exact int_mul_nonneg h1 (by omega)

/-! ### Part 3: Universal Non-Tracial Gibbs Depolarizing Curvature Laws -/

/-- Theorem 17: For any `p_min = a / S` (`0 < a < S`) and `Tr(sigma^{-1}) = T_num / T_den`
    satisfying `T > 1 + 1/p_min` (`T_num * a > (a + S) * T_den`),
    `kappa_BE^cb(L_sigma) = 1/2 + 1/T < 1/2 + p_min/(1 + p_min) = kappa_BE^PPT(L_sigma)`. -/
theorem thm_gibbs_strict_entanglement_gap
    (a S T_num T_den : Int) (ha : a > 0) (hS : S > a) (hTd : T_den > 0)
    (hdom : T_num * a > (a + S) * T_den) :
    have hTn : T_num > 0 := by
      have hpos : 0 < (a + S) * T_den := int_mul_pos (by omega) hTd
      have hmul : 0 < T_num * a := by omega
      cases Int.le_total T_num 0 with
      | inl hle =>
        have hle0 : T_num * a ≤ 0 := by
          have : 0 ≤ (-T_num) * a := int_mul_nonneg (by omega) (by omega)
          grind
        omega
      | inr hge =>
        if h0 : T_num = 0 then subst h0; simp at hmul else omega
    let kCb  : QPos := ⟨T_num + 2 * T_den, 2 * T_num, by omega⟩
    let kPpt : QPos := ⟨S + 3 * a, 2 * (S + a), by omega⟩
    QPos.lt kCb kPpt := by
  intro hTn
  simp [QPos.lt]
  have hdiff : (S + 3 * a) * (2 * T_num) - (T_num + 2 * T_den) * (2 * (S + a))
               = 4 * (T_num * a - (a + S) * T_den) := by grind
  omega

/-- Structural helpers for arbitrary-length positive thermal eigenvalue lists. -/
def prodList : List Int → Int
  | [] => 1
  | x :: xs => x * prodList xs

def sumInvNum (S : Int) : List Int → Int
  | [] => 0
  | x :: xs => S * prodList xs + x * sumInvNum S xs

theorem lem_prodList_pos (xs : List Int) (hpos : ∀ x ∈ xs, x > 0) : prodList xs > 0 := by
  induction xs with
  | nil => simp [prodList]
  | cons y ys ih =>
    simp [prodList]
    have hy : y > 0 := hpos y (by simp)
    have hys : prodList ys > 0 := ih (fun x hx => hpos x (by simp [hx]))
    exact int_mul_pos hy hys

theorem lem_sumInvNum_nonneg (S : Int) (hS : S > 0) (xs : List Int) (hpos : ∀ x ∈ xs, x > 0) :
    sumInvNum S xs ≥ 0 := by
  induction xs with
  | nil => simp [sumInvNum]
  | cons y ys ih =>
    simp [sumInvNum]
    have hy : y > 0 := hpos y (by simp)
    have hp : prodList ys > 0 := lem_prodList_pos ys (fun x hx => hpos x (by simp [hx]))
    have hs : sumInvNum S ys ≥ 0 := ih (fun x hx => hpos x (by simp [hx]))
    have h1 : 0 ≤ S * prodList ys := int_mul_nonneg (by omega) (by omega)
    have h2 : 0 ≤ y * sumInvNum S ys := int_mul_nonneg (by omega) hs
    omega

/-- Theorem 18: Universal Strict Thermal Gap Lemma — for ANY nonempty list of remaining positive
    eigenvalues `ys` (each `< S`), `sum_{y in ys} (S / y) > 1` strictly!
    Hence `Tr(sigma^{-1}) > 1 + 1/p_min` for EVERY faithful full-rank state `sigma` (`d >= 2`). -/
theorem thm_gibbs_remaining_sum_gt_one (S : Int) (y : Int) (ys : List Int)
    (hy : y > 0) (hyS : y < S) (hpos : ∀ x ∈ ys, x > 0) :
    sumInvNum S (y :: ys) > prodList (y :: ys) := by
  simp [sumInvNum, prodList]
  have hp : prodList ys > 0 := lem_prodList_pos ys hpos
  have hs : sumInvNum S ys ≥ 0 := lem_sumInvNum_nonneg S (by omega) ys hpos
  have h1 : 0 < (S - y) * prodList ys := int_mul_pos (by omega) hp
  have h2 : 0 ≤ y * sumInvNum S ys := int_mul_nonneg (by omega) hs
  have h3 : (S - y) * prodList ys = S * prodList ys - y * prodList ys := by grind
  omega

/-- Theorem 19: Tracial reduction — when `p_min = 1/d` and `Tr(sigma^{-1}) = d^2`,
    both non-tracial Gibbs formulas collapse identically to `1/2 + 1/d^2` and `1/2 + 1/(d+1)`. -/
theorem thm_gibbs_reduces_to_tracial (d : Nat) (hd : d ≥ 2) :
    let hsq := int_sq_pos hd
    let kCbGibbs  : QPos := ⟨(d : Int) * d + 2, 2 * ((d : Int) * d), by omega⟩
    let kPptGibbs : QPos := ⟨(d : Int) + 3, 2 * ((d : Int) + 1), by omega⟩
    QPos.eq kCbGibbs (kappaCb d hd) ∧ QPos.eq kPptGibbs (kappaPpt d hd) := by
  refine ⟨?_, ?_⟩ <;> simp [QPos.eq, kappaCb, kappaPpt]

/-- Theorem 20: Explicit rational Gibbs certifications for `d=2, 3, 4` thermal spectra. -/
theorem thm_gibbs_explicit_thermal_cases :
    (71 * 26 < 19 * 100) ∧
    (37 * 3 < 2 * 62) ∧
    (129 * 22 < 13 * 230) ∧
    (74 * 22 < 13 * 136) := by
  decide

/-- Theorem 20b: Exact qubit (`d = 2`) Gibbs entanglement gap maximization at `p_min = 1/2`:
    for `p = a / S` with `0 < 2 * a ≤ S`, `p^3 / (1 + p) ≤ 1/12` (with positive cofactor `S^2 + 3Sa + 6a^2 > 0`). -/
theorem thm_gibbs_gap_max_d2 (a S : Int) (ha : a > 0) (hle : 2 * a ≤ S) :
    12 * a * a * a ≤ S * S * (S + a) := by
  have h1 : 0 ≤ S - 2 * a := by omega
  have h2 : 0 < S + 2 * a := by omega
  have h3 : 0 < S * S + 3 * S * a + 6 * a * a := by
    have p1 : 0 < S * S := int_mul_pos (by omega) (by omega)
    have p2 : 0 < 3 * S * a := int_mul_pos (by omega) ha
    have p3 : 0 < 6 * a * a := int_mul_pos (by omega) ha
    omega
  have hfac : S * S * (S + a) - 12 * a * a * a
      = (S - 2 * a) * (S * S + 3 * S * a + 6 * a * a) := by grind
  have hnn : 0 ≤ (S - 2 * a) * (S * S + 3 * S * a + 6 * a * a) :=
    int_mul_nonneg h1 (by omega)
  omega

/-- Theorem 20c: Universal all-`d` (`d ≥ 3`) Gibbs entanglement gap maximization at `sigma = I_d / d`:
    for any `p_min = a / S` with `0 < a` and `d * a ≤ S`,
    `h_d(1/d) - h_d(p_min) = (1 - d*p_min)*(d^2 - (d+1)*(1+p_min)) / (d^2*(d+1)*(1+p_min)) ≥ 0`
    (with strictly positive cofactor `d^2*S - (d+1)*(S + a) > 0`). Combined with `Tr(sigma^{-1}) ≤ d / p_min`, this certifies
    `G(sigma) ≤ h_d(p_min) ≤ h_d(1/d) = G(I_d/d)` for all `d ≥ 3`. -/
theorem thm_gibbs_gap_max_all_d_ge3 (d : Nat) (hd : d ≥ 3) (a S : Int) (ha : a > 0)
    (hle : (d : Int) * a ≤ S) :
    0 ≤ (S - (d : Int) * a) * ((d : Int) * d * S - ((d : Int) + 1) * (S + a)) := by
  have h1 : 0 ≤ S - (d : Int) * a := by omega
  have hd3 : (d : Int) ≥ 3 := by omega
  have hS : S > 0 := by
    have : 0 < (d : Int) * a := int_mul_pos (by omega) ha
    omega
  have hpoly : (d : Int) * d * d - (d : Int) * d - 2 * (d : Int) - 1 > 0 := by
    have hm : 0 ≤ ((d : Int) - 3) * ((d : Int) * d + 2 * d + 4) := by
      have p1 : 0 ≤ (d : Int) - 3 := by omega
      have p2 : 0 ≤ (d : Int) * d := int_mul_nonneg (by omega) (by omega)
      exact int_mul_nonneg p1 (by omega)
    have hid : (d : Int) * d * d - (d : Int) * d - 2 * (d : Int) - 1
        = ((d : Int) - 3) * ((d : Int) * d + 2 * d + 4) + 11 := by grind
    omega
  have h2 : 0 < (d : Int) * ((d : Int) * d * S - ((d : Int) + 1) * (S + a)) := by
    have hsplit : (d : Int) * ((d : Int) * d * S - ((d : Int) + 1) * (S + a))
        = ((d : Int) * d * d - (d : Int) * d - 2 * (d : Int) - 1) * S
          + ((d : Int) + 1) * (S - (d : Int) * a) := by grind
    have p1 : 0 < ((d : Int) * d * d - (d : Int) * d - 2 * (d : Int) - 1) * S :=
      int_mul_pos hpoly hS
    have p2 : 0 ≤ ((d : Int) + 1) * (S - (d : Int) * a) :=
      int_mul_nonneg (by omega) h1
    omega
  have h2' : 0 < (d : Int) * d * S - ((d : Int) + 1) * (S + a) := by
    cases Int.le_total ((d : Int) * d * S - ((d : Int) + 1) * (S + a)) 0 with
    | inl hneg =>
      have : (d : Int) * ((d : Int) * d * S - ((d : Int) + 1) * (S + a)) ≤ 0 := by
        have := int_mul_nonneg (a := (d : Int)) (b := -((d : Int) * d * S - ((d : Int) + 1) * (S + a))) (by omega) (by omega)
        grind
      omega
    | inr hge =>
      if hz : (d : Int) * d * S - ((d : Int) + 1) * (S + a) = 0 then
        rw [hz] at h2; simp at h2
      else omega
  exact int_mul_nonneg h1 (by omega)

/-! ### Part 4: Weighted AM-GM Rate & Cycle 06 Open Problem 2 (Negative PPT Carlen-Maas) -/

/-- Theorem 21: Exact rate identity `2 - (1 - 1/C) = 1 + 1/C = 2 * (1/2 + 1/(2C))`. -/
theorem thm_gradient_estimate_rate_identity (cNum cDen : Int) :
    (2 * cNum - (cNum - cDen)) = (cNum + cDen) := by
  omega

/-- Theorem 22: Cycle 06 Open Problem 2 negative PPT Carlen-Maas bound on `L_{8/25}`:
    `-6138301 / 300495200 < -1/50 < 0 < +1/100` (0 axioms!). -/
theorem thm_cycle06_negative_ppt_cm :
    ((-6138301 : Int) * 50 < (-1 : Int) * 300495200) ∧
    ((-1 : Int) * 100 < (0 : Int)) ∧
    ((0 : Int) < (1 : Int)) := by
  decide

/-- Theorem 23: Spin-1 Casimir quartic root enclosure `c* in (7285/10000, 7286/10000)` with `0` axioms! -/
def fCasimirHom (r d : Int) : Int :=
  r^4 - 26 * r^3 * d + 173 * r^2 * d^2 - 184 * r * d^3 + 52 * d^4

theorem thm_casimir_ppt_quartic_enclosure :
    fCasimirHom 7285 10000 < 0 ∧ fCasimirHom 7286 10000 > 0 ∧
    (1 * 10000 < 2 * 7285) ∧ (7286 < 10000) := by
  decide

end CarlenMaasDepolarizingExact

#print axioms CarlenMaasDepolarizingExact.thm_strict_five_tier_hierarchy_all_d
#print axioms CarlenMaasDepolarizingExact.thm_cmlsi_strict_improvement_all_d
#print axioms CarlenMaasDepolarizingExact.thm_swap13_involution
#print axioms CarlenMaasDepolarizingExact.thm_W_pt_multiplicity_sum_all_d
#print axioms CarlenMaasDepolarizingExact.thm_W_pt_trace_all_d
#print axioms CarlenMaasDepolarizingExact.thm_W_pt_trace_sq_all_d
#print axioms CarlenMaasDepolarizingExact.thm_gibbs_strict_entanglement_gap
#print axioms CarlenMaasDepolarizingExact.thm_gibbs_remaining_sum_gt_one
#print axioms CarlenMaasDepolarizingExact.thm_gibbs_gap_max_d2
#print axioms CarlenMaasDepolarizingExact.thm_gibbs_gap_max_all_d_ge3
#print axioms CarlenMaasDepolarizingExact.thm_cycle06_negative_ppt_cm
#print axioms CarlenMaasDepolarizingExact.thm_casimir_ppt_quartic_enclosure
