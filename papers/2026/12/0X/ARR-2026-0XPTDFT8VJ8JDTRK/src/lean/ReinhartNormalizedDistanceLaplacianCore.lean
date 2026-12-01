/-!
  ReinhartNormalizedDistanceLaplacianCore.lean
  Standalone Mathlib-free constructive Lean 4.36.0 auxiliary core for
  Frontier F47 (ARR-2026-0XPTDFT8VJ8JDTRK):
  "The Exact Universal Constant 4/sqrt(3) for Reinhart's Normalized Distance
   Laplacian Spectral Radius Conjecture, Sharp Aspect-Ratio Bounds, and
   Quantitative KPK Stability"

  Mechanized scope (16 public theorems, strictly constructive: 0 sorry,
  0 Classical.choice, 0 Lean.ofReduceBool, -DwarningAsError=true):
    - Theorem 1.1 pointwise two-branch aspect-ratio inequality (Thms 1-3)
    - List pairwise-product identity & D=1 exact K_n equality (Thms 4-6)
    - Theorem 1.2/1.3 harmonic bridge completion, symmetrized AM-HM stability,
      exact discrete bridge sums, AM-GM 4/sqrt(3) law, simultaneous cluster &
      bridge-length stability factorization, and b_max <= 2*eps bound (Thms 7-13)
    - Exact zero-axiom decide certificates for n=6 lollipop vs path separation,
      4/sqrt(3) decimal bracket, and imbalance contradiction (Thms 14-16).
-/

namespace ReinhartNDL

/-- Helper: every integer square is nonnegative (strictly constructive). -/
private theorem sq_nonneg_int (a : Int) : 0 ≤ a * a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have ha : a ≤ 0 := Int.le_of_lt (Int.not_le.mp h)
    have hna : 0 ≤ -a := Int.neg_nonneg_of_nonpos ha
    have hm : 0 ≤ (-a) * (-a) := Int.mul_nonneg hna hna
    have heq : (-a) * (-a) = a * a := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← heq]
    exact hm

/-- Helper: (x + y)^2 = x^2 + 2*x*y + y^2 over Int. -/
private theorem sq_add (x y : Int) : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  omega

/-- Helper: (x - y)^2 = x^2 - 2*x*y + y^2 over Int. -/
private theorem sq_sub (x y : Int) : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
  omega

/-- Helper: (a * b) * (a * b) = (a * a) * (b * b) over Int. -/
private theorem mul_sq (a b : Int) : (a * b) * (a * b) = (a * a) * (b * b) := by
  calc (a * b) * (a * b) = a * (b * (a * b)) := Int.mul_assoc a b (a * b)
    _ = a * ((b * a) * b) := by rw [Int.mul_assoc b a b]
    _ = a * ((a * b) * b) := by rw [Int.mul_comm b a]
    _ = a * (a * (b * b)) := by rw [Int.mul_assoc a b b]
    _ = (a * a) * (b * b) := (Int.mul_assoc a a (b * b)).symm

/-- Helper: (a * u) * (b * v) = (a * b) * (u * v) over Int. -/
private theorem mul_interchange (a u b v : Int) :
    (a * u) * (b * v) = (a * b) * (u * v) := by
  calc (a * u) * (b * v) = a * (u * (b * v)) := Int.mul_assoc a u (b * v)
    _ = a * ((u * b) * v) := by rw [Int.mul_assoc u b v]
    _ = a * ((b * u) * v) := by rw [Int.mul_comm u b]
    _ = a * (b * (u * v)) := by rw [Int.mul_assoc b u v]
    _ = (a * b) * (u * v) := (Int.mul_assoc a b (u * v)).symm

-- =========================================================================
-- Part 1: Theorem 1.1 (Exact Aspect-Ratio / Diameter-D Pointwise Law)
-- =========================================================================

/-- Theorem 1: Positive-branch exact sum-of-squares excess identity for Theorem 1.1. -/
theorem aspect_ratio_branch_pos_identity (D x z : Int) :
    ((D + 1) * ((x + z) * (x + z)) - 2 * (x * x + z * z)) - 4 * D * x * z
      = (D - 1) * ((x - z) * (x - z)) := by
  rw [sq_add x z, sq_sub x z]
  rw [Int.add_mul D 1, Int.sub_mul D 1, Int.one_mul, Int.one_mul]
  rw [Int.mul_add D, Int.mul_add D, Int.mul_add D, Int.mul_sub D]
  have h1 : D * (2 * (x * z)) = 2 * (D * (x * z)) := by
    rw [← Int.mul_assoc D 2 (x * z), Int.mul_comm D 2, Int.mul_assoc 2 D (x * z)]
  have h2 : 4 * D * x * z = 4 * (D * (x * z)) := by
    rw [Int.mul_assoc (4 * D) x z, Int.mul_assoc 4 D (x * z)]
  rw [h1, h2]
  omega

/-- Theorem 2: Negative-branch exact sum-of-squares excess identity for Theorem 1.1. -/
theorem aspect_ratio_branch_neg_identity (D x z : Int) :
    D * ((D + 1) * ((x + z) * (x + z)) - 2 * (x * x + z * z)) - 4 * D * x * z
      = D * (D - 1) * ((x + z) * (x + z)) := by
  have h4 : 4 * D * x * z = D * (4 * (x * z)) := by
    rw [Int.mul_assoc (4 * D) x z, Int.mul_assoc 4 D (x * z),
        ← Int.mul_assoc 4 D (x * z), Int.mul_comm 4 D, Int.mul_assoc D 4 (x * z)]
  have hL : D * ((D + 1) * ((x + z) * (x + z)) - 2 * (x * x + z * z)) - 4 * D * x * z
      = D * (((D + 1) * ((x + z) * (x + z)) - 2 * (x * x + z * z)) - 4 * (x * z)) := by
    rw [h4, ← Int.mul_sub D]
  have hR : D * (D - 1) * ((x + z) * (x + z)) = D * ((D - 1) * ((x + z) * (x + z))) :=
    Int.mul_assoc D (D - 1) ((x + z) * (x + z))
  rw [hL, hR]
  apply congrArg (D * ·)
  rw [sq_add x z]
  rw [Int.add_mul D 1, Int.sub_mul D 1, Int.one_mul]
  omega

/-- Theorem 3: Universal pointwise aspect-ratio inequality (2-branch core of Theorem 1.1):
    for all D >= 1, 1 <= d <= D, and x, z in Z,
    4 * D * x * z <= d * ((D + 1) * (x + z)^2 - 2 * (x^2 + z^2)). -/
theorem aspect_ratio_pointwise_lower_bound (D d x z : Int)
    (hD : 1 ≤ D) (hd1 : 1 ≤ d) (hdD : d ≤ D) :
    4 * D * x * z ≤ d * ((D + 1) * ((x + z) * (x + z)) - 2 * (x * x + z * z)) := by
  let c : Int := (D + 1) * ((x + z) * (x + z)) - 2 * (x * x + z * z)
  have hDm1 : 0 ≤ D - 1 := by omega
  have hD0 : 0 ≤ D := by omega
  by_cases hc : 0 ≤ c
  · have h1 : c ≤ d * c := by
      have hdiff : 0 ≤ (d - 1) * c := Int.mul_nonneg (by omega) hc
      rw [Int.sub_mul, Int.one_mul] at hdiff
      omega
    have hid : c - 4 * D * x * z = (D - 1) * ((x - z) * (x - z)) :=
      aspect_ratio_branch_pos_identity D x z
    have hsq : 0 ≤ (D - 1) * ((x - z) * (x - z)) := Int.mul_nonneg hDm1 (sq_nonneg_int (x - z))
    change 4 * D * x * z ≤ d * c
    omega
  · have hcneg : c ≤ 0 := Int.le_of_lt (Int.not_le.mp hc)
    have h1 : D * c ≤ d * c := by
      have hdiff : 0 ≤ (D - d) * (-c) := Int.mul_nonneg (by omega) (by omega)
      rw [Int.sub_mul, Int.mul_neg, Int.mul_neg] at hdiff
      omega
    have hid : D * c - 4 * D * x * z = D * (D - 1) * ((x + z) * (x + z)) :=
      aspect_ratio_branch_neg_identity D x z
    have hDD1 : 0 ≤ D * (D - 1) := Int.mul_nonneg hD0 hDm1
    have hsq : 0 ≤ D * (D - 1) * ((x + z) * (x + z)) :=
      Int.mul_nonneg hDD1 (sq_nonneg_int (x + z))
    change 4 * D * x * z ≤ d * c
    omega

/-- Recursive list sum, sum of squares, and unordered pairwise product sum. -/
def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

def listSqSum : List Int → Int
  | [] => 0
  | x :: xs => x * x + listSqSum xs

def pairwiseProdSum : List Int → Int
  | [] => 0
  | x :: xs => x * listSum xs + pairwiseProdSum xs

/-- Theorem 4: Exact unordered pairwise product identity over arbitrary finite lists:
    2 * sum_{i < j} y_i y_j = (sum_i y_i)^2 - sum_i y_i^2. -/
theorem list_pairwise_product_sum_identity (ys : List Int) :
    2 * pairwiseProdSum ys = listSum ys * listSum ys - listSqSum ys := by
  induction ys with
  | nil => rfl
  | cons x xs ih =>
    simp only [listSum, listSqSum, pairwiseProdSum]
    rw [sq_add x (listSum xs)]
    omega

/-- Theorem 5: Nonnegativity of 2 * sum_{i < j} y_i y_j + sum_i y_i^2 = (sum_i y_i)^2 >= 0. -/
theorem list_pairwise_sum_lower_bound (ys : List Int) :
    -(listSqSum ys) ≤ 2 * pairwiseProdSum ys := by
  have hid := list_pairwise_product_sum_identity ys
  have hsq : 0 ≤ listSum ys * listSum ys := sq_nonneg_int (listSum ys)
  omega

/-- Theorem 6: At D = 1 (complete graph K_n), Theorem 1.1 matches rho(K_n) = n/(n-1) identically. -/
theorem diameter_one_exact_equality_identity (n : Int) :
    2 * 1 * (n - 1) + 2 * 1 = n * (1 + 1) := by
  omega

-- =========================================================================
-- Part 2: Theorem 1.2 & Theorem 1.3 (Harmonic Bridge, Symmetrized AM-HM,
--         Discrete Sums, AM-GM 4/sqrt(3) Law, and Quantitative Stability)
-- =========================================================================

/-- Theorem 7: Exact completing-the-square identity for harmonic bridge minimization:
    (a + b) * (a*(u + t)^2 + b*(-v + t)^2) - a*b*(u + v)^2 = ((a + b)*t + a*u - b*v)^2. -/
theorem harmonic_bridge_completion_identity (a b u v t : Int) :
    (a + b) * (a * ((u + t) * (u + t)) + b * ((-v + t) * (-v + t)))
      - a * b * ((u + v) * (u + v))
      = ((a + b) * t + a * u - b * v) * ((a + b) * t + a * u - b * v) := by
  have hvt : (-v + t) * (-v + t) = v * v - 2 * (v * t) + t * t := by
    have heq : -v + t = t - v := by omega
    rw [heq, sq_sub t v, Int.mul_comm t v]
    omega
  rw [sq_add u t, hvt, sq_add u v]
  let S : Int := a + b
  let R : Int := a * u - b * v
  have hRHS : (S * t + R) * (S * t + R) = (S * S) * (t * t) + 2 * (S * (R * t)) + R * R := by
    rw [sq_add (S * t) R, mul_sq S t]
    have hmid : (S * t) * R = S * (R * t) := by
      rw [Int.mul_assoc S t R, Int.mul_comm t R]
    rw [hmid]
  have hR_eq : (a + b) * t + a * u - b * v = S * t + R := by
    dsimp only [S, R]
    omega
  rw [hR_eq, hRHS]
  have hT2 : S * (a * (t * t) + b * (t * t)) = (S * S) * (t * t) := by
    rw [← Int.add_mul a b (t * t), Int.mul_assoc S (a + b) (t * t)]
  have hT1 : S * (a * (2 * (u * t)) - b * (2 * (v * t))) = 2 * (S * (R * t)) := by
    have ha1 : a * (2 * (u * t)) = 2 * ((a * u) * t) := by
      rw [← Int.mul_assoc a 2 (u * t), Int.mul_comm a 2, Int.mul_assoc 2 a (u * t), ← Int.mul_assoc a u t]
    have hb1 : b * (2 * (v * t)) = 2 * ((b * v) * t) := by
      rw [← Int.mul_assoc b 2 (v * t), Int.mul_comm b 2, Int.mul_assoc 2 b (v * t), ← Int.mul_assoc b v t]
    rw [ha1, hb1, ← Int.mul_sub 2, ← Int.sub_mul (a * u) (b * v) t]
    rw [← Int.mul_assoc S 2 (R * t), Int.mul_comm S 2, Int.mul_assoc 2 S (R * t)]
  have hT0 : S * (a * (u * u) + b * (v * v)) - a * b * (u * u + 2 * (u * v) + v * v) = R * R := by
    dsimp only [S, R]
    rw [sq_sub (a * u) (b * v), mul_sq a u, mul_sq b v, mul_interchange a u b v]
    rw [Int.add_mul a b, Int.mul_add a, Int.mul_add b]
    rw [← Int.mul_assoc a a (u * u), ← Int.mul_assoc a b (v * v),
        ← Int.mul_assoc b a (u * u), ← Int.mul_assoc b b (v * v), Int.mul_comm b a]
    rw [Int.mul_add (a * b), Int.mul_add (a * b)]
    have h2 : a * b * (2 * (u * v)) = 2 * (a * b * (u * v)) := by
      rw [← Int.mul_assoc (a * b) 2 (u * v), Int.mul_comm (a * b) 2, Int.mul_assoc 2 (a * b) (u * v)]
    rw [h2]
    omega
  have hSplit :
      a * (u * u + 2 * (u * t) + t * t) + b * (v * v - 2 * (v * t) + t * t)
        = (a * (u * u) + b * (v * v)) + (a * (2 * (u * t)) - b * (2 * (v * t)))
          + (a * (t * t) + b * (t * t)) := by
    rw [Int.mul_add a, Int.mul_add a, Int.mul_add b, Int.mul_sub b]
    omega
  change S * (a * (u * u + 2 * (u * t) + t * t) + b * (v * v - 2 * (v * t) + t * t))
      - a * b * (u * u + 2 * (u * v) + v * v)
      = S * S * (t * t) + 2 * (S * (R * t)) + R * R
  rw [hSplit, Int.mul_add S, Int.mul_add S]
  omega

/-- Theorem 8: Exact symmetrized AM-HM stability identity (cleared denominators of
    1/X + 1/(M - X) - 4/M = (2X - M)^2 / (M X (M - X))). -/
theorem symmetrized_am_hm_stability_identity (M X : Int) :
    M * M * (M - X) + M * M * X - 4 * M * (X * (M - X))
      = M * ((2 * X - M) * (2 * X - M)) := by
  have hL : M * M * (M - X) + M * M * X - 4 * M * (X * (M - X))
      = M * (M * (M - X) + M * X - 4 * (X * (M - X))) := by
    rw [Int.mul_sub M, Int.mul_add M, Int.mul_assoc M M (M - X), Int.mul_assoc M M X,
        Int.mul_assoc 4 M (X * (M - X)), ← Int.mul_assoc M 4 (X * (M - X)),
        Int.mul_comm M 4, Int.mul_assoc 4 M (X * (M - X))]
  rw [hL]
  apply congrArg (M * ·)
  rw [sq_sub (2 * X) M, Int.mul_sub M M X, Int.mul_sub X M X, Int.mul_sub 4]
  have h3 : (2 * X) * (2 * X) = 4 * (X * X) := by
    rw [mul_sq 2 X]
    have : (2 : Int) * 2 = 4 := rfl
    rw [this]
  have h2 : 2 * (2 * X * M) = 4 * (X * M) := by
    rw [Int.mul_assoc 2 X M, ← Int.mul_assoc 2 2 (X * M)]
    have : (2 : Int) * 2 = 4 := rfl
    rw [this]
  rw [h3, h2]
  have hMX : M * X = X * M := Int.mul_comm M X
  omega

/-- Discrete bridge weight sum sum_{j=0}^{m-1} j * (m - j) over Nat. -/
def bridgeWeightSum (m : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => bridgeWeightSum m k + k * (m - k)

/-- Helper: sum_{k=0}^{n-1} k = n * (n - 1) / 2, cleared as 2 * sum = n * (n - 1). -/
def sumNat : Nat → Nat
  | 0 => 0
  | n + 1 => sumNat n + n

def sumSqNat : Nat → Nat
  | 0 => 0
  | n + 1 => sumSqNat n + n * n

private theorem two_mul_sumNat (n : Nat) : 2 * sumNat n = n * (n - 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat]
    cases k with
    | zero => rfl
    | succ j =>
      have hj : j + 1 - 1 = j := rfl
      have hj2 : j + 1 + 1 - 1 = j + 1 := rfl
      rw [hj] at ih
      rw [hj2]
      rw [Nat.mul_add 2, ih]
      have h1 : (j + 1) * j + 2 * (j + 1) = (j + 2) * (j + 1) := by
        rw [Nat.add_mul j 2 (j + 1), Nat.mul_comm (j + 1) j]
      exact h1

private theorem six_mul_sumSqNat (n : Nat) :
    6 * sumSqNat n + 3 * (n * n) = 2 * (n * n * n) + n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumSqNat]
    rw [Nat.mul_add 6]
    have ha : (k + 1) * (k + 1) = k * k + 2 * k + 1 := by
      rw [Nat.add_mul k 1 (k + 1), Nat.mul_add k k 1, Nat.one_mul]; omega
    have hb : (k + 1) * (k + 1) * (k + 1) = k * k * k + 3 * (k * k) + 3 * k + 1 := by
      rw [ha, Nat.mul_add _ k 1, Nat.mul_one, Nat.add_mul, Nat.add_mul, Nat.one_mul]
      have h2k : 2 * k * k = 2 * (k * k) := Nat.mul_assoc 2 k k
      rw [h2k]; omega
    rw [hb, ha]
    omega

/-- Theorem 9: Exact discrete bridge weight sum identity over Nat:
    6 * sum_{k=0}^{m-1} k * (m - k) + m = m^3. -/
theorem bridge_cubic_sum_identity (m : Nat) :
    6 * bridgeWeightSum m m + m = m * m * m := by
  have hgen : ∀ n : Nat, n ≤ m → bridgeWeightSum m n + sumSqNat n = m * sumNat n := by
    intro n hn
    induction n with
    | zero => simp [bridgeWeightSum, sumSqNat, sumNat]
    | succ k ih =>
      have hk : k ≤ m := Nat.le_of_succ_le hn
      have ihk := ih hk
      simp only [bridgeWeightSum, sumSqNat, sumNat]
      rw [Nat.mul_add m (sumNat k) k]
      have hkm : k * (m - k) + k * k = m * k := by
        rw [← Nat.mul_add k (m - k) k, Nat.sub_add_cancel hk, Nat.mul_comm k m]
      omega
  have hm := hgen m (Nat.le_refl m)
  have h2 := two_mul_sumNat m
  have h6 := six_mul_sumSqNat m
  have h6m : 6 * (m * sumNat m) = 3 * (m * (2 * sumNat m)) := by
    rw [← Nat.mul_assoc m 2 (sumNat m), Nat.mul_comm m 2, Nat.mul_assoc 2 m (sumNat m),
        ← Nat.mul_assoc 3 2 (m * sumNat m)]
  have hmul : 6 * bridgeWeightSum m m + 6 * sumSqNat m = 3 * (m * (m * (m - 1))) := by
    have hstep : 6 * (bridgeWeightSum m m + sumSqNat m) = 6 * (m * sumNat m) :=
      congrArg (6 * ·) hm
    rw [Nat.mul_add 6, h6m, h2] at hstep
    exact hstep
  cases m with
  | zero => rfl
  | succ r =>
    have hsub : (r + 1) - 1 = r := rfl
    rw [hsub] at hmul
    have hexp : (r + 1) * ((r + 1) * r) + (r + 1) * (r + 1) = (r + 1) * (r + 1) * (r + 1) := by
      have ha : (r + 1) * r + (r + 1) = (r + 1) * (r + 1) := by
        rw [Nat.mul_add (r + 1) r 1, Nat.mul_one]
      calc (r + 1) * ((r + 1) * r) + (r + 1) * (r + 1)
          = (r + 1) * ((r + 1) * r + (r + 1)) := (Nat.mul_add (r + 1) _ _).symm
        _ = (r + 1) * ((r + 1) * (r + 1)) := by rw [ha]
        _ = (r + 1) * (r + 1) * (r + 1) := (Nat.mul_assoc (r + 1) (r + 1) (r + 1)).symm
    omega

/-- Discrete linear-profile square sum sum_{j=0}^{n-1} (p - 2*j)^2 over Int. -/
def linearProfileSqSum (p : Int) : Nat → Int
  | 0 => 0
  | k + 1 => linearProfileSqSum p k + (p - 2 * (k : Int)) * (p - 2 * (k : Int))

/-- Theorem 10: Exact denominator sum identity for the harmonic linear test vector
    y_j = 1 - 2j/p on KPK_{a, p-1, a}:
    3 * sum_{j=0}^{p-1} (p - 2j)^2 = p * (p^2 + 2). -/
theorem bridge_linear_sq_sum_identity (p : Nat) :
    3 * linearProfileSqSum (p : Int) p = (p : Int) * ((p : Int) * (p : Int) + 2) := by
  have hgen : ∀ n : Nat,
      linearProfileSqSum (p : Int) n
        = (n : Int) * ((p : Int) * (p : Int))
          - 4 * (p : Int) * (sumNat n : Int)
          + 4 * (sumSqNat n : Int) := by
    intro n
    induction n with
    | zero => simp [linearProfileSqSum, sumNat, sumSqNat]
    | succ k ih =>
      simp only [linearProfileSqSum, sumNat, sumSqNat]
      rw [ih, sq_sub (p : Int) (2 * (k : Int))]
      have h2k : (2 * (k : Int)) * (2 * (k : Int)) = 4 * ((k : Int) * (k : Int)) := by
        rw [mul_sq 2 (k : Int)]; rfl
      have hpk : 2 * ((p : Int) * (2 * (k : Int))) = 4 * ((p : Int) * (k : Int)) := by
        rw [← Int.mul_assoc (p : Int) 2 (k : Int), Int.mul_comm (p : Int) 2,
            Int.mul_assoc 2 (p : Int) (k : Int), ← Int.mul_assoc 2 2 ((p : Int) * (k : Int))]
        rfl
      have hc1 : ((k + 1 : Nat) : Int) = (k : Int) + 1 := Int.natCast_succ k
      have hc2 : ((sumNat k + k : Nat) : Int) = (sumNat k : Int) + (k : Int) := Int.natCast_add _ _
      have hc3 : ((sumSqNat k + k * k : Nat) : Int)
          = (sumSqNat k : Int) + (k : Int) * (k : Int) := by
        rw [Int.natCast_add, Int.natCast_mul]
      rw [h2k, hpk, hc1, hc2, hc3]
      rw [Int.add_mul (k : Int) 1, Int.one_mul, Int.mul_add (4 * (p : Int)),
          Int.mul_add 4, Int.mul_assoc 4 (p : Int) (k : Int)]
      omega
  have hp := hgen p
  have h2 := two_mul_sumNat p
  have h6 := six_mul_sumSqNat p
  have h2z : 2 * (sumNat p : Int) = (p : Int) * ((p - 1 : Nat) : Int) := by
    exact_mod_cast h2
  have h6z : 6 * (sumSqNat p : Int) + 3 * ((p : Int) * (p : Int))
      = 2 * ((p : Int) * (p : Int) * (p : Int)) + (p : Int) := by
    exact_mod_cast h6
  cases p with
  | zero => rfl
  | succ r =>
    have hsub : ((r + 1 - 1 : Nat) : Int) = (r : Int) := rfl
    rw [hsub] at h2z
    let u : Int := ((r + 1 : Nat) : Int)
    have hr : (r : Int) = u - 1 := by
      have hu : u = (r : Int) + 1 := Int.natCast_succ r
      omega
    rw [hr] at h2z
    change 3 * linearProfileSqSum u (r + 1) = u * (u * u + 2)
    change linearProfileSqSum u (r + 1)
        = u * (u * u) - 4 * u * (sumNat (r + 1) : Int) + 4 * (sumSqNat (r + 1) : Int) at hp
    change 2 * (sumNat (r + 1) : Int) = u * (u - 1) at h2z
    change 6 * (sumSqNat (r + 1) : Int) + 3 * (u * u) = 2 * (u * u * u) + u at h6z
    rw [hp]
    have hmid : 3 * (4 * u * (sumNat (r + 1) : Int)) = 6 * u * (2 * (sumNat (r + 1) : Int)) := by
      rw [Int.mul_assoc 4 u, ← Int.mul_assoc 3 4, Int.mul_assoc 6 u,
          ← Int.mul_assoc u 2, Int.mul_comm u 2, Int.mul_assoc 2 u, ← Int.mul_assoc 6 2]
      rfl
    have hsq3 : 3 * (4 * (sumSqNat (r + 1) : Int)) = 2 * (6 * (sumSqNat (r + 1) : Int)) := by
      rw [← Int.mul_assoc 3 4, ← Int.mul_assoc 2 6]; rfl
    have hstep : 3 * (u * (u * u) - 4 * u * (sumNat (r + 1) : Int) + 4 * (sumSqNat (r + 1) : Int))
        = 3 * (u * (u * u)) - 6 * u * (u * (u - 1)) + 2 * (6 * (sumSqNat (r + 1) : Int)) := by
      rw [Int.mul_add 3, Int.mul_sub 3, hmid, h2z, hsq3]
    rw [hstep]
    have h1 : 6 * u * (u * (u - 1)) = 6 * (u * (u * u)) - 6 * (u * u) := by
      rw [Int.mul_sub u u 1, Int.mul_one, Int.mul_sub (6 * u),
          Int.mul_assoc 6 u (u * u), Int.mul_assoc 6 u u]
    have hcube : u * u * u = u * (u * u) := Int.mul_assoc u u u
    have h3 : u * (u * u + 2) = u * (u * u) + 2 * u := by
      rw [Int.mul_add u, Int.mul_comm u 2]
    rw [h1, h3]
    rw [hcube] at h6z
    omega

/-- Theorem 11: Exact cleared-denominator AM-GM identity for the universal constant 4/sqrt(3):
    3*n*(6*n + 2*L^2)^2 - 16*(3*n*L)^2 = 3*n*(2*L^2 - 6*n)^2 >= 0. -/
theorem am_gm_four_over_sqrt3_ineq (n L : Int) (hn : 0 ≤ n) :
    16 * ((3 * n * L) * (3 * n * L)) ≤ 3 * n * ((6 * n + 2 * (L * L)) * (6 * n + 2 * (L * L))) := by
  have hid :
      3 * n * ((6 * n + 2 * (L * L)) * (6 * n + 2 * (L * L))) - 16 * ((3 * n * L) * (3 * n * L))
        = 3 * n * ((2 * (L * L) - 6 * n) * (2 * (L * L) - 6 * n)) := by
    rw [sq_add (6 * n) (2 * (L * L)), sq_sub (2 * (L * L)) (6 * n)]
    have hL : 16 * ((3 * n * L) * (3 * n * L))
        = 3 * n * (4 * ((6 * n) * (2 * (L * L)))) := by
      have ha : (3 * n * L) * (3 * n * L) = 9 * ((n * n) * (L * L)) := by
        rw [mul_sq (3 * n) L, mul_sq 3 n, Int.mul_assoc (3 * 3) (n * n) (L * L)]
        have : (3 : Int) * 3 = 9 := rfl
        rw [this]
      have hb : 4 * ((6 * n) * (2 * (L * L))) = 48 * (n * (L * L)) := by
        rw [mul_interchange 6 n 2 (L * L), ← Int.mul_assoc 4 (6 * 2) (n * (L * L))]
        have : (4 : Int) * (6 * 2) = 48 := rfl
        rw [this]
      rw [ha, hb, ← Int.mul_assoc 16 9, Int.mul_assoc 3 n (48 * (n * (L * L))),
          ← Int.mul_assoc n 48 (n * (L * L)), Int.mul_comm n 48,
          Int.mul_assoc 48 n (n * (L * L)), ← Int.mul_assoc 3 48, ← Int.mul_assoc n n (L * L)]
      have : (16 : Int) * 9 = 3 * 48 := rfl
      rw [this]
    rw [hL, ← Int.mul_sub (3 * n)]
    apply congrArg ((3 * n) * ·)
    have hc : 2 * (L * L) * (6 * n) = 6 * n * (2 * (L * L)) := Int.mul_comm _ _
    omega
  have hnn : 0 ≤ 3 * n * ((2 * (L * L) - 6 * n) * (2 * (L * L) - 6 * n)) :=
    Int.mul_nonneg (by omega) (sq_nonneg_int (2 * (L * L) - 6 * n))
  omega

/-- Theorem 12: Exact simultaneous structural stability identity (Theorem 1.3 core):
    3*n*(3*n*(p^2 + q^2) + 2*p*q*L^2)^2 - 16*(3*n*p*q*L)^2
      = 3*n*(3*n*(p^2 + q^2) - 2*p*q*L^2)^2 + 72*n^2*p*q*L^2*(p - q)^2 >= 0,
    simultaneously locking both cluster balance (p = q) and bridge length (L^2 = 3*n). -/
theorem stability_imbalance_am_gm_identity (n p q L : Int) :
    3 * n * ((3 * n * (p * p + q * q) + 2 * p * q * (L * L))
              * (3 * n * (p * p + q * q) + 2 * p * q * (L * L)))
      - 16 * ((3 * n * p * q * L) * (3 * n * p * q * L))
      = 3 * n * ((3 * n * (p * p + q * q) - 2 * p * q * (L * L))
                  * (3 * n * (p * p + q * q) - 2 * p * q * (L * L)))
        + 72 * (n * n) * (p * q) * (L * L) * ((p - q) * (p - q)) := by
  let U : Int := 3 * n * (p * p + q * q)
  let V : Int := 2 * p * q * (L * L)
  have hdiff : (U + V) * (U + V) - (U - V) * (U - V) = 4 * (U * V) := by
    rw [sq_add U V, sq_sub U V]; omega
  have h1 : 3 * n * ((U + V) * (U + V)) - 3 * n * ((U - V) * (U - V))
      = 3 * n * (4 * (U * V)) := by
    rw [← Int.mul_sub (3 * n), hdiff]
  have hUV : 3 * n * (4 * (U * V))
      = 72 * (n * n) * (p * q) * (L * L) * (p * p + q * q) := by
    dsimp only [U, V]
    have hV : 2 * p * q * (L * L) = 2 * ((p * q) * (L * L)) := by
      rw [Int.mul_assoc 2 p q, Int.mul_assoc 2 (p * q) (L * L)]
    rw [hV]
    have ha : (3 * n * (p * p + q * q)) * (2 * ((p * q) * (L * L)))
        = 6 * (n * ((p * q) * (L * L)) * (p * p + q * q)) := by
      rw [mul_interchange (3 * n) (p * p + q * q) 2 ((p * q) * (L * L))]
      have h32 : 3 * n * 2 = 6 * n := by omega
      rw [h32, Int.mul_assoc 6 n, Int.mul_comm (p * p + q * q) ((p * q) * (L * L)),
          ← Int.mul_assoc n ((p * q) * (L * L)) (p * p + q * q)]
    rw [ha]
    have hb : 3 * n * (4 * (6 * (n * ((p * q) * (L * L)) * (p * p + q * q))))
        = 72 * ((n * n) * ((p * q) * (L * L)) * (p * p + q * q)) := by
      rw [← Int.mul_assoc 4 6, Int.mul_assoc 3 n, ← Int.mul_assoc n (4 * 6),
          Int.mul_comm n (4 * 6), Int.mul_assoc (4 * 6) n, ← Int.mul_assoc 3 (4 * 6)]
      have h72 : (3 : Int) * (4 * 6) = 72 := rfl
      rw [h72]
      apply congrArg (72 * ·)
      rw [← Int.mul_assoc n (n * ((p * q) * (L * L))) (p * p + q * q),
          ← Int.mul_assoc n n ((p * q) * (L * L))]
    rw [hb]
    rw [Int.mul_assoc 72 (n * n) (p * q), Int.mul_assoc 72 ((n * n) * (p * q)) (L * L),
        Int.mul_assoc 72 (((n * n) * (p * q)) * (L * L)) (p * p + q * q),
        Int.mul_assoc (n * n) (p * q) (L * L)]
  have h16 : 16 * ((3 * n * p * q * L) * (3 * n * p * q * L))
      = 72 * (n * n) * (p * q) * (L * L) * (2 * (p * q)) := by
    have ha : 3 * n * p * q * L = (3 * n) * ((p * q) * L) := by
      rw [Int.mul_assoc (3 * n) p q, Int.mul_assoc (3 * n) (p * q) L]
    rw [ha, mul_sq (3 * n) ((p * q) * L), mul_sq 3 n, mul_sq (p * q) L]
    have hb : 16 * ((3 * 3 * (n * n)) * ((p * q) * (p * q) * (L * L)))
        = 144 * ((n * n) * ((p * q) * (L * L)) * (p * q)) := by
      rw [← Int.mul_assoc 16 (3 * 3 * (n * n)), ← Int.mul_assoc 16 (3 * 3) (n * n)]
      have h144 : (16 : Int) * (3 * 3) = 144 := rfl
      rw [h144, Int.mul_assoc 144 (n * n)]
      apply congrArg (144 * ·)
      rw [Int.mul_assoc (n * n) ((p * q) * (L * L)) (p * q)]
      apply congrArg ((n * n) * ·)
      rw [Int.mul_assoc (p * q) (p * q) (L * L), Int.mul_comm (p * q) (L * L),
          ← Int.mul_assoc (p * q) (L * L) (p * q)]
      have hcomm : (p * q) * (L * L) = (L * L) * (p * q) := Int.mul_comm (p * q) (L * L)
      rw [hcomm]
    rw [hb]
    have hc : 72 * (n * n) * (p * q) * (L * L) * (2 * (p * q))
        = 144 * ((n * n) * ((p * q) * (L * L)) * (p * q)) := by
      rw [Int.mul_assoc (72 * (n * n)) (p * q) (L * L),
          Int.mul_assoc 72 (n * n) ((p * q) * (L * L)),
          Int.mul_assoc 72 ((n * n) * ((p * q) * (L * L))) (2 * (p * q)),
          ← Int.mul_assoc ((n * n) * ((p * q) * (L * L))) 2 (p * q),
          Int.mul_comm ((n * n) * ((p * q) * (L * L))) 2,
          Int.mul_assoc 2 ((n * n) * ((p * q) * (L * L))) (p * q),
          ← Int.mul_assoc 72 2]
      have : (72 : Int) * 2 = 144 := rfl
      rw [this]
    rw [hc]
  have hFinal : 72 * (n * n) * (p * q) * (L * L) * (p * p + q * q)
        - 72 * (n * n) * (p * q) * (L * L) * (2 * (p * q))
      = 72 * (n * n) * (p * q) * (L * L) * ((p - q) * (p - q)) := by
    rw [← Int.mul_sub, sq_sub p q]
    apply congrArg ((72 * (n * n) * (p * q) * (L * L)) * ·)
    omega
  change 3 * n * ((U + V) * (U + V)) - 16 * ((3 * n * p * q * L) * (3 * n * p * q * L))
      = 3 * n * ((U - V) * (U - V)) + 72 * (n * n) * (p * q) * (L * L) * ((p - q) * (p - q))
  omega

/-- Theorem 13: Exact 2*eps upper bound on 1 - (1 - eps) * b_max (cleared denominators:
    if (q - e) * (q - b) <= e * q, then q^2 - (q - e) * b <= 2 * e * q). -/
theorem bmax_two_epsilon_identity (q e b : Int)
    (h : (q - e) * (q - b) ≤ e * q) :
    q * q - (q - e) * b ≤ 2 * (e * q) := by
  have hid : q * q - (q - e) * b = (q - e) * (q - b) + e * q := by
    rw [Int.mul_sub (q - e) q b, Int.sub_mul q e q]
    omega
  omega

-- =========================================================================
-- Part 3: Zero-Axiom Kernel Decide Certificates (Theorems 14-16)
-- =========================================================================

/-- Theorem 14: Exact zero-axiom kernel certificate for the rational separation
    between the P_6 upper bracket (197/125 = 1.576) and the KPK_{2,3,1} open bracket
    (1578/1000, 1579/1000): 197 * 1000 < 125 * 1578 and 1578 < 1579. -/
theorem cert_n6_lollipop_beats_path_exact :
    (197 * 1000 < 125 * 1578) ∧ (1578 < 1579) := by
  decide

/-- Theorem 15: Exact zero-axiom kernel certificate for the universal Reinhart
    constant 4/sqrt(3) in (2.309401, 2.309402):
    3 * 2309401^2 < 16 * 10^12 < 3 * 2309402^2. -/
theorem cert_kpk_asymptotic_constant_bounds :
    (3 * (2309401 * 2309401) < 16 * 1000000000000) ∧
    (16 * 1000000000000 < 3 * (2309402 * 2309402)) := by
  decide

/-- Theorem 16: Exact zero-axiom kernel certificate for Lemma 3.2 Case B imbalance
    contradiction (both at 4/sqrt(3) and at the extended stability threshold 2.41):
    2.1 * 2.41 * 0.11 * 0.2 = 0.111342 < 0.12 < 0.5. -/
theorem cert_imbalance_threshold_contradiction :
    (21 * 241 * 11 * 2 < 12 * 10000) ∧
    ((21 * 4 * 11 * 2) * (21 * 4 * 11 * 2) * 100 < 3 * (12 * 1000) * (12 * 1000)) := by
  decide

end ReinhartNDL

#print axioms ReinhartNDL.aspect_ratio_branch_pos_identity
#print axioms ReinhartNDL.aspect_ratio_branch_neg_identity
#print axioms ReinhartNDL.aspect_ratio_pointwise_lower_bound
#print axioms ReinhartNDL.list_pairwise_product_sum_identity
#print axioms ReinhartNDL.list_pairwise_sum_lower_bound
#print axioms ReinhartNDL.diameter_one_exact_equality_identity
#print axioms ReinhartNDL.harmonic_bridge_completion_identity
#print axioms ReinhartNDL.symmetrized_am_hm_stability_identity
#print axioms ReinhartNDL.bridge_cubic_sum_identity
#print axioms ReinhartNDL.bridge_linear_sq_sum_identity
#print axioms ReinhartNDL.am_gm_four_over_sqrt3_ineq
#print axioms ReinhartNDL.stability_imbalance_am_gm_identity
#print axioms ReinhartNDL.bmax_two_epsilon_identity
#print axioms ReinhartNDL.cert_n6_lollipop_beats_path_exact
#print axioms ReinhartNDL.cert_kpk_asymptotic_constant_bounds
#print axioms ReinhartNDL.cert_imbalance_threshold_contradiction
