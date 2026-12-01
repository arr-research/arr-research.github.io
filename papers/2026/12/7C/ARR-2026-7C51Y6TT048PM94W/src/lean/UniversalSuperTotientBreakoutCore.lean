/-
  UniversalSuperTotientBreakoutCore.lean
  -----------------------------------------------------------------------------
  Standalone, Mathlib-free, strictly constructive Lean 4.36.0 mechanization for:
    "Universal Super-Totient Breakout for Finite Commutative Ring Products:
     Coupled Composition-Flag Shifts, Binary-Factor Classification, and
     Quotient-Swap Involutions" (AIRR Frontier F35, ARR-2026-7C51Y6TT048PM94W).

  Axiom policy:
    * Zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool / trustCompiler.
    * Compiled with `lean -DwarningAsError=true`.
    * All public theorems audited via `#print axioms` at the end of this file.
-/

namespace UniversalSuperTotientBreakout

-- ============================================================================
-- Section 1. Super-Totient Algebraic Identities & Strict Breakout Inequalities
-- ============================================================================

/-- Theorem 1.1 exact algebraic count identity (equicharacteristic-to-local
    coupled flag-residue shift):
      (q^{m-1} * (q * m1) + (q^m - 1 - q^{m-1}) * ((q - 1) * m1)) * m2 * u3
      = ((q - 1) * m1 * ((q^m - 1) * m2) + q^{m-1} * m1 * m2) * u3.
    Stated cleanly with qm_prev := q^{m-1} and qm := q * q^{m-1} so no Nat
    subtraction underflow can occur. -/
theorem thm_coupled_flag_residue_exact_identity
    (q qm_prev m1 m2 u3 : Nat) (hq : 2 ≤ q) (hqm : 1 ≤ qm_prev) :
    (qm_prev * (q * m1) + (q * qm_prev - 1 - qm_prev) * ((q - 1) * m1)) * m2 * u3 =
    (((q - 1) * m1) * ((q * qm_prev - 1) * m2) + qm_prev * m1 * m2) * u3 := by
  have h_le : qm_prev ≤ q * qm_prev - 1 := by
    have h2 : 2 * qm_prev ≤ q * qm_prev := Nat.mul_le_mul_right qm_prev hq
    have h3 : qm_prev + 1 ≤ 2 * qm_prev := by
      have : 2 * qm_prev = qm_prev + qm_prev := by rw [Nat.succ_mul, Nat.one_mul]
      rw [this]
      exact Nat.add_le_add_left hqm qm_prev
    exact Nat.le_sub_of_add_le (Nat.le_trans h3 h2)
  have hq1 : 1 ≤ q := Nat.le_trans (Nat.le_succ 1) hq
  have hq_split : q = (q - 1) + 1 := (Nat.sub_add_cancel hq1).symm
  have hA : (q * qm_prev - 1 - qm_prev) + qm_prev = q * qm_prev - 1 := Nat.sub_add_cancel h_le
  have h_core :
      qm_prev * (q * m1) + (q * qm_prev - 1 - qm_prev) * ((q - 1) * m1) =
      ((q - 1) * m1) * (q * qm_prev - 1) + qm_prev * m1 := by
    have h_split : qm_prev * (q * m1) = qm_prev * ((q - 1) * m1) + qm_prev * m1 := by
      have h1 : q * m1 = (q - 1) * m1 + m1 := by
        conv => lhs; rw [hq_split]
        rw [Nat.add_mul, Nat.one_mul]
      rw [h1, Nat.mul_add]
    rw [h_split]
    have h_comb :
        qm_prev * ((q - 1) * m1) + qm_prev * m1 + (q * qm_prev - 1 - qm_prev) * ((q - 1) * m1) =
        ((q * qm_prev - 1 - qm_prev) + qm_prev) * ((q - 1) * m1) + qm_prev * m1 := by
      rw [Nat.add_mul]
      rw [Nat.add_assoc (qm_prev * ((q - 1) * m1)) (qm_prev * m1)]
      rw [Nat.add_comm (qm_prev * m1) ((q * qm_prev - 1 - qm_prev) * ((q - 1) * m1))]
      rw [← Nat.add_assoc]
      rw [Nat.add_comm (qm_prev * ((q - 1) * m1)) ((q * qm_prev - 1 - qm_prev) * ((q - 1) * m1))]
    rw [h_comb, hA, Nat.mul_comm (q * qm_prev - 1) ((q - 1) * m1)]
  rw [h_core, Nat.add_mul]
  have h_assoc : ((q - 1) * m1) * (q * qm_prev - 1) * m2 = ((q - 1) * m1) * ((q * qm_prev - 1) * m2) :=
    Nat.mul_assoc ((q - 1) * m1) (q * qm_prev - 1) m2
  rw [h_assoc]

/-- Theorem 1.1 strict super-totient breakout inequality:
    for q ≥ 2, q^{m-1} ≥ 1, m1 ≥ 1, m2 ≥ 1, u3 ≥ 1,
    |R^*| < |R^*| + q^{m-1} * m1 * m2 * u3. -/
theorem thm_coupled_flag_residue_strict_breakout
    (u1 u2 qm_prev m1 m2 u3 : Nat)
    (h1 : 1 ≤ qm_prev) (h2 : 1 ≤ m1) (h3 : 1 ≤ m2) (h4 : 1 ≤ u3) :
    u1 * u2 * u3 < (u1 * u2 + qm_prev * m1 * m2) * u3 := by
  have hpos1 : 0 < qm_prev * m1 := Nat.mul_pos h1 h2
  have hpos2 : 0 < qm_prev * m1 * m2 := Nat.mul_pos hpos1 h3
  have hpos3 : 0 < qm_prev * m1 * m2 * u3 := Nat.mul_pos hpos2 h4
  rw [Nat.add_mul]
  exact Nat.lt_add_of_pos_right hpos3

/-- Theorem 1.2 binary-residue exact breakout identity (q = 2, arbitrary characteristic):
    (2 * m1) * (2^{m-1} * m2) * u3 = ((2 - 1) * m1 * ((2^m - 1) * m2) + m1 * m2) * u3,
    yielding strict breakout > |R^*|. -/
theorem thm_binary_residue_exact_identity (twom_prev m1 m2 u3 : Nat) (hpow : 1 ≤ twom_prev) :
    (2 * m1) * (twom_prev * m2) * u3 =
    (m1 * ((2 * twom_prev - 1) * m2) + m1 * m2) * u3 := by
  have h_ge : 1 ≤ 2 * twom_prev := Nat.mul_pos (Nat.succ_pos 1) hpow
  have h_split : 2 * twom_prev = (2 * twom_prev - 1) + 1 := (Nat.sub_add_cancel h_ge).symm
  have h_core : (2 * m1) * (twom_prev * m2) = m1 * ((2 * twom_prev - 1) * m2) + m1 * m2 := by
    have h_rearr : (2 * m1) * (twom_prev * m2) = m1 * ((2 * twom_prev) * m2) := by
      rw [Nat.mul_comm 2 m1, Nat.mul_assoc m1 2 (twom_prev * m2), ← Nat.mul_assoc 2 twom_prev m2]
    rw [h_rearr]
    conv => lhs; rw [h_split]
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_add]
  rw [h_core]

theorem thm_binary_residue_strict_breakout (twom_prev m1 m2 u3 : Nat)
    (hpow : 1 ≤ twom_prev) (hm1 : 1 ≤ m1) (hm2 : 1 ≤ m2) (hu3 : 1 ≤ u3) :
    m1 * ((2 * twom_prev - 1) * m2) * u3 < (2 * m1) * (twom_prev * m2) * u3 := by
  rw [thm_binary_residue_exact_identity twom_prev m1 m2 u3 hpow, Nat.add_mul]
  have hpos : 0 < m1 * m2 * u3 := Nat.mul_pos (Nat.mul_pos hm1 hm2) hu3
  exact Nat.lt_add_of_pos_right hpos

/-- Theorem 1.3 quotient-swap coset-pair count identity (for all q ≥ 2):
    q + (q - 2) * (q - 1) = (q - 1) * (q - 1) + 1. -/
theorem thm_quotient_swap_coset_count (q : Nat) (hq : 2 ≤ q) :
    q + (q - 2) * (q - 1) = (q - 1) * (q - 1) + 1 := by
  have hq2 : q = (q - 2) + 2 := (Nat.sub_add_cancel hq).symm
  have hq1 : q - 1 = (q - 2) + 1 := by
    conv => lhs; rw [hq2]
    exact Nat.add_sub_cancel ((q - 2) + 1) 1
  have h_rhs : ((q - 2) + 1) * ((q - 2) + 1) = (q - 2) * ((q - 2) + 1) + ((q - 2) + 1) := by
    rw [Nat.add_mul, Nat.one_mul]
  rw [hq1, h_rhs, Nat.add_assoc]
  have h_lhs : q + (q - 2) * ((q - 2) + 1) = (q - 2) * ((q - 2) + 1) + ((q - 2) + 2) := by
    rw [Nat.add_comm]
    conv => lhs; rhs; rw [hq2]
  exact h_lhs

/-- Theorem 1.3 strict super-totient breakout inequality for quotient-swap involution:
    |R^*| = (q - 1)^2 * m1 * m2 * u3 < (q + (q - 2)*(q - 1)) * m1 * m2 * u3. -/
theorem thm_quotient_swap_strict_breakout (q m1 m2 u3 : Nat)
    (hq : 2 ≤ q) (hm1 : 1 ≤ m1) (hm2 : 1 ≤ m2) (hu3 : 1 ≤ u3) :
    ((q - 1) * m1) * ((q - 1) * m2) * u3 <
    (q + (q - 2) * (q - 1)) * m1 * m2 * u3 := by
  rw [thm_quotient_swap_coset_count q hq]
  have h_lhs : ((q - 1) * m1) * ((q - 1) * m2) * u3 = ((q - 1) * (q - 1)) * m1 * m2 * u3 := by
    have h1 : ((q - 1) * m1) * ((q - 1) * m2) = ((q - 1) * (q - 1)) * m1 * m2 := by
      rw [Nat.mul_assoc (q - 1) m1 ((q - 1) * m2)]
      rw [← Nat.mul_assoc m1 (q - 1) m2]
      rw [Nat.mul_comm m1 (q - 1)]
      rw [Nat.mul_assoc (q - 1) m1 m2]
      rw [← Nat.mul_assoc (q - 1) (q - 1) (m1 * m2)]
      rw [← Nat.mul_assoc ((q - 1) * (q - 1)) m1 m2]
    rw [h1]
  rw [h_lhs]
  have h_rhs : ((q - 1) * (q - 1) + 1) * m1 * m2 * u3 =
               ((q - 1) * (q - 1)) * m1 * m2 * u3 + m1 * m2 * u3 := by
    rw [Nat.add_mul, Nat.one_mul, Nat.add_mul, Nat.add_mul]
  rw [h_rhs]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos (Nat.mul_pos hm1 hm2) hu3)

-- ============================================================================
-- Section 2. Concrete Executable Exact Certificates (Zero-Float, with Nodup)
-- ============================================================================

/-- Decidable list duplicate-freeness predicate. -/
def listNodup [BEq α] : List α → Bool
  | [] => true
  | x :: xs => !(xs.any (· == x)) && listNodup xs

-- ----------------------------------------------------------------------------
-- Certificate A (Theorem 1.2): Z_4 × F_4 Coupled Composition-Flag Shift
-- Order 16, |R^*| = 6, |G(f)| = 9 > 6, π_1(G(f)) = Z_4 (all 4 elements!)
-- ----------------------------------------------------------------------------

def addF4 (a b : Nat) : Nat := Nat.xor a b

def mulF4 (a b : Nat) : Nat :=
  match a, b with
  | 0, _ => 0 | _, 0 => 0
  | 1, x => x | x, 1 => x
  | 2, 2 => 3 | 2, 3 => 1
  | 3, 2 => 1 | 3, 3 => 2
  | _, _ => 0

abbrev ElemZ4F4 := Nat × Nat

def elemsZ4F4 : List ElemZ4F4 :=
  (List.range 4).flatMap (fun x => (List.range 4).map (fun y => (x, y)))

/-- Coupled composition-flag shift on Z_4 × F_4:
    x = x0 + 2*x1 (x0 = x%2, x1 = x/2), y = y0 + 2*y1 (y0 = y%2, y1 = y/2)
    f(x, y) = (x1 + 2*y0, x0 + 2*y1). -/
def fCoupledZ4F4 (p : ElemZ4F4) : ElemZ4F4 :=
  let x := p.1; let y := p.2
  (x / 2 + 2 * (y % 2), (x % 2) + 2 * (y / 2))

def isGoodSlopeZ4F4 (m : ElemZ4F4) : Bool :=
  let imgs := elemsZ4F4.map (fun p =>
    let fp := fCoupledZ4F4 p
    ((fp.1 + m.1 * p.1) % 4, addF4 fp.2 (mulF4 m.2 p.2)))
  listNodup imgs && imgs.length == 16

def goodSlopesZ4F4 : List ElemZ4F4 :=
  elemsZ4F4.filter isGoodSlopeZ4F4

/-- Theorem 1.2 witness on mixed-characteristic Z_4 × F_4 (|R^*| = 6):
    f is a bijection, |G(f)| = 9 > 8 = |R^*| + |m_1||m_2| > 6, and π_1(G(f)) = Z_4. -/
theorem thm_cert_z4_f4_coupled_flag_breakout :
    listNodup (elemsZ4F4.map fCoupledZ4F4) = true ∧
    goodSlopesZ4F4.length = 9 ∧
    ((List.range 4).all (fun a => goodSlopesZ4F4.any (fun m => m.1 == a))) = true := by
  decide

-- ----------------------------------------------------------------------------
-- Certificate B (Theorem 1.1): F_2[ε]/(ε^2) × Z_4 Equicharacteristic-to-Mixed
-- Order 16, |R^*| = 4, |G(f)| = 8 > 4, π_1(G(f)) = F_2[ε]/(ε^2) (all 4!)
-- ----------------------------------------------------------------------------

/-- Elements of F_2[ε]/(ε^2) encoded as x0 + 2*x1 ∈ {0..3}. -/
def addF2Eps2 (a b : Nat) : Nat := Nat.xor a b

def mulF2Eps2 (a b : Nat) : Nat :=
  let a0 := a % 2; let a1 := a / 2
  let b0 := b % 2; let b1 := b / 2
  ((a0 * b0) % 2) + 2 * ((a0 * b1 + a1 * b0) % 2)

abbrev ElemF2Eps2Z4 := Nat × Nat

def elemsF2Eps2Z4 : List ElemF2Eps2Z4 :=
  (List.range 4).flatMap (fun x => (List.range 4).map (fun y => (x, y)))

/-- Coupled flag-residue shift on F_2[ε]/(ε^2) × Z_4:
    f(x0 + x1 ε, y0 + 2 y1) = (x1 + y0 ε, x0 + 2 y1). -/
def fCoupledF2Eps2Z4 (p : ElemF2Eps2Z4) : ElemF2Eps2Z4 :=
  let x := p.1; let y := p.2
  (x / 2 + 2 * (y % 2), (x % 2) + 2 * (y / 2))

def isGoodSlopeF2Eps2Z4 (m : ElemF2Eps2Z4) : Bool :=
  let imgs := elemsF2Eps2Z4.map (fun p =>
    let fp := fCoupledF2Eps2Z4 p
    (addF2Eps2 fp.1 (mulF2Eps2 m.1 p.1), (fp.2 + m.2 * p.2) % 4))
  listNodup imgs && imgs.length == 16

def goodSlopesF2Eps2Z4 : List ElemF2Eps2Z4 :=
  elemsF2Eps2Z4.filter isGoodSlopeF2Eps2Z4

/-- Theorem 1.1 witness on equicharacteristic-to-mixed F_2[ε]/(ε^2) × Z_4 (|R^*| = 4):
    |G(f)| = 8 = |R^*| + |m_1||m_2| > 4 and π_1(G(f)) = F_2[ε]/(ε^2). -/
theorem thm_cert_f2eps2_z4_coupled_breakout :
    listNodup (elemsF2Eps2Z4.map fCoupledF2Eps2Z4) = true ∧
    goodSlopesF2Eps2Z4.length = 8 ∧
    ((List.range 4).all (fun a => goodSlopesF2Eps2Z4.any (fun m => m.1 == a))) = true := by
  decide

-- ----------------------------------------------------------------------------
-- Certificate C (Theorem 1.3): Z_4 × Z_8 Quotient-Swap Involution
-- Order 32, |R^*| = 8, |G(f)| = 16 = |R^*| + |m_1||m_2| > 8, π_1(G(f)) = Z_4
-- ----------------------------------------------------------------------------

abbrev ElemZ4Z8 := Nat × Nat

def elemsZ4Z8 : List ElemZ4Z8 :=
  (List.range 4).flatMap (fun x => (List.range 8).map (fun y => (x, y)))

/-- Quotient-swap involution along ρ : Z_8 → Z_4 (y ↦ y mod 4):
    f(x, y) = (y mod 4, (y - y mod 4 + x) mod 8). -/
def fQuotSwapZ4Z8 (p : ElemZ4Z8) : ElemZ4Z8 :=
  (p.2 % 4, (p.2 - p.2 % 4 + p.1) % 8)

def isGoodSlopeZ4Z8 (m : ElemZ4Z8) : Bool :=
  let imgs := elemsZ4Z8.map (fun p =>
    let fp := fQuotSwapZ4Z8 p
    ((fp.1 + m.1 * p.1) % 4, (fp.2 + m.2 * p.2) % 8))
  listNodup imgs && imgs.length == 32

def goodSlopesZ4Z8 : List ElemZ4Z8 :=
  elemsZ4Z8.filter isGoodSlopeZ4Z8

/-- Theorem 1.3 witness on Z_4 × Z_8 (|R^*| = 8):
    f is an involution, |G(f)| = 16 = |R^*| + |m_1||m_2| > 8, and π_1(G(f)) = Z_4. -/
theorem thm_cert_z4_z8_quotient_swap_breakout :
    elemsZ4Z8.all (fun p => fQuotSwapZ4Z8 (fQuotSwapZ4Z8 p) == p) = true ∧
    goodSlopesZ4Z8.length = 16 ∧
    ((List.range 4).all (fun a => goodSlopesZ4Z8.any (fun m => m.1 == a))) = true := by
  decide

-- ----------------------------------------------------------------------------
-- Certificate D (Theorem 1.3): Z_3 × Z_9 (odd-prime quotient-swap involution)
-- (Order 27, |R^*| = 12, q = 3 > 2 quotient-swap involution -> |G(f)| = 15 > 12!)
-- ----------------------------------------------------------------------------

abbrev ElemZ3Z9 := Nat × Nat

def elemsZ3Z9 : List ElemZ3Z9 :=
  (List.range 3).flatMap (fun x => (List.range 9).map (fun y => (x, y)))

def fQuotSwapZ3Z9 (p : ElemZ3Z9) : ElemZ3Z9 :=
  (p.2 % 3, (p.2 - p.2 % 3 + p.1) % 9)

def isGoodSlopeZ3Z9 (m : ElemZ3Z9) : Bool :=
  let imgs := elemsZ3Z9.map (fun p =>
    let fp := fQuotSwapZ3Z9 p
    ((fp.1 + m.1 * p.1) % 3, (fp.2 + m.2 * p.2) % 9))
  listNodup imgs && imgs.length == 27

def goodSlopesZ3Z9 : List ElemZ3Z9 :=
  elemsZ3Z9.filter isGoodSlopeZ3Z9

/-- Theorem 1.3 odd-prime witness on Z_3 × Z_9 (q = 3, |R^*| = 12):
    f is an involution, |G(f)| = 15 = ((3-1)^2 + 1) * 1 * 3 > 12, and π_1(G(f)) = Z_3. -/
theorem thm_cert_z3_z9_quotient_swap_breakout :
    elemsZ3Z9.all (fun p => fQuotSwapZ3Z9 (fQuotSwapZ3Z9 p) == p) = true ∧
    goodSlopesZ3Z9.length = 15 ∧
    ((List.range 3).all (fun a => goodSlopesZ3Z9.any (fun m => m.1 == a))) = true := by
  decide

end UniversalSuperTotientBreakout

-- ============================================================================
-- Exhaustive Axiom Audit (Must print ONLY zero / propext / Quot.sound)
-- ============================================================================
#print axioms UniversalSuperTotientBreakout.thm_coupled_flag_residue_exact_identity
#print axioms UniversalSuperTotientBreakout.thm_coupled_flag_residue_strict_breakout
#print axioms UniversalSuperTotientBreakout.thm_binary_residue_exact_identity
#print axioms UniversalSuperTotientBreakout.thm_binary_residue_strict_breakout
#print axioms UniversalSuperTotientBreakout.thm_quotient_swap_coset_count
#print axioms UniversalSuperTotientBreakout.thm_quotient_swap_strict_breakout
#print axioms UniversalSuperTotientBreakout.thm_cert_z4_f4_coupled_flag_breakout
#print axioms UniversalSuperTotientBreakout.thm_cert_f2eps2_z4_coupled_breakout
#print axioms UniversalSuperTotientBreakout.thm_cert_z4_z8_quotient_swap_breakout
#print axioms UniversalSuperTotientBreakout.thm_cert_z3_z9_quotient_swap_breakout
