/-
  FermionicKyFanMultigraph.lean
  Standalone zero-Mathlib Lean 4.36.0 algebraic verification for:
    "Fermionic and r-Fold Degenerate Ky Fan k-Negativity: Exact Looped
     Multigraph Reduction, Parity Coincidence Dichotomy, and
     Infinite-Family Breakdown of Quasi-Complete Optimality"
  Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
  License: MIT

  Scope (Layer 1 — Exact Algebraic & Integer Arithmetic Kernel):
  Machine-checks all exact polynomial factorizations, general (r, a, lam)
  polynomial division and resultant norm identities, three-regime
  phase-transition inequalities, cubic root-bracketing sign bounds,
  shifted 2x2 four-corner concave-quadratic identities, Perron
  eigenvector multiplicity dichotomy arithmetic, and quantum witness
  thresholds over exact Z with 0 sorry and standard core axioms only.
-/

namespace FermionicKyFanMultigraph

/-! ### 1. Basic integer square positivity -/

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hx : x ≤ 0 := by omega
    have hnx : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hnx hnx
    have heq : (-x) * (-x) = x * x := by grind
    omega

theorem int_sq_pos_of_pos {x : Int} (hx : 0 < x) : 0 < x * x :=
  Int.mul_pos hx hx

/-! ### 2. Theorem 2 (Parity Coincidence Dichotomy) — Block-Multiplicity Arithmetic -/

/-- For Q_k = K_{t+1} \ e (k = C(t+1, 2) - 1), the Perron eigenvector has two
    distinct values with block multiplicities (t - 1, 2). Both are divisible
    by r = 2 iff t is odd (t = 2m - 1), giving k = C(2m, 2) - 1 = 2m^2 - m - 1. -/
theorem fermionic_double_contact_count (m : Int) :
    (2 * m) * (2 * m - 1) / 2 - 1 = 2 * m * m - m - 1 := by
  have h : (2 * m) * (2 * m - 1) = 2 * (2 * m * m - m) := by grind
  rw [h]
  omega

/-- For general r >= 3, the pair-block multiplicity 2 is never divisible by r. -/
theorem higher_r_forbids_pair_block (r : Int) (hr : 3 ≤ r) :
    ¬ (r ∣ (2 : Int)) := by
  intro hdiv
  rcases hdiv with ⟨q, hq⟩
  have h1 : q ≤ 0 ∨ 1 ≤ q := by omega
  rcases h1 with hq0 | hq1
  · have h2 : r * q ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) hq0
    omega
  · have h2 : r * 1 ≤ r * q := Int.mul_le_mul_of_nonneg_left hq1 (by omega)
    omega

/-- Cleared-denominator budget of the complete r-degenerate block C_a^{(r)}:
    a * r * (r - 1) + r^2 * a * (a - 1) = (r * a) * (r * a - 1). -/
theorem complete_block_budget_exact (r a : Int) :
    a * r * (r - 1) + r * r * a * (a - 1) = (r * a) * (r * a - 1) := by
  grind

/-! ### 3. Theorem 3 (First Inter-Block Regime 1 <= k <= L_r + r^2) — Four-Corner Algebraic Identities -/

/-- Case B1 exact identity modulo S^2 = L^2 + t^2:
    (S - L)*(L + S - 2*d) - (t - d)^2 = (S^2 - L^2 - t^2) + d*(2*L + 2*t - d - 2*S). -/
theorem thm3_case_B1_identity (L t d S : Int) :
    (S - L) * (L + S - 2 * d) - (t - d) * (t - d)
      = (S * S - L * L - t * t) + d * (2 * L + 2 * t - d - 2 * S) := by
  grind

/-- Case B1 corner positivity: (L + 2*t)^2 - 4*(L^2 + t^2) = L*(4*t - 3*L). -/
theorem thm3_B1_endpoint_sq_diff (L t : Int) :
    (L + 2 * t) * (L + 2 * t) - 4 * (L * L + t * t) = L * (4 * t - 3 * L) := by
  grind

/-- Case B2 endpoint d = t factorization: S^2 + L*t - (L + t)*S = (S - L)*(S - t). -/
theorem thm3_B2_endpoint_t_factor (L t S : Int) :
    S * S + L * t - (L + t) * S = (S - L) * (S - t) := by
  grind

/-- Case A1 corner (u, w) = (L, L + t) factorization: S^2 - L*t + (L - t)*S = (S + L)*(S - t). -/
theorem thm3_A1_corner_factor (L t S : Int) :
    S * S - L * t + (L - t) * S = (S + L) * (S - t) := by
  grind

/-- Case A1 exact quadratic decomposition:
    (S - L + 2*u)*(L + S - w) - (t + u - w)^2
    = (S^2 - L^2 - t^2) + u*(2*L - 2*t + 2*S - u) + w*(L + 2*t - S - w). -/
theorem thm3_A1_exact_decomp (L t S u w : Int) :
    (S - L + 2 * u) * (L + S - w) - (t + u - w) * (t + u - w)
      = (S * S - L * L - t * t)
        + u * (2 * L - 2 * t + 2 * S - u)
        + w * (L + 2 * t - S - w) := by
  grind

/-! ### 4. Theorem 4 (Universal Breakdown of Quasi-Complete Optimality) — Exact Polynomial Division & Resultant Norm -/

/-- Exact cubic polynomial C_Q(r, a, lam) = 64 * det(lam*I - Q_{k_{r,a}}^{(r)}) / (2*lam + r). -/
def C_Q (r a lam : Int) : Int :=
  32 * lam * lam * lam
  - 16 * (a * r * r + r * r - 2 * r) * lam * lam
  + (6 * r * r * r * r - 12 * r * r * r + 6 * r * r - 8 * a * r * r * r * r - 8 * a * r * r * r) * lam
  + (5 * a * r * r * r * r * r * r - 6 * a * r * r * r * r * r + a * r * r * r * r
     - 4 * r * r * r * r * r * r + 7 * r * r * r * r * r - 2 * r * r * r * r - r * r * r)

/-- Exact quadratic polynomial P_S(r, a, lam) = 2*lam^2 - r*(r*a - 1)*lam - a*r^4 for S_{a,2}^{(r)}. -/
def P_S (r a lam : Int) : Int :=
  2 * lam * lam - r * (r * a - 1) * lam - a * r * r * r * r

def A_coeff (r : Int) : Int :=
  2 * r * r * (r - 1) * (3 * r + 1)

def B_coeff (r a : Int) : Int :=
  - r * r * r * (r - 1) * (3 * a * r * r + a * r + 4 * r * r - 3 * r - 1)

/-- UNIVERSAL polynomial division identity for ALL r, a, lam in Z:
    C_Q(r, a, lam) = 8*(2*lam - r^2 + r)*P_S(r, a, lam) + (A_coeff(r)*lam + B_coeff(r, a)). -/
theorem universal_poly_div (r a lam : Int) :
    C_Q r a lam = 8 * (2 * lam - r * r + r) * P_S r a lam + (A_coeff r * lam + B_coeff r a) := by
  unfold C_Q P_S A_coeff B_coeff
  grind

/-- UNIVERSAL resultant norm factorization for ALL r, a in Z:
    A^2 * (b_S^2 + 8*a*r^4) - (A*b_S + 4*B)^2
    = 32 * r^8 * (r - 1)^2 * (a*(r + 1)*(3*r + 1) - 2*(r - 1)*(4*r + 1)). -/
theorem universal_resultant_norm (r a : Int) :
    let b_S := r * (r * a - 1)
    let D_S := b_S * b_S + 8 * a * r * r * r * r
    A_coeff r * A_coeff r * D_S
      - (A_coeff r * b_S + 4 * B_coeff r a) * (A_coeff r * b_S + 4 * B_coeff r a)
    = 32 * (r * r * r * r) * (r * r * r * r) * (r - 1) * (r - 1)
        * (a * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1)) := by
  unfold A_coeff B_coeff
  grind

/-- Exact fermionic specialization (r = 2): C_Q(2, a, lam) = 8*(4*lam^3 - 8*a*lam^2 - (24*a-3)*lam + (18*a-9)). -/
theorem C_Q_fermionic (a lam : Int) :
    C_Q 2 a lam = 8 * (4 * lam * lam * lam - 8 * a * lam * lam - (24 * a - 3) * lam + (18 * a - 9)) := by
  unfold C_Q
  grind

/-- Exact fermionic polynomial division (r = 2):
    4*lam^3 - 8*a*lam^2 - (24*a - 3)*lam + (18*a - 9)
    = 4*(lam - 1)*(lam^2 - (2*a - 1)*lam - 8*a) + (7*lam - 14*a - 9). -/
theorem fermionic_poly_div (a lam : Int) :
    4 * lam * lam * lam - 8 * a * lam * lam - (24 * a - 3) * lam + (18 * a - 9)
    = 4 * (lam - 1) * (lam * lam - (2 * a - 1) * lam - 8 * a) + (7 * lam - 14 * a - 9) := by
  grind

/-- Exact fermionic resultant norm: 49*(4*a^2 + 28*a + 1) - (14*a + 25)^2 = 96*(7*a - 6). -/
theorem fermionic_resultant_norm (a : Int) :
    49 * (4 * a * a + 28 * a + 1) - (14 * a + 25) * (14 * a + 25) = 96 * (7 * a - 6) := by
  grind

theorem fermionic_split_beats_quasi_all_a (a : Int) (ha : 1 ≤ a) :
    0 < 49 * (4 * a * a + 28 * a + 1) - (14 * a + 25) * (14 * a + 25) := by
  rw [fermionic_resultant_norm]
  omega

/-- Exact three-regime threshold factor:
    3*a*r^2 + 4*a*r + a - 8*r^2 + 6*r + 2 = a*(r + 1)*(3*r + 1) - 2*(r - 1)*(4*r + 1). -/
theorem three_regime_threshold_factor (r a : Int) :
    3 * a * r * r + 4 * a * r + a - 8 * r * r + 6 * r + 2
    = a * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1) := by
  grind

/-- Regime 1 (r = 2): holds for all a >= 1. -/
theorem regime1_r2 (a : Int) (ha : 1 ≤ a) :
    0 < a * (2 + 1) * (3 * 2 + 1) - 2 * (2 - 1) * (4 * 2 + 1) := by
  omega

/-- Regime 2 (3 <= r <= 7): fails at a = 1, holds at a = 2 (and hence all a >= 2). -/
theorem regime2_a1_fails (r : Int) (hr : 3 ≤ r) :
    1 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1) < 0 := by
  have hid : 1 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1)
      = - ((r - 3) * (5 * r + 5) + 12) := by grind
  rw [hid]
  have h1 : 0 ≤ (r - 3) * (5 * r + 5) := Int.mul_nonneg (by omega) (by omega)
  omega

theorem regime2_a2_holds (r : Int) (hr1 : 3 ≤ r) (hr2 : r ≤ 7) :
    0 < 2 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1) := by
  have hid : 2 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1)
      = 2 * r * (7 - r) + 4 := by grind
  rw [hid]
  have h1 : 0 ≤ 2 * r * (7 - r) := Int.mul_nonneg (by omega) (by omega)
  omega

/-- Regime 3 (r >= 8): fails at a = 2, holds at a = 3 (and hence all a >= 3). -/
theorem regime3_a2_fails (r : Int) (hr : 8 ≤ r) :
    2 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1) < 0 := by
  have hid : 2 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1)
      = - (2 * r * (r - 7) - 4) := by grind
  rw [hid]
  have h1 : 2 * r * 1 ≤ 2 * r * (r - 7) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  omega

theorem regime3_a3_holds (r : Int) (hr : 2 ≤ r) :
    0 < 3 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1) := by
  have hid : 3 * (r + 1) * (3 * r + 1) - 2 * (r - 1) * (4 * r + 1)
      = r * r + 18 * r + 5 := by grind
  rw [hid]
  have hsq : 0 ≤ r * r := int_sq_nonneg r
  omega

/-- Exact IVT root-bracketing sign for C_Q at lam = -r/2 (cleared factor):
    5*a*r^2 - 2*a*r + a - 4*r^2 + 4*r > 0 for all r >= 2, a >= 1. -/
theorem cubic_sign_at_minus_half_r (r a : Int) (hr : 2 ≤ r) (ha : 1 ≤ a) :
    0 < 5 * a * r * r - 2 * a * r + a - 4 * r * r + 4 * r := by
  have hid : 5 * a * r * r - 2 * a * r + a - 4 * r * r + 4 * r
      = (a - 1) * (r * (5 * r - 2) + 1) + (r * r + 2 * r + 1) := by grind
  rw [hid]
  have h1 : 0 ≤ r * (5 * r - 2) := Int.mul_nonneg (by omega) (by omega)
  have h2 : 0 ≤ (a - 1) * (r * (5 * r - 2) + 1) := Int.mul_nonneg (by omega) (by omega)
  have h3 : 0 ≤ r * r := int_sq_nonneg r
  omega

/-- Exact value C_Q(r, a, lam_core_Q) < 0 (cleared by 2, with z = 2*lam_core_Q = r*(r*a + r - 1)):
    2 * C_Q(r, a, z/2) = - 2 * r^4 * (2*a*r - r + 1)^2 < 0! -/
theorem cubic_sign_at_core_Q (r a : Int) :
    let z := r * (r * a + r - 1)
    8 * z * z * z
    - 8 * (a * r * r + r * r - 2 * r) * z * z
    + (6 * r * r * r * r - 12 * r * r * r + 6 * r * r - 8 * a * r * r * r * r - 8 * a * r * r * r) * z
    + 2 * (5 * a * r * r * r * r * r * r - 6 * a * r * r * r * r * r + a * r * r * r * r
           - 4 * r * r * r * r * r * r + 7 * r * r * r * r * r - 2 * r * r * r * r - r * r * r)
    = - 2 * (r * r * r * r) * (2 * a * r - r + 1) * (2 * a * r - r + 1) := by
  grind

/-- Exact value P_S(r, a, lam_core_Q) < 0 (cleared by 2):
    z^2 - r*(r*a - 1)*z - 2*a*r^4 = - r^3 * ((a - 1)*r + 1) for z = r*(r*a + r - 1). -/
theorem lam_S_exceeds_core_Q (r a : Int) :
    let z := r * (r * a + r - 1)
    z * z - r * (r * a - 1) * z - 2 * a * r * r * r * r
    = - r * r * r * ((a - 1) * r + 1) := by
  grind

/-! ### 5. Theorem 5 (Quantum Witness Arithmetic) — Isotropic Exclusion & Exact Rational Spots -/

/-- Exact rational witness p = 43/50 = 0.86 exceeds (7 + 3*sqrt(5))/16. -/
theorem isotropic_d3_witness_p_086 :
    (16 * 43 - 7 * 50) * (16 * 43 - 7 * 50) > 45 * (50 * 50) := by
  decide

/-- Exact integer spot k = 39 (r = 2, a = 3): S_{3,2}^wedge achieves N_39 >= 4 exactly. -/
theorem fermionic_k39_exact_four :
    4 * 3 * 3 + 28 * 3 + 1 = 11 * 11 ∧ (2 * 3 - 1 + 11) = 4 * 4 := by
  decide

/-- Exact integer spot k = 51 (r = 3, a = 2): S_{2,2}^{(3)} achieves N_51 >= 9/2 exactly. -/
theorem r3_k51_exact_nine_halves :
    (3 * 2 - 1) * (3 * 2 - 1) + 8 * 2 * 3 * 3 = 13 * 13 ∧ 2 * (5 + 13) = 4 * 9 := by
  decide

end FermionicKyFanMultigraph
