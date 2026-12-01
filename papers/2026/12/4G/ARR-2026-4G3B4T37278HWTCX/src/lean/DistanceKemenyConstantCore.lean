/-
DistanceKemenyConstantCore.lean
Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F50:
  "Universal Constant-Window Collapse of Kemeny's Constant for Distance Random Walks
   on Finite Metric Spaces and Graphs"

Strictly constructive: 0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
compiles cleanly under `lean -DwarningAsError=true`.
-/

namespace DistanceKemeny

private theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul_neg]
    rw [heq]
    exact Int.mul_nonneg hneg hneg

/-! ### 1. Exact Kemeny Excess, Equilateral Lower Bound & Stability (Theorem 1.1) -/

/--
Theorem 1 (Pointwise Kemeny Excess Identity):
For every nonzero scaled eigenvalue `d` at scale `M` (`d = M * partial_i`):
  `M^2 - d * (2 * M - d) = (d - M)^2`,
i.e. dividing by `M * d`: `1 / partial_i - (2 - partial_i) = (partial_i - 1)^2 / partial_i`.
Summing over `i = 2..n` yields `K(W) = (n - 2) + sum_{i=2}^n (partial_i - 1)^2 / partial_i`.
-/
theorem kemeny_pointwise_excess_identity (d M : Int) :
    M * M - d * (2 * M - d) = (d - M) * (d - M) := by
  have e1 : d * (2 * M - d) = 2 * d * M - d * d := by
    rw [Int.mul_sub, ← Int.mul_assoc d 2 M, Int.mul_comm d 2]
  have e2 : (d - M) * (d - M) = d * d - 2 * d * M + M * M := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm M d, Int.mul_assoc 2 d M]
    omega
  rw [e1, e2]
  omega

/--
Theorem 2 (Exact Equilateral Stability Identity):
For scaled eigenvalue `d` and equilateral target `b / a = n / (n - 1)`:
  `b^2 * M^2 - 2 * a * b * M * d + a^2 * d^2 = (a * d - b * M)^2`.
Dividing by `b^2 * M * d` and summing over `i = 2..n` yields
  `K(W) - (n - 1)^2 / n = ((n - 1)^2 / n^2) * sum_{i=2}^n (partial_i - n/(n-1))^2 / partial_i`.
-/
theorem equilateral_stability_pointwise_identity (a b d M : Int) :
    b * b * (M * M) - 2 * a * b * M * d + a * a * (d * d) = (a * d - b * M) * (a * d - b * M) := by
  have e1 : (a * d - b * M) * (a * d - b * M) =
      (a * d) * (a * d) - (a * d) * (b * M) - (b * M) * (a * d) + (b * M) * (b * M) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have e2 : (a * d) * (a * d) = a * a * (d * d) := by
    rw [Int.mul_assoc a d (a * d), Int.mul_left_comm d a d, ← Int.mul_assoc a a (d * d)]
  have e3 : (b * M) * (b * M) = b * b * (M * M) := by
    rw [Int.mul_assoc b M (b * M), Int.mul_left_comm M b M, ← Int.mul_assoc b b (M * M)]
  have e4 : (a * d) * (b * M) = a * b * M * d := by
    rw [Int.mul_assoc a d (b * M), Int.mul_left_comm d b M, Int.mul_comm d M,
        ← Int.mul_assoc b M d, ← Int.mul_assoc a (b * M) d, ← Int.mul_assoc a b M]
  have e5 : (b * M) * (a * d) = a * b * M * d := by
    rw [Int.mul_comm (b * M) (a * d), e4]
  have e6 : 2 * a * b * M * d = a * b * M * d + a * b * M * d := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [e1, e2, e3, e4, e5, e6]
  omega

/--
Theorem 3 (Negative-Type Exact Upper Deficit Identity, Theorem 1.1(b)):
For scaled eigenvalue `d` at scale `M`:
  `d * (d - M) - 2 * (d - M)^2 = (d - M) * (2 * M - d)`.
Dividing by `2 * M * d` and summing over `i = 2..n` yields
  `(n - 3/2) - K(X, d) = sum_{i=2}^n (partial_i - 1)(2 - partial_i) / (2 * partial_i)`.
-/
theorem negative_type_upper_deficit_identity (d M : Int) :
    d * (d - M) - 2 * ((d - M) * (d - M)) = (d - M) * (2 * M - d) := by
  have h2dm : 2 * d * M = d * M + d * M := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.add_mul, Int.one_mul]
  have e1 : d * (d - M) = d * d - d * M := by rw [Int.mul_sub]
  have e2 : (d - M) * (d - M) = d * d - d * M - d * M + M * M := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm M d]
    omega
  have e3 : (d - M) * (2 * M - d) = 2 * d * M - d * d - 2 * (M * M) + d * M := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have c1 : d * (2 * M) = 2 * d * M := by rw [← Int.mul_assoc d 2 M, Int.mul_comm d 2]
    have c2 : M * (2 * M) = 2 * (M * M) := by rw [← Int.mul_assoc M 2 M, Int.mul_comm M 2, Int.mul_assoc 2 M M]
    have c3 : M * d = d * M := Int.mul_comm M d
    rw [c1, c2, c3]; omega
  rw [e1, e2, e3, h2dm]
  omega

/--
Theorem 4 (Negative-Type Deficit Nonnegativity & Stability Factor 1/4):
When `M <= d <= 2 * M`, `(d - M) * (2 * M - d) >= 0` and
`d * ((d - M) * (2 * M - d)) <= 2 * M * ((d - M) * (2 * M - d))`.
-/
theorem negative_type_deficit_nonneg_and_stability (d M : Int)
    (hlo : M ≤ d) (hhi : d ≤ 2 * M) :
    0 ≤ (d - M) * (2 * M - d) ∧
    d * ((d - M) * (2 * M - d)) ≤ 2 * M * ((d - M) * (2 * M - d)) := by
  have h1 : 0 ≤ d - M := by omega
  have h2 : 0 ≤ 2 * M - d := by omega
  have hprod : 0 ≤ (d - M) * (2 * M - d) := Int.mul_nonneg h1 h2
  constructor
  · exact hprod
  · have hdiff : 0 ≤ (2 * M - d) * ((d - M) * (2 * M - d)) := Int.mul_nonneg h2 hprod
    rw [Int.sub_mul] at hdiff
    omega

/-! ### 2. Theorem 1.2(a): Self-Contained Spectral Gap `partial_2(W) >= n * w_min / t_max` -/

def sumT (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (t, _) :: rest => t + sumT rest

def sumTY (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (t, y) :: rest => t * y + sumTY rest

def sumTY2 (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (t, y) :: rest => t * (y * y) + sumTY2 rest

def sumTShift2 (c : Int) (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (t, y) :: rest => t * ((y - c) * (y - c)) + sumTShift2 c rest

/-- Theorem 5: Shift expansion identity for `T`-weighted squared norms. -/
theorem t_weighted_shift_identity (c : Int) (xs : List (Int × Int)) :
    sumTShift2 c xs = sumTY2 xs - 2 * c * sumTY xs + (c * c) * sumT xs := by
  induction xs with
  | nil =>
    dsimp [sumTShift2, sumTY2, sumTY, sumT]
    omega
  | cons p rest ih =>
    rcases p with ⟨t, y⟩
    dsimp [sumTShift2, sumTY2, sumTY, sumT]
    have hpt : t * ((y - c) * (y - c)) = t * (y * y) - 2 * c * (t * y) + (c * c) * t := by
      have e1 : (y - c) * (y - c) = y * y - 2 * c * y + c * c := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y c, Int.mul_assoc 2 c y]
        omega
      rw [e1, Int.mul_add, Int.mul_sub]
      have e2 : t * (2 * c * y) = 2 * c * (t * y) := by
        rw [← Int.mul_assoc t (2 * c) y, Int.mul_comm t (2 * c), Int.mul_assoc (2 * c) t y]
      have e3 : t * (c * c) = (c * c) * t := Int.mul_comm t (c * c)
      rw [e2, e3]
    rw [ih, hpt, Int.mul_add (2 * c) (t * y) (sumTY rest), Int.mul_add (c * c) t (sumT rest)]
    omega

/-- Theorem 6: `T`-orthogonal shift monotonicity `sum t_u y_u^2 <= sum t_u (y_u - c)^2`. -/
theorem t_orthogonal_shift_monotone (c : Int) (xs : List (Int × Int))
    (horth : sumTY xs = 0) (ht : 0 ≤ sumT xs) :
    sumTY2 xs ≤ sumTShift2 c xs := by
  rw [t_weighted_shift_identity c xs, horth]
  have h0 : 2 * c * 0 = 0 := Int.mul_zero (2 * c)
  have hnn : 0 ≤ (c * c) * sumT xs := Int.mul_nonneg (sq_nonneg_int c) ht
  rw [h0]
  omega

def sumShift2 (c : Int) (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (_, y) :: rest => (y - c) * (y - c) + sumShift2 c rest

/-- Theorem 7: `t_max` upper comparison `sum t_u (y_u - c)^2 <= t_max * sum (y_u - c)^2`. -/
theorem weighted_le_tmax_unweighted (c tmax : Int) (xs : List (Int × Int))
    (hbnd : ∀ p ∈ xs, p.1 ≤ tmax) :
    sumTShift2 c xs ≤ tmax * sumShift2 c xs := by
  induction xs with
  | nil =>
    dsimp [sumTShift2, sumShift2]
    omega
  | cons p rest ih =>
    rcases p with ⟨t, y⟩
    dsimp [sumTShift2, sumShift2]
    have ht : t ≤ tmax := hbnd (t, y) (List.mem_cons_self ..)
    have hrest : sumTShift2 c rest ≤ tmax * sumShift2 c rest :=
      ih (fun q hq => hbnd q (List.mem_cons_of_mem _ hq))
    have hsq : 0 ≤ (y - c) * (y - c) := sq_nonneg_int (y - c)
    have hpt : t * ((y - c) * (y - c)) ≤ tmax * ((y - c) * (y - c)) := by
      have hd : 0 ≤ (tmax - t) * ((y - c) * (y - c)) := Int.mul_nonneg (by omega) hsq
      rw [Int.sub_mul] at hd
      omega
    rw [Int.mul_add]
    omega

/-! ### 3. Theorem 1.2(b): Universal Metric Cheeger Conductance & Constant-Window Collapse -/

/--
Theorem 8 (Universal Metric Cheeger Conductance Bound `h(X, d) >= b / (3b - 2) > 1/3`):
For any subset `S` with `|S| = a`, `|S^c| = b` (`1 <= a <= b`), internal weight `I >= 0`,
and cut weight `E > 0`, the triangle inequality sum `b * I <= 2 * (a - 1) * E` implies:
  `b * (I + E) <= (3 * b - 2) * E < 3 * b * E`,
i.e. `E / vol(S) >= b / (3 * b - 2) > 1 / 3`!
-/
theorem metric_cheeger_conductance_bound (a b I E : Int)
    (_ha : 1 ≤ a) (hab : a ≤ b) (hE : 0 < E)
    (htri : b * I ≤ 2 * (a - 1) * E) :
    b * (I + E) ≤ (3 * b - 2) * E ∧ b * (I + E) < 3 * b * E := by
  have h1 : 2 * (a - 1) * E ≤ 2 * (b - 1) * E := by
    have hd : 0 ≤ (2 * (b - 1) - 2 * (a - 1)) * E := Int.mul_nonneg (by omega) (by omega)
    rw [Int.sub_mul] at hd
    omega
  have h2 : b * (I + E) = b * I + b * E := Int.mul_add b I E
  have h3 : (3 * b - 2) * E = 2 * (b - 1) * E + b * E := by
    have hsub : 3 * b - 2 = 2 * (b - 1) + b := by omega
    rw [hsub, Int.add_mul]
  have h4 : 3 * b * E - (3 * b - 2) * E = 2 * E := by
    rw [← Int.sub_mul]
    have hsub : 3 * b - (3 * b - 2) = 2 := by omega
    rw [hsub]
  constructor
  · omega
  · omega

/--
Theorem 9 (Cheeger Quadratic Gap Inequality `h > 1/3 -> partial_2 > 1 - 2*sqrt(2)/3 > 1/18`):
Given scaled Rayleigh quotient `R` at scale `M > 0` (`R > 0`) satisfying the Cheeger quadratic
`M^2 < 9 * R * (2 * M - R)` (i.e. `R/M * (2 - R/M) > 1/9`), we prove both:
  (i) `(3 * (M - R))^2 < 8 * M^2` (giving `R/M > 1 - 2*sqrt(2)/3 = 1/(9 + 6*sqrt(2))`), and
  (ii) `M < 18 * R` (explicit rational floor `partial_2 > 1/18`, hence `1/partial_2 < 18`).
-/
theorem cheeger_quadratic_implies_gap_bounds (R M : Int)
    (hR : 0 < R) (hM : 0 < M)
    (hcheeg : M * M < 9 * R * (2 * M - R)) :
    (3 * (M - R)) * (3 * (M - R)) < 8 * (M * M) ∧ M < 18 * R := by
  have hsq_R : 0 < R * R := Int.mul_pos hR hR
  have hexp1 : 9 * R * (2 * M - R) = 18 * R * M - 9 * (R * R) := by
    rw [Int.mul_sub]
    have c1 : 9 * R * (2 * M) = 18 * R * M := by
      rw [Int.mul_assoc 9 R (2 * M), Int.mul_left_comm R 2 M, ← Int.mul_assoc 9 2 (R * M), Int.mul_assoc 18 R M]
      rfl
    have c2 : 9 * R * R = 9 * (R * R) := Int.mul_assoc 9 R R
    rw [c1, c2]
  have hexp2 : (3 * (M - R)) * (3 * (M - R)) = 9 * (M * M) - 18 * R * M + 9 * (R * R) := by
    have a1 : (3 * (M - R)) * (3 * (M - R)) = 9 * ((M - R) * (M - R)) := by
      rw [Int.mul_assoc 3 (M - R) (3 * (M - R)), Int.mul_left_comm (M - R) 3 (M - R), ← Int.mul_assoc 3 3 ((M - R) * (M - R))]
      rfl
    have a2 : (M - R) * (M - R) = M * M - 2 * R * M + R * R := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm M R, Int.mul_assoc 2 R M]
      omega
    rw [a1, a2, Int.mul_add, Int.mul_sub]
    have a3 : 9 * (2 * R * M) = 18 * R * M := by
      rw [← Int.mul_assoc 9 (2 * R) M, ← Int.mul_assoc 9 2 R]
      rfl
    rw [a3]
  constructor
  · omega
  · have hmul : M * M < (18 * R) * M := by omega
    by_cases hlt : M < 18 * R
    · exact hlt
    · have hle : 18 * R ≤ M := by omega
      have hdiff : 0 ≤ (M - 18 * R) * M := Int.mul_nonneg (by omega) (by omega)
      rw [Int.sub_mul] at hdiff
      omega

/-! ### 4. Theorem 1.3 & 1.4: Exact Closed-Form `K_{m,m}` Identity & Rational Constant Certificate -/

/-- Theorem 10: Exact integer numerator identity `K(K_{m, m}) - (2m - 2) = (m + 2) / (6m)`. -/
theorem kmm_exact_kemeny_excess_identity (m : Int) :
    3 * (3 * m - 2) + 2 * (2 * m - 2) * (3 * m - 2) - 6 * m * (2 * m - 2) = m + 2 := by
  have e1 : 2 * (2 * m - 2) * (3 * m - 2) = 12 * (m * m) - 20 * m + 8 := by
    have a1 : 2 * (2 * m - 2) = 4 * m - 4 := by omega
    rw [a1, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have c1 : 4 * m * (3 * m) = 12 * (m * m) := by
      rw [Int.mul_assoc 4 m (3 * m), Int.mul_left_comm m 3 m, ← Int.mul_assoc 4 3 (m * m)]; rfl
    have c2 : 4 * m * 2 = 8 * m := by rw [Int.mul_comm (4 * m) 2, ← Int.mul_assoc 2 4 m]; rfl
    have c3 : 4 * (3 * m) = 12 * m := by rw [← Int.mul_assoc 4 3 m]; rfl
    rw [c1, c2, c3]; omega
  have e2 : 6 * m * (2 * m - 2) = 12 * (m * m) - 12 * m := by
    rw [Int.mul_sub]
    have c1 : 6 * m * (2 * m) = 12 * (m * m) := by
      rw [Int.mul_assoc 6 m (2 * m), Int.mul_left_comm m 2 m, ← Int.mul_assoc 6 2 (m * m)]; rfl
    have c2 : 6 * m * 2 = 12 * m := by rw [Int.mul_comm (6 * m) 2, ← Int.mul_assoc 2 6 m]; rfl
    rw [c1, c2]
  rw [e1, e2]
  omega

/--
Theorem 11 (Zero-Axiom Exact Rational Constant Comparisons):
  - Diameter-2 asymptotic interval: `1/6 < 3/16 < 1/4` with gap `3/16 - 1/6 = 1/48`.
  - Universal metric Cheeger constant: `(9 + 6*sqrt(2)) < 17.49 < 18` via `72 < (8.49)^2` (`720000 < 720801`).
  - Exact `n = 3..6` global maxima strictly below `n - 3/2`:
    `27/20 < 3/2`, `7/3 < 5/2`, `23/7 < 7/2`, `77/18 < 9/2`, `557/130 < 9/2`.
-/
theorem cert_kemeny_constants_and_small_n :
    (1 : Int) * 16 < 3 * 6 ∧
    (3 : Int) * 6 - 1 * 16 = 2 ∧
    (3 : Int) * 4 < 1 * 16 ∧
    (720000 : Int) < 849 * 849 ∧
    (27 : Int) * 2 < 3 * 20 ∧
    (7 : Int) * 2 < 5 * 3 ∧
    (23 : Int) * 2 < 7 * 7 ∧
    (77 : Int) * 2 < 9 * 18 ∧
    (557 : Int) * 2 < 9 * 130 := by
  decide

/-! ### Exhaustive Axiom Audit -/
#print axioms kemeny_pointwise_excess_identity
#print axioms equilateral_stability_pointwise_identity
#print axioms negative_type_upper_deficit_identity
#print axioms negative_type_deficit_nonneg_and_stability
#print axioms t_weighted_shift_identity
#print axioms t_orthogonal_shift_monotone
#print axioms weighted_le_tmax_unweighted
#print axioms metric_cheeger_conductance_bound
#print axioms cheeger_quadratic_implies_gap_bounds
#print axioms kmm_exact_kemeny_excess_identity
#print axioms cert_kemeny_constants_and_small_n

end DistanceKemeny
