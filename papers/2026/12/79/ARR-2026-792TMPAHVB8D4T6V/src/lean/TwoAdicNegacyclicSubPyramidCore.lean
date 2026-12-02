/-
TwoAdicNegacyclicSubPyramidCore.lean
Frontier F83 (ARR-2026-792TMPAHVB8D4T6V) — Strictly constructive Lean 4.36.0 core
(zero Mathlib, zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool).

Public theorems proved in this module:
  1. `thm1_odd_terminal_apex_and_diagonal_arithmetic`:
     Universal odd-k period, apex index, and diagonal perturbation arithmetic:
     for every odd k = 2*r + 3 (h = 2*r + 2 even, L_k = 2*k*h) and every t : Nat,
     the apex index N0 = t*L_k + L_k - h satisfies:
       (a) N0 + w = (2*t*h + 2*h - 1)*k + (w + 1) and N0 + w = (2*t*k + 2*k - 1)*h + w
           with odd quotient (2*t*k + 2*k - 1), yielding diagonal unit pivots for 0 <= w < h;
       (b) N0 - 1 = (2*t*h + 2*h - 1)*k = (2*t*k + 2*k - 2)*h + (h - 1)
           with even quotient (2*t*k + 2*k - 2);
       (c) for 2 <= w <= h, N0 - w = (2*t*h + 2*h - 2)*k + (k + 1 - w)
           = (2*t*k + 2*k - 2)*h + (h - w) with the same even quotient.
  2. `thm2_orbit_sign_and_2adic_dichotomy`:
     Universal orbit-closing sign dichotomy governing the negacyclic block N_q^{(h)}:
     for all k >= 2 (h = k - 1), q : Nat, g = Nat.gcd (q + 1) h, m = (q + 1) / g,
     d = h / g:
       (a) m * g = q + 1, d * g = h, and m * h = (q + 1) * d;
       (b) for every even k, m * k is even (so closingFactor (m * k) = 0 and
           couplingResidue (m * k) = 0 universally);
       (c) for every odd k, closingFactor (m * k) = 0 iff m % 2 = 0 (the singular
           2-adic regime, where 2 * ((m / 2) * g) = q + 1) and closingFactor (m * k) = 2
           iff m % 2 = 1 (the nonsingular 2-elementary torsion regime).
  3. `thm3_subpyramid_window_and_carry_free_arithmetic`:
     Universal carry-free perturbation window arithmetic for both even-k width-(2g - 1)
     and odd-k singular width-(2g + 1) interior sub-pyramids:
     for any h >= 1, q : Nat, g = Nat.gcd (q + 1) h, r0 = (q + 1) % h:
       (a) g divides r0, hence r0 + w < h for every 0 <= w < g;
       (b) for every 0 <= w < g, (q*(h + 1) + 1 + w)/h = q + a0 and % h = r0 + w;
       (c) if r0 > 0 then for 1 <= w <= g, (q*(h + 1) + 1 - w)/h = q + a0 and % h = r0 - w;
           if r0 = 0 then for 1 <= w <= g, (q*(h + 1) + 1 - w)/h = q + a0 - 1 and % h = h - w.
  4. `thm4_finite_exact_certificates`:
     Zero-axiom `decide` verification of exact arithmetic certificates for concrete
     odd-k terminal pyramids, even-k composite-h sub-pyramids, and odd-k 2-adic
     negacyclic regimes.
-/

namespace TwoAdicNegacyclicSubPyramidCore

/-- Alternating sign (-1)^n : Int defined constructively by parity. -/
def altSign (n : Nat) : Int :=
  match n % 2 with
  | 0 => 1
  | _ + 1 => -1

/-- Orbit-closing factor 1 - (-1)^n : Int. -/
def closingFactor (n : Nat) : Int :=
  1 - altSign n

/-- Coupling-column telescoping residue (1 - (-1)^n) / 2 : Int. -/
def couplingResidue (n : Nat) : Int :=
  match n % 2 with
  | 0 => 0
  | _ + 1 => 1

theorem closingFactor_eq_two_mul_coupling (n : Nat) :
    closingFactor n = 2 * couplingResidue n := by
  unfold closingFactor altSign couplingResidue
  cases h : n % 2 with
  | zero => rfl
  | succ _ => rfl

theorem closingFactor_zero_iff_even (n : Nat) :
    closingFactor n = 0 ↔ n % 2 = 0 := by
  unfold closingFactor altSign
  cases h : n % 2 with
  | zero => exact ⟨fun _ => rfl, fun _ => rfl⟩
  | succ m =>
    constructor
    · intro h0
      simp at h0
    · intro h0
      exact False.elim (Nat.succ_ne_zero m h0)

theorem closingFactor_two_iff_odd (n : Nat) :
    closingFactor n = 2 ↔ n % 2 = 1 := by
  unfold closingFactor altSign
  have hlt : n % 2 < 2 := Nat.mod_lt n (by decide)
  cases h : n % 2 with
  | zero =>
    constructor
    · intro h2
      simp at h2
    · intro h1
      exact False.elim (Nat.zero_ne_one h1)
  | succ m =>
    have hm : m = 0 := by omega
    subst hm
    exact ⟨fun _ => rfl, fun _ => by decide⟩

/-- Theorem 1: Universal odd-k terminal apex index & diagonal perturbation arithmetic. -/
theorem thm1_odd_terminal_apex_and_diagonal_arithmetic (r t : Nat) :
    let k := 2 * r + 3
    let h := 2 * r + 2
    let Lk := 2 * k * h
    let N0 := t * Lk + Lk - h
    (∀ w : Nat, w < h →
      N0 + w = (2 * t * h + 2 * h - 1) * k + (w + 1) ∧
      N0 + w = (2 * t * k + 2 * k - 1) * h + w ∧
      (2 * t * k + 2 * k - 1) % 2 = 1) ∧
    (N0 - 1 = (2 * t * h + 2 * h - 1) * k ∧
     N0 - 1 = (2 * t * k + 2 * k - 2) * h + (h - 1) ∧
     (2 * t * k + 2 * k - 2) % 2 = 0) ∧
    (∀ w : Nat, 2 ≤ w → w ≤ h →
      N0 - w = (2 * t * h + 2 * h - 2) * k + (k + 1 - w) ∧
      N0 - w = (2 * t * k + 2 * k - 2) * h + (h - w)) := by
  intro k h Lk N0
  have hLk_ge : h ≤ Lk := by
    have h2 : 1 * h ≤ (2 * k) * h := Nat.mul_le_mul_right h (by omega)
    simpa [Lk] using h2
  have h2th_pos : 1 ≤ 2 * t * h + 2 * h := by omega
  have h2tk_factor : 2 * t * k + 2 * k = 2 * (t * k + k) := by
    rw [Nat.mul_assoc, ← Nat.mul_add]
  have h2tk_pos : 1 ≤ t * k + k := by
    have hk_pos : 1 ≤ k := by omega
    omega
  have hpar_odd : (2 * t * k + 2 * k - 1) % 2 = 1 := by
    rw [h2tk_factor]
    omega
  have hpar_even : (2 * t * k + 2 * k - 2) % 2 = 0 := by
    rw [h2tk_factor]
    omega
  have hN0_eq1 : N0 = (2 * t * h + 2 * h - 1) * k + 1 := by
    have hmul : (t + 1) * Lk = (2 * t * h + 2 * h) * k := by
      dsimp only [Lk]
      calc
        (t + 1) * (2 * k * h) = t * (2 * k * h) + 2 * k * h := by rw [Nat.add_mul, Nat.one_mul]
        _ = (2 * t * h) * k + (2 * h) * k := by
          have ha : t * (2 * k * h) = (2 * t * h) * k := by
            calc
              t * (2 * k * h) = (t * 2) * (k * h) := by
                rw [Nat.mul_assoc 2 k h, ← Nat.mul_assoc t 2 (k * h)]
              _ = (2 * t) * (h * k) := by rw [Nat.mul_comm t 2, Nat.mul_comm k h]
              _ = (2 * t * h) * k := by rw [← Nat.mul_assoc]
          have hb : 2 * k * h = (2 * h) * k := by
            rw [Nat.mul_assoc, Nat.mul_comm k h, ← Nat.mul_assoc]
          rw [ha, hb]
        _ = (2 * t * h + 2 * h) * k := by rw [← Nat.add_mul]
    have hN0_raw : N0 + h = (t + 1) * Lk := by
      dsimp only [N0]
      rw [Nat.add_mul, Nat.one_mul]
      omega
    have hsub : (2 * t * h + 2 * h - 1) * k + k = (2 * t * h + 2 * h) * k := by
      calc
        (2 * t * h + 2 * h - 1) * k + k = (2 * t * h + 2 * h - 1 + 1) * k := by
          rw [Nat.add_mul, Nat.one_mul]
        _ = (2 * t * h + 2 * h) * k := by rw [Nat.sub_add_cancel h2th_pos]
    omega
  have hN0_eq2 : N0 = (2 * t * k + 2 * k - 1) * h := by
    have hmul : (t + 1) * Lk = (2 * t * k + 2 * k) * h := by
      dsimp only [Lk]
      calc
        (t + 1) * (2 * k * h) = t * (2 * k * h) + 2 * k * h := by rw [Nat.add_mul, Nat.one_mul]
        _ = (2 * t * k) * h + (2 * k) * h := by
          have ha : t * (2 * k * h) = (2 * t * k) * h := by
            rw [← Nat.mul_assoc, ← Nat.mul_assoc, Nat.mul_comm t 2]
          rw [ha]
        _ = (2 * t * k + 2 * k) * h := by rw [← Nat.add_mul]
    have hN0_raw : N0 + h = (t + 1) * Lk := by
      dsimp only [N0]
      rw [Nat.add_mul, Nat.one_mul]
      omega
    have hsub : (2 * t * k + 2 * k - 1) * h + h = (2 * t * k + 2 * k) * h := by
      have hpos : 1 ≤ 2 * t * k + 2 * k := by rw [h2tk_factor]; omega
      calc
        (2 * t * k + 2 * k - 1) * h + h = (2 * t * k + 2 * k - 1 + 1) * h := by
          rw [Nat.add_mul, Nat.one_mul]
        _ = (2 * t * k + 2 * k) * h := by rw [Nat.sub_add_cancel hpos]
    omega
  have hN0_eq2_prev : N0 = (2 * t * k + 2 * k - 2) * h + h := by
    have hsub : (2 * t * k + 2 * k - 2) + 1 = 2 * t * k + 2 * k - 1 := by
      rw [h2tk_factor]; omega
    calc
      N0 = (2 * t * k + 2 * k - 1) * h := hN0_eq2
      _ = ((2 * t * k + 2 * k - 2) + 1) * h := by rw [hsub]
      _ = (2 * t * k + 2 * k - 2) * h + h := by rw [Nat.add_mul, Nat.one_mul]
  have hN0_eq1_prev : N0 = (2 * t * h + 2 * h - 2) * k + (k + 1) := by
    have hsub : (2 * t * h + 2 * h - 2) + 1 = 2 * t * h + 2 * h - 1 := by omega
    calc
      N0 = (2 * t * h + 2 * h - 1) * k + 1 := hN0_eq1
      _ = ((2 * t * h + 2 * h - 2) + 1) * k + 1 := by rw [hsub]
      _ = (2 * t * h + 2 * h - 2) * k + k + 1 := by rw [Nat.add_mul, Nat.one_mul]
      _ = (2 * t * h + 2 * h - 2) * k + (k + 1) := by omega
  refine ⟨?_, ?_, ?_⟩
  · intro w _
    exact ⟨by omega, by omega, hpar_odd⟩
  · exact ⟨by omega, by omega, hpar_even⟩
  · intro w hw2 hwh
    exact ⟨by omega, by omega⟩

/-- Theorem 2: Universal orbit-closing sign and 2-adic dichotomy for N_q^{(h)}. -/
theorem thm2_orbit_sign_and_2adic_dichotomy (k q : Nat) :
    let h := k - 1
    let g := Nat.gcd (q + 1) h
    let m := (q + 1) / g
    let d := h / g
    (m * g = q + 1 ∧ d * g = h ∧ m * h = (q + 1) * d) ∧
    (k % 2 = 0 → closingFactor (m * k) = 0 ∧ couplingResidue (m * k) = 0) ∧
    (k % 2 = 1 →
      (closingFactor (m * k) = 0 ↔ m % 2 = 0) ∧
      (closingFactor (m * k) = 2 ↔ m % 2 = 1) ∧
      (m % 2 = 0 → 2 * ((m / 2) * g) = q + 1)) := by
  intro h g m d
  have hg_dvd_q : g ∣ (q + 1) := Nat.gcd_dvd_left (q + 1) h
  have hg_dvd_h : g ∣ h := Nat.gcd_dvd_right (q + 1) h
  have hmg : m * g = q + 1 := by
    dsimp only [m]
    rw [Nat.mul_comm]
    exact Nat.mul_div_cancel' hg_dvd_q
  have hdg : d * g = h := by
    dsimp only [d]
    rw [Nat.mul_comm]
    exact Nat.mul_div_cancel' hg_dvd_h
  have hmh : m * h = (q + 1) * d := by
    calc
      m * h = m * (d * g) := by rw [hdg]
      _ = (m * g) * d := by rw [Nat.mul_comm d g, ← Nat.mul_assoc]
      _ = (q + 1) * d := by rw [hmg]
  refine ⟨⟨hmg, hdg, hmh⟩, ?_, ?_⟩
  · intro hkeven
    have hmk_even : (m * k) % 2 = 0 := by
      rw [Nat.mul_mod, hkeven, Nat.mul_zero, Nat.zero_mod]
    refine ⟨(closingFactor_zero_iff_even (m * k)).2 hmk_even, ?_⟩
    unfold couplingResidue
    rw [hmk_even]
  · intro hkodd
    have hmk_mod : (m * k) % 2 = m % 2 := by
      rw [Nat.mul_mod, hkodd, Nat.mul_one, Nat.mod_mod]
    refine ⟨?_, ?_, ?_⟩
    · rw [closingFactor_zero_iff_even, hmk_mod]
    · rw [closingFactor_two_iff_odd, hmk_mod]
    · intro hmeven
      have hm2 : 2 * (m / 2) = m := by omega
      calc
        2 * ((m / 2) * g) = (2 * (m / 2)) * g := by rw [Nat.mul_assoc]
        _ = m * g := by rw [hm2]
        _ = q + 1 := hmg

/-- Theorem 3: Universal carry-free window arithmetic for interior sub-pyramids. -/
theorem thm3_subpyramid_window_and_carry_free_arithmetic (h q : Nat) (hh : 1 ≤ h) :
    let g := Nat.gcd (q + 1) h
    let a0 := (q + 1) / h
    let r0 := (q + 1) % h
    (g ∣ r0) ∧
    (∀ w : Nat, w < g → r0 + w < h) ∧
    (∀ w : Nat, w < g →
      (q * (h + 1) + 1 + w) / h = q + a0 ∧
      (q * (h + 1) + 1 + w) % h = r0 + w) ∧
    (0 < r0 → ∀ w : Nat, 1 ≤ w → w ≤ g →
      (q * (h + 1) + 1 - w) / h = q + a0 ∧
      (q * (h + 1) + 1 - w) % h = r0 - w) ∧
    (r0 = 0 → ∀ w : Nat, 1 ≤ w → w ≤ g →
      (q * (h + 1) + 1 - w) / h = q + a0 - 1 ∧
      (q * (h + 1) + 1 - w) % h = h - w) := by
  intro g a0 r0
  have hh_pos : 0 < h := by omega
  have hg_dvd_q : g ∣ (q + 1) := Nat.gcd_dvd_left (q + 1) h
  have hg_dvd_h : g ∣ h := Nat.gcd_dvd_right (q + 1) h
  have hdivmod : h * a0 + r0 = q + 1 := Nat.div_add_mod (q + 1) h
  have hr0_lt : r0 < h := Nat.mod_lt (q + 1) hh_pos
  have hg_dvd_r0 : g ∣ r0 := by
    have h1 : g ∣ (h * a0) := Nat.dvd_trans hg_dvd_h (Nat.dvd_mul_right h a0)
    have h2 : g ∣ (h * a0 + r0) := by rw [hdivmod]; exact hg_dvd_q
    exact (Nat.dvd_add_right h1).1 h2
  have hg_le_h_sub_r0 : g ≤ h - r0 := by
    have hdvd_diff : g ∣ (h - r0) := Nat.dvd_sub hg_dvd_h hg_dvd_r0
    exact Nat.le_of_dvd (by omega) hdvd_diff
  have hN0_decomp : q * (h + 1) + 1 = h * (q + a0) + r0 := by
    calc
      q * (h + 1) + 1 = q * h + (q + 1) := by rw [Nat.mul_add, Nat.mul_one]; omega
      _ = h * q + (h * a0 + r0) := by rw [Nat.mul_comm q h, ← hdivmod]
      _ = h * (q + a0) + r0 := by rw [Nat.mul_add]; omega
  refine ⟨hg_dvd_r0, ?_, ?_, ?_, ?_⟩
  · intro w hw
    omega
  · intro w hw
    have hrem_lt : r0 + w < h := by omega
    have htot : q * (h + 1) + 1 + w = h * (q + a0) + (r0 + w) := by omega
    rw [htot]
    have hdiv : (h * (q + a0) + (r0 + w)) / h = q + a0 := by
      rw [Nat.mul_add_div hh_pos, Nat.div_eq_of_lt hrem_lt, Nat.add_zero]
    have hmod : (h * (q + a0) + (r0 + w)) % h = r0 + w := by
      rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hrem_lt]
    exact ⟨hdiv, hmod⟩
  · intro hr0_pos w hw1 hwg
    have hg_le_r0 : g ≤ r0 := Nat.le_of_dvd hr0_pos hg_dvd_r0
    have hrem_lt : r0 - w < h := by omega
    have htot : q * (h + 1) + 1 - w = h * (q + a0) + (r0 - w) := by omega
    rw [htot]
    have hdiv : (h * (q + a0) + (r0 - w)) / h = q + a0 := by
      rw [Nat.mul_add_div hh_pos, Nat.div_eq_of_lt hrem_lt, Nat.add_zero]
    have hmod : (h * (q + a0) + (r0 - w)) % h = r0 - w := by
      rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hrem_lt]
    exact ⟨hdiv, hmod⟩
  · intro hr0_zero w hw1 hwg
    have ha0_pos : 1 ≤ a0 := by
      have hmul0 : h * a0 = q + 1 := by omega
      cases h_a : a0 with
      | zero => rw [h_a, Nat.mul_zero] at hmul0; omega
      | succ _ => omega
    have hg_le_h : g ≤ h := Nat.le_of_dvd hh_pos hg_dvd_h
    have hrem_lt : h - w < h := by omega
    have hqa_pos : 1 ≤ q + a0 := by omega
    have htot : q * (h + 1) + 1 - w = h * (q + a0 - 1) + (h - w) := by
      have h1 : h * (q + a0) = h * (q + a0 - 1) + h := by
        calc
          h * (q + a0) = h * ((q + a0 - 1) + 1) := by rw [Nat.sub_add_cancel hqa_pos]
          _ = h * (q + a0 - 1) + h := by rw [Nat.mul_add, Nat.mul_one]
      omega
    rw [htot]
    have hdiv : (h * (q + a0 - 1) + (h - w)) / h = q + a0 - 1 := by
      rw [Nat.mul_add_div hh_pos, Nat.div_eq_of_lt hrem_lt, Nat.add_zero]
    have hmod : (h * (q + a0 - 1) + (h - w)) % h = h - w := by
      rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hrem_lt]
    exact ⟨hdiv, hmod⟩

/-- Theorem 4: Zero-axiom finite arithmetic certificates for concrete F83 regimes. -/
theorem thm4_finite_exact_certificates :
    (2 * 5 * 4 - 4 = 36 ∧ 2 * 7 * 6 - 6 = 78 ∧ 2 * 9 * 8 - 8 = 136) ∧
    (closingFactor ((4 / Nat.gcd 4 6) * 7) = 0 ∧
     closingFactor ((3 / Nat.gcd 3 6) * 7) = 2 ∧
     closingFactor ((8 / Nat.gcd 8 12) * 13) = 0 ∧
     closingFactor ((6 / Nat.gcd 6 8) * 9) = 2) ∧
    (Nat.gcd 3 9 = 3 ∧ 2 * Nat.gcd 3 9 - 1 = 5 ∧
     Nat.gcd 6 9 = 3 ∧ 6 / Nat.gcd 6 9 = 2 ∧
     Nat.gcd 5 15 = 5 ∧ 2 * Nat.gcd 5 15 - 1 = 9) := by
  decide

end TwoAdicNegacyclicSubPyramidCore

#print axioms TwoAdicNegacyclicSubPyramidCore.thm1_odd_terminal_apex_and_diagonal_arithmetic
#print axioms TwoAdicNegacyclicSubPyramidCore.thm2_orbit_sign_and_2adic_dichotomy
#print axioms TwoAdicNegacyclicSubPyramidCore.thm3_subpyramid_window_and_carry_free_arithmetic
#print axioms TwoAdicNegacyclicSubPyramidCore.thm4_finite_exact_certificates
