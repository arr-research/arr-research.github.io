/-!
# Curved Gauge-Covariant Trickling-Down on Simplicial Complexes:
  Exact Holonomy-Twisted Garland Duality, Breaking Oppenheim's 1/2 Barrier,
  Equiangular Tight Frame Extremality, and Dimensional Contraction

Standalone zero-Mathlib Lean 4.36.0 formalization of 20 universal algebraic and
inductive theorems (over `Int` and `Nat`, zero external dependencies, zero `sorry`)
certifying the reduced polynomial, radical-root, ETF discriminant, dynamical
iteration, and magnetic-tripartite factorization identities underlying Theorems 2.1,
3.1, 4.1, and 5.1 of the manuscript. (Hilbert-space, simplicial-complex, and
spectral operator steps are proved analytically in Layer 3 and certified in zero-float
SymPy over Q(sqrt, i) in Layer 2.)
-/

namespace CurvedGaugeTricklingDown

/-! ## Section 1: Exact Curved Trickling-Down Factorizations & Barrier-Breaking -/

/-- Flat (`kappa = 0`) upper curved quadratic factorization (Oppenheim 2018):
    `(mu - 1)*lam^2 + lam - mu = (lam - 1)*((mu - 1)*lam + mu)` (cleared by `D`). -/
theorem flat_upper_quadratic_factorization (D mu lam : Int) :
    (mu - D) * lam * lam + D * D * lam - D * D * mu
      = (lam - D) * ((mu - D) * lam + D * mu) := by
  grind

/-- Purely frustrated `Z_2` (`kappa = 2`) upper curved quadratic factorization:
    `(1 + nu)*lam^2 + lam - nu = (lam + 1)*((1 + nu)*lam - nu)` (cleared by `D`). -/
theorem z2_frustrated_upper_factorization (D nu lam : Int) :
    (D + nu) * lam * lam + D * D * lam - D * D * nu
      = (lam + D) * ((D + nu) * lam - D * nu) := by
  grind

/-- Purely frustrated `Z_2` upper bound: for `lam > -D` (`lam > -1`),
    `(D + nu)*lam^2 + D^2*lam - D^2*nu <= 0` implies `(D + nu)*lam <= D*nu`,
    i.e., `lam <= nu / (1 + nu)` for every `nu >= 0`. -/
theorem z2_frustrated_upper_bound (D nu lam : Int) (hlam : lam + D > 0)
    (hineq : (D + nu) * lam * lam + D * D * lam - D * D * nu ≤ 0) :
    (D + nu) * lam ≤ D * nu := by
  have hfac := z2_frustrated_upper_factorization D nu lam
  have hprod : (lam + D) * ((D + nu) * lam - D * nu) ≤ 0 := by omega
  if hle : (D + nu) * lam ≤ D * nu then
    exact hle
  else
    have hpos : (D + nu) * lam - D * nu > 0 := by omega
    have hmul : (lam + D) * ((D + nu) * lam - D * nu) > 0 := Int.mul_pos hlam hpos
    omega

/-- Flat (`kappa^+ = 0`) lower curved quadratic factorization:
    `-(nu + 1)*lam^2 + lam + nu = (1 - lam)*((nu + 1)*lam + nu)` (cleared by `D`). -/
theorem flat_lower_quadratic_factorization (D nu lam : Int) :
    -(nu + D) * lam * lam + D * D * lam + D * D * nu
      = (D - lam) * ((nu + D) * lam + D * nu) := by
  grind

/-- Purely frustrated `Z_2` (`kappa^+ = 2`) lower curved quadratic factorization:
    `(1 - mu)*lam^2 + lam + mu = (lam + 1)*((1 - mu)*lam + mu)` (cleared by `D`). -/
theorem z2_frustrated_lower_factorization (D mu lam : Int) :
    (D - mu) * lam * lam + D * D * lam + D * D * mu
      = (lam + D) * ((D - mu) * lam + D * mu) := by
  grind

/-- Universal curved radical root identity (cleared of the common factor `D^2 * m`):
    for any `(D, k, m, r)` with `r^2 = (D - 2*m)^2 + 4*m*k`, the closed-form curved bound
    `lam* = 2*m*D / (D + r)` annihilates `(k + m - D)*lam^2 + D^2*lam - D^2*m = 0`. -/
theorem curved_master_root_identity (D k m r : Int)
    (hr : r * r = (D - 2 * m) * (D - 2 * m) + 4 * m * k) :
    4 * m * (k + m - D) + 2 * D * (D + r) - (D + r) * (D + r) = 0 := by
  have hsq : (D + r) * (D + r) = D * D + 2 * D * r + r * r := by grind
  have hsq2 : (D - 2 * m) * (D - 2 * m) = D * D - 4 * D * m + 4 * m * m := by grind
  rw [hsq, hr, hsq2]
  grind

/-- Strict breaking of Oppenheim's `1/2` barrier: for every `k > 0`, `m > 0`, `r >= 0`
    with `r^2 = (D - 2*m)^2 + 4*m*k`, we have `D + r > 2*m`, i.e., `T_kappa(mu) < 1`. -/
theorem curved_strictly_breaks_half_barrier (D k m r : Int)
    (hk : k > 0) (hm_pos : m > 0) (hr_nonneg : r ≥ 0)
    (hr : r * r = (D - 2 * m) * (D - 2 * m) + 4 * m * k) :
    D + r > 2 * m := by
  if hgt : D + r > 2 * m then
    exact hgt
  else
    have hdiff : (2 * m - D) * (2 * m - D) - r * r = (2 * m - D - r) * (2 * m - D + r) := by
      have h1 : (2 * m - D - r) * (2 * m - D + r) = (2 * m - D) * (2 * m - D) - r * r := by
        rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm r (2 * m - D)]; omega
      omega
    have hnonneg : (2 * m - D - r) * (2 * m - D + r) ≥ 0 :=
      Int.mul_nonneg (by omega) (by omega)
    have hmk : m * k > 0 := Int.mul_pos hm_pos hk
    have h4mk : 4 * m * k = 4 * (m * k) := Int.mul_assoc 4 m k
    have hsq2 : (D - 2 * m) * (D - 2 * m) = (2 * m - D) * (2 * m - D) := by
      have : D - 2 * m = -(2 * m - D) := by omega
      rw [this, Int.neg_mul_neg]
    rw [hsq2, h4mk] at hr
    omega

/-- At `lam = D` (`lam = 1`), the cleared curved quadratic equals `k * D^2 > 0`
    for all `D > 0, k > 0`, ruling out eigenvalue `1` universally. -/
theorem curved_rules_out_eigenvalue_one (D k m : Int) (hD : D > 0) (hk : k > 0) :
    (k + m - D) * D * D + D * D * D - D * D * m = k * D * D ∧ k * D * D > 0 := by
  constructor
  · grind
  · have hD2 : D * D > 0 := Int.mul_pos hD hD
    have hmul : k * (D * D) > 0 := Int.mul_pos hk hD2
    grind

/-! ## Section 2: Universal ETF & SIC-POVM Saturation and Discriminant Collapse -/

/-- Universal ETF/SIC-POVM upper quadratic annihilation: for any integers `(n, rho1, rho2)`
    satisfying `rho1 * rho2 = -(n - 1)` (the cleared integer specialization of the general
    real identity proved in Theorem 3.1(b)), `lam = rho1/(n - 1)` annihilates the upper
    curved quadratic `(kappa + mu - 1)*lam^2 + lam - mu = 0`. -/
theorem etf_universal_exact_saturation_upper (n rho1 rho2 : Int)
    (hprod : rho1 * rho2 = -(n - 1)) :
    let m := n - 1
    let d := n - 2
    (-rho2) * rho1 * rho1 + d * m * rho1 - m * m * rho1 = 0 := by
  have h1 : (-rho2) * rho1 = n - 1 := by grind
  have h2 : (-rho2) * rho1 * rho1 = (n - 1) * rho1 := by rw [h1]
  grind

/-- Universal ETF/SIC-POVM lower quadratic annihilation (for `2 <= r <= n - 2`):
    under `rho1 * rho2 = -(n - 1)`, `lam = rho2/(n - 1)` annihilates the lower
    curved quadratic `(kappa^+ - nu - 1)*lam^2 + lam + nu = 0`. -/
theorem etf_universal_exact_saturation_lower (n rho1 rho2 : Int)
    (hprod : rho1 * rho2 = -(n - 1)) :
    let m := n - 1
    let d := n - 2
    (-rho1) * rho2 * rho2 + d * m * rho2 - m * m * rho2 = 0 := by
  have h1 : (-rho1) * rho2 = n - 1 := by grind
  have h2 : (-rho1) * rho2 * rho2 = (n - 1) * rho2 := by rw [h1]
  grind

/-- Universal ETF discriminant collapse (cleared by `d = n - 2`):
    under `rho1 * rho2 = -(n - 1)`, BOTH the upper curved discriminant
    `((d - 2*rho1)^2 + 4*rho1*(d - rho1 - rho2))` and the lower curved discriminant
    `((d - 2*rho2)^2 + 4*rho2*(d - rho1 - rho2))` collapse identically to `n^2`! -/
theorem etf_universal_discriminant_collapse (n rho1 rho2 : Int)
    (hprod : rho1 * rho2 = -(n - 1)) :
    let d := n - 2
    let k := d - rho1 - rho2
    (d - 2 * rho1) * (d - 2 * rho1) + 4 * rho1 * k = n * n ∧
    (d - 2 * rho2) * (d - 2 * rho2) + 4 * rho2 * k = n * n := by
  have h1 : 4 * rho1 * rho2 = -4 * (n - 1) := by grind
  constructor <;> grind

/-- Exact Oppenheim-barrier crossing criterion for ETFs:
    `mu = rho_1 / (n - 2) >= 1/2` (i.e., `4*(n - 1)*(n - r) >= r*(n - 2)^2`)
    is algebraically equivalent to `r * n^2 <= 4 * n * (n - 1)`, i.e., `r <= 4 - 4/n`. -/
theorem etf_half_barrier_exact_criterion (n r : Int) :
    4 * (n - 1) * (n - r) - r * (n - 2) * (n - 2)
      = 4 * n * (n - 1) - r * n * n := by
  grind

/-! ## Section 3: Exact Fixed-Point Phase Transition & Dimensional Contraction Dynamics -/

/-- Exact fixed-point evaluation of the curved quadratic at `lam = mu`:
    `(kappa + mu - 1)*mu^2 + mu - mu = mu^2 * (kappa + mu - 1)` (cleared by `D`). -/
theorem curved_fixed_point_phase_transition (D k m : Int) :
    (k + m - D) * m * m + D * D * m - D * D * m = m * m * (k + m - D) := by
  grind

/-- Exact inductive `k`-step contraction of `T_2(x) = x / (1 + x)`:
    iterating `(p, q) -> (p, p + q)` `k` times yields `(p, q + k * p)`. -/
def z2Iter (p q : Int) : Nat → Int × Int
  | 0 => (p, q)
  | k + 1 =>
    let (p', q') := z2Iter p q k
    (p', p' + q')

theorem z2_iterated_contraction_formula (p q : Int) (k : Nat) :
    z2Iter p q k = (p, q + (k : Int) * p) := by
  induction k with
  | zero => simp [z2Iter]
  | succ n ih =>
    simp only [z2Iter, ih]
    have hq : p + (q + (n : Int) * p) = q + ((n + 1 : Nat) : Int) * p := by grind
    rw [hq]

/-- Exact `(D - 1)`-step contraction from `(1, 1)` (`mu_0 = 1` on `K_2` links) and
    `(D - 2)`-step contraction from `(1, 2)` (`nu = 1/2` on `K_3` links) both yield
    `(1, D)` (`1 / D`), matching `lambda_max(P^{all-minus}(K_{D+1})) = 1/D` for all `D >= 2`. -/
theorem all_minus_simplex_exact_dimensional_saturation (D : Nat) (hD : D ≥ 2) :
    z2Iter 1 1 (D - 1) = (1, (D : Int)) ∧ z2Iter 1 2 (D - 2) = (1, (D : Int)) := by
  constructor
  · rw [z2_iterated_contraction_formula]
    have h1 : (1 : Int) + ((D - 1 : Nat) : Int) * 1 = (D : Int) := by omega
    rw [h1]
  · rw [z2_iterated_contraction_formula]
    have h2 : (2 : Int) + ((D - 2 : Nat) : Int) * 1 = (D : Int) := by omega
    rw [h2]

/-- Contrast: Oppenheim's flat map `T_0(x) = x / (1 - x)` iterated `k` times
    (`(p, q) -> (p, q - p)`) yields `(p, q - k * p)`, blowing up once `k * p >= q`. -/
def flatIter (p q : Int) : Nat → Int × Int
  | 0 => (p, q)
  | k + 1 =>
    let (p', q') := flatIter p q k
    (p', q' - p')

theorem flat_iterated_explosion_formula (p q : Int) (k : Nat) :
    flatIter p q k = (p, q - (k : Int) * p) := by
  induction k with
  | zero => simp [flatIter]
  | succ n ih =>
    simp only [flatIter, ih]
    have hq : q - (n : Int) * p - p = q - ((n + 1 : Nat) : Int) * p := by grind
    rw [hq]

/-! ## Section 4: Non-Uniform (`sigma > 0`) Exact Saturation & Largest-Root Factorization -/

/-- Exact universal largest-root factorization for Theorem 5.1(c) on magnetic `K_{a,a,a}`
    across `theta in [pi/2, pi]` (`c = cos(theta) <= 0`, homogenized by `D`):
    `(-2*c*lam^2 + D^2*lam + D^2*c)^2 - 4*(D^2 - c^2)*lam^2*(D^2 - lam^2)`
    equals `D^2 * (4*lam^3 - 3*D^2*lam - D^2*c) * (lam - c)` identically! -/
theorem magnetic_tripartite_largest_root_factorization (D c lam : Int) :
    (-2 * c * lam * lam + D * D * lam + D * D * c) *
      (-2 * c * lam * lam + D * D * lam + D * D * c)
      - 4 * (D * D - c * c) * lam * lam * (D * D - lam * lam)
      = D * D * (4 * lam * lam * lam - 3 * D * D * lam - D * D * c) * (lam - c) := by
  have h1 : (-2 * c * lam * lam + D * D * lam + D * D * c) *
      (-2 * c * lam * lam + D * D * lam + D * D * c)
      = 4 * c * c * lam * lam * lam * lam - 4 * D * D * c * lam * lam * lam
        + D * D * (D * D - 4 * c * c) * lam * lam + 2 * D * D * D * D * c * lam
        + D * D * D * D * c * c := by grind
  have h2 : 4 * (D * D - c * c) * lam * lam * (D * D - lam * lam)
      = 4 * D * D * (D * D - c * c) * lam * lam
        - 4 * (D * D - c * c) * lam * lam * lam * lam := by grind
  have h3 : D * D * (4 * lam * lam * lam - 3 * D * D * lam - D * D * c) * (lam - c)
      = 4 * D * D * lam * lam * lam * lam - 4 * D * D * c * lam * lam * lam
        - 3 * D * D * D * D * lam * lam + 2 * D * D * D * D * c * lam
        + D * D * D * D * c * c := by grind
  rw [h1, h2, h3]
  grind

/-- Exact specialization of the non-uniform factorization at `theta = pi/2` (`c = 0`):
    `(D*lam)^2 - 4*lam^2*(D^2 - lam^2) = lam^2 * (4*lam^2 - 3*D^2)`,
    forcing `lam^2 <= 3/4` (saturated identically by `cos(pi/6) = sqrt(3)/2`). -/
theorem nonuniform_pi_over_2_exact_bound (D lam : Int) :
    (D * lam) * (D * lam) - 4 * lam * lam * (D * D - lam * lam)
      = lam * lam * (4 * lam * lam - 3 * D * D) := by
  grind

/-- Exact continuous-arc substitution identity for Theorem 5.1(c): when `c = 4*lam^3 - 3*lam`
    (homogenized: `D^2 * c = 4*lam^3 - 3*D^2*lam`), the LHS of the non-uniform curved inequality
    factors identically as `2*lam*(D^2 - lam^2)*(4*lam^2 - D^2)`. -/
theorem magnetic_tripartite_arc_lhs_factorization (D c lam : Int)
    (hc : D * D * c = 4 * lam * lam * lam - 3 * D * D * lam) :
    -2 * (D * D * c) * lam * lam + D * D * D * D * lam + D * D * (D * D * c)
      = 2 * lam * (D * D - lam * lam) * (4 * lam * lam - D * D) := by
  rw [hc]
  have h1 : 2 * lam * (D * D - lam * lam) * (4 * lam * lam - D * D)
      = -8 * lam * lam * lam * lam * lam + 10 * D * D * lam * lam * lam
        - 2 * D * D * D * D * lam := by grind
  rw [h1]
  grind

/-- Exact local-to-global frustration gap algebra for purely frustrated `Z_2` complexes:
    clearing denominators in `(1 - nu / (1 + nu)) / 2 = 1 / (2 * (1 + nu))` gives
    `2 * (D + nu) - 2 * nu = 2 * D`. -/
theorem frustration_index_z2_cleared_identity (D nu : Int) :
    2 * (D + nu) - 2 * nu = 2 * D := by
  omega

end CurvedGaugeTricklingDown
