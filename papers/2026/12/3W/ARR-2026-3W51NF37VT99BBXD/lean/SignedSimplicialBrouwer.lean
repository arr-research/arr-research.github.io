/-
  SignedSimplicialBrouwer.lean
  Standalone Lean 4.36.0 (zero Mathlib) machine-checked auxiliary algebraic identities
  for "The Higher-Dimensional Signed and Hermitian Simplicial Brouwer Chasm:
  Universal Ridge-Degree-2 Realization, Bush-Hadamard Blowups, and
  Linear-Hypergraph Spectral Ceilings".

  Compile and audit with:
    lean -DwarningAsError=true -o lean/SignedSimplicialBrouwer.olean lean/SignedSimplicialBrouwer.lean
    LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
-/

namespace SignedSimplicialBrouwer

/-! ### 1. Simplicial Cone-Brouwer Benchmark & Linearity Counting -/

/-- Exact formula for the (r-1)-fold cone Brouwer excess:
    2 * (C(k+1, 2) + (r - 1)*k) = k*(k + 2*r - 1). -/
theorem cone_brouwer_excess_formula (r k : Int) :
    k * (k + 1) + 2 * (r - 1) * k = k * (k + 2 * r - 1) := by
  grind

/-- Exact k = 2 cone-Brouwer benchmark: 2*(2*r + 1) = 2*(2 + 2*r - 1). -/
theorem cone_brouwer_k2 (r : Int) :
    2 * (2 + 2 * r - 1) = 2 * (2 * r + 1) := by
  grind

/-- Fundamental linearity counting inequality: for every integer c >= 0,
    2 * (c - 1) <= c * (c - 1)  (equivalently c - 1 <= C(c, 2)). -/
theorem linearity_binom_ineq (c : Int) (hc : 0 ≤ c) :
    2 * (c - 1) ≤ c * (c - 1) := by
  have hid : c * (c - 1) - 2 * (c - 1) = (c - 2) * (c - 1) := by grind
  have hcase : 0 ≤ (c - 2) * (c - 1) := by
    by_cases h1 : c = 0
    · subst h1; decide
    · by_cases h2 : c = 1
      · subst h2; decide
      · exact Int.mul_nonneg (by omega) (by omega)
  omega

/-! ### 2. Intersecting Linear-Hypergraph k-Sum Cauchy-Schwarz Identity -/

/-- Exact square completion for the k-sum Cauchy-Schwarz ceiling on an m-edge
    pairwise-intersecting (r+1)-uniform linear hypergraph (Tr(G) = m*(r+1),
    Tr(G^2) = m*(r+1)^2 + m*(m-1)):
    m * ( (m - k)*s^2 + k*(m*(r+1) - s)^2 - k*(m - k)*(m*(r+1)^2 + m*(m-1)) )
    = m^2 * ( (s - k*(r+1))^2 - k*(m - k)*(m - 1) ). -/
theorem intersecting_cs_square_completion (m r k s : Int) :
    (m - k) * s * s + k * (m * (r + 1) - s) * (m * (r + 1) - s)
      - k * (m - k) * (m * (r + 1) * (r + 1) + m * (m - 1))
    = m * ((s - k * (r + 1)) * (s - k * (r + 1)) - k * (m - k) * (m - 1)) := by
  grind

/-- Exact saturation check on partial Delta^3 (r = 2, m = 4, k = 2):
    k*(m - k)*(m - 1) = 2 * 2 * 3 = 12, giving S_2 = 6 + 2*sqrt(3), S_2 - 4 = 2 + 2*sqrt(3). -/
theorem tetrahedron_cs_radicand :
    2 * (4 - 2) * (4 - 1) = 12 := by
  decide

/-- Strict tetrahedron k = 2 trichotomy inequalities (cleared of radicals):
    5 < 3 + sqrt(5) < 2 + 2*sqrt(3):
    (a) 5 < 3 + sqrt(5) <=> 2^2 < 5;
    (b) 3 + sqrt(5) < 2 + 2*sqrt(3) <=> 1 + sqrt(5) < 2*sqrt(3)
        <=> 6 + 2*sqrt(5) < 12 <=> sqrt(5) < 3 <=> 5 < 9. -/
theorem tetrahedron_k2_trichotomy :
    2 * 2 < 5 ∧ 5 < 3 * 3 := by
  decide

/-! ### 3. Three-Part Seidel Family & Three-Tier Linear-Slope Hierarchy at k = 2 -/

/-- Exact 3-part Seidel (a = b = c = t, m = 3*t, r = 3*t - 2) spectrum trace & sum:
    2*(5*t - 2) + (3*t - 3)*(3*t - 2) + (2*t - 2) = 3*t*(3*t - 1) = m*(r + 1). -/
theorem three_part_seidel_trace (t : Int) :
    2 * (5 * t - 2) + (3 * t - 3) * (3 * t - 2) + (2 * t - 2)
    = 3 * t * (3 * t - 1) := by
  grind

/-- Exact 3-part Seidel excess S_2 - m = 7*t - 4 vs cone bound 2*r + 1 = 6*t - 3:
    3 * (7*t - 4) = 7 * (3*t - 2) + 2, and (7*t - 4) - (6*t - 3) = t - 1 > 0 for t >= 2. -/
theorem three_part_seidel_beats_cone (t : Int) (ht : 2 ≤ t) :
    let r := 3 * t - 2
    3 * (7 * t - 4) = 7 * r + 2 ∧ (7 * t - 4) > 2 * r + 1 := by
  constructor
  · grind
  · omega

/-- Exact U_4 quaternionic blowup (m = 4*t, r = 4*t - 2) trace identity:
    (r + (1 + sqrt3)*t)*2 + (4*t - 4)*r + (r + (1 - sqrt3)*t)*2 = 4*t*(r + 1). -/
theorem u4_blowup_trace (t : Int) :
    let r := 4 * t - 2
    2 * (r + t) + (4 * t - 4) * r + 2 * (r + t) = 4 * t * (r + 1) := by
  grind

/-- Strict three-tier linear-slope hierarchy at k = 2 as r -> infinity:
    2 < 7/3 < (3 + sqrt(3))/2 < 1 + sqrt(2):
    (a) 2 < 7/3 <=> 6 < 7;
    (b) 7/3 < (3 + sqrt(3))/2 <=> 14 < 9 + 3*sqrt(3) <=> 5 < 3*sqrt(3) <=> 25 < 27;
    (c) (3 + sqrt(3))/2 < 1 + sqrt(2) <=> 1 + sqrt(3) < 2*sqrt(2)
        <=> 4 + 2*sqrt(3) < 8 <=> sqrt(3) < 2 <=> 3 < 4. -/
theorem three_tier_slope_hierarchy :
    6 < 7 ∧ 5 * 5 < 9 * 3 ∧ 3 < 2 * 2 := by
  decide

/-! ### 4. Infinite Two-Parameter Sylvester-Bush Hadamard Family W_{4^d} -/

/-- Exact multiplicity sum and trace of the Sylvester-Bush Hadamard blowup
    W_{4^d} (x) J_t - I_{4^d * t} with q = 2^d (so 4^d = q^2, m = q^2 * t, r = q^2 * t - 2,
    k_d = q*(q + 1)/2, l_d = q*(q - 1)/2):
    k_d + l_d = q^2 (cleared by 2: q*(q+1) + q*(q-1) = 2*q^2),
    and trace (cleared by 2):
    q*(q+1)*(r + q*t) + 2*q^2*(t - 1)*r + q*(q-1)*(r - q*t) = 2*q^2*t*(r + 1). -/
theorem bush_hadamard_mult_and_trace (q t : Int) :
    let r := q * q * t - 2
    q * (q + 1) + q * (q - 1) = 2 * q * q
    ∧ q * (q + 1) * (r + q * t) + 2 * q * q * (t - 1) * r + q * (q - 1) * (r - q * t)
      = 2 * q * q * t * (r + 1) := by
  constructor <;> grind

/-- Exact Sylvester-Bush Hadamard excess S_{k_d} - f_r (cleared by 2):
    2 * (k_d*(r + q*t) - q^2*t) = (2*k_d + q - 1)*r + 2*(q - 1),
    where 2*k_d = q*(q + 1) and q^2*t = r + 2.
    In particular, the linear slope in r exceeds the cone-Brouwer slope k_d by (q - 1)/2! -/
theorem bush_hadamard_excess (q t : Int) :
    let r := q * q * t - 2
    let two_kd := q * (q + 1)
    two_kd * (r + q * t) - 2 * (q * q * t) = (two_kd + q - 1) * r + 2 * (q - 1) := by
  grind

/-- For every q >= 2 (i.e. d >= 1) and large enough t, the Sylvester-Bush excess strictly beats
    the simplicial cone-Brouwer bound k_d*r + k_d*(k_d - 1)/2:
    explicitly check the exact margin (cleared by 4):
    4*(S_{k_d} - f_r) - 4*(k_d*r + k_d*(k_d-1)/2) = 2*(q - 1)*(r + 2) - k_d*(k_d - 1)...
    Cleared by 8 with 2*k_d = q*(q+1):
    4*((two_kd + q - 1)*r + 2*(q - 1)) - (4*two_kd*r + two_kd*(two_kd - 2))
    = 4*(q - 1)*(r + 2) - q*(q + 1)*(q*q + q - 2). -/
theorem bush_hadamard_vs_cone_margin (q r : Int) :
    let two_kd := q * (q + 1)
    4 * ((two_kd + q - 1) * r + 2 * (q - 1)) - (4 * two_kd * r + two_kd * (two_kd - 2))
    = 4 * (q - 1) * (r + 2) - q * (q + 1) * (q * q + q - 2) := by
  grind

/-- Exact d = 1 (W_4, q = 2, k_1 = 3) threshold: beats cone bound 3*r + 3 iff r >= 5 (i.e. t >= 2, r = 6)! -/
theorem bush_d1_threshold (t : Int) (ht : 2 ≤ t) :
    let r := 4 * t - 2
    4 * (2 - 1) * (r + 2) > 2 * (2 + 1) * (2 * 2 + 2 - 2) := by
  omega

/-! ### 5. Exact Signed Fano Plane PG(2, 2) Algebraic Certificates -/

/-- Exact algebraic certificate for the signed Fano plane k = 2 cubic P(x) = x^3 - 10*x^2 + 24*x - 8:
    At x = 649/100 (so 2*x - 7 = 5.98 > 5), 100^3 * P(649/100) < 0 while P'(649/100) > 0, P''(649/100) > 0,
    certifying the largest root alpha > 6.49 and hence S_2 - 7 = 2*alpha - 7 > 5.98 > 5! -/
theorem fano_k2_cubic_lower_cert :
    ((649 : Int) * 649 * 649 - 10 * 100 * 649 * 649 + 24 * 10000 * 649 - 8 * 1000000 < 0)
    ∧ ((3 : Int) * 649 * 649 - 20 * 100 * 649 + 24 * 10000 > 0)
    ∧ ((6 : Int) * 649 - 20 * 100 > 0) := by
  decide

/-- Exact algebraic certificate for the signed Fano plane k = 3 winner:
    S_3 - 7 = (7 + sqrt(17) + 4*sqrt(5))/2 > 10 > 9!
    Proof: sqrt(17) > 41/10 (1700 > 1681) and 4*sqrt(5) > 89/10 (8000 > 7921),
    so 7 + sqrt(17) + 4*sqrt(5) > 7 + 4.1 + 8.9 = 20, hence S_3 - 7 > 10 > 9! -/
theorem fano_k3_beats_cone_strictly :
    17 * 100 > 41 * 41 ∧ 16 * 5 * 100 > 89 * 89 ∧ 70 + 41 + 89 = 200 := by
  decide

/-- Exact trace of the signed Fano plane k = 3 spectrum (cleared by 1):
    0 + 9 + 2*6 = 21 = 3 * 7 (sum of roots of lam*(lam^2 - 9*lam + 16)*(lam^2 - 6*lam + 4)^2). -/
theorem fano_k3_trace :
    0 + 9 + 2 * 6 = 3 * 7 := by
  decide

/-- Exact signless projective plane PG(2, q) saturation of lambda_1 = m + r:
    (q + 1)^2 = (q^2 + q + 1) + q. -/
theorem pg2_signless_k1_saturation (q : Int) :
    (q + 1) * (q + 1) = (q * q + q + 1) + q := by
  grind

end SignedSimplicialBrouwer
