/-
Zero-dependency Lean 4.36.0 formalization for ARR-2026-72B3PH7T2B9EFAGT (v2):
  1. Section 2 (Theorem 2.1): Local 13-site anisotropic Hessian obstruction on P_2 (16x barrier / 8x barrier-ray
     spectral floor), exact discrete 2D Laplacian `discLap2D` on grid functions `Int x Int -> Int`,
     universal Ring-1 obstruction on `{alpha + gamma > 0}`, exact sharpness of the isotropic `lambda < 1/2`
     threshold for membership in P_2 (both sufficiency and explicit counterexample at `lambda = 1/2`),
     and explicit witness in P_2 with `lambda_min < -1`.
  2. Section 3 (Theorem 3.1): Extended asymmetric obstruction polytope `P_2^ext` pushing strictly below
     `alpha = -1/2` to `alpha > -1`, automatic trace bound `alpha + gamma > -1`, semi-closed facet inclusion,
     redundancy of `alpha > -1` and `gamma > -1/2` (for `alpha <= -1/2`) on `{alpha + gamma <= 0}`,
     literally 0-axiom kernel certificate of ALL FIVE individual boundary/facet witnesses `W1`-`W5`,
     and universal verification of the continuous family `W5(delta)`.
  3. Section 4 (Theorem 4.1): Exact squared/integer algebraic core of the quantitative non-asymptotic
     straight-segment criterion for both the sharp threshold `M(r) < r^2` (nonempty triangle `T_r`) and the
     half-triangle corollary `M(r) < r^2 / 4`.
  4. Section 5 (Theorem 5.1): General d-dimensional anisotropic Lemma 2 impossibility directly on `Z^d`
     (`Fin d -> Int`) for all `d >= 2`, universal cylindrical Laplacian transfer `discLapD (cylLift i j f) x =
     discLap2D f (x i, x j)` for ALL `d >= 2`, universal d-dimensional cylindrical sharpness of `W1` at `c = 1/4`,
     all-coordinate symmetric barrier impossibility under `8c + 2 eps < 1`, and exact `d`-dimensional axial
     barrier identity `discLapD V x = 2d - 1 - h` for ALL `d >= 2`, `h <= 2d - 2`, and `x in Z^d`.

Compiles under `lean -DwarningAsError=true` with ZERO `sorry`, ZERO warnings, and ZERO external imports.
-/

namespace SandpileSharpHessianExt

private theorem int_sq_nonneg (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -a := by omega
    have hmul : 0 ≤ (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

private theorem int_abs_le_one_of_sq_le_one {a : Int} (h : a * a ≤ 1) : -1 ≤ a ∧ a ≤ 1 := by
  constructor
  · by_cases hlt : a ≤ -2
    · have hge : 2 ≤ -a := by omega
      have hsq : 4 ≤ (-a) * (-a) := Int.mul_le_mul hge hge (by omega) (by omega)
      rw [Int.neg_mul_neg] at hsq
      omega
    · omega
  · by_cases hgt : 2 ≤ a
    · have hsq : 4 ≤ a * a := Int.mul_le_mul hgt hgt (by omega) (by omega)
      omega
    · omega

private theorem int_abs_le_two_of_sq_le_four {a : Int} (h : a * a ≤ 4) : -2 ≤ a ∧ a ≤ 2 := by
  constructor
  · by_cases hlt : a ≤ -3
    · have hge : 3 ≤ -a := by omega
      have hsq : 9 ≤ (-a) * (-a) := Int.mul_le_mul hge hge (by omega) (by omega)
      rw [Int.neg_mul_neg] at hsq
      omega
    · omega
  · by_cases hgt : 3 ≤ a
    · have hsq : 9 ≤ a * a := Int.mul_le_mul hgt hgt (by omega) (by omega)
      omega
    · omega

/-! ## Section 2: Local 2D Anisotropic Obstruction, `discLap2D`, and Sharp Isotropic Threshold -/

/-- Exact 2D discrete lattice Laplacian `(Delta g)(x, y)` on grid functions `Int x Int -> Int`. -/
def discLap2D (g : Int × Int → Int) (p : Int × Int) : Int :=
  g (p.1 + 1, p.2) + g (p.1 - 1, p.2) + g (p.1, p.2 + 1) + g (p.1, p.2 - 1) - 4 * g p

/-- Scaled 2D quadratic obstacle `2 * S * q_{B,b}(x, y) = alpha x^2 + 2 beta x y + gamma y^2 + 2 b1 x + 2 b2 y`. -/
def quadForm2D (α β γ b1 b2 : Int) (p : Int × Int) : Int :=
  α * p.1 * p.1 + 2 * β * p.1 * p.2 + γ * p.2 * p.2 + 2 * b1 * p.1 + 2 * b2 * p.2

/-- Exact 2D discrete Laplacian of any quadratic grid function `quadForm2D alpha beta gamma b1 b2`:
identically equal to `2 * (alpha + gamma)` at every lattice site `(x, y) in Z^2`. -/
theorem discLap2D_quadForm_exact (α β γ b1 b2 : Int) (p : Int × Int) :
    discLap2D (quadForm2D α β γ b1 b2) p = 2 * (α + γ) := by
  rcases p with ⟨x, y⟩
  dsimp only [discLap2D, quadForm2D]
  have h1 : α * (x + 1) * (x + 1) + α * (x - 1) * (x - 1) - 2 * (α * x * x) = 2 * α := by
    have ha : α * (x + 1) * (x + 1) = α * x * x + 2 * (α * x) + α := by
      rw [Int.mul_add α x 1, Int.mul_one, Int.add_mul (α * x) α (x + 1),
          Int.mul_add (α * x) x 1, Int.mul_add α x 1, Int.mul_one]
      omega
    have hb : α * (x - 1) * (x - 1) = α * x * x - 2 * (α * x) + α := by
      rw [Int.mul_sub α x 1, Int.mul_one, Int.sub_mul (α * x) α (x - 1),
          Int.mul_sub (α * x) x 1, Int.mul_sub α x 1, Int.mul_one]
      omega
    omega
  have h2 : γ * (y + 1) * (y + 1) + γ * (y - 1) * (y - 1) - 2 * (γ * y * y) = 2 * γ := by
    have ha : γ * (y + 1) * (y + 1) = γ * y * y + 2 * (γ * y) + γ := by
      rw [Int.mul_add γ y 1, Int.mul_one, Int.add_mul (γ * y) γ (y + 1),
          Int.mul_add (γ * y) y 1, Int.mul_add γ y 1, Int.mul_one]
      omega
    have hb : γ * (y - 1) * (y - 1) = γ * y * y - 2 * (γ * y) + γ := by
      rw [Int.mul_sub γ y 1, Int.mul_one, Int.sub_mul (γ * y) γ (y - 1),
          Int.mul_sub (γ * y) y 1, Int.mul_sub γ y 1, Int.mul_one]
      omega
    omega
  have h3 : 2 * β * (x + 1) * y + 2 * β * (x - 1) * y = 2 * (2 * β * x * y) := by
    rw [Int.mul_add (2 * β) x 1, Int.mul_sub (2 * β) x 1, Int.mul_one,
        Int.add_mul (2 * β * x) (2 * β) y, Int.sub_mul (2 * β * x) (2 * β) y]
    omega
  have h4 : 2 * β * x * (y + 1) + 2 * β * x * (y - 1) = 2 * (2 * β * x * y) := by
    rw [Int.mul_add (2 * β * x) y 1, Int.mul_sub (2 * β * x) y 1, Int.mul_one]
    omega
  have h5 : 2 * b1 * (x + 1) + 2 * b1 * (x - 1) = 2 * (2 * b1 * x) := by
    rw [Int.mul_add (2 * b1) x 1, Int.mul_sub (2 * b1) x 1, Int.mul_one]
    omega
  have h6 : 2 * b2 * (y + 1) + 2 * b2 * (y - 1) = 2 * (2 * b2 * y) := by
    rw [Int.mul_add (2 * b2) y 1, Int.mul_sub (2 * b2) y 1, Int.mul_one]
    omega
  omega

/-- Universal characterization: a 2D quadratic function `quadForm2D` is discrete-superharmonic on all of `Z^2`
if and only if its trace satisfies `alpha + gamma <= 0`. -/
theorem quadForm2D_superharmonic_iff (α β γ b1 b2 : Int) :
    (∀ p : Int × Int, discLap2D (quadForm2D α β γ b1 b2) p ≤ 0) ↔ α + γ ≤ 0 := by
  constructor
  · intro h
    have h0 := h (0, 0)
    rw [discLap2D_quadForm_exact] at h0
    omega
  · intro h p
    rw [discLap2D_quadForm_exact]
    omega

private theorem nonneg_of_gt_neg_two_S {S m : Int} (hS : 1 ≤ S) (hm : -2 * S < 2 * S * m) : 0 ≤ m := by
  by_cases hneg : m ≤ -1
  · have hmul : 2 * S * m ≤ 2 * S * (-1) := Int.mul_le_mul_of_nonneg_left hneg (by omega)
    omega
  · omega

private theorem pos_of_gt_zero_two_S {S m : Int} (hS : 1 ≤ S) (hm : 0 < 2 * S * m) : 1 ≤ m := by
  by_cases hle : m ≤ 0
  · have hmul : 2 * S * m ≤ 2 * S * 0 := Int.mul_le_mul_of_nonneg_left hle (by omega)
    omega
  · omega

/-- Universal Ring-1 obstruction on `{alpha + gamma > 0}` (valid for ANY slope `(b1, b2) in Z^2`):
if `alpha + gamma > 0`, `g(0, 0) = 0`, `discLap2D g (0, 0) <= 0`, and `2 S g >= quadForm2D` on Ring 1,
then no such integer function `g` exists. -/
theorem ring1_trace_pos_impossibility
    (S α β γ b1 b2 : Int) (hS : 1 ≤ S) (htr : 0 < α + γ)
    (g : Int × Int → Int)
    (hg0 : g (0, 0) = 0)
    (hsup0 : discLap2D g (0, 0) ≤ 0)
    (hlb_r1 : ∀ p : Int × Int, p.1 * p.1 + p.2 * p.2 = 1 →
      quadForm2D α β γ b1 b2 p ≤ 2 * S * g p) :
    False := by
  have h10 := hlb_r1 (1, 0) (by decide)
  have hm10 := hlb_r1 (-1, 0) (by decide)
  have h01 := hlb_r1 (0, 1) (by decide)
  have h0m1 := hlb_r1 (0, -1) (by decide)
  dsimp only [quadForm2D] at h10 hm10 h01 h0m1
  dsimp only [discLap2D] at hsup0
  have hsup0' : g (1, 0) + g (-1, 0) + g (0, 1) + g (0, -1) - 4 * g (0, 0) ≤ 0 := hsup0
  have hsum_pos : 0 < 2 * S * (g (1, 0) + g (-1, 0) + g (0, 1) + g (0, -1)) := by
    rw [Int.mul_add, Int.mul_add, Int.mul_add]
    omega
  have hsum_ge1 : 1 ≤ g (1, 0) + g (-1, 0) + g (0, 1) + g (0, -1) :=
    pos_of_gt_zero_two_S hS hsum_pos
  omega

/-- Theorem 2.1 (Local 13-site Anisotropic Obstruction on `P_2`, site-explicit form):
Scale `S >= 1` represents rationals `x / S`, so `b_i in [-1/2, 1/2]` is `2 * |b_i| <= S`, and
`g(x, y) >= (1/2)(alpha x^2 + 2 beta x y + gamma y^2) + b1 x + b2 y` is
`2 S g(x, y) >= alpha x^2 + 2 beta x y + gamma y^2 + 2 b1 x + 2 b2 y`. -/
theorem anisotropic_lemma2_impossibility
    (S α β γ b1 b2 : Int)
    (hS : 1 ≤ S)
    (hb1_lo : -S ≤ 2 * b1) (hb1_hi : 2 * b1 ≤ S)
    (hb2_lo : -S ≤ 2 * b2) (hb2_hi : 2 * b2 ≤ S)
    (h_alpha : -S < 2 * α)
    (h_gamma : -S < 2 * γ)
    (h_diag_plus : -2 * S < α + γ + 2 * β)
    (h_diag_minus : 0 < α + γ - 2 * β)
    (g : Int × Int → Int)
    (hg0 : g (0, 0) = 0)
    (hsup0 : g (1, 0) + g (-1, 0) + g (0, 1) + g (0, -1) ≤ 4 * g (0, 0))
    (hsup10 : g (0, 0) + g (2, 0) + g (1, 1) + g (1, -1) ≤ 4 * g (1, 0))
    (hsupm10 : g (0, 0) + g (-2, 0) + g (-1, 1) + g (-1, -1) ≤ 4 * g (-1, 0))
    (hsup01 : g (0, 0) + g (1, 1) + g (-1, 1) + g (0, 2) ≤ 4 * g (0, 1))
    (hsup0m1 : g (0, 0) + g (1, -1) + g (-1, -1) + g (0, -2) ≤ 4 * g (0, -1))
    (hlb10 : α + 2 * b1 ≤ 2 * S * g (1, 0))
    (hlbm10 : α - 2 * b1 ≤ 2 * S * g (-1, 0))
    (hlb01 : γ + 2 * b2 ≤ 2 * S * g (0, 1))
    (hlb0m1 : γ - 2 * b2 ≤ 2 * S * g (0, -1))
    (hlb1m1 : α - 2 * β + γ + 2 * b1 - 2 * b2 ≤ 2 * S * g (1, -1))
    (hlbm11 : α - 2 * β + γ - 2 * b1 + 2 * b2 ≤ 2 * S * g (-1, 1))
    (hlb11 : α + 2 * β + γ + 2 * b1 + 2 * b2 ≤ 2 * S * g (1, 1))
    (hlbm1m1 : α + 2 * β + γ - 2 * b1 - 2 * b2 ≤ 2 * S * g (-1, -1))
    (hlb20 : 4 * α + 4 * b1 ≤ 2 * S * g (2, 0))
    (hlbm20 : 4 * α - 4 * b1 ≤ 2 * S * g (-2, 0))
    (hlb02 : 4 * γ + 4 * b2 ≤ 2 * S * g (0, 2))
    (hlb0m2 : 4 * γ - 4 * b2 ≤ 2 * S * g (0, -2)) :
    False := by
  have h10_ge : 0 ≤ g (1, 0) := nonneg_of_gt_neg_two_S hS (by omega)
  have hm10_ge : 0 ≤ g (-1, 0) := nonneg_of_gt_neg_two_S hS (by omega)
  have h01_ge : 0 ≤ g (0, 1) := nonneg_of_gt_neg_two_S hS (by omega)
  have h0m1_ge : 0 ≤ g (0, -1) := nonneg_of_gt_neg_two_S hS (by omega)
  have h10_0 : g (1, 0) = 0 := by omega
  have hm10_0 : g (-1, 0) = 0 := by omega
  have h01_0 : g (0, 1) = 0 := by omega
  have h0m1_0 : g (0, -1) = 0 := by omega
  by_cases hdiff : 0 ≤ b1 - b2
  · have hg1m1 : 1 ≤ g (1, -1) := pos_of_gt_zero_two_S hS (by omega)
    by_cases hsum : 0 ≤ b1 + b2
    · have hg20 : 0 ≤ g (2, 0) := nonneg_of_gt_neg_two_S hS (by omega)
      have hg11 : 0 ≤ g (1, 1) := nonneg_of_gt_neg_two_S hS (by omega)
      omega
    · have hg0m2 : 0 ≤ g (0, -2) := nonneg_of_gt_neg_two_S hS (by omega)
      have hgm1m1 : 0 ≤ g (-1, -1) := nonneg_of_gt_neg_two_S hS (by omega)
      omega
  · have hgm11 : 1 ≤ g (-1, 1) := pos_of_gt_zero_two_S hS (by omega)
    by_cases hsum : 0 ≤ b1 + b2
    · have hg02 : 0 ≤ g (0, 2) := nonneg_of_gt_neg_two_S hS (by omega)
      have hg11 : 0 ≤ g (1, 1) := nonneg_of_gt_neg_two_S hS (by omega)
      omega
    · have hgm20 : 0 ≤ g (-2, 0) := nonneg_of_gt_neg_two_S hS (by omega)
      have hgm1m1 : 0 ≤ g (-1, -1) := nonneg_of_gt_neg_two_S hS (by omega)
      omega

/-- Theorem 2.1 (Universal grid-function formulation via `discLap2D` and `quadForm2D`):
for any grid function `g : Int x Int -> Int` that is discrete-superharmonic on `{|p|^2 <= 1}`
with `g(0, 0) = 0` and dominates `quadForm2D` on `{|p|^2 <= 4}`, no such `g` exists when `(alpha, beta, gamma) in P_2`. -/
theorem anisotropic_lemma2_impossibility_discLap2D
    (S α β γ b1 b2 : Int)
    (hS : 1 ≤ S)
    (hb1_lo : -S ≤ 2 * b1) (hb1_hi : 2 * b1 ≤ S)
    (hb2_lo : -S ≤ 2 * b2) (hb2_hi : 2 * b2 ≤ S)
    (h_alpha : -S < 2 * α)
    (h_gamma : -S < 2 * γ)
    (h_diag_plus : -2 * S < α + γ + 2 * β)
    (h_diag_minus : 0 < α + γ - 2 * β)
    (g : Int × Int → Int)
    (hg0 : g (0, 0) = 0)
    (hsup : ∀ p : Int × Int, p.1 * p.1 + p.2 * p.2 ≤ 1 → discLap2D g p ≤ 0)
    (hlb : ∀ p : Int × Int, p.1 * p.1 + p.2 * p.2 ≤ 4 → quadForm2D α β γ b1 b2 p ≤ 2 * S * g p) :
    False := by
  have ha01 : (0 : Int) + 1 = 1 := rfl
  have hs01 : (0 : Int) - 1 = -1 := rfl
  have ha11 : (1 : Int) + 1 = 2 := rfl
  have hs11 : (1 : Int) - 1 = 0 := rfl
  have ham11 : (-1 : Int) + 1 = 0 := rfl
  have hsm11 : (-1 : Int) - 1 = -2 := rfl
  have hs0 : g (1, 0) + g (-1, 0) + g (0, 1) + g (0, -1) ≤ 4 * g (0, 0) := by
    have h := hsup (0, 0) (by decide); dsimp only [discLap2D] at h; rw [ha01, hs01] at h; omega
  have hs10 : g (0, 0) + g (2, 0) + g (1, 1) + g (1, -1) ≤ 4 * g (1, 0) := by
    have h := hsup (1, 0) (by decide); dsimp only [discLap2D] at h; rw [ha11, hs11, ha01, hs01] at h; omega
  have hsm10 : g (0, 0) + g (-2, 0) + g (-1, 1) + g (-1, -1) ≤ 4 * g (-1, 0) := by
    have h := hsup (-1, 0) (by decide); dsimp only [discLap2D] at h; rw [ham11, hsm11, ha01, hs01] at h; omega
  have hs01_ : g (0, 0) + g (1, 1) + g (-1, 1) + g (0, 2) ≤ 4 * g (0, 1) := by
    have h := hsup (0, 1) (by decide); dsimp only [discLap2D] at h; rw [ha01, hs01, ha11, hs11] at h; omega
  have hs0m1 : g (0, 0) + g (1, -1) + g (-1, -1) + g (0, -2) ≤ 4 * g (0, -1) := by
    have h := hsup (0, -1) (by decide); dsimp only [discLap2D] at h; rw [ha01, hs01, ham11, hsm11] at h; omega
  have q10 : α + 2 * b1 ≤ 2 * S * g (1, 0) := by
    have h := hlb (1, 0) (by decide); dsimp only [quadForm2D] at h; omega
  have qm10 : α - 2 * b1 ≤ 2 * S * g (-1, 0) := by
    have h := hlb (-1, 0) (by decide); dsimp only [quadForm2D] at h; omega
  have q01 : γ + 2 * b2 ≤ 2 * S * g (0, 1) := by
    have h := hlb (0, 1) (by decide); dsimp only [quadForm2D] at h; omega
  have q0m1 : γ - 2 * b2 ≤ 2 * S * g (0, -1) := by
    have h := hlb (0, -1) (by decide); dsimp only [quadForm2D] at h; omega
  have q1m1 : α - 2 * β + γ + 2 * b1 - 2 * b2 ≤ 2 * S * g (1, -1) := by
    have h := hlb (1, -1) (by decide); dsimp only [quadForm2D] at h; omega
  have qm11 : α - 2 * β + γ - 2 * b1 + 2 * b2 ≤ 2 * S * g (-1, 1) := by
    have h := hlb (-1, 1) (by decide); dsimp only [quadForm2D] at h; omega
  have q11 : α + 2 * β + γ + 2 * b1 + 2 * b2 ≤ 2 * S * g (1, 1) := by
    have h := hlb (1, 1) (by decide); dsimp only [quadForm2D] at h; omega
  have qm1m1 : α + 2 * β + γ - 2 * b1 - 2 * b2 ≤ 2 * S * g (-1, -1) := by
    have h := hlb (-1, -1) (by decide); dsimp only [quadForm2D] at h; omega
  have q20 : 4 * α + 4 * b1 ≤ 2 * S * g (2, 0) := by
    have h := hlb (2, 0) (by decide); dsimp only [quadForm2D] at h; omega
  have qm20 : 4 * α - 4 * b1 ≤ 2 * S * g (-2, 0) := by
    have h := hlb (-2, 0) (by decide); dsimp only [quadForm2D] at h; omega
  have q02 : 4 * γ + 4 * b2 ≤ 2 * S * g (0, 2) := by
    have h := hlb (0, 2) (by decide); dsimp only [quadForm2D] at h; omega
  have q0m2 : 4 * γ - 4 * b2 ≤ 2 * S * g (0, -2) := by
    have h := hlb (0, -2) (by decide); dsimp only [quadForm2D] at h; omega
  exact anisotropic_lemma2_impossibility S α β γ b1 b2 hS hb1_lo hb1_hi hb2_lo hb2_hi
    h_alpha h_gamma h_diag_plus h_diag_minus g hg0
    hs0 hs10 hsm10 hs01_ hs0m1 q10 qm10 q01 q0m1 q1m1 qm11 q11 qm1m1 q20 qm20 q02 q0m2

/-- Theorem 2.1(ii) (16x barrier / 8x barrier-ray spectral admissibility for Kalinin's family):
`4 c + eps < S` (i.e. `c < 1/4` and barrier-ray minimum eigenvalue `-4c - eps > -1`) implies all four `P_2` conditions. -/
theorem kalinin_barrier_16x_admissible
    (S c ε : Int) (hε : 0 < ε) (h4c : 4 * c + ε < S) :
    let α := -2 * c
    let β := -2 * c - ε
    let γ := -2 * c
    (-S < 2 * α) ∧ (-S < 2 * γ) ∧ (-2 * S < α + γ + 2 * β) ∧ (0 < α + γ - 2 * β) :=
  ⟨by omega, by omega, by omega, by omega⟩

/-- Theorem 2.1(iii) (Exact sharpness of the isotropic `lambda < 1/2` threshold for membership in `P_2`):
Part 1 (Sufficiency): If `2 * lam < S` (`lam < 1/2`) and `B = (alpha, beta, gamma)` satisfies the universal
isotropic lower bound `v^T B v >= -lam ||v||^2` for all `v in Z^2` together with `(1,-1) B (1,-1)^T > 0`,
then `B in P_2`.
Part 2 (Sharpness at `lambda = 1/2`): For every even scale `S = 2 * k` (`k >= 1`, `lam = k`, so `2 * lam = S`),
the diagonal matrix `B = diag(-1/2, 1)` (`alpha = -k, beta = 0, gamma = 2 * k`) satisfies `v^T B v >= -lam ||v||^2`
for all `v in Z^2` and `(1,-1) B (1,-1)^T > 0`, yet violates `alpha > -1/2` (`B notin P_2`). -/
theorem isotropic_p2_threshold_sharp :
    (∀ (S lam α β γ : Int), 1 ≤ S → 2 * lam < S →
      (∀ v1 v2 : Int, -lam * (v1 * v1 + v2 * v2) ≤ α * v1 * v1 + 2 * β * v1 * v2 + γ * v2 * v2) →
      0 < α + γ - 2 * β →
      (-S < 2 * α) ∧ (-S < 2 * γ) ∧ (-2 * S < α + γ + 2 * β) ∧ (0 < α + γ - 2 * β)) ∧
    (∀ (k : Int), 1 ≤ k →
      let S := 2 * k
      let lam := k
      let α := -k
      let β : Int := 0
      let γ := 2 * k
      (2 * lam = S) ∧
      (∀ v1 v2 : Int, -lam * (v1 * v1 + v2 * v2) ≤ α * v1 * v1 + 2 * β * v1 * v2 + γ * v2 * v2) ∧
      (0 < α + γ - 2 * β) ∧
      ¬(-S < 2 * α)) := by
  constructor
  · intro S lam α β γ hS hlam hiso hdiff
    have h10 := hiso 1 0
    have h01 := hiso 0 1
    have h11 := hiso 1 1
    refine ⟨by omega, by omega, by omega, hdiff⟩
  · intro k hk
    refine ⟨by omega, ?_, by omega, by omega⟩
    intro v1 v2
    have hsq : 0 ≤ v2 * v2 := int_sq_nonneg v2
    have h3k : 0 ≤ 3 * k * (v2 * v2) := Int.mul_nonneg (by omega) hsq
    have h1 : -k * (v1 * v1 + v2 * v2) = (-k) * (v1 * v1) + (-k) * (v2 * v2) := Int.mul_add (-k) _ _
    have h2 : (-k) * (v1 * v1) = -k * v1 * v1 := (Int.mul_assoc (-k) v1 v1).symm
    have h3 : (2 * k) * (v2 * v2) = 2 * k * v2 * v2 := (Int.mul_assoc (2 * k) v2 v2).symm
    have h4 : (2 * k) * (v2 * v2) - (-k) * (v2 * v2) = 3 * k * (v2 * v2) := by
      have ha : (2 * k) * (v2 * v2) + k * (v2 * v2) = (2 * k + k) * (v2 * v2) :=
        (Int.add_mul (2 * k) k (v2 * v2)).symm
      have hb : (-k) * (v2 * v2) = -(k * (v2 * v2)) := Int.neg_mul k (v2 * v2)
      have hc : 2 * k + k = 3 * k := by omega
      rw [hc] at ha
      omega
    omega

/-- Explicit witness that `P_2` contains anisotropic matrices with `lambda_min < -1`:
at scale `S = 2`, `B = [[0, -5/2], [-5/2, 4]]` (`alpha = 0, beta = -5, gamma = 8`) lies strictly inside `P_2`,
yet at `v = (2, 1)` its Rayleigh quotient obeys `v^T B v = -6 < -5 = -||v||^2`, proving `lambda_min(B) < -1`. -/
theorem p2_contains_lambda_min_below_neg_one :
    let S : Int := 2
    let α : Int := 0
    let β : Int := -5
    let γ : Int := 8
    (-S < 2 * α) ∧ (-S < 2 * γ) ∧ (-2 * S < α + γ + 2 * β) ∧ (0 < α + γ - 2 * β) ∧
    (α * 2 * 2 + 2 * β * 2 * 1 + γ * 1 * 1 < -S * (2 * 2 + 1 * 1)) := by
  decide

/-! ## Section 3: Extended Asymmetric Obstruction Polytope `P_2^ext` and Five-Facet Unimprovability -/

/-- Theorem 3.1(ii) (Extended Asymmetric Obstruction Polytope `P_2^{ext, alpha}`):
The local 13-site discrete Hessian obstruction extends strictly below `alpha = -1/2` all the way to `alpha > -1`
whenever `gamma > -1/2`, `alpha + gamma + 2 beta > -2`, `alpha + gamma - 2 beta > 0`,
`3 alpha + gamma - 2 beta > -1`, and `3 alpha + gamma + 2 beta >= -3`.
In particular, the entire semi-closed boundary facet `alpha = -1/2` (and symmetrically `gamma = -1/2`)
remains unconditionally obstructed (admits no integer superharmonic function `g`). -/
theorem extended_asymmetric_polytope_impossibility
    (S α β γ b1 b2 : Int)
    (hS : 1 ≤ S)
    (hb1_lo : -S ≤ 2 * b1) (hb1_hi : 2 * b1 ≤ S)
    (hb2_lo : -S ≤ 2 * b2) (hb2_hi : 2 * b2 ≤ S)
    (h_alpha_gt_m1 : -S < α)
    (h_gamma : -S < 2 * γ)
    (h_diag_plus : -2 * S < α + γ + 2 * β)
    (h_diag_minus : 0 < α + γ - 2 * β)
    (h_ext_minus : -S < 3 * α + γ - 2 * β)
    (h_ext_plus : -3 * S ≤ 3 * α + γ + 2 * β)
    (g : Int × Int → Int)
    (hg0 : g (0, 0) = 0)
    (hsup0 : g (1, 0) + g (-1, 0) + g (0, 1) + g (0, -1) ≤ 4 * g (0, 0))
    (hsup10 : g (0, 0) + g (2, 0) + g (1, 1) + g (1, -1) ≤ 4 * g (1, 0))
    (hsupm10 : g (0, 0) + g (-2, 0) + g (-1, 1) + g (-1, -1) ≤ 4 * g (-1, 0))
    (hsup01 : g (0, 0) + g (1, 1) + g (-1, 1) + g (0, 2) ≤ 4 * g (0, 1))
    (hsup0m1 : g (0, 0) + g (1, -1) + g (-1, -1) + g (0, -2) ≤ 4 * g (0, -1))
    (hlb10 : α + 2 * b1 ≤ 2 * S * g (1, 0))
    (hlbm10 : α - 2 * b1 ≤ 2 * S * g (-1, 0))
    (hlb01 : γ + 2 * b2 ≤ 2 * S * g (0, 1))
    (hlb0m1 : γ - 2 * b2 ≤ 2 * S * g (0, -1))
    (hlb1m1 : α - 2 * β + γ + 2 * b1 - 2 * b2 ≤ 2 * S * g (1, -1))
    (hlbm11 : α - 2 * β + γ - 2 * b1 + 2 * b2 ≤ 2 * S * g (-1, 1))
    (hlb11 : α + 2 * β + γ + 2 * b1 + 2 * b2 ≤ 2 * S * g (1, 1))
    (hlbm1m1 : α + 2 * β + γ - 2 * b1 - 2 * b2 ≤ 2 * S * g (-1, -1))
    (hlb20 : 4 * α + 4 * b1 ≤ 2 * S * g (2, 0))
    (hlbm20 : 4 * α - 4 * b1 ≤ 2 * S * g (-2, 0))
    (hlb02 : 4 * γ + 4 * b2 ≤ 2 * S * g (0, 2))
    (hlb0m2 : 4 * γ - 4 * b2 ≤ 2 * S * g (0, -2)) :
    False := by
  have h10_ge : 0 ≤ g (1, 0) := nonneg_of_gt_neg_two_S hS (by omega)
  have hm10_ge : 0 ≤ g (-1, 0) := nonneg_of_gt_neg_two_S hS (by omega)
  have h01_ge : 0 ≤ g (0, 1) := nonneg_of_gt_neg_two_S hS (by omega)
  have h0m1_ge : 0 ≤ g (0, -1) := nonneg_of_gt_neg_two_S hS (by omega)
  have h10_0 : g (1, 0) = 0 := by omega
  have hm10_0 : g (-1, 0) = 0 := by omega
  have h01_0 : g (0, 1) = 0 := by omega
  have h0m1_0 : g (0, -1) = 0 := by omega
  by_cases hdiff : 0 ≤ b1 - b2
  · have hg1m1 : 1 ≤ g (1, -1) := pos_of_gt_zero_two_S hS (by omega)
    by_cases hsum : 0 ≤ b1 + b2
    · have hg11 : 0 ≤ g (1, 1) := nonneg_of_gt_neg_two_S hS (by omega)
      by_cases h20 : -2 * S < 4 * α + 4 * b1
      · have hg20 : 0 ≤ g (2, 0) := nonneg_of_gt_neg_two_S hS (by omega)
        omega
      · by_cases hb2 : 0 ≤ b2
        · have hgm11 : 1 ≤ g (-1, 1) := pos_of_gt_zero_two_S hS (by omega)
          have hg02 : 0 ≤ g (0, 2) := nonneg_of_gt_neg_two_S hS (by omega)
          omega
        · have hgm1m1 : 0 ≤ g (-1, -1) := nonneg_of_gt_neg_two_S hS (by omega)
          have hg0m2 : 0 ≤ g (0, -2) := nonneg_of_gt_neg_two_S hS (by omega)
          omega
    · have hg0m2 : 0 ≤ g (0, -2) := nonneg_of_gt_neg_two_S hS (by omega)
      have hgm1m1 : 0 ≤ g (-1, -1) := nonneg_of_gt_neg_two_S hS (by omega)
      omega
  · have hgm11 : 1 ≤ g (-1, 1) := pos_of_gt_zero_two_S hS (by omega)
    by_cases hsum : 0 ≤ b1 + b2
    · have hg02 : 0 ≤ g (0, 2) := nonneg_of_gt_neg_two_S hS (by omega)
      have hg11 : 0 ≤ g (1, 1) := nonneg_of_gt_neg_two_S hS (by omega)
      omega
    · have hgm1m1 : 0 ≤ g (-1, -1) := nonneg_of_gt_neg_two_S hS (by omega)
      by_cases hm20 : -2 * S < 4 * α - 4 * b1
      · have hgm20 : 0 ≤ g (-2, 0) := nonneg_of_gt_neg_two_S hS (by omega)
        omega
      · by_cases hb2 : b2 ≤ 0
        · have hg1m1 : 1 ≤ g (1, -1) := pos_of_gt_zero_two_S hS (by omega)
          have hg0m2 : 0 ≤ g (0, -2) := nonneg_of_gt_neg_two_S hS (by omega)
          omega
        · have hg11 : 0 ≤ g (1, 1) := nonneg_of_gt_neg_two_S hS (by omega)
          have hg02 : 0 ≤ g (0, 2) := nonneg_of_gt_neg_two_S hS (by omega)
          omega

/-- Theorem 3.1(i) (Automatic trace bound & closed-facet inclusion):
(1) `alpha + gamma + 2 beta > -2` and `alpha + gamma - 2 beta > 0` automatically imply `alpha + gamma > -1`
    (so at most one of `alpha, gamma` can ever be `<= -1/2`, and on the symmetric slice `alpha = gamma`
    the bound `alpha = gamma > -1/2` is redundant).
(2) On the boundary facet `alpha = -1/2` (`2 * alpha = -S`), `gamma > -1/2` and the two diagonal bounds
    automatically satisfy ALL six hypotheses of `extended_asymmetric_polytope_impossibility`. -/
theorem trace_bound_and_closed_facet_inclusion
    (S α β γ : Int) (hS : 1 ≤ S)
    (h_diag_plus : -2 * S < α + γ + 2 * β)
    (h_diag_minus : 0 < α + γ - 2 * β) :
    (-S < α + γ) ∧
    (2 * α = -S → (-S < α) ∧ (-S < 3 * α + γ - 2 * β) ∧ (-3 * S ≤ 3 * α + γ + 2 * β)) := by
  refine ⟨by omega, ?_⟩
  intro hfac
  exact ⟨by omega, by omega, by omega⟩

/-- Facet bookkeeping on the nontrivial half-space `{alpha + gamma <= 0}`:
from `3 alpha + gamma - 2 beta > -1` and `3 alpha + gamma + 2 beta >= -3` alone, both `alpha > -1`
(on `{alpha + gamma <= 0}`) and `gamma > -1/2` (whenever `alpha <= -1/2`) follow automatically,
leaving exactly four active outer boundary facets of `P_2^{ext, alpha} cap {alpha + gamma <= 0}`. -/
theorem pext_active_facets_on_nonpos_trace
    (S α β γ : Int)
    (h_tr : α + γ ≤ 0)
    (h_ext_minus : -S < 3 * α + γ - 2 * β)
    (h_ext_plus : -3 * S ≤ 3 * α + γ + 2 * β) :
    (-S < α) ∧ (2 * α ≤ -S → -S < 2 * γ) := by
  refine ⟨by omega, ?_⟩
  intro ha
  omega

/-- Exact pure-`Int` verifier for a superharmonic counterexample witness on the 13 sites of `|z| <= 2`. -/
def ball2Sites : List (Int × Int) :=
  [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1),
   (1, -1), (-1, 1), (1, 1), (-1, -1),
   (2, 0), (-2, 0), (0, 2), (0, -2)]

def ball1Sites : List (Int × Int) :=
  [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]

def intLe (a b : Int) : Bool :=
  match b - a with
  | Int.ofNat _ => true
  | Int.negSucc _ => false

def intEq (a b : Int) : Bool :=
  intLe a b && intLe b a

def checkWitness2D (S α β γ b1 b2 : Int) (g : Int → Int → Int) : Bool :=
  intLe 1 S &&
  intLe (-S) (2 * b1) && intLe (2 * b1) S &&
  intLe (-S) (2 * b2) && intLe (2 * b2) S &&
  intEq (g 0 0) 0 &&
  ball1Sites.all (fun (x, y) =>
    intLe (g (x + 1) y + g (x - 1) y + g x (y + 1) + g x (y - 1)) (4 * g x y)) &&
  ball2Sites.all (fun (x, y) =>
    intLe (α * x * x + 2 * β * x * y + γ * y * y + 2 * b1 * x + 2 * b2 * y) (2 * S * g x y))

-- W1: Kalinin barrier critical point c = 1/4, eps = 1/8 (S = 8, alpha = gamma = -4, beta = -5, b = (0, 0))
def gW1 (x y : Int) : Int :=
  if (intEq x 1 && intEq y (-1)) || (intEq x (-1) && intEq y 1) then 1
  else if (intEq x 1 && intEq y 1) || (intEq x (-1) && intEq y (-1)) ||
          (intEq x 2 && intEq y 0) || (intEq x (-2) && intEq y 0) ||
          (intEq x 0 && intEq y 2) || (intEq x 0 && intEq y (-2)) then -1
  else 0

-- W2: Facet alpha + gamma + 2 beta = -2 ONLY fails (S = 4, alpha = gamma = -1, beta = -3, b = (0, 0))
-- Literally discrete HARMONIC (Delta g == 0 on all 5 sites of |z| <= 1)!
def gW2 (x y : Int) : Int :=
  if (intEq x 1 && intEq y (-1)) || (intEq x (-1) && intEq y 1) then 1
  else if (intEq x 1 && intEq y 1) || (intEq x (-1) && intEq y (-1)) then -1
  else 0

-- W3: Facet alpha + gamma - 2 beta = 0 ONLY fails (S = 4, alpha = beta = gamma = -1, b = (0, 0))
def gW3 (_ _ : Int) : Int := 0

-- W4: Facet 3 alpha + gamma - 2 beta = -1 ONLY fails
-- (S = 8, alpha = -5, beta = -4, gamma = -1, b = (1, 0))
def gW4 (x y : Int) : Int :=
  if intEq x 1 && intEq y (-1) then 1
  else if (intEq x 2 && intEq y 0) || (intEq x (-2) && intEq y 0) || (intEq x (-1) && intEq y (-1)) then -1
  else 0

-- W5: Facet 3 alpha + gamma + 2 beta >= -3 ONLY fails
-- (S = 16, alpha = -10, beta = -9, gamma = -3, b = (2, -1))
def gW5 (x y : Int) : Int :=
  if intEq x 1 && intEq y (-1) then 1
  else if (intEq x 2 && intEq y 0) || (intEq x (-2) && intEq y 0) || (intEq x (-1) && intEq y (-1)) then -1
  else 0

def checkAllFiveFacetWitnesses : Bool :=
  -- W1: c = 1/4, eps = 1/8
  checkWitness2D 8 (-4) (-5) (-4) 0 0 gW1 &&
  -- W2: alpha + gamma + 2 beta = -2 (all other 5 inequalities of P_2^ext strictly satisfied + Delta g == 0)
  checkWitness2D 4 (-1) (-3) (-1) 0 0 gW2 &&
  ball1Sites.all (fun (x, y) =>
    intEq (gW2 (x + 1) y + gW2 (x - 1) y + gW2 x (y + 1) + gW2 x (y - 1)) (4 * gW2 x y)) &&
  -- W3: alpha + gamma - 2 beta = 0 (all other 5 inequalities strictly satisfied)
  checkWitness2D 4 (-1) (-1) (-1) 0 0 gW3 &&
  -- W4: 3 alpha + gamma - 2 beta = -1 (all other 5 inequalities satisfied)
  checkWitness2D 8 (-5) (-4) (-1) 1 0 gW4 &&
  -- W5: 3 alpha + gamma + 2 beta = -51/16 < -3 (all other 5 inequalities strictly satisfied)
  checkWitness2D 16 (-10) (-9) (-3) 2 (-1) gW5

/-- Theorem 3.1(iii) (Literally 0-axiom kernel certificate verifying all five boundary/facet witnesses `W1`-`W5`). -/
theorem all_five_boundary_facet_witnesses_cert :
    checkAllFiveFacetWitnesses = true := rfl

/-- Universal verification of the continuous 1-parameter family `W5(delta)` for every `0 < delta < 1/12`
(scaled by `S = 8 * K` with `0 < 3 * d < 2 * K`, i.e., `delta = d / (8 * K) < 1/12`):
proves that `gW5` satisfies all 13 site lower bounds `quadForm2D <= 2 S gW5`, all 5 superharmonicity
conditions `discLap2D gW5 <= 0`, all 5 remaining inequalities of `P_2^{ext, alpha}` STRICTLY,
and `3 alpha + gamma + 2 beta = -3 S - 3 d < -3 S` (approaching `-3^-` as `delta -> 0^+`). -/
theorem w5_continuous_family_admissible
    (K d : Int) (hK : 1 ≤ K) (hd_pos : 0 < d) (hd_hi : 3 * d < 2 * K) :
    let S := 8 * K
    let α := -5 * K
    let β := -4 * K - d
    let γ := -K - d
    let b1 := K
    let b2 := -d
    let g : Int × Int → Int := fun p => gW5 p.1 p.2
    -- All five other inequalities of P_2^{ext, alpha} hold strictly, while 3a+g+2b < -3S:
    (-S < α) ∧ (-S < 2 * γ) ∧ (-2 * S < α + γ + 2 * β) ∧ (0 < α + γ - 2 * β) ∧
    (-S < 3 * α + γ - 2 * β) ∧ (3 * α + γ + 2 * β < -3 * S) ∧
    -- Slope in [-1/2, 1/2]^2 and g(0,0) = 0:
    (-S ≤ 2 * b1) ∧ (2 * b1 ≤ S) ∧ (-S ≤ 2 * b2) ∧ (2 * b2 ≤ S) ∧ (g (0, 0) = 0) ∧
    -- Superharmonic on all 5 sites of |p|^2 <= 1:
    (discLap2D g (0, 0) ≤ 0 ∧ discLap2D g (1, 0) ≤ 0 ∧ discLap2D g (-1, 0) ≤ 0 ∧
     discLap2D g (0, 1) ≤ 0 ∧ discLap2D g (0, -1) ≤ 0) ∧
    -- Quadratic lower bound at all 13 sites of |p|^2 <= 4:
    (quadForm2D α β γ b1 b2 (0, 0) ≤ 2 * S * g (0, 0) ∧
     quadForm2D α β γ b1 b2 (1, 0) ≤ 2 * S * g (1, 0) ∧
     quadForm2D α β γ b1 b2 (-1, 0) ≤ 2 * S * g (-1, 0) ∧
     quadForm2D α β γ b1 b2 (0, 1) ≤ 2 * S * g (0, 1) ∧
     quadForm2D α β γ b1 b2 (0, -1) ≤ 2 * S * g (0, -1) ∧
     quadForm2D α β γ b1 b2 (1, -1) ≤ 2 * S * g (1, -1) ∧
     quadForm2D α β γ b1 b2 (-1, 1) ≤ 2 * S * g (-1, 1) ∧
     quadForm2D α β γ b1 b2 (1, 1) ≤ 2 * S * g (1, 1) ∧
     quadForm2D α β γ b1 b2 (-1, -1) ≤ 2 * S * g (-1, -1) ∧
     quadForm2D α β γ b1 b2 (2, 0) ≤ 2 * S * g (2, 0) ∧
     quadForm2D α β γ b1 b2 (-2, 0) ≤ 2 * S * g (-2, 0) ∧
     quadForm2D α β γ b1 b2 (0, 2) ≤ 2 * S * g (0, 2) ∧
     quadForm2D α β γ b1 b2 (0, -2) ≤ 2 * S * g (0, -2)) := by
  have v00 : gW5 0 0 = 0 := rfl
  have v10 : gW5 1 0 = 0 := rfl
  have vm10 : gW5 (-1) 0 = 0 := rfl
  have v01 : gW5 0 1 = 0 := rfl
  have v0m1 : gW5 0 (-1) = 0 := rfl
  have v1m1 : gW5 1 (-1) = 1 := rfl
  have vm11 : gW5 (-1) 1 = 0 := rfl
  have v11 : gW5 1 1 = 0 := rfl
  have vm1m1 : gW5 (-1) (-1) = -1 := rfl
  have v20 : gW5 2 0 = -1 := rfl
  have vm20 : gW5 (-2) 0 = -1 := rfl
  have v02 : gW5 0 2 = 0 := rfl
  have v0m2 : gW5 0 (-2) = 0 := rfl
  refine ⟨by omega, by omega, by omega, by omega, by omega, by omega,
          by omega, by omega, by omega, by omega, by decide,
          ⟨by decide, by decide, by decide, by decide, by decide⟩,
          ⟨by dsimp only [quadForm2D]; rw [v00]; omega,
           by dsimp only [quadForm2D]; rw [v10]; omega,
           by dsimp only [quadForm2D]; rw [vm10]; omega,
           by dsimp only [quadForm2D]; rw [v01]; omega,
           by dsimp only [quadForm2D]; rw [v0m1]; omega,
           by dsimp only [quadForm2D]; rw [v1m1]; omega,
           by dsimp only [quadForm2D]; rw [vm11]; omega,
           by dsimp only [quadForm2D]; rw [v11]; omega,
           by dsimp only [quadForm2D]; rw [vm1m1]; omega,
           by dsimp only [quadForm2D]; rw [v20]; omega,
           by dsimp only [quadForm2D]; rw [vm20]; omega,
           by dsimp only [quadForm2D]; rw [v02]; omega,
           by dsimp only [quadForm2D]; rw [v0m2]; omega⟩⟩

/-! ## Section 4: Exact Algebraic Core of Theorem 4.1 (`M(r) < r^2` & `M(r) < r^2 / 4`) -/

/-- Theorem 4.1 (Exact squared/rational algebraic core for both `M(r) < r^2` and `M(r) < r^2 / 4`):
1. Sharp threshold `M < r^2` yields a strictly positive triangle altitude `s = 1 > 0` (at refined scale `K = 2 r`)
   satisfying `4 * M' < (2 * r' - s)^2` (proving non-emptiness of `T_r = {d > 0, y > 0, d + y <= 2r - 2 sqrt(M)}`).
2. Half-triangle corollary `4 * M < r^2` (`M < r^2 / 4`) implies `4 * M < (2 * r - s)^2` for EVERY `0 < s <= r`
   (proving `T_r` contains the entire half-triangle `{d > 0, y > 0, d + y <= r}`).
3. For ANY `r, s, M` with `0 < s < 2 r` and `4 * M < (2 * r - s)^2`, there exist exact integer parameters
   `S >= 1, c > 0, eps > 0` with `4 c + eps < S` (so `B_{c,eps} in P_2`) and `S * M < c * (2 r - s)^2`,
   such that the barrier `P_s(d, y) = -c (d + y - s)^2 - eps d y` is `<= 0` on both axes `d = 0` and `y = 0`,
   and strictly `< -S * M` everywhere on the hypotenuse `d >= 0, y >= 0, d + y = 2 r`. -/
theorem quantitative_barrier_triangle_exact :
    -- (1) Sharp threshold M < r^2 implies nonempty triangle (at scale K = 2*r, s = 1 > 0):
    (∀ (r M : Int), 1 ≤ r → 0 ≤ M → M < r * r →
      let r' := 2 * r * r
      let M' := 4 * r * r * M
      0 < 2 * r' - 1 ∧ 4 * M' < (2 * r' - 1) * (2 * r' - 1)) ∧
    -- (2) Strengthened threshold M < r^2 / 4 implies half-triangle containment for all 0 < s <= r:
    (∀ (r M s : Int), 1 ≤ r → 0 ≤ M → 4 * M < r * r → 0 < s → s ≤ r →
      s < 2 * r ∧ 4 * M < (2 * r - s) * (2 * r - s)) ∧
    -- (3) For every s < 2*r with 4*M < (2*r - s)^2, an admissible P_2 barrier (4c+eps < S) separates the hypotenuse:
    (∀ (r M s : Int), 0 ≤ M → 0 < s → s < 2 * r → 4 * M < (2 * r - s) * (2 * r - s) →
      ∃ (S c ε : Int), 1 ≤ S ∧ 0 < c ∧ 0 < ε ∧ 4 * c + ε < S ∧
        (∀ d : Int, -c * (d - s) * (d - s) ≤ 0) ∧
        (∀ y : Int, -c * (y - s) * (y - s) ≤ 0) ∧
        (∀ d y : Int, 0 ≤ d → 0 ≤ y → d + y = 2 * r →
          -c * (d + y - s) * (d + y - s) - ε * d * y < -S * M)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro r M hr hM hlt
    have hr2 : 1 ≤ r * r := Int.mul_le_mul hr hr (by omega) (by omega)
    have hdiff : 1 ≤ r * r - M := by omega
    have hr2_eq : 2 * r * r = 2 * (r * r) := Int.mul_assoc 2 r r
    have hstep : 16 * (r * r) ≤ 16 * (r * r) * (r * r - M) := by
      have := Int.mul_le_mul_of_nonneg_left hdiff (by omega : (0 : Int) ≤ 16 * (r * r))
      omega
    have hexp1 : 16 * (r * r) * (r * r - M) = 16 * (r * r) * (r * r) - 16 * (r * r) * M :=
      Int.mul_sub (16 * (r * r)) (r * r) M
    have hexp2 : (2 * (2 * r * r) - 1) * (2 * (2 * r * r) - 1) =
        16 * (r * r) * (r * r) - 8 * (r * r) + 1 := by
      have ha : 2 * (2 * r * r) = 4 * (r * r) := by rw [hr2_eq]; omega
      rw [ha]
      have hb : (4 * (r * r) - 1) * (4 * (r * r) - 1) =
          (4 * (r * r)) * (4 * (r * r)) - 4 * (r * r) - (4 * (r * r) - 1) := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
      have hc : (4 * (r * r)) * (4 * (r * r)) = 16 * (r * r) * (r * r) := by
        rw [← Int.mul_assoc (4 * (r * r)) 4 (r * r),
            Int.mul_comm (4 * (r * r)) 4,
            ← Int.mul_assoc 4 4 (r * r)]
        rfl
      omega
    have hexp3 : 4 * (4 * r * r * M) = 16 * (r * r) * M := by
      have h1 : 4 * r * r = 4 * (r * r) := Int.mul_assoc 4 r r
      rw [h1, ← Int.mul_assoc 4 (4 * (r * r)) M, ← Int.mul_assoc 4 4 (r * r)]
      rfl
    constructor <;> omega
  · intro r M s hr hM hlt hs hsle
    have hge : r ≤ 2 * r - s := by omega
    have hsq : r * r ≤ (2 * r - s) * (2 * r - s) := Int.mul_le_mul hge hge (by omega) (by omega)
    exact ⟨by omega, by omega⟩
  · intro r M s hM hs hlt h4M
    let A : Int := (2 * r - s) * (2 * r - s)
    have hA_pos : 1 ≤ A := by
      have h1 : 1 ≤ 2 * r - s := by omega
      exact Int.mul_le_mul h1 h1 (by omega) (by omega)
    refine ⟨8 * A, 2 * A - 1, 1, by omega, by omega, by omega, by omega, ?_, ?_, ?_⟩
    · intro d
      have hsq : 0 ≤ (d - s) * (d - s) := int_sq_nonneg (d - s)
      have hmul : 0 ≤ (2 * A - 1) * ((d - s) * (d - s)) := Int.mul_nonneg (by omega) hsq
      have hassoc : -(2 * A - 1) * (d - s) * (d - s) = -((2 * A - 1) * ((d - s) * (d - s))) := by
        rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc]
      omega
    · intro y
      have hsq : 0 ≤ (y - s) * (y - s) := int_sq_nonneg (y - s)
      have hmul : 0 ≤ (2 * A - 1) * ((y - s) * (y - s)) := Int.mul_nonneg (by omega) hsq
      have hassoc : -(2 * A - 1) * (y - s) * (y - s) = -((2 * A - 1) * ((y - s) * (y - s))) := by
        rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc]
      omega
    · intro d y hd hy hdy
      have hdy_nonneg : 0 ≤ d * y := Int.mul_nonneg hd hy
      have hsub : d + y - s = 2 * r - s := by omega
      rw [hsub]
      have hmul_lt : 8 * A * M < (2 * A - 1) * A := by
        have h4M_le : 4 * M ≤ A - 1 := by omega
        have h1 : 2 * A * (4 * M) ≤ 2 * A * (A - 1) :=
          Int.mul_le_mul_of_nonneg_left h4M_le (by omega)
        have h2 : 2 * A * (4 * M) = 8 * A * M := by
          rw [← Int.mul_assoc (2 * A) 4 M, Int.mul_comm (2 * A) 4, ← Int.mul_assoc 4 2 A]
          rfl
        have h3 : 2 * A * (A - 1) = 2 * A * A - 2 * A := by
          rw [Int.mul_sub, Int.mul_one]
        have h4 : (2 * A - 1) * A = 2 * A * A - A := by
          rw [Int.sub_mul, Int.one_mul]
        omega
      have hassoc : -(2 * A - 1) * (2 * r - s) * (2 * r - s) = -((2 * A - 1) * A) := by
        rw [Int.neg_mul, Int.neg_mul, Int.mul_assoc]
      have hneg8 : -(8 * A) * M = -(8 * A * M) := Int.neg_mul (8 * A) M
      have h1dy : 1 * d * y = d * y := by rw [Int.one_mul]
      omega

/-! ## Section 5: General `d`-Dimensional Anisotropic Transfer & Axial Barriers on `Z^d` (`d >= 2`) -/

/-- Recursive sum of an integer-valued function over `Fin n` (zero imports, zero `Classical.choice`). -/
def sumFin : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumFin n (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) + f ⟨n, Nat.lt_succ_self n⟩

private theorem sumFin_nonneg {n : Nat} {f : Fin n → Int} (hf : ∀ k, 0 ≤ f k) : 0 ≤ sumFin n f := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ m ih =>
    simp only [sumFin]
    have h1 : 0 ≤ sumFin m (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) :=
      ih (fun k => hf ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩)
    have h2 : 0 ≤ f ⟨m, Nat.lt_succ_self m⟩ := hf ⟨m, Nat.lt_succ_self m⟩
    omega

private theorem sumFin_ge_elem {n : Nat} {f : Fin n → Int} (hf : ∀ k, 0 ≤ f k) (i : Fin n) :
    f i ≤ sumFin n f := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ m ih =>
    simp only [sumFin]
    have hrest : 0 ≤ sumFin m (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) :=
      sumFin_nonneg (fun k => hf ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩)
    have hlast : 0 ≤ f ⟨m, Nat.lt_succ_self m⟩ := hf ⟨m, Nat.lt_succ_self m⟩
    by_cases hlt : i.val < m
    · have hi : f ⟨i.val, Nat.lt_succ_of_lt hlt⟩ ≤ sumFin m (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) :=
        ih (fun k => hf ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) ⟨i.val, hlt⟩
      have hfin : (⟨i.val, Nat.lt_succ_of_lt hlt⟩ : Fin (m + 1)) = i := Fin.ext rfl
      rw [hfin] at hi
      omega
    · have hisLt := i.isLt
      have heq : i = ⟨m, Nat.lt_succ_self m⟩ := Fin.ext (by change i.val = m; omega)
      rw [heq]
      omega

private theorem sumFin_sub {n : Nat} (f g : Fin n → Int) :
    sumFin n (fun k => f k - g k) = sumFin n f - sumFin n g := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumFin]
    rw [ih (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) (fun k => g ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩)]
    omega

private theorem sumFin_const {n : Nat} (c : Int) :
    sumFin n (fun _ => c) = (n : Int) * c := by
  induction n with
  | zero => simp [sumFin]
  | succ m ih =>
    simp only [sumFin]
    rw [ih]
    have hcast : ((m + 1 : Nat) : Int) = (m : Int) + 1 := Int.natCast_succ m
    rw [hcast, Int.add_mul, Int.one_mul]

private theorem sumFin_zero {n : Nat} (f : Fin n → Int) (hf : ∀ k, f k = 0) : sumFin n f = 0 := by
  induction n with
  | zero => rfl
  | succ m ih =>
    simp only [sumFin]
    rw [ih (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) (fun k => hf _), hf ⟨m, Nat.lt_succ_self m⟩]
    omega

private theorem sumFin_single_nonzero {n : Nat} (f : Fin n → Int) (i : Fin n)
    (hf : ∀ k, k ≠ i → f k = 0) : sumFin n f = f i := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ m ih =>
    simp only [sumFin]
    by_cases hlt : i.val < m
    · have hne : (⟨m, Nat.lt_succ_self m⟩ : Fin (m + 1)) ≠ i := by
        intro heq
        have hv : m = i.val := congrArg Fin.val heq
        omega
      have hlast : f ⟨m, Nat.lt_succ_self m⟩ = 0 := hf _ hne
      have hrec := ih (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) ⟨i.val, hlt⟩ (by
        intro k hk
        apply hf
        intro heq
        have hv : k.val = i.val := congrArg Fin.val heq
        exact hk (Fin.ext hv))
      have hfin : (⟨i.val, Nat.lt_succ_of_lt hlt⟩ : Fin (m + 1)) = i := Fin.ext rfl
      rw [hfin] at hrec
      omega
    · have hisLt := i.isLt
      have heq : i = ⟨m, Nat.lt_succ_self m⟩ := Fin.ext (by change i.val = m; omega)
      have hrest : sumFin m (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) = 0 :=
        sumFin_zero _ (fun k => by
          apply hf
          intro hki
          have hval : k.val = i.val := congrArg Fin.val hki
          have hklt := k.isLt
          have hival : i.val = m := congrArg Fin.val heq
          omega)
      rw [hrest, heq]
      omega

private theorem sumFin_two_nonzero {n : Nat} (f : Fin n → Int) (i j : Fin n) (hij : i ≠ j)
    (hf : ∀ k, k ≠ i → k ≠ j → f k = 0) : sumFin n f = f i + f j := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ m ih =>
    simp only [sumFin]
    by_cases hi : i.val < m
    · by_cases hj : j.val < m
      · have hne_i : (⟨m, Nat.lt_succ_self m⟩ : Fin (m + 1)) ≠ i := by
          intro h; have hv : m = i.val := congrArg Fin.val h; omega
        have hne_j : (⟨m, Nat.lt_succ_self m⟩ : Fin (m + 1)) ≠ j := by
          intro h; have hv : m = j.val := congrArg Fin.val h; omega
        have hlast : f ⟨m, Nat.lt_succ_self m⟩ = 0 := hf _ hne_i hne_j
        have hij' : (⟨i.val, hi⟩ : Fin m) ≠ ⟨j.val, hj⟩ := by
          intro h
          have hval : i.val = j.val := congrArg (fun x : Fin m => x.val) h
          exact hij (Fin.ext hval)
        have hrec := ih (fun k => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) ⟨i.val, hi⟩ ⟨j.val, hj⟩ hij' (by
          intro k hki hkj
          apply hf
          · intro h; have hv : k.val = i.val := congrArg Fin.val h; exact hki (Fin.ext hv)
          · intro h; have hv : k.val = j.val := congrArg Fin.val h; exact hkj (Fin.ext hv))
        have hfi : (⟨i.val, Nat.lt_succ_of_lt hi⟩ : Fin (m + 1)) = i := Fin.ext rfl
        have hfj : (⟨j.val, Nat.lt_succ_of_lt hj⟩ : Fin (m + 1)) = j := Fin.ext rfl
        rw [hfi, hfj] at hrec
        omega
      · have hjLt := j.isLt
        have hjeq : j = ⟨m, Nat.lt_succ_self m⟩ := Fin.ext (by change j.val = m; omega)
        have hrec := sumFin_single_nonzero (fun k : Fin m => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) ⟨i.val, hi⟩ (by
          intro k hki
          apply hf
          · intro h; have hv : k.val = i.val := congrArg Fin.val h; exact hki (Fin.ext hv)
          · intro h
            have hval : k.val = j.val := congrArg Fin.val h
            have hklt := k.isLt
            have hjval : j.val = m := congrArg Fin.val hjeq
            omega)
        have hfi : (⟨i.val, Nat.lt_succ_of_lt hi⟩ : Fin (m + 1)) = i := Fin.ext rfl
        rw [hfi] at hrec
        rw [hrec, ← hjeq]
    · have hiLt := i.isLt
      have hieq : i = ⟨m, Nat.lt_succ_self m⟩ := Fin.ext (by change i.val = m; omega)
      have hj : j.val < m := by
        have hjLt := j.isLt
        by_cases hjm : j.val = m
        · exfalso
          apply hij
          apply Fin.ext
          have hival : i.val = m := congrArg Fin.val hieq
          omega
        · omega
      have hrec := sumFin_single_nonzero (fun k : Fin m => f ⟨k.val, Nat.lt_succ_of_lt k.isLt⟩) ⟨j.val, hj⟩ (by
        intro k hkj
        apply hf
        · intro h
          have hval : k.val = i.val := congrArg Fin.val h
          have hklt := k.isLt
          have hival : i.val = m := congrArg Fin.val hieq
          omega
        · intro h; have hv : k.val = j.val := congrArg Fin.val h; exact hkj (Fin.ext hv))
      have hfj : (⟨j.val, Nat.lt_succ_of_lt hj⟩ : Fin (m + 1)) = j := Fin.ext rfl
      rw [hfj] at hrec
      rw [hrec, ← hieq]
      omega

/-- Coordinate basis update `x + c * e_k` on `Z^d = Fin d -> Int`. -/
def addBasis {d : Nat} (x : Fin d → Int) (k : Fin d) (c : Int) : Fin d → Int :=
  fun m => if m = k then x m + c else x m

/-- Exact discrete neighbor sum `sum_{k=0}^{d-1} (g(x + e_k) + g(x - e_k))` on `Z^d`. -/
def neighborSum {d : Nat} (g : (Fin d → Int) → Int) (x : Fin d → Int) : Int :=
  sumFin d (fun k => g (addBasis x k 1) + g (addBasis x k (-1)))

/-- Exact `d`-dimensional discrete lattice Laplacian `Delta_{Z^d} g(x) = neighborSum g x - 2 d g(x)`. -/
def discLapD {d : Nat} (g : (Fin d → Int) → Int) (x : Fin d → Int) : Int :=
  neighborSum g x - 2 * (d : Int) * g x

/-- Cylindrical lift of a 2D function `f : Int x Int -> Int` into `Z^d` along coordinates `(i, j)`. -/
def cylLift {d : Nat} (i j : Fin d) (f : Int × Int → Int) (x : Fin d → Int) : Int :=
  f (x i, x j)

/-- Zero vector in `Z^d`. -/
def zeroVec (d : Nat) : Fin d → Int := fun _ => 0

private theorem addBasis_cancel {d : Nat} (k : Fin d) (c : Int) :
    addBasis (addBasis (zeroVec d) k c) k (-c) = zeroVec d := by
  funext m
  simp only [addBasis, zeroVec]
  by_cases h : m = k
  · simp [h]; omega
  · simp [h]

private theorem addBasis_cancel_neg {d : Nat} (k : Fin d) :
    addBasis (addBasis (zeroVec d) k (-1)) k 1 = zeroVec d := by
  funext m
  simp only [addBasis, zeroVec]
  by_cases h : m = k
  · simp [h]
  · simp [h]

private theorem addBasis_twice {d : Nat} (k : Fin d) (c : Int) :
    addBasis (addBasis (zeroVec d) k c) k c = addBasis (zeroVec d) k (2 * c) := by
  funext m
  simp only [addBasis, zeroVec]
  by_cases h : m = k
  · simp [h]; omega
  · simp [h]

private theorem addBasis_comm {d : Nat} {i j : Fin d} (hij : i ≠ j) (ci cj : Int) :
    addBasis (addBasis (zeroVec d) i ci) j cj = addBasis (addBasis (zeroVec d) j cj) i ci := by
  funext m
  simp only [addBasis, zeroVec]
  by_cases hi : m = i
  · subst hi
    have hne : m ≠ j := hij
    simp [hne]
  · by_cases hj : m = j
    · subst hj; simp [hi]
    · simp [hi, hj]

/-- Exact coordinatewise decomposition of `discLapD`:
`Delta_{Z^d} g(x) = sum_{k=0}^{d-1} (g(x + e_k) + g(x - e_k) - 2 g(x))`. -/
theorem discLapD_eq_sum_second_diffs {d : Nat} (g : (Fin d → Int) → Int) (x : Fin d → Int) :
    discLapD g x = sumFin d (fun k => g (addBasis x k 1) + g (addBasis x k (-1)) - 2 * g x) := by
  unfold discLapD neighborSum
  rw [sumFin_sub, sumFin_const]
  have h1 : (d : Int) * (2 * g x) = 2 * (d : Int) * g x := by
    rw [← Int.mul_assoc, Int.mul_comm (d : Int) 2]
  omega

/-- Universal `d`-dimensional cylindrical wedge transfer identity (Theorem 5.1(ii)):
for EVERY dimension `d >= 2`, EVERY distinct coordinate pair `i != j`, EVERY 2D function `f : Int x Int -> Int`,
and EVERY lattice site `x in Z^d`, the `d`-dimensional discrete Laplacian of the cylindrical lift
`cylLift i j f` equals the 2D discrete Laplacian `discLap2D f (x i, x j)` IDENTICALLY! -/
theorem discLapD_cylindrical_eq_discLap2D
    {d : Nat} (i j : Fin d) (hij : i ≠ j)
    (f : Int × Int → Int) (x : Fin d → Int) :
    discLapD (cylLift i j f) x = discLap2D f (x i, x j) := by
  rw [discLapD_eq_sum_second_diffs]
  have hsum := sumFin_two_nonzero
    (fun k => cylLift i j f (addBasis x k 1) + cylLift i j f (addBasis x k (-1)) - 2 * cylLift i j f x)
    i j hij (by
      intro k hki hkj
      have hne_i : i ≠ k := fun h => hki h.symm
      have hne_j : j ≠ k := fun h => hkj h.symm
      unfold cylLift addBasis
      simp [hne_i, hne_j]
      omega)
  rw [hsum]
  have hji : j ≠ i := fun h => hij h.symm
  unfold cylLift addBasis discLap2D
  simp only [ite_true, hij, hji, ite_false]
  have hsi : x i + -1 = x i - 1 := by omega
  have hsj : x j + -1 = x j - 1 := by omega
  rw [hsi, hsj]
  omega

/-- Universal `d`-dimensional cylindrical sharpness at `c = 1/4, eps = 1/8` (Theorem 5.1(ii)):
for EVERY dimension `d >= 2` and distinct `i != j : Fin d`, the cylindrical lift
`g_d(x) := gW1(x i, x j)` satisfies `g_d(0) = 0`, `discLapD g_d x <= 0` at every `x` with `x_i^2 + x_j^2 <= 1`
(in particular all `|x| <= 1` in `Z^d`), and `16 g_d(x) >= -4 x_i^2 - 10 x_i x_j - 4 x_j^2` at every `x` with
`x_i^2 + x_j^2 <= 4` (in particular all `|x| <= 2` in `Z^d`), proving exact unimprovability of `c < 1/4`
for pairwise wedge barriers in EVERY dimension `d >= 2`. -/
theorem cylindrical_W1_sharpness_all_d
    {d : Nat} (i j : Fin d) (hij : i ≠ j) :
    let fW1 : Int × Int → Int := fun p => gW1 p.1 p.2
    let g_d : (Fin d → Int) → Int := cylLift i j fW1
    (g_d (zeroVec d) = 0) ∧
    (∀ x : Fin d → Int, x i * x i + x j * x j ≤ 1 → discLapD g_d x ≤ 0) ∧
    (∀ x : Fin d → Int, x i * x i + x j * x j ≤ 4 →
      -4 * x i * x i - 10 * x i * x j - 4 * x j * x j ≤ 16 * g_d x) := by
  refine ⟨rfl, ?_, ?_⟩
  · intro x hx
    rw [discLapD_cylindrical_eq_discLap2D i j hij]
    have hxi : -1 ≤ x i ∧ x i ≤ 1 := int_abs_le_one_of_sq_le_one (by have := int_sq_nonneg (x j); omega)
    have hxj : -1 ≤ x j ∧ x j ≤ 1 := int_abs_le_one_of_sq_le_one (by have := int_sq_nonneg (x i); omega)
    rcases (by omega : x i = -1 ∨ x i = 0 ∨ x i = 1) with hi | hi | hi <;>
    rcases (by omega : x j = -1 ∨ x j = 0 ∨ x j = 1) with hj | hj | hj <;>
    rw [hi, hj] at hx ⊢ <;> (try omega) <;> decide
  · intro x hx
    unfold cylLift
    have hxi : -2 ≤ x i ∧ x i ≤ 2 := int_abs_le_two_of_sq_le_four (by have := int_sq_nonneg (x j); omega)
    have hxj : -2 ≤ x j ∧ x j ≤ 2 := int_abs_le_two_of_sq_le_four (by have := int_sq_nonneg (x i); omega)
    rcases (by omega : x i = -2 ∨ x i = -1 ∨ x i = 0 ∨ x i = 1 ∨ x i = 2) with hi | hi | hi | hi | hi <;>
    rcases (by omega : x j = -2 ∨ x j = -1 ∨ x j = 0 ∨ x j = 1 ∨ x j = 2) with hj | hj | hj | hj | hj <;>
    rw [hi, hj] at hx ⊢ <;> (try omega) <;> decide

/-- Theorem 5.1(i) (General `d`-Dimensional Anisotropic `Lemma 2` directly on `Z^d = Fin d -> Int`, `d >= 2`):
If symmetric `B : Fin d -> Fin d -> Int` (scaled by `S >= 1`) satisfies:
  1. `B k k > -S` for all `k` (`B_{kk} > -1`, forcing Ring 1 = 0),
  2. For some pair `i != j`: `2 B i i > -S`, `2 B j j > -S`, `B i i + B j j + 2 B i j > -2 S`,
     and `B i i + B j j - 2 B i j > 0`,
  3. Transverse bounds for all `k notin {i, j}`:
     `B i i + B k k +- 2 B i k > -S` and `B j j + B k k +- 2 B j k > -S`,
then NO integer superharmonic function `g : (Fin d -> Int) -> Int` on `|z| <= 1` with `g(0) = 0`
can satisfy `g(z) >= q(z)` on `|z| <= 2` for ANY `b in [-1/2, 1/2]^d`. -/
theorem d_dim_anisotropic_lemma2_impossibility
    {d : Nat} (i j : Fin d) (hij : i ≠ j)
    (S : Int) (hS : 1 ≤ S)
    (B : Fin d → Fin d → Int)
    (hB_sym : ∀ u v, B u v = B v u)
    (b : Fin d → Int)
    (hb_lo : ∀ k, -S ≤ 2 * b k) (hb_hi : ∀ k, 2 * b k ≤ S)
    (hdiag_ring1 : ∀ k, -S < B k k)
    (hBii : -S < 2 * B i i)
    (hBjj : -S < 2 * B j j)
    (h_ij_plus : -2 * S < B i i + B j j + 2 * B i j)
    (h_ij_minus : 0 < B i i + B j j - 2 * B i j)
    (h_trans_ip : ∀ k, k ≠ i → k ≠ j → -S < B i i + B k k + 2 * B i k)
    (h_trans_im : ∀ k, k ≠ i → k ≠ j → -S < B i i + B k k - 2 * B i k)
    (h_trans_jp : ∀ k, k ≠ i → k ≠ j → -S < B j j + B k k + 2 * B j k)
    (h_trans_jm : ∀ k, k ≠ i → k ≠ j → -S < B j j + B k k - 2 * B j k)
    (g : (Fin d → Int) → Int)
    (hg0 : g (zeroVec d) = 0)
    (hsup0 : neighborSum g (zeroVec d) ≤ 2 * (d : Int) * g (zeroVec d))
    (hsup_ei : neighborSum g (addBasis (zeroVec d) i 1) ≤ 2 * (d : Int) * g (addBasis (zeroVec d) i 1))
    (hsup_mei : neighborSum g (addBasis (zeroVec d) i (-1)) ≤ 2 * (d : Int) * g (addBasis (zeroVec d) i (-1)))
    (hsup_ej : neighborSum g (addBasis (zeroVec d) j 1) ≤ 2 * (d : Int) * g (addBasis (zeroVec d) j 1))
    (hsup_mej : neighborSum g (addBasis (zeroVec d) j (-1)) ≤ 2 * (d : Int) * g (addBasis (zeroVec d) j (-1)))
    (hlb_ring1_p : ∀ k, B k k + 2 * b k ≤ 2 * S * g (addBasis (zeroVec d) k 1))
    (hlb_ring1_m : ∀ k, B k k - 2 * b k ≤ 2 * S * g (addBasis (zeroVec d) k (-1)))
    (hlb_2e_p : ∀ k, 4 * B k k + 4 * b k ≤ 2 * S * g (addBasis (zeroVec d) k 2))
    (hlb_2e_m : ∀ k, 4 * B k k - 4 * b k ≤ 2 * S * g (addBasis (zeroVec d) k (-2)))
    (hlb_pair : ∀ (u v : Fin d) (su sv : Int), u ≠ v → (su = 1 ∨ su = -1) → (sv = 1 ∨ sv = -1) →
      B u u + B v v + 2 * su * sv * B u v + 2 * su * b u + 2 * sv * b v ≤
      2 * S * g (addBasis (addBasis (zeroVec d) u su) v sv)) :
    False := by
  have hr1_p : ∀ k, 0 ≤ g (addBasis (zeroVec d) k 1) := fun k =>
    nonneg_of_gt_neg_two_S hS (by have := hdiag_ring1 k; have := hb_lo k; have := hlb_ring1_p k; omega)
  have hr1_m : ∀ k, 0 ≤ g (addBasis (zeroVec d) k (-1)) := fun k =>
    nonneg_of_gt_neg_two_S hS (by have := hdiag_ring1 k; have := hb_hi k; have := hlb_ring1_m k; omega)
  have hpair_r1_nonneg : ∀ k, 0 ≤ g (addBasis (zeroVec d) k 1) + g (addBasis (zeroVec d) k (-1)) :=
    fun k => by have := hr1_p k; have := hr1_m k; omega
  have hr1_zero : ∀ k, g (addBasis (zeroVec d) k 1) = 0 ∧ g (addBasis (zeroVec d) k (-1)) = 0 := by
    intro k
    have hge := sumFin_ge_elem hpair_r1_nonneg k
    have hle0 : neighborSum g (zeroVec d) ≤ 0 := by
      rw [hg0, Int.mul_zero] at hsup0
      exact hsup0
    have h1 := hr1_p k; have h2 := hr1_m k
    unfold neighborSum at hle0
    omega
  have hgei_0 : g (addBasis (zeroVec d) i 1) = 0 := (hr1_zero i).1
  have hgmei_0 : g (addBasis (zeroVec d) i (-1)) = 0 := (hr1_zero i).2
  have hgej_0 : g (addBasis (zeroVec d) j 1) = 0 := (hr1_zero j).1
  have hgmej_0 : g (addBasis (zeroVec d) j (-1)) = 0 := (hr1_zero j).2
  have hji : j ≠ i := fun h => hij h.symm
  have hBji : B j i = B i j := hB_sym j i
  have h21 : (2 : Int) * 1 = 2 := rfl
  have h2m1 : (2 : Int) * (-1) = -2 := rfl
  by_cases hdiff : 0 ≤ b i - b j
  · have hg_imj : 1 ≤ g (addBasis (addBasis (zeroVec d) i 1) j (-1)) := by
      have hlb := hlb_pair i j 1 (-1) hij (Or.inl rfl) (Or.inr rfl)
      exact pos_of_gt_zero_two_S hS (by omega)
    by_cases hsum : 0 ≤ b i + b j
    · have hg_ipj : 0 ≤ g (addBasis (addBasis (zeroVec d) i 1) j 1) := by
        have hlb := hlb_pair i j 1 1 hij (Or.inl rfl) (Or.inl rfl)
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_2ei : 0 ≤ g (addBasis (addBasis (zeroVec d) i 1) i 1) := by
        rw [addBasis_twice, h21]
        have hlb := hlb_2e_p i
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_ei_m : g (addBasis (addBasis (zeroVec d) i 1) i (-1)) = 0 := by
        rw [addBasis_cancel]; exact hg0
      have hall_nn : ∀ k, 0 ≤ g (addBasis (addBasis (zeroVec d) i 1) k 1) +
                              g (addBasis (addBasis (zeroVec d) i 1) k (-1)) := by
        intro k
        by_cases hki : k = i
        · subst hki; omega
        · by_cases hkj : k = j
          · subst hkj; omega
          · have h1 : 0 ≤ g (addBasis (addBasis (zeroVec d) i 1) k 1) := by
              have hlb := hlb_pair i k 1 1 (fun h => hki h.symm) (Or.inl rfl) (Or.inl rfl)
              have ht := h_trans_ip k hki hkj; have hbk := hb_lo k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            have h2 : 0 ≤ g (addBasis (addBasis (zeroVec d) i 1) k (-1)) := by
              have hlb := hlb_pair i k 1 (-1) (fun h => hki h.symm) (Or.inl rfl) (Or.inr rfl)
              have ht := h_trans_im k hki hkj; have hbk := hb_hi k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            omega
      have hge_j := sumFin_ge_elem hall_nn j
      unfold neighborSum at hsup_ei
      rw [hgei_0, Int.mul_zero] at hsup_ei
      omega
    · have hg_mimj : 0 ≤ g (addBasis (addBasis (zeroVec d) j (-1)) i (-1)) := by
        have hlb := hlb_pair j i (-1) (-1) hji (Or.inr rfl) (Or.inr rfl)
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_m2ej : 0 ≤ g (addBasis (addBasis (zeroVec d) j (-1)) j (-1)) := by
        rw [addBasis_twice, h2m1]
        have hlb := hlb_2e_m j
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_mej_p : g (addBasis (addBasis (zeroVec d) j (-1)) j 1) = 0 := by
        rw [addBasis_cancel_neg]; exact hg0
      have hg_imj' : 1 ≤ g (addBasis (addBasis (zeroVec d) j (-1)) i 1) := by
        rw [addBasis_comm hji]; exact hg_imj
      have hall_nn : ∀ k, 0 ≤ g (addBasis (addBasis (zeroVec d) j (-1)) k 1) +
                              g (addBasis (addBasis (zeroVec d) j (-1)) k (-1)) := by
        intro k
        by_cases hkj : k = j
        · subst hkj; omega
        · by_cases hki : k = i
          · subst hki; omega
          · have h1 : 0 ≤ g (addBasis (addBasis (zeroVec d) j (-1)) k 1) := by
              have hlb := hlb_pair j k (-1) 1 (fun h => hkj h.symm) (Or.inr rfl) (Or.inl rfl)
              have ht := h_trans_jm k hki hkj; have hbk := hb_lo k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            have h2 : 0 ≤ g (addBasis (addBasis (zeroVec d) j (-1)) k (-1)) := by
              have hlb := hlb_pair j k (-1) (-1) (fun h => hkj h.symm) (Or.inr rfl) (Or.inr rfl)
              have ht := h_trans_jp k hki hkj; have hbk := hb_hi k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            omega
      have hge_i := sumFin_ge_elem hall_nn i
      unfold neighborSum at hsup_mej
      rw [hgmej_0, Int.mul_zero] at hsup_mej
      omega
  · have hg_jmi : 1 ≤ g (addBasis (addBasis (zeroVec d) j 1) i (-1)) := by
      have hlb := hlb_pair j i 1 (-1) hji (Or.inl rfl) (Or.inr rfl)
      exact pos_of_gt_zero_two_S hS (by omega)
    by_cases hsum : 0 ≤ b i + b j
    · have hg_jpi : 0 ≤ g (addBasis (addBasis (zeroVec d) j 1) i 1) := by
        have hlb := hlb_pair j i 1 1 hji (Or.inl rfl) (Or.inl rfl)
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_2ej : 0 ≤ g (addBasis (addBasis (zeroVec d) j 1) j 1) := by
        rw [addBasis_twice, h21]
        have hlb := hlb_2e_p j
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_ej_m : g (addBasis (addBasis (zeroVec d) j 1) j (-1)) = 0 := by
        rw [addBasis_cancel]; exact hg0
      have hall_nn : ∀ k, 0 ≤ g (addBasis (addBasis (zeroVec d) j 1) k 1) +
                              g (addBasis (addBasis (zeroVec d) j 1) k (-1)) := by
        intro k
        by_cases hkj : k = j
        · subst hkj; omega
        · by_cases hki : k = i
          · subst hki; omega
          · have h1 : 0 ≤ g (addBasis (addBasis (zeroVec d) j 1) k 1) := by
              have hlb := hlb_pair j k 1 1 (fun h => hkj h.symm) (Or.inl rfl) (Or.inl rfl)
              have ht := h_trans_jp k hki hkj; have hbk := hb_lo k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            have h2 : 0 ≤ g (addBasis (addBasis (zeroVec d) j 1) k (-1)) := by
              have hlb := hlb_pair j k 1 (-1) (fun h => hkj h.symm) (Or.inl rfl) (Or.inr rfl)
              have ht := h_trans_jm k hki hkj; have hbk := hb_hi k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            omega
      have hge_i := sumFin_ge_elem hall_nn i
      unfold neighborSum at hsup_ej
      rw [hgej_0, Int.mul_zero] at hsup_ej
      omega
    · have hg_mimj : 0 ≤ g (addBasis (addBasis (zeroVec d) i (-1)) j (-1)) := by
        have hlb := hlb_pair i j (-1) (-1) hij (Or.inr rfl) (Or.inr rfl)
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_m2ei : 0 ≤ g (addBasis (addBasis (zeroVec d) i (-1)) i (-1)) := by
        rw [addBasis_twice, h2m1]
        have hlb := hlb_2e_m i
        exact nonneg_of_gt_neg_two_S hS (by omega)
      have hg_mei_p : g (addBasis (addBasis (zeroVec d) i (-1)) i 1) = 0 := by
        rw [addBasis_cancel_neg]; exact hg0
      have hg_jmi' : 1 ≤ g (addBasis (addBasis (zeroVec d) i (-1)) j 1) := by
        rw [addBasis_comm hij]; exact hg_jmi
      have hall_nn : ∀ k, 0 ≤ g (addBasis (addBasis (zeroVec d) i (-1)) k 1) +
                              g (addBasis (addBasis (zeroVec d) i (-1)) k (-1)) := by
        intro k
        by_cases hki : k = i
        · subst hki; omega
        · by_cases hkj : k = j
          · subst hkj; omega
          · have h1 : 0 ≤ g (addBasis (addBasis (zeroVec d) i (-1)) k 1) := by
              have hlb := hlb_pair i k (-1) 1 (fun h => hki h.symm) (Or.inr rfl) (Or.inl rfl)
              have ht := h_trans_im k hki hkj; have hbk := hb_lo k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            have h2 : 0 ≤ g (addBasis (addBasis (zeroVec d) i (-1)) k (-1)) := by
              have hlb := hlb_pair i k (-1) (-1) (fun h => hki h.symm) (Or.inr rfl) (Or.inr rfl)
              have ht := h_trans_ip k hki hkj; have hbk := hb_hi k
              exact nonneg_of_gt_neg_two_S hS (by omega)
            omega
      have hge_j := sumFin_ge_elem hall_nn j
      unfold neighborSum at hsup_mei
      rw [hgmei_0, Int.mul_zero] at hsup_mei
      omega

/-- Theorem 5.1(ii) (Algebraic bounds for cylindrical pairwise wedge barriers `4c + eps < 1`,
all-coordinate symmetric barriers `8c + 2eps < 1`, and isotropic `lambda < 1/2` in `Z^d`). -/
theorem d_dim_wedge_symmetric_and_isotropic_bounds
    (S c ε lam : Int) (hS : 1 ≤ S) (hε : 0 < ε) (h4c : 4 * c + ε < S) (hlam : 2 * lam < S) :
    -- Pairwise cylindrical wedge barrier in ANY dimension d >= 2 (zero transverse entries):
    ((-S < -2 * c) ∧ (-S < 2 * (-2 * c)) ∧ (-2 * S < -8 * c - 2 * ε) ∧ (0 < 2 * ε) ∧ (-S < -2 * c)) ∧
    -- Full all-coordinate symmetric barrier in d >= 3 under 8c + 2eps < S (c < 1/8):
    (8 * c + 2 * ε < S → (-S < -8 * c - 2 * ε) ∧ (-S < 2 * ε)) ∧
    -- Isotropic 4x threshold B > -I/2 in every dimension d >= 2:
    ((-2 * S < -lam - S) ∧ (-2 * S < -2 * lam - S) ∧ (-2 * S < -4 * lam)) := by
  refine ⟨⟨by omega, by omega, by omega, by omega, by omega⟩, ?_, ⟨by omega, by omega, by omega⟩⟩
  intro h8c
  exact ⟨by omega, by omega⟩

/-- Theorem 5.1(ii) (Direct `Z^d` impossibility for the all-coordinate symmetric barrier under `8c + 2 eps < 1`):
for ANY dimension `d >= 2`, distinct `i != j`, and `c >= 0, eps > 0` with `8 c + 2 eps < S` (`c < 1/8`),
the all-coordinate symmetric Hessian `B_{kk} = -2 c`, `B_{kl} = -2 c - eps` (`k != l`) satisfies every
hypothesis of `d_dim_anisotropic_lemma2_impossibility`, ruling out any integer superharmonic `g` on `Z^d`. -/
theorem d_dim_all_coord_symmetric_barrier_impossibility
    {d : Nat} (i j : Fin d) (hij : i ≠ j)
    (S c ε : Int) (hS : 1 ≤ S) (hc : 0 ≤ c) (hε : 0 < ε) (h8c : 8 * c + 2 * ε < S)
    (b : Fin d → Int)
    (hb_lo : ∀ k, -S ≤ 2 * b k) (hb_hi : ∀ k, 2 * b k ≤ S)
    (g : (Fin d → Int) → Int)
    (hg0 : g (zeroVec d) = 0)
    (hsup0 : discLapD g (zeroVec d) ≤ 0)
    (hsup_ei : discLapD g (addBasis (zeroVec d) i 1) ≤ 0)
    (hsup_mei : discLapD g (addBasis (zeroVec d) i (-1)) ≤ 0)
    (hsup_ej : discLapD g (addBasis (zeroVec d) j 1) ≤ 0)
    (hsup_mej : discLapD g (addBasis (zeroVec d) j (-1)) ≤ 0)
    (hlb_ring1_p : ∀ k, -2 * c + 2 * b k ≤ 2 * S * g (addBasis (zeroVec d) k 1))
    (hlb_ring1_m : ∀ k, -2 * c - 2 * b k ≤ 2 * S * g (addBasis (zeroVec d) k (-1)))
    (hlb_2e_p : ∀ k, 4 * (-2 * c) + 4 * b k ≤ 2 * S * g (addBasis (zeroVec d) k 2))
    (hlb_2e_m : ∀ k, 4 * (-2 * c) - 4 * b k ≤ 2 * S * g (addBasis (zeroVec d) k (-2)))
    (hlb_pair : ∀ (u v : Fin d) (su sv : Int), u ≠ v → (su = 1 ∨ su = -1) → (sv = 1 ∨ sv = -1) →
      -2 * c + (-2 * c) + 2 * su * sv * (-2 * c - ε) + 2 * su * b u + 2 * sv * b v ≤
      2 * S * g (addBasis (addBasis (zeroVec d) u su) v sv)) :
    False := by
  let B : Fin d → Fin d → Int := fun u v => if u = v then -2 * c else -2 * c - ε
  have hB_sym : ∀ u v, B u v = B v u := by
    intro u v; simp only [B]
    by_cases h : u = v
    · subst h; simp
    · have h' : v ≠ u := fun hvu => h hvu.symm
      simp [h, h']
  unfold discLapD at hsup0 hsup_ei hsup_mei hsup_ej hsup_mej
  exact d_dim_anisotropic_lemma2_impossibility i j hij S hS B hB_sym b hb_lo hb_hi
    (fun k => by simp only [B, ite_true]; omega)
    (by simp only [B, ite_true]; omega)
    (by simp only [B, ite_true]; omega)
    (by simp only [B, ite_true, hij, ite_false]; omega)
    (by simp only [B, ite_true, hij, ite_false]; omega)
    (fun k hki _ => by have hne : i ≠ k := fun h => hki h.symm; simp only [B, ite_true, hne, ite_false]; omega)
    (fun k hki _ => by have hne : i ≠ k := fun h => hki h.symm; simp only [B, ite_true, hne, ite_false]; omega)
    (fun k _ hkj => by have hne : j ≠ k := fun h => hkj h.symm; simp only [B, ite_true, hne, ite_false]; omega)
    (fun k _ hkj => by have hne : j ≠ k := fun h => hkj h.symm; simp only [B, ite_true, hne, ite_false]; omega)
    g hg0
    (by omega) (by omega) (by omega) (by omega) (by omega)
    (fun k => by simp only [B, ite_true]; exact hlb_ring1_p k)
    (fun k => by simp only [B, ite_true]; exact hlb_ring1_m k)
    (fun k => by simp only [B, ite_true]; exact hlb_2e_p k)
    (fun k => by simp only [B, ite_true]; exact hlb_2e_m k)
    (fun u v su sv huv hsu hsv => by
      simp only [B, ite_true, huv, ite_false]
      exact hlb_pair u v su sv huv hsu hsv)

/-! ## Section 5 (cont.): Exact `d`-Dimensional Axial Barrier Identity (`d >= 2`, `h <= 2d - 2`) -/

/-- Pure-`Nat` triangular number `T(k) = k * (k + 1) / 2` defined recursively. -/
def tri : Nat → Nat
  | 0 => 0
  | k + 1 => tri k + (k + 1)

theorem two_mul_tri (k : Nat) : 2 * tri k = k * (k + 1) := by
  induction k with
  | zero => rfl
  | succ k' ih =>
    simp only [tri, Nat.mul_add]
    rw [ih, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega

/-- Exact 1D discrete second difference of `V(k) = c_h * tri(k)` (`c_h = 2d - 1 - h >= 1`). -/
theorem d_dim_axial_barrier_laplacian (c_h k : Nat) :
    c_h * tri (k + 2) + c_h * tri k = 2 * (c_h * tri (k + 1)) + c_h := by
  simp only [tri, Nat.mul_add, Nat.mul_one]
  omega

/-- Signed-integer binomial coefficient `m * (m - 1) / 2` for all `m in Z` (exact integer, zero division). -/
def triInt (m : Int) : Int :=
  match m with
  | Int.ofNat 0 => 0
  | Int.ofNat (k + 1) => (tri k : Int)
  | Int.negSucc k => (tri (k + 1) : Int)

private theorem two_mul_triInt (m : Int) : 2 * triInt m = m * (m - 1) := by
  cases m with
  | ofNat n =>
    cases n with
    | zero => rfl
    | succ k =>
      change 2 * (tri k : Int) = ((k + 1 : Nat) : Int) * (((k + 1 : Nat) : Int) - 1)
      have hnat := two_mul_tri k
      have h1 : (((k + 1 : Nat) : Int) - 1) = (k : Int) := by omega
      rw [h1]
      have h2 : (2 : Int) * (tri k : Int) = ((2 * tri k : Nat) : Int) := by rfl
      have h3 : ((k + 1 : Nat) : Int) * (k : Int) = (((k + 1) * k : Nat) : Int) := by rfl
      rw [h2, h3, hnat, Nat.mul_comm]
  | negSucc k =>
    change 2 * (tri (k + 1) : Int) = (Int.negSucc k) * (Int.negSucc k - 1)
    have hnat := two_mul_tri (k + 1)
    have hns2 : Int.negSucc k - 1 = -((k + 2 : Nat) : Int) := by omega
    have hns1 : Int.negSucc k = -((k + 1 : Nat) : Int) := rfl
    rw [hns2, hns1, Int.neg_mul_neg]
    have h2 : (2 : Int) * (tri (k + 1) : Int) = ((2 * tri (k + 1) : Nat) : Int) := by rfl
    have h3 : ((k + 1 : Nat) : Int) * ((k + 2 : Nat) : Int) = (((k + 1) * (k + 2) : Nat) : Int) := by rfl
    rw [h2, h3, hnat]

/-- Theorem 5.1(iii) (Exact `d`-dimensional axial barrier Laplacian directly on `Z^d`):
for EVERY dimension `d >= 1`, EVERY axis `i0 : Fin d`, EVERY background `h in Z`, EVERY axial radius `R in Z`,
and EVERY lattice site `x in Z^d`, the integer barrier `V(x) = (2d - 1 - h) * triInt(x i0 - R)`
(which satisfies `2 * V(x) = (2d - 1 - h) * (x i0 - R) * (x i0 - R - 1)`) obeys
`discLapD V x = 2 * d - 1 - h` identically across all of `Z^d`. -/
theorem discLapD_axial_barrier_exact
    {d : Nat} (i0 : Fin d) (h R : Int) (x : Fin d → Int) :
    let c_h : Int := 2 * (d : Int) - 1 - h
    let V : (Fin d → Int) → Int := fun y => c_h * triInt (y i0 - R)
    discLapD V x = c_h := by
  intro c_h V
  rw [discLapD_eq_sum_second_diffs]
  have hsum := sumFin_single_nonzero
    (fun k => V (addBasis x k 1) + V (addBasis x k (-1)) - 2 * V x)
    i0 (by
      intro k hk
      have hne : i0 ≠ k := fun heq => hk heq.symm
      dsimp only [V, addBasis]
      simp [hne]
      omega)
  rw [hsum]
  dsimp only [V, addBasis]
  simp only [ite_true]
  let m : Int := x i0 - R
  have hm1 : x i0 + 1 - R = m + 1 := by omega
  have hm2 : x i0 + (-1) - R = m - 1 := by omega
  rw [hm1, hm2]
  have h2p := two_mul_triInt (m + 1)
  have h2m := two_mul_triInt (m - 1)
  have h20 := two_mul_triInt m
  have hdiff : triInt (m + 1) + triInt (m - 1) - 2 * triInt m = 1 := by
    have he1 : (m + 1) * (m + 1 - 1) = m * m + m := by
      have : m + 1 - 1 = m := by omega
      rw [this, Int.add_mul, Int.one_mul]
    have he2 : (m - 1) * (m - 1 - 1) = m * m - 3 * m + 2 := by
      have : m - 1 - 1 = m - 2 := by omega
      rw [this, Int.sub_mul, Int.mul_sub, Int.one_mul]
      have h2m' : m * 2 = 2 * m := Int.mul_comm m 2
      omega
    have he3 : m * (m - 1) = m * m - m := by
      rw [Int.mul_sub, Int.mul_one]
    omega
  have hfact : c_h * triInt (m + 1) + c_h * triInt (m - 1) - 2 * (c_h * triInt m) =
      c_h * (triInt (m + 1) + triInt (m - 1) - 2 * triInt m) := by
    rw [Int.mul_sub, Int.mul_add]
    have : c_h * (2 * triInt m) = 2 * (c_h * triInt m) := by
      rw [← Int.mul_assoc, Int.mul_comm c_h 2, Int.mul_assoc]
    omega
  rw [hfact, hdiff, Int.mul_one]

end SandpileSharpHessianExt

#print axioms SandpileSharpHessianExt.discLap2D_quadForm_exact
#print axioms SandpileSharpHessianExt.quadForm2D_superharmonic_iff
#print axioms SandpileSharpHessianExt.ring1_trace_pos_impossibility
#print axioms SandpileSharpHessianExt.anisotropic_lemma2_impossibility
#print axioms SandpileSharpHessianExt.anisotropic_lemma2_impossibility_discLap2D
#print axioms SandpileSharpHessianExt.kalinin_barrier_16x_admissible
#print axioms SandpileSharpHessianExt.isotropic_p2_threshold_sharp
#print axioms SandpileSharpHessianExt.p2_contains_lambda_min_below_neg_one
#print axioms SandpileSharpHessianExt.extended_asymmetric_polytope_impossibility
#print axioms SandpileSharpHessianExt.trace_bound_and_closed_facet_inclusion
#print axioms SandpileSharpHessianExt.pext_active_facets_on_nonpos_trace
#print axioms SandpileSharpHessianExt.all_five_boundary_facet_witnesses_cert
#print axioms SandpileSharpHessianExt.w5_continuous_family_admissible
#print axioms SandpileSharpHessianExt.quantitative_barrier_triangle_exact
#print axioms SandpileSharpHessianExt.discLapD_eq_sum_second_diffs
#print axioms SandpileSharpHessianExt.discLapD_cylindrical_eq_discLap2D
#print axioms SandpileSharpHessianExt.cylindrical_W1_sharpness_all_d
#print axioms SandpileSharpHessianExt.d_dim_anisotropic_lemma2_impossibility
#print axioms SandpileSharpHessianExt.d_dim_wedge_symmetric_and_isotropic_bounds
#print axioms SandpileSharpHessianExt.d_dim_all_coord_symmetric_barrier_impossibility
#print axioms SandpileSharpHessianExt.two_mul_tri
#print axioms SandpileSharpHessianExt.d_dim_axial_barrier_laplacian
#print axioms SandpileSharpHessianExt.discLapD_axial_barrier_exact
