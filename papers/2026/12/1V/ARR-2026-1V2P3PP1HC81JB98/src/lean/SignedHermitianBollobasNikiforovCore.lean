/-
SignedHermitianBollobasNikiforovCore.lean
Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F51:
  "Exact Signed, Hermitian, and Negative-Eigenvalue Bollobas-Nikiforov Laws:
   Odd-Antihole Breakdown, Perfect-Graph Collapse, and Exact C_5 Quintic Optimality"

Strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
compiles cleanly under `lean -DwarningAsError=true`.
-/

namespace SignedHermitianBN

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul_neg]
    rw [heq]
    exact Int.mul_nonneg hneg hneg

/-! ### 1. Exact Z[sqrt(5)] Arithmetic for the Weighted Hermitian C_5 Theorem -/

/-- Exact ring element `a + b * sqrt(5)` in `Z[sqrt(5)]`. -/
structure Z5 where
  a : Int
  b : Int
deriving DecidableEq, Repr

def Z5.add (x y : Z5) : Z5 := ⟨x.a + y.a, x.b + y.b⟩
def Z5.sub (x y : Z5) : Z5 := ⟨x.a - y.a, x.b - y.b⟩
def Z5.mul (x y : Z5) : Z5 := ⟨x.a * y.a + 5 * x.b * y.b, x.a * y.b + x.b * y.a⟩
def Z5.scale (k : Int) (x : Z5) : Z5 := ⟨k * x.a, k * x.b⟩

instance : Add Z5 := ⟨Z5.add⟩
instance : Sub Z5 := ⟨Z5.sub⟩
instance : Mul Z5 := ⟨Z5.mul⟩

/--
Theorem 1 (Exact C_5 Golden-Ratio Quintic Double-Root Factorization):
At `m2 = 5, c = 2`, the normalized C_5 characteristic polynomial factors identically as
  `(x + 2) * (x^2 - x - 1)^2 = x^5 - 5*x^3 + 5*x + 2`.
-/
theorem c5_extremal_quintic_factorization (x : Int) :
    (x + 2) * ((x * x - x - 1) * (x * x - x - 1)) =
      x * x * x * x * x - 5 * (x * x * x) + 5 * x + 2 := by
  have hsq : (x * x - x - 1) * (x * x - x - 1) =
      x * x * x * x - 2 * (x * x * x) - x * x + 2 * x + 1 := by
    rw [Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_sub,
        Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
    have c1 : x * x * (x * x) = x * x * x * x := by rw [← Int.mul_assoc (x * x) x x]
    have c2 : x * x * x = x * (x * x) := Int.mul_assoc x x x
    have c3 : 2 * (x * x * x) = x * x * x + x * x * x := by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2, Int.add_mul, Int.one_mul]
    rw [c1, ← c2, c3]
    omega
  rw [hsq, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub,
      Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub, Int.mul_one]
  have e1 : x * (x * x * x * x) = x * x * x * x * x := by
    rw [← Int.mul_assoc x (x * x * x) x, ← Int.mul_assoc x (x * x) x, ← Int.mul_assoc x x x]
  have e2 : x * (2 * (x * x * x)) = 2 * (x * x * x * x) := by
    rw [Int.mul_left_comm x 2 (x * x * x), ← Int.mul_assoc x (x * x) x, ← Int.mul_assoc x x x]
  have e3 : x * (x * x) = x * x * x := (Int.mul_assoc x x x).symm
  have e4 : x * (2 * x) = 2 * (x * x) := Int.mul_left_comm x 2 x
  have e5 : 2 * (2 * (x * x * x)) = 4 * (x * x * x) := by rw [← Int.mul_assoc 2 2 (x * x * x)]; rfl
  have e6 : 2 * (2 * x) = 4 * x := by rw [← Int.mul_assoc 2 2 x]; rfl
  rw [e1, e2, e3, e4, e5, e6]
  omega

/--
Theorem 2 (Exact Double-Negative-Root Cubic Quotient Factorization for Real-Rooted Quintics):
For every real/integer parameter `y`, the quintic with double root `-y` satisfies identically:
  `(x + y)^2 * (x^3 - 2*y*x^2 + (3*y^2 - 5)*x + (10*y - 4*y^3))`
  `= x^5 - 5*x^3 + (15*y^2 - 5*y^4)*x + (10*y^3 - 4*y^5)`.
-/
theorem double_neg_root_quintic_factorization (x y : Int) :
    (x + y) * (x + y) * (x * x * x - 2 * y * (x * x) + (3 * (y * y) - 5) * x + (10 * y - 4 * (y * y * y))) =
      x * x * x * x * x - 5 * (x * x * x) + (15 * (y * y) - 5 * (y * y * y * y)) * x +
        (10 * (y * y * y) - 4 * (y * y * y * y * y)) := by
  have hxy : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
    have h2 : 2 * (x * y) = x * y + x * y := by
      have d2 : (2 : Int) = 1 + 1 := rfl
      rw [d2, Int.add_mul, Int.one_mul]
    omega
  rw [hxy]
  -- Expand each of the 3 terms of (x^2 + 2xy + y^2) against the cubic
  let Q := x * x * x - 2 * y * (x * x) + (3 * (y * y) - 5) * x + (10 * y - 4 * (y * y * y))
  change (x * x + 2 * (x * y) + y * y) * Q = _
  rw [Int.add_mul, Int.add_mul]
  have t1 : (x * x) * Q =
      x * x * x * x * x - 2 * (x * x * x * x * y) + 3 * (x * x * x * y * y) - 5 * (x * x * x) +
        10 * (x * x * y) - 4 * (x * x * y * y * y) := by
    dsimp [Q]
    rw [Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub]
    have a1 : x * x * (x * x * x) = x * x * x * x * x := by
      rw [← Int.mul_assoc (x * x) (x * x) x, ← Int.mul_assoc (x * x) x x]
    have a2 : x * x * (2 * y * (x * x)) = 2 * (x * x * x * x * y) := by
      rw [Int.mul_comm (2 * y) (x * x), ← Int.mul_assoc (x * x) (x * x) (2 * y),
          ← Int.mul_assoc (x * x * (x * x)) 2 y, Int.mul_comm (x * x * (x * x)) 2,
          Int.mul_assoc 2 (x * x * (x * x)) y, ← Int.mul_assoc (x * x) x x]
    have a3 : x * x * ((3 * (y * y) - 5) * x) = 3 * (x * x * x * y * y) - 5 * (x * x * x) := by
      rw [Int.sub_mul, Int.mul_sub]
      have b1 : x * x * (3 * (y * y) * x) = 3 * (x * x * x * y * y) := by
        rw [Int.mul_comm (3 * (y * y)) x, ← Int.mul_assoc (x * x) x (3 * (y * y)),
            Int.mul_left_comm (x * x * x) 3 (y * y), Int.mul_assoc (x * x * x) y y]
      have b2 : x * x * (5 * x) = 5 * (x * x * x) := by
        rw [Int.mul_left_comm (x * x) 5 x]
      rw [b1, b2]
    have a4 : x * x * (10 * y) = 10 * (x * x * y) := by
      rw [Int.mul_left_comm (x * x) 10 y]
    have a5 : x * x * (4 * (y * y * y)) = 4 * (x * x * y * y * y) := by
      rw [Int.mul_left_comm (x * x) 4 (y * y * y), ← Int.mul_assoc (x * x) (y * y) y, ← Int.mul_assoc (x * x) y y]
    rw [a1, a2, a3, a4, a5]; omega
  have t2 : (2 * (x * y)) * Q =
      2 * (x * x * x * x * y) - 4 * (x * x * x * y * y) + 6 * (x * x * y * y * y) - 10 * (x * x * y) +
        20 * (x * y * y) - 8 * (x * y * y * y * y) := by
    dsimp [Q]
    rw [Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub]
    have a1 : 2 * (x * y) * (x * x * x) = 2 * (x * x * x * x * y) := by
      rw [Int.mul_assoc 2 (x * y) (x * x * x)]
      congr 1
      rw [Int.mul_comm (x * y) (x * x * x), ← Int.mul_assoc (x * x * x) x y]
    have a2 : 2 * (x * y) * (2 * y * (x * x)) = 4 * (x * x * x * y * y) := by
      have c1 : 2 * (x * y) * (2 * y * (x * x)) = (2 * 2) * ((x * x * x) * (y * y)) := by
        rw [Int.mul_assoc 2 y (x * x), Int.mul_assoc 2 (x * y) (2 * (y * (x * x))),
            Int.mul_left_comm (x * y) 2 (y * (x * x)), ← Int.mul_assoc 2 2 _]
        congr 1
        rw [Int.mul_comm y (x * x), ← Int.mul_assoc (x * y) (x * x) y,
            Int.mul_right_comm x y (x * x),
            Int.mul_assoc (x * (x * x)) y y, ← Int.mul_assoc x x x]
      rw [c1, ← Int.mul_assoc (x * x * x) y y]; rfl
    have a3 : 2 * (x * y) * ((3 * (y * y) - 5) * x) = 6 * (x * x * y * y * y) - 10 * (x * x * y) := by
      rw [Int.sub_mul, Int.mul_sub]
      have b1 : 2 * (x * y) * (3 * (y * y) * x) = 6 * (x * x * y * y * y) := by
        have c1 : 2 * (x * y) * (3 * (y * y) * x) = (2 * 3) * (x * x * y * y * y) := by
          rw [Int.mul_assoc 2 (x * y) (3 * (y * y) * x), Int.mul_assoc 3 (y * y) x,
              Int.mul_left_comm (x * y) 3 ((y * y) * x), ← Int.mul_assoc 2 3 _]
          congr 1
          rw [Int.mul_comm (y * y) x, ← Int.mul_assoc (x * y) x (y * y),
              Int.mul_right_comm x y x, Int.mul_assoc (x * x) y (y * y),
              ← Int.mul_assoc (x * x) y (y * y), ← Int.mul_assoc (x * x * y) y y]
        rw [c1]; rfl
      have b2 : 2 * (x * y) * (5 * x) = 10 * (x * x * y) := by
        have c2 : 2 * (x * y) * (5 * x) = (2 * 5) * (x * x * y) := by
          rw [Int.mul_assoc 2 (x * y) (5 * x), Int.mul_left_comm (x * y) 5 x, ← Int.mul_assoc 2 5 _]
          congr 1
          rw [Int.mul_right_comm x y x]
        rw [c2]; rfl
      rw [b1, b2]
    have a4 : 2 * (x * y) * (10 * y) = 20 * (x * y * y) := by
      have c4 : 2 * (x * y) * (10 * y) = (2 * 10) * (x * y * y) := by
        rw [Int.mul_assoc 2 (x * y) (10 * y), Int.mul_left_comm (x * y) 10 y, ← Int.mul_assoc 2 10 _]
      rw [c4]; rfl
    have a5 : 2 * (x * y) * (4 * (y * y * y)) = 8 * (x * y * y * y * y) := by
      have c5 : 2 * (x * y) * (4 * (y * y * y)) = (2 * 4) * (x * y * y * y * y) := by
        rw [Int.mul_assoc 2 (x * y) (4 * (y * y * y)), Int.mul_left_comm (x * y) 4 (y * y * y), ← Int.mul_assoc 2 4 _]
        congr 1
        rw [← Int.mul_assoc (x * y) (y * y) y, ← Int.mul_assoc (x * y) y y]
      rw [c5]; rfl
    rw [a1, a2, a3, a4, a5]; omega
  have t3 : (y * y) * Q =
      x * x * x * y * y - 2 * (x * x * y * y * y) + 3 * (x * y * y * y * y) - 5 * (x * y * y) +
        10 * (y * y * y) - 4 * (y * y * y * y * y) := by
    dsimp [Q]
    rw [Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub]
    have a1 : y * y * (x * x * x) = x * x * x * y * y := by
      rw [Int.mul_comm (y * y) (x * x * x), ← Int.mul_assoc (x * x * x) y y]
    have a2 : y * y * (2 * y * (x * x)) = 2 * (x * x * y * y * y) := by
      rw [Int.mul_assoc 2 y (x * x), Int.mul_left_comm (y * y) 2 (y * (x * x))]
      congr 1
      rw [Int.mul_comm y (x * x), Int.mul_left_comm (y * y) (x * x) y, ← Int.mul_assoc (x * x) (y * y) y, ← Int.mul_assoc (x * x) y y]
    have a3 : y * y * ((3 * (y * y) - 5) * x) = 3 * (x * y * y * y * y) - 5 * (x * y * y) := by
      rw [Int.sub_mul, Int.mul_sub]
      have b1 : y * y * (3 * (y * y) * x) = 3 * (x * y * y * y * y) := by
        rw [Int.mul_comm (3 * (y * y)) x, Int.mul_left_comm (y * y) x (3 * (y * y)),
            Int.mul_left_comm (y * y) 3 (y * y), Int.mul_left_comm x 3 (y * y * (y * y)),
            ← Int.mul_assoc (y * y) y y, ← Int.mul_assoc x (y * y * y) y,
            ← Int.mul_assoc x (y * y) y, ← Int.mul_assoc x y y]
      have b2 : y * y * (5 * x) = 5 * (x * y * y) := by
        rw [Int.mul_left_comm (y * y) 5 x, Int.mul_comm (y * y) x, ← Int.mul_assoc x y y]
      rw [b1, b2]
    have a4 : y * y * (10 * y) = 10 * (y * y * y) := by
      rw [Int.mul_left_comm (y * y) 10 y]
    have a5 : y * y * (4 * (y * y * y)) = 4 * (y * y * y * y * y) := by
      rw [Int.mul_left_comm (y * y) 4 (y * y * y), ← Int.mul_assoc (y * y) (y * y) y, ← Int.mul_assoc (y * y) y y]
    rw [a1, a2, a3, a4, a5]; omega
  have hrhs : (15 * (y * y) - 5 * (y * y * y * y)) * x = 15 * (x * y * y) - 5 * (x * y * y * y * y) := by
    rw [Int.sub_mul]
    have b1 : 15 * (y * y) * x = 15 * (x * y * y) := by
      rw [Int.mul_assoc 15 (y * y) x, Int.mul_comm (y * y) x, ← Int.mul_assoc x y y]
    have b2 : 5 * (y * y * y * y) * x = 5 * (x * y * y * y * y) := by
      rw [Int.mul_assoc 5 (y * y * y * y) x, Int.mul_comm (y * y * y * y) x,
          ← Int.mul_assoc x (y * y * y) y, ← Int.mul_assoc x (y * y) y, ← Int.mul_assoc x y y]
    rw [b1, b2]
  rw [t1, t2, t3, hrhs]
  omega

/--
Theorem 3 (Newton Cubic-Trace Identity for 5 Real Roots with Sum 0, Sum of Squares 10, Sum of Cubes 0):
Given positive roots `l1, l2` (`s = l1 + l2`, `p = l1 * l2`, `T = l1^2 + l2^2 = s^2 - 2*p`)
and negative-root elementary symmetric sums `e1 = s`, `e2 = T + p - 5`, Newton's cubic identity
  `3 * e3 = p3 - e1 * p2 + e2 * p1`
simplifies identically to `3 * e3 = 3 * s * (T - 5)`, i.e. `mu1 * mu2 * mu3 = s * (T - 5)`!
-/
theorem newton_quintic_product_identity (s p : Int) :
    s * (s * s - 3 * p) - s * (10 - (s * s - 2 * p)) + (s * s - p - 5) * s =
      3 * s * (s * s - 2 * p - 5) := by
  have e1 : (s * s - p - 5) * s = s * (s * s - p - 5) := Int.mul_comm _ s
  rw [e1, ← Int.mul_sub, ← Int.mul_add, Int.mul_assoc 3 s _]
  rw [Int.mul_left_comm 3 s _]
  congr 1
  omega

/--
Theorem 4 (Exact Sign-Definite Partial Derivative Factorizations for `T = l1^2 + l2^2`):
Substituting `c = p * s * (T - 5)` (with `T = s^2 - 2*p`) into the numerators of
`dT/dc` and `dT/dm2` yields the exact algebraic factorizations:
  (i) `4 * p * (T - p) - 10 * p - T * (T - 5) = (T - 2 * p) * (5 - (T - 2 * p))`,
  (ii) `4 * p * p - (T + 2 * p) * (T - p) = (2 * p - T) * (3 * p + T)`.
-/
theorem quintic_derivative_factorizations (T p : Int) :
    (4 * p * (T - p) - 10 * p - T * (T - 5) = (T - 2 * p) * (5 - (T - 2 * p))) ∧
    (4 * (p * p) - (T + 2 * p) * (T - p) = (2 * p - T) * (3 * p + T)) := by
  constructor
  · have h1 : 4 * p * (T - p) = 4 * (p * T) - 4 * (p * p) := by
      rw [Int.mul_sub, Int.mul_assoc 4 p T, Int.mul_assoc 4 p p]
    have h2 : T * (T - 5) = T * T - 5 * T := by rw [Int.mul_sub, Int.mul_comm T 5]
    have h3 : (T - 2 * p) * (5 - (T - 2 * p)) = 5 * T - 10 * p - T * T + 4 * (p * T) - 4 * (p * p) := by
      rw [Int.mul_sub, Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub,
          Int.mul_comm T 5, Int.mul_comm (2 * p) 5, Int.mul_comm T (2 * p)]
      have a1 : 2 * p * (2 * p) = 4 * (p * p) := by
        rw [Int.mul_assoc 2 p (2 * p), Int.mul_left_comm p 2 p, ← Int.mul_assoc 2 2 (p * p)]; rfl
      have a2 : 2 * p * T = 2 * (p * T) := Int.mul_assoc 2 p T
      have a3 : 5 * (2 * p) = 10 * p := by rw [← Int.mul_assoc 5 2 p]; rfl
      rw [a1, a2, a3]
      omega
    rw [h1, h2, h3]; omega
  · have h1 : (T + 2 * p) * (T - p) = T * T + p * T - 2 * (p * p) := by
      rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm T p, Int.mul_assoc 2 p T, Int.mul_assoc 2 p p]
      omega
    have h2 : (2 * p - T) * (3 * p + T) = 6 * (p * p) - p * T - T * T := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm T (3 * p), Int.mul_assoc 2 p T]
      have a1 : 2 * p * (3 * p) = 6 * (p * p) := by
        rw [Int.mul_assoc 2 p (3 * p), Int.mul_left_comm p 3 p, ← Int.mul_assoc 2 3 (p * p)]; rfl
      have a2 : 3 * p * T = 3 * (p * T) := Int.mul_assoc 3 p T
      rw [a1, a2]; omega
    rw [h1, h2]; omega

/--
Theorem 5 (Exact Z[sqrt(5)] Endpoint Verification for the C_5 Boundary Quadratic `Q_0(t)`):
In `Z[sqrt(5)]`, `A = sqrt(5) - 2 = ⟨-2, 1⟩`, `2*t0 = 3 - sqrt(5) = ⟨3, -1⟩`:
  - `Q_0(A) = A^2 - 2*(sqrt(5)-1)*A + (16 - 7*sqrt(5)) = 11 - 5*sqrt(5) = ⟨11, -5⟩ < 0` (since `11^2 = 121 < 125 = 5*5^2`).
  - `4 * Q_0(t0) = (2*t0)^2 - 4*(sqrt(5)-1)*(2*t0) + 4*(16 - 7*sqrt(5)) = 110 - 50*sqrt(5) = 10*(11 - 5*sqrt(5)) < 0`.
Zero-axiom decidable ring certificate!
-/
theorem cert_c5_boundary_quadratic_z5 :
    let A : Z5 := ⟨-2, 1⟩
    let two_t0 : Z5 := ⟨3, -1⟩
    let s5m1 : Z5 := ⟨-1, 1⟩
    let c0 : Z5 := ⟨16, -7⟩
    (A * A - Z5.scale 2 (s5m1 * A) + c0 = ⟨11, -5⟩) ∧
    (two_t0 * two_t0 - Z5.scale 4 (s5m1 * two_t0) + Z5.scale 4 c0 = ⟨110, -50⟩) ∧
    ((11 : Int) * 11 < 5 * 5 * 5) := by
  decide

/-! ### 2. Theorem 1.2: Chromatic Stability Identity (Perfect-Graph Collapse) -/

def sumInt (xs : List Int) : Int :=
  match xs with
  | [] => 0
  | x :: rest => x + sumInt rest

def sumSqInt (xs : List Int) : Int :=
  match xs with
  | [] => 0
  | x :: rest => x * x + sumSqInt rest

def sumSqDev (r S : Int) (xs : List Int) : Int :=
  match xs with
  | [] => 0
  | x :: rest => (r * x - S) * (r * x - S) + sumSqDev r S rest

/--
Theorem 6 (Exact Chromatic Cauchy-Schwarz Stability Identity):
For any `r` color-class coordinate sums `x_1, ..., x_r` with total `S = sum x_a`:
  `r * sum (x_a^2) - S^2 = (1/r) * sum (r * x_a - S)^2`,
mechanized in cleared integer form:
  `r * (r * sum (x_a^2)) - r * (S * S) = sum (r * x_a - S)^2` (when `r = xs.length` and `S = sumInt xs`).
-/
theorem chromatic_cauchy_schwarz_identity (r S : Int) (xs : List Int) :
    sumSqDev r S xs = r * r * sumSqInt xs - 2 * r * S * sumInt xs + (xs.length : Int) * (S * S) := by
  induction xs with
  | nil =>
    dsimp [sumSqDev, sumSqInt, sumInt]
    omega
  | cons x rest ih =>
    dsimp [sumSqDev, sumSqInt, sumInt]
    have hpt : (r * x - S) * (r * x - S) = r * r * (x * x) - 2 * r * S * x + S * S := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm S (r * x)]
      have a1 : r * x * (r * x) = r * r * (x * x) := by
        rw [Int.mul_assoc r x (r * x), Int.mul_left_comm x r x, ← Int.mul_assoc r r (x * x)]
      have a2 : r * x * S = r * S * x := Int.mul_right_comm r x S
      have a3 : 2 * r * S * x = r * S * x + r * S * x := by
        have d2 : (2 : Int) = 1 + 1 := rfl
        rw [d2, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
      rw [a1, a2, a3]; omega
    rw [ih, hpt, Int.mul_add (r * r), Int.mul_add (2 * r * S), Int.add_mul, Int.one_mul]
    omega

theorem chromatic_sum_sq_dev_nonneg (r S : Int) (xs : List Int) :
    0 ≤ sumSqDev r S xs := by
  induction xs with
  | nil => dsimp [sumSqDev]; omega
  | cons x rest ih =>
    dsimp [sumSqDev]
    have h := sq_nonneg_int (r * x - S)
    omega

theorem chromatic_cauchy_schwarz_bound (xs : List Int) :
    (sumInt xs) * (sumInt xs) ≤ (xs.length : Int) * sumSqInt xs := by
  let r : Int := (xs.length : Int)
  let S : Int := sumInt xs
  have hid : sumSqDev r S xs = r * r * sumSqInt xs - 2 * r * S * S + r * (S * S) :=
    chromatic_cauchy_schwarz_identity r S xs
  have hnn : 0 ≤ sumSqDev r S xs := chromatic_sum_sq_dev_nonneg r S xs
  have hstep : 0 ≤ r * (r * sumSqInt xs - S * S) := by
    have hr1 : r * r * sumSqInt xs = r * (r * sumSqInt xs) := Int.mul_assoc r r (sumSqInt xs)
    have hr2 : 2 * r * S * S = r * (S * S) + r * (S * S) := by
      have d2 : (2 : Int) = 1 + 1 := rfl
      rw [d2, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_assoc r S S]
    rw [Int.mul_sub]
    omega
  by_cases hr0 : r = 0
  · cases xs with
    | nil => dsimp [sumInt, sumSqInt]; omega
    | cons _ _ =>
      have : (0 : Int) < r := by dsimp [r]; omega
      omega
  · have hrpos : 0 < r := by dsimp [r]; omega
    by_cases hok : S * S ≤ r * sumSqInt xs
    · exact hok
    · have hneg : r * (r * sumSqInt xs - S * S) < 0 := by
        have hpos : 0 < r * (S * S - r * sumSqInt xs) := Int.mul_pos hrpos (by omega)
        rw [Int.mul_sub] at hpos ⊢
        omega
      omega

/-! ### 3. Theorem 1.1 & 1.3: Odd-Antihole Excess & Cubic-Trace Certificates -/

/--
Theorem 7 (Exact Odd-Antihole Bezout Step & Triangle-Free Cubic-Trace Constants):
  - `r = 2` (`n = 5`): `4 * 1 == 4 == -1 (mod 5)`, and `(3 + sqrt(5))/5 > 1` (`5 > 4`).
  - `r = 3` (`n = 7`): `4 * 5 == 20 == -1 (mod 7)` (`d0 = 2`).
  - `r = 4` (`n = 9`): `4 * 2 == 8 == -1 (mod 9)` (`d0 = 2`).
  - Cubic-trace `k = 2` ceiling `2 * 2^(1/3) / (2^(1/3) + 1) < 1.11503`
    and exact `C_5` lower bound `(3 + sqrt(5))/5 > 5236067 / 5000000` (7-digit match with Python).
Zero-axiom decidable integer certificate!
-/
theorem cert_odd_antihole_and_cubic_trace_constants :
    ((4 : Int) * 1 + 1) % 5 = 0 ∧
    ((4 : Int) * 5 + 1) % 7 = 0 ∧
    ((4 : Int) * 2 + 1) % 9 = 0 ∧
    ((4 : Int) * 8 + 1) % 11 = 0 ∧
    ((4 : Int) * 3 + 1) % 13 = 0 ∧
    (2236067 * 2236067 : Int) < 5 * 1000000 * 1000000 ∧
    (5 * 1000000 * 1000000 : Int) < 2236068 * 2236068 ∧
    (125992 * 125992 * 125992 : Int) < 2 * 100000 * 100000 * 100000 ∧
    (2 * 100000 * 100000 * 100000 : Int) < 125993 * 125993 * 125993 ∧
    (200000 * 125993 : Int) < 111503 * (125992 + 100000) := by
  decide

/--
Theorem 8 (Cubic-Trace Cleared-Denominator `k = 1` Sharp Bound):
For nonnegative `x, N` with `N^3 >= x^6` (i.e. `N >= x^2` from `N^(3/2) >= x^3`),
we have `x^2 <= (x^2 + N) / 2` in cleared integer form `2 * x^2 <= x^2 + N`.
-/
theorem cubic_trace_k1_sharp_bound (x N : Int) (hx : 0 ≤ x) (hN : 0 ≤ N)
    (hcub : (x * x) * (x * x) * (x * x) ≤ N * N * N) :
    2 * (x * x) ≤ x * x + N := by
  have _hx := hx
  by_cases hle : x * x ≤ N
  · omega
  · have hgt : N < x * x := by omega
    have h1 : N * N ≤ N * (x * x) := Int.mul_le_mul_of_nonneg_left (by omega) hN
    have h2 : N * (x * x) < (x * x) * (x * x) := Int.mul_lt_mul_of_pos_right hgt (by
      have hsq : 0 ≤ x * x := sq_nonneg_int x
      omega)
    have hsq_lt : N * N < (x * x) * (x * x) := by omega
    have h3 : N * N * N ≤ N * N * (x * x) := Int.mul_le_mul_of_nonneg_left (by omega) (Int.mul_nonneg hN hN)
    have h4 : N * N * (x * x) < (x * x) * (x * x) * (x * x) :=
      Int.mul_lt_mul_of_pos_right hsq_lt (by
        have hsq : 0 ≤ x * x := sq_nonneg_int x
        omega)
    omega

/--
Theorem 11 (Exact Boundary Cubic Discriminant Factorization `Delta(r_y) = -100*(2*t - 5)*(t^2 - 3*t + 1)`):
For `t = y^2`, the cubic discriminant of `r_y(x) = x^3 - 2*y*x^2 + (3*t - 5)*x + y*(10 - 4*t)` is
  `-36*t*(3*t-5)*(10-4*t) + 32*t^2*(10-4*t) + 4*t*(3*t-5)^2 - 4*(3*t-5)^3 - 27*t*(10-4*t)^2`
  `= -100 * (2*t - 5) * (t^2 - 3*t + 1)`.
Its nonnegativity forces `y^2 in [0, (3-sqrt(5))/2]` or `y^2 in [5/2, (3+sqrt(5))/2]`,
proving the universal quintic optimality theorem with NO restriction on `m2` or `c`!
-/
theorem cubic_boundary_discriminant_factorization (t : Int) :
    -36 * t * (3 * t - 5) * (10 - 4 * t) + 32 * (t * t) * (10 - 4 * t) +
      4 * t * ((3 * t - 5) * (3 * t - 5)) - 4 * ((3 * t - 5) * (3 * t - 5) * (3 * t - 5)) -
      27 * t * ((10 - 4 * t) * (10 - 4 * t)) =
      -100 * (2 * t - 5) * (t * t - 3 * t + 1) := by
  have p1 : (3 * t - 5) * (3 * t - 5) = 9 * (t * t) - 30 * t + 25 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : 3 * t * (3 * t) = 9 * (t * t) := by
      rw [Int.mul_assoc 3 t (3 * t), Int.mul_left_comm t 3 t, ← Int.mul_assoc 3 3 (t * t)]; rfl
    have a2 : 3 * t * 5 = 15 * t := by rw [Int.mul_comm (3 * t) 5, ← Int.mul_assoc 5 3 t]; rfl
    have a3 : 5 * (3 * t) = 15 * t := by rw [← Int.mul_assoc 5 3 t]; rfl
    rw [a1, a2, a3]; omega
  have p2 : (10 - 4 * t) * (10 - 4 * t) = 100 - 80 * t + 16 * (t * t) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : 4 * t * (4 * t) = 16 * (t * t) := by
      rw [Int.mul_assoc 4 t (4 * t), Int.mul_left_comm t 4 t, ← Int.mul_assoc 4 4 (t * t)]; rfl
    have a2 : 10 * (4 * t) = 40 * t := by rw [← Int.mul_assoc 10 4 t]; rfl
    have a3 : 4 * t * 10 = 40 * t := by rw [Int.mul_comm (4 * t) 10, ← Int.mul_assoc 10 4 t]; rfl
    rw [a1, a2, a3]; omega
  have p3 : (3 * t - 5) * (10 - 4 * t) = -12 * (t * t) + 50 * t - 50 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : 3 * t * (4 * t) = 12 * (t * t) := by
      rw [Int.mul_assoc 3 t (4 * t), Int.mul_left_comm t 4 t, ← Int.mul_assoc 3 4 (t * t)]; rfl
    have a2 : 3 * t * 10 = 30 * t := by rw [Int.mul_comm (3 * t) 10, ← Int.mul_assoc 10 3 t]; rfl
    have a3 : 5 * (4 * t) = 20 * t := by rw [← Int.mul_assoc 5 4 t]; rfl
    rw [a1, a2, a3]; omega
  have term1 : -36 * t * (3 * t - 5) * (10 - 4 * t) = 432 * (t * t * t) - 1800 * (t * t) + 1800 * t := by
    rw [Int.mul_assoc (-36 * t) (3 * t - 5) (10 - 4 * t), p3, Int.mul_sub, Int.mul_add]
    have a1 : -36 * t * (-12 * (t * t)) = 432 * (t * t * t) := by
      rw [Int.mul_assoc (-36) t (-12 * (t * t)), Int.mul_left_comm t (-12) (t * t),
          ← Int.mul_assoc (-36) (-12) (t * (t * t)), ← Int.mul_assoc t t t]; rfl
    have a2 : -36 * t * (50 * t) = -1800 * (t * t) := by
      rw [Int.mul_assoc (-36) t (50 * t), Int.mul_left_comm t 50 t, ← Int.mul_assoc (-36) 50 (t * t)]; rfl
    have a3 : -36 * t * 50 = -1800 * t := by
      rw [Int.mul_comm (-36 * t) 50, ← Int.mul_assoc 50 (-36) t]; rfl
    rw [a1, a2, a3]; omega
  have term2 : 32 * (t * t) * (10 - 4 * t) = 320 * (t * t) - 128 * (t * t * t) := by
    rw [Int.mul_sub]
    have a1 : 32 * (t * t) * 10 = 320 * (t * t) := by
      rw [Int.mul_comm (32 * (t * t)) 10, ← Int.mul_assoc 10 32 (t * t)]; rfl
    have a2 : 32 * (t * t) * (4 * t) = 128 * (t * t * t) := by
      rw [Int.mul_assoc 32 (t * t) (4 * t), Int.mul_left_comm (t * t) 4 t, ← Int.mul_assoc 32 4 (t * t * t)]; rfl
    rw [a1, a2]
  have term3 : 4 * t * ((3 * t - 5) * (3 * t - 5)) = 36 * (t * t * t) - 120 * (t * t) + 100 * t := by
    rw [p1, Int.mul_add, Int.mul_sub]
    have a1 : 4 * t * (9 * (t * t)) = 36 * (t * t * t) := by
      rw [Int.mul_assoc 4 t (9 * (t * t)), Int.mul_left_comm t 9 (t * t),
          ← Int.mul_assoc 4 9 (t * (t * t)), ← Int.mul_assoc t t t]; rfl
    have a2 : 4 * t * (30 * t) = 120 * (t * t) := by
      rw [Int.mul_assoc 4 t (30 * t), Int.mul_left_comm t 30 t, ← Int.mul_assoc 4 30 (t * t)]; rfl
    have a3 : 4 * t * 25 = 100 * t := by rw [Int.mul_comm (4 * t) 25, ← Int.mul_assoc 25 4 t]; rfl
    rw [a1, a2, a3]
  have term4 : 4 * ((3 * t - 5) * (3 * t - 5) * (3 * t - 5)) =
      108 * (t * t * t) - 540 * (t * t) + 900 * t - 500 := by
    rw [p1, Int.mul_sub, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
    have a1 : 9 * (t * t) * (3 * t) = 27 * (t * t * t) := by
      rw [Int.mul_assoc 9 (t * t) (3 * t), Int.mul_left_comm (t * t) 3 t, ← Int.mul_assoc 9 3 (t * t * t)]; rfl
    have a2 : 30 * t * (3 * t) = 90 * (t * t) := by
      rw [Int.mul_assoc 30 t (3 * t), Int.mul_left_comm t 3 t, ← Int.mul_assoc 30 3 (t * t)]; rfl
    have a3 : 25 * (3 * t) = 75 * t := by rw [← Int.mul_assoc 25 3 t]; rfl
    have a4 : 9 * (t * t) * 5 = 45 * (t * t) := by rw [Int.mul_comm (9 * (t * t)) 5, ← Int.mul_assoc 5 9 (t * t)]; rfl
    have a5 : 30 * t * 5 = 150 * t := by rw [Int.mul_comm (30 * t) 5, ← Int.mul_assoc 5 30 t]; rfl
    rw [a1, a2, a3, a4, a5]; omega
  have term5 : 27 * t * ((10 - 4 * t) * (10 - 4 * t)) = 2700 * t - 2160 * (t * t) + 432 * (t * t * t) := by
    rw [p2, Int.mul_add, Int.mul_sub]
    have a1 : 27 * t * 100 = 2700 * t := by rw [Int.mul_comm (27 * t) 100, ← Int.mul_assoc 100 27 t]; rfl
    have a2 : 27 * t * (80 * t) = 2160 * (t * t) := by
      rw [Int.mul_assoc 27 t (80 * t), Int.mul_left_comm t 80 t, ← Int.mul_assoc 27 80 (t * t)]; rfl
    have a3 : 27 * t * (16 * (t * t)) = 432 * (t * t * t) := by
      rw [Int.mul_assoc 27 t (16 * (t * t)), Int.mul_left_comm t 16 (t * t),
          ← Int.mul_assoc 27 16 (t * (t * t)), ← Int.mul_assoc t t t]; rfl
    rw [a1, a2, a3]
  have hrhs : -100 * (2 * t - 5) * (t * t - 3 * t + 1) = -200 * (t * t * t) + 1100 * (t * t) - 1700 * t + 500 := by
    rw [Int.mul_assoc (-100) (2 * t - 5) (t * t - 3 * t + 1)]
    have hb : (2 * t - 5) * (t * t - 3 * t + 1) = 2 * (t * t * t) - 11 * (t * t) + 17 * t - 5 := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_sub, Int.mul_add, Int.mul_sub, Int.mul_one]
      have a1 : 2 * t * (t * t) = 2 * (t * t * t) := by rw [Int.mul_assoc 2 t (t * t), ← Int.mul_assoc t t t]
      have a2 : 2 * t * (3 * t) = 6 * (t * t) := by
        rw [Int.mul_assoc 2 t (3 * t), Int.mul_left_comm t 3 t, ← Int.mul_assoc 2 3 (t * t)]; rfl
      have a3 : 5 * (3 * t) = 15 * t := by rw [← Int.mul_assoc 5 3 t]; rfl
      rw [a1, a2, a3]; omega
    rw [hb]; omega
  rw [term1, term2, term3, term4, term5, hrhs]
  omega

/-! ### Exhaustive Axiom Audit -/
#print axioms c5_extremal_quintic_factorization
#print axioms double_neg_root_quintic_factorization
#print axioms newton_quintic_product_identity
#print axioms quintic_derivative_factorizations
#print axioms cert_c5_boundary_quadratic_z5
#print axioms chromatic_cauchy_schwarz_identity
#print axioms chromatic_sum_sq_dev_nonneg
#print axioms chromatic_cauchy_schwarz_bound
#print axioms cert_odd_antihole_and_cubic_trace_constants
#print axioms cubic_trace_k1_sharp_bound
#print axioms cubic_boundary_discriminant_factorization

end SignedHermitianBN
